"""Livre 3 · deux propositions pour le plan 7 (« Dès le lendemain, la fièvre. »), images fixes, avec leurs raccords 6 → 7 → 8.
A : vu du plafond, il brûle ; le lit prend la place de la porte, puis devient la bougie. B : la porte reste, vue de l'intérieur ; elle se referme, et son trait de lumière devient la bougie.
PYTHONPATH=outils python3 livres/03-maupassant-le-horla/affiche/pistes_7.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lot2 import *
from pilotes import lit, rideau, tringle, _f
import cv2
from pilotes import effile
ICI = Path(__file__).resolve().parents[1]/'propositions'
BOI, BOIF, BOIC, NUIT = '#6236bd', '#33186e', '#8d62e6', '#160c2c'


def rond_(x, y, r, i=0): return poly(lissage([(x+r*(1+.012*S(3*a+i))*C(a), y+r*(1+.012*S(2*a+2*i))*S(a)) for a in np.linspace(0, 2*math.pi, 25)[:-1]], 6))
def anneaux(x, y, L): return ''.join(p(rond_(x, y, r, i), c) for i, (r, c) in enumerate(L))
def main7():
    """La main ouverte, abandonnée."""
    m = p(poly(lissage([(-13, 26, 1), (-17, -8), (-23, -30), (-22, -50), (-8, -57), (10, -57), (22, -50), (23, -30), (17, -8), (13, 26, 1)], 6)), INK)
    for x, l, e, w in ((-16, 33, -8, 6.6), (-5.5, 42, -2, 7), (5.5, 40, 4, 7), (16, 29, 9, 6.2)): q, b = effile([(x, -40), (x+e*.6, -52-l*.45), (x+e*.8, -52-l)], (w, w, w*.92, w*.74)); m += p(q, INK)+el(b[0], b[1], b[2], b[2], INK)
    q, b = effile([(-10, -6), (-32, -26), (-41, -54)], (10, 8.5, 7.5, 5.6)); return m+p(q, INK)+el(b[0], b[1], b[2], b[2], INK)


# ------------------------------------------------------------ A : vu du plafond, sa tête au centre de la chaleur
HX, HY = 540, 372
def plan7a():
    HALO = [(900, '#21123f'), (740, '#2d1a57'), (600, '#3d1e82'), (475, '#5529ae'), (360, V), (255, '#a57bf6')]
    r_ = random.Random(3); s = fond(NUIT)+anneaux(HX, HY, HALO); J = ''
    for i in range(14):                                    # le plancher : lames, joints, clous, veines ; il s'éteint loin de lui
        x = -10+i*84; J += tr(f'M{x} -10V1400', NUIT, 4, .75)
        for y in (r_.uniform(20, 380), r_.uniform(480, 860), r_.uniform(940, 1330)): J += tr(f'M{x} {y:.0f}h84', NUIT, 4, .75)+''.join(el(x+u, round(y+v), 2.6, 2.6, NUIT) for u in (13, 71) for v in (-12, 12))+tr(f'M{x+r_.uniform(22, 60):.0f} {y+50:.0f}q{r_.uniform(-12, 12):.0f} 50 2 {r_.uniform(80, 150):.0f}', NUIT, 2.6, .35)
    s += J
    # le tapis au pied du lit
    T = 'M196 800H884V1180H196Z'; s += ''.join(tr(f'M{x} 1180v22', '#a98aee', 3.4) for x in range(202, 884, 12))+p('M196 800H884V1180H196Z', '#170d30')+R(212, 800, 868, 1164, '#4a2499')+R(222, 800, 858, 1154, '#1c1038')+R(258, 800, 822, 1118, '#33186e')
    s += ''.join(p(f'M{x} 1136l13 -13l13 13l-13 13Z', '#8d5bec') for x in range(232, 846, 31))+''.join(p(f'M{x} {y}l12 -12l12 12l-12 12Z', '#8d5bec') for x in (228, 828) for y in range(824, 1118, 31))
    s += ''.join(p(f'M{x} {y}q17 -26 34 0q-17 26 -34 0Z', '#4a2499') for i, x in enumerate(range(272, 800, 46)) for y in (1040+22*(i % 2), 1088-22*(i % 2)))
    # l'ombre du lit, à l'opposé de la chaleur
    s += p('M352 300H728L786 1100H294Z', NUIT, op=.7)
    # le lit bateau vu d'en haut
    s += p('M346 214H734V1040H346Z', BOI)+p('M360 214H720V1040H360Z', BOIF)
    D = 'M368 222H712V1034H368Z'; s += p(D, PAP)
    s += clip(D, ''.join(tr(f'M{x0} {y0}Q{x1} {y1} {x2} {y2}', LIL, 6) for x0, y0, x1, y1, x2, y2 in ((384, 520, 400, 580, 380, 640), (404, 500, 424, 560, 410, 600), (694, 640, 684, 600, 700, 566))))
    # l'oreiller, creusé par la tête ; la brûlure passe dans le linge
    OR = poly(lissage([(386, 258), (450, 240), (540, 247), (630, 240), (694, 258), (703, 360), (690, 462), (620, 478), (540, 470), (460, 478), (390, 462), (377, 360)], 8))
    s += g('translate(0 9)', p(OR, '#a98aee'))+p(OR, '#fffaf0')+clip(OR, anneaux(HX, HY, [(176, '#e2d4f7'), (142, LIL), (109, '#a57bf6'), (80, V)]))+clip(OR, ''.join(tr(f'M{HX+90*C(a):.0f} {HY+90*S(a):.0f}Q{HX+118*C(a+.14):.0f} {HY+118*S(a+.14):.0f} {HX+138*C(a):.0f} {HY+138*S(a):.0f}', '#8d5bec', 5) for a in (-2.7, -2.2, -.9, -.4, .3, 2.8)))
    # lui : la chemise de nuit ouverte, un bras tombé hors du lit
    s += p(poly(lissage([(508, 442, 1), (462, 458), (430, 490), (422, 640, 1), (658, 640, 1), (650, 490), (618, 458), (572, 442, 1)], 8)), PAP)+p(poly(lissage([(508, 442, 1), (462, 458), (430, 490), (422, 640, 1), (458, 640, 1), (460, 510), (500, 470)], 8)), LIL)
    s += p('M516 430H564L566 446L540 500L514 446Z', INK)+tr('M512 446L540 502L568 446M540 504V620', '#a98aee', 5)+tr('M598 520Q612 560 606 620', LIL, 6)
    s += p(poly(lissage([(484, 372), (486, 332), (506, 306), (540, 298), (574, 306), (594, 332), (596, 372), (590, 408), (570, 434), (540, 446), (510, 434), (490, 408)], 8)), INK)+el(482, 380, 8, 15, INK)+el(598, 380, 8, 15, INK)
    s += tr('M506 428Q540 458 574 428', '#8d5bec', 5)
    s += p(poly(lissage([(484, 326), (506, 304), (540, 297), (574, 304), (596, 326), (603, 344), (590, 349), (566, 340), (540, 345), (512, 339), (490, 350), (477, 344)], 8)), G)+tr('M496 326Q540 306 584 326M502 336Q540 324 578 334', GF, 4)
    s += membre([(630, 496), (724, 566), (792, 668)], (30, 25, 18), PAP)+p(poly(lissage([(622, 520), (716, 588), (778, 676), (784, 668), (722, 574), (634, 506)], 8)), '#a98aee')+p('M774 676L800 658L808 670L782 688Z', LIL)+g('translate(797 680) rotate(147) scale(.80)', main7())
    # la couette, repoussée de travers : de longs plis tirés, un revers clair
    CO = poly(lissage([(352, 646, 1), (420, 622), (500, 634), (590, 600), (660, 606), (734, 566, 1), (742, 700), (736, 860), (744, 1040, 1), (338, 1040, 1), (346, 860), (338, 740)], 10))
    s += g('translate(0 14)', p(CO, NUIT, op=.35))+p(CO, VF)+clip(CO, anneaux(HX, HY, [(610, '#5a2fb4'), (470, '#6d37d0'), (352, V)]))
    for x0, y0, x1, y1, w in ((400, 640, 372, 1040, 20), (470, 640, 436, 1040, 26), (556, 624, 512, 1040, 22), (630, 612, 606, 1040, 28), (700, 590, 688, 1040, 20)):
        xm, ym = (x0+x1)/2+16, (y0+y1)/2; s += clip(CO, p(f'M{x0} {y0}Q{xm} {ym} {x1+w} {y1}H{x1-w*.5:.0f}Q{xm-w*.9:.0f} {ym} {x0} {y0}Z', '#3d1e82')+p(f'M{x0+3} {y0+30}Q{xm+w*.55:.0f} {ym} {x1+w+16} {y1}h9Q{xm+w*.55+9:.0f} {ym} {x0+3} {y0+30}Z', '#a57bf6'))
    s += clip(CO, p('M330 640C420 600 500 630 590 594C660 590 700 572 750 548V604C700 624 660 640 594 640C500 676 420 660 330 694Z', PAP)+p('M330 682C420 648 500 664 594 628C660 628 700 612 750 592V604C700 624 660 640 594 640C500 676 420 660 330 694Z', LIL))
    # les deux bouts enroulés
    for y, d in ((206, 1), (1046, -1)): s += p(f'M326 {y-20}C430 {y-34} 650 {y-34} 754 {y-20}V{y+20}C650 {y+8} 430 {y+8} 326 {y+20}Z', BOI)+p(f'M326 {y+6}C430 {y-6} 650 {y-6} 754 {y+6}V{y+20}C650 {y+8} 430 {y+8} 326 {y+20}Z', BOIF)+tr(f'M344 {y-12}C440 {y-23} 640 {y-23} 736 {y-12}', BOIC, 4)
    # la table de nuit (la fiole, le verre, la cuillère) et la cuvette : l'eau y fait déjà ses ronds
    s += g('translate(196 366) scale(.86)', el(-16, 14, 110, 110, NUIT, op=.7)+el(0, 0, 104, 104, INK)+el(0, 0, 92, 92, '#4a2499')+tr('M-70 -40Q0 -80 70 -40M-84 10Q0 -20 84 10M-70 54Q0 30 70 54', '#3a1c7c', 4)+el(-28, -34, 30, 30, PAP)+el(-28, -34, 23, 23, G)+el(-32, -38, 11, 6, '#c9efe6')+el(38, -18, 22, 22, '#8d5bec')+el(38, -18, 11, 11, INK)+el(35, -21, 4, 4, LIL)+el(44, 34, 17, 17, '#8d5bec')+el(44, 34, 8, 8, INK)+tr('M-52 44L10 32', LIL, 6)+el(-56, 45, 14, 9, LIL))
    s += g('translate(908 420) scale(.86)', el(16, 14, 118, 118, NUIT, op=.7)+el(0, 0, 112, 112, PAP)+el(0, 0, 101, 101, LIL)+el(4, 5, 93, 93, GF)+el(0, 0, 90, 90, G)+''.join(el(-8, 6, r, r, 'none', c, 5) for r, c in ((66, '#a9e4d6'), (41, PAP), (16, '#a9e4d6'))))
    # ses pantoufles
    for x, a in ((262, -12), (302, 5)): s += g(f'translate({x} 1010) rotate({a}) scale(.62)', p('M-20 40C-26 0 -26 -46 0 -52C26 -46 26 0 20 40C16 62 -16 62 -20 40Z', INK)+p('M-20 0C-24 -36 -16 -50 0 -52C16 -50 24 -36 20 0C8 -10 -8 -10 -20 0Z', '#a57bf6'))
    return s


# ------------------------------------------------------------ B : la porte est restée, on est passé de l'autre côté
PX, PY0, PY1, PL = 540, 470, 880, 114
def plan7b(t=21.2, ferme=0.):
    """ferme : 0 la porte grande ouverte, 1 un trait de lumière."""
    f = ferme; s = fond('#2d1a57')+papier(-270, 1400, -340, 880, '#3d2280', 120, 1.); hx, hy = 92, 938
    w = mix(PL, 34, f)
    # la fièvre : elle monte de lui, par ronds, sur le mur
    s += clip('M-10 -10H1090V880H-10Z', g('', anneaux(hx, hy, [(640, '#33186e'), (520, VF), (400, '#6236bd'), (285, V), (180, '#a57bf6')])+papier(-270, 1400, -340, 880, '#5a30b0', 120, 1.).replace('/>', ' />'), round(1-f*.8, 2)))
    # la corniche, la cimaise, deux cadres
    s += R(-10, -10, 1090, 40, NUIT)+R(-10, 40, 1090, 50, '#5a30b0')+R(-10, 846, 1090, 880, '#21123f')+R(-10, 842, 1090, 847, '#5a30b0')
    for x, y, a, b in ((286, 300, 62, 80), (420, 236, 44, 44)): s += tr(f'M{x} {y-b}L{x} {y-b-40}', NUIT, 4)+R(x-a, y-b, x+a, y+b, NUIT)+R(x-a+10, y-b+10, x+a-10, y+b-10, '#8d5bec')+R(x-a+18, y-b+18, x+a-18, y+b-18, '#2d1a57')
    s += clip('M242 238H330V362H242Z', p('M230 340Q286 310 342 336V370H230Z', '#4a2499')+cypres(268, 344, 70, '#5a30b0', '#4a2499', '#6236bd')+el(306, 270, 11, 11, LIL))+p('M396 256L420 212L444 256Z', '#4a2499')+el(420, 236, 12, 16, '#8d5bec')
    # la fenêtre, à droite : les rideaux tirés
    s += tringle(716, 1140, 150)+rideau(736, 926, 157, 868, t, V, VF, vent=5, pas=1)+rideau(1120, 930, 157, 868, t+1, V, VF, vent=-5)
    # le plancher, en perspective vers la porte
    s += R(-10, 880, 1090, 1400, '#1c1038')+''.join(tr(f'M{PX+i*62} 880L{PX+i*190} 1400', '#33186e', 4) for i in range(-10, 11))
    r_ = random.Random(6); s += ''.join(tr(f'M{PX+i*62+(i*128)*((y-880)/520):.0f} {y}H{PX+(i+1)*62+((i+1)*128)*((y-880)/520):.0f}', '#33186e', 4) for i in range(-9, 9) for y in (r_.randint(900, 1100), r_.randint(1130, 1380)))
    # la porte et sa lumière ; elle s'ouvre vers nous, à gauche, et montre sa tranche
    s += R(PX-PL-34, PY0-46, PX+PL+34, PY1, '#6236bd')+R(PX-PL-46, PY0-62, PX+PL+46, PY0-40, '#8d5bec')+R(PX-PL-14, PY0-14, PX+PL+14, PY1, '#21123f')+R(PX-PL, PY0, PX+PL, PY1, NUIT)
    lum = teinte(G, PAP, f); s += R(PX-w, PY0, PX+w, PY1, lum)
    if f < .3:                                             # dehors : l'allée, le jardin dans la nuit verte
        s += clip(f'M{PX-PL} {PY0}H{PX+PL}V{PY1}H{PX-PL}Z', p('M400 742C480 726 600 730 690 742V900H400Z', '#4cb3a0')+cypres(462, 752, 170, GF, '#1f6d63', '#3ba18f')+cypres(622, 750, 130, GF, '#1f6d63', '#3ba18f')+cypres(584, 744, 76, '#3ba18f', GF, '#58b5a1')+p('M536 736H552C556 772 588 784 584 812C580 840 566 850 570 882H470C478 846 530 832 536 806C540 786 530 768 536 736Z', '#c9efe6'))
        s += p(poly([(PX-PL, PY0), (PX-PL-96, PY0-34), (PX-PL-96, PY1+58), (PX-PL, PY1)]), VF)+''.join(p(poly([(PX-PL-12, a), (PX-PL-82, a-30*(1-(a-PY0)/410)+(a-PY0)/410*50), (PX-PL-82, b-30*(1-(b-PY0)/410)+(b-PY0)/410*50), (PX-PL-12, b)]), '#33186e') for a, b in ((500, 660), (700, 846)))+R(PX-PL-106, PY0-36, PX-PL-95, PY1+62, LIL)+el(PX-PL-84, 712, 8, 8, PAP)
    # la nappe de lumière au sol, et ses ronds qui avancent jusqu'au lit
    s += p(poly([(PX-w, PY1), (PX+w, PY1), (PX+w*2.9, 1400), (PX-w*2.9, 1400)]), teinte(GF, PAP, f), op=round(mix(.95, .8, f), 2))
    if f < .3:
        s += p(poly([(PX-w*.55, PY1), (PX+w*.55, PY1), (PX+w*1.7, 1400), (PX-w*1.7, 1400)]), G, op=.55)+''.join(tr(f'M{PX+i*62} 880L{PX+i*190} 1400', '#1f6d63', 4, .7) for i in range(-2, 3))
        for x, y, r in ((556, 922, 36), (590, 1000, 52), (574, 1106, 72), (530, 1262, 100)): s += ''.join(el(x, y, r*q, r*q*.27, 'none', PAP, mix(6, 3, q)) for q in (.38, .7, 1.))
    # le lit, le malade
    s += p('M-20 1112H440L470 1168H-20Z', '#0d0a11', op=.8)+g('translate(252 1120) scale(.51)', lit(t, 0, 1, c1='#9a6bf2', lever=.6))
    # la table de nuit au premier plan, sombre : la cuvette, le linge, les fioles
    s += p('M700 1196H1040L1100 1226H660Z', '#4a2499')+p('M660 1226H1100V1246H660Z', '#6236bd')+p('M690 1246H1100V1400H690Z', '#120b20')+R(720, 1272, 1060, 1400, '#21123f')+el(890, 1334, 10, 10, LIL)
    s += p('M820 1128C826 1186 860 1208 912 1208S998 1186 1004 1128Z', PAP)+p('M940 1206C976 1198 998 1176 1004 1128H978C974 1170 960 1194 940 1206Z', LIL)+el(912, 1128, 92, 15, LIL)+el(912, 1130, 82, 11, G)+el(906, 1130, 40, 5, 'none', PAP, 3)
    s += p('M834 1122C826 1150 838 1186 826 1218C842 1226 866 1222 880 1216C870 1186 880 1150 890 1120C870 1112 850 1114 834 1122Z', G)+tr('M850 1124C846 1150 854 1186 848 1216', GF, 4.5)+tr('M868 1122C862 1150 866 1180 864 1212', GF, 4)
    s += p('M712 1212V1140C712 1126 726 1122 728 1110V1086H752V1110C754 1122 768 1126 768 1140V1212Z', '#8d5bec')+R(724, 1070, 756, 1088, PAP)+R(716, 1150, 764, 1190, PAP)+tr('M724 1164H756M724 1176H746', V, 4)+tr('M776 1212V1172Q776 1162 784 1158V1140H800V1158Q808 1162 808 1172V1212Z', LIL, 5)+R(779, 1184, 805, 1210, V)
    if f: s += fond(NUIT, round(.72*f, 2))+R(PX-w, PY0, PX+w, PY1, PAP)
    return s


# ------------------------------------------------------------ les raccords
def porte6(x, y, l, t=19.5):
    """La fin du 6, la porte ouverte amenée en (x, y) au milieu de son cadre, large de l : la place de ce qui suit."""
    from lot1 import MF7
    k = rampe(19.12, 20.5, t); z = mix(1.0, 1.10, _f(17.06, 20.5, t)); ZF = 1/(MF7*1.08); Z = zoom(z, ZF, k); q = (1/z-1/Z)/(1/z-1/ZF); cy = mix(700-20/z, 700-56*1.08, q)
    e = l/(64.8*Z); yp = 680+(641.7-cy)*Z; return g(f'translate({x} {y}) scale({e:.4f}) translate(-540 {-yp:.2f})', plan6(t))


if __name__ == '__main__':
    ICI.mkdir(exist_ok=True); im = lambda svg: Image.fromarray(image(svg)); A, B, H8 = im(plan7a()), im(plan7b()), im(dessin2(22.33))
    A.save(ICI/'07-a.jpg', quality=93); B.save(ICI/'07-b.jpg', quality=93)
    for n, L in (('07-a-raccords', (im(porte6(540, 628, 400)), A, H8)), ('07-b-raccords', (im(porte6(540, 675, 228)), B, im(plan7b(ferme=1.)), H8))):
        o = Image.new('RGB', (len(L)*734-14, 906), 'white'); [o.paste(q.resize((720, 906), Image.LANCZOS), (i*734, 0)) for i, q in enumerate(L)]; o.save(ICI/f'{n}.jpg', quality=90)
