"""Livre 2 · nouvelles idées, esquisses fixes : 1, 3, 5, 6, 7, 14, 15, 22, 23, 24. python3 …/reprises.py"""
from lot2 import *
from affiche import _f, image
def carre(x, y, w, h, c): return p(f'M{x} {y}H{x+w}V{y+h}H{x}Z', c)
def teinter(s, d):
    for a, b in d: s = s.replace(a, b)
    return s


def n1(t=0):
    """La ville la nuit : une seule fenêtre allumée. Elle s'éteint, sa lumière monte et devient le soleil du plan 2."""
    D = [(CR, '#2c568a'), (PAP, '#234872'), (SAB, '#1b3a61'), ('#d3bd88', '#152f52'), (BF, '#0b1c36')]; s = fond(BN); r = random.Random(8)
    for _ in range(46): a = r.choice((2.5, 3, 4)); s += el(r.uniform(0, 1080), r.uniform(0, 330), a, a, '#8fb0dc')
    s += teinter(g('translate(-60 -58)', alger())+g('translate(-470 -40)', alger()), D)+carre(-20, 430, 1120, 210, '#234872')+carre(-20, 420, 1120, 24, '#2c568a')+carre(-20, 612, 1120, 28, '#1b3a61')
    for x in (150, 905): s += carre(x-8, 496, 80, 144, '#2c568a')+carre(x, 504, 64, 136, '#0f2747')
    s += carre(-20, 638, 1120, 800, '#122c52')
    s += el(PX, PY, 600, 296, 'none', '#1f4473', 9)+el(PX, PY, 480, 237, 'none', '#1f4473', 5)
    for i, b in enumerate(range(0, 360, 15)):
        u, v = S(math.radians(b)), -C(math.radians(b)); q0 = .83 if i % 3 else .74; s += tr(f'M{PX+600*q0*u:.0f} {PY+296*q0*v:.0f}L{PX+579*u:.0f} {PY+286*v:.0f}', '#1f4473', 9 if i % 3 else 17)
    s += carre(817, 275, 36, 50, JA)+tr('M835 275V325', JF, 4)+p('M817 325H853L905 438H785Z', JA, op=.16)
    return s+g(f'translate({PX} {PY}) scale({PK})', el(0, 4, 90, 14, '#0b1c36')+homme(t=0, mav=MAIN, mar=(16, -346), tete=-9, main_av=False)+g('translate(-148 -504) rotate(-9)', telegramme())+PINCE)


def n3():
    """« Tout est déjà là » : la page se déplie, toute l'histoire est dedans, en papier découpé."""
    s = fond(JA)+grains(-60, 1140, 20, 1400, 60, 9, JO)+p('M40 660L1060 660L1130 1250L96 1250Z', JF)
    s += p('M22 600Q300 566 540 606Q780 566 1058 600V1210Q780 1176 540 1210Q300 1176 22 1210Z', BL)+g('translate(0 266)', page(40, 540, -1)+page(540, 1040, 1))
    s += clip('M80 626H520V1170H80Z', g(f'translate(80 626) scale({K3})', plan2(4.2)))+p('M516 598Q530 596 540 602V1202Q530 1192 516 1196Z', SAB)
    def pose(x, y, h, corps_): return g(f'translate({x} {y})', g('matrix(1 0 -.62 -.30 0 0)', teinter(corps_, [(c, SAB) for c in (INK, JA, BL, BF, BN, CR, JF, JO, PAP)]))+corps_)
    juge = carre(-150, -330, 300, 330, BL)+p('M-170 -330L0 -420L170 -330Z', BF)+''.join(carre(x, -300, 30, 270, CR) for x in (-120, -50, 20, 90))+carre(-170, -30, 340, 30, BF)
    cyp = lambda h, w: p(poly(lissage([(-w*.4, 0, 1), (-w, -h*.35), (-w*.6, -h*.75), (0, -h, 1), (w*.6, -h*.75), (w, -h*.35), (w*.4, 0, 1)], 8)), INK)
    s += pose(690, 770, 0, el(0, -150, 118, 118, JA)+p('M-140 0V-86Q-60 -104 0 -88T140 -92V0Z', BF))
    s += pose(930, 760, 0, g('scale(.62)', juge))
    s += pose(770, 860, 0, g('scale(.62)', p(poly(lissage([(-95, 0, 1), (-70, -170), (-20, -330, 1), (50, -300), (95, -120), (110, 0, 1)], 6)), INK)+p('M-20 -330L-34 -190L30 -120L50 -300Z', BN)))
    for x, y, h, w in ((1006, 930, 250, 26), (958, 930, 180, 22), (910, 930, 130, 18)): s += pose(x, y, 0, cyp(h, w))
    s += pose(940, 1110, 0, carre(-54, -160, 108, 160, BF)+carre(-36, -138, 72, 74, JA)+''.join(tr(f'M{x} -138V-64', BF, 8) for x in (-17, 0, 17)))
    s += pose(775, 880, 0, g('scale(.17)', homme(t=0, vide=CR)))+pose(640, 1090, 0, g('scale(-.25 .25)', homme(t=0)))
    s += pose(790, 1100, 0, g('scale(.17)', cercueil())+tr('M-50 0l-8 22M50 0l8 22', INK, 5))
    return s


def n5():
    """Au fond, dans la lumière, le cercueil. Il tourne le dos ; la porte se referme."""
    s = fond(BF)+carre(-20, 1000, 1120, 400, BN)
    s += p('M150 1000H470L980 1400H-120Z', JA)
    s += carre(126, 236, 368, 764, BL)+carre(150, 260, 320, 740, CR)+p('M150 260H470L380 300H240Z', PAP)+p('M150 1000L240 880H380L470 1000Z', JO)+p('M150 260L240 300V880L150 1000Z', PAP)+p('M470 260L380 300V880L470 1000Z', SAB)
    s += g('translate(310 868) scale(.13)', cercueil())+tr('M268 868l-8 28M352 868l8 28', INK, 5)
    s += p('M470 260L600 196V1090L470 1000Z', BL)+p('M492 290L578 250V560L492 570ZM492 620L578 616V1000L492 950Z', '#1b5aa6')+el(566, 640, 9, 11, JA)
    m = homme(t=0, allure=M1.corps(39.0)); return s+pose_(760, 1120, .52, m, homme(t=0, allure=M1.corps(39.0), vide=INK), 1.15, .42, BN, -1)


# ------------------------------------------------------------ 6 et 7 : la veillée, vue du plafond
GENS = [(280, y, 1) for y in (300, 520, 740, 960)]+[(800, y, -1) for y in (300, 520, 740)]
MV = (800, 975)
def assis(x, y, sens, i, moi=False):
    q = carre(-92, -58, 26, 116, JF)+p(poly(lissage([(-62, -84), (-10, -96), (34, -78), (40, 0), (34, 78), (-10, 96), (-62, 84), (-72, 0)], 8)), BL if moi else INK)
    q += p(poly(lissage([(20, -76, 1), (98, -40), (102, -16), (20, -26, 1)], 5)), INK)+p(poly(lissage([(20, 76, 1), (98, 40), (102, 16), (20, 26, 1)], 5)), INK)
    if moi: q += el(118, 0, 40, 40, CR)+el(118, 0, 30, 30, '#c98a3a')+p('M104 -8Q116 -24 132 -10Q124 6 108 6Z', '#e9c98d')+el(-8, 0, 43, 38, '#1b2f52')+p('M22 -14Q44 0 22 14Z', INK)
    elif i % 3 == 1: q += el(-8, 0, 47, 43, BF)+tr('M-46 -8Q-10 -20 34 -4M-44 12Q-8 4 32 12', BL, 6)
    else: q += el(-6, 0, 64, 62, INK, '#4a4448', 5)+el(-8, 0, 40, 37, INK, JA if i % 2 else CR, 8)
    return g(f'translate({x} {y}) scale({sens} 1)', q)


def eau(k):
    r = random.Random(6); q = ''
    for i, (x, y, sg) in enumerate(GENS):
        R = k*(150+30*(i % 3)); q += p(poly([(x+sg*70*min(1, k*2)+R*(1+.10*S(3*a+i)+.06*S(5*a+2*i))*C(a), y+R*(1+.10*S(3*a+i)+.06*S(5*a+2*i))*S(a)) for a in np.linspace(0, 2*math.pi, 60)]), BL)
    return q


def veillee(k):
    s = fond(CR)
    for i in range(-1, 9):
        for j in range(-1, 11): s += carre(i*140, j*140, 140, 140, PAP) if (i+j) % 2 else ''
    s += eau(k) if k < 1.2 else fond(BL)
    if k > .5: s += el(*MV, 178, 178, CR)+el(*MV, 178, 178, 'none', '#8db8ea', 8)
    if k > .9:
        r = random.Random(3)
        for _ in range(26): x, y = r.uniform(0, 1080), r.uniform(30, 1330); s += tr(f'M{x:.0f} {y:.0f}q22 -12 44 0t44 0', '#6f9fd8', 6) if math.hypot(x-MV[0], y-MV[1]) > 250 else ''
    s += p('M470 210H610L650 460L596 1090H484L430 460Z', JF if k < .5 else BF, op=1)+g('translate(-14 -18)', p('M470 210H610L650 460L596 1090H484L430 460Z', INK)+p('M486 232H594L628 460L580 1068H500L452 460Z', '#332c30')+tr('M540 330V620M480 420H600', JA, 15)+''.join(el(x, y, 9, 9, JA) for x, y in ((492, 250), (588, 250), (506, 1050), (574, 1050), (460, 462), (620, 462))))
    for i, (x, y, sg) in enumerate(GENS): s += assis(x, y, sg, i)
    return s+assis(*MV, -1, 0, True)+g(f'translate({MV[0]-70} {MV[1]+66}) rotate(150) scale(.28)', cigarette(0))+fumee(MV[0]-146, MV[1]+100, 0, 300, '#b9ab8c' if k < .5 else BF, 1.1)


def n6(): return g('translate(540 640) scale(2.1) translate(-690 -900)', veillee(.0))
def n7(): return veillee(1.3)


def n15():
    """La poignée de main sur le palier : ensemble, leur ombre est un couteau."""
    s = fond(PAP)+p('M-20 -20H760L330 960H-20Z', CR)+el(300, 214, 104, 104, JA)+carre(296, -20, 8, 132, INK)
    s += carre(-20, 980, 1120, 420, JF)+carre(-20, 980, 1120, 18, INK)
    k = .40; mh = (-150, -440); a = lambda v=None: homme(t=0, mav=mh, mar=(16, -340), vide=v); X = 540; d = 150*k+4; K = .86
    o = g(f'translate({X+70+150*K} 980) scale({K})', a(BF))+g(f'translate({X+70-150*K} 980) scale({-K} {K})', a(BF)); hy = 980-440*K; hx = X+70
    o += g(f'translate({hx} {hy:.0f}) rotate(8)', p('M-34 60V-30H34V60Q34 96 0 96Q-34 96 -34 60Z', BF)+p('M-62 -46H62V-22H-62Z', BF)+p('M-36 -46V-330Q-20 -430 40 -486V-46Z', BF))
    s += o+el(X, 1062, 170, 16, INK, op=.35)
    r = teinter(a(), [(BL, JO), (BF, JF), ('#1b2f52', '#3a2a1c')])
    return s+g(f'translate({X+d} 1060) scale({k})', r)+g(f'translate({X-d} 1060) scale({-k} {k})', a())


def n22():
    """Un escalier immense, les juges tout en haut devant le soleil, lui tout en bas. Le mort, dans l'ombre, personne ne le regarde."""
    s = fond(BF)+el(540, 330, 300, 300, JA); N = 15
    for i in range(N, -1, -1):
        u = i/N; y = mix(1060, 440, u**.80); y2 = mix(1060, 440, min(1, (i+1)/N)**.80); w = mix(640, 215, u**.80); s += p(f'M{540-w:.0f} {y:.0f}H{540+w:.0f}V1400H{540-w:.0f}Z', BL if i % 2 else '#1a5fab')+p(f'M{540-w:.0f} {y:.0f}H{540+w:.0f}V{y+7:.0f}H{540-w:.0f}Z', '#5b97de')
    for i, (x, y, kk) in enumerate(PJ): s += ''
    for x, k in ((395, .50), (685, .50), (465, .56), (615, .56), (540, .64)): s += g(f'translate({x} {440-235*k*1.0:.0f}) scale({k})', p(poly([v[:2] for v in lissage(JUGE, 6)]), INK)+p('M-13 50H13L23 142H-23Z', CR)+p('M-50 -84H50V-68H-50Z', JA))
    s += carre(330, 418, 420, 34, INK)+carre(330, 418, 420, 6, JA)
    s += p('M-20 1052H1100V1400H-20Z', BN)+p('M340 -20H740L760 1290H320Z', JA, op=.0)+el(540, 1262, 210, 50, JA)
    m = homme(t=0, tete=8); s += pose_(540, 1262, .27, m, homme(t=0, vide=INK), .5, .22, INK)
    for i in range(4):
        for sg in (-1, 1): s += g(f'translate({540+sg*(330+i*92)} {1150+i*26}) scale({1.0+.12*i})', p(poly(lissage([(-40, 200, 1), (-40, 44), (-20, 18), (20, 18), (40, 44), (40, 200, 1)], 6)), '#07111f')+el(0, -8, 22, 27, '#07111f'))
    return s+g('translate(960 1130) scale(.27)', homme(t=0, vide='#6f86a6'))


def plateau(x, y, w=330):
    return tr(f'M{x} {y-330}L{x-w/2+10} {y}M{x} {y-330}L{x+w/2-10} {y}', INK, 8)+p(f'M{x-w/2-14} {y}H{x+w/2+14}Q{x+w/2-30} {y+66} {x} {y+70}Q{x-w/2+30} {y+66} {x-w/2-14} {y}Z', INK)+p(f'M{x-w/2-14} {y}H{x+w/2+14}V{y+12}H{x-w/2-14}Z', JA)


def n23(n=4):
    """La balance : un mort et un revolver ne pèsent rien ; chaque bêtise ajoutée fait plonger l'autre plateau, vers lui."""
    s = fond(JA)+el(540, 330, 250, 250, '#ffc94f')+carre(-20, 1150, 1120, 260, BL)+carre(-20, 1150, 1120, 12, PAP)
    a = math.radians(4+4.6*n); cx, cy, L = 540, 330, 372; gx, gy = cx-L*C(a), cy+L*S(a); dx, dy = cx+L*C(a), cy-L*S(a)
    s += p('M518 330H562L584 1150H496Z', INK)+p('M390 1150Q540 1070 690 1150Z', INK)+tr(f'M{gx:.0f} {gy:.0f}L{dx:.0f} {dy:.0f}', INK, 26)+el(cx, cy, 34, 34, INK)+el(cx, cy, 15, 15, CR)+el(gx, gy, 14, 14, CR)+el(dx, dy, 14, 14, CR)
    yg, yd = gy+330, dy+330; s += plateau(gx, yg)+plateau(dx, yd)
    s += g(f'translate({dx-10:.0f} {yd-2:.0f}) scale(.46)', gisant(CR))+g(f'translate({dx+62:.0f} {yd-66:.0f}) rotate(8) scale(1.0)', revolver())
    s += g(f'translate({gx-10:.0f} {yg:.0f}) scale(.30)', cercueil())
    s += g(f'translate({gx-64:.0f} {yg-64:.0f}) scale(.26)', bol(0))+g(f'translate({gx+58:.0f} {yg-62:.0f}) rotate(-6) scale(.86)', chapeau())+g(f'translate({gx-10:.0f} {yg-76:.0f}) rotate(-24) scale(.34)', cigarette(0))+fumee(gx+84, yg-120, 0, 200, CR, .8)
    m = homme(t=0, tete=6); return s+pose_(gx+4, 1206, .25, m, homme(t=0, vide=INK), -.35, .6, INK, -1)


def n24():
    """Le procureur a la taille d'une montagne. L'ombre de Meursault s'étire, et à l'endroit du cœur il y a une tombe."""
    s = fond(PAP)+el(540, 350, 330, 330, JA)
    q = p(poly(lissage([(540, 96), (470, 130), (380, 220), (250, 250), (60, 214, 1), (-40, 240, 1), (-40, 470, 1), (120, 440), (260, 430), (300, 560), (250, 720, 1), (830, 720, 1), (780, 560), (820, 430), (960, 440), (1120, 470, 1), (1120, 240, 1), (1020, 214, 1), (830, 250), (700, 220), (610, 130)], 8)), INK)
    q += g('translate(540 88) scale(.92)', p(poly([v[:2] for v in lissage(JUGE[:8]+JUGE[13:], 6)]), INK)+p('M-50 -84H50V-68H-50Z', JA))+p('M518 146H562L590 330H490Z', CR)+tr('M510 210H568M502 262H576', SAB, 6)
    s += g('translate(0 66)', q)+p('M-20 700Q540 660 1100 700V1400H-20Z', JA)+p('M-20 700Q540 660 1100 700V712Q540 672 -20 712Z', JO)+grains(-40, 1120, 800, 1390, 36, 4, JO)
    X, Y = 540, 880
    face = lissage([(-34, 0, 1), (-60, 150), (-66, 210), (-104, 236), (-138, 330), (-120, 376), (-30, 402), (-24, 420), (-54, 452), (-40, 494), (0, 506), (40, 494), (54, 452), (24, 420), (30, 402), (120, 376), (138, 330), (104, 236), (66, 210), (60, 150), (34, 0, 1)], 8)
    s += g(f'translate({X} {Y}) scale(1.12 .94)', p(poly(face), BF))+g(f'translate({X} {Y}) scale(.25)', homme(t=0, tete=4))
    s += g(f'translate({X+46+100*.50:.0f} {Y+288+60*.36:.0f}) scale(.50 .36)', trou(0, 60))
    return s+g(f'translate({X+44} {Y+270}) rotate(-22) scale(.10)', cercueil().replace(INK, CR).replace('#4a4448', SAB))


if __name__ == '__main__':
    sys.path.insert(0, 'livres/04-dostoievski-crime-et-chatiment/recomposition')
    from matiere import imprimee
    from PIL import ImageDraw, ImageFont
    s14 = __import__('lot1').plan14(30.86).replace(chapeau(), '')
    E_ = [('1', n1()), ('3', n3()), ('5', n5()), ('6', n6()), ('7', n7()), ('14', s14), ('15', n15()), ('22', n22()), ('23', n23()), ('24', n24())]
    w, h = 460, 579; im = Image.new('RGB', (5*(w+14)+14, 2*(h+44)+14), '#f6f0e4'); d = ImageDraw.Draw(im); F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 24)
    for k, (n, s) in enumerate(E_):
        a = image(s); Image.fromarray(a).save(f'out/n{n}.png'); a = Image.fromarray(imprimee(a, 0).astype('uint8')).resize((w, h), Image.LANCZOS); x, y = 14+k%5*(w+14), 8+k//5*(h+44); im.paste(a, (x, y+32)); d.text((x+2, y), n, fill=INK, font=F)
    im.save('out/camus-nouvelles-idees.jpg', quality=91)
