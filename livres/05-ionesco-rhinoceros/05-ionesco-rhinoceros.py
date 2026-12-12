#!/usr/bin/env python3
"""Rhinocéros (N° 05) : encres rouge brique #b8321e + jaune rhinocéros #e3db1c, mode normal (papier clair).
Règle du livre : le jaune, c'est la rhinocérite. Les humains sont au noir et au rouge ; qui cède prend du jaune,
d'abord un détail (bosse au front, foulard), puis tout le corps. Bérenger ne touche jamais le jaune.
Les rhinocéros sont des stickers en tissu cousu (coutures en pointillé, points de croix), énormes à côté
d'humains minuscules. Le chat écrasé reste hors champ ; jamais de sang.
Plans 1 à 6 (r1-r6) : la foule qui jaunit (hook), la file d'attente qui ressort en rhinocéros, le clocher à midi,
Bérenger en terrasse, Jean et la morale, le premier rhinocéros qui traverse la place.

Organisation : BIBLIOTHÈQUE DE L'ÉPISODE (rhinocéros cousu, passants, la place), puis une section par plan, puis
plans(). Rien ici ne vient d'un autre livre, rien ici ne servira à un autre livre.
Lancer depuis la racine du dépôt :
    python livres/05-ionesco-rhinoceros/05-ionesco-rhinoceros.py --brouillon r1 r2
    python livres/05-ionesco-rhinoceros/05-ionesco-rhinoceros.py r1 r2
"""
import math, os, random, sys
_args = sys.argv[1:]
_here = os.path.dirname(os.path.abspath(__file__))
_sd = next((d for d in (os.path.join(_here, "..", "..", "outils"), os.path.join(os.getcwd(), "outils"))
            if os.path.exists(os.path.join(d, "riso.py"))), "outils")
sys.path.insert(0, _sd)
import riso as R
R.use_palette(c1="#b8321e", c2="#e3db1c", shadow="#2b1809")
from riso import *
from render import make_plans, contact_sheet
BOOK = "05-ionesco-rhinoceros"

RED, YEL = C1, C2
GROUND = 1000          # niveau du sol de la plupart des plans


def ease(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def under(p, d, fill, lw=6, k=1.0):
    """Forme papier, couleur décalée, trait d'encre."""
    p.raw(f'<path d="{d}" fill="{PAPER}"/>')
    p.raw(f'<path d="{d}" fill="{fill}" transform="translate({DX * k},{DY * k})" filter="url(#spk)"/>')
    p.raw(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{lw}" stroke-linecap="round" stroke-linejoin="round"/>')


# ################################################################ BIBLIOTHÈQUE DE L'ÉPISODE (Rhinocéros seulement)
# ================================================================ LE RHINOCÉROS COUSU (profil, tourné vers la droite)
# Coordonnées locales : origine au sol sous le ventre, 1 unité = 1 px à l'échelle 1 (corps ~ 640 px de long).
RB = [(-272, -150), (-288, -232), (-254, -302), (-164, -334), (-44, -338), (60, -356), (142, -336), (200, -286),
      (226, -204), (220, -132), (188, -98), (100, -76), (-20, -72), (-150, -82), (-242, -108)]
RH = [(166, -306), (240, -290), (300, -252), (360, -196), (410, -142), (426, -108), (400, -80), (340, -74),
      (272, -94), (214, -128), (186, -204)]
HORN = [(350, -194), (368, -252), (394, -302), (420, -326), (418, -292), (410, -232), (402, -150)]
HORN2 = [(298, -250), (308, -288), (320, -302), (328, -278), (334, -230)]
EAR = [(196, -298), (176, -362), (200, -384), (228, -334), (224, -302)]


def rhino(p, x0, y0, s=1.0, flip=1, phase=0.0, eye=True, hat=False):
    """Rhinocéros en tissu jaune cousu. phase (0..1) fait marcher les pattes ; flip=-1 le tourne vers la gauche."""
    T = lambda pts: [(x0 + flip * s * x, y0 + s * y) for x, y in pts]
    lw = max(3.0, 6 * s)
    a = math.sin(phase * 2 * math.pi)
    def leg(x, lift, far):
        """Patte en colonne épaisse, pied large aux ongles cousus ; lift soulève et avance la patte."""
        lx = x + lift * 16
        up = abs(lift) * 18 if lift > 0 else 0
        L = [(lx - 44, -150), (lx + 44, -150), (lx + 40, -70), (lx + 46 + lift * 8, -14 - up), (lx + 50 + lift * 8, 0 - up),
             (lx - 48 + lift * 8, 0 - up), (lx - 44 + lift * 8, -14 - up), (lx - 40, -70)]
        d = p.hand(T(L), 1.0 * s, True)
        if far:
            p.el(d, "url(#dots1b)", True, lw * 0.8)
        else:
            p.el(d, YEL, True, lw)
            p.line(T([(lx - 38, -64), (lx - 10, -58), (lx + 36, -64)]), lw * 0.5, 0.6)          # pli du genou
            for k in range(3):   # ongles
                tx = lx - 28 + k * 28 + lift * 8
                p.el(p.hand(T([(tx - 10, -2 - up), (tx - 8, -16 - up), (tx + 8, -16 - up), (tx + 10, -2 - up)]), 0.3, True), None, True, lw * 0.45)
    # pattes du fond (ombrées)
    leg(96, -a, True)
    leg(-168, a, True)
    # queue
    p.line(T([(-276, -230), (-306, -214), (-314, -180), (-300, -170)]), lw * 0.9, 1.0 * s)
    p.raw(f'<path d="{sm(T(ell(-300, -166, 9, 12, 8)), n=3)}" fill="{INK}"/>')
    # corps
    body = p.hand(T(RB), 1.4 * s, True)
    p.el(body, YEL, True, lw * 1.15)
    belly = [(-250, -128), (-140, -104), (-20, -96), (100, -98), (196, -112), (188, -98), (100, -76), (-20, -72), (-150, -82), (-242, -108)]
    p.raw(f'<path d="{sm(T(belly), n=4)}" fill="url(#dots1)" opacity="0.85"/>')
    # plis de peau devenus coutures : épaule, hanche, dos ; pièce rapportée, points de croix
    da = f"{9 * s:.1f} {9 * s:.1f}"
    p.line(T([(-236, -282), (-140, -322), (-40, -326), (60, -342), (140, -322)]), lw * 0.55, 0.8, dash=da)
    p.line(T([(132, -334), (156, -250), (160, -170), (146, -96)]), lw * 0.6, 0.8, dash=da)
    p.line(T([(-176, -326), (-150, -240), (-160, -150), (-186, -96)]), lw * 0.6, 0.8, dash=da)
    patch = [(-90, -270), (-10, -290), (16, -214), (-66, -196)]
    p.el(p.hand(T(patch), 1.0 * s, True), "url(#dots1b)", True, lw * 0.5, dash=da)
    for (cx, cy) in [(70, -230), (96, -170), (30, -140), (-120, -180)]:
        c = T([(cx - 8, cy - 8), (cx + 8, cy + 8)]); c2 = T([(cx + 8, cy - 8), (cx - 8, cy + 8)])
        p.line(c, lw * 0.5, 0.3); p.line(c2, lw * 0.5, 0.3)
    # tête
    p.el(p.hand(T(RH), 1.2 * s, True), YEL, True, lw * 1.1)
    p.line(T([(250, -280), (232, -200), (240, -110)]), lw * 0.5, 0.6, dash=da)         # couture de la joue
    p.el(p.hand(T(EAR), 0.8 * s, True), YEL, True, lw * 0.9)
    p.line(T([(198, -312), (202, -360)]), lw * 0.5, 0.5)
    p.el(p.hand(T(HORN), 0.6 * s, True), PAPER, True, lw)
    p.raw(f'<path d="{sm(T([(372, -200), (390, -260), (412, -306), (404, -244), (394, -168)]), n=3)}" fill="url(#dots2)"/>')
    p.el(p.hand(T(HORN2), 0.5 * s, True), PAPER, True, lw * 0.8)
    p.line(T([(404, -116), (414, -110)]), lw * 0.8, 0.3)                                # narine
    p.line(T([(330, -96), (370, -88), (400, -94)]), lw * 0.5, 0.4)                       # bouche cousue
    p.line(T([(276, -214), (300, -226), (322, -220)]), lw * 0.6, 0.4)                    # paupière lourde
    if eye:   # œil-bouton cousu en croix
        ex, ey = T([(298, -200)])[0]
        p.raw(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="{12 * s:.1f}" fill="{INK}"/>')
        p.line([(ex - 6 * s, ey - 6 * s), (ex + 6 * s, ey + 6 * s)], 2.4 * s + 1, 0.2, ink=PAPER)
        p.line([(ex + 6 * s, ey - 6 * s), (ex - 6 * s, ey + 6 * s)], 2.4 * s + 1, 0.2, ink=PAPER)
    # pattes de devant
    leg(140, a, False)
    leg(-130, -a, False)
    if hat:   # chapeau melon resté sur la tête (plans suivants)
        hb = T([(200, -282), (250, -296), (282, -290)])
        p.line(hb, lw, 0.6)


# ================================================================ PASSANTS (silhouettes noires, ou contaminées)
def passant(p, cx, by, h, pose=0, state=0.0, hat=None):
    """Silhouette de dos. state 0 = humain (noir, double rouge) ; 0 < state < 1 = bosse jaune au front ;
    state >= 1 = contaminé (jaune, double noir, corne). hat : None | 'melon' | 'canotier'."""
    u = h / 8.0
    if state >= 1:
        silhouette(p, cx, by, h * 1.04, pose, back=INK, ink=YEL)
        # corne qui pointe au-dessus de la tête
        hx, hy = cx + 0.05 * u, by - 7.5 * u * 1.04
        horn = [(hx - 0.3 * u, hy - 0.45 * u), (hx + 0.1 * u, hy - 1.6 * u), (hx + 0.34 * u, hy - 0.4 * u)]
        p.el(p.hand(horn, 0.3, True), YEL, True, max(2.0, 0.16 * u), offset=False)
        return
    silhouette(p, cx, by, h, pose, back=RED)
    hx, hy = cx, by - 7.5 * u
    if hat == "melon":
        p.raw(f'<path d="{sm(ell(hx, hy - 0.45 * u, 0.62 * u, 0.42 * u, 12), n=3)}" fill="{INK}"/>')
        p.raw(f'<path d="{sm(ell(hx, hy - 0.2 * u, 0.95 * u, 0.16 * u, 12), n=3)}" fill="{INK}"/>')
    elif hat == "canotier":
        p.raw(f'<rect x="{hx - 0.55 * u:.1f}" y="{hy - 0.85 * u:.1f}" width="{1.1 * u:.1f}" height="{0.42 * u:.1f}" fill="{INK}"/>')
        p.raw(f'<path d="{sm(ell(hx, hy - 0.42 * u, 1.05 * u, 0.15 * u, 12), n=3)}" fill="{INK}"/>')
    if state > 0:
        bump = ell(hx + 0.1 * u, hy - 0.62 * u, 0.26 * u * state + 2, 0.22 * u * state + 2, 10)
        p.el(sm(bump, n=3), YEL, True, max(2.0, 0.12 * u), offset=False)


# ================================================================ LA PLACE DE PROVINCE
def pave_floor(p, y0, y1, rows=14, light_from=None, col_dots=True):
    """Pavés en perspective : rangées de petites pierres arrondies, plus grandes vers le bas.
    light_from : y à partir duquel on allège (zone des sous-titres)."""
    y = y0
    k = 0
    while y < y1:
        t = (y - y0) / max(1, y1 - y0)
        hh = 14 + 30 * t
        ww = hh * 2.1
        x = -p.R.uniform(0, ww) - (k % 2) * ww / 2
        light = light_from is not None and y > light_from
        while x < W + 40:
            if not light or p.R.random() < 0.45:
                st = ell(x + ww / 2, y + hh / 2, ww * 0.42, hh * 0.36, 9)
                p.raw(f'<path d="{p.hand(st, 0.8, True)}" fill="none" stroke="{INK}" stroke-width="{1.4 + 1.6 * t:.1f}" opacity="{0.55 if light else 0.8}"/>')
                if col_dots and not light and p.R.random() < 0.18:
                    p.raw(f'<path d="{p.hand(st, 0.8, True)}" fill="url(#dots1)" opacity="0.55"/>')
            x += ww
        y += hh * 1.05
        k += 1


def brick_wall(p, x0, y0, x1, y1, bh=26, tint=0.5):
    """Mur de briques : rangs décalés, une brique sur trois teintée rouge."""
    y = y0
    r = 0
    while y < y1:
        x = x0 - (r % 2) * bh
        while x < x1:
            bw = bh * 2
            b = [(x + 2, y + 2), (x + bw - 2, y + 2), (x + bw - 2, y + bh - 2), (x + 2, y + bh - 2)]
            if p.R.random() < tint:
                p.raw(f'<path d="{p.hand(b, 1.0, True)}" fill="{RED}" opacity="{p.R.uniform(0.55, 0.95):.2f}" filter="url(#spk)"/>')
            p.raw(f'<path d="{p.hand(b, 1.0, True)}" fill="none" stroke="{INK}" stroke-width="1.8" opacity="0.75"/>')
            x += bw
        y += bh
        r += 1


def facade(p, x0, x1, top, base, cols=3, rows=3, roof=True, sign=None, awning=False):
    """Façade de province en brique rouge : fenêtres noires à volets, toit d'ardoise, enseigne éventuelle."""
    d = poly([(x0, top), (x1, top), (x1, base), (x0, base)])
    p.raw(f'<path d="{d}" fill="{PAPER}"/>')
    p.raw(f'<path d="{d}" fill="url(#hatch1)" opacity="0.5" filter="url(#spk)"/>')
    p.el(p.hand([(x0, top), (x1, top), (x1, base), (x0, base)], 1.2, True), None, True, 5, base=False)
    if roof:
        r = [(x0 - 14, top), (x0 + 30, top - 70), (x1 - 30, top - 70), (x1 + 14, top)]
        p.raw(f'<path d="{p.hand(r, 1.2, True)}" fill="{INK}"/>')
        for k in range(1, 4):
            cut(p, [(x0 + 10 + k * 4, top - k * 17), (x1 - 10 - k * 4, top - k * 17)], 3)
    cw = (x1 - x0) / cols
    rh = (base - top - (60 if sign or awning else 0)) / rows
    for c in range(cols):
        for r_ in range(rows):
            wx, wy = x0 + c * cw + cw * 0.28, top + 26 + r_ * rh
            ww, wh = cw * 0.44, rh * 0.62
            win = [(wx, wy), (wx + ww, wy), (wx + ww, wy + wh), (wx, wy + wh)]
            p.raw(f'<path d="{p.hand(win, 1.0, True)}" fill="{INK}"/>')
            if p.R.random() < 0.3:
                cut(p, [(wx + ww * 0.3, wy + 6), (wx + ww * 0.3, wy + wh - 6)], 4)
            for sx in (wx - ww * 0.32, wx + ww + 2):   # volets
                sh = [(sx, wy), (sx + ww * 0.3, wy), (sx + ww * 0.3, wy + wh), (sx, wy + wh)]
                p.el(p.hand(sh, 0.8, True), None, True, 2.6)
                p.line([(sx + ww * 0.05, wy + wh * 0.5), (sx + ww * 0.25, wy + wh * 0.5)], 1.6, 0.4)
    if sign:
        p.text((x0 + x1) / 2, base - 18, sign, 34, "Liberation Serif, serif", 700, anchor="middle", spacing=4)
    if awning:
        n = 8
        aw = (x1 - x0) / n
        for k in range(n):
            st = [(x0 + k * aw, base - 92), (x0 + (k + 1) * aw, base - 92), (x0 + (k + 1) * aw + 6, base - 52), (x0 + k * aw + 6, base - 52)]
            p.el(p.hand(st, 0.8, True), RED if k % 2 == 0 else None, True, 3, offset=False)


def parasol_top(p, cx, cy, r):
    """Parasol vu d'en haut : rayons rouges et papier alternés."""
    n = 10
    for k in range(n):
        a0, a1 = 2 * math.pi * k / n, 2 * math.pi * (k + 1) / n
        tri = [(cx, cy), (cx + r * math.cos(a0), cy + r * 0.62 * math.sin(a0)), (cx + r * math.cos(a1), cy + r * 0.62 * math.sin(a1))]
        p.el(p.hand(tri, 0.7, True), RED if k % 2 == 0 else None, True, 3, offset=False)
    p.raw(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{INK}"/>')


def bistro_chair(p, x, y, s=1.0, flip=1):
    """Chaise bistrot en bois courbé, de profil."""
    T = lambda pts: [(x + flip * s * a, y + s * b) for a, b in pts]
    p.line(T([(0, 0), (4, -110), (-8, -230), (6, -300), (30, -316), (44, -290), (32, -110)]), 6 * s, 0.8)
    p.line(T([(-30, -110), (60, -110)]), 7 * s, 0.6)
    p.line(T([(-28, -108), (-36, 0)]), 6 * s, 0.6)
    p.line(T([(58, -108), (66, 0)]), 6 * s, 0.6)
    p.raw(f'<path d="{sm(ell(*T([(14, -60)])[0], 34 * s, 10 * s, 12), n=3)}" fill="none" stroke="{INK}" stroke-width="{4 * s:.1f}"/>')


def cafe_table(p, cx, top, s=1.0):
    """Guéridon de café : plateau de marbre, pied en fonte."""
    p.el(p.hand(ell(cx, top, 120 * s, 24 * s, 16), 1.0, True), "url(#dots2)", True, 5)
    p.line([(cx, top + 22 * s), (cx - 4, top + 200 * s)], 9 * s, 0.6)
    p.line([(cx - 60 * s, top + 236 * s), (cx, top + 200 * s), (cx + 60 * s, top + 236 * s)], 7 * s, 0.6)


def glass(p, x, y, s=1.0, tilt=0.0, level=0.6):
    """Verre à pied avec un fond d'alcool (rouge), tilt en degrés."""
    G = [(-26, -70), (26, -70), (20, -20), (4, -6), (4, 24), (22, 32), (-22, 32), (-4, 24), (-4, -6), (-20, -20)]
    G = rot([(x + a * s, y + b * s) for a, b in G], x, y, tilt)
    liq = rot([(x + a * s, y + b * s) for a, b in [(-24 + 4 * (1 - level), -70 + 50 * (1 - level)), (24 - 4 * (1 - level), -70 + 50 * (1 - level)), (20, -20), (4, -8), (-4, -8), (-20, -20)]], x, y, tilt)
    p.raw(f'<path d="{p.hand(G, 0.6, True)}" fill="{PAPER}"/>')
    p.raw(f'<path d="{sm(liq, n=3)}" fill="{RED}" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(G, 0.6, True)}" fill="none" stroke="{INK}" stroke-width="{4 * s:.1f}" stroke-linejoin="round"/>')
    hl = rot([(x - 14 * s, y - 60 * s), (x - 10 * s, y - 30 * s)], x, y, tilt)
    p.line(hl, 3 * s, 0.3, ink=WHITE)


def dust(p, cx, cy, r, n=7, a=1.0):
    """Nuage de poussière : bouffées rondes en trame rouge, traits d'élan."""
    for k in range(n):
        ang = p.R.uniform(0, 2 * math.pi)
        rr = r * p.R.uniform(0.35, 0.7)
        x, y = cx + math.cos(ang) * r * 0.6, cy + math.sin(ang) * r * 0.32
        e = ell(x, y, rr, rr * 0.7, 12)
        p.raw(f'<path d="{p.hand(e, 2.0, True)}" fill="{PAPER}" opacity="{0.9 * a:.2f}"/>')
        p.raw(f'<path d="{p.hand(e, 2.0, True)}" fill="url(#dots1)" opacity="{0.55 * a:.2f}"/>')
        p.raw(f'<path d="{p.hand(e, 2.0, True)}" fill="none" stroke="{INK}" stroke-width="3" opacity="{a:.2f}"/>')


# ################################################################ PLAN 1 : la foule qui jaunit (hook, une fois)
CROWD_SEED = 505


def crowd_layout():
    """Positions de la foule sur la place vue d'en haut, et moment de contagion de chacun (0..)."""
    rr = random.Random(CROWD_SEED)
    pts = []
    tries = 0
    while len(pts) < 24 and tries < 4000:
        tries += 1
        x, y = rr.uniform(110, 990), rr.uniform(480, 1010)
        h = 104 + (y - 480) / 530 * 70
        if all(math.hypot(x - a, (y - b) * 1.5) > 96 for a, b, _, _ in pts):
            pts.append((x, y, h, rr.choice([None, None, "melon", "canotier"])))
    src = min(pts, key=lambda q: math.hypot(q[0] - 560, q[1] - 700))
    maxd = max(math.hypot(q[0] - src[0], q[1] - src[1]) for q in pts)
    return [(x, y, h, hat, 0.05 + 1.25 * math.hypot(x - src[0], y - src[1]) / maxd) for x, y, h, hat in pts]


def square_top_bg():
    """La place vue d'en haut : toits rouge brique en haut, terrasse à parasols, pavés (allégés en bas)."""
    p = Pen(101)
    p.raw(paper_rect())
    pave_floor(p, 380, H + 20, light_from=1040)
    # toits et façades vus de haut (bande du haut)
    x = -30
    while x < W + 30:
        w = p.R.uniform(150, 230)
        top = p.R.uniform(30, 90)
        roof = [(x, top + 120), (x + w * 0.1, top), (x + w * 0.9, top), (x + w, top + 120)]
        p.raw(f'<path d="{p.hand(roof, 1.4, True)}" fill="{INK}"/>')
        for k in range(1, 5):
            cut(p, [(x + w * 0.12, top + k * 22), (x + w * 0.88, top + k * 22)], 3)
        fac = [(x, top + 120), (x + w, top + 120), (x + w, 360), (x, 360)]
        p.raw(f'<path d="{poly(fac)}" fill="url(#hatch1)" opacity="0.55" filter="url(#spk)"/>')
        p.el(p.hand(fac, 1.2, True), None, True, 4, base=False)
        for c in range(2):
            wx = x + w * (0.22 + c * 0.38)
            win = [(wx, top + 160), (wx + w * 0.2, top + 160), (wx + w * 0.2, top + 230), (wx, top + 230)]
            p.raw(f'<path d="{p.hand(win, 1.0, True)}" fill="{INK}"/>')
        chim = [(x + w * 0.7, top - 20), (x + w * 0.8, top - 20), (x + w * 0.8, top + 30), (x + w * 0.7, top + 30)]
        p.el(p.hand(chim, 0.8, True), RED, True, 3)
        x += w + 6
    p.line([(-10, 362), (W + 10, 366)], 7, 1.5)
    # trottoir
    p.raw(f'<path d="{poly([(-10, 366), (W + 10, 366), (W + 10, 400), (-10, 400)])}" fill="url(#dots2)" opacity="0.5"/>')
    p.line([(-10, 402), (W + 10, 398)], 4, 1.2)
    # terrasse de café : deux parasols à gauche, un à droite
    parasol_top(p, 110, 470, 92)
    parasol_top(p, 980, 450, 86)
    # fontaine centrale vue de haut, petite
    p.el(p.hand(ell(560, 780, 70, 40, 18), 1.0, True), "url(#dots2)", True, 5)
    p.el(p.hand(ell(560, 780, 30, 17, 14), 0.8, True), None, True, 4)
    p.raw(grain())
    return p.svg()


def crowd_state(t, seed):
    """La foule : chaque passant devient jaune quand l'onde l'atteint ; les autres reculent un peu."""
    p = Pen(seed)
    lay = crowd_layout()
    src = min(lay, key=lambda q: q[4])
    for k, (x, y, h, hat, tc) in enumerate(sorted(lay, key=lambda q: q[1])):
        st = 0.0
        if t >= tc + 0.08:
            st = 1.0
        elif t >= tc:
            st = 0.6
        dx, dy = x - src[0], y - src[1]
        dn = math.hypot(dx, dy) or 1
        flee = 0 if st >= 1 else 34 * ease(t)
        passant(p, x + dx / dn * flee, y + dy / dn * flee * 0.6, h, (k + int(t * 12)) % 2, st, hat)
        if 0.6 <= st < 1:
            motion_lines(p, [((x - 0.9 * h / 8 * 2, y - h * 1.05), (x - 0.9 * h / 8 * 3, y - h * 1.15)),
                             ((x + 0.9 * h / 8 * 2, y - h * 1.05), (x + 0.9 * h / 8 * 3, y - h * 1.15))], 3)
    return p.svg()


# ################################################################ PLAN 2 : la file d'attente (une fois)
def queue_bg():
    """Mur de brique, porte sombre au centre, pavés en perspective vers la porte."""
    p = Pen(202)
    p.raw(paper_rect())
    brick_wall(p, -30, -10, W + 30, 764, 30, 0.45)
    # porte en arc
    arch = [(412, 450), (420, 400), (510, 366), (600, 400), (608, 450)]
    p.raw(f'<path d="{p.hand(arch + [(608, 766), (412, 766)], 1.2, True)}" fill="{PAPER}"/>')
    p.raw(f'<path d="{p.hand(arch + [(608, 766), (412, 766)], 1.2, True)}" fill="none" stroke="{INK}" stroke-width="8"/>')
    p.raw(f'<path d="{p.hand([(432, 458), (440, 416), (510, 388), (580, 416), (588, 458), (588, 764), (432, 764)], 1.0, True)}" fill="{INK}"/>')
    pl = [(448, 300), (572, 300), (572, 340), (448, 340)]
    p.el(p.hand(pl, 0.6, True), None, True, 4)
    p.text(510, 330, "ENTRÉE", 28, "Liberation Sans, sans-serif", 700, anchor="middle", spacing=2)
    # sol
    p.raw(f'<path d="{poly([(-10, 764), (W + 10, 764), (W + 10, H + 10), (-10, H + 10)])}" fill="{PAPER}"/>')
    p.line([(-10, 766), (W + 10, 762)], 6, 1.2)
    for k in range(-7, 9):   # joints de pavés en éventail vers la porte
        p.line([(510 + k * 20, 768), (510 + k * 170, H + 10)], 2, 1.5)
    yy, gap = 778, 14
    while yy < H:
        light = yy > 1050
        p.raw(f'<path d="{p.hand([(-10, yy), (W + 10, yy)], 1.5)}" fill="none" stroke="{INK}" stroke-width="2" opacity="{0.4 if light else 0.7}"/>')
        gap *= 1.2
        yy += gap
    p.raw(f'<path d="{poly([(-10, 768), (W + 10, 768), (W + 10, 880), (-10, 880)])}" fill="url(#dots1)" opacity="0.25"/>')
    p.raw(grain())
    return p.svg()


Q_IN = [(40, 1100), (210, 960), (360, 850), (460, 790), (510, 764)]    # chemin de la file vers la porte
Q_OUT = [(560, 778), (1260, 800)]                                     # les rhinocéros longent le mur vers la droite               # chemin des rhinocéros qui ressortent


def along(path, u):
    """Point au paramètre u (0..1) d'une polyligne."""
    segs = [math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(path, path[1:])]
    L = sum(segs) * max(0.0, min(1.0, u))
    for (a, b), s in zip(zip(path, path[1:]), segs):
        if L <= s:
            f = L / s if s else 0
            return a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f
        L -= s
    return path[-1]


def queue_state(t, seed):
    """La file avance d'une place ; de l'autre côté, deux rhinocéros ressortent et s'éloignent."""
    p = Pen(seed)
    n = 6
    sp = 1.0 / n
    hats = ["melon", None, "canotier", None, "melon", None, "canotier"]
    # rhinocéros qui sortent et longent le mur vers la droite (dessinés avant la file)
    for j in range(3):
        u = j * 0.36 - 0.02 + t * 0.36
        if 0 <= u <= 1.0:
            x, y = along(Q_OUT, u)
            rhino(p, x, y, 0.34 + 0.06 * u, 1, phase=t * 3 + j * 0.33)
    for k in range(n + 1):
        u = 1 - (k * sp) + t * sp - 0.04      # la tête de file entre dans la porte
        if u > 0.98 or u < -0.02:
            continue
        x, y = along(Q_IN, u)
        h = 430 - 280 * u
        passant(p, x, y, h, (k + int(t * 6)) % 2, 0.0, hats[k])
    return p.svg()


# ################################################################ PLAN 3 : le clocher à midi (une fois)
def clocher_bg(dong=False):
    """Le clocher sur la place au soleil de midi, l'épicerie, le café ; « DONG » quand midi sonne."""
    p = Pen(303)
    p.raw(paper_rect())
    # soleil de midi (papier, double jaune), rayons
    p.el(p.hand(ell(180, 150, 78, 78, 20), 1.2, True), YEL, True, 6)
    for k in range(12):
        a = math.radians(k * 30 + 8)
        p.line([(180 + math.cos(a) * 100, 150 + math.sin(a) * 100), (180 + math.cos(a) * 140, 150 + math.sin(a) * 140)], 5, 0.8)
    # maisons basses de part et d'autre
    facade(p, -20, 290, 680, 1060, 2, 2, sign="ÉPICERIE", awning=True)
    facade(p, 790, 1100, 640, 1060, 2, 2, sign="CAFÉ", awning=True)
    # la tour du clocher
    tw = [(380, 1060), (380, 300), (700, 300), (700, 1060)]
    p.raw(f'<path d="{poly(tw)}" fill="{PAPER}"/>')
    brick_wall(p, 384, 304, 696, 1056, 24, 0.25)
    p.el(p.hand(tw, 1.4, True), None, True, 7, base=False)
    spire = [(350, 304), (540, 20), (730, 304)]
    p.raw(f'<path d="{p.hand(spire, 1.4, True)}" fill="{INK}"/>')
    for k in range(1, 6):
        y = 304 - k * 46
        hw = 190 * (1 - k * 46 / 284)
        cut(p, [(540 - hw + 10, y), (540 + hw - 10, y)], 4)
    p.line([(540, 22), (540, -10)], 6, 0.5)
    p.line([(522, 2), (558, 2)], 5, 0.5)
    # abat-son
    for k in range(4):
        y = 740 + k * 28
        p.line([(470, y), (610, y + 6)], 7, 0.8)
    door = [(486, 1060), (486, 920), (540, 882), (594, 920), (594, 1060)]
    p.raw(f'<path d="{p.hand(door, 1.0, True)}" fill="{INK}"/>')
    # sol de la place (allégé : zone des sous-titres)
    p.line([(-10, 1060), (W + 10, 1064)], 7, 1.4)
    pave_floor(p, 1070, H + 20, 7, light_from=1070)
    # parasol du café, silhouettes minuscules
    passant(p, 880, 1150, 120, 0, 0.0, "melon")
    passant(p, 200, 1170, 130, 1, 0.0, "canotier")
    if dong:
        p.text(880, 420, "DONG", 96, "Liberation Serif, serif", 700, fill=INK, anchor="middle", rotate=8)
        p.raw(f'<g transform="translate(6,6)"><text x="880" y="420" text-anchor="middle" font-family="Liberation Serif, serif" font-weight="700" font-size="96" fill="{RED}" opacity="0.8" transform="rotate(8 880 420)">DONG</text></g>')
        motion_lines(p, [((720, 330), (770, 300)), ((720, 400), (780, 400)), ((720, 470), (770, 500))], 6)
    p.raw(grain())
    return p.svg()


def clock_face(minute_deg, seed):
    """Le cadran du clocher en sticker : chiffres romains, aiguilles qui se rejoignent sur midi."""
    p = Pen(seed)
    cx, cy, r = 540, 470, 132
    p.el(p.hand(ell(cx, cy, r + 18, r + 18, 26), 1.2, True), "url(#dots1b)", True, 8)
    p.el(p.hand(ell(cx, cy, r, r, 26), 1.0, True), None, True, 5)
    for k in range(12):
        a = math.radians(k * 30 - 90)
        x1, y1 = cx + math.cos(a) * (r - 14), cy + math.sin(a) * (r - 14)
        x2, y2 = cx + math.cos(a) * (r - 34 if k % 3 == 0 else r - 26), cy + math.sin(a) * (r - 34 if k % 3 == 0 else r - 26)
        p.line([(x1, y1), (x2, y2)], 7 if k % 3 == 0 else 4, 0.4)
    p.text(cx, cy - r + 62, "XII", 30, "Liberation Serif, serif", 700, anchor="middle")
    # aiguille des heures (presque à midi)
    ha = math.radians(minute_deg / 12 - 90)
    p.raw(f'<path d="{taper_d([(cx, cy), (cx + math.cos(ha) * 70, cy + math.sin(ha) * 70)], 22, "start")}" fill="{INK}"/>')
    ma = math.radians(minute_deg - 90)
    p.raw(f'<path d="{taper_d([(cx - math.cos(ma) * 20, cy - math.sin(ma) * 20), (cx + math.cos(ma) * 112, cy + math.sin(ma) * 112)], 16, "start")}" fill="{INK}"/>')
    p.raw(f'<circle cx="{cx}" cy="{cy}" r="12" fill="{RED}" stroke="{INK}" stroke-width="4"/>')
    return p.svg()


# ################################################################ PLAN 4 : Bérenger en terrasse (boucle)
def terrace_bg():
    """La terrasse du café : vitrine, store rayé rouge, guéridons, pavés."""
    p = Pen(404)
    p.raw(paper_rect())
    # façade du café : vitrine sombre, lettres CAFÉ DE LA PLACE
    fa = [(-20, -10), (W + 20, -10), (W + 20, 640), (-20, 640)]
    p.raw(f'<path d="{poly(fa)}" fill="url(#hatch1)" opacity="0.4" filter="url(#spk)"/>')
    win = [(60, 150), (1020, 150), (1020, 600), (60, 600)]
    p.raw(f'<path d="{p.hand(win, 1.4, True)}" fill="{INK}"/>')
    for x in (380, 700):
        p.line([(x, 150), (x, 600)], 12, 1.0, ink=PAPER)
    cut(p, [(110, 200), (300, 520)], 10); cut(p, [(760, 220), (900, 470)], 8)
    # bouteilles dans la vitrine (taillées en clair)
    for k, x in enumerate([450, 500, 560, 610]):
        b = [(x, 600), (x, 470), (x + 8, 440), (x + 8, 410), (x + 22, 410), (x + 22, 440), (x + 30, 470), (x + 30, 600)]
        p.el(p.hand(b, 0.6, True), RED if k % 2 else "url(#dots2)", True, 3)
    p.text(540, 104, "CAFÉ DE LA PLACE", 64, "Liberation Serif, serif", 700, anchor="middle", spacing=6)
    # store rayé (haut de cadre)
    n = 9
    sw = W / n
    for k in range(n):
        st = [(k * sw, -10), ((k + 1) * sw, -10), ((k + 1) * sw, 30), (k * sw + sw / 2, 52), (k * sw, 30)]
        p.el(p.hand(st, 0.8, True), RED if k % 2 == 0 else None, True, 3, offset=False)
    # sol
    p.line([(-10, 640), (W + 10, 644)], 7, 1.4)
    pave_floor(p, 650, H + 20, 10, light_from=1050)
    # un guéridon vide au fond à gauche
    cafe_table(p, 150, 700, 0.6)
    bistro_chair(p, 70, 840, 0.6)
    p.raw(grain())
    return p.svg()


def berenger_seated(i):
    """Bérenger affalé de profil (tourné vers la droite) : chapeau sur les yeux, cravate de travers, verre à la main."""
    p = Pen(4000 + i)
    nod = [0, 2.2, 0.8, -0.6][i % 4]
    # chaise
    bistro_chair(p, 300, 1040, 1.05, flip=1)
    # jambes allongées (traits seuls, allégées : zone des sous-titres)
    leg = [(390, 820), (560, 860), (640, 990), (660, 1060)]
    p.raw(f'<path d="{taper_d(leg, 70, "x")}" fill="{INK}"/>')
    leg2 = [(380, 830), (520, 900), (560, 1010), (600, 1066)]
    p.raw(f'<path d="{taper_d(leg2, 62, "x")}" fill="{INK}"/>')
    cut(p, [(420, 840), (540, 870)], 5)
    for fx in (660, 600):
        p.raw(f'<path d="{sm(ell(fx + 18, 1066, 40, 14, 10), n=3)}" fill="{INK}"/>')
    # torse avachi : veste noire, double rouge
    torso = [(300, 860), (290, 720), (310, 600), (360, 520), (430, 500), (480, 540), (500, 640), (470, 760), (430, 850)]
    p.silhouette_fill(p.hand(torso, 1.2, True), back=RED)
    # chemise et cravate de travers
    shirt = [(440, 512), (478, 540), (470, 640), (430, 600)]
    p.el(p.hand(shirt, 0.8, True), None, True, 3)
    tie = [(452, 522), (476, 540), (520, 620), (540, 690), (510, 680), (470, 600)]
    p.el(p.hand(tie, 0.8, True), RED, True, 4)
    # bras vers la table, main sur le verre
    arm = [(420, 560), (520, 640), (620, 690), (690, 690)]
    p.raw(f'<path d="{taper_d(arm, 50, "x")}" fill="{INK}"/>')
    cut(p, [(460, 600), (580, 670)], 5)
    # tête (profil), basculée en avant : vrai nez, lèvre molle, menton fuyant, oreille ouverte
    hx, hy = 420, 440
    TL = 10 + nod
    R_ = lambda pts: rot(pts, hx, hy + 60, TL)
    head = [(378, 420), (396, 372), (440, 362), (468, 380), (476, 412), (480, 424), (500, 444), (508, 454), (486, 460),
            (488, 470), (480, 476), (486, 486), (474, 504), (446, 514), (410, 506), (386, 486), (374, 452)]
    p.el(p.hand(R_(head), 0.7, True), None, True, 5)
    cheek = [(430, 446), (470, 456), (478, 498), (446, 510), (414, 496)]
    p.raw(f'<path d="{sm(R_(cheek), n=3)}" fill="url(#dots1)" opacity="0.75"/>')
    for k in range(16):   # barbe de trois jours
        sx, sy = R_([(p.R.uniform(430, 478), p.R.uniform(470, 506))])[0]
        p.raw(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="2.2" fill="{INK}"/>')
    p.line(R_([(452, 418), (470, 422)]), 4.5, 0.3)          # paupière lourde, œil mi-clos
    p.line(R_([(454, 430), (468, 434)]), 2.5, 0.3)          # poche sous l'œil
    p.line(R_([(484, 466), (476, 472)]), 3, 0.2)            # commissure
    p.line(R_([(414, 434), (402, 440), (400, 462), (412, 472)]), 4, 0.3)   # oreille ouverte
    p.line(R_([(408, 448), (410, 460)]), 2.5, 0.2)
    # chapeau cabossé basculé sur les yeux
    crown = rot([(370, 404), (366, 340), (400, 316), (450, 318), (474, 348), (470, 400)], hx, hy + 60, TL)
    brim = rot([(340, 404), (400, 396), (470, 400), (506, 410), (470, 420), (400, 416)], hx, hy + 60, TL)
    p.raw(f'<path d="{p.hand(crown, 1.0, True)}" fill="{INK}"/>')
    cut(p, rot([(392, 340), (420, 350), (440, 330)], hx, hy + 60, TL), 6)
    p.raw(f'<path d="{p.hand(brim, 0.8, True)}" fill="{INK}"/>')
    band = rot([(372, 392), (420, 388), (470, 392)], hx, hy + 60, TL)
    p.raw(f'<path d="{taper_d(band, 9, "x")}" fill="{RED}"/>')
    # la table et le verre
    cafe_table(p, 780, 720, 1.0)
    p.raw(f'<path d="{sm(ell(706, 690, 26, 16, 10), n=3)}" fill="{INK}"/>')   # la main
    glass(p, 730, 676, 1.1, tilt=[0, 3, 1, -2][i % 4], level=0.45)
    bottle = [(840, 700), (840, 600), (852, 570), (852, 520), (872, 520), (872, 570), (884, 600), (884, 700)]
    p.el(p.hand(bottle, 0.6, True), "url(#hatch1)", True, 4)
    p.el(p.hand([(846, 610), (878, 610), (878, 650), (846, 650)], 0.4, True), None, True, 2.4)
    return f'<g transform="translate(-60,-150) scale(1.15)">{p.svg()}</g>'


# ################################################################ PLAN 5 : Jean fait la morale (boucle)
def jean_bg():
    """Terrasse en plan plus large, d'un autre côté : rangée de guéridons, store, rue qui file."""
    p = Pen(505)
    p.raw(paper_rect())
    facade(p, -20, 520, 160, 640, 3, 2)
    facade(p, 540, 1100, 120, 640, 3, 2)
    # le store rayé en biais au-dessus
    n = 10
    for k in range(n):
        x0 = -20 + k * 115
        st = [(x0, 0), (x0 + 115, 0), (x0 + 130, 90), (x0 + 15, 90)]
        p.el(p.hand(st, 0.8, True), RED if k % 2 == 0 else None, True, 3, offset=False)
    p.line([(-10, 92), (W + 10, 92)], 6, 1.0)
    p.line([(-10, 640), (W + 10, 646)], 7, 1.4)
    pave_floor(p, 650, H + 20, 10, light_from=1050)
    # guéridons au loin
    for x in (640, 900):
        cafe_table(p, x, 690, 0.42)
    p.raw(grain())
    return p.svg()


def jean_shadow():
    """L'ombre longue de Jean qui part de ses pieds et recouvre la table de Bérenger (calque décor)."""
    p = Pen(551)
    sh = [(300, 1018), (380, 1012), (980, 900), (1080, 860), (1090, 940), (960, 1000), (420, 1040), (300, 1040)]
    p.raw(f'<path d="{p.hand(sh, 3.0, True)}" fill="{INK}" opacity="0.78"/>')
    head = ell(1010, 880, 70, 34, 14, rot=-12)
    p.raw(f'<path d="{p.hand(head, 2.0, True)}" fill="{INK}" opacity="0.78"/>')
    hat = [(960, 860), (1000, 820), (1060, 812), (1080, 846)]
    p.raw(f'<path d="{p.hand(hat, 2.0, True)}" fill="{INK}" opacity="0.78"/>')
    return p.svg()


def small_table(i):
    """La table de Bérenger, petite, à droite : son verre, sa main qui se replie sous l'ombre."""
    p = Pen(5600 + i)
    cafe_table(p, 860, 780, 0.7)
    glass(p, 830, 770, 0.8, tilt=[0, 2, -1, 1][i % 4], level=0.3)
    hand = [(900, 772), (940, 760), (980, 770), (990, 790), (940, 796), (900, 790)]
    p.el(p.hand(hand, 0.6, True), "url(#dots1)", True, 4)
    sleeve = [(990, 762), (1090, 744), (1090, 806), (990, 806)]
    p.silhouette_fill(p.hand(sleeve, 0.8, True), back=RED)
    return p.svg()


def jean_standing(i):
    """Jean debout, de profil (tourné vers la droite) : haut-de-forme, col dur, redingote, gants, canne, index levé."""
    p = Pen(5000 + i)
    wag = [-14, 6, -4, 12][i % 4]
    # jambes (allégées : traits pleins seuls)
    for x0, x1 in ((330, 316), (392, 404)):
        p.raw(f'<path d="{taper_d([(x0, 760), (x0 + (x1 - x0) * 0.5, 900), (x1, 1010)], 40, "x")}" fill="{INK}"/>')
    for fx in (316, 404):
        shoe = [(fx - 18, 1004), (fx + 50, 1004), (fx + 60, 1022), (fx - 22, 1024)]
        p.raw(f'<path d="{p.hand(shoe, 0.6, True)}" fill="{INK}"/>')
        cut(p, [(fx + 4, 1010), (fx + 40, 1010)], 3)
    # redingote noire, double rouge, pans
    coat = [(300, 410), (430, 404), (460, 470), (470, 600), (480, 800), (430, 790), (370, 760), (310, 800), (290, 640), (286, 500)]
    p.silhouette_fill(p.hand(coat, 1.0, True), back=RED)
    cut(p, [(440, 440), (450, 620), (452, 760)], 5)
    for k in range(3):
        p.raw(f'<circle cx="{446}" cy="{500 + k * 60}" r="6" fill="{PAPER}"/>')
    # col dur et plastron
    p.el(p.hand([(408, 380), (452, 384), (456, 420), (430, 470), (404, 420)], 0.5, True), None, True, 4)
    p.el(p.hand([(420, 392), (452, 392), (448, 416), (420, 418)], 0.4, True), None, True, 3)
    # bras droit vers l'avant, main gantée, index levé qui s'agite
    arm = [(420, 450), (500, 470), (560, 430)]
    p.raw(f'<path d="{taper_d(arm, 46, "x")}" fill="{INK}"/>')
    hx, hy = 576, 418
    glove = rot([(554, 432), (572, 404), (600, 404), (606, 430), (584, 448)], hx, hy, wag)
    p.el(p.hand(glove, 0.5, True), None, True, 4)
    finger = rot([(588, 408), (592, 352), (604, 348), (606, 404)], hx, hy, wag)
    p.el(p.hand(finger, 0.4, True), None, True, 4)
    p.line(rot([(572, 420), (596, 422)], hx, hy, wag), 2.5, 0.3)
    # bras gauche, canne
    arm2 = [(320, 450), (300, 600), (310, 700)]
    p.raw(f'<path d="{taper_d(arm2, 44, "x")}" fill="{INK}"/>')
    p.el(p.hand(ell(312, 714, 20, 16, 10), 0.4, True), None, True, 4)
    p.line([(316, 690), (330, 712), (360, 1014)], 8, 0.5)
    p.line([(298, 696), (318, 684), (332, 700)], 9, 0.5)
    # tête de profil : nez pointu, moustache fine, menton haut
    head = [(372, 300), (404, 284), (440, 290), (456, 316), (474, 338), (462, 348), (466, 358), (460, 372), (440, 384), (404, 388), (380, 364), (370, 330)]
    p.el(p.hand(head, 0.7, True), None, True, 5)
    p.raw(f'<path d="{sm([(396, 300), (430, 300), (440, 330), (420, 372), (398, 378), (380, 340)], n=3)}" fill="url(#dots1)" opacity="0.5"/>')
    p.line([(436, 322), (452, 322)], 4, 0.2)                              # œil sévère (trait)
    p.line([(430, 306), (456, 312)], 4.5, 0.2)                            # sourcil
    p.raw(f'<path d="{taper_d([(440, 356), (458, 352), (476, 348)], 9, "x")}" fill="{INK}"/>')   # moustache fine
    p.el(p.hand(ell(390, 334, 10, 16, 10), 0.4, True), None, True, 3)   # oreille
    # haut-de-forme
    crown = [(362, 292), (370, 160), (446, 154), (456, 292)]
    p.raw(f'<path d="{p.hand(crown, 0.8, True)}" fill="{INK}"/>')
    p.raw(f'<path d="{taper_d([(366, 270), (410, 266), (454, 270)], 18, "x")}" fill="{RED}"/>')
    cut(p, [(384, 180), (392, 250)], 6)
    brim = [(340, 300), (400, 288), (470, 290), (488, 300), (470, 308), (400, 304)]
    p.raw(f'<path d="{p.hand(brim, 0.6, True)}" fill="{INK}"/>')
    return p.svg()


# ################################################################ PLAN 6 : le rhinocéros traverse la place (une fois)
def square_wide_bg():
    """La place en plan large, au ras du sol : façades, épicerie, clocher au loin, pavés."""
    p = Pen(606)
    p.raw(paper_rect())
    facade(p, -30, 260, 360, 820, 2, 3)
    facade(p, 270, 560, 400, 820, 2, 3, sign="ÉPICERIE", awning=True)
    # clocher au loin entre les toits
    tw = [(600, 820), (600, 250), (700, 250), (700, 820)]
    p.el(p.hand(tw, 1.0, True), "url(#hatch1)", True, 5)
    p.raw(f'<path d="{p.hand([(586, 254), (650, 90), (714, 254)], 1.0, True)}" fill="{INK}"/>')
    p.el(p.hand(ell(650, 340, 30, 30, 14), 0.6, True), None, True, 4)
    p.line([(650, 340), (650, 318)], 4, 0.2); p.line([(650, 340), (664, 340)], 4, 0.2)
    facade(p, 720, 1110, 340, 820, 3, 3, sign="CAFÉ", awning=True)
    p.line([(-10, 820), (W + 10, 824)], 7, 1.4)
    pave_floor(p, 830, H + 20, 12, light_from=1080)
    p.raw(grain())
    return p.svg()


def scatter_people(t, seed):
    """Silhouettes minuscules au fond qui s'écartent du passage, avec traits de choc."""
    p = Pen(seed)
    folks = [(170, 880, -1, "melon"), (320, 866, -1, None), (470, 884, 1, "canotier"), (760, 870, 1, None), (900, 890, 1, "melon"), (1010, 876, 1, None)]
    for k, (x, y, d, hat) in enumerate(folks):
        dx = d * 120 * ease(t * 1.4)
        jump = -abs(math.sin(t * 9 + k)) * 14
        passant(p, x + dx, y + jump, 140, (k + int(t * 10)) % 2, 0.0, hat)
        if t > 0.15:
            motion_lines(p, [((x + dx - d * 30, y - 130), (x + dx - d * 60, y - 150)), ((x + dx - d * 30, y - 90), (x + dx - d * 66, y - 90))], 3)
    return p.svg()


def charge_layer(t, seed):
    """Le rhinocéros cousu traverse de gauche à droite dans la poussière."""
    p = Pen(seed)
    x = -460 + 1900 * t
    g = 1070
    for k in range(3):
        dust(p, x - 420 - k * 140, g - 50 - k * 18, 150 - k * 22, 6, a=1.0 - k * 0.2)
    rhino(p, x, g, 1.25, 1, phase=t * 4)
    motion_lines(p, [((x - 420, g - 380), (x - 540, g - 380)), ((x - 410, g - 290), (x - 560, g - 290)), ((x - 390, g - 200), (x - 510, g - 200))], 7)
    return p.svg()


# ################################################################ ASSEMBLAGE
def plans():
    P = {f"r{k}": [] for k in range(1, 7)}
    # plan 1 (2,9 s, une fois) : la contagion jaune gagne la foule -> 23 images, les 3 dernières tiennent
    b1 = square_top_bg()
    n = 23
    for i, s in enumerate(once_seeds(n)):
        t = min(1.0, i / (n - 4))
        P["r1"].append([doc(b1, s, False, wob=4.5), doc(crowd_state(t, 1000 + i), s, True, (8, 10, 6, 0.32))])
    # plan 2 (2,2 s, une fois) : la file avance d'une place, les rhinocéros ressortent -> 18 images
    b2 = queue_bg()
    n = 18
    for i, s in enumerate(once_seeds(n)):
        t = i / (n - 1)
        P["r2"].append([doc(b2, s, False, wob=4.5), doc(queue_state(t, 2000 + i), s, True, (10, 12, 8, 0.32))])
    # plan 3 (1,9 s, une fois) : l'aiguille des minutes rejoint midi, DONG -> 15 images
    b3, b3d = clocher_bg(False), clocher_bg(True)
    n = 15
    for i, s in enumerate(once_seeds(n)):
        t = min(1.0, i / (n - 4))
        P["r3"].append([doc(b3d if t >= 1 else b3, s, False, wob=4.5), doc(clock_face(-36 * (1 - ease(t)), 3000 + i), s, True, (12, 16, 10, 0.34))])
    # plans 4 et 5 (boucle)
    b4, b5, sh5 = terrace_bg(), jean_bg(), jean_shadow()
    for i, s in enumerate(SEEDS[:4]):
        P["r4"].append([doc(b4, s, False, wob=4.5), doc(berenger_seated(i), s, True, (14, 18, 10, 0.36))])
        P["r5"].append([doc(b5, s, False, wob=4.5), doc(sh5, s, False, wob=4.5), doc(small_table(i), s, True, (10, 12, 8, 0.3)),
                        doc(jean_standing(i), s, True, (14, 18, 10, 0.36))])
    # plan 6 (1,7 s, une fois) : le rhinocéros traverse la place -> 14 images
    b6 = square_wide_bg()
    n = 14
    for i, s in enumerate(once_seeds(n)):
        t = i / (n - 1)
        P["r6"].append([doc(b6, s, False, wob=4.5), doc(scatter_people(t, 6000 + i), s, True, (6, 8, 6, 0.28)),
                        doc(charge_layer(t, 6100 + i), s, True, (16, 20, 12, 0.36))])
    return P


if __name__ == "__main__":
    draft = "--brouillon" in _args
    only = [a for a in _args if not a.startswith("--")]
    P = plans()
    if only:
        P = {k: v for k, v in P.items() if k in only}
    print(make_plans(P, "out", "img", draft=draft, book=BOOK))
