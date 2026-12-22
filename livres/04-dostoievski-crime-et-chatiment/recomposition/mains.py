"""Les deux mains qui se livrent (03) : poignets joints, manches noires, poignets de chemise clairs."""
import math
from shapely.geometry import Point, LineString, Polygon
from shapely.ops import unary_union
from planches import p, tr, g, poly
from affiches import lissage, INK, OCRE, CREAM


def doigt(pts, r0, r1):
    """Suite de phalanges de plus en plus fines."""
    n = len(pts)-1; r = [r0+(r1-r0)*i/n for i in range(n+1)]
    return unary_union([unary_union([Point(a).buffer(ra), Point(b).buffer(rb)]).convex_hull for a, b, ra, rb in zip(pts, pts[1:], r, r[1:])])


def d(P): return ''.join('M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in q.exterior.coords)+'Z' for q in (P.geoms if hasattr(P, 'geoms') else [P]))


def poing():
    """Main droite vue de dos, à demi fermée, le pouce contre l'autre main. Poignet en (0, 0), la main monte."""
    paume = Polygon(lissage([(-62, 30), (-70, -40), (-92, -120), (-88, -196), (-40, -232), (30, -236), (92, -214), (108, -150), (92, -70), (66, 30)], 8))
    ph = [doigt([(-62, -214), (-70, -268)], 32, 29), doigt([(-8, -230), (-12, -290)], 33, 30), doigt([(46, -224), (48, -278)], 31, 28), doigt([(92, -198), (100, -240)], 27, 23)]
    pouce = doigt([(-44, -40), (-62, -120), (-46, -186)], 29, 23)
    s = p(d(unary_union([paume, pouce]+ph).buffer(4).buffer(-4)), INK)
    s += tr('M-37 -302L-34 -226M19 -306L20 -228M73 -286L70 -218', OCRE, 5) + tr('M-68 -196Q-46 -226 -22 -196Q-14 -160 -34 -96', OCRE, 5)
    return s


def bras(main):
    """Bras droit entier : main, poignet de chemise, manche qui sort du cadre."""
    s = p('M-86 78L74 66L330 760H20Z', INK) + main + p('M-78 22L70 14L82 74L-88 86Z', CREAM) + p('M-88 86L82 74', 'none', INK, 5) + p('M44 40a7 7 0 1 0 .1 0Z', OCRE)
    return s


def mains(main, ecart=0.):
    """Les deux bras, symétriques autour de x = 0 ; ecart : distance entre les poignets."""
    un = g(f'translate({100+ecart:.1f} 0) rotate(-3)', bras(main)); return g('scale(-1 1)', un) + un
