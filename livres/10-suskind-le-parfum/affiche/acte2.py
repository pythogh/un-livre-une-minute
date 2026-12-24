"""Livre 10, plans 9 à 23 : la nuit, la cour, le parfumeur, la grotte, les vingt-cinq flacons, les filles, Grasse, l'arrestation."""
from plat import *
from cour import *

HZ = 780                                                                      # l'horizon de la rue


# ------------------------------------------------------------ 9, 10 : la rue, en plans découpés, comme un décor de théâtre
def aile(c, c2, c3, gr, allum=()):
    """Une façade de chaque côté ; le bord intérieur à 300 de l'axe. Repère : (0, 0) l'horizon, sur l'axe."""
    s = R(-1500, -1500, 1200, 1500+430, c)+R(-306, -1500, 6, 1930, c2)
    for j in range(7):
        for i in range(4):
            x, y = -420-i*190, -1290+j*215; a = (i, j) in allum; s += R(x-48, y, 96, 134, c2)+R(x-39, y+9, 78, 116, IVO if a else c3)+R(x-3, y+9, 6, 116, c2)+R(x-39, y+60, 78, 5, c2)+R(x-56, y+134, 112, 10, c2)
    return s+R(-1500, -70, 1200, 12, c2)+p('M-500 430V120Q-500 60 -430 60Q-360 60 -360 120V430Z', c3 if 9 not in allum else PEAU)+R(-436, 60, 8, 370, c2)
def pan(c, c2, c3, gr, larg=225, haut=-250, allum=()):
    """Un mur entier, percé d'une arche."""
    A_ = f'M{-larg} 430V{haut+larg}A{larg} {larg} 0 0 1 {larg} {haut+larg}V430'; s = p(f'M-1600 -1500H1600V430H{larg}V{haut+larg}A{larg} {larg} 0 0 0 {-larg} {haut+larg}V430H-1600Z', c)
    s += p(A_, 'none', c2, 26).replace('stroke-linecap="round"', '')
    for sg in (-1, 1):
        for i in range(3):
            for j in range(4): x, y = sg*(larg+130+i*190), -1000+j*235; s += R(x-42, y, 84, 128, c2)+R(x-33, y+9, 66, 110, IVO if (sg, i, j) in allum else c3)+R(x-3, y+9, 6, 110, c2)
    for i in (-1, 0, 1): x = i*150; s += ''.join(R(x-36, y, 72, 116, c3)+R(x-3, y, 6, 116, c2) for y in (-1000, -765, -530) if y+116 < haut-40)
    return s
PLANS = [(5.4, lambda: pan('#7d2529', '#c06050', ENC, 4, 235, -250, ((1, 1, 2),))), (4.0, lambda: sym0(aile('#5c141a', '#7d2529', ENC, 3, ((0, 5),)))), (2.9, lambda: pan('#3d0f14', '#6b1c20', NN, 2, 262, -330, ((-1, 0, 2), (1, 1, 1)))), (1.9, lambda: sym0(aile('#260a0e', '#4a1418', NN, 1, ((0, 4),)))), (1.15, lambda: sym0(aile(NN, '#2a0b10', '#1c070a', 0)))]
def sym0(s): return s+f'<g transform="scale(-1 1)">{s}</g>'
def cz(t): return .55*_f(20.4, 24.6, t)+4.513*douce(23.6, 27.4, t)             # on avance ; à la fin, l'arche est passée
def ech(z, t): return 1.0/max(.02, z-cz(t))*1.0
def gren_rue(t):
    k = douce(24.9, 26.2, t); h = 430*zoom(1, 2.5, k); return dos(540, 1150+1560*k, h, NN, BRI, t, 1-rampe(24.9, 25.4, t), PI*1.45*(t-20.4), 4)
def scene_rue(t):
    ap = rampe(20.45, 21.0, t); e5 = 1.45*ech(5.4, t); ec = 1/(6.063-cz(t)); s = fond(NN)
    s += cour_vue(t, ec)
    for i, (z, f) in enumerate(PLANS):
        d = z-cz(t)
        if d < .10: continue
        e = 1.45/d
        if i == 0:                                                              # le sol : un seul aplat de lumière qui vient de l'arche
            pass
        s += g(f'translate(540 {HZ}) scale({e:.4f})', f())
        if i in (1, 3): y = HZ+430*e; s = s
        y = HZ+430*e
        c = ('#4a1418', '#3a0f14', '#2a0b10', '#1c070a', NN)[i]; s += R(-10, y-1, 1100, 1500, c) if y < 1400 else ''
        yb = y; w = 235*e; s += pg((540-w, y), (540+w, y), (540+w*2.0+260, 1400), (540-w*2.0-260, 1400), c=('#a8392f', '#a8392f', '#97312b', '#8a2b28', '#7d2529')[i], op=.0) if y < 1400 else ''
    # la nappe de lumière sur le pavé
    d0 = 5.4-cz(t); e = 1.45/max(.1, d0); y = HZ+430*e
    if y < 1390: s += pg((540-235*e, y), (540+235*e, y), (540+235*e+(1400-y)*.52, 1400), (540-235*e-(1400-y)*.52, 1400), c=BRI)+pg((540-90*e, y), (540+90*e, y), (540+90*e+(1400-y)*.20, 1400), (540-90*e-(1400-y)*.20, 1400), c='#c86a58')
    if t < 24.9: h = 430; s += pg((523, 1148), (557, 1148), (600, 1400), (480, 1400), c=NN, op=.75)
    # les odeurs : chacune sort d'une fenêtre ou d'une porte éclairée et vient à lui
    pal = rampe(23.4, 24.5, t); src = ((1.9, -420, -350, (PEAU, CREME, RV), 20.9, 2), (2.9, -455, -440, (CREME, IVO, PEAU), 21.3, 3), (1.9, 420, -350, (RD, PEAU, BRI), 21.7, 4), (2.9, 582, -700, (PEAU, RV, CREME), 22.1, 5))
    for z, x, y, c, t0, gr in src:
        e = 1.45/max(.2, z-cz(min(t, 24.6))); X, Y = 540+x*e, HZ+y*e; sg = 1 if x > 0 else -1; P = spline([(X, Y), (mix(X, 540, .22), Y-26), (mix(X, 540, .5), mix(Y, 700, .45)), (540+sg*120, 676), (540+sg*96, 760), (540+sg*30, 752)], 90); a = rampe(t0, t0+1.0, t)
        s += fum(pousse(P, pal*.99, max(a, pal)), 42, t, c, n=15, gr=gr, op=.95*(1-pal)) if a > .02 and pal < .97 else ''
    s += rouge_rue(t, ec)+gren_rue(t) if t < 26.25 else rouge_rue(t, ec)
    return s+(R(0, 0, 1080, 1360, NN, op=1-ap) if ap < 1 else '')
def cour_vue(t, e):
    s = g(f'translate(540 {mix(HZ+10, 690, douce(24, 27.4, t)):.2f}) scale({e:.4f}) translate(-540 -690)', cour(t)+elle(t)+chevelure(t)); return s
def rouge_rue(t, e):
    """La seule qui reste : elle vient du fond de la cour, de ses cheveux."""
    if t < 22.6: return ''
    yc = mix(HZ+10, 690, douce(24, 27.4, t)); f = lambda x, y: (540+(x-540)*e, yc+(y-690)*e); k = douce(24.7, 27.0, t); X0, Y0 = f(440, 860); Q, w = queue(t); Q = np.c_[540+(Q[:, 0]-540)*e, yc+(Q[:, 1]-690)*e]
    P = spline([(X0, Y0), (640, 880), (760, 800), (720, 660), (590, 640), (552, 742)], 90); P = mix(P, Q if len(Q) == 90 else regulier(Q, 90), k); a = 1; return fum(pousse(P, 0, rampe(22.6, 23.9, t)), mix(np.linspace(14, 54, 90), np.linspace(120, 90, 90)*e, k), t, n=20, gr=7, bouts=(mix(.1, .8, k), .05), ep=3)


# ------------------------------------------------------------ 11 à 13 : la cour ; la bougie soufflée ; la fumée
def scene_cour(t):
    if t < 30.45:
        Q, w = queue(t); s = cour(t)+elle(t)+chevelure(t)+fum(Q, np.linspace(120, 90, len(Q)), t, n=20, gr=7, bouts=(.8, .05), ep=3); n = rampe(29.75, 30.4, t); z = zoom(1.0, 1.05, rampe(27.5, 30.4, t)); s = cam2(BX, 700, z, s, ox=BX, oy=700)
        return s+noir(n)+(groupe(cam2(BX, 700, z, bougie(t), ox=BX, oy=700), _f(29.7, 30.2, t)) if n > 0 else '')
    return boutique(t)


# ------------------------------------------------------------ 13 → 14 : la même bougie, éteinte, sur le comptoir du parfumeur
XF, YF, RF = 540, 520, 250                                                      # l'ouverture : la fenêtre, puis la grotte, puis le flacon
def arc_fen(n=80): return contour([(XF-190+0*i, 880) for i in (0,)]+[(XF-190, 880-i*20) for i in range(1, 20)]+[(XF-190*C(a), 480-190*S(a)) for a in np.linspace(0, PI, 40)]+[(XF+190, 500+i*20) for i in range(20)], n)
def bocal(x, y, k, i, c, c2, c3):
    f = i % 5
    if f == 0: s = R(-26, -86, 52, 86, c)+R(-14, -108, 28, 24, c)+R(-19, -116, 38, 10, c3)+R(-26, -58, 52, 30, c2)
    elif f == 1: s = el(0, -36, 36, 36, c)+R(-11, -96, 22, 40, c)+R(-16, -104, 32, 9, c3)+el(-12, -46, 6, 10, c2)
    elif f == 2: s = p('M-34 0L-13 -70V-104H13V-70L34 0Z', c)+R(-18, -112, 36, 9, c3)+p('M-34 0L-25 -30H25L34 0Z', c2)
    elif f == 3: s = R(-34, -62, 68, 62, c)+R(-38, -72, 76, 12, c3)+R(-34, -44, 68, 22, c2)
    else: s = R(-15, -120, 30, 120, c)+R(-19, -128, 38, 9, c3)+R(-15, -76, 30, 34, c2)
    return g(f'translate({x} {y}) scale({k})', s)
def alambic(x, y, q): return p(forme([(x-92, y, 1), (x-100, y-60), (x-84, y-130), (x-30, y-158), (x+30, y-158), (x+84, y-130), (x+100, y-60), (x+92, y, 1)]), q(BRI))+p(forme([(x-84, y-16), (x-90, y-64), (x-76, y-118), (x-50, y-134), (x-66, y-70), (x-62, y-16)]), q(PEAU))+R(x-34, y-196, 68, 44, q(BRI))+p(forme([(x-46, y-192), (x-48, y-250), (x, y-286), (x+48, y-250), (x+46, y-192)]), q('#c86a58'))+p(f'M{x} {y-286}Q{x-40} {y-340} {x-110} {y-300}L{x-206} {y-110}L{x-190} {y-104}L{x-98} {y-286}Q{x-40} {y-318} {x+4} {y-268}Z', q(BRI))+R(x-100, y-40, 200, 14, q(BOR))
def boutique(t):
    L = rampe(32.15, 32.95, t)*(1-rampe(34.05, 34.6, t)); q = lambda c: eteins(c, 1-L) if L < 1 else c; k = 1-rampe(30.72, 30.95, t); s = fond(NN); z = 1.0+.03*_f(32.4, 34.6, t)
    b = R(-200, -200, 1500, 1600, q(ENC))
    if L > .01:
        for j, y in enumerate((250, 452, 654, 856)):
            b += sym(R(-40, y-158, 352, 158, q(BOR))+''.join(bocal(38+i*78, y, .96, i*3+j*2, q(('#8a2f2c', '#a8392f', '#7a2326')[(i+j) % 3]), q((PEAU, RV, CV, CREME)[(i*2+j) % 4]), q(PEAU)) for i in range(4))+R(-40, y, 352, 16, q(NUI))+R(-40, y, 352, 4, q(PEAU)))
        A_ = arc_fen(); b += p(forme([(XF-216, 900, 1), (XF-216, 480), (XF-150, 316), (XF, 256), (XF+150, 316), (XF+216, 480), (XF+216, 900, 1)]), q(BRI))+p(poly(A_), q(CREME))+clip(poly(A_), el(XF, YF-20, 150, 150, q(IVO))+dep(0, 0, toits_seine(q)))
    s += pres(z, b, 540, 560)
    if L > .01: s += alambic(262, 872, q)
    # le comptoir est la table du plan 13
    T_ = max(L, (.30+.35*k)*rampe(30.4, 30.75, t)*(1-rampe(34.05, 34.55, t))); c = lambda u, v=1: eteins(u, 1-T_*v)
    lui = dos(540, 1190, 760, NN, None, t)
    if t > 32.15: s += (lui if L > .02 or t > 34 else '')
    s += pg((-20, 872), (1100, 872), (1100, 1400), (-20, 1400), c=c(RM, .9))+R(-20, 872, 1120, 22, c(RD))+R(-20, 1000, 1120, 420, c(BOR, .8))+R(-20, 1000, 1120, 8, c(RM, .9))+''.join(R(60+i*250, 1040, 210, 280, c(ENC, .9)) for i in range(4))
    if L > .01: s += g('translate(446 818) scale(.52)', flacon(.32, t, q('#7a2326'), q(IVO), q(CV)))
    s += lueur(BX, BY-30, 300, .5*k*rampe(30.44, 30.75, t))+(bougie(t, k, max(.42+.58*k, L)) if t < 34.6 else '')
    f = 1-rampe(32.3, 33.3, t)
    if t > 30.8 and f > .01:                                                       # la fumée : le parfum monte et s'efface
        P = spline([(BX, 716), (BX+36, 600), (BX-60, 460), (BX+40, 300), (BX-80, 140), (BX+10, -80)], 100); s += fum(pousse(P, rampe(31.7, 33.2, t), rampe(30.8, 32.1, t)), np.linspace(20, 74, 100), t, n=18, gr=9, op=f)
    return s
def toits_seine(q): return sym(''.join(maison(x, 830, 104, h, q('#c86a58'), q(BRI), q(BOR), i, ny=2) for i, (x, h) in enumerate(((372, 150), (470, 100)))))+R(300, 826, 480, 80, q(RV))


# ------------------------------------------------------------ 15 à 18 : la grotte. Il n'a pas bougé ; la fenêtre est devenue l'ouverture
def bouche(): return contour([(XF+(330+26*S(3*a+1)+18*S(7*a)+9*_al(77, int(a*4)))*C(a), YF+60+(395+24*S(4*a)+16*S(9*a+2))*S(a)) for a in np.linspace(0, 2*PI, 90, endpoint=False)], 80)
def rond80(): return contour([(XF+RF*C(a), YF+60+RF*S(a)) for a in np.linspace(0, 2*PI, 120, endpoint=False)], 80)
def cantal(t, L=1.):
    """Le Plomb du Cantal : un volcan, la neige qui vient et s'en va, le soleil qui passe. Sept ans."""
    u = _f(34.4, 36.75, t); u = u*3.0; f = u % 1 if u < 2.5 else mix(.5, .5, 1); jour = S(PI*f); fin = rampe(36.3, 36.75, t); jour = mix(jour, 1, fin) if u >= 2.5 else jour
    if u >= 2.5: f = .5; jour = 1
    n = .5-.5*C(2*PI*min(u, 2.5)*.8); s = R(-300, -300, 1700, 1800, jour3('#3a0c12', CREME, jour))+el(XF+(f-.5)*1100, YF+30+330*(1-S(PI*f)), 175, 175, teinte(PEAU, IVO, jour)); m = jour3('#2a0b10', RD, jour)
    s += p(forme([(-200, 760, 1), (120, 700), (330, 560), (452, 418, 1), (520, 436), (600, 414, 1), (740, 556), (960, 700), (1300, 760, 1), (1300, 1300, 1), (-200, 1300, 1)]), m)
    s += p(forme([(330, 560), (452, 418, 1), (520, 436), (600, 414, 1), (740, 556), (786, 590, 1), (730, 584), (690, 626, 1), (650, 590), (600, 650, 1), (556, 604), (510, 662, 1), (470, 600), (420, 636, 1), (376, 588), (290, 606, 1)]), teinte(m, teinte(PEAU, IVO, jour), n))
    return s+p(forme([(-200, 780, 1), (200, 742), (540, 776), (860, 738), (1300, 790, 1), (1300, 1300, 1), (-200, 1300, 1)]), teinte(jour3('#1c070a', BRI, jour), teinte(PEAU, CREME, jour), n*.85))
def odeurs17(t, dr):
    """Les odeurs du dehors entrent, le contournent, repartent. dr : il n'est plus là, elles passent tout droit."""
    s = ''; f = 1-rampe(41.35, 41.8, t)
    for i, (h, c, t0, gr, d) in enumerate(((1, (RD, BRI, RM), 37.0, 3, 0), (-1, (BRI, RD, BOR), 37.35, 4, 0), (1, (RM, RD, BRI), 37.8, 5, 46), (-1, (BRI, RM, RD), 38.2, 6, 46))):
        o = lambda x, y, k=1.: (540-h*(x+d)*(1-dr*k), y-d*.6); P = spline([o(236, 60, 0), o(170, 260, .3), o(196, 450, .8), o(262, 650), o(232, 880), o(262, 1050), o(430, 1190, .4), o(760, 1300, 0)], 110)
        s += fum(pousse(P, 0, rampe(t0, t0+1.5, t)), 40, t, c, n=15, gr=gr, op=f)
    return s
def grotte(t):
    m = rampe(34.05, 34.95, t); r = rampe(41.0, 41.95, t); O = mix(arc_fen(), bouche(), m) if r <= 0 else mix(bouche(), rond80(), r); d = poly(O); z = zoom(1, 1.22, douce(36.5, 38.6, t))*zoom(1, 1/1.22, douce(40.6, 41.95, t)); L = rampe(34.05, 34.5, t)
    ei = O.mean(0); anneau = lambda k, c: p(poly((O-ei)*k+ei), c)
    s = anneau(1.42, teinte(NN, '#220a0e', m*(1-r)))+anneau(1.24, teinte(NN, '#3d1016', m*(1-r)))+anneau(1.09, teinte(BRI, BOR, m) if r <= 0 else teinte(BOR, NN, r))
    s += clip(d, cantal(t)+(R(0, 0, 1080, 1360, CREME, op=1-m) if m < 1 else '')+(R(0, 0, 1080, 1360, IVO, op=r) if r > 0 else ''))
    x = rampe(40.45, 41.3, t); s += groupe(dos(540, 1190, 760, NN, None, t), 1-x) if x < 1 else ''      # « comme s'il n'existait pas » : on voit à travers lui
    s += bord(t) if r < 1 else ''
    s += odeurs17(t, rampe(40.5, 41.3, t)) if t > 37 else ''
    return R(-600, -600, 2300, 2600, NN)+pres(z, s, 540, 600)
def scene_atelier(t):
    if t < 34.05: return boutique(t)
    if t < 34.6: a = rampe(34.05, 34.6, t); return fond(NN)+groupe(boutique(t), 1-a*.0) if a <= 0 else grotte_sur(t, a)
    return grotte(t)
def bord(t, c=NN):
    """Le comptoir devient le rocher : la même masse, au même endroit."""
    m = rampe(34.05, 34.95, t); X = (-60, 120, 300, 540, 780, 960, 1140); Y = (1010, 968, 1004, 986, 1006, 966, 1012); return p(forme([(x, mix(872, y, m), 1) if i in (0, 6) else (x, mix(872, y, m)) for i, (x, y) in enumerate(zip(X, Y))]+[(1140, 1900, 1), (-60, 1900, 1)]), c)
def grotte_sur(t, a):
    """La boutique s'éteint autour de lui ; l'ouverture reste allumée et change de forme."""
    m = rampe(34.05, 34.95, t); O = mix(arc_fen(), bouche(), m); L = 1-rampe(34.05, 34.6, t); ei = O.mean(0); A = lambda k, c: groupe(p(poly((O-ei)*k+ei), c), a)
    return boutique(t)+A(1.42, teinte(NN, '#220a0e', m))+A(1.24, teinte(NN, '#3d1016', m))+A(1.09, teinte(BRI, BOR, m))+groupe(clip(poly(O), clip(f'M-10 -10H1100V{mix(872, 1100, rampe(34.35, 34.6, t)):.1f}H-10Z', cantal(t)+R(0, 0, 1080, 1360, CREME, op=1-m))), rampe(34.05, 34.25, t))+clip(f'M-10 -10H1100V{mix(872, 1010, rampe(34.35, 34.6, t)):.1f}H-10Z', dos(540, 1190, 760, NN, None, t))+groupe(bord(t), rampe(34.05, 34.35, t))


# ------------------------------------------------------------ 19 : l'ouverture est le ventre d'un flacon. Vingt-cinq flacons
GX, GY, KG, ZF = 192, 222, .64, 15.
ORDRE = sorted(range(25), key=lambda i: (abs(i % 5-2)+abs(i//5-2), _al(4, i)))
def flacons(t):
    k = douce(42.0, 43.5, t); zi = douce(44.75, 46.55, t); z = zoom(RF/(100*KG), 1, k)*zoom(1, ZF, zi); cy = YF+60; oy = mix(cy, 645, k); oy = mix(oy, 640, zi); s = R(0, 0, 1080, 1360, NN)
    L = rampe(42.35, 43.3, t); b = ''
    for j in range(5):
        y = cy+(j-2)*GY+100*KG; b += R(-500, y-GY+12, 2080, GY-12, teinte(NN, '#4a1016', L))+R(-500, y, 2080, 12, teinte(NN, BRI, L))+R(-500, y+12, 2080, 12, NN)
    b += sym(R(-500, -900, 520, 3200, teinte(NN, NUI, L))+R(20, -900, 7, 3200, teinte(NN, BRI, L)))
    for r, i in enumerate(ORDRE):
        x, y = 540+(i % 5-2)*GX, cy+(i//5-2)*GY; a = 1 if i == 12 else rampe(43.1+r*.055, 43.45+r*.055, t); c = i == 12; vv = teinte('#5c1a1e', IVO if c else '#d98a78', a)
        if c and k < 1: vv = teinte(IVO, '#f1c9ba', 0)
        nk = rampe(41.95, 42.5, t) if c else 1
        f = flacon(.0 if not c else 0, t, vv, teinte('#8a3a34', IVO, a) if not c else teinte(IVO, BRI, k), CV)
        if c: f = clip(f'M-110 {-107-123*nk:.1f}H110V110H-110Z', f)
        b += (lueur(x, y, 150*KG*1.5, .5*a) if not c else '')+groupe(g(f'translate({x} {y}) scale({KG})', f), 1 if c else rampe(41.97, 42.6, t))
        if c and zi > 0: b += g(f'translate({x} {y}) scale({KG})', clip(rond(0, 0, 96), groupe(g(f'scale({1/(ZF*KG):.5f}) translate(-540 -640)', champs(t)), rampe(44.8, 45.35, t))))
    e = rampe(43.6, 44.7, t); s += g(f'translate(540 {oy:.2f}) scale({z:.4f}) translate(-540 {-cy:.2f})', b+(fum(pousse(spline([(540, cy+40), (505, cy-10), (575, cy-52), (530, cy-120), (600, cy-210), (500, cy-330), (590, cy-460), (540, cy-640)], 110), 0, e), np.linspace(24, 60, 110), t, n=18, gr=5, op=1-rampe(44.8, 45.35, t)) if e > .02 and t < 45.35 else ''))
    return s


# ------------------------------------------------------------ 20 à 22 : les filles, la ville, le flacon
def fille(x, y, h, coif, ch, ch2, t, i, robe=IVO, omb=PEAU, corsage=BOR, L=1.):
    """De dos : robe claire, corsage sombre, chevelure vive. Trois couleurs, jamais celles du champ."""
    q = lambda c: eteins(c, 1-L); b = 1.2*S(1.8*t+i); v = 4*S(1.6*t+i*2); e = h/138
    s = p(forme([(-9, -86, 1), (9, -86, 1), (20, -60), (33+v*.3, 0, 1), (-33+v*.3, 0, 1), (-20, -60)]), q(robe))+p(forme([(3, -86, 1), (9, -86, 1), (20, -60), (33+v*.3, 0, 1), (15+v*.3, 0, 1), (12, -50)]), q(omb))
    for sg in (-1, 1): s += p(forme([(sg*11, -112-b*.3), (sg*18, -104), (sg*21, -88), (sg*17, -74), (sg*12, -76), (sg*13, -90), (sg*9, -100)]), q(robe if sg < 0 else omb))
    s += p(forme([(-6, -114-b*.3), (-12.5, -109), (-11, -96), (-9, -84, 1), (9, -84, 1), (11, -96), (12.5, -109), (6, -114-b*.3)]), q(corsage))+R(-3.6, -120, 7.2, 9, q(RV))+R(-10, -87, 20, 4, q(ch2))
    if coif == 0: H_ = [(0, -138), (-8.6, -133), (-10, -122), (-12, -108), (-14+v*.5, -92), (-10+v, -76), (-3+v, -82), (2+v*1.2, -72), (8+v, -82), (13+v*.5, -92), (12, -108), (10, -122), (8.6, -133)]
    elif coif == 1: H_ = [(0, -138), (-8.8, -132), (-9, -122), (-5, -116), (-4.4, -104), (-5+v*.5, -90), (-3+v, -74), (1.5+v*1.2, -66, 1), (4+v, -76), (5+v*.5, -92), (4.4, -104), (5, -116), (9, -122), (8.8, -132)]
    else: H_ = [(-6, -138), (-6, -145), (0, -149), (6, -145), (6, -138), (9, -132), (8.6, -121), (4, -115.6), (-4, -115.6), (-8.6, -121), (-9, -132)]
    d = forme(H_); s += p('M0 -84L-15 -78L-13 -90ZM0 -84L15 -78L13 -90ZM-3 -86H3L9 -58L3 -60L0 -80L-3 -60L-9 -58Z', q(ch2)) if coif else ''; s += p(d, q(ch))+clip(d, p(forme([(5, -140), (12, -134), (18+v, -90), (12+v, -70), (8.5+v, -92), (8.5, -116)]), q(ch2))+p(forme([(-3, -134), (-5, -112), (-6+v*.6, -90), (-1+v, -78, 1), (-3+v*.5, -100)]), q(CF)))
    if coif == 1: s += ''.join(p(f'M{-5+v*.12*j} {-110+j*9}L{0+v*.12*j} {-105+j*9}L{5+v*.12*j} {-110+j*9}L{0+v*.12*j} {-107.5+j*9}Z', q(CF)) for j in range(4))
    return g(f'translate({x:.1f} {y:.1f}) scale({e:.4f}) rotate({.9*S(1.1*t+i):.2f})', s)
FIL = [(372, 850, 250, 2, '#e0533f', '#f0897a', 3), (708, 850, 250, 1, CA, CV, 4), (196, 1060, 430, 1, CV, '#f0777a', 1), (884, 1060, 430, 0, '#6b2a22', '#8a3b30', 2), (540, 1260, 560, 0, CV, '#f0777a', 0)]
RUES = [(300, 470, 210, 190, 2), (780, 470, 210, 190, 2)]+[(x, 690, 200, 210, 2) for x in (96, 318, 540, 762, 984)]+[(x, 930, 206, 230, 2) for x in (30, 246, 540, 834, 1050)]
def _fens():
    F = [(540, 250)]
    for x, y, w, h, n in RUES: F += [(x-46, y-h+44), (x+46, y-h+44)]
    return F
FENS = _fens(); assert len(FENS) == 25
RANG = {k: i for i, k in enumerate(sorted(range(25), key=lambda k: _al(96, k)))}
def eteint(k): return 49.68+RANG[k]*.05
def ville21(t, j):
    """Grasse, de face. j : 1 le jour, 0 la nuit. Vingt-cinq fenêtres, une jeune fille dans chacune."""
    q = lambda d, n: teinte(teinte(n, d, j), BRI, 1.6*j*(1-j)); s = p(forme([(-900, 1000, 1), (-300, 760), (60, 520), (320, 400), (540, 360), (760, 400), (1020, 520), (1380, 760), (1980, 1000, 1), (1980, 1500, 1), (-900, 1500, 1)]), q('#c86a58', '#2a0b10'))
    s += R(470, 150, 140, 400, q('#b5564a', '#3a0f15'))+pg((456, 154), (540, 30), (624, 154), c=q(BOR, NUI))+R(462, 150, 156, 12, q(BOR, NUI))+R(466, 372, 148, 9, q(BOR, NUI))
    for i, (x, y, w, h, n) in enumerate(RUES): s += R(x-w/2, y-h, w, h+80, q(('#e0a392', '#d48f7e', '#c97f6e')[i % 3], ('#4a141a', '#3f1016', '#35 0d13'.replace(' ', ''))[i % 3]))+pg((x-w/2-12, y-h), (x-w/2+26, y-h-38), (x+w/2-26, y-h-38), (x+w/2+12, y-h), c=q(BRI, NUI))
    for k, (x, y) in enumerate(FENS):
        a = rampe(48.55+.02*RANG[k], 49.15+.02*RANG[k], t)*(1-_f(eteint(k), eteint(k)+.3, t)); d = f'M{x-27} {y+98}V{y+27}A27 27 0 0 1 {x+27} {y+27}V{y+98}Z'; s += p(f'M{x-33} {y+104}V{y+27}A33 33 0 0 1 {x+33} {y+27}V{y+104}Z', q(BOR, '#7d2529'))+p(d, teinte(q(ENC, NN), IVO if a > .5 else BRI, a if a > .5 else a))
        if a > .03: hc = (CV, CA, '#e0533f', CV, '#6b2a22')[k % 5]; m = lambda c: teinte(NN, c, min(1, a*1.5)); v = 2*S(1.7*t+k); s += clip(d, groupe(p(forme([(x-25, y+110, 1), (x-22, y+74), (x-9, y+62), (x+9, y+62), (x+22, y+74), (x+25, y+110, 1)]), m(BOR))+p(forme([(x, y+26), (x-11, y+34), (x-12, y+54), (x-16+v, y+84), (x+v, y+92), (x+16+v, y+84), (x+12, y+54), (x+11, y+34)]), m(hc)), min(1, 2*a)))
    return s
def champs(t):
    k = douce(48.3, 49.55, t); j = 1-rampe(48.35, 49.5, t); q = lambda d, n: teinte(teinte(n, d, j), BRI, 1.6*j*(1-j)); z = zoom(.40, 1.0, k)*(1+.04*_f(49.4, 52.4, t)); zc = 1+.05*_f(46.3, 48.6, t)
    s = R(-3000, -3000, 7000, 7000, q(CREME, '#1c070a'))+el(540, mix(300, 330, k), 240*zoom(1, 1.3, k), 240*zoom(1, 1.3, k), q(IVO, '#3a0f15'))
    s += p('M-3000 640H-60Q180 470 420 560T1140 520H4000V900H-3000Z', q(PEAU, '#240a0e'))+g(f'translate(540 {mix(610, 590, k):.1f}) scale({z*zc:.4f}) translate(-540 {-mix(930, 560, k):.1f})', ville21(t, j))
    yh = 604+520*k; c1, c2 = q('#4a1016', '#12050a'), q('#7a2326', '#1f080c')
    s += p(f'M-3000 {yh+30:.1f}H-60Q540 {yh-26:.1f} 1140 {yh+30:.1f}H4000V4000H-3000Z', c1)
    for i in range(-14, 15):                                                       # les rangs : de grands rayons qui partent de la ville
        a0, a1 = (i-.26)*.30, (i+.26)*.30; s += pg((540+a0*70, yh+6), (540+a1*70, yh+6), (540+a1*5100, yh+2470), (540+a0*5100, yh+2470), c=c2)
    for i in range(-7, 8):                                                       # sur chaque rang, une seule file de fleurs claires
        for n in range(15): u = (n+.5+.3*_al(8, i*15+n))/15; u = u**1.8; x = 540+i*.30*mix(70, 1700, u); y = yh+6+794*u; r = 3+20*u; s += el(x, y, r, r*.8, q(RV, '#35101 5'.replace(' ', '')))+(el(x, y-r*.1, r*.4, r*.32, q(CREME, '#4a1a1f')) if r > 5 else '') if -30 < x < 1110 and y < 1390 else ''
    if k < 1:
        for x, y, h, co, a, b, i in FIL: f = h/640; s += dep(0, 1500*k*(.55+.6*f), pres(zc, fille(x, y, h, co, a, b, t, i), 540, 640))
        for n, (x, y, h, co, a, b, i) in enumerate(FIL):
            X, Y = 540+(x-540)*zc, 640+(y-h*.90-640)*zc; P = spline([(X, Y), (X+36, Y-70), (mix(X, 540, .3)-30, mix(Y, 330, .4)), (mix(X, 540, .7)+30, mix(Y, 200, .72)), (560, 120), (520, -80)], 80); s += dep(0, 900*k, fum(pousse(P, 0, rampe(46.85+n*.1, 48.2+n*.1, t)), 20+h*.03, t, n=12, gr=n+3, op=.95*(1-rampe(48.15, 48.6, t))))
    if t > 49.5: s += fiole(t)
    return s
def fiole(t):
    d = 700*(1-douce(49.85, 51.1, t)); X, Y, K = 540, 1010, 1.62; s = dep(0, d, R(-20, Y+100*K, 1120, 700, NN)+R(-20, Y+100*K, 1120, 7, BRI))
    zz = 1.0*(1+.04*_f(49.4, 52.4, t)); f = ''
    for k, (x, y) in enumerate(FENS):
        t0 = eteint(k); a, b = rampe(t0+.5, t0+1.35, t), rampe(t0, t0+.95, t)
        if b < .02 or a > .98: continue
        x0, y0 = 540+(x-540)*zz, 590+(y+60-560)*zz; sg = 1 if x > 540 else -1 if x < 540 else 1; P = spline([(x0, y0), (x0+sg*30, y0-60), (mix(x0, 540, .4), y0-90+.12*(700-y0)), (540+sg*46, mix(y0, 700, .62)), (540, 748), (540, 850), (540+sg*30, 1000)], 70); f += fum(pousse(P, a, b), 26, t, n=7, gr=k+1, gaze=.2, ep=3)
    pl = .74*rampe(50.4, 52.35, t); s += f+dep(0, d, lueur(X, Y, 330, .6*pl, 'lueurr')+g(f'translate({X} {Y}) scale({K})', flacon(pl, t, '#4a1016', IVO, CV, bouchon=False)))
    return s


# ------------------------------------------------------------ 23 : on l'arrête. Un rond de lumière, des piques
def pique(a, r, k=1.):
    """Une hallebarde qui pointe vers le centre ; r : distance de la pointe."""
    s = p('M0 0L-15 -62L15 -62Z', NN)+R(-6, -1500, 12, 1445, NN)+p('M-6 -78Q-64 -70 -58 -128Q-30 -112 -6 -116Z', NN)+p('M6 -84L44 -98L6 -112Z', NN)+R(-9, -140, 18, 9, BRI); return g(f'translate(540 520) rotate({a:.1f}) translate(0 {-r:.1f}) scale({k})', s)
def arrestation(t):
    k = douce(53.75, 54.3, t); r = mix(372+6*S(9*t)+4*S(15*t), 300, k); s = R(0, 0, 1080, 1360, NN)+(ville_nuit(1-k) if k < 1 else ''); s += el(540, mix(560, 500, k), r*1.18, r*1.18, teinte(NN, BOR, 1-k))+el(540, mix(560, 500, k), r, r, teinte(PEAU, IVO, k))
    s += lui24(t)
    for i, a in enumerate((-152, -122, -94, -66, -38, 38, 66, 94, 122, 152)): u = sort(52.42+.035*(i % 5), 52.85+.035*(i % 5), t); s += pique(a+1.2*S(5*t+i), 235+ (24 if i % 2 else 0)+900*(1-u)+1000*rampe(53.7, 54.25, t)+7*S(6*t+i*2), 1.15)
    return s
def lui24(t):
    """On s'approche de lui : la même silhouette, du plan 23 au plan 24."""
    k = douce(53.7, 55.0, t); return dos(540, mix(860, 1990, k), zoom(520, 1560, k), NN, teinte(NN, BRI, rampe(54.3, 54.95, t)) if t > 54.3 else None, t, dl=7)
def ville_nuit(L): return sym(''.join(maison(x, 1080, w, h, teinte(NN, ENC, L), teinte(NN, NUI, L), NN, i) for x, w, h, i in ((40, 220, 760, 1), (250, 190, 560, 2))))+R(-10, 1080, 1100, 400, teinte(NN, BOR, L))+pg((300, 1080), (780, 1080), (1000, 1400), (80, 1400), c=teinte(NN, BRI, L))


def acte2(t):
    if t < 27.4: return scene_rue(t)
    if t < 30.45: return scene_cour(t)
    if t < 41.95: return scene_atelier(t)
    if t < 46.55: return flacons(t)
    if t < 52.4: return champs(t)
    return arrestation(t)
