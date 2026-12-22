"""Livre 7 · lot 4, plans 28 à 33 (65 à 79,6 s).
27 → 28 le noir de la cage s'éclaire, ses barreaux sont une grille qui s'ouvre · 28 → 29 la lumière glisse jusqu'au café, on y entre · 29 → 31 une seule caméra : la table, puis l'écran
32 → 33 on recule, c'était la cinquième fenêtre · 33 → 1 la pupille, l'œil se ferme"""
import sys
from lot3 import *
from lot3 import _f, _pts
import lot3 as L3
from facade import facade, KE, _c, helico
MOT = L3.MOT
KC, CXF, CYF = .112, 540, 664                                   # la salle du café, posée dans sa vitrine


# ------------------------------------------------------------ 28 : la rue
def rue28(t, dedans=''):
    VX, VY = 540, 640; f = 900; q = lambda P, c, **k: p(poly([(VX+f*x/z, VY-f*(y-1.55)/z) for x, y, z in P]), c, **k); r = random.Random(8)
    s = p(cadre(-900, -900, 2900, 3100), TF)
    for k, y in enumerate((80, 230, 380, 500)): s += p(f'M-900 {y}C100 {y-70} 500 {y+20} 900 {y-40}C1200 {y-70} 1500 {y} 2000 {y-40}V900H-900Z', f'url(#c{k+1})')
    for x, y, l in ((180, 120, 220), (640, 60, 260)): x += 12*(t-66); s += p(f'M{x:.0f} {y}C{x+l*.2:.0f} {y-34} {x+l*.45:.0f} {y-30} {x+l*.55:.0f} {y-12}C{x+l*.75:.0f} {y-26} {x+l:.0f} {y-8} {x+l*1.15:.0f} {y+6}C{x+l*.8:.0f} {y+14} {x+l*.3:.0f} {y+12} {x:.0f} {y}Z', TN)
    for k in range(6): w, y = 40+k*34, 230+k*62; s += p(f'M{540-w} {y}H{540+w}L{540+w+14} {y+64}H{540-w-14}Z', TN)+p(f'M{540-w} {y}H{540+w}V{y+6}H{540-w}Z', TC)
    s += q([(-60, 0, 14), (60, 0, 14), (60, 0, .5), (-60, 0, .5)], '#1a6c71')
    # les deux rangées d'immeubles
    for sg, (m1, m2, vi) in ((-1, (TU, '#2a9a9c', TN)), (1, ('#134b51', '#0f4046', '#0a2b30'))):
        for z0, z1, h in ((13, 9.6, 6.4), (9.6, 6.6, 7.4), (6.6, 4.2, 6.8), (4.2, 2.4, 8.2), (2.4, .9, 7.6)):
            X = sg*2.75; s += q([(X, 0, z0), (X, h, z0), (X, h, z1), (X, 0, z1)], m1 if int(z0*10) % 4 else m2)+q([(X, h, z0), (X, h+.22, z0), (X*.95, h+.22, z1), (X*.95, h, z1)], TC if sg < 0 else TF)+q([(X, 0, z0), (X, .5, z0), (X, .5, z1), (X, 0, z1)], vi)
            n = 3 if z0 > 5 else 2; d = (z0-z1)/n
            for i in range(n):
                for y in np.arange(1.2, h-1, 1.5):
                    a, b = z0-d*(i+.25), z0-d*(i+.75); lit = r.random() < .30; s += q([(X, y, a), (X, y+.95, a), (X, y+.95, b), (X, y, b)], (PA if sg < 0 else TU) if lit else vi)+q([(X, y-.09, a+.05), (X, y, a+.05), (X, y, b-.05), (X, y-.09, b-.05)], TC if sg < 0 else TF)
            if sg > 0: s += q([(X, 0, z0), (X, h, z0), (X, h, z1), (X, 0, z1)], 'url(#ht)')
        s += q([(sg*2.75, .02, 13), (sg*1.75, .02, 13), (sg*1.75, .02, .6), (sg*2.75, .02, .6)], '#2a9a9c' if sg < 0 else '#12454a')+q([(sg*1.75, .02, 13), (sg*1.66, .02, 13), (sg*1.66, .02, .6), (sg*1.75, .02, .6)], TC if sg < 0 else TF)
    for z in (10, 7.6, 5.8, 4.4, 3.3, 2.4): s += q([(-.06, 0, z), (.06, 0, z), (.06, 0, z*.88), (-.06, 0, z*.88)], TC)
    # le café, au bout
    s += p(cadre(370, 500, 340, 262), NO)+p(cadre(370, 500, 340, 6), TC)
    d, w = lettres('CAFÉ DU CHÂTAIGNIER', 24); s += g(f'translate({540-w/2:.1f} 540)', p(d, PA))
    s += p(cadre(CXF-150, CYF-92, 300, 190), '#39404d')+p(cadre(CXF-144, CYF-86, 288, 178), TU)+(clip(cadre(CXF-144, CYF-86, 288, 178), dedans) if dedans else '')
    return s
def grille(o):
    """Les barreaux de la cage, à la même place ; les deux battants s'écartent."""
    s = ''; B = lambda x, y0, y1: p(cadre(x-57, y0, 114, y1-y0), '#0a1f23')+p(cadre(x-33, y0, 66, y1-y0), TU)+p(cadre(x-26, y0, 14, y1-y0), TC)
    for sg in (-1, 1):
        dx = sg*760*o; q = ''.join(B(x, 40, 1700) for x in ((-463, -127, 38.4, 372.8) if sg < 0 else (707.2, 1041.6, 1376, 1710)))
        for y in (735, 40): q += p(cadre(-900 if sg < 0 else 540, y-44, 1440, 88), '#0a1f23')+p(cadre(-900 if sg < 0 else 540, y-24, 1440, 48), TU)+p(cadre(-900 if sg < 0 else 540, y-24, 1440, 9), TC)
        s += g(f'translate({dx:.0f} 0)', q)
    return s
def plan28(t):
    k = douce(67.55, 68.45, t); Z = zoom(1+.05*_f(65.0, 67.6, t), 1/KC, k); f = (Z-1.05)/(1/KC-1.05) if k > 0 else 0; f = 1-(1-f)*1.05/Z if k > 0 else 0
    s = rue28(t, g(f'translate({CXF-540*KC:.2f} {CYF-680*KC:.2f}) scale({KC})', fin(cafe(t), Z*KC)))
    # le projecteur balaie, passe sur lui sans s'arrêter, finit sur le café
    e = douce(66.35, 67.75, t); bx = mix(-260, 1160, _f(0, .72, e)) if e < .72 else mix(1160, 540, rampe(.72, 1, e)); by = mix(1190, 1040, _f(0, .72, e)) if e < .72 else mix(1040, 700, rampe(.72, 1, e)); rx = mix(230, 170, e)
    hx, hy = mix(760, 830, _f(65, 68, t)), 120+10*S(1.6*t); s += p(f'M{hx-16:.0f} {hy+22:.0f}L{bx-rx:.0f} {by:.0f}A{rx:.0f} {rx*.32:.0f} 0 0 0 {bx+rx:.0f} {by:.0f}L{hx-6:.0f} {hy+22:.0f}Z', PA, op=.26*(1-rampe(67.8, 68.25, t)))+el(bx, by, rx, rx*.32, PA, op=.55*(1-rampe(67.8, 68.25, t)))+g(f'scale(1)', helico(hx, hy, -5+2*S(1.4*t), .55, t))
    w = _f(65.6, 68.4, t); X, Y = 540, mix(1230, 1120, w); K = mix(.98, .78, w); s += p(f'M{X-30} {Y:.0f}L{X-10} {Y+120:.0f}H{X+110}L{X+40} {Y:.0f}Z', '#0a2b30')+g(f'translate({X} {Y:.0f}) scale({K:.3f})', marche(t, v=1.7))
    return g(f'translate(540 680) scale({Z:.4f}) translate({-mix(540, CXF, f):.2f} {-mix(680, CYF, f):.2f})', s)


# ------------------------------------------------------------ 29 à 32 : le café
TX, TY, TR = 660, 985, 196
def traits(t):
    """Deux traits, deux traits, puis le cinquième, creusés dans la poussière. Coordonnées de la table, de -1 à 1."""
    return [(-.36, 71.19, 71.50), (-.20, 71.55, 71.80), (.02, 71.95, 72.15), (.18, 72.17, 72.42), (.42, 72.62, 72.98)]
def table(t, tl):
    """La table ronde ; tl : de 0 (vue de la salle) à 1 (la caméra se penche)."""
    b = TR*mix(.31, .74, tl); P = lambda x, y: (TX+TR*x, TY+b*y)
    s = p(f'M{TX-16} {TY}V{TY+230}H{TX+16}V{TY}Z', '#05080b')+el(TX, TY+232, 84, 22, '#05080b')+el(TX, TY+12, TR, b, '#05080b')+el(TX, TY, TR, b, TN)+el(TX, TY, TR*.985, b*.985, '#8fb5b3')+el(TX, TY, TR*.94, b*.94, '#a3c4c1')
    r = random.Random(5)
    if tl > .15:
        for i in range(260):                                    # la poussière
            a, q = r.uniform(0, 6.28), .93*math.sqrt(r.random()); x, y = P(q*C(a), q*S(a)); s += el(round(x, 1), round(y, 1), round(r.uniform(.6, 2.0), 1), round(r.uniform(.5, 1.5)*mix(.5, .9, tl), 1), r.choice(['#7ba19e', '#c4dbd8', '#86aaa7']))
        for a in (.4, 2.2, 4.1): x, y = P(.5*C(a), .6*S(a)); s += tr(f'M{x:.0f} {y:.0f}q30 {-9*tl:.0f} 62 2', '#8fb5b3', 5)
    tip = None
    for x, a, z in traits(t):
        k = _f(a, z, t)
        if k > 0:
            (x0, y0), (x1, y1) = P(x+.03, -.26), P(x-.03, .40); xe, ye = mix(x0, x1, k), mix(y0, y1, k); s += tr(f'M{x0+3:.1f} {y0+1:.1f}L{xe+3:.1f} {ye+1:.1f}', PA, 9.5)+tr(f'M{x0:.1f} {y0:.1f}L{xe:.1f} {ye:.1f}', '#0c363b', 8)
            if k < 1 or t < a+.35: tip = (xe, ye)
    # l'ombre de sa manche suit le geste ; pas de main
    A = traits(t); T_ = [(70.6, (.0, .1)), (71.19, (A[0][0], -.26)), (71.5, (A[0][0], .4)), (71.55, (A[1][0], -.26)), (71.8, (A[1][0], .4)), (71.95, (A[2][0], -.26)), (72.15, (A[2][0], .4)), (72.17, (A[3][0], -.26)), (72.42, (A[3][0], .4)), (72.62, (A[4][0], -.26)), (72.98, (A[4][0], .4)), (73.5, (.9, 1.6))]
    if 69.8 < t < 73.5:
        m = T_[0][1]
        for (u, a), (v, c) in zip(T_, T_[1:]):
            if u <= t <= v: e = rampe(u, v, t); m = (mix(a[0], c[0], e), mix(a[1], c[1], e))
        o = rampe(69.8, 70.8, t); x, y = P(*m); q = poly(lissage([(x-3, y+2), (x+9, y+3), (x+34, y+30), (x+110, y+150), (x+190, y+260), (x+90, y+280), (x+16, y+120)], 8)); s += clip(f'M{TX-TR} {TY}a{TR} {b:.1f} 0 1 0 {2*TR} 0a{TR} {b:.1f} 0 1 0 {-2*TR} 0Z', g(f'translate({160*(1-o):.0f} {200*(1-o):.0f})', p(q, '#1a5358', op=.62)))
    # le verre et son point rouge ; deux pièces d'échecs
    x, y = P(-.62, -.42); h = mix(62, 40, tl); ro = 1-rampe(75.62, 76.15, t); s += p(f'M{x+6:.0f} {y+4:.0f}l44 {9*tl+6:.0f}l-8 11l-44 -7Z', '#6f9794')+p(f'M{x-20:.1f} {y-h:.1f}L{x-16:.1f} {y:.1f}Q{x:.1f} {y+8:.1f} {x+16:.1f} {y:.1f}L{x+20:.1f} {y-h:.1f}Z', '#d8ebe9')+p(f'M{x-18:.1f} {y-h*.55:.1f}L{x-16:.1f} {y:.1f}Q{x:.1f} {y+8:.1f} {x+16:.1f} {y:.1f}L{x+18:.1f} {y-h*.55:.1f}Z', TU)+el(round(x, 1), round(y-h, 1), 20, mix(5, 11, tl), PA)+el(round(x, 1), round(y-h, 1), 17, mix(3.6, 8.5, tl), TC)
    if ro > 0: b_ = 1+.08*S(4*t); s += p(f'M{x-17:.1f} {y-h*.5:.1f}L{x-15.5:.1f} {y-1:.1f}Q{x:.1f} {y+6:.1f} {x+15.5:.1f} {y-1:.1f}L{x+17:.1f} {y-h*.5:.1f}Z', '#f0876c', op=.55*ro)+el(round(x, 1), round(y-h*.30, 1), round(7.5*ro*b_, 1), round(7.5*ro*b_, 1), VE)+el(round(x-3, 1), round(y-h*.30-3, 1), 2.4*ro, 2.4*ro, '#f7c9ba')
    for u, v, c in ((.52, -.52, NO), (.72, -.30, PA)): x, y = P(u, v); s += el(round(x+9, 1), round(y+2, 1), 16, 5, '#6f9794')+p(f'M{x-11:.1f} {y:.1f}Q{x:.1f} {y+5:.1f} {x+11:.1f} {y:.1f}L{x+5:.1f} {y-26:.1f}H{x-5:.1f}Z', c)+el(round(x, 1), round(y-31, 1), 8, 8, c)
    return s
def tablevide(x, y, k):
    s = ''
    for sg in (-1, 1): s += tr(f'M{x+sg*118*k:.0f} {y-20*k:.0f}V{y+128*k:.0f}M{x+sg*70*k:.0f} {y+20*k:.0f}V{y+140*k:.0f}M{x+sg*118*k:.0f} {y-20*k:.0f}L{x+sg*128*k:.0f} {y-120*k:.0f}', '#071518', 9*k)+p(poly([(x+sg*a*k, y+b*k) for a, b in ((60, 14), (122, 0), (126, 26), (62, 40))]), '#071518')
    return s+p(f'M{x-7*k:.0f} {y:.0f}h{14*k:.0f}v{140*k:.0f}h{-14*k:.0f}Z', '#071518')+el(x, y+142*k, 44*k, 11*k, '#071518')+el(x, y+6*k, 84*k, 25*k, '#071518')+el(x, y, 84*k, 25*k, TF)+el(x, y-1, 76*k, 21*k, '#2a9a9c')
def cafe(t, tl=0., conv=0.):
    """La salle vide, l'écran immense, lui tout petit. conv : la lumière le gagne."""
    s = p(cadre(-1300, -1300, 3700, 2300), TN)
    for i in range(-13, 25): s += p(cadre(i*96, -1300, 48, 2100), '#12525a')
    for d, n in ((250, 0), (160, 1), (80, 2)): s += trou(cadre(150-d, 90-d, 780+2*d, 560+2*d), cadre(150, 90, 780, 560)).replace(NO, f'url(#l{n})')
    s += p(cadre(120, 60, 840, 620), NO)+p(cadre(120, 60, 840, 10), '#39404d')
    O = 'M160 104Q540 82 920 104Q940 370 920 636Q540 658 160 636Q140 370 160 104Z'; q = p(O, TU)
    for i in range(7, 0, -1): R = i*84+(t*34) % 84; q += el(540, 370, round(R*1.16, 1), round(R, 1), (TC, PA, TU)[i % 3] if False else teinte(PA, TU, min(1, R/620)))        # la lumière bat, du centre vers les bords
    s += clip(O, q+p(O, 'url(#ba)', op=.35))
    s += p(cadre(-1300, 800, 3700, 1500), '#0c363b')+p(cadre(-1300, 790, 3700, 16), '#071518')
    for a in range(-12, 13):
        for b in range(7):
            if (a+b) % 2: y0, y1 = 806+b*b*13+b*30, 806+(b+1)**2*13+(b+1)*30; k0, k1 = (y0-560)/246, (y1-560)/246; s += p(poly([(540+a*92*k0, y0), (540+(a+1)*92*k0, y0), (540+(a+1)*92*k1, y1), (540+a*92*k1, y1)]), '#164a50')
    s += p('M300 806H780L1000 1400H80Z', TF, op=.55)
    s += p(cadre(-1300, 640, 1230, 170), '#071518')+p(cadre(-1300, 632, 1236, 14), TF)+p(cadre(1150, 640, 1200, 170), '#071518')+p(cadre(1144, 632, 1200, 14), TF)
    for x in (-90, 1170): s += tr(f'M{x} -1300V300', '#071518', 7)+p(f'M{x-60} 340Q{x} 270 {x+60} 340Z', '#071518')+el(x, 342, 54, 9, PA)
    for x, y, k in ((150, 850, .8), (930, 850, .8), (-90, 960, 1.1), (1090, 1010, 1.15), (-420, 880, .9), (1450, 900, .9)): s += tablevide(x, y, k)
    s += table(t, tl)
    # lui, de dos, assis : le dossier de la chaise cache le bas du corps
    b = 1+.005*S(1.9*t); X, Y, K = 420, 1246, 1.12; s += p(f'M{X-60} 1330L{X-150} 1500H{X+150}L{X+70} 1330Z', '#071518')
    fig = lambda c, h: clip('M-200 -460H200V-128H-200Z', winston(c=c, cheveux=h)); s += g(f'translate({X} {Y}) scale({K} {K*b:.4f})', fig(NO, PA)+p('M49 -318C66 -306 76 -288 79 -250L82 -214L77 -214C74 -262 66 -294 46 -312Z', TC)+p('M-49 -318C-66 -306 -76 -288 -79 -250L-82 -214L-77 -214C-74 -262 -66 -294 -46 -312Z', TC))
    ch = tr(f'M{X-82} 1040V1370M{X+82} 1040V1370', '#071518', 15)+p(f'M{X-90} 1036H{X+90}V1060H{X-90}ZM{X-82} 1092H{X+82}V1112H{X-82}Z', '#071518')+p(f'M{X-98} 1150H{X+98}L{X+106} 1180H{X-106}Z', '#071518')
    if conv > 0: s += g(f'translate({X} {Y}) scale({K} {K*b:.4f})', clip(f'M-200 -460H200V{mix(-420, -100, conv):.1f}H-200Z', fig(TU, PA)+p('M-30 -300C-10 -290 10 -290 30 -300L20 -150H-20Z', TC, op=.5)))
    return s+ch


# ------------------------------------------------------------ le montage
def cam(cx, cy, z, s, sy=680): return g(f'translate(540 {sy:.1f}) scale({z:.4f}) translate({-cx:.2f} {-cy:.2f})', s)
def dessin(t):
    if t < 65.05: 
        n = rampe(64.75, 65.05, t); return L3.dessin(t)
    if t < 68.45:
        n = 1-rampe(65.05, 65.75, t); o = rampe(65.72, 66.5, t)**1.3; return plan28(t)+(fond('#05080b', op=n) if n > 0 else '')+(grille(o) if o < 1 else '')
    if t < 77.02:
        a = douce(69.35, 70.95, t); u1, u2 = douce(73.15, 74.15, t), douce(74.05, 75.15, t); tl = a*(1-u1)
        z = zoom(1+.03*_f(68.45, 69.4, t), 4.5, a); f = 1-(1-(z-1.03)/3.47)*1.03/z if a > 0 else 0; cx, cy = mix(540, TX, f), mix(680, TY+8, f)
        if u1 > 0: z = zoom(zoom(4.5, 2.0, u1), 1.0, u2)*(1+.05*_f(75.2, 77, t)); cx = mix(mix(TX, 540, u1), 540, u2); cy = mix(mix(TY+8, 372, u1), 680, u2)
        elif a >= 1: z *= 1+.04*_f(70.95, 73.2, t)
        return cam(cx, cy, z, cafe(t, tl, rampe(76.0, 76.9, t)))
    k = douce(77.02, 78.3, t)                                   # 33 : on recule, c'est la cinquième fenêtre
    v = lambda dd: virer(facade(TU, 1, .34+.05*_f(77, 79.6, t), t, dd), 1)
    if t < 78.42:
        Z = zoom(1.05/KE, 1, k); e = (Z-1)/(1.05/KE-1); q = 1-(1-e)/Z; return cam(mix(540, _c[0], q), mix(680, _c[1], q), Z, v(fin(cafe(77.02, 0, 1), Z*KE)))
    k = 1-douce(78.42, 79.22, t); ou = 1-rampe(79.12, 79.56, t); ou = max(.03, ou); Z = zoom(1.0, 3.6, k); r = mix(236, 300, k); cy = mix(640, 680, k); fx, fy, m = mix(620, 540, k), mix(600, 680, k), mix(.70, 1, k)/Z
    return g(f'translate(540 {cy:.1f}) scale({Z:.4f}) translate(-540 -640)', L1.oeil(ou, r, g(f'translate(540 640) scale({m:.4f}) translate({-fx:.1f} {-fy:.1f})', v(fin(cafe(77.02, 0, 1), .05))), t))


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(dessin, OUT, 65.05, 79.6, motifs=MOT, instants=A or None)
