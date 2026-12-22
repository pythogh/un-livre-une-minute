"""Livre 7 · lot 3, plans 16 à 27 (38,4 à 65 s).
15 → 16 la caméra monte au tableau · 16 → 18 il tombe, l'écran prend la pièce · 18 → 19 l'image se déchire entre eux et découvre la salle · 19 → 23 une seule scène, la lumière agit
23 → 24 le ruban ne bouge pas, on descend · 24 → 25 la porte s'ouvre · 25 → 27 la cage vient à nous"""
import sys
from lot2 import *
from lot2 import _f, _pts
import lot2 as L2
from shapely.geometry import LineString, Polygon as Pg, box
from shapely.ops import unary_union
from shapely import affinity
MOT = L2.MOT


# ------------------------------------------------------------ 16 à 18 : le tableau, puis l'écran
def ecran_mur(a, v=0.):
    """L'écran caché derrière la gravure. a : lumière qui déborde ; v : la voix, elle bat."""
    if a <= 0: return ''
    s = ''
    for d, n in ((190, 0), (120, 1), (60, 2)): s += trou(cadre(246-d*a, -560-d*a, 580+2*d*a, 716+2*d*a), cadre(246, -560, 580, 716)).replace(NO, f'url(#l{n})')
    e = 10+16*v; s += p(cadre(246-e*a, -560-e*a, 580+2*e*a, 716+2*e*a), teinte(TU, PA, .3+.6*v))
    s += p(cadre(262, -544, 548, 684), NO)+p(cadre(262, -544, 548, 9), '#39404d')+p('M300 -500Q536 -522 772 -500Q792 -200 772 98Q536 118 300 98Q280 -200 300 -500Z', TU)+p('M322 -478Q536 -498 750 -478Q768 -200 750 76Q536 94 322 76Q304 -200 322 -478Z', TC)+p('M352 -448Q536 -466 720 -448Q734 -200 720 46Q536 62 352 46Q338 -200 352 -448Z', PA)
    return s+p('M300 -500Q536 -522 772 -500Q792 -200 772 98Q536 118 300 98Q280 -200 300 -500Z', 'url(#ba)', op=.45)
def eclats(t, t0):
    """Le verre du cadre se brise : des éclats en volume, qui tombent et restent au sol."""
    u = t-t0; r = random.Random(5); s = ''
    for i in range(26):
        a = r.uniform(-2.9, -.25); v = r.uniform(500, 1500); x0, y0 = 540+r.uniform(-260, 260), 640+r.uniform(-220, 260); x, y = x0+v*C(a)*u, y0+v*S(a)*u+1700*u*u; sol = 960+r.uniform(0, 330)
        z = r.uniform(26, 92); w = r.uniform(-9, 9); T = (-v*S(a)+math.sqrt(max(0, (v*S(a))**2+4*1700*(sol-y0))))/(2*1700)
        if u > T: x = x0+v*C(a)*T+40*C(a)*(1-math.exp(-5*(u-T))); y = sol; w *= T
        else: w *= u
        P = [(z*C(w+q), z*(.45 if u > T else .8)*S(w+q)) for q in (0, 1.9, 3.9)]; s += p(poly([(x+a_+7, y+b_+10) for a_, b_ in P]), TF)+p(poly([(x+a_, y+b_) for a_, b_ in P]), (TC, PA, TU)[i % 3])+tr('M%.0f %.0fL%.0f %.0f' % (x+P[0][0], y+P[0][1], x+P[1][0], y+P[1][1]), PA, 4)
    return s
def piece(t):
    """La chambre du plan 15, entière : table, porte, les deux amants, le vieil homme."""
    a = rampe(39.45, 39.95, t)*.55 if t < 41.48 else 1; v = max([math.exp(-6*(t-x)) for x in (40.54, 40.62, 41.10, 41.38) if t >= x] or [0]) if t < 41.6 else .6+.1*S(9*t)
    u = max(0, t-41.46); chute_ = min(2600*u*u, 742)-abs(amorti(u-.534, 60, 6, 13)); rot = 9*sort(0, .2, u)+16*rampe(.1, .5, u)-17*rampe(.5, .95, u); tremble = 5*v*S(60*t)*(39.5 < t < 41.47)
    br = t > 41.86; k = rampe(41.5, 42.15, t); T_ = f'translate({tremble:.1f} {min(chute_, 1500):.1f}) rotate({rot:.1f} 330 -540)'
    s = virer(L2.chambre15(t, couple=t < 41.55, tableau=T_, derriere=ecran_mur(a, v)), k)
    # lui devant, puis eux
    d = rampe(42.75, 43.9, t); px = 1410; s += g(f'translate({px} 1130) scale({1.34:.2f})', p('M-60 0L-300 210H-200L60 0Z', '#05080b')+antiquaire(d, t))+tr('M%.0f 1126L%.0f 1130' % (px-240, px-330), '#5a2a26', 0.1)
    if br: s += eclats(t, 41.86)
    return s
def amants(t, qui='wj'):
    s = ''
    if 'w' in qui: s += p('M-150 1600L-420 1900H-140L-30 1600Z', '#05080b')+g(f'translate({-60+2*S(1.3*t):.1f} 1600) scale(2.15)', winston()+tr('M-34 -322Q0 -306 34 -322', '#39404d', 4)+p('M49 -318C66 -306 76 -288 79 -250L82 -214L77 -214C74 -262 66 -294 46 -312Z', TC))
    if 'j' in qui: s += g(f'translate({196+2*S(1.3*t+1):.1f} 1600) scale(2.12)', julia(t=t)+p('M42 -304C58 -294 66 -262 66 -214L61 -214C60 -258 54 -286 38 -298Z', TC))
    return s


# ------------------------------------------------------------ 24 : le couloir du bas, la porte 101
def porte101(k, ouvre=0.):
    """k : échelle ; ouvre : les deux battants rentrent dans le mur. Centrée en (0, 0), 200 × 330."""
    s = p('M-122 170V-196H122V170Z', '#232a36')+p('M-122 -196H122V-184H-122Z', '#4a5468')+p('M-104 170V-170H104V170Z', '#05080b')
    for sg in (-1, 1):
        x = sg*98*ouvre; q = p(f'M{x} 170V-170H{x+sg*104}V170Z', TF)+p(f'M{x+sg*10} 150V-60H{x+sg*92}V150Z', TN)+p(f'M{x} 170V-170H{x+sg*7}V170Z', TC if sg < 0 else '#0a1f23')+''.join(el(x+sg*96, y, 4, 4, TC) for y in range(-150, 170, 40))+tr(f'M{x+sg*22} 0V60', TC, 7)
        s += clip('M-104 170V-170H104V170Z', q)
    d, w = lettres('101', 62, '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'); s += p('M-76 -264H76V-200H-76Z', '#05080b')+p('M-76 -264H76V-258H-76Z', TC)+g(f'translate({-w/2:.1f} -210)', p(d, PA))
    return s
def couloir101(t, dedans=''):
    """La caméra avance ; la porte est à zp, elle grandit jusqu'à nous laisser passer."""
    zp = zoom(15, .62, _f(55.6, 58.25, t)**1.25); av = 15-zp; q = lambda P, c, **k: p(poly([(540+900*x/max(z, .25), 640-900*(y-1.5)/max(z, .25)) for x, y, z in P]), c, **k); L, H = 1.9, 3.0; s = fond('#0a1f23')
    for a, b in ((zp, .3),):
        s += q([(-L, 0, a), (L, 0, a), (L, H, a), (-L, H, a)], TN)+q([(-L, H, a), (L, H, a), (L, H, b), (-L, H, b)], '#0a1f23')+q([(-L, 0, a), (L, 0, a), (L, 0, b), (-L, 0, b)], '#0c363b')+q([(-L, 0, a), (-L, H, a), (-L, H, b), (-L, 0, b)], '#0f4248')+q([(L, 0, a), (L, H, a), (L, H, b), (L, 0, b)], '#0a2b30')+q([(L, 0, a), (L, H, a), (L, H, b), (L, 0, b)], 'url(#hf)')
    z = 16-(av % 2.2)+4.4
    while z > .5:
        if z < zp:
            s += q([(-.36, H, z), (.36, H, z), (.36, H, max(.4, z-.5)), (-.36, H, max(.4, z-.5))], TC)+q([(-.9, 0, z+.2), (.9, 0, z+.2), (1.0, 0, max(.4, z-.7)), (-1.0, 0, max(.4, z-.7))], TF)+q([(-.9, 0, z+.2), (.9, 0, z+.2), (1.0, 0, max(.4, z-.7)), (-1.0, 0, max(.4, z-.7))], 'url(#c2)')
            for sg in (-1, 1): s += q([(sg*L, 0, z), (sg*L, 2.1, z), (sg*L, 2.1, max(.4, z-.8)), (sg*L, 0, max(.4, z-.8))], '#05080b')+q([(sg*L, .06, z-.07), (sg*L, 2.02, z-.07), (sg*L, 2.02, max(.4, z-.73)), (sg*L, .06, max(.4, z-.73))], '#1a5358' if sg < 0 else '#12393e')+q([(sg*L, 1.5, z-.25), (sg*L, 1.72, z-.25), (sg*L, 1.72, max(.4, z-.55)), (sg*L, 1.5, max(.4, z-.55))], TU)
        z -= 2.2
    k = 900/zp*2.9/366; y = 640-900*(1.36-1.5)/zp; o = rampe(57.35, 57.95, t)
    if dedans and o > 0: s += g(f'translate(540 {y:.1f}) scale({k:.4f})', porte101(k, o)); s += clip(cadre(540-98*o*k, y-170*k, 196*o*k, 340*k), dedans)
    else: s += g(f'translate(540 {y:.1f}) scale({k:.4f})', porte101(k, o))
    return s
def garde(n, t):
    """Un des hommes en manteau de la photo, de dos."""
    return ''.join(p(poly(a), NO) for a in dignitaire(n))+tr('M0 -360V-40', '#2a3140', 5)+tr('M-22 -372Q0 -356 22 -372', '#39404d', 5)
def escorte(t, x=540., y=1110., k=.92, ecart=0.):
    b = lambda ph: 7*abs(S(5.6*t+ph)); s = ''
    for sg, n in ((-1, 0), (1, 2)): s += g(f'translate({x+sg*(178+ecart):.0f} {y+16-b(1.2*sg):.1f}) scale({k*1.06:.3f})', garde(n, t))
    return s+g(f'translate({x:.0f} {y:.0f}) scale({k:.3f})', marche(t, ruban=True, v=1.8))


# ------------------------------------------------------------ 25 à 27 : la pièce, l'ombre qui change, la cage
def U(*G): return unary_union([LineString(a).buffer(r) if len(a) > 1 else Point(a[0]).buffer(r) for a, r in G])
def _formes():
    n = lambda P: [q[:2] for q in lissage([tuple(a) for a in P], 6)][:-5]
    bo = Pg([(-190, -250), (190, -250), (206, 40), (-206, 40)]).buffer(12)
    ar = [Point(0, -120).buffer(92), affinity.scale(Point(0, -250).buffer(124), 1, 1.12)]
    for sg in (-1, 1):
        for a, b, c in (((60, -170), (250, -330), (390, -90)), ((70, -140), (290, -210), (440, 40)), ((70, -110), (250, -60), (330, 130)), ((50, -80), (150, 20), (170, 170))): ar.append(LineString([(sg*a[0], a[1]), (sg*b[0], b[1]), (sg*c[0], c[1])]).buffer(15))
    ar = unary_union(ar)
    se = unary_union([LineString(n([(-330, 90, 1), (-200, 130), (0, 60), (190, 120), (290, 40), (200, -60), (0, -50), (-140, -110), (-120, -230), (0, -290), (70, -380, 1)])).buffer(38), affinity.rotate(affinity.scale(Point(110, -410).buffer(62), 1.35, .8), 25), LineString([(170, -400), (250, -370)]).buffer(6), LineString([(250, -370), (290, -390)]).buffer(5), LineString([(250, -370), (286, -346)]).buffer(5)])
    ra = unary_union([Pg(n([(-250, 90, 1), (-270, -40), (-180, -190), (0, -230), (130, -200), (230, -150), (330, -60), (372, -16, 1), (330, 14), (220, 30), (200, 92, 1)])), affinity.rotate(affinity.scale(Point(150, -222).buffer(50), .8, 1.1), 20), affinity.rotate(affinity.scale(Point(212, -188).buffer(36), .8, 1.15), 25), LineString(n([(-240, 60, 1), (-340, 96), (-430, 40), (-470, -90), (-420, -190, 1)])).buffer(13), LineString([(120, 80), (150, 104)]).buffer(18), LineString([(-160, 86), (-110, 104)]).buffer(20)])
    return [np.asarray(contour(list(G.buffer(.1).exterior.coords)[:-1])) for G in (bo, ar, se, ra)]
FORMES = _formes()
def ombre25(t):
    T = ((58.42, 58.80, 0, 1), (59.18, 59.60, 1, 2), (60.18, 60.72, 2, 3))
    f = FORMES[0]
    for a, b, i, j in T:
        if t >= a: f = FORMES[i]*(1-rampe(a, b, t))+FORMES[j]*rampe(a, b, t)
    y = f[:, 1:]; return f+np.c_[7*np.sin(3*t+y/90), 5*np.sin(2.4*t+f[:, :1]/110)]
def yeux(t, k=1.):
    s = ''
    for i, (x, y, e) in enumerate(((-76, 62, 1), (76, -52, .85), (0, 96, 1.05), (-76, -104, .7), (152, 100, .8))):
        c = (.12 if (t*1.1+i*.37) % 1 > .93 else 1)*(1-rampe(62.55+.05*i, 62.75+.05*i, t))
        if c <= .01: continue
        dx = 0; dx = 4*S(1.7*t+i*2); dx = 4*S(1.7*t+i*2); s += el(x-13*e+dx, y, 7*e, 8*e*c, TC)+el(x+13*e+dx, y, 7*e, 8*e*c, TC)
    return s
def cage(t, drap=0.):
    """La cage, quatre barreaux devant, posée ; Centrée, 380 × 330."""
    s = p('M-190 160V-150H190V160Z', '#05080b')+p('M190 160V-150L232 -190V118Z', '#0a1f23')+p('M-190 -150L-148 -190H232L190 -150Z', TF)
    s += tr('M208 140V-166M221 128V-178', TF, 5)+yeux(t)+(tr(f'M-150 140C-110 {118+6*S(2*t):.0f} -90 150 -40 {136+5*S(3*t):.0f}', TF, 7*(1-rampe(62.5, 62.8, t))) if t < 62.79 else '')
    s += prisonniere(t) if t > 62.8 else ''
    s += ''.join(tr(f'M{x} -150V160', '#0a1f23', 26)+tr(f'M{x} -150V160', TU, 15)+tr(f'M{x-4} -146V156', TC, 4) for x in (-114, -38, 38, 114))
    s += tr('M-190 -150H190V160H-190Z', '#0a1f23', 26)+tr('M-190 -150H190V160H-190Z', TU, 15)+tr('M-190 -154H190', TC, 4)+tr('M-190 8H190', '#0a1f23', 20)+tr('M-190 8H190', TU, 11)+tr('M-40 -190Q21 -262 82 -190', TU, 12)
    return s
CY = 850
def salle101(t, rec=1.):
    """La pièce nue : une table, la chose couverte, et son ombre au mur."""
    s = p(cadre(-300, -300, 1700, 2000), TN)+p(poly([(540+600*C(a), 470+520*S(a)) for a in np.linspace(0, 6.28, 60)]), TF)+p(poly([(540+510*C(a), 470+440*S(a)) for a in np.linspace(0, 6.28, 60)]), TU)+p(poly([(540+400*C(a), 480+350*S(a)) for a in np.linspace(0, 6.28, 60)]), 'url(#l1)')
    r = random.Random(3)
    for x, y in ((40, 200), (980, 120), (930, 700), (120, 640)): s += tr(f'M{x} {y}l{r.randint(20, 60)} {r.randint(40, 90)}l{r.randint(-50, -10)} {r.randint(30, 70)}', '#0a2b30', 5)
    f = ombre25(t); k = 1.02+.03*S(1.3*t); s += p(poly([(540+x*k, 600+y*k) for x, y in f]), '#071518')
    s += p(cadre(-300, 960, 1700, 1000), '#0c363b')+p(cadre(-300, 950, 1700, 16), '#071518')
    for i in range(-7, 8): s += tr(f'M{540+i*110} 966L{540+i*330} 1500', '#082a2e', 5)
    s += p('M150 1290C300 1230 780 1230 930 1290C820 1350 260 1350 150 1290Z', '#05080b')
    s += p('M250 1000H292V1290H250ZM788 1000H830V1290H788Z', '#05080b')+p('M210 984H870L910 1024H170Z', TF)+p('M170 1024H910V1050H170Z', '#05080b')+p('M170 1024H910V1030H170Z', TC)
    s += p('M330 1006H770L740 992H360Z', '#0a1f23'); return s


# ------------------------------------------------------------ le montage
def dessin(t):
    if t < 38.4: return L2.dessin(t)
    if t < 45.5:                                                # 16 à 19, une seule pièce
        a = douce(38.4, 39.55, t); b = rampe(41.62, 42.75, t); c = douce(43.55, 44.4, t)
        z = mix(mix(mix(1.05, 1.0, a)*(1+.07*_f(39.3, 41.7, t)), .56, b), .74, c); cx = mix(mix(540, 700, b), 90, c); cy = mix(mix(mix(640, -285, a), 330, b), 940, c); sy = mix(640, 680, a); ch = amorti(t-41.86, 26, 7, 46)
        T_ = f'translate(540 {sy+ch:.1f}) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})'; base = piece(t)
        if t < 44.42: return g(T_, base+(amants(t) if t > 41.5 else ''))
        # 19 : tout s'éteint sauf un rond de lumière sur chacun ; le sien s'éteint aussi. Il reste seul, la salle s'allume autour de lui
        n = rampe(44.40, 44.78, t); lj = 1-rampe(44.98, 45.22, t); al = rampe(45.15, 45.75, t); e = douce(45.0, 46.05, t); Kw = 2.15*z; X0, Y0 = 540+z*(-60-cx), 680+ch+z*(1600-cy); X1, Y1 = PI.V3(-2.0, 0, 8.2); K1 = FO20/8.2*1.76/400
        X, Y, K = mix(X0, X1, e), mix(Y0, Y1, e), zoom(Kw, K1, e); Z = K/K1; s = g(f'translate({X:.2f} {Y:.2f}) scale({Z:.4f}) translate({-X1:.2f} {-Y1:.2f})', salle20(t)) if al > 0 else ''
        s = (g(T_, base+amants(t)) if n < 1 else s)+p(cadre(-10, -10, 1110, 1400), '#05080b', op=n if n < 1 else 1-al)
        cone = lambda x, y, k, l: p(poly([(x-34*k, -20), (x+34*k, -20), (x+150*k, y), (x-150*k, y)]), TC, op=.16*l)+el(round(x, 1), round(y, 1), round(150*k, 1), round(34*k, 1), teinte('#05080b', TU, l)) if l > .01 else ''
        if al < 1:
            xj = 540+z*(196-cx); s += (cone(xj, Y0, Kw, n*lj) if t < 45.22 else '')+cone(X, Y, K, n*(1-al))+(g(f'translate({xj:.1f} {Y0:.1f}) scale({Kw*2.12/2.15:.4f})', julia(t=t), lj) if t < 45.22 else '')
            s += g(f'translate({X:.2f} {Y:.2f}) scale({K:.4f})', winston(ruban=t)+tr('M-52 -314C-72 -298 -80 -250 -79 -176', TC, 5), 1-.0*al)
        return s
    if t < 55.4:                                                # 20 à 23
        s = salle20(t); k = douce(48.3, 49.95, t)*(1-douce(49.95, 50.8, t)); r_ = trap(53.4, 55.3, t, .3); xw, yw = ruban_pos()
        z = zoom(lent(t)+.30*k, 2.6, r_); q = 1-1/(z) if r_ > 0 else 0; q = 1-(1-(z-1.09)/(2.6-1.09))*1/z*1.09 if r_ > 0 else 0
        cx, cy = mix(540, 300, k), mix(680, 640, k)
        return cam20(cx, cy, xw, yw, q, z, r_, s)
    if t < 58.35:                                               # 24 : la caméra glisse le long du même mur, jusqu'à la porte 101 ; elle s'ouvre
        D_ = 2700*trap(55.0, 57.35, t, .3); o = rampe(57.30, 57.75, t); k = trap(57.45, 58.35, t, .3); Z = zoom(1, 1/KP, k); f = 1-(1-(Z-1)/(1/KP-1))/Z
        s = g(f'translate({-D_:.1f} 0)', (scene23(t) if D_ < 1300 else '')+mur101(t, o, D_))
        u = 1-rampe(57.25, 57.6, t); arr = 1-sort(55.6, 56.7, t); s += ombres3(t, -900*arr, u) if t > 55.35 and u > 0 else ''
        return g(f'translate(540 680) scale({Z:.4f}) translate(-540 {-mix(680, YP, f):.2f})', s)
    if t < 65.05:                                               # 25 à 27
        k = trap(60.95, 62.7, t); z0 = 1+.04*_f(58.35, 60.95, t); z = zoom(z0, 4.4, k); f = (z-z0)/(4.4-z0); f = 1-(1-f)*z0/z
        return g(f'translate(540 {mix(680, 700, f):.1f}) scale({z:.4f}) translate(-540 {-mix(680, CY, f):.2f})', scene25(t))


FO20 = 1270
def ruban_pos():
    X, Y = PI.V3(-2.0, 0, 8.2); k = FO20/8.2*1.76/400; return X+k*.9*74, Y-k*150
def lent(t): return 1+.09*_f(44.42, 53.5, t)
def salle20(t):
    b = sort(47.15, 47.8, t); d = _f(47.70, 48.25, t)*1.0; m = 6.6*(1-sort(45.35, 47.0, t)); fo = rampe(49.95, 50.2, t)*(1-rampe(52.0, 52.8, t))
    w = _f(50.5, 51.0, t)*(1-_f(51.9, 52.6, t)); x = .55*S(3.4*(t-50.5))*w+.03*S(1.5*t); du = rampe(50.75, 51.25, t)*(1-rampe(52.2, 52.9, t))
    return PI.plan20(t, b, d if t < 49 else 1, m, x, du, fo, rampe(52.3, 53.9, t)**1.5)
def cam20(cx, cy, xw, yw, q, z, r_, s): return g(f'translate(540 {mix(680, 640, r_):.1f}) scale({z:.4f}) translate({-mix(cx, xw, q):.2f} {-mix(cy, yw-100, q):.2f})', s)
def scene23(t):
    """La fin du plan 23, telle quelle, que la caméra laisse sur sa gauche."""
    xw, yw = ruban_pos(); return cam20(540, 680, xw, yw, 1, 2.6, 1, salle20(t))


# ------------------------------------------------------------ 24 : le long du mur, 99, 100, 101
YB = 640+2.6*(PI.V3(0, 0, PI.ZB)[1]-(ruban_pos()[1]-100)); HP, LP = 800, 420; KP = LP/1080; YP = YB-HP/2
def mur101(t, o, D_):
    """Le même carrelage, à la même taille. o : la porte 101 rentre dans le mur."""
    a = 7.4/11*1270/PI.ZB*2.6; h = PI.H_/10*1270/PI.ZB*2.6; r = random.Random(6); s = p(cadre(1080, -300, 3400, YB+300), '#0a2b30')
    for i in range(int(3400/a)+1):
        for j in range(8):
            c = r.choice(('#0f3f45', '#0d3a40', '#124950', '#0c343a')); s += p(cadre(1080+i*a+5, YB-(j+1)*h+5, a-10, h-10), c)
    s += p(cadre(1080, YB-62, 3400, 62), '#081d21')+p(cadre(1080, YB, 3400, 900), '#0a2024')
    for i in range(-4, 40): s += p(poly([(1080+i*180, YB), (1080+i*180+90, YB), (1080+i*180-40, YB+500), (1080+i*180-220, YB+500)]), '#0d2a2f')
    s += p(cadre(1040, -300, 90, YB+300), '#071518')+p(cadre(1040, -300, 12, YB+300), '#1a5358')            # un pilier cache la jointure
    for n, x in enumerate((1690, 2465, 3240)):
        num = ('99', '100', '101')[n]; y = YB-HP; s += p(f'M{x-90} -300H{x+90}L{x+300} {YB+380}H{x-300}Z', TU, op=.10)+p(cadre(x-LP/2-34, y-34, LP+68, HP+34), '#05080b')+p(cadre(x-LP/2-34, y-34, LP+68, 8), TF)
        dx = (LP+10)*o if n == 2 else 0
        d, w = lettres(num, 170, '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf'); f = p(cadre(x-LP/2+dx, y, LP, HP), TF)+p(cadre(x-LP/2+dx, y, 10, HP), TU)+p(cadre(x-LP/2+34+dx, y+430, LP-68, HP-480), TN)+g(f'translate({x-w/2+dx:.1f} {y+300})', p(d, PA))+tr(f'M{x-LP/2+44+dx:.0f} {y+350}V{y+410}', TC, 14)+''.join(el(x-LP/2+26+dx, y+30+q*74, 6, 6, TC)+el(x+LP/2-26+dx, y+30+q*74, 6, 6, TC) for q in range(11))
        if n == 2 and o > 0: s += clip(cadre(x-LP/2, y, LP, HP), p(cadre(x-LP/2, y, LP, HP), TN)+g(f'translate({x-LP/2:.1f} {YP-680*KP+0:.1f}) scale({KP:.5f})', scene25(t))+f)
        else: s += f
    return s
def ombres3(t, dx, u=1.):
    """Lui entre deux gardes : seulement leurs ombres sur le mur. Elles avancent avec nous, d'un pas lourd."""
    s = ''
    for x, n, ph, k in ((-212, 0, 0, 1.32), (226, 2, .9, 1.34), (6, None, 1.7, 1.20)):
        a = 5.2*t+ph; q = g(f'translate({540+x+dx:.0f} {YB+250-13*abs(S(a)):.1f}) rotate({1.3*S(a):.2f}) scale({k})', ''.join(p(poly(P), '#05080b') for P in dignitaire(n)) if n is not None else winston(c='#05080b', cheveux='#05080b')); s += q
    return g('translate(0 0)', s, .74*u)


# ------------------------------------------------------------ 25 à 27 : la pièce, la cage, elle derrière les barreaux
def scene25(t): return salle101(t)+g(f'translate(540 {CY})', cage(t))+g(f'translate(286 1392) scale(1.28 {1.28*(1+.005*S(2.1*t)):.4f})', winston(ruban=t)+tr('M-52 -314C-72 -298 -80 -250 -79 -176', TC, 5))
def prisonniere(t):
    """Sa place à elle : une lumière s'allume au fond de la cage, Julia est derrière les barreaux ; puis tout s'éteint."""
    l = rampe(62.85, 63.45, t)*(1-rampe(64.30, 64.95, t)); f = rampe(64.45, 65.0, t)
    if l <= 0: return ''
    s = clip('M-186 156V-146H186V156Z', el(0, 30, 176, 190, teinte('#05080b', TN, l))+el(0, 30, round(128+7*S(3.3*t), 1), round(150+7*S(3.3*t), 1), teinte('#05080b', TF, l))+el(0, 24, round(84+6*S(3.3*t+.5), 1), round(112+6*S(3.3*t+.5), 1), teinte('#05080b', TU, l))+p('M-186 156V120H186V156Z', '#05080b')
        +g(f'translate({3.5*S(2.1*t):.2f} 148) rotate({1.6*S(2.1*t+.6):.2f}) scale({.66-.03*_f(62.9, 64.9, t):.4f})', julia(ceinture=False, t=t).replace('#241317', NO).replace('#5a2a26', '#2a3140')+CEINT, min(1, 1.4*l)))
    return s


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(dessin, OUT, 38.4, 65.05, motifs=MOT, instants=A or None)
