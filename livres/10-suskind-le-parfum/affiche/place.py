"""Livre 10 · la place de Grasse. À contre-jour depuis une fenêtre (1 à 4), puis depuis l'échafaud, soleil dans le dos (25 à 27)."""
from base import *
from scene import chute

CIEL, CIEL2, CIEL3 = '#b9473f', '#d0695d', '#e79c8b'
SOL1, SOL2 = '#cf7c6c', '#ebb7a7'


# ------------------------------------------------------------ la foule
def semis(x0, x1, z0, z1, pas=1.0, graine=1, vide=lambda x, z: False):
    r = random.Random(graine); L = []; z = z0; i = 0
    while z < z1:
        x = x0+(i % 2)*pas*.5; i += 1
        while x < x1:
            a, b = x+r.uniform(-.3, .3)*pas, z+r.uniform(-.28, .28)*pas; k = r.choices((0, 1, 2, 3, 4), (5, 3, 3, 2, 4))[0]; h = r.uniform(1.5, 1.74); c = r.random(); f = r.uniform(0, 6.3)
            if not vide(a, b): L.append((a, b, k, h, c, f))
            x += pas
        z += pas*(1+.012*(z-z0))
    return sorted(L, key=lambda q: -q[1])
ENCRES_A = ((NN, RS, RM), (NO, CIEL3, RB), (RN, CIEL3, BF), ('#2a1014', RS, CF), (CN, CIEL3, RM))
def foule(cam, L, t, encres, bouge=lambda q: (0, 0), tour=lambda q: 0, dx=3, bonnet=RL, near=.9, vent=0, corps=False):
    s = ''
    for q in L:
        x, z, k, h, c, f = q; a, b = bouge(q); x += a; z += b; d = cam.d(x, z)
        if d < near: continue
        X, Y = cam(x, h+.018*S(1.7*t+f), z); e = cam.F/d/100
        if not (-60*e-20 < X < 1100+60*e and Y < 1420): continue
        enc = encres[int(c*len(encres))]; o = tour(q)
        if k == 2 and c < .7: enc = (bonnet, PA, RD)
        ep = enc if k != 2 or c >= .7 else encres[int(c*3)]
        s += mets(X+3*e*S(1.1*t+f), Y, e, (p(EPAULES, ep[1])+g(f'translate({dx} 3)', p(EPAULES, ep[0])) if d < 60 else '')+personne(k, enc[0], enc[1], enc[2], dx, 3, False, o), 1.2*S(1.3*t+f)+vent*o)
    return s
def ombres_foule(cam, L, long, c, op, bouge=lambda q: (0, 0), dzs=-1):
    s = ''
    for x, z, k, h, cc, f in L:
        a, b = bouge((x, z, k, h, cc, f)); x += a; z += b
        if cam.d(x, z) > .6: s += cam.poly([(x-.24, 0, z), (x+.24, 0, z), (x+.2, 0, z+dzs*long*.8), (x, 0, z+dzs*long), (x-.2, 0, z+dzs*long*.8)], .5)
    return p(s, c, op=op)


# ------------------------------------------------------------ l'échafaud : planches, croix de Saint-André, escalier
EX, EZ, EH = 2.2, 34, 2.7
def echafaud(cam, c=NN, lum=CIEL3, mi=RN):
    f = lambda u, v: (EX+u, v, EZ); f2 = lambda u, v: (EX+u, v, EZ+4.6); s = ''
    for u in (-2.9, -1, 1, 2.7): s += pave(cam, f2, u, 0, .22, EH, mi, .03, int(u*9)+50)
    s += p(cam.poly([(EX-3.3, EH, EZ), (EX+3.3, EH, EZ), (EX+3.3, EH, EZ+4.8), (EX-3.3, EH, EZ+4.8)]), lum)
    for a, b, gr in (((-1.55, 0), (1.35, 3.5), 1), ((1.55, 0), (-1.3, 3.45), 2)):  # la croix
        L = math.hypot(b[0]-a[0], b[1]-a[1]); nx, ny = -(b[1]-a[1])/L*.17, (b[0]-a[0])/L*.17; fc = lambda u, v: (EX+u, EH+v, EZ+2.4)
        s += mur(cam, fc, [(a[0]-nx, a[1]-ny), (b[0]-nx, b[1]-ny), (b[0]+nx, b[1]+ny), (a[0]+nx, a[1]+ny)], c, .03, gr+60)
    s += pave(cam, f, -3.4, EH-.34, 6.8, .4, c, .04, 63)
    for u in (-3.1, -1.1, 1, 2.9): s += pave(cam, f, u, 0, .24, EH-.2, c, .03, int(u*7)+70)
    s += mur(cam, f, [(-3, .3), (-2.8, .3), (-1, 2.2), (-1.2, 2.2)], c, .02, 75)+mur(cam, f, [(3, .3), (2.8, .3), (1, 2.2), (1.2, 2.2)], c, .02, 76)
    for i in range(7): s += pave(cam, lambda u, v: (EX+u, v, EZ-1.7+i*.24), 3.2, .2+i*.36, 1.3, .12, c, .02, 80+i)
    return s+mur(cam, lambda u, v: (EX+3.25, v, EZ-2+u), [(0, 0), (.25, 0), (1.95, EH), (1.7, EH)], c, .02, 90)


# ------------------------------------------------------------ la place à contre-jour
SOLEIL = (610, 372, 104)
FOULE = semis(-15, 15, 5.5, 50, .98, 3, lambda x, z: (abs(x-EX) < 4.6 and 31 < z < 41) or abs(x-(-3+.05*z)) < .75)
GAUCHE = [(9, 10.5, 11), (8, 12.5, 12), (10, 11, 13), (9, 13, 14), (10, 11.6, 15), (9, 12, 16)]
DROITE = [(8, 12, 21), (9, 10.4, 22), (10, 13.2, 23), (8, 11, 24), (11, 12.6, 25), (9, 11.2, 26)]
def fond_ville(cam, c=BF, c2=BN, toit=RN, tour=True, fen=None, soleil=True):
    """Le côté ouest de la place : un rang de toits, le clocher."""
    r = random.Random(8); s = ''; x = -30
    if tour:
        f = lambda u, v: (-9+u, v, 74); s += pave(cam, f, 0, 0, 7, 24, c, .12, 41, 2)+pave(cam, f, -.5, 23.6, 8, .9, c2, .1, 42)+mur(cam, f, [(.2, 24.4), (6.8, 24.4), (3.6, 31)], c, .1, 43)+mur(cam, f, arche(3.5, 1.2, 4.2) and [(u, v+16.5) for u, v in arche(3.5, 1.2, 4.4)], c2, .05, 44)+mur(cam, f, [(3.45, 31), (3.75, 31), (3.75, 33), (3.45, 33)], c, .02, 45)
    while x < 34:
        w = r.uniform(5, 9); h = r.uniform(8.5, 13.5); g_ = int(x*3)+100; f = lambda u, v, x=x: (x+u, v, 58)
        s += pave(cam, f, 0, 0, w+.2, h, c2 if r.random() < .5 else teinte(c2, c, .35), .1, g_, 2)+mur(cam, f, [(-.4, h), (w+.5, h-.1), (w*.86, h+1.7), (w*.1, h+1.8)], toit, .1, g_+1, 1.5)
        if r.random() < .7: u = r.uniform(1, w-1.5); s += pave(cam, f, u, h+.8, .9, 2, toit, .06, g_+2)
        for i in range(int(w/2.2)):
            for j in range(2): s += pave(cam, f, 1+i*2.2, 3.6+j*3.2, .9, 1.5, toit, .05, g_+10+i*3+j)
        x += w
    return s
def cotes(cam, xg=-17, xd=17, pal=None, z0=2, sens=1, allume=None):
    s = ''; P1, P2 = pal or ((RN, NO, NN, '#2b1013', None), ('#7a2f24', BN, NO, BF, CIEL2))
    for L, X, sg, (c, o, f_, v, cl) in ((GAUCHE, xg, 1, P1), (DROITE, xd, -1, P2)):
        z = z0; T = []
        for l, h, gr in L: T.append((z, l, h, gr)); z += l
        for z, l, h, gr in T[::-1]:
            f = lambda u, v, z=z, X=X: (X, v, z+u); c_ = teinte(c, o, .5*(.5+.5*_al(gr, 1)))
            s += mur(cam, lambda u, v, z=z, X=X: (X+sg*(.55-u), h+v, z+0) if 0 else (X+sg*.5*(1-v), h+v*1.1, z+u), [(-.1, 0), (l+.1, 0), (l+.1, 1), (-.1, 1)], o, .05, gr+3, 2)+facade(cam, f, l, h, gr, c_, o, f_, v, cl, allume=allume)
    return s
def place_a(cam, t, vue_tour=lambda q: 0, soleil=SOLEIL, foule_=True, voilefn=None):
    sx, sy, sr = soleil; hy = cam.hy
    s = fond(CIEL)+p(f'M-20 {hy+40}V{hy-210:.0f}C200 {hy-260:.0f} 420 {hy-190:.0f} 700 {hy-235:.0f}C860 {hy-262:.0f} 980 {hy-205:.0f} 1110 {hy-240:.0f}V{hy+40}Z', CIEL2)+nuages(t, CIEL3, [(250, hy-265, 330, 26), (900, hy-330, 300, 30), (120, hy-420, 200, 18), (720, hy-560, 420, 26)], .8)+nuages(t, '#9e3632', [(620, hy-690, 520, 40), (60, hy-600, 260, 30)], .8, 3)
    s += lueur(sx, sy, sr*3.4, .8)+el(sx, sy, sr, sr, PA)
    s += fond_ville(cam); s += p(cam.poly([(-40, 0, cam.z+.7), (40, 0, cam.z+.7), (40, 0, 58), (-40, 0, 58)]), SOL1)
    x0 = lambda z: 1.5+(z-58)*.02; s += p(cam.poly([(x0(58)-3, 0, 58), (x0(58)+4, 0, 58), (9, 0, cam.z+.8), (-7, 0, cam.z+.8)]), SOL2, op=.85)
    s += paves(cam, -16, 16, cam.z+1, 40, RD, 5, 240)
    s += cotes(cam)
    if foule_:
        F1 = [q for q in FOULE if q[1] >= EZ+2]; F2 = [q for q in FOULE if q[1] < EZ+2]
        s += ombres_foule(cam, FOULE, 3.2, NO, .55)+foule(cam, F1, t, ENCRES_A, tour=vue_tour)+echafaud(cam)+foule(cam, F2, t, ENCRES_A, tour=vue_tour)
    else: s += echafaud(cam)
    return s


# ------------------------------------------------------------ 1 : entre deux volets
def volet_ouvert(x, y, h, k, sg):
    """Un volet plein vu de l'intérieur : épaisseur, traverses, fentes de lumière. x : le bord côté jour."""
    w = 760; s = boite(x if sg > 0 else x-w, y, w, h, NN, 5, 7+sg); e = 20
    s += boite(x if sg > 0 else x-e, y, e, h, BF, 3, 9+sg)+boite(x if sg > 0 else x-7, y+6, 7, h-12, CIEL3, 2, 11+sg)
    for i in range(16): Y = y+90+i*(h-180)/15; s += p(cale([(x+sg*64, Y), (x+sg*(w-60), Y-10), (x+sg*(w-60), Y+4), (x+sg*64, Y+11)], 2, 20+i, 90), BN if i % 3 else BF)
    return s
def cam1(t):
    q = douce(.9, 2.75, t); av = .35*t; return Cam(mix(0, .8, q), mix(9.2, 2.5, q), mix(-3.2, 1.2, q)+av, mix(476, 560, q), 1300)
def dos_geant(q, sens=-1):
    """Un spectateur tout proche : la caméra passe derrière son dos. q : 0 en bas, 1 en haut."""
    y = mix(1560, -900, _f(0, .42, q)); x = mix(470, -1500, _f(.31, 1, q)**1.12); return mets(x, y, 15, p('M-70 400V60C-58 26 -26 18 -12 12H12C26 18 62 24 74 60C80 100 78 200 80 400Z', CIEL3)+p('M-70 400V60.6C-58 26.6 -26 18.6 -12 12.6H12C26 18.6 61.4 24.6 73.4 60.6C79.4 100 77.4 200 79.4 400Z', NN)+personne(1, NN, CIEL3, RN, .5, .5, False))
def plan1(t):
    c = cam1(t); sx = SOLEIL[0]+26*douce(.9, 2.75, t); s = place_a(c, t, soleil=(sx, c.hy-104, SOLEIL[2]))
    z = zoom(1, 2.6, sort(0, 2.3, t)*.75+.25*_f(0, 2.4, t)); o = 60*rampe(0, 1.4, t)
    v = volet_ouvert(262-o, -200, 1900, 0, -1)+volet_ouvert(852+o, -200, 1900, 0, 1)+boite(-300, 1262, 1700, 400, NN, 4, 33)+boite(-300, 1254, 1700, 14, BF, 3, 34)
    return s+cam2(560, 620, z, v, ox=560, oy=620)


# ------------------------------------------------------------ 2 : la portière du carrosse
def roue(x, y, r, c=NN, lum=BF, a=0):
    s = tr(rond(x, y, r), c, r*.15)+tr(rond(x, y, r*1.0), lum, 4)+el(x, y, r*.2, r*.2, c)+el(x, y, r*.09, r*.09, lum)
    return s+''.join(p(poly([(x+r*C(a+q)-6*S(q+a), y+r*S(a+q)+6*C(q+a)), (x+r*C(a+q)+6*S(q+a), y+r*S(a+q)-6*C(q+a)), (x+10*S(q+a), y-10*C(q+a)), (x-10*S(q+a), y+10*C(q+a))]), c) for q in [i*PI/5 for i in range(10)])
def carrosse(t, ouvre):
    """Caisse vernie, vue de côté, plus grande que le cadre. La portière s'ouvre vers nous et cache celui qui descend."""
    LAQ, LAQ2 = '#2b0a0e', '#4a1016'
    s = roue(150, 640, 128)+roue(960, 610, 176)
    s += p(forme([(60, 40, 1), (1100, 20, 1), (1110, 420), (1040, 560), (860, 610), (300, 610), (120, 540), (40, 380)]), LAQ)
    s += p(forme([(20, 20, 1), (30, -14), (560, -34), (1100, -20, 1), (1104, 46, 1), (560, 34), (20, 58, 1)]), NN)+p('M40 52Q560 30 1100 42V54Q560 42 40 64Z', BF)
    s += p(forme([(80, 330, 1), (1100, 318, 1), (1080, 420), (1020, 520), (850, 582), (310, 582), (150, 520), (84, 420)]), LAQ2, op=.8)
    s += tr('M80 330Q560 316 1100 318', BF, 5)
    for x, w in ((120, 210), (800, 220)): s += p(forme([(x, 110, 1), (x+w, 104, 1), (x+w, 290, 1), (x, 296, 1)]), NN)+p(cale([(x+12, 122), (x+w-12, 116), (x+w-12, 280), (x+12, 284)], 3, x), BF)+p(cale([(x+12, 122), (x+w*.45, 118), (x+w*.2, 282), (x+12, 284)], 3, x+1), CIEL2, op=.8)+p(f'M{x+10} 118H{x+w-10}V140Q{x+w*.5} 172 {x+10} 142Z', CF)
    x0, x1, y0, y1 = 400, 680, 88, 612                                          # l'ouverture : à travers, le soleil
    s += p(cale([(x0, y0), (x1, y0-4), (x1, y1), (x0, y1)], 3, 61), NN)
    if ouvre > .01:
        s += clip(poly([(x0+8, y0+8), (x1-8, y0+6), (x1-8, y1), (x0+8, y1)]), rect(x0, y0, 300, 540, BN)+p(cale([(x0+44, 120), (x1-44, 118), (x1-50, 330), (x0+50, 330)], 3, 62), CIEL3)+lueur(x0+140, 230, 190, .9)+p(forme([(x0-10, 420, 1), (x0+60, 400), (x0+220, 402), (x1+10, 424, 1), (x1+10, 640, 1), (x0-10, 640, 1)]), CF))
    a = 118*ouvre; ca, sa = C(math.radians(a)), S(math.radians(a)); W_ = x1-x0         # battant, gonds à droite
    q = lambda u, v: (x1-u*W_*ca*(1-.0*sa)+0, 0) and (x1-u*W_*ca/(1-.30*u*sa), 330+(v-330)/(1-.30*u*sa)); ext = ca > 0
    B = [q(0, y0), q(1, y0), q(1, y1), q(0, y1)]; e = 15*sa
    d = p(poly([(x+e, y) for x, y in B]), NN)+p(poly(B), LAQ if ext else CF)
    d += p(poly([q(.12, y0+30), q(.88, y0+30), q(.88, 292), q(.12, 292)]), NN)+p(poly([q(.17, y0+42), q(.83, y0+42), q(.83, 280), q(.17, 280)]), BF if ext else CIEL2)+p(poly([q(.12, 340), q(.88, 340), q(.88, 580), q(.12, 580)]), LAQ2 if ext else CA, op=.75)
    d += tr('M{:.1f} {:.1f}L{:.1f} {:.1f}'.format(*q(1, y0), *q(1, y1)), CIEL3, 6)+el(*q(.92, 345), 9, 9, RS)
    m = p(cale([(420, 640), (664, 640), (680, 662), (404, 662)], 2, 66), NN)+tr('M430 612V648M650 612V648', NN, 9)    # marchepied
    return s+m+d
PRES2 = [(-20, 1010, 4.6, 0, 1, .2), (165, 1130, 5.6, 1, 0, 1.7), (1010, 1040, 5.0, 4, 2, 3.1), (880, 1190, 5.8, 3, 0, 4.4)]
LOIN2 = [(-10+i*58+14*_al(4, i), 560+22*_al(5, i), 1.5+.12*_al(6, i), i % 5, i % 5, i*1.3) for i in range(4)]
def sol2(t, k):
    """Le carrosse fait de l'ombre ; la portière ouverte y taille une allée de soleil. L'ombre s'y allonge, tête vers nous."""
    s = p(cale([(-60, 600), (1900, 590), (1900, 1420), (-60, 1420)], 6, 71), SOL1)+p(cale([(-60, 640), (1500, 630), (1700, 1420), (-160, 1420)], 6, 72), '#4d1b18')
    r = random.Random(12); q = ''
    for i in range(210):
        f = r.random()**.8; y = 660+760*f; x = r.uniform(-40, 1500); a = mix(16, 52, f)*r.uniform(.7, 1.1); h = mix(5, 24, f); q += f'M{x-a:.0f} {y:.0f}C{x-a:.0f} {y-h*1.2:.0f} {x+a*.9:.0f} {y-h*1.3:.0f} {x+a:.0f} {y:.0f}C{x+a*.7:.0f} {y-h*.6:.0f} {x-a*.7:.0f} {y-h*.5:.0f} {x-a:.0f} {y:.0f}Z'
    s += p(q, '#6b2a22', op=.75)
    if k > .01:
        def pr(u, v): z = 1/(1-.60*v); y = 668+390*(z-1); x = 540-150*(z-1)*.55+(u*128)*z; return x, y        # allée fuyante
        w = k; al = [pr(-w, 0), pr(w, 0), pr(w, 1), pr(-w, 1)]; s += p(cale(al, 3, 73), CIEL3)+clip(cale(al, 3, 73), p(q, RD, op=.9))
        h = .97*rampe(2.9, 4.5, t); 
        if h > .02: s += clip(cale(al, 3, 73), ombre_sol(lambda u, v: pr(u*4.1+.05*S(t*1.6)*v, .02+v*h), NN, .93))
    return s
def plan2(t):
    k = rampe(2.62, 3.5, t); vt = lambda x: rampe(3.2+x/900, 3.7+x/900, t)
    s = rect(-40, -80, 2200, 800, CIEL)+nuages(t, CIEL2, [(40, 200, 260, 30), (300, 420, 300, 30)])+rect(-40, 470, 120, 200, BN)
    s += ''.join(mets(x, y, e, personne(a, *ENCRES_A[b]), 1.4*S(t*1.4+f)) for x, y, e, a, b, f in LOIN2)
    s += sol2(t, k)+carrosse(t, k)
    P = spline([(560, 420), (610, 330), (760, 300), (960, 420), (1150, 560), (1380, 620), (1700, 560), (2050, 640)], 110); q = rampe(3.15, 5.0, t)
    if q > .01: s += voile(onde(tronque(P, 0, q), t, 16, 7), np.linspace(70, 170, 110), t, graine=3, bouts=(.35, 0))
    for x, y, e, a, b, f in PRES2: s += mets(x, y+9*S(t*1.2+f), e, personne(a, *ENCRES_A[b], dx=1.6, dy=1.4, tour=(1 if x < 500 else -1)*vt(abs(x-540))), 1.2*S(t*1.1+f))
    return s


# ------------------------------------------------------------ 3 : au pied de la croix, les bottes et la barre
def botte(x, y, k, sg=1):
    c = NN; s = p(forme([(-62, -1100, 1), (72, -1100, 1), (66, -640), (54, -520), (-56, -520), (-66, -640)]), c)
    s += p(forme([(-52, -540), (54, -540), (50, -300), (44, -120), (60, -74), (150, -44), (170, -8, 1), (-60, 0, 1), (-62, -60), (-46, -130), (-58, -300)]), c)
    s += p(forme([(-78, -560, 1), (80, -556, 1), (92, -470), (74, -400), (-4, -384), (-76, -410), (-92, -476)]), RN)+p(forme([(-92, -476), (-78, -560, 1), (-60, -559, 1), (-72, -470), (-60, -404), (-76, -410)]), CIEL2)
    s += p(forme([(-58, -300), (-52, -400, 1), (-40, -398, 1), (-44, -300), (-34, -130), (-46, -130)]), BF)+p(forme([(-62, -10, 1), (170, -14, 1), (172, 4, 1), (-62, 6, 1)]), RN)
    return mets(x, y, k, s, kx=k*sg*1.42)
def basque(t):
    v = 9*S(t*1.7); D_ = forme([(520, -80, 1), (1140, -80, 1), (1130, 250), (1110+v, 392, 1), (960+v, 414), (800+v*.8, 400), (690+v*.4, 424), (556-v*.4, 404, 1), (546, 220)]); H_ = forme([(520, -60, 1), (1140, -60, 1), (1150, -420), (1120, -640), (1010, -742), (930, -770), (922, -830), (958, -900), (950, -1010), (890, -1085), (800, -1095), (735, -1030), (722, -920), (752, -840), (746, -776), (640, -742), (540, -650), (500, -420)])      # le bourreau, de dos, quand la caméra se lève
    return p('M520 -90H1140V-40H520Z', NN)+lisere(H_, NN, CIEL3, 7, 5)+lisere(D_, NN, CIEL3, 7, -3)+rect(528, -90, 700, 60, NN)+mets(842, -1010, 9.5, personne(1, NN, CIEL3, RN, .8, .6, False))
def plan3(t):
    s = rect(-60, -1500, 1200, 2940, CIEL)+rect(-60, 420, 1200, 420, CIEL2)+nuages(t, CIEL3, [(300, 430, 420, 34), (900, 300, 260, 28), (160, 190, 260, 26)], .85)+lueur(215, 640, 420, .9)+el(215, 640, 120, 120, PA)
    r = random.Random(5)
    for i in range(26): x = -30+i*46+r.uniform(-12, 12); s += mets(x, 742+r.uniform(-16, 18)+4*S(t*1.6+i), 1.25, personne(r.randrange(5), *ENCRES_A[i % 5], dx=2, tour=rampe(4.9+x/2500, 5.3+x/2500, t)), 1.5*S(t*1.3+i))
    s += p(cale([(-60, 850), (1160, 838), (1160, 1420), (-60, 1420)], 4, 81), '#84302b')
    for i in range(9): a = -500+i*260; s += p(cale([(540+(a-540)*.62, 846), (540+(a+8-540)*.62, 846), (540+(a+18-540)*1.7, 1420), (540+(a-540)*1.7, 1420)], 3, 83+i, 90), BN)
    s += p(cale([(-60, 846), (1160, 834), (1160, 846), (-60, 858)], 2, 82), CIEL3)
    s += p(cale([(640, 1010), (760, 1010), (1300, 1420), (800, 1420)], 6, 95), NN, op=.6)+p(cale([(860, 990), (960, 990), (1500, 1400), (1160, 1420)], 6, 96), NN, op=.6)
    P = spline([(-300, 700), (60, 560), (330, 700), (560, 800), (760, 640), (900, 330), (840, -60), (900, -500)], 110); q = rampe(4.45, 6.3, t)
    vo = lambda: voile(onde(tronque(P, q*.55-.1, q*1.05), t, 18, 7, ph=2), np.linspace(120, 170, 110), t, graine=5)
    s += vo() if t > 4.5 else ''
    s += botte(960, 962, 1.0)
    a = 40*(1-rampe(4.95, 5.62, t)**1.6)+13-amorti(t-5.62, 3, 7, 26); dyn = 0
    s += g(f'translate(640 60) rotate({a:.2f})', g('translate(0 964)', barre(1100, 23)))+botte(672, 1004, 1.06)+basque(t)
    u = t-5.6
    if 0 < u < .9: s += ''.join(el(448+sg*(20+130*sort(0, .8, u)*q_), 996-60*q_*sort(0, .5, u)+60*u*u, 9*(1-_f(.3, .9, u)), 6*(1-_f(.3, .9, u)), CIEL3) for sg, q_ in ((-1, .5), (-1, 1), (1, .6), (1, .9), (-1, .75)))
    return s


# ------------------------------------------------------------ 4 : les chapeaux s'envolent
VOL = [(60+((i*7)%22)*46+20*_al(1, i), 5.95+1.25*random.Random(i+50).random(), 2.4+4.2*random.Random(i+90).random()**1.6, (1, 0, 1, 2, 0, 1, 4)[i % 7], .8*_al(2, i), i) for i in range(22)]
TRIC = 'M-33 5C-27 -7 -15 -12 -9 -16C-4 -25 8 -25 12 -16C20 -12 29 -6 34 4C24 7 14 3 1 8C-12 3 -22 8 -33 5Z'
def chapeau_vole(k, c, lum, det):
    """En l'air, vu de côté : tricorne galonné, chapeau rond, bonnet."""
    if k in (0, 4): return p('M-14 -10C-13 -26 -6 -30 1 -29C9 -31 14 -24 15 -10Z', lum)+g('translate(1.1 1.5)', p('M-14 -10C-13 -26 -6 -30 1 -29C9 -31 14 -24 15 -10Z', c))+p(TRIC, lum)+g('translate(1 1.4)', p(TRIC, c))+tr('M-28 1C-21 -7 -13 -11 -7 -13C-2 -20 6 -20 10 -13C17 -10 24 -5 29 0', det, 1.8)
    a, b = TETES[k]; return p(a, lum)+g('translate(1.2 1.6)', p(a, c))+p(b, det)
def plan4(t):
    s = rect(-60, -60, 1200, 1560, CIEL)+nuages(t, CIEL2, [(240, 300, 420, 44), (900, 560, 360, 40), (200, 760, 300, 30)], .9)+nuages(t, CIEL3, [(760, 880, 460, 44), (100, 960, 320, 36), (980, 220, 260, 26)], .9)+nuages(t, '#9e3632', [(640, 110, 460, 40)], .8)
    for x, t0, e, k, v, i in sorted(VOL, key=lambda q: q[2]):
        u = t-t0; y = 1500-u*(1250+90*e)+u*u*(520+30*e)
        if u > -.1 and y < 1560: s += mets(x+v*130*u, y, e*1.05, chapeau_vole(k, *(ENCRES_A[i % 5] if k != 2 else (RL, PA, RD))), 18*v+v*150*u, e*1.05*(1-.12*S(3*u+i)**2))
    return s
def tissu(k, t):
    """Un grand drap rouge lancé d'en bas : son bord ondule, il monte et couvre tout. 120 points, du milieu du bord haut, dans le sens des aiguilles."""
    haut = [(x, mix(1640, -190, k)+(60+90*(1-k))*S(x*.0052+5*t)+34*S(x*.013-7*t)+260*(1-k)*((x-600)/700)**2) for x in np.linspace(-320, 1400, 60)]
    Q = np.array(haut+[(1430, 900), (1400, 1760), (540, 1800), (-320, 1760), (-350, 900)]); Q = np.r_[Q[30:], Q[:31]]; return regulier(Q, 121)[:-1]
def scarf(t):
    k = rampe(7.2, 8.12, t); d = poly(tissu(k, t)); return p(d, CV)+clip(d, g('translate(0 16)', p(d, CA))+plis(t)) if k > 0 else ''
def plis(t, op=1):
    s = ''
    for i in range(7):
        x = -120+i*200; P = np.array([(x+40*S(.006*y+3.1*t+i)+26*S(.013*y-2.3*t+2*i), y) for y in range(-80, 1500, 60)]); w = 34+16*_al(3, i); s += p(poly(np.r_[P-[w, 0], (P+[w*(.4+.4*_al(9, i)), 0])[::-1]]), CV if i % 2 else CF, op=.55*op)
    return s


def scene_place(t):
    if t < 2.5: s = plan1(t)
    elif t < 4.35: s = plan2(t)
    elif t < 5.05: q = douce(4.35, 5.05, t); s = dep(-1080*q, 0, clip('M-4 -4H1082V1364H-4Z', plan2(t)) if q < .01 else plan2(t))+dep(1080*(1-q), 0, clip('M0 -4H1100V1364H0Z', plan3(t)))+dep(1080*(1-q), 0, boite(-130, -30, 250, 1450, NN, 5, 97)+boite(108, -30, 12, 1450, CIEL3, 3, 98)+boite(-130, 380, 262, 60, RN, 4, 99))
    elif t < 5.78: s = plan3(t)
    elif t < 6.75: q = douce(5.78, 6.75, t); s = fond(CIEL)+dep(0, -1360*(1-q), plan4(t))+dep(0, 2750*q, plan3(t).replace(rect(-60, -1500, 1200, 2940, CIEL), rect(-60, 0, 1200, 1440, CIEL)))
    else: s = plan4(t)+scarf(t)
    if 2.05 < t < 2.95: s += dos_geant(_f(2.05, 2.95, t))
    return s
