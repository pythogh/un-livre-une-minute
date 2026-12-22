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
    """La boule brisée : des éclats de verre en volume, et le corail, minuscule, qui roule."""
    u = t-t0; r = random.Random(5); s = ''
    for i in range(26):
        a = r.uniform(-2.9, -.25); v = r.uniform(500, 1500); x0, y0 = 540+r.uniform(-260, 260), 640+r.uniform(-220, 260); x, y = x0+v*C(a)*u, y0+v*S(a)*u+1700*u*u; sol = 960+r.uniform(0, 330)
        z = r.uniform(26, 92); w = r.uniform(-9, 9); T = (-v*S(a)+math.sqrt(max(0, (v*S(a))**2+4*1700*(sol-y0))))/(2*1700)
        if u > T: x = x0+v*C(a)*T+40*C(a)*(1-math.exp(-5*(u-T))); y = sol; w *= T
        else: w *= u
        P = [(z*C(w+q), z*(.45 if u > T else .8)*S(w+q)) for q in (0, 1.9, 3.9)]; s += p(poly([(x+a_+7, y+b_+10) for a_, b_ in P]), TF)+p(poly([(x+a_, y+b_) for a_, b_ in P]), (TC, PA, TU)[i % 3])+tr('M%.0f %.0fL%.0f %.0f' % (x+P[0][0], y+P[0][1], x+P[1][0], y+P[1][1]), PA, 4)
    e = sort(0, .9, u); x, y = 556+170*e, mix(1012, 1070, min(1, u*3)); return s+el(x+6, y+4, 60, 13, '#05080b')+g(f'rotate({-70*e:.0f} {x:.0f} {y-26:.0f})', corail(x, y, mix(.40, .30, e)))
def piece(t):
    """La chambre du plan 15, entière : table, porte, les deux amants, le vieil homme."""
    a = rampe(39.45, 39.95, t)*.55 if t < 41.48 else 1; v = max([math.exp(-6*(t-x)) for x in (40.54, 40.62, 41.10, 41.38) if t >= x] or [0]) if t < 41.6 else .6+.1*S(9*t)
    u = max(0, t-41.46); chute_ = min(2600*u*u, 742)-abs(amorti(u-.534, 60, 6, 13)); rot = 9*sort(0, .2, u)+16*rampe(.1, .5, u)-17*rampe(.5, .95, u); tremble = 5*v*S(60*t)*(39.5 < t < 41.47)
    br = t > 41.86; k = rampe(41.5, 42.15, t); T_ = f'translate({tremble:.1f} {min(chute_, 1500):.1f}) rotate({rot:.1f} 330 -540)'
    s = virer(PI.plan15(t, T_, ecran_mur(a, v), not br), k)
    if u <= 0 or not br: s = s if k > 0 or a <= 0 else s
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
        c = (.12 if (t*1.1+i*.37) % 1 > .93 else 1)*(1-rampe(64.55+.06*i, 64.78+.06*i, t))
        if c <= .01: continue
        dx = 0; dx = 4*S(1.7*t+i*2); dx = 4*S(1.7*t+i*2); s += el(x-13*e+dx, y, 7*e, 8*e*c, TC)+el(x+13*e+dx, y, 7*e, 8*e*c, TC)
    return s
def cage(t, drap=0.):
    """La cage, quatre barreaux devant, posée ; drap : 0 couverte, 1 découverte. Centrée, 380 × 330."""
    s = p('M-190 160V-150H190V160Z', '#05080b')+p('M190 160V-150L232 -190V118Z', '#0a1f23')+p('M-190 -150L-148 -190H232L190 -150Z', TF)
    s += tr('M208 140V-166M221 128V-178', TF, 5)+yeux(t)+(tr(f'M-150 140C-110 {118+6*S(2*t):.0f} -90 150 -40 {136+5*S(3*t):.0f}', TF, 7*(1-rampe(64.4, 64.9, t))) if t < 64.88 else '')
    s += ''.join(tr(f'M{x} -150V160', '#0a1f23', 26)+tr(f'M{x} -150V160', TU, 15)+tr(f'M{x-4} -146V156', TC, 4) for x in (-114, -38, 38, 114))
    s += tr('M-190 -150H190V160H-190Z', '#0a1f23', 26)+tr('M-190 -150H190V160H-190Z', TU, 15)+tr('M-190 -154H190', TC, 4)+tr('M-190 8H190', '#0a1f23', 20)+tr('M-190 8H190', TU, 11)+tr('M-40 -190Q21 -262 82 -190', TU, 12)
    if drap < 1:                                                # le drap glisse vers la gauche et tombe
        e = drap*drap; x, y = -560*e, 420*e; w = 10*S(5*t)*drap; s += g(f'translate({x:.0f} {y:.0f}) rotate({-34*e:.0f})', p(f'M-206 176C-214 40 -210 -120 -200 -166Q-120 -214 20 -210Q180 -216 236 -196C246 -90 248 40 {246+w:.0f} 150Q{206+w:.0f} 196 {150+w:.0f} 172Q100 200 40 176Q-30 204 -96 178Q-150 200 -206 176Z', PO)+p('M150 172C166 60 176 -90 190 -200L236 -196C246 -90 248 40 246 150Q206 196 150 172Z', '#9fb9b6')+tr('M-120 176C-116 60 -120 -60 -100 -190M-20 184C-10 60 -22 -80 -10 -204M80 184C84 60 78 -90 92 -206', '#b9c4bd', 6)+p('M-206 176C-214 40 -210 -120 -200 -166L-160 -186C-170 -60 -170 60 -168 190Z', 'url(#mo)'))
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
        a = douce(38.4, 39.55, t); b = rampe(41.62, 42.75, t); c = douce(43.75, 44.5, t)
        z = mix(mix(mix(1.05, 1.0, a)*(1+.07*_f(39.3, 41.7, t)), .56, b), .74, c); cx = mix(mix(540, 700, b), 90, c); cy = mix(mix(mix(640, -150, a), 330, b), 940, c); sy = mix(640, 680, a); ch = amorti(t-41.86, 26, 7, 46)
        T_ = f'translate(540 {sy+ch:.1f}) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})'; base = piece(t)
        if t < 44.42: return g(T_, base+(amants(t) if t > 41.5 else ''))
        # 19 : l'image se déchire entre eux ; dessous, la salle carrelée
        k = rampe(44.42, 45.45, t); e = k*k*(3-2*k)*.5+k*k*.5; G_ = [(-60, -60), (560, -60), (532, 200), (566, 430), (528, 660), (560, 900), (526, 1130), (548, 1420), (-60, 1420)]; D_ = [(1140, -60), (560, -60), (532, 200), (566, 430), (528, 660), (560, 900), (526, 1130), (548, 1420), (1140, 1420)]
        z2 = lent(t); s = g(f'translate(540 680) scale({z2:.4f}) translate(-540 -680)', salle20(t)); im = g(T_, base+amants(t)); dx = 760*e
        for sg, P in ((-1, G_), (1, D_)):
            q = f'translate({sg*dx:.1f} {60*e:.1f}) rotate({sg*7*e:.2f} 540 1400)'; bordure = P[1:8]
            s += g(q, p(poly([(x+16*sg*-1, y+14) for x, y in P]), NO, op=.5) if e > .01 else '')+g(q, clip(poly(P), im)+fil(bordure, PA, 16*min(1, e*12)))
        return s
    if t < 55.4:                                                # 20 à 23
        s = salle20(t); k = douce(48.3, 49.95, t)*(1-douce(49.95, 50.8, t)); r_ = douce(53.5, 55.3, t); xw, yw = ruban_pos()
        z = zoom(lent(t)+.30*k, 5.2, r_); q = 1-1/(z) if r_ > 0 else 0; q = 1-(1-(z-1.09)/(5.2-1.09))*1/z*1.09 if r_ > 0 else 0
        cx, cy = mix(540, 300, k), mix(680, 640, k)
        return g(f'translate(540 {mix(680, 640, r_) if r_ > 0 else 680:.1f}) scale({z:.4f}) translate({-mix(cx, xw, q):.2f} {-mix(cy, yw, q):.2f})', s)
    if t < 58.25:                                               # 24 : même ruban, même place ; on recule, on est tout en bas
        k = douce(55.4, 56.5, t); z = zoom(5.2*(FO20/8.2*1.76/400)/.92, 1, k); xr, yr = 540+.92*.9*74, 1110-.92*150; q = (1-k)
        d_ = salle101(t)+g('translate(540 %d)' % CY, cage(t)) if t > 57.3 else ''
        e = rampe(57.3, 58.2, t); s = couloir101(t, d_)+escorte(t, 540-150*e, 1110+190*e, .92*mix(1, 1.25, e), 700*e*e+520*(1-sort(55.5, 56.5, t)))
        f = (z-1)/(5.2*(FO20/8.2*1.76/400)/.92-1); f = 1-(1-f)/z; return g(f'translate(540 {mix(680, 640, f):.1f}) scale({z:.4f}) translate({-mix(540, xr, f):.2f} {-mix(680, yr, f):.2f})', s)
    if t < 65.05:                                               # 25 à 27
        k = douce(61.2, 62.6, t); z = zoom(1+.03*_f(58.25, 61.2, t), 4.4, k); f = (z-1)/3.4; f = 1-(1-f)/z; d = _f(60.85, 61.65, t)
        s = salle101(t)+g(f'translate(540 {CY})', cage(t, d)); s = g(f'translate(540 {mix(680, 700, f):.1f}) scale({z:.4f}) translate(-540 {-mix(680, CY, f):.2f})', s)
        w = rampe(60.9, 62.0, t); s += g(f'translate({390-560*w:.0f} {1300+900*w:.0f}) scale({1.15*(1+1.6*w):.3f})', marche(t if t < 58.5 else 58.5, ruban=t, v=1.8 if t < 58.5 else 0.)) if w < 1 else ''
        if t > 62.3: s += offrande(t)
        n = rampe(64.55, 65.05, t); return s
    raise SystemExit
FO20 = 1270
def ruban_pos():
    X, Y = PI.V3(-2.0, 0, 8.2); k = FO20/8.2*1.76/400; return X+k*.9*74, Y-k*150
def lent(t): return 1+.09*_f(44.42, 53.5, t)
def salle20(t):
    b = sort(47.15, 47.8, t); d = _f(47.70, 48.25, t)*1.0; m = 6.6*(1-sort(45.35, 47.0, t)); fo = rampe(49.95, 50.2, t)*(1-rampe(52.0, 52.8, t))
    w = _f(50.5, 51.0, t)*(1-_f(51.9, 52.6, t)); x = .55*S(3.4*(t-50.5))*w+.03*S(1.5*t); du = rampe(50.75, 51.25, t)*(1-rampe(52.2, 52.9, t))
    return PI.plan20(t, b, d if t < 49 else 1, m, x, du, fo, rampe(52.3, 53.9, t)**1.5)
def offrande(t):
    """Le ruban de Julia se tend vers la cage, passe entre les barreaux, disparaît."""
    a, b = sort(62.65, 63.55, t), rampe(63.85, 64.85, t)**1.6; L_ = 1050; P = []
    for i in range(41):
        u = i/40; q = a*u+(1.0*b); v = min(1, q)                                # de 0 (bas de l'image) à 1 (derrière les barreaux)
        if q > 1.02: break
        P.append((540+60*S(3.1*v+.4)*(1-v)+mix(30, 5, v)*S(6*t-7*v)*(1-v*.6), mix(1440, 690, v)))
    if len(P) < 3 or b >= 1: return ''
    H, B_ = [], []
    for i, (x, y) in enumerate(P):
        w = mix(84, 34, (1440-y)/750); H.append((x-w, y)); B_.append((x+w, y+6))
    s = p(poly([(x+18, y+16) for x, y in H+B_[::-1]]), '#05080b', op=.5)+p(poly(H+B_[::-1]), VE)+p(poly([(x*.62+X*.38, y) for (x, y), (X, _) in zip(H, B_)]+[(x, y) for x, y in H[::-1]]), '#f0644a')
    return s+''.join(p(cadre(-10, 735+dy, 1110, h), c) for dy, h, c in ((-44, 88, '#0a1f23'), (-24, 48, TU), (-24, 9, TC)))          # il passe derrière la traverse


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(dessin, OUT, 38.4, 65.05, motifs=MOT, instants=A or None)
