"""Livre 8 · les plans composés en affiche : une grande masse sombre, une seule lumière, un écart d'échelle par phrase.
3 · 9 à 11 · 18 à 23 · 25 à 28 · 34 à 36. Le disque clair (comprimé, soleil, projecteur) passe de l'un à l'autre."""
from commun import *
from affiche import _f
def disque(x, y, r, c=PC, ha=None): return (el(x, y, r*1.22, r*1.22, ha) if ha else '')+el(x, y, r, r, c)
def rainure(x, y, r, c=PF, a=-38, op=1): return g(f'rotate({a} {x} {y})', rect(x-r*.72, y-r*.035, r*1.44, r*.07, c), op)
def lisere(d, c, lum, dx=0, dy=5): return bord(d, c, lum, dx, dy)
_lg = {}
def courbe(cle, pts, x):
    """Hauteur d'une courbe souple à l'abscisse x, et sa pente en degrés."""
    if cle not in _lg:
        q = np.array(lissage(pts+[(pts[-1][0]+1, 3000, 1), (pts[0][0]-1, 3000, 1)], 40)); _lg[cle] = q[:40*(len(pts)-1)+1]
    P = _lg[cle]; f = lambda u: float(np.interp(u, P[:, 0], P[:, 1])); return f(x), math.degrees(math.atan2(f(x+24)-f(x-24), 48))


def debout(c=VE, o=VF, k=0., tete=0.):
    """Un habitant en pied, de dos ; pieds en (0, 0), 936 de haut."""
    s = ''.join(p(f'M{x-34} -330H{x+34}L{x+26} -24H{x-26}Z', BN)+p(f'M{x-30} -26H{x+30}V0H{x-34}Z', NN) for x in (-46, 46))
    return s+dep(0, -790, habitant(k, c, o, tete, bas=480))


# ------------------------------------------------------------ 3 · tous pareils devant le soleil, un seul est noir
def alignes(t):
    k = rampe(3.62, 3.98, t); mo = sort(3.90, 4.45, t); bas = douce(4.95, 5.85, t); s = fond(NN); y = mix(680, 1330, bas); L = 1-rampe(5.2, 5.86, t)
    s += p('M-10 -10H1100V1400H-10Z', teinte(NN, BN, k*L))+(el(540, y, 454*k, 454*k, BL)+el(540, y, mix(60, 372, sort(3.62, 3.86, t)), mix(60, 372, sort(3.62, 3.86, t)), PC))
    dy = 560*(1-mo); s += dep(0, dy, p('M-10 968C260 936 800 936 1100 968V1500H-10Z', NO)+p('M-10 968C260 936 800 936 1100 968V976C800 944 260 944 -10 976Z', teinte(NO, VE, L)))
    # son ombre : la seule de l'image
    J = lissage(john(1, 9*S(t*5)), 6); o = sort(4.1, 4.7, t)*(1+.4*bas); s += dep(0, dy, p(poly([(540+x*mix(.72, 1.75, -y_/420), 950+(-y_/420)*400*o) for x, y_ in J]), NN))
    for i in range(-5, 6):
        if i: s += mets(540+i*112, 950+dy+abs(i)*2.6, .335, noir(debout(VE, VF, rampe(4.75+.04*abs(i), 5.05+.04*abs(i), t)), .75*(1-L)) if i > 0 else g('scale(-1 1)', noir(debout(VE, VF, rampe(4.75+.04*abs(i), 5.05+.04*abs(i), t)), .75*(1-L))))
    s += mets(540, 954+dy, .80, p(poly(J), NN)); z = 1+.05*_f(4.1, 5.9, t); return g(f'translate(540 800) scale({z:.4f}) translate(-540 -800)', s)
def roue_soleil(t, roue):
    """La roue rouge se remplit de lumière : elle devient le disque."""
    k = rampe(3.72, 3.94, t); return '' if k >= 1 else noir(roue, k, PC)


# ------------------------------------------------------------ 9 à 11 · le livre est une colline, la rose un arbre ; les bébés montent
COL = [(-420, 1230), (-60, 1130), (220, 958), (420, 868), (522, 912), (560, 1010, 1)]
def colline(x):
    y, a = courbe('col', COL, x if x <= 560 else 1120-x); return y, (a if x <= 560 else -a)
def bebe(ph, c=VC, o=VE):
    """De profil, vers la droite, à quatre pattes ; genoux en (0, 0), 190 de long. ph : pas."""
    def membre(x, y, a, l, c_, w, pli=0): x1, y1 = x+l*S(a), y+l*C(a); return tr(f'M{x} {y}L{x1:.1f} {y1:.1f}'+(f'L{x1-46+8*S(ph):.1f} {min(y1+6, -9):.1f}' if pli else f'l13 1'), c_, w)
    a = .46*S(ph); s = membre(48, -74, -a, 62, o, 25)+membre(-44, -58, a, 42, o, 32, 1)
    s += p(forme([(-84, -66), (-66, -104), (-10, -108), (46, -108), (72, -84), (52, -58), (0, -52), (-52, -40), (-80, -44)]), c)+p(forme([(-84, -66), (-68, -98), (-40, -100), (-36, -44), (-60, -36), (-82, -44)]), PC)
    s += membre(-46, -60, -a, 46, c, 34, 1)+membre(52, -76, a, 64, c, 27)
    h = 3*S(ph*2); return s+dep(92, -122+h, el(0, 0, 46, 43, PEAU)+p('M-46 -4C-46 -34 -22 -48 4 -46C22 -45 30 -36 24 -30C2 -26 -20 -18 -28 6C-36 8 -44 4 -46 -4Z', NO)+tr('M-6 -44C-14 -66 12 -74 12 -58', NO, 6)+el(-12, 6, 9, 11, PEAUF)+el(24, 2, 3.6, 4.6, NO)+el(47, 8, 7, 7, PEAU))
RX, RY = 560, 330
def grandlivre(t, fane=0.):
    s = ''
    for sg in (1, -1):
        X = lambda x: x if sg > 0 else 1120-x; xs = np.linspace(-420, 560, 60); H = [colline(x)[0] for x in xs]
        s += p(poly([(X(-420), 1450), (X(-420), 1330), (X(560), 1290), (X(560), 1450)]), BF)
        s += p(poly([(X(x), y) for x, y in zip(xs, H)]+[(X(560), 1290), (X(-420), 1330)]), PA if sg > 0 else PF)
        for i in range(1, 8): u = i/8; s += fil([(X(x), mix(y, 1290+40*(560-x)/980, u)) for x, y in zip(xs, H)], PF if sg > 0 else PN, 4)
        s += fil([(X(x), y) for x, y in zip(xs, H)], PC, 13 if sg > 0 else 7)
    s += p('M-10 1312C300 1300 480 1286 560 1286S860 1300 1100 1312V1400H-10Z', BN)+p('M-10 1312C300 1300 480 1286 560 1286S860 1300 1100 1312V1322C860 1310 640 1298 560 1298S300 1310 -10 1322Z', BC)
    return s
def jardin(t):
    """9 : ils montent. 11 : la nuit, ils redescendent, la rose se défait."""
    nuit = t > 21.6; u = t-18.0; s = p('M-600 -700H1700V2000H-600Z', BN if not nuit else NN)
    if not nuit: s += p('M-600 -700H262L1100 620L1700 1565V2000H-600Z', BF)+p('M-600 -700H-116L1700 2107H-600Z', BL)+disque(RX, RY, 292, VE)
    else: s += p('M-10 -10H1100V1400H-10Z', NO)+disque(RX, RY, 292, BN)
    b = 7*S(t*1.5); fd = s; s = ''
    s += dep(0, 0, mets(RX, 1010, 2.0, rose(b*.5, 312)))
    s += grandlivre(t)
    B = [(60, 0, .80), (-130, 2.1, .80), (-330, 4., .80), (1010, 1., .80), (1230, 3.2, .80)]
    for i, (x0, f0, k) in enumerate(B):
        sg = 1 if x0 < 560 else -1; v = 84
        if not nuit: d = v*u
        else: d = 84*2.6-118*(t-22.2)
        x = x0+sg*d; ph = f0+d/(33*k)*(1 if not nuit else 1); y, a = colline(x); av = sg if not nuit else -sg
        s += g(f'translate({x:.1f} {y+4:.1f}) rotate({a:.1f}) scale({k*av:.3f} {k})', bebe(ph if not nuit else -ph))
    if not nuit: s = (fd if t > 18.7 else fond(PC)+clip(rond(RX, RY, max(1, 1350*rampe(18.08, 18.66, t))), fd))+dep(0, 1150*(1-sort(18.0, 18.7, t)), s)
    else: s = fd+s
    if nuit:                                                     # les pétales tombent un à un
        for i in range(6):
            q = t-(22.45+i*.24)
            if q > 0: xs = (300, 800, 160, 700, 960, 420)[i]; q_ = min(1, q/1.15); yf = colline(xs)[0]-6; s += mets(mix(RX-80+i*32, xs, q_)+40*S(q_*7+i)*(1-q_), mix(RY+60, yf, q_**1.4), .95, petale_(1, 6*q_+i if q_ < 1 else 0), colline(xs)[1] if q_ == 1 else 24*S(q_*6+i))
        
        for a, b_ in ((PC, VC), (PA, BC), (PF, BL), (PN, BF), (PEAU, BC), (PEAUF, BL)): s = s.replace(a, b_)     # la même gravure, tirée en bleu
        s = noir(s, .22, NN)
    return s
def petale_(k, tour):
    from enfance import petale
    return petale(k, tour)
SCX, SCY = 540, 560
def sirene(t):
    """Le pavillon, vu de face, à la place de la rose. Tout rayonne de lui ; les bébés fuient."""
    u = t-21.05; T = u*7 % 2; f = .5+.5*S(t*44); s = fond(BN); n = 22
    for i in range(n): a, b = 2*PI*i/n+.05*u, 2*PI*(i+.5)/n+.05*u; s += p(poly([(SCX, SCY), (SCX+1500*C(a), SCY+1500*S(a)), (SCX+1500*C(b), SCY+1500*S(b))]), PC if i % 2 else VE)
    for j in range(4): r = 316+((u*1500+j*300) % 1200); s += el(SCX, SCY, r, r, 'none', NN, 16+r*.03)
    s += p('M-10 1190C260 1150 800 1150 1100 1190V1400H-10Z', NN)
    for i, (x, v, k) in enumerate(((400, -1, 1.15), (130, -1, 1.3), (690, 1, 1.15), (960, 1, 1.3))):
        d = 300*max(0, u-.05*i); X = x+v*d; s += g(f'translate({X:.0f} {1184+10*(i%3):.0f}) scale({k*v:.3f} {k})', noir(bebe(d/26+i), .0))
    v = 1+.018*f; H = p(f'M{SCX-34} {SCY}H{SCX+34}V1175H{SCX-34}Z', NN)
    R = (330, 304, 250, 186, 118, 58); K = (NN, VF, VN, BN, NO, NN)
    s += H+''.join(el(SCX-(i*7), SCY-(i*9), r*v, r*v, c) for i, (r, c) in enumerate(zip(R, K)))+tr(f'M{SCX-268} {SCY-60}A276 276 0 0 1 {SCX-60} {SCY-276}', VC, 13)
    return s
def plongee_rose(t):
    """On fonce dans la rose ; son cœur devient le pavillon."""
    k = rampe(20.72, 21.05, t); z = zoom(1, 1.36, k); s = g(f'translate({mix(RX, SCX, k):.1f} {mix(RY, SCY, k):.1f}) scale({z:.4f}) translate({-RX} {-RY})', jardin(t))
    q = sort(21.0, 21.12, t); return s+(clip(rond(SCX, SCY, 1200*q), sirene(max(t, 21.05))) if q > 0 else '')


# ------------------------------------------------------------ 18 à 21 · le garçon ne bouge pas : la page, le feu, Londres
LIT_ = [(-112, 0, 1), (-104, -20), (-74, -28), (-62, -112), (-40, -128), (-22, -112), (-6, -84), (-8, -140), (0, -166), (-14, -176), (-20, -186), (-31, -196, 1), (-24, -222), (0, -246), (32, -246), (66, -256, 1), (50, -228), (70, -214, 1), (44, -200), (32, -172), (52, -142), (60, -74), (56, 0, 1)]
def garcon(t, lum, livre=1.):
    J = [(x+(5*S(t*4) if x > 60 else 0), *q) for x, *q in LIT_]; s = bord(poly(lissage(J, 8)), NN, lum, 5, 4)+tr('M22 -132Q-4 -84 -52 -118', NN, 21)
    return s+(g('translate(-58 -132) rotate(-12)', p('M-52 -26L0 -2L46 -34L50 22L0 44L-50 34Z', BF)+p('M-46 -30L0 -8V36L-44 26Z', PC)+p('M0 -8L42 -38L45 14L0 36Z', PF)) if livre else '')
MER = [(-190, 0, 1), (-184, -44), (-134, -108), (-60, -134), (4, -150), (0, -206), (10, -258), (22, -290), (6, -298), (-4, -310), (-17, -326, 1), (-8, -352), (18, -380), (58, -376), (76, -346), (68, -312), (58, -292), (90, -268), (116, -196), (112, -100), (134, -50), (138, 0, 1)]
def mere(t, lum):
    r = 1.5*S(t*1.7); return g(f'rotate({r*.35:.2f})', bord(poly(lissage(MER, 8)), NO, lum, 5, 5)+el(92, -352, 27, 30, NO))
def paire(t, lum, bercer=1.):
    """La mère, l'enfant contre elle, un bras autour de lui."""
    return mets(640, 1010, 1.42, mere(t, lum))+mets(478, 1010, 1.22, garcon(t, lum))+tr('M716 660Q664 800 560 806', NO, 48)+tr('M700 672Q650 780 566 784', lum, 5)
def pagegeante(t):
    s = fond(PC)+rect(-10, -10, 96, 1400, PF)+rect(-10, -10, 40, 1400, PN)
    s += dep(588, 196, mots('SHAKESPEARE', 104, NO))+tr('M150 246H1026M150 262H1026', NO, 5)
    y = 640; h = 10*S(t*2.4)                                     # la gravure : un navire dans la tempête
    s += mets(640, 552+h, 1, p('M-150 -10H156L112 62H-104Z', NO)+tr('M-40 -10V-236M54 -10V-200', NO, 9)+p('M-34 -226C30 -196 34 -120 -34 -84Z', BL)+p('M60 -192C112 -166 114 -100 60 -70Z', BF)+p('M-46 -220L-132 -40H-46Z', BF), 7*S(t*2.1))
    for j in range(5):
        Y = 600+j*46; s += p('M110 '+f'{Y}'+''.join(f'Q{110+i*116+58} {Y-40+8*S(t*3+i+j)} {110+i*116+116} {Y}' for i in range(8))+f'V{Y+60}H110Z', (VE, VF, BL, BF, BN)[j])
    return s+p('M-10 830H1100V1400H-10Z', PC)+rect(-10, 830, 96, 600, PF)+rect(-10, 830, 40, 600, PN)+''.join(rect(150, 868+i*40, (870, 800, 850, 560)[i], 9, PF) for i in range(4))
def nuit_feu(t, ld=0.):
    """Un grand disque de lumière dans le noir ; ld : le même, à Londres."""
    f = 8*S(t*9)+5*S(t*15.3) if ld < 1 else 0; a = teinte(NN, VF, ld); b = teinte(BN, VE, ld)
    return fond(a)+el(540, 690, 520+f*1.4*(1-ld), 520+f*1.4*(1-ld), b)+el(540, 690, 420+f*(1-ld), 420+f*(1-ld), PC)
def sol19(ld=0.): return p('M-10 1006C300 996 800 996 1100 1006V1400H-10Z', teinte(NN, VN, ld))
def lecture(t):
    """18 puis 19 : la page se tourne ; derrière elle, sa mère était là."""
    e = mix(1190, -150, douce(39.55, 40.2, t)); s = pagegeante(t)
    if t > 39.5:
        s2 = nuit_feu(t)+sol19()+mets(640, 1010, 1.42, mere(t, PA)); w = 210*S(PI*_f(39.5, 40.2, t))
        s += clip(f'M{e:.0f} -10H1100V1400H{e:.0f}Z', s2)+p(f'M{e:.0f} -10Q{e+w*1.2:.0f} 600 {e-w*.2:.0f} 1400H{e-w:.0f}Q{e-w*.3:.0f} 600 {e-w*.8:.0f} -10Z', PF)+p(f'M{e:.0f} -10Q{e+w*1.2:.0f} 600 {e-w*.2:.0f} 1400H{e-w*.45:.0f}Q{e+w*.6:.0f} 600 {e-w*.25:.0f} -10Z', PA)
    s += sol19() if e < -60 else p('M-10 1006C300 996 800 996 1100 1006V1400H-10Z', NN)
    if t > 39.5 and e < 760: s += clip(f'M{max(-10, e):.0f} -10H1100V1400H{max(-10, e):.0f}Z', mets(640, 1010, 1.42, mere(t, PA)))
    s += mets(478, 1010, 1.22, garcon(t, PF if t < 39.9 else PA))
    if t > 39.5 and e < 760: s += clip(f'M{max(-10, e):.0f} -10H1100V1400H{max(-10, e):.0f}Z', tr('M716 660Q664 800 560 806', NO, 48)+tr('M700 672Q650 780 566 784', PA, 5))
    return s
MAMAN = 43.35
RANGS = ((770, .80, (-40, 130, 950, 1130)), (900, 1.05, (30, 1060)), (1100, 1.46, (-60, 210, 880, 1160)), (1330, 1.95, (60, 540, 1030)))
def foule20(t, retour=0.):
    s = ''
    for r_, (y, k, X) in enumerate(RANGS):
        for i, x in enumerate(X):
            sg = 1 if x > 540 else -1; q = rampe(MAMAN+.10*(3-r_)+.03*i, MAMAN+.32+.10*(3-r_)+.03*i, t)*(1-rampe(44.72+.05*i, 45.2+.05*i, t)); Y = y+(1-sort(41.7+.1*r_, 42.5+.1*r_, t))*900+4*S(t*2+i*1.3+r_)
            inc = -7*q+(6*S(t*2.4+i*1.9+r_)*rampe(45.9, 46.4, t)); s += mets(x+sg*26*q*k, Y, k, g(f'scale({-sg} 1)', habitant(q, (VE, BC, VC, VE)[r_], (VF, BL, VE, VF)[r_], inc, 5*q, bas=600)))
    return s
def bocal(t):
    """John sous verre, au bout d'un câble."""
    s = tr('M0 -640V-2400', NO, 9)+rect(-64, -664, 128, 44, VN)+rect(-64, -664, 50, 44, VE)
    V = 'M-214 0V-420C-214 -560 -120 -630 0 -630C120 -630 214 -560 214 -420V0Z'
    s += p(V, VC)+clip(V, p('M70 -640H230V10H120Z', '#a9d3c6'))+mets(0, -26, 1.02, p(poly(lissage(john(1, 4), 8)), NN))+clip(V, p('M-176 -80V-410C-176 -500 -140 -556 -92 -582L-72 -556C-118 -526 -140 -484 -140 -410V-80Z', PC)+rect(158, -400, 14, 300, PC))+tr(V, BF, 11)
    return s+p('M-244 -30H244V26H-244Z', VN)+p('M-244 -30H244V-16H-244Z', VE)
def londres(t):
    """20 : la foule se détourne. 21 : elle se retourne, on lui descend une curiosité."""
    ld = rampe(41.45, 42.1, t); n = rampe(44.3, 44.6, t)
    if t < 44.05: s = nuit_feu(t, ld)+sol19(ld)+paire(t, teinte(PA, VC, ld))
    else:                                                       # la lumière se ferme sur eux, puis se rouvre pour lui
        q = 1-rampe(44.05, 44.52, t) if t < 44.6 else sort(44.66, 45.0, t); s = fond(teinte(VF, NN, n)); D = rond(540, 860-170*q, max(.1, 420*q))
        if t > 44.6: s += p(poly([(400, -10), (680, -10), (1010, 1010), (70, 1010)]), teinte(NN, BL, q))
        s += el(540, 860-170*q, 520*q, 520*q, VE if t < 44.6 else BC)
        so = p('M-10 1006C300 996 800 996 1100 1006V1400H-10Z', teinte(VN, BN, n))
        s += p(D, PC)+so if t >= 44.6 else so+clip(D, fond(PC)+so+paire(t, VC))
    if t > 44.8:
        u = t-44.85; y = mix(-60, 1040, sort(44.85, 45.95, t))+0; a = amorti(t-45.75, 3.2, 1.5, 6)+2.0*(1-sort(44.85, 45.95, t))*S(u*5); s += g(f'translate(540 {y:.1f}) rotate({a:.2f} 0 -900)', bocal(t))
    if t > 46.1:                                       # des éclairs d'appareils, dans la foule
        for i, (x, y, a) in enumerate(((170, 640, 46.35), (905, 700, 46.75), (330, 830, 47.1), (985, 560, 47.35))):
            u = t-a
            if 0 <= u < .22: r = 100*(1-u/.24); s += p(poly([(x+(r if j % 2 == 0 else r*.32)*C(j*PI/8), y+(r if j % 2 == 0 else r*.32)*S(j*PI/8)) for j in range(16)]), PC)
    return s+(foule20(t) if t > 41.7 else '')


# ------------------------------------------------------------ 22-23 · un lit, une fenêtre, le comprimé en guise de lune
CORPS = [(-96, 0, 1), (-116, -20), (-60, -44), (-86, -84), (-84, -150), (-44, -206), (-2, -232), (30, -224), (62, -198), (132, -186), (138, -164), (66, -150), (34, -128), (40, -70), (52, -20), (50, 0, 1)]
CHEF = [(-22, 14), (-26, -14), (-44, -40), (-38, -74), (-6, -94), (30, -92), (62, -104, 1), (48, -74), (46, -48), (50, -34, 1), (40, -18), (22, -6), (16, 14)]
def agenou(t, c=NN, lum=BC, pen=0.):
    sg = 2.2*S(t*15)*rampe(50.9, 51.2, t); return bord(poly(lissage(CORPS, 8)), c, lum, -4, 5)+g(f'translate(12 -222) rotate({30+22*pen+sg:.1f})', bord(poly(lissage(CHEF, 8)), c, lum, -4, 4))+tr('M22 -206L112 -176', c, 30)
def chambre(t):
    fin = rampe(49.1, 50.5, t); so = (1-rampe(48.9, 49.8, t)); r = 13*S(t*2.6)*so; j = rampe(50.75, 51.25, t); s = rect(-900, -900, 2900, 3200, teinte(NO, VE, j))
    ym = mix(330, 690, douce(48.4, 50.6, t)); V = 'M250 780V330C250 130 400 60 540 60S830 130 830 330V780Z'; cl = lambda a, b: teinte(a, b, fin)
    s += p(poly([(250, 780), (830, 780), (1500, 1900), (-420, 1900)]), cl(BN, teinte(NO, VE, j)))
    s += p('M218 800V330C218 100 388 24 540 24S862 100 862 330V800Z', cl(VF, VN))+clip(V, fond(cl(BL, BN))+p('M0 640C300 560 500 700 1100 600V900H0Z', cl(BF, NO))+disque(540, ym, 150, cl(PC, VC), cl(BC, BF))+rainure(540, ym, 150, cl(PF, VE)))
    s += tr('M540 60V780M250 400H830', NO, 16)+rect(196, 780, 688, 34, cl(VE, VF))
    # le lit traverse l'image ; le drap est une colline claire
    s += p('M985 640C1040 640 1060 690 1060 740V1190H1000V760H960V690C960 660 966 640 985 640Z', VN)+rect(60, 900, 40, 290, VN)+rect(60, 1080, 1000, 60, VN)+rect(80, 1000, 950, 92, cl(PF, BC))
    s += p(forme([(760, 1004), (756, 930), (800, 896), (900, 890), (985, 906), (996, 960), (980, 1008)]), cl(PC, VC))+p(forme([(790, 1004), (850, 960), (930, 950), (990, 966), (984, 1008)]), cl(PF, VE))
    # elle : le visage vers le haut, les cheveux sur l'oreiller
    s += p(forme([(842, 938), (850, 890), (884, 862), (930, 866), (956, 900), (950, 942), (905, 958)]), NO)+el(962, 936, 32, 26, NO)
    s += p('M764 948C778 930 790 918 796 900C800 886 812 878 822 874L828 856L842 866C856 860 878 864 890 876C900 900 890 934 860 946C830 956 800 960 764 962Z', cl(PEAU, VC))+tr('M848 880Q858 888 866 884', NO, 5)+tr('M806 896Q812 900 818 896', PEAUF, 5)
    D = f'M70 1096V1000C120 {940-r*.2:.0f} 170 900 220 {902-r*.3:.0f}C300 {906-r*.4:.0f} 380 {936-r*.6:.0f} 470 {916-r:.0f}C560 {880-r*1.5:.0f} 640 {862-r*1.7:.0f} 700 {880-r*1.2:.0f}C750 {898-r*.5:.0f} 800 930 812 962L806 1010C760 1030 740 1060 760 1128H70Z'
    s += p(D, cl(PC, VC))+clip(D, p(f'M220 902C260 980 230 1060 250 1130H150C160 1040 170 960 220 902ZM470 {916-r:.0f}C450 1000 500 1060 480 1130H380C420 1050 430 980 470 {916-r:.0f}ZM700 {880-r:.0f}C700 960 660 1040 690 1130H600C610 1040 650 940 700 {880-r:.0f}Z', cl(PF, VE)))
    return s+p('M-900 1190H2000V2300H-900Z', teinte(NN, VF, j))+p('M-900 1190H2000V1198H-900Z', teinte(cl(BF, BN), VC, j))
def deuil(t):
    k = douce(50.62, 51.35, t); z = mix(1.0, .74, k)*(1+.03*_f(48.0, 50.6, t)); X, Y = mix(540, 600, k), mix(680, 1000, k); s = chambre(t)
    s += mets(664, 1214, 1.30, agenou(t, NN, BC, rampe(49.3, 50.2, t)))
    s = g(f'translate({mix(540, 545, k):.1f} {mix(680, 640, k):.1f}) scale({z:.4f}) translate({-X:.1f} {-Y:.1f})', s)
    if t > 50.7:                                                # ils le regardent, la tête penchée du même côté
        for i, (x, y, kk, sg, c, o) in enumerate(((215, 1060, 1.15, 1, BL, BF), (872, 1060, 1.15, -1, BL, BF), (10, 1130, 2.2, 1, VC, VE), (1082, 1150, 2.2, -1, VC, VE), (545, 1300, 1.5, 1, VC, VE))):
            q = sort(50.8+.10*(i//2), 51.5+.10*(i//2), t); a = 15*rampe(51.65, 51.95, t)-28*rampe(52.1, 52.42, t); s += mets(x-sg*(1-q)*620, y+3*S(t*2+i), kk, habitant(0, c, o, a, bas=420))
    return s


# ------------------------------------------------------------ 25 · une façade noire, une fenêtre allumée, la pluie de comprimés
import pilotes as PI_
def immeuble(t):
    k = _f(55.0, 57.1, t); cam = Cam((-.6, 1.4, -4.2), -50+5*k, 6, f=1900, roulis=-9); H = 60; s = fond(VE)+p('M-10 -10H1100V300C760 160 420 420 -10 260Z', VC)
    q = cam.pt((10.6, 24, 9)); s += cam.flanc(8.5, -3, 34, 1, 14, BL)+cam.face([(4.6, -3, 2.6), (4.6, H, 2.6), (4.6, H, 12), (4.6, -3, 12)], BF)+cam.cote(-16, 4.6, -3, H, 2.6, NO)
    for e in range(20):
        for i in range(-7, 3):
            x, y = i*1.9, 1.2+e*2.7
            if i == 0 and e == 3: continue
            s += cam.cote(x-.52, x+.52, y, y+1.6, 2.59, NN)+cam.cote(x-.60, x+.60, y-.16, y, 2.5, BF if (i*5+e*3) % 11 else BL)
        s += cam.flanc(4.61, 1.2+e*2.7, 2.8+e*2.7, 3.6, 4.8, BN)+cam.flanc(4.61, 1.2+e*2.7, 2.8+e*2.7, 6.2, 7.4, BN)
    y = 9.3; W_ = lambda P, c, z=2.55: cam.face([(a, y+b, z) for a, b in P], c)
    s += W_([(-.92, -.10), (.92, -.10), (.92, 2.1), (-.92, 2.1)], VF, 2.57)+W_([(-.80, 0), (.80, 0), (.80, 1.98), (-.80, 1.98)], PC)
    v = .05*S(t*9); b = rampe(55.0, 55.5, t)
    J = lissage([(-.34, -.1, 1), (-.36, .52), (-.30, .86), (-.10, .98), (-.12, 1.10), (-.20, 1.26), (-.10, 1.50), (.10, 1.56), (.26, 1.50), (.44+v, 1.62, 1), (.34, 1.40), (.50+v, 1.32, 1), (.24, 1.22), (.14, 1.08), (.12, .98), (.30, .86), (.38, .52), (.36, -.1, 1)], 8)
    s += W_([(-1.05, -.22), (1.05, -.22), (1.05, 0), (-1.05, 0)], PA, 2.3)+W_(J, NN, 2.45)
    bx, by, a = .98, mix(1.1, .72, b), mix(.2, -1.0, b)+v; R = lambda P: [(bx+u*C(a)-w*S(a), by+u*S(a)+w*C(a)) for u, w in P]
    for dy in (.80, .56): s += W_([(.10, dy+.08), (.14, dy-.10), (bx-.06, by-.02), (bx-.02, by+.14)], NN, 2.4)
    s += W_(R([(-.34, -.30), (.34, -.30), (.34, .30), (-.34, .30)]), PF, 2.35)+W_(R([(-.34, -.05), (.34, -.05), (.34, .09), (-.34, .09)]), VF, 2.34)
    L = []
    for i, c in enumerate(PI_.PLUIE):
        u = t-c['t0']-.12
        if u < 0: continue
        q = np.array([1.15+c['x']-1.55+c['vx']*.75*u, y+.6+c['v0']*u-4.6*u*u, 2.2+c['vz']*1.75*u]); n = np.array([C(c['a']+c['w']*u), .5*c['b']+.4, S(c['a']+c['w']*u)])
        if cam.z(q) > .4 and q[1] > -4: L.append((cam.z(q), q, n))
    L.sort(key=lambda x: -x[0]); s += ''.join(comprime(cam, q, n, .17, .34, (PC, PF, PN)) for _, q, n in L)
    e = rampe(56.55, 57.14, t)**2                               # l'un d'eux vient sur nous et prend tout le cadre
    if e > 0: s += dep(0, 0, pastille_(mix(640, 540, e), mix(120, 560, e), zoom(14, 1150, _f(56.55, 57.14, t)), 1.15*(1-e), .5*(1-e), 3*(1-e)))
    return s
def pastille_(*a, **k):
    from suite import pastille
    return pastille(*a, **k)


# ------------------------------------------------------------ 26 à 28 · une seule salle immense ; on finit derrière John, qui cache le disque
ZF, XJ, ZJ = 22., -.95, 13.2
def cam26(t):
    z = mix(18.9, -5.5, douce(57.10, 58.05, t))+1.0*_f(57.6, 59, t)+(ZJ-4.4+4.5)*douce(58.55, 60.0, t)+2.58*douce(61.0, 63.2, t)+.10*max(0, min(t, 63.95)-59.95); x = XJ*douce(60.9, 62.6, t)
    return Cam((x, mix(mix(4.9, 1.9, douce(57.1, 58.05, t)), 1.05, douce(60.9, 63.0, t)), z), 0, 0, f=1000)
def administrateur(cam, t):
    """Assis derrière son bureau, noir contre la baie ; il ouvre les bras."""
    o = rampe(59.2, 59.9, t)*(1-rampe(61.0, 61.4, t)); m = .06*S(t*3.1)*o; z = ZF-3; F = lambda P, c, dz=0: cam.face([(x, y, z+dz) for x, y in P], c)
    s = F(lissage([(-.62, .9, 1), (-.62, 1.62), (-.50, 1.94), (-.16, 2.06), (.16, 2.06), (.50, 1.94), (.62, 1.62), (.62, .9, 1)], 8), NN)+F(lissage([(-.13, 2.0), (-.15, 2.16), (-.27, 2.32), (-.27, 2.56), (-.14, 2.74), (.14, 2.74), (.27, 2.56), (.27, 2.32), (.15, 2.16), (.13, 2.0)], 8), NN)
    s += F([(-.09, 2.0), (.09, 2.0), (0, 1.62)], VC, -.02)+F([(-.03, 1.98), (.03, 1.98), (.05, 1.70), (0, 1.62), (-.05, 1.70)], BL, -.03)
    for sg in (-1, 1):
        c, h = (sg*mix(.74, 1.02, o), mix(1.18, 1.42, o)), (sg*mix(.40, 1.52, o), mix(1.16, 1.98+m, o)); k = 1000/cam.z((0, 1, z))
        s += fil([cam.pt((sg*.50, 1.80, z)), cam.pt((*c, z)), cam.pt((*h, z))], NN, .25*k)+el(*cam.pt((*h, z)), .12*k, .12*k, PEAU)
    s += cam.cote(-2.5, 2.5, 0, 1.12, z-.8, BN)+cam.cote(-2.7, 2.7, 1.0, 1.16, z-.85, VE)+cam.cote(-2.3, -.15, .15, .86, z-.81, NO)+cam.cote(.15, 2.3, .15, .86, z-.81, NO)
    return s
def marcheur(cam, x, z, t, s, h, n):
    """De dos, en marche : le corps monte et descend, une jambe se lève."""
    X, Y = cam.pt((x, 0, z)); k = 1000*h/cam.z((x, 1, z)); return '' if cam.z((x, 1, z)) < .5 else mets(X, Y-abs(S(t*8))*.02*k*n, k, s)
def salle26(t, seul=False):
    cam = cam26(t); z0 = cam.o[2]; or_ = rampe(62.0, 63.0, t); s = fond(NN); c = lambda a, b: teinte(a, b, or_); L = 6.
    s += cam.cote(-L, L, 0, 17, ZF, NO)
    A = lambda w, h, z, y0=0: [(w, y0, z)]+[(w*C(a), h+w*S(a), z) for a in np.linspace(0, PI, 30)]+[(-w, y0, z)]
    baie = poly(cam.pol(A(4.1, 7.2, ZF-.05, .9))); s += cam.face(A(4.45, 7.2, ZF-.02, .6), VF)
    dx, dy = cam.pt((mix(0, XJ*.45, or_), 4.9, ZF)); dr = 1000*2.35/(ZF-z0)
    ec = max([0]+[math.exp(-(t-a)*7) for a in (63.0, 63.22) if t >= a]); v = fond(teinte(c(VE, BN), VC, ec))+el(dx, dy, dr*1.22, dr*1.22, c(VC, BL))+el(dx, dy, dr, dr, PC)
    r = random.Random(6)
    for i in range(-7, 8): h = 1.5+1.5*((i*i*3+i) % 4)/3; v += cam.cote(i*.62-.24, i*.62+.24, .9, .9+h, ZF-.01, c(VF if i % 2 else BL, NO if i % 2 else BN))
    if or_ > 0: v += tr(''.join(f'M{(i*97+t*520) % 1240-80:.0f} {(i*211+t*1500) % 1500-80:.0f}l-20 74' for i in range(60)), teinte(BL, VC, or_), 3.6, or_)
    s += clip(baie, v)+cam.cote(-.09, .09, .9, 11.3, ZF-.1, NO)+cam.cote(-4.1, 4.1, 6.9, 7.1, ZF-.1, NO)
    s += cam.plat(-L, L, 0, z0, ZF, NN)+cam.face([(-4.0, .01, ZF), (4.0, .01, ZF), (4.0, .01, z0), (-4.0, .01, z0)], c(BN, NO))+cam.face([(-1.6, .02, ZF), (1.6, .02, ZF), (1.6, .02, z0), (-1.6, .02, z0)], c(VE, BL))
    for i in range(9, -1, -1):                                 # les piliers, noirs, un filet de lumière sur l'arête
        z = -4.5+i*2.8
        for sg in (-1, 1): s += cam.flanc(sg*4.4, 0, 30, z, z+1.0, c(BL, BF))+cam.cote(*sorted((sg*4.4, sg*9)), 0, 30, z, NN if i % 2 else NO)+cam.cote(*sorted((sg*4.4, sg*4.47)), 0, 30, z-.01, c(VC, BC))
    if t > 57.25: s += administrateur(cam, t)
    if t > 57.25 and not seul:                                  # seul : la salle sans John, quand sa silhouette devient le phare
        w = rampe(57.4, 57.6, t)*(1-rampe(59.0, 59.35, t)); zj = mix(5.4, ZJ, _f(57.4, 59.25, t)**.9 if t < 59.25 else 1); P = []
        J = lissage(john(1, 7*S(t*3)+9*or_), 8); lj = c(VC, PC)
        if t < 60.2:
            for sg in (-1, 1): P.append((min(zj, 11.6)+.15, XJ+sg*mix(1.0, 2.35, rampe(58.8, 59.6, t)), debout(VF, VN), .00198))
        for z, x, d, h in sorted(P, key=lambda q: -q[0]): s += marcheur(cam, x, z, t+x, d, h, w)
        X, Y = cam.pt((XJ, .02, zj)); k = 1000*1.75/420/cam.z((XJ, 1, zj)); oo = poly([(X+x*k*(1+.25*(-y/420)), Y+(-y/420)*k*600) for x, y in J])
        s += p(oo, NN)+mets(X, Y-abs(S(t*8))*8*k*w, k, bord(poly(J), NN, lj, 0, 4 if k < 1.4 else 3))
    return s
FIN28 = lambda: cam26(63.95)
def geant():
    """Place exacte de John à la fin du 28 : x, pieds, échelle."""
    cam = FIN28(); X, Y = cam.pt((XJ, .02, ZJ)); return X, Y, 1000*1.75/420/cam.z((XJ, 1, ZJ))


# ------------------------------------------------------------ 34 à 36 · du fond du phare : la porte ouverte, son livre ; la lumière devient le comprimé
_PO = [(-150, 0, 1), (-150, -330), (-128, -420), (-70, -478), (0, -496), (70, -478), (128, -420), (150, -330), (150, 0, 1)]
_RD = [(190*S(a), -248-190*C(a)) for a in np.linspace(0, 2*PI, 40, endpoint=False)]
def ouvert(t):
    """Le livre de Shakespeare, tombé ouvert dans la lumière ; le vent tourne une page."""
    s = p('M-250 26L-196 -92L-6 -70L190 -96L256 18L4 62Z', BF)+p('M-232 14L-184 -96L-4 -72L2 46Z', PC)+p('M238 8L180 -100L-4 -72L2 46Z', PA)+dep(-106, -52, g('skewX(-14) scale(1 .7) rotate(6)', mots('SHAKESPEARE', 18.5, NO)))
    s += ''.join(tr(f'M{-196+i*3} {-22+i*13}L{-34+i*2} {-2+i*13}', PN, 4) for i in range(3))+''.join(tr(f'M34 {-46+i*19}L{184+i*10} {-72+i*20}', PN, 4) for i in range(4))
    a = PI*(.12+.76*rampe(74.55, 75.35, t)); x, y = 190*C(a), 150*S(a); return s+p(f'M-4 -72L2 46Q{x*.5+20*S(a):.0f} {30-y*1.1:.0f} {x*1.18:.0f} {12-y:.0f}L{x*.96:.0f} {-98-y:.0f}Q{x*.4+10*S(a):.0f} {-90-y*1.05:.0f} -4 -72Z', PC if a < PI/2 else PF)
def dedans(t):
    k = rampe(75.42, 76.02, t); s = fond(NN); X, Y = 540, 800; m = rampe(75.30, 75.62, t)
    F = clip('M390 800H690L1010 1400H70Z', fond(VC)+p('M540 800H690L1010 1400H640Z', VE))
    for i in range(9): F += p(f'M{-10} {830+i*i*8+i*14}H1100V{836+i*i*8+i*14}H-10Z', NN, op=.9)     # les lattes
    for x in (180, 900): F += ''
    st = ''.join(p(f'M{-10} {760-i*92}L{250-i*22} {742-i*92}V{762-i*92}L-10 {784-i*92}Z', NO) for i in range(9))+p('M838 420V250C838 214 902 214 902 250V420Z', BN)
    D = [(-104, .30, 0), (-44, .36, 1), (28, .33, 0), (92, .35, 1)]
    foule = clip(f'M{X-150} {Y}V{Y-330}C{X-150} {Y-560} {X+150} {Y-560} {X+150} {Y-330}V{Y}Z', ''.join(mets(X+x+(-1 if x < 0 else 1)*330*m, Y+6, k_*1.0, p(_EPD, NO)) for x, k_, _ in D))
    omb = ''.join(p(poly([(X+x-30, 802), (X+x+30, 802), (X+x*2.1+62, 1090), (X+x*2.1-62, 1090)]), VF)+el(X+x*2.2, 1092, 44, 40, VF) for x, _, _ in D)
    s += noir(st+F+omb+mets(560, 1230, 1.32, ouvert(t)), m)
    a, b = contour(lissage(_PO, 10), 110), contour(_RD, 110); d = dep(X, Y, p(poly(mix(a, b, k)), PC)) if k > 0 else dep(X, Y, p(poly(lissage(_PO, 10)), PC))
    s += (dep(X, Y, p(poly(lissage([(x*1.12, y*1.05, *q) for x, y, *q in _PO], 10)), noir(BF, m) if m else BF)) if m < 1 else '')+d+(foule if m < 1 else '')
    return s
_EPD = forme([(-60, 0, 1), (-70, -330), (-128, -380), (-140, -560), (-118, -700), (-60, -740), (-26, -752), (-30, -790), (-56, -820), (-56, -880), (0, -926), (56, -880), (56, -820), (30, -790), (26, -752), (60, -740), (118, -700), (140, -560), (128, -380), (70, -330), (60, 0, 1), (10, 0, 1), (4, -300, 1), (-4, -300, 1), (-10, 0, 1)])
def main(lum=PC):
    """Une main ouverte, paume vers le haut, vue de côté ; creux de la paume en (0, 0). La manche vient de la droite."""
    m = forme([(-330, -52), (-300, -66), (-226, -30), (-140, 6), (-40, 30), (60, 26), (150, -8), (236, -30), (420, -20), (420, 150), (250, 146), (130, 158), (0, 148), (-120, 104), (-236, 44), (-318, -14)])
    s = p(m, PEAUF)+clip(m, dep(-6, -34, p(m, PEAU)))+''.join(tr(f'M{a} {b}Q{a+70} {b+44} {a+150} {b+62}', PEAUF, 7) for a, b in ((-262, 2), (-196, 44)))
    s += p(forme([(150, 40), (90, -10), (62, -84), (92, -122), (132, -96), (170, -36), (260, 0), (250, 70)]), PEAUF)+p(forme([(160, 30), (104, -14), (74, -84), (94, -112), (124, -88), (160, -26), (250, 6), (240, 56)]), PEAU)
    return s+p('M330 -74L900 -130V260L330 206Z', VE)+p('M330 90L900 100V260L330 206Z', VF)+p('M318 -84H372V216H318Z', VC)
def offre(t):
    u = t-76.05; from_ = rampe(76.02, 76.7, t); from usine import rang
    s = noir(rang(.95+u*.10)[0], mix(1, .62, from_)); q = rampe(76.05, 76.7, t); h = sort(76.25, 77.05, t); y = mix(552, 612, q)+7*S(u*1.9)*q
    s += dep(mix(900, 0, h), mix(260, 0, h)+7*S(u*1.9), mets(560, 850, 1.12, main())) if h > 0 else ''
    return s+pastille_(540, y, mix(190, 214, q), .34*q, .62*q, .5*(1-q)+.35, (PC, teinte(PC, PF, q), teinte(PC, PN, q)))
