"""Livre 2 · 4 → 5 : le cercueil ne quitte pas l'image. La caméra descend de la vue du ciel jusqu'au sol ; le pays s'aplatit, le ciel et le soleil
arrivent derrière la colline, et le petit cercueil de la route se dresse, haut comme une tour. Lui sort de derrière et s'en va sans regarder.
PYTHONPATH=outils python3 …/lot15.py [instants…]"""
from lot14 import *
import lot14 as L14, lot7 as L7, lot3 as L3
from affiche import _f
OUT = 'out/camus-lot15'
A45, B45 = 9.65, 11.56                                       # le mouvement commence pendant « enterre sa mère », finit sur « voir »
ZF, PF = 6.2, .0105                                          # grossissement final ; perspective finale (au-delà de 1/PF, on est passé sous la caméra)
SOUS = 10.56                                                 # le dernier homme du cortège est passé sous le cadre
POSE = 34                                                     # hauteur d'où l'on voit le petit cercueil


# ------------------------------------------------------------ le cercueil : un seul volume, de la route à la tour
def grand(t):
    """Couché sur la route, puis debout : la même caisse, vue de plus en plus bas."""
    k = rampe(A45, B45, t); r = rampe(A45+.30, B45, t); x, y = route_c(t); fin = (560, 1100-505*.90)
    V = lambda c, o: L7.Vue(mix(90, 16, r), mix(POSE, 3, r), zoom(.145, .90, k), c, o, 90*(1-r))
    v = V((0, 0, 0), (0, 0)); return V(v.monde(0, 505, 160), (mix(x, fin[0], k), mix(y, fin[1], k)))
def roulis(t): return 7*(1-rampe(A45, A45+.8, t))
def boite(t, v):
    x, y = v.o; q = L7.caisse(v); l = 1-rampe(A45, A45+.45, t)
    if l > 0: q = ''.join(tr(f'M{x+d:.1f} {y+8:.1f}V{y+20+35*l:.1f}', INK, 5) for d in (-37, 37))+q
    return g(f'rotate({roulis(t):.2f} {x:.1f} {y:.1f})', q)
def bas(v): return max(v.pt(a, b, c)[1] for a, b in L7.HX for c in (0, EP5))
EP5 = L7.EP


# ------------------------------------------------------------ le pays, en perspective
def loupe(t): return 1+.012*max(0, t-9)                      # le lent grossissement du plan 4
def base(x, y, t): e = loupe(t); return 540+(x-540)*e, 640+(y-640)*e
def pas_c(t):
    """Le chemin parcouru par le cercueil : il ralentit et se pose."""
    a = 10.1; return 42*(t-7.6) if t < a else 42*(a-7.6)+42*.45*(1-(1-_f(a, a+.9, t))**2)
def route_c(t):
    (a, b), (c, d) = L3.sur(L3._LG*.43-pas_c(t)), L3.sur(L3._LG*.43-pas_c(t)-64); return base((a+c)/2, (b+d)/2-102, t)


class Sol:
    """Du dessin vu du ciel (repère du plan 4) à l'écran, autour du pied du cercueil."""
    def __init__(s, t):
        s.t = t; v = grand(t); s.v = v; s.cx, s.cy = route_c(t)[0], route_c(t)[1]+23; s.ox = v.o[0]; s.oy = mix(route_c(t)[1]+23, bas(v), rampe(A45, A45+.8, t))
        s.Z = zoom(1, ZF, rampe(A45, B45, t)); s.P = PF*rampe(A45, A45+1.25, t)**1.5; b = rampe(A45+.70, B45, t); q = 1+1.7*rampe(A45, A45+1.0, t)
        s.Q = zoom(q, max(1e-3, (bas(grand(B45))-1040)*PF/ZF), b); s.hor = s.oy-s.Z*s.Q/s.P if s.P > 1e-6 else -1e6
    def w(s, y): return 1-s.P*(base(0, y, s.t)[1]-s.cy)
    def pt(s, x, y):
        x, y = base(x, y, s.t); w = max(.02, 1-s.P*(y-s.cy)); return s.ox+s.Z*(x-s.cx)/w, s.oy+s.Z*s.Q*(y-s.cy)/w
    def ech(s, y): return loupe(s.t)*s.Z/max(.02, s.w(y))
    def limite(s): return 9e3 if s.P < 1e-6 else 640+(s.cy+.94/s.P-640)/loupe(s.t)
    def forme(s, P, c):
        P = P.intersection(box(-9e3, -9e3, 9e3, s.limite())); d = ''
        for G in getattr(P, 'geoms', [P]):
            if G.is_empty or G.geom_type != 'Polygon': continue
            for a in [G.exterior, *G.interiors]: d += poly([s.pt(*q) for q in a.segmentize(40).coords])
        return f'<path d="{d}" fill="{c}" fill-rule="evenodd"/>' if d else ''


@lru_cache(None)
def pays_formes():
    """Les mêmes formes que L3.pays, en polygones."""
    F = [(Poly_(lissage([(-1200, 120+d), (300, 60+d), (620, 180+d), (2300, 60+d), (2300, 210+d), (700, 270+d), (280, 170+d), (-1200, 260+d)], 8)).buffer(0), c) for c, d in ((JO, 0), ('#ffc94f', 60))]
    F += [(Poly_(lissage(P, 8)).buffer(0), JO) for P in ([(-60, 700), (120, 640), (200, 760), (150, 940), (-60, 1000)], [(1140, 960), (960, 1010), (880, 1160), (980, 1300), (1140, 1330)])]
    w = np.interp(np.linspace(0, 1, len(L3._C)), [0, 1], [26, 92]); a0 = L3._C[0]; d0 = (a0-L3._C[12])/math.dist(a0, L3._C[12]); loin = tuple(a0+3000*np.array([d0[0], d0[1]*.35])); I = list(range(0, len(L3._C)-1, 6))+[len(L3._C)-1]
    F.append((unary_union([L3.os_(tuple(L3._C[a]), w[a]/2, tuple(L3._C[b]), w[b]/2) for a, b in zip(I, I[1:])]+[L3.os_(loin, 13, tuple(a0), 13)]), CR)); r = random.Random(12); T = []
    for i in range(26):
        x, y = r.uniform(20, 1060), r.uniform(120, 1330)
        if np.min(np.hypot(L3._C[:, 0]-x, L3._C[:, 1]-y)) > 90: T.append((i, x, y, .5+y/1500))
    return F, T


def arbres(t, S_, dx=0):
    s = ''; h = rampe(A45+.5, B45, t)
    for i, x, y, k in sorted(pays_formes()[1], key=lambda a: a[2]):
        if S_.w(y) < .06: continue
        X, Y = S_.pt(x, y); e = S_.ech(y); a = k*e; X += dx-70*h
        if not (-300*e < X < 1080+300*e and Y-60*a < 1400): continue
        q = S_.Q; s += p(poly([(X, Y), (X-70*a, Y+34*a*min(1, q)), (X-52*a, Y+44*a*min(1, q)), (X+10*a, Y+9*a*min(1, q))]), JF)+el(X+1.5*S(2*t+i), Y-16*a, 21*a, 25*a, BF)
    return s


def gens(t, S_):
    """Le cortège : chacun continue de marcher, et passe sous la caméra."""
    if t > SOUS: return ''
    q = []; dep = t-7.6
    for i in list(range(9))+[99]:
        u = (L3._LG*.43+i*58 if i < 99 else L3.U0)-42*dep*(1 if i < 99 else .93); x, y = L3.sur(u); x2, _ = L3.sur(u-4); sens = 1 if x2 <= x else -1; h = .075+.052*y/1360
        if S_.w(y) < .03: continue
        X, Y = S_.pt(x, y); h *= S_.ech(y)
        if Y-800*h > 1380 or X+900*h < 0 or X-400*h > 1080: continue
        c = L3.FILE2.corps(t) if i == 99 else L3.FILE.corps(t+.17*i); f = homme(t=t, allure=c, tete=0) if i == 99 else homme(t=t, allure=c, vide=INK)+g('translate(0 -716)', chapeau())
        q.append((y, pose_(X, Y, h, f, homme(t=t, allure=c, vide=INK), -1.3, .55*min(1, S_.Q), JF, sens)))
    return ''.join(a for _, a in sorted(q))


# ------------------------------------------------------------ 5 : il sort de derrière et s'en va, sans regarder
M5 = marche.Marche(15.0, .52, 178, 12)
def lui5(t, v, u):
    X = -425-.30*(M5.bassin(t)-M5.bassin(11.5)); a, b, f = v.ecr((X, 0, -70)); k = .27*f/.9
    a -= 1500*max(0, u-.02)**1.25
    return g(f'translate({a:.1f} {b:.1f}) scale({k:.4f})', ombre(homme(t=t, allure=M5.corps(t), vide=INK), -.6*rampe(11.05, 11.4, t), .42*(1-u)*rampe(11.05, 11.4, t), INK)+homme(t=t, allure=M5.corps(t))) if a > -160 else ''
def ombre5(t, v):
    l = rampe(B45-.75, B45, t); z0 = 60                               # l'ombre part de dessous la caisse
    om = [v.ecr((x, 0, z))[:2] for x, z in ((-200, z0), (200, z0), (mix(200, 520, l), mix(z0, 900, l)), (mix(-200, -60, l), mix(z0, 900, l)))]; return p(poly3_(om), JF, op=1-rampe(12.02, 12.42, t)) if 0 < l and t < 12.42 else ''
poly3_ = L7.poly3
def fond5(t, u): return arbres(B45, Sol(B45), -2700*u) if u < .9 else ''
L7.LUI5, L7.OMBRE5, L7.FOND5 = lui5, ombre5, fond5


def plan45(t):
    S_ = Sol(t); v = S_.v; j = rampe(A45+.55, B45, t); F, _ = pays_formes()
    s = fond(CR)+el(560, S_.hor-520-14*(t-11), 400, 400, JA) if S_.hor > -200 else ''
    s += carre(-60, max(-60, S_.hor), 1300, 3000, teinte(JA, JO, j))+''.join(S_.forme(P, teinte(c, JO, j)) for P, c in F)
    x, y = L3.sur(L3._LG*.13); (a, b), (c, d) = S_.pt(x-34, y-66), S_.pt(x+40, y-40)
    s += carre(a, b, c-a, d-b, INK) if a < 1100 else ''
    return s+arbres(t, S_)+ombre5(t, v)+(lui5(t, v, 0) if t > 10.9 else '')+boite(t, v)+gens(t, S_)


def plan4c(t):
    """Le plan 4, avec déjà le vrai cercueil du plan 5 sur la route."""
    v = L7.Vue(90, POSE, .145/.15, (0, 0, 0), (0, 0), 90); v = L7.Vue(90, POSE, .145/.15, v.monde(0, 505, 160), (0, -107), 90); garde = L3.cercueil; L3.cercueil = lambda: tr('M-250 0V260M250 0V260', INK, 32)+L7.caisse(v)
    try: return L3.plan4(t, True)
    finally: L3.cercueil = garde


def episode(t):
    if 7.58 <= t < A45: return plan4c(t)
    if A45 <= t < B45: return plan45(t)
    return L14.episode(t)
dessin = episode


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, 0, 0, instants=A)
