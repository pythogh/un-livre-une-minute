"""Livre 8 · plans 1 à 8 : les flacons, la vanne, le hall, les berceaux."""
from commun import *
from scenes import alignes, cam8, porte8, cz, fige, dalles, travee, lancette, FP as FP8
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
            if -160*k-20 < X < 1100+160*k: s += tr(f'M{X:.0f} {Y-480*k:.0f}V{Y-760*k:.0f}', NO, 22*k)+mets(X, Y, k, flacon(t, min(1, L*.86+lum*.5), .86, rampe(.25, 1.95, t) if (i, z) == (-2, 3.25) else (i % 2), 1, i, z < 9))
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
        dz = z-z0; tour = rampe(6.6, 3.6, dz) if t > 7 else 0; tour = 1-rampe(3.2, 7.4, dz) if t > 7.3 else 0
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
    if not seule: s += mets(540, Yv, k*.62, vanne(a))
    return s


# ------------------------------------------------------------ 8 · les flacons se couchent, deviennent des berceaux et partent vers la lumière
_CA = contour(lissage([(-92, -96), (-92, -350), (-60, -430), (0, -446), (60, -430), (92, -350), (92, -96), (60, -34), (0, -26), (-60, -34)], 10), 90)
_BE = contour(lissage([(-120, -118), (-104, -196), (-60, -226), (0, -232), (60, -226), (104, -196), (120, -118), (104, -40), (0, -26), (-104, -40)], 10), 90)
def pleine(t, G):
    """Le flacon s'opacifie, sans bouger : après, il peut changer de forme."""
    q = rampe(15.95, 16.22, t); f = flacon(t, 1, .86 if G else .50, 1, 1.18 if G else .56, 1 if G else 2); i = f.index('<path d="M-58 -434'); return noir(f[:i], q, BL)+noir(f[i:], q, NN)+tr(CAPS, BC, 6+q)
_BAC = [(-114, -80), (114, -80), (104, 4), (-104, 4)]
def coque(F, X, Y, k, X2, Y2, k2, c, ton, cotes, n=0):
    """L'épaisseur d'une forme : F vue de près et la même plus loin, réunies ; n : des arceaux entre les deux."""
    from shapely.geometry import MultiPoint
    A = [(X+x*k, Y+y*k) for x, y in F]; B = [(X2+x*k2, Y2+y*k2) for x, y in F]; s = p(poly(list(MultiPoint(A+B).convex_hull.exterior.coords)), ton)
    for q in range(n, 0, -1): u = q/(n+1); s += tr(poly([(mix(a[0], b[0], u), mix(a[1], b[1], u)) for a, b in zip(A, B)]), cotes, max(1.2, 5*mix(k, k2, u)))
    return s
def nacelle(cam, x, zz, c, t, i, ob=0., fond_=None):
    """Un berceau : une capote à arceaux, un bac en bois peint, un pied ; de l'épaisseur, une seule lumière, celle du fond."""
    X, Y = cam.pt((x, .42, zz)); k = 1000*.0043/(zz-cam.o[2]); X0, Y0 = cam.pt((x, 0, zz)); P = .95*rampe(.35, 1, c); zd = fond_ or zz+P; X2, Y2 = cam.pt((x, .42, zd)); k2 = 1000*.0043/(zd-cam.o[2]); X3, Y3 = cam.pt((x, 0, zd)); d = [tuple(q) for q in mix(_CA, _BE, c)][::4]; s = el((X0+X3)/2, (Y0+Y3)/2+4*k, 150*k, 20*k, NN, op=.45*c)
    if P > 0:                                                    # le pied et le bac, en profondeur
        s += coque([(-84, 0), (84, 0), (84, 98), (-84, 98)], X, Y, k, X2, Y2, k2, c, NO, BN, 0)+coque(_BAC, X, Y, k, X2, Y2, k2, c, teinte(NO, VN, .6), VN, 0)+coque(d, X, Y, k, X2, Y2, k2, c, teinte(BL, NO, rampe(.3, .8, c)), teinte(BL, BF, c), 4)
    s += p(f'M{X-84*k:.1f} {Y:.1f}H{X+84*k:.1f}V{Y0:.1f}H{X-84*k:.1f}Z', VN)+p(f'M{X-84*k:.1f} {Y:.1f}H{X+84*k:.1f}V{Y+22*k:.1f}H{X-84*k:.1f}Z', NO, op=.55*c)+p(f'M{X-96*k:.1f} {Y0-12*k:.1f}H{X+96*k:.1f}V{Y0:.1f}H{X-96*k:.1f}Z', teinte(VN, VF, c))
    return s+mets(X, Y, k, berceau(c, t, i), 1.0*S(t*2.1+i)*c)
def berceau(c, t, i=0):
    """La face tournée vers nous. c : 0 la forme du flacon, 1 le berceau."""
    d = poly(mix(_CA, _BE, c)); s = p(d, teinte(BL, BN, c))
    if c > .35:
        q = rampe(.35, .8, c); w = lambda a: teinte(BL, a, q); r_ = 1.6*S(t*1.9+i*1.3)
        s += clip(d, p(d, w(BF))+dep(5, 12, p(d, w(BN)))+dep(0, 26*(1-q), p(forme([(-92, -56), (-88, -150), (-52, -198), (52, -198), (88, -150), (92, -56)]), w(NN))+p(forme([(-86, -56), (-80, -142), (-46, -186), (46, -186), (80, -142), (86, -56)]), w(PF))+p(forme([(-84, -56), (-80, -120), (-52, -160), (40, -164), (70, -130), (76, -56)]), w(PC))
            +dep(0, -120, g('scale(.46)', p(forme([(-30, 12), (-62, -10), (-78, -60), (-60, -118), (6, -138), (66, -112), (82, -60), (64, -8), (30, 12)]), w(PF))+p(forme([(-24, 6), (-56, -16), (-70, -62), (-54, -112), (0, -132), (54, -112), (70, -62), (56, -16), (24, 6)]), w(PEAU))+p(forme([(20, 6), (52, -16), (66, -60), (44, -40), (24, -18)]), w(PEAUF))+p(forme([(-68, -52), (-60, -112), (0, -136), (60, -112), (68, -52), (34, -34), (0, -44), (-34, -34)]), w(NO)))))
            +p(f'M-100 {-104+r_:.1f}Q0 {-138+r_*2:.1f} 100 {-104+r_:.1f}V0H-100Z', w(VE))+p(f'M30 {-116+r_:.1f}Q70 -112 100 {-104+r_:.1f}V0H52Z', w(VF))+p(f'M-100 {-104+r_:.1f}Q0 {-138+r_*2:.1f} 100 {-104+r_:.1f}L98 -86Q0 {-116+r_*2:.1f} -98 -86Z', w(VC))+p('M-120 -240H120V-150Q0 -206 -120 -150Z', NN, op=.28*q))
    s += tr(d, BC, 6)
    if c > .5:
        q = rampe(.5, 1, c); w = lambda a: teinte(BN, a, q); s += p(poly(_BAC), w(VF))+p('M34 -80H114L104 4H30Z', w(VN))+p('M-116 -84H116L114 -66H-114Z', w(VE))+p('M-116 -84H116L115 -79H-115Z', w(PC))+p('M-109 -40H109L108 -36H-108Z', w(VN))+p('M-105 -4H105L104 4H-104Z', w(NO))
        s += ''.join(el(x, y, 3.4, 3.4, w(VC if x < 30 else VF)) for x in (-98, 96) for y in (-54, -18))+rect(-34, -58, 46, 26, w(PC))+rect(-28, -51, 24, 4, w(BF))+rect(-28, -43, 34, 4, w(PN))
    return s
def berceaux(t):
    """La même architecture que le bureau de l'Administrateur : des ogives à perte de vue, un sol poli, une porte de lumière."""
    cam = cam8(t); s = fond(NN); o = rampe(16.4, 17.6, t); c = lambda a, b: a; s += cam.cote(-9, 9, 0, 34, FP8+.9, '#0f1a35')
    s += p(poly(cam.pol(lancette(3.3, 5.4, FP8+.85, 0))), NN)+tr(poly(cam.pol(lancette(3.15, 5.4, FP8+.84, 0))), teinte(BN, BL, o), 3)
    for i, h in ((-2.3, 6.8), (2.3, 6.8), (0, 8.6)): s += p(poly(cam.pol([(x+i, y, z) for x, y, z in lancette(.42, h-1.2, FP8+.8, 4.9 if i == 0 else 1.2)])), teinte(NN, BF, o))
    s += cam.plat(-6, 6, 0, cam.o[2], FP8+.9, NN)+dalles(cam, -4.2, 22, c, 0, True)+cam.face([(-1.6, .04, FP8+.5), (1.6, .04, FP8+.5), (1.0, .04, cam.o[2]), (-1.0, .04, cam.o[2])], PC, op=.20*o)
    return s, cam, o
def plan8(t):
    """Les deux flacons se couchent sur place, dans le noir ; puis plus aucun berceau ne bouge : c'est la caméra qui avance dans l'allée et les dépasse."""
    s, cam, o = berceaux(t); pf = fige(porte8(cam)) if t > 17.6 else noir(porte8(cam), 1-o); s += pf; c = rampe(16.2, 17.25, t); e_ = rampe(16.1, 16.95, t); z0 = cam.o[2]; ZB = cz(15.95)+3.9
    Z = [(mix(z0+1.935, ZB, e_) if not i else ZB+i*2.15, 'n', i) for i in range(7)]+[(-1.6+i*2.9, 'arc', i) for i in range(-1, 7)]; f = s; b = ''
    for zz, q, i in sorted(Z, reverse=True):
        if zz-z0 < (.5 if q == 'arc' else -.4): continue
        if q == 'arc': f += travee(cam, zz, lambda a, b_: a)
        else:
            for sg in (-1, 1):
                x = sg*mix(.62, 1.20, e_)
                if i: f += noir(nacelle(cam, x, zz, 1, t, i*2+sg), 1-rampe(16.7+.06*i, 17.4+.06*i, t))
                elif t > 16.22: b += nacelle(cam, x, max(zz, z0+.3), c, t, sg, fond_=zz+.95 if t > 17.3 else None)
                else: X, Y = cam.pt((x, .42, zz)); k = 1000*.0043/(zz-z0); X0, Y0 = cam.pt((x, 0, zz)); b += p(f'M{X-104*k:.0f} {Y:.0f}H{X+104*k:.0f}V{Y0:.0f}H{X-104*k:.0f}Z', VN)+p(f'M{X-104*k:.0f} {Y:.0f}H{X+104*k:.0f}V{Y+10*k:.0f}H{X-104*k:.0f}Z', VE)+mets(X, Y, k, pleine(t, sg < 0))
    return f, b


def recul(t):
    """La vanne s'éloigne dans le noir."""
    q = rampe(15.95, 16.5, t)
    if q >= 1: return ''
    cam = camhall(15.95); z = FOND-2.4; k = cam.f*.0043/cam.z((0, 1, z)); X, Y = cam.pt((0, 1.2, z)); return mets(X, Y, k*.62*(1-.72*q), noir(vanne(90*rampe(13.55, 14.25, t)), rampe(16.12, 16.5, t)))
def usine(t):
    op = lambda o, svg: svg if o >= 1 else f'<g opacity="{o:.3f}">{svg}</g>' if o > 0 else ''
    if t < 3.05: s, cam, tour = rang(t); return s+tuyau(cam)+roue(cam, 60*tour)
    if t < 3.85: s, cam, tour = rang(t); mur, ro, allee = alignes(t); return mur+op(1-rampe(3.05, 3.85, t), s+tuyau(cam))+(ro if t > 3.3 else roue(cam, 60*tour))+allee      # la roue reste, les décors se croisent
    if t < 6.32:                                                 # la haie de gens devient la haie de flacons, même point de fuite
        cam = camhall(t); z = FOND-2.4; X, Y = cam.pt((0, 1.2, z)); o = 1-rampe(5.2, 6.15, t); mur, ro, allee = alignes(t, (X, Y, cam.f*.0043/cam.z((0, 1, z))*.62)); return (hall(t) if o < 1 else '')+op(o, mur)+ro+op(o, allee)
    if t < 15.95: return hall(t)
    f, b = plan8(t); s = (noir(hall(t, True), rampe(15.95, 16.25, t)) if t < 16.25 else noir(f, 1-rampe(16.35, 17.0, t)))+b+recul(t)
    return noir(s, rampe(18.08, 18.45, t))                       # la porte seule ne s'éteint pas (fige), et reste derrière les berceaux
