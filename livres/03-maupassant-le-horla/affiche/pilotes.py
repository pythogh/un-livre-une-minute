"""Livre 3 · plans pilotes en affiche : 1 → 2 (la carafe, la main qui écrit), 9 (le poids sur la poitrine), 26 (la nuit verte).
PYTHONPATH=outils python3 livres/03-maupassant-le-horla/affiche/pilotes.py [instants…]   sans argument : rendu complet"""
import math, random, sys
from functools import lru_cache
import numpy as np
from affiche import *
from affiche import _f
from corps import pli
from scene import membre, soulier
from ecriture import MOTS

V, VF, VN = '#7b3fe4', '#4a2499', '#21123f'          # le violet : la nuit, la fièvre
G, GF, GN = '#7fd6c2', '#2f8f80', '#133f40'          # le vert d'eau : le Horla
PAP, LIL, INK = '#f6efdf', '#cdb9f3', '#1d1822'
S = math.sin
OUT = 'out/horla-pilotes'
R = lambda x0, y0, x1, y1, c, op=1: p(f'M{x0:.1f} {y0:.1f}H{x1:.1f}V{y1:.1f}H{x0:.1f}Z', c, op=op)


# ------------------------------------------------------------ éléments récurrents : un seul dessin chacun
CAR = 'M-170 0 C-290 -20 -328 -160 -328 -290 C-328 -465 -84 -470 -64 -620 L-64 -790 C-64 -820 -92 -832 -100 -852 L100 -852 C92 -832 64 -820 64 -790 L64 -620 C84 -470 328 -465 328 -290 C328 -160 290 -20 170 0 Z'
_c = bez(CAR.replace(' Z', ''), 900)
def demi(u):
    """Demi-largeur de la carafe à la hauteur u (0 = base, négatif vers le haut)."""
    P = _c[(_c[:, 0] < 0) & (_c[:, 1] > -845)]; return -P[np.abs(P[:, 1]-u).argmin(), 0]


def carafe(u, t, jour=0, houle=1.):
    """La carafe et son niveau d'eau u. Origine : le milieu de la base."""
    s = p(CAR, G, op=.13); w = demi(u)-9; a = houle*7*S(9*t); q = ''
    if u < -14:
        q += p(f'M-400 {u-a:.1f}Q0 {u+5:.1f} 400 {u+a:.1f}V20H-400Z', G)+clip(f'M-400 {u+4:.1f}H400V20H-400Z', p('M60 -660C190 -300 150 -60 -60 0H400V-660Z', GF, op=.55))
        q += p(f'M-268 {max(u+40, -330):.0f}C-300 -200 -262 -100 -214 -64C-244 -130 -254 -210 -236 {max(u+40, -340):.0f}Z', PAP, op=.85) if u < -210 else ''
        q += g(f'rotate({a/w*57*.8:.2f} 0 {u})', el(0, u, w, max(5, w*.085), teinte(G, PAP, .55)))
    s += clip(CAR, q)
    c = teinte(LIL, VF, jour)
    s += tr(CAR, c, 9)+el(0, -852, 100, 15, 'none', c, 8)
    s += tr('M-292 -345C-300 -260 -288 -170 -250 -112', PAP, 13)+tr('M-36 -770V-640', PAP, 9)+tr('M262 -210C250 -150 228 -106 196 -76', PAP, 7, .7)
    return s+p('M-168 -4C-90 -34 90 -34 168 -4C90 14 -90 14 -168 -4Z', c, op=.55)


def goutte(x, y, c, k=1): return p(f'M{x} {y-24*k}C{x+5*k} {y-8*k} {x+13*k} {y} {x+13*k} {y+9*k}A{13*k} {13*k} 0 0 1 {x-13*k} {y+9*k}C{x-13*k} {y} {x-5*k} {y-8*k} {x} {y-24*k}Z', c)
@lru_cache(None)
def papier(x0, x1, y0, y1, c, pas=120, k=1.):
    """Le papier peint de la chambre : un filet, une goutte."""
    q = ''
    for j, x in enumerate(range(x0, x1, pas)):
        q += R(x-1.5*k, y0, x+1.5*k, y1, c)
        for y in range(y0+(40 if j % 2 else 110), y1-30, 140): q += goutte(x+pas//2, y, c, k)
    return q


TETE = [(-44, -812, 1), (-46, -856), (-64, -898), (-72, -946), (-54, -992), (-10, -1016), (34, -1009), (60, -980), (65, -950), (65, -934), (77, -912), (67, -901), (65, -886), (61, -868), (48, -851), (24, -847), (8, -838), (6, -812, 1)]      # un profil simple : pas de moustache, pas de barbe, pas de mèche
MANT = [(-44, -838, 1), (-80, -794), (-98, -700), (-74, -575), (-88, -470), (-122, -300, 1), (52, -300, 1), (66, -430), (62, -565), (74, -690), (46, -800), (18, -835, 1)]
def tete(c=INK): return p(poly(lissage(TETE, 8)), c)+(tr('M-14 -926C-27 -934 -28 -908 -15 -902', VF, 6)+tr('M55 -976C28 -970 2 -956 -8 -936', VF, 5) if c == INK else '')
def homme(t, pas=None, main=None, coude=None, c=INK):
    """Le narrateur de profil, tourné à droite, 1000 de haut, l'origine au sol : redingote, col, lavallière. pas : phase de marche."""
    r = 4*S(2.1*t); s = ''; b = 0 if pas is None else 7*abs(S(pas))
    for f, dx in (((pas+math.pi, 0), (pas, 0)) if pas is not None else ((None, -30), (None, 24))):
        x, y = (dx, -44) if f is None else (96*math.cos(f), -44-46*max(0, S(f))); a = 0 if f is None else 22*max(0, S(f))
        s += membre([(-14, -430-b), pli((-14, -430-b), (x, y), 194, 194, 1), (x, y)], (50, 38, 27), c)+soulier(x-8, y+44, 1, a, .8, c)
    ou = 0 if pas is None else 16*S(pas*2)
    M = [(x+(ou if y > -320 else 0), y+(r*.5 if y < -500 else 0), *z) for x, y, *z in MANT]
    s += g(f'translate(0 {-b:.1f})', p(poly(lissage(M, 8)), c)+g(f'translate(0 {r*.5:.1f})', tete(c)+(p('M-46 -842L10 -850L20 -826L-44 -816Z', PAP)+p('M14 -838C40 -862 66 -846 58 -826C66 -806 40 -800 20 -820C30 -790 28 -770 14 -752C6 -780 4 -806 14 -838Z', V) if c == INK else ''))
        +(tr('M46 -770C34 -700 40 -620 52 -560C48 -460 40 -380 34 -310', VF, 6)+tr('M-70 -560Q-40 -548 -14 -556', VF, 6) if c == INK else ''))
    if main:
        e = (-12, -752); s += g(f'translate(0 {-b:.1f})', membre([e, coude, main], (46, 36, 24), c)+(tr(f'M{e[0]+34} {e[1]+20}L{coude[0]+20} {coude[1]-32}L{main[0]-30} {main[1]-22}', VF, 6) if c == INK else ''))
    return s
def dos(t, bras):
    """Le même homme de dos. bras : 0 = le long du corps, 1 = mains sur les rideaux, 2 = bras écartés."""
    r = 3*S(2.1*t); s = ''.join(membre([(d*44, -400), (d*50, -220), (d*46, -30)], (52, 40, 30), INK)+el(d*50, -12, 38, 17, INK) for d in (-1, 1))
    s += p(poly(lissage([(-46, -835), (-128, -795), (-140, -700), (-98, -560), (-112, -450), (-136, -300, 1), (-6, -300, 1), (0, -420, 1), (6, -300, 1), (136, -300, 1), (112, -450), (98, -560), (140, -700), (128, -795), (46, -835)], 8)), INK)
    s += tr('M0 -780V-430', VF, 6)+tr('M-62 -780C-40 -680 -44 -600 -52 -540M62 -780C40 -680 44 -600 52 -540', VF, 6)+el(-26, -545, 7, 7, V)+el(26, -545, 7, 7, V)
    b, o = min(bras, 1), max(0, bras-1)
    for d in (-1, 1):
        m = (d*mix(mix(150, 88, b), 330, o), mix(mix(-450, -690, b), -800, o)); e = (d*mix(mix(150, 196, b), 235, o), mix(mix(-600, -640, b), -790, o))
        s += membre([(d*112, -768), e, m], (42, 34, 23), INK)+el(*m, 25, 27, INK)
    return s+g(f'translate(0 {r:.1f})', p('M-42 -812H42V-870H-42Z', INK)+p('M-48 -842Q0 -828 48 -842V-820Q0 -806 -48 -820Z', PAP)+el(-61, -920, 10, 18, INK)+el(61, -920, 10, 18, INK)
        +p(poly(lissage([(-4, -1014), (48, -1000), (66, -950), (56, -890), (44, -858, 1), (22, -868), (0, -852, 1), (-22, -868), (-44, -858, 1), (-56, -890), (-66, -950), (-50, -1000)], 8)), INK)+tr('M16 -1008C20 -980 14 -950 4 -930M-30 -990C-44 -960 -42 -920 -30 -896M42 -980C48 -950 44 -920 36 -900', VF, 6))


def tringle(x0, x1, y):
    """La tringle : un bâton noir, un filet de lumière dessus, deux pommes tournées. À dessiner avant les rideaux, qui y passent leurs anneaux."""
    s = R(x0, y-10, x1, y+10, INK)+R(x0+16, y-6, x1-16, y-2.5, VF)
    for x, d in ((x0, -1), (x1, 1)): s += R(x-5, y-17, x+5, y+17, INK)+el(x+d*20, y, 18, 18, INK)+el(x+d*41, y, 6, 6, INK)+tr(f'M{x+d*20-9} {y-5}Q{x+d*20-4} {y-13} {x+d*20+5} {y-12}', VF, 4)
    return s
def rideau(xo, xi, y0, y1, t, c, f, vent=0., pince=0., xp=0, yp=0, n=6, pas=1):
    """Un pan de rideau, du bord fixe xo au bord libre xi : anneaux, tête froncée, plis inégaux en quatre tons, brocart ton sur ton, galon et frange.
    pince : serré en (xp, yp) par rien. La tringle est 7 au-dessus de y0. pas : un anneau tous les combien de plis (constant pendant un plan)."""
    H = y1-y0; clair, creux, gal, galo = teinte(c, LIL, .34), teinte(f, INK, .42), LIL, '#a98aee'; sg = 1 if xi > xo else -1; J = (.0, .16, -.13, .10, -.17, .08, -.10, .14)
    B = [0]+[(i+J[i % 8]*.9)/n for i in range(1, n)]+[1]                     # le bord de chaque pli, jamais régulier
    def X(k, y):
        k, y = np.broadcast_arrays(np.asarray(k, float), np.asarray(y, float)); v = np.clip((y-y0)/H, 0, 1.05)
        x = xo+(xi-xo)*k+(k*.8+.2)*vent*v**1.5*(np.sin(2.3*t-3*v+k)+.9)+4*np.sin(1.7*t+9*k+2*v)*v
        if pince: e = np.exp(-((y-yp)/(95+60*(1-pince)))**2)*pince; x = x+(xp+(k-.5)*30-x)*e+pince*34*(k-.5)*np.exp(-((np.abs(y-yp)-190)/90)**2)
        return x
    pli_ = lambda k: (lambda i: (k-B[i])/(B[i+1]-B[i]))(min(n-1, max(0, int(np.searchsorted(B, k, 'right'))-1)))
    haut = lambda k: y0+15+13*S(math.pi*pli_(k))**2                          # la tête pend entre deux anneaux
    bas = lambda k: y1+2+9*S(math.pi*min(1, pli_(k)*1.15))**2                # le devant du pli descend plus bas que le creux
    K = np.linspace(0, 1, n*10+1); Y = np.linspace(y0+15, y1+2, 34); V_ = (Y-y0)/H
    ligne = lambda F, dy=0: [(float(X(k, F(k)+dy)), F(k)+dy) for k in K]
    C_ = poly(ligne(haut)+[(float(X(1, y)), y) for y in Y[1:-1]]+ligne(bas)[::-1]+[(float(X(0, y)), y) for y in Y[1:-1][::-1]])
    def bande(k0, k1, col, y_=None):                                       # une bande le long du pli ; k0, k1 : fonctions de la hauteur (0 en haut, 1 en bas)
        yy, vv = (Y, V_) if y_ is None else (np.linspace(y_, y1+14, 20), (np.linspace(y_, y1+14, 20)-y0)/H)
        if y_ is None: yy = np.r_[yy, y1+14]; vv = np.r_[vv, 1.02]
        return p(poly(list(zip(X(k0(vv), yy), yy))+list(zip(X(k1(vv), yy), yy))[::-1]), col)
    q = ''
    # le brocart : une palmette ton sur ton, prise dans l'étoffe, donc serrée ou couchée avec elle
    F0 = np.array([(0, 0), (5, -8), (6, -18), (0, -30), (-6, -18), (-5, -8)], float); ro = lambda a, k, dx, dy: F0*(1, 1)@np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]])*k+(dx, dy)
    M = [ro(0, 1.15, 0, -4), ro(.62, .92, 4, -1), ro(-.62, .92, -4, -1), ro(1.35, .80, 6, 5), ro(-1.35, .80, -6, 5), ro(math.pi, .72, 0, 13), ro(2.45, .50, 3, 14), ro(-2.45, .50, -3, 14)]; br = teinte(c, f, .55)
    for j in range(int(H//92)):
        ym = y0+82+92*j
        if ym > y1-92: break
        for i in range(n):
            k = B[i]+(B[i+1]-B[i])*(.40 if j % 2 else .52)
            if j % 2 == i % 2: q += ''.join(p(poly(lissage(list(zip(X(k+m[:, 0]*.0034*6/n, ym+m[:, 1]), ym+m[:, 1])), 3)), br) for m in M)
    for i in range(n):
        a, l = B[i], B[i+1]-B[i]; w = .80+.35*abs(J[(i*3+1) % 8])/.17; o = .10*S(i*2.4)
        q += bande(lambda v: a+l*(.86-(.12+.17*w*np.sqrt(np.clip(v, 0, 1)))), lambda v: a+l*1.0, f)                                    # le flanc à l'ombre
        q += bande(lambda v: a+l*(.97-.13*w*np.clip(v*1.4, .25, 1)), lambda v: a+l*(1.0+.05*np.clip(v, 0, 1)), creux)                 # le creux
        q += bande(lambda v: a+l*(.17+o*v), lambda v: a+l*(.17+o*v+.10*np.sin(np.pi*np.clip(v*.9+.08, 0, 1))+.015), clair)           # l'arête qui prend la lumière
        ym = y0+H*(.44+.22*abs(S(i*1.9+1)))                                # un faux pli, né à mi-hauteur
        q += bande(lambda v: a+l*(.47+o*.5)+0*v, lambda v: a+l*(.47+o*.5+.13*w*np.clip((v-(ym-y0)/H)/(1-(ym-y0)/H), 0, 1)), f, ym)
        for u in (.30, .55, .74): kk = a+l*u; q += tr(f'M{float(X(a+l*(.5+(u-.5)*.5), haut(a+l*.5)-4)):.1f} {y0+14}L{float(X(kk, y0+62)):.1f} {y0+44+22*S(u*9+i):.1f}', f, 3.4)      # les fronces de la tête
    # le galon : en bas, puis le long du bord libre ; il s'assombrit dans les creux
    band = lambda d0, d1, col: p(poly(ligne(bas, -d0)+ligne(bas, -d1)[::-1]), col)
    q += band(58, 34, gal)
    q += ''.join(bande(lambda v: a+l*.72+0*v, lambda v: a+l*1.0+0*v, galo, y1-68).replace('/>', ' clip-path="url(#GAL)"/>') for a, l in ((B[i], B[i+1]-B[i]) for i in range(n)))+band(66, 63, gal)+band(49, 43, f)
    lg = abs(xi-xo); e = min(.16, 11/max(lg, 1)); q += bande(lambda v: 1-e+0*v, lambda v: 1+0*v, gal)+bande(lambda v: 1-e*1.5+0*v, lambda v: 1-e*1.28+0*v, gal)
    _r[0] += 1; idg = f'gal{_r[0]}'; q = f'<clipPath id="{idg}"><path d="{poly(ligne(bas, -58)+ligne(bas, -34)[::-1])}"/></clipPath>'+q.replace('#GAL', '#'+idg)
    # la frange
    fr = ''.join(f'M{x:.1f} {y-14:.1f}L{x+2.5*S(2.1*t+x*.05):.1f} {y+3:.1f}' for x, y in ((float(X(k, bas(k))), bas(k)) for k in np.linspace(.01, .99, n*9)))
    s = tr(fr, galo, 3.6)+clip(C_, R(min(xo, xi)-400, y0-20, max(xo, xi)+400, y1+40, c)+q)
    # les anneaux, un par pli, passés autour de la tringle
    for k in B[::pas]:
        x = float(X(k+(.012 if k == 0 else -.012 if k == 1 else 0), y0+15)); s += el(round(x, 1), y0-6, 6.5, 17, 'none', galo, 4.6)+el(round(x, 1), y0+14, 4, 5, galo)
    if pince > .2: s += tr(f'M{xp-19} {yp-9}Q{xp} {yp+4} {xp+19} {yp-9}M{xp-18} {yp+11}Q{xp} {yp+22} {xp+18} {yp+11}', INK, 6, round(pince, 2))
    return s
_r = [0]


# ------------------------------------------------------------ la nature : un seul vocabulaire pour la vue (2 à 5, 9), le jardin (6, 15) et la nuit (27)
def ride(x, y, l, h, c, op=1.): return p(f'M{x-l/2:.1f} {y:.1f}Q{x:.1f} {y-h:.1f} {x+l/2:.1f} {y:.1f}Q{x:.1f} {y+h:.1f} {x-l/2:.1f} {y:.1f}Z', c, op=round(op, 2))
def eau(t, x0, x1, y0, y1, n, clair, fonce, k=1., seed=5, op=.85):
    """Des rides en amande, serrées et fines au loin, larges tout près ; elles glissent un peu et s'étirent."""
    r_ = random.Random(seed); s = ''
    for i in range(n):
        u = ((i+.5)/n)**1.35; y = y0+(y1-y0)*u; l = k*(34+130*u)*r_.uniform(.7, 1.4); x = r_.uniform(x0, x1)+k*16*S(.7*t+i*1.7); q = l*(1+.10*S(1.3*t+i)); h = k*(2.2+4.6*u)
        c = fonce if i % 3 == 1 else clair; s += ride(x, y, q, h, c, op)+(ride(x+l*r_.uniform(-.3, .5), y+h*2.6, q*.5, h*.7, c, op*.8) if i % 2 else '')
    return s
def cypres(x, y, h, c, ombre, clair, b=0., e=.13):
    """Un cyprès : la masse, son côté à l'ombre, quelques mèches claires, son ombre au pied."""
    w = h*e; f = lambda k: b*k; s = el(x+w*.7, y+h*.012, w*1.7, h*.018, ombre, op=.45)+tr(f'M{x} {y+h*.01:.1f}V{y-h*.2:.1f}', INK, max(1.6, h*.022))
    s += p(f'M{x} {y-h*.05:.1f}C{x-w*1.5:.1f} {y-h*.2:.1f} {x-w+f(.6):.1f} {y-h*.8:.1f} {x+b:.1f} {y-h:.1f}C{x+w+f(.6):.1f} {y-h*.8:.1f} {x+w*1.5:.1f} {y-h*.2:.1f} {x} {y-h*.05:.1f}Z', c)
    s += p(f'M{x} {y-h*.05:.1f}C{x+w*1.5:.1f} {y-h*.2:.1f} {x+w+f(.6):.1f} {y-h*.8:.1f} {x+b:.1f} {y-h:.1f}C{x+w*.30+f(.5):.1f} {y-h*.62:.1f} {x+w*.42:.1f} {y-h*.32:.1f} {x} {y-h*.05:.1f}Z', ombre)
    m = lambda dx, v, l, q: p(f'M{x+w*dx+f(v):.1f} {y-h*v:.1f}q{-w*q:.1f} {-h*l*.5:.1f} {w*q*.5:.1f} {-h*l:.1f}q{w*.30:.1f} {h*l*.6:.1f} {-w*q*.5:.1f} {h*l:.1f}Z', clair)
    return s+m(-.70, .17, .20, .24)+m(-.20, .24, .20, .20)+m(-.58, .42, .20, .20)+m(-.12, .50, .18, .18)+m(-.36, .68, .17, .16)
def tilleul(x, y, h, c, ombre, clair, b=0.):
    """Un arbre rond : le tronc fourchu, une masse souple, le dessous à l'ombre, des touches de lumière."""
    w = h*.36; X = lambda a: x+w*a+b*.6; Y = lambda a: y-h*a; s = el(x+w*.3, y+h*.012, w*.95, h*.028, ombre, op=.45)
    s += tr(f'M{x} {y}C{x-2:.1f} {Y(.16):.1f} {x+2:.1f} {Y(.26):.1f} {X(0):.1f} {Y(.42):.1f}M{x} {Y(.22):.1f}L{X(-.34):.1f} {Y(.42):.1f}M{x} {Y(.25):.1f}L{X(.36):.1f} {Y(.46):.1f}', INK, max(1.6, h*.026))
    M = poly(lissage([(X(-.62), Y(.32)), (X(-1.0), Y(.46)), (X(-.86), Y(.68)), (X(-.60), Y(.86)), (X(-.12), Y(1.0)), (X(.44), Y(.93)), (X(.86), Y(.74)), (X(1.02), Y(.50)), (X(.70), Y(.33)), (X(.24), Y(.37)), (X(-.18), Y(.31))], 8))
    s += p(M, c)+clip(M, p(poly(lissage([(X(-1.1), Y(.40)), (X(-.55), Y(.47)), (X(-.10), Y(.41)), (X(.30), Y(.55)), (X(.62), Y(.66)), (X(.70), Y(1.02), 1), (X(1.2), Y(1.02), 1), (X(1.2), Y(.2), 1), (X(-1.1), Y(.2), 1)], 8)), ombre))
    for a, v, q in ((-.52, .60, .24), (-.20, .78, .26), (.22, .72, .20), (-.28, .56, .18), (.30, .88, .16)): s += p(f'M{X(a-q):.1f} {Y(v):.1f}Q{X(a):.1f} {Y(v+.095):.1f} {X(a+q):.1f} {Y(v):.1f}Q{X(a):.1f} {Y(v+.045):.1f} {X(a-q):.1f} {Y(v):.1f}Z', clair)
    return s
def gazon(t, x0, x1, y0, y1, n, c, fleur, k=1., seed=4, trou=None):
    """La pelouse : des touffes groupées, petites au loin, et quelques fleurs. trou(x, y) : vrai là où rien ne pousse."""
    r_ = random.Random(seed); s = ''
    for i in range(n):
        u = ((i+.5)/n)**1.2; y = y0+(y1-y0)*u; x = r_.uniform(x0, x1); g_ = k*(.45+.75*u); a = r_.random()
        if trou and trou(x, y): continue
        v = 4*S(1.8*t+x*.01)*g_; q = lambda dx, h, e: f'M{x+(dx-2.6)*g_:.1f} {y:.1f}Q{x+(dx+e*.3)*g_:.1f} {y-h*.6*g_:.1f} {x+(dx+e)*g_+v:.1f} {y-h*g_:.1f}Q{x+(dx+e*.4+3)*g_:.1f} {y-h*.5*g_:.1f} {x+(dx+2.6)*g_:.1f} {y:.1f}Z'
        s += p(q(-8, 18, -9)+q(0, 28, 2)+q(8, 20, 9), c)
        if a < .34: s += el(x+20*g_+v, y-21*g_, 4.6*g_, 4.2*g_, fleur)+tr(f'M{x+20*g_:.1f} {y:.1f}L{x+20*g_+v:.1f} {y-18*g_:.1f}', c, 2.2*g_)
    return s
def roseaux(t, x, y, n, h, c, tete_, seed=2, dx=13.):
    r_ = random.Random(seed); s = ''
    for i in range(n):
        X = x+i*dx+r_.uniform(-.4, .4)*dx; H = h*r_.uniform(.6, 1.05); e = H*(r_.uniform(-.16, .16)+.05*S(1.5*t+i*.6)); w = h*.034
        s += p(f'M{X-w:.1f} {y:.1f}Q{X+e*.2:.1f} {y-H*.6:.1f} {X+e:.1f} {y-H:.1f}Q{X+e*.3+w:.1f} {y-H*.5:.1f} {X+w:.1f} {y:.1f}Z', c)+(el(X+e, y-H, w*1.05, h*.085, tete_) if i % 3 == 0 else '')
    return s
def lisiere(x0, x1, y, h, c, seed=3):
    """La ligne d'arbres au loin : une seule masse, au bord irrégulier."""
    r_ = random.Random(seed); P = [(x0, y)]; x = x0
    while x < x1: P += [(x, y-h*r_.uniform(.45, 1.0))]; x += h*r_.uniform(.45, .85)
    return p(poly(lissage([(x0, y+h*.9, 1), (x0, y-h*.6, 1)]+P[1:]+[(x1, y-h*.6, 1), (x1, y+h*.9, 1)], 6)), c)


@lru_cache(64)
def paysage(j, ap=0.):
    """La Seine vue de la chambre. Repère de la fenêtre : x de -170 à 170, y de 0 (linteau) à 740 (sol). j : 0 nuit, 1 jour."""
    c = lambda n, d: teinte(n, d, j)
    s = R(-400, -200, 400, 800, c(VN, teinte(PAP, '#a98aee', ap)))+p('M-400 40C-250 10 -180 70 -60 44C40 24 120 60 400 30V-200H-400Z', c('#2b1854', teinte('#e6dcf5', '#b79bf0', ap)))
    s += p('M-400 226C-260 176 -150 214 -40 222C60 196 160 178 400 220V800H-400Z', c(VF, LIL))
    s += p('M-400 262C-200 238 0 252 120 246C220 242 300 236 400 244V800H-400Z', c(GN, GF))
    s += g('translate(35 6)', p('M58 250V236H64V224L67 212L70 224V240H76V228H84V204L87.500 176L91 204V230H97V240H103V222L106 210L109 222V236H118V228H126V238H140V250Z', c('#160c2c', VF))+p('M20 250V240L26 234L32 240V244H40V236L46 230L52 236V250Z', c('#160c2c', VF)))
    s += p('M66 256C20 262 -70 268 -40 280C0 294 -200 296 -400 304V424C-220 398 -20 408 140 394C260 384 330 376 400 376V322C260 314 130 306 104 288C84 276 104 266 98 256Z', c(V, G))
    # la rive d'en face : une lisière, son reflet ; la nôtre : des bandes de pré, des touffes, des roseaux
    RI = 'M66 256C20 262 -70 268 -40 280C0 294 -200 296 -400 304V424C-220 398 -20 408 140 394C260 384 330 376 400 376V322C260 314 130 306 104 288C84 276 104 266 98 256Z'
    s += clip(RI, p('M-400 300C-200 294 0 292 -38 281L-30 288C10 300 -190 308 -400 318Z', c('#5a2fb4', '#62bfab'), op=.8)+p('M400 318C260 312 130 304 104 286L98 292C112 312 250 324 400 336Z', c('#5a2fb4', '#62bfab'), op=.8)+p('M-400 424C-220 398 -20 408 140 394C260 384 330 376 400 376V362C300 366 240 372 130 382C0 392 -200 386 -400 404Z', c('#5a2fb4', '#62bfab'), op=.55)
        +eau(0., -390, 390, 268, 398, 40, c(LIL, PAP), c(VF, '#5cb9a5'), .34, 9, .8))
    s += p('M-400 330C-300 318 -200 322 -120 316L-60 300C-130 300 -260 302 -400 306Z', c(GN, GF)) if False else ''
    s += p('M-400 452C-220 424 -20 436 140 420C260 410 330 402 400 402V432C300 432 200 446 60 454C-120 462 -280 462 -400 486Z', c('#174a49', '#3ba18f'), op=.7)+p('M-400 556C-200 520 40 530 400 496V560C200 576 -120 580 -400 624Z', c('#174a49', '#3ba18f'), op=.6)
    s += gazon(0., -380, 390, 420, 620, 64, c('#1d5a57', '#1f6d63'), c(LIL, PAP), .42, 12)
    for x, y, h in ((-150, 266, 26), (-20, 254, 22), (-12, 254, 28), (-4, 254, 20), (196, 262, 30), (222, 266, 24)): s += cypres(x, y, h, c('#0e2c2e', '#1f6d63'), c('#0a2224', '#185a53'), c('#123b3a', '#2f8577'))
    for x, y, h in ((-178, 294, 74), (-126, 292, 92), (-100, 297, 116), (-76, 302, 84), (150, 306, 104), (168, 300, 80), (206, 308, 66)): s += (tilleul if h in (74, 66) else cypres)(x, y, h, c('#0e2c2e', '#1f6d63'), c('#0a2224', '#185a53'), c('#123b3a', '#2f8577'))
    s += roseaux(0., -176, 409, 9, 30, c('#0a2224', '#1f6d63'), c(VF, VF), 3, 5.5)+roseaux(0., 104, 401, 8, 26, c('#0a2224', '#1f6d63'), c(VF, VF), 6, 5.5)
    return s


BOIS, BOISF, BOISC = '#6236bd', '#33186e', '#8d62e6'
def lit(t, xy, k, dormeur=1, c1=VF, sag=0., lever=0., bras=0.):
    """Le lit bateau, de profil, tête à gauche, 1100 de long, l'origine au sol sous le milieu. sag : poids sur la poitrine."""
    r = 6*S(1.75*t)*(1-sag); D = lambda x: math.exp(-((x+140)/112)**4)*sag; omb = '#a98aee' if c1 == LIL else teinte(c1, INK, .3); X = np.linspace(-446, 446, 60)
    # la tête de lit, enroulée ; le matelas, son galon ; deux oreillers
    s = p('M-452 -96C-446 -260 -470 -400 -512 -500C-540 -560 -600 -548 -596 -500C-592 -470 -560 -470 -556 -492C-520 -420 -508 -260 -512 -96Z', BOIS)+p('M-512 -96C-508 -260 -520 -420 -556 -492C-552 -512 -540 -520 -528 -520C-486 -420 -474 -260 -480 -96Z', BOISF)+el(-568, -506, 30, 30, BOIS)+el(-568, -506, 14, 14, BOISF)
    s += p(poly([(x, -318+100*D(x)) for x in X]+[(452, -300), (452, -190)]+[(x, -168+66*D(x)) for x in X[::-1]]+[(-452, -190), (-452, -300)]), PAP)+p(poly([(x, -226+84*D(x)) for x in X]+[(x, -168+66*D(x)) for x in X[::-1]]), LIL)+fil([(x, -232+86*D(x)) for x in X], '#a98aee', 5)
    s += p(poly(lissage([(-452, -318), (-458, -420), (-430, -474), (-392, -440), (-330, -372), (-300, -318)], 8)), LIL)+tr('M-430 -440C-420 -400 -400 -360 -370 -336', '#a98aee', 6)
    s += p(poly(lissage([(-440, -318), (-446, -372), (-404, -404-10*lever), (-330, -396-14*lever), (-262, -352), (-244, -312), (-320, -304)], 8)), PAP)+tr('M-424 -338Q-350 -312 -270 -330M-262 -346q-22 6 -34 18', LIL, 7)
    if dormeur:
        s += g(f'translate({-330+16*lever:.1f} {-352-26*lever:.1f}) rotate({-90+20*lever:.1f}) scale(.98) translate(0 925)', tete())+p(poly(lissage([(-238, -372), (-214, -372), (-176, -346), (-120, -290, 1), (-240, -290, 1), (-226, -330)], 8)), PAP)+tr('M-232 -364Q-214 -340 -228 -312', LIL, 5)
    if bras:
        # d'un seul élan, sans coude cassé : la manche de la chemise de nuit, l'avant-bras qui en sort, la main ouverte
        a = bras; A0, A1, A2 = np.array([-206., -262]), np.array([mix(-196, -132, a), mix(-300, -470, a)]), np.array([mix(-214, -262, a)+5*S(13*t)*a, mix(-318, -628, a)])
        U = np.linspace(0, 1, 26); Q = np.array([(1-u)**2*A0+2*u*(1-u)*A1+u*u*A2 for u in U]); N = np.gradient(Q, axis=0); N = np.c_[-N[:, 1], N[:, 0]]/np.maximum(np.hypot(*N.T), 1e-6)[:, None]
        bande = lambda i, j, w: poly([tuple(q) for q in Q[i:j]+N[i:j]*np.array(w)[:, None]]+[tuple(q) for q in (Q[i:j]-N[i:j]*np.array(w)[:, None])[::-1]])
        s += p(bande(12, 26, np.linspace(21, 13, 14)), INK); d_ = Q[-1]-Q[-3]; an = math.degrees(math.atan2(d_[1], d_[0]))+90
        m = p(poly(lissage([(-13, 10, 1), (-17, -8), (-23, -30), (-22, -50), (-8, -57), (10, -57), (22, -50), (23, -30), (17, -8), (13, 10, 1)], 6)), INK)
        for i, (x, l, e, w) in enumerate(((-16, 33, -11, 6.6), (-5.5, 42, -4, 7), (5.5, 40, 5, 7), (16, 29, 12, 6.2))):
            f = 3*S(12*t+i)*a; q, b_ = effile([(x, -40), (x+e*.6, -52-l*.45), (x+e*.8+f, -52-l)], (w, w, w*.92, w*.74)); m += p(q, INK)+el(b_[0], b_[1], b_[2], b_[2], INK)
        q, b_ = effile([(-10, -6), (-32, -26), (-41, -54)], (10, 8.5, 7.5, 5.6)); m += p(q, INK)+el(b_[0], b_[1], b_[2], b_[2], INK)+tr('M-10.5 -52L-9.5 -40M0 -53V-41M10.5 -52L9.5 -40', TRT, 2.4)
        s += g(f'translate({Q[-1][0]:.1f} {Q[-1][1]:.1f}) rotate({an:.1f})', m)
        w = np.linspace(46, 28, 17)+12*np.linspace(0, 1, 17)**3; s += p(bande(0, 17, w), PAP)+p(poly([tuple(q) for q in Q[:17]+N[:17]*w[:, None]]+[tuple(q) for q in (Q[:17]+N[:17]*(w*.25)[:, None])[::-1]]), LIL)
    B = lambda x: 104*math.exp(-((x+170)/125)**2)+84*math.exp(-((x-60)/170)**2)+126*math.exp(-((x-388)/58)**2)+30*lever*math.exp(-((x-240)/110)**2)
    X = np.linspace(-262, 458, 100) if dormeur else np.linspace(-240, 458, 70); b = 1 if dormeur else .16
    haut = [(x, -318-(B(x)+r*math.exp(-((x+150)/150)**2))*b*(1-.95*D(x)/max(sag, 1e-6) if sag else 1)+172*D(x)+max(0, (x-430)/28)**2*30) for x in X]
    if sag:                                                # le fond du creux, comme un siège
        H = [q for q in haut if -262 < q[0] < 40]; a, b_ = H[0], H[-1]; s += p(poly([(x, mix(a[1], b_[1], (x-a[0])/(b_[0]-a[0]))+34*S(math.pi*(x-a[0])/(b_[0]-a[0]))-6) for x, _ in H]+H[::-1]), GF)
    C = poly(haut+[(x, -120) for x in X[::-1]]); s += p(C, c1)      # la couette, bordée dans le bois : de grands plis en volume
    s += clip(C, p(poly([(x, -168+50*D(x)+12*S(x/70)) for x in X]+[(X[-1], 0), (X[0], 0)]), omb, op=.5)+''.join(p(f'M{x} {-282+130*D(x):.0f}C{x+w*.5:.0f} -235 {x+w*.7:.0f} -180 {x+w} -110H{x+w*.1:.0f}C{x+w*.25:.0f} -165 {x+w*.1:.0f} -225 {x} {-282+130*D(x):.0f}Z', omb) for x, w in ((-196, -44), (-40, 40), (96, -46), (216, 44), (330, -40), (420, 34))))
    dr = haut[:11]; s += clip('M-900 -900H900V-120H-900Z', p(poly(dr+[(x+10, y+66+10*S(x/30)) for x, y in dr][::-1]), PAP)+fil([(x+8, y+54+10*S(x/30)) for x, y in dr], LIL, 5))
    # le flanc, le pied enroulé
    s += p('M-500 -190C-300 -158 300 -158 470 -190V-92C300 -76 -300 -76 -500 -92Z', BOIS)+p('M-500 -118C-300 -100 300 -100 470 -118V-92C300 -76 -300 -76 -500 -92Z', BOISF)+tr('M-470 -166C-280 -142 280 -142 440 -166', BOISC, 6)
    s += p('M430 -96C424 -220 440 -330 482 -400C506 -446 560 -436 556 -396C552 -368 524 -368 520 -388C492 -320 486 -220 492 -96Z', BOIS)+p('M462 -96C458 -220 470 -320 500 -388L520 -388C492 -320 486 -220 492 -96Z', BOISF)+el(530, -398, 26, 26, BOIS)+el(530, -398, 12, 12, BOISF)
    return s+''.join(p(f'M{x-26} -96H{x+26}C{x+30} -50 {x+12} -40 {x+14} 0H{x-14}C{x-12} -40 {x-30} -50 {x-26} -96Z', BOISF) for x in (-470, 452))


# ------------------------------------------------------------ 1 → 2 : la carafe se vide, le temps remonte, le 8 mai
SOL, FX, FY = 960, 1330, 220
def niveau(t):
    N = (-640, -480, -372, -262, -140, -10); u = N[0]
    for i, d in enumerate((.1, .62, 1.3, 1.86, 2.42)): u += (N[i+1]-N[i])*rampe(d, d+.56, t)
    return mix(u, -640, douce(3.8, 4.95, t))


def ecrit(mot, x, y, k, c, gras=1.4, vu=1.):
    """Un mot de son écriture. vu : la part déjà écrite."""
    if vu <= 0: return ''
    w, d = MOTS[mot]; q = p(d, c, c, gras); return g(f'translate({x:.1f} {y:.1f}) scale({k})', clip(f'M-30 -110H{-30+(w+60)*vu:.1f}V60H-30Z', q) if vu < 1 else q)
LIGNES = (('8 mai', 14, 56, .72, 5.2, 6.05), ('Quelle journée', 6, 112, .42, 6.2, 7.1), ('admirable !', 26, 160, .42, 7.2, 7.95))
def _page(x, y): return (.92*x-.2493*.72*y-272, .72*y-160)
def pointe(t):
    T, X, Y = [], [], []
    for m, x, y, k, a, b in LIGNES:
        w = MOTS[m][0]*k; n = max(3, round(w/15))
        for i in range(n*4+1): u = i/(n*4); q = _page(x+w*u, y-k*(17+17*S(u*n*2*math.pi))); T.append(mix(a, b, u)); X.append(q[0]); Y.append(q[1])
    return float(np.interp(t, T, X)), float(np.interp(t, T, Y))


def journal(t, j):
    """Le journal ouvert sur la table ; le vent soulève une page."""
    w = .5+.5*S(2.6*t); v = rampe(8.45, 9.1, t); c = teinte(VF, PAP, j); o = teinte(VN, LIL, j)
    s = p('M-392 8L-318 -176L318 -176L392 8L388 28H-388Z', INK)
    s += p('M0 0C-90 -34 -260 -26 -372 -2L-302 -168C-200 -190 -70 -190 0 -164Z', c)+p('M0 0C90 -34 260 -26 372 -2L302 -168C200 -190 70 -190 0 -164Z', c)
    s += p('M0 0C-26 -11 -50 -17 -76 -21L-62 -181C-40 -178 -20 -172 0 -164Z', o)
    s += g('translate(-272 -160) skewX(-14) scale(.92 .72)', ''.join(ecrit(m, x, y, k, V if k > .6 else VF, 1.6, _f(a, b, t)) for m, x, y, k, a, b in LIGNES))
    if v:
        h = v*(60+70*w); x = 372-v*(120+90*w)
        s += p(f'M0 0C80 -34 {x*.6:.0f} {-20-h*.6:.0f} {x:.0f} {-2-h:.0f}L{x*.8:.0f} {-168-h*.92:.0f}C{x*.5:.0f} {-190-h*.4:.0f} 60 -190 0 -164Z', '#fffaf0')+tr(f'M0 0C80 -34 {x*.6:.0f} {-20-h*.6:.0f} {x:.0f} {-2-h:.0f}', o, 6)
    return s


# ------------------------------------------------------------ sa main : une silhouette noire, des doigts serrés, un seul style pour 9, 10, 11, 19, 24 à 26
OMB, TRT = '#0e0a15', '#6d4fc4'                            # l'ombre dans le noir, le trait entre les doigts
def doigt(y, x0, x1, w, d=0):
    """Un doigt plié : il part de la jointure (x0), passe devant l'objet, se referme derrière (x1)."""
    return poly(lissage([(x0+40, y-w+d*1.6), (x0, y-w-1+d), (x1+26, y-w), (x1+6, y-w*.86), (x1-3, y-w*.2), (x1, y+w*.55), (x1+14, y+w*.98), (x0, y+w+d), (x0+40, y+w+d*1.6)], 8))
def effile(P, L):
    """Une forme souple le long de P, de demi-largeurs L : doigt, pouce. Rend le contour et le bout rond (x, y, rayon)."""
    P = np.array(P, float); u = np.linspace(0, 1, 28); k = np.linspace(0, 1, len(P)); c = [np.polyfit(k, P[:, i], len(P)-1) for i in (0, 1)]; Q = np.c_[np.polyval(c[0], u), np.polyval(c[1], u)]
    N = np.gradient(Q, axis=0); N = np.c_[-N[:, 1], N[:, 0]]/np.hypot(*N.T)[:, None]; w = np.interp(u, np.linspace(0, 1, len(L)), L)[:, None]
    return poly([tuple(q) for q in Q+N*w]+[tuple(q) for q in (Q-N*w)[::-1]]), (float(Q[-1][0]), float(Q[-1][1]), float(L[-1]))
def petite_main(c, m, k=1.):
    """La main au bout d'un bras levé, vue de loin : même style, le poignet et sa manchette dans l'axe de l'avant-bras."""
    a = math.degrees(math.atan2(m[1]-c[1], m[0]-c[0]))+90
    return g(f'translate({m[0]:.1f} {m[1]:.1f}) rotate({a:.1f}) scale({k})', p(poly(lissage([(-17, 26, 1), (-19, 6), (-25, -12), (-22, -34), (-8, -42), (10, -42), (24, -32), (26, -10), (19, 8), (17, 26, 1)], 8)), INK)+p(poly(lissage([(-16, 10), (-34, -4), (-40, -24), (-32, -30), (-22, -16), (-10, -6)], 8)), INK)+tr('M-8 -40L-6 -18M4 -42L5 -19M15 -38L15 -18', TRT, 3.6)
        +p('M-24 24H24L26 42H-26Z', PAP)+p('M8 24H24L26 42H8Z', '#a98aee')+el(-13, 33, 3.4, 3.4, V))
def pouce_prise(): return p(poly(lissage([(170, 30), (140, 62), (100, 86), (52, 98), (8, 97), (-14, 86), (-8, 70), (26, 66), (70, 50), (110, 20)], 8)), INK)      # derrière l'objet
def main_prise():
    """La main fermée sur un col vertical, l'origine au milieu du col ; le bras part vers +x, le pouce est du côté +y."""
    s = p(poly(lissage([(206, -58, 1), (300, -74), (440, -98), (620, -126), (1100, -180, 1), (1100, 200, 1), (620, 128), (440, 98), (300, 74), (206, 58, 1)], 8)), INK)
    s += p(poly(lissage([(206, 24, 1), (330, 40), (520, 58), (1100, 104, 1), (1100, 200, 1), (620, 128), (440, 98), (300, 74), (206, 58, 1)], 8)), OMB)+tr('M400 -84C424 -52 430 -20 420 14M452 -92C480 -56 486 -22 478 6', VF, 6)
    s += p('M172 -49C188 -54 204 -56 220 -56C227 -20 227 20 220 56C204 56 188 54 172 49C179 18 179 -18 172 -49Z', PAP)+p('M177 20C192 24 208 26 224 26L220 56C204 56 188 54 172 49Z', '#a98aee')+tr('M220 -56C227 -20 227 20 220 56', INK, 4)+el(203, -30, 6.5, 6.5, V)
    s += p(poly(lissage([(180, -38, 1), (150, -43), (116, -58), (84, -70), (46, -70), (22, -40), (20, 10), (30, 62), (66, 74), (108, 66), (146, 50), (180, 40, 1)], 8)), INK)
    Q = ((-50, 34, -42, 15, -3), (-19, 24, -52, 17, -2), (13, 22, -54, 17.5, 1), (45, 30, -47, 17, 4))
    for y, x0, x1, w, d in Q: q = doigt(y, x0, x1, w, d); s += p(q, INK)+clip(q, p(f'M{x1-20} {y+w*.35:.1f}Q{(x0+x1)/2:.0f} {y+w*.55+d*.4:.1f} {x0+6} {y+w*.5+d:.1f}V{y+w+30}H{x1-20}Z', OMB))
    s += p(poly(lissage([(180, 14, 1), (146, 24), (110, 40), (66, 48), (34, 64), (66, 74), (108, 66), (146, 50), (180, 40, 1)], 8)), OMB)
    return s+''.join(tr(f'M{x1+6} {y+w*.95:.1f}C{x1+30} {y+w+1:.1f} {x0-10} {y+w+d:.1f} {x0+22} {y+w+d*1.5:.1f}', TRT, 4) for y, x0, x1, w, d in Q[:-1])


def encrier(t):
    a = 12+7*math.exp(-max(0, t-4.4)*.9)*S(5*t)+3*S(1.9*t)
    return g(f'translate(0 -64) rotate({a:.1f})', p('M-4 0C-2 -130 10 -210 46 -300C76 -230 70 -130 8 -70L4 0Z', PAP)+tr('M0 0C2 -110 18 -200 44 -286', LIL, 5)+tr('M22 -130L56 -160M28 -170L62 -202', LIL, 4))+p('M-58 0C-66 -40 -44 -62 -24 -66V-84H24V-66C44 -62 66 -40 58 0Z', INK)+tr('M-40 -14C-46 -34 -36 -48 -24 -52', V, 6)


def plan12(t, seul=False):
    j = douce(3.75, 5.0, t); ou = mix(.12, 1, douce(8.2, 9.05, t)); c = lambda n, d: teinte(n, d, j)
    # la caméra : la carafe, puis la fenêtre, puis dehors
    a, b = douce(4.0, 5.7, t), douce(9.25, 10.5, t); z = zoom(mix(1.0, 1.05, _f(0, 4, t)), mix(.94, 1.0, _f(5, 9.6, t)), a); z = zoom(z, 4.6, b)
    li = a*(1-douce(7.95, 9.0, t)); z *= 1+.42*li; cx, cy = mix(mix(540, 1240, a), FX, b)+40*li, mix(mix(700, 812, a), FY+166, b)+150*li
    s = R(-600, -300, 2600, SOL, c(VN, LIL))+papier(-540, 2400, -300, SOL, c('#2d1a57', '#bda4ef'))
    # la clarté d'une autre fenêtre glisse sur le mur : lune, puis matin
    x = mix(250, -760, j)+t*9; s += clip(f'M-600 -300H2600V{SOL}H-600Z', p(poly([(x, -40), (x+640, -140), (x+760, SOL), (x+120, SOL)]), c(V, PAP))+p(poly([(x+300, -100), (x+330, -104), (x+450, SOL), (x+420, SOL)]), c(VN, LIL))+p(poly([(x+44, 340), (x+696, 300), (x+700, 332), (x+48, 372)]), c(VN, LIL)))
    s += R(-600, SOL-46, 2600, SOL, c(VF, PAP))+R(-600, SOL, 2600, 1500, c(INK, V))
    for i in range(-3, 14): s += tr(f'M{i*190} {SOL}L{i*300-600} 1400', c(VN, VF), 5)
    s += g(f'translate(540 {SOL}) scale(.42)', lit(t, 0, 1, dormeur=t < 4.35, c1=LIL))
    # la fenêtre, le jardin, les rideaux
    if a > 0:
        J = round(j, 2); s += R(FX-196, FY-26, FX+196, SOL, c(VF, PAP))+clip(f'M{FX-170} {FY}H{FX+170}V{SOL}H{FX-170}Z', g(f'translate({FX} {FY})', paysage(J)+g('scale(.32)', oiseaux(t, [(-300, 420, .9), (-160, 330, .7), (80, 400, .6)], 8, 40, GN))))
        s += p(poly([(FX-170+190*ou*0, SOL), (FX+170, SOL), (FX+170+260*ou, 1200), (FX-170-260*ou, 1200)]), PAP, op=round(.9*ou*j, 3))
        for d in (-1, 1): s += p(poly([(FX+d*170, FY), (FX+d*132, FY+26), (FX+d*132, SOL-10), (FX+d*170, SOL)]), G, op=.5*ou)+tr(f'M{FX+d*132} {FY+26}V{SOL-10}M{FX+d*151} {FY+250}V{FY+250}', PAP, 7, ou)
        s += tringle(FX-250, FX+250, FY-58)
        for d in (-1, 1): s += rideau(FX+d*215, FX+d*mix(5, 150, ou), FY-52, SOL-8, t+d, V, VF, vent=-d*(mix(7, 42, ou)+20*math.exp(-((t-8.7)/.35)**2))*(1-.3*b))
    r = g(f'translate(540 640) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})', s)
    # le premier plan : la table, plus près de nous
    zf = z**1.7 if b else z; dx = (cx-540)*.12
    av = R(-900, 1092, 3200, 2600, c(INK, VF))+R(-900, 1092, 3200, 1106, c(VF, V))
    for i, y in enumerate((1150, 1215, 1300, 1395, 1500)): av += tr(f'M-900 {y}H{400+i*90}M{560+i*70} {y+16}H3200', c(VN, INK), 5, .7)
    u = niveau(t)
    if seul: return fond(INK)+r+g(f'translate(540 640) scale({zf:.4f}) translate({-cx-dx:.1f} {-cy-b*60:.1f})', av)
    av += p(f'M380 1150C300 1160 100 1200 -60 1260H300C480 1230 640 1190 700 1150Z', c('#100c14', INK), op=.6)
    av += g(f'translate(540 1150)', carafe(u, t, j, houle=.4+.6*(1-_f(3, 3.6, t))+j*.0))
    av += g('translate(1385 1282)', p('M-392 8L-318 -176L-420 -120L-470 40L300 60Z', INK, op=.35)+journal(t, j))+g('translate(1900 1150)', encrier(t))
    return fond(INK)+r+g(f'translate(540 640) scale({zf:.4f}) translate({-cx-dx:.1f} {-cy-b*60:.1f})', av)


# ------------------------------------------------------------ 9 : quelqu'un s'assoit sur sa poitrine… et l'étrangle
def plan9(t):
    t0 = 23.26; sol = 1110; fx, fy, k = 800, 1110-955, 1.29
    sag = max(0, sort(24.28, 24.62, t)*1.0+amorti(t-24.6, .13, 5, 15)); pin = rampe(25.62, 26.02, t)*(1-rampe(26.42, 26.62, t)); fer = douce(26.36, 27.05, t)
    ouv = mix(168, 9, fer); s = R(-300, -300, 1400, sol, '#3a1c7c')+papier(-270, 1400, -300, sol, '#4b2a96', 155, 1.29)
    # fenêtre : la nuit, la lune
    s += R(fx-252, fy-34, fx+252, sol, VF)+clip(f'M{fx-219} {fy}H{fx+219}V{sol}H{fx-219}Z', g(f'translate({fx} {fy}) scale({k})', paysage(0.))+el(fx+46-6*(t-t0), fy+170-5*(t-t0), 96, 96, PAP))
    s += R(fx-8, fy, fx+8, sol, INK)+R(fx-219, fy+330, fx+219, fy+344, INK)
    s += R(-300, sol-58, fx-252, sol, VF)+R(fx+252, sol-58, 1400, sol, VF)+R(-300, sol, 1400, 1700, INK)
    # la lune sur le plancher, coupée par le rideau
    w = ouv; L = lambda x: poly([(fx-w+x, sol), (fx+w+x, sol), (fx+w*2.1-420, 1500), (fx-w*2.1-420, 1500)])
    s += p(L(0), V)
    for i in range(-4, 9): s += tr(f'M{fx+i*120} {sol}L{fx-180+i*210} 1500', VN, 6)
    if fer: s += R(fx+12, fy, fx+48, sol, PAP, round(fer**3, 3))
    s += tringle(fx-330, fx+330, fy-74)
    s += rideau(fx-280, fx+30*fer-mix(150, 7, fer), fy-66, sol-8, t, V, VF, vent=-12*(1-pin), pince=pin, xp=fx-205+3*S(47*t)*pin, yp=560, pas=2)
    s += rideau(fx+280, fx+30*fer+mix(150, 7, fer), fy-66, sol-8, t+1.4, V, VF, vent=10, pas=2)
    # le lit
    b = 7*math.exp(-max(0, t-24.45)*6)*S((t-24.45)*30) if t > 24.45 else 0
    br = rampe(25.55, 25.95, t)*(1-rampe(26.45, 26.85, t))
    s += p(f'M98 {sol+36}L760 {sol+36}L630 {sol+120}H8Z', '#0d0a11', op=.8)
    s += g(f'translate(446 {sol+44+b:.1f}) scale(.71)', lit(t, 0, 1, c1=LIL, sag=sag, lever=sag, bras=br))
    z = mix(1.0, 1.07, _f(t0, 27.26, t)); s = g(f'translate(540 700) scale({z:.4f}) translate(-540 -700)', s)
    n = fer*.72
    if n:
        X = 540+(fx+30*fer-540)*z; e = mix(168, 8, fer)*z+2; s += p(f'M-10 -10H1090V1400H-10ZM{X-e:.1f} {700+(fy-700)*z:.1f}V{700+(sol-700)*z:.1f}H{X+e:.1f}V{700+(fy-700)*z:.1f}Z', '#120b20', op=round(n, 3)).replace('<path ', '<path fill-rule="evenodd" ')
    return s


# ------------------------------------------------------------ 26 : une ombre sans personne, entre lui et la glace
def flamme(x, y, t, a):
    v = 5*S(17*t)+3*S(29*t); return g(f'translate({x:.1f} {y:.1f}) rotate({a+v*.6:.1f})', p(f'M0 4C-24 -8 -20 -38 0 {-78-v}C20 -38 24 -8 0 4Z', PAP)+p('M0 2C-10 -6 -9 -20 0 -40C9 -20 10 -6 0 2Z', V))


def onde(t, d, x, y, r, c, duree=1.1, w=6, e=.27):
    """Le pas du Horla : trois ronds qui s'ouvrent au sol, comme sur l'eau. r : le rayon final."""
    s = ''
    for i in range(3):
        u = _f(d+i*.16, d+i*.16+duree, t)
        if 0 < u < 1: a = r*(.10+.90*(1-(1-u)**2.2))*(1-.22*i); s += el(x, y, a, a*e, 'none', c, w*(1-.55*u), round(min(1, u*8)*(1-u)**.8, 3))
    return s


def bras_bougie(x, y, t, f, k=1.55, chute=0., tour=0., lisere=0.):
    """Son bras depuis le bord gauche, le bougeoir à la main : les doigts dessous, le pouce sur le bord. L'origine : le dessus du bougeoir. lisere : un trait, quand la main passe devant son reflet noir."""
    s = g(f'translate(0 {chute:.1f}) rotate({tour:.1f} 0 -30)', p('M-52 -2H52L38 18H-38Z', INK)+tr('M-46 -2H46', LIL, 4)+R(-14, -74, 14, 0, PAP)+R(4, -74, 14, 0, LIL)+tr('M0 -74V-88', INK, 5)+g('translate(0 -84) scale(1.05)', flamme(0, 0, t, f)))
    MA = poly(lissage([(-120, 16, 1), (-220, 20), (-440, 26, 1), (-440, 200, 1), (-240, 140), (-120, 96, 1)], 8))
    m = p(MA, INK)+p(poly(lissage([(-120, 74, 1), (-230, 104), (-440, 148, 1), (-440, 200, 1), (-240, 140), (-120, 96, 1)], 8)), OMB)+tr('M-190 26C-200 46 -200 66 -192 84M-216 28C-228 50 -228 74 -218 96', VF, 4.5)
    m += p('M-98 22C-108 18 -118 17 -127 17C-131 42 -131 70 -127 96C-117 95 -107 92 -98 88C-101 66 -101 44 -98 22Z', PAP)+p('M-99 68C-108 73 -119 76 -128.500 76L-127 96C-117 95 -107 92 -98 88Z', '#a98aee')+tr('M-127 17C-131 42 -131 70 -127 96', INK, 3)+el(-114, 36, 4.6, 4.6, V)
    PA = poly(lissage([(-102, 30, 1), (-84, 25), (-62, 20), (-38, 20), (-24, 40), (-30, 72), (-58, 84), (-84, 84), (-102, 80, 1)], 8))
    DO = [(29, -44, 36, 9.6), (45.5, -46, 30, 9.6), (61, -48, 19, 9.2), (75, -50, 4, 8.2)]; bout = lambda y, a, b, w: poly(lissage([(a-16, y-w, 1), (b-14, y-w), (b-2, y-w*.7), (b+3, y+w*.05), (b-3, y+w*.8), (b-16, y+w), (a-16, y+w, 1)], 8))
    pc, b_ = effile([(-86, 36), (-58, 2), (-20, -11)], (13, 11, 9, 6.6))
    o = ''.join(tr(q, TRT, 6, round(lisere, 2)) for q in (MA, PA, pc, *(bout(*d) for d in DO))) if lisere > .01 else ''
    m += p(PA, INK)+''.join(p(bout(*d), INK) for d in DO)+p(poly(lissage([(-102, 62, 1), (-80, 68), (-54, 72), (-20, 76), (-4, 80), (-28, 84), (-58, 85), (-84, 84), (-102, 80, 1)], 8)), OMB)
    m += ''.join(tr(f'M{b-9} {y+w-1:.1f}C{b-26} {y+w+.5:.1f} {a+22} {y+w:.1f} {a+6} {y+w-1:.1f}', TRT, 2.8) for y, a, b, w in DO[:-1])
    return g(f'translate({x:.1f} {y:.1f}) scale({k})', o+s+m+p(pc, INK)+el(*b_, b_[2], INK)+tr('M-58 15C-50 6 -42 1 -32 -1', TRT, 2.8))


def plan26(t):
    t0 = 62.18; pv = rampe(61.97, 63.0, t); sol = 1090; la = rampe(62.7, 63.7, t); v = S(2.4*t); ZA = 1+.05*(61.98-59.7)/2.48; mx, my, ks = mix(540-240*ZA, 322, pv), mix(680+330*ZA, 742, pv), mix(1.55*ZA, 1.3, pv); lc = 1150*_f(64.93, 65.3, t)**2; fxy = (mx, my-98*ks+lc)                      # il lâche la bougie : la lumière tombe avec elle
    tr_ = 1+.018*S(11*t)+.012*S(23*t)
    s = fond(VN)+papier(-270, 1400, -300, sol, teinte(VN, '#2d1a57', pv), 155, 1.29)
    halo = lambda r, c, m: clip(rond(fxy[0], fxy[1], max(1, r*tr_*pv**.8)), clip(f'M-300 -300H1400V{sol}H-300Z', R(-300, -300, 1400, sol, c)+papier(-270, 1400, -300, sol, m, 155, 1.29)))
    s += halo(720, VF, '#5a30b0')+halo(500, V, '#8f5bec')+halo(265, LIL, '#bda4ef')
    sm, s = s, ''                                          # le plancher monte pendant que la pièce tourne
    s += R(-300, sol, 1400, 1700, INK)+clip(f'M-300 {sol}H1400V1700H-300Z', el(mx+40, sol, 620*tr_, 190, VF)+el(mx+40, sol, 380*tr_, 120, V))
    for i in range(-5, 12): s += tr(f'M{mx+i*110} {sol}L{mx+i*260} 1500', VN, 6)
    s += R(-300, sol-58, 1400, sol, VF)+R(-300, sol-62, 1400, sol-56, INK)
    s = sm+(g(f'translate(0 {360*(1-pv):.1f})', s) if pv < 1 else s)
    # la lumière s'arrête net : une nuit verte avance de la glace vers lui. Aucune forme, seulement ce qui manque
    bo = mix(1240, 512, douce(62.45, 64.75, t))+5*v
    B = [(bo+46*math.exp(-((y-330)/260)**2)*-1+30*S(y/170+1.3*t)*.35+(y-700)*.02, y) for y in range(-60, sol+1, 30)]; e = B[-1][0]
    s += clip(poly(B+[(1500, sol), (1500, -60)]), R(-300, -300, 1400, sol, GN)+papier(-270, 1400, -300, sol, GF, 155, 1.29)+R(-300, sol-62, 1400, sol, '#0c2b2d'))
    s += clip(poly([(e, sol), (1500, sol), (1500, 1500), (e-150, 1500)]), R(-300, sol, 1400, 1600, '#0c2b2d')+''.join(tr(f'M{mx+i*110} {sol}L{mx+i*260} 1500', GN, 6) for i in range(-5, 12)))
    s += fil(B, G, 5, .55)
    for x, y, d in ((800, 1236, 62.95), (640, 1186, 63.4), (478, 1240, 63.85), (330, 1192, 64.3)): s += onde(t, d, x, y, 150, G, 1.35, 7)   # un pas, sans pied : le plancher fait un rond, comme de l'eau
    # l'armoire à glace, de profil : la glace n'est qu'un trait de lumière
    # Elle vient du plan 25, de face, et pivote : la vitre s'amincit, le flanc apparaît.
    zq = lambda x, y: (540+(x-540)*ZA, 680+(y-680)*ZA); F0 = [zq(120, 80), zq(960, 80), zq(960, 1240), zq(120, 1240)]; F1 = [(755, 20), (860, -49), (860, 1085), (755, 992)]
    TL, TR, BR, BL = Q4 = [(mix(a[0], b[0], pv), mix(a[1], b[1], pv)) for a, b in zip(F0, F1)]; m, n = mix(48, 21, pv), mix(48, 36, pv)
    cad = lambda e_: poly([(TL[0]-m*e_, TL[1]-n*e_), (TR[0]+m*e_*.6, TR[1]-n*e_), (BR[0]+m*e_*.6, BR[1]+n*e_), (BL[0]-m*e_, BL[1]+n*e_)])
    ax = 862; fl = p(f'M{ax} {sol+40}V300H{ax+400}V{sol+40}Z', INK)+R(ax, sol-20, ax+400, sol+46, INK)+tr(f'M{ax+46} 360H{ax+400}M{ax+46} 360V{sol-60}H{ax+400}', VF, 7)+tr(f'M{ax+80} 396V{sol-96}', VN, 7)
    s += g(f'translate({TR[0]+m*.6:.1f} {sol+46}) scale({1.5*max(.001, pv):.4f} 1.5) translate({-ax} {-sol-46})', fl)
    s += p(cad(1), INK)+(tr(cad(.5), V, 7, round(1-pv, 3)) if pv < 1 else '')
    xa, xb = TL[0], TR[0]; w_ = xb-xa; vit = p(poly(Q4), teinte(LIL, GF, la))+p(f'M{xa:.1f} 366L{xb:.1f} 156V486L{xa:.1f} 666Z', teinte(PAP, G, la))+R(xa-4, sol-140, xb+4, sol+80, teinte(VF, GN, la))
    o = 1-rampe(.35, .9, pv)
    if o > 0:
        from lot3 import reflet
        M = f'matrix({(TR[0]-TL[0])/840:.5f} {(TR[1]-TL[1])/840:.5f} {(BL[0]-TL[0])/1160:.5f} {(BL[1]-TL[1])/1160:.5f} 0 0) translate(-120 -80)'
        vit += g('', g(f'translate({TL[0]:.2f} {TL[1]:.2f})', g(M, reflet(t)+p('M120 760L960 250V420L120 930Z', PAP, op=.10)+p('M120 980L960 470V520L120 1030Z', PAP, op=.10))), round(o, 3))
    s += clip(poly(Q4), vit)
    # lui
    f = 2*S(2*t)*(1-la)+mix(0, -36, rampe(62.9, 63.5, t))+6*v*la; rec = -34*rampe(62.95, 63.7, t); tb = 2.2*S(13*t)*la      # la flamme se couche vers lui, le bras recule
    s += bras_bougie(mx+rec, my+mix(4*S(2.1*t)+3*S(13*t), 5*v, pv)+tb, t, f, ks, lc/1.3, 70*_f(64.93, 65.28, t), 1-pv)
    z = mix(1.0, 1.05, rampe(62.6, 65.6, t)); return fond(INK)+g(f'translate(560 720) scale({z:.4f}) translate(-560 -720)', s)


# les pas dans la cendre : 30
def empreinte(x, y, a, k, c, e=.62, r=1.):
    return g(f'translate({x:.1f} {y:.1f}) scale({k:.3f} {k*e:.3f}) rotate({a:.1f})', p(poly(lissage([(-46*r, -10), (-40*r, 14), (-8, 12), (24*r, 24), (50*r, 12), (52*r, -12), (22*r, -24), (-10, -12), (-34*r, -18)], 8)), c)+(''.join(el(66-abs(q)*3-(5 if q > 1 else 0), q*10, 8 if q > -2 else 11, 5.5 if q > -2 else 8, c) for q in (-2, -1, 0, 1, 2)) if r > .4 else ''))


def dessin(t):
    if t < 10.4: return plan12(t)
    if 23.2 <= t < 27.3: return plan9(t)
    return plan26(t)


PASSAGES = ((0, 10.4), (23.26, 27.26), (62.18, 65.28))
if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    if A: rendre(dessin, OUT, 0, 0, instants=A)
    else:
        for a, b in PASSAGES: rendre(dessin, OUT, a, b)
