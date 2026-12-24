"""Livre 10 · les raccords. La règle : ce qui passe d'un plan à l'autre (le bébé, le rond, lui, la lune) ne quitte jamais l'image et ne saute pas ; tout le reste change autour.
Les deux scènes sont calculées en entier, chacune avec sa caméra ; on ne fait que cacher et découvrir."""
from place import *
import paris as PR, suite10 as S10, nuit10 as N10
from affiche import _f
NUIT = "#1c070d"
def voile(D, y, r): return f'<path fill-rule="evenodd" fill="{NUIT}" fill-opacity="{D:.3f}" d="M-20 -20H1100V1420H-20Z{rond(540, y, r)}"/>' if D > .004 else ''      # la nuit tombe sur tout, sauf sur l'astre
def iris(x, y, r, s, bord=PEAU, op=.8): return clip(rond(x, y, r), s)+(el(x, y, r, r, 'none', bord, 14, op=op) if op > .02 else '')


# ------------------------------------------------------------ 6 → 7 : le bébé reste. Derrière lui, le porche de Notre-Dame devient le porche du cloître
def bebe67(t):
    PR.SANS[0] = 1
    try: a, b = PR.paris(t), PR.cloitre(t)
    finally: PR.SANS[0] = 0
    c5 = camera(t, [(7.9, -.9, 1.72, 600), (10.6, -.1, 1.55, 566), (12.75, 2.33, .43, 744), (15, 2.40, .42, 746)]); c7 = PR.cam7(max(t, 14.0))
    P5, P7 = (*c5(0, 0, PR.ZB)[:2], FOC*PR.MB/c5.d(PR.ZB)), (*c7(0, 0, PR.ZPA)[:2], FOC*(PR.ZPA/900)/c7.d(PR.ZPA)); k = douce(13.7, 14.8, t); x, y, z = (mix(u, v, k) for u, v in zip(P5, P7))
    q = douce(13.7, 14.65, t); T = PR.trou(c7, PR.ZW1, PR.DA, PR.HA)[0]; yb = T[0][1]; e = zoom(.22, 1, q); y0 = mix(722, yb, q); A_ = [(540+(u-540)*e, y0+(v-yb)*e) for u, v in T]; o = rampe(13.7, 13.85, t)
    d1, d2 = rampe(13.75, 14.3, t), 1-rampe(14.4, 14.95, t); ys = 745
    noir_ = lambda n: R(-20, -20, 1120, ys+20, NN, op=n)+R(-20, ys, 1120, 700, NN, op=min(n, .86))
    s = (a+noir_(d1)) if t < 14.35 else (b+noir_(d2))
    s += groupe(p(poly([(540+(u-540)*1.12, y0+(v-y0)*1.06) for u, v in A_]), '#4a1418'), o*d2)+groupe(clip(poly(A_), g(f'translate(540 {y0:.2f}) scale({e:.4f}) translate(-540 {-yb:.2f})', b)), o) if d2 > 0 else ''
    return s+g(f'translate({x:.2f} {y:.2f}) scale({z:.5f})', berceau(0, 0, 1, 1, t))


# ------------------------------------------------------------ 22 → 23 : le ventre du flacon devient le rond de la lanterne ; il est dedans
def flacon23(t):
    q = douce(52.0, 52.75, t); x1, y1, r1 = S10.rond23(t); r, x, y = zoom(138, r1, q), mix(540, x1, q), mix(1010, y1, q); e = r/r1; b = S10.arrestation(t)
    s = g(f'translate({x:.2f} {y:.2f}) scale({r/138:.4f}) translate(-540 -1010)', S10.champs(t))+R(-20, -20, 1120, 1440, NN, op=rampe(52.0, 52.45, t)) if t < 52.5 else b+R(-20, -20, 1120, 1440, NN, op=1-rampe(52.5, 52.95, t))
    v = 1-rampe(52.1, 52.6, t); return s+groupe(clip(rond(x, y, r), g(f'translate({x:.2f} {y:.2f}) scale({e:.4f}) translate({-x1:.2f} {-y1:.2f})', b)+R(-20, -20, 1120, 1440, CV, op=.85*v)), rampe(51.98, 52.12, t))


# ------------------------------------------------------------ 23 → 24 : lui et le rond ne bougent pas. La lanterne devient le soleil, et le jour se lève à partir de lui
def jour24(t):
    q = _f(54.0, 54.85, t); r = 120+980*q**1.6; c = S10.cam24(t); return S10.arrestation(t)+iris(540, 610, r, S10.goutte(t), CREME, (1-q)*rampe(240, 330, r))+clip('M-20 -20H1100V890H-20Z', lui(540, c(0, YE_+.02, ZE-.05)[1], 4.15*FOC/c.d(ZE-.05), '#f0a586', t))


# ------------------------------------------------------------ 24 → 25 : le soleil grandit jusqu'à tout couvrir ; on passe au-dessus de lui ; la foule arrive en cercles
def envol25(t):
    c = S10.cam24(t); d = c.d(ZE-.05); X, Y = c(0, YE_+.02, ZE-.05); h = 4.15*FOC/d; q = _f(57.6, 58.3, t); r = 100+1000*q**1.5; u = douce(57.95, 58.75, t)
    s = S10.goutte(t) if t < 58.32 else S10.ciel25(t, False)
    if t < 58.32: s += groupe(el(540, 614, r, r, teinte(IVO, CREME, q)), rampe(57.6, 57.7, t))
    return s+S10.lui_vole(t, u, Y, h, S10.vue25(t))
# ------------------------------------------------------------ 25 → 26 : le même chemin, à l'envers : la foule s'écarte, on redescend derrière lui, la lumière redevient le soleil
def retour26(t):
    c = S10.cam26(t); d = c.d(7.3); X, Y = c(0, 0, 7.3); h = 2.12*FOC/d; u = 1-douce(60.55, 61.25, t); q = _f(60.8, 61.55, t); r = 1000*(1-q)**1.3; S10.SEUL[0] = 1
    try: s = S10.ciel25(t, False) if t < 60.8 else S10.allee(t)+el(540, 520, r, r, teinte(CREME, IVO, q))
    finally: S10.SEUL[0] = 0
    return s+S10.lui_vole(t, u, Y, h, S10.vue25(t), CREME)


# ------------------------------------------------------------ 28 → 29 : l'astre reste ; le soleil couchant pâlit et devient la lune ; Grasse s'éteint, Paris s'allume
def astre(t):
    """La hauteur, le rayon, la part de lune."""
    return cle(t, [(67.4, 520), (69.7, 330), (71.9, 252), (79.6, 40)]), cle(t, [(65.4, 250), (67.6, 146), (72.0, 146), (78.8, 118)]), douce(67.6, 68.9, t)
def halo_(H, y, r):
    """Les anneaux du ciel, percés à la place de l'astre."""
    return ''.join(f'<path fill-rule="evenodd" fill="{q}" d="{rond(540, y, a)}{rond(540, y, b)}"/>' for (a, q), b in zip(H, [h[0] for h in H[1:]]+[r]))
def lune28(t, op=1.):
    y, r, k = astre(t); return groupe(el(540, y, r*1.13, r*1.13, teinte('#7a2326', '#4a2c2f', k))+el(540, y, r, r, teinte('#eb9a80', CREME, k))+groupe(A3.lune(540, y, r, CREME, PEAU), rampe(68.3, 69.0, t)), op)
def nuit2829(t):
    a = t < 68.72; D = rampe(67.75, 68.6, t) if a else 1-rampe(68.8, 69.6, t); S10.SEUL[0] = N10.SEUL[0] = 1
    try: s = S10.allee(t) if a else N10.rue29(t)
    finally: S10.SEUL[0] = N10.SEUL[0] = 0
    y, r, _ = astre(t); s += voile(D, y, r)+groupe(N10.etoiles_(t, y), D if a else 0)+groupe(halo_(N10.H29[2:], y, r), D*.8)+lune28(t, (1. if D > .004 else 0.) if a else D)
    c = S10.cam26(68.0); X, Y = c(0, 0, 9.1); H = 2.12*FOC/c.d(9.1); c2 = N10.cam29(t); Z = N10.lui29(t); _, Y2 = c2(0, 0, Z); H2 = N10.HL*FOC/c2.d(Z); q = douce(67.7, 69.5, t); yy, hh = mix(Y, Y2, q), mix(H, H2, q); w = hh*.15
    s += pg((540-w, yy), (540+w, yy), (540+w*2.4, 1420), (540-w*2.4, 1420), c='#12060a', op=.9*D)
    return s+g(f'translate(540 {yy:.2f}) scale({hh/276:.5f})', debout(1, teinte('#eb9a80', CREME, q), t)())


# ------------------------------------------------------------ 29 → 30 : il marche, la lune reste ; la rue s'éteint, un feu prend devant lui et montre où il est arrivé
def feu2930(t):
    a = t < 71.35; D = rampe(70.7, 71.25, t) if a else 1-rampe(71.4, 72.0, t); N10.SEUL[0] = 1
    try: s = N10.rue29(t) if a else N10.cimetiere(t)
    finally: N10.SEUL[0] = 0
    y, r, _ = astre(t); c = N10.cam29(t); Z = N10.lui29(t); X, Y = c(0, 0, Z); k = FOC*N10.HL/276/c.d(Z)
    s += voile(D, y, r)+groupe(N10.etoiles_(t, y), D)+groupe(halo_(N10.halo(t)[2:], y, r), D*.8)+lune28(t, D)+groupe(N10.sol2930(t), D)
    o = 1-rampe(71.5, 71.9, t); s += quad(c, [(-.08, 0, Z), (.08, 0, Z), (.16, 0, Z-1.9), (-.16, 0, Z-1.9)], '#1c070b', .85*(1-rampe(70.9, 71.4, t)))
    s += g(f'translate({X:.2f} {Y:.2f}) scale({k:.5f})', groupe(debout(1, CREME, t, marche=N10.pas29(t), pw=PI*2.0*(t-69.35))(), o) if o < 1 else debout(1, CREME, t, marche=N10.pas29(t), pw=PI*2.0*(t-69.35))())
    f = rampe(70.95, 71.7, t); zf = N10.ZFE+N10.DZ; xf, yf = c(0, 0, zf); kf = FOC*N10.ZFE/900/c.d(zf); return s+(g(f'translate({xf:.2f} {yf:.2f}) scale({kf*(.15+.85*f):.4f})', feu2(0, 0, 1, t)) if f > 0 else '')
