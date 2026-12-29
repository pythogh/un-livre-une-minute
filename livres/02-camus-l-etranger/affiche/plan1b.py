"""Livre 2 · plans 1 et 2, trois autres idées (images fixes, à choisir).
D : à l'asile une fenêtre s'éteint, la nouvelle court sur les fils du télégraphe. E : le facteur à vélo. F : le télégramme sur une table de café, vu d'en haut.
PYTHONPATH=outils python3 …/plan1b.py"""
from plan1 import *
OUT = 'out/camus-plan1b'
def nuit(s, k=0):
    for i, (a, b) in enumerate(L3.NUI): s = s.replace(f'"{a}"', f'"@{i}"')
    for i, (a, b) in enumerate(L3.NUI): s = s.replace(f'"@{i}"', f'"{b}"')
    return s
def etoiles(n, y1, seed=8):
    r = random.Random(seed); return ''.join(el(round(r.uniform(0, 1080)), round(r.uniform(0, y1)), a, a, c) for a, c in ((r.choice((2.5, 3, 4, 5)), CR if i % 5 else JA) for i in range(n)))
def cypres(x, y, k): return g(f'translate({x} {y}) scale({k})', p(poly(lissage([(0, -150, 1), (19, -88), (22, -30), (0, 4, 1), (-22, -30), (-19, -88)], 8)), BF)+p('M0 -146C16 -90 20 -40 2 2C10 -40 8 -100 0 -146Z', BL))


# ------------------------------------------------------------ D
POT = [(196, 1262, 1.), (424, 968, .52), (566, 822, .29), (664, 746, .17), (730, 706, .10)]
def D(j):
    """j = 0 : la nuit, la fenêtre va s'éteindre. j = 1 : le jour, il a le télégramme."""
    s = p('M-10 640C160 560 330 590 470 650C640 560 860 520 1090 600V1400H-10Z', JO)+p('M430 760C560 640 720 610 850 616C960 620 1040 640 1090 660V1400H-10V800C140 730 300 740 430 760Z', JA)
    s += p('M-10 900C200 850 420 900 620 960C800 1010 980 990 1090 950V1400H-10Z', '#ffc94f' if j else JO)
    s += p('M790 662C760 700 640 760 600 830C540 930 560 1010 470 1110C420 1170 330 1260 300 1400H760C760 1260 700 1140 690 1040C680 930 650 880 690 800C720 740 800 710 836 664Z', PAP)
    # l'asile : une longue maison blanche, neuf fenêtres
    s += p('M706 656L640 690H1000L1060 656Z', JF)+carre(706, 520, 330, 140, PAP)+carre(1006, 520, 30, 140, SAB)+carre(696, 506, 350, 18, CR)+carre(806, 452, 126, 208, CR)+carre(912, 452, 20, 208, SAB)+carre(798, 440, 142, 16, CR)+ar(846, 596, 46, 66, BL)+carre(858, 402, 22, 40, CR)+tr('M869 402V380', BF, 4)
    F = [(x, y) for y in (540, 602) for x in (726, 766, 948, 984)]+[(824, 474), (890, 474), (824, 536), (890, 536)]
    s += ''.join(carre(x-3, y-3, 24, 40, CR if x < 806 or x > 932 else PAP)+carre(x, y, 18, 33, BF) for x, y in F)
    s += cypres(676, 664, .84)+cypres(1062, 664, .92)+cypres(640, 676, .6)
    r = random.Random(4)
    for _ in range(26):
        x, y = r.uniform(0, 1080), r.uniform(800, 1330)
        if not 250 < x < 780: s += L20.touffe(x, y, .6+(y-700)/520)
    for x, y, k in ((930, 1130, 1.25), (70, 1020, .9), (880, 900, .7)): s += L20.agave(x, y, k)
    if not j: s = fond(BN)+etoiles(80, 560)+nuit(s)+p('M824 474L760 760L930 760L842 474Z', JA, op=.0)+carre(821, 533, 24, 40, '#ffd873')+carre(824, 536, 18, 33, JA)+tr('M833 536V569', JF, 3)
    else: s = fond(BL)+el(430, 420, 118, 118, JA)+s
    # les poteaux et les fils
    C1 = '#04101f' if not j else INK; H = 1120; tops = []
    for x, y, k in POT:
        s += (p(f'M{x-12*k} {y}L{x+300*k} {y+124*k}h{26*k}L{x+12*k} {y-3*k}Z', JF) if j else '')+p(f'M{x-13*k:.1f} {y}L{x-9*k:.1f} {y-H*k:.1f}h{18*k:.1f}L{x+13*k:.1f} {y}Z', C1); T = []
        for q, (dy, l) in enumerate(((70, 96), (170, 78))):
            yb = y-H*k+dy*k; s += carre(x-l*k, yb, 2*l*k, 15*k, C1)
            for sg in (-1, 1): a = x+sg*(l-12)*k; s += carre(a-7*k, yb-26*k, 14*k, 26*k, (CR if j else '#8fb8ea')); T.append((a, yb-24*k))
        tops.append(T)
    for A_, B_ in zip([[(a-500, b-250) for a, b in tops[0]]]+tops, tops+[[(806, 470)]*4]):
        for (a, b), (c, d) in zip(A_, B_): s += f'<path d="M{a:.1f} {b:.1f}Q{(a+c)/2:.1f} {(b+d)/2+abs(c-a)*.16:.1f} {c:.1f} {d:.1f}" fill="none" stroke="{C1 if j else "#3f6ea8"}" stroke-width="{max(2.2, 5*(abs(c-a)/300)**.5):.1f}"/>'
    if j: return s+(pigeon(292, 322, 1, 1.)+pigeon(338, 362, -1, .9)+pigeon(70, 116, 1, 1.)).replace(BF, INK)+lui(560, 1206, .38, .95, .36)
    # la nouvelle court le long du fil
    for u, r_ in ((.42, 15), (.30, 10), (.19, 7), (.10, 5)):
        (a, b), (c, d) = tops[0][1], tops[1][1]; m = ((a+c)/2, (b+d)/2+abs(c-a)*.16); x = (1-u)**2*a+2*u*(1-u)*m[0]+u*u*c; y = (1-u)**2*b+2*u*(1-u)*m[1]+u*u*d; s += el(round(x, 1), round(y, 1), r_, r_, JA) if u == .42 else ''
    (a, b), (c, d) = tops[0][1], tops[1][1]; m = ((a+c)/2, (b+d)/2+abs(c-a)*.16); s += fil([((1-u)**2*a+2*u*(1-u)*m[0]+u*u*c, (1-u)**2*b+2*u*(1-u)*m[1]+u*u*d) for u in np.linspace(.42, 1, 14)], JA, 6)
    return s


# ------------------------------------------------------------ E
def velo(x, y, k, a=0):
    """Le facteur, de profil, vers la gauche."""
    def roue(cx): return f'<circle cx="{cx}" cy="-92" r="86" fill="none" stroke="{INK}" stroke-width="11"/>'+''.join(tr(f'M{cx} -92L{cx+80*C(b+a):.1f} {-92+80*S(b+a):.1f}', '#4a4448', 3) for b in np.linspace(0, 2*math.pi, 11)[:-1])+el(cx, -92, 9, 9, INK)
    HK, GN, PD = (62, -318), (-40, -214), (-6, -70); GN2, PD2 = (-52, -258), (-34, -140)
    s = roue(-150)+roue(150)+fil([HK, GN2, PD2], '#3a3340', 42)+p('M-58 -146H-14V-126H-74Q-76 -140 -58 -146Z', INK)
    s += tr('M150 -92L-14 -92L50 -266L-96 -258L-14 -92M150 -92L50 -266M-150 -92L-96 -258L-104 -300', CR, 13)+tr('M-104 -300Q-140 -306 -146 -282', INK, 11)+p('M22 -284H92Q96 -268 60 -264H30Z', INK)+el(-14, -92, 22, 22, 'none', INK, 7)
    s += fil([HK, GN, PD], INK, 44)+p('M-30 -76H18V-54H-50Q-50 -68 -30 -76Z', INK)+p(poly(lissage([(24, -304), (100, -304), (96, -400), (52, -500), (8, -506), (-24, -470), (-8, -396)], 8)), BF)+p(poly(lissage([(60, -304), (100, -304), (96, -400), (52, -500), (40, -500), (66, -400)], 8)), BL)
    s += tr('M18 -496L86 -330', CR, 9)+p('M60 -372L132 -350L120 -262L46 -286Z', JF)+p('M62 -376L134 -354L128 -312L54 -336Z', JO)+el(92, -324, 5, 5, CR)
    s += fil([(10, -470), (-58, -390), (-132, -292)], BF, 34)+el(-136, -288, 17, 17, INK)
    s += carre(-14, -536, 34, 40, INK)+p(poly(lissage([(-34, -606), (6, -622), (38, -600), (36, -560), (14, -532), (-18, -530), (-32, -544), (-34, -560), (-46, -566, 1), (-36, -582)], 8)), INK)+p('M-42 -596L-34 -644H36L42 -596Z', BF)+carre(-42, -606, 84, 12, JA)+p('M-42 -596L-78 -584L-40 -584Z', INK)
    return g(f'translate({x} {y}) scale({k})', s)
def E(j):
    """La façade blanche, une seule porte. La nuit, le facteur arrive ; au jour, il repart et le télégramme est là."""
    s = carre(-10, 150, 1100, 700, PAP)+carre(-10, 134, 1100, 26, CR)+carre(-10, 160, 1100, 9, SAB)
    s += carre(-10, 770, 1100, 80, SAB)+carre(-10, 762, 1100, 8, CR)+''.join(p(f'M{x} 794l14 14l-14 14l-14 -14Z', BL) for x in range(10, 1090, 38) if not 560 < x < 900)
    for i in range(14):
        r = random.Random(i+30); x, y = r.uniform(0, 1040), r.uniform(230, 720)
        if not 520 < x < 920 and not 90 < x < 380: s += ''.join(carre(x+a, y+b, w, 14, SAB) for a, b, w in ((0, 0, 38), (44, 0, 26), (14, 20, 36)))
    # la fenêtre, le chat
    s += carre(166, 330, 132, 196, CR)+carre(178, 342, 108, 172, BF)+tr('M232 342V514M178 428H286', CR, 6)+''.join(carre(x, 330, 62, 196, BL)+''.join(tr(f'M{x+9} {y}h44', BF, 4) for y in range(348, 520, 16)) for x in (100, 302))+carre(92, 526, 280, 14, CR)+carre(98, 540, 268, 7, OMB_)+g('translate(330 524) scale(1.15)', chat(0, 0, 1))+pot(150, 526, .8)
    # la porte
    s += p('M602 850V430A128 128 0 0 1 858 430V850Z', CR)+(p('M626 850V432A104 104 0 0 1 834 432V850Z', BL)+tr('M730 330V850', BF, 7)+''.join(carre(x, y, 72, h, BF)+carre(x+8, y+8, 56, h-16, BL) for x in (644, 744) for y, h in ((460, 150), (636, 180)))+el(716, 622, 7, 7, JA)+el(744, 622, 7, 7, JA) if not j else p('M626 850V432A104 104 0 0 1 834 432V850Z', '#0b1c36')+p('M834 432V850L790 868V420Q826 410 834 432Z', BF))
    s += carre(586, 846, 288, 18, CR)+carre(586, 862, 288, 8, OMB_)+carre(704, 268, 52, 36, BL)+f'<text x="730" y="296" text-anchor="middle" font-family="Liberation Serif" font-weight="bold" font-size="30" fill="{CR}">9</text>'
    s += L20.lierre(884, 156, 210, 5)+L20.lierre(-40, 156, 180, 7)+g('scale(1)', L20.lierre(430, 156, 130, 11))
    s += tr('M926 430h-26v22', BF, 6)+p('M886 452h28l12 58h-52Z', JA if not j else CR)+carre(880, 446, 40, 8, BF)+carre(872, 510, 56, 8, BF)+pot(968, 852, 1.5)+pot(500, 852, 1.2, .8)
    sol = carre(-10, 850, 1100, 560, JA)+carre(-10, 850, 1100, 9, JO); s = s.replace(carre(586, 846, 288, 18, CR), sol+carre(586, 846, 288, 18, CR))
    if not j:
        lamp = p('M886 452h28l12 58h-52Z', JA); s = nuit(s.replace(lamp, ''))
        s = fond(BN)+etoiles(26, 130)+s+p('M874 518L640 1080Q900 1180 1160 1080L926 518Z', JA, op=.20)+lamp+carre(880, 446, 40, 8, '#0b1c36')+carre(872, 510, 56, 8, '#0b1c36')
        return s+p('M700 1112H1110L1050 1144H640Z', '#0a1830')+velo(888, 1116, .80)
    s = fond(BL)+s
    return s+p('M-10 1106H300L170 1144H-10Z', JF)+velo(120, 1110, .80, .5)+lui(716, 1040, .60, -1.05, .30)


# ------------------------------------------------------------ F
def F_(j):
    """Une table de café, vue d'en haut. Il boit son café ; l'ombre du palmier et du verre tourne."""
    d = (1, -1)[j]; s = fond(JA); a0 = (28, 152)[j]; ux, uy = C(math.radians(a0)), S(math.radians(a0))
    def omb(q, l): return g(f'translate({ux*l:.1f} {uy*l:.1f})', q)
    def chaise(x, y, a): return omb(g(f'translate({x} {y}) rotate({a})', p('M-86 -80H86V96H-86Z', JF)), 36)+g(f'translate({x} {y}) rotate({a})', p(poly(lissage([(-84, -78), (84, -78), (92, 60), (70, 92), (-70, 92), (-92, 60)], 6)), BF)+clip(poly(lissage([(-74, -70), (74, -70), (80, 56), (60, 80), (-60, 80), (-80, 56)], 6)), carre(-100, -90, 200, 200, CR)+''.join(carre(-100, y, 200, 14, BL) for y in range(-84, 100, 28)))+tr('M-92 70Q0 124 92 70', INK, 17))
    # une autre table, coupée par le bord, et l'ombre d'un palmier
    s += ''.join(omb(el(x, y, r, r, JF), 62)+el(x, y, r, r, SAB)+el(x, y, r-12, r-12, CR) for x, y, r in ((1070, 170, 150), (-20, 1300, 150)))+chaise(884, 96, 82)+chaise(150, 1200, -110)
    s += chaise(196, 520, 78)+chaise(884, 520, -78)
    X, Y, R = 540, 560, 316
    s += omb(el(X, Y, R, R, JF), 74)+el(X, Y, R, R, SAB)+el(X, Y, R-12, R-12, CR)+f'<circle cx="{X}" cy="{Y}" r="{R-34}" fill="none" stroke="{BL}" stroke-width="7"/>'
    T = clip(f'M{X-R+12} {Y}a{R-12} {R-12} 0 1 0 {2*R-24} 0a{R-12} {R-12} 0 1 0 {-2*R+24} 0Z', omb(g('translate(690 440)', p('M-34 0L-26 -30H26L34 0L34 0Z', OMB_)), 0)+g(f'translate(702 446) rotate({a0})', p('M0 -36H190Q216 -36 216 0Q216 36 190 36H0Z', OMB_))+omb(el(700, 662, 74, 74, OMB_), 16)+omb(el(384, 700, 60, 60, OMB_), 14))
    s += T+el(702, 446, 40, 40, BL)+el(702, 446, 32, 32, MER)+el(694, 438, 12, 12, CR)
    s += el(700, 662, 78, 78, SAB)+el(700, 662, 72, 72, PAP)+el(700, 662, 54, 54, CR)+tr('M744 634Q788 616 780 656Q772 678 748 676', CR, 13)+el(700, 662, 43, 43, JF if not j else SAB)+(el(690, 652, 14, 9, JO) if not j else el(706, 668, 12, 7, JF))
    s += el(384, 700, 60, 60, BF)+el(384, 700, 46, 46, BN)+g('translate(396 694) rotate(-150)', carre(-10, -7, 22, 14, JF)+carre(12, -7, 58, 14, CR)+carre(66, -7, 8, 14, JA))
    # le télégramme
    s += g('translate(520 500) rotate(-8)', omb(carre(-96, -134, 192, 266, OMB_), 10)+g(f'scale({192/108}) translate(0 17)', L3.TELEGRAMME()))
    # lui, assis en bas de la table
    s += omb(p(poly(lissage([(390, 1040), (450, 976), (630, 976), (690, 1040), (660, 1100), (420, 1100)], 8)), JF), 60)+chaise(540, 1110, 0)
    s += fil([(660, 1034), (736, 930), (716, 806)], INK, 44)+el(712, 796, 28, 30, INK)+fil([(420, 1034), (352, 946), (426, 846)], INK, 44)+el(434, 832, 28, 30, INK)+fil([(660, 1034), (712, 962)], BL, 60)+fil([(420, 1034), (372, 970)], BL, 60)
    s += p(poly(lissage([(386, 1040), (446, 986), (540, 972), (634, 986), (694, 1040), (650, 1094), (540, 1106), (430, 1094)], 8)), BL)+p(poly(lissage([(478, 1000), (540, 984), (602, 1000), (590, 1052), (540, 1066), (490, 1052)], 8)), CR)+el(540, 1016, 60, 68, INK)+el(540, 952, 13, 12, INK)+el(480, 1016, 9, 17, INK)+el(600, 1016, 9, 17, INK)+f'<path d="M506 1052Q540 1078 576 1050" fill="none" stroke="#4a4448" stroke-width="6" stroke-linecap="round"/>'
    # l'ombre d'une palme, qui tourne avec le soleil
    x, y = ((60, 60), (1030, 1180))[0] if not j else (1010, 960); q = ''.join(p(f'M{x} {y}Q{x+150*C(b)-46*S(b):.0f} {y+150*S(b)+46*C(b):.0f} {x+300*C(b):.0f} {y+300*S(b):.0f}Q{x+150*C(b)+46*S(b):.0f} {y+150*S(b)-46*C(b):.0f} {x} {y}Z', JF) for b in np.linspace(0, 2*math.pi, 10)[:-1])
    return s.replace(fond(JA), fond(JA)+q, 1)


ID = [('D · les fils du télégraphe', D), ('E · le facteur', E), ('F · la table du café', F_)]
def dessine(k): k = int(round(k)); return ID[k//2][1](k % 2)
if __name__ == '__main__':
    rendre(dessine, OUT, 0, 0, instants=range(6))
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 32); w, h, m = 760, 957, 26; im = Image.new('RGB', (3*w+4*m, 2*(h+64)+m), '#f4efe6'); d = ImageDraw.Draw(im)
    for i, (nom, _) in enumerate(ID):
        for j in (0, 1): x, y = m+i*(w+m), j*(h+64); im.paste(Image.open(f'{OUT}/{15*(2*i+j):04}.jpg').resize((w, h), Image.LANCZOS), (x, y+60)); d.text((x, y+14), '« Ou peut-être hier »' if j else nom, font=f, fill='#241e21')
    im.save('out/envoi/plan-1-trois-autres-idees.jpg', quality=91)
