"""Germinal, planches 1 à 5, deuxième direction : un grand soleil d'hiver qui ne bouge pas, une couleur franche, des silhouettes.
   python3 livres/12-zola-germinal/affiche/acte1.py [rouge|neige] [numéros]  →  out/germinal/<ton>-pNN.jpg"""
from commun import *
from marche import en_marche, jambes
SX, SY, SR = 540, 452, 212                                        # le soleil : même place, même taille sur les cinq planches
HZ = 760
TONS = dict(
 rouge=dict(ciel='#cf4a2d', n1='#c03f26', n2='#df6440', n3='#e98055', anneaux=('#dd5f3b', '#e98055', '#f4a877'), soleil='#fdf0da', loin='#b23a24', moyen='#8c2c20', mine='#2b1217', pan='#431a1c', vitre='#f4a877',
            sol=['#f0a673', '#e28556', '#cf6840', '#b04c30', '#8a3626'], sol2=['#e6935f', '#d27348', '#ba5535', '#984029', '#742c22'], route=['#fdf0da', '#fbdcb6', '#f6c494', '#eca878', '#d98a5e'], bord='#8c2c20', herbe=('#5a1e1d', '#a53f29', '#f0a673'),
            noir='#1d0d11', filet='#fbdcb6', ombre='#5a1e1d', op=.80, puits=['#f4a877', '#e98055', '#d9593a', '#b9412a', '#943022', '#6e241e', '#4c1a1b', '#331317', '#210d12']),
 neige=dict(ciel='#c3ced0', n1='#b2c0c4', n2='#d3dbda', n3='#e4e6e0', anneaux=('#d6cfc8', '#e2b7a4', '#e88f74'), soleil='#dc452b', loin='#9db0b7', moyen='#6d848f', mine='#15181e', pan='#2a3038', vitre='#dc452b',
            sol=['#f6f3ea', '#eceae2', '#e0e2dd', '#d0d6d5', '#bcc6c9'], sol2=['#e6e5de', '#dadedb', '#ccd4d4', '#bac5c9', '#a5b3b9'], route=['#fbd9c8', '#f3e6da', '#f6f1e6', '#f3f0e8', '#ebebe5'], bord='#93a5ac', herbe=('#39444e', '#7d929b', '#f6f3ea'),
            noir='#12151b', filet='#ef8a6e', ombre='#5b7280', op=.78, puits=['#e88f74', '#dc6a4d', '#b9a9a8', '#93a5ac', '#6d848f', '#4e626d', '#37454f', '#242d35', '#161b21']))
T = TONS['rouge']


def nuage(x, y, l, e, c): return p(poly(lissage([(x-l, y, 1), (x-l*.5, y-e*.7), (x+l*.05, y-e), (x+l*.55, y-e*.55), (x+l, y+3, 1), (x+l*.4, y+e*.4), (x-l*.3, y+e*.3)], 8)), c)


def ciel():
    s = fond(T['ciel']); r = random.Random(3)
    s += p(poly(lissage([(-20, -20, 1), (1100, -20, 1), (1100, 150, 1), (820, 196), (520, 150), (240, 205), (-20, 160, 1)], 8)), T['n1'])
    s += p(poly(lissage([(-20, 560, 1), (220, 520), (520, 566), (840, 515), (1100, 556, 1), (1100, HZ+5, 1), (-20, HZ+5, 1)], 8)), T['n2'])
    for R_, c in zip((332, 288, 250), T['anneaux']): s += el(SX, SY, R_, R_, c)
    s += el(SX, SY, SR, SR, T['soleil'])
    for x, y, l, e, c in [(130, 96, 260, 24, T['n2']), (900, 236, 300, 26, T['n2']), (150, 372, 230, 20, T['n3']), (985, 420, 200, 16, T['n3']), (96, 520, 170, 13, T['n3'])]: s += nuage(x, y, l, e, c)
    for _ in range(26): x, y, l = r.uniform(-60, 1000), r.uniform(30, 700), r.uniform(50, 170); s += '' if math.hypot(x+l/2-SX, y-SY) < 350 else tr(f'M{x:.0f} {y:.0f}h{l:.0f}', T['n3'], 3, .8)
    return s


def pays():
    """Le pays noir au loin : terrils, cheminées, rangées de maisons toutes pareilles."""
    s = p(poly(lissage([(-20, HZ+4, 1), (-20, 690, 1), (60, 650), (130, 596), (165, 590), (300, 690), (420, HZ+4, 1)], 6)), T['loin'])+p(poly(lissage([(690, HZ+4, 1), (850, 660), (905, 622), (940, 620), (1100, 716, 1), (1100, HZ+4, 1)], 6)), T['loin'])
    for x, h, l in ((236, 178, 11), (268, 140, 9), (1012, 200, 12)): s += p(f'M{x-l} {HZ}L{x-l*.7} {HZ-h}H{x+l*.7}L{x+l} {HZ}Z', T['loin'])+nuage(x+70, HZ-h-16, 78, 15, T['n1'])
    for x0, n in ((-14, 9), (800, 8)):
        for i in range(n): x = x0+i*36; s += p(f'M{x} {HZ+4}V{HZ-30}l18 -20l18 20V{HZ+4}ZM{x+23} {HZ-34}v-22h8v28Z', T['moyen'])+p(f'M{x+9} {HZ-20}h8v10h-8Z', T['vitre'], op=.8)
    return s


def mine():
    """La mine à contre-jour : la grande roue est au milieu du soleil."""
    n, a = T['mine'], T['pan']; s = ''
    s += tr(f'M{SX} {SY}L812 {HZ-70}M{SX+34} {SY+12}L842 {HZ-70}', n, 5)
    for x0, x1, x2, x3 in ((414, 430, 500, 512), (650, 666, 568, 580)): s += p(f'M{x0} {HZ}L{x2} 540H{x3}L{x1} {HZ}Z', n)
    s += tr('M437 706H643M462 646H618M484 592H596M437 706L618 646M643 706L462 646M462 646L596 592M618 646L484 592', n, 8)
    s += p('M470 524H610V546H470Z', n)+p('M486 546L520 470H532L508 546ZM594 546L560 470H548L572 546Z', n)
    s += el(SX, SY, 92, 92, 'none', n, 15)+el(SX, SY, 74, 74, 'none', n, 3)+el(SX, SY, 15, 15, n)
    for i in range(10): b = i*math.tau/10+.16; s += tr(f'M{SX+12*math.cos(b):.1f} {SY+12*math.sin(b):.1f}L{SX+86*math.cos(b):.1f} {SY+86*math.sin(b):.1f}', n, 5)
    s += p(f'M318 {HZ+6}V668L352 640H452V{HZ+6}Z', n)+p(f'M628 {HZ+6}V640H756L800 674V{HZ+6}Z', n)+p(f'M352 640L402 604L452 640Z', a)+p('M628 640L692 598L756 640Z', a)
    s += p(f'M780 {HZ+6}V690H876V{HZ+6}Z', n)+p('M780 690L828 662L876 690Z', a)+p(f'M716 616L722 424H752L758 616Z', n)+p('M716 432H758V416H716Z', n)
    s += p(poly(lissage([(722, 412, 1), (742, 372), (800, 344), (880, 338), (960, 310), (1100, 300, 1), (1100, 352, 1), (985, 360), (890, 386), (800, 388), (752, 412, 1)], 8)), T['n1'])
    for x, y in ((344, 676), (376, 676), (408, 676), (344, 712), (408, 712), (662, 676), (694, 676), (726, 676), (694, 712), (812, 712), (842, 712)): s += p(f'M{x} {y}v-13q7 -8 14 0v13Z', T['vitre'])
    s += p(f'M494 {HZ+6}V706Q540 662 586 706V{HZ+6}Z', T['noir'])
    return s


def sol(route=True):
    """La plaine gelée : les sillons filent vers la mine."""
    s = p(f'M-10 {HZ}H1100V1400H-10Z', T['sol'][2]); F = (540, HZ-34); Y = [HZ, 800, 868, 972, 1130, 1400]; u_ = lambda u, y: 540+u*(y-F[1])
    for b in range(5):
        for i in range(-60, 61): s += p(poly([(u_(i*.15, Y[b]), Y[b]), (u_((i+1)*.15, Y[b]), Y[b]), (u_((i+1)*.15, Y[b+1]+1), Y[b+1]+1), (u_(i*.15, Y[b+1]+1), Y[b+1]+1)]), T['sol' if i % 2 else 'sol2'][b]) if abs(i*.15*(Y[b]-F[1])) < 640 or abs(i*.15*(Y[b+1]-F[1])) < 640 else ''
    if route:
        for b in range(5): s += p(poly([(u_(-.30, Y[b]), Y[b]), (u_(.30, Y[b]), Y[b]), (u_(.30, Y[b+1]+1), Y[b+1]+1), (u_(-.30, Y[b+1]+1), Y[b+1]+1)]), T['route'][b])
        for a in (-.17, .17):
            for b in range(5): s += p(poly([(u_(a-.022, Y[b]), Y[b]), (u_(a+.022, Y[b]), Y[b]), (u_(a+.022, Y[b+1]+1), Y[b+1]+1), (u_(a-.022, Y[b+1]+1), Y[b+1]+1)]), T['sol'][min(4, b+1)])
    r = random.Random(12)
    for _ in range(330):
        y = HZ+10+(r.random()**1.5)*620; k = (y-HZ)/630; sg = r.choice((-1, 1)); bord = r.random() < .5 and route
        x = 540+sg*(.30*(y-F[1])+r.uniform(-3, 22*k+5)) if bord else 540+sg*r.uniform(.36*(y-F[1]), 620); l = 8+34*k; c = T['herbe'][0 if r.random() < .45 else 1] if bord or r.random() < .6 else T['herbe'][2]
        s += tr(f'M{x:.0f} {y+3:.0f}q{l*.15:.0f} {-l*.6:.0f} {l*.7:.0f} {-l*.75:.0f}', c, 1.8+2.6*k)
    return s


def ombre(x, y, t, fig, long=1.7):
    """L'ombre portée : la même silhouette, couchée vers nous, dans l'axe du soleil."""
    d = math.hypot(x-540, y-(HZ-34)); ux, uy = (x-540)/d, (y-(HZ-34))/d; e = t/138; L = e*long
    return f'<g transform="matrix({e*1.05:.4f} 0 {-ux*L:.4f} {-uy*L:.4f} {x:.1f} {y:.1f})" opacity="{T["op"]}">{fig}</g>'


def lui(sol_=1010, t=196, cycle=.12):
    f = etienne(0, 0, 138, cycle=cycle, m=1, noir=T['ombre'], filet=None)
    return ombre(540, sol_, t, f)+etienne(540, sol_, t, cycle=cycle, m=1, noir=T['noir'], filet=T['filet'], larg=3.4)


def p1(): return ciel()+pays()+mine()+sol()+lui()


def p2():
    s = ciel()+pays()+mine()+sol()+lui(); r = random.Random(37); z = 292; k = 0; F = HZ-34
    while z < 640:
        t = .78*z; pas = t*.30; vide = 46+.17*z; q = min(1, (z-292)/300); nv = teinte(T['pan'], T['noir'], q); x = 540-pas*22+(k % 2)*pas*.5; L = []
        while x < 1160+t*.2:
            u = x+r.uniform(-.09, .09)*t
            if -80 < u < 1160 and abs(u-540) > vide+t*.1: L.append((u, r.uniform(-.05, .05)*t, r.choice((.70, .88, .93, 1, 1.03, 1.08))))
            x += pas
        r.shuffle(L)
        for u, dy, h in L: s += g(f'translate({u:.1f} {HZ+z+dy:.1f}) rotate({r.uniform(-2.5, 2.5):.1f})', dos(r, t*h, nv, T['filet'], 2+2.2*q, r.choice(['pic', 'barre', 'pelle', None, None, None, None]) if z < 520 else None))
        z *= 1.15; k += 1
    return s


QUATORZE = [(u, z) for z, us in ((92, (-3.15, -1.45, 1.45, 3.15)), (176, (-1.62, -.60, .60, 1.62)), (292, (-1.42, -.70, .70, 1.42)), (452, (-.68, .68))) for u in us]
def pioche(n, casquette=False, pen=0):
    """Une pioche plantée par le manche, 138 de haut : de loin, une croix."""
    o = tr('M0 2V-128', n, 7)+p('M-44 -108Q-24 -127 -7 -128V-136H7V-128Q24 -127 44 -108Q22 -117 7 -116H-7Q-22 -117 -44 -108Z', n)
    if casquette: o += p(poly(lissage([(-15, -131, 1), (-16, -139), (-8, -147), (6, -148), (16, -142), (17, -134), (15, -131, 1)], 6)), n)
    return g(f'rotate({pen})', o)


def p3():
    """La foule a disparu. Il reste quatorze pioches plantées dans la plaine."""
    s = ciel()+pays()+mine()+sol(); r = random.Random(9); F = HZ-34; n = T['noir']
    for i, (u, z) in enumerate(QUATORZE):
        y = HZ+z; x = 540+u*(y-F); t = .56*z+44; pen = r.uniform(-7, 7); cap = False; f = pioche(n, cap, pen)
        s += ombre(x, y, t, pioche(T['ombre'], cap, pen), 1.25)+g(f'translate({x+2.4:.1f} {y-1.6:.1f}) scale({t/138:.3f})', f.replace(n, T['filet']))+g(f'translate({x:.1f} {y:.1f}) scale({t/138:.3f})', f)
        for k in range(5): l = t*.10*r.uniform(.7, 1.4); s += tr(f'M{x+(k-2)*t*.05:.1f} {y+3:.1f}q{l*.1:.1f} {-l*.7:.1f} {l*.6*(1 if k > 1 else -1):.1f} {-l:.1f}', T['herbe'][0], 2+t*.006)
    return s


def houille(d, graine, tons, choix):
    """Une masse de charbon taillée à facettes. choix(x, y, r) donne le ton."""
    from scipy.spatial import Delaunay
    r = random.Random(graine); a = np.array([(x*62+r.uniform(-26, 26)+31*(y % 2), y*54+r.uniform(-22, 22)) for y in range(-2, 28) for x in range(-2, 20)]); o = ''
    for t in Delaunay(a).simplices: q = a[t]; m = q.mean(0); c = tons[int(max(0, min(len(tons)-1, choix(m[0], m[1], r))))]; o += p(poly(q), c, c, 1)
    return clip(d, o)


def p4():
    """Il monte sur le terril, de profil, contre le vent. Le soleil n'a pas bougé."""
    s = ciel()+pays()+p(f'M-10 {HZ}H1100V1400H-10Z', T['sol'][3]); pente = lambda x: 664-.30*(x-540)+10*math.sin(x/90)
    crete = [(x, pente(x)) for x in range(-40, 1140, 20)]; P_ = T['puits']
    s += houille(poly([(-40, 1420)]+crete+[(1140, 1420)]), 9, [teinte(T['noir'], T['mine'], .5), T['mine'], T['pan'], P_[5], P_[4], P_[3]], lambda x, y, r: 4.7-(y-pente(x))/92+r.uniform(-1.6, 1.6)-abs(x-560)/420+(1.6 if r.random() < .16 else 0)+(.6 if y > 1000 else 0))
    s += fil([(x, y+1) for x, y in crete], T['filet'], 4) if 0 else ''
    r = random.Random(2)
    for _ in range(46): x = r.uniform(0, 1080); y = pente(x)+3; l = r.uniform(12, 34); s += tr(f'M{x:.0f} {y:.0f}q{-l*.1:.0f} {-l*.6:.0f} {-l*.7:.0f} {-l*.8:.0f}', T['noir'], 3)
    def habit(q):
        n = T['noir']; o = ''
        a, b = q['bras']; bras = lambda b, c: tr('M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in (b['epaule'], b['coude'], b['poignet'])), c, 8.6)+el(*b['main'], 3.4, 3.8, c)
        o += bras(b, n)+p(poly(lissage([(-4, -115), (-10.5, -109), (-12, -96), (-10.5, -76), (-11.5, -50, 1), (12, -50, 1), (11, -74), (12.5, -92), (9.5, -108), (4, -115)], 7)), n)
        o += p(poly(lissage([(-5, -112, 1), (-7.6, -121), (-8.2, -130), (7, -131.5), (7.8, -127), (10.6, -122.6), (8, -120.6), (7.6, -115.5), (3.6, -112, 1)], 5)), n)+p(poly(lissage([(-9.4, -127.4, 1), (-10, -133), (-5, -138), (3, -138.6), (8, -134), (12.4, -129.4, 1), (11.8, -127.4, 1), (6, -127.6, 1)], 6)), n)
        return o+p(poly(lissage([(-2, -74), (0, -63), (9, -60), (17, -64), (17, -74), (8, -78)], 6)), n)+p('M7 -77L2 -84L9 -80L15 -85L13 -76Z', n)+bras(a, n)
    x, f = en_marche(1.0, 300, 830, 0, 3.4, 0, 262, costume=habit, c=T['noir'])
    s += g(f'translate({SX-x:.1f} {pente(SX)+5:.1f})', g('translate(-4 -2)', f.replace(T['noir'], T['anneaux'][2]))+f)
    return s


def p5():
    """Du fond du puits : le soleil est devenu l'ouverture, tout en haut. Ils descendent, minuscules."""
    P_ = T['puits']; r = random.Random(14); s = fond(P_[-1])
    N = 30; R_ = [SR]
    while R_[-1] < 1300: R_.append(R_[-1]*1.13+8)
    G = [[(SX+(q*(1+r.uniform(-.045, .045) if i else 1))*math.cos((j+.5*(i % 2))*math.tau/N+(r.uniform(-.05, .05) if i else 0)), SY+(q*(1+r.uniform(-.04, .04) if i else 1))*math.sin((j+.5*(i % 2))*math.tau/N)) for j in range(N)] for i, q in enumerate(R_)]
    couche = [r.choice((-.5, .2, .9)) for _ in R_]
    for i in range(len(R_)-1):
        for j in range(N):
            a, b, c, d = G[i][j], G[i][(j+1) % N], G[i+1][j], G[i+1][(j+1) % N]; tri = ((a, b, c), (b, d, c)) if i % 2 == 0 else ((a, b, d), (a, d, c))
            for t in tri:
                my = sum(q[1] for q in t)/3; k = i*.72+(couche[i]+r.uniform(-.75, .75))*min(1, .25+i*.3)+(.9 if my < SY else -.35); c_ = P_[int(max(0, min(8, k)))]; s += p(poly(t), c_, c_, 1.2)
    s += el(SX, SY, SR+3, SR+3, T['soleil'])
    n = T['noir']; y = SY+72; s += p(f'M{SX-SR-46} {SY-150}H{SX+SR+46}V{SY-128}H{SX-SR-46}Z', n)+tr(f'M{SX-60} {SY-130}L{SX} {SY-86}L{SX+60} {SY-130}', n, 7)+el(SX, SY-104, 24, 24, n)+el(SX, SY-104, 13, 13, 'none', T['soleil'], 3)
    s += tr(f'M{SX} {SY-90}V{y-118}', n, 6)+tr(f'M{SX} {y-120}L{SX-66} {y}M{SX} {y-120}L{SX+66} {y}', n, 4)
    s += p(f'M{SX-80} {y}H{SX+80}L{SX+72} {y+15}H{SX-72}Z', n)
    for i, (dx, h, ge) in enumerate(((-46, 88, 'b'), (18, 90, 'b'), (48, 84, 'c'))): s += g(f'translate({SX+dx} {y+1})', dos(random.Random(i+3), h, n, n, 0, genre=ge))
    return s+etienne(SX-14, y+1, 94, noir=n, filet=None)


if __name__ == '__main__':
    out = Path('out/germinal'); out.mkdir(parents=True, exist_ok=True); A_ = sys.argv[1:]
    for ton in ([a for a in A_ if a in TONS] or TONS):
        T = TONS[ton]
        for n in ([int(a) for a in A_ if a.isdigit()] or range(1, 6)): Image.fromarray(image(globals()[f'p{n}']())).save(out/f'{ton}-p{n:02}.jpg', quality=95)
