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
LANCES = [(540+260*C(a)*u, 620+330*S(a)*u, a, k) for k, (a, u) in enumerate([(.4, .5), (3.6, .5), (2.0, .55), (5.2, .55), (1.1, 1.), (2.9, 1.), (4.4, 1.), (5.9, 1.), (0.2, 1.35), (1.7, 1.35), (3.4, 1.35), (4.9, 1.35), (2.4, 1.5), (.75, 1.5), (4.0, 1.55), (5.5, 1.55)])]
TV = 61.02                                                                      # l'instant où les chapeaux couvrent tout
def chapeaux(t):
    """De joie, la foule lance ses chapeaux en l'air : ils montent vers nous, couvrent l'image, et retombent sur la place vue de face."""
    s = ''
    for x, y, a, k in sorted(LANCES, key=lambda q: -q[3]):
        t0 = 60.18+.022*k; c, l, gal = ((NUI, '#8a3230', PEAU), ('#3a0f14', BRI, RV), (BOR, '#c4705c', PEAU), (NN, '#7a2326', RV))[k % 4]
        if t < TV: u = _f(t0, TV, t); z = zoom(.86, 12.5, u**1.5); X, Y = mix(x, 540+(x-540)*2.0, u*u), mix(y, 680+(y-620)*1.75, u*u)
        else: u = t-TV; z = 12.5*math.exp(-1.7*u)*(1 if k % 2 else .92); X, Y = 540+(x-540)*2.0*(1+.5*u), 680+(y-620)*1.75-260*u*(1.2-.03*k)+4300*u*u*(1+.05*(k % 5))
        if t < t0 or Y > 1360+60*z: continue
        s += tricorne(X, Y+14*z, z*1.95, c, gal, 34*_al(3, k)+(50+30*_al(4, k))*(t-60.6)*(1 if k % 2 else -1))
    if TV-.10 < t < TV+.07: s = R(0, 0, 1080, 1360, NUI, op=rampe(TV-.10, TV-.02, t)*(1-rampe(TV+.01, TV+.07, t)))+s
    return s
CIEL = (540, 614)
def place_haut(t):
    """25, 26 : la place vue du ciel. La foule tourne autour de lui, puis se disperse, chacun de son côté ; il reste seul dans la lumière et s'en va."""
    z = zoom(2.4, .86, douce(58.2, 60.2, t)); z = z*zoom(1, 1.10, _f(60.6, 63.2, t)); s = R(0, 0, 1080, 1360, CREME); O = T = ''; pa = rampe(58.7, 60.5, t); Rf = 90+900*pa
    for n, (r, a, k, e, f) in enumerate(RONDE):
        w = math.exp(-((r-Rf)/150)**2); t0 = 60.75+.00045*r+.35*(.5+.5*_al(14, n)); u = max(0, t-t0); D = (170+70*_al(15, n))*(u-.45*(1-math.exp(-u/.45)))*(1+1.5*u)+1500*max(0, t-62.15)**2; ba = min(1, 2*u)
        a2 = a+.05*w+.05*ba*_al(16, n)*u; r2 = r+D; X, Y = CXH+r2*z*C(a2), CYH+r2*z*S(a2)
        if not (-70 < X < 1150 and -80 < Y < 1440): continue
        an = math.degrees(a)+270+3*S(1.4*t+f)+180*douce(t0-.1, t0+.45, t)*(1 if _al(17, n) > 0 else -1)+ba*5*S(8.5*t+f); T += mets(X, Y, z*(1+.10*w)*(1+.012*S(1.9*t+f)), tete_haut(k, ENCH[e]), an); O += p(f'M{X-30*z:.1f} {Y+4*z:.1f}L{X-10*z:.1f} {Y+52*z:.1f}H{X+34*z:.1f}L{X+34*z:.1f} {Y:.1f}Z', '#c98a7b', op=.55)
    s += pave_haut(z, t)+O+T; Q = spirale(34*z, 760, 2.15, -.6); av = rampe(61.0, 62.4, t)
    if 58.6 < t < 62.4: s += fum(pousse(Q, .985*av, max(rampe(58.55, 60.7, t), .985*av+.02)), np.linspace(26, 92, 220), t, n=22, gr=5, tours=3.2, a=7)
    h = _f(58.0, 59.2, t); k_ = z if h >= 1 else zoom(34, z, 1-(1-h)**2.0); q = _f(61.3, 62.9, t)
    if t > 62.75: return s
    s += pg((CXH-40*z*.9, CYH+6), (CXH+40*z*.9, CYH+6), (CXH+70*z+30*q, CYH+(60+250*q)*z), (CXH-20*z+30*q, CYH+(60+250*q)*z), c='#8a3f35', op=.45*rampe(61.0, 61.8, t)*(1-rampe(62.4, 62.74, t)))
    return s+g(f'rotate({5*S(6.2*(t-61.2))*rampe(61.2, 61.5, t):.2f} {CXH} {CYH})', lui_haut(CXH, CYH, k_))
def pave_haut(z, t):
    """Le pavé apparaît à mesure que la foule libère la place ; il défile doucement sous lui : il marche."""
    d = 60*MA.distance(t, 61.2, 63.6, 2.6, .5, .3); s = ''; o = rampe(60.7, 61.4, t)*(1-rampe(62.35, 62.72, t))
    if o <= 0: return ''
    for j in range(-14, 16):
        for i in range(-9, 10):
            h = _al(200+(j % 30), i)
            if h > -.15: y = (j*58+d) % (30*58)-15*58; x = i*66+(33 if j % 2 else 0); X, Y = CXH+x*z, CYH+y*z; s += p(cale([(X, Y), (X+60*z, Y), (X+60*z, Y+52*z), (X, Y+52*z)], 2.5, i*7+(j % 30)*31), (PEAU, '#ecc3b3', IVO)[int(3*(h+.15)/1.151)], op=.55*o)
    return s


# ------------------------------------------------------------ 26 à 28 : la foule s'ouvre devant lui ; on aime son parfum, pas lui ; son ombre avale tout
SY26 = 480
def avance26(t): return .90
def recul26(t): return 1.
def rang26(j, a): return .30+((j*.27-a) % 2.43)
def bras_petit(x, y, k, r, t, c, l, main): return g(f'translate({x:.1f} {y:.1f}) rotate({r:.1f}) scale({k:.3f})', p('M-9 70L-7 -34Q0 -40 7 -34L9 70Z', c)+p('M-7.6 -30L-6.8 -38H6.8L7.6 -30Z', l)+(p('M-6 -36Q-9 -46 -11 -54Q-8 -58 -5 -52Q-5 -62 -2 -64Q1 -64 1.5 -56Q4 -63 7 -61Q9 -57 7 -50Q11 -53 12 -49Q10 -40 6 -36Z', c) if main else p('M-5 -36L-5 -46H5V-36Z', c)+tricorne(0, -46, .95, c, l)))
def deux_foules(t, L, d=0.):
    """Toute la foule vit : chacun saute à son rythme, lève un bras, agite un chapeau. Elle défile de part et d'autre quand il avance."""
    q = lambda c: teinte(NN, c, L); s = ''; a = avance26(t); fr = rampe(61.0, 61.8, t)
    for z, j in sorted(((rang26(j, a), j) for j in range(9)), reverse=True):
        k = .92/z*.62; y = 640+325*k; f = min(1, max(0, (z-.35)/1.5)); loin = rampe(2.73, 2.35, z) if z > 2.35 else 1; pres_ = rampe(.30, .42, z)
        if loin < .02: continue
        r_ = ''; cc, ll = q(teinte(NUI, BOR, f)), q(teinte(PEAU, BOR, f*.75)); n = int(700/(78*k))+2
        for i in range(n):
            for sg in (-1, 1):
                x = 540+sg*(300*k+i*78*k+(20*k if j % 2 else 0)); g_ = (i*7+j*13+(5 if sg > 0 else 0)); sa = abs(S(4.6*t+2.1*_al(7, g_)*3))*17*k*(.35+.65*(.5+.5*_al(8, g_)))
                if not -100*k < x < 1080+100*k: continue
                Y = y-sa+d*(.6+.5*k); r_ += (bras_petit(x+sg*26*k, Y-40*k-14*k*S(5.2*t+g_), k*1.25, sg*-14+15*S(5.2*t+g_), t, cc, ll, g_ % 3) if (g_ % 5) < 3 else '')+tete(x, Y, k, (0, 1, 2, 0, 3, 0)[g_ % 6], cc, ll)
        bas = lambda sg: poly([(540+sg*760, -400), (540+sg*70, -400), (540+sg*132, 790), (540+sg*424, 1400), (540+sg*760, 1400)]); s += groupe(clip(bas(-1), r_)+clip(bas(1), r_), min(loin, pres_))
    return s
def nu_(t): return rampe(66.8, 68.3, t)
def astre(t):
    """Le soleil ne quitte pas l'image : il baisse un peu, rougit, pâlit : c'est la lune. y, rayon, part de lune."""
    return cle_(t, ((66.4, SY26), (69.4, 400), (71.0, 400), (71.95, 780))), cle_(t, ((66.4, 330), (69.4, 244), (71.0, 244), (71.95, 344))), rampe(67.9, 69.0, t)
def cle_(t, K):
    for (a, x), (b, y) in zip(K, K[1:]):
        if t < b: return mix(x, y, douce(a, b, t))
    return K[-1][1]
def sol27(t):
    """La même chaussée du 27 au 29 : de grandes dalles usées, plus claires au milieu ; la lumière du soleil, puis celle de la lune."""
    so, nu, lu = rampe(65.25, 65.95, t), nu_(t), rampe(68.6, 69.6, t); s = R(-10, 790, 1100, 700, teinte(teinte('#4a1016', ENC, so), '#160609', nu)); r = random.Random(21); y, h = 790., 7.; n = 0
    while y < 1400:
        k = (y-523)/357; W = 171*k; x = -W; n += 1; c0 = lambda q: teinte(teinte(teinte(IVO, '#cf8d7b', q), teinte('#eb9a80', '#a8584b', q), so), teinte('#8a3f35', '#33101a', q), nu*(1-lu))
        while x < W-2:
            w = r.uniform(34, 74)*k; b = min(W, x+w); q = min(1, abs((x+b)/2)/W*1.15+r.uniform(-.12, .12)); c = c0(max(0, q)); c = teinte(c, teinte(CREME, '#7a3b34', max(0, q)), lu); e = 2.2*k; s += p(cale([(540+x+e*.6, y+e*.3), (540+b-e*.6, y+e*.3), (540+b-e*.6, y+h-e*.5), (540+x+e*.6, y+h-e*.5)], 1.2*k, n*50+int(x)), c); x += w
        for m in range(-8, 9):                                                 # de part et d'autre, le pavé reste dans l'ombre
            X = 540+math.copysign(W+abs(m)*60*k-30*k, m) if m else 0
            if m and -80 < X < 1160: s += p(cale([(X-26*k, y+1), (X+26*k, y+1), (X+26*k, y+h-2*k), (X-26*k, y+h-2*k)], 1.5*k, n*31+m), teinte(teinte('#54181c', '#33101a', so), '#240a0f', max(nu, .2)*(1-.4*lu)), op=.8)
        y += h; h *= 1.17
    return s
def allee(t):
    so = rampe(65.25, 65.85, t); nu = nu_(t); c = teinte(teinte(BRI, '#5c141a', so), '#2a0b10', nu); s = R(0, 0, 1080, 1360, c)+ciel(c, teinte(c, PEAU, .16*(1-nu)), t); y, r, lk = astre(t); cs = teinte(teinte(IVO, '#e8806a', rampe(66.7, 67.6, t)), PEAU, lk)
    return s+(groupe(etoiles(t), nu) if nu > 0 else '')+el(540, y, r*1.17, r*1.17, teinte(c, teinte(PEAU, '#a5423a', nu), mix(.14, .30, nu)))+el(540, y, r, r, cs)+(groupe(taches(y, r), lk) if lk > 0 else '')
def taches(y0, R_): return ''.join(el(540+x*R_/244, y0+y*R_/244, r*R_/244, r*.9*R_/244, '#dba191', op=.6) for x, y, r in ((-120, -70, 34), (90, -130, 24), (140, 40, 44), (-60, 90, 26), (-170, 40, 18), (30, -30, 16)))
def lui26(t):
    """De dos, cadré à la taille quand il avance : on sent le pas aux épaules, on ne voit pas les pieds. Puis la caméra recule et il est tout petit."""
    k = recul26(t); m = 0; ph = 2*PI*.85*(t-61); h = zoom(1420, 330, k); Y = mix(1850, 880, k)+m*9*abs(S(ph)); X = 540+m*7*S(ph); s = ''
    om = rampe(66.0, 67.9, t); L_ = 330+260*om; W0, W1 = 20+6*om, 48+90*om
    if k > .3: s += pg((540-W0, Y-3), (540+W0, Y-3), (540+W1, Y+L_), (540-W1, Y+L_), c=teinte('#54181c', '#160609', rampe(65.4, 67.2, t)), op=.90)      # son ombre, longue, puis immense
    return s+g(f'rotate({.7*m*S(ph):.2f} 540 {Y-h*.45:.1f})', vif(X, Y, h, t, lum=teinte('#c86a58', '#7a2326', nu_(t)), dl=2.6))
def parfum27(t):
    if t < 63.3: return ''
    k = recul26(t); Y = mix(745, 612, k); x = mix(640, 556, k); P = spline([(x, Y), (mix(800, 612, k), mix(660, Y-86, k)), (mix(790, 520, k), mix(500, Y-190, k)), (mix(690, 640, k), mix(360, 330, k)), (480, 230), (400, 140), (560, 70), (800, 130), (930, 60), (1020, -60), (1160, -200)], 150)
    return fum(pousse(P, douce(64.7, 66.0, t)*.995, max(rampe(63.3, 64.7, t), douce(64.7, 66.0, t)*.995)), np.linspace(34, 104, 150), t, gr=8, op=rampe(63.3, 63.7, t))
def mains27(t):
    """Toutes les mains se tendent vers le parfum. Aucune vers lui."""
    s = ''; b = rampe(65.1, 65.9, t)
    for j, (x, y, k, r) in enumerate(((40, 690, .80, 22), (150, 800, .66, 26), (-40, 850, .95, 24), (232, 880, .56, 20), (96, 960, .88, 26), (300, 965, .50, 14), (190, 1070, .72, 18), (10, 1120, 1.0, 20))):
        for sg in (-1, 1): q = 1-sort(63.7+.07*j+(.05 if sg > 0 else 0), 64.6+.07*j, t); s += g(f'translate(540 0) scale({-sg} 1) translate(-540 0)', bras_leve(x, y+900*max(q, b)+20*S(t*5.6+j*2+sg), k*1.15, r+8*S(t*4.3+j*1.7+sg), 0 if (j+(sg > 0)) % 4 else 1, NN, teinte(PEAU, BOR, b)))
    return s
def scene_allee(t):
    """26 → 27 : on redescend derrière lui ; la lumière de la place se resserre et c'est le soleil. Puis 27, 28."""
    L = 1-rampe(65.25, 65.95, t); s = allee(t)+sol27(t)
    if t < 66.25: s += deux_foules(t, L, 900*douce(65.2, 66.25, t))
    if t < 63.72:
        u = 1-douce(62.75, 63.35, t); q = _f(62.85, 63.7, t); r = 1000*(1-q)**1.4+330*(1-(1-q)**1.4); z = .946; s = place_haut(t) if t < 62.86 else clip(f'M-20 -20H1100V1400H-20Z{rond(540, 480, r)}', '')+s+(el(540, 480, r, r, teinte(CREME, IVO, q)) if q < 1 else '')
        kx, ky = mix(330/138, 92*z/27, u), mix(330/138, 46*z/138, u); return s+(g(f'translate(540 {mix(880, 614+23*z, u):.1f}) scale({kx:.4f} {ky:.4f})', _fig(MA.JOINT, NN, pose=1, face=1)) if u < .93 else '')+(lui_haut(CXH, CYH, z) if u > .84 else '')
    return s+lui26(t)+parfum27(t)+(mains27(t) if 63.6 < t < 66.0 else '')


# ------------------------------------------------------------ 29 : Paris, la nuit, en grand. Une barque l'emmène sous le Pont-Neuf
def etoiles(t, y1=520, n=44): return ''.join(el(540+620*_al(71, i), y1*(.5+.5*_al(72, i)), 1.6+1.5*abs(_al(73, i)), 1.6+1.5*abs(_al(73, i)), PEAU, op=.35+.45*abs(S(1.1*t+i))) for i in range(n))
def paris29(t):
    """Le parvis : Notre-Dame, les maisons de la Cité, les toits au loin. Les façades montent derrière la place, la lune les attend."""
    m = lambda a, b: 1-sort(a, b, t); q = rampe(71.0, 71.7, t); d = 520*q*q; s = dep(0, 420*m(68.3, 69.5)+d, lointain(640, '#5c1a1e', '#8a3230', 11, .95))+dep(0, 26+420*m(68.4, 69.6)+d, lointain(690, '#43121a', '#c4705c', 5, .82))
    s += dep(0, 640*m(68.5, 69.75)+1.4*d, notre_dame(540, 838, 1.42, '#8a2b28', '#4a1016', ENC)+R(-10, 836, 1100, 60, '#2a0b10'))
    M_ = ((14, 146, 300, 1, ((0, 0), (1, 2))), (146, 120, 236, 2, ((1, 1),)), (262, 116, 286, 3, ((0, 2),)), (362, 88, 200, 4, ((1, 0),))); s += dep(0, 520*m(68.4, 69.6)+1.6*d, sym(''.join(maison(x, 838, w, h, ('#54181c', '#43121a', '#5c1a1e', '#3a0f14')[i % 4], ENC, NUI, i+4, al, ca='#f3cbb8') for x, w, h, i, al in M_))+''.join(fum(np.array([(x+16*S(u*5+i-1.0*t)*u*1.5+18*u, y-150*u) for u in np.linspace(0, 1, 40)]), np.linspace(4, 20, 40), t, ('#8a3230', '#7a2326', RD), n=2, op=.6, gr=i+3) for i, (x, y) in enumerate(((60, 452), (1010, 440), (300, 500)))))
    return clip('M-20 -20H1100V792H-20Z', s)
def pas29(t):
    """Il rentre à pied, sans se presser. Ses pieds suivent la chaussée. → (y, hauteur)."""
    d = MA.distance(t, 69.5, 71.6, 64, .6, .5); y = 880-d; return y, 330*(y-523)/357
def lui29(t):
    y, h = pas29(t); e = h/138; m = rampe(69.5, 69.9, t)*(1-rampe(71.2, 71.6, t)); cyc = MA.JOINT+max(0, t-69.5)*.62; w = h*.075
    o = pg((540-w, y-3), (540+w, y-3), (540+w*5, 1420), (540-w*5, 1420), c='#160609', op=.90)
    if m <= 0: return o+vif(540, y, h, t, lum='#a5423a', dl=2.6)
    ja, (dx, dy, ba, ep, bal) = MA.de_dos(cyc, m, NN, .84); q = MA.squelette(MA.JOINT, pose=1, face=1)
    for i, b in enumerate(q['bras']): b['main'] = (b['main'][0], b['main'][1]+2.5*bal*(1 if i else -1)*m); b['poignet'] = (b['poignet'][0], b['poignet'][1]+2*bal*(1 if i else -1)*m)
    return o+g(f'translate(540 {y:.1f}) scale({e:.4f})', ja+g(f'translate({dx:.2f} {dy:.2f}) rotate({ep*.6:.2f} 0 -90)', homme({**q, 'tete': 9*S(.9*t)}, NN)))
def nuit29(t): return allee(t)+paris29(t)+sol27(t)+lui29(t)


# ------------------------------------------------------------ 30 à 33 : le cimetière des Innocents
def crane(x, y, k, c, c2): return g(f'translate({x} {y}) scale({k})', p('M-14 0V-8Q-22 -14 -22 -28Q-20 -48 0 -48Q20 -48 22 -28Q22 -14 14 -8V0Z', c)+el(-8.5, -25, 6, 7, c2)+el(8.5, -25, 6, 7, c2)+p('M0 -18L-3.4 -11H3.4Z', c2))
@lru_cache(2)
def _arcades():
    s = R(120, 398, 300, 612, '#3d0f14')+clip('M-200 398H420V1006H-200Z', mur_pierre(-60, 398, 420, 1006, '#3d0f14', 6, 46)); X = 300
    s += p(f'M{X-104} 1008V560Q{X-104} 428 {X} 428Q{X+104} 428 {X+104} 560V1008Z', '#7a2a28')+''.join(tr(f'M{X-90*C(a):.0f} {560-120*S(a):.0f}L{X-106*C(a):.0f} {560-136*S(a):.0f}', '#33101a', 3) for a in [PI*(k+.5)/11 for k in range(11)])+p(f'M{X-90} 1008V560Q{X-90} 440 {X} 440Q{X+90} 440 {X+90} 560V1008Z', NN)+p(f'M{X-90} 1008V560Q{X-90} 440 {X} 440L{X+8} 450Q{X-76} 452 {X-76} 564V1008Z', '#240a0f')
    s += R(X+96, 470, 30, 540, '#4a1418')+R(X+96, 470, 8, 540, '#8a3f35')+R(X+88, 458, 46, 16, '#8a3f35')+R(X+92, 994, 40, 16, '#5c1a1e'); X = 20
    return s+p(f'M{X-90} 1008V560Q{X-90} 440 {X} 440Q{X+90} 440 {X+90} 560V1008Z', NN)+p(f'M{X-96} 1008V560Q{X-96} 434 {X} 434Q{X+96} 434 {X+96} 560V1008', 'none', '#7a2a28', 10)+R(X+100, 470, 28, 540, '#4a1418')+R(X+100, 470, 7, 540, '#8a3f35')
def ossuaire(t, m=0., fond_=True):
    """Le cimetière des Innocents : le toit et ses tuiles, les crânes rangés sous les combles, les arcades, la terre retournée, des croix ; au milieu, la lueur d'un feu. m : 1, rien n'est encore en place."""
    f = 1+.02*S(t*11)+.015*S(t*17.3); s = (R(-300, -300, 1700, 2000, ENC) if fond_ else '')+groupe(el(540, 640, 470*f, 470*f, BOR)+el(540, 640, 350*f, 350*f, BRI), 1-m)
    s += sym(dep(-460*m, 0, _arcades())); h = R(-300, -400, 1700, 700, NUI)+''.join(p(f'M{i*42-32} {j*34-12}h38v20a19 14 0 0 1 -38 0Z', ('#240a0f', '#1f090e', '#2a0c12')[(i*3+j) % 3]) for j in range(-4, 9) for i in range(-4, 33))+R(-300, 280, 1700, 14, '#a5423a')+R(-300, 294, 1700, 92, NN)+''.join(crane(45+i*58+(4 if i % 2 else 0), 379+2*_al(7, i), 1.18, teinte((PEAU, RV)[i % 2], '#7a3b34', min(1, abs(45+i*58-540)/760)), NN) for i in range(-3, 21))+R(-300, 384, 1700, 14, '#a5423a')
    s += dep(0, -520*m, h)+el(540, 660, 172*(f if m <= 0 else 1), 172*(f if m <= 0 else 1), '#d98a78')*(m <= 0)+el(540, 660, 172 if m > 0 else 150*f, 172 if m > 0 else 150*f, PEAU)
    g_ = R(-300, 1008, 1700, 900, '#1c070b'); r = random.Random(9)
    for i in range(170): v = (i/170)**.8; y = 1014+v*380; x = r.uniform(-60, 1140); w = (14+46*v)*r.uniform(.7, 1.3); q = min(1, abs(x-540)/(120+430*v)+r.uniform(-.1, .15)); g_ += p(forme([(x-w, y), (x-w*.4, y-w*.26), (x+w*.35, y-w*.22), (x+w, y), (x+w*.2, y+w*.16)], 4), teinte('#a8493d', '#240a0f', max(0, q)))
    return s+dep(0, 560*m, g_+R(-300, 1006, 1700, 5, '#a5423a')+sym(R(188, 1030, 12, 104, NN)+R(160, 1056, 68, 11, NN)+R(188, 1030, 4, 104, '#7a2a28')+p('M150 1140Q194 1116 238 1140Z', '#12050a')))
YL, HL = 1050, 480
def verseur(t):
    """Il lève le flacon au-dessus de sa tête et le renverse. La tête reste visible. → (svg, d'où tombe le parfum)."""
    a1, a2, inc = rampe(72.0, 72.75, t), rampe(72.1, 72.85, t), rampe(72.7, 73.2, t); Q = {}; e = HL/138
    def cost(q, c=NN): bras_a(q, (4, mix(8, 152, a1)), (2, mix(12, 176, a2))); Q['m'] = q['bras'][1]['main']; return homme({**q, 'tete': -10*inc+4*S(.9*t)}, c)
    F_ = lambda c: MA.figure(MA.JOINT, lambda q: cost(q, c), c, .84, pose=1, face=1); L = F_('#e2866c'); s = F_(NN); mx, my = Q['m']; ro = mix(4, -118, inc); fx, fy = mx+mix(1, -4, inc), my+mix(4, -6, inc)
    F = g(f'translate({fx:.2f} {fy:.2f}) rotate({ro:.1f}) scale(.112)', flacon(.62*(1-rampe(72.95, 74.2, t)), t, '#6b2022', IVO, CV, bouchon=False)); gx, gy = fx+17.5*S(math.radians(ro)), fy-17.5*C(math.radians(ro)); T = lambda q, d=0: g(f'translate({540+d} {YL}) scale({e:.4f})', q)
    return T(L, 2.2)+T(s+F), (540+gx*e, YL+gy*e)
def cascade(t, X, Y):
    """Derrière lui : le parfum tombe en grands voiles, de la tête aux pieds, et s'étale."""
    if t < 72.95: return ''
    s = ''; k = rampe(72.95, 74.0, t)
    for i, (dx, l) in enumerate(((-150, 30), (-104, 28), (-60, 26), (62, 26), (108, 28), (156, 30))): P = spline([(X, Y), (mix(X, 540+dx*.3, .6), Y+16), (540+dx*.62, YL-362), (540+dx*.74, YL-245), (540+dx*.9, YL-118), (540+dx*1.2, YL-4), (540+dx*2.0, YL+34)], 110); s += fum(pousse(P, 0, min(1, max(.03, k*1.12-.02*i))), l, t, n=8, gr=i+2, vit=2.0, a=6, bouts=(.12, .3))
    return s
def cascade_dev(t, X, Y):
    if t < 73.3: return ''
    k = rampe(73.3, 74.2, t); return ''.join(fum(pousse(spline([(540+dx*.7, YL-384), (540+dx, YL-295), (540+dx*1.1, YL-148), (540+dx*1.5, YL+6)], 80), 0, max(.04, k)), 15, t, n=5, gr=i+12, vit=2.0, a=5, bouts=(.0, .3)) for i, dx in enumerate((-44, 6, 52)))
def cam30(t):
    """On était tout près de lui ; on recule quand les autres arrivent."""
    return zoom(2.0, 1., douce(73.9, 75.3, t))
def entree30(t):
    """29 → 30 : on s'approche dans son dos, la lune reste derrière lui ; Notre-Dame descend, les arcades du cimetière entrent par les bords."""
    q = douce(71.0, 71.95, t); y, r, _ = astre(t); yp, h = pas29(t); m = 1-douce(71.05, 71.95, t); zz = 2.0; T = lambda s: pres(zz, s, 540, 540)
    disc = el(540, y, r, r, teinte(PEAU, '#d98a78', q))+el(540, y, r*mix(1, .872, q), r*mix(1, .872, q), PEAU); lue = groupe(el(540, 640, 470, 470, BOR)+el(540, 640, 350, 350, BRI), 1-m); w = h*.075
    s = allee(t)+T(lue)+disc+(groupe(taches(y, r), 1-min(1, 2.5*q)) if q < .4 else '')+paris29(t)+dep(0, 720*_f(71.4, 71.95, t)**1.8, sol27(t))+(pg((540-w, yp-3), (540+w, yp-3), (540+w*5, 1420), (540-w*5, 1420), c='#160609', op=.90*(1-min(1, 3*q))) if q < .33 else '')+T(ossuaire_sans(t, m).replace(groupe_lue(t, m), ''))+(disc if t > 71.6 else ''); H_ = mix(h, HL*zz, q); Y = mix(yp, 540+(YL-540)*zz, q); v, _p = verseur(t)
    return s+(vif(540, Y, H_, t, lum='#c4553f', dl=2.8) if q < 1 else '')
def groupe_lue(t, m): f = 1+.02*S(t*11)+.015*S(t*17.3); return groupe(el(540, 640, 470*f, 470*f, BOR)+el(540, 640, 350*f, 350*f, BRI), 1-max(m, .0001)) or '\0'
def ossuaire_sans(t, m): s = ossuaire(t, max(m, .0001), False); i = s.index(f'<ellipse cx="540" cy="660"'); j = s.index('/>', i)+2; k = s.index('/>', j)+2 if s[j:].startswith('<ellipse') else j; return s[:i]+s[k:]


# ------------------------------------------------------------ 31 à 33 : des yeux dans le noir des arcades, puis des hommes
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
def cam31(t): return 1+.16*douce(73.9, 76.4, t)
EUX = [(0, 300, 1012, 1.18, 74.05, 460, -8), (1, 782, 1012, 1.24, 74.3, 632, 6), (3, 236, 1020, 1.10, 74.6, 392, -5), (2, 846, 1022, 1.14, 74.85, 700, 7), (4, 352, 1016, 1.02, 75.1, 500, 4), (6, 730, 1016, 1.05, 75.3, 590, -4)]      # qui, x d'attente, y, taille, quand les yeux s'ouvrent, x d'arrivée, balancement
def rodeurs(t):
    """Ils attendaient dans le noir des arcades. D'abord les yeux ; puis ils sortent, sans hâte."""
    s = ''; se = rampe(76.4, 78.0, t)
    for k, x0, y, e, t0, x1, bal in EUX:
        o = rampe(t0, t0+.35, t); so = douce(t0+.55, t0+2.5, t); cote = -1 if x0 < 540 else 1; x = mix(mix(x0, x0-cote*46, so), x1, se); pas = so*(1-so)*4+se*(1-se)*4; yy = y+34*so+26*se-6*abs(S(3.6*t+k))*min(1, pas); ee = e*mix(.92, 1.26, so)*mix(1, 1.22, se)
        if o < .02: continue
        s += g(f'translate({x:.1f} {yy:.1f}) rotate({bal*.5*S(2.4*t+k)*min(1, pas)-cote*3*se:.2f}) scale({ee:.4f})', assassin(k, t, so*.95, o, rampe(t0+1.2, t0+2.0, t))) if so > .01 else g(f'translate({x:.1f} {yy:.1f}) scale({ee:.4f})', ''.join(lueur(sg*8.5, -250+[0, 14, -22, 6, -8][k % 5], 22, .7*o)+p(f'M{sg*3.5} {-249+[0, 14, -22, 6, -8][k % 5]}q{sg*4.5} -7 {sg*11} -6q{sg*-4.5} 8 {sg*-11} 6Z', IVO, op=o) for sg in (-1, 1)))
    return s
def premiers(t):
    """Au premier plan, d'autres se lèvent, de dos, énormes, et ferment la vue."""
    s = ''; se = rampe(76.7, 78.3, t)
    for j, (k, x, x1, e, t0, y1) in enumerate(((1, -20, 210, 3.3, 75.2, 1840), (3, 1110, 880, 3.4, 75.6, 1870), (2, 250, 400, 2.7, 76.5, 1790), (0, 850, 690, 2.8, 76.7, 1810), (4, 540, 540, 3.6, 77.1, 1870))):
        a = sort(t0, t0+1.25, t)
        if a > .01: s += g(f'translate({mix(x, x1, se)+8*S(1.9*t+j):.1f} {y1+1000*(1-a)-120*se:.1f}) scale({e*(1+.22*se):.4f})', assassin(k, t, .85, 0, 0, NN, True))
    for j, (x, y, k_, r, t0) in enumerate(((150, 560, 1.5, 34, 76.55), (930, 520, 1.6, -36, 76.7), (320, 420, 1.35, 20, 76.95), (770, 440, 1.4, -18, 77.1), (60, 800, 1.7, 52, 77.2), (1020, 790, 1.7, -54, 77.3))):
        a = sort(t0, t0+.75, t); s += griffe(mix(x-math.copysign(260, 540-x), x+(540-x)*.42*se, a), y+520*(1-a)+(660-y)*.35*se, k_, r+6*S(6*t+j), NN, '#a8483c') if a > .01 else ''
    return s
def scene_innocents(t):
    """30 à 32 : un seul lieu, une seule caméra."""
    if t < 71.95: return entree30(t)
    v, (X, Y) = verseur(t); s = ossuaire(t); fi = 1-rampe(77.3, 78.2, t)
    s += el(540, 1068, 330*rampe(73.4, 74.2, t), 40*rampe(73.4, 74.2, t), CV, op=.30)+cascade(t, X, Y)+v+cascade_dev(t, X, Y)
    if t > 74: s += rodeurs(t)
    s = pres(cam30(t), s, 540, 540)
    if t > 76.9 and fi > 0: P = spline([(540, 980), (600, 860), (500, 740), (590, 610), (520, 480), (610, 340)], 90); s += fum(pousse(P, rampe(77.4, 78.3, t)*.98, 1), 64*fi+8, t, gr=11, op=.95*rampe(76.9, 77.2, t))      # le rouge file entre eux
    s += premiers(t) if t > 75 else ''
    return s+(R(0, 0, 1080, 1360, NN, op=rampe(77.6, 78.3, t)) if t > 77.6 else '')
def fiers(t):
    """33 : le noir, c'était leurs dos. Ils se redressent et s'écartent ; au milieu il n'y a plus personne, seulement le flacon, et le dernier fil de parfum."""
    o = douce(78.45, 79.55, t); s = pres(1.12, ossuaire(t), 540, 900); s += p('M430 1150H650L760 1400H320Z', '#e2866c', op=.16)+el(552, 1170, 120, 15, NN, op=.8)+g('translate(540 1106) rotate(-74) scale(.64)', flacon(.05, t, '#6b2022', '#f5d3c4', CV, bouchon=False))
    P = spline([(462, 1090), (430, 1020), (520, 940), (450, 830), (560, 700), (500, 560), (610, 400), (560, 230), (680, 60), (660, -80)], 140); s += fum(pousse(P, .55*_f(78.9, 80.4, t), 1), np.linspace(10, 40, 140), t, gr=6, a=9, op=.9)
    for k, x0, x1, e, y in ((4, 470, 306, 2.0, 1300), (1, 620, 790, 2.05, 1310), (0, 330, 96, 2.9, 1660), (3, 760, 990, 3.0, 1690), (2, 540, -170, 3.5, 1840)): s += g(f'translate({mix(x0, x1, o)+3*S(1.6*t+k):.1f} {y+(26*(1-o))-5*abs(S(4.2*t+k))*4*o*(1-o):.1f}) rotate({mix(5 if x1 < 540 else -5, 0, o):.2f}) scale({e*mix(1.16, 1, o):.4f} {e*mix(1.05, 1.05, o):.4f})', assassin(k, t, .95, 0, 0, NN, True))
    return s+(R(0, 0, 1080, 1360, NN, op=1-rampe(78.45, 78.85, t)) if t < 78.85 else '')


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
    m = douce(79.6, 80.45, t); s = dep(0, -980*(1-m), ciel34(t)+toit34(t, arbre=False))
    if m < 1: s += dep(0, 1360*m*1.0, clip('M-10 -2H1100V1400H-10Z', fiers(t)))
    return s+phrase(t)


# ------------------------------------------------------------ 35 : le flacon sur le mur, devant la lune. Une main ouverte, une main qui tient un couteau
def final(t):
    m = douce(84.05, 85.2, t); jo = rampe(86.75, 87.72, t); sor = douce(86.7, 87.65, t); r = mix(mix(RLU, 318, m), 234, jo); y = mix(mix(590, 470, m), 500, jo); c = teinte(CREME, IVO, max(m*.5, jo))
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
    if t < 62.75: return place_haut(t)
    if t < 68.25: return scene_allee(t)
    if t < 71.0: return nuit29(t)
    if t < 78.45: return scene_innocents(t)
    if t < 79.6: return fiers(t)
    if t < 84.05: return scene_phrase(t)
    return final(t)+phrase(t)
