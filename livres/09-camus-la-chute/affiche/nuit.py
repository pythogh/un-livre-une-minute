"""Livre 9 · l'eau (18, 19, 31), la fenêtre (22), Amsterdam (23), les éléments du bar, le placard et le tableau (25, 26)."""
from commun import *
from commun import _f

# ------------------------------------------------------------ 13, 14 : les deux sourires deviennent l'arche et son reflet, puis le pont entier. Arche centrale en (540, 700)
# ------------------------------------------------------------ 15 à 17, 20, 21, 30 : sur le trottoir. Réverbère en 700, elle en 850
KC = .43
def xc(t):
    """Où il est. Il s'approche, hésite, passe, puis s'arrête net."""
    a = 90+205*(max(0, min(t, 34.55))-32.0); 
    if t > 34.0: u = min(t, 34.75)-34.0; a = 90+205*2.0+205*(u-u*u/1.5)
    b = a; 
    if t > 35.55: u = t-35.55; b = a+(226*u-226*.35*(1-math.exp(-u/.35)))
    if t > 39.25: u = min(t-39.25, .5); b = a+226*3.7-226*.35+226*(u-u*u)
    return b
def allure(t): x = xc(t); return (x-90)/(472*KC)*2*PI, (t < 34.7 or 35.55 < t < 39.7)
def lui(t, x=None, detail='#2c2523'):
    x = xc(t) if x is None else x; ph, va = allure(t); y = SOL+62
    return el(x, y+2, 80, 12, NN, op=.8)+mets(x, y, KC, profil(ph if va else None, lum=RO, detail=detail, pan=9*S(t*2.1), tete=1.2*S(t*1.5)))


# ------------------------------------------------------------ 18, 19 : l'eau vue d'en haut, un seul rond ; 31 : l'eau lisse
def anneau(x, y, r, e, c, ap=.66, t=0, op=1):
    """Un rond un peu irrégulier, plein puis délié."""
    if e < .4 or r < 2: return ''
    P = lambda R, d: [(x+(R+R*.012*S(5*a+t*2+d))*C(a), y+ap*(R+R*.012*S(4*a-t*1.6+d))*S(a)) for a in [i*PI/36 for i in range(72)]]
    return pair(poly(P(r+e/2, 0))+poly(P(r-e/2, .5)), c, op=op)
RX, RY, T0 = 540, 600, 39.62
def lueur(x, y, rx, ry, t, c, f, n=96):
    """La lumière du réverbère posée sur l'eau : un ovale dont le bord tremble."""
    return p(poly([(x+rx*C(a)*(1+f*(.012*S(3*a+t*2.4)+.007*S(5*a-t*3.1))), y+ry*S(a)*(1+f*(.014*S(2*a-t*2.1)+.007*S(5*a+t*2.7)))) for a in [2*PI*i/n for i in range(n)]]), c)
def scene_eau(t):
    """18 : coupe nette sur le bruit. 19 : le rond s'en va, le noir revient."""
    u = max(0, t-T0); calme = rampe(41.9, 43.2, t); s = fond('#221b1a')
    s += eau(-20, 1400, t*(1-.4*calme), ('#292220', ED, '#191413', '#261f1e'), 11, 120, amp=16*(1-.7*calme), w=(5, 8), l=(90, 170))
    f = 1+3.2*math.exp(-u*.9)*min(1, u*4)*(1-calme)
    lu = 1-rampe(42.2, 43.2, t); L = lambda c: teinte('#221b1a', c, lu); f = min(f, 2.6)
    s += lueur(560, 610, 500, 372, t, L(RN), f)+lueur(556, 600, 372, 270, t+.5, L(RF), f)+lueur(550, 592, 238, 168, t+1.1, L(RO), f)
    s += eau(260, 960, t*(1-.4*calme), ('#221b1a', L('#5a210d'), '#1a1311'), 12, 40, x0=180, x1=940, amp=14, w=(4, 7), l=(70, 150))
    for i in range(6):
        v = u-i*.24; 
        if v <= 0: continue
        r = 330*v**.80; e = (30-3*i)*math.exp(-v*.52)*(1-.0*calme); s += anneau(RX, RY, r+e*.7, e*.8, NN, t=t+i)+anneau(RX, RY, r, e, (PA, NN, PA, NN, EC, NN)[i], t=t+i)
    # au premier plan, la pierre du parapet : on regarde depuis le pont
    s += p('M-20 1236L1100 1150V1400H-20Z', '#050303')+p('M-20 1252L1100 1166V1400H-20Z', L('#4a3029'))+tr('M-20 1254L1100 1168', L(RO), 6)+''.join(tr(f'M{x} {1254-(x+20)*.0768:.0f}L{x-46} 1400', '#1a1210', 6) for x in (150, 470, 800, 1090))
    if u < .8: k = S(PI*min(1, u/.62)); s += ''.join(p(forme([(RX+dx*(.4+u*1.5)-5, RY-h*k), (RX+dx*(.4+u*1.5), RY-h*k-14*k), (RX+dx*(.4+u*1.5)+5, RY-h*k), (RX+dx*(.4+u*1.5), RY-h*k+8*k)]), EC) for dx, h in ((-70, 120), (-34, 190), (6, 240), (44, 170), (82, 110)) if u < .62)
    return s+p('M-10 -10H1100V1400H-10Z', '#0f0b0a', op=rampe(42.5, 43.35, t))
# ------------------------------------------------------------ 22 : sa fenêtre, et la flaque
FX, FY = 640, 470
def scene_fenetre(t):
    al = rampe(48.66, 48.74, t)*(1-rampe(50.02, 50.10, t)); s = fond('#1a1514'); lum = teinte('#211b1a', RC, al); mur = '#292220'
    s += rect(-40, -200, 1160, 1190, mur)+''.join(rect(-40, y, 1160, 12, ED)+rect(-40, y+12, 1160, 5, NN) for y in (108, 640))+''.join(tr(f'M-40 {y}H1120', '#241e1c', 4) for y in range(-160, 980, 44))
    for i, x in enumerate((130, 385, 640, 895)):
        for j, y in enumerate((-60, FY-90, 800)):
            on = (x, j) == (640, 1); h = 250 if j < 2 else 190
            s += rect(x-84, y-20, 168, h+30, EF if on and al > .5 else ED)+rect(x-66, y, 132, h, lum if on else '#1c1615')
            if on:
                s += clip(f'M{x-66} {y}h132v{h}h-132Z', (p(f'M{x-66} {y}h132v60l-132 90Z', PA, op=.55*al) if al else '')+mets(x+34-26*rampe(48.6, 49.6, t), y+h+230, .92, clamence(lum=None, detail=None, ruban=None, c=NN if al else '#191413', tete=2*S(t*2), souffle=3*S(t*2.4))))
                s += p(f'M{x-66} {y}h34Q{x-26} {y+130} {x-54} {y+h}h-12Z', RO if al > .5 else '#241d1c')+p(f'M{x+66} {y}h-34Q{x+26} {y+130} {x+54} {y+h}h12Z', RO if al > .5 else '#241d1c')
            s += tr(f'M{x} {y}V{y+h}M{x-66} {y+76}H{x+66}', EF if on and al > .5 else ED, 8)
            if j < 2: s += rect(x-92, y+h-62, 184, 6, NN)+''.join(rect(x-88+k*16, y+h-60, 5, 60, NN) for k in range(12))+rect(x-96, y+h-2, 192, 14, EF)
    s += rect(-40, 985, 1160, 26, EF)+rect(-40, 1008, 1160, 8, NN)+rect(-40, 1014, 1160, 700, '#201a19')
    r = random.Random(2)
    for j in range(9):
        for i in range(16): x = i*78-40+38*(j % 2); y = 1026+j*40+j*j*1.4; s += p(f'M{x} {y}q36 -9 70 0v{26+j*2}q-36 7 -70 0Z', r.choice(('#241e1c', '#27201e', '#221c1b')))
    fl = forme([(60, 1190), (180, 1106), (420, 1078), (700, 1070), (930, 1108), (1010, 1180), (900, 1268), (640, 1306), (330, 1300), (130, 1262)]); e = '#191413'
    o = p(fl, e)+(dep(0, 0, reflet(FX, 1086, 1310, 118, t, RO, 21, 19, .8, al)+reflet(FX, 1092, 1300, 60, t+1, RC, 22, 27, .8, al)) if al else '')
    o += tr('M150 1150Q300 1100 420 1104M780 1290Q900 1262 960 1210', EF, 5)
    s += clip(fl, o)+tr(fl, EF, 4)
    return cam(540, 640, 1+.035*(t-48.45), s)


# ------------------------------------------------------------ 23 : Amsterdam, un quai, des maisons à pignon, un canal
QUAI, XB, BW, BH = 985, 2700, 200, 252                                 # le pied des maisons ; la vitrine du bar : centre, largeur, hauteur
def pignon(x, l, h, c, c2, forme_, r, bar=False):
    """Une maison étroite. forme_ : 0 à gradins, 1 en cou, 2 en cloche."""
    y = QUAI-h; m = x+l/2; q = l/2
    if forme_ == 0: d = f'M{x} {QUAI}V{y}'+''.join(f'h{q*.21:.0f}v-34' for _ in range(4))+f'H{m+q*.16:.0f}'+''.join(f'v34h{q*.21:.0f}' for _ in range(4))+f'H{x+l}V{QUAI}Z'
    elif forme_ == 1: d = f'M{x} {QUAI}V{y}C{x+q*.35:.0f} {y} {x+q*.45:.0f} {y-40} {x+q*.45:.0f} {y-104}H{x+l-q*.45:.0f}C{x+l-q*.45:.0f} {y-40} {x+l-q*.35:.0f} {y} {x+l} {y}V{QUAI}Z M{x+q*.36:.0f} {y-104}L{m:.0f} {y-150}L{x+l-q*.36:.0f} {y-104}Z'
    else: d = f'M{x} {QUAI}V{y}C{x+q*.5:.0f} {y-6} {x+q*.4:.0f} {y-70} {x+q*.6:.0f} {y-110}Q{m:.0f} {y-166} {x+l-q*.6:.0f} {y-110}C{x+l-q*.4:.0f} {y-70} {x+l-q*.5:.0f} {y-6} {x+l} {y}V{QUAI}Z'
    s = p(d, c)+clip(d, rect(x+l-14, y-200, 14, h+220, c2))+tr(f'M{m:.0f} {y-62}V{y-40}', NN, 5)+rect(m-3, y-66, 40, 6, NN)+el(m, y-20, 11, 14, r.choice((RC, '#0f0b0a')))+rect(x, y+6, l, 6, c2)
    n = 2 if l < 180 else 3; w = l/n; j = 0
    while y+40+j*118 < QUAI-(330 if bar else 210):
        for i in range(n):
            X, Y = x+w*(i+.5), y+40+j*118; on = r.random() < .34; s += rect(X-23, Y-4, 46, 82, c2)+rect(X-18, Y, 36, 72, r.choice((RC, PA, RO)) if on else '#0f0b0a')+tr(f'M{X} {Y}V{Y+72}M{X-18} {Y+26}H{X+18}', c2, 4)+rect(X-26, Y+76, 52, 6, EC if on else c2)
        j += 1
    if not bar: s += rect(x+16, QUAI-122, 48, 122, c2)+rect(x+22, QUAI-116, 36, 116, '#0f0b0a')+rect(x+22, QUAI-140, 36, 18, RC)+rect(x+84, QUAI-112, l-104, 66, c2)+rect(x+90, QUAI-106, l-116, 54, r.choice(('#0f0b0a', RF)))+rect(x+10, QUAI-12, 62, 12, EF)
    return s
def _quai():
    r = random.Random(14); x = 1290; s = ''; L = [(168, 560, RN, NN, 2), (190, 690, '#3a2c26', '#241a16', 0), (150, 600, RF, '#5d230b', 1), (206, 520, '#4a3029', '#2a1a15', 2), (178, 660, '#2c211d', '#1a1210', 1), (160, 580, '#7a2f0e', '#4a1c0a', 0), (198, 640, '#3a2c26', '#241a16', 1), (320, 600, '#2f1a13', '#1a0f0b', 0), (170, 700, RF, '#5d230b', 2), (188, 560, '#3a2c26', '#241a16', 1), (176, 650, RN, NN, 0), (200, 600, '#4a3029', '#2a1a15', 2)]
    for l, h, c, c2, f in L:
        if l == 320: x = XB-160
        s += pignon(x, l, h, c, c2, f, r, l == 320); x += l
    return s
MAISONS = _quai()
def quai(t):
    """Le quai d'Amsterdam, la nuit : les maisons, l'eau qui les renvoie, une péniche, des vélos."""
    s = rect(1280, QUAI, 2400, 34, EF)+rect(1280, QUAI, 2400, 6, EC, op=.5)+rect(1280, QUAI+34, 2400, 700, '#140e0d')
    s += clip(f'M1280 {QUAI+34}H3680V1420H1280Z', g(f'translate({5*S(t*1.9):.1f} {QUAI+34}) scale(1 -.52) translate(0 {-QUAI})', MAISONS, .42))+eau(QUAI+52, 1400, t, ('#140e0d', '#1f1512', '#0f0b0a', '#3a2016'), 9, 110, x0=1280, x1=3560, amp=12, w=(5, 10), l=(80, 230))
    s += MAISONS+rect(1280, QUAI-4, 2400, 8, NN)
    for x in (1520, 2160, 3120):                                      # les arbres du quai, sans feuilles, et leurs bornes
        s += tr(f'M{x} {QUAI+4}V{QUAI-250}M{x} {QUAI-150}L{x-66} {QUAI-290}M{x} {QUAI-190}L{x+58} {QUAI-330}M{x} {QUAI-240}L{x-24} {QUAI-380}M{x+30} {QUAI-262}L{x+84} {QUAI-296}M{x-36} {QUAI-226}L{x-84} {QUAI-240}', NN, 10)
    for x in range(1330, 3600, 150): s += rect(x-5, QUAI-34, 10, 38, NN)+el(x, QUAI-36, 8, 8, NN)
    for x in (1900, 2950): s += el(x-34, QUAI-26, 27, 27, 'none', NN, 5)+el(x+34, QUAI-26, 27, 27, 'none', NN, 5)+tr(f'M{x-34} {QUAI-26}L{x-12} {QUAI-66}H{x+24}L{x+34} {QUAI-26}M{x-12} {QUAI-66}L{x+2} {QUAI-26}L{x+24} {QUAI-66}L{x+20} {QUAI-82}H{x+36}M{x-20} {QUAI-72}H{x-4}', NN, 5)
    b = 4*S(t*1.6); s += dep(0, b, p(f'M1980 {QUAI+96}H2420Q2440 {QUAI+150} 2380 {QUAI+168}H2030Q1970 {QUAI+150} 1980 {QUAI+96}Z', NN)+tr(f'M1984 {QUAI+98}H2418', RO, 6)+rect(2060, QUAI+54, 220, 44, RN)+rect(2050, QUAI+46, 240, 10, EC)+''.join(rect(2076+i*50, QUAI+64, 32, 22, PA if i != 2 else RC) for i in range(4))+rect(2340, QUAI+20, 8, 78, NN))
    return s
def vitrine(t, im):
    """La devanture du bar, au rez-de-chaussée ; im : ce qu'on voit derrière la vitre."""
    x0, y0 = XB-BW/2, QUAI-26-BH; s = rect(XB-150, y0-34, 300, BH+60, '#0b0706')+rect(XB-150, y0-40, 300, 14, RF)+rect(x0-9, y0-9, BW+18, BH+18, RF)
    s += clip(f'M{x0} {y0}h{BW}v{BH}h{-BW}Z', im)+rect(XB+150-8, y0-70, 8, 60, NN)
    return s+tr(f'M{XB+142} {y0-66}h46', NN, 6)+el(XB+188, y0-36, 24, 24, RO)+p(f'M{XB+178} {y0-48}h20l-5 14h-10ZM{XB+186} {y0-34}h4v10h5v4h-14v-4h5Z', PA)
def scene_depart(t, paris, bar):
    """22 → 23 → 24 : la fenêtre s'éteint, la caméra file le long des façades. Paris finit, Amsterdam commence ; elle entre par la vitrine du bar."""
    q = rampe(50.15, 52.2, t); X = (XB-540)*q; v = rampe(51.75, 53.1, t); k = BW/1080; yb = QUAI-26-BH/2; Z = zoom(1, 1/k, v); s = fond('#120d0c')
    if X < 1240: s += dep(-X, 0, clip('M-60 -20H1180V1400H-60Z', paris(t))+p('M1180 -20H1290V1400H1180Z', '#0b0807')+rect(1100, 985, 200, 30, EF))
    if X > 180:
        w = quai(t)+vitrine(t, mets(XB-540*k, yb-640*k, k, bar(t)))
        s += g(f'translate({540 if v > 0 and X >= XB-541 else XB-X:.1f} {mix(yb, 640, v):.1f}) scale({Z:.4f}) translate({-XB} {-yb:.1f})', p('M1290 -20H3700V1400H1290Z', '#120d0c')+el(1640, 210, 54, 54, EC)+el(1662, 198, 46, 46, '#120d0c')+w)
    return s
# ------------------------------------------------------------ 24, 27 à 29 : le bar. Lampe (540, 250), table à y = 905, chaise vide au premier plan
CAD = (120, 238, 232, 290)                                             # au mur, le rectangle clair d'un tableau absent
def mur_bar(): 
    s = rect(-200, -300, 1500, 1200, EF)+''.join(rect(-200+i*75, -300, 71, 1200, '#443a36' if i % 3 else '#3c332f') for i in range(20))+''.join(tr(f'M{-200+i*75+(i*31)%60} {(i*137)%700-60}v{60+(i*53)%90}', ED, 3) for i in range(20))
    s += rect(-200, 640, 1500, 16, ED)+rect(-200, 656, 1500, 400, ED)+''.join(rect(-190+i*150, 676, 130, 330, '#2e2724') for i in range(10))
    for y in (286, 430, 574):                                        # étagères du genièvre
        s += rect(742, y, 420, 13, NO)+rect(742, y+13, 420, 6, '#2c2523'); r = random.Random(y)
        for i in range(9): x = 754+i*37; h = r.uniform(62, 98); c = r.choice((NO, RF, ED, EC, RO, '#534741')); s += p(f'M{x} {y}V{y-h*.6:.0f}Q{x} {y-h*.72:.0f} {x+9} {y-h*.76:.0f}V{y-h:.0f}H{x+17}V{y-h*.76:.0f}Q{x+26} {y-h*.72:.0f} {x+26} {y-h*.6:.0f}V{y}Z', c)+rect(x+4, y-h*.42, 18, h*.2, PA if c in (NO, RF, ED) else NO)
    return s
MUR = mur_bar()
def cadre_vide(int_=None):
    x, y, w, h = CAD; return rect(x, y, w, h, PALE)+rect(x, y, 0, 0, '#94806b')+(clip(f'M{x} {y}h{w}v{h}h{-w}Z', int_) if int_ else '')+tr(f'M{x} {y}h{w}v{h}h{-w}Z', '#352d2a', 5)+el(x+w/2, y-13, 5, 5, NO)
def patron(t):
    a = 5*S(t*2.2); s = p(forme([(-40, 0, 1), (-52, -190), (-150, -238), (-196, -330), (-214, -470), (-220, -900, 1), (220, -900, 1), (214, -470), (196, -330), (150, -238), (52, -190), (40, 0, 1)]), NN)
    s = p(forme([(-250, 620, 1), (-246, 330), (-216, 190), (-120, 132), (-70, 108), (-74, 40), (-70, -30), (0, -66), (70, -30), (74, 40), (70, 108), (120, 132), (216, 190), (246, 330), (250, 620, 1)]), NN)+el(-76, 26, 13, 24, NN)+el(76, 26, 13, 24, NN)
    s += tr('M-150 158L120 470M150 158L-120 470', '#2d2624', 15)+tr('M-52 84Q0 100 52 84M-48 62Q0 76 48 62', '#2d2624', 5)
    return g(f'translate({905+a:.1f} 452) scale(.92)', s)
def verre(x, y, k=1, ni=1, t=0):
    b = 2.5*S(t*3+x); return mets(x, y, k, el(0, 4, 40, 9, NN, op=.5)+p('M-34 -108Q-36 -56 -8 -44V-8H8V-44Q36 -56 34 -108Z', EC, op=.55)+p(f'M-33 {-92+b:.1f}Q-30 -54 -8 -46H8Q30 -54 33 {-92-b:.1f}Z', RC)+p('M-26 -4Q0 -14 26 -4Q0 6 -26 -4Z', PA)+tr('M-34 -108Q-36 -56 -8 -44V-8M8 -8V-44Q36 -56 34 -108', PA, 4)+el(0, -108, 34, 7, 'none', PA, 4))
def lampe(a, tir=1):
    """Suspension ; a : angle en degrés autour du plafond."""
    return tr('M0 -700V-54', NN, 8)+p('M-18 -58H18L30 -34C84 -26 118 4 128 44H-128C-118 4 -84 -26 -30 -34Z', RO)+p('M-30 -34C-84 -26 -118 4 -128 44H-86C-76 6 -50 -22 -14 -34Z', RC)+p('M-128 44H128L122 56H-122Z', RF)+el(0, 58, 34, 20, PA)
def chaise(t):
    """La nôtre, vue de dos au premier plan, dans l'ombre."""
    return ''.join(tr('M318 1420C300 1240 330 1036 540 1030C750 1036 780 1240 762 1420', c, w)+tr('M402 1420C392 1270 420 1130 540 1126C660 1130 688 1270 678 1420', c, w*.62) for c, w in ((RF, 40), (NN, 30)))+tr('M352 1180C372 1096 440 1052 530 1046', RO, 5)
def scene_bar(t):
    """24, puis 27 et 28 : la même table. Il s'accuse tête basse, il se redresse pour juger."""
    fin = t > 60; ang = (1.6+2.6*rampe(63.5, 65, t))*S(t*1.5); a = math.radians(ang); lx, ly = 540-700*S(a)*.35, 250; d = 700*S(a)*1.3; s = MUR+cadre_vide()+patron(t)
    s += p(f'M{lx-120:.0f} {ly+56}L{lx-430-d:.0f} 905H{lx+430-d:.0f}L{lx+120:.0f} {ly+56}Z', RO, op=.46)+p(f'M{lx-60:.0f} {ly+56}L{lx-250-d:.0f} 905H{lx+250-d:.0f}L{lx+60:.0f} {ly+56}Z', RC, op=.34)
    s += rect(-200, 905, 1500, 900, '#231c1a')+''.join(tr(f'M{540+(i-6)*110} 905L{540+(i-6)*210} 1500', NN, 5) for i in range(13))+p('M500 960H580L600 1330L700 1400H380L480 1330Z', NN)
    bas = douce(63.9, 64.9, t)*(1-douce(65.35, 66.3, t)); haut = douce(65.35, 66.5, t); k = 1.68*(1+.16*haut)
    s += clip('M-200 -300H1300V955H-200Z', mets(540+4*S(t*1.1), 1262+44*bas+40*haut, k, clamence(lum=RC, dx=4, detail=None, souffle=3*S(t*2.7)+2*S(t*4.3), tete=.9*S(t*1.6)+5*bas, face=True)))
    s += el(540, 960, 560, 74, NN)+el(540, 946, 560, 74, RF)+el(540-d*.5, 944, 330, 42, RO)+tr('M-10 966Q540 1048 1090 966', RC, 5)+verre(410, 950, 1, 1, t)+verre(655, 990, 1.22, 1, t+2)
    v = _f(66.42, 66.94, t); v = v*v*v                                # la suspension balance vers nous et passe devant
    s += chaise(t)+g(f'translate({mix(lx, 540, v):.1f} {mix(ly, 700, v):.1f}) rotate({ang*(1-v):.2f}) scale({zoom(1, 17, v):.3f})', lampe(0))
    if not fin:
        q = sort(52.93, 53.95, t)
        if q < 1: return vers(540, 309, 540, 640, 1, zoom(40, 1, q), 1-q, s, ty=330)
        z = 1+.022*(t-53.95); v = douce(56.35, 57.05, t); return vers(CAD[0]+CAD[2]/2, CAD[1]+CAD[3]/2, 540, 640, z, zoom(1, 4.9, v), v, s)
    v = 1-douce(62.42, 63.2, t); z = 1+.03*_f(63, 66.4, t); return vers(CAD[0]+CAD[2]/2, CAD[1]+CAD[3]/2, 540, 640, z, zoom(1, 4.9, v), v, s)


# ------------------------------------------------------------ 25, 26 : le placard, et les juges à cheval (dessin original)
def cheval(c, c2, br=RO, t=0, j=0):
    n = 3.5*S(t*1.7+j*1.3); s = p(forme([(-150, 640, 1), (-170, 420), (-120, 300), (-40, 240), (20, 150), (70, 60), (110, 30), (150, 120), (150, 250), (110, 420), (120, 640, 1)]), c)
    t_ = p(forme([(70, 70), (84, -6), (110, -40), (118, -74, 1), (132, -36), (176, -6), (226, 60), (262, 116), (268, 150), (244, 172), (212, 166), (180, 140), (142, 132), (120, 150), (86, 140)]), c)
    t_ += p(forme([(66, 60), (74, -14), (106, -52), (96, 0), (92, 60), (60, 150), (10, 230), (-30, 262), (10, 170)]), c2)+el(166, 40, 8, 6, NN if c != NN and c2 != c else c)+(tr('M206 150L226 92L150 62L106 84M226 92L244 160M150 62L140 128', br, 9)+tr('M212 158C170 250 60 300 -30 330', br, 8) if br else '')
    return s+g(f'rotate({n:.2f} 90 120)', t_)
def juge(c, c2, coiffe, col=PA, t=0, j=0):
    b = 3*S(t*1.7+j*1.3+.8); s = p(forme([(-150, 640, 1), (-160, 380), (-140, 170), (-96, 84), (-40, 56), (40, 56), (84, 96), (110, 200), (150, 330), (120, 420), (110, 640, 1)]), c)
    if c2 != c: s += p('M20 62C50 180 70 330 40 640H-6C30 380 20 200 -14 62Z', c2)+p('M-52 66Q0 100 58 70L48 44H-44Z', col)
    s += p(forme([(-40, 60), (-46, 0), (-44, -44), (0, -64), (38, -44), (44, -14), (62, 8, 1), (46, 16), (44, 38), (24, 56), (10, 66)]), NN if c2 != c else c)
    H_ = {0: p(forme([(-78, -22), (-70, -92), (-10, -124), (66, -100), (84, -40), (50, -26), (0, -34), (-40, -14)]), coiffe), 1: p('M-52 -30L-62 -150H56L46 -30Z', coiffe)+p('M-60 -44H54V-18H-58Z', c2 if c2 != c else coiffe), 2: p(forme([(-120, -14), (-40, -34), (-44, -96), (0, -116), (42, -96), (44, -34), (120, -24), (60, -8), (-50, -2)]), coiffe), 3: p(forme([(-60, -14), (-66, -76), (0, -108), (54, -76), (56, -26), (0, -30)]), coiffe)+p(forme([(-56, -40), (-110, 0), (-106, 120), (-76, 130), (-72, 40), (-44, 0)]), coiffe)}
    return g(f'translate(0 {b:.1f})', s+H_[j % 4])
CV = [(300, 430, 0.92, EC, ET, ED, EF, NO, 1), (620, 390, 0.92, NO, ED, RF, RN, RO, 3), (820, 520, 1.05, ED, NO, EC, ET, RF, 1), (110, 560, 1.1, '#534741', EF, RO, RF, NO, 0), (520, 600, 1.16, EC, ET, NO, ED, RC, 2), (170, 810, 1.26, PA, EC, RF, RO, NO, 2), (790, 860, 1.34, ET, EF, RO, RC, PA, 0)]
def cavaliers(t, plat=None, nuit=0):
    s = ''
    for j, (x, y, k, c, c2, m, m2, h, tp) in enumerate(CV):
        if nuit: c, c2, m, m2, h = (teint(a, nuit) for a in (c, c2, m, m2, h))
        if plat: c = c2 = m = m2 = h = plat
        s += mets(x, y, k, dep(-60, -150, juge(m, m2, h, teint(PA, nuit) if not plat else plat, t, tp+4*j))+cheval(c, c2, None if plat else teint(RO if m != teint(RO, nuit) else NO, nuit), t, j))
    return s
def riders(t, nuit=0):
    """Le panneau peint : rochers, ciel rouille, cavaliers en file."""
    s = fond(teinte(RC, '#5f514a', nuit)); s += p('M-10 -10H1100V260C900 200 760 300 560 230C360 170 200 280 -10 210Z', teinte(PA, '#756558', nuit))+p('M-10 480L90 190L190 260L300 80L430 300L560 160L700 320L860 120L960 260L1100 170V700H-10Z', teinte(RF, '#594c46', nuit))+p('M300 80L430 300L380 480L300 300ZM860 120L960 260L900 460L840 300ZM90 190L190 260L150 420Z', teinte(RN, '#534741', nuit))
    return s+cavaliers(t)
def teint(c, n): return teinte(c, '#282120', n)
PALE = '#cbb89a'
TY = 716                                                               # le centre du panneau, à l'écran
def lissage3(P, k):
    """Un point sur une courbe qui passe par P (Catmull-Rom), k de 0 à 1."""
    n = len(P)-1; i = min(n-1, int(k*n)); f = k*n-i; a, b, c, d = P[max(0, i-1)], P[i], P[i+1], P[min(n, i+2)]
    return tuple(.5*(2*b[q]+(c[q]-a[q])*f+(2*a[q]-5*b[q]+4*c[q]-d[q])*f*f+(3*b[q]-a[q]-3*c[q]+d[q])*f**3) for q in (0, 1))
def scene_placard(t):
    """25, 26 : dans le noir du placard, une lampe torche cherche : des chapeaux, des visages, les chevaux, puis tout le panneau. Une fente se referme."""
    o = 1-douce(61.75, 62.4, t); al = rampe(57.3, 57.42, t); u = _f(57.3, 60.6, t); ch = lissage3(((350, 420), (620, 370), (760, 560), (600, 800), (360, 900), (430, 640), (540, 690)), u*u*(3-2*u)); lx, ly = ch[0]+9*S(t*3.7), ch[1]+7*S(t*4.6); R = zoom(215, 1150, rampe(60.0, 61.3, t)); NU = '#0f0b0a'; z = 1+.07*rampe(57.3, 61.8, t); x0, x1 = mix(530, 60, o), mix(546, 1040, o); d = 150*o
    F_ = poly([(x0+d, -20), (x1+d*.5, -20), (x1-d*.2, 1400), (x0-d, 1400)])
    im = rect(-20, -20, 1120, 1420, '#4a1c0d')+''.join(rect(-20+i*128, -20, 7, 1420, '#32120a') for i in range(10))+rect(-20, 1210, 1120, 300, '#2a0f07')
    # le panneau, posé de biais contre la cloison, une couverture tombée au pied
    sx, sy = (540-lx)*.16, (716-ly)*.10; im += g('rotate(-2.2 540 716)', p(f'M{190+sx:.0f} {206+sy:.0f}h720v1040h-720Z', '#1a0a05')+rect(180, 196, 720, 1040, NU)+rect(190, 206, 700, 1020, RF)+rect(200, 216, 680, 1000, RO)+tr('M200 216H880V1216H200Z', RC, 6)+rect(222, 238, 636, 956, NU)+clip('M228 244H852V1188H228Z', mets(222, 236, .60, riders(t))))
    im += p('M90 1420C120 1250 190 1190 300 1204C380 1160 470 1226 560 1206C690 1180 790 1240 880 1214C960 1230 1000 1320 1010 1420Z', '#241410')+p('M300 1204C330 1270 300 1340 320 1420H400C380 1320 392 1262 300 1204ZM560 1206C600 1280 560 1350 590 1420H680C650 1330 660 1260 560 1206ZM880 1214C850 1290 880 1350 850 1420H930C950 1330 930 1270 880 1214Z', '#140c0a')
    # trois clartés franches : presque rien, le bord du faisceau, le faisceau
    s = fond(NU)+im+rect(-20, -20, 1120, 1420, '#130906', op=1-.12*al)
    s += clip(rond(lx, ly, R*1.30), im+rect(-20, -20, 1120, 1420, teinte(NU, RN, al), op=1-.45*al))+clip(rond(lx, ly, R), im+rect(-20, -20, 1120, 1420, NU, op=1-al))
    if o < 1: s = fond(NU)+clip(F_, s)
    # au premier plan, les manteaux pendus et le chapeau sur l'étagère : on est derrière
    b = 5*S(t*1.5)*(.4+o); man = lambda x, c, w: g(f'rotate({b*.25:.2f} {x} 90)', p(f'M{x-20} 60C{x-90*w:.0f} 90 {x-150*w:.0f} 130 {x-160*w:.0f} 220L{x-190*w:.0f} 980H{x+190*w:.0f}L{x+160*w:.0f} 220C{x+150*w:.0f} 130 {x+90*w:.0f} 90 {x+20} 60Z', c)+tr(f'M{x+150*w:.0f} 230L{x+176*w:.0f} 960', RF, 5, .7*o))
    s += rect(-20, -20, 1120, 66, '#060404')+rect(-20, 44, 1120, 7, RF, op=.7*o)+man(-10, '#060404', 1.1)+man(1090, '#060404', 1.1).replace(RF, '#060404')+tr('M930 240L904 960', RF, 5, .7*o)
    return cam(540, 640, z, s)
