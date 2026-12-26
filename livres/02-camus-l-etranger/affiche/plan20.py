"""Livre 2 · plans 19 à 21, deux idées pour ne plus montrer le geste de tirer (images fixes, à choisir).
A : on reste sur le couteau ; la main s'ouvre, il tombe. B : la lumière du couteau avale Meursault. PYTHONPATH=outils python3 …/plan20.py"""
from lot24 import *
import lot16 as L16, large as G_, lot11 as L11
from shapely.geometry import LineString, Polygon as Pg
from shapely.ops import unary_union
OUT = 'out/camus-plan20'
CR2, OM2 = '#e6d8b6', '#d9c79c'


def chair(caps, r=9):
    """Une main en papier découpé : des boudins réunis, les creux adoucis."""
    G = unary_union([LineString(P).buffer(w) if len(P) > 1 else Pg() for P, w in caps]).buffer(r).buffer(-r); return plat(G)
def rocher_a(): return p(poly(lissage([(960, -60, 1), (905, 120), (868, 330), (800, 560), (742, 800, 1), (1200, 836, 1), (1200, -60, 1)], 8)), INK)+p('M905 120L868 330L824 500L900 420L950 160L990 -20H950Z', '#14294b')+tr('M1010 60L985 260L1024 420L990 560M900 520L872 700L890 780M1050 520L1034 700', '#3a3438', 8)
def sol_a(): return p('M742 798L1200 834V1500H960C840 1330 700 1050 742 798Z', JF)
def lame(refl=False):
    """Le couteau, pointe en haut ; (0, 0) : la garde. """
    L = 'M-34 0L-34 -330Q-30 -410 24 -470Q36 -400 36 0Z'; s = p(L, '#ffffff')+p('M2 0V-440L24 -470Q36 -400 36 0Z', '#8fb8ea')
    if refl: s += clip(L, g('translate(-14 -44) scale(.085 .33)', homme(t=0, mav=(-62, -668), mar=(10, -340))))
    return s+p('M-60 -4H62V22H-60Z', INK)+p('M-26 22H28L34 190Q2 206 -32 190Z', '#a86a00')+tr('M-20 70H26M-22 112H28M-24 154H30', '#7d4a12', 6)
def poing(x, y, a):
    """La main fermée sur le manche."""
    doigts = ''.join(p(chair([([(-62, 52+38*i), (30, 46+38*i)], 21)]), CR)+tr(f'M-66 {71+38*i}H34', OM2, 4) for i in range(4))
    return g(f'translate({x} {y}) rotate({a})', p(chair([([(20, 60), (62, 150)], 62), ([(60, 150), (420, 330)], 66)]), CR)+lame()+doigts+p(chair([([(64, 60), (10, 34), (-34, 40)], 20)]), CR)+tr('M66 82L14 56L-30 62', OM2, 4))
def ouverte_(x, y, a, sx=1):
    """La main qui lâche : la paume, les doigts écartés."""
    return g(f'translate({x} {y}) rotate({a}) scale({sx} 1)', p(chair([([(0, 0), (64, 40)], 64), ([(60, 30), (430, 190)], 62), ([(-20, -36), (-104, -116), (-120, -170)], 20), ([(-40, -14), (-160, -58), (-206, -84)], 20), ([(-44, 14), (-176, 8), (-226, 6)], 20), ([(-34, 40), (-140, 64), (-184, 78)], 18), ([(24, -40), (22, -120), (-6, -164)], 22)], 12), CR)+tr('M-20 -40Q30 -20 34 44M-36 8Q0 6 20 40', OM2, 5))
def inerte():
    """La main posée sur le sable, paume au ciel, les doigts à demi ouverts ; elle ne bouge plus."""
    om = p('M1200 896L1200 948L720 934L560 912L600 880Z', '#8a5600'); s = p(chair([([(770, 850), (830, 852)], 50), ([(820, 850), (1240, 872)], 58), ([(742, 822), (664, 806), (612, 776)], 18), ([(734, 842), (640, 840), (580, 814)], 18), ([(736, 864), (644, 874), (590, 856)], 18), ([(752, 884), (676, 898), (634, 888)], 16), ([(800, 812), (770, 760), (734, 734)], 20)], 7), CR)
    return om+s+tr('M772 822Q806 842 800 888M742 850Q780 846 792 872', OM2, 5)
def etoile(x, y, k): return g(f'translate({x} {y}) scale({k})', p('M0 -210Q12 -12 150 0Q12 12 0 210Q-12 12 -150 0Q-12 -12 0 -210Z', '#ffffff'))
def trous(n, X=400, Y=366, z=560): return g(f'translate({X} {Y}) scale({z/1000})', ''.join(trou(i, G_.TIRS[i]+(.12 if i == n-1 else .7)) for i in range(n)))


def A1():
    a = math.radians(-24); x, y = 760, 600; ex, ey = x+400*S(a)-10, y-400*C(a)+20
    return fond(JA)+p(f'M{ex:.0f} {ey:.0f}L-60 {ey-250:.0f}V{ey+190:.0f}Z', '#ffffff')+rocher_a()+sol_a()+poing(x, y, -24)+etoile(ex, ey, .8)
def A2(): return fond(JA)+trous(1)+rocher_a()+sol_a()+ouverte_(846, 620, 6)+g('translate(560 800) rotate(-74)', lame(False))
def A3(): return fond(JA)+trous(5)+rocher_a()+sol_a()+inerte()+p('M70 926H560L520 944H40Z', JF)+g('translate(452 906) rotate(-93) scale(.80)', lame(False))
def calme(f):
    """Au recul : il est debout, les bras le long du corps. Ni bras tendu, ni fumée."""
    a, b = L16.moi20, L16.TIRS_
    def moi(t): c = L11.AV.corps(t); al = (c[0], c[1], c[2], (-22, -346), 2, 10); return (lambda v=None: homme(t=t, allure=al, vide=v)), '', (0, 0)
    L16.moi20, L16.TIRS_ = moi, [b[0], 1e9]
    try: return f()
    finally: L16.moi20, L16.TIRS_ = a, b
def fin(): return calme(lambda: episode(47.40))
def B(t, n):
    """Même cadre qu'aujourd'hui : l'éclat s'ouvre jusqu'à remplir toute la gauche ; Meursault est dedans, on ne le voit plus."""
    px, py = L11.sur_lame(43.9, *L11.REFLET); _, Z, V = L11.vue19(t); X, Y = V(px, py); u = L16.tombe(t); hx, hy = V(L16.XA_, L16.YA_); hk = .30*Z*G_.z17(t)
    s = calme(lambda: L16.scene(t, 0)); L = p(f'M{X:.0f} {Y:.0f}L640 -60H-60V1420H560Z', '#ffffff')
    return fond(JA)+s+L+trous(n, 300, 366, 560)+g(f'translate({hx:.1f} {hy:.1f}) scale({hk:.4f})', L11.assis17(t) if u <= 0 else L16.homme20(t, u, )+L16.couteau20(t, u))+(etoile(X, Y, .5) if u <= 0 else '')


VUES = [A1, A2, A3, fin, lambda: B(43.95, 0), lambda: B(44.12, 1), lambda: B(46.2, 5), fin]
if __name__ == '__main__': rendre(lambda t: VUES[round(t*15)](), OUT, 0, 0, instants=[i/15 for i in range(len(VUES))])
