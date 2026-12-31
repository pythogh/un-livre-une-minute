"""Deux nouvelles suites pour 7 à 10, et 13, 27, 28 refaits. Images fixes, à choisir (1er janvier 2027).
   E, « la terre coupée en deux » : le même creux de lumière, au même endroit. F, « les objets géants » : des gens minuscules sur un objet immense.
   python3 livres/12-zola-germinal/affiche/autres.py out/germinal-autres [noms]"""
import da11 as D11
from da11 import *
import retour as RT, suite as SU, images as IM
from chaud import chaud
NZ = D11.neige_da
def cap(s): return ardoise(s)
def pet(x, y, h, c=.29, coiffe='casquette', sens=1, bord=None, pose=1.): return ET.marcheur(x, y, h, c, coiffe, NUIT, bord or J[3], pose, 1.2, -1.2, sens)
def lampe_(x, y, e): return ''.join(el(round(x), round(y-34*e), round(r*e), round(r*e), c, op=o) for r, c, o in ((90, J[4], .22), (58, J[3], .32)))+DE.lampe(x, y-62*e, e, False)
# ============================================================ E · la terre coupée en deux
X0, X1, Y0, Y1 = 366, 714, 640, 850                                           # le creux : même place, même taille, de 7 à 9
def terre_e():
    m = 3.3; h, l = RT.halo, RT.lampe; RT.halo = lambda x, y, R, *k, **z: '' if tuple(R) == (96, 66, 38) else h(x, y, R, *k, **z); RT.lampe = lambda *k: ''; q = RT.p22(); RT.halo, RT.lampe = h, l; return g(f'translate({540-300*m:.0f} {Y1-1128*m:.0f}) scale({m})', q)
def e7():
    """La terre immense ; au fond, un seul creux éclairé, et eux deux."""
    r = random.Random(4); s = terre_e(); P = [(X0-70, Y1+4, 1), (X0-54, Y0+80), (X0-10, Y0+14), (450, Y0-14), (560, Y0-4), (650, Y0-18), (X1+20, Y0+26), (X1+58, Y0+100), (X1+66, Y1+4, 1)]
    s += S([(a+(a-540)*.10, b+(b-760)*.12-4, *c) for a, b, *c in P], NUIT)+clip(poly(lissage(P, 7)), p('M200 560H900V900H200Z', J[6])+halo(540, 716, (300, 220, 150, 84), (J[5], J[4], J[3], J[2]), 6, .86)+p(f'M200 {Y1-22}H900V900H200Z', J[5])+p(poly([(420, Y1-22), (660, Y1-22), (720, 900), (360, 900)]), J[3]))
    for x in (X0-14, X1+16): s += trait([(x, Y1), (x+3, Y0+10)], 15, 13, '#151b1e')+trait([(x+(6 if x < 540 else -6), Y1), (x+(9 if x < 540 else -3), Y0+14)], 3, 3, J[3])
    s += trait([(X0-40, Y0+6), (X1+42, Y0)], 15, 15, '#151b1e')
    a, (x0, y0) = NV.assis(430, Y1-4, 176, 1); b, (x1, y1) = NV.assis(652, Y1-4, 160, -1, elle=True); s += p(f'M392 {Y1-66}h64v62h-64Z', '#151b1e')+p(f'M626 {Y1-62}h64v58h-64Z', '#151b1e')+tr(f'M540 {Y0}V{Y0+26}', NUIT, 3)+lampe_(540, Y0+88, .82)
    s += cap(a+b+NV.demi_pain(x0-4, y0, 1.45, 1)+NV.demi_pain(x1+4, y1, 1.45, -1)); return chaud(s+nuit(540, 740))
def assise(x, y, h, co, sg, tete=16):
    e = h/62; q = dict(pan=(0, 0), hy=-56, m=0., cyc=.29, tete=tete); return g(f'translate({x+1.6*sg:.1f} {y+74*e-2:.1f}) scale({e*sg:.3f} {e:.3f})', ET.buste(co, J[1])(q))+g(f'translate({x} {y+74*e:.1f}) scale({e*sg:.3f} {e:.3f})', ET.buste(co, NUIT)(q))
def neige_e(y, c=(N[4], N[5], '#1f2c34', '#172229')): return SU.neige(y, list(c), 7)
def e8():
    """La maison de Catherine, ouverte comme la terre du 7 : une seule pièce éclairée, tous autour de la table. En haut, les lits ; autour, le coron éteint."""
    M.ton('jaune'); r = random.Random(8); s = M.ciel(r=0, bas=560)+DE.pays2(560, 11)+p('M-20 556H1100V1400H-20Z', N[5])
    for y, l, d in ((600, 74, 20), (660, 104, 50), (742, 150, 10)):
        x = -40-d
        while x < 1120: s += SU.masure(x, y, l, teinte('#1c272d', NUIT, (y-600)/160), r); x += l*1.12
    s += neige_e(800); f = lambda x: Y1+16
    for x, w in ((-150, 372), (858, 372)): s += SU.masure(x, 872, w, NUIT, r)
    H = [(X0-60, 872), (X0-60, 520), (540, 372), (X1+60, 520), (X1+60, 872)]; s += p(poly(H), NUIT)+mur_(X0-58, 520, X1+58, 870, lambda x, y: 7.6+r.uniform(-.4, .4), 5, 17, 40)
    s += p(poly([(X0-24, 604), (X0-24, 532), (540, 418), (X1+24, 532), (X1+24, 604)]), '#1b262c')                # le grenier : des lits, la nuit
    for x, w in ((404, 118), (556, 118)): s += S([(x, 602, 1), (x, 566), (x+20, 560), (x+w*.5, 568), (x+w, 562), (x+w+4, 602, 1)], N[4])+el(x+18, 562, 15, 8, N[2])+trait([(x-4, 604), (x-4, 546)], 5, 5, NUIT)
    s += p(f'M{X0} {Y0}H{X1}V{Y1}H{X0}Z', J[4])+clip(f'M{X0} {Y0}H{X1}V{Y1}H{X0}Z', halo(540, 716, (230, 160, 96), (J[3], J[2], J[1]), 6, .86)+tr(f'M540 {Y0}V{Y0+14}', NUIT, 3)+lampe_(540, Y0+70, .74)
        +''.join(assise(*q) for q in ((398, 776, 118, 'casquette', 1), (436, 792, 92, 'nu', 1), (470, 778, 112, 'fichu', 1), (504, 806, 70, 'nu', 1), (682, 776, 118, 'casquette', -1), (644, 792, 92, 'fichu', -1), (610, 780, 108, 'nu', -1), (576, 806, 70, 'nu', -1)))+p(f'M{X0+16} 806H{X1-16}V{Y1}H{X0+16}Z', '#151b1e')+p(f'M{X0+10} 800H{X1-10}V810H{X0+10}Z', J[1])+''.join(S([(x-12, 790, 1), (x-8, 800), (x+8, 800), (x+12, 790, 1)], NUIT, n=3) for x in (398, 436, 472, 608, 646, 684))+cap(NV.demi_pain(527, 799, 1.15, 1)))
    s += ''.join(trait([(a, b), (c, d)], 26, 26, NUIT) for (a, b), (c, d) in (((X0-10, Y0-12), (X1+10, Y0-12)), ((X0-12, Y0-10), (X0-12, Y1+14)), ((X1+12, Y0-10), (X1+12, Y1+14)), ((X0-20, Y1+12), (X1+20, Y1+12))))
    s += S([(X0-92, 540, 1), (X0-30, 486), (460, 402), (540, 348), (620, 400), (X1+34, 488), (X1+92, 540, 1), (X1+66, 536), (620, 436), (540, 392), (460, 436), (X0-66, 536)], N[2], n=5)+p('M640 450V352H688V480Z', NUIT)+S([(632, 354, 1), (650, 338), (690, 342), (696, 356, 1)], N[2], n=4)
    return s+S([(X0-110, 884, 1), (X0-40, 860), (480, 872), (600, 862), (X1+40, 874), (X1+120, 884, 1), (X1+80, 910), (X0-60, 912)], N[3])+nuit(540, 740)+NZ(90, 3)
def colonne(x, y0, y1, w): return p(f'M{x-w} {y0}H{x+w}V{y1}H{x-w}Z', '#1b262c')+trait([(x-w+3, y0), (x-w+3, y1)], 3, 3, N[4])+p(f'M{x-w*1.5} {y0-14}H{x+w*1.5}V{y0}H{x-w*1.5}Z', '#222d34')+p(f'M{x-w*1.5} {y1}H{x+w*1.5}V{y1+12}H{x-w*1.5}Z', '#222d34')
def e9():
    """La grande maison de la Compagnie : le même creux de lumière est leur salon. Ils comptent l'argent ; dehors, dans la neige, les mineurs attendent."""
    M.ton('jaune'); r = random.Random(9); s = M.ciel(r=0, bas=520)+DE.pays2(560, 6)+neige_e(860)
    s += p('M60 890V360H1020V890Z', NUIT)+mur_(62, 372, 1018, 886, lambda x, y: 8.0-max(0, 1.6-math.hypot(x-540, y-740)/170), 7, 24, 58)+p('M30 372L110 210H970L1050 372Z', '#131b20')+S([(20, 378, 1), (106, 204), (540, 194), (974, 204), (1060, 378, 1), (1010, 366), (940, 236), (540, 226), (140, 236), (70, 366)], N[2], n=5)
    for x in (230, 830): s += p(f'M{x} 210V96H{x+58}V210Z', NUIT)+S([(x-10, 98, 1), (x+8, 80), (x+50, 82), (x+68, 98, 1)], N[2], n=4)
    for y in (424, 660):
        for x in (110, 222, 780, 892) if y > 500 else (110, 222, 372, 494, 616, 780, 892): h = 150 if y > 500 else 118; s += p(f'M{x} {y}h78v{h}h-78Z', '#1f2b31')+tr(f'M{x+39} {y}v{h}M{x} {y+h*.4:.0f}h78', NUIT, 5)+p(f'M{x-8} {y+h}h94v9h-94Z', N[3])
    s += p(f'M{X0} {Y0}H{X1}V{Y1}H{X0}Z', J[3])+clip(f'M{X0} {Y0}H{X1}V{Y1}H{X0}Z', halo(540, 700, (230, 150), (J[2], J[1]), 6, .8)+tr(f'M540 {Y0}V{Y0+22}M488 {Y0+34}Q540 {Y0+62} 592 {Y0+34}', NUIT, 5)+''.join(tr(f'M{x} {Y0+36}v-10', J[0], 7)+el(x, Y0+18, 4, 7, J[0]) for x in (490, 515, 540, 565, 590))
        +''.join(assise(x, y, h, 'nu', sg, 12)+S([(x-24+3*sg, y-h*1.0, 1), (x-15+3*sg, y-h*1.04), (x-15+3*sg, y-h*1.42, 1), (x+15+3*sg, y-h*1.42, 1), (x+15+3*sg, y-h*1.04), (x+24+3*sg, y-h*1.0, 1)], NUIT, n=3) for x, y, h, sg in ((414, 770, 82, 1), (666, 770, 82, -1), (478, 780, 70, 1)))
        +p(f'M{X0} 802H{X1}V{Y1}H{X0}Z', '#151b1e')+p(f'M{X0} 796H{X1}V806H{X0}Z', J[1])+''.join(el(x, 795-i*7, 13, 4, J[5])+el(x, 793-i*7, 13, 4, J[1]) for x, n in ((524, 9), (554, 11), (584, 7), (614, 3)) for i in range(n)))
    s += p(f'M{X0-16} {Y0-16}H{X1+16}V{Y1+12}H{X0-16}ZM{X0} {Y0}V{Y1}H{X1}V{Y0}Z', '#222d34').replace('fill=', 'fill-rule="evenodd" fill=', 1)+''.join(tr(f'M{x} {Y0}V{Y1}', '#222d34', 6) for x in (482, 598))+colonne(340, 612, 868, 13)+colonne(740, 612, 868, 13)+p('M300 598L540 540L780 598Z', '#1b262c')+trait([(296, 598), (540, 538)], 7, 7, N[2])+trait([(540, 538), (784, 598)], 7, 7, N[2])
    for i in range(4): s += p(f'M{320-i*22} {870+i*14}H{760+i*22}V{886+i*14}H{320-i*22}Z', teinte(N[3], N[5], i/4))
    s += p(poly([(X0, 926), (X1, 926), (930, 1400), (150, 1400)]), J[3], op=.22)+p(poly([(430, 926), (650, 926), (760, 1400), (320, 1400)]), J[2], op=.16)
    return s+foule_d(1006, 250, 12)+nuit(540, 740)+NZ(110, 6)
def foule_d(y0, hmax, g_, n=6, clair=3.2):
    r = random.Random(g_); s = ''
    for k in range(n):
        u = k/(n-1); h = mix(110, hmax, u**1.1); y = y0+u**1.15*430; x = -30+r.uniform(0, 30)
        while x < 1120: d = abs(x-540)/330; s += NV.dos(round(x, 1), round(y, 1), h*r.uniform(.93, 1.06), .29, r.choice(('casquette', 'casquette', 'cuir', 'nu', 'fichu')), NUIT, lum(clair+d+u*1.2), 0., dx=1.6+u); x += h*r.uniform(.40, .54)
    return s
def e10():
    """La mine, coupée en deux, est vide. Ils sont tous en haut, dans la neige."""
    w = RT.marcheur; RT.marcheur = lambda *a: Point(-900, -900).buffer(1); s = RT.p22(); RT.marcheur = w; r = random.Random(5); y0 = 372; L = []
    for k in range(4):
        x = 10+r.uniform(0, 14)
        while x < 1080: L.append((x, y0+k*13-6, r.uniform(52, 62)+k*5)); x += r.uniform(19, 27)
    q = ''
    for x, y, h in sorted(L, key=lambda v: v[1]): q += NV.dos(round(x, 1), y+6, h, .29, r.choice(('casquette', 'cuir', 'nu', 'fichu')), NUIT, J[3], 0., dx=1.)+(lampe_(x+12, y+4, .20) if r.random() < .30 else '')
    return s+q+NZ(26, 4)
# ============================================================ F · les objets géants
def sol_f(y=900): return neige_e(y)
def nuit_f(b=900, g_=11): M.ton('jaune'); return M.ciel(r=0, bas=b-130)+halo(540, b, (640, 470, 310, 180), ('#1d2829', '#28312a', '#3a402c', '#5b5c33'), 5, .50)+DE.pays2(b, g_)
def f7():
    """Le pain rompu, grand comme une colline ; lui d'un côté, elle de l'autre. La lumière passe par la cassure."""
    s = NV.fond(NO)+NV.charbon_d(0, .9)+p(poly([(470, -20), (610, -20), (760, 1400), (320, 1400)]), JA_, op=.10)
    s += g('rotate(-5 300 860)', NV.pain_d(452, 846, 2.05, -1))+g('rotate(5 780 860)', NV.pain_d(628, 846, 2.05, 1))+NV.charbon_d(1030, .8, 5, 160)
    s += ET.marcheur(330, 616, 232, .29, 'casquette', NO, CRE, 1., 2.4, -2)+ET.marcheur(744, 616, 208, .29, 'fichu', NO, CRE, 1., 2.4, -2, -1)
    return s+O6.pendue(540, 520, 1.9, -10, 1., .4)+bords()
def f8():
    """Un bol immense et vide ; la famille, assise au bord, regarde au fond."""
    s = nuit_f(880)+sol_f(880); X, Y, R, h = 540, 760, 390, 84
    s += el(X, 1092, 330, 40, NUIT, op=.6)+S([(X-R, Y, 1), (X-R+24, Y+120), (X-220, Y+262), (X-140, Y+318, 1), (X+140, Y+318, 1), (X+220, Y+262), (X+R-24, Y+120), (X+R, Y, 1)], '#1b262c')+S([(X-R, Y, 1), (X-R+24, Y+120), (X-220, Y+262), (X-140, Y+318, 1), (X-84, Y+318, 1), (X-170, Y+240), (X-R+90, Y+110), (X-R+70, Y+30, 1)], N[4])
    for k, c in ((.42, N[3]), (.50, N[3])): s += trait([(X+R*(1-.16*k)*math.sin(a), Y+k*220+h*.9*math.cos(a)) for a in [i/30*2.6-1.3 for i in range(31)]], 6, 6, c, .55)
    s += el(X, Y, R, h, N[2])+el(X, Y+3, R-18, h-9, '#0f1519')+clip(rond_e(X, Y+3, R-18, h-9), el(X, Y+46, 230, 40, J[7])+el(X, Y+52, 120, 20, J[6]))
    r = random.Random(6)
    for i, a in enumerate([math.radians(v) for v in (196, 212, 229, 247, 264, 281, 298, 314, 330, 345)]): x, y = X+(R-9)*math.cos(a), Y+(h-4)*math.sin(a); hh = (150, 104, 160, 84, 142, 152, 92, 118, 164, 136)[i]; s += pet(round(x), round(y+3), hh, .29, ('casquette', 'nu', 'fichu', 'nu', 'casquette', 'fichu', 'nu', 'nu', 'casquette', 'cuir')[i], 1 if x < X else -1, J[1])
    return s+tr('M540 -10V300', NUIT, 5)+lanterne_da(540, 424, 2.1)+p(poly([(500, 430), (580, 430), (760, Y), (320, Y)]), J[2], op=.12)+nuit(540, 700)+NZ(70, 9)
def rond_e(x, y, a, b): return f'M{x-a} {y}a{a} {b} 0 1 0 {2*a} 0a{a} {b} 0 1 0 {-2*a} 0Z'
def f9():
    """Le chapeau de la Compagnie, renversé au-dessus d'eux : il n'en tombe presque plus rien."""
    s = nuit_f(900)+sol_f(900); r = random.Random(3); G = lambda q: g('translate(540 250) rotate(24)', q)
    s += G(S([(-150, -330, 1), (-158, -120), (-134, 60, 1), (134, 60, 1), (158, -120), (150, -330, 1)], NUIT)+p('M-137 -4H137V44H-137Z', '#222d34')+S([(-150, -330, 1), (-158, -120), (-134, 60, 1), (-104, 60, 1), (-122, -120), (-118, -330, 1)], N[4])+el(0, 66, 262, 44, NUIT)+el(0, 72, 250, 36, N[4])+el(0, 72, 134, 22, '#0b0f12'))
    P = [(500, 348), (512, 398), (490, 452), (508, 520), (496, 604), (510, 700), (498, 812)]
    for i, (x, y) in enumerate(P): a = r.uniform(-50, 50); s += g(f'translate({x} {y}) rotate({a:.0f})', el(0, 4, 21, 9+i % 3*4, J[5])+el(0, 0, 21, 9+i % 3*4, J[2])+el(0, 0, 14, (9+i % 3*4)*.62, 'none', J[4], 2.4))
    s += halo(500, 910, (150, 100, 56), (J[7], J[6], J[5]), 4, .30)+''.join(el(x, y, 20, 7, J[5])+el(x, y-3, 20, 7, J[2]) for x, y in ((470, 912), (508, 920), (540, 908), (500, 906)))
    return s+foule_d(986, 260, 21)+nuit(520, 700)+NZ(70, 12)
def f10():
    """Une pioche immense, plantée dans la neige : posée. Personne ne la reprend ; ils sont tous là, autour, les bras ballants."""
    s = nuit_f(900)+sol_f(900); M_, F = NV.pio3(); k = 5.6; f = lambda q: translate(rotate(scale(q, k, k, origin=(0, 0)), 7, origin=(0, 0)), 500, 1010); A_, B_ = f(M_), f(F); U = unary_union([A_, B_])
    s += G_(translate(U, 7, -5), J[3])+G_(U, NUIT)+S([(372, 1012, 1), (440, 962), (520, 946), (596, 970), (660, 1012, 1)], N[3])+S([(440, 966), (520, 948), (590, 970), (520, 966)], N[1])
    return s+foule_d(1010, 270, 33)+nuit(540, 700)+NZ(110, 8)
# ============================================================ 13, 27, 28
def n13():
    """Même forêt, même foule. Il est debout sur une souche, de dos, les mains dans les poches ; plus de branche, plus de bras levé."""
    src = inspect.getsource(JA.p13b); a = src.index("    # le tronc couché"); b = src.index("    for x, w, gr in ((2, 150, 3)"); d = {}
    exec(src[:a].replace('def p13b(', 'def q13(')+"    s += '<!--§-->'\n"+src[b:], JA.__dict__, d); u, v = d['q13']().split('<!--§-->'); X, Y = 536, 1066
    s = p(poly([(X-52, Y+20), (X+52, Y+20), (X+92, 1400), (X-92, 1400)]), NUIT, op=.42)
    s += S([(X-86, Y+56, 1), (X-66, Y+30), (X-58, Y-26), (X+58, Y-26), (X+64, Y+28), (X+92, Y+58, 1), (X+40, Y+50), (X, Y+60), (X-44, Y+50)], NUIT)+el(X, Y-26, 59, 15, J[7])+el(X, Y-27, 47, 11, J[5])+el(X, Y-27, 30, 7, J[6])+el(X, Y-27, 14, 3.4, J[5])
    return u+s+(lambda O: G_(translate(O, 2.6, -2), J[2])+G_(O, NUIT))(place(JA.orateur((13, 7), (-13, -7)), X, Y-20, 2.12))+v
def camarade():
    H = unary_union([IM.feutre(), box(-6, 4, 6, 18), forme([(-7, 10), (-17, 15), (-26, 24), (-31, 44), (-34, 90), (-38, 170, 1), (40, 170, 1), (36, 90), (32, 44), (27, 24), (18, 15), (7, 10)])]); k = 7.6; return translate(rotate(scale(H, k*1.10, k, origin=(0, 0)), -13, origin=(0, 0)), 752, 756)
def feu(x, y, e): return S([(x-15*e, y, 1), (x-21*e, y-22*e), (x-8*e, y-52*e), (x-2*e, y-88*e, 1), (x+13*e, y-50*e), (x+20*e, y-20*e), (x+13*e, y, 1)], J[2])+S([(x-8*e, y, 1), (x-11*e, y-16*e), (x-3*e, y-36*e), (x, y-56*e, 1), (x+7*e, y-32*e), (x+10*e, y-14*e), (x+7*e, y, 1)], J[0])
def allumette(x, y, h, a=0., brule=.0, w=13): return g(f'translate({x} {y}) rotate({a})', trait([(0, 0), (0, -h)], w, w*.86, J[4])+trait([(-w*.28, 0), (-w*.24, -h)], w*.26, w*.24, J[1])+(trait([(0, -h*(1-brule)), (0, -h)], w*.92, w*.6, NUIT) if brule else '')+el(0, round(-h-3), w*.72, w*1.0, NUIT))
def n27():
    """L'ombre du 26 est restée au même endroit : c'est lui. La nuit s'est fermée, il craque une allumette. On ne voit que son chapeau, au bord de la flamme."""
    M.ton('jaune'); s = fond('#0b0f12'); O = camarade(); X, Y = 560, 706
    s += halo(X, Y-40, (560, 430, 318, 222, 142, 84), ('#10171b', '#172025', '#232c2a', '#3a402c', '#64653a', J[4]), 3, 1.0)
    r = random.Random(27)
    s += O and G_(O, NUIT)+lisere(O, -9, 2, J[2])+lisere(O, -4, 1, J[0])
    s += allumette(X-40, Y+120, 116, 17, .12, 12)+feu(X-2, Y+6, 1.05)
    s += S([(640, 640, 1), (610, 560), (650, 480), (600, 390), (640, 290), (590, 180), (640, 60), (610, -30, 1), (660, -30, 1), (676, 80), (628, 190), (676, 300), (640, 390), (684, 486), (640, 566), (656, 640, 1)], '#39464c', .55)
    return s+nuit(560, 660)+NZ(60, 27)
def n28():
    """Un monde brûlé : des allumettes noires, plantées dans la neige comme des cheminées. Sur l'une d'elles, deux feuilles repoussent."""
    M.ton('jaune'); r = random.Random(28); s = M.ciel(r=0, bas=800)+halo(540, 900, (560, 410, 280, 170), ('#1d2829', '#28312a', '#3a402c', '#5b5c33'), 5, .62)+neige_e(880); L = []
    for k in range(5):
        u = k/4; y = 880+u*u*350; h = 120+330*u; x = -30+r.uniform(0, 60)
        while x < 1120:
            if abs(x-540) > 96+90*u: L.append((y+r.uniform(-8, 8), x, h*r.uniform(.72, 1.16), r.uniform(-9, 9), u))
            x += (62+92*u)*r.uniform(.8, 1.3)
    noire = lambda x, y, h, a, u: S([(x-20-20*u, y+5, 1), (x-6, y-7-6*u), (x+8, y-6-6*u), (x+22+20*u, y+5, 1)], N[3])+g(f'translate({x:.0f} {y:.0f}) rotate({a:.1f})', trait([(0, 0), (0, -h)], 8+14*u, 6+10*u, teinte('#1c272d', NUIT, u))+trait([(-2-4*u, -4), (-2-3*u, -h*.8)], 1.6+1.6*u, 1.4, N[4])+el(0, round(-h), round(6+9*u), round(9+12*u), teinte('#1c272d', NUIT, u)))+(S([(x+math.sin(math.radians(a))*h, y-h-14, 1), (x-8, y-h-50), (x+14, y-h-96), (x-4, y-h-150), (x+16, y-h-210, 1), (x+6, y-h-150), (x+24, y-h-96), (x+4, y-h-50)], N[4], .5) if u in (.25, .75) and int(x) % 3 == 0 else '')
    for y, x, h, a, u in sorted(L): s += noire(x, y, h, a, u)
    X, Y, h = 540, 1120, 430; s += halo(X, Y-h-30, (230, 160, 100), (J[7], J[6], J[5]), 8, 1.0).replace('XX', '')+S([(X-56, Y+8, 1), (X-16, Y-14), (X+18, Y-12), (X+58, Y+8, 1)], N[2])+trait([(X, Y), (X+3, Y-h)], 25, 19, NUIT)+trait([(X-7, Y-10), (X-5, Y-h*.9)], 4, 3, J[4])+el(X+3, Y-h-4, 17, 25, NUIT)
    T_ = courbe([(X+4, Y-h-22), (X+2, Y-h-60), (X+8, Y-h-98)], 6); s += trait(T_, 7, 5, J[3])
    for sg, l, a in ((-1, 118, 30), (1, 134, 40)): F_ = [(X+8, Y-h-94, 1), (X+8+sg*l*.36, Y-h-94-a*1.4), (X+8+sg*l*.78, Y-h-94-a*1.5), (X+8+sg*l, Y-h-94-a*1.1, 1), (X+8+sg*l*.72, Y-h-94-a*.22), (X+8+sg*l*.30, Y-h-94+4)]; s += S(F_, J[2])+S([F_[0], (X+8+sg*l*.40, Y-h-94-a*.74), F_[3], F_[4], F_[5]], J[3])+trait([(X+8, Y-h-94), (X+8+sg*l*.5, Y-h-94-a*.72), (X+8+sg*l*.9, Y-h-94-a*1.02)], 3, 1.4, J[5])
    return s+nuit(540, 720)+NZ(70, 2)
def feuille(o):
    from PIL import ImageDraw, ImageFont
    F = lambda n, b='': ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{b}.ttf', n); w, h = 430, 541; V = {7: 'lui donne la moitié de sa tartine.', 8: 'Pourtant, chez elle aussi, on a faim.', 9: 'Alors, quand la Compagnie baisse les salaires,', 10: 'les mineurs se mettent en grève.'}
    def page(nom, L, titre):
        c = len(L[0][1]); im = Image.new('RGB', (c*(w+18)+18, len(L)*(h+118)+64), '#f4efe4'); d = ImageDraw.Draw(im); d.text((18, 16), titre, '#111', F(26, '-Bold'))
        for j, (t, R_) in enumerate(L):
            y = 62+j*(h+118); d.text((18, y), t, '#5d6a2c', F(19, '-Bold'))
            for i, (n, v, ra) in enumerate(R_): x = 18+i*(w+18); im.paste(Image.open(o/f'{n}.jpg').resize((w, h), Image.LANCZOS), (x, y+30)); k = re.sub(r'\D', '', n); d.text((x, y+h+36), k, '#111', F(22, '-Bold')); d.text((x+36, y+h+40), v, '#222', F(15)); d.text((x, y+h+66), ra, '#5d6a2c', F(13, '-Bold'))
        im.save(o/nom, quality=93)
    page('germinal-7-a-10-deux-idees.jpg', [('E · LA TERRE COUPÉE EN DEUX', [('7E', V[7], '→ le creux de lumière reste, la terre devient la maison'), ('8E', V[8], '→ la petite pièce devient le salon des patrons'), ('9E', V[9], '→ la lumière se ferme ; la mine, vide, dessous'), ('10E', V[10], '')]), ('F · LES OBJETS GÉANTS', [('7F', V[7], '→ la lampe reste, le pain devient un bol vide'), ('8F', V[8], '→ le bol se retourne : c’est un chapeau'), ('9F', V[9], '→ la foule reste, la pioche est plantée'), ('10F', V[10], '')])], 'GERMINAL · 7 à 10, deux nouvelles idées')
    page('germinal-13-27-28.jpg', [('', [('13', '« Notre tour est venu. »', 'une souche, il est de dos, sans bras levé'), ('27', 'Sans dire pourquoi. C’est un anarchiste.', 'l’ombre du 26 reste en place, il craque une allumette'), ('28', 'Il veut détruire ce monde, pour qu’il en repousse…', 'la même allumette, brûlée : deux feuilles y poussent')])], 'GERMINAL · 13, 27 et 28 refaits')
NOMS = {'7E': e7, '8E': e8, '9E': e9, '10E': e10, '7F': f7, '8F': f8, '9F': f9, '10F': f10, '13': n13, '27': n27, '28': n28}
if __name__ == '__main__':
    import cv2, traceback; from affiche import image
    o = Path(sys.argv[1]); o.mkdir(parents=True, exist_ok=True)
    for n in sys.argv[2:] or NOMS:
        try: jaune(); cv2.imwrite(str(o/f'{n}.jpg'), cv2.cvtColor(image(NOMS[n]()), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 95])
        except Exception: traceback.print_exc(limit=-2)
    if not sys.argv[2:]: feuille(o)
