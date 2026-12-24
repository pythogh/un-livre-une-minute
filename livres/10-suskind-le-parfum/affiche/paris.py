"""Livre 10 · Paris, la rue aux Fers. De jour, en juillet 1738 (5, 6) ; de nuit, vide, pour le retour (29). Une vraie rue : la caméra descend des toits jusque sous l'étal."""
from base import *
JOUR = dict(ciel='#edc4b4', ciel2='#f6e0d3', nue='#f9ebe1', loin='#c98474', loin2='#b26a5d', mur='#a95648', mur2='#7a3229', toit='#43161a', fen='#35110f', volet=None, sol='#dba493', sol2='#efcdbd', pave='#b97868', omb='#571d1b', clair='#e9b6a4', bache=CA, bois='#4b1b18', bois2='#2a0e0f', lum='#efc3b2')
NUIT = dict(ciel='#26090f', ciel2='#3a1015', nue='#4a181b', loin='#1e080c', loin2='#19070a', mur='#4d191c', mur2='#341014', toit='#120507', fen='#0e0405', volet=None, sol='#3d1417', sol2='#5e2320', pave='#1d080b', omb='#0d0405', clair='#6b2a28', bache='#7a101a', bois='#200a0d', bois2='#120507', lum='#8a3d35')


# ------------------------------------------------------------ la rue : maisons étroites, étals, et tout au fond les arcades du cimetière
Z_ARC = 24
MG = [(4.2, 15, 31), (3.6, 17.5, 32), (4.6, 14, 33), (3.8, 18, 34), (4.4, 15.5, 35)]
MD = [(3.8, 17, 41), (4.6, 14.5, 42), (3.6, 18.5, 43), (4.4, 15, 44), (4.2, 16.5, 45)]
def arcades(cam, P, fond_=NN, feu=0):
    """Le mur du cimetière des Innocents : arcs, grand toit pentu, clocher derrière."""
    f = lambda u, v: (u, v, Z_ARC); s = ''; b = lambda u, v: (u, v, Z_ARC+14)
    s += pave(cam, b, -1.6, 0, 4.4, 19, P['loin'], .1, 201, 2)+mur(cam, b, [(-2, 19), (3.2, 19), (.7, 29)], P['loin2'], .08, 202)+mur(cam, b, [(.55, 28), (.85, 28), (.78, 31.5), (.62, 31.5)], P['loin2'], .01, 203)
    s += ''.join(mur(cam, b, [(u, v+13) for u, v in arche(-.4+i*2.1, .5, 3.2)], P['toit'], .03, 204+i) for i in range(2))
    s += pave(cam, f, -9, 0, 18, 5.6, P['mur2'], .06, 205, 1.5)+mur(cam, f, [(-9, 5.4), (9, 5.4), (8.7, 9.6), (-8.8, 9.7)], P['toit'], .08, 206, 1.5)+pave(cam, f, -9, 5.3, 18, .35, P['mur'], .05, 207)
    for i in range(3): x = -5.2+i*5.2; s += mur(cam, f, [(x-.5, 6.4), (x+.5, 6.4), (x+.5, 7.7), (x, 8.4), (x-.5, 7.7)], P['mur2'], .04, 208+i)
    for i in (-2, -1, 1, 2, 0): s += mur(cam, f, arche(i*3.3, 1.42, 4.5), P['mur'], .05, 212+i, .5)+mur(cam, f, arche(i*3.3+.05, 1.16, 4.2), fond_, .04, 220+i, .5)
    return s
def rang(cam, P, L, X, sg, z0=5, allume=None):
    T = []; z = z0; s = ''
    for l, h, gr in L: T.append((z, l, h, gr)); z += l
    for z, l, h, gr in T[::-1]:
        f = lambda u, v, z=z: (X, v, z+u); c = teinte(P['mur'], P['mur2'], .5+.5*_al(gr, 1)) if sg > 0 else teinte(P['mur2'], P['toit'], .25+.25*_al(gr, 1))
        s += mur(cam, lambda u, v, z=z: (X-sg*1.6*v, h+1.5*v, z+u), [(-.15, 0), (l+.15, 0), (l+.1, 1), (-.1, 1)], P['toit'], .05, gr+3, 1.2)
        s += facade(cam, f, l, h, gr, c, P['toit'] if sg < 0 else P['mur2'], P['fen'], None, P['clair'] if sg > 0 else None, etage=2.7, larg=1.5, bas=3.6, allume=allume)
    return s
PASSANTS = [(random.Random(i).uniform(-3.9, 3.9), 6.6+i*.62+random.Random(i+9).uniform(0, .5), random.Random(i+40).choice((0, 1, 2, 2, 3, 4)), random.Random(i+70).uniform(1.5, 1.72), i) for i in range(24)]
def passant(cam, x, z, k, h, i, t, P, enc):
    X, Y = cam(x, h+.02*S(2.6*t+i), z); e = cam.F/max(.3, cam.d(x, z))/100; c, l, d = enc
    r = f'M-14 22C-34 28 -38 46 -34 70C-24 96 -28 120 -40 {h*100-3:.0f}Q0 {h*100+6:.0f} 40 {h*100-3:.0f}C30 120 26 96 35 70C40 46 36 28 14 22L8 8H-8Z'
    if k == 2: s = p(r, c)+p('M-24 34C-28 60 -22 84 -30 150H-6C-10 100 -8 60 -10 26Z', l, op=.35)
    else: s = p(r, c)+p('M14 22C36 28 40 46 35 70C31 84 28 96 29 110L22 108C20 80 26 44 10 24Z', l, op=.6)
    return mets(X, Y, e, s+personne(k, *((P['ciel2'], PA, RD) if k == 2 else (c, l, d)), 2, 2, False), 1.6*S(1.5*t+i))
def etal_rue(cam, P, x, z, c, gr, plein=1, t=0):
    """Un étal du fond de la rue : table, auvent de toile, paniers."""
    s = ''; sg = 1 if x > 0 else -1; b = lambda u, v: (x+u, v, z)
    for u in (-1, .95): s += pave(cam, b, u, 0, .08, 2.5, P['bois2'], .01, gr)
    s += pave(cam, b, -1.05, 0, 2.1, .82, P['bois2'], .03, gr+1)+p(cam.poly([(x-1.1, .84, z), (x+1.1, .84, z), (x+1.1, .95, z+.9), (x-1.1, .95, z+.9)]), P['bois'])
    if plein:
        r = random.Random(gr)
        for i in range(9): u, w = r.uniform(-.9, .9), r.uniform(.1, .8); X, Y = cam(x+u, .9+.1*w, z+w); e = cam.k(x, z); s += el(X, Y-.07*e, .12*e, .09*e, r.choice((RS, CF, P['ciel2'], RD, BR)))
    y = 2.35; w_ = .04*S(1.6*t+gr)
    return s+p(cam.poly([(x-1.3, y, z-.25), (x+1.3, y+.05, z-.25), (x+1.2, y+.55, z+1), (x-1.2, y+.55, z+1)]), c)+p(cam.poly([(x-1.3, y, z-.25)]+[(x-1.3+i*.26, y-(.24 if i % 2 else .12)+w_, z-.25) for i in range(1, 10)]+[(x+1.3, y+.05, z-.25)]), teinte(c, NO, .35))
def rue(cam, P, t, plein=1, allume=None, feu=0, ciel=True):
    hy = cam.hy; s = '' if not ciel else fond(P['ciel'])+p(f'M-20 {hy+300}V{hy-330:.0f}C260 {hy-420:.0f} 520 {hy-300:.0f} 780 {hy-380:.0f}S1000 {hy-330:.0f} 1110 {hy-390:.0f}V{hy+300}Z', P['ciel2'])+nuages(t, P['nue'], [(300, hy-520, 300, 40), (820, hy-640, 340, 46), (120, hy-760, 260, 30)], .9)
    if ciel and plein: import place as Z; s = fond('#edc4b4')+dep(0, hy-430, Z.ciel_place(20, 1))      # le même soleil qu'à Grasse
    s += p(cam.poly([(-30, 0, cam.z+.3), (30, 0, cam.z+.3), (30, 0, 60), (-30, 0, 60)]), P['sol'])
    s += arcades(cam, P)+rang(cam, P, MG, -5.4, 1, 3, allume)+rang(cam, P, MD, 5.4, -1, 3, allume)
    s += p(cam.poly([(5.4, 0, cam.z+.4), (5.4, 0, Z_ARC), (1.6, 0, Z_ARC), (.6, 0, cam.z+.4)]), P['omb'], op=.75)+p(cam.poly([(-5.4, 0, cam.z+.4), (-5.4, 0, Z_ARC), (-3, 0, Z_ARC), (-3.6, 0, cam.z+.4)]), P['sol2'], op=.8)
    s += paves(cam, -5, 5, cam.z+.6, Z_ARC, P['pave'], 9, 230)
    E_ = [(-4.1, 18, RS), (4.0, 16.5, BR), (-4.0, 13.4, CF), (4.1, 11.6, RD), (-4.1, 9.2, BR), (4.1, 7.4, RS)]
    Q = [(z, 'e', (x, c)) for x, z, c in E_]+([(q[1], 'p', q) for q in PASSANTS if abs(q[0]) < 2.75] if plein else [])
    enc = [(P['toit'], P['lum'], RM), (CF, P['lum'], RM), (BN, P['lum'], RM), (RM, P['lum'], NO), (P['bois'], P['lum'], RD)]
    for z, g_, q in sorted(Q, key=lambda a: -a[0]):
        if cam.d(0, z) < .7: continue
        if g_ == 'e': s += etal_rue(cam, P, q[0], z, q[1] if plein else teinte(q[1], NUIT['mur2'], .8), int(z*10), plein, t)
        else: X = q[0]+.12*S(.7*t+q[4]); s += p(cam.poly([(X-.22, 0, z), (X+.22, 0, z), (X+1.5, 0, z-1.0), (X+1.2, 0, z-1.1)]), P['omb'], op=.6)+passant(cam, X, *q[1:], t, P, enc[q[4] % 5])
    return s


# ------------------------------------------------------------ l'étal aux poissons, au premier plan
ZT = 3.1                                                               # le bord de la table
def pente(u, v): return (u, .84+.34*v, ZT+1.05*v)
def poisson(cam, u, v, l, a, c, c2, gr, t=0):
    """Un poisson couché sur la table en pente : ventre clair, dos sombre, queue, œil rond."""
    ca, sa = C(a), S(a); f = lambda x, y: pente(u+(x*ca-y*sa)*l, v+(x*sa+y*ca)*l)
    corps = [(.5, 0), (.36, .10), (.1, .165), (-.18, .12), (-.36, .035), (-.52, .13, 1), (-.47, 0), (-.52, -.13, 1), (-.36, -.035), (-.18, -.10), (.1, -.14), (.36, -.09)]
    P = lissage(corps, 5); q = lambda L: cam.poly([f(x, y) for x, y in L]); omb = cam.poly([pente(u+(x*ca-y*sa)*l+.02, v+(x*sa+y*ca)*l-.05) for x, y in P])
    s = p(omb, NO, op=.5)+p(q(P), c2)+p(q(lissage([(.5, 0), (.36, .10), (.1, .165), (-.18, .12), (-.36, .035), (-.52, .13, 1), (-.45, .01), (-.2, .02), (.1, .03), (.3, .01)], 5)), c)
    return s+p(q([(.30, .07), (.27, 0), (.30, -.07), (.285, 0)]), NO)+p(q([(.40+.022*C(i), .025+.022*S(i)) for i in range(6)]), NO)
def dessous(cam): return cam.y < 2.36-.29*(ZT-.7-cam.z)      # la toile monte vers le fond : on passe dessous quand elle est vue par la tranche
def bache(cam, t, P, dessus=True):
    """La toile rouge de l'étal : tendue, elle pend au milieu, son bord ondule."""
    y0, y1 = 2.5, 3.15; r = lambda u: -.16*(1-(u/2.6)**2)+.035*S(2.2*u+1.7*t); U = [-2.6+i*.26 for i in range(21)]
    av = [(u, y0+r(u), ZT-.7) for u in U]; ar = [(u, y1+r(u)*.5, ZT+1.7) for u in U]; pend = [(u, y0+r(u)-.30-.05*S(3.1*u+2*t)-(.07 if i % 2 else 0), ZT-.72) for i, u in enumerate(U)]
    sous = dessous(cam); c = P['bache']; s = p(cam.poly(av+ar[::-1]), teinte(c, NN, .55) if sous else c)
    for i in range(0, 20, 3): s += p(cam.poly([av[i], av[i+1], ar[i+1], ar[i]]), teinte(c, NN, .7) if sous else (CV if c == CA else teinte(c, CV, .2)), op=.8)
    s2 = p(cam.poly(av+pend[::-1]), teinte(c, NN, .12))+''.join(p(cam.poly([av[i], av[i+1], pend[i+1], pend[i]]), teinte(c, CV, .55) if c == CA else teinte(c, CV, .2), op=.8) for i in range(0, 20, 3))
    return s, s2
def bache_ecran(cam, t):
    """Le contour de la bâche à l'écran : le foulard de la place vient s'y poser."""
    y0 = 2.5; U = [-2.6+i*.26 for i in range(21)]; r = lambda u: -.16*(1-(u/2.6)**2)+.035*S(2.2*u+1.7*t)
    B = [cam(u, y0+r(u)-.30, ZT-.72) for u in U]+[cam(u, 3.15+r(u)*.5, ZT+1.7) for u in U[::-1]]; return B
def ballot(c=PA, omb=RS, pli=RD, t=0, vannerie=RM, vf=RN, vl=RD, osier=True, lum=1):
    """Un nouveau-né dans son panier : des langes, rien d'autre. Centre du fond en (0, 0), 200 de large. Le linge respire."""
    b = 3*S(t*2.3)
    if not osier: return langes(c, omb, pli, t, lum)
    s = p(forme([(-104, -58, 1), (-90, -10), (-60, 2), (60, 2), (92, -10), (106, -60, 1), (60, -70), (-60, -68)]), vf)
    s += p(forme([(-84, -58), (-80, -92-b), (-46, -118-b), (0, -116-b*1.4), (40, -126-b), (78, -100), (90, -62), (40, -44), (-40, -42)]), c)
    s += p(forme([(-84, -58), (-60, -72), (-20, -62), (20, -76), (90, -62), (40, -44), (-40, -42)]), omb)+p(forme([(28, -122-b), (62, -112-b*.5), (74, -92), (56, -78), (34, -84), (24, -102)]), omb)+p(forme([(36, -112-b), (58, -104), (62, -92), (50, -84), (38, -90)]), pli)
    s += p(forme([(-46, -116-b), (-20, -98), (4, -72), (-10, -70), (-34, -92)]), omb)
    f = 'M-106 -62C-98 -20 -88 0 -60 4H60C90 0 98 -20 108 -64C60 -40 -60 -40 -106 -62Z'; s += p(f, vannerie)+clip(f, ''.join(p(cale([(-120+i*22, -70+(j % 2)*0+j*19), (-108+i*22, -70+j*19), (-106+i*22, -60+j*19), (-118+i*22, -60+j*19)], 1.5, i*7+j), vl if (i+j) % 2 else vf) for i in range(12) for j in range(4)))
    return s+p('M-110 -66C-60 -40 60 -40 112 -68L110 -56C60 -28 -60 -28 -107 -54Z', vl)
def langes(c, omb, pli, t, lum=1):
    """Le même linge, posé à même le pavé, sur un peu de paille, parmi les restes de poisson."""
    b = 3*S(t*2.3); D_ = lambda a: teinte(NN, a, lum); s = ''.join(p(f'M{x-34} {y}Q{x} {y-9-4*_al(3, i)} {x+38} {y-3}L{x+37} {y+2}Q{x} {y-4} {x-34} {y+4}Z', D_((RD, RM, RV)[i % 3])) for i, (x, y) in enumerate((-120+i*27, 2+7*_al(1, i)) for i in range(10)))
    s += p(forme([(-84, -58), (-80, -92-b), (-46, -118-b), (0, -116-b*1.4), (40, -126-b), (78, -100), (92, -62), (100, -26), (80, 0), (0, 6), (-84, 2), (-104, -18)]), c)
    s += p(forme([(-104, -18), (-60, -36), (0, -22), (60, -40), (98, -30), (80, 0), (0, 6), (-84, 2)]), omb)+p(forme([(-84, -58), (-30, -58), (30, -34), (70, -4), (40, 3), (0, -14), (-50, -36)]), teinte(omb, pli, .4))
    s += p(forme([(28, -122-b), (62, -112-b*.5), (74, -92), (56, -78), (34, -84), (24, -102)]), omb)+p(forme([(36, -112-b), (58, -104), (62, -92), (50, -84), (38, -90)]), pli)
    s += p(forme([(-46, -116-b), (-20, -98), (4, -72), (-10, -70), (-34, -92)]), omb)
    for x, y, a, k in ((-168, 4, -8, 1), (150, 8, 172, .9)): s += g(f'translate({x} {y}) rotate({a}) scale({k})', p(forme([(44, 0, 1), (30, -13), (4, -14), (-8, -2), (4, 9), (28, 8)]), D_(RD))+p('M-8 -2L-46 -4L-58 -14L-54 -2L-60 10L-46 1Z', D_(RL))+''.join(tr(f'M{-16-i*8} -8V5', D_(RL), 3) for i in range(4))+el(31, -4, 3, 3, NO))
    return s
def odeur3(cam, pts, w, t, cols, gr, q0=0, q1=1, op=1, a=10):
    P = spline([cam(*q) for q in pts], 80); K = np.interp(np.linspace(0, 1, 80), np.linspace(0, 1, len(pts)), [min(cam.F/max(.3, cam.d(q[0], q[2])), 900) for q in pts]); P = tronque(P, q0, q1); return voile(onde(P, t, a, 7, ph=gr), w*K, t, cols, 5, gr, .38, op=op)
ROSES, CIRES, PIERRES, BRUNS = (RS, RL, RV, RL, PA), (PA, RL, '#f3d9cb', PA, RS), (RM, RD, RB, RM, RD), (BR, '#c85a45', BF, BR, RD)


def cam5(t):
    q = .5*rampe(8.5, 12.5, t)+.5*(1-(1-_f(8.6, 12.5, t))**1.6)*rampe(8.4, 9.4, t); y = mix(12.2, .46, q); z = mix(-3.2, 1.95, rampe(8.6, 12.9, t)); return Cam(.0, y, z+.02*(t-8), mix(430, 560, rampe(8.6, 11.8, t)), 1000)
def etal(cam, t, P, plein=1, ombre=1):
    """Tout l'étal, du dessous à la bâche."""
    D = P['bois2']; s = ''; tab = lambda u0, u1, v0, v1: cam.poly([pente(u0, v0), pente(u1, v0), pente(u1, v1), pente(u0, v1)])
    for u in (-2.3, 2.2): s += p(cam.poly([(u, 0, ZT+1.6), (u+.11, 0, ZT+1.6), (u+.11, 3.1, ZT+1.6), (u, 3.1, ZT+1.6)]), D)
    dessus, frange = bache(cam, t, P)
    s += dessus if dessous(cam) else ''
    sousl = rampe(1.25, .55, cam.y) if 0 else 1-_f(.5, 1.2, cam.y)
    if ombre: s += p(cam.poly([(-2.5, 0, ZT-.75), (2.4, 0, ZT-.8), (2.6, 0, ZT+1.5), (-2.4, 0, ZT+1.5)]), P['omb'])+p(cam.poly([(-2.2, 0, ZT-.35), (2.1, 0, ZT-.4), (2.3, 0, ZT+1.2), (-2.2, 0, ZT+1.2)]), NN, op=.72)
    # les marchandes, derrière l'étal : des jupes, des tabliers
    if plein:
        for i, (u, k, c, l) in enumerate(((-1.25, 2, CF, RD), (.35, 2, RM, RS), (1.5, 3, BN, RD))):
            X = u+.05*S(1.4*t+i*2); z = ZT+1.45; X_, Y_ = cam(X, 1.62+.012*S(3*t+i), z); e = cam.k(X, z)/100
            s += p(cam.poly([(X-.22, 1.40, z), (X-.40, 1.0, z), (X-.46, .1, z), (X+.46, .1, z), (X+.42, 1.0, z), (X+.22, 1.40, z)]), c)+p(cam.poly([(X-.17, 1.05, z-.01), (X-.24, .16, z-.01), (X+.20, .14, z-.01), (X+.15, 1.05, z-.01)]), l, op=.75)
            s += mets(X_, Y_, e, p(EPAULES, c)+personne(k, *((P['ciel2'], PA, RD) if k == 2 else (c, l, RM)), 2, 2, False), 2*S(1.7*t+i))
            for sg in (-1, 1): s += p(cam.poly([(X+sg*.16-.11, 0, z-.1), (X+sg*.16+.11, 0, z-.1), (X+sg*.16+.08, .1, z-.1), (X+sg*.16-.08, .1, z-.1)]), P['toit'])
    for u in (-1.75, 1.62): s += p(cam.poly([(u, 0, ZT+.95), (u+.12, 0, ZT+.95), (u+.12, 1.1, ZT+.95), (u, 1.1, ZT+.95)]), D)
    bb = ''
    if plein:
        X, Y = cam(0, 0, ZT+.42); e = cam.k(0, ZT+.42)*.62/200; bb = el(X, Y, 120*e, 16*e, NN)+mets(X, Y, e, ballot(t=t, osier=False))
        for u, z, k, c in ((-1.15, ZT+.5, .5, RB), (1.12, ZT+.62, .56, BN)):    # paniers et baquet voisins
            f = lambda a, b, z=z, u=u: (u+a, b, z); s += mur(cam, f, [(-k*.55, .34), (k*.55, .34), (k*.42, 0), (-k*.42, 0)], c, .02, int(u*9)+300)+mur(cam, f, [(-k*.58, .34), (k*.58, .34), (k*.55, .39), (-k*.55, .39)], RD, .012, int(u*9)+301)
    s += bb
    if cam.y > .84: s += p(tab(-1.95, 1.9, 0, 1), P['bois'])+''.join(p(tab(-1.95, 1.9, v, v+.025), D) for v in (.25, .5, .75))
    if plein and cam.y > .86:
        L = [(-1.62, .72, .62, .2), (-1.0, .70, .66, -.15), (-.32, .74, .6, .1), (.36, .72, .66, -.1), (1.02, .74, .6, .15), (1.58, .7, .5, -.2), (-1.35, .32, .7, -.12), (-.62, .30, .72, .1), (.12, .34, .66, -.08), (.82, .30, .72, .12), (1.45, .30, .56, -.15)]
        for i, (u, v, l, a) in enumerate(L): s += poisson(cam, u, v, l, a+(PI if i % 3 == 1 else 0), (RM, BF, RB)[i % 3], (RL, RS, PA)[i % 3], i)
    s += mur(cam, lambda u, v: (u, v, ZT), [(-1.98, .84), (1.94, .84), (1.94, .70), (-1.98, .70)], teinte(P['bois'], P['lum'], .25), .015, 310)+mur(cam, lambda u, v: (u, v, ZT), [(-1.98, .855), (1.94, .855), (1.94, .825), (-1.98, .825)], P['lum'], .01, 311)
    for u in (-1.9, 1.76): s += pave(cam, lambda a, b: (a, b, ZT+.02), u, 0, .14, .72, D, .012, int(u*10)+320)
    for u in (-2.45, 2.32): s += p(cam.poly([(u, 0, ZT-.66), (u+.10, 0, ZT-.66), (u+.10, 2.62, ZT-.66), (u, 2.62, ZT-.66)]), D)
    s += ('' if dessous(cam) else dessus)+frange
    if plein:                                                         # une balance pendue à la barre
        X, Y = cam(1.35, 2.2, ZT-.6); e = cam.k(1.35, ZT-.6)/333; s += mets(X, Y, e, tr('M0 -60V20M-60 24L0 10L60 24M-60 24L-84 92M-60 24L-36 92M60 24L84 92M60 24L36 92', D, 4)+p('M-92 92H-28Q-60 122 -92 92ZM28 92H92Q60 122 28 92Z', RM), 4*S(t*2))
    return s


def voiles6(cam, t):
    """Les odeurs du marché frôlent tout, sauf le panier : elles l'évitent."""
    q = lambda a, d=2.0: rampe(a, a+d, t); z = ZT+.35; s = ''
    for i, (pts, w, c, a) in enumerate((([(-3.2, 1.0, z+.5), (-1.7, .66, z), (-.75, .60, z), (0, .74, z-.1), (.8, .60, z), (1.7, .62, z), (3.0, .4, z)], .17, ROSES, 11.5),
                                        ([(3.2, .1, z-.4), (1.7, .30, z-.3), (.85, .20, z-.35), (.45, -.02, z-.75), (-.45, -.03, z-.8), (-.9, .22, z-.4), (-1.6, .30, z-.3), (-3.2, .6, z)], .15, BRUNS, 11.9),
                                        ([(-3, .1, z), (-1.5, .16, z), (-.72, .30, z), (-.55, .66, z), (-.1, .79, z), (.5, .70, z), (.8, .36, z), (1.4, .20, z), (3, .3, z)], .12, CIRES, 12.3))): s += odeur3(cam, pts, w, t, c, i+3, 0, q(a, 1.9), .95)
    return s
def panier(cam, t): X, Y = cam(0, 0, ZT+.42); e = cam.k(0, ZT+.42)*.62/200; return mets(X, Y, e, ballot(t=t, osier=False))
def marche_jour(t, ciel=True):
    c = cam5(t); s = rue(c, JOUR, t, ciel=ciel)+etal(c, t, JOUR)
    s += groupe(rect(-10, -10, 1100, 1400, CN), .34*(1-_f(.5, .9, c.y)))+groupe(panier(c, t), 1-_f(.5, .9, c.y))+(voiles6(c, t) if t > 11.4 else '')
    return s
def scene_marche(t): return marche_jour(t)
