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
    s += ''.join(tr(f'M{X+zs*(-700+i*210+40*S(.9*t+i)):.0f} {Y+zs*(70+(i*137)%300):.0f}h{zs*(150+(i*53)%120):.0f}', PAP if i % 3 else GF, max(2, 10*zs), .8) for i in range(8))
    s += g(f'translate({X:.1f} {Y:.1f}) rotate({.8*S(1.1*t):.2f}) scale({zs:.4f})', navire(t))
    s += tr(f'M{X-540*zs:.0f} {Y+8*zs:.0f}q{-110*zs:.0f} {8*zs:.0f} {-230*zs:.0f} {40*zs:.0f}M{X+590*zs:.0f} {Y+8*zs:.0f}q{190*zs:.0f} {2*zs:.0f} {470*zs:.0f} {28*zs:.0f}', PAP, max(2.5, 13*zs))
    # la rive : il dépasse des herbes, seul le bras joue
    q = mix(620, 0, douce(14.0, 15.7, t)); L = sort(15.98, 16.4, t)
    if q < 610:
        X, Y, K = 905, 1905+q, .86; e = (-10, -752); br = 3*S(2.1*t); m = (mix(66, 150, L)+7*S(5.2*t)*L, mix(-966, -1130, L)); c = pli(e, m, 215, 215, 1)
        ch = g(f'translate({mix(6, 150, L):.1f} {mix(-992, -1160, L):.1f}) rotate({mix(-3, 24, L)+5*S(5.2*t)*L:.1f}) scale(1.12)', canotier())
        s += p(f'M-10 {1190+q:.0f}C260 {1150+q:.0f} 700 {1200+q:.0f} 1100 {1130+q:.0f}V1700H-10Z', GF)+herbes(t, 1240+q, 46, 5, GF, 60, 150)
        s += g(f'translate({X} {Y+br:.1f}) scale({-K} {K})', homme(t)+(ch if L < .02 else '')+membre([e, c, m], (45, 34, 21), INK)+el(*m, 24, 26, INK)+(ch if L >= .02 else '')+tr(f'M{e[0]+30} {e[1]+26}L{c[0]+6:.0f} {c[1]+22:.0f}', VF, 6))
        s += herbes(t, 1420+q, 60, 8, GN, 150, 300)+herbes(t+.6, 1450+q, 40, 11, '#0c2b2d', 110, 220)
    return s


# ------------------------------------------------------------ 6 : le bateau s'en va, son sillage entre dans la maison
def maison(t, ouverte=0., vert=0.):
    """La maison blanche à colombages. L'origine : le seuil. La porte mesure 132 ; sa chambre est au-dessus."""
    s = p('M-275 0V-262H275V0Z', PAP)+p('M150 0V-262H275V0Z', LIL)
    s += R(150, -470, 196, -330, PAP)+R(142, -480, 204, -462, INK)+R(-190, -450, -150, -330, PAP)+R(-197, -459, -143, -443, INK)
    s += p('M-318 -250L-226 -420H226L318 -250Z', VF)+''.join(tr(f'M{-300+i*9} {-272-i*34}H{300-i*9}', VN, 5) for i in range(5))
    for x in (-272, -196, -118, -56, 56, 118, 196, 272): s += tr(f'M{x} -4V-250', INK, 9)
    s += tr('M-275 -136H-56M56 -136H275M-275 -252H275', INK, 9)+tr('M-196 -10L-122 -128M196 -10L122 -128M-268 -128L-200 -10M268 -128L200 -10', INK, 7)
    def f(x, y, w, h, d, c0):
        k = rampe(d, d+.25, t)*(vert > 0); return R(x-w-6, y-h-6, x+w+6, y+6, INK)+R(x-w, y-h, x+w, y, teinte(c0, G, k))+tr(f'M{x} {y-h}V{y}M{x-w} {y-h*.55}H{x+w}', INK, 5)
    s += f(-157, -160, 25, 66, 19.45, V)+f(157, -160, 25, 66, 19.6, V)+f(0, -148, 30, 92, 19.75, V)+tr('M-44 -148H44M-44 -148V-176H44V-148', INK, 5)+''.join(tr(f'M{x} -148V-176', INK, 4) for x in range(-30, 40, 15))
    s += p('M-52 -330V-374L0 -412L52 -374V-330Z', PAP)+p('M-66 -366L0 -418L66 -366', 'none', INK, 9)+R(-20, -372, 20, -334, INK)+R(-16, -368, 16, -338, teinte(VN, G, rampe(19.85, 20.05, t)*(vert > 0)))
    s += R(-42, -140, 42, 0, INK)+R(-34, -132, 34, 0, teinte('#0d0a11', G, vert))
    w = 68*math.cos(ouverte*1.25); s += p(f'M-34 -132L{-34+w:.1f} {-132-12*ouverte:.1f}V{10*ouverte:.1f}L-34 0Z', V)+tr(f'M{-34+w*.2:.1f} -112V-20M{-34+w*.5:.1f} -112V-18M{-34+w*.8:.1f} -114V-16', VF, 4)+el(-34+w*.86, -62, 4.5, 4.5, PAP)
    return s+R(-54, 0, 54, 10, LIL)
ALLEE = bez("M625 1040C655 985 570 950 525 895C475 825 550 775 540 702", 60)     # le milieu de l'allée, de la rive au seuil
C_ = math.cos
def pas_mouilles(t, c):
    """Quelqu'un débarque : trois ronds sur l'eau, du bateau à la rive, puis des pas mouillés jusqu'au seuil. Personne dessus."""
    s = ''; N = 8; l = np.r_[0, np.cumsum(np.hypot(*np.diff(ALLEE, axis=0).T))]; l = l/l[-1]
    for x, y, d in ((468, 1186, 17.12), (548, 1142, 17.3), (612, 1088, 17.48)):
        for r_, e in ((1, 0), (.55, .1)):
            u = _f(d+e, d+e+1.0, t)
            if 0 < u < 1: s += el(x, y, (18+80*sort(0, 1, u))*r_, (6+24*sort(0, 1, u))*r_, 'none', c, 7*(1-u)**.7)
    for i in range(N):
        d = 17.62+i*.135; k = sort(d, d+.2, t)
        if k <= 0: continue
        q = (i+.35)/N; q = 1-(1-q)**1.25; x, y = (float(np.interp(q, l, ALLEE[:, a])) for a in (0, 1)); X, Y = (float(np.interp(min(1, q+.03), l, ALLEE[:, a])) for a in (0, 1)); g_ = mix(.56, .28, q); sg = (-1)**i
        a = math.degrees(math.atan2(Y-y, X-x)); w = math.radians(a+90); a = -90+(a+90)*.75; s += g('', empreinte(x+sg*38*g_*C_(w), y+sg*30*g_*S(w), a+sg*5, g_*mix(.7, 1, k), c, .74), round(k, 2))
    return s
def plan6(t):
    t0 = 17.06; n = rampe(17.2, 19.3, t); o = sort(18.62, 19.05, t)+amorti(t-19.0, .05, 5, 14); ve = rampe(18.9, 19.5, t)
    c = lambda a, b: teinte(a, b, n); s = R(-300, -300, 1400, 900, c(CIEL, V))
    for x, y, l in ((140, 130, 420), (690, 220, 460), (300, 330, 300)): s += p(f'M{x-20*(t-t0)-120:.0f} {y}q{l*.2:.0f} -46 {l*.42:.0f} -20q{l*.22:.0f} -44 {l*.6:.0f} 20z', c(LIL, VF))
    s += p('M-300 640C-100 540 160 600 420 560C700 520 900 580 1400 530V900H-300Z', c(GF, '#1c1038'))
    for x, y, h in ((60, 690, 400), (128, 700, 330), (0, 690, 300), (960, 690, 430), (1036, 700, 350), (900, 700, 280)):
        w = h*.11; b = 8*S(1.4*t+x); s += tr(f'M{x} {y+20}V{y-h*.2}', INK, 9)+p(f'M{x} {y-h*.06}C{x-w*1.5} {y-h*.2:.0f} {x-w+b*.6:.0f} {y-h*.8:.0f} {x+b:.0f} {y-h}C{x+w+b*.6:.0f} {y-h*.8:.0f} {x+w*1.5} {y-h*.2:.0f} {x} {y-h*.06:.0f}Z', c('#1f6d63', GN))
    s += p('M-300 720C0 676 300 690 540 690S1000 676 1400 712V1200H-300Z', c(GF, GN))
    s += p('M-300 1062C-40 1020 260 1070 520 1040S980 1010 1400 1050V1700H-300Z', c(G, VF))+tr('M-300 1062C-40 1020 260 1070 520 1040S980 1010 1400 1050', c(PAP, V), 7)
    r_ = random.Random(4)
    for i in range(34):
        x, y = r_.uniform(-20, 1100), r_.uniform(740, 1010); h = 16+(y-700)*.07; s += tr(f'M{x:.0f} {y:.0f}q{3*S(2*t+x):.0f} {-h:.0f} {-6+5*S(2*t+x):.0f} {-h*1.4:.0f}M{x+9:.0f} {y:.0f}q3 {-h*.7:.0f} {9+5*S(2*t+x):.0f} {-h:.0f}', c('#1f6d63', GF), 5)
    s += p('M500 702H580C600 780 540 830 590 900C640 960 720 990 690 1040H560C590 980 500 940 460 890C410 820 500 770 500 702Z', c(LIL, VF))
    for i in range(10): s += tr(f'M{(i*241+40*S(.8*t+i))%1120-60:.0f} {1112+i*27}h{90+i*12}', c(PAP, V), 6, .8)
    s += pas_mouilles(t, teinte('#ffffff', G, rampe(17.2, 18.2, t)))
    s += g(f'translate(540 700) scale(1.08)', maison(t, o, ve))
    x = mix(330, 60, _f(16.4, 20.6, t)); s += tr(f'M{x+96:.0f} 1206q60 6 130 0M{x+130:.0f} 1222q50 5 96 0', c(PAP, V), 6, .8)
    s += g(f'translate({x:.1f} 1204) rotate({S(1.3*t):.2f}) scale(.2)', navire(t))
    z = mix(1.0, 1.10, _f(t0, 20.1, t)); return g(f'translate(540 700) scale({z:.4f}) translate(-540 -700)', s)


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
def plan12a14(t):
    t0 = 31.5; nuit = rampe(34.45, 34.95, t)*(1-rampe(35.75, 36.55, t)); m = rampe(35.75, 36.7, t); so = douce(36.9, 38.05, t)
    mu = teinte(teinte(V, VN, nuit), LIL, m*(1-nuit)); pa = teinte(teinte('#8f5bec', '#2d1a57', nuit), '#bda4ef', m*(1-nuit)); s = R(-300, -300, 1400, 1000, mu)+papier(-270, 1400, -300, 1000, 'CC', 155, 1.29).replace('CC', pa)
    # la lune puis le soleil traversent le mur, derrière
    a = _f(34.5, 36.5, t); 
    if so > 0: s += clip('M-300 -300H1400V1000H-300Z', el(540, mix(1250, 640, so), 470, 470, PAP))
    ob = -1100+2200*_f(34.4, 36.6, t)
    s += R(-300, 1000, 1400, 1700, teinte(INK, VF, .6*(1-nuit)))+R(-300, 1000, 1400, 1014, teinte(VF, V, 1-nuit))
    for i, y in enumerate((1080, 1160, 1260)): s += tr(f'M-300 {y}H{340+i*120}M{470+i*110} {y+14}H1400', INK, 5, .6)
    v = 1-_f(34.0, 34.4, t); vide = '#b9a3dc'
    for x, D, k, prof, tie, d, liq, col, sd in ((215, CAR, .47, [(28, -306), (50, -276), (102, -232), (160, -150), (170, -70), (180, 0)], -318, 32.62, -560, G, 1), (562, pot(), 1., [(34, -452), (92, -410), (124, -330), (132, -180), (136, -80), (146, 0)], -474, 33.3, -350, '#fffaf0', 5), (868, bouteille(), 1., [(28, -575), (48, -500), (60, -430), (110, -350), (116, -180), (130, 0)], -590, 33.98, -400, VF, 9)):
        s += p(f'M{x-170} 1090L{x+170} 1090L{x+170+ob*.32:.0f} 1230L{x-170+ob*.32:.0f} 1230Z', '#0d0a11', op=round(.5*(1-.4*so), 2))
        nu = ''
        if t < d:                                          # l'objet, plein, avant le linge
            nu = p(D, PAP, op=.22)+clip(D, R(-400, liq+3*S(4*t+x), 400, 20, col)+R(40, liq+3*S(4*t+x), 400, 20, INK, .16)+el(0, liq+3*S(4*t+x), 330, 9, teinte(col, PAP, .5)))+tr(D, INK, 9)+tr({CAR: 'M-292 -345C-300 -260 -288 -170 -250 -112', }.get(D, 'M-84 -300V-80'), PAP, 12)
            nu = g(f'scale({k})', nu)
        de = ''
        if so > 0:                                         # à contre-jour, le linge laisse voir le verre vide
            q = _f(.25+sd*.03, .7+sd*.03, so); de = g(f'scale({k})', p(D, '#efe6fb', op=round(.8*q, 2))+tr(D, VF, 9/k, round(q, 2))+clip(D, tr(f'M-400 {liq}H400', VF, 6/k, round(q*.8, 2)).replace('stroke-linecap="round"', 'stroke-dasharray="18 20"')+R(-400, -9/k, 400, 10, col if col != '#fffaf0' else PAP, round(q, 2))))
        s += g(f'translate({x} 1110)', nu+lingee(prof, tie, t, d, sd, m, de, so))
    if nuit: s += R(-300, -300, 1400, 1700, VN, round(.42*nuit, 3))
    if 34.4 < t < 36.7: s += el(mix(-160, 1240, a), 370-170*S(math.pi*a), 92, 92, PAP)
    z = mix(1.0, 1.06, _f(t0, 38.94, t)); return g(f'translate(540 760) scale({z:.4f}) translate(-540 -760)', s)


def dessin(t):
    if 10.4 <= t < 17.06: return plan345(t)
    if 17.06 <= t < 20.1: return plan6(t)
    if 31.4 <= t < 38.94: return plan12a14(t)
    from pilotes import dessin as d; return d(t)


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    if A: rendre(dessin, OUT, 0, 0, instants=A)
    else:
        for a, b in ((0, 20.1), (23.26, 27.26), (31.5, 38.94), (62.18, 65.28)): rendre(dessin, OUT, a, b)
