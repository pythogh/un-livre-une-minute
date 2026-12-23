"""Livre 10 · quatre planches fixes pour juger la direction : 9, 21, 24, 27.
PYTHONPATH=outils python3 livres/10-suskind-le-parfum/affiche/pilotes.py"""
from commun import *


# ------------------------------------------------------------ 9 · Paris vu par le nez
def p09(t=0):
    B2, B3 = '#2e1013', '#40191b'
    s = fond(RN)+p('M250 -10H880L700 420L560 560L430 430Z', RB)+p('M250 -10H640L430 430Z', RM)
    # fond de ruelle : pignons serrés, puis l'arche
    s += p('M330 700V420L392 340L450 410V360L520 300L590 372V330H612V392L668 440L740 372V700Z', B3)+rect(505, 420, 26, 40, NO)+rect(610, 470, 22, 36, NO)+rect(420, 480, 22, 36, NO)
    s += p('M300 560H800V960H300ZM430 960V760Q430 640 552 640Q674 640 674 760V960Z', B2).replace('<path ', '<path fill-rule="evenodd" ')+p('M430 960V760Q430 640 552 640Q674 640 674 760V960Z', RM)
    s += p('M430 900L470 846L500 860L540 800L580 846L620 820L674 880V960H430Z', RN)
    s += tr('M430 760Q430 640 552 640Q674 640 674 760', B3, 14)+''.join(tr(f'M{552+122*C(a):.0f} {760+120*S(a):.0f}L{552+152*C(a):.0f} {760+150*S(a):.0f}', NO, 4) for a in (-PI*k/8 for k in range(1, 8)))
    # murs en fuite
    s += p('M-10 -10H270L300 120L352 330V880L-10 1230Z', NO)+p('M1090 -10H850L812 150L742 350V880L1090 1210Z', NO)
    s += p('M270 -10L352 330V880L318 912V318L230 -10Z', B2)+p('M850 -10L742 350V880L772 908V340L890 -10Z', B2)
    # colombages, volets, enseigne, porte : un ton au-dessus du noir
    for a, b in ((70, 330), (330, 455), (640, 640), (900, 800)): s += tr(f'M-10 {a}L318 {b}', B2, 12)
    for d in ('M60 110L70 940', 'M190 200L196 960', 'M60 110L190 372', 'M190 372L70 640'): s += tr(d, B2, 10)
    s += p('M96 470L160 486V620L96 616Z', RB)+tr('M128 478V618M96 542L160 552', NO, 6)+p('M232 520L282 530V622L232 620Z', RB)+tr('M257 526V622', NO, 5)
    s += p('M900 420L1010 384V590L900 588Z', RB)+tr('M955 402V588M900 500L1010 486', NO, 7)+p('M806 470L846 458V570L806 572Z', RB)
    s += p('M880 1010V800Q884 726 946 716Q1010 720 1014 800V1120Z', B3)+p('M898 1022V806Q904 744 946 738Q990 742 996 806V1100Z', NN)
    s += tr('M748 560H640', B2, 9)+tr('M716 560V592M660 560V592', B2, 5)+g('translate(688 628) rotate(-4)', p('M-56 -36H56V40H-56Z', B3)+p('M-36 4C-20 -16 12 -16 26 2L42 -10V18L26 6C12 22 -20 22 -36 4Z', RD))
    # pavés
    s += p('M-10 1230L352 880L430 900H674L742 880L1090 1210V1400H-10Z', B2)
    r = random.Random(4)
    for j in range(9):
        y = 930+j*j*5.6+j*10; l, d = 352-(y-880)*1.05, 742+(y-880)*1.05; n = 7
        for i in range(n):
            x = mix(l, d, (i+.5*(j % 2)+.15)/n); w = (d-l)/n
            if r.random() < .8: s += tr(f'M{x:.0f} {y:.0f}q{w*.3:.0f} {-6-j:.0f} {w*.66:.0f} 0', NO if r.random() < .6 else B3, 4+j*.4)
    # les odeurs : des ruisseaux rejoignent une seule rivière, qui file sous l'arche
    P1, P2, P3 = (RD, RM, RS, RD, RM), (RS, RL, RD, RS), (RM, RD, RB, RM)
    s += ruban('M540 330C500 270 610 230 580 150C560 90 620 60 610 -60', 46, t, 4, 1.4, P1, 5, debut=.2, fin=.5)
    M = 'M-90 1420C200 1330 420 1300 580 1180C740 1060 520 1010 540 920C552 860 590 850 566 770'; mp = bez(M, 90)
    def vers(i, d): (X, Y), (u, v) = mp[i], (mp[i+3]-mp[i])/math.hypot(*(mp[i+3]-mp[i])); return f'{d} {X-70*u:.0f} {Y-70*v:.0f} {X+20*u:.0f} {Y+20*v:.0f}'
    s += ruban(vers(70, 'M128 560C150 820'), 50, t, 5, 1.7, P1, 3, prof=(1, .6), fin=.5)
    s += ruban(vers(76, 'M955 480C880 760'), 46, t, 4, 1.7, P2, 8, prof=(1, .5), fin=.5)
    s += ruban(vers(52, 'M948 930C900 1120'), 58, t, 5, 1.2, P3, 12, prof=(1, .7), fin=.5)
    s += ruban(vers(36, 'M-80 1010C160 900'), 80, t, 6, 1.5, P2, 21, prof=(1.3, .7), fin=.5)
    s += ruban(M, 170, t, 9, 2.3, (CF, CA, CV, CA, CF, CA, CV, CA, RS), 2, debut=.9, fin=.5, prof=(1.25, .2))
    return s


# ------------------------------------------------------------ 21 · vingt-cinq fenêtres
def p21(t=0):
    s = fond(RD)+p('M-10 -10H1100V520L-10 130Z', RM)
    r = random.Random(9)
    s += p('M-10 760C140 640 250 610 400 470C520 380 640 390 730 470C860 590 960 600 1100 690V1400H-10Z', RB)
    tours = p('M508 470V250H596V470Z', RB)+p('M500 252L552 176L604 252Z', NO)+p('M534 330V296Q552 272 570 296V330Z', RD)+tr('M552 178V142M540 154H564', NO, 5)+rect(500, 246, 104, 10, NO)
    couches = [(11, 420, 740, 520, '#54262a', '#2a0f12', (90, 140)), (12, 300, 860, 610, '#48201f', NO, (110, 160)), (23, 170, 960, 715, '#3b181a', NO, (120, 170)), (14, 60, 1090, 830, '#301214', NN, (130, 190)), (35, -40, 1120, 960, '#260d10', NN, (140, 200)), (36, -40, 1120, 1110, '#1e0a0c', NN, (140, 200))]
    s += tours; lay = []
    for sd, x0, x1, y, c, toit, h in couches:
        d, F, R = maisons(sd, x0, x1, y, c, toit, None, h, 1, (84, 132), trait=RM if y < 700 else RB if y < 900 else RN); s += d; lay.append((F, R))
    for x, y, h in ((250, 700, 150), (276, 712, 110), (846, 640, 150), (985, 830, 170)): s += p(f'M{x} {y}C{x-22} {y-h*.3:.0f} {x-15} {y-h*.8:.0f} {x} {y-h}C{x+15} {y-h*.8:.0f} {x+22} {y-h*.3:.0f} {x} {y}Z', NN)
    vis = [(x, y) for i, (F, _) in enumerate(lay) for x, y in F if 40 < x < 1040 and y < 905 and not any(a-6 < x+12 and x-12 < c+6 and b-4 < y+20 and y-20 < d for _, R in lay[i+1:] for a, b, c, d in R)]
    r.shuffle(vis); F = []
    for q in vis:
        if all(math.hypot(q[0]-a, q[1]-b) > 62 for a, b in F): F.append(q)
        if len(F) == 25: break
    p21.n = len(F); F.sort(key=lambda q: q[0]); off = [q for i, q in enumerate(F) if i % 5 in (1, 3)]
    for x, y in F:
        s += rect(x-11, y-18, 22, 36, NN if (x, y) in off else PA)+(tr(f'M{x:.0f} {y-18:.0f}V{y+18:.0f}M{x-11:.0f} {y:.0f}H{x+11:.0f}', RD if (x, y) not in off else RB, 3))+rect(x-22, y-19, 9, 38, NO)+rect(x+13, y-19, 9, 38, NO)
    # le toit du premier plan et sa lucarne
    s += p('M-10 1160L420 1010L1100 1120V1400H-10Z', NN)
    for j in range(5):
        for i in range(17): x = -20+i*68+(j % 2)*34; y = 1150+j*58+abs(x-420)*(.10 if x > 420 else .30); s += tr(f'M{x:.0f} {y:.0f}q34 22 68 0', RN, 5)
    L = (770, 1140)
    s += p('M640 1300V1040L770 930L900 1040V1300Z', NO)+p('M612 1052L770 916L928 1052L908 1070L770 950L632 1070Z', RB)+p('M690 1230V1060Q770 996 850 1060V1230Z', RS)+p('M690 1230V1060Q712 1040 740 1028L700 1230Z', RL)
    M = f'M{min(off)[0]:.0f} {min(off)[1]:.0f}C{min(off)[0]+60:.0f} {min(off)[1]-150:.0f} 250 620 400 640C560 660 560 800 700 830C850 860 830 960 780 1010C750 1045 770 1070 770 1118'; mp = bez(M, 90)
    for x, y in sorted(set(off)-{min(off)}, key=lambda q: q[1]):                             # chaque odeur monte, puis rejoint la rivière en aval
        i = int(np.argmin(np.hypot(mp[:, 0]-x, mp[:, 1]-y))); X, Y = mp[min(78, i+18)]; u, v = mp[min(80, i+21)]-mp[min(78, i+18)]; h = min(90, 24+.25*math.hypot(X-x, Y-y))
        s += ruban(f'M{x:.0f} {y:.0f}C{x:.0f} {y-h:.0f} {X-3*u-.1*(X-x):.0f} {Y-3*v-h*.35:.0f} {X:.0f} {Y:.0f}', 28, t, 4, 1.3, (CA, CV, CF, RS), int(x), debut=.15, fin=.6)
    s += ruban(M, 78, t, 8, 3.2, (CF, CA, CV, CA, CF, CA, RS, CV), 4, fin=.3, prof=(.35, 1), n=140)
    s += flacon(770, 1228, .62)+tr('M682 1230H858', RB, 16)
    return s+mets(836, 1212, .5, el(0, 0, 24, 24, NO)+el(-7, -7, 6, 6, RS)+rect(20, -12, 34, 24, NO))


def flacon(x, y, k, plein=.55):
    """Petit flacon de verre à épaules rondes, bouchon à tête ronde. Base en (x, y), 250 de haut."""
    v = 'M-62 0Q-76 -4 -76 -20V-112C-76 -146 -26 -150 -24 -176V-196H24V-176C26 -150 76 -146 76 -112V-20Q76 -4 62 0Z'; n = -10-130*plein
    return mets(x, y, k, p(v, CN)+clip(v, p(f'M-90 10V{n:.0f}Q0 {n-10:.0f} 90 {n:.0f}V10Z', RS)+p('M-60 -14V-108Q-54 -128 -40 -134V-14Z', PA, op=.85))+tr(v, NO, 7)+tr('M-33 -200H33', NO, 13))


# ------------------------------------------------------------ 24 · une goutte de son parfum
def rang(sd, n, y, k, c, lum=None, x0=0, x1=1080, reg=0, tons=None):
    r = random.Random(sd); s = ''; pas = (x1-x0)/n
    for i in range(n): s += mets(x0+(i+.5)*pas+r.uniform(-.14, .14)*pas, y+r.uniform(-12, 12)*k*2, k*r.uniform(.94, 1.08), tete(r.choice((0, 1, 0, 1, 2, 3, 4, 2)), c if not tons else r.choice(tons), lum, reg+r.uniform(-.3, .3)))
    return s


def p24(t=0):
    O = 'M178 1210V360Q178 118 540 118Q902 118 902 360V1210Z'
    v = fond(RL)+p('M-10 -10H700L-10 760Z', PA)
    v += p('M-10 640C160 520 330 560 470 500C640 440 860 500 1100 430V900H-10Z', RS)
    d, _, _ = maisons(6, 120, 980, 700, RD, RB, RM, (150, 250), .75, (92, 140), RL); v += d
    v += p('M690 706V640H846V706Z', NO)+tr('M706 706V760M830 706V760M766 640V560', NO, 10)+tr('M766 566L722 640M766 566L812 640', NO, 6)      # l'échafaud, au loin
    v += rang(3, 15, 770, .34, RM)+rang(4, 12, 826, .44, RB)+rang(5, 9, 905, .60, RN, RS)+rang(6, 7, 1010, .82, NO, RD)+rect(-10, 1040, 1100, 200, NO)
    s = fond(NO)
    for j in range(11):                                                      # capiton
        for i in range(9): x, y = -30+i*142+(j % 2)*71, 20+j*122; s += tr(f'M{x} {y}Q{x+30} {y+68} {x+71} {y+122}M{x} {y}Q{x-30} {y+68} {x-71} {y+122}', RN, 5)+el(x, y, 8, 8, RB)
    s += p('M138 1240V350Q138 76 540 76Q942 76 942 350V1240Z', RB)+p('M156 1240V354Q156 96 540 96Q924 96 924 354V1240Z', NN)+clip(O, v)
    s += clip(O, p('M170 100H330C300 240 330 380 250 520C226 562 206 580 170 590Z', RN)+tr('M214 130C236 280 250 400 196 540M264 120C262 280 280 390 222 530', NO, 7)+tr('M170 590Q236 580 262 500', RM, 8)+p('M178 590C226 700 232 900 214 1210H170Z', RN)+tr('M196 640C214 800 210 960 200 1200', NO, 6)+rect(884, 100, 30, 1120, RN))     # rideau noué, tranche de la portière
    s += p('M-10 1206H1090V1400H-10Z', NN)+tr('M150 1212H930', RB, 10)
    s += mets(540, 1330, 2.0, grenouille(RS, 4, goutte=True))
    s += clip('M178 0H884V1210H178Z', ruban('M640 712C700 620 740 800 800 742C860 690 850 600 960 590', 60, t, 6, 1.5, (CA, CV, CF, CA, RS, CV), 5, fin=.8, prof=(.4, 1.3)))
    return s+p('M-10 1262H1090V1400H-10Z', NN)


# ------------------------------------------------------------ 27 · c'est son parfum qu'on aime. Pas lui.
def p27(t=0):
    s = fond(RL)+p('M-10 -10H1100V330H-10Z', RS)+p('M-10 -10H420L1100 250V330H-10Z', '#ecbfae')
    d, _, _ = maisons(17, -40, 1130, 400, RD, RB, RM, (130, 230), .7, (96, 150), RL); s += d
    s += p('M-10 396H1100V420H-10Z', RM)+p('M-10 416H1100V1400H-10Z', RL)+p('M-10 416H1100V560L420 1400H-10V900L300 416Z', PA)
    for k in range(-6, 14): s += tr(f'M{540+(k-4)*46} 420L{540+(k-4)*260} 1400', '#e9c4b5', 4)
    # la foule, tournée vers la droite, suit le ruban
    for j, (y, k, x0) in enumerate(((470, .30, 250), (520, .38, 290), (584, .47, 330), (664, .58, 372), (762, .71, 410), (882, .86, 448), (1030, 1.04, 484), (1210, 1.26, 520), (1420, 1.5, 560))):
        n = max(3, round((1130-x0)/(k*182))); c = (RM, '#74393a', RB, '#48201f', RN, '#2a1013', NO, NO, NN)[j]
        s += rang(40+j, n, y+40*k, k, c, RS if j > 2 else None, x0, 1150, .75)
    s += ruban('M-90 640C120 420 230 250 420 330C620 420 700 210 860 190C980 170 1060 110 1190 -30', 190, t, 9, 2.0, (CF, CA, CV, CA, CF, CA, RS, CA, CV), 6)
    # lui, de l'autre côté : seul, son ombre pour toute compagnie
    s += p(forme([(196, 1096), (262, 1096), (330, 1190), (352, 1290), (300, 1400, 1), (120, 1400, 1), (130, 1290), (170, 1180)]), RS)
    return s+mets(228, 1104, 1.12, grenouille(RD, 5))


PLANS = {9: p09, 21: p21, 24: p24, 27: p27}
if __name__ == '__main__':
    import sys
    Path('out/parfum-pilotes').mkdir(parents=True, exist_ok=True)
    for n in [int(a) for a in sys.argv[1:]] or PLANS:
        Image.fromarray(image(PLANS[n](), MOTIFS)).save(f'out/parfum-pilotes/p{n:02}.png')
    print('fenêtres', getattr(p21, 'n', '-'))
