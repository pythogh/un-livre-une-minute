"""Plans 1 à 4 sans soleil, et 7 à 10 recomposés : deux idées pour chacun, images fixes (31 décembre 2026, à choisir).
   python3 livres/12-zola-germinal/affiche/nouvelles.py out/germinal-nouv [noms…]      a1…a4 les feux · b1…b4 la fente de jour · c7…c10 l'ouverture de lumière · d7…d10 le pain, les sous, les cheminées"""
import sys, math, random, functools, re
import ouverture6 as O6, recul as RC, etienne as ET
from ouverture6 import *
del vue
T = ['#0d0a06', '#15100a', '#1c150a', '#2a1f0b', '#35280d', '#4b380f', '#6d5314', '#8a6817', '#a87f1c', '#cb9a20', '#e3b32b', '#f2c933', '#f8e08a', CRE, BLANC]
def ton(k): k = max(0, min(len(T)-1.001, k)); i = int(k); return teinte(T[i], T[i+1], k-i)
def lin(P, c, w, o=1): return tr('M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in P), c, w, o)
def deg(id_, x, y, r, c, o, a=.0): return f'<radialGradient id="{id_}" gradientUnits="userSpaceOnUse" cx="{x}" cy="{y}" r="{r}"><stop offset="{a}" stop-color="{c}" stop-opacity="{o}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'+p('M-20 -20H1110V1400H-20Z', f'url(#{id_})')
def neige2(n=90, g_=5, vent=26):
    r = random.Random(g_); s = ''
    for _ in range(n): x, y, q = r.uniform(0, 1080), r.uniform(0, 1360), r.choice((1.8, 2.4, 3.2, 4.4)); s += tr(f'M{x:.0f} {y:.0f}l{-vent*q/4:.1f} {vent*q/9:.1f}', '#f8e08a', q, r.choice((.35, .55, .8)))
    return s
# ============================================================ A · les feux de la mine, la nuit (I, 1 : trois brasiers « comme suspendus »)
HA = 600; FX_, FY_ = 640, 470                                                 # l'horizon ; le foyer
FEUX = [(560, 482, .8), (648, 452, 1.15), (742, 476, .9)]
def flammes(x, y, e, g_=1):
    r = random.Random(g_); f = lambda P: [(x+a*e, y+b*e, *c) for a, b, *c in P]
    s = S(f([(-34, 0), (-40, -30), (-22, -62), (-27, -96), (-4, -72), (4, -128), (18, -80), (33, -92), (30, -52), (40, -26), (30, 2)]), '#cb9a20')+S(f([(-24, 0), (-28, -26), (-12, -52), (-12, -70), (0, -52), (6, -92), (16, -54), (26, -58), (23, -28), (26, -6), (12, 4)]), '#f2c933')+S(f([(-13, 0), (-15, -20), (-3, -38), (4, -60), (10, -34), (15, -16), (12, 2)]), BLANC)
    return s
def corbeille(x, y, e):
    """La corbeille de fer où brûle la houille."""
    f = lambda a, b: (x+a*e, y+b*e); s = p(poly([f(-38, -24), f(38, -24), f(26, 14), f(-26, 14)]), '#e3b32b')
    for u in (-1, -.6, -.2, .2, .6, 1): s += lin([f(38*u, -24), f(26*u, 14)], NO, 4.6*e)
    s += lin([f(-41, -24), f(41, -24)], NO, 6.5*e)+lin([f(-32, -4), f(32, -4)], NO, 4.5*e)+lin([f(-28, 14), f(28, 14)], NO, 6*e)
    return s+lin([f(-24, 12), f(-34, 66)], NO, 5.5*e)+lin([f(24, 12), f(34, 66)], NO, 5.5*e)+lin([f(0, 14), f(0, 62)], NO, 5*e)
def fumee(dx=0, dy=0, k=1., pied=.8):
    """La fumée des feux, couchée par le vent, éclairée par-dessous : de grandes formes découpées."""
    tz = lambda y: mix(pied, 1, max(0, min(1, (470-y)/150)))
    f = lambda P: [(FX_+dx+(x-FX_)*k*tz(y), FY_+dy+(y-FY_)*k, *c) for x, y, *c in P]
    L = [([(600, 470, 1), (560, 380), (470, 320), (420, 210), (250, 170), (120, 40), (-60, -10), (-300, -80, 1), (-300, -400, 1), (1400, -400, 1), (1200, 60), (1010, 90), (930, 190), (800, 250), (770, 350), (700, 410), (690, 470, 1)], 3.2),
         ([(606, 470, 1), (585, 400), (500, 330), (470, 230), (330, 170), (240, 60), (60, -20), (-200, -300, 1), (900, -300, 1), (880, 60), (790, 130), (770, 230), (700, 300), (700, 390), (684, 470, 1)], 4.4),
         ([(612, 470, 1), (606, 420), (540, 350), (530, 260), (430, 190), (400, 90), (270, 10), (190, -200, 1), (640, -200, 1), (690, 40), (650, 130), (700, 210), (650, 290), (684, 370), (680, 470, 1)], 5.8),
         ([(618, 470, 1), (624, 430), (578, 372), (590, 300), (520, 230), (530, 150), (470, 90), (540, 96), (600, 160), (590, 220), (650, 280), (628, 350), (668, 410), (674, 470, 1)], 7.6),
         ([(626, 470, 1), (634, 440), (604, 392), (622, 340), (590, 300), (640, 340), (632, 390), (660, 430), (666, 470, 1)], 9.4)]
    return ''.join(S(f(P), ton(c)) for P, c in L)
def terril(k=1.):
    s = S([(300, HA+30, 1), (392, 560), (470, 500), (520, 484), (590, 470), (648, 462), (720, 470), (790, 494), (860, 548), (960, HA+30, 1)], NO)
    s += trait(courbe([(470, 499), (520, 483), (590, 469), (648, 461), (720, 469), (790, 493)], 8), 6, 4, '#f2c933')
    r = random.Random(4)
    for _ in range(120):
        x = r.uniform(380, 900); h = 1-abs(x-645)/330; y = HA+6-r.random()*h*108; l = 1-(HA-y < h*70)*.4; s += lin([(x, y), (x+r.uniform(8, 30), y+r.uniform(3, 12))], ton(2+4*max(0, (HA-y)/150)*r.random()+1.4*r.random()), r.uniform(2, 4))
    return s
def fosse_loin(x, b, e, c):
    """Le chevalement, la cheminée et les toits, au loin."""
    f = lambda a, v: (x+a*e, b-v*e); s = p(poly([f(-120, 0), f(-120, 44), f(-84, 62), f(-46, 44), f(-46, 60), f(-12, 78), f(24, 60), f(24, 40), f(90, 40), f(90, 0)]), c)
    for a, a2 in ((-30, -9), (30, 9), (74, 12)): s += lin([f(a, 0), f(a2, 150)], c, 5*e)
    s += lin([f(-20, 60), f(17, 98)], c, 3*e)+lin([f(20, 60), f(-16, 98)], c, 3*e)+el(*[round(v, 1) for v in f(0, 158)], 23*e, 23*e, 'none', c, 5*e)+''.join(lin([f(0, 158), f(23*math.cos(i*math.pi/4), 158+23*math.sin(i*math.pi/4))], c, 2*e) for i in range(8))
    return s+p(poly([f(-98, 40), f(-94, 190), f(-80, 190), f(-76, 40)]), c)
def route_x(u): return 640-100*u**.8+26*math.sin(u*3.4)                          # le milieu de la route, de l'horizon (0) à nous (1)
def route_l(u): return 5+250*u**1.35
def sol_nuit(graine=3):
    """La plaine rase : les betteraves en sillons, la route pavée droit devant, éclairées de loin par les feux."""
    b = HA; s = p(f'M-20 {b}H1100V1400H-20Z', ton(1.6)); r = random.Random(graine)
    U = [i/40 for i in range(41)]; Y = lambda u: b+u**1.5*790
    for k in range(-26, 27):                                                   # les sillons filent vers l'horizon
        if k == 0: continue
        P = [(route_x(u)+(route_l(u)+18*u)*(1 if k > 0 else -1)+(abs(k)-1)*(9+150*u**1.25)*(1 if k > 0 else -1), Y(u)) for u in U]
        for i in range(0, 40, 1):
            (x0, y0), (x1, y1) = P[i], P[i+1]
            if not -120 < x0 < 1200 or r.random() < .10: continue
            u = U[i]; d = math.hypot((x0-FX_)/520, (y0-b)/620); l = max(0, 1-d); s += lin([(x0, y0), (x1, y1)], ton(2.4+7.4*l**1.3*r.uniform(.6, 1.1)), 1.2+8*u)
    W = [(route_x(u)-route_l(u), Y(u)) for u in U]+[(route_x(u)+route_l(u), Y(u)) for u in U[::-1]]; s += p(poly(W), ton(2.0))
    pv = ''; y = b+3
    while y < 1400:                                                            # les pavés
        u = ((y-b)/790)**(1/1.5); h = 3+30*u; w0 = 2*route_l(u); n = 9; x = route_x(u)-w0/2+(r.random()-.5)*w0/n
        for i in range(n+1):
            w = w0/n*r.uniform(.86, 1.02); c_ = abs((x+w/2-route_x(u))/(w0/2)); l = max(0, 1-(y-b)/900)*(1-.45*c_**2); q = r.uniform(.75, 1.12)
            pv += p(poly([(x+r.uniform(0, 2*u), y+r.uniform(0, 2*u)), (x+w*.93, y+r.uniform(0, 3*u)), (x+w*.93-r.uniform(0, 3*u), y+h*.84), (x+r.uniform(0, 4*u), y+h*.86)]), ton(2.4+4.2*l*q+4.6*l*(1-c_)*q))+lin([(x+w*.1, y+1), (x+w*.84, y+1)], ton(3.6+8.6*l*q*(1-.35*c_)), 1.2+2.6*u); x += w0/n
        y += h
    return s+clip(poly(W), pv)
def ciel_nuit(): return fond(ton(1.0))+S([(-40, 250, 1), (200, 210), (520, 280), (820, 230), (1120, 290, 1), (1120, 620, 1), (-40, 620, 1)], ton(1.7))+S([(-40, 440, 1), (240, 420), (520, 450), (860, 430), (1120, 470, 1), (1120, 620, 1), (-40, 620, 1)], ton(2.6))
def decor_a(): return ciel_nuit()+fumee()+fosse_loin(250, HA+4, .82, ton(1.1))+fosse_loin(980, HA+4, .5, ton(1.5))+''.join(flammes(x, y-14*e, e*.86, i) for i, (x, y, e) in enumerate(FEUX))+terril()+''.join(corbeille(x, y-26*e, e*.62) for x, y, e in FEUX)+sol_nuit()
def dos(x, y, h, cyc, coiffe='casquette', c=NO, bord=CRE, m=1., dx=2.4):
    """De dos, la marche de la série projetée (de_dos) ; veste courte, col relevé, casquette, mains dans les poches."""
    def f(k):
        ja, (a, b_, bas, ep, _) = W_.de_dos(cyc, m=m, c=k, largeur=1.42, decale=1.2); e = -48+b_*.5
        t = p(poly(lissage([(-6, -115), (-15.5, -110), (-18.6, -100), (-21.6, -84), (-20.4, -74), (-13.4, -64), (-14.4, e, 1), (0, e+1.6), (14.4, e, 1), (13.4, -64), (20.4, -74), (21.6, -84), (18.6, -100), (15.5, -110), (6, -115)], 8)), k)+p(poly(lissage([(-8, -110), (-7.4, -118.6, 1), (0, -120), (7.4, -118.6, 1), (8, -110)], 5)), k)
        h_ = tr('M0 -112V-122', k, 9)+p(poly(lissage([(-6.6, -118), (-7.6, -126), (0, -131), (7.6, -126), (6.6, -118), (0, -115)], 6)), k)
        h_ += {'casquette': p(poly(lissage([(-9.4, -124.6), (-9.8, -130), (-5, -135.4), (4, -135.8), (9.8, -130.6), (9.4, -124.6), (0, -123)], 6)), k), 'fichu': p(poly(lissage([(-8.6, -122), (-7.6, -131), (0, -135.6), (7.6, -131), (8.6, -122), (5, -110), (0, -104, 1), (-5, -110)], 6)), k), 'cuir': p(poly(lissage([(-12, -125.6, 1), (-8, -128), (-6.6, -134), (0, -137), (6.6, -134), (8, -128), (12, -125.6, 1), (0, -123.6)], 6)), k), 'nu': p(poly(lissage([(-8, -122), (-8.4, -130), (0, -135.6), (8.4, -130), (8, -122), (0, -119)], 6)), k)}[coiffe]
        return ja+g(f'translate({a:.2f} {b_:.2f}) rotate({bas:.2f} 0 -56)', t+g(f'translate(0 0) rotate({-bas*.6:.2f} 0 -112)', h_))
    e = h/138; return (g(f'translate({x+dx} {y-dx*.7:.1f}) scale({e:.4f})', f(bord)) if bord else '')+g(f'translate({x} {y}) scale({e:.4f})', f(c))
def ombre_dos(x, y, h, cyc, L=1.25, c='#1c150a', op=.85, inc=0.):
    e = h/138; q = dos(0, 0, 138, cyc, c=c, bord=None); return g(f'matrix({e*1.06:.4f} 0 {-inc:.4f} {-e*L:.4f} {x:.1f} {y:.1f})', q, op)
UY = lambda y: ((y-HA)/790)**(1/1.5)
def lui_a(y=1040, h=300, cyc=.1): x = route_x(UY(y)); return ombre_dos(x, y-6, h, cyc, inc=(x-FX_)/300)+dos(round(x, 1), y, h, cyc)
def a1(): return decor_a()+lui_a()+neige2(80)
def foule_a(graine=4, zmin=1.05, zmax=16):
    """Trois mille : ils remplissent la plaine des deux côtés de la route, tous tournés vers les feux."""
    r = random.Random(graine); L = []; y = HA+16
    while y < 1500:
        u = UY(min(y, 1390)); h = 30+u**1.5*300*1.0; x = -60+r.uniform(0, h*.3)
        while x < 1150:
            if abs(x-route_x(u)) > route_l(u)*.80+h*.12: L.append((x+r.uniform(-.05, .05)*h, y+r.uniform(-.05, .05)*h, h*r.uniform(.93, 1.06), r.randrange(4), r.random()))
            x += h*r.uniform(.30, .38)
        y += h*.20
    s = ''
    for x, y, h, i, a in sorted(L, key=lambda q: q[1]): d = max(0, 1-math.hypot((x-FX_)/640, (y-HA)/760)); s += dos(round(x, 1), round(y, 1), h, a, ('casquette', 'casquette', 'cuir', 'fichu')[i], NO if h > 60 else ton(1.0), ton(5.4+8.4*d), dx=max(1.1, h*.0105))
    return s
def a2(): return decor_a()+foule_a()+lui_a()+neige2(60)
def pioche_a(x, y, e, a, sg, l=1.):
    M_, F = (translate(rotate(scale(q, e*sg, e, origin=(0, 0)), a, origin=(0, 0)), x, y) for q in pio3()); U = unary_union([M_, F]); O = translate(affine_transform(translate(U, -x, -y), [1, -(x-FX_)/300*.8, 0, -1.05, 0, 0]), x, y)
    s = G_(O, '#1c150a', .85)+clip(f'M-900 -900H2000V{y+4*e:.0f}H-900Z', G_(translate(U, 2.6, -2.2), ton(8+6*l))+G_(U, NO)); return s+S([(x-24*e, y+8*e, 1), (x-9*e, y-7*e), (x+7*e, y-6*e), (x+26*e, y+8*e, 1), (x, y+13*e)], '#1c150a', n=4)+trait([(x-18*e, y+1*e), (x-4*e, y-6*e), (x+12*e, y-4*e)], 2*e, 3*e, ton(9))
def a3():
    s = decor_a(); L = []
    for i, y in enumerate((668, 712, 768, 842, 938, 1068, 1236)):
        u = UY(y); e = .30+1.72*u**1.45
        for sd in (-1, 1): L.append((route_x(u)+sd*(route_l(u)+46*e), y+(4 if sd > 0 else 0), e, (5, -7, 3, -4, 8, -6, 4)[i]*sd, sd if i % 3 else -sd, 1-u*.6))
    lui = lui_a(804, 176, .33); return s+''.join(pioche_a(*q) for q in L if q[1] < 800)+lui+''.join(pioche_a(*q) for q in L if q[1] >= 800)+neige2(60)
def a4():
    """Arrivé au brasier : il se réchauffe. On voit enfin qui il est."""
    X, Y = 700, 1010; s = fond(ton(1.0))
    P = lambda L, c: S([(X+(x-FX_)*2.1, Y-60+(y-FY_)*2.1, *q) for x, y, *q in L], ton(c))
    s += g(f'translate({X} {Y-120}) scale(2.3) translate({-FX_} {-FY_})', fumee(pied=.22))
    b = 1010; s += fosse_loin(200, b+4, 1.7, ton(1.4))+p(f'M-20 {b}H1100V1400H-20Z', ton(2)); r = random.Random(9)
    s += S([(-40, 1100, 1), (300, 1040), (700, 1016), (1120, 1060, 1), (1120, 1400, 1), (-40, 1400, 1)], ton(5.2))+S([(260, 1110, 1), (480, 1052), (720, 1036), (980, 1060), (1110, 1120, 1), (980, 1230), (700, 1290), (420, 1240)], ton(8.2))+S([(430, 1112), (560, 1070), (720, 1060), (870, 1080), (930, 1130), (840, 1190), (690, 1206), (510, 1170)], ton(10.6))
    for _ in range(420):
        x, y = r.uniform(-20, 1100), r.uniform(b+6, 1390); d = max(0, 1-math.hypot((x-X)/560, (y-1110)/330)); q = r.uniform(5, 20)*(1+(y-b)/300); s += p(poly([(x, y), (x+q*.5, y-q*.34), (x+q, y-q*.06), (x+q*.8, y+q*.28), (x+q*.2, y+q*.3)]), ton(1+3*d*r.random()))+lin([(x+q*.1, y-q*.05), (x+q*.5, y-q*.34), (x+q*.95, y-q*.08)], ton(4+10*d*r.uniform(.6, 1)), 1.6)
    xe = 385; s += g(f'matrix(2.5 0 -2.6 .62 {xe} 1122)', g('scale(1 -1)', '')+'')
    e = 430/138; s += g(f'matrix({e:.3f} 0 {e*1.0:.3f} {-e*.42:.3f} {xe} 1120)', ET.figure(.29, 'casquette', '#2a1f0b', 1.), .9)
    s += flammes(X, Y+6, 2.05, 3)+corbeille(X, Y+18, 1.9)+ET.marcheur(xe, 1124, 430, .29, 'casquette', NO, CRE, 1., 4.2, -2.4)
    for _ in range(46): u = r.random(); x = X-60*u*3+r.uniform(-70, 70); y = Y-110-u*820; q = r.uniform(2, 5)*(1-.4*u); s += el(round(x), round(y), q, q, ton(10+3*r.random()))
    return s
# ============================================================ B · ses planches actuelles, sans le disque : une fente de jour sous un couvercle de fumée
def ciel_b():
    s = fond(ton(1.2))+p('M-700 330H1800V1100H-700Z', BLANC)+S([(-700, 742, 1), (-100, 730), (240, 752), (560, 728), (900, 748), (1300, 730), (1800, 744, 1), (1800, 1000, 1), (-700, 1000, 1)], '#f8e08a')+S([(-700, 806, 1), (0, 796), (400, 818), (760, 800), (1200, 816), (1800, 802, 1), (1800, 1000, 1), (-700, 1000, 1)], '#e3b32b')
    def nappe(y, a, c, g_, l=1., dent=.5):
        """Un pan de fumée et de nuage bas : le dessous est déchiré par le vent, jamais ondulé."""
        r = random.Random(g_); P = [(-720, -900, 1)]; x = -720
        while x < 1800:
            w = r.uniform(120, 380)*l; h = r.uniform(-a, a); P += [(x, y+h), (x+w*.5, y+h+r.uniform(6, 20), 1), (x+w*.80, y+h-r.uniform(4, 12), 1), (x+w*.62, y+h-r.uniform(16, 34))]; x += w
        return S(P+[(1820, y, 1), (1820, -900, 1)], ton(c), n=6)
    r = random.Random(1); s += nappe(640, 26, 9.6, 3)+nappe(590, 30, 8, 8)+nappe(520, 36, 6.2, 5)+nappe(420, 44, 4.6, 9, 1.3)+nappe(290, 50, 3.4, 2, 1.5)+nappe(140, 50, 2.4, 6, 1.6)+nappe(-20, 46, 1.4, 7, 1.6)
    for _ in range(16): x, y, w = r.uniform(-300, 1400), r.uniform(664, 770), r.uniform(60, 220); s += S([(x-w, y, 1), (x-w*.2, y-7), (x+w*.6, y-4), (x+w, y+2, 1), (x+w*.1, y+5)], ton(r.choice((9.4, 10.4))))
    return s
def loin_b():
    b = 905; s = S([(-420, b+40, 1), (-240, b-40), (-60, b-92), (60, b-104), (150, b-96), (270, b-40), (400, b+40, 1)], ton(3.6))+S([(800, b+40, 1), (930, b-34), (1040, b-70), (1130, b-74), (1260, b-40), (1500, b+40, 1)], ton(4.4))
    for x, h in ((-20, 10), (40, 12), (96, 9)): s += lin([(x, b-98), (x+10, b-120)], ton(3.6), 4)
    return s+fosse_loin(330, b+12, .9, ton(2.6))+fosse_loin(900, b+12, .55, ton(3.8))
def plaine_b(t):
    d = cam(t); X = range(-700, 1801, 12); C = [(x, crete_(x+d)) for x in X]; s = p(poly(C+[(1800, 1500), (-700, 1500)]), ton(6.4)); r = random.Random(6)
    for dy, c in ((46, 5.2), (120, 4), (210, 3), (330, 2.2)): s += S([(-700, 905+dy, 1)]+[(x, crete_(x+d)*.5+452+dy+r.uniform(-14, 14)) for x in range(-600, 1800, 150)]+[(1800, 905+dy, 1), (1800, 1600, 1), (-700, 1600, 1)], ton(c))
    for _ in range(900):
        u = r.random()**1.5; x = r.uniform(-700, 1800); y = crete_(x+d)+5+u*420; s += lin([(x, y), (x+r.uniform(14, 90)*(.5+u), y+r.uniform(-3, 5))], ton(max(1.6, 11.6-13*u**.7+r.uniform(-1.6, 1.6))), r.uniform(1.6, 3.4)*(.7+u))
    return s+lin(C, CRE, 3.4)
@functools.lru_cache(None)
def _marche_b(i, a): return ET.figure(a/10, ('casquette', 'cuir', 'fichu', 'casquette')[i], 'currentColor')
def foule_b(t, z, y0):
    s = p('M-700 1290H1800V3000H-700Z', NO) if t > 3.6 else ''; av = VM*min(t, 4.4)-cam(min(t, 4.4))
    for x, y, h, i, a, b in O6._gens3():
        X = x+av; w = 1-pose(3.75+.9*b, 4.55+.9*b, t)
        if y-h > (1400-y0)/z+20 or not -470 < X < 1560 or w <= 0: continue
        k = pose(3.1+(1500-y)*.00030, 4.2+(1500-y)*.00022, t); l = max(.25, 1-(y-365)/1100); c = teinte(ton(3+10*l), NO, k); e = h/138; q = _marche_b(i % 4, int((VM*min(t, 4.4)/P2(h)+a)*10) % 10); Y = 905+y+(1-w)*h*1.05
        s += f'<g color="{c}" transform="translate({X+2.4:.1f} {Y-2.6:.1f}) scale({e:.4f})">{q}</g><g color="{NO}" transform="translate({X:.1f} {Y:.1f}) scale({e:.4f})">{q}</g>'
    return s
def vue_b(t):
    """ouverture6, avec un autre ciel et le nouvel Étienne."""
    z, y0, m = O6.vue(t); x = lui_x(t); y = crete_(x+cam(t))+4; c = VM*t/P2(H0); a, b = pioches6(t); e = H0/138
    om = g(f'matrix({e*1.1:.4f} 0 {-(x-LX)/300:.4f} {-e*1.35:.4f} {x:.1f} {y:.1f})', ET.figure(c, 'casquette', '#35280d'), .8)
    s = fond(NO)+g(f'translate(540 {y0:.2f}) scale({z:.5f}) translate(-540 -905)', ciel_b()+loin_b()+plaine_b(t)+a+om+ET.marcheur(x, y, H0, c)+b+foule_b(t, z, y0)+(O6._noir() if t > 4.4 else '')); return s+neige2(80)
def b1(): return vue_b(.8)
def b2(): return vue_b(2.9)
def b3(): return vue_b(4.75)
def b4(): return vue_b(5.5)
# ============================================================ C · la même ouverture de lumière : galerie, fenêtre, guichet, portail
OX0, OX1, OY0, OY1 = 372, 708, 470, 900                                       # l'ouverture : elle ne bouge jamais
def lum_c(c1=BLANC, c2='#f8e08a'): return p(f'M{OX0} {OY0}H{OX1}V{OY1}H{OX0}Z', c2)+S([(OX0+26, OY1, 1), (OX0+34, OY0+60), (470, OY0+22), (620, OY0+26), (OX1-30, OY0+70), (OX1-24, OY1, 1)], c1)
def fond_c(): return lum_c()+S([(OX0, 742, 1), (430, 730), (500, 746), (590, 734), (OX1, 748, 1), (OX1, OY1, 1), (OX0, OY1, 1)], '#cb9a20')+S([(OX0, 846, 1), (450, 830), (600, 838), (OX1, 850, 1), (OX1, OY1, 1), (OX0, OY1, 1)], '#a87f1c')
def prof(x, y): return math.hypot((x-540)/600, (y-690)/760)
def rochers(clair=9., n=16):
    """Les parois de la galerie, en blocs qui accrochent la lumière du fond."""
    r = random.Random(12); s = ''
    for k in range(n, 0, -1):
        u = k/n
        for i in range(26):
            a = i/26*math.tau+r.uniform(-.08, .08); rx, ry = 190+720*u, 240+760*u; x, y = 540+rx*math.cos(a), 690+ry*math.sin(a)
            if y > 900+200*u or not -90 < x < 1170: continue
            q = 34+76*u; l = clair*(1-u)**1.25+1.1; P = galet(x, y, q*1.12, q*.82, r, .22, 7); s += p(poly(P), ton(max(.6, l*r.uniform(.55, .85))))
            c = min(range(7), key=lambda j: math.hypot(P[j][0]-540, P[j][1]-690)); s += trait([P[c-1], P[c], P[(c+1) % 7]], 5*u+2, 1.2, ton(l*1.25+1.6))
    return s
def cadre_bois(u, c, cl):
    """Un cadre de la galerie : deux montants, un chapeau."""
    w, h0, h1 = 168+430*u, 470-520*u, 900+470*u; e = 24+78*u; s = ''
    for sg in (-1, 1): s += p(poly([(540+sg*(w+e*.1), h0), (540+sg*(w+e*1.05), h0), (540+sg*(w+e*1.3), h1), (540+sg*(w+e*.2), h1)]), c)+lin([(540+sg*(w+e*.12), h0+e*.7), (540+sg*(w+e*.2), h1)], cl, 2+5*u)
    return s+p(poly([(540-w-e*1.7, h0-e*.5), (540+w+e*1.7, h0-e*.62), (540+w+e*1.7, h0+e*.36), (540-w-e*1.7, h0+e*.46)]), c)+lin([(540-w-e*.1, h0+e*.46), (540+w+e*.1, h0+e*.38)], cl, 2+5*u)
def sol_c(clair=11.):
    s = p('M-20 900H1100V1400H-20Z', ton(1.3)); r = random.Random(8)
    s += p(poly([(OX0, 900), (OX1, 900), (980, 1400), (100, 1400)]), ton(clair*.62))+p(poly([(OX0+50, 900), (OX1-50, 900), (800, 1400), (280, 1400)]), ton(clair*.86)); return s
def assis(x, y, h, sens, c=NO, bord=CRE, elle=False, bras=0.):
    """Assis sur un bois de mine, de profil, penché vers l'autre ; il tient sa moitié de pain."""
    m = membre([(-2, -46, 13), (4, -66, 12.5), (10, -84, 11)]); cu = membre([(-1, -43, 12), (20, -45, 9), (35, -44, 7.4)]); mo = membre([(35, -44, 7.4), (33, -24, 6.2), (31, -5, 5)]); mo2 = membre([(28, -44, 7), (23, -24, 6), (19, -5, 5)])
    pi_ = Polygon([(26, 0), (26, -7), (34, -8), (46, -3), (46, 0)]).union(Polygon([(14, 0), (14, -7), (22, -8), (34, -3), (34, 0)])); br = membre([(9, -84, 7), (16, -64, 6), (33, -68, 4.4)]); co = membre([(12, -92, 6.5), (15, -99, 5.6)])
    if elle: t = forme([(9, -101), (8, -110), (13, -116.4), (21, -115), (23.6, -109.5), (26.2, -106), (24, -104.6), (23.8, -101), (21, -97.6), (14, -97)], 6); cf = forme([(8.4, -99), (5.4, -107), (8.6, -116), (17, -119.6), (23.4, -115.4), (21, -111), (16, -106), (13.4, -99)], 6); ch = forme([(6, -100), (1.6, -98), (0, -103), (3.4, -107), (8, -106)], 5)
    else: t = forme([(9, -103), (8, -112), (14, -119), (23, -117.6), (25.6, -111.6), (29, -107), (26, -105.6), (25.8, -101.6), (22, -97.6), (14, -97)], 6); cf = forme([(7, -110), (6.6, -116), (12, -121.6), (21, -121), (25, -116), (30, -113.4), (29, -111.4), (22, -112.6), (13, -111.4)], 6); ch = Polygon()
    U = fondu(unary_union([m, cu, mo, mo2, pi_, br, co]), 1.6); U = unary_union([U, t, cf, ch]); e = h/120; V = translate(scale(U, e*sens, e, origin=(0, 0)), x, y); B = translate(scale(cf, e*sens, e, origin=(0, 0)), x, y)
    s = G_(translate(V, 3.4*sens, -2.6), bord)+G_(V, c)+(G_(B, '#8a6817')+lisere(B, 2*sens, -3, CRE) if elle else ''); hx, hy = x+36*e*sens, y-70*e; return s, (hx, hy)
def demi_pain(x, y, e, sg):
    P = [(0, 5, 1), (3, -1, 1), (-2, -6, 1), (4, -11, 1), (0, -16, 1), (13, -19), (24, -14), (26, -4), (22, 5, 1)]; f = lambda L: [(x+sg*a*e, y+b*e, *c) for a, b, *c in L]; return S(f(P), '#8a6817')+S(f([(2, 3, 1), (5, -1, 1), (0, -6, 1), (6, -11, 1), (2, -14.6, 1), (13, -16.4), (21.6, -12), (23, -4), (20, 2.6, 1)]), BLANC)
def rondin(x, y, l, r_):
    s = p(f'M{x-l} {y-r_}H{x+l}V{y+r_}H{x-l}Z', NO)+el(x-l, y, r_*.5, r_, NO)+el(x+l, y, r_*.5, r_, ton(5))+el(x+l, y, r_*.3, r_*.6, ton(7))+lin([(x-l, y-r_), (x+l, y-r_)], ton(10), 4); return s
def c7():
    s = fond(ton(1))+rochers()+fond_c()+sol_c()
    for k in range(5, 0, -1):                                                  # traverses et rails
        pass
    r = random.Random(3)
    for i in range(12): u = (i/11)**1.7; y = 912+u*470; w = 120+300*u; s += p(poly([(540-w, y), (540+w, y), (540+w*1.03, y+8+20*u), (540-w*1.03, y+8+20*u)]), ton(3.4))+lin([(540-w, y), (540+w, y)], ton(10-3*u), 2+2*u)
    for sg in (-1, 1): s += p(poly([(540+sg*62, 900), (540+sg*70, 900), (540+sg*226, 1400), (540+sg*200, 1400)]), ton(1.6))+lin([(540+sg*62, 900), (540+sg*200, 1400)], ton(12), 4)
    for u, c, cl in ((.02, 4.6, 11), (.22, 3.2, 9.4), (.50, 1.6, 8)): s += cadre_bois(u, ton(c), ton(cl))
    s += rondin(306, 1034, 88, 24)+rondin(774, 1034, 88, 24)
    a, (x0, y0) = assis(322, 1070, 372, 1); b, (x1, y1) = assis(752, 1070, 338, -1, elle=True)
    for x, sg in ((322, 1), (752, -1)): s += p(poly([(x-60, 1064), (x+90*1, 1064), (x+90-sg*150, 1330), (x-120-sg*190, 1330)]), '#1c150a', op=.75)
    s += a+b+demi_pain(x0-6, y0+2, 2.5, 1)+demi_pain(x1+6, y1+2, 2.5, -1)
    s += pendue(540, 392, 1.7, 60, 1., .4)
    return s
def neige_toit(x0, x1, y, e, g_):
    r = random.Random(g_); P = [(x0, y+e*.4, 1)]; x = x0
    while x < x1: P.append((x, y-e*r.uniform(.5, .9))); x += r.uniform(50, 110)
    P += [(x1, y+e*.4, 1)]; x = x1
    while x > x0: P.append((x, y+e*r.uniform(.2, .9))); x -= r.uniform(30, 70)
    return S(P, ton(9.4))+''
def briques(x0, x1, y0, y1, f, h=26, g_=2):
    r = random.Random(g_); s = ''; y = y0; j = 0
    while y < y1:
        x = x0-(j % 2)*h*1.1-r.uniform(0, 6)
        while x < x1: w = h*2.2*r.uniform(.9, 1.08); s += p(poly([(x+2, y+2+r.uniform(0, 2)), (x+w-2, y+2+r.uniform(0, 2)), (x+w-2, y+h-2), (x+2, y+h-2+r.uniform(-2, 0))]), ton(f(x+w/2, y+h/2)*r.uniform(.8, 1.12))); x += w
        y += h; j += 1
    return s
def famille(y=900):
    """Autour de la table, dans la fenêtre : les têtes, toutes tournées vers un seul pain."""
    s = ''; r = random.Random(5); L = [(404, 246, 'casquette', 1), (452, 196, 'nu', 1), (492, 224, 'fichu', 1), (532, 150, 'nu', 1), (584, 214, 'fichu', -1), (628, 176, 'nu', -1), (676, 250, 'casquette', -1)]
    for x, h, co, sg in L:
        e = h/62; f = ET.buste(co, NO); q = dict(pan=(0, 0), hy=-56, m=0., cyc=.29, tete=14); fb = ET.buste(co, CRE); s += g(f'translate({x+2.4} {y+74*e-3}) scale({e*sg:.3f} {e:.3f})', fb(q))+g(f'translate({x} {y+74*e}) scale({e*sg:.3f} {e:.3f})', f(q))
    return s
def c8():
    """Dehors, la nuit, le coron : une seule fenêtre allumée, la famille serrée derrière la vitre, un pain pour tous."""
    L = lambda x, y: max(1.5, 7.6-7.*max(0, math.hypot((x-540)/470, (y-690)/520)-.36)); s = fond(ton(.6))+briques(-30, 1110, 236, 1130, L)
    s += lum_c('#fbeec2', '#f2c933'); s += clip(f'M{OX0} {OY0}H{OX1}V{OY1}H{OX0}Z', tr('M582 470V492', NO, 3)+g('translate(582 578) scale(.9)', lampe2())+famille(846)+p(f'M{OX0} 836H{OX1}V910H{OX0}Z', '#6d5314')+p(f'M{OX0} 836H{OX1}V844H{OX0}Z', CRE)+''.join(S([(x-19, 822, 1), (x-15, 836), (x+15, 836), (x+19, 822, 1)], NO, n=4)+el(x, 822, 19, 4, '#8a6817') for x in (404, 452, 628, 676))+S([(506, 838), (508, 818), (540, 806), (574, 818), (576, 838)], '#a87f1c')+trait([(512, 820), (540, 808), (568, 818)], 3, 3, BLANC)+''.join(lin([(x, 815), (x+7, 824)], '#6d5314', 3) for x in (524, 538, 552)))
    e = 18; s += p(f'M{OX0-e} {OY0-e}H{OX1+e}V{OY1+e}H{OX0-e}ZM{OX0} {OY0}V{OY1}H{OX1}V{OY0}Z', NO).replace('fill=', 'fill-rule="evenodd" fill=', 1)+p(f'M535 {OY0}H545V{OY1}H535Z', NO)+p(f'M{OX0} 606H{OX1}V615H{OX0}Z', NO)+p(f'M{OX0-46} {OY1+12}H{OX1+46}V{OY1+40}H{OX0-46}Z', NO)+S([(OX0-50, OY1+14, 1), (OX0-30, OY1-4), (OX0+60, OY1), (540, OY1-7), (OX1-50, OY1+1), (OX1+30, OY1-5), (OX1+50, OY1+14, 1)], '#f8e08a')
    for sg in (-1, 1):                                                         # les volets ouverts
        x0 = OX0-e-124 if sg < 0 else OX1+e+4; s += p(f'M{x0} {OY0-14}h120V{OY1+12}h-120Z', ton(2))+''.join(lin([(x0+k*40, OY0-6), (x0+k*40, OY1+6)], ton(4.6), 3) for k in (0, 1, 2, 3))+lin([(x0+(118 if sg < 0 else 2), OY0-10), (x0+(118 if sg < 0 else 2), OY1+8)], ton(11), 5)+p(f'M{x0} {OY0+60}h120v18h-120ZM{x0} {OY1-90}h120v18h-120Z', ton(1))
    s += p('M-20 -20H1110V250H-20Z', ton(.8))+''.join(p(poly([(x, y), (x+58, y-3), (x+58, y+38), (x+29, y+48), (x, y+38)]), ton(1.6+(j % 2)*.4))+lin([(x+4, y+38), (x+29, y+47), (x+54, y+38)], ton(3.2), 2) for j, y in enumerate(range(120, 230, 36)) for x in range(-40-(j % 2)*30, 1110, 60))+neige_toit(-30, 1110, 118, 44, 4)+p('M-20 236H1110V262H-20Z', NO)+S([(-30, -30, 1), (1120, -30, 1), (1120, 84), (800, 70), (500, 92), (200, 74), (-30, 92)], ton(9.4))+S([(-30, -30, 1), (1120, -30, 1), (1120, 40), (760, 26), (420, 46), (-30, 30)], ton(6))
    s += ''.join(p(poly([(x-7, 262), (x+7, 262), (x+1, 262+h)]), ton(8 if 200 < x < 880 else 5)) for x, h in ((60, 40), (150, 66), (236, 34), (330, 74), (470, 44), (590, 62), (744, 38), (830, 78), (960, 46), (1040, 60)))
    s += S([(-30, 1130, 1), (200, 1108), (520, 1122), (860, 1104), (1120, 1130, 1), (1120, 1400, 1), (-30, 1400, 1)], ton(3.4))+p(poly([(OX0+10, 1118), (OX1-10, 1114), (900, 1400), (180, 1400)]), ton(8.4))+p(poly([(OX0+10, 1118), (532, 1116), (520, 1400), (180, 1400)]), ton(11))+p(poly([(548, 1116), (OX1-10, 1114), (900, 1400), (560, 1400)]), ton(11)); r = random.Random(7)
    return s+''.join(lin([(x, y), (x+r.uniform(20, 90), y+r.uniform(-3, 3))], ton(r.uniform(2.6, 5)), 3) for x, y in ((r.uniform(-20, 1080), r.uniform(1140, 1390)) for _ in range(60)))+neige2(110, 9)
def lampe_sol(x, y, e, a=1.): return ''.join(el(round(x), round(y-37*e), round(q*e), round(q*e), c, op=o) for q, c, o in ((74, JA_, .13), (48, CRE, .20)))+el(round(x), round(y+1), round(46*e), round(9*e), ton(11), op=.8)+g(f'translate({x:.1f} {y:.1f}) scale({e:.3f})', lampe2())
def planches_bois(f, x0=-20, x1=1110, y0=-20, y1=1000, w=74):
    r = random.Random(6); s = ''; x = x0
    while x < x1:
        W = w*r.uniform(.85, 1.15); y = y0
        while y < y1: h = 20; s += p(f'M{x+2:.1f} {y}H{x+W-2:.1f}V{y+h+1}H{x+2:.1f}Z', ton(f(x+W/2, y+h/2))); y += h
        s += ''.join(lin([(x+W*k+r.uniform(-4, 4), a), (x+W*k+r.uniform(-4, 4), a+r.uniform(60, 200))], ton(1.4), 2.4) for k, a in ((.3, r.uniform(0, 800)), (.7, r.uniform(0, 800)))); x += W
    return s
def rangs(y0=1010, hmax=360, vide=0., g_=11, n=6):
    """La file, de dos."""
    r = random.Random(g_); s = ''
    for k in range(n):
        u = k/(n-1); h = 170+(hmax-170)*u**1.2; y = y0+u**1.25*560; x = -30+r.uniform(0, 40)
        while x < 1120:
            if abs(x-540) > vide*(60+130*u): d = max(0, 1-abs(x-540)/620)*(1-.5*u); s += dos(round(x, 1), round(y, 1), h*r.uniform(.94, 1.05), .29, r.choice(('casquette', 'casquette', 'cuir', 'nu', 'fichu')), NO, ton(5+9*d), 0., dx=2.4+1.2*u)
            x += h*r.uniform(.36, .46)
    return s
def c9():
    """Le guichet de la Compagnie : la même ouverture, le caissier derrière sa grille ; le volet descend, et presque rien sur la planchette."""
    L = lambda x, y: max(1.6, 7.8-8*max(0, math.hypot((x-540)/470, (y-690)/540)-.34)); s = fond(ton(.7))+planches_bois(L)+lum_c('#fbeec2', '#f2c933'); VY = 640
    K = ET.buste('nu', NO); caisse = S([(404, 910, 1), (412, 812), (452, 778), (512, 764), (522, 740, 1), (558, 740, 1), (568, 764), (628, 778), (668, 812), (676, 910, 1)], NO)+S([(508, 742), (500, 700), (506, 660), (540, 646), (574, 660), (580, 700), (572, 742), (540, 756)], NO)+S([(478, 664), (500, 656), (502, 560), (512, 548), (568, 548), (578, 560), (580, 656), (602, 664), (540, 674)], NO)+trait([(414, 810), (454, 777), (512, 763)], 4, 4, CRE)+trait([(666, 810), (626, 777), (568, 763)], 4, 4, CRE)
    s += clip(f'M{OX0} {OY0}H{OX1}V{OY1}H{OX0}Z', caisse+p(f'M{OX0} {OY0}H{OX1}V{VY-60}H{OX0}Z', ton(2.6))+''.join(p(f'M{OX0} {y}H{OX1}V{y+30}H{OX0}Z', ton(3.4 if i % 2 else 2.8))+lin([(OX0, y+30), (OX1, y+30)], ton(1), 3) for i, y in enumerate(range(OY0-14, VY-80, 32)))+lin([(OX0, VY-58), (OX1, VY-58)], '#f8e08a', 7)+''.join(lin([(x, VY-60), (x, OY1)], NO, 7)+lin([(x+3, VY-54), (x+3, OY1)], CRE, 1.6) for x in range(OX0+48, OX1, 48)))
    e = 22; s += p(f'M{OX0-e} {OY0-e}H{OX1+e}V{OY1+e}H{OX0-e}ZM{OX0} {OY0}V{OY1}H{OX1}V{OY0}Z', NO).replace('fill=', 'fill-rule="evenodd" fill=', 1)+lin([(OX0-e, OY1), (OX0-e, OY0-e), (OX1+e, OY0-e), (OX1+e, OY1)], ton(7), 3)
    s += p(poly([(OX0-60, OY1), (OX1+60, OY1), (OX1+92, OY1+34), (OX0-92, OY1+34)]), '#f2c933')+p(f'M{OX0-92} {OY1+34}H{OX1+92}V{OY1+58}H{OX0-92}Z', ton(3))
    for x, n in ((430, 5), (520, 3), (604, 2), (672, 1)):                      # la paie, de plus en plus maigre
        for i in range(n): y = OY1+18-i*10; s += el(x, y, 27, 8, '#6d5314')+el(x, y-3, 27, 8, '#f8e08a')+el(x, y-3, 18, 5, '#cb9a20')
    s += g('rotate(-2 180 560)', p('M96 440H280V680H96Z', '#e3b32b')+p('M96 440H280V446H96Z', CRE)+p('M120 470H256V486H120Z', NO)+''.join(lin([(120, y), (120+w, y)], ton(4), 5) for y, w in ((520, 130), (544, 118), (568, 134), (592, 90), (632, 60)))+el(188, 448, 5, 5, NO))      # l'affiche du nouveau tarif
    s += p('M-20 1000H1110V1400H-20Z', ton(1.4))+p(poly([(420, 1000), (660, 1000), (860, 1400), (220, 1400)]), ton(6.6)); return s+rangs(1080, 400)
def c10():
    """Ils posent leurs lampes et s'en vont : la même ouverture est le portail de la mine, grand ouvert sur la neige."""
    L = lambda x, y: max(1.3, 6.6-7*max(0, math.hypot((x-540)/420, (y-690)/500)-.36)); s = fond(ton(.6))+briques(-30, 1110, -20, 940, L, 30, 5)
    s += p(f'M{OX0} {OY0+30}H{OX1}V{OY1}H{OX0}Z', BLANC)+S([(OX0, OY0+40, 1), (OX0+30, OY0-30), (460, OY0-84), (540, OY0-100), (620, OY0-84), (OX1-30, OY0-30), (OX1, OY0+40, 1)], BLANC, n=9)
    s += clip(f'M{OX0} {OY0-110}H{OX1}V{OY1}H{OX0}Z', S([(OX0, 726, 1), (460, 706), (560, 716), (OX1, 700, 1), (OX1, 910, 1), (OX0, 910, 1)], '#f8e08a')+''.join(dos(x, y, h, c, co, NO, None) for x, y, h, c, co in sorted([(436, 750, 60, .1, 'casquette'), (470, 756, 64, .5, 'cuir'), (508, 748, 58, .3, 'nu'), (548, 752, 62, .8, 'casquette'), (590, 746, 58, .2, 'fichu'), (628, 754, 62, .6, 'casquette'), (666, 748, 60, .9, 'cuir'), (452, 800, 100, .3, 'casquette'), (516, 806, 106, .7, 'fichu'), (580, 798, 102, .15, 'casquette'), (640, 804, 104, .55, 'cuir'), (420, 880, 170, .6, 'cuir'), (500, 888, 178, .12, 'casquette'), (590, 884, 174, .42, 'nu'), (668, 890, 178, .85, 'casquette')], key=lambda q: q[1])))
    A_ = [(OX0-34, OY1+4, 1), (OX0-34, OY0+30), (OX0+4, OY0-56), (450, OY0-118), (540, OY0-136), (630, OY0-118), (OX1-4, OY0-56), (OX1+34, OY0+30), (OX1+34, OY1+4, 1)]; I_ = [(OX1, OY1+4, 1), (OX1, OY0+40), (OX1-30, OY0-30), (620, OY0-84), (540, OY0-100), (460, OY0-84), (OX0+30, OY0-30), (OX0, OY0+40), (OX0, OY1+4, 1)]
    s += S(A_+I_, ton(1.2))+lin(courbe([q[:2] for q in I_], 8), ton(12), 5)
    for sg in (-1, 1):                                                         # les deux vantaux, ouverts vers nous, avec leur épaisseur
        x = OX0-36 if sg < 0 else OX1+36; P = [(x, OY0-10), (x+sg*150, OY0-120), (x+sg*150, OY1+118), (x, OY1+6)]; s += p(poly(P), ton(2.2))+''.join(lin([(x+sg*150*k, OY0-10-110*k), (x+sg*150*k, OY1+6+112*k)], ton(4.4-2*k), 4) for k in (.2, .4, .6, .8))+''.join(p(poly([(x, y), (x+sg*150, y+d), (x+sg*150, y+d+26), (x, y+18)]), ton(1)) for y, d in ((OY0+60, -70), (OY1-110, 62)))+p(poly([(x+sg*150, OY0-120), (x+sg*166, OY0-116), (x+sg*166, OY1+116), (x+sg*150, OY1+118)]), ton(6))
    s += p('M-20 1018H1110V1400H-20Z', ton(1.3))+p(poly([(OX0-34, 904), (OX1+34, 904), (1110, 1130), (1110, 1400), (-20, 1400), (-20, 1130)]), ton(2.2))+p(poly([(OX0, 904), (OX1, 904), (930, 1400), (150, 1400)]), ton(8.6))+p(poly([(OX0+60, 904), (OX1-60, 904), (750, 1400), (330, 1400)]), ton(11.4)); r = random.Random(14); D = []
    y = 944
    while y < 1390:
        u = (y-904)/480; e = .34+1.25*u; x = -20+r.uniform(0, 60*e)
        while x < 1110:
            if abs(x-540) > 80+230*u or r.random() < .34: D.append((x+r.uniform(-8, 8), y+r.uniform(-8, 8)*e, e*r.uniform(.94, 1.05)))
            x += r.uniform(74, 104)*e*1.25
        y += 62*e+14
    D = [q for q in D if q[1] > 1030 or OX0-150 < q[0] < OX1+150]; return s+''.join(el(round(x), round(y+26*e), round(20*e), round(34*e), '#1c150a', op=.6)+lampe_sol(x, y, e) for x, y, e in D)
# ============================================================ D · le pain, les sous, les cheminées : la même ligne, les mêmes places
XD = (84, 236, 388, 540, 692, 844, 996); YD = 900
def charbon_d(y0=0, clair=1., g_=3, n=420):
    r = random.Random(g_); L = []
    for _ in range(n): y = y0+r.random()*(1420-y0); L.append((r.uniform(-60, 1140), y, r.uniform(48, 104)))
    s = ''
    for x, y, q in sorted(L, key=lambda v: v[1]):
        d = max(0, 1-math.hypot((x-540)/560, (y-640)/620))*clair; P = [(x+q*math.cos(i/7*math.tau+.2)*r.uniform(.75, 1.15), y+q*.74*math.sin(i/7*math.tau+.2)*r.uniform(.75, 1.15)) for i in range(7)]; c = (x+r.uniform(-.2, .2)*q, y+r.uniform(-.15, .1)*q)
        for i in range(7): a, b = P[i], P[(i+1) % 7]; m = ((a[0]+b[0])/2-c[0], (a[1]+b[1])/2-c[1]); vers = ((540-x)*m[0]+(560-y)*m[1])/(math.hypot(540-x, 560-y)*math.hypot(*m)+1); s += p(poly([a, b, c]), ton(.5+1.2*r.random()+max(0, vers)*(1.4+8.5*d*r.uniform(.5, 1))))
    return s
def pain_d(X, Y, e, sg, rot=0):
    """Une moitié de miche : une croûte en plusieurs tons, une mie claire et trouée."""
    r = random.Random(5+sg); f = lambda L: [(X+sg*a*e, Y+b*e, *c) for a, b, *c in L]; dent = [(0, 96, 1), (12, 74, 1), (-6, 52, 1), (14, 28, 1), (-2, 2, 1), (12, -26, 1), (-8, -50, 1), (8, -76, 1), (0, -100, 1)]
    s = S(f(dent[::-1]+[(0, 96, 1), (70, 104), (170, 92), (236, 40), (240, -26), (196, -84), (110, -118), (44, -118)]), '#6d5314')+S(f(dent[::-1]+[(0, 90, 1), (70, 84), (160, 66), (216, 20), (216, -30), (176, -78), (104, -108), (44, -112)]), '#a87f1c')
    for a in (96, 140, 184): s += S(f([(a, -104+(a-96)*.35), (a+22, -60), (a+12, 0), (a-4, 44), (a+2, 0), (a+6, -56)]), '#e3b32b')
    s += S(f(dent[::-1]+[(26, 78), (52, 40), (60, -4), (52, -56), (34, -92)]), BLANC)
    for _ in range(26): a, b = r.uniform(12, 50), r.uniform(-76, 66); q = r.uniform(2, 6); s += p(poly([(X+sg*(a+q*math.cos(k/6*math.tau))*e, Y+(b+q*1.3*math.sin(k/6*math.tau))*e) for k in range(6)]), '#e3b32b')
    return s
def d7():
    """La tartine rompue sur le charbon : l'objet seul. Entre les deux moitiés, la lumière passe."""
    s = fond(NO)+charbon_d(0, 1.1)
    s += p(poly([(500, -20), (580, -20), (900, 1400), (180, 1400)]), JA_, op=.10)+p(poly([(520, -20), (560, -20), (720, 1400), (360, 1400)]), JA_, op=.14)
    s += S([(170, 700), (330, 670), (480, 708), (470, 800), (320, 830), (180, 790)], NO, op=.75)+S([(610, 720), (760, 690), (930, 716), (940, 800), (780, 838), (620, 810)], NO, op=.75)
    s += g('rotate(-7 330 640)', pain_d(472, 650, 1.22, -1))+g('rotate(6 770 640)', pain_d(620, 650, 1.22, 1))
    r = random.Random(3)
    for _ in range(26): x, y, q = 546+r.gauss(0, 60), 730+r.uniform(-30, 110), r.uniform(4, 11); s += S(galet(x, y, q, q*.8, r, .3, 5), r.choice((BLANC, '#f8e08a', '#e3b32b')), n=3)
    return s+pendue(540, 268, 2.3, -10, 1., .4)
def table_d(y=YD, h=46): return p(f'M-20 {y}H1110V{y+h}H-20Z', '#e3b32b')+p(f'M-20 {y}H1110V{y+7}H-20Z', BLANC)+''.join(lin([(x, y+18+j*12), (x+w, y+18+j*12)], '#a87f1c', 3) for x, w, j in ((40, 180, 0), (300, 120, 1), (520, 220, 0), (820, 160, 1), (980, 90, 0)))+p(f'M-20 {y+h}H1110V1400H-20Z', ton(1.2))+''.join(p(f'M{x} {y+h+26}h{w}V1400h{-w}Z', ton(1.9))+lin([(x, y+h+27), (x+w, y+h+27)], ton(5), 4)+el(x+w/2, y+h+92, 11, 11, ton(6)) for x, w in ((40, 300), (390, 300), (740, 300)))+p(f'M-20 {y+h}H1110V{y+h+14}H-20Z', NO)
def cone(x, y0, y1, a, b, o): return p(poly([(x-a, y0), (x+a, y0), (x+b, y1), (x-b, y1)]), CRE, op=o)
def d8():
    """La grande table, de face : six bols vides et un seul pain. La famille derrière, dans la lumière basse."""
    s = fond(ton(1)); L = lambda x, y: max(1.4, 9-9.5*max(0, math.hypot((x-540)/520, (y-560)/470)-.12)); s += briques(-30, 1110, -20, 910, L, 34, 8)
    s += cone(540, 366, YD, 40, 560, .10)+cone(540, 366, YD, 30, 330, .13)
    r = random.Random(2)
    for i, (x, h, co, sg) in enumerate([(76, 470, 'casquette', 1), (228, 370, 'nu', 1), (384, 430, 'fichu', 1), (490, 300, 'nu', 1), (590, 280, 'nu', -1), (696, 440, 'casquette', -1), (852, 390, 'fichu', -1), (1004, 480, 'nu', -1)]):
        e = h/84; q = dict(pan=(0, 0), hy=-56, m=0., cyc=.29, tete=22); y = YD+52*e; s += g(f'translate({x+3*sg} {y-4}) scale({e*sg:.3f} {e:.3f})', ET.buste(co, CRE)(q))+g(f'translate({x} {y}) scale({e*sg:.3f} {e:.3f})', ET.buste(co, NO)(q))
    s += pendue(540, 366, 2.1, -10, 1., .4)
    s += table_d()
    for x in XD[:3]+XD[4:]:                                                    # les bols
        s += el(x, YD+6, 66, 9, '#a87f1c')+S([(x-60, YD-52, 1), (x-50, YD-14), (x-26, YD+4, 1), (x+26, YD+4, 1), (x+50, YD-14), (x+60, YD-52, 1)], '#4b380f')+S([(x-60, YD-52, 1), (x-50, YD-14), (x-26, YD+4, 1), (x-4, YD+4, 1), (x-22, YD-20), (x-28, YD-52, 1)] if x > 540 else [(x+60, YD-52, 1), (x+50, YD-14), (x+26, YD+4, 1), (x+4, YD+4, 1), (x+22, YD-20), (x+28, YD-52, 1)], '#e3b32b')+el(x, YD-52, 60, 13, '#f8e08a')+el(x, YD-51, 51, 9.5, NO)
    return s+g(f'translate(540 {YD-14}) scale(.52) translate(-540 -650)', pain_d(420, 640, 1., 1))
def piece(x, y, w, h, l=1.): return p(f'M{x-w:.1f} {y-h:.1f}V{y:.1f}A{w:.1f} {w*.24:.1f} 0 0 0 {x+w:.1f} {y:.1f}V{y-h:.1f}Z', ton(4.5+3*l))+''.join(lin([(x+w*k, y-h+w*.24*math.sqrt(1-k*k)+1), (x+w*k, y+w*.24*math.sqrt(1-k*k)-2)], ton(2.4), 2.4) for k in (-.9, -.75, -.55, -.32, -.1, .12, .34, .56, .76, .9))+el(round(x, 1), round(y-h, 1), w, round(w*.24, 1), ton(9.5+3.2*l))+el(round(x, 1), round(y-h, 1), round(w*.72, 1), round(w*.17, 1), 'none', ton(6.5+l), 3)
NP = (25, 21, 17, 13, 9, 5, 2)
def d9():
    """Les piles de sous, comme un escalier qui descend : les mineurs, minuscules, le descendent."""
    s = fond(ton(1.0)); L = lambda x, y: max(1.2, 8.4-9*max(0, math.hypot((x-150)/900, (y-360)/640)-.10)); s += planches_bois(L, y1=960, w=92)
    s += p(poly([(-20, -20), (200, -20), (1110, 760), (1110, 960), (-20, 960)]), CRE, op=.07)+table_d()+''
    for j, (x, n) in enumerate(zip(XD, NP)):
        s += p(poly([(x-40, YD+8), (x+70, YD-4), (x+130+n*10, YD+26), (x+60+n*10, YD+40)]), '#6d5314', op=.8); r = random.Random(j); l = 1-j*.10
        for i in range(n): s += piece(x+r.uniform(-4, 4), YD+6-i*25, 68, 20, l*r.uniform(.85, 1.1))
        y = YD+6-n*25+4
        for k, (dx, c) in enumerate(((-34, .1), (6, .42), (40, .72))[: 3 if j < 6 else 1]): s += ET.marcheur(x+dx, y+(4 if k == 1 else 0), 104, c+j*.13, ('casquette', 'cuir', 'fichu', 'nu')[(j+k) % 4], NO, CRE, 0., 2., -1.6)
    return s
def d10():
    """Les mêmes piles sont devenues les cheminées de la mine : plus une fumée. La roue est arrêtée ; au pied, tout le monde est dehors."""
    s = fond(ton(1.4))+S([(-40, 300, 1), (260, 250), (620, 330), (1120, 260, 1), (1120, 960, 1), (-40, 960, 1)], ton(3))+S([(-40, 500, 1), (300, 470), (700, 540), (1120, 480, 1), (1120, 960, 1), (-40, 960, 1)], ton(5.4))+S([(-40, 660, 1), (300, 650), (620, 690), (1120, 650, 1), (1120, 960, 1), (-40, 960, 1)], ton(8.4))+S([(-40, 780, 1), (320, 770), (700, 800), (1120, 776, 1), (1120, 960, 1), (-40, 960, 1)], ton(11.6))
    for j, (x, n) in enumerate(zip(XD, NP)):
        h = n*25; r = random.Random(j); w = 70
        if n > 5:
            Q = poly([(x-w*.86, YD+6), (x-w*.62, YD+6-h), (x+w*.62, YD+6-h), (x+w*.86, YD+6)]); b = ''; y = YD-14; i = 0
            while y > YD-h-20:
                v = x-w-(i % 2)*12
                while v < x+w: l = max(0, (v-x)/w) if x < 540 else max(0, (x-v)/w); b += p(f'M{v+1.2:.1f} {y+1.2:.1f}h21.6v13.6h-21.6Z', ton(1+4.8*l*r.uniform(.7, 1.1)+.8*r.random())); v += 24
                y -= 16; i += 1
            s += p(Q, NO)+clip(Q, b)+p(f'M{x-w*.74} {YD+6-h}h{w*1.48}v-22h{-w*1.48}Z', NO)+S([(x-w*.76, YD-16-h, 1), (x-w*.4, YD-30-h), (x+w*.3, YD-32-h), (x+w*.76, YD-16-h, 1)], '#f8e08a')
    s += p(f'M-20 {YD-70}H560V{YD+20}H-20Z', NO)+p(poly([(560, YD+20), (560, YD-120), (640, YD-160), (720, YD-120), (720, YD-90), (1110, YD-90), (1110, YD+20)]), NO)+''.join(p(f'M{x} {YD-52}h26v34h-26Z', ton(2.4)) for x in range(20, 1080, 62))+trait([(-20, YD-71), (560, YD-71)], 6, 6, '#f8e08a')+trait([(560, YD-121), (640, YD-161), (720, YD-121)], 6, 6, '#f8e08a')+trait([(720, YD-91), (1110, YD-91)], 6, 6, '#f8e08a')
    X, Y, R = 850, 560, 150                                                    # la grande roue, avec son épaisseur
    for a, b in ((-104, -14), (104, 14), (210, 30)): s += lin([(X+a, YD-60), (X+b, Y)], NO, 17)
    for k in (.3, .58, .84): y = mix(Y, YD-60, k); s += lin([(X-14-90*k, y), (X+14+90*k, y)], NO, 9)
    for k in (.0, .3, .58): a, b = [mix(14, 104, v) for v in (k, k+.27)]; y0, y1 = mix(Y, YD-60, k), mix(Y, YD-60, k+.27); s += lin([(X-a, y0), (X+b, y1)], NO, 6)+lin([(X+a, y0), (X-b, y1)], NO, 6)
    s += el(X+13, Y-4, R, R, 'none', '#35280d', 17)+el(X, Y, R, R, 'none', NO, 19)+el(X, Y, R-17, R-17, 'none', NO, 4)+''.join(lin([(X, Y), (X+R*math.cos(q), Y+R*math.sin(q))], NO, 7) for q in [i*math.tau/12+.12 for i in range(12)])+el(X, Y, 20, 20, NO)+trait(courbe([(X+(R+9)*math.cos(q), Y+(R+9)*math.sin(q)) for q in [math.radians(a) for a in range(-150, -29, 12)]], 4), 5, 5, BLANC)
    s += p(f'M-20 {YD+16}H1110V1400H-20Z', ton(6.4))+S([(-20, YD+16, 1), (300, YD+8), (700, YD+20), (1110, YD+10, 1), (1110, 1040, 1), (-20, 1040, 1)], ton(9.4)); return s+rangs(990, 330, g_=21, n=7)+neige2(90, 4)
VUES = {k: v for k, v in globals().items() if re.fullmatch(r'[abcd]\d+', k) and callable(v)}
VUES = {k: VUES[k] for k in ('a1', 'a2', 'a3', 'a4', 'b1', 'b2', 'b3', 'b4', 'c7', 'c8', 'c9', 'c10', 'd7', 'd8', 'd9', 'd10')}
# ------------------------------------------------------------ les feuilles et la marche
TXT = {'a': ('A · LES FEUX DE LA MINE', 'La nuit, au loin, les trois feux de la mine : c’est la première chose qu’Étienne voit dans le roman.', ['Il cherchait juste du travail.', 'Il va mener une grève.', 'Et quatorze personnes vont en mourir.', 'Il s’appelle Étienne.'], ['1 → 2 : même route, même feux ; les mineurs entrent par les côtés', '2 → 3 : à leur place, quatorze pioches', '3 → 4 : il continue de marcher ; le feu grandit'], '1234'),
 'b': ('B · LA FENTE DE JOUR', 'Tes planches actuelles. À la place du disque, un reste de jour sous un couvercle de fumée.', ['Il cherchait juste du travail.', 'Il va mener une grève.', 'Et quatorze personnes vont en mourir.', 'Il s’appelle Étienne.'], ['1 → 2 : on recule, comme aujourd’hui', '2 → 3 : la foule rentre en terre, les pioches se dressent', '3 → 4 : il continue seul'], '1234'),
 'c': ('C · L’OUVERTURE DE LUMIÈRE', 'La même ouverture reste au même endroit, à la même taille. Tout change autour.', ['lui donne la moitié de sa tartine.', 'Pourtant, chez elle aussi, on a faim.', 'Alors, quand la Compagnie baisse les salaires,', 'les mineurs se mettent en grève.'], ['7 → 8 : le bout de la galerie devient la fenêtre', '8 → 9 : la fenêtre devient le guichet de la paie', '9 → 10 : le guichet devient le portail ; ils ont posé leurs lampes'], ('7', '8', '9', '10')),
 'd': ('D · LE PAIN, LES SOUS, LES CHEMINÉES', 'La même ligne et les mêmes places. Ce qui est posé dessus change.', ['lui donne la moitié de sa tartine.', 'Pourtant, chez elle aussi, on a faim.', 'Alors, quand la Compagnie baisse les salaires,', 'les mineurs se mettent en grève.'], ['7 → 8 : la moitié de pain reste, la table arrive', '8 → 9 : chaque bol devient une pile de sous', '9 → 10 : chaque pile devient une cheminée éteinte'], ('7', '8', '9', '10'))}
def feuille(o, k):
    from PIL import ImageDraw, ImageFont
    F = lambda n, b='': ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{b}.ttf', n); t, st, V, R_, N_ = TXT[k]; w, h = 620, 781; im = Image.new('RGB', (2*w+66, 2*(h+88)+130), '#f4efe4'); d = ImageDraw.Draw(im); d.text((22, 20), t, '#111', F(34, '-Bold')); d.text((22, 70), st, '#333', F(20))
    for i in range(4): x, y = 22+(i % 2)*(w+22), 116+(i//2)*(h+88); im.paste(Image.open(o/f'{k}{N_[i]}.jpg').resize((w, h), Image.LANCZOS), (x, y)); d.text((x, y+h+8), N_[i], '#111', F(27, '-Bold')); d.text((x+46, y+h+12), V[i], '#222', F(19)); d.text((x, y+h+44), R_[i] if i < 3 else '', '#8a6817', F(17, '-Bold'))
    im.save(o/f'germinal-{ {"a": "A-les-feux", "b": "B-la-fente-de-jour", "c": "C-l-ouverture-de-lumiere", "d": "D-pain-sous-cheminees"}[k]}.jpg', quality=92)
def marche_profil(t):
    """La nouvelle démarche, dans le décor de B1."""
    x = 190+VP_*t; y = 905+0*x; y = crete_(x)+4; e = 262/138; c = VP_*t/P2(262); om = g(f'matrix({e*1.1:.4f} 0 {-(x-LX)/300:.4f} {-e*1.35:.4f} {x:.1f} {y:.1f})', ET.figure(c, 'casquette', '#35280d'), .8); return _dec_b()+om+ET.marcheur(x, y, 262, c)+bords()
VP_ = ET.CAD*W_.PAS*262/138
@functools.lru_cache(None)
def _dec_b(): return ciel_b()+loin_b()+plaine_b(0)
@functools.lru_cache(None)
def _dec_a(): return decor_a()
def marche_dos(t):
    """La même, de dos, sur la route de A1 : il s'éloigne vers les feux."""
    f = 1000; z = f*1.47/560+t*ET.CAD*W_.PAS/138; y = HA+f*1.47/z; h = (y-HA)*.68; c = t*ET.CAD/2+.1; x = route_x(UY(y)); return _dec_a()+ombre_dos(x, y-6, h, c, inc=(x-FX_)/300)+dos(round(x, 2), round(y, 2), h, c)+bords()
if __name__ == '__main__':
    import cv2; from pathlib import Path; from affiche import image; from PIL import Image
    o = Path(sys.argv[1]); o.mkdir(parents=True, exist_ok=True)
    if sys.argv[2:] == ['marche']: jaune(); rendre(lambda t: (jaune(), marche_profil(t))[1], str(o/'profil'), 0, 4); rendre(lambda t: (jaune(), marche_dos(t))[1], str(o/'dos'), 0, 4)
    else:
        for k in sys.argv[2:] or VUES: jaune(); cv2.imwrite(str(o/f'{k}.jpg'), cv2.cvtColor(image(VUES[k]()+bords()), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 95])
        if not sys.argv[2:]: [feuille(o, k) for k in 'abcd']
