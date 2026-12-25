"""Livre 10, plans 24 à 35 : la goutte, la place vue du ciel, l'allée, l'aube, Paris la nuit, le cimetière, la phrase, le flacon."""
from plat import *
from acte1 import *
from acte2 import lui24

CXH, CYH = 540, 620                                                            # le centre des vues d'en haut


# ------------------------------------------------------------ 24 : derrière lui, face à la place. À la nuque, presque rien : un fil
def nuque(t):
    m = 1-sort(54.45, 55.35, t); L = rampe(54.45, 55.1, t); q = lambda c: teinte(NN, c, L); s = ciel(q(BRI), q('#c05a47'), t)+disque(DX, DY, DR)
    s += dep(0, 40*m, ville(905, q('#7a2326'), q(BOR), q('#96362f'), fond_=q(BRI), L=L))+R(-100, 900, 1300, 600, q('#4a1016'))
    s += dep(0, 60*m, foule([(985, .62, .8), (1060, .82, .5), (1160, 1.08, .15)], t, q(NUI), q(BOR), q(PEAU)))
    k = douce(57.25, 58.05, t); z = 1+.05*_f(54.6, 57.6, t); H_ = 1560; Y = 1990+900*m
    F = fum(pousse(spline([(590, 640), (650, 655), (700, 580), (640, 500), (720, 380), (860, 330), (820, 180), (940, 60), (900, -80)], 120), 0, rampe(56.35, 58.0, t)), np.linspace(10, 60, 120)*rampe(56.3, 57.6, t), t, n=14, gr=3, ep=2.4)
    b = lui24(t)
    return pres(z*zoom(1, 4.4, k), s+F+b, 540, 815)


# ------------------------------------------------------------ 25 : la place vue du ciel ; il est au milieu, son parfum tourne au-dessus des chapeaux
def tete_haut(k, e):
    c, l, d = e; s = p('M-44 6C-46 -10 -30 -20 -12 -20H12C30 -20 46 -10 44 6C42 20 24 26 0 26C-24 26 -42 20 -44 6Z', l)+p('M-43 4C-44 -11 -29 -20 -12 -20H12C29 -20 44 -11 43 4C40 17 23 23 0 23C-23 23 -40 17 -43 4Z', c)
    if k in (0, 4): return s+p('M0 -40C10 -34 26 -8 36 10C38 18 30 23 22 21C8 17 -8 17 -22 21C-30 23 -38 18 -36 10C-26 -8 -10 -34 0 -40Z', l)+p('M0 -38C10 -32 25 -7 34.5 10C36 16 29 20.5 22 18.5C8 14.5 -8 14.5 -22 18.5C-29 20.5 -36 16 -34.5 10C-25 -7 -10 -32 0 -38Z', c)+el(0, -3, 15.5, 16.5, d)+el(0, -4.5, 14, 14.5, c)
    if k == 1: return s+el(0, 0, 35, 33, l)+el(0, -1.6, 34, 31.5, c)+el(0, -1, 18, 17.5, d)+el(0, -3, 15.5, 15, c)
    if k == 2: return s+el(0, 0, 25, 24, RS)+el(0, -2, 22, 21, IVO)+el(0, 2, 11, 10, PEAU)
    return s+el(0, 0, 21, 23, l)+el(0, -1.5, 20, 22, c)
ENCH = ((NUI, RD, BOR), ('#3a0f14', RD, BRI), (BOR, RD, CA), (NUI, RD, '#4a1016'), ('#4a1016', RD, BRI))
def _ronde():
    """La foule en cercles autour de lui : une rosace, pas un désordre."""
    L = []; r = random.Random(9); q = 1
    while 80+q*66 < 1700:
        R0 = 80+q*66; n = max(6, round(2*PI*R0/88))
        for i in range(n): L.append((R0+r.uniform(-7, 7), 2*PI*(i+(q % 2)*.5)/n+r.uniform(-.02, .02), r.choices((0, 1, 2, 3, 4), (5, 4, 2.2, 2.2, 3))[0], r.randrange(5), r.uniform(0, 6.3)))
        q += 1
    return L
RONDE = _ronde()
def lui_haut(x, y, k, op=1.): return groupe(g(f'translate({x} {y}) scale({k:.4f})', p('M-46 4C-46 -12 -30 -20 -12 -20H12C30 -20 46 -12 46 4C42 19 24 25 0 25C-24 25 -42 19 -46 4Z', NN)+el(0, -2, 19, 21, NN)), op)
def spirale(r0, r1, tours, a0, n=220): return np.array([(CXH+mix(r0, r1, u)*C(a0+2*PI*tours*u), CYH+mix(r0, r1, u)*S(a0+2*PI*tours*u)) for u in np.linspace(0, 1, n)])
def place_haut(t):
    """25 : la place vue du ciel, la foule tourne autour de lui. Dès qu'elle bouge (26), c'est la caméra de la place entière qui prend le relais : même vue."""
    if t >= 60.6: return place_libre(t)
    z = zhaut(t); s = R(0, 0, 1080, 1360, CREME); O = T = ''; Rf = 90+900*rampe(58.7, 60.5, t)
    for n, (r, a, k, e, f) in enumerate(RONDE):
        w = math.exp(-((r-Rf)/150)**2); a2 = a+.05*w; X, Y = CXH+r*z*C(a2), CYH+r*z*S(a2)
        if not (-70 < X < 1150 and -80 < Y < 1440): continue
        T += mets(X, Y, z*(1+.10*w)*(1+.012*S(1.9*t+f)), tete_haut(k, ENCH[e]), math.degrees(a)+270+3*S(1.4*t+f)); O += ombre_haut(X, Y, z)
    h = _f(58.0, 59.2, t); return s+O+T+spire(t, z)+lui_haut(CXH, CYH, z if h >= 1 else zoom(34, z, 1-(1-h)**2.0))
def zhaut(t): return zoom(2.4, .86, douce(58.2, 60.2, t))
def ombre_haut(X, Y, z, op=.55): return p(f'M{X-30*z:.1f} {Y+4*z:.1f}L{X-10*z:.1f} {Y+52*z:.1f}H{X+34*z:.1f}L{X+34*z:.1f} {Y:.1f}Z', '#c98a7b', op=op)
def spire(t, z):
    if not 58.6 < t < 62.3: return ''
    av = rampe(60.9, 62.25, t); return fum(pousse(spirale(34*z, 760, 2.15, -.6), .985*av, max(rampe(58.55, 60.7, t), .985*av+.02)), np.linspace(26, 92, 220), t, n=22, gr=5, tours=3.2, a=7)


# ------------------------------------------------------------ la caméra du 26 au 32 : une vraie caméra, au-dessus de lui puis derrière lui. Unité : le pixel à sa distance ; l'origine, ses pieds
FV, TB0, TB1 = 900., 62.15, 63.95                                                # focale ; la bascule
class Vol:
    """b : 0 on le voit du ciel … 1 on est derrière lui. A : de combien on a avancé depuis."""
    def __init__(v, t):
        v.t = t; v.b = b = _f(TB0, TB1, t); v.b = b = b*b*b*(b*(6*b-15)+10); th = PI/2*(1-b); v.c, v.s = C(th), S(th); v.cy = mix(CYH, 523, b); v.yf = mix(CYH, 880, b); v.k = mix(zhaut(t), 1, b); v.d = FV/v.k; v.y0 = -(v.yf-v.cy)/v.k; v.A = avance(t); v.fuite = -FV*v.s/max(.02, v.c)+v.cy-523      # de combien le ciel est remonté
    def z(v, Y, Z): return v.d+(Z-v.A)*v.c-Y*v.s
    def __call__(v, X, Y, Z): Z -= v.A; m = max(8., v.d+Z*v.c-Y*v.s); return 540+FV*X/m, v.cy-FV*(Y*v.c+Z*v.s+v.y0)/m
def approche(t): return (888+14*_f(71.9, 76.5, t)-avance0(t))*douce(70.1, 72.3, t) if t > 70.1 else 0.
def avance(t): return approche(t)+avance0(t)
def avance0(t): return 255*_f(66.6, 74.2, t)-22*(1-math.exp(-max(0, t-66.6)/.55))*(1-_f(66.6, 74.2, t))      # le travelling avant du 28 au 31, lent et régulier
def fait_dalles():
    r = random.Random(21); L = []
    for n in range(62):
        z = -1150+n*46; x = -171.
        while x < 169: w = r.uniform(34, 74); b = min(171, x+w); L.append((np.array(irr([(x+1.5, z+1.5), (b-1.5, z+1.5), (b-1.5, z+43), (x+1.5, z+43)], 1.4, n*50+int(x)+400)), min(1, abs((x+b)/2)/171*1.15+r.uniform(-.12, .12)), 0, r.random())); x += w
        for sg in (-1, 1):
            for m in range(11): X = sg*(171+30+60*m)+(14 if n % 2 else -8); L.append((np.array(irr([(X-26, z+1.5), (X+26, z+1.5), (X+26, z+43), (X-26, z+43)], 1.6, n*31+m*7+sg)), 0, sg*(m+1), r.random()))
    return L
DALLES = fait_dalles(); ZB3 = 300.                                                # le bout de la place
def pente(v, Z, bord=False): w = -.31*max(0, Z-ZB3)*rampe(.25, 1, v.b); return min(w, -(430+.13*Z)*v.c*rampe(ZB3, 1300, Z)) if bord else w                   # au-delà du bout de la place, le sol descend : à la fin on ne voit plus que le ciel
def ocre(a, b, k): return teinte(a, '#bd5a48', 1.7*k) if k < .5 else teinte(teinte(a, '#bd5a48', .85), b, 2*k-1)
def sol3(v, t):
    """La place : du ciel, tout est clair ; la foule s'écarte et ne laisse au soleil qu'une allée. Ensuite la même chaussée jusqu'au 32."""
    so, nu, lu = so_(t), nu_(t), rampe(68.6, 69.6, t); o = rampe(60.7, 61.5, t); om = rampe(61.6, 63.3, t); S_ = 170*(1-douce(61.2, 63.0, t)); nuit = teinte(teinte('#a8483b', '#3a0f14', so), '#160609', nu); fo = ocre(CREME, nuit, om) if om < 1 else nuit; s = ''
    if v.b < 1:
        far = [ZB3, 450, 600, 800, 1100, 1600, 2300, 3300]
        for sg in (-1, 1): s += ''.join(pg(v(sg*3800, pente(v, a, True), a), v(sg*3800, pente(v, b, True), b), v(sg*168, pente(v, b, True), b), v(sg*168, pente(v, a, True), a), c=teinte(fo, BRI, om*rampe(ZB3, 1100, (a+b)/2))) for a, b in zip(far, far[1:]))      # au loin, le sol prend la couleur du ciel : rien ne barre le soleil
        s += pg(*[v(-171, pente(v, Z), Z) for Z in far], *[v(171, pente(v, Z), Z) for Z in far[::-1]], c=teinte(CREME, IVO, v.b))
    a = v(0, 0, ZB3)[1]; s += pg((-900, a), (1980, a), (1980, 1460), (-900, 1460), c=fo) if a < 1460 else ''
    for q, u, m, r in DALLES:
        Z = q[:, 1]+(S_ if v.b < 1 else 0); loin = rampe(ZB3, 1300, Z.min())
        if (Z.max() > ZB3+4 and v.b >= 1) or (m and Z.max() > ZB3 and v.b > .22) or v.z(0, Z.min()) < 60: continue
        X_ = [v(x, pente(v, z, m), z) for x, z in zip(q[:, 0], Z)]
        if max(y for _, y in X_) < -20 or min(y for _, y in X_) > 1400 or max(x for x, _ in X_) < -20 or min(x for x, _ in X_) > 1100: continue
        haut = teinte(CREME, (PEAU, '#ecc3b3', IVO, CREME, CREME)[int(5*r)], .55*o)
        if m: c = teinte(teinte(teinte('#c4705c', '#a8493d', min(1, abs(m)/7)), '#5c1a1e', so), '#240a0f', nu*(1-.4*lu)); c = teinte(fo, c, .85); c = c if om >= 1 else ocre(haut, c, om); c = teinte(c, fo, rampe(0, .2, v.b)) if Z.max() > ZB3 and v.b < 1 else c
        else:
            c = teinte(teinte(teinte(IVO, '#cf8d7b', u), teinte('#eb9a80', '#a8584b', u), so), teinte('#8a3f35', '#33101a', u), nu*(1-lu)); c = teinte(c, teinte(CREME, '#7a3b34', u), lu); c = teinte(haut, c, om); c = teinte(c, IVO, loin*v.b) if v.b < 1 else c
        s += p(poly(X_), c)
    return s
def fait_gens():
    """La haie : où chacun s'arrête. (X, Z, tête, teinte, d'où il part dans la ronde ou None)."""
    G = []; Z = -960.; n = 0; r = random.Random(4)
    while Z < 3300:
        k = FV/(FV+Z); m = int(max(4 if Z < 700 else 0, (640/k-345)/78))+1
        for i in range(m):
            for sg in (-1, 1): G.append([sg*(60/k+338+i*78+(26 if n % 2 else 0)+r.uniform(-20, 20)), Z+r.uniform(-34, 34), r.choices((0, 1, 2, 3, 4), (5, 2.4, 2.2, 2.2, 3))[0], r.randrange(5), r.uniform(0, 6.3), None])
        Z += 98 if Z < 620 else .125*(Z+300); n += 1
    pris = set(); P = [(r_*C(a), -r_*S(a)) for r_, a, *_ in RONDE]
    for q in sorted(range(len(G)), key=lambda i: abs(G[i][0])):
        g_ = G[q]
        if abs(g_[0]) > 760 or abs(g_[1]) > 1010: continue
        b = min((i for i in range(len(P)) if i not in pris and RONDE[i][0] > 60), key=lambda i: math.hypot(P[i][0]-g_[0], P[i][1]-g_[1]-60)); pris.add(b); g_[2:6] = [*RONDE[b][2:5], b]
    return G, [i for i in range(len(P)) if i not in pris and RONDE[i][0] < 1300]
GENS, PARTIS = fait_gens()
TDOS = {0: 0, 4: 0, 1: 2, 2: 2, 3: 1}
def gens3(v, t, L=1.):
    """Chacun va à sa place, à son heure ; les autres quittent la place. La même personne, du dessus puis de dos : on ne change jamais de foule."""
    q = lambda c: teinte(NN, c, L); s = O = ''; S_ = 170*(1-douce(61.2, 63.0, t)); wb = rampe(.93, .80, v.s); L_ = []; b_ = rampe(.6, 1, v.b); onde_ = lambda r_: .05*math.exp(-((r_-990)/150)**2)*(1-rampe(60.6, 61.6, t))
    for i in (PARTIS if v.b < .3 else ()):
        r, a, k, e, f = RONDE[i]; a += onde_(r); t0 = 60.7+.35*(.5+.5*_al(14, i)); u = max(0, t-t0); D = 330*(u-.4*(1-math.exp(-u/.4)))+180*u*u; X, Z = r*C(a), -r*S(a); sg = 1 if X > 0 else -1; L_.append((X+sg*D*.8, Z+D*.6*(1 if Z > 0 else -1), k, e, f, min(1, 2*u), math.degrees(a)+270+(90*sg-(math.degrees(a)+270) if 0 else 180*douce(t0-.1, t0+.5, t)), 0., i))
    for X, Z, k, e, f, n in GENS:
        if n is None:
            if v.b > 0: L_.append((X, Z+S_, k, e, f, 0, 0, 1., len(L_)))
            continue
        r, a, *_ = RONDE[n]; a += onde_(r); h = .5+.5*_al(14, n); u = douce(60.7+.55*h, 62.1+.8*h, t); A0 = (math.degrees(a)+270+180) % 360-180; L_.append((mix(r*C(a), X, u), mix(-r*S(a), Z+S_, u), k, e, f, 4*u*(1-u), A0*(1-u), u, n))
    T_ = []
    for X, Z, k, e, f, ma, an, u, n in L_:
        kk = FV/(FV+Z) if Z > -850 else 9; Y = (32-117/max(.2, kk))*v.c; zc = v.z(Y, Z)
        if zc < 150: continue
        x, y = v(X, Y, Z); K = FV/zc; n_ = int(f*1000)
        y -= abs(S(4.6*t+2.1*f))*9*K*b_*(.4+.6*abs(S(f*7))); lo = min(1, max(0, (Z-100)/2200))
        if not (-75*K < x < 1080+75*K and -120*K < y-200*K*b_ and y < 1370+220*K): continue
        T_.append((Z, x, y, K, k, e, f, ma, an, u, n_, lo))
    for Z, x, y, K, k, e, f, ma, an, u, n_, lo in sorted(T_, key=lambda w: -w[0]):
        o = ''
        if v.s > .5: O += ombre_haut(x, y, K, .55*(1-rampe(62.1, 62.6, t)))
        cc, ll = q(teinte(NUI, BOR, lo)), q(teinte(PEAU, BOR, lo*.75)); Y2 = y+20*K*v.c
        t1 = 63.65+.9*(.5+.5*_al(39, n_)); up = sort(t1, t1+.5, t)*(1-douce(66.0+.5*(.5+.5*_al(41, n_)), 66.55+.5*(.5+.5*_al(41, n_)), t)) if 63.6 < t < 67.1 and _al(40, n_) > (-.75 if K > .95 else -.35 if K > .6 else -.1) else 0; br = bras_foule(n_, t, up, cc, ll) if up > .01 and K > .2 else ''
        if v.c > .06: o += tete_dos(x, Y2, K, None, cc, ll, v.c)
        if wb < 1: o += g(f'translate({x:.1f} {y:.1f}) scale({K*(1+.012*S(1.9*t+f)):.3f} {K*mix(.45, 1, v.s**2):.3f}) rotate({an+3*S(1.4*t+f)*v.s+ma*5*S(8.5*t+f):.1f})', tete_haut(k, ENCH[e]))
        if wb > 0:
            w_ = tete_dos(x, Y2, K, TDOS[k], cc, ll, v.c if br else 0, br)
            o += groupe(w_, wb)
        s += o
    return O+s
def tete_dos(x, y, k, type_, c, lum, h, bras=''):
    """La tête de la foule, avec un corps qui va jusqu'au sol. h : ce que l'on voit de sa hauteur (1 de dos, 0 du ciel). bras : levés, derrière la tête."""
    f = lambda q: q*h; corps = f'M-58 {f(345):.1f}C-61 {f(200):.1f} -58 {f(70):.1f} -50 {f(46):.1f}C-42 {f(20):.1f} -22 {f(8):.1f} -10 0V-14H10V0C22 {f(8):.1f} 42 {f(20):.1f} 50 {f(46):.1f}C58 {f(70):.1f} 61 {f(200):.1f} 58 {f(345):.1f}Z'; T = TETES3[type_ or 0]; bl = type_ in (1, 2); ct = teinte(c, lum, .42 if type_ == 2 else .26) if bl else c
    if type_ is None: return g(f'translate({x:.1f} {y:.1f}) scale({k:.3f})', g('translate(-3 -3)', p(corps, lum))+p(corps, c))
    return g(f'translate({x:.1f} {y:.1f}) scale({k:.3f})', bras+g('translate(-3 -3)', p(T, lum))+(p(corps, c) if h > 0 else '')+p(T, ct)+(p(LUM3[type_], c if type_ == 2 else lum) if LUM3[type_] else ''))
MAIN_D = 'M-14 8Q-24 -20 -34 -32Q-36 -42 -26 -40Q-18 -34 -13 -26Q-20 -60 -22 -78Q-16 -88 -11 -78L-6 -44Q-6 -74 -4 -92Q2 -100 6 -92L5 -45Q10 -70 14 -84Q22 -88 22 -78L14 -36Q22 -52 28 -58Q36 -58 33 -48Q24 -20 14 8Z'
def bras_foule(n, t, u, c, lum):
    """Les bras de l'un d'eux, tendus vers le parfum : ils pivotent à l'épaule. u : 0 baissés … 1 levés."""
    s = ''; q = abs(_al(33, n))
    for sg in ((-1, 1) if q < .5 else (1,) if _al(34, n) > 0 else (-1,)):
        a = 9+9*_al(35, n*2+sg)+7*S(4.6*t+n*1.7+sg)*u; l = 178+34*_al(36, n)
        s += g(f'translate({sg*(42-14*(1-u)):.1f} {44+(l+50)*(1-u):.1f}) scale({sg} 1) rotate({a*u:.1f})', p(f'M-19 0L-13 {-l+10}H13L19 0Q0 18 -19 0Z', lum)+p(f'M-16 2L-10.5 {-l+10}H13L19 0Q0 18 -16 2Z', c)+R(-13, -l+4, 26, 13, lum)+(g(f'translate(0 {-l}) scale(.58)', p(MAIN_D, c)) if (n % 5 or n % 2) else g(f'translate(0 {-l})', p('M-8 6Q-11 -12 -6 -20H6Q11 -12 8 6Z', c)+tricorne(0, -20, 1.5, c, lum))))
    return s
def ombre3(v, t, Z0=0.):
    """Son ombre, couchée sur la place : elle s'allonge quand le soleil baisse, puis c'est la lune."""
    om = rampe(66.0, 67.9, t); l = min(432*rampe(61.0, 63.4, t)+500*om, FV+Z0-v.A-300 if v.b >= 1 else 9e9); w = 25+27*om*l/572; q = rampe(.2, .9, v.b); c = teinte(teinte('#8a3f35', '#54181c', q), '#160609', rampe(65.4, 67.2, t)); return pg(v(-20, 0, Z0), v(20, 0, Z0), v(w, 0, Z0-l), v(-w, 0, Z0-l), c=c, op=mix(.45, .90, q)) if l > 2 else ''
def lui3(v, t):
    """Lui, du ciel puis de dos : les épaules et la tête gardent leur forme, c'est le corps qui se découvre dessous."""
    if v.b >= 1: return vif(540, 880, 330, t, lum=teinte('#c86a58', '#7a2326', nu_(t)), dl=2.6)
    x, y = 540, v.yf; e = 330/138*v.k; h = v.c; a = S(6.2*(t-61.2))*rampe(61.2, 61.5, t)*(1-rampe(62.7, 63.1, t)); s = ''
    if h > .02:
        s += g(f'translate({x} {y:.1f}) scale({e:.4f} {e*h:.4f})', MA.figure(MA.JOINT, lambda q: homme({**q, 'sans': 1}, NN), NN, .84, pose=1, face=1))
    ye = y-103*e*h; kx = mix(17.5*e, 46*v.k, v.s); s += g(f'rotate({5*a*v.s:.2f} {x} {ye:.1f})', el(x, round(ye, 1), round(kx, 1), round(max(1, 23*v.k*v.s), 1), NN)) if v.s > .05 else ''
    T = [(-4.6, -114), (-5.4, -119), (-7.6, -121.5), (-8.6, -126), (-8.2, -131), (-6.6, -134.6, 1), (-5.4, -136.4), (-3, -136.2, 1), (-.6, -138.6), (2.4, -136.8, 1), (4.6, -137.4), (7, -134, 1), (8.4, -130.5), (8.4, -125.5), (7.4, -121.5), (5.4, -119), (4.6, -114)]
    return s+groupe(g(f'translate({x} {y-112*e*h-mix(0, 2, v.s):.1f}) scale({e*mix(1, 1.0, v.s):.4f}) translate(0 {mix(112, 126, v.s):.2f})', p(poly(lissage(T, 6)), NN)), rampe(60.6, 61.3, t))
def ciel3(v, t): return dep(0, v.fuite, allee(t)) if v.fuite > -1500 else ''
def place_libre(t):
    """26 → 27, d'un seul mouvement : la foule se disperse et fait une haie, la caméra bascule derrière lui, le soleil entre par le haut. Rien n'est remplacé."""
    v = Vol(t); s = ciel3(v, t)+parfum27(t)+sol3(v, t)+gens3(v, t, LG(t))
    return s+ombre3(v, t)+(spire(t, v.k) if t < 62.3 else '')+lui3(v, t)+(mains27(t) if 63.5 < t < 67.3 else '')
def LG(t): return 1-rampe(66.1, 67.8, t)                                          # la lumière quitte la foule
def foule_nuit(v, t):
    """La foule n'est pas partie : la nuit la prend. (ce qui dépasse sur le ciel, ce qui est sur le sol, déjà noir comme lui)"""
    if t > 70.2: return '', ''
    q = gens3(v, t, LG(t)); y = v(0, 0, ZB3)[1]; return clip(f'M-50 -50H1130V{y:.1f}H-50Z', q), groupe(clip(f'M-50 {y:.1f}H1130V1400H-50Z', q), 1-rampe(67.7, 69.2, t))


# ------------------------------------------------------------ 26 à 28 : la foule s'ouvre devant lui ; on aime son parfum, pas lui ; son ombre avale tout
SY26 = 480
def so_(t): return rampe(65.9, 67.1, t)
def nu_(t): return rampe(66.8, 68.3, t)
def astre(t):
    """Le soleil ne quitte pas l'image : il baisse un peu, rougit, pâlit : c'est la lune. y, rayon, part de lune."""
    return cle_(t, ((66.4, SY26), (69.4, 400))), cle_(t, ((66.4, 330), (69.4, 244))), rampe(67.9, 69.0, t)
def cle_(t, K):
    for (a, x), (b, y) in zip(K, K[1:]):
        if t < b: return mix(x, y, douce(a, b, t))
    return K[-1][1]
def allee(t):
    so = so_(t); nu = nu_(t); c = teinte(teinte(BRI, '#5c141a', so), '#2a0b10', nu); s = R(0, 0, 1080, 1360, c)+ciel(c, teinte(c, PEAU, .16*(1-nu)), t); y, r, lk = astre(t); cs = teinte(teinte(IVO, '#e8806a', rampe(66.7, 67.6, t)), PEAU, lk)
    return s+(groupe(etoiles(t), nu) if nu > 0 else '')+el(540, y, r*1.17, r*1.17, teinte(c, teinte(PEAU, '#a5423a', nu), mix(.14, .30, nu)))+el(540, y, r, r, cs)+(groupe(taches(y, r), lk) if lk > 0 else '')
def taches(y0, R_): return ''.join(el(540+x*R_/244, y0+y*R_/244, r*R_/244, r*.9*R_/244, '#dba191', op=.6) for x, y, r in ((-120, -70, 34), (90, -130, 24), (140, 40, 44), (-60, 90, 26), (-170, 40, 18), (30, -30, 16)))
def parfum27(t):
    """Il se lève de lui, fait un grand tour au-dessus des têtes et s'en va par le haut."""
    if t < 63.75 or t > 66.7: return ''
    P = spline([(548, 640), (606, 540), (500, 440), (610, 330), (420, 215), (210, 235), (170, 90), (430, 40), (760, 90), (960, 20), (1080, -120), (1240, -260)], 200); a = douce(65.1, 66.6, t)*.995; b = max(.60*rampe(63.75, 65.0, t)+.40*rampe(64.8, 66.0, t), a+.01); u = np.linspace(a, b, 200)
    return fum(pousse(P, a, b), np.interp(u, (0, .25, .6, 1), (30, 68, 108, 110)), t, gr=8, a=10*min(1, (b-a)/.22), op=rampe(63.75, 64.0, t))
def main_pov(c, lum, ty, gr):
    """Une main ouverte vue de dos, au bout de son bras ; (0, 0) : le poignet. ty 0 ouverte, 1 tendue, 2 elle tient un chapeau."""
    F = ((-25, -62, -14, 46, 13.5), (-9, -70, -4.5, 56, 14.5), (8, -70, 4.5, 52, 14.5), (24, -60, 14, 42, 13)) if ty == 0 else ((-22, -62, -6, 48, 13.5), (-8, -70, -2, 57, 14.5), (7, -70, 2, 54, 14.5), (21, -61, 7, 44, 13))
    def dess(q, d=0):
        o = p(forme([(-15, 14, 1), (-17, -6), (-29, -34), (-31, -62), (-14, -76), (14, -76), (31, -60), (27, -30), (17, -6), (15, 14, 1)]), q)
        for i, (x, y, a, l, w) in enumerate(F): a = math.radians(a+4*_al(gr, i)); l *= 1+.07*_al(gr+1, i); m = a+math.radians(5*_al(gr+2, i)); X, Y = x+l*.5*S(a), y-l*.5*C(a); o += tr(f'M{x} {y+16}L{x} {y}Q{X:.1f} {Y:.1f} {X+l*.5*S(m):.1f} {Y-l*.5*C(m):.1f}', q, w)
        return o+tr('M22 -26Q42 -40 54 -66', q, 15)+tr('M14 -14L30 -32', q, 20)
    ma = lambda q: p('M-15 14Q-28 -16 -20 -44H20Q28 -16 15 14Z', q)+tr('M-14 -38Q-18 -56 -8 -60M2 -40Q0 -60 10 -62M16 -36Q24 -50 22 -58', q, 13)
    f = ma if ty == 2 else dess; h = tricorne(0, -58, 2.7, c, lum) if ty == 2 else ''
    man = p('M-60 1500L-34 120Q-29 60 -25 22Q0 10 25 22Q29 60 34 120L60 1500Z', c)+p('M-60 1500L-34 120Q-29 60 -25 22L-20 20Q-24 60 -28 120L-52 1500Z', lum); po = p('M-23 34Q0 24 23 34L21 6Q0 -3 -21 6Z', lum)
    return man+g('translate(-3 -2.5)', f(lum))+f(c)+po+h
# (x du poignet, y, taille, penché, type, quand il se lève) : du plus loin au plus près de nous
POV = [(70, 830, 1.0, 8, 0, 63.72), (985, 850, 1.05, -9, 1, 63.80), (185, 930, .95, -4, 1, 63.95), (890, 940, .95, 6, 0, 63.88), (300, 1010, .9, 9, 0, 64.10), (795, 1020, .9, -7, 2, 64.02), (20, 960, 1.25, 12, 2, 64.0), (1060, 980, 1.3, -10, 0, 64.12),
       (135, 1050, 1.55, 5, 0, 64.05), (945, 1075, 1.5, -6, 1, 64.18), (395, 1130, 1.25, -6, 1, 64.30), (690, 1140, 1.25, 7, 0, 64.22), (270, 1190, 1.7, 8, 1, 64.35), (820, 1200, 1.75, -9, 0, 64.42),
       (455, 1090, 1.05, 5, 0, 64.4), (625, 1075, 1.0, -5, 1, 64.5), (215, 1150, 1.35, -8, 2, 64.45), (875, 1140, 1.4, 9, 1, 64.5), (360, 1250, 2.0, -7, 0, 64.5), (735, 1260, 2.05, 8, 1, 64.62),
       (20, 1090, 2.6, 11, 0, 64.25), (1050, 1110, 2.7, -13, 1, 64.45), (190, 1270, 2.9, -5, 1, 64.75), (905, 1290, 3.0, 6, 0, 64.85), (560, 1110, 2.5, 3, 0, 64.7)]
PASSE = len(POV)-1                                                               # celle qui passe juste devant nos yeux
def mains27(t):
    """On est dans la foule : devant nous, à toutes les distances, des mains se lèvent et gênent la vue. Sur « Pas lui », elles retombent."""
    s = ''
    for j, (x, y, k, a, ty, t0) in enumerate(POV):
        u = sort(t0, t0+.55, t); b = .5+.5*_al(90, j); d = douce(65.95+.35*b, 66.6+.5*b, t); n = 3.4+1.2*_al(91, j)
        X = x+k*13*S(n*t+j*1.9)+k*30*S(1.1*t+j*2.3)*min(1, u); Y = y+(1500-y+230*k)*(1-u)+(1500-y+230*k)*d+k*12*S(n*1.5*t+j)
        if j == PASSE: X += 330-560*_f(64.7, 66.2, t)
        if Y > 1360+230*k: continue
        s += g(f'translate({X:.1f} {Y:.1f}) rotate({a+7*S(n*t+j*1.3):.2f}) scale({k})', main_pov(NN, teinte(PEAU, BOR, .15+.5*min(1, max(0, (k-1)/1.6))+.35*so_(t)), ty, j*5+300))
    return s
# ------------------------------------------------------------ 29 à 32 : Paris, la nuit. Un seul lieu, une seule caméra qui avance ; au bout de la place, le cimetière des Innocents
def etoiles(t, y1=520, n=44): return ''.join(el(540+620*_al(71, i), y1*(.5+.5*_al(72, i)), 1.6+1.5*abs(_al(73, i)), 1.6+1.5*abs(_al(73, i)), PEAU, op=.35+.45*abs(S(1.1*t+i))) for i in range(n))
def pas29(t):
    """Il rentre à pied, sans se presser, jusqu'au feu. → (chemin fait, y des pieds, échelle)."""
    d = MA.distance(t, 69.3, 71.75, 300, .5, .5); k = FV/(FV+d-avance(t)); return d, 523+357*k, k
def bord29(t, a=None): return (FV+ZB3)/(FV+ZB3-(avance(t) if a is None else a))                                # de combien le bout de la place a grandi
def paris29(t):
    """Notre-Dame, les maisons de la Cité, les toits au loin. Les façades montent derrière la place ; plus c'est loin, moins cela grandit quand on avance."""
    m = lambda a, b: 1-sort(a, b, t); z = bord29(t); z0 = bord29(t, avance0(t)); G = lambda k, s: g(f'translate(540 {523+267*z:.2f}) scale({1+(z-1)*k if k == 2 else 1+(z0-1)*k+(z-z0)*k*.15:.4f}) translate(-540 -790)', s); q = lambda c: teinte(c, NUI, .42*rampe(71.6, 73.2, t))
    s = G(.25, dep(0, 420*m(68.3, 69.5), lointain(640, q('#5c1a1e'), q('#8a3230'), 11, .95)))+G(.35, dep(0, 26+420*m(68.4, 69.6), lointain(690, q('#43121a'), q('#c4705c'), 5, .82)))
    s += G(.5, dep(0, 640*m(68.5, 69.75), notre_dame(540, 838, 1.42, q('#8a2b28'), q('#4a1016'), ENC)+R(-10, 836, 1100, 60, '#2a0b10')))
    M_ = ((14, 146, 300, 1, ((0, 0), (1, 2))), (146, 120, 236, 2, ((1, 1),)), (262, 116, 286, 3, ((0, 2),)), (362, 88, 200, 4, ((1, 0),))); s += G(1, dep(0, 520*m(68.4, 69.6), sym(''.join(maison(x, 838, w, h, q(('#54181c', '#43121a', '#5c1a1e', '#3a0f14')[i % 4]), ENC, NUI, i+4, al, ca='#f3cbb8') for x, w, h, i, al in M_))))+G(1, ''.join(fum(np.array([(x+16*S(u*5+i-1.0*t)*u*1.5+18*u, y-150*u) for u in np.linspace(0, 1, 40)]), np.linspace(4, 20, 40), t, ('#8a3230', '#7a2326', RD), n=2, op=.6*rampe(69.3, 69.9, t), gr=i+3) for i, (x, y) in enumerate(((60, 452), (1010, 440), (300, 500)))))
    return clip(f'M-20 -20H1100V{523+267*z+1.5:.1f}H-20Z', s+g(f'translate(540 {523+267*z:.2f}) scale({z:.4f}) translate(-540 -790)', dep(0, 330*m(68.75, 69.95), cimetiere(t))))
@lru_cache(1)
def _tombes():
    """Au bord du cimetière, en ombres chinoises : des croix, des dalles penchées, une grille, un arbre mort. Un filet de lune sur chaque arête."""
    L = '#8a3230'; s = R(-400, 752, 1880, 60, NN); r = random.Random(8)
    def croix_(x, h, k, a, rond_=0):
        w = 9*k; b = R(-w, -h, 2*w, h+20, NN)+R(-34*k, -h*.74, 68*k, 2*w, NN)+R(-w, -h, 2.4, h, L)+R(-34*k, -h*.74, 34*k-w, 2.4, L)+R(w, -h*.74, 34*k-w, 2.4, L)+R(-w, -h, 2*w, 2.4, L)+pg((-22*k, 6), (-15*k, -20), (15*k, -20), (22*k, 6), c=NN)
        return g(f'translate({x} 792) rotate({a})', (el(0, -h*.74+w, 27*k, 27*k, 'none', NN, 7) if rond_ else '')+b)
    dalle = lambda x, w, h, a: g(f'translate({x} 792) rotate({a})', p(f'M{-w} 20V{-h+w}A{w} {w} 0 0 1 {w} {-h+w}V20Z', NN)+p(f'M{-w} 0V{-h+w}A{w} {w} 0 0 1 {w} {-h+w}L{w-3} {-h+w}A{w-3} {w-3} 0 0 0 {-w+3} {-h+w}V0Z', L)+R(-3, -h+18, 6, 30, '#33101a')+R(-12, -h+26, 24, 5, '#33101a'))
    s += sym(''.join(R(-200+i*17, 706-6*(i % 5 == 0), 4, 80, NN)+pg((-202+i*17, 708), (-198+i*17, 694), (-194+i*17, 708), c=NN) for i in range(33))+R(-200, 722, 560, 4, NN)+R(-200, 742, 560, 4, NN))
    s += croix_(376, 168, 1.1, 3, 1)+croix_(282, 116, .85, -7)+croix_(150, 190, 1.2, -3)+croix_(48, 128, .9, 6)+croix_(706, 142, 1., -4)+croix_(812, 188, 1.15, 4, 1)+croix_(938, 118, .85, -6)+croix_(1040, 168, 1.1, 3)
    s += dalle(330, 24, 88, 5)+dalle(100, 27, 96, -5)+dalle(756, 25, 92, 4)+dalle(890, 28, 102, -4)+dalle(1000, 24, 84, 7)+dalle(216, 22, 74, 8)
    return s+''.join(tr('M'+'L'.join(f'{a} {b}' for a, b in P), NN, w) for P, w in (([(986, 800), (976, 640), (1004, 520), (992, 430)], 15), ([(980, 640), (930, 570), (920, 500)], 8), ([(1002, 530), (1050, 470), (1056, 410)], 8), ([(930, 572), (884, 552), (862, 510)], 5), ([(996, 470), (962, 430)], 4), ([(1036, 488), (1084, 480)], 4)))
def cimetiere(t): return _tombes()+(''.join(g(f'translate({x} 794) scale({e})', assassin(k, t*.4, .18, 0, 0)) for k, x, e, *_ in EUX) if t < 70.1 else '')
def nuit3(t):
    v = Vol(t); haut, bas = foule_nuit(v, t); return allee(t)+haut+paris29(t)+sol3(v, t)+bas
def lui29(t):
    d, y, k = pas29(t); m = rampe(69.3, 69.7, t)*(1-rampe(71.4, 71.75, t)); v = Vol(t); om = ombre3(v, t, d); return om+pas_dos(540, y, 330*k, MA.JOINT+d/(2*41*330/138), m, t, lum=teinte('#7a2326', '#d98a78', rampe(69.0, 70.5, t)), dl=2.4)


# ------------------------------------------------------------ 30 : derrière lui. Ses deux mains lèvent le flacon devant la lune, il le renverse, le rouge le couvre
YL, HL = 1050, 480
R30 = .152                                                                       # le flacon : 100 de rayon chez `flacon`, 15 au repère du corps
VERSE = 72.96                                                                    # le parfum passe le goulot
def geste30(t):
    """→ (levée 0 à 1, bascule en radians, ce qui reste dedans). Un seul geste : le flacon se renverse pendant qu'il finit de monter. Puis plus rien ne redescend : il reste les bras levés."""
    return douce(71.80, 72.95, t), 2.62*douce(72.25, 73.35, t), .74*(1-rampe(VERSE, 74.6, t))
def bras30(l, yc, q, c):
    """Ses deux bras, dans l'espace (x, y, z vers la lune) : il lève les mains devant lui, donc les coudes restent près du corps, en arrière, puis montent. On voit d'abord les épaules bouger, puis les avant-bras sortir de chaque côté de la tête."""
    s = ''
    for b0, sg in zip(q['bras'], (-1, 1)):
        E = np.array([sg*mix(12.5, 13.6, l), mix(-103, -106.5, l), 0.]); u = min(1, l/.30); v = max(0, (l-.30)/.70); m0 = np.array([*b0['main'], 2.])
        X = mix(m0, np.array([sg*mix(11, 13.4, v), yc+9.5, mix(20, 7, v)+6*S(PI*v)]), u*u*(3-2*u))      # dès qu'il l'a pris, ses mains ne quittent plus le flacon
        d = X-E; r_ = float(np.linalg.norm(d)); A_, B_ = 24., 28.; r_ = min(r_, A_+B_-.02); n = d/np.linalg.norm(d); X = E+n*r_; co = (A_*A_-B_*B_+r_*r_)/(2*r_); h = math.sqrt(max(0, A_*A_-co*co))
        w_ = rampe(0, .40, v); w2 = rampe(.40, 1, v); pole = np.array([sg*mix(mix(.12, .25, w_), 1., w2), mix(mix(.7, 1., w_), .15, w2), mix(-1.*(1-w_), .45, w2)]); pole -= n*(pole@n); pole /= np.linalg.norm(pole); K = E+n*co+pole*h; W = mix(K, X, .76)
        o = rampe(0, .30, l); E, K, W, X = (mix(np.array(b0[n_]), P[:2], o) for n_, P in (('epaule', E), ('coude', K), ('poignet', W), ('main', X)))      # à l'arrêt, exactement les bras de la marche
        gr = rampe(.02, .28, l); pe = 1-rampe(.20, .42, l)
        if pe > 0:                                                             # la manche de la marche ; elle s'efface dans celle du geste, noire comme elle
            an = lambda A, B: math.atan2(B[0]-A[0], B[1]-A[1]); a1, a2 = an(E, K), an(K, X); n = lambda th, h: np.array([h*pe*C(th), -h*pe*S(th)]); z = ((E, a1, 6), (K, (a1+a2)/2, 5), (W, a2, 5.4)); R_ = [P+n(th, h) for P, th, h in z]+[P-n(th, h) for P, th, h in z[::-1]]
            s += p(poly(lissage([(*P, 1) if i_ in (2, 3) else tuple(P) for i_, P in enumerate(R_)], 8)), c)+tr(f'M{W[0]:.2f} {W[1]:.2f}L{X[0]:.2f} {X[1]:.2f}', c, 6*pe)
        if gr > 0:
            for (P, a), (Q, b) in (((E, 6.6), (K, 5.4)), ((K, 5.4), (W, 4.7)), ((mix(K, X, .70), 5.3), (W, 5.3)), ((W, 3.3), (X, 3.5))): s += p(poly(coque((P[0], P[1], a*gr), (Q[0], Q[1], b*gr))), c)
    return s
def coque(*R):
    """Le contour qui enveloppe des ronds ou des ellipses (x, y, rx[, ry])."""
    import cv2
    th = np.linspace(0, 2*PI, 40, endpoint=False); P = np.concatenate([np.c_[o[0]+o[2]*np.cos(th), o[1]+(o[3] if len(o) > 3 else o[2])*np.sin(th)] for o in R]).astype(np.float32); return cv2.convexHull(P)[:, 0].astype(float)
def anneau30(d, r_, a):
    """Un cercle du col, à la distance d du centre du flacon : vu sous l'angle a, plus grand quand il vient vers nous."""
    f = 1/(1-d*S(a)/640); return 0, -d*C(a)*f, r_*f, max(.6, r_*f*abs(S(a)))
def goulot30(a): x, y, rx, ry = anneau30(136, 17, a); return y+ry*.8                                        # d'où le parfum sort : le bas de l'ouverture
def flacon30(a, plein, t):
    """Le même flacon rond, en volume. Il bascule entre ses paumes, vers nous : le col s'avance, grossit, puis passe dessous. Le liquide, lui, reste à plat et descend dans le col. a : 0 debout … PI renversé."""
    v, li = '#6b2022', IVO; so = teinte(v, NN, .40); y = 84-160*plein; q = 2.0*S(2.4*t)+7*S(PI*rampe(72.25, 73.45, t))*S(9*t); G = lambda d, r_: anneau30(d, r_, a)
    s = p(rond(0, 0, 93), so)+clip(rond(0, 0, 93), p(rond(10, -4, 88), v)+(p(f'M-110 {y+q:.1f}L110 {y-q:.1f}V120H-110Z', teinte(CV, CN, .30))+p(f'M20 {y:.1f}L110 {y-q:.1f}V120H-30Q50 60 20 {y:.1f}Z', CV)+g(f'rotate({-q*.5:.2f} 0 {y:.1f})', el(0, y, math.sqrt(max(1, 86*86-min(85.9, abs(y))**2)), 7, '#e4606a')) if plein > .004 else ''))
    s += p('M44 82Q80 48 82 0Q80 -58 30 -86A93 93 0 0 1 44 82Z', li, op=.92)+p('M-76 -22Q-82 22 -52 56Q-70 18 -66 -20Z', teinte(v, li, .34))
    col = (G(84, 27), G(100, 20.5), G(122, 19)); s += p(poly(coque(*col[:2])), so)+p(poly(coque(*col[1:])), so)
    s += p(poly(coque(G(86, 21), G(100, 15.5))), v)+p(poly(coque(G(100, 15.5), G(122, 14.5))), v)
    f_ = rampe(1.45, 1.85, a)*(1 if plein > .02 else max(0, plein/.02))
    if f_ > .01: s += p(poly(coque(G(82, 19), G(100, 13.5))), CV, op=f_)+p(poly(coque(G(100, 13.5), G(122, 12.5))), CV, op=f_)
    (_, y0, r0, _), (_, y1, r1, _) = col[0], col[2]; s += pg((r0*.70, y0), (r0*.94, y0), (r1*.94, y1), (r1*.62, y1), c=li, op=.85*min(1, abs(C(a))*2))
    lv = (G(124, 30), G(136, 30)); s += p(poly(coque(*lv)), teinte(so, li, .16)); x, y2, rx, ry = lv[1]; s += el(0, y2, rx, ry, teinte(v, li, .42)); x, y3, rx, ry = G(136, 21); return s+el(0, y3, rx, ry, teinte(NN, CV, f_))
def lui30(t):
    d, y, k = pas29(t); e = 330*k/HL; A = Vol(t); l, b, pl = geste30(t); yc = mix(-80, -166, l)+.5*S(1.7*t)*l; E_ = HL/138
    m = 1-rampe(71.4, 71.75, t); cyc = MA.JOINT+d/(2*41*330/138); po = rampe(71.8, 72.7, t)      # le même homme que `lui29`, jambes comprises : rien ne change de dessin quand il s'arrête
    def F(c):
        ja, (dx, dy, ba, ep, bal) = MA.de_dos(cyc, m, c, .84); q = MA.squelette(MA.JOINT, pose=1, face=1)
        for i, b_ in enumerate(q['bras']): u = bal*(1 if i else -1)*m; b_['main'] = (b_['main'][0], b_['main'][1]+2.5*u); b_['poignet'] = (b_['poignet'][0], b_['poignet'][1]+2*u)
        return ja+g(f'translate({dx:.2f} {dy:.2f}) rotate({ep*.6:.2f} 0 -90)', homme({**q, 'bras': [], 'tete': mix(9*S(.9*t), -3+4*S(.9*t), po)}, c)+bras30(l, yc, q, c))
    T = lambda q, dx=0, dy=0: g(f'translate({540+dx:.2f} {YL+dy:.2f}) scale({E_*(1+.006*po*S(1.7*t)):.5f})', q); fl = T(g(f'translate(0 {yc:.2f}) scale({R30})', flacon30(b, pl, t))) if l > .02 else ''
    s = fl+T(drape30(t, False))+T(F(teinte('#d98a78', '#f0a58c', l)), -mix(2.4/e, 2., po), -mix(1.44/e, 0, po))+T(F(NN))+T(drape30(t))+T(filet30(t, yc+R30*goulot30(b)))
    return ombre3(A, t, d)+g(f'translate(540 {y:.2f}) scale({e:.4f}) translate(-540 {-YL})', s)
# Le parfum sur lui : une nappe liquide sur le crâne et les épaules ; de là, elle se défait en filets et en fils, qui coulent droit, par leur poids.
DRAPE = ((-139.2, 1.2), (-138, 4.6), (-134.5, 7.8), (-128, 9.7), (-121, 10.6), (-114, 13.4), (-108, 17.6), (-102.5, 20.8), (-94, 22.4), (-75, 23.8), (-50, 25.2), (-25, 26.8), (6, 28.5))      # hauteur, demi-largeur, au repère du corps
YD = np.concatenate([np.linspace(-139.2, -104, 26), np.linspace(-101, 6, 30)])
WD = np.interp(YD, *zip(*DRAPE)); WD = np.convolve(np.pad(WD, 2, mode='edge'), [.1, .22, .36, .22, .1], 'valid'); WD[0] = 1.2
def _filets():
    """(place, épaisseur, phase, retard, jusqu'où la nappe le tient, couche) : quelques gros filets, beaucoup de fils. Couche 0 : derrière lui."""
    r = random.Random(23); L = []
    for c, n in ((0, 34), (1, 44)):
        for k in range(n):
            u = -1+2*(k+.5+r.uniform(-.42, .42))/n; g_ = r.random(); L.append((max(-.99, min(.99, u)), (r.uniform(.62, .98) if g_ > .74 else r.uniform(.26, .46) if g_ > .40 else r.uniform(.11, .20)), r.uniform(0, 6.3), r.uniform(0, .34)*(1 if g_ < .74 else .5), r.uniform(-104, -88) if g_ < .74 else r.uniform(-92, -70), c))
    return L
FILETS = _filets()
def brin30(u, t):
    """Une ligne de l'étoffe, u de -1 à 1. Collée sur la tête ; sous les épaules, elle ondule un peu, de plus en plus vers le bas."""
    b = np.clip((YD+104)/110, 0, 1); a = math.asin(max(-1, min(1, u)))/(PI/2); f = mix(u, .45*u+.55*a, .5)
    return f*WD+b*(1.5*np.sin(5.5*u+1.0)*b+1.25*np.sin(3.2*b-2.1*t+3.5*u)+.6*np.sin(6*b-3.3*t+8*u))*(1-.45*abs(u))
def chute30(u, t):
    """Jusqu'où ce brin est tombé : il colle à la tête, lent ; passé l'épaule, il est libre et accélère."""
    w = max(0, t-73.04-.15*abs(u)**1.7); return -139.2+62*w+20*w*w+62*w**3
_G30 = sorted((u, y, d) for u, w, f, d, y, k in FILETS if w > .6 and k == 1)
LANGUES = ((-.56, .30, 3.2), (.10, .27, 6.5), (.70, .24, 4.4))      # le bord mouillé : trois avancées larges et rondes, jamais deux pareilles
def bord30(u, t):
    """Le bord de la nappe. Il avance sur la tête en rondeurs ; arrivé aux épaules, il s'arrête, s'étire vers les gros filets et remonte entre eux."""
    G = [(-1, -84, .2)]+_G30+[(1, -86, .2)]; i = max(1, next((k for k, (a, *_) in enumerate(G) if a >= u), len(G)-1)); (a, ya, _), (b, yb, _) = G[i-1], G[i]; v = max(0, min(1, (u-a)/max(1e-6, b-a)))
    fin = mix(ya, yb, v)-(4+34*min(.5, b-a))*S(PI*v)**.55*rampe(73.42, 73.85, t)+1.6*S(1.7*t+7*u); y = chute30(u, t)+min(1, max(0, t-73.10)/.35)*sum(h*math.exp(-((u-c)/l)**2) for c, l, h in LANGUES)-3
    k = 6.; return max(-138.9, -k*math.log(math.exp(-(y+100)/k)+math.exp(-(fin+100)/k))-100)      # l'un devient l'autre sans cassure
def nappe30(t, c, op, bord=False):
    U = np.linspace(-1, 1, 121); B = [bord30(u, t) for u in U]; X = [brin30(u, t) for u in U]; bas = np.array([(float(np.interp(y, YD, x)), y) for x, y in zip(X, B)]); Q = []
    for k in (0, -1): y = np.minimum(YD, B[k]); Q.append(np.c_[np.interp(y, YD, X[k]), y])
    s = p(poly(np.r_[Q[0], bas, Q[1][::-1]]), c, op=op)
    if bord and t < 73.95:                                                     # le bourrelet brillant du liquide qui avance
        e = .75*(1-rampe(73.6, 73.95, t))*np.sin(np.linspace(0, PI, 121))**.5; s += p(poly(np.r_[bas+np.c_[0*e, .15*e], (bas-np.c_[0*e, 1.7*e])[::-1]]), '#ff8f88', op=.85)
    return s
def filets30(t, couche):
    s = h = ''; mince = 1-.28*rampe(75.0, 77.0, t)
    for i, (u, w, f, d, y0, k) in enumerate(FILETS):
        if k != couche: continue
        y1 = min(6., chute30(u, t-.45*d)+(15 if w > .6 else 2)*rampe(73.40, 73.60, t)); y0 = max(-106, min(y0-(5 if couche else 12), bord30(u, t)-7 if t < 74.1 else 9))      # il naît du bord de la nappe, aux épaules
        if y1 < y0+3: continue
        y = np.linspace(y0, y1, 46); b = np.clip((y+104)/110, 0, 1); x = np.interp(y, YD, brin30(u, t))+b*(2.3*np.sin(3.6*b+f-1.2*t)+.8*np.sin(8*b+2*f-2.2*t))      # il ondule ; deux voisins se rejoignent, se quittent
        e = w*mince*(1-.30*b)*(1+.30*np.sin(.11*y-6*t+f)*b)*(1.5-.62*np.clip((y-y0)/40, 0, 1))      # des renflements descendent le long du fil : il coule
        e = e*np.minimum(1, .1+(y-y0)/16)*(np.clip((y1-y)/16, .02, 1)**.6 if y1 < 5.9 else 1)      # le bout s'effile : un fil, pas une goutte
        c = ('#e4404a', CV, '#ee5f66', CV, '#c21c2a')[i % 5] if couche else ('#c21c2a', CA, CV)[i % 3]; s += p(poly(np.r_[np.c_[x-e, y], np.c_[x+e, y][::-1]]), c, op=.95 if couche else .80)
        if w > .6: h += p(poly(np.r_[np.c_[x-e*.60, y], np.c_[x-e*.18, y][::-1]]), '#ffb4aa', op=.55 if couche else .30)      # le reflet de la lune, sur le bord
    return s+h
def drape30(t, devant=True):
    if t <= 73.02: return ''
    if not devant: return filets30(t, 0)+nappe30(t, '#c21c2a', 1.)
    s = nappe30(t, '#e4404a', .58, True)
    for a, b, na, nb in ((-.62, -.50, -131, -92), (-.20, -.13, -120, -84), (.30, .36, -128, -96), (.66, .71, -112, -88)):      # la nappe brille : quelques reflets courts, qui glissent
        y1 = min(nb+3*S(1.9*t+a*9), bord30(a, t)-5); y = np.linspace(na, max(na+.1, y1), 20)
        if y1 > na+5: v = np.sin(np.linspace(0, PI, 20))**.8; X, Z = (np.interp(y, YD, brin30(q, t)) for q in (a, b)); s += p(poly(np.r_[np.c_[X, y], np.c_[X+(Z-X)*v, y][::-1]]), '#ffc2b8', op=.62)
    return s+filets30(t, 1)
def filet30(t, y0):
    """Du goulot au crâne : un filet lisse, plus fin à mesure qu'il tombe, qui s'étale là où il touche. Le flacon vidé, il maigrit, se détache et rejoint la tête."""
    if t < VERSE or t > 75.3: return ''
    w = max(0, t-74.95); a = y0+260*w*w; b = min(-137.6, y0+30*(t-VERSE)+420*(t-VERSE)**2)
    if b-a < .5: return ''
    y = np.linspace(a, b, 30); v = (y-y0)/(-137.6-y0); po = rampe(VERSE, VERSE+.15, t)*(1-.80*rampe(74.1, 74.95, t)); e = (2.5-1.0*np.sqrt(np.clip(v, 0, 1)))*po*(1+.10*np.sin(1.1*y-16*t))
    e = e+(3.2*po*np.clip((v-.80)/.20, 0, 1)**2 if b > -137.7 else 0); e = e*(1 if b > -137.7 else np.clip((b-y)/2.5+.08, 0, 1)**.5)*(np.clip((y-a)/2+.05, 0, 1)**.5 if w > 0 else 1); x = .30*np.sin(.8*y-10*t)*v
    return p(poly(np.r_[np.c_[x-e, y], np.c_[x+e, y][::-1]]), CV)+p(poly(np.r_[np.c_[x-e*.62, y], np.c_[x-e*.20, y][::-1]]), '#ffb4aa', op=.7)


# ------------------------------------------------------------ 31 à 32 : parmi les croix, certaines ombres étaient des hommes
def assassin(k, t, L=1., yeux=1., arme=1., c=NN, dosb=False):
    """Grand, maigre, en loques. (0, 0) : les pieds ; 300 de haut. k : le personnage. De face, on ne voit que ses yeux ; dosb : de dos."""
    lu = teinte(NN, '#c4553f', L); b = 2.5*S(1.3*t+k*2); h = [0, 14, -22, 6, -8][k % 5]; s = ''
    he = [(-88, 6), (-74, -16), (-62, 10), (-46, -12), (-30, 12), (-12, -8), (4, 14), (22, -10), (38, 12), (54, -14), (68, 8), (86, -10), (94, 6)]
    C_ = [(-20, -238+h), (-46, -226+h), (-62, -196+h), (-66, -130), (-78, -60)]+[(x, y, 1) for x, y in he]+[(80, -60), (66, -130), (60, -196+h), (46, -226+h), (20, -238+h)]; d = forme(C_, 6)
    if k % 5 in (0, 3): T = forme([(-26, -222+h), (-33, -254+h), (-24, -288+h), (4+6*(k % 2), -312+h, 1), (25, -286+h), (33, -252+h), (26, -222+h), (0, -212+h)]); V = forme([(-17, -230+h), (-20, -254+h), (0, -282+h), (20, -254+h), (17, -230+h), (0, -222+h)])      # capuche
    elif k % 5 == 1: T = forme([(-20, -224+h), (-23, -258+h), (-60, -262+h), (-66, -270+h, 1), (-26, -278+h), (-22, -314+h), (4, -320+h), (24, -308+h), (27, -276+h), (62, -262+h, 1), (54, -254+h), (23, -256+h), (20, -224+h), (0, -214+h)]); V = ''      # grand chapeau crevé
    elif k % 5 == 2: T = forme([(-19, -224+h), (-25, -250+h), (-34, -262+h, 1), (-22, -272+h), (-28, -290+h, 1), (-10, -286+h), (-4, -300+h, 1), (6, -286+h), (24, -294+h, 1), (20, -272+h), (33, -266+h, 1), (24, -248+h), (19, -224+h), (0, -214+h)]); V = ''      # cheveux en broussaille
    else: T = forme([(-20, -222+h), (-24, -262+h), (-14, -286+h), (0, -290+h), (14, -286+h), (24, -262+h), (20, -222+h), (0, -212+h)])+forme([(-28, -262+h), (-22, -296+h), (0, -302+h), (24, -290+h), (28, -262+h), (0, -270+h)]); V = ''      # bonnet
    corps = lambda col: p(d, col)+p(T, col)
    s += g('translate(-4 -3)', corps(lu))+g('translate(4 -3)', corps(teinte(NN, lu, .55)))+corps(c)
    if not dosb:
        s += p(V, '#050102') if V else ''; o = yeux*(1-.95*(1 if (t*.37+k*.23) % 1 < .035 else 0))
        if o > .03: s += ''.join(lueur(sg*8.5, -250+h, 20, .6*o)+p(f'M{sg*3.5} {-249+h}Q{sg*8} {-254.5+h-1.5*o:.1f} {sg*14.5} {-255+h}Q{sg*10} {-247+h+1.0*o:.1f} {sg*3.5} {-249+h}Z', IVO, op=o) for sg in (-1, 1))
        s += ''.join(tr(f'M{x} {-196+h}Q{x+6*(-1 if x < 0 else 1)} -110 {x*1.5:.0f} -30', '#2a0b10', 4) for x in (-30, 6, 34))
    s0 = s; s = ''
    if arme > .02:
        a = mix(-20, 0, arme); u = 1 if k % 2 else -1; hx, hy = u*(60+34*arme), -140+h-26*arme; ar = tr(f'M{u*46} {-210+h}L{u*66} {-160+h}L{hx:.1f} {hy:.1f}', c, 20)+el(hx, hy, 11, 10, '#a8584b' if L > .3 else c)
        s += g('translate(-3 -3)', tr(f'M{u*46} {-210+h}L{u*66} {-160+h}L{hx:.1f} {hy:.1f}', lu, 20))+ar
        if k % 3 == 0: s += pg((hx-3, hy-8), (hx+7, hy-8), (hx+9+u*4, hy-66), (hx+2+u*6, hy-84), c=teinte(NN, IVO, L))+pg((hx+3, hy-8), (hx+7, hy-8), (hx+9+u*4, hy-66), (hx+5+u*5, hy-74), c=teinte(NN, RV, L))+R(hx-9, hy-11, 20, 6, lu)
        elif k % 3 == 1: s += pg((hx-6, hy+26), (hx+6, hy+26), (hx+15, hy-88), (hx-11, hy-92), c='#3a0f14')+pg((hx-6, hy+26), (hx-3, hy+26), (hx-6, hy-92), (hx-11, hy-92), c=lu)+''.join(pg((hx-12+q_*8, hy-66-q_*8), (hx-22+q_*22, hy-74-q_*4), (hx-10+q_*8, hy-74-q_*6), c=RV) for q_ in (0, 2))
        else: s += p(f'M{hx-4} {hy+14}L{hx+4} {hy+14}L{hx+4} {hy-26}Q{hx+u*56} {hy-40} {hx+u*50} {hy-92}Q{hx+u*34} {hy-54} {hx-4} {hy-38}Z', teinte(NN, IVO, L))+R(hx-5, hy-12, 10, 34, '#3a0f14')
    return s0+groupe(s, rampe(.02, .30, arme))
def griffe(x, y, k, r, c, lu):
    """Une main maigre qui se tend, les doigts écartés."""
    d = 'M-13 900L-11 40Q-15 14 -24 -4Q-36 -26 -46 -34Q-42 -44 -31 -34Q-20 -24 -13 -14Q-20 -50 -30 -80Q-25 -90 -18 -78Q-10 -54 -5 -28Q-5 -66 -8 -100Q-1 -110 3 -98Q6 -66 6 -30Q14 -62 24 -88Q32 -92 32 -80Q24 -48 16 -16Q28 -34 42 -46Q51 -46 46 -36Q32 -12 18 14L13 40L15 900Z'
    return g(f'translate({x:.1f} {y:.1f}) rotate({r:.1f}) scale({k:.3f})', g('translate(-3 -2)', p(d, lu))+p(d, c))
EUX = [(0, 324, .60, 73.6, 170, 30, 3.25, -8), (1, 846, .62, 73.8, 920, 34, 3.2, 6), (3, 190, .58, 74.0, 10, 110, 3.6, -5), (2, 960, .58, 74.15, 1080, 116, 3.6, 7), (4, 72, .56, 74.6, 330, -24, 2.85, 4), (6, 744, .56, 74.75, 762, -20, 2.85, -4)]      # qui, x entre les croix, taille, quand les yeux s'ouvrent, x d'arrivée, y, taille d'arrivée, balancement
def premiers(t):
    """Au premier plan, d'autres se lèvent, de dos, énormes, et ferment la vue."""
    s = ''; fermes = []; se = rampe(76.7, 78.3, t)
    for j, (k, x, x1, e, t0, y1) in enumerate(((1, -20, 210, 3.3, 75.2, 1840), (3, 1110, 880, 3.4, 75.6, 1870), (2, 250, 400, 2.7, 76.5, 1790), (0, 850, 690, 2.8, 76.7, 1810), (4, 540, 540, 3.6, 77.1, 1870))):
        a = sort(t0, t0+1.25, t)
        if a > .01:
            q = g(f'translate({mix(x, x1, se)+8*S(1.9*t+j):.1f} {y1+1000*(1-a)-120*se:.1f}) scale({e*(1+.22*se):.4f})', assassin(k, t, .85, 0, 0, NN, True))
            fermes.append(q) if j == 4 else None; s += q if j != 4 else ''
    for j, (x, y, k_, r, t0) in enumerate(((150, 560, 1.5, 34, 76.55), (930, 520, 1.6, -36, 76.7), (320, 420, 1.35, 20, 76.95), (770, 440, 1.4, -18, 77.1), (60, 800, 1.7, 52, 77.2), (1020, 790, 1.7, -54, 77.3))):
        a = sort(t0, t0+.75, t); s += griffe(mix(x-math.copysign(260, 540-x), x+(540-x)*.42*se, a), y+520*(1-a)+(660-y)*.35*se, k_, r+6*S(6*t+j), NN, '#a8483c') if a > .01 else ''
    return s+(pres(zoom(1, 7.5, _f(77.55, 78.75, t)), fermes[0], 540, 1180) if fermes else '')      # le dernier s'avance : c'est son dos qui ferme l'image, pas un voile noir
def rodeurs(t):
    """Ils étaient là, immobiles entre les croix. Les yeux s'ouvrent ; puis ils viennent, sans hâte."""
    s = ''; z = bord29(t); se = rampe(76.3, 77.9, t); _, yl, kl = pas29(t); L_ = []
    for k, xb, e, t0, x1, dy, e1, bal in EUX:
        o = rampe(t0, t0+.3, t); u = douce(t0+.4, t0+2.5, t); c = -1 if xb < 540 else 1; x0, y0 = 540+(xb-540)*z, 523+271*z; pas = 4*u*(1-u); x = mix(mix(x0, x1, u), mix(x1, 540, .45), se); y = mix(y0, yl+dy, u)+16*se-7*abs(S(3.4*t+k))*min(1, 2*pas); L_.append((y, g(f'translate({x:.1f} {y:.1f}) rotate({bal*.45*S(2.4*t+k)*min(1, 2*pas)-c*3*se:.2f}) scale({mix(mix(e*z, e1, u), e1*1.12, se):.4f})', assassin(k, t*.4+.6*max(0, t-70.1), mix(.18, .95, u), o, rampe(t0+1.1, t0+1.9, t)))))
    return sorted(L_)
def scene_innocents(t):
    """28 à 32 : un seul lieu, une seule caméra."""
    s = nuit3(t)
    if t < 70.1: return s+lui29(t)
    fi = 1-rampe(77.3, 78.2, t); y = pas29(t)[1]; Ro = rodeurs(t) if t >= 70.1 else []; s += ''.join(q for a, q in Ro if a <= y)+(lui29(t) if t < 71.45 else lui30(t))+''.join(q for a, q in Ro if a > y)
    if t > 76.6 and fi > 0: P = spline([(540, 850), (590, 760), (500, 640), (580, 510), (520, 380), (610, 200), (560, 20), (620, -120)], 90); s += fum(pousse(P, rampe(77.3, 78.3, t)*.98, rampe(76.6, 77.4, t)), 56*fi+8, t, gr=11, op=.95)      # le rouge file entre eux
    s += premiers(t) if t > 75 else ''
    return s+(R(0, 0, 1080, 1360, NN) if t > 78.40 else '')


# ------------------------------------------------------------ 33 : fiers. Le noir, c'était eux ; on recule : ils sont debout, épaule contre épaule, devant la lune du 34
FIERS = ((4, -186, 2.32, 1500), (1, 214, 2.44, 1470), (3, -384, 2.50, 1540), (2, 420, 2.36, 1540), (0, 4, 2.62, 1560))
def fiers(t):
    if t > 83.6: return ''
    z = 1+8.5*(1-_f(78.45, 79.55, t))**3.2; h = douce(78.7, 79.7, t); s = ''
    for n, (k, dx, e, y) in enumerate(FIERS):
        sg = -1 if dx < 0 else 1; a = 80.15+.32*((4-n) % 5)*.5; q = _f(a, a+2.7, t); q = q*q*(1.6-.6*q); m = min(1, 6*q); x = 540+dx+sg*980*q; s += g(f'translate({x:.1f} {y+44*(1-h)-9*abs(S(3.6*t+k))*m:.1f}) rotate({sg*5*(1-h)+1.4*S(3.6*t+k)*m:.2f}) scale({e:.3f} {e*mix(.95, 1.02, h):.3f})', assassin(k, t, .9, rampe(78.9, 79.3, t), 0))
    P = spline([(548, 900), (590, 760), (500, 640), (600, 480), (520, 330), (620, 170), (560, 20), (640, -140)], 120)
    f = fum(pousse(P, _f(78.9, 80.15, t)*.99, 1), np.linspace(26, 44, 120), t, gr=6, a=9, op=.9) if t < 80.15 else ''
    return (pres(z, f+s, 540, 1190) if z > 1.0005 else f+s)+(R(0, 0, 1080, 1360, NN, op=1-rampe(78.45, 78.62, t)) if t < 78.62 else '')


# ------------------------------------------------------------ 34 : on lève les yeux ; la phrase est dans la lune
@lru_cache(4)
def _fonte():
    from fontTools.ttLib import TTFont; import os
    return TTFont(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'EBGaramond.ttf'))
@lru_cache(200)
def mot(txt, taille):
    from fontTools.pens.svgPathPen import SVGPathPen; F = _fonte(); G_ = F.getGlyphSet(); cm = F.getBestCmap(); k = taille/F['head'].unitsPerEm; x = 0; s = ''
    for ch in txt: n = cm[ord(ch)]; pen = SVGPathPen(G_); G_[n].draw(pen); s += f'<path transform="translate({x*k:.2f} 0) scale({k:.5f} {-k:.5f})" d="{pen.getCommands()}"/>'; x += F['hmtx'][n][0]
    return s, x*k
LIGNES = [('« Pour la première fois,', 80.32, 82, 442), ('ils avaient fait', 81.44, 82, 548), ('quelque chose', 82.24, 82, 654), ('par amour. »', 82.86, 116, 784)]
RLU = 440
def lune(x, y, r, c, c2): return el(x, y, r*1.13, r*1.13, teinte('#2a0b10', c, .18))+el(x, y, r, r, c)+''.join(el(x+a*r, y+b*r, d*r, d*r*.92, c2, op=.55)+el(x+a*r+d*r*.12, y+b*r+d*r*.10, d*r*.80, d*r*.74, c, op=.45) for a, b, d in ((-.62, -.52, .13), (.56, -.66, .10), (.76, -.10, .15), (-.80, .10, .09), (-.50, .70, .16), (.42, .76, .11), (.10, -.84, .08), (.68, .46, .07)))
def corbeau(x, y, k, t, i):
    b = 5*S(1.3*t+i*2); return g(f'translate({x} {y}) scale({k if i % 2 else -k} {k})', p(forme([(-42, -8), (-20, -24), (4, -36), (16, -46), (30, -44), (46, -34, 1), (30, -32), (24, -20), (10, -8), (-10, -4), (-54, 6, 1)]), NN)+g(f'rotate({b:.1f} 20 -36)', el(24, -40, 11, 9, NN)+el(27, -42, 1.8, 1.8, IVO))+tr('M2 -6V2M10 -8V2', NN, 3))
def ciel34(t, x=540, y=590, r=RLU):
    """La nuit au-dessus du charnier : la lune énorme, des nuages qui filent, le faîte du toit, des croix, des corbeaux, un arbre mort."""
    s = R(-20, -900, 1120, 2400, '#1c070d')+dep(0, 0, etoiles(t, 1000, 60))+lueur(540, 1190, 760, .75, ry=330)+lune(x, y, r, CREME, PEAU)
    return s
def toit34(t, d=0, arbre=True):
    s = p('M-20 1500V1150L60 1138L540 1112L1020 1138L1100 1150V1500Z', NN)+''.join(p(f'M{-20+i*40} {1150-38*(1-abs(-20+i*40-540)/560):.1f}q20 -16 40 0v14h-40Z', '#3a0f14') for i in range(28))+''.join(tr(f'M{i*60} {1170-30*(1-abs(i*60-540)/560):.0f}L{i*60+(i*60-540)*.3:.0f} 1500', '#1f090e', 4) for i in range(19))
    for X, h, k in ((150, 150, 1), (930, 170, 1.1)): Y = 1132; s += R(X-6*k, Y-h, 12*k, h+14, NN)+R(X-38*k, Y-h*.76, 76*k, 11*k, NN)
    s += R(236, 1040, 46, 100, NN)+R(230, 1032, 58, 12, NN)+corbeau(430, 1112, 1.05, t, 1)+corbeau(700, 1118, .92, t, 2)+corbeau(258, 1030, .8, t, 4)
    if arbre: s += ''.join(tr('M'+'L'.join(f'{a} {b}' for a, b in P), NN, w) for P, w in (([(1096, 1200), (1070, 900), (1030, 700), (1046, 520)], 24), ([(1034, 716), (960, 610), (900, 590), (858, 540)], 12), ([(1062, 860), (970, 800), (900, 796)], 11), ([(930, 600), (918, 540), (936, 490)], 7), ([(1040, 600), (1000, 500), (1004, 420)], 9), ([(960, 800), (930, 850)], 6), ([(880, 566), (846, 580)], 5), ([(1002, 470), (964, 430)], 5)))
    return dep(0, d, s)
def phrase(t):
    """La phrase, toute simple, sur deux lignes ; elle arrive avec la voix."""
    s = ''; out = rampe(83.95, 84.35, t)
    for txt, a, y in (('« Pour la première fois, ils avaient fait', 80.25, 580), ('quelque chose par amour. »', 82.15, 656)): d, w = mot(txt, 48); u = rampe(a, a+.7, t)*(1-out); s += g(f'translate({540-w/2:.1f} {y})', f'<g fill="{NN}" fill-opacity="{u:.3f}">{d}</g>') if u > 0 else ''
    return s
def scene_phrase(t):
    return ciel34(t)+toit34(t, arbre=False)+fiers(t)+phrase(t)


# ------------------------------------------------------------ 35 : le flacon sur le mur, devant la lune. Une main ouverte, une main qui tient un couteau
def final(t):
    m = douce(84.05, 85.2, t); jo = rampe(86.75, 87.72, t); sor = douce(86.7, 87.65, t); r = mix(mix(RLU, 318, m), 282, jo); y = mix(mix(590, 470, m), 500, jo); c = teinte(CREME, IVO, max(m*.5, jo))
    s = R(-20, -20, 1120, 1400, teinte('#1c070d', BRI, jo))+groupe(etoiles(t, 1000, 60), 1-jo)+groupe(ciel(BRI, '#c05a47', 0)[len(R(-1200, -1600, 3500, 4600, BRI)):], jo)+el(540, y, r*1.13, r*1.13, teinte(teinte('#1c070d', c, .18), BRI, jo))+el(540, y, r, r, c)+groupe(lune(540, y, r, c, PEAU).split('/>', 2)[2], 1-jo)
    s += toit34(t, 520*m, False) if m < 1 else ''
    d = 760*(1-m)+980*sor; Y = 1040; s += dep(0, d, lueur(540, 880, 420, .5*(1-jo), 'lueurr')+p(cale([(-20, Y), (1100, Y), (1100, 2300), (-20, 2300)], 3, 77, 60), '#2a0b10')+R(-20, Y, 1120, 12, '#c4705c')+''.join(R(-60+i*182+(91 if j % 2 else 0), Y+24+j*82, 174, 72, ('#33101a', '#3a0f14', '#2f0d13')[(i+j) % 3]) for j in range(5) for i in range(8)))
    s += dep(0, d, el(556, Y+4, 176, 13, NN, op=.8)+p(f'M430 {Y+12}H690L760 {Y+40}H500Z', CV, op=.22)); u = rampe(84.7, 86.7, t); Q = np.linspace(0, 1, 170); so = _f(86.5, 87.35, t)
    for gr, sg, col, w in ((4, -1, ('#4a1a20', '#1c070b', '#2a0b10'), 40), (9, 1, ROUGE, 46)):      # deux voiles sortent du même flacon, un noir, un rouge ; ils se cherchent et s'enroulent : la haine, l'amour
        P = np.array([(540+sg*(1-v)**.3*min(1, v*7)*(150-60*v)*S(PI*3.0*v+.35*S(1.1*t))+18*S(5*v+t), Y-318-(Y-250)*v) for v in Q]); s += dep(0, d*.6, fum(pousse(P, .985*so, max(.985*so+.01, u)), np.linspace(8, w, 170), t, col, gr=gr, a=5, bouts=(.1, .1))) if u > .02 and so < .99 else ''
    s += dep(0, d, g(f'translate(540 {Y-160}) scale(1.5)', flacon(.05, t, '#6b2022', IVO, CV, bouchon=False)))
    return s


def acte3(t):
    if t < 58.0: return nuque(t)
    if t < 60.6: return place_haut(t)
    if t < 68.25: return place_libre(t)
    if t < 78.45: return scene_innocents(t)
    if t < 84.05: return scene_phrase(t)
    return final(t)+phrase(t)
