#!/usr/bin/env python3
"""Crime et châtiment (N° 04) : encres rouge chemise + ocre laiton, mode normal (papier clair, grands noirs).
Règle du livre : le visage de Raskolnikov est toujours coupé en deux, une moitié sur le papier éclairée à l'ocre,
l'autre taillée dans le noir (« raskol » : schisme). La coupure suit l'histoire. Le rouge reste rare (la chemise
à partir du crime, la faute) ; jamais de sang.
Plans 1 à 4 (d1-d4) : le visage que l'ombre coupe en deux (hook), les roubles repoussés et le calcul,
la porte du commissariat et les menottes, Saint-Pétersbourg écrasé de chaleur.

Organisation : BIBLIOTHÈQUE DE L'ÉPISODE (Raskolnikov, le réduit sous les toits), puis une section par plan,
puis plans(). Rien ici ne vient d'un autre livre, rien ici ne servira à un autre livre.
Lancer depuis la racine du dépôt (outils dans outils/, images dans img/<livre>/, brouillons dans out/) :
    python livres/04-dostoievski-crime-et-chatiment/04-dostoievski-crime-et-chatiment.py --brouillon d1 d2
    python livres/04-dostoievski-crime-et-chatiment/04-dostoievski-crime-et-chatiment.py d1 d2
    python livres/04-dostoievski-crime-et-chatiment/04-dostoievski-crime-et-chatiment.py        (tous les plans)
"""
import math, os, sys
_args = sys.argv[1:]
_here = os.path.dirname(os.path.abspath(__file__))
_sd = _args[_args.index("--scripts") + 1] if "--scripts" in _args else next(
    (d for d in (os.path.join(_here, "..", "..", "outils"), os.path.join(_here, "scripts"), os.path.join(os.getcwd(), "outils")) if os.path.exists(os.path.join(d, "riso.py"))), "outils")
sys.path.insert(0, _sd)
import riso as R
R.use_palette(c1="#d0142c", c2="#c9a227", shadow="#2a0a0e")
from riso import *          # importé APRÈS use_palette : C1, C2, INK... sont à jour
from render import make_plans, contact_sheet
BOOK = "04-dostoievski-crime-et-chatiment"   # images : img/<BOOK>/<BOOK>-pNN_<k>.jpg

RED, OCHRE = C1, C2


def ease(t):
    return 1 - (1 - t) ** 3


def under(p, d, fill, lw=6, k=1.0):
    """Forme papier, couleur décalée (k = force du décalage), trait d'encre."""
    p.raw(f'<path d="{d}" fill="{PAPER}"/>')
    p.raw(f'<path d="{d}" fill="{fill}" transform="translate({DX * k},{DY * k})" filter="url(#spk)"/>')
    p.raw(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{lw}" stroke-linecap="round" stroke-linejoin="round"/>')


# ################################################################ BIBLIOTHÈQUE DE L'ÉPISODE (Crime et châtiment seulement)
# ================================================================ LE RÉDUIT SOUS LES TOITS (plans 1, 5, 21)
def garret_wall(p, seed_rows=0):
    """Mur du réduit : papier peint à rayures ocre passées et petits losanges, lambeaux qui se décollent."""
    p.raw(paper_rect())
    # rayures verticales irrégulières
    x = -10
    k = 0
    while x < W + 20:
        w = p.R.uniform(26, 40)
        if k % 2 == 0:
            pts = [(x, -10), (x + w, -10), (x + w + p.R.uniform(-4, 4), H + 10), (x + p.R.uniform(-4, 4), H + 10)]
            p.raw(f'<path d="{poly(pts)}" fill="{OCHRE}" opacity="0.34" filter="url(#spk)"/>')
        else:
            for y in range(40 + (k * 23) % 60, H, 92):
                lz = [(x + w / 2, y - 12), (x + w / 2 + 7, y), (x + w / 2, y + 12), (x + w / 2 - 7, y)]
                p.raw(f'<path d="{poly(lz)}" fill="none" stroke="{INK}" stroke-width="2" opacity="0.7"/>')
        x += w
        k += 1


def peel(p, x, y, w, h, flip=1):
    """Lambeau de papier peint qui se décolle : plâtre nu dessous (trame), languette retournée."""
    hole = [(x, y), (x + w * 0.6, y - h * 0.08), (x + w, y + h * 0.3), (x + w * 0.8, y + h), (x + w * 0.15, y + h * 0.85), (x - w * 0.1, y + h * 0.4)]
    p.raw(f'<path d="{p.hand(hole, 2, True)}" fill="{PAPER}"/>')
    p.raw(f'<path d="{p.hand(hole, 2, True)}" fill="url(#dots2)" opacity="0.55"/>')
    p.el(p.hand(hole, 2, True), None, True, 3.5, base=False)
    tab = [(x + w * 0.8, y + h), (x + w * 0.15, y + h * 0.85), (x + w * 0.2 + flip * 40, y + h * 1.35), (x + w * 0.9 + flip * 30, y + h * 1.5)]
    under(p, p.hand(tab, 1.5, True), OCHRE, 4, 0.7)
    for c in range(3):
        p.line([(x + w * (0.3 + c * 0.2) + flip * 10, y + h * 1.0 + c * 6), (x + w * (0.35 + c * 0.2) + flip * 30, y + h * 1.35)], 2, 1)


def skylight(p, x0, y0, x1, y1, glow=True):
    """Lucarne dans le plafond en pente : vitre ocre de lumière, croisillon noir."""
    win = [(x0, y0), (x1, y0 + 20), (x1 - 30, y1), (x0 + 20, y1 - 14)]
    if glow:
        p.raw(f'<path d="{p.hand(win, 1.5, True)}" fill="{OCHRE}" filter="url(#spk)"/>')
        p.raw(f'<path d="{p.hand(win, 1.5, True)}" fill="url(#dots2)" opacity="0.6"/>')
    p.raw(f'<path d="{p.hand(win, 1.5, True)}" fill="none" stroke="{INK}" stroke-width="14" stroke-linejoin="round"/>')
    mx0, my0 = (x0 + x1) / 2, y0 + 10
    mx1, my1 = (x0 + x1) / 2 - 5, y1 - 7
    p.line([(mx0, my0), (mx1, my1)], 9, 1)
    p.line([((x0 + x0 + 20) / 2, (y0 + y1 - 14) / 2), ((x1 + x1 - 30) / 2, (y0 + 20 + y1) / 2)], 9, 1)


# ================================================================ RASKOLNIKOV (même tête dans tous les plans de l'épisode)
# Face, coordonnées du plan 1 (centre ~ 540, 600). Visage maigre, joues creuses, cheveux châtains sur le front,
# chapeau haut et rond tout cabossé. La coupure (cut) : tout ce qui est à droite de x = cut est taillé dans le noir.
FACE = [(410, 380), (470, 366), (540, 362), (610, 366), (670, 380), (690, 450), (696, 530), (686, 600), (664, 670),
        (630, 740), (588, 790), (540, 806), (492, 790), (450, 740), (416, 670), (394, 600), (384, 530), (390, 450)]
NECK = [(474, 760), (606, 760), (618, 930), (462, 930)]
COAT = [(80, H + 30), (120, 1120), (250, 1040), (430, 980), (470, 940), (610, 940), (650, 980), (830, 1040), (960, 1120), (1000, H + 30)]


def hat(p, dark=False):
    """Chapeau haut et rond, cabossé, bord déchiré à gauche."""
    crown = [(392, 360), (380, 250), (392, 168), (430, 126), (520, 112), (610, 118), (668, 150), (690, 230), (684, 330), (676, 366)]
    brim = [(300, 386), (360, 352), (450, 338), (560, 334), (680, 346), (770, 372), (742, 398), (640, 392), (540, 392), (430, 396), (330, 404)]
    p.raw(f'<path d="{p.hand(crown, 1.4, True)}" fill="{INK}"/>')
    # cabosses et usure taillées en clair
    cut(p, [(470, 150), (520, 200), (512, 270)], 9)
    cut(p, [(600, 140), (628, 210), (640, 300)], 6)
    cut(p, [(420, 220), (424, 300)], 5)
    p.raw(f'<path d="{taper_d([(400, 330), (540, 312), (676, 326)], 18, "x")}" fill="{OCHRE}" filter="url(#spk)"/>')   # ruban terni
    p.raw(f'<path d="{p.hand(brim, 1.2, True)}" fill="{INK}"/>')
    cut(p, [(340, 382), (440, 372), (560, 368)], 5)
    # bord déchiré : petites dents
    for k in range(5):
        x = 312 + k * 14
        p.raw(f'<path d="{poly([(x, 398), (x + 6, 414 + (k % 2) * 8), (x + 12, 400)])}" fill="{INK}"/>')


def raskol_head(p, cut_x=10000, gaze="ahead"):
    """Tête de face. cut_x : abscisse de la coupure ombre/lumière (10000 = tout éclairé)."""
    sil = FACE
    # --- cou, col, manteau (en clair, allégés : ils passent dans la zone des sous-titres)
    p.el(p.hand(NECK, 0.8, True), None, True, 5)
    p.raw(f'<path d="{sm([(486, 770), (540, 800), (596, 770), (600, 830), (540, 850), (482, 830)], n=4)}" fill="url(#dots2)"/>')
    p.raw(f'<path d="{p.hand(COAT, 1.6, True)}" fill="{PAPER}"/>')
    p.raw(f'<path d="{p.hand(COAT, 1.6, True)}" fill="url(#hatch2)" opacity="0.45" transform="translate({DX},{DY})"/>')
    p.el(p.hand(COAT, 1.6, True), None, True, 7, base=False)
    lapel_l = [(470, 940), (430, 980), (400, 1100), (470, 1200), (520, 1010)]
    lapel_r = mirror(lapel_l, 540)
    for lp in (lapel_l, lapel_r):
        under(p, p.hand(lp, 1, True), OCHRE, 6, 0.8)
    # --- oreilles
    for s in (1, -1):
        ex = 540 + s * 152
        ear = [(ex, 478), (ex + s * 24, 488), (ex + s * 28, 540), (ex + s * 16, 584), (ex, 580)]
        under(p, p.hand(ear, 0.6, True), OCHRE, 4, 0.5)
        p.line([(ex + s * 8, 500), (ex + s * 16, 536), (ex + s * 8, 566)], 2.6, 0.4)
    # --- visage : papier, joues creuses en trame ocre
    p.raw(f'<path d="{p.hand(sil, 0.8, True)}" fill="{PAPER}"/>')
    for s in (1, -1):
        hollow = [(540 + s * 134, 580), (540 + s * 120, 650), (540 + s * 92, 720), (540 + s * 80, 660), (540 + s * 96, 594)]
        p.raw(f'<path d="{sm(hollow, n=4)}" fill="url(#dots2)"/>')
    p.raw(f'<path d="{sm([(420, 384), (660, 384), (650, 420), (430, 424)], n=4)}" fill="{OCHRE}" opacity="0.8" filter="url(#spk)"/>')  # ombre du bord
    p.el(p.hand(sil, 0.8, True), None, True, 6, base=False)
    # --- cheveux châtains : mèches sous le chapeau, sur le front et les tempes
    for s in (1, -1):
        side = [(540 + s * 130, 372), (540 + s * 160, 420), (540 + s * 166, 500), (540 + s * 150, 540), (540 + s * 138, 460), (540 + s * 112, 400)]
        p.raw(f'<path d="{p.hand(side, 0.8, True)}" fill="{INK}"/>')
    for (a, b, w) in (((440, 392), (462, 446), 26), ((494, 390), (506, 456), 30), ((556, 392), (548, 440), 22), ((606, 390), (626, 436), 20)):
        p.raw(f'<path d="{taper_d([a, ((a[0] + b[0]) / 2 + 6, (a[1] + b[1]) / 2), b], w, "start")}" fill="{INK}"/>')
    # --- sourcils froncés (le bout intérieur baisse)
    p.raw(f'<path d="{taper_d([(432, 486), (476, 468), (524, 484)], 14, "end")}" fill="{INK}"/>')
    p.raw(f'<path d="{taper_d([(556, 484), (604, 468), (648, 486)], 14, "start")}" fill="{INK}"/>')
    p.line([(532, 470), (536, 494)], 3, 0.4)
    # --- yeux enfoncés, cernes
    px = {"ahead": 0, "side": 9}[gaze]
    for cx in (478, 602):
        lid = [(cx - 36, 522), (cx - 6, 507), (cx + 32, 518), (cx + 2, 535)]
        p.raw(f'<path d="{sm(lid, n=4)}" fill="{WHITE}" stroke="{INK}" stroke-width="4.5"/>')
        p.raw(f'<circle cx="{cx + px - 2}" cy="521" r="11" fill="{INK}"/>')
        p.raw(f'<circle cx="{cx + px + 2}" cy="517" r="3" fill="{WHITE}"/>')
        p.line([(cx - 38, 518), (cx - 4, 501), (cx + 34, 514)], 5, 0.4)                       # paupière lourde
        p.line([(cx - 28, 548), (cx + 2, 558), (cx + 28, 548)], 2.6, 0.5)                    # cerne
        p.raw(f'<path d="{sm([(cx - 30, 544), (cx + 2, 554), (cx + 30, 544), (cx + 6, 572), (cx - 18, 566)], n=4)}" fill="url(#dots2)"/>')
    # --- nez long et fin (côté éclairé)
    p.line([(536, 512), (530, 580), (522, 628)], 4.5, 0.6)
    p.raw(f'<path d="{sm([(522, 628), (510, 644), (528, 652), (548, 648)], n=3)}" fill="none" stroke="{INK}" stroke-width="4"/>')
    p.line([(556, 646), (568, 640)], 4, 0.4)
    p.raw(f'<path d="{sm([(520, 652), (534, 660), (546, 654), (534, 648)], n=3)}" fill="{INK}"/>')
    # --- bouche serrée
    p.line([(488, 704), (512, 700), (538, 706), (566, 699), (592, 704)], 5.5, 0.5)
    p.line([(514, 722), (540, 726), (562, 721)], 2.6, 0.4)
    p.line([(496, 772), (540, 784), (584, 772)], 2.4, 0.6)                                    # menton
    # barbe de quelques jours : points d'encre
    for k in range(80):
        x, y = p.R.uniform(450, 630), p.R.uniform(670, 800)
        if (x - 540) ** 2 / 96 ** 2 + (y - 730) ** 2 / 76 ** 2 < 1 and not (480 < x < 600 and 692 < y < 730):
            p.raw(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="1.6" fill="{INK}"/>')
    hat(p)
    # --- la coupure : moitié droite taillée dans le noir (visage, oreille, cou ; pas le col)
    if cut_x < 1000:
        clip = "".join(f'<path d="{p.hand(s_, 0.8, True)}"/>' for s_ in (sil, NECK))
        clip += f'<path d="{sm([(690, 470), (724, 484), (726, 590), (690, 590)], n=3)}"/>'
        edge = [(cut_x + math.sin(k * 1.7) * 6, 300 + k * 60) for k in range(11)]
        dark = edge + [(1100, 900), (1100, 300)]
        p.raw(f'<clipPath id="half">{clip}</clipPath>')
        p.raw(f'<g clip-path="url(#half)"><path d="{poly(dark)}" fill="{INK}"/>')
        for (a, b, c_, w) in (((666, 560), (646, 640), (612, 716), 9), ((684, 452), (690, 520), (680, 580), 6),
                              ((590, 790), (596, 850), (592, 920), 7), ((574, 700), (602, 712), (630, 706), 4)):
            if a[0] > cut_x + 10:
                cut(p, [a, b, c_], w)
        if cut_x < 680:   # l'oreille dans le noir : son pli taillé
            cut(p, [(700, 500), (708, 536), (700, 566)], 4)
        p.raw('</g>')
        if cut_x < 570:   # l'œil du côté noir : seulement la paupière et l'éclat, taillés en clair
            p.raw(f'<path d="{sm([(566, 522), (596, 507), (634, 518), (604, 535)], n=4)}" fill="none" stroke="{PAPER}" stroke-width="3.5"/>')
            p.raw(f'<circle cx="{604 + px}" cy="517" r="3.5" fill="{WHITE}"/>')
            p.raw(f'<path d="{taper_d([(556, 484), (604, 468), (648, 486)], 6, "start")}" fill="{PAPER}"/>')
    collar_tie(p)


def collar_tie(p):
    """Col de chemise froissé et foulard noué lâche, posés par-dessus le cou (et sa moitié noire)."""
    collar = [(480, 904), (540, 966), (600, 904), (618, 950), (540, 1024), (462, 950)]
    p.el(p.hand(collar, 0.8, True), None, True, 5)
    knot = [(520, 990), (560, 988), (566, 1030), (540, 1044), (516, 1030)]
    p.raw(f'<path d="{p.hand(knot, 0.8, True)}" fill="{INK}"/>')
    p.raw(f'<path d="{taper_d([(526, 1038), (500, 1120), (480, 1210)], 26, "start")}" fill="{INK}"/>')
    p.raw(f'<path d="{taper_d([(556, 1038), (580, 1130), (572, 1200)], 22, "start")}" fill="{INK}"/>')
    for (x, y) in ((470, 1090), (612, 1090)):
        p.line([(x, y), (x + 12, y + 70), (x + 4, y + 140)], 3, 1.2)


# ################################################################ PLAN 1 (hook) : l'ombre coupe son visage en deux
def garret_face_bg():
    p = Pen(4101)
    garret_wall(p)
    # plafond en pente à gauche, avec la lucarne qui éclaire
    slope = [(-20, -20), (560, -20), (180, 520), (-20, 760)]
    p.raw(f'<path d="{p.hand(slope, 2, True)}" fill="{PAPER}"/>')
    p.raw(f'<path d="{p.hand(slope, 2, True)}" fill="url(#hatch2)" opacity="0.35"/>')
    for k in range(6):
        p.line([(40 + k * 90, -10), (-10 + k * 40, 600 - k * 70)], 3, 2)
    p.line([(560, -20), (180, 520), (-20, 760)], 8, 2)
    skylight(p, 60, 120, 330, 380)
    # faisceau de lumière en diagonale depuis la lucarne
    beam = [(150, 380), (330, 400), (900, 1080), (560, 1240)]
    p.raw(f'<path d="{p.hand(beam, 3, True)}" fill="url(#dots2)" opacity="0.5"/>')
    # papier peint qui se décolle, à droite
    peel(p, 820, 190, 150, 170, -1)
    peel(p, 760, 760, 110, 120, 1)
    # étagère : pile de livres, bougie consumée, assiette vide
    p.line([(700, 640), (1090, 626)], 9, 1.5)
    for k, (w, h) in enumerate(((40, 110), (34, 90), (46, 120), (30, 80))):
        x = 760 + sum(ww for ww, _ in ((40, 0), (34, 0), (46, 0), (30, 0))[:k]) + k * 6
        bk = [(x, 636 - h), (x + w, 636 - h - 2), (x + w + 2, 634), (x, 636)]
        under(p, p.hand(bk, 0.8, True), OCHRE if k % 2 else "url(#hatch2)", 4, 0.6)
    p.el(p.hand([(960, 600), (1000, 598), (1000, 630), (958, 632)], 0.6, True), None, True, 4)
    p.line([(980, 598), (982, 576)], 3, 0.4)
    p.line([(986, 570), (972, 520), (990, 470)], 3, 1.2)       # filet de fumée
    # zone des sous-titres : plancher simple, quelques lattes
    p.raw(f'<path d="{p.hand([(-20, 1170), (W + 20, 1150), (W + 20, H + 20), (-20, H + 20)], 2, True)}" fill="{PAPER}"/>')
    for k in range(4):
        p.line([(-10, 1200 + k * 44), (W + 10, 1186 + k * 46)], 2.4, 2.5, dash="70 26")
    p.raw(grain())
    return p.svg()


def raskol_cut(t):
    """t = 0 : tout éclairé ; t = 1 : la coupure s'arrête au milieu du visage."""
    p = Pen(4111)
    cx = 1040 - (1040 - 560) * ease(t)
    raskol_head(p, cut_x=cx)
    return p.svg()


def shadow_sweep(t):
    """Ombre du montant de la lucarne qui balaie le mur, en même temps que la coupure."""
    p = Pen(4121)
    x = 1080 - (1080 - 560) * ease(t)
    band = [(x, -20), (x + 700, -20), (x + 700, H + 20), (x + 40, H + 20)]
    p.raw(f'<path d="{poly(band)}" fill="{INK}" opacity="0.22"/>')
    return p.svg()


# ################################################################ PLAN 2 : les roubles repoussés, le calcul
def table_bg(lines):
    """Le dessus de la table vu d'en haut ; la feuille de calcul se remplit (lines = 0 à 5)."""
    p = Pen(4201)
    p.raw(paper_rect())
    # planches de la table, fil du bois ocre
    for k in range(7):
        y0 = -20 + k * 200
        bd = [(-20, y0), (W + 20, y0 + 6), (W + 20, y0 + 196), (-20, y0 + 192)]
        if k < 5:
            p.raw(f'<path d="{poly(bd)}" fill="{OCHRE}" opacity="{0.22 + (k % 2) * 0.1}" filter="url(#spk)"/>')
        p.line([(-10, y0 + 2), (W + 10, y0 + 8)], 5, 2)
        for g in range(3 if k < 5 else 1):
            yy = y0 + 50 + g * 46
            p.line([(-10, yy), (300, yy + 8), (640, yy - 6), (W + 10, yy + 4)], 2, 3, dash="120 40")
    # nœud du bois
    p.raw(f'<path d="{p.hand(ell(880, 300, 40, 18, 14), 1, True)}" fill="none" stroke="{INK}" stroke-width="3"/>')
    p.raw(f'<path d="{p.hand(ell(880, 300, 20, 8, 12), 1, True)}" fill="none" stroke="{INK}" stroke-width="2.5"/>')
    # bougie vue d'en haut, en haut à droite
    p.raw(f'<path d="{p.hand(ell(930, 120, 90, 90, 18), 2, True)}" fill="url(#dots2)" opacity="0.7"/>')
    under(p, p.hand(ell(930, 120, 44, 44, 16), 1, True), OCHRE, 4, 0.5)
    p.el(p.hand(ell(930, 120, 18, 18, 12), 0.6, True), None, True, 4)
    p.raw(f'<circle cx="930" cy="120" r="5" fill="{INK}"/>')
    # la feuille, légèrement de biais, en haut à gauche
    sheet = [(90, 90), (560, 70), (580, 640), (110, 668)]
    p.raw(f'<path d="{p.hand(sheet, 1, True)}" fill="{OCHRE}" transform="translate(12,12)" filter="url(#spk)"/>')
    p.el(p.hand(sheet, 1, True), None, True, 5)
    p.raw(f'<g transform="rotate(-2.5 330 370)">')
    # lignes griffonnées (calculs), puis le calcul lisible, puis le cercle rouge
    rows = [(150, 150, 380), (150, 200, 300), (150, 250, 420)]
    for k, (x, y, L) in enumerate(rows):
        if lines > k:
            pts = [(x + i * L / 9, y + (math.sin(i * 2.1 + k) * 7)) for i in range(10)]
            p.line(pts, 3.2, 1.5)
            for j in range(3):
                p.text(x + 40 + j * 110, y - 8, ["7", "13", "40", "3", "100", "1"][(k + j) % 6], 26, "Cardo, serif", italic=True, rotate=-4)
    if lines > 3:
        p.text(160, 380, "1 vie", 64, "Cardo, serif", italic=True)
    if lines > 4:
        p.text(160, 470, "= 100 vies", 64, "Cardo, serif", italic=True)
        p.line([(150, 500), (300, 506), (470, 498)], 4, 1.2)
        p.line([(150, 516), (330, 520), (470, 512)], 4, 1.2)
    if lines > 5:
        ring = ell(212, 360, 78, 52, 16, -6)
        p.line(ring + [ring[0], ring[1]], 7, 3, ink=RED)
    p.raw('</g>')
    # plume posée
    p.raw(f'<path d="{taper_d([(600, 560), (520, 640), (460, 700)], 22)}" fill="{PAPER}" stroke="{INK}" stroke-width="3"/>')
    p.line([(610, 552), (456, 706)], 3, 0.6)
    # zone des sous-titres : planches seules, rien de plus
    p.raw(grain())
    return p.svg()


def coin(p, x, y, r=34, face=0):
    under(p, p.hand(ell(x, y, r, r * 0.92, 16), 0.6, True), OCHRE, 4.5, 0.6)
    p.el(p.hand(ell(x, y, r * 0.7, r * 0.64, 14), 0.5, True), None, True, 2.4, base=False)
    if face % 2:
        p.text(x, y + r * 0.28, "1", r * 0.8, "Liberation Serif, serif", 700, anchor="middle")
    else:
        p.raw(f'<path d="{sm(ell(x, y, r * 0.3, r * 0.3, 8), n=3)}" fill="url(#hatch2)"/>')


def note(p, x, y, a, w=230, h=120):
    c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
    T = lambda u, v: (x + u * c - v * s, y + u * s + v * c)
    rect = [T(-w / 2, -h / 2), T(w / 2, -h / 2), T(w / 2, h / 2), T(-w / 2, h / 2)]
    under(p, p.hand(rect, 0.8, True), OCHRE, 4.5, 0.7)
    inner = [T(-w / 2 + 14, -h / 2 + 12), T(w / 2 - 14, -h / 2 + 12), T(w / 2 - 14, h / 2 - 12), T(-w / 2 + 14, h / 2 - 12)]
    p.el(p.hand(inner, 0.6, True), None, True, 2, base=False, dash="6 6")
    p.raw(f'<path d="{sm([T(-30, -24), T(30, -24), T(30, 24), T(-30, 24)], n=3)}" fill="url(#hatch2)"/>')
    p.el(p.hand(ell(*T(0, 0), 20, 20, 10), 0.4, True), None, True, 3, base=False)


def money_hand(t):
    """La pile de roubles glisse vers la gauche, poussée par une main venue de la droite. t de 0 à 1."""
    p = Pen(4211)
    p.raw('<g transform="translate(640 860) scale(1.3) translate(-640 -860)">')
    dx = -300 * ease(t)
    ox, oy = 640 + dx, 840
    # pile : billets en éventail + pièces
    for k, (u, v, a) in enumerate(((-60, -30, -14), (10, -10, 8), (-20, 20, -3))):
        note(p, ox + u, oy + v, a)
    for k, (u, v) in enumerate(((-150, 60), (-100, 100), (-40, 86), (-190, -20), (80, 80))):
        coin(p, ox + u - 30 * ease(t) * (k % 2), oy + v + 10 * ease(t) * (k % 3 - 1), 32 + (k % 2) * 4, k)
    # main (dos de la main, vue d'en haut), doigts vers la gauche, poignet et manche à droite
    hx, hy = ox + 220, oy + 20
    sleeve = [(hx + 140, hy - 90), (W + 60, hy - 120), (W + 60, hy + 150), (hx + 150, hy + 110)]
    p.raw(f'<path d="{p.hand(sleeve, 1.2, True)}" fill="{INK}"/>')
    cut(p, [(hx + 200, hy - 70), (W, hy - 90)], 5)
    cut(p, [(hx + 230, hy + 80), (W, hy + 96)], 4)
    cuff = [(hx + 120, hy - 82), (hx + 160, hy - 92), (hx + 172, hy + 112), (hx + 132, hy + 104)]
    p.el(p.hand(cuff, 0.6, True), None, True, 4)
    palm = [(hx + 130, hy - 70), (hx + 40, hy - 74), (hx - 10, hy - 50), (hx - 18, hy + 50), (hx + 30, hy + 84), (hx + 132, hy + 90)]
    fingers = [[(hx - 6, hy - 50), (hx - 66, hy - 64), (hx - 110, hy - 66)],
               [(hx - 14, hy - 18), (hx - 88, hy - 26), (hx - 142, hy - 24)],
               [(hx - 16, hy + 14), (hx - 86, hy + 18), (hx - 130, hy + 30)],
               [(hx - 10, hy + 46), (hx - 60, hy + 60), (hx - 92, hy + 78)]]
    thumb = [(hx + 40, hy - 74), (hx + 0, hy - 108), (hx - 50, hy - 112)]
    for fg in fingers + [thumb]:
        p.raw(f'<path d="{sm(fg, False, n=4)}" fill="none" stroke="{INK}" stroke-width="40" stroke-linecap="round"/>')
    p.raw(f'<path d="{p.hand(palm, 0.6, True)}" fill="{PAPER}" stroke="{INK}" stroke-width="5"/>')
    for fg in fingers + [thumb]:
        p.raw(f'<path d="{sm(fg, False, n=4)}" fill="none" stroke="{PAPER}" stroke-width="30" stroke-linecap="round"/>')
    for fg in fingers:   # ongles et phalanges
        (x1, y1), (x2, y2), (x3, y3) = fg
        p.line([(x2 + 2, y2 - 9), (x2 - 2, y2 + 9)], 2.4, 0.3)
        p.raw(f'<path d="{sm([(x3 + 4, y3 - 8), (x3 - 8, y3 - 6), (x3 - 8, y3 + 6), (x3 + 4, y3 + 8)], n=3)}" fill="none" stroke="{INK}" stroke-width="2.4"/>')
    p.raw(f'<path d="{sm([(hx + 120, hy - 50), (hx + 60, hy - 40), (hx + 40, hy + 40), (hx + 120, hy + 70)], n=4)}" fill="url(#dots2)"/>')
    for k in range(3):   # tendons
        p.line([(hx + 110, hy - 40 + k * 34), (hx + 10, hy - 34 + k * 30)], 2.2, 0.8)
    if 0.05 < t < 0.9:
        motion_lines(p, [((hx + 160, hy - 130), (hx + 240, hy - 136)), ((hx + 180, hy + 140), (hx + 260, hy + 146))], 5)
    p.raw('</g>')
    return p.svg()


# ################################################################ PLAN 3 : le commissariat, porte entrouverte, couloir vide
def precinct_bg():
    p = Pen(4301)
    p.raw(paper_rect())
    vx, vy = 610, 600          # point de fuite
    # murs : gauche en trame ocre, droite papier ; plafond et sol en perspective
    left = [(-20, -20), (vx - 120, vy - 230), (vx - 120, vy + 210), (-20, H + 20)]
    right = [(W + 20, -20), (vx + 110, vy - 230), (vx + 110, vy + 210), (W + 20, H + 20)]
    ceil = [(-20, -20), (W + 20, -20), (vx + 110, vy - 230), (vx - 120, vy - 230)]
    floor = [(-20, H + 20), (vx - 120, vy + 210), (vx + 110, vy + 210), (W + 20, H + 20)]
    p.raw(f'<path d="{p.hand(left, 2, True)}" fill="{OCHRE}" opacity="0.55" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(left, 2, True)}" fill="url(#dots2)" opacity="0.6"/>')
    p.raw(f'<path d="{p.hand(ceil, 2, True)}" fill="{INK}"/>')
    gouge_rows(p, -20, W + 20, 10, 300, 40, 2, 6, seg=(60, 200), holes=(30, 100))
    # plinthes et lignes de fuite du sol (carreaux)
    for k in range(9):
        x = -200 + k * 170
        p.line([(x, H + 20), (vx - 120 + k * 29, vy + 210)], 3, 1.5)
    for k, y in enumerate((1240, 1080, 960, 880, 840)):
        f = (y - (vy + 210)) / (H + 20 - (vy + 210))
        p.line([(vx - 120 - (vx - 120 + 20) * f, y), (vx + 110 + (W + 20 - vx - 110) * f, y)], 2.6, 1.5)
    for s in (left, right):
        p.el(p.hand(s, 2, True), None, True, 6, base=False)
    # fond du couloir : la porte entrouverte, la lumière ocre par la fente
    door = [(vx - 80, vy - 190), (vx + 70, vy - 190), (vx + 70, vy + 210), (vx - 80, vy + 210)]
    p.raw(f'<path d="{p.hand(door, 1, True)}" fill="{INK}"/>')
    gap = [(vx + 20, vy - 186), (vx + 66, vy - 186), (vx + 66, vy + 208), (vx + 20, vy + 208)]
    p.raw(f'<path d="{p.hand(gap, 0.6, True)}" fill="{OCHRE}" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand([(vx - 80, vy - 190), (vx + 20, vy - 176), (vx + 20, vy + 222), (vx - 80, vy + 210)], 0.6, True)}" fill="{INK}" stroke="{PAPER}" stroke-width="3"/>')
    p.raw(f'<circle cx="{vx + 6}" cy="{vy + 20}" r="7" fill="{OCHRE}"/>')
    # le rai de lumière sur le sol, jusqu'à nous
    rai = [(vx + 20, vy + 210), (vx + 66, vy + 210), (vx + 330, H + 20), (vx + 110, H + 20)]
    p.raw(f'<path d="{p.hand(rai, 1.5, True)}" fill="{OCHRE}" opacity="0.75" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(rai, 1.5, True)}" fill="url(#hatch2)" opacity="0.35"/>')
    # mur de gauche : banc vide
    bench = [(40, 900), (330, 800), (330, 826), (40, 934)]
    under(p, p.hand(bench, 1, True), "url(#hatch2)", 5, 0.6)
    for x, y in ((70, 926), (300, 822)):
        p.line([(x, y), (x + 2, y + 120)], 7, 0.8)
    # mur de droite : avis officiels punaisés, lampe à gaz
    for k, (x, y, w, h) in enumerate(((800, 380, 140, 180), (960, 420, 110, 150))):
        sh = [(x, y), (x + w, y - 10), (x + w + 4, y + h), (x - 2, y + h + 8)]
        under(p, p.hand(sh, 0.8, True), OCHRE, 4, 0.5)
        for j in range(6):
            yy = y + 30 + j * (h - 40) / 6
            p.line([(x + 16, yy), (x + w - 20, yy - 3)], 2.2, 1.2, dash="18 8")
        p.raw(f'<circle cx="{x + w / 2:.0f}" cy="{y + 8:.0f}" r="6" fill="{RED}"/>')       # cachet de cire
    lamp = [(740, 300), (790, 296), (782, 360), (748, 362)]
    p.line([(765, 250), (765, 300)], 5, 0.6)
    under(p, p.hand(lamp, 0.6, True), OCHRE, 4, 0.5)
    p.raw(f'<path d="{p.hand(ell(765, 330, 60, 60, 14), 2, True)}" fill="url(#dots2)" opacity="0.5"/>')
    # le clou des menottes sur le mur de gauche
    p.raw(f'<circle cx="360" cy="420" r="8" fill="{INK}"/>')
    p.raw(grain())
    return p.svg()


def cuffs(i):
    """Les menottes pendues au clou, qui se balancent à peine (boucle)."""
    p = Pen(4311)
    a = [-3, 0, 3, 1][i % 4]
    p.raw(f'<g transform="rotate({a} 360 420)">')
    chain_x = 360
    for k in range(5):
        y = 434 + k * 26
        p.el(p.hand(ell(chain_x + (k % 2) * 2, y, 9 if k % 2 else 6, 14, 10), 0.4, True), None, True, 5, base=False)
    for s, (cx, cy) in ((1, (310, 640)), (-1, (412, 660))):
        ring = ell(cx, cy, 62, 66, 18)
        p.raw(f'<path d="{p.hand(ring, 0.6, True)}" fill="none" stroke="{OCHRE}" stroke-width="22" transform="translate({DX},{DY})" filter="url(#spk)"/>')
        p.raw(f'<path d="{p.hand(ring, 0.6, True)}" fill="none" stroke="{INK}" stroke-width="22"/>')
        p.raw(f'<path d="{p.hand(ell(cx, cy, 62, 66, 18), 0.6, True)}" fill="none" stroke="{PAPER}" stroke-width="5" stroke-dasharray="40 70"/>')
        lock = [(cx - 26, cy - 92), (cx + 26, cy - 92), (cx + 22, cy - 50), (cx - 22, cy - 50)]
        under(p, p.hand(lock, 0.4, True), OCHRE, 4, 0.5)
        p.raw(f'<circle cx="{cx}" cy="{cy - 72}" r="6" fill="{INK}"/>')
    p.line([(310, 548), (340, 520), (360, 564)], 5, 0.6)
    p.line([(412, 568), (390, 530), (362, 564)], 5, 0.6)
    p.raw('</g>')
    return p.svg()


# ################################################################ PLAN 4 : Saint-Pétersbourg, un été étouffant
def city_bg():
    p = Pen(4401)
    p.raw(paper_rect())
    # ciel : chaleur en trame ocre de plus en plus dense vers le soleil
    sky = [(-20, -20), (W + 20, -20), (W + 20, 760), (-20, 780)]
    p.raw(f'<path d="{poly(sky)}" fill="{OCHRE}" opacity="0.28" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(ell(700, 250, 330, 300, 22), 3, True)}" fill="url(#dots2)" opacity="0.8"/>')
    # coupole dorée au loin (ocre), clocher fin
    dome = [(250, 520), (262, 440), (300, 392), (340, 380), (380, 392), (418, 440), (430, 520)]
    p.el(p.hand(dome, 1, False), None, False, 0)
    under(p, p.hand(dome + [(430, 540), (250, 540)], 1, True), OCHRE, 5, 0.9)
    for k in range(5):
        p.line([(272 + k * 34, 530), (300 + k * 20, 400)], 2.4, 1)
    p.line([(340, 380), (340, 320)], 5, 0.5)
    p.line([(322, 340), (358, 340)], 4, 0.4)
    drum = [(236, 540), (444, 540), (444, 640), (236, 640)]
    under(p, p.hand(drum, 1, True), "url(#hatch2)", 5, 0.5)
    for k in range(6):
        x = 254 + k * 34
        p.el(p.hand([(x, 560), (x + 14, 560), (x + 14, 620), (x, 620)], 0.4, True), None, True, 3)
    p.line([(860, 640), (868, 300), (874, 640)], 5, 0.6)       # flèche de l'Amirauté
    under(p, p.hand([(840, 640), (900, 640), (896, 560), (846, 560)], 0.8, True), OCHRE, 4, 0.5)
    # toits en zinc, cheminées, en noir ; une lucarne allumée au dernier étage
    roofs = [(-20, 720), (90, 640), (200, 700), (330, 610), (460, 690), (560, 620), (700, 700), (820, 630), (960, 690), (1100, 620), (1100, 880), (-20, 880)]
    p.raw(f'<path d="{p.hand(roofs, 2, True)}" fill="{INK}"/>')
    for k in range(14):
        x = 20 + k * 78
        cut(p, [(x, 760), (x + 20, 870)], 4)
    for (x, y, h) in ((150, 660, 70), (390, 640, 90), (640, 650, 60), (900, 660, 80)):
        p.raw(f'<path d="{p.hand([(x, y), (x + 30, y), (x + 32, y - h), (x - 2, y - h)], 0.6, True)}" fill="{INK}"/>')
        p.line([(x + 15, y - h - 10), (x + 30, y - h - 60), (x + 10, y - h - 110)], 4, 1.4, ink=INK)
    sky_win = [(560, 690), (610, 686), (612, 740), (562, 744)]
    p.raw(f'<path d="{p.hand(sky_win, 0.6, True)}" fill="{OCHRE}"/>')
    p.line([(586, 688), (587, 742)], 4, 0.3, ink=INK)
    # façades
    p.raw(f'<path d="{p.hand([(-20, 870), (W + 20, 870), (W + 20, 1000), (-20, 1000)], 2, True)}" fill="{PAPER}"/>')
    for k in range(13):
        x = 10 + k * 84
        p.el(p.hand([(x, 892), (x + 40, 890), (x + 40, 954), (x, 956)], 0.6, True), "url(#hatch2)" if k % 3 else OCHRE, True, 3.5)
    p.line([(-10, 870), (W + 10, 866)], 6, 1.5)
    p.line([(-10, 1000), (W + 10, 996)], 6, 1.5)
    # le canal (zone des sous-titres) : quai, garde-fou, eau allégée
    rail_y = 1020
    p.line([(-10, rail_y), (W + 10, rail_y - 6)], 7, 1.2)
    for k in range(22):
        x = 10 + k * 50
        p.line([(x, rail_y - 2), (x + 2, rail_y + 46)], 4, 0.6)
    p.line([(-10, rail_y + 48), (W + 10, rail_y + 42)], 6, 1.2)
    for k in range(6):
        y = 1110 + k * 42
        x0 = p.R.uniform(-60, 120)
        while x0 < W:
            L = p.R.uniform(80, 200)
            p.line([(x0, y), (x0 + L / 2, y - 6), (x0 + L, y)], 2.6, 1.5, ink=OCHRE if k % 2 else INK)
            x0 += L + p.R.uniform(40, 140)
    p.raw(grain())
    return p.svg()


def heat_sun(i):
    """Le soleil écrasant, qui pulse ; l'air tremble au-dessus des toits (boucle)."""
    p = Pen(4411 + i)
    k = [1.0, 1.04, 1.0, 0.97][i % 4]
    r = 150 * k
    p.raw(f'<path d="{p.hand(ell(700, 250, r, r, 22), 1.4, True)}" fill="{OCHRE}" transform="translate({DX},{DY})" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(ell(700, 250, r, r, 22), 1.4, True)}" fill="{PAPER}" stroke="{INK}" stroke-width="7"/>')
    p.raw(f'<path d="{p.hand(ell(700, 250, r * 0.82, r * 0.82, 20), 1.4, True)}" fill="url(#dots2)"/>')
    for j in range(14):
        a = math.radians(j * (360 / 14) + i * 5)
        r1, r2 = r + 26, r + 70 + (j % 3) * 22
        p.raw(f'<path d="{taper_d([(700 + math.cos(a) * r1, 250 + math.sin(a) * r1), (700 + math.cos(a) * r2, 250 + math.sin(a) * r2)], 14, "start")}" fill="{INK}"/>')
    return p.svg()


def heat_haze(i):
    """Ondes de chaleur au-dessus des toits, qui montent d'une image à l'autre."""
    p = Pen(4421 + i)
    for k in range(7):
        y = 600 - k * 40 - (i % 4) * 10
        x0 = 40 + (k * 137) % 200
        while x0 < W - 40:
            pts = [(x0 + j * 22, y + math.sin(j * 1.3 + i + k) * 7) for j in range(6)]
            p.line(pts, 3, 0.6, ink=INK if k % 2 else OCHRE)
            x0 += p.R.uniform(220, 360)
    return p.svg()


# ################################################################ RASKOLNIKOV DE PROFIL (plans 5, 21) et silhouettes de la foule (plans 9, 27)
def raskol_profile(p, x, y, s=1.0, a=0, dark_back=True):
    """Tête de profil tournée vers la gauche, centre de la tête en (x, y). La moitié avant est sur le papier,
    la moitié arrière (nuque, oreille, cheveux) taillée dans le noir : la coupure passe par la tempe."""
    p.raw(f'<g transform="translate({x} {y}) rotate({a}) scale({s})">')
    prof = [(-6, -120), (-60, -104), (-92, -60), (-100, -20), (-112, 10), (-100, 22), (-104, 44), (-96, 58), (-100, 72),
            (-86, 92), (-60, 100), (-40, 128), (10, 132), (60, 100), (96, 40), (104, -30), (80, -90), (40, -120)]
    p.raw(f'<path d="{p.hand(prof, 0.5, True)}" fill="{PAPER}"/>')
    p.raw(f'<path d="{sm([(-60, 40), (-30, 70), (-10, 110), (-50, 96)], n=3)}" fill="url(#dots2)"/>')       # joue creuse
    if dark_back:
        back = [(-6, -124), (40, -124), (84, -92), (108, -30), (100, 40), (64, 104), (14, 136), (-10, 60), (-18, -40)]
        p.raw(f'<clipPath id="pf{int(x)}{int(y)}"><path d="{p.hand(prof, 0.5, True)}"/></clipPath>')
        p.raw(f'<g clip-path="url(#pf{int(x)}{int(y)})"><path d="{sm(back, n=4)}" fill="{INK}"/></g>')
        cut(p, [(30, 0), (40, 30), (32, 60)], 5)                               # pli de l'oreille, taillé
        cut(p, [(10, 90), (30, 110)], 4)
    p.el(p.hand(prof, 0.5, True), None, True, 5, base=False)
    # cheveux sur le front
    p.raw(f'<path d="{taper_d([(-10, -118), (-50, -100), (-74, -66)], 30, "end")}" fill="{INK}"/>')
    # sourcil, œil mi-clos, cerne
    p.raw(f'<path d="{taper_d([(-36, -40), (-60, -46), (-84, -38)], 10, "end")}" fill="{INK}"/>')
    p.raw(f'<path d="{sm([(-78, -24), (-60, -32), (-48, -22), (-62, -18)], n=3)}" fill="{WHITE}" stroke="{INK}" stroke-width="3.5"/>')
    p.raw(f'<circle cx="-68" cy="-24" r="5" fill="{INK}"/>')
    p.line([(-80, -28), (-60, -36), (-44, -26)], 4, 0.3)
    p.line([(-76, -6), (-58, 0)], 2.4, 0.3)
    p.line([(-94, 62), (-80, 64)], 3.5, 0.3)                                   # bouche
    for k in range(18):
        p.raw(f'<circle cx="{p.R.uniform(-80, -20):.0f}" cy="{p.R.uniform(78, 118):.0f}" r="1.5" fill="{INK}"/>')
    p.raw('</g>')


def crowd_figure(p, x, by, h, kind=0, lean=0):
    """Passant de la place aux Foins, en aplat noir : 0 casquette de cocher, 1 fichu de marchande, 2 haut chapeau,
    3 porteur avec un sac sur l'épaule. Propre à ce livre."""
    u = h / 8.0
    p.raw(f'<g transform="rotate({lean} {x} {by})">')
    body = [(x - 1.1 * u, by - 6.2 * u), (x + 1.1 * u, by - 6.2 * u), (x + 1.5 * u, by - 3.0 * u), (x + 1.3 * u, by - 0.2 * u),
            (x + 0.4 * u, by), (x - 0.4 * u, by), (x - 1.3 * u, by - 0.2 * u), (x - 1.5 * u, by - 3.0 * u)]
    if kind == 1:   # jupe large de marchande
        body = [(x - 1.0 * u, by - 6.2 * u), (x + 1.0 * u, by - 6.2 * u), (x + 1.4 * u, by - 3.6 * u), (x + 2.0 * u, by),
                (x - 2.0 * u, by), (x - 1.4 * u, by - 3.6 * u)]
    p.raw(f'<path d="{p.hand(body, 1, True)}" fill="{INK}"/>')
    p.raw(f'<path d="{sm(ell(x, by - 6.9 * u, 0.62 * u, 0.72 * u, 12), n=3)}" fill="{INK}"/>')
    if kind == 0:
        p.raw(f'<path d="{poly([(x - 0.8 * u, by - 7.3 * u), (x + 0.7 * u, by - 7.6 * u), (x + 1.2 * u, by - 7.2 * u), (x - 0.7 * u, by - 7.0 * u)])}" fill="{INK}"/>')
    elif kind == 1:
        p.raw(f'<path d="{p.hand([(x - 0.9 * u, by - 7.0 * u), (x, by - 7.9 * u), (x + 0.9 * u, by - 7.0 * u), (x + 1.3 * u, by - 6.0 * u), (x - 1.3 * u, by - 6.0 * u)], 0.6, True)}" fill="{INK}"/>')
        cut(p, [(x - 1.0 * u, by - 6.3 * u), (x + 1.0 * u, by - 6.3 * u)], 2.5, OCHRE)
    elif kind == 2:
        p.raw(f'<path d="{poly([(x - 0.55 * u, by - 7.4 * u), (x - 0.5 * u, by - 8.8 * u), (x + 0.5 * u, by - 8.8 * u), (x + 0.55 * u, by - 7.4 * u)])}" fill="{INK}"/>')
        p.line([(x - 0.9 * u, by - 7.4 * u), (x + 0.9 * u, by - 7.4 * u)], 0.18 * u, 0.3)
    else:
        p.raw(f'<path d="{p.hand([(x + 0.2 * u, by - 6.4 * u), (x + 1.9 * u, by - 7.6 * u), (x + 2.4 * u, by - 6.2 * u), (x + 1.2 * u, by - 5.4 * u)], 0.8, True)}" fill="{INK}"/>')
        cut(p, [(x + 1.0 * u, by - 7.0 * u), (x + 2.0 * u, by - 6.4 * u)], 2.5, OCHRE)
    cut(p, [(x - 0.9 * u, by - 5.6 * u), (x - 1.1 * u, by - 3.2 * u)], 2.5)
    p.raw('</g>')


# ################################################################ PLAN 5 : le réduit, il est allongé de profil
def garret_bed_bg():
    p = Pen(4501)
    garret_wall(p)
    # plafond très bas en pente, qui écrase la pièce (en haut à droite cette fois)
    slope = [(300, -20), (W + 20, -20), (W + 20, 420), (720, 320)]
    p.raw(f'<path d="{p.hand([(300, -20), (W + 20, -20), (W + 20, 430), (-20, 250), (-20, -20)], 2, True)}" fill="{PAPER}"/>')
    p.raw(f'<path d="{p.hand([(300, -20), (W + 20, -20), (W + 20, 430), (-20, 250), (-20, -20)], 2, True)}" fill="url(#hatch2)" opacity="0.4"/>')
    for k in range(7):
        p.line([(-10 + k * 170, 254 + k * 25), (60 + k * 170, -10)], 3, 2)
    p.line([(-20, 250), (W + 20, 430)], 9, 2)
    skylight(p, 780, 120, 990, 330)
    # deux lambeaux de papier peint, une fissure
    peel(p, 90, 360, 130, 150, 1)
    peel(p, 860, 520, 120, 130, -1)
    p.line([(520, 330), (540, 420), (520, 480), (548, 560)], 3, 2)
    # le divan défoncé (vu de côté), tissu ocre usé, ressort qui sort
    sofa = [(60, 760), (200, 720), (900, 730), (1040, 770), (1040, 980), (60, 980)]
    under(p, p.hand(sofa, 2, True), OCHRE, 7, 0.9)
    seat = [(80, 860), (1020, 850), (1030, 900), (70, 910)]
    p.el(p.hand(seat, 2, True), "url(#hatch2)", True, 5)
    for k in range(4):
        p.line([(240 + k * 210, 740), (250 + k * 205, 850)], 3, 2)
    spring = [(700 + 10 * math.cos(k * 1.4), 852 - k * 9) for k in range(8)]
    p.line(spring, 3.5, 0.4)
    for (x0) in (90, 990):
        p.line([(x0, 980), (x0 + 6, 1050)], 12, 0.6)
    # au sol : bottes, livres empilés, assiette vide (allégé : zone des sous-titres)
    p.raw(f'<path d="{p.hand([(-20, 1050), (W + 20, 1040), (W + 20, H + 20), (-20, H + 20)], 2, True)}" fill="{PAPER}"/>')
    for k in range(4):
        p.line([(-10, 1090 + k * 60), (W + 10, 1080 + k * 62)], 2.4, 2.5, dash="80 30")
    p.el(p.hand(ell(820, 1110, 70, 18, 14), 1, True), None, True, 4)
    p.raw(grain())
    return p.svg()


def lying(i):
    """Raskolnikov allongé sur le divan, la tête sur son manteau roulé, de profil ; la poitrine se soulève (boucle)."""
    p = Pen(4511)
    br = [0, 4, 7, 3][i % 4]
    # manteau roulé sous la tête
    roll = [(150, 700), (330, 690), (350, 760), (140, 776)]
    under(p, p.hand(roll, 1, True), "url(#hatch2)", 6, 0.6)
    # corps couché : manteau noir trop grand, jambes repliées vers la droite
    torso = [(300, 770), (330, 704 - br), (450, 688 - br), (600, 700 - br * 0.5), (660, 740), (650, 820), (320, 830)]
    p.raw(f'<path d="{p.hand(torso, 1.2, True)}" fill="{INK}"/>')
    for k in range(3):
        cut(p, [(380 + k * 90, 712 - br * 0.6), (392 + k * 90, 800)], 4)
    # jambes repliées : cuisse vers le genou levé, tibia qui redescend, botte
    p.raw(f'<path d="{sm([(620, 780), (720, 690), (790, 640)], False, n=4)}" fill="none" stroke="{INK}" stroke-width="96" stroke-linecap="round"/>')
    p.raw(f'<path d="{sm([(790, 640), (850, 720), (900, 800)], False, n=4)}" fill="none" stroke="{INK}" stroke-width="70" stroke-linecap="round"/>')
    cut(p, [(700, 700), (770, 650)], 4)
    boot = [(870, 770), (930, 770), (990, 812), (990, 840), (870, 846)]
    p.raw(f'<path d="{p.hand(boot, 0.6, True)}" fill="{INK}" stroke="{PAPER}" stroke-width="3"/>')
    cut(p, [(890, 830), (970, 826)], 3, OCHRE)
    # bras replié, la main pend du divan
    arm = [(470, 760), (520, 840), (500, 930)]
    p.raw(f'<path d="{sm(arm, False, n=4)}" fill="none" stroke="{INK}" stroke-width="44" stroke-linecap="round"/>')
    hand = [(482, 920), (520, 922), (528, 980), (512, 1004), (488, 990)]
    p.el(p.hand(hand, 0.6, True), None, True, 4)
    for k in range(3):
        p.line([(494 + k * 10, 984), (492 + k * 10, 1010)], 3, 0.3)
    # tête de profil, chapeau tombé par terre
    raskol_profile(p, 240, 640, 0.92, -78)
    hat_f = [(60, 1000), (70, 940), (160, 930), (176, 1000)]
    p.raw(f'<path d="{p.hand(hat_f, 1, True)}" fill="{INK}"/>')
    p.raw(f'<path d="{p.hand(ell(118, 1004, 90, 18, 14), 1, True)}" fill="{INK}"/>')
    cut(p, [(90, 960), (120, 950)], 4)
    return p.svg()


# ################################################################ PLAN 6 : sa main écrit, à la bougie
def desk_night_bg():
    p = Pen(4601)
    p.raw(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    gouge_rows(p, -20, W + 20, 20, 520, 46, 2, 5, seg=(80, 260), holes=(40, 160))
    # halo ocre de la bougie
    for r, op in ((520, 0.35), (380, 0.55), (240, 0.8)):
        p.raw(f'<path d="{p.hand(ell(820, 430, r, r * 0.86, 22), 3, True)}" fill="{OCHRE}" opacity="{op}" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(ell(820, 430, 520, 450, 22), 3, True)}" fill="url(#dots2)" opacity="0.5"/>')
    # la table (bois clair dans la lumière)
    top = [(-20, 640), (W + 20, 600), (W + 20, H + 20), (-20, H + 20)]
    p.raw(f'<path d="{p.hand(top, 2, True)}" fill="{PAPER}"/>')
    p.raw(f'<path d="{p.hand(top, 2, True)}" fill="{OCHRE}" opacity="0.3" filter="url(#spk)"/>')
    for k in range(5):
        p.line([(-10, 700 + k * 120), (W + 10, 664 + k * 126)], 2.6, 3, dash="140 40")
    # bougie
    p.el(p.hand([(800, 360), (840, 360), (842, 600), (798, 602)], 0.8, True), None, True, 5)
    p.raw(f'<path d="{sm([(798, 600), (770, 610), (780, 630), (860, 628), (868, 610), (842, 600)], n=4)}" fill="{PAPER}" stroke="{INK}" stroke-width="5"/>')
    p.line([(808, 380), (806, 430), (812, 470)], 3, 0.5)                # coulure de cire
    p.raw(grain())
    return p.svg()


def writing(i):
    """Le cahier ouvert, la main qui écrit à la plume ; la flamme danse (boucle)."""
    p = Pen(4611)
    # flamme
    fl = [(820, 356), (806 + [0, 4, -3, 2][i], 320), (820 + [0, 6, -5, 3][i], 270), (836 + [0, 3, -4, 1][i], 320)]
    p.el(sm(fl, n=4), WHITE, True, 4)
    p.raw(f'<path d="{sm([(816, 352), (812, 330), (822, 312), (828, 334)], n=3)}" fill="{OCHRE}"/>')
    # cahier ouvert
    book = [(140, 760), (540, 720), (560, 1000), (150, 1040)]
    book2 = [(540, 720), (900, 700), (930, 980), (560, 1000)]
    for b in (book, book2):
        p.raw(f'<path d="{p.hand(b, 0.8, True)}" fill="{OCHRE}" transform="translate(10,10)" filter="url(#spk)"/>')
        p.el(p.hand(b, 0.8, True), None, True, 5)
    p.line([(540, 720), (550, 860), (560, 1000)], 4, 0.6)
    # lignes d'écriture serrées (illisibles), et dans la marge un petit bicorne griffonné
    for k in range(7):
        y = 780 + k * 30
        p.line([(180 + j * 50, y - j * 3 + math.sin(j + k) * 3) for j in range(7)], 2.4, 1)
    for k in range(5 + i % 2):
        y = 770 + k * 30
        p.line([(580 + j * 40, y - j * 2 + math.sin(j * 1.7 + k) * 3) for j in range(6 if k < 4 + i % 2 else 2 + i)], 2.4, 1)
    bic = [(200, 960), (240, 930), (280, 958), (240, 968)]
    p.el(sm(bic, n=4), INK, True, 3)
    # main qui écrit, plume entre les doigts ; manche noire
    hx = 690 + [0, 6, 12, 4][i]
    hy = 900 + [0, -3, 2, 1][i]
    sleeve = [(hx + 60, hy + 40), (W + 40, hy + 160), (W + 40, hy + 360), (hx + 120, hy + 160)]
    p.raw(f'<path d="{p.hand(sleeve, 1, True)}" fill="{INK}"/>')
    cut(p, [(hx + 140, hy + 120), (W, hy + 220)], 4)
    hand = [(hx + 80, hy + 60), (hx + 20, hy + 70), (hx - 40, hy + 30), (hx - 50, hy - 10), (hx - 20, hy - 30), (hx + 40, hy - 24), (hx + 110, hy + 10)]
    p.raw(f'<path d="{p.hand(hand, 0.6, True)}" fill="{PAPER}" stroke="{INK}" stroke-width="5"/>')
    p.raw(f'<path d="{sm([(hx + 60, hy + 20), (hx + 20, hy + 30), (hx + 30, hy + 56), (hx + 80, hy + 50)], n=3)}" fill="url(#dots2)"/>')
    p.line([(hx - 46, hy - 4), (hx - 70, hy + 10)], 4, 0.3)
    # plume : tuyau qui file vers le haut, barbes
    p.line([(hx - 64, hy + 14), (hx + 30, hy - 160)], 4, 0.4)
    feather = [(hx - 20, hy - 70), (hx + 10, hy - 160), (hx + 50, hy - 190), (hx + 30, hy - 110)]
    p.el(sm(feather, n=4), PAPER, True, 3.5)
    for k in range(5):
        p.line([(hx + k * 10, hy - 90 - k * 18), (hx + 26 + k * 6, hy - 100 - k * 18)], 2, 0.3)
    return p.svg()


# ################################################################ PLAN 7 : son ombre sur le mur prend la forme d'un bicorne
def shadow_wall_bg():
    p = Pen(4701)
    garret_wall(p)
    p.raw(f'<path d="{p.hand(ell(200, 1000, 520, 420, 22), 3, True)}" fill="{OCHRE}" opacity="0.5" filter="url(#spk)"/>')   # lueur de la bougie, en bas à gauche
    p.raw(f'<path d="{p.hand(ell(200, 1000, 520, 420, 22), 3, True)}" fill="url(#dots2)" opacity="0.5"/>')
    peel(p, 860, 140, 120, 140, -1)
    # coin de table et bougeoir, en bas à gauche, petits (la zone des sous-titres reste calme)
    p.line([(-10, 1010), (330, 1000)], 9, 1.5)
    p.el(p.hand([(160, 930), (184, 930), (186, 1000), (158, 1002)], 0.6, True), None, True, 4)
    p.el(sm([(172, 928), (164, 900), (172, 876), (180, 900)], n=4), WHITE, True, 3)
    p.raw(f'<path d="{sm([(130, 1000), (214, 1000), (206, 1012), (138, 1012)], n=3)}" fill="{INK}"/>')
    p.raw(grain())
    return p.svg()


def napoleon_shadow(t):
    """L'ombre de sa tête et de ses épaules, projetée en grand ; le chapeau rond devient un bicorne (t de 0 à 1)."""
    p = Pen(4711)
    e = ease(t)
    # buste en ombre
    bust = [(250, H + 20), (300, 1060), (420, 980), (500, 940), (520, 860), (700, 860), (720, 940), (800, 980), (940, 1060), (990, H + 20)]
    head = ell(610, 720, 120, 150, 18)
    p.raw('<g opacity="0.9">')
    p.raw(f'<path d="{p.hand(bust, 1.5, True)}" fill="{INK}"/>')
    p.raw(f'<path d="{sm(head, n=4)}" fill="{INK}"/>')
    p.raw(f'<path d="{poly([(540, 820), (680, 820), (700, 900), (520, 900)])}" fill="{INK}"/>')
    for sx in (-1, 1):
        p.raw(f'<path d="{sm(ell(610 + sx * 122, 730, 22, 36, 10), n=3)}" fill="{INK}"/>')
    # chapeau : interpolation chapeau rond -> bicorne posé en travers
    round_hat = [(470, 600), (480, 470), (520, 400), (610, 380), (700, 400), (740, 470), (750, 600), (790, 610), (430, 610)]
    bicorne = [(340, 610), (420, 520), (520, 430), (610, 400), (700, 430), (800, 520), (880, 610), (760, 600), (460, 600)]
    hat_ = [(a[0] + (b[0] - a[0]) * e, a[1] + (b[1] - a[1]) * e) for a, b in zip(round_hat, bicorne)]
    p.raw(f'<path d="{p.hand(hat_, 1, True)}" fill="{INK}"/>')
    p.raw('</g>')
    if e > 0.6:   # cocarde, taillée en clair
        p.raw(f'<path d="{sm(ell(610, 470, 26 * e, 26 * e, 10), n=3)}" fill="{OCHRE}" opacity="{(e - 0.6) * 2.5:.2f}"/>')
    return p.svg()


# ################################################################ PLAN 8 : la vieille usurière de profil, chez elle
def pawn_room_bg():
    p = Pen(4801)
    # papier jaune : aplat ocre, petit semis de fleurettes (propre à la chambre de la vieille)
    p.raw(f'<rect width="{W}" height="{H}" fill="{OCHRE}"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#dots2)" opacity="0.5"/>')
    for yy in range(40, 1000, 110):
        for xx in range(30 + (yy // 110 % 2) * 55, W, 110):
            for a in range(4):
                c, s_ = math.cos(a * math.pi / 2), math.sin(a * math.pi / 2)
                p.raw(f'<circle cx="{xx + c * 9:.0f}" cy="{yy + s_ * 9:.0f}" r="5" fill="{PAPER}" opacity="0.75"/>')
            p.raw(f'<circle cx="{xx}" cy="{yy}" r="3.5" fill="{INK}"/>')
    # la fenêtre au soleil couchant, rideaux de mousseline, géraniums
    win = [(560, 120), (980, 110), (990, 700), (566, 708)]
    p.raw(f'<path d="{p.hand(win, 1, True)}" fill="{PAPER}"/>')
    p.raw(f'<path d="{p.hand(ell(780, 520, 160, 160, 18), 2, True)}" fill="{OCHRE}" filter="url(#spk)"/>')   # soleil bas
    p.raw(f'<path d="{p.hand(ell(780, 520, 160, 160, 18), 2, True)}" fill="url(#dots2)"/>')
    p.raw(f'<path d="{p.hand([(566, 560), (990, 540), (990, 700), (566, 708)], 1, True)}" fill="{INK}"/>')     # toits d'en face
    p.line([(776, 116), (778, 704)], 12, 0.8)
    p.line([(564, 410), (988, 400)], 12, 0.8)
    p.el(p.hand(win, 1, True), None, True, 16, base=False)
    for side in ((560, 640), (990, 910)):   # rideaux
        x0, x1 = side
        cur = [(x0, 100), (x1, 96), (x1 + (40 if x1 > x0 else -40) * 0, 720), (x0, 730)]
        p.raw(f'<path d="{p.hand(cur, 1, True)}" fill="{PAPER}" opacity="0.8"/>')
        for k in range(4):
            xx = x0 + (x1 - x0) * (k + 0.5) / 4
            p.line([(xx, 104), (xx + 6, 400), (xx - 4, 720)], 2.4, 1.2)
    sill = [(540, 708), (1010, 700), (1010, 730), (540, 740)]
    p.el(p.hand(sill, 1, True), PAPER, True, 5)
    for k, x in enumerate((620, 730, 860)):   # pots de géraniums
        pot = [(x - 34, 640), (x + 34, 640), (x + 26, 704), (x - 26, 706)]
        p.el(p.hand(pot, 0.6, True), "url(#hatch2)", True, 4)
        for j in range(5):
            a = math.radians(-160 + j * 35)
            lx, ly = x + math.cos(a) * 46, 610 + math.sin(a) * 36
            p.el(p.hand(ell(lx, ly, 22, 16, 10), 0.6, True), PAPER, True, 3)
        p.raw(f'<path d="{p.hand(ell(x, 580, 22, 18, 10), 1, True)}" fill="{RED}" filter="url(#spk)"/>')        # la fleur, seule touche de rouge
        p.line([(x - 8, 588), (x + 6, 572)], 2, 0.4)
    # icône dans le coin, en haut à gauche, petite lampe
    ic = [(80, 120), (210, 116), (212, 290), (82, 294)]
    p.el(p.hand(ic, 0.8, True), PAPER, True, 6)
    p.raw(f'<path d="{sm([(146, 150), (180, 190), (176, 260), (116, 260), (112, 190)], n=4)}" fill="url(#hatch2)"/>')
    p.raw(f'<circle cx="146" cy="176" r="18" fill="none" stroke="{INK}" stroke-width="3"/>')
    p.line([(146, 294), (146, 330)], 2.5, 0.3)
    p.el(p.hand(ell(146, 342, 14, 12, 10), 0.4, True), WHITE, True, 3)
    # la commode et le bas du mur, allégés (zone des sous-titres)
    p.raw(f'<path d="{p.hand([(-20, 1040), (W + 20, 1030), (W + 20, H + 20), (-20, H + 20)], 2, True)}" fill="{PAPER}"/>')
    for k in range(3):
        p.line([(-10, 1080 + k * 80), (W + 10, 1070 + k * 82)], 2.4, 2.5, dash="90 30")
    p.raw(grain())
    return p.svg()


def old_woman(i):
    """La vieille de profil tourné vers la droite : petite, sèche, nez pointu, cou maigre dans un chiffon de flanelle,
    cheveux luisants tirés en petit chignon ; ses clés cliquettent à sa ceinture (boucle)."""
    p = Pen(4811)
    x, y = 360, 520
    # buste : châle sombre, épaules étroites, le dos voûté
    torso = [(x - 230, H + 20), (x - 220, 860), (x - 170, 740), (x - 100, 680), (x - 20, 690), (x + 60, 720), (x + 150, 800), (x + 210, 920), (x + 230, H + 20)]
    p.raw(f'<path d="{p.hand(torso, 1.2, True)}" fill="{INK}"/>')
    for k in range(6):
        cut(p, [(x - 170 + k * 64, 800 + (k % 2) * 20), (x - 160 + k * 64, 1000)], 3.5)
    # cou maigre, tendu vers l'avant (la tête pointe)
    neck = [(x - 56, 540), (x + 30, 576), (x + 12, 700), (x - 84, 700)]
    p.el(p.hand(neck, 0.6, True), None, True, 4)
    for k in range(3):
        p.line([(x - 40 + k * 22, 600), (x - 50 + k * 22, 680)], 2.4, 0.6)
    p.line([(x - 4, 590), (x - 30, 620), (x - 20, 660)], 2.6, 0.6)            # tendon
    rag = [(x - 100, 670), (x + 40, 660), (x + 60, 730), (x - 110, 744)]
    under(p, p.hand(rag, 1.2, True), OCHRE, 5, 0.9)
    p.raw(f'<path d="{p.hand(rag, 1.2, True)}" fill="url(#hatch2)" opacity="0.7"/>')
    p.raw(f'<path d="{taper_d([(x + 50, 710), (x + 96, 760), (x + 86, 812)], 28, "start")}" fill="{OCHRE}" stroke="{INK}" stroke-width="4"/>')
    # tête de profil (vers la droite)
    head = [(x - 80, 470), (x - 74, 420), (x - 40, 384), (x + 10, 368), (x + 56, 376), (x + 84, 404), (x + 96, 440),
            (x + 100, 452), (x + 98, 462), (x + 140, 502), (x + 108, 508), (x + 106, 520), (x + 92, 534), (x + 114, 562),
            (x + 92, 586), (x + 40, 592), (x + 10, 580), (x - 40, 560), (x - 72, 522)]
    p.raw(f'<path d="{p.hand(head, 0.4, True)}" fill="{PAPER}"/>')
    p.raw(f'<path d="{sm([(x + 30, 500), (x + 80, 520), (x + 80, 570), (x + 30, 566)], n=4)}" fill="url(#dots2)"/>')
    p.el(p.hand(head, 0.4, True), None, True, 5, base=False)
    # cheveux luisants tirés, petit chignon
    hair = [(x - 82, 468), (x - 76, 418), (x - 40, 380), (x + 10, 364), (x + 58, 372), (x + 72, 392), (x + 20, 392), (x - 20, 410), (x - 46, 452), (x - 60, 480)]
    p.raw(f'<path d="{p.hand(hair, 0.5, True)}" fill="{INK}"/>')
    p.raw(f'<path d="{p.hand(ell(x - 92, 418, 30, 26, 12), 0.5, True)}" fill="{INK}"/>')
    for k in range(3):
        cut(p, [(x - 56 + k * 30, 420 - k * 14), (x - 4 + k * 26, 388 - k * 4)], 3, OCHRE)     # luisant de l'huile
    # oreille
    p.el(sm(ell(x - 14, 470, 14, 22, 10), n=3), None, True, 3.5)
    p.line([(x - 18, 460), (x - 10, 476)], 2, 0.2)
    # œil petit et perçant, paupière lourde, pattes-d'oie
    p.raw(f'<path d="{sm([(x + 56, 452), (x + 70, 446), (x + 82, 452), (x + 68, 457)], n=3)}" fill="{WHITE}" stroke="{INK}" stroke-width="3.5"/>')
    p.raw(f'<circle cx="{x + 74}" cy="451" r="4" fill="{INK}"/>')
    p.line([(x + 50, 440), (x + 70, 432), (x + 90, 440)], 4.5, 0.3)
    for k in range(3):
        p.line([(x + 48, 450 + k * 6), (x + 34, 446 + k * 10)], 2, 0.2)
    # nez pointu, sillon jusqu'à la bouche rentrée, menton en galoche
    p.line([(x + 100, 506), (x + 84, 540)], 2.6, 0.3)
    p.line([(x + 106, 522), (x + 90, 528)], 3.5, 0.2)
    for k in range(3):
        p.line([(x + 100 - k * 6, 548 + k * 8), (x + 108 - k * 4, 552 + k * 8)], 2, 0.2)
    p.line([(x + 30, 500), (x + 46, 540), (x + 50, 570)], 2, 0.4)
    # le trousseau de clés à sa ceinture, qui balance
    a = [-6, 0, 6, 2][i % 4]
    kx, ky = x + 170, 940
    p.raw(f'<g transform="rotate({a} {kx} {ky})">')
    p.el(p.hand(ell(kx, ky + 20, 26, 26, 12), 0.4, True), None, True, 6)
    for j, (dx, L) in enumerate(((-24, 110), (-6, 130), (14, 100), (30, 120))):
        p.line([(kx + dx * 0.4, ky + 40), (kx + dx, ky + 40 + L)], 6, 0.3, ink=INK)
        p.raw(f'<path d="{poly([(kx + dx - 6, ky + 30 + L), (kx + dx + 14, ky + 30 + L), (kx + dx + 14, ky + 46 + L), (kx + dx - 6, ky + 46 + L)])}" fill="{OCHRE}" stroke="{INK}" stroke-width="3"/>')
    p.raw('</g>')
    return p.svg()


# ################################################################ PLAN 9 : place aux Foins, la foule ; lui immobile au milieu
def haymarket_bg():
    p = Pen(4901)
    p.raw(paper_rect())
    p.raw(f'<path d="{poly([(-20, -20), (W + 20, -20), (W + 20, 600), (-20, 620)])}" fill="{OCHRE}" opacity="0.4" filter="url(#spk)"/>')
    # immeubles autour de la place, en noir, fenêtres taillées
    blds = [(-20, 620), (-20, 230), (180, 210), (190, 300), (360, 290), (370, 180), (560, 170), (570, 260), (740, 250),
            (750, 150), (930, 160), (940, 280), (W + 20, 270), (W + 20, 620)]
    p.raw(f'<path d="{p.hand(blds, 1.5, True)}" fill="{INK}"/>')
    for row in range(5):
        for col in range(14):
            x, y = 20 + col * 76, 300 + row * 60
            if p.R.random() < 0.7 and not (y < 330 and col % 3 == 0):
                p.raw(f'<path d="{poly([(x, y), (x + 24, y), (x + 24, y + 34), (x, y + 34)])}" fill="{OCHRE if p.R.random() < 0.3 else PAPER}" opacity="0.9"/>')
    # étals de la place : auvents de toile, sacs, une charrette
    for k, x in enumerate((60, 760)):
        aw = [(x, 600), (x + 260, 590), (x + 280, 650), (x - 20, 662)]
        under(p, p.hand(aw, 1, True), "url(#hatch2)", 5, 0.6)
        for j in range(5):
            p.line([(x + j * 60, 600), (x + j * 62 - 10, 660)], 2.4, 0.8)
        p.line([(x, 660), (x + 4, 820)], 6, 0.6)
        p.line([(x + 260, 650), (x + 264, 820)], 6, 0.6)
    wheel = ell(860, 860, 60, 60, 14)
    p.el(p.hand(wheel, 1, True), None, True, 7, base=False)
    for j in range(6):
        a = math.radians(j * 30)
        p.line([(860 - math.cos(a) * 58, 860 - math.sin(a) * 58), (860 + math.cos(a) * 58, 860 + math.sin(a) * 58)], 3, 0.4)
    # les pavés (zone des sous-titres : légers)
    for k in range(6):
        y = 1000 + k * 60
        for j in range(12):
            x = (j * 100 + (k % 2) * 50) - 30
            p.el(p.hand([(x, y), (x + 84, y - 2), (x + 86, y + 44), (x + 2, y + 46)], 1.2, True), None, True, 2, base=False)
    p.raw(grain())
    return p.svg()


def crowd(i):
    """La foule en silhouettes noires, qui frémit autour de lui (boucle)."""
    p = Pen(4911 + i % 2)
    sh = [0, 3, -2, 1][i % 4]
    figs = [(90, 1000, 420, 0, -2), (210, 960, 380, 1, 1), (330, 1010, 440, 2, -1), (770, 1000, 430, 3, 2),
            (890, 960, 390, 1, -2), (1010, 1010, 450, 0, 1), (150, 880, 260, 2, 0), (930, 880, 250, 0, 0)]
    for k, (x, by, h, kind, lean) in enumerate(figs):
        crowd_figure(p, x + (sh if k % 2 else -sh), by, h, kind, lean + (sh * 0.4 if k % 3 == 0 else 0))
    return p.svg()


def raskol_crowd(i):
    """Raskolnikov debout au milieu, immobile, le visage coupé en deux (sa tête du plan 1, plus petite)."""
    p = Pen(4921)
    p.raw('<g transform="translate(540 330) scale(0.82) translate(-540 -112)">')
    raskol_head(p, cut_x=560, gaze="side")
    p.raw('</g>')
    return p.svg()


# ################################################################ PLAN 10 (muet) : l'horloge, TIC… TAC…
def clock_flat():
    p = Pen(5001)
    p.raw(f'<rect width="{W}" height="{H}" fill="{OCHRE}"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#dots2)" filter="url(#spk)"/>')
    for k in range(9):   # mouchetis
        x, y = p.R.uniform(0, W), p.R.uniform(0, H)
        for j in range(30):
            p.raw(f'<circle cx="{x + p.R.gauss(0, 40):.0f}" cy="{y + p.R.gauss(0, 40):.0f}" r="{p.R.uniform(1, 3.5):.1f}" fill="{INK}" opacity="0.6"/>')
    # le corps de l'horloge murale
    case = [(390, 160), (690, 160), (700, 1020), (380, 1020)]
    p.el(p.hand(case, 1.2, True), INK, True, 6)
    p.el(p.hand(ell(540, 330, 130, 130, 20), 1, True), PAPER, True, 6)
    for k in range(12):
        a = math.radians(k * 30)
        p.line([(540 + math.cos(a) * 104, 330 + math.sin(a) * 104), (540 + math.cos(a) * 120, 330 + math.sin(a) * 120)], 5 if k % 3 == 0 else 3, 0.3)
    p.line([(540, 330), (540, 236)], 7, 0.3)          # minuit moins quelque chose
    p.line([(540, 330), (488, 300)], 9, 0.3)
    win = [(430, 500), (650, 500), (654, 960), (426, 960)]
    p.el(p.hand(win, 1, True), PAPER, True, 5)
    p.raw(f'<path d="{p.hand(win, 1, True)}" fill="url(#hatch2)" opacity="0.5"/>')
    p.raw(grain())
    return p.svg()


def tictac(i):
    """Le balancier qui va et vient (boucle) ; « TIC… » puis « TAC… » dessinés."""
    p = Pen(5011)
    a = [-14, -6, 14, 6][i % 4]
    p.raw(f'<g transform="rotate({a} 540 500)">')
    p.line([(540, 500), (540, 860)], 8, 0.3)
    p.el(p.hand(ell(540, 880, 50, 50, 14), 0.6, True), OCHRE, True, 6)
    p.raw(f'<path d="{sm(ell(530, 868, 16, 16, 8), n=3)}" fill="{WHITE}" opacity="0.8"/>')
    p.raw('</g>')
    word, x, y, rr = (("TIC…", 250, 600, -10) if i % 4 < 2 else ("TAC…", 830, 600, 10))
    t = f'text-anchor="middle" font-family="Liberation Sans Narrow, Liberation Sans, sans-serif" font-weight="700" font-size="150" transform="rotate({rr} {x} {y})"'
    p.raw(f'<text x="{x + DX * 1.6}" y="{y + DY * 1.6}" {t} fill="{RED}" filter="url(#spk)">{word}</text>')
    p.raw(f'<text x="{x}" y="{y}" {t} fill="{PAPER}" stroke="{INK}" stroke-width="8" stroke-linejoin="round" paint-order="stroke">{word}</text>')
    return p.svg()


# ################################################################ PLAN 11 : la hache sous le manteau
def coat_inside_bg():
    p = Pen(5101)
    p.raw(paper_rect())
    # le manteau ouvert : pan gauche (doublure à rayures ocre usée), pan droit noir
    lining = [(160, -20), (700, -20), (720, 1100), (180, 1140)]
    p.raw(f'<path d="{p.hand(lining, 2, True)}" fill="{PAPER}"/>')
    for k in range(10):
        x = 180 + k * 56
        p.raw(f'<path d="{p.hand([(x, -20), (x + 26, -20), (x + 30, 1120), (x + 4, 1124)], 1, True)}" fill="{OCHRE}" opacity="0.6" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(lining, 2, True)}" fill="url(#dots2)" opacity="0.35"/>')
    p.el(p.hand(lining, 2, True), None, True, 7, base=False)
    # coutures, une reprise grossière
    for k in range(18):
        p.line([(190 + k * 4, 40 + k * 60), (200 + k * 4, 70 + k * 60)], 2.5, 0.3)
    darn = [(240, 760), (330, 756), (334, 830), (244, 836)]
    p.el(p.hand(darn, 1, True), "url(#hatch2)", True, 3)
    left = [(-20, -20), (180, -20), (210, 1160), (-20, 1200)]
    right = [(700, -20), (W + 20, -20), (W + 20, 1200), (720, 1110)]
    for s_ in (left, right):
        p.raw(f'<path d="{p.hand(s_, 2, True)}" fill="{INK}"/>')
    for k in range(6):
        cut(p, [(760 + k * 50, 60), (780 + k * 50, 1080)], 4)
        cut(p, [(30 + k * 26, 60), (40 + k * 28, 1100)], 3)
    # le bas : pantalon râpé, allégé
    p.raw(f'<path d="{p.hand([(-20, 1160), (W + 20, 1130), (W + 20, H + 20), (-20, H + 20)], 2, True)}" fill="{PAPER}"/>')
    p.raw(f'<path d="{p.hand([(-20, 1160), (W + 20, 1130), (W + 20, H + 20), (-20, H + 20)], 2, True)}" fill="url(#hatch2)" opacity="0.25"/>')
    p.raw(grain())
    return p.svg()


def axe_loop(i):
    """La hache pendue par le manche dans le nœud coulant cousu sous l'aisselle ; sa main retient le bout du manche (boucle)."""
    p = Pen(5111)
    p.raw('<g transform="translate(460 590) scale(1.18) translate(-460 -520)">')
    sw = [0, 1.5, -1, 0.5][i % 4]
    p.raw(f'<g transform="rotate({sw} 440 160)">')
    # le manche, de haut en bas
    handle = [(430, 150), (450, 160), (468, 860), (444, 864)]
    under(p, p.hand(handle, 0.6, True), OCHRE, 5, 0.7)
    for k in range(6):
        p.line([(438 + k * 4, 220 + k * 110), (446 + k * 4, 280 + k * 110)], 2, 0.3)
    # le fer en haut (lame tournée vers la doublure)
    head = [(390, 110), (500, 100), (540, 60), (560, 150), (540, 240), (500, 196), (400, 190)]
    p.el(p.hand(head, 0.6, True), INK, True, 5)
    cut(p, [(548, 80), (556, 150), (544, 220)], 5)
    cut(p, [(420, 130), (480, 128)], 4, OCHRE)
    # le nœud coulant cousu : une boucle de tissu
    band = [(230, 250), (430, 336), (424, 390), (222, 300)]           # languette de tissu cousue à la couture de l'emmanchure
    under(p, p.hand(band, 0.8, True), "url(#hatch2)", 5, 0.6)
    p.raw(f'<path d="{sm([(410, 340), (456, 300), (504, 336), (500, 400), (456, 430), (412, 404)], n=4)}" fill="none" stroke="{INK}" stroke-width="6"/>')  # la boucle autour du manche
    p.line([(240, 256), (232, 300)], 3, 0.2, dash="8 7")
    p.raw('</g>')
    # sa main maigre qui tient le bout du manche, par la poche percée
    hx, hy = 460, 870
    # poing fermé sur le bout du manche : quatre doigts repliés, pouce par-dessus
    for k in range(4):
        fy = hy - 36 + k * 26
        fg = [(hx - 10, fy - 12), (hx - 52, fy - 10), (hx - 60, fy + 6), (hx - 50, fy + 16), (hx - 10, fy + 14)]
        p.raw(f'<path d="{p.hand(fg, 0.4, True)}" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>')
    back = [(hx - 14, hy - 52), (hx + 70, hy - 60), (hx + 84, hy + 50), (hx - 10, hy + 70)]
    p.raw(f'<path d="{p.hand(back, 0.5, True)}" fill="{PAPER}" stroke="{INK}" stroke-width="5"/>')
    p.raw(f'<path d="{taper_d([(hx + 20, hy - 54), (hx - 30, hy - 70), (hx - 60, hy - 58)], 26, "end")}" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>')
    p.raw(f'<path d="{sm([(hx + 10, hy - 30), (hx + 64, hy - 34), (hx + 70, hy + 30), (hx + 14, hy + 44)], n=3)}" fill="url(#dots2)"/>')
    for k in range(3):
        p.line([(hx + 66, hy - 30 + k * 26), (hx + 10, hy - 22 + k * 24)], 2, 0.4)
    sleeve = [(hx + 60, hy - 60), (W + 40, hy - 160), (W + 40, hy + 120), (hx + 70, hy + 60)]
    p.raw(f'<path d="{p.hand(sleeve, 1, True)}" fill="{INK}"/>')
    cut(p, [(hx + 140, hy - 60), (W, hy - 120)], 4)
    p.raw('</g>')
    return p.svg()


# ################################################################ PLAN 12 : l'escalier noir en spirale vu d'en haut, il monte
def stairwell_bg():
    p = Pen(5201)
    p.raw(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    cx, cy = 560, 760
    # spirale de la rampe : ellipses qui se resserrent vers le fond du puits, taillées en clair
    for k in range(9):
        rx, ry = 470 - k * 50, 400 - k * 43
        oy = cy + k * 14
        ring = ell(cx + k * 6, oy, rx, ry, 30)
        p.raw(f'<path d="{p.hand(ring, 1.5, True)}" fill="none" stroke="{OCHRE if k % 3 == 0 else PAPER}" stroke-width="{max(2, 9 - k)}" opacity="{1 - k * 0.08:.2f}"/>')
        if k < 7:   # marches : rayons courts
            for j in range(16):
                a = math.radians(j * 22.5 + k * 9)
                r0x, r0y = rx * 0.82, ry * 0.82
                p.line([(cx + k * 6 + math.cos(a) * rx, oy + math.sin(a) * ry), (cx + k * 6 + math.cos(a) * r0x, oy + math.sin(a) * r0y)], max(1.5, 4 - k * 0.4), 0.6, ink=PAPER)
    # le fond du puits : une tache ocre de lumière sale
    p.raw(f'<path d="{p.hand(ell(cx + 54, cy + 126, 50, 40, 14), 2, True)}" fill="{OCHRE}" filter="url(#spk)"/>')
    # en haut : le palier où l'on se tient (zone des sous-titres, ce plan les a en haut : allégé)
    land = [(-20, -20), (W + 20, -20), (W + 20, 250), (760, 300), (300, 300), (-20, 260)]
    p.raw(f'<path d="{p.hand(land, 2, True)}" fill="{PAPER}"/>')
    p.raw(f'<path d="{p.hand(land, 2, True)}" fill="url(#hatch2)" opacity="0.3"/>')
    p.line([(-10, 262), (300, 300), (760, 300), (W + 10, 252)], 10, 1.5)
    for k in range(14):   # barreaux de la rampe du palier
        x = 40 + k * 74
        p.line([(x, 262 + (24 if 300 < x < 760 else 0)), (x + 4, 330)], 5, 0.5)
    p.raw(grain())
    return p.svg()


def climber(t):
    """Sa silhouette vue d'en haut (chapeau rond, épaules), qui monte la spirale vers nous : t de 0 à 1."""
    p = Pen(5211)
    e = ease(t)
    a = math.radians(200 - 140 * e)
    rx, ry = 160 + 150 * e, 140 + 130 * e
    x, y = 590 + math.cos(a) * rx, 840 - 60 * e + math.sin(a) * ry
    s = 0.35 + 0.65 * e
    p.raw(f'<g transform="translate({x:.0f} {y:.0f}) scale({s:.3f})">')
    shoulders = [(-110, 20), (-60, -30), (60, -30), (110, 20), (90, 70), (-90, 70)]
    p.raw(f'<path d="{p.hand(shoulders, 1, True)}" fill="{PAPER}" stroke="{INK}" stroke-width="6"/>')
    p.raw(f'<path d="{p.hand(shoulders, 1, True)}" fill="url(#hatch2)" opacity="0.6"/>')
    p.el(p.hand(ell(0, 0, 76, 64, 16), 0.8, True), INK, True, 5)          # bord du chapeau
    p.el(p.hand(ell(0, -4, 46, 40, 14), 0.6, True), INK, True, 3)         # calotte
    cut(p, [(-30, -20), (10, -34)], 4, OCHRE)
    p.raw('</g>')
    return p.svg()


# ################################################################ PLAN 13 : la sonnette en fer-blanc qui tremble
def bell_bg():
    p = Pen(5301)
    p.raw(paper_rect())
    # la porte de la vieille, panneaux ocre écaillés, chambranle noir
    p.raw(f'<path d="{p.hand([(-20, -20), (W + 20, -20), (W + 20, H + 20), (-20, H + 20)], 2, True)}" fill="{OCHRE}" opacity="0.55" filter="url(#spk)"/>')
    for (x0, y0, x1, y1) in ((120, 520, 500, 1000), (580, 520, 960, 1000)):
        pan = [(x0, y0), (x1, y0 - 6), (x1 + 4, y1), (x0 - 2, y1 + 6)]
        p.el(p.hand(pan, 1, True), None, True, 6, base=False)
        p.raw(f'<path d="{p.hand(pan, 1, True)}" fill="url(#dots2)" opacity="0.5"/>')
    for k in range(9):   # écailles de peinture
        x, y = p.R.uniform(140, 940), p.R.uniform(560, 960)
        fl = [(x, y), (x + 30, y - 8), (x + 38, y + 14), (x + 6, y + 20)]
        p.raw(f'<path d="{p.hand(fl, 1, True)}" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
    p.raw(f'<path d="{p.hand([(-20, -20), (W + 20, -20), (W + 20, 120), (-20, 130)], 2, True)}" fill="{INK}"/>')   # linteau
    gouge_rows(p, -20, W + 20, 10, 110, 30, 2, 4)
    # le cordon de la sonnette qui pend, à droite, la poignée
    p.line([(980, 120), (984, 640), (980, 760)], 5, 1)
    p.el(p.hand(ell(980, 790, 26, 34, 12), 0.6, True), OCHRE, True, 5)
    # bas de porte, allégé
    p.raw(f'<path d="{p.hand([(-20, 1080), (W + 20, 1070), (W + 20, H + 20), (-20, H + 20)], 2, True)}" fill="{PAPER}"/>')
    p.line([(-10, 1080), (W + 10, 1070)], 8, 1.5)
    p.raw(grain())
    return p.svg()


def bell(i):
    """La petite cloche de fer-blanc sur son ressort, qui tremble ; « drrr… » écrit à la main (boucle)."""
    p = Pen(5311)
    a = [-5, 4, -3, 5][i % 4]
    # ressort en col de cygne fixé au linteau
    p.line([(540, 110), (540, 170), (580, 220), (560, 270), (540, 300)], 7, 0.6)
    p.raw(f'<g transform="rotate({a} 540 300)">')
    body = [(470, 470), (488, 380), (510, 330), (540, 314), (570, 330), (592, 380), (610, 470), (630, 490), (450, 490)]
    p.raw(f'<path d="{p.hand(body, 0.6, True)}" fill="{PAPER}"/>')
    p.raw(f'<path d="{p.hand(body, 0.6, True)}" fill="url(#hatch2)" opacity="0.5"/>')
    p.raw(f'<path d="{sm([(500, 470), (512, 380), (530, 340), (520, 420)], n=3)}" fill="{WHITE}" opacity="0.9"/>')   # reflet du fer-blanc
    p.el(p.hand(body, 0.6, True), None, True, 6, base=False)
    p.line([(470, 470), (540, 480), (610, 470)], 3, 0.4)
    p.el(p.hand(ell(540 + a * 3, 504, 18, 18, 10), 0.4, True), INK, True, 3)    # battant
    p.raw('</g>')
    for k, (dx, dy) in enumerate(((-110, 380), (130, 360), (-130, 450), (150, 440))):   # vibrations
        if (k + i) % 2 == 0:
            p.line([(540 + dx, dy), (540 + dx * 1.25, dy - 10)], 4, 0.3)
    word = "drrr" + "…" if i % 2 == 0 else "drrr"
    t = f'font-family="Cardo, serif" font-style="italic" font-size="86" transform="rotate(-8 700 640)"'
    p.raw(f'<text x="{660 + DX}" y="{640 + DY}" {t} fill="{OCHRE}" filter="url(#spk)">{word}</text>')
    p.raw(f'<text x="660" y="640" {t} fill="{INK}">{word}</text>')
    return p.svg()


# ################################################################ PLAN 14 : la porte s'entrouvre sur sa chaîne, un œil
def door_chain_bg():
    p = Pen(5401)
    p.raw(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    gouge_rows(p, -20, W + 20, 20, 1040, 54, 2, 6, seg=(60, 240), holes=(40, 140))
    # chambranle et mur du palier, en clair à droite
    wall = [(700, -20), (W + 20, -20), (W + 20, H + 20), (700, H + 20)]
    p.raw(f'<path d="{p.hand(wall, 2, True)}" fill="{PAPER}"/>')
    p.raw(f'<path d="{p.hand(wall, 2, True)}" fill="url(#hatch2)" opacity="0.4"/>')
    p.line([(700, -10), (704, H + 10)], 14, 1)
    # sol du palier (zone des sous-titres), lattes
    p.raw(f'<path d="{p.hand([(-20, 1080), (W + 20, 1070), (W + 20, H + 20), (-20, H + 20)], 2, True)}" fill="{PAPER}"/>')
    for k in range(3):
        p.line([(-10, 1120 + k * 70), (W + 10, 1110 + k * 72)], 2.4, 2.5, dash="90 30")
    p.raw(grain())
    return p.svg()


def door_opening(t):
    """La porte qui s'entrouvre (t de 0 à 1) : la fente s'élargit, la chaîne se tend, l'œil apparaît, le rai d'ocre au sol."""
    p = Pen(5411)
    e = ease(t)
    g = 6 + 130 * e                    # largeur de la fente
    xg = 690 - g
    # la porte, panneaux, de -20 à la fente
    door = [(-20, -20), (xg, -20), (xg, 1076), (-20, 1080)]
    p.raw(f'<path d="{p.hand(door, 1, True)}" fill="{PAPER}"/>')
    p.raw(f'<path d="{p.hand(door, 1, True)}" fill="{OCHRE}" opacity="0.45" filter="url(#spk)"/>')
    for (x0, y0, x1, y1) in ((80, 120, xg - 80, 500), (80, 600, xg - 80, 980)):
        p.el(p.hand([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 1, True), None, True, 5, base=False)
    p.el(p.hand(door, 1, True), None, True, 7, base=False)
    p.el(p.hand(ell(xg - 50, 560, 18, 18, 10), 0.4, True), OCHRE, True, 4)      # bouton
    # la fente : ocre (la lumière de chez elle), l'œil dedans
    gap = [(xg, -20), (690, -20), (690, 1076), (xg, 1076)]
    p.raw(f'<path d="{poly(gap)}" fill="{OCHRE}" filter="url(#spk)"/>')
    p.raw(f'<path d="{poly(gap)}" fill="url(#dots2)"/>')
    if e > 0.35:
        k = min(1, (e - 0.35) / 0.4)
        ex, ey = xg + g / 2, 440
        cheek = [(xg + 2, ey - 70), (690, ey - 80), (690, ey + 110), (xg + 2, ey + 120)]
        p.raw(f'<path d="{poly(cheek)}" fill="{PAPER}" opacity="{k:.2f}"/>')
        p.raw(f'<path d="{sm([(ex - 30, ey), (ex - 4, ey - 12 * k), (ex + 28, ey), (ex, ey + 8)], n=3)}" fill="{WHITE}" stroke="{INK}" stroke-width="4" opacity="{k:.2f}"/>')
        p.raw(f'<circle cx="{ex + 4:.0f}" cy="{ey - 1}" r="{7 * k:.1f}" fill="{INK}"/>')
        p.line([(ex - 34, ey - 22), (ex, ey - 32), (ex + 30, ey - 20)], 4, 0.3)
        for j in range(3):
            p.line([(ex + 20, ey + 24 + j * 9), (ex + 36, ey + 20 + j * 10)], 2, 0.2)
        p.raw(f'<path d="{taper_d([(ex - 10, ey + 40), (ex + 6, ey + 90), (ex - 6, ey + 110)], 14, "start")}" fill="{INK}" opacity="{k:.2f}"/>')  # arête du nez pointu
    # la chaîne, en travers de la fente
    sag = 30 * (1 - e)
    for j in range(7):
        u = j / 6
        x = xg - 40 + (g + 70) * u
        y = 520 + sag * math.sin(math.pi * u)
        p.el(p.hand(ell(x, y, 12, 8, 10), 0.3, True), None, True, 5, base=False)
    # le rai d'ocre sur le sol du palier
    rai = [(xg, 1076), (690, 1076), (760, H + 20), (xg - 30, H + 20)]
    p.raw(f'<path d="{p.hand(rai, 1, True)}" fill="{OCHRE}" opacity="0.8" filter="url(#spk)"/>')
    return p.svg()


# ################################################################ PLAN 15 : l'ombre de la hache levée sur le papier jaune
def axe_shadow_bg():
    p = Pen(5501)
    p.raw(f'<rect width="{W}" height="{H}" fill="{OCHRE}"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#dots2)" opacity="0.5"/>')
    for yy in range(40, H, 110):          # le même papier à fleurettes que chez la vieille (plan 8), cadré autrement
        for xx in range(30 + (yy // 110 % 2) * 55, W, 110):
            for a in range(4):
                c, s_ = math.cos(a * math.pi / 2), math.sin(a * math.pi / 2)
                p.raw(f'<circle cx="{xx + c * 9:.0f}" cy="{yy + s_ * 9:.0f}" r="5" fill="{PAPER}" opacity="0.75"/>')
            p.raw(f'<circle cx="{xx}" cy="{yy}" r="3.5" fill="{INK}"/>')
    # coin d'un cadre d'icône, en haut à gauche, coupé par le bord
    p.el(p.hand([(-20, 60), (150, 56), (152, 300), (-20, 304)], 0.8, True), PAPER, True, 6)
    p.raw(grain())
    return p.svg()


def axe_shadow(i):
    """L'ombre portée d'un bras qui lève la hache, immense, de biais (frémissement seulement)."""
    p = Pen(5511)
    j = [0, 2, -1, 1][i % 4]
    p.raw(f'<g opacity="0.9" transform="rotate({j * 0.4} 900 1200)">')
    # avant-bras et manche de l'épaule (hors champ en bas à droite) jusqu'à la main levée
    p.raw(f'<path d="{sm([(W + 60, 1250), (920, 1000), (780, 760)], False, n=4)}" fill="none" stroke="{INK}" stroke-width="130" stroke-linecap="round"/>')
    p.raw(f'<path d="{sm([(780, 760), (700, 640), (640, 560)], False, n=4)}" fill="none" stroke="{INK}" stroke-width="96" stroke-linecap="round"/>')
    fist = [(600, 520), (690, 500), (720, 580), (650, 620), (590, 600)]
    p.raw(f'<path d="{p.hand(fist, 1, True)}" fill="{INK}"/>')
    # le manche, droit, qui dépasse du poing vers le haut à gauche
    p.raw(f'<path d="{taper_d([(680, 600), (560, 400), (430, 190)], 30, "x")}" fill="{INK}"/>')
    # le fer : talon carré, lame en coin au tranchant courbe, tourné vers la gauche
    blade = [(470, 230), (450, 140), (400, 110), (300, 70), (250, 130), (270, 230), (330, 280), (400, 290)]
    p.raw(f'<path d="{p.hand(blade, 0.8, True)}" fill="{INK}"/>')
    poll = [(440, 160), (500, 140), (520, 210), (466, 236)]
    p.raw(f'<path d="{p.hand(poll, 0.6, True)}" fill="{INK}"/>')
    p.raw('</g>')
    return p.svg()


# ################################################################ PLAN 16 (muet) : le pot de géraniums tombe, CRAC !
def crac_flat():
    p = Pen(5601)
    p.raw(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    gouge_rows(p, -20, W + 20, 20, H, 60, 2, 6, seg=(60, 220), holes=(30, 120))
    for k in range(6):   # mouchetis ocre
        x, y = p.R.uniform(0, W), p.R.uniform(0, H)
        for j in range(26):
            p.raw(f'<circle cx="{x + p.R.gauss(0, 50):.0f}" cy="{y + p.R.gauss(0, 50):.0f}" r="{p.R.uniform(1, 3.5):.1f}" fill="{OCHRE}" opacity="0.7"/>')
    p.raw(grain())
    return p.svg()


def crac(t):
    """t < 0,45 : le pot tombe en tournant ; ensuite il est cassé au sol, la fleur intacte, « CRAC ! » éclate."""
    p = Pen(5611)
    if t < 0.45:
        u = t / 0.45
        x, y, a = 520 + 40 * u, 260 + 560 * u * u, -10 - 50 * u
        p.raw(f'<g transform="rotate({a:.0f} {x:.0f} {y:.0f})">')
        pot = [(x - 60, y - 30), (x + 60, y - 30), (x + 46, y + 70), (x - 46, y + 70)]
        p.el(p.hand(pot, 0.6, True), "url(#hatch2)", True, 6)
        p.raw(f'<path d="{p.hand(pot, 0.6, True)}" fill="{OCHRE}" opacity="0.6"/>')
        for jj in range(5):
            aa = math.radians(-170 + jj * 40)
            p.el(p.hand(ell(x + math.cos(aa) * 60, y - 60 + math.sin(aa) * 40, 28, 20, 10), 0.6, True), PAPER, True, 3)
        p.raw(f'<path d="{p.hand(ell(x, y - 96, 26, 22, 10), 1, True)}" fill="{RED}"/>')
        p.raw('</g>')
        motion_lines(p, [((x - 20, y - 200), (x - 26, y - 300)), ((x + 50, y - 180), (x + 46, y - 280))], 6, ink=PAPER)
        return p.svg()
    k = min(1.0, (t - 0.45) / 0.3)
    cx, cy = 540, 860
    # tessons
    for j, (dx, dy, aa) in enumerate(((-140, 30, -30), (-50, 60, 15), (60, 50, -10), (150, 20, 40), (-220, 80, 60), (230, 90, -50))):
        sh = [(cx + dx * k - 40, cy + dy - 20), (cx + dx * k + 34, cy + dy - 26), (cx + dx * k + 26, cy + dy + 22), (cx + dx * k - 30, cy + dy + 16)]
        p.el(p.hand(rot(sh, cx + dx * k, cy + dy, aa), 0.6, True), OCHRE, True, 4)
    # la motte et la fleur couchée, intacte
    p.el(p.hand([(cx - 60, cy - 10), (cx + 70, cy - 20), (cx + 80, cy + 30), (cx - 70, cy + 34)], 1, True), INK, True, 4)
    p.line([(cx + 10, cy - 10), (cx + 130, cy - 70), (cx + 190, cy - 90)], 4, 0.6, ink=PAPER)
    p.raw(f'<path d="{p.hand(ell(cx + 210, cy - 96, 30, 24, 10), 1, True)}" fill="{RED}" stroke="{PAPER}" stroke-width="3"/>')
    # CRAC !
    sc = 0.8 + 0.25 * k
    p.raw(f'<g transform="translate(540 480) scale({sc:.2f}) rotate(-6) translate(-540 -480)">')
    star = []
    for j in range(20):
        r = (360 if j % 2 == 0 else 250) + p.R.uniform(-24, 24)
        aa = math.radians(j * 18 + 5)
        star.append((540 + math.cos(aa) * r * 1.1, 480 + math.sin(aa) * r * 0.7))
    p.el(p.hand(star, 2.0, True), OCHRE, True, 8)
    p.raw(f'<path d="{p.hand(star, 2.0, True)}" fill="url(#dots2)"/>')
    for ch, x, dy, aa in (("C", 300, 6, -8), ("R", 450, -8, 5), ("A", 600, 8, -4), ("C", 750, -6, 7), ("!", 880, 4, 10)):
        y = 560 + dy
        t_ = f'text-anchor="middle" font-family="Liberation Sans Narrow, Liberation Sans, sans-serif" font-weight="700" font-size="230" transform="rotate({aa} {x} {y})"'
        p.raw(f'<text x="{x + DX * 1.8}" y="{y + DY * 1.8}" {t_} fill="{RED}" filter="url(#spk)">{ch}</text>')
        p.raw(f'<text x="{x}" y="{y}" {t_} fill="{PAPER}" stroke="{INK}" stroke-width="9" stroke-linejoin="round" paint-order="stroke">{ch}</text>')
    p.raw('</g>')
    return p.svg()


# ################################################################ PLAN 17 : Lizaveta dans l'embrasure, la lumière derrière elle
def doorway_bg():
    p = Pen(5701)
    p.raw(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    gouge_rows(p, -20, W + 20, 20, 1000, 50, 2, 5, seg=(60, 240), holes=(40, 160))
    # l'embrasure : un grand rectangle d'ocre (l'entrée éclairée)
    dw = [(300, 140), (780, 130), (790, 1060), (296, 1070)]
    p.raw(f'<path d="{p.hand(dw, 1.5, True)}" fill="{OCHRE}" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(dw, 1.5, True)}" fill="url(#dots2)" opacity="0.7"/>')
    for k in range(5):   # vestibule au fond : patère, manteau pendu
        p.line([(360 + k * 90, 180), (364 + k * 90, 220)], 4, 0.4)
    p.el(p.hand([(640, 220), (700, 214), (720, 520), (630, 530)], 1, True), "url(#hatch2)", True, 4)
    p.el(p.hand(dw, 1.5, True), None, True, 16, base=False)
    # la lumière qui coule sur le plancher jusqu'à nous (zone des sous-titres : sobre)
    flo = [(296, 1070), (790, 1060), (980, H + 20), (160, H + 20)]
    p.raw(f'<path d="{p.hand(flo, 1.5, True)}" fill="{OCHRE}" opacity="0.6" filter="url(#spk)"/>')
    for k in range(3):
        p.line([(240 - k * 30, 1130 + k * 70), (860 + k * 40, 1120 + k * 72)], 2.4, 2, dash="90 30")
    p.raw(grain())
    return p.svg()


def lizaveta(i):
    """Lizaveta en silhouette, grande et un peu gauche : fichu arrondi noué sous le menton, épaules tombantes,
    un panier au bras ; elle se fige (frémissement)."""
    p = Pen(5711)
    sh = [0, 2, -1, 1][i % 4]
    x, by = 540 + sh, 1064
    skirt = [(x - 110, by - 520), (x + 110, by - 520), (x + 150, by - 260), (x + 190, by), (x - 190, by), (x - 150, by - 260)]
    p.raw(f'<path d="{p.hand(skirt, 1, True)}" fill="{INK}"/>')
    bodice = [(x - 70, by - 700), (x + 70, by - 700), (x + 120, by - 660), (x + 110, by - 500), (x - 110, by - 500), (x - 120, by - 660)]
    p.raw(f'<path d="{p.hand(bodice, 1, True)}" fill="{INK}"/>')
    # cou et tête ronde, fichu noué sous le menton (les deux pointes du nœud)
    p.raw(f'<path d="{poly([(x - 26, by - 720), (x + 26, by - 720), (x + 30, by - 690), (x - 30, by - 690)])}" fill="{INK}"/>')
    head = ell(x, by - 790, 62, 74, 16)
    p.raw(f'<path d="{p.hand(head, 0.6, True)}" fill="{INK}"/>')
    scarf = [(x - 74, by - 800), (x - 60, by - 860), (x, by - 878), (x + 60, by - 860), (x + 74, by - 800), (x + 60, by - 740), (x - 60, by - 740)]
    p.raw(f'<path d="{sm(scarf, n=4)}" fill="{INK}"/>')
    p.raw(f'<path d="{poly([(x - 10, by - 724), (x - 50, by - 690), (x - 30, by - 680), (x, by - 716)])}" fill="{INK}"/>')
    p.raw(f'<path d="{poly([(x + 10, by - 724), (x + 46, by - 694), (x + 28, by - 682), (x, by - 716)])}" fill="{INK}"/>')
    cut(p, [(x - 66, by - 820), (x - 10, by - 868)], 3, OCHRE)               # bord du fichu dans la lumière
    cut(p, [(x - 100, by - 520), (x + 100, by - 520)], 3, OCHRE)             # tablier noué
    # bras droit plié qui tient le panier
    p.raw(f'<path d="{sm([(x + 100, by - 660), (x + 150, by - 560), (x + 130, by - 470)], False, n=4)}" fill="none" stroke="{INK}" stroke-width="40" stroke-linecap="round"/>')
    basket = [(x + 90, by - 470), (x + 250, by - 480), (x + 230, by - 360), (x + 110, by - 352)]
    p.raw(f'<path d="{p.hand(basket, 1, True)}" fill="{INK}"/>')
    p.raw(f'<path d="{sm([(x + 100, by - 470), (x + 170, by - 570), (x + 240, by - 480)], False, n=4)}" fill="none" stroke="{INK}" stroke-width="10"/>')   # anse
    for k in range(3):
        cut(p, [(x + 110, by - 450 + k * 30), (x + 230, by - 456 + k * 30)], 2.5, OCHRE)   # osier
    # bras gauche le long du corps
    p.raw(f'<path d="{sm([(x - 100, by - 660), (x - 140, by - 560), (x - 136, by - 440)], False, n=4)}" fill="none" stroke="{INK}" stroke-width="40" stroke-linecap="round"/>')
    return p.svg()


# ################################################################ PLAN 18 : la grande ombre de Lizaveta lève les bras
def entry_wall_bg():
    p = Pen(5801)
    p.raw(paper_rect())
    p.raw(f'<path d="{poly([(-20, -20), (W + 20, -20), (W + 20, H + 20), (-20, H + 20)])}" fill="{OCHRE}" opacity="0.38" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(ell(240, 300, 420, 360, 22), 3, True)}" fill="url(#dots2)" opacity="0.6"/>')
    # plâtre du vestibule, fissures, une patère avec un fichu pendu, une cuvette sur sa planche
    for (pts) in ([(120, 640), (160, 720), (140, 800), (180, 900)], [(860, 200), (900, 260), (880, 340)]):
        p.line(pts, 2.6, 1.5)
    p.line([(80, 300), (80, 340)], 6, 0.4)
    p.el(p.hand([(60, 340), (110, 336), (130, 520), (50, 530)], 1, True), "url(#hatch2)", True, 4)
    p.line([(-10, 900), (300, 890)], 8, 1)
    p.el(p.hand([(60, 860), (240, 856), (220, 892), (80, 894)], 1, True), PAPER, True, 5)
    # plinthe et plancher (zone des sous-titres)
    p.raw(f'<path d="{p.hand([(-20, 1080), (W + 20, 1070), (W + 20, H + 20), (-20, H + 20)], 2, True)}" fill="{PAPER}"/>')
    p.line([(-10, 1080), (W + 10, 1070)], 10, 1.5)
    for k in range(3):
        p.line([(-10, 1130 + k * 70), (W + 10, 1120 + k * 72)], 2.4, 2.5, dash="90 30")
    p.raw(grain())
    return p.svg()


def liza_shadow(i):
    """L'ombre immense de Lizaveta sur le mur : les bras pliés, levés devant le visage, coupée par le bord droit du cadre."""
    p = Pen(5811)
    j = [0, 3, -2, 1][i % 4]
    p.raw(f'<g opacity="0.88" transform="translate({j} 0)">')
    x, by = 860, 1090
    body = [(x - 160, by - 640), (x + 160, by - 640), (x + 210, by - 360), (x + 270, by), (x - 250, by), (x - 200, by - 360)]
    p.raw(f'<path d="{p.hand(body, 1.5, True)}" fill="{INK}"/>')
    p.raw(f'<path d="{poly([(x - 40, by - 680), (x + 40, by - 680), (x + 46, by - 630), (x - 46, by - 630)])}" fill="{INK}"/>')
    head = [(x - 100, by - 760), (x - 84, by - 850), (x, by - 880), (x + 84, by - 850), (x + 100, by - 760), (x + 80, by - 690), (x - 80, by - 690)]
    p.raw(f'<path d="{sm(head, n=4)}" fill="{INK}"/>')
    # bras : épaule -> coude écarté -> mains devant le visage, paumes vers l'extérieur
    for s_, (elx, ely), (hx, hy) in ((-1, (x - 300, by - 720), (x - 150, by - 860)), (1, (x + 260, by - 740), (x + 110, by - 880))):
        p.raw(f'<path d="{sm([(x + s_ * 140, by - 620), (elx, ely), (hx, hy)], False, n=4)}" fill="none" stroke="{INK}" stroke-width="60" stroke-linecap="round" stroke-linejoin="round"/>')
        palm = ell(hx, hy - 40, 50, 64, 12)
        p.raw(f'<path d="{p.hand(palm, 1, True)}" fill="{INK}"/>')
        for f_ in range(4):
            p.raw(f'<path d="{taper_d([(hx - 38 + f_ * 25, hy - 80), (hx - 46 + f_ * 28, hy - 150)], 20, "end")}" fill="{INK}"/>')
        p.raw(f'<path d="{taper_d([(hx - s_ * 40, hy - 30), (hx - s_ * 100, hy - 70)], 20, "end")}" fill="{INK}"/>')   # pouce
    p.raw('</g>')
    return p.svg()


# ################################################################ tous les plans
def plans():
    P = {f"d{k}": [] for k in range(1, 19)}
    # plan 1 (1,4 s, once) : l'ombre entre par la droite et coupe le visage en deux -> 12 images
    gb = garret_face_bg()
    n = 12
    for i, s in enumerate(once_seeds(n)):
        t = min(1.0, i / (n - 3))          # les 3 dernières images tiennent la coupure au milieu
        P["d1"].append([doc(gb, s, False, wob=4.5), doc(shadow_sweep(t), s, False, wob=4.5),
                        doc(raskol_cut(t), s, True, (14, 18, 12, 0.36))])
    # plan 2 (2,1 s, once) : la main repousse la pile de roubles, la feuille se remplit -> 16 images
    n = 16
    for i, s in enumerate(once_seeds(n)):
        t = i / (n - 1)
        lines = min(6, int(t * 7.2))
        P["d2"].append([doc(table_bg(lines), s, False, wob=4.5), doc(money_hand(t), s, True, (12, 16, 10, 0.34))])
    # plans 3 et 4 (boucle)
    pb, cb = precinct_bg(), city_bg()
    for i, s in enumerate(SEEDS[:4]):
        P["d3"].append([doc(pb, s, False, wob=4.5), doc(cuffs(i), s, True, (14, 18, 10, 0.4))])
        P["d4"].append([doc(cb, s, False, wob=4.5), doc(heat_haze(i), s, False, wob=4.5), doc(heat_sun(i), s, True, (12, 14, 10, 0.3))])
    # plans 5, 6, 8, 9, 10, 11 (boucle)
    b5, b6, b8, b9, b10, b11 = garret_bed_bg(), desk_night_bg(), pawn_room_bg(), haymarket_bg(), clock_flat(), coat_inside_bg()
    for i, s in enumerate(SEEDS[:4]):
        P["d5"].append([doc(b5, s, False, wob=4.5), doc(lying(i), s, True, (14, 18, 10, 0.36))])
        P["d6"].append([doc(b6, s, False, wob=4.5), doc(writing(i), s, True, (12, 16, 10, 0.34))])
        P["d8"].append([doc(b8, s, False, wob=4.5), doc(old_woman(i), s, True, (14, 18, 10, 0.36))])
        P["d9"].append([doc(b9, s, False, wob=4.5), doc(crowd(i), s, False, wob=4.5), doc(raskol_crowd(i), s, True, (14, 18, 10, 0.36))])
        P["d10"].append([doc(b10, s, False, wob=4.5), doc(tictac(i), s, True, (14, 18, 10, 0.4))])
        P["d11"].append([doc(b11, s, False, wob=4.5), doc(axe_loop(i), s, True, (14, 18, 10, 0.4))])
    # plan 7 (2,5 s, once) : l'ombre du chapeau rond devient un bicorne -> 16 images, les 3 dernières tiennent
    b7 = shadow_wall_bg()
    n = 16
    for i, s in enumerate(once_seeds(n)):
        t = min(1.0, i / (n - 4))
        P["d7"].append([doc(b7, s, False, wob=4.5), doc(napoleon_shadow(t), s, False, wob=4.5)])
    # plans 13, 15, 17, 18 (boucle)
    b13, b15, b17, b18 = bell_bg(), axe_shadow_bg(), doorway_bg(), entry_wall_bg()
    for i, s in enumerate(SEEDS[:4]):
        P["d13"].append([doc(b13, s, False, wob=4.5), doc(bell(i), s, True, (12, 16, 10, 0.36))])
        P["d15"].append([doc(b15, s, False, wob=4.5), doc(axe_shadow(i), s, False, wob=4.5)])
        P["d17"].append([doc(b17, s, False, wob=4.5), doc(lizaveta(i), s, True, (10, 14, 10, 0.3))])
        P["d18"].append([doc(b18, s, False, wob=4.5), doc(liza_shadow(i), s, False, wob=4.5)])
    # plans 12, 14, 16 (une fois) : la montée, la porte qui s'entrouvre, le pot qui tombe
    b12, b14, b16 = stairwell_bg(), door_chain_bg(), crac_flat()
    for key, bg, fn, n, st in (("d12", b12, climber, 9, (12, 16, 10, 0.4)), ("d14", b14, door_opening, 8, None), ("d16", b16, crac, 6, (14, 18, 10, 0.4))):
        for i, s in enumerate(once_seeds(n)):
            t = min(1.0, i / (n - 2))
            top = doc(fn(t), s, True, st) if st else doc(fn(t), s, False, wob=4.5)
            P[key].append([doc(bg, s, False, wob=4.5), top])
    return P


if __name__ == "__main__":
    draft = "--brouillon" in _args
    only = [a for i, a in enumerate(_args) if not a.startswith("--") and (i == 0 or _args[i - 1] != "--scripts")]
    P = plans()
    if only:
        P = {k: v for k, v in P.items() if k in only}
    print(make_plans(P, "out", "img", draft=draft, book=BOOK))
