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


def rhino(p, x0, y0, s=1.0, flip=1, phase=0.0, eye=True, hat=False, horns=2, head_only=False):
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
    if head_only:
        return rhino_head(p, T, s, lw, eye, hat, horns)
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
    rhino_head(p, T, s, lw, eye, hat, horns)
    # pattes de devant
    leg(140, a, False)
    leg(-130, -a, False)


def rhino_head(p, T, s, lw, eye=True, hat=False, horns=2):
    """Tête du rhinocéros cousu (dans les coordonnées locales de rhino())."""
    da = f"{9 * s:.1f} {9 * s:.1f}"
    # tête
    p.el(p.hand(T(RH), 1.2 * s, True), YEL, True, lw * 1.1)
    p.line(T([(250, -280), (232, -200), (240, -110)]), lw * 0.5, 0.6, dash=da)         # couture de la joue
    p.el(p.hand(T(EAR), 0.8 * s, True), YEL, True, lw * 0.9)
    p.line(T([(198, -312), (202, -360)]), lw * 0.5, 0.5)
    p.el(p.hand(T(HORN), 0.6 * s, True), PAPER, True, lw)
    p.raw(f'<path d="{sm(T([(372, -200), (390, -260), (412, -306), (404, -244), (394, -168)]), n=3)}" fill="url(#dots2)"/>')
    if horns > 1:
        p.el(p.hand(T(HORN2), 0.5 * s, True), PAPER, True, lw * 0.8)
    p.line(T([(404, -116), (414, -110)]), lw * 0.8, 0.3)                                # narine
    p.line(T([(330, -96), (370, -88), (400, -94)]), lw * 0.5, 0.4)                       # bouche cousue
    p.line(T([(276, -214), (300, -226), (322, -220)]), lw * 0.6, 0.4)                    # paupière lourde
    if eye:   # œil-bouton cousu en croix
        ex, ey = T([(298, -200)])[0]
        p.raw(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="{12 * s:.1f}" fill="{INK}"/>')
        p.line([(ex - 6 * s, ey - 6 * s), (ex + 6 * s, ey + 6 * s)], 2.4 * s + 1, 0.2, ink=PAPER)
        p.line([(ex + 6 * s, ey - 6 * s), (ex - 6 * s, ey + 6 * s)], 2.4 * s + 1, 0.2, ink=PAPER)
    if hat:   # le chapeau melon du mari, resté sur la tête
        cr = [(200, -306), (206, -348), (236, -368), (272, -364), (292, -336), (292, -302)]
        p.raw(f'<path d="{p.hand(T(cr), 0.6 * s, True)}" fill="{INK}"/>')
        br = [(178, -302), (236, -314), (310, -306), (318, -290), (240, -294), (176, -288)]
        p.raw(f'<path d="{p.hand(T(br), 0.6 * s, True)}" fill="{INK}"/>')
        p.raw(f'<path d="{taper_d(T([(204, -316), (248, -320), (292, -316)]), 9 * s, "x")}" fill="{RED}"/>')


# ================================================================ PASSANTS (silhouettes noires, ou contaminées)
def passant(p, cx, by, h, pose=0, state=0.0, hat=None):
    """Silhouette de dos. state 0 = humain (noir, double rouge) ; 0 < state < 1 = bosse jaune au front ;
    state >= 1 = contaminé (jaune, double noir, corne). hat : None | 'melon' | 'canotier'."""
    u = h / 8.0
    if state >= 1:
        silhouette(p, cx, by, h * 1.04, pose, back=INK, ink=YEL)
        # la tête devient une tête de rhinocéros de profil : museau allongé, petite oreille, corne courbe sur le nez
        # (jamais une pointe droite au sommet du crâne : à cette taille, elle se lit comme un chapeau d'âne)
        d = 1 if int(by) % 2 == 0 else -1
        u2 = u * 1.04
        hx, hy = cx, by - 7.5 * u2
        def X(v):
            return hx + d * v * u2
        snout = ell(X(0.62), hy + 0.14 * u2, 0.74 * u2, 0.42 * u2, 12)
        horn = [(X(0.55), hy - 0.12 * u2), (X(0.78), hy - 0.58 * u2), (X(1.38), hy - 0.98 * u2), (X(1.12), hy - 0.42 * u2), (X(1.1), hy - 0.02 * u2)]
        p.raw(f'<path d="{sm(snout, n=3)}" fill="{YEL}"/><path d="{sm(horn, n=3)}" fill="{YEL}"/>')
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
    # ciel : deux nuages au trait, quelques oiseaux, une trame très légère (tout reste discret)
    for (cx, cy, w) in ((840, 150, 170), (300, 380, 120)):
        cl = [(cx - w, cy + 20), (cx - w * 0.7, cy - 14), (cx - w * 0.3, cy - 34), (cx + w * 0.2, cy - 24), (cx + w * 0.6, cy - 30), (cx + w, cy + 20)]
        p.raw(f'<path d="{p.hand(cl, 1.5)}" fill="none" stroke="{INK}" stroke-width="2.5" opacity="0.45" stroke-linecap="round"/>')
        p.raw(f'<path d="{sm(cl + [(cx + w * 0.8, cy + 24), (cx - w * 0.8, cy + 24)], n=4)}" fill="url(#dots1)" opacity="0.12"/>')
    for (bx, by, bs) in ((760, 300, 1.0), (810, 330, 0.8), (720, 350, 0.7), (960, 260, 0.6)):
        p.line([(bx - 14 * bs, by - 6 * bs), (bx, by), (bx + 14 * bs, by - 8 * bs)], 2.6, 0.4)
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
    w2 = wag * 0.5
    glove = rot([(552, 420), (590, 412), (604, 430), (598, 456), (560, 458)], hx, hy, w2)
    p.el(p.hand(glove, 0.5, True), None, True, 4)
    finger = rot([(596, 418), (660, 424), (664, 438), (600, 440)], hx, hy, w2)      # index tendu vers Bérenger
    p.el(p.hand(finger, 0.4, True), None, True, 4)
    thumb = rot([(574, 414), (586, 388), (598, 392), (592, 418)], hx, hy, w2)       # pouce levé
    p.el(p.hand(thumb, 0.4, True), None, True, 4)
    for j in range(2):   # doigts repliés
        p.line(rot([(566 + j * 4, 446 + j * 4), (594, 448 + j * 4)], hx, hy, w2), 2.5, 0.3)
    motion_lines(p, [((676, 410), (700, 396)), ((680, 446), (706, 456))], 3)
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


# ================================================================ FIGURES QUI GESTICULENT, TÊTES DE PROFIL (plans 10 à 31)
def grow(svg, g):
    """Épaissit un calque de silhouette : contour de g px sur les remplissages, traits des membres + g."""
    import re
    svg = re.sub(r'stroke-width="([0-9.]+)"', lambda m: 'stroke-width="%.1f"' % (float(m.group(1)) + g), svg)
    return re.sub(r'<path d="([^"]+)" fill="(#[0-9a-fA-F]+)"/>', lambda m: '<path d="%s" fill="%s" stroke="%s" stroke-width="%d" stroke-linejoin="round"/>' % (m.group(1), m.group(2), m.group(2), g), svg)


def figure(p, cx, by, h, arms=(15, 15), col=None, back=None, hat=None, apron=False, dress=False, tray=False, legs_apart=0.0, outline=False):
    """Personnage en pied, de face ou de dos, bras libres. arms = (angle bras gauche, angle bras droit) en degrés
    depuis la verticale vers le bas (0 = le long du corps, 90 = à l'horizontale, 160 = levé)."""
    col = col or INK
    u = h / 8.0
    def body(c, tr=""):
        o = f'<g{tr}>'
        head = ell(cx, by - 7.5 * u, 0.56 * u, 0.66 * u, 14)
        o += f'<path d="{sm(head, n=4)}" fill="{c}"/>'
        if dress:
            torso = [(cx - 0.4 * u, by - 6.9 * u), (cx + 0.4 * u, by - 6.9 * u), (cx + 0.95 * u, by - 6.4 * u), (cx + 0.75 * u, by - 4.6 * u),
                     (cx + 1.5 * u, by - 0.9 * u), (cx - 1.5 * u, by - 0.9 * u), (cx - 0.75 * u, by - 4.6 * u), (cx - 0.95 * u, by - 6.4 * u)]
        else:
            torso = [(cx - 0.32 * u, by - 6.9 * u), (cx + 0.32 * u, by - 6.9 * u), (cx + 1.05 * u, by - 6.55 * u), (cx + 0.98 * u, by - 5.2 * u),
                     (cx + 0.86 * u, by - 3.45 * u), (cx - 0.86 * u, by - 3.45 * u), (cx - 0.98 * u, by - 5.2 * u), (cx - 1.05 * u, by - 6.55 * u)]
        o += f'<path d="{p.hand(torso, 0.5, True)}" fill="{c}"/>'
        top = by - 0.9 * u if dress else by - 3.6 * u
        for sgn in (-1, 1):
            lg = [(cx + sgn * 0.42 * u, top), (cx + sgn * (0.5 + legs_apart) * u, by - 1.6 * u), (cx + sgn * (0.46 + legs_apart * 1.6) * u, by - 0.15 * u)]
            o += f'<path d="{sm(lg, False, n=4)}" fill="none" stroke="{c}" stroke-width="{0.6 * u:.1f}" stroke-linecap="round"/>'
            fx, fy = lg[-1]
            o += f'<path d="{sm(ell(fx, fy + 0.05 * u, 0.36 * u, 0.2 * u, 10), n=3)}" fill="{c}"/>'
        for sgn, ang in ((-1, arms[0]), (1, arms[1])):
            sx, sy = cx + sgn * 0.95 * u, by - 6.4 * u
            if ang == "head":   # coude écarté, main posée sur le front
                ex, ey = sx + sgn * 1.3 * u, sy - 0.6 * u
                hx, hy = cx + sgn * 0.25 * u, by - 7.85 * u
            else:
                a = math.radians(ang)
                ex, ey = sx + sgn * math.sin(a) * 1.5 * u, sy + math.cos(a) * 1.5 * u
                hx, hy = ex + sgn * math.sin(a * 1.08) * 1.4 * u, ey + math.cos(a * 1.08) * 1.4 * u
            o += f'<path d="{sm([(sx, sy), (ex, ey), (hx, hy)], False, n=4)}" fill="none" stroke="{c}" stroke-width="{0.44 * u:.1f}" stroke-linecap="round"/>'
            o += f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="{0.26 * u:.1f}" fill="{c}"/>'
        return o + '</g>'
    if outline:   # contour d'encre net (même épaisseur que les rhinocéros)
        p.raw(grow(body(INK), 9))
    if back:
        p.raw(body(back, f' transform="translate({-DX * 1.2},{-DY * 0.5})" filter="url(#spk)"'))
    p.raw(body(col))
    hx, hy = cx, by - 7.5 * u
    if hat == "melon":
        p.raw(f'<path d="{sm(ell(hx, hy - 0.45 * u, 0.62 * u, 0.42 * u, 12), n=3)}" fill="{INK}"/>')
        p.raw(f'<path d="{sm(ell(hx, hy - 0.2 * u, 0.95 * u, 0.16 * u, 12), n=3)}" fill="{INK}"/>')
    elif hat == "top":
        p.raw(f'<rect x="{hx - 0.5 * u:.1f}" y="{hy - 1.6 * u:.1f}" width="{1.0 * u:.1f}" height="{1.25 * u:.1f}" fill="{INK}"/>')
        p.raw(f'<rect x="{hx - 0.5 * u:.1f}" y="{hy - 0.62 * u:.1f}" width="{1.0 * u:.1f}" height="{0.2 * u:.1f}" fill="{RED}"/>')
        p.raw(f'<path d="{sm(ell(hx, hy - 0.36 * u, 0.95 * u, 0.15 * u, 12), n=3)}" fill="{INK}"/>')
    elif hat == "flowers":
        p.raw(f'<path d="{sm(ell(hx, hy - 0.4 * u, 1.05 * u, 0.32 * u, 12), n=3)}" fill="{INK}"/>')
        for k in range(4):
            fx = hx - 0.7 * u + k * 0.45 * u
            p.raw(f'<circle cx="{fx:.1f}" cy="{hy - 0.72 * u:.1f}" r="{0.2 * u:.1f}" fill="{RED}" stroke="{INK}" stroke-width="2"/>')
    elif hat == "beret":
        p.raw(f'<path d="{sm(ell(hx + 0.1 * u, hy - 0.5 * u, 0.75 * u, 0.3 * u, 12), n=3)}" fill="{INK}"/>')
    if apron:
        ap = [(cx - 0.7 * u, by - 5.6 * u), (cx + 0.7 * u, by - 5.6 * u), (cx + 0.85 * u, by - 2.6 * u), (cx - 0.85 * u, by - 2.6 * u)]
        p.el(p.hand(ap, 0.5, True), None, True, max(2, 0.12 * u))
    if tray:   # plateau tenu en l'air par la main droite
        a = math.radians(arms[1])
        sx, sy = cx + 0.95 * u, by - 6.4 * u
        ex, ey = sx + math.sin(a) * 1.5 * u, sy + math.cos(a) * 1.5 * u
        hx2, hy2 = ex + math.sin(a * 1.08) * 1.4 * u, ey + math.cos(a * 1.08) * 1.4 * u
        p.el(p.hand(ell(hx2, hy2 - 0.2 * u, 1.0 * u, 0.2 * u, 12), 0.4, True), "url(#dots1)", True, max(2, 0.12 * u))
        for k in (-1, 1):
            glass(p, hx2 + k * 0.4 * u, hy2 - 0.35 * u, u / 70, 0, 0.5)


def profile_head(p, x, y, s=1.0, flip=1, hat=None, moustache=False, beard=False, glasses=False, sneer=False, brow=0):
    """Tête d'homme de profil (tournée vers la droite si flip=1), centre du crâne en (x, y)."""
    T = lambda pts: [(x + flip * s * a, y + s * b) for a, b in pts]
    head = [(-48, -36), (-16, -52), (20, -46), (36, -20), (54, 2), (42, 12), (46, 22), (40, 36), (20, 48), (-16, 52), (-40, 28), (-50, -6)]
    p.el(p.hand(T(head), 0.6, True), None, True, 5 * s)
    p.raw(f'<path d="{sm(T([(-24, -36), (10, -36), (20, -6), (0, 36), (-22, 42), (-40, 4)]), n=3)}" fill="url(#dots1)" opacity="0.45"/>')
    p.line(T([(16, -14), (32, -14 + brow)]), 4 * s, 0.2)
    p.line(T([(10, -28), (36, -22 + brow)]), 4.5 * s, 0.2)
    p.line(T([(-22, -14), (-34, -10), (-36, 8), (-26, 16)]), 3.5 * s, 0.3)   # oreille ouverte
    if glasses:
        p.raw(f'<path d="{sm(T(ell(26, -14, 12, 10, 10)), n=3)}" fill="none" stroke="{INK}" stroke-width="{3 * s:.1f}"/>')
        p.line(T([(14, -14), (-24, -10)]), 2.5 * s, 0.2)
    if moustache:
        p.raw(f'<path d="{taper_d(T([(20, 20), (38, 16), (56, 12)]), 9 * s, "x")}" fill="{INK}"/>')
    if sneer:
        p.line(T([(24, 32), (38, 26), (44, 18)]), 4 * s, 0.2)
    if beard:
        bd = [(-30, 20), (0, 30), (40, 34), (50, 60), (30, 96), (0, 104), (-24, 80), (-36, 44)]
        p.el(p.hand(T(bd), 0.8, True), None, True, 4 * s)
        for k in range(6):
            p.line(T([(-14 + k * 9, 46 + (k % 2) * 8), (-10 + k * 9, 80 + (k % 3) * 6)]), 2.5 * s, 0.6)
    if hat == "top":
        p.raw(f'<path d="{p.hand(T([(-58, -44), (-50, -176), (26, -182), (36, -44)]), 0.8, True)}" fill="{INK}"/>')
        p.raw(f'<path d="{taper_d(T([(-54, -66), (-10, -70), (34, -66)]), 18 * s, "x")}" fill="{RED}"/>')
        p.raw(f'<path d="{p.hand(T([(-80, -36), (-20, -48), (50, -46), (68, -36), (50, -28), (-20, -32)]), 0.6, True)}" fill="{INK}"/>')
    elif hat == "canotier":
        p.raw(f'<path d="{p.hand(T([(-52, -44), (-48, -86), (30, -86), (34, -44)]), 0.6, True)}" fill="{PAPER}" stroke="{INK}" stroke-width="{4 * s:.1f}"/>')
        p.raw(f'<path d="{taper_d(T([(-50, -56), (-8, -58), (32, -56)]), 14 * s, "x")}" fill="{RED}"/>')
        p.raw(f'<path d="{p.hand(T([(-92, -40), (-10, -50), (72, -44), (76, -34), (-10, -38), (-92, -30)]), 0.6, True)}" fill="{PAPER}" stroke="{INK}" stroke-width="{4 * s:.1f}"/>')
        for k in range(5):
            p.line(T([(-44 + k * 16, -82), (-44 + k * 16, -48)]), 1.6 * s, 0.3)
    elif hat == "melon":
        p.raw(f'<path d="{p.hand(T([(-50, -40), (-44, -88), (-10, -104), (24, -94), (36, -40)]), 0.6, True)}" fill="{INK}"/>')
        p.raw(f'<path d="{p.hand(T([(-70, -36), (0, -46), (56, -40), (60, -30), (0, -34), (-70, -28)]), 0.6, True)}" fill="{INK}"/>')
    elif hat == "beret":
        p.raw(f'<path d="{p.hand(T([(-60, -34), (-40, -70), (10, -78), (44, -56), (40, -38)]), 0.6, True)}" fill="{INK}"/>')
        p.line(T([(-6, -78), (-2, -92)]), 4 * s, 0.2)


def coat_body(p, pts, lw=1.0):
    """Corps en aplat noir avec double rouge (humains)."""
    p.silhouette_fill(p.hand(pts, lw, True), back=RED)


# ################################################################ PLAN 7 : BRRRAOUM (muet, boucle)
def flat_red_bg():
    p = Pen(707)
    p.raw(paper_rect(RED))
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#dots1b)" opacity="0.5"/>')
    gouge_rows(p, -20, W + 20, 40, H, 64, 3, 5, seg=(60, 240), holes=(40, 160), col=PAPER)
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#papier)"/>')
    return p.svg()


def big_word(word, x, y, size, rot_, col=None, back=None, seed=1, family="Liberation Serif, serif"):
    """Onomatopée dessinée (calque décor) : lettres pleines + double décalé."""
    p = Pen(seed)
    back = back or PAPER
    p.raw(f'<g transform="translate(10,9)"><text x="{x}" y="{y}" text-anchor="middle" font-family="{family}" font-weight="700" font-size="{size}" fill="{back}" transform="rotate({rot_} {x} {y})">{word}</text></g>')
    p.raw(f'<text x="{x}" y="{y}" text-anchor="middle" font-family="{family}" font-weight="700" font-size="{size}" fill="{col or INK}" stroke="{INK}" stroke-width="3" transform="rotate({rot_} {x} {y})">{word}</text>')
    return p.svg()


def trembling_glasses(i):
    p = Pen(7000 + i)
    tl = [-6, 5, -3, 7][i % 4]
    p.el(p.hand([(120, 980), (960, 940), (970, 990), (130, 1030)], 1.2, True), "url(#dots2)", True, 6)
    for k, x in enumerate((300, 520, 760)):
        glass(p, x, 920 - k * 6, 1.6, tilt=tl * (1 if k % 2 else -1), level=0.55)
        motion_lines(p, [((x - 70, 800), (x - 96, 780)), ((x + 70, 800), (x + 96, 780))], 4)
    return p.svg()


# ################################################################ PLAN 8 : le deuxième rhinocéros, au ras du pavé (une fois)
def ground_close_bg():
    p = Pen(808)
    p.raw(paper_rect())
    # au fond, pieds de chaises et de guéridons de la terrasse
    p.raw(f'<path d="{poly([(-10, 0), (W + 10, 0), (W + 10, 560), (-10, 560)])}" fill="url(#hatch1)" opacity="0.35" filter="url(#spk)"/>')
    for x in (120, 330, 620, 880):
        p.line([(x, 260), (x - 10, 560)], 8, 0.8); p.line([(x + 60, 260), (x + 70, 560)], 8, 0.8)
        p.line([(x - 20, 380), (x + 80, 380)], 6, 0.6)
    p.line([(-10, 560), (W + 10, 566)], 7, 1.2)
    pave_floor(p, 572, H + 30, 9, light_from=1080)
    p.raw(grain())
    return p.svg()


def legs_pass(t, seed):
    p = Pen(seed)
    x = 1700 - 2600 * t
    for k in range(3):
        dust(p, x + 900 + k * 140, 1060 - k * 20, 170 - k * 20, 6, a=1 - k * 0.25)
    rhino(p, x, 1110, 3.4, -1, phase=t * 2.5)
    return p.svg()


# ################################################################ PLAN 9 : le chat, hors champ (une fois)
def cobbles_top_bg():
    p = Pen(909)
    p.raw(paper_rect())
    pave_floor(p, -20, H + 30, 18, light_from=1060)
    # une soucoupe tombée, un mégot : la vie de la place
    p.el(p.hand(ell(860, 300, 60, 26, 14), 0.8, True), "url(#dots2)", True, 4)
    p.line([(180, 1160), (230, 1150)], 7, 0.4)
    p.raw(grain())
    return p.svg()


def cat_shadow(t, seed):
    p = Pen(seed)
    # le chat (assis, de dos) : ombre noire sur le pavé
    cat = [(500, 860), (490, 760), (500, 700), (488, 640), (500, 600), (520, 626), (560, 626), (580, 600), (592, 640), (580, 700), (590, 760), (580, 860)]
    p.raw(f'<path d="{p.hand(cat, 1.0, True)}" fill="{INK}" opacity="0.85"/>')
    p.line([(580, 850), (650, 840), (680, 800)], 12, 0.6)
    # l'ombre de la patte qui descend : de plus en plus grande et sombre
    k = ease(t / 0.75)
    r = 120 + 320 * k
    op = 0.18 + 0.78 * k
    cx, cy = 540 + (1 - k) * 160, 760 - (1 - k) * 260
    foot = ell(cx, cy, r * 1.15, r * 0.7, 20)
    p.raw(f'<path d="{p.hand(foot, 3, True)}" fill="{INK}" opacity="{op:.2f}"/>')
    for j in range(3):   # ongles plats, collés au bord avant
        nx = cx - r * 0.55 + j * r * 0.55
        p.raw(f'<path d="{sm(ell(nx, cy + r * 0.66, r * 0.22, r * 0.09, 10), n=3)}" fill="{INK}" opacity="{op:.2f}"/>')
    return p.svg()


# ################################################################ PLAN 10 : une corne, ou deux ? (boucle)
def plate_bg():
    """Planche d'histoire naturelle épinglée sur le mur du café : deux rhinocéros, « une ? » « deux ? »."""
    p = Pen(1010)
    p.raw(paper_rect())
    brick_wall(p, -30, -10, W + 30, 700, 30, 0.3)
    sheet = [(120, 70), (960, 56), (972, 600), (110, 616)]
    p.el(p.hand(sheet, 1.4, True), None, True, 6)
    p.raw(f'<path d="{p.hand(sheet, 1.4, True)}" fill="url(#dots2)" opacity="0.18"/>')
    for (px_, py_) in ((150, 96), (930, 86)):
        p.raw(f'<circle cx="{px_}" cy="{py_}" r="10" fill="{RED}" stroke="{INK}" stroke-width="3"/>')
    p.text(540, 140, "RHINOCÉROS", 46, "Liberation Serif, serif", 700, anchor="middle", spacing=8)
    p.line([(300, 158), (780, 158)], 3, 0.6)
    rhino(p, 330, 470, 0.42, 1, phase=0.1, horns=1)
    rhino(p, 750, 470, 0.42, 1, phase=0.6, horns=2)
    p.text(340, 560, "une ?", 52, "Cardo, serif", 400, italic=True, anchor="middle")
    p.text(760, 560, "deux ?", 52, "Cardo, serif", 400, italic=True, anchor="middle")
    p.line([(540, 200), (540, 580)], 3, 1.0, dash="8 10")
    p.line([(-10, 700), (W + 10, 704)], 7, 1.2)
    pave_floor(p, 710, H + 20, 10, light_from=1060)
    p.raw(grain())
    return p.svg()


def arguers(i):
    p = Pen(10000 + i)
    A = [((140, 40), (30, 150), (150, 100)), ((60, 160), (140, 60), (40, 130)), ((120, 90), (60, 120), (160, 30)), ((160, 60), (100, 160), (90, 70))][i % 4]
    figure(p, 230, 1030, 360, A[0], back=RED, hat=None, apron=True)               # l'épicier
    figure(p, 540, 1010, 340, A[1], back=RED, hat="flowers", dress=True, tray=True)  # la serveuse
    figure(p, 850, 1036, 380, A[2], back=RED, hat="top")                          # Jean
    motion_lines(p, [((380, 600), (420, 570)), ((690, 590), (730, 560)), ((400, 680), (440, 680))], 4)
    return p.svg()


# ################################################################ PLAN 11 : le Logicien et le Vieux Monsieur (boucle)
def logician_bg():
    p = Pen(1111)
    p.raw(paper_rect())
    facade(p, -20, 1100, 120, 600, 5, 2)
    n = 9
    for k in range(n):
        x0 = -20 + k * 130
        st = [(x0, -10), (x0 + 130, -10), (x0 + 140, 70), (x0 + 10, 70)]
        p.el(p.hand(st, 0.8, True), RED if k % 2 == 0 else None, True, 3, offset=False)
    # l'ardoise du menu accrochée au mur, en petit (on la verra au plan suivant)
    sl = [(860, 330), (1010, 330), (1010, 500), (860, 500)]
    p.el(p.hand(sl, 0.8, True), "url(#hatch1)", True, 8)
    p.raw(f'<path d="{poly([(872, 342), (998, 342), (998, 488), (872, 488)])}" fill="{INK}"/>')
    for k in range(3):
        p.line([(890, 380 + k * 34), (970, 380 + k * 34)], 3, 1.5, ink=PAPER)
    p.line([(-10, 600), (W + 10, 604)], 7, 1.2)
    pave_floor(p, 610, H + 20, 10, light_from=1060)
    p.raw(grain())
    return p.svg()


def logician_pair(i):
    p = Pen(11000 + i)
    wag = [-10, 8, -2, 12][i % 4]
    cafe_table(p, 540, 700, 0.9)
    glass(p, 500, 690, 0.9, 0, 0.4)
    glass(p, 590, 690, 0.9, 3, 0.7)
    # le Vieux Monsieur, à gauche, tourné vers la droite, penché sur sa canne
    bistro_chair(p, 250, 1010, 0.95, 1)
    coat_body(p, [(170, 560), (290, 540), (340, 620), (350, 760), (300, 860), (200, 870), (170, 760), (160, 640)])
    p.raw(f'<path d="{taper_d([(300, 840), (420, 870), (440, 1000)], 54, "x")}" fill="{INK}"/>')
    p.raw(f'<path d="{taper_d([(280, 600), (380, 690), (410, 780)], 40, "x")}" fill="{INK}"/>')
    p.line([(420, 770), (430, 1004)], 8, 0.4)
    p.line([(402, 776), (430, 760), (446, 778)], 9, 0.4)
    profile_head(p, 285, 470, 1.35, 1, hat="melon", beard=True, brow=4)
    # le Logicien, à droite, tourné vers la gauche, index levé
    bistro_chair(p, 840, 1010, 0.95, -1)
    coat_body(p, [(800, 560), (900, 550), (930, 640), (920, 860), (820, 870), (770, 760), (760, 640)])
    p.raw(f'<path d="{taper_d([(800, 840), (680, 860), (660, 1000)], 54, "x")}" fill="{INK}"/>')
    p.raw(f'<path d="{taper_d([(800, 600), (720, 560), (690, 470)], 40, "x")}" fill="{INK}"/>')
    hx, hy = 686, 454
    fing = rot([(676, 470), (680, 400), (694, 398), (698, 468)], hx, hy, wag)
    p.el(p.hand(fing, 0.4, True), None, True, 4)
    p.el(p.hand(rot(ell(686, 474, 22, 18, 10), hx, hy, wag), 0.4, True), None, True, 4)
    profile_head(p, 845, 470, 1.35, -1, hat="canotier", moustache=True, glasses=True, brow=-4)
    return p.svg()


# ################################################################ PLAN 12 : l'ardoise (texte qui s'écrit)
CHALK = ["Tous les chats", "sont mortels.", "Socrate", "est mortel."]


def slate_bg(lines, seed=1212):
    p = Pen(seed)
    p.raw(paper_rect())
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#hatch1)" opacity="0.6" filter="url(#spk)"/>')
    fr = [(60, 80), (1020, 70), (1030, 1240), (50, 1250)]
    p.el(p.hand(fr, 1.2, True), RED, True, 8)
    inner = [(110, 130), (970, 122), (978, 1188), (102, 1196)]
    p.raw(f'<path d="{p.hand(inner, 1.0, True)}" fill="{INK}"/>')
    # traces d'effacement à la craie
    for k in range(9):
        y = p.R.uniform(180, 1150)
        p.raw(f'<path d="{taper_d([(p.R.uniform(140, 400), y), (p.R.uniform(500, 940), y + p.R.uniform(-30, 30))], p.R.uniform(10, 40), "mid")}" fill="{PAPER}" opacity="0.08"/>')
    ys = [330, 450, 690, 810]
    for k, txt in enumerate(lines):
        p.text(150 + (k % 2) * 60, ys[k], txt, 92, "Cardo, serif", 400, italic=True, fill=PAPER, rotate=-2)
    if len(lines) >= 2:
        p.line([(160, 530), (600, 520)], 4, 1.5, ink=PAPER)
    p.raw(grain())
    return p.svg()


def chalk_piece(i):
    p = Pen(12000 + i)
    ch = rot([(700, 1110), (800, 1100), (804, 1124), (704, 1134)], 750, 1118, [0, 2, -1, 1][i % 4])
    p.el(p.hand(ch, 0.4, True), None, True, 4)
    sp = [(820, 1090), (950, 1084), (954, 1140), (824, 1146)]
    p.el(p.hand(sp, 0.6, True), RED, True, 4)
    return p.svg()


# ################################################################ PLAN 13 : Socrate est un chat (boucle)
def niche_bg():
    p = Pen(1313)
    p.raw(paper_rect())
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#hatch1)" opacity="0.45" filter="url(#spk)"/>')
    arch = [(200, 1100), (200, 420), (260, 260), (400, 170), (540, 150), (680, 170), (820, 260), (880, 420), (880, 1100)]
    p.el(p.hand(arch, 1.2, True), None, True, 7)
    p.raw(f'<path d="{p.hand(arch, 1.2, True)}" fill="url(#dots1)" opacity="0.35"/>')
    for x in (150, 930):   # colonnes cannelées
        col = [(x - 40, 1120), (x - 34, 200), (x + 34, 200), (x + 40, 1120)]
        p.el(p.hand(col, 0.8, True), None, True, 5)
        for k in range(-2, 3):
            p.line([(x + k * 12, 220), (x + k * 13, 1100)], 2.4, 0.8)
        p.el(p.hand([(x - 56, 200), (x + 56, 200), (x + 50, 170), (x - 50, 170)], 0.6, True), None, True, 4)
    p.line([(-10, 1120), (W + 10, 1124)], 7, 1.0)
    pave_floor(p, 1130, H + 20, 5, light_from=1130, col_dots=False)
    p.raw(grain())
    return p.svg()


def socrates_bust(i):
    """Buste de marbre de Socrate de profil (tourné vers la droite) : crâne chauve, gros nez camus, barbe de boucles, oreilles et moustaches de chat."""
    p = Pen(13000 + i)
    tw = [0, 3, -2, 4][i % 4]
    # socle gravé
    pl = [(330, 1100), (750, 1100), (720, 960), (360, 960)]
    p.el(p.hand(pl, 0.8, True), "url(#dots2)", True, 6)
    p.el(p.hand([(300, 1100), (780, 1100), (780, 1140), (300, 1140)], 0.6, True), None, True, 5)
    p.text(540, 1046, "SOCRATE", 52, "Liberation Serif, serif", 700, anchor="middle", spacing=10)
    # épaules drapées (courbes douces) et plis de la toge
    sh = [(300, 960), (330, 850), (410, 780), (540, 750), (670, 780), (750, 850), (780, 960)]
    p.raw(f'<path d="{sm(sh, n=4)}" fill="{PAPER}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>')
    for k in range(4):
        p.line([(410 + k * 80, 800 + abs(k - 1.5) * 12), (390 + k * 90, 950)], 3, 1.2)
    # cou
    p.el(p.hand([(480, 780), (610, 780), (600, 660), (490, 660)], 0.6, True), None, True, 5)
    # tête de profil, tout en courbes : crâne rond, front, gros nez camus, lèvre, menton
    hd = [(420, 560), (410, 450), (460, 360), (560, 320), (655, 345), (705, 410), (715, 470), (748, 505), (752, 540), (728, 560),
          (734, 590), (712, 615), (650, 690), (560, 700), (470, 650)]
    p.raw(f'<path d="{sm(hd, n=4)}" fill="{PAPER}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>')
    p.raw(f'<path d="{sm([(430, 560), (440, 430), (520, 350), (560, 400), (500, 520)], n=3)}" fill="url(#dots1)" opacity="0.28"/>')
    # sourcil lourd, œil, pommette
    p.line([(618, 438), (668, 424), (700, 436)], 8, 0.3)
    p.raw(f'<path d="{sm(ell(662, 462, 17, 10, 10), n=3)}" fill="{INK}"/>')
    p.line([(610, 500), (640, 520), (680, 524)], 3, 0.3)
    # nez de chat (rouge) au bout du nez camus et bouche en « w »
    p.raw(f'<path d="{sm([(738, 512), (760, 522), (752, 540), (734, 534)], n=3)}" fill="{RED}" stroke="{INK}" stroke-width="3"/>')
    p.raw(f'<path d="{sm([(716, 580), (702, 592), (684, 582)], False, n=3)}" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
    # oreilles de chat en courbes, dedans rouge
    for (bx, tip, lean) in ((490, (470, 214), -1), (610, (628, 204), 1)):
        ear = [(bx - 52, 350), (bx - 30, 270), tip, (bx + 30, 270), (bx + 56, 342)]
        p.raw(f'<path d="{sm(ear, n=3)}" fill="{PAPER}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>')
        inner = [(bx - 28, 340), (bx - 14, 285), (tip[0] + 2, tip[1] + 46), (bx + 18, 288), (bx + 30, 336)]
        p.raw(f'<path d="{sm(inner, n=3)}" fill="{RED}" filter="url(#spk)"/>')
    # grande barbe en boucles : des cercles qui se chevauchent, seul le contour extérieur reste tracé
    rr = random.Random(1313)
    bp = [(530, 650), (590, 668), (655, 650), (698, 640), (708, 700), (690, 770), (636, 830), (560, 852), (500, 806), (474, 735), (490, 676)]
    cs = []
    for (bx_, by_) in bp:
        cs.append((bx_, by_, rr.uniform(40, 52)))
    for (bx_, by_) in ((580, 720), (630, 740), (540, 750)):
        cs.append((bx_, by_, 44))
    for (cx_, cy_, r_) in cs:
        p.raw(f'<path d="{sm(ell(cx_, cy_, r_, r_, 12), n=3)}" fill="{PAPER}" stroke="{INK}" stroke-width="7"/>')
    p.raw(f'<path d="{sm(bp, n=3)}" fill="{PAPER}"/>')
    for (cx_, cy_, r_) in cs:
        p.raw(f'<path d="{sm(ell(cx_, cy_, r_ - 3.5, r_ - 3.5, 12), n=3)}" fill="{PAPER}"/>')
    for (cx_, cy_, r_) in [c for j, c in enumerate(cs[:11]) if j in (1, 2, 4, 5, 7, 8)]:   # une boucle tracée sur les plus grosses
        arc = [(cx_ + math.cos(a_) * r_ * 0.5 * (1 - a_ / 11), cy_ + math.sin(a_) * r_ * 0.5 * (1 - a_ / 11)) for a_ in [k * 0.8 for k in range(8)]]
        p.raw(f'<path d="{sm(arc, False, n=3)}" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>')
    p.raw(f'<path d="{sm([(520, 700), (600, 640), (680, 690), (640, 800), (540, 820)], n=3)}" fill="url(#dots1)" opacity="0.22"/>')
    # moustaches de chat (qui frémissent), de part et d'autre du museau
    for k in range(3):
        p.line([(732, 564 + k * 11), (800, 546 + k * 28), (860, 540 + k * 34 + tw)], 3, 0.5)
    return p.svg()


# ################################################################ PLAN 14 : Botard ricane, le journal (boucle, sous-titres en haut)
def office_bg():
    p = Pen(1414)
    p.raw(paper_rect())
    # étagères de codes
    for r_ in range(3):
        y = 120 + r_ * 210
        p.line([(560, y + 180), (1100, y + 180)], 8, 0.8)
        x = 580
        while x < 1060:
            w = p.R.uniform(30, 52)
            bk = [(x, y + 180), (x, y + p.R.uniform(30, 60)), (x + w, y + 40), (x + w, y + 180)]
            p.el(p.hand(bk, 0.6, True), RED if p.R.random() < 0.5 else "url(#hatch1)", True, 3)
            if p.R.random() < 0.4:
                p.text(x + w / 2 + 6, y + 150, "CODE", 14, "Liberation Sans, sans-serif", 700, anchor="middle", rotate=-90)
            x += w + 4
    # fenêtre et haut de la rampe d'escalier (on la reverra)
    win = [(80, 120), (440, 120), (440, 560), (80, 560)]
    p.el(p.hand(win, 1.0, True), "url(#dots2)", True, 7)
    p.line([(260, 120), (260, 560)], 9, 0.6); p.line([(80, 340), (440, 340)], 9, 0.6)
    p.line([(-10, 760), (W + 10, 764)], 7, 1.2)
    p.raw(f'<path d="{poly([(-10, 764), (W + 10, 764), (W + 10, H), (-10, H)])}" fill="url(#hatch1)" opacity="0.25"/>')
    p.raw(grain())
    return p.svg()


def botard(i):
    p = Pen(14000 + i)
    coat_body(p, [(260, 560), (400, 540), (470, 620), (500, 1000), (220, 1010), (230, 720)])
    profile_head(p, 380, 450, 1.6, 1, hat="beret", glasses=True, sneer=True, brow=[0, -4, 2, -2][i % 4])
    p.raw(f'<path d="{taper_d([(420, 620), (560, 760), (620, 900)], 46, "x")}" fill="{INK}"/>')
    # le journal roulé serré dans son poing
    roll = [(560, 930), (800, 790), (840, 850), (610, 995)]
    p.el(p.hand(roll, 0.8, True), PAPER, True, 6)
    for k in range(4):
        t_ = 0.18 + k * 0.2
        p.line([(560 + 250 * t_ + 12, 930 - 140 * t_ + 24), (610 + 230 * t_ + 12, 995 - 145 * t_ - 22)], 3, 0.6)
    p.el(p.hand(ell(700, 905, 52, 40, 12), 0.8, True), "url(#dots1)", True, 5)
    # « Ha ! » du ricanement (dans le sticker : petites lettres, pas de bande)
    motion_lines(p, [((500, 470), (540, 450)), ((506, 510), (552, 512))], 4)
    return p.svg()


def newspaper_close(i):
    """Plan 14 (2e image) : gros plan sur le journal que Botard secoue sous le nez de Bérenger (calque décor)."""
    p = Pen(14600 + i)
    sh = [-6, 4, -2, 6][i % 4]
    p.raw(paper_rect())
    pg = [(-20, -20), (W + 20, -20 + sh), (W + 20, H + 20), (-20, H + 20 - sh)]
    p.raw(f'<path d="{p.hand(pg, 3.0, True)}" fill="url(#dots2)" opacity="0.12"/>')
    p.text(540, 140, "LE PETIT PROVINCIAL", 66, "Liberation Serif, serif", 700, anchor="middle", rotate=-0.8)
    p.line([(70, 172), (1010, 166)], 6, 0.8)
    p.line([(70, 186), (1010, 180)], 2.5, 0.8)
    p.text(540, 320, "UN RHINOCÉROS ?", 96, "Liberation Sans, sans-serif", 700, anchor="middle", rotate=-1.2)
    p.text(540, 440, "ALLONS DONC !", 96, "Liberation Sans, sans-serif", 700, anchor="middle", rotate=-1.2)
    # la « photo » du rhinocéros, barrée d'un tampon rouge
    box = [(90, 520), (520, 515), (525, 900), (92, 905)]
    p.el(p.hand(box, 0.8, True), "url(#dots1)", True, 6)
    head_at(p, 335, 665, 0.62, 1)
    p.raw(f'<g transform="rotate(-10 310 820)"><rect x="120" y="775" width="380" height="84" fill="{PAPER}" fill-opacity="0.85" stroke="{RED}" stroke-width="8"/>'
          f'<text x="310" y="840" text-anchor="middle" font-family="Liberation Sans, sans-serif" font-weight="700" font-size="54" fill="{RED}" letter-spacing="4">INVENTION</text></g>')
    for c in range(2):   # colonnes de texte
        for r_ in range(12):
            x0 = 570 + c * 230
            p.line([(x0, 530 + r_ * 31), (x0 + 200 - (r_ % 3) * 36, 528 + r_ * 31)], 3, 0.8)
    for r_ in range(3):   # le bas reste léger (sous-titres)
        p.line([(90, 960 + r_ * 40), (990 - r_ * 90, 956 + r_ * 40)], 2.5, 0.8)
    for k in range(2):   # plis du papier froissé, discrets
        x = 300 + k * 480 + p.R.uniform(-30, 30)
        p.line([(x, 940), (x + 20, 1010)], 2.0, 2.0)
    for x in (40, 1040):   # les mains de Botard, aux bords
        p.el(p.hand(ell(x, 1180, 62, 46, 12), 0.8, True), "url(#dots1)", True, 5)
    return p.svg()


def newspaper(i):
    """Le journal froissé dans les mains de Botard (calque décor, en bas du cadre)."""
    p = Pen(14500 + i)
    sh = [-6, 4, -2, 6][i % 4]
    pg = [(120, 900 + sh), (980, 880 - sh), (1000, 1340), (100, 1350)]
    p.el(p.hand(pg, 4.0, True), None, True, 6)
    p.raw(f'<path d="{p.hand(pg, 4.0, True)}" fill="url(#dots2)" opacity="0.15"/>')
    p.text(550, 980, "LE PETIT PROVINCIAL", 54, "Liberation Serif, serif", 700, anchor="middle", rotate=-1)
    p.line([(150, 1000), (950, 990)], 4, 0.8)
    p.text(330, 1060, "CHIENS ÉCRASÉS", 34, "Liberation Sans, sans-serif", 700, anchor="middle", rotate=-1)
    for c in range(3):
        for r_ in range(7):
            x0 = 160 + c * 280
            p.line([(x0, 1100 + r_ * 30), (x0 + 230 - (r_ % 3) * 30, 1098 + r_ * 30)], 3, 0.8)
    for k in range(4):   # plis du papier froissé
        x = p.R.uniform(200, 900)
        p.line([(x, 900), (x + p.R.uniform(-60, 60), 1340)], 2.5, 3.0)
    for x in (120, 1000):   # les mains
        p.el(p.hand(ell(x, 1010, 46, 36, 12), 0.8, True), "url(#dots1)", True, 5)
    return p.svg()


# ################################################################ PLAN 15 : l'escalier défoncé, vu d'en haut (une fois)
def stairs_top(t, seed):
    p = Pen(seed)
    p.raw(paper_rect())
    top, bot = 120, 1180
    # murs de la cage d'escalier, de part et d'autre (papier peint, plinthe, ombre)
    lw_ = [(-20, -20), (280, top), (82, bot), (-20, H + 20)]
    rw_ = mirror(lw_)
    for wpts, op in ((lw_, 0.75), (rw_, 0.6)):
        p.raw(f'<path d="{poly(wpts)}" fill="{PAPER}"/>')
        p.raw(f'<path d="{poly(wpts)}" fill="url(#wall)" opacity="0.7"/>')
        p.raw(f'<path d="{poly(wpts)}" fill="url(#hatch1)" opacity="0.35" filter="url(#spk)"/>')
    for sgn in (-1, 1):   # limons : la tranche sombre de l'escalier contre le mur
        lim = [(540 + sgn * 260, top), (540 + sgn * 284, top), (540 + sgn * 482, bot), (540 + sgn * 458, bot)]
        p.raw(f'<path d="{p.hand(lim, 0.8, True)}" fill="{INK}"/>')
    # palier du haut, porte du bureau
    land = [(250, 20), (830, 20), (800, top), (280, top)]
    p.el(p.hand(land, 1.0, True), "url(#dots1)", True, 5)
    p.raw(f'<path d="{poly([(440, -20), (640, -20), (640, 40), (440, 40)])}" fill="{INK}"/>')
    # marches vues d'en haut, en perspective vers le bas
    n = 9
    for k in range(n):
        y0 = top + (bot - top) * k / n
        y1 = top + (bot - top) * (k + 1) / n
        w0, w1 = 260 + k * 22, 260 + (k + 1) * 22
        st = [(540 - w0, y0), (540 + w0, y0), (540 + w1, y1), (540 - w1, y1)]
        p.el(p.hand(st, 1.0, True), "url(#hatch1)" if k % 2 else None, True, 5)
        p.line([(540 - w1, y1 - 14), (540 + w1, y1 - 14)], 3, 0.8)
    p.line([(300, 100), (110, 1220)], 12, 1.0)   # rampe, fixée au limon
    for k in range(8):
        y = 160 + k * 130
        x = 300 - (y - 100) * 0.17
        p.line([(x, y), (x + 34, y + 14)], 5, 0.6)
    # fissures qui partent du centre, puis le trou et la corne
    k = ease(t / 0.85)
    cx, cy = 560, 700
    rr = random.Random(1515)
    for j in range(9):
        a = rr.uniform(0, 2 * math.pi)
        L = 60 + 320 * k * rr.uniform(0.6, 1.0)
        pts = [(cx, cy)]
        for m in range(1, 5):
            pts.append((cx + math.cos(a) * L * m / 4 + rr.uniform(-14, 14), cy + math.sin(a) * L * m / 4 * 0.8 + rr.uniform(-14, 14)))
        if t > 0.08:
            p.line(pts, 4 + 3 * k, 0.6)
    if t > 0.35:
        hk = ease((t - 0.35) / 0.5)
        hole = ell(cx, cy, 70 + 150 * hk, 50 + 100 * hk, 14)
        p.raw(f'<path d="{p.hand(hole, 6, True)}" fill="{INK}"/>')
        for j in range(7):   # éclats de bois soulevés autour du trou
            a = j * 2 * math.pi / 7 + 0.3
            ex, ey = cx + math.cos(a) * (90 + 170 * hk), cy + math.sin(a) * (70 + 120 * hk)
            sp = [(ex - 30, ey), (ex + 30, ey - 10), (ex + 20, ey + 16)]
            p.el(p.hand(rot(sp, ex, ey, j * 40), 0.6, True), RED, True, 4)
        horn = [(cx - 60 * hk, cy + 30), (cx - 30 * hk, cy - 140 * hk), (cx + 10, cy - 260 * hk), (cx + 30 * hk, cy - 120 * hk), (cx + 60 * hk, cy + 30)]
        p.el(p.hand(horn, 0.8, True), PAPER, True, 7)
        p.raw(f'<path d="{sm([(cx + 6, cy + 20), (cx + 14, cy - 200 * hk), (cx + 50 * hk, cy + 20)], n=3)}" fill="url(#dots2)"/>')
        p.el(p.hand(ell(cx, cy + 50, 120 * hk + 10, 40 * hk + 6, 12), 1.0, True), YEL, True, 5)
    p.raw(grain())
    return p.svg()


# ################################################################ PLAN 16 : CRAC (muet, boucle)
def flat_black_bg():
    p = Pen(1616)
    p.raw(paper_rect(INK))
    gouge_rows(p, -20, W + 20, 40, H, 54, 3, 6, seg=(60, 260), holes=(30, 140))
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#papier)" opacity="0.6"/>')
    return p.svg()


def splinters(i):
    p = Pen(16000 + i)
    rr = random.Random(161)
    for j in range(14):
        a = rr.uniform(0, 2 * math.pi)
        d = rr.uniform(220, 520) + i * 10
        x, y = 540 + math.cos(a) * d, 640 + math.sin(a) * d * 0.9
        sp = [(x - 50, y), (x + 50, y - 12), (x + 40, y + 16), (x - 40, y + 14)]
        p.el(p.hand(rot(sp, x, y, math.degrees(a) + i * 8), 0.6, True), RED, True, 4)
    return p.svg()


# ################################################################ PLAN 17 : Madame Bœuf reconnaît son mari (boucle)
def broken_stairs_bg():
    p = Pen(1717)
    p.raw(paper_rect())
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#wall)" opacity="0.6"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#hatch1)" opacity="0.28" filter="url(#spk)"/>')
    # cimaise et lambris
    p.line([(-10, 520), (W + 10, 524)], 5, 1.0)
    # porte vitrée des éditions juridiques, en haut à droite
    dr = [(640, 150), (900, 150), (900, 600), (640, 600)]
    p.el(p.hand(dr, 1.0, True), "url(#hatch1)", True, 7)
    gl = [(670, 180), (870, 180), (870, 400), (670, 400)]
    p.el(p.hand(gl, 0.8, True), "url(#dots2)", True, 4)
    p.text(770, 270, "ÉDITIONS", 30, "Liberation Serif, serif", 700, anchor="middle", spacing=3)
    p.text(770, 314, "JURIDIQUES", 30, "Liberation Serif, serif", 700, anchor="middle", spacing=3)
    p.raw(f'<circle cx="868" cy="470" r="11" fill="{RED}" stroke="{INK}" stroke-width="3"/>')
    # portemanteau avec un chapeau et un parapluie
    p.line([(990, 140), (990, 560)], 8, 0.8)
    for sgn in (-1, 1):
        p.line([(990, 170), (990 + sgn * 46, 150)], 6, 0.4)
    p.raw(f'<path d="{p.hand([(950, 150), (956, 112), (994, 100), (1022, 120), (1026, 150)], 0.6, True)}" fill="{INK}"/>')
    p.line([(1030, 180), (1040, 420), (1020, 440)], 6, 0.6)
    p.el(p.hand([(1010, 200), (1060, 200), (1046, 380), (1024, 380)], 0.6, True), RED, True, 4)
    # applique murale et cadre « SILENCE » au-dessus du palier
    p.el(p.hand([(300, 120), (360, 120), (380, 190), (280, 190)], 0.6, True), "url(#dots2)", True, 4)
    p.line([(330, 120), (330, 80), (300, 70)], 5, 0.4)
    fr = [(80, 230), (330, 230), (330, 400), (80, 400)]
    p.el(p.hand(fr, 0.8, True), None, True, 6)
    p.text(205, 330, "SILENCE", 36, "Liberation Sans, sans-serif", 700, anchor="middle", spacing=3)
    p.line([(110, 360), (300, 360)], 3, 0.6)
    # palier en haut à gauche
    land = [(-20, 600), (470, 600), (470, 650), (-20, 650)]
    p.el(p.hand(land, 1.0, True), "url(#hatch1)", True, 6)
    p.raw(f'<path d="{poly([(-20, 650), (470, 650), (470, 760), (-20, 760)])}" fill="{INK}"/>')
    # morceaux de marches qui pendent, puis le vide
    for k in range(3):
        x0, y0 = 470 + k * 70, 650 + k * 60
        st = [(x0, y0), (x0 + 70, y0), (x0 + 70, y0 + 60), (x0, y0 + 60)]
        p.el(p.hand(rot(st, x0, y0, 10 + k * 12), 1.0, True), None, True, 5)
    for k in range(4):   # bas de l'escalier
        x0, y0 = 760 + k * 80, 1000 + k * 0
        p.line([(x0, 1000), (x0 + 60, 960 - k * 10)], 6, 1.2)
    p.line([(-10, 1060), (W + 10, 1064)], 7, 1.0)
    p.raw(f'<path d="{poly([(-10, 1064), (W + 10, 1064), (W + 10, H), (-10, H)])}" fill="{PAPER}"/>')
    for r_ in range(4):   # carrelage du rez-de-chaussée, en damier léger
        for c in range(12):
            if (r_ + c) % 2 == 0:
                x0, y0 = c * 92 - (r_ % 2) * 20, 1070 + r_ * 74
                t_ = [(x0, y0), (x0 + 90, y0), (x0 + 96, y0 + 72), (x0 + 6, y0 + 72)]
                p.raw(f'<path d="{p.hand(t_, 0.8, True)}" fill="url(#dots1)" opacity="{0.45 if r_ < 2 else 0.25}"/>')
    # balustres restés debout sur les marches cassées
    for k in range(3):
        x0, y0 = 480 + k * 70, 640 + k * 60
        p.line([(x0 + 30, y0), (x0 + 36, y0 - 120)], 6, 0.6)
    p.line([(470, 520), (700, 680)], 9, 0.8)
    for k in range(10):   # gravats
        x, y = p.R.uniform(500, 1050), p.R.uniform(1080, 1220)
        p.el(p.hand(rot([(x - 26, y), (x + 26, y - 6), (x + 18, y + 12)], x, y, p.R.uniform(0, 180)), 0.4, True), RED, True, 3)
    p.raw(grain())
    return p.svg()


def mme_boeuf(i):
    p = Pen(17000 + i)
    arms = [(150, 150), (160, 140), (145, 155), (155, 150)][i % 4]
    figure(p, 260, 600, 440, arms, hat="flowers", dress=True, outline=True)
    # le foulard qui vire au jaune
    u = 440 / 8
    sc = [(260 - 0.7 * u, 600 - 6.95 * u), (260 + 0.7 * u, 600 - 6.95 * u), (260 + 1.1 * u + i * 3, 600 - 6.0 * u), (260 + 0.4 * u, 600 - 6.4 * u)]
    p.el(p.hand(sc, 0.6, True), YEL, True, 4)
    return p.svg()


def husband(i):
    p = Pen(17500 + i)
    rhino(p, 800, 1060, 0.78, -1, phase=0.05 * i, hat=True)
    return p.svg()


# ################################################################ PLAN 18 : elle saute sur son dos (une fois)
def leap(t, seed):
    p = Pen(seed)
    rhino(p, 720, 1080, 0.85, -1, phase=0.0, hat=True)
    x = 260 + (640 - 260) * t
    y = 600 + (740 - 600) * t - math.sin(t * math.pi) * 260
    st = 1.0 if t > 0.55 else 0.0
    if st >= 1:
        u = 50
        hx, hy = x, y - 7.5 * u
        horn = [(hx - 0.3 * u, hy - 0.2 * u), (hx - 0.2 * u, hy - 0.75 * u), (hx - 0.02 * u, hy - 1.15 * u), (hx + 0.32 * u, hy - 1.45 * u),
                (hx + 0.26 * u, hy - 1.0 * u), (hx + 0.28 * u, hy - 0.6 * u), (hx + 0.34 * u, hy - 0.2 * u)]
        hd = sm(horn, n=3)
        p.raw(f'<path d="{hd}" fill="{YEL}" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>')
        figure(p, x, y, 400, (165, 165), col=YEL, hat="flowers", dress=True, legs_apart=0.4, outline=True)
        p.raw(f'<path d="{hd}" fill="{YEL}"/>')
    else:
        figure(p, x, y, 400, (165, 165), hat="flowers", dress=True, legs_apart=0.4, outline=True)
    if 0.1 < t < 0.9:
        motion_lines(p, [((x - 160, y - 200), (x - 230, y - 160)), ((x - 170, y - 120), (x - 250, y - 90))], 5)
    return p.svg()


# ################################################################ PLAN 19 : Bérenger court chez Jean (une fois)
def street_bg():
    p = Pen(1919)
    p.raw(paper_rect())
    vx, vy = 540, 560
    # façades fuyantes de part et d'autre
    for side in (-1, 1):
        x_near = 540 + side * 620
        x_far = 540 + side * 70
        fac = [(x_near, -40), (x_far, vy - 140), (x_far, vy + 40), (x_near, 1080)]
        p.raw(f'<path d="{poly(fac)}" fill="url(#hatch1)" opacity="0.55" filter="url(#spk)"/>')
        p.el(p.hand(fac, 1.4, True), None, True, 6, base=False)
        for k in range(7):
            f0, f1 = k / 7, (k + 0.6) / 7
            def at(f, yy):
                x = x_near + (x_far - x_near) * f
                ytop = -40 + (vy - 140 + 40) * f
                ybot = 1080 + (vy + 40 - 1080) * f
                return x, ytop + (ybot - ytop) * yy
            for (a, b) in ((0.15, 0.32), (0.45, 0.62)):
                win = [at(f0, a), at(f1, a), at(f1, b), at(f0, b)]
                p.raw(f'<path d="{p.hand(win, 0.8, True)}" fill="{INK}"/>')
    # pavés qui convergent
    for k in range(-9, 10):
        p.line([(vx + k * 8, vy + 40), (vx + k * 150, H + 20)], 2, 1.2)
    y, g = vy + 60, 10
    while y < H:
        p.raw(f'<path d="{p.hand([(-10, y), (W + 10, y)], 1.2)}" fill="none" stroke="{INK}" stroke-width="2" opacity="{0.4 if y > 1060 else 0.7}"/>')
        g *= 1.22
        y += g
    p.raw(grain())
    return p.svg()


def runner(t, seed):
    p = Pen(seed)
    k = ease(t)
    by = 1040 - (1040 - 640) * k
    h = 300 - 220 * k
    figure(p, 560 - 20 * k, by, h, (60, 30) if int(t * 12) % 2 else (30, 60), back=RED, hat="melon", legs_apart=0.35 if int(t * 12) % 2 else 0.05)
    if k < 0.8:
        motion_lines(p, [((560 - h * 0.4, by - h * 0.6), (560 - h * 0.6, by - h * 0.5)), ((560 + h * 0.4, by - h * 0.6), (560 + h * 0.6, by - h * 0.5))], 3)
    return p.svg()


# ################################################################ PLAN 20 : la bosse au front de Jean (une fois)
def bedroom_bg():
    p = Pen(2020)
    p.raw(paper_rect())
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#wall)" opacity="0.6"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#hatch1)" opacity="0.25" filter="url(#spk)"/>')
    hb = [(-20, 380), (300, 320), (320, 1000), (-20, 1000)]
    p.el(p.hand(hb, 1.0, True), RED, True, 7)
    for k in range(4):
        p.line([(30 + k * 70, 400 - k * 10), (40 + k * 70, 980)], 4, 1.0)
    # table de nuit : le haut-de-forme et les gants posés
    tb = [(840, 760), (1060, 760), (1060, 1060), (840, 1060)]
    p.el(p.hand(tb, 0.8, True), "url(#hatch1)", True, 6)
    p.raw(f'<path d="{p.hand([(880, 760), (890, 600), (1010, 596), (1020, 760)], 0.8, True)}" fill="{INK}"/>')
    p.raw(f'<path d="{taper_d([(884, 730), (950, 726), (1016, 730)], 18, "x")}" fill="{RED}"/>')
    p.raw(f'<path d="{p.hand([(850, 770), (1050, 766), (1040, 744), (860, 748)], 0.6, True)}" fill="{INK}"/>')
    p.el(p.hand([(860, 820), (950, 806), (960, 836), (870, 846)], 0.6, True), None, True, 4)
    # drap et couverture (allégés en bas)
    sh = [(-20, 900), (700, 860), (1100, 900), (1100, H + 10), (-20, H + 10)]
    p.el(p.hand(sh, 2.0, True), None, True, 6)
    for k in range(5):
        p.line([(60 + k * 200, 940), (120 + k * 210, 1300)], 3, 2.0)
    p.raw(grain())
    return p.svg()


def jean_bed(t, seed):
    """Jean assis dans son lit, gros plan de profil (tourné vers la droite), la main au front ; la bosse jaune grossit."""
    p = Pen(seed)
    k = ease(t / 0.9)
    # pyjama rayé
    pj = [(200, 1100), (230, 820), (330, 700), (520, 680), (600, 760), (640, 1100)]
    p.el(p.hand(pj, 1.2, True), None, True, 7)
    for j in range(7):
        x = 250 + j * 56
        p.raw(f'<path d="{taper_d([(x, 720), (x + 10, 1100)], 18, "x")}" fill="{RED}" filter="url(#spk)"/>')
    p.el(p.hand([(420, 690), (520, 680), (500, 760), (450, 740)], 0.6, True), None, True, 4)
    # tête : même Jean (nez pointu, moustache fine), sans chapeau, cheveux lissés
    profile_head(p, 470, 520, 2.6, 1, moustache=True, brow=6)
    hair = [(350, 440), (380, 390), (450, 380), (520, 392), (530, 420), (470, 410), (400, 430)]
    p.raw(f'<path d="{p.hand(hair, 0.6, True)}" fill="{INK}"/>')
    # la bosse jaune, puis la main par-dessus
    bx, by = 548, 432
    r = 14 + 52 * k
    bump = [(bx - r, by + r * 0.3), (bx - r * 0.5, by - r * 0.6), (bx + r * 0.3, by - r * 1.3 * (0.6 + 0.4 * k)), (bx + r * 0.7, by - r * 0.4), (bx + r * 0.8, by + r * 0.4)]
    p.el(p.hand(bump, 0.6, True), YEL, True, 6)
    arm = [(720, 900), (700, 680), (600, 470)]
    p.raw(f'<path d="{taper_d(arm, 74, "x")}" fill="{PAPER}" stroke="{INK}" stroke-width="5"/>')
    for j in range(4):
        y = 860 - j * 90
        p.raw(f'<path d="{taper_d([(690, y), (740, y - 40)], 14, "x")}" fill="{RED}" opacity="0.85"/>')
    hand = [(560, 470), (530, 440), (520, 410), (560, 396), (600, 404), (630, 440), (610, 480)]
    p.el(p.hand(hand, 0.6, True), "url(#dots1)", True, 5)
    for j in range(3):
        p.line([(520 + j * 14, 420 + j * 6), (568 + j * 6, 410 + j * 12)], 3, 0.3)
    if t > 0.4:
        motion_lines(p, [((bx + r + 20, by - r), (bx + r + 60, by - r - 20)), ((bx + r + 26, by), (bx + r + 70, by))], 4)
    return p.svg()


# ################################################################ PLAN 21 : la main jaunit sur la poignée (une fois)
def door_bg():
    p = Pen(2121)
    p.raw(paper_rect())
    dr = [(160, -20), (980, -20), (980, H + 20), (160, H + 20)]
    p.el(p.hand(dr, 1.0, True), None, True, 7)
    for (x0, y0, x1, y1) in ((230, 60, 900, 560), (230, 640, 900, 1040)):
        pn = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        p.el(p.hand(pn, 1.0, True), "url(#hatch1)", True, 5)
    p.raw(f'<path d="{poly([(-20, -20), (160, -20), (160, H + 20), (-20, H + 20)])}" fill="{INK}"/>')   # l'entrebâillement
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#papier)"/>')
    return p.svg()


def handle_hand(t, seed):
    p = Pen(seed)
    k = ease(t / 0.9)
    th = 1.0 + 0.35 * k          # les doigts s'épaississent
    # le bouton de porte en laiton (une boule sur sa platine) : la main s'y agrippe
    p.el(p.hand(ell(900, 680, 70, 130, 16), 0.6, True), "url(#hatch1)", True, 5)
    p.el(p.hand(ell(880, 680, 92, 92, 18), 0.5, True), "url(#dots1b)", True, 6)
    p.raw(f'<path d="{sm([(840, 640), (860, 622), (890, 622)], False, n=3)}" fill="none" stroke="{PAPER}" stroke-width="7" stroke-linecap="round"/>')
    # la manche du pyjama rayé
    sl = [(-20, 560), (380, 580), (390, 780), (-20, 800)]
    p.el(p.hand(sl, 1.0, True), None, True, 6)
    for j in range(6):
        p.raw(f'<path d="{taper_d([(20 + j * 60, 570), (10 + j * 60, 790)], 20, "x")}" fill="{RED}" filter="url(#spk)"/>')
    # le dos de la main : papier, puis jaune qui gagne de gauche à droite
    back = [(380, 600), (500, 580), (620, 590), (690, 630), (700, 700), (680, 760), (600, 790), (490, 780), (390, 770)]
    p.el(p.hand(back, 0.8, True), None, True, 6)
    p.raw(f'<clipPath id="cl{seed}"><rect x="-20" y="0" width="{380 + 340 * k:.0f}" height="{H}"/></clipPath>')
    p.raw(f'<g clip-path="url(#cl{seed})"><path d="{p.hand(back, 0.8, True)}" fill="{YEL}"/></g>')
    for kx in (560, 610, 655):   # les os du dos de la main
        p.line([(kx, 625 + (kx - 560) * 0.1), (kx - 20, 740)], 3, 0.3)
    # quatre doigts en grappe, repliés autour du bouton, de l'index (haut) à l'auriculaire (bas)
    fing = [(630, 285), (676, 300), (722, 285), (766, 255)]
    for j, (fy, ln) in enumerate(((628, 250), (684, 270), (740, 250), (790, 215))):
        pts = [(640, fy), (640 + ln * 0.55, fy - 6), (640 + ln, fy + 8)]
        wd = 46 * th * (1 - 0.06 * j)
        col = YEL if k > 0.2 + j * 0.12 else PAPER
        d = sm(pts, False, n=4)
        p.raw(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{wd + 9:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')
        p.raw(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{wd:.1f}" stroke-linecap="round"/>')
        ex, ey = pts[-1]
        p.line([(ex - 20, ey - 8 * th), (ex - 10, ey + 8 * th)], 3, 0.2)     # pli de la phalange
    # le pouce, par-dessus le bouton
    pt = [(560, 600), (700, 566), (800, 590)]
    pd = sm(pt, False, n=4)
    pc = YEL if k > 0.1 else PAPER
    p.raw(f'<path d="{pd}" fill="none" stroke="{INK}" stroke-width="{58 * th:.1f}" stroke-linecap="round"/>')
    p.raw(f'<path d="{pd}" fill="none" stroke="{pc}" stroke-width="{49 * th:.1f}" stroke-linecap="round"/>')
    # lettres cassées qui sortent de l'entrebâillement
    rr = random.Random(212)
    for j, ch in enumerate("je rag..."):
        if ch == " ":
            continue
        x = 40 + j * 22 + rr.uniform(-8, 8)
        y = 300 + j * 14 + rr.uniform(-20, 20) - 30 * k
        p.text(x, y, ch, 70 + rr.uniform(-10, 14), "Liberation Serif, serif", 700, fill=PAPER, rotate=rr.uniform(-30, 30))
    return p.svg()


# ################################################################ PLAN 22 : le miroir et les marais (boucle)
def bath_bg():
    p = Pen(2222)
    p.raw(paper_rect())
    for r_ in range(0, H, 90):   # carrelage
        for c in range(0, W, 90):
            tl = [(c + 3, r_ + 3), (c + 87, r_ + 3), (c + 87, r_ + 87), (c + 3, r_ + 87)]
            p.raw(f'<path d="{p.hand(tl, 0.8, True)}" fill="{RED if (r_ // 90 + c // 90) % 7 == 0 else "none"}" stroke="{INK}" stroke-width="2" opacity="0.8"/>')
    sk = [(300, 1100), (780, 1100), (740, 1210), (340, 1210)]
    p.el(p.hand(sk, 0.8, True), None, True, 6)
    p.line([(530, 1040), (530, 1100)], 8, 0.4)
    p.el(p.hand([(620, 1050), (650, 1050), (660, 1100), (610, 1100)], 0.4, True), RED, True, 4)   # blaireau
    p.raw(grain())
    return p.svg()


def marsh_mirror(i):
    p = Pen(22000 + i)
    m = ell(540, 560, 300, 400, 30)
    p.el(p.hand(ell(540, 560, 330, 430, 30), 1.0, True), "url(#hatch1)", True, 8)
    p.raw(f'<path d="{p.hand(m, 1.0, True)}" fill="{PAPER}"/>')
    p.raw(f'<clipPath id="mm{i}"><path d="{sm(m, n=3)}"/></clipPath><g clip-path="url(#mm{i})">')
    p.raw(f'<rect x="200" y="140" width="700" height="360" fill="url(#dots2)" opacity="0.5"/>')
    p.el(p.hand(ell(640, 330, 60, 60, 16), 0.8, True), YEL, True, 4)
    p.raw(f'<path d="{poly([(200, 600), (900, 600), (900, 1000), (200, 1000)])}" fill="{YEL}" opacity="0.55"/>')
    for k in range(6):
        y = 640 + k * 50
        p.line([(240 + (k % 2) * 40, y), (420, y + 4), (620, y - 4), (860, y)], 3, 1.5)
    rr = random.Random(220 + i)
    for k in range(26):
        x = rr.uniform(220, 880)
        hgt = rr.uniform(120, 380)
        p.raw(f'<path d="{taper_d([(x, 980), (x + rr.uniform(-20, 20), 980 - hgt * 0.6), (x + rr.uniform(-40, 40), 980 - hgt)], 12, "start")}" fill="{INK if k % 3 else YEL}" stroke="{INK}" stroke-width="2"/>')
    p.raw('</g>')
    p.el(p.hand(m, 1.0, True), None, True, 7, base=False)
    return p.svg()


# ################################################################ PLAN 23 : la porte éclate (une fois)
def burst(t, seed):
    p = Pen(seed)
    p.raw(paper_rect())
    for k in range(6):   # planches de la porte
        x0 = -20 + k * 190
        pl = [(x0, -20), (x0 + 188, -20), (x0 + 188, H + 20), (x0, H + 20)]
        p.el(p.hand(pl, 1.0, True), "url(#hatch1)" if k % 2 else None, True, 5)
    k = ease(t / 0.8)
    cx, cy = 540, 640
    rr = random.Random(2323)
    for j in range(12):
        a = rr.uniform(0, 2 * math.pi)
        L = 80 + 520 * k
        p.line([(cx, cy), (cx + math.cos(a) * L * 0.5 + rr.uniform(-20, 20), cy + math.sin(a) * L * 0.5), (cx + math.cos(a) * L, cy + math.sin(a) * L)], 5 + 3 * k, 0.8)
    if t > 0.2:
        hole = ell(cx, cy, 100 + 300 * k, 90 + 260 * k, 16)
        p.raw(f'<path d="{p.hand(hole, 10, True)}" fill="{INK}"/>')
        sc = 0.5 + 1.6 * k
        horn = [(cx - 120 * sc, cy + 120 * sc), (cx - 40 * sc, cy - 30 * sc), (cx + 30 * sc, cy - 220 * sc), (cx + 70 * sc, cy - 40 * sc), (cx + 140 * sc, cy + 110 * sc)]
        p.el(p.hand(horn, 1.0, True), PAPER, True, 9)
        p.raw(f'<path d="{sm([(cx + 20 * sc, cy + 90 * sc), (cx + 40 * sc, cy - 160 * sc), (cx + 120 * sc, cy + 100 * sc)], n=3)}" fill="url(#dots2)"/>')
        p.el(p.hand(ell(cx, cy + 150 * sc, 210 * sc, 70 * sc, 14), 1.4, True), YEL, True, 7)
        for j in range(10):   # éclats qui volent vers nous
            a = j * 0.63
            d = 300 + 500 * k
            x, y = cx + math.cos(a) * d, cy + math.sin(a) * d * 0.9
            sp = [(x - 60, y), (x + 60, y - 14), (x + 50, y + 20)]
            p.el(p.hand(rot(sp, x, y, j * 37), 0.6, True), RED, True, 5)
    p.raw(grain())
    return p.svg()


# ################################################################ PLAN 24 : les troupeaux, vus d'une fenêtre haute (une fois)
def window_high_bg():
    p = Pen(2424)
    p.raw(paper_rect())
    # la rue en plongée
    p.raw(f'<path d="{poly([(-10, 300), (W + 10, 300), (W + 10, 1100), (-10, 1100)])}" fill="url(#dots1)" opacity="0.25"/>')
    facade(p, -20, 1100, 40, 300, 6, 1, roof=False)
    p.line([(-10, 300), (W + 10, 304)], 6, 1.0)
    for y in range(340, 1100, 46):
        p.raw(f'<path d="{p.hand([(-10, y), (W + 10, y + 4)], 1.5)}" fill="none" stroke="{INK}" stroke-width="2" opacity="0.5"/>')
    # le cadre de la fenêtre et le garde-corps (premier plan)
    p.el(p.hand([(-20, 1100), (W + 20, 1100), (W + 20, 1130), (-20, 1130)], 0.8, True), RED, True, 5)
    for x in range(30, W, 60):
        p.line([(x, 1130), (x, 1320)], 6, 0.8)
        p.raw(f'<circle cx="{x}" cy="1220" r="14" fill="none" stroke="{INK}" stroke-width="4"/>')
    p.raw(grain())
    return p.svg()


def herd(t, seed, rows=((480, 0.3), (700, 0.38), (930, 0.46)), speed=500):
    p = Pen(seed)
    for r_, (y, s) in enumerate(rows):
        for j in range(4):
            x = -300 + j * 380 + (r_ % 2) * 190 + speed * t
            x = (x + 300) % 1700 - 300 if r_ % 2 else x
            dust(p, x - 260 * s * 1.6, y - 20, 90 * s * 2, 4, a=0.8)
            rhino(p, x, y, s, 1, phase=t * 3 + j * 0.3 + r_ * 0.2)
    return p.svg()


# ################################################################ PLAN 25 : Botard cède (une fois)
def street_herd_bg():
    p = Pen(2525)
    p.raw(paper_rect())
    facade(p, -30, 360, 200, 760, 2, 3)
    facade(p, 370, 720, 240, 760, 2, 3, sign="ÉPICERIE", awning=True)
    facade(p, 730, 1110, 210, 760, 2, 3)
    p.line([(-10, 760), (W + 10, 764)], 7, 1.2)
    pave_floor(p, 770, H + 20, 11, light_from=1080)
    p.raw(grain())
    return p.svg()


def botard_goes(t, seed):
    p = Pen(seed)
    k = ease(t)
    # le troupeau qui passe au fond
    for j in range(4):
        x = -200 + j * 400 + 300 * t
        rhino(p, x, 860, 0.42, 1, phase=t * 3 + j * 0.25)
    # Botard, de dos, marche vers eux ; le jaune monte des pieds à la tête
    by = 1170 - 250 * k
    h = 520 - 220 * k
    pose = int(t * 10) % 2
    uid = f"bt{seed}"
    top_y = by - h * 1.05
    cut_y = by - (by - top_y) * min(1.0, t * 1.15)
    p.raw(f'<clipPath id="{uid}a"><rect x="0" y="0" width="{W}" height="{cut_y:.0f}"/></clipPath>')
    p.raw(f'<clipPath id="{uid}b"><rect x="0" y="{cut_y:.0f}" width="{W}" height="{H}"/></clipPath>')
    p.raw(f'<g clip-path="url(#{uid}a)">')
    figure(p, 540, by, h, (20, 25), back=RED, hat="beret")
    p.raw(f'</g><g clip-path="url(#{uid}b)">')
    figure(p, 540, by, h, (20, 25), col=YEL, back=INK, hat="beret")
    p.raw('</g>')
    # le journal qui tombe puis reste au sol
    jk = ease(min(1.0, t / 0.4))
    jx, jy = 620 + 80 * jk, by - h * 0.45 + (1180 - (by - h * 0.45)) * jk
    jp = rot([(jx - 70, jy - 40), (jx + 70, jy - 50), (jx + 80, jy + 30), (jx - 60, jy + 40)], jx, jy, 40 * jk - 10)
    p.el(p.hand(jp, 3.0, True), None, True, 4)
    for m in range(4):
        p.line(rot([(jx - 50, jy - 20 + m * 16), (jx + 50, jy - 24 + m * 16)], jx, jy, 40 * jk - 10), 2.4, 0.6)
    return p.svg()


# ################################################################ PLAN 26 : Daisy à la fenêtre (une fois)
def daisy_window_bg():
    p = Pen(2626)
    p.raw(paper_rect())
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#wall)" opacity="0.5"/>')
    win = [(480, 80), (1040, 80), (1040, 900), (480, 900)]
    p.el(p.hand(win, 1.0, True), None, True, 9)
    p.raw(f'<path d="{poly([(500, 100), (1020, 100), (1020, 880), (500, 880)])}" fill="url(#dots1)" opacity="0.2"/>')
    for k in range(3):   # toits d'en face
        x0 = 500 + k * 180
        p.raw(f'<path d="{p.hand([(x0, 400), (x0 + 30, 300), (x0 + 150, 300), (x0 + 180, 400)], 0.8, True)}" fill="{INK}"/>')
    p.line([(760, 100), (760, 880)], 10, 0.6); p.line([(500, 480), (1020, 480)], 10, 0.6)
    cur = [(420, 40), (520, 40), (500, 980), (400, 1000)]
    p.el(p.hand(cur, 1.4, True), "url(#hatch1)", True, 5)
    p.line([(-10, 1040), (W + 10, 1044)], 6, 1.0)
    p.raw(grain())
    return p.svg()


def daisy(t, seed):
    p = Pen(seed)
    k = ease(t / 0.9)
    # dehors, au loin : les dos jaunes du troupeau
    for j in range(3):
        rhino(p, 560 + j * 170 + 60 * t, 760, 0.22, 1, phase=t * 3 + j * 0.4)
    # Daisy de trois-quarts dos : épaules, nuque, chignon, la joue qu'on devine
    dress = [(80, 1100), (110, 860), (200, 760), (380, 740), (460, 820), (500, 1100)]
    p.el(p.hand(dress, 1.2, True), "url(#dots1b)", True, 7)
    neck = [(250, 760), (330, 750), (340, 660), (260, 660)]
    p.el(p.hand(neck, 0.6, True), None, True, 5)
    head = [(200, 560), (230, 470), (300, 440), (370, 460), (410, 520), (420, 580), (400, 640), (350, 680), (270, 690), (220, 650)]
    p.el(p.hand(head, 0.8, True), None, True, 6)
    hair = [(196, 560), (220, 460), (300, 432), (372, 452), (380, 520), (330, 500), (300, 560), (260, 640), (214, 640)]
    p.raw(f'<path d="{p.hand(hair, 0.8, True)}" fill="{INK}"/>')
    p.raw(f'<path d="{sm(ell(250, 470, 56, 46, 12), n=3)}" fill="{INK}"/>')   # chignon
    p.line([(318, 590), (330, 610), (322, 630)], 4, 0.3)   # oreille
    # le jaune qui monte à la joue
    if k > 0.05:
        ck = ell(392, 600, 20 + 26 * k, 26 + 30 * k, 12)
        p.raw(f'<path d="{p.hand(ck, 0.8, True)}" fill="{YEL}" opacity="{min(1.0, 0.3 + k):.2f}" filter="url(#spk)"/>')
    # la fleur dans les cheveux : rouge, puis jaune
    fc = YEL if k > 0.55 else RED
    for j in range(5):
        a = j * 2 * math.pi / 5
        p.el(p.hand(ell(300 + math.cos(a) * 18, 470 + math.sin(a) * 18, 14, 14, 8), 0.4, True), fc, True, 3)
    p.raw(f'<circle cx="300" cy="470" r="8" fill="{INK}"/>')
    return p.svg()


# ################################################################ PLAN 27 : elle part (boucle)
def empty_stairs_bg():
    p = Pen(2727)
    p.raw(paper_rect())
    p.raw(f'<path d="{poly([(-20, -20), (W + 20, -20), (W + 20, H + 20), (-20, H + 20)])}" fill="url(#hatch1)" opacity="0.4" filter="url(#spk)"/>')
    door = [(140, 60), (940, 60), (940, 1160), (140, 1160)]
    p.raw(f'<path d="{poly(door)}" fill="{INK}"/>')
    p.raw(f'<path d="{poly([(220, 140), (860, 140), (860, 1160), (220, 1160)])}" fill="{PAPER}"/>')
    # palier, puis l'escalier qui descend vers la gauche, mur d'ombre à gauche
    land = [(220, 1160), (860, 1160), (860, 980), (220, 980)]
    p.el(p.hand(land, 1.0, True), "url(#hatch1)", True, 5, base=False)
    for k in range(7):
        y = 980 - k * 52
        x1 = 860 - k * 34
        x0 = max(232, 420 - k * 46)
        st = [(x0, y), (x1, y), (x1 - 30, y - 46), (max(228, x0 - 40), y - 46)]
        p.el(p.hand(st, 1.0, True), None if k % 2 else "url(#dots1)", True, 5)
    p.line([(860, 980), (620, 620), (520, 500)], 9, 1.2)   # rampe
    p.raw(f'<path d="{poly([(-20, 1160), (W + 20, 1160), (W + 20, H + 20), (-20, H + 20)])}" fill="{PAPER}"/>')
    for k in range(6):   # le plancher de la chambre, au premier plan (lames en fuite vers la porte)
        p.line([(140 + k * 160, 1160), (-200 + k * 300, H + 20)], 3, 1.2)
    p.raw(f'<path d="{poly([(-20, 1160), (W + 20, 1160), (W + 20, H + 20), (-20, H + 20)])}" fill="url(#hatch1)" opacity="0.18"/>')
    # la porte ouverte, rabattue sur le côté
    leaf = [(940, 60), (1060, 20), (1060, 1220), (940, 1160)]
    p.el(p.hand(leaf, 1.0, True), RED, True, 6)
    p.raw(grain())
    return p.svg()


def hem(i):
    """Daisy, devenue jaune, de dos, franchit la porte et s'en va vers l'escalier ; sa fleur est tombée au premier plan."""
    p = Pen(27000 + i)
    pose = i % 2
    cx, by, h = 560, 1130, 640
    u = h / 8
    hx, hy = cx, by - 7.5 * u - 6 * (i % 2)
    # vue de dos : la corne pousse sur le front, on n'en voit que la pointe qui dépasse du crâne (dessinée avant la tête)
    horn = [(hx - 0.3 * u, hy - 0.2 * u), (hx - 0.2 * u, hy - 0.75 * u), (hx - 0.02 * u, hy - 1.15 * u), (hx + 0.32 * u, hy - 1.45 * u),
            (hx + 0.26 * u, hy - 1.0 * u), (hx + 0.28 * u, hy - 0.6 * u), (hx + 0.34 * u, hy - 0.2 * u)]
    # même traitement que le corps : remplissage jaune, contour d'encre de même épaisseur (9 px), une seule silhouette
    hd = sm(horn, n=3)
    p.raw(f'<path d="{hd}" fill="{YEL}" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>')
    figure(p, cx, by - 6 * (i % 2), h, (12 + 6 * pose, 18 - 6 * pose), col=YEL, dress=True, legs_apart=0.12 * pose, outline=True)
    p.raw(f'<path d="{hd}" fill="{YEL}"/>')   # le crâne et la corne ne font qu'un : on efface le trait à la jonction
    # la fleur rouge qu'elle a laissé tomber
    fx, fy = 300, 1230
    for j in range(5):
        a_ = j * 2 * math.pi / 5
        p.el(p.hand(ell(fx + math.cos(a_) * 20, fy + math.sin(a_) * 14, 16, 12, 8), 0.4, True), RED, True, 3)
    p.raw(f'<circle cx="{fx}" cy="{fy}" r="8" fill="{INK}"/>')
    p.line([(fx + 20, fy + 6), (fx + 90, fy + 30)], 4, 0.6)
    return p.svg()


# ################################################################ PLANS 28 à 30 : la chambre barricadée
def yellow_head(p, x, y, s, flip=1):
    rhino(p, x, y, s, flip, head_only=True)


def head_at(p, cx, cy, s, flip=1):
    """Tête de rhinocéros placée par son centre (cx, cy)."""
    rhino(p, cx - flip * 296 * s, cy + 230 * s, s, flip, head_only=True)


def barricade_room_bg(heads=6, seed=2828, big_mirror=False):
    p = Pen(seed)
    p.raw(paper_rect())
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#wall)" opacity="0.55"/>')
    p.raw(f'<path d="{poly([(-20, 900), (W + 20, 900), (W + 20, H + 20), (-20, H + 20)])}" fill="url(#hatch1)" opacity="0.35"/>')
    p.line([(-10, 900), (W + 10, 904)], 7, 1.0)
    return p


def room_wide_bg():
    p = barricade_room_bg()
    # armoire contre la porte, chaises empilées, lit, fenêtre condamnée
    ar = [(40, 900), (40, 300), (330, 290), (330, 900)]
    p.el(p.hand(ar, 1.0, True), "url(#hatch1)", True, 7)
    p.line([(185, 300), (185, 900)], 5, 0.8)
    for k in range(3):
        bistro_chair(p, 380 + k * 40, 900 - k * 110, 0.8, 1 if k % 2 else -1)
    win = [(640, 200), (960, 200), (960, 600), (640, 600)]
    p.el(p.hand(win, 1.0, True), "url(#dots1)", True, 7)
    for k in range(3):
        p.raw(f'<path d="{taper_d([(620, 260 + k * 130), (980, 300 + k * 110)], 34, "x")}" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>')
    bed = [(560, 900), (560, 800), (1060, 790), (1060, 900)]
    p.el(p.hand(bed, 1.0, True), None, True, 6)
    p.raw(f'<path d="{p.hand([(1000, 900), (1000, 700), (1060, 690), (1060, 900)], 0.8, True)}" fill="{INK}"/>')
    p.raw(grain())
    return p.svg()


def heads_wall(i, spots):
    p = Pen(28000 + i)
    for k, (x, y, s, fl) in enumerate(spots):
        yy = y + [0, -6, 3, -2][(i + k) % 4]
        head_at(p, x, yy, s, fl)
    return p.svg()


def tiny_berenger(i):
    p = Pen(28500 + i)
    figure(p, 540, 1040, 260, (20 + 4 * (i % 2), 20), back=RED, hat=None)
    return p.svg()


def mirror_room_bg():
    p = barricade_room_bg(seed=2929)
    fr = [(380, 80), (980, 80), (980, 1000), (380, 1000)]
    p.el(p.hand(fr, 1.0, True), "url(#hatch1)", True, 10)
    p.raw(f'<path d="{poly([(420, 120), (940, 120), (940, 960), (420, 960)])}" fill="{PAPER}"/>')
    p.raw(f'<path d="{poly([(420, 120), (940, 120), (940, 960), (420, 960)])}" fill="url(#dots2)" opacity="0.12"/>')
    for k in range(3):
        p.line([(470 + k * 40, 160), (560 + k * 40, 300)], 4, 0.4, ink=WHITE)
    p.raw(grain())
    return p.svg()


def berenger_mirror(i):
    p = Pen(29000 + i)
    # le reflet : de face, noir et rouge, la main au front, sans corne
    figure(p, 700, 900, 560, ("head", 18 + (i % 2) * 3), back=RED)
    # Bérenger de dos, au premier plan, la main au front
    figure(p, 230, 1300, 1000, ("head", 18 + (i % 2) * 3), back=RED)
    return p.svg()


def bed_stand_bg():
    p = barricade_room_bg(seed=3030)
    for k, x0 in enumerate((80, 420, 760)):   # trois fenêtres
        win = [(x0, 140), (x0 + 260, 140), (x0 + 260, 640), (x0, 640)]
        p.raw(f'<path d="{poly(win)}" fill="{INK}"/>')
        p.el(p.hand(win, 1.0, True), None, True, 8, base=False)
    bed = [(200, 1100), (240, 940), (840, 930), (880, 1100)]
    p.el(p.hand(bed, 1.2, True), None, True, 7)
    p.raw(f'<path d="{p.hand(bed, 1.2, True)}" fill="url(#hatch1)" opacity="0.6"/>')
    p.raw(grain())
    return p.svg()


def windows_heads(i):
    p = Pen(30000 + i)
    for k, x0 in enumerate((80, 420, 760)):
        for j in range(2):
            if j:
                continue
            fl = 1 if k % 2 else -1
            y = 400 + [0, -8, 4, -4][(i + k) % 4]
            head_at(p, x0 + 130, y, 0.78, fl)
    return p.svg()


def berenger_stand(i):
    p = Pen(30500 + i)
    sh = [0, 5, -3, 4][i % 4]
    figure(p, 540, 960, 520, (120 + sh, 120 - sh), back=RED, legs_apart=0.4)
    return p.svg()


# ################################################################ PLAN 31 : la place, toute jaune sauf un (boucle, tenu)
def square_top_bg_after():
    """La même place, après : parasols renversés, chapeaux tombés, poussière."""
    p = Pen(3131)
    p.raw(paper_rect())
    pave_floor(p, 380, H + 20, light_from=1040)
    x = -30
    while x < W + 30:
        w = p.R.uniform(150, 230)
        top = p.R.uniform(30, 90)
        roof = [(x, top + 120), (x + w * 0.1, top), (x + w * 0.9, top), (x + w, top + 120)]
        p.raw(f'<path d="{p.hand(roof, 1.4, True)}" fill="{INK}"/>')
        fac = [(x, top + 120), (x + w, top + 120), (x + w, 360), (x, 360)]
        p.raw(f'<path d="{poly(fac)}" fill="url(#hatch1)" opacity="0.55" filter="url(#spk)"/>')
        p.el(p.hand(fac, 1.2, True), None, True, 4, base=False)
        for c in range(2):
            wx = x + w * (0.22 + c * 0.38)
            win = [(wx, top + 160), (wx + w * 0.2, top + 160), (wx + w * 0.2, top + 230), (wx, top + 230)]
            p.raw(f'<path d="{p.hand(win, 1.0, True)}" fill="{INK}"/>')
        x += w + 6
    p.line([(-10, 362), (W + 10, 366)], 7, 1.5)
    # parasols renversés, chapeaux par terre
    for (cx, cy, a) in ((120, 480, 60), (960, 470, -50)):
        pts = rot([(cx - 90, cy), (cx + 90, cy), (cx, cy - 50)], cx, cy, a)
        p.el(p.hand(pts, 1.0, True), RED, True, 4)
    for (hx, hy) in ((300, 1000), (780, 1060), (620, 560)):
        p.raw(f'<path d="{sm(ell(hx, hy, 34, 12, 10), n=3)}" fill="{INK}"/>')
    p.el(p.hand(ell(560, 780, 70, 40, 18), 1.0, True), "url(#dots2)", True, 5)
    p.raw(grain())
    return p.svg()


def crowd_all_yellow(i):
    p = Pen(31000 + i)
    lay = crowd_layout()
    for k, (x, y, h, hat, tc) in enumerate(sorted(lay, key=lambda q: q[1])):
        passant(p, x + [0, 3, -2, 2][(i + k) % 4], y, h, (k + i) % 2, 1.0, hat)
    # au milieu, le seul resté noir
    passant(p, 560, 760, 190, i % 2, 0.0, "melon")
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
    # plan 7 (muet, boucle) : BRRRAOUM, les verres tremblent
    b7, w7 = flat_red_bg(), big_word("BRRRAOUM", 540, 560, 140, -6, PAPER, INK, 77)
    # plans en boucle (4 images)
    b10, b11, b13, b14, b16, b17, b22 = plate_bg(), logician_bg(), niche_bg(), office_bg(), flat_black_bg(), broken_stairs_bg(), bath_bg()
    w16 = big_word("CRAC", 540, 760, 240, 5, RED, PAPER, 161)
    b27, b28, b29, b30, b31 = empty_stairs_bg(), room_wide_bg(), mirror_room_bg(), bed_stand_bg(), square_top_bg_after()
    spots28 = [(490, 250, 0.72, 1), (500, 640, 0.6, -1), (800, 100, 0.58, 1), (1030, 430, 0.62, -1)]
    spots29 = [(170, 220, 0.72, 1), (1020, 520, 0.62, -1)]
    for k in ("14b", 7, 10, 11, 12, 13, 14, 16, 17, 22, 27, 28, 29, 30, 31):
        P[f"r{k}"] = []
    for i, s in enumerate(SEEDS[:4]):
        P["r7"].append([doc(b7, s, False, wob=4.5), doc(w7, s, False, wob=4.5), doc(trembling_glasses(i), s, True, (12, 14, 8, 0.34))])
        P["r10"].append([doc(b10, s, False, wob=4.5), doc(arguers(i), s, True, (12, 16, 10, 0.34))])
        P["r11"].append([doc(b11, s, False, wob=4.5), doc(logician_pair(i), s, True, (14, 18, 10, 0.36))])
        P["r13"].append([doc(b13, s, False, wob=4.5), doc(socrates_bust(i), s, True, (14, 18, 10, 0.36))])
        P["r14"].append([doc(b14, s, False, wob=4.5), doc(botard(i), s, True, (14, 18, 10, 0.36))])
        P["r14b"].append([doc(newspaper_close(i), s, False, wob=4.5)])
        P["r16"].append([doc(b16, s, False, wob=4.5), doc(w16, s, False, wob=4.5), doc(splinters(i), s, True, (10, 12, 8, 0.4))])
        P["r17"].append([doc(b17, s, False, wob=4.5), doc(husband(i), s, True, (14, 18, 10, 0.36)), doc(mme_boeuf(i), s, True, (12, 16, 10, 0.34))])
        P["r22"].append([doc(b22, s, False, wob=4.5), doc(marsh_mirror(i), s, True, (14, 18, 10, 0.34))])
        P["r27"].append([doc(b27, s, False, wob=4.5), doc(hem(i), s, True, (8, 10, 8, 0.3))])
        P["r28"].append([doc(b28, s, False, wob=4.5), doc(heads_wall(i, spots28), s, True, (10, 12, 8, 0.34)), doc(tiny_berenger(i), s, True, (8, 10, 6, 0.3))])
        P["r29"].append([doc(b29, s, False, wob=4.5), doc(heads_wall(i, spots29), s, True, (10, 12, 8, 0.34)), doc(berenger_mirror(i), s, True, (14, 18, 10, 0.36))])
        P["r30"].append([doc(b30, s, False, wob=4.5), doc(windows_heads(i), s, True, (10, 12, 8, 0.34)), doc(berenger_stand(i), s, True, (14, 18, 10, 0.36))])
        P["r31"].append([doc(b31, s, False, wob=4.5), doc(crowd_all_yellow(i), s, True, (8, 10, 6, 0.32))])
    # plan 12 (seq) : la craie écrit ligne par ligne -> images 0, 1, puis 3 de frémissement
    for i, (lines, s) in enumerate([(CHALK[:2], 3), (CHALK[:3], 21), (CHALK, 40), (CHALK, 57), (CHALK, 74)]):
        P["r12"].append([doc(slate_bg(lines), s, False, wob=4.5), doc(chalk_piece(i), s, True, (10, 12, 8, 0.34))])
    # plans joués une seule fois : (id, nombre d'images, calques(t, i, s))
    b8, b9, b19, b20, b21, b24, b25, b26 = ground_close_bg(), cobbles_top_bg(), street_bg(), bedroom_bg(), door_bg(), window_high_bg(), street_herd_bg(), daisy_window_bg()
    once = {
        "r8": (8, lambda t, i, s: [doc(b8, s, False, wob=4.5), doc(legs_pass(t, 8000 + i), s, True, (16, 20, 12, 0.36))]),
        "r9": (10, lambda t, i, s: [doc(b9, s, False, wob=4.5), doc(cat_shadow(t, 9000 + i), s, False, wob=4.5)]),
        "r15": (15, lambda t, i, s: [doc(stairs_top(t, 15000 + i), s, False, wob=4.5)]),
        "r18": (14, lambda t, i, s: [doc(b17, s, False, wob=4.5), doc(leap(t, 18000 + i), s, True, (14, 18, 10, 0.36))]),
        "r19": (12, lambda t, i, s: [doc(b19, s, False, wob=4.5), doc(runner(t, 19000 + i), s, True, (8, 10, 6, 0.3))]),
        "r20": (24, lambda t, i, s: [doc(b20, s, False, wob=4.5), doc(jean_bed(t, 20000 + i), s, True, (14, 18, 10, 0.36))]),
        "r21": (15, lambda t, i, s: [doc(b21, s, False, wob=4.5), doc(handle_hand(t, 21000 + i), s, True, (14, 18, 10, 0.36))]),
        "r23": (8, lambda t, i, s: [doc(burst(t, 23000 + i), s, False, wob=4.5)]),
        "r24": (14, lambda t, i, s: [doc(b24, s, False, wob=4.5), doc(herd(t, 24000 + i), s, True, (8, 10, 6, 0.3))]),
        "r25": (21, lambda t, i, s: [doc(b25, s, False, wob=4.5), doc(botard_goes(t, 25000 + i), s, True, (12, 16, 10, 0.34))]),
        "r26": (21, lambda t, i, s: [doc(b26, s, False, wob=4.5), doc(daisy(t, 26000 + i), s, True, (14, 18, 10, 0.36))]),
    }
    for pid, (n, fn) in once.items():
        P[pid] = [fn(min(1.0, i / max(1, n - 3)), i, s) for i, s in enumerate(once_seeds(n))]
    P = {f"r{k}": P[f"r{k}"] for k in list(range(1, 15)) + ["14b"] + list(range(15, 32))}
    return P


if __name__ == "__main__":
    draft = "--brouillon" in _args
    only = [a for a in _args if not a.startswith("--")]
    P = plans()
    if only:
        P = {k: v for k, v in P.items() if k in only}
    # le plan 14 est coupé en deux : « r14b » devient le plan 15 et les suivants décalent d'un numéro
    num = lambda pid: 15 if pid == "r14b" else (int(pid[1:]) + (1 if int(pid[1:]) > 14 else 0))
    print(make_plans(P, "out", "img", draft=draft, book=BOOK, plan_of=num))
