"""Livre 3 · le plan 7 (« Dès le lendemain, la fièvre. »), image fixe à valider : la maison du 6 ne bouge pas, une seule fenêtre est allumée ; on avance jusqu'à sa bougie, celle du 8.
PYTHONPATH=outils python3 livres/03-maupassant-le-horla/affiche/pistes_7.py"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import lot1
from lot2 import *
from pilotes import tete, carafe, petite_main, rideau, LINN, _f
ICI = Path(__file__).resolve().parents[1]/'propositions'
NUIT, MU1, MU2, MU3, BAIE = '#160c2c', '#523a9c', '#432c84', '#30206a', '#1a0d3d'      # la façade, la nuit : violette, jamais grise
FX0, FY0, FX1, FY1 = -22, -212, 22, -140                   # sa fenêtre, dans la maison


# ------------------------------------------------------------ la chambre derrière la vitre, dessinée en 440 x 720
def lisere(d, c, dx, dy, w=0):
    """La lumière de la bougie sur un bord : la forme, moins la même forme décalée."""
    return p(d, c)+clip(d, g(f'translate({dx} {dy})', p(d, INK)))
def chambre7(t=21.2):
    BX, TA = 316, 566; s = R(-10, -10, 450, 730, '#7a45dc')+papier(-30, 460, -60, 600, '#6a37cb', 74, .62)
    s += p(rond(BX+12, 258, 200), '#9a6bf2')+p(rond(BX+12, 258, 132), '#c3a6f8')+p(rond(BX+12, 258, 66), PAP)
    # un cadre au mur, la tête du lit défait dans l'ombre
    s += tr('M168 60L196 26L224 60', VF, 4)+R(146, 60, 246, 176, VF)+R(156, 70, 236, 166, '#b797f5')+clip('M156 70H236V166H156Z', p('M150 142Q196 112 242 138V170H150Z', '#7b3fe4')+p('M186 142C178 118 190 94 194 88C200 98 208 120 202 142Z', VF)+el(218, 92, 8, 8, PAP))
    fond_, s = s, ''
    # lui : le châle sur le dos rond, la chemise, la tête lourde dans la main
    # un seul corps, tassé, de la nuque au buste ; puis la tête, le bras, et le châle par-dessus
    CORPS = poly(lissage([(-40, 730, 1), (-36, 560), (-10, 462), (40, 400), (92, 366), (132, 372), (158, 402), (190, 452), (218, 512), (234, 566, 1), (234, 730, 1)], 8)); s += lisere(CORPS, '#d9c9f3', -6, 2)
    s += p(poly(lissage([(134, 392, 1), (152, 392), (184, 442), (206, 498, 1), (186, 500), (160, 452), (138, 416, 1)], 8)), PAP)+tr('M148 402Q174 440 192 494', '#a98aee', 3.4)+el(180, 458, 3, 3, V)+el(193, 484, 3, 3, V)      # la chemise de nuit, ouverte
    s += g('translate(150 332) rotate(20) scale(.68) translate(0 915)', g('translate(7 1)', tete('#e9ddfb'))+tete(INK)+tr('M40 -921Q48 -915 57 -920', '#8d5bec', 4)+tr('M-50 -984C-30 -988 -10 -984 4 -972M-62 -960C-44 -964 -26 -960 -14 -950', VF, 5))
    # le linge mouillé sur le front ; une goutte en tombe
    LG = poly(lissage([(170, 288), (190, 280), (214, 288), (238, 306), (246, 344), (240, 384, 1), (226, 392), (214, 386, 1), (210, 350), (198, 322), (178, 308)], 8)); s += p(LG, G)+tr('M182 294Q212 298 226 330T230 384M200 290Q226 304 234 340', GF, 3.4)+p(goutte7(254, 398, .5), G)
    MA = poly(lissage([(110, 470), (150, 462), (204, 512), (262, 522), (274, 552), (256, 572), (180, 572), (112, 540)], 8)); s += lisere(MA, '#a57bf6', -2, 5)+tr('M170 506Q196 536 236 546M160 530Q180 550 206 558', VF, 4)
    # le châle de laine : ses plis, ses deux rayures, son bord clair et ses franges
    CH = poly(lissage([(-40, 730, 1), (-38, 560), (-14, 456), (34, 392), (80, 356), (112, 360), (140, 392), (154, 440), (160, 500), (148, 548), (120, 566), (60, 572), (40, 730, 1)], 8)); BO = 'M84 356Q126 362 144 402Q162 446 160 500Q154 546 120 565Q90 572 60 571'
    s += p(CH, '#5a2fb4')+clip(CH, ''.join(p(d, c) for d, c in (('M92 352C112 410 96 480 70 580H104C126 520 136 450 124 380Z', '#432094'), ('M46 380C62 440 40 510 22 580H46C66 520 80 440 66 372Z', '#432094'), ('M6 410C14 460 -4 530 -20 580H-6C12 520 28 460 22 400Z', '#432094')))+''.join(tr(f'M-50 {y+40}Q50 {y+22} 118 {y-30}T176 {y-90}', '#a57bf6', w) for y, w in ((530, 5), (544, 2.6))))+tr(BO, '#c3a6f8', 5)
    s += ''.join(tr(f'M{x} {y}l{dx} {dy}', '#c3a6f8', 2.6) for x, y, dx, dy in ((160, 470, 12, 7), (161, 486, 12, 8), (160, 502, 12, 9), (157, 517, 11, 11), (151, 532, 10, 13), (142, 547, 7, 14), (130, 558, 4, 14), (116, 565, 2, 14), (101, 569, 0, 13), (86, 571, -1, 12)))
    # l'avant-bras debout, la main sur le linge
    AV = poly(lissage([(228, 566, 1), (222, 500), (210, 398), (246, 392), (264, 480), (274, 566, 1)], 8)); s += lisere(AV, PAP, -6, 0)+tr('M236 420Q252 490 248 552', VF, 4)+petite_main((250, 520), (221, 352), 1.0)
    # la table : le journal, le bougeoir du 8, la fiole, la carafe
    s += R(-10, TA, 450, 584, '#4a2499')+R(-10, TA, 450, TA+4, '#b797f5')+R(-10, 584, 450, 830, NUIT)
    s += p('M150 566L166 552H232L236 566Z', PAP)+p('M150 566L166 552H198L196 566Z', LIL)+tr('M172 558H190M206 558H226', V, 2.4)
    s += p(f'M{BX-42} {TA-10}H{BX+42}L{BX+32} {TA+1}H{BX-32}Z', INK)+tr(f'M{BX+38} {TA-8}c26 -10 26 14 0 12', INK, 5)+tr(f'M{BX-40} {TA-10}H{BX+40}', LIL, 2.6)
    s += R(BX-14, 372, BX+14, TA-9, PAP)+R(BX+3, 372, BX+14, TA-9, LIL)+tr(f'M{BX-11} 376V430', PAP, 8)+tr(f'M{BX+12} 376V452', LIL, 8)+el(BX, TA-10, 18, 5, PAP)+tr(f'M{BX} 372V362', INK, 3.4)
    s += g(f'translate({BX} 364) scale(.62)', p('M0 4C-24 -8 -20 -38 0 -78C20 -38 24 -8 0 4Z', V)+p('M0 2C-10 -6 -9 -20 0 -40C9 -20 10 -6 0 2Z', PAP))
    s += g(f'translate(382 {TA}) scale(.128)', carafe(-330, t, 1, houle=.4))
    s = fond_+g('translate(12 -58)', s)
    # les rideaux de lin, écartés
    s += R(-10, 0, 450, 12, VN)+rideau(-6, 62, 8, 712, t, (PAP, '#d9c9f3', '#b9a0ee'), vent=5, n=3)+rideau(446, 416, 8, 712, t+1, (PAP, '#d9c9f3', '#b9a0ee'), vent=-4, n=3)
    return s
def goutte7(x, y, k): return f'M{x} {y-24*k}C{x+5*k} {y-8*k} {x+13*k} {y} {x+13*k} {y+9*k}A{13*k} {13*k} 0 0 1 {x-13*k} {y+9*k}C{x-13*k} {y} {x-5*k} {y-8*k} {x} {y-24*k}Z'


# ------------------------------------------------------------ la façade, de près
def baie(x, y, w, h, clair=0.):
    """Une fenêtre éteinte : l'encadrement de pierre, la clef, l'appui, les persiennes, les rideaux de lin derrière les carreaux."""
    s = R(x-w-3.2, y-h-3.4, x+w+3.2, y+1, '#634ab2')+p(f'M{x-3.4} {y-h-6.4}H{x+3.4}L{x+2.4} {y-h}H{x-2.4}Z', '#7359c2')+R(x-w, y-h, x+w, y, BAIE)
    s += ''.join(p(f'M{x+d*w} {y-h}H{x+d*w*.42:.1f}C{x+d*w*.40:.1f} {y-h*.62:.1f} {x+d*w*.62:.1f} {y-h*.36:.1f} {x+d*w*.72:.1f} {y}H{x+d*w}Z', '#5b48a4')+tr(f'M{x+d*w*.72:.1f} {y-h}Q{x+d*w*.70:.1f} {y-h*.5:.1f} {x+d*w*.86:.1f} {y}', '#43318a', 1) for d in (-1, 1))
    s += clip(f'M{x-w} {y-h}H{x+w}V{y}H{x-w}Z', p(f'M{x-w} {y-h*.52:.1f}L{x+w*.5:.1f} {y-h}H{x+w}L{x-w} {y-h*.30:.1f}Z', '#8d7bd6', op=.16))
    s += R(x-1.1, y-h, x+1.1, y, '#6a51ba')+''.join(R(x-w, y-h*k-.7, x+w, y-h*k+.7, '#6a51ba') for k in (.34, .67))
    s += R(x-w-5, y, x+w+5, y+3, '#7359c2')+R(x-w-4, y+3, x+w+4, y+4.4, MU3)
    for d in (-1, 1):
        a, b = sorted((x+d*(w+4), x+d*(w+15.5))); s += R(a, y-h-1, b, y, '#2f1c66')+''.join(R(a+1.4, q, b-1.4, q+1.1, '#4a3392') for q in np.arange(y-h+1.6, y-h/2-2, 2.7))+''.join(R(a+1.4, q, b-1.4, q+1.1, '#4a3392') for q in np.arange(y-h/2+1.8, y-2, 2.7))
    return s
def glycine():
    """La glycine : elle part du pied de la porte, longe le bandeau sous le balcon et monte le long de sa fenêtre ; la lampe éclaire ses feuilles les plus proches."""
    r_ = random.Random(11); TR = [bez('M-60 4C-52 -30 -64 -70 -54 -100C-48 -122 -20 -126 20 -124C60 -122 74 -132 92 -128', 60), bez('M-54 -100C-62 -130 -52 -160 -58 -190C-62 -212 -52 -226 -30 -226', 40), bez('M20 -124C44 -128 54 -150 50 -176', 24)]
    s = ''.join(fil(P, '#1c0e40', w) for P, w in zip(TR, (4.2, 2.6, 2)))+fil(TR[0]+np.array([1, 0]), '#3d2a7c', 1)
    lum = lambda x, y: max(0., 1-math.hypot(x, (y+172))/88); F, B = [], []
    for P, n in zip(TR, (120, 76, 36)):
        for _ in range(n):
            q = P[r_.randrange(4, len(P))]; F.append((q[0]+r_.gauss(0, 5.5), q[1]+r_.gauss(0, 5.0), r_.uniform(0, 360), r_.uniform(.8, 1.35)))
        F += [(P[-1][0]+dx, P[-1][1]+dy, a, 1.3) for dx, dy, a in ((-3, 0, 20), (-2, 1, -40), (-1, 2, 75), (-5, -1, 200), (-1, -1, -5))]
        for i in range(6, len(P), 8): B.append((P[i][0]+r_.uniform(-3, 3), P[i][1]+3, r_.uniform(9, 17)))
    F = [q for q in F if not (FX0-3 < q[0] < FX1+3 and FY0-4 < q[1] < FY1+4)]
    for i, (x, y, a, k) in enumerate(F): c = teinte(('#164a49', '#1c5553', '#123c40')[i % 3], ('#4aa592', '#58b5a1', '#3ba18f')[i % 3], lum(x, y)); s += g(f'translate({x:.1f} {y:.1f}) rotate({a:.0f}) scale({k:.2f})', p('M0 0C1.600 -2.600 4.800 -2.800 7 0C4.800 2.200 1.600 2 0 0Z', c))
    for x, y, l in B:
        if FX0-4 < x < FX1+4 and y < FY1+3: continue
        for j in range(int(l/1.9)): u = j/(l/1.9); s += el(round(x+(j % 3-1)*1.7*(1-u), 1), round(y+j*1.9, 1), round(1.9*(1-.5*u), 2), 1.5, teinte(('#7c62cc', '#5f48ae')[j % 2], ('#e6dbf5', LIL)[j % 2], lum(x, y+l/2)))
    return s
def facade():
    """La maison du 6, la nuit : mêmes places, mêmes tailles ; la pierre, l'ardoise, les persiennes, la ferronnerie."""
    n_ = lambda a, b: b; s = maison(0, 0, 0, nuit=1., clos=True)
    # l'ardoise, puis la lucarne par-dessus
    T_ = 'M-262 -232L-168 -392H190L262 -232Z'; r_ = random.Random(5); q = ''
    for j, y in enumerate(np.arange(-388, -230, 7.2)): q += ''.join(p(f'M{x:.1f} {y:.1f}v4.200q5.200 4.600 10.400 0v-4.200Z', r_.choice(('#24124f', '#291657', '#200f47', '#2d1a5e'))) for x in np.arange(-268+(j % 2)*5.2, 268, 10.4))
    s += clip(T_, q+R(-300, -236, 300, -232, '#160b36'))+R(-166, -394, 190, -390, '#3d2a7c')+g(f'translate(0 {LY}) scale({LK}) translate(-540 -1180)', lucarne(n_, BAIE))
    # la pierre : l'assise, les joints ; la corniche et ses modillons ; le bandeau
    M = f'M-236 -214H236V0H-236Z'; q = R(-240, -216, 240, 2, MU1); r_ = random.Random(9)
    for j, y in enumerate(np.arange(-214, 0, 12.6)):
        for x in np.arange(-250+(j % 2)*15, 240, 30):
            if r_.random() < .30: q += R(x, y, x+30, y+12.6, r_.choice(('#4d3695', '#573fa3', '#4a3391')))
            q += tr(f'M{x:.1f} {y:.1f}v12.600', '#46308d', .9)
        q += tr(f'M-240 {y:.1f}H240', '#46308d', .9)
    s += clip(M, q+p('M70 0L236 -214V0Z', '#160c2c', op=.22))
    s += clip(M, p(rond(0, -176, 62), V, op=.45))      # sa lumière sur la pierre
    s += R(-240, -236, 240, -230, '#634ab2')+R(-238, -230, 238, -224, MU2)+''.join(R(x, -224, x+5, -217, '#5a42a8')+R(x+5, -224, x+6.4, -217, MU3) for x in np.arange(-236, 236, 12))+R(-238, -217, 238, -214.5, '#5a42a8')
    s += R(-236, -124, 236, -121, '#6a51ba')+R(-236, -121, 236, -115, MU2)+R(-236, -115, 236, -113.6, MU3)
    for x, y, h, _ in BAIES: s += baie(x, y, 17, h)
    # la porte : l'encadrement, l'imposte, les panneaux, le heurtoir ; deux marches
    s += R(-41, -114, 41, 0, '#634ab2')+R(-36, -111, 36, 0, MU3)+R(-31, -108, 31, 0, '#2b1560')+R(-31, -108, 31, -91, BAIE)+''.join(tr(f'M0 -91L{31*C(a):.1f} {-91-17*S(a):.1f}', '#6a51ba', 1.2) for a in (.35, .8, 1.571, 2.34, 2.79))+R(-31, -92, 31, -89, '#6a51ba')
    for d in (-1, 1):
        for a, b in ((-84, -50), (-44, -26), (-20, -4)): x0, x1 = sorted((d*4, d*27)); s += R(x0, a, x1, b, '#1c0e40')+R(x0+1.6, a+1.6, x1-1.6, b-1.6, '#4a2c9c')+R(x0+4, a+4, x1-4, b-4, '#3d2286')
    s += R(-.7, -89, .7, 0, '#1c0e40')+el(8.5, -47, 2, 2, LIL)+tr('M-9 -48a3.400 4.200 0 1 0 5 0', LIL, 1.2)+p('M-44 0H44L52 9H-52Z', '#6a51ba')+R(-52, 9, 52, 13, MU3)+p('M-52 13H52L62 22H-62Z', '#5a42a8')+R(-62, 22, 62, 27, '#24124f')
    # sa fenêtre
    x0, y0, x1, y1 = FX0, FY0, FX1, FY1; s += R(x0-4, y0-4, x1+4, y1+1, '#a98aee')+p(f'M-4 {y0-7}H4L2.800 {y0}H-2.800Z', LIL)+R(x0-1.6, y0-1.6, x1+1.6, y1, PAP)
    for d in (-1, 1): a, b = sorted((d*26.6, d*39)); s += R(a, y0-1, b, y1, '#6a45cc')+''.join(R(a+1.4, q, b-1.4, q+1.1, '#9a7bea') for q in np.arange(y0+1.6, -178, 2.7))+''.join(R(a+1.4, q, b-1.4, q+1.1, '#9a7bea') for q in np.arange(-174, y1-2, 2.7))
    s += clip(f'M{x0} {y0}H{x1}V{y1}H{x0}Z', g(f'translate({x0} {y0}) scale(.1)', chambre7()))
    s += ''.join(R(x0 if d < 0 else x1-1.9, y0, x0+1.9 if d < 0 else x1, y1, PAP) for d in (-1, 1))
    s += glycine()
    # le balcon de fer, en contre-jour
    s += R(-31, y1, 31, y1+3.4, '#b797f5')+R(-29, y1+3.4, 29, y1+5.4, '#4a3392')+tr('M-29 -155.500H29', INK, 1.7)+tr('M-29 -142.500H29', INK, 1)+''.join(tr(f'M{x:.1f} -155V-140.500', INK, .9) for x in np.arange(-28.5, 29, 6.33))
    s += ''.join(tr(f'M{x:.1f} -149c-2.600 -3.600 -5 .600 -2.400 2.200M{x:.1f} -149c2.600 -3.600 5 .600 2.400 2.200', INK, .8) for x in np.arange(-25.3, 27, 6.33))
    # deux papillons de nuit
    for x, y, a, k in ((34, -221, -20, .55), (46, -192, 14, .45)): s += g(f'translate({x} {y}) rotate({a}) scale({k})', p('M0 0C-1 -4 -6 -5 -6.500 -2C-6 1 -2 2 0 .600C2 2 6 1 6.500 -2C6 -5 1 -4 0 0Z', LIL)+tr('M0 -1.600V2.400', VF, .9))
    # la nuit retombe loin de sa lumière ; les buissons, avec leurs feuilles et leurs roses
    r_ = random.Random(4); s += lot1.jardin(1.)
    for x, y, w, h in ((-214, 6, 62, 58), (-150, 10, 44, 34), (86, 10, 26, 22), (196, 8, 54, 46)):
        for _ in range(int(w*1.5)):
            u = r_.uniform(-.86, .86); v = r_.uniform(.06, .92)*math.sqrt(1-u*u)*.92; s += g(f'translate({x+w*u:.1f} {y-h*v:.1f}) rotate({r_.uniform(0, 360):.0f})', p('M0 0C1.600 -2.400 4.600 -2.600 6.600 0C4.600 2 1.600 1.800 0 0Z', r_.choice(('#21625c', '#175250', '#0d3032', '#2a7a70'))))
        for _ in range(w//11): u, v = r_.uniform(-.7, .7), r_.uniform(.25, .75); a, b = x+w*u, y-h*v*math.sqrt(1-u*u); s += el(round(a, 1), round(b, 1), 3.4, 3.1, '#8d78d0')+tr(f'M{a-1.6:.1f} {b:.1f}q1.600 -2.400 3.200 0q-1.200 2 -2.400 .400', '#4a3392', .8)
    return s


def plan7(Z=3.1, cy=516.):
    """La maison du 6, au même endroit, la nuit ; la caméra avance vers sa fenêtre."""
    vrai, on = lot1.maison, lot1.ondes; lot1.maison = lambda t, *a, **k: ''; lot1.ondes = lambda t, c: ''
    try: s = plan6(19.1)
    finally: lot1.maison, lot1.ondes = vrai, on
    z = mix(1.0, 1.10, _f(17.06, 20.5, 19.1)); s = g(f'translate(540 700) scale({1/z:.5f}) translate(-540 -700)', s).replace(V, '#3d2286')+R(-400, -400, 1500, 1800, NUIT, .35)
    M = {'#e9def5': MU1, '#b9a2ea': MU2, '#7f62cc': MU3, '#6b4cc0': '#2f1c66', '#43218f': '#24124f', '#25104f': '#170b36'}; f = facade(); 
    s += g('translate(540 700) scale(1.08)', re.sub('#[0-9a-f]{6}', lambda m: M.get(m[0], m[0]), f))
    return g(f'translate(540 680) scale({Z}) translate(-540 {-cy})', s)


if __name__ == '__main__':
    ICI.mkdir(exist_ok=True); im = lambda svg: Image.fromarray(image(svg)); C_ = im(plan7()); C_.save(ICI/'07-c.jpg', quality=93)
    L = (im(plan6(18.55)), C_, im(plan7(11.5, 508.)), im(dessin2(22.33)))
    o = Image.new('RGB', (len(L)*734-14, 906), 'white'); [o.paste(q.resize((720, 906), Image.LANCZOS), (i*734, 0)) for i, q in enumerate(L)]; o.save(ICI/'07-c-raccords.jpg', quality=90); L[2].save('/tmp/7gros.jpg', quality=93)
