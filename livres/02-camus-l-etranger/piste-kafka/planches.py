"""Livre 2 · piste dans la manière du livre 1 : les planches (images fixes).
PYTHONPATH=outils python3 livres/02-camus-l-etranger/piste-kafka/planches.py [numéros…]   → out/camus-kafka/NN.jpg, avec la matière du lecteur"""
from base import *


# 1 · « Aujourd'hui, maman est morte. Ou peut-être hier »
def p1():
    s = mur(BL, BF)+p('M-10 -10H1090V250L-10 720Z', BN, op=.55)
    # l'éphéméride et son ombre
    s += p('M304 196H846V1010H304Z', BN, op=.75)+rect(270, 150, 540, 820, JA)+rect(270, 150, 540, 14, JO)+rect(796, 150, 14, 820, JF)+rect(290, 170, 490, 330, BL)
    s += clip('M290 170h490v330h-490Z', el(535, 380, 128, 128, JA)+''.join(p(poly([(535+146*C(a-.045), 380+146*S(a-.045)), (535+420*C(a), 380+420*S(a)), (535+146*C(a+.045), 380+146*S(a+.045))]), CR) for a in np.linspace(math.pi, 2*math.pi, 15))+p('M280 420Q340 404 400 420T520 420T640 420T790 420V510H280Z', BF)+tr('M280 420Q340 404 400 420T520 420T640 420T790 420', CR, 7)+''.join(tr(f'M{x} {y}q22 -12 44 0t44 0', CIEL, 5) for x, y in ((320, 458), (470, 470), (640, 452))))
    s += el(540, 128, 13, 13, INK)+tr('M540 128V152', INK, 6)
    s += rect(318, 556, 456, 380, JF)+rect(306, 540, 456, 376, SAB)+rect(306, 540, 456, 368, INK)+rect(300, 520, 468, 34, INK)+rect(300, 520, 468, 7, COUT)+el(330, 537, 6, 6, JA)+el(738, 537, 6, 6, JA)
    s += p('M306 554'+''.join(f'L{306+i*19} {566+(9 if i % 2 else 0)+4*S(i*2.1):.0f}' for i in range(1, 24))+'L762 554Z', CR)      # ce qui reste de la feuille arrachée
    s += texte(536, 742, 'AUJOUR', 118, CR, 2, 'Anton')+texte(536, 872, 'D’HUI', 118, CR, 2, 'Anton')
    # la feuille d'hier tombe
    q = p('M-190 -150'+''.join(f'L{-190+i*20} {-150+(10 if i % 2 else 0)+5*S(i*1.7):.0f}' for i in range(1, 19))+'L188 -150C176 -40 214 60 192 156C80 128 -60 182 -196 150C-176 40 -206 -60 -190 -150Z', INK)
    s += g('translate(790 1176) rotate(15)', g('translate(34 40)', q.replace(INK, BN), .6)+q+p('M192 156C140 142 120 140 96 140C130 112 170 84 200 78C206 104 204 130 192 156Z', COUT)+texte(-14, 62, 'HIER', 150, CR, 4, 'Anton'))
    return s


# 2 · « Et tout est déjà là » : sous la porte, la lumière a la forme d'un cercueil
def p2():
    F = 'M455 352H640L842 640L668 1420H412L238 640Z'
    def sol(a, b, c, d):
        q = rect(-20, 340, 1120, 1060, a)
        for i in range(-3, 13):
            for j in range(8):
                x, y = i*150-60, 340+j*150; q += p(f'M{x+75} {y+30}L{x+120} {y+75}L{x+75} {y+120}L{x+30} {y+75}Z', b)+p(f'M{x+75} {y+54}L{x+96} {y+75}L{x+75} {y+96}L{x+54} {y+75}Z', c)
        return q+''.join(tr(f'M{i*150-60} 340V1400', d, 5) for i in range(9))+''.join(tr(f'M-20 {340+j*150}H1100', d, 5) for j in range(8))
    s = sol('#17243c', '#101b30', '#1b2c4a', '#0c1424')+clip(F, sol(JA, BL, CR, JO))
    s += rect(-20, -20, 1120, 372, BN)+''.join(motif(x, y, '#12305c', .9) for x, y in ((90, 90), (90, 240), (210, 165), (960, 90), (960, 240), (850, 165), (1070, 165)))+rect(-20, 322, 1120, 30, '#0c1424')
    s += rect(330, -20, 420, 372, INK)+rect(352, -20, 376, 372, BF)+rect(455, -20, 185, 372, CR)        # l'embrasure, la porte entrouverte sur le jour
    s += p('M352 -20H455V352H352Z', BL)+rect(372, -20, 62, 210, BF)+rect(372, 222, 62, 104, BF)+p('M640 -20L728 -20V352L640 352Z', BL)+rect(656, -20, 56, 210, BF)+rect(656, 222, 56, 104, BF)+rect(449, -20, 7, 372, INK)+rect(638, -20, 7, 372, INK)+el(436, 206, 8, 8, JA)
    t = rect(-205, -140, 410, 280, CR)+f'<path d="M-193 -128H193V128H-193Z" fill="none" stroke="{INK}" stroke-width="9"/>'+texte(0, -72, 'TÉLÉGRAMME', 34, BL, 6)+tr('M-160 -52H160', BL, 4)
    for y, m in ((-4, 'MÈRE DÉCÉDÉE.'), (66, 'ENTERREMENT DEMAIN.')): t += rect(-178, y-28, 356, 44, '#ffffff')+rect(-178, y+14, 356, 5, SAB)+texte(-166, y+6, m, 30, INK, 0, 'Liberation Mono', 'start')
    return s+g('translate(540 690) rotate(-7) scale(1.14)', g('translate(12 16)', rect(-205, -140, 410, 280, BRUN), .7)+t)


# 3 · « enterre sa mère » : vu du fond de la tombe
def p3():
    X0, Y0, X1, Y1 = 186, 170, 894, 1010
    s = rect(-10, -10, 1100, 1400, BL)+el(540, 590, 118, 118, JA)
    r = random.Random(4)
    for P, c, c2 in (([(-10, -10), (1090, -10), (X1, Y0), (X0, Y0)], '#3a2716', '#2a1c12'), ([(1090, -10), (1090, 1380), (X1, Y1), (X1, Y0)], '#6b400d', '#4d2e0b'), ([(-10, -10), (X0, Y0), (X0, Y1), (-10, 1380)], '#2c1e14', INK), ([(-10, 1380), (X0, Y1), (X1, Y1), (1090, 1380)], '#8a540c', '#653c0b')):
        q = p(poly(P), c); (ax, ay), (bx, by), (cx, cy), (dx, dy) = P
        for u in (.2, .42, .62, .82):                          # les couches de terre
            A, B = [(mix(ax, dx, u), mix(ay, dy, u)), (mix(bx, cx, u), mix(by, cy, u))] if P[0][1] == P[1][1] or P[1][1] == P[0][1] else [(mix(ax, bx, u), mix(ay, by, u)), (mix(dx, cx, u), mix(dy, cy, u))] if P[0][0] == -10 and P[1][0] == X0 and P[0][1] == -10 else [(mix(ax, dx, u), mix(ay, dy, u)), (mix(bx, cx, u), mix(by, cy, u))]
            n = 14; q += fil([(mix(A[0], B[0], i/n)+r.uniform(-7, 7), mix(A[1], B[1], i/n)+r.uniform(-7, 7)) for i in range(n+1)], c2, 9-5*u)
        for _ in range(16): a, b = r.random(), r.random(); x = mix(mix(ax, bx, a), mix(dx, cx, a), b); y = mix(mix(ay, by, a), mix(dy, cy, a), b); q += el(round(x), round(y), r.uniform(8, 20), r.uniform(6, 13), c2)
        s += clip(poly(P), q)
    s += f'<path d="M{X0} {Y0}H{X1}V{Y1}H{X0}Z" fill="none" stroke="{INK}" stroke-width="10"/>'
    def penche(x, y, a, k=1, coiffe='feutre', acc=JA, corps=INK):
        q = p('M-150 40C-150 -60 -100 -118 -46 -132L46 -132C100 -118 150 -60 150 40Z', corps)+p('M-44 -128L0 -84L44 -128L28 -146H-28Z', CR)+(p('M-10 -112L10 -112L16 -30L0 -10L-16 -30Z', acc) if corps == INK else '')
        q += el(0, -196, 56, 66, INK)
        if coiffe == 'feutre': q += el(0, -226, 104, 40, INK)+p('M-60 -236C-60 -300 60 -300 60 -236Z', INK)+p('M-62 -246Q0 -222 62 -246V-228Q0 -204 -62 -228Z', acc)
        if coiffe == 'voile': q += p('M-70 -140C-96 -240 -50 -286 0 -286C50 -286 96 -240 70 -140L40 -140C54 -200 40 -232 0 -232C-40 -232 -54 -200 -40 -140Z', INK)+tr('M-58 -150C-80 -240 -44 -274 0 -274C44 -274 80 -240 58 -150', COUT, 5)
        if coiffe == 'calot': q += p('M-54 -220C-50 -272 50 -272 54 -220Q0 -240 -54 -220Z', acc)
        return g(f'translate({x} {y}) rotate({a}) scale({k})', q)
    dedans = f'M{X0} {Y0}H{X1}V{Y1}H{X0}Z'
    s += clip(dedans, penche(190, 596, 88, .86, 'voile')+penche(890, 596, -92, .86)+penche(400, 1004, 5, .86, 'feutre')+penche(682, 1008, -4, .84, 'feutre')+penche(398, 178, 184, .80, 'calot', CR, CR))
    # lui : il tourne le dos au trou, il fume
    q = p('M-150 40C-150 -60 -100 -118 -46 -132L46 -132C100 -118 150 -60 150 40Z', BL)+p('M-150 40C-150 -60 -100 -118 -46 -132L-20 -132C-70 -110 -104 -50 -104 40Z', BF)+el(0, -186, 54, 66, INK)+p('M-44 -140Q0 -112 44 -140L52 -122Q0 -92 -52 -122Z', CR)+el(-56, -186, 11, 18, INK)+el(56, -186, 11, 18, INK)
    s += clip(dedans, f'<g transform="translate(674 178) rotate(180) scale(-.92 .92)">{q}</g>')+g('translate(628 356) rotate(152) scale(.9)', cigarette(0, 0, 92))+fumee([(552, 398), (510, 450), (560, 520), (520, 600), (556, 690)], CR, 22)+f'<path d="{dedans}" fill="none" stroke="{INK}" stroke-width="12"/>'
    for x, y, a, k in ((470, 1150, 80, 1.5), (300, 1230, 20, 1.1)):           # une fleur, un peu de terre
        s += g(f'translate({x} {y}) rotate({a}) scale({k})', p('M0 0l18 -10l14 12l-8 16l-20 2Z', '#6b400d'))
    s += g('translate(700 1150) rotate(-28)', tr('M0 0C6 50 0 90 -10 130', BF, 8)+p('M-2 70Q34 50 46 74Q20 92 -2 70Z', BF)+''.join(el(26*C(a), 26*S(a), 17, 17, CR) for a in np.linspace(0, 2*math.pi, 7)[:-1])+el(0, 0, 17, 17, JA))
    return s


# 4 · « Il refuse de la voir une dernière fois »
def p4():
    s = mur(PAP, SAB, y1=930)+p('M-10 -10H1090V250L-10 560Z', '#a98f55', op=.42)+rect(-10, 872, 1100, 44, CR)+rect(-10, 912, 1100, 480, JA)
    for x in range(-900, 2000, 150): s += tr(f'M{540+(x-540)*.62:.0f} 916L{540+(x-540)*1.5:.0f} 1380', JF, 5)
    s += tr('M-10 1010H1090M-10 1150H1090', JF, 5)
    # la fenêtre haute
    s += rect(396, 120, 288, 250, INK)+rect(410, 134, 260, 222, BL)+el(600, 236, 52, 52, JA)+tr('M540 134V356M410 245H670', INK, 9)+rect(380, 366, 320, 20, CR)+rect(380, 384, 320, 6, SAB)
    # le cercueil sur ses tréteaux, couvercle soulevé
    s += p('M120 1096H760L800 1130H90Z', JF)+''.join(tr(f'M{x-46} 1094L{x} 876L{x+46} 1094', INK, 15) for x in (230, 600))
    s += p('M118 720H716L752 760L716 880H118L92 760Z', INK)+p('M134 746H706L728 768L702 862H132L112 768Z', JF)+p('M134 746H706L728 768H112Z', BRUN)+''.join(tr(f'M{130+6*i} {790+24*i}H{716-7*i}', BRUN, 5) for i in range(3))+''.join(rect(x, 800, 46, 12, JA)+tr(f'M{x+4} 812q19 26 38 0', JA, 6) for x in (210, 400, 590))
    s += p('M118 724L692 566L724 592L716 640L150 744Z', INK)+p('M146 722L688 578L706 594L700 626L160 730Z', JF)+tr('M190 706L660 582', JA, 6)+p('M160 744L716 640L716 744Z', BN)+p('M200 742L600 668L640 742Z', CR)
    # le concierge le soulève
    s += g('translate(150 1064) scale(.80)', p('M-60 -4H120V14H-60Z', JF, op=.6)+monsieur([(4, -500), (90, -430), (176, -500)], .3, JA, 'casquette', CR, .5, 1))
    # lui s'en va
    s += p('M800 1066H1010L960 1090H770Z', JF)+g('translate(880 1072) scale(.86)', meursault([(-4, -510), (70, -420), (92, -560)], .75))+cigarette(966, 590, 62, -6)+fumee([(1030, 584), (1050, 520), (1010, 450), (1050, 380), (1024, 300)], CR if 0 else '#ffffff', 22)
    return s


# 5 · « il boit un café au lait… et il ne pleure pas » : un œil, et rien n'en coule
def p5():
    s = rect(-10, -10, 1100, 1400, BL)+''.join(rect(-10, y, 1100, 44, BF) for y in range(20, 1400, 88))
    s += p('M-10 -10H1090V420L-10 900Z', BN, op=.5)
    A = 'M52 640C220 372 390 292 548 292C720 292 880 380 1032 640C880 878 720 968 548 968C380 968 210 880 52 640Z'
    s += g('translate(26 40)', p(A, BN), .8)+p(A, CR)+f'<path d="M112 640C258 418 402 346 548 346C700 346 838 424 972 640C838 838 700 914 548 914C404 914 250 836 112 640Z" fill="none" stroke="{BL}" stroke-width="10"/>'
    s += g('translate(22 30)', el(542, 634, 224, 224, SAB)+tr('M746 560C880 480 900 700 756 690', SAB, 46))
    s += tr('M740 556C872 480 896 700 752 690', INK, 56)+tr('M740 556C872 480 896 700 752 690', CR, 40)+el(542, 630, 228, 228, INK)+el(542, 630, 220, 220, CR)+el(542, 630, 190, 190, INK)
    s += el(542, 630, 183, 183, JF)
    r = random.Random(7)
    for i in range(44):                                         # le lait dans le café : les stries de l'iris
        a = i*2*math.pi/44+r.uniform(-.03, .03); q0, q1 = r.uniform(84, 104), r.uniform(140, 174); s += tr(f'M{542+q0*C(a):.1f} {630+q0*S(a):.1f}L{542+q1*C(a+.05):.1f} {630+q1*S(a+.05):.1f}', (JA, SAB, JO)[i % 3], 9 if i % 2 else 6)
    s += el(542, 630, 80, 80, INK)+p('M486 556Q520 520 566 532Q528 560 512 600Q488 590 486 556Z', CR)+tr('M400 560Q424 494 482 472', CR, 12)
    s += p('M-10 -10H1090V420L-10 900Z', BN, op=.22)
    # la cigarette, en bas, et la cuiller
    s += g('translate(640 1196) rotate(-9)', g('translate(12 16)', rect(-300, -20, 470, 40, BN), .7)+g('scale(2.1)', cigarette(-140, 0, 220)))+fumee([(832, 1168), (900, 1080), (880, 1000), (960, 920), (940, 800)], CR, 26)
    s += g('translate(208 1172) rotate(24)', g('translate(10 14)', el(0, 0, 62, 42, BN)+rect(40, -9, 250, 18, BN), .7)+rect(48, -9, 250, 18, JA)+el(0, 0, 64, 42, JA)+el(-4, -2, 46, 27, JF)+tr('M70 -3H280', CR, 4))
    return s


# 6 · « il va se baigner, retrouve Marie » : la bouée, vue du ciel
def p6():
    s = rect(-10, -10, 1100, 1400, BL)
    for j in range(24):
        y = 10+j*62; s += tr('M-40 %d'%y+''.join(f'q{45} {-24 if (i+j) % 2 else 24} 90 0' for i in range(14)), BF, 13 if j % 3 else 20)
    r = random.Random(3)
    for i in range(20): x, y = r.uniform(0, 1040), r.uniform(20, 1340); s += tr(f'M{x:.0f} {y:.0f}q22 -13 44 0t44 0', CR if i % 3 else CIEL, 6)
    cx, cy, R = 540, 560, 392
    s += g('translate(60 92)', el(cx, cy, R, R, BN), .75)+el(cx, cy, R, R, INK)+el(cx, cy, R-9, R-9, JA)+f'<circle cx="{cx}" cy="{cy}" r="{R-44}" fill="none" stroke="{CR}" stroke-width="26"/>'
    s += clip(rond(cx, cy, R-60), ''.join(tr(f'M{x} 100V1000', JO, 6) for x in range(180, 920, 74)))+''.join(el(round(cx+(R-44)*C(a)), round(cy+(R-44)*S(a)), 13, 13, BF) for a in np.linspace(.2, 2*math.pi+.2, 9)[:-1])
    def corps(q): return g('translate(16 22)', q(JF, JF, JF), .9)+q(INK, None, None)
    def marie(c, m, _):
        s = fil([(-26, 90), (-40, 230), (-30, 372)], c, 50)+fil([(28, 90), (48, 226), (22, 366)], c, 50)+el(-34, 392, 24, 32, c)+el(20, 388, 24, 32, c)
        s += fil([(-62, -124), (-134, -190), (-70, -268)], c, 32)+fil([(62, -124), (150, -60), (176, 30)], c, 32)+souple([(-74, -140), (0, -156), (74, -140), (66, -60), (50, 0), (72, 84), (40, 128), (-40, 128), (-72, 84), (-50, 0), (-66, -60)], m or CR)
        if not m: s += clip(poly(lissage([(-74, -140), (0, -156), (74, -140), (66, -60), (50, 0), (72, 84), (40, 128), (-40, 128), (-72, 84), (-50, 0), (-66, -60)], 8)), ''.join(rect(-100, y, 200, 22, BL) for y in range(-150, 140, 44)))+souple([(-60, -150), (0, -166), (60, -150), (36, -112), (0, -98), (-36, -112)], c)
        s += rect(-18, -190, 36, 50, c)+el(0, -226, 50, 58, c)
        return s+(souple([(-60, -222), (-46, -284), (0, -298), (46, -284), (62, -222), (84, -300), (30, -350), (-40, -346), (-88, -290)], c) if m is None else el(0, -270, 80, 66, c))
    def lui(c, m, _):
        s = fil([(-28, 120), (-34, 250), (-56, 380)], c, 54)+fil([(28, 120), (60, 236), (40, 372)], c, 54)+el(-60, 400, 24, 32, c)+el(38, 394, 24, 32, c)
        s += fil([(-80, -110), (-150, -10), (-132, 100)], c, 36)+fil([(80, -110), (150, -40), (96, 60)], c, 36)+souple([(-94, -132), (0, -146), (94, -132), (84, -40), (62, 50), (66, 130), (-66, 130), (-62, 50), (-84, -40)], c)
        s += souple([(-64, 56), (64, 56), (72, 160), (8, 168), (0, 138), (-8, 168), (-72, 160)], m or BL)+rect(-20, -180, 40, 50, c)+el(0, -214, 50, 60, c)
        return s+('' if m else tr('M0 -110V40', COUT, 5)+tr('M-46 -92Q-24 -76 -6 -92M46 -92Q24 -76 6 -92', COUT, 5)+tr('M-62 64H62', CR, 7))
    s += g(f'translate(396 540) rotate(-12) scale(.92)', corps(marie))+g(f'translate(618 584) rotate(-80) scale(.92)', corps(lui))
    return s


# 7 et 17 · la même foule : elle rit au cinéma, elle pleure à la fin
def foule(pleure):
    r = random.Random(12); s = rect(-10, -10, 1100, 1400, BN if pleure else BF)
    if not pleure: s += p('M540 -260L1500 1000H-420Z', JA)+p('M540 -260L1010 700H70Z', '#ffcf5c')
    else: s += p('M-10 -10H1090V200L-10 520Z', INK, op=.6)
    V = (BF, '#2c4f86', INK, '#3c5f98', BN) if pleure else (BL, PAP, JO, BF, CR)
    R = [(150, .62, 7, 0), (330, .74, 6, .5), (540, .90, 5, 0), (800, 1.08, 4, .5), (1100, 1.3, 4, 0)]
    for j, (y, k, n, d) in enumerate(R):
        e = 1080/(n-1)*(1.0 if n > 4 else 1.02)
        for i in range(n+1):
            x = (i-d)*e if n != 5 else i*e/1.0-0; f = r.randrange(5); v = V[(i*2+j) % 5]; lui = j == 2 and i == 2; elle = j == 2 and i == 3
            if lui: x = 540
            if pleure and j == 1 and abs(x-540) < 150: v = CIEL
            q = p('M-150 330C-150 170 -112 128 -44 112L44 112C112 128 150 170 150 330V700H-150Z', BL if lui else JA if elle else v)
            if v in (BL, PAP, CR) and not lui and not elle and (i+j) % 2: q += clip('M-150 330C-150 170 -112 128 -44 112L44 112C112 128 150 170 150 330V700H-150Z', ''.join(rect(a, 100, 13, 640, BF if v != BL else CR) for a in range(-150, 150, 39)))
            if lui: q += p('M-44 108L0 176L44 108L74 128L22 214L0 180L-22 214L-74 128Z', CR)+rect(88, 226, 60, 62, INK)
            elif not elle: q += p('M-40 112L0 166L40 112L30 100H-30Z', CR if v in (BF, INK, BN, JO, BL, '#2c4f86', '#3c5f98') else INK)
            else: q += el(0, 118, 62, 34, INK)
            pe = INK if lui else ('#7fa3d6', '#a9c4e8', '#6b90c6')[(i+j) % 3] if pleure else (PAP, CR, '#f3dcae')[(i+j) % 3]; om = BF if pleure else ('#e3c88e', '#ecd9ac', '#dfbd7c')[(i+j) % 3]; c = BN if pleure else INK
            T = p('M-34 60H34V124Q0 150 -34 124Z', om if not lui else INK)+el(-86, -24, 15, 26, pe)+el(86, -24, 15, 26, pe)+p('M-84 -40C-86 -120 -50 -150 0 -150C50 -150 86 -120 84 -40C82 40 50 92 0 92C-50 92 -82 40 -84 -40Z', pe)
            if not lui: T += p('M84 -40C82 40 50 92 0 92C-16 92 -30 86 -42 76C14 70 52 20 50 -60C50 -96 40 -124 24 -147C62 -140 86 -112 84 -40Z', om, op=.75)+tr('M2 -22L-10 6H4', c, 6)
            if elle: T += p('M-92 60C-140 -20 -128 -176 0 -176C128 -176 140 -20 92 60C76 84 60 70 66 40L70 -60C30 -70 -10 -90 -30 -116C-40 -84 -56 -66 -70 -56L-66 40C-60 70 -76 84 -92 60Z', INK)
            elif lui: T += tr('M-50 -112Q0 -134 44 -118', COUT, 6)
            elif f == 0: T += p('M-88 -92C-92 -210 92 -210 88 -92Z', INK)+p('M-90 -116Q0 -88 90 -116V-92Q0 -64 -90 -92Z', JA if not pleure else CIEL)+p('M-150 -96Q0 -58 150 -96Q0 -34 -150 -96Z', INK)
            elif f == 1: T += p('M-88 -50C-96 -170 96 -170 88 -50Q60 -104 0 -104Q-60 -104 -88 -50Z', INK)+el(0, -172, 46, 36, INK)
            elif f == 2: T += p('M-90 -46C-108 -176 108 -176 90 -46C80 -90 40 -106 -20 -92C-60 -88 -80 -74 -90 -46Z', INK)
            elif f == 3: T += p('M-96 -76C-90 -178 90 -178 96 -76Z', BL if not pleure else BN)+p('M-96 -84Q0 -58 96 -84V-68Q0 -40 -96 -68Z', INK)
            else: T += p('M-88 -40C-92 -84 -84 -110 -66 -122C-74 -90 -78 -66 -78 -40ZM88 -40C92 -84 84 -110 66 -122C74 -90 78 -66 78 -40Z', INK)
            if lui: pass
            elif not pleure:
                T += tr('M-54 -30Q-34 -54 -14 -30M14 -30Q34 -54 54 -30', c, 8)+(p('M-46 30Q0 44 46 30C44 72 22 82 0 82C-22 82 -44 72 -46 30Z', c)+p('M-38 36Q0 48 38 36L34 48Q0 58 -34 48Z', '#ffffff'))
            else:
                T += p('M-44 -14H-26L-28 80Q-38 84 -44 62ZM44 -14H26L28 80Q38 84 44 62Z', CR)+tr('M-56 -28Q-34 -6 -14 -24M56 -28Q34 -6 14 -24', c, 8)+tr('M-58 -52L-20 -66M58 -52L20 -66', c, 7)+(p('M-30 66Q0 30 30 66Q16 54 0 54Q-16 54 -30 66Z', c))
                if (i+2*j) % 5 == 1: T += p('M-60 20L0 -6L66 24L40 120L-10 96L-56 130Z', CR)+tr('M0 -6L-10 96M66 24L10 60', SAB, 5)
            tilt = 0 if lui else r.uniform(-15, 15) if not pleure else r.uniform(-8, 14)
            s += g(f'translate({x:.0f} {y+(0 if lui else r.uniform(-16, 16)):.0f}) scale({k})', q+g(f'rotate({tilt:.1f} 0 90)', T))
    return s
def p7(): return foule(0)


# 8 · « L'épouser ? Ça lui est égal. » : le panneau de fête foraine
def p8():
    s = rect(-10, -10, 1100, 1400, BL)+''.join(p(f'M{x} {y}q34 -56 88 -34q40 -52 92 -6q60 -8 66 40Z', CR) for x, y in ((40, 180), (820, 130)))+rect(-10, 700, 1100, 220, BF)+''.join(tr(f'M{x} {y}q24 -13 48 0t48 0', CIEL, 6) for x, y in ((20, 740), (880, 750), (960, 800), (30, 820)))+p('M-10 860Q260 836 540 860T1090 850V1400H-10Z', PAP)+tr('M-10 860Q260 836 540 860T1090 850', CR, 14)
    r = random.Random(8); s += ''.join(el(round(r.uniform(0, 1080)), round(r.uniform(900, 1350)), 4, 3, '#d8bd84') for _ in range(120))
    s += p('M130 1060H760L1040 1180H330Z', SAB)
    P = 'M110 220Q440 60 770 220V1050H110Z'; M, H_ = (292, 440), (590, 410)
    s += tr('M150 1040L96 1110M730 1040L786 1110', INK, 22)+g('translate(16 0)', p(P, JF))+p(P, INK)+clip('M124 230Q440 76 756 230V1036H124Z', rect(100, 60, 700, 1000, JA)+''.join(p(poly([(440, 560), (440+900*C(a), 560+900*S(a)), (440+900*C(a+.13), 560+900*S(a+.13))]), JO) for a in np.linspace(0, 2*math.pi, 25)[:-1])
        # la mariée
        +p('M218 560C160 700 120 900 96 1060H488C470 880 420 700 366 560Z', CR)+p('M240 552L344 552L360 690H226Z', CR)+tr('M226 690Q292 716 360 690', SAB, 8)+''.join(tr(f'M{x} 730Q{x-(292-x)*.4:.0f} 880 {x-(292-x)*.8:.0f} 1040', SAB, 6) for x in (236, 272, 312, 350))+p('M292 330C180 330 150 480 170 720C186 760 210 700 216 640L240 540H344L368 640C374 700 398 760 414 720C434 480 404 330 292 330Z', '#fff3d6')+''.join(el(292+x, 338+abs(x)*.26, 17, 17, BL) for x in range(-90, 91, 30))
        +''.join(el(292+x, 760+y, 20, 20, c) for x, y, c in ((-30, 0, BL), (0, -18, JA), (30, 0, BL), (-14, 24, JA), (16, 26, BL)))+tr('M280 790L262 850M292 794V860M306 790L322 846', BL, 7)
        # le marié
        +p('M506 540C452 580 448 760 456 1060H728C736 760 730 580 676 540Z', INK)+p('M548 530H634L592 780Z', CR)+p('M560 560L592 578L624 560V602L592 584L560 602Z', INK)+tr('M548 534L500 640L556 700M634 534L684 640L628 700', COUT, 6)+el(676, 640, 18, 18, CR)+p('M500 330H684V350H500ZM524 200H660V336H524Z', INK)+rect(524, 300, 136, 22, BL))
    s += f'<path d="M124 230Q440 76 756 230V1036H124Z" fill="none" stroke="{CR}" stroke-width="8"/>'
    x, y = M; s += el(x, y, 78, 92, INK)+el(x, y, 68, 82, INK)+p(f'M{x-46} {y-30}C{x-46} {y+50} {x-24} {y+74} {x} {y+74}C{x+24} {y+74} {x+46} {y+50} {x+46} {y-30}C{x+20} {y-34} {x-4} {y-44} {x-14} {y-60}C{x-22} {y-44} {x-34} {y-34} {x-46} {y-30}Z', CR)
    s += p(f'M{x+46} {y-30}C{x+46} {y+50} {x+24} {y+74} {x} {y+74}C{x+22} {y+50} {x+28} {y} {x+22} {y-36}Z', SAB)+tr(f'M{x-32} {y-4}q10 -12 20 0M{x+12} {y-4}q10 -12 20 0M{x+1} {y+4}l-6 14h8', INK, 5)+p(f'M{x-22} {y+30}Q{x} {y+38} {x+22} {y+30}Q{x+16} {y+54} {x} {y+54}Q{x-16} {y+54} {x-22} {y+30}Z', INK)
    x, y = H_; s += el(x, y, 78, 92, INK)+clip(f'M{x-68} {y}a68 82 0 1 0 136 0a68 82 0 1 0 -136 0Z', rect(x-90, y-110, 200, 240, BL)+rect(x-90, y+20, 200, 90, BF)+tr(f'M{x-70} {y+44}q17 -9 34 0t34 0t34 0t34 0', CIEL, 5)+p(f'M{x-90} {y-12}q30 -40 66 -20q40 -30 60 14Z', CR))
    s += p('M840 1236H1010L1090 1262V1280H900Z', SAB)+g('translate(916 1240) scale(.80)', meursault([(-6, -510), (62, -420), (86, -556)], 0))+cigarette(990, 792, 60, -5)+fumee([(1050, 786), (1070, 720), (1030, 650), (1064, 580), (1036, 500)], CR, 20)
    return s


# 9 · « Raymond, un type louche, bat sa maîtresse »
def p9():
    s = mur(BF, BN)+p('M-10 -10H700L-10 640Z', BN, op=.5)
    # la porte entrouverte : ce qui reste
    s += rect(650, 90, 440, 1090, INK)+rect(672, 112, 420, 1068, CR)+rect(696, 136, 400, 1044, JA)+p('M696 136H1090V360L696 520Z', JO)+rect(696, 930, 400, 260, JF)+''.join(tr(f'M{x} 930L{x-60} 1190', BRUN, 5) for x in range(740, 1200, 80))
    s += p('M700 1010H1090V1060H740Z', BRUN, op=.7)+g('translate(916 962) rotate(94)', tr('M-60 -150V60M60 -150V60', INK, 16)+rect(-72, 40, 144, 22, INK)+tr('M-60 60L-70 180M60 60L70 180M-40 60L-30 170M40 60L52 166', INK, 14)+''.join(tr(f'M-60 {y}H60', INK, 10) for y in (-140, -90, -40)))
    s += g('translate(812 1120) rotate(-14)', p('M0 0C40 -6 70 -40 104 -44C122 -30 112 -6 104 6L98 56H88L84 14C50 22 14 22 -14 14Q-14 2 0 0Z', INK)+tr('M20 -2Q56 -14 84 -34', BL, 7))+''.join(el(x, y, 8, 8, CR, INK, 4) for x, y in ((760, 1046), (794, 1070), (884, 1058), (936, 1084), (990, 1066), (1012, 1110), (964, 1136)))
    s += rect(-10, 1180, 1100, 220, BRUN)+tr('M-10 1180H1090', INK, 8)
    # lui, trop près : costume rayé, feutre sur l'œil, la main bandée
    V = 'M-60 1400V640C-40 540 60 486 170 470L390 470C520 488 610 560 630 700L668 1400Z'
    s += g('translate(20 26)', p(V, BN), .7)+p(V, INK)+clip(V, ''.join(tr(f'M{x} 440Q{x+(x-280)*.10:.0f} 900 {x+(x-280)*.18:.0f} 1420', JA, 4.5) for x in range(-60, 700, 46))+p('M176 460L286 800L400 460Z', CR)+p('M256 500H318L332 760L288 830L244 760Z', BL)+p('M250 484H326L312 530H262Z', BL)+p('M176 460L286 800L150 640L110 560Z', INK)+p('M400 460L286 800L430 640L466 560Z', INK)+tr('M176 462L286 800L402 462', COUT, 7)+tr('M150 640L110 560L160 540M430 640L466 560L414 540', COUT, 6)+tr('M288 830V1400', COUT, 6))+tr('M634 720L668 1390', JA, 8)
    s += el(290, 960, 13, 13, JA)+el(290, 1130, 13, 13, JA)+p('M448 700L536 690L540 716L452 726Z', CR)+p('M470 698L484 640L506 690L526 646L532 692Z', CR)
    s += p('M210 380H370V480Q290 540 210 480Z', INK)+p('M186 456L290 548L394 456L372 436L290 500L208 436Z', CR)
    s += p('M150 170C150 360 180 440 290 446C392 440 430 350 428 170Z', INK)+el(146, 290, 20, 36, INK)
    s += p('M320 356Q356 342 408 350Q402 364 362 364Q332 366 320 356ZM312 356Q276 342 228 352Q236 366 270 365Q300 366 312 356Z', COUT)+tr('M366 392L456 424', JA, 8)+tr('M286 394Q326 402 366 390', COUT, 6)
    s += g('rotate(9 290 200)', p('M40 214Q290 128 540 214Q290 300 40 214Z', INK)+p('M132 206C118 40 180 -10 270 20C330 -14 460 20 446 206Q290 250 132 206Z', INK)+p('M128 158Q290 206 450 158V204Q290 252 130 204Z', JA)+tr('M210 60Q200 110 214 150', COUT, 7)+tr('M54 214Q290 292 526 214', COUT, 6))
    # le bras et la bande
    s += fil([(596, 780), (560, 1060), (390, 966)], INK, 118)+tr('M650 790Q646 1050 566 1118', JA, 7)+g('translate(372 958) rotate(28)', rect(24, -66, 34, 132, CR)+el(50, 0, 9, 9, JA)+souple([(24, -56), (-60, -70), (-112, -40), (-120, 20), (-90, 58), (-20, 62), (24, 52)], CR)+''.join(tr(f'M{x} -64Q{x-16} 0 {x+4} 58', SAB, 7) for x in (-4, -36, -68))+tr('M-100 -30L10 46', SAB, 7)+fil([(-80, -52), (-132, -72)], INK, 26)+fil([(-112, -14), (-150, -20)], INK, 26)+fil([(-112, 18), (-146, 22)], INK, 25)+rect(-134, -84, 14, 28, JA))
    return s
# 10 · « Un dimanche, sur une plage écrasée de soleil »
def p10():
    sx, sy = 540, 120; s = rect(-10, -10, 1100, 1400, JA)
    s += ''.join(p(poly([(sx, sy), (sx+1900*C(a), sy+1900*S(a)), (sx+1900*C(a+math.pi/26), sy+1900*S(a+math.pi/26))]), CR) for a in np.arange(0, 2*math.pi, math.pi/13))
    s += rect(-10, 470, 1100, 128, BL)+rect(-10, 470, 1100, 14, BF)+''.join(tr(f'M{x} {y}h{l}', CR, 7) for x, y, l in ((60, 520, 90), (220, 552, 60), (330, 512, 120), (470, 546, 150), (500, 578, 90), (420, 574, 40), (650, 516, 80), (700, 560, 60), (70, 578, 50)))
    s += clip('M-10 596H1090V1400H-10Z', rect(-10, 596, 1100, 820, JA)+''.join(p(poly([(sx, sy), (sx+1900*C(a), sy+1900*S(a)), (sx+1900*C(a+math.pi/26), sy+1900*S(a+math.pi/26))]), '#ffcf5c') for a in np.arange(0, 2*math.pi, math.pi/13)))+tr('M-10 598Q200 588 420 600T840 594T1090 600', CR, 14)
    s += el(sx, sy, 262, 262, CR)+el(sx, sy, 236, 236, JA)+f'<circle cx="{sx}" cy="{sy}" r="204" fill="none" stroke="{CR}" stroke-width="9"/>'
    # le rocher noir, et son ombre
    s += p('M770 1400L700 1010L742 860L716 700L800 560L842 420L940 372L1000 300L1090 270V1400Z', INK)+p('M800 560L842 420L940 372L900 520L930 690L850 640ZM742 860L850 800L830 1000L760 1120Z', '#3a3034')+tr('M1000 300L972 470L1010 640L960 820M930 690L880 900L930 1120', COUT, 7)+p('M700 1010L770 1400H560Q600 1180 700 1010Z', BRUN)
    r = random.Random(5)
    for i in range(9): x, y, k = 300-9*i+(20 if i % 2 else -14)*(1+.12*i), 950+22*i+3.6*i*i, .7+.11*i; s += g(f'translate({x:.0f} {y:.0f}) scale({k:.2f})', el(0, 0, 13, 6, JF))
    s += el(300, 906, 70, 13, BRUN)+g('translate(300 906) scale(.42)', meursault([(-6, -510), (-30, -400), (10, -300)], .6))
    return s


# 11 · « il croise un Arabe, dont le roman ne dira jamais le nom » : la plaque vide
def p11():
    s = mur(BL, BF)+p('M-10 -10H1090V60L-10 560Z', BN, op=.5)+rect(-10, 1296, 1100, 12, BN)+rect(-10, 1308, 1100, 100, BF)
    def cadre(x, y, w, h, f, q, nom, k=1):
        z = rect(x+22, y+28, w, h, BN).replace('opacity="1"', 'opacity="0.7"')+rect(x, y, w, h, INK)+rect(x+9*k, y+9*k, w-18*k, h-18*k, JA)+rect(x+28*k, y+28*k, w-56*k, h-56*k, INK)+clip(f'M{x+34*k} {y+34*k}h{w-68*k}v{h-68*k}h{-w+68*k}Z', rect(x, y, w, h, f)+g(f'translate({x+w/2} {y+h-30*k}) scale({k})', q))
        lw, lh = (w*.86, 54) if nom else (w*.56, 78); a, b = x+w/2-lw/2, y+h+(22 if nom else 30)
        return z+rect(a+7, b+9, lw, lh, BN)+rect(a, b, lw, lh, JA)+f'<path d="M{a+7} {b+7}h{lw-14}v{lh-14}h{-lw+14}Z" fill="none" stroke="{BRUN}" stroke-width="4"/>'+el(a+17, b+lh/2, 4.5, 4.5, BRUN)+el(a+lw-17, b+lh/2, 4.5, 4.5, BRUN)+(texte(x+w/2, b+38, nom, 31, INK, 1, 'Bitter') if nom else '')
    T = lambda: rect(-22, -196, 44, 60, INK)+p('M-60 -250C-62 -310 -36 -330 0 -330C36 -330 62 -310 60 -250C58 -200 36 -166 0 -166C-36 -166 -58 -200 -60 -250Z', INK)+el(-62, -244, 10, 18, INK)+el(62, -244, 10, 18, INK)
    ep = 'M-128 20C-128 -80 -96 -118 -36 -134L36 -134C96 -118 128 -80 128 20Z'
    lui = p(ep, BL)+T()+p('M-34 -138L0 -84L34 -138L60 -122L18 -58L0 -80L-18 -58L-60 -122Z', CR)+rect(80, -46, 46, 40, INK)
    marie = p(ep, INK)+clip(ep, ''.join(rect(-140, y, 280, 15, CR) for y in range(-140, 30, 34)))+p('M-76 -160C-120 -250 -90 -356 0 -356C90 -356 120 -250 76 -160C60 -140 -60 -140 -76 -160Z', INK)+rect(-22, -170, 44, 50, INK)
    ray = p(ep, INK)+clip(ep, ''.join(tr(f'M{x} -140V30', JA, 4) for x in range(-126, 130, 21)))+T()+p('M-34 -138L0 -70L34 -138Z', CR)+p('M-8 -118H8L13 -60L0 -34L-13 -60Z', BL)+p('M-108 -286Q0 -250 108 -290Q0 -232 -108 -286Z', INK)+p('M-62 -284C-70 -390 70 -390 62 -286Z', INK)+p('M-64 -306Q0 -282 64 -308V-286Q0 -262 -64 -284Z', JA)
    s += cadre(54, 74, 296, 330, PAP, lui, 'MEURSAULT', .76)+cadre(392, 74, 296, 330, JO, marie, 'MARIE', .72)+cadre(730, 74, 296, 330, CIEL, ray, 'RAYMOND', .70)
    # l'homme de la source, en bleu de travail, au soleil
    q = rect(-300, -520, 600, 600, JA)+el(0, -250, 150, 150, CR)+p(ep, BF)+p('M-128 20C-128 -80 -96 -118 -36 -134L-14 -60L-20 20Z', BL)+p('M128 20C128 -80 96 -118 36 -134L14 -60L20 20Z', BL)+T()+p('M-38 -140L0 -84L38 -140L66 -124L24 -52L0 -78L-24 -52L-66 -124Z', BF)+''.join(el(0, y, 5, 5, CR) for y in (-46, -16))+tr('M52 -48H96V-6H52Z', BF, 6)
    return s+cadre(300, 560, 480, 560, JA, g('scale(1.12)', q), '', 1.24)


# 12 · « La lumière l'aveugle. Un couteau brille. »
def p12():
    s = rect(-10, -10, 1100, 1400, JA)+el(430, 150, 108, 108, CR)+f'<circle cx="430" cy="150" r="136" fill="none" stroke="{CR}" stroke-width="9"/>'+rect(-10, 640, 1100, 96, BL)+''.join(tr(f'M{x} {y}h{l}', CR, 6) for x, y, l in ((380, 672, 90), (500, 704, 60), (420, 712, 40), (590, 680, 50)))+rect(-10, 734, 1100, 10, CR)+rect(-10, 744, 1100, 660, JO)
    s += p('M560 1400L640 1120L610 960L700 800L690 620L770 470L760 300L850 180L870 60L940 -10H1090V1400Z', INK)+p('M770 470L760 300L850 180L860 340L920 480L840 560ZM700 800L800 740L790 900L640 1120L610 960Z', '#3a3034')+tr('M940 -10L960 160L920 300L980 520L930 700M980 520L1040 760L1000 980', COUT, 7)
    # l'éclat part de la lame et traverse toute l'image
    K = (742, 1010); s += p(f'M{K[0]} {K[1]}L-10 330V640Z', CR)
    # lui, la main devant les yeux
    s += g('translate(236 1500) scale(1.42)', meursault([(-4, -506), (92, -520), (66, -652)], 0))
    # l'autre, assis à l'ombre, en bleu de travail
    q = el(20, 6, 180, 16, '#0f0c0d')+fil([(66, -40), (-60, -120), (-86, 0)], BF, 48)+fil([(70, -34), (-20, -70), (-30, 0)], BL, 48)+p('M-120 -14H-68L-66 6H-128ZM-66 -14H-12L-10 6H-74Z', '#0f0c0d')
    q += p('M30 -8C20 -90 24 -190 60 -224L112 -224C150 -190 146 -60 130 -4Z', BL)+tr('M118 -210C140 -150 136 -60 122 -10', BF, 12)+p('M52 -232L112 -236L104 -200L70 -196Z', CR)+p('M52 -330C60 -362 120 -362 126 -322C130 -280 118 -246 100 -240H66L62 -262L46 -268L48 -284L36 -292Z', '#0f0c0d')+fil([(88, -190), (30, -136), (-26, -176)], BL, 34)+el(-32, -182, 17, 17, '#0f0c0d')
    s += g('translate(806 1184)', q+g('translate(-40 -186) rotate(-140)', p('M0 -8H-34V8H0Z', JF)+p('M0 -9H34Q50 -4 56 2L0 9Z', '#ffffff')))
    return s


# 13 · « Il tire. Puis il tire encore quatre fois » : « quatre coups brefs que je frappais sur la porte du malheur »
def p13():
    s = mur('#15284a', '#0f1f3b')+rect(-10, 1010, 1100, 400, '#1a1416')
    for x in range(-1200, 2400, 170): s += tr(f'M{540+(x-540)*.55:.0f} 1010L{540+(x-540)*1.5:.0f} 1400', '#0c090a', 6)
    s += rect(236, 60, 608, 950, JA)+rect(250, 74, 580, 940, INK)+rect(262, 86, 556, 926, '#2b2326')
    s += ''.join(rect(x, y, w, h, INK)+rect(x+10, y+10, w-20, h-20, '#332a2d')+tr(f'M{x+10} {y+h-10}V{y+10}H{x+w-10}', COUT, 5) for x, y, w, h in ((300, 126, 222, 400), (558, 126, 222, 400), (300, 580, 222, 384), (558, 580, 222, 384)))
    s += rect(262, 1000, 556, 14, CR)+p('M250 1014H830L1010 1400H70Z', JF, op=.55)
    s += rect(772, 520, 34, 90, JF)+el(789, 548, 15, 15, JA)+el(789, 590, 6, 6, INK)+''.join(rect(252, y, 16, 90, JF) for y in (170, 840))
    H_ = [(424, 300, 176, 1150, 74, JA), (596, 420, 420, 1240, 70, CR), (690, 330, 742, 1180, 66, JA), (610, 640, 610, 1330, 64, CR), (704, 560, 960, 1262, 74, JA)]
    for x, y, a, b, r, c in H_:                                 # chaque trou, son rai et sa tache de soleil
        d = math.hypot(a-x, b-y); nx, ny = -(b-y)/d, (a-x)/d; s += p(f'M{x+nx*15:.1f} {y+ny*15:.1f}L{a+nx*r:.1f} {b+ny*r*.4:.1f}L{a-nx*r:.1f} {b-ny*r*.4:.1f}L{x-nx*15:.1f} {y-ny*15:.1f}Z', JA, op=.42)+el(a, b, r*1.05, r*.36, JA)+el(a, b, r*.72, r*.23, CR)
    for x, y, a, b, r, c in H_:
        s += p(poly([(x+(34 if i % 2 else 21)*C(i*math.pi/7+x), y+(34 if i % 2 else 21)*S(i*math.pi/7+x)) for i in range(14)]), '#0f0c0d')+el(x, y, 18, 18, CR)
    return s


# 14 · « Au procès, on parle à peine du meurtre. On parle de la cigarette, du café au lait, du film comique. »
def p14():
    s = mur(JA, JO)+p('M-10 -10H1090V120L-10 620Z', JF, op=.45)
    s += g('translate(-250 24)', el(540, 116, 92, 92, CR)+f'<circle cx="540" cy="116" r="92" fill="none" stroke="{INK}" stroke-width="10"/>'+tr('M540 116V54M540 116L584 138', INK, 9)+''.join(tr(f'M{540+76*S(a):.0f} {116-76*C(a):.0f}L{540+66*S(a):.0f} {116-66*C(a):.0f}', INK, 6) for a in np.linspace(0, 2*math.pi, 13)[:-1]))
    def juge(x, y, k, loupe=0):
        q = p('M-230 640C-240 200 -170 130 -60 104H60C170 130 240 200 230 640Z', INK)+tr('M-206 300C-196 190 -150 146 -70 122M206 300C196 190 150 146 70 122', BL, 9)+tr('M-120 250L-140 640M120 250L140 640', COUT, 6)+p('M-34 96H34L64 330Q0 356 -64 330Z', CR)+tr('M-16 130L-30 330M0 130V336M16 130L30 330', SAB, 6)
        q += p('M-88 -70C-90 40 -60 116 0 116C60 116 90 40 88 -70Z', INK)+el(-92, -20, 16, 30, INK)+el(92, -20, 16, 30, INK)+p('M-108 -70L-96 -190H96L108 -70Q0 -40 -108 -70Z', INK)+p('M-107 -84Q0 -54 107 -84L105 -112Q0 -82 -105 -112Z', JA)+p('M-101 -152Q0 -124 101 -152L99 -172Q0 -146 -99 -172Z', JA)
        q += p('M-66 -6H-12A27 27 0 0 1 -66 -6ZM12 -6H66A27 27 0 0 1 12 -6Z', JA)+tr('M-12 -4Q0 -12 12 -4M-66 -4L-88 -16M66 -4L88 -16', JA, 5)+tr('M-22 66H22', COUT, 7)
        return g(f'translate({x} {y}) scale({k})', q)
    s += juge(196, 420, .86)+juge(884, 420, .86)+juge(540, 372, 1.04)
    # la loupe : tout leur sérieux est pour une tasse
    s += rect(-10, 742, 1100, 60, CR)+rect(-10, 796, 1100, 10, SAB)+rect(-10, 806, 1100, 330, BL)+''.join(rect(x, 836, 236, 268, BF)+rect(x+16, 852, 204, 236, BL) for x in (-60, 210, 480, 750, 1020))+rect(-10, 1130, 1100, 14, INK)
    s += rect(-10, 1144, 1100, 260, JF)+''.join(tr(f'M{540+(x-540)*.7:.0f} 1144L{540+(x-540)*1.3:.0f} 1400', BRUN, 5) for x in range(-600, 1800, 150))+p('M-10 1144H1090V1250H-10Z', INK, op=.5)
    def etiquette(x, y, n, a=0): return g(f'translate({x} {y}) rotate({a})', tr('M0 0Q-14 26 -4 48', INK, 4)+p('M-34 66L-4 46L28 66V128H-34Z', CR, INK, 5)+el(-4, 62, 5, 5, INK)+texte(-3, 116, n, 46, INK, 0, 'Anton'))
    s += cigarette(116, 728, 170, -4, 1.1)+fumee([(300, 712), (330, 650), (290, 590), (326, 520)], CR, 20)+etiquette(190, 748, 1, 4)
    s += el(540, 738, 128, 20, SAB)+el(540, 732, 128, 18, CR)+p('M464 640H616C614 700 588 730 540 730C492 730 466 700 464 640Z', CR)+p('M590 640H616C614 700 588 730 540 730C574 716 588 690 590 640Z', SAB)+tr('M614 656C660 650 660 704 598 702', CR, 15)+el(540, 640, 76, 15, CR)+el(540, 641, 64, 10, JF)+tr('M467 668Q540 690 613 668', BL, 9)+etiquette(540, 762, 2, -3)
    s += g('translate(872 716) rotate(6)', p('M-104 -46H104V-14A14 14 0 0 0 104 14V46H-104V14A14 14 0 0 0 -104 -14Z', CR, INK, 6)+tr('M56 -40V40', INK, 4)+texte(-24, 22, 'CINÉMA', 50, BL, 2, 'Anton'))+etiquette(880, 760, 3, -5)
    # l'arme, par terre, personne ne la regarde
    s += g('translate(560 1262) rotate(-8) scale(1.12)', el(4, 40, 150, 14, INK, op=.55)+p('M-140 -34H60Q78 -34 82 -16L112 44Q118 62 98 64L74 62L44 6H16Q10 34 -18 30Q-36 26 -34 4H-140Z', '#120e0f')+el(26, -14, 34, 26, INK)+tr('M4 -30H48M0 -14H52M4 2H48', COUT, 5)+tr('M-134 -26H-20', COUT, 5)+tr('M-20 6Q-16 22 0 20', COUT, 5)+rect(-138, -44, 14, 12, '#120e0f'))
    return s


# 15 · « Condamné à mort » : découper suivant le pointillé
def p15():
    s = mur(JA, JO)+p('M-10 -10H1090V180L-10 700Z', JF, op=.5)
    V = 'M-60 1400C-60 1040 20 900 220 830L380 780H700L860 830C1060 900 1140 1040 1140 1400Z'
    s += g('translate(26 22)', p(V, BRUN), .6)+p('M384 -10H706V560C706 700 740 780 760 830L540 1000L320 830C340 780 384 700 384 560Z', INK)+p('M300 -10H782C788 230 716 390 540 410C366 390 294 230 300 -10Z', INK)+tr('M330 110C360 290 430 372 540 382C652 372 722 290 750 110', COUT, 8)+tr('M452 480C458 600 480 740 530 880M634 480C628 590 612 680 576 790', COUT, 7)
    s += p(V, BL)+p('M-60 1400C-60 1040 20 900 220 830L300 806C170 900 120 1080 120 1400Z', BF)+p('M356 770L540 1040L724 770L540 1000Z', INK)+p('M388 742L540 1010L692 742C700 800 640 900 540 1010C440 900 380 800 388 742Z', INK)
    s += p('M372 716C330 760 312 800 310 850L430 1110L540 1012C450 930 396 830 372 716Z', CR)+p('M708 716C750 760 768 800 770 850L650 1110L540 1012C630 930 684 830 708 716Z', CR)+tr('M330 850L436 1080M750 850L644 1080', SAB, 7)+p('M540 1012L520 1032V1400H560V1032Z', BF)+el(540, 1130, 14, 14, CR)+el(540, 1290, 14, 14, CR)
    s += p('M902 1016L1110 1010V1180L930 1190Z', INK)
    # le pointillé et les ciseaux
    s += ''.join(tr(f'M{x} {590+18*S((x-384)/322*math.pi):.0f}L{x+30} {590+18*S((x-354)/322*math.pi):.0f}', CR, 13) for x in range(396, 700, 53))
    def lame(a, sg): return g(f'rotate({a})', p(f'M-20 0L-10 {-15*sg}L236 {-6*sg}Q252 {4*sg} 232 {10*sg}L-14 {17*sg}Z', CR if sg > 0 else '#ffffff', INK, 7)+tr(f'M10 {2*sg}L214 {3*sg}', SAB, 5)+tr(f'M-14 {2*sg}L-120 {34*sg}', INK, 32)+tr(f'M-14 {2*sg}L-120 {34*sg}', BL, 18)+el(-182, 58*sg, 66, 50, 'none', INK, 36)+el(-182, 58*sg, 66, 50, 'none', BL, 22))
    s += g('translate(262 596) scale(1.28)', lame(13, 1)+lame(-13, -1)+el(0, 0, 14, 14, JA, INK, 6))
    return s


# 16 · « la tendre indifférence du monde » : la nuit entre et le couvre
def p16():
    s = rect(-10, -10, 1100, 1400, '#191315')
    for j in range(8):
        for i in range(-1, 8): s += rect(i*160+(80 if j % 2 else 0)-20, j*126-20, 152, 118, '#211a1c')
    s += rect(-10, 988, 1100, 420, '#0f0c0d')+''.join(tr(f'M{540+(x-540)*.7:.0f} 988L{540+(x-540)*1.4:.0f} 1400', '#1d1719', 6) for x in range(-600, 1800, 190))
    F = 'M92 96H452V470H92Z'
    # la nuit : une étoffe qui passe entre les barreaux et retombe sur le lit
    N = 'M92 96H452V300C470 470 560 560 700 610C840 660 960 700 1012 800C1040 860 1040 960 1030 1150C980 1190 900 1136 800 1168C690 1200 600 1140 480 1172C420 1186 372 1170 356 1130C350 960 372 900 440 850C330 760 150 700 92 470Z'
    s += g('translate(20 26)', p(N, '#0a0708'), .8)
    pli = ''.join(tr(d, BF, w) for d, w in (('M200 90C210 420 420 660 620 760C780 830 880 900 900 1100', 34), ('M300 90C330 400 520 600 740 690C900 760 970 860 980 1090', 26), ('M120 420C190 640 420 740 520 860C580 940 600 1010 600 1110', 30), ('M430 90C430 340 560 500 700 570', 14)))
    r = random.Random(21); et = ''
    P = [(140+r.random()*280, 120+r.random()*320) for _ in range(20)]+[(mix(330, 980, u)+r.uniform(-70, 70), mix(520, 1010, u**.8)+r.uniform(-110, 90)) for u in np.linspace(0, 1, 64)]
    for i, (x, y) in enumerate(P):
        k = r.choice((3.5, 4.5, 6, 6, 9)); et += el(round(x), round(y), k, k, CR if i % 4 else JA) if i % 6 else p(poly([(x+(19 if a % 2 == 0 else 6)*S(a*math.pi/4), y-(19 if a % 2 == 0 else 6)*C(a*math.pi/4)) for a in range(8)]), CR if i % 12 else JA)
    s += p(N, BL)+clip(N, pli+el(350, 190, 58, 58, JA)+el(374, 176, 50, 50, BL)+et)
    # le lit
    s += rect(286, 1070, 780, 22, INK)+tr('M300 800V1230M1056 940V1230', COUT, 20)+tr('M300 1100H1056', COUT, 18)+el(300, 792, 17, 17, COUT)+el(1056, 932, 17, 17, COUT)
    s += souple([(310, 838), (380, 806), (470, 830), (480, 880), (420, 908), (320, 900)], CR)+tr('M336 880Q400 896 452 872', SAB, 7)
    s += p('M372 866C340 850 330 800 352 772C374 744 420 740 448 764L470 760L476 780L494 790L480 806C486 836 470 866 440 872Z', '#0a0708')+tr('M352 790C360 760 400 746 436 762', CIEL, 6)
    dr = 'M440 862C520 806 620 842 700 832C800 820 900 850 1030 930V1230H340V1000Q350 900 440 862Z'
    s += clip(N, clip(dr, rect(300, 780, 760, 480, BL)+pli+et)+tr('M440 862C520 806 620 842 700 832C800 820 900 850 1028 926', CIEL, 9))
    s += p('M74 78H470V96H92V470H74Z', CR)+p('M452 78H470V488H74V470H452Z', SAB)+''.join(tr(f'M{x} 96V470', '#0f0c0d', 17)+tr(f'M{x-5} 96V470', COUT, 4) for x in (164, 236, 308, 380))
    s += tr('M312 1100H1044', COUT, 18)+el(660, 1246, 420, 22, '#080606')
    return s


# 17 · « Ou pour ne pas avoir pleuré ? » : la salle du cinéma, à l'envers
def p17(): return foule(1)


PL = {k: v for k, v in list(globals().items()) if k[0] == 'p' and k[1:].isdigit()}
