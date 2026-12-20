#!/usr/bin/env python3
"""Crime et châtiment (N° 04) : encres rouge chemise + ocre laiton, mode normal (papier clair, grands noirs).
Règle du livre : le visage de Raskolnikov est toujours coupé en deux, une moitié sur le papier éclairée à l'ocre,
l'autre taillée dans le noir (« raskol » : schisme). La coupure suit l'histoire. Le rouge reste rare (la chemise
à partir du crime, la faute) ; jamais de sang.
Plans 1 à 4 (d1-d4) : le visage que l'ombre coupe en deux (hook), les roubles repoussés et le calcul,
la porte du commissariat et les menottes, Saint-Pétersbourg écrasé de chaleur.
Plans 26 à 31 (d26-d31) : l'ombre qui s'effondre, la place vue d'en haut, la porte du commissariat, la steppe du bagne,
l'aube au bord du fleuve, l'ombre de forçat sur la palissade.
Plans 19 à 25 (d19-d25) : la fuite sous la porte cochère, la bourse sous la pierre, la fièvre, le bureau de
Porphyre, son visage qui se fend sous les questions, la chambre de Sonia, les deux mains. Bibliothèque ajoutée : les mains (hand_pts,
draw_hand, sleeve) ; le poignet de chemise rouge de Raskolnikov n'apparaît qu'après le crime.

Organisation : BIBLIOTHÈQUE DE L'ÉPISODE (Raskolnikov, le réduit sous les toits), puis une section par plan,
puis plans(). Rien ici ne vient d'un autre livre, rien ici ne servira à un autre livre.
Lancer depuis la racine du dépôt (outils dans outils/, images dans img/<livre>/, brouillons dans out/) :
    python livres/04-dostoievski-crime-et-chatiment/04-dostoievski-crime-et-chatiment.py --brouillon d1 d2
    python livres/04-dostoievski-crime-et-chatiment/04-dostoievski-crime-et-chatiment.py d1 d2
    python livres/04-dostoievski-crime-et-chatiment/04-dostoievski-crime-et-chatiment.py        (tous les plans)
"""
import math, os, random, sys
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


# ################################################################ PLAN 2 : la balance (l'argent, puis l'idée)
BAL_C = (540, 330)          # pivot du fléau
BAL_HALF = 360              # demi-longueur du fléau
BAL_CHAIN = 360             # longueur des chaînes


def _solid(p, d, fill, lw=5):
    p.raw(f'<path d="{d}" fill="{fill}" stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round" stroke-linecap="round"/>')


def balance_bg():
    """Fond : papier, grand disque ocre tramé derrière la balance, filet de sol, bords hachurés."""
    p = Pen(41021)
    p.raw(paper_rect())
    p.raw(f'<path d="{p.hand(ell(540, 560, 470, 440, 40), 3, True)}" fill="{OCHRE}" opacity="0.30" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(ell(548, 568, 470, 440, 40), 3, True)}" fill="url(#dots2)" opacity="0.55"/>')
    for x0, x1 in ((-20, 120), (960, 1100)):
        p.raw(f'<path d="{poly([(x0, -10), (x1, -10), (x1, 1000), (x0, 1000)])}" fill="url(#hatch2)" opacity="0.45"/>')
    p.line([(60, 1000), (400, 996), (700, 1003), (1020, 998)], 5, 2)
    p.raw(grain())
    return p.svg()


def _purse(p, cx, by, rock=0.0):
    """Bourse de cuir fermée d'un cordon rouge, posée sur le fond du plateau (by)."""
    body = [(cx-64, by), (cx-84, by-55), (cx-62, by-112), (cx-30, by-138), (cx+30, by-138), (cx+62, by-112),
            (cx+84, by-55), (cx+64, by)]
    p.raw(f'<path d="{sm(body, n=4)}" fill="{INK}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
    p.raw(f'<path d="{poly([(cx-48, by-22), (cx-60, by-62), (cx-46, by-98)])}" fill="none" stroke="{OCHRE}" stroke-width="7" stroke-linecap="round"/>')
    # goulot froncé : deux lobes arrondis
    neck = [(cx-30, by-134), (cx-24, by-158), (cx-38, by-186), (cx-14, by-180), (cx, by-192), (cx+14, by-180), (cx+38, by-186),
            (cx+24, by-158), (cx+30, by-134)]
    p.raw(f'<path d="{sm(neck, n=4)}" fill="{INK}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
    p.line([(cx-34, by-142), (cx, by-128), (cx+34, by-142)], 11, 1.2, ink=RED)
    p.line([(cx+10, by-134), (cx+40, by-104), (cx+36, by-84)], 6, 1, ink=RED)


def _coin(p, cx, cy, rx=36, ry=13):
    _solid(p, p.hand(ell(cx, cy, rx, ry, 16), 1.2, True), OCHRE, 4.5)
    p.raw(f'<path d="{p.hand(ell(cx, cy-1, rx*.55, ry*.5, 12), 0.8, True)}" fill="none" stroke="{INK}" stroke-width="2.5"/>')


def _pan(p, pcx, pcy, kind):
    """Un plateau (chaînes, contenu, cuvette). pcy = niveau du bord."""
    # chaînes
    for sx in (-118, 118):
        p.line([(pcx+sx, pcy), (pcx, pcy-BAL_CHAIN)], 5, 1.2)
    # contenu
    if kind == "argent":
        _purse(p, pcx-26, pcy-6)
        for k in range(4):                                  # pile de roubles à droite de la bourse
            _coin(p, pcx+78+(k % 2)*4, pcy-18-k*17, 42, 14)
        _coin(p, pcx-100, pcy-8, 40, 14)
    else:
        sheet = [(pcx-92, pcy-2), (pcx-70, pcy-62), (pcx+58, pcy-82), (pcx+92, pcy-6)]
        p.raw(f'<path d="{p.hand(sheet, 1.5, True)}" fill="{PAPER}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
        p.raw(f'<path d="{poly([(pcx-70, pcy-62), (pcx+58, pcy-82), (pcx+52, pcy-52), (pcx-62, pcy-34)])}" fill="{OCHRE}" opacity="0.40" filter="url(#spk)"/>')
        p.line([(pcx-24, pcy-72), (pcx-18, pcy-6)], 3.2, 1)                     # pli
        for j, (a, b, c, d2) in enumerate([(-58, -48, 30, -54), (-54, -36, 40, -42), (-50, -24, 12, -29)]):
            p.line([(pcx+a, pcy+b+8*j-4), (pcx+c, pcy+d2+8*j-4)], 3, 1.4, ink=INK)
        p.raw(f'<path d="{p.hand(ell(pcx+58, pcy-30, 17, 15, 12), 1, True)}" fill="{RED}" stroke="{INK}" stroke-width="3"/>')  # cachet de cire
    # cuvette
    bowl = [(pcx-140, pcy), (pcx-110, pcy+38), (pcx-56, pcy+58), (pcx, pcy+64), (pcx+56, pcy+58), (pcx+110, pcy+38), (pcx+140, pcy)]
    p.raw(f'<path d="{p.hand(bowl, 1.5, True)}" fill="{PAPER}"/>')
    p.raw(f'<path d="{p.hand(bowl, 1.5, True)}" fill="{INK}" opacity="0.82" transform="translate({DX*.5},{DY*.5})"/>')
    p.raw(f'<path d="{p.hand(bowl, 1.5, True)}" fill="{INK}" stroke="{INK}" stroke-width="6" stroke-linejoin="round" transform="translate(0,0)"/>')
    p.line([(pcx-112, pcy+8), (pcx-60, pcy+30), (pcx+10, pcy+36)], 5, 1, ink=OCHRE)


def balance(t):
    """t = 0 : l'argent pèse, le plateau de gauche est bas. t = 1 : le papier (l'idée) l'emporte.
    Le fléau part en s'amortissant, avec un petit rebond avant de se poser."""
    p = Pen(41022)
    u = min(1.0, max(0.0, t))
    s = 1 - math.exp(-4.2 * u) * math.cos(7.5 * u) if u > 0 else 0.0
    th = -0.21 + 0.42 * s
    cx, cy = BAL_C
    c, sn = math.cos(th), math.sin(th)
    EL = (cx - BAL_HALF * c, cy - BAL_HALF * sn)
    ER = (cx + BAL_HALF * c, cy + BAL_HALF * sn)
    # pied : colonne, socle étagé
    col = [(cx-16, cy+20), (cx+16, cy+20), (cx+30, 960), (cx-30, 960)]
    _solid(p, p.hand(col, 1.5, True), PAPER, 6)
    p.raw(f'<path d="{poly([(cx+4, cy+30), (cx+22, cy+30), (cx+34, 960), (cx+12, 960)])}" fill="url(#dots2)" opacity="0.8"/>')
    base = [(cx-190, 1000), (cx-170, 960), (cx-90, 940), (cx+90, 940), (cx+170, 960), (cx+190, 1000)]
    _solid(p, p.hand(base, 1.5, True), INK, 6)
    p.line([(cx-150, 972), (cx-40, 960), (cx+60, 962)], 5, 1, ink=OCHRE)
    # plateaux
    _pan(p, EL[0], EL[1] + BAL_CHAIN, "argent")
    _pan(p, ER[0], ER[1] + BAL_CHAIN, "idee")
    # fléau (conique, boules aux bouts)
    nx, ny = -sn, c
    beam = [(cx - BAL_HALF*c - 3*nx - 0, cy - BAL_HALF*sn - 3*ny),
            (cx - 70*c - 20*nx, cy - 70*sn - 20*ny),
            (cx + 70*c - 20*nx, cy + 70*sn - 20*ny),
            (cx + BAL_HALF*c - 3*nx, cy + BAL_HALF*sn - 3*ny),
            (cx + BAL_HALF*c + 8*nx, cy + BAL_HALF*sn + 8*ny),
            (cx + 70*c + 22*nx, cy + 70*sn + 22*ny),
            (cx - 70*c + 22*nx, cy - 70*sn + 22*ny),
            (cx - BAL_HALF*c + 8*nx, cy - BAL_HALF*sn + 8*ny)]
    _solid(p, p.hand(beam, 1.2, True), INK, 5)
    p.line([(cx - 280*c - 3*nx, cy - 280*sn - 3*ny), (cx + 280*c - 3*nx, cy + 280*sn - 3*ny)], 5, 1, ink=OCHRE)
    for e in (EL, ER):
        _solid(p, p.hand(ell(e[0], e[1], 15, 15, 12), 0.8, True), OCHRE, 5)
    # aiguille et pivot
    tip = (cx + 215*nx, cy + 215*ny)
    p.raw(f'<path d="{poly([(cx-10*c, cy-10*sn), (cx+10*c, cy+10*sn), tip])}" fill="{INK}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>')
    _solid(p, p.hand(ell(cx, cy, 26, 26, 14), 1, True), OCHRE, 6)
    p.raw(f'<path d="{p.hand(ell(cx, cy, 9, 9, 10), 0.6, True)}" fill="{INK}"/>')
    p.raw(grain())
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
    # sur le dos : le profil (retourné) regarde le plafond, le crâne vers la gauche, le menton vers la poitrine
    hx_, hy_ = 218, 668
    p.raw(f'<g transform="translate({hx_} {hy_}) rotate(-90) scale(-1 1) translate({-hx_} {-hy_})">')
    raskol_profile(p, hx_, hy_, 0.9, 0)
    p.raw('</g>')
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
# Bicorne porté en bataille : croissant large dont le bord inférieur épouse le front (la tête entre dans le chapeau).
BICORNE = [(335, 630), (350, 605), (400, 540), (480, 480), (545, 450), (610, 440), (675, 450), (740, 480), (820, 540), (870, 605),
           (885, 630), (870, 655), (790, 625), (705, 616), (610, 612), (515, 616), (430, 625), (350, 655)]
ROUND_HAT = [(430, 610), (470, 600), (480, 470), (520, 400), (610, 380), (700, 400), (740, 470), (750, 600), (790, 610), (610, 618)]


def resample(pts, n=72):
    """Rééchantillonne un contour fermé en n points régulièrement espacés (pour passer d'une forme à l'autre)."""
    ring = list(pts) + [pts[0]]
    seg = [math.hypot(ring[i + 1][0] - ring[i][0], ring[i + 1][1] - ring[i][1]) for i in range(len(pts))]
    total = sum(seg)
    out, i, acc = [], 0, 0.0
    for k in range(n):
        d = total * k / n
        while acc + seg[i] < d:
            acc += seg[i]
            i += 1
        f = (d - acc) / seg[i] if seg[i] else 0
        out.append((ring[i][0] + (ring[i + 1][0] - ring[i][0]) * f, ring[i][1] + (ring[i + 1][1] - ring[i][1]) * f))
    return out


def hat_morph(e):
    A, B = resample(ROUND_HAT), resample(BICORNE)
    return [(a[0] + (b[0] - a[0]) * e, a[1] + (b[1] - a[1]) * e) for a, b in zip(A, B)]


def shadow_wall_bg():
    p = Pen(4701)
    garret_wall(p)
    p.raw(f'<path d="{p.hand(ell(200, 1000, 520, 420, 22), 3, True)}" fill="{OCHRE}" opacity="0.5" filter="url(#spk)"/>')   # lueur de la bougie, en bas à gauche
    p.raw(f'<path d="{p.hand(ell(200, 1000, 520, 420, 22), 3, True)}" fill="url(#dots2)" opacity="0.5"/>')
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
    # chapeau : le chapeau rond se déforme en bicorne porté en bataille, qui épouse le front
    p.raw(f'<path d="{p.hand(hat_morph(e), 0.8, True)}" fill="{INK}"/>')
    p.raw('</g>')
    if e > 0.6:   # cocarde, taillée en clair
        p.raw(f'<path d="{sm(ell(610, 520, 24 * e, 24 * e, 10), n=3)}" fill="{OCHRE}" opacity="{(e - 0.6) * 2.5:.2f}"/>')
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


# ################################################################ PLAN 10 (muet) : la loge du concierge, la hache décrochée
def lodge_bg():
    """Loge obscure : planches noires, un rai de lumière ocre, un clou au mur."""
    p = Pen(5001)
    p.raw(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    for x in range(0, W + 120, 120):
        p.line([(x, -10), (x + 6, H + 10)], 3, 1.2, ink=PAPER)
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#dots2)" opacity="0.35"/>')
    beam = [(360, -20), (760, -20), (900, 1100), (180, 1100)]
    p.raw(f'<path d="{poly(beam)}" fill="{OCHRE}" opacity="0.55" filter="url(#spk)"/>')
    p.raw(f'<path d="{poly(beam)}" fill="url(#dots2)" opacity="0.5"/>')
    for k in range(10):
        x, y = p.R.uniform(0, W), p.R.uniform(0, H)
        for j in range(24):
            p.raw(f'<circle cx="{x + p.R.gauss(0, 40):.0f}" cy="{y + p.R.gauss(0, 40):.0f}" r="{p.R.uniform(1, 3):.1f}" fill="{PAPER}" opacity="0.35"/>')
    p.raw(grain())
    return p.svg()


def axe_take(t):
    """La hache (la même qu'au plan 11) repose à l'horizontale sur deux crochets, la tête à gauche ; le même poing,
    même manche noire, descend d'en haut et se ferme sur le bout du manche, puis la soulève hors des crochets
    (t de 0 à 1). Un « TCHAK » dessiné au moment où elle se décroche."""
    p = Pen(5011)
    u = max(0.0, min(1.0, (t - 0.35) / 0.65))                 # soulèvement
    g = min(1.0, t / 0.35)                                       # approche du poing
    k = ease(g)
    ox, oy = 210, 700                                            # centre du fer
    L = 710                                                      # longueur du manche
    for hx_ in (440, 800):                                       # crochets vides (restent au mur)
        p.el(p.hand([(hx_ - 22, 782), (hx_ + 22, 782), (hx_ + 22, 812), (hx_ - 22, 812)], 0.4, True), OCHRE, True, 4)
        p.raw(f'<path d="{sm([(hx_ - 18, 782), (hx_ - 18, 742), (hx_ + 18, 742), (hx_ + 18, 782)], False, n=3)}" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/>')
        p.raw(f'<path d="{sm([(hx_ - 18, 782), (hx_ - 18, 742), (hx_ + 18, 742), (hx_ + 18, 782)], False, n=3)}" fill="none" stroke="{OCHRE}" stroke-width="3.5" stroke-linecap="round"/>')
    px, py = ox + L - 10, oy + 14                                # le poing tient le bout du manche
    lift = (24 * u, -160 * u)
    # hache : repère du plan 11 -> horizontal (tête à gauche, lame vers le bas) ; elle pivote autour du poing
    p.raw(f'<g transform="translate({lift[0]:.0f} {lift[1]:.0f}) translate({px} {py}) rotate({-13 * u:.1f}) translate({-px} {-py})">')
    p.raw(f'<g transform="translate({ox} {oy}) matrix(0 1 1 0 0 0) translate(-440 -150)">')
    _axe11(p)
    p.raw('</g></g>')
    # poing : repère du plan 11 tourné de 90° (manche vers le haut), il descend du haut du cadre
    hxp, hyp = px + lift[0] + 60 * (1 - k), py + lift[1] - 330 * (1 - k)
    p.raw(f'<g transform="translate({hxp:.0f} {hyp:.0f}) rotate(-90) translate(-460 -870)">')
    _fist11(p)
    p.raw('</g>')
    if t > 0.45:
        kk = min(1.0, (t - 0.45) / 0.3)
        w_ = "TCHAK"
        x, y, rr = 400, 380, -9
        tt = f'text-anchor="middle" font-family="Liberation Sans Narrow, Liberation Sans, sans-serif" font-weight="700" font-size="{int(110 + 40 * kk)}" transform="rotate({rr} {x} {y})"'
        p.raw(f'<text x="{x + DX * 1.6}" y="{y + DY * 1.6}" {tt} fill="{RED}" filter="url(#spk)">{w_}</text>')
        p.raw(f'<text x="{x}" y="{y}" {tt} fill="{PAPER}" stroke="{INK}" stroke-width="8" stroke-linejoin="round" paint-order="stroke">{w_}</text>')
    p.raw(grain())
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


def _axe11(p):
    """La hache du livre (repère local du plan 11) : manche ocre vertical de y 150 à 860 (x ~ 440-468), fer noir en haut,
    lame tournée vers la droite. Les plans 10 et 11 la dessinent par cette seule fonction."""
    handle = [(430, 150), (450, 160), (468, 860), (444, 864)]
    under(p, p.hand(handle, 0.6, True), OCHRE, 5, 0.7)
    for k in range(6):
        p.line([(438 + k * 4, 220 + k * 110), (446 + k * 4, 280 + k * 110)], 2, 0.3)
    head = [(390, 110), (500, 100), (540, 60), (560, 150), (540, 240), (500, 196), (400, 190)]
    p.el(p.hand(head, 0.6, True), INK, True, 5)
    cut(p, [(548, 80), (556, 150), (544, 220)], 5)
    cut(p, [(420, 130), (480, 128)], 4, OCHRE)


def _fist11(p, hx=460, hy=870):
    """Le poing maigre fermé sur le bout du manche, manche noire qui part vers la droite (repère local du plan 11)."""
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
    sleeve_ = [(hx + 60, hy - 60), (W + 40, hy - 160), (W + 40, hy + 120), (hx + 70, hy + 60)]
    p.raw(f'<path d="{p.hand(sleeve_, 1, True)}" fill="{INK}"/>')
    cut(p, [(hx + 140, hy - 60), (W, hy - 120)], 4)


def axe_loop(i):
    """La hache pendue par le manche dans le nœud coulant cousu sous l'aisselle ; sa main retient le bout du manche (boucle)."""
    p = Pen(5111)
    p.raw('<g transform="translate(460 590) scale(1.18) translate(-460 -520)">')
    sw = [0, 1.5, -1, 0.5][i % 4]
    p.raw(f'<g transform="rotate({sw} 440 160)">')
    _axe11(p)
    # le nœud coulant cousu : une boucle de tissu
    band = [(230, 250), (430, 336), (424, 390), (222, 300)]           # languette de tissu cousue à la couture de l'emmanchure
    under(p, p.hand(band, 0.8, True), "url(#hatch2)", 5, 0.6)
    p.raw(f'<path d="{sm([(410, 340), (456, 300), (504, 336), (500, 400), (456, 430), (412, 404)], n=4)}" fill="none" stroke="{INK}" stroke-width="6"/>')  # la boucle autour du manche
    p.line([(240, 256), (232, 300)], 3, 0.2, dash="8 7")
    p.raw('</g>')
    _fist11(p)
    p.raw('</g>')
    return p.svg()


# ################################################################ PLAN 12 : l'ombre monte vers la porte
def stair_landing(t):
    p = Pen(41203)
    p.raw(paper_rect(INK))

    def panel(points, fill, width=5, rough=1.5):
        p.el(p.hand(points,rough,True),fill,True,width)

    def tone(path, fill):
        p.raw(f'<path d="{path}" fill="{fill}"/>')

    # Le mur continue au-delà du bord gauche et du haut du cadre.
    panel([(-90,-65),(746,-65),(772,30),(666,789),(248,833),(-90,1480)],"url(#hatch2)",0,2)
    panel([(428,182),(725,157),(766,596),(411,620)],PAPER,12)
    panel([(449,205),(698,188),(733,558),(437,582)],OCHRE,9)
    panel([(485,234),(666,224),(682,525),(478,553)],"url(#dots2)",4)
    p.line([(698,489),(705,518)],11,1.5,ink=INK)
    tone(poly([(438,573),(731,553),(914,1116),(210,1214)]),OCHRE)
    for i in range(7):
        y = 635+i*i*15+i*44
        x = 438-i*48
        panel([(x,y),(725+i*50,y-35),(741+i*54,y+10),(x-28,y+43)],INK)
        p.line([(x+5,y-3),(725+i*50,y-35)],6,1.5,ink=PAPER)
    p.line([(1033,945),(875,767),(731,613),(695,568)],18,1.5,ink=PAPER)
    for x,y in [(1004,915),(878,772),(764,653)]:
        p.line([(x,y),(x+35,y+220)],7,1.5,ink=PAPER)
    # Le haut de l'ombre monte vers le palier pendant que sa base reste hors champ.
    rise = 1-ease(t)
    shadow = [(0,1360),(131,1051),(390,826),(429,739),(470,718),(516,738),
              (525,794),(571,846),(392,915),(275,1360)]
    points = [(x-rise*75*(1360-y)/642,y+rise*150*(1360-y)/642) for x,y in shadow]
    tone(sm(points,n=4),INK)
    p.raw(f'<g transform="translate({-75*rise} {150*rise})">')
    p.line([(412,754),(473,719),(533,740)],20,2,ink=INK)
    p.line([(544,826),(594,817),(668,770)],46,3,ink=INK)
    p.raw('</g>')
    p.raw(grain())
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


# ################################################################ PLAN 16 (muet) : la hache s'abat, CRAC !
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


def _axe(p, x, y, ang, sc=1.55):
    """Une hache, l'origine locale au milieu du tranchant ; manche vers le haut, tête au-dessus du tranchant."""
    p.raw(f'<g transform="translate({x:.0f} {y:.0f}) rotate({ang:.1f}) scale({sc})">')
    handle = [(-13, -70), (13, -70), (17, -560), (-17, -560)]
    p.el(p.hand(handle, 0.8, True), OCHRE, True, 5)
    p.line([(-4, -100), (-2, -520)], 2.6, 1, ink=INK)
    # tête : cou étroit, flancs qui s'évasent, tranchant convexe, talon (le dos) à droite
    head = [(-122, 6), (-96, -44), (-58, -92), (-40, -124), (-40, -168), (62, -168), (62, -118), (74, -62), (96, -20), (104, 6), (40, 24), (0, 28), (-60, 24)]
    p.el(p.hand(head, 0.7, True), "url(#dots2)", True, 6)
    p.line([(-104, -2), (-70, -52), (-46, -98)], 5, 0.5, ink=PAPER)
    p.line([(-36, -150), (54, -150)], 4, 0.5)
    p.raw(f'<path d="{p.hand(ell(10, -120, 13, 13, 10), 0.4, True)}" fill="{INK}"/>')
    p.raw('</g>')


def crac(t):
    """La hache tombe, mord le plancher et y reste plantée ; le bois éclate, « CRAC ! » (pas de sang)."""
    p = Pen(5611)
    hit = (500, 936)
    ground = 880
    if t < 0.5:
        u = (t / 0.5) ** 2
        x, y, a = 260 + (hit[0] - 260) * u, 240 + (hit[1] - 240) * u, -78 + 60 * u
    else:
        k = min(1.0, (t - 0.5) / 0.4)
        x, y, a = hit[0], hit[1], -18 + 4 * math.sin(k * 7) * (1 - k)
        k = k
    if t < 0.5:
        motion_lines(p, [((x + 160, y - 330), (x + 190, y - 430)), ((x + 70, y - 420), (x + 96, y - 520))], 6, ink=PAPER)
    _axe(p, x, y, a)
    # plancher : planche épaisse, la lame y est enfoncée (la planche est dessinée par-dessus)
    plank = [(-20, ground), (W + 20, ground - 6), (W + 20, 1010), (-20, 1016)]
    p.el(p.hand(plank, 1.2, True), OCHRE, True, 8)
    for gx in (170, 560, 900):
        p.line([(gx, ground - 2), (gx + 4, 1012)], 4, 0.8)
    for yy, x0 in ((930, 40), (968, 600), (950, 300)):
        p.line([(x0, yy), (x0 + 120, yy - 6), (x0 + 240, yy + 3)], 2.6, 1.2)
    if t >= 0.5:
        k = min(1.0, (t - 0.5) / 0.4)
        # fentes du bois autour de la lame
        for pts in ([(hit[0], ground + 4), (hit[0] - 50 * k, ground + 40), (hit[0] - 40 * k, ground + 80), (hit[0] - 120 * k, ground + 124)],
                    [(hit[0] + 10, ground + 6), (hit[0] + 70 * k, ground + 30), (hit[0] + 60 * k, ground + 76), (hit[0] + 150 * k, ground + 108)],
                    [(hit[0] - 90 * k, ground - 2), (hit[0] - 240 * k, ground + 20)]):
            p.line(pts, 4, 0.6, ink=INK)
        for j, (dx, dy, aa) in enumerate(((-150, -190, -30), (-70, -250, 20), (80, -220, 40), (170, -150, -20), (240, -90, 60))):
            sx_, sy_ = hit[0] + dx * k, ground - 16 + dy * k + 160 * k * k
            sh = [(sx_ - 22, sy_ - 8), (sx_ + 24, sy_), (sx_ - 4, sy_ + 14)]
            p.el(p.hand(rot(sh, sx_, sy_, aa), 0.4, True), OCHRE, True, 3.5)
        # CRAC !
        sc = 0.5 + 0.2 * k
        p.raw(f'<g transform="translate(760 250) scale({sc:.2f}) rotate(-6) translate(-540 -480)">')
        star = []
        for j in range(20):
            r = (360 if j % 2 == 0 else 250) + p.R.uniform(-24, 24)
            aa = math.radians(j * 18 + 5)
            star.append((540 + math.cos(aa) * r * 1.1, 480 + math.sin(aa) * r * 0.7))
        p.el(p.hand(star, 2.0, True), OCHRE, True, 8)
        p.raw(f'<path d="{p.hand(star, 2.0, True)}" fill="url(#dots2)"/>')
        for ch, x_, dy, aa in (("C", 300, 6, -8), ("R", 450, -8, 5), ("A", 600, 8, -4), ("C", 750, -6, 7), ("!", 880, 4, 10)):
            y_ = 560 + dy
            t_ = f'text-anchor="middle" font-family="Liberation Sans Narrow, Liberation Sans, sans-serif" font-weight="700" font-size="230" transform="rotate({aa} {x_} {y_})"'
            p.raw(f'<text x="{x_ + DX * 1.8}" y="{y_ + DY * 1.8}" {t_} fill="{RED}" filter="url(#spk)">{ch}</text>')
            p.raw(f'<text x="{x_}" y="{y_}" {t_} fill="{PAPER}" stroke="{INK}" stroke-width="9" stroke-linejoin="round" paint-order="stroke">{ch}</text>')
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


# ################################################################ MAINS (plans 20, 22, 25) : contour d'une main vue de dessus
def hand_pts(cx, cy, s=1.0, a=0, side=1, spread=1.0, fat=1.0, fl=(85, 95, 88, 68), bend=(0, 0, 0, 0)):
    """Contour d'une main posée, dos visible, doigts vers le haut en coordonnées locales (poignet en 0,0).
    side=1 : main droite (pouce à gauche) ; side=-1 : main gauche. a : rotation (degrés), s : échelle,
    fat : épaisseur des doigts (Porphyre > 1), bend : petit angle propre à chaque doigt (tremblement).
    Doigts effilés, jointures marquées, pouce bien détaché : c'est ce qui évite l'effet « gant »."""
    bases = (-33, -11, 11, 31)
    ws = (21, 22, 20, 17)
    angs = (-9, -2, 5, 13)
    f_ = fat
    out = [(-36 * f_, 6), (-44 * f_, -24), (-66 * f_, -40), (-92 * f_, -62), (-104 * f_, -84), (-98 * f_, -94),
           (-84 * f_, -86), (-60 * f_, -70), (-46 * f_, -84)]
    for k in range(4):
        bx, w, L = bases[k] * f_, ws[k] * f_, fl[k]
        th = math.radians(angs[k] * spread + bend[k])
        dx, dy = math.sin(th), -math.cos(th)
        nx, ny = -dy, dx
        b0 = (bx, -104)
        P = lambda f, o: (b0[0] + dx * L * f + nx * w * o, b0[1] + dy * L * f + ny * w * o)
        out += [P(0.02, -0.5), P(0.38, -0.47), P(0.45, -0.52), P(0.75, -0.42), P(0.92, -0.36), P(1.0, -0.2), P(1.03, 0), P(1.0, 0.2), P(0.92, 0.36),
                P(0.75, 0.42), P(0.45, 0.52), P(0.38, 0.47), P(0.02, 0.5)]
        if k < 3:
            out.append(((bases[k] + bases[k + 1]) / 2 * f_, -96))
    out += [(42 * f_, -88), (48 * f_, -50), (40 * f_, 6)]
    c, s_ = math.cos(math.radians(a)), math.sin(math.radians(a))
    return [(cx + (x * side * c - y * s_) * s, cy + (x * side * s_ + y * c) * s) for x, y in out]


def hand_details(p, cx, cy, s=1.0, a=0, side=1, spread=1.0, fat=1.0, fl=(85, 95, 88, 68), bend=(0, 0, 0, 0), bony=False):
    """Plis des jointures et ongles, dans le même repère que hand_pts."""
    c, s_ = math.cos(math.radians(a)), math.sin(math.radians(a))
    T = lambda x, y: (cx + (x * side * c - y * s_) * s, cy + (x * side * s_ + y * c) * s)
    bases = (-33, -11, 11, 31)
    angs = (-9, -2, 5, 13)
    ws = (21, 22, 20, 17)
    for k in range(4):
        th = math.radians(angs[k] * spread + bend[k])
        dx, dy = math.sin(th), -math.cos(th)
        nx, ny = -dy, dx
        bx, w, L = bases[k] * fat, ws[k] * fat * 0.3, fl[k]
        for f in (0.44,):
            m = (bx + dx * L * f, -104 + dy * L * f)
            p.raw(f'<path d="{sm([T(m[0] - nx * w, m[1] - ny * w), T(m[0] - dx * 3, m[1] - dy * 3), T(m[0] + nx * w, m[1] + ny * w)], False, n=4)}" fill="none" stroke="{INK}" stroke-width="{2.2 * s:.1f}" stroke-linecap="round"/>')
        tip = (bx + dx * L * 0.84, -104 + dy * L * 0.84)
        p.raw(f'<path d="{sm([T(tip[0] - nx * w * 0.8, tip[1] - ny * w * 0.8), T(tip[0] + dx * 6, tip[1] + dy * 6), T(tip[0] + nx * w * 0.8, tip[1] + ny * w * 0.8)], False, n=4)}" fill="none" stroke="{INK}" stroke-width="{1.8 * s:.1f}" stroke-linecap="round"/>')
        if bony:   # tendons sur le dos de la main
            p.line([T(bx * 0.4, -16), T(bx * 0.8, -60), T(bx, -100)], 1.8 * s, 0.5)
    p.line([T(-46 * fat, -30), T(-62 * fat, -56)], 2 * s, 0.3)     # pli du pouce


def draw_hand(p, cx, cy, s=1.0, a=0, side=1, spread=1.0, fat=1.0, fl=(85, 95, 88, 68), bend=(0, 0, 0, 0),
              shade="url(#dots2)", shade_k=0.6, lw=4.5, bony=False):
    """Une main : papier, ombre décalée (trame ou couleur), trait d'encre, plis."""
    pts = hand_pts(cx, cy, s, a, side, spread, fat, fl, bend)
    d = sm(pts, n=4)
    p.raw(f'<path d="{d}" fill="{PAPER}"/>')
    p.raw(f'<clipPath id="hc{int(cx)}{int(cy)}{side}"><path d="{d}"/></clipPath>')
    p.raw(f'<path d="{d}" fill="{shade}" transform="translate({DX * shade_k * 1.6},{DY * shade_k * 1.6})" clip-path="url(#hc{int(cx)}{int(cy)}{side})" opacity="0.85"/>')
    p.raw(f'<path d="{d}" fill="{PAPER}" transform="translate({-DX * shade_k * 2.2},{-DY * shade_k * 2.2})" clip-path="url(#hc{int(cx)}{int(cy)}{side})"/>')
    p.raw(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{lw}" stroke-linejoin="round" stroke-linecap="round"/>')
    hand_details(p, cx, cy, s, a, side, spread, fat, fl, bend, bony)


def sleeve(p, pts, w, cuff=None, cuff_w=None):
    """Manche noire en trait épais ; cuff = couleur du poignet de chemise visible au bout (RED = Raskolnikov)."""
    p.raw(f'<path d="{sm(pts, False, n=4)}" fill="none" stroke="{INK}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
    for k in range(2):
        a, b = pts[-2], pts[-1]
        f = 0.35 + k * 0.3
        cut(p, [(a[0] + (b[0] - a[0]) * (f - 0.2), a[1] + (b[1] - a[1]) * (f - 0.2) - w * 0.25), (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f + w * 0.2)], 4)
    if cuff:
        a, b = pts[-2], pts[-1]
        l = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        ux, uy = (b[0] - a[0]) / l, (b[1] - a[1]) / l
        cw = cuff_w or w * 0.8
        q = [(b[0] - uy * cw / 2, b[1] + ux * cw / 2), (b[0] + uy * cw / 2, b[1] - ux * cw / 2),
             (b[0] + uy * cw / 2 + ux * 26, b[1] - ux * cw / 2 + uy * 26), (b[0] - uy * cw / 2 + ux * 26, b[1] + ux * cw / 2 + uy * 26)]
        p.raw(f'<path d="{p.hand(q, 1, True)}" fill="{cuff}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')


# ################################################################ PLAN 19 : sous la porte cochère, il passe en courant, flou
def archway_bg():
    p = Pen(5901)
    p.raw(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
    gouge_rows(p, -20, W + 20, 20, 1080, 54, 2, 5, seg=(60, 240), holes=(40, 160))
    arc = [(540 - 292 * math.cos(math.radians(a)), 430 - 300 * math.sin(math.radians(a))) for a in range(0, 181, 12)]
    opening = [(248, 1092)] + arc + [(834, 1092)]
    d = p.hand(opening, 1.5, True)
    p.raw(f'<clipPath id="arch"><path d="{d}"/></clipPath><g clip-path="url(#arch)">')
    # au bout : la rue en plein soleil, une façade claire et ses fenêtres
    p.raw(f'<rect width="{W}" height="{H}" fill="{OCHRE}" filter="url(#spk)"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#dots2)" opacity="0.55"/>')
    p.el(p.hand([(200, 150), (900, 140), (900, 830), (200, 840)], 2, True), None, False, 0)
    for r in range(4):
        for c in range(4):
            x, y = 300 + c * 140, 220 + r * 150
            win = [(x, y), (x + 70, y - 2), (x + 72, y + 100), (x + 2, y + 102)]
            p.el(p.hand(win, 1, True), "url(#hatch2)", True, 4)
            p.line([(x + 36, y), (x + 36, y + 100)], 3, 0.6)
    p.line([(200, 842), (900, 830)], 8, 1.5)
    # pavés de la rue, au soleil
    for r in range(4):
        y = 870 + r * 56
        for c in range(-1, 9):
            x = 240 + c * 80 + (r % 2) * 40
            p.el(p.hand(ell(x, y, 34, 18, 10), 1, True), None, True, 3, base=False)
    p.raw('</g>')
    p.raw(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="22" stroke-linejoin="round"/>')
    # claveaux de la voûte, taillés en clair autour de l'arc
    for a in range(6, 180, 14):
        c_, s_ = math.cos(math.radians(a)), math.sin(math.radians(a))
        cut(p, [(540 - 316 * c_, 430 - 324 * s_), (540 - 390 * c_, 430 - 400 * s_)], 5)
    for y in range(470, 1080, 90):   # assises des piédroits
        cut(p, [(150, y), (226, y + 4)], 4)
        cut(p, [(856, y + 4), (934, y)], 4)
    # lanterne pendue sous la voûte, à gauche
    p.line([(120, -10), (124, 170)], 5, 0.6, ink=PAPER)
    lan = [(84, 170), (164, 168), (152, 290), (96, 292)]
    p.raw(f'<path d="{p.hand(ell(124, 230, 110, 110, 16), 3, True)}" fill="{OCHRE}" opacity="0.25" filter="url(#spk)"/>')
    p.el(p.hand(lan, 1, True), OCHRE, True, 5)
    p.line([(124, 170), (124, 292)], 4, 0.4)
    # balai du dvornik appuyé au piédroit droit, borne chasse-roue
    cut(p, [(990, 560), (960, 1000)], 10, OCHRE, "x")
    p.raw(f'<path d="{p.hand([(930, 990), (990, 992), (1010, 1090), (910, 1094)], 1.5, True)}" fill="url(#hatch2)" stroke="{PAPER}" stroke-width="3"/>')
    bol = [(860, 1094), (872, 1010), (900, 990), (928, 1010), (940, 1094)]
    p.el(p.hand(bol, 1, True), "url(#dots2)", True, 5)
    # sol sous la voûte (zone des sous-titres) : quelques pavés taillés, sobres
    for r in range(3):
        for c in range(6):
            x, y = 80 + c * 190 + (r % 2) * 90, 1150 + r * 70
            cut(p, [(x, y), (x + 80, y - 3)], 3)
    p.raw(grain())
    return p.svg()


def run_figure(p, x, by, ph, op=1.0, back=True):
    """Raskolnikov qui court vers la droite, en silhouette (chapeau rond, pans du manteau qui volent)."""
    legs = ([((x + 112, by - 200), (x + 92, by - 30)), ((x - 40, by - 150), (x - 160, by - 112))],
            [((x + 64, by - 170), (x + 30, by - 8)), ((x - 16, by - 210), (x - 136, by - 64))])[ph]
    arms = ([(x + 136, by - 432), (x + 176, by - 504)], [(x - 6, by - 420), (x - 64, by - 356)])
    if ph:
        arms = (arms[1], arms[0])

    def body(col, dx=0, dy=0):
        g = f'<g transform="translate({dx},{dy})" opacity="{op}">'
        h = [g]
        hip, sh = (x + 10, by - 300), (x + 62, by - 500)
        for (kn, ft) in legs:
            h.append(f'<path d="{sm([hip, kn, ft], False, n=4)}" fill="none" stroke="{col}" stroke-width="50" stroke-linecap="round" stroke-linejoin="round"/>')
            h.append(f'<path d="{poly([(ft[0] - 24, ft[1] - 16), (ft[0] + 46, ft[1] - 10), (ft[0] + 52, ft[1] + 14), (ft[0] - 24, ft[1] + 16)])}" fill="{col}"/>')
        coat = [(x + 30, by - 540), (x + 96, by - 508), (x + 84, by - 340), (x + 52, by - 236), (x - 40, by - 270),
                (x - 190, by - 214), (x - 120, by - 320), (x - 12, by - 480)]
        h.append(f'<path d="{sm(coat, n=4)}" fill="{col}"/>')
        for (el_, hd) in arms:
            h.append(f'<path d="{sm([sh, el_, hd], False, n=4)}" fill="none" stroke="{col}" stroke-width="38" stroke-linecap="round" stroke-linejoin="round"/>')
        h.append(f'<path d="{sm(ell(x + 92, by - 580, 40, 46, 12), n=3)}" fill="{col}"/>')
        h.append(f'<path d="{poly([(x + 36, by - 612), (x + 150, by - 622), (x + 152, by - 604), (x + 40, by - 596)])}" fill="{col}"/>')
        h.append(f'<path d="{sm([(x + 58, by - 610), (x + 52, by - 668), (x + 80, by - 690), (x + 124, by - 686), (x + 136, by - 616)], n=3)}" fill="{col}"/>')
        h.append('</g>')
        return "".join(h)
    if back:
        p.raw(body(OCHRE if op > 0.5 else PAPER, -14, -6).replace('<g ', '<g filter="url(#spk)" ', 1))
    p.raw(body(INK))


def runner(t, i):
    """Il traverse le cadre de gauche à droite (une seule fois) ; deux images fantômes derrière lui : le flou."""
    p = Pen(5911)
    x = -230 + 1540 * t
    ph = i % 2
    for g, op in ((2, 0.2), (1, 0.4)):
        run_figure(p, x - g * 78, 1092, 1 - ph if g == 1 else ph, op, back=False)
    run_figure(p, x, 1092, ph)
    for k in range(5):   # traits de vitesse
        y = 640 + k * 90
        p.line([(x - 300 - k * 20, y), (x - 170 - k * 10, y - 4)], 6, 0.5)
    return p.svg()


# ################################################################ PLAN 20 : dans la cour, la bourse sous la pierre
def courtyard_bg():
    p = Pen(6001)
    p.raw(paper_rect())
    # La cour se referme sur la cachette : une masse d'encre comme l'ombre du crime.
    p.raw(f'<path d="{poly([(0, 0), (310, 0), (180, 400), (0, 760)])}" fill="{INK}"/>')
    p.raw(f'<path d="{poly([(1080, 0), (850, 0), (900, 430), (1080, 700)])}" fill="{INK}"/>')
    for k in range(9):
        p.line([(20 + k * 120, 25), (220 + k * 84, 450)], 3, 1, ink=OCHRE)
    # haut (sous-titres en haut) : palissade de planches, allégée
    for k in range(13):
        x = -20 + k * 88
        pl = [(x, -20), (x + 84, -20), (x + 82, 360 + (k % 3) * 8), (x + 2, 366 + (k % 2) * 6)]
        p.raw(f'<path d="{p.hand(pl, 1.5, True)}" fill="url(#hatch2)" opacity="0.28"/>')
        p.line([(x + 84, -20), (x + 82, 362)], 3, 1.2)
    p.line([(-20, 200), (W + 20, 190)], 5, 1.5)
    # terre de la cour
    ground = [(-20, 370), (W + 20, 356), (W + 20, H + 20), (-20, H + 20)]
    p.raw(f'<path d="{p.hand(ground, 2, True)}" fill="{OCHRE}" opacity="0.42" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(ground, 2, True)}" fill="url(#dots2)" opacity="0.55"/>')
    p.line([(-20, 372), (W + 20, 358)], 6, 2)
    # Une balafre rouge traverse la terre sans figurer du sang.
    p.raw(f'<path d="{taper_d([(1020, 500), (900, 610), (830, 710), (790, 820)], 14, "end")}" fill="{RED}"/>')
    # bric-à-brac du terrain vague : planche cassée, cerceau de seau, morceaux de charbon, cailloux
    p.el(p.hand([(60, 470), (330, 430), (338, 470), (70, 510)], 1, True), "url(#hatch2)", True, 4)
    p.line([(250, 446), (270, 490)], 3, 0.6)
    p.el(p.hand(ell(940, 480, 90, 26, 16), 1.5, True), None, True, 6, base=False)
    for k in range(26):
        x, y = p.R.uniform(30, 1050), p.R.uniform(420, 1300)
        if 150 < x < 1000 and 560 < y < 1100:
            continue
        r = p.R.uniform(6, 18)
        col = INK if k % 3 == 0 else PAPER
        p.raw(f'<path d="{p.hand(ell(x, y, r, r * 0.7, 7), 1.5, True)}" fill="{col}" stroke="{INK}" stroke-width="3"/>')
    p.raw(grain())
    return p.svg()


STONE = [(180, 860), (214, 716), (320, 620), (500, 588), (664, 608), (764, 680), (792, 780), (762, 878), (560, 920), (300, 912)]


def hide_loot(t):
    """Une main gauche soulève le bord droit de la pierre ; la droite arrive du bas avec la bourse et la glisse dans le
    trou ; elle repart, la pierre retombe, la main gauche repart à son tour."""
    p = Pen(6011)
    push = ease(min(1.0, t / 0.36))
    push_out = ease(max(0.0, min(1.0, (t - 0.38) / 0.12)))
    lift = 1.0 - ease(max(0.0, min(1.0, (t - 0.5) / 0.08)))
    lift_out = ease(max(0.0, min(1.0, (t - 0.58) / 0.12)))
    ang = -11 * lift
    # le trou sombre sous la pierre, et la bourse qui y entre
    if lift > 0.02:
        p.raw(f'<path d="{p.hand(ell(590, 904, 200, 24 + 70 * lift, 16), 1.5, True)}" fill="{INK}"/>')
    bx, by = 900 - 320 * push, 1010 - 128 * push
    purse = [(bx - 60, by + 30), (bx - 52, by - 24), (bx - 14, by - 44), (bx + 30, by - 40), (bx + 60, by - 6), (bx + 52, by + 36), (bx, by + 50)]
    if lift < 0.4:
        purse = []
    if purse:
        p.el(p.hand(purse, 1, True), OCHRE, True, 6)
        p.raw(f'<path d="{p.hand(purse, 1, True)}" fill="url(#dots2)" opacity="0.5"/>')
        p.raw(f'<path d="{sm([(bx - 24, by - 40), (bx - 6, by - 70), (bx + 18, by - 50), (bx + 4, by - 38)], False, n=3)}" fill="none" stroke="{RED}" stroke-width="7" stroke-linecap="round"/>')
        p.line([(bx - 40, by - 4), (bx + 40, by - 10)], 3, 0.8)
    # la pierre et la main qui la tient, dans le même repère (elles basculent ensemble)
    p.raw(f'<g transform="rotate({ang:.2f} 190 900)">')
    p.el(p.hand(STONE, 2, True), "url(#hatch2)", True, 8)
    topf = [(230, 740), (330, 646), (500, 614), (660, 634), (752, 700), (600, 720), (400, 744)]
    p.raw(f'<path d="{sm(topf, n=4)}" fill="{OCHRE}" opacity="0.75" filter="url(#spk)"/>')
    p.line([(220, 760), (420, 770), (620, 744), (780, 750)], 4, 2)
    for k in range(46):
        x, y = p.R.uniform(230, 760), p.R.uniform(640, 890)
        p.raw(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{p.R.uniform(2, 5.5):.1f}" fill="{INK}" opacity="0.75"/>')
    p.line([(420, 780), (452, 840), (440, 900)], 3.5, 1.5)
    p.line([(640, 770), (612, 850)], 3, 1)
    p.raw(f'<path d="{taper_d([(468, 615), (500, 696), (478, 774), (522, 846)], 12, "mid")}" fill="{RED}"/>')
    if lift_out < 1:
        ox = 420 * lift_out
        sleeve(p, [(W + 160 + ox, 520), (980 + ox, 620), (864 + ox, 700)], 120, RED, 96)
        draw_hand(p, 860 + ox, 706, 1.3, -118, side=-1, spread=0.7, fl=(80, 88, 82, 64), bend=(30, 26, 22, 18), bony=True)
    p.raw('</g>')
    # la main droite, qui pousse la bourse depuis le bas
    if push_out < 1:
        wx, wy = bx + 130, by + 170 + 560 * push_out
        sleeve(p, [(wx + 260, H + 160), (wx + 120, wy + 160), (wx + 10, wy + 20)], 116, RED, 92)
        draw_hand(p, wx, wy + 10, 1.3, -48, side=1, spread=0.6, fl=(80, 88, 82, 64), bend=(10, 8, 6, 4), bony=True)
    return p.svg()


def grass_grow(t):
    """Après le départ des mains, l'herbe pousse autour de la pierre ; une petite fleur ocre s'ouvre à la fin."""
    p = Pen(6021)
    g = max(0.0, min(1.0, (t - 0.7) / 0.28))
    blades = []
    for k in range(70):
        u = p.R.uniform(0, 1)
        x = 160 + u * 660
        y = 890 + 24 * math.sin(u * math.pi) + p.R.uniform(-6, 34)
        blades.append((x, y, p.R.uniform(40, 120), p.R.uniform(-0.4, 0.4), k % 4 == 0))
    if g <= 0:
        p.raw(f'<rect width="1" height="1" fill="none"/>')
        return p.svg()
    for (x, y, h, lean, ochre) in blades:
        hh = h * g
        pts = [(x, y), (x + lean * hh * 0.4, y - hh * 0.55), (x + lean * hh, y - hh)]
        p.raw(f'<path d="{taper_d(pts, max(4, hh * 0.14), "start")}" fill="{OCHRE if ochre else INK}"/>')
    if g > 0.75:   # le pissenlit
        f = (g - 0.75) / 0.25
        fx, fy = 820, 850
        p.line([(fx, 910), (fx + 6, 868), (fx, fy)], 4, 0.4)
        for a in range(0, 360, 30):
            r = 26 * f
            p.raw(f'<path d="{taper_d([(fx, fy), (fx + math.cos(math.radians(a)) * r, fy + math.sin(math.radians(a)) * r)], 9 * f + 1, "end")}" fill="{OCHRE}" stroke="{INK}" stroke-width="1.5"/>')
        p.raw(f'<circle cx="{fx}" cy="{fy}" r="{6 * f + 1:.1f}" fill="{INK}"/>')
    return p.svg()


# ################################################################ PLAN 21 : la fièvre, le réduit qui ondule, le visage presque tout noir
PROF = [(-6, -120), (-60, -104), (-92, -60), (-100, -20), (-112, 10), (-100, 22), (-104, 44), (-96, 58), (-100, 72),
        (-86, 92), (-60, 100), (-40, 128), (10, 132), (60, 100), (96, 40), (104, -30), (80, -90), (40, -120)]   # = raskol_profile


def fever_bg(i):
    """Le réduit (variante des plans 5 et 1) : le papier peint ondule (la phase change à chaque image), plafond qui
    écrase, cadre penché."""
    p = Pen(6101)
    ph = i * 2 * math.pi / 5
    p.raw(f'<g transform="rotate(-5 540 680) scale(1.1) translate(-50 -60)">')
    p.raw(f'<rect x="-100" y="-100" width="{W + 200}" height="{H + 200}" fill="{PAPER}"/>')
    x, k = -80, 0
    while x < W + 120:
        w = 34
        wave = lambda y, xx: xx + 22 * math.sin(y / 85 + ph + xx / 160)
        if k % 2 == 0:
            ys = list(range(-100, H + 140, 40))
            pts = [(wave(y, x), y) for y in ys] + [(wave(y, x + w), y) for y in reversed(ys)]
            p.raw(f'<path d="{poly(pts)}" fill="{OCHRE}" opacity="0.4" filter="url(#spk)"/>')
        else:
            for y in range(-60 + (k * 23) % 60, H + 100, 92):
                cx_ = wave(y, x + w / 2)
                lz = [(cx_, y - 12), (cx_ + 7, y), (cx_, y + 12), (cx_ - 7, y)]
                p.raw(f'<path d="{poly(lz)}" fill="none" stroke="{INK}" stroke-width="2" opacity="0.7"/>')
        x += w
        k += 1
    peel(p, 760, 300, 150, 170, -1)
    peel(p, 120, 520, 110, 130, 1)
    # plafond très bas qui descend en diagonale, presque noir
    slope = [(-100, -100), (W + 200, -100), (W + 200, 120), (-100, 470)]
    p.raw(f'<path d="{p.hand(slope, 2, True)}" fill="{INK}"/>')
    gouge_rows(p, -100, W + 200, -60, 300, 40, 2, 4, seg=(60, 200), holes=(30, 140))
    p.line([(-100, 470), (W + 200, 120)], 10, 2, ink=OCHRE)
    # le divan, vu de plus près que plan 5
    back_ = [(-100, 640), (W + 200, 560), (W + 200, 930), (-100, 980)]
    under(p, p.hand(back_, 2, True), OCHRE, 7, 0.8)
    for kk in range(6):
        p.line([(40 + kk * 200, 640 - kk * 14), (50 + kk * 200, 930 - kk * 10)], 3, 2)
    seat = [(-100, 960), (W + 200, 910), (W + 200, 1080), (-100, 1120)]
    p.el(p.hand(seat, 2, True), "url(#hatch2)", True, 6)
    # plancher (zone des sous-titres)
    p.raw(f'<path d="{p.hand([(-100, 1110), (W + 200, 1070), (W + 200, H + 200), (-100, H + 200)], 2, True)}" fill="{PAPER}"/>')
    for kk in range(4):
        p.line([(-90, 1170 + kk * 60), (W + 190, 1130 + kk * 62)], 2.4, 2.5, dash="80 30")
    p.raw('</g>')
    # Le rouge contamine la pièce tandis que le plafond noir écrase le personnage.
    pulse = [0, 12, 4, 17, 7][i % 5]
    p.raw(f'<path d="{poly([(760, 0), (820 + pulse, 0), (650 + pulse, 560), (608, 780), (584, 780)])}" fill="{RED}" opacity="0.86"/>')
    p.raw(f'<path d="{poly([(0, 0), (1080, 0), (1080, 100), (0, 465)])}" fill="{INK}" opacity="0.82"/>')
    for k in range(6):
        p.line([(80 + k * 170, 72), (24 + k * 170, 400 - k * 38)], 4, 1, ink=OCHRE)
    p.raw(grain())
    return p.svg()


def curled(i):
    """Assis au bord du divan, voûté, le manteau jeté sur les épaules comme une couverture, il serre ses genoux et
    grelotte. Tête baissée de profil, presque toute dans le noir : un liseré ocre sur le front, le nez, la bouche,
    l'éclat de l'œil, des gouttes de sueur (boucle)."""
    p = Pen(6111)
    jx, jy = [(0, 0), (3, -2), (-2, 2), (2, 1), (-3, -1)][i % 5]
    p.raw(f'<g transform="translate({jx} {jy}) rotate(-5 540 680)">')
    # jambes : cuisses vers l'avant (à gauche), tibias qui descendent, bottes au sol
    p.raw(f'<path d="{sm([(640, 950), (500, 930), (420, 900)], False, n=4)}" fill="none" stroke="{INK}" stroke-width="96" stroke-linecap="round"/>')
    p.raw(f'<path d="{sm([(420, 900), (410, 1040), (400, 1150)], False, n=4)}" fill="none" stroke="{INK}" stroke-width="70" stroke-linecap="round"/>')
    boot = [(330, 1140), (420, 1132), (430, 1190), (320, 1196)]
    p.raw(f'<path d="{p.hand(boot, 0.8, True)}" fill="{INK}" stroke="{PAPER}" stroke-width="3"/>')
    cut(p, [(470, 900), (600, 920)], 4)
    # dos rond sous le manteau-couverture, qui tombe des épaules jusqu'au divan
    coat = [(470, 600), (560, 560), (660, 600), (720, 720), (760, 880), (780, 1010), (600, 1010), (560, 930), (460, 860), (420, 760), (430, 660)]
    p.raw(f'<path d="{p.hand(coat, 1.5, True)}" fill="{INK}"/>')
    for (a_, b_) in (((600, 600), (700, 990)), ((560, 620), (620, 980)), ((680, 680), (750, 990))):
        cut(p, [a_, ((a_[0] + b_[0]) / 2 + 12, (a_[1] + b_[1]) / 2), b_], 5)
    cut(p, [(470, 620), (560, 574), (650, 610)], 4, OCHRE)
    # les mains serrées sur le genou, qui sortent du manteau
    fist = [(380, 830), (460, 816), (490, 856), (480, 910), (400, 916), (372, 876)]
    p.el(p.hand(fist, 0.8, True), "url(#dots2)", True, 5)
    for k in range(3):
        p.line([(398 + k * 22, 836 - k * 4), (404 + k * 22, 878 - k * 3)], 2.6, 0.6)
    p.line([(384, 888), (430, 880), (460, 894)], 2.6, 0.6)
    # tête baissée : le profil de l'épisode, puis noyé dans le noir
    x, y, s, a = 440, 510, 1.2, -24
    raskol_profile(p, x, y, s, a)
    p.raw(f'<g transform="translate({x} {y}) rotate({a}) scale({s})">')
    p.raw(f'<clipPath id="fv"><path d="{sm(PROF, n=4)}"/></clipPath><g clip-path="url(#fv)">')
    dark = [(-40, -140), (200, -140), (200, 200), (-50, 200), (-56, 110), (-44, 40), (-40, -20), (-36, -80)]
    p.raw(f'<path d="{sm(dark, n=4)}" fill="{INK}"/>')
    p.raw(f'<path d="{taper_d([(-36, -100), (-40, -20), (-46, 60), (-52, 130)], 10, "mid")}" fill="{OCHRE}"/>')
    p.raw('</g>')
    for (dx, dy) in ((-30, -86), (-12, -64), (10, -96)):   # gouttes de sueur, taillées en clair
        p.raw(f'<path d="{sm([(dx, dy - 10), (dx + 5, dy + 4), (dx, dy + 9), (dx - 5, dy + 4)], n=3)}" fill="{PAPER}"/>')
    p.raw('</g>')
    p.raw('</g>')
    # frissons
    sh = [((800, 640), (850, 610)), ((820, 780), (880, 778)), ((330, 480), (290, 440)), ((300, 760), (250, 740))]
    motion_lines(p, sh[:3 + i % 2], 6)
    return p.svg()


# ################################################################ PLAN 22 : le bureau du juge Porphyre
def office_bg():
    p = Pen(6201)
    p.raw(paper_rect())
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#hatch2)" opacity="0.25"/>')
    p.raw(f'<path d="{poly([(620, 0), (1080, 0), (1080, 630), (820, 560)])}" fill="{INK}"/>')
    p.raw(f'<path d="{poly([(690, 0), (710, 0), (750, 650), (730, 650)])}" fill="{RED}"/>')
    # armoire à dossiers de bois jaune poli, à gauche
    cab = [(-20, 40), (300, 50), (310, 620), (-20, 630)]
    under(p, p.hand(cab, 1.5, True), OCHRE, 7, 0.8)
    for r in range(4):
        y = 90 + r * 130
        p.line([(0, y + 110), (300, y + 114)], 5, 1)
        for c in range(5):
            x = 20 + c * 54
            f_ = [(x, y), (x + 44, y + 2), (x + 46, y + 106), (x + 2, y + 104)]
            p.el(p.hand(f_, 0.8, True), "url(#hatch2)" if (r + c) % 2 else None, True, 3.5)
            p.line([(x + 6, y + 50), (x + 40, y + 52)], 2.2, 0.5)
    # la cloison et sa porte fermée : quelqu'un attend derrière (le juge garde sa « surprise »)
    p.line([(700, -20), (706, 640)], 7, 1.5)
    door = [(760, 90), (1000, 96), (996, 620), (764, 616)]
    p.el(p.hand(door, 1.5, True), "url(#hatch2)", True, 6)
    for (a, b) in (((790, 130), (970, 134)), ((790, 360), (970, 364))):
        p.el(p.hand([a, b, (b[0], b[1] + 200), (a[0], a[1] + 196)], 1, True), None, True, 3.5, base=False)
    p.raw(f'<path d="{p.hand([(992, 96), (1012, 100), (1008, 620), (990, 618)], 0.8, True)}" fill="{INK}"/>')
    p.raw(f'<circle cx="790" cy="380" r="9" fill="{OCHRE}" stroke="{INK}" stroke-width="3"/>')
    # le bureau : plateau de bois jaune poli, vu en plongée
    top = [(-20, 640), (W + 20, 610), (W + 20, 820), (-20, 850)]
    under(p, p.hand(top, 2, True), OCHRE, 8, 0.9)
    for k in range(5):
        p.line([(40 + k * 220, 660 - k * 6), (180 + k * 220, 800 - k * 6)], 2, 2, dash="60 40")
    # papiers, encrier, cendrier plein, le verre de thé
    p.el(p.hand(rot([(120, 690), (330, 680), (340, 800), (126, 810)], 230, 745, -6), 1, True), None, True, 4)
    for k in range(5):
        p.line([(146, 706 + k * 18), (300, 698 + k * 18)], 2, 1.5)
    p.el(p.hand(ell(400, 760, 34, 14, 12), 1, True), INK, True, 4)
    p.el(p.hand(ell(920, 760, 70, 26, 14), 1, True), "url(#dots2)", True, 5)
    for k in range(5):
        x = 890 + k * 14
        p.raw(f'<path d="{taper_d([(x, 756), (x + 8 + k * 2, 740)], 7, "x")}" fill="{PAPER}" stroke="{INK}" stroke-width="2"/>')
    # face du bureau (zone des sous-titres : sobre)
    front = [(-20, 850), (W + 20, 820), (W + 20, 1160), (-20, 1180)]
    p.raw(f'<path d="{p.hand(front, 2, True)}" fill="{OCHRE}" opacity="0.55" filter="url(#spk)"/>')
    p.line([(-20, 852), (W + 20, 822)], 10, 1.5)
    p.raw(f'<path d="{p.hand([(-20, 1180), (W + 20, 1160), (W + 20, H + 20), (-20, H + 20)], 2, True)}" fill="{PAPER}"/>')
    for k in range(3):
        p.line([(-10, 1220 + k * 50), (W + 10, 1206 + k * 52)], 2.4, 2.5, dash="90 30")
    # la chaise vide, de notre côté, dossier tourné vers nous
    ch = [(110, 700), (420, 706), (414, 1010), (116, 1010)]
    p.raw(f'<path d="{p.hand([(150, 1010), (156, 1250)], 2, False)}" fill="none" stroke="{INK}" stroke-width="18" stroke-linecap="round"/>')
    p.raw(f'<path d="{p.hand([(384, 1010), (378, 1250)], 2, False)}" fill="none" stroke="{INK}" stroke-width="18" stroke-linecap="round"/>')
    p.raw(f'<path d="{p.hand(ch, 1.5, True)}" fill="none" stroke="{INK}" stroke-width="20" stroke-linejoin="round"/>')
    for k in range(3):
        p.raw(f'<path d="{p.hand([(186 + k * 80, 716), (190 + k * 80, 1000)], 1.5)}" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>')
    p.raw(f'<path d="{p.hand([(100, 990), (430, 994), (436, 1030), (96, 1030)], 1, True)}" fill="{OCHRE}" stroke="{INK}" stroke-width="6"/>')
    # La ligne de l'interrogatoire coupe le bureau et converge vers la chaise vide.
    p.raw(f'<path d="{poly([(1060, 837), (1080, 837), (1080, 1120), (250, 1050), (250, 1034)])}" fill="{INK}"/>')
    p.raw(f'<path d="{taper_d([(1080, 850), (750, 900), (430, 972), (280, 1030)], 17, "end")}" fill="{RED}"/>')
    p.raw(grain())
    return p.svg()


def porphyre(i):
    """Porphyre derrière son bureau, coupé au menton : gros ventre sous le gilet, mains potelées ; la droite tient la
    cigarette, la gauche tapote le bureau (un doigt se lève, boucle)."""
    p = Pen(6211)
    body = [(420, -30), (1000, -30), (1060, 200), (1070, 470), (1040, 640), (420, 650), (430, 300)]
    p.raw(f'<path d="{p.hand(body, 1.5, True)}" fill="{INK}"/>')
    # gilet clair bombé et ses boutons
    vest = [(610, -30), (830, -30), (900, 250), (880, 520), (740, 640), (590, 620), (560, 300)]
    p.el(p.hand(vest, 1.2, True), "url(#dots2)", True, 5)
    p.raw(f'<path d="{sm([(600, 330), (720, 300), (880, 330), (870, 480), (600, 470)], n=4)}" fill="{OCHRE}" opacity="0.5" filter="url(#spk)"/>')
    for k in range(6):
        y = 60 + k * 90
        p.raw(f'<circle cx="{720 + int(30 * math.sin(k / 2))}" cy="{y}" r="11" fill="{OCHRE}" stroke="{INK}" stroke-width="3.5"/>')
    p.line([(640, 380), (700, 420), (780, 410)], 4, 0.6, ink=OCHRE)        # chaîne de montre
    for (a, b) in (((480, 100), (500, 560)), ((990, 120), (1010, 540))):
        cut(p, [a, ((a[0] + b[0]) / 2 + 8, (a[1] + b[1]) / 2), b], 4)
    # avant-bras posés sur le bureau
    sleeve(p, [(470, 300), (436, 520), (470, 640)], 130)
    sleeve(p, [(1030, 300), (1030, 520), (900, 640)], 130)
    # main gauche (côté droit de l'image) : un doigt qui tapote
    lift = [0, 14, 0, 6][i % 4]
    draw_hand(p, 900, 630, 0.95, 168, side=1, spread=0.5, fat=1.35, fl=(66, 72, 68, 54), bend=(0, 0, 0, -lift * 1.4))
    if lift:
        motion_lines(p, [((960, 790), (980, 820)), ((930, 806), (934, 840))], 4)
    p.raw(f'<circle cx="{948}" cy="{742}" r="9" fill="{OCHRE}" stroke="{INK}" stroke-width="3"/>')   # chevalière
    # main droite (côté gauche) avec la cigarette, pointée vers la chaise vide
    draw_hand(p, 470, 630, 0.95, 196, side=-1, spread=0.9, fat=1.35, fl=(66, 72, 68, 54), bend=(-6, 4, 0, 0))
    cig = [(500, 744), (340, 790)]
    p.raw(f'<path d="{taper_d(cig, 18, "x")}" fill="{PAPER}" stroke="{INK}" stroke-width="3.5"/>')
    p.raw(f'<path d="{taper_d([(370, 782), (340, 790)], 18, "x")}" fill="{INK}"/>')
    p.raw(f'<circle cx="338" cy="790" r="8" fill="{RED}"/>')
    return p.svg()


def smoke(i, x0, y0, n=3, h=460, k_=1.0):
    """Volutes de fumée de cigarette qui montent (boucle : phase par image)."""
    p = Pen(6221 + i)
    ph = i * 1.3
    for j in range(n):
        pts = [(x0 + 40 * math.sin(ph + j + y / 70) * (1 - y / h) * k_ + j * 14, y0 - y) for y in range(0, h, 30)]
        p.raw(f'<path d="{sm(pts, False, n=4)}" fill="none" stroke="{INK}" stroke-width="{5 - j}" stroke-linecap="round" opacity="0.55"/>')
    return p.svg()


# ################################################################ PLAN 23 : c'est lui qui se fend, pas le verre
def interrogation_bg():
    """Le bureau de Porphyre, du côté du juge : mur jaune administratif, armoire à dossiers, fumée qui stagne."""
    p = Pen(6301)
    p.raw(paper_rect())
    p.raw(f'<rect width="{W}" height="{H}" fill="{OCHRE}" opacity="0.5" filter="url(#spk)"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#dots2)" opacity="0.4"/>')
    p.raw(f'<path d="{poly([(0, 0), (570, 0), (565, 1050), (0, 1190)])}" fill="{INK}"/>')
    p.raw(f'<path d="{poly([(565, 0), (590, 0), (576, 1120), (552, 1120)])}" fill="{RED}"/>')
    # dossiers ficelés sur des rayonnages, à droite, coupés par le cadre
    for r in range(5):
        y = 60 + r * 150
        p.line([(800, y + 130), (W + 20, y + 126)], 6, 1)
        for c in range(5):
            x = 820 + c * 54
            f_ = [(x, y), (x + 46, y + 2), (x + 48, y + 126), (x + 2, y + 124)]
            p.el(p.hand(f_, 0.8, True), "url(#hatch2)" if (r + c) % 2 else None, True, 3.5)
            p.line([(x + 4, y + 60), (x + 44, y + 64)], 2.2, 0.5)
    # pendule administrative en haut à gauche, coupée
    p.el(p.hand(ell(90, 120, 120, 120, 18), 2, True), None, True, 7)
    p.line([(90, 120), (120, 60)], 6, 0.4)
    p.line([(90, 120), (150, 140)], 5, 0.4)
    # bas (zone des sous-titres) : le rebord du bureau, sobre
    p.raw(f'<path d="{p.hand([(-20, 1140), (W + 20, 1120), (W + 20, H + 20), (-20, H + 20)], 2, True)}" fill="{OCHRE}" filter="url(#spk)"/>')
    p.line([(-20, 1140), (W + 20, 1120)], 10, 1.5)
    p.raw(grain())
    return p.svg()


# fêlures : chacune part de la coupure ombre/lumière et s'étend dans la moitié éclairée du visage
CRACKS = [[(560, 470), (530, 500), (512, 470), (470, 448), (430, 456), (396, 430)],
          [(556, 600), (520, 610), (500, 650), (460, 660), (420, 640), (392, 668)],
          [(552, 700), (530, 740), (500, 750), (480, 790), (450, 780)],
          [(562, 400), (540, 380), (500, 390)],
          [(548, 760), (510, 770)]]


def cracking(t):
    """Raskolnikov de face (variante du plan 1, ici dans le bureau du juge) : la moitié noire avance un peu, et la
    coupure se fend comme une porcelaine, des fêlures qui gagnent la moitié éclairée (une fois)."""
    p = Pen(6311)
    raskol_head(p, cut_x=570 - 20 * ease(t), gaze="side")
    u = ease(min(1.0, t / 0.9))
    p.raw(f'<clipPath id="fc"><path d="{sm(FACE, n=4)}"/></clipPath><g clip-path="url(#fc)">')
    for j, cr in enumerate(CRACKS):
        start = j * 0.12
        g = max(0.0, min(1.0, (u - start) / (1 - start)))
        if g <= 0:
            continue
        L = g * (len(cr) - 1)
        k = int(L)
        pts = cr[:k + 1]
        if k < len(cr) - 1:
            f = L - k
            a, b = cr[k], cr[k + 1]
            pts = pts + [(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)]
        if len(pts) > 1:
            p.raw(f'<path d="{poly([(x + 3, y + 3) for x, y in pts], False)}" fill="none" stroke="{RED}" stroke-width="9" stroke-linejoin="round"/>')
            p.raw(f'<path d="{poly(pts, False)}" fill="none" stroke="{INK}" stroke-width="{8 - j:.1f}" stroke-linejoin="round" stroke-linecap="round"/>')
    p.raw('</g>')
    if 0.08 < t < 0.92:   # le petit bruit sec de la fêlure, au bout de la plus longue
        motion_lines(p, [((400, 430), (370, 410)), ((396, 470), (362, 474))], 4)
    return p.svg()


def judge_hand(t):
    """Au premier plan à gauche, la main potelée de Porphyre et sa cigarette ; elle bat la mesure pendant qu'il parle."""
    p = Pen(6321)
    dy = 10 * math.sin(t * math.pi * 5)
    sleeve(p, [(-200, 1000 + dy), (-40, 900 + dy), (90, 840 + dy)], 150)
    draw_hand(p, 100, 836 + dy, 1.1, 96, side=1, spread=0.25, fat=1.35, fl=(60, 66, 62, 50), bend=(4, 6, 10, 14))
    cig = [(200, 790 + dy), (330, 700 + dy)]
    p.raw(f'<path d="{taper_d(cig, 18, "x")}" fill="{PAPER}" stroke="{INK}" stroke-width="3.5"/>')
    p.raw(f'<path d="{taper_d([(306, 712 + dy), (330, 700 + dy)], 18, "x")}" fill="{INK}"/>')
    p.raw(f'<circle cx="332" cy="{699 + dy:.0f}" r="8" fill="{RED}"/>')
    return p.svg()


def drift_smoke(t):
    """La fumée de sa cigarette monte et vient s'enrouler devant le visage (une fois)."""
    p = Pen(6331)
    for j in range(3):
        pts = []
        for k in range(16):
            y = 690 - k * 34
            x = 340 + k * 20 * (0.4 + t) + 50 * math.sin(k / 2.2 + t * 4 + j) + j * 16
            pts.append((x, y))
        p.raw(f'<path d="{sm(pts, False, n=4)}" fill="none" stroke="{PAPER}" stroke-width="{9 - j * 2}" stroke-linecap="round" opacity="0.7"/>')
        p.raw(f'<path d="{sm([(x + 4, y + 6) for x, y in pts], False, n=4)}" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linecap="round" opacity="0.5"/>')
    return p.svg()


# ################################################################ PLAN 24 : la chambre de Sonia, en angle bizarre
def sonia_room_bg():
    p = Pen(6401)
    p.raw(paper_rect())
    # Deux pans qui se rejoignent près du livre : l'ombre de Rodion, la lumière de Sonia.
    p.raw(f'<path d="{poly([(0, 0), (280, 0), (360, 770), (0, 1090)])}" fill="{INK}"/>')
    p.raw(f'<path d="{poly([(830, 0), (1080, 0), (1080, 940), (890, 780)])}" fill="{INK}"/>')
    p.raw(f'<path d="{taper_d([(884, 0), (782, 420), (696, 860)], 20, "end")}" fill="{RED}"/>')
    # mur du fond, papier peint jaunâtre, usé, taché
    back = [(300, 210), (W + 20, 120), (W + 20, 1000), (300, 900)]
    p.raw(f'<path d="{p.hand(back, 1.5, True)}" fill="{OCHRE}" opacity="0.3" filter="url(#spk)"/>')
    for k in range(9):
        x = 340 + k * 86
        p.line([(x, 210 - k * 10 + 6), (x + 4, 900 + k * 11 - 6)], 3, 1.5)
        for y in range(260 - k * 8, 880, 80):
            p.raw(f'<circle cx="{x + 43}" cy="{y + (k % 2) * 40}" r="4" fill="{INK}" opacity="0.6"/>')
    for (cx, cy, r) in ((520, 330, 70), (930, 760, 90)):
        p.raw(f'<path d="{p.hand(ell(cx, cy, r, r * 0.8, 12), 4, True)}" fill="url(#dots2)" opacity="0.8"/>')
    # le mur de gauche fuit en angle aigu : l'angle bizarre de la pièce
    left = [(-20, -20), (300, 210), (300, 900), (-20, 1260)]
    p.raw(f'<path d="{p.hand(left, 1.5, True)}" fill="{OCHRE}" opacity="0.62" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(left, 1.5, True)}" fill="url(#hatch2)" opacity="0.5"/>')
    p.line([(300, 210), (304, 900)], 9, 1.5)
    # plafond bas en pente
    ceil = [(-20, -20), (W + 20, -20), (W + 20, 120), (300, 210)]
    p.el(p.hand(ceil, 1.5, True), "url(#hatch2)", True, 7)
    # la porte de la chambre voisine, entrebâillée sur le noir
    door = [(840, 260), (1000, 238), (1000, 900), (840, 880)]
    p.el(p.hand(door, 1.2, True), "url(#hatch2)", True, 6)
    p.raw(f'<path d="{p.hand([(1000, 238), (1040, 234), (1040, 904), (1000, 900)], 0.8, True)}" fill="{INK}"/>')
    # la commode, une cruche
    com = [(560, 600), (790, 590), (796, 900), (560, 900)]
    p.el(p.hand(com, 1.2, True), OCHRE, True, 6)
    for k in range(3):
        y = 650 + k * 80
        p.line([(580, y), (776, y - 4)], 3.5, 1)
        p.raw(f'<circle cx="678" cy="{y + 34}" r="7" fill="{INK}"/>')
    jug = [(640, 590), (630, 520), (650, 480), (690, 480), (704, 520), (700, 590)]
    p.el(p.hand(jug, 0.8, True), "url(#dots2)", True, 4)
    # plancher qui monte de travers
    floor_ = [(-20, 1260), (300, 900), (W + 20, 1000), (W + 20, H + 20), (-20, H + 20)]
    p.raw(f'<path d="{p.hand(floor_, 1.5, True)}" fill="{PAPER}"/>')
    for k in range(5):
        p.line([(300 - k * 70, 900 + k * 80), (W + 20, 1000 + k * 76)], 2.4, 2, dash="80 30")
    p.line([(-20, 1260), (300, 900), (W + 20, 1000)], 8, 1.5)
    # la table entre eux : la Bible ouverte, le bout de chandelle dans son bougeoir tordu
    tb = [(380, 900), (700, 890), (720, 940), (370, 954)]
    p.el(p.hand(tb, 1, True), OCHRE, True, 6)
    for x0 in (400, 690):
        p.line([(x0, 950), (x0 + 4, 1180)], 14, 1)
    book = [(430, 902), (520, 870), (600, 894), (600, 912), (520, 896), (430, 920)]
    p.el(p.hand(book, 0.8, True), None, True, 4)
    p.line([(520, 872), (520, 898)], 3, 0.3)
    p.raw(f'<path d="{taper_d([(520, 872), (520, 895)], 7, "x")}" fill="{RED}"/>')
    for k in range(3):
        p.line([(446, 902 - k * 8), (506, 880 - k * 8)], 1.6, 0.4)
        p.line([(534, 880 - k * 6 + 6), (586, 894 - k * 6)], 1.6, 0.4)
    stk = [(636, 896), (650, 860), (640, 830), (652, 800)]
    p.line(stk, 8, 0.6)
    p.el(p.hand([(640, 800), (664, 800), (662, 770), (642, 770)], 0.6, True), None, True, 4)
    # Le pan noir sépare encore les deux personnages ; la Bible marque la jonction.
    p.raw(f'<path d="{poly([(1000, 120), (1080, 120), (1080, 1000), (1040, 1000), (924, 760)])}" fill="{INK}"/>')
    p.raw(f'<path d="{taper_d([(300, 210), (304, 500), (300, 900), (520, 890)], 13, "mid")}" fill="{RED}"/>')
    p.raw(grain())
    return p.svg()


def candle_flame(i, x=652, y=766, k_=1.0):
    p = Pen(6421)
    f = [1.0, 1.12, 0.92, 1.06, 0.96][i % 5]
    lean = [0, 4, -3, 2, -2][i % 5]
    for r, op in ((180, 0.18), (110, 0.28)):
        p.raw(f'<path d="{p.hand(ell(x, y - 30, r * k_, r * k_ * 0.9, 14), 2, True)}" fill="{OCHRE}" opacity="{op}" filter="url(#spk)"/>')
    fl = [(x - 10 * k_, y), (x + lean * k_, y - 56 * f * k_), (x + 10 * k_, y)]
    p.raw(f'<path d="{sm(fl, n=4)}" fill="{PAPER}" stroke="{INK}" stroke-width="3"/>')
    p.raw(f'<path d="{sm([(x - 4 * k_, y), (x + lean * 0.5 * k_, y - 24 * f * k_), (x + 4 * k_, y)], n=3)}" fill="{OCHRE}"/>')
    return p.svg()


def sonia_profile(p, x, y, s=1.0):
    """Sonia de profil, tournée vers la droite : petit visage pâle, nez court, cheveux blond pâle tirés en chignon bas,
    regard baissé. Dessinée pour ce livre seulement."""
    p.raw(f'<g transform="translate({x} {y}) scale({s})">')
    hair_back = [(20, -118), (-40, -116), (-86, -80), (-100, -20), (-92, 40), (-60, 80), (-20, 70)]
    face = [(24, -118), (64, -100), (84, -62), (84, -36), (90, -16), (104, 10), (90, 18), (94, 34), (86, 42), (90, 54),
            (80, 70), (64, 92), (36, 104), (0, 100), (-30, 70), (-50, 20), (-40, -60), (-10, -112)]
    p.raw(f'<path d="{p.hand(face, 0.5, True)}" fill="{PAPER}"/>')
    p.raw(f'<path d="{sm([(30, 30), (60, 46), (58, 80), (30, 84)], n=3)}" fill="url(#dots2)" opacity="0.6"/>')     # joue, à peine
    p.el(p.hand(face, 0.5, True), None, True, 4.5, base=False)
    # cheveux blond pâle : ocre, raie sur le dessus, mèche qui s'échappe
    hair = [(36, -122), (70, -104), (60, -96), (20, -100), (-10, -80), (-20, -30), (-34, 40), (-60, 80), (-96, 40), (-104, -30), (-80, -96), (-30, -128)]
    p.raw(f'<path d="{p.hand(hair, 0.6, True)}" fill="{OCHRE}" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(hair, 0.6, True)}" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
    for k in range(5):
        p.line([(-90 + k * 10, -70 + k * 6), (-40 + k * 8, -110 + k * 8)], 2, 0.6)
    bun = ell(-96, 64, 34, 30, 12)
    p.el(p.hand(bun, 0.8, True), OCHRE, True, 4)
    p.line([(40, -100), (56, -40), (50, 0)], 2.4, 0.6, ink=OCHRE)                                          # mèche
    # oreille
    p.el(p.hand([(-20, -12), (-4, -14), (2, 20), (-16, 26)], 0.5, True), None, True, 3.5)
    # œil baissé : paupière lourde, cils, prunelle à peine visible
    p.raw(f'<path d="{sm([(46, -30), (64, -36), (78, -28), (62, -22)], n=3)}" fill="{WHITE}" stroke="{INK}" stroke-width="3"/>')
    p.raw(f'<circle cx="68" cy="-26" r="4" fill="{INK}"/>')
    p.line([(44, -32), (62, -40), (80, -30)], 4.5, 0.3)
    for k in range(4):
        p.line([(54 + k * 7, -26), (56 + k * 8, -16)], 1.6, 0.2)
    p.raw(f'<path d="{taper_d([(44, -50), (62, -56), (80, -50)], 6, "mid")}" fill="{OCHRE}" stroke="{INK}" stroke-width="1.5"/>')   # sourcil blond
    # bouche
    p.line([(84, 46), (76, 48)], 3, 0.2)
    p.raw('</g>')


def sonia_seated(i):
    """Sonia assise à gauche, tournée vers lui : mince, grand châle à frange sur une robe sombre, mains jointes."""
    p = Pen(6431)
    sh = [0, 1, -1, 0, 1][i % 5]
    # chaise
    p.raw(f'<path d="{p.hand([(150, 560), (156, 1100)], 1.5)}" fill="none" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>')
    p.raw(f'<path d="{p.hand([(330, 1000), (336, 1150)], 1.5)}" fill="none" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>')
    # robe sombre, jupe
    skirt = [(170, 760), (330, 750), (420, 840), (420, 1000), (380, 1150), (180, 1150), (160, 900)]
    p.raw(f'<path d="{p.hand(skirt, 1.2, True)}" fill="{INK}"/>')
    cut(p, [(240, 900), (230, 1140)], 4)
    cut(p, [(330, 880), (340, 1130)], 4)
    # buste mince, châle à frange
    torso = [(214, 600), (300, 596), (332, 780), (186, 790)]
    p.raw(f'<path d="{sm(torso, n=4)}" fill="{INK}"/>')
    # cou fin
    p.raw(f'<path d="{sm([(246, 616), (240, 580), (250, 540), (282, 540), (290, 580), (288, 616)], n=4)}" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>')
    # grand châle drapé, pointe dans le dos, frange
    shawl = [(196, 604), (250, 590), (300, 596), (352, 640), (372, 720), (350, 790), (300, 772), (250, 800), (194, 810), (166, 720), (172, 650)]
    p.el(sm(shawl, n=4), "url(#hatch2)", True, 5)
    p.raw(f'<path d="{sm(shawl, n=4)}" fill="{OCHRE}" opacity="0.5"/>')
    p.raw(f'<path d="{sm([(300, 600), (344, 630), (312, 724)], n=3)}" fill="{INK}"/>')      # la robe dans l'encolure du châle
    p.line([(220, 640), (236, 720), (230, 800)], 3, 1)                                          # pli sur le bras
    for k in range(18):
        x = 196 + k * 9
        y0 = 806 - (k > 11) * (k - 11) * 4 + 8 * math.sin(k / 3)
        p.line([(x, y0), (x + 2, y0 + 26)], 2.2, 0.6)
    # mains jointes sur les genoux
    draw_hand(p, 300, 900, 0.6, 70, side=-1, spread=0.2, fl=(60, 66, 62, 50), shade=OCHRE, shade_k=0.4)
    sonia_profile(p, 262 + sh, 470, 0.92)
    return p.svg()


def raskol_seated(i):
    """Lui, assis en face, penché vers elle : profil de l'épisode, moitié arrière dans le noir ; coudes sur les genoux,
    mains jointes qui serrent."""
    p = Pen(6441)
    sh = [0, -2, 1, -1, 2][i % 5]
    # chaise de bois
    p.raw(f'<path d="{p.hand([(960, 600), (954, 1140)], 1.5)}" fill="none" stroke="{INK}" stroke-width="14" stroke-linecap="round"/>')
    # manteau noir, dos voûté
    coat = [(780, 560), (900, 540), (980, 640), (1000, 860), (960, 1000), (760, 1010), (720, 860)]
    p.raw(f'<path d="{p.hand(coat, 1.5, True)}" fill="{INK}"/>')
    cut(p, [(880, 580), (950, 700), (960, 860)], 5)
    cut(p, [(800, 580), (780, 700)], 4, OCHRE)
    # jambes repliées, bottes
    p.raw(f'<path d="{sm([(900, 960), (760, 980), (740, 1140)], False, n=4)}" fill="none" stroke="{INK}" stroke-width="80" stroke-linecap="round" stroke-linejoin="round"/>')
    p.raw(f'<path d="{p.hand([(690, 1130), (790, 1126), (800, 1170), (680, 1176)], 0.8, True)}" fill="{INK}" stroke="{PAPER}" stroke-width="3"/>')
    # avant-bras vers l'avant, poignet de chemise rouge, mains serrées
    sleeve(p, [(860, 640), (820, 800), (770, 880)], 64, RED, 52)
    draw_hand(p, 744, 890, 0.64, -110, side=1, spread=0.2, fl=(70, 76, 72, 56), bony=True)
    # col, foulard
    p.raw(f'<path d="{taper_d([(760, 560), (800, 600), (850, 590)], 34, "x")}" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>')
    raskol_profile(p, 786 + sh, 450, 0.95, 10)
    return p.svg()


# ################################################################ PLAN 25 : sa main qui tremble ; celle de Sonia s'approche
def table_close_bg():
    p = Pen(6501)
    p.raw(paper_rect())
    for k in range(7):   # planches de la table, bois brut
        y = -20 + k * 210
        pl = [(-20, y), (W + 20, y - 8), (W + 20, y + 200), (-20, y + 208)]
        p.raw(f'<path d="{p.hand(pl, 2, True)}" fill="{OCHRE}" opacity="{0.42 + 0.08 * (k % 2)}" filter="url(#spk)"/>')
        p.line([(-20, y + 206), (W + 20, y + 198)], 6, 1.5)
        for j in range(4):
            x0 = p.R.uniform(-100, 900)
            p.line([(x0, y + 40 + j * 40), (x0 + 220, y + 44 + j * 40), (x0 + 420, y + 34 + j * 40)], 2, 2, dash="120 50")
        p.raw(f'<circle cx="{p.R.uniform(100, 980):.0f}" cy="{y + 100}" r="10" fill="none" stroke="{INK}" stroke-width="3"/>')
    # la lumière de la chandelle, en haut à gauche
    p.raw(f'<path d="{p.hand(ell(300, 300, 560, 480, 22), 4, True)}" fill="url(#dots2)" opacity="0.5"/>')
    # la Bible ouverte, coupée par le haut : colonnes de lignes illisibles
    book = [(80, -20), (760, -20), (740, 300), (430, 330), (100, 300)]
    p.el(p.hand(book, 1.5, True), "url(#hatch2)", True, 7)
    p.line([(430, -20), (430, 330)], 4, 1)
    for col_x in (120, 470):
        for k in range(8):
            p.line([(col_x, 20 + k * 32), (col_x + 270 - (k % 4) * 18, 18 + k * 32 + (8 if col_x > 400 else -4))], 2.2, 1.5)
    p.raw(f'<path d="{taper_d([(600, -20), (620, 200), (590, 340)], 16, "x")}" fill="{RED}" filter="url(#spk)"/>')   # le signet
    # le pied du bougeoir, cire coulée, en haut à droite
    p.el(p.hand(ell(920, 160, 110, 40, 14), 1, True), "url(#dots2)", True, 6)
    p.el(p.hand([(880, 150), (960, 150), (956, 40), (884, 40)], 1, True), None, True, 5)
    p.raw(grain())
    return p.svg()


def his_hand(t, i):
    """Sa main, à plat sur la table, qui tremble ; le tremblement s'éteint quand la main de Sonia s'est posée."""
    p = Pen(6511)
    A = 1.0 if t < 0.62 else max(0.0, 1 - (t - 0.62) / 0.25)
    rr = random.Random(100 + i)
    dx, dy, da = rr.uniform(-9, 9) * A, rr.uniform(-6, 6) * A, rr.uniform(-2.5, 2.5) * A
    bend = tuple(rr.uniform(-6, 6) * A for _ in range(4))
    p.raw(f'<g transform="translate({dx:.1f} {dy:.1f}) rotate({da:.2f} 640 760)">')
    sleeve(p, [(W + 120, 900), (920, 820), (790, 790)], 150, RED, 116)
    draw_hand(p, 760, 784, 1.9, -96, side=1, spread=1.1, fl=(90, 100, 92, 72), bend=bend, bony=True, lw=5)
    p.raw('</g>')
    if A > 0.25:
        for (a, b) in (((380, 640), (340, 610)), ((360, 760), (310, 764)), ((400, 880), (350, 910)), ((720, 640), (730, 590))):
            motion_lines(p, [((a[0] + dx, a[1] + dy), (b[0] + dx, b[1] + dy))], 5 * A + 1)
    return p.svg()


def her_hand(t):
    """La main de Sonia arrive d'en bas à gauche, le châle sur le poignet, et se pose en travers de la sienne."""
    p = Pen(6521)
    u = ease(min(1.0, t / 0.62))
    wx, wy = -260 + (470 + 260) * u, 1380 - (1380 - 930) * u
    # avant-bras pris dans le châle (trame ocre et frange), pas une manche noire comme la sienne
    arm = [(wx - 520, wy + 420), (wx - 200, wy + 150), (wx - 20, wy + 20)]
    p.raw(f'<path d="{sm(arm, False, n=4)}" fill="none" stroke="{INK}" stroke-width="128" stroke-linecap="round"/>')
    p.raw(f'<path d="{sm(arm, False, n=4)}" fill="none" stroke="{OCHRE}" stroke-width="112" stroke-linecap="round" filter="url(#spk)"/>')
    p.raw(f'<path d="{sm(arm, False, n=4)}" fill="none" stroke="url(#hatch2)" stroke-width="112" stroke-linecap="round" opacity="0.8"/>')
    for k in range(9):
        q = (wx - 60 + k * 9, wy + 64 - k * 9)
        p.line([q, (q[0] + 22, q[1] + 22)], 2.4, 0.5)
    draw_hand(p, wx + 4, wy - 6, 1.35, 58, side=-1, spread=0.55, fl=(80, 88, 82, 64), bend=(0, 0, -2, -4), shade=OCHRE, shade_k=0.45)
    return p.svg()


# ################################################################ PLAN 26 : l'aveu, son ombre s'effondre sur le mur de Sonia
def confession_bg():
    p = Pen(6601)
    p.raw(paper_rect())
    p.raw(f'<rect width="{W}" height="{H}" fill="{OCHRE}" opacity="0.34" filter="url(#spk)"/>')
    for k in range(13):
        x = 10 + k * 86
        p.line([(x, -10), (x + 4, H + 10)], 3, 1.5)
        for y in range(30 + (k % 2) * 40, H, 80):
            p.raw(f'<circle cx="{x + 43}" cy="{y}" r="4" fill="{INK}" opacity="0.55"/>')
    p.raw(f'<path d="{p.hand(ell(100, 1080, 640, 560, 22), 3, True)}" fill="{OCHRE}" opacity="0.45" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(ell(100, 1080, 640, 560, 22), 3, True)}" fill="url(#dots2)" opacity="0.5"/>')
    peel(p, 880, 200, 120, 140, -1)
    p.line([(-10, 1150), (300, 1140)], 9, 1.5)                      # coin de table, la chandelle de Sonia
    p.el(p.hand([(110, 1070), (138, 1070), (140, 1142), (108, 1144)], 0.6, True), None, True, 4)
    p.raw(f'<path d="{sm([(80, 1142), (170, 1142), (160, 1156), (90, 1156)], n=3)}" fill="{INK}"/>')
    p.raw(grain())
    return p.svg()


def _lerp(a, b, k):
    return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)


SIT0 = dict(head=(572, 470), nk=(566, 550), sh=(560, 600), el=(596, 770), ha=(690, 830), hip=(540, 840), kn=(720, 850), ft=(732, 1010))
SIT1 = dict(head=(752, 690), nk=(700, 700), sh=(650, 730), el=(712, 850), ha=(790, 750), hip=(540, 840), kn=(720, 860), ft=(732, 1010))


def man_shadow(k, flame=1.0, smoke=0.0):
    """L'ombre de Raskolnikov, de profil (tournée vers la droite, tête nue), assise sur une chaise : droite d'abord,
    puis elle s'affaisse en avant, les coudes sur les genoux, la tête dans les mains (k de 0 à 1).
    La flamme de la chandelle de Sonia s'éteint ensuite."""
    p = Pen(6611)
    J = {n: _lerp(SIT0[n], SIT1[n], k) for n in SIT0}
    p.raw('<g opacity="0.9">')
    # la chaise : dossier, assise, pieds
    p.raw(f'<path d="{poly([(486, 1010), (492, 856)], False)}" fill="none" stroke="{INK}" stroke-width="20" stroke-linecap="round"/>')
    p.raw(f'<path d="{poly([(470, 852), (470, 560)], False)}" fill="none" stroke="{INK}" stroke-width="20" stroke-linecap="round"/>')
    p.raw(f'<path d="{poly([(462, 600), (590, 596)], False)}" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round"/>')
    p.raw(f'<path d="{poly([(462, 862), (760, 866)], False)}" fill="none" stroke="{INK}" stroke-width="26" stroke-linecap="round"/>')
    p.raw(f'<path d="{poly([(750, 880), (754, 1010)], False)}" fill="none" stroke="{INK}" stroke-width="20" stroke-linecap="round"/>')
    # jambes : cuisse puis jambe, pied posé
    p.raw(f'<path d="{sm([J["hip"], J["kn"], J["ft"]], False, n=4)}" fill="none" stroke="{INK}" stroke-width="76" stroke-linecap="round" stroke-linejoin="round"/>')
    fx, fy = J["ft"]
    p.raw(f'<path d="{sm([(fx - 30, fy + 6), (fx + 90, fy), (fx + 100, fy + 24), (fx - 30, fy + 28)], n=3)}" fill="{INK}"/>')
    # tronc, bras (coude sur le genou, main vers le visage)
    p.raw(f'<path d="{sm([J["hip"], J["sh"]], False, n=2)}" fill="none" stroke="{INK}" stroke-width="116" stroke-linecap="round"/>')
    p.raw(f'<path d="{sm([J["sh"], J["el"], J["ha"]], False, n=4)}" fill="none" stroke="{INK}" stroke-width="44" stroke-linecap="round" stroke-linejoin="round"/>')
    p.raw(f'<path d="{sm(ell(J["ha"][0], J["ha"][1], 34, 40, 10), n=3)}" fill="{INK}"/>')
    # cou et tête de profil
    hx, hy = J["head"]
    p.raw(f'<path d="{sm([J["sh"], J["nk"], (hx, hy)], False, n=3)}" fill="none" stroke="{INK}" stroke-width="52" stroke-linecap="round"/>')
    p.raw(f'<g transform="rotate({40 * k:.1f} {hx:.0f} {hy:.0f})">')
    p.raw(f'<path d="{sm(ell(hx, hy, 60, 74, 18), n=4)}" fill="{INK}"/>')
    p.raw(f'<path d="{poly([(hx + 50, hy - 14), (hx + 88, hy + 18), (hx + 50, hy + 26)])}" fill="{INK}"/>')
    p.raw(f'<path d="{sm([(hx + 28, hy + 54), (hx + 54, hy + 58), (hx + 38, hy + 84), (hx + 8, hy + 82)], n=3)}" fill="{INK}"/>')
    p.raw('</g></g>')
    if flame > 0.02:
        s_ = flame
        p.raw(f'<path d="{sm([(124, 1068), (114, 1068 - 32 * s_), (124, 1068 - 62 * s_), (134, 1068 - 32 * s_)], n=4)}" fill="{WHITE}" stroke="{INK}" stroke-width="3"/>')
    if smoke > 0:
        pts = [(124, 1066 - 24 * j * smoke) for j in range(0, 6)]
        pts = [(x + 12 * math.sin(j * 1.3), y) for j, (x, y) in enumerate(pts)]
        p.line(pts, 3.2, 0.6, ink=INK)
    return p.svg()


# ################################################################ PLAN 27 : place aux Foins en plongée, il s'agenouille et embrasse la terre
ZC = (540, 880)


def zoom_open(p, z):
    p.raw(f'<g transform="translate({ZC[0]} {ZC[1]}) scale({z:.4f}) translate({-ZC[0]} {-ZC[1]})">')


def cobbles_bg(z=1.0):
    p = Pen(6701)
    p.raw(paper_rect())
    zoom_open(p, z)
    p.raw(f'<rect x="-900" y="-900" width="{W + 1800}" height="{H + 1800}" fill="{OCHRE}" opacity="0.28" filter="url(#spk)"/>')
    for r in range(-22, 30):
        y = r * 96
        for c in range(-8, 20):
            x = c * 104 + (r % 2) * 52 - 10
            j = lambda: p.R.uniform(-5, 5)
            q = [(x + j(), y + j()), (x + 98 + j(), y + j()), (x + 100 + j(), y + 90 + j()), (x + j(), y + 92 + j())]
            tone = p.R.random()
            fill = f'fill="{OCHRE}" fill-opacity="0.35"' if tone < 0.28 else f'fill="{PAPER}" fill-opacity="0.6"'
            p.raw(f'<path d="{sm(q, n=3)}" {fill} stroke="{INK}" stroke-width="{2.2 if y < 300 else 3.2}"/>')
    p.raw(f'<path d="{p.hand(ell(540, 830, 340, 310, 22), 3, True)}" fill="{OCHRE}" opacity="0.4" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(ell(540, 830, 340, 310, 22), 3, True)}" fill="url(#dots2)" opacity="0.55"/>')
    p.raw('</g>')
    p.raw(f'<rect width="{W}" height="250" fill="{PAPER}" opacity="0.5"/>')       # zone des sous-titres, en haut
    p.raw(f'<rect y="250" width="{W}" height="90" fill="{PAPER}" opacity="0.22"/>')
    p.raw(grain())
    return p.svg()


def top_person(p, x, y, ang, kind, sc=1.0, shawl=False):
    """Passant vu d'en haut, tourné vers le centre (local : il regarde vers +x, les épaules le long de y)."""
    p.raw(f'<g transform="translate({x:.0f} {y:.0f}) rotate({ang:.0f}) scale({sc})">')
    body = sm(ell(-8, 0, 32, 72, 14), n=3)
    if shawl:
        p.raw(f'<path d="{body}" fill="{OCHRE}" stroke="{INK}" stroke-width="5"/>')
        p.raw(f'<path d="{body}" fill="url(#hatch2)" opacity="0.7"/>')
        for k in range(7):
            p.line([(-36, -60 + k * 20), (-52, -58 + k * 20)], 2.4, 0.4)
        p.raw(f'<path d="{sm(ell(6, 0, 30, 30, 12), n=3)}" fill="{OCHRE}" stroke="{INK}" stroke-width="4"/>')
        p.raw(f'<path d="{sm(ell(-14, 0, 22, 22, 10), n=3)}" fill="{OCHRE}" stroke="{INK}" stroke-width="4"/>')
    else:
        p.raw(f'<path d="{body}" fill="{INK}"/>')
        cut(p, [(-34, -50), (-40, 0), (-34, 50)], 4, OCHRE)
        p.raw(f'<path d="{sm(ell(6, 0, 32, 32, 12), n=3)}" fill="{INK}"/>')
        if kind == 0:
            p.raw(f'<path d="{sm(ell(38, 0, 14, 24, 10), n=3)}" fill="{INK}"/>')
            cut(p, [(-6, -20), (12, -22)], 3, OCHRE)
        elif kind == 1:
            p.raw(f'<path d="{poly([(-26, -16), (-52, 0), (-26, 16)])}" fill="{INK}"/>')
            cut(p, [(-6, -24), (4, 0), (-6, 24)], 3, OCHRE)
        elif kind == 2:
            p.raw(f'<path d="{sm(ell(6, 0, 46, 46, 14), n=3)}" fill="{INK}" stroke="{PAPER}" stroke-width="3"/>')
            p.raw(f'<circle cx="6" cy="0" r="30" fill="none" stroke="{OCHRE}" stroke-width="7"/>')
        else:
            p.raw(f'<path d="{sm(ell(-26, 46, 58, 40, 12, 20), n=3)}" fill="{INK}" stroke="{PAPER}" stroke-width="3"/>')
            cut(p, [(-60, 40), (-20, 56)], 4, OCHRE)
    p.raw('</g>')


def crowd_top(i, z=1.0):
    p = Pen(6711 + i % 2)
    R_ = random.Random(77)
    sh = [0, 3, -2, 1][i % 4]
    figs = []
    zoom_open(p, z)
    for ring, (rx, ry, n) in enumerate(((340, 310, 9), (570, 570, 13), (800, 800, 19), (1030, 1030, 25), (1260, 1260, 31))):
        for k in range(n):
            a = 2 * math.pi * (k + (0.5 if ring else 0)) / n + R_.uniform(-0.1, 0.1)
            x, y = 540 + rx * math.cos(a), 850 + ry * math.sin(a)
            ys = ZC[1] + (y - ZC[1]) * z
            if ys < 270 or (abs(x - 230) < 100 and abs(y - 830) < 110) or abs(ZC[0] + (x - ZC[0]) * z - 540) > 760 + 40:
                continue
            figs.append((x, y, math.degrees(math.atan2(850 - y, 540 - x)), (k + ring) % 4, 0.95 + 0.08 * min(ring, 2)))
    for k, (x, y, a, kind, sc) in enumerate(figs):
        top_person(p, x + (sh if k % 2 else -sh), y + (sh * 0.6 if k % 3 == 0 else 0), a, kind, sc)
    top_person(p, 232 + sh * 0.5, 830, 0, 0, 1.1, shawl=True)       # Sonia, son châle ocre, tout près
    p.raw('</g>')
    return p.svg()


def raskol_kneel(t, i, z=1.0):
    """Vu d'en haut : à genoux, il se penche jusqu'à poser le front sur les pavés, les mains à plat devant lui.
    La tête vue d'en haut garde la règle du livre : moitié claire, moitié noire."""
    p = Pen(6721)
    zoom_open(p, z)
    b = ease(max(0.0, min(1.0, (t - 0.1) / 0.38)))
    br = [0, 2, -1, 1][i % 4] * (1 - b * 0.5)
    cx = 540
    shy = 930 - 230 * b + br
    hy = shy - 30 - 70 * b
    hipy = 1090
    # le chapeau rond, tombé à gauche
    hxp, hyp = 330 - 20 * b, 1000
    p.raw(f'<path d="{sm(ell(hxp, hyp, 92, 86, 16), n=3)}" fill="{INK}"/>')
    p.raw(f'<circle cx="{hxp + 6:.0f}" cy="{hyp - 4}" r="58" fill="none" stroke="{OCHRE}" stroke-width="9"/>')
    p.raw(f'<path d="{sm(ell(hxp + 6, hyp - 4, 50, 46, 14), n=3)}" fill="{INK}"/>')
    cut(p, [(hxp - 20, hyp - 30), (hxp + 10, hyp - 46), (hxp + 36, hyp - 30)], 4)
    # semelles des bottes, derrière lui
    for s_ in (-1, 1):
        sole = ell(cx + s_ * 46, 1170, 36, 62, 12, s_ * 6)
        p.raw(f'<path d="{sm(sole, n=3)}" fill="{INK}" stroke="{PAPER}" stroke-width="3"/>')
        cut(p, [(cx + s_ * 46 - 20, 1150), (cx + s_ * 46 + 20, 1146)], 4, OCHRE)
    coat = [(cx - 130, hipy + 40), (cx - 92, (hipy + shy) / 2 + 20), (cx - 132, shy + 20), (cx - 80, shy - 30), (cx, shy - 44),
            (cx + 80, shy - 30), (cx + 132, shy + 20), (cx + 92, (hipy + shy) / 2 + 20), (cx + 130, hipy + 40), (cx, hipy + 70)]
    p.raw(f'<path d="{p.hand(coat, 1.2, True)}" fill="{INK}"/>')
    cut(p, [(cx, shy + 10), (cx + 6, (hipy + shy) / 2), (cx, hipy + 40)], 5)
    cut(p, [(cx - 70, shy + 60), (cx - 84, hipy)], 4)
    cut(p, [(cx + 70, shy + 60), (cx + 84, hipy)], 4)
    cut(p, [(cx - 100, shy + 10), (cx - 50, shy - 24), (cx + 40, shy - 34)], 4, OCHRE)
    # bras : de chaque côté, poignet de chemise rouge, mains à plat
    for s_ in (-1, 1):
        sh_ = (cx + s_ * 118, shy + 4)
        wr = (cx + s_ * (40 - 8 * b), 820 + (hy - 66 - 820) * b)        # d'abord les mains jointes devant lui, puis à plat, sous son front
        el = (cx + s_ * (170 + 50 * b), (sh_[1] + wr[1]) / 2 + 30)
        sleeve(p, [sh_, el, wr], 64, RED, 52)
        draw_hand(p, wr[0], wr[1] - 6, 0.78, s_ * 8 * (1 - b), side=-s_, spread=0.2 + 0.15 * b, fl=(64, 72, 66, 52), bony=True)
    # la tête vue d'en haut, coupée en deux
    hx, hy_ = cx + 6 * b, hy
    hd = sm(ell(hx, hy_, 66, 70, 14), n=3)
    p.raw(f'<clipPath id="kh"><path d="{hd}"/></clipPath><path d="{hd}" fill="{PAPER}"/>')
    p.raw(f'<g clip-path="url(#kh)"><rect x="{hx - 70}" y="{hy_ - 80}" width="70" height="160" fill="{OCHRE}" opacity="0.85" filter="url(#spk)"/>'
          f'<rect x="{hx}" y="{hy_ - 80}" width="80" height="160" fill="{INK}"/></g>')
    for k in range(5):
        p.line([(hx - 4, hy_ - 54 + k * 6), (hx - 40 + k * 4, hy_ - 36 + k * 18), (hx - 58 + k * 6, hy_ + 10 + k * 10)], 2.4, 0.6)
    for k in range(4):
        cut(p, [(hx + 8 + k * 8, hy_ - 56 + k * 4), (hx + 30 + k * 8, hy_ - 10 + k * 10), (hx + 22 + k * 8, hy_ + 40)], 3)
    p.raw(f'<path d="{hd}" fill="none" stroke="{INK}" stroke-width="5"/>')
    for s_ in (-1, 1):
        p.raw(f'<path d="{sm(ell(hx + s_ * 70, hy_ + 4, 10, 18, 8), n=3)}" fill="{PAPER if s_ < 0 else INK}" stroke="{INK}" stroke-width="3.5"/>')
    if 0.44 < t < 0.9:     # la poussière des pavés quand le front les touche
        motion_lines(p, [((hx - 90, hy_ - 84), (hx - 120, hy_ - 112)), ((hx + 90, hy_ - 84), (hx + 122, hy_ - 110)), ((hx, hy_ - 100), (hx, hy_ - 140))], 5)
    p.raw('</g>')
    return p.svg()


# ################################################################ PLAN 28 : la porte du commissariat, grande ouverte, il entre
def precinct_door_bg():
    p = Pen(6801)
    p.raw(paper_rect())
    p.raw(f'<rect width="{W}" height="{H}" fill="{OCHRE}" opacity="0.38" filter="url(#spk)"/>')
    for r in range(0, 14):          # assises de la façade
        y = 30 + r * 100
        p.line([(-20, y), (W + 20, y - 4)], 2.4, 1.8)
        for c in range(0, 8):
            x = c * 160 + (r % 2) * 80 - 40
            p.line([(x, y), (x + 3, y + 100)], 2.4, 1.8)
    arc = [(540 - 210 * math.cos(math.radians(a)), 520 - 220 * math.sin(math.radians(a))) for a in range(0, 181, 15)]
    opening = [(330, 1010)] + arc + [(750, 1010)]
    d = p.hand(opening, 1.2, True)
    p.raw(f'<clipPath id="door"><path d="{d}"/></clipPath><g clip-path="url(#door)">')
    p.raw(f'<rect width="{W}" height="{H}" fill="{OCHRE}" filter="url(#spk)"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#dots2)" opacity="0.6"/>')
    p.el(p.hand([(450, 380), (630, 380), (630, 640), (450, 640)], 1, True), PAPER, True, 5)      # fenêtre au fond, barreaux
    for x in (495, 540, 585):
        p.line([(x, 380), (x, 640)], 4, 0.5)
    p.line([(450, 510), (630, 510)], 4, 0.5)
    p.raw(f'<path d="{p.hand([(360, 800), (720, 790), (730, 1010), (350, 1010)], 1.5, True)}" fill="{INK}"/>')   # le comptoir
    for k in range(4):
        p.line([(380 + k * 80, 810), (384 + k * 80, 1000)], 3, 0.6, ink=OCHRE)
    p.el(p.hand([(400, 740), (470, 736), (474, 796), (404, 800)], 0.6, True), PAPER, True, 3.5)
    p.raw('</g>')
    p.raw(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="20" stroke-linejoin="round"/>')
    for (xh, xf, s_) in ((330, 190, -1), (750, 890, 1)):         # les deux battants rabattus vers nous
        leaf = [(xh, 330), (xf, 270), (xf, 1050), (xh, 1010)]
        p.el(p.hand(leaf, 1.5, True), "url(#hatch2)", True, 8)
        for k in range(3):
            y0 = 400 + k * 220
            p.el(p.hand([(xh + s_ * 30 * -1, y0), (xf - s_ * -20, y0 - 30), (xf - s_ * -20, y0 + 150), (xh - s_ * 30, y0 + 160)], 0.8, True), None, True, 3.5, base=False)
        p.raw(f'<circle cx="{xf - s_ * -26}" cy="700" r="9" fill="{OCHRE}" stroke="{INK}" stroke-width="3.5"/>')
    p.el(p.hand([(380, 170), (700, 160), (704, 250), (384, 258)], 0.8, True), OCHRE, True, 6)      # l'enseigne
    for k in range(3):
        p.line([(410, 196 + k * 22), (660 - (k % 2) * 60, 192 + k * 22)], 3, 1.2, dash="30 10")
    p.line([(70, 300), (130, 300)], 6, 0.5)                      # lanterne, à gauche
    p.line([(100, 300), (100, 336)], 4, 0.4)
    p.el(p.hand([(76, 336), (126, 334), (120, 420), (82, 422)], 0.6, True), OCHRE, True, 5)
    p.raw(f'<path d="{p.hand(ell(100, 380, 90, 90, 14), 2, True)}" fill="url(#dots2)" opacity="0.5"/>')
    for (x0, x1) in ((940, 1040),):          # fenêtre grillagée à droite
        p.el(p.hand([(x0, 520), (x1, 518), (x1, 700), (x0, 702)], 0.8, True), INK, True, 6)
        for x in range(x0 + 20, x1, 22):
            p.line([(x, 520), (x, 700)], 3, 0.4, ink=OCHRE)
    steps = [(300, 780, 1010, 1086), (262, 820, 1086, 1176), (222, 858, 1176, 1280)]
    for (xl, xr, y0, y1) in steps:
        q = [(xl, y0), (xr, y0), (xr + 20, y1), (xl - 20, y1)]
        p.raw(f'<path d="{p.hand(q, 1.2, True)}" fill="{PAPER}"/>')
        p.raw(f'<path d="{p.hand(q, 1.2, True)}" fill="url(#hatch2)" opacity="0.5"/>')
        p.line([(xl - 20, y1), (xr + 20, y1)], 7, 1.2)
    spill = [(330, 1010), (750, 1010), (900, 1360), (180, 1360)]
    p.raw(f'<path d="{p.hand(spill, 1.5, True)}" fill="{OCHRE}" opacity="0.4" filter="url(#spk)"/>')
    p.raw(grain())
    return p.svg()


def enters(t, i):
    """Il monte les marches, de dos, et passe le seuil : plus petit à chaque image (une fois)."""
    p = Pen(6811)
    e = ease(t)
    s_ = 1 - 0.36 * e
    by = 1290 - 320 * e
    h = 760 * s_
    silhouette(p, 540, by, h, pose=i % 2, back=OCHRE)
    u = h / 8
    hx, hy = 540, by - 7.5 * u
    p.raw(f'<path d="{sm(ell(hx, hy - 0.62 * u, 0.62 * u, 0.58 * u, 12), n=3)}" fill="{INK}"/>')
    p.raw(f'<path d="{sm(ell(hx, hy - 0.16 * u, 1.0 * u, 0.2 * u, 12), n=3)}" fill="{INK}"/>')
    p.raw(f'<path d="{taper_d([(hx - 0.6 * u, hy - 0.3 * u), (hx + 0.6 * u, hy - 0.3 * u)], 0.14 * u, "x")}" fill="{OCHRE}"/>')
    return p.svg()


# ################################################################ PLAN 29 : huit ans de bagne, la steppe blanche
def steppe_bg():
    p = Pen(6901)
    R_ = random.Random(31)
    p.raw(paper_rect())
    p.raw(f'<rect width="{W}" height="620" fill="{OCHRE}" opacity="0.38" filter="url(#spk)"/>')
    p.raw(f'<rect width="{W}" height="620" fill="url(#dots2)" opacity="0.35"/>')
    far = [(-20, 650), (180, 610), (380, 634), (620, 600), (860, 628), (W + 20, 610), (W + 20, 720), (-20, 720)]
    p.raw(f'<path d="{p.hand(far, 2, True)}" fill="{OCHRE}" opacity="0.5" filter="url(#spk)"/>')
    for x in range(-10, 1100, 36):        # lisière de bouleaux noirs, très loin
        hgt = R_.uniform(26, 50)
        p.raw(f'<path d="{poly([(x, 640), (x + 6, 640 - hgt), (x + 12, 640)])}" fill="{INK}"/>')
    # la palissade : pieux taillés en pointe
    for (x0, x1, base) in ((-40, 690, 810), (900, 1130, 790)):
        x = x0
        while x < x1:
            top = base - 250 + R_.uniform(-26, 26)
            q = [(x, base), (x, top + 34), (x + 22, top), (x + 44, top + 34), (x + 44, base)]
            p.raw(f'<path d="{poly(q)}" fill="{INK}"/>')
            cut(p, [(x + 14, top + 60), (x + 17, base - 20)], 3, OCHRE)
            x += 46
        for y in (base - 120, base - 40):
            cut(p, [(x0, y), (x1, y - 4)], 4)
    # le mirador, à droite de la porte
    for (a, b) in (((716, 810), (728, 560)), ((880, 800), (870, 560)), ((790, 810), (780, 560))):
        p.raw(f'<path d="{taper_d([a, b], 18, "x")}" fill="{INK}"/>')
    p.raw(f'<path d="{p.hand([(690, 470), (900, 468), (896, 566), (694, 568)], 1, True)}" fill="{INK}"/>')
    p.raw(f'<path d="{poly([(664, 474), (790, 396), (924, 474)])}" fill="{INK}"/>')
    p.raw(f'<path d="{p.hand([(740, 490), (830, 490), (830, 536), (740, 536)], 0.6, True)}" fill="{OCHRE}"/>')
    p.raw(f'<path d="{p.hand(ell(786, 514, 120, 90, 14), 3, True)}" fill="url(#dots2)" opacity="0.4"/>')
    p.line([(786, 490), (786, 536)], 4, 0.3, ink=INK)
    for k in range(6):
        p.line([(738 + k * 2, 800 - k * 40), (766 + k * 2, 800 - k * 40)], 4, 0.4, ink=PAPER)    # échelle
    # neige au premier plan, congères ocre
    snow = [(-20, 790), (300, 800), (620, 812), (W + 20, 800), (W + 20, H + 20), (-20, H + 20)]
    p.raw(f'<path d="{p.hand(snow, 3, True)}" fill="{PAPER}"/>')
    for k in range(9):
        y = 860 + k * 56
        p.line([(-10, y), (300 + (k * 70) % 200, y - 8), (W + 10, y + 4)], 2.4, 2.2, dash="90 40")
    for (cx, cy, rx, ry) in ((250, 900, 260, 34), (880, 1000, 300, 40), (500, 1180, 360, 40)):
        p.raw(f'<path d="{p.hand(ell(cx, cy, rx, ry, 16), 3, True)}" fill="{OCHRE}" opacity="0.4" filter="url(#spk)"/>')
    # traces de pas qui viennent de nous vers le fond
    for k in range(13):
        f = k / 12
        x = 190 + 420 * f + (12 if k % 2 else -12)
        y = 1290 - 360 * f
        p.raw(f'<path d="{sm(ell(x, y, 15 - 8 * f, 8 - 4 * f, 8), n=3)}" fill="{INK}" opacity="0.55"/>')
    # le pieu du premier plan : huit encoches (les huit ans)
    p.raw(f'<path d="{p.hand([(60, 1360), (60, 840), (96, 800), (132, 840), (132, 1360)], 1.5, True)}" fill="{INK}"/>')
    for k in range(8):
        y = 880 + k * 46
        cut(p, [(78, y), (114, y - 4)], 5)
    p.raw(grain())
    return p.svg()


def steppe_life(i):
    """Deux petites silhouettes qui marchent vers la palissade, des corbeaux, la neige qui tombe (boucle)."""
    p = Pen(6911)
    silhouette(p, 640, 940, 130, pose=i % 2, back=OCHRE)
    u = 112 / 8                                                # Sonia, un peu derrière, robe évasée et fichu
    cx, by = 560, 972
    silhouette(p, cx, by, 112, pose=(i + 1) % 2, back=OCHRE)
    p.raw(f'<path d="{poly([(cx - 0.9 * u, by - 3.6 * u), (cx + 0.9 * u, by - 3.6 * u), (cx + 1.7 * u, by - 0.1 * u), (cx - 1.7 * u, by - 0.1 * u)])}" fill="{INK}"/>')
    p.raw(f'<path d="{sm(ell(cx, by - 7.6 * u, 0.72 * u, 0.78 * u, 12), n=3)}" fill="{INK}"/>')
    for k in range(3):
        x, y = 200 + k * 270 + (i % 2) * 6, 250 + (k % 2) * 70 - (i % 3) * 3
        p.raw(f'<path d="{sm([(x - 22, y), (x - 8, y - 12), (x, y - 2), (x + 8, y - 12), (x + 22, y)], False, n=3)}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
    for k in range(48):
        x = (k * 97 + i * 13) % 1100
        y = ((k * 173) % 1300 + i * 34) % 1360
        p.raw(f'<circle cx="{x}" cy="{y}" r="{2 + k % 3}" fill="{INK if k % 3 else OCHRE}" opacity="0.55"/>')
    return p.svg()


# ################################################################ PLAN 30 : l'aube au bord du fleuve, il pleure à ses pieds
def river_bg():
    p = Pen(7001)
    p.raw(paper_rect())
    p.raw(f'<rect width="{W}" height="760" fill="{OCHRE}" opacity="0.22" filter="url(#spk)"/>')
    for r, op in ((330, 0.2), (260, 0.3)):
        p.raw(f'<path d="{p.hand(ell(540, 720, r, r, 22), 2, True)}" fill="{OCHRE}" opacity="{op}" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(ell(540, 720, 200, 200, 22), 1.5, True)}" fill="{OCHRE}" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(ell(540, 720, 200, 200, 22), 1.5, True)}" fill="url(#dots2)" opacity="0.5"/>')
    for a in range(200, 345, 14):
        c_, s_ = math.cos(math.radians(a)), math.sin(math.radians(a))
        cut(p, [(540 + c_ * 240, 720 + s_ * 240), (540 + c_ * 330, 720 + s_ * 330)], 9, INK, "start")
    bank = [(-20, 722), (140, 716), (420, 724), (700, 712), (960, 722), (W + 20, 716), (W + 20, 770), (-20, 770)]
    p.raw(f'<path d="{p.hand(bank, 2, True)}" fill="{INK}"/>')
    for x in range(10, 1080, 52):
        cut(p, [(x, 722), (x + 6, 700 - (x % 3) * 8), (x + 14, 716)], 5, INK, "start")
    water = [(-20, 770), (W + 20, 770), (W + 20, 1020), (-20, 1020)]
    p.raw(f'<path d="{poly(water)}" fill="{OCHRE}" opacity="0.2" filter="url(#spk)"/>')
    for k in range(8):
        w = 280 - k * 24
        y = 786 + k * 32
        p.raw(f'<path d="{taper_d([(540 - w / 2, y), (540 + w / 2, y + 2)], 14, "x")}" fill="{OCHRE}" filter="url(#spk)"/>')
    near = [(-20, 1030), (300, 1010), (700, 1050), (W + 20, 1020), (W + 20, H + 20), (-20, H + 20)]
    p.raw(f'<path d="{p.hand(near, 2, True)}" fill="{OCHRE}" opacity="0.55" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(near, 2, True)}" fill="url(#hatch2)" opacity="0.45"/>')
    p.line([(-20, 1030), (300, 1010), (700, 1050), (W + 20, 1020)], 6, 2)
    for x in range(30, 1080, 70):
        cut(p, [(x, 1230 + (x % 5) * 10), (x + 8, 1196), (x + 18, 1226)], 5, INK, "start")
    p.raw(grain())
    return p.svg()


def river_life(i):
    p = Pen(7011 + i)
    for k in range(10):
        x = 60 + (k * 113 + i * 21) % 960
        y = 800 + (k * 37) % 190
        p.line([(x, y), (x + 40, y + 2), (x + 82, y)], 3, 0.8, dash="30 14")
    return p.svg()


def feet_bg():
    """Berge à l'aube, vue de près : le soleil bas qui affleure en haut, la terre ocre tramée, des cailloux, de l'herbe."""
    p = Pen(7041)
    p.raw(paper_rect())
    p.raw(f'<path d="{p.hand(ell(540, 360, 360, 250, 22), 2, True)}" fill="{OCHRE}" opacity="0.35" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(ell(540, 360, 200, 150, 22), 2, True)}" fill="{OCHRE}" filter="url(#spk)"/>')
    for a in range(190, 355, 14):
        c_, s_ = math.cos(math.radians(a)), math.sin(math.radians(a))
        cut(p, [(540 + c_ * 250, 360 + s_ * 250), (540 + c_ * 340, 360 + s_ * 340)], 8, INK, "start")
    ground = [(-20, 400), (300, 388), (700, 404), (W + 20, 392), (W + 20, H + 20), (-20, H + 20)]
    p.raw(f'<path d="{p.hand(ground, 2, True)}" fill="{OCHRE}" opacity="0.6" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(ground, 2, True)}" fill="url(#dots2)" opacity="0.5"/>')
    p.raw(f'<path d="{p.hand(ground, 2, True)}" fill="url(#hatch2)" opacity="0.3"/>')
    p.line([(-20, 400), (300, 388), (700, 404), (W + 20, 392)], 7, 2)
    for k in range(14):
        x, y = p.R.uniform(30, 1050), p.R.uniform(960, 1300)
        p.el(p.hand(ell(x, y, p.R.uniform(14, 30), p.R.uniform(9, 16), 10), 1, True), PAPER, True, 3.5)
    for x in range(30, 1080, 80):
        cut(p, [(x, 440 + (x % 4) * 8), (x + 8, 404), (x + 20, 436)], 5, INK, "start")
    p.raw(grain())
    return p.svg()


def feet(i):
    """Gros plan, au bord du fleuve : les souliers de toile de Sonia sous l'ourlet noir de sa robe ; sa main à lui se pose
    près du bout de sa chaussure ; des larmes tombent sur la terre (boucle)."""
    p = Pen(7051)
    wv = [0, 2, -1, 1, -2][i % 5]
    # ourlet de la robe, qui tombe du haut du cadre
    hem = [(560, 400), (1100, 400), (1100, 690), (900, 700), (780, 676), (660, 690), (570, 668)]
    p.raw(f'<path d="{p.hand(hem, 1.4, True)}" fill="{INK}"/>')
    for k in range(4):
        cut(p, [(620 + k * 110, 440), (630 + k * 110, 650)], 4)
    # deux souliers : celui du fond, puis celui de devant (bout à gauche)
    for dx, dy, sc_ in ((70, -34, 0.94), (0, 0, 1.0)):
        sh = [(608 + dx, 806 + dy), (616 + dx, 774 + dy), (660 + dx, 756 + dy), (720 + dx, 744 + dy), (772 + dx, 706 + dy), (790 + dx, 672 + dy), (850 + dx, 670 + dy), (860 + dx, 730 + dy), (870 + dx, 790 + dy), (860 + dx, 806 + dy), (700 + dx, 814 + dy)]
        p.el(p.hand(sh, 1.0, True), PAPER, True, 6)
        p.raw(f'<path d="{p.hand(sh, 1.0, True)}" fill="url(#dots2)" opacity="0.55"/>')
        p.raw(f'<path d="{p.hand([(606 + dx, 800 + dy), (700 + dx, 812 + dy), (860 + dx, 802 + dy), (860 + dx, 826 + dy), (700 + dx, 838 + dy), (610 + dx, 822 + dy)], 0.8, True)}" fill="{INK}"/>')
        cut(p, [(660 + dx, 770 + dy), (700 + dx, 752 + dy), (760 + dx, 730 + dy)], 3.5, INK)
        for q in range(3):
            cut(p, [(772 + dx + q * 18, 690 + dy + q * 8), (794 + dx + q * 18, 722 + dy + q * 10)], 3, INK)
    # sa main, posée à plat devant elle, la manche noire venant de la gauche, poignet rouge
    sleeve(p, [(-80, 1000), (352 + wv, 934 + wv)], 110, RED, 96)
    draw_hand(p, 420 + wv, 920 + wv, 1.5, 90, side=1, spread=0.35, fl=(80, 90, 84, 66), bony=True)
    # larmes (boucle) et petits ronds sur la terre
    for k in range(3):
        ty = 440 + ((i * 98 + k * 210) % 640)
        tx = 520 + k * 46
        p.raw(f'<path d="{sm(ell(tx, ty, 11, 18, 8), n=3)}" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>')
    for k, (rx, ry) in enumerate(((520, 1090), (610, 1110), (566, 1150))):
        if (i + k) % 3 != 0:
            p.raw(f'<path d="{sm(ell(rx, ry, 30 + 10 * ((i + k) % 5), 10 + 3 * ((i + k) % 5), 12), n=3)}" fill="none" stroke="{INK}" stroke-width="3"/>')
    return p.svg()


def bank_pair(i):
    """Plan large à l'aube : Sonia debout, de profil, devant le soleil ; lui à genoux à ses pieds, la tête baissée,
    entièrement éclairée (plus coupée en deux). Des larmes tombent. Silhouettes noires, pas de traits de visage."""
    p = Pen(7031)
    wv = [0, 2, -1, 1, -2][i % 5]
    g = 1130
    # Sonia
    dress = [(640, 690), (700, 700), (724, 900), (780, g), (560, g + 6), (590, 900), (610, 720)]
    p.raw(f'<path d="{p.hand(dress, 1.6, True)}" fill="{INK}"/>')
    cut(p, [(660, 800), (672, 1040)], 4)
    cut(p, [(610, 1000), (590, 1110)], 4)
    shawl = [(596, 684), (716, 686), (730, 800), (690, 860), (612, 820)]
    p.raw(f'<path d="{p.hand(shawl, 1.2, True)}" fill="{OCHRE}" stroke="{INK}" stroke-width="5"/>')
    p.raw(f'<path d="{p.hand(shawl, 1.2, True)}" fill="url(#hatch2)" opacity="0.7"/>')
    p.raw(f'<path d="{sm(ell(662, 624, 40, 50, 14), n=3)}" fill="{INK}"/>')
    p.raw(f'<path d="{sm(ell(704, 616, 26, 24, 10), n=3)}" fill="{INK}"/>')
    p.raw(f'<path d="{poly([(626, 616), (596, 634), (628, 646)])}" fill="{INK}"/>')
    # son bras qui descend vers lui, la main sur ses cheveux
    p.raw(f'<path d="{sm([(630, 720), (570, 800), (516 + wv, 850 + wv)], False, n=4)}" fill="none" stroke="{INK}" stroke-width="40" stroke-linecap="round"/>')
    p.raw(f'<path d="{sm(ell(500 + wv, 856 + wv, 30, 22, 10, -30), n=3)}" fill="{INK}"/>')
    # lui, à genoux, le buste penché vers elle, la tête baissée
    back = [(300, 1060), (330, 940), (420, 870), (500, 880), (520, 960), (470, 1060), (400, 1128), (240, 1132)]
    p.raw(f'<path d="{p.hand(back, 1.4, True)}" fill="{INK}"/>')
    cut(p, [(330, 950), (410, 900), (470, 910)], 4, OCHRE)
    p.raw(f'<path d="{taper_d([(250, 1128), (400, 1134), (470, 1128)], 56, "x")}" fill="{INK}"/>')          # jambes repliées
    p.raw(f'<path d="{sm([(470, 920), (520, 1010), (556, 1100)], False, n=4)}" fill="none" stroke="{INK}" stroke-width="30" stroke-linecap="round"/>')   # bras tendu vers ses pieds
    hd = sm(ell(484, 836, 40, 44, 12), n=3)
    p.raw(f'<path d="{hd}" fill="{PAPER}"/>')
    p.raw(f'<path d="{sm(ell(470, 818, 30, 30, 10), n=3)}" fill="{OCHRE}" opacity="0.9" filter="url(#spk)"/>')
    p.raw(f'<path d="{hd}" fill="none" stroke="{INK}" stroke-width="5"/>')
    p.raw(f'<path d="{poly([(520, 840), (542, 858), (518, 862)])}" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>')
    # larmes qui tombent (boucle)
    for k in range(3):
        ty = 880 + ((i * 46 + k * 90) % 250)
        tx = 520 + k * 12
        p.raw(f'<path d="{sm(ell(tx, ty, 7, 12, 8), n=3)}" fill="{PAPER}" stroke="{INK}" stroke-width="3"/>')
    p.raw(grain())
    return p.svg()


def reunion(i):
    """Gros plan : Sonia et Raskolnikov face à face, de profil, à hauteur de visage ; elle pose la main sur ses cheveux,
    il pleure. Pas de corps entier : seulement les épaules (le visage de lui n'est plus coupé en deux)."""
    p = Pen(7021)
    sob = [0, 3, -1, 2, -2][i % 5]
    # Sonia : cou court, châle ocre qui déborde du cadre à gauche et en bas
    p.raw(f'<path d="{sm([(246, 850), (338, 850), (352, 960), (236, 960)], n=3)}" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>')
    shawl = [(-30, 1020), (100, 972), (220, 946), (322, 944), (410, 962), (476, 1016), (512, 1110), (520, 1400), (-30, 1400)]
    p.raw(f'<path d="{p.hand(shawl, 1.2, True)}" fill="{INK}"/>')
    inner = [(-30, 1030), (100, 984), (220, 958), (322, 956), (404, 974), (462, 1026), (490, 1110), (496, 1400), (-30, 1400)]
    p.el(sm(inner, n=2), "url(#hatch2)", True, 5)
    p.raw(f'<path d="{sm(inner, n=2)}" fill="{OCHRE}" opacity="0.5"/>')
    p.line([(250, 962), (290, 1010), (340, 962)], 5, 0.8)
    sonia_profile(p, 292, 730, 1.28)
    # lui : manteau noir qui déborde du cadre à droite et en bas, cou court, tête de profil tournée vers elle
    p.raw(f'<g transform="translate(0 {sob})">')
    coat = [(552, 1400), (566, 1110), (620, 1022), (700, 972), (790, 958), (880, 980), (970, 1020), (1110, 1050), (1110, 1400)]
    p.raw(f'<path d="{p.hand(coat, 1.2, True)}" fill="{INK}"/>')
    for (a_, b_) in (((800, 1010), (820, 1220)), ((900, 1030), (940, 1240)), ((990, 1060), (1030, 1250))):
        cut(p, [a_, ((a_[0] + b_[0]) / 2 + 8, (a_[1] + b_[1]) / 2), b_], 4)
    cut(p, [(690, 982), (760, 958), (850, 982)], 4, OCHRE)
    p.raw(f'<path d="{sm([(742, 900), (744, 940), (746, 980)], False, n=3)}" fill="none" stroke="{INK}" stroke-width="88" stroke-linecap="round"/>')
    px, py, pa, ps = 742, 780, -4, 1.28
    raskol_profile(p, px, py, ps, pa, dark_back=False)
    back = [(-6, -124), (40, -124), (84, -92), (108, -30), (100, 40), (64, 104), (14, 136), (-10, 60), (-18, -40)]
    p.raw(f'<g transform="translate({px} {py}) rotate({pa}) scale({ps})"><clipPath id="rp"><path d="{sm(PROF, n=4)}"/></clipPath>'
          f'<g clip-path="url(#rp)"><path d="{sm(back, n=4)}" fill="{OCHRE}" filter="url(#spk)"/><path d="{sm(back, n=4)}" fill="url(#hatch2)" opacity="0.8"/></g>')
    for k in range(3):    # larmes, taillées en clair le long de la joue
        y = -6 + ((i * 14 + k * 28) % 84)
        p.raw(f'<path d="{sm([(-74 + k * 4, y - 9), (-69 + k * 4, y + 4), (-74 + k * 4, y + 10), (-79 + k * 4, y + 4)], n=3)}" fill="{WHITE}" stroke="{INK}" stroke-width="2.4"/>')
    p.raw('</g>')
    p.raw('</g>')
    # son bras à elle et sa main, posée sur ses cheveux
    p.raw(f'<path d="{sm([(430, 1010), (560, 880), (676, 650)], False, n=4)}" fill="none" stroke="{INK}" stroke-width="44" stroke-linecap="round"/>')
    draw_hand(p, 700, 612, 0.56, 215, side=-1, spread=0.5, fl=(70, 76, 72, 56))
    return p.svg()


# ################################################################ PLAN 31 : sur la palissade, le bicorne devient forçat
def _logs():
    R_ = random.Random(5)
    out, x = [], -10
    while x < W + 20:
        w = R_.uniform(72, 92)
        out.append((x, w, 70 + R_.uniform(0, 70)))
        x += w
    return out


def palisade_bg():
    p = Pen(7101)
    p.raw(paper_rect())
    p.raw(f'<rect width="{W}" height="150" fill="{OCHRE}" opacity="0.4" filter="url(#spk)"/>')
    for k, (x, w, top) in enumerate(_logs()):
        d = poly([(x, H + 20), (x, top + 40), (x + w / 2, top), (x + w, top + 40), (x + w, H + 20)])
        p.raw(f'<path d="{d}" fill="{PAPER}"/>')
        p.raw(f'<path d="{d}" fill="{OCHRE}" opacity="{0.28 + 0.14 * (k % 3):.2f}" filter="url(#spk)"/>')
        p.raw(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
        for j in range(3):
            xx = x + w * (0.25 + 0.25 * j)
            p.line([(xx, 200 + j * 160), (xx + 4, 420 + j * 200), (xx - 2, 700 + j * 120)], 2.2, 2, dash="120 60")
        p.raw(f'<path d="{p.hand(ell(x + w * 0.5, 300 + (k * 137) % 700, 12, 18, 8), 1, True)}" fill="none" stroke="{INK}" stroke-width="3"/>')
    for y in (420, 900):
        p.line([(-10, y), (W + 10, y - 6)], 14, 1.5)
        for x in range(40, W, 160):
            p.raw(f'<circle cx="{x}" cy="{y - 3}" r="5" fill="{INK}"/>')
    p.raw(f'<path d="{p.hand([(-20, 1180), (W + 20, 1168), (W + 20, H + 20), (-20, H + 20)], 2, True)}" fill="{PAPER}"/>')
    p.line([(-10, 1180), (W + 10, 1168)], 8, 1.5)
    for k in range(3):
        p.line([(-10, 1230 + k * 56), (W + 10, 1220 + k * 58)], 2.4, 2.5, dash="90 30")
    p.raw(grain())
    return p.svg()


def convict_shadow(t):
    """L'ombre de plan 7 (buste, bicorne) : le bicorne glisse, tombe et sort du cadre ; il reste une tête nue, aux
    cheveux ras. Les épaules tombent, la tête se penche, le carcan et la chaîne apparaissent (t de 0 à 1)."""
    p = Pen(7111)
    e = ease(t)
    p.raw('<g opacity="0.9">')
    p.raw(f'<g transform="translate(0 {46 * e:.0f})">')
    bust = [(250, H + 20), (300, 1060), (420, 980), (500, 940), (520, 860), (700, 860), (720, 940), (800, 980), (940, 1060), (990, H + 20)]
    p.raw(f'<path d="{p.hand(bust, 1.5, True)}" fill="{INK}"/>')
    p.raw(f'<g transform="rotate({9 * e:.1f} 610 880)">')
    p.raw(f'<path d="{sm(ell(610, 720, 120, 150, 18), n=4)}" fill="{INK}"/>')
    p.raw(f'<path d="{poly([(540, 820), (680, 820), (700, 900), (520, 900)])}" fill="{INK}"/>')
    for sx in (-1, 1):
        p.raw(f'<path d="{sm(ell(610 + sx * 122, 730, 22, 36, 10), n=3)}" fill="{INK}"/>')
    p.raw('</g></g>')
    p.raw('</g>')
    # le bicorne : se soulève, bascule, tombe à droite de la tête et sort du cadre
    if e < 0.7:
        if e < 0.18:
            u = e / 0.18
            dx, dy, ang = 0, -26 * u, 7 * u
        else:
            u = (e - 0.18) / 0.52
            dx, dy, ang = 230 * u, -26 + 1250 * u * u, 7 + 70 * u
        p.raw('<g opacity="0.9">')
        p.raw(f'<g transform="translate({dx:.0f} {dy:.0f}) rotate({ang:.1f} 610 540)">')
        p.raw(f'<path d="{p.hand(BICORNE, 1, True)}" fill="{INK}"/>')
        p.raw('</g></g>')
        if e < 0.18:
            p.raw(f'<g transform="translate(0 {dy:.0f}) rotate({ang:.1f} 610 540)">'
                  f'<path d="{sm(ell(610, 520, 24, 24, 10), n=3)}" fill="{OCHRE}"/></g>')
    for (x, w, top) in _logs():
        p.line([(x, 560), (x + 2, 1160)], 2.4, 0.6, ink=PAPER)
    return p.svg()


# ################################################################ PLAN 2 : les roubles chassés, reste l'idée
ROUND_HAT_SIL = [(486, 262), (500, 190), (560, 160), (630, 176), (650, 250), (696, 262), (690, 286), (470, 292), (462, 270)]


def rubles_bg():
    """Une table vue d'en haut, ocre tramée ; le fond au-dessus est hachuré sur les bords."""
    p = Pen(41031)
    p.raw(paper_rect())
    for x0, x1 in ((-20, 150), (930, 1100)):
        p.raw(f'<path d="{poly([(x0, -10), (x1, -10), (x1, 520), (x0, 520)])}" fill="url(#hatch2)" opacity="0.4"/>')
    top = [(-20, 520), (W + 20, 508), (W + 20, H + 20), (-20, H + 20)]
    p.raw(f'<path d="{p.hand(top, 2, True)}" fill="{OCHRE}" opacity="0.38" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(top, 2, True)}" fill="url(#dots2)" opacity="0.5"/>')
    p.line([(-10, 520), (400, 514), (800, 520), (W + 10, 508)], 8, 1.6)
    for k in range(5):                      # fil du bois
        y = 640 + k * 150
        p.line([(40, y), (320, y - 4), (700, y + 3), (1040, y - 2)], 2, 1.2, ink=INK)
    p.raw(grain())
    return p.svg()


def _folded_paper(p, cx, cy, glow):
    """La page de son cahier, avec le bicorne qu'il y a griffonné : l'idée (Napoléon), pas l'argent."""
    if glow > 0:
        p.raw(f'<path d="{p.hand(ell(cx, cy, 250 + 120 * glow, 190 + 90 * glow, 30), 3, True)}" fill="{PAPER}" opacity="{0.9 * glow:.2f}" filter="url(#spk)"/>')
    sheet = [(cx - 170, cy - 130), (cx + 160, cy - 142), (cx + 176, cy + 124), (cx - 158, cy + 136)]
    p.raw(f'<path d="{p.hand(sheet, 1, True)}" fill="{PAPER}" stroke="{INK}" stroke-width="6" stroke-linejoin="round" transform="translate({DX},{DY})" opacity="0.35"/>')
    p.el(p.hand(sheet, 1, True), PAPER, True, 6)
    for k in range(5):                                   # lignes d'écriture
        yy = cy + 10 + k * 22
        p.line([(cx - 140, yy), (cx - 40 + (k % 2) * 40, yy - 3 + (k % 3)), (cx + 120 - (k % 3) * 30, yy - 2)], 2.2, 0.9)
    k_ = 0.62                                            # le bicorne, dessiné en haut de la page
    p.raw(f'<g transform="translate({cx - 610 * k_:.0f} {cy - 90 - 520 * k_:.0f}) scale({k_})">')
    p.raw(f'<path d="{p.hand(BICORNE, 1, True)}" fill="{INK}"/>')
    p.raw(f'<path d="{sm(ell(610, 520, 24, 24, 10), n=3)}" fill="{OCHRE}"/>')
    p.raw('</g>')


def rubles(t):
    """Un doigt chasse les roubles, un à un, hors du cadre ; ne reste que la feuille pliée au cachet rouge,
    qui s'éclaire (t de 0 à 1)."""
    p = Pen(4113)
    e = ease(t)
    _folded_paper(p, 560, 710, max(0.0, (t - 0.55) / 0.45))
    x0s = [250, 360, 470, 580, 690, 800, 900]
    for j, x0 in enumerate(x0s):               # chaque pièce part d'un coup sec, l'une après l'autre
        u = max(0.0, (t - 0.04 - 0.085 * (6 - j)) / 0.45)
        d = 1500 * u * u
        cx = x0 - d
        cy = 960 + [8, -10, 14, -4, 10, -12, 4][j]
        if cx < -90:
            continue
        if d > 6:
            for q in range(3):
                p.line([(cx + 70 + q * 30, cy - 12 + q * 12), (cx + 150 + q * 40 + d * 0.15, cy - 12 + q * 12)], 3, 0.4)
        _coin(p, cx, cy + 14, 62, 22)
        _coin(p, cx, cy, 62, 22)
    p.raw(grain())
    return p.svg()


# ################################################################ PLAN 11 : l'ombre de l'homme à la hache sous le manteau
def street_wall_bg():
    p = Pen(51011)
    p.raw(f'<rect width="{W}" height="{H}" fill="{OCHRE}"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#dots2)" opacity="0.5"/>')
    p.raw(f'<path d="{p.hand(ell(640, 560, 520, 700, 30), 4, True)}" fill="{PAPER}" opacity="0.45" filter="url(#spk)"/>')
    for k in range(9):                      # joints du crépi
        y = 120 + k * 150
        p.line([(-10, y), (360, y + 6), (700, y - 4), (W + 10, y + 2)], 2.2, 1.4, ink=INK)
    p.raw(grain())
    return p.svg()


def coat_shadow(i):
    """L'ombre portée d'un homme de profil qui marche, chapeau rond, long manteau ; la hache cachée dessous
    dépasse derrière, au bas du manteau : on ne voit que son fer (frémissement + un pas)."""
    p = Pen(5112)
    st = [-1, 0, 1, 0][i % 4]
    p.raw('<g opacity="0.92">')
    # jambes (un pas)
    p.raw(f'<path d="{taper_d([(520, 1180), (500 + 26 * st, 1380)], 92, "x")}" fill="{INK}"/>')
    p.raw(f'<path d="{taper_d([(640, 1180), (700 - 26 * st, 1380)], 92, "x")}" fill="{INK}"/>')
    p.raw(f'<path d="{p.hand([(660 - 26 * st, 1356), (790 - 26 * st, 1366), (792 - 26 * st, 1392), (672 - 26 * st, 1392)], 1, True)}" fill="{INK}"/>')
    # manteau : dos, épaule, plis, pan devant ouvert vers l'avant
    coat = [(470, 410), (390, 470), (352, 640), (330, 900), (290, 1100), (300, 1220), (520, 1236), (780, 1224),
            (800, 1120), (760, 900), (760, 640), (730, 520), (660, 430)]
    p.raw(f'<path d="{p.hand(coat, 1.6, True)}" fill="{INK}"/>')
    # bras qui pend devant
    p.raw(f'<path d="{taper_d([(690, 560), (724, 800), (700, 1000)], 80, "x")}" fill="{INK}"/>')
    # tête de profil (nez à droite), chapeau rond
    head = [(500, 300), (520, 250), (580, 240), (632, 262), (640, 300), (676, 340), (638, 356), (634, 400), (596, 424), (520, 410), (480, 360)]
    p.raw(f'<path d="{p.hand(head, 1, True)}" fill="{INK}"/>')
    p.raw(f'<path d="{p.hand(ROUND_HAT_SIL, 1, True)}" fill="{INK}"/>')
    # la hache : le manche sort du dos du manteau, le fer pend derrière (forme nette : poll carré, lame évasée)
    E = (170, 1160)
    u = (-0.543, 0.839)
    n = (0.839, 0.543)
    def Q(a_, b_):
        return (E[0] + n[0] * a_ + u[0] * b_, E[1] + n[1] * a_ + u[1] * b_)
    p.raw(f'<path d="{taper_d([(360, 860), (260, 1010), E], 34, "x")}" fill="{INK}"/>')
    blade = [Q(40, -36), Q(40, 40), Q(-30, 56), Q(-110, 120), Q(-130, 0), Q(-104, -90), Q(-30, -50)]
    p.raw(f'<path d="{p.hand(blade, 0.6, True)}" fill="{INK}"/>')
    p.raw('</g>')
    # le manche et la bosse sous la toile : traits clairs
    p.line([(360, 860), (420, 780), (470, 700)], 3, 0.8, ink=OCHRE)
    p.line([Q(-110, 110), Q(-124, 0), Q(-100, -84)], 5, 0.6, ink=OCHRE)
    p.line([(560, 700), (560, 1130)], 2.4, 1, ink=OCHRE)
    p.raw(grain())
    return p.svg()


# ################################################################ tous les plans
def plans():
    P = {f"d{k}": [] for k in range(1, 32)}
    # plan 1 (1,4 s, once) : l'ombre entre par la droite et coupe le visage en deux -> 12 images
    gb = garret_face_bg()
    n = 12
    for i, s in enumerate(once_seeds(n)):
        t = min(1.0, i / (n - 3))          # les 3 dernières images tiennent la coupure au milieu
        P["d1"].append([doc(gb, s, False, wob=4.5), doc(shadow_sweep(t), s, False, wob=4.5),
                        doc(raskol_cut(t), s, True, (14, 18, 12, 0.36))])
    # plan 2 (une fois, 2,1 s) : la balance, l'argent monte, l'idée (le papier) l'emporte -> 16 images
    n = 16
    bb = rubles_bg()
    for i, s in enumerate(once_seeds(n)):
        t = min(1.0, i / (n - 4))          # les 4 dernières images tiennent la position finale
        P["d2"].append([doc(bb, s, False, wob=4.5), doc(rubles(t), s, True, (14, 18, 10, 0.4))])
    # plans 3 et 4 (boucle)
    pb, cb = precinct_bg(), city_bg()
    for i, s in enumerate(SEEDS[:4]):
        P["d3"].append([doc(pb, s, False, wob=4.5), doc(cuffs(i), s, True, (14, 18, 10, 0.4))])
        P["d4"].append([doc(cb, s, False, wob=4.5), doc(heat_haze(i), s, False, wob=4.5), doc(heat_sun(i), s, True, (12, 14, 10, 0.3))])
    # plans 5, 6, 8, 9, 10, 11 (boucle)
    b5, b6, b8, b9, b10, b11 = garret_bed_bg(), desk_night_bg(), pawn_room_bg(), haymarket_bg(), lodge_bg(), street_wall_bg()
    for i, s in enumerate(SEEDS[:4]):
        P["d5"].append([doc(b5, s, False, wob=4.5), doc(lying(i), s, True, (14, 18, 10, 0.36))])
        P["d6"].append([doc(b6, s, False, wob=4.5), doc(writing(i), s, True, (12, 16, 10, 0.34))])
        P["d8"].append([doc(b8, s, False, wob=4.5), doc(old_woman(i), s, True, (14, 18, 10, 0.36))])
        P["d9"].append([doc(b9, s, False, wob=4.5), doc(crowd(i), s, False, wob=4.5), doc(raskol_crowd(i), s, True, (14, 18, 10, 0.36))])
        P["d11"].append([doc(b11, s, False, wob=4.5), doc(coat_shadow(i), s, False, wob=4.5)])
    # plan 10 (0,8 s, une fois) : la hache décrochée de son clou -> 6 images, les 2 dernières tiennent
    for i, s in enumerate(once_seeds(6)):
        P["d10"].append([doc(b10, s, False, wob=4.5), doc(axe_take(min(1.0, i / 4)), s, False, wob=4.5)])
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
    # plan 12 (une fois) : l'ombre monte vers le palier
    n = 9
    for i, s in enumerate(once_seeds(n)):
        t = min(1.0, i / (n - 2))
        P["d12"].append([doc(stair_landing(t), s, False, wob=4.5)])
    # plans 14 et 16 (une fois) : la porte et la hache
    b14, b16 = door_chain_bg(), crac_flat()
    for key, bg, fn, n, st in (("d14", b14, door_opening, 8, None), ("d16", b16, crac, 6, (14, 18, 10, 0.4))):
        for i, s in enumerate(once_seeds(n)):
            t = min(1.0, i / (n - 2))
            top = doc(fn(t), s, True, st) if st else doc(fn(t), s, False, wob=4.5)
            P[key].append([doc(bg, s, False, wob=4.5), top])
    # plan 19 (1,1 s calé, une fois) : il traverse la porte cochère -> 9 images
    b19 = archway_bg()
    n = 9
    for i, s in enumerate(once_seeds(n)):
        P["d19"].append([doc(b19, s, False, wob=4.5), doc(runner(i / (n - 1), i), s, False, wob=4.5)])
    # plan 20 (3,2 s calé, une fois) : la bourse sous la pierre, puis l'herbe pousse -> 24 images
    b20 = courtyard_bg()
    n = 24
    for i, s in enumerate(once_seeds(n)):
        t = min(1.0, i / (n - 2))
        P["d20"].append([doc(b20, s, False, wob=4.5), doc(hide_loot(t), s, True, (14, 18, 10, 0.36)), doc(grass_grow(t), s, False, wob=4.5)])
    # plans 21, 22, 24 (boucle)
    b22, b24 = office_bg(), sonia_room_bg()
    for i, s in enumerate(SEEDS[:5]):
        P["d21"].append([doc(fever_bg(i), s, False, wob=4.5), doc(curled(i), s, True, (14, 18, 10, 0.4))])
        P["d24"].append([doc(b24, s, False, wob=4.5), doc(candle_flame(i, k_=1.5), s, False, wob=4.5),
                         doc(sonia_seated(i), s, True, (12, 16, 10, 0.34)), doc(raskol_seated(i), s, True, (12, 16, 10, 0.34))])
    for i, s in enumerate(SEEDS[:4]):
        P["d22"].append([doc(b22, s, False, wob=4.5), doc(porphyre(i), s, True, (14, 18, 10, 0.36)), doc(smoke(i, 336, 776, h=560), s, False, wob=4.5)])
    # plan 23 (3,4 s calé, une fois) : le verre se fend -> 26 images
    b23 = interrogation_bg()
    n = 26
    for i, s in enumerate(once_seeds(n)):
        t = min(1.0, i / (n - 3))
        P["d23"].append([doc(b23, s, False, wob=4.5), doc(cracking(t), s, True, (14, 18, 12, 0.36)),
                         doc(drift_smoke(t), s, False, wob=4.5), doc(judge_hand(t), s, True, (16, 20, 12, 0.4))])
    # plan 25 (5,2 s calé, une fois) : la main de Sonia vient se poser, le tremblement s'éteint -> 40 images
    b25 = table_close_bg()
    n = 40
    for i, s in enumerate(once_seeds(n)):
        t = i / (n - 1)
        P["d25"].append([doc(b25, s, False, wob=4.5), doc(his_hand(t, i), s, True, (14, 18, 10, 0.36)), doc(her_hand(t), s, True, (14, 18, 10, 0.36))])
    # plan 26 (4,0 s, une fois) : l'ombre assise s'affaisse, la tête dans les mains, puis la chandelle s'éteint -> 32 images
    b26 = confession_bg()
    n = 32
    for i, s in enumerate(once_seeds(n)):
        k = ease(min(1.0, i / 20))
        fl = max(0.0, 1 - max(0.0, (i - 19) / 6))
        sm_ = max(0.0, min(1.0, (i - 24) / 6))
        P["d26"].append([doc(b26, s, False, wob=4.5), doc(man_shadow(k, fl, sm_), s, False, wob=4.5)])
    # plan 27 (6,2 s, une fois) : il s'agenouille puis se penche jusqu'aux pavés -> 44 images
    n = 44
    for i, s in enumerate(once_seeds(n)):
        t = i / (n - 1)
        z = 1.0 - 0.58 * ease(max(0.0, min(1.0, (t - 0.12) / 0.88)))     # zoom arrière : de plus en plus de monde
        P["d27"].append([doc(cobbles_bg(z), s, False, wob=4.5), doc(crowd_top(i, z), s, False, wob=4.5), doc(raskol_kneel(t, i, z), s, True, (14, 18, 10, 0.36))])
    # plan 28 (1,6 s, une fois) : il monte les marches et passe la porte -> 12 images
    b28 = precinct_door_bg()
    n = 12
    for i, s in enumerate(once_seeds(n)):
        P["d28"].append([doc(b28, s, False, wob=4.5), doc(enters(i / (n - 1), i), s, True, (10, 14, 10, 0.3))])
    # plans 29 et 30 (boucle)
    b29, b30 = steppe_bg(), river_bg()
    for i, s in enumerate(SEEDS[:5]):
        P["d29"].append([doc(b29, s, False, wob=4.5), doc(steppe_life(i), s, False, wob=4.5)])
        P["d30"].append([doc(feet_bg(), s, False, wob=4.5), doc(feet(i), s, True, (14, 18, 10, 0.36))])
    # plan 31 (4,8 s, une fois, tenu à la fin jusqu'à la boucle) : bicorne -> bonnet de forçat -> 40 images
    b31 = palisade_bg()
    n = 40
    for i, s in enumerate(once_seeds(n)):
        t = min(1.0, i / (n - 9))
        P["d31"].append([doc(b31, s, False, wob=4.5), doc(convict_shadow(t), s, False, wob=4.5)])
    return P


if __name__ == "__main__":
    draft = "--brouillon" in _args
    only = [a for i, a in enumerate(_args) if not a.startswith("--") and (i == 0 or _args[i - 1] != "--scripts")]
    P = plans()
    if only:
        P = {k: v for k, v in P.items() if k in only}
    print(make_plans(P, "out", "img", draft=draft, book=BOOK))
