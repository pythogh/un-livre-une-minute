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
    k = douce(57.05, 58.2, t); z = 1+.05*_f(54.6, 57.6, t); H_ = 1560; Y = 1990+900*m
    F = fum(pousse(spline([(590, 640), (650, 655), (700, 580), (640, 500), (720, 380), (860, 330), (820, 180), (940, 60), (900, -80)], 120), 0, rampe(56.35, 58.0, t)), np.linspace(10, 60, 120)*rampe(56.3, 57.6, t), t, n=14, gr=3, ep=2.4)
    b = lui24(t)
    return pres(z*zoom(1, 8.5, k), s+F+b, 540, 815)+(R(0, 0, 1080, 1360, NN, op=rampe(58.0, 58.2, t)) if t > 58.0 else '')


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
    z = zoom(2.4, .86, douce(58.2, 60.2, t)); ou = douce(60.3, 61.25, t); nu = rampe(60.65, 61.18, t); RK = 330; s = R(0, 0, 1080, 1360, CREME)+(el(CXH, CYH, RK, RK, IVO, op=nu) if nu > 0 else '')
    B = []; T = ''; pa = rampe(58.7, 60.5, t); Rf = 90+900*pa
    for r, a, k, e, f in RONDE:
        w = math.exp(-((r-Rf)/150)**2)*(1-ou); r2 = r*z; r2 = mix(r2, math.sqrt(r2*r2*.8+(RK+44)**2), ou); a2 = a+.05*w+ou*min(.5, 46/r)*S(7*f); X, Y = CXH+r2*C(a2), CYH+r2*S(a2)
        if not (-60 < X < 1140 and -70 < Y < 1430): continue
        an = math.degrees(a)+90+180; T += mets(X, Y, z*(1+.10*w)*(1+.012*S(1.9*t+f)), tete_haut(k, ENCH[e]), an+3*S(1.4*t+f)); B.append((X, Y))
    s += ''.join(p(f'M{X-30*z:.1f} {Y+4:.1f}L{X-10*z:.1f} {Y+52*z:.1f}H{X+34*z:.1f}L{X+34*z:.1f} {Y:.1f}Z', '#c98a7b', op=.55) for X, Y in B)+T
    if nu > 0:                                                                 # la foule tombe dans l'ombre ; le rond de lumière reste
        s += f'<path d="M-10 -10H1100V1400H-10Z{rond(CXH, CYH, RK)}" fill="#7a1c1e" fill-rule="evenodd" fill-opacity="{min(1, nu*2.2):.3f}"/>'+f'<path d="M-10 -10H1100V1400H-10Z{rond(CXH, CYH, RK)}" fill="{NN}" fill-rule="evenodd" fill-opacity="{nu**3:.3f}"/>'
    i = rampe(60.4, 61.2, t); P = spirale(34*z, 760, 2.15, -.6); s += fum(pousse(P, .9*i, max(rampe(58.55, 60.7, t), .9*i+.05)), np.linspace(26, 92, 220), t, n=22, gr=5, tours=3.2, a=7, op=1-i) if t > 58.6 and i < 1 else ''
    s += lui_haut(CXH, CYH, z)
    h = 1-sort(58.2, 59.5, t); return s+(el(CXH, CYH, 20*z+900*h**1.6, 21*z+900*h**1.6, NN) if h > 0 else '')


# ------------------------------------------------------------ 26 à 28 : l'allée ; on aime son parfum, pas lui ; il s'en va
def allee_c(t):
    k = douce(61.2, 61.95, t); return mix(CYH, 480, k), 330, k
def deux_foules(t, L, dx, d=0):
    q = lambda c: teinte(NN, c, L); s = ''
    for j, (y, k, x0, f) in enumerate(((800, .50, 172, .85), (850, .66, 206, .6), (920, .88, 256, .35), (1020, 1.18, 330, .12), (1160, 1.6, 430, 0.))):
        for i in range(9):
            for sg in (-1, 1): x = 540+sg*(x0+dx+i*78*k+(20*k if j % 2 else 0)); s += tete(x, y+d*(.7+.2*j)+3*S(1.7*t+i+j*2), k, (0, 1, 2, 0, 3, 1)[(i*2+j+(sg > 0)) % 6], q(teinte(NUI, BOR, f)), q(teinte(PEAU, BOR, f*.8))) if -90 < x < 1170 else ''
    bas = lambda sg: poly([(540+sg*(700+dx), -400), (540+sg*(60+dx), -400), (540+sg*(132+dx), 790+d*.3), (540+sg*(424+dx), 1400), (540+sg*(700+dx), 1400)]); return clip(bas(-1), s)+clip(bas(1), s)
def pas_dos(t): return MA.distance(t, 61.6, 63.7, 1., .5, .7)
def soleil28(t): return 480+870*rampe(67.15, 68.5, t)
def allee(t):
    y, r, k = allee_c(t); L = rampe(61.3, 61.95, t)*(1-rampe(65.25, 65.85, t)); jo = rampe(61.3, 61.95, t); nu = rampe(67.3, 69.1, t); so = rampe(65.25, 65.85, t)
    c = teinte(teinte(teinte(NN, BRI, jo), '#4a1016', so), '#5c141a', rampe(66.6, 67.4, t)); c = teinte(c, '#2a0b10', nu); s = R(0, 0, 1080, 1360, c)+groupe(ciel(c, teinte(c, PEAU, .16), t), jo)
    cs = teinte(teinte(IVO, '#d9402f', rampe(67.2, 68.1, t)), CF, rampe(68.1, 68.5, t)); s += el(540, soleil28(t) if t > 67 else y, r*1.17, r*1.17, teinte(c, PEAU, .14), op=jo)+el(540, soleil28(t) if t > 67 else y, r, r, cs)
    s += paris_nuit(t) if t > 68.3 else ''
    sol = teinte(teinte(NN, '#4a1016', jo), NUI, so); yh = mix(790, 940, rampe(66.6, 67.25, t)) if t > 63 else mix(965, 790, rampe(61.3, 61.75, t)); s += R(-10, yh, 1100, 700, teinte(sol, NN, nu*.5))
    lw = 1-rampe(66.2, 66.65, t); s += clip(f'M-10 {yh:.1f}H1100V1400H-10Z', pg((540-128, 790), (540+128, 790), (540+420, 1400), (540-420, 1400), c=eteins(teinte(PEAU, RD, so), 1-jo*(1-.35*so)*max(0, lw)))+pg((540-60, 790), (540+60, 790), (540+190, 1400), (540-190, 1400), c=eteins(teinte(IVO, PEAU, so), 1-jo*(1-.35*so)*max(0, lw)))) if lw > .01 and jo > .01 else ''
    return s
def lui_debout(t):
    """D'en haut à debout : il se redresse avec la caméra ; il marche dans l'allée ; il s'arrête ; puis il se tourne et s'en va."""
    k = douce(61.2, 61.95, t); d = pas_dos(t); Y = mix(CYH, mix(985, 880, d), k); h = mix(420, 330, d); ph = PI*1.55*(t-61.6); m = rampe(61.7, 62.0, t)*(1-rampe(63.35, 63.7, t))
    if t < 66.6:
        s = ombre_longue(540, Y-2, 20, 330*k, BOR, .9*k*(1-rampe(66.0, 66.55, t)), 2.4) if k > .3 else ''
        f = _fig(MA.JOINT, NN, pose=1, face=1, dos=m, pw=ph); e = h/138; s += g(f'translate(540 {Y:.1f}) scale({e:.4f} {e*mix(.12, 1, rampe(61.22, 61.55, t)):.4f})', f) if k > 0 else ''
        return s+(lui_haut(540, Y-(40*(k)), .86*(1-.35*k), 1-rampe(.06, .22, k)) if k < .24 else '')
    fa = 1-rampe(66.6, 66.98, t); cy, po = marche28(t); Y = 880+60*rampe(66.9, 68.6, t); h = mix(330, 400, rampe(66.9, 68.6, t)); e = h/138
    return g(f'translate(540 {Y:.1f}) scale({e:.4f})', MA.figure(cy, lambda q: homme(q, NN), NN, .84, pose=po, face=fa))
M0, M1 = 66.85, 71.75
def chemin28(t): return MA.distance(t, M0, M1, 760, .7, .9)
def marche28(t):
    e = 400/138; n = round(760/(MA.PAS*e)); return MA.JOINT+chemin28(t)/760*n/2, max(1-rampe(M0, M0+.4, t), rampe(M1-.45, M1, t))
def mains27(t):
    """Toutes les mains se tendent vers le parfum. Aucune vers lui."""
    s = ''; b = rampe(65.1, 65.8, t)
    for j, (x, y, k, r) in enumerate(((60, 700, .78, 24), (190, 780, .62, 20), (-20, 860, .95, 26), (285, 850, .5, 16), (120, 940, .86, 24))):
        for sg in (-1, 1): q = 1-sort(63.75+.08*j+(.05 if sg > 0 else 0), 64.6+.08*j, t); s += g(f'translate(540 0) scale({-sg} 1) translate(-540 0)', bras_leve(x, y+800*max(q, b)+9*S(t*4.6+j*2+sg), k*1.2, r+4*S(t*3.7+j+sg), 0, NN, teinte(PEAU, BOR, b)))
    return s
def parfum27(t):
    """Il quitte ses épaules, monte, s'étale au-dessus de la foule, et part."""
    if t < 62.1: return ''
    Y = mix(985, 880, pas_dos(t))-.80*mix(420, 330, pas_dos(t)); P = spline([(552, Y+8), (600, Y-70), (520, Y-150), (610, 380), (500, 260), (380, 170), (520, 90), (760, 150), (900, 90), (1000, -40), (1160, -160)], 150)
    return fum(pousse(P, douce(64.3, 65.9, t)*.995, max(rampe(62.1, 64.1, t), douce(64.3, 65.9, t)*.995)), np.linspace(30, 96, 150), t, n=22, gr=8, tours=2.2)
def scene_allee(t):
    s = allee(t); L = rampe(61.3, 61.95, t)*(1-rampe(65.25, 65.85, t))
    if t < 66.2: s += deux_foules(t, L, 330*(1-douce(61.25, 62.1, t)), 900*douce(65.2, 66.2, t))
    if t < 68.7: s += lui_debout(t) if t < 66.6 else ''
    s += parfum27(t)+(mains27(t) if 63.7 < t < 65.9 else '')
    if t >= 66.6: s += quai(t)+lui_debout(t)+portail(t)
    return s


# ------------------------------------------------------------ 29 : Paris, la nuit. Notre-Dame, la lune, le pont ; il marche toujours
def paris_nuit(t):
    m = 1-rampe(68.3, 69.7, t); s = dep(0, 900*m, el(540, 430, 300*1.17, 300*1.17, '#4a1016')+el(540, 430, 300, 300, PEAU))
    s += dep(0, 1000*m, notre_dame(540, 945, 2.0, '#8a2b28', BOR, ENC))+dep(0, 1150*m, sym(maison(20, 950, 220, 470, '#5c141a', ENC, '#7a2326', 1, ((1, 1), (2, 2)), ca=PEAU)+maison(228, 950, 190, 330, '#4a1016', NUI, '#6b1c20', 2, ((0, 1),), ca=PEAU)))
    return s
def quai(t):
    """Le parapet, puis les arches du Pont-Neuf et la Seine ; ils défilent à la vitesse exacte de ses pas."""
    k = rampe(68.2, 69.6, t); Y = 940; x = chemin28(t)*400/400; s = R(-10, mix(1400, Y, 1), 1100, 700, teinte(NN, '#1c070a', k)) if t > 66.8 else ''
    up = rampe(66.75, 67.3, t); s = groupe(R(-10, Y, 1100, 700, NUI)+R(-10, Y, 1100, 6, teinte(BRI, PEAU, k)), up)
    if k > 0:
        q = lambda c: teinte(NUI, c, k); s += R(-10, Y+44, 1100, 5, q(BOR))
        for i in range(-1, 6):
            X = i*430-x+110
            if -420 < X < 1500: s += p(f'M{X-165} 1400V1180Q{X-165} 1040 {X} 1040Q{X+165} 1040 {X+165} 1180V1400Z', q('#3d0f14'))+p(f'M{X-165} 1400V1180Q{X-165} 1040 {X} 1040Q{X+165} 1040 {X+165} 1180V1400', 'none', q(BOR), 9)+''.join(R(X-w/2+5*S(1.8*t+j), 1236+j*30, w, 7, q(RD)) for j, w in enumerate((120, 190, 90, 150)))+p(f'M{X+165} 1400V1230L{X+215} 1170L{X+265} 1230V1400Z', q(ENC))+R(X+200, Y+10, 30, 24, q(BOR))
    return s


# ------------------------------------------------------------ 30 : le cimetière des Innocents
XP0, XP1 = 70.25, 71.95
ARC30 = 'M-10 -10H1100V1400H930V470Q930 90 540 90Q150 90 150 470V1400H-10Z'
def portail_x(t): return 2700*(1-douce(XP0, XP1, t))
def portail(t):
    x = portail_x(t)
    if x > 2660: return ''
    s = p('M-1390 -10H1100V1400H930V470Q930 90 540 90Q150 90 150 470V1400H-1390Z', NN)+p('M150 1400V470Q150 90 540 90Q930 90 930 470V1400', 'none', BOR, 12)+p('M112 1400V470Q112 52 540 52Q968 52 968 470V1400', 'none', '#2a0b10', 8)
    for j in range(8): s += ''.join(R(-1380+i*190+(95 if j % 2 else 0), 20+j*170, 178, 158, '#1a0709') for i in range(6))
    return dep(x, 0, s)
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


# ------------------------------------------------------------ 31 à 34 : vus du ciel, ils viennent
def voleur(k, L=1., lame=1.):
    """Vu d'en haut, tourné vers le centre (vers le haut) : cape, épaules, chapeau crevé ; une lame parfois."""
    q = lambda c: teinte(NN, c, L); s = p('M-62 26C-70 -8 -40 -30 -14 -32H14C40 -30 70 -8 62 26C70 90 52 150 30 176Q0 150 -30 178C-52 150 -70 90 -62 26Z', q(BRI))+p('M-59 27C-66 -6 -38 -27 -14 -29H14C38 -27 66 -6 59 27C66 90 49 145 29 170Q0 145 -29 172C-49 145 -66 90 -59 27Z', NUI)
    if k % 4 == 1: s += groupe(p('M44 -20L58 -96L64 -94L58 -18Z', q(IVO))+R(42, -26, 20, 9, q(BRI)), lame)
    if k % 3 == 0: return s+el(0, 0, 46, 43, q(BRI))+el(0, -2, 44, 41, NN)+el(0, 0, 24, 23, q(BOR))+el(0, -2, 21, 20, NN)
    if k % 3 == 1: return s+p('M0 -52C14 -44 36 -10 48 14C50 25 40 31 30 28C10 22 -10 22 -30 28C-40 31 -50 25 -48 14C-36 -10 -14 -44 0 -52Z', q(BRI))+p('M0 -49C13 -41 34 -9 45.5 14C47 22 39 28 30 25C10 19 -10 19 -30 25C-39 28 -47 22 -45.5 14C-34 -9 -13 -41 0 -49Z', NN)+el(0, -4, 20, 21, q(BOR))+el(0, -6, 17, 18, NN)
    return s+el(0, 0, 29, 31, q('#7a2326'))+el(0, -2, 26, 28, NUI)
def cercle_r(t):
    r = mix(1050, 480, sort(74.7, 76.6, t)); r = mix(r, 74, douce(76.6, 78.2, t)); r = mix(r, 430, douce(78.75, 80.2, t)); return mix(mix(r, 600, douce(80.1, 81.0, t)), 1080, douce(84.0, 85.1, t))
def haut_nuit(t):
    """Le rond de lumière sur le sol du cimetière. Il est au milieu, puis il n'y est plus."""
    b = douce(73.75, 74.7, t); L = rampe(74.0, 74.7, t); re = douce(80.1, 81.0, t); rr = mix(mix(330, 350, _f(74.7, 78, t)), 455, re); s = ''
    c = teinte(PEAU, CREME, re); s += R(-10, -10, 1100, 1400, ENC)+''.join(p(f'M{540+1200*C(a):.1f} {620+1200*S(a):.1f}L{540+rr*C(a):.1f} {620+rr*S(a):.1f}', 'none', '#3d0f14', 4) for a in [PI*i/12+.13 for i in range(24)])+''.join(el(540, 620, r_, r_, 'none', '#3d0f14', 4) for r_ in (rr+120, rr+260, rr+410))
    s += el(540, 620, rr*1.16, rr*1.16, BOR)+el(540, 620, rr, rr, c)
    pal = 1-rampe(77.2, 78.2, t)
    if pal > .01:
        for i, a0 in enumerate((0, 2.1, 4.2)): s += fum(spirale(30, 300*mix(1, .35, douce(76.6, 78.1, t)), .62, a0+.25*(t-74), 110), np.linspace(20, 62, 110), t, n=12, gr=i+4, op=pal*L, tours=1.6, a=6)
    if t < 78.2: s += lui_haut(540, 620, 1.5)
    fl = rampe(78.6, 78.7, t)
    if t > 78.4: s += flacon_sol(t)
    r = cercle_r(t); n = 12; ses = 1-.25*douce(76.6, 78.2, t)*(1-douce(78.75, 80.2, t))
    for i in range(n):
        if r > 1020 and t > 80: break
        a = 2*PI*i/n+.13+(.10*_al(5, i)); mv = abs(cercle_r(t+.03)-cercle_r(t-.03))/.06; bal = S(PI*1.6*t+i*1.9)*min(1, mv/160); q_ = r*(1+.13*_al(6, i)*min(1, r/400))+7*S(1.7*t+i*2)
        X, Y = 540+q_*C(a)-12*bal*S(a), 620+q_*S(a)+12*bal*C(a); s += g(f'translate({X:.1f} {Y:.1f}) rotate({math.degrees(a)-90+4*bal:.1f}) scale({1.24*ses:.3f}) rotate({0})', voleur(i, 1., rampe(300, 400, r)))
    if 77.7 < t < 79.4: s += el(540, 620, 150*rampe(77.75, 78.3, t)*(1-rampe(78.7, 79.3, t)), 150*rampe(77.75, 78.3, t)*(1-rampe(78.7, 79.3, t)), NUI)
    return s
XV, YV = 540, 930                                                               # le flacon, tombé là
def flacon_sol(t):
    k = douce(84.05, 86.6, t); x, y = mix(XV, 540, k), mix(mix(620, YV, douce(79.0, 80.6, t)), 500, k); K = mix(.40, 2.34, k); a = mix(-64, 0, douce(84.05, 86.2, t)); gou = (.12+.012*S(t*5)*k)*(1-rampe(86.7, 87.4, t)); f = rampe(87.0, 87.72, t); tc = teinte(BOR, BRI, f)
    return g(f'translate({x:.1f} {y:.1f}) rotate({a:.1f}) scale({K:.4f})', p('M-100 60Q0 130 100 60L80 100Q0 140 -80 100Z', NN, op=.25*(1-k))+flacon(gou, t, IVO, tc, CV, bouchon=False, cou=teinte(IVO, BRI, f), reflet=teinte(PEAU, IVO, f)))
def ombre_debout(t):
    """De debout à vu d'en haut : la caméra passe au-dessus de lui."""
    b = douce(73.75, 74.7, t); s = haut_nuit(t); return s
def scene_bascule(t):
    b = douce(73.75, 74.7, t)
    if b <= 0: return scene_innocents(t)+portail(t)
    bs = rampe(73.95, 74.3, t); v, (X, Y) = verseur(t); y = mix(1068, 620, b); ry = mix(44, 330, b)
    if b >= .999: return haut_nuit(t)
    mur = clip('M-10 -400H1100V1009H-10Z', ossuaire(t)); s = R(-10, -10, 1100, 1400, NUI)+groupe(clip('M-10 1008H1100V1400H-10Z', ossuaire(t)), 1-rampe(.0, .4, b))+groupe(haut_fond(), rampe(.45, 1, b))+el(540, y, 330*1.16, ry*1.16, BOR, op=rampe(.05, .5, b))+el(540, y, 330, ry, teinte(CV, PEAU, rampe(0, .8, b)), op=mix(.30, 1, rampe(0, .4, b)))+dep(0, -1080*b, mur)
    for i, a0 in enumerate((0, 2.1, 4.2)): P = spirale(30, 300, .62, a0+.25*(t-74), 110); P = np.c_[P[:, 0], y+(P[:, 1]-620)*ry/330]; s += fum(P, np.linspace(20, 62, 110), t, n=12, gr=i+4, op=rampe(.3, .95, b), tours=1.6, a=6)
    e = 1-rampe(0, .5, b); s += groupe(cascade(t, X, Y), e) if e > 0 else ''
    s += g(f'translate(540 {mix(YL, 620, b):.1f}) scale(1 {mix(1, .06, bs):.4f}) translate(-540 {-YL})', v)+groupe(cascade_dev(t, X, Y), e)
    return s+lui_haut(540, mix(YL, 620, b)-HL*.8*(1-bs), 1.5*mix(.6, 1, b), rampe(.5, .95, bs))+dep(0, 0, g(f'translate(540 640) scale({zoom(1, 1.9, b):.4f}) translate(-540 -640)', portail(t)))
def haut_fond(): rr = 330; return R(-10, -10, 1100, 1400, ENC)+''.join(p(f'M{540+1200*C(a):.1f} {620+1200*S(a):.1f}L{540+rr*C(a):.1f} {620+rr*S(a):.1f}', 'none', '#3d0f14', 4) for a in [PI*i/12+.13 for i in range(24)])+''.join(el(540, 620, r_, r_, 'none', '#3d0f14', 4) for r_ in (rr+120, rr+260, rr+410))


# ------------------------------------------------------------ 34 : la phrase. Un fil de parfum passe et l'écrit
@lru_cache(4)
def _fonte():
    from fontTools.ttLib import TTFont; import os
    return TTFont(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'EBGaramond.ttf'))
@lru_cache(200)
def mot(txt, taille):
    from fontTools.pens.svgPathPen import SVGPathPen; F = _fonte(); G_ = F.getGlyphSet(); cm = F.getBestCmap(); k = taille/F['head'].unitsPerEm; x = 0; s = ''
    for ch in txt: n = cm[ord(ch)]; pen = SVGPathPen(G_); G_[n].draw(pen); s += f'<path transform="translate({x*k:.2f} 0) scale({k:.5f} {-k:.5f})" d="{pen.getCommands()}"/>'; x += F['hmtx'][n][0]
    return s, x*k
LIGNES = [('« Pour la première fois,', 80.28, 81.40, 76, 452), ('ils avaient fait', 81.40, 82.22, 76, 546), ('quelque chose', 82.22, 82.86, 76, 640), ('par amour. »', 82.86, 83.5, 104, 752)]
def phrase(t):
    s = ''; B = []; out = rampe(83.95, 84.4, t)
    for txt, a, b, T, y in LIGNES:
        d, w = mot(txt, T); x0 = 540-w/2; u = _f(a, b, t); X = x0-30+(w+60)*u; B.append((x0, x0+w, y, a, b, T))
        if u <= 0: continue
        col = teinte(CA if T > 90 else NN, CREME, out); _id = f'ph{int(y)}'
        s += f'<linearGradient id="{_id}" gradientUnits="userSpaceOnUse" x1="{X-150-x0:.1f}" y1="0" x2="{X-x0:.1f}" y2="0"><stop offset="0" stop-color="{col}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></linearGradient>' if u < 1 else ''
        s += g(f'translate({x0:.1f} {y})', f'<g fill="{col if u >= 1 else f"url(#{_id})"}">{d}</g>') if u >= 1 else motd(txt, T, x0, y, X, col)
    d, w = mot('Patrick Süskind', 40); a = rampe(83.2, 83.7, t)*(1-out); s += g(f'translate({540-w/2:.1f} 816)', f'<g fill="{BRI}" fill-opacity="{a:.3f}">{d}</g>') if a > 0 else ''
    for x0, x1, y, a, b, T in B:                                              # le fil court juste au-dessus des lettres qu'il laisse
        if a < t < b+.6:
            P = np.array([(x, y-T*.30+T*.42*S((x-x0)/84+y)) for x in np.linspace(x0-60, x1+70, 120)]); u = (t-a)/(b-a); s += fum(pousse(P, max(0, u-.5), min(1, u+.05)) if u < 1.42 else [], 34, t, n=11, gr=int(T), a=4, bouts=(0, .2))
    return s
def motd(txt, T, x0, y, X, col):
    """Lettre par lettre dans le sillage du fil, chacune fondue séparément."""
    s = ''; x = x0
    for ch in txt:
        d, w = mot(ch, T); a = rampe(0, 110, X-(x+w/2)); s += g(f'translate({x:.1f} {y})', f'<g fill="{col}" fill-opacity="{a:.3f}">{d}</g>') if a > .01 and d else ''; x += w
    return s


# ------------------------------------------------------------ 35 : le flacon, presque vide. Son ventre sera le soleil du plan 1
def final(t):
    k = douce(84.05, 86.4, t); s = haut_nuit(t) if t < 85.2 else ''; r = zoom(455, 1500, douce(84.1, 85.6, t)); c = teinte(CREME, BRI, rampe(84.3, 86.0, t)); base = R(-10, -10, 1100, 1400, ENC) if t >= 85.2 else ''
    s = base+s+(el(540, 620, r, r, c) if r < 1490 else R(-10, -10, 1100, 1400, c)); n = 12
    if t < 85.2:
        R0 = cercle_r(t)
        for i in range(n): a = 2*PI*i/n+.13+.10*_al(5, i); q_ = R0*(1+.13*_al(6, i))+7*S(1.7*t+i*2); s += g(f'translate({540+q_*C(a):.1f} {620+q_*S(a):.1f}) rotate({math.degrees(a)-90:.1f}) scale(1.24)', voleur(i))
    n_ = rampe(84.9, 86.2, t); s += groupe(''.join(p(f'M{X-w:.1f} {yy}Q{X-w*.4:.1f} {yy-h*1.6:.1f} {X+w*.1:.1f} {yy-h*.7:.1f}T{X+w:.1f} {yy}Q{X+w*.2:.1f} {yy+h*.5:.1f} {X-w:.1f} {yy}Z', '#c05a47') for X, yy, w, h in ((250-4*(t-87.8), 300, 330, 22), (870+4*(t-87.8), 210, 300, 18), (760-4*(t-87.8), 470, 260, 14), (180+4*(t-87.8), 560, 240, 12))), n_)
    s += lueur(540, 500, 520, .5*n_)*0+flacon_sol(t)
    return s


def acte3(t):
    if t < 58.2: return nuque(t)
    if t < 61.2: return place_haut(t)
    if t < 71.95: return scene_allee(t) if portail_x(t) > 1150 else scene_innocents(t)+portail(t)
    if t < 74.7: return scene_bascule(t)
    if t < 84.05: return haut_nuit(t)+(phrase(t) if t > 80 else '')
    return final(t)+(phrase(t) if t < 84.5 else '')
