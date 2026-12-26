"""Germinal, troisième direction : la lampe. Un jaune de gilet, adouci, dans du noir charbon et du gris de neige.
   Essais 6, 8 et 13. python3 livres/12-zola-germinal/affiche/jaune.py [numéros] → out/germinal-jaune"""
import math, random, sys
from pathlib import Path
sys.path[:0] = [str(Path(__file__).resolve().parents[3]/'outils')]
from affiche import *
from shapely.geometry import Point, Polygon, LineString, box
from shapely.ops import unary_union
from shapely.affinity import translate, scale, rotate

# de la flamme au noir : dix tons, le jaune au milieu ; puis les gris de la neige
J = ['#f7f3d6', '#f0e9a4', '#e5dd55', '#cfc53b', '#a4a038', '#757538', '#4e5235', '#333b36', '#222a2c', '#151b1e', '#0c1012']
N = ['#e4e8e3', '#b9c4c4', '#8b9ba0', '#5f7179', '#3f5059', '#2a3840', '#1b262c', '#121a1f']
NUIT = '#0c1012'
def lum(k): k = max(0, min(len(J)-1.001, k)); return J[int(k+.5)]            # aplats francs : pas de mélange


# ------------------------------------------------------------ formes à la main
def K(n, s): return f'<!--{n}-->{s}<!--/{n}-->'                                 # un calque, repris par l'animation (bloc2.py) ; invisible dans l'image fixe
def S(pts, c, op=1, n=7): return p(poly(lissage(pts, n)), c, op=op)
def chem(P):
    """Un polygone shapely en tracé."""
    if P.is_empty: return ''
    G = getattr(P, 'geoms', [P]); d = ''
    for q in G:
        if q.geom_type != 'Polygon' or q.area < 3: continue
        for r in [q.exterior, *q.interiors]: d += poly(list(r.coords)[:-1])
    return d
def G_(P, c, op=1): d = chem(P); return p(d, c, op=op).replace('fill=', 'fill-rule="evenodd" fill=', 1) if d else ''
def os_(a, b, ra, rb): return unary_union([Point(a).buffer(ra), Point(b).buffer(rb)]).convex_hull
def membre(L): return unary_union([os_(a[:2], b[:2], a[2], b[2]) for a, b in zip(L, L[1:])])
def forme(pts, n=7): return Polygon(lissage(pts, n)).buffer(0)
def fondu(P, r): return P.buffer(r).buffer(-2*r).buffer(r)                       # les creux et les angles s'arrondissent
def place(P, x, y, e, sens=1): return translate(scale(P, e*sens, e, origin=(0, 0)), x, y)
def lisere(P, dx, dy, c, op=1):
    """Le côté pris par la lumière : la forme moins la même forme décalée."""
    return G_(P.difference(translate(P, -dx, -dy)), c, op)
def galet(x, y, a, b, r, k=.16, n=8): return [(x+a*math.cos(i/n*math.tau+.3)*r.uniform(1-k, 1+k), y+b*math.sin(i/n*math.tau+.3)*r.uniform(1-k, 1+k)) for i in range(n)]
def onde(x, y, a, b, graine, k=.035, n=22): r = random.Random(graine); return poly(lissage([(x+a*r.uniform(1-k, 1+k)*math.cos(i/n*math.tau), y+b*r.uniform(1-k, 1+k)*math.sin(i/n*math.tau)) for i in range(n)], 6))
def halo(x, y, R, tons, graine=1, ky=1.): return ''.join(p(onde(x, y, a, a*ky, graine+i), c) for i, (a, c) in enumerate(zip(R, tons)))
def trait(pts, a, b, c, op=1):
    """Un trait qui s'affine, de l'épaisseur a à b : branche, manche, fissure."""
    n = len(pts); G, D = [], []
    for i, (x, y) in enumerate(pts):
        u, v = pts[max(0, i-1)], pts[min(n-1, i+1)]; L = math.hypot(v[0]-u[0], v[1]-u[1]) or 1; w = (a+(b-a)*i/(n-1))/2; nx, ny = -(v[1]-u[1])/L*w, (v[0]-u[0])/L*w; G.append((x+nx, y+ny)); D.append((x-nx, y-ny))
    return p(poly(G+D[::-1]), c, op=op)
def courbe(P_, n=8):
    o = []
    for i in range(len(P_)-1):
        a, b, c, d = P_[max(0, i-1)], P_[i], P_[i+1], P_[min(len(P_)-1, i+2)]
        for j in range(n):
            t = j/n; o.append(tuple(.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(3*b[k]-a[k]-3*c[k]+d[k])*t**3) for k in (0, 1)))
    return o+[P_[-1]]
def poussiere(n, x0, y0, x1, y1, graine, c=J[1]): r = random.Random(graine); return ''.join(el(round(r.uniform(x0, x1)), round(r.uniform(y0, y1)), q := r.choice((2, 2.6, 3.4, 4.4)), q, c, op=.75) for _ in range(n))
def rayons(x, y, L, c=J[1], op=.09): return ''.join(p(poly([(x+a*.10, y), (x+b*.10, y), (x+b*1.0, 1420), (x+a*1.0, 1420)]), c, op=op) for a, b in L)


def pave(y0, y1, niveau, graine, vx=540, vy=430, h0=9, dens=2.1, joint=NUIT, k=.13, bord=None):
    """Un sol de pierres irrégulières, en perspective. niveau(x, y) → ton ; chaque pierre a son liseré clair."""
    r = random.Random(graine); s = ''; y = y0; i = 0
    while y < y1:
        h = h0*(y-vy)/(y0-vy); w = h*dens; x = -60-r.random()*w
        while x < 1140:
            l = w*r.uniform(.72, 1.3); cx, cy = x+l/2, y+h/2
            if bord is None or bord(cx, cy):
                t = niveau(cx, cy)+r.uniform(-.85, .85); P_ = lissage([(x+l*.07+r.uniform(-1, 1)*l*.03, y+h*.16), (x+l*.5, y+h*(.06+r.uniform(-k, k)*.4)), (x+l*.94, y+h*.18), (x+l*.97, y+h*.6), (x+l*.88, y+h*.92), (x+l*.45, y+h*(.95+r.uniform(-k, k)*.3)), (x+l*.05, y+h*.88), (x+l*.02, y+h*.5)], 4)
                s += p(poly(P_), lum(t))
                if h > 13 and t < 8.4: s += tr(f'M{x+l*.14:.1f} {y+h*.22:.1f}Q{x+l*.5:.1f} {y+h*.09:.1f} {x+l*.86:.1f} {y+h*.24:.1f}', lum(t-1.3), max(1.4, h*.05))
            x += l
        y += h; i += 1
    return p(f'M-20 {y0-2}H1100V1400H-20Z', joint)+s


def terre(y0, y1, niveau, graine, vx=540, vy=470, pas=.17, zmax=9., joint=NUIT):
    """Un sol de terre et de morceaux de charbon : des éclats de toutes tailles, posés à plat dans la perspective."""
    from scipy.spatial import Voronoi
    r = random.Random(graine); K = y0-vy; P_ = [(r.uniform(-7, 7)*1., r.uniform(0, 1)) for _ in range(0)]
    # u : en travers ; v : en profondeur (0 au premier plan)
    z = 1.; P_ = []
    Y = y1
    while Y > y0-4:
        k = (Y-vy)/(y1-vy); w = 118*k; x = -80+r.random()*w
        while x < 1160: P_.append((x+r.uniform(-.42, .42)*w, Y+r.uniform(-.42, .42)*w*.42)); x += w*r.uniform(.55, 1.45)
        Y -= w*.36
    V = Voronoi([(x, y*2.3) for x, y in P_]); o = ''
    for i, q in enumerate(V.point_region):
        R_ = V.regions[q]
        if -1 in R_ or not R_: continue
        C = [(V.vertices[j][0], V.vertices[j][1]/2.3) for j in R_]; cx, cy = P_[i]
        if cy < y0 or max(abs(a-cx) for a, _ in C) > 200: continue
        k = (cy-vy)/(y1-vy); C = [(cx+(a-cx)*.90, cy+(b-cy)*.86) for a, b in C]; t = niveau(cx, cy)+r.uniform(-1., 1.); L = lissage(C, 4); o += p(poly(L), lum(t))
        if k > .3 and t < 8.6: P1 = Polygon(L); o += (lisere(P1, 0, -5*k, lum(t-1.4)) if P1.is_valid else '')
    return p(f'M-20 {y0-2}H1100V1400H-20Z', joint)+clip(f'M-20 {y0-2}H1100V1400H-20Z', o)


def nuit(x=540, y=560, graine=2, op=.22, R=((690, 800), (560, 660), (450, 545))):
    """L'ombre gagne les bords, en trois découpes irrégulières : l'œil va au centre."""
    return ''.join(p('M-20 -20H1100V1400H-20Z'+onde(x, y, a, b, graine+i, .04), NUIT, op=op).replace('fill=', 'fill-rule="evenodd" fill=', 1) for i, (a, b) in enumerate(R))


# ------------------------------------------------------------ 6 · la galerie
FX, FY = 540, 470                                              # la lumière du fond
def cadre(s, graine):
    """Un cadre de bois à la profondeur s : deux troncs un peu tordus, une grosse poutre, leurs écorces."""
    r = random.Random(graine); sol, haut = FY+s*760, FY-s*500; w = s*520; e = s*84; c = lum(10.4-6.4*max(0, 1-s)**1.1-(1.3 if s < .42 else 0)); cl = lum(8.2-6.9*(1-s)); o = ''
    for sg in (-1, 1):
        x0, x1 = FX+sg*w*1.06, FX+sg*w*.93; m = sg*s*r.uniform(-16, 16)
        T_ = courbe([(x0, sol+s*24), (x0+m-sg*s*8, (sol*2+haut)/3), (x1+m, (sol+2*haut)/3), (x1, haut-s*8)], 8)
        o += trait(T_, e*1.12, e*.86, c)
        o += trait([(x-sg*e*.40, y) for x, y in T_], e*.16, e*.12, cl)                     # le côté de la lumière
        for i in range(7): k = r.randint(1, 15); q = T_[k:k+r.randint(5, 9)]; d = r.uniform(-.22, .36)*e*sg; o += trait([(x+d, y) for x, y in q], max(1.4, s*5), .8, lum(10-6*(1-s)-1)) if len(q) > 2 else ''
        for _ in range(2): k = r.randint(5, 18); x, y = T_[k]; o += el(round(x+sg*e*.1, 1), round(y, 1), round(e*.10, 1), round(e*.16, 1), cl)+el(round(x+sg*e*.12, 1), round(y, 1), round(e*.05, 1), round(e*.09, 1), c)   # nœuds du bois
    B = courbe([(FX-w*1.14, haut+s*r.uniform(-8, 14)), (FX-w*.4, haut+s*r.uniform(-16, 4)), (FX+w*.35, haut+s*r.uniform(-4, 18)), (FX+w*1.14, haut+s*r.uniform(-12, 10))], 9)
    o += trait(B, e*1.02, e*1.1, c)+trait([(x, y+e*.42) for x, y in B[3:-3]], e*.13, e*.15, cl)
    for i in range(6): k = r.randint(1, 18); q = B[k:k+8]; d = r.uniform(-.3, .25)*e; o += trait([(x, y+d) for x, y in q], max(1.4, s*5), .8, lum(10-6*(1-s)-1)) if len(q) > 2 else ''
    for sg in (-1, 1): x = FX+sg*w*.80; o += trait(courbe([(FX+sg*w*.93, haut+s*120), (x, haut+s*66), (FX+sg*w*.62, haut+s*26)], 5), e*.42, e*.36, c)      # les jambes de force
    return o
def roche(s0, s1, graine):
    """La paroi entre deux cadres : des blocs fendus, plus clairs vers le fond."""
    r = random.Random(graine); o = ''; w0, w1 = s0*560, s1*520
    for sg in (-1, 1):
        n = 9
        for i in range(n):
            for j in range(3):
                a, b = (i+r.uniform(-.1, .1))/n, (i+1+r.uniform(-.1, .1))/n; u, v = j/3, (j+1)/3
                def P(k, t): s = s0+(s1-s0)*t; return (FX+sg*(w0+(w1-w0)*t), FY-s*520+k*s*1300)
                q = [P(a, u), P(b, u), P(b+r.uniform(-.02, .02), v), P(a+r.uniform(-.02, .02), v)]; cx = sum(x for x, _ in q)/4; cy = sum(y for _, y in q)/4
                q = [(cx+(x-cx)*.95+r.uniform(-3, 3), cy+(y-cy)*.94+r.uniform(-3, 3)) for x, y in q]
                t = 9.9-7.6*(1-(s0+(s1-s0)*(v))) + r.uniform(-.7, .7); o += p(poly(lissage([(x, y) if r.random() < .5 else (x, y, 1) for x, y in q], 4)), lum(t))+trait(courbe([q[3], ((q[3][0]+q[2][0])/2+r.uniform(-3, 3), (q[3][1]+q[2][1])/2), q[2]], 3), max(1.5, s0*5), 1, lum(t-1.4))
    for i in range(11):                                                          # le toit
        a, b = i/11*2-1, (i+1)/11*2-1; q = [(FX+a*w0, FY-s0*516), (FX+b*w0, FY-s0*516), (FX+b*w1, FY-s1*505+r.uniform(-4, 4)), (FX+a*w1, FY-s1*505+r.uniform(-4, 4))]; o += p(poly(q), lum(10-7*(1-s0)+r.uniform(-.6, .6)))
    return o
def catherine6():
    """Catherine pousse, le corps en avant ; toute la silhouette, jusqu'aux pieds nus dans la poussière. Unité : 100 = debout."""
    hanche, ep = (0, -45), (27, -70)
    jambeA = membre([(1, -43, 7), (-13, -24, 4.7), (-31, -5, 2.9)]); piedA = forme([(-34, -8), (-35.5, -2), (-29, .6), (-19.5, .6), (-20.5, -2.6), (-28, -5)])
    jambeB = membre([(2, -43, 7.2), (18, -26, 5.0), (10, -4, 3.0)]); piedB = forme([(6.6, -6), (6, .2), (13, .8), (22.5, .8), (21.5, -2.4), (13.6, -5.4)])
    buste = forme([(-8, -45), (-6, -55), (5, -67), (18, -76.6), (26, -77), (30.6, -71), (27, -63), (15, -53), (8.6, -41), (3, -34), (-7, -36)])
    bras = membre([(25, -71, 4.6), (38, -61, 3.5), (55, -65.4, 2.5)]); main = Point(57, -65.6).buffer(2.7)
    bras2 = membre([(27, -72, 4.4), (41, -69, 3.6), (56, -73, 2.8)])
    cou = membre([(26, -74, 3.6), (32, -82, 3.4)])
    tete = forme([(29, -84), (28, -92), (33, -98), (40, -98), (44.6, -93), (45, -89.4), (47.4, -86.6), (45.2, -85.6), (45, -81.4), (41, -78.6), (34, -79.4)])
    bonnet = unary_union([forme([(43.8, -94, 1), (41, -100), (34, -102), (26, -98.6), (23, -92), (25, -86), (29.6, -81.4, 1), (33, -87), (37, -92)]), Point(22.6, -89.6).buffer(4.6), forme([(28, -82), (23, -79), (17, -80.6, 1), (22, -76), (29, -79.6)])])
    corps = fondu(unary_union([jambeA, jambeB, buste, bras, bras2, cou, tete, main, piedA, piedB, bonnet]), .55)
    return corps, bonnet
def berline(x0, x1, y, h):
    """Le wagonnet : des planches usées, des ferrures, un tas de gros morceaux, des roues à rayons."""
    r = random.Random(4); o = ''; L = x1-x0
    for i in range(30):                                                           # le charbon
        u = r.random(); X = x0+18+u*(L-36); Y = y-h+4-math.sin(math.pi*u)*r.uniform(4, 86); a = r.uniform(20, 40); q = galet(X, Y, a, a*.8, r, .2, 7); o += p(poly(lissage([(*z, 1) if r.random() < .45 else z for z in q], 4)), J[9] if i % 3 else J[8])+trait(courbe([q[4], q[5], q[6]], 4), 5, 1.5, lum(3.2+abs(X-FX)/110))
    o += p(poly([(x0-8, y-h), (x1+8, y-h+4), (x1-26, y-44), (x0+30, y-46)]), NUIT)
    for i in range(4): a = y-h+8+i*(h-56)/4; k = i*8.5; o += p(poly([(x0+k+r.uniform(-3, 3), a), (x1-k+r.uniform(-3, 3), a+r.uniform(-3, 3)), (x1-k-7, a+(h-56)/4-5), (x0+k+7, a+(h-56)/4-5)]), J[9])+trait(courbe([(x0+k+4, a+3), (x0+L*.4, a+4+r.uniform(-2, 2)), (x0+L*(.6+.1*r.random()), a+3)], 5), 4.5, 1, J[4 if i < 2 else 6])+''.join(trait([(b := x0+r.uniform(.1, .8)*L, a+r.uniform(12, 24)), (b+r.uniform(30, 70), a+r.uniform(12, 24))], 2.6, .8, J[8]) for _ in range(3))
    for u in (.14, .5, .86): X = x0+u*L; k = (.5-u)*34; o += trait([(X, y-h-2), (X+k, y-46)], 17, 14, NUIT)+trait([(X-6, y-h), (X+k-5, y-46)], 3.4, 2, J[5])+''.join(el(round(X+k*v), round(y-h+(h-46)*v), 3.4, 3.4, J[5]) for v in (.14, .5, .86))
    o += trait([(x0-12, y-h), (x1+12, y-h+3)], 13, 12, NUIT)+trait([(x0-10, y-h-5), (x1-60, y-h-3)], 4.5, 1.5, J[2])
    for u in (.24, .76): X = x0+u*L; Y = y-29; o += el(X, Y, 31, 31, NUIT)+el(X-1, Y-1, 27, 27, J[5])+el(X, Y, 24, 24, NUIT)+''.join(tr(f'M{X} {Y}L{X+25*math.cos(a+u):.0f} {Y+25*math.sin(a+u):.0f}', J[7], 4.4) for a in [i*math.tau/7 for i in range(7)])+el(X, Y, 7, 7, J[5])
    return o
def lampe(x, y, e, haute=True):
    """La lampe de mineur, avec sa propre lumière autour."""
    s = g('', halo(x, y+34*e, (150*e, 104*e, 62*e), (J[4], J[3], J[2]), int(x)), .22) if haute else ''
    s += tr(f'M{x-13*e} {y+4*e}Q{x} {y-34*e} {x+13*e} {y+4*e}', NUIT, 4*e)+p(poly([(x-15*e, y+16*e), (x-10*e, y), (x+10*e, y), (x+15*e, y+16*e)]), NUIT)
    return s+p(poly([(x-14*e, y+16*e), (x+14*e, y+16*e), (x+15*e, y+52*e), (x-15*e, y+52*e)]), J[2])+S([(x, y+20*e, 1), (x+7*e, y+36*e), (x+4*e, y+49*e), (x-4*e, y+49*e), (x-7*e, y+36*e)], J[0])+''.join(tr(f'M{x+a*e} {y+16*e}V{y+52*e}', NUIT, 3*e) for a in (-13, 13))+p(poly([(x-18*e, y+52*e), (x+18*e, y+52*e), (x+20*e, y+70*e), (x-20*e, y+70*e)]), NUIT)+tr(f'M{x-16*e} {y+57*e}H{x+4*e}', J[4], 3*e)
def p6():
    s = fond(NUIT); D = [1.12, .86, .66, .51, .395, .31]
    s += p('M150 100H930V900H150Z', J[4])+halo(FX, FY+30, (330, 268, 212, 160), (J[3], J[2], J[1], J[0]), 3, 1.06)
    for i in range(len(D)-2, -1, -1):
        s += roche(D[i], D[i+1], 11+i)
        if i == 3: s += terre(FY+D[4]*760*.99, 1420, lambda x, y: .9+(y-760)/105+max(0, abs(x-540)-(70+(y-760)*.30))/72, 5, vy=FY)+clip(f'M0 0H1080V{FY+D[4]*760*.99+2}H0Z', halo(FX, FY+30, (176, 140), (J[1], J[0]), 9, 1.2))
        s += cadre(D[i], 31+i) if i else ''
    y = 872
    s += rayons(FX, FY+70, [(-520, -330), (-190, -40), (110, 300), (430, 560)], op=.10)
    for q, e in ((y+5, 11), (y+34, 15)): s += trait([(-20, q), (1100, q+4)], e, e, NUIT)+trait([(-20, q-e*.4), (1100, q-e*.4+4)], 3.6, 3.6, J[3])
    C, B_ = catherine6(); X, e = 372, 4.35; C = place(C, X, y, e); B_ = place(B_, X, y, e)
    om = [(X-100, y+8), (X+92, y+8), (960, y+8), (1130, 1400), (610, 1400), (X+30, 1180), (X-190, 1400), (X-330, 1400)]
    s += p(poly(lissage([(X-140, y+8, 1), (X+70, y+8, 1), (X+20, 1130), (X-90, 1420, 1), (X-420, 1420, 1), (X-250, 1130)], 6)), NUIT, op=.62)+p(poly([(618, y+20), (926, y+20), (1240, 1420), (700, 1420)]), NUIT, op=.62)
    s += berline(612, 930, y+4, 268)+G_(C, NUIT)+lisere(C, 3.6, -3.4, J[1])+G_(B_, J[1])+lisere(B_, -8, 6, J[3])+trait(courbe([(X+44.5*e, y-95*e), (X+37*e, y-90*e), (X+30.5*e, y-81.6*e)], 6), 6, 5, J[4])
    s += lampe(806, y-300-52, .0001, False)
    # devant : un cadre noir, des outils, des morceaux tombés
    s += cadre(D[0], 77); r = random.Random(8)
    for a, b, q in [(60, 1290, 74), (165, 1335, 60), (-10, 1210, 66), (262, 1372, 48), (1020, 1300, 78), (930, 1350, 56), (1085, 1215, 62), (838, 1378, 44), (380, 1392, 34), (716, 1396, 32)]:
        P_ = galet(a, b, q, q*.74, r, .18, 8); s += p(poly(lissage([(*z, 1) if r.random() < .5 else z for z in P_], 4)), J[10])+trait(courbe([P_[4], P_[5], P_[6], P_[7]], 4), 7, 2, J[6])+trait(courbe([(a-q*.2, b-q*.5), (a, b-q*.1), (a+q*.3, b+q*.1)], 4), 3, 1, J[8])
    s += g('translate(112 1196) rotate(-17)', trait([(0, 60), (3, -120), (0, -250)], 15, 12, J[9])+trait([(-5, 40), (-2, -240)], 3.4, 2, J[5])+S([(-92, -218, 1), (-46, -252), (0, -262), (46, -252), (92, -212, 1), (44, -232), (0, -238), (-44, -232)], J[9])+trait(courbe([(-90, -220), (-46, -253), (0, -263), (46, -253), (90, -214)], 5), 3.4, 3, J[4]))
    s += lampe(938, 236, .95)+tr('M938 206V120', NUIT, 4)
    return s+poussiere(60, 240, 160, 860, 1180, 5)


# ------------------------------------------------------------ 8 · la maison
CX, CY = 540, 604                                              # la chandelle
def tete_(g_):
    T0 = [(0, -15), (7, -12.6), (9.6, -4), (7.6, 5), (0, 9), (-7.6, 5), (-9.6, -4), (-7, -12.6)]; P = forme(T0)
    if g_ == 'casquette': P = P.union(forme([(-11, -6), (-12.6, -13), (-4, -19), (6, -19), (13, -12.6), (11, -5.6), (0, -7.4)]))
    if g_ == 'chignon': P = P.union(Point(0, -17).buffer(5.6))
    if g_ == 'bonnet': P = P.union(forme([(0, -18.6), (9, -15), (12.4, -5), (11, 5, 1), (0, 9.6), (-11, 5, 1), (-12.4, -5), (-9, -15)]))
    if g_ == 'epis': P = P.union(forme([(-10.2, -2), (-11.4, -10), (-7, -16.4), (0, -17.8), (4.4, -20.6, 1), (5.6, -16.8), (10, -17, 1), (9.6, -12), (11, -5), (9.8, 0), (0, -6)]))
    if g_ == 'chauve': P = P.union(Point(-9.6, -2).buffer(2.6)).union(Point(9.6, -2).buffer(2.6))
    if g_ == 'nattes': P = P.union(forme([(0, -17.6), (8.6, -14), (11, -4), (8, 6), (0, 9), (-8, 6), (-11, -4), (-8.6, -14)]))
    return P
def assis(g_, l=1., tombe=0., coudes=0.):
    """Quelqu'un d'assis, vu de face ou de dos, jusqu'au bassin : épaules tombantes, taille, bras le long du corps ou coudes sur la table. Unité : tête de 25."""
    if coudes: B = [membre([(sg*13*l, 22, 5.2), (sg*(20+3*coudes)*l, 40, 4.6), (sg*14*l, 35-coudes*4, 3.6)]) for sg in (-1, 1)]
    else: B = [membre([(sg*13.6*l, 21.6, 5), (sg*19*l, 43, 4.5), (sg*13*l, 62, 3.6)]) for sg in (-1, 1)]
    return fondu(unary_union([translate(rotate(tete_(g_), tombe, origin=(0, 8)), tombe*.18, 0), membre([(0, 6, 4), (0, 16, 4.6)]), forme([(-4.6, 11), (-12*l, 15.4), (-17*l, 22), (-15*l, 40), (-13*l, 54), (-15.4*l, 72), (15.4*l, 72), (13*l, 54), (15*l, 40), (17*l, 22), (12*l, 15.4), (4.6, 11)]), *B]), .8)
def p8():
    r = random.Random(3); s = fond(NUIT)
    # le mur : un crépi, éclairé en ondes
    s += halo(CX, CY-40, (900, 640, 540, 440, 345, 255, 170), (J[9], J[8], J[7], J[6], J[5], J[4], J[3]), 5, .92)
    for _ in range(150):
        x, y = r.uniform(0, 1080), r.uniform(120, 800); d = math.hypot(x-CX, (y-CY+40)/.92); t = 2.6+d/92; l = r.uniform(12, 44); s += trait(courbe([(x, y), (x+l*.5, y+r.uniform(-5, 5)), (x+l, y+r.uniform(-4, 4))], 3), r.uniform(2, 5), 1, lum(t+r.choice((-.9, .9))))
    # les ombres de la famille, immenses, sur le mur
    for x, k, g_, t in ((150, 7.2, 'chauve', 6), (352, 6.0, 'casquette', 0), (706, 6.4, 'chignon', -5), (936, 7.0, 'epis', 4)): s += G_(place(assis(g_, 1.1, t), x, 300+(8 if k < 6.5 else -10), k), J[8], op=.62)
    # le plafond, bas, ses poutres
    s += p('M-20 -20H1100V96H-20Z', NUIT)
    for x in range(-40, 1150, 148): a = x+r.uniform(-8, 8); s += p(poly([(540+(a-540)*1.7, -20), (540+(a+66-540)*1.7, -20), (a+60, 104), (a, 100)]), J[9])+trait([(a+2, 101), (a+58, 105)], 6, 5, lum(4.4+abs(a-520)/130))
    s += trait([(-20, 104), (400, 110), (800, 104), (1100, 110)], 22, 22, J[10])+trait([(80, 116), (500, 121), (1000, 116)], 4, 4, J[6])
    # à gauche : la fenêtre, la neige, le chevalet de la mine au loin
    a, b, w, h = 64, 196, 202, 268
    s += p(poly([(a-20, b-18), (a+w+18, b-20), (a+w+20, b+h+16), (a-22, b+h+18)]), J[10])+p(f'M{a} {b}H{a+w}V{b+h}H{a}Z', N[4]); s += clip(f'M{a} {b}H{a+w}V{b+h}H{a}Z', S([(a-20, b+214, 1), (a+60, b+196), (a+130, b+206), (a+230, b+190, 1), (a+230, b+300, 1), (a-20, b+300, 1)], N[1])+p(f'M{a+112} {b+204}L{a+132} {b+118}H{a+148}L{a+168} {b+204}H{a+158}L{a+140} {b+128}L{a+122} {b+204}Z', N[7])+el(a+140, b+112, 26, 26, 'none', N[7], 6)+''.join(tr(f'M{a+140} {b+112}L{a+140+24*math.cos(i):.0f} {b+112+24*math.sin(i):.0f}', N[7], 3) for i in range(6))+p(f'M{a+28} {b+206}V{b+120}h14V{b+206}ZM{a+10} {b+206}v-34l22 -16l24 16v34Z', N[7])+''.join(el(round(r.uniform(a, a+w)), round(r.uniform(b, b+h)), q := r.choice((2.4, 3.2, 4.4)), q, N[0]) for _ in range(34)))
    s += trait([(a+w*.5, b-4), (a+w*.5+2, b+h+4)], 12, 12, J[10])+trait([(a-4, b+h*.52), (a+w+4, b+h*.52+3)], 11, 11, J[10])+trait([(a-30, b+h+20), (a+w+34, b+h+18)], 20, 20, J[10])+trait([(a+w*.4, b+h+11), (a+w+30, b+h+9)], 4, 4, J[4])+S([(a-6, b+h+10, 1), (a+30, b+h-8), (a+84, b+h+2), (a+96, b+h+10, 1)], N[0])
    # à droite : l'étagère et ses bols vides, la louche, le coucou
    s += trait([(812, 300), (1100, 306)], 16, 16, J[10])+trait([(812, 292), (1080, 298)], 3.6, 3.6, J[4])
    for x, k in ((846, 1), (912, .86), (972, 1.05), (1046, .9)): s += S([(x-26*k, 262, 1), (x+26*k, 262, 1), (x+18*k, 284), (x+9*k, 293), (x-9*k, 293), (x-18*k, 284)], J[9])+trait([(x-24*k, 262), (x+8*k, 262)], 4.4, 3, J[4])
    for x, k in ((850, 74), (906, 58), (962, 82), (1018, 64)): s += trait([(x, 308), (x+2, 308+k)], 5, 5, J[10])+S([(x-15, 308+k), (x, 302+k), (x+16, 308+k), (x+12, 326+k), (x-11, 326+k)], J[10])+trait([(x-13, 309+k), (x-10, 324+k)], 3.4, 2, J[4])
    # le sol : des carreaux usés, éclairés sous la table
    s += pave(842, 1400, lambda x, y: 3.6+abs(y-1060)/98+abs(x-540)/132, 9, h0=26, dens=1.75, vy=560)
    # le poêle, à droite, et la caisse à charbon
    s += p(poly(lissage([(880, 640, 1), (1100, 632, 1), (1100, 985, 1), (892, 990, 1), (884, 800)], 5)), J[10])+trait([(876, 636), (1100, 629)], 20, 20, J[9])+trait([(876, 628), (1040, 622)], 4.5, 3, J[3])+trait([(886, 660), (893, 960)], 5, 3, J[4])+p(poly(lissage([(930, 730), (1050, 726), (1056, 820), (934, 826)], 5)), J[8])+''.join(trait([(946+i*24, 742), (948+i*24, 812)], 9, 9, J[4 if i % 2 else 5]) for i in range(5))+trait([(990, 630), (988, 330)], 44, 42, J[10]) if 0 else ''
    # au mur : la veste et le chapeau de cuir ; un balai dans le coin
    s += trait([(930, 452), (1066, 456)], 12, 12, J[10])+trait([(930, 447), (1062, 451)], 3, 3, J[4])
    s += S([(974, 470, 1), (996, 462), (1022, 470, 1), (1040, 500), (1052, 590), (1036, 596), (1028, 540), (1034, 668, 1), (964, 664, 1), (968, 540), (958, 596), (942, 588), (954, 500)], J[10])+trait(courbe([(972, 472), (953, 502), (943, 586)], 5), 4, 3, J[4])+trait(courbe([(996, 470), (999, 560), (997, 660)], 4), 3, 2, J[6])
    s += trait([(74, 520), (112, 830)], 9, 9, J[10])+trait([(71, 522), (108, 826)], 2.6, 2.6, J[5])+S([(98, 800, 1), (128, 796, 1), (150, 892, 1), (92, 898, 1)], J[10])+''.join(trait([(103+i*7, 806), (99+i*12, 890)], 2.6, 2, J[5]) for i in range(4))
    # derrière la table : le grand-père, le père, la mère et le bébé, le fils
    Y = 640
    for x, k, g_, t, d in ((262, 3.7, 'chauve', 7, 6), (412, 4.05, 'casquette', 2, -6), (668, 3.85, 'chignon', -8, 2), (820, 3.6, 'epis', -4, 16)):
        P_ = place(assis(g_, 1.12, t, .4 if g_ != 'chignon' else 0), x, 468+d+(4.05-k)*30, k); c = 1 if x < CX else -1; s += G_(P_, J[9])+lisere(P_, 5.4*c, 3, J[1])
    bb = place(fondu(unary_union([Point(0, 0).buffer(11), membre([(4, 8, 11), (24, 24, 9)])]), 1), 636, 628, 2.05); s += S([(650, 636), (668, 630), (712, 652), (722, 676), (700, 690), (664, 672)], J[6])+trait(courbe([(662, 642), (690, 660), (706, 684)], 4), 4, 2, J[8])+trait(courbe([(652, 638), (668, 631), (712, 652)], 4), 4, 3, J[1])+el(644, 634, 19, 20, J[7])+trait(courbe([(628, 646), (625, 630), (634, 616), (648, 614)], 5), 5, 3, J[1])+trait(courbe([(722, 640), (700, 694), (650, 690)], 6), 20, 15, J[9])
    # la table, longue, épaisse, vue d'un peu haut
    s += p(poly([(150, 742), (930, 738), (1012, 850), (66, 856)]), J[4])
    s += halo(CX, 790, (330, 235, 140), (J[3], J[2], J[1]), 21, .13)
    for a_, b_ in ((262, 214), (380, 354), (498, 492), (612, 632), (724, 772), (832, 902)): s += trait(courbe([(a_, 741), ((a_+b_)/2+r.uniform(-3, 3), 796), (b_, 853)], 4), 2.6, 4, J[6])
    s += p(poly([(66, 856), (1012, 850), (1008, 884), (72, 890)]), J[9])+trait([(68, 857), (1010, 851)], 5, 5, J[2])
    # les bols, vides ; un seul petit pain
    for x, y, k in ((242, 772, .92), (384, 764, .9), (690, 763, .9), (836, 768, .92), (176, 818, 1.08), (330, 824, 1.1), (748, 822, 1.1), (900, 814, 1.08), (560, 836, 1.12)):
        t = 1 if abs(x-540) < 230 else 2; s += el(x+(x-CX)*.05, y+18*k, 46*k, 11*k, J[7], op=.7)+S([(x-38*k, y, 1), (x+38*k, y, 1), (x+26*k, y+20*k), (x+13*k, y+27*k), (x-13*k, y+27*k), (x-26*k, y+20*k)], J[8])+el(x, y, 38*k, 11*k, J[t])+el(x, y+2.4*k, 31*k, 7.6*k, J[7])
    s += el(466, 812, 46, 9, J[7], op=.7)+S([(428, 806), (434, 789), (456, 780), (482, 783), (502, 796), (500, 810), (466, 815)], J[4])+S([(432, 799), (440, 787), (458, 781), (482, 784), (498, 795), (466, 799)], J[1])+''.join(trait(courbe([(a_, 785), (a_+9, 790), (a_+10, 797)], 3), 4, 2, J[4]) for a_ in (448, 466, 484))
    # la chandelle
    s += halo(CX, CY-4, (74, 50), (J[1], J[0]), 8, 1.1)+S([(CX, CY-54, 1), (CX+13, CY-20), (CX+13, CY+4), (CX, CY+14), (CX-13, CY+4), (CX-12, CY-20)], '#fffef2')+trait([(CX, CY+16), (CX, CY+2)], 4, 3, J[8])
    s += p(poly(lissage([(CX-15, CY+18, 1), (CX+14, CY+16, 1), (CX+17, 780, 1), (CX-18, 780, 1)], 4)), J[0])+S([(CX-15, CY+18), (CX-20, CY+44), (CX-16, CY+74), (CX-11, CY+40)], J[1])+trait([(CX+11, CY+22), (CX+13, 778)], 6, 7, J[2])+el(CX, 784, 50, 11, J[9])+el(CX, 780, 44, 8, J[5])
    # les pieds de la table, puis le banc et les petits, de dos, en entier
    for x, q in ((112, -10), (962, 10)): s += trait([(x, 886), (x+q, 1130)], 34, 26, J[10])+trait([(x-q*1.1, 890), (x-q*.2, 1120)], 5, 3, J[5])
    s += p(poly([(180, 1194), (900, 1194), (1010, 1420), (60, 1420)]), NUIT, op=.38)
    for x, k, g_, l in ((306, 3.75, 'nattes', 1), (640, 3.35, 'epis', .98), (806, 4.2, 'bonnet', 1)):
        y0 = 1046-72*k; P_ = assis(g_, l, {'nattes': 4, 'epis': -5, 'bonnet': 0}[g_], .5 if g_ != 'bonnet' else .15); J_ = unary_union([membre([(sg*8, 74, 6), (sg*8.6, 92, 5), (sg*8.2, 108, 3.8)]).union(forme([(sg*8.2-5, 106), (sg*8.2-6.4, 113), (sg*8.2-5, 118), (sg*8.2+5, 118), (sg*8.2+6.4, 113), (sg*8.2+5, 106)])) for sg in (-1, 1)]); r_ = forme([(-17*l, 66), (-20*l, 84, 1), (20*l, 84, 1), (17*l, 66)]) if g_ != 'epis' else forme([(-16, 66), (-17, 80, 1), (17, 80, 1), (16, 66)])
        P_ = place(unary_union([P_, J_, r_]), x, y0, k); c = 1 if x < 500 else (-1 if x > 580 else 0); s += G_(P_, NUIT)+lisere(P_, 3.4*c, -4.6, J[2])
        if g_ == 'nattes': s += ''.join(S(galet(x+3+i*1.4, y0+30+i*15, 9.4-i*1.1, 9.6, r, .06), J[8])+tr(f'M{x-3+i*1.4} {y0+26+i*15}q8 5 11 -1', J[4], 2.4) for i in range(5))
        if g_ == 'bonnet': T_ = place(translate(tete_('bonnet').difference(box(-20, 5, 20, 30)), 0, 0), x, y0, k); s += G_(T_, J[1])+lisere(T_, 7, 5, J[3])+''.join(trait(courbe([(x+a_*k, y0-15*k), (x+a_*1.35*k, y0-5*k), (x+a_*.7*k, y0+4*k)], 4), 3, 2, J[4]) for a_ in (-5, 0, 5))+trait([(x-9*k, y0+5*k), (x+9*k, y0+5*k)], 7, 7, J[3])+S([(x, y0+6*k), (x-7*k, y0+9*k), (x-6*k, y0+15*k), (x, y0+8*k), (x+6*k, y0+15*k), (x+7*k, y0+9*k)], J[1])
    s += trait([(196, 1052), (886, 1048)], 30, 30, J[9])+trait([(200, 1039), (880, 1035)], 4.5, 4.5, J[5])
    for x, q in ((236, -12), (846, 12)): s += trait([(x, 1064), (x+q, 1226)], 26, 20, J[9])+trait([(x-9, 1066), (x+q-7, 1220)], 4, 2, J[5])
    return s+poussiere(34, 330, 340, 760, 760, 5)


# ------------------------------------------------------------ 13 · la forêt
LX, LY, LR = 540, 372, 148
def arbre(x, y, w, haut, c, cl, graine, sens, branches=6):
    """Un hêtre : le pied s'évase en racines, le tronc ondule, l'écorce marque, les branches s'affinent."""
    r = random.Random(graine); m = r.uniform(-1, 1)*w*.7; A = courbe([(x, y), (x+m*.3, y-(y-haut)*.3), (x+m, y-(y-haut)*.62), (x+m*.5, haut)], 9); o = ''
    for i in range(branches):
        k = int(len(A)*(.36+.6*i/branches)); X, Y = A[min(k, len(A)-1)]; sg = r.choice((-1, 1)); L = w*r.uniform(2.4, 5.2); q = courbe([(X, Y), (X+sg*L*.35, Y-L*.20), (X+sg*L*.72, Y-L*.55), (X+sg*L, Y-L*.72)], 6); b = w*r.uniform(.20, .32); o += trait(q, b, 1.6, c)+trait([(a, z-b*.3) for a, z in q[:14]], b*.2, 1, cl if sg == -sens or sens == 0 else c)
        for j in (6, 10, 14): a, z = q[j]; l = L*r.uniform(.2, .42); d = r.choice((-1, 1)); o += trait(courbe([(a, z), (a+sg*l*.3, z-l*.5*(1 if d > 0 else .2)), (a+sg*l*.75, z-l*(.95 if d > 0 else -.1))], 5), b*.42, 1.1, c)
    o += trait(A, w*1.02, w*.62, c)+S([(x-w*.46, y-w*1.5, 1), (x-w*.56, y-w*.6), (x-w*1.05, y+w*.05), (x-w*1.5, y+w*.22, 1), (x-w*.5, y+w*.16), (x, y+w*.30), (x+w*.6, y+w*.15), (x+w*1.5, y+w*.24, 1), (x+w*1.02, y+w*.02), (x+w*.56, y-w*.6), (x+w*.46, y-w*1.5, 1)], c)
    if sens: o += trait([(a+sens*w*(.44-.17*i/len(A)), z) for i, (a, z) in enumerate(A)], max(2.6, w*.11), max(1.6, w*.05), cl)
    for _ in range(int(9+w/8)): k = r.randint(2, len(A)-6); a, z = A[k]; d = r.uniform(-.34, .30)*w; l = w*r.uniform(.12, .3); o += trait(courbe([(a+d-l, z), (a+d, z+l*.22), (a+d+l, z-l*.05)], 3), max(1.6, w*.045), 1, lum(8.6) if w > 60 else cl)
    return o
GENRES = ['casquette']*4+['cuir']*3+['fichu']*2+['chignon', 'nu', 'epis']
def de_dos_(g_, r):
    """Quelqu'un de la foule, de dos : une nuque, des épaules rondes, un manteau."""
    l = r.uniform(.94, 1.16); T_ = {'cuir': lambda: tete_('nu').union(forme([(-17, -7), (-10, -10.4), (-9.6, -17), (0, -21.6), (9.6, -17), (10, -10.4), (17, -7), (9, -4), (-9, -4)])), 'fichu': lambda: forme([(0, -18), (9.6, -14), (12.6, -3), (10.6, 8), (4, 14), (0, 22, 1), (-4, 14), (-10.6, 8), (-12.6, -3), (-9.6, -14)])}.get(g_, lambda: tete_(g_))()
    T_ = rotate(T_, r.uniform(-7, 7), origin=(0, 8)); return T_, fondu(unary_union([membre([(0, 5, 5), (0, 16, 6)]), forme([(-6, 10), (-18*l, 15.6), (-24*l, 27), (-26*l, 60), (-27*l, 130, 1), (27*l, 130, 1), (26*l, 60), (24*l, 27), (18*l, 15.6), (6, 10)])]), .8)
def bras_(ep, a1, a2, l1=17, l2=16.5, r=(4.3, 3.5, 2.8)):
    """Un bras qui pivote à l'épaule puis au coude, sans jamais s'allonger. Angles en degrés : 0 = vers le bas, 90 = vers la droite, 180 = vers le haut."""
    q = lambda P, a, l: (P[0]+l*math.sin(math.radians(a)), P[1]+l*math.cos(math.radians(a))); C = q(ep, a1, l1); M = q(C, a2, l2); H = q(M, a2, 1.6)
    return unary_union([membre([(*ep, r[0]), (*C, r[1]), (*M, r[2])]), Point(H).buffer(3.3)])
def orateur(leve=(142, 172), repos=(-22, 8)):
    """Étienne de dos, debout. leve, repos : angles épaule et coude de chaque bras (les deux seuls réglages à animer). Unité : 100 = debout."""
    B = [membre([(-4, -48, 6.6), (-6, -25, 4.8), (-7, -3, 3.4)]), membre([(4, -48, 6.6), (7, -25, 4.8), (8, -3, 3.4)]), forme([(-11, -5), (-12, .8, 1), (-2.6, .8, 1), (-3.6, -5)]), forme([(4, -5), (3.4, .8, 1), (13, .8, 1), (12, -5)]),
         forme([(-5, -84), (-12, -81), (-14.6, -72), (-12.4, -58), (-14, -40, 1), (14, -40, 1), (12.4, -58), (14.6, -72), (12, -81), (5, -84)]), bras_((-11.6, -77), *repos), bras_((11.6, -77.5), *leve), membre([(0, -82, 3.6), (0, -90, 3.6)]), translate(scale(tete_('casquette'), .60, .60, origin=(0, 0)), 0, -92.6)]
    return fondu(unary_union(B), .5)
def p13():
    r = random.Random(12); s = fond(N[7]); HZ = 690
    s += halo(LX, LY, (820, 690, 570, 470, 385, 310, 240), (J[9], J[8], J[7], J[6], J[5], J[4], J[3]), 4)+p(onde(LX, LY, LR*1.2, LR*1.2, 7, .02), J[2])+el(LX, LY, LR, LR*.99, J[0])+''.join(S(galet(LX+a, LY+b, q, q*.8, r, .12), J[1], .8) for a, b, q in ((-50, -34, 34), (46, 28, 44), (20, -72, 20), (-62, 56, 22), (78, -40, 15)))
    # la forêt, du plus loin au plus près
    for n, y, w, c, cl, op in ((22, HZ-8, 15, J[6], J[4], 0), (16, HZ+8, 24, J[7], J[3], 0), (11, HZ+34, 40, J[8], J[2], 0)):
        for i in range(n):
            x = (i+.5+r.uniform(-.3, .3))*1160/n-40
            if abs(x-LX) < (70 if w < 20 else 170 if w < 30 else 262): continue
            s += arbre(x, y+r.uniform(-6, 8), w*r.uniform(.8, 1.2), -40, c, cl, int(x)+n, 1 if x < LX else -1, 7)
        s += S([(-20, y-6, 1), (160, y-16), (380, y-4), (560, y-12), (800, y-2), (960, y-16), (1100, y-6, 1), (1100, 1400, 1), (-20, 1400, 1)], {15: J[5], 24: J[4], 40: J[3]}[w])
    # la clairière, sous la neige
    s += halo(LX, 850, (640, 480, 350, 225), (J[4], J[3], J[2], J[1]), 15, .27)
    for _ in range(120): x, y = r.uniform(60, 1020), r.uniform(720, 1010); t = 1.4+abs(x-LX)/150; l = r.uniform(16, 60); s += trait(courbe([(x, y), (x+l*.5, y-r.uniform(2, 7)), (x+l, y)], 3), r.uniform(2, 5), 1, lum(t+r.choice((-1, 1.1))))
    s += rayons(LX, LY+60, [(-560, -400), (-250, -90), (60, 210), (360, 540)], op=.10)
    for x, w, k in ((58, 108, 3), (1016, 118, 21)): s += arbre(x, 862, w, -60, J[10], J[2], k, 1 if x < LX else -1, 7)
    # son ombre, le tronc couché, lui
    Y = 786; E = orateur(); O = place(E, 540, Y, 2.75)
    s += G_(translate(scale(E, 3.4, -3.3, origin=(0, 0)), 540, Y+40), J[7], op=.82)
    s += S([(286, Y+4), (300, Y-10), (420, Y-4), (560, Y-8), (720, Y-2), (812, Y-12), (824, Y+22), (812, Y+50), (640, Y+46), (460, Y+52), (300, Y+46), (284, Y+26)], NUIT)+trait(courbe([(300, Y-8), (420, Y-3), (560, Y-7), (720, Y-1), (806, Y-10)], 6), 9, 9, J[0])+el(814, Y+19, 15, 31, J[6])+el(814, Y+19, 9, 20, J[4])+el(814, Y+19, 4, 9, J[7])
    for _ in range(18): x = r.uniform(310, 760); y = Y+r.uniform(8, 38); s += trait(courbe([(x, y), (x+20, y+3), (x+r.uniform(30, 70), y)], 3), 3, 1, J[7])
    s += trait(courbe([(392, Y), (372, Y-34), (344, Y-52)], 5), 15, 6, NUIT)+trait(courbe([(690, Y+2), (716, Y-30), (712, Y-62)], 5), 13, 4, NUIT)+G_(O, NUIT)+lisere(O, 2.6, -3, J[0])
    # la foule : des centaines, tout autour ; la lumière gagne les premiers rangs
    y = 838; k = .50; i = 0
    while y < 1470:
        pas = 47*k; x = 540-pas*26+(i % 2)*pas*.5; L = []
        while x < 1140+pas:
            X = x+r.uniform(-.14, .14)*pas; v = 330*math.sqrt(max(0, 1-((y-838)/215)**2)) if y < 1053 else 0
            if abs(X-540) > v and X > -70: L.append(X)
            x += pas
        for X in L:
            g_ = r.choice(GENRES); T_, C_ = de_dos_(g_, r); e = k*r.uniform(.9, 1.1); yy = y+r.uniform(-7, 7)*k*2-abs(X-540)*.05; d = abs(X-540)/540; t = 1.6+d*3.4+(y-838)/260; cr = lum(t); c = J[9] if (y > 980 or d > .5) else J[8]; dx = max(-3.2, min(3.2, (540-X)/75))*(.6+k*.55); dy = -2.6*(.6+k*.55)
            C_, T_ = place(C_, X, yy, e), place(T_, X, yy, e); s += G_(C_, NUIT if y > 1000 else J[10])+lisere(C_, dx, dy, cr)
            f = r.random()
            if f < .20 and t < 5.6: s += G_(place(forme([(-9.5, 8), (0, 11.4), (9.5, 8), (12.4, 14), (6, 19.6), (0, 20.6), (-6, 19.6), (-12.4, 14)]), X, yy, e), lum(max(2, t)))                             # un foulard jaune, ici et là
            s += G_(T_, c)+lisere(T_, dx, dy, cr)
        y += 27*k*1.3; k *= 1.128; i += 1
    return s+poussiere(70, 100, 60, 980, 900, 5, J[0])


# ============================================================ deuxième série : des images faciles à animer
def rails6():
    """La voie, droit vers nous : des traverses de guingois, deux rails qui prennent la lumière."""
    r = random.Random(6); o = ''; k = .225
    while k < 1.32:
        y = FY+k*760; w = 330*k; e = 34*k; a = r.uniform(-9, 9)*k; o += p(poly(lissage([(FX-w, y+a, 1), (FX-w*.3, y+r.uniform(-3, 3)), (FX+w*.4, y+r.uniform(-3, 3)), (FX+w, y-a, 1), (FX+w*.99, y-a+e, 1), (FX, y+e+r.uniform(-3, 3)), (FX-w*.98, y+a+e, 1)], 5)), J[9])+trait([(FX-w*.96, y+a+2), (FX+w*.96, y-a+2)], 5*k, 4*k, lum(2.2+(k-.225)*3.8)); k *= 1.105
    for sg in (-1, 1):
        q = lambda k, d: (FX+sg*(212+d)*k, FY+k*760); o += p(poly([q(.22, -13), q(.22, 13), q(1.3, 13), q(1.3, -13)]), NUIT)+p(poly([q(.22, -8), q(.22, 3), q(1.3, 3), q(1.3, -8)]), J[1])
    return o
def p6b():
    """Le wagonnet vient droit vers nous. Au plafond, une lampe qui se balance. Derrière, Catherine, tête baissée : son bonnet, ses épaules, ses mains. Pas de jambes à animer."""
    r = random.Random(4); s = fond(NUIT); D = [1.12, .92, .75, .61, .495, .40, .32, .255, .205]
    s += p('M150 100H930V900H150Z', J[4])+halo(FX, FY+30, (330, 268, 212, 160), (J[5], J[4], J[4], J[3]), 3, 1.06)
    for i in range(len(D)-2, -1, -1):
        s += roche(D[i], D[i+1], 11+i)
        if i == len(D)-3: s += terre(FY+D[-2]*752, 1420, lambda x, y: 2.4+abs(y-800)/112+max(0, abs(x-540)-120)/74, 5, vy=FY)+clip(f'M0 0H1080V{FY+D[-2]*752+3}H0Z', halo(FX, FY+20, (128, 92, 58), (J[4], J[3], J[2]), 9, 1.2))+rails6()
        s += cadre(D[i], 31+i) if i else ''
        if i == 1: z = D[i]; s += g('', halo(FX+6, FY-z*386, (150*z, 104*z, 66*z), (J[4], J[3], J[2]), i), .5)+K('lampe1', trait([(FX+4, FY-z*500), (FX+6, FY-z*430)], 5*z, 5*z, NUIT)+lampe(FX+6, FY-z*430, round(1.3*z, 2), False))       # une autre lampe, plus près de nous
    w0 = len(s)
    # l'ombre du wagonnet, puis la flaque de lumière de la lampe
    s += K('ombre6', p(poly(lissage([(360, 905, 1), (720, 905, 1), (880, 1180), (1360, 2400, 1), (-280, 2400, 1), (200, 1180)], 6)), NUIT, op=.55))
    # Catherine
    lx, ly = 552, 176
    for a, op in ((1.0, .10), (.72, .10), (.44, .10)): s += p(poly([(lx-16, ly+60), (lx+16, ly+60), (540+1010*a, 2400), (540-1010*a, 2400)]), J[1], op=op)
    s += '<!--w-->'; C = fondu(unary_union([membre([(540, 526, 17), (540, 566, 22)]), forme([(514, 552), (476, 566), (450, 600), (440, 690), (640, 690), (630, 600), (604, 566), (566, 552)])]), 3); T_ = place(tete_('nu'), 540, 508, 3.9)
    B_ = place(forme([(0, -18.4), (8, -16.4), (12.4, -9), (12.6, -1), (10.4, 3, 1), (8.6, -5), (0, -8.4), (-8.6, -5), (-10.4, 3, 1), (-12.6, -1), (-12.4, -9), (-8, -16.4)]), 540, 508, 4.1)
    s += G_(C, NUIT)+lisere(C, 0, -6, J[1])+G_(T_, NUIT)+G_(B_, J[2])+lisere(B_, 0, -12, J[0])+''.join(trait(courbe([(540+a*4, 439), (540+a*5.5, 454), (540+a*5.7, 472)], 4), 4.2, 2, J[4]) for a in (-5, 0, 5))
    s += ''.join(el(round(540+38*math.cos(a), 1), round(496-31*math.sin(a), 1), 7.6, 7.6, J[3])+el(round(540+38*math.cos(a), 1), round(494-31*math.sin(a), 1), 6.4, 6.4, J[0]) for a in [math.pi*(-.10+1.20*i/13) for i in range(14)])+trait(courbe([(505, 508), (516, 534), (537, 548)], 5), 6, 5, J[1])+trait(courbe([(575, 508), (564, 534), (543, 548)], 5), 6, 5, J[1])+S([(540, 548), (523, 542), (518, 555), (538, 552), (559, 556), (557, 542)], J[1])
    # le charbon, la caisse
    for i in range(34):
        u = r.random(); X = 352+u*376; Y = 640-math.sin(math.pi*u)*r.uniform(0, 66); a = r.uniform(18, 36); q = galet(X, Y, a, a*.8, r, .2, 7); s += p(poly(lissage([(*z, 1) if r.random() < .45 else z for z in q], 4)), J[9] if i % 3 else J[8])+trait(courbe([q[4], q[5], q[6]], 4), 5, 1.5, lum(1.4+abs(X-FX)/110))
    s += p(poly([(322, 640), (758, 637), (716, 880), (364, 882)]), NUIT)
    for i in range(5):
        a = 648+i*46; k = i*8.2; s += p(poly([(330+k+r.uniform(-3, 3), a), (750-k+r.uniform(-3, 3), a+r.uniform(-3, 3)), (744-k, a+41), (336+k, a+41)]), J[9])
        for _ in range(7): x = r.uniform(350+k, 690-k); y = a+r.uniform(7, 36); s += trait(courbe([(x, y), (x+20, y+r.uniform(-3, 3)), (x+r.uniform(34, 70), y)], 3), 3, 1, lum(5+(y-650)/60))
    for a, b in ((352, 388), (728, 692)): s += trait([(a, 636), (b, 882)], 25, 22, NUIT)+trait([(a+(7 if a < 540 else -7), 640), (b+(6 if a < 540 else -6), 878)], 4.5, 4, J[3])+''.join(el(round(a+(b-a)*v), round(636+246*v), 4.4, 4.4, J[3]) for v in (.12, .36, .62, .88))
    s += trait([(306, 638), (774, 635)], 24, 24, NUIT)+trait([(312, 628), (768, 625)], 5.5, 5.5, J[1])+trait([(352, 880), (730, 878)], 20, 20, NUIT)
    for sg in (-1, 1): x = 540+sg*121; s += S([(x-17, 872), (x+17, 872), (x+20, 900), (x+15, 930), (x-15, 930), (x-20, 900)], NUIT)+trait(courbe([(x-sg*13, 878), (x-sg*16, 900), (x-sg*12, 926)], 5), 5, 5, J[3])
    s += '<!--/w-->'
    # la lampe, pendue à la poutre : c'est elle qui se balance, et toute la lumière avec elle
    s += K('lampe0', g('', halo(lx, ly+46, (190, 136, 88), (J[3], J[2], J[1]), 6), .30)+halo(lx, ly+46, (58, 42), (J[2], J[1]), 3)+trait([(544, 58), (lx, ly-22)], 5, 5, NUIT)+lampe(lx, ly, 1.35, False))
    z = .56; s = s[:w0]+g(f'translate({FX*(1-z):.1f} {FY*(1-z):.1f}) scale({z})', s[w0:])
    # devant : le cadre noir, les morceaux tombés, le pic
    s += cadre(D[0], 77); r = random.Random(8)
    for a, b, q in [(60, 1290, 74), (165, 1335, 60), (-10, 1210, 66), (1020, 1300, 78), (930, 1350, 56), (1085, 1215, 62)]:
        P_ = galet(a, b, q, q*.74, r, .18, 8); s += p(poly(lissage([(*z, 1) if r.random() < .5 else z for z in P_], 4)), J[10])+trait(courbe([P_[4], P_[5], P_[6], P_[7]], 4), 7, 2, J[6])
    s += g('translate(112 1196) rotate(-17)', trait([(0, 60), (3, -120), (0, -250)], 15, 12, J[9])+trait([(-5, 40), (-2, -240)], 3.4, 2, J[5])+S([(-92, -218, 1), (-46, -252), (0, -262), (46, -252), (92, -212, 1), (44, -232), (0, -238), (-44, -232)], J[9])+trait(courbe([(-90, -220), (-46, -253), (0, -263), (46, -253), (90, -214)], 5), 3.4, 3, J[4]))
    return s+poussiere(60, 240, 160, 860, 1180, 5)


# ------------------------------------------------------------ 8 · la table, vue du plafond
BX, BY = 540, 610
def dessus(g_, l=1.):
    """Quelqu'un vu d'en haut, tourné vers -y (la table) : les épaules, les avant-bras posés, la coiffe. Renvoie (corps, tête)."""
    C = fondu(unary_union([forme([(-30*l, 4), (-25*l, -7), (-9, -11), (9, -11), (25*l, -7), (30*l, 4), (24*l, 15), (0, 19), (-24*l, 15)]), membre([(-26*l, 2, 6.4), (-25*l, -17, 5.2), (-13, -31, 4)]), membre([(26*l, 2, 6.4), (25*l, -17, 5.2), (13, -31, 4)])]), 1.4)
    T_ = {'casquette': lambda: forme([(0, -17), (11, -13), (14.4, -1), (10, 11), (0, 14), (-10, 11), (-14.4, -1), (-11, -13)]).union(forme([(-10, -12), (-7, -20.4), (0, -22.6), (7, -20.4), (10, -12)])),
          'chignon': lambda: forme([(0, -13), (9.6, -9), (11.4, 1), (7, 10), (0, 12), (-7, 10), (-11.4, 1), (-9.6, -9)]).union(Point(1, 13).buffer(6.6)),
          'tresse': lambda: forme([(0, -12), (9, -8), (10.4, 1), (6, 9.6), (0, 11), (-6, 9.6), (-10.4, 1), (-9, -8)]).union(membre([(0, 9, 4.4), (3, 20, 4), (1, 31, 2.4)])),
          'bonnet': lambda: forme([(0, -15), (11, -11), (14, 0), (10, 11), (3, 15), (0, 20, 1), (-3, 15), (-10, 11), (-14, 0), (-11, -11)])}.get(g_, lambda: forme([(0, -12.6), (8, -10), (11, -1), (8, 9), (1, 11.6), (-7, 10), (-10.8, 0), (-8.4, -9)]))()
    return C, T_
def meubles(r):
    """Le reste de la pièce, dans le noir : deux paillasses défaites, le poêle, un coffre, une chaise, une bassine, les murs."""
    o = p('M-20 -20H1100V1400H-20ZM34 60Q300 38 560 52T1050 44Q1064 400 1044 700T1052 1322Q800 1340 520 1326T30 1330Q46 900 32 640T34 60Z', NUIT).replace('fill=', 'fill-rule="evenodd" fill=', 1)+trait(courbe([(40, 1322), (300, 1328), (520, 1322), (800, 1334), (1040, 1318)], 6), 4, 4, J[7])
    def lit(x, y, a, L, c):
        q = S([(-104, -150), (0, -158), (100, -148), (108, 0), (102, L), (0, L+8), (-104, L-4), (-110, 0)], J[10])+S([(-88, -138), (0, -144), (86, -136), (92, 0), (86, L-12), (-88, L-14), (-94, 0)], J[8])+S([(-70, -128), (-10, -134), (-4, -104), (-14, -80), (-66, -78), (-80, -100)], J[6])+S([(8, -130), (66, -128), (74, -100), (60, -78), (12, -80), (2, -104)], J[6])
        q += S([(-92, -62), (-30, -46), (20, -66), (94, -48), (96, 40), (88, L-16), (10, L-6), (-88, L-20), (-98, 50)], c)+''.join(trait(courbe(k, 5), 4, 1.6, J[8]) for k in ([(-80, -20), (-20, 10), (60, -8)], [(-86, 60), (-30, 44), (30, 76), (84, 58)], [(-60, L-50), (0, L-74), (70, L-46)], [(-20, -44), (-34, 20), (-10, 90)]))+trait(courbe([(-90, -60), (-30, -45), (20, -64), (92, -47)], 5), 5, 4, J[4])
        return g(f'translate({x} {y}) rotate({a})', q)
    o += lit(900, 236, 4, 130, J[7])+lit(178, 1130, -84, 120, J[7])
    o += g('translate(956 780) rotate(3)', S([(-84, -66), (0, -72), (82, -64), (86, 60), (0, 70), (-86, 62)], J[10])+S([(-70, -54), (0, -58), (70, -52), (72, 50), (0, 56), (-72, 50)], J[9])+''.join(S(galet(x, y, 25, 24, r, .04, 12), J[10])+S(galet(x, y, 18, 17, r, .04, 12), c) for x, y, c in ((-32, -22, J[8]), (34, -20, J[3]), (0, 28, J[8])))+el(34, -20, 8, 8, J[1])+trait([(-84, -60), (-86, 58)], 5, 4, J[4]))
    o += g('translate(200 236) rotate(-6)', S([(-116, -58), (0, -64), (114, -56), (118, 54), (0, 62), (-118, 56)], J[10])+S([(-102, -46), (0, -50), (102, -44), (104, 42), (0, 48), (-104, 44)], J[8])+''.join(trait([(x, -48), (x+3, 46)], 4, 4, J[10]) for x in (-54, 2, 56))+trait(courbe([(-112, 56), (0, 61), (114, 54)], 5), 5, 4, J[4])+el(0, 50, 9, 7, J[5]))
    o += g('translate(832 1196)', S(galet(0, 0, 74, 68, r, .03, 14), J[10])+S(galet(0, 0, 62, 56, r, .03, 14), J[7])+S(galet(4, 4, 46, 40, r, .04, 14), N[5])+trait(courbe([(-22, -14), (0, -22), (26, -14)], 5), 4, 2, J[4])+trait(courbe([(-68, -22), (-40, -56), (6, -67)], 5), 5, 3, J[4]))
    o += g('translate(540 214) rotate(8)', S([(-34, -34), (34, -36), (36, 32), (-34, 34)], J[9])+S([(-38, -44), (38, -46), (38, -32), (-38, -30)], J[10])+trait([(-34, 34), (36, 32)], 5, 5, J[4])+''.join(trait([(x, -26), (x+1, 28)], 3, 3, J[7]) for x in (-14, 0, 14)))
    return o
def p8b(absents=(), baisse=0., pain=True):
    r = random.Random(14); s = ''
    niv = lambda x, y: 1.9+baisse+math.hypot(x-BX, (y-BY)*.98)/88
    # le sol de pierre, vu d'aplomb, plein de lumière près de la bougie
    from scipy.spatial import Voronoi
    P_ = [(x*62+(j % 2)*31+r.uniform(-18, 18)-60, j*52+r.uniform(-15, 15)-60) for j in range(30) for x in range(21)]; V = Voronoi(P_); s += fond(NUIT)
    for i, q in enumerate(V.point_region):
        R_ = V.regions[q]
        if -1 in R_ or not R_: continue
        cx, cy = P_[i]; C = [(cx+(V.vertices[j][0]-cx)*.92, cy+(V.vertices[j][1]-cy)*.91) for j in R_]
        if max(abs(a-cx)+abs(b-cy) for a, b in C) > 240: continue
        t = niv(cx, cy)+r.uniform(-.75, .75); L = Polygon(lissage(C, 4)).buffer(0); d = math.hypot(cx-BX, cy-BY) or 1; s += G_(L, lum(t))+(lisere(L, (BX-cx)/d*4, (BY-cy)/d*4, lum(t-1.2)) if t < 8.6 else '')
        if r.random() < .3: a = r.uniform(0, 3); s += trait(courbe([(cx-16*math.cos(a), cy-16*math.sin(a)), (cx+3, cy-2), (cx+15*math.cos(a+.4), cy+15*math.sin(a+.4))], 4), 2.6, 1, lum(t+1))
    # qui est où : angle de place autour de la table, taille, coiffe
    A = [(332, 446, 2.0, 'casquette', 178), (532, 432, 2.1, 'nu', 184), (728, 448, 1.95, 'chignon', 176), (196, 604, 1.95, 'cheveux', 92), (884, 622, 1.9, 'casquette', -88), (312, 806, 1.75, 'tresse', 4), (462, 808, 1.55, 'nu', -5), (606, 808, 1.62, 'tresse', 5), (766, 802, 1.9, 'bonnet', -4)]
    W0 = len(s)
    vides = [A[i] for i in absents]; A = [q for i, q in enumerate(A) if i not in absents]
    # leurs ombres, immenses, en étoile autour de la flamme
    s += '<!--ombres8-->'
    for x, y, k, g_, a in A:
        d = math.hypot(x-BX, y-BY); ux, uy = (x-BX)/d, (y-BY)/d; C, T_ = dessus(g_); L = 2.6*d+330*k; nx, ny = -uy, ux; w0, w1 = 26*k, 60*k
        s += p(poly(lissage([(x+nx*w0, y+ny*w0, 1), (x+nx*w0*1.5+ux*L*.45, y+ny*w0*1.5+uy*L*.45), (x+nx*w1+ux*L*.80, y+ny*w1+uy*L*.80), (x+nx*w1*.5+ux*L*.93, y+ny*w1*.5+uy*L*.93), (x+nx*w1*.42+ux*L*1.12, y+ny*w1*.42+uy*L*1.12), (x+ux*L*1.18, y+uy*L*1.18), (x-nx*w1*.42+ux*L*1.12, y-ny*w1*.42+uy*L*1.12), (x-nx*w1*.5+ux*L*.93, y-ny*w1*.5+uy*L*.93), (x-nx*w1+ux*L*.80, y-ny*w1+uy*L*.80), (x-nx*w0*1.5+ux*L*.45, y-ny*w0*1.5+uy*L*.45), (x-nx*w0, y-ny*w0, 1)], 6)), J[10], op=.66)
    s += '<!--/ombres8-->'
    # au bord de la pièce, dans le noir : le berceau, le seau, les sabots, le balai
    def objet(x, y, a, q): return g(f'translate({x} {y}) rotate({a})', q)
    s += objet(168, 1090, -16, S([(-88, -44), (-60, -60), (62, -58), (90, -40), (92, 40), (62, 60), (-60, 60), (-90, 42)], J[10])+S([(-74, -34), (60, -46), (76, -30), (78, 32), (56, 46), (-62, 46), (-76, 32)], J[8])+S([(-40, -40), (62, -42), (72, 0), (62, 42), (-40, 40), (-26, 0)], J[5])+''.join(trait(courbe([(a_, -38), (a_+7, 0), (a_, 38)], 5), 4, 3, J[7]) for a_ in (-12, 14, 40))+el(-50, 0, 19, 18, J[7])+trait(courbe([(-60, -58), (0, -61), (62, -58)], 5), 5, 4, J[4])+trait(courbe([(-66, -13), (-52, -19), (-37, -14)], 5), 3.4, 3, J[3]))
    s += objet(930, 1120, 0, S(galet(0, 0, 62, 60, r, .03, 12), J[10])+S(galet(0, 0, 50, 48, r, .03, 12), J[8])+''.join(p(poly(lissage([(*z, 1) for z in galet(r.uniform(-26, 26), r.uniform(-24, 24), 17, 15, r, .2, 6)], 2)), J[9 if i % 2 else 10]) for i in range(9))+trait(courbe([(-56, -22), (-34, -50), (0, -60), (30, -52)], 6), 5, 3, J[4]))
    for x, y, a in ((400, 1150, 12), (446, 1158, 2), (520, 1172, -10), (562, 1166, 4), (636, 1160, 16), (676, 1152, 6)): s += objet(x, y, a, S([(-14, 34), (-17, 6), (-15, -20), (0, -42), (15, -20), (17, 6), (14, 34), (0, 39)], J[10])+S([(-10, 28), (-11, 4), (0, -4), (11, 4), (10, 28), (0, 32)], J[7])+trait(courbe([(-15, -14), (0, -41), (15, -16)], 5), 4, 3, J[4]))
    s += objet(120, 200, 34, trait([(0, -30), (3, 250)], 12, 11, J[10])+trait([(-3, -26), (0, 246)], 3, 3, J[5])+S([(-20, -30, 1), (20, -30, 1), (40, -128, 1), (-38, -132, 1)], J[10])+''.join(trait([(a_*.5, -34), (a_, -124)], 3, 2, J[6]) for a_ in (-28, -12, 4, 20)))
    # le banc et les tabourets
    s += p(poly(lissage([(248, 812, 1), (672, 820, 1), (670, 862, 1), (250, 856, 1)], 3)), J[10])+trait([(252, 814), (668, 821)], 4, 4, J[4])+''.join(S(galet(x, y, 48, 46, r, .05, 10), J[10]) for x, y in ((332, 440), (532, 424), (728, 440), (190, 604), (892, 622), (766, 794)))
    # la table : quatre planches usées, jamais tout à fait droites
    s += p(poly([(262, 512), (818, 504), (838, 744), (250, 752)]), NUIT, op=.7)
    Y0 = [500, 558, 618, 678, 736]
    for i in range(4):
        a, b = Y0[i], Y0[i+1]-4; e = [r.uniform(-9, 9) for _ in range(4)]; q = lissage([(258+e[0], a, 1), (400, a+r.uniform(-3, 3)), (600, a+r.uniform(-3, 3)), (822+e[1], a-3, 1), (826+e[2], b-2, 1), (640, b+r.uniform(-3, 3)), (420, b+r.uniform(-3, 3)), (256+e[3], b, 1)], 5); d_ = poly(q)
        s += p(d_, J[4])+clip(d_, halo(BX, BY, (252, 188, 118), (J[3], J[2], J[1]), 7, .86)+''.join(trait(courbe([(x, y), (x+l*.5, y+r.uniform(-5, 5)), (x+l, y+r.uniform(-2, 2))], 4), 3, 1, lum(1.9+abs(x+l/2-BX)/110+1.2)) for x, y, l in [(r.uniform(260, 760), r.uniform(a+8, b-8), r.uniform(40, 130)) for _ in range(9)]))+trait(courbe([(262+e[0], a+2), (540, a+1), (818+e[1], a)], 5), 3.4, 3.4, J[1])
    # les bols vides, les cuillères, l'unique pain
    for ib, (x, y) in enumerate(((332, 548), (478, 540), (728, 548), (296, 624), (786, 634), (316, 698), (462, 704), (606, 704), (752, 696))):
        if ib in [{0: 0, 1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 6, 7: 7, 8: 8}[q] for q in absents]: s += el(x+7, y+7, 33, 31, J[7], op=.8)+S(galet(x, y, 33, 32, r, .03, 12), J[9])+S(galet(x, y, 27, 26, r, .03, 12), J[8])+el(x, y, 13, 13, J[6])+trait(courbe([(x-28, y-12), (x-4, y-31), (x+24, y-18)], 5), 4, 3, J[3]); continue      # un bol retourné
        d = math.hypot(x-BX, y-BY); ux, uy = (x-BX)/d, (y-BY)/d; s += el(x+ux*13, y+uy*13, 34, 33, J[7], op=.75)+S(galet(x, y, 33, 32, r, .03, 12), J[9])+S(galet(x, y, 28, 27, r, .03, 12), J[1])+S(galet(x-ux*2.5, y-uy*2.5, 23, 22, r, .03, 12), J[6])+S(galet(x+ux*4, y+uy*4, 14, 13, r, .05, 10), J[4])
    if pain: s += el(626, 590, 42, 27, J[6], op=.7)+S([(578, 584), (590, 567), (618, 561), (644, 571), (652, 588), (640, 604), (612, 610), (588, 602)], J[5])+S([(583, 582), (594, 569), (618, 564), (640, 573), (646, 586), (632, 597), (608, 602), (590, 596)], J[0])+''.join(trait(courbe([(a_, 571), (a_+7, 582), (a_+4, 594)], 4), 4.4, 2.4, J[4]) for a_ in (598, 614, 630))
    # la famille
    s += '<!--bol8-->1<!--/bol8-->'.replace('1', '')
    for i_, (x, y, k, g_, a) in enumerate(A):
        s += f'<!--f{i_}-->'
        C, T_ = (scale(rotate(q, a, origin=(0, 0)), k, k, origin=(0, 0)) for q in dessus(g_)); C, T_ = translate(C, x, y), translate(T_, x, y); d = math.hypot(x-BX, y-BY); ux, uy = (BX-x)/d, (BY-y)/d; u = 'bonnet' == g_
        s += G_(C, NUIT)+lisere(C, ux*5, uy*5, J[1])+G_(translate(T_, -ux*6, -uy*6), J[10])+G_(T_, J[2] if u else J[7])+lisere(T_, ux*5, uy*5, J[0] if u else J[2])
        if g_ == 'casquette': s += G_(T_.intersection(translate(T_, -ux*11*k, -uy*11*k)), J[9])
        if u: s += ''.join(trait(courbe([(x+b_*2, y-22), (x+b_*3, y), (x+b_*1.2, y+22)], 4), 3, 2.4, J[4]) for b_ in (-4, 0, 4))
        s += f'<!--/f{i_}-->'
    # la flamme
    s += el(BX, BY+3, 31, 30, J[8])+S(galet(BX, BY, 27, 26, r, .03, 12), J[4])+halo(BX, BY, (21, 14), (J[1], J[0]), 3)+S([(BX, BY-16, 1), (BX+8, BY-2), (BX+6, BY+9), (BX, BY+12), (BX-6, BY+9), (BX-8, BY-2)], '#fffef0')
    z = .64; s = s[:W0]+meubles(r)+g(f'translate({BX*(1-z):.1f} {BY*(1-z)+20:.1f}) scale({z})', s[W0:])
    return s+poussiere(26, 260, 330, 820, 900, 5)


# ------------------------------------------------------------ 13 · trois mille lampes, vues de l'estrade
def bord13(x): return 700+((x-530)/550)**2*150+7*math.sin(x/47)+5*math.sin(x/19)
def ouvrier_(g_, r):
    """Quelqu'un en entier, les pieds à +164 (tête de 25)."""
    T_, _ = de_dos_(g_, r); l = r.uniform(.92, 1.12); f = g_ in ('fichu', 'chignon')
    C_ = [membre([(0, 5, 5), (0, 16, 6)]), forme([(-6, 10), (-16*l, 15), (-22*l, 25), (-20*l, 50), (-19*l, 78), ((-25 if f else -21)*l, 124 if f else 104, 1), ((25 if f else 21)*l, 124 if f else 104, 1), (19*l, 78), (20*l, 50), (22*l, 25), (16*l, 15), (6, 10)])]
    C_ += [membre([(sg*19*l, 26, 6.4), (sg*(24+r.uniform(-1, 2))*l, 52, 5.4), (sg*(22+r.uniform(-2, 3))*l, 80, 4.4)]) for sg in (-1, 1)]+[membre([(sg*8, 98, 8), (sg*9, 130, 6.6), (sg*9.4, 158, 5)]).union(forme([(sg*9.4-6, 156), (sg*9.4-7.4, 165, 1), (sg*9.4+7.4, 165, 1), (sg*9.4+6, 156)])) for sg in (-1, 1)]
    return T_, fondu(unary_union(C_), .8)
def p13b():
    """On est derrière lui. Pas de lune : la lumière, c'est la foule, chacun sa lampe, jusqu'au fond de la forêt."""
    r = random.Random(23); s = fond(NUIT); s += p('M-20 -20H1100V420H-20Z', N[7])+halo(560, 400, (760, 600, 440, 290, 170), (J[9], J[8], J[7], J[6], J[5]), 3, .52)
    crete = lambda x: 372+20*math.sin(x/190+1)+9*math.sin(x/67)
    for n, w, c, cl in ((34, 12, J[7], J[5]), (22, 21, J[8], J[4])):
        for i in range(n): x = (i+.5+r.uniform(-.4, .4))*1180/n-50; s += arbre(x, crete(x)+w, w*r.uniform(.7, 1.3), -60, c, cl, i*7+n, 1 if x < 560 else -1, 6)
    s += S([(-20, 372, 1)]+[(x, crete(x)) for x in range(40, 1080, 80)]+[(1100, 380, 1), (1100, 1400, 1), (-20, 1400, 1)], J[7])
    # le sol de la clairière : plat, dégagé ; la lumière des lampes s'y couche et s'éteint en venant vers nous
    niv = lambda x, y: (3.3+abs(y-860)/210+abs(x-535)/250 if y < 1080 else 4.4+(y-1080)/48+abs(x-535)/250)
    s += p('M-20 600H1100V1400H-20Z', J[8]); y = 604
    while y < 1390:
        k = (y-300)/760; x = -60
        while x < 1120:
            L = r.uniform(50, 130)*k; h = r.uniform(12, 24)*k; q = niv(x+L/2, y)+r.uniform(-.42, .42); s += S([(x, y, 1), (x+L*.3, y-h*.6), (x+L*.7, y-h*.4), (x+L, y+h*.1, 1), (x+L*.6, y+h*.6), (x+L*.25, y+h*.5)], lum(min(9.6, q))); x += L*r.uniform(.6, .95)
        y += 11*k
    for _ in range(620):                                                       # feuilles mortes, brindilles
        y = r.uniform(650, 1370); k = (y-300)/760; x = r.uniform(-10, 1090); l = r.uniform(7, 17)*k; a = r.uniform(-.5, .5); q = niv(x, y); s += S([(x-l, y+a*l, 1), (x, y-l*.32), (x+l, y-a*l, 1), (x, y+l*.26)], lum(min(9.8, q+r.choice((-1.5, 1.8)))))
    # la foule : du fond de la forêt jusqu'au bord de la clairière, chacun à sa taille ; un homme mesure .28*(y-300)
    troncs = [(196, 560, 40, 5), (884, 520, 34, 9), (742, 456, 25, 11), (356, 444, 24, 2)]; y = 392
    bord = lambda x: 690-34*math.cos((x-540)/210)+10*math.sin(x/37)
    while y < 735:
        k = (y-300)*.00152; dy = 34*k+1.2
        for x, b, w, gr in troncs:
            if y <= b < y+dy: s += arbre(x, b, w, -60, J[10], J[3], gr, 1 if x < 540 else -1, 6)
        x = -40-r.random()*46*k; L = []
        while x < 1120: L.append(x+r.uniform(-.2, .2)*50*k); x += 50*k
        for X in L:
            yy = y+r.uniform(-9, 9)*k+(crete(X)-372)*max(0, 1-(y-392)/200)
            if yy > bord(X): continue
            g_ = r.choice(GENRES[:9]+['nu', 'chignon']); T_, C_ = ouvrier_(g_, r) if y > 560 else de_dos_(g_, r); e = k*r.uniform(.92, 1.08); h = yy-164*e; C_, T_ = place(C_, X, h, e), place(T_, X, h, e); sg = r.choice((-1, 1)); lx = X+sg*r.uniform(24, 31)*e; ly = h+(r.uniform(44, 78) if r.random() < .8 else r.uniform(-20, 0))*e; w = max(.5, 2*k)
            s += G_(C_, J[9])+(lisere(C_, sg*w, .5, J[3]) if k > .17 else '')+G_(T_, J[8])+(lisere(T_, sg*w, .8, J[3]) if k > .17 else '')
            if r.random() < (.9 if k < .3 else .62):
                if k > .28: s += g('', el(round(lx), round(ly+7*e), round(34*e), round(34*e), J[3])+el(round(lx), round(ly+7*e), round(21*e), round(21*e), J[2]), .42)+lampe(round(lx, 1), round(ly, 1), round(.40*e, 3), False)
                else: q = max(1.7, 11*e); s += el(round(lx, 1), round(ly, 1), round(q*1.9, 1), round(q*1.9, 1), J[3], op=.45)+el(round(lx, 1), round(ly, 1), round(q*.75, 1), round(q*.95, 1), J[0])
        y += dy
    # le tronc couché, lui, son ombre qui vient vers nous
    w0 = len(s)
    Y = 1078; E = orateur(); O = place(E, 520, Y, 3.12)
    s += G_(translate(scale(E, 4.0, -3.4, origin=(0, 0)), 520, Y+52), NUIT, op=.72)
    s += S([(206, Y+6), (220, Y-13), (380, Y-5), (560, Y-10), (780, Y-2), (912, Y-15), (928, Y+28), (912, Y+64), (680, Y+58), (440, Y+66), (222, Y+58), (202, Y+34)], NUIT)+trait(courbe([(222, Y-10), (380, Y-3), (560, Y-8), (780, Y), (906, Y-12)], 6), 6, 6, J[2])+el(914, Y+24, 19, 39, J[7])+el(914, Y+24, 12, 26, J[5])+el(914, Y+24, 5, 11, J[8])
    for _ in range(24): x = r.uniform(230, 850); y = Y+r.uniform(12, 50); s += trait(courbe([(x, y), (x+24, y+3), (x+r.uniform(40, 90), y)], 3), 3.4, 1, J[7])
    s += trait(courbe([(330, Y), (306, Y-40), (270, Y-62)], 5), 18, 6, NUIT)+trait(courbe([(752, Y+2), (782, Y-36), (776, Y-78)], 5), 16, 5, NUIT)
    s += G_(O, NUIT)
    z = .66; s = s[:w0]+g(f'translate({530*(1-z):.1f} {1050*(1-z):.1f}) scale({z})', s[w0:])
    for x, w, gr in ((2, 150, 3), (1086, 120, 21)): s += arbre(x, 1440, w, -60, J[10], J[6], gr, 1 if x < 540 else -1, 7)
    return s+nuit(530, 740)+poussiere(60, 60, 40, 1020, 900, 5, J[0])


if __name__ == '__main__':
    out = Path('out/germinal-jaune'); out.mkdir(parents=True, exist_ok=True)
    for n in (sys.argv[1:] or ('6b', '8b', '13b')): Image.fromarray(image(globals()[f'p{n}']())).save(out/f'p{n:0>2}.jpg', quality=95)
