"""Livre 4 · 27a et 27b, nouvelle version : champ et contrechamp de la foule."""
import random, sys
from pathlib import Path
import planches as Q
import affiches as A
from affiches import p, tr, el, g, clip, poly, lissage, HOMME, TRAMES, ROUGE, INK, OCRE, SABLE, CREAM, NOIX

TETE = [(-.50, 1.2, 1), (-.47, .52), (-.34, .34), (-.13, .27), (-.12, .20, 1), (-.175, .08), (-.17, -.06), (-.10, -.16), (0, -.19), (.10, -.16), (.17, -.06), (.175, .08), (.12, .20, 1), (.13, .27), (.34, .34), (.47, .52), (.50, 1.2, 1)]
COIFFE = {
    'haut': 'M-.31 -.055Q0 -.005 .31 -.055L.30 -.095L.185 -.105L.20 -.50Q0 -.53 -.20 -.50L-.185 -.105L-.30 -.095Z',
    'melon': 'M-.29 -.05Q0 0 .29 -.05L.28 -.09L.20 -.10Q.21 -.32 0 -.33Q-.21 -.32 -.20 -.10L-.28 -.09Z',
    'casquette': 'M-.21 -.04Q-.26 -.22 -.04 -.26Q.20 -.26 .22 -.10L.36 -.03L.34 .005Q.10 -.05 -.21 -.04Z',
    'fichu': 'M0 -.25C-.20 -.25 -.24 -.06 -.23 .10C-.23 .22 -.30 .30 -.42 .42L.42 .42C.30 .30 .23 .22 .23 .10C.24 -.06 .20 -.25 0 -.25Z',
    'nu': 'M-.17 -.02Q-.20 -.22 0 -.225Q.20 -.22 .17 -.02Z'}


def buste(x, y, k, quoi, a=0, col=INK):
    return g(f'translate({x} {y}) rotate({a}) scale({k})', p(poly(lissage(TETE)), col) + p(COIFFE[quoi], col))


def p27a():
    """À tous : une foule compacte devant le soleil, et lui, minuscule, dans le seul couloir de lumière."""
    s = p('M-10 -10H1100V1400H-10Z', OCRE) + el(540, 470, 430, 430, ROUGE)
    s += p('M-10 -10H1100V300L-10 860Z', INK, op=.0)
    fond = [(-20, 640, 190, 'melon'), (110, 610, 190, 'fichu'), (232, 588, 190, 'haut'), (352, 616, 190, 'nu'), (470, 580, 195, 'casquette'), (596, 596, 190, 'haut'), (716, 624, 190, 'fichu'), (836, 584, 190, 'melon'), (960, 612, 190, 'haut'), (1070, 600, 200, 'nu')]
    for x, y, k, q in fond: s += buste(x, y, k, q, col='#5c1420')
    s += p('M-10 740H1100V1000H-10Z', '#5c1420')
    front = [(30, 740, 250, 'haut'), (190, 772, 240, 'fichu'), (344, 730, 250, 'melon'), (500, 780, 236, 'fichu'), (640, 736, 250, 'haut'), (796, 768, 240, 'casquette'), (944, 726, 250, 'melon'), (1086, 770, 240, 'fichu')]
    for x, y, k, q in front: s += buste(x, y, k, q)
    s += p('M-10 940H1100V1400H-10Z', INK)
    # couloir de lumière
    s += p('M508 1010H572L860 1400H220Z', OCRE)
    s += p('M526 1206L554 1206L640 1400H440Z', INK) + g('translate(540 1210)', p(poly([(u*150, -v*150) for u, v in lissage(HOMME)]), INK))
    return s


def p27b():
    """Il embrasse la terre : son dos et la terre ne font plus qu'une seule masse noire."""
    s = p('M-10 -10H1100V1400H-10Z', ROUGE) + el(448, 640, 392, 392, OCRE)
    s += p('M-10 -10H1100V60L-10 560Z', INK, op=.5)
    # la ville au loin, la croix du dôme
    loin = A.ville(985, .52, col='#5c1420', graine=5)
    s += loin
    s += g('translate(812 -60)', p('M70 1080V800Q70 706 176 694Q282 706 282 800V1080Z', '#5c1420') + p('M158 700V664H194V700ZM168 668V624H146V608H168V576H184V608H206V624H184V668Z', '#5c1420'))
    # lui, prosterné, soudé au sol
    P = [(130, 1012, 1), (150, 988), (214, 974), (268, 976), (252, 950), (262, 900), (300, 862), (352, 852), (398, 872), (428, 880, 1), (452, 842), (520, 786), (630, 728), (742, 700), (838, 716),
         (900, 772), (926, 850), (934, 910), (968, 934), (984, 972), (978, 1012, 1), (978, 1060, 1), (130, 1060, 1)]
    s += p(poly(lissage(P)), INK)
    s += p('M514 1004L566 928Q610 946 664 934Q676 976 668 1004Z', OCRE)          # le jour entre le bras et la cuisse
    s += p('M412 1004Q440 976 436 934L492 926L470 1004Z', OCRE)          # et sous la nuque
    s += p('M-10 1004H1100V1400H-10Z', INK)
    # pavés à peine éclairés
    ys = [1040, 1072, 1116, 1176, 1256, 1366]
    for i, y in enumerate(ys):
        s += tr(f'M-10 {y}H1100', NOIX, 3+i*.6)
        if i+1 < len(ys):
            for n in range(-9, 10):
                u = n + (i % 2)*.5; h = lambda t: 540 + u*(t-930)*1.05
                s += tr(f'M{h(y):.0f} {y}L{h(ys[i+1]):.0f} {ys[i+1]}', NOIX, 3+i*.6)
    return s


if __name__ == '__main__':
    Q.PLANS = {'27a': p27a, '27b': p27b}
    out = Path('out/crime-affiches'); d = Q.riso.defs; Q.riso.defs = lambda n: d(n) + TRAMES
    src = Q.rendre
    for n in (sys.argv[1:] or Q.PLANS): src(n, out)
