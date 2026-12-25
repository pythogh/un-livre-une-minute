"""Germinal en jaune, plans repris : 21, 26 à 31, 40. Une idée par image, un objet qu'on reconnaît tout de suite. python3 livres/12-zola-germinal/affiche/repris.py [numéros] → out/germinal-jaune"""
from germinal import *


# ------------------------------------------------------------ des mains qu'on reconnaît
def main_(geste):
    """Une main au bout d'un avant-bras qui descend. Poignet en (0, 30), doigts vers le haut. Unité : 50 = la main."""
    av = forme([(-9, 26), (-10.5, 40), (-15, 78), (-18, 150, 1), (18, 150, 1), (15, 78), (10.5, 40), (9, 26)]); paume = forme([(-9, 30), (-13, 16), (-14, 2), (-9, -5), (0, -7), (9, -5), (13, 2), (12, 16), (9, 30)])
    if geste == 'poing': return fondu(unary_union([av, forme([(-9, 30), (-15, 18), (-17, 2), (-15, -9), (-9, -12), (-6, -10.4), (-2.6, -14), (2, -13.6), (4, -11.6), (7, -13.4), (11, -11.4), (12, -8.6), (15.4, -7), (17, 2), (15, 14), (9, 30)]), membre([(-13, 16, 5), (-19, 6, 4.4), (-17, -2, 4)])]), .5)
    D = [((-9, -2), -24, 25), ((-3, -6), -7, 31), ((3.6, -6), 7, 29), ((9.6, -2), 22, 22)]; L = [av, paume]
    for i, (b, a, l) in enumerate(D):
        if geste == 'index' and i != 1: L.append(membre([(b[0], b[1], 4.2), (b[0]+1, b[1]-7, 4.4)])); continue
        a = math.radians(a); L.append(membre([(b[0], b[1]+4, 4.2), (b[0]+l*.55*math.sin(a), b[1]-l*.55*math.cos(a), 3.7), (b[0]+l*math.sin(a*1.1), b[1]-l*math.cos(a*1.1), 3.0)]))
    L.append(membre([(-9, 18, 5), (-20, 8, 4.4), (-27, -2, 3.4)]) if geste == 'ouverte' else membre([(-9, 16, 5), (-15, 6, 4.4), (-8, -1, 4)])); return fondu(unary_union(L), .5)
def crieur(coiffe='casquette'):
    """Une tête de profil, tournée vers la droite, la bouche grande ouverte ; le cou, l'épaule. Unité : 70 = la tête."""
    H = {'casquette': [(-27, -12), (-29, -24), (-14, -38), (10, -37), (21, -27), (39, -21, 1), (22, -16)], 'feutre': [(-27, -12), (-40, -17, 1), (-25, -22), (-21, -42), (0, -38), (17, -43), (21, -24), (40, -19, 1), (22, -14)], 'nu': [(-26, -10), (-26, -24), (-15, -36), (2, -39), (16, -34), (22, -22), (21, -14)]}[coiffe]
    return fondu(forme([(-60, 150, 1), (-58, 92), (-44, 66), (-22, 52), (-20, 34), (-23, 12)]+H+[(20.4, -9), (20, -6), (25, 0), (31.5, 5.4), (31, 8.6), (24.6, 9.6), (25.6, 13), (24.6, 16), (17, 17), (10, 20), (9, 25), (13, 30), (20, 31.4), (21.4, 34.4), (18.6, 37), (19.6, 42), (14, 47), (3, 44), (-1, 54), (6, 66), (14, 84), (18, 150, 1)], 6), .35)


# ------------------------------------------------------------ 21 · les ombres se retournent contre lui
def p21():
    """Le mur du plan 11. Son ombre géante a disparu : maintenant ce sont les leurs, des bouches qui crient, des mains levées. Rien ne vole. Pour animer : les ombres sont des aplats, elles montent sur le mur et tremblent avec la lampe ; lui ne bouge pas."""
    r = random.Random(211); s = fond(NUIT)+briques(-20, -10, 1100, 900, lambda x, y: 2.0+math.hypot(x-540, (y-800)*.82)/125, 31, h=34, l=82); L1, L2 = [], []
    for x, y, k, sg, c in (): L1.append(place(crieur(c), x, y, k, sg))
    for x, y, k, a, m, sg in ((318, 200, 3.1, 24, 'ouverte', -1), (770, 170, 3.1, -22, 'poing', 1), (96, 190, 2.9, 3, 'poing', -1), (1000, 220, 2.9, -5, 'ouverte', 1)): L1.append(translate(rotate(scale(main_(m), k*sg, k, origin=(0, 0)), a, origin=(0, 0)), x, y).union(LineString([(x-math.sin(math.radians(a))*145*k, y+math.cos(math.radians(a))*145*k), (x-math.sin(math.radians(a))*145*k, 900)]).buffer(17*k)))
    for x, y, k, sg, c in ((196, 640, 5.0, 1, 'casquette'), (888, 630, 5.0, -1, 'nu')): L2.append(place(crieur(c), x, y, k, sg))
    A, B = unary_union(L1), unary_union(L2); s += clip('M-20 -20H1100V884H-20Z', G_(A.buffer(10), NUIT, .22)+G_(A, NUIT, .62)+G_(B.buffer(9), NUIT, .25)+G_(B, NUIT, .80))
    s += p('M-20 884H1100V1400H-20Z', J[9])+trait([(-20, 884), (1100, 884)], 5, 5, J[4])+S(galet(540, 903, 190, 24, r, .06, 14), J[6])+S(galet(540, 900, 110, 14, r, .06, 14), J[4])
    F = place(orateur((14, 8), (-14, -8)), 540, 893, .98); s += el(540, 894, 26, 4, NUIT, op=.6)+G_(F, NUIT)
    for y, k, n in [(944+i*27+i*i*2.3, .46+i*.068, round(27-i*1.35)) for i in range(12)]:
        for i in range(n):
            x = 540+(i-(n-1)/2)*1190/n+r.uniform(-9, 9); T_, C_ = de_dos_(r.choice(GENRES[:10]), r); yy = y+r.uniform(-6, 6); C_, T_ = place(C_, x, yy, k), place(T_, x, yy, k); dx = max(-3, min(3, (540-x)/70)); t = 1.8+abs(x-540)/210+(y-944)/120; s += G_(C_, NUIT)+lisere(C_, dx*.5, -1.9, lum(t+.4))+G_(T_, J[9])+lisere(T_, dx*.5, -1.9, lum(t))
    return s+nuit(540, 660)+poussiere(30, 200, 160, 880, 860, 5)


# ------------------------------------------------------------ 26 · une main sur l'épaule
def p26():
    """La route de la mine, avant le jour. On est juste derrière Étienne ; une main l'attrape par l'épaule. Devant, Catherine continue. Pour animer : la main entre et se pose, il s'arrête, la petite lampe s'éloigne."""
    M.ton('jaune'); r = random.Random(261); H0 = 610; s = M.ciel(r=0, bas=H0)+halo(400, H0-10, (500, 370, 250, 140), ('#28353a', '#3e4634', '#6d6e33', '#b0aa3c'), 5, .8)+pays2(H0+3, 26, vide=(230, 580)); z = .60; s += g(f'translate({400-540*z:.1f} {H0+4-760*z:.1f}) scale({z})', M.mine(ouverte=True, fumee=False))
    s += dune(lambda x: H0+3+3*math.sin(x/90), 1420, teinte(N[4], N[5], .5), r, grain=260, amp=1.)
    s += p(poly([(386, H0+4), (414, H0+4), (620, 900), (900, 1420), (-60, 1420), (250, 900)]), J[7], op=.75)+p(poly([(393, H0+4), (407, H0+4), (500, 900), (640, 1420), (180, 1420), (330, 900)]), J[5], op=.55)
    for _ in range(90): y = H0+12+r.random()**1.4*500; k = (y-H0)/300; x = 400+r.uniform(-1, 1)*(20+(y-H0)*.7); s += el(round(x), round(y), round(9*k+1, 1), round(3.4*k+1, 1), NUIT, op=.4)
    T_, C_ = ouvrier('bonnet', r); e = .62; X, Y = 262, 806; C_, T_ = place(C_, X, Y-164*e, e), place(tete_('bonnet'), X, Y-164*e, e); s += g('', halo(X+22, Y-10, (96, 66, 38), (J[6], J[5], J[4]), 3, .5), .8)+G_(C_, NUIT)+lisere(C_, 2, -1, J[2])+G_(T_, J[2])+lisere(T_, 2, -2, J[0])+lampe(X+22, Y-54, .40, False)
    # lui, de dos, jusqu'à la taille
    k = 8.6; x, y = 600, 760; T_, C_ = de_dos_('casquette', random.Random(12)); T_ = place(rotate(forme([(-9, 4), (-10.6, -4), (-14.4, -9), (-13, -17), (-3, -21), (8, -20.4), (14.4, -14), (12.6, -7.4), (10, -4), (8.6, 3), (8.8, 14), (0, 16), (-8.8, 14), (-8.6, 3)]), -4, origin=(0, 6)), x, y, k); col = place(forme([(-16, 18), (-10, 6), (0, 9), (10, 6), (16, 18), (0, 22)]), x, y, k); C_ = unary_union([place(C_, x, y, k), col])
    nq = place(forme([(-8, -4), (-7.4, 6), (-9, 17), (9, 17), (7.4, 6), (8, -4)]), x, y, k); or_ = place(unary_union([Point(-9.6, -1).buffer(2.5), Point(9.4, -2).buffer(2.5)]), x, y, k); s += G_(C_, NUIT)+lisere(C_, -7, -5, J[3])+G_(nq, '#33372b')+lisere(nq, -6, 0, J[3])+G_(or_, '#33372b')+lisere(or_, -4, -2, J[2])+G_(col, NUIT)+trait(courbe([(x-15*k, y+18*k), (x-9*k, y+8*k), (x, y+10.6*k), (x+9*k, y+8*k), (x+15*k, y+18*k)], 7), 4, 4, J[6])+trait(courbe([(x, y+24*k), (x+4, y+44*k), (x-3, y+75*k)], 6), 5, 5, J[8])+G_(T_, NUIT)+lisere(T_, -7, -6, J[2])+trait(courbe([(x-12*k, y-6*k), (x-2, y-8.4*k), (x+12*k, y-7.4*k)], 7), 7, 6, J[8])
    # la main : elle vient de la droite, les quatre doigts retombent sur son dos
    corps = s; s = ''
    man = forme([(1200, 600, 1), (1010, 696), (926, 758), (902, 800), (944, 872), (1010, 868), (1200, 846, 1)]); s += G_(man, '#1c262b')+lisere(man, -3, -7, N[2])+''.join(trait(courbe(q, 5), 6, 2, NUIT) for q in ([(1100, 700), (1020, 740), (960, 800)], [(1110, 780), (1040, 800), (986, 846)]))+trait(courbe([(920, 752), (896, 806), (940, 876)], 7), 26, 26, '#26333a')+trait(courbe([(908, 754), (884, 806), (928, 876)], 7), 4, 4, N[1])
    dos = forme([(914, 768), (868, 760), (806, 772), (764, 806), (770, 850), (820, 874), (880, 872), (926, 862)]); doigts = [membre([(a, b, 23), (a-34, b+44, 21), (a-40+j*3, b+44+c, 17)]) for j, (a, b, c) in enumerate(((786, 806, 62), (824, 820, 84), (862, 832, 82), (898, 838, 60)))]
    for D in doigts[::-1]: s += G_(D.buffer(5), NUIT)+G_(D, '#5a5b3c')+lisere(D, -5, -4, J[1])
    s += G_(dos, '#5a5b3c')+lisere(dos, -3, -8, J[1])+''.join(trait(courbe([(a+4, b+14), (a+26, b-10), (a+56, b-26)], 5), 5, 1.6, J[8]) for a, b in ((800, 816), (838, 828), (876, 836)))
    for D in doigts: X0, Y0, X1, Y1 = D.bounds; s += trait(courbe([(X0+10, Y1-26), (X0+19, Y1-31), (X0+29, Y1-26)], 4), 3, 2, J[8])+trait(courbe([(X0+8, Y1-66), (X0+22, Y1-60), (X0+38, Y1-64)], 4), 3, 1.6, J[8])
    s = corps+g('translate(-58 34)', s)
    return s+nuit(520, 700, op=.18)+M.flocons(70, 26, c=N[1])


# ------------------------------------------------------------ 27 · l'homme sous la lanterne
def p27():
    """La nuit, un coin de rue. Une seule lanterne, un homme dessous, le chapeau sur les yeux. On ne sait rien de lui. Pour animer : la lanterne se balance et le rond de lumière avec elle ; la neige tombe dans le cône ; la cigarette rougeoie."""
    M.ton('jaune'); r = random.Random(271); s = fond('#10171b')+S([(-20, -20, 1), (1100, -20, 1), (1100, 300, 1), (700, 380), (300, 330), (-20, 390, 1)], '#0d1317'); hz = 930; lx, ly = 612, 300
    for i, (y, c, k) in enumerate(((760, '#1a252b', .9), (850, '#141d22', 1.3))):                       # le coron endormi
        M.T['blanc'] = ('#26343b', '#34454d')[i]; x = -40+i*30
        while x < 1100: s += M.maison(x, y+100, 118*k, 86*k, c, True, False, r)+(p(f'M{x+26*k:.0f} {y+62:.0f}h{16*k:.0f}v{-22*k:.0f}h{-16*k:.0f}Z', J[4]) if r.random() < .22 else ''); x += r.uniform(118, 150)*k
    s += dune(lambda x: hz+4*math.sin(x/120), 1420, N[6], r, grain=240, amp=1.)
    sol = lambda a, b, c, op: S(galet(590, 1130, a, b, random.Random(int(a)), .035, 18), c, op)
    s += sol(450, 150, J[7], 1)+sol(360, 118, J[6], 1)+sol(262, 84, J[5], 1)+sol(160, 50, J[4], 1)
    for a, op in ((1.0, .10), (.72, .12), (.42, .14)): s += p(poly([(lx-20, ly+40), (lx+20, ly+40), (590+446*a, 1130), (590-446*a, 1130)]), J[2], op=op)
    # le mât, la lanterne
    s += trait(courbe([(806, 1160), (800, 800), (804, 420), (780, 250), (700, 214), (616, 232)], 9), 26, 13, NUIT)+trait(courbe([(799, 1150), (793, 800), (797, 424), (774, 258), (700, 221), (622, 238)], 9), 5, 4, J[3])+S([(770, 1166, 1), (782, 1112), (826, 1112), (842, 1168, 1), (806, 1178)], NUIT)+trait(courbe([(800, 380), (744, 330), (700, 222)], 7), 8, 6, NUIT)+trait([(616, 230), (612, 262)], 5, 5, NUIT)
    s += g('', halo(lx, ly+16, (190, 130, 82), (J[4], J[3], J[2]), 6), .34)+p(poly([(lx-26, ly-34), (lx-9, ly-56), (lx+9, ly-56), (lx+26, ly-34)]), NUIT)+p(poly([(lx-24, ly-34), (lx+24, ly-34), (lx+17, ly+38), (lx-17, ly+38)]), J[1])+S([(lx, ly-16, 1), (lx+9, ly+10), (lx, ly+30), (lx-9, ly+10)], '#ffffff')+trait([(lx, ly-34), (lx, ly+38)], 3, 3, NUIT)+trait([(lx-24, ly-34), (lx-17, ly+38)], 5, 5, NUIT)+trait([(lx+24, ly-34), (lx+17, ly+38)], 5, 5, NUIT)+p(poly([(lx-22, ly+38), (lx+22, ly+38), (lx+15, ly+48), (lx-15, ly+48)]), NUIT)+S([(lx-28, ly-36, 1), (lx-10, ly-60), (lx+10, ly-60), (lx+28, ly-36, 1), (lx, ly-46)], N[1])
    for _ in range(120): u = r.random(); yy = ly+60+u*760; xx = mix(lx, 590, u)+r.uniform(-1, 1)*(18+420*u); s += el(round(xx), round(yy), q := r.choice((2.4, 3.4, 4.6)), q, N[0])
    # lui, de face, mains dans les poches ; unité : tête de 25, pieds à +164
    e = 2.35; x, y = 560, 1140-164*e; C = fondu(unary_union([forme([(-7, 8), (-17, 14), (-22, 25), (-22, 50), (-20, 76), (-25, 118, 1), (25, 118, 1), (20, 76), (22, 50), (22, 25), (17, 14), (7, 8)]), membre([(-18, 24, 7), (-27, 48, 6), (-19, 70, 5)]), membre([(18, 24, 7), (27, 48, 6), (19, 70, 5)]), membre([(-9, 112, 7.4), (-10, 140, 6), (-10, 158, 5)]), membre([(9, 112, 7.4), (10, 140, 6), (10, 158, 5)]), forme([(-16, 154), (-19, 165, 1), (-3, 165, 1), (-4, 155)]), forme([(4, 155), (3, 165, 1), (19, 165, 1), (16, 154)])]), .8)
    te = forme([(0, -13), (8, -10), (9.4, 0), (6.6, 9), (0, 13), (-6.6, 9), (-9.4, 0), (-8, -10)]); ch = unary_union([forme([(-24, -4), (-14, -9), (0, -10.6), (14, -9), (24, -4), (14, -1.4), (0, -.4), (-14, -1.4)]), forme([(-12, -7), (-11.6, -20), (-5, -25), (0, -22.4), (5, -25), (11.6, -20), (12, -7)])]); col = forme([(-15, 17), (-11, 3), (-4, 12), (0, 16), (4, 12), (11, 3), (15, 17), (0, 28)]); Q = lambda P: place(P, x, y, e)
    s += p(poly([(x-22*e, 1138), (x+22*e, 1138), (x-40, 1330), (x-190, 1330)]), NUIT, op=.66)+el(x, 1140, 58, 11, NUIT, op=.7)
    s += G_(Q(C), NUIT)+lisere(Q(C), 3, -4, J[2])+G_(Q(te), J[7])+lisere(Q(te), 0, 4, J[5])+G_(Q(col), NUIT)+lisere(Q(col), 2, -3, J[3])+trait([(x, y+20*e), (x+2, y+112*e)], 3, 3, J[7])+''.join(el(x+8, round(y+u*e), 3.4, 3.4, J[4]) for u in (34, 50, 66))+S([(x-7*e, y+7*e), (x-2*e, y+4.6*e), (x, y+5.6*e), (x+2*e, y+4.6*e), (x+7*e, y+7*e), (x, y+7.6*e)], NUIT)
    s += G_(Q(ch), NUIT)+lisere(Q(ch), 2, -5, J[1])+trait(courbe([(x-11.8*e, y-9*e), (x, y-11.4*e), (x+11.8*e, y-9*e)], 6), 6, 6, J[8])+trait([(x+2*e, y+8.6*e), (x+10*e, y+11*e)], 5, 5, N[0])+el(round(x+10.6*e), round(y+11.2*e), 5.4, 5, '#ffffff')+el(round(x+10.6*e), round(y+11.2*e), 11, 10, J[1], op=.5)
    A = courbe([(x+12*e, y+8*e), (x+44, y-20), (x+34, y-84), (x+66, y-150), (x+52, y-230)], 8); s += trait(A, 4, 22, N[1], .5)+trait([(a+6, b) for a, b in A], 2, 9, N[0], .45)
    M.T['blanc'] = N[1]; return s+nuit(580, 760, op=.30)


# ------------------------------------------------------------ 28 · la roue brisée, la pousse
def p28():
    """La grande roue du plan 10, tombée et cassée. Au milieu des ruines, une jeune pousse. Détruire, pour que ça repousse. Pour animer : la roue s'abat, la poussière retombe, la pousse monte."""
    M.ton('jaune'); r = random.Random(281); hz = 1010; s = M.ciel(r=0, bas=hz)+M.disque(540, 560, 268)+pays2(hz-10, 28, vide=(250, 850))+S([(-20, hz-4, 1), (200, hz-12), (520, hz-2), (820, hz-14), (1100, hz-4, 1), (1100, 1400, 1), (-20, 1400, 1)], '#1b262c')
    # la tour cassée, la cheminée cassée, au second plan
    for q in ([(126, hz+10), (190, 610)], [(300, hz+10), (222, 690)], [(142, 900), (280, 800)], [(276, 910), (160, 790)], [(166, 760), (236, 700)]): s += trait(q, 24, 15, NUIT)
    s += p(poly([(884, hz+10), (896, 660), (912, 690), (926, 640), (944, 676), (956, 650), (972, hz+10)]), NUIT)+trait([(891, hz), (902, 680)], 4, 3, J[4])
    # la roue : penchée, à moitié enterrée, une brèche dans la jante, des rayons cassés
    cx, cy, R_ = 540, 850, 384; w = lambda q, a: (cx+q*math.cos(a), cy+q*.98*math.sin(a)); arc = lambda q0, q1, a, b, n=60: Polygon([w(q0+1.6*math.sin(i*1.7), a+(b-a)*i/n) for i in range(n+1)]+[w(q1, a+(b-a)*i/n) for i in range(n, -1, -1)]).buffer(0); o = ''
    for i in range(12):
        a = i*math.tau/12+.18; casse = i in (8, 9, 10); L = R_-26 if not casse else (150, 104, 190)[i-8]; P0 = w(48, a+.3); P1 = w(L, a); 
        if casse: P1 = (P1[0]+(-16, 6, 22)[i-8], P1[1]+26)
        o += trait([P0, P1], 20, 14, NUIT)+trait([(P0[0]+6, P0[1]), (P1[0]+5, P1[1])], 3, 3, J[4])
    for a, b in ((-1.02, 1.6), (1.6, 4.24)): W_ = arc(R_, R_-48, a, b); o += G_(W_, NUIT)+G_(arc(R_-2, R_-9, a, b), J[3])+G_(arc(R_-46, R_-52, a, b), J[1])+''.join(el(*(round(v) for v in w(R_-28, a+(b-a)*(i+.5)/16)), 5, 5, J[5]) for i in range(16))
    o += g('translate(610 330) rotate(24)', G_(translate(arc(R_, R_-48, -1.86, -1.30, 9), -cx, -cy+R_), NUIT)+G_(translate(arc(R_-2, R_-9, -1.86, -1.30, 9), -cx, -cy+R_), J[3]))   # le morceau qui tombe
    s += g(f'rotate(-9 {cx} {cy})', o+S(galet(cx, cy, 74, 74, r, .02, 14), NUIT)+S(galet(cx, cy, 52, 52, r, .02, 14), J[8])+el(cx, cy, 24, 24, NUIT)+''.join(el(round(cx+40*math.cos(a)), round(cy+40*math.sin(a)), 5, 5, J[4]) for a in [i*math.tau/6 for i in range(6)]))
    # le tas de ruines
    crete = lambda x: 1120-46*math.exp(-((x-540)/300)**2)+18*math.sin(x/70); s += p(poly([(x, crete(x)) for x in range(-20, 1111, 14)]+[(1110, 1420), (-20, 1420)]), '#0a0e10')
    Q_ = sorted([(crete(x := r.uniform(-20, 1100))+r.uniform(-6, 250), x) for _ in range(150)])
    for y, x in Q_:
        a = r.uniform(16, 44)*(1+(y-1080)/420); q = r.random(); t = 5.2+abs(x-540)/170+(y-1090)/110
        if q < .55: P_ = galet(x, y, a, a*.62, r, .2, 6); s += p(poly(lissage([(*z, 1) if r.random() < .6 else z for z in P_], 3)), lum(8.6+r.random()))+trait([P_[3], P_[4], P_[5]], 3.4, 2, lum(t))
        elif q < .85: s += g(f'translate({x:.0f} {y:.0f}) rotate({r.uniform(-32, 32):.0f})', p(poly([(-a*.9, -a*.35), (a*.8, -a*.4), (a*.9, a*.35), (-a*.8, a*.4)]), J[10])+trait([(-a*.9, -a*.35), (a*.8, -a*.4)], 3.4, 2.4, lum(t)))
        else: s += g(f'translate({x:.0f} {y:.0f}) rotate({r.uniform(-50, 50):.0f})', p(poly([(-a*2.4, -8), (a*2.2, -10), (a*2.5, 8), (-a*2.3, 10)]), J[10])+trait([(-a*2.4, -8), (a*2.2, -10)], 3, 3, lum(t)))
    # la pousse : la seule chose claire au premier plan
    x, y = 540, 1190; s += S([(430, 1204, 1), (470, 1180), (540, 1168), (610, 1180), (652, 1204, 1), (540, 1222)], NUIT)+halo(x, y-120, (150, 104), (J[4], J[3]), 5).replace('/>', ' opacity=".28"/>') if 0 else s+S([(430, 1204, 1), (470, 1180), (540, 1168), (610, 1180), (652, 1204, 1), (540, 1222)], NUIT)
    A = courbe([(x, y), (x-12, y-90), (x+8, y-190), (x+2, y-262)], 8); s += trait(A, 22, 13, NUIT)+trait(A, 13, 7, J[1])
    for u, sg, l in ((9, -1, 122), (12, 1, 132), (18, -1, 92), (20, 1, 96)):
        a, b = A[u]; F = [(a, b, 1), (a+sg*l*.28, b-l*.48), (a+sg*l*.78, b-l*.70), (a+sg*l*1.12, b-l*.60, 1), (a+sg*l*.92, b-l*.20), (a+sg*l*.48, b+l*.02)]; P_ = forme(F); s += G_(P_.buffer(6), NUIT)+G_(P_, J[1] if sg > 0 else J[0])+trait(courbe([(a, b), (a+sg*l*.5, b-l*.28), (a+sg*l*1.02, b-l*.56)], 6), 4, 2, J[4])
    a, b = A[-1]; P_ = forme([(a, b+8, 1), (a-19, b-24), (a+3, b-70, 1), (a+20, b-22)]); s += G_(P_.buffer(6), NUIT)+G_(P_, J[0])
    return s+nuit(540, 760, op=.18)+poussiere(70, 150, 420, 930, 1080, 28)


# ------------------------------------------------------------ 29, 30 · la paroi
def poutres(niv, r, y0=-30, h=196, x0=-20, x1=1100):
    """La paroi du puits : de grosses pièces de bois couchées les unes sur les autres."""
    o = ''; y = y0; Y_ = []
    while y < 1390:
        o += p(poly([(x0, y+4), (x1, y+4+r.uniform(-3, 3)), (x1, y+h-3), (x0, y+h-3+r.uniform(-3, 3))]), NUIT); n = 7
        for i in range(n):                                                    # le bois, en longues veines ; chaque aplat suit la lumière
            a = y+8+(h-16)*i/n; b = (h-16)/n; x = x0
            while x < x1: l = r.uniform(90, 230); o += p(poly(lissage([(x-6, a+r.uniform(-3, 3)), (x+l*.5, a+r.uniform(-4, 4)), (x+l+6, a+r.uniform(-3, 3)), (x+l+6, a+b+3), (x+l*.5, a+b+4+r.uniform(-3, 3)), (x-6, a+b+3)], 3)), lum(niv(x+l/2, a+b/2)+r.uniform(-.35, .35)+(1.2 if i == n-1 else -.5 if i == 0 else 0))); x += l
        for _ in range(26): x = r.uniform(x0, x1); v = y+r.uniform(20, h-22); l = r.uniform(50, 210); t = niv(x+l/2, v); o += trait(courbe([(x, v), (x+l*.4, v+r.uniform(-6, 6)), (x+l, v+r.uniform(-4, 4))], 5), r.uniform(2, 5), 1, lum(t+r.choice((-1.1, 1.3, 1.6)))) if t < 9.6 else ''
        for _ in range(2):
            x, v = r.uniform(x0+40, x1-40), y+h*r.uniform(.35, .65); t = niv(x, v); o += ''.join(S(galet(x, v, a, a*.5, r, .1, 10), lum(t+d)) for a, d in ((34, 1), (25, -.3), (15, 1.2), (7, 2.2))) if t < 9 else ''
        o += trait([(x0, y+6), (x1, y+6)], 5, 5, NUIT); Y_.append(y); y += h
    return o, Y_
def p29():
    """De tout près : la paroi de bois, une scie qui mord dedans, une allumette. On ne voit de lui que sa main. Pour animer : la scie va et vient, la sciure tombe, l'allumette tremble ; une première goutte sort de l'entaille."""
    r = random.Random(291); lx, ly = 158, 560; niv = lambda x, y: 1.5+math.hypot((x-lx-130)*.80, y-ly-60)/118; s, Y_ = poutres(niv, r); yt = Y_[3]; s = fond(NUIT)+s                       # yt : le dessus de la pièce attaquée
    # l'entaille, puis la lame, enfoncée dans la pièce du bas
    a = -9; B = lambda u, v: (560+u*math.cos(math.radians(a))-v*math.sin(math.radians(a)), yt+20+u*math.sin(math.radians(a))+v*math.cos(math.radians(a)))
    lame = [B(-330, -26), B(-318, -44), B(330, -128), B(336, 44)]; dents = []; n = 34
    for i in range(n+1): u = 336-666*i/n; dents += [B(u, 44-6*i/n), B(u-9, 62-10*i/n)]
    s += p(poly([B(-346, 28), B(352, 38), B(470, 118), B(-340, 74)]), NUIT)
    L_ = Polygon(lame+dents).buffer(0); s += G_(translate(L_, 14, 16), NUIT, .5)+G_(L_, N[3])+G_(L_.intersection(Polygon([B(-340, -60), B(340, -140), B(340, -52), B(-340, -14)])), N[2])+trait([B(-318, -43), B(330, -127)], 5, 5, N[0])+p(poly([B(-250, -40), B(-120, -64), B(-190, 40), B(-300, 38)]), J[1], op=.55)+p(poly([B(-70, -66), B(-30, -72), B(-90, 44), B(-126, 44)]), J[2], op=.35)
    for _ in range(26): u = r.uniform(-280, 300); v = r.uniform(-30, 26); s += trait([B(u, v), B(u+r.uniform(20, 70), v-2)], 2.2, 1, N[4], .6)
    s += p(poly([B(-352, 50), B(-200, 46), B(0, 47), B(200, 50), B(360, 56), B(360, 150), B(-352, 140)]), lum(3.4)) if 0 else ''
    bas = [B(-366, 24), B(-300, 32), B(-90, 48), B(60, 66), B(200, 92), B(470, 118)]; F_ = Polygon(bas+[(bas[-1][0], yt+190), (bas[0][0], yt+190)]); f, _ = poutres(niv, random.Random(292), yt, 196); s += clip(poly(list(F_.exterior.coords)[:-1]), f)+trait(bas, 9, 11, NUIT)+trait([(u, v+9) for u, v in bas], 4, 3, J[1])   # la pièce du bas recouvre les dents : la lame est dedans
    # la poignée, la main, la manche
    k = lambda u, v: B(u, v); s += S([k(312, -146), k(380, -160), k(452, -132), k(476, -60), k(452, 24), k(392, 66), k(322, 62), k(338, -40)], NUIT)+S([k(326, -132), k(380, -146), k(440, -122), k(462, -58), k(440, 14), k(388, 52), k(336, 48), k(350, -40)], J[6])+S([k(364, -92), k(404, -104), k(430, -56), k(410, 0), k(372, 10), k(376, -40)], NUIT)+trait(courbe([k(326, -130), k(380, -144), k(440, -120)], 6), 6, 5, J[2])
    man = forme([k(476, -150), k(560, -176), (1140, 380, 1), (1140, 800, 1), k(600, 118), k(492, 66), k(466, -40)]); s += G_(man, NUIT)+lisere(man, 5, -3, J[4])+lisere(man, -6, -2, J[5])
    paume = forme([k(420, -118), k(476, -138), k(520, -112), k(530, -20), k(506, 52), k(448, 52), k(424, -20)]); s += G_(paume, NUIT)
    for i in range(4): D = membre([(*k(486, -96+i*42), 25), (*k(424, -94+i*41), 23), (*k(388, -82+i*37), 20)]); s += G_(D.buffer(5), NUIT)+G_(D, '#5a5b3c')+lisere(D, 5, -3, J[1])+trait(courbe([k(440, -110+i*41), k(446, -94+i*41), k(440, -78+i*41)], 4), 3, 2, J[8])
    D = membre([(*k(480, -116), 24), (*k(420, -146), 21), (*k(366, -152), 17)]); s += G_(D.buffer(5), NUIT)+G_(D, '#5a5b3c')+lisere(D, 3, -5, J[1])
    # l'allumette, plantée dans une fente ; la sciure ; la première eau
    s += g('', halo(lx, ly-30, (178, 118, 66), (J[3], J[2], J[1]), 4), .30)+trait([(lx+2, yt-6), (lx-2, ly+6)], 10, 8, NUIT)+S([(lx-2, ly+18, 1), (lx-22, ly-14), (lx-10, ly-50), (lx+3, ly-104, 1), (lx+17, ly-48), (lx+20, ly-10)], J[1])+S([(lx-2, ly+10, 1), (lx-10, ly-12), (lx+1, ly-56, 1), (lx+9, ly-10)], '#ffffff')
    for _ in range(150): u = r.uniform(-240, 230); v = r.random()**1.3*420; x, y = k(u*.9, 60); s += S(galet(x+r.uniform(-26, 26), y+v, r.uniform(2.4, 6), r.uniform(1.6, 3.4), r, .3, 5), J[r.choice((0, 1, 2, 3))], .9, n=2)
    for u, h in ((-262, 96), (-214, 170), (-120, 60), (60, 130)): x, y = k(u, 44); s += trait([(x, y), (x+1, y+h)], 6, 3, N[1], .8)+S([(x+1, y+h-6, 1), (x-6, y+h+10), (x+1, y+h+19), (x+8, y+h+10)], N[0])
    return s+nuit(430, 640, op=.28)
def p30():
    """La même paroi, vue par la tranche. D'un côté le puits, de l'autre toute l'eau. L'entaille est là, et l'eau pousse. Pour animer : les pièces de bois glissent un peu vers la gauche, l'eau gicle, l'ombre du fond avance."""
    r = random.Random(301); xm = 372; s = fond('#101b21')
    for i, (d, c) in enumerate(((0, '#50666f'), (120, '#425863'), (250, '#354a55'), (390, '#293c46'), (540, '#1e2e37'))):              # l'eau : de grandes nappes qui viennent s'écraser contre le bois
        s += p(poly(lissage([(xm+80+d*.9, -40, 1), (xm+150+d+40*math.sin(i), 160), (xm+90+d+20*math.cos(i*2), 420), (xm+60+d*.72, 690), (xm+110+d+30*math.sin(i*3), 960), (xm+80+d, 1200), (xm+140+d, 1420, 1), (1120, 1420, 1), (1120, -40, 1)], 8)), c)
    s = fond('#50666f')+s[len(fond('#101b21')):]
    for i in range(20):                                                      # des filets qui convergent tous vers l'entaille
        a = -1.0+2.0*(i+r.uniform(.1, .9))/20; D_ = r.uniform(520, 1000); d0 = r.uniform(40, 330); b = r.uniform(-.30, .30); x0, y0 = xm+118, 698; A = [(x0+d*math.cos(a+b*(d/D_)), y0+d*math.sin(a+b*(d/D_))) for d in [d0+(D_-d0)*u/26 for u in range(27)]]; m = [(4+9*r.random())*math.sin(math.pi*u/26)**.8+.6 for u in range(27)]; c = N[1] if i % 3 else '#0f1a20'; s += p(poly([(x, y-w/2) for (x, y), w in zip(A, m)]+[(x, y+w/2) for (x, y), w in list(zip(A, m))[::-1]]), c, op=.11 if i % 3 else .20)
    for _ in range(80): x, y, q = r.uniform(xm+130, 1080), r.uniform(0, 1360), r.uniform(3, 11); s += el(round(x), round(y), round(q, 1), round(q, 1), 'none', N[1], 2.2, .5)
    s += p(f'M-20 -20H{xm-60}V1420H-20Z', '#080c0e')+clip(f'M-20 -20H{xm-40}V1420H-20Z', halo(150, 690, (420, 310, 210, 120), (J[9], J[8], J[7], J[6]), 4, 1.1))
    # les pièces de bois, vues en bout
    h = 196; y = -90; j = 0
    while y < 1400:
        f = -46*math.exp(-((y+h/2-700)/190)**2); P_ = lissage([(xm-68+f, y+8), (xm+f, y+4), (xm+96+f, y+8), (xm+101+f, y+h/2), (xm+97+f, y+h-6), (xm+f, y+h-3), (xm-66+f, y+h-7), (xm-71+f, y+h/2)], 5); t = 3.0+abs(y+h/2-700)/170; s += p(poly([(xm-76+f, y), (xm+108+f, y), (xm+108+f, y+h), (xm-76+f, y+h)]), NUIT)+p(poly(P_), lum(t+1)); C = clip(poly(P_), ''.join(S(galet(xm+14+f+r.uniform(-12, 12), y+h/2, a, a*1.05, r, .05, 12), lum(t+(1.1 if i % 2 else -.1))) for i, a in enumerate((104, 86, 69, 53, 38, 24, 11)))+trait(courbe([(xm+14+f, y+h/2), (xm-20+f, y+h/2+30), (xm-60+f, y+h/2+38)], 5), 5, 9, NUIT)); s += C+trait([(xm-66+f, y+14), (xm-68+f, y+h-14)], 6, 6, lum(max(0, t-2.2))); y += h; j += 1
    # l'entaille : entre deux pièces, presque de part en part
    yk = -90+196*4; f = -40; s += p(poly([(xm-90+f, yk-15), (xm+74+f, yk-8), (xm+118+f, yk-1), (xm+74+f, yk+8), (xm-90+f, yk+16)]), NUIT)+p(poly([(xm+130+f, yk-4), (xm-80+f, yk-9), (xm-80+f, yk+9), (xm+130+f, yk+4)]), N[1])
    for a, w_, op in ((0, 20, .95), (26, 10, .8), (-26, 10, .8), (52, 7, .6), (-46, 6, .6)): A = [(xm-76+f-u*330, yk+a*u+u*u*(520+a*3)) for u in [i/18 for i in range(19)]]; s += trait(A, w_*.7, w_*2.4, N[1] if a else N[0], op)
    for _ in range(90): u = r.random(); x = xm-80+f-u*330+r.uniform(-20, 20); y = yk+u*u*520+r.uniform(-60, 90)*u; q = r.uniform(2.4, 8); s += S(galet(x, y, q, q*1.2, r, .2, 7), N[0], .9, n=3) if x < xm-90+f else ''
    return s+nuit(500, 700, op=.22)


# ------------------------------------------------------------ 31 · il descend quand même
def p31():
    """Penché au-dessus du puits. La cage s'enfonce, toute petite, avec sa lampe ; l'eau coule déjà le long du bois. Pour animer : la cage rapetisse et la lumière descend avec elle, le reste devient noir."""
    r = random.Random(311); cx, cy = 540, 660; s = fond(NUIT); K = [1050, 860, 706, 580, 478, 396, 330, 276, 232]
    P = lambda R_, a: (cx+R_*math.cos(a)+(1050-R_)*.012, cy+R_*1.02*math.sin(a)); n = 16
    for i, (R0, R1) in enumerate(zip(K, K[1:])):
        t = 9.4-i*.95; off = (i % 2)*math.pi/n; s += p(poly([P(R0, math.tau*j/60) for j in range(60)]), NUIT)
        for j in range(n):
            a, b = off+j*math.tau/n+.012, off+(j+1)*math.tau/n-.012; m = 5; q = [P(R0*.985, a+(b-a)*u/m) for u in range(m+1)]+[P(R1*1.02, b-(b-a)*u/m) for u in range(m+1)]; v = t+r.uniform(-.5, .5)+.5*math.sin(j*1.3+i); s += p(poly(q), lum(v))+trait([P(R1*1.035, a+(b-a)*u/m) for u in range(m+1)], max(2, R1*.010), max(2, R1*.010), lum(v-1.5))
            for _ in range(3): u = r.uniform(R1*1.06, R0*.96); aa = r.uniform(a, b-.08); s += trait([P(u, aa+.02*w) for w in range(5)], 3, 1, lum(v+1.2))
    s += p(poly([P(K[-1], math.tau*j/60) for j in range(60)]), J[1])+p(onde(cx+10, cy, 232, 236, 3, .012), J[2])+halo(cx+10, cy, (190, 150), (J[1], J[0]), 5)
    for a in (.55, 1.9, 2.35, 3.75, 4.9, 5.7):                                # l'eau, le long du bois
        A = [P(R_, a+.02*math.sin(R_/60)) for R_ in range(1040, 236, -40)]; s += trait(A, 20, 4, N[2], .55)+trait(A, 7, 1.6, N[0], .7)
        for _ in range(8): R_ = r.uniform(260, 800); x, y = P(R_, a+r.uniform(-.05, .05)); q = R_/105; s += S(galet(x, y, q, q*1.1, r, .2, 7), N[0], .85, n=3)
    for a in (0, math.pi/2, math.pi, 3*math.pi/2): s += trait([P(1040, a+.02), P(238, a+.02)], 40, 9, NUIT)+trait([P(1040, a+.034), P(238, a+.034)], 6, 2, J[4])
    # la cage, vue de dessus : quatre têtes, une lampe, le câble qui remonte vers nous
    x, y, q = cx+10, cy, 118; s += p(poly([(x-q-9, y-q-9), (x+q+9, y-q-9), (x+q+9, y+q+9), (x-q-9, y+q+9)]), NUIT)+p(poly([(x-q, y-q), (x+q, y-q), (x+q, y+q), (x-q, y+q)]), J[3])+S(galet(x, y, 92, 88, r, .06, 12), J[1])
    for u, v, a, g_ in ((-58, -54, 135, 'casquette'), (60, -52, 225, 'tresse'), (-56, 58, 45, 'casquette'), (58, 58, -45, 'casquette')):
        f = lambda G: translate(rotate(scale(G, 1.5, 1.5, origin=(0, 0)), a, origin=(0, 0)), x+u, y+v); C_, T_ = f(forme([(-27, 3), (-22, -8), (-8, -11), (8, -11), (22, -8), (27, 3), (20, 13), (0, 16), (-20, 13)])), f(forme([(0, -14), (9, -11), (12, 0), (8, 9), (0, 12), (-8, 9), (-12, 0), (-9, -11)]).union(forme([(-9, -9), (-6, -17), (0, -19), (6, -17), (9, -9)]) if g_ == 'casquette' else Point(0, 9).buffer(5)))
        sx, sy = (3 if u < 0 else -3), (3 if v < 0 else -3); s += G_(C_, NUIT)+lisere(C_, sx, sy, J[2])+G_(T_, J[2] if g_ == 'tresse' else J[8])+lisere(T_, sx, sy, J[0])
    s += el(x, y, 17, 17, NUIT)+el(x, y, 11, 11, '#ffffff')+trait([(x-q, y-q), (x+q, y+q)], 9, 9, NUIT, .9)+trait([(x+q, y-q), (x-q, y+q)], 9, 9, NUIT, .9)+el(x, y, 13, 13, NUIT)+trait([(x, y), (x+36, y-300), (x+98, -40)], 9, 40, NUIT)+trait([(x-2, y-10), (x+29, y-300), (x+84, -40)], 2.4, 8, J[4])
    return s+nuit(550, 660, op=.24)


# ------------------------------------------------------------ 40 · le même champ, plus tard
def p40():
    """Le cadre du 39. Ils sont tous sortis : debout, jusqu'à l'horizon. Pour animer : ceux du 39 finissent de monter, les suivants arrivent du fond."""
    vert(); r = random.Random(390); hz = 560; vy = hz-26; s = M.ciel(r=0, bas=hz)+M.disque(540, hz-150, 200)+pays2(hz+2, 39, vide=(300, 780)).replace(J[4], V[2])+p(f'M-20 {hz}H1100V1400H-20Z', TERRE[1]); q = lambda u, y: 540+u*(y-vy)
    Y = [hz+i*i*.53 for i in range(41)]
    for i in range(48): a = -9.6+i*.40; s += p(poly([(q(a, y), y) for y in Y]+[(q(a+.17, y), y) for y in Y[::-1]]), TERRE[2])+p(poly([(q(a+.15, y), y) for y in Y]+[(q(a+.26, y), y) for y in Y[::-1]]), V[3])
    y = hz+7; L = []
    while y < 1660:
        k = (y-vy)/860; w = 118*k+3; x = -40-r.random()*w
        while x < 1130: L.append((y+r.uniform(-20, 20)*k, x, k*r.uniform(.90, 1.12))); x += w*r.uniform(.72, 1.5)
        y += 7+104*k
    for y, x, k in sorted(L):
        e = 330*k/190; T_, C_ = ouvrier(r.choice(GENRES[:10]), r); C_, T_ = place(C_, x, y-164*e, e), place(T_, x, y-164*e, e); dx = max(-1, min(1, (540-x)/200))*(1+2.4*k); s += G_(C_, NUIT)+lisere(C_, dx, -1-1.6*k, lum(3.4+k*2.6+abs(x-540)/420) if 0 else V[min(5, int(1.6+k*2.2+abs(x-540)/330))])+G_(T_, NUIT)+lisere(T_, dx, -1-1.8*k, V[min(4, int(.6+k*1.6+abs(x-540)/330))])
    return s+nuit(540, 640)


if __name__ == '__main__':
    out = Path('out/germinal-jaune'); out.mkdir(parents=True, exist_ok=True)
    for n in ([int(a) for a in sys.argv[1:]] or (21, 26, 27, 28, 29, 30, 31, 40)): Image.fromarray(image(globals()[f'p{n}']())).save(out/f'p{n:02}.jpg', quality=95)
