"""Livre 2 · deux pistes pour 3, 4, 6 et 29. python3 …/reprises2.py"""
from reprises import *
from affiche import _f, image
MER = '#8db8ea'
def aplat(s, c): return teinter(s, [(k, c) for k in (INK, JA, BL, BF, BN, CR, JF, JO, PAP, SAB, '#1b2f52', '#4a4448')])


def a3():
    """La phrase est un paysage : des mots hauts comme des immeubles, lui tout petit devant le point final."""
    s = fond(BL)+el(850, 210, 128, 128, JA)+p('M-20 380Q540 340 1100 380V1400H-20Z', CR)+tr('M-20 380Q540 340 1100 380', PAP, 10)
    def mot(x, y, h, m, e): 
        T = lambda c: f'<text x="0" y="0" font-family="Liberation Serif, Georgia, serif" font-weight="bold" font-size="{h}" fill="{c}">{m}</text>'
        return g(f'translate({x} {y})', g('matrix(1 0 .62 -.62 0 0)', T(SAB))+''.join(g(f'translate({e*i/6:.1f} {-e*.35*i/6:.1f})', T('#4a4448')) for i in range(6, 0, -1))+T(INK))
    s += mot(120, 510, 150, 'Aujourd’hui,', 10)+mot(80, 740, 186, 'maman est', 12)+mot(70, 1030, 276, 'morte', 18)
    s += g('translate(852 1012)', g('matrix(1 0 .62 -.62 0 0)', el(0, -46, 46, 46, SAB))+el(10, -50, 46, 46, '#4a4448')+el(0, -46, 46, 46, INK))
    m = homme(t=0, tete=4); return s+pose_(966, 1040, .27, m, homme(t=0, vide=INK), -.62, .62, SAB)


def place():
    s = fond(BL)+el(540, 150, 112, 112, JA)+g('translate(-60 -58)', alger())+g('translate(-470 -40)', alger())+carre(-20, 430, 1120, 210, PAP)+carre(-20, 420, 1120, 24, CR)+carre(-20, 444, 1120, 10, SAB)+carre(-20, 612, 1120, 28, SAB)
    for x in (150, 905): s += carre(x-8, 496, 80, 144, CR)+carre(x, 504, 64, 136, BL)+tr(f'M{x+32} 504V640', BF, 4)
    s += carre(-20, 638, 1120, 800, JA)+carre(-20, 638, 1120, 8, JO)+el(PX, PY, 600, 296, 'none', JF, 9)
    for i, b in enumerate(range(0, 360, 15)):
        u, v = S(math.radians(b)), -C(math.radians(b)); q0 = .88 if i % 3 else .82; s += tr(f'M{PX+600*q0*u:.0f} {PY+296*q0*v:.0f}L{PX+579*u:.0f} {PY+286*v:.0f}', JF, 9 if i % 3 else 17)
    return s


def b3():
    """Toutes ses ombres en même temps : chacune est un moment de l'histoire à venir."""
    s = place(); H = lambda **k: homme(t=0, vide=BF, **k)
    F = [(-56, H(mav=(-190, -470), mar=(16, -334))+aplat(g('translate(-200 -474) rotate(-6) scale(2.3)', revolver()), BF)),
         (0, H()+aplat(g('translate(0 -720) scale(.72)', cercueil()), BF)), (50, H(mav=(-60, -720), mar=(70, -720)))]
    for a, f in F: th = math.radians(a); s += g(f'translate({PX} {PY}) scale(.50)', ombre(f, 1.46*S(th), .93*C(th), BF))
    kw = dict(t=0, mav=MAIN, mar=(16, -346), tete=-9, main_av=False)
    return s+g(f'translate({PX} {PY}) scale({PK})', homme(**kw)+g('translate(-148 -504) rotate(-9)', telegramme())+PINCE)


def a4():
    """Vu du fond de la tombe : un rectangle de ciel, le soleil, et ceux qui se penchent."""
    s = fond(CR)+el(560, 580, 190, 190, JA); r = random.Random(4)
    def bord(x, y, a, k, moi=False, ch=JA): return g(f'translate({x} {y}) rotate({a}) scale({k})', dos(0, 0, 1, INK, BL if moi else INK, None if moi else ch).replace('fill="'+BL, 'fill="'+BL))
    s += bord(330, 330, 172, 1.9)+bord(520, 300, 183, 2.0, ch=CR)+bord(720, 330, 190, 1.9)
    s += bord(262, 560, 98, 1.9, ch=CR)+bord(255, 790, 84, 2.0)+bord(828, 540, -96, 1.9)+bord(800, 850, -84, 2.3, True)
    s += bord(400, 1010, 8, 2.0)+bord(620, 1020, -5, 2.0, ch=CR)
    o = [(230+r.uniform(-16, 16), y) for y in range(1090, 250, -70)]+[(x, 236+r.uniform(-14, 14)) for x in range(270, 860, 70)]+[(862+r.uniform(-16, 16), y) for y in range(260, 1110, 70)]+[(x, 1106+r.uniform(-14, 14)) for x in range(820, 240, -70)]
    P = lissage(o, 5); trou_ = 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in P)+'Z'
    f = lambda d, c: f'<path d="M-20 -20H1100V1400H-20Z{trou_}" fill="{c}" fill-rule="evenodd" transform="translate(540 670) scale({d}) translate(-540 -670)"/>'
    s += f(1.0, JF)+f(1.09, '#5c3a12')+f(1.22, INK)
    for i in range(46):
        x, y = r.uniform(0, 1080), r.uniform(0, 1360)
        if not (120 < x < 960 and 120 < y < 1220): s += el(x, y, r.uniform(7, 20), r.uniform(5, 13), '#3f3438')
    for x0, x1 in ((410, 300), (690, 790)): s += tr(f'M{x0} 330Q{(x0+x1)/2-20} 800 {x1} 1400', SAB, 13)
    for i in range(15): x, y, a = r.uniform(420, 720), r.uniform(420, 1130), r.uniform(9, 30); s += p(poly(lissage([(x+a*C(w)*r.uniform(.8, 1.2), y+a*S(w)*r.uniform(.8, 1.2)) for w in np.linspace(0, 6.28, 7)[:-1]], 5)), INK if i % 3 else '#5c3a12')
    return s


CHEMIN = [(1130, 250), (820, 300), (420, 330), (240, 470), (420, 610), (760, 650), (900, 800), (640, 960), (330, 1040), (250, 1190), (420, 1420)]
def b4():
    """Vu du ciel : un pays jaune, vide, et une ligne de fourmis noires. Lui, le dernier, à l'écart."""
    s = fond(JA); r = random.Random(12)
    for c, d in ((JO, 0), ('#ffc94f', 60)): s += p(poly(lissage([(-60, 120+d), (300, 60+d), (620, 180+d), (1140, 60+d), (1140, 210+d), (700, 270+d), (280, 170+d), (-60, 260+d)], 8)), c)
    s += p(poly(lissage([(-60, 700), (120, 640), (200, 760), (150, 940), (-60, 1000)], 8)), JO)+p(poly(lissage([(1140, 960), (960, 1010), (880, 1160), (980, 1300), (1140, 1330)], 8)), JO)
    C_ = np.array(lissage([(1500, 230, 1)]+CHEMIN+[(420, 1700, 1)], 40))[40:-90]; w = np.interp(np.linspace(0, 1, len(C_)), [0, 1], [26, 92])
    A = np.gradient(C_, axis=0); n = np.c_[-A[:, 1], A[:, 0]]/np.hypot(*A.T)[:, None]; s += p(poly(list(C_+n*w[:, None]/2)+list((C_-n*w[:, None]/2)[::-1])), CR)
    for _ in range(26):
        x, y = r.uniform(20, 1060), r.uniform(120, 1330)
        if np.min(np.hypot(C_[:, 0]-x, C_[:, 1]-y)) > 90: k = .5+y/1500; s += p(poly([(x, y), (x-70*k, y+34*k), (x-52*k, y+44*k), (x+10*k, y+9*k)]), JF)+el(x, y-16*k, 21*k, 25*k, BF)
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(C_, axis=0).T))]; at = lambda u: (np.interp(u, d, C_[:, 0]), np.interp(u, d, C_[:, 1])); L = d[-1]; q = []
    for i in range(9): q.append((L*.43+i*58, i))
    q.append((L*.43+9*58+190, 99))
    for u, i in q:
        x, y = at(u); k = .075+.052*y/1360; f = homme(pas=1.1*i, t=i); c = homme(pas=1.1*i, t=i, vide=INK)
        s += pose_(x, y, k, f if i == 99 else c+g('translate(0 -716)', chapeau()), c, -1.3, .55, JF, -1)
    x, y = at(L*.43-74); s += g(f'translate({x:.0f} {y-50:.0f}) rotate(8) scale(.15)', cercueil())+carre(at(L*.13)[0]-34, at(L*.13)[1]-66, 74, 26, INK)
    return s


def assis_(mav, mar, v=None):
    """Meursault assis, de profil vers la gauche. Origine : le siège sous le bassin."""
    jb = ''.join(membre([(x, -34), (-150+x, -36+d), (-168+x*1.5, 130)], (42, 36, 26), INK)+p(poly(lissage([(-140+x*1.5, 164, 1), (-140+x*1.5, 128), (-172+x*1.5, 122), (-232+x*1.5, 150), (-236+x*1.5, 164, 1)], 5)), INK) for x, d in ((16, 4), (-10, 0)))
    return jb+clip('M-400 -900H400V-10H-400Z', g('translate(0 322)', homme(t=0, mav=mav, mar=mar, tete=-3)))


def a6():
    """La fumée de sa cigarette dessine sa mère. Il regarde ailleurs."""
    s = fond(BN); r = random.Random(21)
    for _ in range(60): a = r.choice((2.5, 3, 4)); s += el(r.uniform(0, 1080), r.uniform(0, 950), a, a, MER)
    V = lissage([(800, 1052, 1), (690, 985), (570, 940), (520, 860), (430, 820), (250, 800), (150, 700), (140, 560), (210, 460), (330, 410), (380, 372), (372, 330), (330, 318), (300, 280), (318, 262), (296, 226, 1), (330, 190), (338, 130), (400, 78), (490, 70), (560, 112), (590, 96), (650, 110), (668, 170), (630, 214), (590, 214), (580, 270), (548, 330), (560, 380), (660, 420), (760, 520), (790, 660), (740, 780), (640, 850), (670, 925), (806, 1046, 1)], 12)
    V = [(x+7*S(y/38), y+6*S(x/45)) for x, y in V]; s += p(poly(V), '#3a6ba8')
    for a in ('M330 480Q450 540 420 640T300 740', 'M560 440Q660 520 610 640T470 760', 'M420 130Q500 110 540 170T500 270', 'M610 140Q640 150 628 182', 'M250 560Q330 600 300 680', 'M700 560Q730 660 660 740', 'M600 830Q560 880 640 930'): s += tr(a, MER, 9)
    s += p('M-20 1180H1100V1400H-20Z', BF)+p('M-20 1172H1100V1190H-20Z', BL)
    m = assis_((-96, -590), (-70, -420)); s += g('translate(850 1172) scale(.42)', carre(-90, 0, 200, 24, JF)+m+g('translate(-128 -286) rotate(180)', cigarette(0, 90))+g('translate(-96 -86) scale(.16)', bol(0)))
    return s+g('translate(0 0)', '')


def b6():
    """Il est assis au bord d'une tasse grande comme une piscine."""
    s = fond(BL)+el(870, 230, 0, 0, JA)
    s += fumee(250, 470, 1, 430, MER, 3.2, .9)+fumee(520, 430, 2.2, 400, MER, 3.0, .9)
    s += p('M20 640C40 1080 230 1330 540 1330S1040 1080 1060 640Z', CR)+p('M700 1310C940 1240 1048 1010 1060 640H880C880 960 820 1190 700 1310Z', SAB)+p('M24 760Q540 1010 1056 760L1046 850Q540 1100 36 850Z', JA)
    s += el(540, 640, 520, 176, CR)+el(540, 648, 478, 150, '#b98238')
    sp = [(540+(18+430*u**.9)*C(6.6*u*math.pi*.62+.6), 652+(8+126*u**.9)*S(6.6*u*math.pi*.62+.6)) for u in np.linspace(0, 1, 90)]
    s += ruban(sp, 8, 46, '#f0d6a4')+ruban([(540+(30+300*u)*C(4.2*u*math.pi*.6+3.6), 652+(10+92*u)*S(4.2*u*math.pi*.6+3.6)) for u in np.linspace(0, 1, 70)], 6, 30, '#dcae66')
    m = assis_((-116, -520), (40, -346)); s += g('translate(842 536) scale(.62)', el(-150, 176, 90, 18, '#8f6224')+m+g('translate(-146 -214) rotate(180)', cigarette(0, 100)))+fumee(686, 398, 0, 330, CR, 1.4)
    return s


def a29():
    """Il pleut des larmes sur tout le pays. Sauf sur lui."""
    s = fond(BF)+carre(-20, 1040, 1120, 400, BN); r = random.Random(9)
    s += p('M470 -20H610L800 1190H280Z', JA)+el(540, 1190, 262, 62, JA)
    for i in range(150):
        x, y = r.uniform(0, 1080), r.uniform(-20, 1330); a = r.uniform(7, 15); b = 70+190*max(0, y)/1190+a+10
        if abs(x-540) > b and not (y > 1120 and abs(x-540) < 300): s += goutte(x, y, a, MER if i % 3 else BL)
    for x, y, a in ((90, 1130, 80), (200, 1260, 110), (900, 1150, 90), (980, 1290, 110), (520, 1320, 90)): s += el(x, y, a, a*.2, 'none', BL, 6)
    m = homme(t=0, tete=-4); return s+pose_(540, 1196, .36, m, homme(t=0, vide=INK), .0, .20, JF)


def b29():
    """Le paysage est un œil, le soleil percé sa pupille. La larme, c'est lui."""
    s = fond(BL); oe = lissage([(36, 520, 1), (190, 350), (400, 236), (600, 226), (820, 320), (1044, 500, 1), (860, 650), (640, 724), (420, 716), (200, 640)], 14)
    s += clip(poly(oe), p('M-20 -20H1100V1400H-20Z', CR)+el(540, 460, 262, 262, JA)+g('translate(540 460) scale(.262)', '')+el(540, 460, 262, 262, 'none', JF, 10)+g('translate(630 514) scale(.9)', trou(0, 60))+p('M-20 -20H1100V330Q540 90 -20 480Z', BF, op=.22))
    s += p(poly(lissage([(20, 530, 1), (186, 336), (396, 216), (604, 204), (830, 300), (1062, 508, 1), (822, 338), (600, 250), (404, 258), (200, 372)], 12)), INK)+tr('M150 640Q400 768 640 754T930 640', BF, 11)
    for i, x in enumerate((130, 270, 430, 600, 770, 920)):
        y = np.interp(x, [130, 270, 430, 600, 770, 920], [400, 284, 212, 206, 268, 380]); a = (x-540)*.075; s += g(f'translate({x} {y+14:.0f}) rotate({a:.1f})', p(poly(lissage([(-15, 0, 1), (-24, -60), (-13, -130), (0, -178-20*(i % 2), 1), (13, -130), (24, -60), (15, 0, 1)], 6)), INK))
    s += goutte(560, 1120, 172, CR)+goutte(560, 1120, 172, 'none')
    m = homme(t=0, tete=5); return s+pose_(562, 1236, .36, m, homme(t=0, vide=INK), .5, .10, SAB)


if __name__ == '__main__':
    sys.path.insert(0, 'livres/04-dostoievski-crime-et-chatiment/recomposition')
    from matiere import imprimee
    from PIL import ImageDraw, ImageFont
    E_ = [('3 A', a3), ('3 B', b3), ('4 A', a4), ('4 B', b4), ('6 A', a6), ('6 B', b6), ('29 A', a29), ('29 B', b29)]
    w, h = 540, 680; im = Image.new('RGB', (4*(w+14)+14, 2*(h+46)+14), '#f6f0e4'); d = ImageDraw.Draw(im); F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26)
    for k, (n, f) in enumerate(E_):
        a = Image.fromarray(imprimee(image(f()), 0).astype('uint8')).resize((w, h), Image.LANCZOS); x, y = 14+k%4*(w+14), 8+k//4*(h+46); im.paste(a, (x, y+34)); d.text((x+2, y), n, fill=INK, font=F)
    im.save('out/camus-pistes-3-4-6-29.jpg', quality=91)
