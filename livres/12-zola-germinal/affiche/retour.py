"""Germinal en jaune, plans 19 à 25 : les places vides, les pierres, le puits, la marmite, le retour. python3 livres/12-zola-germinal/affiche/retour.py [numéros] → out/germinal-jaune"""
from fusillade import *
from suite import masure, homme
import re


# ------------------------------------------------------------ 19, 20 · la table du 8, des places se vident
def p19():
    """Même cadre que le 8. Une petite place est vide, son bol retourné. Pour animer : une ombre d'enfant s'efface du sol."""
    return p8b((7,), .9, False)
def p20():
    """Même cadre. La place du père se vide à son tour ; la bougie baisse. Pour animer : la plus grande ombre s'efface."""
    return p8b((7, 1), 2.0, False)


# ------------------------------------------------------------ 21 · les pierres
def caillou(x, y, q, a, r, clair):
    """Une pierre qui vole : trois faces, une arête au jour."""
    P_ = [(u*q, v*q) for u, v in galet(0, 0, 1, .78, r, .13, 11)]; m = S(P_, J[9]); id_ = f'c{abs(int(x*7+y*13))}'
    L = [(-1.2, -.25), (-.5, -.12), (-.1, -.30), (.4, -.22), (1.2, -.42), (1.2, -1.2), (-1.2, -1.2)]; L2 = [(-1.2, .16), (-.55, .10), (-.1, .02), (.35, .12), (1.2, -.12), (1.2, -1.2), (-1.2, -1.2)]; v_ = lambda pts: S([(u*q, v*q) for u, v in pts], '#')
    o = m+clip(chem(P_, True) if False else re.search(r' d="([^"]+)"', m).group(1), S([(u*q, v*q) for u, v in L2], J[7])+S([(u*q, v*q) for u, v in L], clair)+S([(-1.2*q, -.52*q), (-.3*q, -.62*q), (.3*q, -.56*q), (1.2*q, -.72*q), (1.2*q, -1.3*q), (-1.2*q, -1.3*q)], J[1])
        +''.join(el(round(r.uniform(-.7, .7)*q, 1), round(r.uniform(-.5, .5)*q, 1), round(q*r.uniform(.03, .09), 1), round(q*r.uniform(.02, .06), 1), NUIT, op=.45) for _ in range(9)))
    return g(f'translate({x:.0f} {y:.0f}) rotate({a*.5:.0f})', o)
def p21():
    """Du côté de ceux qui jettent. Au bout de la rue, tout petit, Étienne. Les portes sont ouvertes, les pierres partent. Pour animer : les pierres filent vers lui en rapetissant, il ne lève pas les bras."""
    M.ton('jaune'); r = random.Random(210); vx, vy = 540, 548; s = M.ciel(r=0, bas=vy)+g('', halo(vx, vy-6, (470, 340, 230, 140), ('#28353a', '#3e4634', '#6a6b33', '#a19d3a'), 4, .62), .9)+pays2(vy+3, 23)
    s += dune(lambda x: vy+2*math.sin(x/90), 1420, N[4], r, grain=200, amp=.6)
    q = lambda sg, u, h, k: (vx+sg*u*k, vy+(330-h)*k)                         # u : écart à l'axe ; h : hauteur ; k : proximité
    for i in range(420):                                                     # la neige piétinée de la rue
        k = .12+r.random()**1.5*2.3; x, y = q(1, r.uniform(-215, 215), 0, k); s += el(round(x), round(y), round(11*k, 1), round(4.4*k, 1), N[6] if r.random() < .7 else N[3], op=.45)
    K = [.16, .20, .25, .31, .39, .49, .61, .77, .97, 1.22, 1.54, 1.95]
    for i, (k0, k1) in enumerate(zip(K, K[1:])):
        m = min(1, i/8)
        for sg in (-1, 1):
            mur = teinte('#26333b', NUIT, m); s += p(poly([q(sg, 236, 0, k0), q(sg, 236, 270, k0), q(sg, 236, 270, k1), q(sg, 236, 0, k1)]), mur)+p(poly([q(sg, 236, 0, k1), q(sg, 236, 270, k1), q(sg, 420, 455, k1), q(sg, 600, 270, k1), q(sg, 600, 0, k1)]), teinte(mur, '#000000', .35))
            s += p(poly([q(sg, 216, 262, k0), q(sg, 420, 462, k0), q(sg, 420, 470, k1), q(sg, 214, 262, k1)]), teinte(N[3], N[6], m*.55))+trait([q(sg, 216, 262, k0), q(sg, 214, 262, k1)], 6*k0, 7*k1, N[1])+p(poly([q(sg, 330, 400, mix(k0, k1, .5)), q(sg, 330, 520, mix(k0, k1, .5)), q(sg, 330, 520, mix(k0, k1, .72)), q(sg, 330, 385, mix(k0, k1, .72))]), NUIT)
            for a, b, h0, h1, al in ((.14, .34, 0, 168, (i*2+sg) % 5 in (0, 1, 3)), (.56, .84, 78, 178, r.random() < .5)):
                ka, kb = mix(k0, k1, a), mix(k0, k1, b); c = J[2] if al else teinte(mur, N[4], .3); s += p(poly([q(sg, 235, h0, ka), q(sg, 235, h1, ka), q(sg, 235, h1, kb), q(sg, 235, h0, kb)]), c)
                if al and h0 == 0: s += p(poly([q(sg, 234, 0, ka), q(sg, 234, 0, kb), q(sg, 60, 0, kb*1.12), q(sg, 96, 0, ka*.95)]), J[3], op=.36)
                if al and h0 == 0 and i > 2:                                  # quelqu'un dans la porte : une épaule, un bras déjà en arrière
                    X, Y = q(sg, 226, 0, mix(ka, kb, .55)); e = kb*150/185; T_, C_ = ouvrier(r.choice(GENRES[:10]), r); s += G_(place(unary_union([C_, T_, bras_((sg*15, 26), sg*128, sg*168, 42, 42, (8, 7, 5.4))]), X, Y-164*e, e), NUIT)
    k = .40; X, Y = q(1, 0, 0, k); E = orateur((14, 6), (-14, -6)); e = 150*k/104; s += el(X, Y+2, 26, 5, NUIT, op=.5)+G_(translate(scale(E, e, -e*1.5, origin=(0, 0)), X, Y), NUIT, .5)+G_(place(E, X, Y, e), NUIT)
    for x, y, a, d in ((250, 250, 104, 20), (806, 190, 122, -30), (930, 470, 82, 45), (128, 560, 90, -12), (430, 236, 56, 64), (660, 300, 48, 10), (356, 410, 40, -40), (742, 446, 40, 30), (470, 392, 24, 0), (612, 440, 21, 50), (516, 520, 13, 20), (566, 548, 11, -30)):
        s += p(poly([(x-a*.5*(1 if x < 540 else -1), y+a*.2), (x+(x-540)*a/230, y+(y-600)*a/300+a*1.3), (x+a*.5*(1 if x < 540 else -1), y+a*.5)]), J[4], op=.20)+caillou(x, y, a, d, r, J[3] if a > 45 else J[2])
    for x, y, a in ((420, 760, 13), (640, 790, 15), (500, 830, 16), (590, 734, 9), (330, 900, 24), (740, 960, 27)): s += el(x+a*.3, y+a*.7, a*1.2, a*.3, NUIT, op=.5)+caillou(x, y, a, r.uniform(-30, 30), r, J[4])
    return s+nuit(540, 620)+M.flocons(70, 21, c=N[2])


# ------------------------------------------------------------ 22 · le puits
def p22():
    """La terre coupée en deux. En haut, minuscule, il s'en va. En dessous, le puits descend, noir, interminable. Pour animer : il marche vers la gauche ; la caméra ne le suit pas, elle glisse un peu vers le fond."""
    M.ton('jaune'); r = random.Random(220); y0 = 372; px, pw = 640, 52; s = M.ciel(r=0, bas=y0)+halo(px, y0-60, (420, 310, 210, 130), ('#26343a', '#3b4334', '#67682f', '#a39f3b'), 4, .8)+pays2(y0+3, 24, vide=(480, 800))
    z = .42; s += g(f'translate({px-540*z:.1f} {y0+3-760*z:.1f}) scale({z})', M.mine(ouverte=False, fumee=False))
    # les couches de la terre
    C = [(y0, '#4a5a60'), (412, '#39464c'), (486, '#2c373d'), (590, '#333c3a'), (668, '#1c2529'), (748, '#262f33'), (880, '#171e22'), (950, '#20292e'), (1090, '#131a1d'), (1172, '#1a2226'), (1300, '#0e1417')]
    for i, (y, c) in enumerate(C):
        f = lambda x, y=y, i=i: y+(0 if i == 0 else 9*math.sin(x/(130+i*17)+i*1.3)+4*math.sin(x/(37+i*3)+i)); L = [(x, f(x)) for x in range(-20, 1111, 12)]; s += p(poly(L+[(1110, 1420), (-20, 1420)]), c); b = C[i+1][0] if i+1 < len(C) else 1400
        for _ in range(int((b-y)*1.5)):
            x = r.uniform(-20, 1080); v = f(x)+r.uniform(6, b-y); l = r.uniform(12, 76); s += trait(courbe([(x, v), (x+l*.5, v+r.uniform(-4, 4)), (x+l, v+r.uniform(-3, 3))], 3), r.uniform(1.4, 4), .8, teinte(c, N[3] if r.random() < .45 else NUIT, r.uniform(.12, .36)))
        if i in (4, 6, 8, 10):                                                # les veines de charbon : des éclats qui brillent un peu
            for _ in range(120): x = r.uniform(-10, 1090); v = f(x)+r.uniform(6, max(12, b-y-8)); a = r.uniform(4, 13); s += p(poly(galet(x, v, a, a*.6, r, .3, 5)), teinte(NUIT, J[4] if r.random() < .16 else N[4], r.uniform(.1, .42)))
    s += p(poly([(x, y0-3-3*math.sin(x/31)) for x in range(-20, 1111, 10)]+[(x, y0+9+4*math.sin(x/47)) for x in range(1110, -21, -10)]), N[1])
    # les galeries : vides, étayées, une seule lampe oubliée
    for j, (y, x0, x1) in enumerate(((700, 120, 1010), (912, -20, 900), (1128, 230, 1100), (1330, 60, 980))):
        h = 46; F = lambda x: y+5*math.sin(x/90+j); s += p(poly([(x, F(x)-h+4*math.sin(x/23)) for x in range(x0, x1+1, 14)]+[(x, F(x)) for x in range(x1, x0-1, -14)]), '#070b0d')+''.join(trait([(x, F(x)), (x+r.uniform(-3, 3), F(x)-h)], 6, 5, J[7])+trait([(x-11, F(x)-h+3), (x+12, F(x)-h+3)], 5, 5, J[7]) for x in range(x0+24, x1-10, 62) if abs(x-px) > pw)
        s += trait([(x, F(x)-2) for x in range(x0, x1, 30)], 2, 2, N[4])
        for x in ((330,), (742, 790), (420, 470, 520), (860,))[j]: s += p(f'M{x-15} {F(x)-20:.0f}h30l-4 14h-22Z', J[8])+trait([(x-15, F(x)-20), (x+15, F(x)-20)], 2.6, 2.6, J[5])
    X, Y = 296, 1124; s += clip(f'M200 {Y-52}H420V{Y+8}H200Z', halo(X, Y-18, (96, 66, 38), (J[6], J[4], J[3]), 5, .6))+lampe(X, Y-36, .42, False)
    # le puits
    s += p(poly([(px-pw, y0-4), (px+pw, y0-4), (px+pw-3, 1420), (px-pw+3, 1420)]), '#05080a')
    for y in range(y0+10, 1400, 26): k = max(.12, 1-(y-y0)/760); s += trait([(px-pw, y), (px-pw+13, y)], 9, 8, teinte('#05080a', '#8d8a3c', .75*k))+trait([(px+pw-13, y), (px+pw, y)], 9, 8, teinte('#05080a', N[3], .75*k))
    for y in range(y0+60, 1400, 104): s += trait([(px-pw+12, y), (px+pw-12, y)], 7, 7, teinte('#05080a', N[4], .5*max(.15, 1-(y-y0)/800)))
    s += p(poly([(px-30, y0), (px+30, y0), (px+15, 760), (px-15, 760)]), J[4], op=.14)+trait([(px-4, y0-10), (px-4, 1400)], 2.6, 2, N[4])+trait([(px+5, y0-10), (px+5, 1400)], 2.6, 2, N[4])
    s += g('', halo(300, y0-46, (92, 60), (N[4], N[3]), 6, .7), .45)
    for i in range(24): x = 566-i*11.2; s += el(round(x), round(y0-1+(i % 2)*3), 3.6, 1.6, N[4])
    s += G_(place(marcheur(0), 300, y0-1, .78, -1), NUIT)
    return s+nuit(560, 660, op=.18)


# ------------------------------------------------------------ 23 · le fond de la marmite
def p23():
    """On est au fond de la marmite. Elle est vide. Autour du bord, penchés, ceux qui restent. Pour animer : une goutte tombe, les têtes se regardent, puis s'écartent une à une."""
    r = random.Random(230); cx, cy, R_ = 540, 600, 330; s = fond('#07090b'); T_ = ['#0c1012', '#11171a', '#171f22', '#1e282a', '#273230', '#333c33', '#454b34']
    for i, c in enumerate(T_): k = 2.55-i*.215; s += p(onde(cx, cy+(k-1)*150, R_*k, R_*k*1.02, i, .012, 26), c)
    for _ in range(420):                                                     # la fonte : des rayures en rond, des croûtes
        a = r.uniform(0, math.tau); k = r.uniform(1.10, 2.5); da = r.uniform(.03, .22); yc = cy+(k-1)*150; c = teinte(T_[max(0, min(6, int((2.55-k)/.215)))], J[3] if r.random() < .5 else NUIT, r.uniform(.12, .42)); s += trait([(cx+R_*k*math.cos(a+da*j/5), yc+R_*k*1.02*math.sin(a+da*j/5)) for j in range(6)], r.uniform(1.4, 5), .8, c)
    # l'ouverture : la pièce, la lumière, les poutres du plafond
    o = fond(J[4])+halo(cx+20, cy-20, (330, 250, 170, 96), (J[3], J[2], J[1], J[0]), 5)+''.join(trait([(cx-400, cy-300+i*150+r.uniform(-8, 8)), (cx+400, cy-330+i*150+r.uniform(-8, 8))], 30, 30, J[5], .55) for i in range(5)); s += clip(onde(cx, cy, R_, R_, 9, .008, 26), o)
    # les têtes : une par place qui reste, chacune penchée vers nous
    q = ''
    for a, k, g_, t in ((-90, 3.5, 'chignon', -5), (-38, 3.0, 'epis', 9), (18, 2.55, 'nattes', -8), (72, 2.35, 'epis', 10), (124, 2.5, 'nu', -8), (172, 3.6, 'bonnet', 6), (-138, 3.3, 'chauve', 8)):
        b = math.radians(a); d = R_-25*k; X, Y = cx+d*math.cos(b), cy+d*math.sin(b); H_ = rotate(tete_(g_), t, origin=(0, 0)); C_ = fondu(unary_union([membre([(0, 4, 4.4), (0, 16, 6)]), forme([(-5, 11), (-15, 16), (-24, 27), (-30, 70, 1), (30, 70, 1), (24, 27), (15, 16), (5, 11)])]), .8); rot = a-90
        F = translate(rotate(scale(unary_union([H_, C_]), k, k, origin=(0, 0)), rot, origin=(0, 0)), X, Y); q += G_(F, NUIT)+lisere(F, -4*math.cos(b), -4*math.sin(b), J[1])
    s += clip(onde(cx, cy, R_+3, R_+3, 9, .008, 26), q)
    # le bord, épais, et l'anse
    s += p(onde(cx, cy, R_+24, R_+24, 9, .008, 26)+onde(cx, cy, R_-2, R_-2, 9, .008, 26), '#0a0e10').replace('fill=', 'fill-rule="evenodd" fill=', 1)+trait([(cx+(R_+1)*math.cos(math.pi*(.12+.76*i/40)), cy+(R_+1)*math.sin(math.pi*(.12+.76*i/40))) for i in range(41)], 5, 5, J[2])
    # au fond, sous nous : trois miettes, une cuillère, une goutte
    s += S([(300, 1290), (440, 1238), (600, 1232), (760, 1262), (800, 1310), (640, 1348), (440, 1346)], '#1d2627', .8)+g('translate(610 1236) rotate(24)', S([(-128, 0), (-104, -26), (-56, -30), (-26, -9), (-10, -7), (230, -10), (250, 0), (230, 10), (-10, 7), (-26, 9), (-56, 30), (-104, 26)], '#0a0e10')+S([(-114, -3), (-96, -20), (-58, -23), (-34, -6), (-60, 4), (-98, 6)], N[4])+trait([(-20, -5), (238, -7)], 4, 4, N[2]))
    s += ''.join(S(galet(x, y, a, a*.7, r, .2, 7), J[4]) for x, y, a in ((372, 1286, 11), (404, 1304, 7), (356, 1312, 6)))+S([(540, 960, 1), (550, 990), (548, 1006), (540, 1012), (532, 1006), (530, 990)], J[1])
    return s+nuit(540, 640, op=.16)


# ------------------------------------------------------------ 24, 25 · le retour
def vallon(lui=False):
    """Un grand vallon de neige, de nuit, vu de très loin. Tout en bas, la mine. Une trace descend vers elle."""
    M.ton('jaune'); r = random.Random(240); s = M.ciel(r=0, bas=430)+pays2(452, 25, vide=(560, 960)); mx, my = 770, 520
    s += halo(mx, my-50, (330, 236, 150), ('#27343a', '#3f4733', '#77773a'), 4, .72); z = .46; s += S([(-20, 452, 1), (300, 446), (620, 470), (1100, 448, 1), (1100, 1400, 1), (-20, 1400, 1)], N[5])+g(f'translate({mx-540*z:.1f} {my-760*z:.1f}) scale({z})', M.mine(ouverte=True, fumee=False))
    s += clip(f'M0 {my-2}H1080V1400H0Z', halo(mx, my+14, (210, 140, 78), (J[6], J[5], J[4]), 5, .30))
    # trois versants, le plus proche en bas à gauche
    s += dune(lambda x: my+4+34*(1-math.exp(-((x-770)/330)**2)), 1420, teinte(N[4], N[5], .7), r, grain=240, amp=.6)
    s += dune(lambda x: 664+52*math.sin(x/250+2.2)+16*math.sin(x/97), 1420, teinte(N[5], N[6], .25), r, grain=260, amp=.9)
    s += dune(lambda x: 838+.10*x+70*math.sin(x/330+.4), 1420, teinte(N[5], N[6], .55), r, grain=320, amp=1.2)
    cx = lambda u: mix(168, 770, u)+118*math.sin(u*5.2)*(1-u); cy = lambda u: 1310-(1310-my-8)*(1-(1-u)**1.5)            # u : 0 tout près, 1 à la porte
    ech = lambda y: 14+(y-my)*.125
    def pas(dec, u1, graine):
        rr = random.Random(graine); o = ''; u = 0
        while u < u1: y = cy(u); e = ech(y)/100; x = cx(u)+dec*e*100; j = rr.choice((-1, 1)); o += S([(x-7*e+j*9*e, y+5*e), (x+j*9*e, y-9*e), (x+7*e+j*9*e, y-2*e), (x+3*e+j*9*e, y+8*e)], NUIT, .62, n=3)+trait([(x-7*e+j*9*e, y+6*e), (x+5*e+j*9*e, y+8*e)], 2.4*e, 1.4*e, N[2], .7); u += .012*(e*1.5+.35)
        return o
    for x, h, gr in ((64, 330, 3), (330, 210, 8), (1010, 300, 5)): y = {64: 1010, 330: 836, 1010: 1010}[x]; s += arbre(x, y, h*.085, y-h, NUIT, N[4], gr, 1 if x < 700 else -1, 8)+S([(x-h*.2, y+6, 1), (x-h*.05, y-7), (x+h*.10, y-5), (x+h*.22, y+7, 1), (x, y+13)], N[4])
    s += pas(0, .56, 1); s += pas(.42, .37, 2) if lui else ''
    for u, dec, g_ in ([(.56, 0, 'bonnet')]+([(.37, .42, 'casquette')] if lui else [])):
        y = cy(u); t = ech(y); x = cx(u)+dec*t; T_, C_ = ouvrier(g_, random.Random(3)); e = t/185*1.12; C_, T_ = place(C_, x, y-164*e, e), place(T_, x, y-164*e, e); lx, ly = x+34*e, y-84*e
        s += g('', halo(x+10*e, y, (t*1.75, t*1.2, t*.7), (J[5], J[4], J[3]), int(x), .40), .62)+G_(translate(scale(unary_union([C_, T_]), .9, -.8, origin=(x, y)), 0, 0), NUIT, .4)+G_(C_, NUIT)+lisere(C_, 1.6, -.6, J[2])+G_(T_, J[1] if g_ == 'bonnet' else NUIT)+lisere(T_, 1.4, -.8, J[0] if g_ == 'bonnet' else J[2])+g('', el(lx, ly+16*e, 44*e, 44*e, J[3]), .5)+lampe(lx, ly, .62*e, False)
    return s+nuit(560, 760, op=.20)+M.flocons(150, 24, c=N[1])
def p24():
    """Catherine redescend seule vers la mine : un bonnet clair, une lampe, une trace. Pour animer : elle avance à peine, la trace s'allonge."""
    return vallon()
def p25():
    """Même cadre. Une deuxième lampe, une deuxième trace. Pour animer : il entre par le bas et la rejoint ; les deux ronds de lumière finissent par se toucher."""
    return vallon(True)


if __name__ == '__main__':
    out = Path('out/germinal-jaune'); out.mkdir(parents=True, exist_ok=True)
    for n in ([int(a) for a in sys.argv[1:]] or range(19, 26)): Image.fromarray(image(globals()[f'p{n}']())).save(out/f'p{n:02}.jpg', quality=95)
