"""Livre 10, plans 24 à 35 : la goutte, la place vue du ciel, l'allée, l'aube, Paris la nuit, le cimetière, la phrase, le flacon."""
from plat import *
from acte1 import *
from acte2 import lui24

CXH, CYH = 540, 620                                                            # le centre des vues d'en haut


# ------------------------------------------------------------ 24 : derrière lui, face à la place. À la nuque, presque rien : un fil
def nuque(t):
    m = 1-sort(54.3, 55.3, t); L = rampe(54.3, 54.95, t); q = lambda c: teinte(NN, c, L); s = ciel(q(BRI), q('#c05a47'), t)+disque(DX, DY, DR)
    s += dep(0, 40*m, sym(''.join(maison(x, 905, w, h, q('#7a2326'), q(BOR), q('#96362f'), i) for x, w, h, i in VILLE)))+R(-100, 900, 1300, 600, q('#4a1016'))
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
def place_haut(t):
    z = zoom(2.4, .86, douce(58.2, 60.2, t)); ou = 0; RK = 330; s = R(0, 0, 1080, 1360, CREME)
    B = []; T = ''; pa = rampe(58.7, 60.5, t); Rf = 90+900*pa
    for r, a, k, e, f in RONDE:
        w = math.exp(-((r-Rf)/150)**2)*(1-ou); r2 = r*z; r2 = mix(r2, math.sqrt(r2*r2*.8+(RK+44)**2), ou); a2 = a+.05*w+ou*min(.5, 46/r)*S(7*f); X, Y = CXH+r2*C(a2), CYH+r2*S(a2)
        if not (-60 < X < 1140 and -70 < Y < 1430): continue
        an = math.degrees(a)+90+180; T += mets(X, Y, z*(1+.10*w)*(1+.012*S(1.9*t+f)), tete_haut(k, ENCH[e]), an+3*S(1.4*t+f)); B.append((X, Y))
    s += ''.join(p(f'M{X-30*z:.1f} {Y+4:.1f}L{X-10*z:.1f} {Y+52*z:.1f}H{X+34*z:.1f}L{X+34*z:.1f} {Y:.1f}Z', '#c98a7b', op=.55) for X, Y in B)+T
    i = 0; P = spirale(34*z, 760, 2.15, -.6); s += fum(pousse(P, .9*i, max(rampe(58.55, 60.7, t), .9*i+.05)), np.linspace(26, 92, 220), t, n=22, gr=5, tours=3.2, a=7, op=1-i) if t > 58.6 and i < 1 else ''
    h = _f(58.0, 59.2, t); k_ = z if h >= 1 else zoom(34, z, 1-(1-h)**2.0); s += lui_haut(CXH, CYH, k_)      # sa silhouette, déjà vue d'en haut, noire et ovale : elle ne fait que rapetisser
    return s


# ------------------------------------------------------------ 26 à 28 : la foule s'ouvre devant lui ; on aime son parfum, pas lui ; son ombre avale tout
SY26 = 480
def avance26(t): return 2.05*(MA.distance(t, 60.6, 63.35, 1., .4, .8))-1.15*douce(63.25, 64.5, t)
def recul26(t): return douce(63.25, 64.5, t)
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
def soleil28(t): return SY26+760*rampe(66.6, 68.5, t)
def allee(t):
    so = rampe(65.25, 65.85, t); nu = rampe(66.8, 68.4, t); r = 330; c = teinte(teinte(BRI, '#5c141a', so), '#2a0b10', nu); s = R(0, 0, 1080, 1360, c)+ciel(c, teinte(c, PEAU, .16), t)
    cs = teinte(teinte(IVO, '#e8806a', rampe(66.7, 67.6, t)), CA, rampe(67.5, 68.4, t)); y = soleil28(t) if t > 66.6 else SY26
    s += el(540, y, r*1.17, r*1.17, teinte(c, PEAU, .14))+el(540, y, r, r, cs)+R(-10, 790, 1100, 700, teinte(teinte('#4a1016', ENC, so), NN, nu))
    e = min(1, max(0, .55*so*0+.9*nu)); v = 26*avance26(t)
    s += pg((540-128, 790), (540+128, 790), (540+420, 1400), (540-420, 1400), c=eteins(teinte(PEAU, '#c4705c', so), e))+pg((540-60, 790), (540+60, 790), (540+190, 1400), (540-190, 1400), c=eteins(teinte(IVO, PEAU, so), e))
    for i in range(7): u = ((i/7+avance26(t)*.42) % 1)**2.2; yy = 790+610*u; w = 128+292*u; s += R(540-w, yy, 2*w, 1+5*u, eteins(teinte('#cf8d7b', '#a8584b', so), e), op=.55)      # les joints des dalles défilent sous lui
    return s
def lui26(t):
    """De dos, cadré à la taille quand il avance : on sent le pas aux épaules, on ne voit pas les pieds. Puis la caméra recule et il est tout petit."""
    k = recul26(t); m = rampe(60.6, 61.2, t)*(1-rampe(63.0, 63.5, t)); ph = 2*PI*.85*(t-61); h = zoom(1420, 330, k); Y = mix(1850, 880, k)+m*9*abs(S(ph)); X = 540+m*7*S(ph); s = ''
    om = rampe(66.5, 68.5, t); L_ = 330+900*om; W0, W1 = 20+22*om, 48+1250*om**2.4
    if k > .3: s += pg((540-W0, Y-3), (540+W0, Y-3), (540+W1, Y+L_), (540-W1, Y+L_), c=teinte(BOR, NN, rampe(66.3, 67.2, t)), op=.92*rampe(.3, .8, k))      # son ombre, longue, puis immense
    return s+g(f'rotate({.7*m*S(ph):.2f} 540 {Y-h*.45:.1f})', dos(X, Y, h, NN, teinte(BRI, NN, rampe(.5, 1, k)) if k < .98 else None, t, dl=6*(1-k)+.1))
def parfum27(t):
    if t < 61.9: return ''
    k = recul26(t); Y = mix(745, 612, k); x = mix(640, 556, k); P = spline([(x, Y), (mix(800, 612, k), mix(660, Y-86, k)), (mix(790, 520, k), mix(500, Y-190, k)), (mix(690, 640, k), mix(360, 330, k)), (480, 230), (400, 140), (560, 70), (800, 130), (930, 60), (1020, -60), (1160, -200)], 150)
    return fum(pousse(P, douce(64.7, 66.0, t)*.995, max(rampe(61.7, 64.0, t), douce(64.7, 66.0, t)*.995)), np.linspace(34, 104, 150), t, gr=8, op=rampe(61.95, 62.5, t))
def mains27(t):
    """Toutes les mains se tendent vers le parfum. Aucune vers lui."""
    s = ''; b = rampe(65.1, 65.9, t)
    for j, (x, y, k, r) in enumerate(((40, 690, .80, 22), (150, 800, .66, 26), (-40, 850, .95, 24), (232, 880, .56, 20), (96, 960, .88, 26), (300, 965, .50, 14), (190, 1070, .72, 18), (10, 1120, 1.0, 20))):
        for sg in (-1, 1): q = 1-sort(63.7+.07*j+(.05 if sg > 0 else 0), 64.6+.07*j, t); s += g(f'translate(540 0) scale({-sg} 1) translate(-540 0)', bras_leve(x, y+900*max(q, b)+20*S(t*5.6+j*2+sg), k*1.15, r+8*S(t*4.3+j*1.7+sg), 0 if (j+(sg > 0)) % 4 else 1, NN, teinte(PEAU, BOR, b)))
    return s
def scene_allee(t):
    L = 1-rampe(65.25, 65.95, t); s = allee(t)
    if t < 66.25: s += deux_foules(t, L, 900*douce(65.2, 66.25, t))
    s += lui26(t)+parfum27(t)+(mains27(t) if 63.6 < t < 66.0 else '')+(chapeaux(t) if t < 62.4 else '')
    return s+(R(0, 0, 1080, 1360, NN, op=rampe(68.1, 68.6, t)) if t > 68.1 else '')


# ------------------------------------------------------------ 29 : Paris, la nuit, en grand. Une barque l'emmène sous le Pont-Neuf
YQ, XA, YA = 872, 540, 930                                                       # le quai ; l'arche du milieu, où l'on entre
def etoiles(t, y1=520, n=44): return ''.join(el(540+620*_al(71, i), y1*(.5+.5*_al(72, i)), 1.6+1.5*abs(_al(73, i)), 1.6+1.5*abs(_al(73, i)), PEAU, op=.35+.45*abs(S(1.1*t+i))) for i in range(n))
def paris_large(t):
    a = 1-rampe(68.6, 69.4, t); s = R(0, 0, 1080, 1360, '#2a0b10')+etoiles(t)+ciel('#2a0b10', '#4a1016', t)[len(R(-1200, -1600, 3500, 4600, '#2a0b10')):]
    s += el(540, 400, 292, 292, '#4a1016')+el(540, 400, 244, 244, PEAU)+''.join(el(540+x, 400+y, r, r*.9, '#dba191', op=.6) for x, y, r in ((-120, -70, 34), (90, -130, 24), (140, 40, 44), (-60, 90, 26), (-170, 40, 18), (30, -30, 16)))
    s += dep(0, 0, lointain(640, '#5c1a1e', '#8a3230', 11, .95))+dep(0, 26, lointain(690, '#43121a', '#c4705c', 5, .82))
    s += notre_dame(540, 838, 1.42, '#8a2b28', '#4a1016', ENC)+R(-10, 836, 1100, 60, '#2a0b10')
    M_ = ((14, 146, 300, 1, ((0, 0), (1, 2))), (146, 120, 236, 2, ((1, 1),)), (262, 116, 286, 3, ((0, 2),)), (362, 88, 200, 4, ((1, 0),)))
    s += sym(''.join(maison(x, 850, w, h, ('#54181c', '#43121a', '#5c1a1e', '#3a0f14')[i % 4], ENC, NUI, i+4, al, ca='#f3cbb8') for x, w, h, i, al in M_))
    s += dep(0, 0, ''.join(fum(np.array([(x+16*S(u*5+i-1.0*t)*u*1.5+18*u, y-150*u) for u in np.linspace(0, 1, 40)]), np.linspace(4, 20, 40), t, ('#8a3230', '#7a2326', RD), n=2, op=.6, gr=i+3) for i, (x, y) in enumerate(((60, 452), (1010, 440), (300, 500)))))
    s += R(-10, 850, 1100, 60, '#33101a')+R(-10, 850, 1100, 5, '#7a2326')+''.join(R(i*54-10, 862+(i % 2)*14, 46, 2, '#4a1016') for i in range(21))      # le quai
    s += R(-10, 900, 1100, 600, '#1c070d')+R(396, 900, 288, 500, '#3a0f14', op=.55)          # la Seine et ses reflets
    for i in range(34):
        y = 1066+i*9.2; w = (150-2.2*i)*(.5+.5*abs(_al(81, i)))+18; x = 540+60*_al(82, i)*(1+i*.03)+7*S(1.7*t+i); s += p(f'M{x-w:.1f} {y:.1f}Q{x:.1f} {y-2.6:.1f} {x+w:.1f} {y:.1f}Q{x:.1f} {y+3.4:.1f} {x-w:.1f} {y:.1f}Z', PEAU if i % 3 else RV, op=.85)
    for i in range(26): y = 1080+290*(.5+.5*_al(83, i)); x = 540+(230+330*abs(_al(84, i)))*(1 if i % 2 else -1)+6*S(1.4*t+i); w = 22+34*abs(_al(85, i)); s += R(x-w, y, 2*w, 3, '#7a2326', op=.8)
    for X in (-120, 210, 540, 870, 1200): s += p(f'M{X-126} 1064V{YA+50}A126 116 0 0 1 {X+126} {YA+50}V1064Z', NN if X == 540 else '#12050a')
    s += pontneuf(YA-28, '#6b1f22', '#3a0f14', NN, '#b5564a', 5, 330, 150)
    for X in (375, 705, 45, 1035): s += R(X-3, YA-92, 6, 66, NUI)+pg((X-11, YA-122), (X+11, YA-122), (X+8, YA-92), (X-8, YA-92), c=IVO)+pg((X-14, YA-122), (X, YA-136), (X+14, YA-122), c=NUI)+lueur(X, YA-108, 60, .7)+''.join(R(X-13+3*S(2*t+j), 1084+j*16, 26-j*3, 4, '#f3cbb8', op=.7) for j in range(5))
    return s, a
def barque(t):
    """Une barque plate, vue de derrière ; il est debout, on la voit filer vers l'arche."""
    k = _f(68.6, 71.0, t); k = 1-(1-k)**1.5; y = mix(1330, 1046, k); e = zoom(.80, .27, k); b = 1.4*S(2.1*t); q = lambda c: teinte(c, NN, rampe(.80, .98, k)); s = ''
    s += el(0, 6, 190, 15, NN, op=.8)+''.join(p(f'M{sg*(150+j*46)} {4+j*16}Q{sg*(210+j*60)} {14+j*22} {sg*(270+j*76)} {40+j*34}Q{sg*(206+j*58)} {22+j*24} {sg*(150+j*46)} {4+j*16}Z', q(RV), op=.7) for sg in (-1, 1) for j in (0, 1, 2))
    s += g('translate(0 -54) scale(1)', lueur(118, -96, 120, .9)+_lant(q))+dos(0, -44, 330, NN, q(BRI), t, dl=4)
    s += p('M-168 -78Q0 -52 168 -78L142 -2Q0 16 -142 -2Z', q(NUI))+p('M-168 -78Q0 -52 168 -78L166 -68Q0 -42 -166 -68Z', q('#a8584b'))+p('M-156 -48Q0 -24 156 -48L154 -43Q0 -19 -154 -43Z', q(BOR))
    return g(f'translate(540 {y:.1f}) scale({e:.4f}) rotate({b:.2f})', s)
def _lant(q): return R(114, -60, 6, 44, q(NUI))+pg((104, -106), (130, -106), (126, -62), (108, -62), c=q(IVO))+pg((100, -106), (117, -124), (134, -106), c=q(NUI))+R(104, -62, 26, 6, q(NUI))
def nuit29(t):
    s, a = paris_large(t); z = zoom(1.0, 1.07, _f(68.6, 71, t))*zoom(1, 8.5, douce(70.35, 71.45, t)); f = pres(z, s+barque(t), XA, 1010)
    return f+(R(0, 0, 1080, 1360, NN, op=a) if a > 0 else '')+(R(0, 0, 1080, 1360, NN, op=rampe(71.1, 71.4, t)) if t > 71.1 else '')


# ------------------------------------------------------------ 30 à 33 : le cimetière des Innocents
ARC30 = 'M-1400 -900H2500V2300H930V470Q930 90 540 90Q150 90 150 470V2300H-1400Z'
def portail(t):
    s = p(ARC30, NN)+p('M150 1400V470Q150 90 540 90Q930 90 930 470V1400', 'none', BOR, 12)+p('M112 1400V470Q112 52 540 52Q968 52 968 470V1400', 'none', '#2a0b10', 8)
    return s+''.join(pg((540+(390+dx)*C(a)-9, 470-(380+dx)*S(a)), (540+(390+dx)*C(a)+9, 470-(380+dx)*S(a)), (540+(440+dx)*C(a)+9, 470-(425+dx)*S(a)), (540+(440+dx)*C(a)-9, 470-(425+dx)*S(a)), c='#2a0b10') for a in [PI*(i+.5)/11 for i in range(11)] for dx in (14,))
def crane(x, y, k, c, c2): return g(f'translate({x} {y}) scale({k})', p('M-14 0V-8Q-22 -14 -22 -28Q-20 -48 0 -48Q20 -48 22 -28Q22 -14 14 -8V0Z', c)+el(-8.5, -25, 6, 7, c2)+el(8.5, -25, 6, 7, c2)+p('M0 -18L-3.4 -11H3.4Z', c2))
def ossuaire(t):
    """Les charniers, de face : le toit, les crânes rangés dessous, trois arches ; au milieu, la lueur d'un feu."""
    f = 1+.02*S(t*11)+.015*S(t*17.3); s = R(-10, -10, 1100, 1400, ENC)+el(540, 640, 470*f, 470*f, BOR)+el(540, 640, 350*f, 350*f, BRI)
    s += R(-10, -10, 1100, 300, NUI)+''.join(R(i*45-4, -10, 4, 290, ENC) for i in range(25))+R(-10, 280, 1100, 14, BRI)+R(-10, 294, 1100, 92, NN)+''.join(crane(45+i*66, 378, 1.35, PEAU if i % 2 else RV, NN) for i in range(16))+R(-10, 384, 1100, 14, BRI)
    s += sym(R(150, 398, 60, 610, '#3d0f14')+p('M210 1008V560Q210 440 300 440Q390 440 390 560V1008Z', NN)+p('M210 1008V560Q210 440 300 440Q390 440 390 560V1008', 'none', '#7a2326', 9)+R(376, 398, 26, 610, '#3d0f14')+R(370, 470, 38, 12, '#7a2326'))
    s += el(540, 660, 172*f, 172*f, '#d98a78')+el(540, 660, 128*f, 128*f, PEAU)
    return s+R(-10, 1008, 1100, 500, NUI)+R(-10, 1008, 1100, 5, BRI)+pg((420, 1013), (660, 1013), (860, 1400), (220, 1400), c=BOR)+sym(R(248, 1030, 10, 92, NN)+R(222, 1054, 62, 10, NN))
YL, HL = 1050, 480
def verseur(t):
    """Il lève le flacon : l'épaule, puis le coude. Le parfum tombe en fils."""
    a1, a2, inc = rampe(71.95, 72.75, t), rampe(72.15, 72.9, t), rampe(72.7, 73.15, t); Q = {}; e = HL/138
    def cost(q):
        bras_a(q, (4, mix(4, 158, a1)), (2, mix(6, 214, a2))); Q['m'] = q['bras'][1]['main']; return homme(q, NN)
    s = MA.figure(MA.JOINT, cost, NN, .84, pose=1, face=1); mx, my = Q['m']; R_ = mix(0, -142, inc); F = g(f'translate({mx:.2f} {my:.2f}) rotate({R_:.1f}) scale(.105) translate(0 96)', flacon(.62*(1-rampe(72.85, 74.0, t)), t, '#5a1a1c', IVO, CV, bouchon=False)); gx, gy = mx+S(math.radians(R_))*2.4, my-5.4*C(math.radians(R_))
    return g(f'translate(540 {YL}) scale({e:.4f})', s+F), (540+gx*e, YL+gy*e)
def cascade(t, X, Y):
    if t < 72.9: return ''
    s = ''; k = rampe(72.9, 73.7, t)
    for i, (dx, w) in enumerate(((-150, 26), (-84, 24), (-26, 20), (40, 22), (98, 24), (160, 26))):
        P = spline([(X, Y), (mix(X, 540+dx*.25, .7), Y+16), (540+dx*.62, 660), (540+dx*.72, 800), (540+dx*.85, 940), (540+dx*1.15, 1052), (540+dx*2.1, 1090)], 100); s += fum(pousse(P, 0, min(1, max(.02, k*1.12-.02*i))), w, t, n=8, gr=i+2, vit=2.2, a=6, gaze=.10, bouts=(.1, .3))
    return s
def scene_innocents(t):
    b = douce(73.75, 74.7, t); v, (X, Y) = verseur(t); s = ossuaire(t)
    s += el(540, 1068, 330*rampe(73.1, 74.0, t), 44*rampe(73.1, 74.0, t), CV, op=.30)+cascade(t, X, Y)+v+cascade_dev(t, X, Y); return s
def cascade_dev(t, X, Y):
    if t < 72.95: return ''
    s = ''; k = rampe(72.95, 73.7, t)
    for i, dx in enumerate((-46, 8, 60)): P = spline([(X, Y), (mix(X, 540, .6), Y+20), (540+dx*.8, 700), (540+dx, 860), (540+dx*1.3, 1056)], 80); s += fum(pousse(P, 0, max(.02, k)), 16, t, n=5, gr=i+12, vit=2.2, a=5, gaze=.0, bouts=(.1, .3))
    return s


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
    """30 à 32."""
    v, (X, Y) = verseur(t); k = cam31(t); s = ossuaire(t); fi = 1-rampe(77.3, 78.2, t)
    s += el(540, 1068, 330*rampe(73.1, 74.0, t), 44*rampe(73.1, 74.0, t), CV, op=.30)+cascade(t, X, Y)+v+cascade_dev(t, X, Y)
    if t > 74: s += rodeurs(t)
    s = pres(k, s, 540, 900)+pres(zoom(1, 1.75, douce(73.9, 76.2, t))*mix(.93, 1, rampe(71.4, 72.2, t)), portail(t), 540, 900)
    if t > 76.9 and fi > 0: P = spline([(540, 980), (600, 860), (500, 740), (590, 610), (520, 480), (610, 340)], 90); s += fum(pousse(P, rampe(77.4, 78.3, t)*.98, 1), 64*fi+8, t, gr=11, op=.95*rampe(76.9, 77.2, t))      # le rouge file entre eux
    s += premiers(t) if t > 75 else ''
    if t > 77.5: s += R(0, 0, 1080, 1360, NN, op=rampe(77.7, 78.4, t))
    return s+(R(0, 0, 1080, 1360, NN, op=1-rampe(71.4, 71.95, t)) if t < 71.95 else '')
RANGEE = [(1, 118, 1.52, -1), (0, 296, 1.62, 1), (2, 800, 1.60, -1), (3, 968, 1.56, 1), (6, 210, 1.36, 1), (4, 882, 1.38, -1)]
def fiers(t):
    """33 : ils se redressent, côte à côte, face à nous. Entre eux, il n'y a plus personne : un flacon par terre."""
    L = rampe(78.55, 79.15, t); s = pres(cam31(77), ossuaire(t), 540, 900); re = rampe(78.95, 79.75, t)
    for k, x, e, sg in RANGEE[4:]+RANGEE[:4]: s += g(f'translate({x} {1118 if e > 1.4 else 1064}) rotate({sg*mix(7, -1, re):.2f}) scale({e*mix(.97, 1, re):.4f} {e*mix(.84, 1.04, re):.4f})', assassin(k, t, .95*L, re, .9*re+.05))
    s += p('M380 1130Q540 1104 700 1130Q760 1150 700 1170Q540 1194 380 1170Q320 1150 380 1130Z', '#8a3230', op=.55)+p('M452 1196H640L700 1210H500Z', NN, op=.6)+g('translate(540 1136) rotate(-72) scale(.62)', flacon(.10, t, '#4a1016', IVO, CV, bouchon=False))
    return s+(R(0, 0, 1080, 1360, NN, op=1-L) if L < 1 else '')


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
    """Chaque ligne se lève doucement, avec la voix ; la lumière de la lune la découvre."""
    s = ''; out = rampe(83.95, 84.35, t)
    for n, (txt, a, T, y) in enumerate(LIGNES):
        d, w = mot(txt, T); u = rampe(a-.10, a+.55, t); 
        if u > 0: s += g(f'translate({540-w/2:.1f} {y+22*(1-u)-14*out:.1f})', f'<g fill="{teinte(CREME, CA if T > 100 else NN, u*(1-out))}" fill-opacity="{min(1, 1.3*u)*(1-out):.3f}">{d}</g>')
    d, w = mot('Patrick Süskind', 42); a = rampe(83.25, 83.75, t)*(1-out); return s+(g(f'translate({540-w/2:.1f} 862)', f'<g fill="#8a3230" fill-opacity="{a:.3f}">{d}</g>') if a > 0 else '')
def scene_phrase(t):
    m = douce(79.6, 80.45, t); s = dep(0, -980*(1-m), ciel34(t)+toit34(t))
    if m < 1: s += dep(0, 1360*m*1.0, clip('M-10 -2H1100V1400H-10Z', fiers(t)))
    return s+phrase(t)


# ------------------------------------------------------------ 35 : le flacon sur le mur, devant la lune. Une main ouverte, une main qui tient un couteau
def main_ouverte(k=1.):
    pe, om = '#e0a392', '#b9705f'; s = p('M-620 -58Q-300 -50 -150 -44L-150 52Q-300 62 -620 76Z', NN)+p('M-620 -58Q-300 -50 -150 -44L-150 -34Q-300 -40 -620 -47Z', '#8a3230')+p('M-164 -50Q-140 -54 -122 -46L-122 52Q-142 62 -164 56Z', IVO)+p('M-164 22Q-142 28 -122 20L-122 52Q-142 62 -164 56Z', PEAU)
    s += p(forme([(-124, -34, 1), (-84, -42), (-44, -40), (-10, -30), (6, -14), (8, 14), (-10, 36), (-60, 44), (-124, 40, 1)]), pe)
    for a, b, l, w in ((-6, -24, 104, 15), (6, -4, 122, 16), (4, 16, 112, 15), (-8, 33, 84, 13)): s += p(forme([(a-10, b-w*.6), (a+l*.45, b-w*.62-3), (a+l*.92, b-w*.40+1), (a+l, b+2), (a+l*.92, b+w*.45), (a+l*.45, b+w*.5), (a-10, b+w*.6)]), pe)+p(forme([(a+10, b+w*.20), (a+l*.45, b+w*.16), (a+l*.95, b+w*.22), (a+l*.9, b+w*.45), (a+l*.45, b+w*.5), (a-6, b+w*.58)]), om, op=.7)
    return g(f'scale({k})', s+p(forme([(-78, -36), (-52, -66), (-22, -92), (4, -104), (14, -92), (-6, -72), (-22, -46), (-30, -28)]), pe)+p(forme([(-30, -28), (-22, -46), (-6, -72), (14, -92), (10, -84), (-8, -60), (-14, -30)]), om, op=.7)+p(forme([(-124, 14, 1), (-70, 22), (-10, 20), (6, 18), (-10, 36), (-60, 44), (-124, 40, 1)]), om, op=.6))
def main_couteau(k=1.):
    pe, om = '#c4705c', '#7a2f28'; s = p('M620 -64Q300 -52 146 -46L146 52Q300 64 620 82Z', NN)+p('M620 -64Q300 -52 146 -46L146 -36Q300 -42 620 -53Z', '#8a3230')+''.join(p(f'M{150+i*16} {-48+i}l-14 {10+i % 2*9}l12 8Z', NN) for i in range(5))
    s += p('M60 -10L-128 -22Q-176 -8 -214 22Q-150 22 -110 18L60 16Z', IVO)+p('M60 6L-120 4Q-170 8 -214 22Q-150 22 -110 18L60 16Z', RV)+R(44, -16, 16, 40, '#7a2326')+R(56, -11, 86, 27, '#3a0f14')
    s += p(forme([(150, -40, 1), (116, -42), (80, -40), (62, -26), (58, -4), (62, 20), (78, 38), (112, 44), (150, 44, 1)]), pe)+''.join(p(forme([(56+i*0, -34+i*19), (74, -40+i*19), (108, -36+i*19), (112, -26+i*19), (104, -19+i*19), (70, -20+i*19), (55, -26+i*19)]), pe)+p(forme([(58, -24+i*19), (72, -21+i*19), (104, -20+i*19), (111, -26+i*19), (106, -17+i*19), (70, -17+i*19)]), om) for i in range(4))
    return g(f'scale({k})', s+p(forme([(128, -40), (104, -58), (74, -58), (56, -46), (66, -36), (96, -38), (120, -22)]), pe)+p(forme([(150, 18, 1), (118, 26), (84, 36), (112, 44), (150, 44, 1)]), om, op=.7))
def final(t):
    m = douce(84.05, 85.2, t); jo = rampe(86.75, 87.72, t); sor = douce(86.7, 87.65, t); r = mix(mix(RLU, 318, m), 234, jo); y = mix(mix(590, 470, m), 500, jo); c = teinte(CREME, IVO, max(m*.5, jo))
    s = R(-20, -20, 1120, 1400, teinte('#1c070d', BRI, jo))+groupe(etoiles(t, 1000, 60), 1-jo)+groupe(ciel(BRI, '#c05a47', 0)[len(R(-1200, -1600, 3500, 4600, BRI)):], jo)+el(540, y, r*1.13, r*1.13, teinte(teinte('#1c070d', c, .18), BRI, jo))+el(540, y, r, r, c)+groupe(lune(540, y, r, c, PEAU).split('/>', 2)[2], 1-jo)
    s += toit34(t, 520*m) if m < 1 else ''
    d = 760*(1-m)+980*sor; Y = 1040; s += dep(0, d, lueur(540, 880, 420, .5*(1-jo), 'lueurr')+p(cale([(-20, Y), (1100, Y), (1100, 2300), (-20, 2300)], 3, 77, 60), '#2a0b10')+R(-20, Y, 1120, 12, '#c4705c')+''.join(R(-60+i*182+(91 if j % 2 else 0), Y+24+j*82, 174, 72, ('#33101a', '#3a0f14', '#2f0d13')[(i+j) % 3]) for j in range(5) for i in range(8)))
    pl = .16+.03*S(2.6*t); s += dep(0, d, el(556, Y+4, 176, 13, NN, op=.8)+p(f'M430 {Y+12}H690L760 {Y+40}H500Z', CV, op=.22)+g(f'translate(540 {Y-160}) scale(1.6)', flacon(pl, t, '#5a1a1c', IVO, CV, bouchon=False)))
    a = sort(84.9, 86.3, t); b = sort(85.2, 86.6, t); s += g(f'translate({mix(-330, 214, a)-760*sor+5*S(2.2*t):.1f} {886+4*S(1.7*t):.1f}) rotate({mix(8, -3, a):.1f})', main_ouverte(1.12))+g(f'translate({mix(1420, 886, b)+760*sor+5*S(2.5*t+1):.1f} {884+4*S(1.9*t+2):.1f}) rotate({mix(-8, 3, b):.1f})', main_couteau(1.12))
    return s


def acte3(t):
    if t < 58.0: return nuque(t)
    if t < TV: return place_haut(t)
    if t < 68.6: return scene_allee(t)
    if t < 71.4: return nuit29(t)
    if t < 78.45: return scene_innocents(t)
    if t < 79.6: return fiers(t)
    if t < 84.05: return scene_phrase(t)
    return final(t)+phrase(t)
