"""Germinal : palette, lampes, feux, foule, Étienne. Tout tourne autour de trois points rouges qui ne bougent pas (A, B, C)."""
import math, random, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]/'outils'))
from affiche import *
from affiche import W, H
from marche import de_dos

# noir charbon, du plus profond au gris de houille ; rouge lampe, de la nuit à la flamme
K0, K1, K2, K3, K4, K5, K6 = '#0c0c10', '#15151b', '#1f2028', '#2c2f3a', '#3c414e', '#555c6c', '#7d8594'
R0, R1, R2, R3, R4, R5, R6 = '#1d1013', '#341516', '#5a1e19', '#93301f', '#d9482f', '#f0804a', '#ffdba6'
PAPIER = '#eeece4'
A, B, C = (390, 580), (540, 580), (690, 580)                     # les trois feux, puis trois lampes : jamais ailleurs


def irreg(x, y, rx, ry, graine=0, n=22, k=.035):
    r = random.Random(graine); ph = [r.uniform(0, 6.28) for _ in range(3)]
    f = lambda a: 1+k*(math.sin(2*a+ph[0])+.7*math.sin(3*a+ph[1])+.5*math.sin(5*a+ph[2]))
    return poly(lissage([(x+rx*f(i/n*math.tau)*math.cos(i/n*math.tau), y+ry*f(i/n*math.tau)*math.sin(i/n*math.tau)) for i in range(n)], 6))


def lueur(x, y, rayons, couleurs, aplat=1., graine=0):
    """Une lueur : des anneaux découpés, sans dégradé."""
    return ''.join(p(irreg(x, y, r, r*aplat, graine+i), c) for i, (r, c) in enumerate(zip(rayons, couleurs)))


def lampe(x, y, h=84, allumee=True, halo=0, graine=0):
    """Lampe de mineur : crochet, chapeau, tamis, verre, réservoir. (x, y) est la flamme ; h la hauteur du corps."""
    e = h/84; s = ''
    if halo: s += el(x, y, halo, halo*1.05, R3, op=.30)+el(x, y, halo*.66, halo*.7, R4, op=.34)
    c = [tr('M-9 -47Q0 -70 9 -47', K6 if allumee else K5, 4), p('M-13 -49H13L16 -41H-16Z', K5), p('M-11 -41H11V-16H-11Z', K3)]
    c += [tr(f'M{u} -40V-17', K5, 1.6) for u in (-6, 0, 6)]
    c += [p('M-17 -16H17V-11H-17Z', K5), p('M-14 -11H14L15 14H-15Z', R4 if allumee else K2)]
    if allumee: c += [p('M-9 -8H9L10 12H-10Z', R5), p('M0 -9Q8 1 5 8Q0 14 -5 8Q-8 1 0 -9Z', R6)]
    c += [p('M-18 13H18V19H-18Z', K5), p('M-16 19H16L17 34H-17Z', K4), p('M6 19H16L17 34H8Z', K2), p('M-19 33H19V38H-19Z', K5)]
    return s+g(f'translate({x} {y}) scale({e})', ''.join(c))


def brasier(x, y, e=1., vent=1.):
    """Corbeille de fonte pleine de houille ; la flamme est couchée par le vent. (x, y) est le cœur du feu."""
    v = 16*vent
    s = el(0, 0, 70, 62, R3, op=.28)+el(2, 0, 47, 43, R4, op=.35)
    s += p(poly(lissage([(-23, 14), (-20, -10), (-9+v*.3, -26), (v*.9, -52, 1), (6+v*.5, -26), (17+v*1.4, -36, 1), (21+v*.2, -8), (23, 14)], 7)), R4)
    s += p(poly(lissage([(-15, 14), (-12, -6), (v*.45, -30, 1), (9+v*.1, -10), (15, 14)], 7)), R5)+p(poly(lissage([(-8, 14), (-5, 0), (v*.2, -13, 1), (6, 2), (8, 14)], 6)), R6)
    s += p('M-27 10H27L20 40H-20Z', K0)+''.join(tr(f'M{u} 13L{u*.76:.1f} 37', R4, 3.4) for u in (-19, -9.5, 0, 9.5, 19))+tr('M-25 25H25', K0, 4)+tr('M-28 10H28', K1, 6)
    s += tr('M-17 40L-25 66M17 40L25 66M0 40V64', K0, 5)
    return g(f'translate({x} {y}) scale({e})', s)


# ------------------------------------------------------------ Étienne, de dos : casquette, veste courte, paquet noué
def etienne(x, sol, taille, cycle=.29, m=0., noir=K0, filet=R4, cote=1, paquet=True, bras_leve=None, larg=3.2):
    """bras_leve : (dx, dy) de la main, dans l'unité du modèle (homme de 138)."""
    e = taille/138; J, (dx, _, _, ep, bal) = de_dos(cycle, m, noir, 1.05)
    veste = poly(lissage([(-6, -114), (-13.5, -110.5), (-16.4, -103), (-14.4, -84), (-13.4, -64), (-14.4, -51, 1), (14.4, -51, 1), (13.4, -64), (14.4, -84), (16.4, -103), (13.5, -110.5), (6, -114)], 7))
    tete = poly(lissage([(-5.4, -112, 1), (-6, -119), (-7.6, -124), (-7.4, -131), (7.4, -131), (7.6, -124), (6, -119), (5.4, -112, 1)], 6))
    casq = poly(lissage([(-9.6, -128.4, 1), (-10.6, -133), (-7, -138), (1, -139.4), (8.5, -137.4), (10.8, -132.6), (9.6, -128.4, 1)], 7))
    def manche(sg, main=None):
        E = (sg*12.8, -105)
        if main: M_ = main; Cd = ((E[0]+M_[0])/2+sg*4.2, (E[1]+M_[1])/2+6.5)
        elif sg < 0 and paquet: Cd, M_ = (-18, -84), (-16, -65)
        else: Cd, M_ = (sg*18.4, -84), (sg*18.6+2*bal, -63)
        if main:                                                   # bras levé : deux segments qui s'affinent, la main sur le crochet
            q = lambda a, b, ra, rb: (lambda n: poly([(a[0]+n[0]*ra, a[1]+n[1]*ra), (b[0]+n[0]*rb, b[1]+n[1]*rb), (b[0]-n[0]*rb, b[1]-n[1]*rb), (a[0]-n[0]*ra, a[1]-n[1]*ra)]))((lambda L: (-(b[1]-a[1])/L, (b[0]-a[0])/L))(math.hypot(b[0]-a[0], b[1]-a[1])))
            return p(q(E, Cd, 5.2, 4.1), noir)+el(Cd[0], Cd[1], 4.1, 4.1, noir)+el(E[0], E[1], 5.2, 5.2, noir)+p(q(Cd, M_, 4.1, 2.9), noir)+el(M_[0], M_[1], 3.7, 3.4, noir)
        return p(poly(lissage([(E[0]-4.2, E[1]-1), (Cd[0]-3.9, Cd[1]), (M_[0]-3.6, M_[1], 1), (M_[0]+3.6, M_[1], 1), (Cd[0]+3.9, Cd[1]), (E[0]+4.6, E[1]-1)], 6)), noir)+el(M_[0], M_[1]+(2.6 if not main else -2), 3.4, 3.7, noir)
    corps = manche(-1)+manche(1, bras_leve)+p(veste, noir)+p(tete, noir)+p(casq, noir)
    if paquet: corps += p(poly(lissage([(-24.5, -64), (-24, -55.5), (-17, -52), (-10, -55), (-10, -63), (-17, -67)], 6)), noir)+p('M-18 -66L-22 -72L-17 -69L-13 -73L-15 -66Z', noir)
    fig = J+g(f'translate({dx:.2f} 0)', corps); s = g(f'translate({x} {sol}) scale({e})', fig)
    if filet:                                                      # le filet : la même silhouette, décalée, derrière
        s = g(f'translate({x+cote*larg*.75:.1f} {sol-larg*.55:.1f}) scale({e})', fig.replace(noir, filet))+s
    return s


# ------------------------------------------------------------ la foule, de dos : chacun sa coiffe, sa taille, son outil
def dos(r, t, noir, filet, larg, outil=None, genre=None):
    """Un mineur de dos, pieds à (0, 0), t = taille : coiffe, veste, jambes ; ou bonnet, fichu et jupe."""
    e = t/138; l = r.uniform(.92, 1.12); genre = genre or r.choice('ccccbbbbffn'); pen = r.uniform(-3, 3); o = r.uniform(1.6, 3.4)
    if genre == 'f':
        corps = p(poly(lissage([(-5, -114), (-11.5*l, -109), (-15*l, -99), (-17.5*l, -80), (-18*l, -68, 1), (-13*l, -66, 1), (-14.5*l, -44), (-19*l, -9, 1), (19*l, -9, 1), (14.5*l, -44), (13*l, -66, 1), (18*l, -68, 1), (17.5*l, -80), (15*l, -99), (11.5*l, -109), (5, -114)], 6)), noir)
        corps += p('M-10 -10h8V1h-9ZM2 -10h8l1 11h-9Z', noir)
    else:
        q = r.uniform(-1.5, 2); corps = p(poly(lissage([(-5, -114), (-12.5*l, -110.5), (-16.4*l, -102), (-14.4*l, -84), (-13.4*l, -62), (-14.4*l, -47, 1), (14.4*l, -47, 1), (13.4*l, -62), (14.4*l, -84), (16.4*l, -102), (12.5*l, -110.5), (5, -114)], 6)), noir)+''.join(p(poly(lissage([(sg*9*l, -107), (sg*15.6*l, -105), (sg*20.4*l, -84), (sg*(20+q)*l, -60), (sg*(18.4+q)*l, -53), (sg*(15.6+q)*l, -55), (sg*15.8*l, -83), (sg*11*l, -96)], 5)), noir) for sg in (-1, 1))
        corps += p(f'M{-13.5*l:.1f} -54H-.6L{-o:.1f} -4H{-o-8:.1f}ZM{13.5*l:.1f} -54H.6L{o:.1f} -4H{o+8:.1f}Z', noir)+p(f'M{-o-9:.1f} -5H{-o+.6:.1f}V1.4H{-o-9.6:.1f}ZM{o-.6:.1f} -5H{o+9:.1f}L{o+9.6:.1f} 1.4H{o-.6:.1f}Z', noir)
    tete = poly(lissage([(-5.4, -110, 1), (-6, -119), (-7.8, -124), (-7, -133), (0, -136), (7, -133), (7.8, -124), (6, -119), (5.4, -110, 1)], 6))
    if genre == 'c': co = poly(lissage([(-10, -127.6, 1), (-11, -133), (-6, -138.6), (3, -139.6), (10, -136), (10.6, -131.5), (9.6, -127.6, 1)], 6))
    elif genre == 'b': co = poly(lissage([(-12.6, -125.5, 1), (-12, -128), (-9, -129.2), (-8.6, -135), (0, -139.6), (8.6, -135), (9, -129.2), (12, -128), (12.6, -125.5, 1)], 6))
    elif genre == 'f': co = poly(lissage([(-6.5, -117, 1), (-9.6, -122), (-9.4, -131), (-3, -137.5), (4, -137), (9.4, -131), (9.6, -122), (6.5, -117, 1), (3, -118.5, 1), (5, -111, 1), (0, -116, 1), (-5, -111, 1), (-3, -118.5, 1)], 5))
    else: co = poly(lissage([(-8, -126), (-8.4, -134), (-2, -138.6), (6, -137), (8.6, -131), (8, -125)], 6))
    fig = corps+g(f'rotate({pen:.1f} 0 -112)', p(tete, noir)+p(co, noir)); s = ''; ep = 17*l
    if outil == 'pic': s += g(f'translate({ep:.1f} -92) rotate({r.uniform(4, 14):.1f})', tr('M0 34V-62', noir, 3.4)+p('M-21 -55Q0 -70 21 -53Q0 -62 -21 -55Z', noir))
    if outil == 'barre': s += g(f'translate({ep:.1f} -92) rotate({r.uniform(-9, 12):.1f})', tr('M0 34V-60', noir, 3.6))
    if outil == 'pelle': s += g(f'translate({-ep:.1f} -92) rotate({r.uniform(-14, -3):.1f})', tr('M0 34V-46', noir, 3.4)+p('M-6 -44H6L6.6 -58Q0 -66 -6.6 -58Z', noir))
    fig = s+fig
    return g(f'translate(0 {-larg:.2f}) scale({e:.4f})', fig.replace(noir, filet))+g(f'scale({e:.4f})', fig)
