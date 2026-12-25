"""Germinal en jaune, plans 1 à 5, 7, 9, 10, 11. python3 livres/12-zola-germinal/affiche/debut.py [numéros] → out/germinal-jaune"""
from jaune import *
import monde as M
from scipy.spatial import Voronoi
HZ, F0 = M.HZ, M.F0


# ------------------------------------------------------------ matières
def eclats(P_, niveau, r, fx=540, fy=452, dedans=None, vif=.45, ech=1., jeu=.92):
    """Des morceaux de charbon, tous différents : des angles, une cassure plus claire du côté de la lumière."""
    V = Voronoi(P_); o = ''
    for i, q in enumerate(V.point_region):
        R_ = V.regions[q]
        if -1 in R_ or not R_: continue
        cx, cy = P_[i]
        if dedans and not dedans(cx, cy): continue
        C = [(cx+(V.vertices[j][0]-cx)*jeu, cy+(V.vertices[j][1]-cy)*jeu) for j in R_]; L_ = max(math.hypot(a-cx, b-cy) for a, b in C)
        if L_ > 260*ech: continue
        t = niveau(cx, cy)+r.uniform(-.9, .9); G = Polygon(lissage([(*z, 1) if r.random() < vif else z for z in C], 4)).buffer(0); d = math.hypot(fx-cx, fy-cy) or 1; ux, uy = (fx-cx)/d, (fy-cy)/d; o += G_(G, lum(t))
        if t < 9.6:
            o += G_(G.intersection(translate(scale(G, .84, .80), ux*L_*.30, uy*L_*.30)), lum(t-.9))+lisere(G, ux*L_*.055, uy*L_*.055, lum(t-2.2))
            if r.random() < .55: a = r.uniform(0, 3); o += trait(courbe([(cx-L_*.34*math.cos(a), cy-L_*.34*math.sin(a)), (cx+L_*.05, cy+L_*.04), (cx+L_*.32*math.cos(a+.5), cy+L_*.32*math.sin(a+.5))], 3), max(1.4, L_*.045), .8, lum(t+1.3))
    return o
def semis(r, x0, y0, x1, y1, pas, dy=.8):
    o = []; y = y0; j = 0
    while y < y1:
        x = x0+(j % 2)*pas/2
        while x < x1: o.append((x+r.uniform(-.40, .40)*pas, y+r.uniform(-.36, .36)*pas*dy)); x += pas*r.uniform(.6, 1.4)
        y += pas*dy; j += 1
    return o
def briques(x0, y0, x1, y1, niveau, graine, h=27, l=64, dedans=None):
    r = random.Random(graine); o = ''; y = y0; j = 0
    while y < y1:
        x = x0-r.uniform(0, l)
        while x < x1:
            w = l*r.uniform(.8, 1.15); cx, cy = x+w/2, y+h/2
            if dedans is None or dedans(cx, cy):
                t = niveau(cx, cy)+r.uniform(-.6, .6); a = [r.uniform(-1.6, 1.6) for _ in range(8)]; o += p(poly(lissage([(x+2+a[0], y+2+a[1]), (x+w*.5, y+1.6+a[2]*.5), (x+w-2+a[3], y+2+a[4]), (x+w-1.6, y+h-2+a[5]), (x+w*.5, y+h-1.4+a[6]*.5), (x+2+a[7], y+h-2)], 3)), lum(t))+(trait([(x+w*.14, y+4), (x+w*.8, y+4)], 2, 1.2, lum(t-1.2)) if t < 9 else '')
            x += w
        y += h; j += 1
    return o


# ------------------------------------------------------------ 1 à 3 · la route pavée, les champs de betteraves sous la neige
def champ(route=True, graine=6):
    """Des sillons de neige qui filent vers la mine, la terre qui affleure par endroits, et la route de pavés (I, 1)."""
    r = random.Random(graine); s = p(f'M-20 {HZ}H1100V1400H-20Z', N[3]); q = lambda u, y, a=0.: 540+u*(y-F0)+a*(y-F0)*.016*math.sin(y/61+u*9)
    Y = [HZ+1+i*i*.42 for i in range(41)]; us = []; u = .40
    while u < 16: us.append(u); u *= 1.0; u += .30+.035*u*r.uniform(.6, 1.5)
    for sg in (-1, 1):
        for i, (a, b) in enumerate(zip(us, us[1:])):
            m = a+(b-a)*r.uniform(.52, .66); A = [(q(sg*m, y, 1), y) for y in Y]; B = [(q(sg*b, y, .7), y) for y in Y[::-1]]; s += p(poly(A+B), N[4])                      # le versant à l'ombre
            m2 = a+(b-a)*.84; s += p(poly([(q(sg*m2, y, 1.2), y) for y in Y]+B), N[5])
            k = 3                                                                                                          # la terre, par plaques allongées
            while k < 40:
                n = r.randint(2, 6)
                if r.random() < .62 and k+n < 41:
                    ys = Y[k:k+n+1]; e = (b-a)*r.uniform(.07, .13); G = [(q(sg*(b-e*math.sin(math.pi*j/n)), y, .8), y) for j, y in enumerate(ys)]; D = [(q(sg*(b+e*.35*math.sin(math.pi*j/n)), y, .8), y) for j, y in enumerate(ys)]; s += p(poly(lissage(G+D[::-1], 3)), J[8])
                k += n+r.randint(1, 4)
    for i in range(130):                                                                                                   # des mottes, coiffées de neige
        y = HZ+14+r.random()**.8*620; k = (y-F0)/640; u = r.choice(us[1:18])*r.choice((-1, 1)); x = q(u, y)+r.uniform(-8, 8)*k; a = r.uniform(9, 21)*k+2
        if -30 < x < 1110: s += S(galet(x, y, a, a*.55, r, .2, 7), J[9], n=4)+S([(x-a*.86, y-a*.08), (x-a*.45, y-a*.52), (x+a*.2, y-a*.58), (x+a*.84, y-a*.12), (x+a*.2, y-a*.20)], N[3], n=4)
    for y, op in ((900, .16), (1040, .22), (1190, .30)): s += S([(-20, y+20, 1), (180, y-10), (420, y+24), (660, y-6), (880, y+22), (1100, y-4, 1), (1100, 1400, 1), (-20, 1400, 1)], NUIT, op)
    if route:
        w = lambda y: .235*(y-F0)+1
        s += p(poly([(540-w(y)*1.10-3, y) for y in Y]+[(540+w(y)*1.10+3, y) for y in Y[::-1]]), J[9])
        P_ = pave(HZ+3, 1400, lambda x, y: 2.2+(y-HZ)/120+abs(x-540)/max(8, w(y))*1.5, 21, vy=F0, h0=3.3, dens=1.75, bord=lambda x, y: abs(x-540) < w(y)*1.5); s += clip(poly([(540-w(y)*1.04, y) for y in Y]+[(540+w(y)*1.04, y) for y in Y[::-1]]), P_[P_.index('/>')+2:])
        for sg in (-1, 1):                                                                                                  # le bas-côté : des pierres et de la terre, sans bordure
            y = HZ+6
            while y < 1400: k = (y-F0)/640; a = r.choice((9, 14, 20, 32))*k+1.4; x = 540+sg*(w(y)*1.05+r.uniform(-8, 30)*k); s += S(galet(x, y, a, a*.52, r, .2, 7), J[r.choice((8, 9, 9))], n=4)+(trait([(x-a*.5, y-a*.36), (x+a*.4, y-a*.38)], 3*k+.6, 1, J[6]) if k > .25 else ''); y += a*r.uniform(.7, 1.9)
    return s
def pays2(b=HZ, graine=4, vide=(0, 0)):
    """Le pays minier à perte de vue : trois rangs, de plus en plus sombres. Terrils, fosses, cheminées, corons allumés, peupliers, poteaux."""
    r = random.Random(graine); T = M.T; c1, c2, c3 = teinte(T['n3'], T['n2'], .5), teinte(T['loin'], '#000000', .08), teinte(T['entre'], '#000000', .22); o = ''; libre = lambda x: not vide[0] < x < vide[1]
    def terril(x, h, l, c, neige): return S([(x-l, b+4, 1), (x-l*.56, b-h*.50), (x-l*.10, b-h*.97), (x+l*.06, b-h), (x+l*.44, b-h*.58), (x+l*.70, b-h*.24), (x+l, b+4, 1)], c)+(S([(x-l*.20, b-h*.86), (x-l*.08, b-h*.98), (x+l*.06, b-h), (x+l*.18, b-h*.86), (x+l*.08, b-h*.80), (x, b-h*.88), (x-l*.10, b-h*.78)], neige) if neige else '')
    for x, h, l in ((40, 150, 150), (250, 104, 130), (470, 84, 120), (700, 110, 130), (880, 164, 170), (1050, 120, 140)): o += terril(x, h, l, c1, None) if libre(x) else ''
    for x, h in ((150, 170), (176, 136), (356, 120), (640, 128), (780, 186), (806, 150), (985, 210)): o += '' if not libre(x) else p(f'M{x-5} {b}L{x-3.4} {b-h}H{x+3.4}L{x+5} {b}Z', c1)+S([(x-3, b-h, 1), (x+4, b-h-18), (x+30, b-h-32), (x+78, b-h-34), (x+126, b-h-48, 1), (x+80, b-h-24), (x+30, b-h-20), (x+4, b-h, 1)], c1)
    for x, h in ((92, 112), (420, 86), (930, 120)): o += M.chevalet(x, b, h, c2, 3)
    for x, h, l in ((-10, 96, 120), (180, 70, 96), (560, 60, 110), (820, 84, 120), (1080, 104, 130)): o += terril(x, h, l, c2, T['n3']) if libre(x) else ''
    x = -10
    while x < 1090:                                                        # des halls, des toits, des fenêtres allumées
        l = r.uniform(24, 58); h = r.uniform(15, 40)
        if libre(x) and r.random() < .78:
            o += p(f'M{x:.0f} {b+3}V{b-h:.0f}L{x+l*.5:.0f} {b-h-r.uniform(5, 14):.0f}L{x+l:.0f} {b-h:.0f}V{b+3}Z', c3)+''.join(p(f'M{x+6+i*9:.0f} {b-h*.62:.0f}h4v5h-4Z', J[4 if r.random() < .6 else 3]) for i in range(int((l-8)/9)) if r.random() < .5)
        x += l*r.uniform(.8, 1.25)
    for x in (128, 140, 152, 300, 312, 596, 608, 730, 850, 862, 874, 1010): o += M.peuplier(x, b+2, r.uniform(44, 76), c3, r) if libre(x) else ''
    return o
def lointain(b=HZ): return M.ciel()+pays2(vide=(300, 860))+M.mine()
def lui1(x=540, y=905, t=106):
    """Étienne de dos, en entier, les mains vides ; l'ombre part de ses pieds."""
    E = orateur((14, 6), (-14, -6)); e = t/104; O = place(E, x, y, e); return G_(translate(scale(E, e*1.25, -e*1.35, origin=(0, 0)), x, y-2), NUIT, .60)+G_(O, NUIT)+lisere(O, 0, -3, J[3])
def ouvrier(g_, r):
    """Un mineur de dos, en entier : la coiffe, le manteau, les jambes. Unité : tête de 25 ; les pieds sont à +164."""
    T_, _ = de_dos_(g_, r); l = r.uniform(.92, 1.12); f = g_ in ('fichu', 'chignon')
    C_ = [membre([(0, 5, 5), (0, 16, 6)]), forme([(-6, 10), (-16*l, 15), (-22*l, 25), (-20*l, 50), (-19*l, 78), ((-25 if f else -21)*l, 124 if f else 104, 1), ((25 if f else 21)*l, 124 if f else 104, 1), (19*l, 78), (20*l, 50), (22*l, 25), (16*l, 15), (6, 10)])]
    C_ += [membre([(sg*19*l, 26, 6.4), (sg*(24+r.uniform(-1, 2))*l, 52, 5.4), (sg*(22+r.uniform(-2, 3))*l, 80, 4.4)]) for sg in (-1, 1)]+[membre([(sg*8, 98, 8), (sg*9, 130, 6.6), (sg*9.4, 158, 5)]).union(forme([(sg*9.4-6, 156), (sg*9.4-7.4, 165, 1), (sg*9.4+7.4, 165, 1), (sg*9.4+6, 156)])) for sg in (-1, 1)]
    return T_, fondu(unary_union(C_), .8)
def outil(x, y, k, r, c):
    a = r.uniform(-9, 9); fer = S([(-34, -4, 1), (-15, -15), (0, -18), (15, -15), (34, -2, 1), (14, -8), (0, -10), (-14, -8)], c) if r.random() < .6 else S([(-10, 2), (-11, -18), (-6, -32), (0, -36), (6, -32), (11, -18), (10, 2)], c)
    return g(f'translate({x:.1f} {y:.1f}) rotate({a:.1f}) scale({k:.2f})', trait([(0, 70), (0, -10)], 6, 5, c)+g('translate(0 -4)', fer))
def p1(): M.ton('jaune'); return lointain()+champ()+lui1()+nuit(540, 600)+M.corbeaux([(860, 330, .7), (930, 290, .55), (820, 270, .5)])
def p2():
    M.ton('jaune'); r = random.Random(37); s = lointain()+champ()+lui1(); y = 812; k = .30
    while y < 1500:
        pas = 58*k; L = []; v = 34+(y-F0)*.27+26*k
        for sg in (-1, 1):
            x = v+r.uniform(0, .3)*pas
            while x < 600: L.append(540+sg*x); x += pas*r.uniform(.85, 1.15)
        for X in L:
            e = k*r.uniform(.92, 1.06); yy = y-164*e+r.uniform(-6, 6)*k; g_ = r.choice(GENRES[:10]); T_, C_ = ouvrier(g_, r); C_, T_ = place(C_, X, yy, e), place(T_, X, yy, e); dx = max(-2.6, min(2.6, (540-X)/90))*(.5+k*.6); dy = -2.8*(.5+k*.6); t = 1.8+abs(X-540)/330
            if y < 1130: s += G_(translate(scale(C_, 1, -.55, origin=(X, y)), 0, 0), NUIT, .35)
            if r.random() < .30 and g_ not in ('fichu', 'chignon'): s += outil(X+(1 if X < 540 else -1)*20*e, yy-10*e, e*1.1, r, NUIT)
            s += G_(C_, NUIT if k > .5 else J[10])+lisere(C_, dx, dy, lum(t+.5))+G_(T_, J[9])+lisere(T_, dx, dy, lum(t))
        y += 120*k*.72; k *= 1.20
    return s+nuit(540, 600)
PIOCHES = [(u, z) for z, us in ((92, (-3.15, -1.45, 1.45, 3.15)), (176, (-1.62, -.60, .60, 1.62)), (292, (-1.42, -.70, .70, 1.42)), (452, (-.68, .68))) for u in us]
PORTE = {1: 'casquette', 4: 'lampe', 7: 'casquette', 8: 'casquette', 11: 'lampe', 12: 'casquette', 13: 'lampe'}      # ce qu'ils ont laissé sur le manche
def pioche(r, porte=None):
    """Une pioche de mineur plantée par le manche : bois usé, un peu courbe ; fer forgé, épais à l'œil, deux pointes qui tombent. Pied en (0, 0), 140 de haut. Renvoie (contour, dessin)."""
    c = r.uniform(-4, 4); mx = lambda y: c*math.sin(math.pi*min(1, -y/134)); larg = lambda y: 3.3+1.1*math.exp(-((y+20)/16)**2)+.9*math.exp(-((y+112)/18)**2)
    Y = [6-i*7.3 for i in range(21)]; M_ = Polygon([(mx(y)-larg(y), y) for y in Y]+[(mx(y)+larg(y), y) for y in Y[::-1]]).buffer(.3)
    g_, d = r.uniform(56, 63), r.uniform(54, 61); hg, hd = r.uniform(-104, -98), r.uniform(-106, -99)
    F = forme([(-g_, hg, 1), (-g_*.74, -115), (-g_*.40, -124), (-11, -128.5), (0, -130), (11, -128.5), (d*.40, -124), (d*.74, -115.5), (d, hd, 1), (d*.72, -109), (d*.38, -115), (10, -116.5), (0, -117), (-10, -116.5), (-g_*.38, -114.6), (-g_*.72, -108)], 6)
    O_ = forme([(-7.6, -132), (0, -133.4), (7.6, -132), (9, -123), (7.4, -113), (0, -111.6), (-7.4, -113), (-9, -123)], 4); T_ = unary_union([M_, F, O_])
    s = G_(M_, J[8])+G_(M_.intersection(box(-40, -150, 40, 10)).difference(translate(M_, -2.6, 0)), NUIT)+lisere(M_, -1.5, 0, J[4])+''.join(trait([(mx(y)+q, y), (mx(y-w)+q*.7, y-w)], 1.0, .5, J[6]) for y, q, w in [(r.uniform(-90, -8), r.uniform(-1.6, 1.8), r.uniform(10, 24)) for _ in range(5)])
    s += G_(F, '#10171a')+G_(F.difference(translate(F, 0, 5.2)), '#39474c')+G_(F.difference(translate(F, 0, 1.7)), J[1])+trait([(-g_, hg), (-g_*.80, hg-9)], 1.6, 3, N[2])+trait([(d, hd), (d*.80, hd-9)], 1.6, 3, N[2])
    s += G_(O_, NUIT)+lisere(O_, 0, 2.0, J[2])+lisere(O_, -1.2, 0, J[5])+el(0, -122, 3.0, 4.2, J[8])
    if porte == 'casquette':
        C = forme([(-15, -132), (-17, -141), (-8, -150), (7, -150), (17, -143), (16, -133), (0, -129)]); V_ = forme([(8, -134), (19, -133), (30, -127, 1), (20, -128.4), (8, -129.6)]); T_ = unary_union([T_, C, V_]); s += G_(unary_union([C, V_]).buffer(.8), NUIT)+G_(C, J[8])+lisere(C, .6, 2.4, J[2])+G_(V_, J[9])+lisere(V_, 0, 1.1, J[3])
    if porte == 'lampe':
        x = -g_*.52; L = box(x-6.5, -106+6, x+6.5, -106+31); T_ = unary_union([T_, L]); s += tr(f'M{x} -115Q{x+5} -108 {x} -101', NUIT, 2)+p(poly([(x-6.4, -95), (x-4, -101), (x+4, -101), (x+6.4, -95)]), NUIT)+p(f'M{x-6} -95h12v15h-12Z', '#2c3a40')+''.join(tr(f'M{x+q} -95v15', NUIT, 1.6) for q in (-5.4, 0, 5.4))+p(f'M{x-7.4} -80h14.8v6h-14.8Z', NUIT)+trait([(x-6.6, -95), (x+5, -95)], 1.1, 1.1, J[3])+trait([(x-6.6, -79), (x+5, -79)], 1, 1, J[4])
    return T_, s
def pioches():
    """Les quatorze, chacune à sa place : (x, y, taille, contour posé, ombre, dessin, motte)."""
    r = random.Random(9); o = []
    for i, (u, z) in enumerate(PIOCHES):
        y = HZ+z; x = M.u_(u, y); t = .47*(z+34); e = t/138; a = r.uniform(-9, 9); T_, s = pioche(r, PORTE.get(i)); sg = 1 if r.random() < .5 else -1; m = g(f'translate({x:.1f} {y:.1f}) rotate({a:.1f}) scale({sg*e:.4f} {e:.4f})', s); F = rotate(scale(T_, sg, 1, origin=(0, 0)), a, origin=(0, 0))
        mo = S([(x-t*.19, y+t*.03, 1), (x-t*.10, y-t*.045), (x-t*.01, y-t*.075), (x+t*.09, y-t*.045), (x+t*.20, y+t*.03, 1), (x, y+t*.055)], N[4])+S([(x-t*.15, y+t*.012, 1), (x-t*.08, y-t*.045), (x-t*.01, y-t*.074), (x+t*.07, y-t*.05), (x+t*.02, y-t*.03), (x-t*.06, y-t*.012)], N[2])
        o.append(dict(x=x, y=y, h=t*1.12, e=e, a=a, ombre=G_(translate(scale(F, e*1.1, -e*.8, origin=(0, 0)), x, y), NUIT), svg=m, motte=mo))
    return o
def p3(fond_=None, pousse=None):
    M.ton('jaune'); s = fond_ or lointain()+champ(); r = random.Random(9)
    for q in pioches(): s += g('', q['ombre'], .42)+q['svg']+(q['motte'] if not pousse else S([(q['x']-q['h']*.16, q['y']+4, 1), (q['x'], q['y']-q['h']*.06), (q['x']+q['h']*.16, q['y']+4, 1)], J[8])+pousse(q['x'], q['y'], q['e'], q['a'], r))
    return s+nuit(540, 600)+M.corbeaux([(860, 330, .7), (930, 290, .55)])


# ------------------------------------------------------------ le marcheur de profil
def marcheur(pente=0., pas=1.):
    """Étienne de profil, qui monte : casquette, veste courte, mains dans les poches ; deux jambes, deux souliers posés sur la pente. Unité : 100 = debout, pieds à y = 0."""
    sol = lambda x: -pente*x; a, b = 15*pas, -17*pas
    J1 = membre([(1, -47, 6.2), (11*pas, -28+sol(5), 4.6), (a, sol(a)-4, 3.1)]); S1 = forme([(a-3.6, sol(a)-6), (a-4.4, sol(a)+.6, 1), (a+9.4, sol(a+9)+.8, 1), (a+9, sol(a+9)-2.6), (a+3.4, sol(a)-6)])
    J2 = membre([(-1, -47, 6.2), (-3*pas, -25, 4.6), (b, sol(b)-5, 3.1)]); S2 = forme([(b-3.8, sol(b)-7), (b-4.6, sol(b)-.4, 1), (b+8.4, sol(b+8)+.8, 1), (b+8.4, sol(b+8)-2.8), (b+3, sol(b)-6.4)])
    V = forme([(3, -84), (-5, -81), (-8.6, -70), (-7.4, -56), (-8.4, -41, 1), (8.6, -42, 1), (9.4, -56), (11, -70), (9.6, -81)]); B = membre([(.6, -78, 4.2), (-5.4, -63, 3.7), (3.6, -52, 3.2)])
    T_ = forme([(1.6, -84), (.6, -90), (.2, -97), (4, -102), (10, -101.4), (13, -97), (13.2, -94), (15.4, -91), (13.3, -90), (13, -86.6), (9.4, -84.4), (8.4, -82)]); C = forme([(-1.4, -95.6, 1), (-2, -101), (3, -106), (10, -105.6), (14, -101), (14.2, -98.4), (20, -96.4, 1), (13, -95.8)])
    haut = rotate(unary_union([V, B, T_, C, membre([(4, -80, 4), (6, -88, 3.6)])]), 7, origin=(0, -46)); return fondu(unary_union([J1, J2, S1, S2, haut]), .35)

# ------------------------------------------------------------ 5 · la bête avale les hommes
def p5():
    """La nuit. La mine, énorme, accroupie ; sa bouche est la seule lumière. Une file de lampes y entre. Étienne est le dernier, sans lampe (I, 1 et I, 3). Pour animer : les lampes glissent le long du chemin et disparaissent dans la bouche."""
    M.ton('jaune'); r = random.Random(15); s = fond('#141d23'); bx, by = 668, 606
    s += S([(-20, -20, 1), (1100, -20, 1), (1100, 190, 1), (820, 236), (520, 180), (240, 246), (-20, 196, 1)], '#0f171c')+S([(-20, 420, 1), (220, 372), (520, 420), (840, 364), (1100, 410, 1), (1100, 760, 1), (-20, 760, 1)], '#1a252c')
    s += ''.join(el(round(r.uniform(0, 1080)), round(r.uniform(10, 380)), q := r.choice((1.8, 2.4, 3)), q, N[3]) for _ in range(40))
    # au loin, une autre fosse, un village : quelques points de lumière
    s += pays2(708, 5)
    s += '' if 1 else S([(-20, 660, 1), (90, 596), (170, 540), (214, 536), (300, 610), (380, 650, 1), (380, 700, 1), (-20, 700, 1)], '#10181d')+''.join(p(f'M{x} {y}h7v8h-7Z', J[4]) for x, y in ((40, 650), (74, 656), (112, 648), (246, 652), (286, 658), (318, 652), (352, 660)))
    w0 = len(s)
    # la mine : un dos rond, des épaules, la roue comme une tête, la cheminée comme une corne
    s += halo(bx, by-40, (560, 430, 320), ('#1b2524', '#262e26', '#353a27'), 4, .86)
    A = NUIT; s += tr('M520 330L590 52M716 330L646 52M534 280L704 180M702 280L532 180M556 196L684 108M680 196L552 108', A, 19)+el(618, 62, 118, 118, 'none', A, 20)+el(618, 62, 92, 92, 'none', A, 4)+''.join(tr(f'M618 62L{618+116*math.cos(a):.0f} {62+116*math.sin(a):.0f}', A, 7) for a in [i*math.tau/10+.2 for i in range(10)])+el(618, 62, 19, 19, A)
    s += trait([(934, 520), (926, 120)], 92, 58, A)+p('M890 112H962V136H890Z', A)+S([(904, 108, 1), (916, 66), (960, 30), (1030, 22), (1180, -20), (1500, -70, 1), (1300, 20), (1040, 66), (980, 72), (950, 108, 1)], '#1d2930')
    s += S([(300, 720, 1), (312, 560), (346, 470, 1), (420, 436, 1), (498, 384, 1), (520, 318, 1), (716, 316, 1), (742, 372, 1), (836, 388, 1), (900, 446, 1), (1010, 470, 1), (1110, 540, 1), (1110, 720, 1)], A)
    s += ''.join(trait(q, 5, 4, c) for q, c in (([(346, 468), (420, 434), (498, 382)], N[5]), ([(520, 316), (716, 314)], N[5]), ([(742, 370), (836, 386), (900, 444)], N[5]), ([(900, 444), (1010, 468), (1110, 538)], N[6])))
    s += briques(310, 470, 1110, 700, lambda x, y: min(9.6, 5.6+math.hypot(x-bx, (y-by)*1.1)/70), 5, h=20, l=46, dedans=lambda x, y: 372 < x < 1062 and y > 440+abs(x-bx)*.18 and not (abs(x-bx) < 104 and y > 486))
    for x, y in ((566, 430), (670, 430)): s += S([(x-21, y+24, 1), (x-20, y-8), (x, y-19), (x+20, y-8), (x+21, y+24, 1)], J[3])+tr(f'M{x} {y-18}V{y+24}M{x-21} {y+4}H{x+21}', A, 6)                      # deux fenêtres : les yeux
    # la bouche
    bouche = lissage([(bx-92, 706, 1), (bx-94, 600), (bx-74, 528), (bx-30, 496), (bx+26, 494), (bx+72, 526), (bx+94, 598), (bx+92, 706, 1)], 7); s += p(poly(bouche), J[5])+clip(poly(bouche), halo(bx, 640, (92, 66, 40), (J[4], J[3], J[2]), 3, 1.5))+trait(bouche[2:-8], 8, 8, J[2])
    z = .60; s = s[:w0]+g(f'translate({bx*(1-z):.1f} {706*(1-z)+2:.1f}) scale({z})', s[w0:])
    # le sol : de la boue gelée, sombre ; le chemin tourne jusqu'à la bouche
    s += p('M-20 690H1100V1400H-20Z', J[10]); cx = lambda u: 668-330*math.sin(u*2.55)*u**.8+70*u**3; cy = lambda u: 706+590*u**1.55; lw = lambda u: 20+118*u**1.3
    U = [i/60 for i in range(64)]
    for y0, c in ((712, J[9]), (820, '#11181b'), (980, '#0e1417'), (1170, NUIT)): s += S([(-20, y0+14, 1), (180, y0-8), (420, y0+12), (700, y0-6), (900, y0+12), (1100, y0-4, 1), (1100, 1400, 1), (-20, 1400, 1)], c)
    def nv(x, y): u = max(.001, (y-706)/590)**(1/1.55); return min(9.7, abs(x-cx(u))/lw(u)*2.5+2.7+u*1.6-(1.0 if u < .2 else 0))
    s += terre(712, 1420, nv, 5, vx=600, vy=600)
    # la file : trente hommes, chacun sa lampe ; ils rapetissent jusqu'à la bouche
    L = []; u = .025
    while u < .84: L.append(u); u += .014+.060*u
    for u in L:
        t = 20+122*u; e = t/185; x, y = cx(u)+r.uniform(-.10, .10)*lw(u), cy(u); T_, C_ = ouvrier(r.choice(GENRES[:9]), r); yy = y-164*e; C_, T_ = place(C_, x, yy, e), place(T_, x, yy, e); sg = 1 if r.random() < .72 else -1; lx, ly = x+sg*31*e, yy+70*e
        s += el(round(lx), round(y+3), round(74*e+4), round(15*e+2), J[4], op=.30)+el(round(lx), round(y+3), round(44*e+3), round(9*e+1), J[2], op=.34)
        s += G_(C_, NUIT)+lisere(C_, sg*3.0*e+sg*.6, .4, J[3])+G_(T_, NUIT)+lisere(T_, sg*2.2*e+sg*.4, 1.4*e, J[3])
        s += g('', halo(round(lx), round(ly+20*e), (62*e, 40*e, 25*e), (J[5], J[4], J[2]), int(x)), .34)+(lampe(lx, ly, round(.50*e, 3), False) if e > .3 else el(round(lx, 1), round(ly+16*e, 1), round(9*e+1, 1), round(12*e+1, 1), J[0]))
    # Étienne, à l'écart, les mains vides : il est le dernier
    E = orateur((14, 6), (-14, -6)); e = 1.42; X, Y = 540, 1262; O = place(E, X, Y, e); s += G_(translate(scale(E, e, -e*.42, origin=(0, 0)), X, Y), NUIT, .55)+G_(O, NUIT)
    return s+M.flocons(46, 4, c=N[3])


# ------------------------------------------------------------ 7 · le pain partagé, en ombres
def profil_ombre(bonnet):
    """Une tête et des épaules de profil, tournées vers la droite. Unité : 100 = du menton aux cheveux, environ."""
    V = forme([(-6, -98), (20, -100), (38, -86), (42, -66, 1), (40, -58), (52, -42, 1), (43, -37), (45, -28), (42, -24), (43, -14), (34, -3), (18, -2), (14, 12), (-22, 14), (-26, -10), (-40, -34), (-42, -66), (-28, -90)])
    E = forme([(-24, 0), (-58, 22), (-84, 58), (-92, 130, 1), (70, 130, 1), (62, 74), (44, 38), (16, 6)])
    C = forme([(38, -72, 1), (34, -96), (10, -112), (-18, -110), (-44, -92), (-52, -60), (-42, -30, 1), (-22, -40), (6, -62)]).union(Point(-54, -58).buffer(19)) if bonnet else forme([(66, -74, 1), (42, -80), (36, -100), (4, -112), (-30, -106), (-48, -84), (-44, -66, 1), (0, -72), (40, -70)])
    return fondu(unary_union([V, E, C]), 1.4)
def p7():
    """Leurs deux ombres sur le charbon, face à face ; devant, la lampe et la tartine rompue. Pour animer : la flamme, les ombres, les deux moitiés qui s'écartent."""
    r = random.Random(44); s = fond(NUIT); LXY = (540, 930)
    s += eclats(semis(r, -80, -80, 1160, 1080, 88, .72), lambda x, y: 1.8+math.hypot(x-540, (y-700)*.9)/118, r, 540, 900, vif=.4)
    for x, sg, b, k in ((262, 1, False, 3.55), (812, -1, True, 2.95)):
        O = place(profil_ombre(b), x, 610, k, sg); s += G_(O.buffer(13), NUIT, .28)+G_(O, NUIT, .80)
    for x0, x1, w in ((26, -6, 92), (1050, 1092, 88)):                      # le boisage, de chaque côté, et la poutre
        A = courbe([(x0, 1100), (x0+(8 if x0 < 540 else -8), 700), (x1, 60)], 9); s += trait(A, w, w*.85, J[10])+trait([(x+(w*.40 if x0 < 540 else -w*.40), y) for x, y in A], 6, 4, J[3])
        for i in range(8): j = r.randint(1, 11); s += trait([(x+r.uniform(-.2, .2)*w, y) for x, y in A[j:j+6]], 3, 1, J[7])
    s += trait(courbe([(-20, 66), (300, 50), (700, 70), (1100, 52)], 9), 96, 92, J[10])+trait(courbe([(60, 113), (300, 97), (700, 116), (1030, 98)], 9), 5, 5, J[4])
    # une caisse retournée, un linge, la lampe, les deux moitiés
    s += p('M-20 1100Q300 1070 560 1088T1100 1076V1400H-20Z', NUIT)+eclats(semis(r, -60, 1096, 1140, 1440, 74, .66), lambda x, y: 5.2+abs(x-540)/140+(y-1100)/110, r, 540, 1000, dedans=lambda x, y: y > 1108)
    s += p(poly([(214, 1046), (858, 1040), (930, 1112), (150, 1120)]), J[4])+g('', halo(540, 1080, (330, 230, 130), (J[3], J[2], J[1]), 5, .13))+''.join(trait(courbe([(a, 1045), ((a+b)/2+2, 1080), (b, 1115)], 3), 3, 4, J[6]) for a, b in ((372, 346), (548, 548), (706, 736)))
    s += p(poly([(150, 1120), (930, 1112), (914, 1290), (170, 1300)]), J[9])+trait([(150, 1120), (930, 1112)], 6, 6, J[2])
    for i, y in enumerate((1180, 1240)): s += trait([(160+i*4, y+3), (922-i*4, y-3)], 5, 5, NUIT)
    for _ in range(26): x, y = r.uniform(190, 850), r.uniform(1132, 1284); s += trait(courbe([(x, y), (x+24, y+r.uniform(-3, 3)), (x+r.uniform(36, 80), y)], 3), 3, 1, J[7])
    for x in (204, 878): s += ''.join(el(x, y, 5, 5, J[5]) for y in (1150, 1210, 1266))
    s += S([(286, 1072), (330, 1052), (470, 1058), (560, 1050), (690, 1056), (786, 1066), (806, 1086), (740, 1104), (600, 1098), (470, 1108), (350, 1100), (292, 1092)], N[1])+trait(courbe([(292, 1072), (330, 1054), (470, 1060), (560, 1052), (690, 1058), (784, 1068)], 5), 4, 4, J[0])+''.join(trait(courbe(q, 4), 4, 1.5, N[3]) for q in ([(330, 1070), (366, 1080), (410, 1076)], [(676, 1074), (720, 1086), (762, 1082)], [(470, 1090), (520, 1082), (560, 1090)]))
    tr_ = forme([(-74, 40, 1), (-74, -20), (-86, -42), (-74, -70), (-34, -82), (0, -84), (34, -82), (74, -70), (86, -42), (74, -20), (74, 40, 1)]); cr = [(2, -100), (-7, -72), (6, -54), (-6, -34), (8, -14), (-4, 8), (6, 26), (-2, 60)]
    for sg, x in ((-1, 352), (1, 728)):                                     # une tranche de pain rompue par le milieu : la croûte autour, la mie, la déchirure
        demi = tr_.intersection(Polygon([(sg*a_ if sg > 0 else a_*1., b_) for a_, b_ in ([(q, w) for q, w in cr] if sg > 0 else cr)]+[(sg*140, 60), (sg*140, -100)]).buffer(0)); mie = tr_.buffer(-9).intersection(demi)
        q = lambda P_: translate(rotate(scale(P_, 1.02, 1.02, origin=(0, 0)), sg*7, origin=(0, 40)), x-sg*38, 1046); s += el(x, 1090, 78, 12, N[5], op=.75)+G_(translate(q(demi), -sg*9, 3), J[6])+G_(q(demi), J[4])+G_(q(mie), J[1])+lisere(q(demi), -sg*3, -3, J[2])
        s += ''.join(el(round(x-sg*38+sg*a_), round(1046+b_), c, c*.75, J[2]) for a_, b_, c in ((26, -52, 6), (48, -36, 4.6), (22, -20, 5), (54, -58, 4), (44, -6, 6), (26, 12, 4.4), (56, 14, 5), (38, 28, 3.6)))
    s += ''.join(el(x, y, 3.6, 2.6, J[1]) for x, y in ((442, 1074), (458, 1086), (640, 1076), (624, 1088), (650, 1090)))
    s += halo(540, 960, (104, 78, 54), (J[2], J[1], J[0]), 9, 1.25)+el(540, 1066, 58, 10, N[5], op=.8)+lampe(540, 900, 2.3, False)
    z = .70; r = random.Random(12); q = fond(NUIT)+eclats(semis(r, -60, -60, 1140, 1440, 70, .76), lambda x, y: 6.6+math.hypot(x-540, y-720)/170, r, 540, 760, vif=.6)
    q += clip('M120 236Q540 214 960 236V1190H120Z', '' )+g(f'translate({540*(1-z):.1f} {760*(1-z):.1f}) scale({z})', clip('M-20 24Q300 6 700 26T1100 10V1310H-20Z', s))+g('translate(0 40)', cadre(.93, 41))+cadre(1.12, 77)
    for x, y, a in ((70, 1300, 74), (190, 1346, 54), (1010, 1310, 78), (900, 1356, 52), (0, 1220, 56), (1080, 1216, 60)): G = Polygon(lissage([(*w, 1) if r.random() < .6 else w for w in galet(x, y, a, a*.7, r, .2, 8)], 4)).buffer(0); q += G_(G, J[10])+lisere(G, 5 if x < 540 else -5, -4, J[6])
    return q+nuit(540, 760, op=.16)+poussiere(50, 160, 200, 920, 1060, 5)


# ------------------------------------------------------------ 9 · la paie
def p9():
    """Le comptoir de la paie. Sur le mur, l'ombre du patron ; devant, les piles de sous qui baissent. Pour animer : les piles descendent d'un cran, l'ombre grandit."""
    r = random.Random(21); s = fond(NUIT); bx, by = 214, 560
    s += halo(bx, by, (1050, 860, 700, 550, 410, 290, 190), (J[9], J[8], J[7], J[6], J[5], J[4], J[3]), 6, .95)
    for x in range(-10, 1100, 118): s += trait([(x+r.uniform(-4, 4), -20), (x+r.uniform(-4, 4), 860)], 5, 5, NUIT, .55)+''.join(trait(courbe([(x+a, y), (x+a+4, y+30), (x+a-2, y+r.uniform(60, 130))], 3), 3, 1, NUIT, .4) for a, y in [(r.uniform(16, 100), r.uniform(0, 760)) for _ in range(4)])
    # l'ombre du patron : haut-de-forme, col, ventre
    O = fondu(unary_union([forme([(-52, -196, 1), (-46, -300, 1), (0, -306), (46, -300, 1), (52, -196, 1)]), forme([(-88, -196), (-50, -206), (50, -206), (88, -196), (50, -184), (-50, -184)]), forme([(-46, -192), (46, -192), (50, -150), (40, -112), (0, -92), (-40, -112), (-50, -150)]), membre([(0, -110, 26), (0, -80, 34)]), forme([(-30, -92), (-110, -66), (-150, -10), (-166, 90), (-160, 220, 1), (170, 220, 1), (176, 90), (156, -10), (112, -66), (30, -92)])]), 3); O = translate(scale(O, 1.62, 1.62, origin=(0, 0)), 690, 560); s += G_(O.buffer(14), NUIT, .3)+G_(O, NUIT, .86)
    # de l'autre côté du comptoir, la file des mineurs, face à nous : de petites têtes, du fond de la salle jusqu'au bois
    for y, k, n in ((640, .40, 30), (658, .50, 25), (680, .62, 21), (706, .76, 17), (738, .92, 14)):
        for i in range(n):
            x = 540+(i-(n-1)/2)*1190/n+r.uniform(-6, 6); g_ = r.choice(GENRES[:10]); T_, C_ = ouvrier(g_, r); yy = y+r.uniform(-7, 7); C_, T_ = place(C_, x, yy, k), place(T_, x, yy, k); c = 1 if x < bx else -1; t = 2.4+abs(x-bx)/200+(740-y)/60
            s += G_(C_, NUIT if k > .6 else J[10])+lisere(C_, c*1.3, -1.6, lum(t+.4))+G_(T_, J[9])+lisere(T_, c*1.3, -1.6, lum(t))
    # le comptoir
    s += p('M-20 834Q300 826 560 832T1100 828V1400H-20Z', J[5])+clip('M-20 834Q300 826 560 832T1100 828V1022H-20Z', halo(bx+60, 900, (760, 540, 350, 200), (J[4], J[3], J[2], J[1]), 8, .22))+''.join(trait(courbe([(x, y), (x+l*.5, y+r.uniform(-4, 4)), (x+l, y)], 4), 3.4, 1, lum(3.4+x/260)) for x, y, l in [(r.uniform(-20, 1000), r.uniform(842, 1012), r.uniform(60, 220)) for _ in range(34)])
    s += p('M-20 1016Q300 1024 560 1018T1100 1022V1400H-20Z', J[9])+trait(courbe([(-20, 1017), (300, 1023), (560, 1018), (1100, 1022)], 6), 7, 7, J[2])
    for x in range(30, 1080, 172): s += S([(x, 1064, 1), (x+140, 1062, 1), (x+139, 1330, 1), (x+3, 1332, 1)], J[8])+S([(x+13, 1078, 1), (x+127, 1076, 1), (x+126, 1318, 1), (x+15, 1319, 1)], J[9])+trait([(x+13, 1078), (x+127, 1076)], 3.6, 3, lum(4+x/400))
    # la lampe à huile, à gauche, et le grand livre
    s += el(bx, 846, 90, 16, J[7], op=.8)+S([(bx-56, 846), (bx-44, 824), (bx-14, 812), (bx-12, 760), (bx+12, 760), (bx+14, 812), (bx+44, 824), (bx+56, 846)], NUIT)+S([(bx-34, 760), (bx-54, 724), (bx-34, 692), (bx+34, 692), (bx+54, 724), (bx+34, 760)], J[8])+trait([(bx+40, 700), (bx+50, 726), (bx+38, 750)], 5, 3, J[1])+halo(bx, by+10, (112, 78), (J[2], J[1]), 4, 1.15)+S([(bx-24, 690, 1), (bx-32, 640), (bx-38, 590), (bx-24, 540), (bx-17, 470, 1), (bx+17, 470, 1), (bx+24, 540), (bx+38, 590), (bx+32, 640), (bx+24, 690, 1)], J[0], .85)+S([(bx, 528, 1), (bx+18, 590), (bx+14, 640), (bx, 656), (bx-14, 640), (bx-17, 590)], '#fffef0')+p(f'M{bx-30} 686h60v10h-60Z', NUIT)
    # les piles de sous : cinq, de plus en plus basses, et leurs ombres vers la droite
    for x, y, n in ((392, 962, 15), (530, 974, 10), (664, 966, 6), (794, 976, 3), (914, 968, 1)):
        h = n*17; w = 47; s += p(poly([(x-w*.6, y+10), (x+w*.9, y-8), (x+w+h*.95+30, y-14+h*.05), (x+w+h*.95+16, y+24+h*.05)]), J[8], op=.72)
        for i in range(n):
            a, b = x+r.uniform(-5, 5), y-i*17; t = 1.6+(x-392)/210; s += S([(a-w, b-9), (a-w+1, b+3), (a-w*.5, b+12), (a, b+14), (a+w*.5, b+12), (a+w-1, b+3), (a+w, b-9)], J[8])+S([(a-w+3, b-7), (a-w+4, b+2), (a-w*.5, b+9.6), (a, b+11.4), (a+w*.16, b+11), (a+w*.16, b-4)], lum(t+.4))+''.join(trait([(a+u, b+1+8*math.sqrt(max(0, 1-(u/w)**2))-7), (a+u, b+8*math.sqrt(max(0, 1-(u/w)**2))+2)], 2, 2, J[6]) for u in range(-38, 40, 9))
            s += el(round(a, 1), round(b-9, 1), w, 13, J[7])+el(round(a, 1), round(b-10, 1), w-3, 11, lum(t))
        s += el(round(a, 1), round(b-10, 1), w-13, 7.4, 'none', lum(t+2), 2.6)
    s += g('translate(1000 930) rotate(-7)', S([(-52, 20), (-46, -12), (40, -24), (62, 6), (50, 30), (-20, 40)], J[9])+S([(-48, 12), (-42, -14), (40, -26), (58, 2), (-2, 14)], J[4]))
    # sous le comptoir, de notre côté : les sacs de la Compagnie, pleins
    def sac(x, y, k, a): return g(f'translate({x} {y}) rotate({a}) scale({k})', S([(-30, -150, 1), (-20, -118), (-74, -84), (-98, -10), (-88, 50), (-40, 66), (40, 66), (90, 48), (98, -14), (72, -86), (20, -118), (34, -152, 1), (0, -140)], NUIT)+S([(-22, -112), (-64, -78), (-86, -8), (-78, 40), (-34, 56), (36, 56), (80, 38), (86, -14), (62, -80), (20, -112)], J[9])+trait(courbe([(-22, -116), (0, -110), (22, -116)], 4), 9, 9, J[5])+trait(courbe([(-72, -84), (-96, -12), (-86, 46)], 5), 5, 3, J[4])+''.join(trait(courbe(q, 4), 3.4, 1.4, J[7]) for q in ([(-10, -104), (-30, -60), (-34, -10)], [(8, -104), (24, -64), (20, -22)], [(40, -80), (58, -40), (54, 4)]))+el(4, 0, 27, 27, 'none', J[6], 5)+el(4, 0, 17, 17, 'none', J[6], 3))
    s += p('M-20 1286Q300 1276 560 1288T1100 1280V1400H-20Z', NUIT)
    for q in ((150, 1262, 1.02, -5), (900, 1270, 1.1, 6), (330, 1290, .92, 7), (720, 1296, .86, -6), (524, 1300, 1.0, 2)): s += sac(*q)
    return s+nuit(440, 780)+poussiere(30, 40, 320, 700, 800, 5)


# ------------------------------------------------------------ 10 · la roue s'arrête
def p10(graines=False):
    """La grande roue, de tout près, devant le soleil. Elle ne tourne plus : la neige et les corbeaux s'y posent. Pour animer : la roue ralentit et s'arrête, la neige tombe."""
    M.ton('jaune'); r = random.Random(31); s = M.ciel(r=0, bas=1180)+M.disque(540, 500, 262); cx, cy, R_ = 540, 560, 400; n = NUIT
    s += pays2(1090, 7)+S([(-20, 1092, 1), (200, 1080), (460, 1094), (760, 1078), (1100, 1090, 1), (1100, 1400, 1), (-20, 1400, 1)], N[4]); w0 = len(s)
    # la charpente, sous la roue
    for a, b, w in (((474, 600), (150, 1420), 62), ((606, 600), (930, 1420), 62)): A = courbe([a, ((a[0]+b[0])/2+r.uniform(-6, 6), (a[1]+b[1])/2), b], 9); s += trait(A, w*.8, w*1.15, n)+trait([(x+(w*.36 if a[0] < 540 else -w*.36), y) for x, y in A], 5, 6, J[3])+''.join(trait([(x+r.uniform(-.25, .25)*w, y) for x, y in A[j:j+6]], 3, 1, J[7]) for j in range(2, 12))
    for y0, y1, x0, x1 in ((980, 1190, 330, 830), (980, 1190, 750, 250), (1190, 1400, 246, 910), (1190, 1400, 834, 170)): s += trait([(x0, y0), (x1, y1)], 26, 30, n)
    for y, w in ((976, 236), (1188, 318)): s += trait([(540-w, y), (540+w, y+3)], 40, 40, n)+S([(540-w, y-18, 1), (540-w*.5, y-32), (540-w*.1, y-24), (540+w*.4, y-34), (540+w, y-16, 1), (540, y-12)], N[2])+''.join(el(round(540+w*a), y+2, 6, 6, J[5]) for a in (-.8, -.4, 0, .4, .8))
    # la roue : jante forgée, à la main, rayons en croix
    jante = lambda q, k: [(cx+(q+k*math.sin(i*1.7)+k*.6*math.sin(i*.9+1))*math.cos(i/60*math.tau), cy+(q+k*math.sin(i*1.7)+k*.6*math.sin(i*.9+1))*math.sin(i/60*math.tau)) for i in range(60)]
    for i in [i for i in range(12) if not graines or math.cos(i*math.tau/12+.12) < -.12]: a = i*math.tau/12+.12; s += trait([(cx+46*math.cos(a+.35), cy+46*math.sin(a+.35)), (cx+(R_-30)*math.cos(a), cy+(R_-30)*math.sin(a))], 17, 12, n)+trait([(cx+46*math.cos(a-.35), cy+46*math.sin(a-.35)), (cx+(R_-30)*math.cos(a), cy+(R_-30)*math.sin(a))], 9, 7, J[9])
    W_ = Polygon(jante(R_, 1.6)).difference(Polygon(jante(R_-46, 1.4))); K = Polygon([(cx, cy)]+[(cx+600*math.cos(math.radians(a)), cy+600*math.sin(math.radians(a))) for a in range(98, 262, 6)]) if graines else box(-900, -900, 2000, 2400); s += G_(W_.intersection(K), n)+G_(Polygon(jante(R_-14, 1)).difference(Polygon(jante(R_-19, 1))).intersection(K), J[5])+G_(Polygon(jante(R_-46, 1)).difference(Polygon(jante(R_-51, 1))).intersection(K), J[1])+''.join(el(round(cx+(R_-32)*math.cos(a)), round(cy+(R_-32)*math.sin(a)), 5, 5, J[5]) for a in [i*math.tau/36 for i in range(36)] if not graines or 100 < math.degrees(a) < 258)
    s += S(galet(cx, cy, 82, 82, r, .02, 14), n)+S(galet(cx, cy, 60, 60, r, .02, 14), J[8])+el(cx, cy, 30, 30, n)+el(cx, cy, 13, 13, J[4])+''.join(el(round(cx+46*math.cos(a)), round(cy+46*math.sin(a)), 6, 6, J[4]) for a in [i*math.tau/6 for i in range(6)])
    # la neige posée sur la jante et le moyeu
    w1 = len(s)
    s += p(poly([(cx+(R_+4)*math.cos(a), cy+(R_+4)*math.sin(a)-(26+9*math.sin(a*13)+6*math.sin(a*29))*max(0, math.sin((a+math.pi)*1.0-0)*-1 if False else -math.sin(a))**.8) for a in [math.pi*(1.10+.80*i/60) for i in range(61)]]+[(cx+(R_-7)*math.cos(a), cy+(R_-7)*math.sin(a)) for a in [math.pi*(1.90-.80*i/60) for i in range(61)]]), N[2])
    s += S([(cx-66, cy-50, 1), (cx-40, cy-84), (cx, cy-100), (cx+42, cy-86), (cx+66, cy-50, 1), (cx, cy-74)], N[2])+p(poly([(cx+(R_-46)*math.cos(a), cy+(R_-46)*math.sin(a)-(17+6*math.sin(a*17))*math.sin(a)**1.5) for a in [math.pi*(.18+.64*i/50) for i in range(51)]]+[(cx+(R_-43)*math.cos(a), cy+(R_-43)*math.sin(a)) for a in [math.pi*(.82-.64*i/50) for i in range(51)]]), N[2])
    if graines: s = s[:w1]
    # le câble, détendu ; les corbeaux posés
    if not graines: s += trait(courbe([(cx+R_-6, cy+30), (cx+R_+10, 860), (cx+R_-34, 1180), (cx+R_+20, 1420)], 9), 11, 13, n)
    def corbeau(x, y, k, sg): return g(f'translate({x} {y}) scale({sg*k} {k})', S([(-54, 8, 1), (-30, -8), (-4, -30), (16, -44), (22, -58), (36, -64), (48, -56), (68, -48, 1), (48, -44), (42, -26), (28, -4), (6, 6), (-20, 4)], n)+tr('M4 4L2 22M16 2L16 22', n, 4)+trait(courbe([(-30, -8), (-4, -30), (16, -44), (22, -58), (36, -64)], 5), 3, 3, J[3]))
    if not graines: s += corbeau(cx-168, cy-R_+18, 1.0, 1)+corbeau(cx+118, cy-R_-8, 1.1, -1)+corbeau(cx+188, cy-R_+24, .85, -1)+corbeau(760, 940, 1.0, 1)
    z = .60; s = s[:w0]+g(f'translate({540*(1-z):.1f} {480*(1-z)-14:.1f}) scale({z})', s[w0:])
    # au pied : les halls éteints, la cheminée froide, les wagonnets sous la neige
    s += trait([(862, 1110), (856, 700)], 62, 40, n)+p('M828 694H886V712H828Z', n)+S([(826, 694, 1), (840, 684), (872, 682), (888, 694, 1)], N[2])
    for x0, x1, h, t in ((150, 372, 976, 916), (330, 760, 940, 858), (720, 966, 988, 930)):
        m = (x0+x1)/2; s += p(poly([(x0, 1118), (x0, h), (m, t), (x1, h), (x1, 1118)]), n)+p(poly([(x0-10, h+4), (m, t-9), (x1+10, h+4), (x1+6, h+11), (m+30, t+18), (m, t+7), (m-60, t+26), (x0-8, h+12)]), N[2])
        for x in range(int(x0)+26, int(x1)-20, 40): s += S([(x-9, h+62, 1), (x-9, h+34), (x, h+26), (x+9, h+34), (x+9, h+62, 1)], N[5])+tr(f'M{x} {h+28}V{h+62}M{x-9} {h+46}H{x+9}', n, 2.4)
    s += S([(508, 1118, 1), (508, 1056), (540, 1034), (572, 1056), (572, 1118, 1)], J[10])+trait([(540, 1040), (540, 1116)], 3, 3, N[5])
    for y, c in ((1112, N[4]), (1180, N[5]), (1270, N[6])): s += S([(-20, y+8, 1), (160, y-8), (400, y+10), (660, y-6), (900, y+10), (1100, y-2, 1), (1100, 1400, 1), (-20, 1400, 1)], c)
    for sg in (-1, 1): s += trait(courbe([(540+sg*10, 1118), (530+sg*26, 1200), (470+sg*70, 1400)], 6), 3, 9, n)
    for i in range(9): y = 1124+i*i*3.9; s += trait([(mix(540, 470, (y-1118)/290)-24-(y-1118)*.24, y), (mix(540, 470, (y-1118)/290)+24+(y-1118)*.24, y+1)], 3+i*.7, 3+i*.7, n)
    for x, y, e in ((262, 1190, 1.0), (190, 1212, 1.15), (760, 1186, .95), (838, 1204, 1.1), (922, 1228, 1.3)): s += g(f'translate({x} {y}) scale({e})', p('M-36 -34H36L26 6H-26Z', n)+el(-14, 10, 8, 8, n)+el(14, 10, 8, 8, n)+S([(-38, -32, 1), (-20, -45), (4, -42), (22, -47), (38, -32, 1), (0, -29)], N[2])+S([(-46, 20, 1), (-26, 8), (0, 12), (28, 7), (48, 20, 1), (0, 24)], N[4]))
    return s+nuit(540, 600)+M.flocons(90, 8, c=N[2])


# ------------------------------------------------------------ 11 · le chef
def p11():
    """Au cabaret. Il est de la même taille que les autres, debout sur une table ; son ombre prend tout le mur. Pour animer : la lampe se balance, l'ombre grandit."""
    r = random.Random(5); s = fond(NUIT)
    s += briques(-20, -10, 1100, 900, lambda x, y: 1.8+math.hypot(x-430, (y-700)*.85)/112, 3, h=34, l=82)
    E = orateur((16, 10), (-24, 26)); O = translate(scale(E, 7.6, 7.8, origin=(0, 0)), 700, 900); s += G_(O.buffer(13), NUIT, .28)+G_(O, NUIT, .84)
    s += p('M-20 -20H1100V60H-20Z', NUIT)+trait(courbe([(-20, 66), (340, 58), (760, 72), (1100, 60)], 8), 44, 44, NUIT)+trait(courbe([(80, 90), (340, 82), (760, 96), (1000, 86)], 8), 4, 4, J[5])
    for x in (84, 996):                                                     # deux étagères, des chopes
        s += trait([(x-104, 420), (x+104, 424)], 16, 16, NUIT)+trait([(x-100, 412), (x+100, 416)], 3.4, 3.4, J[4])
        for a in (-72, -26, 22, 68): h = r.uniform(44, 60); s += S([(x+a-17, 412, 1), (x+a-18, 412-h, 1), (x+a+16, 412-h, 1), (x+a+17, 412, 1)], NUIT)+el(x+a+21*(1 if x < 540 else -1), 412-h*.5, 9, 13, 'none', NUIT, 5)+trait([(x+a+(12 if x < 540 else -13), 412-h+5), (x+a+(12 if x < 540 else -13), 406)], 4, 3, J[3])
    # la table, lui
    s += p('M-20 884H1100V1000H-20Z', J[9])+trait([(-20, 884), (1100, 884)], 4, 4, J[5])
    s += p(poly([(350, 868), (506, 868), (520, 880), (336, 880)]), J[2])+p(poly([(336, 880), (520, 880), (518, 889), (338, 889)]), NUIT)+trait([(336, 880), (520, 880)], 3, 3, J[0])+''.join(trait([(x, 889), (x+q, 960)], 9, 8, NUIT) for x, q in ((350, -3), (506, 3)))
    s += g('', halo(362, 850, (60, 42, 26), (J[3], J[2], J[1]), 4), .5)+lampe(362, 838, .50, False)
    s += '' if 1 else p(poly([(352, 868), (728, 866), (768, 900), (314, 902)]), J[2])+p(poly([(314, 902), (768, 900), (764, 926), (318, 928)]), NUIT)+trait([(314, 902), (768, 900)], 5, 5, J[0])+''.join(trait([(x, 926), (x+q, 1120)], 26, 22, NUIT) for x, q in ((346, -8), (738, 8)))
    F = place(orateur((16, 10), (-24, 26)), 440, 873, .92); s += el(440, 874, 24, 3.4, J[6], op=.8)+G_(F, NUIT)
    # la foule : trois rangs qui grossissent
    for y, k, n in [(932+i*27+i*i*2.3, .46+i*.068, round(27-i*1.35)) for i in range(12)]:
        for i in range(n):
            x = 540+(i-(n-1)/2)*1190/n+r.uniform(-9, 9)
            g_ = r.choice(GENRES[:10]); T_, C_ = de_dos_(g_, r); yy = y+r.uniform(-6, 6); C_, T_ = place(C_, x, yy, k), place(T_, x, yy, k); dx = max(-3, min(3, (540-x)/70)); t = 1.6+abs(x-470)/210+(y-944)/120
            s += G_(C_, NUIT)+lisere(C_, dx*.5, -1.9, lum(t+.4))+G_(T_, J[9])+lisere(T_, dx*.5, -1.9, lum(t))
    return s+nuit(470, 720)+poussiere(40, 200, 160, 880, 860, 5)


if __name__ == '__main__':
    out = Path('out/germinal-jaune'); out.mkdir(parents=True, exist_ok=True)
    for n in ([int(a) for a in sys.argv[1:]] or (1, 2, 3, 4, 5, 7, 9, 10, 11)): Image.fromarray(image(globals()[f'p{n}']())).save(out/f'p{n:02}.jpg', quality=95)
