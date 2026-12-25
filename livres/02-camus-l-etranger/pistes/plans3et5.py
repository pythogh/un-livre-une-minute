"""Livre 2 · planches 3 et 5 : deux pistes chacune, en images fixes (25 décembre). Rien n'est en ligne. Le plan 4 ne change pas.
3A : la ligne qui se met en marche. 3B : le télégramme à contre-jour. 5A : le cercle, vu du ciel. 5B : la morgue.
PYTHONPATH=livres/02-camus-l-etranger/affiche:livres/02-camus-l-etranger/pistes:outils python3 livres/02-camus-l-etranger/pistes/plans3et5.py"""
from ouverture2 import *
import lot15 as L15, lot3 as L3, lot7 as L7
from lot1 import chapeau
SORTIE = 'out/pistes-3-et-5'
def texte(x, y, s, taille, c, police='Liberation Serif', gras=False, esp=0, anc='start'): return f'<text x="{x}" y="{y}" font-family="{police}" font-size="{taille}"{" font-weight=\"bold\"" if gras else ""} letter-spacing="{esp}" text-anchor="{anc}" fill="{c}">{s}</text>'
def debout(x, y, k, sens, i, c=INK, chap=True, biais=-1.3, lon=.55, om=JF, **kw):
    """Une silhouette et son ombre au sol."""
    f = homme(t=i*.7, vide=c, **kw)+(g('translate(0 -716)', chapeau()) if chap else '')
    return g(f'translate({x:.1f} {y:.1f}) scale({k:.4f})', ombre(g(f'scale({sens} 1)', homme(t=i*.7, vide=om, **kw)), biais, lon, om)+g(f'scale({sens} 1)', f))
def marcheur(x, y, k, sens, i, bleu=False, biais=-1.3, lon=.55, om=JF):
    c = L3.FILE.corps(9.3+.17*i); f = homme(t=0, allure=c, vide=None if bleu else INK)+('' if bleu else g('translate(0 -716)', chapeau()))
    return g(f'translate({x:.1f} {y:.1f}) scale({k:.4f})', ombre(g(f'scale({sens} 1)', homme(t=0, allure=c, vide=om)), biais, lon, om)+g(f'scale({sens} 1)', f))


# ---------------------------------------------------------------- 3A : la première phrase, et la ligne suivante est le cortège
def cortege(t):
    v = L15.grand(min(t, L15.A45)); a, b = L3.sur(L15.u_c(t)); return L15.gens(t, L15.Plat(), g(f'translate({a:.2f} {b-L15.HAUT_:.2f}) translate({-v.o[0]:.2f} {-v.o[1]:.2f})', L15.boite(t, v)))
def phrase(op=1): return g('translate(0 0)', texte(196, 330, 'Aujourd’hui,', 92, INK)+texte(196, 440, 'maman est morte.', 92, INK), op)
def page():
    """Le livre ouvert, posé sur le sable, vu du ciel."""
    s = fond(JA)+grains(-60, 1140, -20, 1400, 70, 21, JO); R = 'rotate(-2.5 540 680)'
    s += g(R, p('M-300 120H1010L1130 1420H-300Z', JF, op=.9))
    s += g(R, ''.join(p(f'M-300 {54-6*i}H{1000-7*i}V{1236-6*i}H-300Z', c) for i, c in enumerate(('#154a86', '#154a86', SA, CR_, SA, CR_, SA)))+p('M-300 14H960V1200H-300Z', CR))
    s += g(R, p('M-300 14H92V1200H-300Z', '#efe3c2')+p('M92 14Q136 600 92 1200H70Q100 600 70 14Z', '#cdbb8e')+p('M92 14Q176 600 92 1200Q136 600 92 14Z', '#e6d8b2'))
    r = random.Random(3)
    for i in range(22): s += g(R, carre(-60, 100+48*i, 112-(0 if r.random() < .8 else 60), 7, '#b9a983'))
    return s+g(R, texte(560, 170, 'I', 54, INK, anc='middle'))
def piste3A(n):
    t = 9.3
    if n == 1: return page()+phrase()+cortege(t)
    # la page se retire vers les côtés : son blanc devient la route
    return L3.pays(t, 2.3)+cortege(t)


# ---------------------------------------------------------------- 3B : le télégramme à contre-jour
def dans_le_papier():
    """Ce qu'on devine à travers : le soleil, les collines, la route, le cortège, la tombe."""
    a, b, c, d = '#ffe9b0', '#f3d592', '#e2bd6a', '#b98f3f'
    s = carre(190, 130, 700, 790, '#fff6df')+''.join(el(666, 610, 118+38*i, 118+38*i, teinte('#ffdf8a', '#fff6df', i/4)) for i in range(4, -1, -1))+el(666, 610, 104, 104, '#ffc53a')
    s += p('M150 716Q330 640 520 700T930 660V960H150Z', a)+p('M150 776Q420 716 620 770T930 740V960H150Z', b)
    s += p('M930 770Q700 770 640 800T470 850Q330 880 300 960H470Q470 900 600 868T760 812Q800 794 930 790Z', '#fffaf0')
    f = lambda x, y, i, c, ch=True: g(f'translate({x} {y}) scale(.088)', homme(allure=L3.FILE.corps(9.3+.17*i), vide=c)+(g('translate(0 -716)', p('M-74 0Q0 16 74 0L46 -14L40 -70Q0 -92 -40 -70L-46 -14Z', c)) if ch else ''))
    s += f(476, 868, 0, d, False)+f(516, 860, 3, d, False)+p('M462 830L532 820V840L462 850Z', d)
    for i in range(6): s += f(566+35*i, 852-8*i, i+1, d)
    s += f(824, 806, 2, teinte(BL, a, .15), False)+p('M306 888h74v22h-74Z', d)
    return s
def piste3B(n):
    N0, N1 = '#17110f', '#2a1c0c'; x0, y0, x1, y1 = 190, 130, 890, 920
    s = fond(N1)+''.join(p(f'M{x} -10H{x+3}V1010H{x}Z', '#22160a') for x in range(-20, 1100, 60))+halo((x0+x1)/2, 520, 420, N1, '#6b4300', 5, 46)
    s += carre(-60, 1010, 1220, 400, '#1b120a')+''.join(p(poly([(540+(i-6)*130, 1010), (540+(i-6)*130+5, 1010), (540+(i-6)*260+10, 1400), (540+(i-6)*260, 1400)]), N0) for i in range(13))
    # les volets ouverts, le cadre
    for sg in (-1, 1):
        X = lambda d: 540+sg*d; s += p(poly([(X(372), y0-36), (X(520), y0-86), (X(520), y1+92), (X(372), y1+36)]), '#0f2f5c')
        for i in range(16):
            u = i/16; ya, yb = mix(y0-10, y1+10, u), mix(y0-52, y1+58, u); s += p(poly([(X(390), ya), (X(504), yb), (X(504), yb+30), (X(390), ya+26)]), BF if i % 2 == 0 else '#123a70')
    s += carre(x0-26, y0-26, x1-x0+52, y1-y0+52, N0)+clip(f'M{x0} {y0}H{x1}V{y1}H{x0}Z', dans_le_papier())
    s += carre(x0, y0, 700, 74, BL)+texte(x0+36, y0+52, 'TÉLÉGRAMME', 40, CR_, 'Liberation Mono', True, 8)+p(f'M{x0} {y0}H{x0+4}V{y1}H{x0}Z', SA)
    s += tr(f'M540 {y0+74}V{y1}M{x0} 520H{x1}', '#f0dfb2', 4)
    s += texte(x0+44, 312, 'MÈRE DÉCÉDÉE.', 66, INK, 'Liberation Mono', True)+texte(x0+44, 398, 'ENTERREMENT', 66, INK, 'Liberation Mono', True)+texte(x0+44, 484, 'DEMAIN.', 66, INK, 'Liberation Mono', True)
    s += p(f'M{x0-44} {y1+20}H{x1+44}V{y1+48}H{x0-44}Z', '#3b270d')
    # la lumière au sol, et le texte dans la lumière, à l'envers
    s += p('M250 1010H830L1010 1400H70Z', '#c98600')+p('M262 1010H818L990 1400H90Z', JA)
    s += p('M536 1010H544L552 1400H528Z', JO)+p('M205 1130H875L886 1150H195Z', JO)
    d_ = dos(543, 1246, .46); i = d_.index('<g transform="translate(112 -330)'); s += p('M520 1240H566L640 1420H470Z', '#4a2f00')+d_[:i]+'</g>'
    # une chaise, un lit de fer : la chambre
    s += tr('M936 1236V930M1130 1210V900M936 940H1130M936 1010H1130'+''.join(f'M{x} 940V1100' for x in (975, 1014, 1053, 1092)), '#0b0807', 11)+p('M930 1100L1140 1080V1168L930 1190Z', '#3a2a18')+p('M930 1100L1140 1080V1100L930 1120Z', '#6b4b20')
    s += tr('M52 1170V960M130 1130V990M52 1060L130 1050', '#0b0807', 11)+p('M40 1072L128 1046L196 1066L104 1096Z', '#0b0807')+tr('M106 1094V1220M190 1066V1170', '#0b0807', 11)
    return s


# ---------------------------------------------------------------- 5A : vu du ciel, tous se penchent, lui s'en va
def tombes(P): return ''.join(p(f'M{x+w} {y+h}l{-46} {26}h{-w}l46 -26Z', JF)+carre(x, y, w, h, CR)+carre(x, y+h-7, w, 7, SA)+tr(f'M{x+w/2} {y+7}v{h-16}M{x+w/2-8} {y+13}h16', JF, 3) for x, y, w, h in P)
def cercueil5(X, Y, ech):
    L7.HX, L7.HI, L7.EP, L7.EL = [(x*.72, y) for x, y in L15.HX0_], [(x*.72, y) for x, y in L15.HI0_], L15.EP0_*.6, L15.EL0_*.6
    v = L7.Vue(90, 42, ech, (0, 0, 0), (0, 0), 90); v = L7.Vue(90, 42, ech, v.monde(0, 505, 80), (X, Y), 90); q = L7.caisse(v); L7.HX, L7.HI, L7.EP, L7.EL = L15.HX0_, L15.HI0_, L15.EP0_, L15.EL0_; return q
def piste5A(n):
    X, Y, RX, RY = 560, 520, 268, 172; s = fond(JA)
    s += p(poly(lissage([(-200, 40), (300, -30), (640, 90), (1300, -20), (1300, 160), (720, 220), (260, 120), (-200, 230)], 8)), JO)+p(poly(lissage([(-200, 100), (300, 30), (640, 150), (1300, 40), (1300, 190), (720, 260), (260, 160), (-200, 280)], 8)), '#ffc94f')
    s += p(poly(lissage([(-60, 860), (120, 820), (230, 930), (160, 1120), (-60, 1190)], 8)), JO)+p(poly(lissage([(1140, 900), (930, 960), (860, 1090), (960, 1230), (1140, 1260)], 8)), JO)
    s += p(poly(lissage([(X+60, Y+150, 1), (720, 830), (560, 960), (330, 1060), (190, 1200), (150, 1420, 1), (300, 1420, 1), (350, 1240), (450, 1120), (690, 1000), (850, 830), (X+210, Y+120, 1)], 10)), CR)+el(X, Y, RX+90, RY+80, CR)
    s += tombes([(60, 330, 62, 34), (66, 420, 62, 34), (40, 514, 62, 34), (84, 610, 62, 34), (980, 330, 62, 34), (1000, 430, 62, 34), (984, 530, 62, 34), (970, 690, 62, 34), (890, 770, 62, 34), (180, 720, 62, 34), (290, 800, 62, 34)])
    for x, y, k in ((90, 240, 1), (180, 250, .9), (980, 230, 1.1), (900, 210, .8), (70, 1010, 1.4), (130, 1070, 1.5), (980, 1060, 1.5), (930, 1130, 1.3), (660, 1240, 1.6), (820, 1330, 1.5), (500, 1330, 1.3)): s += p(poly([(x, y), (x-70*k, y+34*k), (x-52*k, y+44*k), (x+10*k, y+9*k)]), JF)+el(x, y-16*k, 21*k, 25*k, BF)
    P = []; r = random.Random(4); m = 18
    for i in range(m):
        a = 2*math.pi*(i+.5)/m
        if abs(a-.95) < .27: continue                              # la place vide : la sienne
        x, y = X+RX*C(a), Y+RY*S(a)+34; sens = 1 if x > X else -1; P.append((y, debout(x, y, .158*(1+.10*S(a))*r.uniform(.95, 1.04), sens, i, chap=False, penche=-13, tete=-16, lon=.50)))
    P.append((Y+48, p(poly([(X-100, Y+44), (X+90, Y+48), (X+20, Y+86), (X-170, Y+82)]), JF)+cercueil5(X, Y+28, .205)))
    s += ''.join(q for _, q in sorted(P)); x, y = 470, 1072
    return s+marcheur(x, y, .165, 1, 2, True, lon=.62)


# ---------------------------------------------------------------- 5B : la morgue, le couvercle levé, lui dans la porte
def piste5B(n):
    N0, N1, N2 = '#0b1526', '#12284a', '#0f2140'; HS = 800; s = fond(N2)
    s += carre(-60, HS, 1220, 700, N0); r = random.Random(2)
    cx = 470; F = lambda x, y: (cx+(x-cx)*(1+(y-HS)/300), y); Yr = [HS+640*(i/9)**1.7 for i in range(10)]
    for j in range(9):
        for i in range(-9, 13):
            if (i+j) % 2: s += p(poly([F(i*92, Yr[j]), F((i+1)*92, Yr[j]), F((i+1)*92, Yr[j+1]), F(i*92, Yr[j+1])]), '#10213d')
    s += carre(-60, HS-120, 1220, 120, '#0d1d38')+carre(-60, HS-126, 1220, 7, '#1d3d6b')
    # la verrière et sa colonne de lumière
    s += p('M330 -10H690L650 90H370Z', CR_)+''.join(tr(f'M{mix(330, 370, .0)+90*i} -10L{370+70*i} 90', N0, 7) for i in range(5))+tr('M350 40H672', N0, 6)
    s += p('M370 90H650L850 930H170Z', '#1d4377')+p('M410 90H610L740 930H280Z', '#2c5b98')+el(510, 940, 340, 84, '#2c5b98')+el(510, 940, 262, 62, '#4a7fc0')
    # ceux qui regardent, penchés
    s += ''.join(g(f'translate({x} {y}) scale({sg*k} {k})', g('translate(9 -4)', homme(t=i, vide='#5b8fcc', penche=pe, tete=-14))+homme(t=i, vide=NO, penche=pe, tete=-14)) for i, (x, y, k, sg, pe) in enumerate(((330, 880, .43, -1, -12), (432, 862, .41, -1, -9), (590, 862, .42, 1, -9))))
    # le cercueil sur ses tréteaux, le couvercle levé
    s += el(510, 962, 250, 22, '#0a1830')+tr('M352 962L372 868M400 962L380 868M620 962L640 868M668 962L648 868', NO, 13)
    s += p('M300 782H720L700 874H322Z', INK)+p('M300 782H720L717 796H303Z', JA)+''.join(carre(x, 826, 74, 9, JA)+carre(x+8, 816, 7, 12, JO)+carre(x+59, 816, 7, 12, JO) for x in (362, 584))
    s += p('M706 782L720 782L888 470L852 452Z', '#3b3439')+p('M706 782L852 452L840 447L694 780Z', JA)
    s += g('translate(812 964) scale(.47)', g('translate(-9 -4)', homme(t=1, vide='#5b8fcc', mav=(-90, -600), mar=(-70, -560)))+homme(t=1, vide=NO, mav=(-90, -600), mar=(-70, -560)))
    # la porte, le plein soleil, et lui
    s += p('M-20 250H212V1130L-20 1190Z', JA)+el(70, 470, 96, 96, CR_)+p('M-20 800Q100 770 212 806V1130L-20 1190Z', JO)+p('M212 236H238V1122L212 1130Z', '#1d3d6b')+p('M-20 236H238V252H-20Z', '#1d3d6b')
    s += p('M-20 1190L212 1130L640 1400H-20Z', JA)+p('M206 1236L240 1226L700 1420H470Z', '#6b4300')
    s += g('translate(214 1240) scale(.62)', homme(allure=L3.FILE.corps(9.42)))
    return s


if __name__ == '__main__':
    import sys, os; os.makedirs(SORTIE, exist_ok=True); D = {'3A': piste3A, '3B': piste3B, '5A': piste5A, '5B': piste5B}
    for q in sys.argv[1:] or D:
        for n in ((1, 2) if q == '3A' else (1,)): cv2.imwrite(f'{SORTIE}/{q}{n}.jpg', cv2.cvtColor(image(D[q](n)), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 92])
