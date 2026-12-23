"""Livre 7 · lot 1, plans 1 à 6 (0 à 17,8 s), en temps absolu de la voix.
1 → 2 la pupille s'ouvre sur la ville · 2 → 3 on entre par sa fenêtre · 3 → 4 on entre dans l'écran, qui le filme · 4 → 5 la ligne de l'écran devient les archives
5 → 6 le journal monte vers nous · 6 → 7 l'ombre de l'effacé grandit.   PYTHONPATH=outils python3 livres/07-orwell-1984/affiche/lot1.py [instants…]"""
import sys
from functools import lru_cache
import numpy as np
from shapely.geometry import Polygon, Point
from commun import *
from commun import _pts
from facade import facade, EMB, KE, _c
from affiche import _f
S, C = math.sin, math.cos
OUT = 'out/orwell-1984'
import presse as PR
MOT = MOTIFS+'<defs>'+''.join(_pts(f'n{k}', NO, 11, r) for k, r in enumerate((1.8, 2.9, 4.1)))+_pts('sc', '#0e2024', 9, 2.6)+'<pattern id="ba" width="12" height="9" patternUnits="userSpaceOnUse"><rect width="12" height="3" fill="#10474d"/></pattern><pattern id="mo" width="13" height="13" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><circle cx="6" cy="6" r="2.6" fill="#8f958d"/></pattern></defs>'+PR.DEFS



def Q(*P): return poly([a[:2] for a in P])
def cadre(x, y, w, h): return f'M{x:.1f} {y:.1f}h{w:.1f}v{h:.1f}h{-w:.1f}Z'
def trou(ext, inte): return p(ext+inte, NO).replace('<path ', '<path fill-rule="evenodd" ')


# ------------------------------------------------------------ 1 : l'œil
@lru_cache(None)
def iris_():
    r = random.Random(2); s = el(0, 0, 306, 306, NO)+el(0, 0, 292, 292, TF)+el(0, 0, 262, 262, TU)
    for i in range(96):
        a = i*math.tau/96+r.uniform(-.02, .02); r0, r1 = r.uniform(150, 175), r.uniform(214, 284); w = r.uniform(.010, .024)
        s += p(f'M{r0*C(a-w):.1f} {r0*S(a-w):.1f}L{r1*C(a):.1f} {r1*S(a):.1f}L{r0*C(a+w):.1f} {r0*S(a+w):.1f}Z', r.choice([TC, TC, TN, TF, PA]))
    return s+''.join(el(230*C(a), 230*S(a), 5, 5, TN) for a in np.linspace(.3, 6.2, 11))
def oeil(ou, r, dedans, t, fixe=0.):
    """ou : ouverture des paupières ; r : rayon de la pupille ; dedans : ce qu'on y voit, en coordonnées de l'œil."""
    haut = lambda k: [(-10, mix(800, 742, k)), (170, mix(838, 520, k)), (390, mix(862, 352, k)), (600, mix(864, 318, k)), (830, mix(842, 400, k)), (1000, mix(806, 560, k)), (1100, mix(780, 650, k))]
    bas = [(1100, mix(780, 760, ou)), (930, mix(822, 870, ou)), (720, mix(858, 946, ou)), (500, mix(866, 958, ou)), (260, mix(850, 900, ou)), (90, mix(822, 826, ou))]
    H = lissage([(-60, mix(790, 770, ou), 1)]+haut(ou)+[(1150, mix(770, 670, ou), 1)], 10)[:-9]; B_ = lissage([(1150, mix(770, 670, ou), 1)]+bas+[(-60, mix(790, 770, ou), 1)], 10)[:-9]
    f = poly(H+B_[1:-1]); s = fond(TN)
    s += p('M-10 -10H1100V250C820 60 360 40 -10 420Z', '#0c363b')+p('M-10 1400V980C240 1150 800 1180 1100 960V1400Z', '#0c363b')
    for k, (y0, e) in enumerate(((250, 1), (140, 2), (20, 3))): s += p(f'M-10 {y0+230}C250 {y0-60} 800 {y0-110} 1100 {y0+170}V{y0+60}C800 {y0-230} 250 {y0-180} -10 {y0+110}Z', f'url(#c{3-k})')
    for k, y0 in enumerate((1010, 1100, 1190)): s += p(f'M-10 {y0-30}C260 {y0+120} 800 {y0+130} 1100 {y0-60}V{y0+30}C800 {y0+220} 260 {y0+210} -10 {y0+60}Z', f'url(#c{3-k})')
    # le sourcil et le pli de la paupière
    s += p(f'M60 {330-46*ou:.0f}C300 {110-60*ou:.0f} 700 {80-60*ou:.0f} 1060 {290-50*ou:.0f}C760 {170-60*ou:.0f} 340 {200-60*ou:.0f} 60 {330-46*ou:.0f}Z', NO)
    pl = [(x, y-mix(120, 74, ou)-.02*abs(x-560)) for x, y in H[4:-6]]; s += fil(pl, NO, 9)+fil([(x, y+190) for x, y in B_[14:-16]], '#0a2b30', 7)
    q = p(f, PO)+p(f, 'url(#mo)', op=.0)
    vx = 540+16*S(2.1*t)*ou*(1-fixe); q += p('M-60 620C200 760 300 900 420 1000H-60Z', '#b7bcb2')+p('M1150 560C940 700 820 860 700 1000H1150Z', '#b7bcb2')
    q += g(f'translate({vx:.1f} 640)', iris_())+el(vx, 640, r+12, r+12, NO)+clip(rond(vx, 640, r), g(f'translate({vx-540:.1f} 0)', dedans))
    q += p(f'M{vx-196:.0f} 500a62 46 -24 1 0 118 -52a62 46 -24 1 0 -118 52Z', PA, op=mix(1, 0, _f(170, 230, r)))
    q += p(poly(H+[(x, y+70) for x, y in H[::-1]]), NO, op=.42)+p(poly(H+[(x, y+112) for x, y in H[::-1]]), 'url(#n1)', op=.7)       # l'ombre de la paupière
    s += clip(f, q)+p(poly([(x, y-20*S(math.pi*i/len(H))) for i, (x, y) in enumerate(H)]+[(x, y+9) for x, y in H[::-1]]), NO)+fil(B_, NO, 9)
    for i in range(15):                                         # les cils suivent la paupière
        x, y = H[int(mix(9, len(H)-10, i/14))]; a = mix(-1.0, 1.0, i/14); l = 66+30*S(math.pi*i/14); b = mix(1, -1, ou); x2, y2 = x+l*S(a)*.95, y+l*C(a)*b*.9
        s += p(f'M{x-12:.0f} {y+2:.0f}Q{mix(x, x2, .45):.0f} {mix(y, y2, .8):.0f} {x2:.0f} {y2:.0f}Q{mix(x, x2, .7)+7:.0f} {mix(y, y2, .55):.0f} {x+12:.0f} {y+2:.0f}Z', NO)
    return s


# ------------------------------------------------------------ 4 : la chambre vue depuis l'écran
F4, HY = 900, 600
def V4(x, y, z): return 540+F4*x/z, HY-F4*(y-1.55)/z
def face(k=0, lum=TC):
    """Winston de face, à contre-jour : pas de traits. k : il baisse la tête."""
    s = winston(cheveux=NO)[:-0 or None]
    s += g(f'translate(0 {10*k:.1f}) rotate({3*k:.1f} 0 -320)', el(-1, -350, 29, 37, NO)+p('M-31 -356C-38 -398 -14 -404 4 -402L16 -410L16 -399C32 -394 36 -376 31 -352C28 -372 14 -380 -4 -378C-18 -376 -28 -370 -31 -356Z', PA))
    return s+tr('M-26 -318L0 -286L26 -318M0 -286V-200', '#39404d', 5)+tr('M-50 -262H-18V-232H-50Z', '#39404d', 4)
def baisse(t): return rampe(10.56, 10.95, t)*(1-sort(11.25, 11.55, t))
def chambre(t, soleil=0., lune=1., jour=0., bas=0.):
    """jour : 0 nuit, 1 plein jour ; soleil et lune : trajet dans la fenêtre, de 0 à 1."""
    s = fond(TN); q = lambda P, c, **k: p(poly([V4(*a) for a in P]), c, **k); L, H, Z = 2.5, 3.1, 5.6
    s += q([(-L, 0, Z), (L, 0, Z), (L, H, Z), (-L, H, Z)], teinte(TU, TC, .25)); r = random.Random(4)
    for i in range(9): s += q([(-L+i*.56, 0, Z), (-L+i*.56+.28, 0, Z), (-L+i*.56+.28, H, Z), (-L+i*.56, H, Z)], TU)
    for x, y, a, b in ((-2.3, 2.6, .5, .6), (1.7, 2.3, .6, .7), (1.2, .7, .35, .5)): s += p(poly(lissage([V4(x+a*u, y+b*v, Z) for u, v in ((0, 0), (.4, .1), (.9, -.1), (1, .5), (.7, .9), (.2, 1), (-.1, .5))], 5)), TF)+p(poly(lissage([V4(x+a*u, y+b*v, Z) for u, v in ((0, 0), (.4, .1), (.9, -.1), (1, .5), (.7, .9), (.2, 1), (-.1, .5))], 5)), 'url(#ht)')
    s += q([(-L, H, Z), (L, H, Z), (L, H, 1), (-L, H, 1)], TF)+q([(-L, 0, Z), (L, 0, Z), (L, 0, 1), (-L, 0, 1)], '#1a6c71')
    for i in range(13): x = -L+i*L/6; s += tr('M%.0f %.0fL%.0f %.0f' % (*V4(x, 0, Z), *V4(x, 0, 1.1)), TN, 5)
    for i in range(16): x, z = -L+(i*7 % 13)*L/6, 1.7+i*.24; s += tr('M%.0f %.0fL%.0f %.0f' % (*V4(x, 0, z), *V4(x+L/6, 0, z)), TN, 4)
    s += q([(-L, 0, Z), (-L, H, Z), (-L, H, 1), (-L, 0, 1)], TF)+q([(L, 0, Z), (L, H, Z), (L, H, 1), (L, 0, 1)], '#17656a')+q([(L, 0, Z), (L, H, Z), (L, H, 1), (L, 0, 1)], 'url(#ht)')
    s += q([(-L, 0, Z), (L, 0, Z), (L, .2, Z), (-L, .2, Z)], TN)
    # l'alcôve, à gauche : le coin que l'écran ne voit pas
    s += q([(-L, 0, 4.7), (-L, 2.5, 4.7), (-L, 2.5, 3.2), (-L, 0, 3.2)], NO)+q([(-L, 0, 4.7), (-L, 2.5, 4.7), (-L, 2.5, 4.55), (-L, 0, 4.55)], TN)
    # la fenêtre : la ville, le jour puis la nuit
    fx0, fx1, fy0, fy1 = -.95, .95, 1.0, 2.7; O = poly([V4(fx0, fy0, Z), V4(fx1, fy0, Z), V4(fx1, fy1, Z), V4(fx0, fy1, Z)])
    c = p(O, teinte('#0c363b', PA, jour)); (x0, y1), (x1, y0) = V4(fx0, fy0, Z), V4(fx1, fy1, Z)
    a = math.pi*(1-soleil); c += el(mix(x0-60, x1+60, soleil), y1+30-S(a)*250, 40, 40, TU); a = math.pi*(1-lune); mx, my = mix(x0-60, x1+60, lune), y1+30-S(a)*250; c += el(mx, my, 32, 32, PA)+el(mx+13, my-6, 28, 28, teinte('#0c363b', PA, jour))
    V = teinte(NO, TF, jour); c += p('M%.0f %.0f' % (x0-9, y1)+'V%.0fh46v-30h40v52h34v-96h26v-24h22v24h26v70h50v-34h44v60h60V%.0fZ' % (y1-70, y1+10), V)
    s += p(poly([V4(fx0-.12, fy0-.1, Z), V4(fx1+.12, fy0-.1, Z), V4(fx1+.12, fy1+.12, Z), V4(fx0-.12, fy1+.12, Z)]), NO)+clip(O, c)+tr('M540 %.0fV%.0fM%.0f %.0fH%.0f' % (y0, y1, x0, mix(y0, y1, .36), x1), NO, 9)
    s += q([(fx0-.25, fy0-.1, Z), (fx1+.25, fy0-.1, Z), (fx1+.25, fy0-.02, Z-.2), (fx0-.25, fy0-.02, Z-.2)], PA)
    # le lit de fer, à droite ; la table et sa bouteille, à gauche
    for z in (4.9, 3.0): s += ''.join(tr('M%.0f %.0fV%.0f' % (*V4(x, 0, z), V4(x, 1.05 if z > 4 else .85, z)[1]), NO, 9 if z > 4 else 13) for x in (1.25, 2.3))+tr('M%.0f %.0fL%.0f %.0f' % (*V4(1.25, 1.05 if z > 4 else .85, z), *V4(2.3, 1.05 if z > 4 else .85, z)), NO, 9 if z > 4 else 13)
    s += q([(1.25, .5, 4.9), (2.3, .5, 4.9), (2.3, .5, 3.0), (1.25, .5, 3.0)], PA)+q([(1.25, .5, 4.9), (1.25, .5, 3.0), (1.25, .28, 3.0), (1.25, .28, 4.9)], '#8fb9b6')+q([(1.25, .5, 3.0), (2.3, .5, 3.0), (2.3, .28, 3.0), (1.25, .28, 3.0)], PO)+q([(1.25, .505, 4.1), (2.3, .505, 4.1), (2.3, .505, 3.0), (1.25, .505, 3.0)], TF)+q([(1.4, .52, 4.85), (2.15, .52, 4.85), (2.15, .56, 4.45), (1.4, .56, 4.45)], PO)
    # le rectangle de lumière de l'écran, au sol ; la lumière du jour tourne, elle non
    s += q([(-1.05, 0, 1.2), (1.05, 0, 1.2), (.86, 0, 4.4), (-.86, 0, 4.4)], TU)+q([(-1.05, 0, 1.2), (1.05, 0, 1.2), (.86, 0, 4.4), (-.86, 0, 4.4)], 'url(#l1)')
    if jour > .02: d = mix(1.1, -1.1, soleil); s += q([(-.5+d*.4, 0, 5.3), (.5+d*.4, 0, 5.3), (.7+d*1.5, 0, 3.7), (-.7+d*1.5, 0, 3.7)], PA, op=.55*jour)
    X, Y = V4(0, 0, 3.5); k = F4/3.5*1.74/400; s += p(poly([V4(-.24, 0, 3.5), V4(.24, 0, 3.5), V4(.44, 0, 5.6), V4(-.44, 0, 5.6)]), NO, op=.8)
    ba = .5+.5*S(1.9*t); s += g(f'translate({X+3*S(1.1*t):.1f} {Y:.1f}) scale({k:.4f} {k*(1+.006*ba):.4f})', face(.6+.4*S(1.4*t)))
    if bas > .01:                                               # l'écran baissé : la chambre s'assombrit, il reste son filet de lumière au sol
        s += fond('#071b1e', op=.80*bas)+q([(-1.05*(1-.6*bas), 0, 1.2), (1.05*(1-.6*bas), 0, 1.2), (.86*(1-.6*bas), 0, 4.4), (-.86*(1-.6*bas), 0, 4.4)], TF, op=.75*bas)+g(f'translate({X+3*S(1.1*t):.1f} {Y:.1f}) scale({k:.4f})', face(.6), .9*bas)
    # ce que voit l'écran : lignes de balayage, un seul passage lent, coins arrondis
    y = (t*420) % 1700-170; s += fond('url(#ba)', op=.16)+p(cadre(-10, y, 1110, 90), TC, op=.20)
    return s+trou('M-10 -10H1100V1400H-10Z', 'M70 34H1010Q1050 34 1052 80L1062 680L1052 1280Q1050 1326 1010 1326H70Q30 1326 28 1280L18 680L28 80Q30 34 70 34Z')


# ------------------------------------------------------------ lui, de dos, en gros plan : crâne, nuque, col, épaules d'un seul tenant
def _dos():
    from shapely.geometry import box
    from shapely import affinity
    F = lambda P: Polygon(lissage(P, 9)).buffer(0); d = lambda G: ''.join(poly(h.exterior.coords[:-1]) for h in getattr(G, 'geoms', [G]) if h.geom_type == 'Polygon' and h.area > 12)
    corps = F([(-88, -652), (-150, -622), (-236, -584), (-292, -520), (-318, -410), (-330, -230), (-334, 40, 1), (326, 40, 1), (322, -230), (308, -410), (280, -520), (226, -586), (142, -624), (84, -654), (0, -640)])
    cou = F([(-80, -800), (-74, -720), (-84, -664), (-116, -620, 1), (112, -620, 1), (80, -664), (70, -720), (76, -800)])
    cheveux = F([(-108, -842), (-116, -912), (-92, -976), (-40, -1010), (18, -1014), (30, -1038, 1), (44, -1010), (84, -982), (110, -920), (106, -844), (94, -792), (76, -752), (60, -728, 1), (46, -738), (34, -716, 1), (18, -730), (4, -710, 1), (-12, -728), (-28, -714, 1), (-42, -736), (-60, -724, 1), (-78, -754), (-98, -794)])
    oreille = lambda sg: F([(sg*98, -862), (sg*122, -872), (sg*134, -842), (sg*126, -800), (sg*108, -780), (sg*96, -794)])
    s = p(d(cou), VN)+p(d(cou.intersection(box(-200, -900, -44, -600))), '#7a1e10')
    for sg, c in ((-1, '#7a1e10'), (1, VN)): s += p(d(oreille(sg)), c)+tr(f'M{sg*110} -856C{sg*124} -850 {sg*122} -822 {sg*110} -804', '#2a0d09', 5)
    s += p(d(cheveux), PA)+p(d(cheveux.difference(affinity.translate(cheveux, -34, -12))), '#c3c9be')+p(d(cheveux.difference(affinity.translate(cheveux, 13, 5)).intersection(box(-200, -1000, -20, -760))), TC)
    s += ''.join(tr(q, '#c3c9be', 5) for q in ('M30 -1002C2 -990 -24 -966 -36 -930', 'M40 -996C44 -960 38 -930 26 -900', 'M-70 -936C-80 -900 -78 -860 -66 -826', 'M-22 -880C-26 -840 -18 -800 -8 -768', 'M58 -890C62 -850 54 -806 42 -778'))
    s += p(d(corps), NO)
    # le col droit, cousu ; la nuque en sort
    s += p('M-92 -676C-50 -642 48 -642 88 -678L108 -624C60 -584 -62 -582 -114 -622Z', '#232a36')+tr('M-92 -676C-50 -642 48 -642 88 -678', '#4a5468', 5)+tr('M-108 -632C-60 -594 58 -596 102 -634', '#14171f', 4)
    # empiècement, couture du dos, plis, manches
    s += tr('M-262 -548C-150 -470 146 -470 252 -548M-4 -500V40', '#2a3140', 5)+tr('M-236 -396C-226 -260 -226 -120 -232 40M228 -396C218 -260 218 -120 224 40', '#07090d', 7)+tr('M-150 -430C-120 -380 -110 -330 -112 -270M140 -430C112 -380 104 -330 106 -280M-60 -250C-30 -230 20 -228 52 -246', '#20262f', 6)
    s += p('M-222 -150C-90 -122 88 -122 216 -150L217 -104C88 -76 -90 -76 -223 -104Z', '#1d232e')+tr('M-222 -150C-90 -122 88 -122 216 -150', '#39404d', 4)
    return s+p(d(corps.difference(affinity.translate(corps, 17, 10)).intersection(box(-400, -612, -150, 40))), TU)+p(d(corps.difference(affinity.translate(corps, -9, 6)).intersection(box(150, -612, 400, 40))), VF)
DOS = _dos()


# ------------------------------------------------------------ 3 : la chambre vue de la fenêtre ; l'écran le filme
EX, EY, EW = 118, 262, 372; KW = EW/1080; EH = 1360*KW
def vue4(t):
    """La chambre telle que l'écran la voit, au bon moment du jour."""
    j = rampe(9.2, 9.65, t)*(1-rampe(10.12, 10.42, t)); return chambre(t, _f(9.1, 10.45, t), mix(.5+.5*_f(7.8, 9.4, t), .1+.6*_f(10.1, 11.9, t), rampe(9.5, 10.0, t)), j, baisse(t))
def oeil_ecran(t):
    """Dans l'écran, un œil : c'est lui qui regarde Winston. Sa pupille s'ouvre, et l'on voit ce qu'il voit."""
    k = trap(7.55, 8.85, t, .35); Z = zoom(1.0, 3.6, k); r = mix(150+7*S(2.3*t), 300, k); cy = mix(640, 680, k); m = mix(.42, 1, k)/Z; ou = .93-.80*max(0, S(math.pi*_f(6.62, 6.88, t)))*(1-k)
    v = fond(TN)+g(f'translate(540 640) scale({m:.4f}) translate(-540 {-mix(720, 680, k):.2f})', vue4(t))
    return g(f'translate(540 {cy:.2f}) scale({Z:.4f}) translate(-540 -640)', oeil(ou, r, v, t, mix(.35, 1, k)))
def interieur(t, ech=1.):
    s = p(cadre(-700, -600, 2500, 2700), VE); r = random.Random(6)
    for i in range(-8, 22): s += p(cadre(i*84-20, -600, 40, 1700), '#c92f19')
    s += p('M-700 -600H1800V37L-700 442Z', VF)+p('M-700 -600H1800V37L-700 442Z', 'url(#hr)')
    s += p(cadre(-700, 1010, 2500, 1100), VF)+p(cadre(-700, 1000, 2500, 26), VN)
    # le fil et l'ampoule nue
    b = 8*S(1.6*t); s += tr(f'M690 -600Q{690+b*.4:.0f} 60 {690+b:.0f} 130', NO, 9)+p(f'M{668+b:.0f} 120h44l8 40h-60Z', NO)+el(690+b, 190, 40, 44, PA)+el(690+b, 190, 23, 26, '#f7d9cb')
    # l'écran, vissé au mur, avec son câble
    s += lueur(EX-26, EY-26, EW+52, EH+52, 300, 'gP')
    s += p(cadre(EX-6, EY+14, EW+44, EH+46), VN)+p(cadre(EX-26, EY-26, EW+52, EH+52), NO)+p(cadre(EX-26, EY-26, EW+52, 9), '#39404d')+tr(f'M{EX+EW/2:.0f} {EY-26}V-600', NO, 14)
    for a, b_ in ((-14, -14), (EW+14, -14), (-14, EH+14), (EW+14, EH+14)): s += el(EX+a, EY+b_, 6, 6, '#5b6475')
    s += clip(cadre(EX, EY, EW, EH), g(f'translate({EX} {EY}) scale({KW:.5f})', fin(oeil_ecran(t), ech*KW, .2)))
    # lui, de dos, tourné vers l'écran
    s += g(f'translate({752+4*S(.9*t):.1f} 1400) scale({1+.004*S(2*t):.4f})', DOS)
    return s


# ------------------------------------------------------------ 5 : les archives
@lru_cache(None)
def casiers():
    r = random.Random(9); s = fond('#0a2b30'); N = 11; w = 1080/N; h = 92; cx = 540
    for j in range(12):
        for i in range(-1, N+1):
            x, y = i*w, -20+j*h; d = (x+w/2-cx)/1080; u = 26*d; v = (y+h/2-620)/1360*34        # le fond du casier fuit vers le centre
            c = r.choice([TN, '#0e3e44', '#12525a']); s += p(cadre(x, y, w-6, h-8), c)
            if d > 0: s += p(Q((x, y), (x-u*0+24*d*2, y+8), (x+24*d*2, y+h-16), (x, y+h-8)), TF)
            else: s += p(Q((x+w-6, y), (x+w-6+48*d, y+8), (x+w-6+48*d, y+h-16), (x+w-6, y+h-8)), TF)
            if r.random() < .86:
                n = r.randrange(2, 6); y1 = y+h-10
                for k in range(n):
                    a = r.uniform(-4, 4); s += p(Q((x+12+a, y1-k*10-8), (x+w-24+a, y1-k*10-8+r.uniform(-3, 3)), (x+w-24+a, y1-k*10), (x+12+a, y1-k*10)), r.choice([PO, TC, '#8fb9b6', PA]))
                    if r.random() < .2: s += p(cadre(x+w*.35+a, y1-k*10-8, 16, 24), TU)
            s += p(cadre(x, y+h-10, w-6, 6), '#1b6a70')+p(cadre(x+w/2-16, y+h-5, 26, 7), PO)
    return s
AW = 268; KA = AW/1080; AX, AY = 540-AW/2, 130; AH = 1360*KA
TUBES = ((210, 7, .0), (872, 5, .45))
def archives(t):
    s = casiers()+p('M-10 -10H1100V1400H-10Z'+rond(540, 860, 520), 'url(#n0)').replace('<path ', '<path fill-rule="evenodd" ')+p('M-10 -10H1100V1400H-10Z'+rond(540, 860, 690), 'url(#n1)').replace('<path ', '<path fill-rule="evenodd" ')
    # l'échelle, sur son rail
    s += tr('M-10 300H1100', NO, 12)
    for x in (286, 366): s += tr(f'M{x} 292L{x-18} 1130', NO, 12)
    s += ''.join(tr(f'M{286-18*k/11:.0f} {330+k*70}H{366-18*k/11:.0f}', NO, 8) for k in range(12))
    # les tubes pneumatiques : les journaux descendent
    for x, n, dec in TUBES:
        s += p(cadre(x-38, -10, 76, 1130), '#0a2b30', op=.75)
        for i in range(4):
            y = ((t*620+i*330+dec*330) % 1320)-150; s += p(f'M{x-28} {y:.0f}q28 -16 56 0v110q-28 16 -56 0Z', PA)+p(f'M{x-28} {y+18:.0f}q28 -10 56 0v14q-28 -10 -56 0ZM{x-28} {y+80:.0f}q28 -10 56 0v14q-28 -10 -56 0Z', NO)+tr(f'M{x-14} {y+44:.0f}h28M{x-14} {y+58:.0f}h20', '#8b938c', 5)
        s += tr(f'M{x-38} -10V1120M{x+38} -10V1120', TC, 6)+p(cadre(x+18, -10, 9, 1130), TC, op=.55)+''.join(p(cadre(x-48, y, 96, 22), NO)+p(cadre(x-48, y, 96, 5), '#39404d') for y in (150, 520, 890))
    # le bureau, la lampe et lui, de dos
    s += p('M330 1012H750L930 1400H150Z', TU, op=.34)+p('M400 890L680 890L800 1130H280Z', TC, op=.55)
    s += p('M-10 1120H1100V1400H-10Z', '#0a0c11')+p('M-10 1120H1100V1134H-10Z', '#39404d')
    s += p(cadre(AX-20, AY-20, AW+40, AH+40), NO)+p(cadre(AX-20, AY-20, AW+40, 7), '#39404d')+clip(cadre(AX, AY, AW, AH), g(f'translate({AX} {AY}) scale({KA:.5f})', fin(chambre(t, 1, .1+.6*_f(10.1, 11.9, t), 0), KA*(1 if t > 13 else 9)) if t < 14.7 else fond(TU)))+tr(f'M540 -10V{AY-20}', NO, 12)
    s += tr(f'M540 {AY+AH+18:.0f}V748', NO, 9)+p('M452 800Q470 742 540 742Q610 742 628 800Z', NO)+el(540, 802, 74, 11, PA)
    s += p(cadre(120, 1050, 190, 72), NO)+''.join(p(Q((130+3*S(k*2), 1050-k*9), (296+3*S(k*2), 1050-k*9), (296+3*S(k*2), 1042-k*9), (130+3*S(k*2), 1042-k*9)), (PA, PO)[k % 2]) for k in range(7))
    s += p('M770 1022H980V1122H770Z', NO)+p('M800 1050H950V1068H800Z', '#0a2b30')+tr('M800 1050H950', TU, 4)                               # le trou de mémoire
    u = (t*.9) % 1; s += clip(cadre(780, 700, 190, 358), g(f'translate(875 {mix(840, 1100, u*u):.0f}) rotate({30*S(5*u):.0f})', p('M-34 -44H34V44H-34Z', PA)+tr('M-20 -22H20M-20 -4H20M-20 14H8', '#8b938c', 5))) if t < 14.4 else ''
    k = 1.16; s += p('M446 1128C446 1020 470 1000 540 1000C610 1000 634 1020 634 1128Z', NO)
    s += g(f'translate({540+3*S(2*t):.1f} {1126+(-352+196)*0:.0f}) scale({k})', clip('M-200 -300H200V4H-200Z', g('translate(0 190)', winston()))+p('M-49 -127C-66 -112 -74 -92 -77 -60L-72 -60C-68 -92 -60 -108 -44 -122Z', TC)+p('M49 -127C66 -112 74 -92 77 -60L72 -60C68 -92 60 -108 44 -122Z', TC))
    return s


# ------------------------------------------------------------ 6 : trois hommes sur une photo, puis deux
@lru_cache(None)
def lettres(txt, corps_, police='/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'):
    from fontTools.ttLib import TTFont
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    f = TTFont(police); gs, cm = f.getGlyphSet(), f.getBestCmap(); k = corps_/f['head'].unitsPerEm; x = 0; d = ''
    for c in txt: n = cm[ord(c)]; q = SVGPathPen(gs); gs[n].draw(TransformPen(q, (k, 0, 0, -k, x, 0))); d += q.getCommands(); x += gs[n].width*k
    return d, x
def dignitaire(n):
    """Manteau long, casquette ou chapeau : une masse, jamais un visage. Pieds en (0, 0)."""
    L = {0: 1.06, 1: 1.0, 2: 1.16}[n]
    m = [(16, -372), (56, -356), (84*L, -322), (96*L, -240), (98*L, -150), (82*L, -146), (80*L, -90), (92*L, -14, 1), (0, -10, 1)]; P = lissage(m+[(-q[0],)+tuple(q[1:]) for q in m[::-1]][1:], 8)
    t = [(0, -372), (22, -376), (34, -404), (30, -436), (0, -444), (-30, -436), (-34, -404), (-22, -376)] if n != 2 else [(0, -372), (26, -376), (40, -402), (36, -434), (0, -442), (-36, -434), (-40, -402), (-26, -376)]
    c = {0: [(-52, -432, 1), (52, -432, 1), (38, -446), (44, -480), (0, -492), (-44, -480), (-38, -446)], 1: [(-60, -424, 1), (60, -424, 1), (34, -438), (30, -486), (10, -478), (-12, -486), (-30, -480), (-34, -438)], 2: [(-46, -430, 1), (46, -430, 1), (56, -468), (0, -488), (-56, -468)]}[n]
    return [P, lissage(t, 6), lissage(c, 6), [(-70*L, -20), (-14, -20), (-14, 4), (-74*L, 4)], [(70*L, -20), (14, -20), (14, 4), (74*L, 4)]]
@lru_cache(None)
def points_homme(n, pas=11):
    G = [Polygon(a).buffer(0) for a in dignitaire(n)]; U = G[0]
    for a in G[1:]: U = U.union(a)
    r = random.Random(n); return [(x+(pas/2 if (j % 2) else 0), y, r.random()) for j, y in enumerate(np.arange(-500, 10, pas*.82)) for x in np.arange(-130, 130, pas) if U.contains(Point(x+(pas/2 if j % 2 else 0), y))]
def homme6(n, k=0., t=0):
    """k : effacement, les points de la trame rétrécissent un à un, de haut en bas."""
    c = NO
    if k <= 0:
        s = ''.join(p(poly(a), c) for a in dignitaire(n))+tr('M0 -360V-40', '#39404d', 5)+tr('M-22 -372L0 -330L22 -372', '#5b6475', 5)
        return s+''.join(el(-14, y, 4, 4, PO) for y in (-300, -262, -224))+(p('M34 -318h32v12h-32Z', PO)+p('M34 -302h22v10h-22Z', TU) if n != 1 else '')+(tr('M-40 -446H40', '#5b6475', 5) if n == 0 else '')
    d = ''
    for x, y, a in points_homme(n):
        q = 7.6*(1-rampe(0, .34, k*1.34-(y+500)/510*.72-a*.28))
        if q > .5: d += rond(x, y, q)
    return p(d, c) if d else ''
HX = (270, 540, 806); HK = (1.0, 1.02, 1.04)
def rue(k, efface, om, t):
    """La même scène : en gris de presse (k = 0) puis en vrai (k = 1). om : l'ombre de l'absent, de 0 à 1 elle s'en va."""
    c = lambda a, b: teinte(a, b, k); s = fond(c('#cfd2c8', TC))
    s += p('M-600 -300H1700V560H-600Z', c('#c3c7bd', TU)); r = random.Random(12)
    for j in range(16):
        for i in range(-6, 18): s += p(cadre(i*110+(j % 2)*55, -120+j*46, 102, 39), r.choice([c('#c9cdc3', TU), c('#bfc3b9', '#3cb9bb'), c('#cdd1c7', '#2fa9ab'), c('#c3c7bd', TU)]))
    # la grande bannière et la porte murée, derrière eux
    s += p('M360 -300H720V420L540 520L360 420Z', c('#6d736f', TN))+p('M388 -300H692V402L540 488L388 402Z', c('#7f8580', TF))+el(540, 150, 104, 104, c('#d7dad0', TC))+el(540, 150, 78, 78, c('#6d736f', TN))+p('M486 118H594L540 214Z', c('#d7dad0', TC))
    for x in (120, 960): s += p(cadre(x-8, -300, 16, 900), NO)+p(f'M{x-46} 60h92l-16 74h-60Z', NO)+p(f'M{x-28} 72h56l-9 50h-38Z', c('#e6e8e0', PA))
    s += p('M-600 560H1700V1500H-600Z', c('#aeb3a9', TF))+p('M-600 552H1700V574H-600Z', c('#747a75', TN))
    for j in range(9): y = 574+j*j*9+j*24; s += tr(f'M-600 {y}H1700', c('#989e95', TN), 4)
    for i in range(-14, 15): s += tr(f'M{540+i*70} 574L{540+i*330} 1500', c('#989e95', TN), 4)
    for n in (0, 1, 2):
        X, Y, K = HX[n], 640+n*3, HK[n]; e = efface if n == 1 else 0
        o = [(x*K+(-y)*.62*K, -y*.46*K*-1) for P in dignitaire(n) for x, y in P]
        if n == 1 and om > 0:                                   # l'ombre de l'absent se redresse en un grand triangle noir
            ox = 0
        for P in dignitaire(n):
            q = [(X-(-y)*.52*K+x*K, Y+(-y)*.50*K) for x, y in P]
            if n == 1:
                a = om; q = [(mix(u, mix(-260, 420, _f(130, 560, u)), a), mix(v, mix(700, 1500, _f(640, 900, v)), a)) for u, v in q]
            s += p(poly(q), c('#5d635f', NO) if n != 1 else teinte(c('#5d635f', NO), NO, om))
        s += g(f'translate({X+2*S(1.3*t+n):.1f} {Y}) scale({K} {K*(1+.004*S(2.2*t+2*n)):.4f})', homme6(n, e, t)) if e < 1 else ''
    return s
PX, PY, PW, PH = 130, 520, 820, 720
def journal(noir, erase, t):
    """Une seule page, géante. noir : abscisse du rouleau, le titre est recouvert jusque-là ; erase : hauteur jusqu'où l'homme du milieu est repeint (repère de la photo)."""
    s = p('M-400 -400H1500V1800H-400Z', PA)+p('M1010 -400H1500V1800H1030Z', PO)
    d, w = lettres('LE JOURNAL', 54); s += g(f'translate({540-w/2:.0f} 78)', p(d, NO))+p(cadre(60, 98, 960, 9), NO)+p(cadre(60, 114, 960, 3), NO)
    d, w = lettres('LE PARTI', 150); s += g(f'translate({540-w/2:.0f} 256)', p(d, NO))
    d, w = lettres('S’EST TROMPÉ', 124); x0 = 540-w/2; s += g(f'translate({x0:.0f} 428)', p(d, NO))
    xn = min(noir, x0+w+26)
    if xn > x0-26: s += p(poly([(x0-26, 300), (xn, 297), (xn, 446), (x0-24, 449)]), NO)
    s += p(cadre(PX-14, PY-14, PW+28, PH+28), PO)+tr(cadre(PX-7, PY-7, PW+14, PH+14), NO, 6)
    for x in (130, 560):
        for j in range(4): s += p(cadre(x, 1290+j*34, 390 if j < 3 else 240, 15), '#a9afa6')
    f = lambda q: g(f'translate({PX} {PY-20}) scale({PW/1080:.4f})', q); s += clip(cadre(PX, PY, PW, PH), f(rue(0, 0, 0, t)))
    if erase > 0: s += clip(cadre(PX, PY, PW, min(PH, max(1, erase-PY))), f(rue(0, 1, 0, t)))
    return s+clip(cadre(PX, PY, PW, PH), fond('url(#mo)', op=.5))
def echelle(x, y, t, rx, ry, larg, haut, pas=0.):
    """L'échelle roulante des archives et lui dessus, de dos, son rouleau au bout d'une perche. (x, y) ses pieds ; (rx, ry) le rouleau."""
    s = tr(f'M{x-46} -420V1420M{x+46} -420V1420', NO, 11)+''.join(tr(f'M{x-46} {k}H{x+46}', NO, 8) for k in range(-340, 1420, 74))
    s = g('translate(12 14)', s.replace(NO, '#b9bdb4'))+s
    q = 5*S(9*t)*pas; w = tr(f'M{x+18} {y-168}L{rx} {ry}', NO, 9)+p(cadre(rx-larg/2, ry-haut/2, larg, haut), NO)+p(cadre(rx-larg/2+5, ry-haut/2+5, 9, haut-10), '#39404d')
    return s+w+g(f'translate({x} {y+q:.1f}) rotate({1.5*S(1.8*t):.2f} 0 -120) scale(.74)', g('translate(0 -206) scale(1.13 1.05) translate(0 206)', winston(c=PA))+winston())
def travail(t):
    """Plans 5 et 6 : il roule le long du titre, puis descend repeindre l'homme du milieu. Rend position, rouleau, avancement."""
    a = trap(12.88, 14.35, t, .2); x = mix(-190, 262, sort(12.34, 12.92, t)) if t < 12.92 else mix(262, 1150, a)
    if t < 14.45: return x, 640, x-112, 373, 34, 152, x-112, 0, rampe(12.9, 13.1, t)*(1-rampe(14.15, 14.42, t))
    b = douce(14.45, 15.2, t); c = rampe(15.2, 15.98, t); d = _f(15.98, 16.7, t); x = mix(1150, 716, b)+900*d*d; y = mix(640, 858, b)+150*c
    rx, ry = mix(1038, 540, b)+900*d*d, mix(373, 600, b)+430*c; return x, y, rx, ry, mix(34, 178, b), mix(152, 40, b), 1038, (ry if c > 0 else 0) if c < 1 else 2000, rampe(14.45, 14.7, t)*(1-rampe(15.7, 15.98, t))


# ------------------------------------------------------------ le montage, en temps de voix
DER = (11.50, 12.34)                                           # le journal se déroule
def ouvert2(t): return sort(4.38, 4.95, t)+.5*rampe(4.7, 5.9, t)
def ville(t, dedans=None): return facade(VE, ouvert2(t), mix(.10, .44, rampe(0, 4.4, t))-.10*rampe(4.6, 6.4, t), t, dedans)
def dessin(t):
    if t < 2.25:                                                # 1 : l'œil, puis la pupille s'ouvre sur la ville
        k = douce(1.02, 2.22, t); ou = sort(.02, .62, t)*mix(1, 1.0, k); ou = max(0.10, ou)-.05*max(0, S(9*(t-.66)))*(.66 < t < .66+math.pi/9)
        Z = zoom(1.0, 3.6, k); r = mix(mix(120, 236, rampe(.15, .85, t)), 300, k); cy = mix(640, 680, k)
        fx, fy, m = mix(664, 540, k), mix(508, 680, k), mix(.86, 1, k)/Z
        v = g(f'translate(540 640) scale({m:.4f}) translate({-fx:.2f} {-fy:.2f})', ville(t, fin(interieur(t, KE), KE)))
        return g(f'translate(540 {cy:.1f}) scale({Z:.4f}) translate(-540 -640)', oeil(ou, r, v, t, rampe(.6, 1.05, t)))
    if t < 6.46:                                                # 2 : la façade ; puis on entre par la cinquième fenêtre
        k = trap(3.35, 6.46, t); z0 = 1; Z = zoom(z0, 1/KE, k)
        e = (Z-z0)/(1/KE-z0); vx, vy = mix(540, _c[0], 1-(1-e)*(z0/Z) if k > 0 else 0), mix(680, _c[1], 1-(1-e)*(z0/Z) if k > 0 else 0)
        return g(f'translate(540 680) scale({Z:.4f}) translate({-vx:.2f} {-vy:.2f})', ville(t, fin(interieur(t, Z*KE), Z*KE)))
    if t < 8.02:                                                # 3 : lui, l'écran, son image dans l'écran ; on y entre
        z0 = 1+.03*_f(6.46, 7.0, t); k = trap(6.96, 8.02, t, .3); Z = zoom(z0, 1/KW, k); e = (Z-z0)/(1/KW-z0); q = 1-(1-e)*(z0/Z)
        return g(f'translate(540 680) scale({Z:.4f}) translate({-mix(540, EX+EW/2, q):.2f} {-mix(680, EY+EH/2, q):.2f})', interieur(t, Z))
    if t < DER[1]:                                              # 4 : jour et nuit ; on baisse l'écran, sa lumière revient ; son rectangle au sol se redresse, c'est une page
        im = oeil_ecran(t)+g('', vue4(t), round(rampe(8.4, 8.85, t), 3)) if t < 8.85 else vue4(t)
        s = g(f'translate(540 680) scale({1+.03*_f(8.0, 11.55, t):.4f}) translate(-540 -680)', im)
        return s if t < DER[0] else PR.deroule(t, *DER, s, journal(0, 0, t)+PR.plis())
    k = douce(16.0, 16.95, t); z_ = travail(t)          # 5 et 6 : la même page ; il recouvre le titre, puis l'homme ; puis la vraie rue
    if k < 1:
        z0 = 1+.03*douce(DER[1], 13.8, t); Z = zoom(z0, 1080/PW*1.26, k); e = (Z-z0)/(1080/PW*1.26-z0); q = 1-(1-e)*(z0/Z); X, Y = PX+PW/2, PY-20+PW/1080*500
        ec = z_[0] < 1500; pg = journal(z_[6], z_[7], t)+PR.plis()+(PR.ombre_echelle(*z_[:4]) if ec else '')
        biais = douce(DER[1], 13.7, t)*(1-douce(14.5, 16.0, t)); cm = PR.oeil(Z*(1+.05*biais), mix(540, X, q)+(85+.40*(z_[0]-540 if ec else 0))*biais, mix(680, Y, q)-110*biais, mix(680, 640, k), -22*biais, -13*biais)      # de face, puis de biais et d'en bas, puis de face
        if biais > .002: s = PR.tableau(cm, pg, MOT)
        else:
            e_ = 420*rampe(.25, .8, k); s = pg+(clip(cadre(PX-e_, PY-e_, PW+2*e_, PH+2*e_), g(f'translate({PX} {PY-20}) scale({PW/1080:.4f})', rue(k, 1, 0, t)+fond('url(#mo)', op=.5*(1-k)))) if k > 0 else '')
            s = g(f'translate(540 {mix(680, 640, k):.1f}) scale({Z:.4f}) translate({-mix(540, X, q):.2f} {-mix(680, Y, q):.2f})', s)
        return s+(PR.echelle3d(cm, z_[0], z_[1], t, *z_[2:6], pas=z_[8]) if ec else '')
    o = rampe(17.2, 17.85, t); m = rampe(17.12, 17.80, t); s = g(f'translate(540 640) scale({1.26+.03*_f(16.95, 17.8, t):.4f}) translate(-540 -500)', rue(1, 1, o, t))
    return s+(p(poly([(-20, mix(1360, -900, m)), (mix(120, 1150, m), mix(1330, -250, m)), (mix(260, 1300, m), 1400), (-20, 1400)]), NO) if m > 0 else '')      # l'ombre monte et couvre tout


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(dessin, OUT, 0, 17.8, motifs=MOT, instants=A or None)
