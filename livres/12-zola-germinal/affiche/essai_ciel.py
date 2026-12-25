"""ESSAI des plans 1 à 4, vus du ciel. La caméra est au-dessus d'Étienne, seul ; elle monte : la foule était là, derrière lui, hors du cadre. Quatorze lanternes s'allument près de lui.
   Puis elle redescend dans son dos : la foule sort du cadre, il reste les quatorze pioches, et la mine se lève à l'horizon. Rien n'apparaît, rien ne disparaît : seule la caméra bouge.
   Une vraie caméra (hauteur H, inclinaison A, place Z) ; à 6 s elle rejoint exactement celle de anim.py.
   python3 livres/12-zola-germinal/affiche/essai_ciel.py <dossier> [début fin]"""
import anim as A
from anim import *
from anim import _nuit, _ciel, _pays
FOC, EYE, TF = FO.KX, FO.KY/FO.KX, 6.0
VIT = W_.CADENCE*W_.PAS/W_.HAUT
zl = lambda t: 8.5+t*VIT                                                      # où est Étienne

class Cam:
    def __init__(s, t):
        m = r_(t, 1.30, 3.05); w = r_(t, 3.95, TF); hz = math.exp(mix(math.log(5.6+.25*t), math.log(21.5), m))
        s.H = math.exp(mix(math.log(hz), math.log(EYE), w)); s.a = math.pi/2*(1-w)**1.08 if w < 1 else 0.; s.z = mix(mix(zl(t)-.9, 2.6+t*VIT*.5, m), avance(t), w); s.cy = mix(680, F0, w); s.c, s.s = math.cos(s.a), math.sin(s.a)
    def prof(s, Z, Y=0.): return (Z-s.z)*s.c+(s.H-Y)*s.s
    def P(s, X, Z, Y=0.):
        d = max(.35, s.prof(Z, Y)); return 540+FOC*X/d, s.cy+FOC*((s.H-Y)*s.c-(Z-s.z)*s.s)/d
    def horizon(s): return s.cy-FOC*math.tan(s.a) if s.a < 1.3 else -9e3

# ------------------------------------------------------------ le sol, vu de n'importe où
@functools.lru_cache(None)
def _plus():
    """La plaine derrière la caméra d'avant : la même neige, la même route, jusqu'à trente hommes en arrière."""
    r = random.Random(301); o = []
    for i in range(330): Z = r.uniform(-24, 3.); X = r.choice((-1, 1))*r.uniform(.8, 19); a = r.random(); n = 11; k = 'terre' if a < .30 else 'bosse' if a < .52 else 'motte'; o.append((Z, k, X, dict(terre=r.uniform(.10, .30), bosse=r.uniform(.4, 1.0), motte=r.uniform(.02, .055))[k], .28, r.random(), [r.uniform(.75, 1.15) for _ in range(6)] if k == 'bosse' else [(math.cos(q/n*math.tau)*r.uniform(.72, 1.25), math.sin(q/n*math.tau)*r.uniform(.72, 1.15)) for q in range(n)]))
    for i in range(150): Z = r.uniform(3, 26); X = r.choice((-1, 1))*r.uniform(max(1., Z*.6), 19); n = 11; o.append((Z, 'terre' if i % 3 else 'motte', X, r.uniform(.10, .30) if i % 3 else r.uniform(.02, .055), 0, r.random(), [(math.cos(q/n*math.tau)*r.uniform(.72, 1.25), math.sin(q/n*math.tau)*r.uniform(.72, 1.15)) for q in range(n)]))
    X1 = LARG_*FO.KY/FO.KX; S_ = []; Z = 2.2
    while Z > -25:
        h = .20; Z -= h; x = -X1*1.06-r.random()*.14
        while x < X1:
            l = min(.36, h*r.uniform(.95, 1.55)); b = lambda k: r.uniform(-k, k); e = l*.045; f = h*.07
            C = [(x+e+b(.012), Z+f+b(.1)*h), (x+l*.5, Z+f*.4), (x+l-e+b(.012), Z+f+b(.1)*h), (x+l-e*.4, Z+h*.5), (x+l-e*1.3, Z+h-f+b(.08)*h), (x+l*.5, Z+h-f*.3), (x+e*1.4, Z+h-f+b(.08)*h), (x+e*.5, Z+h*.5)]; c = r.choice(FO.PIERRE); S_.append((Z, C, c, teinte(c, '#aeb09a', .20), r.random(), c)); x += l
    B_ = {}
    for sg in (-1, 1):
        L = []; Z = -25.
        while Z < 1.8: L.append((sg*X1*r.uniform(.84, 1.03), Z)); Z += .22*r.uniform(.7, 1.4)
        B_[sg] = L+FO._bords()[sg]
    return o, S_, B_
LARG_ = FO.LARG
def sol3(k):
    N_, S_, B_ = _plus(); yh = k.P(0, FO.ZM)[1] if k.a < .75 else -20; s = p(f'M-20 {max(-20, yh):.1f}H1100V1400H-20Z', N[3])
    for Z, q_, X, l, h, a, G in sorted(FO._neige()+N_, key=lambda q: -q[0]):
        d = k.prof(Z)
        if d < 1.7: continue
        x, y = k.P(X, Z); L = FOC*l/d
        if x+L < -30 or x-L > 1110 or y < -40 or y > 1420: continue
        if q_ == 'bosse':
            b = L*h*(1+1.1*k.s); w = G; H_ = [(x-L, y, 1), (x-L*.62, y-b*.52*w[0]), (x-L*.18, y-b*w[1]), (x+L*.26, y-b*.86*w[2]), (x+L*.66, y-b*.40*w[3]), (x+L, y, 1)]
            s += S(H_+[(x+L*.5, y+b*.16), (x-L*.5, y+b*.18)], N[4], n=4)+S([(u, v-b*.05, *q) for u, v, *q in H_]+[(x+L*.34, y-b*.26), (x-L*.06, y-b*.50*w[4]), (x-L*.52, y-b*.16)], FO.CLAIR, n=4)
        elif q_ == 'terre': b = L*mix(min(.42, 2.2/d+.10), .85, k.s); s += p(FO.pli([(x+L*u, y+b*v) for u, v in G], 3), teinte(J[8], N[4], .80 if a < .5 else .62))
        elif L > .9: b = L*mix(.52, .85, k.s); s += p(FO.pli([(x+L*u, y+b*v) for u, v in G], 3), J[8])+S([(x-L*.9, y-L*.10), (x-L*.4, y-L*.55), (x+L*.25, y-L*.60), (x+L*.88, y-L*.14), (x+L*.2, y-L*.16)], N[3], n=3)
    vu = lambda L: [k.P(X, Z) for X, Z in L if k.prof(Z) > 1.6 and Z < FO.ZM]; G, D = vu(B_[-1]), vu(B_[1])
    if k.a < .3: bas = lambda L: [(540+(L[0][0]-540)*1.5, F0+(L[0][1]-F0)*1.5)]+L; G, D = bas(G), bas(D)
    cl = FO.pli(G+D[::-1], 3); s += p(cl, '#171d20'); o = ''
    for Z, C, c, c2, a, cb in FO._pierres()+S_:
        if k.prof(Z) < 1.8: continue
        Q = [k.P(X, z) for X, z in C]; h = Q[0][1]-Q[5][1]
        if Q[4][1] > 1400 or Q[0][1] < -20: continue
        n = 4 if h > 9 else 2 if h > 3 else 1; o += p(FO.pli(Q, n) if n > 1 else poly(Q), c)
        if h > 12 and a < .8: cx, cy = sum(x for x, _ in Q)/8, sum(y for _, y in Q)/8; o += p(FO.pli([(cx+(x-cx)*.72+(a-.4)*h*.2, cy+(y-cy)*.58-h*.10) for x, y in Q], 4), c2, op=.55)
    s += clip(cl, o)
    for sg, L in ((-1, G), (1, D)): F = [(x+sg*max(1.2, min(9, abs(x-540)*.055)), y) for x, y in L]; s += p(FO.pli(L+F[::-1], 3), FO.CLAIR)
    return s

# ------------------------------------------------------------ les gens
OMB = 1.75                                                                     # la longueur des ombres, en hauteurs d'homme
@functools.lru_cache(None)
def _profils():
    r = random.Random(40); o = []
    for g_ in ['casquette']*5+['cuir']*3+['fichu']*3+['chignon', 'casquette', 'fichu']: T_, C_ = ouvrier(g_, r); F = fondu(unary_union([C_, T_]), .8).simplify(.9); F = max(getattr(F, 'geoms', [F]), key=lambda z: z.area); o.append([(x/190, (164-y)/190) for x, y in F.exterior.coords])
    return o
def debout(k, X, Z, i, pas=0., ombre=True):
    """Quelqu'un, vu de n'importe quelle hauteur : son ombre couchée vers nous, puis ses épaules et sa tête, là où la caméra les voit ; d'en haut on le tasse un peu, sinon on voit des clous sur les bords. (ombre, corps)"""
    F = _profils()[i % 14]; d = k.prof(Z); e = FOC/d; o = poly([k.P(X+x, Z-.03-y*OMB) for x, y in F]) if ombre else ''
    b = .012*math.sin(pas); hh = mix(1., .30, k.s**2); (x0, y0), (x1, y1), (x2, y2) = k.P(X, Z), k.P(X+b, Z, .80*hh), k.P(X+b, Z+.03*k.s, .93*hh); el_ = lambda x, y, a, c: Point(0, 0).buffer(1, 5) and translate(scale(Point(0, 0).buffer(1, 5), a*e, max(c*e, .5), origin=(0, 0)), x, y)
    G = unary_union([el_(x0, y0, .10, .07), el_(x1, y1, mix(.135, .20, k.s), .105*k.s+.02)]).convex_hull; T_ = el_(x2, y2, mix(.072, .095, k.s), mix(.072, .10, k.s)); return o, G_(G, NUIT)+lisere(G, 0, -max(1.3, .030*e), J[4])+G_(translate(T_, 0, -max(1., .022*e)), J[3])+G_(T_, '#161d20' if e > 60 else NUIT)
@functools.lru_cache(None)
def _marcheurs():
    """La foule : elle suit Étienne, à distance. Une grande masse derrière lui, qui l'entoure un peu sur les côtés ; personne devant lui, personne sur les pioches."""
    r = random.Random(17); o = []; Z = 4.6
    while Z > -19:
        X = -16.5+r.uniform(0, .8)
        while X < 16.5:
            x, z = X+r.uniform(-.27, .27), Z+r.uniform(-.34, .34); bord = -1.0+max(0, abs(x)-4.6)*.80+r.uniform(-1.1, .5)
            if z < min(5., bord) and r.random() < .95: o.append((z, x, r.randrange(14), r.uniform(0, 6.3)))
            X += .68
        Z -= .80
    return o
def foule3(k, t):
    O = []; C_ = ''
    for z, x, i, a in _marcheurs():
        z += t*VIT; d = k.prof(z)
        if d < 2.2: continue
        u, v = k.P(x, z); e = FOC/d
        if not (-e < u < 1080+e and -e < v < 1360+1.2*e): continue
        o, c = debout(k, x, z, i, t*8.8+a); O.append(o); C_ += c
    return p(''.join(O), NUIT, op=.70).replace('fill=', 'fill-rule="nonzero" fill=', 1)+C_ if O else ''
def lui3(k, t):
    Z = zl(t); y, h, cyc = ou_lui(t); X_, Y_ = k.P(0, Z); o, c = debout(k, 0, Z, 0, t*8.8); s = p(o, NUIT, op=.60)
    if k.a > .98: return s+c
    hy = Y_-k.P(0, Z, 1.)[1]; hx = FOC/k.prof(Z, .5); return s+g(f'translate({X_:.2f} {Y_:.2f}) scale(1 {hy/hx:.4f})', de_dos_marche(0, 0, hx, cyc, 1.))
def pioche3(k, j, t):
    q = A._pioches()[j]; Z = FO.KY/(q['y']-F0); d = k.prof(Z)
    if d < .9: return ''
    z = Z/FOC; X = (q['x']-540)*z; e = FOC/d; M_, F = q['formes']; pr = lambda G, c: p(''.join(poly([k.P(X+x*z, Z, -y*z*mix(1, .6, k.s**3)) for x, y in list(P1.exterior.coords)[::2]]) for P1 in getattr(G, 'geoms', [G])), c)
    om = p(''.join(poly([k.P(X+x*z, Z+y*z*OMB*.75) for x, y in list(G.exterior.coords)[::2]]) for G in (M_, F)), NUIT, op=.26)
    H = q['h']/1.12*z; sg = 1 if X < 0 else -1; x, y = k.P(X+sg*H*.13, Z-.03); u = H*e; dd = math.hypot(X, Z-9.6); t0 = 3.05+.10*dd; a = r_(t, t0, t0+.3); pul = 1+.03*math.sin(t*5+j*2)
    mo = S([(x_, y_) for x_, y_ in ((k.P(X+c_*H*.19, Z+s_*H*.13)) for c_, s_ in ((-1, 0), (-.5, .8), (.4, .9), (1, 0), (.5, -.8), (-.5, -.8)))], N[2], n=3)
    lu = g('', el(round(x, 1), round(y, 1), round(u*mix(.30, .62, k.s)*pul, 1), round(u*mix(.062, .62, k.s)*pul, 1), J[5])+el(round(x, 1), round(y, 1), round(u*mix(.18, .36, k.s)*pul, 1), round(u*mix(.037, .36, k.s)*pul, 1), J[3]), mix(.42, .62, k.s)*a) if a > 0 else ''
    if k.a > .62:                                                              # d'en haut : le chapeau de la lanterne et sa lumière autour
        R = max(2.2, .055*e); la = el(round(x, 1), round(y, 1), round(R*1.5, 1), round(R*1.5, 1), teinte('#2b3438', J[2], a))+el(round(x, 1), round(y, 1), round(R*.95, 1), round(R*.95, 1), teinte('#20282b', J[0], a))
    else:
        ky = u*.0040; yy = y+u*.035-70*ky*k.c; R = u*.20*pul*a; c = lampe(round(x, 1), 0, round(ky, 3), False).replace(J[2], teinte('#2b3438', J[2], a)).replace(J[0], teinte('#354045', J[0], a)).replace(J[4], teinte('#2b3438', J[4], a)); la = (g('', halo(round(x, 1), round(yy+34*ky, 1), (R, R*.62), (J[5], J[3]), j), .34*a) if a > 0 else '')+g(f'translate(0 {yy:.2f}) scale(1 {max(.3, k.c):.3f})', c)
    return om+lu+mo+pr(M_, '#2b2a22')+pr(F, '#11181b')+la
def dessin3(t):
    k = Cam(t)
    if t >= TF:
        A.foule = lambda t_: ''.join(pioche3(k, j, t_) for j in sorted(range(14), key=lambda j: A._pioches()[j]['y'])); A.lui = lambda t_: lui3(k, t_); return A.dessin(t)
    jaune(); s = ''; yh = k.horizon()
    if yh > -700:                                                              # le ciel et la fosse se lèvent avec l'horizon
        dy = yh-F0; fond_, lignes = _ciel(); bx, by = k.P(0, FO.ZM); m = FO.ZM/k.prof(FO.ZM); y0 = by; pose = lambda q, m_: g(f'translate({540*(1-m_):.2f} {by-HZ*m_:.2f}) scale({m_:.5f})', q); nv = r_(t, T5-.8, T5+.8)
        s = p('M-20 -20H1100V1400H-20Z', M.T['ciel'])+g(f'translate(0 {dy:.2f})', fond_+(g('', A._ciel5(), nv) if nv > 0 else '')+dep(6*t, 0, lignes)+soleil(t)+g('', nuages(t), (1-nv)**1.5))
        s += pose(_pays(HZ, 4, (120, 1000)), FO.ech(110, k.z))+pose(FO.mine(t), m)
    s += sol3(k); lu = r_(k.s, .55, .95)
    if lu > 0: s += g('', ''.join(p(onde(540, -260, a_, b_, 60+i), c) for i, (a_, b_, c) in enumerate(((1150, 1180, J[6]), (900, 900, J[5]), (640, 620, J[4])))), .10*lu)          # le soleil est bas, là-haut, hors du cadre : la neige en garde la couleur
    if yh > -700:
        P0, V0 = FO.P_, FO.vers; FO.P_ = lambda X, Z, d=0.: k.P(X, Z); FO.vers = lambda q, Z, d: pose(q, m); s += FO.cour(k.z); FO.P_, FO.vers = P0, V0
    s += foule3(k, t); L = [(FO.KY/(q['y']-F0), 0, j) for j, q in enumerate(A._pioches())]+[(zl(t), 1, 0)]
    for Z, q, j in sorted(L, reverse=True): s += lui3(k, t) if q else pioche3(k, j, t)
    if yh > -700: s += g(f'translate(0 {dy:.2f})', corbeaux(t))
    return s+_nuit()
if __name__ == '__main__':
    A.FO_gens = False; a = sys.argv[1:]; rendre(dessin3, a[0], *(map(float, a[1:3]) if len(a) > 2 else (0, FIN)))
