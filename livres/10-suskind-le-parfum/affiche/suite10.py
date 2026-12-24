"""Livre 10 · la grotte (15 à 18), les flacons (19), les champs et la ville (20 à 22), l'arrestation (23), la place encore (24 à 28)."""
from monde import *
from place import *
import film2 as F2
A2.champs = F2._ch


# ------------------------------------------------------------ 14 à 18 : une image, une seule échelle. Le sol, lui, les odeurs : tout avance ensemble
def zg(t): return zoom(1, 1.10, douce(33.2, 41.95, t))
def atelier(t):
    z0 = A2.zoom; A2.zoom = lambda a, b, k: 1.; F2.zoom = lambda a, b, k: 1.
    try: s = F1.boutique14(t) if t < 34.05 else F2.grotte(t)
    finally: A2.zoom = z0; F2.zoom = z0
    return pres(zg(t), s, A2.XF, A2.YF+60)


# ------------------------------------------------------------ 19 : un seul mur d'étagères. Chaque flacon porte sa lumière
GX, GY, K9 = 196, 226, .64
O9 = sorted(range(25), key=lambda i: (abs(i % 5-2)+abs(i//5-2), _al(4, i)))
def fiole9(a, t):
    """a : 0 éteint, 1 le soleil le traverse."""
    ve, li = teinte('#4a1418', '#c4604f', a), teinte('#7a2a28', '#f7dccf', a); V = 'M-20 -88Q-17 -102 -17 -118V-140H17V-118Q17 -102 20 -88A90 90 0 1 1 -20 -88Z'
    s = p(V, ve)+clip(V, el(-26, 18, 96, 96, teinte(ve, NN, .22))+el(20, -14, 70, 70, teinte(ve, li, .16))+el(34, -28, 34, 34, teinte(ve, li, .30)))
    return s+R(-28, -154, 56, 15, teinte(ve, li, .45))+R(8, -154, 20, 15, li)+p('M-14 -154L-17 -184Q0 -193 17 -184L14 -154Z', teinte(ve, NN, .35))+p('M4 -154L6 -189Q13 -188 17 -184L14 -154Z', li, op=.8)+clip(V, p('M52 -80A96 96 0 0 1 60 72A110 110 0 0 0 52 -80Z', li)+p('M8 -140H17V-104H8Z', li))
def flacons(t):
    zi = douce(44.7, 46.5, t); z = zoom(zg(41.95)*A2.RF/(90*K9), 1.02, douce(42.0, 43.9, t)); z = z*zoom(1, 17., zi); L = rampe(42.1, 43.2, t); cy = mix(A2.YF+60, 640, douce(42., 43.9, t)); b = ''
    for j in range(5):
        y = (j-2)*GY+92*K9; b += R(-1500, y-GY+14, 3000, GY-14, teinte(NN, '#3a0f14', L))+R(-1500, y-GY+14, 3000, 24, teinte(NN, '#240a0f', L))+R(-1500, y, 3000, 9, teinte(NN, '#b9553f', L))+R(-1500, y+9, 3000, 15, teinte(NN, '#4a1418', L))
        for i in range(-2, 7): b += R((i-1.5)*GX-2, y-GY+14, 4, GY-14, teinte(NN, '#2a0b10', L))
    b += R(-1500, 2*GY+92*K9+24, 3000, 900, teinte(NN, '#1c070b', L))+R(-1500, -3*GY+92*K9-500, 3000, 514, teinte(NN, '#1c070b', L))
    for r, i in enumerate(O9):
        x, y = (i % 5-2)*GX, (i//5-2)*GY
        if i == 12: continue
        a = rampe(43.0+.05*r, 43.4+.05*r, t); b += (anneaux(x+8, y-6, 118*K9*1.3, '#e2866c', 3, .10*a) if a > .02 else '')+el(x, y+93*K9, 70*K9, 6*K9, NN, op=.7*L)+groupe(g(f'translate({x} {y}) scale({K9})', fiole9(a, t)), L)
    f = el(0, 0, 90, 90, IVO)+p('M-20 -84Q-17 -102 -17 -118V-140H17V-118Q17 -102 20 -84Z', teinte(IVO, '#efc9b9', L))+R(-28, -154, 56, 15, teinte(IVO, '#f7dccf', L))+clip(rond(0, 0, 90), groupe(el(0, 0, 90, 90, '#dba691')+el(16, -10, 84, 84, IVO), L))
    b += el(0, 93*K9, 70*K9, 6*K9, NN, op=.7*L)
    if zi > 0: f += clip(rond(0, 0, 88), groupe(g(f'scale({1/(17.*1.02*K9):.5f}) translate(-540 -640)', R(-4000, -4000, 9000, 4560, CREME)+R(-4000, 560, 9000, 5000, '#5c1a1e')+champs(t)), rampe(44.75, 45.25, t)))
    b += g(f'scale({K9})', f); e = rampe(43.5, 44.6, t)
    if e > .02 and t < 45.5: b += fum(pousse(spline([(0, 30), (-34, -30), (34, -84), (-14, -150), (56, -236), (-40, -350), (46, -480), (0, -660)], 120), 0, e), np.linspace(14, 58, 120), t, gr=5, a=5, op=1-rampe(44.8, 45.4, t))
    return R(-20, -20, 1120, 1440, NN)+g(f'translate(540 {cy:.2f}) scale({z:.4f})', b)


# ------------------------------------------------------------ 20 à 22 : le champ, les jeunes filles, la ville : un lieu. La caméra s'élève au-dessus d'elles et va vers la ville
MV, ZV, YV = .016, 36., 1062
def cam20(t): return camera(t, [(44.5, -.25, 2.0, 560), (48.15, .15, 2.05, 560), (48.95, 5.0, 5.2, 560), (50.15, 21.4, 7.9, 560), (52.6, 21.9, 7.9, 560)])
FI = [(0, 2.57, 0, CV, '#f0777a', 0), (-1.28, 3.35, 1, CV, '#f0777a', 1), (1.28, 3.35, 0, '#6b2a22', '#8a3b30', 2), (-1.05, 5.76, 2, '#e0533f', '#f0897a', 3), (1.05, 5.76, 1, CA, CV, 4)]
_fi = F2._fi
@lru_cache(400)
def _touffe(i, n, c1, c2, c3, c4):
    r = random.Random(i*97+n); T_ = [(-1., .06), (-1.02, -.22), (-.78, -.42), (-.55, -.72), (-.10, -.92), (.30, -.80), (.70, -.52), (1.02, -.28), (.98, .06)]; s = p(forme([(a*100, b*72, *([1] if m in (0, 8) else [])) for m, (a, b) in enumerate(T_)], 4), c1)+p(forme([(a*70-6, b*52-10) for a, b in T_[1:-1]]+[(50, -20), (-50, -18)], 4), c2)
    for m in range(7): x, y, q = r.uniform(-74, 74), r.uniform(-60, -16), r.uniform(9, 14); s += el(round(x), round(y), round(q, 1), round(q*.86, 1), (c3, c4)[m % 2])+el(round(x), round(y-1), round(q*.3, 1), round(q*.26, 1), c1)
    return s
def champs(t):
    c = cam20(t); j = 1-rampe(48.35, 49.7, t); q = lambda d, n: teinte(teinte(n, d, j), BRI, 1.2*j*(1-j)); L = Lieu(c); hy = c.hy
    s = R(-20, -20, 1120, 1440, q(CREME, '#1c070a'))+cercles(540, 330, ((430, q('#f3dccf', '#240a0f')), (330, q('#f5e2d6', '#33101a')), (235, q(IVO, '#4a1418'))))+(groupe(A3.etoiles(t, 500, 70), 1-j) if j < 1 else '')
    s += p(f'M-3000 {hy+4}H-20Q180 {hy-70} 420 {hy-20}T1140 {hy-40}L4000 {hy+4}V{hy+60}H-3000Z', q(PEAU, '#240a0e'))+R(-20, hy, 1120, 1440, q('#5c1a1e', '#14060a'))
    L.pose(0, ZV, MV, lambda: dep(-540, -YV, A2.ville21(t, j)))
    for i in range(-22, 23):                                                       # les rangs : la terre entre deux lignes de fleurs
        x = i*.92; s += quad(c, [(x-.25, 0, c.z+.7), (x+.25, 0, c.z+.7), (x+.25, 0, ZV-.6), (x-.25, 0, ZV-.6)], q('#4a1016', '#1c070b'), pres=.6)
    c1, c2, c3, c4 = q('#7a2326', '#1c070b'), q('#a8423a', '#2a0b10'), q(CREME, '#4a1a20'), q(PEAU, '#3a1218')
    for n in range(int((c.z+1.0)/.5), int((ZV-1)/.5)):
        Z = n*.5; d = c.d(Z); pr = 1 if d < 13 else 2
        if d < 1.0 or n % pr: continue
        for i in range(-22, 23):
            X = i*.92+.05*_al(8, i*97+n)
            if abs(X) > .62*d+.4 or c(X, 0, Z)[1] > 1460: continue
            if d < 9: L.pose(X, Z+.08*_al(9, i*97+n), .0033, _touffe(i % 5, n % 7, c1, c2, c3, c4))
            else: (x, y), k = c(X, 0, Z), FOC*.33/d; L.libre(Z, el(round(x, 1), round(y-.25*k, 1), round(k*.95, 1), round(k*.42, 1), c1)+el(round(x-.3*k, 1), round(y-.45*k, 1), max(.8, k*.16), max(.7, k*.13), c3)+el(round(x+.3*k, 1), round(y-.35*k, 1), max(.8, k*.15), max(.7, k*.12), c4))
    if c.z < 5.3:
        for X, Z, co, a, b, i in FI:
            if c.d(Z) < .5: continue
            L.pose(X, Z, 1.6/640, lambda co=co, a=a, b=b, i=i: _fi(0, 0, 640, co, a, b, t, i, L=1.)+''.join(p(forme([(x*.34*4.6, -276), ((x+1.2*S(1.6*t+i*2))*4.6, -14, 1), ((x+4.5+1.2*S(1.6*t+i*2))*4.6, -14, 1)]), '#dba28f') for x in (-25, -15, -5, 5))); L.libre(Z+.01, quad(c, [(X-.20, 0, Z), (X+.20, 0, Z), (X+.34, 0, Z-1.1), (X-.34, 0, Z-1.1)], '#26090e', .6))
            for n in range(5): L.pose(X-.32+.16*n, Z-.05-.02*(n % 2), .0014, _touffe(n, i, c1, c2, c3, c4))
    s += L.dessin(); a = rampe(46.8, 48.1, t); o = 1-rampe(48.1, 48.7, t)
    if a > .02 and o > .01:
        for n, (X, Z, co, *_) in enumerate(FI): s += fum(pousse(spline_m([(X, 1.5, Z), (X*.96+.1, 1.95, Z+1.2), (X*.8-.15, 2.4, Z+3.5), (X*.5+.2, 4.6, Z+9), (X*.25-.2, 8.5, Z+17), (0, 14, 32)], c, 100), 0, rampe(46.75+n*.1, 48.1+n*.1, t)), np.linspace(24, 30, 100), t, n=9, gr=n+3, op=.95*o)
    if t > 49.6: s += fiole(t, c)
    r = random.Random(3); o = 1-rampe(48.2, 48.8, t)
    if o > .01:
        for i in range(40): x, y, e, k = r.uniform(0, 1080), r.uniform(0, 1100), r.uniform(.5, 1.3), r.choice((IVO, PEAU, CV, CREME)); s += g(f'translate({(x+38*(t-45)+24*S(.9*t+i)) % 1140-30:.1f} {200+(y+46*(t-45)) % 1120:.1f}) rotate({60*t*(.5+e)+i*40:.0f}) scale({e:.2f})', p('M0 -9Q9 -6 7 3Q3 10 -4 7Q-9 0 0 -9Z', k, op=o))
    return s
def fiole(t, c):
    """Le flacon est posé sur un rebord, tout près de nous ; les voiles sortent des fenêtres et y entrent."""
    d = 620*(1-douce(49.75, 50.95, t)); X, Y, K = 540, 1010, 1.62; o = lambda x, y: c((x-540)*MV, (YV-y)*MV, ZV); s = ''
    for k, (x, y) in enumerate(A2.FENS):
        t0 = A2.eteint(k)+.2; a, b = rampe(t0+.5, t0+1.3, t), rampe(t0, t0+.95, t)
        if b < .02 or a > .98: continue
        x0, y0 = o(x, y+55); sg = 1 if x >= 540 else -1; s += fum(pousse(spline([(x0, y0), (x0+sg*30, y0-60), (mix(x0, 540, .4), y0-90+.12*(700-y0)), (540+sg*46, mix(y0, 700, .62)), (540, 748+d*.3), (540, 850+d), (540+sg*30, 1000+d)], 70), a, b), 34, t, n=3, gr=k+1, ep=2.6)
    pl = .74*rampe(50.6, 52.35, t); u = pl/.74
    return s+dep(0, d, R(-20, Y+92*K, 1120, 900, '#12060a')+R(-20, Y+92*K, 1120, 7, BRI)+el(X, Y+94*K, 74*K, 8*K, NN)+pg((X-52, Y+97*K), (X+52, Y+97*K), (X+190, 1420), (X-190, 1420), c='#e4604a', op=.36*u)+pg((X-24, Y+97*K), (X+24, Y+97*K), (X+86, 1420), (X-86, 1420), c='#f7a79c', op=.34*u)+g(f'translate({X} {Y}) scale({K})', flacon(pl, t, '#4a1016', IVO, CV, bouchon=False)))
A2.LEVER = F1.A2.LEVER


# ------------------------------------------------------------ 23 : un mur, un sol, lui debout dessus. Les lances viennent des deux côtés
C23 = Cam(0, 1.536, 510)
Z_L = 3.5
def rond23(t):
    a = (1-rampe(53.1, 53.8, t))*(1-.6*rampe(52.5, 53.1, t)); return 540+a*(70*S(2.5*(t-52.4)+2.2)+12*S(7.3*t)), 610+a*28*S(3.1*(t-52.4)+1), mix(322+4*S(6.1*t), 250, douce(53.2, 53.85, t))
def arrestation(t):
    c = C23; Zm = 4.6; x, y, r = rond23(t); on = 1.; jo = rampe(53.55, 54.05, t); ym = c(0, 0, Zm)[1]
    br = lambda cols: ''.join(R(*(lambda P, Q: (P[0], P[1], Q[0]-P[0], Q[1]-P[1]))(c(i*.62+(.31 if b % 2 else 0), (b+1)*.27-.012, Zm), c(i*.62+.60+(.31 if b % 2 else 0), b*.27, Zm)), cols[(i*3+b*5) % 3]) for b in range(18) for i in range(-6, 6))
    s = R(-20, -20, 1120, 1440, '#0d0405')+br(('#1c080c', '#170609', '#200a0e')); hau = f'M-20 -20H1100V{ym:.1f}H-20Z'
    s += clip(hau, clip(rond(x, y, r*1.36), R(0, 0, 1080, 1360, '#2a0c10')+br(('#3a1216', '#33101a', '#401518')))+clip(rond(x, y, r*1.17), R(0, 0, 1080, 1360, '#5c211f')+br(('#7a2f2a', '#6e2a26', '#853630')))+clip(rond(x, y, r), R(0, 0, 1080, 1360, teinte('#cf8d7b', IVO, jo))+br([teinte(q, IVO, jo) for q in ('#eab8a6', '#dfa08c', '#e6af9c')])+el(x, y, r*.60, r*.60, IVO, op=.30*on)+groupe(dos(540-(x-540)*.25-44, ym+4, 560, '#b9705f', None, t), .55*(1-jo))))
    s += paves(c, lambda X, Z: min(.95, .24+math.hypot((X-(x-540)*.0035)/1.5, (Z-3.6)/2.1)*.62), zmax=Zm)
    L = Lieu(c); L.libre(Z_L+.02, quad(c, [(-.17, 0, Z_L), (.17, 0, Z_L), (.26, 0, Zm), (-.10, 0, Zm)], '#1c070b', .7)); L.pose(0, Z_L, M_LUI(1.92), debout(1, '#f0a586', t)); s += L.dessin()
    for i, (sg, gap, yy, an, e, n) in enumerate(F2.LANCES): u = sort(52.75+.04*n, 53.2+.04*n, t)*(1-rampe(53.72+.02*n, 54.12+.02*n, t)); d = gap+900*(1-u)+6*S(5*t+i*2); s += F2.lance(540-sg*d, yy+3*S(4*t+i), an+.6*S(3*t+i), sg, e) if d < 700 else ''
    return s


# ------------------------------------------------------------ 24 : la même place qu'au début. On recule au-dessus de la foule
def cam24(t): return camera(t, [(54.85, 8.35, 3.31, 786), (57.2, 2.2, 3.55, 790), (58.4, 1.6, 3.55, 790)])
def goutte(t):
    c = cam24(t); L = Lieu(c); bati(L); echafaud(L, 0, True); L.libre(18, paves(c, VAL_P, zmax=17.5)); poser_foule(L, t)
    if t < 57.58: L.pose(0, ZE-.05, M_LUI(4.15), debout(1, '#f0a586', t), Y=YE_+.02)
    s = ciel_p(c, t)+L.dessin(); a = rampe(55.3, 57.6, t)
    if a > .02: s += fum(pousse(spline_m([(.25, YE_+2.0, ZE-.1), (.95, YE_+2.7, ZE-.1), (.45, YE_+3.8, ZE-.1), (1.6, YE_+4.9, ZE-.1), (1.1, YE_+6.3, ZE-.1), (2.3, YE_+7.5, ZE-.1), (1.7, YE_+8.8, ZE-.1)], c, 130), 0, a), np.linspace(3, 15, 130), t, gr=3, n=5, ep=1.8, a=4)
    return s+pous(80, (150, 380, 930, 1100), t)


# ------------------------------------------------------------ 25 : vue du ciel. Coupe sur le même rond, à la même place : le soleil est devenu le vide autour de lui
SEUL = [0]                                                                       # 1 : le raccord dessine lui-même Grenouille
def vue25(t): return zoom(2.0, .86, douce(58.2, 60.4, t))
def lui_vole(t, u, y, h, z, lum='#f0a586'):
    """u : 0 debout, vu de dos … 1 vu du ciel. On passe au-dessus de lui : sa hauteur se tasse, ses épaules restent."""
    kx, ky = mix(h/276, 92*z/96, u), mix(h/276, 46*z/276, u); Y = mix(y, 614+23*z, u); 
    return (g(f'translate(540 {Y:.2f}) scale({kx:.4f} {ky:.4f})', debout(1, lum, t)()) if u < .93 else '')+(A3.lui_haut(540, 614, z) if u > .84 else '')
def ciel25(t, avec=True):
    z = vue25(t); cy = 614; ou = 0; O = T = ''; Rf = 90+900*rampe(58.7, 60.5, t)
    for r, a, k, e, f in A3.RONDE:
        w = math.exp(-((r-Rf)/150)**2); r = r+1150*(1-MA.distance(t, 57.55, 59.2, 1, .1, 1.0))+1500*_f(60.15, 60.95, t)**1.8; a2 = a+.05*w; x, y = r*C(a2), r*S(a2)
        if ou > 0:                                                               # ils se poussent : le rond s'agrandit, une allée s'ouvre
            r2 = math.hypot(x, y); g_ = 290*ou; q = math.sqrt(r2*r2+g_*g_*max(0, 1-r2/1400)) if r2 < 1400 else r2; x, y = x*q/r2, y*q/r2; al = 120*ou
            if abs(x) < 420: x = (1 if x >= 0 else -1)*(al+abs(x)*(1-al/420))
        X, Y = 540+x*z, cy+y*z; m = 4*ou*(1-ou)
        if -60*z < X < 1080+60*z and -70*z < Y < 1360+70*z: O += p(f'M{X-30*z:.1f} {Y+4*z:.1f}L{X-10*z:.1f} {Y+52*z:.1f}H{X+34*z:.1f}L{X+34*z:.1f} {Y:.1f}Z', '#d9a18f'); T += mets(X, Y, z*(1+.10*w)*(1+.012*S(1.9*t+f)), A3.tete_haut(k, A3.ENCH[e]), math.degrees(a)+270+3*S(1.4*t+f)+5*m*S(9*t+f))
    s = R(-20, -20, 1120, 1440, CREME)+O+T; a = rampe(58.45, 60.6, t)
    Q = A3.spirale(34, 880, 2.15, -.6); Q = np.array([(540+(x-540)*z, cy+(y-620)*z) for x, y in Q]); s += fum(pousse(Q, .985*rampe(60.2, 60.9, t), max(.16, a)), np.linspace(26, 104, 220)*z*min(1, .25+1.6*a), t, n=22, gr=5, tours=3.2, a=7*z, op=rampe(58.75, 59.1, t)*(1-rampe(60.8, 60.95, t)))
    return s+(A3.lui_haut(540, cy, z) if avec else '')


# ------------------------------------------------------------ 26 à 28 : la place, sans l'échafaud. Une allée ; la foule s'en va ; le soleil se couche
def cam26(t): return camera(t, [(61.3, .6, 2.25, 696), (64.6, 1.5, 2.25, 696), (67.7, 1.7, 2.25, 696)])
def allee(t):
    from passages import astre
    cs = douce(65.6, 67.8, t); c = cam26(t); L = Lieu(c); bati(L, cs)
    val = lambda X, Z: mix(min(.92, .10+(abs(X)/1.7)**1.4*.5), min(.96, .30+(abs(X)/1.5)**1.2*.42), cs); L.libre(18, paves(c, val, zmax=30, w=.32, pas=.24, tons=mc(TP, ['#eb9a80', '#e08f76', '#d08069', '#bd6c58', '#a35545', '#833c35', '#642727', '#481a1d', '#321015', '#220a0f', '#170609'], cs)))
    w0 = .72+.22*rampe(63.4, 65.0, t); tu = rampe(63.4, 64.4, t)
    if t < 68.2:
        ouv = lambda X, Z, u: ((1 if X >= 0 else -1)*(w0+abs(X)*.86), Z, 0)
        if t < 65.2: poser_foule(L, t, ouv, tour=tu)
        else:                                                                   # ils se tournent et partent, en marchant, chacun à son pas
            for i, (X, Z, ty, e, ph, u) in enumerate(FOULE):
                sg = 1 if X >= 0 else -1; X0 = sg*(w0+abs(X)*.86); t0 = 65.2+.55*u; d = max(0, t-t0); D_ = (3.0+1.4*_al(5, i)+.16*Z)*(d-.35*(1-math.exp(-d/.35))) if d > 0 else 0; X1 = X0+sg*D_; q = c.d(Z)
                if q < .75 or abs(X1) > .62*q+1.0 or c(X1, 1.9, Z)[1] > 1375: continue
                f = round(min(1, max(0, (Z-2.5)/13)), 1); co, li = teinte(teinte(NUI, BOR, .62*f), NN, round(.35*cs, 1)), teinte(teinte(PEAU, BOR, .22+.36*f), '#8a3230', round(.6*cs, 1))
                if d <= 0: L.pose(X1, Z, MT*e, g(f'rotate({9+7*S(ph):.1f})', corps(ty, co, li)), Y=.012*S(1.6*t+ph))
                else: L.pose(X1, Z, 1.70/138*e, marcheur(D_+u, sg, co, li))
    y0 = MA.distance(t, 61.55, 64.5, 1, .4, .6); Z = mix(7.3, 9.1, y0); c0 = c.z; h = 2.12; m = rampe(61.6, 61.9, t)*(1-rampe(64.0, 64.45, t)); lo = mix(3.0, 6.5, cs); ev = mix(.34, 1.05, cs)
    L.libre(Z+.02, quad(c, [(-.18, 0, Z), (.18, 0, Z), (ev, 0, Z-lo), (-ev, 0, Z-lo)], '#1c070b', .88)); L.pose(0, Z, M_LUI(h), debout(1, teinte(CREME, '#eb9a80', cs), t, marche=m, pw=PI*2.0*(t-61.6))) if not SEUL[0] else None
    y_, r_, lk = astre(t); s = (ciel(c, c.hy-y_, r_, mc(CB1, ['#3a0f14', '#4a1418', '#5c1a1e', '#7a2326', '#a53a2d'], cs), teinte('#66191d', '#2a0b10', cs), .40, NUS[:3], teinte('#a53a2d', '#4a1418', cs), t, soleil_=teinte(teinte(IVO, '#eb9a80', cs), CREME, lk)))+L.dessin(); a, av = rampe(61.5, 63.1, t), douce(64.4, 66.0, t); fl = douce(63.35, 64.9, t)
    if a > .02 and av < .99:
        A_ = [(.12, 1.7, Z), (.6, 2.0, Z), (.95, 2.9, Z), (.35, 3.9, Z), (.95, 5.1, Z), (.2, 6.3, Z), (1.0, 7.7, Z), (.3, 9.2, Z)]; B_ = [(-.8, 3.4, Z), (-.3, 4.4, Z), (.3, 5.1, Z), (1.1, 5.5, Z), (2.2, 5.6, Z), (3.4, 6.6, Z), (4.6, 8.0, Z), (6.4, 8.8, Z)]
        s += fum(pousse(spline_m([tuple(mix(p_, q, fl) for p_, q in zip(u, v)) for u, v in zip(A_, B_)], c), .985*av, max(a, .985*av+.01)), np.linspace(mix(10, 16, fl), mix(56, 96, fl), 170), t, gr=3, bouts=(.05, .05))
    return s+pous(70, (180, 380, 900, 1100), t, teinte(PEAU, '#eb9a80', cs))
