"""Plans 1 à 6 : une caméra qui ne s'arrête jamais, et des choses qui se transforment.
   1 on marche avec Étienne ; 1 → 2 son ombre s'ouvre : c'est l'ombre d'une foule ; 2 → 3 quatorze de ces ombres rentrent en terre et deviennent quatorze pioches, qu'il laisse derrière lui ;
   4 on s'approche de lui en marchant ; 4 → 5 la fosse se lève derrière la crête et sa roue vient se placer dans le soleil ; 5 → 6 on entre dans la cage (une poutre, une lampe) et on descend : la neige, la terre, le charbon, et au fond, Catherine.
   La poutre et la lampe de la cage sont celles de la galerie : elles ne bougent pas, c'est le monde qui monte.
   python3 livres/12-zola-germinal/affiche/voyage.py out/germinal-voyage [début fin]"""
import anim6 as A6
from anim6 import _g6
from anim6 import *
H0, KZ = 236, .062                                                             # sa taille au départ ; la caméra s'approche toujours à la même vitesse
V = 1.85*W_.PAS*H0/138                                                         # son pas, en pixels par seconde, à la taille du départ
XE = 505
_t = np.linspace(0, 12, 2401); _r = np.array([1-doux3(5.3, 7.5, x) for x in _t]); _c = np.concatenate([[0], np.cumsum(V*_r[:-1]*np.diff(_t))])
def cam(t): return float(np.interp(t, _t, _c))                                 # le chemin de la caméra
def marche_(t): return V*t                                                     # le sien
def ou(t): return XE+(marche_(t)-cam(t))                                       # quand elle ralentit devant la fosse, lui continue
def zz(t): return math.exp(KZ*min(t, 8.4))
def cr(x, t): return crete_(x+cam(t))
# ------------------------------------------------------------ la neige, qui défile sous lui
@functools.lru_cache(None)
def _brosse():
    r = random.Random(6); return [(r.uniform(-700, 2300), r.random()**1.2, r.uniform(24, 130), r.uniform(1.4, 4.6), r.randrange(3)) for _ in range(3400)]
@functools.lru_cache(None)
def _congeres(): r = random.Random(9); return [(r.uniform(-300, 2600), r.uniform(.12, .85), r.uniform(170, 300), r.uniform(20, 40)) for _ in range(20)]
def sol_(t):
    d = cam(t); X = list(range(-160, 1250, 14)); C = [(x, cr(x, t)) for x in X]; fo = poly(C+[(1250, 1500), (-160, 1500)]); s = p(fo, '#4a3810')
    for k, c in ((1.5, '#6d5314'), (1.0, '#a87f1c'), (.58, '#e3b32b'), (.26, '#f8e08a')): s += p(poly(lissage([(LX-190*k, 880, 1), (LX+190*k, 880, 1), (LX+260*k, 1080), (LX+470*k, 1420, 1), (LX-470*k, 1420, 1), (LX-260*k, 1080)], 6)), c)
    for X0, u, l, h in _congeres():
        f = 1+1.5*u; x = X0-d*f; y = 915+u*430
        if -l-160 < x < 1250+l: s += S([(x-l, y+h*.5, 1), (x-l*.4, y-h*.4), (x+l*.15, y-h*.7), (x+l*.6, y-h*.1), (x+l, y+h*.5, 1), (x+l*.2, y+h*.25), (x-l*.4, y+h*.35)], '#8a6817' if u < .4 else '#6d5314', op=.8)
    L = []
    for X0, u, l, e, j in _brosse():
        x = X0-d*(1+1.5*u)
        if not -160 < x < 1250: continue
        q = abs(x-LX)/(190+u*280); T = ('#fbeec2', '#e3b32b', '#c4951f') if q < .5 else ('#e3b32b', '#8a6817', '#a87f1c') if q < 1 else ('#8a6817', '#5e4712', '#35280d') if q < 1.6 else ('#5e4712', '#35280d', '#2a1f0b'); L.append((x, cr(x, t)*(1-u)+905*u+6+u*480, l*(.5+u), e*(.6+u), .07*math.sin(X0/140+u*3), T[j]))
    return clip(fo, s+MT.coups(L))+tr('M'+'L'.join(f'{x} {y:.1f}' for x, y in C), '#f8e08a', 3)
def loin_(t):
    """Le pays, derrière : il défile quatre fois moins vite."""
    d = cam(t)*.30; s = ''
    for x, h, w, c in ((140, 194, 260, '#35280d'), (1005, 170, 250, '#35280d'), (1500, 210, 280, '#35280d'), (620, 60, 330, '#2f230c')):
        x -= d; b = 945; s += S([(x-w*.8, b, 1), (x-w*.4, b-h*.55), (x-12, b-h*.98), (x+14, b-h), (x+w*.35, b-h*.5), (x+w*.8, b, 1)], c)
        if h > 100: s += S([(x-12, b-h*.98), (x+14, b-h), (x+50, b-h*.76), (x+20, b-h*.82), (x, b-h*.70), (x-36, b-h*.80)], '#c4951f', n=4)
    return s+''.join(FO.chem_(x-d, 945, h, 9, '#2a1f0b') for x, h in ((268, 190), (306, 140), (846, 150), (880, 112), (1290, 180), (1330, 130)))
# ------------------------------------------------------------ les ombres : lui, puis tous les autres, puis quatorze pioches
@functools.lru_cache(None)
def _ombres():
    """(écart avec lui, rang, taille, phase, coiffe, numéro de la pioche ou None, départ)."""
    r = random.Random(23); o = []; G_L = ['casquette', 'fichu', 'cuir', 'casquette', 'nu', 'long', 'casquette', 'cuir']
    P_ = [(-474, 0), (-352, 0), (-226, 0), (-104, 0), (92, 0), (206, 0), (322, 0), (-414, 1), (-288, 1), (-164, 1), (-538, 1), (150, 1), (266, 1), (392, 1)]        # il les laisse derrière lui
    for i, (x, g_) in enumerate(P_): o.append((x, g_, r.uniform(.94, 1.10), r.random(), r.choice(G_L), i))
    for x in (-480, -300, -205, -118, -40, 130, 240, 300, 356, 410, 462, 520): o.append((x+r.uniform(-9, 9), 0, r.uniform(.94, 1.10), r.random(), r.choice(G_L), None))
    return [(*q, 1.42+abs(q[0])/470*.95+r.uniform(-.06, .06)) for q in o]
@functools.lru_cache(None)
def _rang():
    """L'ordre où ils tombent : au hasard, un par un."""
    L = list(range(14)); random.Random(4).shuffle(L); return {i: 3.32+.118*n for n, i in enumerate(L)}
@functools.lru_cache(None)
def _pi(i):
    r = random.Random(60+i); e = r.uniform(1.10, 1.22)*(1.18 if i >= 7 else 1); pioche(r); a = r.uniform(-8, 8); return [rotate(scale(q, e, e, origin=(0, 0)), a, origin=(0, 0)) for q in pioche.formes]
OMB = '#1a1408'
def ombre_homme(x, y, h, cyc, g_, L): e = h/138; dx = (x-LX)*.62; return g(f'matrix({e:.4f} 0 {-dx/138*min(1, L/1.6):.4f} {-e*L:.4f} {x:.1f} {y:.1f})', W_.figure(cyc, habit(g_, OMB), OMB))
def gens(t):
    O, Q = [], []; cyc = marche_(t)/P2(H0); xe = ou(t); ye = cr(xe, t)+4
    for x, g_, k, a, c, i, t0 in _ombres():
        y_ = lambda X: cr(X, t)+4+(66 if g_ else 0); tm = _rang()[i] if i is not None else 3.45+.8*(1-abs(x)/540); u = pose(t0, t0+.62, t)
        w = 1-pose(tm-.16, tm+.16, t)                                          # l'ombre rentre dans la terre…
        if u > 0 and w > 0: X = xe+x*u; O.append(ombre_homme(X, mix(ye, y_(X), u), H0*k, cyc+a*u, c, 1.42*w*(.25+.75*u)))
        if i is not None and t > tm+.02:                                       # … et une pioche en sort
            v = pose(tm+.02, tm+.50, t); X = xe_(tm)+x-(cam(t)-cam(tm))*(1.18 if g_ else 1.); y = y_(X)
            if not -170 < X < 1260: continue
            M_, F = _pi(i); T = unary_union([M_, F]); O.append(G_(translate(affine_transform(T, [1, -(X-LX)/150*.8*v, 0, -1.45*max(.02, v), 0, 0]), X, y), OMB))
            q = [translate(A_, X, y+168*(1-v)*(1.2 if g_ else 1)) for A_ in (M_, F)]; k_ = .60 if g_ else .50; lx = X+(22 if i % 2 else -22); ly = y-70*k_+8
            s = clip(f'M{X-150:.0f} {y-400:.0f}H{X+150:.0f}V{y+3:.0f}H{X-150:.0f}Z', G_(q[0], NO if g_ else '#1c150a')+G_(q[1], NO if g_ else '#1c150a')+lisere(q[1], (LX-X)/220, -2.8, CR))
            l = pose(tm+.40, tm+.75, t); s += S([(X-26*v, y+8, 1), (X-9*v, y-7*v), (X+8*v, y-6*v), (X+28*v, y+8, 1), (X, y+12)], '#c4951f', n=4)
            if l > 0: s += (lueur_(lx, ly+34*k_, 60*l, '#f8e08a', .7) if l > .05 else '')+g(f'translate({lx:.1f} {ly+70*k_:.1f}) scale({l:.3f})', chaud(lanterne(0, -70*k_, k_, t, i*1.7)))
            Q.append((g_, s))
    O.append(ombre_homme(xe, ye, H0, cyc, 'casquette', 1.62)); moi = marcheur(xe, ye, H0, cyc, 'casquette', NO, CR)
    return ''.join(O)+''.join(s for g_, s in Q if not g_)+moi+''.join(s for g_, s in Q if g_)
def xe_(t): return ou(t)
# ------------------------------------------------------------ 5 : la fosse se lève derrière la crête
def fosse_leve(t):
    v = 1-pose(5.25, 7.05, t)
    if v >= 1: return ''
    k = 1+.018*(t-5.2); return g(f'translate(0 {470*v:.1f}) translate({LX} {LY}) scale({k:.4f}) translate({-LX} {-LY})', fosse_t(t)[0])
# ------------------------------------------------------------ 5 → 6 : la cage, puis la descente
DY = LY-FY-20
@functools.lru_cache(None)
def _cage():
    """La poutre et les deux montants du premier cadre de la galerie, à leur place exacte ; tout autour, le noir."""
    jaune(); s_ = .92; x0, x1, y0 = FX-.93*s_*520, FX+.93*s_*520, FY-s_*500+DY
    return p(f'M{x0-120:.0f} -20H2700V1500H{x1:.0f}V{y0:.0f}H{x0:.0f}V1500H{x0-120:.0f}Z', '#0b0906')+g(f'translate(0 {DY})', chaud(cadre(s_, 32)))
def cage(t):
    q = 1-pose(6.75, 7.95, t); x = 1330*q
    return g(f'translate({x:.1f} 0)', _cage()+g(f'translate(0 {DY})', lampe_(FX+6, round(FY-.92*430), 1.2, t, .4, FY-.92*500))) if x < 1300 else ''
HT, S_FIN = 640, 1360+640
def desc(t): u = max(0., min(1., (t-7.75)/2.0)); return S_FIN*u**3*(u*(6*u-15)+10)
@functools.lru_cache(None)
def _terre_():
    """Ce qu'on traverse : la neige tassée, la terre, la roche, une veine de charbon qui brille."""
    r = random.Random(9); s = fond('#1a1309'); y = 0; o = p(f'M-20 1340H1100V{1370+HT}H-20Z', '#1a1309')
    for i, (h, c) in enumerate(((46, '#c4951f'), (60, '#5e4712'), (110, '#3a2b0e'), (120, '#2a1f0b'), (150, '#0b0906'), (170, '#221908'))):
        o += p(poly(lissage([(x, 1362+y+r.uniform(-9, 9)) for x in range(-60, 1180, 80)], 5)[:-6]+[(1140, 1380+HT), (-60, 1380+HT)]), c); y += h
    for _ in range(170):
        yy = r.uniform(1470, 1350+HT); x = r.uniform(-20, 1100); a = r.uniform(18, 60); v = 1698 < yy < 1848; q = galet(x, yy, a, a*r.uniform(.35, .6), r, .24, 7); o += p(poly(q), '#15100a' if v else r.choice(('#30240c', '#241b0a', '#3f2f0f')))+trait([q[4], q[5], q[6]], 3.4 if v else 2.4, 1, r.choice(('#f2c933', '#8a6817')) if v else '#5e4712')
    return o
def dehors_(t):
    z = zz(t); s = ciel_(t)+loin_(t)+fosse_leve(t); return s+g(f'translate(540 905) scale({z:.4f}) translate(-540 -905)', sol_(t)+gens(t))+neige_(t)
def galerie_(t):
    """La galerie de Catherine. Le chariot vient vers nous, d'un vrai pas, et la caméra glisse encore un peu vers lui."""
    a0, a1, b0, w, c0, c1 = _g6(); a0 = a0[:a0.rindex('<g transform=""')]; k = .74*math.exp(.235*max(0, t-8.7)); z = 1+.012*max(0, t-9.3); r = 1+.006*math.sin(t*1.7)
    lum = ''.join(el(FX, FY+20, round(q*r, 1), round(q*1.05*r, 1), c, op=o) for q, c, o in ((262, '#f2c933', .22), (202, '#f2c933', .42)))+el(FX, FY+20, 118, 124, BLANC)+el(FX, FY+20, 118, 124, 'none', '#f8e08a', 10, .6)
    W = g(f'translate({FX*(1-k):.2f} {FY*(1-k)+.9*math.sin(t*9):.2f}) scale({k:.4f})', w); L0 = lampe_(552, 176, 1.35, t, 2.3, 58)
    ordre = (W+c0+L0+c1) if k < 1.45 else (c0+L0+W+c1); s = a0+a1+lum+b0+ordre
    return fond('#0b0906')+g(f'translate(540 {LY}) scale({z:.4f}) translate(-540 {-LY})', g(f'translate(0 {DY})', s)), z
def dessin(t):
    jaune(); d = desc(t); s = ''
    if d < 1360: s += g(f'translate(0 {-d:.1f})', dehors_(t)) if d else dehors_(t)
    if 0 < d < S_FIN: s += g(f'translate(0 {-d:.1f})', _terre_())
    z = 1
    if d > HT: G__, z = galerie_(t); s += g(f'translate(0 {S_FIN-d:.1f})', clip('M-20 0H1100V1400H-20Z', G__)) if d < S_FIN else G__
    c = cage(t); s += g(f'translate(540 {LY}) scale({z:.4f}) translate(-540 {-LY})', c) if z > 1 else c
    return s+bords()
if __name__ == '__main__':
    a = sys.argv[1:]
    if a[1:2] == ['vues']: rendre(dessin, a[0], 0, 12, instants=[float(x) for x in a[2:]])
    else: rendre(dessin, a[0], *(map(float, a[1:3]) if len(a) > 2 else (0, 11.6)))
