#!/usr/bin/env python3
"""Moteur « riso main levée » de la chaîne Un livre, une minute.

Un plan = un décor de fond + 1 ou 2 calques « stickers » (personnage, objet), chacun dessiné en SVG puis rendu en PNG.
Règles de style (validées sur Kafka, Camus, Le Horla) :
  - trait d'encre sans remplissage, bouts arrondis, épaisseurs variées, courbes organiques, rien à la règle ;
  - forme de couleur pleine décalée sous le trait (DX, DY) = défaut de calage riso ;
  - matières : trames de points, hachures, mouchetis (filtre spk), grain papier ;
  - tremblement du contour (filtre wobble) avec une graine différente à chaque image = frémissement ;
  - stickers : contour blanc arrondi + ombre portée + légère inclinaison ;
  - mode « gravure » (couverture très noire) : fond noir, formes taillées en clair (cut, gouge_rows, grass).

Usage minimal :
    import riso as R
    R.use_palette(c1="#ffb612", c2="#1f6fc4")          # les 2 encres du livre (+ noir et papier par défaut)
    p = R.Pen(1); p.raw(R.paper_rect()); p.el(p.hand(R.ell(540, 600, 200, 200, 20), 1.5, True), R.C1, True, 6)
    svg = R.doc(p.svg(), seed=3, sticker=False)
Motifs disponibles dans tout SVG produit par doc() : url(#dots1) url(#dots1b) url(#dots2) url(#hatch1) url(#hatch2)
url(#papier) url(#wall) ; filtre url(#spk) (manques d'encre dans un aplat).

Version 2 (décembre 2026) — ajouts, sans rien changer aux anciens rendus (les anciennes fonctions et les réglages
par défaut sont identiques ; un livre ancien se redessine pareil) :
  - use_finish("propre") : traits nets sans tremblé, grain fin régulier (toile()), contour sticker large (STK_R) ;
    LW = 3 épaisseurs (sujet, objets, décor) ; Figure.lw() proportionne le contour à la taille du personnage ;
  - formes nettes : lisse(), forme(), trait(), reflet(), ombre_trame(), ombre_couleur(), lumiere(), tailles() (nuit propre),
    boite() (objet en volume), ombre_portee(), livre_ouvert(), drape() (tissu, plis, frange), sticker_doc() ;
  - nuit riso par masses superposées : ink(), dot_ramp(), Reserve (la lumière = papier nu) ;
  - personnages : Figure (silhouette d'un seul tenant, membres fuselés, moufles, manteau, robe, signature sig=),
    POSES / pose() / lerp_pose() ; visage() = tête de face composée par la fiche du livre (FORMES, yeux, nez, bouche,
    sourcils, pilosité, cheveux, âge, accessoires, chapeaux, visage coupé) ; visage_profil() ;
  - méthode (voir references/style.md) : de dos ou de profil = silhouette noire ; de face = tête travaillée ;
    décor très détaillé avec 1 à 3 éléments animés sur leur propre calque.
Dépendance supplémentaire pour la v2 : shapely (pip install shapely --break-system-packages).
"""
import math, random

# ------------------------------------------------------------------ format et palette (réglés par la fiche du livre)
W, H = 1080, 1360           # plaque sous le bandeau titre (TikTok 1080 x 1920)
INK = "#221d1f"             # noir doux
PAPER = "#f6f0e4"           # papier blanc cassé
WHITE = "#fffdf7"           # reflets, contour des stickers
C1 = "#ff6c2f"              # encre 1 du livre
C2 = "#00a35a"              # encre 2 du livre
SHADOW = "#3b1606"          # teinte de l'ombre portée des stickers
DX, DY = 8, 7               # décalage de calage de la couleur
# Finition (v2, décembre 2026) : réglée par use_finish(). Les valeurs par défaut = le rendu des livres 1 à 6.
JIT = 1.0                   # force du tremblé des tracés à main levée (Pen.hand)
MOTTLE = (0.7, 0.55)        # nuages d'encre dans les aplats (filtre #spk) : (amplitude, plancher)
WOBK = 1.0                  # multiplicateur de l'ondulation des calques (doc)
LW = (6.5, 3.8, 2.6)        # hiérarchie fixe des traits : sujet, objets et détails, décor
BRUSH = False               # trait au pinceau : épaisseur qui varie le long du tracé (brushify)
STK_R = 9                   # rayon du contour blanc des stickers
FINISHES = {"brouillon": (1.0, (0.7, 0.55), 1.0, False), "net": (0.55, (0.32, 0.8), 0.5, False), "tres_net": (0.3, (0.12, 0.92), 0.25, True),
            "propre": (0.12, (0.0, 1.0), 0.12, False)}


def use_finish(level="net"):
    """Finition de la série : 'brouillon' (livres 1 à 6), 'net' ou 'tres_net'. À appeler avant de dessiner.
    Agit sur le tremblé des tracés, les nuages d'encre des aplats et l'ondulation des calques."""
    global JIT, MOTTLE, WOBK, BRUSH, STK_R
    JIT, MOTTLE, WOBK, BRUSH = FINISHES[level]
    STK_R = 10 if level == "propre" else 9


def use_palette(c1, c2, ink=None, paper=None, shadow=None):
    """Règle les encres du livre. À appeler avant de dessiner."""
    global C1, C2, INK, PAPER, SHADOW
    C1, C2 = c1, c2
    if ink: INK = ink
    if paper: PAPER = paper
    if shadow: SHADOW = shadow


# ------------------------------------------------------------------ géométrie
def crom(pts, n=10):
    """Spline de Catmull-Rom passant par les points."""
    out = []
    P = [pts[0]] + list(pts) + [pts[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            t = k / n; t2, t3 = t * t, t * t * t
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    out.append(tuple(pts[-1]))
    return out


def poly(pts, close=True):
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + (" Z" if close else "")


def sm(pts, close=True, n=8):
    """Contour lisse fermé (ou ouvert) passant par les points."""
    return poly(crom(list(pts) + ([pts[0]] if close else []), n), close)


def taper_d(pts, w, prof="mid", n=10):
    """Trait en fuseau (plein) le long des points. prof : mid | start | end | autre = presque constant."""
    P = crom(pts, n) if len(pts) > 2 else [pts[0], ((pts[0][0] + pts[1][0]) / 2, (pts[0][1] + pts[1][1]) / 2), pts[1]]
    m = len(P); L, Rr = [], []
    for i, (x, y) in enumerate(P):
        a = P[max(0, i - 1)]; b = P[min(m - 1, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]; l = math.hypot(dx, dy) or 1
        nx, ny = -dy / l, dx / l; t = i / (m - 1)
        f = {"mid": math.sin(math.pi * t) ** 0.5, "start": (1 - t) ** 0.6 * min(1, t * 10 + 0.3),
             "end": t ** 0.6 * min(1, (1 - t) * 10 + 0.3)}.get(prof, 0.6 + 0.4 * math.sin(math.pi * t))
        ww = max(0.4, w * f) / 2
        L.append((x + nx * ww, y + ny * ww)); Rr.append((x - nx * ww, y - ny * ww))
    return poly(L + Rr[::-1])


def ell(cx, cy, rx, ry, n=16, rot=0):
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return [(cx + rx * math.cos(2 * math.pi * k / n) * c - ry * math.sin(2 * math.pi * k / n) * s,
             cy + rx * math.cos(2 * math.pi * k / n) * s + ry * math.sin(2 * math.pi * k / n) * c) for k in range(n)]


def rot(pts, cx, cy, deg):
    c, s = math.cos(math.radians(deg)), math.sin(math.radians(deg))
    return [(cx + (x - cx) * c - (y - cy) * s, cy + (x - cx) * s + (y - cy) * c) for x, y in pts]


def mirror(pts, cx=540):
    return [(2 * cx - x, y) for x, y in pts]


# ------------------------------------------------------------------ le stylo
class Pen:
    """Accumulateur de formes pour un calque : base papier, couleur décalée, trait d'encre."""

    def __init__(self, seed):
        self.R = random.Random(seed)
        self.parts = []

    def hand(self, pts, j=1.6, close=False, n=6):
        """Courbe « à main levée » : subdivise et bouge un peu chaque point. Renvoie un chemin SVG."""
        out = []
        j = j * JIT
        P = list(pts) + ([pts[0]] if close else [])
        for i in range(len(P) - 1):
            (x1, y1), (x2, y2) = P[i], P[i + 1]
            for k in range(3):
                t = k / 3
                out.append((x1 + (x2 - x1) * t + self.R.uniform(-j, j), y1 + (y2 - y1) * t + self.R.uniform(-j, j)))
        out.append(P[-1] if not close else out[0])
        return poly(crom(out, n), close)

    def el(self, d, fill=None, line=True, lw=5, base=True, ink=None, dash=None, offset=True):
        """Un élément : base papier opaque, couleur décalée dessous (fill = couleur ou url(#motif)), trait d'encre."""
        ink = ink or INK
        if base:
            self.parts.append(f'<path d="{d}" fill="{PAPER}"/>')
        if fill:
            tr = f' transform="translate({DX},{DY})"' if offset else ""
            self.parts.append(f'<path d="{d}" fill="{fill}"{tr} filter="url(#spk)"/>')
        if line:
            da = f' stroke-dasharray="{dash}"' if dash else ""
            self.parts.append(f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="{lw}" stroke-linecap="round" stroke-linejoin="round"{da}/>')

    def line(self, pts, lw=4, j=1.2, ink=None, dash=None, close=False):
        """Trait seul, à main levée."""
        self.el(self.hand(pts, j, close), None, True, lw, False, ink, dash)

    def fill(self, d, fill, offset=True):
        """Aplat de couleur seul (sans trait)."""
        self.el(d, fill, False, 0, False, offset=offset)

    def silhouette_fill(self, d, col=None, back=None, back_shift=(-1.2, -0.5)):
        """Aplat noir avec son double de couleur décalé (contre-jour riso). back = couleur du double."""
        if back:
            self.parts.append(f'<path d="{d}" fill="{back}" transform="translate({DX * back_shift[0]},{DY * back_shift[1]})" filter="url(#spk)"/>')
        self.parts.append(f'<path d="{d}" fill="{col or INK}"/>')

    def text(self, x, y, s, size=40, family="Liberation Serif, serif", weight=400, italic=False, fill=None, anchor="start", rotate=0, spacing=0):
        st = ' font-style="italic"' if italic else ""
        tr = f' transform="rotate({rotate} {x} {y})"' if rotate else ""
        ls = f' letter-spacing="{spacing}"' if spacing else ""
        s = s.replace("&", "&amp;").replace("<", "&lt;")
        self.parts.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{family}" font-weight="{weight}" font-size="{size}"{st}{ls} fill="{fill or INK}"{tr}>{s}</text>')

    def raw(self, s):
        self.parts.append(s)

    def svg(self):
        return "".join(self.parts)


def paper_rect(fill=None):
    return f'<rect width="{W}" height="{H}" fill="{fill or PAPER}"/>'


def grain():
    """Grain papier, à poser en dernier sur un décor."""
    return f'<rect width="{W}" height="{H}" fill="url(#papier)"/>'


def toile(op=0.22, seed=5):
    """Grain fin et régulier de papier/encre sur toute l'image (finition « propre ») : remplace les nuages d'encre."""
    return (f'<filter id="toile{seed}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="1.1" numOctaves="2" seed="{seed}"/>'
            f'<feColorMatrix type="matrix" values="0 0 0 0 0.1  0 0 0 0 0.08  0 0 0 0 0.05  0 0 0 -1.4 0.9"/></filter>'
            f'<rect width="{W}" height="{H}" filter="url(#toile{seed})" opacity="{op}" style="mix-blend-mode:multiply"/>')


# ------------------------------------------------------------------ défs SVG : motifs + filtres
def defs(seed):
    return f"""<defs>
<pattern id="dots1" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(15)"><circle cx="4.5" cy="4.5" r="2.8" fill="{C1}"/></pattern>
<pattern id="dots1b" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(15)"><circle cx="4.5" cy="4.5" r="3.4" fill="{C1}"/></pattern>
<pattern id="dots2" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(75)"><circle cx="4.5" cy="4.5" r="2.2" fill="{C2}"/></pattern>
<pattern id="hatch2" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(-35)"><rect width="4.2" height="10" fill="{C2}"/></pattern>
<pattern id="hatch1" width="11" height="11" patternUnits="userSpaceOnUse" patternTransform="rotate(40)"><rect width="4" height="11" fill="{C1}"/></pattern>
<pattern id="papier" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><circle cx="3.5" cy="3.5" r="0.9" fill="#b9a98e" opacity="0.45"/></pattern>
<pattern id="wall" width="64" height="76" patternUnits="userSpaceOnUse">
  <path d="M32,10 Q40,22 32,36 Q24,22 32,10 Z" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>
  <circle cx="32" cy="23" r="2.4" fill="{INK}"/>
  <path d="M8,58 q8,-9 16,0 M40,58 q8,-9 16,0" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/>
  <path d="M32,44 L32,70" stroke="{INK}" stroke-width="1.6" stroke-dasharray="2 5" stroke-linecap="round"/>
</pattern>
<filter id="spk" x="-5%" y="-5%" width="110%" height="110%">
  <feTurbulence type="fractalNoise" baseFrequency="0.75" numOctaves="2" seed="{seed + 3}" result="n"/>
  <feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  -3.2 0 0 0 2.35" result="m"/>
  <feComponentTransfer in="m" result="mb"><feFuncA type="discrete" tableValues="0 1 1 1 1 1"/></feComponentTransfer>
  <feTurbulence type="fractalNoise" baseFrequency="0.012" numOctaves="2" seed="{seed + 7}" result="low"/>
  <feColorMatrix in="low" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  {MOTTLE[0]} 0 0 0 {MOTTLE[1]}" result="lowA"/>
  <feComposite in="SourceGraphic" in2="mb" operator="in" result="a"/>
  <feComposite in="a" in2="lowA" operator="in"/>
</filter>
</defs>"""


def layer_filter(fid, seed, wobble=5.0, sticker=True, shadow=(10, 14, 9, 0.32)):
    """Tremblé (graine différente à chaque image = frémissement) + contour blanc + ombre portée."""
    w = f"""<feTurbulence type="fractalNoise" baseFrequency="0.028" numOctaves="2" seed="{seed}" result="n"/>
  <feDisplacementMap in="SourceGraphic" in2="n" scale="{wobble}" xChannelSelector="R" yChannelSelector="G" result="wob"/>"""
    if not sticker:
        return f'<filter id="{fid}" x="-5%" y="-5%" width="110%" height="110%">{w}</filter>'
    dx, dy, b, op = shadow
    return f"""<filter id="{fid}" x="-15%" y="-15%" width="130%" height="130%">{w}
  <feMorphology in="wob" operator="dilate" radius="{STK_R}" result="fat0"/>
  <feGaussianBlur in="fat0" stdDeviation="3.5" result="fatb"/>
  <feComponentTransfer in="fatb" result="fat"><feFuncA type="linear" slope="6" intercept="-2.2"/></feComponentTransfer>
  <feFlood flood-color="{WHITE}" result="wh"/>
  <feComposite in="wh" in2="fat" operator="in" result="border"/>
  <feGaussianBlur in="fat" stdDeviation="{b}" result="sb"/>
  <feOffset in="sb" dx="{dx}" dy="{dy}" result="so"/>
  <feFlood flood-color="{SHADOW}" flood-opacity="{op}" result="sc"/>
  <feComposite in="sc" in2="so" operator="in" result="shadow"/>
  <feMerge><feMergeNode in="shadow"/><feMergeNode in="border"/><feMergeNode in="wob"/></feMerge>
</filter>"""


_PATH_RE = None


def brushify(svg, seed=1):
    """Trait au pinceau : chaque tracé d'encre (path sans remplissage) devient une forme pleine dont l'épaisseur
    varie doucement le long du trait (plein et délié), avec une attaque et une fin de trait affinées sur les traits
    ouverts. Les pointillés et les cercles ne changent pas."""
    import re
    global _PATH_RE
    if _PATH_RE is None:
        _PATH_RE = re.compile(r'<path ([^>]*?)/>')
    R_ = random.Random(seed)

    def attr(a, k):
        m = re.search(k + r'="([^"]*)"', a)
        return m.group(1) if m else None

    def sub(m):
        a = m.group(1)
        if attr(a, "fill") != "none" or attr(a, "stroke") is None or attr(a, "stroke-dasharray"):
            return m.group(0)
        d, col, lw = attr(a, "d"), attr(a, "stroke"), float(attr(a, "stroke-width") or 3)
        out = []
        for chunk in re.split(r'(?=M)', d.strip()):
            if not chunk.strip():
                continue
            closed = "Z" in chunk
            pts = [tuple(map(float, xy.split(","))) for xy in re.findall(r'-?[\d.]+,-?[\d.]+', chunk)]
            if len(pts) < 2:
                continue
            if closed and pts[0] != pts[-1]:
                pts.append(pts[0])
            cum = [0.0]
            for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
                cum.append(cum[-1] + math.hypot(x2 - x1, y2 - y1))
            Ltot = cum[-1] or 1
            ph1, ph2 = R_.uniform(0, 6.28), R_.uniform(0, 6.28)
            wl1, wl2 = R_.uniform(70, 160) * max(1, lw / 6), R_.uniform(25, 55) * max(1, lw / 6)
            Lft, Rgt = [], []
            n = len(pts)
            for i, (x, y) in enumerate(pts):
                a_ = pts[max(0, i - 1)] if not closed or i > 0 else pts[-2]
                b_ = pts[min(n - 1, i + 1)] if not closed or i < n - 1 else pts[1]
                dx, dy = b_[0] - a_[0], b_[1] - a_[1]
                l = math.hypot(dx, dy) or 1
                nx, ny = -dy / l, dx / l
                s_ = cum[i]
                w = lw * (0.78 + 0.32 * math.sin(s_ / wl1 * 6.28 + ph1) + 0.12 * math.sin(s_ / wl2 * 6.28 + ph2))
                if not closed:
                    t0 = min(1.0, s_ / (2.5 * lw) + 0.2); t1 = min(1.0, (Ltot - s_) / (2.5 * lw) + 0.2)
                    w *= min(t0, t1) if Ltot > 4 * lw else 0.85
                w = max(0.35 * lw, w) / 2
                Lft.append((x + nx * w, y + ny * w)); Rgt.append((x - nx * w, y - ny * w))
            if closed:
                out.append(poly(Lft) + " " + poly(Rgt))
            else:
                out.append(poly(Lft + Rgt[::-1]))
        if not out:
            return m.group(0)
        keep = "".join(f' {k}="{attr(a, k)}"' for k in ("transform", "opacity", "filter") if attr(a, k))
        return f'<path d="{" ".join(out)}" fill="{col}" fill-rule="evenodd"{keep}/>'
    return _PATH_RE.sub(sub, svg)


def with_bleed(svg, margin):
    """Étend la zone de rendu d’un doc sans changer l’échelle de son dessin.

    Composer ensuite à (dx - margin, dy - margin). Le dessin doit lui-même
    se prolonger dans la marge. Vérifier les contacts avec render.check_edges.
    """
    if not isinstance(margin, int) or margin < 0:
        raise ValueError("Marge entière positive ou nulle requise")
    origin = f'viewBox="0 0 {W} {H}" width="{W}" height="{H}"'
    if origin not in svg:
        raise ValueError("Document riso attendu")
    w, h = W + 2*margin, H + 2*margin
    return svg.replace(origin, f'viewBox="{-margin} {-margin} {w} {h}" width="{w}" height="{h}"', 1)


def doc(body, seed, sticker, shadow=(12, 16, 10, 0.34), wob=5.0, tf=""):
    """Enveloppe un calque en document SVG complet.
    Décor : sticker=False, wob=4.5. Sticker : sticker=True, shadow=(dx, dy, flou, opacité), tf = 'rotate(-2 540 700)'."""
    if BRUSH:
        body = brushify(body, seed)
    d = defs(seed).replace("</defs>", layer_filter("F", seed + 50, wob * WOBK, sticker, shadow) + "</defs>")
    g = f'<g filter="url(#F)">{body}</g>'
    if tf:
        g = f'<g transform="{tf}">{g}</g>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{d}{g}</svg>'


SEEDS = [3, 21, 40, 57, 74]   # une graine par image de frémissement (plans en boucle)


def once_seeds(n):
    """Graines pour un plan joué UNE fois (mouvement continu) : prévoir ~8 images par seconde de plan."""
    return [3 + 17 * i for i in range(n)]


# ------------------------------------------------------------------ mode gravure (couverture très noire)
def cut(p, pts, w, col=None, prof="mid"):
    """Une taille claire en fuseau, comme une gouge dans le bois."""
    p.raw(f'<path d="{taper_d(pts, w, prof)}" fill="{col or PAPER}"/>')


def gouge_rows(p, x0, x1, y0, y1, gap, w0, w1, seg=(60, 220), holes=(10, 60), wave=4, col=None):
    """Lignes de gouge horizontales, de plus en plus épaisses de y0 vers y1 (dégradé de gravure)."""
    y = y0
    while y < y1:
        t = (y - y0) / max(1, y1 - y0)
        w = w0 + (w1 - w0) * t
        x = x0 - p.R.uniform(0, 80)
        while x < x1:
            L = p.R.uniform(*seg)
            pts = [(x + L * k / 3, y + p.R.uniform(-wave, wave)) for k in range(4)]
            cut(p, pts, w * p.R.uniform(0.7, 1.15), col)
            x += L + p.R.uniform(*holes)
        y += gap * p.R.uniform(0.85, 1.15)


def grass(p, x0, x1, y0, y1, n, hmin=20, hmax=60, col=None):
    """Herbes taillées en clair dans un aplat noir."""
    for _ in range(n):
        x, y = p.R.uniform(x0, x1), p.R.uniform(y0, y1)
        hh = p.R.uniform(hmin, hmax) * (0.6 + 0.8 * (y - y0) / max(1, y1 - y0))
        lean = p.R.uniform(-0.35, 0.35) * hh
        cut(p, [(x, y), (x + lean * 0.4, y - hh * 0.55), (x + lean, y - hh)], hh * 0.16, col, "start")


def gouge_sky(p, h, sun=None, sun_fill=None):
    """Ciel de gravure : fond noir + lignes de gouge ; sun = (cx, cy, r) en option."""
    p.raw(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    gouge_rows(p, -20, W + 20, 30, h, 34, 4, 15, seg=(90, 320), holes=(12, 70))
    if sun:
        cx, cy, r = sun
        p.raw(f'<path d="{p.hand(ell(cx, cy, r + 40, r + 40, 22), 1.5, True)}" fill="{INK}"/>')
        p.el(p.hand(ell(cx, cy, r, r, 22), 1.5, True), sun_fill or C1, False, 0)
        for k in range(16):
            a = math.radians(k * 22.5 + 6)
            cut(p, [(cx + math.cos(a) * (r + 22), cy + math.sin(a) * (r + 22)), (cx + math.cos(a) * (r + 62), cy + math.sin(a) * (r + 62))], 12, None, "start")


# ------------------------------------------------------------------ personnages et éléments récurrents
def silhouette(p, cx, by, h, pose=0, back=None, ink=None):
    """Personnage en pied, de dos, en aplat (comme la couverture de L'Étranger). by = niveau des pieds, h = taille.
    pose 0/1 alterne la marche ; back = couleur du double décalé (None = pas de double)."""
    ink = ink or INK
    u = h / 8.0
    sw = 0.18 * u * (1 if pose else -1)
    head = ell(cx, by - 7.5 * u, 0.56 * u, 0.66 * u, 14)
    neck = [(cx - 0.26 * u, by - 7.1 * u), (cx + 0.26 * u, by - 7.1 * u), (cx + 0.3 * u, by - 6.6 * u), (cx - 0.3 * u, by - 6.6 * u)]
    torso = [(cx - 0.32 * u, by - 6.9 * u), (cx + 0.32 * u, by - 6.9 * u), (cx + 1.05 * u, by - 6.55 * u), (cx + 0.98 * u, by - 5.2 * u),
             (cx + 0.82 * u, by - 3.9 * u), (cx + 0.86 * u, by - 3.45 * u), (cx - 0.86 * u, by - 3.45 * u), (cx - 0.82 * u, by - 3.9 * u),
             (cx - 0.98 * u, by - 5.2 * u), (cx - 1.05 * u, by - 6.55 * u)]
    lift_l, lift_r = (0.55 * u, 0) if pose else (0, 0.55 * u)
    legs = [[(cx - 0.42 * u, by - 3.6 * u), (cx - 0.5 * u, by - 1.9 * u - lift_l * 0.3), (cx - 0.46 * u, by - 0.15 * u - lift_l)],
            [(cx + 0.42 * u, by - 3.6 * u), (cx + 0.5 * u, by - 1.9 * u - lift_r * 0.3), (cx + 0.46 * u, by - 0.15 * u - lift_r)]]
    arms = [[(cx - 0.95 * u, by - 6.3 * u), (cx - 1.22 * u - sw, by - 4.85 * u), (cx - 1.16 * u - 1.6 * sw, by - 3.5 * u)],
            [(cx + 0.95 * u, by - 6.3 * u), (cx + 1.22 * u + sw, by - 4.85 * u), (cx + 1.16 * u + 1.6 * sw, by - 3.5 * u)]]

    def body(col, tr=""):
        s = f'<g{tr}>'
        s += f'<path d="{sm(head, n=4)}" fill="{col}"/><path d="{poly(neck)}" fill="{col}"/><path d="{p.hand(torso, 0.6, True)}" fill="{col}"/>'
        for lg in legs:
            s += f'<path d="{sm(lg, False, n=4)}" fill="none" stroke="{col}" stroke-width="{0.62 * u:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
            fx, fy = lg[-1]
            s += f'<path d="{sm(ell(fx, fy + 0.05 * u, 0.36 * u, 0.2 * u, 10), n=3)}" fill="{col}"/>'
        for a in arms:
            s += f'<path d="{sm(a, False, n=4)}" fill="none" stroke="{col}" stroke-width="{0.44 * u:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
        return s + '</g>'
    if back:
        p.raw(body(back, f' transform="translate({-DX * 1.2},{-DY * 0.5})" filter="url(#spk)"'))
    p.raw(body(ink))


def leg_seg(p, pts, widths, fill=None, spines=True):
    """Patte d'insecte articulée (Kafka) : segments en fuseau, épines, griffes."""
    fill = fill or C2
    for i in range(len(pts) - 1):
        (x1, y1), (x2, y2) = pts[i], pts[i + 1]
        w = widths[min(i, len(widths) - 1)]
        dx, dy = x2 - x1, y2 - y1
        L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L
        a, m, b = w * 0.36, w * 0.55, w * 0.3
        mx, my = x1 + dx * 0.42, y1 + dy * 0.42
        side = crom([(x1 + nx * a, y1 + ny * a), (mx + nx * m, my + ny * m), (x2 + nx * b, y2 + ny * b)], 6) + \
            crom([(x2 - nx * b, y2 - ny * b), (mx - nx * m * 0.9, my - ny * m * 0.9), (x1 - nx * a, y1 - ny * a)], 6)
        p.el(poly(side), fill, True, max(3, w * 0.12))
        p.line([(x1 + nx * a * 0.4 + dx * 0.15, y1 + ny * a * 0.4 + dy * 0.15), (x2 + nx * b * 0.3 - dx * 0.15, y2 + ny * b * 0.3 - dy * 0.15)], max(2, w * 0.12), 0.6, ink=WHITE)
        if spines and i >= 1:
            for k in range(1, 5):
                t = k / 5
                px, py = x1 + dx * t, y1 + dy * t
                sx, sy = px - nx * w * 0.42, py - ny * w * 0.42
                p.line([(sx, sy), (sx - nx * (8 + w * 0.3) + dx / L * 8, sy - ny * (8 + w * 0.3) + dy / L * 8)], max(2.4, w * 0.1), 0.4)
    for (x, y), w in zip(pts[1:-1], widths[1:]):
        p.raw(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{w * 0.42:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="{max(2.4, w * 0.1):.1f}"/>')
    (xa, ya), (xb, yb) = pts[-2], pts[-1]
    L = math.hypot(xb - xa, yb - ya) or 1
    ux, uy = (xb - xa) / L, (yb - ya) / L
    nx, ny = -uy, ux
    tw = widths[-1] * 0.55
    for s in (1, -1):
        p.line([(xb, yb), (xb + ux * tw * 1.6 + nx * tw * s, yb + uy * tw * 1.6 + ny * tw * s), (xb + ux * tw * 1.2 + nx * tw * 2.2 * s, yb + uy * tw * 1.2 + ny * tw * 2.2 * s)], max(3, tw * 0.5), 0.3)


def motion_lines(p, pairs, lw=6, ink=None):
    """Petits traits d'agitation ou de choc : pairs = [((x1, y1), (x2, y2)), ...]."""
    for a, b in pairs:
        p.line([a, b], lw, 0.5, ink=ink)


# ====================================================================================================================
# CORPS v2 (décembre 2026) : silhouette d'un seul tenant, membres fuselés, moufles, bibliothèque de poses.
# Les anciennes fonctions (silhouette, leg_seg…) restent disponibles et inchangées.
# Dépendance : shapely (pip install shapely --break-system-packages).
#
#   fig = Figure(pose("assis_profil"), cx=540, by=1100, h=620, flip=1, coat=True, hat="feutre")
#   fig.draw(p, mode="trait", fill=C2)            # ou mode="ombre" (aplat noir)
#   p.raw(fig.shadow_svg(sun=(-0.6, 0.2)))        # ombre portée au sol, en option
# Poses : POSES (dict) ; pose(nom, phase) ; lerp_pose(a, b, t) pour un geste joué une fois (ex. poing qui se lève).
# ====================================================================================================================
try:
    from shapely.geometry import Point, Polygon, MultiPolygon, LineString
    from shapely.ops import unary_union
except ImportError:   # le moteur reste utilisable sans shapely pour les anciens plans
    Point = None

# Largeurs des membres, en unités u = hauteur / 8 (rayons : racine, milieu du segment haut, articulation, milieu du
# segment bas, extrémité). Léger renflement au coude / au genou, fin au poignet / à la cheville.
ARM_R = (0.31, 0.25, 0.205, 0.215, 0.135)
LEG_R = (0.42, 0.33, 0.25, 0.255, 0.15)
SLEEVE_R = (0.36, 0.31, 0.29, 0.27, 0.215)     # manche large : avale le coude, mais reste fuselée
TROUSER_R = (0.44, 0.38, 0.33, 0.31, 0.24)     # pantalon large : avale le genou


def _sweep(pts, radii, n=14):
    """Forme fuselée d'un seul tenant le long d'une ligne brisée (articulations) : union de cercles de rayon variable
    et des trapèzes tangents entre eux. pts = [racine, articulation, extrémité], radii = 5 rayons (voir ARM_R)."""
    a, b, c = pts
    path = crom([a, b, c], n)
    m = len(path) - 1
    mid = n  # index de l'articulation
    # profil de rayon : racine -> milieu haut -> articulation -> milieu bas -> extrémité
    keys = [(0, radii[0]), (mid * 0.45, radii[1]), (mid, radii[2]), (mid + (m - mid) * 0.3, radii[3]), (m, radii[4])]

    def r_at(i):
        for (i0, r0), (i1, r1) in zip(keys, keys[1:]):
            if i <= i1:
                t = (i - i0) / max(1e-6, i1 - i0)
                t = t * t * (3 - 2 * t)
                return r0 + (r1 - r0) * t
        return keys[-1][1]
    circles = [Point(x, y).buffer(r_at(i), 24) for i, (x, y) in enumerate(path)]
    hulls = [unary_union([c1, c2]).convex_hull for c1, c2 in zip(circles, circles[1:])]
    return unary_union(hulls)


def _blob(pts_u, cx, by, u, flip):
    return Polygon([(cx + flip * x * u, by - y * u) for x, y in pts_u])


def _mitten(wr, el, u, kind, flip_side, reach=0.0):
    """Main en moufle attachée au poignet : 'poing', 'ouverte' (doigts serrés, pouce visible) ou None."""
    if not kind:
        return None
    dx, dy = wr[0] - el[0], wr[1] - el[1]
    L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    wr = (wr[0] + ux * reach * u, wr[1] + uy * reach * u)   # la main sort de la manche
    nx, ny = -uy * flip_side, ux * flip_side
    if kind == "poing":
        c = (wr[0] + ux * 0.24 * u, wr[1] + uy * 0.24 * u)
        body = Polygon(ell(c[0], c[1], 0.29 * u, 0.25 * u, 20, math.degrees(math.atan2(uy, ux)))).buffer(0.02 * u)
        thumb = Point(c[0] + nx * 0.2 * u + ux * 0.04 * u, c[1] + ny * 0.2 * u + uy * 0.04 * u).buffer(0.1 * u, 16)
        return unary_union([body, thumb, Point(*wr).buffer(0.14 * u, 16)])
    # main ouverte : une moufle allongée, doigts serrés, pouce en lobe
    c = (wr[0] + ux * 0.33 * u, wr[1] + uy * 0.33 * u)
    palm = Polygon(ell(c[0], c[1], 0.36 * u, 0.15 * u, 22, math.degrees(math.atan2(uy, ux))))
    tip = Point(wr[0] + ux * 0.6 * u, wr[1] + uy * 0.6 * u).buffer(0.12 * u, 16)
    thumb = LineString([(wr[0] + ux * 0.1 * u, wr[1] + uy * 0.1 * u),
                        (wr[0] + ux * 0.3 * u + nx * 0.2 * u, wr[1] + uy * 0.3 * u + ny * 0.2 * u)]).buffer(0.065 * u)
    return unary_union([palm, tip, thumb, Point(*wr).buffer(0.135 * u, 16)])


# ------------------------------------------------------------------ bibliothèque de poses
# Coordonnées en u (hauteur / 8), x vers l'avant du personnage (profil tourné vers la droite), y vers le haut,
# pieds au sol en y = 0. Clés : vue ('profil' | 'face' | 'dos'), tete, cou (base du cou), bassin,
# bras_p / bras_l (bras proche / lointain : épaule, coude, poignet), jambe_p / jambe_l (hanche, genou, cheville),
# main_p / main_l ('poing' | 'ouverte' | None), pied ('profil' | 'face').

def _walk(phase, run=False):
    """Marche (ou course) de profil : cycle fixe, phase 0 -> 1. 4 phases conseillées : 0, .25, .5, .75."""
    s = math.sin(2 * math.pi * phase)
    amp_t, amp_a = (34, 50) if run else (22, 24)
    lean = 10 if run else 2
    bob = (0.12 if run else 0.07) * abs(math.cos(2 * math.pi * phase))
    pel_y = (3.85 if run else 4.0) + bob
    def leg(ph):
        st = math.sin(2 * math.pi * ph)
        th = math.radians(amp_t * st + (10 if run else 0))   # cuisse : + vers l'avant
        swing = max(0.0, math.cos(2 * math.pi * ph - 0.4))  # le genou plie quand la jambe revient vers l'avant
        knee = math.radians((105 if run else 38) * swing + (14 if run else 4))
        hx, hy = 0.0, pel_y
        kx, ky = hx + math.sin(th) * 1.95, hy - math.cos(th) * 1.95
        sh = th - knee
        ax, ay = kx + math.sin(sh) * 1.85, ky - math.cos(sh) * 1.85
        return [(hx, hy), (kx, ky), (ax, max(0.2, ay))]
    def arm(ph):
        st = math.sin(2 * math.pi * ph)
        a = math.radians(-amp_a * st)
        el = math.radians((80 if run else 14) + (10 if run else 10) * max(0, -st))
        sx, sy = 0.0, pel_y + 2.45
        ex, ey = sx + math.sin(a) * 1.4, sy - math.cos(a) * 1.4
        f = a + el
        return [(sx, sy), (ex, ey), (ex + math.sin(f) * 1.2, ey - math.cos(f) * 1.2)]
    P = dict(vue="profil", lean=lean, tete=(0.18, pel_y + 3.45), cou=(0.0, pel_y + 2.75), bassin=(0.0, pel_y),
             jambe_p=leg(phase), jambe_l=leg(phase + 0.5), bras_p=arm(phase), bras_l=arm(phase + 0.5),
             main_p="poing" if run else "ouverte", main_l="poing" if run else "ouverte", pied="profil")
    return P


POSES = {
    "debout_profil": dict(vue="profil", tete=(0.24, 7.42), cou=(0.0, 6.75), bassin=(0.0, 4.0),
                          bras_p=[(0.02, 6.4), (0.16, 5.06), (0.42, 3.98)], bras_l=[(-0.06, 6.4), (-0.18, 5.06), (-0.12, 3.9)],
                          jambe_p=[(0.06, 4.05), (0.14, 2.1), (0.02, 0.22)], jambe_l=[(-0.06, 4.05), (-0.04, 2.1), (-0.14, 0.22)],
                          main_p="ouverte", main_l="ouverte", pied="profil"),
    "assis_profil": dict(vue="profil", tete=(0.1, 5.95), cou=(-0.05, 5.25), bassin=(-0.1, 2.5),
                         bras_p=[(-0.02, 4.92), (0.28, 3.6), (1.15, 3.05)], bras_l=[(-0.1, 4.92), (0.12, 3.62), (0.95, 3.1)],
                         jambe_p=[(-0.05, 2.55), (1.78, 2.42), (1.72, 0.22)], jambe_l=[(-0.12, 2.5), (1.62, 2.38), (1.5, 0.22)],
                         main_p="ouverte", main_l="ouverte", pied="profil"),
    "assis_poing_leve": dict(vue="profil", tete=(0.14, 5.97), cou=(-0.03, 5.25), bassin=(-0.1, 2.5),
                             bras_p=[(0.1, 4.9), (1.12, 5.2), (1.3, 6.55)], bras_l=[(-0.1, 4.92), (0.12, 3.62), (0.95, 3.1)],
                             jambe_p=[(-0.05, 2.55), (1.78, 2.42), (1.72, 0.22)], jambe_l=[(-0.12, 2.5), (1.62, 2.38), (1.5, 0.22)],
                             main_p="poing", main_l="ouverte", pied="profil"),
    "assis_accoude": dict(vue="profil", tete=(0.42, 5.85), cou=(0.18, 5.2), bassin=(-0.1, 2.5), lean=8,
                          bras_p=[(0.2, 4.85), (0.95, 3.75), (1.55, 4.3)], bras_l=[(0.1, 4.85), (0.82, 3.78), (1.4, 4.35)],
                          jambe_p=[(-0.05, 2.55), (1.78, 2.42), (1.72, 0.22)], jambe_l=[(-0.12, 2.5), (1.62, 2.38), (1.5, 0.22)],
                          main_p="poing", main_l="poing", pied="profil"),
    "bras_leve": dict(vue="profil", tete=(0.18, 7.45), cou=(0.0, 6.75), bassin=(0.0, 4.0),
                      bras_p=[(0.06, 6.42), (0.78, 7.45), (0.95, 8.62)], bras_l=[(-0.04, 6.42), (-0.1, 5.05), (-0.04, 3.85)],
                      jambe_p=[(0.06, 4.05), (0.14, 2.1), (0.02, 0.22)], jambe_l=[(-0.06, 4.05), (-0.04, 2.1), (-0.14, 0.22)],
                      main_p="ouverte", main_l="ouverte", pied="profil"),
    "bras_croises": dict(vue="face", tete=(0.0, 7.45), cou=(0.0, 6.75), bassin=(0.0, 4.0),
                         bras_p=[(0.7, 6.42), (0.98, 5.2), (-0.5, 5.48)], bras_l=[(-0.7, 6.42), (-0.98, 5.2), (0.5, 5.62)],
                         jambe_p=[(0.4, 4.05), (0.44, 2.1), (0.42, 0.22)], jambe_l=[(-0.4, 4.05), (-0.44, 2.1), (-0.42, 0.22)],
                         main_p=None, main_l=None, pied="face"),
    "de_dos": dict(vue="dos", tete=(0.0, 7.45), cou=(0.0, 6.75), bassin=(0.0, 4.0),
                   bras_p=[(0.7, 6.42), (1.06, 5.05), (1.04, 3.88)], bras_l=[(-0.7, 6.42), (-1.06, 5.05), (-1.04, 3.88)],
                   jambe_p=[(0.4, 4.05), (0.46, 2.1), (0.44, 0.22)], jambe_l=[(-0.4, 4.05), (-0.46, 2.1), (-0.44, 0.22)],
                   main_p="ouverte", main_l="ouverte", pied="face"),
}
POSES["face"] = dict(POSES["de_dos"], vue="face")
POSES["face_poing_leve"] = dict(POSES["face"], bras_p=[(0.7, 6.42), (1.42, 7.1), (1.3, 8.35)], main_p="poing")
POSES["face_bras_ouverts"] = dict(POSES["face"], bras_p=[(0.7, 6.42), (1.55, 5.9), (2.35, 6.4)], bras_l=[(-0.7, 6.42), (-1.55, 5.9), (-2.35, 6.4)])


def pose(name, phase=0.0):
    """Pose de la bibliothèque. 'marche' et 'course' prennent une phase (0, .25, .5, .75)."""
    if name == "marche":
        return _walk(phase)
    if name == "course":
        return _walk(phase, run=True)
    return dict(POSES[name])


def lerp_pose(a, b, t):
    """Pose intermédiaire entre deux poses de même vue (geste joué une fois : t de 0 à 1)."""
    t = t * t * (3 - 2 * t)
    out = dict(b if t > 0.5 else a)
    for k in ("tete", "cou", "bassin"):
        out[k] = tuple(a[k][j] + (b[k][j] - a[k][j]) * t for j in (0, 1))
    for k in ("bras_p", "bras_l", "jambe_p", "jambe_l"):
        out[k] = [tuple(pa[j] + (pb[j] - pa[j]) * t for j in (0, 1)) for pa, pb in zip(a[k], b[k])]
    out["lean"] = a.get("lean", 0) + (b.get("lean", 0) - a.get("lean", 0)) * t
    return out


# Tête de profil (tournée vers la droite), en u autour du centre de la tête : crâne, front, nez discret, lèvres,
# menton, mâchoire, nuque. Dessinée une fois pour toute la série (pas de caricature : petit nez, pas de traits).
HEAD_PROFILE = [(-0.5, 0.05), (-0.46, 0.38), (-0.24, 0.6), (0.08, 0.64), (0.34, 0.5), (0.44, 0.26), (0.46, 0.12),
                (0.45, 0.05), (0.57, -0.12), (0.46, -0.18), (0.47, -0.26), (0.44, -0.32), (0.43, -0.42), (0.3, -0.52),
                (0.06, -0.5), (-0.12, -0.36), (-0.3, -0.3), (-0.46, -0.16)]
HEAD_PROFILE_PLAIN = [(-0.5, 0.05), (-0.46, 0.38), (-0.24, 0.6), (0.08, 0.64), (0.34, 0.5), (0.44, 0.24), (0.47, 0.0),
                      (0.45, -0.26), (0.36, -0.48), (0.06, -0.52), (-0.12, -0.36), (-0.3, -0.3), (-0.46, -0.16)]


class Figure:
    """Personnage d'un seul tenant. h = taille debout (le personnage assis garde l'échelle d'un homme de taille h).
    flip = 1 (regarde à droite) ou -1. coat = manteau (avale épaule, coude, hanche) ; sleeve / trousers = manches et
    pantalon larges ; hat = None | 'feutre' | 'melon' | 'casquette' ; hair = 'court' | 'chignon' | None (tête nue)."""

    def __init__(self, P, cx, by, h, flip=1, coat=False, sleeve=False, trousers=False, hat=None, nose=True,
                 skirt=False, seed=1, sig=None, head=True):
        """sig = signature du personnage (fiche du livre), toutes les clés facultatives :
        carrure (1 = moyen, 0.8 = maigre, 1.25 = trapu), voute (degrés : dos rond, tête en avant),
        cheveux ('court' | 'long' | 'meche'), moustache, barbe (bool), manteau ('long' | 'dechire'), col_releve (bool),
        costume (bool : veste aux hanches, col blanc, cravate couleur encre 1, en mode trait),
        objet ('valise' dans la main proche)."""
        self.sig = sig = dict(sig or {})
        self.with_head = head
        P = self._stoop(dict(P), sig.get("voute", 0))
        self.wf = sig.get("carrure", 1.0)
        if sig.get("manteau"):
            coat = True
        self.P, self.cx, self.by, self.u, self.flip = P, cx, by, h / 8.0, flip
        self.coat, self.sleeve, self.trousers, self.hat, self.nose, self.skirt = coat, sleeve or coat, trousers, hat, nose, skirt
        self.R = random.Random(seed)
        self._build()

    @staticmethod
    def _stoop(P, deg):
        """Dos rond : le haut du corps tourne vers l'avant autour du milieu du dos, la tête descend encore un peu."""
        if not deg:
            return P
        cx, cy = P["cou"]
        piv = (cx, cy - 1.5)
        def r(pt, c, a):
            a = math.radians(-a); dx, dy = pt[0] - c[0], pt[1] - c[1]
            return (c[0] + dx * math.cos(a) - dy * math.sin(a), c[1] + dx * math.sin(a) + dy * math.cos(a))
        P["cou"] = r(P["cou"], piv, deg)
        P["tete"] = r(r(P["tete"], piv, deg), P["cou"], deg * 0.6)
        for k in ("bras_p", "bras_l"):
            sh = P[k][0]
            nsh = r(sh, piv, deg)
            P[k] = [nsh] + [(x + nsh[0] - sh[0], y + nsh[1] - sh[1]) for x, y in P[k][1:]]
        P["_hump"] = deg
        return P

    def T(self, pt):
        x, y = pt
        lean = math.radians(self.P.get("lean", 0))
        bx, byy = self.P["bassin"]
        if lean and y > byy:   # le buste penche vers l'avant autour du bassin
            dx, dy = x - bx, y - byy
            x, y = bx + dx * math.cos(lean) + dy * math.sin(lean), byy - dx * math.sin(lean) + dy * math.cos(lean)
        return (self.cx + self.flip * x * self.u, self.by - y * self.u)

    def _torso(self):
        P, u = self.P, self.u
        top, bot = P["cou"], P["bassin"]
        if P["vue"] == "profil":
            prof = [(0.0, 0.24, -0.26), (0.08, 0.5, -0.58), (0.22, 0.66, -0.62), (0.42, 0.62, -0.5),
                    (0.62, 0.52, -0.44), (0.84, 0.56, -0.62), (1.0, 0.5, -0.56)]
        else:
            prof = [(0.0, 0.27, -0.27), (0.05, 0.66, -0.66), (0.13, 0.98, -0.98), (0.32, 0.9, -0.9),
                    (0.6, 0.72, -0.72), (0.85, 0.8, -0.8), (1.0, 0.76, -0.76)]
        hump = P.get("_hump", 0) / 30.0
        front, back = [], []
        for t, f, b in prof:
            x = top[0] + (bot[0] - top[0]) * t
            y = top[1] + (bot[1] - top[1]) * t
            if P["vue"] == "profil" and 0.05 < t < 0.45:
                b -= hump * 0.25 * math.sin(math.pi * (t - 0.05) / 0.4)   # dos rond
            front.append(self.T((x + f * self.wf, y)))
            back.append(self.T((x + b * self.wf, y)))
        return Polygon(crom(front, 6) + crom(back[::-1], 6)).buffer(0)

    def _head(self):
        P, u = self.P, self.u
        hx, hy = self.T(P["tete"])
        if P["vue"] == "profil":
            prof = HEAD_PROFILE if self.nose else HEAD_PROFILE_PLAIN
            tx, ty = P["tete"]
            head = Polygon(crom([self.T((tx + x, ty + y)) for x, y in prof] + [self.T((tx + prof[0][0], ty + prof[0][1]))], 5)).buffer(0)
        else:
            head = Polygon(ell(hx, hy, 0.5 * u, 0.62 * u, 28))
        neck = LineString([self.T(P["cou"]), self.T((P["tete"][0] - 0.1 * (P["vue"] == "profil"), P["tete"][1] - 0.25))]).buffer(0.24 * u)
        return unary_union([head, neck])

    def _hat(self):
        if not self.hat:
            return None
        P, u = self.P, self.u
        tx, ty = P["tete"]
        if self.hat == "melon":
            crown = Polygon(ell(*self.T((tx - 0.02, ty + 0.42)), 0.5 * u, 0.4 * u, 24))
            brim = Polygon(ell(*self.T((tx - 0.02, ty + 0.3)), 0.74 * u, 0.12 * u, 24))
        elif self.hat == "haut":
            crown = Polygon([self.T((tx - 0.44, ty + 0.32)), self.T((tx - 0.4, ty + 1.32)), self.T((tx + 0.44, ty + 1.36)),
                             self.T((tx + 0.46, ty + 0.32))]).buffer(0.03 * u)
            brim = Polygon(ell(*self.T((tx, ty + 0.32)), 0.74 * u, 0.1 * u, 24))
        elif self.hat == "casquette":
            crown = Polygon(ell(*self.T((tx - 0.05, ty + 0.36)), 0.52 * u, 0.3 * u, 24))
            brim = Polygon(ell(*self.T((tx + 0.42, ty + 0.25)), 0.38 * u, 0.09 * u, 20)) if P["vue"] == "profil" else None
        else:  # feutre
            crown = Polygon([self.T((tx - 0.46, ty + 0.3)), self.T((tx - 0.4, ty + 0.86)), self.T((tx, ty + 0.78)),
                             self.T((tx + 0.4, ty + 0.88)), self.T((tx + 0.46, ty + 0.3))]).buffer(0.06 * u)
            brim = Polygon(ell(*self.T((tx, ty + 0.3)), 0.82 * u, 0.12 * u, 24))
        return unary_union([g for g in (crown, brim) if g is not None])

    def _coat(self):
        """Manteau (ou robe) : une seule forme du col à l'ourlet, qui avale épaule, hanche et haut des cuisses."""
        P, u = self.P, self.u
        top, bot = P["cou"], P["bassin"]
        seated = bot[1] < 3.2
        if seated and self.skirt:   # robe longue : sur les cuisses, puis tombe des genoux jusqu'aux chevilles
            (hx, hy), (kx, ky), (ax, ay) = P["jambe_p"]
            pts = [self.T(q) for q in [(bot[0] - 0.62, bot[1] + 0.6), (bot[0] - 0.7, bot[1] - 0.2), (bot[0] - 0.1, bot[1] - 0.45),
                                       (kx - 0.2, ky - 0.4), (kx + 0.45, ky - 0.3), (kx + 0.6, 0.25), (kx + 0.4, 0.05), (kx - 0.9, 0.05),
                                       (kx - 0.7, ky - 0.2), (kx + 0.2, ky + 0.35), (bot[0] + 0.5, bot[1] + 0.5)]]
            return unary_union([Polygon(crom(pts + [pts[0]], 6)).buffer(0), self._torso().buffer(0.05 * u)])
        if seated:   # le pan du manteau suit les cuisses
            g = [self._limb([P[k][0], ((P[k][0][0] + P[k][1][0]) / 2, (P[k][0][1] + P[k][1][1]) / 2),
                             (P[k][0][0] + (P[k][1][0] - P[k][0][0]) * 0.78, P[k][0][1] + (P[k][1][1] - P[k][0][1]) * 0.78)],
                            (0.5, 0.47, 0.45, 0.44, 0.42)) for k in ("jambe_p", "jambe_l")]
            return unary_union(g + [self._torso().buffer(0.06 * u)])
        hem = (P["jambe_p"][1][1] + P["jambe_l"][1][1]) / 2 - (0.35 if not self.skirt else 1.2)
        if P["vue"] == "profil":
            prof = [(0.06, 0.56, -0.62), (0.22, 0.72, -0.68), (0.5, 0.62, -0.56), (0.8, 0.66, -0.7), (1.0, 0.7, -0.74)]
            hem_w = (0.82, -0.86)
            kx = [P[k][1][0] - bot[0] for k in ("jambe_p", "jambe_l")]
            hem_w = (max(hem_w[0], max(kx) + 0.45), min(hem_w[1], min(kx) - 0.45))   # le pan suit le pas
        else:
            prof = [(0.06, 0.7, -0.7), (0.13, 1.02, -1.02), (0.4, 0.96, -0.96), (0.8, 0.92, -0.92), (1.0, 0.94, -0.94)]
            hem_w = (1.12, -1.12)
        front, back = [], []
        for t, f, b in prof:
            x, y = top[0] + (bot[0] - top[0]) * t, top[1] + (bot[1] - top[1]) * t
            front.append(self.T((x + f, y))); back.append(self.T((x + b, y)))
        bx = bot[0]
        if self.sig.get("manteau") == "long":
            hem -= 0.9
        if self.sig.get("manteau") == "dechire":   # long, bas effrangé en dents irrégulières
            hem -= 1.0
            R_ = random.Random(11)
            n = 7
            rag = []
            for k in range(n + 1):
                t = k / n
                x = bx + hem_w[1] * 1.08 + (hem_w[0] * 1.04 - hem_w[1] * 1.08) * t
                rag.append(self.T((x, hem + (0.0 if k % 2 else -R_.uniform(0.25, 0.45)))))
            pts = crom(front, 6) + [self.T((bx + hem_w[0] * 1.04, hem))] + rag[::-1] + crom(back[::-1], 6)
            return Polygon(pts).buffer(0)
        front.append(self.T((bx + hem_w[0], hem))); back.append(self.T((bx + hem_w[1], hem)))
        return Polygon(crom(front, 6) + crom(back[::-1], 6)).buffer(-0.12 * u).buffer(0.14 * u)

    def _feet(self, ank, near):
        u = self.u
        x, y = ank
        if self.P.get("pied") == "profil":
            return _blob([(x - 0.2, 0.0), (x - 0.22, 0.28), (x + 0.12, 0.34), (x + 0.6, 0.12), (x + 0.6, 0.0)],
                         self.cx, self.by - (y - 0.22) * u, u, self.flip).buffer(0.05 * u)
        fx, fy = self.T((x, max(0.12, y - 0.08)))
        shoe = Polygon(ell(fx, fy, 0.27 * u, 0.17 * u, 20)).buffer(0.02 * u)
        return shoe.intersection(Polygon([(fx - u, fy - u), (fx + u, fy - u), (fx + u, self.by), (fx - u, self.by)]))

    def _limb(self, pts, radii):
        return _sweep([self.T(p) for p in pts], [r * self.u for r in radii])

    def _build(self):
        P, u = self.P, self.u
        arm_r = tuple(r * self.wf for r in (SLEEVE_R if self.sleeve else ARM_R))
        if P["vue"] != "profil":   # de face / de dos : pas de boule à l'épaule
            arm_r = (min(arm_r[0], 0.27),) + tuple(arm_r[1:])
        leg_r = tuple(r * (0.5 + 0.5 * self.wf) for r in (TROUSER_R if self.trousers else LEG_R))
        hand_side = 1 if P["vue"] != "dos" else -1
        self.skin = []
        def arm(k, hk):
            g = self._limb(P[k], arm_r)
            m = _mitten(self.T(P[k][2]), self.T(P[k][1]), u, P.get(hk), self.flip * hand_side, 0.16 if self.sleeve else 0.0)
            if m:
                cuff = Point(*self.T(P[k][2])).buffer(arm_r[4] * u * 1.05)
                self.skin.append((k, m.difference(g.difference(cuff)).difference(cuff) if self.sleeve else m.difference(g.difference(cuff))))
            return unary_union([g, m]) if m else g
        def leg(k):
            return unary_union([self._limb(P[k], leg_r), self._feet(P[k][2], k == "jambe_p")])
        torso = self._torso()
        if self.coat or self.skirt:
            torso = unary_union([torso, self._coat()])
        # ordre de l'arrière vers l'avant (sert aux traits de recouvrement en mode trait)
        if self.with_head:
            head = self._head()
        else:   # tête dessinée à part, AVANT le corps : le vêtement recouvre le bas du cou, une seule encolure
            head = Polygon()
        hat = self._hat() if (self.hat and self.with_head) else None
        if not head.is_empty:
            face = head.difference(LineString([self.T(P["cou"]), self.T((P["cou"][0], P["cou"][1] - 1))]).buffer(0.01))
            self.skin.append(("corps", face.difference(hat.buffer(0.02 * u)) if hat else face))
        self.inkp = [hat] if hat else []
        tx, ty = P["tete"]
        sg = self.sig
        if P["vue"] == "profil":
            if sg.get("cheveux") == "long":      # mèches jusqu'au col, derrière l'oreille
                hair = Polygon(crom([self.T((tx + x, ty + y)) for x, y in [(0.3, 0.56), (-0.1, 0.7), (-0.52, 0.42), (-0.62, 0.0),
                               (-0.6, -0.5), (-0.44, -0.78), (-0.24, -0.6), (-0.14, -0.1), (0.0, 0.3), (0.36, 0.38)]], 5)).buffer(0)
            elif sg.get("cheveux") == "meche":
                hair = Polygon(crom([self.T((tx + x, ty + y)) for x, y in [(0.42, 0.42), (0.0, 0.7), (-0.5, 0.42), (-0.54, -0.05),
                               (-0.36, -0.1), (-0.2, 0.3), (0.3, 0.28), (0.5, 0.18)]], 5)).buffer(0)
            elif sg.get("cheveux") == "court":
                hair = Polygon(crom([self.T((tx + x, ty + y)) for x, y in [(0.38, 0.46), (0.0, 0.68), (-0.5, 0.4), (-0.52, -0.08),
                               (-0.34, -0.06), (-0.18, 0.32), (0.34, 0.36)]], 5)).buffer(0)
            else:
                hair = None
            if hair is not None:
                hair = hair.difference(hat) if hat else hair
                head = unary_union([head, hair]); self.inkp.append(hair)
            if sg.get("moustache"):
                m = Polygon(crom([self.T((tx + x, ty + y)) for x, y in [(0.22, -0.16), (0.52, -0.17), (0.66, -0.3), (0.6, -0.36), (0.42, -0.3), (0.22, -0.3)]], 4)).buffer(0)
                head = unary_union([head, m]); self.inkp.append(m)
            if sg.get("barbe"):
                b = Polygon(crom([self.T((tx + x, ty + y)) for x, y in [(0.42, -0.3), (0.5, -0.5), (0.34, -0.76), (0.0, -0.7), (-0.18, -0.4), (0.1, -0.36)]], 4)).buffer(0)
                head = unary_union([head, b]); self.inkp.append(b)
            if sg.get("col_releve"):
                cx_, cy_ = P["cou"]
                col = Polygon([self.T((cx_ - 0.5, cy_ - 0.2)), self.T((tx - 0.5, ty - 0.5)), self.T((tx - 0.22, ty - 0.62)),
                               self.T((cx_ + 0.1, cy_ + 0.1)), self.T((cx_ + 0.3, cy_ - 0.2))]).buffer(0.04 * u)
                torso = unary_union([torso, col])
        self.details = []
        if sg.get("costume") and P["vue"] == "profil":
            cx_, cy_ = P["cou"]; bx_, by_ = P["bassin"]
            jacket = Polygon(crom([self.T(q) for q in [(cx_ + 0.3, cy_ + 0.05), (cx_ + 0.68 * self.wf, cy_ - 1.0), (bx_ + 0.62 * self.wf, by_ + 0.4),
                                  (bx_ + 0.7 * self.wf, by_ - 0.45), (bx_ - 0.66 * self.wf, by_ - 0.42), (bx_ - 0.62 * self.wf, by_ + 0.6),
                                  (cx_ - 0.6 * self.wf, cy_ - 0.6), (cx_ - 0.3, cy_ + 0.05)]], 5)).buffer(0)
            torso = unary_union([torso, jacket])
            collar = Polygon([self.T((cx_ + 0.12, cy_ + 0.22)), self.T((cx_ + 0.5, cy_ + 0.02)), self.T((cx_ + 0.34, cy_ - 0.34)), self.T((cx_ + 0.02, cy_ - 0.05))]).buffer(0.02 * u)
            tie = Polygon([self.T((cx_ + 0.36, cy_ - 0.05)), self.T((cx_ + 0.56, cy_ - 0.2)), self.T((cx_ + 0.62, cy_ - 1.15)),
                           self.T((cx_ + 0.48, cy_ - 1.3)), self.T((cx_ + 0.38, cy_ - 1.1))]).buffer(0.02 * u)
            hem = LineString([self.T((bx_ + 0.66 * self.wf, by_ - 0.42)), self.T((bx_ - 0.6 * self.wf, by_ - 0.4))])
            self.details = [("fill", collar, PAPER), ("fill", tie, C1), ("line", hem, None)]
        self.props = []
        if sg.get("objet") == "valise":     # valise d'échantillons pendue à la main proche
            wx, wy = self.T(P["bras_p"][2])
            wy += 0.5 * u
            box = Polygon([(wx - 0.9 * u, wy + 0.18 * u), (wx + 0.9 * u, wy + 0.18 * u), (wx + 0.86 * u, wy + 1.2 * u), (wx - 0.86 * u, wy + 1.2 * u)]).buffer(0.06 * u)
            handle = LineString([(wx - 0.22 * u, wy + 0.2 * u), (wx - 0.18 * u, wy - 0.05 * u), (wx + 0.18 * u, wy - 0.05 * u), (wx + 0.22 * u, wy + 0.2 * u)]).buffer(0.05 * u)
            self.props.append(unary_union([box, handle]))
        self.parts = [("bras_l", arm("bras_l", "main_l")), ("jambe_l", leg("jambe_l")),
                      ("corps", unary_union([torso, head] + ([hat] if hat else []))),
                      ("jambe_p", leg("jambe_p")), ("bras_p", arm("bras_p", "main_p"))]
        if self.coat:   # le manteau passe devant les cuisses
            self.parts = [self.parts[0], self.parts[1], self.parts[3], self.parts[2], self.parts[4]]
        g = unary_union([pp for _, pp in self.parts])
        s = 0.07 * u
        self.shape = g.buffer(s, 16).buffer(-s, 16)   # adoucit les creux (aisselle, entrejambe, nuque)

    # -- sortie SVG
    def _ring_d(self, coords, j=1.1):
        pts = list(coords)[:-1]
        step = max(1, int(len(pts) / max(12, int(LineString(pts + [pts[0]]).length / 14))))
        pts = pts[::step]
        out = [(x + self.R.uniform(-j, j), y + self.R.uniform(-j, j)) for x, y in pts]
        return poly(crom(out + [out[0]], 3), True)

    def path(self, j=1.1):
        """Chemin SVG du contour unique (trous compris, à remplir en evenodd)."""
        geoms = self.shape.geoms if isinstance(self.shape, MultiPolygon) else [self.shape]
        d = ""
        for g in geoms:
            d += self._ring_d(g.exterior.coords, j) + " "
            for hole in g.interiors:
                if Polygon(hole).area > (0.45 * self.u) ** 2:
                    d += self._ring_d(hole.coords, j) + " "
        return d

    def overlap_lines(self, min_len=None):
        """Traits intérieurs là où un membre passe devant le corps (bras sur le buste, jambe devant l'autre jambe).
        Pas de trait à la racine du membre (épaule, hanche) : la silhouette reste sans couture."""
        u = self.u
        min_len = min_len or 0.45 * u
        lines = []
        names = [n for n, _ in self.parts]
        geo = dict(self.parts)
        for i, (name, g) in enumerate(self.parts):
            if name == "corps":
                continue
            if name.startswith("jambe"):
                other = "jambe_l" if name == "jambe_p" else "jambe_p"
                if names.index(other) > i:
                    continue
                behind = geo[other].difference(geo["corps"].buffer(0.1 * u))
                root = self.P[name][0]
            else:
                behind = unary_union([pp for _, pp in self.parts[:i]])
                root = self.P[name][0]
            if behind.is_empty:
                continue
            keep = behind.buffer(-0.07 * u).difference(Point(*self.T(root)).buffer(0.75 * u))
            seg = g.boundary.intersection(keep)
            for sg in getattr(seg, "geoms", [seg]):
                if sg.geom_type == "LineString" and sg.length > min_len:
                    lines.append(list(sg.coords))
        return lines

    def skin_path(self):
        names = [n for n, _ in self.parts]
        vis = []
        for name, g in self.skin:
            i = names.index(name)
            front = [pp for _, pp in self.parts[i + 1:]]
            vis.append(g.difference(unary_union(front)) if front else g)
        g = unary_union(vis).intersection(self.shape)
        if self.inkp:
            g = g.difference(unary_union(self.inkp))
        geoms = g.geoms if hasattr(g, "geoms") else [g]
        return " ".join(poly(list(x.exterior.coords)) for x in geoms if x.geom_type == "Polygon" and x.area > 4)

    def lw(self):
        """Épaisseur du contour proportionnée au personnage : LW[0] pour un buste, plus fin pour un petit personnage."""
        return max(3.2, min(LW[0], self.u * 0.032))

    def _pants_geom(self):
        legs = unary_union([g for n, g in self.parts if n.startswith("jambe")])
        torso = dict(self.parts)["corps"]
        bx, byy = self.T(self.P["bassin"])
        return legs.difference(torso.difference(Polygon([(0, byy - 0.1 * self.u), (W, byy - 0.1 * self.u), (W, H * 3), (0, H * 3)]))).intersection(self.shape)

    def _collar(self, lw, tie=None):
        """Col de chemise + ouverture de veste + boutons (vue de face) : détails dans le contour."""
        if self.P["vue"] == "profil":
            return ""
        cx_, cy_ = self.P["cou"]
        T, u = self.T, self.u
        o = ""
        for sx in (-1, 1):
            tri = [T((cx_ + sx * 0.25, cy_ - 0.01)), T((cx_ + sx * 0.44, cy_ - 0.1)), T((cx_ + sx * 0.32, cy_ - 0.56)), T((cx_ + sx * 0.03, cy_ - 0.33))]
            o += f'<path d="{poly(tri)}" fill="{PAPER}" stroke="{INK}" stroke-width="{lw * 0.6:.1f}" stroke-linejoin="round"/>'
        bx, byy = self.P["bassin"]
        if tie:
            tp = [T((cx_ - 0.09, cy_ - 0.3)), T((cx_ + 0.09, cy_ - 0.3)), T((cx_ + 0.16, cy_ - 2.0)), T((cx_, cy_ - 2.25)), T((cx_ - 0.16, cy_ - 2.0))]
            o += f'<path d="{poly(tp)}" fill="{tie}" stroke="{INK}" stroke-width="{lw * 0.6:.1f}" stroke-linejoin="round"/>'
            return o
        o += f'<path d="{poly([T((cx_, cy_ - 0.36)), T((bx + 0.02, byy - 0.3))], False)}" fill="none" stroke="{INK}" stroke-width="{lw * 0.6:.1f}" stroke-linecap="round"/>'
        for k in range(3):
            x, y = T((cx_ + 0.12, cy_ - 1.0 - k * 0.7))
            o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{0.06 * u:.1f}" fill="{PAPER}" stroke="{INK}" stroke-width="{lw * 0.45:.1f}"/>'
        return o

    def draw(self, p, mode="ombre", fill=None, back=None, lw=None, inner=True, skin=None, pants=None, collar=False, tie=None):
        """mode 'ombre' : aplat noir d'un seul tenant (back = double de couleur décalé, facultatif).
        mode 'trait' : remplissage (couleur ou motif) + couleur décalée + contour d'encre unique + traits intérieurs.
        skin = couleur du visage et des mains en mode trait (ex. PAPER) : le vêtement seul porte l'encre."""
        d = self.path()
        lw = lw or self.lw()
        if mode == "ombre":
            if self.props:
                self.shape = unary_union([self.shape] + self.props); d = self.path()
            if back:
                p.raw(f'<path d="{d}" fill="{back}" fill-rule="evenodd" transform="translate({DX},{DY})" filter="url(#spk)"/>')
            p.raw(f'<path d="{d}" fill="{fill or INK}" fill-rule="evenodd"/>')
            if collar:
                p.raw(self._collar(lw).replace(f'stroke="{INK}"', f'stroke="{PAPER}"').replace(f'fill="{PAPER}" stroke="{PAPER}" stroke-width="{lw * 0.45:.1f}"', f'fill="{PAPER}" stroke="{INK}" stroke-width="{lw * 0.45:.1f}"'))
            return
        p.raw(f'<path d="{d}" fill="{PAPER}" fill-rule="evenodd"/>')
        if fill == INK:   # vêtement noir : aplat plein, comme une silhouette
            p.raw(f'<path d="{d}" fill="{INK}" fill-rule="evenodd"/>')
        elif fill:   # avec un visage en papier, pas de décalage (sinon la couleur bave sur la joue)
            tr = "" if skin else f' transform="translate({DX},{DY})"'
            p.raw(f'<path d="{d}" fill="{fill}" fill-rule="evenodd"{tr} filter="url(#spk)"/>')
        if pants:   # pantalon d'une autre encre que la veste
            g = self._pants_geom()
            for x in getattr(g, "geoms", [g]):
                if x.geom_type == "Polygon" and x.area > 20:
                    p.raw(f'<path d="{poly(list(x.exterior.coords))}" fill="{pants}" filter="url(#spk)"/>')
        if skin:   # visage et mains en papier (ou autre teinte), le vêtement garde la couleur
            p.raw(f'<path d="{self.skin_path()}" fill="{skin}"/>')
        if inner:
            for ln in self.overlap_lines():
                p.raw(f'<path d="{p.hand(ln[::max(1, len(ln) // 10)] + [ln[-1]], 0.6)}" fill="none" stroke="{INK}" '
                      f'stroke-width="{lw * 0.6:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')
        if collar:
            p.raw(self._collar(lw, tie))
        for kind, g, col in getattr(self, "details", []):   # col, cravate, bas de veste : dans le contour
            if kind == "fill":
                dd = self._ring_d(g.intersection(self.shape).exterior.coords, 0.5)
                p.raw(f'<path d="{dd}" fill="{col}"/><path d="{dd}" fill="none" stroke="{INK}" stroke-width="{lw * 0.55:.1f}" stroke-linejoin="round"/>')
            else:
                p.raw(f'<path d="{p.hand(list(g.coords), 0.6)}" fill="none" stroke="{INK}" stroke-width="{lw * 0.6:.1f}" stroke-linecap="round"/>')
        if self.inkp:   # cheveux, chapeau, moustache : encre noire, dans le même contour
            g = unary_union(self.inkp).intersection(self.shape)
            for x in getattr(g, "geoms", [g]):
                if x.geom_type == "Polygon" and x.area > 4:   # tracé exact (pas de lissage : il rognerait les bords)
                    p.raw(f'<path d="{poly(list(x.buffer(1.5).exterior.coords))}" fill="{INK}"/>')
        p.raw(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{lw:.1f}" stroke-linejoin="round"/>')
        for pr in self.props:   # objet tenu : sa propre couleur, le même trait
            pd = self._ring_d(pr.exterior.coords, 0.8)
            p.raw(f'<path d="{pd}" fill="{PAPER}"/><path d="{pd}" fill="{C1}" transform="translate({DX},{DY})" filter="url(#spk)"/>'
                  f'<path d="{pd}" fill="none" stroke="{INK}" stroke-width="{lw:.1f}" stroke-linejoin="round"/>')

    def ground_shadow(self, dx=-0.9, squash=0.22, col=None, op=0.5):
        """Ombre portée couchée au sol (aplat de couleur en surimpression), à mettre dans le décor."""
        pts = []
        for x, y in self.shape.exterior.coords:
            hgt = self.by - y
            pts.append((x + dx * hgt, self.by + hgt * squash))
        return f'<path d="{poly(pts)}" fill="{col or C2}" opacity="{op}" style="mix-blend-mode:multiply" filter="url(#spk)"/>'


def old_figure(p, P, cx, by, h, flip=1, mode="ombre", fill=None):
    """L'ANCIENNE construction (pièces séparées, traits d'épaisseur constante), gardée pour les comparaisons."""
    u = h / 8.0
    f = Figure(P, cx, by, h, flip)
    T = f.T
    out = []
    def stroke(pts, w):
        return f'<path d="{sm([T(q) for q in pts], False, n=4)}" fill="none" stroke="{{c}}" stroke-width="{w * u:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
    hx, hy = T(P["tete"])
    pieces = [stroke(P["bras_l"], 0.44), stroke(P["jambe_l"], 0.6),
              f'<path d="{p.hand(list(f._torso().exterior.coords)[::3], 0.6, True)}" fill="{{c}}"/>',
              f'<path d="{poly([T((P["cou"][0] - 0.2, P["cou"][1] - 0.1)), T((P["cou"][0] + 0.2, P["cou"][1] - 0.1)), T((P["cou"][0] + 0.16, P["cou"][1] + 0.45)), T((P["cou"][0] - 0.16, P["cou"][1] + 0.45))])}" fill="{{c}}"/>',
              f'<path d="{sm(ell(hx, hy, 0.56 * u, 0.66 * u, 14), n=4)}" fill="{{c}}"/>',
              stroke(P["jambe_p"], 0.6), stroke(P["bras_p"], 0.44)]
    for k in ("jambe_l", "jambe_p"):
        fx, fy = T(P[k][2])
        pieces.insert(0, f'<path d="{sm(ell(fx + flip * 0.15 * u, fy + 0.05 * u, 0.36 * u, 0.2 * u, 10), n=3)}" fill="{{c}}"/>')
    for k, hk in (("bras_l", "main_l"), ("bras_p", "main_p")):
        if P.get(hk):
            wx, wy = T(P[k][2])
            pieces.append(f'<circle cx="{wx:.1f}" cy="{wy:.1f}" r="{0.27 * u:.1f}" fill="{{c}}"/>')
    if mode == "ombre":
        p.raw("".join(s.replace("{c}", fill or INK) for s in pieces))
    else:   # pièce par pièce, chacune avec son contour : les coutures de l'ancien moteur
        for s in pieces:
            if 'stroke="{c}"' in s:
                w = float(s.split('stroke-width="')[1].split('"')[0])
                p.raw(s.replace("{c}", INK).replace(f'stroke-width="{w:.1f}"', f'stroke-width="{w + 8:.1f}"'))
                p.raw(s.replace("{c}", fill or PAPER))
            else:
                p.raw(s.replace("{c}", fill or PAPER).replace("/>", f' stroke="{INK}" stroke-width="5"/>'))


# ====================================================================================================================
# NUIT RISO v2 (décembre 2026) : la nuit et les zones sombres en papier clair, par grandes masses d'encre
# superposées (surimpression : encre 2 sur encre 1, puis noir tramé), avec grain. La lumière, c'est le papier qui
# reste nu (réserve aux bords grenus). Jamais de réseau de fins traits blancs sur un aplat noir (gouge_* : abandonné).
#
#   m = Reserve("lum", seed)                      # les zones de lumière (papier nu)
#   m.disc(cx, cy, r, soft=30); m.shape(d, soft=8)
#   p.raw(m.defs()); p.raw(m.open())              # tout ce qui est entre open() et close() est « percé » par la lumière
#   ink(p, d, C2); ink(p, d2, C1); dot_ramp(p, ..., INK) ...
#   p.raw(m.close())
# ====================================================================================================================
def ink(p, d, col, op=0.92, shift=True, rule="nonzero"):
    """Une masse d'encre en surimpression (multiply) : deux masses qui se croisent donnent une 3e couleur, plus
    sombre. Manques d'encre (#spk) et léger décalage de calage."""
    tr = f' transform="translate({DX * 0.5:.1f},{DY * 0.4:.1f})"' if shift else ""
    p.raw(f'<path d="{d}" fill="{col}" fill-rule="{rule}" opacity="{op}" style="mix-blend-mode:multiply"{tr} filter="url(#spk)"/>')


def dot_ramp(p, x0, y0, x1, y1, col, r0, r1, step=11, ang=15, op=0.95, jitter=0.0):
    """Trame de points dont la taille passe de r0 (en haut, y0) à r1 (en bas, y1) : dégradé riso.
    Inverser r0/r1 pour une trame qui s'éclaircit vers le bas."""
    c, sn = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    out = []
    R_ = random.Random(int(x0 + y0 * 7 + r1 * 13))
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    span = math.hypot(x1 - x0, y1 - y0)
    n = int(span / step) + 2
    for i in range(-n, n):
        for j in range(-n, n):
            x = cx + (i * c - j * sn) * step
            y = cy + (i * sn + j * c) * step
            if x0 - step <= x <= x1 + step and y0 - step <= y <= y1 + step:
                t = min(1, max(0, (y - y0) / max(1, y1 - y0)))
                r = r0 + (r1 - r0) * t + (R_.uniform(-jitter, jitter) if jitter else 0)
                if r > 0.35:
                    out.append(f'M{x - r:.1f},{y:.1f}a{r:.1f},{r:.1f} 0 1,0 {2 * r:.1f},0a{r:.1f},{r:.1f} 0 1,0 {-2 * r:.1f},0')
    p.raw(f'<path d="{"".join(out)}" fill="{col}" opacity="{op}" style="mix-blend-mode:multiply"/>')


class Reserve:
    """Zones de lumière = papier nu, découpées dans toutes les encres posées entre open() et close().
    soft = largeur du bord grenu (en px) : grand pour un halo, petit pour une fenêtre."""

    def __init__(self, name, seed=1):
        self.name, self.seed, self.items = name, seed, []

    def disc(self, cx, cy, r, soft=24):
        self.items.append((sm(ell(cx, cy, r, r, 24), n=4), soft))

    def shape(self, d, soft=6):
        self.items.append((d, soft))

    def defs(self):
        out = []
        for k, soft in enumerate(sorted({s for _, s in self.items})):
            out.append(f"""<filter id="{self.name}_f{k}" x="-60%" y="-60%" width="220%" height="220%">
  <feGaussianBlur in="SourceAlpha" stdDeviation="{max(0.5, soft / 2.2):.1f}" result="b"/>
  <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="1" seed="{self.seed + k}" result="n"/>
  <feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  1.2 0 0 0 0" result="na"/>
  <feComposite in="b" in2="na" operator="arithmetic" k1="0" k2="1.7" k3="0.9" k4="-1.05" result="c"/>
  <feComponentTransfer in="c"><feFuncA type="discrete" tableValues="0 1"/></feComponentTransfer>
</filter>""")
        idx = {s: k for k, s in enumerate(sorted({s for _, s in self.items}))}
        body = "".join(f'<path d="{d}" fill="#000" filter="url(#{self.name}_f{idx[s]})"/>' for d, s in self.items)
        out.append(f'<mask id="{self.name}" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">'
                   f'<rect width="{W}" height="{H}" fill="#fff"/>{body}</mask>')
        return "<defs>" + "".join(out) + "</defs>"

    def open(self, blend=True):
        """blend : le groupe entier se pose en surimpression sur les encres d'en dessous (indispensable dès qu'il y a
        deux réserves : un groupe masqué est isolé, sans quoi ses encres ne se mélangeraient pas au reste)."""
        st = ' style="mix-blend-mode:multiply"' if blend else ""
        return f'<g mask="url(#{self.name})"{st}>'

    def close(self):
        return "</g>"


# ====================================================================================================================
# STYLE STICKER v2 : tête de face (dans l'esprit des portraits de Camus p9 et p11) et pantin de papier.
# ====================================================================================================================
FACE = [(-150, -60), (-142, -150), (-92, -202), (0, -216), (92, -202), (142, -150), (150, -60), (142, 40), (112, 112),
        (62, 160), (0, 176), (-62, 160), (-112, 112), (-142, 40)]


def tete_face(p, cx, cy, s=1.0, hair="court", mood="calme", moustache=False, shade=None, ink_hair=None, lw=None, neck_to=None,
              hat=None, antennes=False, split=False):
    """Enveloppe : dessine la tête puis ramène les épaisseurs de trait à la hiérarchie LW (contour = LW[0] px réels,
    comme le corps), quelle que soit l'échelle s."""
    import re
    q = Pen(p.R.randint(0, 10 ** 6))
    _tete_face(q, cx, cy, s, hair, mood, moustache, shade, ink_hair, None if neck_to is None else (neck_to - cy) / s, hat, antennes, split)
    k = (lw or LW[0]) / (5.0 * s)
    p.raw(re.sub(r'stroke-width="([\d.]+)"', lambda m: f'stroke-width="{max(1.2 / s, float(m.group(1)) * k):.2f}"', q.svg()))


def _tete_face(p, cx, cy, s=1.0, hair="court", mood="calme", moustache=False, shade=None, ink_hair=None, neck_end=None,
               hat=None, antennes=False, split=False):
    """Tête de face, grande et simple : visage papier avec ombre de couleur décalée, yeux en amande, pommettes en
    trame, nez d'un trait. Repère : centre du visage (cx, cy), largeur du visage = 300 * s px.
    hair : 'court' | 'long' | 'chignon' ; mood : 'calme' | 'colere' | 'surpris' | 'rire'."""
    shade = shade or C2
    hk = ink_hair or INK
    p.raw(f'<g transform="translate({cx:.1f} {cy:.1f}) scale({s:.3f})">')
    if hair == "long":   # masse de cheveux derrière le visage
        back = [(0, -238), (120, -222), (186, -150), (200, -40), (196, 120), (214, 250), (150, 260), (110, 190), (-110, 190),
                (-150, 260), (-214, 250), (-196, 120), (-200, -40), (-186, -150), (-120, -222)]
        p.raw(f'<path d="{p.hand(back, 0.8, True)}" fill="{shade}" transform="translate({DX},{DY})" filter="url(#spk)"/>')
        p.raw(f'<path d="{p.hand(back, 0.8, True)}" fill="{hk}"/>')
    # cou
    ne = 262 if neck_end is None else max(150, neck_end)
    neck = [(-56, 120), (56, 120), (62, ne), (-62, ne)]
    p.el(p.hand(neck, 0.6, True), None, True, 5)
    p.raw(f'<path d="{sm([(-50, 150), (50, 150), (56, 196), (0, 182), (-56, 196)], n=3)}" fill="url(#dots2)"/>')   # ombre du menton
    if hair != "long":   # oreilles
        for sx in (-1, 1):
            ear = ell(sx * 152, -6, 26, 44, 12)
            p.el(p.hand(ear, 0.5, True), None, True, 4.5)
            p.line([(sx * 150, -26), (sx * 160, -4), (sx * 150, 16)], 3, 0.3)
    fd = p.hand(FACE, 0.6, True)
    p.raw(f'<path d="{fd}" fill="{shade}" transform="translate({DX},{DY})" filter="url(#spk)"/>')
    p.el(fd, None, True, 5)
    for sx in (-1, 1):   # pommettes en trame
        p.raw(f'<path d="{sm(ell(sx * 84, 62, 28, 18, 12), n=3)}" fill="url(#dots1)" opacity="0.85"/>')
    # sourcils
    if mood == "colere":
        p.line([(-96, -78), (-60, -70), (-22, -52)], 7, 0.3); p.line([(22, -52), (60, -70), (96, -78)], 7, 0.3)
    elif mood == "surpris":
        p.line([(-96, -84), (-62, -100), (-26, -90)], 5, 0.3); p.line([(26, -90), (62, -100), (96, -84)], 5, 0.3)
    else:
        p.line([(-96, -72), (-62, -82), (-26, -78)], 5.5, 0.3); p.line([(26, -78), (62, -82), (96, -72)], 5.5, 0.3)
    # yeux en amande, iris coupé par la paupière
    for ex in (-58, 58):
        ey = -22
        if mood == "rire":
            p.line([(ex - 30, ey + 6), (ex, ey - 14), (ex + 30, ey + 6)], 6.5, 0.3)
            continue
        op = 1.25 if mood == "surpris" else 1.0
        p.raw(f'<path d="{sm([(ex - 30, ey), (ex - 10, ey - 14 * op), (ex + 12, ey - 14 * op), (ex + 30, ey - 2), (ex + 10, ey + 12 * op), (ex - 12, ey + 12 * op)], n=3)}" fill="{WHITE}"/>')
        p.raw(f'<circle cx="{ex + 1}" cy="{ey - 1}" r="12" fill="{INK}"/><circle cx="{ex + 6}" cy="{ey - 6}" r="3.5" fill="{WHITE}"/>')
        if mood != "surpris":
            p.raw(f'<path d="M{ex - 34},{ey - 16} L{ex + 34},{ey - 16} L{ex + 34},{ey - 11} Q{ex},{ey - 20} {ex - 34},{ey - 9} Z" fill="{PAPER}"/>')
        p.line([(ex - 32, ey + 1), (ex - 12, ey - 14 * op), (ex + 12, ey - 15 * op), (ex + 32, ey - 3)], 7, 0.3)
        p.line([(ex - 22, ey + 13 * op), (ex, ey + 16 * op), (ex + 20, ey + 12 * op)], 2.4, 0.3)
    # nez
    p.line([(8, -6), (22, 50), (8, 64)], 4.5, 0.4)
    p.line([(-14, 62), (-4, 68)], 4, 0.3)
    # bouche
    if mood in ("colere", "surpris"):
        mo = [(-34, 108), (0, 98), (34, 108), (28, 138), (0, 150), (-28, 138)] if mood == "colere" else ell(0, 120, 20, 26, 12)
        p.raw(f'<path d="{sm(mo, n=4)}" fill="{INK}"/>')
        if mood == "colere":
            p.raw(f'<path d="{sm([(-26, 108), (0, 102), (26, 108), (22, 116), (-22, 116)], n=3)}" fill="{WHITE}"/>')
    elif mood == "rire":
        mo = [(-48, 100), (0, 94), (48, 100), (36, 138), (0, 156), (-36, 138)]
        p.raw(f'<path d="{sm(mo, n=4)}" fill="{INK}"/><path d="{sm([(-38, 104), (0, 99), (38, 104), (32, 116), (-32, 116)], n=3)}" fill="{WHITE}"/>')
    else:
        p.raw(f'<path d="{sm([(-30, 112), (-12, 104), (0, 107), (12, 104), (30, 112), (12, 122), (-12, 122)], n=4)}" fill="{INK}"/>')
    if moustache:
        p.raw(f'<path d="{p.hand([(-74, 100), (-40, 82), (-8, 80), (0, 86), (8, 80), (40, 82), (74, 100), (40, 92), (0, 94), (-40, 92)], 0.3, True)}" fill="{hk}"/>')   # moustache fine
    # cheveux du dessus
    if hair == "court":
        top = [(-160, -36), (-164, -146), (-112, -220), (0, -246), (112, -222), (164, -146), (160, -36), (140, -92), (118, -142),
               (40, -150), (-20, -128), (-92, -150), (-136, -96)]
    elif hair == "chignon":
        top = [(-152, -60), (-150, -160), (-90, -226), (0, -240), (90, -226), (150, -160), (152, -60), (128, -130), (40, -170),
               (0, -150), (-40, -170), (-128, -130)]
        p.raw(f'<path d="{p.hand(ell(0, -262, 70, 52, 14), 0.6, True)}" fill="{hk}"/>')
    else:
        top = [(-162, -40), (-160, -150), (-108, -226), (0, -246), (108, -226), (160, -150), (162, -40), (134, -110), (82, -150),
               (20, -146), (-16, -112), (-70, -150), (-128, -112)]
    if split:   # visage coupé en deux : la moitié droite taillée dans le noir, l'œil y reste en papier
        cid = f"fs{p.R.randint(0, 10 ** 6)}"
        p.raw(f'<clipPath id="{cid}"><path d="{poly(FACE)}"/></clipPath>')
        p.raw(f'<g clip-path="url(#{cid})"><path d="{p.hand([(6, -260), (200, -260), (200, 220), (-4, 220), (10, 120), (2, 60), (14, -10)], 0.6, True)}" fill="{INK}"/></g>')
        p.raw(f'<path d="{sm([(28, -22), (48, -34), (72, -34), (88, -24), (70, -12), (46, -12)], n=3)}" fill="{PAPER}"/><circle cx="59" cy="-23" r="9" fill="{INK}"/>')
        p.line([(26, -78), (62, -86), (96, -74)], 5.5, 0.3, ink=PAPER)
    p.raw(f'<path d="{p.hand(top, 0.5, True)}" fill="{shade}" transform="translate({DX * 0.6:.1f},{DY * 0.6:.1f})" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(top, 0.5, True)}" fill="{hk}"/>')
    if antennes:
        for sx in (-1, 1):
            p.raw(f'<path d="{taper_d([(sx * 40, -236), (sx * 70, -330), (sx * 150, -400), (sx * 210, -410)], 10, "x")}" fill="{INK}"/>')
            p.el(p.hand(ell(sx * 214, -410, 16, 16, 10), 0.4, True), C1, True, 4)
    if hat == "haut":
        crown = [(-128, -200), (-122, -470), (128, -476), (130, -200)]
        p.raw(f'<path d="{p.hand(crown, 0.5, True)}" fill="{shade}" transform="translate({DX},{DY})" filter="url(#spk)"/>')
        p.raw(f'<path d="{p.hand(crown, 0.5, True)}" fill="{hk}"/>')
        p.raw(f'<path d="{p.hand(ell(0, -204, 220, 34, 20), 0.5, True)}" fill="{hk}"/>')
        p.raw(f'<path d="{p.hand([(-126, -250), (128, -254), (128, -226), (-126, -222)], 0.4, True)}" fill="{C1}"/>')
    p.raw('</g>')


def piece_filter(fid, seed, border=5, shadow=(5, 7, 3, 0.28)):
    """Contour blanc + petite ombre pour UNE pièce découpée (pantin) : chaque pièce est son propre sticker."""
    dx, dy, b, op = shadow
    return f"""<filter id="{fid}" x="-30%" y="-30%" width="160%" height="160%">
  <feTurbulence type="fractalNoise" baseFrequency="0.028" numOctaves="2" seed="{seed}" result="n"/>
  <feDisplacementMap in="SourceGraphic" in2="n" scale="3" xChannelSelector="R" yChannelSelector="G" result="wob"/>
  <feMorphology in="wob" operator="dilate" radius="{border}" result="fat0"/>
  <feGaussianBlur in="fat0" stdDeviation="1.6" result="fatb"/>
  <feComponentTransfer in="fatb" result="fat"><feFuncA type="linear" slope="6" intercept="-2.2"/></feComponentTransfer>
  <feFlood flood-color="{WHITE}" result="wh"/><feComposite in="wh" in2="fat" operator="in" result="border"/>
  <feGaussianBlur in="fat" stdDeviation="{b}" result="sb"/><feOffset in="sb" dx="{dx}" dy="{dy}" result="so"/>
  <feFlood flood-color="{SHADOW}" flood-opacity="{op}" result="sc"/><feComposite in="sc" in2="so" operator="in" result="shadow"/>
  <feMerge><feMergeNode in="shadow"/><feMergeNode in="border"/><feMergeNode in="wob"/></feMerge>
</filter>"""


def pantin(p, P, cx, by, h, flip=1, fill=None, face=None, seed=1, rivet=None, sleeve=True):
    """Pantin de papier : chaque segment (bras, avant-bras + main, cuisse, jambe + pied, buste, tête) est une pièce
    découpée avec son propre contour blanc, tenue à la suivante par une attache (rond d'encre 1). Les articulations se
    voient, mais elles sont VOULUES : le mouvement se fait en tournant les pièces. face(p, x, y, s) dessine la tête."""
    fill = fill or C2
    rivet = rivet or C1
    f = Figure(P, cx, by, h, flip, sleeve=sleeve, head=False)
    u = f.u
    arm_r = SLEEVE_R if sleeve else ARM_R
    defs = []
    def piece(geom, k, col=fill, skin=None):
        fid = f"pz{seed}_{k}"
        defs.append(piece_filter(fid, seed + k * 7))
        d = f._ring_d(geom.exterior.coords, 0.9)
        s = f'<g filter="url(#{fid})"><path d="{d}" fill="{PAPER}"/><path d="{d}" fill="{col}" filter="url(#spk)"/>'
        if skin is not None and not skin.is_empty:
            for x in getattr(skin, "geoms", [skin]):
                if x.geom_type == "Polygon":
                    s += f'<path d="{poly(list(x.exterior.coords))}" fill="{PAPER}"/>'
        return s + f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{LW[0]:.1f}" stroke-linejoin="round"/></g>'
    out = []
    def limb(k, radii, hand=None, foot=False):
        a, b, c = [f.T(q) for q in P[k]]
        mid1 = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2); mid2 = ((b[0] + c[0]) / 2, (b[1] + c[1]) / 2)
        upper = _sweep([a, mid1, b], [radii[0] * u, radii[1] * u, radii[2] * u * 1.05, radii[2] * u * 1.05, radii[2] * u * 1.05])
        lower = _sweep([b, mid2, c], [radii[2] * u, radii[3] * u, radii[3] * u, radii[4] * u, radii[4] * u])
        sk = None
        if hand:
            m = _mitten(c, b, u, hand, flip, 0.16 if sleeve else 0.0)
            sk = m.difference(lower.buffer(-1))
            lower = unary_union([lower, m])
        if foot:
            lower = unary_union([lower, f._feet(P[k][2], True)])
        return upper, lower, b, sk
    order = ["bras_l", "jambe_l", "corps", "jambe_p", "bras_p"]
    k = 0
    for name in order:
        if name == "corps":
            torso = f._torso().buffer(0.04 * u)
            out.append(piece(torso, k)); k += 1
            hx, hy = f.T(P["tete"])
            if face:
                hp = Pen(seed + 99); face(hp, hx, hy - 0.25 * u, u * 1.9 / 300)
                defs.append(piece_filter(f"pz{seed}_h", seed + 3))
                out.append(f'<g filter="url(#pz{seed}_h)">{hp.svg()}</g>')
            continue
        is_arm = name.startswith("bras")
        up, low, joint, sk = limb(name, arm_r if is_arm else LEG_R, P.get("main_p" if name == "bras_p" else "main_l") if is_arm else None, not is_arm)
        out.append(piece(up, k)); k += 1
        out.append(piece(low, k, skin=sk)); k += 1
        jx, jy = joint
        out.append(f'<circle cx="{jx:.1f}" cy="{jy:.1f}" r="{0.075 * u:.1f}" fill="{rivet}" stroke="{INK}" stroke-width="3"/>')
        rx, ry = f.T(P[name][0])
        out.append(f'<circle cx="{rx:.1f}" cy="{ry:.1f}" r="{0.075 * u:.1f}" fill="{rivet}" stroke="{INK}" stroke-width="3"/>')
    p.raw("<defs>" + "".join(defs) + "</defs>" + "".join(out))


# ====================================================================================================================
# VISAGES v2 : constructeur paramétrable. Le moteur fournit les pièces, CHAQUE LIVRE compose les têtes de ses
# personnages (époque, pays, auteur, couverture) : on ne réutilise jamais une tête d'un livre à l'autre.
#   visage(p, cx, cy, s, forme="long", yeux="point", regard=(6, 0), nez="long", bouche="fine", sourcils="fronces",
#          cheveux="raie", couleur_cheveux=INK, moustache="guidon", barbe=None, age=("rides",), joues=None,
#          accessoire="monocle", chapeau="haut", ombre=C2, coupe=False)
# Repère : centre du visage (cx, cy) ; largeur du visage ~ 300 * s px. Les épaisseurs de trait suivent LW.
# ====================================================================================================================
FORMES = {
    "ovale": FACE,
    "long": [(-128, -70), (-124, -170), (-80, -226), (0, -240), (80, -226), (124, -170), (128, -70), (122, 40), (100, 130),
             (56, 196), (0, 214), (-56, 196), (-100, 130), (-122, 40)],
    "rond": [(-164, -50), (-152, -150), (-98, -202), (0, -214), (98, -202), (152, -150), (164, -50), (158, 50), (128, 118),
             (72, 158), (0, 170), (-72, 158), (-128, 118), (-158, 50)],
    "carre": [(-150, -60), (-146, -160), (-96, -206), (0, -216), (96, -206), (146, -160), (150, -60), (152, 60), (140, 130),
              (92, 166), (0, 176), (-92, 166), (-140, 130), (-152, 60)],
    "creuse": [(-136, -70), (-132, -172), (-86, -224), (0, -238), (86, -224), (132, -172), (136, -70), (130, 0), (108, 56),
               (104, 120), (66, 190), (0, 212), (-66, 190), (-104, 120), (-108, 56), (-130, 0)],
    "anguleux": [(-138, -64), (-128, -184), (-58, -236), (58, -236), (128, -184), (138, -64), (142, 14), (110, 124),
                 (40, 204), (0, 210), (-40, 204), (-110, 124), (-142, 14)],
}


def _visage(p, cx, cy, s, forme="ovale", yeux="amande", regard=(0, 0), nez="trait", bouche="fine", sourcils="droits",
            cheveux="court", couleur_cheveux=None, moustache=None, barbe=None, age=(), joues="trame", accessoire=None,
            chapeau=None, ombre=None, coupe=False, cou=262, oreilles=None, humeur=None, cils=False, meches=True, hausse_sourcils=0, ouverture=0):
    sh = ombre or C2
    hk = couleur_cheveux or INK
    F = FORMES[forme] if isinstance(forme, str) else forme
    angular = False   # même « anguleux » reste dessiné en courbes : c'est la forme qui est anguleuse, pas le trait
    F = [(x + p.R.uniform(-5, 5) + (3 if x > 0 else 0), y + p.R.uniform(-4, 4)) for x, y in F]   # légère asymétrie
    xs = [x for x, _ in F]; ys = [y for _, y in F]
    fw, top, chin = max(xs), min(ys), max(ys)
    ey = -22 if chin < 190 else -34
    def shape(pts, j=0.6):
        return poly(crom(list(pts) + [pts[0]], 10)) if not angular else p.hand(pts, j, True)
    def ink_shape(pts, col=None, j=0.5, off=True):
        d = p.hand(pts, j, True)
        if off:
            p.raw(f'<path d="{d}" fill="{sh}" transform="translate({DX * 0.6:.1f},{DY * 0.6:.1f})" filter="url(#spk)"/>')
        cc = col or hk
        st = f' stroke="{INK}" stroke-width="4" stroke-linejoin="round"' if cc == PAPER else ""
        p.raw(f'<path d="{d}" fill="{cc}"{st}/>')
    p.raw(f'<g transform="translate({cx:.1f} {cy:.1f}) scale({s:.3f})">')
    # cheveux longs : masse derrière
    if cheveux in ("long", "long_lisse"):
        L = chin + 120
        back = [(0, top - 22), (fw * 0.8, top + 10), (fw + 26, top + 90), (fw + 34, 0), (fw + 22, L * 0.55), (fw + 34, L * 0.85), (fw * 0.9, L),
                (fw * 0.6, L - 30), (fw * 0.5, chin), (-fw * 0.5, chin), (-fw * 0.6, L - 30), (-fw * 0.9, L), (-fw - 34, L * 0.85),
                (-fw - 22, L * 0.55), (-fw - 34, 0), (-fw - 26, top + 90), (-fw * 0.8, top + 10)]
        ink_shape(back, j=0.8)
    # cou
    nw = 0.44 * fw
    neck = [(-nw, chin - 56), (nw, chin - 56), (nw * 1.1, cou), (-nw * 1.1, cou)]
    p.el(p.hand(neck, 0.6, True), None, True, 5)
    p.raw(f'<path d="{sm([(-nw, chin - 30), (nw, chin - 30), (nw * 1.06, chin + 24), (0, chin + 8), (-nw * 1.06, chin + 24)], n=3)}" fill="url(#dots2)"/>')
    show_ears = oreilles if oreilles is not None else cheveux not in ("long", "long_lisse", "bandeaux")
    if show_ears:
        for sx in (-1, 1):
            ex0 = sx * (fw + 2)
            p.el(p.hand(ell(ex0, -6, 24, 42, 12), 0.5, True), None, True, 4.5)
            p.line([(ex0 + sx * 10, -30), (ex0 + sx * 2, -34), (ex0 - sx * 6, -18), (ex0 + sx * 2, 0), (ex0 - sx * 2, 18)], 3, 0.3)   # pavillon
    fd = shape(F)
    p.raw(f'<path d="{fd}" fill="{sh}" transform="translate({DX},{DY})" filter="url(#spk)"/>')
    p.el(fd, None, True, 5)
    cid = f"vz{p.R.randint(0, 10 ** 7)}"
    p.raw(f'<clipPath id="{cid}"><path d="{poly(F)}"/></clipPath><g clip-path="url(#{cid})">')
    if "creux" in age:   # joues creuses : trame sous la pommette
        for sx in (-1, 1):
            p.raw(f'<path d="{sm([(sx * fw * 0.95, 20), (sx * fw * 0.5, 50), (sx * fw * 0.45, 120), (sx * fw * 0.95, 110)], n=3)}" fill="url(#dots2)"/>')
    if joues == "trame":
        for sx in (-1, 1):
            p.raw(f'<path d="{sm(ell(sx * fw * 0.56, 62, 28, 18, 12), n=3)}" fill="url(#dots1)" opacity="0.85"/>')
    p.raw('</g>')
    # rides
    if "rides" in age:
        for k in range(3):
            y = top + 70 + k * 18
            p.line([(-fw * 0.45, y + 4), (0, y), (fw * 0.45, y + 4)], 2.4, 0.6)
        for sx in (-1, 1):
            p.line([(sx * 30, 50), (sx * 52, 92), (sx * 50, 120)], 2.6, 0.4)
    # sourcils
    by_ = ey - 54
    B = {"droits": [(-96, by_ + 4), (-60, by_ - 4), (-24, by_)], "arques": [(-96, by_ + 6), (-62, by_ - 12), (-26, by_ - 6)],
         "epais": [(-98, by_ + 2), (-60, by_ - 8), (-22, by_ - 2)], "fronces": [(-96, by_ - 8), (-60, by_), (-22, by_ + 16)],
         "leves": [(-96, by_ - 2), (-62, by_ - 22), (-26, by_ - 14)], "tristes": [(-96, by_ + 14), (-60, by_ + 2), (-24, by_ - 10)]}[sourcils]
    bw = 10 if sourcils == "epais" else 6
    for sx in (-1, 1):
        pts = [(sx * -x if sx < 0 else -x, y) for x, y in B]
        pts = [(x * (1 if sx < 0 else 1), y) for x, y in B] if sx < 0 else [(-x, y) for x, y in B]
        if hausse_sourcils:
            pts = [(x, y-hausse_sourcils) for x,y in pts]
        p.line(pts, bw, 0.3)
    # yeux
    gx, gy = regard
    for ex in (-58, 58):
        if coupe and ex > 0:
            continue
        if yeux == "amande" or yeux == "mi_clos":
            op = 1.0
            p.raw(f'<path d="{sm([(ex - 30, ey), (ex - 10, ey - 14), (ex + 12, ey - 14), (ex + 30, ey - 2), (ex + 10, ey + 12), (ex - 12, ey + 12)], n=3)}" fill="{WHITE}"/>')
            p.raw(f'<circle cx="{ex + 1 + gx}" cy="{ey - 1 + gy}" r="11" fill="{INK}"/><circle cx="{ex + 5 + gx}" cy="{ey - 5 + gy}" r="3.2" fill="{WHITE}"/>')
            lid = ey - (2 if yeux == "mi_clos" else 11)
            p.raw(f'<path d="M{ex - 34},{ey - 18} L{ex + 34},{ey - 18} L{ex + 34},{lid} Q{ex},{lid - 8} {ex - 34},{lid + 2} Z" fill="{PAPER}"/>')
            p.line([(ex - 32, ey + 1), (ex - 12, lid), (ex + 12, lid - 1), (ex + 32, ey - 3)], 7, 0.3)
            p.line([(ex - 22, ey + 13), (ex, ey + 16), (ex + 20, ey + 12)], 2.4, 0.3)
        elif yeux == "fermes":   # paupières baissées, cils
            p.line([(ex - 28, ey - 2), (ex, ey + 8), (ex + 28, ey - 2)], 6, 0.3)
            for k in (-14, 0, 14):
                p.line([(ex + k, ey + 6), (ex + k * 1.2, ey + 16)], 2.4, 0.2)
        elif yeux == "point":   # paupière lourde et droite, petit œil noir dessous (regard inquiet)
            p.line([(ex - 30, ey - 6), (ex + 30, ey - 10)], 7, 0.3)
            p.raw(f'<circle cx="{ex + gx}" cy="{ey + 6 + gy}" r="8.5" fill="{INK}"/>')
            p.raw(f'<path d="{sm([(ex - 24, ey + 22), (ex, ey + 30), (ex + 24, ey + 20), (ex, ey + 25)], n=3)}" fill="url(#dots2)"/>')
            p.line([(ex - 20, ey + 24), (ex + 18, ey + 22)], 2.2, 0.3)
        elif yeux == "rond":    # œil rond de théâtre comique
            p.raw(f'<circle cx="{ex}" cy="{ey}" r="25" fill="{WHITE}" stroke="{INK}" stroke-width="4.5"/>')
            p.raw(f'<circle cx="{ex + gx}" cy="{ey + gy}" r="10" fill="{INK}"/>')
        elif yeux == "creux":   # orbite dans l'ombre, petit œil clair au fond
            # ombre de l'orbite : un croissant sous le sourcil et une poche sous l'œil, en trame noire légère
            p.raw(f'<path d="{sm([(ex - 40, ey - 6), (ex - 10, ey - 26), (ex + 26, ey - 24), (ex + 40, ey - 8), (ex + 10, ey - 14), (ex - 20, ey - 12)], n=3)}" fill="{INK}" opacity="0.8"/>')
            p.raw(f'<path d="{sm([(ex - 26, ey + 14), (ex, ey + 24), (ex + 26, ey + 14), (ex, ey + 18)], n=3)}" fill="{INK}" opacity="0.55"/>')
            p.raw(f'<path d="{sm([(ex - 22, ey), (ex - 6, ey - 9), (ex + 10, ey - 9), (ex + 22, ey), (ex + 6, ey + 8), (ex - 8, ey + 8)], n=3)}" fill="{WHITE}" stroke="{INK}" stroke-width="3"/>')
            p.raw(f'<circle cx="{ex + gx * 0.7}" cy="{ey - 1 + gy * 0.7}" r="7" fill="{INK}"/>')
            p.line([(ex - 30, ey - 10), (ex, ey - 16), (ex + 30, ey - 10)], 6, 0.3)
    if yeux in ("amande", "mi_clos"):   # pli de la paupière, et cils pour les visages féminins
        for ex in (-58, 58):
            if coupe and ex > 0:
                continue
            p.line([(ex - 26, ey - 22), (ex, ey - 28), (ex + 26, ey - 22)], 2.2, 0.4)
            if cils:
                for k in range(3):
                    x0 = ex + (k - 1) * 14 + (8 if ex > 0 else -8)
                    p.line([(x0, ey - 12), (x0 + (6 if ex > 0 else -6), ey - 22)], 2.6, 0.2)
    # nez
    if nez == "trait":
        p.line([(8, ey + 16), (22, 50), (8, 64)], 4.5, 0.4); p.line([(-14, 62), (-4, 68)], 4, 0.3)
    elif nez == "long":
        p.line([(4, ey - 30), (10, 30), (30, 74), (8, 82)], 4.5, 0.4); p.line([(-16, 78), (-4, 84)], 4, 0.3)
    elif nez == "rond":
        p.el(p.hand(ell(4, 62, 26, 20, 12), 0.4, True), None, True, 4)
        p.line([(-6, ey + 14), (-12, 44)], 3.5, 0.3)
    elif nez == "busque":
        p.line([(10, ey + 14), (20, 30), (14, 42), (30, 74), (6, 82)], 4.5, 0.4)
    # narines et sillon de la lèvre (petits traits, le visage gagne du modelé)
    p.line([(-24, 76), (-16, 82), (-6, 80)], 2.6, 0.3); p.line([(30, 74), (24, 82), (14, 80)], 2.6, 0.3)
    # bouche
    my = 112 if chin < 190 else 132
    p.line([(-4, my - 22), (-6, my - 10)], 2, 0.3); p.line([(8, my - 22), (8, my - 10)], 2, 0.3)
    p.line([(-14, my + 24), (0, my + 28), (14, my + 24)], 2.4, 0.3)   # ombre sous la lèvre
    if bouche == "fine":
        p.line([(-28, my), (0, my + 2), (28, my - 2)], 5, 0.3)
    elif bouche == "moue":
        p.line([(-30, my + 8), (-12, my), (12, my), (30, my + 8)], 5, 0.3)
    elif bouche == "sourire":
        p.line([(-32, my - 6), (0, my + 8), (32, my - 6)], 5, 0.3)
    elif bouche == "pleine":
        if ouverture:
            p.raw(f'<path d="{sm([(-30, my), (-12, my - 8), (0, my - 5), (12, my - 8), (30, my), (12, my + 10 + ouverture), (-12, my + 10 + ouverture)], n=4)}" fill="{INK}"/>')
        else:
            p.raw(f'<path d="{sm([(-30, my), (-12, my - 8), (0, my - 5), (12, my - 8), (30, my), (12, my + 10), (-12, my + 10)], n=4)}" fill="{INK}"/>')
        if ouverture > 3:
            p.raw(f'<path d="M-21 {my+1} Q0 {my+4} 21 {my+1} Q0 {my+ouverture*.88} -21 {my+1}Z" fill="{WHITE}"/>')
    elif bouche == "ouverte":
        p.raw(f'<path d="{sm([(-34, my - 4), (0, my - 14), (34, my - 4), (28, my + 28), (0, my + 40), (-28, my + 28)], n=4)}" fill="{INK}"/>')
        p.raw(f'<path d="{sm([(-26, my - 4), (0, my - 10), (26, my - 4), (22, my + 4), (-22, my + 4)], n=3)}" fill="{WHITE}"/>')
    # pilosité
    if barbe == "pleine":
        ink_shape([(-fw, 10), (-fw * 0.8, 120), (-50, chin + 30), (0, chin + 44), (50, chin + 30), (fw * 0.8, 120), (fw, 10),
                   (fw * 0.7, 80), (30, my + 30), (0, my + 24), (-30, my + 30), (-fw * 0.7, 80)])
    elif barbe == "bouc":
        ink_shape([(-24, my + 20), (24, my + 20), (14, chin + 14), (0, chin + 26), (-14, chin + 14)])
    elif barbe == "favoris":
        for sx in (-1, 1):
            ink_shape([(sx * fw, -40), (sx * (fw + 4), 60), (sx * fw * 0.8, 110), (sx * fw * 0.75, 40), (sx * fw * 0.86, -40)], off=False)
    if moustache == "fine":
        ink_shape([(-74, my - 12), (-40, my - 30), (-8, my - 32), (0, my - 26), (8, my - 32), (40, my - 30), (74, my - 12), (40, my - 20), (0, my - 18), (-40, my - 20)], off=False)
    elif moustache == "morse":
        ink_shape([(-80, my + 10), (-60, my - 30), (-20, my - 40), (0, my - 34), (20, my - 40), (60, my - 30), (80, my + 10), (50, my - 2), (0, my - 6), (-50, my - 2)])
    elif moustache == "guidon":
        ink_shape([(-96, my - 50), (-84, my - 26), (-40, my - 28), (0, my - 34), (40, my - 28), (84, my - 26), (96, my - 50), (100, my - 30),
                   (60, my - 12), (0, my - 18), (-60, my - 12), (-100, my - 30)], off=False)
    if coupe:   # visage coupé en deux : moitié droite taillée dans le noir, l'œil y reste en papier
        p.raw(f'<g clip-path="url(#{cid})"><path d="{p.hand([(6, -260), (220, -260), (220, 240), (-4, 240), (10, 120), (2, 60), (14, -10)], 0.6, True)}" fill="{INK}"/></g>')
        p.raw(f'<path d="{sm([(30, ey), (48, ey - 12), (72, ey - 12), (86, ey - 2), (70, ey + 10), (46, ey + 10)], n=3)}" fill="{PAPER}"/><circle cx="{59 + gx}" cy="{ey - 1 + gy}" r="8" fill="{INK}"/>')
    # cheveux du dessus
    H_ = {"court": [(-fw - 10, -36), (-fw - 14, -146), (-fw * 0.72, top - 4), (0, top - 30), (fw * 0.72, top - 6), (fw + 14, -146), (fw + 10, -36),
                    (fw * 0.9, -92), (fw * 0.78, -142), (40, -150), (-20, -128), (-fw * 0.6, -150), (-fw * 0.9, -96)],
          "raie": [(-fw - 12, -30), (-fw - 16, -150), (-fw * 0.6, top - 20), (-20, top - 30), (fw * 0.8, top - 10), (fw + 16, -140), (fw + 12, -40),
                   (fw * 0.92, -110), (fw * 0.5, -150), (-10, -168), (-fw * 0.3, top + 14), (-fw * 0.5, -150), (-fw * 0.86, -100)],
          "plaque": [(-fw - 8, -50), (-fw - 6, -160), (-fw * 0.6, top - 16), (0, top - 22), (fw * 0.6, top - 16), (fw + 6, -160), (fw + 8, -50),
                     (fw * 0.86, -150), (0, top + 10), (-fw * 0.86, -150)],
          "chauve": None, "long": None, "long_lisse": None, "chignon": "chignon", "aucun": None, "bandeaux": None}.get(cheveux)
    if cheveux == "chauve":   # couronne de cheveux au-dessus des oreilles
        for sx in (-1, 1):
            ink_shape([(sx * (fw - 20), -110), (sx * (fw + 16), -90), (sx * (fw + 20), -20), (sx * (fw + 2), -20), (sx * (fw - 10), -70)], off=False)
    elif cheveux in ("long", "long_lisse"):   # raie au milieu, bandeaux sur le front
        ink_shape([(0, top - 26), (fw * 0.9, top + 20), (fw + 20, -60), (fw + 4, -40), (fw * 0.7, -130), (10, top + 24),
                   (-10, top + 24), (-fw * 0.7, -130), (-fw - 4, -40), (-fw - 20, -60), (-fw * 0.9, top + 20)])
    elif cheveux == "bandeaux":   # raie au milieu, bandeaux souples qui couvrent le haut des oreilles, chignon bas
        for sx in (-1, 1):
            ink_shape([(0, top - 22), (sx * fw * 0.55, top - 8), (sx * (fw + 16), -150), (sx * (fw + 24), -40), (sx * (fw + 14), 30),
                       (sx * (fw - 6), 10), (sx * (fw - 14), -60), (sx * fw * 0.7, -150), (sx * 8, top + 30)])
    elif H_ == "chignon":
        ink_shape([(-fw, -60), (-fw, -160), (-fw * 0.6, top - 10), (0, top - 24), (fw * 0.6, top - 10), (fw, -160), (fw, -60),
                   (fw * 0.84, -130), (40, -170), (0, -150), (-40, -170), (-fw * 0.84, -130)])
        p.raw(f'<path d="{p.hand(ell(0, top - 40, 70, 52, 14), 0.6, True)}" fill="{hk}"/>')
    elif H_:
        ink_shape(H_)
    if meches and cheveux not in ("chauve", "aucun"):
        for pts in ([(-fw * 0.7, top + 30), (-fw * 0.3, top + 6), (fw * 0.1, top + 4)], [(fw * 0.2, top + 10), (fw * 0.6, top + 30), (fw * 0.85, top + 80)]):
            p.raw(f'<path d="{taper_d(pts, 7, "mid")}" fill="{WHITE}" opacity="0.9"/>')
    # accessoires
    if accessoire == "monocle":
        p.raw(f'<circle cx="58" cy="{ey}" r="38" fill="{WHITE}" fill-opacity="0.35" stroke="{INK}" stroke-width="5"/>')
        p.line([(92, ey + 18), (120, ey + 120), (110, chin + 120)], 2.4, 0.8)
    elif accessoire == "lorgnon":
        for ex in (-58, 58):
            p.raw(f'<circle cx="{ex}" cy="{ey}" r="34" fill="{WHITE}" fill-opacity="0.3" stroke="{INK}" stroke-width="4.5"/>')
        p.line([(-24, ey - 4), (0, ey - 14), (24, ey - 4)], 4, 0.3)
        p.line([(-90, ey + 6), (-130, ey + 120), (-120, chin + 140)], 2.2, 0.8)
    # chapeaux
    if chapeau == "haut":
        crown = [(-fw * 0.88, top + 16), (-fw * 0.84, top - 254), (fw * 0.88, top - 260), (fw * 0.9, top + 16)]
        ink_shape(crown, j=0.5)
        p.raw(f'<path d="{p.hand(ell(0, top + 12, fw * 1.5, 34, 20), 0.5, True)}" fill="{hk}"/>')
        p.raw(f'<path d="{p.hand([(-fw * 0.86, top - 34), (fw * 0.88, top - 38), (fw * 0.88, top - 10), (-fw * 0.86, top - 6)], 0.4, True)}" fill="{C1}"/>')
    elif chapeau == "canotier":
        p.el(p.hand([(-fw * 0.9, top + 10), (-fw * 0.86, top - 70), (fw * 0.86, top - 70), (fw * 0.9, top + 10)], 0.5, True), "url(#hatch1)", True, 5, offset=False)
        p.el(p.hand([(-fw * 0.88, top - 30), (fw * 0.88, top - 30), (fw * 0.88, top - 4), (-fw * 0.88, top - 4)], 0.4, True), INK, False)
        p.el(p.hand(ell(0, top + 12, fw * 1.6, 30, 20), 0.5, True), PAPER, True, 5, offset=False)
    elif chapeau == "melon":
        ink_shape([(-fw * 0.92, top + 30), (-fw * 0.9, top - 60), (-fw * 0.5, top - 130), (0, top - 144), (fw * 0.5, top - 130), (fw * 0.9, top - 60), (fw * 0.92, top + 30)])
        p.raw(f'<path d="{p.hand(ell(0, top + 26, fw * 1.32, 26, 20), 0.5, True)}" fill="{hk}"/>')
    p.raw('</g>')


def visage(p, cx, cy, s=1.0, lw=None, neck_to=None, incline=0, **spec):
    """Tête de face d'un personnage, composée par la fiche du livre (voir _visage pour les pièces).
    Les épaisseurs de trait sont ramenées à la hiérarchie LW, quelle que soit l'échelle s."""
    import re
    q = Pen(p.R.randint(0, 10 ** 6))
    if neck_to is not None:
        spec["cou"] = max(150, (neck_to - cy) / s)
    _visage(q, cx, cy, s, **spec)
    k = (lw or LW[0]) / (5.0 * s)
    out = re.sub(r'stroke-width="([\d.]+)"', lambda m: f'stroke-width="{max(1.2 / s, float(m.group(1)) * k):.2f}"', q.svg())
    if incline:   # tête penchée (degrés), autour de la base du cou
        out = f'<g transform="rotate({incline} {cx:.1f} {cy + 200 * s:.1f})">{out}</g>'
    p.raw(out)


# ------------------------------------------------------------------ tête de profil (pour les corps de profil : marche, course, assis)
PROFIL_NEZ = {
    "trait": [(150, 4), (172, 58), (150, 70)],
    "busque": [(146, -2), (164, 18), (172, 48), (184, 66), (150, 74)],
    "rond": [(144, 8), (162, 38), (178, 60), (166, 80), (146, 78)],
    "long": [(146, 0), (190, 84), (152, 86)],
}


def _visage_profil(p, s, nez="trait", yeux="amande", sourcils="droits", bouche="fine", cheveux="court", couleur_cheveux=None,
                   moustache=None, barbe=None, age=(), joues="trame", accessoire=None, chapeau=None, ombre=None, cou=300,
                   cils=False, coupe=False, **_):
    """Tête de profil tournée vers la droite, centre du crâne en (0, 0), ~330 px de large à s = 1."""
    sh = ombre or C2
    hk = couleur_cheveux or INK
    def ink_shape(pts, col=None, off=True):
        d = p.hand(pts, 0.5, True)
        if off:
            p.raw(f'<path d="{d}" fill="{sh}" transform="translate({DX * 0.6:.1f},{DY * 0.6:.1f})" filter="url(#spk)"/>')
        cc = col or hk
        st = f' stroke="{INK}" stroke-width="4" stroke-linejoin="round"' if cc == PAPER else ""
        p.raw(f'<path d="{d}" fill="{cc}"{st}/>')
    head = ([(-150, 10), (-142, -110), (-84, -186), (20, -202), (100, -164), (130, -92), (138, -42), (128, -18)] + PROFIL_NEZ[nez]
            + [(142, 94), (148, 106), (138, 120), (142, 140), (128, 168), (92, 182), (24, 172), (-28, 124), (-80, 112), (-124, 92), (-148, 52)])
    neck = [(-70, 110), (40, 150), (52, cou), (-84, cou)]
    if cheveux == "long_lisse" or cheveux == "long":   # la masse tombe dans le dos, derrière l'oreille
        ink_shape([(-40, -200), (60, -206), (110, -160), (40, -150), (-50, -96), (-70, 40), (-50, 200), (-110, 250), (-190, 210), (-176, 40), (-166, -110)])
    p.el(p.hand(neck, 0.5, True), None, True, 5)
    p.line([(-20, 170), (0, 240)], 2.2, 0.3)
    hd = poly(crom(head + [head[0]], 8))
    p.raw(f'<path d="{hd}" fill="{sh}" transform="translate({-DX},{DY})" filter="url(#spk)"/>')
    p.el(hd, None, True, 5)
    if joues == "trame":
        p.raw(f'<path d="{sm(ell(70, 60, 30, 18, 12), n=3)}" fill="url(#dots1)" opacity="0.85"/>')
    if "creux" in age:
        p.raw(f'<path d="{sm([(30, 40), (110, 50), (100, 110), (40, 100)], n=3)}" fill="url(#dots2)"/>')
    if "rides" in age:
        for k in range(3):
            p.line([(80, -150 + k * 18), (118, -138 + k * 18)], 2.2, 0.5)
        p.line([(120, 80), (110, 110)], 2.4, 0.3)
    if coupe:   # la coupure passe par la tempe : l'arrière du visage est dans le noir
        cid = f"vp{p.R.randint(0, 10 ** 7)}"
        p.raw(f'<clipPath id="{cid}"><path d="{hd}"/></clipPath><g clip-path="url(#{cid})">'
              f'<path d="{p.hand([(70, -260), (40, -60), (60, 40), (30, 260), (-260, 260), (-260, -260)], 0.6, True)}" fill="{INK}"/></g>')
    else:   # oreille
        p.el(p.hand(ell(-20, 0, 26, 40, 12), 0.5, True), None, True, 4.5)
        p.line([(-10, -26), (-24, -20), (-28, 0), (-16, 20)], 3, 0.3)
    # sourcil et œil de profil
    B = {"droits": [(70, -64), (126, -60)], "fronces": [(70, -72), (100, -60), (128, -50)], "leves": [(70, -62), (100, -80), (126, -72)],
         "tristes": [(70, -52), (100, -62), (126, -76)], "epais": [(68, -66), (128, -62)], "arques": [(70, -60), (100, -74), (128, -64)]}[sourcils]
    p.line(B, 9 if sourcils == "epais" else 6, 0.3)
    if yeux == "rond":
        p.raw(f'<circle cx="104" cy="-26" r="20" fill="{WHITE}" stroke="{INK}" stroke-width="4.5"/><circle cx="114" cy="-26" r="8" fill="{INK}"/>')
    elif yeux == "point":
        p.line([(86, -38), (122, -36)], 7, 0.3); p.raw(f'<circle cx="112" cy="-26" r="7.5" fill="{INK}"/>')
    elif yeux == "creux":
        p.raw(f'<path d="{sm([(80, -44), (120, -48), (130, -30), (100, -36)], n=3)}" fill="{INK}" opacity="0.75"/>')
        p.raw(f'<path d="{sm([(96, -30), (124, -34), (122, -18)], n=2)}" fill="{WHITE}" stroke="{INK}" stroke-width="3"/><circle cx="116" cy="-27" r="5.5" fill="{INK}"/>')
    else:
        p.raw(f'<path d="{sm([(92, -28), (112, -42), (128, -30), (114, -16)], n=3)}" fill="{WHITE}"/><circle cx="118" cy="-29" r="8" fill="{INK}"/>')
        p.line([(90, -28), (112, -44), (130, -30)], 6, 0.3); p.line([(98, -16), (118, -16)], 2.2, 0.3)
        if cils:
            p.line([(126, -34), (138, -42)], 2.6, 0.2); p.line([(120, -40), (128, -50)], 2.6, 0.2)
    # bouche
    if bouche == "ouverte":
        p.raw(f'<path d="{sm([(118, 102), (146, 98), (140, 126), (120, 120)], n=3)}" fill="{INK}"/>')
    else:
        p.line([(112, 108), (144, 106)], 4.5, 0.3)
    p.line([(132, 78), (140, 86)], 2.6, 0.3)   # narine
    # pilosité
    if moustache in ("fine", "guidon"):
        ink_shape([(118, 92), (150, 88), (164, 96) if moustache == "fine" else (176, 72), (150, 100), (120, 102)], off=False)
    elif moustache == "morse":
        ink_shape([(100, 84), (152, 82), (160, 112), (130, 116), (104, 104)])
    if barbe == "bouc":
        ink_shape([(118, 136), (146, 136), (140, 196), (124, 200)], off=False)
    elif barbe == "pleine":
        ink_shape([(-30, 40), (40, 70), (140, 128), (146, 170), (100, 214), (20, 200), (-40, 120)])
    elif barbe == "favoris":
        ink_shape([(6, -50), (36, -46), (48, 60), (24, 98), (4, 40)], off=False)
    # cheveux
    hair = {"court": [(-150, 0), (-150, -120), (-90, -196), (20, -214), (100, -176), (122, -120), (60, -140), (0, -126), (-60, -90), (-80, -20), (-110, 20)],
            "raie": [(-150, 10), (-152, -120), (-90, -200), (30, -216), (110, -170), (128, -110), (80, -160), (20, -150), (-50, -110), (-76, -30), (-112, 30)],
            "plaque": [(-150, 0), (-148, -130), (-84, -196), (30, -208), (112, -160), (60, -168), (-30, -150), (-80, -60), (-112, 10)],
            "chignon": [(-150, 0), (-148, -130), (-84, -196), (30, -208), (112, -160), (60, -160), (-40, -130), (-80, -40), (-112, 10)],
            "long_lisse": [(-150, 0), (-148, -130), (-84, -196), (30, -208), (112, -160), (60, -160), (-40, -130), (-80, -40), (-112, 10)],
            "long": [(-150, 0), (-148, -130), (-84, -196), (30, -208), (112, -160), (60, -160), (-40, -130), (-80, -40), (-112, 10)],
            "chauve": [(-150, 10), (-146, -60), (-110, -70), (-80, 0), (-112, 40)]}.get(cheveux)
    if hair:
        ink_shape(hair)
        if hk == INK and cheveux != "chauve":
            p.raw(f'<path d="{taper_d([(-120, -110), (-40, -170), (60, -180)], 7)}" fill="{WHITE}" opacity="0.9"/>')
    if cheveux == "chignon":
        ink_shape(ell(-150, -60, 56, 50, 14))
    if accessoire == "monocle":
        p.raw(f'<circle cx="118" cy="-28" r="30" fill="{WHITE}" fill-opacity="0.35" stroke="{INK}" stroke-width="5"/>')
        p.line([(110, 0), (90, 120), (60, 240)], 2.4, 0.8)
    elif accessoire == "lorgnon":
        p.raw(f'<circle cx="122" cy="-28" r="24" fill="{WHITE}" fill-opacity="0.3" stroke="{INK}" stroke-width="4.5"/>')
        p.line([(104, -16), (60, 80), (40, 220)], 2.2, 0.8)
    if chapeau == "haut":
        ink_shape([(-122, -150), (-118, -420), (112, -430), (116, -150)])
        p.raw(f'<path d="{p.hand(ell(0, -150, 200, 26, 20), 0.5, True)}" fill="{hk}"/>')
        p.raw(f'<path d="{p.hand([(-120, -200), (114, -206), (114, -176), (-120, -172)], 0.4, True)}" fill="{C1}"/>')
    elif chapeau == "melon":
        ink_shape([(-130, -140), (-120, -240), (-40, -300), (60, -296), (120, -230), (126, -140)])
        p.raw(f'<path d="{p.hand(ell(0, -140, 190, 24, 20), 0.5, True)}" fill="{hk}"/>')
    elif chapeau == "canotier":
        p.el(p.hand([(-120, -150), (-116, -230), (116, -230), (120, -150)], 0.5, True), "url(#hatch1)", True, 5, offset=False)
        p.el(p.hand([(-118, -190), (118, -190), (118, -166), (-118, -166)], 0.4, True), INK, False)
        p.el(p.hand(ell(0, -150, 230, 24, 20), 0.5, True), PAPER, True, 5, offset=False)


def visage_profil(p, cx, cy, s=1.0, flip=1, lw=None, neck_to=None, **spec):
    """Tête de profil (flip = 1 : regarde à droite), mêmes pièces que visage(). Pour les personnages de profil."""
    import re
    q = Pen(p.R.randint(0, 10 ** 6))
    if neck_to is not None:
        spec["cou"] = max(150, (neck_to - cy) / s)
    q.raw(f'<g transform="translate({cx:.1f} {cy:.1f}) scale({s * flip:.3f} {s:.3f})">')
    _visage_profil(q, s, **{k: v for k, v in spec.items() if k not in ("forme", "regard")})
    q.raw('</g>')
    k = (lw or LW[0]) / (5.0 * s)
    p.raw(re.sub(r'stroke-width="([\d.]+)"', lambda m: f'stroke-width="{max(1.2 / s, float(m.group(1)) * k):.2f}"', q.svg()))


# ------------------------------------------------------------------ tissus : drapés, plis, franges
def drape(p, pts, fill, folds=4, fringe=False, lw=None, seed=0):
    """Pièce de tissu (châle, nappe, rideau) : forme souple, plis en courbes qui partent du haut, frange en bas.
    pts : contour (haut d'abord, de gauche à droite, puis le bas). Le dernier tiers des points = le bord frangé."""
    lw = lw or LW[1]
    d = p.hand(pts, 0.8, True)
    p.raw(f'<path d="{d}" fill="{PAPER}"/><path d="{d}" fill="{fill}" filter="url(#spk)"/>')
    xs = [x for x, _ in pts]; ys = [y for _, y in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    R_ = random.Random(seed)
    poly_ = Polygon(pts)
    for k in range(folds):   # plis : courbes du haut vers le bas, ombrées d'un trait fin
        t = (k + 1) / (folds + 1)
        x = x0 + (x1 - x0) * t
        line = [(x + R_.uniform(-10, 10), y0 + (y1 - y0) * f) for f in (0.08, 0.4, 0.75)]
        line = [q for q in line if poly_.contains(Point(q))]
        if len(line) >= 2:
            p.line(line, lw * 0.6, 1.0)
    if fringe:
        n = len(pts)
        edge = pts[n // 2:] if n > 3 else pts
        for (ax, ay), (bx, by) in zip(edge, edge[1:]):
            L = math.hypot(bx - ax, by - ay)
            for k in range(int(L / 16)):
                t = k / max(1, int(L / 16))
                px, py = ax + (bx - ax) * t, ay + (by - ay) * t
                p.line([(px, py), (px + R_.uniform(-3, 3), py + 26)], lw * 0.5, 0.4)
    p.el(d, None, True, lw, base=False)



# ====================================================================================================================
# VOLUMES DU DÉCOR (v2) : les objets ont une face éclairée, une face dans l'ombre, et projettent une ombre.
# ====================================================================================================================
def boite(p, x, y, w, h, d=40, face=None, cote=None, dessus=None, lw=None, side=1):
    """Meuble ou objet en volume : façade (x, y, w, h), côté en fuite de profondeur d (à droite si side=1),
    dessus plus clair. Le côté est la face dans l'ombre (encre plus dense)."""
    lw = lw or LW[1]
    dx, dy = d * side, -d * 0.55
    front = [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
    ex = x + w if side > 0 else x
    sidep = [(ex, y), (ex + dx, y + dy), (ex + dx, y + h + dy), (ex, y + h)]
    top = [(x, y), (x + w, y), (x + w + dx, y + dy), (x + dx, y + dy)]
    p.el(p.hand(sidep, 0.3, True), cote or INK, True, lw, offset=False)
    p.el(p.hand(top, 0.3, True), dessus or PAPER, True, lw, offset=False)
    p.el(p.hand(front, 0.3, True), face or C2, True, lw, offset=False)


def ombre_portee(p, d, dx=0, dy=0, op=0.35, sx=1.0, sy=1.0, ox=0, oy=0, skew=0):
    """Ombre portée d'un objet ou d'un personnage sur le mur ou le sol : son contour d, décalé, agrandi ou
    incliné (une ombre de bougie est plus grande que l'objet), posée en surimpression d'encre noire."""
    tr = f"translate({ox + dx:.1f} {oy + dy:.1f}) matrix({sx} 0 {skew} {sy} 0 0) translate({-ox:.1f} {-oy:.1f})"
    p.raw(f'<path d="{d}" fill="{INK}" opacity="{op}" style="mix-blend-mode:multiply" transform="{tr}" filter="url(#spk)"/>')


def livre_ouvert(p, cx, cy, w=320, h=110, couverture=None, lw=None):
    """Livre ouvert posé : deux pages bombées, pli central dans l'ombre, tranche des pages, couverture qui dépasse."""
    lw = lw or LW[1]
    cov = couverture or C1
    p.el(p.hand([(cx - w * 0.54, cy + h * 0.32), (cx, cy + h * 0.5), (cx + w * 0.54, cy + h * 0.32), (cx + w * 0.52, cy + h * 0.44),
                 (cx, cy + h * 0.62), (cx - w * 0.52, cy + h * 0.44)], 0.3, True), cov, True, lw, offset=False)
    for k in range(3):   # tranche : l'épaisseur des pages
        o = k * 5
        p.line([(cx - w * 0.5, cy + h * 0.3 + o), (cx, cy + h * 0.46 + o), (cx + w * 0.5, cy + h * 0.3 + o)], lw * 0.45, 0.2)
    for sx in (-1, 1):
        page = [(cx, cy + h * 0.44), (cx + sx * w * 0.5, cy + h * 0.28), (cx + sx * w * 0.5, cy - h * 0.38),
                (cx + sx * w * 0.25, cy - h * 0.5), (cx, cy - h * 0.36)]
        p.el(poly(crom(page + [page[0]], 6)), PAPER, True, lw, offset=False)
        for k in range(6):   # lignes de texte qui suivent la courbe de la page
            t = 0.2 + k * 0.11
            y0 = cy - h * 0.34 + h * 0.7 * t
            p.line([(cx + sx * w * 0.08, y0 - h * 0.06), (cx + sx * w * 0.25, y0 - h * 0.1), (cx + sx * w * 0.44, y0 - h * 0.04)], lw * 0.35, 0.3)
    p.raw(f'<path d="{sm([(cx - 14, cy - h * 0.36), (cx + 14, cy - h * 0.36), (cx + 10, cy + h * 0.42), (cx - 10, cy + h * 0.42)], n=2)}" fill="url(#dots2)"/>')


# ====================================================================================================================
# STYLE PROPRE (v2) : formes nettes et lisses, trait régulier, volume par reflet / trame / ombre de couleur, lumière en forme.
# À utiliser avec use_finish("propre").
# ====================================================================================================================
def lisse(pts, close=True, n=12):
    """Chemin lisse (spline). En finition « propre », aucun tremblé ; en « net » ou « brouillon » (décor riso), les
    segments sont subdivisés et légèrement tremblés : plus aucune ligne raide à la règle."""
    P = list(pts) + ([pts[0]] if close else [])
    if JIT >= 0.5 and len(P) >= 2:
        R_ = random.Random(int(sum(x * 3 + y for x, y in P[:6])) & 0xFFFF)
        Q = [P[0]]
        for (x1, y1), (x2, y2) in zip(P, P[1:]):
            k = max(1, int(math.hypot(x2 - x1, y2 - y1) / 45))
            for i in range(1, k + 1):
                t = i / k
                j = 0 if i == k else JIT * 2.6
                Q.append((x1 + (x2 - x1) * t + R_.uniform(-j, j), y1 + (y2 - y1) * t + R_.uniform(-j, j)))
        if close:
            Q[-1] = Q[0]
        return poly(crom(Q, max(3, min(n, 6))), close)
    return poly(crom(P, n), close)


def forme(p, pts, fill, lw=None, close=True, ink=None, n=12):
    """Forme nette : remplissage aligné sur le contour (pas de décalage), contour régulier à bouts ronds."""
    d = lisse(pts, close, n) if not isinstance(pts, str) else pts
    lw = LW[0] if lw is None else lw
    f = f' filter="url(#spk)"' if fill not in (None, "none", PAPER, WHITE, INK) and not str(fill).startswith("url") else ""
    if fill:
        # décor riso (finition net/brouillon) : la couleur est imprimée avec un léger décalage de calage
        tr = f' transform="translate({DX * 0.6:.1f},{DY * 0.6:.1f})"' if JIT >= 0.5 and fill not in (INK,) else ""
        if tr and fill not in (None, "none"):
            p.raw(f'<path d="{d}" fill="{PAPER}"/>')
        p.raw(f'<path d="{d}" fill="{fill}"{f}{tr}/>')
    if lw:
        p.raw(f'<path d="{d}" fill="none" stroke="{ink or INK}" stroke-width="{lw:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')
    return d


def trait(p, pts, lw=None, ink=None, n=10, dash=None):
    """Trait net et régulier (ouvert)."""
    da = f' stroke-dasharray="{dash}"' if dash else ""
    p.raw(f'<path d="{lisse(pts, False, n) if len(pts) > 2 else poly(pts, False)}" fill="none" stroke="{ink or INK}" '
          f'stroke-width="{(lw or LW[1]):.1f}" stroke-linecap="round" stroke-linejoin="round"{da}/>')


def reflet(p, pts, lw=None):
    """Reflet : un trait blanc courbe sur un objet brillant (poignée, soleil, bouteille, vitre)."""
    trait(p, pts, lw or LW[1] * 1.3, WHITE)


def ombre_trame(p, d, x0, y0, x1, y1, col=None, r0=0.4, r1=3.4, step=9, ang=15):
    """Volume : trame de points en dégradé, découpée dans la forme d (côté ombre de (x0, y0) vers (x1, y1))."""
    cid = f"ot{p.R.randint(0, 10 ** 7)}"
    p.raw(f'<clipPath id="{cid}"><path d="{d}"/></clipPath><g clip-path="url(#{cid})">')
    dot_ramp(p, min(x0, x1), min(y0, y1), max(x0, x1), max(y0, y1), col or INK, r0 if y1 >= y0 else r1, r1 if y1 >= y0 else r0, step, ang, 0.85)
    p.raw('</g>')


def ombre_couleur(p, pts, col=None, op=0.9):
    """Ombre portée au sol en aplat de couleur (ex. l'ombre bleue sous une silhouette au soleil)."""
    p.raw(f'<path d="{lisse(pts)}" fill="{col or C2}" opacity="{op}" filter="url(#spk)"/>')


def lumiere(p, pts, col=None, op=0.55, flou=14):
    """La lumière comme forme : faisceau ou tache (fenêtre projetée au sol), encre transparente aux bords doux."""
    fid = f"lu{p.R.randint(0, 10 ** 7)}"
    p.raw(f'<filter id="{fid}" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="{flou}"/></filter>')
    p.raw(f'<path d="{poly(pts)}" fill="{col or WHITE}" opacity="{op}" filter="url(#{fid})"/>')


def tailles(p, x0, x1, y0, y1, gap=70, lmin=60, lmax=200, w=7, ang=-3, col=None, seed=1):
    """Nuit « propre » : tailles blanches longues, effilées, espacées, toutes dans le même sens (pas un réseau dense)."""
    R_ = random.Random(seed)
    y = y0
    while y < y1:
        x = x0 + R_.uniform(-40, 60)
        while x < x1:
            L = R_.uniform(lmin, lmax)
            dy = math.tan(math.radians(ang)) * L
            p.raw(f'<path d="{taper_d([(x, y), (x + L / 2, y + dy / 2 + R_.uniform(-3, 3)), (x + L, y + dy)], w * R_.uniform(0.7, 1.1), "mid")}" fill="{col or PAPER}"/>')
            x += L + R_.uniform(120, 300)
        y += gap * R_.uniform(0.8, 1.2)


def gaufrage(op=0.5, seed=9):
    """Gaufrage du papier : relief fin éclairé en biais (à poser en dernier sur un décor, avec toile())."""
    return (f'<filter id="gf{seed}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.55" numOctaves="3" seed="{seed}" result="n"/>'
            f'<feDiffuseLighting in="n" surfaceScale="1.6" lighting-color="#ffffff" result="l"><feDistantLight azimuth="235" elevation="52"/></feDiffuseLighting>'
            f'<feColorMatrix in="l" type="matrix" values="0 0 0 0 0.2  0 0 0 0 0.16  0 0 0 0 0.1  -1 0 0 0 0.92"/></filter>'
            f'<rect width="{W}" height="{H}" filter="url(#gf{seed})" opacity="{op}" style="mix-blend-mode:multiply"/>')


def sticker_doc(body, seed, tilt=0.0, shadow=(10, 14, 8, 0.28), k=None, n=6, amp=0.35, pivot=None):
    """Calque sticker en finition propre : contour blanc, ombre douce.
    k = numéro de l'image dans la boucle (0..n-1), seulement quand le mouvement sert le plan (pas une règle
    universelle) : frémissement du contour (graine par image), respiration et balancement discrets autour de pivot
    (par défaut le bas du cadre au centre). amp = 0,35 par défaut (~1,4 px, ±0,3°) ; 1 = ample ; 0 = figé."""
    if k is None:
        return doc(body, seed, True, shadow=shadow, wob=0.6, tf=f"rotate({tilt} 540 700)" if tilt else "")
    ph = 2 * math.pi * k / max(1, n) + seed * 0.7
    px, py = pivot or (540, H)
    rot_ = tilt + 0.8 * amp * math.sin(ph)
    dy = 4 * amp * math.sin(ph + 1.3)
    tf = f"translate(0 {dy:.2f}) rotate({rot_:.2f} {px} {py})"
    return doc(body, seed + 17 * k, True, shadow=shadow, wob=1.4 * max(amp, 0.3), tf=tf)


def reperage(d, couleur, dx=None, dy=None, trait=7, fond=None):
    """Aplat décalé sous un contour fixe. Coordonnées locales à 1080 px.
    Un même vecteur par encre, constant entre les images. Pour une forme
    fermée uniquement. Le papier réserve la zone découverte sous le trait.
    """
    x, y = (-9, 6) if couleur == C2 else (12, -7)
    x = x if dx is None else dx
    y = y if dy is None else dy
    base = PAPER if fond is None else fond
    return (f'<path d="{d}" fill="{base}"/>'
            f'<path d="{d}" fill="{couleur}" transform="translate({x} {y})"/>'
            f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{trait}" '
            'stroke-linejoin="round"/>')
