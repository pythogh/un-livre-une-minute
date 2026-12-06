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
  <feColorMatrix in="low" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0.7 0 0 0 0.55" result="lowA"/>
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
  <feMorphology in="wob" operator="dilate" radius="9" result="fat0"/>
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


def doc(body, seed, sticker, shadow=(12, 16, 10, 0.34), wob=5.0, tf=""):
    """Enveloppe un calque en document SVG complet.
    Décor : sticker=False, wob=4.5. Sticker : sticker=True, shadow=(dx, dy, flou, opacité), tf = 'rotate(-2 540 700)'."""
    d = defs(seed).replace("</defs>", layer_filter("F", seed + 50, wob, sticker, shadow) + "</defs>")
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
