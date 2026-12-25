"""Germinal en jaune, plans 21, 26, 28, 29, 33, 34 : des lieux, des objets, des ombres ; plus de personnage en pied. python3 livres/12-zola-germinal/affiche/images.py [numéros] → out/germinal-jaune"""
from repris import *


# ------------------------------------------------------------ 21 · la vague
def p21():
    """La foule est devenue une vague : des centaines de têtes serrées, qui se dressent et vont retomber sur lui. L'écume, ce sont les pierres. Lui, un point. Pour animer : la vague est une seule masse qui monte et se penche ; les pierres se détachent de la crête ; les lampes tremblent."""
    M.ton('jaune'); r = random.Random(21); sol = 1120; cx, cy = 770, 730
    s = M.ciel(r=0, bas=sol)+halo(cx+20, cy+110, (560, 440, 330, 230, 140), ('#28353a', '#3e4634', '#6d6e33', '#a19d3a', J[2]), 5, .95)+pays2(sol-60, 21, vide=(560, 1000))+dune(lambda x: sol-62+3*math.sin(x/90), 1420, teinte(N[4], N[5], .4), r, grain=260, amp=1.)
    s += clip(f'M0 {sol-60}H1080V1400H0Z', g('', halo(cx+20, sol+10, (380, 270, 160), (J[6], J[5], J[3]), 7, .30), .55))
    V = Polygon(lissage([(-60, 1420, 1), (-60, 470, 1), (60, 392), (200, 300), (360, 222), (530, 190), (690, 214), (820, 280), (908, 372), (938, 474), (916, 566, 1), (880, 500), (812, 446), (722, 424), (630, 446), (556, 510), (508, 610), (490, 730), (504, 860), (548, 980), (616, 1080), (690, 1150, 1), (640, 1200), (560, 1300), (600, 1420, 1)], 9)).buffer(0)
    s += G_(V.buffer(5), NUIT, .5)+G_(V, NUIT); T_ = []
    for x, y in semis(r, -40, 180, 960, 1440, 33, .75):
        if V.buffer(1).contains(Point(x, y)):
            dx, dy = x-cx, y-cy; d = math.hypot(dx, dy); a = math.atan2(dx, -dy); u = max(0, min(1, (700-d)/330)); T_.append((a if y < 860 else -9, x, y, d, (a+math.pi/2)*u if y < cy+160 else -.10*u))
    for a, x, y, d, inc in sorted(T_, key=lambda q: (-q[0], q[2] if q[0] == -9 else 0)):          # chaque tête a sa coiffe ; elles penchent toutes avec la vague
        q = 1.22+max(0, y-560)/900+max(0, 420-x)/1500+r.uniform(-.12, .12); tt = tete_(r.choice(('casquette', 'casquette', 'casquette', 'nu', 'chignon', 'nattes', 'epis'))); B = forme([(-5, 8), (-14, 13), (-18, 22), (-19, 44), (19, 44), (18, 22), (14, 13), (5, 8)])
        if r.random() < .34: sg = r.choice((-1, 1)); B = B.union(membre([(sg*14, 20, 6), (sg*21, 0, 5), (sg*17, -22, 4)])).union(translate(scale(forme(POING), .82, .82, origin=(0, 0)), sg*17, -27)); H = translate(rotate(scale(unary_union([tt, B, box(-4, 4, 4, 14)]), q, q, origin=(0, 0)), math.degrees(inc)+r.uniform(-12, 12), origin=(0, 0)), x, y)
        t = 1.3+max(0, d-262)/72; s += G_(H, teinte(NUIT, '#1b2422', r.random()))+lisere(H, (cx-x)/d*2.6, (cy-y)/d*2.6-1.1, lum(min(8.6, t+r.uniform(-.3, .5))))
    L_ = []
    for a, x, y, d, inc in r.sample(T_, len(T_)):                             # quelques lampes, prises dans la masse, jamais collées
        if len(L_) < 34 and d > 340 and all(math.hypot(x-u, y-v) > 86 for u, v in L_):
            L_.append((x, y)); s += g('', halo(x, y, (30, 19, 10), (J[5], J[3], J[2]), int(x)), .50)+el(round(x), round(y), 4.4, 5.4, J[0])
    # l'écume : les pierres
    P_ = []
    for i in range(104):
        u = r.random()**.8; a = -2.35+2.9*u; R1 = 330+r.gauss(0, 34)+(1-u)*60; P_.append((cx-60+R1*math.cos(a)*1.02, cy-150+R1*math.sin(a)*1.02-30*(1-u), r.uniform(5, 15)))
    for i in range(46): u = r.random(); P_.append((930-u*100+r.gauss(0, 38), 560+u*470, r.uniform(6, 17)*(1-.25*u)))
    for x, y, q in P_:
        if y < sol-20 and math.hypot(x-830, y-sol+40) > 118 and x < 1060: G = Polygon(lissage(galet(x, y, q, q*.8, r, .22, 7), 3)).buffer(0); s += G_(G.buffer(2.4), NUIT)+G_(G, N[3])+lisere(G, -q*.2, -q*.28, N[0])
    for _ in range(26): x = r.uniform(600, 1050); y = r.uniform(sol-14, sol+90); q = r.uniform(5, 14); G = Polygon(lissage(galet(x, y, q, q*.7, r, .22, 7), 3)).buffer(0); s += el(round(x+3), round(y+q*.6), round(q*1.2, 1), round(q*.4, 1), NUIT, op=.5)+G_(G, N[3])+lisere(G, 0, -q*.3, N[0])
    # lui, tout petit, sans jambes dessinées : un manteau, une casquette, une ombre
    e = .74; X, Y = 826, sol+6; L_ = unary_union([tete_('casquette'), box(-4, 4, 4, 14), forme([(-6, 9), (-20, 15), (-27, 28), (-29, 74), (-24, 80), (-26, 128, 1), (-13, 128, 1), (-12, 150, 1), (12, 150, 1), (13, 128, 1), (26, 128, 1), (24, 80), (29, 74), (27, 28), (20, 15), (6, 9)])]); H = place(L_, X, Y-150*e, e); s += S([(X-14, Y), (X+14, Y), (X+120, Y+40), (X+96, Y+46)], NUIT, .5)+G_(H, NUIT)+lisere(H, -1.8, -1, J[1])
    return s+nuit(640, 700, op=.24)+M.flocons(50, 21, c=N[2])


# ------------------------------------------------------------ 26 · une ombre sur leur chemin
def p26():
    """Le vallon des plans 24 et 25, même cadre. Une ombre immense, un homme au chapeau, tombe en travers de la neige : leur chemin s'arrête là. On ne voit que l'ombre. Pour animer : l'ombre glisse sur la neige depuis le bord, les deux lampes s'arrêtent."""
    H = unary_union([feutre(), box(-6, 4, 6, 18), forme([(-7, 10), (-17, 15), (-26, 24), (-31, 44), (-34, 90), (-38, 170, 1), (40, 170, 1), (36, 90), (32, 44), (27, 24), (18, 15), (7, 10)])]); k = 7.6
    O = translate(rotate(scale(H, k*1.10, k, origin=(0, 0)), -13, origin=(0, 0)), 752, 756).intersection(box(-40, 532, 1140, 1420)); bord = O.segmentize(14) if hasattr(O, 'segmentize') else O
    O = Polygon([(x+7*math.sin(y/31)+4*math.sin(x/17), y+5*math.sin(x/43)) for x, y in bord.exterior.coords]).buffer(0)   # l'ombre suit les creux de la neige
    return vallon(True, G_(O.buffer(16), NUIT, .22)+G_(O.buffer(7), NUIT, .25)+G_(O, NUIT, .60))


# ------------------------------------------------------------ 28 · la roue s'envole en graines
def aigrette(x, y, a, l, r, c, n=11):
    """Une graine de pissenlit : la graine en bas, un fil, une ombrelle de soies. a : direction de l'ombrelle, en radians."""
    dx, dy = math.cos(a), math.sin(a); X, Y = x+l*dx, y+l*dy; o = trait(courbe([(x, y), (x+l*.5*dx-dy*l*.05, y+l*.5*dy+dx*l*.05), (X, Y)], 5), max(1.6, l*.035), max(1.2, l*.022), c)+g(f'translate({x:.1f} {y:.1f}) rotate({math.degrees(a):.0f})', S([(-l*.26, 0, 1), (-l*.12, -l*.055), (l*.02, 0, 1), (-l*.12, l*.055)], c, n=4))
    for i in range(n): b = a-1.02+2.04*i/(n-1)+r.uniform(-.06, .06); q = l*r.uniform(.42, .56); o += trait(courbe([(X, Y), (X+q*.5*math.cos(b*.75+a*.25), Y+q*.5*math.sin(b*.75+a*.25)), (X+q*math.cos(b), Y+q*math.sin(b))], 4), max(1.3, l*.020), .8, c)+el(round(X+q*math.cos(b), 1), round(Y+q*math.sin(b), 1), max(1, l*.014), max(1, l*.014), c)
    return o
def p28():
    """La roue du plan 10, même place. Le vent la défait : la jante se casse, et chaque rayon devient une graine de pissenlit qui s'envole. Ce monde disparaît, et c'est lui qui sème le suivant. Pour animer : les morceaux se détachent un par un vers la droite ; quelques graines se posent dans la neige."""
    r = random.Random(288); s = p10(True); cx, cy, R_ = 540, 514, 240; A = lambda x, y: NUIT if math.hypot(x-cx, y-500) < 300 else J[1]
    for i in range(13): a = -1.12+2.5*i/12; q = 34+r.uniform(0, 14)+(20 if i % 2 else 0); s += aigrette(cx+q*math.cos(a), cy+q*math.sin(a), a, r.uniform(120, 158), r, NUIT, 13)       # encore accrochées au moyeu
    for i in range(9):                                                       # des bouts de jante, emportés
        a = -1.25+.34*i; q = R_+30+i % 3*46+r.uniform(0, 30); x, y = cx+q*math.cos(a), cy+q*math.sin(a)-20; b = math.degrees(a)+90+r.uniform(-34, 34); w = r.uniform(16, 38); s += g(f'translate({x:.0f} {y:.0f}) rotate({b:.0f})', S([(-w, -9, 1), (0, -14), (w*.8, -10, 1), (w, 9, 1), (0, 6), (-w*.9, 10, 1)], NUIT)+trait([(-w, -9), (0, -14), (w*.8, -10)], 3, 2, J[2]))
    G = []
    for i in range(64):
        u = r.random(); x = cx+150+u*560+r.gauss(0, 40); y = cy-60-330*u+r.gauss(0, 150)+260*u*r.random(); G.append((x, y, 66*(1-.62*u)*r.uniform(.7, 1.2), -1.05+r.uniform(-.5, .5)))
    for _ in range(15): x = r.uniform(560, 1040); G.append((x, r.uniform(880, 1080), r.uniform(26, 46), -1.4+r.uniform(-.4, .4)))
    for x, y, l, a in G:
        if 0 < x < 1090 and y > 20: s += aigrette(x, y, a, l, r, A(x+l*.5, y-l*.6), 9)
    for x, y, l in ((640, 1236, 50), (820, 1300, 60), (980, 1256, 52), (420, 1318, 58), (250, 1282, 50)): s += el(x, y+2, 26, 7, NUIT, op=.45)+g('', halo(x, y-14, (60, 40), (J[5], J[3]), x), .40)+aigrette(x, y-10, -1.55+r.uniform(-.2, .2), l, r, J[1], 11)
    return s+nuit(560, 600, op=.20)


# ------------------------------------------------------------ 29 · la fente
def p29():
    """La nuit, au fond du puits. Personne. Une paroi de bois noire, une longue entaille, et derrière elle une lueur pâle : l'eau. La sciure tombe comme du sable ; une lanterne et un chapeau restent là. Pour animer : l'entaille s'allonge de gauche à droite, la sciure coule, une goutte, puis deux."""
    r = random.Random(295); yk = 640; fy = lambda x: yk+5*math.sin(x/140)+2.4*math.sin(x/33); s = fond('#0a0e10'); x = -30; lx = 250
    while x < 1100:                                                          # de longues planches, le fil du bois
        w = r.uniform(96, 138); b = '#12191c' if r.random() < .5 else '#0f1518'; s += p(poly([(x, -20), (x+w-4, -20), (x+w-4+r.uniform(-3, 3), 1400), (x+r.uniform(-3, 3), 1400)]), b); ph = r.uniform(0, 6); n = 12
        noeuds = [(x+w*r.uniform(.3, .7), r.uniform(60, 1080)) for _ in range(2)]
        for j in range(n):
            u = (j+.5)/n; F = []; ew = r.uniform(2, 4.6)
            for i in range(47):
                y = -20+i*30; X_ = x+4+(w-10)*u+4*math.sin(y/170+ph)+2*math.sin(y/61+j)
                for nx, ny in noeuds: d = (y-ny)/52; X_ += math.copysign(15, X_-nx)*math.exp(-d*d)*math.exp(-abs(X_-nx)/34)
                F.append((min(x+w-6, max(x+2, X_)), y))
            for i in range(46):                                         # chaque bout de veine prend la lumière la plus proche : pâle près de l'entaille, jaune près de la lanterne
                X_, y = F[i]; d1 = abs(y-yk)/(1 if 130 < X_ < 960 else .55); d2 = math.hypot(X_-lx, (y-1080)*.9); a1, a2 = max(0, 1-d1/330)**1.7, max(0, 1-d2/470)**1.4; c = teinte(teinte(b, N[1], .86*a1), J[2], .80*a2/(a2+.35*a1+.001)*min(1, a2*1.5)) if a1+a2 > .02 else teinte(b, N[5], .35); s += trait(F[i:i+2], ew*(1+.35*math.sin(i*.4+j)), ew*(1+.35*math.sin((i+1)*.4+j)), c)
        for nx, ny in noeuds: s += S(galet(nx, ny, 13, 20, r, .1, 9), '#0a0e10')+S(galet(nx, ny, 7, 12, r, .1, 9), '#1b2529')
        s += trait([(x+w-3, -20), (x+w-3, 1400)], 7, 7, '#06090a'); x += w
    # l'entaille et sa lueur
    X = list(range(120, 975, 9)); ep = lambda x: 11*min(1, (x-112)/60, (980-x)/200)+1.4*math.sin(x/13)
    for h, op in ((150, .05), (92, .07), (50, .10), (24, .18)): s += p(poly(lissage([(80, yk, 1), (300, yk-h*.8), (560, yk-h), (820, yk-h*.7), (1000, yk, 1), (820, yk+h*.8), (560, yk+h*1.1), (300, yk+h*.9)], 9)), N[1], op=op)
    s += p(poly([(x, fy(x)-ep(x)-5) for x in X]+[(x, fy(x)+ep(x)+6) for x in X[::-1]]), '#06090a')+p(poly([(x, fy(x)-ep(x)*.72) for x in X]+[(x, fy(x)+ep(x)*.72) for x in X[::-1]]), N[0])+trait([(x, fy(x)+ep(x)+7) for x in X], 3, 2, N[2])
    for x, h in ((300, 60), (446, 190), (690, 110), (828, 260)): s += trait([(x, fy(x)+8), (x+1, fy(x)+h)], 5, 2, N[1], .85)+S([(x+1, fy(x)+h-10, 1), (x-7, fy(x)+h+8), (x+1, fy(x)+h+18), (x+9, fy(x)+h+8)], N[0], n=5)
    # la sciure : elle coule de l'entaille et fait un tas
    sol = 1200; s += p(f'M-20 {sol}H1100V1400H-20Z', '#070a0b')+trait([(-20, sol+1), (1100, sol-3)], 6, 5, J[4])+trait([(60, sol), (620, sol-1)], 6, 5, J[2])
    for _ in range(620): u = r.random(); x = 560+r.gauss(0, 12+26*u); y = yk+14+u*(sol-yk-60); q = r.uniform(1.4, 4); s += S(galet(x, y, q*1.3, q, r, .3, 5), J[r.choice((0, 1, 1, 2, 3))], .95, n=2)
    tas = lambda x: sol+4-112*math.exp(-((x-562)/96)**2)-10*math.exp(-((x-660)/60)**2); s += p(poly([(x, tas(x)) for x in range(330, 811, 8)]+[(810, sol+4), (330, sol+4)]), J[4])
    for _ in range(900): x = 562+r.gauss(0, 100); y = tas(x)+r.random()**1.3*(sol-tas(x)); q = r.uniform(1.6, 4.4); s += S(galet(x, y, q*1.3, q, r, .3, 5), J[max(0, min(7, int(1+(x-440)/90+r.uniform(-1, 2))))], n=2) if 340 < x < 800 else ''
    # la lanterne, le chapeau
    s += clip(f'M0 0H1080V{sol-2}H0Z', g('', halo(lx, sol-90, (230, 160, 96), (J[4], J[3], J[2]), 4), .22))+g(f'translate({lx} {sol+4}) scale(.66)', lanterne(.66, False))
    C_ = forme([(794, sol-22), (790, sol-74), (806, sol-112), (838, sol-122), (868, sol-108), (902, sol-122), (930, sol-110), (944, sol-72), (942, sol-22)]); B_ = forme([(716, sol-14), (770, sol-30), (868, sol-36), (970, sol-30), (1022, sol-12), (960, sol+3), (868, sol+7), (776, sol+3)]); s += el(868, sol+6, 160, 9, NUIT, op=.7)
    s += G_(C_.union(B_).buffer(4), '#06090a')+G_(C_, '#10171a')+lisere(C_, -6, -4, J[2])+trait(courbe([(794, sol-46), (868, sol-40), (942, sol-46)], 7), 17, 17, '#06090a')+G_(B_, '#141c1f')+lisere(B_, -5, -4, J[1])+trait(courbe([(842, sol-116), (862, sol-92), (892, sol-112)], 6), 5, 3, J[5])
    return s+nuit(520, 800, op=.24)


# ------------------------------------------------------------ 33, 34 · deux lampes
def noir(jour=False):
    """Une grande salle noyée, très loin sous terre. Sur un îlot, deux lampes : ce sont eux deux. Plus aucun pavé : la roche est faite de couches, comme un bois sombre."""
    M.ton('jaune'); r = random.Random(330); s = fond('#06090b'); wy = 1000; X = list(range(-20, 1111, 12))
    vo = lambda x, k: 372+k*46+190*((x-560)/600)**2+(16+k*2)*math.sin(x/(118-k*5)+k*1.3)+6*math.sin(x/37+k*2)
    s += p(f'M-20 300H1100V{wy+4}H-20Z', '#0c1215')
    for k in range(-9, 4):                                                   # les couches de roche, de haut en bas : la dernière est le plafond de la salle
        a = [(x, vo(x, k)) for x in X]; b = [(x, vo(x, k+1)) for x in X[::-1]]; c = teinte('#090d0f', '#253035' if k % 2 else '#1a2327', .25+.055*(k+9)); s += p(poly(a+b), c)
        for _ in range(34): x = r.uniform(-20, 1040); u = r.random(); l = r.uniform(30, 150); y = lambda q: mix(vo(q, k), vo(q, k+1), u); d = math.hypot(x+l/2-540, y(x)-900); s += trait([(x+l*i/8, y(x+l*i/8)) for i in range(9)], r.uniform(2, 6), 1, teinte(c, J[4] if d < 520 and r.random() < .6 else N[4], max(.10, .50-d/1100)))
        s += trait([(x, vo(x, k+1)-2) for x in X], 3, 3, teinte('#0a0e10', J[4], max(.06, .1+.05*k)) if k > -2 else '#0a0f11')
    for x, h in ((130, 74), (236, 110), (404, 52), (716, 60), (838, 126), (968, 84)): y = vo(x, 4)-8; s += S([(x-26, y-8, 1), (x-11, y+h*.4), (x-2, y+h, 1), (x+8, y+h*.45), (x+25, y-8, 1)], '#161e21')+trait([(x+(8 if x < 540 else -10), y), (x-1, y+h*.9)], 3, 1, J[5])
    for sg in (-1, 1):                                                       # les flancs
        for k, c in ((0, '#10171a'), (1, '#0b1012')): s += S([(540+sg*(600), 560, 1), (540+sg*(470-k*-46), 640+k*20), (540+sg*(420+k*56), 760), (540+sg*(446+k*50), 880), (540+sg*(392+k*60), 960), (540+sg*(360+k*70), wy+6, 1), (540+sg*600, wy+6, 1)], c)
    if jour:
        A = [(-20, -20), (1100, -20)]; tr_ = forme([(468, 118), (500, 84), (552, 74), (606, 86), (632, 120), (612, 154), (548, 168), (490, 154)]); cone = lambda a, b, op, c: p(poly([(550-a, 128), (550+a, 128), (548+b, wy-6), (532-b, wy-6)]), c, op=op)
        s += G_(tr_.buffer(16), '#06090b')+p(poly([(468, 120), (632, 120), (660, vo(660, 4)), (440, vo(440, 4))]), '#10171a', op=.9)+G_(tr_, J[1])+S(galet(550, 116, 54, 28, r, .06, 12), J[0])
        for x, k, g_ in ((492, 1.35, 'casquette'), (532, 1.5, 'cuir'), (580, 1.5, 'casquette'), (614, 1.3, 'casquette')): B = place(unary_union([tete_('casquette') if g_ != 'cuir' else feutre(), box(-4, 4, 4, 14), forme([(-6, 9), (-19, 15), (-25, 34, 1), (25, 34, 1), (19, 15), (6, 9)])]), x, 124+abs(x-550)*.16, k*.92).intersection(tr_.buffer(3)); s += G_(B, NUIT)+lisere(B, 0, -2, J[0])
        s += cone(74, 270, .13, J[2])+cone(56, 190, .16, J[1])+cone(34, 104, .18, J[0])
    # l'eau, immobile
    s += p(f'M-20 {wy}H1100V1400H-20Z', '#0b1216')
    G = halo(446, wy-70, (250, 172, 104), (J[7], J[5], J[4]), 3, .9); D = halo(540, wy-60, (370, 270, 176), (J[7], J[5], J[4]), 8, .74); I = [(268, wy+10, 1), (350, wy-6), (430, wy-22), (520, wy-20), (620, wy-26), (710, wy-10), (806, wy+10, 1)]; k = .40; o = clip(f'M0 0H1080V{wy}H0Z', g('', G if jour else D, .50))
    if not jour:                                                              # les jours comptés sur la roche, trois fois cinq
        for j in range(3):
            for i in range(4): x = 452+j*66+i*11; o += trait([(x+r.uniform(-1, 1), 742+j % 2*5), (x+r.uniform(-2, 2), 786+j % 2*4)], 3.6, 2.4, J[1], .8)
            o += trait([(446+j*66, 778+j % 2*4), (492+j*66, 750+j % 2*4)], 3.6, 2.4, J[1], .8)
    o += S(I, '#0b1012')+trait(courbe([q[:2] for q in I], 7), 5, 5, J[2] if jour else J[3])+g(f'translate(446 {wy-18}) rotate(-3) scale({k})', lanterne(k, False))+g(f'translate(634 {wy-20}) rotate(4) scale({k})', lanterne(k, jour))
    if jour: X_, Y_ = 642, wy-20-300*k; o += p(poly(lissage([(X_, Y_-16, 1), (X_+13, Y_-70), (X_-15, Y_-140), (X_+18, Y_-220), (X_-8, Y_-300), (X_+20, Y_-390, 1), (X_+12, Y_-300), (X_+36, Y_-220), (X_+4, Y_-140), (X_+29, Y_-70), (X_+8, Y_-16, 1)], 7)), N[1], op=.62)
    s += clip(f'M0 {wy+2}H1080V1400H0Z', g(f'matrix(1 0 0 -1 0 {2*wy+4})', o, .50))
    for _ in range(120): y = wy+6+r.random()**1.3*370; q = (y-wy)/370; x = r.uniform(-40, 1060); l = r.uniform(30, 150)*(.4+q); m = abs(x+l/2-540) < 240+90*q; s += S([(x, y, 1), (x+l*.4, y-1.6-3*q), (x+l, y, 1), (x+l*.5, y+1.6+3*q)], (J[2] if jour else J[4]) if m and r.random() < .5 else '#070b0e' if r.random() < .6 else N[5], r.uniform(.35, .8), n=3)
    if jour: s += S(galet(540, wy+8, 250, 26, r, .05, 16), J[2], .30)
    return s+o+nuit(540, 840 if not jour else 700, op=.34 if not jour else .22)
def p33():
    """Presque tout est noir. Deux lampes, l'une contre l'autre, sur un îlot ; les jours comptés sur la roche. Pour animer : les traits apparaissent un par un, les deux flammes baissent, l'eau tremble."""
    return noir()
def p34():
    """Même cadre. Le plafond s'ouvre, des hommes se penchent, le jour descend jusqu'aux deux lampes. Une seule brûle encore ; de l'autre, il ne reste qu'un fil de fumée. Pour animer : le rayon descend, touche l'eau ; la fumée monte dans la lumière."""
    return noir(True)


if __name__ == '__main__':
    out = Path('out/germinal-jaune'); out.mkdir(parents=True, exist_ok=True)
    for n in ([int(a) for a in sys.argv[1:]] or (21, 26, 28, 29, 33, 34)): Image.fromarray(image(globals()[f'p{n}']())).save(out/f'p{n:02}.jpg', quality=95)
