#!/usr/bin/env python3
"""L'Étranger (N° 02) : soleil, silhouette sans visage. Encres jaune soleil + bleu, mode normal.
Plans 1 à 4 (c1-c4) validés ; plans 5 à 11 (c5-c11) : cercueil vissé, café et cigarette, cimetière, mer,
Marie qui rit, cinéma, Marie face caméra.

Organisation : BIBLIOTHÈQUE DE L'ÉPISODE (Meursault en silhouette, Marie, la morgue de l'asile), puis une section
par plan, puis plans(). Rien ici ne sert à un autre livre.
Lancer depuis la racine du dépôt (les outils sont dans outils/, les images sortent dans img/ et out/) :
    python livres/02-camus-etranger/camus_etranger.py --brouillon c5 c6     mise au point : image clé, planche out/brouillon.jpg
    python camus_etranger.py c5 c6                 rendu définitif de ces plans (toutes les images, dans img/)
    python camus_etranger.py                       tous les plans
"""
import math, os, sys
_args = sys.argv[1:]
_here = os.path.dirname(os.path.abspath(__file__))
_sd = _args[_args.index("--scripts") + 1] if "--scripts" in _args else next(
    (d for d in (_here, os.path.join(_here, "..", "..", "outils"), os.path.join(_here, "scripts"), os.path.join(_here, "..", "scripts"), os.path.join(os.getcwd(), "scripts")) if os.path.exists(os.path.join(d, "riso.py"))), "scripts")
sys.path.insert(0, _sd)
import riso as R
R.use_palette(c1="#ffb612", c2="#1f6fc4", shadow="#14203a")
from riso import *          # importé APRÈS use_palette : C1, C2, INK... sont à jour
from render import make_plans, contact_sheet
BOOK = "02-camus-l-etranger"   # images : img/02-camus-l-etranger/02-camus-l-etranger-pNN_<k>.jpg


Y, B = C1, C2


# ================================================================ silhouette de Meursault
def silhouette(p, cx, by, h, pose=0, ink=INK, offset=B):
    """Homme de dos qui marche, en aplat noir ; double décalé en bleu dessous (contre-jour riso)."""
    u = h / 8.0
    sw = 0.18 * u * (1 if pose else -1) if pose in (0, 1) else 0.0      # pose 2 : debout, immobile
    head = ell(cx, by - 7.5 * u, 0.56 * u, 0.66 * u, 14)
    neck = [(cx - 0.26 * u, by - 7.1 * u), (cx + 0.26 * u, by - 7.1 * u), (cx + 0.3 * u, by - 6.6 * u), (cx - 0.3 * u, by - 6.6 * u)]
    torso = [(cx - 0.32 * u, by - 6.9 * u), (cx + 0.32 * u, by - 6.9 * u), (cx + 1.05 * u, by - 6.55 * u), (cx + 0.98 * u, by - 5.2 * u),
             (cx + 0.82 * u, by - 3.9 * u), (cx + 0.86 * u, by - 3.45 * u), (cx - 0.86 * u, by - 3.45 * u), (cx - 0.82 * u, by - 3.9 * u),
             (cx - 0.98 * u, by - 5.2 * u), (cx - 1.05 * u, by - 6.55 * u)]
    lift_l, lift_r = ((0.55 * u, 0) if pose == 1 else (0, 0.55 * u)) if pose in (0, 1) else (0, 0)
    legs = [[(cx - 0.42 * u, by - 3.6 * u), (cx - 0.5 * u, by - 1.9 * u - lift_l * 0.3), (cx - 0.46 * u, by - 0.15 * u - lift_l)],
            [(cx + 0.42 * u, by - 3.6 * u), (cx + 0.5 * u, by - 1.9 * u - lift_r * 0.3), (cx + 0.46 * u, by - 0.15 * u - lift_r)]]
    arms = [[(cx - 0.95 * u, by - 6.3 * u), (cx - 1.22 * u - sw, by - 4.85 * u), (cx - 1.16 * u - 1.6 * sw, by - 3.5 * u)],
            [(cx + 0.95 * u, by - 6.3 * u), (cx + 1.22 * u + sw, by - 4.85 * u), (cx + 1.16 * u + 1.6 * sw, by - 3.5 * u)]]

    def body(col, tr=""):
        s = f'<g{tr}>'
        s += f'<path d="{sm(head, n=4)}" fill="{col}"/><path d="{poly(neck, True)}" fill="{col}"/><path d="{p.hand(torso, 0.6, True)}" fill="{col}"/>'
        for lg in legs:
            s += f'<path d="{sm(lg, n=4)}" fill="none" stroke="{col}" stroke-width="{0.62 * u:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
            fx, fy = lg[-1]
            s += f'<path d="{sm(ell(fx, fy + 0.05 * u, 0.36 * u, 0.2 * u, 10), n=3)}" fill="{col}"/>'
        for a in arms:
            s += f'<path d="{sm(a, n=4)}" fill="none" stroke="{col}" stroke-width="{0.44 * u:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
        return s + '</g>'
    if offset:
        p.raw(body(offset, f' transform="translate({-DX * 1.2},{-DY * 0.5})" filter="url(#spk)"'))
    p.raw(body(ink))


# ================================================================ PLAN 1 : le télégramme
def desk():
    p = Pen(101)
    p.raw(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#dots2)" filter="url(#spk)"/>')
    # lumière du store vénitien : bandes jaunes en diagonale
    for k in range(-3, 9):
        x0 = k * 190
        band = [(x0, -40), (x0 + 110, -40), (x0 + 110 + 520, H + 40), (x0 + 520, H + 40)]
        p.fill(p.hand(band, 3, True), Y, offset=False)
        p.line([(x0 + 110, -40), (x0 + 630, H + 40)], 2.4, 2.5)
    # grain du bois du bureau
    for y in range(40, H, 46):
        p.line([(-20, y), (300, y + 8), (640, y - 6), (W + 20, y + 4)], 1.8, 3.2, dash="30 14")
    # buvard, plume, encrier
    p.el(p.hand([(60, 1080), (420, 1060), (440, 1320), (70, 1340)], 2, True), B, True, 5)
    p.el(p.hand(ell(900, 250, 70, 34, 16), 1, True), None, True, 5)
    p.el(p.hand([(830, 250), (970, 250), (960, 150), (840, 150)], 1, True), B, True, 5)
    p.raw(f'<path d="{sm(ell(900, 150, 60, 20, 14), n=3)}" fill="{INK}"/>')
    p.line([(760, 120), (900, 160)], 6, 0.8)
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#papier)"/>')
    return p.svg()


def telegram(stage):
    p = Pen(102)
    x0, y0, x1, y1 = 120, 300, 960, 1060
    p.el(p.hand([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 1.6, True), Y, True, 6)
    p.fill(p.hand([(x0 + 2, y0 + 2), (x1 - 2, y0 + 2), (x1 - 2, y0 + 120), (x0 + 2, y0 + 120)], 1, True), B, offset=False)
    p.line([(x0, y0 + 120), (x1, y0 + 120)], 5, 1)
    p.raw(f'<text x="{(x0 + x1) / 2 + 30}" y="{y0 + 84}" text-anchor="middle" font-family="Liberation Sans Narrow, sans-serif" font-weight="700" font-size="64" letter-spacing="10" fill="{WHITE}">TÉLÉGRAMME</text>')
    # cases et lignes du formulaire
    for i, (lab, w) in enumerate((("ORIGINE", 260), ("N°", 120), ("MOTS", 120), ("DÉPOSÉ LE", 200))):
        xs = x0 + 40 + sum((260, 120, 120, 200)[:i]) + i * 20
        p.el(p.hand([(xs, y0 + 150), (xs + w, y0 + 150), (xs + w, y0 + 230), (xs, y0 + 230)], 0.8, True), None, True, 2.6, base=False)
        p.raw(f'<text x="{xs + 10}" y="{y0 + 172}" font-family="Liberation Sans Narrow, sans-serif" font-size="17" fill="{INK}">{lab}</text>')
    p.raw(f'<text x="{x0 + 60}" y="{y0 + 216}" font-family="Liberation Mono, monospace" font-weight="700" font-size="30" fill="{INK}">MARENGO</text>')
    p.raw(f'<text x="{x0 + 470}" y="{y0 + 216}" font-family="Liberation Mono, monospace" font-weight="700" font-size="30" fill="{INK}">6</text>')
    for k in range(6):
        p.line([(x0 + 40, y0 + 300 + k * 64), (x1 - 40, y0 + 300 + k * 64)], 1.6, 1.2, dash="3 9")
    # tampon de la poste
    p.el(p.hand(ell(x1 - 150, y1 - 140, 95, 95, 20), 1, True), None, True, 4, base=False, ink=B)
    p.el(p.hand(ell(x1 - 150, y1 - 140, 70, 70, 18), 0.8, True), None, True, 2.4, base=False, ink=B)
    p.raw(f'<text x="{x1 - 150}" y="{y1 - 132}" text-anchor="middle" font-family="Liberation Sans Narrow, sans-serif" font-weight="700" font-size="30" fill="{B}" transform="rotate(-14 {x1 - 150} {y1 - 140})">ALGER</text>')
    # bandes tapées collées une à une
    lines = ["MÈRE DÉCÉDÉE.", "ENTERREMENT DEMAIN.", "SENTIMENTS DISTINGUÉS."]
    for i, t in enumerate(lines[:stage]):
        yy = y0 + 330 + i * 120
        wbar = 40 + len(t) * 33
        tilt = (-1.2, 0.8, -0.6)[i]
        g = p.hand([(x0 + 60, yy - 50), (x0 + 60 + wbar, yy - 50), (x0 + 60 + wbar, yy + 22), (x0 + 60, yy + 22)], 0.8, True)
        p.raw(f'<g transform="rotate({tilt} {x0 + 60} {yy})"><path d="{g}" fill="{WHITE}" stroke="{INK}" stroke-width="2.4"/>'
              f'<text x="{x0 + 80}" y="{yy}" font-family="Liberation Mono, monospace" font-weight="700" font-size="54" fill="{INK}">{t}</text></g>')
    # la main qui tient le télégramme : manche bleue, poignet de chemise, main en silhouette, pouce sur le papier
    sleeve = [(-60, 1150), (150, 1060), (210, 1190), (-30, 1330)]
    p.el(p.hand(sleeve, 1.2, True), "url(#hatch2)", True, 6, offset=False)
    cuff = [(150, 1060), (196, 1040), (256, 1166), (210, 1190)]
    p.el(p.hand(cuff, 0.8, True), None, True, 5)
    palm = [(190, 1050), (260, 1010), (330, 1030), (330, 1080), (290, 1140), (236, 1160)]
    thumb = [(250, 1030), (300, 990), (360, 978), (392, 990), (380, 1012), (330, 1026), (300, 1050)]
    for shp in (palm, thumb):
        d = sm(shp + [shp[0]], n=4)
        p.raw(f'<path d="{d}" fill="{B}" transform="translate({-DX},{-DY})" filter="url(#spk)"/><path d="{d}" fill="{INK}"/>')
    return p.svg()


# ================================================================ PLAN 2 : de dos devant le mur blanc
def wall_bg():
    p = Pen(201)
    p.raw(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')
    p.raw(f'<rect width="{W}" height="520" fill="{Y}" filter="url(#spk)"/>')
    p.raw(f'<rect width="{W}" height="520" fill="url(#dots1b)"/>')
    # soleil en haut à droite, coupé par le cadre
    p.el(p.hand(ell(930, 80, 170, 170, 24), 1.4, True), WHITE, True, 6, offset=False)
    for k in range(14):
        a = math.radians(100 + k * 12)
        p.line([(930 + math.cos(a) * 200, 80 + math.sin(a) * 200), (930 + math.cos(a) * 270, 80 + math.sin(a) * 270)], 5, 1.5)
    # le mur à créneaux (comme la couverture), passé à la chaux
    top = 470
    pts = [(-20, top + 40)]
    x = -20
    while x < W + 40:
        pts += [(x, top + 40), (x, top - 30), (x + 70, top - 30), (x + 70, top + 40)]
        x += 120
    pts += [(W + 40, top + 40), (W + 40, 1090), (-20, 1090)]
    p.el(p.hand(pts, 1.4, True), None, True, 6)
    # joints de pierre, lâches
    for row in range(8):
        yy = top + 70 + row * 74
        off = (row % 2) * 60
        p.line([(-10, yy), (W + 10, yy + 6)], 2, 3)
        for xx in range(off, W, 140):
            p.line([(xx, yy), (xx + 6, yy + 70)], 2, 2.5)
    # ombre au pied du mur, éclats de chaux, fissures
    p.fill(p.hand([(-20, 980), (W + 20, 980), (W + 20, 1090), (-20, 1090)], 2, True), "url(#hatch2)", offset=False)
    for (a, b, c) in (((180, 620), (220, 690), (200, 760)), ((760, 560), (720, 640), (750, 700)), ((960, 780), (1000, 860), (990, 930))):
        p.line([a, b, c], 3, 1.5)
    for (cx, cy, rx, ry) in ((330, 840, 60, 34), (840, 900, 80, 40), (90, 700, 50, 30)):
        p.el(p.hand(ell(cx, cy, rx, ry, 12), 3, True), "url(#dots2)", True, 3, offset=False)
    # porte en arc, noire
    arch = [(600, 1090), (600, 820), (640, 770), (700, 750), (760, 770), (800, 820), (800, 1090)]
    p.el(p.hand(arch, 1, True), B, True, 6)
    p.raw(f'<path d="{p.hand([(620, 1090), (620, 830), (660, 790), (700, 778), (740, 790), (780, 830), (780, 1090)], 1, True)}" fill="{INK}"/>')
    # route poussiéreuse
    p.raw(f'<rect y="1090" width="{W}" height="300" fill="url(#dots1)" filter="url(#spk)"/>')
    p.line([(-20, 1090), (W + 20, 1096)], 6, 1.5)
    for y in (1170, 1250, 1320):
        p.line([(80, y), (300, y - 4)], 2.2, 2, dash="8 16"); p.line([(600, y + 10), (900, y + 6)], 2.2, 2, dash="8 16")
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#papier)"/>')
    return p.svg()


def meursault_back(pose):
    p = Pen(202)
    # ombre portée au sol, longue, vers la gauche (soleil en haut à droite)
    sh = [(470, 1290), (560, 1290), (330, 1340), (120, 1360), (140, 1330)]
    p.raw(f'<path d="{p.hand(sh, 3, True)}" fill="{B}" opacity="0.9" filter="url(#spk)"/>')
    silhouette(p, 520, 1290, 780, pose)
    return p.svg()


# ================================================================ PLAN 3 : le soleil
def sun_bg():
    p = Pen(301)
    p.raw(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#dots1)" filter="url(#spk)"/>')
    # vagues de chaleur
    for y in range(80, 1020, 70):
        pts = [(x, y + 10 * math.sin(x / 70 + y)) for x in range(-20, W + 40, 60)]
        p.line(pts, 2.4, 1.5, dash="40 22")
    # la mer en bas, et l'horizon
    p.fill(p.hand([(-20, 1080), (W + 20, 1080), (W + 20, H + 20), (-20, H + 20)], 1.5, True), B)
    p.line([(-20, 1080), (W + 20, 1078)], 6, 1)
    for k in range(9):
        y = 1120 + k * 28
        for x in range(-20 + (k % 2) * 40, W, 120):
            p.line([(x, y), (x + 30, y - 6), (x + 60, y)], 3, 0.6, ink=WHITE if k % 3 else INK)
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#papier)"/>')
    return p.svg()


def sun(scale, spin):
    p = Pen(302)
    cx, cy, R = 540, 560, 300 * scale
    # rayons effilés
    for k in range(18):
        a = math.radians(k * 20 + spin)
        r0, r1 = R + 30, R + (150 if k % 2 else 230) * scale
        da = math.radians(4.5 if k % 2 else 6.5)
        tri = [(cx + math.cos(a - da) * r0, cy + math.sin(a - da) * r0), (cx + math.cos(a) * r1, cy + math.sin(a) * r1),
               (cx + math.cos(a + da) * r0, cy + math.sin(a + da) * r0)]
        p.el(p.hand(tri, 1.2, True), Y, True, 5)
    p.el(p.hand(ell(cx, cy, R, R, 28), 2, True), Y, True, 8)
    p.raw(f'<path d="{p.hand(ell(cx, cy, R, R, 28), 2, True)}" fill="url(#dots1b)"/>')
    for rr in (0.78, 0.55, 0.3):
        p.line(ell(cx, cy, R * rr, R * rr, 22) + [ell(cx, cy, R * rr, R * rr, 22)[0]], 3, 2.5, dash="18 14" if rr != 0.3 else None)
    p.line([(cx - R * 0.55, cy - R * 0.62), (cx - R * 0.2, cy - R * 0.85)], 12, 1, ink=WHITE)
    return p.svg()


# ================================================================ PLAN 4 : la route de l'asile de Marengo
def asylum_bg():
    p = Pen(401)
    p.raw(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')
    p.raw(f'<rect width="{W}" height="430" fill="url(#dots1b)" filter="url(#spk)"/>')
    p.el(p.hand(ell(180, 150, 80, 80, 18), 1, True), WHITE, True, 5, offset=False)
    # collines bleues
    hills = [(-20, 460), (160, 380), (330, 430), (520, 350), (760, 420), (920, 370), (W + 20, 430), (W + 20, 600), (-20, 600)]
    p.el(p.hand(hills, 2, True), "url(#hatch2)", True, 5, offset=False)
    # l'asile : murs blancs, toit de tuiles, petites fenêtres
    bx0, bx1, by0, by1 = 560, 960, 470, 640
    p.el(p.hand([(bx0, by0), (bx1, by0), (bx1, by1), (bx0, by1)], 1, True), None, True, 5)
    p.el(p.hand([(bx0 - 30, by0), (bx0 + 40, by0 - 80), (bx1 - 40, by0 - 80), (bx1 + 30, by0)], 1, True), "url(#hatch1)", True, 5, offset=False)
    for x in range(bx0 + 40, bx1 - 20, 70):
        p.el(p.hand([(x, by0 + 40), (x + 30, by0 + 40), (x + 30, by0 + 90), (x, by0 + 90)], 0.6, True), B, True, 3)
    p.el(p.hand([(740, by1), (740, by0 + 100), (790, by0 + 100), (790, by1)], 0.6, True), None, True, 3)
    p.raw(f'<path d="{p.hand([(744, by1), (744, by0 + 104), (786, by0 + 104), (786, by1)], 0.6, True)}" fill="{INK}"/>')
    # champs
    p.raw(f'<path d="{p.hand([(-20, 600), (W + 20, 600), (W + 20, H + 20), (-20, H + 20)], 2, True)}" fill="url(#dots1)"/>')
    for k in range(10):
        y = 650 + k * 70
        p.line([(-20, y), (W + 20, y + 30)], 2, 3, dash="6 18")
    # la route blanche qui serpente jusqu'à l'asile
    road_l = [(760, 640), (690, 720), (520, 820), (420, 940), (300, 1120), (180, H + 20)]
    road_r = [(810, 640), (790, 720), (660, 820), (600, 940), (560, 1120), (560, H + 20)]
    p.raw(f'<path d="{sm(road_l + road_r[::-1], n=6)}" fill="{PAPER}"/>')
    p.line(road_l, 5, 2); p.line(road_r, 5, 2)
    for (x, y) in ((560, 860), (450, 1020), (380, 1200), (690, 760)):
        p.line([(x, y), (x + 40, y - 4)], 2, 1.5)
    # cyprès noirs, flammes, avec leur double bleu
    for (x, y, h) in ((120, 980, 420), (230, 900, 330), (900, 940, 380), (990, 880, 300), (470, 640, 160), (960, 650, 150)):
        cyp = [(x, y - h), (x + h * 0.13, y - h * 0.62), (x + h * 0.11, y - h * 0.2), (x + h * 0.05, y), (x - h * 0.05, y), (x - h * 0.11, y - h * 0.2), (x - h * 0.13, y - h * 0.62)]
        p.raw(f'<path d="{p.hand(cyp, 1.5, True)}" fill="{B}" transform="translate({DX},{DY})" filter="url(#spk)"/>')
        p.raw(f'<path d="{p.hand(cyp, 1.5, True)}" fill="{INK}"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#papier)"/>')
    return p.svg()


def cortege(step):
    """Corbillard et petit cortège sur la route ; avance un peu à chaque image."""
    p = Pen(402)
    dx = step * 7
    gx, gy = 600 + dx * 0.7, 830 - dx * 0.5
    # corbillard : caisse noire, cheval
    car = [(gx, gy - 70), (gx + 120, gy - 70), (gx + 126, gy - 6), (gx - 4, gy - 6)]
    p.raw(f'<path d="{p.hand(car, 0.6, True)}" fill="{INK}"/>')
    p.raw(f'<path d="{sm([(gx + 10, gy - 70), (gx + 60, gy - 96), (gx + 110, gy - 70)], n=4)}" fill="{INK}"/>')
    for wx in (gx + 18, gx + 104):
        p.el(p.hand(ell(wx, gy, 18, 18, 12), 0.4, True), None, True, 4, base=False)
    horse = [(gx + 130, gy - 50), (gx + 190, gy - 56), (gx + 214, gy - 84), (gx + 232, gy - 78), (gx + 214, gy - 46), (gx + 206, gy), (gx + 196, gy), (gx + 192, gy - 30), (gx + 150, gy - 30), (gx + 146, gy), (gx + 136, gy)]
    p.raw(f'<path d="{p.hand(horse, 0.5, True)}" fill="{INK}"/>')
    # les marcheurs en file : petites silhouettes, Pérez à la traîne
    walkers = [(gx - 30, gy + 36, 110), (gx - 80, gy + 70, 118), (gx - 130, gy + 108, 124), (gx - 185, gy + 160, 132), (gx - 250, gy + 290, 122)]
    for i, (x, y, h) in enumerate(walkers):
        silhouette(p, x, y, h, (int(step) + i) % 2, offset=Y)
    # parapluie blanc du directeur, chapeau du prêtre
    x, y, h = walkers[1]
    p.raw(f'<path d="M{x - 30},{y - h * 0.86} q30,-34 60,0 z" fill="{WHITE}" stroke="{INK}" stroke-width="3"/>')
    return p.svg()




# ################################################################ BIBLIOTHÈQUE DE L'ÉPISODE (L'Étranger seulement)
def place(x, y, s=1.0, a=0.0, cx=540, cy=560):
    """Transformation qui pose un dessin centré en (cx, cy) au point (x, y), tourné de a°, à l'échelle s."""
    return f"translate({x} {y}) rotate({a}) scale({s}) translate({-cx} {-cy})"


def drop(p, x, y, r, col=WHITE, lw=3):
    """Goutte (sueur, eau) : pointe en haut."""
    pts = [(x, y - r * 2.1), (x + r * 0.75, y - r * 0.6), (x + r, y + r * 0.1), (x + r * 0.6, y + r * 0.8), (x, y + r),
           (x - r * 0.6, y + r * 0.8), (x - r, y + r * 0.1), (x - r * 0.75, y - r * 0.6)]
    p.raw(f'<path d="{sm(pts, n=4)}" fill="{col}" stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round"/>')


# ================================================================ MARIE (même tête dans tous les plans)
# Repère : visage centré en (540, 530), menton à y 705, cou jusqu'à 790. Cheveux bruns ondulés aux épaules
# (raie à gauche, vague sur le front), lèvres foncées, trame jaune aux joues, ombre bleue à droite.
M_FACE = [(540, 355), (615, 372), (662, 420), (675, 495), (668, 570), (640, 640), (590, 690), (540, 705), (490, 690),
          (440, 640), (412, 570), (405, 495), (418, 420), (465, 372)]


def marie_head(p, mood="calm", wet=False, blink=False):
    """mood : calm (yeux ouverts, bouche fermée) | laugh (yeux plissés, bouche ouverte). wet : cheveux mouillés."""
    # cheveux, masse arrière
    if wet:
        back = [(540, 318), (640, 330), (705, 392), (718, 490), (712, 600), (726, 700), (708, 790), (690, 830), (672, 770),
                (655, 820), (630, 760), (600, 720), (480, 720), (450, 760), (425, 820), (408, 770), (390, 830), (372, 790),
                (354, 700), (368, 600), (362, 490), (375, 392), (440, 330)]
    else:
        back = [(540, 295), (650, 315), (720, 385), (748, 470), (726, 540), (752, 610), (734, 690), (760, 740), (718, 786),
                (668, 770), (640, 796), (604, 720), (480, 720), (440, 796), (412, 770), (362, 786), (320, 740), (346, 690),
                (328, 610), (354, 540), (332, 470), (360, 385), (430, 315)]
    p.raw(f'<path d="{p.hand(back, 0.8, True)}" fill="{Y}" transform="translate({DX},{DY})" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(back, 0.8, True)}" fill="{INK}"/>')
    # cou
    neck = [(498, 680), (582, 680), (588, 800), (492, 800)]
    p.el(p.hand(neck, 0.6, True), None, True, 5)
    p.raw(f'<path d="{sm([(560, 690), (584, 690), (588, 790), (566, 790)], n=3)}" fill="{B}" filter="url(#spk)"/>')
    # visage : papier, ombre bleue décalée sur le bord droit seulement
    fd = p.hand(M_FACE, 0.6, True)
    p.raw(f'<path d="{fd}" fill="{B}" transform="translate({DX},{DY})" filter="url(#spk)"/>')   # double bleu décalé, dessous
    p.el(fd, None, True, 5)                                                                       # visage papier
    for cx in (468, 616):
        p.raw(f'<path d="{sm(ell(cx, 596, 26, 17, 12), n=3)}" fill="url(#dots1)" opacity="0.85"/>')
    # sourcils
    if mood == "calm":     # sourcils un peu levés au milieu : elle pose une question
        p.line([(456, 482), (486, 472), (522, 468)], 5, 0.4)
        p.line([(560, 468), (596, 472), (626, 482)], 5, 0.4)
    else:
        p.line([(452, 478), (488, 470), (526, 476)], 5.5, 0.4)
        p.line([(556, 476), (594, 470), (630, 478)], 5.5, 0.4)
    # yeux
    for ex in (490, 594):
        if mood == "laugh":
            p.line([(ex - 32, 528), (ex, 506), (ex + 32, 528)], 6.5, 0.4)
            p.line([(ex - 26, 548), (ex + 26, 550)], 2.2, 0.8, dash="4 8")
        elif blink:
            p.line([(ex - 32, 522), (ex, 532), (ex + 32, 522)], 6.5, 0.4)
        else:
            # œil en amande ouvert, l'iris coupé par la paupière du haut (regard posé, pas fixe)
            p.raw(f'<path d="{sm([(ex - 30, 522), (ex - 10, 508), (ex + 12, 508), (ex + 30, 520), (ex + 10, 534), (ex - 12, 534)], n=3)}" fill="{WHITE}"/>')
            p.raw(f'<circle cx="{ex + 1}" cy="{520}" r="12" fill="{INK}"/>')
            p.raw(f'<circle cx="{ex + 6}" cy="{515}" r="3.5" fill="{WHITE}"/>')
            p.raw(f'<path d="M{ex - 34},{506} L{ex + 34},{506} L{ex + 34},{510} Q{ex},{502} {ex - 34},{512} Z" fill="{PAPER}"/>')
            p.line([(ex - 32, 523), (ex - 12, 508), (ex + 12, 507), (ex + 32, 519)], 7, 0.3)
            p.line([(ex - 22, 535), (ex, 538), (ex + 20, 534)], 2.4, 0.3)
            p.line([(ex + 32, 519), (ex + 41, 511)], 3.2, 0.2)
    # nez
    p.line([(548, 528), (560, 586), (548, 600)], 4.5, 0.5)
    p.line([(526, 598), (536, 604)], 4, 0.3)
    # bouche
    if mood == "laugh":
        mo = [(494, 628), (540, 620), (590, 628), (578, 668), (540, 690), (504, 668)]
        p.raw(f'<path d="{sm(mo, n=4)}" fill="{INK}"/>')
        p.raw(f'<path d="{sm([(504, 632), (540, 626), (580, 632), (574, 646), (540, 642), (508, 646)], n=3)}" fill="{WHITE}"/>')
    else:
        lips = [(514, 642), (530, 633), (542, 637), (556, 633), (572, 642), (556, 654), (528, 654)]
        p.raw(f'<path d="{sm(lips, n=4)}" fill="{INK}"/>')
        p.line([(510, 643), (542, 646), (576, 643)], 2, 0.3, ink=WHITE)
    # frange : vague sur le front (sèche) ou mèches collées (mouillée)
    if wet:
        fr = [(408, 476), (414, 400), (462, 350), (540, 332), (624, 350), (674, 404), (682, 480), (660, 440), (630, 412),
              (590, 400), (560, 410), (520, 404), (480, 416), (446, 440)]
    else:
        fr = [(402, 470), (410, 398), (460, 343), (540, 320), (630, 338), (688, 400), (694, 470), (664, 428), (612, 398),
              (560, 396), (530, 430), (492, 400), (452, 425), (424, 470)]
    p.raw(f'<path d="{p.hand(fr, 0.5, True)}" fill="{INK}"/>')
    if wet:     # mèches collées sur le front et les tempes
        for st in ([(560, 404), (548, 440), (552, 470)], [(470, 420), (446, 470), (444, 520)], [(640, 420), (660, 480), (664, 530)]):
            p.raw(f'<path d="{taper_d(st, 16, "start")}" fill="{INK}"/>')
    # tailles claires dans les cheveux (ondulations)
    waves = ([[(420, 420), (460, 372), (520, 352)], [(600, 352), (650, 380), (676, 430)], [(372, 520), (380, 610), (366, 700)],
              [(708, 520), (700, 610), (716, 700)], [(340, 650), (360, 720), (400, 760)], [(740, 650), (720, 720), (680, 760)]] if not wet else
             [[(430, 410), (470, 366), (520, 350)], [(604, 360), (648, 390), (668, 440)], [(384, 520), (386, 640), (396, 780)],
              [(696, 520), (694, 640), (684, 780)]])
    for w in waves:
        cut(p, w, 7, WHITE)
    if wet:
        for (x, y, r) in ((398, 862, 9), (692, 868, 9), (548, 474, 7), (650, 612, 6)):
            drop(p, x, y, r, WHITE, 2.4)


def marie_bust(p, dress="dress"):
    """Épaules et haut du corps : dress = robe à pois bleus et col blanc | swim = maillot noir à bretelles."""
    bust = [(492, 770), (588, 770), (700, 815), (792, 875), (834, 1000), (846, 1130), (234, 1130), (246, 1000), (288, 875), (380, 815)]
    if dress == "swim":
        p.el(p.hand(bust, 0.8, True), None, True, 5)
        p.raw(f'<path d="{sm([(700, 815), (792, 875), (834, 1000), (846, 1130), (760, 1130), (780, 1000), (740, 880)], n=4)}" fill="{B}" filter="url(#spk)"/>')
        suit = [(250, 1010), (380, 980), (540, 1010), (700, 980), (830, 1010), (846, 1130), (234, 1130)]
        p.raw(f'<path d="{p.hand(suit, 0.6, True)}" fill="{B}" transform="translate({DX},{DY})" filter="url(#spk)"/>')
        p.raw(f'<path d="{p.hand(suit, 0.6, True)}" fill="{INK}"/>')
        for x0, x1 in ((380, 420), (700, 660)):
            p.line([(x0, 840), (x1, 990)], 12, 0.6, ink=INK)
        p.line([(470, 868), (540, 900), (610, 868)], 3, 1.2)   # clavicules
    else:
        p.el(p.hand(bust, 0.8, True), "url(#dots2)", True, 5, offset=False)
        p.raw(f'<path d="{p.hand(bust, 0.8, True)}" fill="{B}" transform="translate({DX},{DY})" opacity="0.35" filter="url(#spk)"/>')
        collar = [(470, 790), (540, 850), (610, 790), (660, 820), (600, 900), (540, 880), (480, 900), (420, 820)]
        p.el(p.hand(collar, 0.5, True), None, True, 4.5)
        p.raw(f'<path d="{sm([(498, 780), (582, 780), (540, 840)], n=3)}" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>')
        for k in range(3):
            p.raw(f'<circle cx="540" cy="{930 + k * 60}" r="9" fill="{WHITE}" stroke="{INK}" stroke-width="3"/>')


# ================================================================ LA MORGUE DE L'ASILE (plans 5 et 6)
def morgue_wall(p):
    """Mur blanchi à la chaux sous la verrière : lumière jaune en bandes verticales."""
    p.raw(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')
    for k in range(5):
        x0 = 60 + k * 230
        p.fill(p.hand([(x0, -20), (x0 + 120, -20), (x0 + 170, H + 20), (x0 + 50, H + 20)], 3, True), "url(#dots1)", offset=False)
    for pts in (((140, 260), (180, 320), (160, 380), (200, 440)), ((880, 380), (850, 440), (870, 500)), ((420, 200), (460, 240), (450, 300))):
        p.line(list(pts), 2.4, 1.2)


# ================================================================ PLAN 5 : les vis du cercueil fermé
def lid_bg():
    p = Pen(501)
    morgue_wall(p)
    # le couvercle verni, sombre, en diagonale ; reflets de la verrière taillés en clair
    lid = [(-60, 330), (W + 60, 60), (W + 60, 1180), (-60, 1420)]
    p.raw(f'<path d="{p.hand(lid, 2, True)}" fill="{B}" transform="translate({DX * 1.5},{DY * 1.5})" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(lid, 2, True)}" fill="{INK}"/>')
    for k in range(14):
        y0 = 400 + k * 70
        pts = [(-40, y0 + 10 * math.sin(k)), (300, y0 - 60), (700, y0 - 160 + 12 * math.cos(k)), (W + 40, y0 - 250)]
        p.line(pts, 1.8, 2.2, ink=B if k % 3 else PAPER, dash="60 30" if k % 2 else "120 40")
    for (a, b) in (((120, 520), (620, 400)), ((260, 1160), (900, 990)), ((560, 1000), (1000, 880))):
        cut(p, [a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 6), b], 14, Y)
    # baguette moulurée le long du bord, et ses vis déjà serrées
    p.line([(-40, 420), (W + 40, 150)], 6, 1.5, ink=PAPER)
    p.line([(-40, 470), (W + 40, 200)], 3, 1.5, ink=B)
    for (x, y) in ((140, 395), (900, 200)):
        p.el(p.hand(ell(x, y, 30, 26, 12), 0.6, True), Y, True, 4)
        p.line([(x - 18, y + 8), (x + 18, y - 8)], 5, 0.3)
    p.raw(grain())
    return p.svg()


def screw(t):
    """La vis en gros plan : la fente tourne d'un quart de tour et la tête s'enfonce (plan joué une fois)."""
    p = Pen(502)
    cx, cy, r = 520, 720, 175
    a = 15 + 95 * (1 - (1 - t) ** 2)              # ralentit en fin de course
    sink = 1 - 0.75 * t
    # collerette de bois soulevée autour de la vis (disparaît quand la vis est serrée)
    if sink > 0.3:
        p.raw(f'<path d="{p.hand(ell(cx + 10, cy + 14, r + 34 * sink, (r + 34 * sink) * 0.9, 24), 1, True)}" fill="{B}" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(ell(cx, cy, r + 20, r * 0.9 + 18, 24), 1, True)}" fill="{INK}"/>')
    # tête en laiton : jaune tramé, trait d'encre
    head = p.hand(ell(cx, cy - 16 * sink, r, r * 0.9, 26), 1.2, True)
    p.el(head, Y, True, 7)
    p.raw(f'<path d="{head}" fill="url(#dots1b)"/>')
    p.line([(cx - r * 0.55, cy - r * 0.5), (cx - r * 0.1, cy - r * 0.78)], 14, 0.8, ink=WHITE)
    # la fente
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a)) * 0.9
    L, w = r * 0.92, 26
    sl = [(cx - L * ca - w * sa, cy - 16 * sink - L * sa + w * ca), (cx + L * ca - w * sa, cy - 16 * sink + L * sa + w * ca),
          (cx + L * ca + w * sa, cy - 16 * sink + L * sa - w * ca), (cx - L * ca + w * sa, cy - 16 * sink - L * sa - w * ca)]
    p.raw(f'<path d="{p.hand(sl, 0.8, True)}" fill="{INK}"/>')
    # flèches de rotation tant qu'elle tourne
    if t < 0.85:
        for k in (0, 1):
            a0 = math.radians(a + 200 + 180 * k)
            arc = [(cx + math.cos(a0 + j * 0.16) * (r + 70), cy + math.sin(a0 + j * 0.16) * (r + 62)) for j in range(6)]
            p.line(arc, 8, 0.8)
            ex, ey = arc[-1]
            tx, ty = -math.sin(a0 + 0.8), math.cos(a0 + 0.8)
            p.line([(ex - 26 * tx + 18 * ty, ey - 26 * ty - 18 * tx), (ex, ey), (ex - 26 * tx - 18 * ty, ey - 26 * ty + 18 * tx)], 8, 0.5)
    else:
        motion_lines(p, [((cx - r - 70, cy - 40), (cx - r - 30, cy - 30)), ((cx + r + 30, cy - 50), (cx + r + 74, cy - 64)),
                         ((cx - 30, cy - r - 60), (cx - 20, cy - r - 100))], 7)
    return p.svg()


# ================================================================ PLAN 6 : café au lait et cigarette près du cercueil
def vigil_bg():
    p = Pen(601)
    morgue_wall(p)
    # la verrière en haut
    p.raw(f'<path d="{p.hand([(-20, -20), (W + 20, -20), (W + 20, 150), (-20, 190)], 1.5, True)}" fill="{Y}" filter="url(#spk)"/>')
    for x in range(-20, W + 40, 135):
        p.line([(x, -20), (x + 10, 175)], 6, 1)
    p.line([(-20, 190), (W + 20, 150)], 8, 1)
    p.line([(-20, 80), (W + 20, 64)], 4, 1)
    # le cercueil sur ses tréteaux, à droite, coupé par le cadre
    # la bière vue de côté : couvercle en pente, flanc qui s'évase puis se resserre
    cof = [(520, 560), (600, 500), (W + 60, 470), (W + 60, 720), (600, 730), (530, 690)]
    p.raw(f'<path d="{p.hand(cof, 1.2, True)}" fill="{B}" transform="translate({DX},{DY})" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(cof, 1.2, True)}" fill="{INK}"/>')
    p.line([(530, 600), (600, 560), (W + 40, 540)], 3, 1, ink=PAPER)
    cut(p, [(640, 520), (800, 506), (1000, 494)], 10, Y)
    for (x, y) in ((640, 545), (780, 538), (920, 530)):
        p.raw(f'<circle cx="{x}" cy="{y}" r="10" fill="{Y}" stroke="{PAPER}" stroke-width="2"/>')
    for x in (640, 980):     # les tréteaux, en X
        p.line([(x - 70, 730), (x + 60, 1010)], 10, 1.5)
        p.line([(x + 70, 730), (x - 60, 1010)], 10, 1.5)
        p.line([(x - 90, 732), (x + 90, 726)], 12, 1)
    # une couronne de feuilles posée contre le tréteau
    for k in range(18):
        a = 2 * math.pi * k / 18
        lx, ly = 820 + math.cos(a) * 70, 900 + math.sin(a) * 70
        p.el(p.hand(ell(lx, ly, 26, 12, 8, rot=math.degrees(a) + 90), 0.4, True), "url(#hatch2)" if k % 2 else B, True, 3)
    p.el(p.hand([(800, 960), (840, 960), (860, 1040), (820, 1020), (780, 1040)], 0.5, True), Y, True, 3)
    # la chaise paillée au premier plan (dossier, assise), sur laquelle sont posés la tasse et la cigarette
    seat = [(120, 920), (700, 900), (760, 1010), (60, 1040)]
    p.el(p.hand(seat, 1.2, True), "url(#hatch1)", True, 6, offset=False)
    for k in range(9):
        x = 140 + k * 66
        p.line([(x, 912), (x - 30, 1034)], 2, 1.2)
    for (x0, x1) in ((90, 70), (720, 750)):
        p.line([(x0, 1030), (x1, H + 20)], 14, 1)
    p.line([(130, 920), (110, 600)], 13, 1); p.line([(680, 902), (690, 590)], 13, 1)
    for y in (640, 720, 800):
        p.line([(114, y + 10), (688, y - 6)], 8, 1.5)
    # le sol carrelé
    for y in (1100, 1180, 1270):
        p.line([(-20, y), (W + 20, y - 10)], 2.4, 2)
    p.raw(grain())
    return p.svg()


def cup_cig(i):
    """Tasse de café au lait fumante et cigarette sur la soucoupe ; fumées qui ondulent (boucle)."""
    p = Pen(602)
    cx, cy = 400, 860
    # soucoupe
    p.el(p.hand(ell(cx, cy + 40, 230, 62, 24), 1, True), "url(#dots2)", True, 6)
    p.el(p.hand(ell(cx, cy + 34, 150, 38, 20), 0.6, True), None, True, 3, base=False)
    # tasse : corps papier, ombre bleue à droite, anse
    body = [(cx - 150, cy - 160), (cx + 150, cy - 160), (cx + 130, cy - 40), (cx + 80, cy + 20), (cx - 80, cy + 20), (cx - 130, cy - 40)]
    handle = [(cx + 140, cy - 130), (cx + 210, cy - 140), (cx + 236, cy - 90), (cx + 200, cy - 40), (cx + 130, cy - 50)]
    p.el(p.hand(handle, 0.6, False), None, True, 16, base=False)
    p.el(p.hand(body, 0.8, True), None, True, 6)
    p.raw(f'<path d="{sm([(cx + 70, cy - 160), (cx + 150, cy - 160), (cx + 130, cy - 40), (cx + 80, cy + 20), (cx + 40, cy + 20), (cx + 96, cy - 50)], n=4)}" fill="{B}" filter="url(#spk)"/>')
    p.line([(cx - 132, cy - 110), (cx + 132, cy - 110)], 4, 1, ink=Y)
    p.line([(cx - 128, cy - 96), (cx + 128, cy - 96)], 2, 1)
    # le café au lait : surface jaune tramée
    top = p.hand(ell(cx, cy - 160, 150, 34, 22), 0.6, True)
    p.el(top, None, True, 6)
    p.raw(f'<path d="{p.hand(ell(cx, cy - 156, 128, 24, 20), 0.6, True)}" fill="{Y}" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(ell(cx, cy - 156, 128, 24, 20), 0.6, True)}" fill="url(#dots2)" opacity="0.5"/>')
    # cigarette posée sur le bord de la soucoupe, braise jaune et cendre
    c0, c1 = (cx + 120, cy + 34), (cx + 330, cy - 10)
    p.el(p.hand([c0, c1, (c1[0] + 4, c1[1] + 22), (c0[0] + 4, c0[1] + 22)], 0.4, True), None, True, 4)
    p.raw(f'<path d="{p.hand([c0, (c0[0] + 60, c0[1] - 12), (c0[0] + 64, c0[1] + 10), (c0[0] + 4, c0[1] + 22)], 0.4, True)}" fill="url(#hatch1)"/>')
    p.raw(f'<path d="{sm([c1, (c1[0] + 16, c1[1] - 2), (c1[0] + 20, c1[1] + 20), (c1[0] + 4, c1[1] + 22)], n=3)}" fill="{Y}" stroke="{INK}" stroke-width="3"/>')
    # fumées : vapeur du café et fil de la cigarette
    ph = i * math.pi / 2
    for k, (x0, y0, amp, n, w) in enumerate(((cx - 40, cy - 200, 34, 5, 30), (c1[0] + 14, c1[1] - 10, 40, 7, 18))):
        pts = [(x0 + amp * math.sin(ph + j * 0.9 + k) * (0.4 + j * 0.2), y0 - j * 62) for j in range(n)]
        p.raw(f'<path d="{taper_d(pts, w, "mid")}" fill="{WHITE}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
        tip = pts[-1]
        p.el(p.hand(ell(tip[0] + amp * 0.5 * math.sin(ph), tip[1] - 30, w * 0.7, w * 0.5, 10), 0.6, True), None, True, 3, base=False, dash="14 10")
    return p.svg()


# ================================================================ PLAN 7 : au cimetière, sous le soleil
def cemetery_bg():
    p = Pen(701)
    p.raw(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')
    p.raw(f'<rect width="{W}" height="560" fill="{Y}" filter="url(#spk)"/>')
    p.raw(f'<rect width="{W}" height="560" fill="url(#dots1b)"/>')
    # soleil blanc en haut à gauche, rayons d'encre
    p.el(p.hand(ell(170, 120, 110, 110, 22), 1.2, True), WHITE, True, 6, offset=False)
    for k in range(12):
        a = math.radians(k * 30 + 8)
        p.line([(170 + math.cos(a) * 140, 120 + math.sin(a) * 140), (170 + math.cos(a) * 200, 120 + math.sin(a) * 200)], 5, 1.2)
    # vagues de chaleur
    for y in (300, 380, 460):
        p.line([(x, y + 8 * math.sin(x / 60)) for x in range(-20, W + 40, 60)], 2.4, 1.2, dash="34 22")
    # mur bas du cimetière, chaperon de tuiles
    p.el(p.hand([(-20, 520), (W + 20, 500), (W + 20, 640), (-20, 660)], 1.2, True), None, True, 5)
    p.el(p.hand([(-20, 500), (W + 20, 480), (W + 20, 522), (-20, 542)], 1, True), "url(#hatch2)", True, 5, offset=False)
    for x in range(40, W, 130):
        p.line([(x, 560), (x + 4, 650)], 2, 2)
    # croix et cyprès derrière le mur, avec leur double bleu
    for (x, y, h) in ((360, 560, 300), (760, 520, 260), (980, 540, 330)):
        cyp = [(x, y - h), (x + h * 0.13, y - h * 0.62), (x + h * 0.11, y - h * 0.2), (x + h * 0.05, y), (x - h * 0.05, y), (x - h * 0.11, y - h * 0.2), (x - h * 0.13, y - h * 0.62)]
        p.raw(f'<path d="{p.hand(cyp, 1.5, True)}" fill="{B}" transform="translate({DX},{DY})" filter="url(#spk)"/>')
        p.raw(f'<path d="{p.hand(cyp, 1.5, True)}" fill="{INK}"/>')
    for (x, y, s) in ((120, 720, 1.0), (240, 690, 0.8), (880, 700, 1.0), (980, 760, 1.2), (640, 670, 0.7)):
        cr = [(x - 8 * s, y), (x - 8 * s, y - 60 * s), (x - 34 * s, y - 60 * s), (x - 34 * s, y - 78 * s), (x - 8 * s, y - 78 * s),
              (x - 8 * s, y - 110 * s), (x + 8 * s, y - 110 * s), (x + 8 * s, y - 78 * s), (x + 34 * s, y - 78 * s),
              (x + 34 * s, y - 60 * s), (x + 8 * s, y - 60 * s), (x + 8 * s, y)]
        p.silhouette_fill(p.hand(cr, 0.6, True), back=B)
    # la terre sèche, tramée de jaune ; la fosse ouverte et son tas de terre
    p.raw(f'<path d="{p.hand([(-20, 650), (W + 20, 630), (W + 20, H + 20), (-20, H + 20)], 2, True)}" fill="url(#dots1)"/>')
    for k in range(8):
        y = 700 + k * 80
        p.line([(-20, y), (W + 20, y - 20)], 2, 3, dash="5 20")
    pit = [(560, 1130), (1010, 1100), (1070, 1280), (590, 1310)]
    p.el(p.hand(pit, 1.5, True), None, True, 6)
    p.raw(f'<path d="{p.hand([(575, 1145), (995, 1115), (1000, 1160), (585, 1190)], 1.2, True)}" fill="url(#hatch1)"/>')   # paroi du fond
    p.raw(f'<path d="{p.hand([(585, 1190), (1000, 1160), (1052, 1272), (600, 1298)], 1.2, True)}" fill="{INK}"/>')
    # le cercueil au fond de la fosse, ses vis
    p.raw(f'<path d="{p.hand([(660, 1230), (720, 1196), (960, 1182), (990, 1230), (940, 1264), (690, 1272)], 1, True)}" fill="{B}" filter="url(#spk)"/>')
    for x in (740, 840, 930):
        p.raw(f'<circle cx="{x}" cy="{1222 - (x - 740) * 0.06:.0f}" r="8" fill="{Y}" stroke="{INK}" stroke-width="2"/>')
    for (x, y) in ((640, 1300), (760, 1312), (900, 1300), (1020, 1290)):    # mottes au bord avant
        p.el(p.hand(ell(x, y, 34, 16, 10), 1, True), "url(#hatch1)", True, 4)
    mound = [(80, 1260), (200, 1150), (360, 1130), (470, 1200), (520, 1290)]
    p.el(p.hand(mound, 2, True), "url(#hatch1)", True, 6)
    p.line([(300, 1150), (340, 980)], 9, 1)                         # la pelle plantée
    p.el(p.hand([(290, 1140), (320, 1140), (330, 1200), (300, 1214), (280, 1196)], 0.6, True), None, True, 4)
    p.raw(grain())
    return p.svg()


def mourner(i):
    """Meursault de face, sans visage, immobile au bord de la fosse ; la sueur coule (boucle)."""
    p = Pen(702)
    cx, by, h = 440, 1110, 640
    p.raw(f'<path d="{p.hand(ell(cx, by + 6, 120, 18, 14), 2, True)}" fill="{B}" filter="url(#spk)"/>')
    silhouette(p, cx, by, h, 0)
    # gouttes de sueur qui glissent de la tête, une nouvelle place à chaque image
    u = h / 8.0
    hx, hy = cx, by - 7.5 * u
    for k in range(3):
        a = math.radians(-150 + k * 60 + i * 9)
        f = ((i + k) % 4) / 4
        x = hx + math.cos(a) * (0.9 * u + 40 * f)
        y = hy + math.sin(a) * 0.8 * u + 90 * f
        drop(p, x, y, 12 - 2 * f, WHITE, 3)

    return p.svg()


# ================================================================ PLAN 8 : la mer, deux nageurs
def sea_bg():
    p = Pen(801)
    p.raw(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')
    p.raw(f'<rect width="{W}" height="330" fill="url(#dots1b)" filter="url(#spk)"/>')
    p.el(p.hand(ell(860, 140, 90, 90, 18), 1, True), WHITE, True, 5, offset=False)
    # la mer
    sea = [(-20, 330), (W + 20, 320), (W + 20, 1110), (-20, 1130)]
    p.fill(p.hand(sea, 1.5, True), B, offset=False)
    p.line([(-20, 330), (W + 20, 320)], 6, 1)
    for k in range(14):
        y = 370 + k * 54
        sc = 0.5 + k * 0.08
        for x in range(-40 + (k % 2) * 50, W, int(150 * sc)):
            p.line([(x, y), (x + 26 * sc, y - 7 * sc), (x + 52 * sc, y)], 2 + sc * 2, 0.6, ink=WHITE if k % 3 else INK)
    # reflets du soleil sur l'eau
    for k in range(6):
        p.line([(800 - k * 14, 380 + k * 60), (900 + k * 10, 376 + k * 60)], 5, 1, ink=Y)
    # la bouée au loin, rayée
    p.el(p.hand(ell(780, 470, 40, 26, 14), 0.6, True), Y, True, 5)
    p.line([(760, 450), (770, 494)], 6, 0.3); p.line([(800, 448), (796, 492)], 6, 0.3)
    # le plongeoir de l'établissement de bains, à gauche
    for x in (60, 180):
        p.line([(x, 360), (x - 10, 800)], 10, 1)
    p.el(p.hand([(-20, 350), (240, 340), (240, 376), (-20, 386)], 0.8, True), "url(#hatch1)", True, 5, offset=False)
    p.line([(200, 340), (200, 250)], 4, 0.5)
    p.raw(f'<path d="{p.hand([(200, 250), (260, 266), (200, 284)], 0.5, True)}" fill="{Y}" stroke="{INK}" stroke-width="3"/>')
    # la plage au premier plan : sable tramé, serviette rayée, chapeau de paille
    p.raw(f'<path d="{p.hand([(-20, 1130), (W + 20, 1110), (W + 20, H + 20), (-20, H + 20)], 2, True)}" fill="{PAPER}"/>')
    p.raw(f'<path d="{p.hand([(-20, 1130), (W + 20, 1110), (W + 20, H + 20), (-20, H + 20)], 2, True)}" fill="url(#dots1)"/>')
    p.line([(-20, 1130), (W + 20, 1110)], 7, 1.5)
    for k in range(5):
        x = 80 + k * 46
        p.raw(f'<path d="{p.hand([(x, 1200), (x + 30, 1196), (x + 40, 1340), (x + 10, 1344)], 0.5, True)}" fill="{B if k % 2 else WHITE}" stroke="{INK}" stroke-width="3"/>')
    p.el(p.hand(ell(760, 1260, 140, 40, 18), 1, True), "url(#hatch1)", True, 5)          # chapeau de paille : bord
    crown = [(690, 1258), (700, 1200), (730, 1180), (790, 1180), (820, 1200), (830, 1258)]
    p.el(p.hand(crown, 0.8, True), "url(#hatch1)", True, 5)
    p.raw(f'<path d="{p.hand([(694, 1232), (826, 1232), (828, 1252), (692, 1252)], 0.5, True)}" fill="{B}"/>')
    p.raw(grain())
    return p.svg()


def swimmer(p, x, y, s, stroke_k, marie=False):
    """Nageur vu de loin : tête (Meursault tout noir, Marie visage papier sans traits et cheveux bruns), un bras hors de l'eau."""
    # ronds dans l'eau
    p.el(p.hand(ell(x, y + 18 * s, 70 * s, 18 * s, 16), 0.6, True), None, True, 4 * s, base=False, ink=WHITE)
    p.el(p.hand(ell(x - 10 * s, y + 26 * s, 110 * s, 26 * s, 18), 0.6, True), None, True, 3 * s, base=False, ink=WHITE, dash="20 16")
    # bras qui sort de l'eau en alternance
    # crawl vers la bouée (en haut à droite) : un bras passe au-dessus de la tête, l'autre est sous l'eau
    ph = stroke_k % 2
    if ph:
        arm = [(x - 34 * s, y), (x - 40 * s, y - 90 * s), (x + 30 * s, y - 120 * s), (x + 80 * s, y - 80 * s)]
    else:
        arm = [(x + 30 * s, y - 2 * s), (x + 70 * s, y - 80 * s), (x + 130 * s, y - 90 * s), (x + 150 * s, y - 50 * s)]
    p.raw(f'<path d="{sm(arm, False, n=4)}" fill="none" stroke="{B}" stroke-width="{24 * s:.1f}" stroke-linecap="round" stroke-linejoin="round" transform="translate({-DX},{-DY * 0.5})" filter="url(#spk)"/>')
    p.raw(f'<path d="{sm(arm, False, n=4)}" fill="none" stroke="{INK}" stroke-width="{22 * s:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')
    hx_, hy_ = arm[-1]
    p.raw(f'<path d="{sm(ell(hx_ + 6 * s, hy_ + 6 * s, 17 * s, 13 * s, 10, rot=50), n=3)}" fill="{INK}"/>')     # la main
    for k in range(4):
        drop(p, arm[1][0] + (k - 1.5) * 26 * s, arm[1][1] - 30 * s - (k % 2) * 20 * s, 6 * s, WHITE, 2)
    p.line([(x + 40 * s, y + 30 * s), (x + 110 * s, y + 20 * s)], 10 * s, 0.6, ink=INK, dash=f"{14 * s:.0f} {12 * s:.0f}")   # l'autre bras sous l'eau
    # tête
    head = ell(x, y - 20 * s, 36 * s, 40 * s, 14)
    if marie:   # cheveux bruns qui flottent derrière elle sur l'eau
        for k, dy in enumerate((-18, 0, 16)):
            st = [(x - 20 * s, y - 20 * s + dy * s), (x - 70 * s, y + (dy + 6) * s), (x - 120 * s, y + (dy - 4) * s), (x - 160 * s, y + (dy + 10) * s)]
            p.raw(f'<path d="{taper_d(st, 18 * s, "start")}" fill="{INK}"/>')
        p.raw(f'<path d="{sm(head, n=4)}" fill="{Y}" transform="translate({-DX},{-DY * 0.5})" filter="url(#spk)"/>')
        p.raw(f'<path d="{sm(head, n=4)}" fill="{INK}"/>')
        cut(p, [(x - 20 * s, y - 46 * s), (x + 4 * s, y - 56 * s), (x + 24 * s, y - 44 * s)], 6 * s, WHITE)
    else:
        p.raw(f'<path d="{sm(head, n=4)}" fill="{B}" transform="translate({-DX},{-DY * 0.5})" filter="url(#spk)"/>')
        p.raw(f'<path d="{sm(head, n=4)}" fill="{INK}"/>')


def swimmers(t):
    """Les deux nageurs avancent vers la bouée, côte à côte (plan joué une fois)."""
    p = Pen(802)
    k = int(t * 7.99)          # 4 brasses sur la durée du plan
    swimmer(p, 300 + 220 * t, 820 - 150 * t, 1.25 - 0.2 * t, k, marie=False)
    swimmer(p, 470 + 220 * t, 900 - 150 * t, 1.25 - 0.2 * t, k + 1, marie=True)
    return p.svg()


# ================================================================ PLAN 9 : Marie qui rit, cheveux mouillés
def bathing_bg():
    p = Pen(901)
    p.raw(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')
    p.raw(f'<rect width="{W}" height="420" fill="{Y}" filter="url(#spk)"/>')
    p.raw(f'<rect width="{W}" height="420" fill="url(#dots1b)"/>')
    p.fill(p.hand([(-20, 400), (W + 20, 390), (W + 20, H + 20), (-20, H + 20)], 2, True), B, offset=False)
    p.line([(-20, 400), (W + 20, 390)], 6, 1)
    for k in range(16):
        y = 440 + k * 58
        for x in range(-40 + (k % 2) * 70, W, 170):
            p.line([(x, y), (x + 40, y - 10), (x + 80, y)], 4, 0.8, ink=WHITE if k % 2 else INK)
    # éclats de soleil sur l'eau (étoiles à 4 branches)
    for (x, y, r) in ((150, 520, 30), (900, 640, 40), (980, 460, 22), (90, 900, 26), (930, 980, 32)):
        p.line([(x - r, y), (x + r, y)], 6, 0.3, ink=WHITE); p.line([(x, y - r), (x, y + r)], 6, 0.3, ink=WHITE)
    # la bouée, de près, à droite derrière Marie
    p.el(p.hand(ell(900, 1120, 210, 120, 22), 1.2, True), Y, True, 7)
    p.el(p.hand(ell(900, 1100, 90, 46, 16), 1, True), B, True, 5)
    for a in (-60, 20, 100, 160):
        r = math.radians(a)
        p.line([(900 + math.cos(r) * 100, 1105 + math.sin(r) * 52), (900 + math.cos(r) * 205, 1120 + math.sin(r) * 115)], 10, 0.5)
    p.raw(grain())
    return p.svg()


def marie_laughing(i):
    """Marie rit, la tête un peu renversée ; les épaules sautent (boucle)."""
    p = Pen(902)
    dy = (0, -8, 2, -6)[i % 4]
    tilt = (-7, -9, -6, -8)[i % 4]
    p.raw(f'<g transform="translate(-20 {dy})">')
    marie_bust(p, "swim")
    p.raw(f'<g transform="rotate({tilt} 540 760)">')
    marie_head(p, "laugh", wet=True)
    p.raw('</g>')
    # le rire : petits traits autour de la tête
    motion_lines(p, [((330, 440), (290, 420)), ((320, 520), (276, 520)), ((760, 420), (800, 396)), ((770, 500), (816, 494))], 7)
    p.raw('</g>')
    return p.svg()


# ================================================================ PLAN 10 : au cinéma, le film comique
def cinema_bg():
    p = Pen(1001)
    p.raw(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#dots2)" opacity="0.35"/>')
    # rideaux de scène bleus de chaque côté
    for (x0, s) in ((-20, 1), (W + 20, -1)):
        cur = [(x0, -20), (x0 + s * 190, -20), (x0 + s * 140, 300), (x0 + s * 170, 620), (x0 + s * 120, 820), (x0, 820)]
        p.raw(f'<path d="{p.hand(cur, 1.5, True)}" fill="{B}" filter="url(#spk)"/>')
        for k in range(1, 4):
            p.line([(x0 + s * k * 45, -20), (x0 + s * (k * 40 - 10), 400), (x0 + s * k * 36, 810)], 4, 1.5)
    # l'écran lumineux : papier + lumière jaune tramée
    scr = [(200, 120), (880, 110), (890, 600), (190, 610)]
    p.raw(f'<path d="{p.hand(scr, 1.2, True)}" fill="{WHITE}"/>')
    p.raw(f'<path d="{p.hand(scr, 1.2, True)}" fill="url(#dots1)" opacity="0.7"/>')
    p.line(scr + [scr[0]], 6, 1.2, ink=Y)
    # le gag à l'écran : un gros bonhomme en chapeau glisse sur une peau de banane (dessin d'encre)
    p.line([(250, 520), (830, 512)], 4, 1.5)
    # un gros monsieur à canotier, à l'horizontale en l'air, pieds par-dessus tête ; le canotier s'envole
    bx, by = 560, 400
    p.el(p.hand(ell(bx, by, 120, 70, 18, rot=-12), 1, True), None, True, 7)                                   # corps
    p.raw(f'<path d="{p.hand(ell(bx, by, 120, 70, 18, rot=-12), 1, True)}" fill="url(#dots2)"/>')
    p.el(p.hand(ell(bx - 170, by + 20, 52, 50, 14), 0.6, True), None, True, 7)                                # tête
    p.line([(bx - 196, by + 18), (bx - 186, by + 26)], 6, 0.2); p.line([(bx - 170, by + 50), (bx - 150, by + 46)], 5, 0.3)
    p.line([(bx + 90, by - 30), (bx + 170, by - 150)], 16, 1); p.line([(bx + 110, by + 10), (bx + 220, by - 90)], 16, 1)   # jambes en l'air
    p.raw(f'<path d="{sm(ell(bx + 176, by - 164, 26, 14, 10, rot=-55), n=3)}" fill="{INK}"/><path d="{sm(ell(bx + 228, by - 104, 26, 14, 10, rot=-40), n=3)}" fill="{INK}"/>')
    p.line([(bx - 60, by - 50), (bx - 120, by - 160)], 12, 1); p.line([(bx - 40, by + 50), (bx - 90, by + 120)], 12, 1)       # bras
    p.el(p.hand(ell(bx - 260, by - 120, 54, 14, 12, rot=-25), 0.5, True), Y, True, 5)                         # le canotier
    p.el(p.hand([(bx - 290, by - 116), (bx - 286, by - 150), (bx - 236, by - 172), (bx - 232, by - 138)], 0.5, True), Y, True, 5)
    p.raw(f'<path d="{p.hand([(bx + 60, 512), (bx + 100, 472), (bx + 124, 510), (bx + 156, 470), (bx + 140, 514)], 0.5, True)}" fill="{Y}" stroke="{INK}" stroke-width="4"/>')
    for (x, y) in ((bx - 100, by - 220), (bx + 20, by - 200), (bx + 260, by - 20)):
        p.line([(x - 18, y), (x + 18, y)], 5, 0.3); p.line([(x, y - 18), (x, y + 18)], 5, 0.3)
    motion_lines(p, [((bx + 240, by + 60), (bx + 290, by + 40)), ((bx + 230, by + 110), (bx + 284, by + 104)), ((bx - 320, by - 60), (bx - 300, by - 20))], 6)
    # le faisceau du projecteur, du haut du cadre jusqu'à l'écran
    beam = [(500, -20), (620, -20), (860, 130), (220, 140)]
    p.raw(f'<path d="{p.hand(beam, 2, True)}" fill="url(#dots1b)" opacity="0.5"/>')
    # rangées de fauteuils, dossiers en arc
    for r_, y in enumerate((820, 930, 1050, 1180)):
        for x in range(-60 + (r_ % 2) * 70, W + 60, 140):
            p.raw(f'<path d="{p.hand([(x, y + 80), (x, y + 10), (x + 30, y - 10), (x + 100, y - 10), (x + 130, y + 10), (x + 130, y + 80)], 1, True)}" fill="{B}" opacity="0.55" filter="url(#spk)"/>')
            p.line([(x + 6, y + 4), (x + 30, y - 6), (x + 100, y - 6), (x + 124, y + 4)], 3, 1, ink=Y if r_ == 0 else PAPER)
    # le panneau SORTIE
    p.raw(f'<rect x="60" y="680" width="150" height="54" fill="{B}" filter="url(#spk)"/>')
    p.text(135, 720, "SORTIE", 34, "Liberation Sans Narrow, sans-serif", 700, fill=WHITE, anchor="middle", spacing=3)
    p.raw(grain())
    return p.svg()


def audience(i):
    """Les spectateurs de dos, en silhouette, qui sautent en riant (boucle). Marie et Meursault au centre."""
    p = Pen(1002)
    seats = [(150, 0, "hat"), (330, 1, "cloche"), (510, 2, "meursault"), (700, 3, "marie"), (900, 4, "bald")]
    for (x, k, who) in seats:
        bob = (0, -14, 4, -10)[(i + k) % 4]
        y = 1010 + bob
        sh = [(x - 120, y + 260), (x - 110, y + 120), (x - 60, y + 70), (x + 60, y + 70), (x + 110, y + 120), (x + 120, y + 260)]
        head = ell(x, y, 62, 74, 16)
        hair = None
        if who == "marie":
            hair = [(x - 92, y + 90), (x - 82, y - 20), (x - 50, y - 76), (x, y - 92), (x + 52, y - 76), (x + 84, y - 20), (x + 96, y + 90),
                    (x + 60, y + 104), (x + 30, y + 80), (x - 30, y + 80), (x - 62, y + 104)]
        for col, tr in ((Y if who in ("meursault", "marie") else B, f' transform="translate({-DX * 1.2},{-DY * 0.5})" filter="url(#spk)"'), (INK, "")):
            p.raw(f'<g{tr}><path d="{p.hand(sh, 0.6, True)}" fill="{col}"/><path d="{sm(hair or head, n=4)}" fill="{col}"/></g>')
        if who == "marie":
            for w in ([(x - 60, y + 60), (x - 50, y - 10), (x - 20, y - 60)], [(x + 60, y + 60), (x + 50, y - 10), (x + 20, y - 60)]):
                cut(p, w, 6, WHITE)
        if who == "hat":
            p.raw(f'<path d="{p.hand([(x - 100, y - 40), (x + 100, y - 46), (x + 70, y - 60), (x + 60, y - 120), (x - 60, y - 116), (x - 70, y - 56)], 0.6, True)}" fill="{INK}" stroke="{B}" stroke-width="5"/>')
        if who == "cloche":
            p.raw(f'<path d="{p.hand([(x - 80, y - 10), (x - 70, y - 80), (x, y - 104), (x + 70, y - 80), (x + 80, y - 10), (x + 40, y - 30), (x - 40, y - 30)], 0.6, True)}" fill="{INK}" stroke="{Y}" stroke-width="5"/>')
        if bob < 0 and who != "meursault":           # Meursault ne rit pas : pas de traits autour de lui
            motion_lines(p, [((x - 80, y - 110), (x - 110, y - 140)), ((x + 80, y - 110), (x + 110, y - 140))], 6, ink=Y)
    return p.svg()


# ================================================================ PLAN 11 : Marie face caméra
def room_bg():
    p = Pen(1101)
    p.raw(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')
    # mur à rayures bleues (la chambre de Meursault), lumière du soir
    for x in range(-20, W + 40, 70):
        p.fill(p.hand([(x, -20), (x + 22, -20), (x + 26, H + 20), (x + 4, H + 20)], 1.5, True), "url(#dots2)", offset=False)
        p.line([(x + 46, -20), (x + 50, H + 20)], 2, 2, dash="10 14")
    # la fenêtre ouverte sur la rue, ciel jaune du soir, balcon
    win = [(600, 120), (1000, 110), (1010, 900), (610, 910)]
    p.raw(f'<path d="{p.hand(win, 1, True)}" fill="{Y}" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(win, 1, True)}" fill="url(#dots1b)"/>')
    for (x, y, w_, h_) in ((640, 560, 90, 350), (760, 500, 110, 410), (900, 600, 100, 310)):    # toits d'en face
        p.silhouette_fill(p.hand([(x, y + h_), (x, y), (x + w_, y - 20), (x + w_, y + h_)], 0.8, True), back=B)
    for (x, y) in ((680, 620), (800, 560), (820, 640), (930, 660)):
        p.raw(f'<rect x="{x}" y="{y}" width="22" height="30" fill="{Y}"/>')
    p.line(win + [win[0]], 9, 1)
    p.line([(805, 115), (810, 905)], 7, 1)
    for x in range(620, 1010, 36):                                          # garde-corps du balcon
        p.line([(x, 720), (x + 2, 900)], 4, 0.8)
    p.line([(610, 720), (1006, 712)], 9, 1)
    # rideau clair
    cur = [(560, 90), (650, 90), (630, 400), (660, 700), (620, 980), (540, 990)]
    p.el(p.hand(cur, 1.5, True), "url(#hatch2)", True, 5, offset=False)
    # la commode et la lampe, à gauche
    p.el(p.hand([(-20, 1000), (320, 990), (330, 1380), (-20, 1380)], 1.2, True), "url(#hatch1)", True, 6, offset=False)
    p.el(p.hand([(120, 760), (260, 760), (290, 870), (90, 870)], 1, True), Y, True, 5)
    p.line([(190, 870), (190, 990)], 8, 0.5)
    p.raw(grain())
    return p.svg()


def marie_asks(i):
    """Marie face caméra, sérieuse ; elle cligne des yeux une fois sur quatre (boucle)."""
    p = Pen(1102)
    p.raw(f'<g transform="translate(-60 {6 * (i % 2)}) rotate({(-2, -1, -2, -3)[i % 4]} 540 900)">')
    marie_bust(p, "dress")
    marie_head(p, "calm", wet=False, blink=(i == 2))
    p.raw('</g>')
    return p.svg()


def el_under(p, d, fill, lw=6, k=1.0):
    """Objet clair : la couleur décalée passe dessous, l'objet reste papier (règle : la couleur ne couvre pas un objet clair)."""
    p.raw(f'<path d="{d}" fill="{fill}" transform="translate({DX * k},{DY * k})" filter="url(#spk)"/>')
    p.el(d, None, True, lw)


# ================================================================ MAINS (plans 13 et 15) : main de Marie papier, main de Meursault noire
def hand(p, cx, cy, ang=0, s=1.0, dark=False, spread=1.0, curl=0.0):
    """Main posée à plat, doigts vers la direction ang (degrés, 0 = vers la droite). dark = Meursault (aplat noir, double bleu)."""
    c, si = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    T = lambda x, y: (cx + (x * c - y * si) * s, cy + (x * si + y * c) * s)
    palm = [T(-70, -60), T(30, -66), T(64, -40), T(70, 30), T(40, 62), T(-60, 60), T(-90, 0)]
    fingers = []
    for k, (y0, L) in enumerate(((-44, 104), (-15, 118), (14, 110), (42, 88))):
        a = (k - 1.5) * 7 * spread
        ex, ey = 64 + L * math.cos(math.radians(a)), y0 + L * math.sin(math.radians(a)) + curl * 30
        fingers.append([T(56, y0), T(56 + L * 0.55, y0 + (ey - y0) * 0.5 - curl * 8), T(ex, ey)])
    thumb = [T(10, -58), T(54, -84), T(96, -86)]
    if dark:
        def body(col, tr=""):
            out = f'<g{tr}><path d="{p.hand(palm, 0.5, True)}" fill="{col}"/>'
            for fg in fingers + [thumb]:
                out += f'<path d="{sm(fg, False, n=4)}" fill="none" stroke="{col}" stroke-width="{30 * s:.1f}" stroke-linecap="round"/>'
            return out + '</g>'
        p.raw(body(B, f' transform="translate({-DX},{-DY * 0.6})" filter="url(#spk)"'))
        p.raw(body(INK))
    else:
        for fg in fingers + [thumb]:
            p.raw(f'<path d="{sm(fg, False, n=4)}" fill="none" stroke="{INK}" stroke-width="{38 * s:.1f}" stroke-linecap="round"/>')
        el_under(p, p.hand(palm, 0.5, True), B, 5, 0.8)
        for fg in fingers + [thumb]:
            p.raw(f'<path d="{sm(fg, False, n=4)}" fill="none" stroke="{PAPER}" stroke-width="{28 * s:.1f}" stroke-linecap="round"/>')
        for fg in fingers[:3]:                                  # plis des phalanges
            (x1, y1), (x2, y2) = fg[1], fg[2]
            p.line([((x1 * 2 + x2) / 3 - 6 * si, (y1 * 2 + y2) / 3 + 6 * c), ((x1 * 2 + x2) / 3 + 6 * si, (y1 * 2 + y2) / 3 - 6 * c)], 2.4, 0.2)
    return T


# ================================================================ RAYMOND (ombre au plan 14, chapeau sur la plage)
# Petit, larges épaules, nez de boxeur, cheveux plaqués. Ici seulement en ombre ou en silhouette, jamais de visage dessiné.
def raymond_shadow(p, x, y, s, arm=0.0):
    """Ombre de Raymond de profil tourné vers la droite ; arm 0 = bras levé, 1 = bras abattu."""
    T = lambda a, b: (x + a * s, y + b * s)
    head = [T(-10, -300), T(30, -306), T(54, -286), T(60, -262), T(78, -246), T(66, -236), T(70, -222), T(58, -212), T(60, -196),
            T(40, -186), T(30, -170), T(-20, -170), T(-40, -200), T(-46, -246), T(-34, -284)]
    body = [T(-34, -176), T(30, -172), T(110, -150), T(124, -60), T(96, 40), T(90, 160), T(-80, 160), T(-90, 40), T(-110, -60), T(-100, -150)]
    sh = T(100, -140)
    if arm < 0.5:
        el_, fi = T(120, -260), T(70, -350)
    else:
        el_, fi = T(190, -150), T(260, -90)
    d = (f'<path d="{p.hand(head, 0.6, True)}" fill="{INK}"/><path d="{p.hand(body, 0.8, True)}" fill="{INK}"/>'
         f'<path d="{sm([sh, el_, fi], False, n=4)}" fill="none" stroke="{INK}" stroke-width="{56 * s:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
         f'<path d="{sm(ell(fi[0], fi[1], 40 * s, 36 * s, 10), n=3)}" fill="{INK}"/>')
    p.raw(d)
    return fi


def mistress_shadow(p, x, y, s, recoil=0.0):
    """Ombre de la maîtresse, tournée vers la gauche, chignon, bras levés pour se protéger ; recoil la fait reculer."""
    x += recoil * 40 * s
    T = lambda a, b: (x + a * s, y + b * s)
    head = ell(*T(-10 + recoil * 14, -250), 50 * s, 58 * s, 14)
    bun = ell(*T(40 + recoil * 14, -282), 30 * s, 28 * s, 10)
    body = [T(-34, -190), T(30, -190), T(70, -150), T(80, -20), T(120, 160), T(-110, 160), T(-60, -20), T(-70, -150)]
    p.raw(f'<path d="{sm(head, n=4)}" fill="{INK}"/><path d="{sm(bun, n=4)}" fill="{INK}"/><path d="{p.hand(body, 0.8, True)}" fill="{INK}"/>')
    for (a, b, c_) in ((T(-50, -150), T(-110, -220), T(-90, -300)), (T(-20, -150), T(-70, -200), T(-40, -280))):
        p.raw(f'<path d="{sm([a, b, c_], False, n=4)}" fill="none" stroke="{INK}" stroke-width="{36 * s:.1f}" stroke-linecap="round"/>')


# ================================================================ L'ARABE (plans 17, 19…) : silhouette, bleu de chauffe, jamais de visage
def arab_figure(p, x, y, s=1.0):
    """Allongé à demi, appuyé sur un coude, dans l'ombre du rocher ; même traitement que Meursault (aplat noir, double bleu)."""
    T = lambda a, b: (x + a * s, y + b * s)
    head = ell(*T(-150, -120), 30 * s, 34 * s, 12)
    torso = [T(-150, -86), T(-120, -96), T(-40, -40), T(-20, 0), T(-60, 6), T(-150, -40), T(-170, -70)]
    legs = [[T(-40, -20), T(80, -10), T(200, 0)], [T(-40, -4), T(70, 10), T(180, 26)]]
    arm = [T(-150, -70), T(-176, -20), T(-150, 4)]
    def body(col, tr=""):
        out = f'<g{tr}><path d="{sm(head, n=4)}" fill="{col}"/><path d="{p.hand(torso, 0.5, True)}" fill="{col}"/>'
        for lg in legs:
            out += f'<path d="{sm(lg, False, n=4)}" fill="none" stroke="{col}" stroke-width="{34 * s:.1f}" stroke-linecap="round"/>'
            fx, fy = lg[-1]
            out += f'<path d="{sm(ell(fx + 8 * s, fy - 8 * s, 14 * s, 22 * s, 10), n=3)}" fill="{col}"/>'
        out += f'<path d="{sm(arm, False, n=4)}" fill="none" stroke="{col}" stroke-width="{26 * s:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
        return out + '</g>'
    p.raw(body(B, f' transform="translate({-DX * 1.2},{-DY * 0.5})" filter="url(#spk)"'))
    p.raw(body(INK))


# ================================================================ PLAN 12 : Meursault hausse les épaules, à contre-jour
def window_front_bg():
    """La même chambre que le plan 11, vue de l'autre côté : la fenêtre en face, le soir qui entre."""
    p = Pen(1201)
    p.raw(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')
    for x in range(-20, W + 40, 70):
        p.fill(p.hand([(x, -20), (x + 22, -20), (x + 26, H + 20), (x + 4, H + 20)], 1.5, True), "url(#dots2)", offset=False)
    win = [(170, 140), (910, 130), (920, 1200), (160, 1210)]
    p.raw(f'<path d="{p.hand(win, 1, True)}" fill="{Y}" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(win, 1, True)}" fill="url(#dots1b)"/>')
    p.el(p.hand(ell(700, 420, 70, 70, 16), 1, True), WHITE, True, 5, offset=False)          # le soleil qui se couche
    for (x, y, w_) in ((180, 700, 140), (330, 640, 120), (460, 760, 160), (640, 620, 130), (780, 700, 140)):
        p.silhouette_fill(p.hand([(x, 1210), (x, y), (x + w_ * 0.5, y - 40), (x + w_, y), (x + w_, 1210)], 0.8, True), back=B)
        for k in range(3):
            p.raw(f'<rect x="{x + 20 + k * 34}" y="{y + 50 + (k % 2) * 60}" width="18" height="26" fill="{Y}"/>')
    p.line(win + [win[0]], 10, 1)
    p.line([(540, 135), (540, 1205)], 8, 1)
    for x in range(180, 910, 40):
        p.line([(x, 920), (x + 2, 1200)], 4, 0.8)
    p.line([(166, 920), (916, 912)], 10, 1)
    for (x0, x1) in ((-20, 210), (W + 20, 870)):                       # rideaux
        cur = [(x0, 80), (x1, 80), (x1 + (30 if x0 < 0 else -30), 600), (x1, 1300), (x0, 1300)]
        p.el(p.hand(cur, 1.5, True), "url(#hatch2)", True, 5, offset=False)
    p.raw(grain())
    return p.svg()


def shrug(lift):
    """Meursault en buste, de face, aplat noir : les épaules montent, les mains s'ouvrent (0 -> 1)."""
    p = Pen(1202)
    cx, u = 540, 125.0
    L = lift
    hy = 470 - 30 * L
    head = ell(cx, hy, 0.56 * u, 0.66 * u, 14)
    sy = 640 - 46 * L
    neck = [(cx - 32, hy + 60), (cx + 32, hy + 60), (cx + 40, sy + 10), (cx - 40, sy + 10)]
    torso = [(cx - 40, sy - 6), (cx + 40, sy - 6), (cx + 150, sy + 10 + 10 * L), (cx + 170, sy + 120), (cx + 160, 1420), (cx - 160, 1420),
             (cx - 170, sy + 120), (cx - 150, sy + 10 + 10 * L)]
    arms, hands = [], []
    for sgn in (-1, 1):
        sh = (cx + sgn * 150, sy + 40)
        elb = (cx + sgn * (180 + 20 * L), 880 - 20 * L)
        wr = (cx + sgn * (190 + 130 * L), 900 - 70 * L)
        arms.append([sh, elb, wr])
        hands.append((wr, sgn))

    def body(col, tr=""):
        out = f'<g{tr}><path d="{sm(head, n=4)}" fill="{col}"/><path d="{poly(neck)}" fill="{col}"/><path d="{p.hand(torso, 0.6, True)}" fill="{col}"/>'
        for a in arms:
            out += f'<path d="{sm(a, False, n=4)}" fill="none" stroke="{col}" stroke-width="{0.5 * u:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
        for (wx, wy), sgn in hands:      # main ouverte, paume vers le ciel
            pa = [(wx, wy - 22), (wx + sgn * 70 * (0.4 + 0.6 * L), wy - 34 - 10 * L), (wx + sgn * 96 * (0.4 + 0.6 * L), wy - 14),
                  (wx + sgn * 70 * (0.4 + 0.6 * L), wy + 18), (wx, wy + 22)]
            out += f'<path d="{sm(pa, n=3)}" fill="{col}"/>'
            out += f'<path d="{sm([(wx + sgn * 20, wy - 20), (wx + sgn * 30, wy - 56 - 10 * L), (wx + sgn * 44, wy - 70 - 14 * L)], False, n=3)}" fill="none" stroke="{col}" stroke-width="22" stroke-linecap="round"/>'
        return out + '</g>'
    p.raw(body(B, f' transform="translate({-DX * 1.2},{-DY * 0.5})" filter="url(#spk)"'))
    p.raw(body(INK))
    if L > 0.6:
        motion_lines(p, [((cx - 230, sy - 40), (cx - 250, sy - 90)), ((cx + 230, sy - 40), (cx + 250, sy - 90))], 7)
    return p.svg()


# ================================================================ PLAN 13 : deux mains, une alliance au bord de la table
def cafe_table_bg():
    p = Pen(1301)
    p.raw(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')
    # le carrelage du café, en damier tramé
    for r_ in range(8):
        for c_ in range(10):
            if (r_ + c_) % 2:
                x, y = c_ * 120 - 60 + r_ * 20, r_ * 70 - 20
                p.fill(p.hand([(x, y), (x + 120, y), (x + 140, y + 70), (x + 20, y + 70)], 1, True), "url(#dots2)", offset=False)
    # le marbre de la table : papier, veines bleues, bord arrondi
    top = [(-40, 470), (300, 420), (700, 410), (W + 40, 440), (W + 40, H + 40), (-40, H + 40)]
    el_under(p, p.hand(top, 2, True), B, 7, 1.6)
    for k in range(6):
        y0 = 560 + k * 140
        p.line([(-20, y0), (200, y0 - 40 + 20 * math.sin(k)), (420, y0 + 30), (700, y0 - 10), (W + 20, y0 + 40)], 2.4, 3, ink=B)
    # objets : verre d'anisette, cendrier, sucre
    p.el(p.hand([(840, 520), (930, 520), (920, 700), (850, 700)], 0.8, True), None, True, 5)
    p.raw(f'<path d="{p.hand([(852, 610), (918, 610), (916, 696), (854, 696)], 0.6, True)}" fill="url(#dots1)"/>')
    p.line([(860, 540), (868, 680)], 5, 0.5, ink=WHITE)
    p.el(p.hand(ell(180, 560, 100, 40, 16), 1, True), "url(#hatch2)", True, 5)
    p.el(p.hand(ell(180, 554, 60, 20, 12), 1, True), None, True, 3)
    p.line([(150, 550), (230, 530)], 10, 0.4); p.raw(f'<circle cx="232" cy="530" r="6" fill="{Y}"/>')
    for (x, y) in ((620, 520), (660, 506)):
        p.el(p.hand([(x, y), (x + 34, y - 6), (x + 38, y + 26), (x + 4, y + 32)], 0.4, True), None, True, 3)
    p.raw(grain())
    return p.svg()


def hands_ring(i):
    """La main de Marie s'avance, paume ouverte ; celle de Meursault reste à plat. L'alliance au bord de la table brille (boucle)."""
    p = Pen(1302)
    # manche de Marie : la robe à pois du plan 11
    sl = [(-40, 760), (150, 700), (200, 860), (-40, 940)]
    p.el(p.hand(sl, 1, True), "url(#dots2)", True, 6, offset=False)
    p.el(p.hand([(150, 700), (190, 688), (240, 846), (200, 860)], 0.6, True), None, True, 5)
    hand(p, 290, 780, ang=-8, s=1.05, dark=False, spread=0.5, curl=0.0)
    # manche de Meursault, noire, et sa main à plat, immobile
    p.raw(f'<path d="{p.hand([(W + 40, 1000), (820, 1010), (800, 1150), (W + 40, 1180)], 1, True)}" fill="{B}" transform="translate({-DX},{-DY})" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand([(W + 40, 1000), (820, 1010), (800, 1150), (W + 40, 1180)], 1, True)}" fill="{INK}"/>')
    hand(p, 720, 1080, ang=192, s=1.05, dark=True, spread=0.6)
    # l'alliance, posée au bord, entre les deux
    rx, ry = 500, 900
    p.raw(f'<path d="{sm(ell(rx + 10, ry + 24, 70, 14, 12), n=3)}" fill="{B}" opacity="0.7" filter="url(#spk)"/>')
    p.el(p.hand(ell(rx, ry, 68, 32, 18), 0.4, True), None, True, 20, base=False, ink=INK)
    p.el(p.hand(ell(rx, ry, 68, 32, 18), 0.4, True), None, True, 11, base=False, ink=Y)
    p.line([(rx - 40, ry - 20), (rx - 4, ry - 30)], 4, 0.2, ink=WHITE)
    gx, gy = (rx + 40, ry - 20) if i % 2 else (rx - 34, ry - 14)
    r = (26, 40, 30, 46)[i % 4]
    p.line([(gx - r, gy), (gx + r, gy)], 6, 0.2); p.line([(gx, gy - r), (gx, gy + r)], 6, 0.2)
    p.line([(gx - r * 0.4, gy - r * 0.4), (gx + r * 0.4, gy + r * 0.4)], 3, 0.2); p.line([(gx - r * 0.4, gy + r * 0.4), (gx + r * 0.4, gy - r * 0.4)], 3, 0.2)
    return p.svg()


# ================================================================ PLAN 14 : le palier, la porte entrouverte, les ombres
def landing_bg():
    p = Pen(1401)
    p.raw(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#dots2)" opacity="0.45"/>')
    # le mur éclairé par la porte : un trapèze de lumière jaune, où se projettent les ombres
    light = [(80, 160), (720, 260), (720, 1150), (80, 1260)]
    p.raw(f'<path d="{p.hand(light, 2, True)}" fill="{Y}" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(light, 2, True)}" fill="url(#dots1b)"/>')
    # la lumière qui coule par terre depuis la porte
    p.raw(f'<path d="{p.hand([(720, 1150), (860, 1130), (W + 20, 1360), (300, 1380)], 2, True)}" fill="{Y}" filter="url(#spk)"/>')
    # papier peint écaillé et plinthe dans la partie éclairée
    for y in range(240, 1150, 90):
        p.line([(90, y), (710, y + 60)], 2, 2, dash="6 22")
    p.line([(80, 1190), (720, 1110)], 7, 1)
    # le chambranle et la porte entrouverte, à droite (couleur bleue, numéro)
    p.el(p.hand([(720, 120), (780, 110), (780, 1150), (720, 1150)], 0.8, True), "url(#hatch2)", True, 6, offset=False)
    door = [(860, 100), (W + 40, 60), (W + 40, 1200), (860, 1130)]
    p.el(p.hand(door, 0.8, True), B, True, 7)
    for (a, b) in (((890, 200), (1040, 180)), ((890, 640), (1040, 630))):
        p.el(p.hand([a, (b[0], b[1]), (b[0], b[1] + 360), (a[0], a[1] + 360)], 0.8, True), None, True, 4, base=False)
    p.raw(f'<circle cx="885" cy="640" r="16" fill="{Y}" stroke="{INK}" stroke-width="4"/>')
    p.raw(f'<rect x="920" y="150" width="70" height="40" fill="{PAPER}" stroke="{INK}" stroke-width="3"/>')
    p.text(955, 182, "7", 34, "Liberation Serif, serif", 700, anchor="middle")
    # la rampe de l'escalier, au premier plan en bas à gauche
    p.line([(-20, 1320), (400, 1060), (560, 990)], 14, 1, ink=PAPER)
    for x in range(20, 520, 60):
        p.line([(x, 1300 - (x * 0.62)), (x + 4, H + 20)], 6, 0.6, ink=PAPER)
    p.raw(grain())
    return p.svg()


def fight_shadows(i):
    """Les deux ombres sur le mur jaune ; le bras s'abat, elle recule (boucle de 4 images)."""
    p = Pen(1402)
    arm = (0, 1, 0, 1)[i % 4]
    fi = raymond_shadow(p, 260, 860, 1.25, arm)
    mistress_shadow(p, 560, 870, 1.15, recoil=arm * 0.8)
    if arm:
        motion_lines(p, [((fi[0] + 40, fi[1] - 60), (fi[0] + 80, fi[1] - 90)), ((fi[0] + 60, fi[1]), (fi[0] + 110, fi[1] - 4)),
                         ((fi[0] + 30, fi[1] + 50), (fi[0] + 70, fi[1] + 80))], 8)
    return p.svg()


def ajar_door(i):
    """La porte entrouverte : sticker, le battant bouge à peine."""
    p = Pen(1403)
    dx = (0, 6, 2, 8)[i % 4]
    leaf = [(780 + dx, 110), (860 + dx, 100), (860 + dx, 1130), (780 + dx, 1150)]
    p.el(p.hand(leaf, 0.6, True), "url(#hatch2)", True, 6)
    return p.svg()


# ================================================================ PLAN 15 : la lettre écrite à la main, chez Raymond
def raymond_table_bg():
    p = Pen(1501)
    p.raw(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')
    # toile cirée à carreaux
    for x in range(-40, W + 40, 90):
        p.fill(p.hand([(x, -20), (x + 40, -20), (x + 44, H + 20), (x + 4, H + 20)], 1, True), "url(#dots1)", offset=False)
    for y in range(-20, H + 20, 90):
        p.fill(p.hand([(-20, y), (W + 20, y), (W + 20, y + 40), (-20, y + 40)], 1, True), "url(#dots2)", offset=False)
    # la bouteille de vin, couchée en haut à gauche ; deux verres ; l'assiette de boudin
    bot = [(20, 80), (220, 40), (236, 76), (290, 70), (292, 100), (240, 108), (244, 144), (40, 180)]
    p.raw(f'<path d="{p.hand(bot, 0.8, True)}" fill="{B}" transform="translate({DX},{DY})" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(bot, 0.8, True)}" fill="{INK}"/>')
    p.el(p.hand([(80, 90), (170, 72), (180, 126), (90, 144)], 0.6, True), None, True, 3)
    p.line([(100, 104), (160, 92)], 3, 0.4); p.line([(104, 122), (156, 112)], 3, 0.4)
    for (x, y) in ((820, 160), (940, 260)):
        p.el(p.hand(ell(x, y, 60, 60, 16), 0.8, True), None, True, 5)
        p.raw(f'<path d="{p.hand(ell(x, y, 46, 46, 14), 0.6, True)}" fill="{B}" opacity="0.8" filter="url(#spk)"/>')
        p.line([(x - 30, y - 30), (x - 10, y - 44)], 6, 0.4, ink=WHITE)
    p.el(p.hand(ell(880, 1180, 190, 120, 22), 1, True), None, True, 6)
    p.el(p.hand(ell(880, 1180, 130, 80, 18), 0.8, True), None, True, 3, base=False)
    for (x, y) in ((820, 1160), (880, 1200), (940, 1150), (860, 1130)):
        p.el(p.hand(ell(x, y, 36, 28, 12), 0.5, True), B, True, 4)
        p.raw(f'<path d="{sm(ell(x, y, 30, 22, 12), n=3)}" fill="{INK}"/>')
        p.raw(f'<circle cx="{x - 6}" cy="{y - 4}" r="5" fill="{Y}"/>')
    p.raw(grain())
    return p.svg()


LETTER = ["Ma chère,", "Je te pardonne tout.", "Reviens dimanche.", "Raymond"]


def letter(stage):
    """La feuille et ce qui est écrit (stage lignes) ; la main noire de Meursault tient la plume au bout de la dernière ligne."""
    p = Pen(1502)
    x0, y0, x1, y1 = 170, 300, 830, 1110
    el_under(p, p.hand([(x0, y0), (x1, y0 - 20), (x1 + 10, y1), (x0 + 10, y1 + 20)], 1.2, True), Y, 6, 2.2)
    for k in range(9):
        p.line([(x0 + 40, y0 + 110 + k * 80), (x1 - 30, y0 + 94 + k * 80)], 1.6, 0.8, ink=B, dash="2 10")
    end = (x0 + 70, y0 + 80)
    for k, t in enumerate(LETTER[:stage]):
        yy = y0 + 100 + [0, 2, 4, 6][k] * 80 - k * 4
        xx = x0 + (80 if k < 3 else 300)
        sz = 66 if k < 3 else 74
        p.text(xx, yy, t, sz, "Cardo, serif", 400, italic=True, rotate=-1.8)
        end = (xx + len(t) * sz * 0.42, yy - 12)
        if k == 3:
            p.line([(xx - 10, yy + 22), (xx + 300, yy + 8)], 4, 1.2)
    # la plume et la main de Meursault, en noir
    nx, ny = end
    p.raw(f'<path d="{sm([(nx, ny), (nx + 16, ny - 30), (nx + 150, ny - 200), (nx + 170, ny - 186), (nx + 34, ny - 14)], n=3)}" fill="{INK}"/>')
    p.raw(f'<path d="{sm([(nx + 2, ny - 2), (nx + 10, ny - 16), (nx + 22, ny - 10)], n=2)}" fill="{Y}"/>')
    hand(p, nx + 170, ny - 120, ang=150, s=0.8, dark=True, spread=0.4, curl=0.6)
    p.raw(f'<path d="{p.hand([(nx + 240, ny - 160), (W + 60, ny - 300), (W + 60, ny - 60), (nx + 250, ny - 40)], 1, True)}" fill="{INK}"/>')
    return p.svg()


# ================================================================ PLAN 16 : la plage blanche, les rochers
def white_beach_bg():
    p = Pen(1601)
    p.raw(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')
    p.raw(f'<rect width="{W}" height="380" fill="{Y}" filter="url(#spk)"/>')
    p.raw(f'<rect width="{W}" height="380" fill="url(#dots1b)"/>')
    # un soleil énorme, coupé par le haut du cadre, qui blanchit tout
    p.el(p.hand(ell(420, 20, 260, 260, 28), 1.4, True), WHITE, True, 7, offset=False)
    for k in range(16):
        a = math.radians(10 + k * 10.5)
        p.line([(420 + math.cos(a) * 300, 20 + math.sin(a) * 300), (420 + math.cos(a) * 380, 20 + math.sin(a) * 380)], 6, 1.5)
    # la mer, bande bleue, et l'écume
    p.fill(p.hand([(-20, 370), (W + 20, 360), (W + 20, 560), (-20, 600)], 1.5, True), B, offset=False)
    p.line([(-20, 370), (W + 20, 360)], 6, 1)
    for k in range(4):
        y = 400 + k * 44
        for x in range(-20 + (k % 2) * 60, W, 140):
            p.line([(x, y), (x + 30, y - 7), (x + 60, y)], 3, 0.6, ink=WHITE)
    p.line([(-20, 600), (200, 584), (420, 600), (700, 572), (W + 20, 556)], 8, 2, ink=WHITE)
    p.line([(-20, 606), (200, 590), (420, 606), (700, 578), (W + 20, 562)], 3, 2)
    # le sable blanc : à peine tramé, réverbération
    p.raw(f'<path d="{p.hand([(-20, 610), (W + 20, 566), (W + 20, H + 20), (-20, H + 20)], 2, True)}" fill="url(#dots1)" opacity="0.45"/>')
    for k in range(9):
        y = 680 + k * 76
        p.line([(x, y + 6 * math.sin(x / 50 + k)) for x in range(-20, W + 40, 60)], 2, 1, dash="26 30")
    # les rochers à droite, noirs, taillés de clair, avec leur double bleu
    rocks = [[(640, 640), (720, 520), (840, 470), (960, 500), (1060, 470), (W + 40, 520), (W + 40, 900), (600, 920)],
             [(860, 900), (940, 820), (1040, 800), (W + 40, 840), (W + 40, 1040), (840, 1040)]]
    for rk in rocks:
        p.raw(f'<path d="{p.hand(rk, 2, True)}" fill="{B}" transform="translate({DX * 1.4},{DY * 1.4})" filter="url(#spk)"/>')
        p.raw(f'<path d="{p.hand(rk, 2, True)}" fill="{INK}"/>')
    for pts in (((720, 560), (800, 520), (880, 520)), ((680, 700), (760, 660), (860, 680)), ((900, 600), (980, 560), (1060, 580)),
                ((940, 860), (1020, 836), (1070, 860)), ((700, 820), (800, 800))):
        cut(p, list(pts), 12, PAPER)
    p.raw(grain())
    return p.svg()


def trio(t):
    """Raymond, Masson et Meursault marchent sur la plage, de gauche à droite (plan joué une fois)."""
    p = Pen(1602)
    dx = 260 * t
    step = int(t * 8)
    for k, (x, y, h, who) in enumerate(((140, 1000, 300, "raymond"), (270, 1030, 340, "masson"), (420, 1060, 320, "meursault"))):
        X = x + dx
        p.raw(f'<path d="{p.hand(ell(X - 60, y + 4, 90, 12, 12), 1, True)}" fill="{B}" opacity="0.8" filter="url(#spk)"/>')
        silhouette(p, X, y, h, (step + k) % 2, offset=B if who == "meursault" else Y)
        if who == "raymond":     # son chapeau de feutre
            u = h / 8.0
            p.raw(f'<path d="{p.hand([(X - 0.9 * u, y - 7.9 * u), (X + 0.9 * u, y - 7.9 * u), (X + 0.6 * u, y - 8.1 * u), (X + 0.5 * u, y - 8.9 * u), (X - 0.5 * u, y - 8.9 * u), (X - 0.6 * u, y - 8.1 * u)], 0.4, True)}" fill="{INK}" stroke="{Y}" stroke-width="3"/>')
    return p.svg()


# ================================================================ PLAN 17 : l'Arabe près de la source, dans l'ombre du rocher
def spring_bg():
    p = Pen(1701)
    p.raw(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')
    p.raw(f'<rect width="{W}" height="300" fill="{Y}" filter="url(#spk)"/>')
    p.raw(f'<rect width="{W}" height="300" fill="url(#dots1b)"/>')
    p.fill(p.hand([(-20, 290), (W + 20, 280), (W + 20, 360), (-20, 380)], 1.2, True), B, offset=False)
    p.line([(-20, 290), (W + 20, 280)], 5, 1)
    # le sable, brûlant : trame jaune et chaleur
    p.raw(f'<path d="{p.hand([(-20, 380), (W + 20, 360), (W + 20, H + 20), (-20, H + 20)], 2, True)}" fill="url(#dots1)" opacity="0.7"/>')
    # le grand rocher, au fond, et son ombre bleue où se tient l'Arabe
    rock = [(300, 760), (360, 560), (480, 440), (640, 420), (800, 470), (900, 600), (940, 780)]
    p.raw(f'<path d="{p.hand(rock, 2, True)}" fill="{B}" transform="translate({DX * 1.4},{DY * 1.4})" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(rock, 2, True)}" fill="{INK}"/>')
    for pts in (((420, 520), (500, 470), (600, 460)), ((680, 470), (760, 500), (830, 560)), ((380, 640), (460, 600)), ((620, 560), (700, 540), (760, 580))):
        cut(p, list(pts), 12, PAPER)
    shade = [(260, 760), (960, 780), (1000, 880), (240, 900)]
    p.fill(p.hand(shade, 2, True), "url(#hatch2)", offset=False)
    p.line([(250, 770), (960, 784)], 5, 1.5)
    # la source : un filet d'eau qui sort du sable, bleu et blanc
    p.el(p.hand([(720, 880), (820, 870), (860, 920), (760, 940), (690, 920)], 1, True), B, True, 4)
    for k in range(3):
        p.line([(730 + k * 30, 900 + k * 6), (770 + k * 30, 896 + k * 6)], 3, 0.5, ink=WHITE)
    # la longue ombre de Meursault, au premier plan, qui va vers le rocher
    # (ombre couchée vers le rocher : deux jambes qui partent du bas du cadre, le corps, les épaules, la tête)
    legs = [[(40, H + 40), (120, 1240), (210, 1150)], [(170, H + 40), (210, 1250), (250, 1160)]]
    torso = [(190, 1170), (250, 1150), (360, 1020), (390, 960), (330, 930), (270, 960), (200, 1080)]
    arms = [[(330, 940), (290, 1010), (250, 1080)], [(380, 970), (420, 1030), (430, 1100)]]
    def shadow(col, tr=""):
        o = f'<g{tr}><path d="{p.hand(torso, 1, True)}" fill="{col}"/><path d="{sm(ell(398, 898, 42, 34, 12, rot=-40), n=3)}" fill="{col}"/>'
        for lg in legs:
            o += f'<path d="{sm(lg, False, n=4)}" fill="none" stroke="{col}" stroke-width="58" stroke-linecap="round"/>'
        for a in arms:
            o += f'<path d="{sm(a, False, n=4)}" fill="none" stroke="{col}" stroke-width="34" stroke-linecap="round"/>'
        return o + '</g>'
    p.raw(f'<g transform="translate(20 {H}) scale(0.82) translate(-20 {-H})">')
    p.raw(shadow(B, f' transform="translate({DX},{DY})" filter="url(#spk)"'))
    p.raw(shadow(INK))
    p.raw('</g>')
    p.raw(grain())
    return p.svg()


def arab_rest(i):
    """L'Arabe à demi allongé dans l'ombre (sticker)."""
    p = Pen(1702)
    arab_figure(p, 640, 850, 0.95)
    return p.svg()


def heat_haze(i):
    """La chaleur qui tremble au-dessus de lui (calque de décor, boucle)."""
    p = Pen(1703)
    for k in range(3):
        y0 = 700 - k * 40
        p.line([(x, y0 + 8 * math.sin(x / 40 + i * 1.5 + k)) for x in range(460, 840, 40)], 3, 0.4, dash="18 14", ink=INK if k % 2 else B)
    return p.svg()


# ================================================================ PLAN 18 (muet) : la lumière l'aveugle — aplat jaune brûlé + « TCHING ! »
def flat_bg(col, burn=False, seed=1801):
    """Aplat de la série : encre pleine avec ses manques (spk), tailles fines, grain ; burn = bords brûlés (noir tramé)."""
    p = Pen(seed)
    p.raw(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    if col != INK:
        p.raw(f'<rect x="-20" y="-20" width="{W + 40}" height="{H + 40}" fill="{col}" filter="url(#spk)"/>')
        gouge_rows(p, -20, W + 20, 30, H, 46, 1.5, 4, seg=(60, 240), holes=(30, 120), col=INK)
    else:
        gouge_rows(p, -20, W + 20, 30, H, 46, 1.5, 4, seg=(60, 240), holes=(30, 120))
        p.raw(f'<rect width="{W}" height="{H}" fill="url(#dots1)" opacity="0.18"/>')
    if burn:
        p.raw('<defs><radialGradient id="brule" cx="50%" cy="48%" r="62%"><stop offset="55%" stop-color="#000" stop-opacity="0"/>'
              f'<stop offset="100%" stop-color="{INK}" stop-opacity="0.75"/></radialGradient></defs>')
        p.raw(f'<rect width="{W}" height="{H}" fill="url(#brule)" filter="url(#spk)"/>')
        p.raw(f'<rect width="{W}" height="{H}" fill="url(#hatch1)" opacity="0.35"/>')
    p.raw(grain())
    return p.svg()


def onomatopee(word, x, y, size, back, i=0, rot=-6, shake=0, grow=0.06, fill_pat="url(#dots1)"):
    """Onomatopée dessinée : lettres papier cernées d'encre, double décalé (back), trame dans les lettres, lettres qui dansent."""
    p = Pen(1811 + i)
    sx = (shake if i % 2 else -shake)
    s, cx = "", x
    for k, ch in enumerate(word):
        fs = size * (1 + grow * k) * (1.04 if (k + i) % 2 else 1)
        r = rot + ((k * 7 + i * 3) % 9 - 4)
        dy = ((k * 13 + i * 5) % 5 - 2) * size * 0.03
        tx, ty = cx + sx, y + dy
        o = size * 0.13
        for (col, ox, oy, extra) in ((back, o, o * 0.85, f' stroke="{back}" stroke-width="{size * 0.16:.0f}" stroke-linejoin="round" filter="url(#spk)"'),
                                     (INK, 0, 0, f' stroke="{INK}" stroke-width="{size * 0.16:.0f}" stroke-linejoin="round"'), (PAPER, 0, 0, ""),
                                     (fill_pat, 0, 0, ' opacity="0.55"')):
            s += (f'<text x="{tx + ox:.0f}" y="{ty + oy:.0f}" font-family="Liberation Sans, sans-serif" font-weight="700" font-size="{fs:.0f}" '
                  f'fill="{col}"{extra} transform="rotate({r} {tx + ox:.0f} {ty + oy:.0f})">{ch}</text>')
        cx += fs * {"I": 0.34, " ": 0.28, "!": 0.36, ".": 0.3, "…": 0.6, "M": 0.8, "W": 0.85}.get(ch, 0.66)
    p.raw(s)
    return p.svg()


def glare_burst(i):
    """Éclats blancs taillés autour du mot, et minuscule Meursault qui se protège les yeux, en bas."""
    p = Pen(1821 + i)
    for k in range(20):
        a = math.radians(k * 18 + i * 6)
        r1, r2 = 320 + (k % 3) * 30, 520 + (k % 4) * 60
        cut(p, [(540 + math.cos(a) * r1, 600 + math.sin(a) * r1 * 0.85), (540 + math.cos(a) * r2, 600 + math.sin(a) * r2 * 0.85)],
            18 - (k % 3) * 4, WHITE if k % 2 else PAPER, "start")
    silhouette(p, 540, 1120, 170, i % 2, offset=B)
    p.raw(f'<path d="{sm([(526, 1120 - 152), (566, 1120 - 160), (580, 1120 - 140)], False, n=3)}" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>')
    return p.svg()


# ================================================================ PLAN 19 : un couteau brille (macro)
def glare_bg():
    p = Pen(1901)
    p.raw(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="{Y}" filter="url(#spk)"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#dots1b)"/>')
    p.el(p.hand(ell(980, 120, 230, 230, 26), 1.4, True), WHITE, True, 7, offset=False)
    for y in range(420, 1300, 90):
        p.line([(x, y + 10 * math.sin(x / 60 + y)) for x in range(-20, W + 40, 60)], 2.6, 1.2, dash="40 26")
    p.fill(p.hand([(-20, 1180), (W + 20, 1160), (W + 20, H + 20), (-20, H + 20)], 2, True), "url(#dots2)", offset=False)
    p.raw(grain())
    return p.svg()


def knife(t):
    """La main de l'Arabe (manche bleue, poing noir) tire le couteau ; l'éclat de la lame grandit (plan joué une fois)."""
    p = Pen(1902)
    # la manche de bleu de chauffe, le poing
    sl = [(-60, 1180), (180, 960), (290, 1060), (60, 1330)]
    p.el(p.hand(sl, 1, True), "url(#hatch2)", True, 6, offset=False)
    fist = [(200, 900), (300, 860), (380, 900), (390, 980), (330, 1040), (230, 1030), (190, 970)]
    p.silhouette_fill(p.hand(fist, 0.6, True), back=B)
    for k in range(3):
        p.line([(250 + k * 40, 890 - k * 8), (262 + k * 40, 930 - k * 8)], 4, 0.3, ink=PAPER)
    # la lame : papier, fil jaune, reflet blanc
    blade = [(380, 890), (650, 600), (720, 530), (700, 610), (440, 970)]
    el_under(p, p.hand(blade, 0.6, True), B, 6, 1.2)
    p.line([(400, 900), (705, 556)], 6, 0.4, ink=Y)
    p.line([(450, 905), (650, 680)], 4, 0.4, ink=WHITE)
    p.el(p.hand([(350, 880), (400, 860), (440, 960), (400, 990)], 0.4, True), Y, True, 5)          # la garde
    # l'éclat au bout de la lame, qui grandit
    gx, gy = 716, 540
    r = 50 + 230 * t
    for k in range(4):
        a = math.radians(k * 90 + 20)
        p.raw(f'<path d="{sm([(gx + math.cos(a) * r, gy + math.sin(a) * r), (gx + math.cos(a + 0.35) * r * 0.16, gy + math.sin(a + 0.35) * r * 0.16), (gx, gy), (gx + math.cos(a - 0.35) * r * 0.16, gy + math.sin(a - 0.35) * r * 0.16)], n=2)}" fill="{WHITE}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
    for k in range(10):
        a = math.radians(k * 36 + 5)
        p.line([(gx + math.cos(a) * r * 0.45, gy + math.sin(a) * r * 0.45), (gx + math.cos(a) * r * 0.7, gy + math.sin(a) * r * 0.7)], 5, 0.4)
    # la lumière qui bondit vers nous (vers le haut à gauche) : un coin blanc qui s'élargit
    if t > 0.25:
        w = (t - 0.25) / 0.75
        p.raw(f'<path d="{p.hand([(gx, gy), (-40, 100 - 160 * w), (-40, 200 + 260 * w)], 2, True)}" fill="{WHITE}" opacity="{0.35 + 0.4 * w:.2f}"/>')
    return p.svg()


# ================================================================ PLANS 20 et 25 (muets) : aplat noir + onomatopée
def shot_sparks(i):
    """Éclats jaunes autour de « PAN ! »."""
    p = Pen(2001 + i)
    for k in range(14):
        a = math.radians(k * 25.7 + i * 9)
        r1, r2 = 300 + (k % 3) * 24, 430 + (k % 4) * 46
        cut(p, [(540 + math.cos(a) * r1, 620 + math.sin(a) * r1 * 0.8), (540 + math.cos(a) * r2, 620 + math.sin(a) * r2 * 0.8)], 16 - (k % 3) * 4, Y, "start")
    p.raw(f'<path d="{sm(ell(540, 1080, 60 + 10 * i, 26 + 4 * i, 12), n=3)}" fill="none" stroke="{PAPER}" stroke-width="6" stroke-dasharray="14 12"/>')   # fumée minuscule
    return p.svg()


def blade_tiny(i):
    """Plan 25 : détail minuscule sous « CLAC. » — la silhouette d'une guillotine, à peine visible."""
    p = Pen(2501)
    x, y, h = 540, 1130, 200
    for xx in (x - 50, x + 50):
        p.raw(f'<rect x="{xx - 8}" y="{y - h}" width="16" height="{h}" fill="{B}"/>')
    p.raw(f'<rect x="{x - 66}" y="{y - h - 14}" width="132" height="16" fill="{B}"/>')
    p.raw(f'<path d="M{x - 42},{y - h + 26 + i * 4} L{x + 42},{y - h + 10 + i * 4} L{x + 42},{y - h + 56 + i * 4} L{x - 42},{y - h + 56 + i * 4} Z" fill="{PAPER}"/>')
    p.raw(f'<rect x="{x - 80}" y="{y}" width="160" height="14" fill="{B}"/>')
    return p.svg()


# ================================================================ PLAN 21 : encore quatre coups — quatre éclairs, coupes sèches
SHOTS = [1, 7, 13, 19]          # images où part chaque coup (24 images, 3,1 s)
MUZZLE = (506, 943)


def shots_bg():
    p = Pen(2101)
    p.raw(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')
    p.raw(f'<rect width="{W}" height="360" fill="{Y}" filter="url(#spk)"/>')
    p.raw(f'<rect width="{W}" height="360" fill="url(#dots1b)"/>')
    p.el(p.hand(ell(150, 110, 70, 70, 16), 1, True), WHITE, True, 5, offset=False)
    p.fill(p.hand([(-20, 350), (W + 20, 340), (W + 20, 420), (-20, 440)], 1.2, True), B, offset=False)
    p.raw(f'<path d="{p.hand([(-20, 440), (W + 20, 420), (W + 20, H + 20), (-20, H + 20)], 2, True)}" fill="url(#dots1)" opacity="0.7"/>')
    # le rocher, plus près qu'au plan 17, et son ombre
    rock = [(-40, 700), (40, 520), (200, 430), (380, 450), (520, 560), (560, 720)]
    p.raw(f'<path d="{p.hand(rock, 2, True)}" fill="{B}" transform="translate({DX * 1.4},{DY * 1.4})" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(rock, 2, True)}" fill="{INK}"/>')
    for pts in (((80, 540), (180, 480), (280, 480)), ((300, 520), (400, 560), (460, 640))):
        cut(p, list(pts), 12, PAPER)
    p.fill(p.hand([(-40, 700), (600, 720), (640, 820), (-40, 830)], 2, True), "url(#hatch2)", offset=False)
    # le corps immobile, couché dans l'ombre : une silhouette plate, sans détail
    p.silhouette_fill(sm([(120, 770), (160, 752), (330, 760), (420, 772), (420, 790), (330, 798), (160, 796), (120, 790)], n=4), back=B)
    p.silhouette_fill(sm(ell(96, 776, 26, 22, 12), n=3), back=B)
    p.raw(grain())
    return p.svg()


def revolver_hand():
    """La main de Meursault et le revolver, en aplat noir, qui visent vers le rocher."""
    p = Pen(2102)
    def gun(col, tr=""):
        o = f'<g{tr}><g transform="translate(760 1000) rotate(12)">'
        o += f'<path d="{sm([(60, 80), (200, 180), (420, 380)], False, n=4)}" fill="none" stroke="{col}" stroke-width="130" stroke-linecap="round"/>'
        o += f'<rect x="-262" y="-20" width="210" height="34" rx="6" fill="{col}"/>'
        o += f'<rect x="-262" y="-34" width="20" height="16" fill="{col}"/>'
        o += f'<path d="{sm(ell(-40, 0, 56, 44, 14), n=3)}" fill="{col}"/><path d="{poly([(-90, -36), (40, -36), (50, 30), (-90, 30)])}" fill="{col}"/>'
        o += f'<path d="{sm([(10, 10), (80, 20), (100, 140), (40, 150)], n=3)}" fill="{col}"/>'
        o += f'<path d="{sm(ell(50, 70, 74, 64, 14), n=3)}" fill="{col}"/>'
        o += f'<path d="{sm([(-30, 40), (-60, 70), (-20, 100), (10, 60)], n=3)}" fill="none" stroke="{col}" stroke-width="10"/>'
        return o + '</g></g>'
    p.raw(gun(B, f' transform="translate({-DX * 1.2},{-DY * 0.6})" filter="url(#spk)"'))
    p.raw(gun(INK))
    p.raw('<g transform="translate(760 1000) rotate(12)">')
    cut(p, [(-250, -10), (-150, -12), (-60, -10)], 7, PAPER)
    for k in range(3):
        cut(p, [(-70 + k * 22, -24), (-64 + k * 22, 18)], 5, PAPER)
    p.raw('</g>')
    return p.svg()


def shots_overlay(f):
    """Image f : éclair blanc pendant deux images à chaque coup ; les traits du compte s'ajoutent en haut à gauche."""
    p = Pen(2103 + f)
    n = sum(1 for s_ in SHOTS if f >= s_)
    flash = any(s_ <= f < s_ + 2 for s_ in SHOTS)
    if flash:
        p.raw(f'<rect width="{W}" height="{H}" fill="{WHITE}" opacity="0.93"/>')
        p.raw(f'<rect width="{W}" height="{H}" fill="url(#dots1)" opacity="0.35"/>')
        mx, my = MUZZLE
        for k in range(16):
            a = math.radians(k * 22.5 + f * 7)
            r1, r2 = 60, 260 + (k % 3) * 120
            cut(p, [(mx + math.cos(a) * r1, my + math.sin(a) * r1), (mx + math.cos(a) * r2, my + math.sin(a) * r2)], 26 - (k % 3) * 6, Y if k % 2 else INK, "start")
        p.raw(f'<path d="{sm(ell(mx, my, 70, 60, 14), n=3)}" fill="{Y}" stroke="{INK}" stroke-width="6"/>')
    for k in range(n):        # le compte des coups
        x = 640 + k * 70
        p.raw(f'<path d="{taper_d([(x, 90), (x + 8, 170), (x + 4, 250)], 26, "mid")}" fill="{INK}"/>')
    return p.svg()


# ================================================================ LE TRIBUNAL (plans 22 et 24)
def court_bg(view="wide"):
    p = Pen(2201 if view == "wide" else 2401)
    p.raw(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')
    # hautes fenêtres à stores, la lumière jaune qui entre
    xs = (60, 420, 780) if view == "wide" else (520, 860)
    for x in xs:
        win = [(x, 80), (x + 240, 76), (x + 240, 560), (x, 566)]
        p.raw(f'<path d="{p.hand(win, 1, True)}" fill="{Y}" filter="url(#spk)"/>')
        p.raw(f'<path d="{p.hand(win, 1, True)}" fill="url(#dots1b)"/>')
        for y in range(110, 560, 36):
            p.line([(x + 6, y), (x + 234, y - 4)], 4, 0.6, ink=PAPER)
        p.line(win + [win[0]], 7, 1)
        p.fill(p.hand([(x, 566), (x + 240, 560), (x + 320, H + 20), (x - 60, H + 20)], 3, True), "url(#dots1)", offset=False)
    # boiseries
    p.el(p.hand([(-20, 640), (W + 20, 630), (W + 20, H + 20), (-20, H + 20)], 1.5, True), "url(#hatch1)", True, 6, offset=False)
    for x in range(30, W, 170):
        p.el(p.hand([(x, 680), (x + 130, 678), (x + 130, 900), (x, 902)], 0.8, True), None, True, 3, base=False)
    # l'horloge
    cx, cy = (360, 140) if view == "wide" else (300, 200)
    p.el(p.hand(ell(cx, cy, 52, 52, 16), 0.8, True), B, True, 5)
    p.line([(cx, cy), (cx, cy - 36)], 6, 0.3); p.line([(cx, cy), (cx + 26, cy + 8)], 6, 0.3)
    if view == "close":
        # le box des accusés, au fond à droite, et Meursault dedans, minuscule
        p.el(p.hand([(640, 760), (1060, 750), (1060, 980), (640, 990)], 1, True), "url(#hatch2)", True, 6, offset=False)
        for x in range(660, 1060, 50):
            p.line([(x, 760), (x, 640)], 5, 0.5)
        p.line([(640, 640), (1060, 630)], 8, 1)
        silhouette(p, 860, 900, 300, 2, offset=B)
        p.el(p.hand([(640, 760), (1060, 750), (1060, 990), (640, 1000)], 1, True), "url(#hatch2)", True, 6, offset=False)
    p.raw(grain())
    return p.svg()


def fans(i, spots):
    """Ventilateurs au plafond : les pales tournent (boucle de 4 images = un quart de tour)."""
    p = Pen(2211)
    for (x, y, r) in spots:
        p.line([(x, -20), (x, y - 20)], 6, 0.5)
        for k in range(4):
            a = math.radians(k * 90 + i * 22.5)
            bl = [(x, y), (x + math.cos(a - 0.18) * r, y + math.sin(a - 0.18) * r * 0.3), (x + math.cos(a) * r * 1.05, y + math.sin(a) * r * 0.32),
                  (x + math.cos(a + 0.18) * r, y + math.sin(a + 0.18) * r * 0.3)]
            p.el(p.hand(bl, 0.5, True), "url(#hatch2)", True, 4)
        p.el(p.hand(ell(x, y, 24, 14, 10), 0.4, True), Y, True, 4)
        motion_lines(p, [((x - r - 10, y + 20), (x - r + 20, y + 30)), ((x + r - 20, y - 6), (x + r + 10, y + 4))], 4)
    return p.svg()


def jurors(i):
    """Les jurés en rang derrière leur balustre, en silhouettes ; certains s'éventent avec un journal (boucle)."""
    p = Pen(2202)
    hats = ["felt", None, "boater", None, "felt", None, "cap"]
    for k in range(7):
        x = 110 + k * 145
        y = 900 + (k % 2) * 16
        sh = [(x - 70, y + 200), (x - 64, y + 60), (x - 34, y + 30), (x + 34, y + 30), (x + 64, y + 60), (x + 70, y + 200)]
        head = ell(x, y - 20, 42, 50, 14)
        for col, tr in ((Y, f' transform="translate({-DX * 1.2},{-DY * 0.5})" filter="url(#spk)"'), (INK, "")):
            p.raw(f'<g{tr}><path d="{p.hand(sh, 0.6, True)}" fill="{col}"/><path d="{sm(head, n=4)}" fill="{col}"/></g>')
        h = hats[k]
        if h == "felt":
            p.raw(f'<path d="{p.hand([(x - 64, y - 52), (x + 64, y - 56), (x + 44, y - 64), (x + 40, y - 104), (x - 40, y - 100), (x - 44, y - 62)], 0.5, True)}" fill="{INK}" stroke="{B}" stroke-width="4"/>')
        if h == "boater":
            p.raw(f'<path d="{p.hand([(x - 66, y - 54), (x + 66, y - 56), (x + 42, y - 62), (x + 42, y - 90), (x - 42, y - 88), (x - 42, y - 60)], 0.5, True)}" fill="{PAPER}" stroke="{INK}" stroke-width="5"/>')
            p.line([(x - 40, y - 70), (x + 40, y - 72)], 8, 0.3, ink=B)
        if h == "cap":
            p.raw(f'<path d="{sm([(x - 46, y - 50), (x + 50, y - 60), (x + 80, y - 44), (x + 40, y - 40)], n=3)}" fill="{INK}" stroke="{Y}" stroke-width="4"/>')
        if k in (1, 4):       # l'éventail de journal, qui va et vient
            a = (-30, -10, -40, -15)[(i + k) % 4]
            p.raw(f'<g transform="rotate({a} {x + 50} {y + 80})"><path d="{p.hand([(x + 50, y + 80), (x + 150, y - 10), (x + 170, y + 20), (x + 60, y + 96)], 0.5, True)}" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>'
                  f'<path d="M{x + 80},{y + 60} L{x + 150},{y + 6} M{x + 86},{y + 74} L{x + 156},{y + 22}" stroke="{INK}" stroke-width="2"/></g>')
    # la balustrade du banc des jurés, devant eux
    p.el(p.hand([(-20, 1060), (W + 20, 1050), (W + 20, 1260), (-20, 1270)], 1, True), "url(#hatch1)", True, 6, offset=False)
    for x in range(20, W, 80):
        p.line([(x, 1070), (x, 1250)], 6, 0.8)
    p.line([(-20, 1060), (W + 20, 1050)], 12, 1)
    return p.svg()


# ================================================================ PLAN 23 : les objets du début, en pièces à conviction
def evidence_bg():
    p = Pen(2301)
    p.raw(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')
    # le tapis de la table du greffe, bleu, et son bord
    top = [(-20, 260), (W + 20, 240), (W + 20, H + 20), (-20, H + 20)]
    p.raw(f'<path d="{p.hand(top, 2, True)}" fill="url(#hatch2)"/>')
    p.raw(f'<path d="{p.hand(top, 2, True)}" fill="{B}" opacity="0.25" filter="url(#spk)"/>')
    p.line([(-20, 260), (W + 20, 240)], 8, 1)
    p.raw(f'<rect width="{W}" height="250" fill="url(#dots1)"/>')
    for x in range(40, W, 170):
        p.line([(x, 0), (x + 4, 250)], 3, 1)
    # le dossier du procès, l'encrier
    p.el(p.hand([(620, 1080), (1040, 1060), (1060, 1320), (640, 1340)], 1, True), Y, True, 6)
    p.text(840, 1200, "AFFAIRE MEURSAULT", 34, "Liberation Sans Narrow, sans-serif", 700, anchor="middle", rotate=-2.5, spacing=2)
    p.el(p.hand(ell(160, 1200, 60, 30, 14), 0.6, True), None, True, 5)
    p.raw(f'<path d="{sm(ell(160, 1180, 44, 18, 12), n=3)}" fill="{INK}"/>')
    p.raw(grain())
    return p.svg()


def tag(p, x, y, n, a=-6):
    """Étiquette de pièce à conviction, attachée par une ficelle."""
    p.raw(f'<g transform="rotate({a} {x} {y})">')
    p.el(p.hand([(x, y), (x + 130, y), (x + 150, y + 30), (x + 130, y + 60), (x, y + 60)], 0.4, True), Y, True, 3.5)
    p.raw(f'<circle cx="{x + 128}" cy="{y + 30}" r="7" fill="{PAPER}" stroke="{INK}" stroke-width="3"/>')
    p.text(x + 14, y + 42, f"N° {n}", 30, "Liberation Sans Narrow, sans-serif", 700)
    p.raw('</g>')


def evidence(stage):
    """Les pièces apparaissent une à une : le télégramme, la cigarette, la tasse froide, le billet de cinéma."""
    p = Pen(2302)
    if stage >= 1:   # le télégramme, plié
        p.raw('<g transform="rotate(-8 240 450)">')
        el_under(p, p.hand([(80, 330), (420, 320), (430, 560), (90, 570)], 0.8, True), Y, 5, 1.3)
        p.raw(f'<path d="{p.hand([(80, 330), (420, 320), (420, 370), (82, 380)], 0.6, True)}" fill="{B}"/>')
        p.text(250, 362, "TÉLÉGRAMME", 30, "Liberation Sans Narrow, sans-serif", 700, fill=WHITE, anchor="middle", spacing=4)
        p.text(110, 440, "MÈRE DÉCÉDÉE.", 30, "Liberation Mono, monospace", 700)
        p.text(110, 490, "ENTERREMENT", 30, "Liberation Mono, monospace", 700)
        p.line([(250, 330), (250, 560)], 2, 1, dash="6 8")
        p.raw('</g>')
        p.line([(420, 330), (470, 300), (500, 330)], 3, 1)
        tag(p, 480, 300, 1, -10)
    if stage >= 2:   # la cigarette éteinte, sa cendre
        c0, c1 = (620, 520), (900, 470)
        p.el(p.hand([c0, c1, (c1[0] + 6, c1[1] + 30), (c0[0] + 6, c0[1] + 30)], 0.5, True), None, True, 5)
        p.raw(f'<path d="{p.hand([c0, (c0[0] + 80, c0[1] - 14), (c0[0] + 86, c0[1] + 16), (c0[0] + 6, c0[1] + 30)], 0.5, True)}" fill="url(#hatch1)"/>')
        p.raw(f'<path d="{sm([c1, (c1[0] + 30, c1[1] - 4), (c1[0] + 36, c1[1] + 26), (c1[0] + 6, c1[1] + 30)], n=3)}" fill="{INK}"/>')
        for k in range(3):
            p.raw(f'<circle cx="{960 + k * 18}" cy="{520 + (k % 2) * 10}" r="{6 - k}" fill="{INK}"/>')
        p.line([(900, 470), (930, 420), (900, 390)], 3, 1)
        tag(p, 860, 340, 2, 8)
    if stage >= 3:   # la tasse de café au lait, froide : plus de vapeur
        cx, cy = 300, 880
        p.el(p.hand(ell(cx, cy + 40, 200, 54, 22), 1, True), "url(#dots2)", True, 6)
        body = [(cx - 130, cy - 140), (cx + 130, cy - 140), (cx + 112, cy - 34), (cx + 70, cy + 18), (cx - 70, cy + 18), (cx - 112, cy - 34)]
        p.el(p.hand([(cx + 122, cy - 110), (cx + 186, cy - 120), (cx + 206, cy - 76), (cx + 176, cy - 34), (cx + 112, cy - 44)], 0.6, False), None, True, 14, base=False)
        el_under(p, p.hand(body, 0.8, True), B, 6, 1.2)
        p.el(p.hand(ell(cx, cy - 140, 130, 30, 20), 0.6, True), None, True, 6)
        p.raw(f'<path d="{p.hand(ell(cx, cy - 136, 110, 20, 18), 0.6, True)}" fill="{Y}" filter="url(#spk)"/>')
        p.line([(cx - 60, cy - 140), (cx + 40, cy - 134)], 3, 1, ink=INK)        # peau du lait froid
        p.line([(cx + 190, cy - 90), (cx + 260, cy - 150)], 3, 1)
        tag(p, cx + 230, cy - 210, 3, -4)
    if stage >= 4:   # le billet de cinéma
        p.raw('<g transform="rotate(7 760 820)">')
        el_under(p, p.hand([(620, 740), (920, 740), (920, 900), (620, 900)], 0.6, True), Y, 5, 1.3)
        for k in range(6):
            p.raw(f'<circle cx="620" cy="{760 + k * 26}" r="8" fill="{B}"/>')
        p.text(770, 800, "CINÉMA", 44, "Liberation Sans Narrow, sans-serif", 700, anchor="middle", spacing=6)
        p.text(770, 850, "UNE PLACE · SAMEDI", 24, "Liberation Mono, monospace", 700, anchor="middle")
        p.line([(660, 870), (880, 870)], 2, 0.8, dash="4 8")
        p.raw('</g>')
        p.line([(900, 760), (950, 700)], 3, 1)
        tag(p, 900, 630, 4, -12)
    return p.svg()


# ================================================================ PLAN 24 : le procureur, doigt pointé
def prosecutor(i):
    """Le procureur de profil, en robe noire et rabat blanc ; le doigt pointe vers le box, la bouche s'ouvre (boucle)."""
    p = Pen(2402)
    jab = (0, 18, 6, 22)[i % 4]
    talk = i % 2
    # la robe
    robe = [(150, 640), (300, 590), (470, 590), (560, 620), (600, 760), (620, H + 40), (100, H + 40), (120, 800)]
    p.raw(f'<path d="{p.hand(robe, 1, True)}" fill="{B}" transform="translate({DX * 1.2},{DY})" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(robe, 1, True)}" fill="{INK}"/>')
    for pts in (((300, 700), (280, 900), (300, 1200)), ((420, 700), (450, 950), (440, 1250))):
        cut(p, list(pts), 8, PAPER)
    # le bras tendu, manche large, la main qui pointe
    sleeve = [(480, 640), (640 + jab, 560), (760 + jab, 520), (790 + jab, 600), (660 + jab, 690), (520, 760)]
    p.raw(f'<path d="{p.hand(sleeve, 1, True)}" fill="{B}" transform="translate({DX * 1.2},{DY})" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(sleeve, 1, True)}" fill="{INK}"/>')
    hx, hy = 800 + jab, 556
    fist = [(hx - 30, hy - 30), (hx + 40, hy - 36), (hx + 60, hy), (hx + 40, hy + 40), (hx - 20, hy + 44), (hx - 40, hy + 10)]
    p.raw(f'<path d="{sm([(hx + 40, hy - 26), (hx + 150, hy - 46)], False, n=2)}" fill="none" stroke="{INK}" stroke-width="34" stroke-linecap="round"/>')
    p.el(p.hand(fist, 0.4, True), None, True, 5)
    p.raw(f'<path d="{sm([(hx + 40, hy - 26), (hx + 150, hy - 46)], False, n=2)}" fill="none" stroke="{PAPER}" stroke-width="24" stroke-linecap="round"/>')
    for k in range(3):
        p.line([(hx + 10 + k * 14, hy - 10), (hx + 14 + k * 14, hy + 30)], 3, 0.2)
    motion_lines(p, [((hx + 190, hy - 90), (hx + 230, hy - 110)), ((hx + 200, hy - 40), (hx + 250, hy - 44)), ((hx + 190, hy + 10), (hx + 230, hy + 30))], 6)
    # le rabat blanc
    p.el(p.hand([(390, 590), (430, 590), (436, 700), (396, 700)], 0.4, True), None, True, 4)
    p.el(p.hand([(436, 590), (476, 592), (480, 700), (440, 700)], 0.4, True), None, True, 4)
    # la tête de profil, tournée vers la droite
    face = [(420, 330), (480, 338), (508, 376), (502, 400), (536, 448), (510, 460), (514, 474), (504, 482 + 6 * talk), (512, 498 + 8 * talk),
            (502, 520 + 6 * talk), (508, 548), (474, 568), (430, 566), (400, 520), (384, 450)]
    el_under(p, p.hand(face, 0.6, True), B, 5, 0.8)
    if talk:
        p.raw(f'<path d="{sm([(504, 482), (488, 490), (504, 506)], n=2)}" fill="{INK}"/>')
    hair = [(364, 460), (360, 380), (392, 326), (446, 310), (486, 328), (470, 344), (430, 348), (408, 384), (404, 460)]
    p.raw(f'<path d="{p.hand(hair, 0.5, True)}" fill="{INK}"/>')
    p.el(p.hand(ell(414, 454, 18, 28, 10), 0.4, True), None, True, 4)
    p.line([(462, 380), (500, 390)], 8, 0.3)                     # sourcil froncé
    p.raw(f'<circle cx="484" cy="406" r="6" fill="{INK}"/>')
    p.raw(f'<path d="{sm([(476, 462), (512, 458), (520, 468), (490, 474)], n=2)}" fill="{INK}"/>')   # moustache
    p.line([(440, 566), (446, 600)], 5, 0.4); p.line([(490, 556), (486, 596)], 5, 0.4)
    return p.svg()


# ================================================================ LA CELLULE (plans 26 et 27)
def cell_bg(night=False):
    p = Pen(2601 if not night else 2701)
    p.raw(f'<rect width="{W}" height="{H}" fill="{PAPER}"/>')
    if night:
        p.raw(f'<rect width="{W}" height="{H}" fill="url(#dots2)" opacity="0.55"/>')
    # les pierres du mur
    for r_ in range(16):
        y = 40 + r_ * 84
        p.line([(-20, y), (W + 20, y + 4)], 2.2, 2.5)
        for x in range((r_ % 2) * 80, W, 160):
            p.line([(x, y), (x + 4, y + 84)], 2.2, 2)
    # la fenêtre haute, à barreaux
    win = [(380, 140), (720, 134), (724, 420), (384, 426)]
    if night:
        p.raw(f'<path d="{p.hand(win, 1, True)}" fill="{INK}"/>')
        p.raw(f'<path d="{p.hand(win, 1, True)}" fill="url(#dots2)" opacity="0.6"/>')
    else:
        p.raw(f'<path d="{p.hand(win, 1, True)}" fill="{Y}" filter="url(#spk)"/>')
        p.raw(f'<path d="{p.hand(win, 1, True)}" fill="url(#dots1b)"/>')
    p.line(win + [win[0]], 10, 1)
    for x in range(440, 720, 66):
        p.line([(x, 136), (x + 2, 424)], 12, 0.5)
    # la lumière qui tombe de la fenêtre : jaune le jour, bleue la nuit, rayée par les barreaux
    beam = [(384, 426), (724, 420), (900, 1300), (300, 1320)]
    p.raw(f'<path d="{p.hand(beam, 2, True)}" fill="{"url(#dots1)" if not night else "url(#dots2)"}" opacity="{0.8 if not night else 0.9}"/>')
    for k in range(5):
        x0 = 440 + k * 66
        p.raw(f'<path d="{p.hand([(x0, 426), (x0 + 12, 426), (x0 + 12 + 120 + k * 40, 1310), (x0 + 120 + k * 40, 1310)], 1, True)}" fill="{PAPER}" opacity="0.85"/>')
    # la couchette, à gauche ; le sol
    p.el(p.hand([(-20, 1000), (420, 980), (430, 1080), (-20, 1100)], 1, True), "url(#hatch2)", True, 6, offset=False)
    p.line([(40, 1100), (40, 1260)], 10, 1); p.line([(380, 1080), (380, 1250)], 10, 1)
    p.line([(-20, 1250), (W + 20, 1240)], 6, 1.5)
    if not night:   # le seau, à droite
        p.el(p.hand([(860, 1140), (980, 1140), (966, 1250), (874, 1250)], 0.8, True), "url(#hatch2)", True, 5, offset=False)
        p.line([(860, 1140), (920, 1080), (980, 1140)], 4, 1)
    p.raw(grain())
    return p.svg()


def chaplain_scene(i):
    """Meursault (silhouette) se jette vers l'aumônier en criant ; l'aumônier recule, le crucifix levé (boucle)."""
    p = Pen(2602)
    sh = (0, 8, -4, 10)[i % 4]
    # l'aumônier : soutane, col blanc, crucifix
    ax, ay = 760, 1240
    sou = [(ax - 70, ay - 560), (ax + 70, ay - 560), (ax + 120, ay - 300), (ax + 170, ay), (ax - 150, ay), (ax - 110, ay - 300)]
    p.raw(f'<g transform="rotate({3 + (i % 2) * 2} {ax} {ay})">')
    for col, tr in ((Y, f' transform="translate({DX * 1.2},{-DY * 0.5})" filter="url(#spk)"'), (INK, "")):
        p.raw(f'<g{tr}><path d="{p.hand(sou, 0.6, True)}" fill="{col}"/><path d="{sm(ell(ax + 10, ay - 640, 58, 68, 14), n=4)}" fill="{col}"/></g>')
    p.raw(f'<path d="{p.hand([(ax - 40, ay - 570), (ax + 50, ay - 570), (ax + 46, ay - 548), (ax - 36, ay - 548)], 0.3, True)}" fill="{WHITE}"/>')
    for k in range(9):
        p.raw(f'<circle cx="{ax + 2}" cy="{ay - 520 + k * 52}" r="6" fill="{PAPER}"/>')
    # bras levé, crucifix jaune
    p.raw(f'<path d="{sm([(ax + 60, ay - 520), (ax + 140, ay - 620), (ax + 150, ay - 720)], False, n=4)}" fill="none" stroke="{INK}" stroke-width="44" stroke-linecap="round"/>')
    cx_, cy_ = ax + 150, ay - 800
    for (a, b) in (((cx_, cy_ - 80), (cx_, cy_ + 70)), ((cx_ - 46, cy_ - 30), (cx_ + 46, cy_ - 30))):
        p.raw(f'<path d="M{a[0]},{a[1]} L{b[0]},{b[1]}" stroke="{INK}" stroke-width="30" stroke-linecap="round"/><path d="M{a[0]},{a[1]} L{b[0]},{b[1]}" stroke="{Y}" stroke-width="18" stroke-linecap="round"/>')
    p.raw('</g>')
    # Meursault, penché en avant, bras tendus vers le col de l'aumônier
    mx, my = 300 + sh, 1240
    u = 90
    head = ell(mx + 90, my - 7.2 * u, 0.56 * u, 0.66 * u, 14)
    torso = [(mx - 60, my - 3.3 * u), (mx - 20, my - 6.2 * u), (mx + 60, my - 6.6 * u), (mx + 140, my - 6.2 * u), (mx + 120, my - 4.2 * u), (mx + 80, my - 3.2 * u)]
    legs = [[(mx - 20, my - 3.4 * u), (mx - 100, my - 1.6 * u), (mx - 150, my)], [(mx + 60, my - 3.4 * u), (mx + 80, my - 1.6 * u), (mx + 60, my)]]
    arms = [[(mx + 110, my - 6.1 * u), (mx + 260, my - 6.4 * u), (mx + 380, my - 6.4 * u)], [(mx + 90, my - 5.8 * u), (mx + 240, my - 5.6 * u), (mx + 370, my - 5.9 * u)]]
    def body(col, tr=""):
        o = f'<g{tr}><path d="{sm(head, n=4)}" fill="{col}"/><path d="{p.hand(torso, 0.5, True)}" fill="{col}"/>'
        for lg in legs:
            o += f'<path d="{sm(lg, False, n=4)}" fill="none" stroke="{col}" stroke-width="{0.62 * u:.1f}" stroke-linecap="round"/>'
        for a in arms:
            o += f'<path d="{sm(a, False, n=4)}" fill="none" stroke="{col}" stroke-width="{0.44 * u:.1f}" stroke-linecap="round"/>'
        return o + '</g>'
    p.raw(body(B, f' transform="translate({-DX * 1.2},{-DY * 0.5})" filter="url(#spk)"'))
    p.raw(body(INK))
    # le cri : éclats autour de la tête
    hx, hy = mx + 90, my - 7.2 * u
    for k in range(9):
        a = math.radians(-200 + k * 25 + i * 5)
        r1, r2 = 80, 140 + (k % 3) * 30
        p.line([(hx + math.cos(a) * r1, hy + math.sin(a) * r1), (hx + math.cos(a) * r2, hy + math.sin(a) * r2)], 9, 0.5, ink=INK if k % 2 else B)
    return p.svg()


def stars(i):
    """Les étoiles dans la fenêtre de la cellule (et au-dessus du mur, plan 28) : elles scintillent (boucle)."""
    p = Pen(2711 + i)
    for k, (x, y) in enumerate(((420, 200), (520, 170), (600, 260), (680, 190), (460, 340), (640, 360), (560, 300))):
        r = (10, 18, 12, 22)[(i + k) % 4]
        p.raw(f'<path d="{sm([(x, y - r), (x + r * 0.25, y - r * 0.25), (x + r, y), (x + r * 0.25, y + r * 0.25), (x, y + r), (x - r * 0.25, y + r * 0.25), (x - r, y), (x - r * 0.25, y - r * 0.25)], n=1)}" fill="{Y}"/>')
    return p.svg()


def seated_back(i):
    """Meursault assis sur la couchette, de dos, la tête levée vers la fenêtre ; calme (boucle de frémissement)."""
    p = Pen(2702)
    cx, by, u = 260, 1000, 92
    head = ell(cx + 10, by - 5.6 * u, 0.56 * u, 0.66 * u, 14, rot=-12)
    torso = [(cx - 1.0 * u, by), (cx - 0.86 * u, by - 1.6 * u), (cx - 0.98 * u, by - 3.4 * u), (cx - 1.08 * u, by - 4.5 * u),
             (cx - 0.3 * u, by - 4.95 * u), (cx + 0.36 * u, by - 4.95 * u), (cx + 1.1 * u, by - 4.5 * u), (cx + 1.0 * u, by - 3.4 * u),
             (cx + 0.88 * u, by - 1.6 * u), (cx + 1.02 * u, by)]
    arms = [[(cx - 1.0 * u, by - 4.3 * u), (cx - 1.28 * u, by - 2.6 * u), (cx - 1.2 * u, by - 1.0 * u)],
            [(cx + 1.02 * u, by - 4.3 * u), (cx + 1.3 * u, by - 2.6 * u), (cx + 1.22 * u, by - 1.0 * u)]]
    neck = [(cx - 0.24 * u, by - 4.95 * u), (cx + 0.3 * u, by - 4.95 * u), (cx + 0.3 * u, by - 5.2 * u), (cx - 0.24 * u, by - 5.2 * u)]
    for col, tr in ((B, f' transform="translate({-DX * 1.2},{-DY * 0.5})" filter="url(#spk)"'), (INK, "")):
        a_ = "".join(f'<path d="{sm(a, False, n=4)}" fill="none" stroke="{col}" stroke-width="{0.44 * u:.1f}" stroke-linecap="round"/>' for a in arms)
        p.raw(f'<g{tr}><path d="{sm(head, n=4)}" fill="{col}"/><path d="{poly(neck)}" fill="{col}"/><path d="{p.hand(torso, 0.5, True)}" fill="{col}"/>{a_}</g>')
    return p.svg()


# ================================================================ PLAN 28 : le mur blanc, de nuit, sous un réverbère (variante du plan 2)
def wall_night_bg():
    p = Pen(2801)
    p.raw(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    p.raw(f'<rect width="{W}" height="520" fill="url(#dots2)" opacity="0.6"/>')
    for (x, y, r) in ((120, 90, 10), (300, 200, 14), (520, 80, 8), (700, 160, 12), (880, 60, 16), (960, 240, 9), (420, 300, 7)):
        p.raw(f'<path d="{sm([(x, y - r), (x + r * 0.25, y - r * 0.25), (x + r, y), (x + r * 0.25, y + r * 0.25), (x, y + r), (x - r * 0.25, y + r * 0.25), (x - r, y), (x - r * 0.25, y - r * 0.25)], n=1)}" fill="{Y}"/>')
    # le mur à créneaux du plan 2, dans la nuit : papier dans le rond du réverbère, bleu tramé ailleurs
    top = 470
    pts = [(-20, top + 40)]
    x = -20
    while x < W + 40:
        pts += [(x, top + 40), (x, top - 30), (x + 70, top - 30), (x + 70, top + 40)]
        x += 120
    pts += [(W + 40, top + 40), (W + 40, 1090), (-20, 1090)]
    wall = p.hand(pts, 1.4, True)
    p.el(wall, None, True, 6)
    p.raw(f'<path d="{wall}" fill="url(#hatch2)"/>')
    p.raw('<defs><radialGradient id="lampe" cx="32%" cy="58%" r="45%"><stop offset="0%" stop-color="#fff" stop-opacity="1"/>'
          '<stop offset="70%" stop-color="#fff" stop-opacity="0.9"/><stop offset="100%" stop-color="#fff" stop-opacity="0"/></radialGradient>'
          f'<mask id="m_lampe"><rect width="{W}" height="{H}" fill="url(#lampe)"/></mask></defs>')
    p.raw(f'<g mask="url(#m_lampe)"><path d="{wall}" fill="{PAPER}"/><path d="{wall}" fill="url(#dots1)" opacity="0.8"/></g>')
    p.line(pts + [pts[0]], 6, 1.4)
    for row in range(8):
        yy = top + 70 + row * 74
        p.line([(-10, yy), (W + 10, yy + 6)], 2, 3)
    # la porte en arc, noire
    arch = [(640, 1090), (640, 820), (680, 770), (740, 750), (800, 770), (840, 820), (840, 1090)]
    p.el(p.hand(arch, 1, True), B, True, 6)
    p.raw(f'<path d="{p.hand([(660, 1090), (660, 830), (700, 790), (740, 778), (780, 790), (820, 830), (820, 1090)], 1, True)}" fill="{INK}"/>')
    # le réverbère à gauche : fût, lanterne, halo jaune
    p.line([(200, H + 20), (204, 300)], 16, 1, ink=PAPER)
    p.line([(200, H + 20), (204, 300)], 8, 1)
    p.raw(f'<path d="{sm(ell(214, 270, 150, 150, 20), n=4)}" fill="{Y}" opacity="0.55" filter="url(#spk)"/>')
    p.el(p.hand([(170, 240), (250, 240), (264, 310), (156, 310)], 0.6, True), Y, True, 6, offset=False)
    p.raw(f'<path d="{p.hand([(160, 240), (210, 200), (260, 240)], 0.6, True)}" fill="{INK}"/>')
    # la route, dans le noir
    p.raw(f'<rect y="1090" width="{W}" height="300" fill="url(#dots2)" opacity="0.7"/>')
    p.raw(f'<path d="{p.hand([(60, 1100), (420, 1100), (520, H + 20), (-20, H + 20)], 2, True)}" fill="url(#dots1)" opacity="0.6"/>')
    p.line([(-20, 1090), (W + 20, 1096)], 6, 1.5, ink=PAPER)
    p.raw(grain())
    return p.svg()


def meursault_night(i):
    """Meursault debout, immobile, de dos ; son ombre part vers la droite, à l'opposé du réverbère."""
    p = Pen(2802)
    sh = [(500, 1290), (580, 1290), (900, 1330), (1080, 1360), (1060, 1380), (560, 1330)]
    p.raw(f'<path d="{p.hand(sh, 3, True)}" fill="{B}" opacity="0.95" filter="url(#spk)"/>')
    silhouette(p, 540, 1290, 760, 2)
    return p.svg()


# ================================================================ PLAN 29 : le soleil du plan 3, devenu noir, sur un aplat jaune ; la question
QUESTION = ["OU POUR NE PAS", "AVOIR PLEURÉ ?"]


def question_bg(show):
    p = Pen(2901)
    p.raw(flat_bg(Y, seed=2902).replace(f'<rect width="{W}" height="{H}" fill="url(#papier)"/>', ""))
    if show:      # bande de papier crème, texte noir, ombre décalée, légèrement inclinée
        for k, t in enumerate(QUESTION):
            y = 1060 + k * 118
            w_ = 70 + len(t) * 46
            x = 540 - w_ / 2 + (k * 30 - 15)
            band = p.hand([(x, y - 78), (x + w_, y - 78), (x + w_, y + 24), (x, y + 24)], 0.8, True)
            p.raw(f'<g transform="rotate({(-1.8, -1.5)[k]} 540 {y})"><path d="{band}" fill="{INK}" transform="translate(12,12)"/>'
                  f'<path d="{band}" fill="{WHITE}" stroke="{INK}" stroke-width="3"/>'
                  f'<text x="540" y="{y}" text-anchor="middle" font-family="Liberation Sans Narrow, sans-serif" font-weight="700" font-size="80" fill="{INK}" letter-spacing="2">{t}</text></g>')
    p.raw(grain())
    return p.svg()


def black_sun():
    """Le soleil du plan 3, devenu noir : rayons et disque en aplat noir, cercles taillés en clair, double bleu."""
    p = Pen(2903)
    cx, cy, R = 540, 470, 230
    shapes = []
    for k in range(18):
        a = math.radians(k * 20 + 10)
        r0, r1 = R + 26, R + (120 if k % 2 else 190)
        da = math.radians(4.5 if k % 2 else 6.5)
        shapes.append(p.hand([(cx + math.cos(a - da) * r0, cy + math.sin(a - da) * r0), (cx + math.cos(a) * r1, cy + math.sin(a) * r1),
                              (cx + math.cos(a + da) * r0, cy + math.sin(a + da) * r0)], 1.2, True))
    disc = p.hand(ell(cx, cy, R, R, 28), 2, True)
    for d in shapes + [disc]:
        p.silhouette_fill(d, back=B)
    for rr in (0.78, 0.55, 0.3):
        cut(p, ell(cx, cy, R * rr, R * rr, 22) + [ell(cx, cy, R * rr, R * rr, 22)[0]], 7, PAPER, "flat")
    return p.svg()


# ################################################################ TOUS LES PLANS
def plans():
    seeds = SEEDS[:4]
    P = {"c1": [], "c2": [], "c3": [], "c4": []}
    # plan 1 : les bandes du télégramme apparaissent une à une (seq [0.3, 0.7, 1.1] dans le storyboard), puis frémissent
    for i, (s, st) in enumerate(zip([3, 21, 40, 57, 3], [0, 1, 2, 3, 3])):
        P["c1"].append([doc(desk(), s, False, wob=4.5), doc(telegram(st), s + (9 if i == 4 else 0), True, (16, 20, 12, 0.36), tf="rotate(-4 540 680)")])
    for i, s in enumerate(seeds):
        P["c2"].append([doc(wall_bg(), s, False, wob=4.5), doc(meursault_back(i % 2), s, True, (0, 0, 1, 0.0))])
    # plans 3 et 4 : mouvement joué une seule fois sur la durée du plan (anim "once" dans le storyboard)
    # durées calées sur la voix off : ~8 images par seconde de plan
    N3, N4 = 27, 26
    sb3, ab4 = sun_bg(), asylum_bg()
    for i, s in enumerate(once_seeds(N3)):
        t = i / (N3 - 1)
        sc = 1.0 + 0.04 * (0.5 - 0.5 * math.cos(2 * math.pi * 2 * t))   # deux pulsations
        P["c3"].append([doc(sb3, s, False, wob=4.5), doc(sun(sc, 10 * t), s, True, (12, 16, 12, 0.3))])
    for i, s in enumerate(once_seeds(N4)):
        t = i / (N4 - 1)
        P["c4"].append([doc(ab4, s, False, wob=4.5), doc(cortege(t * 15 * 0.55), s, True, (8, 10, 6, 0.3), wob=3)])

    # ---- paquet 2 : plans 5 à 11
    P.update({k: [] for k in ("c5", "c6", "c7", "c8", "c9", "c10", "c11")})
    # plan 5 (2,5 s, once) : la vis fait un quart de tour et s'enfonce -> 20 images
    lb = lid_bg()
    for i, s in enumerate(once_seeds(20)):
        P["c5"].append([doc(lb, s, False, wob=4.5), doc(screw(i / 19), s, True, (14, 18, 12, 0.4), tf="rotate(-3 520 720)")])
    for i, s in enumerate(seeds):
        P["c6"].append([doc(vigil_bg(), s, False, wob=4.5), doc(cup_cig(i), s, True, (14, 18, 12, 0.36), tf="rotate(-2 400 820)")])
        P["c7"].append([doc(cemetery_bg(), s, False, wob=4.5), doc(mourner(i), s, True, (0, 0, 1, 0.0))])
        P["c9"].append([doc(bathing_bg(), s, False, wob=4.5), doc(marie_laughing(i), s, True, (16, 20, 12, 0.36), tf="rotate(-2 540 800)")])
        P["c10"].append([doc(cinema_bg(), s, False, wob=4.5), doc(audience(i), s, True, (10, 12, 8, 0.4))])
        P["c11"].append([doc(room_bg(), s, False, wob=4.5), doc(marie_asks(i), s, True, (16, 20, 12, 0.36), tf="rotate(1.5 540 800)")])
    # plan 8 (1,9 s, once) : les deux nageurs avancent vers la bouée -> 15 images
    sb = sea_bg()
    for i, s in enumerate(once_seeds(15)):
        P["c8"].append([doc(sb, s, False, wob=4.5), doc(swimmers(i / 14), s, True, (10, 12, 8, 0.36))])

    # ---- paquet 3 : plans 12 à 18
    P.update({k: [] for k in ("c12", "c13", "c14", "c15", "c16", "c17", "c18")})
    # plan 12 (2,6 s, once) : les épaules montent puis restent hautes -> 21 images
    wb = window_front_bg()
    for i, s in enumerate(once_seeds(32)):      # 3,97 s calés sur la voix
        t = i / 31
        L = min(1.0, (1 - math.cos(math.pi * min(1.0, t / 0.45))) / 2) if t < 0.45 else 1.0 - 0.08 * math.sin(math.pi * (t - 0.45) / 0.55)
        P["c12"].append([doc(wb, s, False, wob=4.5), doc(shrug(L), s, True, (0, 0, 1, 0.0))])
    for i, s in enumerate(seeds):
        P["c13"].append([doc(cafe_table_bg(), s, False, wob=4.5), doc(hands_ring(i), s, True, (14, 18, 12, 0.36), tf="rotate(-2 540 900)")])
        P["c14"].append([doc(landing_bg(), s, False, wob=4.5), doc(fight_shadows(i), s, False, wob=4.5),
                         doc(ajar_door(i), s, True, (14, 16, 12, 0.5))])
        P["c17"].append([doc(spring_bg(), s, False, wob=4.5), doc(arab_rest(i), s, True, (0, 0, 1, 0.0)), doc(heat_haze(i), s, False, wob=4.5)])
    # plan 15 : la lettre s'écrit ligne par ligne (seq [0.6, 1.3, 2.0]), puis frémit
    for i, (s, st) in enumerate(zip([3, 21, 40, 57, 3, 74], [1, 2, 3, 4, 4, 4])):
        P["c15"].append([doc(raymond_table_bg(), s, False, wob=4.5), doc(letter(st), s + (9 if i == 4 else 0), True, (16, 20, 12, 0.36), tf="rotate(-3 500 700)")])
    # plan 16 (2,2 s, once) : les trois hommes marchent -> 18 images
    bb = white_beach_bg()
    for i, s in enumerate(once_seeds(22)):      # 2,75 s calés sur la voix
        P["c16"].append([doc(bb, s, False, wob=4.5), doc(trio(i / 21), s, True, (0, 0, 1, 0.0))])
    # plan 18 (muet) : aplat jaune brûlé, « TCHING ! »
    fb = flat_bg(Y, burn=True)
    for i, s in enumerate(SEEDS[:3]):
        P["c18"].append([doc(fb, s, False, wob=4.5), doc(glare_burst(i), s, False, wob=4.5),
                         doc(onomatopee("TCHING !", 120, 690, 150, B, i, rot=-7, shake=8, grow=0.07), s, True, (16, 20, 12, 0.5))])

    # ---- paquet 4 : plans 19 à 29
    P.update({k: [] for k in ("c19", "c20", "c21", "c22", "c23", "c24", "c25", "c26", "c27", "c28", "c29")})
    # plan 19 (0,9 s, once) : l'éclat de la lame grandit -> 7 images
    gb = glare_bg()
    for i, s in enumerate(once_seeds(10)):      # 1,28 s calés sur la voix
        P["c19"].append([doc(gb, s, False, wob=4.5), doc(knife(i / 9), s, True, (14, 18, 12, 0.4), tf="rotate(-2 540 700)")])
    # plans 20 et 25 (muets) : aplat noir texturé + onomatopée
    fk = flat_bg(INK, seed=2001)
    fk2 = flat_bg(INK, seed=2502)
    for i, s in enumerate(SEEDS[:3]):
        P["c20"].append([doc(fk, s, False, wob=4.5), doc(shot_sparks(i), s, False, wob=4.5),
                         doc(onomatopee("PAN !", 230, 720, 240, Y, i, rot=-8, shake=12, grow=0.1), s, True, (16, 20, 12, 0.5))])
        P["c25"].append([doc(fk2, s, False, wob=4.5), doc(blade_tiny(i), s, False, wob=4.5),
                         doc(onomatopee("CLAC.", 170, 700, 220, B, i, rot=-4, shake=4, grow=0.02), s, True, (16, 20, 12, 0.5))])
    # plan 21 (3,1 s, once) : quatre éclairs -> 24 images
    sbg, rv = shots_bg(), revolver_hand()
    for f, s in enumerate(once_seeds(24)):
        P["c21"].append([doc(sbg, s, False, wob=4.5), doc(rv, s, True, (10, 12, 8, 0.4)), doc(shots_overlay(f), s, False, wob=4.5)])
    for i, s in enumerate(seeds):
        P["c22"].append([doc(court_bg("wide"), s, False, wob=4.5), doc(fans(i, ((300, 230, 150), (780, 200, 130))), s, False, wob=4.5),
                         doc(jurors(i), s, True, (10, 12, 8, 0.4))])
        P["c24"].append([doc(court_bg("close"), s, False, wob=4.5), doc(fans(i, ((900, 160, 120),)), s, False, wob=4.5),
                         doc(prosecutor(i), s, True, (16, 20, 12, 0.4))])
        P["c26"].append([doc(cell_bg(False), s, False, wob=4.5), doc(chaplain_scene(i), s, True, (12, 14, 10, 0.4))])
        P["c27"].append([doc(cell_bg(True), s, False, wob=4.5), doc(stars(i), s, False, wob=4.5), doc(seated_back(i), s, True, (0, 0, 1, 0.0))])
        P["c28"].append([doc(wall_night_bg(), s, False, wob=4.5), doc(meursault_night(i), s, True, (0, 0, 1, 0.0))])
    # plan 23 : les pièces apparaissent une à une (seq [1.0, 1.6, 2.2]), puis frémissent
    eb = evidence_bg()
    for i, (s, st) in enumerate(zip([3, 21, 40, 57, 74], [1, 2, 3, 4, 4])):
        P["c23"].append([doc(eb, s, False, wob=4.5), doc(evidence(st), s, True, (14, 18, 12, 0.36), tf="rotate(-1.5 540 700)")])
    # plan 29 : le soleil noir ; la question s'affiche à 0,5 s (seq [0.5]), puis frémit
    bs = black_sun()
    for i, (s, show) in enumerate(zip([3, 21, 40, 57], [False, True, True, True])):
        P["c29"].append([doc(question_bg(show), s, False, wob=4.5), doc(bs, s, True, (14, 18, 12, 0.4))])
    return P


if __name__ == "__main__":
    draft = "--brouillon" in _args
    only = [a for i, a in enumerate(_args) if not a.startswith("--") and (i == 0 or _args[i - 1] != "--scripts")]
    P = plans()
    if only:
        P = {k: v for k, v in P.items() if k in only}
    print(make_plans(P, "out", "img", draft=draft, book=BOOK))
