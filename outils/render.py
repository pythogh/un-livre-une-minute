#!/usr/bin/env python3
"""Rendu des plans : calques SVG -> PNG (Chrome headless) -> image composée -> JPEG du storyboard.

    from render import make_plans, contact_sheet
    make_plans({"c3": [[back_svg, fg_svg], [back_svg2, fg_svg2], ...]}, out_dir="out", review_dir="img")
Chaque plan = une liste d'images de frémissement ; chaque image = une liste de calques SVG, du fond vers l'avant
(le premier est opaque, les suivants transparents). Sorties :
    out/<plan>_full_<i>.png   (1080 x 1360)
    img/<plan>_<i>.jpg        (540 x 680, format du storyboard)

Deux modes :
    make_plans(P, draft=True)   BROUILLON, pour la mise au point : seulement l'image 0 de chaque plan (+ la dernière
                                pour un plan de plus de 5 images, ex. un mouvement « once »), rendue en demi-taille
                                (3 fois plus rapide, même dessin, mouchetis un peu plus fin), rien dans img/, et une
                                planche out/brouillon.jpg à ouvrir avec Read. Itérer ici jusqu'à ce que tout tienne.
    make_plans(P)               DÉFINITIF : toutes les images en pleine taille, une fois les planches validées.
Le rendu tourne sur plusieurs pages Chrome en parallèle (workers=4) et ne calcule qu'une fois un calque identique
d'une image à l'autre (ex. un décor qui reprend la même graine).
Dépendances : playwright (pip install playwright --break-system-packages) + Chrome/Chromium, Pillow.
"""
import asyncio, os, shutil
from PIL import Image

W, H = 1080, 1360
CROP = 12  # le tremblé abîme les bords : on recadre puis on remet à la taille


def _chrome():
    for c in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser"):
        p = shutil.which(c)
        if p:
            return p
    return None  # playwright prendra son propre Chromium (playwright install chromium)


async def _render_all(jobs, workers, scale=1.0):
    from playwright.async_api import async_playwright
    async with async_playwright() as pw:
        exe = _chrome()
        kw = {"args": ["--no-sandbox"]}
        if exe:
            kw["executable_path"] = exe
        b = await pw.chromium.launch(**kw)
        queue = asyncio.Queue()
        for j in jobs:
            queue.put_nowait(j)

        async def worker():
            w, h = int(W * scale), int(H * scale)
            pg = await b.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
            while not queue.empty():
                svg, png, transparent = queue.get_nowait()
                sp = png[:-4] + ".svg"
                if scale != 1.0:
                    svg = svg.replace(f'width="{W}" height="{H}"', f'width="{w}" height="{h}"', 1)
                with open(sp, "w") as f:
                    f.write(svg)
                await pg.goto("file://" + os.path.abspath(sp))
                await pg.wait_for_timeout(60)
                await pg.screenshot(path=png, omit_background=transparent)
                os.remove(sp)
            await pg.close()
        await asyncio.gather(*[worker() for _ in range(max(1, min(workers, len(jobs))))])
        await b.close()


def key_frames(n):
    """Images rendues en brouillon : la première, et la dernière pour les plans longs (mouvements)."""
    return [0] if n <= 5 else [0, n - 1]


def check_edges(layer, spans, *, offset=(0, 0), size=(W, H), label="", min_alpha=240):
    """Contrôle le calque seul après déplacement, avant de le poser sur le fond.

    spans contient des triplets (bord, début inclus, fin exclue), en pixels du cadre
    de sortie. Axe horizontal pour haut/bas, vertical pour gauche/droite.
    offset est la position du coin supérieur gauche du calque dans ce cadre.
    """
    if "A" not in layer.getbands() or not 1 <= min_alpha <= 255:
        raise ValueError("Calque avec alpha et seuil de 1 à 255 requis")
    w, h = size
    dx, dy = offset
    for edge, start, end in spans:
        vertical = edge in ("left", "right")
        if edge not in ("top", "bottom", "left", "right") or not 0 <= start < end <= (h if vertical else w):
            raise ValueError(f"Intervalle de bord invalide {edge} [{start}, {end})")
        for i in range(start, end):
            x, y = ((0 if edge == "left" else w-1), i) if vertical else (i, (0 if edge == "top" else h-1))
            sx, sy = x-dx, y-dy
            if (not 0 <= sx < layer.width or not 0 <= sy < layer.height
                    or layer.getpixel((sx, sy))[layer.getbands().index("A")] < min_alpha):
                raise ValueError(f"{label} bord {edge} découvert en ({x}, {y}), décalage {offset}")


def make_plans(plans, out_dir="out", review_dir="img", thumb=(540, 680), quality=86, workers=4, draft=False,
               book=None, plan_of=None, edge_checks=None):
    """plans = {plan_id: [[svg_fond, svg_sticker, ...], ...]}.
    edge_checks = {"c17": {1: [("right", 960, 1360), ("bottom", 190, 1080)]}}
    Indices de calques à partir de 0, coordonnées avant recadrage.
    book = slug du livre (ex. "02-camus-l-etranger", voir book.slug) : les images vont alors dans
    img/<slug>/<slug>-pNN_<k>.jpg, NN = numéro du plan dans le découpage, donné par plan_of(plan_id)
    (par défaut, le nombre dans plan_id : "c5" -> 5). Le champ img du plan vaut "<slug>/<slug>-pNN".
    Renvoie {plan_id: nombre d'images} ; en brouillon, renvoie aussi le chemin de la planche out/brouillon.jpg."""
    os.makedirs(out_dir, exist_ok=True)
    if review_dir and not draft:
        os.makedirs(review_dir, exist_ok=True)
    pick = {pid: (key_frames(len(fr)) if draft else range(len(fr))) for pid, fr in plans.items()}
    for pid, checks in (edge_checks or {}).items():
        if pid not in plans or not plans[pid] or any(
                k < 1 or k >= len(frame) for k in checks for frame in plans[pid]):
            raise ValueError(f"Plan ou calque de contrôle absent pour {pid}")
        pick[pid] = range(len(plans[pid]))
    jobs, done, path_of = [], {}, {}
    for pid, frames in plans.items():
        for i in pick[pid]:
            for k, svg in enumerate(frames[i]):
                key = (svg, k > 0)
                if key not in done:          # calque déjà rendu ailleurs : on le réutilise
                    done[key] = os.path.join(out_dir, f"{pid}_L{k}_{i}.png")
                    jobs.append((svg, done[key], k > 0))
                path_of[(pid, i, k)] = done[key]
    asyncio.run(_render_all(jobs, workers, 0.5 if draft else 1.0))
    counts, sheet = {}, []
    for pid, frames in plans.items():
        for i in pick[pid]:
            layers = frames[i]
            im = Image.open(path_of[(pid, i, 0)]).convert("RGBA")
            for k in range(1, len(layers)):
                layer = Image.open(path_of[(pid, i, k)]).convert("RGBA")
                spans = (edge_checks or {}).get(pid, {}).get(k)
                if spans:
                    scaled = [(side, int(lo * im.width / W), round(hi * im.width / W))
                              for side, lo, hi in spans]
                    check_edges(layer, scaled, size=im.size, label=f"{pid} image {i} calque {k}")
                im.alpha_composite(layer)
            c = int(CROP * im.width / W)
            im = im.convert("RGB").crop((c, c, im.width - c, im.height - c)).resize((W, H))
            full = os.path.join(out_dir, f"{pid}_full_{i}.png")
            im.save(full)
            sheet.append(full)
            if review_dir and not draft:
                name = pid
                if book:
                    num = plan_of(pid) if plan_of else int("".join(ch for ch in pid if ch.isdigit()))
                    name = f"{book}/{book}-p{num:02d}"
                dest = os.path.join(review_dir, f"{name}_{i}.jpg")
                os.makedirs(os.path.dirname(dest), exist_ok=True)
                im.resize(thumb, Image.LANCZOS).save(dest, quality=quality)
        counts[pid] = len(frames)
    if draft:
        return counts, contact_sheet(sheet, os.path.join(out_dir, "brouillon.jpg"), w=360, h=453, cols=6)
    return counts


def contact_sheet(paths, dest, w=540, h=680, cols=None):
    """Planche contact pour vérifier les plans d'un coup d'œil (à ouvrir avec Read). cols = images par ligne."""
    ims = [Image.open(p).convert("RGB").resize((w, h)) for p in paths]
    cols = cols or len(ims)
    rows = (len(ims) + cols - 1) // cols
    s = Image.new("RGB", (w * min(cols, len(ims)), h * rows), "white")
    for i, im in enumerate(ims):
        s.paste(im, ((i % cols) * w, (i // cols) * h))
    s.save(dest, quality=85)
    return dest
