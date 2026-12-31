"""Livre 2 · essai : lui minuscule, le paysage grand et beau (images fixes, à juger). Des plans qui s'enfoncent, une lumière basse, du sombre devant.
PYTHONPATH=outils python3 …/paysages.py"""
from plan1d import *
OUT = 'out/camus-paysages'
CI1, CI2, CI3 = '#2f7fd2', '#4a93dd', '#6faae6'                                   # le ciel s'éclaire autour du soleil, par anneaux
N1, N2, N3 = '#0b1c36', '#10294d', '#143a6b'
def ciel(x, y, r):
    s = fond(BL)+el(x, y, r*3.5, r*3.5, '#2576cb')+el(x, y, r*2.5, r*2.5, CI1)+el(x, y, r*1.7, r*1.7, CI2)+el(x, y, r, r, JA)
    return s
def nuage(x, y, w, c=CR): return p(f'M{x} {y}Q{x+w*.2} {y-w*.035} {x+w*.42} {y-w*.03}T{x+w} {y}Q{x+w*.6} {y+w*.02} {x+w*.35} {y+w*.012}T{x} {y}Z', c)
def trait(P):
    """La courbe ouverte qui passe par ces points."""
    from scipy.interpolate import PchipInterpolator as I
    x = np.array([a[0] for a in P], float); X = np.linspace(x[0], x[-1], 160); from_ = I(x, [a[1] for a in P]); return list(zip(X, from_(X)))
def courbe(P, c, bas=1420): return p(poly(trait(P)+[(P[-1][0], bas), (P[0][0], bas)]), c)
def crete(P, c, e=7): return courbe(P, c)+tr('M'+'L'.join(f'{x:.0f} {y:.0f}' for x, y in trait(P)), '#ffd873', e)
def cy(x, y, k, c=N1, l=JA):
    """Un cyprès dans l'ombre, un filet de soleil sur le bord."""
    return g(f'translate({x} {y}) scale({k})', p('M0 -190C20 -130 27 -60 14 0H-14C-27 -60 -20 -130 0 -190Z', c)+p('M0 -190C20 -130 27 -60 14 0H8C20 -60 14 -130 0 -190Z', l)) if x < 540 else g(f'translate({x} {y}) scale({-k} {k})', p('M0 -190C20 -130 27 -60 14 0H-14C-27 -60 -20 -130 0 -190Z', c)+p('M0 -190C20 -130 27 -60 14 0H8C20 -60 14 -130 0 -190Z', l))
def agave(x, y, k, c=N1, n=11, seed=1):
    r = random.Random(seed); s = ''
    for i in range(n):
        a = math.radians(mix(-78, 78, i/(n-1))+r.uniform(-4, 4)); l = 150*(1-.25*abs(S(a)))*r.uniform(.85, 1.08); ex, ey = l*S(a), -l*C(a); nx, ny = C(a)*11, S(a)*11; s += p(f'M{-nx:.0f} {-ny:.0f}Q{ex*.5-nx*1.5:.0f} {ey*.55-ny*1.5:.0f} {ex:.0f} {ey+abs(ex)*.18:.0f}Q{ex*.5+nx*1.5:.0f} {ey*.55+ny*1.5:.0f} {nx:.0f} {ny:.0f}Z', c)
    return g(f'translate({x} {y}) scale({k})', s)
def bonhomme(x, y, k, ph=None, c=None, sh=1.3, sx=0., sens=1):
    f = lambda v: homme(pas=ph, vide=v); return g(f'translate({x} {y}) scale({k*sens} {k})', ombre(f(INK), sx, sh, INK, .0)+g(f'matrix(1 0 {-sx:.3f} {-sh:.3f} 0 0)', homme(pas=ph, vide=JF))+homme(pas=ph, vide=c))


def enterrement():
    X, Y, R = 540, 372, 150; s = ciel(X, Y, R)+nuage(60, 210, 330)+nuage(700, 150, 420)+nuage(730, 300, 240, '#a9cdf2')+nuage(-90, 330, 300, '#a9cdf2')
    # des collines de plus en plus proches ; le soleil est derrière, leur crête s'allume
    s += crete([(-20, 470), (150, 420), (330, 462), (540, 440), (740, 470), (930, 408), (1100, 456)], '#2a64a8', 4)
    s += crete([(-20, 520), (190, 500), (400, 540), (600, 500), (800, 530), (1100, 488)], BF, 5)
    # le village et le cimetière blancs, au bout de la route
    v = ''
    for x, y, w, h in ((408, 566, 40, 40), (444, 560, 52, 58), (498, 556, 38, 44), (592, 556, 46, 50), (636, 562, 40, 36)): v += carre(x, y-h, w, h+20, PAP)+carre(x-3, y-h-5, w+6, 7, CR)+carre(x+w*.56, y-h+2, w*.44, h+18, SAB)+carre(x+8, y-h+14, 7, 12, BF)
    v += carre(534, 474, 34, 100, CR)+carre(554, 474, 14, 100, SAB)+p('M528 476L551 440L574 476Z', BF)+tr('M551 442V422M544 429H558', INK, 4)+carre(545, 492, 11, 20, BF)
    s += v+crete([(-20, 640), (220, 572), (430, 570), (560, 562), (700, 566), (900, 590), (1100, 560)], JO, 5)
    s += ''.join(cy(x, y, k) for x, y, k in ((300, 578, .42), (330, 577, .52), (362, 576, .40), (740, 576, .44), (772, 580, .54), (806, 584, .42)))
    s += courbe([(-20, 700), (250, 650), (540, 610), (820, 640), (1100, 690)], JA)
    # la route : large devant, un fil au loin
    s += p('M546 572C556 600 660 612 660 646C660 690 440 700 420 770C396 850 640 880 700 980C760 1090 640 1230 560 1420H1010C1000 1240 1000 1080 900 960C800 850 560 840 566 776C572 720 700 700 704 644C706 604 580 596 566 572Z', CR)
    s += p('M420 770C396 850 640 880 700 980C760 1090 640 1230 560 1420H610C690 1230 800 1090 730 976C664 872 424 850 442 770Z', SAB)
    # le cortège, minuscule ; les ombres viennent vers nous
    q = ''
    L = [(486, 806, .100), (518, 826, .106), (554, 844, .112), (592, 862, .118), (632, 880, .125), (672, 900, .132), (712, 924, .140)]
    for i, (x, y, k) in enumerate(L): q += bonhomme(x+22, y, k, 1.2+i*1.9, INK, 1.1, .3, -1 if 0 else 1)
    cb = ''.join(bonhomme(x, y, .105, a, INK, 1.1, .3) for x, y, a in ((446, 778, .8), (512, 786, 2.4)))
    q = cb+p('M424 696L530 704L536 716L528 724L424 716L416 706Z', INK)+tr('M424 697L530 705', '#ffd873', 3)+q
    s += q+bonhomme(822, 1000, .185, 2.2, None, 1.25, .28)
    s += cy(96, 900, 3.5)+cy(20, 930, 2.9)+cy(1052, 1010, 3.2)
    # devant : la pente à l'ombre, les grands cyprès et les agaves cadrent l'image
    s += p(poly(lissage([(-20, 770), (90, 830), (190, 940), (270, 1080), (330, 1240), (350, 1420, 1), (-20, 1420, 1)], 12)), N2)+p(poly(lissage([(-20, 960), (80, 1010), (170, 1130), (214, 1280), (220, 1420, 1), (-20, 1420, 1)], 12)), N1)
    s += p(poly(lissage([(1100, 860), (1040, 930), (1010, 1060), (1000, 1220), (1010, 1420, 1), (1100, 1420, 1)], 12)), N1)
    return s+agave(214, 1110, .9, N1, seed=3)+agave(300, 1290, 1.2, N1, seed=5)+agave(1000, 1180, .85, N1, seed=7)


def plage():
    X, Y, R = 540, 430, 176; H_ = 560; s = ciel(X, Y, R)+nuage(690, 190, 430)+nuage(-60, 250, 360)+nuage(120, 330, 230, '#a9cdf2')
    # le cap et la ville blanche au loin
    s += p(poly(lissage([(-20, 470, 1), (90, 452), (190, 486), (300, 524), (390, H_+4, 1), (-20, H_+4, 1)], 12)), '#2a64a8')
    r = random.Random(4)
    for i in range(34): x = r.uniform(-10, 250); y = r.uniform(486+x*.10, 556); s += carre(round(x), round(y), 13, 11, CR)+carre(round(x)+8, round(y), 5, 11, '#a9cdf2')
    s += carre(-10, H_, 1100, 400, BF)
    for i in range(70):
        y = H_+8+250*r.random()**1.4; w = 14+70*(y-H_)/250; x = r.uniform(-20, 1080); s += tr(f'M{x:.0f} {y:.0f}h{w:.0f}', BL, round(2.5+4*(y-H_)/250, 1))
    # le chemin de soleil sur l'eau
    for i in range(15): u = i/14; y = H_+8+225*u**1.25; w = mix(120, 60, u)*(.75+.35*S(i*2.4)); s += tr(f'M{X-w:.0f} {y:.0f}h{2*w:.0f}', '#ffd873' if i < 3 else JA, round(mix(4, 11, u), 1))
    # le sable : une seule grande courbe, l'écume, le sable mouillé
    a = [(-20, 900), (180, 850), (420, 800), (640, 770), (860, 742), (1100, 730)]; b = lambda d: [(x, y+d*(1.3-x/1100)) for x, y in a]
    s += courbe(b(-14), CR)+courbe(b(4), '#a9cdf2')+courbe(b(12), CR)+courbe(b(26), JO)+courbe(b(60), JA)
    # la falaise : trois masses, les faces au soleil s'allument
    M = lambda P, c: p(poly(P), c)
    s += M([(700, 800), (742, 610), (770, 560), (806, 470), (846, 440), (900, 520), (960, 800)], N3)+M([(742, 610), (770, 560), (806, 470), (800, 580), (770, 700), (752, 800), (700, 800)], JO)
    s += M([(806, 850), (836, 640), (872, 520), (900, 380), (948, 320), (1004, 300), (1100, 350), (1100, 900)], N2)+M([(836, 640), (872, 520), (900, 380), (948, 320), (930, 460), (908, 580), (884, 720), (872, 856), (806, 850)], JA)+M([(948, 320), (1004, 300), (986, 470), (960, 640), (940, 760), (908, 580), (930, 460)], N3)
    s += M([(884, 720), (908, 580), (922, 660), (916, 760), (930, 870), (872, 856)], JF)
    # son ombre, immense, sur le sable
    s += p('M806 850L872 856L930 868L1100 896V1420H770C700 1300 640 1190 660 1090C676 1000 740 930 806 850Z', JF)+p('M860 900C800 980 760 1060 770 1130C790 1250 900 1330 960 1420H1100V880Z', '#a86600')
    # l'homme assis à l'ombre, petit et clair
    s += g('translate(886 940) scale(.62)', el(6, -84, 13, 15, CR)+tr('M10 -66L22 -10', CR, 24)+tr('M20 -8L-20 -44L-46 -2', CR, 15)+tr('M10 -56L-18 -40', CR, 9))
    # lui, seul dans la lumière, et ses pas
    s += ''.join(el(330-i*27+(6 if i % 2 else 0), 1000+i*17+i*i*.8, 5+i*.5, 2.6+i*.3, JF) for i in range(1, 14))
    s += bonhomme(356, 1000, .150, 2.2, None, 1.5, .30, -1)
    # devant : la dune à l'ombre
    s += p(poly(lissage([(-20, 1190), (130, 1210), (300, 1270), (500, 1340), (640, 1420, 1), (-20, 1420, 1)], 12)), N1)
    return s+agave(66, 1210, 1.35, N1, seed=2)+agave(214, 1256, .95, N1, seed=9)+agave(380, 1312, .7, N1, seed=4)


ID = [('4', enterrement, 9.8), ('16', plage, 37.3333)]
def dessine(k): return ID[int(round(k))][1]()
if __name__ == '__main__':
    rendre(dessine, OUT, 0, 0, instants=range(len(ID)))
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 32); w, h, m = 760, 957, 26; im = Image.new('RGB', (4*w+5*m, h+64+m), '#f4efe6'); d = ImageDraw.Draw(im)
    for i, (n, _, t) in enumerate(ID):
        for j in (0, 1): x = m+(2*i+j)*(w+m); im.paste(Image.open(f'{OUT}/{15*i:04}.jpg' if j else f'out/camus-episode/{round(t*15):04}.jpg').resize((w, h), Image.LANCZOS), (x, 60)); d.text((x, 14), f'plan {n} · '+('essai' if j else "aujourd'hui"), font=f, fill='#241e21')
    im.save('out/envoi/paysages-essai.jpg', quality=91)
