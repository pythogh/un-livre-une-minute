"""Livre 2 · 25 → 26 : la robe du procureur est de l'encre, elle dégouline ; les coulures sont les barreaux.
Un seul recul de caméra : ce qu'on voyait derrière les coulures est la lucarne de la cellule. PYTHONPATH=outils python3 …/lot13.py [instants…]"""
from lot12 import *
import lot12 as L12
from affiche import _f
from shapely.geometry import Polygon as Poly_
from shapely.ops import unary_union
from shapely.affinity import scale
OUT = 'out/camus-lot13'
Z = 7.3; WX, WY = 686, 700                                    # la lucarne (160 × 180 en 770, 240) vue de tout près : barreaux de 95, tous les 292
COULE = [(394, 58.70, 59.34, 640), (978, 58.82, 59.52, 500), (686, 58.94, 59.58, 640), (41, 58.80, 59.60, 500)]      # x, départ, arrivée, bord de la robe
VIDE = (59.02, 59.66); RECUL = (59.74, 60.48)


def coulure(x, a, b, y0, t, vide):
    """Un filet qui naît sous la robe, sa goutte ronde au bout, puis qui s'élargit."""
    f = _f(a, b, t)
    if f <= 0: return None
    L = 122 if x < 100 else 95; gr = rampe(a+.14, b+.08, t); w = L/2*mix(.32, 1, gr); ye = mix(y0-50, 1540, f**1.8); hau = min(mix(y0-190, -60, vide), ye-60); r = mix(w*1.55, w, gr)
    P = [(w, hau)]
    for y in np.linspace(max(hau, ye-6*r), ye-r, 30): P.append((w+(r-w)*rampe(ye-5*r, ye-1.2*r, y), y))
    P += [(r*C(q), ye-r+r*S(q)) for q in np.linspace(0, math.pi/2, 16)]
    return Poly_([(x+h, y) for h, y in P]+[(x-h, y) for h, y in P[::-1]]).buffer(0)


CIEL_ = Poly_([(-300, -900), (1400, -900), (1400, 702)]+[(x, 704-80*(x+20)/1120*(1-(x+20)/1120)) for x in np.linspace(1100, -20, 40)]+[(-300, 702)])
def encre(t):
    """La robe et ses coulures ne font qu'une seule tache ; elle se vide dans les barreaux. Renvoie la tache, puis la tête et le rabat."""
    v = douce(*VIDE, t); z = 1+.006*(min(t, 59.56)-54.6); b = 7*S(2.6*t)*(1-v); bg, bd, inc = L3.plaide(t); inc *= 1-v; w = lambda x: max(0, min(1, (abs(x-540)-90)/420))**1.25; an = math.radians(inc); G = []
    if v < 1:
        P = []
        for x, y in lissage(L3.ROBE, 8):
            y = mix(y+66-(bg if x < 540 else bd)*w(x), -480+(y+66)*.62, v)+b; dx, dy = x-540, y-900; P.append((560+(540+dx*C(an)-dy*S(an)-560)*z, 1150+(900+dx*S(an)+dy*C(an)-1150)*z))
        B = Poly_(P).buffer(0).intersection(scale(CIEL_, z, z, origin=(560, 1150))); q = 70*rampe(0, .25, v); G.append(B.buffer(-q).buffer(q) if q > 1 else B)
    co = [c for c in (coulure(*q, t, v) for q in COULE) if c is not None]
    if co: q = 46*(1-rampe(59.40, 59.70, t))*rampe(58.80, 59.05, t); U = unary_union(G+co); G = [U.buffer(q).buffer(-q) if q > 1 else U]
    U = unary_union(G); s = ''.join(p(poly(list(o.exterior.coords)), INK) if not o.interiors else f'<path d="{"".join(poly(list(r_.coords)) for r_ in [o.exterior, *o.interiors])}" fill="{INK}" fill-rule="evenodd"/>' for o in (U.geoms if hasattr(U, 'geoms') else [U]) if o.area > 1)
    if v < 1:
        H_ = L3.mue(1, L3.angle(54.6))[1]; h = -420*v
        s += g(f'translate(560 1150) scale({z:.4f}) translate(-560 -1150)', g(f'rotate({inc:.2f} 540 900) translate(0 {b:.1f})', g(f'translate(0 {h:.1f}) rotate({-1.5*inc+2*S(1.9*t)*(1-v):.2f} 540 200)', p(poly(H_), INK)+carre(494, 77, 92, 15, JA))+g(f'translate(0 {66+h:.1f})', p('M518 146H562L590 330H490Z', CR)+tr('M510 210H568M502 262H576', SAB, 6))))
    return s


def scene(t):
    z = 1+.006*(min(t, 59.56)-54.6); T_ = lambda q: g(f'translate(560 1150) scale({z:.4f}) translate(-560 -1150)', q)
    sol = p('M-20 700Q540 660 1100 700V1500H-20Z', JA)+p('M-20 700Q540 660 1100 700V712Q540 672 -20 712Z', JO)+grains(-40, 1120, 800, 1390, 36, 4, JO)
    return T_(carre(-200, -400, 1800, 1300, PAP)+carre(1090, 698, 400, 1100, JA)+carre(1090, 698, 400, 13, JO)+el(540, 350, 330, 330, JA)+sol+ombre25(t)+g('translate(540 880) scale(.25)', homme(t=t, tete=4+3*S(1.4*t))))


def plan2526(t):
    if t < RECUL[0]:
        c = teinte(INK, BN, rampe(59.45, 59.74, t)); d = rampe(59.20, 59.68, t)
        return scene(t)+encre(t).replace(INK, c)+(p(f'M-20 -20H1100V{mix(-20, WY-90*Z, d):.1f}H-20Z', c) if d > 0 else '')+(carre(-20, -20, WX-80*Z+20, 1540, c) if t >= 59.66 else '')
    k = douce(*RECUL, t); z = zoom(Z, 1, k); u = (z-1)/(Z-1); X, Y = mix(770, WX, u), mix(240, WY, u); j = rampe(59.96, 60.32, t)
    s = L2.cellule(t)+clip(poly(L2.LUC), g(f'translate(770 240) scale({1/Z:.6f}) translate({-WX} {-WY})', scene(t))+(fond(JA, j) if j > 0 else ''))+''.join(tr(f'M{x} 150V330', BN, 13) for x in (730, 770, 810))
    return g(f'translate({X:.2f} {Y:.2f}) scale({z:.4f}) translate(-770 -240)', s)


def episode(t): return plan2526(t) if TRAIT-.8 <= t < 60.6 else L12.episode(t)
dessin = episode


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, 0, 0, instants=A)
