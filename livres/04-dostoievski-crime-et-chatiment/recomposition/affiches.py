"""Livre 4 · lot 1 refait en affiches (2, 9, 11, 12, 16, 17). Grandes masses, pas de contour, pas de personnage.
PYTHONPATH=outils python3 livres/04-dostoievski-crime-et-chatiment/recomposition/affiches.py [2 9 ...]"""
import math, re, sys
from pathlib import Path
import planches as Q
from planches import (L, p, tr, el, g, clip, poly, INK, OCRE, SABLE, CREAM, NOIX, BRUN, LAME, MANCHE, ET, _c)

ROUGE = '#c8182c'      # rouge des planches 1, 4 et 19
TRAMES = (f'<defs><pattern id="tr_n" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(-35)"><rect width="4" height="9" fill="{INK}"/></pattern>'
          f'<pattern id="pt_n" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(18)"><circle cx="5" cy="5" r="2.6" fill="{INK}"/></pattern>'
          f'<pattern id="pt_o" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(18)"><circle cx="5" cy="5" r="2.1" fill="{OCRE}"/></pattern></defs>')


def lissage(pts, n=10):
    """Catmull-Rom fermé ; un point (x, y, 1) reste un angle vif."""
    out, N = [], len(pts)
    for i in range(N):
        a, b, c, d = (pts[(i+k) % N] for k in (-1, 0, 1, 2))
        ta = (0, 0) if len(b) > 2 else ((c[0]-a[0])/2, (c[1]-a[1])/2)
        tb = (0, 0) if len(c) > 2 else ((d[0]-b[0])/2, (d[1]-b[1])/2)
        for j in range(n):
            t = j/n; h1, h2, h3, h4 = 2*t**3-3*t*t+1, t**3-2*t*t+t, -2*t**3+3*t*t, t**3-t*t
            out.append(tuple(h1*b[k]+h2*ta[k]+h3*c[k]+h4*tb[k] for k in (0, 1)))
    return out


def p2():
    X, Y = 528, 664
    s = p('M-10 -10H1100V1400H-10Z', INK) + g('', L(2, 1), .35)
    s += el(X, Y, 592, 592, OCRE)
    # tranche crantée, listel et trame côté ombre
    s += f'<circle cx="{X}" cy="{Y}" r="566" fill="none" stroke="{INK}" stroke-width="30" stroke-dasharray="7 15"/>'
    s += f'<circle cx="{X}" cy="{Y}" r="520" fill="none" stroke="{INK}" stroke-width="9"/>'
    s += clip(f'M{X} {Y-592}A592 592 0 1 0 {X}.1 {Y-592}Z', p('M1150 180Q1040 900 330 1290L700 1360H1200V100Z', 'url(#pt_n)', op=.55))
    # légende d'une vraie pièce : РУБЛЬ, rouble
    for i, c in enumerate('РУБЛЬ'):
        a = 238 - i*13.5
        s += g(f'translate({X+math.sin(math.radians(a))*448:.1f} {Y-math.cos(math.radians(a))*448:.1f}) rotate({a-180:.1f})',
               f'<text x="0" y="34" text-anchor="middle" font-family="DejaVu Serif" font-weight="bold" font-size="96" fill="{INK}">{c}</text>')
    # l'ombre de la hache du plan 1, même place
    hache = p('M724 238Q788 217 866 241L836 751L858 1480H672L712 866Z', INK) + p('M140 283Q410 408 675 327L936 307L950 615L713 634Q420 672 167 922Q60 631 140 283Z', INK)
    s += g('rotate(13 778 536)', hache)
    return s


# silhouette de référence : u en largeur, v en hauteur (0 = pieds, 1 = tête)
HOMME = [(-.125, 0, 1), (-.10, .30, 1), (-.175, .28, 1), (-.150, .50), (-.135, .62), (-.160, .74), (-.12, .822), (-.045, .845, 1), (-.045, .885, 1), (-.072, .92), (-.072, .955, 1),
         (-.14, .955, 1), (-.135, .978, 1), (-.070, .985, 1), (-.062, 1.08, 1), (.062, 1.08, 1), (.070, .985, 1), (.135, .978, 1), (.14, .955, 1), (.072, .955, 1), (.072, .92),
         (.045, .885, 1), (.045, .845, 1), (.12, .822), (.172, .74), (.195, .56), (.190, .40, 1), (.150, .40, 1), (.138, .56, 1), (.175, .28, 1), (.10, .30, 1), (.125, 0, 1), (.03, 0, 1), (0, .27, 1), (-.03, 0, 1)]


def p9():
    s = L(9, range(0, 188))
    s += p('M0 802H1100V1400H0Z', OCRE)
    # pavés : assises qui s'élargissent, joints décalés vers le point de fuite
    ys = [802, 822, 846, 876, 914, 962, 1022, 1096, 1186, 1294, 1420]
    for i, (a, b) in enumerate(zip(ys, ys[1:])):
        s += tr(f'M-10 {a}H1100', INK, 1.6+i*.38, .75)
        for k in range(-14, 15):
            u = k + (i % 2)*.5
            fx = lambda y: 640 + u*118*(y-690)/170
            if -60 < fx(a) < 1140: s += tr(f'M{fx(a):.0f} {a}L{fx(b):.0f} {b}', INK, 1.6+i*.38, .75)
    # grande ombre de façade : la diagonale du 8
    s += p('M-10 -10H560L-10 980Z', INK, op=.80) + p('M-10 980L190 802H-10Z', INK, op=0)
    # un homme minuscule, une ombre immense
    X, Y = 640, 846
    # son ombre n'est pas la sienne : c'est la hache, dans l'axe de celle du plan 10
    cx, cy = 262, 1016; a = math.atan2(X-cx, cy-Y); ux, uy = math.sin(a), -math.cos(a); nx, ny = -uy, ux
    q = lambda d, w: (cx + ux*d + nx*w, cy + uy*d + ny*w)
    D = math.hypot(X-cx, Y-cy)
    s += p(poly([q(-52, -40), q(D, -13), q(D, 13), q(-52, 40)]), INK)
    s += g(f'translate({cx} {cy}) rotate({math.degrees(a):.2f}) scale(1.24)', p('M-104 -72L40 -74Q139 -74 214 -153Q277 -8 218 133Q124 68 40 67L-104 64Z', INK))
    H = [q for q in HOMME]
    s += g(f'translate({X} {Y})', p(poly([(u*118, -v*118) for u, v in lissage(H)]), INK, INK, 1))
    return s


def ville(y, k=1.0, col=INK, fen=OCRE, graine=4):
    import random
    r = random.Random(graine); x = -40; s = ''
    while x < 1120:
        w, h = r.choice([90, 120, 150, 180])*k, r.randint(70, 240)*k
        s += p(f'M{x:.0f} {y+700:.0f}V{y-h:.0f}L{x+w*.18:.0f} {y-h-46*k:.0f}H{x+w*.82:.0f}L{x+w:.0f} {y-h:.0f}V{y+700:.0f}Z', col)
        s += p(f'M{x+w*.62:.0f} {y-h-20*k:.0f}V{y-h-88*k:.0f}h{16*k:.0f}V{y-h:.0f}Z', col)
        for a in range(int(w//(38*k))):
            for b in range(4):
                if r.random() < .55: s += p(f'M{x+(18+a*38)*k:.0f} {y-h+(28+b*56)*k:.0f}h{13*k:.0f}v{26*k:.0f}h{-13*k:.0f}Z', fen)
        x += w - 2
    return s


def p11():
    """Le manteau noir s'ouvre sur la ville rouge du soir ; la hache y pend."""
    s = p('M-10 -10H1100V1400H-10Z', INK)
    ouv = 'M470 -20H690L968 1400H128Z'
    soir = p('M-10 -20H1100V1400H-10Z', ROUGE) + p('M-10 -20H1100V150L-10 640Z', INK, op=.52) + p('M-10 640L1100 150V270L-10 800Z', 'url(#tr_n)', op=.5)
    s += clip(ouv, soir + ville(1040, .95, graine=7))
    # hache pendue par le fer dans la boucle du manteau ; tranchant à la place du rai de lumière du 12
    s += clip(ouv, p('M520 -20H556V360H520Z', INK))
    s += p('M432 268H494V340H432Z', OCRE) + p('M476 268H494V340H476Z', INK, op=.45)
    s += p('M436 430H492L500 1420H424Z', OCRE) + p('M474 430H492L500 1420H476Z', INK, op=.45) + tr('M450 560V1400M462 640V1240', INK, 3, .55)
    s += g('translate(462 378) scale(1.22 -1.22)', p('M-104 -74L40 -76Q139 -76 214 -156Q277 -8 218 136Q124 70 40 69L-104 66Z', INK) + p('M180 -126Q236 -12 184 113L218 136Q277 -8 214 -156Z', CREAM))
    # pans du manteau : revers rabattus, lisières ocre, boutons
    s += p('M470 -20L128 1400H108L446 -20Z', OCRE) + p('M690 -20L968 1400H988L714 -20Z', OCRE)
    s += p('M446 -20L352 372L196 208L262 96L214 -20Z', NOIX) + p('M714 -20L792 372L946 208L884 96L930 -20Z', NOIX)
    s += p('M352 372L196 208L262 96L250 200Z', 'url(#tr_n)') + p('M792 372L946 208L884 96L896 200Z', 'url(#tr_n)')
    for x, y in [(906, 620), (952, 860), (1000, 1100)]: s += el(x, y, 25, 25, OCRE) + el(x-8, y, 4.5, 4.5, INK) + el(x+8, y, 4.5, 4.5, INK)
    return s


def p12():
    """La planche d'origine : même contre-plongée, même escalier, même ombre. Porte et cadre nets."""
    L(12, 0)
    z = list(_c[12][1])
    k = lambda *r: ''.join(ET.tostring(z[i], encoding='unicode') for q in r for i in (q if isinstance(q, range) else [q]))
    s = k(0, 1, 2, 3, 13)
    s += k(range(14, 49), 50, 51)
    s += p('M-20 -20H440L432 575L-20 1000Z', INK, op=.35) + k(56, 57)
    # chambranle noir net, qui avale le halo
    s += p('M396 158L716 132L772 590L404 610Z', INK) + p('M412 176L704 152L746 566L420 584Z', NOIX) + p('M426 190L694 168L734 562L432 580Z', INK)
    s += k(52, 53)
    s += p('M470 226L642 213L646 340L472 352ZM474 380L647 368L652 512L478 524Z', 'none', NOIX, 6)
    s += k(54, 55) + k(58)
    return s


def p16():
    s = p('M-10 -10H1100V1400H-10Z', ROUGE) + g('', L(2, 1), .8)
    s += p('M-10 -10H1100V120L-10 620Z', INK, op=.55) + p('M-10 1130L1100 640V1400H-10Z', INK, op=.55)
    # la fente
    f = 'M604 640L650 742L596 800L640 892L520 980L566 1070L430 1160L452 1250L330 1400H610L640 1290L588 1240L700 1120L654 1040L772 930L712 860L770 780L716 720L742 640Z'
    s += p(f, INK)
    s += p('M770 780L900 760L960 690L1090 672L964 720L916 792L772 830ZM520 980L400 960L330 1010L170 1000L322 1050L410 1000L540 1030ZM654 1040L790 1090L850 1190L980 1240L828 1220L762 1120L668 1090Z', INK)
    s += tr('M604 640L650 742L596 800L640 892L520 980L566 1070L430 1160L452 1250L330 1400', CREAM, 6)
    # le fer, énorme, coupé par le cadre
    s += g('translate(470 110) rotate(66) scale(2.55)', p('M-30 34L-40 -800L34 -800L38 46Z', OCRE) + p('M8 30L4 -800L34 -800L38 46Z', INK, op=.45)
           + p(LAME, INK) + p('M184 -122Q238 -12 188 109L218 129Q277 -8 214 -149Z', CREAM) + p('M-91 -69L40 -70Q139 -71 184 -122Q200 -90 206 -60Q120 -20 -91 -22Z', 'url(#pt_o)', op=.28))
    return s


def p17():
    """On ne la voit pas : la porte s'ouvre derrière nous et son ombre se découpe sur le mur."""
    mur = 'M356 96L846 34V1400H356Z'
    s = p('M-10 -10H1100V1400H-10Z', OCRE) + g('', L(13, 1), 1)
    s += p('M-10 1058H1100V1400H-10Z', NOIX) + p('M-10 1048H1100V1074H-10Z', INK) + p('M-10 1080H1100V1089H-10Z', SABLE)
    ombre = f'M-10 -10H1100V1400H-10ZM356 96V1052L300 1400H930L846 1052V34Z'
    s += f'<path d="{ombre}" fill="{INK}" fill-rule="evenodd" opacity=".90"/>'
    s += p('M846 34L880 18V1052L972 1400H930L846 1052Z', INK, op=.45) + p('M846 34L880 18V1052H846Z', 'url(#tr_n)')
    # fichu noué, châle, bras replié, jupe
    F = [(562, 322), (596, 262), (656, 246), (712, 276), (738, 340), (752, 400), (790, 470, 1), (742, 470), (752, 482), (776, 506), (800, 560), (812, 664), (786, 752), (800, 860), (828, 1052, 1),
         (566, 1052, 1), (576, 900), (596, 770), (590, 716, 1), (520, 722), (462, 704), (446, 678), (470, 664), (540, 668, 1), (556, 610), (578, 560), (606, 500), (612, 472), (590, 470, 1), (584, 484, 1), (566, 462), (578, 446), (556, 436), (548, 422, 1), (552, 412, 1), (544, 404, 1), (550, 394, 1), (526, 384, 1), (550, 344, 1)]
    s += p(poly(lissage(F)), INK)
    # le panier au bras : anse et osier, rien d'autre
    s += tr('M400 838C398 640 588 640 594 838', INK, 15) + p('M376 830H616L584 968Q496 984 408 968Z', INK) + p('M364 822Q496 806 628 822V846Q496 836 364 846Z', INK)
    s += p('M560 1050H828L894 1400H498Z', INK)
    return s


Q.PLANS = {'02': p2, '09': p9, '11': p11, '12': p12, '16': p16, '17': p17}
if __name__ == '__main__':
    out = Path('out/crime-affiches'); out.mkdir(parents=True, exist_ok=True)
    _defs = Q.riso.defs
    Q.riso.defs = lambda n: _defs(n) + TRAMES
    for n in (sys.argv[1:] or Q.PLANS): Q.rendre(n, out)
