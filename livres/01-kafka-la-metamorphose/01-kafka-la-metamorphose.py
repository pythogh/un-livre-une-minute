#!/usr/bin/env python3
"""La Métamorphose (N° 01) : plans 8 à 14. Encres orange #ff6c2f + vert #00a35a, mode normal.
Règle du livre : Gregor mi-homme mi-insecte (tête humaine, carapace verte, pattes articulées), des pattes partout.

  8  les mandibules tournent la clé (liquide brun qui goutte)
  9  le chef s'enfuit dans l'escalier, le haut-de-forme s'envole
  10 la mère s'effondre, la cafetière se renverse
  11 la canne du père, Gregor coincé dans la porte (4 images, secousse)
  12 onomatopée « BLAM ! » sur aplat orange (la porte claque)
  13 les mains de Grete, l'assiette avariée sur le journal, les mouches
  14 Gregor suspendu au plafond, tête en profil perdu (au montage : rotation lente à 180°)

  22 « … » : bulle de silence sur aplat orange texturé (4 images, les points s'écrivent)

Les plans 1 à 7 et 27 ont été dessinés dans d'autres conversations : leur code n'est pas dans ce fichier
(ce script ne réécrit jamais leurs images).

Lancer depuis la racine du dépôt :
    python livres/01-kafka-metamorphose/kafka_metamorphose.py --brouillon p13   mise au point, planche out/brouillon.jpg
    python livres/01-kafka-metamorphose/kafka_metamorphose.py p8 p9             rendu définitif dans img/
    python livres/01-kafka-metamorphose/kafka_metamorphose.py                   tous les plans de ce fichier
Option : --scripts <dossier> si les outils ne sont pas dans ../../outils.
"""
import math, random, os, sys
_args = sys.argv[1:]
_here = os.path.dirname(os.path.abspath(__file__))
_sd = _args[_args.index("--scripts") + 1] if "--scripts" in _args else next(
    (d for d in (os.path.join(_here, "..", "..", "outils"), os.path.join(os.getcwd(), "outils"), os.path.join(os.getcwd(), "scripts")) if os.path.exists(os.path.join(d, "riso.py"))), "outils")
sys.path.insert(0, _sd)
import riso as R
R.use_palette(c1="#ff6c2f", c2="#00a35a")
from riso import *
from render import make_plans, contact_sheet
BOOK = "01-kafka-la-metamorphose"   # images : img/01-kafka-la-metamorphose/01-kafka-la-metamorphose-pNN_<k>.jpg


def G(p, a, cx, cy, dx=0, dy=0):
    p.raw(f'<g transform="translate({dx},{dy}) rotate({a} {cx} {cy})">')


def END(p):
    p.raw('</g>')


def fly(p, x, y, s=1.0, a=0):
    p.raw(f'<g transform="translate({x},{y}) rotate({a}) scale({s})">'
          f'<ellipse cx="-9" cy="-12" rx="9" ry="14" transform="rotate(-30 -9 -12)" fill="{WHITE}" stroke="{INK}" stroke-width="2.4"/>'
          f'<ellipse cx="9" cy="-12" rx="9" ry="14" transform="rotate(30 9 -12)" fill="{WHITE}" stroke="{INK}" stroke-width="2.4"/>'
          f'<ellipse cx="0" cy="0" rx="9" ry="12" fill="{INK}"/><circle cx="0" cy="-12" r="6" fill="{INK}"/></g>')


# ================================================================ PLAN 8 : les mandibules sur la clé
KX, KY = 430, 880          # trou de serrure
BX, BY = 430, 560          # anneau de la clé


def door8():
    p = Pen(81)
    p.raw(paper_rect())
    p.raw(f'<rect width="{W}" height="{H}" fill="{C2}" transform="translate({DX},{DY})" filter="url(#spk)"/>')
    for k in range(14):
        x = 30 + k * 62
        p.line([(x, -20), (x + 14, 300), (x - 8, 700), (x + 10, 1100), (x, H + 20)], 2, 3)
    p.el(p.hand([(90, 60), (760, 60), (760, 330), (90, 330)], 2, True), None, True, 6, base=False)
    p.el(p.hand([(120, 90), (730, 90), (730, 300), (120, 300)], 2, True), None, True, 3, base=False)
    p.el(p.hand([(90, 1160), (760, 1160), (760, 1420), (90, 1420)], 2, True), None, True, 6, base=False)
    p.el(p.hand([(820, -20), (W + 20, -20), (W + 20, H + 20), (820, H + 20)], 1.2, True), "url(#dots1)", True, 6, offset=False)
    p.raw(f'<rect x="830" width="260" height="{H}" fill="url(#wall)" opacity="0.8"/>')
    p.line([(800, -20), (806, H + 20)], 10, 1.4)
    plate = [(KX - 74, KY - 170), (KX + 74, KY - 170), (KX + 86, KY + 230), (KX - 86, KY + 230)]
    p.el(p.hand(plate, 1.4, True), C1, True, 7)
    p.raw(f'<path d="{p.hand(plate, 1.4, True)}" fill="url(#hatch2)" opacity="0.35"/>')
    for y in (KY - 136, KY + 196):
        p.raw(f'<circle cx="{KX}" cy="{y}" r="11" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>')
        p.line([(KX - 7, y), (KX + 7, y)], 3, 0.3)
    p.el(p.hand([(KX + 40, KY + 90), (KX + 300, KY + 70), (KX + 310, KY + 120), (KX + 44, KY + 140)], 1.0, True), C1, True, 6)
    p.raw(grain())
    return p.svg()


def jaws8(pose):
    p = Pen(82)
    a = -10 if pose else 6
    G(p, a, KX, KY)
    # la clé, grande et lisible : tige dans la serrure, anneau orange, jour vert
    p.el(p.hand([(KX - 18, KY + 10), (KX + 18, KY + 10), (KX + 16, BY + 80), (KX - 16, BY + 80)], 0.6, True), C1, True, 6)
    p.el(p.hand([(KX - 40, KY - 60), (KX + 40, KY - 60), (KX + 36, KY - 36), (KX - 36, KY - 36)], 0.6, True), C1, True, 5)
    p.el(p.hand(ell(BX, BY, 104, 96, 22), 1.0, True), C1, True, 8)
    p.el(p.hand(ell(BX, BY, 46, 40, 14), 0.6, True), None, True, 5, base=False)
    p.raw(f'<path d="{sm(ell(BX, BY, 46, 40, 14), n=4)}" fill="{C2}"/>')
    p.line([(BX - 74, BY - 40), (BX - 40, BY - 76)], 8, 0.4, ink=WHITE)
    # bouche de Gregor qui entre par la droite : joue rayée, moustache fine
    p.el(p.hand([(1140, 260), (930, 300), (860, 420), (850, 560), (900, 700), (1000, 800), (1140, 820)], 1.6, True), "url(#hatch2)", True, 7, offset=False)
    p.raw(f'<path d="{p.hand([(1140, 420), (960, 430), (900, 520), (940, 640), (1140, 660)], 1.2, True)}" fill="{INK}"/>')
    p.raw(f'<path d="{sm([(880, 380), (930, 360), (1000, 372), (960, 392), (910, 398)], n=4)}" fill="{INK}"/>')
    p.raw(f'<path d="{sm([(1000, 372), (1070, 356), (1140, 368), (1080, 392), (1030, 394)], n=4)}" fill="{INK}"/>')
    # deux mandibules en corne, noires, qui pincent l'anneau en haut et en bas
    jaws = ([(990, 470), (840, 400), (680, 380), (540, 420), (446, 470)],
            [(990, 610), (840, 690), (680, 712), (540, 690), (446, 650)])
    for k, cl in enumerate(jaws):
        d = taper_d(cl, 96, "start")
        p.silhouette_fill(d, back=C2, back_shift=(1.2, 0.9))
        p.line([(q[0], q[1] + (-14 if k == 0 else 14)) for q in cl[1:4]], 6, 0.8, ink=WHITE)
        for j in range(5):   # dents sur le bord intérieur
            t = 0.25 + j * 0.13
            i0 = int(t * (len(cl) - 1)); f = t * (len(cl) - 1) - i0
            x = cl[i0][0] + (cl[i0 + 1][0] - cl[i0][0]) * f
            y = cl[i0][1] + (cl[i0 + 1][1] - cl[i0][1]) * f
            sgn = 1 if k == 0 else -1
            w = 96 * (1 - t) ** 0.6 * 0.5
            p.raw(f'<path d="M{x - 12:.1f},{y + sgn * (w - 4):.1f} L{x:.1f},{y + sgn * (w + 22):.1f} L{x + 12:.1f},{y + sgn * (w - 4):.1f} Z" fill="{INK}"/>')
    END(p)
    # le liquide brun qui coule sur la clé et goutte
    for (x, y, r) in ((KX + 34, BY + 150 + pose * 30, 15), (KX + 22, KY - 80 + pose * 50, 11), (KX + 40, KY + 120 + pose * 40, 9)):
        dr = [(x, y - r * 2.4), (x + r, y), (x, y + r), (x - r, y)]
        p.raw(f'<path d="{sm(dr, n=5)}" fill="{C1}" transform="translate({DX},{DY})"/><path d="{sm(dr, n=5)}" fill="{INK}"/>')
    motion_lines(p, [((BX - 190, BY - 150), (BX - 240, BY - 190)), ((BX - 210, BY - 40), (BX - 270, BY - 44)), ((BX - 190, BY + 80), (BX - 240, BY + 116))], 7)
    return p.svg()


# ================================================================ PLAN 9 : le chef s'enfuit
def stair9():
    p = Pen(91)
    p.raw(paper_rect())
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#dots1)" filter="url(#spk)"/>')
    # cage d'escalier orange qui plonge
    well = [(260, 420), (980, 420), (1100, 1400), (120, 1400)]
    p.el(p.hand(well, 1.6, True), C1, True, 6, offset=False)
    for k in range(10):   # marches
        y = 520 + k * 92
        x0, x1 = 250 - k * 14, 990 + k * 12
        p.line([(x0, y), (x1, y)], 3, 1.6)
        p.raw(f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="22" fill="url(#hatch2)" opacity="0.7"/>')
    # rampe et balustres
    rail = [(860, 300), (930, 600), (1000, 900), (1080, 1240)]
    for k in range(9):
        t = k / 8
        x = 860 + (1080 - 860) * t
        y = 300 + (1240 - 300) * t
        p.line([(x, y), (x - 6, y + 260)], 6, 1)
    p.line(rail, 18, 1.4)
    p.line([(r[0] - 6, r[1] + 10) for r in rail], 4, 1, ink=WHITE)
    # palier : mur du haut, papier peint, applique
    p.el(p.hand([(-20, -20), (W + 20, -20), (W + 20, 420), (-20, 420)], 1.4, True), None, True, 5)
    p.raw(f'<rect width="{W}" height="420" fill="url(#wall)" opacity="0.75"/>')
    p.fill(p.hand([(-20, -20), (W + 20, -20), (W + 20, 46), (-20, 46)], 1.5, True), C2)
    p.line([(-10, 46), (W + 10, 46)], 5, 1.2)
    p.el(p.hand(ell(200, 220, 46, 70, 16), 1.0, True), C2, True, 5)
    p.line([(200, 290), (200, 340)], 6)
    # porte de l'appartement, à gauche
    p.el(p.hand([(-20, 120), (120, 140), (120, 1400), (-20, 1400)], 1.2, True), C2, True, 7)
    p.raw(grain())
    return p.svg()


def runner9(pose):
    p = Pen(92)
    cx, by, u = 560, 1080, 86
    s = 1 if pose else -1
    head = ell(cx, by - 7.6 * u, 0.58 * u, 0.66 * u, 14)
    torso = [(cx - 0.34 * u, by - 7.0 * u), (cx + 0.34 * u, by - 7.0 * u), (cx + 1.1 * u, by - 6.6 * u), (cx + 1.0 * u, by - 5.0 * u),
             (cx + 0.9 * u, by - 3.6 * u), (cx - 0.9 * u, by - 3.6 * u), (cx - 1.0 * u, by - 5.0 * u), (cx - 1.1 * u, by - 6.6 * u)]
    tails = [(cx - 0.9 * u, by - 3.8 * u), (cx + 0.9 * u, by - 3.8 * u), (cx + (1.5 + 0.2 * s) * u, by - 2.4 * u), (cx + 0.5 * u, by - 2.7 * u),
             (cx, by - 2.2 * u), (cx - 0.5 * u, by - 2.7 * u), (cx - (1.5 - 0.2 * s) * u, by - 2.4 * u)]
    legs = [[(cx - 0.42 * u, by - 3.4 * u), (cx - 0.7 * u, by - 1.9 * u + s * 0.4 * u), (cx - 0.5 * u, by - 0.3 * u + s * 0.7 * u)],
            [(cx + 0.42 * u, by - 3.4 * u), (cx + 0.7 * u, by - 1.9 * u - s * 0.4 * u), (cx + 0.5 * u, by - 0.3 * u - s * 0.7 * u)]]
    arms = [[(cx - 1.0 * u, by - 6.4 * u), (cx - 1.9 * u, by - 7.3 * u - s * 0.3 * u), (cx - 2.2 * u, by - 8.4 * u - s * 0.3 * u)],
            [(cx + 1.0 * u, by - 6.4 * u), (cx + 1.9 * u, by - 7.4 * u + s * 0.3 * u), (cx + 2.4 * u, by - 8.3 * u + s * 0.3 * u)]]

    def body(col, tr=""):
        q = f'<g{tr}>'
        q += f'<path d="{sm(head, n=4)}" fill="{col}"/><path d="{p.hand(torso, 0.6, True)}" fill="{col}"/><path d="{p.hand(tails, 0.6, True)}" fill="{col}"/>'
        for lg in legs:
            q += f'<path d="{sm(lg, False, n=4)}" fill="none" stroke="{col}" stroke-width="{0.6 * u:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
            fx, fy = lg[-1]
            q += f'<path d="{sm(ell(fx, fy + 4, 0.38 * u, 0.2 * u, 10), n=3)}" fill="{col}"/>'
        for a in arms:
            q += f'<path d="{sm(a, False, n=4)}" fill="none" stroke="{col}" stroke-width="{0.42 * u:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
            hx, hy = a[-1]
            q += f'<circle cx="{hx}" cy="{hy}" r="{0.28 * u:.1f}" fill="{col}"/>'
        return q + '</g>'
    G(p, 7, cx, by)
    p.raw(body(C1, f' transform="translate({-DX * 1.3},{-DY * 0.6})" filter="url(#spk)"'))
    p.raw(body(INK))
    # col blanc qui dépasse, nuque
    p.line([(cx - 0.3 * u, by - 7.0 * u), (cx + 0.3 * u, by - 7.0 * u)], 7, 0.4, ink=WHITE)
    END(p)
    # le haut-de-forme qui s'envole
    hx, hy = 470 + pose * 16, 170 - pose * 22
    hat = [(hx - 70, hy + 70), (hx + 70, hy + 70), (hx + 56, hy + 56), (hx + 46, hy + 56), (hx + 44, hy - 60), (hx - 42, hy - 60), (hx - 44, hy + 56), (hx - 56, hy + 56)]
    hat = rot(hat, hx, hy, -24 - pose * 10)
    p.raw(f'<path d="{p.hand(hat, 0.8, True)}" fill="{C1}" transform="translate({-DX},{-DY * 0.6})"/><path d="{p.hand(hat, 0.8, True)}" fill="{INK}"/>')
    motion_lines(p, [((hx + 110, hy + 120), (hx + 160, hy + 170)), ((hx + 60, hy + 150), (hx + 90, hy + 210)), ((hx - 40, hy + 150), (hx - 50, hy + 214))], 6)
    motion_lines(p, [((cx - 330, 600), (cx - 400, 590)), ((cx - 320, 700), (cx - 410, 704)), ((cx + 330, 560), (cx + 400, 548)), ((cx + 340, 660), (cx + 420, 664))], 7)
    # une patte de Gregor qui se tend depuis la porte
    leg_seg(p, rot([(-60, 560), (110, 610), (220, 700), (300, 760)], -60, 560, 6 if pose else -4), [44, 30, 18])
    return p.svg()


# ================================================================ PLAN 10 : la mère s'effondre
def table10():
    p = Pen(101)
    p.raw(paper_rect())
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#dots1)" filter="url(#spk)"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#wall)" opacity="0.8"/>')
    p.fill(p.hand([(-10, -10), (W + 10, -10), (W + 10, 60), (-10, 60)], 1.5, True), C2)
    p.line([(-10, 60), (W + 10, 60)], 5, 1.2)
    # fenêtre et rideau vert, à droite
    p.el(p.hand([(700, 140), (980, 140), (980, 600), (700, 600)], 1.2, True), "url(#dots2)", True, 6, offset=False)
    p.line([(840, 140), (840, 600)], 5); p.line([(700, 370), (980, 370)], 5)
    for k in range(6):
        p.line([(730 + k * 44, 170 + (k % 3) * 40), (722 + k * 44, 200 + (k % 3) * 40)], 3, 0.4)
    p.el(p.hand([(940, 100), (1100, 100), (1100, 760), (960, 720), (1000, 400)], 1.4, True), C2, True, 6)
    for k in range(3):
        p.line([(990 + k * 32, 120), (1010 + k * 30, 420), (1000 + k * 34, 700)], 2.6, 1.6)
    # la table du petit-déjeuner, nappe blanche
    top = [(-20, 860), (W + 20, 820), (W + 20, 940), (-20, 980)]
    p.el(p.hand(top, 1.4, True), None, True, 6)
    p.el(p.hand([(-20, 980), (W + 20, 940), (W + 20, 1400), (-20, 1400)], 1.6, True), "url(#hatch1)", True, 6, offset=False)
    for k in range(9):
        x = 40 + k * 128
        p.line([(x, 975 - k * 4), (x + 10, 1240), (x - 6, 1400)], 3, 2)
    # tasses, soucoupes, pot de lait, et la tache de café qui s'étale
    for (x, y) in ((990, 836),):
        p.el(p.hand(ell(x, y + 8, 80, 22, 14), 0.8, True), None, True, 4)
        p.el(p.hand([(x - 44, y - 64), (x + 44, y - 64), (x + 34, y + 4), (x - 34, y + 4)], 0.8, True), C1, True, 5)
        p.el(p.hand(ell(x, y - 64, 44, 12, 12), 0.6, True), "url(#dots2)", True, 3.5, offset=False)
        p.raw(f'<path d="M{x + 40},{y - 50} q34,6 22,34 q-8,8 -24,4" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>')
    stain = [(40, 910), (140, 890), (260, 902), (320, 930), (280, 970), (180, 990), (70, 970), (20, 940)]
    p.raw(f'<path d="{sm(stain, n=5)}" fill="{C1}" transform="translate({DX},{DY})" filter="url(#spk)"/><path d="{sm(stain, n=5)}" fill="{INK}" opacity="0.88"/>')
    p.raw(f'<path d="{sm([(290, 940), (320, 970), (312, 1070), (300, 1100), (290, 1060), (280, 970)], n=4)}" fill="{INK}" opacity="0.88"/>')
    p.raw(grain())
    return p.svg()


def mother10(pose):
    p = Pen(102)
    fx, fy = 300, 1150               # point d'appui : les pieds
    a = 50 + pose * 6

    def figure():
        hd = (fx + 26, fy - 700)
        shapes = []
        shapes.append(sm(ell(hd[0], hd[1], 50, 60, 14), n=4))
        shapes.append(sm(ell(hd[0] - 52, hd[1] - 28, 36, 34, 12), n=4))            # chignon
        shapes.append(sm([(hd[0] + 46, hd[1] - 6), (hd[0] + 68, hd[1] + 16), (hd[0] + 48, hd[1] + 26)], n=3))  # nez
        shapes.append(poly([(fx + 6, fy - 650), (fx + 40, fy - 650), (fx + 46, fy - 600), (fx, fy - 600)]))
        bod = [(fx - 56, fy - 610), (fx + 62, fy - 610), (fx + 92, fy - 540), (fx + 50, fy - 430), (fx - 44, fy - 430), (fx - 70, fy - 530)]
        shapes.append(p.hand(bod, 0.6, True))
        sk = [(fx - 50, fy - 440), (fx + 50, fy - 440), (fx + 150, fy - 250), (fx + 250, fy - 30), (fx + 180, fy + 6), (fx + 100, fy - 20),
              (fx + 20, fy + 10), (fx - 60, fy - 16), (fx - 150, fy + 8), (fx - 230, fy - 30), (fx - 140, fy - 250)]
        shapes.append(p.hand(sk, 1.0, True))
        return shapes
    arms = [[(fx - 40, fy - 590), (fx - 150, fy - 690 - pose * 20), (fx - 170, fy - 830 - pose * 30)],
            [(fx + 50, fy - 590), (fx + 160, fy - 680), (fx + 150, fy - 820 + pose * 20)]]
    p.raw(f'<g transform="translate({fx},{fy}) rotate({a}) scale(-0.82,0.82) translate({-fx},{-fy})">')
    sh = figure()
    q = "".join(f'<path d="{d}" fill="{C1}"/>' for d in sh)
    for ar in arms:
        q += f'<path d="{sm(ar, False, n=4)}" fill="none" stroke="{C1}" stroke-width="34" stroke-linecap="round" stroke-linejoin="round"/>'
    p.raw(f'<g transform="translate({-DX * 1.3},{-DY * 0.6})" filter="url(#spk)">{q}</g>')
    q = "".join(f'<path d="{d}" fill="{INK}"/>' for d in sh)
    for ar in arms:
        q += f'<path d="{sm(ar, False, n=4)}" fill="none" stroke="{INK}" stroke-width="34" stroke-linecap="round" stroke-linejoin="round"/>'
        hx, hy = ar[-1]
        q += f'<circle cx="{hx}" cy="{hy}" r="24" fill="{INK}"/>'
    p.raw(q)
    # volants du jupon : festons clairs sur l'ourlet
    for k in range(7):
        x = fx - 200 + k * 64
        p.raw(f'<path d="M{x},{fy - 34 + abs(k - 3) * 6} q32,26 64,0" fill="none" stroke="{WHITE}" stroke-width="5" stroke-linecap="round"/>')
    p.raw(f'<circle cx="{fx + 50}" cy="{fy - 708}" r="5" fill="{WHITE}"/>')   # boucle d'oreille
    END(p)
    for k, r in enumerate((560, 640)):
        arc = [(fx + r * math.sin(math.radians(t)), fy - r * math.cos(math.radians(t))) for t in (6, 16, 26)]
        p.line(arc, 6 - k, 0.8, dash="2 18")
    motion_lines(p, [((560, 380), (610, 340)), ((620, 450), (680, 430)), ((200, 420), (150, 390))], 7)
    return p.svg()


def pot10(pose):
    p = Pen(103)
    cx, cy = 230, 790
    ang = -78 - pose * 6
    G(p, ang, cx, cy)
    p.raw(f'<g transform="translate({cx},{cy}) scale(-0.8,0.8) translate({-cx},{-cy})">')
    spout = [(cx + 80, cy + 50), (cx + 150, cy + 10), (cx + 180, cy - 70), (cx + 230, cy - 120)]
    p.el(taper_d(spout, 44, "x"), None, True, 5)
    body = [(cx - 46, cy - 120), (cx + 46, cy - 120), (cx + 70, cy - 40), (cx + 106, cy + 60), (cx + 96, cy + 120), (cx - 96, cy + 120), (cx - 106, cy + 60), (cx - 70, cy - 40)]
    p.el(sm(body, n=6), C1, True, 6)
    p.raw(f'<path d="{sm(body, n=6)}" fill="url(#dots1b)" opacity="0.5"/>')
    p.el(p.hand(ell(cx, cy - 122, 50, 14, 14), 0.6, True), "url(#dots2)", True, 4, offset=False)
    p.el(p.hand(ell(cx, cy - 146, 16, 14, 10), 0.6, True), C2, True, 4)
    p.raw(f'<path d="M{cx - 74},{cy - 50} q-86,20 -60,120 q8,16 24,12" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>')
    p.line([(cx - 34, cy - 80), (cx - 56, cy + 80)], 7, 0.6, ink=WHITE)
    END(p)
    END(p)
    # le jet de café qui sort du bec et tombe sur la nappe
    tip = rot([(cx - 230 * 0.8, cy - 120 * 0.8)], cx, cy, ang)[0]
    jet = [tip, (tip[0] - 26, tip[1] + 40), (tip[0] - 20, tip[1] + 80), (tip[0] - 6 - pose * 6, 905)]
    p.raw(f'<path d="{taper_d(jet, 22, "x")}" fill="{C1}" transform="translate({DX},{DY})"/><path d="{taper_d(jet, 22, "x")}" fill="{INK}"/>')
    for k in range(4):
        p.raw(f'<circle cx="{tip[0] - 40 + k * 34}" cy="{884 - (k % 2) * 26 - pose * 10}" r="{7 - k}" fill="{INK}"/>')
    return p.svg()


# ================================================================ PLAN 11 : la canne du père
def door11():
    p = Pen(111)
    p.raw(paper_rect())
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#dots1)" filter="url(#spk)"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#wall)" opacity="0.8"/>')
    # la chambre de Gregor, noire derrière la porte
    room = [(260, 200), (880, 200), (880, 1250), (260, 1250)]
    p.raw(f'<path d="{p.hand(room, 1.2, True)}" fill="{INK}"/>')
    p.raw(f'<path d="{p.hand([(560, 260), (760, 260), (760, 560), (560, 560)], 1.0, True)}" fill="{C2}" opacity="0.55"/>')  # sa fenêtre au fond
    p.line([(660, 260), (660, 560)], 6, 1, ink=INK); p.line([(560, 410), (760, 410)], 6, 1, ink=INK)
    # chambranle blanc, battant vert ouvert à gauche
    p.line([(260, 1250), (260, 200), (880, 200), (880, 1250)], 22, 1.4, ink=WHITE)
    p.line([(236, 1270), (236, 176), (904, 176), (904, 1270)], 6, 1.4)
    p.line([(282, 1250), (282, 222), (858, 222), (858, 1250)], 4, 1.4)
    leaf = [(236, 176), (40, 120), (40, 1340), (236, 1270)]
    p.el(p.hand(leaf, 1.2, True), C2, True, 7)
    p.el(p.hand([(80, 210), (200, 230), (200, 650), (80, 640)], 1.0, True), None, True, 3)
    p.el(p.hand([(80, 730), (200, 740), (200, 1180), (80, 1210)], 1.0, True), None, True, 3)
    # parquet
    p.el(p.hand([(-20, 1250), (W + 20, 1250), (W + 20, H + 20), (-20, H + 20)], 1.4, True), "url(#hatch1)", True, 5, offset=False)
    # le journal tombé par terre
    p.el(p.hand([(860, 1270), (1060, 1250), (1080, 1330), (870, 1350)], 1.0, True), None, True, 4)
    for k in range(3):
        p.line([(880, 1284 + k * 18), (1050, 1268 + k * 18)], 2.4, 0.6)
    p.raw(grain())
    return p.svg()


def stuck11(pose):
    p = Pen(112)
    cx, cy = 560, 820
    G(p, -8 if pose else -3, cx, cy)
    shell = ell(cx, cy, 270, 330, 22)
    p.el(p.hand(shell, 1.6, True), C2, True, 8)
    for k in range(-4, 5):
        x = cx + k * 58
        h = math.sqrt(max(0, 270 ** 2 - (k * 58) ** 2)) * 1.1
        p.line([(x, cy - h), (x + k * 4, cy), (x, cy + h)], 3, 1.4)
    p.line([(cx - 200, cy - 180), (cx - 230, cy - 40)], 12, 1, ink=WHITE)
    for k in range(5):
        p.raw(f'<circle cx="{cx - 120 + k * 60}" cy="{cy + 110 + (k % 2) * 30}" r="5" fill="{INK}"/>')
    # flanc écorché contre le chambranle (la blessure du livre)
    p.raw(f'<path d="{sm([(cx + 250, cy - 120), (cx + 296, cy - 40), (cx + 290, cy + 80), (cx + 246, cy + 40), (cx + 262, cy - 40)], n=4)}" fill="{C1}" stroke="{INK}" stroke-width="4"/>')
    END(p)
    # pattes qui battent l'air
    sw = 10 if pose else -10
    for base, pts, ws in (((300, 700), [(200, 560), (110, 500), (60, 380)], [40, 26, 16]),
                          ((290, 900), [(170, 930), (90, 1040), (60, 1150)], [40, 26, 16]),
                          ((820, 700), [(920, 600), (990, 520), (1010, 400)], [40, 26, 16]),
                          ((830, 900), [(940, 950), (990, 1060), (1010, 1160)], [40, 26, 16])):
        leg_seg(p, rot([base] + pts, base[0], base[1], sw if base[0] < 540 else -sw), ws)
    # pantalon et chaussures de Gregor, en bas (mi-homme)
    for x in (480, 640):
        p.el(p.hand([(x - 44, 1080), (x + 44, 1080), (x + 40, 1250), (x - 40, 1250)], 0.8, True), "url(#hatch2)", True, 5, offset=False)
        p.raw(f'<path d="{sm(ell(x + 10, 1258, 64, 28, 12), n=4)}" fill="{INK}"/>')
    return p.svg()


def cane11(pose):
    p = Pen(113)
    # bras du père en manche noire, depuis le haut à droite ; la canne s'abat
    a = -28 if pose == 0 else 6
    sx, sy = 1060, 40
    G(p, a, 900, 200)
    sleeve = [(1180, -60), (1040, -100), (880, 160), (860, 260), (960, 300), (1120, 120)]
    p.raw(f'<path d="{p.hand(sleeve, 1.0, True)}" fill="{C1}" transform="translate({-DX * 1.3},{-DY * 0.6})" filter="url(#spk)"/><path d="{p.hand(sleeve, 1.0, True)}" fill="{INK}"/>')
    p.el(p.hand([(860, 250), (960, 290), (950, 320), (850, 284)], 0.6, True), None, True, 4)  # manchette
    fist = [(840, 280), (930, 310), (950, 380), (900, 420), (830, 400), (810, 330)]
    p.el(p.hand(fist, 1.0, True), "url(#dots1)", True, 6, offset=False)
    for k in range(3):
        p.line([(834 + k * 6, 330 + k * 24), (900 + k * 6, 344 + k * 22)], 4, 0.4)
    cane = [(900, 300), (380, 900)]
    p.line(cane, 24, 0.6)
    p.line([(880, 330), (400, 880)], 4, 0.6, ink=WHITE)
    p.raw(f'<path d="M{870},{300} q40,-90 100,-40" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round"/>')
    p.raw(f'<circle cx="380" cy="900" r="12" fill="{C1}" stroke="{INK}" stroke-width="4"/>')
    END(p)
    if pose:
        # impact
        ix, iy = rot([(380, 900)], 900, 200, a)[0]
        star = []
        for k in range(16):
            r = 110 if k % 2 == 0 else 46
            ang = math.radians(k * 22.5 + 8)
            star.append((ix + math.cos(ang) * r, iy + math.sin(ang) * r))
        p.el(p.hand(star, 1.0, True), C1, True, 6)
        motion_lines(p, [((ix - 170, iy - 40), (ix - 230, iy - 60)), ((ix - 150, iy + 80), (ix - 210, iy + 120)), ((ix + 160, iy - 90), (ix + 220, iy - 130))], 8)
    else:
        motion_lines(p, [((700, 120), (640, 90)), ((640, 200), (580, 190)), ((600, 290), (540, 300))], 7)
    return p.svg()


# ================================================================ PLAN 13 : Grete le nourrit
def floor13():
    p = Pen(131)
    p.raw(paper_rect())
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#hatch1)" opacity="0.55"/>')
    for k in range(11):
        y = 40 + k * 128
        p.line([(-20, y), (W + 20, y + 12)], 4, 2)
        for j in range(3):
            x = 80 + ((k * 330 + j * 410) % 1000)
            p.line([(x, y + 4), (x + 4, y + 124)], 3, 0.8)
    # le vieux journal étalé (Grete pose la nourriture dessus)
    paper = [(110, 380), (1000, 330), (1040, 1210), (90, 1260)]
    p.el(p.hand(paper, 1.8, True), None, True, 5)
    p.raw(f'<path d="{p.hand(paper, 1.8, True)}" fill="url(#dots2)" opacity="0.25"/>')
    p.text(560, 450, "ABENDBLATT", 64, "Liberation Serif, serif", 700, anchor="middle", rotate=-3, spacing=4)
    p.line([(160, 476), (980, 432)], 4, 1); p.line([(160, 486), (980, 442)], 2, 1)
    for col in range(4):
        for k in range(26):
            x0 = 160 + col * 210
            y = 520 + k * 26 - col * 10
            ln = 170 if (k * 7 + col) % 9 else 90
            p.line([(x0, y - x0 * 0.05 + 8), (x0 + ln, y - (x0 + ln) * 0.05 + 8)], 2.4, 0.3)
    # bol de lait qu'il n'a pas touché, en bas à gauche
    p.el(p.hand(ell(240, 1120, 150, 56, 18), 1.0, True), C2, True, 6)
    p.el(p.hand(ell(240, 1100, 120, 40, 18), 0.8, True), None, True, 4)
    for (x, y) in ((210, 1096), (270, 1104)):
        p.el(p.hand([(x - 22, y - 10), (x + 22, y - 12), (x + 20, y + 10), (x - 20, y + 10)], 0.6, True), C1, True, 3)
    p.raw(grain())
    return p.svg()


def plate13(pose):
    p = Pen(132)
    cx, cy = 540, 760
    # Grete penchée : bas du tablier en haut du cadre, manches bouffantes, paumes sous l'assiette
    apron = [(150, -40), (930, -40), (900, 120), (800, 150), (700, 126), (600, 156), (500, 128), (400, 156), (300, 126), (180, 140)]
    p.el(p.hand(apron, 1.4, True), None, True, 6)
    p.raw(f'<path d="{p.hand(apron, 1.4, True)}" fill="url(#dots1)" opacity="0.6"/>')
    p.el(p.hand([(60, -40), (150, -40), (180, 140), (120, 160), (40, 60)], 1.2, True), "url(#hatch1)", True, 5, offset=False)
    p.el(p.hand([(930, -40), (1020, -40), (1040, 60), (960, 160), (900, 120)], 1.2, True), "url(#hatch1)", True, 5, offset=False)
    for side in (-1, 1):
        sh = (cx + side * 180, 90)
        wr = (cx + side * 350, cy - 170)
        sl = [(sh[0] - 96, sh[1]), (sh[0] + 96, sh[1]), (wr[0] + 64, wr[1]), (wr[0] - 64, wr[1])]
        p.el(p.hand(sl, 1.6, True), "url(#hatch2)", True, 6, offset=False)
        for k in range(3):
            y = sh[1] + 90 + k * 110
            x = sh[0] + (wr[0] - sh[0]) * (y - sh[1]) / (wr[1] - sh[1])
            p.line([(x - 70, y + 6), (x, y - 8), (x + 70, y + 6)], 3, 1)
        p.el(p.hand([(wr[0] - 70, wr[1] - 20), (wr[0] + 70, wr[1] - 20), (wr[0] + 66, wr[1] + 20), (wr[0] - 66, wr[1] + 20)], 0.6, True), C2, True, 4)
        palm = ell(wr[0] - side * 6, cy - 70, 66, 92, 16)
        p.el(sm(palm, n=5), None, True, 5)
        p.raw(f'<path d="{sm(ell(wr[0] + side * 24, cy - 60, 30, 60, 12), n=4)}" fill="{C1}" opacity="0.35"/>')
    # assiette ébréchée
    plate = ell(cx, cy, 340, 170, 26)
    p.el(p.hand(plate, 1.4, True), C2, True, 7)
    p.el(p.hand(ell(cx, cy, 270, 124, 24), 1.0, True), None, True, 4)
    p.raw(f'<path d="{sm([(cx + 300, cy - 70), (cx + 330, cy - 40), (cx + 310, cy - 30)], n=3)}" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>')
    # la nourriture avariée : fromage troué, os, feuille de chou flétrie, raisins secs
    ch = [(cx - 200, cy + 20), (cx - 40, cy - 70), (cx - 30, cy + 40), (cx - 190, cy + 70)]
    p.el(p.hand(ch, 1.0, True), "url(#dots1b)", True, 5, offset=False)
    for (x, y, r) in ((cx - 120, cy + 10, 12), (cx - 70, cy - 20, 9), (cx - 150, cy + 50, 8), (cx - 60, cy + 30, 7)):
        p.raw(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PAPER}" stroke="{INK}" stroke-width="3"/>')
    bone = [(cx + 20, cy - 30), (cx + 200, cy + 10)]
    p.line(bone, 26, 0.6)
    p.line([(cx + 26, cy - 28), (cx + 194, cy + 12)], 16, 0.6, ink=PAPER)
    for (x, y) in ((cx + 16, cy - 44), (cx + 10, cy - 18), (cx + 206, cy - 4), (cx + 200, cy + 24)):
        p.el(p.hand(ell(x, y, 18, 16, 10), 0.4, True), None, True, 4)
    leaf = [(cx - 40, cy + 60), (cx + 60, cy + 30), (cx + 170, cy + 60), (cx + 120, cy + 110), (cx, cy + 110)]
    p.el(p.hand(leaf, 2.4, True), C2, True, 5)
    p.line([(cx - 30, cy + 76), (cx + 150, cy + 70)], 3, 2)
    for k in range(4):
        p.line([(cx + 10 + k * 36, cy + 72), (cx + 26 + k * 36, cy + 96)], 2.4, 1)
    for (x, y) in ((cx + 160, cy - 70), (cx + 190, cy - 56), (cx + 140, cy - 50), (cx + 220, cy - 80)):
        p.raw(f'<ellipse cx="{x}" cy="{y}" rx="13" ry="10" fill="{INK}"/>')
    # moisissure
    p.raw(f'<path d="{sm(ell(cx - 130, cy + 40, 50, 22, 10), n=4)}" fill="url(#dots2)"/>')
    # doigts de Grete repliés sur le bord
    for side in (-1, 1):
        for k in range(4):
            fx_, fy_ = cx + side * (322 - k * 6), cy - 70 + k * 30
            f = ell(fx_ - side * 26, fy_, 36, 15, 12, side * 12)
            p.el(sm(f, n=4), None, True, 4.5)
            p.raw(f'<path d="M{fx_ - side * 52},{fy_ - 6} q{-side * 6},6 0,12" fill="none" stroke="{INK}" stroke-width="2.4"/>')
    # odeur
    for k in range(3):
        x = cx - 90 + k * 110
        p.line([(x, cy - 140), (x - 20, cy - 190), (x + 10, cy - 240), (x - 14, cy - 290)], 4, 1.2)
    # les mouches et leurs trajectoires
    fl = [(260, 360), (760, 300), (860, 560)] if pose == 0 else [(300, 330), (720, 340), (880, 500)]
    for i, (x, y) in enumerate(fl):
        p.line([(x - 26, y + 6), (x - 80, y - 26), (x - 130, y + 18), (x - 190, y - 14), (x - 240, y + 10)], 2.6, 0.6, dash="2 14")
        fly(p, x, y, 1.6, (i * 50 - 30) + pose * 30)
    # l'antenne de Gregor qui s'approche, en bas à droite
    p.line([(1100, 1300), (980, 1150), (900, 1060), (860, 990)], 7, 1)
    p.raw(f'<circle cx="860" cy="990" r="12" fill="{C1}" stroke="{INK}" stroke-width="4"/>')
    return p.svg()


# ================================================================ PLAN 14 : au plafond
def ceiling14():
    p = Pen(141)
    p.raw(paper_rect())
    # plafond clair, rosace de plâtre, fissure
    p.raw(f'<rect width="{W}" height="400" fill="url(#dots2)" opacity="0.45"/>')
    for r in (110, 80, 50):
        p.el(p.hand(ell(540, 150, r * 1.6, r * 0.5, 20), 1.0, True), None, True, 4 if r < 110 else 6, base=False)
    for k in range(12):
        a = math.radians(k * 30)
        p.line([(540 + math.cos(a) * 90, 150 + math.sin(a) * 28), (540 + math.cos(a) * 160, 150 + math.sin(a) * 50)], 3, 0.8)
    p.line([(60, 60), (180, 110), (230, 90), (330, 160)], 3, 2)
    # corniche orange
    p.fill(p.hand([(-20, 380), (W + 20, 380), (W + 20, 450), (-20, 450)], 1.4, True), C1)
    p.line([(-20, 380), (W + 20, 380)], 6, 1.4); p.line([(-20, 450), (W + 20, 450)], 4, 1.4)
    for k in range(28):
        x = -10 + k * 40
        p.raw(f'<path d="M{x},{392} q20,40 40,0" fill="none" stroke="{INK}" stroke-width="3"/>')
    # papier peint et fenêtre
    p.raw(f'<rect y="450" width="{W}" height="{H - 450}" fill="url(#dots1)" filter="url(#spk)"/>')
    p.raw(f'<rect y="450" width="{W}" height="{H - 450}" fill="url(#wall)" opacity="0.8"/>')
    p.el(p.hand([(720, 620), (1000, 620), (1000, 1100), (720, 1100)], 1.2, True), "url(#dots2)", True, 6, offset=False)
    p.line([(860, 620), (860, 1100)], 5); p.line([(720, 860), (1000, 860)], 5)
    p.raw(f'<path d="{p.hand([(724, 1040), (780, 990), (820, 1020), (860, 960), (920, 1010), (996, 980), (996, 1096), (724, 1096)], 1.2, True)}" fill="{C2}"/>')
    # gravure de la dame à la fourrure, de travers
    p.el(p.hand([(110, 640), (380, 620), (400, 960), (130, 980)], 1.4, True), C1, True, 7)
    p.el(p.hand([(150, 680), (350, 666), (364, 920), (166, 936)], 1.0, True), None, True, 3)
    p.raw(f'<path d="{p.hand([(150, 680), (350, 666), (364, 920), (166, 936)], 1.0, True)}" fill="url(#dots2)" opacity="0.5"/>')
    p.raw(f'<path d="{sm([(200, 930), (230, 800), (260, 760), (300, 790), (330, 920)], n=4)}" fill="{INK}"/>')
    p.raw(f'<path d="{sm([(196, 850), (260, 820), (330, 846), (320, 880), (210, 884)], n=4)}" fill="{PAPER}" stroke="{INK}" stroke-width="3"/>')
    p.raw(grain())
    return p.svg()


# ################################################################ LE NOUVEAU GREGOR (visage large et rond, moustache, tête nue)
# Refonte : l'ancien Gregor ressemblait trop à Raskolnikov (Crime et châtiment). Plans 4 et 14.
def mirror_pts(half):
    """half = points du côté droit (x>=0), de haut en bas ; renvoie le contour fermé."""
    return half + [(-x, y) for (x, y) in reversed(half[1:-1])]


def gregor_front(p, cx=540, cy=470, s=0.92, worry=1.0, wig=0):
    """Nouveau Gregor, de face : visage large et rond, joues pleines, petits yeux, gros sourcils, grosse moustache,
    cheveux courts plaqués, pas de couvre-chef. Coordonnées locales autour du centre du visage."""
    p.raw(f'<g transform="translate({cx},{cy}) scale({s})">')
    # --- complet : antennes (derrière la tête)
    for sx in (-1, 1):
        pts = [(sx*50, -196), (sx*100, -300), (sx*190 + wig*sx, -350 + wig), (sx*240 + wig*1.6*sx, -300 + wig*2)]
        p.line(pts, 5, 0.8)
        p.raw(f'<circle cx="{pts[-1][0]}" cy="{pts[-1][1]}" r="12" fill="{C1}" stroke="{INK}" stroke-width="3.5"/>')
    # --- veste verte, épaules larges et tombantes
    jacket = [(-470, 760), (-440, 470), (-300, 310), (-110, 262), (110, 262), (300, 310), (440, 470), (470, 760)]
    p.el(sm(jacket, n=5), C2, True, 7)
    p.raw(f'<path d="{sm(jacket, n=5)}" fill="url(#hatch2)" opacity="0.55"/>')
    # chemise en V, gilet
    p.el(poly([(-92, 250), (0, 520), (92, 250)]), None, True, 5)
    p.raw(f'<path d="{poly([(-170, 300), (-40, 560), (-40, 760), (-170, 760)])}" fill="none" stroke="{INK}" stroke-width="4"/>')
    p.raw(f'<path d="{poly([(170, 300), (40, 560), (40, 760), (170, 760)])}" fill="none" stroke="{INK}" stroke-width="4"/>')
    for k in range(3):
        p.raw(f'<circle cx="0" cy="{600+k*58}" r="9" fill="{PAPER}" stroke="{INK}" stroke-width="3.5"/>')
    # --- cravate orange
    tie = [(-26, 292), (26, 292), (50, 470), (0, 530), (-50, 470)]
    p.el(poly(tie), C1, True, 5)
    for yy in (400, 450):
        p.raw(f'<path d="{poly([(0, yy-16), (12, yy), (0, yy+16), (-12, yy)])}" fill="{INK}" opacity="0.8"/>')
    # --- cou épais + faux-col blanc empesé
    p.el(sm([(-80, 150), (80, 150), (96, 262), (-96, 262)], n=4), None, True, 5)
    collar = [(-112, 258), (-34, 214), (0, 262), (34, 214), (112, 258), (94, 306), (0, 286), (-94, 306)]
    p.el(poly(collar), None, True, 5)
    p.line([(0, 262), (0, 290)], 4, 0.4)
    # --- oreilles rondes
    for sx in (-1, 1):
        p.el(sm(ell(sx*196, 22, 30, 46, 12), n=4), "url(#dots1b)", True, 5)
        p.raw(f'<path d="M{sx*190},-4 q{sx*14},24 0,50" fill="none" stroke="{INK}" stroke-width="3"/>')
    # --- visage : large, rond, joues pleines, menton rond
    right = [(0, -206), (104, -192), (172, -122), (196, -22), (192, 70), (160, 160), (96, 226), (0, 252)]
    face = mirror_pts(right)
    p.el(sm(face, n=6), "url(#dots1)", True, 6)
    # joues rondes (orange plein) et plis du sourire
    for sx in (-1, 1):
        p.raw(f'<path d="{p.hand(ell(sx*118, 82, 34, 28, 14), 1.6, True)}" fill="{C1}" opacity="0.45" filter="url(#spk)"/>')
        p.line([(sx*62, 58), (sx*104, 120), (sx*92, 176)], 3.4, 0.8)
    p.line([(-30, 214), (0, 222), (30, 214)], 3, 0.6)                          # fossette du menton
    # --- cheveux courts plaqués (calotte arrondie, ligne de front ronde, sans raie)
    hair = [(-188, -70), (-178, -140), (-112, -196), (0, -216), (112, -196), (178, -140), (188, -70),
            (160, -98), (110, -124), (40, -136), (0, -138), (-40, -136), (-110, -124), (-160, -98)]
    p.raw(f'<path d="{sm(hair, n=5)}" fill="{INK}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
    for (x0, x1) in ((-130, -76), (-34, 30), (76, 132)):
        p.line([(x0, -166), ((x0+x1)/2, -176), (x1, -168)], 3.2, 0.4, ink=C1)
    # --- sourcils épais, inclinés (inquiets)
    for sx in (-1, 1):
        p.raw(f'<path d="{taper_d([(sx*132, -26*worry-6), (sx*84, -60*worry), (sx*30, -76*worry-4)], 34, "mid")}" fill="{INK}"/>')
    # --- petits yeux ronds, poches dessous
    for sx in (-1, 1):
        p.raw(f'<path d="{p.hand(ell(sx*72, -6, 24, 20, 14), 0.8, True)}" fill="{PAPER}" stroke="{INK}" stroke-width="4.5"/>')
        p.raw(f'<path d="{p.hand(ell(sx*72 - sx*2, -4, 10.5, 10.5, 10), 0.4, True)}" fill="{C2}" stroke="{INK}" stroke-width="2.5"/>')
        p.raw(f'<circle cx="{sx*72 - sx*2}" cy="-4" r="4.5" fill="{INK}"/>')
        p.raw(f'<path d="M{sx*72-26},-22 q{sx*26},-14 {sx*52},0" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>')
        p.raw(f'<path d="M{sx*72-22},22 q{sx*22},10 {sx*44},0" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>')
    # --- nez rond, gros
    p.el(sm(ell(0, 50, 36, 30, 12), n=4), "url(#dots1b)", True, 4.5)
    p.raw(f'<path d="{p.hand(ell(-14, 66, 7, 5, 8), 0.4, True)}" fill="{INK}"/>')
    p.raw(f'<path d="{p.hand(ell(14, 66, 7, 5, 8), 0.4, True)}" fill="{INK}"/>')
    p.line([(-22, -6), (-14, 24)], 3, 0.4)
    p.line([(22, -6), (14, 24)], 3, 0.4)
    # --- grosse moustache tombante (morse)
    mous = [(0, 82), (56, 76), (110, 92), (150, 124), (154, 158), (118, 150), (70, 128), (30, 120), (0, 122),
            (-30, 120), (-70, 128), (-118, 150), (-154, 158), (-150, 124), (-110, 92), (-56, 76)]
    p.raw(f'<path d="{sm(mous, n=4)}" fill="{INK}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
    for sx in (-1, 1):
        for (a, b, c, d) in ((30, 102, 90, 110), (40, 114, 100, 128)):
            p.line([(sx*a, b), (sx*(a+c)/2, (b+d)/2 + 6), (sx*c, d)], 3, 0.5, ink=PAPER)
    # --- petite bouche inquiète sous la moustache
    p.raw(f'<path d="{p.hand(ell(0, 154, 26, 13, 12), 0.5, True)}" fill="{INK}"/>')
    p.raw(f'<path d="M-18,150 q18,-6 36,0" fill="none" stroke="{PAPER}" stroke-width="3.4" stroke-linecap="round"/>')
    # --- détails de réveil : épis, rides du front, pattes d'oie, barbe du matin
    for (x0, hh) in ((-62, 46), (-6, 56), (50, 40)):
        p.raw(f'<path d="{poly([(x0 - 14, -208), (x0 + 6, -208 - hh), (x0 + 22, -206)])}" fill="{INK}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
    for k, (w_, yy) in enumerate(((54, -112), (40, -96))):
        p.raw(f'<path d="M{-w_},{yy} q{w_},{-12 - k * 4} {2 * w_},0" fill="none" stroke="{INK}" stroke-width="3.2" stroke-linecap="round" opacity="0.8"/>')
    for sx in (-1, 1):
        for (dy_, dx_) in ((-14, 30), (2, 34), (18, 28)):
            p.line([(sx * 100, -6 + dy_ * 0.2), (sx * (100 + dx_), -6 + dy_)], 2.8, 0.3)
    R_ = random.Random(11)
    for _ in range(46):
        a_ = R_.uniform(0, math.pi)
        x_, y_ = R_.uniform(-120, 120), R_.uniform(168, 236)
        if (x_ / 150) ** 2 + ((y_ - 70) / 180) ** 2 < 1:
            p.raw(f'<circle cx="{x_:.0f}" cy="{y_:.0f}" r="2.4" fill="{INK}"/>')
    for sx in (-1, 1):
        for _ in range(16):
            x_, y_ = R_.uniform(100, 170) * sx, R_.uniform(110, 190)
            if (x_ / 196) ** 2 + ((y_ - 40) / 210) ** 2 < 0.92:
                p.raw(f'<circle cx="{x_:.0f}" cy="{y_:.0f}" r="2.4" fill="{INK}"/>')
    # --- veste : mouchoir de poche, chaîne et montre de gousset, plis aux épaules
    p.el(poly([(-262, 372), (-170, 364), (-166, 444), (-258, 450)]), None, True, 4.5)
    p.raw(f'<path d="{poly([(-252, 368), (-226, 326), (-200, 358), (-182, 322), (-172, 362)])}" fill="{PAPER}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
    p.raw(f'<path d="{sm([(-38, 600), (20, 680), (110, 700), (160, 650)], False, n=4)}" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="14 7"/>')
    p.raw(f'<path d="{p.hand(ell(176, 640, 26, 26, 12), 0.6, True)}" fill="{C1}" stroke="{INK}" stroke-width="4"/>')
    p.line([(176, 640), (176, 624)], 2.6, 0.2)
    for sx in (-1, 1):
        p.line([(sx * 330, 380), (sx * 360, 470), (sx * 342, 560)], 3.4, 0.8)
        p.line([(sx * 250, 350), (sx * 270, 430)], 3, 0.6)
    # --- goutte de sueur verte
    p.raw(f'<path d="M140,-96 q-16,26 -16,40 a16,16 0 0 0 32,0 q0,-14 -16,-40z" fill="{C2}" stroke="{INK}" stroke-width="3.6"/>')
    p.raw('</g>')


def gregor_profile(p, cx=540, cy=470, s=0.92, flip=1, neck=True):
    """Nouveau Gregor, de profil (regarde à gauche) : crâne rond, gros nez bulbeux, sourcil épais, moustache en masse."""
    p.raw(f'<g transform="translate({cx},{cy}) scale({s})">')
    p.raw(f'<g transform="scale({flip},1)">')
    for sx in (1,):
        pts = [(40, -190), (90, -300), (180, -340), (230, -290)]
        p.line(pts, 5, 0.8)
        p.raw(f'<circle cx="{pts[-1][0]}" cy="{pts[-1][1]}" r="12" fill="{C1}" stroke="{INK}" stroke-width="3.5"/>')
    if neck:                                                      # cou épais et col
        p.el(sm([(-30, 150), (110, 150), (130, 290), (-50, 290)], n=4), None, True, 5)
        p.el(poly([(-80, 262), (60, 240), (150, 262), (140, 310), (-70, 316)]), None, True, 5)
    outline = [(10, -198), (104, -176), (160, -104), (172, 0), (160, 96), (122, 156), (66, 196), (-4, 214), (-66, 202),
               (-100, 160), (-104, 108), (-110, 70), (-104, 44), (-158, 26), (-164, -2), (-142, -30), (-102, -46),
               (-104, -92), (-86, -144), (-48, -180)]
    p.el(sm(outline, n=5), "url(#dots1)", True, 6)
    p.raw(f'<path d="{p.hand(ell(-40, 86, 34, 28, 14), 1.4, True)}" fill="{C1}" opacity="0.45" filter="url(#spk)"/>')   # joue
    # nez : bout rond coloré
    p.raw(f'<path d="{p.hand(ell(-140, 8, 28, 26, 12), 0.8, True)}" fill="url(#dots1b)"/>')
    # oreille ronde
    p.el(sm(ell(56, 14, 28, 44, 12), n=4), "url(#dots1b)", True, 5)
    # cheveux courts : calotte
    hair = [(-96, -86), (-84, -146), (-44, -182), (10, -204), (106, -182), (164, -108), (174, -30), (150, -40), (128, -92),
            (78, -128), (10, -136), (-50, -120), (-84, -104)]
    p.raw(f'<path d="{sm(hair, n=5)}" fill="{INK}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
    # sourcil épais, petit œil rond
    p.raw(f'<path d="{taper_d([(-106, -58), (-70, -72), (-24, -66)], 30, "mid")}" fill="{INK}"/>')
    p.raw(f'<path d="{p.hand(ell(-62, -26, 20, 18, 12), 0.6, True)}" fill="{PAPER}" stroke="{INK}" stroke-width="4.5"/>')
    p.raw(f'<circle cx="-68" cy="-24" r="8.5" fill="{C2}" stroke="{INK}" stroke-width="2.5"/><circle cx="-68" cy="-24" r="4" fill="{INK}"/>')
    p.raw(f'<path d="M-82,-42 q20,-10 40,2" fill="none" stroke="{INK}" stroke-width="3.6" stroke-linecap="round"/>')
    p.raw(f'<path d="M-82,-4 q18,8 36,-2" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>')
    # moustache en masse, qui déborde devant la bouche
    mous = [(-92, 44), (-132, 48), (-156, 76), (-146, 106), (-112, 112), (-70, 96), (-40, 64)]
    p.raw(f'<path d="{sm(mous, n=4)}" fill="{INK}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')
    for (a, b, c, d) in ((-120, 66, -78, 84), (-132, 84, -96, 98)):
        p.line([(a, b), ((a+c)/2, (b+d)/2+4), (c, d)], 3, 0.5, ink=PAPER)
    p.line([(-86, 126), (-58, 122)], 4, 0.5)                                  # bouche
    # détails : épis, front plissé, pattes d'oie, barbe du matin
    for (x0, hh) in ((14, 40), (60, 48), (104, 34)):
        p.raw(f'<path d="{poly([(x0 - 12, -196), (x0 + 6, -196 - hh), (x0 + 22, -192)])}" fill="{INK}" stroke="{INK}" stroke-width="4" stroke-linejoin="round"/>')
    p.raw(f'<path d="M-92,-82 q30,-12 60,-2" fill="none" stroke="{INK}" stroke-width="3" stroke-linecap="round" opacity="0.8"/>')
    for (dy_, dx_) in ((-14, 34), (0, 38), (14, 30)):
        p.line([(-38, -26), (-38 + dx_, -26 + dy_)], 2.8, 0.3)
    R_ = random.Random(12)
    for _ in range(40):
        x_, y_ = R_.uniform(-96, 90), R_.uniform(120, 200)
        if ((x_ - 10) / 120) ** 2 + ((y_ - 120) / 90) ** 2 < 1:
            p.raw(f'<circle cx="{x_:.0f}" cy="{y_:.0f}" r="2.4" fill="{INK}"/>')
    p.raw(f'<path d="M-6,-180 q60,-6 110,14" fill="none" stroke="{C1}" stroke-width="4"/>')
    p.raw('</g></g>')




# ################################################################ PLAN 4 : « Gregor, portrait mi-corps » (refait avec le nouveau Gregor)
def bedroom4():
    p = Pen(4041)
    p.raw(paper_rect())
    p.raw(f'<rect y="60" width="{W}" height="{H}" fill="url(#dots1)" opacity="0.42"/>')
    p.raw(f'<rect y="60" width="{W}" height="{H}" fill="url(#wall)" opacity="0.55"/>')
    p.raw(f'<rect width="{W}" height="64" fill="{C2}"/>')
    for x in range(30, W, 70):
        p.raw(f'<path d="{poly([(x, 64), (x + 18, 84), (x + 36, 64)])}" fill="{C2}"/>')
    # cadre : la dame à la fourrure
    fr = [(80, 200), (400, 184), (412, 540), (92, 556)]
    p.el(p.hand(fr, 1.2, True), C1, True, 8)
    p.raw(f'<path d="{p.hand([(112, 232), (372, 218), (382, 512), (122, 526)], 1, True)}" fill="{PAPER}" stroke="{INK}" stroke-width="4"/>')
    p.raw(f'<path d="{sm(ell(246, 410, 54, 70, 14), n=4)}" fill="{INK}"/>')
    p.raw(f'<path d="{sm(ell(246, 330, 96, 56, 14), n=4)}" fill="{C1}" stroke="{INK}" stroke-width="4"/>')
    p.raw(f'<path d="{sm([(150, 520), (170, 470), (330, 466), (350, 516)], n=3)}" fill="{C2}" stroke="{INK}" stroke-width="4"/>')
    # fenêtre : pluie sur la ville, rideau vert
    win = [(690, 230), (980, 222), (986, 640), (694, 650)]
    p.raw(f'<path d="{p.hand(win, 1, True)}" fill="{PAPER}"/>')
    p.raw(f'<path d="{p.hand(win, 1, True)}" fill="{C2}" opacity="0.18"/>')
    p.raw(f'<path d="{poly([(694, 560), (730, 520), (760, 540), (790, 470), (820, 500), (850, 440), (880, 520), (930, 500), (986, 560), (986, 640), (694, 650)])}" fill="{C2}" opacity="0.85"/>')
    for k in range(26):
        x = 700 + (k * 71) % 280
        y = 250 + (k * 53) % 260
        p.line([(x, y), (x - 6, y + 22)], 2.6, 0.4)
    p.line([(840, 224), (842, 646)], 9, 0.6)
    p.line([(692, 432), (984, 426)], 9, 0.6)
    p.el(p.hand(win, 1, True), None, True, 12, base=False)
    p.raw(f'<path d="{p.hand([(610, 200), (690, 212), (700, 700), (600, 690)], 1.2, True)}" fill="{C2}"/>')
    p.raw(f'<path d="{p.hand([(610, 200), (690, 212), (700, 700), (600, 690)], 1.2, True)}" fill="url(#hatch2)" opacity="0.5"/>')
    p.el(p.hand([(670, 650), (1010, 640), (1014, 676), (668, 688)], 0.8, True), C1, True, 6)
    p.raw(grain())
    return p.svg()


def gregor4(i):
    p = Pen(4042 + i)
    gregor_front(p, 540, 500, 0.8, 1.0, wig=(0, 14, -10)[i % 3])
    p.raw(grain())
    return p.svg()


def case4(i):
    p = Pen(4043 + i)
    p.el(p.hand([(26, 880), (350, 866), (360, 1150), (36, 1170)], 1.2, True), C1, True, 8)
    for x in (92, 280):
        p.raw(f'<path d="{p.hand([(x - 20, 876), (x + 20, 874), (x + 22, 1160), (x - 18, 1164)], 0.8, True)}" fill="{INK}"/>')
    p.el(p.hand([(150, 880), (150, 840), (240, 836), (240, 874)], 0.8, True), None, True, 8)
    p.el(p.hand([(110, 950), (300, 946), (304, 1042), (112, 1046)], 0.8, True), None, True, 4)
    t_ = 'text-anchor="middle" font-family="Liberation Sans Narrow, Liberation Sans, sans-serif"'
    p.raw(f'<text x="206" y="990" {t_} font-weight="700" font-size="25" fill="{INK}">ÉCHANTILLONS</text>')
    p.raw(f'<text x="206" y="1026" {t_} font-style="italic" font-size="23" fill="{INK}">Tissus · G. Samsa</text>')
    return p.svg()


def clock4(i):
    p = Pen(4044 + i)
    dx, dy = ((0, 0), (8, -6), (-8, 6))[i % 3]
    p.raw(f'<g transform="translate({dx} {dy}) rotate({(0, 4, -4)[i % 3]} 860 930)">')
    for sx in (-1, 1):
        p.el(sm(ell(860 + sx * 70, 790, 44, 32, 12, sx * 30), n=4), C1, True, 5)
    p.el(p.hand(ell(860, 930, 140, 140, 22), 1, True), C2, True, 8)
    p.el(p.hand(ell(860, 930, 108, 108, 22), 0.8, True), None, True, 5)
    for k in range(12):
        a = math.radians(k * 30)
        p.line([(860 + math.sin(a) * 90, 930 - math.cos(a) * 90), (860 + math.sin(a) * 104, 930 - math.cos(a) * 104)], 4, 0.2)
    p.line([(860, 930), (860 + 30, 930 - 66)], 6, 0.2)            # 6 h 30
    p.line([(860, 930), (860 - 4, 930 + 74)], 5, 0.2)
    p.raw(f'<circle cx="860" cy="930" r="9" fill="{INK}"/>')
    p.raw('</g>')
    return p.svg()


def quilt4(i):
    p = Pen(4045 + i)
    top = [(-20, 1200), (W + 20, 1190), (W + 20, H + 20), (-20, H + 20)]
    p.raw(f'<path d="{p.hand(top, 1.5, True)}" fill="{PAPER}"/>')
    x = -20
    k = 0
    while x < W + 20:
        w = 46 if k % 3 != 1 else 24
        col = (C2, C1, None)[k % 3]
        if col:
            p.raw(f'<path d="{poly([(x, 1196), (x + w, 1195), (x + w, H + 20), (x, H + 20)])}" fill="{col}" filter="url(#spk)"/>')
        x += w + 18
        k += 1
    p.line([(-10, 1200), (W + 10, 1190)], 7, 1.5)
    return p.svg()


def head_profile(p):
    """Tête de Gregor de profil (regarde à gauche), centrée sur (0, 0), sans cou : celle du nouveau Gregor."""
    gregor_profile(p, 0, 0, 1.0, 1, neck=False)


def gregor14(pose):
    p = Pen(142)
    G(p, 3 if pose else -3, 560, 300)
    # pattes d'insecte agrippées au plafond
    for (bx, tx) in ((380, 300), (470, 430), (560, 560), (650, 690), (740, 820)):
        leg_seg(p, [(bx, 470), (bx + (tx - bx) * 0.4 - 30, 380), (tx, 300), (tx + 20, 250)], [36, 24, 14])
    # carapace vue de profil, dos vers le sol
    shell = [(300, 476), (560, 460), (820, 476), (880, 540), (840, 640), (700, 720), (560, 744), (420, 724), (310, 660), (262, 560)]
    p.el(sm(shell, n=8), C2, True, 8)
    for k in range(7):
        x = 360 + k * 70
        p.line([(x, 474), (x + 10, 600), (x - 6, 724 - abs(k - 3) * 12)], 3, 1.4)
    p.line([(310, 470), (840, 470)], 8, 1.0)
    p.line([(400, 690), (560, 712), (720, 686)], 10, 1.4, ink=WHITE)
    # pantalon et chaussures qui pendent (côté droit)
    for (x, sw) in ((800, 0), (860, 14)):
        legp = [(x - 30, 560), (x + 30, 560), (x + 40 + sw, 800), (x - 10 + sw, 800)]
        p.el(p.hand(legp, 0.8, True), "url(#hatch2)", True, 5, offset=False)
        p.raw(f'<path d="{sm(ell(x + 30 + sw, 812, 56, 24, 12), n=4)}" fill="{INK}"/>')
    # cou et tête qui pendent, à l'envers
    p.el(p.hand([(290, 580), (350, 620), (330, 730), (270, 720)], 0.8, True), None, True, 5)
    p.el(p.hand([(262, 700), (340, 712), (336, 744), (258, 736)], 0.6, True), C1, True, 4)  # col et cravate orange
    p.raw('<g transform="translate(300,900) rotate(180) scale(0.8)">')
    head_profile(p)
    p.raw('</g>')
    END(p)
    # petites notes de bien-être : un « z » ? non : trois traits doux de balancement
    motion_lines(p, [((120, 800), (90, 840)), ((110, 900), (80, 920)), ((500, 880), (520, 920))], 5)
    return p.svg()


# ================================================================ PLAN 12 : la porte claque (onomatopée)
def flat12():
    p = Pen(121)
    p.raw(f'<rect width="{W}" height="{H}" fill="{C1}"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#dots1b)" filter="url(#spk)"/>')
    cx, cy = 520, 640
    for k in range(36):   # traits de vitesse qui rayonnent
        a = math.radians(k * 10 + (k % 3) * 2)
        r0, r1 = 430 + (k % 4) * 30, 900
        p.line([(cx + math.cos(a) * r0, cy + math.sin(a) * r0), (cx + math.cos(a) * r1, cy + math.sin(a) * r1)], 3 + (k % 3) * 2, 2)
    p.raw(grain())
    return p.svg()


def blam12(pose):
    p = Pen(122)
    cx, cy = 520, 640
    sc = 1.0 + pose * 0.07
    p.raw(f'<g transform="translate({cx},{cy}) scale({sc}) rotate({-2 + pose * 4}) translate({-cx},{-cy})">')
    star = []
    for k in range(22):
        r = (430 if k % 2 == 0 else 300) + p.R.uniform(-30, 30)
        a = math.radians(k * 360 / 22 + 4)
        star.append((cx + math.cos(a) * r * 1.08, cy + math.sin(a) * r * 0.86))
    p.el(p.hand(star, 2.0, True), "url(#hatch2)", True, 8)
    letters = [("B", 238, 6, -8), ("L", 384, -10, 6), ("A", 540, 8, -5), ("M", 716, -6, 7), ("!", 862, 4, 10)]
    for ch, x, dy, a in letters:
        y = cy + 110 + dy
        t = f'text-anchor="middle" font-family="Liberation Sans Narrow, Liberation Sans, sans-serif" font-weight="700" font-size="300" transform="rotate({a} {x} {y})"'
        p.raw(f'<text x="{x + DX * 1.8}" y="{y + DY * 1.8}" {t} fill="{C2}" filter="url(#spk)">{ch}</text>')
        p.raw(f'<text x="{x}" y="{y}" {t} fill="{INK}" stroke="{INK}" stroke-width="10" stroke-linejoin="round">{ch}</text>')
        p.raw(f'<text x="{x - 10}" y="{y - 12}" {t} fill="none" stroke="{WHITE}" stroke-width="3" opacity="0.9" stroke-dasharray="40 220">{ch}</text>')
    p.raw('</g>')
    # éclats de plâtre qui volent
    for i, (x, y, r) in enumerate(((150, 230, 16), (880, 260, 12), (930, 1010, 18), (120, 1050, 14), (760, 160, 9), (300, 1120, 10))):
        o = 18 * pose
        q = [(x + o * (1 if x > cx else -1) + math.cos(math.radians(j * 90 + i * 20)) * r, y + o * (1 if y > cy else -1) + math.sin(math.radians(j * 90 + i * 20)) * r) for j in range(4)]
        p.el(poly(q), None, True, 3.5)
    motion_lines(p, [((120, 640), (60, 640)), ((960, 600), (1010, 590)), ((540, 170), (540, 110)), ((520, 1120), (520, 1180))], 8)
    return p.svg()


# ################################################################ PLANS 15 À 21
def apple(p, x, y, r=46, a=0, bite=False):
    """Pomme orange, queue et feuille vertes, reflet."""
    p.raw(f'<g transform="rotate({a} {x} {y})">')
    body = [(x, y - r * 0.78), (x + r * 0.55, y - r), (x + r, y - r * 0.35), (x + r * 0.9, y + r * 0.55), (x + r * 0.4, y + r),
            (x, y + r * 0.88), (x - r * 0.4, y + r), (x - r * 0.9, y + r * 0.55), (x - r, y - r * 0.35), (x - r * 0.55, y - r)]
    p.el(sm(body, n=5), C1, True, max(3, r / 11))
    p.line([(x, y - r * 0.78), (x + r * 0.08, y - r * 1.3)], max(3, r / 10), 0.3)
    leaf = [(x + r * 0.06, y - r * 1.12), (x + r * 0.5, y - r * 1.42), (x + r * 0.84, y - r * 1.2), (x + r * 0.4, y - r * 1.0)]
    p.el(sm(leaf, n=4), C2, True, max(2.4, r / 16))
    p.line([(x - r * 0.55, y - r * 0.4), (x - r * 0.62, y + r * 0.05)], max(3, r / 8), 0.3, ink=WHITE)
    p.raw('</g>')


def violin(p, x, y, L=240, a=0, neck=True):
    """Violon orange : deux bouts arrondis, taille fine, ouïes, manche et volute."""
    prof = [(-1.0, 0.0), (-0.95, 0.42), (-0.7, 0.58), (-0.4, 0.5), (-0.15, 0.32), (0.08, 0.34), (0.35, 0.46), (0.62, 0.4), (0.85, 0.22), (0.92, 0.0)]
    right = [(u * L / 2, w * L / 3.4) for u, w in prof]
    left = [(u, -w) for u, w in reversed(right[1:-1])]
    pts = [(x + px, y + py) for px, py in right + left]
    pts = rot(pts, x, y, a)
    p.el(sm(pts, n=4), C1, True, max(3, L / 50))
    for sy in (-1, 1):
        fh = rot([(x - L * 0.08, y + sy * L * 0.07), (x + L * 0.1, y + sy * L * 0.09)], x, y, a)
        p.line(fh, max(2.4, L / 80), 0.3)
    p.line(rot([(x - L * 0.42, y), (x + L * 0.4, y)], x, y, a), max(2, L / 120), 0.2, ink=WHITE)
    if neck:
        n0, n1 = rot([(x + L * 0.44, y), (x + L * 0.86, y)], x, y, a)
        p.line([n0, n1], max(6, L / 22), 0.3)
        p.raw(f'<circle cx="{n1[0]:.1f}" cy="{n1[1]:.1f}" r="{L / 22:.1f}" fill="{INK}"/>')


def lerp(a, b, t):
    return a + (b - a) * t


def ease(t):
    return 1 - (1 - t) ** 3


# ================================================================ PLAN 15 : les pommes en vol (mouvement unique, 12 images)
def room15():
    p = Pen(151)
    p.raw(paper_rect())
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#dots1)" filter="url(#spk)"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#wall)" opacity="0.8"/>')
    p.fill(p.hand([(-10, -10), (W + 10, -10), (W + 10, 54), (-10, 54)], 1.5, True), C2)
    p.line([(-10, 54), (W + 10, 54)], 5, 1.2)
    # le buffet et la coupe de fruits où le père a pris les pommes
    top = [(-20, 900), (330, 890), (340, 930), (-20, 944)]
    p.el(p.hand(top, 1.2, True), C2, True, 6)
    p.el(p.hand([(-20, 944), (320, 930), (314, 1400), (-20, 1400)], 1.4, True), "url(#hatch2)", True, 6, offset=False)
    p.el(p.hand([(60, 840), (280, 834), (250, 892), (90, 896)], 0.8, True), "url(#dots2)", True, 5, offset=False)
    for (x, y) in ((110, 830), (175, 816), (235, 836)):
        apple(p, x, y, 32, (x % 30) - 15)
    # la porte de Gregor, ouverte à droite, la chambre noire
    p.raw(f'<path d="{p.hand([(780, 260), (1100, 260), (1100, 1400), (780, 1400)], 1.0, True)}" fill="{INK}"/>')
    p.line([(770, 1400), (770, 250), (1100, 250)], 18, 1.4, ink=WHITE)
    p.line([(750, 1400), (750, 230), (1100, 230)], 5, 1.4)
    # Gregor, la cible, de dos dans l'embrasure
    p.el(p.hand(ell(950, 760, 170, 250, 20), 1.4, True), C2, True, 7)
    for k in range(-2, 3):
        p.line([(950 + k * 50, 540), (950 + k * 54, 760), (950 + k * 50, 990)], 3, 1.2)
    p.raw(f'<path d="{p.hand(ell(950, 500, 74, 62, 14), 0.8, True)}" fill="{INK}" stroke="{C2}" stroke-width="5"/>')
    for (b, e) in (((800, 640), (720, 560)), ((800, 820), (710, 900)), ((1090, 660), (1100, 560))):
        leg_seg(p, [b, ((b[0] + e[0]) / 2, (b[1] + e[1]) / 2 - 20), e], [30, 18])
    # un tableau
    p.el(p.hand([(500, 200), (720, 190), (730, 420), (510, 430)], 1.2, True), C1, True, 7)
    p.el(p.hand([(536, 230), (690, 224), (698, 392), (544, 398)], 1.0, True), "url(#dots2)", True, 3, offset=False)
    p.raw(f'<path d="{sm([(560, 390), (600, 300), (640, 280), (680, 390)], n=4)}" fill="{C2}" stroke="{INK}" stroke-width="3"/>')
    p.raw(grain())
    return p.svg()


def father15(t):
    p = Pen(152)
    # bras du père en uniforme sombre (boutons dorés), qui vient de lancer
    a = lerp(-24, 16, (math.sin(t * math.pi * 2.4) + 1) / 2)
    G(p, a, -40, 330)
    p.raw('<g transform="translate(-40,330) scale(1.12) translate(40,-330)">')
    sl = [(-120, 250), (60, 280), (250, 330), (300, 370), (260, 420), (60, 410), (-120, 420)]
    p.raw(f'<path d="{p.hand(sl, 1.0, True)}" fill="{C1}" transform="translate({-DX * 1.3},{-DY * 0.6})" filter="url(#spk)"/><path d="{p.hand(sl, 1.0, True)}" fill="{INK}"/>')
    p.line([(150, 316), (154, 420)], 5, 0.6, ink=C1)
    for y in (340, 380):
        p.raw(f'<circle cx="190" cy="{y}" r="9" fill="{C1}" stroke="{INK}" stroke-width="3"/>')
    hand = [(280, 350), (350, 330), (390, 360), (380, 410), (320, 430), (270, 410)]
    p.el(p.hand(hand, 1.0, True), "url(#dots1)", True, 5, offset=False)
    for k in range(3):
        p.line([(330 + k * 16, 336), (350 + k * 16, 300 - k * 4)], 12, 0.6, ink=PAPER)
        p.line([(330 + k * 16, 336), (350 + k * 16, 300 - k * 4)], 3, 0.6)
    END(p)
    END(p)
    # les pommes : lâchées l'une après l'autre, arc vers la porte de Gregor
    start = (400, 340)
    shots = ((-0.3, 930, 700, 74), (-0.05, 900, 860, 66), (0.18, 960, 620, 70), (0.4, 880, 780, 64), (0.62, 940, 720, 72))
    for k, (t0, ex, ey, r) in enumerate(shots):      # celles qui ont déjà touché : par terre, devant la porte
        if (t - t0) / 0.5 > 1:
            apple(p, 560 + k * 92, 1000 + (k % 2) * 36, r * 0.62, k * 70)
    for k, (t0, ex, ey, r) in enumerate(shots):
        u = (t - t0) / 0.5
        if u < 0 or u > 1:
            continue
        x = lerp(start[0], ex, u)
        y = lerp(start[1], ey, u) - math.sin(math.pi * u) * 220
        vx = ex - start[0]
        vy = (ey - start[1]) - math.cos(math.pi * u) * 220 * math.pi
        n = math.hypot(vx, vy)
        dx_, dy_ = vx / n, vy / n
        for j, off in enumerate((-22, 0, 22)):
            px, py = -dy_ * off, dx_ * off
            L = 70 + 30 * (j == 1)
            p.line([(x - dx_ * (r + 20) + px, y - dy_ * (r + 20) + py), (x - dx_ * (r + 20 + L) + px, y - dy_ * (r + 20 + L) + py)], 6, 0.6)
        apple(p, x, y, r, k * 40 + u * 400)
    return p.svg()


# ================================================================ PLAN 16 : la pomme se plante (macro, arrêt sur image)
def shell16():
    """Décor ET pomme : la pomme est dessinée dans le décor pour que la carapace la recouvre sans contour de sticker."""
    p = Pen(161)
    p.raw(paper_rect())
    p.raw(f'<rect width="{W}" height="{H}" fill="{C2}" transform="translate({DX},{DY})" filter="url(#spk)"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#dots1b)" opacity="0.25"/>')

    def ribs(clip=None):
        for k in range(-6, 8):
            x = 540 + k * 110
            p.line([(x + 140, -20), (x + 40, 400), (x, 800), (x + 30, 1200), (x + 110, H + 20)], 4 if k % 2 else 7, 2)
    ribs()
    for k in range(9):
        y = 120 + k * 150
        p.line([(-20, y), (300, y + 30), (700, y + 20), (W + 20, y - 10)], 2.4, 2.6, dash="2 16")
    cx, cy = 520, 560
    # fissures
    for k in range(9):
        a = math.radians(k * 40 + 12)
        r0, r1 = 230, 400 + (k % 3) * 90
        mid = (cx + math.cos(a + 0.12) * (r0 + r1) / 2, cy + math.sin(a + 0.12) * (r0 + r1) / 2)
        p.line([(cx + math.cos(a) * r0, cy + math.sin(a) * r0), mid, (cx + math.cos(a - 0.05) * r1, cy + math.sin(a - 0.05) * r1)], 6, 1.2)
        p.line([mid, (mid[0] + math.cos(a + 0.9) * 70, mid[1] + math.sin(a + 0.9) * 70)], 3, 1)
    # ombre du trou derrière la pomme
    p.raw(f'<path d="{sm(ell(cx, cy + 40, 240, 200, 20), n=5)}" fill="{INK}" opacity="0.75"/>')
    apple(p, cx, cy - 20, 196, -8)
    # la carapace brisée qui recouvre le bas de la pomme : même vert, seul le bord cassé est tracé
    teeth = [(cx - 300, cy + 60), (cx - 230, cy + 40), (cx - 180, cy + 100), (cx - 120, cy + 56), (cx - 60, cy + 116), (cx, cy + 74),
             (cx + 60, cy + 124), (cx + 120, cy + 66), (cx + 180, cy + 110), (cx + 240, cy + 50), (cx + 300, cy + 70)]
    cover = teeth + [(cx + 300, cy + 120), (cx + 330, cy + 340), (cx - 330, cy + 340), (cx - 300, cy + 120)]
    p.raw(f'<clipPath id="cv"><path d="{poly(cover)}"/></clipPath><g clip-path="url(#cv)">'
          f'<rect width="{W}" height="{H}" fill="{PAPER}"/>'
          f'<rect width="{W}" height="{H}" fill="{C2}" transform="translate({DX},{DY})" filter="url(#spk)"/>'
          f'<rect width="{W}" height="{H}" fill="url(#dots1b)" opacity="0.25"/>')
    ribs()
    for k in range(9):
        y = 120 + k * 150
        p.line([(-20, y), (300, y + 30), (700, y + 20), (W + 20, y - 10)], 2.4, 2.6, dash="2 16")
    p.raw('</g>')
    p.line(teeth, 9, 1.2)
    p.line([(q[0], q[1] + 14) for q in teeth[2:9]], 4, 1.2, ink=WHITE)
    p.raw(grain())
    return p.svg()


def apple16(pose):
    """Sticker : éclats de carapace et gouttes de jus qui volent, figés."""
    p = Pen(162)
    cx, cy = 520, 560
    for (x, y, a) in ((cx - 320, cy - 220, 20), (cx + 320, cy - 180, -30), (cx + 360, cy + 100, 60), (cx - 360, cy + 60, -50), (cx + 120, cy - 330, 10)):
        sh = rot([(x - 34, y - 16), (x + 38, y - 22), (x + 22, y + 20), (x - 26, y + 18)], x, y, a + pose * 6)
        p.el(poly(sh), C2, True, 4)
    for (x, y, r) in ((cx - 260, cy - 100, 13), (cx + 260, cy - 50, 11), (cx + 200, cy - 280, 9), (cx - 170, cy - 290, 10)):
        p.raw(f'<circle cx="{x}" cy="{y + pose * 4}" r="{r}" fill="{C1}" stroke="{INK}" stroke-width="3"/>')
    motion_lines(p, [((cx - 300, cy - 320), (cx - 350, cy - 380)), ((cx + 270, cy - 330), (cx + 320, cy - 390)), ((cx + 400, cy - 40), (cx + 470, cy - 50))], 8)
    return p.svg()


# ================================================================ PLAN 17 : la pomme pourrit (zoom lent, tache qui s'étend, 24 images)
AX, AY = 600, 600


def floor17():
    p = Pen(171)
    p.raw(paper_rect())
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#hatch2)" opacity="0.7"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="{INK}" opacity="0.55"/>')
    for k in range(12):
        y = 20 + k * 120
        p.line([(-20, y), (W + 20, y + 10)], 4, 2)
    # le rai de lumière de la porte entrouverte
    p.raw(f'<path d="{p.hand([(980, -20), (1060, -20), (820, H + 20), (520, H + 20)], 2, True)}" fill="url(#dots1b)" opacity="0.8"/>')
    # moutons de poussière, la commode poussée contre le mur
    for (x, y) in ((140, 240), (900, 1150), (220, 1180), (980, 420)):
        p.raw(f'<path d="{sm(ell(x, y, 34, 22, 12), n=5)}" fill="none" stroke="{PAPER}" stroke-width="2.4" opacity="0.8"/>')
    p.el(p.hand([(-20, -20), (260, -20), (260, 160), (-20, 170)], 1.2, True), C2, True, 6)
    p.line([(20, 70), (230, 64)], 4, 1)
    p.raw(grain())
    return p.svg()


def gregor17(t):
    p = Pen(172)
    # Gregor vu d'en haut, couché, immobile ; la pomme incrustée, la tache brune qui gagne
    for (base, pts) in (((330, 520), [(220, 470), (130, 390), (90, 300)]), ((320, 700), [(200, 720), (110, 800), (70, 900)]),
                        ((350, 860), [(250, 930), (190, 1020), (170, 1110)]), ((790, 520), [(900, 470), (980, 390), (1010, 300)]),
                        ((800, 700), [(920, 720), (1000, 800), (1030, 900)]), ((770, 860), [(870, 930), (930, 1020), (940, 1110)])):
        leg_seg(p, [base] + pts, [34, 22, 14])
    shell = ell(560, 680, 270, 360, 24)
    p.el(p.hand(shell, 1.6, True), C2, True, 8)
    p.line([(560, 330), (560, 1040)], 4, 1.2)
    for k in (-3, -2, -1, 1, 2, 3):
        x = 560 + k * 70
        h = math.sqrt(max(0, 270 ** 2 - (k * 70) ** 2)) * 1.3
        p.line([(x, 680 - h), (x + k * 3, 680), (x, 680 + h)], 2.6, 1.4)
    # tête : cheveux noirs vus du dessus, antennes
    p.raw(f'<path d="{p.hand(ell(560, 300, 96, 80, 16), 1.0, True)}" fill="{INK}"/>')
    p.line([(500, 300), (540, 290)], 4, 0.4, ink=WHITE)
    for sx in (-1, 1):
        p.line([(560 + sx * 40, 240), (560 + sx * 110, 170), (560 + sx * 150, 80), (560 + sx * 220, 30)], 5, 1)
        p.raw(f'<circle cx="{560 + sx * 220}" cy="30" r="12" fill="{C1}" stroke="{INK}" stroke-width="3"/>')
    # la tache qui s'étend
    R0 = lerp(46, 210, t)
    blob = [(AX + math.cos(math.radians(a)) * R0 * (1 + 0.22 * math.sin(a * 0.11 + 1.3)), AY + math.sin(math.radians(a)) * R0 * 0.86 * (1 + 0.2 * math.cos(a * 0.07)))
            for a in range(0, 360, 20)]
    p.raw(f'<path d="{sm(blob, n=6)}" fill="{C1}" opacity="0.7" transform="translate({DX * 1.6},{DY * 1.6})"/>')
    p.raw(f'<path d="{sm(blob, n=6)}" fill="{INK}" opacity="{0.55 + 0.3 * t:.2f}"/>')
    for k in range(int(4 + 10 * t)):          # veines
        a = math.radians(k * 37 + 10)
        p.line([(AX + math.cos(a) * 40, AY + math.sin(a) * 34), (AX + math.cos(a) * R0 * 1.15, AY + math.sin(a) * R0)], 3, 1.6)
    apple(p, AX, AY, 52, 20)
    # la pomme se ride : petites taches qui apparaissent
    for k in range(int(6 * t)):
        a = math.radians(k * 60 + 30)
        p.raw(f'<circle cx="{AX + math.cos(a) * 26:.1f}" cy="{AY + math.sin(a) * 26:.1f}" r="7" fill="{INK}" opacity="0.8"/>')
    return p.svg()


# ================================================================ Grete en silhouette (nœud vert)
def grete_profile(p, cx, top, s=1.0, bow_arm=0):
    """Grete de profil, regard vers la gauche, en robe longue, violon sous le menton. top = haut de la tête."""
    def S(pts):
        return [(cx + x * s, top + y * s) for x, y in pts]
    head = S(ell(0, 80, 60, 72, 14))
    hair = S([(-40, 20), (0, 2), (50, 14), (70, 60), (66, 120), (40, 130), (20, 80), (-20, 40), (-50, 46)])
    bun = S(ell(74, 66, 40, 38, 12))
    nose = S([(-56, 66), (-80, 94), (-54, 100)])
    chin = S([(-50, 110), (-40, 140), (-10, 150), (10, 130)])
    neck = S([(-22, 136), (26, 136), (34, 200), (-28, 200)])
    bodice = S([(-80, 200), (70, 200), (92, 240), (60, 330), (46, 420), (-50, 420), (-64, 330), (-96, 240)])
    skirt = S([(-50, 410), (46, 410), (110, 600), (190, 860), (120, 880), (40, 866), (-40, 884), (-120, 870), (-210, 860), (-120, 600)])
    far = S([(-60, 226), (-170, 250), (-250, 214), (-310, 176)])
    near = S([(52, 230), (120, 320), (40 + bow_arm * 70, 300 - bow_arm * 16)])
    shapes = [sm(head, n=4), sm(hair, n=4), sm(bun, n=4), poly(nose), sm(chin, n=3), poly(neck), p.hand(bodice, 0.6, True), p.hand(skirt, 0.8, True)]
    q = "".join(f'<path d="{d}" fill="{C1}"/>' for d in shapes)
    q += "".join(f'<path d="{sm(a, False, n=4)}" fill="none" stroke="{C1}" stroke-width="{30 * s:.0f}" stroke-linecap="round" stroke-linejoin="round"/>' for a in (far, near))
    p.raw(f'<g transform="translate({-DX * 1.3},{-DY * 0.6})" filter="url(#spk)">{q}</g>')
    p.raw(q.replace(C1, INK))
    # violon calé sous le menton, manche vers la main gauche
    violin(p, cx - 110 * s, top + 196 * s, 230 * s, -170)
    # l'archet, tenu par la main droite
    b0 = S([(40 + bow_arm * 70, 300 - bow_arm * 16)])[0]
    p.line([(b0[0] - 300 * s, b0[1] - 140 * s), (b0[0] + 50 * s, b0[1] + 18 * s)], 5, 0.4)
    p.line([(b0[0] - 296 * s, b0[1] - 132 * s), (b0[0] + 44 * s, b0[1] + 24 * s)], 2, 0.4, ink=WHITE)
    # nœud vert sur le chignon
    p.el(poly(S([(70, 30), (116, -6), (122, 56)])), C2, True, 4)
    p.el(poly(S([(70, 30), (30, -14), (22, 50)])), C2, True, 4)


# ================================================================ PLAN 18 : Grete joue du violon (boucle)
def salon18():
    p = Pen(181)
    p.raw(paper_rect())
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#dots1)" filter="url(#spk)"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#wall)" opacity="0.8"/>')
    p.fill(p.hand([(-10, -10), (W + 10, -10), (W + 10, 54), (-10, 54)], 1.5, True), C2)
    # halo de la lampe
    p.raw(f'<path d="{sm(ell(240, 260, 260, 220, 20), n=6)}" fill="{PAPER}" opacity="0.85"/>')
    p.raw(f'<path d="{sm(ell(240, 260, 260, 220, 20), n=6)}" fill="url(#dots2)" opacity="0.4"/>')
    p.line([(240, -20), (240, 150)], 4, 0.6)
    p.el(p.hand([(170, 150), (310, 150), (350, 230), (130, 230)], 1.0, True), C1, True, 6)
    # pupitre et partition
    p.el(p.hand([(90, 560), (330, 530), (350, 700), (110, 730)], 1.2, True), None, True, 5)
    for k in range(5):
        y0 = 580 + k * 26
        p.line([(120, y0), (330, y0 - 26)], 2, 0.4)
    for (x, y) in ((160, 600), (210, 616), (270, 590), (300, 640)):
        p.raw(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="7" fill="{INK}" transform="rotate(-20 {x} {y})"/>')
    p.line([(220, 720), (220, 1100)], 7, 0.8)
    p.line([(140, 1110), (220, 1080), (300, 1110)], 6, 0.8)
    # porte de Gregor entrouverte, à droite, la chambre noire
    p.raw(f'<path d="{p.hand([(800, 180), (960, 180), (960, 1400), (800, 1400)], 1.0, True)}" fill="{INK}"/>')
    p.el(p.hand([(960, 160), (1100, 120), (1100, 1400), (960, 1400)], 1.2, True), C2, True, 7)
    p.line([(790, 1400), (790, 170), (970, 170)], 14, 1.2, ink=WHITE)
    p.line([(774, 1400), (774, 154), (980, 154)], 5, 1.2)
    p.raw(grain())
    return p.svg()


def grete18(pose):
    p = Pen(182)
    grete_profile(p, 520, 220, 1.05, bow_arm=pose)
    # notes qui montent du violon
    for k, (x, y) in enumerate(((300, 260), (380, 170), (220, 140), (460, 90))):
        y -= pose * 18
        p.raw(f'<ellipse cx="{x}" cy="{y}" rx="16" ry="12" fill="{INK}" transform="rotate(-20 {x} {y})"/>')
        p.line([(x + 14, y - 4), (x + 14, y - 64)], 4, 0.3)
        if k % 2 == 0:
            p.line([(x + 14, y - 64), (x + 40, y - 44)], 4, 0.3)
    return p.svg()


def peek18(pose):
    p = Pen(183)
    # Gregor dans l'embrasure : tête dans l'ombre, deux reflets d'yeux, antennes, pattes sur le chambranle
    hx, hy = 860, 520 + pose * 8
    p.raw(f'<path d="{sm(ell(hx, hy, 70, 84, 14), n=4)}" fill="{INK}"/>')
    p.raw(f'<path d="{sm(ell(hx, hy, 70, 84, 14), n=4)}" fill="none" stroke="{C2}" stroke-width="6" transform="translate(-6,-4)"/>')
    for ex in (-26, 12):
        p.raw(f'<ellipse cx="{hx + ex}" cy="{hy - 4}" rx="9" ry="6" fill="{PAPER}"/>')
    for sx in (-1, 1):
        p.line([(hx + sx * 24, hy - 80), (hx + sx * 50 - 40, hy - 170), (hx + sx * 30 - 90, hy - 240 + pose * 10)], 5, 0.8)
        p.raw(f'<circle cx="{hx + sx * 30 - 90}" cy="{hy - 240 + pose * 10}" r="10" fill="{C1}" stroke="{INK}" stroke-width="3"/>')
    leg_seg(p, [(880, 700), (820, 660), (790, 600), (770, 560 - pose * 10)], [30, 20, 12])
    leg_seg(p, [(880, 820), (820, 800), (790, 760), (770, 730 + pose * 10)], [30, 20, 12])
    return p.svg()


# ================================================================ PLAN 19 : les trois locataires (boucle)
def table19():
    p = Pen(191)
    p.raw(paper_rect())
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#dots1)" filter="url(#spk)"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#wall)" opacity="0.8"/>')
    p.fill(p.hand([(-10, -10), (W + 10, -10), (W + 10, 54), (-10, 54)], 1.5, True), C2)
    # suspension au-dessus de la table
    p.line([(540, -20), (540, 120)], 4, 0.6)
    p.el(p.hand([(430, 120), (650, 120), (700, 200), (380, 200)], 1.0, True), C1, True, 6)
    p.raw(f'<path d="{p.hand([(380, 200), (700, 200), (900, 720), (180, 720)], 2, True)}" fill="{PAPER}" opacity="0.5"/>')
    # la table : nappe, assiettes, plat de pommes de terre fumant (bas allégé pour les sous-titres)
    p.el(p.hand([(-20, 820), (W + 20, 800), (W + 20, 1400), (-20, 1400)], 1.4, True), None, True, 6)
    p.raw(f'<rect y="900" width="{W}" height="500" fill="url(#hatch1)" opacity="0.35"/>')
    for x in (230, 500, 770):
        p.el(p.hand(ell(x, 880, 120, 34, 16), 0.8, True), None, True, 4)
        p.el(p.hand(ell(x, 878, 80, 22, 14), 0.6, True), "url(#dots2)", True, 3, offset=False)
        p.line([(x - 150, 860), (x - 150, 920)], 5, 0.4); p.line([(x + 150, 860), (x + 150, 920)], 5, 0.4)
    p.raw(grain())
    return p.svg()


def lodger(p, cx, cy, s=1.0, look=1, napkin=True):
    """Locataire barbu de face, en silhouette ; yeux blancs fixes (look = côté du regard)."""
    def S(pts):
        return [(cx + x * s, cy + y * s) for x, y in pts]
    head = S(ell(0, 0, 90, 110, 16))
    beard = S([(-92, -10), (-80, 90), (-50, 170), (0, 210), (50, 170), (80, 90), (92, -10), (60, 40), (0, 60), (-60, 40)])
    ears = [S(ell(-92, 0, 20, 30, 10)), S(ell(92, 0, 20, 30, 10))]
    shoulders = S([(-70, 150), (70, 150), (210, 230), (240, 420), (-240, 420), (-210, 230)])
    shapes = [sm(head, n=4), sm(beard, n=4), p.hand(shoulders, 0.8, True)] + [sm(e, n=3) for e in ears]
    q = "".join(f'<path d="{d}" fill="{C1}"/>' for d in shapes)
    p.raw(f'<g transform="translate({-DX * 1.3},{-DY * 0.6})" filter="url(#spk)">{q}</g>')
    p.raw(q.replace(C1, INK))
    for ex in (-38, 38):
        p.raw(f'<ellipse cx="{cx + ex * s:.0f}" cy="{cy - 22 * s:.0f}" rx="{22 * s:.0f}" ry="{18 * s:.0f}" fill="{PAPER}"/>')
        p.raw(f'<circle cx="{cx + (ex + look * 10) * s:.0f}" cy="{cy - 22 * s:.0f}" r="{7 * s:.0f}" fill="{INK}"/>')
    for k in range(5):   # mèches de barbe
        x = -50 + k * 25
        p.line(S([(x, 90), (x + 4, 150 - abs(k - 2) * 10)]), 2.4 * s, 0.6, ink=PAPER)
    if napkin:
        p.el(poly(S([(-70, 190), (70, 190), (0, 340)])), None, True, 4 * s)
        p.line(S([(-40, 210), (0, 300)]), 2, 0.4)


def lodgers19(pose):
    p = Pen(192)
    for k, x in enumerate((230, 500, 770)):
        lodger(p, x, 480 + (k % 2) * -20, 1.0, 1)
    motion_lines(p, [((60, 330), (20, 300)), ((960, 330), (1010, 300)), ((500, 220), (500, 170))], 6)
    return p.svg()


# ================================================================ PLAN 20 : zoom brutal sur un visage (6 images)
def burst20():
    p = Pen(201)
    p.raw(paper_rect())
    p.raw(f'<rect width="{W}" height="{H}" fill="{C2}" transform="translate({DX},{DY})" filter="url(#spk)"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#hatch2)" opacity="0.5"/>')
    cx, cy = 520, 560
    for k in range(40):     # filés de zoom, en fuseaux clairs
        a = math.radians(k * 9 + (k % 2) * 3)
        r0 = 300 + (k % 5) * 40
        pts = [(cx + math.cos(a) * r0, cy + math.sin(a) * r0), (cx + math.cos(a) * 1000, cy + math.sin(a) * 1000)]
        p.raw(f'<path d="{taper_d(pts, 14 + (k % 3) * 8, "end")}" fill="{PAPER}" opacity="0.85"/>')
    p.raw(grain())
    return p.svg()


def face20():
    p = Pen(202)
    cx, cy, s = 520, 470, 3.3
    lodger(p, cx, cy, s, 1, napkin=False)
    # sourcils levés et bouche ouverte de stupeur
    for sx in (-1, 1):
        p.line([(cx + sx * 40 * s, cy - 58 * s), (cx + sx * 80 * s, cy - 70 * s)], 12, 0.6, ink=PAPER)
    p.el(sm(ell(cx, cy + 96 * s, 56, 70, 14), n=4), C1, True, 7)
    p.raw(f'<path d="{sm(ell(cx, cy + 110 * s, 34, 36, 12), n=4)}" fill="{INK}"/>')
    return p.svg()


# ================================================================ PLAN 21 : Grete décide (face caméra, froide, boucle)
def door21():
    p = Pen(211)
    p.raw(paper_rect())
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#hatch2)" opacity="0.6"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#wall)" opacity="0.5"/>')
    # la porte de Gregor, fermée, derrière elle
    p.el(p.hand([(250, 120), (830, 120), (830, 1400), (250, 1400)], 1.2, True), C2, True, 8)
    for (y0, y1) in ((180, 640), (720, 1360)):
        p.el(p.hand([(310, y0), (770, y0), (770, y1), (310, y1)], 1.0, True), None, True, 4, base=False)
    p.line([(230, 1400), (230, 100), (850, 100), (850, 1400)], 16, 1.2, ink=WHITE)
    p.line([(214, 1400), (214, 84), (866, 84), (866, 1400)], 5, 1.2)
    p.raw(f'<circle cx="780" cy="760" r="18" fill="{C1}" stroke="{INK}" stroke-width="5"/>')
    # le violon posé contre le mur, l'archet à terre
    violin(p, 990, 880, 260, -96)
    p.line([(880, 1200), (1080, 1170)], 4, 0.4)
    p.raw(grain())
    return p.svg()


def grete21(pose):
    p = Pen(212)
    cx, top = 540, 330
    def S(pts):
        return [(cx + x, top + y) for x, y in pts]
    head = S(ell(0, 110, 112, 132, 16))
    hair = S([(-122, 110), (-108, 20), (-50, -24), (0, -6), (50, -24), (108, 20), (122, 110), (128, 200), (104, 240), (-104, 240), (-128, 200)])
    neck = S([(-36, 226), (36, 226), (44, 300), (-44, 300)])
    body = S([(-50, 290), (50, 290), (150, 316), (210, 370), (234, 470), (240, 620), (220, 760), (160, 800), (60, 780), (0, 800),
              (-60, 780), (-160, 800), (-220, 760), (-240, 620), (-234, 470), (-210, 370), (-150, 316)])
    shapes = [sm(hair, n=4), sm(head, n=4), poly(neck), p.hand(body, 0.8, True)]
    q = "".join(f'<path d="{d}" fill="{C1}"/>' for d in shapes)
    p.raw(f'<g transform="translate({-DX * 1.3},{-DY * 0.6})" filter="url(#spk)">{q}</g>')
    p.raw(q.replace(C1, INK))
    # bras le long du corps, mains jointes devant
    for sx in (-1, 1):
        p.line(S([(sx * 170, 380), (sx * 176, 560), (sx * 120, 740)]), 3, 0.8, ink=C1)
    p.raw(f'<path d="{sm(S(ell(0, 770, 70, 34, 12)), n=4)}" fill="none" stroke="{C1}" stroke-width="3"/>')
    # col blanc strict
    p.el(poly(S([(-60, 292), (0, 340), (60, 292), (40, 360), (0, 380), (-40, 360)])), None, True, 4)
    # deux fentes claires : le regard froid, rien d'autre
    for sx in (-1, 1):
        sl = S([(sx * 30, 120), (sx * 74, 112), (sx * 78, 118), (sx * 32, 126)])
        p.raw(f'<path d="{sm(sl, n=3)}" fill="{PAPER}"/>')
    # nœud vert dans les cheveux
    p.el(poly(S([(0, -30), (70, -80), (80, 0)])), C2, True, 5)
    p.el(poly(S([(0, -30), (-70, -80), (-80, 0)])), C2, True, 5)
    p.raw(f'<circle cx="{cx}" cy="{top - 30}" r="16" fill="{C2}" stroke="{INK}" stroke-width="4"/>')
    return p.svg()


def plans_15_21():
    P = {k: [] for k in ("p15", "p16", "p17", "p18", "p19", "p20", "p21")}
    sh = (16, 20, 12, 0.36)
    o15 = once_seeds(12)
    for i, s in enumerate(o15):
        t = i / (len(o15) - 1)
        P["p15"].append([doc(room15(), s, False, wob=4.5), doc(father15(t), s, True, sh)])
    o17 = once_seeds(24)
    for i, s in enumerate(o17):
        t = i / (len(o17) - 1)
        z = 1 + 0.14 * t
        tf = f"translate({AX},{AY}) scale({z:.4f}) translate({-AX},{-AY})"
        P["p17"].append([doc(floor17(), s, False, wob=4.5, tf=tf), doc(gregor17(t), s, True, (10, 30, 16, 0.4), tf=tf)])
    o20 = once_seeds(6)
    for i, s in enumerate(o20):
        t = ease(i / (len(o20) - 1))
        z = 0.62 + 0.42 * t
        tf = f"translate(520,560) scale({z:.4f}) translate(-520,-560)"
        P["p20"].append([doc(burst20(), s, False, wob=4.5), doc(face20(), s, True, (14, 20, 12, 0.4), tf=tf)])
    for i, s in enumerate(SEEDS[:4]):
        pose = i % 2
        if i < 3:
            P["p16"].append([doc(shell16(), s, False, wob=4.5), doc(apple16(pose), s, True, (16, 24, 14, 0.42))])
            P["p19"].append([doc(table19(), s, False, wob=4.5), doc(lodgers19(pose), s, True, sh)])
        P["p18"].append([doc(salon18(), s, False, wob=4.5), doc(peek18(pose), s, True, (10, 14, 10, 0.3)), doc(grete18(pose), s, True, sh)])
        P["p21"].append([doc(door21(), s, False, wob=4.5), doc(grete21(pose), s, True, (14, 22, 14, 0.38))])
    return P



# ################################################################ PLANS 23 À 26
INK1, INK2 = "#ff6c2f", "#00a35a"          # encres du livre
GREY1, GREY2 = "#a59a8f", "#7d8780"        # les mêmes, désaturées


def mix(a, b, t):
    ca = [int(a[i:i + 2], 16) for i in (1, 3, 5)]
    cb = [int(b[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02x}" for x, y in zip(ca, cb))


def set_inks(t):
    """t = 0 : encres du livre ; t = 1 : désaturées (la mort de Gregor). Met à jour le moteur ET ce module."""
    global C1, C2
    c1, c2 = mix(INK1, GREY1, t), mix(INK2, GREY2, t)
    R.use_palette(c1, c2)
    C1, C2 = c1, c2


# ================================================================ PLAN 23 : Gregor meurt (pattes qui se replient, désaturation, 28 images)
def room23(t):
    p = Pen(231)
    p.raw(paper_rect())
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#wall)" opacity="0.6"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="{INK}" opacity="{0.5 + 0.12 * t:.2f}"/>')
    # sol
    p.el(p.hand([(-20, 820), (W + 20, 800), (W + 20, H + 20), (-20, H + 20)], 1.4, True), None, True, 5, base=False)
    p.raw(f'<path d="{p.hand([(-20, 820), (W + 20, 800), (W + 20, H + 20), (-20, H + 20)], 1.4, True)}" fill="{INK}" opacity="0.35"/>')
    for k in range(6):
        y = 880 + k * 90
        p.line([(-20, y), (W + 20, y - 14)], 3, 1.6, ink=PAPER)
    # fenêtre : l'aube qui pointe sur les toits
    win = [(640, 110), (980, 110), (980, 500), (640, 500)]
    p.el(p.hand(win, 1.0, True), "url(#dots2)", True, 6, offset=False)
    p.raw(f'<path d="{p.hand(win, 1.0, True)}" fill="{PAPER}" opacity="{0.35 + 0.3 * t:.2f}"/>')
    p.raw(f'<path d="{p.hand([(644, 420), (700, 360), (740, 390), (790, 330), (850, 380), (900, 340), (976, 380), (976, 496), (644, 496)], 1.2, True)}" fill="{INK}"/>')
    p.line([(810, 110), (810, 500)], 6, 1); p.line([(640, 300), (980, 300)], 6, 1)
    # le rai de l'aube sur le plancher
    p.raw(f'<path d="{p.hand([(640, 500), (980, 500), (760, 1100), (200, 1100)], 2, True)}" fill="{PAPER}" opacity="{0.08 + 0.16 * t:.2f}"/>')
    p.raw(grain())
    return p.svg()


def gregor23(t):
    p = Pen(232)
    f = ease(t)
    # les pattes, d'abord tendues vers le haut, se replient sur le ventre
    for k, bx in enumerate((330, 410, 490, 590, 670, 750)):
        side = -1 if bx < 540 else 1
        spread = (2.6 - (k % 3)) if side < 0 else (1 + (k % 3) * 0.8)     # en éventail
        ext = [(bx, 690), (bx + side * 60 * spread, 560), (bx + side * 40 * spread, 420), (bx + side * 90 * spread, 360)]
        fold = [(bx, 690), (bx + side * 80, 600), (bx + side * 10, 560), (bx - side * 40, 610)]
        pts = [(lerp(a[0], b[0], f), lerp(a[1], b[1], f)) for a, b in zip(ext, fold)]
        pts = [(x + math.sin(t * 9 + k) * 6 * (1 - f), y) for x, y in pts]     # dernier tressaillement
        leg_seg(p, pts, [32, 22, 13])
    # le dos : carapace en dôme, posée sur le sol ; la tache de la pomme sur le flanc
    dome = [(200, 720)] + [(540 + math.cos(math.radians(a)) * 340, 720 + math.sin(math.radians(a)) * 170) for a in range(0, 181, 12)][::-1] + [(880, 720)]
    p.el(p.hand(dome, 1.2, True), C2, True, 7)
    for k in range(-4, 5):
        x = 540 + k * 70
        p.line([(x, 724), (x + k * 6, 860 - abs(k) * 12)], 3, 1.2)
    p.raw(f'<path d="{sm(ell(700, 800, 60, 34, 12), n=4)}" fill="{INK}" opacity="0.8"/>')
    # le ventre brun clair, segmenté
    belly = [(210, 720), (300, 676), (540, 660), (780, 676), (870, 720)]
    p.el(sm(belly + [(540, 730)], n=6), "url(#dots1)", True, 6, offset=False)
    for k in range(-3, 4):
        x = 540 + k * 80
        p.line([(x - 10, 668), (x + 10, 724)], 3, 0.6)
    # tête renversée à gauche (cheveux), antennes qui retombent
    p.raw(f'<path d="{p.hand(ell(170, 720, 74, 62, 14), 0.8, True)}" fill="{INK}"/>')
    p.line([(130, 690), (150, 680)], 4, 0.3, ink=WHITE)
    for sx, dy in ((-1, 0), (1, 14)):
        a0 = [(140, 670 + dy), (110, 560), (150, 460), (200, 400)]
        a1 = [(140, 670 + dy), (90, 700), (40, 760), (10, 800)]
        pts = [(lerp(a[0], b[0], f), lerp(a[1], b[1], f)) for a, b in zip(a0, a1)]
        p.line(pts, 5, 0.6)
        p.raw(f'<circle cx="{pts[-1][0]:.0f}" cy="{pts[-1][1]:.0f}" r="10" fill="{C1}" stroke="{INK}" stroke-width="3"/>')
    # pantalon et chaussures à droite, qui s'affaissent
    for k, x in enumerate((880, 930)):
        top = (x, 700)
        end = (lerp(x + 60, x + 120, f), lerp(520, 680, f) + k * 20)
        p.raw(f'<path d="{taper_d([top, ((top[0] + end[0]) / 2 + 20, (top[1] + end[1]) / 2), end], 60, "x")}" fill="url(#hatch2)" stroke="{INK}" stroke-width="5"/>')
        p.raw(f'<path d="{sm(ell(end[0] + 20, end[1] - 6, 46, 22, 10, -30 + 40 * f), n=4)}" fill="{INK}"/>')
    return p.svg()


# ================================================================ PLAN 24 : la bonne et le balai (désaturé, boucle)
def floor24():
    p = Pen(241)
    p.raw(paper_rect())
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#hatch1)" opacity="0.35"/>')
    for k in range(11):
        y = 40 + k * 128
        p.line([(-20, y), (W + 20, y + 12)], 4, 2)
        for j in range(2):
            x = 120 + ((k * 370 + j * 470) % 900)
            p.line([(x, y + 4), (x + 4, y + 124)], 3, 0.8)
    # la pelle à poussière et le seau, à gauche
    p.el(p.hand([(-30, 560), (130, 540), (150, 860), (-30, 880)], 1.2, True), C2, True, 6)
    p.line([(60, 548), (90, 420)], 12, 0.6)

    p.raw(grain())
    return p.svg()


def broom24(pose):
    p = Pen(242)
    # la carapace sèche, plate, vue de près ; pattes recroquevillées
    cx, cy = 430 - pose * 20, 700
    for k in range(3):
        for sx in (-1, 1):
            b = (cx + sx * 140, cy - 100 + k * 100)
            p.raw(f'<path d="M{b[0]},{b[1]} q{sx * 80},-12 {sx * 60},{48} q{-sx * 20},20 {-sx * 44},4" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>')
    sh = ell(cx, cy, 170, 230, 18)
    p.el(p.hand(sh, 2.6, True), C2, True, 7)
    for k in range(-3, 4):
        p.line([(cx + k * 44, cy - 210), (cx + k * 48, cy + 210)], 3, 2)
    p.line([(cx - 120, cy - 60), (cx + 90, cy + 40), (cx - 40, cy + 150)], 4, 2.4)       # fêlures
    p.line([(cx + 30, cy - 160), (cx + 110, cy - 100)], 4, 2)
    p.raw(f'<path d="{p.hand(ell(cx, cy - 270, 64, 52, 12), 0.8, True)}" fill="{INK}"/>')
    for sx in (-1, 1):
        p.raw(f'<path d="M{cx + sx * 20},{cy - 310} q{sx * 30},-40 {sx * 10},-80 q{-sx * 14},-20 {-sx * 30},0" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
    # le balai qui pousse, depuis la droite
    bx, by = 760 - pose * 50, 720
    G(p, 28 + pose * 4, bx, by)
    p.line([(bx + 50, by - 150), (bx + 60, by - 1100)], 26, 0.6)
    p.line([(bx + 58, by - 160), (bx + 66, by - 1090)], 5, 0.6, ink=WHITE)
    p.el(p.hand([(bx - 110, by - 190), (bx + 210, by - 190), (bx + 200, by - 110), (bx - 100, by - 110)], 0.8, True), C1, True, 6)
    for k in range(3):
        p.line([(bx - 96, by - 170 + k * 22), (bx + 196, by - 170 + k * 22)], 3, 0.6)
    tuft = [(bx - 100, by - 112), (bx + 200, by - 112), (bx + 250, by + 120), (bx + 120, by + 150), (bx - 40, by + 150), (bx - 170, by + 120)]
    p.el(p.hand(tuft, 2.0, True), "url(#hatch1)", True, 5, offset=False)
    for k in range(30):
        u = k / 29
        x0 = lerp(bx - 96, bx + 196, u)
        x1 = lerp(bx - 170, bx + 250, u)
        p.line([(x0, by - 110), (x1 + math.sin(k * 1.7) * 8, by + 120 + (k % 4) * 8)], 2.6, 1.2)
    END(p)
    for k in range(9):           # poussière soulevée
        x, y = 600 + (k * 53) % 220 - pose * 24, 600 + (k * 37) % 240
        p.raw(f'<circle cx="{x}" cy="{y}" r="{5 + k % 3}" fill="{INK}" opacity="0.55"/>')
    motion_lines(p, [((230, 480), (180, 460)), ((220, 620), (160, 620)), ((230, 760), (170, 780))], 7)
    # l'ourlet de la jupe et les sabots de la bonne, en haut à droite
    sk = [(480, -40), (1100, -40), (1100, 170), (1000, 200), (880, 180), (760, 210), (600, 186)]
    p.raw(f'<path d="{p.hand(sk, 1.0, True)}" fill="{C1}" transform="translate({-DX},{-DY})" filter="url(#spk)"/><path d="{p.hand(sk, 1.0, True)}" fill="{INK}"/>')
    p.el(p.hand([(560, 180), (1060, 170), (1070, 226), (570, 236)], 1.0, True), "url(#hatch2)", True, 4, offset=False)
    for x in (680, 900):
        p.line([(x, 210), (x + 4, 270)], 34, 0.4)
        clog = [(x - 110, 300), (x - 40, 268), (x + 50, 262), (x + 60, 300), (x + 40, 330), (x - 90, 330)]
        p.raw(f'<path d="{sm(clog, n=4)}" fill="{INK}"/>')
        p.line([(x - 80, 300), (x - 30, 284)], 4, 0.3, ink=WHITE)
    return p.svg()


# ================================================================ PLAN 25 : la lumière chaude (fenêtre grande ouverte, boucle)
def sky25():
    p = Pen(251)
    p.raw(paper_rect())
    # ciel orange et soleil, vus par la fenêtre ; mur clair autour
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#wall)" opacity="0.5"/>')
    win = [(220, 160), (860, 160), (860, 1000), (220, 1000)]
    p.raw(f'<path d="{p.hand(win, 1.2, True)}" fill="{C1}" transform="translate({DX},{DY})" filter="url(#spk)"/>')
    p.raw(f'<path d="{p.hand(win, 1.2, True)}" fill="url(#dots1b)" opacity="0.5"/>')
    sx, sy = 540, 520
    for k in range(18):
        a = math.radians(k * 20)
        p.line([(sx + math.cos(a) * 170, sy + math.sin(a) * 170), (sx + math.cos(a) * 300, sy + math.sin(a) * 300)], 6, 1.2)
    p.el(p.hand(ell(sx, sy, 140, 140, 20), 1.2, True), None, True, 6)
    p.raw(f'<path d="{p.hand(ell(sx, sy, 140, 140, 20), 1.2, True)}" fill="url(#dots1)" opacity="0.6"/>')
    p.raw(f'<path d="{p.hand([(224, 860), (360, 800), (520, 840), (700, 780), (856, 830), (856, 996), (224, 996)], 1.6, True)}" fill="{C2}"/>')
    for k in range(6):
        x = 260 + k * 110
        p.line([(x, 880), (x + 40, 860)], 3, 1)
    # dormant de la fenêtre
    p.line([(200, 1020), (200, 140), (880, 140), (880, 1020)], 22, 1.2, ink=WHITE)
    p.line([(180, 1040), (180, 120), (900, 120), (900, 1040)], 6, 1.2)
    p.el(p.hand([(150, 1000), (930, 1000), (950, 1060), (130, 1060)], 1.0, True), C1, True, 6)
    p.raw(grain())
    return p.svg()


def open25(pose):
    p = Pen(252)
    # les deux battants ouverts vers l'intérieur, en perspective
    for side in (-1, 1):
        x0 = 540 + side * 330
        x1 = 540 + side * 520
        leaf = [(x0, 150), (x1, 90 - pose * 6), (x1, 1080 + pose * 6), (x0, 1010)]
        p.el(p.hand(leaf, 1.2, True), None, True, 7)
        p.raw(f'<path d="{p.hand(leaf, 1.2, True)}" fill="url(#dots1)" opacity="0.35"/>')
        p.line([(x0, 580), (x1, 585)], 6, 1)
        p.line([((x0 + x1) / 2, 130), ((x0 + x1) / 2, 1046)], 6, 1)
    # rideaux verts qui se gonflent
    for side in (-1, 1):
        b = 30 + pose * 30
        cur = [(540 + side * 300, 120), (540 + side * 380, 120), (540 + side * 400, 500), (540 + side * 360, 980),
               (540 + side * (300 - b), 940), (540 + side * (250 - b), 560), (540 + side * 280, 300)]
        p.el(p.hand(cur, 1.4, True), C2, True, 6)
        for k in range(3):
            p.line([(540 + side * (310 + k * 22), 140), (540 + side * (290 - b * 0.6 + k * 26), 560), (540 + side * (320 + k * 18), 940)], 3, 1.4)
    # pot de géraniums sur l'appui
    p.el(p.hand([(470, 900), (610, 900), (590, 1000), (490, 1000)], 0.8, True), C1, True, 6)
    for (x, y) in ((500, 840), (540, 810), (585, 845), (520, 870), (570, 875)):
        p.el(sm(ell(x, y, 30, 26, 10), n=4), C1 if (x + y) % 2 else C2, True, 4)
    motion_lines(p, [((420, 300), (380, 260)), ((660, 300), (700, 260)), ((540, 230), (540, 180))], 6)
    return p.svg()


# ================================================================ PLAN 26 : le tramway vers la campagne (32 images)
def tram26(t):
    p = Pen(261)
    p.raw(paper_rect())
    # la campagne qui défile derrière les vitres
    off = -t * 700
    p.raw(f'<rect width="{W}" height="620" fill="url(#dots1)" opacity="0.6"/>')
    p.raw(f'<circle cx="{820 + off * 0.05:.0f}" cy="170" r="70" fill="{C1}" stroke="{INK}" stroke-width="5"/>')
    hills = [(x + off * 0.4, 430 + 50 * math.sin(x / 160)) for x in range(-200, 2200, 80)]
    p.el(p.hand(hills + [(2200 + off * 0.4, 640), (-200 + off * 0.4, 640)], 1.4, True), "url(#hatch2)", True, 5, offset=False)
    for k in range(14):                     # arbres et poteaux, au premier plan, qui filent plus vite
        x = 100 + k * 190 + off
        if -80 < x < W + 80:
            p.line([(x, 640), (x, 470)], 6, 1)
            p.el(p.hand(ell(x, 430, 60, 70, 14), 1.2, True), C2, True, 5)
    # la caisse du tram : montants, bandeau, banquette
    p.el(p.hand([(-20, -20), (W + 20, -20), (W + 20, 70), (-20, 70)], 1.2, True), C1, True, 6)
    for x in (-10, 360, 720, 1090):
        p.el(p.hand([(x - 30, 60), (x + 30, 60), (x + 30, 660), (x - 30, 660)], 0.8, True), C1, True, 5)
    p.el(p.hand([(-20, 640), (W + 20, 640), (W + 20, 720), (-20, 720)], 1.0, True), "url(#hatch1)", True, 6, offset=False)
    p.el(p.hand([(-20, 720), (W + 20, 720), (W + 20, H + 20), (-20, H + 20)], 1.2, True), None, True, 5, base=False)
    p.raw(f'<rect y="720" width="{W}" height="{H - 720}" fill="url(#hatch1)" opacity="0.25"/>')
    # poignées qui se balancent
    for k, x in enumerate((180, 540, 900)):
        a = math.sin(t * 8 + k) * 8
        G(p, a, x, 70)
        p.line([(x, 70), (x, 170)], 4, 0.4)
        p.el(sm(ell(x, 196, 24, 28, 12), n=4), None, True, 5)
        END(p)
    p.raw(grain())
    return p.svg()


def seated(p, cx, by, s, hat="bowler", flower=False):
    """Silhouette assise de profil (regard vers la droite)."""
    def S(pts):
        return [(cx + x * s, by + y * s) for x, y in pts]
    head = S(ell(10, -560, 56, 64, 14))
    nose = S([(62, -566), (82, -540), (60, -534)])
    torso = S([(-70, -500), (60, -500), (90, -420), (80, -250), (-80, -250), (-90, -420)])
    lap = S([(-80, -270), (200, -280), (210, -200), (-80, -190)])
    shin = S([(140, -230), (210, -230), (210, 0), (150, 0)])
    shapes = [sm(head, n=4), poly(nose), p.hand(torso, 0.6, True), p.hand(lap, 0.6, True), p.hand(shin, 0.6, True)]
    if hat == "bowler":
        shapes += [sm(S(ell(10, -616, 54, 40, 12)), n=4), sm(S(ell(10, -596, 90, 14, 12)), n=3)]
    else:
        shapes += [sm(S(ell(0, -614, 70, 30, 12)), n=4), sm(S(ell(0, -598, 110, 16, 12)), n=3)]
    q = "".join(f'<path d="{d}" fill="{C1}"/>' for d in shapes)
    p.raw(f'<g transform="translate({-DX * 1.3},{-DY * 0.6})" filter="url(#spk)">{q}</g>')
    p.raw(q.replace(C1, INK))
    if flower:
        p.raw(f'<circle cx="{cx + 50 * s:.0f}" cy="{by - 628 * s:.0f}" r="{16 * s:.0f}" fill="{C1}" stroke="{INK}" stroke-width="3"/>')


def family26(t):
    p = Pen(262)
    seated(p, 170, 1060, 1.0, "bowler")
    seated(p, 430, 1060, 0.96, "lady", flower=True)
    # Grete : assise, puis debout qui s'étire (fin du livre)
    up = ease(max(0.0, min(1.0, (t - 0.45) / 0.3)))
    gx, base = 740, 1060
    def S(pts):
        return [(gx + x, base + y) for x, y in pts]
    hy = lerp(-530, -820, up)
    head = S(ell(0, hy, 54, 62, 14))
    body = S([(-70, hy + 60), (70, hy + 60), (80, hy + 280), (60, hy + 340), (-60, hy + 340), (-80, hy + 280)])
    skirt = S([(-60, hy + 330), (60, hy + 330), (lerp(200, 140, up), lerp(-200, -10, up)), (lerp(-80, -140, up), lerp(-190, -10, up))])
    armL = S([(-60, hy + 80), (lerp(-120, -110, up), lerp(hy + 220, hy - 60, up)), (lerp(-60, -60, up), lerp(hy + 300, hy - 160, up))])
    armR = S([(60, hy + 80), (lerp(110, 110, up), lerp(hy + 220, hy - 60, up)), (lerp(60, 50, up), lerp(hy + 300, hy - 170, up))])
    shapes = [sm(head, n=4), p.hand(body, 0.6, True), p.hand(skirt, 0.6, True)]
    q = "".join(f'<path d="{d}" fill="{C1}"/>' for d in shapes)
    q += "".join(f'<path d="{sm(a, False, n=4)}" fill="none" stroke="{C1}" stroke-width="30" stroke-linecap="round" stroke-linejoin="round"/>' for a in (armL, armR))
    p.raw(f'<g transform="translate({-DX * 1.3},{-DY * 0.6})" filter="url(#spk)">{q}</g>')
    p.raw(q.replace(C1, INK))
    bx, by_ = gx, base + hy - 62
    p.el(poly([(bx, by_), (bx + 50, by_ - 36), (bx + 56, by_ + 26)]), C2, True, 4)
    p.el(poly([(bx, by_), (bx - 50, by_ - 36), (bx - 56, by_ + 26)]), C2, True, 4)
    if up > 0.5:
        motion_lines(p, [((gx - 170, base + hy - 120), (gx - 220, base + hy - 160)), ((gx + 170, base + hy - 120), (gx + 220, base + hy - 160))], 6)
    return p.svg()


def plans_23_26():
    P = {k: [] for k in ("p23", "p24", "p25", "p26")}
    o23 = once_seeds(28)
    for i, s in enumerate(o23):
        t = i / (len(o23) - 1)
        set_inks(ease(t))
        P["p23"].append([doc(room23(t), s, False, wob=4.5), doc(gregor23(t), s, True, (8, 22, 14, 0.4))])
    set_inks(1.0)
    for i, s in enumerate(SEEDS[:4]):
        P["p24"].append([doc(floor24(), s, False, wob=4.5), doc(broom24(i % 2), s, True, (16, 22, 12, 0.36))])
    set_inks(0.0)
    for i, s in enumerate(SEEDS[:3]):
        P["p25"].append([doc(sky25(), s, False, wob=4.5), doc(open25(i % 2), s, True, (12, 18, 12, 0.3))])
    o26 = once_seeds(32)
    for i, s in enumerate(o26):
        t = i / (len(o26) - 1)
        P["p26"].append([doc(tram26(t), s, False, wob=4.5), doc(family26(t), s, True, (14, 20, 12, 0.36))])
    return P



# ================================================================ PLAN 22 : le silence (« … » qui s'écrit, 4 images)
def dusk22():
    """Même aplat orange que la série, avec ses matières : mouchetis, trame, motif du papier peint, grain."""
    p = Pen(221)
    p.raw(f'<rect width="{W}" height="{H}" fill="{C1}"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#dots1b)" filter="url(#spk)"/>')
    p.raw(f'<rect width="{W}" height="{H}" fill="url(#wall)" opacity="0.18"/>')
    p.raw(grain())
    return p.svg()


def hush22(n):
    """Bulle de BD vide, puis les points de suspension qui s'écrivent un à un (n = 0 à 3)."""
    p = Pen(222)
    cx, cy = 520, 560
    bub = p.hand(ell(cx, cy, 340, 240, 22), 3.0, True)
    tail = [(cx - 170, cy + 190), (cx - 300, cy + 420), (cx - 30, cy + 226)]
    # double vert décalé (défaut de calage), puis le papier de la bulle
    p.raw(f'<g transform="translate({DX * 2},{DY * 2})" filter="url(#spk)"><path d="{bub}" fill="{C2}"/><path d="{poly(tail)}" fill="{C2}"/></g>')
    p.raw(f'<path d="{bub}" fill="{PAPER}"/><path d="{poly(tail)}" fill="{PAPER}"/>')
    p.raw(f'<path d="{bub}" fill="url(#dots2)" opacity="0.22"/>')
    p.raw(f'<path d="{bub}" fill="none" stroke="{INK}" stroke-width="9" stroke-linejoin="round"/>')
    p.line([tail[0], tail[1], tail[2]], 9, 1.4)
    p.raw(f'<path d="M{cx - 180},{cy + 188} L{cx - 20},{cy + 222}" stroke="{PAPER}" stroke-width="16"/>')
    p.line([(cx - 230, cy - 150), (cx - 120, cy - 200)], 7, 1, ink=WHITE)
    for k in range(n):
        x = cx - 160 + k * 160
        p.raw(f'<circle cx="{x + DX * 1.5}" cy="{cy + DY * 1.5}" r="52" fill="{C2}" filter="url(#spk)"/>')
        p.raw(f'<path d="{p.hand(ell(x, cy, 50, 47, 14), 2.0, True)}" fill="{INK}"/>')
        p.line([(x - 22, cy - 22), (x - 8, cy - 32)], 6, 0.4, ink=WHITE)
    return p.svg()


def plans():
    P = {k: [] for k in ("p4", "p8", "p9", "p10", "p11", "p12", "p13", "p14")}
    for i, s in enumerate(SEEDS[:4]):
        pose = i % 2
        sh = (16, 20, 12, 0.36)
        if i < 3:
            P["p4"].append([doc(bedroom4(), s, False, wob=4.5), doc(gregor4(i), s, True, (14, 18, 10, 0.4)),
                            doc(case4(i), s, True, sh), doc(clock4(i), s, True, sh), doc(quilt4(i), s, True, (8, -10, 8, 0.3))])
            P["p8"].append([doc(door8(), s, False, wob=4.5), doc(jaws8(pose), s, True, sh, tf="rotate(-2 540 700)")])
            P["p9"].append([doc(stair9(), s, False, wob=4.5), doc(runner9(pose), s, True, (0, 16, 10, 0.32))])
            P["p10"].append([doc(table10(), s, False, wob=4.5), doc(pot10(pose), s, True, sh), doc(mother10(pose), s, True, sh)])
            P["p12"].append([doc(flat12(), s, False, wob=4.5), doc(blam12(pose), s, True, (14, 18, 10, 0.4))])
            P["p13"].append([doc(floor13(), s, False, wob=4.5), doc(plate13(pose), s, True, (14, 26, 14, 0.4), tf="rotate(-3 540 760)")])
        # la canne : 4 images, secousse de caméra
        jx, jy, ja = ((0, 0, 0), (14, -10, 1.2), (-10, 8, -0.8), (6, 12, 0.6))[i]
        tf = f"translate({jx},{jy}) rotate({ja} 540 680)"
        P["p11"].append([doc(door11(), s, False, wob=4.5), doc(stuck11(pose), s, True, sh, tf=tf), doc(cane11(pose), s, True, (18, 24, 12, 0.4), tf=tf)])
        P["p14"].append([doc(ceiling14(), s, False, wob=4.5), doc(gregor14(pose), s, True, (10, 40, 18, 0.3))])
    P.update(plans_15_21())
    P.update(plans_23_26())
    set_inks(0.0)
    P["p22"] = [[doc(dusk22(), s, False, wob=4.5), doc(hush22(n), s, True, (14, 20, 12, 0.4), tf="rotate(-2 540 680)")]
                for n, s in zip((0, 1, 2, 3), once_seeds(4))]
    return P


if __name__ == "__main__":
    skip = {_args[_args.index("--scripts") + 1]} if "--scripts" in _args else set()
    only = [a for a in _args if not a.startswith("--") and a not in skip]
    P = plans()
    if only:
        P = {k: v for k, v in P.items() if k in only}
    if "--brouillon" in _args:
        print(make_plans(P, "out", draft=True, book=BOOK))
    else:
        print(make_plans(P, "out", "img", book=BOOK))
