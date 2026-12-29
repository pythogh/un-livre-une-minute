"""Livre 3 · 3 → 6 (la Seine, le trois-mâts, le salut, le sillage) et 12 → 14 (les linges).
PYTHONPATH=outils python3 livres/03-maupassant-le-horla/affiche/lot1.py [instants…]   sans argument : rendu complet"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pilotes import *
from pilotes import S, R, _f
CIEL = '#a98aee'


# ------------------------------------------------------------ 3 : on est sorti par la fenêtre, la Seine, Rouen
# ------------------------------------------------------------ le trois-mâts : un seul dessin
from demeure import *
from demeure import _f


def carree(x, y, l0, l1, h, v):
    """Une voile carrée gonflée par le vent, vers la gauche."""
    a = 26+10*v; d = f'M{x-l0} {y}Q{x} {y+8} {x+l0} {y}C{x+l0-a} {y+h*.4:.0f} {x+l1-a} {y+h*.8:.0f} {x+l1} {y+h}Q{x-a} {y+h-34-8*v:.0f} {x-l1} {y+h}C{x-l1-a} {y+h*.8:.0f} {x-l0-a} {y+h*.35:.0f} {x-l0} {y}Z'
    return p(d, PAP)+clip(d, p(f'M{x+l0*.42-a} {y-10}C{x+l0*.2-a} {y+h*.4:.0f} {x+l1*.3-a} {y+h*.8:.0f} {x+l1*.5} {y+h+10}H{x+l1+60}V{y-10}Z', LIL)+tr(f'M{x-l1*.45-a*.6:.0f} {y}V{y+h}M{x+l1*.05-a*.6:.0f} {y}V{y+h}', '#dccff0', 5))+tr(f'M{x-l0-16} {y}H{x+l0+16}', INK, 11)
def navire(t):
    """L'origine : la flottaison, au milieu. Cap à gauche. Environ 1500 de long, 1330 de haut."""
    v = S(1.6*t); s = tr('M-600 -170L-900 -290', INK, 18)
    for x, h in ((-330, 1180), (50, 1300), (400, 1060)): s += tr(f'M{x} -150V{-h}', INK, 15)
    s += ''.join(tr(q, VF, 5) for q in ('M-330 -1170L-890 -290', 'M50 -1290L-330 -900', 'M400 -1050L50 -860', 'M400 -1050L610 -180', 'M-330 -1000L-140 -170', 'M50 -1100L250 -170'))
    for q, w in (('M-372 -1010L-872 -304Q-640 -400 -420 -420Z', 0), ('M-420 -700L-760 -262Q-590 -330 -452 -300Z', 1)): s += p(q, LIL if w else PAP)
    s += p(f'M412 -640L640 -720Q{690+8*v:.0f} -480 {664+6*v:.0f} -250L412 -230Z', PAP)+p(f'M540 -690L640 -720Q{690+8*v:.0f} -480 {664+6*v:.0f} -250L560 -240Q600 -480 540 -690Z', LIL)+tr('M412 -230L690 -252M412 -636L656 -728', INK, 11)
    for x, L in ((400, ((-990, 92, 118, 150), (-815, 128, 156, 160))), (50, ((-1230, 84, 116, 170), (-1035, 126, 162, 215), (-795, 172, 196, 250), (-520, 202, 214, 270))), (-330, ((-1110, 78, 108, 150), (-935, 118, 150, 200), (-710, 160, 180, 225), (-460, 186, 196, 215)))):
        for y, a, b, h in L: s += carree(x, y, a, b, h, S(1.6*t+y*.004+x*.01))
    s += p('M-660 -196C-600 -180 -560 -172 -480 -168L560 -172Q640 -178 672 -204C668 -110 640 -40 590 12H-500C-570 -20 -620 -100 -660 -196Z', PAP)+p('M-560 -34C-300 -8 300 -8 622 -40L590 12H-500Q-540 -8 -560 -34Z', V)+p('M-640 -160C-400 -136 300 -138 668 -168V-152C300 -120 -400 -120 -632 -142Z', VF)
    s += ''.join(el(x, -92, 11, 11, VF) for x in range(-420, 560, 110))
    f = lambda k: 9*S(6*t-k*4)*k; H = [(690+150*k, -800+f(k)) for k in np.linspace(0, 1, 9)]              # le pavillon du Brésil
    s += tr('M664 -640L690 -806', INK, 8)+p(poly(H+[(x, y+96) for x, y in H[::-1]]), GF)+g(f'translate(765 {-752+f(.5):.1f})', p('M-56 0L0 -34L56 0L0 34Z', PAP)+el(0, 0, 17, 17, V))
    return s


# ------------------------------------------------------------ 4 → 5 : les voiles remplissent l'image, on recule, il salue par-dessus les herbes
def herbes(t, y0, n, seed, c, h0, h1, x0=-40, x1=1120):
    r = random.Random(seed); s = ''
    for i in range(n):
        x = x0+(x1-x0)*i/n+r.uniform(-14, 14); h = r.uniform(h0, h1); b = r.uniform(-30, 30)+13*S(1.5*t+x*.008+r.random()); w = r.uniform(9, 15)
        s += p(f'M{x-w:.0f} {y0}Q{x+b*.2:.0f} {y0-h*.6:.0f} {x+b:.0f} {y0-h:.0f}Q{x+b*.2+w:.0f} {y0-h*.5:.0f} {x+w:.0f} {y0}Z', c)
    return s
def canotier(): return p('M-66 0Q0 14 66 0L62 -14H-62Z', PAP)+p('M-40 -12L-37 -52Q0 -58 37 -52L40 -12Z', PAP)+p('M-40 -12L-38.500 -31Q0 -26 38.500 -31L40 -12Z', V)
def approche(t):
    """2 → 3 : l'avancée vers le journal, à cheval sur la coupe (6,46 s), puis une poussée lente jusqu'à la sortie."""
    return rampe(5.85, 7.5, t)+.22*rampe(6.6, 10.6, t)
def vers_seine(t):
    """La caméra, dans le repère du paysage : (cx, cy, z). Un seul mouvement de la chambre au trois-mâts, sans arrêt au passage de la fenêtre."""
    a = approche(t); r_ = mix(1.17, 1.36, a); X, Y = mix(540-585*1.17, 540-520*1.36, a), mix(680-800*1.17, 430-633*1.36, a)      # la chambre dans l'image, pendant qu'on s'approche du journal
    zr = 1.62*r_; x0, y0 = ((540-X)/r_-520)/1.62, ((640-Y)/r_-100)/1.62
    k = rampe(8.7, 12.1, t); e = douce(11.2, 15.5, t); zb = zoom(4.2, 6.0, e); sx, sy = 74-4*(t-11), 347
    px = mix(700, 300, e)-16*(t-12); py = mix(950, 912, e); z = zoom(zr, zb, k); q = (1/zr-1/z)/(1/zr-1/zb)              # le centre suit le zoom : la trajectoire reste droite
    return mix(x0, sx-(px-540)/zb, q), mix(y0, sy-(py-640)/zb, q), z, zb, e, sx, sy
def plan345(t):
    """3 → 5 d'un seul tenant : la Seine, le trois-mâts dont on s'approche, la rive et le salut."""
    cx, cy, z, zb, e, sx, sy = vers_seine(t); zs = zoom(.18, .62, e)
    X, Y, zs = 540+(sx-cx)*z, 640+(sy-cy)*z, zs*z/zb; ap = round(e, 2)
    s = fond(teinte(PAP, CIEL, ap))+g(f'translate(540 640) scale({z:.4f}) translate({-cx:.2f} {-cy:.2f})', paysage(1., ap)+g('scale(.32)', oiseaux(t, [(-300, 420, .9), (-160, 330, .7), (80, 400, .6)], 8, 40, GN)))
    return s+bateau(t, X, Y, zs)+salut(t)
def bateau(t, X, Y, zs, k=0.):
    """Le reflet, le navire, le remous. k : du 5 (0) au 6 (1), où il ne reste que deux traits derrière lui."""
    s = g(f'translate({X:.1f} {Y+4*zs:.1f}) scale({zs:.4f} {-zs*.30*(1-k):.4f})', p('M-660 -196H672L590 12H-500Z', PAP)+''.join(p(f'M{x-l} -180L{x-l*.6} -{h}H{x+l*.6}L{x+l} -180Z', PAP) for x, l, h in ((-330, 190, 1100), (50, 210, 1230), (400, 160, 990))), .5) if k < 1 else ''
    j = 1-k; s += ''.join(ride(X+zs*(-700+i*150+40*S(.9*t+i)), Y+zs*(60+(i*137)%330), zs*(190+(i*53)%150)*j, max(1.4*j, 7*zs*j), PAP if i % 3 else '#4aa592', .85) for i in range(12)) if k < 1 else ''
    s += g(f'translate({X:.1f} {Y:.1f}) rotate({mix(.8*S(1.1*t), S(1.3*t), k):.2f}) scale({zs:.4f})', navire(t))
    if j > .02: s += tr(f'M{X-540*zs:.0f} {Y+8*zs:.0f}q{-110*zs*j:.0f} {8*zs*j:.0f} {-230*zs*j:.0f} {40*zs*j:.0f}', PAP, max(2.5, 13*zs)*j)
    v = lambda a, b: mix(a*zs, b, k); s += tr(f'M{X+v(590, 96):.0f} {Y+v(8, 2):.0f}q{v(190, 60):.0f} {v(2, 6):.0f} {v(470, 130):.0f} {v(28, 0):.0f}', teinte(PAP, V, nuit6(t)), mix(max(2.5, 13*zs), 6, k), round(1-.2*k, 3))
    return s+(tr(f'M{X+130:.0f} {Y+18:.0f}q{50*k:.0f} {5*k:.0f} {96*k:.0f} 0', teinte(PAP, V, nuit6(t)), 6*k, .8) if k > .3 else '')
def salut(t):
    """La rive d'où il salue : il dépasse des herbes, seul le bras joue."""
    s = ''; q = mix(620, 0, douce(14.0, 15.7, t)); L = sort(15.98, 16.4, t)
    if q < 610:
        X, Y, K = 905, 1905+q, .86; e = (-10, -752); br = 3*S(2.1*t); m = (mix(98, 246, L)+7*S(5.2*t)*L, mix(-984, -1084, L)); c = pli(e, m, 215, 215, 1)
        ch = g(f'translate({mix(-2, 252, L):.1f} {mix(-990, -1112, L):.1f}) rotate({mix(-3, 24, L)+5*S(5.2*t)*L:.1f}) scale(1.12)', canotier())
        s += p(f'M-10 {1190+q:.0f}C260 {1150+q:.0f} 700 {1200+q:.0f} 1100 {1130+q:.0f}V1700H-10Z', GF)+herbes(t, 1240+q, 46, 5, GF, 60, 150)
        s += g(f'translate({X} {Y+br:.1f}) scale({-K} {K})', homme(t)+(ch if L < .02 else '')+membre([e, c, m], (45, 34, 21), INK)+petite_main(c, m)+(ch if L >= .02 else '')+tr(f'M{e[0]+30} {e[1]+26}L{c[0]+6:.0f} {c[1]+22:.0f}', VF, 6))
        s += herbes(t, 1420+q, 60, 8, GN, 150, 300)+herbes(t+.6, 1450+q, 40, 11, '#0c2b2d', 110, 220)
    return s


# ------------------------------------------------------------ 6 : le bateau s'en va, son sillage entre dans la maison
ALLEE = bez("M625 1040C655 985 570 950 525 895C475 825 550 775 540 702", 60)     # le milieu de l'allée, de la rive au seuil
def ondes(t, c):
    """Quelqu'un débarque, qu'on ne voit pas : des ronds sur l'eau, puis sur l'allée, jusqu'au seuil."""
    s = ''.join(onde(t, d, x, y, 96, c, 1.0, 7, .30) for x, y, d in ((430, 1186, 17.72), (528, 1142, 17.84), (604, 1088, 17.96)))
    l = np.r_[0, np.cumsum(np.hypot(*np.diff(ALLEE, axis=0).T))]; l = l/l[-1]
    for i, q in enumerate((.10, .31, .51, .69, .85, .985)): s += onde(t, 18.08+i*.10, float(np.interp(q, l, ALLEE[:, 0])), float(np.interp(q, l, ALLEE[:, 1])), mix(92, 50, q), c, 1.15, mix(7, 5, q), .30)
    return s
def nuit6(t): return rampe(17.7, 19.3, t)
CYP6 = (960, 692, 430), (1036, 704, 350)                   # les deux cyprès de droite : ceux du 5, posés sur la pelouse
def bateau6(t): return mix(330, 60, _f(16.4, 20.6, t))
BERGE = 'M-300 -900H1400V1050C980 1010 780 1010 520 1040S-40 1020 -300 1062Z'
def crete(k): return mix(449.4, 1110, k**1.15)             # la crête d'herbe qui découvre la façade, puis l'allée
def plan67(t, k=None):
    """6 → 9, un seul mouvement : le Horla entre, le vert monte jusqu'à sa fenêtre, tout s'éteint sauf elle ; on avance vers lui. La bougie meurt, son rond de lumière devient la lune du 9."""
    t0 = 17.06; n = nuit6(t); o = sort(18.62, 19.1, t)*(1-rampe(19.55, 20.35, t)); ve = rampe(18.8, 19.2, t)*(1-rampe(19.6, 20.3, t)); so = rampe(19.4, 20.5, t); lu = rampe(19.85, 20.35, t); mort = rampe(22.35, 22.85, t); ouv = rampe(19.95, 20.75, t)
    c = lambda a, b: teinte(a, b, n); s = R(-300, -300, 1400, 900, teinte(c(CIEL, V), '#3d2286', so))
    for x, y, l in ((140, 130, 420), (690, 220, 460), (300, 330, 300)): s += p(f'M{x-20*(t-t0)-120:.0f} {y}q{l*.2:.0f} -46 {l*.42:.0f} -20q{l*.22:.0f} -44 {l*.6:.0f} 20z', c(LIL, VF))
    hr = 1 if k is None else max(.001, rampe(.62, 1, k))    # les roseaux de la berge poussent quand elle se découvre
    ciel = s; s = '' if k is not None else s
    s += p('M-300 640C-100 540 160 600 420 560C700 520 900 580 1400 530V900H-300Z', c(GF, '#1c1038'))
    f1, om, cl = c('#1f6d63', '#164a49'), c('#175a53', '#0d3032'), c('#2f8577', '#1d5a55')
    s += lisiere(-60, 1160, 632, 46, c('#27806f', '#170d30'), 5)
    for x, y, h, T_ in ((-6, 700, 300, 0), (196, 694, 250, 1), (60, 692, 400, 0), (128, 704, 330, 0), (884, 694, 236, 1)):
        s += (tilleul if T_ else cypres)(x-(330*(1-k) if k is not None and x < 200 else 0), y, h, f1, om, cl, 8*S(1.4*t+x))
    PR = 'M-300 720C0 676 300 690 540 690S1000 676 1400 712V1200H-300Z'
    s += p(PR, c(GF, GN))+clip(PR, p('M-300 772C100 728 420 742 700 734S1100 730 1400 752V806C1080 782 820 800 560 806S60 806 -300 852Z', c('#3ba18f', '#184d4b'))+p('M-300 930C60 880 380 892 660 884S1120 876 1400 900V966C1100 944 860 964 600 970S80 968 -300 1016Z', c('#3ba18f', '#184d4b'))
        +p('M250 712L880 712L1010 742C860 760 560 752 420 744Z', c('#23786b', '#0d3032'), op=.55))
    AL = 'M500 702H580C600 780 540 830 590 900C640 960 720 990 690 1040H560C590 980 500 940 460 890C410 820 500 770 500 702Z'; xa = lambda y: float(np.interp(y, ALLEE[::-1, 1], ALLEE[::-1, 0]))
    s += gazon(t, -20, 1100, 748, 1026, 96, c('#1f6d63', '#2a7a70'), c(PAP, LIL), 1.0, 4, lambda x, y: abs(x-xa(y)) < 58+.16*(y-700))
    s += p('M-300 1062C-40 1020 260 1070 520 1040S980 1010 1400 1050V1700H-300Z', c(G, VF))
    EA = 'M-300 1062C-40 1020 260 1070 520 1040S980 1010 1400 1050V1700H-300Z'      # la berge et la façade s'y reflètent
    s += clip(EA, p('M-300 1062C-40 1020 260 1070 520 1040S980 1010 1400 1050V1082C980 1046 760 1084 520 1078S-40 1062 -300 1104Z', c('#58b5a1', '#33186e'))+''.join(p(f'M{x-w} 1030L{x-w*.8:.0f} {1040+h}Q{x+6*S(1.2*t+x):.0f} {1040+h+34} {x+w*.8:.0f} {1040+h}L{x+w} 1030Z', c('#62bfab', '#3a1c7c'), op=.8) for x, w, h in ((60, 40, 170), (128, 34, 120), (960, 44, 190), (1036, 36, 140)))
        +p(f'M392 1030H724L708 1150Q{552+8*S(1.1*t):.0f} 1176 410 1150Z', c('#a8dccd', '#5a30b0'), op=.38)+eau(t, -60, 1140, 1078, 1366, 46, c(PAP, '#8d56ef'), c('#4aa592', '#2d1560'), 1.0, 7))
    s += tr('M-300 1062C-40 1020 260 1070 520 1040S980 1010 1400 1050', c(PAP, V), 7)
    al = p(AL, c(LIL, VF))+clip(AL, tr('M505 702C505 770 415 820 465 890C505 940 595 980 565 1040', c('#a98aee', '#33186e'), 20)+''.join(el(xa(y)+d, y, 5+.012*(y-700)*2, 2.6+.008*(y-700), c('#a98aee', '#5a30b0')) for y, d in ((742, 8), (786, -10), (826, 16), (868, -6), (906, 22), (948, -14), (986, 10), (1016, -18))))
    s += al if k is None else clip(BERGE+f'M-300 -900H1400V{crete(k):.1f}H-300Z', al)
    s += roseaux(t, -12, 1066, 15, 120*hr, c('#1f6d63', '#0a2224'), c(VF, V), 2, 14)+roseaux(t, 900, 1052, 15, 104*hr, c('#1f6d63', '#0a2224'), c(VF, V), 8, 14)
    s += ondes(t, teinte('#ffffff', G, rampe(17.7, 18.5, t)))
    if k is not None: return ciel, s+devenir(t, k)
    x = bateau6(t); s += tr(f'M{x+96:.0f} 1206q60 6 130 0M{x+130:.0f} 1222q50 5 96 0', c(PAP, V), 6, .8)
    s += g(f'translate({x:.1f} 1204) rotate({S(1.3*t):.2f}) scale(.2)', navire(t))
    s += ''.join(cypres(x, y, h, f1, om, cl, 8*S(1.4*t+x)) for x, y, h in CYP6)
    if so: s += R(-300, -300, 1400, 1700, NUIT, round(.35*so, 3))
    def vitres(x, y):                                      # sa présence : une fenêtre après l'autre, du bas vers sa chambre
        d = 19.12+(abs(x)/900 if y > -100 else .34-abs(x)/900 if y > -200 else 9); d = 19.52 if x == 0 and y == -140 else d
        return rampe(d, d+.2, t)*(1-(0 if x == 0 else rampe(d+.3, d+.75, t)))
    s += g('translate(540 700) scale(1.08)', maison(t, o, ve, nuit=n, soir=so, lueur=lu*(1-mort), vue=lu, mort=mort, vitres=vitres, ouvre=ouv, dedans=chambre(t) if lu else '')+(papillons(t) if lu else ''))
    Zs, Tx, Ty, A, Bx, By = camera67(t); s = g(f'translate({Tx:.3f} {Ty:.3f}) scale({Zs:.5f})', s)
    if t <= TM: return s
    # on entre par la fenêtre : la façade, percée, grandit autour de la lune et sort du cadre ; derrière, la chambre du 9 au clair de lune
    from pilotes import plan9
    trou = f'M-3000 -3000H6000V6000H-3000ZM{Bx:.2f} {By:.2f}V{By+720*A:.2f}H{Bx+440*A:.2f}V{By:.2f}Z'; cl = rampe(TM, TM+.42, t); x, y = LUNE(t); o = f'<clipPath id="fen"><path clip-rule="evenodd" d="{trou}"/></clipPath>'
    noir = clip(f'M{Bx:.2f} {By:.2f}H{Bx+440*A:.2f}V{By+720*A:.2f}H{Bx:.2f}Z', p('M-10 -10H1090V1400H-10Z'+rond(x, y, 95), VN, op=round(1-cl, 3)).replace('<path ', '<path fill-rule="evenodd" ')+el(x, y, 96, 96, PAP, op=round(1-cl, 3))) if cl < 1 else ''
    dev = g(f'translate({Bx:.3f} {By:.3f}) scale({A:.5f})', voilages(t))+g(f'translate({Tx:.3f} {Ty:.3f}) scale({Zs:.5f})', g('translate(540 700) scale(1.08)', baie_ouverte(1., '#7359c2')+balcon()))
    return plan9(t)+noir+o+f'<g clip-path="url(#fen)">{s}</g>'+dev
# ------------------------------------------------------------ 5 → 6 : on recule ; Rouen devient la maison, ses clochers les cheminées, les deux cyprès et le trois-mâts restent
D56, F56 = 16.42, 18.10
TOIT5 = [(20, 250), (20, 240), (26, 234), (32, 240), (32, 244), (40, 244), (40, 236), (46, 230), (52, 236), (52, 242), (58, 242), (58, 236), (64, 236), (64, 224), (67, 212), (70, 224), (70, 240), (76, 240), (76, 228), (84, 228), (84, 204), (87.5, 176), (91, 204), (91, 230), (97, 230), (97, 240), (103, 240), (103, 222), (106, 210), (109, 222), (109, 236), (118, 236), (118, 228), (126, 228), (126, 238), (140, 238), (140, 250)]
#   ses points d'arrivée, dans la maison : la pente, une cheminée, le faîte, l'autre cheminée, l'autre pente
TOIT6 = [(-262, -232), (-240, -270), (-217, -309), (-190, -355), (-168, -392), (-154, -392), (-154, -466), (-129, -466), (-104, -466), (-104, -392)]+[(x, -392) for x in (-95, -90, -78, -72, -62, -52, -46, -30, -24, 0, 6, 16, 26, 34, 60, 80)]+[(124, -392), (124, -478), (151, -478), (178, -478), (178, -392), (190, -392), (215, -363), (250, -323), (290, -277), (338, -222), (262, -232)]
def vers_maison(k): return mix(1.12, 1, k), mix(366, 449.4, k)       # l'échelle, et la hauteur du bas du toit
def silhouette(t, k):
    """Rouen (k = 0) → le toit de la maison (k = 1), dans le repère du 6."""
    cx, cy, z = vers_seine(t)[:3]; e, b = vers_maison(0); Q = []
    for (u, v), (x, y) in zip(TOIT5, TOIT6):
        X, Y = 540+(u+35-cx)*z, 640+(v+6-cy)*z; X, Y = 587+(X-587)/e, 449.4+(Y-b)/e
        Q.append((mix(X, 540+1.08*x, k), mix(Y, 700+1.08*y, k)))
    return Q
def devenir(t, k):
    """La maison du 6, dont le toit est encore un peu Rouen."""
    n = nuit6(t); m = maison(t, nuit=n); c = couleurs(n); f1, cl, om = c('#1f6d63', '#164a49', '#133f40'), c('#378c7e', '#21625c', '#1c5553'), c('#175a53', '#0d3032', '#0d3032'); A, B = cypres(-262, 14, 300, f1, om, cl), cypres(292, 12, 250, f1, om, cl); assert A in m and B in m
    m = m.replace(A, '').replace(B, ''); q = 1-(1-k)**1.7; Q = silhouette(t, q); d = poly(Q); u = 3*k
    gros = poly([(x+(u if x > 587 else -u), y-(u if y < 440 else 0)) for x, y in Q])
    ville = p(poly([(x, y+30*rampe(.75, .9, k)*(y < 262)) for x, y in Q]), VF) if k < .9 else ''      # l'ardoise paraît d'abord, puis la pierre des cheminées
    voile = ''.join(clip(z_, p(d, VF, op=round(1-rampe(a, b, k), 3))) for z_, a, b in (('M-2000 276H3000V449.4H-2000Z', .30, .80), ('M-2000 -900H3000V276H-2000Z', .78, .995)) if k < b)
    G_ = lambda q: g('translate(540 700) scale(1.08)', q)
    return ville+(clip(gros+'M-2000 449.4H3000V2000H-2000Z', G_(m)) if k < .9 else G_(m))+voile+G_(g(f'translate({-250*(1-k):.1f} 0)', A)+B)
def plan56(t):
    k = rampe(D56, F56, t); cx, cy, z, zb, e, sx, sy = vers_seine(t); C5 = lambda q, dy=0.: g(f'translate(540 {640+dy:.2f}) scale({z:.4f}) translate({-cx:.2f} {-cy:.2f})', q)
    ciel, terre = plan67(t, k); eh, bh = vers_maison(k); H = lambda q: g(f'translate(587 {bh:.2f}) scale({eh:.5f}) translate(-587 -449.4)', q)
    # au loin : les collines du 5 s'enfoncent derrière la pelouse
    s = ciel+C5(p('M-400 226C-260 176 -150 214 -40 222C60 196 160 178 400 220V800H-400Z', LIL), 760*k)+C5(p('M-400 262C-200 238 0 252 120 246C220 242 300 236 400 244V800H-400Z', GF), 480*k)
    s += H(terre)
    # la rive : une crête d'herbe découvre la façade, puis l'allée, jusqu'à la berge
    D = 1000*k; K = crete(k)
    if K < 1080: s += H(clip(BERGE, p(f'M-400 {K:.1f}H200C420 {K:.1f} 700 {K:.1f} 900 {K+46*math.sin(math.pi*k):.1f}H1500V1300H-400Z', GF)))
    # la Seine du 5, sa rive et lui : tout descend ensemble
    q = paysage(1., 1.); q = q[q.index('<path d="M66 256C20 262'):]
    for x, y, h in ((150, 306, 104), (168, 300, 80)): a = cypres(x, y, h, '#1f6d63', '#185a53', '#2f8577'); assert a in q; q = q.replace(a, '')
    a = tilleul(206, 308, 66, '#1f6d63', '#185a53', '#2f8577'); q, n_ = re.subn(re.sub(r'cl\d+', lambda _: r'cl\d+', re.escape(a)), '', q); assert n_ == 1; q = q.replace('#62bfab', teinte('#62bfab', G, rampe(.08, .34, k)))
    if D < 1000: s += C5(p('M-400 424C-220 398 -20 408 140 394C260 384 330 376 400 376V900H-400Z', GF)+q, D)
    ga = 366+202*rampe(0, .32, k)+D; au = f'translate({587-587/eh:.3f} {449.4-bh/eh:.3f}) scale({1/eh:.6f})'      # la berge du fond, d'un seul trait, jamais plus bas que celle de la maison
    if 0 < k and D < 1000: s += H(clip(BERGE, g(au, p(f'M-400 {365+D:.1f}H508C520 {365+D:.1f} 545 {mix(365+D, ga, .8):.1f} 556 {ga:.1f}C400 {ga-6*k:.1f} 100 {ga:.1f} -400 {ga:.1f}Z', GF))))
    if k < .8: s += g(f'translate({520*k:.1f} {60*k:.1f})', C5(a))      # l'arbre rond sort à droite
    # les deux cyprès : les mêmes, plus loin
    nu = lambda a, b: teinte(a, b, nuit6(t))
    for (x, y, h), (x6, y6, h6) in zip(((150, 306, 104), (168, 300, 80)), CYP6):
        X, Y = 540+(x-cx)*z, 640+(y-cy)*z; s += cypres(mix(X, x6, k), mix(Y, y6, k), zoom(h*z, h6, k), nu('#1f6d63', '#164a49'), nu(teinte('#185a53', '#175a53', k), '#0d3032'), nu('#2f8577', '#1d5a55'), 8*S(1.4*t+x6)*k)
    # le trois-mâts reste, plus loin
    zs = zoom(.18, .62, e); X, Y = 540+(sx-cx)*z, 640+(sy-cy)*z; w = zoom(zs*z/zb, .2, k); X, Y = mix(X, bateau6(t), k), mix(Y, 1204, k)
    s += bateau(t, X, Y, w, k); return s+g(f'translate(0 {D:.1f})', salut(t))
def papillons(t):
    """Deux papillons de nuit, venus du jardin vers la lampe."""
    s = ''; k = sort(19.9, 21.0, t)
    for i, (x, y, a, e) in enumerate(((34, -221, -20, .55), (46, -192, 14, .45))): b = .45+.55*abs(S(19*t+i)); s += g(f'translate({mix(330+40*i, x, k)+3*S(2.3*t+i):.2f} {mix(-300+90*i, y, k)+3*S(3.1*t+2*i):.2f}) rotate({a+12*S(2*t+i):.1f}) scale({e*b:.3f} {e})', p('M0 0C-1 -4 -6 -5 -6.500 -2C-6 1 -2 2 0 .600C2 2 6 1 6.500 -2C6 -5 1 -4 0 0Z', LIL)+tr('M0 -1.600V2.400', VF, .9))
    return s
T1, TM = 18.95, 22.87                                      # le départ de la caméra ; l'instant où le rond de lumière est la lune du 9
_u = np.linspace(T1, TM, 400); _v = np.array([rampe(T1, T1+.6, x)*(1-.80*rampe(20.9, 22.3, x)) for x in _u]); _r = _v[-1]/(_v.sum()*(TM-T1)/400); _v = np.cumsum(_v)/_v.sum()
_w = np.linspace(TM, 23.85, 200); _e = np.array([rampe(TM, TM+.4, x) for x in _w])
def camera67(t):
    """Un zoom à vitesse égale autour d'un point fixe de l'image : du plan large du 6 à sa fenêtre ; à la fin, le rond de lumière est la lune du 9, au pixel près."""
    z = mix(1.0, 1.06, _f(F56, T1, t)**1.5); X6, Y6 = 540-1.08*22, 700-1.08*212      # le coin de sa fenêtre
    A, Bx, By = z*.108, 540-z*1.08*22, 700-z*1.08*212
    if t > T1:
        A1 = 96/LR; lx, ly = LUNE(TM); B1x, B1y = lx-A1*LX, ly-A1*LY7
        px, py = (B1x-Bx)/(A-A1), (B1y-By)/(A-A1); fx, fy = A*px+Bx, A*py+By; A = zoom(A, A1, float(np.interp(t, _u, _v))); Bx, By = fx-A*px, fy-A*py
    if t > TM:                                             # la lune est au loin : elle ne grandit plus, tout le reste s'écarte autour d'elle
        r0 = _r*math.log(96/LR/(1.06*.108)); reste = 1.22-r0*(23.85-TM); q = r0*(t-TM)+reste*float(np.interp(t, _w, np.cumsum(_e)/_e.sum())); k = math.exp(q); lx, ly = LUNE(TM); A *= k; Bx, By = lx-k*(lx-Bx), ly-k*(ly-By)
    Zs = A/.108; return Zs, Bx-Zs*X6, By-Zs*Y6, A, Bx, By


# ------------------------------------------------------------ 12 → 14 : trois linges
def pot(): return 'M-104 0C-122 -10 -126 -40 -124 -90L-112 -330C-110 -372 -74 -386 -70 -420V-452H70V-420C74 -386 110 -372 112 -330L124 -90C126 -40 122 -10 104 0Z'
def bouteille(): return 'M-88 0C-98 -8 -100 -20 -100 -40V-330C-100 -400 -38 -420 -36 -480V-630H36V-480C38 -420 100 -400 100 -330V-40C100 -20 98 -8 88 0Z'
def lingee(profil, tie, t, d, seed, jour, dedans='', so=0.):
    """Un linge tombe sur l'objet, se pose, puis un cordon se noue. profil : [(demi-largeur, hauteur)] du nœud vers la table."""
    k = _f(d-.42, d, t)**2
    if t < d-.42: return ''
    h = -amorti(t-d, .10, 6, 17) if t > d else 0; Y0 = tie-110; A = -1350; r = random.Random(seed)
    def f(x, y): a = mix(.22, 1, k)+h; return (x*mix(1.5, 1, k)*(1-h*.6), mix(A, Y0, k)+(y-Y0)*a+(1-k)*34*S(x/60+seed))
    dr = [(tw, y) for tw, y in profil]; tu = [(-16, tie), (-58, tie-64, 1), (-24, tie-52), (-10, tie-108, 1), (14, tie-56), (52, tie-92, 1), (46, tie-30), (18, tie)]
    bas = [(x, 6+13*S(x/23+seed)) for x in np.linspace(dr[-1][0], -dr[-1][0], 22)]
    C = [(-w, y) for w, y in dr[::-1]]+tu+[(w, y) for w, y in dr]+bas
    D = poly(lissage([(*f(q[0], q[1]), *q[2:]) for q in C], 5)); c = teinte(PAP, '#d6c4f4', so)
    s = p(D, c)+(tr(D, V, 5, round(so, 2)) if so else '')
    pl = ''
    for i, u in enumerate((-.72, -.4, -.1, .24, .55, .82)):
        pts = [f(w*u*mix(.8, 1, (y-tie)/(0-tie)), y) for w, y in dr]; pl += p(poly(lissage([(x, y) for x, y in pts]+[(x+mix(4, 19, j/len(pts))*(1 if i % 2 else -1), y) for j, (x, y) in enumerate(pts)][::-1], 5)), teinte(LIL, '#b397ea', so))
    x0, y0 = f(0, 0); s += clip(D, pl+g('', dedans))
    n = rampe(d+.08, d+.3, t)
    if n: s += tr(f'M{-24*n:.1f} {tie-3}Q0 {tie+9} {24*n:.1f} {tie-3}M{-24*n:.1f} {tie+9}Q0 {tie+21} {24*n:.1f} {tie+9}', V, 10)+tr(f'M12 {tie+10}Q{30+4*S(2*t+seed):.0f} {tie+40*n:.0f} {24+7*S(2*t+seed):.0f} {tie+84*n:.0f}', V, 7)
    return s
GOB = 'M-104 0C-132 -8 -146 -70 -142 -146C-139 -206 -124 -262 -118 -312L118 -312C124 -262 139 -206 142 -146C146 -70 132 -8 104 0Z'
def gobelet(u, t, a=4.):
    """Le verre assorti à la carafe : même verre, mêmes traits, même eau."""
    s = p(GOB, G, op=.13); w = 7*S(9*t)*a/4
    s += clip(GOB, p(f'M-300 {u-w:.1f}Q0 {u+4:.1f} 300 {u+w:.1f}V20H-300Z', G)+clip(f'M-300 {u+5:.1f}H300V20H-300Z', p('M34 -330C96 -180 70 -50 -44 0H300V-330Z', GF, op=.55))+g(f'rotate({w*.4:.2f} 0 {u})', el(0, u, 122, 12, teinte(G, PAP, .55))))
    return s+tr(GOB, VF, 9)+el(0, -312, 118, 15, 'none', VF, 8)+tr('M-112 -196C-116 -140 -112 -84 -92 -46', PAP, 13)+tr('M108 -120C106 -84 96 -58 82 -40', PAP, 7, .7)+p('M-103 -4C-56 -22 56 -22 103 -4C56 10 -56 10 -103 -4Z', VF, op=.55)
def table(t, E):
    """Le mur et la table de 10, 11 et 12 ; E : 0 le matin, 1 le soir du 12. La clarté de la fenêtre s'éteint, rien ne bouge."""
    c = lambda a, b: teinte(a, b, E); s = R(-300, -300, 1400, 1000, c(LIL, V))+papier(-270, 1400, -300, 1000, 'CC', 155, 1.29).replace('CC', c('#bda4ef', '#8f5bec')); x = 180+10*(t-27)
    if E < 1: s += g('', clip('M-300 -300H1400V1000H-300Z', p(poly([(x, -900), (x+620, -900), (x+840, 1010), (x+240, 1010)]), PAP)+p(poly([(x+290, -900), (x+322, -900), (x+556, 1010), (x+522, 1010)]), LIL)+p(poly([(x+88, 330), (x+756, 290), (x+760, 324), (x+92, 364)]), LIL)), round(1-E, 3))
    return s+R(-300, 1000, 1400, 1700, c(VF, teinte(INK, VF, .6)))+R(-300, 1000, 1400, 1014, V)
def plan12a14(t, devant=False):
    E = rampe(31.0, 31.6, t)                               # le raccord : le soir tombe, la carafe se remplit, le lait et le vin arrivent ; le pot emporte le verre
    t0 = 31.5; nuit = rampe(34.45, 34.95, t)*(1-rampe(35.75, 36.55, t)); m = rampe(35.75, 36.7, t); so = douce(36.9, 38.05, t)
    mu = teinte(teinte(V, VN, nuit), LIL, m*(1-nuit)); pa = teinte(teinte('#8f5bec', '#2d1a57', nuit), '#bda4ef', m*(1-nuit)); s = R(-300, -300, 1400, 1000, mu)+papier(-270, 1400, -300, 1000, 'CC', 155, 1.29).replace('CC', pa)
    # un seul astre : la lune entre à gauche, vient au milieu, et grandit sur place jusqu'à devenir le soleil ; son bord haut ne bouge plus
    a = sort(34.45, 36.3, t); ray = zoom(92, 470, douce(35.55, 38.05, t)); ev = rampe(34.4, 36.3, t); ob = -1100*(1-ev)          # les ombres tournent avec lui, puis viennent vers nous, en éventail
    cj = 1-(1-so)*(1-.6*rampe(36.3, 36.85, t))              # le linge se teinte avant que le soleil passe derrière : blanc sur blanc, il s'y perdrait
    s += R(-300, 1000, 1400, 1700, teinte(INK, VF, .6*(1-nuit)))+R(-300, 1000, 1400, 1014, teinte(VF, V, 1-nuit))
    if E < 1: s = table(t, E)
    if devant: s = R(-300, 1000, 1400, 1900, teinte(INK, VF, .6))+R(-300, 1000, 1400, 1014, V)      # sans le mur ni le soleil : 14 → 15 s'en charge
    for i, y in enumerate((1080, 1160, 1260)): s += tr(f'M-300 {y}H{340+i*120}M{470+i*110} {y+14}H1400', teinte(VN, INK, E), 5, .6)
    if E < 1: s += p('M676 1106H794L590 1212H440Z', VN, op=round(.5*(1-E), 3))+p('M690 1112H772L632 1180H542Z', G, op=round(.8*(1-E), 3))+p('M277 1106H467L222 1230H-28Z', VN, op=round(.5*(1-E), 3))+el(475, 1128, 46, 9, GF, op=round(1-E, 3))
    xpot = 562+900*(1-sort(31.08, 31.86, t))
    if xpot > 784: s += g('translate(736 1110) scale(.54)', gobelet(-262, t, .8))
    v = 1-_f(34.0, 34.4, t); vide = '#b9a3dc'
    if nuit: s += R(-300, -300, 1400, 1700, VN, round(.42*nuit, 3))
    if t > 34.45 and not devant: s += clip('M-300 -300H1400V1000H-300Z', el(round(mix(-160, 540, a), 2), round(170+ray+130*(1-a)**2, 2), round(ray, 2), round(ray, 2), PAP))
    fd, s = s, ''                                          # les linges passent devant l'astre : la nuit les teinte à part
    for x, D, k, prof, tie, d, liq, col, sd in ((215, CAR, .47, [(28, -306), (50, -276), (102, -232), (160, -150), (170, -70), (180, 0)], -318, 32.62, -560, G, 1), (562, pot(), 1., [(34, -452), (92, -410), (124, -330), (132, -180), (136, -80), (146, 0)], -474, 33.3, -350, '#fffaf0', 5), (868, bouteille(), 1., [(28, -575), (48, -500), (60, -430), (110, -350), (116, -180), (130, 0)], -590, 33.98, -400, VF, 9)):
        if D is CAR: e = rampe(31.05, 31.65, t); x, k, liq = mix(372, x, e), mix(.54, k, e), mix(-6, liq, rampe(31.12, 31.8, t))
        else: x = xpot if x == 562 else 868+900*(1-sort(31.16, 31.94, t))
        ow = mix(170, {215: 168, 562: 138}.get(round(x), 124), ev); oe = (x-540)*.42*ev; s += p(f'M{x-ow:.1f} 1090L{x+ow:.1f} 1090L{x+ow*(1+.16*ev)+ob*.32+oe:.1f} 1230L{x-ow*(1+.16*ev)+ob*.32+oe:.1f} 1230Z', '#0d0a11', op=round(.5*(1-.4*so)*E, 3))
        nu = ''
        if t < d:                                          # l'objet, plein, avant le linge
            nu = p(D, PAP, op=.22)+clip(D, R(-400, liq+3*S(4*t+x), 400, 20, col)+R(40, liq+3*S(4*t+x), 400, 20, INK, .16)+el(0, liq+3*S(4*t+x), 330, 9, teinte(col, PAP, .5)))+tr(D, INK, 9)+tr({CAR: 'M-292 -345C-300 -260 -288 -170 -250 -112', }.get(D, 'M-84 -300V-80'), PAP, 12)
            if D is CAR and E < 1: nu = g('', carafe(liq, t, 1), round(1-E, 3))+g('', nu, round(E, 3))
            nu = g(f'scale({k:.4f})', nu)
            if t > d-.42: q = _f(d-.42, d, t)**2; Y0 = tie-110; yh = mix(-1350, Y0, q)+(6-Y0)*mix(.22, 1, q)-50*(1-q); nu = clip(f'M-500 {yh:.1f}H500V400H-500Z', nu)      # le linge le couvre en descendant : rien ne dépasse au moment où il se pose
        de = ''
        if so > 0:                                         # à contre-jour, le linge laisse voir le verre vide
            q = _f(.25+sd*.03, .7+sd*.03, so); de = g(f'scale({k})', p(D, '#efe6fb', op=round(.8*q, 2))+tr(D, VF, 9/k, round(q, 2))+clip(D, tr(f'M-400 {liq}H400', VF, 6/k, round(q*.8, 2)).replace('stroke-linecap="round"', 'stroke-dasharray="18 20"')+R(-400, -9/k, 400, 10, col if col != '#fffaf0' else PAP, round(q, 2))))
        s += g(f'translate({x:.2f} 1110)', nu+lingee(prof, tie, t, d, sd, m, de, cj))
    s = fd+(re.sub(r'#[0-9a-f]{6}\b', lambda c: teinte(c[0], VN, .42*nuit), s) if nuit else s)
    z = mix(1.0, 1.06, _f(t0, 38.94, t)); return g(f'translate(540 760) scale({z:.4f}) translate(-540 -760)', s)


def dessin(t):
    if 10.4 <= t <= D56: return plan345(t)
    if D56 < t < F56: return plan56(t)
    if F56 <= t < 23.85: return plan67(t)
    if 30.99 <= t < 38.94: return plan12a14(t)
    from pilotes import dessin as d; return d(t)


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    if A: rendre(dessin, OUT, 0, 0, instants=A)
    else:
        for a, b in ((0, 20.1), (23.26, 27.26), (31.0, 38.94), (62.18, 65.28)): rendre(dessin, OUT, a, b)
