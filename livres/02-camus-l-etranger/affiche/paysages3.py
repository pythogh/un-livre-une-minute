"""Livre 2 · essai, deux autres compositions pour le 12 et pour le 16 (images fixes, à choisir).
12 A : la plage vue du ciel, le cœur mangé par la vague. 12 B : un bassin dans la roche, en forme de cœur. 16 A : l'ombre du rocher coupe l'image en deux. 16 B : la chaleur, ciel jaune et sable blanc.
PYTHONPATH=outils python3 …/paysages3.py"""
from paysages2 import *
from lot11 import assis17
OUT = 'out/camus-paysages3'
def P_(pts, c): return p(poly(lissage(pts, 14)), c)
def QC(n=140): return [(16*math.sin(a)**3/16, -(13*C(a)-5*C(2*a)-2*C(3*a)-C(4*a))/16) for a in np.linspace(0, 2*math.pi, n)]
def dessus(x, y, k, c, om, dx, dy, robe=False, sens=1, ph=2.2):
    """Vu d'en haut : une petite silhouette couchée par la perspective, et surtout sa longue ombre."""
    if robe:
        f = lambda a, b: p('M-13 -74Q0 -80 13 -74L11 -52L24 -20H-24L-11 -52Z', a)+p('M-9 -22L-7 2H0L1 -22ZM5 -22L8 2H15L13 -22Z', b)+el(0, -90, 10, 12, b)+p('M-8 -98Q12 -112 14 -84L20 -62L6 -78Z', b)
        return g(f'translate({x} {y}) scale({k})', g(f'matrix({sens} 0 {-dx} {-dy} 0 0)', f(om, om))+g(f'scale({sens} 1)', f(CR, INK)))
    return g(f'translate({x} {y}) scale({k})', g(f'matrix({sens} 0 {-dx} {-dy} 0 0)', homme(pas=ph, vide=om))+g(f'scale({sens} 1)', homme(pas=ph)))


def p12a():
    """La mer en diagonale, vue du ciel ; la vague a déjà pris la moitié du cœur."""
    s = fond(JA); u = lambda d, a, L, f: [(x, 300+d+x*.42+a*S(x/L+f)+a*.5*S(x/L*2.3+f)) for x in np.linspace(-20, 1100, 200)]
    haut = lambda P, c: p(poly(P+[(1100, -20), (-20, -20)]), c)
    q = QC(); K = 176; X, Y = 560, 706; H_ = [(X+a*K, Y+b*K) for a, b in q]; s += haut(u(196, 20, 118, .3), JO)
    s += p(poly(H_), 'none', OR, 17)+p(poly([(a, b-4) for a, b in H_]), 'none', JF, 14)
    # l'eau : du sable vers le large, chaque nappe plus foncée ; deux rouleaux d'écume
    s += haut(u(152, 20, 118, .3), '#a9cdf2')+haut(u(138, 20, 118, .3), CR)+haut(u(112, 18, 112, .5), CI3)+haut(u(66, 20, 130, 1.2), CI2)+haut(u(20, 16, 120, 2.2), CR)+haut(u(2, 17, 124, 2.4), CI1)+haut(u(-70, 20, 150, .8), BL)+haut(u(-170, 16, 140, 3.0), CR)+haut(u(-184, 17, 144, 3.1), '#1b5ca4')+haut(u(-290, 22, 170, 1.4), BF)
    r = random.Random(3)
    for i in range(34): x, y = r.uniform(0, 1060), r.uniform(20, 560); s += tr(f'M{x:.0f} {y:.0f}q{r.uniform(12, 26):.0f} -7 {r.uniform(30, 60):.0f} 4', CI3, 4, .8) if y < 230+x*.42 else ''
    s += g('translate(790 176) rotate(28) scale(.8)', p('M-70 0Q-40 -26 20 -24Q60 -18 84 0Q60 18 20 24Q-40 26 -70 0Z', CR)+p('M-50 0Q-30 -14 16 -13Q44 -10 60 0Q44 10 16 13Q-30 14 -50 0Z', JF)+tr('M-6 -14V14M26 -12V12', CR, 6))
    s += ''.join(el(486-i*17+(7 if i % 2 else -4), 800+i*15, 5.5, 4, JF) for i in range(-3, 9))
    return s+dessus(340, 946, .165, None, JF, -1.0, .95, sens=1)+dessus(806, 800, 1.12, CR, JF, -1.0, .95, True)


def p12b():
    """La côte vue du ciel : la crique a la forme d'un cœur. Elle est au bord ; lui s'en va par le sentier."""
    s = fond(BF); r = random.Random(5)
    q = QC(); H = lambda k, dy=0: [(540+a*k*1.0, 560+b*k*.98+dy) for a, b in q]
    s = fond(JA)+P_([(-20, -20, 1), (330, -20, 1), (300, 90), (180, 210), (60, 330), (-20, 380, 1)], JO)+P_([(1100, -20, 1), (800, -20, 1), (860, 120), (980, 240), (1100, 320, 1)], JO)
    # la falaise autour, son ombre, l'écume, les fonds de plus en plus bleus
    s += p(poly(H(404, 8)), JF)+p(poly(H(384)), N2)+p(poly([(a+16, b+26) for a, b in H(362)]), CR)+p(poly([(a+16, b+26) for a, b in H(350)]), '#a9cdf2')+p(poly([(a+16, b+26) for a, b in H(336)]), CI2)+p(poly([(a+12, b+18) for a, b in H(296)]), BL)+p(poly([(a+8, b+10) for a, b in H(236)]), '#1b5ca4')+p(poly(H(164)), BF)
    s += ''.join(tr(f'M{x} {y}q{w*.4:.0f} -9 {w} 3', CI3, 5) for x, y, w in ((330, 470, 60), (420, 560, 50), (650, 480, 64), (730, 560, 46), (520, 640, 60), (610, 730, 48), (430, 700, 44), (300, 560, 40)))
    s += g('translate(600 600) rotate(-24) scale(.62)', p('M-70 0Q-40 -26 20 -24Q60 -18 84 0Q60 18 20 24Q-40 26 -70 0Z', CR)+p('M-50 0Q-30 -14 16 -13Q44 -10 60 0Q44 10 16 13Q-30 14 -50 0Z', JF))
    # des pins vus d'en haut
    for x, y, k in ((64, 760, 1.1), (128, 832, .75), (44, 852, .8), (1010, 96, 1.), (944, 60, .7), (1044, 178, .8)): s += el(x+24*k, y+22*k, 38*k, 32*k, JF)+el(x, y, 38*k, 35*k, N1)+el(x-8*k, y-8*k, 22*k, 19*k, BF)
    s += p('M150 1420C170 1290 330 1240 420 1160C500 1090 640 1080 700 1130C770 1190 840 1130 860 1040', 'none', CR, 34)
    return s+dessus(476, 1130, .165, None, JF, -.9, .8)+dessus(850, 978, .95, CR, JF, -.9, .8, True, -1)


def assis(x, y, k, c, sens=1): return g(f'translate({x} {y}) scale({k*sens} {k})', assis17(0, c, False))
def p16a():
    """L'ombre du rocher coupe la plage en deux : lui dans la lumière, l'autre dans le bleu de l'ombre."""
    s = fond(JA)+carre(-10, -10, 1100, 270, BL)+mer(120, 262, 200, 150, 6)+rivage([(-20, 262), (260, 250), (600, 262), (1100, 240)], 70)
    # le rocher, énorme, coupé par le bord ; ses faces au soleil
    omb = [(1100, 300), (720, 330)]+[(720-190*u**.62-300*u**1.7, 330+1100*u) for u in np.linspace(0, 1, 60)]+[(1100, 1430)]
    s += p(poly(omb), '#1a4b8c')
    s += p('M720 330L748 150L800 40L830 -20H1100V760L1010 700L900 560L800 420Z', N2)+p('M720 330L748 150L800 40L830 -20H890L846 120L836 260L800 420Z', JA)+p('M890 -20L846 120L836 260L800 420L900 560L930 330L960 120L1000 -20Z', N3)+p('M930 330L960 120L1000 -20H1100V760L1010 700L980 520Z', N1)
    s += assis(792, 760, .19, '#081427')
    s += ''.join(el(252-i*6, 746+i*26, 6, 3.4, JF) for i in range(1, 22))
    return s+bonhomme(262, 742, .145, 2.2, None, 1.5, .34, -1)


def p16b():
    """La chaleur : le ciel est jaune, le soleil et le sable sont blancs. Le rocher se dresse seul au milieu."""
    X, Y, R = 300, 236, 104; s = fond(JA)+el(X, Y, 430, 430, '#ffbd2e')+el(X, Y, 300, 300, '#ffc94f')+el(X, Y, 190, 190, OR)+el(X, Y, R, R, CR)
    s += p(poly(lissage([(-20, 640, 1), (120, 604), (280, 616), (430, 660, 1), (-20, 660, 1)], 12)), JO)
    s += mer(652, 800, 300, 120, 6).replace(f'"{JA}"', f'"{CR}"')
    c = [(-20, 830), (300, 800), (640, 786), (1100, 800)]; s += rivage(c, 80).replace(f'"{JO}"', f'"{SAB}"').replace(f'"{JA}"', f'"{PAP}"')
    # le rocher, une lame bleu nuit
    s += p('M560 838L600 640L640 470L700 300L764 190L820 230L880 400L930 520L990 610L1030 846Z', N2)+p('M560 838L600 640L640 470L700 300L764 190L742 380L700 560L676 720L664 842Z', BL)+p('M764 190L742 380L700 560L676 720L664 842H790L800 600L786 380Z', N3)+p('M880 400L930 520L990 610L1030 846H900L890 640Z', N1)
    s += p('M560 838L664 842L1030 846L1100 930V1420H980C900 1250 720 1060 560 838Z', '#d9bd84')+p('M664 842L1030 846L1100 960V1300C940 1180 780 1010 664 842Z', '#b98f45')
    s += assis(744, 896, .165, '#081427')
    s += ''.join(el(236-i*22, 962+i*17+i*i*.5, 5+i*.4, 2.6+i*.25, SAB) for i in range(1, 12))
    return s+g('translate(258 960) scale(-.145 .145)', g('matrix(1 0 .3 -1.5 0 0)', homme(pas=2.2, vide='#b98f45'))+homme(pas=2.2))+courbe([(-20, 1220), (300, 1250), (640, 1330), (1100, 1440)], SAB)


ID = [('12 A · la vague', p12a), ('12 B · le bassin', p12b), ("16 A · l'ombre", p16a), ('16 B · la chaleur', p16b)]
def dessine(k): return ID[int(round(k))][1]()
if __name__ == '__main__':
    rendre(dessine, OUT, 0, 0, instants=range(len(ID)))
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 32); w, h, m = 760, 957, 26; im = Image.new('RGB', (4*w+5*m, h+64+m), '#f4efe6'); d = ImageDraw.Draw(im)
    for i, (n, _) in enumerate(ID): x = m+i*(w+m); im.paste(Image.open(f'{OUT}/{15*i:04}.jpg').resize((w, h), Image.LANCZOS), (x, 60)); d.text((x, 14), n, font=f, fill='#241e21')
    im.save('out/envoi/plans-12-et-16.jpg', quality=91)
