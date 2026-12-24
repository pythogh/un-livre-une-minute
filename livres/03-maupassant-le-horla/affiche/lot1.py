"""Livre 3 · 3 → 6 (la Seine, le trois-mâts, le salut, le sillage) et 12 → 14 (les linges).
PYTHONPATH=outils python3 livres/03-maupassant-le-horla/affiche/lot1.py [instants…]   sans argument : rendu complet"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from pilotes import *
from pilotes import S, R, _f
CIEL = '#a98aee'


# ------------------------------------------------------------ 3 : on est sorti par la fenêtre, la Seine, Rouen
# ------------------------------------------------------------ le trois-mâts : un seul dessin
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
def vers_seine(t):
    """La caméra, dans le repère du paysage : (cx, cy, z). Un seul mouvement de la chambre au trois-mâts, sans arrêt au passage de la fenêtre."""
    zr = 1.62*(1+.03*rampe(5.5, 10.5, t)); k = rampe(8.7, 12.1, t); e = douce(11.2, 15.5, t); zb = zoom(4.2, 6.0, e); sx, sy = 74-4*(t-11), 347
    px = mix(700, 300, e)-16*(t-12); py = mix(950, 912, e); z = zoom(zr, zb, k); q = (1/zr-1/z)/(1/zr-1/zb)              # le centre suit le zoom : la trajectoire reste droite
    return mix(20/1.62, sx-(px-540)/zb, q), mix(540/1.62, sy-(py-640)/zb, q), z, zb, e, sx, sy
def plan345(t):
    """3 → 5 d'un seul tenant : la Seine, le trois-mâts dont on s'approche, la rive et le salut."""
    cx, cy, z, zb, e, sx, sy = vers_seine(t); zs = zoom(.18, .62, e)
    X, Y, zs = 540+(sx-cx)*z, 640+(sy-cy)*z, zs*z/zb; ap = round(e, 2)
    s = fond(teinte(PAP, CIEL, ap))+g(f'translate(540 640) scale({z:.4f}) translate({-cx:.2f} {-cy:.2f})', paysage(1., ap)+g('scale(.32)', oiseaux(t, [(-300, 420, .9), (-160, 330, .7), (80, 400, .6)], 8, 40, GN)))
    # le reflet, le navire, le remous
    s += g(f'translate({X:.1f} {Y+4*zs:.1f}) scale({zs:.4f} {-zs*.30:.4f})', p('M-660 -196H672L590 12H-500Z', PAP)+''.join(p(f'M{x-l} -180L{x-l*.6} -{h}H{x+l*.6}L{x+l} -180Z', PAP) for x, l, h in ((-330, 190, 1100), (50, 210, 1230), (400, 160, 990))), .5)
    s += ''.join(ride(X+zs*(-700+i*150+40*S(.9*t+i)), Y+zs*(60+(i*137)%330), zs*(190+(i*53)%150), max(1.4, 7*zs), PAP if i % 3 else '#4aa592', .85) for i in range(12))
    s += g(f'translate({X:.1f} {Y:.1f}) rotate({.8*S(1.1*t):.2f}) scale({zs:.4f})', navire(t))
    s += tr(f'M{X-540*zs:.0f} {Y+8*zs:.0f}q{-110*zs:.0f} {8*zs:.0f} {-230*zs:.0f} {40*zs:.0f}M{X+590*zs:.0f} {Y+8*zs:.0f}q{190*zs:.0f} {2*zs:.0f} {470*zs:.0f} {28*zs:.0f}', PAP, max(2.5, 13*zs))
    # la rive : il dépasse des herbes, seul le bras joue
    q = mix(620, 0, douce(14.0, 15.7, t)); L = sort(15.98, 16.4, t)
    if q < 610:
        X, Y, K = 905, 1905+q, .86; e = (-10, -752); br = 3*S(2.1*t); m = (mix(98, 246, L)+7*S(5.2*t)*L, mix(-984, -1084, L)); c = pli(e, m, 215, 215, 1)
        ch = g(f'translate({mix(-2, 252, L):.1f} {mix(-990, -1112, L):.1f}) rotate({mix(-3, 24, L)+5*S(5.2*t)*L:.1f}) scale(1.12)', canotier())
        s += p(f'M-10 {1190+q:.0f}C260 {1150+q:.0f} 700 {1200+q:.0f} 1100 {1130+q:.0f}V1700H-10Z', GF)+herbes(t, 1240+q, 46, 5, GF, 60, 150)
        s += g(f'translate({X} {Y+br:.1f}) scale({-K} {K})', homme(t)+(ch if L < .02 else '')+membre([e, c, m], (45, 34, 21), INK)+petite_main(c, m)+(ch if L >= .02 else '')+tr(f'M{e[0]+30} {e[1]+26}L{c[0]+6:.0f} {c[1]+22:.0f}', VF, 6))
        s += herbes(t, 1420+q, 60, 8, GN, 150, 300)+herbes(t+.6, 1450+q, 40, 11, '#0c2b2d', 110, 220)
    return s


# ------------------------------------------------------------ 6 : le bateau s'en va, son sillage entre dans la maison
LK, LY = .085, -262                                        # la lucarne : son échelle et son pied dans la maison ; dessinée en grand, on y entre au 28
TOIT, TOITC, TOITF = (VF, '#33186e'), ('#6236bd', '#43218f'), ('#3a1c7c', '#25104f')      # chaque plan du toit : jour, nuit
MUR, MURO, MURF = (PAP, '#e9def5'), ('#ddd0f3', '#b9a2ea'), ('#b79bf0', '#7f62cc')
BAIES = [(x, y, h, d) for x, d in ((-186, 19.45), (-108, 19.5), (108, 19.6), (186, 19.65)) for y, h in ((-140, 66), (-26, 72))]
def buisson(x, y, w, h, c, clair=None, ombre=None):
    d = f'M{x-w} {y+6}C{x-w} {y-h*.7:.1f} {x-w*.45:.1f} {y-h} {x} {y-h*.86:.1f}C{x+w*.5:.1f} {y-h*1.1:.1f} {x+w} {y-h*.55:.1f} {x+w} {y+6}Z'; s = p(d, c)
    if ombre: s += clip(d, p(f'M{x-w} {y+8}C{x-w*.4:.1f} {y-h*.10:.1f} {x+w*.2:.1f} {y-h*.2:.1f} {x+w*.55:.1f} {y-h*1.1:.1f}H{x+w*1.2:.1f}V{y+8}Z', ombre))
    if clair: s += ''.join(p(f'M{x+w*(a-.2):.1f} {y-h*v:.1f}q{w*.2:.1f} {-h*.2:.1f} {w*.4:.1f} 0q{-w*.2:.1f} {-h*.09:.1f} {-w*.4:.1f} 0Z', clair) for a, v in ((-.55, .42), (-.18, .66), (-.10, .32), (.30, .55)))
    return s
def lucarne(c, vitre, dedans=''):
    """La lucarne en grand : x de 160 à 1010, y de 190 à 1180. dedans : ce qu'on voit derrière la vitre."""
    vi = 'M330 1070V600C330 480 750 480 750 600V1070Z'; ar = 'V560C196 150 884 150 884 560V1180Z'
    s = p('M860 640L1150 1040L1080 1180H880Z', c('#3a1c7c', '#25104f'), op=.7)+p('M884 1180V560L1000 520V1130Z', c(*MURF))+p('M540 200C700 180 960 250 1010 520L884 566C860 330 720 250 540 252Z', c(*TOITF))
    s += p('M196 1180'+ar, c(*MUR))+clip('M196 1180'+ar, R(806, 150, 884, 1180, c(*MURO)))+p('M150 560C150 100 930 100 930 560H868C868 190 212 190 212 560Z', c(*TOITC))
    s += p('M290 1106V600C290 430 790 430 790 600V1106Z', c(*MURO))+clip(vi, p(vi, vitre)+dedans)+R(532, 480, 548, 1070, c(*MUR))+R(330, 752, 750, 768, c(*MUR))
    return s+R(256, 1098, 824, 1140, c(*MUR))+R(256, 1140, 824, 1158, c(*MURF))
def battant(o, vert=0.):
    """La porte, gonds à gauche. Elle s'ouvre vers l'intérieur : elle reste dans son cadre, et l'on voit sa tranche. o : 0 fermée, 1 ouverte, au-delà rabattue contre le mur."""
    a = min(1.54, max(0, o)*1.12); C_, S_ = math.cos(a), math.sin(a); f = lambda u, v: (-30+60*u*C_/(1+.42*u*S_), -54+(v+54)/(1+.42*u*S_))      # u : du gond au bord ; plus loin, plus petit
    q = lambda u0, v0, u1, v1: poly([f(u0, v0), f(u1, v0), f(u1, v1), f(u0, v1)]); s = p(q(0, -108, 1, 0), teinte(V, '#5f2fc0', S_*.8))
    s += ''.join(p(q(.15, a0, .85, b0), VF)+p(q(.19, a0+3, .85, b0), teinte('#8d5bec', '#6a3bcf', S_)) for a0, b0 in ((-98, -62), (-52, -10)))
    e = 6.5*S_; x, y0 = f(1, -108); _, y1 = f(1, 0); s += p(f'M{x:.2f} {y0:.2f}L{x+e:.2f} {y0+.8*S_:.2f}V{y1-.8*S_:.2f}L{x:.2f} {y1:.2f}Z', teinte(LIL, G, .35*vert)) if e > .3 else ''
    k = f(.91, -54); return s+(el(round(k[0], 2), round(k[1], 2), round(3.2*C_, 2), round(3.2*min(1, C_*4), 2), PAP) if C_ > .05 else '')
def maison(t, ouverte=0., vert=0., luc=None, nuit=0., clos=False, dedans=''):
    """« Ma demeure blanche » : trois quarts, sans contour ; l'ombre et la lumière font le volume. nuit : 0 le jour, 1 la nuit. L'origine : le seuil. clos : les volets se dessinent à part (27)."""
    c = lambda a, b: teinte(a, b, nuit); W = 236; lame = c('#a98aee', '#6b4cc0')
    s = p(f'M-{W} 4H{W}L420 10L330 30H-{W-20}Z', c(GN, '#0a2224'), op=.45)+p(f'M{W} 0V-236L316 -224V-8Z', c(*MURF))+R(-W, -236, W, 0, c(*MUR))
    s += p(f'M-{W} -236H{W}V-214H-{W}Z', c(*MURO))+p(f'M70 0L{W} -214V0Z', c(*MURO))+R(-W, -122, W, -116, c(*MURO))
    s += p('M-262 -232L-168 -392H190L262 -232Z', c(*TOIT))+p('M-262 -232L-168 -392H-96L-150 -232Z', c(*TOITC))+p('M262 -232L190 -392L338 -222Z', c(*TOITF))
    if luc: s += clip('M-140 -232L-100 -392H190L262 -232Z', ''.join(tr(f'M-262 {-240-i*7}H262', c(*TOITC), .7, .55) for i in range(22)))      # l'ardoise, visible seulement de près
    for x, w, h in ((-150, 30, 92), (128, 34, 104)): s += p(f'M{x} -360V{-360-h}H{x+w}V-360Z', c(*MUR))+p(f'M{x+w} -360V{-360-h}l12 -5V-364Z', c(*MURF))+R(x-4, -366-h, x+w+12, -358-h, c(*TOITF))
    lum = lambda d: teinte(c('#6a3fd0', '#2a1557'), G, rampe(d, d+.25, t)*(vert > 0)); vo = lambda x, y, w, h, l: '' if clos else R(x-w-l-2, y-h, x-w-2, y, lame)+R(x+w+2, y-h, x+w+l+2, y, lame)
    for x, y, h, d in BAIES: s += vo(x, y, 17, h, 12)+R(x-17, y-h, x+17, y, lum(d+.1*(y < -100)))+R(x-1.5, y-h, x+1.5, y, c(*MUR))+R(x-17, y-h*.62, x+17, y-h*.62+3, c(*MUR))
    s += vo(0, -140, 22, 72, 13)+R(-22, -212, 22, -140, lum(19.75))+R(-1.5, -212, 1.5, -140, c(*MUR))+R(-22, -184, 22, -181, c(*MUR))
    s += g(f'translate(0 {LY}) scale({LK}) translate(-540 -1180)', lucarne(c, *(luc or (lum(19.85),))))
    s += R(-38, -117, 38, 0, c(*MURO))+R(-33, -111, 33, 0, c(*MURF))+R(-30, -108, 30, 0, teinte('#120c1e', G, vert))+clip('M-30 -108H30V0H-30Z', dedans+battant(ouverte, vert))
    s += p('M-30 -108H30V-101L-24 -103Z', INK, op=.28)+p('M-46 0H46L56 14H-56Z', c(*MUR))+p('M-56 14H56V19H-56Z', c(*MURF))
    return s if clos else s+jardin(nuit)
def jardin(nuit):
    """Les cyprès et les buissons devant les murs."""
    c = lambda a, b: teinte(a, b, nuit); f1, f2, cl, om = c('#1f6d63', '#164a49'), c(GF, '#1c5553'), c('#378c7e', '#21625c'), c('#175a53', '#0d3032')
    fl = ''.join(el(x, y, 4.2, 4, c(PAP, LIL)) for x, y in ((-206, -30), (-232, -20), (-186, -14), (186, -26), (214, -14), (170, -10)))
    return buisson(-214, 6, 62, 58, f1, cl, om)+buisson(-150, 10, 44, 34, f2, cl, om)+buisson(86, 10, 26, 22, f2, cl, om)+buisson(196, 8, 54, 46, f1, cl, om)+fl+cypres(-262, 14, 300, f1, om, cl)+cypres(292, 12, 250, f1, om, cl)
ALLEE = bez("M625 1040C655 985 570 950 525 895C475 825 550 775 540 702", 60)     # le milieu de l'allée, de la rive au seuil
def ondes(t, c):
    """Quelqu'un débarque, qu'on ne voit pas : des ronds sur l'eau, puis sur l'allée, jusqu'au seuil."""
    s = ''.join(onde(t, d, x, y, 96, c, 1.0, 7, .30) for x, y, d in ((468, 1186, 17.12), (548, 1142, 17.30), (612, 1088, 17.48)))
    l = np.r_[0, np.cumsum(np.hypot(*np.diff(ALLEE, axis=0).T))]; l = l/l[-1]
    for i, q in enumerate((.10, .31, .51, .69, .85, .985)): s += onde(t, 17.68+i*.18, float(np.interp(q, l, ALLEE[:, 0])), float(np.interp(q, l, ALLEE[:, 1])), mix(92, 50, q), c, 1.15, mix(7, 5, q), .30)
    return s
def plan6(t):
    t0 = 17.06; n = rampe(17.2, 19.3, t); o = sort(18.62, 19.05, t)+amorti(t-19.0, .05, 5, 14); ve = rampe(18.9, 19.5, t)
    c = lambda a, b: teinte(a, b, n); s = R(-300, -300, 1400, 900, c(CIEL, V))
    for x, y, l in ((140, 130, 420), (690, 220, 460), (300, 330, 300)): s += p(f'M{x-20*(t-t0)-120:.0f} {y}q{l*.2:.0f} -46 {l*.42:.0f} -20q{l*.22:.0f} -44 {l*.6:.0f} 20z', c(LIL, VF))
    s += p('M-300 640C-100 540 160 600 420 560C700 520 900 580 1400 530V900H-300Z', c(GF, '#1c1038'))
    f1, om, cl = c('#1f6d63', '#164a49'), c('#175a53', '#0d3032'), c('#2f8577', '#1d5a55')
    s += lisiere(-60, 1160, 632, 46, c('#27806f', '#170d30'), 5)
    for x, y, h, T_ in ((-6, 700, 300, 0), (196, 694, 250, 1), (60, 692, 400, 0), (128, 704, 330, 0), (884, 694, 236, 1), (960, 692, 430, 0), (1036, 704, 350, 0)): s += (tilleul if T_ else cypres)(x, y, h, f1, om, cl, 8*S(1.4*t+x))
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
    s += p(AL, c(LIL, VF))+clip(AL, tr('M505 702C505 770 415 820 465 890C505 940 595 980 565 1040', c('#a98aee', '#33186e'), 20)+''.join(el(xa(y)+d, y, 5+.012*(y-700)*2, 2.6+.008*(y-700), c('#a98aee', '#5a30b0')) for y, d in ((742, 8), (786, -10), (826, 16), (868, -6), (906, 22), (948, -14), (986, 10), (1016, -18))))
    s += roseaux(t, -12, 1066, 15, 120, c('#1f6d63', '#0a2224'), c(VF, V), 2, 14)+roseaux(t, 900, 1052, 15, 104, c('#1f6d63', '#0a2224'), c(VF, V), 8, 14)
    s += ondes(t, teinte('#ffffff', G, rampe(17.2, 18.2, t)))
    k = rampe(19.12, 20.5, t); s += g(f'translate(540 700) scale(1.08)', maison(t, o+.5*rampe(19.1, 19.8, t), ve, nuit=n, dedans=piece7(t, k) if ve > .98 else ''))
    x = mix(330, 60, _f(16.4, 20.6, t)); s += tr(f'M{x+96:.0f} 1206q60 6 130 0M{x+130:.0f} 1222q50 5 96 0', c(PAP, V), 6, .8)
    s += g(f'translate({x:.1f} 1204) rotate({S(1.3*t):.2f}) scale(.2)', navire(t))
    z = mix(1.0, 1.10, _f(t0, 20.5, t))
    if k <= 0: return g(f'translate(540 700) scale({z:.4f}) translate(-540 -700)', s)
    ZF = 1/(MF7*1.08); Z = zoom(z, ZF, k); q = (1/z-1/Z)/(1/z-1/ZF); cy = mix(700-20/z, 700-56*1.08, q)
    return g(f'translate(540 680) scale({Z:.4f}) translate(-540 {-cy:.3f})', s)
MF7 = 50/1080                                              # la pièce du 7, à l'échelle de la porte
def piece7(t, k):
    """Derrière la porte : le mur de la chambre et son thermomètre, dans la lumière verte qui s'efface quand on entre."""
    from lot2 import plan78
    o = 1-rampe(.45, .97, k); return g(f'translate(0 -56) scale({MF7:.5f}) translate(-540 -680)', R(-400, -700, 1500, 2200, LIL)+plan78(t)+(R(-400, -700, 1500, 2200, G, round(o, 3)) if o else ''))


# ------------------------------------------------------------ 12 → 14 : trois linges
def pot(): return 'M-104 0C-122 -10 -126 -40 -124 -90L-112 -330C-110 -372 -74 -386 -70 -420V-452H70V-420C74 -386 110 -372 112 -330L124 -90C126 -40 122 -10 104 0Z'
def bouteille(): return 'M-88 0C-98 -8 -100 -20 -100 -40V-330C-100 -400 -38 -420 -36 -480V-630H36V-480C38 -420 100 -400 100 -330V-40C100 -20 98 -8 88 0Z'
def lingee(profil, tie, t, d, seed, jour, dedans='', so=0.):
    """Un linge tombe sur l'objet, se pose, puis un cordon se noue. profil : [(demi-largeur, hauteur)] du nœud vers la table."""
    k = _f(d-.42, d, t)**2
    if t < d-.42: return ''
    h = -amorti(t-d, .10, 6, 17) if t > d else 0; Y0 = tie-110; A = -1150; r = random.Random(seed)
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
    # la lune puis le soleil traversent le mur, derrière
    a = _f(34.5, 36.5, t); 
    if so > 0: s += clip('M-300 -300H1400V1000H-300Z', el(540, mix(1250, 640, so), 470, 470, PAP))
    ob = -1100+2200*_f(34.4, 36.6, t)
    s += R(-300, 1000, 1400, 1700, teinte(INK, VF, .6*(1-nuit)))+R(-300, 1000, 1400, 1014, teinte(VF, V, 1-nuit))
    if E < 1: s = table(t, E)
    if devant: s = R(-300, 1000, 1400, 1900, teinte(INK, VF, .6))+R(-300, 1000, 1400, 1014, V)      # sans le mur ni le soleil : 14 → 15 s'en charge
    for i, y in enumerate((1080, 1160, 1260)): s += tr(f'M-300 {y}H{340+i*120}M{470+i*110} {y+14}H1400', teinte(VN, INK, E), 5, .6)
    if E < 1: s += p('M676 1106H794L590 1212H440Z', VN, op=round(.5*(1-E), 3))+p('M690 1112H772L632 1180H542Z', G, op=round(.8*(1-E), 3))+p('M277 1106H467L222 1230H-28Z', VN, op=round(.5*(1-E), 3))+el(475, 1128, 46, 9, GF, op=round(1-E, 3))
    xpot = 562+900*(1-sort(31.08, 31.86, t))
    if xpot > 784: s += g('translate(736 1110) scale(.54)', gobelet(-262, t, .8))
    v = 1-_f(34.0, 34.4, t); vide = '#b9a3dc'
    for x, D, k, prof, tie, d, liq, col, sd in ((215, CAR, .47, [(28, -306), (50, -276), (102, -232), (160, -150), (170, -70), (180, 0)], -318, 32.62, -560, G, 1), (562, pot(), 1., [(34, -452), (92, -410), (124, -330), (132, -180), (136, -80), (146, 0)], -474, 33.3, -350, '#fffaf0', 5), (868, bouteille(), 1., [(28, -575), (48, -500), (60, -430), (110, -350), (116, -180), (130, 0)], -590, 33.98, -400, VF, 9)):
        if D is CAR: e = rampe(31.05, 31.65, t); x, k, liq = mix(372, x, e), mix(.54, k, e), mix(-6, liq, rampe(31.12, 31.8, t))
        else: x = xpot if x == 562 else 868+900*(1-sort(31.16, 31.94, t))
        s += p(f'M{x-170:.1f} 1090L{x+170:.1f} 1090L{x+170+ob*.32:.0f} 1230L{x-170+ob*.32:.0f} 1230Z', '#0d0a11', op=round(.5*(1-.4*so)*E, 3))
        nu = ''
        if t < d:                                          # l'objet, plein, avant le linge
            nu = p(D, PAP, op=.22)+clip(D, R(-400, liq+3*S(4*t+x), 400, 20, col)+R(40, liq+3*S(4*t+x), 400, 20, INK, .16)+el(0, liq+3*S(4*t+x), 330, 9, teinte(col, PAP, .5)))+tr(D, INK, 9)+tr({CAR: 'M-292 -345C-300 -260 -288 -170 -250 -112', }.get(D, 'M-84 -300V-80'), PAP, 12)
            if D is CAR and E < 1: nu = g('', carafe(liq, t, 1), round(1-E, 3))+g('', nu, round(E, 3))
            nu = g(f'scale({k:.4f})', nu)
        de = ''
        if so > 0:                                         # à contre-jour, le linge laisse voir le verre vide
            q = _f(.25+sd*.03, .7+sd*.03, so); de = g(f'scale({k})', p(D, '#efe6fb', op=round(.8*q, 2))+tr(D, VF, 9/k, round(q, 2))+clip(D, tr(f'M-400 {liq}H400', VF, 6/k, round(q*.8, 2)).replace('stroke-linecap="round"', 'stroke-dasharray="18 20"')+R(-400, -9/k, 400, 10, col if col != '#fffaf0' else PAP, round(q, 2))))
        s += g(f'translate({x:.2f} 1110)', nu+lingee(prof, tie, t, d, sd, m, de, so))
    if nuit: s += R(-300, -300, 1400, 1700, VN, round(.42*nuit, 3))
    if 34.4 < t < 36.7: s += el(mix(-160, 1240, a), 370-170*S(math.pi*a), 92, 92, PAP)
    z = mix(1.0, 1.06, _f(t0, 38.94, t)); return g(f'translate(540 760) scale({z:.4f}) translate(-540 -760)', s)


def dessin(t):
    if 10.4 <= t < 17.06: return plan345(t)
    if 17.06 <= t < 20.5: return plan6(t)
    if 30.99 <= t < 38.94: return plan12a14(t)
    from pilotes import dessin as d; return d(t)


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    if A: rendre(dessin, OUT, 0, 0, instants=A)
    else:
        for a, b in ((0, 20.1), (23.26, 27.26), (31.0, 38.94), (62.18, 65.28)): rendre(dessin, OUT, a, b)
