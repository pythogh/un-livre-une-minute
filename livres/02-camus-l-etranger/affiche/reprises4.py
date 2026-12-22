"""Livre 2 · pistes monumentales pour 3, 5 à 8 et 13. python3 …/reprises4.py"""
from lot5 import *
from affiche import _f, image


def bloc(x, y, w, h, e, c=INK, cote='#4a4448'):
    """Une dalle debout, vue de trois quarts. x, y : coin bas gauche de la face."""
    return p(f'M{x+w} {y}L{x+w+e} {y-e*.55}V{y-h-e*.55}L{x+w} {y-h}Z', cote)+p(f'M{x} {y-h}L{x+e} {y-h-e*.55}H{x+w+e}L{x+w} {y-h}Z', '#6a6268' if c == INK else CR)+carre(x, y-h, w, h, c)


def d3():
    """Le télégramme est le premier domino."""
    s = fond(JA)+p('M-20 560Q540 520 1100 540V1400H-20Z', JO)+el(250, 260, 130, 130, CR); D_ = []
    x, y, h = 262, 1204, 112
    for i in range(8):
        w = h*.60; D_.append((x, y, w, h, h*.13)); x += w*.62+h*.10; y -= h*.17+10; h *= 1.40
    for i, (x, y, w, h, e) in reversed(list(enumerate(D_))):
        s += p(f'M{x} {y}H{x+w}L{x+w+h*.55} {y+h*.16}L{x+h*.45} {y+h*.18}Z', JF)
        s += bloc(x, y, w, h, e) if i else bloc(x, y, w, h, e, CR, SAB)+g(f'translate({x+w/2:.1f} {y-h/2:.1f}) scale({w/108:.3f} {h/136:.3f})', telegramme())
    m = homme(t=0, mav=(-120, -430), tete=4); return s+pose_(196, 1216, .235, m, homme(t=0, mav=(-120, -430), vide=INK), .75, .30, JF, -1)


def fissure(P, w0, w1, seed=4):
    r = random.Random(seed); Q = []
    for a, b in zip(P, P[1:]):
        for j in range(6): v = j/6; Q.append((mix(a[0], b[0], v)+r.uniform(-15, 15), mix(a[1], b[1], v)+r.uniform(-11, 11)))
    n = len(Q); A = [(x-mix(w0, w1, i/n)*r.uniform(.6, 1.2), y) for i, (x, y) in enumerate(Q)]; B = [(x+mix(w0, w1, i/n)*r.uniform(.6, 1.2), y+4) for i, (x, y) in enumerate(Q)]; return poly(A+B[::-1])


def e3():
    """Le télégramme est tombé. À ses pieds, le monde se fend jusqu'au soleil."""
    s = fond(BL)+el(560, 400, 250, 250, JA)+p('M-20 640H1100V1400H-20Z', PAP)+carre(-20, 640, 1120, 12, CR)
    P = [(420, 1130), (520, 1030), (450, 930), (580, 830), (520, 740), (600, 660), (548, 560), (610, 470), (552, 380), (580, 290)]
    s += g('translate(12 12)', p(fissure(P, 46, 7), SAB))+p(fissure(P, 46, 7), INK)
    for Q, a, i in (([(520, 1030), (690, 1060), (830, 1160), (1120, 1210)], 24, 7), ([(450, 930), (330, 1000), (200, 950), (-40, 1000)], 22, 8), ([(580, 830), (760, 800), (900, 850), (1120, 800)], 18, 9), ([(420, 1130), (400, 1230), (470, 1400)], 40, 10), ([(520, 740), (380, 720), (250, 760)], 11, 11), ([(610, 470), (700, 420), (760, 340)], 9, 12)): s += p(fissure([(y, x) for x, y in Q], a, 4, i), INK).replace('<path', '<path transform="matrix(0 1 1 0 0 0)"')
    s += pose_(268, 1240, .27, homme(t=0, tete=-6), homme(t=0, vide=INK), -.55, .42, SAB, -1)
    return s+g('translate(404 1098) rotate(-16) scale(.8 .46)', p('M-50 -62H62V76H-50Z', SAB)+telegramme())


# ------------------------------------------------------------ 5 à 8, piste A : le cercueil monumental
HEX = [(-190, 0), (-330, -760), (-200, -1010), (200, -1010), (330, -760), (190, 0)]
def monolithe(k=1):
    s = p('M190 0L330 -760L200 -1010L262 -1040L398 -780L252 -26Z', '#4a4448')+p(poly(HEX), INK)+'<path d="M-160 -34L-292 -752L-180 -972H180L292 -752L160 -34Z" fill="none" stroke="#5a5357" stroke-width="9"/>'
    s += tr('M0 -880V-430M-120 -740H120', JA, 34)+''.join(el(x, y, 15, 15, JA) for x, y in ((-160, -950), (160, -950), (-288, -756), (288, -756), (-168, -60), (168, -60))); return s


def A5():
    s = fond(CR)+el(540, 470, 400, 400, JA)+p('M-20 1040H1100V1400H-20Z', JO)
    s += p('M350 1100H730L1100 1330V1400H420Z', JF)+g('translate(540 1100) scale(.98)', monolithe())
    c = M1.corps(39.0); return s+pose_(890, 1190, .20, homme(t=0, allure=c), homme(t=0, allure=c, vide=INK), .6, .5, INK, -1)


def couche(x, y, k):
    """Le cercueil couché, vu de côté, comme une falaise. x : bout droit, y : base."""
    s = p('M-960 0L-930 -330H-60L0 0Z', INK)+p('M-946 -330L-900 -452H-100L-46 -330Z', '#2f292d')+carre(-930, -330, 880, 22, JO)+tr('M-880 -430H-110', '#5a5357', 9)
    for a in (-760, -280): s += carre(a-120, -214, 34, 62, JO)+carre(a+86, -214, 34, 62, JO)+carre(a-150, -178, 300, 26, JA)+carre(a-150, -160, 300, 8, JF)
    return g(f'translate({x} {y}) scale({k})', s)


def A6():
    s = fond(BF); r = random.Random(3)
    for _ in range(60): a = r.choice((2.5, 3, 4)); s += el(r.uniform(0, 1080), r.uniform(0, 700), a, a, MER)
    s += el(250, 270, 130, 130, JA)+carre(-20, 1130, 1120, 300, '#07111f')+couche(900, 1150, 1.06)
    m = assis_((-104, -560), (30, -346))+g('translate(-134 -254) rotate(180)', cigarette(0, 96))
    s += g('translate(778 676) scale(-.40 .40)', m)+fumee(836, 574, 0, 440, CR, 2.0)
    return s+g('translate(672 672) scale(.085)', bol(0))+fumee(672, 632, 1, 80, CR, .5)


def A7():
    s = fond(BF); r = random.Random(12); s += carre(-20, 1130, 1120, 300, BL)
    G = []
    for _ in range(4000):
        x, y, a = r.uniform(10, 1070), r.uniform(70, 1090), r.uniform(30, 66)
        if (abs(x-800) > 150 or y > 900 or y < 200) and all(math.hypot(x-u, (y-v)*.62) > (a+b)*1.35 for u, v, b in G) and len(G) < 26: G.append((x, y, a))
    for x, y, a in G: s += goutte(x, y, a, MER)+tr(f'M{x-a*.52:.0f} {y-a*.1:.0f}Q{x-a*.6:.0f} {y+a*.4:.0f} {x-a*.2:.0f} {y+a*.66:.0f}', CR, a*.13)
    s += couche(900, 1180, 1.06); w = 'M-40 1130Q60 1096 160 1130T360 1130T560 1130T760 1130T960 1130T1160 1130'; s += p(w+'V1400H-40Z', BL)+tr(w, CR, 12)
    for x in (130, 420, 1000): s += el(x, 1210, 90, 16, 'none', MER, 8)
    return s+g('translate(778 706) scale(-.40 .40)', assis_((-104, -560), (30, -346))+g('translate(-134 -254) rotate(180)', cigarette(0, 96)))+fumee(836, 604, 0, 300, CR, 1.4)


def plonge(): return homme(t=0, mav=(-34, -780), mar=(6, -786), tete=-4)
def A8():
    s = fond(JA)+el(800, 300, 210, 210, '#ffd057')+carre(-20, 1010, 1120, 400, BL)+couche(610, 1060, 1.06)
    w = 'M-40 1020Q60 990 160 1020T360 1020T560 1020T760 1020T960 1020T1160 1020'; s += p(w+'V1400H-40Z', BL)+tr(w, CR, 12)
    for x, y in ((180, 1130), (520, 1200), (900, 1150), (300, 1290), (760, 1300)): s += tr(f'M{x} {y}q30 -16 60 0t60 0', MER, 8)
    return s+tr('M590 520Q700 360 800 560', CR, 7, .0)+g('translate(690 430) rotate(152) scale(.40)', plonge())


# ------------------------------------------------------------ 5 à 8, piste B : les pleureuses hautes comme des montagnes
def pleureuse(x, y, k, pl=INK, larme=0, sens=1):
    s = p(poly(lissage([(-300, 0, 1), (-270, -260), (-190, -520), (-150, -700), (-60, -830), (70, -850), (160, -760), (170, -640), (128, -560), (190, -380), (270, -170), (300, 0, 1)], 12)), pl)
    s += p(poly(lissage([(98, -742), (160, -700), (160, -628), (112, -588), (74, -640)], 8)), '#0a0d14')
    s += tr('M-60 -790Q-150 -480 -190 -10M30 -800Q-30 -460 -50 -10M100 -560Q90 -300 110 -10M160 -400Q210 -200 214 -10', '#4a4448', 9)
    if larme > 0:
        A = [(118-10*S(v*9), -640+640*v*larme) for v in np.linspace(0, 1, 24)]; s += ruban([(a+10+130*v*v, b) for (a, b), v in zip(A, np.linspace(0, 1, 24))], 26, 120, BL)+ruban([(a+4+130*v*v, b) for (a, b), v in zip(A, np.linspace(0, 1, 24))], 6, 18, MER)
    return g(f'translate({x} {y}) scale({k*sens} {k})', s)


def B5():
    s = fond(PAP)+el(540, 470, 330, 330, JA)+carre(-20, 1060, 1120, 350, JO)
    s += pleureuse(540, 1070, 1.02, '#2f292d')+pleureuse(170, 1090, 1.16)+pleureuse(920, 1090, 1.16, sens=-1)
    s += g('translate(540 1136) scale(.17)', cercueil())+tr('M486 1136v26M594 1136v26', INK, 6); c = M1.corps(39.0)
    return s+pose_(690, 1250, .19, homme(t=0, allure=c), homme(t=0, allure=c, vide=INK), .6, .4, JF, -1)


def B6():
    s = fond(BN)+el(540, 330, 190, 190, CR)+carre(-20, 1080, 1120, 330, '#07111f')
    for a in (pleureuse(540, 1090, 1.02, '#12223f'), pleureuse(170, 1110, 1.16, '#0f1b33'), pleureuse(920, 1110, 1.16, '#0f1b33', sens=-1)): s += a.replace('#4a4448', '#234268')
    s += g('translate(560 1190) scale(.30)', carre(-80, 0, 190, 60, JO)+assis_((-104, -560), (30, -346))+g('translate(-134 -254) rotate(180)', cigarette(0, 96)))
    return s+fumee(516, 1112, 0, 860, CR, 3.2, .95)


def B7():
    s = fond(PAP)+el(540, 470, 330, 330, JA)+carre(-20, 1030, 1120, 380, BL)
    s += pleureuse(540, 1070, 1.02, '#2f292d', 1)+pleureuse(170, 1090, 1.16, INK, 1)+pleureuse(920, 1090, 1.16, INK, 1, -1)
    w = 'M-40 1080Q60 1050 160 1080T360 1080T560 1080T760 1080T960 1080T1160 1080'; s += p(w+'V1400H-40Z', BL)+tr(w, CR, 10)
    for x, y in ((120, 1180), (860, 1200), (250, 1300), (740, 1310)): s += tr(f'M{x} {y}q30 -16 60 0t60 0', MER, 8)
    s += p('M400 1262Q430 1200 540 1196T690 1262Q540 1290 400 1262Z', JA)+tr('M400 1262Q540 1294 690 1262', CR, 9)
    return s+g('translate(560 1186) scale(.27)', assis_((-104, -560), (30, -346))+g('translate(-134 -254) rotate(180)', cigarette(0, 96)))+fumee(520, 1116, 0, 180, CR, 1.0)


def B8():
    s = fond(BL); r = random.Random(4)
    s += g('translate(0 0) scale(1 -.62) translate(0 -1090)', (pleureuse(540, 1070, 1.02, BF)+pleureuse(170, 1090, 1.16, '#123f75')+pleureuse(920, 1090, 1.16, '#123f75', sens=-1)).replace('#4a4448', BF).replace('#0a0d14', BF))
    for i in range(40): x, y = r.uniform(-20, 1060), r.uniform(20, 1340); s += tr(f'M{x:.0f} {y:.0f}q26 -14 52 0t52 0', MER if i % 2 else BF, 7)
    for sg in (-1, 1): s += ruban([(560+sg*(16+75*u*4), 900-560*u*1.1) for u in np.linspace(0, 1, 30)], 18, 8, CR)
    return s+g('translate(560 900) scale(1.25)', nageur(0, 17.0).split('>', 1)[1].rsplit('</g>', 1)[0])


# ------------------------------------------------------------ 13 : le voile ; le signe égal
def voile(P, w):
    Q = np.array(lissage(P, 16)); n = np.gradient(Q, axis=0); n = np.c_[-n[:, 1], n[:, 0]]/np.hypot(*n.T)[:, None]; W = np.interp(np.linspace(0, 1, len(Q)), np.linspace(0, 1, len(w)), w)[:, None]
    s = p(poly(list(Q+n*W/2)+list((Q-n*W/2)[::-1])), '#ffffff')
    for f in (-.36, -.18, .02, .20, .37): s += ruban([tuple(a) for a in (Q+n*W*(f+.05*np.sin(np.linspace(0, 11, len(Q)))[:, None]))], 3, 13, SAB if f != .37 else '#d3bd88')
    return s


def A13():
    s = fond(BL)+el(250, 250, 150, 150, JA)+p('M-20 640Q540 590 1100 640V1400H-20Z', JA)+p('M-20 640Q540 590 1100 640V654Q540 604 -20 654Z', JO)
    H = lissage([(838, 578, 1), (740, 548), (640, 470), (520, 452), (400, 350), (260, 336), (120, 236), (-60, 210, 1)], 20); B = lissage([(846, 604, 1), (770, 640), (680, 760), (560, 790), (470, 930), (330, 950), (190, 1090), (-60, 1110, 1)], 20)
    H, B = [np.array([(np.interp(u, np.linspace(0, 1, len(c)), [q[0] for q in c]), np.interp(u, np.linspace(0, 1, len(c)), [q[1] for q in c])) for u in np.linspace(0, 1, 90)]) for c in (H, B)]
    s += p('M838 850C640 900 420 960 -40 1000V1180C300 1130 640 1010 838 850Z', JO)
    s += ''.join(p(poly([tuple(H[i]), tuple(H[min(89, i+2)]), tuple(B[min(89, i+2)]), tuple(B[i])]), CR) for i in range(0, 89))
    for f, l in ((.10, 5), (.24, 22), (.38, 7), (.52, 30), (.66, 9), (.80, 26), (.92, 6)): s += ruban([tuple(a) for a in H*(1-f)+B*f+np.c_[np.zeros(90), 26*np.sin(np.linspace(0, 9, 90)+7*f)*np.linspace(0, 1, 90)]], 2, l*2, SAB if l < 12 else '#efe3c4')
    s += pose_(858, 790, .32, teinter(femme(0), [(JA, '#ffffff'), (JO, SAB)]), femme(0, INK), .6, .35, JF, 1); c = M1.corps(39.0)
    return s+pose_(300, 1262, .25, homme(t=0, allure=c), homme(t=0, allure=c, vide=INK), .6, .30, INK, 1)


def A13b():
    """Raccord : le voile devient le rideau de Raymond."""
    s = fond(BN)+carre(160, 110, 760, 1010, BL)+carre(200, 150, 680, 930, JA); H = homme(t=0, vide=INK, mav=(60, -790), pli_av=1); q = g('translate(640 1330) scale(1.35)', H)+g('translate(330 1370) scale(-1.2 1.2)', femme(0, INK, 0, 10))
    s += clip('M200 150H880V1080H200Z', carre(200, 150, 680, 930, '#fff1c9')+teinter(q, [(INK, '#3a3238')])+''.join(tr(f'M{x} 150Q{x+18} 600 {x-14} 1080', '#e9cf8f', 10) for x in range(230, 880, 62)))
    return s+carre(130, 1080, 820, 44, BL)+carre(-20, 1200, 1120, 24, '#1b3d6b')


def B13():
    s = fond(JA)+grains(-60, 1140, 20, 1400, 80, 33, JO)
    for y, c, f in ((560, homme(t=0, vide=INK), homme(t=0)), (820, femme(0, INK), teinter(femme(0), [(JA, CR), (JO, SAB)]))): s += g(f'translate(900 {y}) rotate(90) scale(1.0 -1) scale(1.0 1.14)', c)+g(f'translate(900 {y+14}) scale(.27)', f)
    return s


if __name__ == '__main__':
    sys.path.insert(0, 'livres/04-dostoievski-crime-et-chatiment/recomposition')
    from matiere import imprimee
    from PIL import ImageDraw, ImageFont
    F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26)
    def feuille(L, col, nom, w=470, h=592):
        im = Image.new('RGB', (col*(w+14)+14, -(-len(L)//col)*(h+46)+14), '#f6f0e4'); d = ImageDraw.Draw(im)
        for k, (n, f) in enumerate(L):
            a = Image.fromarray(imprimee(image(f()), 0).astype('uint8')).resize((w, h), Image.LANCZOS); x, y = 14+k%col*(w+14), 8+k//col*(h+46); im.paste(a, (x, y+34)); d.text((x+2, y), n, fill=INK, font=F)
        im.save(nom, quality=91)
    feuille([('3 A', d3), ('3 B', e3), ('13 A', A13), ('13 A → 14', A13b), ('13 B', B13)], 5, 'out/camus-pistes-3-13.jpg')
    feuille([('5', A5), ('6', A6), ('7', A7), ('8', A8)], 4, 'out/camus-pistes-5-a-8.jpg')
