"""L'Étranger, piste « calme » : plans 4 à 9, images fixes, dans la manière du livre 8. De grandes formes, une seule forme claire, une matière gravée à peine visible.
python3 planches.py <dossier> [numéros]"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent/'pistes-lumiere'))
import base
from base import *
from base import _face, _meursault_dos, TETE
# bleu nuit partout, un bleu franc, un bleu pâle ; un jaune, son ocre ; un papier
NU, N1, N2, BL, BF, BP = '#0e1629', '#13213f', '#183360', '#2160a8', '#3b7cc4', '#8db4dc'
JA, JO, JB, PA, PS = '#f0ae24', '#cf8a18', '#7a5218', '#f7ecd2', '#dcc391'
base.N = NU; N = NU; base.CHEM, base.CHEMO, base.P = '#2160a8', '#184a86', PA
def traits(n, zone, c, graine=1, l=(30, 130), w=3, ond=0):
    """La gravure du livre 8 : de courts traits horizontaux, à peine plus clairs que le fond."""
    R = random.Random(graine); a, b, d, e = zone; s = ''
    for _ in range(n): x, y, q = R.uniform(a, d), R.uniform(b, e), R.uniform(*l); s += f'M{x:.0f} {y:.0f}q{q/2:.0f} {R.uniform(-ond, ond):.0f} {q:.0f} 0'
    return tr(s, c, w)
def nue(x, y, w, c): return S([(x-w/2, y, 1), (x-w*.2, y-w*.030), (x+w*.15, y-w*.036), (x+w/2, y, 1), (x+w*.1, y+w*.022), (x-w*.25, y+w*.018)], c)
def rebord(f, c, d=(1.5, -1.1)): return filet(f, c, d)

# ------------------------------------------------------------ 4 : la tombe, vue droit d'en haut
def chapeau_haut(x, y, a, k, epaules, bord=NU, ruban=BL, nu=0):
    """Quelqu'un, vu du dessus, tourné vers a (degrés, 0 = vers le bas) : des épaules, un chapeau."""
    s = S([(-31, -3), (-25, -14), (-10, -16), (10, -16), (25, -14), (31, -3), (27, 11), (12, 13), (-12, 13), (-27, 11)], epaules)
    if nu: return au(x, y, k, s+S([(-9, 9), (0, 14), (9, 9), (7, -9), (0, -12), (-7, -9)], PA)+el(0, 0, 13, 14.5, NU)+tr('M-7 -8Q0 -12 7 -8', BL, 2), a)
    return au(x, y, k, s+el(0, 1, 21, 20, bord)+el(0, 0, 13, 12.4, ruban)+el(0, -1, 12, 11, teinte(bord, BL, .22))+tr('M0 -8V7', bord, 2.4)+tr('M-17 -9Q-12 -17 0 -18', BP, 1.8), a)
def p4():
    """Droit d'en haut : la fosse, ceux qui sont venus, d'un côté ; lui, seul, de l'autre."""
    R = random.Random(4); gx, gy = 540, 500; s = fond(NU)
    for w, h, c in ((1240, 1190, N1), (1010, 930, JB), (850, 730, JO), (690, 560, JA)): s += S([(gx+w/2*math.copysign(abs(math.cos(a))**.55, math.cos(a)), gy+20+h/2*math.copysign(abs(math.sin(a))**.55, math.sin(a))) for a in (2*math.pi*i/32 for i in range(32))], c, n=4)
    s += traits(46, (120, 120, 900, 900), JB, 5, (24, 90), 3, 3)+traits(40, (260, 280, 760, 760), JO, 6, (20, 80), 3, 3)
    # les autres tombes : des dalles, rang après rang
    for j in range(9):
        for i in range(7):
            x, y = 60+i*160+(j % 2)*0, 20+j*168
            if abs(x-gx) < 400 and abs(y-gy-10) < 400: continue
            t = min(1, (abs(x-gx)/620+abs(y-gy)/900)/1.35); c = teinte(BF, N2, t); s += D([(x-46, y-25), (x+58, y-25), (x+58, y+38), (x-46, y+38)], NU)+D([(x-52, y-32), (x+52, y-32), (x+52, y+30), (x-52, y+30)], c)+D([(x-52, y-32), (x+52, y-32), (x+52, y-26), (x-52, y-26)], teinte(c, BP, .35))+(tr(f'M{x-30} {y}H{x+26}M{x-14} {y-14}V{y+14}', teinte(c, NU, .45), 5) if (i+j) % 2 else tr(f'M{x-28} {y-6}H{x+28}M{x-28} {y+8}H{x+10}', teinte(c, NU, .45), 4))
    # la terre remuée, la fosse, le cercueil : le même rectangle que le télégramme
    s += g(f'translate({gx} {gy}) rotate(-3.2)', D([(-236, -112), (238, -116), (244, 118), (-240, 114)], JB)+D([(-216, -96), (216, -96), (216, 96), (-216, 96)], NU)+D([(-216, -96), (216, -96), (206, -82), (-206, -82)], '#4a3216')
        +D([(-186, -36), (-128, -66), (150, -46), (188, -30), (188, 32), (150, 48), (-128, 68), (-186, 38)], '#8a5a1c')+D([(-186, -36), (-128, -66), (150, -46), (188, -30), (168, -24), (144, -34), (-124, -50), (-168, -28)], '#b67c2a')+tr('M-104 0H118M-52 -26V26', PA, 8)+''.join(el(x, y, 4, 4, PA) for x, y in ((-160, -24), (-160, 26), (168, -18), (168, 20), (0, -46), (0, 48))))
    s += ''.join(tr(f'M{x} {gy-122}V{gy+122}', PS, 6) for x in (gx-118, gx+122))
    # leurs ombres, courtes, puis eux
    G_ = [(gx-222+i*111+R.uniform(-7, 7), gy-172+R.uniform(-6, 6), 0) for i in range(5)]+[(gx-280+i*112+R.uniform(-9, 9), gy-262+R.uniform(-8, 8), 0) for i in range(6)]+[(gx-296, gy-60, -78), (gx-290, gy+48, -96), (gx+300, gy-66, 80), (gx+296, gy+44, 98)]
    k = 1.52
    for x, y, a in G_: s += au(x+13, y+20, k, el(0, 0, 32, 20, '#3a2814', op=.75), a)
    for i, (x, y, a) in enumerate(G_): s += chapeau_haut(x, y, a+R.uniform(-8, 8), k, (N2, N1, '#1b2c4d')[i % 3], NU, (BL, JO, BF)[i % 3])
    s += au(gx+13, gy+260, 1.62, el(0, 0, 32, 20, '#3a2814', op=.75))+chapeau_haut(gx, gy+240, 180, 1.62, BL, nu=1)
    # deux grands pins, dans les coins
    for x, y, r in ((40, 60, 150), (1050, 1290, 200), (30, 1330, 150)):
        s += el(x+20, y+26, r, r, '#0a1020')+S([(x+r*(1+.07*(-1)**i)*math.cos(i*math.pi/11), y+r*(1+.07*(-1)**i)*math.sin(i*math.pi/11)) for i in range(22)], N1)+''.join(tr(f'M{x+r*.2*math.cos(a):.0f} {y+r*.2*math.sin(a):.0f}L{x+r*.86*math.cos(a):.0f} {y+r*.86*math.sin(a):.0f}', N2, 5) for a in (2*math.pi*i/14 for i in range(14)))
    return s

# ------------------------------------------------------------ 5 : du fond de la fosse, par les yeux de la mère
def penche(lum, coiffe='feutre'):
    """Quelqu'un qui se penche au bord : les épaules, la tête en avant."""
    def f(c_=None):
        n = c_ or NU; return S([(-34, 6, 1), (-31, -28), (-24, -41), (-11, -46), (11, -46), (24, -41), (31, -28), (34, 6, 1)], n)+S([(-7, -36, 1), (-6, -56, 1), (6, -56, 1), (7, -36, 1)], n)+S([(0, -84), (9, -81), (12.6, -71), (11, -58), (5, -49), (-5, -49), (-11, -58), (-12.6, -71), (-9, -81)], n)+{'feutre': S([(-23, -69), (-13, -75), (13, -75), (23, -69), (12, -64), (-12, -64)], n)+S([(-12, -72, 1), (-11, -87), (-4, -91), (0, -88), (4, -91), (11, -87), (12, -72, 1)], n), 'foulard': S([(0, -88), (12, -84), (17, -69), (15, -52), (22, -40), (-22, -40), (-15, -52), (-17, -69), (-12, -84)], n), 'nu': ''}[coiffe]
    return rebord(f, lum, (1.2, -1.2))
def p5():
    """Vu du fond de la fosse. Tous se penchent pour la voir. Lui a tourné le dos."""
    s = fond(NU); A = [(168, 176), (912, 134), (926, 664), (182, 706)]; O = [(-60, -120), (1140, -120), (1140, 1460), (-60, 1460)]
    # les quatre parois de terre
    for i, c in enumerate((N1, '#101b35', N2, '#101b35')):
        a, b, d, e = A[i], A[(i+1) % 4], O[(i+1) % 4], O[i]; s += D([a, b, d, e], c); R = random.Random(i+3)
        for v0, col in ((.40, teinte(c, '#4a3216', .45)), (.24, '#3c2a16'), (.12, '#5a3f1a')): F_ = [(mix(mix(a[0], b[0], t/12), mix(e[0], d[0], t/12), v0*(1+R.uniform(-.13, .13))), mix(mix(a[1], b[1], t/12), mix(e[1], d[1], t/12), v0*(1+R.uniform(-.13, .13)))) for t in range(13)]; F_[0], F_[-1] = [tuple(mix(u[z], w[z], v0) for z in (0, 1)) for u, w in ((a, e), (b, d))]; s += D([a, b]+F_[::-1], col)
        for q in range(9):
            v = (q+.6)/9.4; P1, P2 = [tuple(mix(u[z], w[z], v**1.35) for z in (0, 1)) for u, w in ((a, e), (b, d))]; m = [(mix(P1[0], P2[0], t/8)+R.uniform(-5, 5), mix(P1[1], P2[1], t/8)+R.uniform(-9, 9)*(1+v)) for t in range(9)]
            for t in range(8):
                if R.random() < .66: s += tr(L(m[t], m[t+1]), teinte(c, BL, .26), 3.4)
        for q in range(9): u, v = R.random(), R.uniform(.12, .9); x, y = (mix(mix(a[z], b[z], u), mix(e[z], d[z], u), v) for z in (0, 1)); k = 8+20*v; s += S([(x-k, y+k*.2), (x-k*.5, y-k*.6), (x+k*.6, y-k*.5), (x+k, y+k*.2), (x+k*.3, y+k*.6), (x-k*.5, y+k*.6)], teinte(c, BL, .30))
    for i in range(4): s += tr(L(A[i], O[i]), NU, 5)
    herbes = ''; R = random.Random(12)
    for i in range(4):
        a, b = A[i], A[(i+1) % 4]; cx, cy = 547, 420
        for q in range(46 if i % 2 == 0 else 30): u = R.random(); x, y = mix(a[0], b[0], u), mix(a[1], b[1], u); dx, dy = ((0, 1), (-1, 0), (0, -1), (1, 0))[i]; h = R.uniform(12, 34); z = R.uniform(-9, 9); herbes += tr(f'M{x:.0f} {y:.0f}q{dx*h*.5+(z if dy else 0)*.2:.0f} {dy*h*.5+(z if dx else 0)*.2:.0f} {dx*h+(z if dy else 0):.0f} {dy*h+(z if dx else 0):.0f}', '#3c2a16', 5)
    # le ciel, le soleil, et lui, qui s'en va
    sx, sy = 540, 420; ciel = fond(JA)+S([(100, 520, 1), (380, 500), (700, 530), (1000, 498, 1), (1000, 760, 1), (100, 760, 1)], '#f6c04a')+traits(20, (190, 160, 860, 470), JO, 9, (40, 150), 3.4)+nue(300, 330, 230, '#f8d27c')+nue(800, 270, 220, '#f8d27c')+el(sx, sy, 172, 172, '#f8d27c')+el(sx, sy, 142, 142, PA)
    ciel += au(543, 676, 1.92, rebord(_meursault_dos, '#fffaf0', (-1.5, -.8)))
    s += clip(poly(A), ciel)
    # ceux qui se penchent, tout autour
    G_ = [(262+i*112, 176-i*6.3, 180+(-4, 5, 0, -3, 4, -5)[i], ('feutre', 'foulard', 'feutre', 'nu', 'feutre', 'foulard')[i], 1.62) for i in range(6)]
    G_ += [(170, 330, 93, 'feutre', 1.62), (176, 470, 86, 'foulard', 1.62), (917, 300, -92, 'foulard', 1.62), (921, 436, -88, 'feutre', 1.62), (924, 566, -84, 'nu', 1.6), (180, 602, 82, 'nu', 1.6)]
    for x, y, a, co, k in G_: s += clip(poly(A), au(x, y, k, penche(PA, co), a))
    s += herbes+tr(poly(A), '#3c2a16', 15)+tr(L(A[3], A[2]), JB, 6)
    return s

# ------------------------------------------------------------ 6 et 7 : la veillée
def _assis8(c_=None, cig=1):
    """Lui, assis, de profil : une masse, la chemisette, le bol sur le genou."""
    from scene import membre
    n, b, bo, col = c_ or NU, c_ or BL, c_ or '#184a86', c_ or PA; so = lambda x: S([(x-5, 0, 1), (x-5, -7), (x+3, -8), (x+14, -2.6), (x+14, 0, 1)], n)
    s = S([(-10, -54), (0, -57), (24, -56), (33, -52), (34, -42), (31.6, -5, 1), (22, -5, 1), (21, -38), (-8, -39)], n)+so(27)
    s += S([(-6, -104.6), (1, -105.4), (7.4, -101), (9.8, -90), (9, -72), (9.6, -45, 1), (-10, -44, 1), (-11.4, -72), (-12.4, -90), (-10.4, -100.6)], b)+S([(-10.4, -100.6), (-12.4, -90), (-11.4, -72), (-10, -44, 1), (-3.6, -44, 1), (-5.4, -73), (-5, -95)], bo)
    s += g('translate(-1 9) rotate(3 0 -112)', S(TETE, n)+S([(-6.6, -113, 1), (-5.4, -118, 1), (0, -115), (4.6, -116.4, 1), (6.6, -111.6, 1), (0, -110.6)], col))
    if cig: s += membre([(9, -86), (16, -82), (16.4, -105)], (3, 3, 2), n)+S([(-3, -98), (3, -99), (12, -88), (12.4, -81), (6, -80), (-2, -86)], b)
    return s
def siege(k=1, c=NU, l=JO): return tr('M-15 0L-13 -44L-18 -94M15 0V-43M-14 -19H15', c, 4.4)+S([(-18, -48, 1), (17, -47, 1), (17.6, -41, 1), (-17, -40, 1)], l)
def pleureur(c, l, co='foulard'):
    """Assis, la tête basse. Un seul contour ; le même pour tous."""
    def f(c_=None):
        n = c_ or c; s = S([(-13, -44, 1), (-15, -70), (-12, -88), (-3, -97), (8, -95), (13, -84), (12, -68), (20, -58), (32, -53), (34, -43), (32, -5, 1), (22, -5, 1), (21, -38, 1)], n)+S([(27-5, 0, 1), (22, -7), (30, -8), (41, -2.6), (41, 0, 1)], n)
        return s+g('translate(10 -92) rotate(48)', S([(-5, 6, 1), (-9, -8), (-8, -19), (-1, -25), (6, -24), (9.6, -17), (9, -12), (10.6, -8), (8.4, -4), (6, 4, 1)], n)+{'foulard': S([(-1, -27), (6, -26), (7, -16), (3, -6), (-2, 8), (-12, 6), (-12, -10), (-9, -21)], n), 'chignon': el(-9, -19, 6, 5.4, n), 'nu': ''}[co])
    return siege(c=c, l=teinte(c, l, .5))+rebord(f, l, (1.2, -1.2))
def goutte(x, y, r, c): return S([(x, y-r*2.3, 1), (x+r*.8, y-r*.4), (x+r*.7, y+r*.7), (x, y+r*1.05), (x-r*.7, y+r*.7), (x-r*.8, y-r*.4)], c)
def bol(x, y, k): return au(x, y, k, S([(-8, -10, 1), (8, -10, 1), (6.4, -3), (3.4, 0, 1), (-3.4, 0, 1), (-6.4, -3)], PA)+S([(3, -10, 1), (8, -10, 1), (6.4, -3), (3.4, 0, 1), (1, 0, 1)], PS)+el(0, -10, 8, 1.8, '#c99a5a'))
def biere(cx, sol, m, c1='#8a5a1c', c2='#b67c2a', c3=PA):
    """Le cercueil fermé sur ses chevalets en X, vu de profil. m : pixels par mètre."""
    s = ''
    for a in (-.62, .62): X = cx+a*m; s += tr(L((X-.2*m, sol), (X+.16*m, sol-.62*m))+L((X+.2*m, sol), (X-.16*m, sol-.62*m)), NU, .065*m)
    l, a, b = 1.03*m, sol-.62*m, sol-.97*m
    return s+D([(cx-l, a-.05*m), (cx-l*.94, a), (cx+l*.94, a), (cx+l, a-.05*m), (cx+l, b), (cx-l, b)], c1)+D([(cx-l, b), (cx+l, b), (cx+l*.93, b-.12*m), (cx-l*.93, b-.12*m)], c2)+tr(f'M{cx-l:.0f} {b:.0f}H{cx+l:.0f}', c3, max(2, .02*m))+''.join(el(cx+q*l*.44, b+.17*m, .022*m, .022*m, c3) for q in (-2, -1, 0, 1, 2))
LUNE = (552, 404, 252)
def baie(trait=7):
    # la grande baie vitrée, la nuit derrière
    B_ = lambda e: f'M{96-e} {862}V{430-e*.2:.0f}C{96-e} {150-e} {300} {54-e} 540 {54-e}S{984+e} {150-e} {984+e} {430-e*.2:.0f}V862Z'; mx, my, mr = LUNE
    nuit = fond(N2)+S([(0, 600, 1), (300, 570), (700, 610), (1080, 575, 1), (1080, 900, 1), (0, 900, 1)], '#1d4680')+traits(34, (90, 90, 960, 560), '#25548f', 7, (40, 170), 3.4)+nue(240, 300, 250, '#25548f')+nue(880, 220, 260, '#25548f')
    nuit += el(mx, my, mr+34, mr+34, BL)+el(mx, my, mr, mr, PA)
    # le lait dans le café : une spirale de deux tons
    def spire(a0, tours, ep, c):
        A_, C_ = [], []
        for i in range(121): u = i/120; a = a0+2*math.pi*tours*u; q = mr*.97*(1-u)**.92; e = ep*math.sin(math.pi*min(1, u*1.02))**.7*(1-.45*u); A_.append((mx+(q+e)*math.cos(a), my+(q+e)*math.sin(a))); C_.append((mx+max(0, q-e)*math.cos(a), my+max(0, q-e)*math.sin(a)))
        return D(A_+C_[::-1], c)
    nuit += clip(rond(mx, my, mr), spire(math.pi, 1.75, 34, '#d9b27a')+spire(math.pi+.2, 1.7, 13, '#b98a4e'))
    s = p(B_(16), BL)+clip(B_(0), nuit)
    for x in (318, 762): s += tr(f'M{x} {74 if x < 540 else 74}V862', NU, trait)
    s += tr('M96 300H984M96 610H984', NU, trait)+tr(B_(0), NU, trait+2)
    return s
def p6():
    """La veillée, la nuit. Il fume ; la fumée monte et tourne dans la lune comme le lait dans le café."""
    s = fond(NU)
    for i in range(18): s += D([(i*62-10, -10), (i*62+22, -10), (i*62+22, 862), (i*62-10, 862)], N1)
    s += traits(26, (0, 60, 1000, 840), N2, 3, (10, 26), 3)
    mx, my, mr = LUNE; s += baie()
    # le sol
    s += D([(-10, 862), (1100, 862), (1100, 1400), (-10, 1400)], N1)+D([(-10, 862), (1100, 862), (1100, 868), (-10, 868)], BL)+''.join(tr(f'M{540+(x-540)*.62:.0f} 868L{540+(x-540)*1.7:.0f} 1400', NU, 4) for x in range(-300, 1400, 140))+traits(30, (0, 900, 1000, 1340), N2, 12, (50, 190), 3.4)
    k, x, y = 2.75, 330, 884; m = k*138/1.76
    s += el(800, y+4, 250, 13, NU)+el(x+20, y+4, 120, 12, NU)+biere(792, y, m)
    s += au(x, y, k, siege()+rebord(_assis8, PA, (1.1, -1.0))+tr('M15.6 -107.6L27 -109', '#fffaf0', 2.2)+el(27.6, -109.1, 1.6, 1.6, JA))+bol(x+25*k, y-56*k, k*1.05)
    # la fumée : un seul ruban, de la cigarette à la spirale
    P0, P1, P2, P3 = (x+27.6*k, y-111*k), (x+36*k, 470), (mx-mr*.95, 540), (mx-mr*.955, my-4); A_, C_ = [], []
    for i in range(41):
        u = i/40; q = [(1-u)**3*a+3*u*(1-u)**2*b+3*u*u*(1-u)*c_+u**3*d for a, b, c_, d in zip(P0, P1, P2, P3)]; e = 1.6+9*math.sin(math.pi*u)**1.2; A_.append((q[0]-e, q[1])); C_.append((q[0]+e, q[1]))
    return s+D(A_+C_[::-1], '#d9b27a')
def p7():
    """On recule : il était au milieu des autres. Tous pleurent, lui non. Leurs larmes font une eau au sol."""
    s = fond(NU)
    for i in range(24): s += D([(i*46-10, -10), (i*46+13, -10), (i*46+13, 1010), (i*46-10, 1010)], N1)
    # la même baie qu'au 6, vue de plus loin, avec la même lune
    s += g('translate(276.2 -4) scale(.49)', baie(9))
    CO = ('foulard', 'nu', 'chignon', 'foulard', 'nu'); R = random.Random(8); k = 1.36; m = k*138/1.76
    def rang(y, xs, c, l, eau, larmes, kk=k):
        o = D([(-10, y-3), (1100, y-3), (1100, y+240), (-10, y+240)], eau)+D([(-10, y-3), (1100, y-3), (1100, y+2), (-10, y+2)], teinte(eau, BP, .45))+traits(16, (0, y+14, 1020, y+50), teinte(eau, BP, .22), int(y), (30, 120), 3.2)
        for i, x in enumerate(xs):
            sg = 1 if x < 560 else -1; o += au(x, y, kk, pleureur(c, l, CO[(i*2+int(y)) % 5]), 0, sg); gx = x+sg*31*kk
            for q, h in enumerate((-78, -58, -34)): o += goutte(gx+sg*q*1.5, y+(h+(i*7) % 9)*kk, (4.2, 5.4, 6.4)[q], larmes)
            o += el(gx, y+9, 26, 5, 'none', larmes, 3)+el(gx, y+9, 11, 2.2, 'none', larmes, 2.4)
        return o
    s += rang(430, [70+i*117 for i in range(4)]+[1010-i*117 for i in range(4)], '#0f1e3b', BP, '#17345f', BP, 1.24)
    s += rang(662, [70, 192, 314, 952, 1070], '#132a52', BP, '#1b4a86', BP)
    xh, yh = 452, 662; s += el(xh+22, yh+9, 56, 6, '#17345f')+biere(682, yh, m)+au(xh, yh, k*1.04, siege()+rebord(_assis8, PA, (1.3, -1.1))+tr('M15.6 -107.6L27 -109', '#fffaf0', 2.6)+el(27.6, -109.1, 2, 2, JA))+bol(xh+25*k, yh-57*k, k*1.1)
    s += tr(f'M{xh+29*k:.0f} {yh-117*k:.0f}c10 -26 -18 -40 -4 -66s-14 -34 2 -58', PS, 4)
    s += rang(894, [16, 148, 280, 412]+[1066, 934, 802, 670], NU, BP, BL, BP, 1.54)
    # l'eau, devant nous
    s += S([(-10, 1010, 1), (260, 1000), (560, 1014), (820, 1000), (1100, 1012, 1), (1100, 1400, 1), (-10, 1400, 1)], '#1b4f90')+S([(-10, 1170, 1), (300, 1158), (640, 1176), (1100, 1160, 1), (1100, 1400, 1), (-10, 1400, 1)], '#184478')
    return s+traits(44, (0, 1030, 1000, 1350), BF, 21, (40, 180), 3.6, 5)+''.join(el(x, y, r, r*.2, 'none', BP, 3) for x, y, r in ((200, 1110, 44), (200, 1110, 20), (850, 1130, 52), (850, 1130, 24), (520, 1240, 60), (520, 1240, 28)))

# ------------------------------------------------------------ 8 et 9 : la mer
def _flotte(c_=None):
    """Lui, sur le dos, qui se laisse porter. Repère : la ligne d'eau à 0, la tête à gauche."""
    n, b = c_ or NU, c_ or BP
    s = S([(-70, -3), (-62, -10), (-52, -9), (-46, -4), (-34, -8), (-18, -10), (-2, -7), (14, -5), (30, -4), (46, -5), (60, -4), (68, -11, 1), (72, -10, 1), (71, 2), (58, 5), (40, 6), (22, 8), (4, 11), (-16, 12), (-36, 9), (-48, 5), (-60, 7), (-69, 4)], n)
    return s+S([(-3, -7.2, 1), (19, -4.8, 1), (18, 8.2, 1), (-3, 11.4, 1)], b)
def p8():
    """Le lendemain. L'eau est montée, il flotte. Les chaises de la veillée sont au fond."""
    y0 = 452; s = fond(JA)+S([(-10, 300, 1), (300, 282), (700, 306), (1100, 284, 1), (1100, 470, 1), (-10, 470, 1)], '#f6c04a')+traits(24, (0, 30, 980, 280), JO, 4, (50, 190), 3.6)+nue(220, 176, 300, '#f8d27c')+nue(880, 110, 270, '#f8d27c')+nue(820, 262, 220, PA)
    sx = 540; s += el(sx, 286, 158, 158, '#f8d27c')+el(sx, 286, 128, 128, PA)
    s += D([(760, y0), (1100, y0), (1100, y0-16), (770, y0-14)], NU)+D([(782, y0-12), (800, y0-12), (797, y0-68), (785, y0-68)], NU)+el(791, y0-72, 8, 8, PA)+S([(96, y0-6, 1), (176, y0-6, 1), (160, y0+8), (110, y0+8)], NU)+D([(132, y0-8), (132, y0-96), (174, y0-14)], PA)+D([(127, y0-8), (127, y0-82), (98, y0-12)], PS)
    # la profondeur, par grandes nappes
    for i, (y, c) in enumerate(((y0, BF), (560, BL), (700, '#1c5294'), (850, '#194479'), (1000, '#15345f'), (1130, N1))): s += S([(-10, y, 1)]+[(x, y+(0 if i == 0 else 13*math.sin(x/150+i*1.9))) for x in range(90, 1080, 90)]+[(1100, y, 1), (1100, 1400, 1), (-10, 1400, 1)], c)
    s += D([(-10, y0-2), (1100, y0-2), (1100, y0+5), (-10, y0+5)], PA)+traits(30, (0, 480, 960, 690), '#5a96d8', 5, (40, 170), 3.8, 5)+traits(26, (0, 720, 960, 980), BL, 6, (40, 170), 3.6, 5)+''.join(D([(sx-w, y), (sx+w, y), (sx+w*.86, y+6), (sx-w*.86, y+6)], '#cfe0ea') for y, w in ((478, 96), (498, 64), (520, 78), (545, 36)))
    # au fond : la nuit d'hier
    F = '#2a5a96'; s += S([(-10, 1250, 1), (260, 1222), (560, 1246), (840, 1218), (1100, 1240, 1), (1100, 1400, 1), (-10, 1400, 1)], NU)+traits(18, (0, 1270, 980, 1350), N2, 8, (40, 160), 3.4)
    def ch(x, y, a, k, sg=1): return au(x, y, k, tr('M-15 0L-13 -44L-18 -94M15 0V-43M-14 -19H15', F, 4.6)+S([(-18, -48, 1), (17, -47, 1), (17.6, -41, 1), (-17, -40, 1)], F), a, sg)
    s += ch(150, 1246, -6, 1.25)+ch(302, 1240, 14, 1.25, -1)+ch(890, 1228, 5, 1.25, -1)+ch(1010, 1232, -92, 1.2)
    b = 100; cx, cy = 590, 1244; s += g(f'rotate(3 {cx} {cy})', D([(cx-103, cy-6), (cx+103, cy-6), (cx+103, cy-40), (cx-103, cy-40)], F)+D([(cx-103, cy-40), (cx+103, cy-40), (cx+95, cy-52), (cx-95, cy-52)], BF)+tr(f'M{cx-103} {cy-40}H{cx+103}', N1, 3))
    for i in range(9): x, y = 700+i*24+10*math.sin(i*2), 800-i*7+22*math.sin(i*1.7); s += S([(x-13, y, 1), (x, y-5), (x+12, y, 1), (x, y+5)], N1)+D([(x-11, y), (x-19, y-6), (x-19, y+6)], N1)
    # lui
    s += au(sx, y0+2, 1.95, rebord(_flotte, PA, (.3, -1.5)))+''.join(tr(f'M{sx-w} {y0+4+q}q{w} {9} {2*w} 0', c, 3.4) for w, q, c in ((190, 8, PA), (236, 20, BP)))
    return s
def _tete(marie=0):
    def f(c_=None):
        n = c_ or NU; s = S([(-23, 26, 1), (-20, 12), (-10, 5), (-5.4, 1), (-5.4, -6, 1), (4.6, -6, 1), (5, 2), (11, 7), (17, 14), (20, 26, 1)], n)
        if marie: s = S([(-17, 26, 1), (-15, 13), (-8, 6), (-4.4, 0), (-4.4, -6, 1), (3.4, -6, 1), (4, 3), (9, 9), (13, 16), (15, 26, 1)], n)
        return s+g('translate(0 112)', S(TETE, n))+(S([(-6, -26), (-13, -25), (-16.6, -18), (-13, -11.4), (-7, -11)], n)+S([(-8.6, -14), (-9, -22), (-2, -28), (5, -26.6), (3, -22), (-2, -18)], n) if marie else '')
    return f
def p9():
    """Deux têtes à fleur d'eau, devant le soleil : il a retrouvé Marie."""
    hy, sx, sy = 640, 540, 446; s = fond(JA)+S([(-10, 420, 1), (260, 400), (700, 428), (1100, 398, 1), (1100, 660, 1), (-10, 660, 1)], '#f6c04a')+traits(34, (0, 30, 980, 400), JO, 14, (50, 200), 3.6)+nue(200, 236, 320, '#f8d27c')+nue(900, 158, 290, '#f8d27c')
    s += el(sx, sy, 246, 246, '#f8d27c')+el(sx, sy, 204, 204, PA)+nue(330, 380, 250, '#f8d27c')+nue(800, 330, 230, '#fbe3a8')
    s += S([(-10, hy, 1), (90, hy-34), (190, hy-46), (280, hy-16), (330, hy, 1)], JO)+S([(800, hy, 1), (900, hy-22), (1000, hy-50), (1100, hy-30, 1), (1100, hy, 1)], JO)
    for i, (y, c) in enumerate(((hy, BF), (742, BL), (880, '#1c5294'), (1040, '#194479'), (1210, '#15345f'))): s += S([(-10, y, 1)]+[(x, y+(0 if i == 0 else 10*math.sin(x/130+i*2.3))) for x in range(90, 1080, 90)]+[(1100, y, 1), (1100, 1400, 1), (-10, 1400, 1)], c)
    s += traits(60, (0, 660, 980, 1340), '#4d8bd0', 15, (40, 190), 3.8, 5)+traits(30, (0, 860, 980, 1340), NU, 16, (40, 170), 3.6, 5)
    R = random.Random(3)
    for i in range(17): y = 806+i*33; w = 118*(1-.035*i)*R.uniform(.55, 1.1); x = sx+R.uniform(-24, 24); s += S([(x-w, y+4, 1), (x, y-1), (x+w, y+4, 1), (x, y+10)], PA if i % 3 else '#f8d27c')
    k = 4.5; y = 706
    for x, sg, q in ((458, 1, 0), (622, -1, 1)):
        s += el(x, y+60, 128, 17, 'none', BP, 4)+au(x, y-24, k, clip('M-40 -40H40V20H-40Z', rebord(_tete(q), '#fffaf0', (-.8, -.7))), 0, sg)+el(x+sg*-2, y+63, 92, 10, '#1c5294')+tr(f'M{x-92} {y+62}q92 -14 184 0', PA, 4)
        s += ''.join(D([(x-w, y+88+i*17), (x+w, y+88+i*17), (x+w*.8, y+96+i*17), (x-w*.8, y+96+i*17)], NU) for i, w in enumerate((52, 34, 40, 20)))
    return s
if __name__ == '__main__':
    import cv2
    d = Path(sys.argv[1]); d.mkdir(parents=True, exist_ok=True)
    for n in (sys.argv[2:] or range(4, 10)): cv2.imwrite(str(d/f'p{n}.png'), cv2.cvtColor(rendu(globals()[f'p{n}']()), cv2.COLOR_RGB2BGR))
