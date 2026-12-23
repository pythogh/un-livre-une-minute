"""Livre 8 · plan 16 (la réserve, l'ombre de John) et les comprimés du 25."""
from commun import *
from affiche import _f


# ------------------------------------------------------------ 16 · un garçon a grandi autrement. Il s'appelle John.
A16, B16, NOM = 33.41, 36.59, 35.29
def mesa(x0, x1, y0, y1, c, cl, om, seed=1):
    r = random.Random(seed); n = 9; T = [(x0+(x1-x0)*i/n, y0+r.uniform(-7, 7)) for i in range(n+1)]; d = 'M'+f'{x0-46:.0f} {y1:.0f}L'+'L'.join(f'{x:.0f} {y:.0f}' for x, y in T)+f'L{x1+52:.0f} {y1:.0f}Z'
    s = p(d, c); r = random.Random(seed+5); y = y0+12
    m = ''.join(p(f'M{x:.0f} {y0-10:.0f}L{x+r.uniform(10, 24):.0f} {y0-10:.0f}L{x+r.uniform(14, 34):.0f} {y1:.0f}H{x-r.uniform(4, 14):.0f}Z', om) for x in np.arange(x0-20, x1+30, 46))
    return s+clip(d, m+p(f'M{x0-60:.0f} {y0+(y1-y0)*.52:.0f}Q{(x0+x1)/2:.0f} {y0+(y1-y0)*.44:.0f} {x1+60:.0f} {y0+(y1-y0)*.52:.0f}V{y0+(y1-y0)*.60:.0f}Q{(x0+x1)/2:.0f} {y0+(y1-y0)*.52:.0f} {x0-60:.0f} {y0+(y1-y0)*.60:.0f}Z', cl))


def reserve(t):
    u = t-A16; k = _f(A16, B16, t); bas = douce(A16-.2, B16+.1, t); sx, sy = 640, mix(300, 398, bas); hor = 486; z = 1+.05*k
    ciel, ciel2 = teinte(BL, BF, bas), teinte(BC, BL, bas)
    s = fond(ciel)+p(f'M-10 {hor}V330C200 280 420 316 640 268S980 250 1100 214V{hor}Z', ciel2)
    s += el(sx, sy, 236, 236, teinte(BC, '#5b8dbd', bas), op=1)+el(sx, sy, 172, 172, PC)
    for i, (x, y, l) in enumerate(((170, 150, 210), (880, 96, 170), (420, 214, 120))): X = x+14*u; s += p(f'M{X-l} {y}C{X-l*.4:.0f} {y-26} {X+l*.2:.0f} {y-2} {X+l*.5:.0f} {y-14}S{X+l:.0f} {y-6} {X+l*1.1:.0f} {y+2}C{X+l*.4:.0f} {y+12} {X-l*.4:.0f} {y+10} {X-l} {y}Z', VC)
    # falaises, et le village sur l'une d'elles
    s += mesa(-60, 236, 330, hor+16, VF, VE, VN, 3)+mesa(884, 1130, 366, hor+16, VF, VE, VN, 4)
    v = ''
    for x, w, h in ((22, 74, 34), (84, 60, 58), (132, 66, 30), (100, 40, 82)): v += rect(x, 334-h, w, h+4, PF)+rect(x, 334-h, 13, h+4, PC)+rect(x+w*.5, 334-h+12, 9, 13, NO)
    s += v+tr('M196 332L184 292M208 332L196 292M194 322L204 320M190 308L201 306', NO, 4)
    s += mesa(300, 420, 430, hor+12, VN, VF, NO, 8)
    # le sable, et ses vagues
    s += rect(-10, hor, 1100, 900, PA)+p(f'M-10 {hor}H1100V{hor+34}Q800 {hor+58} 540 {hor+40}T-10 {hor+62}Z', PC)
    for i, (y, a, c) in enumerate(((620, 20, PF), (760, 30, PF), (930, 42, PF), (1150, 60, PF))): s += p(f'M-10 {y}C240 {y-a} 420 {y+a*.7:.0f} 640 {y-a*.2:.0f}S980 {y-a:.0f} 1100 {y-a*.4:.0f}V{y+a*.5:.0f}C960 {y-a*.3:.0f} 800 {y+a*.4:.0f} 640 {y+a*.5:.0f}S240 {y+a*.1:.0f} -10 {y+a*.6:.0f}Z', c)
    # la clôture qu'on vient de franchir, au loin
    P = [(x, hor+20+abs(x-540)*.10) for x in range(-20, 1120, 95)]
    # le rocher, puis lui, minuscule contre le soleil ; son ombre vient jusqu'à nous
    fx, fy = 640, 548; h = rampe(NOM-.35, NOM+.75, t); vent = 7*S(t*6.1)+5*S(t*9.7+1)
    L = mix(250, 700, bas)*mix(.86, 1.06, h)
    def ombre(x, y):
        d = max(0, -y)/mix(306, 420, h); return fx-6-74*d*L/700+x*mix(.50, 1.62, d)*(L/700)**.55, fy+2+L*(d*.72+.28*d*d)
    J = lissage(john(h, vent*.5), 5); O = []
    for a, b in zip(J, J[1:]+J[:1]): O += [ombre(mix(a[0], b[0], j/3), mix(a[1], b[1], j/3)) for j in range(3)]
    s += p(poly(O), NO)
    for X, Y, K in ((fx+168, fy+40, 1.), (fx-250, fy+4, .55)):         # deux rochers, chacun avec son ombre
        s += mets(X, Y, K, p('M-92 -6L-120 74L-84 112L-10 96L64 116L70 60L96 0Z', NO)+p('M-100 4L-88 -34L-50 -78L-8 -70L30 -92L66 -40L104 -6L70 14L-20 10L-60 18Z', VN)+p('M-88 -34L-50 -78L-8 -70L30 -92L50 -64L6 -48L-40 -46Z', VE)+p('M50 -64L66 -40L104 -6L70 14L38 -14Z', VF)+tr('M6 -48L-4 6M38 -14L6 -48', NO, 5))
    s += mets(fx, fy+4, .40, john_fig(0, vent*1.2, NO, BC, t=t))
    for i, (x, y) in enumerate(P):
        if not 480 < x < 800: s += p(f'M{x-4} {y+10:.0f}L{x-3} {y-46:.0f}H{x+4}L{x+5} {y+10:.0f}Z', NO)
    for a, b in zip(P, P[1:]):
        if not (480 < a[0] < 800 or 480 < b[0] < 800): s += ''.join(tr(f'M{a[0]} {a[1]-q:.0f}Q{(a[0]+b[0])/2} {(a[1]+b[1])/2-q+5:.0f} {b[0]} {b[1]-q:.0f}', NO, 2.5) for q in (38, 20))
    s += traits(11, 0, 1080, 520, 1300, 60, PF, (30, 120), 3, 4)+rais([(-10, 1010), (340, 1130), (700, 1230), (1100, 1290), (1100, 1400), (-10, 1400)], NN, .42)
    s += p('M1100 -10H930L950 90L900 190L934 330L880 470L912 640L850 800L890 980L800 1130L840 1270L770 1400H1100Z', NN)+tr('M930 -10L950 90L900 190L934 330L880 470L912 640L850 800L890 980L800 1130L840 1270L770 1400', VF, 7)+tr('M1000 40L980 200L1010 360M960 420L980 600L940 760M960 900L920 1060L950 1220M1040 520L1020 720M1040 1000L1010 1180', BN, 5)
    # une plante sèche tout près, la poussière qui passe
    for j in range(9): a = -1.25+j*.3; l = 190+44*S(j*2.1); w = vent*.8+6*S(t*3+j); s += p(f'M{112+j*5} 1370Q{112+j*5+l*.4*S(a):.0f} {1370-l*.6:.0f} {118+l*S(a)+w:.0f} {1370-l*C(a)*1.25:.0f}Q{130+j*5+l*.45*S(a):.0f} {1370-l*.55:.0f} {134+j*5} 1370Z', (VN, VF, VN)[j % 3])
    r = random.Random(9)
    for i in range(34):
        y = r.uniform(520, 1330); e = (y-420)/420; x = (r.uniform(0, 1300)+t*r.uniform(200, 380)*e) % 1300-110; l = r.uniform(18, 46)*e; s += tr(f'M{x:.0f} {y+6*S(t*3+i):.0f}q{l/2:.0f} {-5*e:.0f} {l:.0f} 0', (PC, PF, PN)[i % 3], 2.2+2.4*e)
    return g(f'translate(540 560) scale({z:.4f}) translate(-540 -560)', s)


# ------------------------------------------------------------ 25 · chaque comprimé : instant du jet, dérive, tournoiement
A25 = 55.25
def _pluie():
    """Chaque comprimé : instant du jet, dérive, tournoiement, et la place de lampe qu'il rejoindra."""
    r = random.Random(12); out = []
    for i in range(150):
        t0 = A25+.02+1.35*(i/150)**.9; out.append(dict(t0=t0-.35, x=1.55+r.uniform(-.14, .2), vx=r.gauss(-.5, .62), vz=-r.uniform(.3, 1.75), v0=r.uniform(-1.4, .6), w=r.uniform(3, 9)*r.choice((-1, 1)), a=r.uniform(0, 6), b=r.uniform(-1, 1), k=None))
    return out
PLUIE = _pluie()
