"""Livre 10, cinquième version, animée · plans 15 à 35, et la boucle."""
from film1 import *
import film1 as F1


_ca = A2.cantal; A2.cantal = lambda t, *a: _ca(max(t, 34.79), *a)                  # on entre dans la grotte en plein jour
# ------------------------------------------------------------ 15 à 18 : la grotte. Il ne bouge pas ; les saisons, puis les odeurs passent
def neige(t): u = min(_f(34.4, 36.75, t)*3.0, 2.5); return .5-.5*C(2*PI*u*.8)
def sapins(n):
    s = ''; r = random.Random(4); c, l = teinte('#5c1a1e', '#7a2a28', n), teinte('#8a3230', CREME, n)
    for x in sorted([r.uniform(180, 900) for _ in range(34)], key=lambda x: abs(x-540)):
        h = r.uniform(26, 46)+abs(x-540)*.16; y = 790+abs(x-540)*.10+r.uniform(-14, 26)
        for j in range(4): w = h*(.12+.09*j); yy = y-h+h*.22*(j+1); s += pg((x, yy-h*.26), (x+w, yy+h*.06), (x-w, yy+h*.06), c=c)+pg((x, yy-h*.26), (x-w*.2, yy-h*.02), (x-w, yy+h*.06), c=l)
    return s
def flocons(t, n):
    r = random.Random(3); s = ''
    for i in range(110): x, y0, q, v = r.uniform(180, 900), r.uniform(0, 900), r.uniform(2, 6.5), r.uniform(90, 170); s += el(round(x+22*S(1.1*t+i), 1), round(180+(y0+v*(t-34)) % 820, 1), q, q, IVO, op=round(min(1, 1.2*n), 3))
    return s if n > .03 else ''
def grotte(t):
    d0, o0 = A2.dos, A2.odeurs17; A2.dos = lambda *a, **k: ''; A2.odeurs17 = lambda *a: ''; a = rampe(34.05, 34.6, t)
    try: s = A2.grotte_sur(t, a) if a < 1 else A2.grotte(t)
    finally: A2.dos, A2.odeurs17 = d0, o0
    m = rampe(34.05, 34.95, t); r = rampe(41.0, 41.95, t); z = zoom(1, 1.22, douce(36.5, 38.6, t))*zoom(1, 1/1.22, douce(40.6, 41.95, t)); n = neige(t); x = rampe(40.45, 41.3, t); L = m*(1-r)
    O = mix(A2.arc_fen(), A2.bouche(), m) if r <= 0 else mix(A2.bouche(), A2.rond80(), r)
    if L > .02: s += clip(f'M-20 -20H1100V{mix(872, 1024, m):.0f}H-20Z', pres(z, clip(poly(O), dep(0, 260*(1-L), sapins(n))+flocons(t, n*L)), 540, 600))
    if L > .02: s += groupe(F.sol_grotte(), L)
    h, y = mix(520, 470, m), mix(1060, 1062, m); om = 1-x
    if om > .02:
        s += ombre(540, 1040, 40, 350, ev=2.0, op=.88*om*rampe(34.4, 34.9, t)); yc = mix(872, 1100, rampe(34.3, 34.7, t)); q = lui(540, y, h, CREME if om >= 1 else None, t); s += clip(f'M-20 -20H1100V{yc:.0f}H-20Z', q) if yc < 1099 else q if om >= 1 else groupe(q, om)
    if t > 37: s += pres(z, A2.odeurs17(t, rampe(40.5, 41.3, t)), 540, 600)
    return s+(pous(60, (300, 300, 780, 1000), t, IVO) if L > .9 else '')


# ------------------------------------------------------------ 19 à 22 : les flacons, les champs, les fenêtres
_fi = A2.fille
def fille(x, y, h, coif, ch, ch2, t, i, *a, **k):
    e = h/138; v = 4*S(1.6*t+i*2); o = ombre(x, y-4, h*.10, h*.62, x+(x-540)*.42, 1.5, '#26090e', .62); s = _fi(x, y, h, coif, ch, ch2, t, i, *a, **k)
    pl = ''.join(p(forme([(x+q*.34*e, y-60*e), (x+(q+v*.3)*e, y-3*e, 1), (x+(q+4.5+v*.3)*e, y-3*e, 1)]), '#dba28f') for q in (-25, -15, -5, 5))
    for n, q in enumerate(range(-36, 40, 9)): u = 2.4*e*_al(77, n+i*9); pl += p(forme([(x+q*e-7*e, y+3*e), (x+q*e-6*e, y-4*e-u), (x+q*e-1*e, y-7*e-u), (x+q*e+5*e, y-5*e-u), (x+q*e+8*e, y+3*e)]), ('#7a2326', '#8a2b28')[n % 2])+el(x+q*e-2*e, y-3*e-u, 2.1*e, 1.8*e, CREME)+el(x+q*e+3.4*e, y-1.5*e, 1.8*e, 1.5*e, PEAU)
    return o+s+pl
A2.fille = fille
_ch = A2.champs
def champs(t):
    s = _ch(t); r = random.Random(3); o = 1-rampe(48.4, 49.2, t)
    if o > 0:
        for i in range(46): x, y, q, c = r.uniform(0, 1080), r.uniform(0, 1100), r.uniform(.5, 1.3), r.choice((IVO, PEAU, CV, CREME)); s += g(f'translate({(x+38*(t-45)+24*S(.9*t+i)) % 1140-30:.1f} {200+(y+46*(t-45)) % 1120:.1f}) rotate({60*t*(.5+q)+i*40:.0f}) scale({q:.2f})', p('M0 -9Q9 -6 7 3Q3 10 -4 7Q-9 0 0 -9Z', c, op=o))
    a = rampe(51.0, 51.9, t); 
    if a > 0: s += pg((450, 1172), (630, 1172), (760, 1400), (320, 1400), c='#e4604a', op=.34*a)+pg((500, 1172), (580, 1172), (630, 1400), (450, 1400), c='#f7a79c', op=.34*a)
    return s+(pous(60, (100, 100, 980, 1300), t, '#f0a586') if t > 49.4 else '')
A2.champs = champs
def flacons(t):
    s = A2.flacons(t); k = douce(42.0, 43.5, t); zi = douce(44.75, 46.55, t); z = zoom(A2.RF/(100*A2.KG), 1, k)*zoom(1, A2.ZF, zi); cy = A2.YF+60; oy = mix(mix(cy, 645, k), 640, zi); b = ''; a = 1-zi
    for x in (250, 540, 830): b += rai(540, -120, 70, 540+(x-540)*2.0, 1400, 170, RAI, .10*rampe(42.6, 43.6, t)*(1-rampe(44.8, 45.4, t)))
    return s+(b if t < 45.4 else '')


# ------------------------------------------------------------ 23 à 28 : la place, de la nuit de l'arrestation jusqu'au soir
def lance(x, y, a, sg, k=1.):
    """Une hallebarde tenue hors champ, à l'horizontale. (x, y) : la pointe ; sg : 1 elle vient de la gauche, -1 de la droite."""
    s = p('M0 0L-66 -14L-66 14Z', NN)+p('M0 0L-66 -14L-66 -6Z', PEAU)+R(-1400, -6, 1340, 12, NN)+R(-1400, -6, 1340, 3, '#c4705c')+p('M-78 -6Q-70 -58 -126 -54Q-112 -28 -116 -6Z', NN)+p('M-78 -6Q-70 -58 -126 -54Q-76 -52 -84 -6Z', '#c4705c')+p('M-84 6L-98 42L-112 6Z', NN)+R(-140, -9, 16, 18, '#a8493d'); return g(f'translate({x:.1f} {y:.1f}) scale({sg*k:.3f} {k:.3f}) rotate({a:.1f})', s)
LANCES = [(1, 150, 470, 9, .95, 0), (-1, 160, 500, 7, 1., 1), (1, 118, 590, 3, 1.1, 2), (-1, 122, 620, 2, 1.1, 3), (1, 128, 716, -4, 1.15, 4), (-1, 120, 745, -5, 1.15, 5), (1, 170, 400, 14, .85, 6), (-1, 178, 420, 13, .85, 7), (1, 150, 835, -9, 1.2, 8), (-1, 146, 860, -10, 1.2, 9)]
TON1, TON2 = TONS, ('#eb9a80', '#d97a62', '#b9553f', '#8a3230', BOR, '#3a0f14', '#240a0f', '#160609', '#160609')
CS5 = ['#3a0f14', '#4a1418', '#5c1a1e', '#7a2326', '#a53a2d']; NU5 = [NN]*5
RG = [(mix(905, 1400, u**1.35), mix(.30, 1.30, u**1.2), mix(.55, 0, u)) for u in [i/10 for i in range(11)]]
RA = [(mix(800, 1420, u**1.35), mix(.26, 1.5, u**1.2), mix(.6, 0, u)) for u in [i/11 for i in range(12)]]
def soir(t): return douce(65.7, 67.9, t)
def ciel23(t, x, y, r, L, cs):
    n = 5; s = R(-20, -20, 1120, 1440, teinte(teinte(NN, '#66191d', L), '#2a0b10', cs)); C5 = mc(mc(NU5, CB1, L), CS5, cs)
    return s+cercles(x, y, [(r*(1+.42*(n-i)), c) for i, c in enumerate(C5)])+(groupe(nuees(((230+6*(t-54), 170, 300, 20), (860-6*(t-54), 250, 260, 16)), teinte('#a53a2d', '#4a1418', cs)), L) if L > .02 else '')
def decor23(t, L, cs, dy=0, z=1.):
    q = lambda c: teinte(NN, c, .30+.70*L); D = lambda c: dep(0, dy, pres(z, c, 540, 862)); cols = mc(mc(CNU, CJ, L), CS, cs)
    return D((dep(0, 420*(1-rampe(0, .55, L)), grasse(852 if t < 59.5 else 790, teinte(teinte(NN, '#8f2d27', L), '#5c1a1e', cs), teinte(teinte(NN, '#7a2326', L), '#4a1016', cs))) if L > .02 else '')+cotes2(tuple(cols)))
def tranche(t):
    """23, 24 : le rond de la lanterne devient le soleil ; le mur s'efface, la place est derrière."""
    k = douce(53.75, 55.1, t); a = (1-douce(53.4, 54.0, t))*(1-.55*rampe(52.5, 53.1, t)); on = .82+.18*rampe(52.40, 52.62, t)*(1-.5*(rampe(52.62, 52.66, t)-rampe(52.70, 52.78, t))); v = douce(57.6, 58.9, t)
    x = 540+a*(95*S(2.5*(t-52.4)+2.2)+16*S(7.3*t)); y = mix(610, 600, k)+a*(38*S(3.1*(t-52.4)+1)); r = mix(372+5*S(6.1*t), 260, k); z = zoom(1.9, 1, k); s = ciel23(t, x, y, r, k, 0)
    if k < 1: s += el(x, y, r*1.42, r*1.42, '#7a2a28', op=.34*on*(1-k))+el(x, y, r*1.18, r*1.18, '#a8493d', op=.45*on*(1-k))
    mur = R(0, 0, 1080, 1360, teinte('#e3a592', IVO, k))
    if k < 1: mur += groupe(''.join(R(i*118+(59 if b % 2 else 0)-60, b*52, 110, 45, ('#eab8a6', '#dc9a86', '#e6af9c')[(i*3+b*5) % 3]) for b in range(27) for i in range(-1, 11)), 1-rampe(0, .7, k))
    soleil_ = groupe(clip(rond(x, y, r), mur+(el(x, y, r*.62, r*.62, IVO, op=.38*(1-k))+groupe(dos(514, 850, 560, '#c4705c', None, t), .55*(1-k)) if k < 1 else '')), on) if k < 1 else el(x, y, r, r, IVO)
    s += soleil_
    dy = 0; s += decor23(t, k, 0, dy, z)
    if k < 1: s += dep(0, 0, pv(560, lambda X, Z: min(1, .10+math.hypot((X-.15)/1.5, (Z-3.2)/2.8)*.8), z0=1.6, z1=4.4, y0=890, w=.36, tons=[teinte(NN, c, on*(1-.5*k)) for c in ('#e2866c', '#b9553f', '#8a3230', BOR, '#3a0f14', '#1c070b', '#12060a')]))
    if k > 0: s += dep(0, dy+560*(1-k), g('translate(540 860) scale(.66) translate(-540 -905)', ''.join(R(540+sg*q-13, 935, 26, 420, NUI) for sg in (-1, 1) for q in (110, 310))+R(160, 905, 760, 34, NUI)+R(160, 905, 760, 6, PEAU)))
    if k < 1:
        for i, (sg, gap, yy, an, e, n) in enumerate(LANCES): u = sort(52.55+.045*n, 53.05+.045*n, t); w = douce(53.55+.02*n, 54.3+.02*n, t); d = gap+900*(1-u)+1000*w+7*S(5*t+i*2); s += lance(540-sg*d, yy+3*S(4*t+i), an+.6*S(3*t+i), sg, e) if d < 700 else ''
    if k > 0: s += dep(0, dy+560*(1-k), gens(RG, t)+pg((524, 868), (556, 868), (640, 1400), (440, 1400), c=NN, op=.45*k))+''.join(rai(540+b*.5, 880+dy, 26, 540+b*2.1, 1400+dy, 90, RAI, .12*k) for b in (-300, -120, 120, 300))
    if v > 0:                                                                # on lève la tête au-dessus de lui : le soleil devient le rond vide autour de lui
        s += el(540, 620, 1350*v, 1350*v, teinte(IVO, CREME, v))+chapeaux_haut(t)
    if t > 55.5:
        P = spline([(556, 740), (600, 700), (570, 630), (640, 560), (610, 470), (690, 400), (650, 320)], 130); Q = A3.spirale(30, 300, .9, -.6, 130); a_ = rampe(55.7, 57.7, t)
        s += fum(pousse(mix(P, Q, douce(57.75, 58.7, t)) if v > 0 else P, 0, max(.02, a_)), np.linspace(3, 17+6*v, 130), t, gr=3, n=5, ep=1.8, a=6, op=1-rampe(58.5, 58.9, t)) if a_ > .02 and t < 58.9 else ''
    s += lui_vu(t, v, 862, 260*z, k)
    return s+(spirale(t) if t > 58.5 else '')+(pous(90, (150, 380, 930, 1100), t) if k > .5 and v < .5 else '')
def lui_vu(t, v, y, h, k=1.):
    """La même silhouette, de dos puis vue du dessus : elle se tasse, ses épaules restent."""
    if v <= 0: return lui(540, y, h, teinte(NN, '#f0a586', 1-k) if k < 1 else None, t)
    if v >= 1: return A3.lui_haut(540, 620, min(1.6, zh(t)))
    return tasse(t, v, y, h)
def tasse(t, v, y, h):
    q = mix(1, .16, v)
    if v < .87: return g(f'translate(540 {mix(y, 650, v):.1f}) scale({mix(1, .9, v):.3f} {q:.3f})', lui(0, 0, h, None, t))
    return g(f'translate(540 620) scale(1 {mix(1.7, 1, rampe(.87, 1, v)):.3f})', A3.lui_haut(0, 0, min(1.6, zh(t))))
def zh(t): return math.exp(cle(t, [(57.6, 2.4), (58.9, .62), (60.5, -.06), (61.7, 2.4)]))
def chapeaux_haut(t):
    z = zh(t); Rf = 90+900*rampe(58.7, 60.5, t); T = ''; O = ''
    for r, a, k, e, f in A3.RONDE:
        w = math.exp(-((r-Rf)/150)**2); a2 = a+.05*w; X, Y = 540+r*z*C(a2), 620+r*z*S(a2)
        if -60*z < X < 1080+60*z and -70*z < Y < 1360+70*z: O += p(f'M{X-30*z:.1f} {Y+4:.1f}L{X-10*z:.1f} {Y+52*z:.1f}H{X+34*z:.1f}L{X+34*z:.1f} {Y:.1f}Z', '#c98a7b', op=.55); T += mets(X, Y, z*(1+.10*w)*(1+.012*S(1.9*t+f)), A3.tete_haut(k, A3.ENCH[e]), math.degrees(a)+270+3*S(1.4*t+f))
    return O+T
def spirale(t):
    z = zh(t); return fum(pousse(A3.spirale(34*z, 760, 2.15, -.6), 0, max(.13, rampe(58.3, 60.5, t))), np.linspace(26, 92, 220), t, n=22, gr=5, tours=3.2, a=7, op=rampe(58.5, 58.95, t))
P26 = [(556, 830), (620, 790), (660, 690), (590, 590), (650, 470), (560, 350), (640, 220), (560, 80), (640, -80)]
P27 = [(430, 600), (500, 450), (560, 395), (620, 340), (690, 335), (760, 330), (880, 240), (980, 90), (1160, 40)]
def allee(t):
    """25 → 28 : la place redescend devant nous, la foule s'ouvre ; puis le parfum s'en va, et tous avec lui."""
    b = douce(60.55, 61.7, t); cs = soir(t); w = 1-b; sy = mix(mix(620, 520, b), 690, cs); n5 = 5
    s = ciel23(t, 540, mix(520, 690, cs), 250, 1, cs)
    sol_ = teinte(IVO, '#eb9a80', cs); s += el(540, mix(520, 690, cs), 250, 250, sol_)
    dy = 0; s += decor23(t, 1, cs, dy)
    o = rampe(63.2, 65.4, t); pa = douce(65.55, 67.3, t); L0, L1 = mix(.62, 1.0, o), .05; L0 = mix(L0, .72, cs)
    s += dep(0, dy, pv(600, lambda X, Z: min(1, max(0, (abs(X)/(L0+L1*Z)-.35)*1.2)), z0=1.7, z1=9.0, y0=760, joint=teinte('#2a0b10', '#1c070b', cs), tons=mc(TON1, TON2, cs)))
    g_ = lambda k, y: (44+52*o)+(y-770)*(.80+.25*o)+44*k+900*pa
    if pa < .98: s += dep(0, dy, gens(RA, t, g_, penche=rampe(63.4, 64.6, t)))
    y = mix(1010, 950, _f(61.5, 63.6, t)); h = 250*(y-600)/366; m = rampe(61.4, 61.8, t)*(1-rampe(63.2, 63.6, t))
    if b >= 1 or t > 61.7: y0, h0 = y, h
    d28 = cs; W0, W1, Lo = mix(24, 20, d28), mix(62, 360, d28**1.5), 440
    if b > .0: s += pg((540-W0, y-6), (540+W0, y-6), (540+W1, y-6+Lo), (540-W1, y-6+Lo), c=teinte('#26090e', '#1c070b', cs), op=.90*rampe(.4, 1, b))+rai(540, 770, 60, 540, 1400, 470, RAI, .10*b*(1-cs))
    v = 1-b
    fl = douce(63.4, 64.9, t); av = douce(64.6, 66.2, t); a = rampe(61.5, 63.2, t)
    if a > .02 and av < .99: P = mix(np.array(spline([(x, yy+(y-966)*max(0, 1-i/3)) for i, (x, yy) in enumerate(P26)], 170)), np.array(spline(P27, 170)), fl); s += fum(pousse(P, .985*av, max(a, .985*av+.01)), np.linspace(mix(10, 16, fl), mix(62, 100, fl), 170), t, gr=3, bouts=(.05, .05))
    lum = teinte(CREME, '#eb9a80', cs)
    if b < 1: s += el(540, 620-80*b, 1350*(1-b), 1350*(1-b), teinte(CREME, IVO, b))+chapeaux_haut(t)+(groupe(spirale(t), 1-rampe(.1, .5, b)))+tasse(t, v, y, h)
    else: s += lui(540, y, h, lum, t, marche=m, pw=PI*1.5*(t-61.4))
    return s+(pous(80, (180, 380, 900, 1100), t, teinte(PEAU, '#eb9a80', cs)) if b > .6 else '')


# ------------------------------------------------------------ 28 → 29 : il reste. Grasse rentre en terre, Paris en sort ; le soleil est devenu la lune
@lru_cache(2)
def _paris29(): return [(lointain(590, '#4a1418', '#8a3230', 11, .55), 0), (lointain(620, '#3f1016', '#c4705c', 5, .62), .04), (F.toits(640, .42, 3, '#5c1a1e', '#33101a', NUI, .10, 19), .10), (F.toits(676, .52, 5, '#4a1418', '#240a0f', NUI, .12, 16), .16), (notre_dame(540, 726, .98, '#8a3230', '#4a1016', ENC), .10), (F.toits(740, .66, 8, '#4a1016', '#1c070b', NUI, .12, 13, 118), .20), (F.toits(824, .86, 9, '#3f1016', '#1c070b', NN, .13, 11, 150), .26), (F.toits(940, 1.12, 12, '#33101a', '#160609', NN, .12, 9, 215), .32)]
def etal29():
    e = ''.join(R(x, 0, 9, 190, NN) for x in (0, 211))+''.join(p(f'M{i*24+4} -46H{i*24+28}L{i*24+30} 0A13 9 0 0 1 {i*24-2} 0Z', ('#d9b0a2', '#7a1620')[i % 2]) for i in range(9))+R(-6, 100, 232, 16, '#4a1016')+R(-6, 100, 232, 3, '#c4705c')+''.join(tr(f'M{30+i*32} 4V26', '#c4705c', 2) for i in range(6))
    return g('translate(214 1010) scale(1.05)', e+pg((20, 190), (210, 190), (190, 206), (0, 206), c=NN))
T29 = (CREME, PEAU, '#c4705c', '#8a3230', '#5c1a1e', '#3a0f14', '#240a0f', '#160609', '#160609')
def lune_ciel(t, k, x, y, r, halo):
    """k : 0 le soleil rouge, 1 la lune."""
    C28 = [(250*(1+.42*(5-i)), c) for i, c in enumerate(CS5)]; s = R(-20, -20, 1120, 1440, teinte('#2a0b10', '#1c070d', k)); H_ = halo
    s += cercles(x, y, [(mix(a, b, k), teinte(c, d, k)) for (a, c), (b, d) in zip(C28, H_)])+(groupe(A3.etoiles(t, 560, 80), k) if k > .02 else ''); cc = teinte('#eb9a80', CREME, k)
    q = A3.lune(x, y, r, cc, PEAU); return s+(q if k >= 1 else el(x, y, r, r, cc)+groupe(q, rampe(.4, 1, k)))
H29 = [(680, '#1c070d'), (560, '#240a0f'), (440, '#33101a'), (330, '#4a1418'), (240, '#6b1f22')]; H30 = [(560, '#1c070d'), (500, '#1c070d'), (430, '#240a0f'), (320, '#33101a'), (230, '#4a1418')]
def paris(t):
    n = douce(68.35, 69.75, t); u = douce(70.45, 71.6, t); x = 540; my = mix(mix(690, 330, n), 150, u); mr = mix(mix(250, 168, n), 118, u); s = lune_ciel(t, n, x, my, mr, mc_h(H29, H30, u))
    yh = mix(mix(760, 714, n), 872, u)
    if n < 1: s += clip(f'M-20 -20H1100V{yh+4:.0f}H-20Z', dep(0, 900*n, decor23(t, 1, 1)))
    if u < 1:
        for c, d in _paris29(): a = douce(d*.9, d*.9+.70, n) if n < 1 else 1; b = douce(d*.5, d*.5+.75, u); s += clip(f'M-20 -20H1100V{yh+(4 if d < .12 else 240):.0f}H-20Z', dep(0, 800*(1-a)+820*b, c))
    if u > 0: s += clip(f'M-20 -20H1100V{yh+2:.0f}H-20Z', dep(0, 620*(1-u), decor30()))
    hy = mix(mix(600, 560, n), 560, u); vA = lambda X, Z: min(1, max(0, (abs(X)/(.72+.05*Z)-.35)*1.2)); vB = lambda X, Z: min(1, max(0, abs(X)/(.40+.10*Z)-.35)); vC = lambda X, Z: min(1, math.hypot(X/2.3, (Z-3.1)/2.2)*.92)
    s += pv(hy, lambda X, Z: mix(mix(vA(X, Z), vB(X, Z), n), vC(X, Z), u), z0=1.6, z1=9.4, y0=yh, joint='#12050a', tons=mc(mc(TON2, T29, n), F.TF+('#160609',), u), w=.36)
    if n > 0 and u < 1:
        s += dep(0, 0, sym(dep(0, 1100*(1-n)+0, maison(150, 1130, 300, 470, '#240a0f', NUI, NN, 21, ((3, 1),), ca='#f0a586')+maison(-60, 1330, 330, 760, NUI, NN, NN, 22, ((4, 2),), ca='#f0a586')).replace('', '') if u <= 0 else dep(-520*u, 0, maison(150, 1130, 300, 470, '#240a0f', NUI, NN, 21, ((3, 1),), ca='#f0a586')+maison(-60, 1330, 330, 760, NUI, NN, NN, 22, ((4, 2),), ca='#f0a586'))))
        s += dep(-560*(1-n)-620*u, 0, etal29())
    # lui : il reste au milieu, et se remet en marche dans la rue
    w = MA.distance(t, 69.3, 71.2, 1, .5, .5); y = mix(mix(950, 1090, n), 1000, w); h = mix(mix(239, 222, n), 200, w); y, h = mix(y, 952, u), mix(h, 288, u); m = rampe(69.4, 69.8, t)*(1-rampe(70.7, 71.1, t))
    W1 = mix(mix(360, 60, n), 40, u); s += pg((540-20, y-6), (540+20, y-6), (540+W1, y+mix(434, 320, n)), (540-W1, y+mix(434, 320, n)), c='#1c070b', op=.90*(1-.8*u))
    if u < 1 or t < 71.6: s += lui(540, y, h, teinte(teinte('#eb9a80', CREME, n), '#f0a586', u), t, marche=m, pw=PI*1.7*(t-69.4))
    if u > 0: s += dep(0, 640*(1-u), avant30(t))
    return s+pous(50, (200, 400, 880, 1200), t, PEAU)
def mc_h(A, B, k): return [(mix(a, b, k), teinte(c, d, k)) for (a, c), (b, d) in zip(A, B)]


# ------------------------------------------------------------ 30 à 33 : le cimetière des Innocents. Un seul lieu, le feu au milieu
@lru_cache(3)
def decor30(plein=None): return lointain(320, '#33101a', '#8a3230', 5, .62)+p('M700 330V170L724 90L748 170V330Z', '#33101a')+F.charnier(1, plein)+clip('M480 876V640Q480 556 540 554Q600 556 600 640V876Z', R(470, 540, 140, 340, '#6b2422')+anneaux(540, 760, 130, '#a8493d', 3, .30, 1.3))
QUI = [  # personnage ; repères (temps, x, y, taille) ; instants des demi-tours
    (0, [(71, 300, 1130, .86), (73.8, 300, 1130, .86), (74.8, 330, 1110, .84), (76.3, 330, 1110, .84), (77.7, 415, 1040, .82), (78.6, 415, 1040, .82), (79.3, 334, 1010, .95)], 73.95),
    (1, [(71, 770, 1126, .84), (73.8, 770, 1126, .84), (74.8, 750, 1110, .84), (76.4, 750, 1110, .84), (77.8, 668, 1042, .82), (78.6, 668, 1042, .82), (79.3, 748, 1010, .95)], 74.1),
    (2, [(71, 186, 1170, .92), (73.8, 186, 1170, .92), (76.4, 196, 1160, .94), (77.8, 268, 1120, .98), (78.6, 268, 1120, .98), (79.35, 206, 1090, 1.22)], 74.25),
    (3, [(71, 894, 1172, .94), (73.8, 894, 1172, .94), (76.3, 884, 1160, .94), (77.7, 812, 1118, .98), (78.6, 812, 1118, .98), (79.35, 862, 1090, 1.22)], 74.05),
    (4, [(71, 60, 1330, 1.35), (73.7, 60, 1330, 1.35), (74.9, 84, 1240, 1.12), (76.4, 84, 1240, 1.12), (77.9, 128, 1262, 1.24), (78.6, 128, 1262, 1.24), (79.4, 50, 1200, 1.55)], 74.4),
    (0, [(71, 1024, 1340, 1.36), (73.7, 1024, 1340, 1.36), (74.9, 1000, 1240, 1.12), (76.3, 1000, 1240, 1.12), (77.8, 950, 1262, 1.24), (78.6, 950, 1262, 1.24), (79.4, 1056, 1200, 1.55)], 74.3),
    (1, [(71, 300, 1420, 1.35), (73.6, 300, 1420, 1.35), (74.7, 200, 1900, 1.5)], 99), (2, [(71, 778, 1424, 1.38), (73.6, 778, 1424, 1.38), (74.7, 880, 1900, 1.5)], 99)]
def _anneau():
    r = random.Random(5); L = []
    for ring, (rx, ry, n, e) in enumerate(((150, 60, 9, .62), (270, 130, 13, .80), (420, 230, 15, 1.05))):
        for i in range(n):
            a = 2*PI*(i+.5*(ring % 2))/n+r.uniform(-.09, .09); x, y = 540+rx*C(a), 870+ry*S(a)
            if ring > 1 and S(a) < -.55 or ring > 0 and S(a) > .4 and abs(C(a)) < .20+.12*ring: continue
            L.append((x, y+230*e*.78, (i*3+ring) % 5, e*r.uniform(.94, 1.06), -11*C(a), ring, r.uniform(0, .5)))
    return L
ANN = _anneau()
def qui(x, y, e, k, t, face, L=.95, arme=0., r=0., rim=None):
    """face : 0 de dos, 1 de face ; entre les deux, il se retourne."""
    q = A3.assassin(k, t, L, 1. if face > .5 else 0., arme if face > .5 else 0., NN, face <= .5); q = q.replace(teinte(NN, '#c4553f', L), rim) if rim else q; w = max(.16, abs(C(PI*face))); return g(f'translate({x:.1f} {y:.1f}) rotate({r:.2f}) scale({e*w:.4f} {e:.4f})', q)
def hommes(t, rd):
    s = []; f32 = rampe(76.7, 77.1, t)*(1-rampe(78.7, 79.05, t))
    for i, (k, K, td) in enumerate(QUI):
        x, y, e = (cle(t, [(q[0], q[j]) for q in K]) for j in (1, 2, 3)); x2, y2 = (cle(t+.08, [(q[0], q[j]) for q in K]) for j in (1, 2)); v = min(1, math.hypot(x2-x, y2-y)/6)
        fa = max(0, rampe(td, td+.40, t)-f32) if td < 90 else 0; ar = rampe(td+.5, td+1.2, t)*(1-rampe(76.5, 76.8, t))+rampe(79.0, 79.5, t)
        if y < 1800: s.append((y, qui(x, y-5*e*abs(S(5.5*t+i))*v, e, k, t, fa, .95, ar, 2.0*S(5.5*t+i)*v)))
    if 76.2 < t < 79.8:
        for i, (x, y, k, e, r, ring, d) in enumerate(ANN):
            sg = 1 if x > 540 else -1; a = douce(76.25+.55*d+.10*ring, 77.55+.5*d+.10*ring, t)*(1-douce(78.62+.3*d, 79.5+.25*d, t)); X = x+sg*(1-a)*(760-abs(x-540)*.5); m = 4*a*(1-a)
            if a > .02 and -120 < X < 1200: s.append((y, qui(X, y-6*e*abs(S(6*t+i))*m, e, k, t, 0, .95, 0, r*a+2*S(6*t+i)*m, ('#f3b79c', '#e2866c', '#c4553f')[ring])))
    fy = cle(t, [(71, 1120), (74, 1130), (76.4, 1130), (77.8, 1052), (78.6, 1052), (79.4, 985)]); fe = cle(t, [(71, 1.05), (76.4, 1.0), (79.4, .80)]); s.append((fy, feu2(540, fy, fe, t)))
    return ''.join(c for _, c in sorted(s, key=lambda q: q[0]))
def avant30(t): return croix30()+anneaux(540, 1080, 330, '#f0a586', 5, .09, .8)+hommes(max(t, 71), 0)
def croix30(): return F.croix_t(110, 930, .9)+F.croix_t(972, 940, .95)+F.croix_t(210, 890, .55)+F.croix_t(880, 892, .55)
def cimetiere(t):
    pr = cle(t, [(73.6, 1.0), (75.4, 1.10), (76.4, 1.10), (77.8, 1.0), (78.6, 1.0), (79.4, 1.12)]); dn = douce(76.4, 77.8, t)*(1-douce(78.6, 79.4, t)); m = douce(79.5, 80.55, t); dy = -150*dn; B = 1500*m
    ly = 880+(150-880)*pr; ml = mix(ly-0*dn, 590, m)-90*dn; mr = mix(118*pr, 440, m); s = lune_ciel(t, 1, 540, ml, mr, mc_h(H30, [(900, '#1c070d'), (800, '#1c070d'), (700, '#1c070d'), (600, '#240a0f'), (500, '#4a2c2f')], m))
    g31 = douce(74.0, 75.3, t)*(1-douce(76.3, 77.2, t)); De = lambda c: dep(0, dy+B*.62, pres(pr, c, 540, 880))
    s += De(decor30(teinte(NN, '#7a2a28', round(g31, 2)) if g31 > 0 else None))
    yh = 880-8*pr+dy
    if g31 > .01:
        o = ''.join(g(f'translate({x} {968+640*(1-g31)+6*S(7*t+x)}) rotate({r+1.2*S(2.1*t+x):.2f}) scale({e*(1+.02*S(9*t+x)):.3f})', A3.assassin(k, 1, 0, 0, a, '#1c070b', True)) for x, k, e, a, r in ((168, 1, 1.86, 1, -3), (912, 0, 1.92, 1, 3), (382, 2, 1.42, 0, -2), (712, 3, 1.46, 1, 2))); s += clip(f'M-20 -20H1100V{yh+4:.0f}H-20Z', groupe(o, .93))
    hy = mix(560, 420, dn); cz = mix(3.05, 2.35, dn); s += dep(0, B*.8, pv(hy, lambda X, Z: min(1, math.hypot(X/mix(2.3, 1.6, dn), (Z-cz)/mix(2.2, 1.5, dn))*.92), z0=1.5, z1=9, y0=yh, joint='#12050a', tons=F.TF+('#160609',), w=.36))
    T_ = lambda c: dep(0, B*.8, c); s += T_(dep(0, dy, croix30()) if pr <= 1.0001 or 1 else '')+T_(anneaux(540, 1080+dy*.8, 335, '#f0a586', 5, .09, .8))
    si = douce(77.0, 78.05, t)
    if t < 78.3:
        v, (vx, vy) = A3.verseur(t); G = lambda c: g(f'translate(540 {952+dy*.4+205*si:.1f}) scale(.60) translate(-540 -1050)', c); x = 0
        s += T_(clip('M-20 -200H1100V1034H-20Z' if si > 0 else 'M-20 -200H1100V1500H-20Z', G(groupe(A3.cascade(t, vx, vy), .9))+G(v)+G(groupe(A3.cascade_dev(t, vx, vy), .55))))
        a, b = rampe(74.3, 75.8, t), rampe(76.7, 77.8, t)
        if a > .02 and b < .98: s += fum(pousse(spline([(548, 700), (500, 640), (590, 560), (520, 460), (590, 350), (540, 220), (600, 80), (560, -60)], 130), b*.98, max(a, b*.98+.01)), np.linspace(16, 44, 130), t, gr=4)
    if 77.2 < t < 79.0: s += ''.join(fum(pousse(spline([(540, 850), (540+a*.5, 800-b*.4), (540+a*.8, 740-b), (540+a*1.4, 600-b*1.5)], 90), rampe(78.2+.05*i, 78.85, t)*.985, max(.03, rampe(77.2+.12*i, 78.1, t))), np.linspace(60, 18, 90), t, gr=i+3) for i, (a, b) in enumerate(((-190, 70), (-50, 170), (90, 150), (230, 60))))
    s += T_(hommes(t, 0))
    if t > 78.55:
        u = MA.distance(t, 78.55, 79.45, 1, .1, .6); X, Y = mix(668, 536, u), mix(1046, 1232, u); K = mix(.40, .56, u); an = -72-360*(1-u); s += T_(el(X+4, Y+100*K*.62, 92*K, 13*K, '#12060a', op=.8)+groupe(pg((X+40*K, Y+30*K), (X+190*K, Y+22*K), (X+470*K, Y+190*K), (X+150*K, Y+230*K), c='#e4604a', op=.42), rampe(79.2, 79.5, t))+g(f'translate({X:.1f} {Y:.1f}) rotate({an:.1f}) scale({K:.3f})', flacon(.10, t, '#5a1a1c', '#f0b9a4', CV, bouchon=False)))
    if m > 0: s += arbre(t, m)
    return s+(pous(80, (300, 500, 780, 1100), t, '#f0a586') if m < .3 else '')+(A3.phrase(t) if t > 80.2 else '')
def arbre(t, m):
    L = (([(1096, 1400), (1070, 900), (1030, 700), (1046, 520)], 24), ([(1034, 716), (960, 610), (900, 590), (858, 540)], 12), ([(1062, 860), (970, 800), (900, 796)], 11), ([(930, 600), (918, 540), (936, 490)], 7), ([(1040, 600), (1000, 500), (1004, 420)], 9), ([(960, 800), (930, 850)], 6), ([(880, 566), (846, 580)], 5), ([(1002, 470), (964, 430)], 5))
    return g(f'translate({420*(1-m):.1f} 0) rotate({.5*S(.9*t):.2f} 1096 1400)', ''.join(tr('M'+'L'.join(f'{a} {b}' for a, b in P), NN, w) for P, w in L))


# ------------------------------------------------------------ 34, 35 : la phrase dans la lune ; le flacon ; la lune redevient le soleil du plan 1
def fin(t):
    m = douce(84.0, 85.3, t); jo = douce(86.65, 87.8, t); s = ''
    y = mix(mix(590, 520, m), 622, jo); r = mix(mix(440, 290, m), 200, jo); HA = [(900, '#1c070d'), (800, '#1c070d'), (700, '#1c070d'), (600, '#240a0f'), (500, '#4a2c2f')]; HB = [(700, '#1c070d'), (620, '#240a0f'), (520, '#33101a'), (430, '#4a1418'), (360, '#6b1f22')]; H_ = mc_h(HA, HB, m); HC = [(200*(1+.42*(5-i)), c) for i, c in enumerate(CB1)]; H_ = mc_h(H_, HC, jo)
    s = R(-20, -20, 1120, 1440, teinte('#1c070d', '#66191d', jo))+cercles(540, y, H_)+(groupe(A3.etoiles(t, 900, 80), 1-jo) if jo < 1 else '')+(groupe(nuees(((240, 200, 300, 20), (860, 300, 270, 17), (700, 110, 240, 14)), '#a53a2d'), jo) if jo > 0 else ''); q = A3.lune(540, y, r, teinte(CREME, IVO, jo), PEAU); s += el(540, y, r, r, teinte(CREME, IVO, jo))+groupe(q, 1-rampe(0, .5, jo)) if jo > 0 else q
    if m < 1: s += dep(0, 1500*.62+700*m, pres(1.12, decor30(), 540, 880))+dep(620*m, 0, arbre(t, 1))
    d = 700*(1-m)+1000*jo
    if d < 900 and m > 0:
        a = rampe(85.2, 86.4, t); s += dep(0, d, lointain(960, '#33101a', '#6b1f22', 5, .55)+R(-20, 956, 1120, 900, '#240a0f')+pv(700, lambda X, Z: min(1, abs(X)/(.62+.02*Z)*.72+.10), h=1.2, z0=1.3, z1=4.1, w=.42, pas=.26, y0=962, joint='#12050a', tons=(PEAU, '#cf8d7b', '#a8584b', '#6b2a28', '#3f1016', '#240a0f', '#160609'), bas=1900))
        s += dep(0, d, pg((470, 1096), (610, 1096), (800, 1400), (280, 1400), c='#e4604a', op=.45*a)+pg((512, 1096), (568, 1096), (640, 1400), (440, 1400), c='#f7a79c', op=.65*a)+el(540, 1096, 150, 16, '#12060a', op=.8))
        g_ = rampe(85.0, 86.6, t); w = 1.5*S(2.2*t); yb = 716+44*g_
        s += dep(0, d, g('translate(540 945) scale(1.52)', flacon(.13, t, '#8a2b2c', '#f5d3c4', CV, bouchon=False))+dep(2, 17, '' if g_ <= .03 else p(f'M568 716Q578 712 584 720Q592 {yb-16:.1f} {592+w*.3:.1f} {yb:.1f}Q{590+w*.4:.1f} {yb+15*g_:.1f} {578+w*.4:.1f} {yb+15*g_:.1f}Q{566+w*.4:.1f} {yb+14*g_:.1f} 567 {yb:.1f}Q566 {yb-16:.1f} 572 722Z', '#ef8f86')+el(582+w*.4, yb+2, 3*g_, 5*g_, IVO)))
    if jo > 0: s += dep(0, 1500*(1-jo), F1.place(t-87.8, True))
    return s+(A3.phrase(t) if t < 84.4 else pous(60, (300, 600, 780, 1300), t, IVO))


def film2(t):
    if t < 41.95: return grotte(t)
    if t < 46.55: return flacons(t)
    if t < 52.4: return champs(t)
    if t < 60.55: return tranche(t) if t < 59.3 else tranche(t)
    if t < 68.35: return allee(t)
    if t < 71.6: return paris(t)
    if t < 84.0: return cimetiere(t)
    return fin(t)
