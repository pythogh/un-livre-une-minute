"""Livre 8 · plans 1 à 8 : les flacons, la vanne, le hall, les berceaux."""
from commun import *
from scenes import alignes, roue_soleil
F1 = 1000


# ------------------------------------------------------------ 1-2 · les flacons glissent, la vanne se ferme
def travelling(t):
    v, a = 2.9, 1.6; T = 2*(6.4-v*a)/v; u = min(max(0, t-a), T); return -6.4+v*min(t, a)+v*(u-u*u/(2*T))
def rang(t):
    cx = travelling(t); cam = Cam((cx, 1.5, 0), 0, 0, f=F1); s = fond(NN); tour = rampe(2.42, 2.95, t); lum = rampe(2.86, 3.14, t)
    s += cam.cote(-30, 30, 0, 6, 15, BN)+cam.plat(-30, 30, 0, 1, 15, NO)
    for x in np.arange(-20, 20, 2.6): s += cam.cote(x, x+.5, 0, 6, 14.6, NO)+cam.cote(x, x+.07, 0, 6, 14.5, BF)
    for z, pas, dec, base, L in ((11.5, 1.9, .3, .55, .30), (6.6, 1.95, .1, .45, .55), (3.25, 2.0, 0, .36, .86)):
        s += cam.plat(-30, 30, base, z-.35, z+.35, teinte(NO, VF, L*.7))+cam.cote(-30, 30, base-.16, base, z-.35, teinte(NN, VN, L))+cam.cote(-30, 30, base-.05, base, z-.36, teinte(NO, VE, L*.8))
        for i in range(-14, 15):
            x = i*pas+1+dec; X, Y = cam.pt((x, base, z)); k = F1*.0051/z
            if -160*k-20 < X < 1100+160*k: s += tr(f'M{X:.0f} {Y-480*k:.0f}V{Y-760*k:.0f}', NO, 22*k)+mets(X, Y, k, flacon(t, min(1, L*.86+lum*.5), .86, rampe(.55, 1.5, t) if (i, z) == (-2, 3.25) else (i % 2), 1, i, z < 9))
        yt = base+.0051*700; s += cam.cote(-30, 30, yt-.1, yt+.1, z-.05, teinte(NN, VN, L))+cam.cote(-30, 30, yt+.02, yt+.07, z-.06, teinte(NN, VE, L*.8))
    return s, cam, tour
def tuyau(cam):
    X, Y = cam.pt((0, 1.5, 1.95)); return p(f'M{X-44} -10H{X+44}V1380H{X-44}Z', NN)+p(f'M{X-34} -10H{X+22}V1380H{X-34}Z', BN)+p(f'M{X-28} -10H{X-14}V1380H{X-28}Z', BL)+''.join(rect(X-58, y, 116, 34, NN)+rect(X-50, y+5, 88, 12, BF) for y in (250, 1070))
def roue(cam, a): X, Y = cam.pt((0, 1.5, 1.9)); return mets(X, 680, 3.26, vanne(a))


# ------------------------------------------------------------ 4-7 · le hall : des étages de flacons
FOND = 30.
def camhall(t): return Cam((0, 1.7, mix(-1.2, 1, _f2(5.9, 7.3, t))+24.2*douce(7.0, 11.75, t)+.10*max(0, t-11.3)), 0, 0, f=1000)
def allume(d, t): return rampe(5.95+.045*d, 6.35+.045*d, t)                # les flacons s'allument de proche en proche
def hall(t, vide=False, porte=0.):
    cam = camhall(t); s = fond(NN); LARG, NIV = 2.25, 3.0; z0 = cam.o[2]
    s += cam.plat(-LARG, LARG, 0, z0, FOND+.6, NO)+cam.plat(-LARG+.12, LARG-.12, .003, z0, FOND+.6, '#17384a')+cam.plat(-.7, .7, .005, z0, FOND+.6, VN)+cam.plat(-.16, .16, .006, z0, FOND+.6, VF)+cam.cote(-LARG-3, LARG+3, 0, 24, FOND+.6, BN)
    for i in range(int(z0), 32): s += cam.plat(-LARG, LARG, .006, i, i+.05, NO)
    for i in range(8): s += cam.cote(-LARG-3, LARG+3, i*NIV-.1, i*NIV+.06, FOND+.55, BF)
    s += arche(cam, porte, t)
    B = []
    for sg in (-1, 1):
        s += cam.flanc(sg*(LARG+1.0), 0, 24, z0-1, FOND+.6, NO)
        for n in range(8):
            y = n*NIV; s += cam.plat(*sorted((sg*LARG, sg*(LARG+1.0))), y+.02, z0-1, FOND+.6, BN) if cam.o[1] > y else cam.plat(*sorted((sg*LARG, sg*(LARG+1.0))), y, z0-1, FOND+.6, NN)
            for i in range(17):
                z = .9+i*1.75
                if cam.z((sg*(LARG+.5), y+1.2, z)) > .75: B.append((cam.z((sg*(LARG+.5), y+1.2, z)), sg, n, i, y, z))
    for d, sg, n, i, y, z in sorted(B, reverse=True):
        X, Y = cam.pt((sg*(LARG+.52), y+.08, z)); X2, Y2 = cam.pt((sg*(LARG+.52), y+2.2, z)); kk = math.hypot(X2-X, Y2-Y)/2.12*.0047
        if not (-140*kk < X < 1080+140*kk and -40 < Y+20 and Y2 < 1400): continue
        dz = z-z0; tour = rampe(6.6, 3.6, dz) if t > 7 else 0; tour = 1-_f2(3.4, 6.4, dz) if t > 7.3 else 0
        s += mets(X, Y, kk, flacon(t, mix(.95, .25, min(1, d/24))*allume(d, t), .86, tour, 1, i*3+n, kk > .42), math.degrees(math.atan2(X2-X, Y-Y2)))
        s += cam.face([(sg*LARG, y+.1, z+.8), (sg*LARG, y+.1, z+.9), (sg*LARG, y+NIV-.1, z+.9), (sg*LARG, y+NIV-.1, z+.8)], VN)
    for sg in (-1, 1):
        for n in range(8): y = n*NIV; s += cam.flanc(sg*LARG, y-.12, y+.10, z0-1, FOND+.6, VF)+cam.flanc(sg*LARG, y+.04, y+.10, z0-1, FOND+.6, VE)
    return s+deux(cam, t, vide)
def _f2(a, b, t): return max(0., min(1., (t-a)/(b-a)))
def arche(cam, o, t):
    """La porte des berceaux, au fond ; o : la lumière qui en vient."""
    A = lambda w, h, z: [(w, 0, z)]+[(w*C(a), h+w*S(a), z) for a in np.linspace(0, PI, 18)]+[(-w, 0, z)]
    z = FOND+.5; return cam.face(A(1.5, 2.3, z), VF)+cam.face(A(1.34, 2.3, z-.02), VE)+cam.face(A(1.2, 2.3, z-.04), teinte(BN, PC, o))+cam.plat(-1.2, 1.2, .008, mix(z, z-7, o), z, teinte(VF, VC, o))
SOCLE = .42
def deux(cam, t, seule=False):
    """Les deux flacons, et la vanne entre eux ; ils se couchent en berceaux au 8."""
    z = FOND-2.4; c = rampe(15.95, 16.75, t); a = 90*rampe(13.55, 14.25, t); ba = rampe(14.35, 15.55, t); s = ''; k = cam.f*.0043/cam.z((0, 1, z))
    for sg in ((-1, 1) if not seule else ()):
        X, Y = cam.pt((sg*.62, SOCLE, z)); X0, Y0 = cam.pt((sg*.62, 0, z))
        s += p(f'M{X-112*k:.0f} {Y:.0f}H{X+112*k:.0f}L{X+126*k:.0f} {Y0:.0f}H{X-126*k:.0f}Z', VN)+p(f'M{X-112*k:.0f} {Y:.0f}H{X+112*k:.0f}V{Y+12*k:.0f}H{X-112*k:.0f}Z', VE)
    Yv = cam.pt((0, 1.2, z))[1]
    if c < 1: s += p(f'M{540-62*k-200*k*(1-c):.0f} {Yv-14*k:.0f}H{540+62*k+200*k*(1-c)*.99:.0f}V{Yv+14*k:.0f}H{540-62*k-200*k*(1-c):.0f}Z', BN) if c == 0 else ''
    for sg in (-1, 1):
        X, Y = cam.pt((sg*.62, SOCLE, z)); G = sg < 0
        if c <= 0:
            f = flacon(t, 1, .86 if G else mix(.86, .50, ba), 1, mix(1, 1.18, rampe(14.0, 14.6, t)) if G else mix(1, .56, ba), 1 if G else 2)
            if G: u = _f2(11.72, 13.2, t); f += ''.join(el(-30+j*13+9*S(u*8+j), mix(-70, -408, max(0, u-j*.1)), r_, r_, VC)+el(-33+j*13+9*S(u*8+j), mix(-73, -411, max(0, u-j*.1)), r_*.4, r_*.4, PC) for j, r_ in enumerate((15, 9, 6)) if .02 < u-j*.1 < .97)
            s += mets(X, Y, k, f)
    if c <= 0 or seule: s += mets(540, Yv, k*.62, vanne(a))
    return s


# ------------------------------------------------------------ 8 · les flacons se couchent, deviennent des berceaux et partent vers la lumière
_CA = contour(lissage([(-92, -96), (-92, -350), (-60, -430), (0, -446), (60, -430), (92, -350), (92, -96), (60, -34), (0, -26), (-60, -34)], 10), 90)
_BE = contour(lissage([(-120, -118), (-104, -196), (-60, -226), (0, -232), (60, -226), (104, -196), (120, -118), (104, -40), (0, -26), (-104, -40)], 10), 90)
def berceau(c, t, i=0, plein=.86, taille=1.18):
    """c : 0 flacon debout, 1 berceau vu de l'arrière."""
    d = poly(mix(_CA, _BE, c)); s = p(d, teinte(BL, BN, c)); y = mix(-196, -150, c)
    if c > .35: q = rampe(.35, .8, c); s += clip(d, dep(0, 26*(1-q), p(forme([(-92, -60), (-86, -150), (-50, -196), (50, -196), (86, -150), (92, -60)]), teinte(BL, PC, q))+dep(0, -120, g('scale(.46)', p(forme([(-24, 6), (-56, -16), (-70, -62), (-54, -112), (0, -132), (54, -112), (70, -62), (56, -16), (24, 6)]), teinte(BL, PEAU, q))+p(forme([(-68, -52), (-60, -112), (0, -136), (60, -112), (68, -52), (34, -34), (0, -44), (-34, -34)]), teinte(BL, NO, q))))+p('M-100 -104Q0 -134 100 -104V0H-100Z', teinte(BL, VE, q))+p('M-100 -104Q0 -134 100 -104L98 -86Q0 -114 -98 -86Z', teinte(BL, VC, q))))
    else:                                                      # l'air au-dessus du liquide, le bouchon et le socle s'effacent d'abord
        q = min(1, c/.28); yn = mix(-40, -430, plein)*(1-c); s += clip(d, rect(-140, -470, 280, max(1, 470+yn), teinte(VE, BL, q)))+(noir(p('M-58 -434Q0 -456 58 -434L48 -462H-48Z', VF)+rect(-30, -492, 60, 34, VN)+p('M-86 -52H86L100 0H-100Z', VF)+p('M20 -52H86L100 0H26Z', VN), q) if q < 1 else '')
        s += clip(d, dep(0, y, g(f'scale({(1-c)*taille:.3f} {(1-1.2*c)*taille:.3f})', etre(1, teinte(PC, BL, c/.35), teinte(PF, BL, c/.35)))))
    s += tr(d, BC, 7)
    if c > .5: q = rampe(.5, 1, c); s += p(poly([(-118, -78), (118, -78), (106, -10), (-106, -10)]), teinte(BN, VF, q))+p('M-118 -78H118L116 -62H-116Z', teinte(BN, VC, q))+p('M30 -62H116L106 -10H26Z', teinte(BN, VN, q))+rect(-14, -46, 28, 18, teinte(BN, PC, q))
    return s
def berceaux(t, av):
    """Deux files sur des tapis, qui avancent avec nous vers la porte."""
    z0 = av; cam = Cam((0, mix(1.7, 1.5, rampe(16.1, 17, t)), z0), 0, 0, f=1000); s = fond(NN); FP = 17.5; o = rampe(16.2, 17.2, t)
    s += cam.cote(-9, 9, 0, 60, FP+.6, BN)
    def A(w, h, z): return [(w, 0, z)]+[(w*C(a), h+w*S(a), z) for a in np.linspace(0, PI, 24)]+[(-w, 0, z)]
    s += cam.plat(-9, 9, 0, z0, FP+.6, NN)+cam.plat(-1.9, 1.9, .004, z0, FP+.6, teinte(NO, VN, o))+cam.plat(-1.05, 1.05, .006, z0, FP+.6, teinte(NO, VF, o))+cam.plat(-.5, .5, .008, z0, FP+.6, teinte(VN, VC, o))+''.join(cam.plat(-9, 9, .010, zz, zz+.04, NO) for zz in np.arange(0, FP, .9))
    for i in range(0, 22):
        z = i*1.9-3
        for sg in (-1, 1): s += cam.flanc(sg*3.3, 0, 60, z, z+.55, NO)+cam.cote(min(sg*3.3, sg*3.9), max(sg*3.3, sg*3.9), 0, 60, z, BN)+cam.cote(min(sg*3.3, sg*3.38), max(sg*3.3, sg*3.38), 0, 60, z-.01, teinte(BL, VE, o))
    return s, cam, FP, A, o
def plan8(t, dedans):
    """dedans : la pouponnière, vue par la porte."""
    av = 18.0-zoom(18.0, 1.6, _f2(16.55, 18.42, t)**1.25); s, cam, FP, A, o = berceaux(t, av); z = FP+.5
    s += cam.face(A(2.0, 2.6, z), VF)+cam.face(A(1.8, 2.6, z-.02), VE)
    q = cam.pol(A(1.6, 2.6, z-.04)); w = max(x for x, _ in q)-min(x for x, _ in q); X, Y = cam.pt((0, 1.7, z)); r_ = w/1080; k = r_/(1+r_**6)**(1/6); Y = mix(Y, 600, k**4)
    s += clip(poly(q), rect(-10, -10, 1100, 1400, PC)+(noir(g(f'translate(540 {Y:.1f}) scale({max(k, .001):.4f}) translate(-540 -600)', dedans), 1-rampe(17.0, 17.7, t), PC) if t > 17 else ''))
    c = rampe(15.95, 16.75, t); L = []; e_ = douce(15.95, 17.1, t); fondu = s; s = ''
    for i in range(7):
        for sg in (-1, 1): L.append((cam.o[2]+mix(1.935, 3.0, e_)+i*2.3, sg, i))
    for zz, sg, i in sorted(L, reverse=True):
        # ils avancent un peu plus vite que nous, puis passent la porte
        zz += 1.9*_f2(16.6, 18.4, t)**1.5*(1+i*.12)
        if zz > FP+.2 or (i and t < 16.15): continue
        X, Y = cam.pt((sg*mix(.62, .72, e_), .42, zz)); k = 1000*.0043/(zz-cam.o[2]); X0, Y0 = cam.pt((sg*mix(.62, .72, e_), 0, zz)); s += p(f'M{X-104*k:.0f} {Y:.0f}H{X+104*k:.0f}V{Y0:.0f}H{X-104*k:.0f}Z', VN)+p(f'M{X-104*k:.0f} {Y:.0f}H{X+104*k:.0f}V{Y+10*k:.0f}H{X-104*k:.0f}Z', VE)
        d_ = mets(X, Y, k, berceau(c, t, i, .86 if sg < 0 or i else .50, 1.18 if sg < 0 or i else .56)); s += d_ if not i else noir(d_, 1-rampe(16.15+.05*i, 16.5+.05*i, t))
    return fondu, s


def usine(t, dedans=None):
    if t < 3.62: s, cam, tour = rang(t); k = rampe(3.22, 3.6, t); return noir(s+tuyau(cam), k)+roue(cam, 60*tour)
    if t < 5.9: return alignes(t)+roue_soleil(t, mets(540, 680, 3.26, vanne(60)))
    if t < 15.95: return noir(hall(t), 1-rampe(5.9, 6.3, t))
    return _seuil(t, dedans)
def _seuil(t, dedans):
    """Le hall devient l'allée des berceaux : les murs s'éteignent, les deux flacons restent."""
    f, b = plan8(t, dedans); return (noir(hall(t, True), rampe(15.95, 16.17, t)) if t < 16.17 else noir(f, 1-rampe(16.17, 16.5, t)))+b
