"""Livre 05, plans 16 à 24 : l'escalier, Madame Bœuf, la course, la chambre de Jean, la porte."""
import re, sys
from commun import *
from affiche import _f
from corps import pli
import pilotes as L0, lot1 as L1, lot2 as L2


def face(c=JA, o=JO, n=NO, k=1, clin=1, cc=CR, co=OM):
    """Tête de face, 400 de haut, la corne pointée vers nous et vers le haut. k : longueur de la corne."""
    s = ''.join(g(f'scale({sg} 1)', p('M66 -112C62 -160 84 -196 112 -200C136 -190 142 -140 116 -96Z', c)+p('M84 -118C82 -154 96 -178 112 -180C124 -168 124 -138 108 -110Z', n)) for sg in (-1, 1))
    d = lisse([(0, -128), (60, -126), (112, -92), (124, -30), (106, 26), (116, 78), (104, 130), (60, 158), (0, 164), (-60, 158), (-104, 130), (-116, 78), (-106, 26), (-124, -30), (-112, -92), (-60, -126)]); s += p(d, c)
    s += clip(d, p('M34 -140C84 -60 60 60 84 180H140V-140Z', o)+''.join(g(f'scale({sg} 1)', p('M40 -112C80 -106 106 -80 108 -50C88 -80 66 -98 40 -112Z', n)+p('M60 26C82 44 98 40 108 18C104 58 78 66 60 26Z', n)) for sg in (-1, 1))+p('M-70 140Q0 166 70 140Q0 184 -70 140Z', n))
    s += ''.join(g(f'translate({sg*84} -20) scale({sg} 1)', p(f'M-22 4Q0 -20 22 2Q4 {18*clin:.0f} -22 4Z', n)+(el(2, 0, 4, 4*clin, CR) if clin > .3 else '')) for sg in (-1, 1))+''.join(p(lisse([(sg*66, 104), (sg*84, 92), (sg*90, 110), (sg*74, 120)]), n) for sg in (-1, 1))
    q = lambda y: mix(60, y, k); d2 = f'M-24 -28C-20 -60 -8 {q(-92):.0f} 6 {q(-122):.0f}C22 {q(-90):.0f} 28 -56 24 -28Q0 -12 -24 -28Z'
    s += p(d2, cc)+clip(d2, p('M6 -130C14 -80 12 -40 8 0H40V-130Z', co))
    d = f'M-58 92C-52 40 -44 {q(-40):.0f} -52 {q(-120):.0f}Q-54 {q(-190):.0f} -22 {q(-236):.0f}C-4 {q(-170):.0f} 50 {q(-60):.0f} 58 92Q0 128 -58 92Z'
    return s+p(d, cc)+clip(d, p(f'M-22 {q(-240):.0f}C0 {q(-120):.0f} 14 0 4 140H90V-250Z', co)+tr('M-64 66Q0 102 64 66M-60 38Q0 72 60 38M-54 12Q0 42 54 12', JF, 5))


# ------------------------------------------------------------ 16 et 17 : l'escalier vu d'en haut
CX, CY = 540, 560
def marche_pts(i, tour=16):
    a = i*2*PI/tour-.4; e = 1/(1+.052*i); R, r = 760*e, 300*e; b = a+2*PI/tour*1.04; q = 5
    return [(CX+R*C(mix(a, b, j/q)), CY+R*S(mix(a, b, j/q))) for j in range(q+1)]+[(CX+r*C(mix(b, a, j/q)), CY+r*S(mix(b, a, j/q))) for j in range(q+1)], a+PI/tour, e


def dessin_16(t, seul=False):
    """La corne monte du fond ; chaque marche saute quand elle l'atteint."""
    k = rampe(35.55, 37.5, t)**1.5; tr_ = 7*S(43*t)*rampe(35.7, 36.4, t); rot = mix(9*(t-34.86), 10, rampe(36.9, 37.4, t)); s = p('M-900 -900H2000V2300H-900Z', RN); n = 64; voles = ''
    noir = zoom(1500, 92, rampe(34.84, 35.3, t)); s += el(CX, CY, 92, 92, NO)+el(CX, CY, mix(6, 86, rampe(35.3, 35.9, t)), mix(6, 86, rampe(35.3, 35.9, t)), JF)
    for i in range(n-1, -1, -1):
        P, m, e = marche_pts(i); prof = i/n; c = teinte((RO, RM)[i % 2], RN, min(.88, prof*1.1)); saute = 35.95+1.5*(1-prof)**1.15; u = t-saute-.05*(i*7 % 3)
        if i % 16 in (3, 4, 11, 12): c = teinte(c, '#d2452c' if prof < .5 else RM, .35*(1-prof))
        d = poly(P)
        if u <= 0:
            v = 5*S(50*t+i)*rampe(saute-.3, saute, t)*e; s += g(f'translate({v:.1f} {-v:.1f})', p(d, c)+tr('M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in P[:6]), NO, 5*e)+tr(f'M{P[0][0]:.1f} {P[0][1]:.1f}L{P[11][0]:.1f} {P[11][1]:.1f}', NO, 9*e))
            hx, hy = CX+306*e*C(m), CY+306*e*S(m); s += el(f'{hx:.1f}', f'{hy:.1f}', f'{11*e:.1f}', f'{11*e:.1f}', OM)
        elif u < .75:
            r = random.Random(i); X = sum(a[0] for a in P)/12; Y = sum(a[1] for a in P)/12; D = 1500*u*r.uniform(.7, 1.2)+60*u; voles += g(f'translate({D*C(m):.0f} {D*S(m):.0f}) rotate({r.uniform(-420, 420)*u:.0f} {X:.0f} {Y:.0f}) translate({X:.0f} {Y:.0f}) scale({1+1.3*u:.2f}) translate({-X:.0f} {-Y:.0f})', p(d, teinte(c, RO, .5))+tr(d, NO, 6*e))
    # la rampe
    pts = [(CX+306/(1+.052*i)*C(i*2*PI/16-.4), CY+306/(1+.052*i)*S(i*2*PI/16-.4)) for i in np.arange(0, n, .5) if t < 35.95+1.5*(1-i/n)**1.15]; s += fil(pts, NO, 13)+fil(pts, OM, 6)
    if k > 0: z = mix(.12, 2.5, k); s += g(f'translate({CX} {CY+120*k:.0f}) rotate({6*S(9*t)*(1-rampe(36.9, 37.4, t)):.1f}) scale({z:.3f})', face(k=1))
    if seul: return voles
    if noir > 93: s += el(CX, CY, f'{noir:.0f}', f'{noir:.0f}', NO)
    s += voles
    if t < 35.6:                                                      # le jouet de papier finit sa chute
        q = _f(34.84, 35.5, t); q = q*q*(3-2*q); z = zoom(.94, .05, q); s += g(f'translate({mix(540, CX, q):.0f} {mix(300, CY, q):.0f}) rotate({-32-400*q:.0f}) scale({z:.3f})', L0.pliage(2.6)) if q < 1 else ''
    return fond(RN)+g(f'translate({tr_:.1f} {-tr_*.7:.1f}) translate({CX} {CY}) rotate({rot-10:.2f}) scale({1.06+.04*(t-34.86):.3f}) translate({-CX} {-CY})', s)


def planche_bois(x, y, a, k, c, o): return g(f'translate({x:.0f} {y:.0f}) rotate({a:.0f}) scale({k:.2f})', p('M-150 -26L120 -30L142 -12L116 0L150 18L-138 30L-156 10L-132 -4Z', c)+p('M-138 30L150 18L146 34L-134 46Z', o)+tr('M-120 -8H60M-90 12H100', o, 5))


TA, TB = 37.40, 37.86
def dessin_17(t):
    """Aucune coupe : la tête sortie de l'escalier se tourne vers la droite pendant que les marches retombent et que le palier apparaît."""
    k = rampe(TA, TB, t); th = k*PI/2; x, y = mix(540, 225, k), mix(700, 596, k); u = t-TA; r = random.Random(8)
    s = g('translate(20 0)', cage(t))+fond(RN, 1-rampe(TA, TB+.1, t))
    if th < PI/4: s += g(f'translate({x:.0f} {y:.0f}) scale({2.9*C(th):.3f} {mix(2.9, 3.0, k):.3f}) translate(0 -8)', face())
    else: s += g(f'translate({x:.0f} {y:.0f}) scale({mix(.96, 1, k)*S(th):.3f} {mix(.94, 1, k):.3f}) translate({-225:.0f} -596) translate(20 0)', bete(t, 0, -6))
    s += dessin_16(t, True)
    for i in range(12):
        a = i*2*PI/12+r.uniform(-.2, .2); D_ = r.uniform(380, 560)+r.uniform(900, 1400)*u; Y = 620+D_*S(a)+1500*u*u; s += planche_bois(540+D_*C(a), Y, math.degrees(a)+r.uniform(-50, 50)+420*u*r.choice((-1, 1)), r.uniform(.7, 1.3), (RO, RM)[i % 2], (RM, RF)[i % 2]) if -300 < Y < 1700 else ''
    return s


# ------------------------------------------------------------ 18 et 19 : Madame Bœuf
DEBOUT = [(-20, -246), (-46, -222), (-58, -140), (-86, -30, 1), (0, -16), (86, -30, 1), (62, -130), (48, -210), (16, -246)]
ASSISE = [(-18, -196), (-46, -172), (-54, -92), (-104, 26, 1), (0, 62), (92, 30, 1), (60, -70), (48, -158), (18, -196)]
def boeuf(t, q=0, vol=0, saut=0):
    """Madame Bœuf, une seule silhouette noire. q : de debout (0) à califourchon (1) ; vol : le manteau se gonfle ; saut : le chapeau se soulève."""
    P = [(mix(a[0], b[0], q)*(1+.34*vol*(i in (3, 5))), mix(a[1], b[1], q)-26*vol*(i in (3, 5))+20*vol*(i == 4))+tuple(a[2:]) for i, (a, b) in enumerate(zip(DEBOUT, ASSISE))]; r = 1.5*S(2*t); s = ''
    for x, d in ((-24, -1), (20, 1)):                                  # les jambes : sous le manteau, puis l'une le long du flanc
        if d < 0 and q > .95: continue
        x1, y1 = mix(x, 20 if d > 0 else -30, q)+34*vol*d, mix(-6, 150 if d > 0 else 60, q)+10*vol; s += tr(f'M{mix(x, 4, q):.1f} {mix(-60, 20, q):.1f}L{x1:.1f} {y1:.1f}', NO, 20)+p(f'M{x1-12:.1f} {y1-12:.1f}h20q22 6 26 24h-46Z', NO)
    d = lisse(P); s += p(d, NO)+clip(d, p('M-120 -260H-30C-20 -160 -34 -60 -56 90H-160Z', '#3a2a20'))
    ny = mix(0, 50, q); s += g(f'translate(0 {ny:.1f}) rotate({r:.1f} 0 -244)', p(lisse([(14, -236), (14, -258), (28, -262), (32, -272), (44, -281), (34, -290), (34, -308), (10, -322), (-14, -318), (-28, -300), (-24, -276), (-14, -262), (-16, -236)], 5), NO)+el(-30, -292, 15, 15, NO)
             + g(f'translate(0 {-saut:.1f}) rotate({-.25*saut:.1f} 0 -306)', p('M58 -303Q6 -326 -46 -308Q-44 -297 6 -302Q50 -293 58 -303Z', RO)+p('M32 -308C32 -340 -22 -342 -26 -310Z', RO)+''.join(el(x, y, a, a, CR)+el(x, y, a*.38, a*.38, JF) for x, y, a in ((20, -330, 11), (-4, -338, 12), (-25, -328, 10)))))
    bx, by = mix(44, 52, q), mix(-150, -78, q); return s+g(f'translate({bx:.1f} {by:.1f}) rotate({-22*vol:.1f})', p('M-22 0H26V38H-22Z', RO)+p('M10 0H26V38H10Z', RM)+tr('M-14 0Q2 -30 18 0', RO, 5))


RZ, RX, RY = 2.9, -900, 1560                                          # échelle et place du rhinocéros dans le trou de l'escalier
def alliance():
    """L'anneau, glissé sur la corne ; repère de la tête."""
    return p('M78 -160Q92 -151 105 -157L106 -138Q92 -131 77 -141Z', JA)+p('M97 -154L105 -157L106 -138L97 -135Z', JF)+tr('M78 -160Q92 -151 105 -157M77 -141Q92 -131 106 -138', NO, 3)


def cage(t):
    """Le palier : la porte s'ouvre et l'éclaire."""
    s = p(carre(-3600, -1900, 6600, 5400), RF)+p('M-3600 -1900H3000V-900L-3600 1100Z', RM)
    for x in range(-3500, 2900, 170): s += p(carre(x, -1900, 10, 5400), RN)
    o = sort(37.72, 38.1, t); s += p(carre(842, 96, 216, 430), RN)+p(carre(856, 110, 188*o, 416), CR)+(p(f'M856 526V320L{856+188*o:.0f} {320-140*o:.0f}V526Z', OM)+tr(carre(856, 110, 188, 416), NO, 8) if o > 0 else '')
    s += p('M770 526H3000V566H790L818 548L760 540Z', NO)+p('M850 566H3000V600H890L910 584Z', RN)+p(carre(-3600, RY-10, 6600, 2200), RN)+p(carre(-3600, RY-10, 6600, 26), NO)
    for x, y, a in ((-1500, 1500, 12), (900, 1505, -9), (1250, 1490, 30), (-1950, 1495, -24)): s += planche_bois(x, y, a, 1.5, RM, RF)
    return s


def bete(t, pas, a, dx=0, dy=0):
    q = 2.5*S(1.6*t)*rampe(37.86, 38.3, t)
    return g(f'translate({RX+dx:.0f} {RY+dy:.1f}) scale({RZ})', rhino_c(t, pas, tete_a=a+q, clin=1-.9*((t*.7) % 1 < .07))+g(f'rotate({a+q+2*S(pas):.2f} 240 -330)', g('translate(372 -190) rotate(9) scale(1.5)', alliance()+eclat(t))))


SA, SB, VU = 40.24, 40.86, 41.22                                      # elle saute, elle se pose ; le flanc jaune remplit l'image
def part19(t): return 10200*max(0, t-40.95)**3
def cam19(t):
    c = douce(39.7, 40.35, t); pr = rampe(38.95, 39.5, t); f = _f(40.95, VU, t)**1.7; z, x, y, o = zoom(mix(1, 1.16, pr), .405, c), mix(mix(520, 610, pr), -420, c), mix(mix(520, 440, pr), 930, c), mix(520, 580, c)
    return zoom(z, 2.34, f), mix(x, RX+part19(min(t, VU))-174, f), mix(y, 830, f), mix(o, 680, f)


def dessin_18_19(t, trou=None):
    """La caméra recule jusqu'à voir la bête entière ; elle saute à califourchon, et la bête l'emporte. Son flanc remplit l'image, puis découvre la rue (`trou`)."""
    z, cx, cy, oy = cam19(t); T = f'translate(540 {oy:.1f}) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})'; dx = part19(t); pas = dx/(47*RZ)
    q = _f(SA, SB, t); el_ = rampe(SA-.24, SA-.08, t)*(1-rampe(SA-.08, SA, t)); u = max(0, t-SB); pli_ = 46*math.exp(-6*u)*S(15*u); k = mix(1, 1.9, rampe(39.7, 40.35, t))
    x0, y0, x1, y1 = 942, 530, -905+dx, 440; qx = q; bx = mix(x0, x1, qx); by = mix(y0, y1, q)-4*150*q*(1-q)+pli_*(q >= 1)-(10*abs(S(pas)) if dx else 0); vol = S(PI*q)**.8 if 0 < q < 1 else .5*math.exp(-7*u)*abs(C(13*u)) if q >= 1 else 0
    dame = g(f'translate({bx:.1f} {by:.1f}) rotate({-13*S(PI*q)+3*S(pas):.1f}) scale({-k if False else k:.3f} {k*(1-.16*el_-.10*math.exp(-9*u)*(q >= 1)):.3f})', boeuf(t, rampe(.35, .95, q), vol, 34*S(PI*_f(SB, SB+.32, t))+16*S(PI*q)))
    return (g(T, cage(t)) if trou is None else trou)+g(T, bete(t, pas, mix(-6, 3, rampe(39.7, 40.3, t))+4*math.exp(-6*u)*(q >= 1), dx, pli_*.6*(q >= 1))+dame)


def eclat(t):
    u = _f(39.1, 39.62, t)
    if not 0 < u < 1: return ''
    k = S(PI*u); return g(f'translate(86 -147) rotate({50*u:.0f}) scale({.55*k:.2f})', p('M0 -34L5 -5L34 0L5 5L0 34L-5 5L-34 0L-5 -5Z', CR))


# ------------------------------------------------------------ 20 : la course
def fuyard(t):
    """Bérenger de dos, qui court vers le fond : 262 de haut, une seule silhouette, l'écharpe rouge par-dessus l'épaule."""
    ph = 11.5*t; a, b = max(0, S(ph)), max(0, -S(ph)); reb = 12*abs(C(ph)); bal = 7*S(ph)
    jambe = lambda sg, l: ([(sg*15, -128), (sg*(17+6*l), -72+8*l), (sg*(15-3*l), -10-62*l)], (19, 14, 10))
    s = souple([lissage([(-34, -206), (-44, -160), (-34, -112), (34, -112), (44, -160), (34, -206), (0, -216)], 5), jambe(-1, a), jambe(1, b), ([(-36, -194), (-62-6*b, -160), (-46+10*a, -128-26*b)], (13, 11, 9)), ([(36, -194), (62+6*a, -160), (46-10*b, -128-26*a)], (13, 11, 9)), ([(0, -200), (0, -226)], (13, 12))], NO, 10)
    s += ''.join(p(f'M{sg*15-13:.0f} {-10-62*l:.0f}h26l{4*sg} {13+9*l:.0f}h-32Z', NO) for sg, l in ((-1, a), (1, b)))
    te = el(0, -240, 25, 29, NO)+el(-25, -238, 5, 8, NO)+el(25, -238, 5, 8, NO)+p('M-27 -238C-38 -250 -34 -266 -25 -268C-24 -280 -10 -286 -4 -279C4 -287 16 -282 18 -273C28 -272 34 -258 28 -250C34 -244 30 -238 27 -236Z', NO)
    v = 9*S(13*t); s += te+p('M-20 -210Q0 -200 20 -210L19 -226Q0 -216 -19 -226Z', EC)+p(f'M8 -214L20 -212C{36+v:.0f} -222 {52+v:.0f} {-206-v:.0f} {72+v:.0f} {-222-v:.0f}L{78+v:.0f} {-204-v:.0f}C{58+v:.0f} {-190-v:.0f} 34 -204 14 -198Z', EC)
    return g(f'translate({bal*.4:.1f} {-reb:.1f}) rotate({bal*.5:.2f} 0 -120)', s)


JX = -1560                                                            # la maison de Jean



def maison_jean(t):
    """Étroite, noire, une seule fenêtre allumée tout en haut."""
    x, w = JX, 330; s = p(f'M{x} 640V-760H{x+w}V640Z', NO)+p(f'M{x+w-90} 640V-760H{x+w}V640Z', '#33231b')+p(f'M{x-26} -760L{x+w/2} -900L{x+w+26} -760Z', RN)
    for j in range(4):
        for i in range(2): X, Y = x+58+i*130, -300+j*200; s += p(carre(X, Y, 66, 110), '#3a281f')+p(carre(X-8, Y+110, 82, 9), OM)
    s += p(carre(x+112, 520, 80, 120), RN)
    X, Y = x+90, -640; s += p(carre(X, Y, 150, 200), RO)+p(f'M{X} {Y+200}V{Y+120}L{X+150} {Y+20}V{Y+200}Z', RM)+tr(carre(X, Y, 150, 200), OM, 9)+p(carre(X-14, Y+204, 178, 14), CR)
    # l'ombre au chapeau, déjà là
    s += clip(carre(X, Y, 150, 200), g(f'translate({X+75} {Y+100}) scale({1/7.6:.5f}) translate(-540 -560)', chambre_21(t)))+tr(carre(X, Y, 150, 200), OM, 9)
    return s


VX_, VY_, FO, OE = 540, 480, 900, 2.3                                 # point de fuite, focale, hauteur de l'œil en mètres
def pj(x, y, z): return VX_+FO*x/z, VY_+FO*(OE-y)/z


def dessin_20(t):
    """La rue en perspective, au couchant ; il court vers la maison de Jean, tout au bout. La caméra monte à la seule fenêtre allumée."""
    m = douce(42.12, 42.95, t); av = 2.4*(t-41.3); s = p(carre(-400, -1400, 1900, 3200), CR)+el(765, 330, 205, 205, RO); q = lambda *P: poly([pj(*a) for a in P])
    for x, y, w in ((180, 150, 230), (900, 90, 210), (120, 380, 150)): X = x+16*(t-41); s += p(f'M{X-w} {y}Q{X-w*.5:.0f} {y-46} {X-w*.1:.0f} {y-28}Q{X+w*.3:.0f} {y-60} {X+w} {y}Z', OM)
    s += oiseaux(t, [(330+i*52, 300-(i*41 % 70), .7) for i in range(4)], 41, 40, NO)
    ZJ = 17-av*.5; gx, gy = pj(0, 0, ZJ); k = .42*17/ZJ; s += g(f'translate({gx:.1f} {gy:.1f}) scale({k:.4f}) translate({-(JX+165)} -640)', maison_jean(t))
    s += p(f'M-400 {gy:.1f}H1500V1800H-400Z', OM)+p(q((-1.6, 0, ZJ), (1.6, 0, ZJ), (5, 0, .9), (-5, 0, .9)), '#e6d8b8')
    H = [(13.2, 17, 8.5, 9.5), (9.6, 13.2, 11, 8), (6.6, 9.6, 8.6, 11.5), (4.2, 6.6, 12, 9), (2.2, 4.2, 9.5, 12.5), (.8, 2.2, 12, 10)]
    for z0, z1, hg, hd in H:                                          # du fond vers nous
        a, b = max(.75, z0-av), max(.8, min(ZJ, z1-av))
        if b <= .8: continue
        for sg, h, c, o in ((-1, hg, RM, RF), (1, hd, RF, RN)):
            X = 4.6*sg; s += p(q((X, 0, a), (X, 0, b), (X, h, b), (X, h, a)), c if (z0*10) % 2 < 1 else teinte(c, o, .5))+p(q((X, h, a), (X, h, b), (X-.35*sg, h+.5, b), (X-.35*sg, h+.5, a)), NO)+p(q((X, 0, a), (X, 0, b), (X, .5, b), (X, .5, a)), NO)
            n = max(1, round((z1-z0)/1.3))
            for i in range(n):
                u0, u1 = z0+(z1-z0)*(i+.28)/n-av, z0+(z1-z0)*(i+.72)/n-av
                if u0 < .8: continue
                for y in range(1, int(h/2.6)): s += p(q((X, y*2.6+.5, u0), (X, y*2.6+.5, u1), (X, y*2.6+2.1, u1), (X, y*2.6+2.1, u0)), RN)+p(q((X, y*2.6+.35, u0), (X, y*2.6+.35, u1), (X, y*2.6+.5, u1), (X, y*2.6+.5, u0)), OM)
    for z in (15, 11.5, 8, 4.9):                                      # réverbères
        z -= av
        if z < 1.2: continue
        for sg in (-1, 1): (x0, y0), (x1, y1) = pj(3.3*sg, 0, z), pj(3.3*sg, 3.9, z); w = FO*.05/z; s += p(carre(x0-w, y1, 2*w, y0-y1), NO)+p(f'M{x0-4*w:.1f} {y1:.1f}L{x0-3*w:.1f} {y1-9*w:.1f}H{x0+3*w:.1f}L{x0+4*w:.1f} {y1:.1f}Z', NO)+p(f'M{x0-2.4*w:.1f} {y1-1.4*w:.1f}L{x0-1.8*w:.1f} {y1-7.6*w:.1f}H{x0+1.8*w:.1f}L{x0+2.4*w:.1f} {y1-1.4*w:.1f}Z', CR)
    zr = mix(3.6, 12, _f(41.2, 42.75, t)**.85); xr = mix(-1.0, -.35, _f(41.2, 42.75, t)); x, y = pj(xr, 0, zr); kr = FO*1.78/zr/262; 
    # son ombre : la même silhouette, couchée vers nous et étirée par le soleil bas
    s += g(f'matrix({1.05*kr:.4f} 0 {1.0*kr:.4f} {-1.55*kr:.4f} {x:.1f} {y-2*kr:.1f})', re.sub('#[0-9a-f]{6}', '#b8a57c', fuyard(t)))+g(f'translate({x:.1f} {y:.1f}) scale({kr:.4f})', fuyard(t))
    wx, wy = gx, gy-1180*k; z = zoom(1, 7.6/k, m); w = (1-1/z)/(1-k/7.6) if z > 1 else 0; return fond(CR)+g(f'translate({mix(wx, 540, m) if False else 540:.1f} 560) scale({z:.4f}) translate({-mix(540, wx, w):.2f} {-mix(560, wy, w):.2f})', s)


# ------------------------------------------------------------ 21 à 24 : chez Jean
VERTE = '#7b7f1c'
MOUST_ = 'M22 -106C34 -114 48 -112 56 -104C64 -98 72 -102 74 -112C82 -98 70 -88 58 -91C46 -94 36 -99 22 -106Z'   # longue, en guidon
def forme_jean(k): return [(mix(a[0], b[0], k), mix(a[1], b[1], k))+tuple(a[2:]) for a, b in zip(HOMME, RHINO)]


CORNE_J = [(-25, 12), (-21, -14), (-21, -44), (-28, -88, 1), (-4, -62), (15, -30), (25, 10), (0, 20)]
def ombre_jean(t, b, k=0, vert=0, oeil=0):
    """L'ombre de Jean, 180 de haut. b : la corne qui perce au front ; k : il devient rhinocéros ; vert : la peau, à partir de la corne."""
    r = 1.5*S(2*t); c = '#4a150c'; P = [(q[0], q[1]-r*min(1, -q[1]/60))+tuple(q[2:]) for q in forme_jean(k)]; corps = P[1:-1]+[(mix(74, 60, k), 100, 1), (mix(-84, -112, k), 100, 1)]
    hx, hy = mix(27, 76, k), mix(-156, -104, k)-r; e = b*mix(.66, 1.05, k)
    cn = lambda f: g(f'translate({hx:.1f} {hy:.1f}) rotate({mix(50, 24, k):.1f}) scale({mix(.7, 1, b)*mix(.62, 1.0, k):.3f} {e:.3f})', p(lisse(CORNE_J), f)+(clip(lisse(CORNE_J), p('M-28 -90C-10 -56 4 -26 8 24H40V-96Z', JO)) if f == JA else '')) if b > .02 else ''
    pt = lambda f: g(f'translate(24 {-116-r:.1f}) rotate(8) scale({.52*max(0, k*2-1):.3f})', p(lisse(CORNE_J), f)) if k > .52 else ''
    d = lisse(corps); s = cn(c)+pt(c)+p(d, c)
    if vert > 0:
        o = p(d, VERTE)+clip(d, p('M-120 100V-160H-66C-104 -100 -96 -30 -88 100Z', OL)+g('', p('M-70 -140C-30 -100 -34 -50 -74 -6C-58 -56 -56 -96 -70 -140Z', OL)+p('M-34 -62C-14 -36 12 -30 44 -30C10 -18 -26 -26 -34 -62Z', OL)+p('M-30 -20C10 0 30 10 40 40C0 30 -30 20 -30 -20Z', OL), rampe(.6, 1, k)))+cn(JA)+pt(JO)
        s += clip(rond(hx+44*(1-vert), hy-42*(1-vert), 340*vert), o)
    if oeil: s += p(f'M4 -98Q20 -110 38 -94Q26 {-94+12*oeil:.1f} 14 {-92+9*oeil:.1f}Z', JA)+el(21, -95, 3.5, 5*oeil, NO)
    ch = 1-_f(45.35, 45.95, t)**2                                     # le chapeau : poussé par la corne, il bascule et tombe derrière
    if ch > 0 and k < .5: u = max(0, t-45.35); s += g(f'translate({-14*b-260*u:.1f} {-r-20*b+520*u*u-60*u:.1f}) rotate({-20*b-420*u+3*S(26*t)*b*(1-b)*4:.1f} -34 -158)', p('M-60 -158Q0 -174 64 -158Q66 -148 58 -148Q0 -160 -56 -146Q-66 -148 -60 -158Z', c)+p('M-38 -160L-44 -236Q0 -248 46 -236L40 -160Z', c))
    return s


def motif(x, y, c, k=1, a=0): return g(f'translate({x:.0f} {y:.0f}) rotate({a:.1f}) scale({k:.2f})', p('M0 46C-4 10 -30 6 -38 -22C-14 -20 -4 -4 0 14C4 -4 14 -20 38 -22C30 6 4 10 0 46Z', c)+p('M0 6C-14 -14 -12 -40 0 -58C12 -40 14 -14 0 6Z', c))


def papier_peint(t, pousse=0, y1=900, nuit=0):
    n = lambda c: teinte(c, RN, nuit); s = p(carre(-300, -400, 1700, 1700), n(RO)); s += p('M-300 -400H1400V-160L-300 420Z', n('#a92d1b'))
    for i in range(-1, 9):
        for j in range(-2, 8):
            x, y = i*150+(j % 2)*75, j*130+40; s += motif(x, y, n(RM), 1+1.1*pousse*(1+.3*((i*3+j) % 3)), 9*S(1.5*t+i+j)*pousse+3*S(1.2*t+i))
    return s+p(carre(-300, 930, 1700, 20), n(RF))


CASSE = 47.26
def mur_21(t):
    """Le mur de la chambre et l'ombre de Jean ; aussi ce qu'on voit par la fenêtre au plan 20."""
    b = sort(44.3, 45.35, t); mal = rampe(43.1, 43.3, t)*(1-rampe(44.0, 44.3, t)); k = rampe(45.95, 47.15, t); vert = rampe(45.72, 46.7, t); voix = rampe(46.74, 46.9, t)*(1-rampe(47.6, 47.9, t)); no = rampe(CASSE, CASSE+.14, t); ch = rampe(49.1, 49.5, t)
    s = papier_peint(t, rampe(47.4, 49.2, t), 1200, .62*no)
    if no: s += el(300, 330, 170*no, 170*no, '#c9452b')
    a = 3.5*S(7*t)*mal+2*S(1.4*t)-9*S(PI*_f(46.7, 47.8, t))+10*ch+1.6*S(46*t)*voix
    return s+g(f'translate({500+130*ch:.1f} {1000+30*mal*abs(S(3.5*t)):.1f}) rotate({a:.2f}) scale({3.8+.5*ch:.3f})', ombre_jean(t, b, k, vert, rampe(47.3, 47.55, t)*(1-.9*(48.4 < t < 48.47))))


def lampe_chevet(t):
    """L'ampoule éclate quand sa voix se casse."""
    u = t-CASSE; s = p('M890 950h20v-190h-20Z', NO)+p('M838 948H962V966H838Z', NO); v = max(0, u); ab = g(f'translate({900+150*v:.0f} {770+900*v*v:.0f}) rotate({9*S(50*t)*rampe(46.8, 47.2, t)*(u < 0)+300*v:.1f})', p('M-74 0L-38 -118H38L74 0Z', CR if u < 0 else OM)+p('M8 -118H38L74 0H22Z', OM if u < 0 else '#a89468'))
    if u < 0: s += el(900, 772, 26, 9, '#fff6cf')
    s += ab
    if 0 < u < .6:
        for i in range(11): r = random.Random(50+i); s += g(f'translate({900+r.uniform(-420, 420)*u:.0f} {740+r.uniform(-620, 60)*u+1300*u*u:.0f}) rotate({r.uniform(-900, 900)*u:.0f})', p('M-15 11L4 -20L17 13Z', CR))
    return s


def roseau(x, h, pen, c, w=30):
    X = x+pen; return p(f'M{x-w} 0C{x-w*.8:.0f} {-h*.4:.0f} {x+pen*.3-w*.5:.0f} {-h*.75:.0f} {X:.0f} {-h:.0f}C{x+pen*.3+w*.6:.0f} {-h*.72:.0f} {x+w*.9:.0f} {-h*.4:.0f} {x+w} 0Z', c)


def herbes(t):
    """Les herbes montent du plancher ; elles s'écartent au milieu, devant la bête."""
    s = ''; ch = rampe(49.1, 49.5, t)
    for l, (c, n, h, w, d) in enumerate(((RN, 15, 620, 32, 0), (JF, 14, 520, 34, .12), (JO, 13, 400, 36, .24))):
        r = random.Random(40+l)
        for i in range(n):
            x = -60+i*1200/(n-1)+r.uniform(-26, 26); e = abs(x-560)/560; H_ = h*r.uniform(.8, 1.12)*(.42+.85*min(1, e)**1.1)*sort(47.5+d+.4*r.random(), 48.5+d+.4*r.random(), t)
            if H_ > 4: s += g('translate(0 1130)', roseau(x, H_, (1 if x > 560 else -1)*(26+150*ch)+34*S(1.7*t+i*.7+l), c, w))
    return s


def chambre_21(t):
    """Le mur, la commode, la lampe : la même pièce vue par la fenêtre au plan 20, puis de l'intérieur."""
    return mur_21(t)+p(carre(-300, 966, 1700, 900), NO)+p(carre(-300, 966, 1700, 20), JF)+''.join(p(carre(x, 1030, 380, 190), 'none', '#4a3a2c', 6)+el(x+190, 1125, 14, 14, JF) for x in (60, 560))+lampe_chevet(t)


def dessin_21_23(t):
    """Une seule scène, sans coupe : l'ombre de Jean, la corne qui perce, la peau qui verdit, la lampe qui casse, les herbes qui poussent."""
    z = 1+.012*(t-42.95)+.06*rampe(48.9, 49.6, t); s = chambre_21(t)
    if t > 47.45:
        m = rampe(47.45, 48.3, t); s += p(carre(-300, 1420-330*m, 1700, 900), NO)+herbes(t)+p(carre(-300, 1110+300*(1-m), 1700, 900), NO)+''.join(tr(f'M{(i*197) % 1080-60+14*S(2*t+i):.0f} {1134+300*(1-m)+i*22:.0f}h{90+(i*53) % 130}', (JF, RM)[i % 2], 7) for i in range(12))
    return fond(NO)+g(f'translate(540 560) scale({z:.4f}) translate(-540 -560)', s)


def dessin_porte(t):
    """24 : la porte rouge, le silence, la corne ; puis on passe par le trou."""
    im = 49.94; k = sort(im, im+.10, t); tr_ = amorti(t-im, 26, 8, 44)+(4*S(60*t)*rampe(49.62, 49.9, t) if t < im else 0); s = porte_face()
    if t > im:
        O = [(-150, -40), (-96, -128), (-20, -96), (30, -176), (84, -92), (170, -60), (120, 16), (176, 104), (64, 92), (10, 168), (-54, 96), (-160, 92), (-104, 20)]; z = mix(.5, 1.42, k)*(1+.5*rampe(50.38, 50.6, t))
        t_ = poly([(540+x*z, 560+y*z) for x, y in O]); rec = rampe(50.36, 50.56, t); s += p(poly([(540+x*z*1.12, 560+y*z*1.12) for x, y in O]), NO)+p(t_, teinte(NO, JA, rampe(50.36, 50.5, t)))
        for i in range(9):
            a = i*2*PI/9+.3; u = t-im; q = 160+1500*u; s += planche_bois(540+q*C(a), 560+q*S(a)+900*u*u, 60*i+500*u, .62, RO, RM) if u < .5 else ''
        if rec < 1:
            h = mix(.3, 1, k)*(1-rec); d = 'M-124 96C-124 -60 -104 -270 44 -420C16 -300 92 -120 124 96Q0 170 -124 96Z'
            s += clip(t_+carre(-100, -200, 1300, 760), g(f'translate(540 {590+500*rec:.0f}) scale({1.3*h+.05:.3f}) rotate({4*S(12*t):.1f})', p(d, CR)+clip(d, p('M44 -424C-20 -240 40 -40 20 160H160V-420Z', OM)+tr('M-120 60Q0 120 130 60M-108 10Q0 66 126 10M-94 -40Q0 10 122 -40', JF, 9))))
    return g(f'translate({tr_:.1f} {tr_*.6:.1f}) translate(540 560) scale({zoom_porte(t):.4f}) translate(-540 -560)', s)


def zoom_porte(t): return 1+.07*max(0, t-49.5)


def porte_face():
    s = p(carre(-60, -60, 1200, 1500), RO)+''.join(p(carre(x, y, 360, h), RM)+p(carre(x+22, y+22, 316, h-44), RO)+p(f'M{x+22} {y+h-22}V{y+h*.6:.0f}L{x+338} {y+h*.3:.0f}V{y+h-22}Z', '#a92d1b') for x in (120, 600) for y, h in ((-30, 330), (380, 400), (860, 420)))
    return s+p(carre(1000, 560, 46, 160), NO)+el(1023, 612, 27, 27, JF)+el(1018, 606, 11, 11, JA)+p('M1017 662h12v34h-12Z', JF)


def dessin(t):
    if t < TA: return dessin_16(t)
    if t < TB: return dessin_17(t)
    if t < 42.95:
        return dessin_18_19(t) if t < VU else dessin_18_19(t, dessin_20(t)) if t < 41.62 else dessin_20(t)
    if t < 49.62:
        f = _f(49.28, 49.5, t)**1.6; s = dessin_21_23(t); return s if f <= 0 else s+g(f'translate({1080*(1-f):.0f} 0) scale({f:.3f} 1)', porte_face()+fond(NO, .4*(1-f)))
    return dessin_porte(t)


if __name__ == '__main__':
    T = [float(a) for a in sys.argv[1:]]; rendre(dessin, 'out/rhino-ep', 34.86, 50.6, instants=T or None)
