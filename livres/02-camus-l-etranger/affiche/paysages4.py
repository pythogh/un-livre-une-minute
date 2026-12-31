"""Livre 2 · essai : 12 A animé (les vagues effacent le cœur) et un autre 16, vu du ciel.
PYTHONPATH=outils python3 …/paysages4.py vagues | images"""
import sys
from paysages3 import *
from pilotes import os2
from shapely.geometry import Polygon as Pg
from shapely.affinity import translate as TL
from shapely.ops import unary_union as UU
def dd(G_):
    G_ = [G_] if G_.geom_type == 'Polygon' else list(getattr(G_, 'geoms', []))
    return ''.join('M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in r.coords)+'Z' for a in G_ if a.geom_type == 'Polygon' for r in (a.exterior, *a.interiors))
OUT, OUTV = 'out/camus-paysages4', 'out/camus-vagues'
def marie(x, y, k, t=0, sens=1, dx=-1.0, dy=.95, om=JF):
    """Reconnaissable de loin : grand chapeau de paille, robe blanche large, taille marquée, un bras qui tient le bâton."""
    v = 5*S(1.9*t); w = 3*S(1.9*t+.8)
    def corps(c=None):
        q = lambda a: c or a
        s = p('M-13 -60L-16 0H-4L-1 -60ZM3 -60L6 0H18L15 -60Z', q(INK))
        s += p(poly(lissage([(-13, -150, 1), (13, -150, 1), (22, -112), (58+v, -44+w*.4, 1), (20+v*.5, -36), (-18+v*.3, -37), (-46+v*.6, -45, 1), (-20, -112)], 8)), q(CR))
        if not c: s += p(poly(lissage([(4, -148, 1), (13, -150, 1), (22, -112), (58+v, -44+w*.4, 1), (24+v*.5, -38, 1), (12, -100)], 8)), SAB)+tr('M-17 -118H20', BL, 9)
        s += p(poly(lissage([(-16, -150, 1), (-22, -196), (-10, -206), (10, -206), (20, -196), (15, -150, 1)], 8)), q(CR))+tr('M-16 -190Q-40 -168 -46 -132', q(INK), 9)+tr('M16 -190Q32 -160 24 -126', q(INK), 9)+tr('M-46 -170V-6', q(JF), 6)
        s += el(0, -226, 17, 20, q(INK))+p(poly(lissage([(8, -240), (24, -226), (30+w, -190), (20+w, -168), (10, -200)], 8)), q(INK))+el(2, -238, 46, 12, q(OR))+p('M-20 -240Q-18 -268 2 -268T24 -240Z', q(OR))+p('M-21 -240Q2 -232 25 -240V-248Q2 -240 -20 -248Z', q(BL)); return s
    return g(f'translate({x} {y}) scale({k})', g(f'matrix({sens} 0 {-dx} {-dy} 0 0)', corps(om))+g(f'scale({sens} 1)', corps()))


# ------------------------------------------------------------ 12, animé
B0, PEN = 112, .36
def bord(d, a, L, f): return [(x, B0+d+x*PEN+a*S(x/L+f)+a*.5*S(x/L*2.3+f*1.4)) for x in np.linspace(-20, 1100, 180)]
def eau(P, c): return p(poly(P+[(1100, -20), (-20, -20)]), c)
def lame(t, t0, haut):
    """Une vague : elle monte vite, ralentit, puis redescend doucement."""
    a, b = rampe(t0, t0+1.25, t), rampe(t0+1.35, t0+3.1, t); return haut*(1-(1-a)**1.6)*(1-b)
import marche as MA
FL = MA.Marche(14.0, .70, 158, 24); KM_, X0, SG = .165, 520, -1                       # la marche de l'épisode, en plus lent ; il flâne
def flane(t, vide=None):
    """Les mains dans les poches, le dos un peu rond, la tête penchée : rien ne le presse."""
    H, J_, a, b, l, k = FL.corps(t); o = 7*S(2*math.pi*t/1.4)
    return homme(t=t, vide=vide, allure=(H, J_, (20+o*.5, -384), (-24-o*.5, -388), -3.6, -5+k), main_av=False)
def p12(t):
    s = fond(JA); m = max(lame(t, .5, 150), lame(t, 2.7, 346)); vu = max([0]+[max(lame(q, .5, 150), lame(q, 2.7, 346)) for q in np.linspace(0, t, 40)])
    X, Y, K = 540, 612, 150; H = [(X+a*K, Y+b*K) for a, b in QC()]
    # lui sort du cœur, un pas après l'autre ; ses empreintes restent
    x_ = lambda q: X0+KM_*SG*(FL.bassin(q)-FL.bassin(0)); lx, ly = x_(t), 706
    # une empreinte par pas, là où le pied s'est vraiment posé, visible quand il l'a quittée
    pieds_ = lambda: ''.join(el(round(X0+KM_*SG*(FL.X[i]-FL.bassin(0)), 1), 708+(3 if i % 2 else -3), 6, 3, JF) for i in range(FL.n) if FL.T[i] > -.7 and FL.T[i]+1.25*FL.P < t)
    s += p(poly(H), 'none', OR, 17)+p(poly([(a, b-4) for a, b in H]), 'none', JF, 14)+pieds_()
    f = .3+.16*S(.9*t); o = lambda z: 1.6*S(1.1*t+z)
    # ce que l'eau a touché : du sable mouillé, lisse ; le cœur et les pas n'y sont plus
    s += eau(bord(164+vu, 20, 118, .3), JO)
    s += eau(bord(124+m, 20, 118, f), '#a9cdf2')+eau(bord(110+m, 20, 118, f), CR)+eau(bord(84+m*.94, 18, 112, f+.2), CI3)+eau(bord(38+m*.72, 20, 130, f+.9), CI2)
    # les rouleaux du large avancent sans fin, chacun naît fin et grossit
    s += eau(bord(-10+m*.45, 16, 124, f+1.9), CI1)+eau(bord(-90+m*.2+4*o(0), 20, 150, .8+.1*t), BL)+eau(bord(-250+4*o(2), 22, 170, 1.4+.08*t), '#1b5ca4')+eau(bord(-390+4*o(3), 22, 180, 2.4+.07*t), BF)
    for i in range(4):
        z = ((t/5.2+i/4) % 1); d = mix(-520, 20+m*.6, z); e = 17*S(math.pi*z)**.8
        if e > .5: A, B = bord(d, 18, 128+10*i, f+i*1.7), bord(d+e, 18, 128+10*i, f+i*1.7+.06); s += p(poly(A+B[::-1]), CR)
    s += g(f'translate(850 {96+3*S(1.3*t):.1f}) rotate({26+3*S(1.1*t):.2f}) scale(.8)', p('M-70 0Q-40 -26 20 -24Q60 -18 84 0Q60 18 20 24Q-40 26 -70 0Z', CR)+p('M-50 0Q-30 -14 16 -13Q44 -10 60 0Q44 10 16 13Q-30 14 -50 0Z', JF)+tr('M-6 -14V14M26 -12V12', CR, 6))
    return s+g(f'translate({lx:.2f} {ly}) scale({KM_})', g('matrix(1 0 1 -.95 0 0)', flane(t, JF))+flane(t))+marie(838, 892, .60, t)


# ------------------------------------------------------------ 16, vu du ciel
def couche(x, y, k, a=0):
    """Allongé sur le dos, les mains sous la nuque, un genou relevé (la posture du roman)."""
    F_ = [os2((-6, -20), 23, (92, -18), 20), os2((92, -18), 20, (150, -78), 16), os2((150, -78), 15, (182, -8), 11), os2((92, -14), 19, (176, -9), 14), os2((176, -9), 13, (246, -8), 10), os2((240, -8), 10, (252, -30), 8), os2((178, -8), 10, (204, -6), 8), os2((-20, -20), 9, (-34, -20), 9), os2((-8, -32), 9, (-44, -78), 7.5), os2((-44, -78), 7.5, (-78, -30), 7), Pg([(-54+20*C(q), -24+19*S(q)) for q in np.linspace(0, 6.28, 40)])]
    G_ = UU([q.buffer(0) for q in F_]); return g(f'translate({x} {y}) rotate({a}) scale({k})', el(90, 6, 176, 13, '#0f2f5c')+p(dd(G_), CR)+p(dd(G_.difference(TL(G_, 0, -9)).buffer(-.6)), SAB))
def bloc(x, y, r, h, seed, ap=.78):
    """Un rocher usé par la mer, vu de haut : contour irrégulier, dessus au soleil, flanc à l'ombre, deux fissures."""
    q = random.Random(seed); n = 9; A = [2*math.pi*i/n+q.uniform(-.22, .22) for i in range(n)]; T_ = Pg(lissage([(x+r*q.uniform(.80, 1.12)*C(a), y+r*ap*q.uniform(.80, 1.12)*S(a)) for a in A], 10)).buffer(0)
    B_ = UU([TL(T_.buffer(r*.10*u), h*.10*u, h*u) for u in np.linspace(0, 1, 16)]); D_ = B_.difference(T_); f = Pg([(x-.1*r, y-9*r), (x+9*r, y-9*r), (x+9*r, y+9*r), (x+.35*r, y+9*r)])
    H_ = TL(T_.buffer(-r*.17), -r*.06, -r*.07).intersection(T_); a = q.uniform(.2, .9)
    s = p(dd(D_), SAB)+p(dd(D_.intersection(f)), OMB_)+p(dd(T_), PAP)+p(dd(H_), CR)
    if r > 80:
        u, v = q.uniform(-.45, .3), q.uniform(-.5, -.3); z = [(x+r*u, y+r*v)]
        for _ in range(q.choice((2, 3))): z.append((z[-1][0]+r*q.uniform(-.16, .22), z[-1][1]+r*q.uniform(.14, .26)))
        s += fil(z, SAB, round(r*.035+1.5, 1))
    return s, T_
def p16():
    s = fond(JA); E = lambda d, a, L, f: [(x, 330+d-x*.30+a*S(x/L+f)+a*.5*S(x/L*2.3+f)) for x in np.linspace(-20, 1100, 180)]
    s += eau(E(196, 18, 118, .9), JO)+eau(E(152, 18, 118, .9), '#a9cdf2')+eau(E(138, 18, 118, .9), CR)+eau(E(112, 17, 112, 1.1), CI3)+eau(E(66, 18, 130, 1.8), CI2)+eau(E(20, 15, 120, 2.6), CR)+eau(E(4, 16, 122, 2.7), CI1)+eau(E(-70, 18, 150, .8), BL)+eau(E(-160, 15, 140, 3.), CR)+eau(E(-173, 16, 143, 3.1), '#1b5ca4')
    # les rochers, à droite ; leur ombre bleue tombe vers nous
    L = [(1010, 446, 150, 120, 4), (850, 520, 112, 96, 7), (1030, 640, 104, 74, 12), (728, 610, 58, 40, 3), (936, 676, 46, 30, 9), (690, 540, 26, 16, 5)]; K_ = [(bloc(*a), a) for a in L]
    omb = UU([TL(b[1], -d*.60, d*.92) for b, a in K_ for d in np.linspace(0, a[3]*2.9, 60)]).buffer(60).buffer(-90).buffer(30); s += p(dd(omb), '#1a4b8c')
    s += ''.join(b[0] for b, a in sorted(K_, key=lambda v: v[1][1]))
    s += couche(640, 806, .56, -5)
    s += ''.join(el(196-i*13+(5 if i % 2 else -5), 826+i*21, 5.4, 4, JF) for i in range(1, 26))
    return s+dessus(204, 818, .150, None, JF, .55, 1.25, sens=-1)
if __name__ == '__main__':
    if sys.argv[1:] == ['vagues']: rendre(p12, OUTV, 0, 6.0)
    else:
        D_ = [lambda: p12(0), lambda: p12(1.9), lambda: p12(4.4), p16]
        def dessine(k): return D_[int(round(k))]()
        rendre(dessine, OUT, 0, 0, instants=range(4))
