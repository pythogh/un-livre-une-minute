"""Atelier de style, tour 3 (1er janvier 2027) : « trop enfantin, les échelles sont pas respectées ; plutôt le style du Meilleur des mondes ou de La Chute ».
Tout est construit en mètres, avec une vraie caméra : un homme fait 1,72 m, une porte 2 m, une galerie 2 m, le chevalement 30 m.
Personnages de dos, sans visage, sans cerne ; une seule source de lumière par image.

    python3 livres/12-zola-germinal/affiche/atelier3.py [01 02 …]   → out/germinal-atelier-3/"""
import math, random, sys
from pathlib import Path
sys.path[:0] = ['outils']
from affiche import clip, el, fil, g, image, lissage, mix, p, poly, rond, teinte, tr
from PIL import Image, ImageDraw, ImageFont

C, S = math.cos, math.sin
L = lambda P, c, n=8: p(poly(lissage(P, n)), c)
# A, la nuit d'acier (vers Le Meilleur des mondes) ; B, le charbon et le jaune (vers La Chute). n : du plus noir au plus clair ; l : la lampe, du brun au clair
A = dict(n=['#0a131f', '#101f30', '#182e44', '#22435d', '#356079', '#5f8799', '#9db8bf', '#dbe4e0'], l=['#4b3c22', '#8d6a22', '#cf9722', '#f3c234', '#fbe08f'], b='#f8f1de')
B = dict(n=['#120d0a', '#1e1510', '#30200f', '#4d3110', '#7a4c11', '#a96c13', '#d69a1c', '#f0bd33'], l=['#5e3b10', '#9a6113', '#d6951a', '#f4bf2e', '#fbdd85'], b='#fbf4df')


class Cam:
    def __init__(s, oeil, hor, f): s.e, s.h, s.f = oeil, hor, f
    def __call__(s, X, Y, Z): return 540+s.f*X/Z, s.h+s.f*(s.e-Y)/Z
    def q(s, P, c, op=1): return p(poly([s(*a) for a in P]), c, op=op)
    def l(s, P, c, w, op=1): return fil([s(*a) for a in P], c, w, op)
    def m(s, Z): return s.f/Z                                # un mètre, en pixels, à cette distance
    def pose(s, X, Z, q, Y=0): x, y = s(X, Y, Z); return g(f'translate({x:.1f} {y:.1f}) scale({s.m(Z)/100:.4f})', q)


# ------------------------------------------------------------ les gens, de dos, en centimètres ; origine au sol
def sym(P): return P+[(-a[0], *a[1:]) for a in P[::-1]]
JAMBE = [(1.2, -84, 1), (16.5, -84, 1), (15.4, -46), (13.4, -9, 1), (4.2, -9, 1), (3.2, -44)]
PIED = [(3.4, -10, 1), (13.8, -10, 1), (15, -3.4), (13.6, 0), (4.6, 0), (2.6, -3)]
VESTE = sym([(0, -150.5), (6.6, -149.6), (12.5, -145), (20.4, -140.4), (24.4, -131), (26.6, -114), (27.4, -101), (24.2, -89.6), (20.4, -84.6), (20.8, -75, 1), (0, -73.4)])
TETE_ = sym([(0, -173), (5.6, -171.4), (8.6, -165), (8.9, -160.4, 1), (10.2, -160.2), (10, -155.4), (8.4, -154.2, 1), (6.9, -149), (6.4, -143, 1)])
CASQ = [(-9.6, -162.4, 1), (-12.6, -165.6), (-12.4, -170), (-6, -174.6), (3, -175.2), (10.6, -172.2), (13, -167.2), (10.2, -162.4, 1), (0, -161.2)]
def homme(c, bord=None, pas=0., casq=True, det=None, e=1., cot=1, w=1.5):
    """bord : un filet de lumière du côté cot. det : la couleur des coutures."""
    F = []
    for sg, k in ((-1, pas), (1, -pas)):
        u = max(0, k)*5; F += [poly(lissage([(sg*x, y-(u if y > -20 else 0), *z) for x, y, *z in JAMBE], 6)), poly(lissage([(sg*x, y-u, *z) for x, y, *z in PIED], 5))]
    F += [poly(lissage(VESTE, 8)), poly(lissage(TETE_, 6))]+([poly(lissage(CASQ, 7))] if casq else [poly(lissage([(-9, -160, 1), (-10, -168), (-5, -175), (3, -175.6), (9.4, -170), (9, -160, 1), (0, -157)], 6))])
    q = ''.join(p(d, c) for d in F)
    if bord: q = g(f'translate({cot*w} {-w*.35})', ''.join(p(d, bord) for d in F))+q
    if det:
        q += tr('M0 -148V-76M-14 -98H14', det, .9)+''.join(tr(f'M{s_*17} -132Q{s_*19.6} -112 {s_*18.4} -92', det, 1)+tr(f'M{s_*19} -88L{s_*10.6} -90', det, .9)+tr(f'M{s_*9} -82L{s_*8.6} -14', det, .8) for s_ in (-1, 1))
        q += p(poly(lissage([(-10.6, -146.4, 1), (-8.4, -153.6, 1), (0, -151.4), (8.4, -153.6, 1), (10.6, -146.4, 1), (0, -142.8)], 6)), det)+tr('M-10.4 -163.4Q0 -161 10.8 -163.4' if casq else 'M-5 -152V-158M5 -152V-158', det, 1)
    return q if e == 1 else g(f'scale({e})', q)


def femme(c, bord=None, det=None, e=.92, cot=1, w=1.5, bonnet=None):
    F = [poly(lissage(sym([(0, -146), (7, -145), (17, -139), (23, -126), (25, -108), (21, -92), (15.6, -88), (18, -70), (25, -6, 1), (0, -3)]), 7))]
    T_ = poly(lissage(sym([(0, -172), (7.6, -170), (10.6, -162), (10, -153), (13, -145), (9, -140, 1), (0, -137)]), 6)); q = p(F[0], c)+p(T_, bonnet or c)
    if bord: q = g(f'translate({cot*w} {-w*.35})', p(F[0], bord)+p(T_, bord))+q
    if det: q += tr('M-20 -124Q0 -84 20 -124M0 -106L0 -92', det, 1.2)+''.join(tr(f'M{x*.6} -84L{x} -8', det, .9) for x in (-17, -6, 7, 18))
    return g(f'scale({e})', q)


def enfant(c, bord=None, e=.62, cot=1):
    q = ''.join(p(poly(lissage([(s_*x, y, *z) for x, y, *z in PIED], 5)), c)+p(poly([(s_*2, -60), (s_*16, -60), (s_*12, -8), (s_*4, -8)]), c) for s_ in (-1, 1))+p(poly(lissage(sym([(0, -136), (8, -135), (20, -126), (25, -100), (22, -80), (19, -76), (21, -52, 1), (0, -50)]), 7)), c)+L(sym([(0, -176), (9, -173), (13, -162), (12, -150), (8, -142), (7, -132, 1)]), c, 6)
    return g(f'scale({e})', (g(f'translate({2*cot} -.6)', q.replace(c, bord)) if bord else '')+q)


def quelquun(i, c, bord=None, det=None, cot=1, w=1.5):
    k = i % 8; t = 1+.05*S(i*2.7)
    return femme(c, bord, det, .92*t, cot, w) if k in (2, 6) else enfant(c, bord, .70, cot) if k == 5 else homme(c, bord, 0, k in (0, 1, 4), det, t, cot, w)


def ombre_sol(cam, X, Z, k, c, op=1, baionnette=False, sens=-1, casq=True):
    """L'ombre vraie d'un homme au sol : chaque point, à sa hauteur, tombe à k fois cette hauteur."""
    q = ''; m = lambda P_: poly([cam(X+x/100, 0, max(.9, Z+sens*k*(-y)/100)) for x, y in P_])
    for s_ in (-1, 1): q += p(m(lissage([(s_*x, y, *z) for x, y, *z in JAMBE], 6)), c)+p(m(lissage([(s_*x, y, *z) for x, y, *z in PIED], 5)), c)
    q += p(m(lissage(VESTE, 8)), c)+p(m(lissage(TETE_, 6)), c)
    if baionnette: q += p(m([(17, -96), (20, -96), (21, -196), (19, -236), (17.4, -196)]), c)+p(m(lissage([(-11, -160, 1), (-9.6, -178, 1), (9.6, -178, 1), (11, -160, 1)], 3)), c)
    elif casq: q += p(m(lissage(CASQ, 7)), c)
    return g('translate(0 0)', q, op)


# ------------------------------------------------------------ la fosse, en mètres : le sol à 0, le pied du puits au milieu
def fosse(c, vit=None, nei=None, c2=None, fum=None, s=7):
    c2 = c2 or c; q = ''
    for x, h, r in ((-27, 42, 1.5), (-20, 36, 1.4), (31, 33, 1.3)):
        if fum: q += p(poly(lissage([(x-r*.6, -h, 1), (x-r, -h-3), (x+2, -h-7), (x+9, -h-10), (x+30, -h-11.4), (x+74, -h-9.6, 1), (x+40, -h-8.4), (x+14, -h-6.6), (x+5, -h-3), (x+r*.6, -h, 1)], 8)), fum)
        q += p(f'M{x-r} 0L{x-r*.66} {-h}H{x+r*.66}L{x+r} 0Z', c)+p(f'M{x-r*.95} {-h-.3}H{x+r*.95}V{-h+.9}H{x-r*.95}Z', c)
    T_ = [(-44, 7.5, 15), (-30, 10, 20), (-11, 13.5, 22), (11, 9.5, 17), (28, 7, 16)]
    for a, b in (((-3.4, 0), (-2, -27)), ((3.4, 0), (2, -27)), ((15, 0), (2.4, -25.6)), ((11, 0), (2.2, -22))): q += fil([a, b], c, .62)
    for i in range(7): y0, y1 = -12-i*2.1, -14.1-i*2.1; w = lambda y: 3.4+1.4*y/27; q += fil([(-w(y0), y0), (w(y1), y1)], c, .26)+fil([(w(y0), y0), (-w(y1), y1)], c, .26)+fil([(-w(y1), y1), (w(y1), y1)], c, .32)
    for i in range(1, 9): f = i/9; q += fil([(mix(15, 2.4, f), -25.6*f), (mix(11, 2.2, f), -22*f)], c, .26)
    for x in (-1.5, 1.5): q += p(rond(x, -28.6, 2.5), 'none', c, .5)+''.join(fil([(x, -28.6), (x+2.5*C(a*math.pi/4), -28.6+2.5*S(a*math.pi/4))], c, .2) for a in range(8))
    q += p('M-4.6 -27.4H4.6V-26.4H-4.6Z', c)+p('M-4.8 -31.8L0 -34.4L4.8 -31.8V-31.2H-4.8Z', c)+fil([(-4.2, -31.4), (-4.2, -27)], c, .3)+fil([(4.2, -31.4), (4.2, -27)], c, .3)
    for i, (a, h, l) in enumerate(T_):
        q += p(f'M{a} 0V{-h}L{a+l/2} {-h-3.2}L{a+l} {-h}V0Z', c2 if i % 2 else c)
        if nei: q += fil([(a-.5, -h), (a+l/2, -h-3.4), (a+l+.5, -h)], nei, .7)
    if vit:
        r = random.Random(s)
        for a, h, l in T_:
            for j in range(int((h-2)//3.4)):
                for i in range(int((l-1.6)//2)):
                    if r.random() < .62: q += p(f'M{a+1.2+i*2:.1f} {-h+1.6+j*3.4:.1f}h1v1.9h-1Z', vit)
        q += p('M-1.8 0V-3.4Q0 -4.8 1.8 -3.4V0Z', vit)
    return q
def terril(x, l, h, c, c2, seed=1):
    r = random.Random(seed); G = [(x-l*(1-i/14)+r.uniform(-.6, .6), -h*(i/14)**1.1) for i in range(15)]; D = [(x+l*1.05*i/14+r.uniform(-.6, .6), -h*(1-i/14)**1.06) for i in range(15)]
    return p(poly(G+D), c)+p(poly([(x, -h)]+[(x+l*.34*i/8+r.uniform(-1.2, 1.2), -h*(1-i/8)) for i in range(1, 9)]+D[::-1]), c2)


def neige(n, seed, c, r1=4.5, y1=1360): r = random.Random(seed); return ''.join(el(round(r.uniform(0, 1080)), round(r.uniform(0, y1)), *(round(r.uniform(1.4, r1), 1),)*2, c) for _ in range(n))
def strates(y0, y1, n, c, seed, w=(3, 6)):
    r = random.Random(seed); return ''.join(tr(f'M{(x := r.uniform(-100, 1000)):.0f} {(y := r.uniform(y0, y1)):.0f}H{x+r.uniform(60, 260):.0f}', c, r.uniform(*w)) for _ in range(n))
def nuage(x, y, l, h, c): return L([(x, y, 1), (x+l*.3, y-h*.8), (x+l*.55, y-h), (x+l*.8, y-h*.45), (x+l, y-h*.1, 1), (x+l*.6, y+h*.12)], c)
plein = lambda c: p('M-20 -20H1100V1380H-20Z', c)
def lampe(c, feu, clair):                                    # une lampe de mineur, 26 cm, accrochée par le haut ; origine : le crochet
    return tr('M-3.4 6Q-4 1 0 .4Q4 1 3.4 6', c, .9)+p('M-4.6 9L-3.4 5.6H3.4L4.6 9Z', c)+p('M-4 9H4V20H-4Z', feu)+p(poly(lissage([(0, 11), (1.9, 15.6), (1.3, 18.6), (-1.3, 18.6), (-1.9, 15.6)], 4)), clair)+tr('M-4 9V20M4 9V20', c, .8)+p('M-5 20H5V26H-5Z', c)


# ------------------------------------------------------------ 01 : la route de la mine
def s01(K=A):
    n, l, b = K['n'], K['l'], K['b']; c = Cam(.95, 800, 1500); s = plein(n[2])+p('M-20 250Q500 190 1100 300V820H-20Z', n[3])+strates(20, 420, 26, n[3], 4)
    x0, m = 540, c.m(128)
    for r, co in ((57, n[4]), (43, n[5]), (30, n[6]), (19, l[4])): s += p(poly([(x0+r*m*1.02*C(a*math.pi/40), 806-r*m*.98*S(a*math.pi/40)) for a in range(41)]), co)
    s += nuage(-60, 380, 420, 20, n[4])+nuage(760, 300, 420, 22, n[4])
    s += g(f'translate({x0} 806) scale({m:.3f})', terril(-52, 30, 24, n[4], n[3], 3)+terril(56, 24, 17, n[4], n[3], 5)+fosse(n[4], l[3], n[7], teinte(n[4], n[3], .5), n[3]))
    s += p('M-20 800H1100V1380H-20Z', n[6])+p('M-20 800H1100V822H-20Z', n[5])
    r = random.Random(2)
    for _ in range(70): Z = 1/r.uniform(.012, .30); X = r.choice((-1, 1))*r.uniform(2.6, 3+Z*.5); x, y = c(X, 0, Z); s += tr(f'M{x:.0f} {y:.0f}h{.9*c.m(Z):.0f}', n[7], max(1.5, 7/Z*2))
    R = lambda a, b_, co: c.q([(a, 0, 128), (b_, 0, 128), (b_, 0, 1.8), (a, 0, 1.8)], co)
    s += R(-1.9, 1.9, n[5])+R(-1.5, 1.5, n[7])+R(-.95, -.7, n[6])+R(.7, .95, n[6])
    for z in (9, 13, 18, 25, 35, 50, 72, 100)[::-1]:
        for sg in (-1, 1): s += c.q([(sg*3.3-.1, 0, z), (sg*3.3+.1, 0, z), (sg*3.3+.07, 6.5, z), (sg*3.3-.07, 6.5, z)], n[0])+c.q([(sg*3.3-.7, 6, z), (sg*3.3+.7, 6, z), (sg*3.3+.7, 5.85, z), (sg*3.3-.7, 5.85, z)], n[0])+''.join(c.l([(sg*3.3+d, 6.05, z), (sg*3.3+d, 5.6, z*1.17), (sg*3.3+d, 6.05, z*1.39)], n[0], max(1, 12/z)) for d in (-.6, .6))
    return s+ombre_sol(c, 0, 8.2, 4.3, n[1])+c.pose(0, 8.2, homme(n[0], l[4], .5, det=n[2]))+neige(60, 8, b)


# ------------------------------------------------------------ 02 : la lampisterie
def s02(K=A):
    """Là où chaque mineur prend sa lampe. Six cents lampes : s'il en manque une le soir, un homme est resté au fond."""
    n, l, b = K['n'], K['l'], K['b']; c = Cam(1.45, 690, 980); W_, H_ = 2.1, 4.3; s = plein(n[0]); Zs = [22-i*.62 for i in range(32)]
    s += c.q([(-W_, 0, 22), (W_, 0, 22), (W_, 0, 1.4), (-W_, 0, 1.4)], n[3])+c.q([(-1, 0, 22), (1, 0, 22), (1, 0, 1.4), (-1, 0, 1.4)], n[4])+c.q([(-.42, 0, 22), (.42, 0, 22), (.42, 0, 1.4), (-.42, 0, 1.4)], l[2])
    for z in (1.6, 2, 2.5, 3.1, 3.9, 4.9, 6.2, 8, 10.4, 14, 18): s += c.l([(-W_, 0, z), (W_, 0, z)], n[1], max(1.4, 14/z))
    s += c.q([(-W_, H_, 22), (W_, H_, 22), (W_, H_, 1.4), (-W_, H_, 1.4)], n[1])
    for z in Zs[::3]: s += c.q([(-W_, H_, z), (W_, H_, z), (W_, H_-.22, z), (-W_, H_-.22, z)], n[2])
    s += c.q([(-W_, 0, 22), (W_, 0, 22), (W_, H_, 22), (-W_, H_, 22)], n[2])
    a = [c(.72*C(t), 2.1+.72*S(t), 22) for t in [i*math.pi/20 for i in range(21)]]; s += p(poly(a+[c(-.72, 0, 22), c(.72, 0, 22)]), b)
    for sg in (-1, 1):                                       # les murs, les rayons, les lampes
        s += c.q([(sg*W_, 0, 22), (sg*W_, 0, 1.4), (sg*W_, H_, 1.4), (sg*W_, H_, 22)], n[1])
        for j, y in enumerate((.72, 1.28, 1.84, 2.40, 2.96, 3.52)):
            s += c.q([(sg*W_, y-.46, 22), (sg*W_, y-.46, 1.4), (sg*W_, y+.0, 1.4), (sg*W_, y+.0, 22)], n[2] if j % 2 else n[1])
        for i, z in enumerate(Zs):
            f = (22-z)/20; r = random.Random(i*7+sg)
            if i % 4 == 0: s += c.q([(sg*W_, 0, z), (sg*W_, 0, z-.14), (sg*W_, H_, z-.14), (sg*W_, H_, z)], n[3])
            for y in (.72, 1.28, 1.84, 2.40, 2.96, 3.52):
                if z < 2.2 or r.random() < .07: continue
                x, yy = c(sg*(W_-.13), y+.02, z); e = c.m(z)/100; s += el(round(x, 1), round(yy+15*e, 1), round(10.5*e, 1), round(13*e, 1), l[1], op=.55)+g(f'translate({x:.1f} {yy:.1f}) scale({e:.3f})', lampe(n[0], l[3], b))
        for y in (.72, 1.28, 1.84, 2.40, 2.96, 3.52): s += c.q([(sg*(W_-.16), y+.05, 22), (sg*(W_-.16), y+.05, 1.4), (sg*(W_-.16), y+.01, 1.4), (sg*(W_-.16), y+.01, 22)], n[4])
    return s+ombre_sol(c, 0, 5.6, 2.75, n[0], .9)+c.pose(0, 5.6, homme(n[0], l[3], det=n[2]))


# ------------------------------------------------------------ 03 : la galerie
def s03(K=A):
    n, l, b = K['n'], K['l'], K['b']; c = Cam(1.12, 640, 1000); s = plein(n[0]); r = random.Random(5); ZL = 4.7
    s += p(poly([c(-.9, 0, 30), c(.9, 0, 30), c(.8, 1.9, 30), c(-.8, 1.9, 30)]), n[0]); Z = [26, 20.5, 16.4, 13.2, 10.6, 8.6, 7, 5.7, 4.6, 3.7, 2.95, 2.3, 1.75]
    lum = lambda z: max(0, 1-abs(z-6.6)/7.5) if z > 4 else max(0, .42-(4-z)*.2)
    for i, z in enumerate(Z[:-1]):
        z2 = Z[i+1]; k = lum((z+z2)/2); wall = teinte(n[1], l[1], k); haut = teinte(n[0], l[0], k); sol = teinte(n[2], l[2], k)
        for sg in (-1, 1): s += c.q([(sg*1.28, 0, z), (sg*1.28, 0, z2), (sg*1.06, 2.02, z2), (sg*1.06, 2.02, z)], wall)
        s += c.q([(-1.06, 2.02, z), (1.06, 2.02, z), (1.06, 2.02, z2), (-1.06, 2.02, z2)], haut)+c.q([(-1.28, 0, z), (1.28, 0, z), (1.28, 0, z2), (-1.28, 0, z2)], sol)
        for sg in (-1, 1):                                   # la veine : des lits de charbon
            for _ in range(7): y = r.uniform(.1, 1.9); a = r.uniform(0, .5); X = sg*(1.28-.22*y/2.02); zz = mix(z, z2, a), mix(z, z2, a+r.uniform(.3, .5)); s += c.l([(X, y, zz[0]), (X, y+r.uniform(-.04, .04), zz[1])], teinte(n[2], l[2], k*.8), max(1.2, 9/z2))
    for z in [26-.55*i for i in range(45)]: s += c.q([(-.58, 0, z), (.58, 0, z), (.58, 0, z-.16), (-.58, 0, z-.16)], n[1]) if z > 1.3 else ''
    for sg in (-1, 1): s += c.q([(sg*.30-.025, .03, 30), (sg*.30+.025, .03, 30), (sg*.30+.025, .03, 1.2), (sg*.30-.025, .03, 1.2)], teinte(n[5], l[3], .5))
    def cadre(z):
        k = lum(z); co = teinte(n[0], n[1], .6); li = teinte(n[3], l[3], k); q = ''
        for sg in (-1, 1): q += c.q([(sg*1.24, 0, z), (sg*1.04, 0, z), (sg*.88, 1.84, z), (sg*1.06, 1.84, z)], co)+c.l([(sg*1.04, 0, z), (sg*.88, 1.84, z)], li, max(1.2, 13/z))+c.l([(sg*1.13, .1, z), (sg*.97, 1.7, z)], n[2], max(1, 6/z))
        return q+c.q([(-1.22, 2.05, z), (1.22, 2.07, z), (1.18, 1.83, z), (-1.18, 1.82, z)], co)+c.l([(-.88, 1.82, z), (.88, 1.83, z)], li, max(1.2, 13/z))
    for z in Z[:7]: s += cadre(z)
    for X, z in ((.62, 13.2), (-.60, 8.6)): x, y = c(X, 1.78, z); e = c.m(z)/100; s += el(round(x), round(y+15*e), round(34*e), round(36*e), l[2], op=.35)+g(f'translate({x:.0f} {y:.0f}) scale({e:.2f})', lampe(n[0], l[3], b))
    # la berline, 1,05 m de haut, et Catherine, 1,50 m, pliée, les deux mains dessus
    s += c.q([(-.52, .12, 5.3), (.52, .12, 5.3), (.52, .0, 4.9), (-.52, 0, 4.9)], n[0])
    x, y = c(0, 0, 5.2); e = c.m(5.2)/100
    s += g(f'translate({x:.0f} {y:.0f}) scale({e:.3f})', L([(-50, -98, 1), (-40, -112), (-22, -109), (-8, -121), (10, -112), (24, -118), (40, -108), (52, -98, 1)], n[1])+p('M-53 -100H53L44 -20H-44Z', n[2])+p('M-53 -100H53V-93H-53Z', l[2])+tr('M-50 -72H50M-47 -46H47', n[0], 1.6)+tr('M-27 -93L-23 -20M27 -93L23 -20', n[0], 2.4)+''.join(p(rond(a, -12, 12), n[0])+p(rond(a, -12, 4), n[3]) for a in (-31, 31)))
    Cq = ''
    for sg, u in ((-1, 0), (1, 9)): Cq += L([(sg*1, -70, 1), (sg*17, -70, 1), (sg*15, -40), (sg*12.6, -7-u, 1), (sg*4.4, -7-u, 1), (sg*3.4, -40)], n[0], 6)+L([(sg*3, -9-u, 1), (sg*13, -9-u, 1), (sg*13.6, -2-u*.5), (sg*12, 0-u*.3), (sg*4, 0-u*.3)], n[0], 5)
    Cq += ''.join(L([(sg*14, -92), (sg*27, -90), (sg*37, -94), (sg*41, -100, 1), (sg*37, -105, 1), (sg*27, -101), (sg*16, -103)], n[0], 6) for sg in (-1, 1))+L(sym([(0, -108), (13, -107), (20, -99), (20, -86), (19, -76), (21, -60, 1), (0, -57)]), n[0], 7)
    Ct = L(sym([(0, -121), (7.4, -119), (9.8, -111), (8.4, -104), (6, -101, 1)]), b, 6)+tr('M-8 -105.5Q0 -102 8 -105.5', n[6], .9)      # on voit le dos et le dessus du bonnet : elle est pliée en deux
    s += el(*c(0, 0, 4.25), 78, 13, n[0], op=.7)+c.pose(0, 4.35, g('translate(1.3 -.5)', Cq.replace(n[0], l[3]))+Cq+tr('M-13 -98Q0 -90 13 -98M-16 -74H16', n[2], 1.1)+Ct)
    for z in Z[7:]: s += cadre(z) if z < 4.3 else ''
    return s


# ------------------------------------------------------------ 04 : la forêt
def s04(K=A):
    """« Une nuit, dans la forêt, il lance à trois mille mineurs : »"""
    n, l, b = K['n'], K['l'], K['b']; c = Cam(2.7, 560, 1150); s = plein(n[3]); r = random.Random(11)
    for w, co in ((470, n[4]), (330, n[5]), (200, n[6]), (96, n[7])): s += p(poly(lissage([(540-w, 620, 1), (540-w*.94, 320), (540-w*.55, 60), (540, -60), (540+w*.55, 60), (540+w*.94, 320), (540+w, 620, 1)], 10)), co)
    def tronc(X, Z, R, co, li):
        x, y = c(X, 0, Z); m = c.m(Z); a = R*m; h = max(26*m, y+60); q = p(poly(lissage([(x-a*1.5, y+a*.3, 1), (x-a, y-a*2), (x-a*.8, y-h, 1), (x+a*.8, y-h, 1), (x+a, y-a*2), (x+a*1.5, y+a*.3, 1)], 5)), co)
        if li: sg = -1 if X > 0 else 1; q += tr(f'M{x+sg*a*.9:.1f} {y-a*2:.1f}L{x+sg*a*.74:.1f} {y-h:.1f}', li, max(1.2, a*.16))+''.join(tr(f'M{x+r.uniform(-.6, .5)*a:.1f} {(v := y-r.uniform(.1, 1)*min(h, 1200)):.0f}v{r.uniform(20, 70)*a/40:.0f}', li, max(1, a*.07), .5) for _ in range(6 if a > 14 else 0))
        rr = random.Random(int(X*100+Z))
        for _ in range(3 if a > 5 else 0):
            sg = rr.choice((-1, 1)); v = y-rr.uniform(5, 15)*m; u = rr.uniform(1.4, 3.2)*m; q += p(poly(lissage([(x, v+a*.5, 1), (x+sg*u*.5, v-u*.25), (x+sg*u, v-u*.62, 1), (x+sg*u*.5, v-u*.36), (x, v-a*.5, 1)], 5)), co)
        return q
    T_ = []
    for Z in (70, 62, 54, 47, 41): T_ += [(r.uniform(-.55, .55)*Z, Z+r.uniform(-3, 3), r.uniform(.22, .34)) for _ in range(13)]
    for Z in (34, 28, 23, 18, 14, 10.5, 7.6): T_ += [(sg*(5.3+.06*Z+r.uniform(0, 2)+j*2.5), Z+r.uniform(-1.5, 1.5), r.uniform(.24, .40)) for sg in (-1, 1) for j in range(4)]
    T_.sort(key=lambda t: -t[1]); ton = lambda Z: teinte(n[0], n[4], min(1, max(0, (Z-8)/58))**.8)
    for X, Z, R in T_:
        if Z > 38: s += tronc(X, Z, R, ton(Z), None)
    s += p(poly([c(-60, 0, 44), c(60, 0, 44), c(60, 0, 2), c(-60, 0, 2)]), n[2])+p(poly(lissage([(540-430, 760), (540-250, 640), (540, 622), (540+250, 640), (540+430, 760), (540+560, 1010), (540+300, 1180), (540, 1210), (540-300, 1180), (540-560, 1010)], 8)), n[4])+p(poly(lissage([(540-260, 800), (540, 730), (540+260, 800), (540+340, 960), (540, 1060), (540-340, 960)], 8)), n[6])
    F = [(X+r.uniform(-.24, .24), Z+r.uniform(-.25, .25), r.randrange(99)) for Z in [14.5+j*.95 for j in range(24)] for X in [x*.66 for x in range(-22, 23)] if abs(X) < 4.3+.24*(Z-10)]; objets = [(Z, 'p', X, i) for X, Z, i in F]+[(Z, 't', X, R) for X, Z, R in T_ if Z <= 38]
    for Z, k, X, i in sorted(objets, key=lambda o: -o[0]):
        if k == 't': s += tronc(X, Z, i, ton(Z), n[5] if Z > 12 else n[3]); continue
        co = teinte(n[2], n[4], min(1, (Z-14)/18)); s += c.pose(X, Z, quelquun(i, co, n[5] if Z > 20 else n[6], w=2.2, cot=0 if X == 0 else (1 if X < 0 else -1)))
        if i % 4 == 0: x, y = c(X+.3, .86, Z); e = c.m(Z)/100; s += el(round(x, 1), round(y, 1), round(13*e, 1), round(14*e, 1), l[2], op=.5)+el(round(x, 1), round(y, 1), round(5*e, 1), round(7*e, 1), l[4])
    x, y = c(0, 0, 8.4); m = c.m(8.4); s += el(x, y+4, 2.5*m, .2*m, n[1])+p(f'M{x-2.3*m} {y-.62*m}H{x+2.3*m}V{y}H{x-2.3*m}Z', n[0])+el(x-2.3*m, y-.31*m, .15*m, .31*m, n[0])+el(x+2.3*m, y-.31*m, .15*m, .31*m, n[3])+el(x+2.3*m, y-.31*m, .08*m, .18*m, n[5])+tr(f'M{x-2.25*m} {y-.61*m}H{x+2.2*m}', n[6], 5)+''.join(tr(f'M{x+a*m} {y-v*m}h{.5*m}', n[2], 4) for a, v in ((-1.9, .4), (-.8, .28), (.3, .44), (1.2, .2), (-1.3, .14)))
    return s+c.pose(0, 8.4, homme(n[0], b, det=n[2]), .62)


# ------------------------------------------------------------ 05 : le coron
def s05(K=A):
    n, l, b = K['n'], K['l'], K['b']; c = Cam(1.5, 760, 1050); s = plein(n[1])+p('M-20 300Q540 200 1100 330V780H-20Z', n[2])+p('M-20 520Q540 430 1100 540V780H-20Z', n[3])+strates(30, 430, 18, n[2], 3); r = random.Random(9); D = 4.2
    s += g(f'translate(540 766) scale({c.m(150):.3f})', terril(-36, 26, 22, n[2], n[1], 4)+fosse(n[1], l[3], n[5], n[1], n[2]))
    s += p('M-20 760H1100V1380H-20Z', n[5])+c.q([(-2.2, 0, 90), (2.2, 0, 90), (2.2, 0, 1.6), (-2.2, 0, 1.6)], n[6])+c.q([(-.9, 0, 90), (.9, 0, 90), (.9, 0, 1.6), (-.9, 0, 1.6)], n[7])
    for i in range(13, -1, -1):                              # quatorze maisons de chaque côté ; 5,4 m de façade, murs de 4,6 m, faîte à 7,4 m
        z1 = 3.1+i*5.4; z0 = z1+5.4; k = min(1, i/11); mur, toit, tr_ = teinte(n[0], n[3], k*.8), teinte(n[7], n[5], k), teinte(n[2], n[4], k)
        for sg in (-1, 1):
            allume = r.random() < .6; X = sg*D
            s += c.q([(X, 4.6, z0), (X, 4.6, z1), (X+sg*3, 7.4, z1), (X+sg*3, 7.4, z0)], toit)+c.q([(X, 0, z0), (X, 0, z1), (X, 4.6, z1), (X, 4.6, z0)], mur)
            s += c.q([(X+sg*2.4, 6.6, z1+1.1), (X+sg*2.4, 6.6, z1+.3), (X+sg*2.4, 8.5, z1+.3), (X+sg*2.4, 8.5, z1+1.1)], mur)+c.q([(X+sg*2.4, 8.5, z1+1.15), (X+sg*2.4, 8.5, z1+.25), (X+sg*2.4, 8.72, z1+.25), (X+sg*2.4, 8.72, z1+1.15)], toit)
            s += c.q([(X-sg*.18, 4.5, z0), (X-sg*.18, 4.5, z1), (X-sg*.18, 4.78, z1), (X-sg*.18, 4.78, z0)], teinte(n[7], n[6], k))
            for y in [a*.38 for a in range(1, 12)]: s += c.l([(X, y, z0), (X, y, z1)], tr_, .9, .5) if i < 4 else ''
            def baie(za, zb, ya, yb, co): return c.q([(X, ya, za), (X, ya, zb), (X, yb, zb), (X, yb, za)], co)
            s += baie(z1+4.6, z1+3.7, 0, 2.05, tr_)+baie(z1+2.7, z1+1.3, .95, 2.2, tr_)+baie(z1+2.6, z1+1.4, 1.02, 2.12, l[3] if allume else n[1])+c.l([(X, 1.02, z1+2), (X, 2.12, z1+2)], tr_, max(1.2, 22/z1))+c.l([(X, 1.57, z1+2.6), (X, 1.57, z1+1.4)], tr_, max(1.2, 16/z1))+baie(z1+3.4, z1+2.5, 3, 4, tr_)+baie(z1+3.3, z1+2.6, 3.06, 3.94, n[1])
            if allume: s += c.q([(X-sg*.1, 0, z1+2.7), (X-sg*.1, 0, z1+1.3), (X-sg*2.5, 0, z1+.5), (X-sg*2.5, 0, z1+2.9)], l[3], .55)
    for X, Z, q, k in ((0, 9.6, femme(n[0], n[7], n[2]), 1.5), (-.62, 9.3, enfant(n[0], n[7], .64), 1), (.56, 9.1, enfant(n[0], n[7], .54), .8)): s += c.q([(X-.16, 0, Z), (X+.16, 0, Z), (X+.2, 0, Z-2.1*k), (X-.2, 0, Z-2.1*k)], n[3], .8)+c.pose(X, Z, q)
    return s+neige(120, 6, n[7])


# ------------------------------------------------------------ 06 : la table
def s06(K=B):
    """« Pourtant, chez elle aussi, on a faim. » Sept bols, un seul quignon."""
    n, l, b = K['n'], K['l'], K['b']; s = plein(n[1])+''.join(p(f'M{x} -20H{x+46}V1000H{x}Z', n[2], op=.55) for x in range(-20, 1100, 92)); x0 = 540
    s += p('M90 250H330V560H90Z', n[0])+p('M104 264H316V546H104Z', n[4])+p('M104 440Q210 410 316 446V546H104Z', n[6])+g('translate(212 492) scale(1.9)', fosse(n[0], l[3], None, n[0]))+tr('M210 264V546M104 405H316', n[0], 9)
    s += p('M770 330H1020V344H770Z', n[0])+p('M770 470H1020V484H770Z', n[0])+''.join(p(f'M{x-20} 330V{330-h}Q{x} {320-h} {x+20} {330-h}V330Z', n[3]) for x, h in ((806, 52), (862, 30), (906, 62), (980, 40)))+''.join(el(x, 462, 30, 8, n[4]) for x in (812, 884))+p('M940 470V420H986V470Z', n[3])
    s += p(poly([(470, 300), (610, 300), (1010, 960), (70, 960)]), l[0], op=.75)+p(poly([(492, 300), (588, 300), (800, 960), (280, 960)]), l[1], op=.62)
    s += fil([(x0, -20), (x0, 190)], n[0], 6)+p(poly(lissage([(412, 300, 1), (440, 230), (506, 196), (574, 196), (640, 230), (668, 300, 1)], 8)), l[2])+p(poly(lissage([(412, 300, 1), (440, 230), (506, 196), (540, 196, 1), (500, 300, 1)], 8)), l[3])+el(x0, 300, 128, 20, b)+p('M524 150H556L552 200H528Z', l[4])
    k = 4.5                                                  # 450 pixels par mètre, pour tous
    def assis(x, q, y=0): return clip(f'M-50 -50H1130V985H-50Z', g(f'translate({x} {1400+y}) scale({k})', q))
    s += assis(540, enfant(n[0], l[3], .72, 1), -130)+assis(262, homme(n[0], l[3], det=n[2], casq=True), 10)+assis(822, femme(n[0], l[3], n[2], .92, -1), -10)+assis(408, enfant(n[0], l[3], .62), -186)+assis(676, enfant(n[0], l[3], .64, -1), -174)
    s += el(540, 1010, 640, 128, n[0])+el(540, 992, 640, 122, l[1])+el(540, 984, 520, 92, l[2])+el(540, 978, 330, 56, l[3])+p(poly([(540+640*C(a*math.pi/30), 992+122*S(a*math.pi/30)) for a in range(31)]+[(540+640*C(a*math.pi/30), 1040+126*S(a*math.pi/30)) for a in range(30, -1, -1)]), n[2])+p('M500 1150H580V1400H500Z', n[0])
    for x, y in ((250, 964), (404, 930), (540, 920), (678, 930), (826, 964), (330, 1046), (752, 1046)):      # des bols de 15 cm
        s += el(x+5, y+22, 36, 9, n[3], op=.8)+p(f'M{x-34} {y}Q{x-28} {y+26} {x-13} {y+28}H{x+13}Q{x+28} {y+26} {x+34} {y}Z', b)+p(f'M{x+4} {y}H{x+34}Q{x+28} {y+26} {x+13} {y+28}H{x+4}Z', l[4])+el(x, y, 34, 8.5, n[2])+el(x, y, 34, 8.5, 'none', b, 3)
    s += el(546, 1012, 34, 7, n[3], op=.7)+L([(512, 1010, 1), (514, 994), (532, 984), (556, 984), (574, 998), (576, 1010, 1)], n[4])+tr('M528 990L534 1002M546 987L552 1000', l[4], 3)
    for a in (118, 86): s += tr(f'M{540-a*1.5} 1400V{1290-a*.2:.0f}Q{540-a*1.4} {1190-a*.6:.0f} 540 {1186-a*.6:.0f}Q{540+a*1.4} {1190-a*.6:.0f} {540+a*1.5} {1290-a*.2:.0f}V1400', n[0], 22)+tr(f'M{540-a*1.5} 1400V{1290-a*.2:.0f}Q{540-a*1.4} {1184-a*.6:.0f} 540 {1180-a*.6:.0f}', l[1], 4)
    return s


# ------------------------------------------------------------ 07 : vu du ciel
def s07(K=B):
    """« Étienne devient leur chef. » 150 pixels par mètre, pour lui comme pour eux."""
    n, l, b = K['n'], K['l'], K['b']; s = plein(n[2]); r = random.Random(6); cx, cy = 540, 640; k = 150
    for R, co in ((900, n[3]), (690, n[4]), (520, n[5])): s += p(rond(cx, cy, R), co)
    s += p(rond(cx, cy, 332), l[3])+p(rond(cx, cy, 296), b)
    def tete(x, y, a, c1, c2, li, genre, e=1): # épaules 48 × 26 cm, casquette 25 cm
        q = L([(-37, -6), (-33, -18), (0, -21), (33, -18), (37, -6), (33, 14), (16, 19), (-16, 19), (-33, 14)], c1)+tr('M-32 15Q0 26 32 15', li, 4.5)+(L([(-17, 10, 1), (-18, 22), (0, 30), (18, 22), (17, 10, 1)], c2)+el(0, 1, 19, 19, c2)+p(rond(0, 0, 14), 'none', c1, 1.6)+el(0, 0, 2.6, 2.6, c1) if genre else el(0, 1, 16, 18, c2)+tr('M0 -14V16', c1, 1.6))
        return g(f'translate({x:.0f} {y:.0f}) rotate({a:.0f}) scale({e})', q)
    R = 384; j = 0
    while R < 1120:
        m = int(2*math.pi*R/88)
        for i in range(m):
            a = 2*math.pi*(i+.5*(j % 2))/m+r.uniform(-.02, .02); RR = R+r.uniform(-9, 9); x, y = cx+RR*C(a), cy+RR*S(a)
            if not (-60 < x < 1140 and -60 < y < 1420): continue
            u = min(1, (R-380)/560); s += tete(x, y, math.degrees(a)+90, teinte(n[3], n[0], u) if (i*7+j) % 3 else teinte(n[2], n[0], u), n[0], teinte(b, n[5], u**.7), (i*5+j*3) % 4, .78 if (i*11+j*5) % 13 == 0 else 1)
            if (i*5+j*7) % 9 == 0: lx, ly = x+46*C(a+1.9), y+46*S(a+1.9); s += el(round(lx), round(ly), 17, 17, l[2], op=.6)+el(round(lx), round(ly), 8, 8, l[4])
        R += 74; j += 1
    s += g(f'translate({cx} {cy}) rotate(-38) scale(1.5 -1.5)', homme('#e2b64a'))
    return s+tete(cx, cy, 180, n[0], n[1], l[2], 1)


# ------------------------------------------------------------ 08 : l'ombre des fusils
def s08(K=B):
    """« Un matin, les grévistes affrontent les soldats qui gardent la mine. » Des soldats, on ne voit que les ombres."""
    n, l, b = K['n'], K['l'], K['b']; c = Cam(2.5, 560, 1100); s = plein(l[3])+nuage(-80, 190, 560, 34, l[4])+nuage(600, 120, 560, 38, l[4])+nuage(280, 320, 400, 22, l[4])
    s += g(f'translate(540 566) scale({c.m(92):.3f})', terril(-56, 26, 22, l[2], n[5], 2)+terril(50, 30, 19, l[2], n[5], 4)+fosse(n[1], l[3], b, n[2], n[2]))
    s += p('M-20 560H1100V1380H-20Z', b)+p('M-20 560H1100V588H-20Z', l[4]); r = random.Random(4)
    for _ in range(60): Z = 1/r.uniform(.03, .36); X = r.uniform(-.5, .5)*Z*1.1; x, y = c(X, 0, Z); s += tr(f'M{x:.0f} {y:.0f}h{1.1*c.m(Z):.0f}', '#ead9a6', max(1.5, 16/Z))
    F = [(x*.62+r.uniform(-.2, .2), 15.5+j*1.0+.35*abs(x)*.25+r.uniform(-.2, .2), r.randrange(99)) for j in range(13) for x in range(-14-j//2, 15+j//2)]
    for X, Z, i in sorted(F, key=lambda o: -o[1]):
        s += c.pose(X, Z, quelquun(i, teinte(n[0], n[3], min(1, (Z-15)/16)), l[2] if Z > 17 else l[4], n[3] if Z < 17.5 else None, -1 if X > 0 else 1))
    for j, X in enumerate((-3.1, -2.0, -.95, .1, 1.2, 2.2, 3.3)): s += ombre_sol(c, X, 2.1+.5*S(j*2.2), 4.1+.25*S(j*1.7), n[1], 1, True, 1)
    return s


# ------------------------------------------------------------ 09 : Étienne
def s09(K=B):
    n, l, b = K['n'], K['l'], K['b']; c = Cam(1.58, 560, 1400); m = c.m(170); s = plein(l[2] if K is B else n[3])
    if K is B: s += p('M-20 -20H1100V150Q500 90 -20 210Z', n[5])+nuage(560, 250, 560, 30, l[3])+nuage(-90, 360, 430, 24, l[3])
    for r, co in ((66, l[3] if K is B else n[4]), (48, l[4] if K is B else n[5]), (32, b if K is B else n[6])): s += p(poly([(745+r*m*1.1*C(a*math.pi/40), 574-r*m*S(a*math.pi/40)) for a in range(41)]), co)
    s += g(f'translate(745 574) scale({m:.3f})', terril(-66, 30, 24, n[4] if K is B else n[2], n[3] if K is B else n[1], 3)+fosse(n[0], l[3], b, n[1], n[2]))
    s += p('M-20 570H1100V1380H-20Z', b if K is B else n[6])+p('M-20 570H1100V590H-20Z', l[4] if K is B else n[5]); q = random.Random(4); tn = l[4] if K is B else n[7]
    for i in range(16): z = 120-i*5; s += c.q([(-52+i*3.4, 0, z), (-48.4+i*3.4, 0, z), (-48.4+i*3.4, 3.6, z), (-50.2+i*3.4, 5.2, z), (-52+i*3.4, 3.6, z)], n[1])+c.l([(-52.2+i*3.4, 3.6, z), (-50.2+i*3.4, 5.3, z), (-48.2+i*3.4, 3.6, z)], b, 2.4)+(c.q([(-51+i*3.4, 1, z), (-50.2+i*3.4, 1, z), (-50.2+i*3.4, 2.2, z), (-51+i*3.4, 2.2, z)], l[3]) if i % 3 else '') if i < 12 else ''
    for _ in range(50): Z = 1/q.uniform(.02, .7); x, y = c(q.uniform(-.5, .5)*Z*1.2, 0, Z); s += tr(f'M{x:.0f} {y:.0f}h{min(200, .8*c.m(Z)):.0f}', tn, max(1.6, min(9, 18/Z)))
    s += c.q([(20, 0, 168), (23, 0, 168), (1.1, 0, 1.5), (-1.5, 0, 1.5)], n[5] if K is B else n[5])+c.q([(21, 0, 168), (22, 0, 168), (.4, 0, 1.5), (-.8, 0, 1.5)], n[3] if K is B else n[4])
    x, y = c(-.20, 0, 2.15); return s+g(f'translate({x:.0f} {y:.0f}) scale({c.m(2.15)/100:.3f})', homme(n[0], l[3] if K is B else l[4], 0, det=n[2], w=.9))+(neige(90, 5, n[7]) if K is A else '')


# ------------------------------------------------------------ 10 : germinal
def s10(K=B):
    """« Au printemps, Étienne s'en va. » Le blé sort des sillons."""
    n, l, b = K['n'], K['l'], K['b']; V = ['#1c3a22', '#2f5c2c', '#568a36', '#8fb648', '#c6d67a']; c = Cam(1.9, 590, 1150); s = plein('#f4e3ae')+p('M-20 -20H1100V210Q560 300 -20 170Z', l[4])+nuage(-60, 330, 520, 30, b)+nuage(560, 250, 600, 40, b)+nuage(300, 450, 380, 20, b)
    s += g(f'translate(250 596) scale({c.m(210):.3f})', terril(-60, 34, 24, l[2], n[5], 2)+fosse(n[3], None, None, n[4], l[2]))+p('M420 592Q700 560 1100 580V620H420Z', V[3])+p('M-20 590H1100V1380H-20Z', n[3])
    for j in range(-46, 47):                                 # les sillons, tous les 70 cm
        X = j*.70+.35
        if abs(X) > 1.2: s += c.q([(X-.16, 0, 150), (X+.16, 0, 150), (X+.16, 0, 1.5), (X-.16, 0, 1.5)], V[1] if j % 2 else V[0])
    for z in [44, 38, 33, 29, 25.5, 22.4, 19.6, 17.2, 15, 13.2, 11.6, 10.2, 9, 7.9, 7, 6.2, 5.5, 4.9, 4.35, 3.9, 3.5, 3.1, 2.8, 2.5]:
        for j in range(-46, 47):
            X = j*.70+.35; x, y = c(X, 0, z); u = .17*c.m(z)
            if abs(X) > 1.2 and -40 < x < 1120: k = (j*7+int(z*10)) % 3; s += p(poly([(x-u*.06, y), (x-u*.55, y-u*.8), (x, y-u*.35), (x+u*.05, y-u*1.15), (x+u*.14, y-u*.35), (x+u*.66, y-u*.7), (x+u*.1, y)]), (V[2], V[3], V[3])[k] if z > 6 else (V[2], V[3], V[4])[k])
    s += c.q([(-1.15, 0, 150), (1.15, 0, 150), (1.15, 0, 1.5), (-1.15, 0, 1.5)], l[4])+c.q([(-.7, 0, 150), (-.45, 0, 150), (-.45, 0, 1.5), (-.7, 0, 1.5)], '#e8c25e')+c.q([(.45, 0, 150), (.7, 0, 150), (.7, 0, 1.5), (.45, 0, 1.5)], '#e8c25e')
    for x, y, k in ((620, 330, 1), (690, 300, .7), (742, 352, .55), (560, 372, .5)): s += tr(f'M{x-22*k} {y-8*k}Q{x-9*k} {y-13*k} {x} {y}Q{x+9*k} {y-13*k} {x+22*k} {y-8*k}', n[1], 5*k)
    return s+ombre_sol(c, 0, 9.2, 3.6, n[4], .9)+c.pose(0, 9.2, homme(n[0], b, .5, det=n[2]))


I = {'01': ('A1 · La route', s01), '02': ('A2 · La lampisterie', s02), '03': ('A3 · La galerie', s03), '04': ('A4 · La forêt', s04), '05': ('A5 · Le coron', s05), '06': ('A6 · Étienne', lambda: s09(A)),
     '07': ('B1 · Étienne', s09), '08': ('B2 · La faim', s06), '09': ('B3 · Le chef', s07), '10': ("B4 · L'ombre des soldats", s08), '11': ('B5 · La lampisterie', lambda: s02(B)), '12': ('B6 · Germinal', s10)}
if __name__ == '__main__':
    O = Path('out/germinal-atelier-3'); O.mkdir(parents=True, exist_ok=True)
    for k in sys.argv[1:] or I: Image.fromarray(image(I[k][1]())).save(O/f'{k}.png')
    F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 23); w, h = 440, 554; im = Image.new('RGB', (6*(w+14)+14, 2*(h+54)+14), '#f4efe4'); d = ImageDraw.Draw(im)
    for i, k in enumerate(I):
        x, y = 14+i % 6*(w+14), 14+i//6*(h+54); d.text((x, y), I[k][0], '#241e21', font=F)
        if (O/f'{k}.png').exists(): im.paste(Image.open(O/f'{k}.png').resize((w, h), Image.LANCZOS), (x, y+36))
    im.save(O/'feuille.jpg', quality=93)
