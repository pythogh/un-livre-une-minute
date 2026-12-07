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


# ################################################################ tous les plans
def plans():
    P = {k: [] for k in ("d1", "d2", "d3", "d4")}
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
    return P


if __name__ == "__main__":
    draft = "--brouillon" in _args
    only = [a for i, a in enumerate(_args) if not a.startswith("--") and (i == 0 or _args[i - 1] != "--scripts")]
    P = plans()
    if only:
        P = {k: v for k, v in P.items() if k in only}
    print(make_plans(P, "out", "img", draft=draft, book=BOOK))
