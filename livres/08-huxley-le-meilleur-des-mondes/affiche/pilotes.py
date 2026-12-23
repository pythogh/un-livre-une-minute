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


FX, FY = 540, 752
def enfant(t): return mets(FX, FY, .52, john_fig(0, (7*S(t*6.1)+5*S(t*9.7+1))*1.2, NO, BC, t=t))
def reserve(t):
    """Une gorge noire, le soleil juste au milieu, lui devant ; son ombre descend l'allée de sable jusqu'à nous."""
    u = t-A16; bas = douce(A16-.2, B16+.1, t); sy = mix(560, 610, bas); hor = 744; h = rampe(NOM-.35, NOM+.75, t); vent = 7*S(t*6.1)+5*S(t*9.7+1); s = fond(teinte(BL, BF, bas))
    s += p('M-10 -10H1100V250C800 170 420 330 -10 210Z', teinte(BF, BN, bas))+p(f'M-10 {hor}V470C260 420 560 520 1100 410V{hor}Z', teinte(BC, BL, bas))+traits(4, 200, 860, 40, 420, 20, teinte(BL, BF, bas), (60, 180), -3, 4)
    s += el(540, sy, 232, 232, teinte(VE, BC, bas))+el(540, sy, 172, 172, PC)
    for i, (x, y, l) in enumerate(((330, 330, 150), (760, 250, 170), (640, 470, 120))): X = x+10*u; s += p(f'M{X-l} {y}C{X-l*.4:.0f} {y-22} {X+l*.2:.0f} {y-2} {X+l*.5:.0f} {y-12}S{X+l:.0f} {y-6} {X+l*1.1:.0f} {y+2}C{X+l*.4:.0f} {y+10} {X-l*.4:.0f} {y+8} {X-l} {y}Z', VC)
    s += mesa(250, 420, 640, hor+10, VN, VF, BN, 8)+mesa(690, 860, 600, hor+10, VN, VF, BN, 4)+mesa(420, 500, 706, hor+10, BN, VN, NO, 2)
    # le sable, éclairé seulement au milieu
    s += rect(-10, hor, 1100, 700, NO)+p(f'M300 {hor}H800C840 900 1010 1160 1100 1400H-10C90 1160 250 900 300 {hor}Z', PF)+p(f'M392 {hor}H700C730 900 850 1160 930 1400H140C240 1160 370 900 392 {hor}Z', PA)
    for i, (y, w) in enumerate(((800, 210), (872, 290), (965, 370), (1085, 450), (1240, 540))): s += p(f'M{540-w} {y}Q{540-w*.4:.0f} {y-26} 540 {y}T{540+w} {y-6}Q{540+w*.4:.0f} {y+26} 540 {y+17}T{540-w} {y}Z', PF)
    s += traits(11, 200, 880, 780, 1360, 46, PN, (30, 120), 3, 4)
    L = mix(230, 560, bas)*mix(.86, 1.06, h)
    def ombre(x, y): d = max(0, -y)/mix(300, 420, h); return FX+x*mix(.52, 1.55, d)*(L/560)**.5, FY+L*(d*.72+.28*d*d)
    J = lissage(john(h, vent*.5), 5); O = []
    for a, b in zip(J, J[1:]+J[:1]): O += [ombre(mix(a[0], b[0], j/3), mix(a[1], b[1], j/3)) for j in range(3)]
    s += p(poly(O), NO)
    # les deux parois, tout près de nous ; un village sur un replat, une échelle
    g1 = [(-10, -10), (228, -10), (206, 90), (252, 180), (214, 300), (246, 430), (196, 520), (236, 640), (190, 760), (214, 880), (140, 1010), (150, 1150), (60, 1260), (40, 1400), (-10, 1400)]; d1 = [(1100, -10), (880, -10), (902, 120), (850, 230), (888, 360), (834, 470), (880, 600), (846, 720), (896, 850), (884, 980), (960, 1090), (952, 1220), (1030, 1400), (1100, 1400)]
    s += p(poly(g1), NN)+p(poly(d1), NN)+fil(g1[1:-1], VF, 7)+fil(d1[1:-1], VF, 7)+tr('M150 30L130 190L160 330L120 470L150 600M90 700L110 860L70 1000M950 60L970 230L940 380L980 540L950 700M1010 800L1000 960L1040 1100', BN, 5)+tr('M60 90L50 260M180 700L150 740M930 640L960 800', NO, 8)
    s += p('M-10 560H196L236 640L190 760H-10Z', NO)+tr('M-10 560H196L236 640', VF, 6)+''.join(rect(x, 560-e, w, e, BN)+rect(x+w-8, 560-e, 8, e, VF)+rect(x+w*.35, 560-e*.62, 13, 18, PF if i % 2 else NN) for i, (x, w, e) in enumerate(((0, 66, 92), (58, 60, 148), (112, 62, 74))))+tr('M170 720L156 560M196 716L182 556', NN, 7)+tr('M160 600H186M163 640H190M167 680H193', NN, 6)
    s += enfant(t); r = random.Random(9)
    for i in range(30): y = r.uniform(780, 1340); e = (y-600)/420; w_ = 200+(y-744)*.45; x = 540-w_+(r.uniform(0, 900)+t*r.uniform(110, 220)*e) % (2*w_); l = r.uniform(18, 46)*e; s += tr(f'M{x:.0f} {y+6*S(t*3+i):.0f}q{l/2:.0f} {-5*e:.0f} {l:.0f} 0', (PC, PF, PN)[i % 3], 2.2+2*e)
    return s


# ------------------------------------------------------------ 25 · chaque comprimé : instant du jet, dérive, tournoiement
A25 = 55.25
def _pluie():
    """Chaque comprimé : instant du jet, dérive, tournoiement, et la place de lampe qu'il rejoindra."""
    r = random.Random(12); out = []
    for i in range(150):
        t0 = A25+.02+1.35*(i/150)**.9; out.append(dict(t0=t0-.35, x=1.55+r.uniform(-.14, .2), vx=r.gauss(-.5, .62), vz=-r.uniform(.3, 1.75), v0=r.uniform(-1.4, .6), w=r.uniform(3, 9)*r.choice((-1, 1)), a=r.uniform(0, 6), b=r.uniform(-1, 1), k=None))
    return out
PLUIE = _pluie()
