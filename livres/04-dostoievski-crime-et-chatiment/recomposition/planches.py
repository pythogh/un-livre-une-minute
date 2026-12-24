"""Livre 4 · planches recomposées (fixes, à valider). Depuis la racine du dépôt :
PYTHONPATH=outils python3 livres/04-dostoievski-crime-et-chatiment/recomposition/planches.py [2 9 11 ...]
Réutilise les calques de dessins.json. Sorties : out/crime-recomposition/pNN.png et .svg"""
import copy, io, json, sys, xml.etree.ElementTree as ET
from pathlib import Path
from types import SimpleNamespace
import numpy as np, resvg_py
from PIL import Image

INK, OCRE, SABLE, CREAM = '#241e21', '#c49a36', '#dcbd72', '#f6e8cb'
ROUGE, BRUN, NOIX, BORDEAUX = '#bc2332', '#806045', '#463330', '#7d1b26'
ICI = Path(__file__).resolve()
DEFS = ICI.with_name('defs.svg').read_text()      # filtres et motifs de ce livre, repris de l'ancien moteur supprimé le 24 décembre 2026
riso = SimpleNamespace(defs=lambda n=3: DEFS)      # les scripts de ce livre appellent Q.riso.defs(3)
_d = json.load(ICI.parents[1].joinpath('dessins.json').open())
_c = {}


def L(n, *idx):
    """Calques idx de la planche validée n, sans filtre."""
    if n not in _c:
        a, b = _d[str(n)]
        _c[n] = ET.fromstring('<svg>' + a + (b or '') + '</svg>')
    z = _c[n]; out = ''
    for i in idx:
        for j in (i if isinstance(i, range) else [i]):
            x = z[j]
            if x.tag == 'filter' or x.get('filter', '').startswith('url(#') and x.tag == 'rect':
                continue
            x = copy.deepcopy(x); x.attrib.pop('filter', None)
            out += ET.tostring(x, encoding='unicode')
    return out


def p(d, fill='none', st='none', w=6, op=1, extra=''):
    return (f'<path d="{d}" fill="{fill}" stroke="{st}" stroke-width="{w}" stroke-linecap="round" '
            f'stroke-linejoin="round" opacity="{op}" {extra}/>')


def tr(d, st=INK, w=6, op=1): return p(d, 'none', st, w, op)
def el(x, y, rx, ry, fill, st='none', w=6, op=1):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{st}" stroke-width="{w}" opacity="{op}"/>'
def g(t, s, op=1): return f'<g transform="{t}" opacity="{op}">{s}</g>'
_k = [0]
def clip(d, s, t=''):
    _k[0] += 1; i = f'cl{_k[0]}'
    return f'<clipPath id="{i}"><path d="{d}"/></clipPath><g transform="{t}"><g clip-path="url(#{i})">{s}</g></g>'
def poly(pts): return 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + 'Z'


PLANCHER = lambda op=.55, lum='', : (L(2, 0, 1) + p('M-10 -10h1100v1380h-1100Z', INK, op=op) + lum + L(2, 4))
LAME = 'M-91 -69L40 -70Q139 -71 214 -149Q277 -8 218 129Q124 66 40 65L-91 62Z'
MANCHE = 'M-25 34L-35 -800Q-8 -825 27 -808L32 46Z'
HACHE = L(10, 10)[:0] + ''.join(ET.tostring(x, encoding='unicode') for x in _c[10][10])
OMBRE_HACHE = p(MANCHE, INK) + p(LAME, INK)


# ---------------------------------------------------------------- objets
def bourse(ouverte=False):
    """Bourse de cuir rouge serrée par un cordon, centre (0, 0), environ 330 x 360."""
    s = p('M-52 -92C-92 -60 -168 8 -166 92C-164 168 -92 188 4 187C104 187 168 160 166 86C164 6 92 -58 54 -92Z', ROUGE, INK, 9)
    s += p('M96 -48C150 6 166 40 166 86C168 160 104 187 4 187C-30 187 -62 185 -90 177C10 176 96 150 112 70C118 28 112 -14 96 -48Z', BORDEAUX)
    s += p('M-52 -92C-62 -128 -98 -150 -104 -176C-78 -166 -66 -190 -44 -186C-24 -164 -8 -196 12 -190C30 -166 48 -196 70 -184C80 -160 100 -174 112 -162C98 -140 62 -124 54 -92Z', ROUGE, INK, 9)
    s += tr('M-34 -166Q-30 -128 -18 -104M20 -168Q14 -132 14 -106M72 -160Q46 -132 38 -104', BORDEAUX, 7)
    s += tr('M-34 -70Q-74 -20 -92 34M-6 -66Q-14 -26 -18 6M28 -68Q48 -30 56 4', BORDEAUX, 7)
    s += tr('M-128 64Q-128 16 -92 -22', CREAM, 8)
    s += p('M-60 -100Q0 -78 62 -100L60 -76Q0 -54 -58 -76Z', SABLE, INK, 6)
    s += tr('M46 -84C112 -96 152 -58 206 -74', INK, 17) + tr('M46 -84C112 -96 152 -58 206 -74', SABLE, 8)
    s += tr('M44 -80C92 -40 126 -46 164 -6', INK, 17) + tr('M44 -80C92 -40 126 -46 164 -6', SABLE, 8)
    s += p('M200 -90L236 -84L250 -52L212 -52Z', OCRE, INK, 6) + p('M152 -16L182 -10L190 24L154 20Z', OCRE, INK, 6)
    s += el(48, -86, 17, 15, SABLE, INK, 6)
    return s


def tranche(r=112):
    s = el(9, 12, r + 2, r + 2, INK) + el(6, 8, r, r, BRUN, INK, 7) + el(0, 0, r, r, OCRE, INK, 8)
    s += el(0, 0, r - 14, r - 14, 'none', INK, 3)
    s += f'<circle r="{r-7}" fill="none" stroke="{INK}" stroke-width="7" stroke-dasharray="2 10.6"/>'
    s += tr(f'M{-r+26} -14A{r-26} {r-26} 0 0 1 -30 {-r+32}', CREAM, 6)
    return s


def piece_bicorne():
    s = tranche()
    s += p('M-34 78Q-44 40 -14 26L-10 14Q-36 6 -34 -18L-30 -28L38 -28Q42 -14 38 -6L51 10L41 14L42 24L35 29L37 38Q28 46 12 42L14 52Q44 60 52 78Q10 96 -34 78Z', INK)
    s += p('M-78 -8Q-70 -34 -44 -52Q-6 -84 38 -58Q66 -40 80 -20Q84 -10 74 -8Q10 -34 -66 2Q-78 4 -78 -8Z', INK)
    s += el(8, -46, 9, 9, OCRE)
    return s


def piece_aigle():
    demi = ('M0 -34L-8 -40Q-12 -62 -28 -62L-46 -52L-31 -48Q-27 -38 -24 -28Q-34 -44 -60 -50Q-52 -40 -60 -36Q-70 -36 -78 -40'
            'Q-70 -24 -78 -18Q-74 -8 -66 -6L-74 4Q-62 12 -54 10L-58 22Q-44 24 -36 14Q-34 26 -26 32L-46 50L-38 54L-50 62L-34 62L-22 50L-14 46L-20 74L0 84Z')
    s = tranche() + p(demi, INK) + g('scale(-1 1)', p(demi, INK))
    s += p('M-14 -72L-16 -88L-7 -80L0 -92L7 -80L16 -88L14 -72Z', INK)
    s += p('M-15 -14H15V10Q12 24 0 30Q-12 24 -15 10Z', OCRE) + tr('M0 -8V20M-9 4H9', INK, 4)
    return s


TESSONS_OMBRE = 'M330 930L470 1010L700 1120L980 1230L900 1010L700 900Z'
def fleur(x, y, x2, y2, r=34, a=0):
    s = tr(f'M{x2} {y2}Q{(x+x2)/2+18} {(y+y2)/2-22} {x} {y}', INK, 15) + tr(f'M{x2} {y2}Q{(x+x2)/2+18} {(y+y2)/2-22} {x} {y}', BRUN, 6)
    pet = ''.join(f'<ellipse cx="0" cy="{-r*.62}" rx="{r*.42}" ry="{r*.56}" transform="rotate({k*60+a})" fill="{ROUGE}" stroke="{INK}" stroke-width="5"/>' for k in range(6))
    return s + g(f'translate({x} {y})', pet + el(0, 0, r*.3, r*.3, SABLE, INK, 4))
def feuille(x, y, a, s=1):
    return g(f'translate({x} {y}) rotate({a}) scale({s})', p('M0 0Q18 -44 74 -40Q66 8 0 0Z', INK) + tr('M10 -6Q34 -24 58 -32', BRUN, 4))


def pot(dir=(1, 1)):
    """Pot de fleurs brisé, vu en plongée ; même place dans 16 et 17."""
    s = g('translate(26 30)', p('M352 902L470 800L640 850L600 1010L420 1046ZM620 980L770 880L890 960L810 1080L660 1090Z', INK), .55)
    # terre
    s += p('M430 1006Q452 928 540 922Q600 880 668 912Q748 916 770 982Q812 1020 758 1052Q700 1092 622 1072Q560 1100 512 1066Q438 1062 430 1006Z', INK)
    s += ''.join(el(x, y, r, r*.8, NOIX) for x, y, r in [(520,990,15),(566,948,11),(640,940,16),(700,968,12),(735,1016,16),(660,1040,13),(590,1050,11),(604,996,19),(690,1010,9),(486,1024,9)])
    s += ''.join(el(x, y, r, r*.8, INK) for x, y, r in [(404,1082,12),(368,1056,7),(820,1070,12),(846,1036,7),(560,1122,11),(692,1126,8),(786,1106,7)])
    # grand tesson : col et flanc du pot
    s += p('M318 812L520 742L552 806L520 912L432 984L352 930Z', ROUGE, INK, 9)
    s += p('M520 742L552 806L520 912L432 984L404 962L482 884L506 800Z', BORDEAUX)
    s += p('M296 800L512 712L540 768L326 858Z', ROUGE, INK, 9) + p('M470 730L512 712L540 768L494 788Z', BORDEAUX)
    s += tr('M322 808L444 758', CREAM, 7)
    # fond du pot
    s += p('M664 1092Q690 1034 768 1036Q848 1044 852 1098Q844 1150 760 1152Q676 1148 664 1092Z', ROUGE, INK, 9) + el(758, 1094, 58, 34, BORDEAUX, INK, 5) + el(758, 1096, 12, 8, INK)
    # éclats
    s += p('M792 838L884 812L918 892L826 922Z', ROUGE, INK, 8) + p('M884 812L918 892L880 904L858 820Z', BORDEAUX)
    s += p('M396 1100L470 1088L452 1152Z', ROUGE, INK, 7) + p('M600 836L648 806L668 850Z', ROUGE, INK, 7)
    s += p('M930 1010L972 990L966 1034Z', BORDEAUX, INK, 6) + p('M268 984L300 960L312 1004Z', BORDEAUX, INK, 6)
    # plante couchée
    s += feuille(640, 960, -20, 1.1) + feuille(690, 960, 30, 1) + feuille(600, 976, 190, .9)
    s += fleur(772, 730, 640, 960, 48, 10) + fleur(884, 746 + 20, 660, 964, 43, 35) + fleur(672, 700, 622, 964, 40, 0)
    return s


POT = 'translate(610 1040) scale(.88) translate(-600 -950)'      # même place au 16 et au 17


# ---------------------------------------------------------------- planches
def p2(face='bicorne'):
    lum = L(2, 3)
    s = PLANCHER(.45, lum)
    ombre = p('M724 238Q788 217 866 241L836 751L858 1480H672L712 866Z', INK) + p('M140 283Q410 408 675 327L936 307L950 615L713 634Q420 672 167 922Q60 631 140 283Z', INK)
    s += g('rotate(13 778 536)', ombre, .9)
    s += g('translate(250 1010) rotate(-12)', el(-20, 150, 190, 52, INK, op=.7)) + g('translate(262 930) rotate(-9) scale(1.06)', bourse())
    s += el(668, 1112, 128, 46, INK, op=.75) + g('translate(706 1010) rotate(8) scale(1.22)', piece_bicorne() if face == 'bicorne' else piece_aigle())
    return s


def dos():
    """Raskolnikov de dos, pieds en (0, 0), hauteur 372. Moitié éclairée à droite."""
    jambes = 'M-34 -120L-40 -12L-54 -4L-52 2H-14L-10 -12L-3 -104L6 -12L12 2H50L52 -4L36 -12L34 -120Z'
    corps = ('M-18 -322L-16 -304Q-54 -296 -66 -270Q-78 -230 -86 -158L-88 -132Q-84 -116 -72 -122L-64 -140L-58 -98Q-30 -88 0 -90Q30 -88 58 -98'
             'L64 -140L72 -122Q84 -116 88 -132L86 -158Q78 -230 66 -270Q54 -296 16 -304L18 -322Z')
    tete = 'M-24 -346Q-28 -374 0 -378Q28 -374 24 -346Q22 -322 12 -314Q0 -308 -12 -314Q-22 -322 -24 -346Z'
    s = p(jambes, INK, INK, 4) + p(corps, INK, INK, 5) + el(-24, -340, 5, 9, INK) + el(24, -340, 5, 9, BRUN, INK, 3) + p(tete, INK, INK, 4)
    s += clip(jambes, p('M2 -130H70V-14H2Z', NOIX)) + clip(corps, p('M1 -400H100V-80H1Z', BRUN))
    s += clip(tete, p('M1 -400H40V-300H1Z', NOIX)) + tr('M8 -368Q18 -362 20 -346', SABLE, 3)
    s += p('M-28 -306Q0 -292 28 -306L32 -290Q0 -274 -32 -290Z', INK)
    s += tr('M1 -280V-92', INK, 5) + tr('M56 -262Q58 -200 64 -140', INK, 4) + tr('M-56 -262Q-58 -200 -64 -140', BRUN, 3)
    s += p('M4 -204H46V-188H4Z', NOIX, INK, 3) + el(14, -196, 4, 4, OCRE) + el(37, -196, 4, 4, OCRE) + tr('M-8 -196H-46', BRUN, 4)
    s += p('M66 -142L74 -114Q84 -112 88 -132L86 -146Z', CREAM, INK, 3) + tr('M68 -266Q78 -226 85 -164', SABLE, 4)
    return s


def p9():
    s = L(9, range(0, 232)) + L(9, 235, 236, 237)
    passant = ''.join(ET.tostring(x, encoding='unicode') for x in _c[9][232])
    for x, y, k in [(885, 1000, 1.02), (1010, 1096, 1.3), (118, 806, .74), (214, 838, .8)]:
        s += g(f'translate({x} {y}) scale({k})', passant)
    # son ombre au sol : mêmes appuis, étirée vers nous, et elle tient la hache
    o = p('M500 846L558 846L570 930L584 846L636 846L644 960L668 1010Q684 1090 664 1160Q654 1186 612 1190L552 1200L540 1222Q556 1262 530 1296Q498 1326 460 1310'
          'Q428 1290 436 1248Q448 1218 484 1204L488 1186L430 1176Q398 1168 392 1130L372 1030L360 1004Q350 976 372 962L404 958Q430 966 426 994L416 1016L446 1100L464 1010L486 960Z', INK)
    o += g('translate(196 1046) rotate(69)', p('M-25 34L-26 -300L25 -300L32 46Z', INK) + p(LAME, INK))
    s += g('', o, .93) + g('translate(568 850) scale(1.3)', dos())
    return s


def p11():
    s = p('M-10 -10h1100v1380h-1100Z', ROUGE)
    # doublure matelassée
    for k in range(-16, 20):
        s += tr(f'M{k*96} -20L{k*96+800} 1400', BORDEAUX, 4) + tr(f'M{k*96+400} -20L{k*96-400} 1400', BORDEAUX, 4)
    s += p('M-10 -10H1090V250L-10 760Z', INK, op=.30)
    # col et bord gauche du manteau
    s += p('M-20 -20H150Q96 300 120 700Q130 1080 60 1400H-20Z', INK) + tr('M168 -20Q112 300 138 700Q150 1080 82 1400', SABLE, 5, 1)
    s += tr('M112 40Q70 320 88 700Q96 1040 36 1330', BRUN, 5)
    # poche intérieure et faux gage ficelé
    s += g('translate(330 890) rotate(-7)', p('M-86 -92H112V120H-86Z', SABLE, INK, 8) + p('M66 -92H112V120H66Z', OCRE) + tr('M-86 -30H112M14 -92V120', INK, 13) + tr('M-86 -30H112M14 -92V120', OCRE, 6)
           + tr('M14 -30L44 -58M14 -30L52 -14', INK, 12) + tr('M14 -30L44 -58M14 -30L52 -14', OCRE, 5) + el(14, -30, 11, 11, OCRE, INK, 5) + tr('M-70 -76L-28 -92M112 60L66 88', BRUN, 5))
    s += p('M196 966L508 926L524 1250Q360 1306 214 1276Z', BORDEAUX, INK, 9) + p('M196 966L508 926L511 976L199 1016Z', NOIX, INK, 8)
    s += f'<path d="M222 1040L230 1254Q364 1280 502 1234L492 1004" fill="none" stroke="{SABLE}" stroke-width="5" stroke-dasharray="15 12"/>'
    # hache suspendue, fer en haut
    axe = 'translate(672 420) rotate(180) scale(1.22)'
    s += g('translate(30 26)', g(axe, OMBRE_HACHE), .42)
    boucle = 'M540 40C516 330 534 600 672 612C820 604 830 330 814 40'
    s += p('M490 -20H866V62H490Z', NOIX, INK, 9)
    sangle = (tr(boucle, INK, 66) + tr(boucle, BRUN, 48)
              + f'<path d="{boucle}" fill="none" stroke="{SABLE}" stroke-width="4" stroke-dasharray="13 12"/>')
    s += sangle + g(axe, HACHE.replace(MANCHE, 'M-25 34L-35 -960L27 -960L32 46Z')) + clip('M560 528H940V700H560Z', sangle)
    s += p('M490 -20H866V62H490Z', NOIX, INK, 9) + tr('M512 -10L844 44M512 44L844 -10', SABLE, 5)
    # le pan noir qui se referme
    s += p('M1100 -20H958Q1012 330 968 700Q920 1050 858 1400H1100Z', INK) + tr('M940 -20Q994 330 950 700Q902 1050 840 1400', SABLE, 5)
    for y, x in [(190, 1040), (480, 1040), (770, 1018), (1060, 974)]:
        s += el(x, y, 21, 21, NOIX, OCRE, 5) + el(x-6, y, 3.5, 3.5, OCRE) + el(x+6, y, 3.5, 3.5, OCRE)
    return s


def porte(x, y, w, h, fente=12):
    s = p(f'M{x-46} {y-46}h{w+92}v{h+46}h{-w-92}Z', INK) + p(f'M{x-32} {y-32}h{w+64}v{h+32}h{-w-64}Z', BRUN) + p(f'M{x-12} {y-12}h{w+24}v{h+12}h{-w-24}Z', INK)
    s += p(f'M{x} {y}h{w}v{h}h{-w}Z', ROUGE)
    m = w * .16
    for a, b in [(.07, .42), (.56, .92)]:
        s += p(f'M{x+m} {y+h*a}H{x+w-m*.7}V{y+h*b}H{x+m}Z', 'none', NOIX, 9) + p(f'M{x+m+15} {y+h*a+15}H{x+w-m*.7-15}V{y+h*b-15}H{x+m+15}Z', 'none', SABLE, 4)
    s += el(x+m*.52, y+h*.5, 13, 21, NOIX, INK, 4) + el(x+m*.52, y+h*.5-4, 4.5, 4.5, OCRE) + p(f'M{x+m*.52-2} {y+h*.5}l-4 12h12l-4 -12Z', OCRE)
    if fente:
        s += p(f'M{x-10} {y}h{fente}v{h}h{-fente}Z', CREAM) + p(f'M{x-10} {y+h-9}h{w+10}v9h{-w-10}Z', CREAM)
    return s


def p12():
    s = clip('M-10 -10H1100V700H-10Z', p('M-10 -10H1100V700H-10Z', OCRE) + L(13, 1))
    s += p('M0 -10H1100V120L-20 700V-10Z', INK, op=.78)
    s += p('M200 540H900V640H200Z', NOIX) + p('M-20 480H1100V506H-20Z', INK) + p('M-20 516H1100V524H-20Z', SABLE)
    s += p('M-20 524H1100V700H-20Z', NOIX)
    for x in range(40, 1100, 120):
        s += p(f'M{x} 552h84v160h-84Z', 'none', BRUN, 5)
    s += porte(410, 118, 262, 470)
    # cordon de sonnette
    s += tr('M318 60V430', INK, 13) + tr('M318 60V430', SABLE, 6) + p('M300 426H336L350 486H286Z', OCRE, INK, 6) + el(318, 58, 15, 15, OCRE, INK, 5)
    # murs latéraux
    s += p('M-20 -20H40L250 588V640L-20 1240Z', INK) + tr('M40 -20L250 588', BRUN, 5)
    # marches
    ys = [588, 640, 704, 784, 882, 1002, 1150, 1332, 1560]
    lx = lambda y: 330 - (y-588)*.52
    rx = lambda y: 770 + (y-588)*.40
    bandes = []
    for i in range(len(ys)-1):
        a, b = ys[i], ys[i+1]; m = a + (b-a)*.50
        s += p(poly([(lx(a), a), (rx(a), a), (rx(m), m), (lx(m), m)]), SABLE if i else SABLE)
        s += p(poly([(lx(m), m), (rx(m), m), (rx(m)+0, b), (lx(m), b)]), NOIX)
        s += tr(f'M{lx(m):.0f} {m:.0f}H{rx(m):.0f}', CREAM, 5) + tr(f'M{lx(m):.0f} {b:.0f}H{rx(m):.0f}', INK, 7)
        for f in (.25, .52, .77):
            xx = lx(m) + (rx(m)-lx(m))*f
            s += tr(f'M{xx-30-i*4:.0f} {(a+m)/2:.0f}h{40+i*10}', OCRE, 3+i*.4)
        bandes += [(a, m, 0), (m, b, 1)]
    # ombre à droite, sous la rampe
    s += p('M690 588H800L1120 1420H880Z', INK, op=.62)
    # l'ombre du personnage : elle se plie à chaque marche
    corps = ('M330 1420Q300 1190 372 1010Q388 916 470 884L520 868L522 838Q486 812 492 760L440 760Q432 742 446 734L500 722L512 640Q564 618 618 640L628 722L684 734'
             'Q696 744 688 758L638 760Q646 812 608 838L610 868Q706 890 726 962Q762 1060 730 1110L690 1130Q720 1290 742 1420Z')
    bras = 'M372 1040Q318 900 296 760L288 596Q270 580 274 548Q280 516 296 512L304 484Q318 476 324 492L326 512Q352 510 358 534Q362 570 346 592L362 744Q392 830 470 884L540 990Z'
    pli = p('M650 1000Q690 1050 640 1096Q590 1120 548 1096', 'none', NOIX, 6)
    for a, b, ris in bandes:
        s += clip(f'M-20 {a}H1100V{b}H-20Z', g('translate(12 0)' if ris else '', p(corps, INK) + p(bras, INK)), '') if a < 1400 else ''
    s += clip('M-20 300H1100V588H-20Z', p(bras, INK, op=.9)) + pli
    # rampe
    s += p('M786 520H822V640H786Z', INK, BRUN, 4) + el(804, 512, 24, 22, INK, BRUN, 5)
    for x, y0, y1 in [(858, 590, 800), (918, 690, 960), (988, 800, 1140), (1066, 930, 1340)]:
        s += tr(f'M{x} {y0}V{y1}', INK, 15) + tr(f'M{x-4} {y0}V{y1}', BRUN, 3)
    s += tr('M808 536L1120 1010', INK, 34) + tr('M806 528L1120 1002', OCRE, 7)
    return s


def p16():
    s = PLANCHER(.6, p('M-10 560L1110 300V1010L-10 1290Z', SABLE))
    s += g(POT, pot())
    for a in ['M250 700L176 640', 'M560 660L540 572', 'M960 760L1024 700', 'M1000 1120L1070 1160', 'M250 1100L180 1150']:
        s += tr(a, INK, 15) + tr(a, CREAM, 7)
    return s


def lizaveta():
    """Silhouette à contre-jour, pieds (0, 0), hauteur 470."""
    s = p('M-104 0Q-92 -150 -62 -238L-80 -250Q-92 -330 -50 -356L-20 -372Q-46 -398 -40 -432Q-30 -470 2 -472Q36 -470 44 -432Q48 -396 24 -372L52 -356Q94 -330 82 -250L64 -238Q94 -150 108 0Z', INK)
    s += p('M-52 -360Q0 -334 54 -360Q92 -334 84 -262Q40 -226 0 -220Q-42 -226 -84 -262Q-92 -334 -52 -360Z', ROUGE, INK, 6)
    s += tr('M-44 -346Q-20 -290 -10 -240M46 -346Q30 -300 24 -240', BORDEAUX, 6)
    # tête de profil vers la pièce, fichu ocre noué
    s += p('M-20 -352L-18 -380Q-44 -400 -38 -436Q-28 -472 6 -472Q34 -470 42 -444L44 -430L56 -412L46 -406L48 -396L42 -390L42 -380Q36 -372 20 -374L22 -350Z', INK)
    s += p('M22 -474Q-30 -486 -46 -440Q-52 -396 -26 -372L-34 -348L4 -352L18 -366Q-2 -384 2 -412Q8 -448 34 -458Q32 -470 22 -474Z', OCRE, INK, 6)
    s += p('M14 -368L40 -340L18 -336L6 -354Z', OCRE, INK, 5) + tr('M-32 -430Q-26 -456 0 -464M-34 -404Q-28 -388 -14 -376', BRUN, 4)
    s += tr('M-40 -150Q-50 -70 -58 -14M4 -140Q6 -70 2 -12M46 -150Q58 -70 66 -14', BRUN, 4)
    # baluchon
    s += p('M-104 -206Q-118 -286 -44 -302L-10 -306L14 -304Q104 -300 112 -216Q112 -138 6 -134Q-94 -138 -104 -206Z', CREAM, INK, 8)
    s += p('M60 -292Q112 -270 112 -216Q112 -138 6 -134Q-20 -135 -40 -140Q62 -150 74 -214Q80 -258 60 -292Z', SABLE)
    s += p('M0 -300Q-54 -346 -66 -318Q-60 -294 0 -300ZM0 -300Q44 -352 66 -324Q62 -294 0 -300Z', CREAM, INK, 6) + el(0, -300, 14, 13, SABLE, INK, 5)
    s += tr('M-14 -286Q-50 -250 -60 -206M4 -284Q6 -240 -4 -200M18 -286Q50 -250 56 -210', BRUN, 5)
    s += p('M-86 -316Q-134 -226 -98 -178Q-60 -150 -4 -156Q8 -166 -4 -176Q-50 -176 -70 -200Q-80 -240 -52 -308Z', INK, NOIX, 3)
    s += p('M86 -316Q136 -226 100 -190Q70 -176 26 -190Q14 -200 26 -210Q60 -206 74 -216Q82 -246 52 -308Z', INK, NOIX, 3)
    return s


def piece17():
    s = L(17, 0, 1, 2)
    s += p('M250 700L744 640L1330 1400H520Z', SABLE) + L(17, 4)
    s += p('M-20 780L1100 600V-30H-20Z', INK)
    s += p('M250 -20H744V640L250 712Z', CREAM)
    for y in range(-20, 760, 86):
        s += tr(f'M250 {y+66}L744 {y}', OCRE, 4)
    s += p('M250 640L744 574V640L250 712Z', SABLE) + tr('M250 640L744 574', INK, 5)
    # porte ouverte à gauche
    s += p('M-10 -20H309V884L-10 1010Z', NOIX, INK, 10) + tr('M237 -23V880L-20 975M176 -16V724L-30 790', OCRE, 5) + tr('M144 -20V684L-30 736', INK, 18)
    s += p('M255 -30H307V884L251 902Z', BRUN, INK, 7)
    s += el(206, 470, 16, 27, OCRE, INK, 5)
    s += p('M737 -30h45v656h-45Z', NOIX, OCRE, 4) + p('M722 628L1100 566V622L735 684Z', NOIX)
    # papier peint du mur de droite, à peine visible
    s += clip('M790 -20H1100V560L790 612Z', g('', L(13, 1), 1)) if False else ''
    for x in range(840, 1100, 90):
        for y in range(40, 560, 110):
            s += g(f'translate({x} {y}) scale(.8)', p('M0 -34Q22 -8 0 0Q-22 -8 0 -34M-24 -6Q-3 -2 0 20Q-22 12 -24 -6M24 -6Q3 -2 0 20Q22 12 24 -6', NOIX))
    return s


def p17():
    s = piece17()
    s += p('M404 690L604 668Q700 800 800 900L880 1010Q930 1080 860 1096Q800 1110 760 1040L700 1010Q520 860 404 690Z', INK, op=.85)
    s += g('translate(502 684) scale(1.2)', lizaveta())
    s += g(POT, pot())
    return s


def p18():
    s = piece17()
    # baluchon ouvert : un carré de toile, quatre coins dénoués
    drap = ('M120 1010Q96 980 116 948Q250 900 350 836Q440 790 470 742Q500 712 536 736Q640 830 760 850Q880 860 976 868Q1010 886 990 920'
            'Q900 990 850 1080Q800 1170 742 1262Q712 1296 676 1270Q600 1180 480 1140Q300 1090 120 1010Z')
    s += g('translate(22 30)', p(drap, INK), .55) + p(drap, CREAM, INK, 9)
    s += p('M990 920Q900 990 850 1080Q800 1170 742 1262Q712 1296 676 1270Q600 1180 480 1140Q620 1130 720 1050Q820 950 990 920Z', SABLE)
    s += p(drap, 'none', INK, 9)
    s += tr('M116 948Q250 960 350 990M536 736Q540 800 580 860M976 868Q880 890 800 930M676 1270Q680 1190 660 1110M300 872Q360 890 400 930M640 806Q650 840 640 870M880 1034Q830 1020 780 1040M560 1156Q560 1110 580 1080', BRUN, 5)
    # linge plié
    s += p('M560 900L800 870L846 966L600 1010Z', OCRE, INK, 7) + tr('M580 936L818 902M594 972L836 938', ROUGE, 9) + p('M590 874L782 850L800 870L560 900Z', CREAM, INK, 6)
    # châle rouge
    s += p('M690 1060Q780 1010 880 1040Q980 1080 1100 1060V1180Q980 1200 890 1150Q800 1110 710 1140Z', ROUGE, INK, 8) + tr('M740 1086Q840 1060 930 1100Q1020 1140 1100 1120', BORDEAUX, 8)
    for i in range(6):
        s += tr(f'M{698+i*3} {1072+i*12}l-34 {4+i*3}', INK, 11) + tr(f'M{698+i*3} {1072+i*12}l-34 {4+i*3}', ROUGE, 5)
    # ombre de la hache
    s += g('translate(408 872) rotate(139) scale(1.2)', p('M-25 34L-35 -1000L27 -1000L32 46Z', INK) + p(LAME, INK), .9)
    return s


def bloc():
    s = p('M-300 -40L-250 -196L238 -196L300 -40Z', CREAM, INK, 9)
    s += p('M-300 -40H300L282 176H-286Z', SABLE, INK, 9)
    s += p('M150 -40H300L282 176H60L110 70Z', BRUN)
    s += p('M150 -40H300L282 176H60L110 70Z', 'none', INK, 0)
    s += p('M-300 -40H300L282 176H-286Z', 'none', INK, 9)
    s += tr('M-262 -10H120M-254 146H40', CREAM, 5)
    for x, y in [(-210, 40), (-130, 88), (-40, 30), (30, 104), (-190, 112), (-90, 10)]:
        s += tr(f'M{x} {y}l22 -14M{x+16} {y+12}l22 -14', BRUN, 5)
    for x, y in [(190, 20), (230, 90), (160, 120)]:
        s += tr(f'M{x} {y}l22 -14M{x+16} {y+12}l22 -14', INK, 5)
    s += tr('M-190 -164L-60 -164M20 -90H190M-150 -100L-90 -100', SABLE, 6)
    s += tr('M-60 -40L-40 0L-66 36L-50 70', NOIX, 6)
    return s


def herbe(x, y, k, f=1):
    d = 'M-3 0Q-12 -139 -78 -155Q-20 -143 -7 -97Q-15 -190 40 -242Q7 -153 15 -47Q39 -118 85 -134Q53 -83 20 0Z'
    return g(f'translate({x} {y}) scale({k*f} {k})', p(d, INK) + tr('M4 -10Q2 -120 24 -190', BRUN, 5))


def p20():
    s = L(20, range(0, 142))
    # creux entre les pavés
    s += p('M250 1120Q420 1052 700 1066L850 1130Q760 1216 540 1216Q330 1210 250 1120Z', INK) + tr('M262 1128Q340 1206 540 1210Q700 1210 800 1160', BRUN, 5)
    s += clip('M0 0H1080V1130H850Q760 1206 540 1206Q330 1200 250 1110L0 1110Z', g('translate(424 1096) rotate(-16) scale(.8)', bourse()))
    s += tr('M252 1122Q330 1206 540 1212Q760 1212 850 1130', INK, 9)
    # bloc soulevé, appuyé sur son arête droite
    s += g('translate(668 880) rotate(17)', bloc())
    s += p('M820 1160Q880 1130 990 1150Q930 1200 830 1190Z', INK, op=.8)
    s += herbe(214, 1190, .62) + herbe(286, 1222, .44, -1) + herbe(948, 1196, .8) + herbe(880, 1226, .5, -1)
    return s


def p23():
    s = L(23, range(0, 18), 18)
    # bureau
    s += p('M300 1010L1100 936V1420H300Z', INK) + p('M270 1002L1100 918V1010L250 1100Z', BRUN, INK, 9) + p('M250 1100L1100 1010V1420H270Z', NOIX, INK, 9)
    s += tr('M300 1022L1100 940', OCRE, 4) + p('M330 1150L620 1120V1400H330Z', 'none', BRUN, 5) + p('M690 1112L1100 1070V1400H690Z', 'none', BRUN, 5)
    s += p('M284 1052L430 1000L500 1022L372 1080Z', CREAM, INK, 5) + tr('M340 1046L432 1014M360 1056L456 1022', BRUN, 4)
    s += g('translate(440 966) scale(.36 .20) rotate(-6 500 500)', L(22, range(6, 17)))
    # Raskolnikov de dos, assis
    dosd = ('M650 1580Q640 1220 676 1120Q700 1060 776 1040L806 1028L808 998Q776 972 772 926Q770 860 838 852Q906 856 908 924Q906 972 876 998L878 1028L908 1040Q986 1062 1008 1124Q1040 1220 1034 1580Z')
    fin = s; s = ''
    s += p(dosd, INK, INK, 6)
    s += tr('M908 924Q906 972 876 998L878 1028L908 1040Q986 1062 1008 1124Q1040 1220 1034 1580', SABLE, 5)
    s += p('M786 1036Q842 1064 898 1036L908 1052Q842 1088 776 1052Z', CREAM, INK, 4)
    s += tr('M842 1080V1580M724 1130Q706 1240 716 1580M962 1130Q980 1240 972 1580', BRUN, 5)
    s += p('M768 914Q760 850 838 842Q918 848 912 918Q900 890 876 940Q842 962 806 942Q784 890 768 914Z', INK)
    s += tr('M806 872Q838 858 872 874', BRUN, 5) + el(770, 932, 9, 16, INK) + el(908, 932, 9, 16, INK, SABLE, 3)
    # dossier de chaise
    s += tr('M620 1580V1230Q840 1180 1064 1230V1580', INK, 34) + tr('M620 1580V1230Q840 1180 1064 1230V1580', BRUN, 18) + tr('M632 1224Q840 1182 1052 1224', SABLE, 4)
    s += tr('M730 1216V1580M842 1206V1580M954 1216V1580', INK, 26) + tr('M730 1216V1580M842 1206V1580M954 1216V1580', BRUN, 12)
    s = fin + g('translate(0 -128)', s)
    return s


MIROIR = lambda: L(25, 5, 6, 7, 8)
MORCEAUX = [  # contour d'après la fissure du 25, déplacement, rotation autour du centre
    ('M689 172L547 371L440 350L365 367L190 320V90H700Z', (-8, 6), -2, (450, 250)),
    ('M547 371L598 424L493 636L424 692L337 673L180 810V318L365 367L440 350Z', (-92, 180), -17, (400, 520)),
    ('M493 636L564 734L416 1052L380 1160H180V810L337 673L424 692Z', (-96, 260), 24, (400, 850)),
    ('M689 172L740 90H1000V690L760 560L598 424L547 371Z', (66, 70), 11, (760, 380)),
    ('M598 424L760 560L1000 690V1160H380L416 1052L564 734L493 636Z', (120, 270), -13, (680, 820)),
]


def p26a():
    s = L(25, 0, 1, 2, 3, 4) + el(567, 628, 354, 493, INK, INK, 8)
    s += tr('M330 330Q300 500 316 700M812 420Q846 600 820 800', NOIX, 6)
    s += L(25, 11, 12)
    verre = 'M213 628A354 493 0 1 1 921 628A354 493 0 1 1 213 628Z'
    corps = clip(verre, MIROIR())
    for d, (dx, dy), a, (cx, cy) in MORCEAUX:
        t = f'translate({dx} {dy}) rotate({a} {cx} {cy})'
        # contour réel du morceau : intersection du verre et du polygone
        s += g(t, clip(verre, g('translate(12 14)', clip(d, p('M0 0H1080V1360H0Z', INK), ''), .6)))
        s += g(t, clip(d, corps + el(567, 628, 351, 490, 'none', INK, 12)) + clip(verre, p(d, 'none', INK, 13) + tr(d, CREAM, 3)))
    for a, x, y, k in [(20, 150, 420, 1), (140, 930, 300, .8), (70, 990, 760, 1.1), (200, 120, 900, .8), (300, 560, 1200, .9)]:
        s += g(f'translate({x} {y}) rotate({a}) scale({k})', p('M-30 14L6 -34L34 20Z', CREAM, INK, 6))
    s += g('translate(300 1180) rotate(-34) scale(1.0)', ''.join(ET.tostring(x, encoding='unicode') for x in list(_c[25][13])[1:]))
    return s


ECLAT = 'M140 283Q340 376 548 352L520 452L566 536L528 640Q360 690 167 922Q60 631 140 283Z'


def p26b():
    s = PLANCHER(.55, L(2, 3))
    T = 'rotate(13 778 536)'
    s += g('translate(24 30)', g(T, p(ECLAT, INK)), .7)
    vis = p(ECLAT, SABLE) + p('M100 250H600V950H100Z', CREAM)
    vis += p('M60 239L285 299L138 957L20 961Z', SABLE) + p('M245 261L300 282L150 900L110 981Z', '#efd9a8')
    vis += p('M470 300L700 260V900H420Z', INK)
    vis += p('M230 470Q374 366 520 478L516 504Q381 425 230 470Z', INK)
    vis += p('M234 577Q390 446 532 588Q386 668 234 577Z', CREAM, INK, 10) + el(395, 567, 53, 53, OCRE) + el(395, 566, 33, 33, INK) + el(409, 551, 10, 10, CREAM)
    vis += p('M244 571Q379 451 518 572Q374 489 244 571Z', INK) + tr('M276 631Q365 676 440 640M245 548L213 548M250 568L198 588', INK, 6)
    s += g(T, clip(ECLAT, vis) + p(ECLAT, 'none', INK, 11) + tr('M190 319Q141 604 216 863', CREAM, 6))
    # morceaux du reflet : bicorne et verre
    def ec(d, x, y, a, k, dedans=''):
        return g(f'translate({x+14} {y+18}) rotate({a}) scale({k})', p(d, INK), .7) + g(f'translate({x} {y}) rotate({a}) scale({k})', clip(d, p('M-300 -300H300V300H-300Z', SABLE) + dedans) + p(d, 'none', INK, 9))
    bic = p('M-260 60Q-220 -90 0 -110Q160 -100 260 60Q60 -20 -260 60Z', INK) + el(20, -44, 26, 26, OCRE)
    s += ec('M-150 -70L20 -150L160 -40L90 110L-90 90Z', 800, 470, 14, 1.15, p('M-300 60L300 -120V-40L-300 140Z', CREAM) + bic)
    s += ec('M-90 -60L70 -80L110 40L-20 100Z', 700, 980, -20, 1.15, p('M-300 0L300 -120V-40L-300 90Z', CREAM))
    s += ec('M-60 -70L80 -20L20 90Z', 300, 1080, 30, 1.1, p('M-100 -90L-10 -110L-20 90L-90 80Z', INK))
    s += ec('M-40 -50L50 -30L10 60Z', 930, 800, 0, 1, p('M-300 0L300 -90V-30L-300 60Z', CREAM))
    s += ec('M-36 -30L40 -40L16 44Z', 520, 1180, 50, 1) + ec('M-30 -30L34 -20L0 40Z', 940, 1120, 10, 1) + ec('M-30 -30L34 -20L0 40Z', 640, 190, 70, 1)
    s += ec('M-26 -30L30 -16L-4 34Z', 120, 1010, 20, 1) + ec('M-26 -30L30 -16L-4 34Z', 470, 940, 120, .9)
    return s


def croix(): return p('M-24 -118H24V-52H78V-4H24V118H-24V-4H-78V-52H-24Z', BRUN, INK, 9) + tr('M-10 -100V100M-62 -36H60', SABLE, 5)


def p27a():
    s = p('M-10 -10h1100v1380h-1100Z', OCRE) + g('', L(13, 1)) + p('M560 -10H1100V1380H-10V1060Z', INK, op=.72)
    # fenêtre et place au loin
    s += p('M-30 60H640V990H-30Z', INK, OCRE, 10)
    vue = p('M-10 80H620V980H-10Z', SABLE) + g('translate(-30 300) scale(.62)', L(27, range(0, 293)))
    s += clip('M-10 90H610V960H-10Z', vue)
    s += p('M388 60h24v930h-24Z', INK) + p('M-30 330H640v20H-30Z', INK) + p('M-30 960H676v46H-30Z', INK, OCRE, 5)
    s += p('M-20 1060H1100V1400H-20Z', NOIX) + p('M-20 1048H1100V1072H-20Z', INK) + p('M-20 1084H1100V1092H-20Z', SABLE)
    for x in range(-30, 1100, 150): s += p(f'M{x} 1126h110v300h-110Z', 'none', BRUN, 6)
    # Sonia
    s += p('M1100 560Q1010 540 930 560L886 566L880 516Q826 524 806 498L806 474L794 462L802 450L786 440L798 424L776 404Q790 380 800 356Q808 262 902 246Q1010 240 1040 330Q1052 400 1012 470L1010 520Q1060 540 1100 560Z', INK, INK, 5)
    s += el(1034, 330, 50, 54, INK) + tr('M812 330Q852 272 926 272M1000 306Q1024 288 1054 300', BRUN, 6)
    s += tr('M776 404Q790 380 800 356Q808 262 902 246', SABLE, 5)
    s += p('M880 560Q960 604 1040 532Q1080 548 1110 570V1400H640Q650 1100 716 860Q760 640 880 560Z', INK)
    # bras tendu
    s += p('M880 690Q720 740 560 672Q430 610 330 556L252 520L226 582L310 634Q440 726 560 796Q700 880 850 880Z', INK, INK, 5)
    s += tr('M880 690Q720 740 560 672Q430 610 330 556L252 520', SABLE, 5)
    # châle ocre
    s += p('M872 560Q950 620 1046 540L1110 566V1050Q960 1000 860 1040Q760 980 690 850Q640 780 660 740Q760 760 820 690Q838 610 872 560Z', OCRE, INK, 9)
    s += tr('M900 600Q850 740 760 830M960 610Q930 780 860 960M1030 580Q1030 780 980 1000', BRUN, 6)
    for i, (x, y) in enumerate([(686, 846), (722, 900), (764, 952), (810, 1000), (856, 1036), (918, 1022), (984, 1012), (1050, 1024)]):
        s += tr(f'M{x} {y}l-10 42', INK, 13) + tr(f'M{x} {y}l-10 42', OCRE, 6)
    # main, cordon, croix
    s += p('M256 520L232 584L214 578Q196 604 184 602Q172 598 178 580L160 582Q146 576 156 560L146 552Q142 538 160 534L190 516Q214 500 256 520Z', CREAM, INK, 7) + tr('M156 560L186 552M178 580L204 564', INK, 5)
    s += p('M246 510L280 528L252 596L220 580Z', OCRE, INK, 6)
    s += tr('M178 588C146 640 160 676 185 712C212 676 220 640 192 592', INK, 13) + tr('M178 588C146 640 160 676 185 712C212 676 220 640 192 592', SABLE, 5)
    s += g('translate(185 800) scale(.76)', croix())
    return s


def p27b():
    """Planche haute : 1080 x 2160, l'écran final correspond aux 1360 px du bas."""
    H = 800
    s = p(f'M-10 -10H1100V{H+1380}H-10Z', SABLE) + el(410, H+270, 205, 206, ROUGE)
    for x, y, k, a in [(640, 330, 1, -8), (770, 270, .7, 8), (560, 470, .5, 4), (880, 420, .55, -6)]:
        s += g(f'translate({x} {y}) rotate({a}) scale({k})', tr('M-42 -9Q-14 -7 0 11Q12 -11 42 -9', INK, 7))
    L(27, 5)
    loin = ''.join(ET.tostring(x, encoding='unicode') for i, x in enumerate(_c[27][5]) if i not in DOME)
    s += g(f'translate(0 {H})', L(27, 2, 3, 4) + g('translate(-8 20)', loin))
    # dôme agrandi ; sa croix est à la place et à la taille de celle de Sonia au 27a
    s += g('translate(185 800) scale(.76)', p('M-24 -118H24V-52H78V-4H24V118H-24V-4H-78V-52H-24Z', INK))
    d = p('M172 880H198V912H172Z', INK) + p('M150 950Q152 906 185 900Q218 906 220 950Z', INK) + p('M140 946H230V962H140Z', INK) + p('M152 958H218V1000H152Z', INK)
    d += p('M56 1104Q52 990 185 976Q318 990 314 1104Z', INK) + tr('M204 992Q268 1012 284 1092M190 992Q232 1024 240 1092M218 992Q300 1010 308 1086', OCRE, 5)
    d += p('M40 1100H330V1120H40Z', INK) + p('M60 1118H310V1260H60Z', INK) + ''.join(p(f'M{x} 1132h15v64h-15Z', OCRE) for x in range(78, 300, 33))
    s += d + g(f'translate(0 {H})', L(27, range(6, 294)))
    return s


DOME = set(range(78, 85))
PLANS = {'02': p2, '02-aigle': lambda: p2('aigle'), '09': p9, '11': p11, '12': p12, '16': p16, '17': p17, '18': p18, '20': p20,
         '23': p23, '26a': p26a, '26b': p26b, '27a': p27a, '27b': p27b}


def rendre(nom, out):
    s = PLANS[nom](); h = 2160 if nom == '27b' and PLANS[nom] is p27b else 1360
    s = __import__('re').sub(r' filter="url\(#papier[0-9]+\)"', '', s)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 {h}">{riso.defs(3)}{s}</svg>'
    (out / f'p{nom}.svg').write_text(svg)
    im = Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=svg, width=1080, height=h))).convert('RGB')
    r = np.random.default_rng(int(nom[:2]))
    n = Image.fromarray((r.normal(0, 1, (h*2//5, 432)) * 30 + 128).clip(0, 255).astype('uint8')).resize((1080, h), Image.BICUBIC)
    a = np.asarray(im).astype('int16') + ((np.asarray(n).astype('int16') - 128) * 10 // 30)[..., None]
    Image.fromarray(a.clip(0, 255).astype('uint8')).save(out / f'p{nom}.png')


if __name__ == '__main__':
    out = Path('out/crime-recomposition'); out.mkdir(parents=True, exist_ok=True)
    for n in (sys.argv[1:] or PLANS):
        rendre(n, out); print(n, flush=True)
