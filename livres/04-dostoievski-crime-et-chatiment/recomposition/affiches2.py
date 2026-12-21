"""Livre 4 · lot 2 en affiches (18, 20, 23, 26a, 26b, 27a, 27b). Même règle que affiches.py.
PYTHONPATH=outils python3 livres/04-dostoievski-crime-et-chatiment/recomposition/affiches2.py [18 20 ...]"""
import math, random, sys
from pathlib import Path
import planches as Q
P27B = Q.p27b
import affiches as A
from affiches import (L, p, tr, el, g, clip, poly, lissage, HOMME, TRAMES, ROUGE, INK, OCRE, SABLE, CREAM, NOIX, BRUN, LAME, ET, _c)

BORDEAUX = '#7d1524'


def petit(x, y, h, col=INK): return g(f'translate({x} {y})', p(poly([(u*h, -v*h) for u, v in lissage(HOMME)]), col))


def p18():
    """Même mur et même rectangle de lumière qu'au 17 : elle n'est plus là, tout est rouge."""
    s = p('M-10 -10H1100V1400H-10Z', ROUGE) + g('', L(13, 1), 1)
    s += p('M-10 1058H1100V1400H-10Z', BORDEAUX) + p('M-10 1048H1100V1074H-10Z', INK) + p('M-10 1080H1100V1089H-10Z', SABLE)
    s += (f'<path d="M-10 -10H1100V1400H-10ZM356 96V1052L300 1400H930L846 1052V34Z" fill="{INK}" fill-rule="evenodd" opacity=".90"/>')
    s += p('M846 34L880 18V1052L972 1400H930L846 1052Z', INK, op=.45) + p('M846 34L880 18V1052H846Z', 'url(#tr_n)')
    # le geste du 15, encore ; et le panier de Lizaveta, renversé
    x = _c.get(15) or (L(15, 0), _c[15])[1]
    hache = ''.join(ET.tostring(y, encoding='unicode') for y in x[7])
    s += g('translate(262 -40)', hache)
    s += g('translate(500 924) rotate(-34) scale(.92)', tr('M-96 8C-98 -190 92 -190 98 8', INK, 16) + p('M-120 0H120L88 138Q0 154 -88 138Z', INK) + p('M-132 -8Q0 -24 132 -8V16Q0 6 -132 16Z', INK))
    return s


def piece(X, Y, r):
    s = el(X, Y, r, r, OCRE)
    s += f'<circle cx="{X}" cy="{Y}" r="{r*.955:.1f}" fill="none" stroke="{INK}" stroke-width="{r*.05:.1f}" stroke-dasharray="{r*.012:.2f} {r*.0253:.2f}"/>'
    s += f'<circle cx="{X}" cy="{Y}" r="{r*.878:.1f}" fill="none" stroke="{INK}" stroke-width="{r*.016:.1f}"/>'
    for i, c in enumerate('РУБЛЬ'):
        a = 212 - i*16
        s += g(f'translate({X+math.sin(math.radians(a))*r*.72:.1f} {Y-math.cos(math.radians(a))*r*.72:.1f}) rotate({a-180:.1f})',
               f'<text x="0" y="{r*.06:.0f}" text-anchor="middle" font-family="DejaVu Serif" font-weight="bold" font-size="{r*.18:.0f}" fill="{INK}">{c}</text>')
    return s


def p20():
    """Le porche du plan validé ; une pierre énorme, et la pièce du 2 prise dessous."""
    s = L(20, range(0, 142))
    s += p('M-10 1130L1100 1066V1400H-10Z', INK)
    s += clip('M0 0H1080V1360H0Z', piece(664, 1098, 176))
    s += p('M488 1098A176 176 0 0 0 840 1098L850 1180Q700 1320 520 1240Z', 'url(#pt_n)', op=.5)
    # la pierre : trois faces, aucun contour
    s += p('M64 1090L128 770L330 574L640 520L900 640L1032 880L1010 1066L560 1140Z', NOIX)
    s += p('M330 574L640 520L900 640L700 742L402 760Z', SABLE)
    s += p('M128 770L330 574L402 760L300 1112L64 1090Z', BRUN)
    s += p('M900 640L1032 880L1010 1066L742 1110L700 742Z', INK)
    s += p('M402 760L700 742L742 1110L560 1140L300 1112Z', 'url(#tr_n)', op=.55)
    s += p('M330 574L402 760L128 770Z', OCRE)
    s += p('M64 1090L300 1112L560 1140L1010 1066L1004 1088L560 1166L300 1136L70 1112Z', INK)
    return s


def p23():
    """L'ombre du juge occupe tout ; en face, un homme minuscule. La fumée dessine déjà les menottes."""
    s = L(23, 0, 1)
    s += p('M-10 1118H1100V1400H-10Z', INK) + p('M-10 0H1100V125L-10 687Z', INK, op=.81)
    juge = ''.join(ET.tostring(x, encoding='unicode') for x in _c[23][15] if x.tag == 'path')
    s += p('M-20 1130V313Q144 176 311 243Q456 298 446 463L488 509L463 529L470 551Q430 566 390 535Q405 568 464 577Q465 648 380 649L356 700Q560 780 604 1000L618 1130Z', INK, op=.93)
    s += p('M472 548L596 494L601 506L477 561Z', CREAM) + el(600, 499, 12, 12, ROUGE)
    # fumée : deux bracelets ouverts et leur chaîne
    f = lambda d, w: tr(d, CREAM, w, .92)
    s += f('M604 486C640 440 560 420 548 380', 13)
    s += f('M548 380C500 250 640 210 716 290C780 372 716 500 622 500', 27)
    for x, y, q in [(752, 418, 20), (788, 446, 62), (818, 484, 24), (850, 516, 58)]:      # maillons
        s += g(f'translate({x} {y}) rotate({q})', el(0, 0, 25, 13, 'none', CREAM, 10, .92))
    s += f('M872 548C838 660 924 730 996 686C1062 640 1048 530 966 516', 27)
    s += f('M966 516C930 508 960 440 990 400C1020 350 960 290 984 220C1004 160 960 90 976 -20', 9)
    # lui
    x, y = 872, 1120
    s += p(f'M{x-250} 1120L{x+90} 1120L{x+240} 1400H{x-420}Z', NOIX)
    s += tr(f'M{x+34} {y-96}V{y}M{x-22} {y-48}V{y}M{x-22} {y-48}H{x+34}', INK, 7)
    s += p(poly(lissage([(x-54, y, 1), (x-46, y-52), (x-30, y-66), (x-6, y-70), (x-8, y-104), (x+2, y-128), (x+8, y-134, 1), (x-2, y-146), (x, y-164), (x+14, y-170), (x+27, y-160), (x+26, y-142), (x+19, y-132, 1),
                          (x+32, y-118), (x+34, y-84), (x+28, y-44), (x-4, y-42), (x-28, y-40), (x-34, y, 1)], 8)), INK)
    return s


def p26a():
    """Le miroir du 25, au même endroit, éclate ; Napoléon tombe en morceaux."""
    s = p('M-10 -10H1100V1400H-10Z', INK) + g('', L(25, 1), .5) + p('M-10 -10H1100V1400H-10Z', INK, op=.55)
    s += el(567, 628, 414, 554, OCRE) + el(567, 628, 392, 532, ROUGE) + clip('M175 628A392 532 0 1 1 959 628A392 532 0 1 1 175 628Z', p('M-10 -10H1100V250L-10 860Z', INK, op=.5))
    verre = 'M193 628A374 513 0 1 1 941 628A374 513 0 1 1 193 628Z'
    bic = ''.join(ET.tostring(x, encoding='unicode') for x in [_c[25][8]])
    for (d, (dx, dy), a, (cx, cy)), col in zip(Q.MORCEAUX, (SABLE, SABLE, OCRE, CREAM, SABLE)):
        fond = p('M0 0H1100V1400H0Z', col) + (p('M222 567L819 310L888 456L224 736Z', CREAM) if col == SABLE else '')
        s += g(f'translate({dx} {dy}) rotate({a} {cx} {cy})', clip(d, clip(verre, fond + g('translate(568 619) scale(1.16) translate(-568 -619)', bic))))
    for q in ['M150 330L214 300L196 392Z', 'M960 236L1020 286L948 300Z', 'M1000 700L1052 742L984 790Z', 'M82 806L150 830L96 884Z', 'M520 1230L596 1262L540 1322Z', 'M930 1160L990 1180L950 1250Z']:
        s += p(q, SABLE)
    return s


def p26b():
    """Retour au plan 1 : à la place du fer, un éclat de miroir. Son ombre est toujours celle de la hache."""
    s = L(1, range(0, 140))
    z = list(_c[1][144]); lame = next(x for x in z if x.tag == 'g')
    oeil = list(lame)
    k = lambda *r: ''.join(ET.tostring(oeil[i], encoding='unicode') for i in r)
    E = 'M140 283Q340 376 548 352L508 446L566 536L520 640Q360 690 167 922Q60 631 140 283Z'
    s += g('translate(26 30) rotate(13 778 536)', p(E, INK))
    vis = p('M0 200H700V1000H0Z', '#f6f0e4') + k(1, 2, 3, 4, 5, 6, 7, 8, 9)
    vis += p('M548 352L508 446L566 536L520 640L470 654L516 536L462 446L500 340Z', INK, op=.0)
    s += g('rotate(13 778 536)', clip(E, vis))
    for q in ['M752 190L934 150L1010 262L880 330Z', 'M760 470L842 520L770 590Z', 'M250 1010L372 960L350 1096Z', 'M870 860L960 900L884 960Z']:
        s += g('translate(16 20)', p(q, INK)) + p(q, '#f6f0e4')
    s += p('M752 190L934 150L858 306L820 286Z', INK) + p('M250 1010L372 960L310 1056Z', '#c9a227')
    return s


def toits(x0, y0, x1, y1, r):
    """Pâté de maisons vu du ciel : masses noires, arêtes de toit, fenêtres allumées."""
    s = p(f'M{x0} {y0}H{x1}V{y1}H{x0}Z', INK); x = x0
    while x < x1:
        w = min(r.randint(110, 190), x1-x); y = y0
        while y < y1:
            h = min(r.randint(120, 210), y1-y)
            c = r.choice([NOIX, INK, '#33282a', NOIX])
            s += p(f'M{x+5} {y+5}h{w-10}v{h-10}h{-w+10}Z', c)
            if w > 70 and h > 70:
                m = w/2
                s += p(f'M{x+5} {y+5}L{x+m} {y+m*.8:.0f}V{y+h-m*.8:.0f}L{x+5} {y+h-5}Z', INK, op=.55)
                if r.random() < .6: s += p(f'M{x+w*.66:.0f} {y+h*.3:.0f}h18v18h-18Z', OCRE)
                if r.random() < .3: s += p(f'M{x+w*.2:.0f} {y+h*.62:.0f}h20v20h-20Z', ROUGE)
            y += h
        x += w
    return s


def p27a():
    """« Va au carrefour » : les rues dessinent une croix. La foule au bord, lui seul au centre."""
    s = p('M-10 -10H1100V1400H-10Z', SABLE)
    r = random.Random(11)
    for y in range(0, 1400, 46):
        for i in range(-1, 13):
            x = i*92 + (y//46 % 2)*46
            s += tr(f'M{x} {y}h92M{x} {y}v46', OCRE, 3, .8)
    a, b, c, d = 408, 672, 352, 612       # rue verticale, rue horizontale
    ombre = lambda x0, y0, x1, y1: p(f'M{x0} {y0}H{x1}V{y1}H{x0}Z', INK, op=.8)
    s += ombre(a, -20, a+58, c) + ombre(a, d, a+58, 1400) + ombre(-20, c, a, c+44) + ombre(b, c, 1100, c+44)
    for q in [(-60, -60, a, c), (b, -60, 1160, c), (-60, d, a, 1440), (b, d, 1160, 1440)]: s += toits(*q, r)
    foule = [(500, 90), (610, 150), (640, 250), (520, 214), (70, 470), (150, 560), (240, 450), (320, 560), (760, 470), (850, 566), (930, 460), (1020, 550), (500, 800), (636, 860), (560, 960), (648, 1050), (520, 1130), (600, 1250)]
    for x, y in foule:
        s += p(f'M{x-9} {y}L{x+9} {y}L{x+84} {y+66}L{x+62} {y+78}Z', INK, op=.55) + el(x, y, 15, 12, INK) + el(x, y-2, 8, 8, NOIX)
    x, y = 540, 486
    s += p(f'M{x-12} {y}L{x+14} {y-2}L{x+138} {y+100}L{x+104} {y+122}Z', INK) + el(x, y, 24, 19, INK) + el(x, y-3, 12, 12, ROUGE)
    return s


PL = {'18': p18, '20': p20, '23': p23, '26a': p26a, '26b': p26b, '27a': p27a, '27b': P27B}
if __name__ == '__main__':
    Q.PLANS = PL
    out = Path('out/crime-affiches'); out.mkdir(parents=True, exist_ok=True)
    d = Q.riso.defs; Q.riso.defs = lambda n: d(n) + TRAMES
    for n in (sys.argv[1:] or PL): Q.rendre(n, out)
