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


# ------------------------------------------------------------ 3 · une haie de gens pareils, un seul marche entre eux vers la lumière
def alignes(t):
    k = rampe(3.62, 3.98, t); u = t-3.6; L = 1-rampe(5.25, 5.86, t); cam = Cam((.35, 1.62, -1.5+.42*u), 0, -1.2, f=1000, cy=mix(680, 610, douce(3.7, 4.7, t))); s = fond(NN); ap = rampe(3.75, 4.25, t)
    X, Y = cam.pt((0, 2.1, 34)); X, Y = mix(540, X, ap), mix(680, Y, ap); R = mix(326, 300, ap); fe = rampe(5.2, 5.86, t)
    s += noir(raies(-40, 1120, 0, Y+60, 74, NO)+traits(4, 0, 1080, 0, 520, 40, BN, (30, 90), 90, 3), 1-ap*L)
    rr = R*(1-fe); s += el(X, Y, rr*1.30, rr*1.30, teinte(NN, BN, ap))+el(X, Y, rr*1.14, rr*1.14, teinte(NN, BL, ap))+el(X, Y, min(rr, mix(60, R, sort(3.62, 3.86, t))), min(rr, mix(60, R, sort(3.62, 3.86, t))), PC)
    if ap <= 0: return s
    y0 = cam.pt((0, 0, 34))[1]; sol = rect(-10, y0, 1100, 1000, NN)+cam.plat(-1.22, 1.22, 0, -1, 34, BF)+cam.plat(-1.02, 1.02, .002, -1, 34, BC)
    for z in np.arange(-1, 34, 1.1): sol += cam.plat(-6, 6, .004, z, z+.035, NN)
    s += noir(sol, 1-ap*L)
    zj = 6.2+1.15*max(0, u-.4); P = []
    for i in range(13):
        for sg in (-1, 1): P.append((1.6+i*1.75, sg*1.75, sg, i))
    P.append((zj, 0, 0, 0))
    for z, x, sg, i in sorted(P, reverse=True):
        d = cam.z((x, 0, z))
        if d < .55: continue
        a, b = cam.pt((x, 0, z)); kk = 1000/d
        if sg:                                                    # de près, presque noirs ; un filet de lumière du côté du disque
            q = rampe(4.55+.05*i, 4.85+.05*i, t); ob = min(1, max(.12, .82-i*.075)); f = noir(debout(VE, VF, q, -5*q), max(ob, 1-ap*L)); s += mets(a, b, 1.80*kk/936, g(f'scale({-sg} 1)', f))
        else:
            m = abs(S(t*7.4)); kj = 1.78*kk/420; J = lissage(john(1, 10+5*S(t*5)), 6); s += p(poly([(a+x_*kj*(1+.9*(-y_/420)), b+(-y_/420)*kj*760) for x_, y_ in J]), NN, op=ap*L)+mets(a, b-5*kj*m, kj, john_fig(1, 12+6*S(t*5), NN, teinte(NN, PC, L), t=t, dx=2.5, dy=4, col=teinte(NN, BC, L)))
    return s+noir(rais([(X-120, Y), (X+120, Y), (1500, 1400), (-420, 1400)], VC, .07), 0) if L > .5 else s
def roue_soleil(t, roue):
    """La roue rouge se remplit de lumière : elle devient le disque."""
    k = rampe(3.72, 3.94, t); return '' if k >= 1 else noir(roue, k, PC)


# ------------------------------------------------------------ 9 à 11 · la salle : un livre, une rose, un haut-parleur au mur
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
RX, RY = 604, 430
def grandlivre(t):
    s = ''
    for sg in (1, -1):
        X = lambda x: x if sg > 0 else 1120-x; xs = np.linspace(-420, 560, 60); H = [colline(x)[0] for x in xs]
        s += p(poly([(X(-420), 1450), (X(-420), 1330), (X(560), 1290), (X(560), 1450)]), BF)
        s += p(poly([(X(x), y) for x, y in zip(xs, H)]+[(X(560), 1290), (X(-420), 1330)]), PA if sg > 0 else PF)
        for i in range(1, 15): u = i/15; s += fil([(X(x), mix(y, 1290+40*(560-x)/980, u)) for x, y in zip(xs, H)], PF if sg > 0 else PN, 3.4 if i % 3 else 7)
        s += fil([(X(x), y) for x, y in zip(xs, H)], PC, 13 if sg > 0 else 7)
    s += p('M-424 1330L560 1290L1544 1330L1530 1378L560 1342L-410 1378Z', BF)+p('M-424 1330L560 1290L1544 1330L1541 1340L560 1302L-421 1340Z', BC)
    return s
    s += p('M-10 1312C300 1300 480 1286 560 1286S860 1300 1100 1312V1400H-10Z', BN)+p('M-10 1312C300 1300 480 1286 560 1286S860 1300 1100 1312V1322C860 1310 640 1298 560 1298S300 1310 -10 1322Z', BC)
    return s
def rosier(t, penche=0., eteinte=False):
    """La rose, plus fouillée : nervures, épines, feuilles, un côté dans l'ombre."""
    b = 5*S(t*1.5)+penche; s = tr(f'M0 0C-26 -150 {30+b*.4:.0f} -330 {b:.0f} -480', NO, 25)+tr(f'M0 0C-26 -150 {30+b*.4:.0f} -330 {b:.0f} -480', VN, 17)+tr(f'M-4 -10C-30 -150 {26+b*.4:.0f} -330 {b-4:.0f} -476', VF, 4)
    for x, y, sg in ((-14, -120, -1), (2, -210, 1), (8, -300, -1), (12, -385, 1)): s += p(f'M{x} {y}l{sg*30} -22l{-sg*24} 40Z', VN)
    for x, y, sg, k, a in ((-12, -150, 1, 1.5, 8), (4, -250, -1, 1.35, -4), (12, -350, 1, .95, -14)):
        s += mets(x+b*(-y/480)*.5, y, k*sg, p('M0 0C20 -50 78 -66 128 -38C108 8 50 26 0 0Z', VF)+p('M0 0C40 -16 84 -30 128 -38C108 8 50 26 0 0Z', VN)+tr('M4 -2Q60 -22 116 -36', NO, 4)+tr(''.join(f'M{20+i*20} {-6-i*5}l{8+i} {-20+i*2}M{26+i*20} {-8-i*5}l{16-i} {12-i*2}' for i in range(5)), NO, 2.6), a*sg+3*S(t*1.8+x), k)
    f = p('M-60 20C-50 52 -22 62 0 62C22 62 50 52 60 20L96 48L52 38L28 74L0 60L-30 78L-52 38L-98 46Z', VN)
    f += p(forme([(-60, 26), (-138, -4), (-166, -70), (-128, -132), (-44, -168), (56, -168), (136, -128), (166, -66), (134, 0), (58, 28), (0, 36)]), PF)
    f += p(forme([(-150, -110), (-182, -56), (-150, 14), (-64, 46), (6, 30), (-44, -8), (-92, -70)]), PA)+p(forme([(150, -106), (182, -48), (138, 22), (46, 50), (-16, 26), (58, -8), (94, -58)]), PC)
    f += p(forme([(-96, -96), (-88, -34), (-30, 8), (34, 6), (90, -38), (96, -100), (44, -140), (-44, -142)]), PN)+p(forme([(-104, -106), (-76, -134), (-24, -120), (28, -90), (68, -34), (26, 4), (-32, 2), (-84, -40)]), PA)
    f += p(forme([(104, -112), (70, -144), (4, -142), (-34, -116), (16, -104), (50, -74), (58, -32), (92, -56)]), PC)+p(forme([(-50, -110), (-14, -132), (38, -124), (52, -92), (22, -68), (-26, -74)]), PN)+p(forme([(-40, -106), (-8, -122), (26, -116), (34, -94), (8, -80), (-24, -84)]), PF)+tr('M-20 -100Q2 -116 18 -98Q10 -88 -2 -94', PN, 5)
    f += tr('M-150 -60Q-128 0 -70 24M-128 -76Q-108 -22 -62 2M148 -56Q120 4 60 26M126 -70Q108 -14 58 6M-72 -92Q-58 -40 -20 -18M-46 -96Q-34 -58 -4 -36M78 -112Q50 -128 22 -128', PN, 3)
    return s+mets(b, -500, 1, f, b*.5)
def hautparleur(t, cri=0.):
    """Au mur, de trois quarts : un cornet noir, un filet de lumière. Il regarde en bas à droite."""
    h = 1+.022*S(t*61)*cri; s = p('M-210 -170H-168V40H-210Z', NO)+p('M-172 -92L-86 -40L-96 -16L-178 -62Z', NO)
    c = p('M-128 -34L-66 -48C-10 -52 58 -96 104 -170L176 150C112 104 36 66 -40 46L-116 38Z', '#101a33')+p('M-66 -48C-10 -52 58 -96 104 -170L112 -136C66 -62 -4 -22 -72 -16Z', VN)+p('M-128 -34L-104 -39L-92 40L-116 38Z', VF)+tr('M-40 -44L-22 48M20 -64L46 72', NO, 5)
    c += g('translate(140 -10) rotate(-13)', el(0, 0, 60, 168, VE)+el(5, 0, 53, 156, NN)+el(8, 2, 44, 134, VN)+el(12, 4, 33, 104, BN)+el(16, 6, 21, 68, NN)+el(17, 6, 9, 26, VF)+tr('M-32 -96Q-46 -30 -42 40', VC, 5))
    return s+g(f'scale({h:.3f})', c)
BEBES = [(120, 0, .86), (-40, 2.1, .8), (-230, 4., .84), (330, 5.1, .8), (900, 1., .84), (1090, 3.2, .8), (1290, 5., .86)]
LX, LY, LK = 604, 1140, .62
def salle9(t, cri=0., nuit=0.):
    """cri : la sirène hurle ; nuit : il ne reste qu'une lueur."""
    k = douce(20.62, 21.1, t)*(1-rampe(22.0, 22.3, t)); u = t-18.0; s = p('M-600 -600H1700V2000H-600Z', NN)
    fo = raies(-20, 1100, -10, 930, 58, NO)+traits(7, 0, 1080, 40, 880, 46, BN, (24, 80), 90, 3)+rect(-10, 846, 1100, 16, BN)+rect(-10, 862, 1100, 70, '#101a33')+rect(-10, 930, 1100, 480, NO)+lattes(932, 640, NN, 190, 3.4, w=5, joints=12)
    # la haute fenêtre, coupée par le cadre, et la lumière qui en tombe
    fo += p('M790 700V210C790 60 890 -40 1010 -40H1100V700Z', BN)+p('M818 676V214C818 84 904 -10 1012 -10H1100V676Z', teinte(BL, BF, nuit))+p('M818 676V470L1100 330V676Z', teinte(VE, BL, nuit))+tr('M958 -10V676M818 330H1100M818 520H1100', BN, 13)+rect(772, 696, 330, 24, VN)
    s += fo; lum = VC if not nuit else BC; op = .20 if not nuit else .13
    s += rais([(818, 90), (1100, -10), (1100, 676), (820, 1400), (-260, 1400)], lum, op)+rais([(818, 330), (1100, 200), (1100, 520), (640, 1400), (60, 1400)], lum, op*.8)
    pen = (-46*cri+7*S(t*41)*cri) if cri else 0; W9 = mets(604, 984, 1.06, rosier(t, pen))
    W9 += g(f'translate({LX} {LY}) scale({LK}) translate(-560 -1310)', el(560, 1352, 1010, 44, NN)+grandlivre(t))
    # les bébés : chacun a son pas
    for i, (x0, f0, kb) in enumerate(BEBES):
        sg = 1 if x0 < 560 else -1; d = 92*u if t < 20.95 else 92*2.95-(250*(t-20.95) if t < 22.1 else 250*1.15+120*(t-22.1)); x = x0+sg*d; x = min(x, 500-40*(i % 2)) if sg > 0 else max(x, 640+40*(i % 2)); av = sg if t < 20.95 else -sg; y, a = colline(x)
        W9 += g(f'translate({LX+(x-560)*LK:.1f} {LY+(y+4-1310)*LK:.1f}) rotate({a:.1f}) scale({kb*LK*av:.3f} {kb*LK:.3f})', bebe(f0+d/(33*kb), VC if i % 3 else BC, VE if i % 3 else BL))
    if nuit:
        for a_, b_ in ((PC, VC), (PA, BC), (PF, BL), (PN, BF), (PEAU, BC), (PEAUF, BL)): W9 = W9.replace(a_, b_)     # la même gravure, tirée en bleu
    s += W9
    if t > 22.2:
        for i in range(7):                                       # les pétales tombent un à un
            q = t-(22.45+i*.22)
            if q > 0: xs = (300, 800, 160, 700, 960, 420, 560)[i]; q_ = min(1, q/1.15); X, Y = LX+(xs-560)*LK, LY+(colline(xs)[0]-6-1310)*LK; s += mets(mix(RX-70+i*24, X, q_)+40*S(q_*7+i)*(1-q_), mix(RY+40, Y, q_**1.4), .72, petale_(1, 6*q_+i if q_ < 1 else 0), 24*S(q_*6+i))
    s += rais([(-10, -10), (520, -10), (-10, 1120)], NN, .55)+rais([(1090, 760), (1090, 1400), (700, 1400)], NN, .5)     # l'ombre mange deux coins
    s += poussiere(t, 300, 1000, 150, 1150, 26, VC if not nuit else BC)
    if nuit: s = noir(s, .30*nuit, NN)
    s = g(f'translate({540-90*k:.1f} {680+150*k:.1f}) scale({1+.02*_f(18.4, 20.6, t)+.13*k:.4f}) translate(-540 -680)', s)
    # le haut-parleur est au premier plan : quand on s'en approche il grandit plus vite que le reste
    hx, hy, hk = mix(176, 250, k), mix(196, 330, k), mix(.70, 1.95, k)
    if cri:
        ax, ay = hx+165*hk, hy-10*hk
        for j, (w0, w1, o) in enumerate(((130, 720, .20), (92, 470, .26), (50, 240, .42))): b = 1+.10*S(t*44+j*2); s += rais([(ax-20*hk, ay-w0*hk*.9), (1500, 1360-w1*b*1.6), (1500, 1360+w1*b), (ax-60*hk, ay+w0*hk*.95)], PC, o*cri)
        for j in range(5):
            q = ((t-21.05)*2.3+j/5) % 1; dx, dy = ax+q*1000, ay+q*760; rr = (120+430*q)*1.0; s += g(f'translate({dx:.0f} {dy:.0f}) rotate(37)', tr(f'M{-rr*.10:.0f} {-rr:.0f}Q{rr*.42:.0f} 0 {-rr*.10:.0f} {rr:.0f}', PC, 5+13*(1-q), cri*(1-q)*.9))
    return s+mets(hx, hy, hk, hautparleur(t, cri))
def jardin(t):
    s = salle9(t, 0, rampe(22.1, 22.3, t))
    if t > 18.75: return s
    return noir(s, 1-rampe(18.17, 18.6, t), PC)                 # on sort de la lumière, les yeux s'habituent
def sirene(t): return salle9(t, rampe(21.03, 21.12, t)*(1-rampe(22.0, 22.25, t)))
def petale_(k, tour):
    from enfance import petale
    return petale(k, tour)


# ------------------------------------------------------------ 18-19 · une maison de terre, un feu ; il lit, sa mère sort de l'ombre
def flammes(t, k=1.):
    s = ''
    for i, (x, h, c) in enumerate(((-70, 120, PN), (60, 130, PN), (-34, 190, PF), (34, 170, PF), (0, 210, PA), (-14, 130, PC), (22, 100, PC))):
        h = h*(1+.16*S(t*7+i*1.7)); w = 14*S(t*5.1+i*2.2); b = 46 if i < 5 else 26; s += p(f'M{x-b} 0C{x-b-8} {-h*.35:.0f} {x-b*.3+w:.0f} {-h*.55:.0f} {x+w*1.6:.0f} {-h:.0f}C{x+b*.4+w:.0f} {-h*.6:.0f} {x+b+6} {-h*.3:.0f} {x+b} 0Z', c)
    return mets(0, 0, k, s+g('rotate(8)', rect(-130, -16, 250, 34, NN)+tr('M-110 -4H60', BN, 4))+g('rotate(-9)', rect(-120, -12, 250, 34, NO)+tr('M-90 0H100', BN, 4)+el(130, 5, 9, 17, PN)))
def livre_ouvert(k=1.): return mets(0, 0, k, p('M-66 -30L-2 0L62 -36L64 -28L0 12L-66 -22Z', BL)+p('M-62 -36Q-34 -44 -2 -6L-2 4L-62 -26Z', PC)+p('M58 -42Q28 -46 -2 -6L-2 4L58 -32Z', PF)+tr('M-50 -31Q-32 -34 -14 -14M-52 -24Q-34 -24 -14 -7', PN, 2.4))
def garcon(t, lum=PC):
    """Assis par terre, de profil vers la gauche, le livre sur les genoux. Base en (0, 0)."""
    c = NN; J = [(-128, 0, 1), (-124, -16), (-96, -24), (-84, -86), (-62, -112), (-40, -104), (-18, -70), (-14, -112), (0, -150), (22, -164), (48, -156), (68, -112), (78, -52), (84, 0, 1)]
    s = bord(poly(lissage(J, 8)), c, lum, 5, 4)+tr('M-86 -30Q-70 -84 -56 -98M62 -110Q50 -60 58 -10M20 -150Q34 -110 30 -70', BF, 2.8)
    s += g('translate(-76 -128) rotate(-6)', livre_ouvert(.95))+bord('M14 -146C-6 -128 -26 -112 -50 -110L-52 -124C-32 -128 -8 -148 6 -160Z', c, lum, 3, 4)
    return s+tete_j(18, -158, .92, c, lum, -1, 14+2*S(t*2.2), dx=-3)
def mere(t, lum=PC):
    """Assise derrière lui, un châle rayé, penchée sur sa lecture."""
    c = NN; r = 1.2*S(t*1.7); M = [(-120, 0, 1), (-112, -34), (-66, -58), (-34, -86), (-22, -140), (-14, -196), (0, -236), (24, -256), (52, -256), (84, -228), (106, -170), (118, -96), (150, -40), (162, 0, 1)]
    s = bord(poly(lissage(M, 8)), c, lum, 5, 4)
    ch = poly(lissage([(-20, -214), (2, -248), (26, -266), (54, -262), (88, -232), (112, -168), (122, -92, 1), (70, -80), (16, -92), (-26, -118, 1), (-24, -166)], 8)); s += p(ch, BN)+clip(ch, tr('M-40 -132Q40 -92 130 -110M-40 -146Q40 -106 130 -124', BC, 5)+tr('M-40 -168Q40 -130 130 -146', BL, 3)+tr('M30 -262Q20 -190 46 -90M70 -250Q80 -190 92 -90', NN, 3))+tr(''.join(f'M{-22+i*13} {-116+20*S(i/11*PI):.0f}l{-2+S(t*3+i):.1f} 15' for i in range(12)), BC, 2.6)
    # le visage penché, le chignon
    h = forme([(-14, 14), (-18, -8), (-38, -8), (-46, -18), (-45, -30), (-55, -40, 1), (-44, -54), (-42, -72), (-22, -92), (12, -94), (36, -78), (40, -48), (26, -22), (18, 12)]); T = bord(h, c, lum, 4, 4)+el(46, -72, 23, 25, NN)+tr('M-34 -72Q-4 -66 32 -50M-24 -86Q4 -78 36 -64M36 -84Q56 -90 62 -68', BF, 2.8)
    return s+g(f'translate(30 -262) rotate({-16+r:.1f})', T)
def bras(t, lum=PC): return bord('M4 -206C-22 -176 -70 -158 -124 -152L-128 -134C-74 -132 -8 -142 34 -172Z', BN, lum, 2, 4)+tr('M-96 -150L-98 -136M-84 -152L-85 -136', BC, 4)
def navire(t, c, op):
    """L'ombre que fait le livre sur le mur : un navire dans la tempête."""
    h = 9*S(t*2.4); s = mets(0, h, 1, p('M-128 -26C-90 -14 70 -14 136 -34L104 34H-92Z', c)+tr('M-52 -20V-214M34 -24V-240M96 -30L160 -66', c, 7)+p('M-46 -204C10 -184 10 -110 -46 -84Z', c)+p('M-46 -76C2 -66 4 -36 -46 -28Z', c)+p('M40 -230C104 -200 104 -118 40 -92Z', c)+p('M40 -84C88 -74 88 -44 40 -34Z', c)+p('M34 -240L2 -230L34 -220Z', c)+tr('M-52 -204L-120 -34M34 -230L150 -62', c, 3), 8*S(t*2.1))
    for j in range(3): s += p(f'M-330 {40+j*30}'+''.join(f'Q{-330+i*110+46+14*S(t*3+j)} {-6+j*30+9*S(t*3+i*1.3+j):.0f} {-330+i*110+110} {40+j*30}' for i in range(6))+'V170H-330Z', c, op=.6)
    return g('scale(1)', s, op)
def maison(t):
    """18 : la flamme éclaire à peine lui et son livre. 19 : la lumière gagne la pièce, sa mère était là."""
    G = rampe(39.62, 40.45, t); f = 1+.022*S(t*9)+.014*S(t*15.3); s = fond(NN); X, Y = mix(372, 500, G), mix(650, 690, G); R = mix(318, 560, G)*f
    s += traits(3, 0, 1080, 130, 960, 70, NO, (20, 90), 4, 5)
    s += clip('M-10 118H1100V1012H-10Z', el(X, Y, R*1.42, R*1.36, NO)+el(X, Y, R*1.18, R*1.14, '#3b3a45')+el(X, Y, R, R*.98, PN)+el(X-20, Y+10, R*.82, R*.80, PF)+el(X-30, Y+20, R*.60, R*.58, PA)+traits(8, 40, 1000, 160, 960, 46, PN, (26, 110), 3, 4, .55))
    s += clip('M-10 118H1100V1012H-10Z', dep(X-20, Y-60, g(f'scale({mix(.86, 1.0, G):.3f})', navire(t, '#3b3a45', 1-rampe(39.7, 40.2, t))))) if t < 40.2 else ''
    # la pièce : poutres, lucarne, étagère, échelle ; noires, tout près
    s += rect(-10, -10, 1100, 132, NN)+rect(-10, 112, 1100, 9, teinte(NO, PN, .35+.5*G))+''.join(el(x, 74, 34, 34, NO)+el(x, 74, 22, 22, '#101a33')+tr(f'M{x-12} 66Q{x} 58 {x+12} 68', BN, 3) for x in (60, 232, 404, 576, 748, 920, 1080))
    s += p('M846 210H1010V392H846Z', NN)+p('M862 226H994V376H862Z', BF)+el(948, 286, 27, 27, VC)+el(959, 280, 24, 24, BF)+tr('M928 226V376', NN, 9)+el(884, 262, 3, 3, PC)+el(900, 340, 2.6, 2.6, PC)
    s += rect(820, 560, 270, 18, NN)+''.join(p(f'M{x-w} 560C{x-w*1.5:.0f} {560-h*.5:.0f} {x-w*.9:.0f} {560-h*.8:.0f} {x-w*.5:.0f} {560-h}H{x+w*.5:.0f}C{x+w*.9:.0f} {560-h*.8:.0f} {x+w*1.5:.0f} {560-h*.5:.0f} {x+w} 560Z', NN)+tr(f'M{x-w*1.05:.0f} {560-h*.55:.0f}q{w*1.05:.0f} 12 {w*2.1:.0f} 0', BF, 4) for x, w, h in ((880, 32, 96), (984, 40, 128)))
    s += tr('M880 122V178M896 122V196M912 122V172', NN, 4)+''.join(el(x, y, 9, 23, NN) for x, y in ((880, 196), (896, 214), (912, 190)))
    s += tr('M70 1030L150 118M176 1030L236 118', NN, 21)+tr(''.join(f'M{84+i*13} {900-i*130}H{194+i*8}' for i in range(6)), NN, 15)
    # le sol, la flaque de lumière
    s += rect(-10, 1008, 1100, 400, NN)+lattes(1010, 470, NO, 170, 3.2, w=4)+el(430, 1130, 470*f*mix(.82, 1.12, G), 116*mix(.86, 1.1, G), '#3b3a45')+el(410, 1140, 350*f*mix(.82, 1.12, G), 82*mix(.86, 1.1, G), PN)+el(390, 1146, 230*f, 52, PF)+traits(5, 160, 720, 1080, 1190, 14, '#3b3a45', (50, 130), 0, 3)
    s += mets(652, 1132, 1.42, noir(mere(t, teinte(NN, PC, G)), 1-G))
    s += (mets(652, 1168, 1.42, noir(bras(t, teinte(NN, PC, G)), 1-G)) if G > .3 else '')+mets(496, 1148, 1.18, garcon(t, PC))     # le bras passe derrière lui
    s += dep(226, 1216, flammes(t, mix(.72, .92, G))); r = random.Random(3)
    for i in range(16): q = (t*.42+r.random()) % 1; s += el(226+60*S(i*2.1)+50*S(q*5+i), 1120-q*760, 4.4*(1-q)+1, 4.4*(1-q)+1, PF)
    return s+rais([(700, 1400), (1100, 900), (1100, 1400)], NN, .5)


# ------------------------------------------------------------ 20-21 · une salle de spectacle à Londres : d'abord l'écran, puis la scène
MAMAN = 43.35
RANGS = ((905, .74, (110, 268, 424, 760, 918, 1076)), (1020, .98, (20, 226, 640, 846, 1052)), (1180, 1.36, (-30, 250, 742, 1020)), (1370, 1.9, (96, 500, 930)))
def public(t):
    s = ''; reg = rampe(44.95, 45.4, t)
    for r_, (y, k, X) in enumerate(RANGS):
        for i, x in enumerate(X):
            sg = 1 if x > 520 else -1; q = rampe(MAMAN+.10*(3-r_)+.03*i, MAMAN+.32+.10*(3-r_)+.03*i, t)*(1-rampe(44.9+.05*i, 45.35+.05*i, t)); Y = y-(x-540)*.05+(1-sort(41.55+.1*r_, 42.4+.1*r_, t))*760+3*S(t*2+i*1.3+r_)
            inc = -7*q+5*S(t*2.4+i*1.9+r_)*rampe(45.9, 46.4, t); ob = (.30, .44, .60, .76)[r_]; s += mets(x+sg*22*q*k, Y, k, g(f'scale({-sg} 1)', noir(habitant(q, (VE, BC, VC, VE)[r_], (VF, BL, VE, VF)[r_], inc, 5*q, bas=600, chev=(NN, BL)), ob)))
    return s
def rideau(x0, x1, y1, t, sg=1):
    s = p(f'M{x0} -10H{x1}V{y1}H{x0}Z', VN); n = 7; w = (x1-x0)/n
    for i in range(n): x = x0+i*w; d = 5*S(t*1.1+i); s += p(f'M{x:.0f} -10H{x+w*.55:.0f}Q{x+w*.7+d:.0f} {y1*.5:.0f} {x+w*.5:.0f} {y1}H{x+w*.06:.0f}Q{x-w*.05+d:.0f} {y1*.5:.0f} {x:.0f} -10Z', NO)+tr(f'M{x+w*.62:.0f} -10Q{x+w*.8+d:.0f} {y1*.5:.0f} {x+w*.58:.0f} {y1-8}', VF, 3)
    return s
def bocal(t):
    """John sous verre, au bout d'un câble."""
    s = tr('M0 -640V-2400', BF, 7)+el(0, -664, 26, 26, 'none', BF, 8)+rect(-64, -644, 128, 30, VN)+rect(-64, -644, 50, 30, VE); V = 'M-214 0V-420C-214 -560 -120 -630 0 -630C120 -630 214 -560 214 -420V0Z'
    s += p(V, VF, op=.55)+clip(V, p('M70 -640H230V10H120Z', VN, op=.5)+p('M-230 -200L230 -470V-330L-230 -60Z', VC, op=.22))+mets(0, -26, 1.02, john_fig(1, 2, NN, PC, BL, t=t, dx=-3))
    return s+clip(V, p('M-176 -80V-410C-176 -500 -140 -556 -92 -582L-72 -556C-118 -526 -140 -484 -140 -410V-80Z', PC, op=.9)+rect(160, -400, 12, 300, VC))+tr(V, VC, 7)+p('M-244 -30H244V26H-244Z', NO)+p('M-244 -30H244V-18H-244Z', VC)+tr(''.join(f'M{x} -4V16' for x in range(-220, 230, 40)), BF, 5)
def ecran(t):
    """20 : l'image de la mère et de l'enfant n'est plus qu'un film. 21 : l'écran remonte, on lui descend une curiosité."""
    k = douce(41.35, 42.25, t); mo = rampe(44.35, 44.85, t); s = fond(NN); sx = mix(1, .60, k); cx, cy = mix(540, 566, k), mix(680, 470, k); an = mix(0, -2.4, k)
    if k < 1 or True:
        s += rideau(-120, 262, 860, t)+rideau(876, 1240, 860, t)+rect(-10, 0, 1100, 40, NN)
        s += rect(-10, 846, 1100, 14, VF)+rect(-10, 860, 1100, 90, NO)+lattes(862, 540, NN, 110, 3, 950, 4, 0)+rect(-10, 950, 1100, 460, NN)
    Q = 'M0 78H1080V1210H0Z'; T = f'translate({cx:.1f} {cy-1150*mo:.1f}) rotate({an:.2f}) scale({sx:.4f}) translate(-540 -{mix(680, 640, k):.1f})'
    if mo < 1:
        im = clip(Q if k > .02 else 'M-10 -10H1100V1400H-10Z', maison(t) if t < 44.4 else maison(44.4)); n = rampe(44.1, 44.35, t); bd = tr('M0 78H1080V1210H0Z', NN, 34)+tr('M-14 64H1094V1224H-14Z', VF, 7) if k > .02 else ''
        s += g(T, p('M-24 54H1104V1234H-24Z', NN)+noir(im, n)+bd) if k > .001 else maison(t)
        L = k*(1-n)
        if L > .02: s += rais([(1010, -30), (1040, -30), (900, 800), (236, 836), (222, 130)], VC, .10*L)+rais([(1016, -30), (1034, -30), (880, 520), (240, 540), (232, 300)], PC, .09*L)+poussiere(t, 380, 960, 40, 620, 22, PC, 9)
    if t > 44.6:
        u = t-44.85; o = rampe(44.6, 45.0, t); y = mix(-60, 890, sort(44.8, 45.9, t)); a = amorti(t-45.7, 3.0, 1.5, 6)+2.0*(1-sort(44.8, 45.9, t))*S(u*5); jx = 610; w = 14*S(t*1.6)
        s += rais([(700, -20), (780, -20), (1010+w, 900), (260+w, 900)], VC, .16*o)+rais([(716, -20), (764, -20), (880+w, 900), (380+w, 900)], PC, .20*o)+el(jx+w, 900, 380, 42, VE, op=.75*o)+el(jx+w, 900, 270, 28, PC, op=.85*o)
        s += p(poly([(jx-50, 905), (jx+50, 905), (jx-190, 950), (jx-360, 950)]), NN, op=o*rampe(45.6, 45.9, t))
        s += g(f'translate({jx} {y:.1f}) rotate({a:.2f} 0 -900) scale(.98)', bocal(t))+poussiere(t, 380, 900, 60, 850, 24, PC, 12)
    return s+(public(t) if t > 41.5 else '')
def londres(t): return ecran(t)
def lecture(t): return maison(t)


# ------------------------------------------------------------ 22-23 · la nuit, une longue salle de lits ; puis la porte s'ouvre sur eux
def lit(t, cl, so):
    """Le lit de fer, elle, le drap en colline. so : son souffle, 1 puis 0."""
    r = 13*S(t*2.6)*so; s = tr('M985 1190V650C985 600 1066 600 1066 650V1190M985 760H1066M1012 650V1000M1039 650V1000', NN, 17)+tr('M992 760V660C994 622 1052 622 1060 660', cl(VF, BF), 4)+tr('M76 1190V880C76 846 130 846 130 880V1190M76 940H130', NN, 17)+tr('M84 960V886C90 866 116 866 122 886', cl(VF, BF), 4)
    s += rect(80, 1080, 960, 40, NN)+rect(80, 1000, 940, 92, cl(PF, BC))+tr('M90 1030H1000', cl(PN, BL), 4)
    s += p(forme([(760, 1004), (756, 930), (800, 896), (900, 890), (985, 906), (996, 960), (980, 1008)]), cl(PC, VC))+p(forme([(790, 1004), (850, 960), (930, 950), (990, 966), (984, 1008)]), cl(PF, VE))+tr('M920 902Q950 916 962 938M800 914Q786 930 784 952', cl(PN, VF), 3)
    s += p(forme([(842, 938), (850, 890), (884, 862), (930, 866), (956, 900), (950, 942), (905, 958)]), NO)+el(962, 936, 32, 26, NO)+tr('M872 880Q910 872 938 906M876 900Q900 898 916 928', BF, 3)
    s += p('M764 948C778 930 790 918 796 900C800 886 812 878 822 874L828 856L842 866C856 860 878 864 890 876C900 900 890 934 860 946C830 956 800 960 764 962Z', cl(PEAU, VC))+p('M764 962C800 960 830 956 860 946C886 936 898 910 892 884C880 912 850 930 800 940Z', cl(PEAUF, VE))+tr('M848 880Q858 888 866 884', NO, 5)+tr('M806 896Q812 900 818 896', PEAUF, 5)
    D = f'M70 1096V1000C120 {940-r*.2:.0f} 170 900 220 {902-r*.3:.0f}C300 {906-r*.4:.0f} 380 {936-r*.6:.0f} 470 {916-r:.0f}C560 {880-r*1.5:.0f} 640 {862-r*1.7:.0f} 700 {880-r*1.2:.0f}C750 {898-r*.5:.0f} 800 930 812 962L806 1010C760 1030 740 1060 760 1128H70Z'
    pl = p(f'M220 902C260 980 230 1060 250 1130H150C160 1040 170 960 220 902ZM470 {916-r:.0f}C450 1000 500 1060 480 1130H380C420 1050 430 980 470 {916-r:.0f}ZM700 {880-r:.0f}C700 960 660 1040 690 1130H600C610 1040 650 940 700 {880-r:.0f}Z', cl(PF, VE))
    return s+p(D, cl(PC, VC))+clip(D, pl+tr(f'M300 950Q320 1030 300 1120M340 960Q352 1040 344 1120M540 {930-r:.0f}Q556 1030 540 1120M580 {920-r:.0f}Q600 1010 582 1120M740 940Q720 1000 728 1090M120 990Q110 1050 118 1100', cl(PN, VF), 3))+p('M812 962L806 1010C790 1016 770 1026 762 1040C740 1000 760 940 780 920C796 930 808 944 812 962Z', cl(PC, VC))
CORPS = [(-112, 0, 1), (-118, -16), (-74, -26), (-92, -62), (-98, -128), (-74, -190), (-34, -226), (4, -232), (40, -212), (92, -196), (140, -192), (142, -172), (84, -164), (40, -146), (34, -96), (56, -40), (62, 0, 1)]
def agenou(t, lum=BC, pen=0.):
    """À genoux contre le lit, le manteau jusqu'au sol, la tête sur son bras."""
    sg = 2.0*S(t*15)*rampe(50.9, 51.2, t); s = bord(poly(lissage(CORPS, 8)), NN, lum, -4, 5)+tr('M-60 -196Q-30 -150 -42 -30M-14 -210Q-4 -130 6 -20M40 -196Q70 -186 110 -182M-84 -60Q-40 -50 24 -56', BF, 2.8)
    s += p('M-26 -222Q8 -206 44 -224L48 -206Q10 -186 -34 -204Z', BC)+p('M-22 -212L-46 -196L-58 -118L-38 -112L-24 -186Z', BC)+tr('M-54 -138L-34 -132M-55 -126L-36 -121', BN, 4)+tr('M-56 -116l-2 13M-50 -114l-1 13M-44 -112v13', BC, 3)
    return s+tete_j(16, -224, .95, NN, lum, 1, 26+20*pen+sg, dx=-3)
def chambre(t):
    fin = rampe(49.1, 50.5, t); so = 1-rampe(48.9, 49.8, t); cl = lambda a, b: teinte(a, b, fin); pr = douce(50.72, 51.5, t); s = fond(NN)
    ym = mix(250, 470, douce(48.4, 50.6, t)); s += raies(-20, 1100, -10, 930, 64, NO)+traits(6, 0, 1080, 40, 860, 40, BN, (24, 90), 90, 3)
    # les autres lits, au fond, à peine visibles ; des lampes éteintes
    s += rect(-10, 850, 1100, 10, BN)+''.join(mets(x, 868, k, tr('M-150 0V-86M150 0V-150M-150 -60H150', BF, 9)+p('M-150 -60C-110 -100 -40 -84 20 -92C70 -98 96 -76 110 -62L150 -60V-34H-150Z', BN)+el(112, -84, 22, 18, NN)) for x, k in ((470, .52), (690, .52), (910, .52)))
    s += ''.join(tr(f'M{x} -10V{y}', NO, 6)+p(f'M{x-46} {y+36}Q{x-40} {y} {x} {y}Q{x+40} {y} {x+46} {y+36}Z', BN)+tr(f'M{x-46} {y+36}H{x+46}', BF, 4) for x, y in ((520, 190), (760, 190), (1000, 190)))
    # la fenêtre, à gauche, et sa lumière couchée jusqu'à nous
    V = 'M70 700V260C70 120 150 50 236 50S402 120 402 260V700Z'; s += p('M44 720V256C44 104 134 22 236 22S428 104 428 256V720Z', NN)+tr('M44 720V256C44 104 134 22 236 22S428 104 428 256V720', cl(VF, BF), 6)
    s += clip(V, fond(cl(BL, BN))+p('M0 560C120 500 260 600 500 520V900H0Z', cl(BF, NO))+disque(262, ym, 104, cl(PC, VC), cl(BC, BF))+rainure(262, ym, 104, cl(PF, VE)))+tr('M236 50V700M70 300H402M70 500H402', NN, 13)+rect(24, 700, 424, 24, cl(VF, BF))
    s += rect(-10, 930, 1100, 480, NO)+lattes(932, 240, NN, 190, 3.6, w=5, joints=12)
    lo = mix(.24, .10, fin); s += rais([(70, 120), (402, 60), (1180, 1400), (330, 1400), (70, 700)], VC, lo)+rais([(236, 120), (402, 120), (1100, 1230), (760, 1400)], VC, lo*.7)+poussiere(t, 260, 900, 200, 1100, 24, cl(VC, BC), 7)
    s += el(610, 1262, 470, 26, NN)
    if pr > 0:                                                   # la porte : ils sont là, tous, et ils ne comprennent pas
        w = 250*pr; x1 = 1040; s += rect(x1-w-16, 392, w+32, 560, VN)+rect(x1-w, 408, w, 544, PC)
        s += clip(f'M{x1-w:.0f} 408H{x1}V956H{x1-w:.0f}Z', ''.join(mets(x, 960, k, g(f'scale({f} 1)', noir(debout(BL, BF, 0, a), .62))) for x, k, f, a in [(x, k, f, (16*rampe(51.65+.05*i, 51.95+.05*i, t)-29*rampe(52.08+.05*i, 52.4+.05*i, t))*f) for i, (x, k, f) in enumerate(((842, .50, 1), (1004, .52, 1), (922, .46, 1)))]))
        s += rais([(x1-w, 954), (x1, 954), (1000, 1400), (1000-w*3.4, 1400)], PC, .55)
    s += mets(110, 330, .78, lit(t, cl, so)+mets(676, 1214, 1.26, agenou(t, cl(BC, BL) if pr < .4 else PC, rampe(49.3, 50.2, t))))
    s += rais([(-10, -10), (60, -10), (-10, 700)], NN, .5)+rais([(1100, 1060), (1100, 1400), (560, 1400)], NN, .35*(1-pr))
    if t > 50.8:                                                 # tout près, deux nuques
        for i, (x, y, kk, sg) in enumerate(((66, 1290, 2.5, 1), (420, 1420, 1.9, 1))):
            q = sort(50.95+.12*i, 51.6+.12*i, t); a = 14*rampe(51.75+.08*i, 52.0+.08*i, t)-26*rampe(52.1, 52.42, t); s += mets(x-(1-q)*620, y+3*S(t*2+i), kk, noir(habitant(0, VE, VF, a, bas=420, chev=(NN, BL)), .66))
    return s
def deuil(t): z = 1+.045*_f(48.0, 52.6, t); return g(f'translate(600 900) scale({z:.4f}) translate(-600 -900)', chambre(t))


# ------------------------------------------------------------ 25 · une façade noire, une fenêtre allumée, la pluie de comprimés
import pilotes as PI_
def immeuble(t):
    k = _f(55.0, 57.1, t); cam = Cam((-.6, 1.4, -4.2), -50+5*k, 6, f=1900, roulis=-9); H = 60; s = fond(VE)+p('M-10 -10H1100V300C760 160 420 420 -10 260Z', VC)
    q = cam.pt((10.6, 24, 9)); s += cam.flanc(8.5, -3, 34, 1, 14, BL)+cam.face([(4.6, -3, 2.6), (4.6, H, 2.6), (4.6, H, 12), (4.6, -3, 12)], BF)+cam.cote(-16, 4.6, -3, H, 2.6, NO)
    for e in range(20):
        for i in range(-7, 3):
            x, y = i*1.9, 1.2+e*2.7
            if i == 0 and e == 3: continue
            s += cam.cote(x-.52, x+.52, y, y+1.6, 2.59, NN if (i*7+e*5) % 9 else '#17355f')+cam.cote(x-.025, x+.025, y, y+1.6, 2.58, NO)+cam.cote(x-.52, x+.52, y+.78, y+.83, 2.58, NO)+cam.cote(x-.60, x+.60, y-.16, y, 2.5, BF if (i*5+e*3) % 11 else BL)
        s += cam.flanc(4.61, 1.2+e*2.7, 2.8+e*2.7, 3.6, 4.8, BN)+cam.flanc(4.61, 1.2+e*2.7, 2.8+e*2.7, 6.2, 7.4, BN)
    y = 9.3; W_ = lambda P, c, z=2.55: cam.face([(a, y+b, z) for a, b in P], c)
    s += W_([(-.92, -.10), (.92, -.10), (.92, 2.1), (-.92, 2.1)], VF, 2.57)+W_([(-.80, 0), (.80, 0), (.80, 1.98), (-.80, 1.98)], PC)
    v = .05*S(t*9); b = rampe(55.0, 55.5, t)
    J = [(x*.0066+.02+v*(-y_ > 390)*.6, -(y_+212)*.0068) for x, y_, *_ in lissage(john(1, 6), 6)]
    s += W_([(-1.05, -.22), (1.05, -.22), (1.05, 0), (-1.05, 0)], PA, 2.3)
    s += clip(poly(cam.pol([(x_, y+b_, 2.55) for x_, b_ in ((-1.3, 0), (1.3, 0), (1.3, 2.4), (-1.3, 2.4))])), W_(J, NN, 2.45))+W_([(-.20, .92), (-.52, 1.00+v), (-.80, .88-v), (-.80, .74-v), (-.52, .85+v), (-.18, .78)], BL, 2.44)+W_([(-.72, .91-v), (-.67, .93), (-.67, .79), (-.72, .77-v)], BN, 2.43)+W_([(-.27, .93), (.02, .80), (.30, .93), (.27, .78), (.02, .66), (-.25, .78)], BL, 2.43)
    bx, by, a = .98, mix(1.1, .72, b), mix(.2, -1.0, b)+v; R = lambda P: [(bx+u*C(a)-w*S(a), by+u*S(a)+w*C(a)) for u, w in P]
    for dy in (.80, .56): s += W_([(.10, dy+.08), (.14, dy-.10), (bx-.06, by-.02), (bx-.02, by+.14)], NN, 2.4)
    s += W_(R([(-.34, -.30), (.34, -.30), (.34, .30), (-.34, .30)]), PF, 2.35)+W_(R([(-.34, -.05), (.34, -.05), (.34, .09), (-.34, .09)]), VF, 2.34)
    a_, b_ = cam.pt((.8, y+1.9, 2.5)), cam.pt((.8, y, 2.5)); s += rais([a_, (1500, 700), (1100, 1500), (420, 1500), b_], PC, .10)+rais([a_, (1500, 1000), (900, 1500), b_], PC, .10)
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
    s += cam.cote(-L, L, 0, 17, ZF, NO)+''.join(cam.cote(x, x+.3, 0, 17, ZF-.01, '#101a33') for x in np.arange(-L, L, .7))
    A = lambda w, h, z, y0=0: [(w, y0, z)]+[(w*C(a), h+w*S(a), z) for a in np.linspace(0, PI, 30)]+[(-w, y0, z)]
    baie = poly(cam.pol(A(4.1, 7.2, ZF-.05, .9))); s += cam.face(A(4.45, 7.2, ZF-.02, .6), VF)
    dx, dy = cam.pt((mix(0, XJ*.45, or_), 4.9, ZF)); dr = 1000*2.35/(ZF-z0)
    ec = max([0]+[math.exp(-(t-a)*7) for a in (63.0, 63.22) if t >= a]); v = fond(teinte(c(VF, BN), VC, ec))+el(dx, dy, dr*1.45, dr*1.45, c('#5b9e95', BF))+el(dx, dy, dr*1.20, dr*1.20, c(VE, BL))+el(dx, dy, dr, dr, PC)
    r = random.Random(6)
    for i in range(-7, 8): h = 1.5+1.5*((i*i*3+i) % 4)/3; v += cam.cote(i*.62-.24, i*.62+.24, .9, .9+h, ZF-.01, c(VN if i % 2 else BN, NO if i % 2 else NN))+''.join(cam.cote(i*.62-.15+.2*(q % 2), i*.62-.09+.2*(q % 2), 1.1+.32*(q//2), 1.22+.32*(q//2), ZF-.02, c(PC, BC)) for q in range(8) if (i*5+q*3) % 7 < 2 and 1.3+.32*(q//2) < .9+h)
    if or_ > 0: v += tr(''.join(f'M{(i*97+t*520) % 1240-80:.0f} {(i*211+t*1500) % 1500-80:.0f}l-20 74' for i in range(60)), teinte(BL, VC, or_), 3.6, or_)
    s += clip(baie, v)+cam.cote(-.09, .09, .9, 11.3, ZF-.1, NO)+cam.cote(-4.1, 4.1, 6.9, 7.1, ZF-.1, NO)
    s += cam.plat(-L, L, 0, z0, ZF, NN)+cam.face([(-4.0, .01, ZF), (4.0, .01, ZF), (4.0, .01, z0), (-4.0, .01, z0)], c(BN, NO))+cam.face([(-1.6, .02, ZF), (1.6, .02, ZF), (1.6, .02, z0), (-1.6, .02, z0)], c(VF, BF))
    for i in range(24): s += cam.plat(-L, L, .03, -5+i*1.15, -5+i*1.15+.05, NN)
    s += ''.join(cam.face([(4.4, .025, z), (4.4, .025, z+1.7), (-4.4, .025, z+4.6), (-4.4, .025, z+2.9)], c(VC, BC), op=.16) for z in np.arange(-5, 19, 2.8))
    s += cam.face([(-.55, .035, ZF-3.9), (.55, .035, ZF-3.9), (.34, .035, z0), (-.34, .035, z0)], PC, op=.30*(1-.5*or_))
    for i in range(9, -1, -1):                                 # les piliers, noirs, un filet de lumière sur l'arête
        z = -4.5+i*2.8
        for sg in (-1, 1): s += cam.flanc(sg*4.4, 0, 30, z, z+1.0, c(BF, BN) if sg < 0 else BN)+cam.flanc(sg*4.39, 0, 30, z+.3, z+.36, NO)+cam.flanc(sg*4.39, 0, 30, z+.62, z+.68, NO)+cam.flanc(sg*4.39, 0, .5, z, z+1.0, NN)+cam.cote(*sorted((sg*4.4, sg*9)), 0, 30, z, NN if i % 2 else NO)+cam.cote(*sorted((sg*4.4, sg*4.47)), 0, 30, z-.01, c(VC, BC))
    if t > 57.25: s += administrateur(cam, t)
    if t > 57.25 and not seul:                                  # seul : la salle sans John, quand sa silhouette devient le phare
        w = rampe(57.4, 57.6, t)*(1-rampe(59.0, 59.35, t)); zj = mix(5.4, ZJ, _f(57.4, 59.25, t)**.9 if t < 59.25 else 1); P = []
        J = lissage(john(1, 7*S(t*3)+9*or_), 8); lj = c(VC, PC)
        if t < 60.2:
            for sg in (-1, 1): P.append((min(zj, 11.6)+.15, XJ+sg*mix(1.0, 2.35, rampe(58.8, 59.6, t)), debout(VF, VN), .00198))
        for z, x, d, h in sorted(P, key=lambda q: -q[0]): s += marcheur(cam, x, z, t+x, d, h, w)
        X, Y = cam.pt((XJ, .02, zj)); k = 1000*1.75/420/cam.z((XJ, 1, zj)); oo = poly([(X+x*k*(1+.25*(-y/420)), Y+(-y/420)*k*600) for x, y in J])
        s += p(oo, NN)+mets(X, Y-abs(S(t*8))*8*k*w, k, john_fig(1, 7*S(t*3)+9*or_, NN, lj, t=t, dy=4 if k < 1.4 else 3))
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
    mur = raies(-10, 1100, -10, 800, 70, NO, .5)+traits(3, 0, 1080, 40, 780, 50, '#1a2745', (24, 90), 90, 3)+rect(-10, 790, 1100, 12, NO)+lattes(802, 540, NO, 150, 3.6, w=4)
    ec_ = g('translate(350 1290) rotate(-8)', p('M-120 40C-60 -40 20 60 110 0C190 -52 260 20 330 -30L346 14C270 60 200 -10 124 44C30 106 -50 6 -96 78Z', BC)+tr('M-84 6L-62 46M-68 -2L-46 38', BN, 6)+tr('M-122 46l-26 10M-114 58l-26 12M-106 70l-24 14', BC, 5))
    st = ''
    D = [(-104, .30, 0), (-44, .36, 1), (28, .33, 0), (92, .35, 1)]
    foule = clip(f'M{X-150} {Y}V{Y-330}C{X-150} {Y-560} {X+150} {Y-560} {X+150} {Y-330}V{Y}Z', ''.join(mets(X+x+(-1 if x < 0 else 1)*330*m, Y+6, k_*.98, noir(debout(VE, VF, 0, 3*S(t*1.6+x)), .93, NO)) for x, k_, _ in D))
    omb = ''.join(p(poly([(X+x-30, 802), (X+x+30, 802), (X+x*2.7+66, 1290), (X+x*2.7-66, 1290)]), VF) for x, _, _ in D)
    s += noir(mur+rais([(330, 802), (750, 802), (1190, 1400), (-110, 1400)], VC, .09)+F+omb+ec_+mets(590, 1160, 1.24, ouvert(t)), m)
    a, b = contour(lissage(_PO, 10), 110), contour(_RD, 110); d = dep(X, Y, p(poly(mix(a, b, k)), PC)) if k > 0 else dep(X, Y, p(poly(lissage(_PO, 10)), PC))
    s += (dep(X, Y, p(poly(lissage([(x*1.12, y*1.05, *q) for x, y, *q in _PO], 10)), noir(BF, m) if m else BF)) if m < 1 else '')+d+(foule if m < 1 else '')
    return s
def offre(t):
    """36 · la porte était le comprimé. Il se pose sur un comptoir, sous une lampe, à côté d'un verre d'eau ; en face, quelqu'un sans visage attend."""
    u = t-76.02; k = rampe(76.02, 76.55, t); po = sort(76.05, 76.75, t); tour = 1.13*rampe(76.05, 76.7, t); s = fond(NN); b = 2.2*S(t*1.3); z = 1+.05*_f(76, 79, t)
    f = raies(-20, 1100, -10, 900, 66, NO)+traits(9, 0, 1080, 40, 860, 40, '#1a2745', (24, 90), 90, 3)
    # les étagères du fond : les flacons du début, dans le noir
    for y in (330, 640): f += ''.join(mets(x, y, .36, noir(flacon(t, .5, .86, i % 2, 1, i, False), .58)) for i, x in enumerate(range(60, 1080, 120)) if not 330 < x < 750)+rect(-10, y-2, 330, 12, VN)+rect(770, y-2, 330, 12, VN)
    f += mets(540, 640, 1.42, noir(habitant(0, VE, VF, 2*S(t*1.4), bas=500, chev=(NN, BF)), .72))
    f += tr('M540 -10V96', NO, 8)+rais([(470+b, 150), (610+b, 150), (1010, 1010), (70, 1010)], VC, .13)+rais([(490+b, 150), (590+b, 150), (830, 1010), (250, 1010)], PC, .13)+p(f'M{408+b} 160Q{420+b} 90 {540+b} 84Q{660+b} 90 {672+b} 160Z', VN)+p(f'M{408+b} 160Q{420+b} 90 {540+b} 84L{530+b} 160Z', VF)+el(540+b, 160, 132, 14, PC)
    # le comptoir
    f += p('M-10 930H1100V1400H-10Z', NN)+p('M-10 930H1100V944H-10Z', VF)+p('M-10 944H1100V1290H-10Z', NO)+traits(12, 0, 1000, 960, 1280, 30, '#22305a', (80, 240), 0, 4)+el(540, 1090, 470, 120, VN)+el(540, 1090, 350, 86, VF)+p('M-10 1290H1100V1308H-10Z', BF)+raies(-10, 1100, 1308, 1400, 120, NO, .9)
    f += el(560, 1150, 250, 44, NN, op=.55)
    g_ = p('M742 850L760 1096Q812 1116 864 1096L882 850Z', BC, op=.30)+clip('M742 850L760 1096Q812 1116 864 1096L882 850Z', p(f'M700 {930+2*S(t*3):.1f}Q812 {944-3*S(t*3):.1f} 920 {930+2*S(t*3):.1f}V1130H700Z', BC, op=.55)+p('M820 850H900V1130H846Z', BN, op=.35)+p('M762 860L776 1086L790 1090L778 860Z', PC, op=.8))+tr('M742 850L760 1096Q812 1116 864 1096L882 850', VC, 5)+el(812, 850, 70, 11, 'none', VC, 5)+el(812, 932, 63, 9, 'none', PC, 3)
    f += poussiere(t, 260, 820, 200, 900, 22, PC, 4)+g_+p('M330 1150L470 1066L700 1092L570 1186Z', PF)+p('M330 1146L470 1062L700 1088L570 1180Z', PC)
    s += noir(f, 1-k); y = mix(552, 1052, po)-60*S(PI*po)+7*S(PI*3*max(0, u-.72))*math.exp(-4*max(0, u-.72))*(u > .72); q = rampe(76.05, 76.4, t)
    s += pastille_(mix(540, 516, po), y, mix(190, 150, po), .12*q, tour, .5+.4*q, (PC, teinte(PC, PF, q), teinte(PC, PN, q)))
    return g(f'translate(540 1000) scale({z:.4f}) translate(-540 -1000)', s)
