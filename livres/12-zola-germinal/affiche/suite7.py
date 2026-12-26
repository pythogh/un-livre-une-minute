"""Plans 7 à 11, images fixes, dans le nouveau style. 8, 9 et 11 gardent les compositions qu'elle aimait (jaune.p8b, debut.p9, debut.p11).
   python3 livres/12-zola-germinal/affiche/suite7.py out/germinal-7-11"""
import ouverture6 as O6
from ouverture6 import *
import recul as RC, debut as DE, jaune as JA
import proposition as PR
def ronds(x, y, R, tons): return ''.join(el(x, y, round(r), round(r), c) for r, c in zip(R, tons))
# ------------------------------------------------------------ 7
def _etienne7():
    T = Polygon(lissage([(414, 540), (388, 520), (366, 470), (378, 404), (440, 352), (540, 326), (640, 338), (716, 384), (738, 430), (728, 452, 1), (768, 482), (774, 496, 1), (740, 500), (702, 492), (700, 516), (712, 538), (712, 560), (730, 588), (751, 616), (744, 628), (718, 632), (722, 642), (738, 652), (722, 658), (727, 668), (718, 676), (724, 688), (709, 704), (722, 728), (712, 758), (672, 778), (650, 800), (650, 860), (560, 880), (440, 800), (424, 700), (420, 640), (404, 592)], 6)).buffer(0)
    C_ = Polygon(lissage([(408, 690), (440, 676, 1), (470, 742), (560, 800), (640, 800), (672, 806), (682, 860), (712, 960), (740, 1120), (760, 1500, 1), (60, 1500, 1), (90, 1180), (170, 1000), (270, 890), (372, 820), (396, 760)], 6)).buffer(0)
    return fondu(unary_union([T, C_]), 1.2)
def _catherine7():
    """Son profil, tourné vers lui : le front, un petit nez, le menton ; le béguin, un chignon défait, des mèches. Plus petite que lui."""
    T = Polygon(lissage([(420, 500), (408, 540), (404, 566), (411, 584), (398, 606), (386, 622), (390, 632), (406, 636), (404, 646), (394, 654), (404, 661), (399, 670), (406, 678), (404, 694), (416, 712), (442, 716), (480, 704), (500, 740), (500, 800), (600, 800), (596, 690), (600, 600), (580, 520), (520, 476), (460, 474)], 6)).buffer(0)
    B = forme([(410, 528), (420, 474), (468, 436), (536, 430), (596, 464), (620, 526), (616, 590), (596, 626), (580, 580), (540, 536), (480, 520)]); Ch = forme([(600, 590), (640, 572), (672, 594), (674, 634), (644, 656), (610, 644), (594, 618)])
    C_ = Polygon(lissage([(462, 760), (500, 744, 1), (560, 756), (606, 742, 1), (660, 800), (740, 860), (800, 980), (836, 1140), (850, 1500, 1), (350, 1500, 1), (372, 1150), (398, 960), (430, 830)], 6)).buffer(0)
    return T, B, Ch, fondu(unary_union([T, C_]), 1.4)
def pain7(x, y, sg):
    """La moitié d'une tartine : la croûte, la mie, la cassure."""
    f = lambda P: [(x+sg*u, y+v, *r) for u, v, *r in P]; C = f([(0, 0, 1), (6, -14, 1), (-3, -30, 1), (8, -46, 1), (0, -62, 1), (8, -78, 1), (44, -84), (84, -74), (92, -50), (84, -34), (86, 0, 1)]); I = f([(3, -7, 1), (9, -15, 1), (1, -30, 1), (12, -46, 1), (4, -61, 1), (11, -70, 1), (44, -75), (76, -67), (82, -50), (76, -34), (77, -7, 1)])
    return S(C, '#8a6716')+S(I, BLANC)+''.join(el(x+sg*u, y+v, a, a*.7, '#e3b32b') for u, v, a in ((26, -50, 4), (44, -30, 5), (58, -58, 4), (34, -18, 3), (66, -22, 3.4)))
def v7():
    X, Y = 540, 560; s = fond('#120e07')+ronds(X, Y, (820, 660, 530, 420, 330), ('#1e170a', '#33260c', '#533f10', '#7a5c15', '#a87f1c')); r = random.Random(7)
    for sg in (-1, 1):                                                         # le boisage de la galerie, de chaque côté, et la poutre où pend la lanterne
        for x0, w_, c in ((330, 40, '#5e4712'), (450, 62, '#2b200b'), (560, 90, '#15100a')): x = X+sg*x0; s += trait([(x+sg*8, 1400), (x, 60)], w_, w_*.9, c)+trait([(x-sg*w_*.42+sg*8, 1400), (x-sg*w_*.42, 60)], 5, 4, '#a87f1c' if x0 < 400 else '#6d5314')
    s += trait([(-20, 70), (540, 58), (1100, 72)], 92, 92, '#15100a')+trait([(60, 116), (540, 105), (1020, 118)], 5, 5, '#a87f1c')
    L = pendue(X, Y+118, 3.0, 0, 2., .6); E, (T, B, Ch, K) = _etienne7(), _catherine7(); mv = lambda P, dx, dy, k, ox=540: translate(scale(P, k, k, origin=(ox, 1360)), dx, dy)
    E = mv(E, -262, 40, .86); K, B, Ch = (mv(P, 262, 70, .88) for P in (K, B, Ch)); s += L
    s += G_(translate(E, 6, -5), CRE)+G_(E, NO)+trait([(x-222, y+60) for x, y in courbe([(470, 742), (540, 830), (600, 990), (612, 1200), (606, 1400)], 8)], 3, 5, '#35280d')
    s += G_(translate(unary_union([K, Ch]), -6, -5), CRE)+G_(Ch, NO)+G_(K, NO)+G_(B, '#5e4712')+lisere(B, -2, -5, CRE)
    s += meche([(890, 720), (902, 770), (892, 810)], 5, 1)+meche([(906, 706), (926, 752), (918, 790)], 4, 1)
    s += p('M250 1168H830L866 1236H214Z', '#e3b32b')+p('M330 1168H750L772 1236H308Z', '#f8e08a')+p('M214 1236H866V1262H214Z', '#5e4712')+p('M214 1262H866V1420H214Z', NO)
    s += ''.join(el(x, 1206, 64, 8, '#a87f1c') for x in (438, 642))+pain7(482, 1206, -1)+pain7(598, 1206, 1)+''.join(el(x, 1208+k % 3*5, 3, 2.2, '#8a6716') for k, x in enumerate((506, 522, 540, 556, 574)))
    return s+bords()
# ------------------------------------------------------------ 8, 9, 11 : ses compositions, dans la nouvelle lumière
def ambre(s): return chaud(s)
def v8(): jaune(); return ambre(p8b())+bords()
def v9(): jaune(); return ambre(DE.p9())+bords()
def v11():
    jaune(); q = re.sub(r'<!--lampe11-->.*?<!--/lampe11-->', '', DE.p11(), flags=re.S); return ambre(q)+lueur_(362, 846, 95, CRE, .5)+g('translate(362 874) scale(.62)', LAMPS[1]())+bords()
# ------------------------------------------------------------ 10 : la fosse, enfin
def v10():
    """La grève : la grande roue arrêtée devant le soleil, les fenêtres éteintes ; devant la porte, eux, de dos, qui n'entrent pas."""
    dy = 150; f_ = FO.FEN; fu = FO.fumee_; FO.FEN = []; FO.fumee_ = lambda *a, **k: ''; m = FO.mine(2, 0); FO.FEN = f_; FO.fumee_ = fu; m += FO.fen(f_, '#1a1f20'); m = chaud(g(f'translate(0 {dy})', m)); b = 766+dy
    s = ciel_r(212, 452+dy)+terrils(b)+m+g(f'translate(0 {b-905+14:.0f})', plaine6(0, 170.)); r = random.Random(4); L = []; z = 7.6
    while z > 1.25:
        n = 0; X = -.62*z-.3+r.uniform(0, .2)
        while X < .62*z+.4: L.append((z+r.uniform(-.1, .1), X, r.randrange(14), r.uniform(.94, 1.06), r.random())); X += r.uniform(.40, .50)
        z -= .62
    q = ''.join(RC.quelquun(z_, X, i, k, a, 0.) for z_, X, i, k, a in sorted(L, key=lambda q: -q[0])); s += g(f'translate(0 {dy-10})', chaud(q).replace(ocre(J[3].lower()), JA_))
    return s+flocons(120)+bords()
VUES = [v7, v8, v9, v10, v11]
TX = [('7', '« lui donne la moitié de sa tartine. »'), ('8', '« Pourtant, chez elle aussi, on a faim. »'), ('9', '« … la Compagnie baisse les salaires, »'), ('10', '« les mineurs se mettent en grève. »'), ('11', '« Étienne devient leur chef. »')]
if __name__ == '__main__':
    from PIL import ImageDraw, ImageFont
    o = sys.argv[1]; rendre(lambda t: (jaune(), VUES[round(t)]())[1], o, 0, 5, instants=[int(x) for x in sys.argv[2:]] or range(5)); F = lambda n, b='': ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{b}.ttf', n)
    w, h = 600, 756; im = Image.new('RGB', (3*(w+22)+22, 2*(h+64)+18), '#f4efe4'); d = ImageDraw.Draw(im)
    for i, (n, t) in enumerate(TX): x, y = 22+(i % 3)*(w+22), 18+(i//3)*(h+64); im.paste(Image.open(f'{o}/{i*15:04}.jpg').resize((w, h), Image.LANCZOS), (x, y)); d.text((x, y+h+12), n, '#111', F(26, '-Bold')); d.text((x+(48 if len(n) > 1 else 30), y+h+16), t, '#333', F(19))
    im.save(f'{o}/germinal-plans-7-a-11.jpg', quality=93)
