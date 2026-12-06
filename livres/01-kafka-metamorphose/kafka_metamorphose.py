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

Les plans 1 à 7 et 27 ont été dessinés dans d'autres conversations : leur code n'est pas dans ce fichier
(ce script ne réécrit jamais leurs images).

Lancer depuis la racine du dépôt :
    python livres/01-kafka-metamorphose/kafka_metamorphose.py --brouillon p13   mise au point, planche out/brouillon.jpg
    python livres/01-kafka-metamorphose/kafka_metamorphose.py p8 p9             rendu définitif dans img/
    python livres/01-kafka-metamorphose/kafka_metamorphose.py                   tous les plans de ce fichier
Option : --scripts <dossier> si les outils ne sont pas dans ../../outils.
"""
import math, os, sys
_args = sys.argv[1:]
_here = os.path.dirname(os.path.abspath(__file__))
_sd = _args[_args.index("--scripts") + 1] if "--scripts" in _args else next(
    (d for d in (os.path.join(_here, "..", "..", "outils"), os.path.join(os.getcwd(), "outils"), os.path.join(os.getcwd(), "scripts")) if os.path.exists(os.path.join(d, "riso.py"))), "outils")
sys.path.insert(0, _sd)
import riso as R
R.use_palette(c1="#ff6c2f", c2="#00a35a")
from riso import *
from render import make_plans, contact_sheet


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


def head_profile(p):
    """Tête de Gregor en profil perdu (on voit la nuque, l'oreille, le bout de la moustache), droite autour de (0, 0)."""
    skull = [(-30, -104), (30, -104), (72, -60), (80, 0), (66, 60), (30, 96), (-20, 104), (-62, 80), (-80, 30), (-78, -30), (-62, -80)]
    p.el(sm(skull, n=5), None, True, 6)
    p.raw(f'<path d="{sm(ell(-46, 46, 22, 16, 10), n=4)}" fill="{C1}" opacity="0.75"/>')
    hair = [(-66, -76), (-30, -112), (30, -112), (76, -62), (86, 0), (74, 50), (52, 70), (40, 30), (14, 4), (-20, -30), (-50, -44), (-74, -40)]
    p.raw(f'<path d="{sm(hair, n=5)}" fill="{INK}"/>')
    p.el(sm(ell(12, 30, 18, 26, 10, -10), n=4), None, True, 4.5)                      # oreille
    p.raw(f'<path d="M6,22 q8,8 4,18" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>')
    p.raw(f'<path d="{sm([(-74, 52), (-96, 46), (-108, 56), (-92, 62)], n=3)}" fill="{INK}"/>')   # bout de moustache
    p.line([(-70, -40), (-60, -30)], 3, 0.3)                                               # sourcil qui dépasse
    for (ax, ay, sx) in ((-20, -110, -1), (34, -108, 1)):
        pts = [(ax, ay), (ax + sx * 70, ay - 40), (ax + sx * 130, ay + 20), (ax + sx * 150, ay + 120)]
        p.line(pts, 5, 0.8)
        p.raw(f'<circle cx="{pts[-1][0]}" cy="{pts[-1][1]}" r="11" fill="{C1}" stroke="{INK}" stroke-width="3"/>')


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
    p.raw('<g transform="translate(300,890) rotate(180) scale(1.3)">')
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


def plans():
    P = {k: [] for k in ("p8", "p9", "p10", "p11", "p12", "p13", "p14")}
    for i, s in enumerate(SEEDS[:4]):
        pose = i % 2
        sh = (16, 20, 12, 0.36)
        if i < 3:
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
    return P


if __name__ == "__main__":
    skip = {_args[_args.index("--scripts") + 1]} if "--scripts" in _args else set()
    only = [a for a in _args if not a.startswith("--") and a not in skip]
    brouillon = "--brouillon" in _args
    P = plans()
    if only:
        P = {k: v for k, v in P.items() if k in only}
    print(make_plans(P, "out", "out/brouillon_img" if brouillon else "img"))
    contact_sheet([f"out/{k}_full_1.png" for k in P], "out/brouillon.jpg" if brouillon else "out/planche_kafka.jpg")
