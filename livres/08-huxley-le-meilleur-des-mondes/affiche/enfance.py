"""Livre 8 · plans 9 à 12 : le livre-colline et la rose ; la sirène ; la nuit ; le dortoir."""
from commun import *
from affiche import _f
from scenes import jardin, sirene, cam8, porte8, depart_petale


# ------------------------------------------------------------ 11 · un livre seul ; la rose perd ses pétales
PET = 'M-46 6C-40 -34 -6 -52 30 -40C54 -30 56 0 36 20C12 40 -30 40 -46 6Z'
def petale(k, tour, c=(PC, PF)): a = C(tour); return g(f'scale({k:.3f} {k*math.copysign(max(.16, abs(a)), a):.3f})', p(PET, c[0] if a > 0 else c[1])+tr('M-34 8Q0 -14 36 -12', PF if a > 0 else PN, 4))
def suivi(t):
    """Le pétale que l'on suit, jusqu'à l'oreiller."""
    a, b = 23.15, 24.95; q = _f(a, b, t)
    if t < a: return ''
    P0 = depart_petale(); x = mix(P0[0], oreiller(t)[0], q)+120*S(q*7.2)*(1-q); y = mix(P0[1], oreiller(t)[1], q**.9); return mets(x, y, mix(.32, 1.12, q), petale(1, 6.6*PI*(1-q) if q < 1 else 0), 30*S(q*7)*(1-q)-8*q)


# ------------------------------------------------------------ 12 · le dortoir
def cam12(t): return Cam((0, 2.5, -.25+.13*(t-24.25)), 21, 0, f=1000, cy=600)
def oreiller(t): return cam12(t).pt((.72+.30, .78, 1.30))
def dortoir(t):
    u = t-24.25; av = .42*u; z0 = -av*.0; v = voix(t); cam = cam12(t); L = 3.1
    s = fond(NN)+cam.plat(-L-1, L+1, 0, .2, 40, NO)+cam.plat(-.5, .5, .004, .2, 40, BN)
    for sg in (-1, 1):
        s += cam.flanc(sg*L, 0, 6, .2, 40, BN if sg < 0 else '#0f2446')
        for i in range(12): z = 1.4+i*2.0; s += cam.flanc(sg*(L-.01), 1.6, 3.4, z, z+.9, NO)+cam.flanc(sg*(L-.02), 1.7, 3.3, z+.08, z+.82, BF)
    s += cam.cote(-L, L, 0, 6, 40, NN)
    for i in range(12, -1, -1):
        z = 1.55+i*2.0
        for sg in (1, -1):
            d = min(1, i/9); c = lambda a: teinte(a, NN, .42+.45*d); a, b = sorted((sg*.72, sg*(L-.1))); on = (.35+.65*v)*(1-.75*d); on = max(.25*(1-d), on)*rampe(24.5+i*.05, 24.9+i*.05, t)
            lu = lambda a_: teinte(a_, PC, on)
            # sommier, matelas, couverture ; la lueur est sous l'oreiller
            s += cam.cote(a, b, .12, .45, z-.42, c(VN))+cam.plat(a, b, .62, z-.42, z+.62, c(PA))+cam.cote(a, b, .45, .62, z-.42, c(PF))
            x1, x2 = (a+.72, b) if sg > 0 else (a, b-.72); xo = (a+.36) if sg > 0 else (b-.36); s += cam.plat(x1, x2, .66, z-.44, z+.64, c(BL))+cam.cote(x1, x2, .48, .66, z-.44, c(BF))+cam.plat(x1, x1+.14, .67, z-.44, z+.64, c(VC)) if sg > 0 else cam.plat(x1, x2, .66, z-.44, z+.64, c(BL))+cam.cote(x1, x2, .48, .66, z-.44, c(BF))+cam.plat(x2-.14, x2, .67, z-.44, z+.64, c(VC))
            E = lambda rx, rz, y, dx=0: [(xo+dx+rx*math.copysign(abs(C(q))**.6, C(q)), y, z+.08+rz*math.copysign(abs(S(q))**.6, S(q))) for q in np.linspace(0, 2*PI, 26, endpoint=False)]
            s += cam.face(E(.46, .56, .63), teinte(c(PA), VE, on*.9))+cam.face(E(.40, .49, .64), teinte(c(PA), VC, on))+cam.face(E(.33, .42, .66), lu(c(PF)))+cam.face(E(.315, .40, .74), teinte(c(BC), PC, .15+on*.6))
            tt = lambda rx, rz, dx, y: [(xo+sg*dx+rx*C(q), y, z+.06+rz*S(q)) for q in np.linspace(0, 2*PI, 22, endpoint=False)]
            s += cam.face(tt(.20, .19, .10, .80), c(PEAU))+cam.face(tt(.19, .20, -.02, .86), c(NO))+cam.face(tt(.05, .03, .12, .87), c(PEAUF))
    return s


def enfance(t):
    if t < 21.03: k = 1-rampe(18.45, 18.85, t); return noir(jardin(t), k)+(porte8(cam8(t)) if k > 0 else '')
    if t < 22.3: return noir(sirene(t), rampe(22.05, 22.28, t))
    if t < 24.42: return noir(jardin(t), max(1-rampe(22.28, 22.6, t), rampe(24.0, 24.42, t)))+suivi(t)
    return noir(dortoir(t), 1-rampe(24.42, 24.85, t))+(suivi(t) if t < 24.95 else mets(*oreiller(t), 1.12, petale(1, 0), -8) if t < 27.6 else '')
