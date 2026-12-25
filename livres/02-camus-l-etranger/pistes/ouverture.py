"""Livre 2 · planches 1 et 2 : trois pistes en images fixes, à choisir par l'artiste (25 décembre). Rien n'est en ligne.
PYTHONPATH=livres/02-camus-l-etranger/affiche:outils python3 livres/02-camus-l-etranger/pistes/ouverture.py"""
from lot9 import *
from affiche import image
from large import telegramme, PINCE, MAIN
from pathlib import Path
import random, math, numpy as np
from shapely.geometry import Polygon, Point
from shapely.ops import unary_union
from shapely import affinity
import cv2
OUT_ = 'out/pistes-ouverture'
CR_, SA, BR = '#fffaf0', '#e0d2ad', '#a86a00'


# ---------------------------------------------------------------- outils
def silh(P): return unary_union([Polygon(q).buffer(0) if not hasattr(q, 'area') else q for q in P])
def aff(P, a, b, c, d, e, f): return affinity.affine_transform(P, [a, b, c, d, e, f])
def moi(x, y, k, sens=1, om=None, c=INK, op=1):
    """Meursault, le télégramme à la main. om : (biais, longueur) de l'ombre."""
    kw = dict(mar=(16, -346), mav=MAIN, tete=-9, main_av=False); T_ = f'translate(-148 -504) rotate(-9)'; q = homme(**kw)+g(T_, telegramme())+PINCE
    s = g(f'translate({x} {y}) scale({k})', ombre(g(f'scale({sens} 1)', homme(vide=c, **kw)+g(T_, p('M-54 -68H54V68H-54Z', c))), om[0], om[1], c, op)) if om else ''
    return s+g(f'translate({x} {y}) scale({k*sens} {k})', q)


# ---------------------------------------------------------------- A : la chaise vide
def fauteuil_plat():
    """Le fauteuil de profil, tourné vers la gauche ; origine au sol sous l'assise."""
    b = lambda x0, y0, x1, y1: Polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])
    return silh([b(-120, -190, 110, -158), Polygon([(84, -170), (118, -170), (168, -520), (150, -540), (124, -528)]), b(-112, -160, -90, 0), Polygon([(86, -160), (110, -160), (128, 0), (106, 0)]), b(-130, -296, 122, -272), b(-112, -280, -94, -180)])
def vieille():
    """Elle, assise, un peu voûtée, chignon, les mains sur les genoux."""
    T_ = Polygon(lissage([(62, -196), (96, -300), (104, -400), (70, -478), (20, -486), (-10, -440), (-16, -360), (-20, -300), (-120, -268), (-150, -236), (-152, -120), (-168, -30, 1), (-78, -30, 1), (-60, -160), (0, -186)], 8)).buffer(0)
    t = Polygon(lissage([(30, -590), (-6, -600), (-36, -580), (-42, -552), (-56, -534), (-44, -524), (-42, -500), (-18, -486), (-4, -462), (44, -462), (40, -500), (58, -530), (56, -570)], 8)).buffer(0)
    return silh([T_, t, Point(70, -574).buffer(27), Polygon([(-168, -34), (-84, -34), (-84, 0), (-196, 0), (-200, -14)])])
def fauteuil(x, y, k):
    """Le même en volume : osier sombre, châle bleu sur le dossier."""
    F = fauteuil_plat(); ch = lambda P: chemin(P); s = g('translate(70 -34)', p(ch(F), '#3b3337'))
    s += p('M-120 -190L-50 -224H180L110 -190Z', '#6b5f58')+p('M124 -528L194 -562L238 -554L168 -520Z', '#5a5055')+p('M84 -190L154 -224L194 -562L124 -528Z', '#4d4347')
    s += ''.join(tr(f'M{mix(84, 124, u):.0f} {mix(-190, -528, u):.0f}l70 -34', '#6b5f58', 5) for u in np.linspace(.12, .9, 8))+p(ch(F), INK)
    s += p(poly(lissage([(100, -430, 1), (118, -500), (136, -546), (210, -582, 1), (250, -566), (244, -470), (238, -380, 1), (222, -400), (206, -366, 1), (190, -388), (174, -354, 1), (160, -372), (144, -338, 1), (128, -352), (108, -330, 1)], 8)), PAP)+p(poly(lissage([(136, -546, 1), (210, -582, 1), (250, -566, 1), (176, -530, 1)], 4)), '#ffffff')+tr('M170 -520Q160 -440 150 -372M206 -520Q206 -450 198 -400', SA, 6)
    return g(f'translate({x} {y}) scale({k})', s)
def cypres(x, y, h, c, c2):
    w = h*.13; P = lissage([(x, y-h, 1), (x+w*.55, y-h*.72), (x+w, y-h*.34), (x+w*.7, y-h*.06), (x, y), (x-w*.7, y-h*.06), (x-w, y-h*.34), (x-w*.55, y-h*.72)], 10)
    return carre(x-5, y-10, 10, 26, INK)+p(poly(P), c)+p(poly(lissage([(x, y-h, 1), (x+w*.55, y-h*.72), (x+w, y-h*.34), (x+w*.7, y-h*.06), (x+w*.1, y-2, 1), (x+w*.34, y-h*.3), (x+w*.2, y-h*.7)], 10)), c2)
def asile(y):
    """L'asile de Marengo : un long mur blanc, des arcades, au bout de l'allée."""
    s = carre(-20, y-120, 640, 122, PAP)+p(f'M-20 {y-120}L30 {y-158}H600L640 {y-120}Z', '#c8743a' if 0 else JF)
    for i in range(7): x = 20+i*84; s += p(f'M{x} {y}V{y-58}A24 24 0 0 1 {x+48} {y-58}V{y}Z', BF)
    return s+carre(596, y-120, 24, 122, SA)
def pisteA(n):
    j = n == 2; s = fond(JA)
    sx, sy = (800, 330) if not j else (250, 330); s += el(sx, sy, 190, 190, CR_)
    s += p('M-20 640C240 560 520 600 760 566S1000 540 1100 560V900H-20Z', '#f0a000')+asile(690)
    for x, h in ((690, 300), (770, 380), (862, 330), (950, 420), (1040, 350)): s += cypres(x, 706, h, BF, BN)
    s += p('M-20 688H1100V1400H-20Z', JO)+p('M-20 688H1100V704H-20Z', JF)+p('M-20 1400C160 1080 330 860 520 704H590C560 880 700 1180 1100 1330V1400Z', '#f7c65a')
    s += grains(-40, 1120, 760, 1390, 46, 3, JF)
    X, Y, K = 610 if not j else 640, 880, .66; F, V = fauteuil_plat(), vieille(); b = -.42 if not j else .46; l = 1.04
    O = aff(silh([F, V]), 1, -b, 0, -l, 0, 0); s += g(f'translate({X+18} {Y-6}) scale({K})', p(chemin(O), INK))+fauteuil(X, Y, K)
    if j: s += moi(372, 868, .47, -1, (.46, 1.0), INK)
    return s


# ---------------------------------------------------------------- B : la chambre, le télégramme sous la porte
def chambre(jour):
    a, b, c, d = ('#0f2747', '#0c1f3a', '#081528', '#143258') if not jour else (PAP, SA, '#c9a868', CR_)
    s = p('M-20 -20H1100V1400H-20Z', b)+p('M250 170H840V860H250Z', a)+p('M-20 -20L250 170V860L-20 1130Z', b)+p('M1100 -20L840 170V860L1100 1130Z', c)
    s += p('M-20 -20H1100L840 170H250Z', c)+p('M250 860H840L1100 1130V1400H-20V1130Z', '#0a1a30' if not jour else JO)
    for u in np.linspace(0, 1, 9): x0 = mix(250, 840, u); x1 = 545+(x0-545)*2.9; s += tr(f'M{x0:.0f} 860L{x1:.0f} 1400', '#081528' if not jour else JF, 4)
    return s
def porte(jour, light=True):
    s = p('M416 392H620V860H416Z', BN if not jour else BF)+p('M432 408H604V858H432Z', '#154a86' if not jour else BL)
    for y, h in ((432, 170), (634, 190)): s += p(f'M456 {y}H580V{y+h}H456Z', '#0f376a' if not jour else '#1a5fab')+p(f'M456 {y}H580V{y+8}H456Z', '#0c2c55' if not jour else BF)
    return s+el(588, 640, 9, 9, JA)+(carre(432, 850, 172, 12, JA) if light else '')
def lit(c1, c2, c3):
    """Le lit de fer, de profil, contre le mur de droite."""
    s = tr('M724 1112V876M1096 1112V800', INK, 12)+tr('M724 884Q726 860 750 862', INK, 10)
    s += p('M716 930L772 892H1110V930Z', c3)+p('M716 930H1110V1016H716Z', c1)+p('M716 930H1110V944H716Z', c3)+p('M716 1016H1110V1034H716Z', INK)+''.join(tr(f'M{x} 944q8 36 0 72', c2, 5) for x in (800, 890, 984, 1060)); return s
def assis_lit(x, y, k, vide=None, tel=False):
    F = [os2((0, -300), 42, (-150, -290), 35), os2((-150, -290), 34, (-150, -30), 27), Polygon([(-122, 0), (-122, -46), (-172, -46), (-228, -16), (-232, 0)])]
    m = (-128, -330) if not tel else (-150, -470)
    s = p(lisse(F, 6), vide or INK)+clip('M-500 -900H500V-262H-500Z', g('translate(0 40)', homme(vide=vide, mav=m, mar=(-104, -340), penche=-6, tete=-10)))
    return g(f'translate({x} {y}) scale({k})', s)
def fenetre(jour):
    """Dans le mur de gauche, les volets ouverts sur le ciel."""
    q = p('M36 250L188 330V700L36 790Z', PAP if jour else '#1b3d6b')+p('M50 276L176 342V688L50 762Z', JA if jour else BN)
    q += clip('M50 276L176 342V688L50 762Z', el(118, 470, 64, 78, CR_) if jour else el(112, 450, 34, 42, JA)+el(128, 440, 31, 39, BN)+''.join(el(x, y, 3, 4, MER) for x, y in ((80, 360), (150, 400), (84, 560), (150, 600), (120, 660))))
    return q+tr('M113 309V725M50 520L176 516', PAP if jour else '#1b3d6b', 9)
def piece(jour):
    s = chambre(jour)+fenetre(jour)+porte(jour, False); lum = JA if jour else '#2b5288'
    s += p('M250 900L520 980L330 1400H-20V1080Z', lum if not jour else '#ffcf5e')+p('M110 960L250 884L520 980L330 1400H200Z', lum, op=.0)
    return s+lit(CR_ if jour else '#5b87bf', SA if jour else '#1b3d6b', '#ffffff' if jour else '#8fb0dc')
def pisteB(n):
    if n == 1:
        s = chambre(False)+porte(False)+p('M432 860H604L860 1400H176Z', JA)+p('M432 860H604L640 936H396Z', '#ffd057')
        s += p('M434 1056L588 1040L606 1118L446 1140Z', '#c47e00')+g('translate(508 1072) rotate(-6) skewX(-12) scale(1.30 .74)', telegramme())
        return s+lit('#2b5288', '#0c1f3a', '#5b87bf')+assis_lit(806, 1114, .61)
    # aujourd'hui à droite, hier à gauche : la même chambre, coupée en deux par la lumière ; il est sur la ligne
    jour, nuit = 'M620 -20H1100V1400H392Z', 'M-20 -20H620L392 1400H-20Z'
    s = clip(nuit, piece(False))+clip(jour, piece(True)); s += moi(470, 1150, .66, 1, (.80, .40), INK)
    return s


# ---------------------------------------------------------------- C : le quai, hier est dans le reflet
def quai(y):
    s = p(f'M-20 {y}H760V{y+46}H-20Z', INK)+p(f'M-20 {y}H760V{y+8}H-20Z', '#5a5055'); return s+''.join(p(f'M{x} {y+40}H{x+30}V{y+190}H{x}Z', INK) for x in range(40, 760, 165))
def phare(x, y, c, d, l):
    return p(f'M{x-34} {y}L{x-22} {y-250}H{x+22}L{x+34} {y}Z', c)+p(f'M{x+4} {y}L{x+4} {y-250}H{x+22}L{x+34} {y}Z', d)+carre(x-30, y-262, 60, 14, INK)+carre(x-17, y-300, 34, 40, l)+carre(x-3, y-300, 6, 40, INK)+p(f'M{x-24} {y-300}L{x} {y-326}L{x+24} {y-300}Z', INK)
def bateau(x, y, k, c, v): return g(f'translate({x} {y}) scale({k})', p('M-90 0H90L64 34H-66Z', c)+p('M-4 -10V-170L-78 -10Z', v)+p('M8 -10V-150L70 -10Z', v)+tr('M2 0V-180', c, 6))
def pisteC(n):
    j = n == 2; H = 800 if not j else 560; s = fond(JA)
    haut = el(700, H-150, 270, 270, CR_)+p(f'M-20 {H}V{H-70}C180 {H-150} 300 {H-60} 460 {H-90}S760 {H-40} 900 {H-60}L1100 {H-110}V{H}Z', JF)
    s += haut+(bateau(240, H-24, .62, INK, PAP) if 1 else '')+phare(980, H-20, PAP, SA, CR_)
    s += p(f'M-20 {H}H1100V1420H-20Z', BF if not j else BN)
    if not j:
        r = random.Random(4)
        for i in range(26): u = i/25; y = H+14+u*u*520; w = (260-150*u)*r.uniform(.5, 1); s += p(f'M{700-w+r.uniform(-30, 30):.0f} {y:.0f}h{2*w:.0f}l-14 {5+11*u:.0f}h{-2*w+30:.0f}Z', CR_)
        s += vagues(3, H+30, 1340, '#2b63a8')+quai(960)+moi(560, 960, .47, 1)
    else:
        # sous le quai : la nuit d'hier, à l'envers
        r = random.Random(9); s += ''.join(el(r.uniform(0, 1080), r.uniform(790, 1340), a, a, MER) for a in [r.choice((2.5, 3, 4)) for _ in range(60)])
        s += el(700, 2*H+150-0, 0, 0, JA); y = 660; s += quai(y).replace(f'V{y+190}', f'V{y+46}'); m = moi(560, y, .47, 1); s += m
        refl = homme(vide=JA, mar=(16, -346), mav=MAIN, tete=-9, main_av=False)
        s += el(330, 1080, 120, 120, JA)+el(378, 1050, 110, 110, BN)
        s += g(f'translate(560 {y+52}) scale(.47 -.47)', homme(vide=BL, mar=(16, -346), mav=MAIN, tete=-9, main_av=False)+g('translate(-148 -504) rotate(-9)', p('M-54 -68H54V68H-54Z', MER)))
        for yy in range(760, 1340, 58): s += p(f'M{-20} {yy}h{300+(yy*7)%240}l-10 5H-20ZM{640+(yy*5)%200} {yy+22}H1100v5H{650+(yy*5)%200}Z', '#143258')
        for yy in (764, 826, 890, 954): s += p(f'M470 {yy}q90 -12 190 0v7q-100 -12 -190 0Z', BN)
    return s


if __name__ == '__main__':
    Path(OUT_).mkdir(parents=True, exist_ok=True)
    for q, f in (('A', pisteA), ('B', pisteB), ('C', pisteC)):
        for n in (1, 2): cv2.imwrite(f'{OUT_}/{q}{n}.jpg', cv2.cvtColor(image(f(n)), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 92])
