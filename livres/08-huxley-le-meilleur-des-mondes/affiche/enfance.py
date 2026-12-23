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
    P0 = depart_petale(); x = mix(P0[0], oreiller(t)[0], q)+120*S(q*7.2)*(1-q); y = mix(P0[1], oreiller(t)[1], q**.9); return mets(x, y, mix(.32, .60, q), petale(1, 6.6*PI*(1-q) if q < 1 else 0), 30*S(q*7)*(1-q)-8*q)


# ------------------------------------------------------------ 12 · le dortoir
Z12, X12 = 3.0, 1.92
def cam12(t): return Cam((0, 2.75, .11*(t-24.3)), 0, 0, f=1000, cy=560)
def oreiller(t): return cam12(t).pt((X12-.42, .84, Z12+1.66))
def dortoir(t):
    """La même nef que les berceaux, la nuit : deux rangs de lits à perte de vue ; au fond, une rosace bat avec la voix."""
    v = voix(t); cam = cam12(t); z0 = cam.o[2]; id_ = lambda a, b: a; ZR = 30.; s = fond(NN)+cam.cote(-9, 9, 0, 34, ZR, '#101a33'); X, Y = cam.pt((0, 6.0, ZR)); R = 2150/(ZR-z0)
    s += p(poly(cam.pol(lancette(3.4, 5.6, ZR-.02, 0))), NN)+tr(poly(cam.pol(lancette(3.25, 5.6, ZR-.03, 0))), BL, 3)
    for k in range(3): q = (t*.55+k/3) % 1; s += el(X, Y, R*(1+2.4*q), R*(1+2.4*q), 'none', VE, 5*(1-q)+1, (1-q)*(.25+.6*v))          # la voix
    s += el(X, Y, R*1.12, R*1.12, VF)+el(X, Y, R, R, teinte(BL, PC, .35+.6*v))+tr(''.join(f'M{X:.1f} {Y:.1f}L{X+R*C(i*PI/4):.1f} {Y+R*S(i*PI/4):.1f}' for i in range(8)), NN, 3)+el(X, Y, R*.52, R*.52, 'none', NN, 3)+el(X, Y, R*.2, R*.2, NN)
    s += cam.plat(-6, 6, 0, z0, ZR, NN)+noir(dalles(cam, -1.0, 29, id_, 0, True), .50, BN)+cam.face([(-.8, .04, ZR), (.8, .04, ZR), (.5, .04, z0), (-.5, .04, z0)], VC, op=.10+.14*v)
    F = [(1.0+i*2.9, 'arc', i) for i in range(10)]+[(Z12+i*2.9, 'lit', i) for i in range(9)]
    for z, q, i in sorted(F, reverse=True):
        d = z-z0
        if d < .5: continue
        if q == 'arc': s += travee(cam, z, id_); continue
        om = min(.62, .10+.07*i); c = lambda a: teinte(a, NN, om); on = max(.22, (.35+.65*v)*(1-.08*i))*rampe(24.5+i*.06, 24.9+i*.06, t); Z1 = z+2.05
        # le lit est dans le sens de l'allée, les pieds vers nous, la tête au fond : on voit le visage à l'endroit
        for sg in (1, -1):
            x0, x1, xm = sg*X12-.72, sg*X12+.72, sg*X12; K = 1000/(Z1-.42-z0); k0 = 1000/max(.3, z-z0); so = .018*S(t*2.1+i*1.3+sg)
            V = lambda x, y0, y1, zz, col, w: tr('M%.1f %.1fL%.1f %.1f' % (*cam.pt((x, y0, zz)), *cam.pt((x, y1, zz))), col, max(1.3, w))
            s += cam.plat(x0-.08, x1+.08, .03, z-.05, Z1+.1, NN)                                                                       # son ombre au sol
            for k in range(7): s += V(x0+k*(x1-x0)/6, .3, 1.42, Z1, c(BL), .03*K)                                                    # la tête de lit
            s += p(poly([cam.pt((x0-.04, 1.40, Z1)), cam.pt((x1+.04, 1.40, Z1)), cam.pt((x1+.04, 1.50, Z1)), cam.pt((x0-.04, 1.50, Z1))]), c(VE))
            s += cam.flanc(xm-sg*.72, .30, .62, z, Z1, c(PN))+cam.plat(x0, x1, .62, z, Z1, c(PA))                                       # le matelas
            Xo, Yo = cam.pt((xm, .86, Z1-.34)); s += el(Xo, Yo+.02*K, .74*K, .25*K, teinte(c(PA), VE, on), op=.9)+el(Xo, Yo+.02*K, .66*K, .205*K, teinte(c(PA), PC, on))      # la lueur, sous l'oreiller
            O_ = forme([(Xo-.52*K, Yo+.10*K), (Xo-.55*K, Yo-.10*K), (Xo-.46*K, Yo-.22*K), (Xo, Yo-.24*K), (Xo+.46*K, Yo-.22*K), (Xo+.55*K, Yo-.10*K), (Xo+.52*K, Yo+.10*K), (Xo, Yo+.13*K)]); s += p(O_, teinte(c(VC), PC, .2+.5*on))+clip(O_, el(Xo, Yo+.16*K, .7*K, .11*K, c(BC)))
            Xh, Yh = Xo, Yo-.03*K; s += el(Xh, Yh, .165*K, .175*K, c(PEAU))+p(forme([(Xh-.18*K, Yh+.0*K), (Xh-.175*K, Yh-.13*K), (Xh, Yh-.215*K), (Xh+.175*K, Yh-.13*K), (Xh+.18*K, Yh+.0*K), (Xh+.09*K, Yh-.055*K), (Xh, Yh-.035*K), (Xh-.09*K, Yh-.055*K)]), c(NO))
            if K > 70: s += tr(f'M{Xh-.095*K:.1f} {Yh+.03*K:.1f}q{.035*K:.1f} {.026*K:.1f} {.065*K:.1f} 0M{Xh+.03*K:.1f} {Yh+.03*K:.1f}q{.035*K:.1f} {.026*K:.1f} {.065*K:.1f} 0', c(NO), .014*K)
            # la couverture : elle monte des pieds jusqu'au menton, bombée au milieu
            za, zb = z+.02, Z1-.80; H = lambda x, zz, e=0: .66+e+(.24+so)*max(0, 1-((x-xm)/.62)**2)**.8*(.55+.45*(zz-za)/(zb-za)); xs = np.linspace(x0-.03, x1+.03, 15)
            arr = [cam.pt((x, H(x, zb), zb)) for x in xs]; av = [cam.pt((x, H(x, za), za)) for x in xs]
            s += p(poly(arr+av[::-1]), c(BL))+p(poly([cam.pt((x, H(x, zz), zz)) for x, zz in [(x, zb) for x in xs if x*sg >= xm*sg+.10]]+[cam.pt((x, H(x, za), za)) for x in xs[::-1] if x*sg >= xm*sg+.10]) , c('#1b4f92'))
            s += p(poly(av+[cam.pt((x1+.03, .24, za)), cam.pt((x0-.03, .24, za))]), c(BF))
            zr = zb-.26; s += p(poly(arr+[cam.pt((x, H(x, zr, .02), zr)) for x in xs[::-1]]), c(PC))+tr('M'+'L'.join('%.1f %.1f' % cam.pt((x, H(x, zr, .02), zr)) for x in xs), c(VC), max(1.4, .035*K))      # le revers du drap
            # le pied de lit, en fer
            for k in range(7): s += V(x0+k*(x1-x0)/6, .12, .86, z-.04, c(BL), .03*k0)
            s += cam.cote(x0-.04, x1+.04, .84, .93, z-.05, c(BC))+cam.cote(x0-.04, x0+.03, 0, .93, z-.05, c(BC))+cam.cote(x1-.03, x1+.04, 0, .93, z-.05, c(BC))
    return s+poussiere(t, 200, 880, 120, 1000, 18, BC, 4)


def enfance(t):
    if t < 21.03: return noir(jardin(t), 1-rampe(18.45, 18.9, t))
    if t < 22.3: return noir(sirene(t), rampe(22.05, 22.28, t))
    if t < 24.42: return noir(jardin(t), max(1-rampe(22.28, 22.6, t), rampe(24.0, 24.42, t)))+suivi(t)
    return noir(dortoir(t), 1-rampe(24.42, 24.85, t))+(suivi(t) if t < 24.95 else mets(*oreiller(t), .60, petale(1, 0), -8) if t < 27.6 else '')
