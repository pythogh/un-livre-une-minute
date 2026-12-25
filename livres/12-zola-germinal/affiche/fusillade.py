"""Germinal en jaune, plans 15 à 18 : quatre points de vue, aucun soldat aligné de face.
   15 les fers se croisent · 16 vu du ciel · 17 les ombres des fusils · 18 au ras de la neige. python3 …/fusillade.py [numéros]"""
from debut import *


def dune(cr, bas, ton, r, soleil=1, clair=None, grain=260, amp=1.):
    """Une nappe de neige : un bord doux, à peine plus clair, et une surface grattée par le vent. Pas de crête blanche : cela ferait des vagues."""
    X = list(range(-20, 1111, 10)); C = [(x, cr(x)) for x in X]; m = poly(C+[(1110, bas), (-20, bas)]); s = p(m, ton); o = p(poly(C+[(x, cr(x)+(16+9*math.sin(x/160))*amp) for x in X[::-1]]), clair or teinte(ton, N[1], .13))
    for _ in range(grain):
        x = r.uniform(-20, 1100); d = r.random()**1.2*(bas-cr(x)); y = cr(x)+6+d; l = r.uniform(16, 70)*amp*(.6+d/260); k = r.random()
        o += S([(x, y, 1), (x+l*.35, y-2.4*amp), (x+l, y+1, 1), (x+l*.5, y+3*amp)], teinte(ton, N[0] if k < .5 else NUIT, r.uniform(.05, .16)), n=3)
    for _ in range(grain): x = r.uniform(-20, 1100); y = cr(x)+4+r.random()**1.3*(bas-cr(x)); q = r.uniform(.9, 2.2)*amp; o += el(round(x, 1), round(y, 1), round(q, 1), round(q*.7, 1), teinte(ton, N[0], r.uniform(.15, .5)))
    return s+clip(m, o)
# ------------------------------------------------------------ 15 · les fers se croisent
def baionnette(L, w, c1, c2, c3):
    """Le bout d'un fusil : le canon, la bague, la lame à trois faces. La pointe est en (0, 0), le fusil descend."""
    return p(poly([(0, 0), (w*.30, L*.30), (w*.36, L*.92), (0, L)]), c1)+p(poly([(0, 0), (-w*.30, L*.30), (-w*.36, L*.92), (0, L)]), c2)+p(poly([(0, L*.05), (w*.07, L*.34), (w*.07, L*.88), (-w*.07, L*.88), (-w*.07, L*.34)]), c3)+p(poly([(-w*.62, L*.90), (w*.62, L*.92), (w*.58, L*1.02), (-w*.60, L*1.01)]), NUIT)+trait([(-w*.60, L*.91), (w*.60, L*.93)], w*.10, w*.10, c1) \
        +p(poly([(-w*.40, L), (w*.40, L), (w*.52, 1900), (-w*.52, 1900)]), NUIT)+trait([(w*.24, L*1.03), (w*.32, 1900)], w*.12, w*.14, c3)+p(poly([(-w*.60, L*1.26), (w*.60, L*1.27), (w*.62, L*1.33), (-w*.62, L*1.32)]), teinte(NUIT, c1, .3))
def fer(q, w, cl, r):
    """Le haut d'un outil de mineur : pic, pelle, rivelaine ou barre. Tête en (0, 0), le manche descend."""
    m = trait([(0, -w*.4), (r.uniform(-3, 3), 500), (0, 1900)], w*.92, w*1.2, J[10])+trait([(-w*.26, w), (-w*.26, 1900)], w*.16, w*.2, cl)+''.join(trait([(r.uniform(-.2, .3)*w, y), (r.uniform(-.2, .3)*w, y+r.uniform(60, 190))], 2.4, 1, J[8]) for y in range(60, 900, 70))
    if q == 'pic': T_ = [(-w*7.4, w*2.3, 1), (-w*4.6, -w*.1), (-w*1.4, -w*1.15), (w*1.4, -w*1.15), (w*4.4, -w*.2), (w*6.6, w*1.7, 1), (w*4.0, w*.55), (w*1.2, w*.5), (-w*1.2, w*.5), (-w*4.2, w*.75)]; return m+S(T_, NUIT)+trait(courbe([(-w*7.2, w*2.1), (-w*4.6, 0), (-w*1.4, -w*1.02), (w*1.4, -w*1.02), (w*4.4, -w*.08), (w*6.4, w*1.6)], 7), w*.10, w*.22, cl)+S([(-w*.9, -w*1.2), (w*.9, -w*1.2), (w*.8, w*.7), (-w*.8, w*.7)], J[9])
    if q == 'pelle': return g(f'translate(0 {-w*3.4})', m)+S([(-w*2.0, w*.8), (-w*2.2, -w*2.4), (-w*1.3, -w*4.6), (0, -w*5.5), (w*1.3, -w*4.6), (w*2.2, -w*2.4), (w*2.0, w*.8), (w*.6, w*1.2), (-w*.6, w*1.2)], NUIT)+trait(courbe([(-w*2.0, w*.6), (-w*2.1, -w*2.4), (-w*1.2, -w*4.5), (0, -w*5.3), (w*1.1, -w*4.7)], 7), w*.2, w*.12, cl)+trait([(0, -w*3.8), (0, w*.9)], w*.2, w*.5, J[8])
    return m+p(poly([(-w*.5, 0), (-w*.2, -w*2.6), (w*.5, -w*2.9), (w*.46, 0)]), NUIT)+trait([(-w*.4, 0), (-w*.12, -w*2.5)], w*.16, w*.12, cl)
def ruban(P_, R_, k0, k1):
    """La bande d'une forme effilée entre deux génératrices (−1 = bord haut, 1 = bord bas), le long d'un axe P_ de demi-largeurs R_."""
    n = len(P_); H_, B_ = [], []
    for i, (x, y) in enumerate(P_):
        u, v = P_[max(0, i-1)], P_[min(n-1, i+1)]; L = math.hypot(v[0]-u[0], v[1]-u[1]) or 1; nx, ny = -(v[1]-u[1])/L, (v[0]-u[0])/L; H_.append((x+nx*R_[i]*k0, y+ny*R_[i]*k0)); B_.append((x+nx*R_[i]*k1, y+ny*R_[i]*k1))
    return poly(H_+B_[::-1])
def p15():
    """Tout près : la pointe d'un pic et la pointe d'une baïonnette, face à face ; un flocon passe entre les deux. Tout au loin, sous elles, les deux camps et la mine. Pour animer : les pointes tremblent et se rapprochent, le flocon tombe."""
    M.ton('jaune'); r = random.Random(155); hz = 1096; gx, gy = 548, 640; s = fond('#0b1115')+halo(gx, gy+40, (820, 660, 520, 396, 286, 190), ('#111a1f', '#182328', '#253029', '#3e432d', '#66672f', '#999538'), 5, .96)+halo(gx, gy+20, (118, 74), (J[2], J[1]), 6)
    for _ in range(150):
        a = r.uniform(0, math.tau); d = r.uniform(210, 820); l = r.uniform(18, 80); u, v = math.cos(a), math.sin(a)*.96; s += trait([(gx+u*d, gy+30+v*d), (gx+u*(d+l), gy+30+v*(d+l))], r.uniform(1.6, 5), .8, lum(max(2, min(9.2, d/92+r.choice((-1., .9))))), .5)
    # tout au loin : les deux camps, gros comme des fourmis
    s += pays2(hz, 21, vide=(400, 690)); z = .22; s += g(f'translate({544-540*z:.1f} {hz+3-760*z:.1f}) scale({z})', M.mine(ouverte=False, fumee=False))+dune(lambda x: hz+4*math.sin(x/170), 1420, N[5], r, grain=240, amp=.7)
    for m in (1, 0):                                                         # deux masses noires, comme deux marées ; on n'y voit que des lampes, ou de l'acier
        for k in range(4):
            y0 = hz+10+k*26; h = 9+k*4.2; lim = 446-k*26; X = -20; C = []
            while X < lim+30: d = max(0, X-lim+50)/80; C.append((X, y0+d*d*46-h*r.uniform(.5, 1.3))); C.append((X+h*.55, y0+d*d*46+h*r.uniform(-.1, .35))); X += h*1.25
            P_ = C+[(lim+44, y0+74), (lim-60, y0+92), (-20, y0+96)]; P_ = [(x if m else 1080-x, y) for x, y in P_]; c = teinte(NUIT, (J[6] if m else N[5]), .42-.13*k); s += p(poly(lissage(P_, 3)), c)+''.join(trait([(x-h*.3*(1 if m else -1), y+1), (x+h*.2*(1 if m else -1), y-.4)], 1.8, 1, J[4] if m else N[4]) for x, y in P_[:-3:2] if r.random() < .6)
            for _ in range(15 if m else 40):
                x = r.uniform(-10, lim-6) if m else 1080-r.uniform(-10, lim-6); y = y0+r.uniform(-6, 30)
                if m: s += el(round(x), round(y), h*1.5, h*1.35, J[4], op=.34)+el(round(x), round(y), h*.8, h*.74, J[3], op=.6)+el(round(x), round(y), h*.30, h*.36, J[0])
                else: a = r.uniform(-1.2, 1.2); s += trait([(x, y+6), (x+a, y-h*1.7)], h*.13+.5, .8, N[4])+trait([(x+a*.7, y-h*1.0), (x+a*1.1, y-h*2.3)], h*.13+.4, .4, N[0] if r.random() < .5 else N[2])
    s += p(poly([(-20, hz+196)]+[(x, hz+168-34*math.cos((x-540)/200)+5*math.sin(x/40)) for x in range(-20, 1101, 12)]+[(1100, 1400), (-20, 1400)]), teinte(N[5], N[6], .4))
    # le pic : un œil forgé, un manche de frêne, une pointe longue et courbe
    s += trait([(116, 330), (104, 800), (70, 1440)], 92, 118, NUIT)+trait([(88, 420), (76, 800), (36, 1440)], 26, 34, J[8])+trait([(150, 430), (140, 800), (112, 1440)], 9, 13, J[3])
    for _ in range(26): y = r.uniform(470, 1330); x = 104-(y-400)*.042+r.uniform(-34, 34); s += trait(courbe([(x, y), (x+r.uniform(-4, 4), y+46), (x+r.uniform(-7, 5), y+r.uniform(80, 170))], 4), 3.4, 1, J[7])
    A = courbe([(-90, 402), (40, 330), (170, 318), (300, 372), (412, 474), (522, 622)], 16); n = len(A); W_ = [58+34*math.exp(-((i-n*.36)/9)**2) if i < n*.42 else 62*(1-(i-n*.42)/(n*.58))**.80+.6 for i in range(n)]
    s += p(ruban(A, W_, -1, 1), NUIT)+p(ruban(A, W_, -1, -.30), '#8b8736')+p(ruban(A, W_, -1, -.62), J[3])+p(ruban(A, W_, -.30, .34), '#262d2a')+p(ruban(A, [w if i > 26 else 0 for i, w in enumerate(W_)], .72, 1), J[7])
    s += p(ruban(A[34:], [max(1.2, w*.20) for w in W_[34:]], -5, -4), J[0])
    for _ in range(70):                                                      # les coups de marteau, les éclats, la rouille
        i = r.randint(3, n-8); x, y = A[i]; w = W_[i]; v = r.uniform(-.85, .6); a = math.atan2(A[i+1][1]-y, A[i+1][0]-x); X, Y = x-math.sin(a)*w*v, y+math.cos(a)*w*v; q = r.uniform(5, 17)*w/60; s += g(f'translate({X:.0f} {Y:.0f}) rotate({math.degrees(a):.0f})', S(galet(0, 0, q, q*.42, r, .2, 7), teinte(J[3] if v < -.3 else '#262d2a', NUIT if r.random() < .55 else J[1], r.uniform(.14, .34)), n=3))
    s += S([(34, 236, 1), (190, 232, 1), (204, 300), (200, 412), (186, 470, 1), (44, 474, 1), (28, 410), (26, 300)], NUIT)+S([(46, 246, 1), (180, 242, 1), (190, 292), (40, 298)], J[4])+trait([(46, 246), (180, 243)], 6, 6, J[2])+S([(150, 300), (190, 296), (188, 400), (176, 456), (146, 458)], J[8])+trait(courbe([(196, 300), (192, 400), (180, 462)], 5), 6, 5, J[3])
    s += S([(40, 236, 1), (70, 214), (116, 222), (160, 208), (188, 232, 1), (116, 244)], N[1])
    # la baïonnette : le canon, la douille, une lame à gorge ; la foule d'en face brille dedans
    ax, ay, bx, by = 1010, 424, 574, 650; ln = math.hypot(bx-ax, by-ay); an = math.degrees(math.atan2(by-ay, bx-ax))
    q = p(poly([(-700, 28), (150, 34), (150, 96), (-700, 104)]), NUIT)+p(poly([(-700, 38), (150, 42), (150, 54), (-700, 52)]), N[3])+p(poly([(-700, 84), (150, 80), (150, 90), (-700, 97)]), N[6])+el(150, 65, 13, 31, N[6])+el(151, 65, 7, 18, NUIT)            # le canon, sous la lame
    lame = [(150, -30, 1), (210, -35), (ln*.66, -25), (ln*.88, -10), (ln, 0, 1), (ln*.88, 9), (ln*.66, 24), (210, 33), (150, 30, 1)]; dl = poly(lissage(lame, 8)); m = N[4]
    q += p(dl, m)+clip(dl, p(poly([(140, -40), (ln, -40), (ln, 0), (ln*.66, -9), (140, -11)]), N[1])+p(poly([(140, -40), (ln-20, -40), (ln-20, -4), (ln*.66, -19), (140, -25)]), '#ffffff')+p(poly([(140, 13), (ln*.66, 10), (ln, 0), (ln, 40), (140, 40)]), N[6])+p(poly([(190, -6), (ln-150, -4), (ln-120, 0), (ln-150, 4), (190, 7)]), '#1c2930')
             +''.join(el(round(x), round(y), w, h, c, op=.95) for x, y, w, h, c in [(r.uniform(180, ln-60), r.uniform(-1, 26), r.uniform(3, 8), r.uniform(1.6, 3.4), r.choice((J[2], J[2], J[1], J[3]))) for _ in range(38)])+''.join(trait([(x, -38+r.uniform(0, 26)), (x+r.uniform(20, 90), -36+r.uniform(0, 26))], 2, .8, N[3]) for x in [r.uniform(160, ln-90) for _ in range(16)]))+trait([(150, 30), (ln*.66, 24), (ln*.88, 9), (ln, 0)], 3, 2, J[2])
    q += S([(56, -40, 1), (150, -42, 1), (158, 0), (150, 100, 1), (56, 102, 1), (48, 30)], NUIT)+S([(66, -32, 1), (138, -34, 1), (142, -8), (64, -6)], N[2])+S([(64, 2), (142, 0), (141, 40), (62, 42)], N[5])+trait([(128, -40), (130, 100)], 13, 13, NUIT)+trait([(136, -38), (138, 96)], 4, 4, N[2])+el(92, 14, 13, 13, NUIT)+el(90, 11, 6, 6, N[2])
    s += g(f'translate({ax} {ay}) rotate({an:.2f}) scale(1 -1)', q)
    # le flocon, entre les deux pointes
    fl = ''.join(g(f'rotate({k*60})', trait([(0, 0), (0, -25)], 4, 2.4, '#ffffff')+trait([(0, -10), (-7, -17)], 2.6, 1.6, '#ffffff')+trait([(0, -10), (7, -17)], 2.6, 1.6, '#ffffff')+trait([(0, -17), (-5, -23)], 2.2, 1.4, '#ffffff')+trait([(0, -17), (5, -23)], 2.2, 1.4, '#ffffff')) for k in range(6)); s += g(f'translate({gx} {gy-44}) rotate(14)', fl)
    return s+nuit(548, 680, op=.15)+M.flocons(60, 15, c=N[1])


# ------------------------------------------------------------ 16 · vu du ciel
def p16(tir=False):
    """Vu du ciel, au lever du jour. En haut, la cour de la mine et un mince arc de soldats ; en bas, la foule qui monte comme une marée. Les ombres longues donnent le relief. Pour animer : la marée avance, l'arc ne bouge pas, les briques passent avec leur ombre."""
    r = random.Random(160); s = fond(N[4]); lx, ly = -.62, .78                    # la direction des ombres
    bruit = lambda x, y: math.sin(x/97+y/160)+.6*math.sin(x/43-y/71+2)+.5*math.sin((x+y)/31)
    for i in range(420):                                                     # la neige, en plaques soufflées
        x, y = r.uniform(-60, 1140), r.uniform(-40, 1400); a = r.uniform(30, 120); s += S(galet(x, y, a, a*r.uniform(.24, .5), r, .24, 9), teinte(N[4], (N[2], N[5], N[6])[r.choice((0, 0, 1, 1, 2))], r.uniform(.12, .42)), .75, n=4)
    ombre = lambda pts, h, c=NUIT, op=.55: p(poly([q for q in pts]+[(x+lx*h, y+ly*h) for x, y in pts[::-1]]), c, op=op)
    # la mine : des toits sous la neige, la tour, la cheminée couchée en ombre
    def toit(x, y, l, h, a, H_):
        R_ = lambda u, v: (x+u*math.cos(a)-v*math.sin(a), y+u*math.sin(a)+v*math.cos(a)); A = [R_(-l, -h), R_(l, -h), R_(l, h), R_(-l, h)]; B = [(u+lx*H_, v+ly*H_) for u, v in A]
        o = G_(unary_union([Polygon(A), Polygon(B)]).convex_hull, NUIT, .62)+p(poly(A), J[10])+p(poly([R_(-l+5, -h+5), R_(l-5, -h+5), R_(l-3, 0), R_(-l+3, 0)]), N[2])+p(poly([R_(-l+3, 3), R_(l-3, 3), R_(l-5, h-5), R_(-l+5, h-5)]), N[5])
        for _ in range(int(l/3)): u = r.uniform(-l+8, l-20); v = r.uniform(-h+8, -4); q = r.uniform(8, 30); o += trait([R_(u, v), R_(min(l-6, u+q), v)], 3, 1, teinte(N[2], N[0] if r.random() < .5 else N[4], .5))
        return o+trait([R_(-l+3, 1), R_(l-3, 1)], 5, 5, J[10])+''.join(p(poly([R_(u-6, h+1), R_(u+6, h+1), R_(u+10, h+17), R_(u-10, h+17)]), J[2], op=.75) for u in range(int(-l+20), int(l-10), 34))
    s += toit(250, 74, 180, 70, .10, 90)+toit(846, 60, 200, 66, -.13, 90)+toit(540, 128, 118, 84, .02, 130)
    s += p(poly([(700, 214), (724, 200), (724+lx*420, 200+ly*420), (712+lx*420, 214+ly*420)]), NUIT, op=.5)+el(712, 206, 26, 25, NUIT)+el(709, 203, 18, 17, J[7])+el(712, 206, 10, 9, NUIT)
    T0 = [(540+lx*a, 116+ly*a) for a in (0, 330)]; s += trait(T0, 30, 14, NUIT, .5)+g(f'translate({540+lx*360:.0f} {116+ly*360:.0f}) rotate(38)', el(0, 0, 66, 40, 'none', NUIT, 11)+''.join(tr(f'M0 0L{62*math.cos(a):.0f} {37*math.sin(a):.0f}', NUIT, 4) for a in [i*math.tau/8 for i in range(8)]), .5)
    s += p(poly([(516, 60), (564, 60), (570, 176), (510, 176)]), NUIT)+tr('M514 66L566 172M566 66L514 172', J[7], 6)+trait([(490, 116), (590, 116)], 17, 17, NUIT)+trait([(490, 112), (590, 112)], 4, 4, J[4])
    for a in (0, 26): s += trait(courbe([(520+a, 222), (500+a*1.1, 420), (380+a*1.2, 700), (330+a*1.3, 1000), (400+a*1.5, 1420)], 9), 4, 6, NUIT, .7)
    def deux(x, y, a, k, corps, tete, cl, fusil=False, h=1.):
        """Quelqu'un vu du dessus, tourné vers a, avec son ombre longue."""
        c, d = math.cos(a), math.sin(a); L = 40*k*h; o = S([(x-6*k, y), (x+lx*L*.5-7*k*ly, y+ly*L*.5+4*k*lx), (x+lx*L-4*k, y+ly*L), (x+lx*L*1.12, y+ly*L*1.12), (x+lx*L+4*k, y+ly*L), (x+lx*L*.5+7*k*ly, y+ly*L*.5-4*k*lx), (x+6*k, y)], NUIT, .56, n=3)
        if fusil: o += trait([(x+lx*L*.2+5*k, y+ly*L*.2), (x+lx*L*1.65+5*k, y+ly*L*1.65)], 2.4*k, .8*k, NUIT, .6)
        o += g(f'translate({x:.1f} {y:.1f}) rotate({math.degrees(a)+90:.0f}) scale({k:.2f})', S([(-11, 1), (-9, -4), (0, -5.4), (9, -4), (11, 1), (8, 5), (0, 6), (-8, 5)], corps, n=4)+(p(poly([(6, 5), (8.6, 5), (8.2, -20), (6.6, -20)]), NUIT)+p(poly([(6.8, -20), (8, -20), (7.4, -31)]), N[1]) if fusil else '')+S(galet(0, .4, 5.4, 5.6, r, .08, 7), tete, n=4)+S([(-4, -1.6), (0, -4.6), (4, -1.6), (0, -2.4)], cl, n=3))
        return o
    # l'arc des soldats, un seul rang
    A = []
    for i in range(27): u = i/13-1; A.append((540+u*400+r.uniform(-5, 5), 520-190*u*u+r.uniform(-4, 4), math.pi/2-u*.62))
    for x, y, a in sorted(A, key=lambda q: q[1]): s += deux(x, y, a+r.uniform(-.16, .16), 1.42, N[7], N[4], N[1], True, 1.5)
    if tir:                                                                  # la neige labourée là où la foule était, les briques retombées, des lampes perdues
        for _ in range(900): x, y = r.uniform(30, 1050), 640+r.random()**.7*400; s += g(f'translate({x:.0f} {y:.0f}) rotate({r.uniform(-60, 60):.0f})', el(0, 0, 2.6, 4.6, N[7], op=.55))
        for _ in range(34): x, y = r.uniform(150, 930), r.uniform(600, 960); a = r.uniform(0, 180); s += el(round(x-5), round(y+6), 11, 6, NUIT, op=.5)+brique16(x, y, a, .5)
        for _ in range(16):
            x, y = r.uniform(150, 930), r.uniform(720, 960); s += S(galet(x, y, 34, 26, r, .14, 9), J[4], .30, n=4)+S(galet(x, y, 17, 13, r, .14, 9), J[2], .55, n=4)+g(f'translate({x:.0f} {y:.0f}) rotate({r.uniform(0, 180):.0f})', p('M-9 -4H7V4H-9Z', NUIT)+p('M-4 -2.6H4V2.6H-4Z', J[0]))
    # la marée : dense au cœur, déchirée au bord ; chacun va à son pas
    F = []; tries = 0
    front = lambda x: 806+46*math.sin(x/118+.6)+30*math.sin(x/47)+18*math.sin(x/23+2)-70*math.exp(-((x-560)/150)**2)
    cases = {}
    if tir: front = lambda x: 1046+58*math.sin(x/118+.6)+36*math.sin(x/47)+18*math.sin(x/23+2)+90*math.exp(-((x-560)/170)**2)
    while tries < 26000 and len(F) < 1750:
        tries += 1; x, y = r.uniform(-20, 1100), r.uniform(690, 1400); d = y-front(x)
        if tir and -250 < d < -40 and r.random() < .05*(1+d/260): pass                 # ceux qui courent encore
        elif d < -46 or (d < 40 and r.random() > (d+50)/110) or bruit(x, y) < -1.25+min(0, (120-d)/300): continue
        c = (int(x//15), int(y//15)); 
        if any((x-u)**2+(y-v)**2 < 205 for i in (-1, 0, 1) for j in (-1, 0, 1) for u, v in cases.get((c[0]+i, c[1]+j), ())): continue
        cases.setdefault(c, []).append((x, y)); F.append((x, y))
    H_ = []; 
    for x, y in F:
        if r.random() < .085: H_.append((x, y))
    s += ''.join(S(galet(x, y+4, 62, 52, r, .14, 9), J[5], .16, n=4) for x, y in H_)
    for x, y in sorted(F, key=lambda q: q[1]):
        a = math.atan2(300-y, 540-x)+r.uniform(-.45, .45)+(math.pi if tir else 0); d = min([math.hypot(x-u, y-v) for u, v in H_] or [200]); t = 3.0+d/17; f = r.random(); s += deux(x, y, a, r.uniform(.92, 1.12), J[9] if f < .6 else J[8], lum(min(8, t+1.6)), lum(min(8.6, t)), False, r.uniform(.6, .85))
    for x, y in H_: s += el(round(x+8), round(y-5), 15, 14, J[3], op=.42)+el(round(x+8), round(y-5), 7.4, 7, J[1])+el(round(x+8), round(y-5), 3.4, 3.2, '#fffef0')
    if tir:
        # la salve : un seul banc de fumée, vu du dessus, qui roule vers la foule ; dedans, l'éclair de chaque coup
        def banc(q, l, h, graine):
            rr = random.Random(graine); B = []
            for x, y, a in A:
                for _ in range(4): u = rr.random(); B.append(Point(x+math.cos(a)*l*u+rr.uniform(-17, 17), y+math.sin(a)*l*u+rr.uniform(-9, 9)).buffer(q*rr.uniform(.55, 1.15)*(1-.30*u)))
            for _ in range(9): x, y, a = rr.choice(A); B.append(Point(x+math.cos(a)*l*1.15, y+math.sin(a)*l*1.15).buffer(q*rr.uniform(.4, .8)))
            return unary_union(B).buffer(20).buffer(-26).buffer(8)
        s += G_(translate(banc(38, 128, 0, 1), -34, 46), NUIT, .42)+G_(banc(40, 132, 0, 1), N[4], .92)+G_(banc(33, 112, 0, 2), N[3], .92)+G_(banc(25, 84, 0, 3), N[2])+G_(banc(16, 52, 0, 4), N[1])+G_(banc(8.5, 26, 0, 5), N[0])
        for x, y, a in A:
            L = r.uniform(26, 44); c, d = math.cos(a), math.sin(a); x += c*17; y += d*17; s += p(poly([(x-d*2, y+c*2), (x+c*L*.5-d*8, y+d*L*.5+c*8), (x+c*L, y+d*L), (x+c*L*.5+d*8, y+d*L*.5-c*8), (x+d*2, y-c*2)]), '#ffffff')
        for x, y, a in A: s += deux(x, y-3, a, 1.42, N[7], N[4], N[1], True, .01)
        return s+nuit(540, 640, op=.20)
    # les briques, en l'air : leur ombre est loin d'elles
    for i in range(22):
        x = r.uniform(170, 900); y = r.uniform(600, 800); h = r.uniform(30, 130); a = r.uniform(0, 180); e = .42+h/420; s += g(f'translate({x+lx*h:.0f} {y+ly*h:.0f}) rotate({a:.0f}) scale({e:.2f})', S([(-20, -10), (20, -10), (20, 10), (-20, 10)], NUIT, .42, n=3))+brique16(x, y, a, e)
    return s+nuit(540, 700, op=.20)
def brique16(x, y, a, e): return g(f'translate({x:.0f} {y:.0f}) rotate({a:.0f}) scale({e:.2f})', p('M-24 -11H18V11H-24Z', J[7])+p('M-24 -11L-16 -19H26L18 -11Z', J[2])+p('M18 -11L26 -19V3L18 11Z', NUIT))


# ------------------------------------------------------------ 17 · le même ciel, la salve
def p17():
    """Même cadre que le 16, sans bouger la caméra : la fumée blanche sort de l'arc et roule vers le bas ; la marée recule d'un coup et laisse la neige nue. Pour animer : l'éclair court le long de l'arc, la fumée avance, les lampes refluent."""
    return p16(True)


# ------------------------------------------------------------ 18 · au ras de la neige
QUATORZE_ = [(300, 1200, 1.0, -21), (846, 1052, .62, 17), (530, 1010, .52, 26), (66, 900, .37, 14), (972, 876, .32, 9), (352, 846, .28, -14), (706, 824, .24, 34), (196, 800, .21, -33), (500, 780, .18, 12), (878, 776, .17, -24), (62, 758, .15, 20), (630, 748, .135, -12), (1022, 742, .125, 28), (398, 732, .11, -28)]
def lanterne(k, mort=True):
    """Une lampe de mineur, avec du volume : cuivre, verre fendu, toile du tamis. Debout, base en (0, 0), 300 de haut."""
    c1, c2, c3 = (N[2], N[4], N[6]) if mort else (J[1], J[3], J[6]); v = ('#33454e', '#1c2930') if mort else (J[1], J[3]); o = ''
    o += tr('M-42 -262Q-46 -346 0 -352Q46 -346 42 -262', NUIT, 13)+tr('M-46 -276Q-48 -340 -8 -353', c2, 4)
    o += S([(-60, -204, 1), (-52, -250), (-30, -276), (0, -282), (30, -276), (52, -250), (60, -204, 1)], NUIT)+S([(-50, -210, 1), (-43, -248), (-24, -268), (-8, -270), (-16, -240), (-20, -210, 1)], c2)
    o += p('M-62 -210H62V-190H-62Z', c3)+p('M-62 -210H-14V-190H-62Z', c1)+p('M-54 -190H54V-78H-54Z', v[1])+p('M-54 -190H-8V-78H-54Z', v[0], op=.8)+S([(-46, -184), (-34, -184), (-36, -90), (-46, -88)], N[1] if mort else J[0], .7)
    if mort: o += tr('M10 -190L-6 -160L18 -136L2 -108L14 -78M-6 -160L-30 -150M18 -136L46 -128', N[1], 3.4)+p('M18 -136L46 -128L54 -150V-104L30 -100Z', NUIT)+trait([(0, -80), (0, -104)], 8, 4, NUIT)
    o += ''.join(p(f'M{x-5} -192H{x+5}V-76H{x-5}Z', NUIT)+tr(f'M{x-3} -190V-78', c2, 2.6) for x in (-52, -18, 18, 52))
    return o+S([(-64, -80, 1), (64, -80, 1), (70, -20), (62, 0, 1), (-62, 0, 1), (-70, -20)], NUIT)+S([(-56, -72, 1), (-12, -72, 1), (-14, -8, 1), (-54, -8, 1), (-61, -24)], c2)+trait([(-60, -74), (58, -74)], 6, 5, c1)+tr('M-58 -44H56', c3, 4)+''.join(el(x, -58, 4, 4, c1) for x in (-44, -22, 0))
def p18():
    """Au ras du sol. Une lampe de mineur couchée dans la neige, le verre fendu ; derrière, treize autres, de plus en plus loin. Pour animer : la dernière mèche s'éteint, la fumée monte, la neige commence à les couvrir."""
    M.ton('jaune'); r = random.Random(18); hz = 690; s = fond('#0f171c')+halo(540, 700, (820, 640, 480, 330, 200), ('#141e23', '#1e2a2e', '#2e3832', '#4c5034', '#77763a'), 6, .56)
    for _ in range(120): x = r.uniform(-40, 1080); y = r.uniform(20, 640); l = r.uniform(40, 190); s += trait(courbe([(x, y), (x+l*.5, y-r.uniform(2, 9)), (x+l, y)], 3), r.uniform(2, 7), .8, teinte('#182329', N[4] if r.random() < .6 else NUIT, r.uniform(.12, .4)), .7)
    z = .26; s += g(f'translate({560-540*z:.1f} {hz+4-760*z:.1f}) scale({z})', M.mine(ouverte=False, fumee=False))
    for i, (y, c) in enumerate(((694, N[4]), (770, teinte(N[4], N[5], .35)), (900, teinte(N[4], N[5], .75)), (1080, teinte(N[5], N[6], .35)))): s += dune(lambda x, y=y, i=i: y+(3+i*4)*math.sin(x/(260+i*60)+i*1.9), 1420, c, r, grain=170+i*30, amp=.4+i*.24)
    pas = []
    for q in range(13):                                                      # des pas qui fuient, dans tous les sens
        x = r.uniform(60, 1020); y = r.uniform(1300, 1390) if q < 7 else r.uniform(900, 1100); vx = r.uniform(-34, 34); k = 0
        while y > 716 and k < 40: e = (y-660)/540; pas.append((x+(13 if k % 2 else -13)*e, y, e, vx)); x += vx*e; y -= 58*e; k += 1
    for x, y, e, vx in pas: s += g(f'translate({x:.0f} {y:.0f}) rotate({vx*.9:.0f}) scale({e:.2f} {e*.72:.2f})', S([(-9, 17), (-11, -4), (-7, -22), (0, -27), (7, -22), (11, -4), (9, 17), (0, 22)], '#18242b', .62, n=4)+trait(courbe([(-11, 2), (-8, 19), (0, 25), (8, 19), (11, 2)], 4), 4, 3, N[3], .5))
    for x, v, k, a in sorted(QUATORZE_, key=lambda q: q[1]):
        vive = k == .62; e = k*1.16
        if vive: s += g('', halo(x, v-30*k, (400*k, 280*k, 170*k), (J[4], J[3], J[2]), 5, .46), .46)
        else: s += S(galet(x+70*k, v+6*k, 190*k, 30*k, r, .08, 10), NUIT, .42)
        s += g(f'translate({x} {v+34*e:.1f}) rotate({a}) scale({e:.3f})', lanterne(e, not vive))
        s += S([(x-200*k, v+40*k), (x-120*k, v+6*k), (x-50*k, v-8*k), (x+10*k, v+8*k), (x+64*k, v-4*k), (x+140*k, v+12*k), (x+214*k, v+42*k), (x+90*k, v+60*k), (x-90*k, v+62*k)], teinte(N[4], N[5], min(1, k*1.1)) if not vive else J[3])+trait(courbe([(x-150*k, v+16*k), (x-50*k, v-7*k), (x+10*k, v+9*k), (x+64*k, v-3*k), (x+150*k, v+15*k)], 6), 5*k+.6, 4*k+.6, N[2] if not vive else J[0])
        if not vive:                                                         # le dernier souffle de fumée
            X, Y = x+math.sin(math.radians(a))*318*e, v-math.cos(math.radians(a))*300*e; H_ = 420*k+26; s += p(poly(lissage([(X, Y, 1), (X+18*k, Y-H_*.2), (X-26*k, Y-H_*.42), (X+30*k, Y-H_*.66), (X-6*k, Y-H_*.84), (X+34*k, Y-H_, 1), (X+20*k, Y-H_*.84), (X+62*k, Y-H_*.66), (X+4*k, Y-H_*.42), (X+44*k, Y-H_*.2), (X+14*k, Y, 1)], 7)), N[2], op=.40)
    return s+M.flocons(150, 22, c=N[1])


if __name__ == '__main__':
    out = Path('out/germinal-jaune'); out.mkdir(parents=True, exist_ok=True)
    for n in ([int(a) for a in sys.argv[1:]] or (15, 16, 17, 18)): Image.fromarray(image(globals()[f'p{n}']())).save(out/f'p{n:02}.jpg', quality=95)
