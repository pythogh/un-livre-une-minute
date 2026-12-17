#!/usr/bin/env python3
"""Le Horla · bibliothèque de dessins et point d’entrée du rendu v3. Voir README.md."""
import math, os, sys
_args = sys.argv[1:]
_here = os.path.dirname(os.path.abspath(__file__))
_sd = _args[_args.index("--scripts") + 1] if "--scripts" in _args else next(
    (d for d in (os.path.join(_here, "..", "..", "outils"), os.path.join(_here, "scripts"), os.path.join(_here, "..", "scripts"), os.path.join(os.getcwd(), "scripts")) if os.path.exists(os.path.join(d, "riso.py"))), "scripts")
sys.path.insert(0, _sd)
import riso as R
R.use_palette(c1="#7b3fe4", c2="#7fd6c2", shadow="#000000")
from riso import *          # importé APRÈS use_palette : C1, C2, INK... sont à jour
from render import make_plans, contact_sheet
BOOK = "03-maupassant-le-horla"   # images : img/03-maupassant-le-horla/03-maupassant-le-horla-pNN_<k>.jpg  # plan h0 = plan 1 du découpage

CREAM = PAPER
V, M = C1, C2

# ################################################################ BIBLIOTHÈQUE DE L'ÉPISODE (Le Horla seulement)
def group(p, tf, fn, *a, **k):
    p.raw(f'<g transform="{tf}">'); fn(p, *a, **k); p.raw('</g>')


def place(x, y, s=1.0, a=0.0, cx=560, cy=560):
    """Transformation qui pose un dessin centré en (cx, cy) au point (x, y), tourné de a°, à l'échelle s."""
    return f"translate({x} {y}) rotate({a}) scale({s}) translate({-cx} {-cy})"


# ================================================================ LE NARRATEUR (tête du plan 5)
def head(p, eye="dot", brow="calm", mouth=None, sweat=False, flush=False):
    """Tête de profil tournée vers la droite, coordonnées du plan 5 (centre ~ 560, 560)."""
    face = [(470, 690), (450, 600), (445, 520), (470, 440), (540, 395), (610, 410), (650, 460), (660, 505), (700, 570), (668, 588), (676, 612), (662, 640), (664, 668), (640, 700), (600, 712), (560, 706)]
    p.el(p.hand(face, 0.8, True), None, True, 5)
    if flush:   # front moite : trame violette sur le front et la tempe seulement
        band = [(470, 450), (540, 404), (610, 416), (646, 462), (640, 480), (590, 452), (530, 456), (488, 500), (466, 520)]
        p.raw(f'<path d="{sm(band, n=4)}" fill="url(#dots1)"/>')
    shade = [(470, 690), (452, 600), (470, 560), (520, 610), (560, 690), (600, 712), (560, 706)]
    p.raw(f'<path d="{sm(shade, n=4)}" fill="{V}" filter="url(#spk)"/>')
    hair = [(452, 610), (440, 500), (470, 420), (540, 382), (620, 395), (650, 440), (612, 432), (560, 430), (520, 470), (505, 540), (490, 610)]
    p.raw(f'<path d="{p.hand(hair, 0.8, True)}" fill="{INK}"/>')
    p.el(p.hand(ell(510, 560, 22, 34, 10), 0.5, True), None, True, 4, base=False)
    # sourcil
    if brow == "calm":
        p.line([(600, 470), (640, 476)], 7, 0.6)
    elif brow == "worry":       # bout intérieur relevé
        p.line([(598, 476), (622, 466), (644, 456)], 7, 0.6)
    elif brow == "up":          # stupeur : haut et arqué
        p.line([(592, 462), (616, 446), (646, 452)], 7, 0.6)
    # œil
    if eye == "dot":
        p.raw(f'<path d="{sm([(604, 500), (622, 490), (640, 500), (622, 506)], n=3)}" fill="{INK}"/>')
    elif eye == "wide":         # grand ouvert : blanc, pupille, paupière
        p.raw(f'<path d="{sm([(598, 500), (620, 482), (646, 496), (622, 512)], n=3)}" fill="{WHITE}" stroke="{INK}" stroke-width="4"/>')
        p.raw(f'<circle cx="634" cy="497" r="7" fill="{INK}"/>')
        p.line([(596, 488), (620, 474), (648, 486)], 3, 0.4)
    elif eye == "half":         # paupière lourde de fièvre
        p.raw(f'<path d="{sm([(602, 500), (622, 494), (642, 500), (622, 508)], n=3)}" fill="{INK}"/>')
        p.line([(598, 496), (622, 490), (646, 498)], 6, 0.4)
        p.line([(604, 512), (624, 518), (640, 512)], 3, 0.4)     # cerne
    mous = [(600, 620), (640, 604), (672, 606), (700, 626), (690, 640), (660, 630), (636, 640), (610, 646), (590, 640)]
    p.raw(f'<path d="{p.hand(mous, 0.6, True)}" fill="{INK}"/>')
    for k in range(5):
        cut(p, [(612 + k * 14, 614), (618 + k * 14, 632)], 2.6)
    if mouth == "open":         # il cherche l'air
        p.raw(f'<path d="{sm([(634, 652), (656, 649), (660, 664), (644, 672), (632, 664)], n=3)}" fill="{INK}"/>')
    p.line([(560, 650), (590, 680)], 3, 0.6)
    if sweat:
        for (x, y, r) in ((560, 440, 9), (604, 444, 7), (520, 486, 8), (638, 540, 6), (480, 560, 7)):
            drop = [(x, y - r * 2.2), (x + r, y), (x, y + r), (x - r, y)]
            p.raw(f'<path d="{sm(drop, n=4)}" fill="{M}" transform="translate(3,3)"/>')
            p.raw(f'<path d="{sm(drop, n=4)}" fill="{WHITE}" stroke="{INK}" stroke-width="2.5"/>')


def bust(p):
    """Cou et buste de profil en chemise de nuit, dans les coordonnées de la tête (à poser avec le même place())."""
    neck = [(520, 680), (600, 700), (614, 800), (506, 800)]
    p.el(p.hand(neck, 0.6, True), None, True, 5)
    p.raw(f'<path d="{sm([(506, 700), (560, 712), (600, 760), (512, 790)], n=3)}" fill="{V}" filter="url(#spk)"/>')
    body = [(470, 770), (560, 750), (640, 770), (720, 830), (760, 960), (780, 1400), (330, 1400), (350, 1000), (380, 850)]
    p.raw(f'<path d="{p.hand(body, 1, True)}" fill="{V}" transform="translate({-DX},{DY})" filter="url(#spk)"/>')
    p.el(p.hand(body, 1, True), None, True, 6)
    for k in range(6):
        x = 400 + k * 62
        p.line([(x + 30, 790 + abs(k - 3) * 8), (x + 10, 1000), (x, 1390)], 6, 1.5, ink=M)
    p.raw(f'<path d="{sm([(350, 1000), (380, 860), (440, 820), (470, 1000), (460, 1400), (330, 1400)], n=4)}" fill="url(#hatch1)" opacity="0.8"/>')
    # col ouvert sur le devant
    p.el(p.hand([(540, 760), (630, 768), (690, 820), (640, 900), (600, 820)], 0.6, True), None, True, 5)
    p.line([(610, 790), (640, 900), (660, 980)], 4, 0.6)
    for (x, y) in ((660, 940), (670, 1010)):
        p.raw(f'<circle cx="{x}" cy="{y}" r="7" fill="{PAPER}" stroke="{INK}" stroke-width="3"/>')


def narrator(p, **k):
    bust(p); head(p, **k)


# ================================================================ LA CHAMBRE (décor commun, d'après le hook)
# Même mur, même fenêtre, même table que night_table_bg() du hook (gardé tel quel pour ne pas changer h0).
def room_wall(p, light):
    p.raw(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    gouge_rows(p, -20, W + 20, 40, 820, 44, 2, 5, seg=(40, 160), holes=(40, 160))
    win = [(90, 110), (400, 100), (410, 520), (96, 530)]
    if light == "morning":      # aube : vitre vert d'eau hachurée, soleil violet qui monte
        p.el(p.hand(win, 1.5, True), M, False, 0, offset=False)
        p.raw(f'<path d="{p.hand(win, 1.5, True)}" fill="url(#hatch2)" opacity="0.5"/>')
        p.el(p.hand(ell(200, 440, 70, 70, 18), 1, True), V, False, 0, offset=False)
        for k in range(5):
            y = 150 + k * 52
            cut(p, [(120 + k * 9, y), (220, y - 4), (380 - k * 6, y + 2)], 4)
    p.raw(f'<path d="{p.hand(win, 1.5, True)}" fill="none" stroke="{PAPER}" stroke-width="9"/>')
    p.line([(250, 104), (254, 526)], 7, 1, ink=PAPER); p.line([(92, 318), (406, 312)], 7, 1, ink=PAPER)
    if light in ("night", "candle"):
        p.el(p.hand(ell(330, 200, 52, 52, 16), 1, True), C2, False, 0)
        p.raw(f'<path d="{p.hand(ell(312, 190, 46, 48, 14), 1, True)}" fill="{INK}"/>')
    # rayons : fins de lune, larges et nombreux le matin
    n, w0 = (12, 11) if light == "morning" else (9, 6)
    for k in range(n):
        x = 150 + k * 30
        cut(p, [(x, 540), (x + 220, 820), (x + 330, 960)], max(1.5, w0 - k * 0.5))


def room_table(p, glass_x=820):
    top = [(140, 960), (980, 940), (1000, 1010), (120, 1030)]
    p.el(p.hand(top, 1.5, True), C1, False, 0)
    p.raw(f'<path d="{p.hand(top, 1.5, True)}" fill="{PAPER}"/>')
    for k in range(4):
        p.line([(170, 975 + k * 13), (960, 958 + k * 13)], 2, 2.5, dash="40 18")
    p.raw(f'<path d="{p.hand([(150, 1030), (970, 1010), (950, H + 20), (170, H + 20)], 1.5, True)}" fill="{INK}"/>')
    for k in range(10):
        cut(p, [(200 + k * 75, 1050), (196 + k * 75, 1350)], 5)
    if glass_x:
        g = glass_x
        p.el(p.hand([(g, 820), (g + 90, 820), (g + 80, 955), (g + 10, 955)], 0.8, True), None, True, 4)
        p.line([(g + 20, 840), (g + 26, 940)], 4, 0.6)


def candle(p, x=230, y=950):
    p.raw(f'<path d="{p.hand(ell(x, y - 260, 150, 170, 20), 2, True)}" fill="url(#dots1)" opacity="0.8"/>')   # halo
    for k in range(10):
        a = math.radians(k * 36 + 10)
        cut(p, [(x + math.cos(a) * 70, y - 260 + math.sin(a) * 80), (x + math.cos(a) * 130, y - 260 + math.sin(a) * 150)], 6, V, "start")
    p.el(p.hand([(x - 70, y - 6), (x + 70, y - 10), (x + 60, y + 6), (x - 62, y + 10)], 0.6, True), V, True, 4)   # bougeoir
    p.el(p.hand([(x - 24, y - 200), (x + 24, y - 202), (x + 26, y - 8), (x - 24, y - 6)], 0.6, True), None, True, 5)
    p.raw(f'<path d="{taper_d([(x + 6, y - 196), (x + 10, y - 150), (x + 14, y - 120)], 10)}" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')  # coulure
    p.line([(x, y - 202), (x, y - 222)], 4, 0.3)
    flame = [(x, y - 290), (x + 18, y - 240), (x, y - 220), (x - 18, y - 240)]
    p.raw(f'<path d="{sm(flame, n=5)}" fill="{V}" transform="translate(4,4)"/>')
    p.raw(f'<path d="{sm(flame, n=5)}" fill="{WHITE}" stroke="{INK}" stroke-width="3"/>')


def candle_out(p, x=230, y=950):
    """La bougie consumée au matin : un moignon, la cire coulée, un filet de fumée."""
    p.el(p.hand([(x - 70, y - 6), (x + 70, y - 10), (x + 60, y + 6), (x - 62, y + 10)], 0.6, True), V, True, 4)
    p.el(p.hand([(x - 24, y - 56), (x + 24, y - 58), (x + 26, y - 8), (x - 24, y - 6)], 0.6, True), None, True, 5)
    p.el(p.hand([(x - 60, y - 10), (x - 30, y - 24), (x + 30, y - 22), (x + 50, y - 12)], 0.6, False), None, True, 4)
    p.line([(x, y - 58), (x + 2, y - 74)], 4, 0.3)
    p.line([(x + 2, y - 80), (x - 14, y - 130), (x + 12, y - 180), (x - 6, y - 240)], 5, 1.5, ink=PAPER)


def bedroom_bg(light="night", zoom=None, glass_x=820, with_candle=False):
    """Le décor du hook (mur, fenêtre, table de nuit). zoom = (s, cx, cy) pour un insert sur le même décor."""
    p = Pen(451)
    if zoom:
        s, cx, cy = zoom
        p.raw(f'<rect width="{W}" height="{H}" fill="{INK}"/><g transform="translate({cx} {cy}) scale({s}) translate({-cx} {-cy})">')
    room_wall(p, light)
    if with_candle == "out":
        candle_out(p)
    elif with_candle:
        candle(p)
    room_table(p, glass_x)
    if zoom:
        p.raw('</g>')
    p.raw(grain())
    return p.svg()




def sky(p, h, sun=None):
    gouge_sky(p, h, sun)


# ================================================================ PLAN 0 (hook) : la carafe se vide seule, la nuit
def night_table_bg():
    p = Pen(451)
    p.raw(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    gouge_rows(p, -20, W + 20, 40, 820, 44, 2, 5, seg=(40, 160), holes=(40, 160))  # mur nu, à peine taillé
    # fenêtre et lune
    p.el(p.hand([(90, 110), (400, 100), (410, 520), (96, 530)], 1.5, True), None, False, 0, base=False)
    p.raw(f'<path d="{p.hand([(90, 110), (400, 100), (410, 520), (96, 530)], 1.5, True)}" fill="none" stroke="{PAPER}" stroke-width="9"/>')
    p.line([(250, 104), (254, 526)], 7, 1, ink=PAPER); p.line([(92, 318), (406, 312)], 7, 1, ink=PAPER)
    p.el(p.hand(ell(330, 200, 52, 52, 16), 1, True), C2, False, 0)
    p.raw(f'<path d="{p.hand(ell(312, 190, 46, 48, 14), 1, True)}" fill="{INK}"/>')  # croissant
    # rayon de lune en diagonale jusqu'à la table
    for k in range(9):
        x = 150 + k * 34
        cut(p, [(x, 540), (x + 220, 820), (x + 330, 960)], 6 - k * 0.4)
    # la table de nuit
    top = [(140, 960), (980, 940), (1000, 1010), (120, 1030)]
    p.el(p.hand(top, 1.5, True), C1, False, 0)
    p.raw(f'<path d="{p.hand(top, 1.5, True)}" fill="{PAPER}"/>')
    for k in range(4):
        p.line([(170, 975 + k * 13), (960, 958 + k * 13)], 2, 2.5, dash="40 18")
    p.raw(f'<path d="{p.hand([(150, 1030), (970, 1010), (950, H + 20), (170, H + 20)], 1.5, True)}" fill="{INK}"/>')
    for k in range(10):
        cut(p, [(200 + k * 75, 1050), (196 + k * 75, 1350)], 5)
    # le verre vide, à droite
    p.el(p.hand([(820, 820), (910, 820), (900, 955), (830, 955)], 0.8, True), None, True, 4)
    p.line([(840, 840), (846, 940)], 4, 0.6)
    p.raw(grain())
    return p.svg()


def carafe(level):
    """level : 1 = pleine, 0 = vide. Personne ne la touche."""
    p = Pen(452)
    right = [(600, 330), (592, 470), (640, 540), (705, 640), (725, 780), (705, 900), (660, 958)]
    left = mirror(right[::-1], 540)
    body = right + left
    d = p.hand(body, 0.8, True)
    p.raw(f'<path d="{d}" fill="{PAPER}"/>')
    p.raw(f'<clipPath id="cw"><path d="{d}"/></clipPath>')
    y = 958 - (958 - 560) * level
    if level > 0.01:
        water = [(300, y), (780, y - 8), (780, 980), (300, 980)]
        p.raw(f'<g clip-path="url(#cw)"><path d="{poly(water)}" fill="{C2}" filter="url(#spk)"/>'
              f'<path d="{poly(water)}" fill="url(#dots2)"/></g>')
        p.raw(f'<g clip-path="url(#cw)"><path d="{sm(ell(540, y - 4, 200, 16, 14), n=3)}" fill="none" stroke="{INK}" stroke-width="4"/></g>')
    p.raw(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>')
    p.el(p.hand(ell(540, 326, 66, 16, 14), 0.5, True), None, True, 5, base=False)
    # reflets du verre, taillés
    p.raw(f'<path d="{taper_d([(430, 620), (410, 760), (430, 890)], 16)}" fill="{INK}" opacity="0.85"/>')
    p.raw(f'<path d="{taper_d([(470, 380), (468, 470)], 8)}" fill="{INK}" opacity="0.85"/>')
    if level <= 0.01:  # vide : quelques gouttes restées sur la paroi
        for (x, yy, r) in ((560, 930, 9), (600, 900, 6), (500, 870, 5), (640, 820, 4), (470, 940, 6)):
            p.raw(f'<path d="{sm(ell(x, yy, r, r * 1.3, 8), n=3)}" fill="{C2}" stroke="{INK}" stroke-width="2"/>')
    if 0.01 < level < 0.95:  # l'eau frémit comme si on buvait
        motion_lines(p, [((560, y - 40), (585, y - 70)), ((620, y - 34), (650, y - 58)), ((500, y - 36), (480, y - 64))], 4, ink=C2)
    return p.svg()


# ================================================================ PLAN 1 : le journal intime
def desk_bg(stage=3):
    p = Pen(501)
    p.raw(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    for k in range(40):  # veine du bois du bureau
        y = -100 + k * 40
        cut(p, [(-20, y), (300, y + 60 + p.R.uniform(-10, 10)), (700, y + 150), (W + 40, y + 230)], p.R.uniform(3, 7), CREAM)
    # encrier en haut à droite
    p.el(p.hand([(840, 70), (1000, 70), (1010, 210), (830, 210)], 1, True), V, True, 5)
    p.raw(f'<path d="{p.hand([(846, 76), (994, 76), (1004, 204), (836, 204)], 1, True)}" fill="{INK}"/>')
    cut(p, [(862, 96), (866, 190)], 12); cut(p, [(884, 110), (886, 170)], 6)
    p.el(p.hand(ell(920, 66, 50, 18, 14), 0.6, True), None, True, 5)
    # le cahier ouvert : page de droite en gros plan
    page = [(140, 170), (1010, 140), (1040, 1240), (170, 1300)]
    p.raw(f'<path d="{p.hand([(900, 150), (1010, 140), (1040, 1240), (930, 1250)], 2, True)}" fill="{V}" transform="translate({DX * 2},{DY * 2})" filter="url(#spk)"/>')
    p.el(p.hand(page, 2, True), None, True, 6)
    p.raw(f'<path d="{p.hand([(140, 170), (60, 210), (70, 1330), (170, 1300)], 2, True)}" fill="{INK}"/>')  # tranche
    for k in range(14):
        y = 300 + k * 66
        p.line([(220, y + 4 - k * 0.6), (990, y - 12 - k * 0.6)], 2, 1, ink=M)
    p.line([(200, 230), (215, 1250)], 2.4, 1, ink=V)  # marge
    # lignes d'une entrée précédente, illisibles, en bas de page
    for k in range(4):
        y = 1050 + k * 54
        p.line([(240, y), (420 + k * 90, y - 4), (640 + (k % 2) * 200, y - 8)], 5, 3, dash="34 10 6 12")
    txt = [("8 mai.", 250, 400, 132, -2), ("Quelle journée", 250, 560, 96, -2.4), ("admirable !", 250, 700, 96, -2.4)]
    shown = {0: [("8", 0)], 1: [("8 mai.", 0)], 2: [("8 mai.", 0), ("Quelle journée", 1)], 3: [("8 mai.", 0), ("Quelle journée", 1), ("admirable !", 2)]}[min(stage, 3)]
    for st, k in shown:
        _, x, y, fs, r = txt[k]
        p.raw(f'<text x="{x}" y="{y}" font-family="Cardo, serif" font-style="italic" font-size="{fs}" fill="{INK}" transform="rotate({r} {x} {y})">{st}</text>')
    if stage >= 3:
        p.line([(250, 730), (480, 722), (700, 708)], 5, 2)
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#papier)"/>')
    return p.svg()


def writing(stage):
    # plume d'oie : se place au bout du dernier mot écrit
    nib = {0: (330, 392), 1: (660, 380), 2: (900, 532), 3: (760, 680)}[min(stage, 3)]
    return quill_at(*nib)


def quill_at(nx, ny):
    """La plume d'oie du narrateur, la pointe en (nx, ny) (plans 2, 23, 31)."""
    p = Pen(502)
    a = math.radians(-58)
    tip = (nx, ny)
    end = (nx + math.cos(a) * 760, ny + math.sin(a) * 760)
    mid = (nx + math.cos(a) * 380 + 30, ny + math.sin(a) * 380 + 20)
    vane = taper_d([tip, mid, end], 120, "end")
    p.raw(f'<path d="{vane}" fill="{V}" transform="translate({DX},{DY})" filter="url(#spk)"/>')
    p.raw(f'<path d="{vane}" fill="{CREAM}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
    for k in range(4, 22):  # barbes de la plume
        t = k / 22
        bx, by = tip[0] + (end[0] - tip[0]) * t, tip[1] + (end[1] - tip[1]) * t
        L = 70 * min(1, t * 2.2)
        p.line([(bx, by), (bx + math.cos(a + 2.2) * L, by + math.sin(a + 2.2) * L)], 2.4, 1)
        p.line([(bx, by), (bx + math.cos(a - 2.0) * L * 0.8, by + math.sin(a - 2.0) * L * 0.8)], 2.4, 1)
    p.line([tip, end], 6, 0.6)
    p.raw(f'<path d="M{nx},{ny} l18,-34 l14,8 z" fill="{INK}"/>')
    return p.svg()


# ================================================================ PLAN 2 : la maison au bord de la Seine
def landscape_bg(far_ship=False):
    p = Pen(601)
    sky(p, 560, sun=(830, 210, 80))
    # rive lointaine, collines
    hills = [(-20, 560), (200, 510), (420, 540), (650, 495), (900, 530), (W + 20, 505), (W + 20, 640), (-20, 640)]
    p.el(p.hand(hills, 2, True), M, False, 0)
    p.raw(f'<path d="{p.hand(hills, 2, True)}" fill="{INK}"/>')
    gouge_rows(p, -20, W + 20, 560, 630, 18, 3, 6, seg=(30, 90), holes=(20, 80))
    # la Seine
    river = [(-20, 640), (W + 20, 636), (W + 20, 880), (-20, 890)]
    p.el(p.hand(river, 2, True), M, True, 6, offset=False)
    for k in range(12):
        y = 660 + k * 19
        x = p.R.uniform(-60, 0)
        while x < W:
            L = p.R.uniform(40, 160)
            p.raw(f'<path d="{taper_d([(x, y), (x + L / 2, y - 3), (x + L, y)], 3 + k * 0.5)}" fill="{INK}"/>')
            x += L + p.R.uniform(30, 120)
    if far_ship:
        sx, sy = 860, 650
        p.raw(f'<path d="{p.hand([(sx - 50, sy), (sx + 50, sy), (sx + 40, sy + 12), (sx - 44, sy + 12)], 0.4, True)}" fill="{INK}"/>')
        for mx in (sx - 28, sx, sx + 28):
            p.raw(f'<path d="M{mx},{sy} L{mx},{sy - 70}" stroke="{INK}" stroke-width="3"/>')
            for j in range(3):
                p.raw(f'<path d="{sm([(mx - 14 + j, sy - 66 + j * 22), (mx + 14 - j, sy - 66 + j * 22), (mx + 12 - j, sy - 48 + j * 22), (mx - 12 + j, sy - 48 + j * 22)], n=3)}" fill="{CREAM}" stroke="{INK}" stroke-width="2"/>')
    # la pelouse, taillée en herbes claires
    p.raw(f'<path d="{p.hand([(-20, 880), (W + 20, 870), (W + 20, H + 20), (-20, H + 20)], 2, True)}" fill="{INK}"/>')
    p.raw(f'<path d="{p.hand([(-20, 900), (W + 20, 890), (W + 20, H + 20), (-20, H + 20)], 2, True)}" fill="url(#dots1)" opacity="0.55"/>')
    grass(p, -20, W + 20, 910, H + 30, 420)
    # peupliers le long de la rive droite
    for (x, base, h) in ((640, 900, 470), (735, 905, 540), (835, 900, 500), (935, 910, 560), (1030, 905, 470)):
        pts = [(x, base - h), (x + 34, base - h * 0.7), (x + 40, base - h * 0.3), (x + 18, base), (x - 18, base), (x - 40, base - h * 0.3), (x - 34, base - h * 0.7)]
        p.raw(f'<path d="{p.hand(pts, 2, True)}" fill="{V}" transform="translate({DX},{DY})" filter="url(#spk)"/>')
        p.raw(f'<path d="{p.hand(pts, 2, True)}" fill="{INK}" stroke="{CREAM}" stroke-width="3"/>')
        for k in range(9):
            yy = base - h * (0.12 + k * 0.09)
            ww = 30 * math.sin(math.pi * (yy - (base - h)) / h)
            cut(p, [(x - ww, yy), (x, yy - 16), (x + ww * 0.8, yy - 4)], 5)
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#papier)"/>')
    return p.svg()


def house(smoke=True):
    """Maison normande à colombages, au premier plan à gauche. smoke : la fumée de beau temps (pas la nuit de l'incendie)."""
    p = Pen(602)
    x0, x1, yb, yt = 60, 520, 980, 690
    p.raw(f'<path d="{p.hand([(x0, yt + 120), (x1, yt + 120), (x1, yb), (x0, yb)], 1.5, True)}" fill="{V}" transform="translate({DX * 1.5},{DY * 1.5})" filter="url(#spk)"/>')
    p.el(p.hand([(x0, yt), (x1, yt), (x1, yb), (x0, yb)], 1.5, True), None, True, 6)
    # colombages
    for x in range(x0, x1 + 1, 76):
        p.raw(f'<path d="{p.hand([(x - 8, yt), (x + 8, yt), (x + 9, yb), (x - 9, yb)], 1.2, True)}" fill="{INK}"/>')
    p.raw(f'<path d="{p.hand([(x0, 828), (x1, 822), (x1, 842), (x0, 848)], 1, True)}" fill="{INK}"/>')
    for k in range(6):
        xa = x0 + k * 76
        p.raw(f'<path d="{taper_d([(xa + 6, 832), (xa + 70, yt + 6)], 12, "x")}" fill="{INK}"/>')
    # fenêtres et porte
    for (wx, wy) in ((150, 880), (390, 880), (150, 730), (310, 730)):
        p.el(p.hand([(wx, wy), (wx + 60, wy), (wx + 60, wy + 70), (wx, wy + 70)], 0.6, True), M, True, 5)
        p.line([(wx + 30, wy), (wx + 30, wy + 70)], 4, 0.4); p.line([(wx, wy + 35), (wx + 60, wy + 35)], 4, 0.4)
    p.raw(f'<path d="{p.hand([(270, yb), (270, 880), (340, 880), (340, yb)], 0.6, True)}" fill="{INK}"/>')
    # toit d'ardoise très pentu, cheminée
    roof = [(x0 - 40, yt + 6), (290, 420), (x1 + 40, yt + 6)]
    p.raw(f'<path d="{p.hand(roof, 1.4, True)}" fill="{V}" transform="translate({DX},{DY})" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(roof, 1.4, True)}" fill="{INK}"/>')
    for k in range(1, 9):
        y = 420 + k * 32
        half = (y - 420) / (yt - 420) * 300
        cut(p, [(290 - half + 10, y), (290 + half - 10, y)], 5)
    p.raw(f'<path d="{p.hand([(400, 470), (440, 470), (440, 560), (400, 540)], 0.6, True)}" fill="{INK}" stroke="{CREAM}" stroke-width="3"/>')
    if smoke:  # fumée de beau temps
        p.line([(420, 450), (400, 400), (430, 350), (410, 300)], 8, 2, ink=CREAM)
    return p.svg()


# ================================================================ PLAN 3 : le trois-mâts brésilien
def river_bg(refl=True):
    """Le fleuve (plans 4 et 6). refl : reflet des voiles du trois-mâts au milieu du fleuve."""
    p = Pen(701)
    sky(p, 520)
    p.raw(f'<path d="{p.hand([(-20, 520), (W + 20, 515), (W + 20, 600), (-20, 600)], 2, True)}" fill="{INK}"/>')
    for (x, h) in ((80, 140), (180, 170), (900, 160), (1000, 130)):
        pts = [(x, 600 - h), (x + 22, 600 - h * 0.6), (x + 14, 600), (x - 14, 600), (x - 22, 600 - h * 0.6)]
        p.raw(f'<path d="{p.hand(pts, 1, True)}" fill="{INK}" stroke="{CREAM}" stroke-width="2.5"/>')
    river = [(-20, 600), (W + 20, 596), (W + 20, H + 20), (-20, H + 20)]
    p.el(p.hand(river, 2, True), M, True, 5, offset=False)
    for k in range(26):
        y = 620 + k * 28 + k * k * 0.6
        x = p.R.uniform(-80, 0)
        while x < W:
            L = p.R.uniform(50, 200)
            p.raw(f'<path d="{taper_d([(x, y), (x + L / 2, y - 4), (x + L, y)], 3 + k * 0.7)}" fill="{INK}"/>')
            x += L + p.R.uniform(30, 120)
    # reflet blanc des voiles
    for k in range(10 if refl else 0):
        y = 860 + k * 26
        x = 420 + p.R.uniform(-60, 60)
        cut(p, [(x, y), (x + 120 + p.R.uniform(-40, 40), y + 2)], 10 - k * 0.6)
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#papier)"/>')
    return p.svg()


def ship(step):
    p = Pen(702)
    ox = -40 + step * 16
    g = []
    hull = [(160, 820), (900, 810), (850, 900), (230, 910)]
    hull = [(x + ox, y) for x, y in hull]
    p.raw(f'<path d="{p.hand(hull, 1.2, True)}" fill="{V}" transform="translate({DX},{DY})" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(hull, 1.2, True)}" fill="{INK}"/>')
    cut(p, [(200 + ox, 850), (540 + ox, 846), (880 + ox, 838)], 10)
    for k in range(9):
        p.raw(f'<rect x="{260 + ox + k * 64}" y="862" width="18" height="14" fill="{CREAM}"/>')
    p.line([(900 + ox, 810), (1010 + ox, 760)], 6, 0.5)  # beaupré
    masts = [(300, 300), (520, 210), (740, 320)]
    for mx, top in masts:
        mx += ox
        p.line([(mx, 815), (mx, top)], 8, 0.6)
        n = 4 if top < 250 else 3
        for j in range(n):
            y0 = top + 40 + j * 118
            wd = 140 + j * 34
            sail = [(mx - wd / 2, y0), (mx + wd / 2, y0), (mx + wd / 2 + 10, y0 + 70), (mx + wd / 2 - 4, y0 + 104), (mx - wd / 2 + 4, y0 + 104), (mx - wd / 2 - 10, y0 + 70)]
            p.el(p.hand(sail, 1, True), M if j == n - 1 else None, True, 4)
            p.line([(mx - wd / 2 - 16, y0), (mx + wd / 2 + 16, y0)], 5, 0.5)
            p.line([(mx - wd / 4, y0 + 20), (mx - wd / 4 + 6, y0 + 96)], 2, 1, ink=M)
        p.raw(f'<path d="M{mx},{top} l46,10 l-46,14 z" fill="{V}" stroke="{INK}" stroke-width="2"/>')  # flamme
    for (a, b) in (((300 + ox, 300), (160 + ox, 820)), ((520 + ox, 210), (300 + ox, 300)), ((520 + ox, 210), (740 + ox, 320)), ((740 + ox, 320), (1010 + ox, 760))):
        p.line([a, b], 2.4, 0.8)
    return p.svg()


# ================================================================ PLAN 4 : il le salue
def lawn_bg():
    return landscape_bg(far_ship=True)


def saluting(pose):
    p = Pen(801)
    # redingote noire, liseré violet en contre-jour
    coat = [(300, 760), (420, 720), (560, 730), (690, 760), (760, 900), (790, H + 30), (260, H + 30), (270, 980)]
    p.raw(f'<path d="{p.hand(coat, 1.2, True)}" fill="{V}" transform="translate({-DX},{-DY * 0.6})" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(coat, 1.2, True)}" fill="{INK}"/>')
    for (a, b, c, w) in (((470, 760), (500, 1000), (480, 1360), 9), ((560, 760), (600, 960), (640, 1360), 7), ((330, 900), (320, 1100), (330, 1360), 6), ((700, 900), (720, 1100), (740, 1360), 5)):
        cut(p, [a, b, c], w)
    # col cassé blanc et cravate
    p.el(p.hand([(470, 700), (600, 690), (610, 760), (470, 770)], 0.6, True), None, True, 4)
    p.raw(f'<path d="{p.hand([(520, 750), (560, 748), (580, 820), (540, 860), (510, 820)], 0.6, True)}" fill="{V}" stroke="{INK}" stroke-width="4"/>')
    # visage de profil, tourné vers le fleuve
    face = [(470, 690), (450, 600), (445, 520), (470, 440), (540, 395), (610, 410), (650, 460), (660, 505), (700, 570), (668, 588), (676, 612), (662, 640), (664, 668), (640, 700), (600, 712), (560, 706)]
    p.el(p.hand(face, 0.8, True), None, True, 5)
    shade = [(470, 690), (452, 600), (470, 560), (520, 610), (560, 690), (600, 712), (560, 706)]
    p.raw(f'<path d="{sm(shade, n=4)}" fill="{V}" filter="url(#spk)"/>')
    hair = [(452, 610), (440, 500), (470, 420), (540, 382), (620, 395), (650, 440), (612, 432), (560, 430), (520, 470), (505, 540), (490, 610)]
    p.raw(f'<path d="{p.hand(hair, 0.8, True)}" fill="{INK}"/>')
    p.el(p.hand(ell(510, 560, 22, 34, 10), 0.5, True), None, True, 4, base=False)
    p.line([(600, 470), (640, 476)], 7, 0.6)  # sourcil
    p.raw(f'<path d="{sm([(604, 500), (622, 490), (640, 500), (622, 506)], n=3)}" fill="{INK}"/>')
    mous = [(600, 620), (640, 604), (672, 606), (700, 626), (690, 640), (660, 630), (636, 640), (610, 646), (590, 640)]
    p.raw(f'<path d="{p.hand(mous, 0.6, True)}" fill="{INK}"/>')
    for k in range(5):
        cut(p, [(612 + k * 14, 614), (618 + k * 14, 632)], 2.6)
    p.line([(560, 650), (590, 680)], 3, 0.6)  # pli de la joue
    # bras levé, main ouverte qui salue
    hy = 420 if pose else 480
    hx = 860 if pose else 880
    arm = [(650, 780), (780, 640), (hx - 10, hy + 70)]
    p.raw(f'<path d="{taper_d(arm, 120, "x")}" fill="{V}" transform="translate({-DX},{-DY * 0.6})" filter="url(#spk)"/>')
    p.raw(f'<path d="{taper_d(arm, 120, "x")}" fill="{INK}"/>')
    cut(p, [(700, 740), (780, 660), (hx - 20, hy + 90)], 6)
    p.el(p.hand([(hx - 50, hy + 80), (hx + 30, hy + 70), (hx + 22, hy + 100), (hx - 40, hy + 108)], 0.5, True), None, True, 4)  # manchette
    palm = [(hx - 40, hy + 76), (hx - 50, hy + 10), (hx - 44, hy - 60), (hx - 30, hy - 60), (hx - 26, hy - 4), (hx - 18, hy - 78), (hx - 2, hy - 78), (hx, hy - 6),
            (hx + 10, hy - 72), (hx + 26, hy - 70), (hx + 22, hy), (hx + 36, hy - 48), (hx + 50, hy - 44), (hx + 36, hy + 30), (hx + 26, hy + 76)]
    p.el(p.hand(palm, 0.5, True), None, True, 5)
    p.line([(hx - 30, hy + 60), (hx + 20, hy + 40)], 3, 0.5)
    # petits traits de joie
    for (a, b) in (((hx + 70, hy - 80), (hx + 110, hy - 110)), ((hx + 80, hy - 20), (hx + 130, hy - 24)), ((hx - 90, hy - 90), (hx - 120, hy - 126))):
        p.line([a, b], 7, 0.5, ink=CREAM)
    return p.svg()


# ================================================================ PLAN 6 (h5) : le bateau s'éloigne, un frisson passe sur l'eau
def ship_pos(t):
    s = 1 / (1 + 5.5 * t)
    return s, 665 + (930 - 665) * (1 - s), 604 + (860 - 604) * s     # échelle, point de flottaison


def ship_far(t):
    """Le trois-mâts du plan 4 qui s'éloigne vers l'amont (droite, horizon) : échelle en perspective."""
    p = Pen(702)
    s, wx, wy = ship_pos(t)
    p.raw(f'<g transform="translate({wx:.1f} {wy:.1f}) scale({s:.3f}) translate(-665 -860)">')
    p.raw(ship(7.5))
    p.raw('</g>')
    return p.svg()


def ripple(t):
    """Le frisson : quelque chose nage sous la surface, du bateau vers la rive. On ne voit que le sillage."""
    p = Pen(703)
    s, wx, wy = ship_pos(t)
    for k in range(6):        # reflet des voiles, qui suit le bateau
        y = wy + 34 * s + k * 26 * s
        cut(p, [(wx - 150 * s, y), (wx + 110 * s, y + 2)], max(2, (11 - k) * s), CREAM)
    if t < 0.1:
        return p.svg()
    # des ronds dans l'eau, un à un, du bateau vers la rive : comme des pas sur le fleuve
    x0, y0, x1, y1 = 720, 700, 360, 1190
    for k in range(8):
        tk = 0.1 + k * 0.105
        age = t - tk
        if age < 0:
            break
        f = k / 7
        cx, cy = x0 + (x1 - x0) * f + (22 if k % 2 else -22), y0 + (y1 - y0) * f
        sc = 0.45 + 0.9 * (cy - y0) / (y1 - y0)                # perspective
        for j in range(2):
            r = (12 + 44 * min(1, age * 3.2) + j * 24) * sc
            if j and age < 0.06 * j:
                continue
            sw = max(1.5, (8 - j * 2) * sc * (1.15 - min(0.6, age * 0.9)))
            ring = ell(cx, cy, r * 1.6, r * 0.4, 18)
            da = f'{28 * sc:.0f} {12 * sc:.0f}'
            p.raw(f'<path d="{p.hand(ring, 1, True)}" fill="none" stroke="{V}" stroke-width="{sw:.1f}" stroke-dasharray="{da}" transform="translate({DX * 0.8},{DY * 0.8})"/>')
            p.raw(f'<path d="{p.hand(ring, 1, True)}" fill="none" stroke="{CREAM}" stroke-width="{sw:.1f}" stroke-dasharray="{da}"/>')
        if age < 0.12:            # l'éclaboussure au moment où « ça » touche l'eau
            for m in range(5):
                a2 = math.radians(-160 + m * 35)
                cut(p, [(cx + math.cos(a2) * 18 * sc, cy - 10 * sc + math.sin(a2) * 10 * sc), (cx + math.cos(a2) * 46 * sc, cy - 14 * sc + math.sin(a2) * 34 * sc)], 6 * sc, CREAM, "start")
    return p.svg()


# ================================================================ PLAN 7 (h6) : la fièvre
def fever_bg():
    """La chambre, en plan rapproché sur le mur et la fenêtre (même décor que le hook, jour gris)."""
    p = Pen(451)
    p.raw(f'<rect width="{W}" height="{H}" fill="{INK}"/><g transform="translate(150 300) scale(1.6) translate(-150 -300)">')
    room_wall(p, "day")
    p.raw('</g>')
    p.raw(grain())
    return p.svg()


def fever_heat(i):
    """Ondes de chaleur autour de la tête, taillées dans le mur (décor, pas sticker)."""
    p = Pen(611 + i)
    for k in range(7):
        a = math.radians(-160 + k * 26)
        r0 = 330 + (i % 2) * 14
        pts = []
        for j in range(5):
            r = r0 + j * 30
            pts.append((560 + math.cos(a) * r + (8 if j % 2 else -8), 500 + math.sin(a) * r))
        cut(p, pts, 7, V)
    return p.svg()


def fever_portrait(i):
    p = Pen(612)
    sh = (-5, 3) if i % 2 else (5, -3)                        # frisson de fièvre, qui se répète
    group(p, place(540 + sh[0], 540 + sh[1], 1.45, 8), narrator, eye="half", brow="worry", sweat=True, flush=True)
    return p.svg()


# ================================================================ PLAN 8 (h7) : il ne dort plus
ZOOM8 = "translate(380 700) scale(1.3) translate(-380 -700)"
def bed_side_bg():
    """La chambre la nuit (même mur, même fenêtre, même lune), le lit au premier plan."""
    p = Pen(451)
    p.raw(f'<rect width="{W}" height="{H}" fill="{INK}"/><g transform="{ZOOM8}">')
    room_wall(p, "night")
    # tête de lit en bois, chantournée
    hb = [(10, 1120), (6, 700), (40, 620), (120, 600), (160, 640), (170, 1120)]
    p.raw(f'<path d="{p.hand(hb, 1.2, True)}" fill="{V}" transform="translate({DX * 1.5},{DY})" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(hb, 1.2, True)}" fill="{INK}" stroke="{PAPER}" stroke-width="6"/>')
    for k in range(3):
        cut(p, [(46 + k * 34, 690 - k * 6), (44 + k * 34, 900), (48 + k * 34, 1090)], 5)
    # le cadre du lit et le plancher
    p.raw(f'<path d="{p.hand([(110, 980), (W + 20, 970), (W + 20, 1110), (110, 1120)], 1.5, True)}" fill="{INK}" stroke="{PAPER}" stroke-width="5"/>')
    for k in range(9):
        cut(p, [(150 + k * 110, 1010), (230 + k * 110, 1008)], 6)
    p.raw(f'<path d="{p.hand([(-20, 1120), (W + 20, 1110), (W + 20, H + 20), (-20, H + 20)], 1.5, True)}" fill="{INK}"/>')
    gouge_rows(p, -20, W + 20, 1150, H, 30, 3, 8, seg=(120, 300), holes=(10, 40))
    p.raw('</g>')
    p.raw(grain())
    return p.svg()


def lying_awake(i):
    """Il ne dort plus : assis dans son lit, adossé à l'oreiller, la tête renversée, les yeux grands ouverts au plafond."""
    p = Pen(621)
    p.raw(f'<g transform="{ZOOM8}">')
    p.el(p.hand([(330, 640), (640, 600), (700, 760), (660, 980), (320, 990), (300, 800)], 1.2, True), "url(#dots2)", True, 6)   # oreiller
    p.line([(360, 700), (420, 820), (400, 940)], 3, 1.5)
    p.raw('<clipPath id="lit"><rect x="-200" y="-200" width="1500" height="1210"/></clipPath><g clip-path="url(#lit)">')
    group(p, place(560, 520, 1.0, -16), narrator, eye="wide", brow="calm")
    p.raw('</g>')
    # le drap remonté sur les jambes, genoux pliés
    sheet = [(330, 950), (560, 935), (740, 905), (850, 800), (940, 760), (1020, 820), (1110, 900), (1110, 1020), (300, 1020)]
    p.el(p.hand(sheet, 1.4, True), V, True, 6)
    for k in range(7):
        x = 380 + k * 100
        top = 935 if x < 760 else (800 if x < 1000 else 880)
        p.line([(x, top + 12), (x - 12, 1010)], 5, 2, ink=M)
    p.el(p.hand([(320, 950), (600, 930), (620, 968), (330, 985)], 1, True), None, True, 5)   # revers du drap
    # main posée sur le drap, à plat, tendue
    hx, hy = 660, 930
    hand = [(hx - 60, hy + 6), (hx - 10, hy - 22), (hx + 40, hy - 30), (hx + 70, hy - 22), (hx + 74, hy - 8), (hx + 30, hy + 4), (hx + 10, hy + 22), (hx - 50, hy + 26)]
    p.el(p.hand(hand, 0.6, True), None, True, 5)
    for k in range(3):
        p.line([(hx + 26 + k * 8, hy - 26 + k * 6), (hx + 70, hy - 18 + k * 8)], 2.5, 0.3)
    p.raw('</g>')
    return p.svg()


def moon_on_eye(i):
    """Le rayon de lune qui tombe sur l'œil ouvert (décor, au-dessus du fond)."""
    p = Pen(622)
    p.raw(f'<g transform="{ZOOM8}">')
    for k in range(3):
        cut(p, [(250 + k * 18, 540), (300 + k * 22, 610)], 3 + (i % 2), M)
    p.raw('</g>')
    return p.svg()


# ================================================================ PLAN 9 (h8) : plongée, le drap s'enfonce
def bed_top_bg():
    """Vue d'au-dessus : plancher de la chambre, coin de la table de nuit (la carafe), lit, rayon de lune."""
    p = Pen(631)
    p.raw(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    for k in range(9):        # lames du plancher
        x = -40 + k * 140
        cut(p, [(x, -20), (x + 6, 700), (x + 2, H + 20)], 5)
        for j in range(3):
            y = p.R.uniform(100, 1250)
            cut(p, [(x + 18, y), (x + 120, y + 2)], 3)
    # table de nuit vue de dessus + carafe (cercle) et verre
    tb = [(892, 120), (1090, 112), (1094, 400), (896, 408)]
    p.el(p.hand(tb, 1.2, True), V, True, 6)
    p.el(p.hand(ell(985, 250, 70, 70, 16), 1, True), "url(#dots2)", True, 5)
    p.el(p.hand(ell(985, 250, 26, 26, 12), 0.6, True), None, True, 4)
    p.el(p.hand(ell(940, 360, 26, 26, 12), 0.6, True), None, True, 4)
    # le lit : cadre et matelas
    frame = [(160, 90), (850, 80), (866, 1330), (140, 1340)]
    p.raw(f'<path d="{p.hand(frame, 1.5, True)}" fill="{V}" transform="translate({DX * 1.5},{DY * 1.5})" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(frame, 1.5, True)}" fill="{INK}" stroke="{PAPER}" stroke-width="7"/>')
    for k in range(3):
        cut(p, [(190 + k * 14, 140), (180 + k * 14, 1290)], 4)
        cut(p, [(830 - k * 14, 130), (844 - k * 14, 1290)], 4)
    # rayon de lune en biais sur le lit
    for k in range(11):
        x = -100 + k * 44
        cut(p, [(x, 260), (x + 520, 1100)], 3.5)
    p.raw(grain())
    return p.svg()


def pressed_sheet(t):
    """t de 0 à 1 : un creux se forme sur la poitrine (quelqu'un s'assoit), les plis convergent, il étouffe."""
    p = Pen(632)
    e = t * t * (3 - 2 * t)
    cx, cy = 530, 700
    p.el(p.hand([(250, 150), (800, 140), (820, 420), (240, 430)], 1.2, True), "url(#dots2)", True, 6)   # oreiller
    pinch = 40 * e
    sheet = [(230, 470), (530, 455), (830, 470), (836 - pinch, 700), (850, 1000), (860, 1300), (200, 1310), (210, 1000), (224 + pinch, 700)]
    sd = p.hand(sheet, 1.4, True)
    p.el(sd, None, True, 7)
    p.raw(f'<clipPath id="sh"><path d="{sd}"/></clipPath><g clip-path="url(#sh)">')
    for k in range(7):        # rayures du drap, tirées vers le creux
        x = 280 + k * 80
        bend = (cx - x) * 0.5 * e
        p.line([(x, 480), (x + bend * 0.5, cy - 120), (x + bend, cy), (x + bend * 0.5, cy + 160), (x, 1290)], 5, 1.5, ink=M)
    if e > 0.02:
        rx, ry = 180 * e, 115 * e
        # l'ombre du creux : violet plein décalé, trame plus dense au fond, hachures au plus creux
        p.raw(f'<path d="{p.hand(ell(cx, cy, rx, ry, 18), 1, True)}" fill="{V}" filter="url(#spk)" opacity="0.85"/>')
        p.raw(f'<path d="{p.hand(ell(cx + 12, cy + 10, rx * 0.65, ry * 0.62, 16), 1, True)}" fill="url(#dots1b)"/>')
        p.raw(f'<path d="{p.hand(ell(cx + 18, cy + 16, rx * 0.34, ry * 0.32, 12), 1, True)}" fill="url(#hatch1)"/>')
        p.raw(f'<path d="{sm([(cx - rx * 0.9, cy - ry * 0.3), (cx - rx * 0.2, cy - ry * 0.95), (cx + rx * 0.7, cy - ry * 0.7)], False, n=5)}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
        for k in range(14):   # plis du tissu tirés vers le creux : courbes, fins au loin, épais au bord du creux
            a = math.radians(k * (360 / 14) + 9 + (k % 3) * 6)
            reach = (0.9 + 1.1 * e) * (1.25 if k % 2 else 0.85)
            a1 = (cx + math.cos(a) * rx * 0.95, cy + math.sin(a) * ry * 0.95)
            a2 = (cx + math.cos(a + 0.28) * (rx + 150 * reach), cy + math.sin(a + 0.28) * (ry + 120 * reach))
            am = ((a1[0] + a2[0]) / 2 + math.cos(a + 1.6) * 18, (a1[1] + a2[1]) / 2 + math.sin(a + 1.6) * 18)
            p.raw(f'<path d="{taper_d([a2, am, a1], 3 + 6 * e, "end")}" fill="{INK}"/>')
            p.raw(f'<path d="{taper_d([a2, am, a1], 8 + 8 * e, "end")}" fill="url(#dots1)" transform="translate(10,6)" opacity="0.7"/>')
    p.raw('</g>')
    # revers du drap et poings crispés
    p.el(p.hand([(225, 460), (835, 460), (840, 520), (220, 530)], 1, True), None, True, 6)
    for (hx, hy) in ((360, 500), (700, 500)):
        clench = 6 * e
        fist = [(hx - 46, hy + 12), (hx - 42, hy - 30 - clench), (hx - 12, hy - 46 - clench), (hx + 24, hy - 44 - clench), (hx + 48, hy - 24), (hx + 50, hy + 10), (hx + 22, hy + 30), (hx - 22, hy + 30)]
        p.el(p.hand(fist, 0.6, True), None, True, 5)
        for k in range(3):
            p.line([(hx - 20 + k * 22, hy - 42 - clench), (hx - 16 + k * 22, hy - 18)], 3, 0.4)
    group(p, place(520, 300, 0.78, -6), head, eye="wide", brow="worry", mouth="open" if e > 0.4 else None)
    n = int(1 + 6 * e)        # il étouffe : traits de choc de plus en plus nombreux
    pairs = []
    for k in range(n):
        a = math.radians(-70 + k * 22)
        pairs.append(((720 + math.cos(a) * 60, 300 + math.sin(a) * 90), (720 + math.cos(a) * 110, 300 + math.sin(a) * 150)))
    motion_lines(p, pairs, 6)
    return p.svg()


# ================================================================ PLAN 10 (h9) : au matin, la carafe vide (variante du hook)
INSERT = (1.28, 560, 880)       # même décor que le hook, resserré sur la table


def carafe_insert(i):
    p = Pen(641)
    p.raw(f'<g transform="translate(560 880) scale(1.28) translate(-560 -880)">')
    p.raw(carafe(0.0))
    # la trace : un cerne d'eau séché sur la table, au pied de la carafe
    p.raw('</g>')
    return p.svg()


def table_ring(i):
    """Décor : auréole d'eau séchée sur la table et poussière de lumière dans le rayon (au-dessus du fond)."""
    p = Pen(642 + i)
    p.raw(f'<path d="{p.hand(ell(560, 1000, 290, 26, 18), 2, True)}" fill="none" stroke="{M}" stroke-width="6" stroke-dasharray="60 14 20 10"/>')
    for k in range(14):
        x, y = p.R.uniform(250, 700), p.R.uniform(250, 800)
        p.raw(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{p.R.uniform(2, 4.5):.1f}" fill="{PAPER}"/>')
    return p.svg()


# ================================================================ PLAN 11 (h10) : il fixe la carafe
def staring(i):
    p = Pen(651)
    group(p, place(300, 600, 1.3, 9), narrator, eye="wide", brow="up")
    return p.svg()


def small_carafe(i):
    p = Pen(652)
    p.raw(f'<g transform="translate(790 958) scale(0.5) translate(-540 -958)">')
    p.raw(carafe(0.0))
    p.raw('</g>')
    return p.svg()


# ================================================================ PLAN 12 (h11) : il emmaillote l'eau, le lait, le vin
def muslin(p, outline, neck_y, cx, opacity=0.88):
    """Mousseline par-dessus un objet : voile crème translucide, plis, ficelle violette au col."""
    pad = [(x + (14 if x > cx else -14), y + (10 if y > neck_y + 40 else -12)) for x, y in outline]
    d = p.hand(pad, 2.2, True)
    p.raw(f'<path d="{d}" fill="{PAPER}" opacity="{opacity}"/>')
    p.raw(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
    ys = [y for _, y in outline]
    top, bot = min(ys) - 30, max(ys) + 14
    xs = [x for x, _ in outline]
    for k in range(5):        # plis verticaux
        x = min(xs) + (max(xs) - min(xs)) * (k + 0.5) / 5
        p.line([(x, neck_y + 30), (x + (k - 2) * 8, (neck_y + bot) / 2), (x + (k - 2) * 18, bot)], 2.6, 2)
    # le nœud qui dépasse au-dessus du col
    p.el(p.hand([(cx - 36, neck_y + 8), (cx - 22, top), (cx + 4, top - 26), (cx + 30, top + 4), (cx + 36, neck_y + 8)], 1.5, True), None, True, 4)
    p.line([(cx - 48, neck_y + 14), (cx + 48, neck_y + 8)], 6, 0.8, ink=V)
    p.line([(cx + 40, neck_y + 10), (cx + 70, neck_y + 40)], 5, 0.8, ink=V)
    p.line([(cx + 34, neck_y + 12), (cx + 48, neck_y + 52)], 5, 0.8, ink=V)
    p.raw(f'<path d="{d}" fill="url(#dots2)" opacity="0.25"/>')


def wrapping(stage):
    """stage 0 : tout est nu ; 1 : l'eau ; 2 : le lait ; 3 : le vin."""
    p = Pen(661)
    base = 1150
    # -- carafe d'eau (gauche)
    car = [(330, 760), (326, 840), (380, 900), (410, 1000), (390, 1110), (350, base), (210, base), (170, 1110), (150, 1000), (180, 900), (234, 840), (230, 760)]
    p.el(p.hand(car, 0.8, True), None, True, 6)
    p.raw(f'<clipPath id="cc"><path d="{sm(car, n=4)}"/></clipPath>')
    wat = [(120, 940), (440, 932), (440, base + 20), (120, base + 20)]
    p.raw(f'<g clip-path="url(#cc)"><path d="{poly(wat)}" fill="{M}" filter="url(#spk)"/><path d="{poly(wat)}" fill="url(#dots2)"/></g>')
    p.line(car, 6, 0.6, close=True)
    p.raw(f'<path d="{taper_d([(200, 960), (192, 1060), (206, 1120)], 12)}" fill="{INK}" opacity="0.8"/>')
    if stage >= 1:
        muslin(p, car, 770, 280)
    # -- verre de lait (milieu)
    gl = [(470, 900), (640, 896), (624, base), (488, base)]
    p.el(p.hand(gl, 0.8, True), None, True, 6)
    p.raw(f'<path d="{p.hand([(478, 930), (632, 926), (624, base - 6), (488, base - 6)], 0.6, True)}" fill="{WHITE}"/>')
    p.line([(478, 930), (632, 926)], 4, 0.6)
    p.line([(492, 940), (500, 1130)], 6, 0.6, ink=M)
    p.line(gl, 6, 0.6, close=True)
    if stage >= 2:
        muslin(p, gl, 900, 556)
    # -- bouteille de vin (droite)
    bt = [(790, 640), (840, 640), (842, 760), (890, 840), (900, base), (730, base), (740, 840), (788, 760)]
    p.raw(f'<path d="{p.hand(bt, 0.8, True)}" fill="{V}" transform="translate({DX},{DY})" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(bt, 0.8, True)}" fill="{INK}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>')
    cut(p, [(756, 880), (752, 1000), (760, 1120)], 14)
    p.el(p.hand([(752, 960), (878, 958), (880, 1060), (750, 1062)], 0.6, True), None, True, 4)   # étiquette
    p.line([(770, 990), (860, 988)], 3, 0.8); p.line([(770, 1020), (840, 1018)], 3, 0.8)
    p.el(p.hand([(786, 610), (844, 610), (842, 646), (788, 646)], 0.6, True), V, True, 4)          # bouchon
    if stage >= 3:
        muslin(p, bt, 650, 815)
    # -- le linge plié, qui diminue
    if stage < 3:
        for k in range(3 - stage):
            y = 1200 - k * 22
            p.el(p.hand([(560, y), (900, y - 6), (910, y + 30), (550, y + 34)], 1, True), "url(#dots2)" if k == 0 else None, True, 4)
    return p.svg()



# ================================================================ PLAN 13 (h12) : au réveil, les linges intacts (variante du plan 12 : le matin, la bougie consumée)
# ================================================================ PLAN 14 (h13) : le verre de lait vide sous sa mousseline
def milk_empty(i):
    p = Pen(931)
    p.raw('<g transform="translate(556 1190) scale(2.1) translate(-556 -1150)">')
    gl = [(470, 900), (640, 896), (624, 1150), (488, 1150)]
    p.el(p.hand(gl, 0.8, True), None, True, 5)
    p.line([(482, 930), (630, 926)], 2.6, 0.6, dash="9 7")                 # là où était le lait
    for k, x in enumerate((500, 528, 566, 600, 618)):                       # le film blanc qui a coulé
        L = (40, 90, 60, 120, 50)[k]
        p.raw(f'<path d="{taper_d([(x, 930), (x + 2, 930 + L * 0.5), (x - 1, 930 + L)], 9, "start")}" fill="{WHITE}" stroke="{INK}" stroke-width="1.6"/>')
    p.raw(f'<path d="{p.hand(ell(556, 1138, 60, 9, 14), 0.6, True)}" fill="{WHITE}" stroke="{INK}" stroke-width="2"/>')   # fond blanchi
    p.line([(492, 940), (500, 1130)], 5, 0.6, ink=M)
    p.line(gl, 5, 0.6, close=True)
    muslin(p, gl, 900, 556, opacity=0.42)
    p.raw('</g>')
    return p.svg()


# ================================================================ LE JARDIN (plans 15 et 16)
def garden_bg(wide=False):
    p = Pen(901)
    gouge_sky(p, 620, sun=(840, 190, 64))
    hedge = [(-20, 600), (200, 572), (420, 592), (640, 566), (860, 588), (W + 20, 572), (W + 20, 830), (-20, 830)]
    p.raw(f'<path d="{p.hand(hedge, 2, True)}" fill="{V}" transform="translate({DX},{-DY})" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(hedge, 2, True)}" fill="{INK}"/>')
    for _ in range(90):                                     # feuillage de la haie, taillé
        x, y = p.R.uniform(-10, W + 10), p.R.uniform(610, 810)
        a = p.R.uniform(-0.6, 0.6)
        cut(p, [(x, y), (x + 22 * math.cos(a), y - 10 + 22 * math.sin(a))], 7, None)
    for _ in range(16):                                     # les roses de la haie
        x, y, r = p.R.uniform(30, W - 30), p.R.uniform(630, 790), p.R.uniform(12, 20)
        p.el(p.hand(ell(x, y, r, r * 0.9, 10), 0.8, True), V, True, 3)
        p.line([(x - r * 0.4, y), (x, y - r * 0.4), (x + r * 0.3, y + r * 0.1)], 2.4, 0.3)
    lawn = [(-20, 820), (W + 20, 812), (W + 20, H + 20), (-20, H + 20)]
    p.raw(f'<path d="{p.hand(lawn, 2, True)}" fill="{INK}"/>')
    p.raw(f'<path d="{p.hand([(-20, 840), (W + 20, 832), (W + 20, H + 20), (-20, H + 20)], 2, True)}" fill="url(#dots1)" opacity="0.5"/>')
    grass(p, -20, W + 20, 850, H + 30, 360)
    if wide:                                                # le rosier, petit, au loin : la tige cassée
        for (a, b, c) in (((300, 1180), (290, 1040), (270, 930)), ((300, 1180), (330, 1060), (370, 980)), ((300, 1180), (310, 1080), (318, 1000))):
            cut(p, [a, b, c], 9, None, "x")
        for (x, y, r) in ((268, 920, 22), (374, 970, 18)):
            p.el(p.hand(ell(x, y, r, r * 0.9, 10), 0.8, True), V, True, 3)
        p.raw(f'<path d="M318,1000 l-8,-14 l10,4 l2,-14 l8,12 z" fill="{PAPER}"/>')   # le bout cassé
    p.raw(grain())
    return p.svg()


def rose_head(p, cx, cy, r=70, a=0):
    """Une rose vue de face : pétales crème décalés violet, spirale au cœur, sépales verts."""
    for k in range(5):
        ang = math.radians(a + k * 72 + 18)
        p.raw(f'<path d="{taper_d([(cx, cy), (cx + math.cos(ang) * r * 0.9, cy + math.sin(ang) * r * 0.9 + r * 0.5), (cx + math.cos(ang) * r * 1.25, cy + math.sin(ang) * r * 1.25 + r * 0.6)], r * 0.22, "end")}" fill="{M}" stroke="{INK}" stroke-width="3"/>')
    for k in range(6):
        ang = math.radians(a + k * 60)
        p.el(p.hand(ell(cx + math.cos(ang) * r * 0.48, cy + math.sin(ang) * r * 0.48, r * 0.55, r * 0.42, 12, rot=a + k * 60), 0.8, True), V, True, 4)
    p.el(p.hand(ell(cx, cy, r * 0.52, r * 0.46, 14), 0.8, True), V, True, 4)
    sp = [(cx + math.cos(t * 1.1 + math.radians(a)) * r * (0.42 - t * 0.075), cy + math.sin(t * 1.1 + math.radians(a)) * r * (0.38 - t * 0.068)) for t in range(6)]
    p.line(sp, 4, 0.4)


def leaf(p, x, y, L, ang):
    c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    pts = [(0, 0), (L * 0.3, -L * 0.22), (L * 0.75, -L * 0.16), (L, 0), (L * 0.75, L * 0.15), (L * 0.3, L * 0.2)]
    pts = [(x + u * c - v * s, y + u * s + v * c) for u, v in pts]
    p.el(p.hand(pts, 0.8, True), M, True, 4)
    p.line([pts[0], (x + L * 0.9 * c, y + L * 0.9 * s)], 2.5, 0.5)


def stem(p, pts, w=14, thorns=4):
    p.raw(f'<path d="{taper_d(pts, w, "x")}" fill="{INK}"/>')
    P = crom(pts, 6)
    for k in range(1, thorns + 1):
        i = int(len(P) * k / (thorns + 1))
        (x, y), (x2, y2) = P[i], P[min(i + 1, len(P) - 1)]
        sgn = 1 if k % 2 else -1
        p.raw(f'<path d="M{x:.0f},{y:.0f} l{sgn * 18},{-8} l{-sgn * 10},{12} z" fill="{INK}"/>')


def rose_break(t):
    """Le rosier ; la tige du haut plie, casse, et la rose monte toute seule."""
    p = Pen(941)
    e1 = min(1, t / 0.45) ** 1.5
    snapped = t >= 0.5
    e2 = 0 if not snapped else (lambda u: u * u * (3 - 2 * u))((t - 0.5) / 0.5)
    # tiges latérales, feuilles, bouton
    stem(p, [(520, 1380), (510, 1150), (530, 900), (540, 760)], 20, 5)
    stem(p, [(515, 1080), (430, 960), (380, 850)], 12, 2)
    stem(p, [(528, 980), (640, 880), (720, 790)], 12, 2)
    for (x, y, L, a) in ((510, 1200, 120, 200), (520, 1110, 110, -20), (440, 980, 90, 220), (640, 890, 90, -40), (530, 860, 80, 160)):
        leaf(p, x, y, L, a)
    p.el(p.hand([(366, 850), (380, 800), (398, 848), (382, 870)], 0.6, True), V, True, 4)      # bouton
    rose_head(p, 724, 760, 46, 20)
    # la tige du haut et la rose : pivot sur le nœud (540, 760)
    if not snapped:
        th = 38 * e1
        p.raw(f'<g transform="rotate({th:.1f} 540 760)">')
        stem(p, [(540, 760), (548, 660), (556, 560)], 12, 2)
        leaf(p, 548, 680, 70, -30)
        rose_head(p, 558, 500, 78, 0)
        p.raw('</g>')
    else:
        # le moignon, cassé net, fibres
        stem(p, [(540, 760), (546, 700)], 12, 0)
        p.raw(f'<path d="M538,704 l6,-16 l4,10 l6,-14 l2,22 z" fill="{INK}"/>')
        p.line([(548, 700), (552, 682)], 2, 0.4, ink=PAPER)
        th = 38 - 30 * e2
        dx, dy = 70 * e2, -170 * e2
        p.raw(f'<g transform="translate({dx:.1f} {dy:.1f}) rotate({th:.1f} 540 760)">')
        stem(p, [(547, 690), (550, 640), (556, 560)], 12, 2)
        p.raw(f'<path d="M545,694 l4,10 l3,-6 l4,8 l2,-12 z" fill="{INK}"/>')
        rose_head(p, 558, 500, 78, 0)
        p.raw('</g>')
        if t < 0.68:                                     # le craquement
            motion_lines(p, [((500, 690), (466, 676)), ((590, 690), (626, 672)), ((520, 650), (500, 616)), ((574, 650), (598, 618))], 6)
        for k, (x0, y0) in enumerate(((600, 560), (520, 590))):   # deux pétales tombent
            fy = y0 + 420 * e2 + k * 40 * e2
            fx = x0 + math.sin(e2 * 6 + k) * 40
            p.el(p.hand(ell(fx, fy, 22, 14, 10, rot=40 * e2 + k * 70), 0.6, True), V, True, 3)
    return p.svg()


# ================================================================ PLAN 16 (h15) : la rose flotte, seule
def float_path(u):
    """Courbe de Bézier du rosier (en bas à gauche) vers le haut à droite."""
    (x0, y0), (x1, y1), (x2, y2) = (320, 900), (330, 430), (720, 360)
    return ((1 - u) ** 2 * x0 + 2 * (1 - u) * u * x1 + u * u * x2, (1 - u) ** 2 * y0 + 2 * (1 - u) * u * y1 + u * u * y2)


def float_trail(t):
    """Décor : le trajet de la rose, en pointillé taillé — la seule trace de la main."""
    p = Pen(951)
    u1 = 0.15 + 0.8 * t
    n = int(4 + 22 * t)
    for k in range(n):
        ua, ub = u1 * k / n, u1 * (k + 0.5) / n
        a, b = float_path(ua), float_path(ub)
        w = 3 + 5 * (k / max(1, n))
        p.raw(f'<path d="{taper_d([a, b], w * 1.2, "x")}" fill="{V}" transform="translate({DX * 0.6},{DY * 0.6})"/>')
        cut(p, [a, b], w, None, "x")
    return p.svg()


def floating_rose(t):
    p = Pen(952)
    u = 0.15 + 0.8 * t
    x, y = float_path(u)
    sway = 14 * math.sin(t * 5.5)
    p.raw(f'<g transform="translate({x - 560:.1f} {y - 520:.1f}) rotate({-20 + sway:.1f} 560 520)">')
    stem(p, [(556, 560), (552, 640), (548, 700)], 10, 2)
    p.raw(f'<path d="M545,704 l4,10 l3,-6 l4,8 l2,-12 z" fill="{INK}"/>')
    leaf(p, 552, 640, 56, -20)
    rose_head(p, 558, 500, 60, 0)
    p.raw('</g>')
    return p.svg()


# ================================================================ LA BIBLIOTHÈQUE (plans 17 et 18)
def library_bg(book_on_table=False):
    p = Pen(921)
    p.raw(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    for row in range(3):                                    # trois rayonnages pleins de livres
        top, bot = 50 + row * 290, 50 + row * 290 + 250
        x = p.R.uniform(-30, 0)
        while x < W:
            w = p.R.uniform(30, 64)
            h = p.R.uniform(150, 232)
            lean = p.R.uniform(-14, 14) if p.R.random() < 0.15 else 0
            sp = [(x, bot), (x + w, bot), (x + w + lean, bot - h), (x + lean, bot - h)]
            kind = p.R.random()
            if kind < 0.35:
                p.el(p.hand(sp, 0.6, True), p.R.choice([V, M, "url(#dots1)", "url(#hatch2)"]), True, 4)
                for j in range(2):
                    yy = bot - h * (0.2 + 0.55 * j)
                    p.line([(x + 5, yy), (x + w - 5, yy)], 3, 0.4)
            else:
                p.raw(f'<path d="{p.hand(sp, 0.6, True)}" fill="none" stroke="{PAPER}" stroke-width="3"/>')
                for j in range(p.R.randint(1, 3)):
                    yy = bot - h * p.R.uniform(0.15, 0.85)
                    cut(p, [(x + 6, yy), (x + w - 6, yy)], 5)
            x += w + p.R.uniform(2, 8)
        cut(p, [(-20, bot + 8), (W / 2, bot + 6), (W + 20, bot + 9)], 16)   # la planche
    # la table et la lampe à pétrole
    top = [(-20, 960), (W + 20, 945), (W + 20, 1015), (-20, 1030)]
    p.el(p.hand(top, 1.5, True), V, False, 0)
    p.raw(f'<path d="{p.hand(top, 1.5, True)}" fill="{PAPER}"/>')
    for k in range(4):
        p.line([(20, 972 + k * 13), (W - 20, 958 + k * 13)], 2, 2.5, dash="40 18")
    p.raw(f'<path d="{p.hand([(-20, 1030), (W + 20, 1015), (W + 20, H + 20), (-20, H + 20)], 1.5, True)}" fill="{INK}"/>')
    gouge_rows(p, -20, W + 20, 1060, H, 34, 3, 7, seg=(120, 320), holes=(10, 40))
    lx, ly = 930, 955
    p.raw(f'<path d="{p.hand(ell(lx, ly - 230, 150, 160, 20), 2, True)}" fill="url(#dots1)" opacity="0.7"/>')
    p.el(p.hand([(lx - 60, ly - 4), (lx + 60, ly - 6), (lx + 40, ly - 60), (lx - 40, ly - 58)], 0.6, True), V, True, 5)
    p.el(p.hand(ell(lx, ly - 110, 52, 50, 14), 0.8, True), M, True, 5)
    p.el(p.hand([(lx - 20, ly - 160), (lx + 20, ly - 160), (lx + 28, ly - 330), (lx - 28, ly - 330)], 0.6, True), None, True, 4)
    fl = [(lx, ly - 290), (lx + 14, ly - 240), (lx, ly - 216), (lx - 14, ly - 240)]
    p.raw(f'<path d="{sm(fl, n=5)}" fill="{V}" transform="translate(4,4)"/><path d="{sm(fl, n=5)}" fill="{WHITE}" stroke="{INK}" stroke-width="3"/>')
    if book_on_table:                                       # le livre ouvert, petit, page tournée
        bx = 760
        p.el(p.hand([(bx - 110, 940), (bx, 948), (bx, 1000), (bx - 120, 994)], 0.6, True), None, True, 4)
        p.el(p.hand([(bx, 948), (bx + 110, 936), (bx + 118, 990), (bx, 1000)], 0.6, True), None, True, 4)
        p.raw(f'<path d="{sm([(bx, 948), (bx - 40, 880), (bx - 90, 900), (bx - 60, 960)], n=4)}" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>')
    p.raw(grain())
    return p.svg()


def page_turn(t):
    """Le livre ouvert ; la page de droite se soulève et passe à gauche. Personne ne la touche."""
    p = Pen(961)
    cover = [(150, 800), (500, 822), (850, 800), (880, 1010), (500, 1030), (120, 1010)]
    p.raw(f'<path d="{p.hand(cover, 1, True)}" fill="{V}" transform="translate({DX},{DY})" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(cover, 1, True)}" fill="{INK}"/>')
    L = [(170, 780), (500, 806), (500, 1000), (150, 984)]
    Rp = [(500, 806), (830, 780), (850, 984), (500, 1000)]
    for pg, x0, x1 in ((L, 200, 470), (Rp, 530, 800)):
        p.el(p.hand(pg, 0.8, True), None, True, 5)
        for k in range(8):
            y = 830 + k * 20
            p.line([(x0, y + (4 if x0 < 500 else -4) * k * 0.2), (x1, y)], 3, 1.2, dash="26 8 12 10")
    p.line([(500, 806), (500, 1000)], 5, 0.4)
    u = 0.04 + 0.92 * (lambda v: v * v * (3 - 2 * v))(t)
    ph = math.pi * u
    cx, lift = 330 * math.cos(ph), 200 * math.sin(ph)
    ft, fb = (500 + cx, 780 - lift), (500 + cx * 1.04, 984 - lift * 0.92)
    mt, mb = (500 + cx * 0.55, 800 - lift * 0.75), (500 + cx * 0.57, 994 - lift * 0.7)
    page = [(500, 806), mt, ft, fb, mb, (500, 1000)]
    d = sm(page, n=5)
    p.raw(f'<path d="{d}" fill="{V}" transform="translate({DX * (1 if cx > 0 else -1)},{DY})" filter="url(#spk)"/>')
    p.raw(f'<path d="{d}" fill="{PAPER}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
    if abs(math.cos(ph)) > 0.35:
        for k in range(6):
            f = (k + 1) / 7
            a = (500 + (mt[0] - 500) * 0.3, mt[1] + (mb[1] - mt[1]) * f)
            b = (ft[0] + (fb[0] - ft[0]) * f * 0.9, ft[1] + (fb[1] - ft[1]) * f)
            p.line([a, b], 3, 1, dash="22 10")
    # le souffle qui la tourne : traits d'air venus de nulle part
    if 0.1 < t < 0.85:
        for k in range(3):
            y = 700 + k * 40
            x0 = 900 - 300 * t
            p.line([(x0, y), (x0 + 90, y - 6)], 5, 0.6)
    return p.svg()


# ================================================================ PLAN 18 (h17) : personne, le fauteuil vide
def fauteuil_v3(i):
    p = Pen(971)
    back = [(250, 470), (330, 392), (450, 372), (570, 392), (650, 470), (660, 880), (240, 880)]
    p.el(p.hand(back, 1, True), "url(#hatch2)", True, 14)
    for r in range(3):                                      # capitonnage
        for c in range(3 + (r % 2)):
            x = 320 + c * 90 + (45 if r % 2 == 0 else 0) - (0 if r % 2 == 0 else 0)
            y = 500 + r * 110
            if 260 < x < 640:
                p.raw(f'<circle cx="{x}" cy="{y}" r="7" fill="{INK}"/>')
                p.line([(x - 26, y - 22), (x, y), (x + 26, y - 22)], 2.5, 0.6)
    p.line([(330, 392), (450, 360), (570, 392)], 8, 0.6)    # cimier sculpté
    p.raw(f'<path d="{sm(ell(450, 356, 26, 16, 10), n=3)}" fill="{V}" stroke="{INK}" stroke-width="4"/>')
    for arm in ([(160, 700), (262, 686), (282, 990), (172, 1000)], [(638, 686), (742, 700), (730, 1000), (620, 990)]):
        p.el(p.hand(arm, 1, True), "url(#hatch2)", True, 8)
    for pad in ([(150, 680), (270, 668), (276, 712), (156, 722)], [(630, 668), (752, 680), (746, 722), (624, 712)]):
        p.el(p.hand(pad, 0.8, True), V, True, 6)
    seat = [(236, 860), (664, 860), (700, 1010), (200, 1010)]
    p.el(p.hand(seat, 1, True), None, True, 8)
    p.raw(f'<g transform="translate(452 930) scale({1-.4*i} {1-.78*i}) translate(-452 -930)" opacity="{1-.72*i}">')
    # le creux encore marqué dans le coussin
    p.raw(f'<path d="{p.hand(ell(452, 930, 150, 40, 16), 1, True)}" fill="{V}" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(ell(462, 936, 96, 24, 14), 1, True)}" fill="url(#dots1b)"/>')
    p.line([(310, 916), (380, 896), (520, 894), (600, 914)], 4, 1)
    p.raw("</g>")
    p.el(p.hand([(200, 1010), (700, 1010), (690, 1070), (210, 1070)], 1, True), "url(#hatch2)", True, 8)
    for leg in ([(230, 1068), (214, 1150), (236, 1230)], [(670, 1068), (690, 1150), (668, 1230)]):
        p.raw(f'<path d="{taper_d(leg, 26, "x")}" fill="{INK}" stroke="{PAPER}" stroke-width="3"/>')
    return p.svg()

def armchair(i):
    p = Pen(971)
    back = [(250, 470), (330, 392), (450, 372), (570, 392), (650, 470), (660, 880), (240, 880)]
    p.el(p.hand(back, 1, True), "url(#hatch2)", True, 14)
    for r in range(3):                                      # capitonnage
        for c in range(3 + (r % 2)):
            x = 320 + c * 90 + (45 if r % 2 == 0 else 0) - (0 if r % 2 == 0 else 0)
            y = 500 + r * 110
            if 260 < x < 640:
                p.raw(f'<circle cx="{x}" cy="{y}" r="7" fill="{INK}"/>')
                p.line([(x - 26, y - 22), (x, y), (x + 26, y - 22)], 2.5, 0.6)
    p.line([(330, 392), (450, 360), (570, 392)], 8, 0.6)    # cimier sculpté
    p.raw(f'<path d="{sm(ell(450, 356, 26, 16, 10), n=3)}" fill="{V}" stroke="{INK}" stroke-width="4"/>')
    for arm in ([(160, 700), (262, 686), (282, 990), (172, 1000)], [(638, 686), (742, 700), (730, 1000), (620, 990)]):
        p.el(p.hand(arm, 1, True), "url(#hatch2)", True, 8)
    for pad in ([(150, 680), (270, 668), (276, 712), (156, 722)], [(630, 668), (752, 680), (746, 722), (624, 712)]):
        p.el(p.hand(pad, 0.8, True), V, True, 6)
    seat = [(236, 860), (664, 860), (700, 1010), (200, 1010)]
    p.el(p.hand(seat, 1, True), None, True, 8)
    # le creux encore marqué dans le coussin
    p.raw(f'<path d="{p.hand(ell(452, 930, 150, 40, 16), 1, True)}" fill="{V}" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(ell(462, 936, 96, 24, 14), 1, True)}" fill="url(#dots1b)"/>')
    p.line([(310, 916), (380, 896), (520, 894), (600, 914)], 4, 1)
    p.el(p.hand([(200, 1010), (700, 1010), (690, 1070), (210, 1070)], 1, True), "url(#hatch2)", True, 8)
    for leg in ([(230, 1068), (214, 1150), (236, 1230)], [(670, 1068), (690, 1150), (668, 1230)]):
        p.raw(f'<path d="{taper_d(leg, 26, "x")}" fill="{INK}" stroke="{PAPER}" stroke-width="3"/>')
    return p.svg()


# ================================================================ PLAN 19 (h18) : la coupure de presse, « São Paulo »
def clipping_bg():
    p = Pen(981)
    p.raw(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    for k in range(40):
        y = -100 + k * 40
        cut(p, [(-20, y), (300, y + 60 + p.R.uniform(-10, 10)), (700, y + 150), (W + 40, y + 230)], p.R.uniform(3, 7), CREAM)
    p.el(p.hand([(860, 1060), (1010, 1060), (1020, 1200), (850, 1200)], 1, True), V, True, 5)     # encrier
    p.raw(f'<path d="{p.hand([(866, 1066), (1004, 1066), (1014, 1194), (856, 1194)], 1, True)}" fill="{INK}"/>')
    cut(p, [(880, 1086), (884, 1180)], 12)
    p.raw('<g transform="rotate(-4 540 640)">')
    clip = [(130, 200), (330, 190), (520, 206), (760, 186), (930, 204), (944, 420), (926, 700), (952, 960), (930, 1110), (700, 1100), (480, 1118), (260, 1096), (120, 1108), (140, 860), (118, 600), (136, 380)]
    p.raw(f'<path d="{p.hand(clip, 2.5, True)}" fill="{V}" transform="translate({DX * 2},{DY * 2})" filter="url(#spk)"/>')
    p.el(p.hand(clip, 2.5, True), None, True, 5)
    p.text(180, 280, "REVUE DU MONDE SCIENTIFIQUE", 34, "Liberation Serif, serif", 700, spacing=3)
    p.line([(176, 304), (900, 296)], 4, 1)
    p.line([(176, 316), (900, 308)], 2, 1)
    p.text(180, 420, "Une épidémie de folie", 78, "Liberation Serif, serif", 700)
    p.text(180, 560, "à São Paulo", 118, "Liberation Serif, serif", 700)
    p.raw(f'<path d="{taper_d([(176, 592), (480, 584), (820, 590)], 16)}" fill="{V}"/>')   # souligné au crayon
    for col in range(2):                                     # le corps de l'article
        x0 = 180 + col * 380
        for k in range(14):
            y = 660 + k * 30
            x1 = x0 + 330 - (p.R.uniform(0, 120) if k % 5 == 4 else 0)
            p.line([(x0, y), (x1, y - 1)], 4, 1.2, dash=f"{p.R.randint(20, 60)} 9 {p.R.randint(10, 40)} 9")
    p.raw('</g>')
    p.raw(grain())
    return p.svg()


def pince_nez(i):
    """Le pince-nez du narrateur, posé sur l'article."""
    p = Pen(982)
    dx = (i % 2) * 3
    for cx in (640 + dx, 820 + dx):
        ring = ell(cx, 900, 74, 58, 18, rot=-8)
        p.raw(f'<path d="{p.hand(ring, 0.6, True)}" fill="none" stroke="{INK}" stroke-width="16"/>')
        p.raw(f'<path d="{taper_d([(cx - 40, 870), (cx - 20, 856)], 10, "x")}" fill="{M}"/>')
    p.line([(712 + dx, 886), (730 + dx, 868), (748 + dx, 884)], 10, 0.4)
    p.line([(894 + dx, 890), (960, 960), (930, 1060), (990, 1140)], 5, 2)    # le cordon
    return p.svg()


# ================================================================ LE BUREAU (journal : plans 2, 19, 23, 31, 32)
def desk_wood(p, seed_shift=0):
    p.raw(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    for k in range(40):
        y = -100 + k * 40
        cut(p, [(-20, y), (300, y + 60 + p.R.uniform(-10, 10)), (700, y + 150), (W + 40, y + 230)], p.R.uniform(3, 7), CREAM)


def journal_bg(texts, blot=0.0, blot_at=(250, 740), date=None):
    """Le cahier du narrateur en gros plan (même cadrage que le plan 2). texts = [(texte, x, y, taille), ...]."""
    p = Pen(501)
    desk_wood(p)
    p.el(p.hand([(840, 70), (1000, 70), (1010, 210), (830, 210)], 1, True), V, True, 5)
    p.raw(f'<path d="{p.hand([(846, 76), (994, 76), (1004, 204), (836, 204)], 1, True)}" fill="{INK}"/>')
    cut(p, [(862, 96), (866, 190)], 12); cut(p, [(884, 110), (886, 170)], 6)
    p.el(p.hand(ell(920, 66, 50, 18, 14), 0.6, True), None, True, 5)
    page = [(140, 170), (1010, 140), (1040, 1240), (170, 1300)]
    p.raw(f'<path d="{p.hand([(900, 150), (1010, 140), (1040, 1240), (930, 1250)], 2, True)}" fill="{V}" transform="translate({DX * 2},{DY * 2})" filter="url(#spk)"/>')
    p.el(p.hand(page, 2, True), None, True, 6)
    p.raw(f'<path d="{p.hand([(140, 170), (60, 210), (70, 1330), (170, 1300)], 2, True)}" fill="{INK}"/>')
    for k in range(14):
        y = 300 + k * 66
        p.line([(220, y + 4 - k * 0.6), (990, y - 12 - k * 0.6)], 2, 1, ink=M)
    p.line([(200, 230), (215, 1250)], 2.4, 1, ink=V)
    for k in range(3):        # les lignes d'avant, serrées, fiévreuses
        y = 1070 + k * 54
        p.line([(240, y), (420 + k * 90, y - 4), (900 - (k % 2) * 160, y - 8)], 5, 3, dash="22 6 4 8 30 6")
    if blot > 0:              # l'encre qui bave sous le mot
        bx, by = blot_at
        blobs = [(bx + 120, by - 30, 150, 60), (bx + 330, by - 20, 170, 54), (bx + 520, by - 34, 120, 50)]
        for (x, y, rx, ry) in blobs:
            d = p.hand(ell(x, y, rx * (0.4 + 0.6 * blot), ry * (0.4 + 0.6 * blot), 16), 6, True)
            p.raw(f'<path d="{d}" fill="{V}" transform="translate({DX},{DY})" filter="url(#spk)"/><path d="{d}" fill="{INK}" opacity="0.9"/>')
        for k, x in enumerate((bx + 80, bx + 210, bx + 360, bx + 470, bx + 590)):
            L = (60 + 70 * (k % 3)) * blot
            p.raw(f'<path d="{taper_d([(x, by), (x + 3, by + L * 0.5), (x - 2, by + L)], 16, "start")}" fill="{INK}"/>')
    for (st, x, y, fs) in texts:
        sw = f' stroke="{INK}" stroke-width="{2 + 7 * blot:.1f}"' if (blot > 0 and (x, y) == blot_at) else ""
        st = st.replace("&", "&amp;")
        p.raw(f'<text x="{x}" y="{y}" font-family="Cardo, serif" font-style="italic" font-size="{fs}" fill="{INK}"{sw} transform="rotate(-2.2 {x} {y})">{st}</text>')
    p.raw(grain())
    return p.svg()


# ================================================================ PLAN 20 (h19) : une carafe se vide sur la carte du Brésil
BRAZIL = [(330, 330), (470, 300), (560, 360), (640, 330), (720, 400), (820, 430), (900, 520), (890, 600), (820, 700), (760, 800), (700, 880),
          (650, 960), (580, 1040), (520, 1100), (470, 1060), (480, 980), (420, 900), (380, 820), (300, 760), (240, 690), (220, 600), (250, 520), (280, 430)]


def brazil_map_bg():
    p = Pen(991)
    desk_wood(p)
    p.raw('<g transform="rotate(3 540 700)">')
    sheet = [(90, 130), (500, 118), (990, 140), (1000, 700), (980, 1270), (520, 1286), (80, 1262), (100, 700)]
    p.raw(f'<path d="{p.hand(sheet, 2, True)}" fill="{V}" transform="translate({DX * 2},{DY * 2})" filter="url(#spk)"/>')
    p.el(p.hand(sheet, 2, True), None, True, 5)
    p.raw(f'<clipPath id="mp"><path d="{p.hand(sheet, 0.1, True)}"/></clipPath><g clip-path="url(#mp)">')
    p.raw(f'<rect x="60" y="100" width="980" height="1200" fill="url(#hatch2)" opacity="0.55"/>')        # la mer
    west = [(60, 280), (330, 330), (280, 430), (250, 520), (220, 600), (240, 690), (300, 760), (380, 820), (420, 900), (480, 980), (470, 1060), (520, 1100), (440, 1300), (60, 1300)]
    p.el(p.hand(west, 2, True), "url(#dots1)", True, 4)                                                   # le reste du continent
    p.raw('</g>')
    p.el(p.hand(BRAZIL, 2.4, True), "url(#dots1b)", True, 6)
    for k in range(5):        # fleuves
        y0 = 380 + k * 40
        p.line([(300 + k * 30, y0), (450, y0 + 30 + k * 6), (620, y0 + 10 + k * 14), (760, y0 + 60 + k * 8)], 2.5, 3, ink=M)
    p.text(250, 500, "BRÉSIL", 64, "Liberation Serif, serif", 700, spacing=10)
    p.raw(f'<circle cx="612" cy="1000" r="14" fill="{V}" stroke="{INK}" stroke-width="4"/>')
    p.text(640, 1012, "São Paulo", 44, "Liberation Serif, serif", 700, italic=True)
    p.raw(f'<circle cx="690" cy="925" r="8" fill="{INK}"/>')
    p.text(712, 934, "Rio", 30, "Liberation Serif, serif", 400, italic=True)
    p.el(p.hand([(130, 170), (470, 162), (476, 250), (134, 258)], 1, True), None, True, 4)   # cartouche
    p.text(150, 228, "AMÉRIQUE DU SUD", 34, "Liberation Serif, serif", 700, spacing=2)
    for k in range(8):        # rose des vents
        a = math.radians(k * 45 - 90)
        r = 70 if k % 2 == 0 else 36
        p.line([(880, 280), (880 + math.cos(a) * r, 280 + math.sin(a) * r)], 4 if k % 2 == 0 else 2.5, 0.4)
    p.text(870, 192, "N", 30, "Liberation Serif, serif", 700)
    p.raw('</g>')
    p.raw(grain())
    return p.svg()


def map_carafe(t):
    p = Pen(992)
    lv = max(0.0, 0.88 * (1 - (t * t * (3 - 2 * t))) - (0.02 if t > 0.97 else 0))
    p.raw('<g transform="translate(630 880) scale(0.6) translate(-540 -958)">')
    p.raw(carafe(lv))
    p.raw('</g>')
    return p.svg()


# ================================================================ PLAN 22 (h21) : le bateau minuscule sous l'orage (variante du plan 4)
def storm_overlay():
    p = Pen(1001)
    for k in range(9):        # nuages d'orage en volutes, gravés
        cx, cy = -60 + k * 150 + p.R.uniform(-30, 30), 140 + (k % 3) * 70 + p.R.uniform(-20, 20)
        rx, ry = p.R.uniform(150, 220), p.R.uniform(90, 130)
        d = p.hand(ell(cx, cy, rx, ry, 18), 4, True)
        p.raw(f'<path d="{d}" fill="{V}" transform="translate({DX * 2},{DY * 2})" filter="url(#spk)"/><path d="{d}" fill="{INK}"/>')
        for j in range(3):    # ourlets clairs sous chaque volute
            r2 = 0.92 - j * 0.22
            arc = [(cx + math.cos(math.radians(a2)) * rx * r2, cy + math.sin(math.radians(a2)) * ry * r2) for a2 in range(20, 170, 30)]
            cut(p, arc, 7 - j * 1.8)
    bolt = [(760, 330), (720, 420), (770, 430), (700, 560)]
    p.raw(f'<path d="{taper_d(bolt, 22, "x")}" fill="{V}" transform="translate(6,6)"/>')
    cut(p, bolt, 18, None, "x")
    for k in range(70):       # la pluie
        x, y = p.R.uniform(-100, W), p.R.uniform(300, H)
        cut(p, [(x, y), (x + 26, y + 70)], 2.5)
    for k in range(40):       # crêtes des vagues
        x, y = p.R.uniform(0, W), p.R.uniform(640, H)
        cut(p, [(x, y), (x + 30, y - 10), (x + 60, y)], 4 + (y - 600) / 120)
    return p.svg()


# ================================================================ L'ARMOIRE À GLACE (plans 24 à 26)
MIRROR = [(640, 300), (700, 236), (810, 214), (920, 236), (980, 300), (984, 1080), (636, 1080)]


def armoire_bg(refl=1.0, brume=0.0, zoom=None, mood="dot"):
    """La chambre la nuit, l'armoire à glace à droite. refl : opacité du reflet de l'homme ; brume : 0 à 1."""
    p = Pen(1011)
    if zoom:
        s, cx, cy = zoom
        p.raw(f'<rect width="{W}" height="{H}" fill="{INK}"/><g transform="translate({cx} {cy}) scale({s}) translate({-cx} {-cy})">')
    room_wall(p, "night")
    body = [(560, 150), (1060, 140), (1070, 1230), (550, 1236)]
    p.raw(f'<path d="{p.hand(body, 1.2, True)}" fill="{V}" transform="translate({DX * 1.5},{DY * 1.5})" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(body, 1.2, True)}" fill="{INK}" stroke="{PAPER}" stroke-width="6"/>')
    p.raw(f'<path d="{p.hand([(530, 120), (1080, 108), (1090, 160), (522, 170)], 1, True)}" fill="{INK}" stroke="{PAPER}" stroke-width="6"/>')   # corniche
    for k in range(3):
        cut(p, [(560, 128 + k * 12), (1060, 118 + k * 12)], 3)
    for (x0, x1) in ((570, 610), (1010, 1050)):
        cut(p, [(x0 + 10, 200), (x0 + 12, 1180)], 4); cut(p, [(x1 - 10, 200), (x1 - 8, 1180)], 4)
    # la glace
    md = p.hand(MIRROR, 0.8, True)
    p.raw(f'<path d="{md}" fill="{INK}" stroke="{PAPER}" stroke-width="10"/>')
    p.raw(f'<clipPath id="mir"><path d="{md}"/></clipPath><g clip-path="url(#mir)">')
    gouge_rows(p, 630, 990, 230, 1080, 40, 1.5, 3, seg=(30, 100), holes=(40, 120))
    # le reflet de la fenêtre (la chambre est bien là, dans la glace)
    p.raw(f'<path d="{p.hand([(880, 300), (990, 296), (992, 620), (884, 626)], 1, True)}" fill="none" stroke="{PAPER}" stroke-width="6" opacity="0.8"/>')
    p.line([(886, 460), (990, 456)], 5, 0.6, ink=PAPER)
    if refl > 0.01:           # le reflet de l'homme, de profil, inversé
        p.raw(f'<g opacity="{refl:.2f}"><g transform="translate(1600 0) scale(-1 1)">')
        group(p, place(800, 640, 0.95, 0), narrator, eye="wide" if mood == "wide" else "dot", brow="up" if mood == "wide" else "calm")
        p.raw('</g></g>')
    for k in range(7):        # reflets de la glace
        x = 650 + k * 60
        p.raw(f'<path d="{taper_d([(x, 1080), (x + 220, 700)], 6 if k % 2 else 3, "x")}" fill="{M}" opacity="0.5"/>')
    if brume > 0:             # la brume : une nappe d'eau entre lui et la glace
        for k in range(16):
            y = 260 + k * 52
            ph = brume * 4 + k * 0.7
            pts = [(630 + j * 60, y + 18 * math.sin(ph + j * 0.9)) for j in range(7)]
            w = (8 + 10 * math.sin(k * 1.3 + brume * 3) ** 2) * min(1, brume * 1.6)
            p.raw(f'<path d="{taper_d(pts, w * 1.3, "x")}" fill="{M}" opacity="0.55" transform="translate(6,5)"/>')
            cut(p, pts, w, None, "x")
        p.raw(f'<path d="{md}" fill="{PAPER}" opacity="{0.28 * min(1, brume * 1.5):.2f}"/>')
    p.raw('</g>')
    p.raw(f'<path d="{md}" fill="none" stroke="{PAPER}" stroke-width="10"/>')
    if zoom:
        p.raw('</g>')
    p.raw(grain())
    return p.svg()


def at_mirror(i, mood="dot", zoom=None):
    p = Pen(1012)
    if zoom:
        s, cx, cy = zoom
        p.raw(f'<g transform="translate({cx} {cy}) scale({s}) translate({-cx} {-cy})">')
    group(p, place(330, 620, 1.2, 0), narrator, eye="wide" if mood == "wide" else "dot", brow="up" if mood == "wide" else "calm")
    if zoom:
        p.raw('</g>')
    return p.svg()


# ================================================================ LA MAISON EN FEU (plans 27, 28, 30)
def night_garden_bg(house_small=False, path_trace=False):
    p = Pen(1021)
    gouge_sky(p, 760)
    lawn = [(-20, 900), (W + 20, 890), (W + 20, H + 20), (-20, H + 20)]
    p.raw(f'<path d="{p.hand(lawn, 2, True)}" fill="{INK}"/>')
    p.raw(f'<path d="{p.hand([(-20, 920), (W + 20, 910), (W + 20, H + 20), (-20, H + 20)], 2, True)}" fill="url(#dots1)" opacity="0.45"/>')
    if path_trace:            # l'herbe couchée : un passage qui part de la maison, vers nous
        grass(p, -20, 380, 930, H + 30, 160); grass(p, 700, W + 20, 930, H + 30, 160)
        for k in range(26):
            f = k / 25
            x = 560 + (880 - 560) * f + p.R.uniform(-30, 30)
            y = 930 + (H - 930) * f
            cut(p, [(x - 30 * (1 + f), y), (x + 30 * (1 + f), y + 6)], 3 + 4 * f)
        grass(p, 380, 700, 930, H + 30, 90, 14, 30)
    else:
        grass(p, -20, W + 20, 930, H + 30, 360)
    for (x, h) in ((60, 520), (150, 600), (960, 560), (1050, 500)):   # peupliers noirs
        pts = [(x, 900 - h), (x + 34, 900 - h * 0.7), (x + 40, 900 - h * 0.3), (x + 18, 900), (x - 18, 900), (x - 40, 900 - h * 0.3), (x - 34, 900 - h * 0.7)]
        p.raw(f'<path d="{p.hand(pts, 2, True)}" fill="{INK}" stroke="{CREAM}" stroke-width="3"/>')
    p.raw(grain())
    return p.svg()


def flame(p, x, y, h, w, k=0):
    """Une langue de feu : violet dehors, papier dedans, trait d'encre."""
    sway = math.sin(k * 1.7) * w * 0.5
    outer = [(x - w, y), (x - w * 0.6, y - h * 0.45), (x + sway, y - h), (x + w * 0.7, y - h * 0.5), (x + w, y)]
    inner = [(x - w * 0.45, y), (x - w * 0.2, y - h * 0.4), (x + sway * 0.6, y - h * 0.68), (x + w * 0.35, y - h * 0.35), (x + w * 0.45, y)]
    p.raw(f'<path d="{sm(outer, n=5)}" fill="{V}" stroke="{INK}" stroke-width="4"/>')
    p.raw(f'<path d="{sm(inner, n=5)}" fill="{WHITE}" stroke="{INK}" stroke-width="2.5"/>')


def fire_glow(t):
    p = Pen(1022)
    e = min(1, t * 1.4)
    p.raw(f'<path d="{p.hand(ell(540, 560, 260 + 280 * e, 200 + 240 * e, 22), 4, True)}" fill="url(#dots1b)" opacity="{0.35 + 0.5 * e:.2f}"/>')
    for k in range(int(6 + 26 * t)):     # étincelles
        x, y = p.R.uniform(280, 820), p.R.uniform(120, 560)
        cut(p, [(x, y), (x + p.R.uniform(-8, 8), y - 18)], 4)
    return p.svg()


def house_fire(t, k=0):
    """La maison du plan 3, la nuit, volets de fer fermés ; le feu prend et grandit."""
    p = Pen(1023)
    p.raw('<g transform="translate(540 760) scale(1.35) translate(-290 -700)">')
    p.raw(house(smoke=False))
    for (wx, wy) in ((150, 880), (390, 880)):               # volets de fer, rivets
        p.raw(f'<path d="{p.hand([(wx - 6, wy - 4), (wx + 66, wy - 4), (wx + 66, wy + 74), (wx - 6, wy + 74)], 0.4, True)}" fill="{INK}" stroke="{PAPER}" stroke-width="3"/>')
        for j in range(3):
            p.raw(f'<circle cx="{wx + 6 + j * 24}" cy="{wy + 8}" r="3.5" fill="{PAPER}"/><circle cx="{wx + 6 + j * 24}" cy="{wy + 62}" r="3.5" fill="{PAPER}"/>')
        p.line([(wx + 30, wy - 2), (wx + 30, wy + 72)], 3, 0.3, ink=PAPER)
    e1 = min(1, t / 0.5)
    for j, (wx, wy) in enumerate(((150, 730), (310, 730))):  # étage : la lueur, puis les flammes
        p.raw(f'<path d="{poly([(wx + 3, wy + 3), (wx + 57, wy + 3), (wx + 57, wy + 67), (wx + 3, wy + 67)])}" fill="{WHITE if e1 > 0.3 else V}"/>')
        if t > 0.08:
            for m in range(3):
                flame(p, wx + 12 + m * 18, wy + 10, (40 + 50 * e1) * (0.8 + 0.3 * ((m + j) % 2)), 14, k + m + j)
    if t > 0.35:                                             # le toit prend
        e2 = min(1, (t - 0.35) / 0.5)
        for m in range(9):
            x = 110 + m * 42 + ((m * 29) % 7) * 3
            base = 420 + abs(x - 290) * (270 / 330) + 14
            hv = 0.55 + 0.7 * ((m * 37 + k * 13) % 10) / 10
            flame(p, x, base, (60 + 130 * e2) * hv, 16 + ((m * 53) % 10) * 2.2, k * 2 + m)
    p.raw('</g>')
    return p.svg()


def servants(i):
    """Les deux fenêtres de l'étage, éclairées par le feu : deux silhouettes, bras levés."""
    p = Pen(1031)
    for j, (wx, wy) in enumerate(((150, 360), (620, 360))):
        frame = [(wx, wy), (wx + 320, wy - 6), (wx + 326, wy + 420), (wx + 4, wy + 428)]
        p.el(p.hand(frame, 1, True), None, False, 0)
        p.raw(f'<path d="{p.hand(frame, 1, True)}" fill="{WHITE}"/>')
        p.raw(f'<path d="{p.hand([(wx + 10, wy + 10), (wx + 310, wy + 4), (wx + 316, wy + 418), (wx + 14, wy + 420)], 1, True)}" fill="url(#dots1)" opacity="0.7"/>')
        cx, by = wx + 160, wy + 430
        up = (i + j) % 2
        body = [(cx - 70, by), (cx - 50, by - 170), (cx + 50, by - 170), (cx + 70, by)]
        arms = [[(cx - 46, by - 160), (cx - 110, by - 240 - 30 * up), (cx - 100, by - 320 - 20 * up)],
                [(cx + 46, by - 160), (cx + 110, by - 250 + 20 * up), (cx + 120, by - 330 + 30 * up)]]

        def fig(col, tr=""):
            s = f'<g{tr}><path d="{sm(ell(cx, by - 215, 36, 42, 12), n=3)}" fill="{col}"/><path d="{p.hand(body, 0.8, True)}" fill="{col}"/>'
            for a in arms:
                s += f'<path d="{taper_d(a, 30, "x")}" fill="{col}"/>'
            if j == 1:        # la bonne et son bonnet
                s += f'<path d="{sm(ell(cx, by - 252, 46, 16, 10), n=3)}" fill="{col}"/>'
            return s + '</g>'
        p.raw(fig(V, f' transform="translate({-DX * 1.2},{-DY * 0.5})" filter="url(#spk)"'))
        p.raw(fig(INK))
        p.raw(f'<path d="{p.hand(frame, 1, True)}" fill="none" stroke="{INK}" stroke-width="16"/>')
        p.line([(wx + 162, wy), (wx + 164, wy + 426)], 10, 0.4)
        p.line([(wx, wy + 210), (wx + 326, wy + 206)], 10, 0.4)
    return p.svg()


def facade_bg(t=1.0, k=0):
    """L'étage de la maison en gros plan : colombages, toit qui brûle (décor du plan 28)."""
    p = Pen(1032)
    p.raw(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    p.raw(f'<rect x="0" y="0" width="{W}" height="{H}" fill="url(#dots1b)" opacity="0.6"/>')
    wall = [(-20, 300), (W + 20, 290), (W + 20, H + 20), (-20, H + 20)]
    p.el(p.hand(wall, 1.5, True), None, True, 6)
    for x in range(-20, W + 40, 150):                       # colombages
        p.raw(f'<path d="{p.hand([(x - 16, 300), (x + 16, 300), (x + 18, H + 20), (x - 18, H + 20)], 1.2, True)}" fill="{INK}"/>')
    p.raw(f'<path d="{p.hand([(-20, 880), (W + 20, 870), (W + 20, 910), (-20, 920)], 1, True)}" fill="{INK}"/>')
    for x in range(-20, W, 150):
        p.raw(f'<path d="{taper_d([(x + 10, 900), (x + 140, 310)], 22, "x")}" fill="{INK}"/>')
    p.raw(f'<path d="{p.hand([(-20, 0), (W + 20, 0), (W + 20, 310), (-20, 320)], 1.5, True)}" fill="{INK}"/>')   # le toit
    for m in range(12):
        hv = 0.5 + 0.8 * ((m * 37 + k * 11) % 10) / 10
        flame(p, 20 + m * 92 + ((m * 31) % 5) * 8, 304, 260 * hv, 30 + ((m * 53) % 10) * 3, k + m)
    for m in range(5):                                       # fumée
        cut(p, [(60 + m * 220, 120), (100 + m * 220, 60), (70 + m * 220, 10)], 10)
    p.raw(grain())
    return p.svg()


def from_behind(i):
    """Le narrateur de dos, face au brasier : contre-jour, liseré violet."""
    p = Pen(1041)
    coat = [(120, 1400), (140, 1100), (200, 960), (320, 900), (420, 890), (520, 910), (640, 970), (700, 1110), (720, 1400)]
    p.silhouette_fill(p.hand(coat, 1, True), back=V)
    cut(p, [(420, 960), (424, 1200), (418, 1400)], 5)
    p.el(p.hand([(370, 880), (470, 878), (480, 930), (360, 934)], 0.6, True), None, True, 4)   # col
    p.el(p.hand([(380, 800), (460, 800), (470, 900), (372, 902)], 0.6, True), None, True, 4)   # nuque
    head = ell(420, 720, 100, 120, 18)
    p.silhouette_fill(p.hand(head, 1, True), back=V)
    for sgn in (-1, 1):                                      # les oreilles, éclairées par le feu
        ear = ell(420 + sgn * 102, 740, 18, 32, 10)
        p.el(p.hand(ear, 0.5, True), None, True, 4)
    for k in range(6):                                       # mèches taillées
        cut(p, [(360 + k * 24, 620), (350 + k * 26, 700), (356 + k * 25, 780)], 3)
    if i % 2:                                                # le feu fait trembler le liseré
        p.raw(f'<path d="{p.hand(ell(420, 714, 104, 124, 18), 1, True)}" fill="none" stroke="{V}" stroke-width="4"/>')
    return p.svg()


def far_fire(k):
    """La maison en feu, plus petite, au fond (décor du plan 30)."""
    p = Pen(1042)
    p.raw(f'<path d="{p.hand(ell(640, 640, 380, 300, 22), 4, True)}" fill="url(#dots1b)" opacity="0.75"/>')
    p.raw('<g transform="translate(660 880) scale(0.78) translate(-290 -980)">')
    p.raw(house(smoke=False))
    for m in range(9):
        x = 100 + m * 48
        base = 420 + abs(x - 290) * (270 / 330) + 12
        hv = 0.55 + 0.7 * ((m * 37 + k * 13) % 10) / 10
        flame(p, x, base, 190 * hv, 20 + ((m * 53) % 10) * 2, k + m)
    for j, (wx, wy) in enumerate(((150, 730), (310, 730), (150, 880), (390, 880))):
        p.raw(f'<path d="{poly([(wx + 3, wy + 3), (wx + 57, wy + 3), (wx + 57, wy + 67), (wx + 3, wy + 67)])}" fill="{WHITE}"/>')
        flame(p, wx + 30, wy + 30, 90, 26, k + j)
    p.raw('</g>')
    return p.svg()


# ================================================================ PLAN 32 (h31) : le journal à la dernière page, l'encre coulée, la carafe vide
def last_desk_bg():
    p = Pen(1051)
    desk_wood(p)
    # le cahier ouvert, plus petit, en biais
    p.raw('<g transform="rotate(-8 420 820)">')
    L = [(120, 560), (420, 590), (420, 1080), (100, 1060)]
    Rr = [(420, 590), (720, 560), (740, 1060), (420, 1080)]
    p.raw(f'<path d="{p.hand([(100, 560), (740, 556), (760, 1090), (90, 1086)], 2, True)}" fill="{V}" transform="translate({DX * 2},{DY * 2})" filter="url(#spk)"/>')
    for pg in (L, Rr):
        p.el(p.hand(pg, 1.2, True), None, True, 5)
    for k in range(10):
        y = 640 + k * 40
        p.line([(150, y + 4), (395, y)], 2, 1, ink=M); p.line([(445, y), (700, y + 4)], 2, 1, ink=M)
    for k in range(6):
        p.line([(150, 650 + k * 40), (380 - (k % 3) * 40, 646 + k * 40)], 4, 2, dash="18 6 6 8")
    p.raw(f'<text x="450" y="720" font-family="Cardo, serif" font-style="italic" font-size="38" fill="{INK}" transform="rotate(-2 450 720)">10 septembre.</text>')
    for k in range(3):
        p.line([(450, 780 + k * 40), (690 - k * 60, 776 + k * 40)], 4, 2, dash="24 6 8 6")
    p.line([(420, 590), (420, 1080)], 5, 0.4)
    p.raw('</g>')
    # l'encrier renversé, l'encre qui a coulé jusqu'au cahier
    pool = [(700, 820), (820, 760), (960, 780), (1010, 860), (960, 940), (820, 960), (720, 1000), (640, 1040), (600, 1000), (650, 930)]
    p.raw(f'<path d="{p.hand(pool, 6, True)}" fill="{V}" transform="translate({DX},{DY})" filter="url(#spk)"/><path d="{p.hand(pool, 6, True)}" fill="{INK}" stroke="{PAPER}" stroke-width="3"/>')
    p.raw(f'<path d="{taper_d([(640, 1040), (560, 1080), (500, 1060)], 30, "end")}" fill="{INK}" stroke="{PAPER}" stroke-width="3"/>')
    ink = [(820, 700), (960, 650), (1000, 720), (870, 780)]
    p.el(p.hand(ink, 1, True), V, True, 5)
    p.el(p.hand(ell(985, 690, 22, 40, 10, rot=-25), 0.6, True), None, True, 4)
    cut(p, [(850, 720), (950, 684)], 8)
    # la question, sur une bande de papier collée
    p.raw('<g transform="rotate(-2 540 220)">')
    p.raw(f'<rect x="96" y="160" width="888" height="120" fill="{V}" transform="translate(10,9)"/>')
    p.raw(f'<rect x="96" y="160" width="888" height="120" fill="{WHITE}" stroke="{INK}" stroke-width="3"/>')
    p.text(540, 242, "Monstre invisible, ou folie ?", 60, "Liberation Sans, sans-serif", 700, anchor="middle")
    p.raw('</g>')
    p.raw(grain())
    return p.svg()


def last_carafe(i):
    p = Pen(1052)
    p.raw('<g transform="translate(860 1240) scale(0.5) translate(-540 -958)">')
    p.raw(carafe(0.0))
    p.raw('</g>')
    return p.svg()


# ================================================================ PLANS MUETS : aplat texturé + onomatopée (jamais un aplat nu)
def flat_bg(col, seed=1101):
    """Aplat de la série : encre pleine avec ses manques (spk), tailles de gravure fines, grain."""
    p = Pen(seed)
    p.raw(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    if col != INK:
        p.raw(f'<rect x="-20" y="-20" width="{W + 40}" height="{H + 40}" fill="{col}" filter="url(#spk)"/>')
        gouge_rows(p, -20, W + 20, 30, H, 46, 1.5, 4, seg=(60, 240), holes=(30, 120), col=INK)
    else:
        gouge_rows(p, -20, W + 20, 30, H, 46, 1.5, 4, seg=(60, 240), holes=(30, 120))
        p.raw(f'<rect width="{W}" height="{H}" fill="url(#dots1)" opacity="0.18"/>')
    p.raw(grain())
    return p.svg()


def onomatopee(word, x, y, size, back, i=0, rot=-6, shake=0, grow=0.06):
    """Une onomatopée dessinée : lettres papier cernées d'encre, double décalé (back), lettres qui grossissent et dansent."""
    p = Pen(1111 + i)
    sx = (shake if i % 2 else -shake)
    s = ""
    cx = x
    for k, ch in enumerate(word):
        fs = size * (1 + grow * k) * (1.04 if (k + i) % 2 else 1)
        r = rot + ((k * 7 + i * 3) % 9 - 4)
        dy = ((k * 13 + i * 5) % 5 - 2) * size * 0.03
        tx, ty = cx + sx, y + dy
        o = size * 0.13
        for (col, ox, oy, extra) in ((back, o, o * 0.85, f' stroke="{back}" stroke-width="{size * 0.16:.0f}" stroke-linejoin="round" filter="url(#spk)"'),
                                     (INK, 0, 0, f' stroke="{INK}" stroke-width="{size * 0.16:.0f}" stroke-linejoin="round"'), (PAPER, 0, 0, ""),
                                     ("url(#dots2)" if back == M else "url(#dots1)", 0, 0, ' opacity="0.55"')):
            s += (f'<text x="{tx + ox:.0f}" y="{ty + oy:.0f}" font-family="Liberation Sans, sans-serif" font-weight="700" font-size="{fs:.0f}" '
                  f'fill="{col}"{extra} transform="rotate({r} {tx + ox:.0f} {ty + oy:.0f})">{ch}</text>')
        cx += fs * (0.62 if ch not in " !.…" else 0.34)
    p.raw(s)
    return p.svg()


def dong_rings(i):
    """Plan 21 : la cloche du bord résonne — ondes taillées autour du mot."""
    p = Pen(1121)
    for k in range(4):
        r = 300 + k * 90 + (i % 2) * 24
        arc_l = [(540 + math.cos(math.radians(a)) * r, 640 + math.sin(math.radians(a)) * r * 0.62) for a in range(140, 221, 20)]
        arc_r = [(540 + math.cos(math.radians(a)) * r, 640 + math.sin(math.radians(a)) * r * 0.62) for a in range(-40, 41, 20)]
        for arc in (arc_l, arc_r):
            cut(p, arc, 14 - k * 3, PAPER)
    # le trois-mâts, souvenir minuscule sous le mot
    p.raw('<g transform="translate(540 1010) scale(0.22) translate(-665 -860)">')
    p.raw(ship(7.5))
    p.raw('</g>')
    return p.svg()


def cri_burst(i):
    """Plan 29 : éclats autour du cri."""
    p = Pen(1131 + i)
    for k in range(18):
        a = math.radians(k * 20 + i * 7)
        r1, r2 = 330 + (k % 3) * 30, 480 + (k % 4) * 50
        cut(p, [(540 + math.cos(a) * r1, 660 + math.sin(a) * r1 * 0.8), (540 + math.cos(a) * r2, 660 + math.sin(a) * r2 * 0.8)], 16 - (k % 3) * 4, V if k % 2 else PAPER, "start")
    return p.svg()


# ================================================================ assemblage
def plans():
    seeds = SEEDS[:4]
    P = {"h0": [], "h1": [], "h2": [], "h3": [], "h4": []}
    # plan 0 (hook) : le niveau de l'eau baisse image par image (seq [0.5, 1.0, 1.5, 2.0]), puis la carafe vide frémit
    for i, (s, lv) in enumerate(zip([3, 21, 40, 57, 74, 3], [1.0, 0.72, 0.45, 0.2, 0.0, 0.0])):
        P["h0"].append([doc(night_table_bg(), s, False, wob=4.5), doc(carafe(lv), s + (9 if i == 5 else 0), True, (14, 18, 12, 0.5), tf="rotate(-2 540 650)")])
    # plan 1 : l'écriture apparaît mot à mot (seq [0.3, 0.7, 1.1] dans le storyboard), puis frémit
    for i, (s, st) in enumerate(zip([3, 21, 40, 57, 3], [0, 1, 2, 3, 3])):
        P["h1"].append([doc(desk_bg(st), s, False, wob=4.5), doc(writing(st), s + (9 if i == 4 else 0), True, (16, 20, 12, 0.5), tf="rotate(-2 540 680)")])
    for i, s in enumerate(seeds):
        P["h2"].append([doc(landscape_bg(), s, False, wob=4.5), doc(house(), s, True, (14, 16, 10, 0.5), tf="rotate(-1.5 290 800)")])
        P["h4"].append([doc(lawn_bg(), s, False, wob=4.5), doc(saluting(i % 2), s, True, (16, 18, 12, 0.5), tf="rotate(-2 540 900)")])
    # plan 3 : le bateau traverse une seule fois, de gauche à droite (anim "once")
    for i, s in enumerate(once_seeds(16)):
        P["h3"].append([doc(river_bg(), s, False, wob=4.5), doc(ship(i * 0.5), s, True, (12, 14, 10, 0.5), tf="rotate(-1 540 600)")])
    P.update({k: [] for k in ("h5", "h6", "h7", "h8", "h9", "h10", "h11")})
    # plan 6 : 2,7 s joués une fois -> 22 images
    rb = river_bg(refl=False)
    for i, s in enumerate(once_seeds(22)):
        t = i / 21
        P["h5"].append([doc(rb, s, False, wob=4.5),
                        doc(ripple(t), s, False, wob=4.5),
                        doc(ship_far(t), s, True, (10, 12, 8, 0.5), tf="rotate(-1 540 600)")])
    for i, s in enumerate(SEEDS[:4]):
        P["h6"].append([doc(fever_bg(), s, False, wob=4.5), doc(fever_heat(i), s, False, wob=4.5),
                        doc(fever_portrait(i), s, True, (16, 18, 12, 0.5), tf="rotate(-2 560 700)")])
        P["h7"].append([doc(bed_side_bg(), s, False, wob=4.5), doc(moon_on_eye(i), s, False, wob=4.5),
                        doc(lying_awake(i), s, True, (14, 18, 12, 0.5), tf="rotate(-1.5 540 900)")])
        P["h9"].append([doc(bedroom_bg("morning", INSERT, glass_x=None), s, False, wob=4.5), doc(table_ring(i), s, False, wob=4.5),
                        doc(carafe_insert(i), s, True, (14, 18, 12, 0.5), tf="rotate(-2 560 800)")])
        P["h10"].append([doc(bedroom_bg("morning", glass_x=None), s, False, wob=4.5),
                         doc(small_carafe(i), s, True, (10, 12, 8, 0.5), tf="rotate(2 790 800)"),
                         doc(staring(i), s, True, (16, 18, 12, 0.5), tf="rotate(-2 330 800)")])
    # plan 9 : 2,4 s joués une fois -> 19 images
    for i, s in enumerate(once_seeds(19)):
        P["h8"].append([doc(bed_top_bg(), s, False, wob=4.5), doc(pressed_sheet(i / 18), s, True, (16, 20, 12, 0.5), tf="rotate(3 530 700)")])
    # plan 12 : les linges apparaissent sur « l'eau », « le lait », « le vin » (seq [1.5, 1.95, 2.35]), puis frémissement
    for i, (s, st) in enumerate(zip([3, 21, 40, 57, 74], [0, 1, 2, 3, 3])):
        P["h11"].append([doc(bedroom_bg("candle", INSERT, glass_x=None, with_candle=True), s, False, wob=4.5),
                         doc(wrapping(st), s, True, (14, 18, 12, 0.5), tf="rotate(-1.5 540 1000)")])
    # ---- paquet 3 : plans 13 à 19. Dans un plan « once », le décor reprend les 4 graines de boucle (rendu une fois chacune).
    for i, s in enumerate(SEEDS[:4]):
        P.setdefault("h12", []).append([doc(bedroom_bg("morning", INSERT, glass_x=None, with_candle="out"), s, False, wob=4.5),
                                        doc(wrapping(3), s, True, (14, 18, 12, 0.5), tf="rotate(-1.5 540 1000)")])
        P.setdefault("h13", []).append([doc(bedroom_bg("morning", (2.0, 560, 960), glass_x=None, with_candle="out"), s, False, wob=4.5),
                                        doc(milk_empty(i), s, True, (16, 20, 12, 0.5), tf="rotate(-2 556 900)")])
        P.setdefault("h18", []).append([doc(clipping_bg(), s, False, wob=4.5),
                                        doc(pince_nez(i), s, True, (12, 14, 8, 0.5), tf="rotate(-6 800 900)")])
    for i, s in enumerate(SEEDS[:3]):
        P.setdefault("h17", []).append([doc(library_bg(book_on_table=True), s, False, wob=4.5),
                                        doc(armchair(i), s, True, (16, 20, 12, 0.5), tf="rotate(-2 450 800)")])
    gb, gw, lb = garden_bg(), garden_bg(wide=True), library_bg()
    for i, s in enumerate(once_seeds(19)):
        P.setdefault("h14", []).append([doc(gb, SEEDS[i % 4], False, wob=4.5), doc(rose_break(i / 18), s, True, (14, 18, 12, 0.5), tf="rotate(-1 540 800)")])
    for i, s in enumerate(once_seeds(14)):
        P.setdefault("h15", []).append([doc(gw, SEEDS[i % 4], False, wob=4.5), doc(float_trail(i / 13), s, False, wob=4.5),
                                        doc(floating_rose(i / 13), s, True, (14, 20, 12, 0.5))])
    for i, s in enumerate(once_seeds(15)):
        P.setdefault("h16", []).append([doc(lb, SEEDS[i % 4], False, wob=4.5), doc(page_turn(i / 14), s, True, (14, 18, 12, 0.5), tf="translate(500 880) scale(1.3) rotate(-1.5) translate(-500 -900)")])
    # ---- paquet 4 : plans 20 à 32 (21 et 29 sont des aplats : pas d'image h20 ni h28)
    mb = brazil_map_bg()
    for i, s in enumerate(once_seeds(22)):
        P.setdefault("h19", []).append([doc(mb, SEEDS[i % 4], False, wob=4.5), doc(map_carafe(i / 21), s, True, (14, 18, 12, 0.5), tf="rotate(-2 560 800)")])
    rbs, so = river_bg(refl=False), storm_overlay()
    for i, s in enumerate(SEEDS[:4]):
        P.setdefault("h21", []).append([doc(rbs, s, False, wob=4.5), doc(so, s, False, wob=4.5), doc(ship_far(1.0), s, True, (8, 10, 6, 0.5))])
    name_stages = [[("19 août.", 250, 400, 110), ("Il s'appelle…", 250, 560, 92)]]
    name_stages.append(name_stages[0] + [("le Horla.", 250, 740, 150)])
    nibs = [(840, 548), (930, 728), (930, 728), (930, 728), (930, 728)]
    for i, (s, st, bl) in enumerate(zip([3, 21, 40, 57, 74], [0, 1, 1, 1, 1], [0, 0, 0.5, 1, 1])):
        P.setdefault("h22", []).append([doc(journal_bg(name_stages[st], blot=bl), s, False, wob=4.5),
                                        doc(quill_at(*nibs[i]), s, True, (16, 20, 12, 0.5), tf="rotate(-2 540 680)")])
    for i, s in enumerate(SEEDS[:4]):
        P.setdefault("h23", []).append([doc(armoire_bg(1.0), s, False, wob=4.5), doc(at_mirror(i), s, True, (16, 18, 12, 0.5), tf="rotate(-1.5 330 800)")])
    for i, s in enumerate(once_seeds(14)):
        r = max(0.0, 1 - i / 7)
        P.setdefault("h24", []).append([doc(armoire_bg(r, mood="wide"), s, False, wob=4.5),
                                        doc(at_mirror(i, "wide"), SEEDS[i % 4], True, (16, 18, 12, 0.5), tf="rotate(-1.5 330 800)")])
    Z = (1.3, 900, 650)
    for i, s in enumerate(once_seeds(19)):
        u = i / 18
        P.setdefault("h25", []).append([doc(armoire_bg(0.08 + 0.4 * u * u, brume=0.2 + 0.8 * u, zoom=Z, mood="wide"), s, False, wob=4.5),
                                        doc(at_mirror(i, "wide", zoom=Z), SEEDS[i % 4], True, (16, 18, 12, 0.5), tf="rotate(-1.5 330 800)")])
    ng = night_garden_bg()
    for i, s in enumerate(once_seeds(25)):
        t = i / 24
        P.setdefault("h26", []).append([doc(ng, SEEDS[i % 4], False, wob=4.5), doc(fire_glow(t), s, False, wob=4.5),
                                        doc(house_fire(t, i), s, True, (14, 18, 12, 0.5), tf="rotate(-1 540 800)")])
    for i, s in enumerate(SEEDS[:4]):
        P.setdefault("h27", []).append([doc(facade_bg(1.0, i), s, False, wob=4.5), doc(servants(i), s, True, (16, 20, 12, 0.5), tf="rotate(-1.5 540 600)")])
        P.setdefault("h29", []).append([doc(night_garden_bg(path_trace=True), s, False, wob=4.5), doc(far_fire(i), s, False, wob=4.5),
                                        doc(from_behind(i), s, True, (14, 18, 12, 0.5), tf="rotate(-1 420 1000)")])
        P.setdefault("h31", []).append([doc(last_desk_bg(), s, False, wob=4.5), doc(last_carafe(i), s, True, (12, 14, 10, 0.5), tf="rotate(3 860 1100)")])
    base = [("10 septembre.", 250, 400, 110)]
    L1, L2 = (250, 600, 84), (250, 740, 84)
    stages = [base, base + [("il va donc", *L1)], base + [("il va donc falloir", *L1), ("que", *L2)],
              base + [("il va donc falloir", *L1), ("que je me tue,", *L2)], base + [("il va donc falloir", *L1), ("que je me tue, moi !", *L2)]]
    nibs = [(780, 380), (640, 580), (840, 720), (790, 720), (990, 716)]
    for i, (s, st) in enumerate(zip([3, 21, 40, 57, 74, 3], [0, 1, 2, 3, 4, 4])):
        P.setdefault("h30", []).append([doc(journal_bg(stages[st]), s, False, wob=4.5),
                                        doc(quill_at(*nibs[st]), s + (9 if i == 5 else 0), True, (16, 20, 12, 0.5), tf="rotate(-2 540 680)")])
    # ---- plans muets (21, 29) : aplat texturé de la série + onomatopée
    fv, fk = flat_bg(V), flat_bg(INK, 1102)
    for i, s in enumerate(SEEDS[:4]):
        P.setdefault("h20", []).append([doc(fv, s, False, wob=4.5), doc(dong_rings(i), s, False, wob=4.5),
                                        doc(onomatopee("DONG…", 130, 720, 190, M, i, rot=-5), s, True, (16, 20, 12, 0.5))])
    for i, s in enumerate(SEEDS[:3]):
        P.setdefault("h28", []).append([doc(fk, s, False, wob=4.5), doc(cri_burst(i), s, False, wob=4.5),
                                        doc(onomatopee("AAAH !", 130, 760, 196, V, i, rot=-8, shake=10, grow=0.1), s, True, (16, 20, 12, 0.5))])
    return P


if __name__ == "__main__":
    sys.path.insert(0, os.path.join(_here, "dessin"))
    from generer import main
    main()
