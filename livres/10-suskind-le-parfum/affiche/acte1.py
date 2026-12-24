"""Livre 10, plans 1 à 8 : la place, le carrosse, le bourreau, « on l'aime », Paris, l'étal, le cloître, le nez."""
from plat import *
from base import _al
from affiche import _f

DX, DY, DR = 540, 500, 300                                                   # le disque, le même du plan 1 au plan 5


# ------------------------------------------------------------ le bourreau, sa croix, son échafaud
def bras_a(q, a, b):
    """Les deux bras, en degrés depuis la verticale basse : a au bras, b à l'avant-bras (gauche, droite)."""
    for i, sg in enumerate((-1, 1)):
        r, k = math.radians(sg*a[i]), math.radians(sg*b[i]); E = (sg*15, -103); C_ = (E[0]+24*S(r), E[1]+24*C(r)); M = (C_[0]+21*S(k), C_[1]+21*C(k))
        q['bras'][i].update(epaule=E, coude=C_, poignet=M, main=(M[0]+7*S(k), M[1]+7*C(k)), angles=(r, k))
def tricorne(x, y, k, c, lum, r=0):
    """Le même tricorne que dans la foule, avec son galon et sa cocarde. (0, 0) : le bord."""
    return mets(x, y, k*.74, dep(0, 31, p(TETES3[0].split('ZM')[0]+'Z', c)+p(LUM3[0], lum)+el(-20, -36, 3.6, 3.6, CV)), r)
XB, LB = 742, 372                                                                # le bourreau, à droite de la croix ; la longueur de sa barre
def bourreau(x, y, h, a, b, t):
    """Cagoule de cuir, ronde, qui tombe sur les épaules, deux fentes pour les yeux, bras nus, tablier. Renvoie (svg, mains)."""
    e = h/138; M = {}; peau = '#8f3a2f'; pl = '#c4705c'
    def cost(q):
        bras_a(q, a, b); M['m'] = [u['main'] for u in q['bras']]; s = MA.manches(q, peau)
        for u in q['bras']: (ex, ey), (cx, cy), (px, py) = u['epaule'], u['coude'], u['poignet']; s += tr(f'M{mix(ex, cx, .25)-1.6:.1f} {mix(ey, cy, .25):.1f}L{mix(ex, cx, .8)-1.6:.1f} {mix(ey, cy, .8):.1f}', pl, 1.6)+tr(f'M{mix(cx, px, .62):.1f} {mix(cy, py, .62):.1f}L{px:.1f} {py:.1f}', NN, 9)      # les bracelets de cuir
        s += p(forme([(-7, -113), (-18, -108), (-24, -99, 1), (-19, -84), (-19, -62), (-21, -34, 1), (21, -34, 1), (19, -62), (19, -84), (24, -99, 1), (18, -108), (7, -113)]), NN)
        s += p(forme([(-11, -95, 1), (11, -95, 1), (15, -30, 1), (-15, -30, 1)]), BOR)+pg((-11, -95), (-14, -109), (-10, -110), (-6, -95), c=BOR)+pg((11, -95), (14, -109), (10, -110), (6, -95), c=BOR)+R(-20, -71, 40, 6, '#7a2326')+R(-4, -72, 8, 8, PEAU)+pg((-15, -30), (-9, -30), (-8, -84), (-11, -84), c='#7a2326')
        s += p(forme([(-20, -103, 1), (-15, -112), (-11.5, -122), (-10.5, -134), (-5, -140.5), (5, -140.5), (10.5, -134), (11.5, -122), (15, -112), (20, -103, 1), (0, -97)]), NN)+pg((-7.4, -126), (-1.8, -123.6), (-2.2, -121.6), (-7.4, -123.2), c=IVO)+pg((7.4, -126), (1.8, -123.6), (2.2, -121.6), (7.4, -123.2), c=IVO)+p('M-10.5 -134Q-7 -141 0 -141Q-6 -134 -6.5 -127Q-8 -118 -13 -109L-15 -112L-11.5 -122Z', '#3a0f14')+p('M-1 -140L1 -140L.8 -128L-.8 -128Z', '#3a0f14')
        return s
    s = MA.figure(MA.JOINT, cost, NN, 1.3, pose=1, face=1); return g(f'translate({x:.1f} {y:.1f}) scale({e:.4f})', s), [(x+mx*e, y+my*e) for mx, my in M['m']]
def barre(x, y, r):
    """La barre de fer, debout sur son pied (x, y) ; r : elle bascule."""
    return g(f'translate({x:.1f} {y:.1f}) rotate({r:.2f})', R(-8, -LB, 16, LB, NN)+R(-8, -LB, 5, LB, RD)+el(0, -LB, 15, 12, NN)+el(-4, -LB-3, 5, 4, RD)+R(-10, -LB*.42, 20, 7, NN))
def brasero(x, y, t):
    s = lueur(x, y-120, 150, .7)+''.join(tr(f'M{x+a} {y-86}L{x+b} {y}', NUI, 9) for a, b in ((-30, -46), (30, 46), (0, 0)))+p(f'M{x-52} {y-112}H{x+52}L{x+34} {y-72}H{x-34}Z', NUI)+R(x-56, y-118, 112, 9, NUI)
    return s+''.join(p(forme([(x+dx-13, y-116), (x+dx-15, y-134), (x+dx+4*S(t*9+dx), y-h+6*S(t*11+dx), 1), (x+dx+15, y-134), (x+dx+13, y-116)]), c) for dx, h, c in ((-26, 158, '#c86a58'), (22, 168, '#c86a58'), (0, 186, PEAU), (-9, 150, IVO)))
def echafaud(t, y=905):
    s = ''.join(R(DX+sg*x-13, y+30, 26, 420, NUI) for sg in (-1, 1) for x in (110, 310))+sym(pg((DX-310, y+60), (DX-298, y+44), (DX-120, y+330), (DX-136, y+338), c=NUI))
    s += R(DX-380, y, 760, 34, NUI)+R(DX-380, y, 760, 6, PEAU)+''.join(R(DX-350+i*70, y+6, 3, 28, BOR) for i in range(11))+R(DX-380, y+34, 760, 5, BOR)
    return s+brasero(DX-212, y, t)
def croix(y=905):
    """La croix de Saint-André, seule au milieu, avec ses cordes."""
    s = ''.join(pg((DX-sg*182, y-430), (DX-sg*150, y-448), (DX+sg*182, y-16), (DX+sg*150, y+2), c='#4a1016')+pg((DX-sg*182, y-430), (DX-sg*175, y-434), (DX+sg*157, y-2), (DX+sg*150, y+2), c='#8a3230') for sg in (-1, 1))
    s += ''.join(g(f'translate({DX+a*sg} {y-b}) rotate({-sg*c})', ''.join(R(-22, -11+i*7, 44, 5, PEAU) for i in range(3))+tr('M18 8Q30 24 20 44', PEAU, 4)) for sg in (-1, 1) for a, b, c in ((128, 372, 38), (128, 80, -38)))
    return s+el(DX, y-224, 19, 19, '#8a3230')+''.join(el(DX+dx, y-224+dy, 3.4, 3.4, NN) for dx, dy in ((-8, 0), (8, 0), (0, -8), (0, 8)))
def monte(t, y):
    """Le condamné monte l'escalier de l'échafaud, de dos, tout petit devant le soleil ; en haut, il s'arrête."""
    s = ''.join(pg((DX-62-j*3, y+34+j*38), (DX+62+j*3, y+34+j*38), (DX+65+j*3, y+46+j*38), (DX-65-j*3, y+46+j*38), c=NUI)+R(DX-62-j*3, y+34+j*38, 124+6*j, 4, '#c4705c') for j in range(9))+pg((DX-66, y+30), (DX-54, y+30), (DX-84, y+400), (DX-100, y+400), c=NUI)+pg((DX+66, y+30), (DX+54, y+30), (DX+84, y+400), (DX+100, y+400), c=NUI)
    d = MA.distance(t, .9, 3.05, 330, .2, .5); H_ = 326; m = 1-rampe(2.75, 3.05, t)
    return s+pas_dos(DX, y+2+330-d, H_, MA.JOINT+d/118, m, t, lum='#c4705c', dl=2.4)
def supplice(t, y=905):
    """La croix au milieu, le bourreau à côté. Il ouvre la main, la barre tombe ; puis il lève les bras avec les autres."""
    q = rampe(5.42, 5.7, t); l = rampe(6.4, 6.95, t); u = max(0, t-5.5); r = -90*min(1, (u/.42)**2.2)+(abs(amorti(t-5.92, 7, 8, 20)) if t > 5.92 else 0)
    A_, B_ = (mix(52, 150+6*S(6*t), l), mix(mix(40, 24, q), 152+6*S(6*t+1), l)), (mix(-34, 176+8*S(6*t+.6), l), mix(mix(104, 14, q), 178+8*S(6*t+1.6), l))
    b, m = bourreau(XB, y, 420, A_, B_, t); xb = XB+176*0+ 0; bx = 742+58*420/138
    return croix(y)+echafaud(t, y)+parfum_place(t)+b+monte(t, y)+(barre(bx, y-2, r))+(el(m[1][0], m[1][1], 15, 13, '#8f3a2f') if t < 5.5 else '')
VILLE = [(70, 210, 250, 1), (262, 170, 180, 2), (-120, 220, 330, 3), (-330, 220, 270, 4), (-545, 230, 350, 5)]
@lru_cache(8)
def _ville(c, toit, fen, fond_, L=1.):
    """Grasse en trois épaisseurs : la colline et ses maisons, une deuxième rangée de toits, un clocher, puis les façades de la place où l'on s'est mis aux fenêtres."""
    y = 905; loin, mil = teinte(c, fond_, .62), teinte(c, fond_, .34); f2 = teinte(fen, fond_, .45); s = p('M-900 905V600Q-500 500 20 600T360 730Q540 800 720 730T1060 600Q1580 500 1980 600V905Z', loin); r = random.Random(12)
    for i in range(46):                                                        # sur la colline, les maisons serrées
        x = -720+i*56+r.uniform(-12, 12); d = abs(x-540)
        if d < 200: continue
        b = 905-min(300, (d-150)*.55)-r.uniform(0, 30); w, h = r.uniform(48, 74), r.uniform(48, 84); q = teinte(loin, c, r.uniform(.05, .30)); s += R(x-w/2, b-h, w, 905-b+h, q)+pg((x-w/2-5, b-h), (x-w/2+10, b-h-16), (x+w/2-10, b-h-16), (x+w/2+5, b-h), c=teinte(toit, loin, .45))+''.join(R(x-w*.28+k*w*.26, b-h+14+j*24, 7, 12, f2) for k in range(3) for j in range(2))
    X = 172; s += R(X-34, 470, 68, 435, mil)+R(X-34, 470, 16, 435, teinte(mil, PEAU, .14))+pg((X-42, 472), (X, 372), (X+42, 472), c=toit)+R(X-2, 340, 4, 36, toit)+R(X-9, 350, 18, 4, toit)+p(f'M{X-14} 560V512A14 14 0 0 1 {X+14} 512V560Z', fen)+el(X, 548, 9, 8, toit)+R(X-40, 576, 80, 7, toit)+el(X, 616, 15, 15, fond_)+tr(f'M{X} 616V606M{X} 616L{X+7} 619', toit, 2.4)      # le clocher
    s += maison(944, 905, 150, 372, mil, toit, fen, 14)+maison(352, 905, 110, 236, mil, toit, fen, 11)+maison(730, 905, 112, 214, mil, toit, fen, 15)+maison(-20, 905, 150, 420, mil, toit, fen, 12)+maison(1110, 905, 150, 430, mil, toit, fen, 13)
    s += sym(''.join(maison(x, y, w, h, c, toit, fen, i, ((0, 0),) if i == 2 else ((1, 1),), ca=teinte(NN, teinte(IVO, c, .45), L)) for x, w, h, i in VILLE))
    for x, yy, w, co in ((70, 762, 120, teinte(NN, CA, L)), (262, 812, 96, teinte(NN, PEAU, L)), (818, 812, 96, teinte(NN, CA, L)), (1010, 762, 120, teinte(NN, PEAU, L))):      # les balcons : une étoffe pendue, des gens venus voir
        s += ''.join(el(x-w*.34+k*w*.23, yy-24-3*(k % 2), 8, 9.5, NUI)+p(f'M{x-w*.34+k*w*.23-13:.1f} {yy}Q{x-w*.34+k*w*.23:.1f} {yy-28} {x-w*.34+k*w*.23+13:.1f} {yy}Z', NUI) for k in range(4))
        s += R(x-w/2, yy-4, w, 5, toit)+''.join(R(x-w/2+k*w/11, yy, 2, 20, toit) for k in range(12))+R(x-w/2, yy+19, w, 6, toit)+p(f'M{x-w*.26} {yy-2}H{x+w*.26}V{yy+34}Q{x+w*.13} {yy+42} {x} {yy+34}T{x-w*.26} {yy+34}Z', teinte(co, c, .25))+R(x-w*.26, yy+22, w*.52, 4, teinte(co, NN, .3))
    s += tr('M176 742Q220 776 262 700', toit, 2)+''.join(pg((186+k*17, 750+13*S(k*.8)), (198+k*17, 750+13*S(k*.8+.7)), (192+k*17, 770+13*S(k*.8)), c=teinte(NN, (PEAU, CA, CREME)[k % 3], L)) for k in range(4))      # des fanions
    for sg in (-1, 1):                                                         # au pied des façades : auvents, tonneaux, une lanterne
        X = 540+sg*370; s += pg((X-52, 846), (X+52, 846), (X+62, 868), (X-62, 868), c=toit)+''.join(R(X-60+k*24, 868, 12, 6, teinte(NN, teinte(CA, c, .2), L)) for k in range(5))+p(f'M{X+sg*82-15} 905Q{X+sg*82-20} 884 {X+sg*82-15} 864H{X+sg*82+15}Q{X+sg*82+20} 884 {X+sg*82+15} 905Z', toit)+R(X+sg*82-18, 874, 36, 3, c)
    return s
def ville(y, c, toit, fen, lum=(), fond_=BRI, L=1.): return _ville(c, toit, fen, fond_, round(L, 2))
def cheminee(x):
    """Une souche de cheminée assise sur la pente : son pied est coupé comme le toit, un solin le borde ; briques, couronne, trois mitres."""
    p_ = lambda X: 850+(X+60)*.713; w = 92; a, b = p_(x)+44, p_(x+w)+44; s = pg((x, 792), (x+w, 792), (x+w, b), (x, a), c='#22090d')+pg((x+w-20, 792), (x+w, 792), (x+w, b), (x+w-20, b-14), c=BRI)
    s += ''.join(R(x+4+k*24+(12 if j % 2 else 0), 806+j*15, 20, 11, '#33101a') for j in range(12) for k in range(3) if 806+j*15+14 < p_(x+k*24)+36)
    s += pg((x-8, a-6), (x+w+8, b+1), (x+w+8, b+13), (x-8, a+6), c='#8a3230')+R(x-9, 776, w+18, 18, NN)+R(x-9, 776, w+18, 4, PEAU)
    return s+''.join(pg((x+8+k*28, 776), (x+11+k*28, 748), (x+25+k*28, 748), (x+28+k*28, 776), c=NN)+R(x+9+k*28, 744, 18, 5, '#8a3230') for k in range(3))
ARMES = [(-6, 1150, 1.05, 0, -9, 4.05), (92, 1120, .8, 1, 6, 3.75), (196, 1170, 1.0, 2, -4, 3.5), (262, 1130, .72, 0, -7, 3.3), (836, 1130, .74, 1, -7, 3.4), (922, 1160, .95, 0, 7, 3.6), (1010, 1125, .8, 2, -6, 3.85), (1092, 1160, 1.05, 1, 8, 4.1), (-120, 1130, .9, 1, 4, 4.2), (1206, 1130, .9, 0, -4, 4.25), (-240, 1150, 1., 2, 4, 4.3), (1320, 1150, 1., 1, -4, 4.3)]
def armes(t, a_=0.):
    """Ils sont venus le voir mourir : des fourches, des bâtons, des torches levés. Quand son odeur passe, tout retombe, l'un après l'autre."""
    s = ''
    for i, (x, y, k, ty, a, t0) in enumerate(ARMES):
        q = douce(t0, t0+.75, t); v = 1-q; Y = y-9*k*abs(S(3.6*t+i*1.7))*v+330*k*q; l = 330
        if q >= 1: continue
        b = R(-5, -l, 10, l+300, NUI)+R(-5, -l, 3, l+300, '#8a3230')
        if ty == 0: b += tr(f'M-26 {-l-62}V{-l-26}Q-26 {-l} 0 {-l}Q26 {-l} 26 {-l-26}V{-l-62}M0 {-l}V{-l-70}', NUI, 8)
        elif ty == 1: b += p(forme([(-7, -l+40), (-10, -l-30), (-17, -l-70), (-8, -l-92), (10, -l-88), (16, -l-60), (9, -l-20), (7, -l+40)]), NUI)
        else: b += lueur(0, -l-40, 90, .6)+R(-11, -l-12, 22, 40, NUI)+p(forme([(-15, -l-10), (-17, -l-34), (-3+4*S(8*t+i), -l-86-6*S(11*t+i), 1), (16, -l-36), (14, -l-10)]), '#c86a58')+p(forme([(-8, -l-10), (-9, -l-28), (2*S(9*t+i), -l-56, 1), (9, -l-28), (8, -l-10)]), IVO)
        s += pres(loin1(1/k, a_), g(f'translate({x} {Y:.1f}) rotate({a+3*S(2.9*t+i)*v+16*q*(1 if a > 0 else -1):.2f}) scale({k})', b), DX, 760)
    return s
RECUL = .26
def travelling(t): return .80*(1-douce(-.4, 2.45, t))+RECUL*rampe(6.15, 7.0, t)
def loin1(D, a): return D/(D+a)                                                # UNE caméra : ce qui est à la distance D grandit de D/(D+a) ; le plus proche va toujours le plus vite
D_ECH, D_VILLE = 1.39, 3.4
FOND1 = [(915, .30, 1.), (932, .34, .97), (953, .39, .94), (978, .45, .91), (1008, .52, .87), (1042, .60, .83), (1080, .68, .79)]      # la place est pleine jusqu'au pied des façades
DEVANT1 = [(1120, .72, .75), (1190, .92, .45), (1290, 1.2, .1), (1465, 1.6, .03), (1640, 2.2, 0.), (2000, 3.0, 0.), (2600, 4.2, 0.), (3400, 6., 0.)]      # les derniers ne se voient qu'au départ, puis passent sous la caméra
def foule1(rangs, t, a, gr):
    """La foule de la place : chaque rang à sa distance."""
    s = ''
    for j, (y, k, f) in enumerate(rangs):
        z = loin1(1/k, a); c = teinte(NUI, BOR, f); l = teinte(PEAU, BOR, f*.55); n = int(1400/(78*k))+2; o = ''; m = 0 if gr == 5 else 3
        if gr != 5: c = teinte(BOR, '#7a2326', .55*(f-.79)/.21); l = teinte('#a8493d', '#8a3230', (f-.79)/.21)
        for i in range(-int(640/(78*k*z))-2, int(640/(78*k*z))+3):
            x = AX+(i+(.5 if j % 2 else 0))*78*k+9*k*_al(gr+j, i); o += tete(x, y+7*k*_al(gr+j+40, i)+2.2*k*S(1.7*t+3*_al(gr, i*7+j)), k*(1+.06*_al(gr+9, i+j)), (0, 1, 2, 0, 3, 0)[int(3+2.99*_al(gr+j+70, i))], c, l)
        s += pres(z, o, DX, 760)
    return s
def decor1(t, a):
    return pres(loin1(D_VILLE, a), ville(905, '#7a2326', BOR, '#96362f')+R(-900, 900, 2900, 900, '#4a1016'), DX, 760)+foule1(FOND1, t, a, 25)+pres(loin1(D_ECH, a), supplice(t), DX, 760)
def place(t):
    """La même place pour les plans 1 à 4 : seul le recul change."""
    k = douce(-.4, 2.45, t); a = travelling(t); s = ciel(BRI, '#c05a47', t)+disque(DX, DY, DR*mix(.94, 1, k))+decor1(t, a)+armes(t, a)+foule1(DEVANT1, t, a, 5)
    if t < 2.2:                                                                # au premier plan, les toits d'où l'on regarde : on passe au-dessus
        zf = zoom(1, 3.4, k); o = pg((-900, 1010), (-60, 850), (330, 1120), (480, 1235), (480, 2400), (-900, 2400), c=NN)+pg((-900, 1010), (-60, 850), (480, 1235), (480, 1249), (-60, 866), (-900, 1026), c=PEAU)
        o += ''.join(tr(f'M{-60+i*62} {884+i*44}L{-150+i*50} 1500', BOR, 5) for i in range(9)); s += pres(zf, sym(o+cheminee(70)), DX, 640)
    return s
def parfum_place(t):
    """Il part de derrière lui. Un pan descend de chaque côté sur la foule ; le plus grand passe derrière le bourreau et finit en couronne autour du soleil."""
    if t < 2.95 or t > 9: return ''
    a = _f(3.0, 6.6, t); a = a*(1.6-.6*a); L = [(540, 660), (610, 560), (760, 400), (960, 330), (930, 120), (740, 50), (420, 60), (200, 230), (160, 480), (215, 720), (60, 880), (-200, 930), (-420, 950)]; s = ''
    for sg in (-1, 1): q = spline([(540, 690), (540+sg*70, 770), (540+sg*170, 860), (540+sg*330, 930), (540+sg*500, 985), (540+sg*760, 960)], 130); s += fum(pousse(q, 1.0*_f(4.2, 5.4, t)**1.3, rampe(3.05, 4.5, t)), np.linspace(14, 62, 130), t, n=10, gr=3 if sg > 0 else 6, tours=1.4, bouts=(.0, .1), a=8) if t < 5.35 else ''
    return s+fum(pousse(spline(L, 170), 0, max(.02, a)), mix(26, 58, douce(3.2, 5.6, t)), t, n=20, gr=1, tours=2.0, bouts=(.0, .1), a=8)
def scene_place(t): return place(t)+(liesse(t) if t > 6.2 else '')


# ------------------------------------------------------------ 4 : des bras levés, des chapeaux en l'air
def bras_leve(x, y, k, r, main, c, lum):
    """Un bras tendu vers le ciel : manche, poignet blanc, main ouverte ou chapeau."""
    s = p('M-34 900L-27 150Q-24 60 -19 20H19Q24 60 27 150L34 900Z', c)+p('M-21 34H21L23 6Q0 -4 -23 6Z', lum)
    if main == 0: s += p('M-14 8Q-24 -20 -34 -32Q-36 -42 -26 -40Q-18 -34 -13 -26Q-20 -60 -22 -78Q-16 -88 -11 -78L-6 -44Q-6 -74 -4 -92Q2 -100 6 -92L5 -45Q10 -70 14 -84Q22 -88 22 -78L14 -36Q22 -52 28 -58Q36 -58 33 -48Q24 -20 14 8Z', c)
    else: s += p('M-14 8Q-20 -20 -12 -36H12Q20 -20 14 8Z', c)+tricorne(0, -34, 2.9, c, lum)
    return g(f'translate({x:.1f} {y:.1f}) rotate({r:.2f}) scale({k:.3f})', s)
CHAP = [(-330, 7.0, 1560, 3.1, -1), (330, 7.05, 1600, 3.1, 1), (-190, 6.75, 1720, 2.6, 1), (195, 6.8, 1700, 2.7, -1), (-430, 7.25, 1450, 3.5, 1), (425, 7.3, 1420, 3.4, -1), (-70, 7.15, 1820, 2.3, -1), (85, 7.25, 1840, 2.4, 1)]
def liesse(t):
    s = ''
    for x, t0, v, k, sg in CHAP:
        u = t-t0
        if u > 0: y = 1330-v*u+1080*u*u; s += tricorne(540+x*(1+.10*u), y, k, NN, PEAU, sg*(8+20*S(1.9*u)))
    B = [(-60, 1010, .92, 9, 0), (90, 900, 1.0, 7, 1), (238, 1030, .84, 5, 0), (366, 1130, .74, 2, 1)]
    for j, (x, y, k, r, m) in enumerate(B):
        for sg in (-1, 1):
            q = 1-sort(6.25+.09*j+(.05 if sg > 0 else 0), 6.95+.09*j, t); yy = y+560*q+13*S(t*6.4+j*2+sg); s += g(f'translate({540 if sg < 0 else 540} 0) scale({-sg} 1) translate(-540 0)', bras_leve(x, yy, k*1.15, r+5*S(t*5.3+j+sg), m if sg < 0 else 1-m, NN, PEAU))
    return s


# ------------------------------------------------------------ 5 : Paris. Une seule grande affiche verticale, qu'on descend
YB = 1670                                                                     # le chemin de la caméra
def poisson(x, y, l, r=0, c=PEAU, c2=RV, s_=1): return g(f'translate({x:.1f} {y:.1f}) rotate({r:.1f}) scale({l/200*s_:.3f} {l/200:.3f})', p('M-100 0Q-60 -34 -10 -32Q50 -28 78 -4L106 -26Q100 0 106 26L78 4Q50 28 -10 30Q-60 32 -100 0Z', c)+p('M-96 4Q-60 32 -10 30Q50 28 78 4Q30 12 -20 10Q-60 10 -96 4Z', c2)+el(-74, -6, 5, 5, NN)+p('M-52 -22Q-42 0 -52 20L-47 20Q-36 0 -46 -23Z', c2))
def bebe(k=1., t=0, dim=0., oeil=0., linge=1):
    """Un nouveau-né, à plat ventre, les genoux repliés sous lui, la joue sur le linge, le poing près de la bouche. (0, 0) : le sol, au milieu. oeil : 1 = il ouvre les yeux."""
    q = lambda c: eteins(c, dim); b = 2.2*S(t*2.1); pe, om, cl = q('#efc4b2'), q('#cf8d7b'), q('#fae3d8'); s = ''
    s += p(forme([(-196, 6), (-178, -14), (-120, -16), (-40, -12), (60, -14), (140, -20), (186, -10), (200, 8), (120, 16), (20, 12), (-90, 17)]), q(IVO))+p(forme([(-196, 6), (-120, 4), (-30, 8), (70, 4), (200, 8), (120, 16), (20, 12), (-90, 17)]), q(PEAU))
    C_ = forme([(-46, -64), (-14, -88-b*.6), (34, -112-b), (84, -112-b), (122, -84-b*.6), (134, -44), (122, -12), (84, -4), (24, -4), (-20, -8), (-58, -18)]); s += p(C_, pe)+clip(C_, p(forme([(-60, -4), (-20, -30), (30, -38), (70, -30), (140, -34), (140, 10), (-60, 10)]), om))
    s += p(forme([(44, -56), (84, -66), (112, -44), (96, -14), (60, -2), (22, -2), (14, -14), (30, -26)]), pe)+p(forme([(20, -3), (15, -13), (28, -20), (62, -14), (92, -12), (62, -1)]), om, op=.7)      # la cuisse et le genou
    s += p(forme([(96, -16), (122, -22), (148, -18), (158, -8), (150, 0), (118, 2), (98, -2)]), pe)+''.join(el(152+i*1.5, -17+i*4.4, 4.4-.5*i, 3.6-.4*i, pe) for i in range(4))      # le pied
    D_ = forme([(38, -116-b), (84, -119-b), (126, -92-b*.6), (142, -50), (140, -26), (104, -34), (72, -60), (46, -78), (30, -98)]); s += p(D_, q(IVO))+clip(D_, ''.join(p(forme([(x, -124, 1), (x+13, -124, 1), (x+44+i*6, -66), (x+66+i*8, -20, 1), (x+52+i*8, -20, 1), (x+30+i*6, -62)]), q(PEAU)) for i, x in enumerate((40, 74, 106))))      # le linge a glissé sur ses reins
    T_ = forme([(-150, -52), (-146, -84), (-116, -106), (-78, -104), (-48, -82), (-42, -48), (-58, -18), (-92, -6), (-128, -14), (-146, -32)]); s += p(T_, pe)+clip(T_, p(forme([(-150, -14), (-120, -20), (-80, -14), (-50, -30), (-34, -70), (-30, 6), (-150, 6)]), om, op=.75)+el(-126, -26, 13, 9, q('#e39a88'))+el(-84, -24, 13, 9, q('#e39a88')))
    s += p(forme([(-140, -86), (-116, -109), (-78, -107), (-50, -86), (-42, -58), (-54, -66), (-66, -84), (-92, -94), (-116, -92)]), q('#7a3a2e'))+p(forme([(-112, -108), (-104, -121), (-94, -122, 1), (-98, -112), (-90, -106)]), q('#7a3a2e'))      # un duvet
    s += p(forme([(-52, -58), (-40, -62), (-34, -50), (-40, -38), (-50, -40)]), pe)+p(forme([(-48, -54), (-42, -55), (-39, -49), (-43, -43)]), om)      # l'oreille
    for x, sg in ((-124, 1), (-88, 1)):
        y = -46; s += p(f'M{x-11} {y}Q{x} {y+7:.1f} {x+11} {y}Q{x} {y+11:.1f} {x-11} {y}Z', q(BOR)) if oeil < .05 else el(x, y+1, 9.5, 8.6*oeil, q(IVO))+el(x+1.5, y+1, 6.4, 7*min(1, oeil), q(NN))+el(x+3.6, y-1.6, 2, 2*oeil, q(IVO))+p(f'M{x-12} {y-7*oeil:.1f}Q{x} {y-13*oeil:.1f} {x+12} {y-6*oeil:.1f}L{x+11} {y-4*oeil:.1f}Q{x} {y-10*oeil:.1f} {x-12} {y-5*oeil:.1f}Z', q(BOR))
        s += p(f'M{x-10} {y-17-3*oeil:.1f}Q{x} {y-22-4*oeil:.1f} {x+10} {y-17-3*oeil:.1f}Q{x} {y-19-4*oeil:.1f} {x-10} {y-17-3*oeil:.1f}Z', q('#b9705f'))
    s += p('M-112 -36Q-105 -41 -98 -36Q-99 -29 -105 -29Q-111 -29 -112 -36Z', q('#dd9f8c'))+p('M-112 -20Q-105 -25 -98 -20Q-105 -14 -112 -20Z', q('#b4483f'))
    return g(f'scale({k:.3f})', s+p(forme([(-40, -40), (-22, -44), (-14, -26), (-26, -8), (-58, -2), (-76, -4), (-78, -14), (-50, -18), (-38, -26)]), pe)+p(forme([(-26, -8), (-58, -2), (-74, -3), (-50, -9), (-30, -16)]), om, op=.7)+p(forme([(-72, -18), (-88, -17), (-93, -8), (-86, 0), (-72, 0), (-66, -9)]), pe)+''.join(p(f'M{-90+i*1.5:.1f} {-12+i*4}L{-80+i} {-12.6+i*4}V{-10.6+i*4}L{-90+i*1.5:.1f} {-10.4+i*4}Z', om) for i in range(3)))
def paille(y, c, n=26, gr=3): return ''.join(tr(f'M{540+430*_al(gr, i):.0f} {y+14*_al(gr+1, i):.0f}l{46*_al(gr+2, i):.0f} {-10-12*abs(_al(gr+3, i)):.0f}', c, 5) for i in range(n))
def marchande(x, y, sg, c, bon): return g(f'translate({x} {y}) scale({sg} 1)', p(forme([(-92, 260, 1), (-86, 60), (-58, 6), (-18, -12), (18, -12), (58, 6), (86, 60), (92, 260, 1)]), c)+p(forme([(-40, 0), (0, 44), (40, 0), (16, -14), (-16, -14)]), bon)+p(forme([(-22, -8), (-25, -44), (0, -62), (25, -44), (22, -8), (0, 2)]), c)+p(forme([(-36, -34), (-34, -74), (0, -98), (34, -74), (36, -34), (0, -50)]), bon))
def etal_dos(t, L=1.):
    """Ce qu'on voit entre les pieds de table : le marché, des jupes et des bas, à contre-jour."""
    s = R(0, 1990, 1080, 720, BRI)+R(0, 1990, 1080, 40, BOR); m = 6*S(t*1.6)
    for x, w, k in ((236, 150, 0), (844, 150, 1)):
        d = m*(1 if k % 2 else -1)
        if k < 2: s += p(forme([(x-w*.5+d, 1960, 1), (x-w*.62+d, 2200), (x-w*.8, 2318, 1), (x+w*.8, 2318, 1), (x+w*.62+d, 2200), (x+w*.5+d, 1960, 1)]), ENC)+''.join(R(x+q-11, 2318, 22, 110, CREME)+p(f'M{x+q-13} 2446V2418H{x+q+13}L{x+q+26} 2446Z', NUI) for q in (-34, 30))
        else: s += ''.join(p(forme([(x+sg*22-15+d, 1960, 1), (x+sg*22-13+d*.5, 2240), (x+sg*22-10, 2400), (x+sg*22-22, 2446, 1), (x+sg*22+16, 2446, 1), (x+sg*22+11, 2400), (x+sg*22+14+d*.5, 2240), (x+sg*22+15+d, 1960, 1)]), BOR) for sg in (-1, 1))
    return s
@lru_cache(40)
def _sol6(k):
    """Sous l'étal : un pavé mouillé, et tout ce que le marché laisse tomber. k : 1 en pleine lumière, 0 dans le noir."""
    c = lambda u: teinte(NN, u, k); s = R(-20, 2446, 1120, 960, c('#1c070b')); r = random.Random(5); y, h = 2449, 15
    while y < 3060:
        m = (y-2330)/200; x = 540-(780+r.uniform(0, 90))*m
        while x < 1100:
            w = r.uniform(62, 104)*m; d = abs(x+w/2-540)/(300+.55*(y-2446)); v = min(5, int(d*3.4+r.uniform(-.4, .9)+(y-2446)/420)); e = 5*m
            if x+w > -20: s += p(cale([(x+e, y), (x+w-2*e, y), (x+w-e*.4, y+h*.3), (x+w-e, y+h-3*m), (x+e, y+h-3*m), (x, y+h*.6)], 1.6*m, int(x*3+y)), c(('#a8493d', '#8f3a32', '#7a2a28', '#5c1a1e', '#43121a', '#2a0b10')[max(0, v)]))
            x += w
        y += h; h *= 1.19
    tete_p = lambda x, y, k_, sg, r_: g(f'translate({x} {y}) rotate({r_}) scale({sg*k_} {k_})', p('M-46 0Q-20 -30 22 -26L14 -8L26 4L12 16L22 28Q-20 30 -46 0Z', c(PEAU))+p('M-46 0Q-20 30 22 28L12 16Q-14 20 -46 0Z', c(RV))+el(-16, -8, 5.5, 5.5, c(NN)))
    ar = lambda x, y, k_, r_: g(f'translate({x} {y}) rotate({r_}) scale({k_})', tr('M-52 0H52', c(CREME), 6)+''.join(tr(f'M{-36+i*17} {-15+i*1.6}L{-28+i*17} 0L{-36+i*17} {15-i*1.6}', c(CREME), 5) for i in range(5))+p('M52 -16L84 0L52 16Z', c(CREME))+p('M-52 0L-76 -17V17Z', c(CREME)))
    feu = lambda x, y, k_, r_: g(f'translate({x} {y}) rotate({r_}) scale({k_})', p(forme([(-60, 6), (-48, -22), (-14, -34), (26, -28), (60, -6), (40, 20), (0, 28), (-38, 24)]), c('#7a2f2a'))+tr('M-56 6Q0 -8 54 -6M-24 0L-34 -20M4 -5L-2 -28M26 -6L30 -22M-14 2L-20 20M16 -4L14 20', c('#b9705f'), 3))
    om = lambda x, y, a, b: el(x, y, a, b, c('#160609'), op=.7)
    s += om(300, 2700, 60, 12)+ar(300, 2688, .85, -14)+om(764, 2660, 40, 9)+tete_p(764, 2650, .8, -1, 8)+om(560, 2820, 58, 13)+tete_p(560, 2802, 1.15, 1, -10)+om(842, 2858, 90, 16)+ar(850, 2842, 1.2, 12)+feu(410, 2596, .55, 10)+feu(236, 2872, 1.05, -16)+feu(690, 2946, 1.2, 20)
    s += ''.join(p(f'M{x-12*k_} {y}Q{x} {y-15*k_} {x+12*k_} {y}Q{x} {y+7*k_} {x-12*k_} {y}Z', c(CREME if i % 2 else PEAU))+tr(f'M{x} {y-7*k_}V{y+2*k_}', c(RV), 1.6) for i, (x, y, k_) in enumerate(((640, 2590, .8), (668, 2598, .7), (470, 2700, 1.), (500, 2712, .9), (330, 2806, 1.2), (742, 2766, 1.1), (440, 2920, 1.5))))      # des coquilles
    P = lambda x: R(x-74, 2560, 148, 190, c('#5a2a27'))+''.join(R(x-74, 2560+i*48, 148, 40, c(('#7a3b30', '#6b3029')[i % 2]))+tr(f'M{x-66} {2574+i*48}H{x+60}', c('#5a2a27'), 2.4) for i in range(4))+R(x-74, 2552, 16, 202, c('#8a4a40'))+R(x+58, 2552, 16, 202, c('#4a1a1c'))      # une caisse
    s += om(60, 2756, 110, 16)+P(54)+''.join(g(f'translate({14+i*34} 2560) rotate({-70+i*9})', poisson(0, 0, 120, 0, c((CREME, PEAU, IVO)[i % 3]), c(RV))) for i in range(3))+R(-20, 2560, 148, 30, c('#7a3b30'))
    s += om(1010, 2752, 100, 16)+p('M930 2570L948 2750Q1010 2766 1072 2750L1090 2570Z', c('#6b3029'))+''.join(tr(f'M{936+i*4} {2604+i*46}Q1010 {2622+i*46} {1084-i*4} {2604+i*46}', c('#b9705f'), 5) for i in range(3))+el(1010, 2570, 80, 15, c('#8a4a40'))+el(1010, 2571, 68, 11, c('#1c070b'))+tr('M934 2566Q1010 2440 1086 2566', c('#8a4a40'), 6)      # un seau
    return s
def dessous(t, L=1., table=1.):
    """Sous l'étal : le noir, deux pieds de table, le sol. L : la lumière du marché."""
    s = clip('M150 1980H930V2446H150Z', etal_dos(t))+(p('M150 1980H930V2446H150Z', NN, op=1-L) if L < 1 else '')
    c = lambda u: teinte(NN, u, table); s += R(-20, 1980, 170, 470, NN)+R(930, 1980, 170, 470, NN)+_sol6(round(L*table, 2))
    return s+''.join(R(x, 1990, 44, 520, c(teinte(NN, '#33101a', L)))+R(x+(36 if x < 500 else 0), 1990, 8, 520, c(teinte(NN, BRI, L))) for x in (108, 928))
def paris(t):
    y = YB*douce(9.35, 12.45, t); m = 1500*(1-sort(7.75, 8.95, t)); j = rampe(7.75, 8.6, t); s = ciel(teinte(BRI, PEAU, j), teinte('#c05a47', CREME, j), t)
    s += dep(0, -y*.80, disque(DX, DY, DR)); C1, C2, C3 = '#b5564a', '#8a3230', BOR
    if y < 1500:
        s += dep(0, m*.8-y*.83, lointain(860, '#d6978a', PEAU, 7, 1.25)+R(-10, 1100, 1100, 900, '#c98072'))+dep(0, m*.9-y*.84, lointain(980, '#c07868', '#d99a8c', 4, 1.1))
        s += dep(0, m-y*.86, R(-10, 1006, 1100, 900, '#9c423b')+notre_dame(540, 1010, 2.05, C2, BOR, ENC))+fumees5(t, m, y)
        s += dep(0, m*1.25-y*.93, sym(maison(-14, 1120, 236, 640, C1, C2, C3, 1)+maison(206, 1120, 200, 470, '#9c423b', BOR, ENC, 2))+R(-10, 1100, 1100, 700, '#8a3230')+parvis(t))
        s += dep(0, m*1.6-y, sym(maison(60, 1660, 250, 640, BOR, ENC, NUI, 4, ((1, 2),), ca=PEAU)+maison(290, 1660, 206, 520, ENC, NUI, BOR, 5, ((0, 1),), ca=PEAU))+maison(540, 1660, 290, 430, BOR, NUI, ENC, 6, ((1, 0),), ca=PEAU))
        s += oiseaux(t, [(150, 250-y*.8+m*.3, .62), (232, 296-y*.8+m*.3, .46), (118, 330-y*.8+m*.3, .40), (880, 170-y*.8+m*.3, .5)], 7.8, 26, BOR)
    s += dep(0, m*1.6-y, dessous(t)+etal(t)+enfant6(t))
    return s
def fumees5(t, m, y): return dep(0, m*1.1-y*.9, ''.join(fum(np.array([(x+22*S(u*5+i-1.1*t)*u*1.6+26*u, 446-150*sg*0-230*u) for u in np.linspace(0, 1, 40)]), np.linspace(6, 30, 40), t, (CREME, PEAU, CREME), n=2, op=.55, gr=i+3) for i, (x, sg) in enumerate(((36, 1), (1048, 1)))))
def parvis(t):
    """Des passants, une charrette, des bornes : la place vit."""
    s = ''
    for i, (x, h, sg) in enumerate(((330, 74, 1), (372, 68, 1), (468, 72, -1), (640, 74, -1), (720, 66, 1), (760, 72, 1))): s += MA.s_eloigne(t, x+5*S(t*.9+i), 1112+(i % 3)*6, taille=h, debut=0, cadence=1.2, costume=nourrice if i % 2 else lambda q: homme(q, ENC)+tricorne(0, -131, .62, ENC, RD), c=ENC)
    return s
def etal(t):
    s = R(-10, 1500, 1100, 420, ENC)+marchande(300, 1700, 1, BOR, CREME)+marchande(780, 1700, -1, BOR, CREME)
    s += ''.join(R(x-2, 1520, 4, 60, PEAU)+poisson(x, 1650, 150, -90, CREME if i % 2 else PEAU, RV) for i, x in enumerate((90, 190, 480, 600, 890, 990)))      # les poissons pendus
    s += ''.join(poisson(x, 1884+8*(i % 2), 236, 0, (CREME, PEAU, IVO)[i % 3], RV, 1 if x < 540 else -1) for i, x in enumerate((110, 325, 755, 970)))+''.join(poisson(x, 1840, 220, 0, (PEAU, IVO)[i % 2], RV, 1 if x < 540 else -1) for i, x in enumerate((215, 865)))+p('M400 1908L424 1822H656L680 1908Z', RM)+''.join(el(450+i*36, 1822, 25, 18, (IVO, PEAU)[i % 2]) for i in range(6))
    s += R(-10, 1904, 1100, 86, NUI)+R(-10, 1904, 1100, 8, PEAU)+''.join(R(i*154, 1912, 3, 78, BOR) for i in range(8))
    n = 9; w = 1080/n; v = 5*S(t*2)                                          # la bâche rayée, de face
    for i in range(-1, n+1): x = i*w; c = CA if i % 2 else CREME; s += p(f'M{x:.1f} 1352H{x+w+.6:.1f}V{1540+v:.1f}A{w/2:.1f} 40 0 0 1 {x:.1f} {1540+v:.1f}Z', c)
    return s+R(-10, 1340, 1100, 18, NUI)+R(-10, 1520+v, 1100, 5, NUI, op=.35)
XE, YE, KE = 540, 2520, 1.5                                                   # l'enfant : à l'écran, (540, 850), et il n'en bouge plus jusqu'à la fin du plan 7
def aretes(L): c = teinte(NN, PEAU, L); return ''.join(g(f'translate({540+sg*360} 2528) rotate({sg*8}) scale({sg*1.0} 1)', tr('M-52 0H52', c, 6)+''.join(tr(f'M{-36+i*17} {-15+i*1.6}L{-28+i*17} 0L{-36+i*17} {15-i*1.6}', c, 5) for i in range(5))+p('M52 -16L84 0L52 16Z', c)+el(62, -3, 3, 3, NN)+p('M-52 0L-76 -17V17Z', c)) for sg in (-1, 1))
def enfant6(t):
    return el(540, 2524, 330, 24, NUI)+paille(2518, RM)+aretes(1)+g(f'translate({XE} {YE})', bebe(KE, t))
def odeurs6(t):
    """Les odeurs du marché passent au-dessus de lui et l'évitent."""
    s = ''; f = 1-rampe(14.35, 14.8, t)
    for i, (y, h, c, t0) in enumerate(((600, 90, (CREME, PEAU, IVO, RV), 12.2), (500, 70, (PEAU, RV, CREME), 12.5), (690, 60, (IVO, CREME, PEAU), 12.8))):
        P = spline([(-160, y+40), (160, y-20), (330, y+70 if i == 2 else y), (540, y-h-60), (750, y+(70 if i == 2 else 0)), (930, y-30), (1260, y+40)], 110); s += fum(pousse(P if i % 2 else P[::-1], 0, rampe(t0, t0+1.4, t)), 44, t, c, n=13, op=.9*f, gr=i+2, tours=1.4)
    return s


# ------------------------------------------------------------ 7 : le cloître. Il ne bouge pas ; le monde change derrière lui
AR = 'M300 780V400Q300 160 540 160Q780 160 780 400V780Z'
HP = 60
def panier(k, L):
    """L'osier monte autour du linge."""
    if k < .01: return ''
    h = HP*k; c = lambda u: teinte(NN, u, L); F = f'M{540-320} {884-h:.1f}H{540+320}L{540+262} 900Q540 916 {540-262} 900Z'; s = p(F, c('#7a3b30'))
    s += clip(F, ''.join(R(210+i*46+(23 if j % 2 else 0), 884-HP+j*21, 23, 19, c(BOR)) for i in range(16) for j in range(5)))+R(540-332, 884-h-9*min(1, 6*k), 664, 20*min(1, 6*k), c(RD)); return s
FENTES = [(420, 330, (PEAU, RV, CREME), 18.10, 3), (660, 250, (BRI, BOR, '#c86a58'), 18.35, 4), (360, 520, (CREME, PEAU, IVO), 18.6, 5), (540, 505, (CV, CA, '#e4404a'), 18.8, 6), (720, 470, (RD, RM, PEAU), 19.0, 7), (480, 240, (RV, RD, CREME), 19.15, 8), (600, 420, ('#c86a58', BRI, PEAU), 19.3, 9)]      # x, y dans la porte, couleurs, moment, graine
NEZ8 = (540-105*1.5, 850-34*1.5)
EP7 = 30                                                                        # l'épaisseur d'un battant
def embrasure7(L):
    """L'épaisseur du mur, tout autour de l'ouverture : elle prend le jour qui vient du dehors."""
    q = lambda c: teinte(NN, c, L); s = f'<path d="{AR}M334 780V410Q334 196 540 196Q746 196 746 410V780Z" fill="{q("#7a3b30")}" fill-rule="evenodd"/>'
    P = [(300+240*u*u, 160+240*(1-u)**2, 334+206*u*u, 196+214*(1-u)**2) for u in (.0, .22, .42, .60, .78, .94)]
    for (a, b, c, d) in P: s += tr(f'M{a:.1f} {b:.1f}L{c:.1f} {d:.1f}', q('#4a1a1c'), 4)+tr(f'M{1080-a:.1f} {b:.1f}L{1080-c:.1f} {d:.1f}', q('#4a1a1c'), 4)
    return s+''.join(tr(f'M{a} {y}H{b}', q('#4a1a1c'), 4) for y in (470, 545, 620, 695) for a, b in ((301, 333), (747, 779)))
def battants7(th, L, vers=1, lu=0.):
    """th : 0 fermé, π/2 grand ouvert ; vers : 1 vers nous, -1 vers la rue. Des planches, des pentures, une tranche : du bois, ni feuille de papier ni objet lisse."""
    s = ''; q = lambda c: teinte(NN, c, L); cc, ss = C(th), S(th)
    top = lambda u: 160+240*(1-math.sqrt(max(0, u)))**2
    def f(u, y, e=0.):                                                          # e : 0 la face côté salle, 1 la face côté rue
        z = vers*u*ss*240-e*EP7*cc; x = 300+240*u*cc+vers*e*EP7*ss; k = 1+z*.00105; return 540+(x-540)*k, 560+(y-560)*k
    def F(u0, u1, y0, y1, c, e=0.): U = [mix(u0, u1, i/6) for i in range(7)]; Y = lambda u, y: top(u)+4 if y is None else max(y, top(u)); return p(poly([f(u, Y(u, y0), e) for u in U]+[f(u, y1, e) for u in U[::-1]]), q(c))
    e = 0. if f(1, 600)[0] > f(0, 600)[0] else 1.; b = F(0, 1, None, 780, '#14060a', e)
    for i in range(4):
        a0, a1 = i*.25+.008, i*.25+.242; b += F(a0, a1, None, 780, ('#33101a', '#3a1118', '#2e0d13', '#3a0f14')[i], e)
        for m in range(4):                                                      # le fil du bois
            u = mix(a0, a1, (m+.6+.3*_al(7+i, m))/4.6); y0 = max(top(u)+14, 200+130*abs(_al(8+i, m))); y1 = 770-190*abs(_al(9+i, m)); d = [(f(u+.012*S(y*.013+m*2+i), y, e)) for y in np.linspace(y0, y1, 9)]; b += p('M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in d), 'none', q('#4a1a1c' if m % 2 else '#1f090d'), 2.6)
    for y in (338, 648):                                                       # les pentures, forgées
        b += F(0, .97, y-15, y+15, '#1c070b', e)+F(0, .96, y-13, y+7, '#7a3029', e)+F(0, .96, y-13, y-9, '#a8584b', e)
        for i in range(4 if abs(cc) > .25 else 0): x_, y_ = f(.12+.25*i, y-3, e); b += el(round(x_, 1), round(y_, 1), max(1.2, 5*abs(cc)+1.2), 5, q('#e0a896'))
    if e == 0 and cc > .2: x_, y_ = f(.90, 505, 0); b += el(x_, y_, 13*cc, 14, 'none', q('#a8584b'), 5)
    if th > .02:                                                               # la tranche : le bout des planches, et les deux pentures qui la tiennent
        t_ = lambda y0, y1, c, v0=0., v1=1.: p(poly([f(1, y0, v0), f(1, y0, v1), f(1, y1, v1), f(1, y1, v0)]), q(c)); b += t_(162, 780, '#8a3f35')+t_(162, 780, '#b9705f', 0, .22)+t_(162, 780, '#5a2024', .80, 1)+''.join(t_(y-15, y+15, '#2a0c11') for y in (338, 648))
        b += ''.join(p('M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in [f(1, y, v) for y in (200+90*k, 300+80*k, 420+60*k)]), 'none', q('#6b2a26'), 2) for k, v in ((0, .45), (2, .6), (4, .4)))
    return b+g('translate(1080 0) scale(-1 1)', b)
_TR = [0]
def cloitre(t):
    L = rampe(14.85, 15.45, t); ou = 1-douce(16.05, 17.95, t); s = R(-1200, -1200, 3500, 3600, NN); fi = 1.; Lp = L
    for j in range(9):                                                         # la pierre, à peine plus claire que le noir
        for i in range(-1, 8): s += p(cale([(i*170+(85 if j % 2 else 0)-60, j*90-30), (i*170+(85 if j % 2 else 0)+104, j*90-30), (i*170+(85 if j % 2 else 0)+104, j*90+54), (i*170+(85 if j % 2 else 0)-60, j*90+54)], 4, 300+i*13+j), teinte(NN, ('#1f090d', '#240b10', '#1c070b')[(i*3+j*5) % 3], Lp))
    s += R(-1200, 780, 3500, 1200, teinte(NN, '#1c080c', Lp))
    for d, c in ((74, ENC), (46, BOR), (20, ENC)): s += p(f'M{300-d} 780V400Q{300-d} {160-d} 540 {160-d}Q{780+d} {160-d} {780+d} 400V780Z', teinte(NN, c, Lp))
    if ou > 0:
        b = ciel(CREME, IVO, t, L=((420, 330, 200, 16), (690, 260, 180, 14)))+el(540, 430, 130, 130, IVO)+dep(0, 210, lointain(480, PEAU, RV, 3, .55))+sym(maison(228, 760, 150, 250, RV, RD, RM, 3)+maison(330, 740, 90, 150, RD, RM, RB, 4))+p('M250 706H830V790H250Z', PEAU)+pg((490, 706), (590, 706), (700, 790), (380, 790), c=IVO)
        h = mix(330, 236, _f(14.9, 18, t)); y = mix(776, 742, _f(14.9, 18, t)); b += MA.s_eloigne(t, 540, y, taille=h, debut=15.1, cadence=1.35, costume=nourrice, c=NN)
        P = spline([(545, y-h*.72), (600, y-h*.86), (560, y-h*1.12), (650, y-h*1.32), (610, y-h*1.7), (720, y-h*1.95)], 80); b += fum(P, 30, t, (BRI, BOR, RD), n=6, gr=4); s += clip(AR, b)+(clip(AR, noir(1-L)) if L < 1 else '')
    th = (1-ou)*PI/2; s += embrasure7(Lp) if t <= 19.15 else ''; s += battants7(PI/2-th, Lp) if t <= 19.15 else ''      # deux battants, lents
    q = 240*ou; s += (pg((540-q, 784), (540+q, 784), (540+q*2.1, 1400), (540-q*2.1, 1400), c=eteins(RD, 1-L*min(1, .35+ou)))+pg((540-q*.5, 784), (540+q*.5, 784), (540+q*1.05, 1400), (540-q*1.05, 1400), c=eteins(PEAU, 1-L*min(1, .3+ou)))) if q > 2 else ''
    if t > 18: s += fentes(t)*1
    if t > 19.15:                                                               # le mur est percé : on voit la vraie ruelle au travers
        o = douce(19.2, 20.55, t)*PI/2*.97; trou = f'M-1300 -1300H2400V2700H-1300Z{AR}'; _TR[0] += 1; s = f'<clipPath id="tr{_TR[0]}"><path d="{trou}" clip-rule="evenodd"/></clipPath><g clip-path="url(#tr{_TR[0]})">{s}</g>'+embrasure7(1.)+battants7(o, 1., -1)+(clip(AR, fentes(t)) if t < 19.55 and o < .5 else '')
    return s
def fentes(t):
    """La porte est fermée ; le jour et les odeurs passent quand même : entre les planches, par la serrure, sous le seuil."""
    fi = 1-rampe(19.15, 19.5, t); s = ''; a = rampe(18.1, 18.7, t)*fi
    if a > .02: s += R(300, 776, 480, 5, PEAU, op=.8*a)
    for x, y, c, t0, gr in FENTES:
        k = rampe(t0-.15, t0+.3, t)*fi
        if k <= .01: continue
        if x == 540: s += lueur(x, y, 70, .6*k)+el(x, y-8, 9, 9, eteins(IVO, 1-k))+pg((x-5, y-4), (x+5, y-4), (x+9, y+20), (x-9, y+20), c=eteins(IVO, 1-k))
        else: h = 190*k; s += pg((x-1, y-h*.5), (x+3, y-h*.5), (x+4, y+h*.5), (x-2, y+h*.5), c=eteins(CREME, 1-k))+lueur(x, y, 60, .4*k)
    return s
def odeurs8(t):
    s = ''; X, Y = NEZ8; f = 1-rampe(19.9, 20.4, t)
    for x, y, c, t0, gr in FENTES:
        sg = 1 if x > 540 else -1; P = spline([(x, y), (x+sg*26, y+56), (mix(x, X, .45)+sg*30, mix(y, 640, .6)), (X+30, 640+4*gr), (X-110, 668+3*gr), (X-158, 742), (X-92, Y-2), (X-8, Y+1)], 110); s += fum(pousse(P, rampe(t0+1.0, t0+2.2, t)*.98, rampe(t0, t0+1.0, t)), 34, t, c, n=6, gr=gr, op=f*rampe(t0+.10, t0+.40, t), bouts=(.05, .04))
    return s
def nourrice(q):
    a, d = q['pan']; c = NN
    return MA.manches(q, c)+p(poly(lissage([(-6, -112), (-14, -108), (-16, -94), (-11, -76), (-20, -60), (-29+a, -6, 1), (0, -3), (29+d, -6, 1), (20, -60), (11, -76), (16, -94), (14, -108), (6, -112)], 8)), c)+g(f"rotate({q['tete']*.4:.1f} 0 -112)", p(poly(lissage([(-6, -108), (-8, -116), (-12.5, -122), (-12, -133), (0, -140), (12, -133), (12.5, -122), (8, -116), (6, -108)], 8)), c)+p('M-13 -121Q0 -113 13 -121L16 -112Q0 -107 -16 -112Z', c))
T9 = 20.95
def scene_cloitre(t):
    k = rampe(14.4, 14.85, t); fi = 0
    if t < 14.85: s = dep(0, -YB, dessous(t, 1-k, 1-k)+etal(t)+R(-20, 1600, 1120, 390, NN, op=k)+g('', el(540, 2524, 330, 24, NUI)+paille(2518, teinte(RM, NN, k))+aretes(1-k)))+odeurs6(t)
    else: s = cloitre(t)
    d = .10*k+.52*rampe(16.8, 17.9, t)-.38*rampe(18.2, 19.4, t); d = d+(1-d)*fi; pl = (1-.62*rampe(16.8, 17.9, t)+.42*rampe(18.2, 19.4, t))*rampe(14.55, 15.2, t)*(1-fi); oe = rampe(18.25, 18.55, t)*(1-.96*(rampe(19.0, 19.06, t)-rampe(19.1, 19.2, t)))
    s += groupe(el(540, 902, 330, 20, NN, op=k)+dep(XE, YE-YB, bebe(KE, t, d, oe))+groupe(panier(rampe(14.5, 15.0, t), pl), rampe(14.5, 14.75, t)), 1)
    if t > 18: s += odeurs8(t); s = pres(1+.42*douce(18.0, 20.4, t), s, 505, 690)
    if t > 19.15:                                                               # 8 → 9 : la porte s'ouvre sur la ruelle ; on passe au-dessus de lui et on entre
        import acte2; z = zoom(1, 2.7, douce(19.75, T9, t)**1.15); s = acte2.scene_rue(t)+dep(0, 1050*douce(19.95, T9-.05, t)**1.3, pres(z, s, 540, 585))
    return s


def acte1(t):
    if t < 7.75: return scene_place(t)
    if t < 8.95:
        m = 1500*(1-sort(7.75, 8.95, t)); d = 1500*rampe(7.75, 8.75, t); s = paris(t); q = scene_place_sol(t); return s+dep(0, d, q)
    if t < 14.0: return paris(t)+(odeurs6(t) if t > 12.1 else '')
    return scene_cloitre(t)
def scene_place_sol(t):
    """La place sans son ciel : elle descend et laisse le soleil."""
    return decor1(t, RECUL)+foule1(DEVANT1, t, RECUL, 5)+liesse(t)
