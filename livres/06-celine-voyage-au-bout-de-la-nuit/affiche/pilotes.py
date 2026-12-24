"""Livre 06, pilotes : 1 et 2 (la tasse), 15 (le drap), 30 (le remorqueur). Temps local à chaque scène, en attendant la voix.
PYTHONPATH=outils python3 livres/06-celine-voyage-au-bout-de-la-nuit/affiche/pilotes.py [tasse|drap|aube] [instants…]"""
import math, random, sys
from affiche import *
from affiche import _f
from corps import pli
S, C, PI = math.sin, math.cos, math.pi
OPT = {}                                                              # réglages posés par episode.py pendant les raccords
BL, RO, CR, NO = '#3a7cb8', '#c8373a', '#f5ecd9', '#1d1a1f'
BM, BF, BN, RF, OM = '#275d90', '#1b426b', '#10263f', '#8a2230', '#d3c4a3'      # bleus moyen, foncé, nuit ; rouge foncé ; papier à l'ombre


# ------------------------------------------------------------ personnages : 100 de haut, origine aux pieds, tournés vers la droite
def soldat(d, bardamu=False, drapeau=False, fige=None, coul=NO, arme=0, lame=CR, bas=0.):
    """d : distance parcourue, en unités du dessin (un cycle de deux pas = 72) ; le pied posé ne glisse pas.
    bardamu : True en civil, 'uni' en uniforme (capote bleue, pantalon et képi rouges), 'nu' sans képi. arme : 0 à l'épaule, 1 baïonnette en avant, None sans fusil."""
    s = ''; uni = bardamu in ('uni', 'nu'); marche_ = fige is None; a = 2*PI*d/72 if marche_ else fige
    manteau, pant, arr = (BL, RO if uni else BF, RF if uni else BN) if bardamu else (coul, RO, RF)
    reb = 1.6*(1-C(2*a+.6))/2 if marche_ else 0; ha = -44-reb+25*bas; pieds = []
    for q, col in ((.5, arr), (0, pant)):
        if marche_:
            f = (d/72+q) % 1
            if f < .6: x, y, inc = mix(21.6, -21.6, f/.6), 0, -34*rampe(.42, .6, f)+14*(1-rampe(0, .09, f))        # appui : talon, plante, pointe
            else: w = (f-.6)/.4; x, y, inc = mix(-21.6, 21.6, w*w*(3-2*w)), 11*S(PI*w)**.8, mix(-34, 14, rampe(0, .85, w))
        else: x, y, inc = 22*C(a+(PI if q else 0)), 0, 0
        ch = (x-(3 if inc < 0 else 0)*abs(S(math.radians(inc))), -6-y-(7*abs(S(math.radians(inc))) if inc < 0 else 0)); h = (0, ha); L = math.hypot(ch[0]-h[0], ch[1]-h[1]); o = 21.2
        if L > 2*o-.3: ch = (h[0]+(ch[0]-h[0])*(2*o-.3)/L, h[1]+(ch[1]-h[1])*(2*o-.3)/L)
        ge = pli(h, ch, o, o, -1); s += tr(f'M{h[0]} {h[1]:.1f}L{ge[0]:.1f} {ge[1]:.1f}L{ch[0]:.1f} {ch[1]:.1f}', col, 12)+g(f'translate({ch[0]:.1f} {ch[1]:.1f}) rotate({-inc:.1f})', p('M-6 -3H5L14 3V6H-6Z', NO))
    b = ''; bal = S(a+PI/2) if marche_ else 0                                                     # bras opposés aux jambes
    def bras(k, c): e = math.radians(4+26*k); f = math.radians(18+34*max(0, k)+14*k); ex, ey = 15*S(e), -72+15*C(e); mx, my = ex+15*S(f), ey+15*C(f); return tr(f'M0 -72L{ex:.1f} {ey:.1f}L{mx:.1f} {my:.1f}', c, 7.5)+el(f'{mx:.1f}', f'{my:.1f}', 3.6, 3.6, PEAU)
    libre = bardamu and arme is None and not drapeau
    if libre: b += bras(bal, BF)
    if not bardamu or bardamu == 'uni': b += p('M-24 -76h13v26h-13q-3 -13 0 -26Z', NO if not bardamu else '#5a4a48')+p('M-24 -82h13v7h-13Z', OM)   # sac et couverture roulée
    b += p('M-10 -79Q1 -84 10 -78L13 -52L15 -34L-14 -34L-12 -56Z', manteau)
    b += el(1, -89, 7.5, 8.5, PEAU if bardamu else NO)
    if bardamu and bardamu != 'uni': b += p('M-8 -86Q-11 -97 -6 -100L-3 -103L0 -101L4 -104L6 -101L10 -101Q11 -96 8 -94Q0 -96 -3 -87Z', NO)
    else: b += (p('M-8 -92L-3 -92L-4 -85Q-8 -86 -8 -92Z', NO) if bardamu else '')+p('M-8 -91L-7 -101Q1 -104 8 -101L9 -91Z', RO)+p('M4 -92H16L15 -89L4 -89Z', NO)
    if drapeau: b += tr('M12 -46L22 -168', NO, 4)
    elif arme is not None:
        an = math.radians(mix(-108, -4, arme)); ox, oy = mix(9, -12, arme), mix(-52, -61, arme); q = lambda l: f'{ox+l*C(an):.1f} {oy+l*S(an):.1f}'
        b += tr(f'M{q(0)}L{q(76)}', NO, 4.5)+tr(f'M{q(76)}L{q(97)}', lame, 3)
    b += bras(-bal, BM) if libre else tr('M-1 -73L8 -58L11 -66', manteau if not bardamu else BF, 7)
    return s+g(f'translate({-5*bas:.1f} {-reb+25*bas:.1f}) rotate({27*bas:.1f} 0 -44)', b)

def etoffe(t, L=92, H=54, col=RO):
    h = [(L*i/10, 7*(i/10)*S(9*t-i*.75)) for i in range(11)]
    return p(poly(h+[(x-2, y+H) for x, y in h[::-1]]), col)


# ------------------------------------------------------------ 1 et 2 : le lac est une tasse de café
RX, RY = 318, 112
COUP = (2.42, 2.98)                                                   # le poing, puis la réponse


def gens(t, k, devant):
    s = ''; n = 20; av = 26*t
    # abscisse curviligne approchée sur l'ellipse : les marcheurs gardent leurs distances
    global _th
    P = [(RX*.965*C(a), RY*.955*S(a)) for a in [2*PI*i/720 for i in range(721)]]
    cu = [0]
    for a, b in zip(P, P[1:]): cu.append(cu[-1]+math.hypot(b[0]-a[0], (b[1]-a[1])*1.6))
    T = cu[-1]; import bisect
    L = []
    for i in range(n):
        q = (T*.75-i*T/n+av-13) % T; j = min(719, bisect.bisect(cu, q)-1); L.append((P[j], j, i))
    for (X, Y), j, i in sorted(L, key=lambda e: e[0][1]):
        far = Y < 0
        if far == devant: continue
        saut = 0
        for c, cote in zip(COUP, (-1, 1)):
            u = t-c-.02-.05*(abs(X-cote*RX)/RX)
            if 0 < u < .36: saut += 15*4*(u/.36)*(1-u/.36)
        e = .33*(1+.16*Y/RY)*(1.1 if devant else 1)
        s += g(f'translate({X:.2f} {Y-saut:.2f}) scale({e*(1 if far else -1):.4f} {e:.4f})', soldat(av/e*.98+i*17, bardamu='uni' if i == 1 else False, drapeau=i == 19, coul='#6d6670' if devant else NO)+(g('translate(21 -166)', etoffe(t)) if i == 19 else ''))
    return s


def reflet(t, k):
    s = ''; r = random.Random(4)
    for i in range(15):
        f = i/14; y = -RY*.62+f*RY*1.36; w = (58-34*f)*(1+.22*S(3.1*t+i*1.7)); x = 7*S(2.2*t+i*1.1)*(.4+f)
        s += tr(f'M{x-w:.1f} {y:.1f}H{x+w:.1f}', CR, 2.6+1.5*(1-f))
    for c in COUP:
        u = t-c
        if 0 < u < .7:
            for d in (0, .14):
                v = (u-d)/.55
                if 0 < v < 1: s += tr(rond(0, 0, 1).replace('M-1.0 0.0a1.0 1.0', f'M{-RX*v:.1f} 6a{RX*v:.1f} {RY*v:.1f}').replace('a1.0 1.0 0 1 0 -2.0 0Z', f'a{RX*v:.1f} {RY*v:.1f} 0 1 0 {-2*RX*v:.1f} 0Z').replace(' 0 1 0 2.0 0', f' 0 1 0 {2*RX*v:.1f} 0'), BL, 4*(1-v)+1.2)
    return s


def tasse(t, k):
    """Repère : centre du bord, échelle 1 au plan 2."""
    corps = f'M{-RX} 0C{-RX+4} 150 -210 286 -140 300Q0 326 140 300C210 286 {RX-4} 150 {RX} 0Z'
    s = tr('M296 72C420 34 452 120 392 182C352 222 290 226 254 208', OM, 40)+tr('M296 68C414 34 442 118 384 176C348 212 290 218 254 202', CR, 27)
    s += el(0, 304, 150, 34, OM)+p(corps, CR)
    s += clip(corps, p(f'M90 -20C150 120 120 240 40 320H400V-20Z', OM)+p(f'M{-RX-10} 128Q0 300 {RX+10} 128V160Q0 334 {-RX-10} 160Z', BL)+p(f'M{-RX-10} 172Q0 346 {RX+10} 172V180Q0 354 {-RX-10} 180Z', BL)
              + clip(f'M90 -20C150 120 120 240 40 320H400V-20Z', p(f'M{-RX-10} 128Q0 300 {RX+10} 128V160Q0 334 {-RX-10} 160Z', BM)+p(f'M{-RX-10} 172Q0 346 {RX+10} 172V180Q0 354 {-RX-10} 180Z', BM)))
    s += el(0, 0, RX, RY, CR)
    ix, iy = RX-20, RY-9; dedans = f'M{-ix} 0a{ix} {iy} 0 1 0 {2*ix} 0a{ix} {iy} 0 1 0 {-2*ix} 0Z'
    s += clip(dedans, el(0, 0, ix, iy, OM)+el(0, mix(6, 15, k), ix-3, iy-2, '#5b3a30')+el(0, mix(8, 18, k), ix-5, iy-3, NO)+reflet(t, k))
    return s+gens(t, k, False)


def immeubles():
    r = random.Random(11); s = ''; x = -60
    for i, (w, h, c) in enumerate(((190, 430, BF), (170, 520, BN), (150, 380, BF), (210, 330, BN), (160, 300, BF), (190, 390, BN), (170, 500, BF), (200, 420, BN))):
        y = 900-h; s += p(f'M{x} 950V{y}L{x+22} {y-58}H{x+w-22}L{x+w} {y}V950Z', c)+p(f'M{x+w*.62} {y-50}v-48h30v48Z', c)+tr(f'M{x} {y}H{x+w}', BL if c == BF else BM, 4)
        for a in range(3):
            for b in range(4):
                X, Y = x+22+a*(w-44)/3, y+34+b*84
                s += p(f'M{X:.0f} {Y}h{(w-44)/3-16:.0f}v52h-{(w-44)/3-16:.0f}Z', CR if r.random() < .27 else (BM if c == BF else BF))
        x += w-4
    return s


def store(t):
    s = p('M-20 -20H1100V150H-20Z', RO); b = 10*S(1.7*t); n = 9; w = 1120/n
    for i in range(n):
        x = -20+i*w; c = RO if i % 2 == 0 else CR; h = 60+b*.5*S(i*.9+2*t)
        s += p(f'M{x:.0f} -20H{x+w:.0f}V128H{x:.0f}Z', c)+p(f'M{x:.1f} 126H{x+w:.1f}V{126+h*.45:.1f}C{x+w:.1f} {126+h*1.25:.1f} {x:.1f} {126+h*1.25:.1f} {x:.1f} {126+h*.45:.1f}Z', RF if i % 2 == 0 else OM)
    return s


PEAU, PEAUO = '#ecbfa8', '#c98f7c'


def poing(col, bord):
    """Poing fermé posé sur la tranche, bras venant de la gauche ; (0, 0) : la table sous le poing."""
    s = p('M-480 -92L-92 -122L-74 -20L-480 96Z', col)+p('M-480 52L-82 -52L-74 -20L-480 96Z', bord)
    s += p('M-104 -128L-60 -130L-46 -12L-86 -8Z', CR)+p('M-90 -44L-50 -48L-46 -12L-86 -8Z', OM)
    s += p('M-58 -122C-30 -146 20 -150 52 -138L70 -100L66 -8C30 4 -20 2 -48 -14Z', PEAU)+p('M-48 -14C-20 2 30 4 66 -8L66 -34C20 -22 -24 -24 -52 -40Z', PEAUO)
    for i, (x, w) in enumerate(((34, 58), (38, 60), (35, 57), (28, 50))):                                   # quatre doigts repliés
        y = -119+i*30; s += p(f'M{x-26} {y-14}H{x+w-18}a15 15 0 0 1 0 29H{x-26}a14.5 14.5 0 0 1 0 -29Z', PEAUO)+p(f'M{x-26} {y-14}H{x+w-18}a13 12 0 0 1 0 24H{x-26}a12 12 0 0 1 0 -24Z', PEAU)
    s += p('M-52 -118C-20 -150 30 -156 60 -140C76 -130 70 -112 52 -114C24 -118 10 -108 -6 -92Z', PEAU)+tr('M52 -114C24 -118 10 -108 -6 -92', PEAUO, 5)
    return s


def frappe(t, c, haut=150):
    """Le bras se lève puis tombe ; petit rebond."""
    u = t-c; m = rampe(c-.42, c-.12, t)*(1-(_f(c-.12, c, t))**2.2)
    return haut*m+(14*math.exp(-9*u)*abs(S(17*u)) if u > 0 else 0)


def dessin_tasse(t):
    k = douce(1.18, 2.12, t); Z = zoom(4.2, .88, k)*(1-.02*t/2 if t < 1.18 else 1-.02*1.18/2*(1-k)); yr = mix(735, 622, k)
    tremble = sum(amorti(t-c, 9, 9, 48) for c in COUP)
    s = fond(BM)
    s += p('M-10 -10H1100V1400H-10Z', BF, op=.55*k)
    s += el(540, mix(420, 372, k), mix(255, 170, k), mix(255, 170, k), CR)
    for i, (x, y, w) in enumerate(((170, 250, 210), (900, 470, 260), (760, 200, 150))):                        # nuages lents devant la lune
        X = x+16*t; s += p(f'M{X-w} {y}Q{X-w*.5:.0f} {y-26} {X} {y-14}Q{X+w*.6:.0f} {y-30} {X+w} {y}Q{X:.0f} {y+12} {X-w} {y}Z', BF, op=1)
    s += g(f'translate({540-540*mix(1.25, 1, k):.1f} {mix(470, 0, k):.1f}) scale({mix(1.25, 1, k):.3f})', immeubles())
    # la table et la soucoupe
    f = lambda q: g(f'translate(540 {yr+RY*Z+tremble*.5:.2f}) scale({Z:.4f})', q)
    tb = el(0, 352, 640, 226, NO)+el(0, 334, 640, 226, BL)+el(0, 334, 606, 208, 'none', BM, 5)
    tb += g('translate(70 0)', el(0, 330, 372, 92, BF))+el(0, 312, 372, 92, OM)+el(0, 304, 372, 92, CR)+el(0, 304, 318, 74, 'none', BL, 7)+el(30, 312, 176, 42, OM)
    s += f(tb)
    s += f(tasse(t, k))+f(gens(t, k, True))
    e = sort(1.7, 2.2, t); d = sort(1.95, 2.45, t)
    hg, hd = frappe(t, COUP[0]), frappe(t, COUP[1])
    if e > 0: s += el(158, 1066, 120*(1-hg/420), 22, BF, op=.9*e)+g(f'translate({mix(-260, 158, e):.1f} {1066-hg:.1f}) rotate({-hg*.10:.1f})', poing(BN, '#0a1a2c'))
    if d > 0: s += el(930, 1066, 120*(1-hd/420), 22, BF, op=.9*d)+g(f'translate({mix(1340, 930, d):.1f} {1066-hd:.1f}) scale(-1 1) rotate({-hd*.10:.1f})', poing(NO, '#38303a'))
    if k > 0: s += g(f'translate(0 {mix(-260, 0, sort(1.45, 2.15, t)):.1f})', store(t))
    return s


# ------------------------------------------------------------ 15 : le drap est un champ de bataille
CHUTE = 1.2
def cime(x, c, w, q=1.75): return math.exp(-abs((x-c)/w)**q)


def drap(x, t, pieds=1.):
    a = 1-sort(CHUTE, CHUTE+.34, t); u = t-CHUTE-.2; a += amorti(u, .07, 7, 20) if u > 0 else 0
    pr = rampe(CHUTE-.22, CHUTE, t)*(1-_f(CHUTE, CHUTE+.1, t))
    h = a*(430*cime(x, 330+8*S(1.5*t), 200)+(560+26*pr)*cime(x, 748+6*S(1.2*t+1), 225))+16*S(x/130+.6)
    b = 1-a; o = 9*S(11*t)*rampe(CHUTE+.35, CHUTE+.5, t)
    h += b*(pieds*(118*cime(x-o, 452, 62, 2.6)+124*cime(x-o, 622, 62, 2.6))+34*cime(x, 540, 330, 4))
    return 905-h


def paris_nuit():
    """Ce qu'on voit par la fenêtre de l'hôpital : les toits et la tour. Même dessin aux plans 14, 15 et 16."""
    s = p('M443 700C452 590 458 520 461 440L464 392L467 440C470 520 476 590 485 700Z', '#2d5f8e')+p('M437 604H491V612H437ZM450 520H478V527H450Z', '#2d5f8e')+tr('M464 394V372', '#2d5f8e', 4); r = random.Random(12); x = 322
    while x < 760: w = r.choice((44, 58, 70)); h = r.choice((60, 84, 108)); s += p(f'M{x} 710V{690-h}l8 -16H{x+w-8}l8 16V710Z', BF)+p(f'M{x+w*.6:.0f} {676-h}v-18h10v18Z', BF)+''.join(p(f'M{x+9+q*18} {702-h+j*26}h8v12h-8Z', '#ffeec4' if r.random() < .35 else BN) for q in range(int((w-12)//18)) for j in range(int(h//30))); x += w
    return s


_P14 = bez('M-10 1046C160 1004 330 1030 520 1020C740 1008 900 1036 1100 1010', 60)
def plat14(x): return float(np.interp(x, _P14[:, 0], _P14[:, 1]))
def dep_(y, s): return f'<g transform="translate(0 {y:.1f})">{s}</g>'
drap_ = drap


def dessin_drap(t, pieds=1., fond_='', lit_='', chute_=True):
    s = fond(BM)+p('M-10 -10H760L250 1000H-10Z', BL)                                              # lumière de la lampe, en biais
    s += p('M-10 560H1100V572H-10Z', BF)
    # haute fenêtre d'hôpital
    X, Y, L, HH = 330, 60, 420, 640
    s += p(f'M{X-18} {Y+HH}V{Y+190}C{X-18} {Y-70} {X+L+18} {Y-70} {X+L+18} {Y+190}V{Y+HH}Z', CR)
    v = f'M{X} {Y+HH}V{Y+190}C{X} {Y-46} {X+L} {Y-46} {X+L} {Y+190}V{Y+HH}Z'
    s += clip(v, fond(BN)+el(622+5*t, 235-4*t, 82, 82, CR)+p(f'M{420+22*t:.0f} 268q60 -26 120 -10q70 -24 150 8q-130 22 -270 2Z', BF)+paris_nuit())
    s += tr(f'M{X+L/2} {Y+4}V{Y+HH}M{X} {Y+190}H{X+L}M{X} {Y+400}H{X+L}', CR, 13)
    s += p(f'M{X-46} {Y+HH}H{X+L+46}V{Y+HH+26}H{X-46}Z', CR)+p(f'M{X-34} {Y+HH+26}H{X+L+34}V{Y+HH+38}H{X-34}Z', BF)
    s += fond_
    if OPT.get('15') == 'mur': return s
    if '15' in OPT: s = ''
    # pied du lit en fer, feuille de température
    re_ = OPT.get('drap', 1); drap = (lambda x, t, pieds=1.: drap_(x, t, pieds)) if re_ >= 1 else (lambda x, t, pieds=1.: mix(plat14(x), drap_(x, t, pieds), re_)); fer = s; s = ''
    s += tr('M140 940V500Q140 452 190 452H890Q940 452 940 500V940', NO, 24)+tr('M140 560H940', NO, 13)
    s += ''.join(tr(f'M{x} 560V930', NO, 11) for x in range(240, 900, 100))+el(140, 452, 22, 22, NO)+el(940, 452, 22, 22, NO)
    s = fer+g(f'translate(0 {620*(1-re_)**1.4:.1f})', s)+lit_
    if re_ < 1: s += '<!--eux--><!--colonne-->'
    # le drap
    xs = list(range(-20, 1101, 12)); prof = [(x, drap(x, t, pieds)) for x in xs]; bas = [(1100, 1400), (-20, 1400)]
    d = poly(prof+bas); s += p(d, CR); a = max(0, 1-_f(CHUTE, CHUTE+.34, t))
    o = ''
    for c, w, dv in ((330, 1.0, 150), (748, 1.15, 190)):                                           # versant à l'ombre
        y0 = drap(c, t)
        for x, l in ((c, 1),):
            o += p(f'M{c} {y0-6:.0f}C{c+40} {mix(1000, y0+150, a):.0f} {c-46} {mix(1060, y0+300, a):.0f} {c+34} {mix(1180, y0+470, a):.0f}C{c+70} 1180 {c+20} 1290 {c+60} 1400H{c+dv+210}C{c+dv+60} 1250 {c+dv+90} 1100 {c+dv+42} {drap(c+dv+42, t):.0f}L{c+dv} {drap(c+dv, t)-30:.0f}L{c+dv*.5} {drap(c+dv*.5, t)-40:.0f}Z', teinte('#eadfc6', OM, a))
    pl = ''
    for c in (330, 748):
        y0 = drap(c, t)
        for dx, ex, l in ((-34, -150, .86), (-14, -64, 1.0), (24, 84, .8)):
            pl += tr(f'M{c+dx} {y0+58+abs(dx)*.8:.0f}Q{c+dx+ex*.18:.0f} {mix(1090, y0+260, a):.0f} {c+dx+ex:.0f} {mix(1240, y0+260+230*l, a):.0f}', '#b7a680' if dx > 0 else OM, 7)
    pl += tr(f'M-20 1130Q240 {1180+20*a:.0f} 470 1120M560 1210Q820 1160 1100 1230', OM, 8)
    s += clip(d, g('', o+pl, op=re_) if re_ < 1 else o+pl)
    # la couverture rabattue, tout devant
    q = 7*S(1.6*t); s += g(f'translate(0 {q+260*(1-re_):.1f})', p('M-20 1236Q300 1202 560 1234T1100 1224V1440H-20Z', BF)+p('M-20 1272Q300 1238 560 1270T1100 1260V1288Q820 1266 560 1298T-20 1300Z', CR))
    # la colonne : le porte-drapeau arrive au sommet
    n = 11; pas = 78; devant = s; s = ''
    for i in range(n):
        x0 = 640-i*pas; v = 86; x = x0+v*min(t, CHUTE); u = t-CHUTE-.012*i
        if u <= 0:
            y = drap(x, t); pe = math.degrees(math.atan2(drap(x+14, t)-drap(x-14, t), 28)); s += g(f'translate({x:.1f} {y+5:.1f}) rotate({pe*.28:.1f}) scale(1.02)', soldat(x*.86, drapeau=i == 0)+(g('translate(21 -166)', etoffe(t)) if i == 0 else ''))
        else:
            q = random.Random(i*7+1); vx = q.uniform(-150, 210); vy = -q.uniform(330, 620); w = q.uniform(240, 620)*q.choice((-1, 1))
            y = drap(x, CHUTE)+vy*u+1500*u*u; X = x+vx*u
            if y < 1500: s += g(f'translate({X:.1f} {y-50:.1f}) rotate({w*u:.1f}) translate(0 50) scale(1.02)', soldat(0, drapeau=i == 0, fige=.4+i+6*u)+(g('translate(21 -166)', etoffe(t)) if i == 0 else ''))
    if re_ < 1: return devant.replace('<!--colonne-->', dep_(360*(1-_f(.5, 1, re_))**1.3, s))                 # ils surgissent derrière la crête
    return devant+s


# ------------------------------------------------------------ 30 : le remorqueur tire la nuit
def remorqueur(t):
    """De face, 300 de large, origine à la flottaison."""
    s = p('M-34 -330H34L40 -196H-40Z', RO)+p('M-35 -330H35L37 -296H-37Z', NO)+p('M6 -296H37L40 -196H10Z', RF)
    s += p('M-98 -232H98V-118H-98Z', CR)+p('M40 -232H98V-118H40Z', OM)+p('M-112 -246H112V-228H-112Z', BN)
    s += ''.join(p(f'M{x} -212h44v52h-44Z', BN) for x in (-82, -22, 38))
    s += p('M-150 -128Q0 -160 150 -128Q150 -40 96 4H-96Q-150 -40 -150 -128Z', BF)+p('M0 -146Q80 -146 150 -128Q150 -40 96 4H0Z', BN)+tr('M-150 -128Q0 -160 150 -128', CR, 11)+tr('M0 -140V4', NO, 6)
    s += el(-98, -78, 25, 25, 'none', RO, 13)+el(98, -78, 25, 25, 'none', RO, 13)
    return s


def bardamu_dos(t):
    """De dos, sur le quai, mains dans les poches, 230 de haut."""
    v = 7*S(2.3*t)+4*S(5.1*t); h = 1.6*S(1.9*t)
    s = p('M-24 -64H-3L-5 -8H-22Z', NO)+p('M4 -64H25L23 -8H6Z', NO)+p('M-26 -10H-4V0H-29Z', NO)+p('M5 -10H27L30 0H5Z', NO)
    manteau = f'M-14 {-184-h:.1f}Q-46 {-180-h:.1f} -50 -156L-57 -100Q-56 -86 -44 -84L-46 -48Q{-10+v*.3:.1f} -38 {24+v*.6:.1f} -44L{50+v:.1f} -50L45 -84Q57 -88 57 -100L50 -156Q46 {-180-h:.1f} 14 {-184-h:.1f}Z'
    s += p(manteau, BL)+clip(manteau, p('M8 -200C22 -150 4 -100 16 -20H90V-200Z', BM)+tr('M-1 -108V-30', BF, 4)+tr('M-38 -150L-42 -92M38 -150L42 -92', BF, 4)+tr('M-16 -112H14', BF, 5))
    s += g(f'translate(0 {-h:.1f}) rotate({2*S(.9*t):.2f} 0 -186)', p('M-11 -202H11V-180H-11Z', PEAU)+p('M-17 -186Q0 -196 17 -186L14 -176Q0 -182 -14 -176Z', CR)
             + el(-22, -212, 5, 8, PEAU)+el(22, -212, 5, 8, PEAUO)+p('M-15 -196Q-24 -206 -22 -226Q-20 -240 -12 -243L-9 -249L-4 -245L1 -251L5 -245L11 -248L13 -242Q22 -236 22 -222Q23 -206 15 -196Q0 -190 -15 -196Z', NO))
    return s


def dessin_aube(t):
    k = _f(.2, 2.25, t); ouv = k*k*(3-2*k); j = rampe(.05, 2.0, t)
    ciel = CR; s = fond(ciel)
    for i, (x, y, w, h) in enumerate(((260, 150, 330, 15), (800, 235, 380, 17), (420, 330, 300, 13), (900, 400, 260, 11))):
        X = x+13*t; s += p(f'M{X-w} {y}Q{X} {y-h*2.4} {X+w} {y}Q{X} {y+h} {X-w} {y}Z', '#eba79b')
    if '30' in OPT: s = ''                                                                      # raccord 30-31 : ciel et soleil à part
    # l'autre rive
    r = random.Random(5); x = -30
    while x < 1100:
        w = r.choice((62, 78, 96)); h = r.choice((70, 96, 120, 148)); s += p(f'M{x} 640V{600-h}l12 -26H{x+w-12}l12 26V640Z', '#8fb2cd')+p(f'M{x+w*.6:.0f} {576-h}v-22h13v22Z', '#8fb2cd'); x += w
    sol = rampe(1.5, 3.1, t); s += '' if '30' in OPT else el(540, mix(905, 806, sol), 118, 118, RO)
    # la nuit : une toile accrochée au ciel, avalée par l'arche
    m = ouv**1.25; e = 1-m
    ht = mix(-160, 745, m**1.15); wt = mix(1050, 34, m**.8); wb = mix(1300, 170, sort(.2, 1.95, t))
    if k < 1:
        haut = []
        for i in range(25):
            f = i/12-1; pend = 150*m*(1-m)*4*(abs(f)**2.2)-46*math.sin(PI*min(1, m*1.2))*C(f*7+5*t); haut.append((540+f*wt, ht+pend*.9))
        cote = lambda sg: [(540+sg*(mix(wt, wb, q**2.1)+22*m*S(q*9-7*t+sg)), mix(ht+(haut[-1 if sg > 0 else 0][1]-ht), 860, q)) for q in [i/14 for i in range(1, 15)]]
        nu = poly(haut+cote(1)+cote(-1)[::-1]); s += p(nu, NO)
        plis = ''.join(tr(f'M{540+f*wt:.0f} {ht+30:.0f}C{540+f*wt*.9:.0f} {mix(ht, 860, .45):.0f} {540+f*mix(wb*.35, 120, m):.0f} {mix(ht, 860, .6):.0f} {540+f*110:.0f} 860', '#3a333c', 8, min(1, 3*m)) for f in (-.82, -.5, -.18, .2, .55, .86))
        q = random.Random(9); et = ''
        for _ in range(46):
            a, b = q.uniform(-1, 1), q.random(); y = mix(ht, 700, b); lar = mix(wt, wb*.6, b*b); rr = q.choice((2.6, 3.4, 4.6)); et += el(f'{540+a*lar*.93:.1f}', f'{y+60*m:.1f}', rr, rr, CR)
        s += clip(nu, plis+et)
    # l'eau
    eau = teinte(NO, '#a3c1d4', j); s += p('M-10 846H1100V1400H-10Z', eau)
    rr = random.Random(3)
    for i in range(54):
        f = (i+rr.random())/54; y = 862+520*f**1.4; w = (24+130*f)*(1+.25*S(2.1*t+i)); c = rr.random(); lar = 130+190*f; x = 540+rr.uniform(-lar, lar) if c < .55 else rr.uniform(-20, 1100)
        col = teinte(NO, (RO if rr.random() < .45 else CR) if c < .55 else BL, j if c >= .55 else rampe(1.1, 2.4, t)); s += tr(f'M{x-w/2+9*S(1.3*t+i):.0f} {y:.0f}h{w:.0f}', col, 4+6*f)
    # la toile sur l'eau, derrière le bateau
    a = douce(-1.1, 3.9, t); y1 = mix(905, 1150, a); z = mix(.42, 1.12, a); fin = rampe(2.15, 3.2, t); y0 = mix(846, y1-95*z, fin); w0 = mix(165, 60, fin)
    g_, d_ = [], []
    for i in range(16):
        q = i/15; y = mix(y0, y1-20*z, q); w = mix(w0, 78*z, q**.8)+15*S(q*8-5*t)*q*(1-q)*4; dx = 12*S(q*5-3*t)*(1-q)
        g_.append((540-w+dx, y)); d_.append((540+w+dx, y))
    s += p(poly(g_+d_[::-1]), NO)+''.join(fil([(mix(g_[i][0], d_[i][0], f), g_[i][1]) for i in range(16)], '#3a333c', 6) for f in (.3, .55, .78))
    # le pont : une grande arche, deux amorces
    pf = teinte(NO, BF, j); pl = teinte(NO, BM, j)
    arche = 'M-20 590H1100V880H1020C1015 760 1010 735 1100 700V880H846C846 600 234 600 234 880H60C65 740 60 715 -20 700Z'
    arche = 'M-20 590H1100V872H1010C1010 790 1040 740 1110 712V872H838C838 596 242 596 242 872H70C70 790 40 740 -20 712Z'
    pont = 'M-20 588H1100V716C1040 742 1004 800 1004 874H846C846 596 234 596 234 874H76C76 800 40 742 -20 716Z'
    s += p(pont, pf)+p('M-20 588H1100V612H-20Z', pl)+p('M-20 560H1100V574H-20Z', pf)+''.join(p(f'M{x} 566h12v30h-12Z', pf) for x in range(-10, 1100, 38))
    s += tr('M234 874C234 596 846 596 846 874', pl, 15)
    for x in (160, 920): s += p(f'M{x-9} 588V404h18V588Z', pf)+el(x, 384, 27, 27, teinte(CR, pf, rampe(1.5, 1.9, t)))+p(f'M{x-20} 356h40l-20 -22Z', pf)
    # le bateau
    tang = 1.6*S(2.4*t); mo = 5*S(2.9*t)*z
    for sg in (-1, 1): s += p(f'M{540+sg*96*z:.0f} {y1-10*z:.0f}Q{540+sg*190*z:.0f} {y1+6*z+mo:.0f} {540+sg*(300+16*S(6*t))*z:.0f} {y1+66*z:.0f}Q{540+sg*170*z:.0f} {y1+44*z:.0f} {540+sg*30*z:.0f} {y1+26*z:.0f}Z', teinte(NO, CR, j))
    for i in range(9):                                                                              # fumée : part de la cheminée, file vers l'arrière
        u = (t*.75+i/9) % 1; X = 540+(34+150*u)*u*z+16*S(5*u+i); Y = y1-(330+250*u)*z; s += el(f'{X:.1f}', f'{Y:.1f}', f'{(16+52*u)*z*(1-u**4):.1f}', f'{(14+42*u)*z*(1-u**4):.1f}', teinte(NO, '#dfe6e6', j*.95))
    s += g(f'translate(540 {y1+mo*.6:.1f}) rotate({tang:.2f}) scale({z:.3f})', remorqueur(t) if j > .995 else teinter_nuit(remorqueur(t), j))
    s += g(f'translate(540 {y1-268*z+mo*.6:.1f})', el(0, 0, 15*z+3, 15*z+3, CR)+(el(0, 0, 34*z+8+2*S(9*t), 34*z+8+2*S(9*t), CR, op=.28*(1-j)) if j < 1 else ''))
    # le quai, et lui
    s += p('M1100 940L700 1400H1100Z', teinte(NO, '#2a2730', j))+p('M1100 940L700 1400H748L1100 994Z', teinte(NO, OM, j))
    s += g('translate(945 1262) scale(1.22)', (bardamu_dos(t) if j > .995 else teinter_nuit(bardamu_dos(t), j)))
    return s


def teinter_nuit(s, j): return re.sub(r'#[0-9a-f]{6}', lambda m: teinte(NO, m[0], j), s)


SCENES = {'tasse': (dessin_tasse, 3.6), 'drap': (dessin_drap, 2.0), 'aube': (dessin_aube, 3.4)}
if __name__ == '__main__':
    A = sys.argv[1:]; noms = [a for a in A if a in SCENES] or list(SCENES); T = [float(a) for a in A if a not in SCENES]
    for n in noms:
        f, d = SCENES[n]; rendre(f, f'out/celine-{n}', 0, d, instants=T or None)
