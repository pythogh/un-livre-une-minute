"""Livre 8 · plans 9 à 12 : le livre-colline et la rose ; la sirène ; la nuit ; le dortoir."""
from commun import *
from affiche import _f
from scenes import jardin, sirene, depart_petale, travee, dalles, lancette


# ------------------------------------------------------------ 11 · un livre seul ; la rose perd ses pétales
PET = 'M-46 6C-40 -34 -6 -52 30 -40C54 -30 56 0 36 20C12 40 -30 40 -46 6Z'
def petale(k, tour, c=(PC, PF)): a = C(tour); return g(f'scale({k:.3f} {k*math.copysign(max(.16, abs(a)), a):.3f})', p(PET, c[0] if a > 0 else c[1])+tr('M-34 8Q0 -14 36 -12', PF if a > 0 else PN, 4))
def suivi(t):
    """Le pétale que l'on suit, jusqu'à l'oreiller."""
    a, b = 23.15, 24.95; q = _f(a, b, t)
    if t < a: return ''
    P0 = depart_petale(); x = mix(P0[0], oreiller(t)[0], q)+120*S(q*7.2)*(1-q); y = mix(P0[1], oreiller(t)[1], q**.9); return mets(x, y, mix(.32, .72, q), petale(1, 6.6*PI*(1-q) if q < 1 else 0), 30*S(q*7)*(1-q)-8*q)


# ------------------------------------------------------------ 12 · le dortoir
Z12, X12 = 3.25, 1.38
def cam12(t): return Cam((0, 2.25, .11*(t-24.3)), 0, 0, f=1000, cy=640)
def oreiller(t): return cam12(t).pt((X12-.37, .80, Z12-.16))
def dortoir(t):
    """La même nef que les berceaux, la nuit : deux rangs de lits à perte de vue ; au fond, une rosace bat avec la voix."""
    v = voix(t); cam = cam12(t); z0 = cam.o[2]; id_ = lambda a, b: a; ZR = 30.; s = fond(NN)+cam.cote(-9, 9, 0, 34, ZR, '#101a33'); X, Y = cam.pt((0, 6.0, ZR)); R = 2150/(ZR-z0)
    s += p(poly(cam.pol(lancette(3.4, 5.6, ZR-.02, 0))), NN)+tr(poly(cam.pol(lancette(3.25, 5.6, ZR-.03, 0))), BL, 3)
    for k in range(3): q = (t*.55+k/3) % 1; s += el(X, Y, R*(1+2.4*q), R*(1+2.4*q), 'none', VE, 5*(1-q)+1, (1-q)*(.25+.6*v))          # la voix
    s += el(X, Y, R*1.12, R*1.12, VF)+el(X, Y, R, R, teinte(BL, PC, .35+.6*v))+tr(''.join(f'M{X:.1f} {Y:.1f}L{X+R*C(i*PI/4):.1f} {Y+R*S(i*PI/4):.1f}' for i in range(8)), NN, 3)+el(X, Y, R*.52, R*.52, 'none', NN, 3)+el(X, Y, R*.2, R*.2, NN)
    s += cam.plat(-6, 6, 0, z0, ZR, NN)+noir(dalles(cam, -1.0, 29, id_, 0, True), .50, BN)+cam.face([(-.8, .04, ZR), (.8, .04, ZR), (.5, .04, z0), (-.5, .04, z0)], VC, op=.10+.14*v)
    F = [(1.0+i*2.9, 'arc', i) for i in range(10)]+[(Z12+i*2.05, 'lit', i) for i in range(13)]
    for z, q, i in sorted(F, reverse=True):
        d = z-z0
        if d < .5: continue
        if q == 'arc': s += travee(cam, z, id_); continue
        om = min(.62, .10+.05*i); c = lambda a: teinte(a, NN, om); on = max(.22, (.35+.65*v)*(1-.06*i))*rampe(24.5+i*.05, 24.9+i*.05, t); K = 1000/d
        for sg in (1, -1):
            a, b = sorted((sg*.92, sg*3.35)); xo = sg*X12; za, zb = z-.46, z+.52; T = lambda y, x0, x1, c_, e=0: cam.plat(*sorted((x0, x1)), y, za-e, zb, c_); Fr = lambda y0, y1, x0, x1, c_: cam.cote(*sorted((x0, x1)), y0, y1, za, c_)
            s += cam.plat(a-.05, b+.05, .005, za-.12, zb+.1, NN)+Fr(.10, .40, a, b, NN)+cam.flanc(sg*.92, .30, .62, za, zb, c(PN))+Fr(.32, .62, a, b, c(PF))+Fr(.24, .34, a, b, c(VN))+T(.62, a, b, c(PA))                     # sommier, matelas
            for x in (sg*.98, sg*3.2): s += cam.cote(x-.03, x+.03, 0, .26, za, c(BF))
            # la tête de lit en fer, côté allée
            s += ''.join(tr('M%.1f %.1fL%.1f %.1f' % (*cam.pt((sg*.90, .2, zz)), *cam.pt((sg*.90, 1.16, zz))), c(BL), max(1.4, .035*K)) for zz in np.linspace(za, zb, 5))+tr('M%.1f %.1fL%.1f %.1f' % (*cam.pt((sg*.90, 1.16, za)), *cam.pt((sg*.90, 1.16, zb))), c(BC), max(1.6, .05*K))
            # la couverture, bombée sur le corps, son revers
            xr = sg*1.92; P = lambda zz: [cam.pt((xr, .62, zz)), cam.pt((xr, .80, zz)), cam.pt((sg*2.2, .94, zz)), cam.pt((sg*2.7, .90, zz)), cam.pt((sg*3.3, .74, zz)), cam.pt((sg*3.3, .36, zz)), cam.pt((xr, .36, zz))]
            s += p(poly(P(zb)[:5]+P(za)[:5][::-1]), c(BL))+p(poly(P(za)), c(BF))+p(poly([cam.pt((xr, .36, za)), cam.pt((xr, .80, za)), cam.pt((xr+sg*.18, .87, za)), cam.pt((xr+sg*.18, .36, za))]), c(VC))+p(poly([cam.pt((xr, .80, za)), cam.pt((xr, .80, zb)), cam.pt((xr+sg*.18, .87, zb)), cam.pt((xr+sg*.18, .87, za))]), c(PC))
            # l'oreiller et la lueur qui sort de dessous
            X_, Y_ = cam.pt((xo, .70, z-.05)); s += el(X_, Y_+.03*K, .56*K, .17*K, teinte(c(PA), VE, on), op=.9)+el(X_, Y_+.02*K, .48*K, .135*K, teinte(c(PA), PC, on))
            O_ = forme([(X_-.40*K, Y_+.02*K), (X_-.42*K, Y_-.12*K), (X_-.30*K, Y_-.20*K), (X_, Y_-.215*K), (X_+.30*K, Y_-.20*K), (X_+.42*K, Y_-.12*K), (X_+.40*K, Y_+.02*K), (X_, Y_+.05*K)]); s += p(O_, teinte(c(VC), PC, .2+.5*on))+clip(O_, el(X_, Y_+.07*K, .5*K, .09*K, c(BC)))
            Xh, Yh = X_+sg*.03*K, Y_-.20*K; s += el(Xh, Yh, .150*K, .155*K, c(PEAU))+p(forme([(Xh-.165*K, Yh+.02*K), (Xh-.16*K, Yh-.11*K), (Xh, Yh-.185*K), (Xh+.16*K, Yh-.11*K), (Xh+.165*K, Yh+.02*K), (Xh+.08*K, Yh-.035*K), (Xh, Yh-.015*K), (Xh-.08*K, Yh-.035*K)]), c(NO))+(tr(f'M{Xh-.075*K:.1f} {Yh+.045*K:.1f}q{.03*K:.1f} {.022*K:.1f} {.055*K:.1f} 0M{Xh+.02*K:.1f} {Yh+.045*K:.1f}q{.03*K:.1f} {.022*K:.1f} {.055*K:.1f} 0', c(NO), .013*K) if K > 90 else '')
    return s+poussiere(t, 200, 880, 120, 1000, 18, BC, 4)


def enfance(t):
    if t < 21.03: return noir(jardin(t), 1-rampe(18.45, 18.9, t))
    if t < 22.3: return noir(sirene(t), rampe(22.05, 22.28, t))
    if t < 24.42: return noir(jardin(t), max(1-rampe(22.28, 22.6, t), rampe(24.0, 24.42, t)))+suivi(t)
    return noir(dortoir(t), 1-rampe(24.42, 24.85, t))+(suivi(t) if t < 24.95 else mets(*oreiller(t), .72, petale(1, 0), -8) if t < 27.6 else '')
