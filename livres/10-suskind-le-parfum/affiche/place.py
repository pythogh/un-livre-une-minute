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
        s += mets(X+3*e*S(1.1*t+f), Y, e, (p(CORPS_L, ep[1])+g(f'translate({dx} 3)', p(CORPS_L, ep[0])) if d < 60 else '')+personne(k, enc[0], enc[1], enc[2], dx, 3, False, o), 1.2*S(1.3*t+f)+vent*o)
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
    y = mix(1770, -900, _f(0, .42, q)); x = mix(470, -1500, _f(.31, 1, q)**1.12); return mets(x, y, 15, p('M-70 400V60C-58 26 -26 18 -12 12H12C26 18 62 24 74 60C80 100 78 200 80 400Z', CIEL3)+p('M-70 400V60.6C-58 26.6 -26 18.6 -12 12.6H12C26 18.6 61.4 24.6 73.4 60.6C79.4 100 77.4 200 79.4 400Z', NN)+personne(1, NN, CIEL3, RN, .5, .5, False))
def plan1(t):
    c = cam1(t); sx = SOLEIL[0]+26*douce(.9, 2.75, t); s = place_a(c, t, soleil=(sx, c.hy-104, SOLEIL[2]))
    z = zoom(1, 2.6, sort(0, 2.3, t)*.75+.25*_f(0, 2.4, t)); o = 60*rampe(0, 1.4, t)
    v = volet_ouvert(262-o, -200, 1900, 0, -1)+volet_ouvert(852+o, -200, 1900, 0, 1)+boite(-300, 1262, 1700, 400, NN, 4, 33)+boite(-300, 1254, 1700, 14, BF, 3, 34)
    return s+cam2(560, 620, z, v, ox=560, oy=620)


# ------------------------------------------------------------ 2 à 4 : un seul lieu, un grand soleil. On suit le voile jusqu'au bourreau, puis on recule et toute la place est là
SO = (540, 372, 250); HY = 760
def rot(t): return 640*(douce(4.0, 5.1, t)-douce(5.95, 7.05, t))
def recul(t): return 3.4*douce(5.95, 7.05, t)
def couche(z, t, s): D = recul(t); k = z/(z+D); return g(f'translate({540-rot(t):.2f} {HY}) scale({k:.4f}) translate(-540 {-HY})', s)
def horizon(t):
    """La ville, loin, noire contre le soleil."""
    r = random.Random(61); s = ''; x = -1500
    while x < 3000:
        w = r.uniform(110, 230); h = r.uniform(50, 104); s += p(cale([(x, 790), (x, HY-h), (x+w*.14, HY-h-26), (x+w*.86, HY-h-26), (x+w+4, HY-h), (x+w+4, 790)], 4, int(x)+4000), '#5a1a1c' if r.random() < .5 else '#4a1417')
        if r.random() < .6: s += boite(x+w*r.uniform(.2, .7), HY-h-52, 16, 34, '#4a1417', 2, int(x)+4001)
        x += w
    return s+p(cale([(70, 790), (74, 470), (166, 470), (170, 790)], 4, 62), '#4a1417')+p(forme([(62, 474, 1), (70, 452), (100, 420), (120, 352, 1), (140, 420), (170, 452), (178, 474, 1)]), '#3a0f13')+p(f'M106 510V560H134V510Q120 492 106 510Z', CIEL)
def rang_chapeaux(t, y, e, gr, x0, x1, pas, enc, tour=lambda x: 0, haut=700):
    """Un rang serré : les épaules se touchent, et sous elles la masse descend jusqu'en bas. Rien ne flotte."""
    r = random.Random(gr); s = ''; L = []; x = x0
    while x < x1: L.append((x+r.uniform(-.1, .1)*pas*100*e, y+r.uniform(-9, 9)*e, r.choices((0, 1, 2, 3, 4), (5, 4, 3, 1, 4))[0], r.randrange(len(enc)), r.uniform(0, 6))); x += pas*100*e
    s += rect(x0-300, y+60*e, x1-x0+600, haut, enc[0][0])
    for x, Y, k, c, f in L: en = (RL, PA, RD) if k == 2 and c % 2 else enc[c]; s += mets(x+2*e*S(1.1*t+f), Y+1.6*e*S(1.7*t+f), e, p(EPAULES, enc[c][1])+g('translate(2.4 2.6)', p(EPAULES, enc[c][0]))+personne(k, *en, 2.4, 2.4, False, tour(x)), 1.3*S(1.3*t+f))
    return s
ENCP = ((NN, CIEL3, RB), (NO, CIEL3, RN), (NN, '#d98a7a', RB), (CN, CIEL3, RM), (RN, CIEL3, BF))
def carrosse_dos(t, ouvre):
    """Le carrosse vu de derrière, noir contre le soleil : caisse galbée, malle, deux hautes roues, le cocher."""
    c = NN; X = 392; s = ''
    a = math.radians(84*ouvre); w = 158*S(a)                                      # la portière, gonds à l'avant : elle s'ouvre vers la droite
    if w > 3: s += p(poly([(X+176, 452), (X+176+w, 432+8*C(a)), (X+176+w, 768), (X+176, 742)]), CF)+p(poly([(X+176+w*.16, 474), (X+176+w*.86, 458), (X+176+w*.86, 590), (X+176+w*.16, 594)]), CIEL3)+p(poly([(X+176+w, 432), (X+182+w, 434), (X+182+w, 766), (X+176+w, 768)]), RS)
    s += '@@'                                                                      # lui, entre la portière et la caisse
    for sg in (-1, 1): x = X+sg*196; s += el(x, 716, 27, 132, c)+el(x+4, 716, 13, 112, '#3a1013')+el(x, 716, 8, 20, c)+p(forme([(x-24, 640), (x-10, 590), (x-2, 584), (x-12, 620), (x-18, 716), (x-12, 800), (x-22, 780)]), RD if sg < 0 else RB)
    s += p(forme([(X-72, 356, 1), (X-66, 316), (X-34, 300), (X-13, 292), (X-12, 276), (X+12, 276), (X+13, 292), (X+34, 300), (X+66, 316), (X+72, 356, 1)]), c)+mets(X, 256, 1.35, personne(0, c, CIEL3, RB, 1.5, 1.5, False), 1.5*S(t*1.4))      # le cocher
    B = forme([(X-150, 372, 1), (X-90, 352), (X, 346), (X+90, 352), (X+150, 372, 1), (X+172, 470), (X+168, 620), (X+130, 742), (X, 764), (X-130, 742), (X-168, 620), (X-172, 470)])
    s += p(B, RS)+clip(B, dep(5, 3, p(B, c)))+p(forme([(X-168, 378, 1), (X-90, 350), (X, 342), (X+90, 350), (X+168, 378, 1), (X+150, 386), (X, 366), (X-150, 386)]), '#2b0a0e')
    s += p(forme([(X-62, 452), (X-40, 424), (X, 416), (X+40, 424), (X+62, 452), (X+66, 510), (X+44, 552), (X-44, 552), (X-66, 510)]), '#6b1519')+p(forme([(X-52, 456), (X-34, 434), (X, 428), (X+34, 434), (X+52, 456), (X+54, 506), (X+36, 540), (X-36, 540), (X-54, 506)]), CIEL2)+p(forme([(X-52, 456), (X-34, 434), (X, 428), (X+10, 430), (X-8, 480), (X-40, 538), (X-54, 506)]), CA)
    s += p(forme([(X-118, 660, 1), (X-110, 620), (X+110, 620), (X+118, 660, 1), (X+112, 730), (X-112, 730)]), '#2b0a0e')+rect(X-70, 624, 9, 108, RB)+rect(X+62, 624, 9, 108, RB)
    for sg in (-1, 1): s += p(forme([(X+sg*158-15, 420, 1), (X+sg*158-11, 392), (X+sg*158+11, 392), (X+sg*158+15, 420, 1), (X+sg*158+9, 462), (X+sg*158-9, 462)]), c)+el(X+sg*158, 428, 7, 13, RL)
    return s
def plateau(t):
    """L'échafaud : planches, tranche, poteau d'angle. Le bord de gauche se voit."""
    s = p(cale([(780, 1420), (772, 862), (3000, 838), (3000, 1420)], 4, 81), '#84302b')
    for i in range(12): a = 820+i*230; s += p(cale([(1180+(a-1180)*.62, 856), (1187+(a-1180)*.62, 856), (1180+(a+18-1180)*1.7, 1420), (1180+(a-1180)*1.7, 1420)], 3, 83+i, 90), BN) if 1180+(a-1180)*.62 > 800 else ''
    s += p(cale([(772, 860), (3000, 836), (3000, 850), (772, 874)], 2, 82), CIEL3)+p(cale([(640, 1420), (772, 862), (800, 862), (740, 1420)], 3, 97), '#4a1712')
    s += rect(700, 1415, 2300, 600, '#2b0a0e')+p(cale([(1280, 1012), (1420, 1012), (1960, 1420), (1440, 1420)], 6, 95), NN, op=.6)+p(cale([(1500, 990), (1600, 990), (2140, 1400), (1800, 1420)], 6, 96), NN, op=.6)
    return s
def botte(x, y, k, sg=1):
    c = NN; s = p(forme([(-62, -1100, 1), (72, -1100, 1), (66, -640), (54, -520), (-56, -520), (-66, -640)]), c)
    s += p(forme([(-52, -540), (54, -540), (50, -300), (44, -120), (60, -74), (150, -44), (170, -8, 1), (-60, 0, 1), (-62, -60), (-46, -130), (-58, -300)]), c)
    s += p(forme([(-78, -560, 1), (80, -556, 1), (92, -470), (74, -400), (-4, -384), (-76, -410), (-92, -476)]), RN)+p(forme([(-92, -476), (-78, -560, 1), (-60, -559, 1), (-72, -470), (-60, -404), (-76, -410)]), CIEL2)
    s += p(forme([(-58, -300), (-52, -400, 1), (-40, -398, 1), (-44, -300), (-34, -130), (-46, -130)]), BF)+p(forme([(-62, -10, 1), (170, -14, 1), (172, 4, 1), (-62, 6, 1)]), RN)
    return mets(x, y, k, s, kx=k*sg*1.42)
def basque(t):
    v = 9*S(t*1.7); D_ = forme([(520, -80, 1), (1140, -80, 1), (1130, 250), (1110+v, 392, 1), (960+v, 414), (800+v*.8, 400), (690+v*.4, 424), (556-v*.4, 404, 1), (546, 220)]); H_ = forme([(520, -60, 1), (1140, -60, 1), (1150, -420), (1120, -640), (1010, -742), (930, -770), (922, -830), (958, -900), (950, -1010), (890, -1085), (800, -1095), (735, -1030), (722, -920), (752, -840), (746, -776), (640, -742), (540, -650), (500, -420)])      # le bourreau, de dos, quand la caméra se lève
    return p('M520 -90H1140V-40H520Z', NN)+lisere(H_, NN, CIEL3, 7, 5)+lisere(D_, NN, CIEL3, 7, -3)+rect(528, -90, 590, 60, NN)+mets(842, -1010, 9.5, personne(1, NN, CIEL3, RN, .8, .6, False))
def bourreau(t):
    s = dep(640, 0, botte(960, 962, 1.0)); a = 40*(1-rampe(4.95, 5.62, t)**1.6)+13-amorti(t-5.62, 3, 7, 26)
    s += dep(640, 0, g(f'translate(640 60) rotate({a:.2f})', g('translate(0 964)', barre(1100, 23)))+botte(672, 1004, 1.06)+basque(t)); u = t-5.6
    if 0 < u < .9: s += dep(640, 0, ''.join(el(448+sg*(20+130*sort(0, .8, u)*q_), 996-60*q_*sort(0, .5, u)+60*u*u, 9*(1-_f(.3, .9, u)), 6*(1-_f(.3, .9, u)), CIEL3) for sg, q_ in ((-1, .5), (-1, 1), (1, .6), (1, .9), (-1, .75))))
    return s
def lui(t):
    """Il descend, le ruban sur la nuque, et se tient là, dans le soleil. L'odeur part de lui."""
    k = douce(2.95, 3.75, t); return mets(mix(500, 768, k), mix(806, 838, k), 2.9, silhouette_dos(dos=.8*(1-abs(2*k-1)), pw=9*t))
VOL = [(110, 6.62, 2.0, 1, -.5), (250, 6.86, 3.0, 0, .4), (395, 6.55, 2.3, 4, -.3), (520, 6.95, 3.6, 1, .25), (660, 6.68, 2.2, 0, -.45), (800, 6.9, 2.9, 1, .5), (945, 6.6, 2.1, 4, -.2), (1010, 7.0, 2.6, 1, .3), (320, 7.12, 2.0, 1, .35), (590, 7.2, 1.9, 4, -.35), (880, 7.22, 2.0, 0, .2)]
TRIC = 'M-33 5C-27 -7 -15 -12 -9 -16C-4 -25 8 -25 12 -16C20 -12 29 -6 34 4C24 7 14 3 1 8C-12 3 -22 8 -33 5Z'
def chapeau_vole(k, c, lum, det):
    """En l'air, vu de côté : tricorne galonné ou chapeau rond."""
    if k in (0, 4): return p('M-14 -10C-13 -26 -6 -30 1 -29C9 -31 14 -24 15 -10Z', lum)+g('translate(1.1 1.5)', p('M-14 -10C-13 -26 -6 -30 1 -29C9 -31 14 -24 15 -10Z', c))+p(TRIC, lum)+g('translate(1 1.4)', p(TRIC, c))+tr('M-28 1C-21 -7 -13 -11 -7 -13C-2 -20 6 -20 10 -13C17 -10 24 -5 29 0', det, 1.8)
    a, b = TETES[k]; return p(a, lum)+g('translate(1.2 1.6)', p(a, c))+p(b, det)
def envol(t):
    """Ils jettent leurs chapeaux, d'un même élan, devant le soleil."""
    s = ''
    for i, (x, t0, e, k, v) in enumerate(VOL):
        u = t-t0
        if u > 0: s += mets(x+70*v*u, 1010-1400*u+690*u*u, e, chapeau_vole(k, *ENCP[i % 2]), 34*v*S(2.1*u)+20*v)
    return s
def ciel_place(t, k=0):
    """k : 0 le soir de Grasse, 1 le matin de Paris. Le soleil ne bouge pas."""
    q = lambda a, b: teinte(a, b, k); x = -.35*rot(t)
    s = fond(q(CIEL, '#edc4b4'))+dep(x, 0, p('M-900 860V560C-400 500 100 600 640 540S1500 590 2400 530V860Z', q(CIEL2, '#f6e0d3'))+nuages(t, q(CIEL3, '#f9ebe1'), [(120, 250, 320, 30), (960, 160, 300, 30), (1420, 330, 360, 34), (700, 640, 420, 26), (-300, 420, 300, 26)], .85)+nuages(t, q('#9e3632', '#e3b0a0'), [(420, 60, 420, 34), (1300, 90, 320, 30)], .8))
    return s+lueur(SO[0]-rot(t), SO[1], SO[2]*2.4, .8*(1-.5*k))+el(SO[0]-rot(t), SO[1], SO[2], SO[2], PA)
CHEMIN = spline([(768, 560), (816, 500), (880, 560), (1010, 700), (1160, 790), (1330, 720), (1500, 560), (1650, 330), (1720, 40), (1560, -330), (1100, -560), (540, -640), (0, -480), (-330, -120), (-260, 260), (60, 470), (430, 520)], 240)
def grand_ruban(t):
    q = .50*rampe(3.5, 5.3, t)+.50*rampe(5.75, 7.5, t); k = 1+1.1*douce(5.95, 7.05, t); return couche(3, t, voile(onde(tronque(CHEMIN, 0, q), t, 15, 15, ph=2), np.linspace(70, 150, 240)*k, t, graine=5, bouts=(.45, 0), tours=.5+3.1*q)) if q > .004 else ''
def sol_place(t):
    """Tout ce qui tient au sol de la place."""
    vt = lambda x: rampe(3.6+(x-600)/900, 4.1+(x-600)/900, t)*(1 if x < 712 else -1) if x > 0 else rampe(3.4+(700-x)/1500, 4+(700-x)/1500, t)
    s = couche(26, t, horizon(t)); coche = carrosse_dos(t, douce(2.65, 3.25, t)).split('@@')
    s += couche(6, t, rang_chapeaux(t, 742, .62, 71, -1500, 3000, .66, ENCP, vt))+couche(4, t, coche[0]+lui(t)+coche[1])
    for i, (z, y, e) in enumerate(((3.6, 792, .95), (2.9, 850, 1.4), (2.2, 936, 2.1))): s += couche(z, t, rang_chapeaux(t, y, e, 72+i, -900 if i else -1300, 2500, .64, ENCP, vt))
    s += grand_ruban(t)
    s += couche(1.6, t, rang_chapeaux(t, 1075, 3.3, 76, -700, 1900, .66, ENCP, vt))
    s += couche(1.25, t, rang_chapeaux(t, 1290, 5.0, 78, -900, 1900, .7, ENCP, vt))
    s += couche(1, t, dep(620*(1-douce(3.7, 5.1, t)), 0, plateau(t)+bourreau(t))); k = 1-douce(6.0, 7.0, t)
    if t > 6.5: s += envol(t)
    if t > 5.95:
        for i, (y, e) in enumerate(((886, 1.5), (948, 2.2), (1048, 3.2), (1190, 4.6))): s += dep(0, (640+110*i)*k, rang_chapeaux(t, y, e, 86+i, -120, 1230, .66, ENCP, lambda x: .8*(1 if x < 560 else -1)))
    return s
def scene_place(t):
    if t < 2.5: s = plan1(t)
    else:
        q = douce(7.4, 8.4, t); s = ciel_place(t, rampe(7.6, 8.7, t))
        if t < 8.75: s += dep(0, 1500*q, sol_place(t))
    if 2.05 < t < 2.95: s += dos_geant(_f(2.05, 2.95, t))
    if t > 7.6:                                                            # le soleil reste ; la place descend, Paris monte devant lui
        import paris; s += dep(0, 1420*(1-douce(7.7, 8.95, t)), paris.marche_jour(t, ciel=False))
    return s
