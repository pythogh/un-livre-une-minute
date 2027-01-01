"""Atelier de style, tour 1 (1er janvier 2027) : dix images variées pour choisir une façon de dessiner. Images fixes, rien d'animé.
Ce qui change des essais d'avant : un jaune franc qui ne vire jamais au kaki (ses ombres vont vers l'ocre et le brun), une vraie neige claire, aucun disque.

    python3 livres/12-zola-germinal/affiche/atelier.py [1 2 …]   → out/germinal-atelier/NN.png et la feuille"""
import io, math, random, sys
from pathlib import Path
sys.path[:0] = ['outils']
from affiche import clip, el, fil, g, lissage, mix, p, poly, rond, teinte, tr
import resvg_py
from PIL import Image, ImageDraw, ImageFont

N, N2, N3 = '#15161a', '#23262d', '#363b44'                  # le charbon
J, J1, J2, J3, J4 = '#efc13c', '#f8dd86', '#cf8f22', '#8a561a', '#452c15'      # le jaune des mineurs et ses ombres, vers le brun
B, B1, B2, B3 = '#f1f0e8', '#d5dcdc', '#a3b3ba', '#6d828e'   # la neige
U, U1, U2 = '#16283a', '#22405a', '#3b6079'                  # la nuit
V, V1, V2 = '#8fa63a', '#4f7135', '#24452f'                  # le printemps
C, S = math.cos, math.sin
W, H = 1080, 1360
plein = lambda c: p('M-10 -10H1090V1370H-10Z', c)
L = lambda P, c, n=8: p(poly(lissage(P, n)), c)


def colline(y, a, seed, c, bas=1380, pas=40, x0=-40, x1=1120):
    r = random.Random(seed); f = [(r.uniform(.002, .006), r.uniform(0, 7), r.uniform(.4, 1)) for _ in range(3)]
    P = [(x, y+a*sum(k*S(w*x+h) for w, h, k in f)/2) for x in range(x0, x1+1, pas)]
    return p('M'+'L'.join(f'{x:.0f} {v:.1f}' for x, v in P)+f'V{bas}H{x0}Z', c)


def neige_(n, seed, c=B, y1=1360, r1=5):
    r = random.Random(seed); return ''.join(el(round(r.uniform(0, 1080)), round(r.uniform(0, y1)), *(round(r.uniform(1.6, r1), 1),)*2, c) for _ in range(n))


def nuage(x, y, l, h, c):
    return L([(x, y, 1), (x+l*.2, y-h*.7), (x+l*.45, y-h*.5), (x+l*.62, y-h), (x+l*.85, y-h*.45), (x+l, y, 1)], c)


# ------------------------------------------------------------------ la mine
def roue(x, y, r, c, w=6, a0=.2):
    return p(rond(x, y, r), 'none', c, w)+p(rond(x, y, r*.16), c)+''.join(tr(f'M{x} {y}L{x+r*C(a0+i*math.pi/4):.1f} {y+r*S(a0+i*math.pi/4):.1f}', c, w*.55) for i in range(8))


def mine(x, y, k, c=N, vit=J, nei=None, lueur=1, fum=None):
    """Le chevalement, sa roue, les halles et les cheminées. Repère : le sol au milieu ; 400 de haut."""
    q = ''
    if fum:
        for fx, fy, s in ((-205, -330, 1), (-160, -285, .8), (250, -250, .7)):
            q += L([(fx-7, fy, 1), (fx-10, fy-40), (fx+30*s, fy-90), (fx+20*s, fy-135), (fx+120*s, fy-190), (fx+330*s, fy-205, 1), (fx+150*s, fy-150), (fx+75*s, fy-95), (fx+44*s, fy-45), (fx+9, fy, 1)], fum)
    for cx, h, l in ((-205, 330, 15), (-160, 285, 13), (250, 250, 14)): q += p(f'M{cx-l} 4L{cx-l*.66} {-h}H{cx+l*.66}L{cx+l} 4Z', c)+p(f'M{cx-l*.95} {-h-8}H{cx+l*.95}V{-h+8}H{cx-l*.95}Z', c)
    # le chevalement : deux pieds droits, deux jambes de force, des croix
    for a, b in (((-44, 0), (-26, -372)), ((44, 0), (26, -372)), ((176, 0), (30, -352)), ((120, 0), (34, -296))): q += fil([a, b], c, 11)
    for i in range(6):
        y0, y1 = -i*58-10, -i*58-64; w0, w1 = 44-i*2.9, 44-(i+1)*2.9; q += fil([(-w0, y0), (w1, y1)], c, 5)+fil([(w0, y0), (-w1, y1)], c, 5)+fil([(-w1, y1), (w1, y1)], c, 6)
    for i in range(1, 6): f = i/6; q += fil([(mix(176, 30, f), -352*f), (mix(120, 34, f), -296*f)], c, 5)
    q += p('M-58 -384H62V-366H-58Z', c)+roue(0, -424, 54, c, 9)+fil([(-58, -384), (0, -424), (62, -384)], c, 7)+p('M-40 -486L0 -508L40 -486V-476H-40Z', c)
    # les halles
    T = [(-330, 96, 150), (-182, 128, 132), (-52, 150, 110), (60, 104, 190), (246, 76, 110)]
    for a, h, l in T:
        q += p(f'M{a-2} 6V{-h}L{a+l/2} {-h-38}L{a+l+3} {-h}V6Z', c)
        if nei: q += p(f'M{a-7} {-h+2}L{a+l/2} {-h-40}L{a+l+7} {-h+2}L{a+l+4} {-h-9}L{a+l/2} {-h-53}L{a-4} {-h-9}Z', nei)
    if vit:
        r = random.Random(3)
        for a, h, l in T:
            for i in range(int(l//26)):
                if r.random() < .72*lueur: q += p(f'M{a+12+i*26} {-h+26}h11v20h-11Z', vit)
        q += p('M-18 6V-52Q0 -74 18 -52V6Z', vit)
    return g(f'translate({x} {y}) scale({k})', q)


def terril(x, y, l, h, c, cl=None, seed=1, nei=None):
    r = random.Random(seed); n = 22
    G = [(x-l*(1-i/n)+r.uniform(-6, 6), y-h*(i/n)**1.12+r.uniform(-4, 4)) for i in range(n)]; D = [(x+l*.16+l*.96*(i/n)+r.uniform(-6, 6), y-h*(1-i/n)**1.08+r.uniform(-4, 4)) for i in range(n+1)]
    q = p(poly(G+D), c)
    if cl: q += p(poly([(x+l*.02, y-h*.98)]+[(x+l*.10+l*.20*i/8+r.uniform(-16, 16), y-h*(1-i/8)) for i in range(1, 9)]+[D[-1]]+D[::-1][1:]), cl)
    if nei:
        for i in range(26): f = r.uniform(.1, .95); a = r.uniform(-.9, .9)*f; u = r.uniform(18, 60); q += fil([(x+l*a, y-h*(1-f)), (x+l*a+(1 if a > 0 else -1)*u*.8, y-h*(1-f)+u*h/l)], nei, r.uniform(3, 7))
    return q


def arbre(x, y, h, c, seed, w=1.):
    """Un arbre nu, tordu par le vent."""
    r = random.Random(seed); q = []
    def br(x, y, a, l, e):
        P = [(x, y)]
        for _ in range(4): a += r.uniform(-.20, .22); x += l/4*C(a); y += l/4*S(a); P.append((x, y))
        q.append(fil(P, c, round(e, 1)))
        if l > h*.07:
            for s in (-1, 1)[:2 if r.random() < .86 else 1]: br(x, y, a+s*r.uniform(.25, .62), l*r.uniform(.60, .80), e*.62)
    br(x, y, -math.pi/2+r.uniform(-.1, .1), h*.34, h*.045*w); return ''.join(q)


def maison(x, y, l, h, c, toit, vit=None, seed=0, ch=True, ombre=None):
    """Une maison du coron, de face, avec sa neige."""
    r = random.Random(seed); q = p(f'M{x} {y}V{y-h}L{x+l/2} {y-h-l*.36}L{x+l} {y-h}V{y}Z', c)
    if ch: q = p(f'M{x+l*.68} {y-h-l*.02}V{y-h-l*.46}H{x+l*.82}V{y-h-l*.02}Z', c)+p(f'M{x+l*.65} {y-h-l*.45}H{x+l*.85}V{y-h-l*.50}H{x+l*.65}Z', toit)+q
    q += L([(x-l*.09, y-h+l*.06, 1), (x+l/2, y-h-l*.36, 1), (x+l*1.09, y-h+l*.06, 1), (x+l*1.08, y-h-l*.03), (x+l*.55, y-h-l*.45), (x+l*.45, y-h-l*.45), (x-l*.08, y-h-l*.03)], toit, 4)
    if vit:
        for i, a in enumerate((.16, .62)): q += p(f'M{x+l*a} {y-h*.34}V{y-h*.74}H{x+l*(a+.22)}V{y-h*.34}Z', vit if (seed+i) % 5 else ombre or c)+fil([(x+l*(a+.11), y-h*.74), (x+l*(a+.11), y-h*.34)], c, l*.018)+fil([(x+l*a, y-h*.55), (x+l*(a+.22), y-h*.55)], c, l*.018)
    return q


# ------------------------------------------------------------------ les gens, vus de dos ; repère : pieds à 0, homme de 138
def etienne(x, y, h, d='A', c=N, foul=J, bord=None, pas=0., cot=1):
    """A : la casquette et le foulard jaune. B : tête nue, cheveux en bataille, col relevé."""
    q = ''
    for s, k in ((-1, pas), (1, -pas)):                      # les jambes : l'une porte, l'autre décolle le talon
        up = max(0, k)*9
        q += p(poly(lissage([(s*1, -66, 1), (s*14, -66, 1), (s*13.4, -36), (s*(11.6-k), -6-up, 1), (s*(3.2-k), -6-up, 1), (s*3.2, -38)], 7)), c)
        q += p(poly(lissage([(s*(3.2-k), -10-up, 1), (s*(11.6-k), -10-up, 1), (s*(13.4-k), -4-up*.4), (s*(12.4-k), 0-up*.3), (s*(4-k), 0-up*.3), (s*(2.2-k), -3-up*.4)], 5)), c)
    if d == 'A':
        q += p(poly(lissage([(-6, -116), (-15, -111.5), (-21, -106), (-23.6, -92), (-25.4, -78), (-21, -68.6), (-16.4, -66), (-16.8, -55, 1), (0, -53.4), (16.8, -55, 1), (16.4, -66), (21, -68.6), (25.4, -78), (23.6, -92), (21, -106), (15, -111.5), (6, -116)], 8)), c)
    else:
        q += p(poly(lissage([(-8, -117), (-17, -111), (-24, -105), (-26.6, -90), (-28, -75), (-23, -64), (-18.6, -62), (-20, -48, 1), (0, -46), (20, -48, 1), (18.6, -62), (23, -64), (28, -75), (26.6, -90), (24, -105), (17, -111), (8, -117)], 8)), c)
    q += p(poly(lissage([(-5.6, -112, 1), (-5, -122), (5, -122), (5.6, -112, 1)], 5)), c)                                     # la nuque
    q += p(poly(lissage([(-8.2, -127), (-9.6, -123), (-7.8, -120.4), (-5.6, -117.4), (0, -116), (5.6, -117.4), (7.8, -120.4), (9.6, -123), (8.2, -127), (7.6, -134), (-7.6, -134)], 7)), c)      # le crâne, les oreilles
    if d == 'A':
        q += p(poly(lissage([(-8.6, -127, 1), (-12, -131.4), (-10.4, -136.6), (-2, -139.6), (7, -138.6), (12.2, -133.6), (10.6, -128.8), (8.6, -127, 1), (0, -125.6)], 7)), c)
    else:
        q += p(poly(lissage([(-8.8, -122), (-10.4, -130), (-10, -136), (-5, -140.6), (1, -140), (4, -142.4, 1), (6, -138.6), (10.6, -138, 1), (10, -133.6), (11.6, -130), (9, -128), (8.8, -121.4), (4, -118.6, 1), (1, -121), (-3, -118, 1), (-5, -121)], 4)), c)
    o = ''
    if foul and d == 'A':
        o += p(poly(lissage([(-9.4, -121.6), (0, -118.4), (9.4, -121.6), (10.8, -113.4), (4, -109), (-4, -109), (-10.4, -113.4)], 6)), foul)
        o += p(poly(lissage([(3, -113, 1), (9, -112, 1), (15, -101), (13.4, -88), (17.4, -77, 1), (10, -75.6, 1), (8, -88), (8, -101)], 7)), foul)+tr('M4.4 -110Q9 -100 9.6 -88', teinte(foul, N, .35), 1.3)
    if d == 'B': o += p(poly(lissage([(-12, -111), (-7.4, -118, 1), (0, -115.6), (7.4, -118, 1), (12, -111), (0, -108)], 5)), N3)
    t = lambda s_, dx=0, dy=0: g(f'translate({x+dx:.1f} {y+dy:.1f}) scale({h/138*cot:.4f} {h/138:.4f})', s_)
    if bord:                                                 # un filet de lumière, d'un seul côté
        return t(q.replace(c, bord), h*.005, -h*.002)+t(q+o)
    return t(q+o)


def mineur(x, y, h, c, i, lampe=None, bord=None):
    """Une personne de la foule : casquette, fichu et jupe, tête nue, enfant."""
    k = i % 7; e = h/138*(.72 if k == 5 else 1); r = random.Random(i); a = r.uniform(-2, 2)
    f = k in (1, 4)
    q = (p(poly(lissage([(-8, -114), (-19, -106), (-22, -84), (-17, -66), (-23, -4, 1), (23, -4, 1), (17, -66), (22, -84), (19, -106), (8, -114)], 5)), c) if f else
         p(poly(lissage([(-7, -115), (-19, -109), (-23, -90), (-21, -66), (-17, -52), (-15, 0, 1), (-2.5, 0, 1), (0, -50, 1), (2.5, 0, 1), (15, 0, 1), (17, -52), (21, -66), (23, -90), (19, -109), (7, -115)], 5)), c))
    q += p(poly(lissage([(-7, -112), (-9, -124), (-6, -133), (6, -133), (9, -124), (7, -112)], 5)), c)
    if f: q += p(poly(lissage([(-12, -108), (-11, -126), (0, -138), (11, -126), (12, -108), (0, -102)], 5)), c)
    elif k in (0, 2, 3, 6): q += p(poly(lissage([(-9, -127, 1), (-12, -132), (-4, -139), (8, -138), (12, -131), (9, -127, 1)], 4)), c)
    t = lambda s_, dx=0., dy=0.: g(f'translate({x+dx:.1f} {y+dy:.1f}) rotate({a:.1f}) scale({e:.4f})', s_)
    o = t(q.replace(c, bord), h*.014, -h*.01) if bord else ''
    o += t(q)
    if lampe: lx, ly = x+19*e, y-50*e; o += p(rond(lx, ly, 8*e), lampe)+p(rond(lx, ly, 4*e), B)
    return o


def lanterne(x, y, k, feu=J, c=N, fil_=None):
    """Une lampe de mineur : un corps noir, une seule lumière."""
    q = tr('M-13 -40Q-16 -66 0 -68Q16 -66 13 -40', c, 4)+p('M-15 -44Q-12 -54 0 -56Q12 -54 15 -44L17 -36H-17Z', c)+p('M-14 -36H14V16H-14Z', feu)+p(poly(lissage([(0, -26), (7, -6), (5, 6), (-5, 6), (-7, -6)], 6)), B)
    q += fil([(-14, -36), (-14, 16)], c, 3.4)+fil([(14, -36), (14, 16)], c, 3.4)+p('M-19 16H19L21 34H-21Z', c)
    return (fil([(x, y-68*k), (x, fil_)], c, 3) if fil_ is not None else '')+g(f'translate({x} {y}) scale({k})', q)


# ------------------------------------------------------------------ 1 : tout le ciel est jaune
def p1():
    s = plein(J)+nuage(-60, 250, 520, 60, J1)+nuage(560, 170, 620, 76, J1)+nuage(300, 430, 430, 40, J1)+nuage(820, 520, 360, 44, J1)
    s += terril(110, 830, 330, 300, J2, '#b97a1c', 2)+terril(930, 830, 260, 190, J2, '#b97a1c', 5)+colline(806, 14, 2, J2)
    for i in range(18): s += maison(-20+i*62, 842+6*S(i), 46, 24, J3, J1, None, i)
    s += mine(690, 872, 1.12, N, J, B, fum=N2)+colline(868, 20, 6, B)
    s += p('M540 1400L1120 1400V1010Q880 900 742 884L690 882Q780 930 720 990Q560 1120 540 1400Z', B1)+p('M250 1400Q300 1130 560 1010Q720 940 668 878H704Q770 940 660 1020Q500 1140 560 1400Z', N2)
    for i in range(7): u = i/6; s += tr(f'M{mix(300, 400, u):.0f} 1400Q{mix(350, 430, u):.0f} 1140 {mix(590, 625, u):.0f} 1016Q{mix(712, 716, u):.0f} 950 686 884', N3, mix(3, 5, abs(u-.5)))
    for i, (x, h) in enumerate(((60, 560), (250, 390))):                                            # les poteaux du chemin
        y = (1330, 1100, 985)[i]; s += fil([(x, y), (x+3, y-h)], N, h*.026)+fil([(x-h*.085, y-h*.93), (x+h*.085, y-h*.94)], N, h*.018)
        if i < 1: x2, h2, y2 = ((262, 390, 1100), (396, 270, 985))[i]; s += tr(f'M{x-h*.08} {y-h*.93}Q{(x+x2)/2} {(y-h+y2-h2)/2+60} {x2-h2*.08} {y2-h2*.93}', N, 3-i*.7)
    s += p(poly([(520, 1124), (560, 1124), (500, 1400), (360, 1400)]), N, op=.9)+etienne(540, 1126, 190, 'A', foul=B, pas=.5)
    r = random.Random(8)
    for _ in range(40): x, y = r.uniform(0, 1080), r.uniform(900, 1340); s += tr(f'M{x:.0f} {y:.0f}q{r.uniform(20, 60):.0f} -7 {r.uniform(60, 130):.0f} 0', B2, 3) if x > 760 or x < 170 else ''
    for x, y, k in ((300, 360, 1), (360, 400, .7), (250, 420, .6), (430, 340, .5)): s += tr(f'M{x-22*k} {y-7*k}Q{x-9*k} {y-13*k} {x} {y}Q{x+9*k} {y-13*k} {x+22*k} {y-9*k}', N, 6*k)
    return s


# ------------------------------------------------------------------ 2 : le jour blanc
def p2():
    s = plein(B1)+p('M-10 -10H1090V300Q700 420 -10 330Z', '#c2cdd0')+nuage(420, 330, 760, 90, '#cdd6d8')+terril(760, 620, 330, 230, B2, '#94a6ae', 4)+terril(330, 620, 210, 130, B2, '#94a6ae', 6)+colline(604, 10, 3, '#bac7cb')
    s += mine(560, 640, .46, B3, None, None, fum='#b0bec3')+colline(636, 12, 9, B)
    for i in range(13): s += maison(40+i*58+(i//5)*34, 690+4*S(i*2), 46, 26, N2, B, J if i == 7 else None, i, ombre=N2)
    s += colline(700, 16, 12, B)
    for i in range(9): x = 70+i*118; s += arbre(x, 786+10*S(i), 130+20*S(i*3), N3, i+2, .8)
    s += colline(784, 20, 5, '#e6e9e5')
    s += p('M-20 1010Q300 940 620 1000Q900 1050 1120 960V1030Q880 1120 600 1070Q300 1020 -20 1090Z', B2)+p('M-20 1026Q300 960 620 1016Q900 1066 1120 980V1000Q900 1086 620 1036Q300 980 -20 1046Z', '#8fa3ac')      # le canal gelé
    r = random.Random(3)
    for i in range(34): u = i/33; x = mix(240, 592, u)+10*S(i*2.4); y = mix(1380, 1150, u); s += el(round(x+(9 if i % 2 else -9)*(1.5-u)), round(y), round(mix(9, 4.5, u), 1), round(mix(5, 2.4, u), 1), B2)      # ses pas
    s += el(612, 1145, 34, 6, B2)+etienne(610, 1144, 146, 'A', foul=J, pas=.5)
    s += arbre(1000, 1440, 980, N, 33, .7)+arbre(70, 1250, 420, N, 12, .7)
    return s+neige_(150, 7, '#ffffff', r1=6)


# ------------------------------------------------------------------ 3 : la nuit bleue
def p3():
    s = plein(U)+p('M-10 330Q400 250 1090 360V800H-10Z', '#1b3348')+p('M-10 480Q500 400 1090 520V800H-10Z', U1)+terril(210, 660, 300, 250, '#142536', U, 3, )+mine(545, 706, .78, '#0e1a26', J, U2, fum='#2b4b63')
    r = random.Random(5); X = []
    for k in range(6):                                       # les rangs du coron, de plus en plus proches
        u = k/5; l = mix(74, 250, u**1.4); y = mix(716, 1210, u**1.25); h = l*.52; c = teinte('#172a3b', '#0d151d', u); t = teinte('#7f99a8', '#c9d6da', u); dec = (k % 2)*l*.5
        s += colline(y-h*.2, 6, k+2, teinte('#3b5d75', '#5f7f92', u))
        n = int(1200/l)+2
        for i in range(n):
            x = -l*.7-dec+i*l*1.12
            if abs(x+l/2-540) < mix(40, 190, u): continue    # la rue
            s += maison(x, y, l, h, c, t, J if r.random() < .62 else '#20384b', i+k*3, ch=False, ombre='#20384b')
            X.append((x, y, l))
    s += p('M530 704Q540 860 250 1400H860Q580 860 560 704Z', '#86a0ae')+p('M538 704Q545 860 470 1400H660Q562 860 552 704Z', '#a9bdc6')
    for x, y, l in X:
        if y > 1200 and 0 < x+l*.2 < 1000: s += p(poly([(x+l*.16, y), (x+l*.38, y), (x+l*.30+(-24 if x > 540 else 40), y+l*.42), (x-l*.02+(-24 if x > 540 else 40), y+l*.42)]), J, op=.55)
    for x, h, i in ((520, 118, 1), (566, 76, 5), (488, 70, 5)): s += p(poly([(x-9, 1076), (x+9, 1076), (x+44, 1172), (x+2, 1172)]), '#5b7787')+mineur(x, 1078, h, N, i)
    return s+neige_(130, 4, '#e8eef0', r1=5)


# ------------------------------------------------------------------ 4 : la galerie
def p4():
    s = plein(N); r = random.Random(2); cx, cy = 540, 600; T = ['#1b1612', J4, '#6b4318', J3, '#b2741d', J2, '#e2aa30', J]
    def cadre(k, m=1.): return [(cx-410*k*m, cy+560*k), (cx-350*k*m, cy-400*k), (cx-180*k, cy-462*k), (cx+150*k, cy-470*k), (cx+356*k*m, cy-404*k), (cx+420*k*m, cy+560*k)]
    Z = [1.42, 1.1, .84, .63, .46, .33, .23, .155]
    for i, k in enumerate(Z):
        P = [(x+r.uniform(-16, 16)*k, y+r.uniform(-14, 14)*k) for x, y in cadre(k)]; s += p(poly(lissage([(x, y, 1) if j in (0, 5) else (x, y) for j, (x, y) in enumerate(P)], 6)), T[i])
        c = teinte(N, T[max(0, i-3)], .25)                    # le boisage : deux troncs et un chapeau, jamais droits
        a, b = cx-366*k, cx+372*k; w = 46*k
        s += p(poly(lissage([(a-w, cy+566*k, 1), (a-w*.5+8*k, cy+80*k), (a-w*.3, cy-372*k, 1), (a+w*.9, cy-372*k, 1), (a+w*.9+10*k, cy+60*k), (a+w*.5, cy+566*k, 1)], 6)), c)
        s += p(poly(lissage([(b-w*.6, cy+566*k, 1), (b-w*.9, cy+40*k), (b-w*.7, cy-372*k, 1), (b+w*.5, cy-372*k, 1), (b+w*.7-9*k, cy+70*k), (b+w*.9, cy+566*k, 1)], 6)), c)
        s += p(poly(lissage([(cx-450*k, cy-372*k, 1), (cx-440*k, cy-426*k), (cx-20*k, cy-448*k), (cx+446*k, cy-420*k), (cx+452*k, cy-366*k, 1), (cx+20*k, cy-388*k)], 6)), c)
        for m_ in range(10): u = r.uniform(-.8, 1.2); a_ = (a, b)[m_ % 2]; s += fil([(a_+r.uniform(-.3, .5)*w, cy+u*300*k), (a_+r.uniform(-.3, .5)*w, cy+(u+.3)*300*k)], T[min(7, i+1)], 2.4*k+.6)
    s += p(poly([(cx-66, cy+84), (cx+66, cy+84), (cx+60, cy-60), (cx+8, cy-76), (cx-58, cy-62)]), J3)+p(poly([(cx-34, cy+84), (cx+34, cy+84), (cx+30, cy-20), (cx-30, cy-22)]), J4)
    s += p(f'M{cx-52} {cy+84}L{cx-560} 1400H{cx+560}L{cx+52} {cy+84}Z', J3)+p(f'M{cx-34} {cy+84}L{cx-300} 1400H{cx+300}L{cx+34} {cy+84}Z', J2)+p(f'M{cx-16} {cy+84}L{cx-120} 1400H{cx+120}L{cx+16} {cy+84}Z', J)
    for i in range(13): k = 1/(1+i*.42); y = cy+84+720*k*.98; l = 300*k*.98+24; s += p(f'M{cx-l*1.15:.0f} {y:.0f}H{cx+l*1.15:.0f}V{y+34*k:.0f}H{cx-l*1.15:.0f}Z', J4)
    for q in (-1, 1): s += p(poly([(cx+q*20, cy+84), (cx+q*24, cy+84), (cx+q*232, 1400), (cx+q*206, 1400)]), N)
    y = 850; s += p(poly([(cx-92, y), (cx+92, y), (cx+150, y+70), (cx-150, y+70)]), J4)
    s += mineur(cx, y+8, 262, N, 1, bord=J)                  # penchée derrière, les deux bras sur le bord
    s += p(poly([(cx-104, y-104), (cx+104, y-104), (cx+74, y-16), (cx-74, y-16)]), N)+p('M%d %dH%dV%dH%dZ' % (cx-112, y-112, cx+112, y-98, cx-112), N3)
    for q in (-1, 1): s += p(poly(lissage([(cx+q*26, y-186, 1), (cx+q*44, y-170), (cx+q*60, y-112, 1), (cx+q*42, y-106, 1), (cx+q*22, y-150, 1)], 5)), N)+p(f'M{cx+q*64-9} {y-20}h18v26h-18Z', N)
    s += lanterne(cx, y-46, .74, J, '#0c0d10')
    for _ in range(46): a = r.choice((-1, 1)); u = r.random(); x = cx+a*mix(330, 640, u)*mix(.7, 1.1, r.random()); yy = r.uniform(1130, 1380); k = r.uniform(14, 46); s += p(poly([(x+k*C(t_)*r.uniform(.7, 1.1), yy+k*.7*S(t_)*r.uniform(.7, 1.1)) for t_ in (0, 1, 2, 3.1, 4, 5.2)]), r.choice((N, N, N2, '#2a1d12')))
    return s


# ------------------------------------------------------------------ 5 et 6 : Étienne, deux dessins
def perso(d):
    if d == 'A':
        s = plein(B1)+nuage(500, 250, 700, 80, '#e3e7e5')+terril(230, 800, 380, 260, B2, '#94a6ae', 4)+mine(800, 800, .6, B3, J, None, fum='#b0bec3')+colline(792, 12, 3, B)
        for i in range(7): s += maison(-30+i*70, 850+5*S(i), 54, 30, N2, '#ffffff', J if i == 3 else None, i, ombre=N2)
        s += colline(880, 22, 8, '#e6e9e5')+p('M470 1400Q560 1080 700 960Q770 890 790 810H806Q800 900 760 980Q690 1120 760 1400Z', B2)+arbre(985, 1250, 420, N, 12, .7)
        return s+p(poly([(530, 1232), (640, 1232), (700, 1400), (500, 1400)]), B3)+etienne(590, 1236, 660, 'A', bord=J, pas=.5)+neige_(90, 7, '#ffffff', r1=6)
    s = plein(U)+p('M-10 380Q400 300 1090 420V900H-10Z', '#1b3348')+p('M-10 560Q500 480 1090 600V900H-10Z', U1)+terril(900, 840, 330, 260, '#142536', U, 3)+mine(330, 846, .66, '#0e1a26', J, U2, fum='#2b4b63')+colline(836, 14, 5, '#5f7f92')
    for i in range(8): s += maison(560+i*70, 900+5*S(i), 54, 30, '#122130', '#c9d6da', J if i % 3 else None, i, ombre='#20384b')
    s += colline(930, 20, 8, '#8aa3b0')+p('M360 1400Q500 1120 420 990Q350 920 324 850H340Q380 910 470 980Q600 1120 660 1400Z', '#5b7787')
    return s+p(poly([(430, 1232), (550, 1232), (610, 1400), (400, 1400)]), U1)+etienne(490, 1236, 660, 'B', bord=J, pas=-.5)+neige_(110, 4, '#e8eef0')


# ------------------------------------------------------------------ 7, 8, 9 : « chez elle aussi, on a faim », trois cadrages
def p7():
    """La longue table, vue du bout : des bols vides, un seul pain, et Catherine tout au fond."""
    s = plein('#2a1c12')+p('M-10 -10H1090V640H-10Z', '#1d1512')
    for i in range(9): s += p(f'M{i*128-40} -10H{i*128+12}V640H{i*128-40}Z', '#241a14')
    s += L([(540, 130), (760, 210), (850, 420), (800, 640, 1), (280, 640, 1), (230, 420), (320, 210)], '#452c15')+L([(540, 160), (700, 240), (760, 420), (720, 640, 1), (360, 640, 1), (320, 420), (380, 240)], '#6b4318')
    s += p('M404 300H676V560H404Z', '#120f0e')+p('M420 316H660V544H420Z', U1)+p('M420 470Q520 440 660 462V544H420Z', B2)+mine(604, 486, .15, N, J, None)+fil([(540, 316), (540, 544)], '#120f0e', 10)+fil([(420, 430), (660, 430)], '#120f0e', 10)
    bord_ = lambda y: mix(110, 640, (y-640)/760)
    s += mineur(540, 716, 226, N, 1)
    for k in range(4):                                       # quatre de chaque côté ; la table leur cache les jambes
        u = (k/3)**1.5; h = mix(230, 600, u); y = mix(700, 1180, u); x = bord_(y)+h*.03
        for q in (-1, 1):
            e = h*(.8 if (k, q) in ((1, 1), (2, -1)) else 1); m = mineur(0, e*.55, e, N, (1, 5, 5, 4, 0, 5, 1, 3)[k*2+(q > 0)], bord=J); s += g(f'translate({540+q*x:.0f} {y:.0f}) scale({-q} 1)', m)
    s += p('M430 640H650L1180 1400H-100Z', J)+p('M494 640H586L820 1400H260Z', J1)
    for i in range(1, 6): u = i/6; s += fil([(mix(430, 650, u), 640), (mix(-100, 1180, u), 1400)], J2, 3)
    for k in range(4):
        u = (k/3)**1.4; w = mix(26, 92, u); y = mix(700, 1230, u); dx = bord_(y)*.66
        for q in (-1, 1):
            x = 540+q*dx; s += el(x+w*.16, y+w*.34, w*1.1, w*.36, J2)+p(f'M{x-w} {y}Q{x-w*.7} {y+w*.62} {x-w*.3} {y+w*.62}H{x+w*.3}Q{x+w*.7} {y+w*.62} {x+w} {y}Z', N)+el(x, y, w, w*.32, B)+el(x, y+w*.03, w*.86, w*.24, B2)
    s += el(548, 908, 30, 7, J2)+L([(516, 905, 1), (520, 888), (540, 880), (562, 890), (566, 905, 1)], J3)+tr('M534 885L540 896', J1, 3)
    return s+lanterne(540, 232, 1.15, J1, '#0e0c0b', -10)


def p8():
    """La porte ouverte sur la neige : ils attendent, dans la seule lumière du coron."""
    s = plein(U)+p('M-10 200Q500 120 1090 240V700H-10Z', '#1b3348')
    for i in range(9): s += maison(-40+i*136, 560, 112, 66, '#122130', '#5b7a8d', None, i)
    s += p('M-10 548H1090V1370H-10Z', '#6d8999')+p('M-10 620Q540 560 1090 640V1370H-10Z', '#8aa3b0')
    s += p('M660 330V130H730V330Z', '#0e1822')+p('M650 138Q695 104 740 138V150H650Z', B)
    s += p('M250 760V360L540 170L830 360V760Z', '#0e1822')+L([(206, 404, 1), (540, 172, 1), (874, 404, 1), (872, 356), (540, 122, 1), (208, 356)], B, 5)
    r = random.Random(4)
    for _ in range(38): x, y = r.uniform(262, 790), r.uniform(390, 740); s += p(f'M{x:.0f} {y:.0f}h{r.uniform(18, 34):.0f}v9h-26Z', '#182838') if not 400 < x < 690 else ''
    s += p('M300 470H384V590H300Z', '#22384a')+fil([(342, 470), (342, 590)], '#0e1822', 7)+fil([(300, 530), (384, 530)], '#0e1822', 7)+p('M696 470H780V590H696Z', '#22384a')+fil([(738, 470), (738, 590)], '#0e1822', 7)+fil([(696, 530), (780, 530)], '#0e1822', 7)
    s += p('M442 760V452H638V760Z', J)+p('M470 760V500H610V760Z', J1)+p('M442 760V452L398 430V790Z', '#0a1119')+p('M404 780V440L398 430V790Z', J2)
    s += p('M442 760H638L1000 1400H80Z', J)+p('M494 760H586L720 1400H360Z', J1)
    for x, h, i, w in ((486, 244, 0, 30), (598, 226, 4, 32), (545, 168, 5, 20)):
        u = (x-540)/540; s += p(poly([(x-w*.6, 764), (x+w*.6, 764), (x+u*1000+w*3, 1400), (x+u*1000-w*3, 1400)]), J3, op=.85)
    for x, h, i, w in ((486, 244, 0, 30), (598, 226, 4, 32), (545, 168, 5, 20)): s += mineur(x, 766, h, N, i)
    return s+lanterne(540, 500, .5, B, N, 452)+neige_(120, 9, '#eef3f4', r1=6)


def p9():
    """Petits autour d'une table presque vide ; la lampe posée au sol jette leurs ombres, immenses, sur le mur."""
    G = ((250, 172, 0), (352, 158, 4), (432, 96, 5), (654, 110, 5), (735, 150, 1), (838, 176, 3))
    s = plein(J3)+p('M-10 -10H1090V960H-10Z', J2)+L([(540, 40), (900, 160), (1060, 520), (1000, 960, 1), (80, 960, 1), (20, 520), (180, 160)], J)
    r = random.Random(6)
    for _ in range(60): x, y = r.uniform(0, 1040), r.uniform(20, 900); s += tr(f'M{x:.0f} {y:.0f}h{r.uniform(20, 70):.0f}', J3, 3, .3)
    for x, h, i in G: s += mineur(540+(x-540)*1.62, 962, h*4.1, J3, i)
    s += p('M-10 960H1090V1370H-10Z', J4)+L([(540, 960), (980, 1010), (1020, 1140), (540, 1260), (60, 1140), (100, 1010)], J3)+L([(540, 1000), (800, 1030), (820, 1130), (540, 1190), (260, 1130), (280, 1030)], J2)
    for i in range(1, 9): u = i/9; s += fil([(mix(200, 880, u), 960), (mix(-500, 1580, u), 1400)], N, 2.5, .35)
    s += p('M-10 1000H24V1060H170V1124H156V1100H24V1124H-10Z', N)+L([(20, 1062, 1), (24, 1040), (60, 1036), (164, 1046), (172, 1062, 1)], B2)      # le lit
    s += p('M900 790H1030V1100H900Z', N)+p('M950 790V-10H980V790Z', N)+p('M925 870H1005V930H925Z', N3)                        # le poêle, éteint
    for x, h, i in G: s += el(x, 1112, h*.24, 9, J4)+mineur(x, 1112, h, N, i)
    s += p('M466 1050H620V1064H466Z', N)+p('M478 1062H490V1140H478Z', N)+p('M596 1062H608V1140H596Z', N)
    for x in (486, 520, 566, 600): s += p(f'M{x-15} 1036Q{x-9} 1050 {x} 1050Q{x+9} 1050 {x+15} 1036Z', N)+el(x, 1036, 15, 4, B)
    return s+L([(535, 1050, 1), (537, 1041), (546, 1040), (551, 1050, 1)], J1)+lanterne(540, 1220, 1.1, J1, N)


# ------------------------------------------------------------------ 10 : la foule
def p10():
    """Trois mille : un fleuve noir qui coule des corons jusqu'à la mine."""
    s = plein(J)+nuage(-40, 210, 620, 60, J1)+nuage(600, 140, 560, 64, J1)+terril(900, 470, 300, 220, J2, '#b97a1c', 3)+mine(300, 500, .74, N, J, B, fum=N2)+colline(486, 14, 4, B)
    r = random.Random(1); Q_ = lambda u: (540+310*S(2.5*u-2.35)*(1-.15*u)+30*u, mix(506, 1660, u**1.6)); P = []
    for k in range(1500):
        u = r.random()**.6; x, y = Q_(u); l = mix(9, 430, u**1.5); P.append((y, x+r.uniform(-1, 1)*l*(1 if r.random() < .9 else 1.3), mix(13, 300, u**1.75)*r.uniform(.9, 1.1), r.randrange(99)))
    for i in range(16): u = i/15; s += tr(f'M{r.uniform(-20, 900):.0f} {mix(560, 1330, u):.0f}q70 -12 {mix(60, 260, u):.0f} 0', B1, mix(3, 9, u))
    for i in range(7): s += maison(700+i*56, 590+6*S(i), 44, 24, N2, B, None, i)
    for y, x, h, i in sorted(P): s += mineur(round(x), y, h, teinte(N3, N, min(1, h/90)), i, bord=teinte(N, B, min(1, max(0, (h-45)/150))) if h > 45 else None)
    return s


T = {1: ('1 · Paysage : le ciel jaune', p1), 2: ('2 · Paysage : le jour blanc', p2), 3: ('3 · Paysage : la nuit bleue', p3), 4: ('4 · Intérieur : la galerie', p4), 5: ('5 · Étienne : casquette, foulard', lambda: perso('A')),
     6: ('6 · Étienne : tête nue', lambda: perso('B')), 7: ('7 · La faim : la longue table', p7), 8: ('8 · La faim : la porte ouverte', p8), 9: ('9 · La faim : les ombres', p9), 10: ('10 · La foule : le fleuve noir', p10)}
if __name__ == '__main__':
    O = Path('out/germinal-atelier'); O.mkdir(parents=True, exist_ok=True); import affiche
    for k in map(int, sys.argv[1:] or T):
        Image.open(io.BytesIO(bytes(resvg_py.svg_to_bytes(svg_string=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1360">{T[k][1]()}</svg>', width=1080, height=1360)))).convert('RGB').save(O/f'{k:02}.png')
    F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 23); w, h = 440, 554; im = Image.new('RGB', (5*(w+14)+14, 2*(h+54)+14), '#f4efe4'); d = ImageDraw.Draw(im)
    for i, k in enumerate(T):
        x, y = 14+i % 5*(w+14), 14+i//5*(h+54); d.text((x, y), T[k][0], '#241e21', font=F)
        if (O/f'{k:02}.png').exists(): im.paste(Image.open(O/f'{k:02}.png').resize((w, h), Image.LANCZOS), (x, y+36))
    im.save(O/'feuille.jpg', quality=93)
