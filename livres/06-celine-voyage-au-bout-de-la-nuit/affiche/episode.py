"""Livre 06, l'épisode entier : les plans, puis les raccords (RACC). Aucun fondu : à chaque passage, un élément se transforme ou le décor bouge.
PYTHONPATH=outils python3 livres/06-celine-voyage-au-bout-de-la-nuit/affiche/episode.py [début fin | instants…]"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from lot2 import *
from lot2 import _f
from contextlib import contextmanager
DEB = {n: a for (n, *_), (a, *_) in zip(DUREES, PLANS2)}


@contextmanager
def opt(**k):
    k = {a[1:]: b for a, b in k.items()}; OPT.update(k)
    try: yield
    finally: [OPT.pop(a, None) for a in k]


def L2(n, t): return dict((m, f) for m, _, f in DUREES)[n](max(0, t-DEB[n]))
def dep(x, y, s): return g(f'translate({x:.1f} {y:.1f})', s)
def acc(a, b, t): return _f(a, b, t)**2.2


def r3(t):                                                            # la lune descend et devient la soucoupe, vue d'en haut
    with opt(_3=douce(5.36, 5.8, t)): return plan3(t)


def r4(t): q = douce(9.02, 9.52, t); return dep(0, 1360*(q-1), plan5(t))+dep(0, 1360*q, plan4(t))   # la caméra lève les yeux de la table au mur


def r5(t):                                                            # le mur de l'amphithéâtre tombe ; le rouleau de la planche va se poser au-dessus du café
    q = douce(11.24, 11.60, t); y = 1460*acc(11.24, 11.58, t); bas = mix(120, 1140, 1-rampe(10.98, 11.26, t))
    with opt(_5=1): mur = plan5(t)
    s = plan6(max(11.4, t))+dep(0, y, p('M-10 -60H1100V1400H-10Z', BL)+mur)
    if t < 11.27: return s+pla5(t)
    x0, x1, y0, y1 = mix(206, 130, q), mix(874, 950, q), mix(58, 782, q), mix(136, 812, q); return s+p(f'M{x0:.0f} {y0:.0f}H{x1:.0f}V{y1:.0f}H{x0:.0f}Z', NO)


def pla5(t):
    with opt(_5='seul'): return plan5(t)


def r7(t):                                                            # la caméra suit la grosse caisse : la place sort, la caserne entre, la caisse reste
    q = douce(15.12, 15.62, t); u = t-15.4; z = 1+.10*u; e = _f(15.4, 16.6, t); yc = 640+z*(mix(640, 560, e)-640)
    with opt(_7=1): a = plan7(t)
    with opt(_8=1): b = plan8(t)
    return dep(-1100*q, 0, a)+dep(1100*(1-q), 0, clip('M-10 -10H1100V1400H-10Z', b))+caisse(mix(xc7(t), 540, q), mix(686, yc, q), mix(372, z*mix(128, 66, e), q), t, C7+(15.5,), mix(.5*(t-14), .4*u, q))


def tronc(x, l, c=NO, c2=GC):
    """Un grand tronc au premier plan ; il porte la couture entre deux décors qui défilent."""
    b = lambda y, d: x+d*(l/2+9*S(y/90+d)+5*S(y/37)); Y = range(-20, 1400, 20)
    return p(poly([(b(y, -1), y) for y in Y]+[(b(y, 1), y) for y in reversed(Y)]), c)+''.join(fil([(x+k*l+6*S(y/70+k*9), y) for y in range(-20, 1400, 24)], c2, 7) for k in (-.3, -.08, .16, .34))


def r8(t):                                                            # la caméra avance vers le portail fermé : il emplit l'image et c'est la nuit ; ses clous sont les étoiles, le tambour est la lune
    e = douce(16.62, 17.42, t); u = t-15.4; z8 = 1+.10*u; Z = zoom(1, 4.4, e); m = rampe(16.72, 17.3, t); Y0 = 600
    with opt(_8=1): fa = plan8(t)
    f8 = lambda x, y: (540+Z*z8*(x-540), Y0+Z*(640+z8*(y-640)-Y0))
    s = fond(BF)
    if e < 1: s += g(f'translate(540 {Y0}) scale({Z:.4f}) translate(-540 {-Y0})', fa+g(f'translate(540 640) scale({z8:.3f}) translate(-540 -640)', clip('M250 1130V560C250 250 830 250 830 560V1130Z', vantaux(t, m))))
    et = etoiles9(); ordre = sorted(range(len(CLOUS)), key=lambda i: (i*37) % 101); k = douce(16.66, 17.42, t)
    for n, i in enumerate(ordre):
        x, y, _ = clou8(*CLOUS[i], t); x, y = f8(x, y); a, b, c = et[n % len(et)]; ray = mix(6*z8*Z**.35, c, k); s += el(f'{mix(x, a, k):.1f}', f'{mix(y, b, k):.1f}', f'{ray:.1f}', f'{ray:.1f}', teinte('#8d8894', CR, m))
    with opt(_9=max(1e-6, sort(16.96, 17.74, t)*.9999)): ciel_terre = plan9(max(16.8, t))
    nu = rampe(16.66, 17.1, t)
    if t < 16.8: q = _f(15.4, 16.6, t); return s+caisse(540, 640+z8*(-80), z8*66, t, (15.5, 15.96), .4*u, nu)
    k9 = douce(16.7, 17.75, t); k0 = douce(16.7, 17.75, 16.8); k9 = (k9-k0)/(1-k0); r9_ = mix(75.2, 215, k9); y9 = mix(548.8, 470, k9)
    return s+(caisse(540, y9, r9_, t, (15.5, 15.96), .4*u, nu) if nu < 1 else '')+ciel_terre


def r9(t):                                                            # travelling dans la plaine : un tronc passe tout près, derrière lui c'est l'arbre maigre
    q = douce(18.58, 19.12, t); x = mix(1300, -220, q); s = dep(-260*q, 0, plan9(t))+p('M810 -10H1100V1400H810Z', NO, op=0)
    return s+clip(f'M{x:.0f} -10H1200V1400H{x:.0f}Z', dep(300*(1-q), 0, plan10(max(18.9, t))+p('M1080 -10H1500V1400H1080Z', '#0c0b0e')))+tronc(x, 260)


def r10(t):                                                           # l'arbre s'ouvre en deux et son tronc devient la route
    q = douce(20.98, 21.5, t); ga = 700*q**1.3
    with opt(_11=q): s = plan11(max(21.2, t))
    with opt(_10=1): a = plan10(t)
    with opt(_10='lui'): lui = plan10(t)
    return s+dep(-ga, 0, clip('M-400 -400H526V1500H-400Z', a)+lui)+dep(ga, 0, clip('M556 -400H1500V1500H556Z', a))+(p('M0 0Z', NO) if q else '')


def r12(t):                                                           # le trou s'ouvre au milieu du rouge
    q = _f(24.55, 24.92, t); k = kepi(0, 0, 1); s12 = plan12(min(t, 24.6)); s12 = s12[:s12.rindex('<g transform="translate(')]; a = plan13(max(24.6, t))
    return s12+clip(eclat(540, 720, 60+1900*q**1.5, 30+1250*q**1.5, 13, 3, .1), a)


def _polaire(P, cx, cy, n=96):
    """Un contour, vu de son centre : n points à angles réguliers. Deux contours ainsi lus se transforment l'un en l'autre sans se croiser."""
    A = [(math.atan2(y-cy, x-cx) % (2*PI), math.hypot(x-cx, y-cy)) for x, y in P]; A.sort(); a, d = [q[0] for q in A], [q[1] for q in A]; o = []
    for i in range(n): w = 2*PI*i/n; k = float(np.interp(w, [a[-1]-2*PI]+a+[a[0]+2*PI], [d[-1]]+d+[d[0]])); o.append((cx+k*C(w), cy+k*S(w)))
    return o
def _cintre(x0, x1, yh, yc, yb):                                      # la fenêtre du plan 14, échantillonnée serré
    B = [((1-q)**3*x0+3*(1-q)**2*q*x0+3*(1-q)*q*q*x1+q**3*x1, (1-q)**3*yc+3*(1-q)*q*yh+q**3*yc) for q in [i/80 for i in range(81)]]; n = 60
    return B+[(x1, mix(yc, yb, i/n)) for i in range(1, n)]+[(mix(x1, x0, i/n), yb) for i in range(n+1)]+[(x0, mix(yb, yc, i/n)) for i in range(1, n)]
TROU = _polaire([(540+.36*(500+30*S(a*5+1.08)+18*S(a*9))*C(a), 660+19.2+.36*(560+28*S(a*4+3.44)+16*S(a*8))*S(a)) for a in [2*PI*i/240 for i in range(240)]], 540, 679)
CADRE, VITRE = _polaire(_cintre(312, 768, -10, 250, 700), 540, 380), _polaire(_cintre(330, 750, 14, 250, 700), 540, 380)


def r13(t):                                                           # le fond noir du trou est la fenêtre de nuit de l'hôpital ; le képi reste : le drap monte dessous et le porte ; lui se redresse, la tête bandée
    u = t-26.5; z13 = 1.16-.07*(t-24.6); z = mix(1.12, 1, 1-(1-_f(0, 2.1, u))**1.35); T15 = (u-2.6)*1.03; e = douce(25.85, 27.15, t); k = douce(26.0, 26.98, t)
    inv = lambda x, y: (540+(540+z13*(x-540)-540)/z, 700+(720+z13*(y-720)-700)/z)                 # du trou vers le repère de la chambre
    # le bord du trou, plus près de nous, s'écarte et sort du cadre ; sa terre prend le bleu du mur
    with opt(_13='bord'): bord = plan13(t)
    b = rampe(26.2, 26.95, t); s = fond(BL)
    if e < 1: s += g(f'translate(540 690) scale({zoom(1, 4.2, e):.3f}) translate(-540 -690)', vers(bord, BL, b) if b else bord)
    if b >= 1: s = fond(BL)
    v = 1-sort(26.75, 27.5, t); s = g(f'translate(540 700) scale({1/z:.4f}) translate(-540 -700)', s)
    s += p(f'M{760+900*v:.0f} -100H2400V1500H-10L{-10+1300*v:.0f} 1000H{250+1300*v:.0f}Z', BM) if v < 1 else ''
    l = sort(26.8, 27.4, t); s += p(f'M{312-332*l:.0f} 560H{768+342*l:.0f}V572H{312-332*l:.0f}Z', BF) if l else ''
    # la fenêtre
    f = lambda A: [(mix(x, X, k), mix(y, Y, k)) for (x, y), (X, Y) in zip([inv(540+(x-540)*(1+.5*e), 679+(y-679)*(1+.5*e)) for x, y in TROU], A)]
    ap = sort(26.4, 27.3, t); vi = poly(f(VITRE)); s += p(poly(f(CADRE)), teinte('#0c0a0d', CR, rampe(26.35, 26.7, t)))
    s += clip(vi, p('M-400 -400H1500V1500H-400Z', teinte('#0c0a0d', BN, k))+dep(0, 950*(1-ap), el(622+5*T15, 235-4*T15, 82, 82, CR))+dep(-520*(1-ap), 0, p(f'M{420+22*T15:.0f} 268q60 -26 120 -10q70 -24 150 8q-130 22 -270 2Z', BF))+dep(0, 700*(1-ap), paris_nuit()))
    m1, m2 = sort(26.75, 27.2, t), sort(26.9, 27.35, t)
    if m1: s += clip(vi, tr(f'M540 0V{704*m1:.0f}'+(f'M326 250H{mix(326, 754, m2):.0f}M754 460H{mix(754, 326, m2):.0f}' if m2 else ''), CR, 13))
    w = sort(26.94, 27.4, t); s += (p(f'M{540-256*w:.0f} 700H{540+256*w:.0f}V726H{540-256*w:.0f}Z', CR)+p(f'M{540-244*w:.0f} 726H{540+244*w:.0f}V738H{540-244*w:.0f}Z', BF)) if w else ''
    # lui, au fond du trou, que le drap recouvre ; puis il s'assied dans le lit
    e2 = douce(25.9, 26.85, t); x0, y0 = inv(545, 742); X, Y, K = mix(x0, 440, e2), mix(y0, 1450, e2), 1.12*z13/z*mix(1, 1.75, e2); dr = 460*(1-douce(25.9, 26.95, t))
    if e2 < 1: s += el(X-5, Y, 150*K/1.12, 30*K/1.12, '#050405', op=1-e2)+g(f'translate({X:.1f} {Y:.1f}) scale({K:.3f})', roule(t-24.6))
    m = sort(26.8, 27.5, t); s += dep(0, 470*(1-m), g(f'rotate({-7*(1-m):.2f} 420 1040)', g('translate(420 1040)', lui_dos(max(0, u))))) if m else ''
    n = douce(26.45, 27.5, t); s += dep(620*(1-n), 7*S(15*n)*(1-n), g('translate(694 1036)', lola_dos(max(0, u)))) if n else ''
    if dr < 460: s += dep(0, dr, drap14())
    kx, ky = X+(706-545)*K/1.12, Y-4*K/1.12; xk = mix(kx, 948, douce(26.1, 27.1, t)); yd = 1062+dr; po = lisse_min(ky, yd, 60); s += g(f'translate({xk:.1f} {po:.1f}) rotate({4*S(3.2*PI*e2)*(1-e2):.2f})', el(4, 2, 64*rampe(-40, 40, ky-yd), 10*rampe(-40, 40, ky-yd), OM)+kepi(0, 0, mix(.95*z13/z*K/(1.12*z13/z), 1.15, douce(26.1, 27.1, t)), mix(0, -4, e2)))
    with opt(_13c=2600*_f(25.85, 26.75, t)**2): cendres = plan13(t) if t < 26.75 else ''            # les cendres finissent de tomber
    return g(f'translate(540 700) scale({z:.4f}) translate(-540 -700)', s)+cendres
def lisse_min(a, b, r): h = max(0, r-abs(a-b))/r; return min(a, b)-h*h*r/4


def r14(t):                                                           # le même drap : il se soulève devant eux, les cache et devient les collines ; la colonne surgit derrière la crête
    q = douce(28.30, 29.24, t); u15 = (t-29.1)*1.03
    with opt(_15='mur'): mur = dessin_drap(u15)
    with opt(_15='lit', _drap=q): lit = dessin_drap(u15)
    x = 948+330*q**1.5; from_ = mix(plat14(min(x, 1090)), drap(min(x, 1090), u15), q)
    plis = g('', dep(0, -260*q, drap14().split('/>', 1)[1]), op=1-rampe(.0, .34, q)) if q < .34 else ''
    return mur+(eux14(t-26.5)+drap14() if q <= 0 else lit.replace('<!--eux-->', eux14(t-26.5))+plis)+(kepi14(x, from_+42*(1-q), 26*q) if x < 1200 else '')


def r16(t):                                                           # la baraque de foire se monte : le stand s'élève, le toit descend
    q = sort(32.12, 32.62, t)
    with opt(_17=q): st = L2(17, t)
    return L2(16, t)+st


def r20(t):                                                           # la poupe passe, et derrière elle il n'y a plus la mer mais la forêt
    q = _f(42.55, 43.08, t); q = q*q*(3-2*q); x = mix(-200, 1290, q)
    return dep(160*q, 0, L2(20, t))+clip(f'M-10 -10H{x:.0f}V1400H-10Z', dep(-200*(1-q), 0, p('M-300 -10H0V1400H-300Z', NO)+L2(21, t)))+tronc(x, 250, NO, '#3a333c')


FILET = [(2.5, 250), (2.5, 497), (48, 498), (51, 545), (56, 590), (63, 650), (75, 720), (80, 745), (100, 850), (105, 870), (133, 965), (195, 1150)]
def r21(t):                                                           # la moustiquaire devient le gratte-ciel, son fil la flèche ; le soleil devient la lune ; on sort de la forêt, l'avenue était derrière
    q = douce(43.42, 44.44, t); u = max(0, t-44.1); u21 = t-42.9; so = rampe(43.5, 44.4, t); lum = mix(.42, 1, rampe(43.9, 44.6, t)); av = .34*u; ta = 1+.018*S(21*u21)*(1-so); zz = 1+.09*u21
    y0 = 760-200*zz; s = fond(teinte(RF, BN, so))+el(540, mix(y0, 330, so), mix(395*zz, 150, so)*ta, mix(395*zz, 150, so)*ta, teinte(RO, CR, so))+(el(540, mix(y0, 330, so), mix(300*zz, 60, so)*ta, mix(300*zz, 60, so)*ta, teinte('#d9574f', CR, so), op=.8*(1-so)) if so < 1 else '')
    s += nuages22(u, 1-q)+p(f'M-10 {1031+78*(1-q):.0f}H1100V1400H-10Z', teinte(NO, '#10263f', lum))
    # la rue est déjà là, dans le soir ; la forêt s'en écarte
    o = 640*(1-douce(43.42, 44.5, t)); en = 1-sort(43.75, 45.0, t)
    s2 = dep(-o, 78*(1-q), avenue(av, lum, -1))+dep(o, 78*(1-q), avenue(av, lum, 1)); rue = dep(0, 78*(1-q), chaussee(u, lum, en, o))
    # le filet se resserre et durcit : c'est la tour
    m = douce(43.42, 44.30, t); zt = 1+.05*u; cible_ = [(x*zt, 1030+y*zt) for x, y in TR22]; r0 = zz/1.108; pts = [(mix(a*r0, c, m), mix(760+(b-760)*zz/1.108, d, m)) for (a, b), (c, d) in zip(FILET, cible_)]; d = poly([(540-a, b) for a, b in pts]+[(540+a, b) for a, b in pts[::-1]])
    cf = teinte(CR, teinte(NO, BM, lum), rampe(43.55, 44.1, t)); op = mix(.42, 1, rampe(43.5, 43.95, t))
    if m < 1:
        with opt(_21=0, _21l='lit'): lit = L2(21, t)
        yb = pts[-1][1]; kx, ky = pts[-1][0]/(195*r0), (yb-pts[1][1])/((1150-497)*r0); tour = clip(d, g(f'translate(540 {yb:.1f}) scale({kx:.3f} {ky:.3f}) translate(-540 {-(760+352*zz):.1f})', g(f'translate(540 760) scale({zz:.3f}) translate(-540 -760)', lit))) if op < 1 else ''
        tour += p(d, cf, op=max(0, (op-.42)/.58) if op < 1 else 1)
    else: tour = tour22(u, lum, rampe(44.3, 44.62, t))
    s += tour+s2+rue
    with opt(_21=q, _21l='sol'): sol = L2(21, t)
    with opt(_21=q, _21l='sans'): f = L2(21, t)
    ys = 760+305*zz+420*q**1.3; s += dep(0, 420*q**1.3, sol)+(clip(f'M-10 {ys:.1f}H1100V1400H-10Z', tour) if m < 1 and yb > ys else '')
    if q < 1: s += f if q < .002 else dep(-760*q**1.4, 0, clip('M-900 -900H540V1800H-900Z', f))+dep(760*q**1.4, 0, clip('M540 -900H1900V1800H540Z', f))
    return s


def r22(t):                                                           # l'avenue s'ouvre comme deux portes sur l'usine ; la lune devient une roue dentée
    q = douce(45.16, 45.72, t); u = t-44.1; av = .34*u; k = _f(45.16, 45.72, t); m = rampe(45.2, 45.68, t)
    s = L2(23, t); x, y, r = mix(540, 800, m), mix(330, 250, m), mix(150, 110, m); co = teinte(CR, '#3a7cb8', m)
    s += engrenage(x, y, r, 10, 118*max(0, t-45.5), co, teinte(CR, '#16365a', m))+el(x, y, r*mix(1.17, .74, min(1, m/.7))*(1-rampe(.7, 1, m)), r*mix(1.17, .74, min(1, m/.7))*(1-rampe(.7, 1, m)), teinte(co, '#16365a', rampe(.45, .7, m)))
    s += dep(0, 1150*q**1.6, tour22(u))+dep(-760*q, 0, avenue(av, 1, -1))+dep(760*q, 0, avenue(av, 1, 1))+dep(0, 420*q, chaussee(u))
    fd = fond(BN) if q < .02 else ''
    return (fond(BN)+el(540, 330, 150, 150, CR)+nuages22(u)+tour22(u)+avenue(av)+chaussee(u)) if q < .004 else s


def r23(t):                                                           # l'usine glisse vers la gauche, son mur de brique passe : Bardamu en sort, il marche déjà dans la rue
    q = douce(46.95, 47.95, t); x = -1290*q; W = 1080
    mur = p(f'M{W} -10H{W+190}V1400H{W}Z', '#0f2338')+''.join(tr(f'M{W} {y}H{W+190}M{W+(40 if k % 2 else 110)} {y}V{y+58}', '#1b426b', 4) for k, y in enumerate(range(-20, 1400, 58)))+p(f'M{W+176} -10H{W+200}V1400H{W+176}Z', NO)
    return plan25(t-DEB[25])+g(f'translate({x:.1f} 0)', clip('M-10 -10H1081V1400H-10Z', L2(23, t))+mur)


def r28(t):                                                           # la lune et l'eau s'allument dans le noir laissé par le coup de feu
    return L2(29, t)+p('M-10 -10H1100V1400H-10Z', '#0a0a0d', op=1-rampe(57.4, 57.78, t))


def r30(t):                                                           # la rive et le pont s'enfoncent, le soleil passe derrière la tasse qui monte, le store descend
    q = _f(61.44, 61.98, t)**2; m = sort(61.66, 62.34, t); so = douce(61.5, 62.34, t); u = max(0, t-61.9); T = (t-58.8)*3.4/3.1
    s = fond(CR)
    for x, y, w, h in ((260, 150, 330, 15), (800, 235, 380, 17), (420, 330, 300, 13), (900, 400, 260, 11)): X = x+13*T+1500*so**2; s += p(f'M{X-w:.0f} {y}Q{X:.0f} {y-h*2.4} {X+w:.0f} {y}Q{X:.0f} {y+h} {X-w:.0f} {y}Z', '#eba79b')
    y1 = mix(470, 380, _f(0, 4, u)); s += el(mix(540, 300, so), mix(806, y1, so), mix(118, 130, so), mix(118, 130, so), RO)
    with opt(_30=1): a = dessin_aube(T)
    with opt(_31=1): b = plan31(u)
    return s+(dep(0, 1420*q, a) if q < 1 else '')+dep(0, 1300*(1-m), b)+dep(0, -30-320*(1-sort(61.75, 62.3, t)), store(u*.8))


RACC = [(5.36, 5.8, r3), (9.02, 9.52, r4), (11.0, 11.62, r5), (13.3, 15.12, plan7), (15.12, 15.62, r7), (16.62, 17.75, r8), (18.58, 19.12, r9), (20.98, 21.5, r10), (24.55, 24.92, r12), (25.85, 27.5, r13), (28.30, 29.24, r14), (32.12, 32.7, r16), (42.55, 43.08, r20), (43.42, 45.0, r21),
        (45.16, 45.72, r22), (46.95, 47.95, r23), (57.4, 57.8, r28), (61.44, 62.36, r30)]
def image(t):
    for a, b, f in RACC:
        if a <= t < b: return f(t)
    return dessin_tasse(t) if t < 3.5 else dessin(t) if t < 26.5 else dessin2(t)


# ------------------------------------------------------------ calage sur la voix
# Les plans restent dessinés dans leur temps de script ; seul ce passage voix -> script porte le calage. Refaire la voix = refaire timings.json, rien d'autre.
import json
from pathlib import Path
RAC = Path(__file__).resolve().parents[3]
SCRIPT = [0, 1.9]+[a for a, _ in PLANS]+[a for a, *_ in PLANS2 if a != DEB[24]]+[FIN2]
FIN_VOIX = 80.85


def coupes():
    """Début de chaque plan dans la voix : le premier mot du plan ; un bruit (BRAOUM, PAN) commence à la fin du mot d'avant."""
    m = json.loads((RAC/'voix/06-celine-voyage-au-bout-de-la-nuit.timings.json').read_text())['words']
    return [0]+[m[i][0][0] if m[i] else m[i-1][-1][1] for i in range(1, len(m))]+[FIN_VOIX]


VOIX = coupes()
def _pentes():                                                        # cubique monotone : la vitesse change en douceur, jamais d'un coup à une coupe
    h = [b-a for a, b in zip(VOIX, VOIX[1:])]; d = [(b-a)/k for a, b, k in zip(SCRIPT, SCRIPT[1:], h)]
    return h, [d[0]]+[(3*(h[i-1]+h[i]))/((2*h[i]+h[i-1])/d[i-1]+(h[i]+2*h[i-1])/d[i]) for i in range(1, len(h))]+[d[-1]]
_H, _M = _pentes()
def script(v):
    """Temps de voix -> temps de script."""
    i = max(0, min(len(_H)-1, sum(a <= v for a in VOIX)-1)); h = _H[i]; x = max(0, min(1, (v-VOIX[i])/h)); a, b = SCRIPT[i], SCRIPT[i+1]
    return a*(1+2*x)*(1-x)**2+b*x*x*(3-2*x)+h*(_M[i]*x*(1-x)**2-_M[i+1]*x*x*(1-x))


def image_voix(v): return image(min(script(v), FIN2-.001))


if __name__ == '__main__':                                            # instants en secondes de voix
    A = [float(a) for a in sys.argv[1:]]
    if len(A) == 2: rendre(image_voix, 'out/celine-voix', A[0], A[1])
    else: rendre(image_voix, 'out/celine-voix', 0, FIN_VOIX, instants=A or None)
