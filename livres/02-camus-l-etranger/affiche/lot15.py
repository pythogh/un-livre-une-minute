"""Livre 2 · 4, 4 → 5, 14 → 15. 4 → 5 : le cercueil ne quitte pas l'image. La caméra descend de la vue du ciel jusqu'au sol ; le pays s'aplatit, le ciel et le soleil
arrivent derrière la colline, et le petit cercueil de la route se dresse, haut comme une tour. Lui sort de derrière et s'en va sans regarder.
PYTHONPATH=outils python3 …/lot15.py [instants…]"""
from lot14 import *
import lot14 as L14, lot7 as L7, lot3 as L3
from affiche import _f
import os
OUT = 'out/camus-lot15'
A45, B45 = 9.65, 11.56                                       # le mouvement commence pendant « enterre sa mère », finit sur « voir »
ZF, PF = 6.4, .0105                                          # grossissement final ; perspective finale (au-delà de 1/PF, on est passé sous la caméra)
RECUL_, AVANCE = 235, 212                                    # le cortège est plus bas sur la route ; le cercueil quitte les mains et prend de l'avance
TAILLE = .088                                                # deux mètres, à côté d'hommes d'un mètre soixante-quinze
SOUS = 10.62                                                 # le dernier homme du cortège est passé sous le cadre
POSE = 24                                                     # hauteur d'où l'on voit le petit cercueil


# ------------------------------------------------------------ le cercueil : un seul volume, de la route à la tour
HX0_, HI0_, EP0_, EL0_ = L7.HX, L7.HI, L7.EP, L7.EL
def forme5(t):
    """Porté, le cercueil est étroit et bas ; en se dressant il prend sa forme de tour."""
    k = rampe(A45+.30, B45, t); a, b = mix(.72, 1, k), mix(.60, 1, k)
    L7.HX = [(x*a, y) for x, y in HX0_]; L7.HI = [(x*a, y) for x, y in HI0_]; L7.EP, L7.EL = EP0_*b, EL0_*b
def grand(t):
    """Porté à bout de bras, puis debout : la même caisse, vue de plus en plus bas."""
    forme5(t); k = rampe(A45, B45, t); r = rampe(A45+.30, B45, t); x, y = porte_c(t); fin = (560, 1100-505*.90)
    V = lambda c, o: L7.Vue(mix(90, 16, r), mix(POSE, 3, r), zoom(TAILLE, .90, k)*mix(loupe(t), 1, k), c, o, 90*(1-r))
    v = V((0, 0, 0), (0, 0)); return V(v.monde(0, 505, 160), (mix(x, fin[0], k), mix(y, fin[1], k)))
def roulis(t): return 4*(1-rampe(A45, A45+.8, t))
def boite(t, v): forme5(t); return g(f'rotate({roulis(t):.2f} {v.o[0]:.1f} {v.o[1]:.1f})', L7.caisse(v))
def bas(v): return max(v.pt(a, b, c)[1] for a, b in L7.HX for c in (0, L7.EP))


# ------------------------------------------------------------ le pays, en perspective
def loupe(t): return 1+.012*max(0, t-9)                      # le lent grossissement du plan 4
def base(x, y, t): e = loupe(t); return 540+(x-540)*e, 640+(y-640)*e
HAUT_ = 33                                                   # porté par les poignées : les têtes et les jambes se voient en entier
def u_c(t): return L3._LG*.43+RECUL_-96-42*(t-7.6)          # le milieu du cercueil, sur la route
def pied_c(t): return base(*L3.sur(u_c(t)), t)
def porte_c(t): x, y = pied_c(t); return x, y-HAUT_*loupe(t)


class Sol:
    """Du dessin vu du ciel (repère du plan 4) à l'écran, autour du pied du cercueil."""
    def __init__(s, t):
        s.t = t; v = grand(t); s.v = v; q = rampe(A45, A45+.75, t); y = pied_c(t)[1]; s.cx, s.cy = base(*L3.sur(u_c(t)-AVANCE*q), t); s.ox = v.o[0]; s.oy = mix(y, bas(v), rampe(A45, A45+1.1, t))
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
        X, Y = S_.pt(x, y); e = S_.ech(y); a = k*e; X += dx-135*h
        if not (-300*e < X < 1080+300*e and Y-60*a < 1400): continue
        q = S_.Q; s += p(poly([(X, Y), (X-70*a, Y+34*a*min(1, q)), (X-52*a, Y+44*a*min(1, q)), (X+10*a, Y+9*a*min(1, q))]), JF)+el(X+1.5*S(2*t+i), Y-16*a, 21*a, 25*a, BF)
    return s


class Plat:
    """Avant le raccord : le dessin tel quel."""
    Q = 1
    def w(s, y): return 1
    def pt(s, x, y): return x, y
    def ech(s, y): return 1


PORTEURS = [(du, dy) for dy in (-8, 8) for du in (-29, 27)]
def gens(t, S_, cercueil_):
    """Le cortège : chacun continue de marcher, et passe sous la caméra. Quatre hommes portent le cercueil : deux derrière, deux devant, vus en entier."""
    q = []; dep = t-7.6
    def un(u, dy, i, chap, lui=False):
        x, y = L3.sur(u); x2, _ = L3.sur(u-4); sens = 1 if x2 <= x else -1; y += dy; h = .075+.052*y/1360
        if t > SOUS or S_.w(y) < .03: return ''
        X, Y = S_.pt(x, y); h *= S_.ech(y)
        if Y-800*h > 1380 or X+900*h < 0 or X-400*h > 1080: return ''
        c = L3.FILE2.corps(t) if lui else L3.FILE.corps(t+.17*i); f = homme(t=t, allure=c, tete=0) if lui else homme(t=t, allure=c, vide=INK)+(g('translate(0 -716)', chapeau()) if chap else '')
        return pose_(X, Y, h, f, homme(t=t, allure=c, vide=INK), -1.3, .55*min(1, S_.Q), JF, sens)
    for i in range(9): u = L3._LG*.43+RECUL_+i*50-42*dep; q.append((L3.sur(u)[1], un(u, 0, i, True)))
    u = L3._LG*.43+RECUL_+8*50+190-42*dep*.93; q.append((L3.sur(u)[1], un(u, 0, 0, False, True)))
    P = [un(u_c(t)+du, dy, 1.3*j, False) for j, (du, dy) in enumerate(PORTEURS)]
    return ''.join(P[:2])+cercueil_+''.join(P[2:])+''.join(a for _, a in sorted(q))


# ------------------------------------------------------------ 5 : il sort de derrière et s'en va, sans regarder
M5 = marche.Marche(15.0, .52, 178, 12)
def lui5(t, v, u):
    X = -425-.30*(M5.bassin(t)-M5.bassin(11.5)); a, b, f = v.ecr((X, 0, -70)); k = .27*f/.9
    a -= 1500*max(0, u-.02)**1.25
    return g(f'translate({a:.1f} {b:.1f}) scale({k:.4f})', ombre(homme(t=t, allure=M5.corps(t), vide=INK), -.6*rampe(11.05, 11.4, t), .42*(1-u)*rampe(11.05, 11.4, t), INK)+homme(t=t, allure=M5.corps(t))) if a > -160 else ''
def ombre5(t, v):
    forme5(max(t, B45)) if t >= B45 else None; l = rampe(B45-.75, B45, t); z0 = 60                               # l'ombre part de dessous la caisse
    om = [v.ecr((x, 0, z))[:2] for x, z in ((-200, z0), (200, z0), (mix(200, 520, l), mix(z0, 900, l)), (mix(-200, -60, l), mix(z0, 900, l)))]; return p(poly3_(om), JF, op=1-rampe(12.02, 12.42, t)) if 0 < l and t < 12.42 else ''
poly3_ = L7.poly3
def tombe5(S_, dx=0):
    x, y = L3.sur(L3._LG*.13); (a, b), (c, d) = S_.pt(x-34, y-66), S_.pt(x+40, y-40); a, c = a+dx, c+dx; return carre(a, b, c-a, d-b, INK) if -200 < a < 1100 else ''
def fond5(t, u): S_ = Sol(B45); return tombe5(S_, -2700*u)+arbres(B45, S_, -2700*u) if u < .9 else ''
L7.LUI5, L7.OMBRE5, L7.FOND5 = lui5, ombre5, fond5


def plan45(t):
    S_ = Sol(t); v = S_.v; j = rampe(A45+.55, B45, t); F, _ = pays_formes()
    s = fond(CR)+el(560, S_.hor-520-14*(t-11), 400, 400, JA) if S_.hor > -200 else ''
    s += carre(-60, max(-60, S_.hor), 1300, 3000, teinte(JA, JO, j))+''.join(S_.forme(P, teinte(c, JO, j)) for P, c in F)
    s += tombe5(S_)
    return s+arbres(t, S_)+ombre5(t, v)+(lui5(t, v, 0) if t > 10.9 else '')+gens(t, S_, boite(t, v))


def plan4c(t):
    """Le plan 4 : la caméra part du noir de la fosse, au bout de la route."""
    lg = 1+13*(1-douce(7.5, 8.25, t))**2; s = L3.pays(t, lg); x, y = L3.sur(L3._LG*.13); s += carre(x-34, y-66, 74, 26, INK) if lg < 1.6 else ''
    if lg < 5:
        v = grand(min(t, A45)); a, b = L3.sur(u_c(t)); e = loupe(min(t, A45)); c = g(f'translate({a:.2f} {b-HAUT_:.2f}) scale({1/e:.5f}) translate({-v.o[0]:.2f} {-v.o[1]:.2f})', boite(t, v)); s += gens(t, Plat(), c)
    e = loupe(t); return g(f'translate(540 640) scale({e:.5f}) translate(-540 -640)', g(L1.vers(t, 7.54, 9.05, (56, x+3, y-53), (1.0, 540, 640)), s))


# ------------------------------------------------------------ 14 → 15 : la silhouette de Raymond ne bouge pas ; la caméra entre par sa fenêtre
A15, B15 = 31.36, 32.74
def plan1415(t):
    """La fenêtre passe autour de nous ; le rideau jaune s'ouvre sur la pièce et sa lampe ; la silhouette noire devient son ombre au mur. Meursault entre."""
    import lot9 as L9
    k = rampe(A15, B15, t); zl = 1+.03*_f(29.2, 32, t); B = lambda x, y: (540+zl*(x-540), 640+zl*(y-700)); x0, y0, x1, y1 = L1.FE
    Z = zoom(1, 5.2, k); c0 = B((x0+x1)/2, (y0+y1)/2); w = (1-1/Z)/(1-1/5.2); cc = (mix(c0[0], 540, w), mix(c0[1], 700, w)); W = lambda x, y: (cc[0]+Z*(B(x, y)[0]-c0[0]), cc[1]+Z*(B(x, y)[1]-c0[1]))
    (a, b), (c, d) = W(x0, y0), W(x1, y1); mur = f'translate({cc[0]:.2f} {cc[1]:.2f}) scale({Z:.4f}) translate({-c0[0]:.2f} {-c0[1]:.2f})'; dans = f'{mur} translate(540 640) scale({zl:.5f}) translate(-540 -700)'
    # la pièce, à travers la fenêtre
    lx, ly = L3.lampe15(t); f15 = (262+388-(lx-300)*.7+150*1.06, 980); xh = x0+196+12*S(1.6*(t-28.6)); f14 = B(xh, y1+250); e = mix(.80*zl/1.06, 1, k); fx, fy = mix(f14[0], f15[0], k), mix(f14[1], f15[1], k)
    piece = f'translate({fx:.2f} {fy:.2f}) scale({e:.5f}) translate({-f15[0]:.2f} {-f15[1]:.2f})'; R = lambda x, y: (fx+e*(x-f15[0]), fy+e*(y-f15[1]))
    j = rampe(A15, 32.10, t); br = L1.brasleve(t); ar = rampe(32.12, 32.60, t); m = (mix(mix(-70, 60, br), -10, j), mix(mix(-330, -790, br), -340, j)); m = (mix(m[0], -150, ar), mix(m[1], -440, ar))
    pose = dict(mav=m, mar=(mix(6, 16, j), mix(-346, -340, j)), penche=-5*(1-j), tete=2*S(2*t)*j); vr = teinte(INK, BF, rampe(31.70, 32.35, t)); s, _ = L3.plan15(t, vr, pose, False)
    # le rideau s'ouvre vers la gauche, avec ce qui s'y dessinait (l'abat-jour, elle) ; la lampe est derrière
    o = rampe(31.42, 32.08, t); sx = mix(1, .13, o); ch = sum(amorti(t-z, 1, 6, 30) for z in L1.COUPS); hx = x0+84+26*ch; tissu = ''
    if a > -400:
        tissu = L1.rideau(x0, y0, x1, y1, t, teinte(JA, '#ffd15a', max(0, .5*ch)), JO)+tr(f'M{x0+84} {y0}L{hx:.1f} {y0+64}', INK, 7)+p(f'M{hx-34:.1f} {y0+96}L{hx-16:.1f} {y0+62}H{hx+16:.1f}L{hx+34:.1f} {y0+96}Z', INK)
        tissu += g(f'translate({x0+20:.1f} {y1+345+60*o:.1f}) scale(-.72 .72)', femme(t, INK, 0, 12*rampe(30.5, 31.3, t))); tissu = g(dans, g(f'translate({x0} 0) scale({sx:.4f} 1) translate({-x0} 0)', clip(f'M{x0} {y0-9}H{x1}V{y1+9}H{x0}Z', tissu)))
    ray = g(piece, g(f'translate({f15[0]:.1f} 980) scale(1.06)', homme(t=t, vide=vr, **pose))) if o < 1 else ''
    globe = g(piece, tr(f'M300 -900L300 -60L{lx:.1f} {ly-100:.1f}', INK, 8)+el(lx, ly, 104, 104, JA)); fen = f'M{a:.1f} {b:.1f}H{c:.1f}V{d:.1f}H{a:.1f}Z'
    dedans = g(piece, s)+globe+tissu+ray
    return (g(mur, L9.plan1314(t)) if a > -140 or b > -140 or c < 1220 or d < 1500 else '')+clip(fen, dedans)


# ------------------------------------------------------------ 19 → 20 : le reflet du soleil sur la lame grandit jusqu'à remplir l'image ; la balle va le percer
import lot11 as L11
A19, B19, K19 = 43.22, 44.04, 3.4                            # la caméra avance peu : la lame ne devient jamais géante, son reflet la couvre
def plan1920(t):
    k = rampe(A19, B19+.25, t)/rampe(A19, B19+.25, B19); K = zoom(1, K19, k); w = (1-1/K)/(1-1/K19); _, _, V = L11.vue19(t); x, y = V(*L11.sur_lame(t, *L11.REFLET)); X, Y = mix(x, 540, w), mix(y, 640, w)
    s = g(f'translate({X:.2f} {Y:.2f}) scale({K:.4f}) translate({-x:.3f} {-y:.3f})', L11.plan1819(t)); f = _f(43.36, B19, t); fin = 640*(1+.09*_f(43.9, 46.46, t))
    if f > 0:                                                   # l'éclat de l'acier s'ouvre autour du soleil ; le ciel bleu n'arrive qu'à la fin
        r_ = fin*(.30*f+.70*f*f)*f**.35; e = mix(3.4, 1.7, rampe(.30, 1, f))*r_/210; ci = r_*mix(1.10, 1.45, rampe(.62, 1, f)); et = p('M0 -210Q20 -20 150 0Q20 20 0 210Q-20 20 -150 0Q-20 -20 0 -210Z', '#ffffff')
        s += g(f'translate({X:.2f} {Y:.2f}) rotate({14+16*f:.1f}) scale({e:.4f})', et+g('rotate(45) scale(.62)', et))+el(X, Y, ci, ci, BL)+el(X, Y, r_, r_, JA)
    return s


# ------------------------------------------------------------ PROPOSITION (pas en ligne) : le plan 4 sans caméra qui recule. VARIANTE4=1 pour la voir
VARIANTE4 = bool(os.environ.get('VARIANTE4'))
def plan4v(t):
    """Le pays est déjà là, immobile. Le dernier domino, dont on ne voyait que le noir, finit de tomber : il s'éloigne et se pose, à plat ; c'est la fosse."""
    f = _f(7.54, 8.80, t); F = zoom(58, 1, f*f*(3-2*f)); m = math.log(F)/math.log(58); s = L3.pays(t, 1); x, y = L3.sur(L3._LG*.13); gx, gy = x+3, y-53
    e = loupe(min(t, A45)); a, b = L3.sur(u_c(t)); v = grand(min(t, A45)); c = g(f'translate({a:.2f} {b-HAUT_:.2f}) scale({1/e:.5f}) translate({-v.o[0]:.2f} {-v.o[1]:.2f})', boite(t, v)); s += gens(t, Plat(), c)
    o = S(math.pi*m)**.8 if 0 < m < 1 else 0; hy = 13*(1+1.1*o); q = 5*o; T = [(-37, -hy), (37, -hy), (37, hy), (-37, hy)]      # il bascule : plus haut quand il est de face, une tranche visible
    bloc_ = (p(poly([T[0], T[1], (37+q, -hy-q), (-37+q, -hy-q)]), '#6b6268')+p(poly([T[1], T[2], (37+q, hy-q), (37+q, -hy-q)]), '#4a4448') if o > .02 else '')+p(poly(T), INK)
    s += g(f'translate({mix(gx, 540, m):.2f} {mix(gy, 640, m):.2f}) rotate({-16*o:.2f}) scale({F:.4f})', bloc_)
    q = loupe(t); return g(f'translate(540 640) scale({q:.5f}) translate(-540 -640)', s)


def episode(t):
    if VARIANTE4 and 7.58 <= t < A45: return plan4v(t)
    if A19 <= t < B19: return plan1920(t)
    if 7.58 <= t < A45: return plan4c(t)
    if A45 <= t < B45: return plan45(t)
    if A15 <= t < B15: return plan1415(t)
    return L14.episode(t)
dessin = episode


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, 0, 0, instants=A)
