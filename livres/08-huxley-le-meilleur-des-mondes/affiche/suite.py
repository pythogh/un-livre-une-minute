"""Livre 8 · plans 13 à 36."""
from commun import *
from affiche import _f
import pilotes as PI_
from scenes import lecture, londres, deuil, immeuble, salle26, geant, dedans, offre
from enfance import dortoir, petale, oreiller


# ------------------------------------------------------------ 13-14 · l'ascenseur aux dos identiques ; le comprimé descend
def ascenseur(t):
    s = fond(BN); v = 430; sc = rampe(27.0, 27.5, t)
    for i in range(-1, 5):                                      # les étages passent, vus par la vitre
        y = (i*380+v*(t-27)) % 1900-300; s += rect(-10, y, 1100, 250, BF)+rect(-10, y+250, 1100, 26, VC)+rect(-10, y+276, 1100, 60, NO)
        for j in range(4): X = 70+j*262; s += p(f'M{X} {y+250}V{y+110}Q{X+75} {y+20} {X+150} {y+110}V{y+250}Z', VN)+p(f'M{X+14} {y+250}V{y+114}Q{X+75} {y+40} {X+136} {y+114}V{y+250}Z', (VF, BL, VE, BL)[(i*3+j) % 4])
    for x in (-10, 344, 716, 1060): s += rect(x, -10, 26, 1400, NN)+rect(x, -10, 7, 1400, VF)
    s += rect(-10, -10, 1100, 74, NN)+rect(-10, 58, 1100, 10, VE)
    s = noir(s, .34, NN); b = rampe(27.75, 28.3, t)*(1-rampe(29.75, 30.25, t)); br = lambda i: 3*S(t*2.2+i)
    for y, k, X in ((800, .92, (-20, 190, 400, 620, 840, 1060)), (960, 1.22, (60, 356, 664, 980)), (1190, 1.62, (-60, 330, 750, 1140))):
        for i, x in enumerate(X):
            lui = k == 1.22 and i == 2; s += mets(x, y+br(i+y), k, noir(habitant(0, (VE, BC, VE)[i % 3 if k < 1 else 0], (VF, BL, VF)[i % 3 if k < 1 else 0], 9*b if lui else 0, 26*b if lui else 0, bas=420, chev=(NN, BL)), .05 if lui else (.52 if k < 1 else .40 if k < 1.5 else .62)))
    s += rais([(500, -10), (640, -10), (980, 1400), (380, 1400)], VC, .13)+rais([(545, -10), (610, -10), (820, 1400), (520, 1400)], PC, .10)+poussiere(t, 420, 860, 80, 1000, 20, PC, 8)+rais([(-10, -10), (300, -10), (-10, 760)], NN, .5)
    return noir(s, 1-sc)
CF = Cam((0, 0, 0), 0, 0, f=1000, cx=0, cy=0)
def pastille(x, y, R, a=0., b=0., rainure=0., tons=(PC, PF, PN)):
    """Le comprimé en gros, à l'écran ; a, b : inclinaisons."""
    c = Cam((0, 0, 0), 0, 0, f=1000, cx=x, cy=y); return comprime(c, (0, 0, 5), (S(a)*C(b), S(b), -C(a)*C(b)), R/1000*5, .34, tons, rainure)
SX, SY = 640, 300
def pilule(t):
    q = sort(28.75, 29.75, t); g_ = douce(30.0, 30.88, t); x = 540; y = mix(-240, 560, q)+10*S(t*2); s = ascenseur(t); k = rampe(28.3, 28.75, t)
    s = noir(s, .62*rampe(29.6, 30.2, t)+.38*g_)
    if t > 28.7: s += pastille(mix(x, SX, g_), mix(y, SY, g_), mix(150, 172, g_), 1.05*(1-rampe(28.8, 30.3, t)), .5*(1-rampe(28.8, 30.4, t)), 2.4*(1-rampe(28.8, 30.4, t)), (PC, teinte(PF, PC, g_), teinte(PN, PC, g_)))
    return s


# ------------------------------------------------------------ 15 · le comprimé devient le soleil
def desert(t):
    s = PI_.reserve(t); k = 1-rampe(30.86, 31.35, t)
    if k > 0: s = noir(s, k)+pastille(SX, 300+0, 172, 0, 0, 0, (PC, PC, PC))+mets(640, 552, .40, john_fig(0, 8, NO, NO, t=t))
    return s


# ------------------------------------------------------------ 17 · l'orage, la solitude
def orage(t):
    """Une plaine noire, lui tout petit sur son rocher ; chaque éclair découpe le ciel."""
    E = [(37.42, 250, 1), (37.60, 300, 2), (38.28, 800, 3)]; L = max([.20]+[math.exp(-(t-a)*5.5) for a, _, _ in E if t >= a]); c = lambda a, b: teinte(a, b, L); s = fond(c(NN, BF)); d = 22*(t-36.5); w = 11*S(t*8.3)+7*S(t*13.1+1)
    s += p('M-10 560H1100V1010H-10Z', c(NO, BL))+p('M-10 740C300 700 700 780 1100 720V1010H-10Z', c('#1a2c52', BL))
    for i, (y, h, a, b) in enumerate(((560, 120, '#101a33', BN), (400, 140, NN, BF), (250, 150, NO, BN), (90, 150, NN, NO))):     # de gros nuages, du fond vers nous
        R = random.Random(i+3); C_ = [(-120+j*150+R.uniform(-40, 40)+d*(1+i*.5), y+R.uniform(-26, 26), R.uniform(70, 150), R.uniform(.34, .62)*h) for j in range(9)]; f_ = lambda q: rect(-200, -40, 1500, y+60, q)+''.join(el(round(e_[0], 1), round(e_[1]+10, 1), round(e_[2]), round(e_[3]), q) for e_ in C_)
        s += dep(0, 5, f_(c('#1b2a4e', BC)))+f_(c(a, b))+tr(''.join(f'M{e_[0]-e_[2]*.5:.0f} {e_[1]-6:.0f}q{e_[2]*.5:.0f} {e_[3]*.5:.0f} {e_[2]:.0f} 0' for e_ in C_[::2]), c('#1b2a4e', BL), 3)
    for a, x, sd in E:
        u = t-a
        if 0 <= u < .34:
            q = random.Random(sd); X, Y = x, 210; pts = [(X, Y)]; w_ = 1-u/.36
            while Y < 930: X += q.uniform(-74, 66); Y += q.uniform(50, 100); pts.append((X, min(Y, 930)))
            br = [pts[3], (pts[3][0]+90, pts[3][1]+70), (pts[3][0]+120, pts[3][1]+170), (pts[3][0]+210, pts[3][1]+230)]
            s += rais([(pts[0][0]-60, 200), (pts[0][0]+60, 200), (pts[-1][0]+330, 940), (pts[-1][0]-330, 940)], PC, .26*w_)+fil(pts, BC, 30*w_)+fil(br, BC, 14*w_)+fil(pts, PC, 13*w_)+fil(br, PC, 6*w_)
    s += p('M-10 930L60 800L190 790L230 850L330 860L380 930H760L800 850L1000 838L1100 880V1400H-10Z', c('#0f1930', BN))+p('M60 800L190 790L230 850L210 930H120Z', c('#16264a', VF))+p('M800 850L1000 838L960 930H790Z', c('#16264a', VF))
    s += ''.join(p(f'M{x} {y}V{y-h}H{x+w2}V{y}Z', c(NN, NO))+rect(x+w2*.4, y-h*.6, 7, 10, c(PF, PC)) for x, y, h, w2 in ((92, 796, 34, 40), (132, 794, 56, 34)))
    s += p('M-10 930H1100V1400H-10Z', c(NN, NO))+''.join(tr(f'M{x+16*S(t*2+i):.0f} {y}h{l}', c('#1b2c52', BC), 4) for i, (x, y, l) in enumerate(((120, 980, 210), (560, 968, 260), (820, 1010, 180), (90, 1050, 150), (760, 1080, 240), (300, 1020, 130))))
    s += p('M250 1400L310 1210L400 1130L470 1098L640 1092L720 1140L800 1230L880 1400Z', NN)+p('M470 1098L640 1092L720 1140L620 1130L520 1150Z', c(NO, VF))+tr('M470 1098L640 1092L720 1140L800 1230', c('#24365f', VC), 5)+tr('M400 1130L450 1240L430 1330M560 1140L600 1250M680 1150L720 1290', c(NO, BF), 5)
    s += mets(560, 1108, .74, john_fig(1, 16+w*1.1, NN, c('#35507f', PC), c(NO, BF), 4, 5, t, c(BF, BC)))
    pl = lambda n, a, v, l: ''.join(f'M{(i*97+a+t*v*.36) % 1300-110:.0f} {(i*211+t*v) % 1500-80:.0f}l{-l*.27:.0f} {l}' for i in range(n)); return s+tr(pl(46, 0, 1300, 50), c('#23406f', BC), 2.4)+tr(pl(26, 50, 1900, 104), c('#31507f', PC), 4)


# ------------------------------------------------------------ 24 · une marée de têtes, les boîtes de comprimés
def boite(x, y, k, c=1):
    return mets(x, y, k, p('M-110 -70L-92 -108H92L110 -70Z', PC)+rect(-110, -70, 220, 120, PA)+rect(-110, -30, 220, 34, VE)+p('M40 -70H110V50H60Z', PF)+p('M46 -30H110V4H52Z', VF)+el(-30, -13, 24, 24, PC)+tr('M-46 -13H-14', PF, 4))
def maree(t):
    u = t-52.6; s = fond(VC); a = _f(52.6, 55.2, t)
    s += p('M-10 -10H1100V560H-10Z', VN)+raies(-10, 1100, -10, 560, 60, '#17414e')+''.join(p(f'M{x} 560V190Q{x+100} 60 {x+200} 190V560Z', NO)+p(f'M{x+24} 560V200Q{x+100} 96 {x+176} 200V560Z', PC) for x in (230, 440, 650))+''.join(tr(f'M{x+100} 110V560M{x+20} 300H{x+180}M{x+20} 430H{x+180}', NO, 8) for x in (230, 440, 650))
    for r_ in range(9):
        q = r_/8; y = mix(430, 980, q**1.25)+20*a*(1+2*q); k = mix(.34, 1.16, q**1.15)*(1+.10*a); n = 13-r_; c = teinte(BC, NO, min(1, .18+q*.95)); pas = 300*k*.80
        for i in range(-n//2, n//2+2):
            x = 540+(i+.5*(r_ % 2))*pas+14*k*S(t*3.1+r_*1.1); h = 15*k*abs(S(t*4.2+i*1.7+r_))
            if -200*k < x < 1080+200*k: s += mets(x, y-h, k, p(_EP, c)+p(_TE, c)+tr('M-44 -104Q-30 -134 0 -138Q30 -134 44 -104', teinte(PC, BC, q*.8), 7)+tr('M-126 60Q-110 34 -66 18M126 60Q110 34 66 18', teinte(PC, BC, q*.8), 6))
    s += rais([(230, 90), (430, 90), (900, 1130), (330, 1130)], PC, .13)+rais([(650, 90), (850, 90), (1500, 1130), (900, 1130)], PC, .10)+rais([(-10, -10), (330, -10), (-10, 900)], NN, .45)+poussiere(t, 200, 1000, 120, 800, 20, PC, 3)
    s += p('M-10 1120H1100V1400H-10Z', NO)+p('M-10 1120H1100V1136H-10Z', VF)+traits(4, 0, 1000, 1150, 1390, 26, '#22305a', (80, 220), 0, 4)
    for x, y, k in ((130, 1080, 1.05), (372, 1080, 1.05), (930, 1080, 1.05), (250, 962, 1.05), (985, 960, 1.05)): s += boite(x, y, k)
    m = sort(54.35, 55.2, t)**1.0; g_ = douce(54.3, 55.22, t); s += mets(mix(690, 560, g_), mix(1080, 640, g_), zoom(1.05, 5.6, g_), g(f'rotate({-10*g_:.1f})', boite(0, 0, 1)))
    return noir(s, rampe(54.85, 55.2, t))
_EP = forme([(-26, 2), (-70, 16), (-118, 38), (-136, 84), (-142, 320, 1), (142, 320, 1), (136, 84), (118, 38), (70, 16), (26, 2)]); _TE = forme([(-24, 8), (-30, -28), (-52, -56), (-54, -96), (-36, -130), (0, -142), (36, -130), (54, -96), (52, -56), (30, -28), (24, 8)])


# ------------------------------------------------------------ 29-33 · le phare, toujours dans le même cadre
PX, PY = 540, 1010
PHARE = [(-86, 0, 1), (-62, -560, 1), (-92, -566, 1), (-92, -600, 1), (-54, -604, 1), (-50, -700, 1), (-58, -706, 1), (-30, -748), (0, -764), (30, -748), (58, -706, 1), (50, -700, 1), (54, -604, 1), (92, -600, 1), (92, -566, 1), (62, -560, 1), (86, 0, 1)]
def phare(ton, om, det, fen, porte, eclaire=0.):
    """fen : couleur de la fenêtre ; porte : 0 fermée, 1 grande ouverte."""
    d = poly(lissage(PHARE, 6)); s = p(d, ton)+clip(d, p('M10 -800H120V10H26Z', om)+tr(''.join(f'M{-90+(j*37+i*53) % 150} {-18-i*22}h{26+(i*j*7) % 20}' for i in range(26) for j in range(2)), om, 3)+p('M-100 -560H100V-520Q0 -500 -100 -520Z', om, op=.7))
    s += tr('M-88 -584H88M-56 -704H56', det, 9)+''.join(tr(f'M{x} -600V-634', det, 5) for x in (-84, -56, 56, 84))+tr('M-90 -634H-54M54 -634H90', det, 5)+rect(-34, -694, 68, 84, NO)+tr('M-10 -694V-612M14 -694V-612', det, 5)+tr('M0 -764V-806', det, 6)
    for y in (-450, -300): s += p(f'M-15 {y+44}V{y}Q0 {y-20} 15 {y}V{y+44}Z', NN if y != -300 else fen)
    s += p('M-42 0V-104Q0 -148 42 -104V0Z', det)+p('M-32 0V-100Q0 -134 32 -100V0Z', NN)
    if porte < 1: w = 64*(1-porte*.72); s += p(f'M{32-w:.1f} 0V-{100 if porte < .05 else 104}Q{32-w*.5:.1f} -134 32 -100V0Z', VN if porte < .05 else BF)+(rect(32-w-9*porte, -104, 9*porte, 104+3, BC) if porte > .05 else '')+el(32-w+10, -54, 4.5, 4.5, PA)
    return s+p('M-60 0H60L74 16H-74Z', det)
def lande(t, nuit, bas, sol=None):
    """nuit : 0 crépuscule, 1 nuit noire ; bas : hauteur du soleil. Le ciel s'assombrit vers le haut, la mer passe derrière la lande."""
    c = lambda a, b: teinte(a, b, nuit); s = fond(c(BN, NN))+traits(2, 0, 1080, 10, 420, 34, c(BF, NO), (60, 200), -4, 4)+p('M-10 360C240 300 700 420 1100 330V1100H-10Z', c(BF, NN))+p('M-10 560C300 500 760 610 1100 530V1100H-10Z', c(BL, NO))+p('M-10 720C300 670 760 760 1100 700V1100H-10Z', c(VF, NO))
    s += el(216, bas, 170, 170, c(VE, NN))+el(216, bas, 112, 112, c(PC, NN)) if nuit < 1 else ''
    for i, (x, y, l) in enumerate(((760, 190, 230), (180, 330, 190), (900, 470, 160), (420, 610, 150))): X = x+9*(t-66); s += p(f'M{X-l:.0f} {y}C{X-l*.4:.0f} {y-26} {X+l*.2:.0f} {y-2} {X+l*.5:.0f} {y-14}S{X+l:.0f} {y-6} {X+l*1.1:.0f} {y+2}C{X+l*.4:.0f} {y+12} {X-l*.4:.0f} {y+10} {X-l:.0f} {y}Z', c((BF, BL, VE, VC)[i], NO))
    s += rect(-10, 830, 1100, 300, c(BN, NN))+''.join(tr(f'M{x+12*S(t*1.8+i):.0f} {y}h{l}', c(k, NO), w) for i, (x, y, l, k, w) in enumerate(((150, 844, 132, PC, 6), (120, 862, 190, VE, 5), (170, 880, 96, PC, 5), (136, 898, 150, VE, 4), (420, 850, 120, BF, 4), (700, 866, 180, BF, 4), (900, 848, 120, BF, 4))))
    s += oiseaux(t, [(760, 420, .5), (850, 380, .38), (690, 470, .34)], 64, 14, c(NO, NN)) if nuit < .5 else ''
    s += p('M-10 960C120 900 260 910 380 930S700 940 860 900S1040 896 1100 916V1100H-10Z', c(VN, NO))+tr('M-10 960C120 900 260 910 380 930S700 940 860 900S1040 896 1100 916', c(VF, BN), 6)+traits(6, 0, 1060, 950, 1060, 30, c('#143a48', NN), (20, 60), 80, 4)
    return s
def herbe(t, c, y=1180, n=40, seed=2, h=(40, 110)):
    r = random.Random(seed); s = ''
    for i in range(n): x = r.uniform(-20, 1100); l = r.uniform(*h); w = 16+13*S(t*2.4+x*.012); yy = y+r.uniform(-20, 160); s += p(f'M{x-6:.0f} {yy:.0f}Q{x:.0f} {yy-l*.6:.0f} {x+w:.0f} {yy-l:.0f}Q{x+7:.0f} {yy-l*.5:.0f} {x+7:.0f} {yy:.0f}Z', c)
    return s
def butte(c1, c2, ch): return p('M-10 1080C200 1040 380 1000 540 1002S900 1050 1100 1070V1400H-10Z', c1)+p('M-10 1190C260 1130 700 1150 1100 1200V1400H-10Z', c2)+p('M508 1012H572L700 1400H360Z', ch)
def devant(t, c, lum, monte, saut=1., n=0):
    """La foule, en noir, au premier plan. monte : 0 hors champ, 1 en place."""
    s = ''
    for r_, (y, k, X) in enumerate(((1180, .74, (40, 210, 380, 720, 880, 1050)), (1300, 1.05, (-30, 200, 385, 560, 735, 920, 1110)))):
        for i, x in enumerate(X):
            q = max(0, min(1, monte*1.5-.08*((i*5+r_*3) % 6))); q = q*q*(3-2*q); h = 16*k*abs(S(t*6.3+i*1.9+r_))*saut; s += mets(x, y+(1-q)*420-h, k, p(_EP, c)+p(_TE, c)+tr('M-44 -104Q-30 -134 0 -138Q30 -134 44 -104', lum, 7)+tr('M-126 60Q-110 34 -66 18M126 60Q110 34 66 18', lum, 6))
    return s
def helico(x, y, k, t, i=0):
    a = abs(C(t*38+i)); return mets(x, y, k, p('M-40 0C-40 -34 -10 -44 14 -40C44 -36 50 -14 46 4C40 26 -30 30 -40 0Z', '#2b4a80')+p('M40 -14L150 -26L156 -52L168 -50L164 -10L46 6Z', '#2b4a80')+p('M-36 -2C-34 -26 -14 -34 0 -34V2Z', VE)+tr('M4 -40V-58', '#2b4a80', 7)+p(f'M{4-130*a:.0f} -60H{4+130*a:.0f}V-54H{4-130*a:.0f}Z', '#4f77ad')+tr('M-34 34H40M-20 22V34M24 22V34', '#2b4a80', 6))
HEL = ((180, 330, .95, 1), (890, 250, 1.05, -1), (420, 170, .7, 1), (720, 440, .62, -1))
def scene_phare(t):
    z = 1+.011*max(0, t-64.66); return g(f'translate(540 800) scale({z:.4f}) translate(-540 -800)', _scene_phare(t))
def _scene_phare(t):
    """29 : le soir. 30-31 : la nuit et les projecteurs. 32-33 : le lendemain soir, même cadre."""
    n1 = rampe(66.9, 67.8, t)*(1-rampe(70.95, 71.9, t)); jour2 = t > 70.9; pj = rampe(69.15, 69.5, t)*(1-rampe(70.85, 71.2, t)); s = lande(t, n1, 700 if not jour2 else mix(560, 760, rampe(71, 75.4, t)))
    c = lambda a, b: teinte(a, b, n1); ap = [sort(67.2+.15*i, 69.0+.12*i, t) for i in range(4)]; part = rampe(70.9, 71.6, t)
    pos = [(540+(x-540)*mix(.35, 1, a)+(-700 if sg > 0 else 700)*part, mix(820, y, a)+8*S(t*2+i)-260*part, k*mix(.10, 1, a), sg) for i, ((x, y, k, sg), a) in enumerate(zip(HEL, ap))]
    s += butte(c('#12303f', '#0d1630'), c(NO, NN), c(VF, '#1a2a4e'))
    lit = pj; T = lambda a, b, l: teinte(teinte(a, b, n1), l, lit)
    if n1 > 0 and t > 67.3 and lit > 0:                         # les faisceaux, coupés sur le phare
        for (x, y, k, sg), w in zip(pos, (150, 170, 110, 110)): s += p(poly([(x-sg*34*k, y-6*k), (x-sg*30*k, y+10*k), (PX-sg*20-w*.5, PY-60), (PX-sg*20+w*.5, PY-520)]), teinte(NO, '#3b5f8f', lit))
    lum = rampe(65.35, 65.6, t)*(1-rampe(66.65, 66.95, t)) if not jour2 else 0
    fen = teinte(NN, PC, rampe(65.0, 65.25, t)) if not jour2 else NN
    s += mets(PX, PY, 1, phare(T(PA, '#1b2b50', PC), T(PF, '#101b38', VC), T(BN, NO, BN), fen, rampe(64.95, 65.35, t)*(1-rampe(66.7, 67.1, t)) if not jour2 else .62))
    if not jour2 and 64.95 < t < 67.1:                           # la porte éclairée, lui sur le seuil, son ombre jusqu'à nous
        o = rampe(64.95, 65.35, t)*(1-rampe(66.7, 67.1, t)); s += clip(f'M{PX+32-64*o:.0f} 1012V880H{PX+32}V1012Z', rect(PX-40, 860, 80, 160, PC)+mets(PX, 1010, .235, john_fig(1, 5*S(t*6), NO, BF, t=t)))+p(poly([(PX+30-60*o, 1026), (PX+30, 1026), (PX+30+150*o, 1400), (PX-40-210*o, 1400)]), VC)
        J = lissage(john(1, 9*S(t*3)), 6); H = 350*o; s += p(poly([(PX+x*mix(.23, .95, -y/420)*o-26*(-y/420), 1024+H*((-y/420)*.7+.3*(y/420)**2)) for x, y in J]), NO)
    if lit > .02:                                               # son ombre, énorme, sur le phare
        J = lissage(john(1, 10+8*S(t*7)), 6); tr_ = 5*S(t*21)*S(t*3); d = poly(lissage(PHARE, 6)); s += dep(PX, PY, clip(d, mets(-2+tr_, 0, 1.30, p(poly(J), teinte('#1b2b50', NO, lit)))))
    if n1 > 0 or t < 71.7:
        for i, (x, y, k, sg) in enumerate(pos):
            if t > 67.15 and k > .02: s += g(f'translate({x:.0f} {y:.0f}) scale({k*sg:.3f} {k:.3f})', helico(0, 0, 1, t, i)+el(-34, 8, 17, 17, PC))
    s += herbe(t, c('#1c4a58', NN), 1150)
    m = rampe(68.1, 69.4, t)*(1-rampe(70.9, 71.5, t)) if t < 71.4 else sort(71.4, 72.6, t); stop = 1-rampe(73.34, 73.42, t)
    return s+(devant(t if t < 73.42 else 73.42, NN if not jour2 else NO, teinte('#26355f', PC, lit) if not jour2 else VE, m, stop) if m > 0 else '')
def envol(t):
    """Le vent emporte son écharpe ; elle sort du cadre par le haut."""
    X, Y, h = geant(); q = (t-63.95)/.5; return '' if q >= 1.2 else g(f'translate({X+760*q*q:.0f} {Y-620*q*q-60*q:.0f}) rotate({-14*q:.1f} 0 -330) scale({h:.3f})', noir(echarpe(9+20*q, t), .75*rampe(0, .5, q), BL))
def dresse(t):
    """L'ombre dressée devient le phare."""
    k = douce(63.95, 64.62, t); a = contour(lissage(john(1, 10), 8), 110); X, Y, h = geant(); A = np.c_[X+a[:, 0]*h, Y+a[:, 1]*h]; b = contour(lissage(PHARE, 8), 110); B = np.c_[PX+b[:, 0], PY+b[:, 1]]
    return p(poly(mix(A, B, k)), NO)


def suite(t):
    if t < 27.05: return noir(dortoir(t)+mets(*oreiller(t), 1.12, petale(1, 0), -8), rampe(26.62, 27.04, t))
    if t < 28.35: return ascenseur(t)
    if t < 30.88: return pilule(t)
    if t < 36.62: return noir(desert(t), rampe(36.25, 36.62, t))
    if t < 38.66: return noir(noir(orage(t), 1-rampe(36.6, 36.85, t)), rampe(38.54, 38.66, t), PC)
    if t < 48.0: return noir(noir(londres(t), 1-rampe(38.66, 38.86, t), PC), rampe(47.62, 47.98, t))
    if t < 52.62: return noir(deuil(t), max(1-rampe(48.0, 48.35, t), rampe(52.4, 52.62, t)), VC if t > 50 else NN)
    if t < 55.2: return noir(maree(t), 1-rampe(52.62, 52.95, t), VC)
    if t < 57.1: return noir(immeuble(t), 1-rampe(55.2, 55.42, t))
    if t < 63.95: return salle26(t)
    if t < 64.66: return noir(salle26(63.95, True), rampe(63.95, 64.3, t), BC)+dresse(t)+envol(t)
    if t < 73.5: return _aube(t)
    if t < 74.36: return noir(_approche(t), rampe(74.05, 74.34, t))
    if t < 76.02: return noir(dedans(t), 1-rampe(74.36, 74.55, t))
    return offre(t)
def _aube(t):
    s = scene_phare(t); k = 1-rampe(64.66, 65.1, t)
    if k > 0: s = noir(s, k, BC)+dep(PX, PY, p(poly(lissage(PHARE, 6)), teinte(PA, NO, k)) if k > .5 else '')
    return s
def _approche(t):
    k = douce(73.4, 74.36, t); z = zoom(1, 3.4, k); X, Y = PX-6, 950; return g(f'translate({mix(X, 540, k):.1f} {mix(Y, 660, k):.1f}) scale({z:.4f}) translate({-X} {-Y})', scene_phare(t))
