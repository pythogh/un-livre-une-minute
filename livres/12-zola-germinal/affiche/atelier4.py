"""Atelier de style, tour 4 (1er janvier 2027) : « j'ai l'impression qu'on fait du recyclage, chaque livre devrait avoir sa propre DA ».
Quatre langages tirés du roman, chacun avec sa technique. Rien n'est repris d'un autre livre : ni outil de dessin, ni personnage, ni décor.
    G gravure sur bois · F fusain · P papier déchiré · C le câble, un seul fil
    python3 livres/12-zola-germinal/affiche/atelier4.py [G1 …]   → out/germinal-atelier-4/"""
import io, math, random, sys
from pathlib import Path
import cv2, numpy as np, resvg_py
from PIL import Image, ImageDraw, ImageFont
W, H = 1080, 1360
C, S = math.cos, math.sin


# ------------------------------------------------------------ outils
def svg(q, k=1, gris=True):
    """Un dessin blanc sur noir → un masque de 0 à 1."""
    b = resvg_py.svg_to_bytes(svg_string=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#000"/><g fill="#fff" stroke="none">{q}</g></svg>', width=W*k, height=H*k)
    return np.asarray(Image.open(io.BytesIO(bytes(b))).convert('L')).astype('float32')/255
def bruit(h, w, pas, seed, n=1):
    """Un bruit doux, de maille pas (px), entre -1 et 1."""
    r = np.random.default_rng(seed); px, py = pas if isinstance(pas, tuple) else (pas, pas); s = 0; a = 1; t = 0
    for i in range(n): s = s+a*cv2.resize(r.uniform(-1, 1, (int(h/max(1, py/2**i))+3, int(w/max(1, px/2**i))+3)).astype('float32'), (w, h), interpolation=cv2.INTER_CUBIC); t += a; a *= .5
    return s/t*1.3
def lisse(a, b, x): u = np.clip((x-a)/(b-a), 0, 1); return u*u*(3-2*u)
def dist(m): m = (m > .5).astype('uint8'); return cv2.distanceTransform(m, cv2.DIST_L2, 5)-cv2.distanceTransform(1-m, cv2.DIST_L2, 5)
hexa = lambda c: np.array([int(c[i:i+2], 16) for i in (1, 3, 5)], 'float32')
def P(pts, ferme=True, n=8):
    """Courbe souple par les points ; (x, y, 1) : un angle."""
    m = len(pts); d = f'M{pts[0][0]:.1f} {pts[0][1]:.1f}'
    for i in range(m if ferme else m-1):
        p0, p1, p2, p3 = (pts[(i+k) % m] if ferme else pts[min(max(i+k, 0), m-1)] for k in (-1, 0, 1, 2)); t = .18
        a = (p1[0], p1[1]) if len(p1) > 2 else (p1[0]+(p2[0]-p0[0])*t, p1[1]+(p2[1]-p0[1])*t); b = (p2[0], p2[1]) if len(p2) > 2 else (p2[0]-(p3[0]-p1[0])*t, p2[1]-(p3[1]-p1[1])*t)
        d += f'C{a[0]:.1f} {a[1]:.1f} {b[0]:.1f} {b[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}'
    return f'<path d="{d}{"Z" if ferme else ""}"/>'
def M(J, R):
    """Un membre : des articulations et leurs rayons, d'un seul tenant."""
    q = ''
    for (x, y), (u, v), a, b in zip(J, J[1:], R, R[1:]):
        d = math.hypot(u-x, v-y) or 1; nx, ny = -(v-y)/d, (u-x)/d; q += f'<path d="M{x+nx*a:.1f} {y+ny*a:.1f}L{u+nx*b:.1f} {v+ny*b:.1f}L{u-nx*b:.1f} {v-ny*b:.1f}L{x-nx*a:.1f} {y-ny*a:.1f}Z"/>'
    return q+''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{a}"/>' for (x, y), a in zip(J, R))
g = lambda t, q: f'<g transform="{t}">{q}</g>'
T = lambda d, w: f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
Z0 = lambda d: f'<path d="{d}"/>'


# ------------------------------------------------------------ les corps, dessinés pour ce livre : des gens qui luttent contre le vent ; 800 de haut, vers la droite
def vent(pas=1., pen=0, bras='col', tete='casquette', jupe=False, r=None):
    """Étienne sur la plaine : courbé, la veste plaquée, le pan qui claque derrière lui."""
    a = pas; q = ''
    if jupe: q += P([(-70, -430), (-96, -300), (-176*a-20, -120), (-214*a, -26, 1), (-60, -6), (110, -14, 1), (116, -160), (92, -300), (84, -430)])+M([(60, -40), (70, -12), (112, -6)], (18, 13, 9))+M([(-130*a, -50), (-142*a, -18), (-104*a, -10)], (16, 12, 9))
    else:
        q += M([(-14, -410), (-44-20*a, -222), (-60-128*a, -84)], (64, 43, 27))+P([(-78-128*a, -102, 1), (-96-128*a, -70), (-64-128*a, -34), (-10-128*a, 2, 1), (14-128*a, -12), (-22-128*a, -62), (-36-128*a, -98, 1)])
        q += M([(22, -410), (52+46*a, -232), (34+92*a, -44)], (66, 46, 28))+P([(4+92*a, -62, 1), (2+92*a, 0, 1), (100+92*a, 0, 1), (108+92*a, -14), (66+92*a, -40), (60+92*a, -62, 1)])
    t = P([(-64, -372, 1), (-138, -330), (-190, -338), (-150, -392), (-88, -450), (-70, -540), (-22, -650), (40, -706), (96, -708, 1), (142, -652), (140, -560), (112, -470), (104, -372, 1), (20, -350)])
    if bras == 'col': t += M([(36, -640), (150, -546), (150, -650)], (46, 34, 21))+M([(6, -620), (-10, -500), (62, -420)], (44, 36, 24))
    elif bras == 'poche': t += M([(36, -640), (96, -520), (92, -424)], (46, 36, 25))
    elif bras == 'leve': t += M([(50, -640), (150, -770), (196, -930)], (44, 32, 22))+P([(168, -930), (164, -976), (186, -1000), (222, -996), (236, -964), (226, -926), (196, -912)])+M([(6, -620), (-20, -500), (60, -430)], (44, 36, 24))
    elif bras == 'pic': t += M([(50, -640), (160, -740), (176, -900)], (44, 32, 22))+M([(6, -620), (-20, -500), (60, -430)], (44, 36, 24))+g('rotate(24 175 -900)', Z0('M163 -700L187 -700L190 -1180L166 -1180Z')+P([(-16, -1094, 1), (80, -1146), (150, -1164, 1), (206, -1164, 1), (290, -1140), (352, -1106, 1), (290, -1116), (206, -1118, 1), (150, -1118, 1), (80, -1112)]))+P([(146, -890), (150, -934), (190, -944), (212, -912), (200, -872), (166, -864)])
    k = P([(74, -700, 1), (84, -744), (92, -800), (134, -836), (182, -826), (204, -788), (206, -766, 1), (226, -742), (210, -732, 1), (214, -712), (200, -690), (160, -678), (138, -660, 1)])
    if tete == 'casquette': k += P([(82, -790, 1), (76, -832), (116, -866), (176, -858), (210, -818), (256, -796, 1), (250, -782), (206, -790, 1), (140, -806)])
    elif tete == 'fichu': k += P([(70, -690, 1), (56, -770), (80, -846), (146, -870), (200, -830), (206, -790, 1), (170, -800), (150, -740), (156, -680, 1)])+P([(74, -720), (10, -736), (-30, -704, 1), (16, -700), (60, -690)])
    elif tete == 'nu': k += P([(86, -780), (74, -830), (110, -868), (170, -864), (206, -826), (204, -796, 1), (150, -816)])
    return q+g(f'rotate({pen} 20 -400)', t+k)
def chevalement(x, y, k):
    """La tour du puits, vue de biais, tordue par le vent : 300 de haut à k = 1."""
    q = T('M-34 0L-14 -236M34 0L16 -236M120 0L18 -228', 9)+T('M-30 -40L28 -84L-26 -84L24 -132L-22 -132L20 -178L-18 -178L17 -222M30 -40L-26 -84M26 -84L-22 -132M22 -132L-18 -178M18 -178L-14 -222M96 -52L66 -126M70 -110L40 -184', 4.5)+T('M-34 -238H38', 9)
    q += '<circle cx="2" cy="-262" r="32" fill="none" stroke="#fff" stroke-width="7"/>'+T('M2 -294V-230M-30 -262H34M-21 -285L25 -239M25 -285L-21 -239', 3.4)+Z0('M-46 -296L2 -318L50 -296V-288H-46Z')+T('M-38 -290V-238M42 -290V-238', 4)
    q += Z0('M-190 0V-58L-140 -84L-90 -58V-74L-40 -96L6 -74V0Z')+Z0('M60 0V-46L112 -72L164 -46V0Z')+Z0('M-172 -60L-168 -236H-150L-144 -60Z')
    return g(f'translate({x} {y}) scale({k})', q)
def foule(n, seed, f, ordre=True):
    """n personnes ; f(u) → (x, y, taille). Renvoie la liste, du fond vers l'avant."""
    r = random.Random(seed); G = []
    for i in range(n):
        u = r.random(); x, y, h = f(u, r); k = r.random()
        b = 'pic' if k < .10 else 'leve' if k < .30 else 'poche' if k < .6 else 'col'; t = ('casquette', 'fichu', 'nu', 'casquette')[r.randrange(4)]
        G.append((y, g(f'translate({x:.0f} {y:.0f}) scale({h/870:.4f})', vent(r.uniform(.55, 1.15), r.uniform(-9, 7), b, t, t == 'fichu' and r.random() < .8)), h, x))
    return sorted(G, key=lambda e: e[0]) if ordre else G


# ============================================================ G : LA GRAVURE SUR BOIS. On part d'un bloc noir ; chaque lumière est une entaille, comme le mineur qui taille.
K2 = 2; YY, XX = np.mgrid[0:H*K2, 0:W*K2].astype('float32')/K2
def taille(ton, u, v, pas, seed, net=.10, ond=.55):
    """Des entailles blanches le long de v, écartées de pas le long de u ; plus ton est grand, plus elles sont larges."""
    h, w = u.shape; r = np.random.default_rng(seed); uu = u+pas*ond*bruit(h, w, 260, seed)+pas*.14*bruit(h, w, 46, seed+1); i = np.floor(uu/pas).astype('int32'); d = np.abs((uu/pas)-i-.5)*2
    al = r.uniform(0, 1, 4096).astype('float32')[i % 4096]; on = np.sin(v/(58+60*al)+al*40+2.2*bruit(h, w, 130, seed+2))      # la gouge s'arrête et repart
    e = ton*(1.0+.35*(al-.5))+.10*bruit(h, w, 20, seed+3)*(ton > .02); e = e*(.35+.65*lisse(-.95, -.35, on)); return lisse(-net, net, e-d)*(ton > .01)
def imprime(blanc, jaune, papier='#ece2cc', encre='#17130f', col='#e2a21a', seed=1):
    h, w = blanc.shape; b = blanc[..., None]; gr = bruit(h, w, 3, seed, 2); manque = lisse(.80, 1.05, gr+.25*bruit(h, w, 90, seed+4))[..., None]*.75       # l'encre qui ne prend pas partout
    j = np.roll(jaune, (5, -6), (0, 1))[..., None]; fond = hexa(papier)*(1-j)+hexa(col)*j; im = hexa(encre)*(1-b)+fond*b; im = im*(1-manque*(1-b))+(fond*.9)*manque*(1-b)
    return cv2.resize(np.clip(im, 0, 255).astype('uint8'), (W, H), interpolation=cv2.INTER_AREA)
def lisere(m, dx, dy, e):
    """Le bord d'une forme, du côté (dx, dy)."""
    h, w = m.shape; return np.clip(m-cv2.GaussianBlur(cv2.warpAffine(m, np.float32([[1, 0, int(-dx*e*K2)], [0, 1, int(-dy*e*K2)]]), (w, h), borderMode=cv2.BORDER_REPLICATE), (0, 0), 1.2), 0, 1)
def G1():
    """« Il cherchait juste du travail. » La nuit, le vent, et au loin trois feux."""
    fx, fy = 806, 760; feux = [(706, 822, 17), (806, 800, 24), (900, 826, 15)]
    R = np.hypot(XX-fx, (YY-fy)*1.15); A = np.arctan2(YY-fy, XX-fx); sol = YY-(968+46*np.sin(XX/230+.6)+.05*(XX-200)); ciel = sol < 0
    u = R*(1+.10*np.sin(A*2+1.1))+26*np.sin(A*3+R/260); v = A*R; ton = .80*np.exp(-R/300)+.24*lisse(.0, .9, np.sin(A*1.6+R/170))+.06; b = taille(np.where(ciel, ton, 0), u, v, 13, 3, ond=.25)
    for k, s in ((21, 40), (29, 60)): pass
    us = sol*(1+.0006*XX)+10*np.sin(XX/85+sol/40); ts = np.clip(.60-.0011*sol+.30*np.exp(-((XX-fx)/260)**2)*np.exp(-sol/170), .10, .95)+.12*np.sin(XX/120+sol/22); b = np.maximum(b, taille(np.where(~ciel, ts, 0), us, XX, 17, 9))
    loin = svg(chevalement(806, 880, .78)+Z0('M420 960Q520 900 640 880L1100 872V1000H420Z'), K2); b = b*(1-loin)+loin*taille(loin*.20, YY-.2*XX, XX, 9, 12)
    et = svg(g('translate(330 1226) scale(.92)', vent(1.05, 4)), K2); omb = svg(g('translate(330 1222) skewX(64) scale(.92 -.34)', vent(1.05, 4)), K2); b = b*(1-omb*.97)
    halo = cv2.GaussianBlur(et, (0, 0), 3); b = np.maximum(b, lisse(.10, .30, halo)*(1-lisse(.5, .6, halo))*.0); b = b*(1-et)
    b = np.maximum(b, lisere(et, 1, -.25, 9)*(.55+.45*(np.sin((XX*.4+YY)/3.4) > -.3))*et)
    px, py = (XX-330)/.92, (YY-1226)/.92; b = np.maximum(b, taille(.20*lisse(20, 130, px)*(py > -690)*(py < -360), py+px*.5, px, 26, 15, ond=.2)*et); b = np.maximum(b, svg(g('translate(330 1226) scale(.92) rotate(4 20 -400)', T('M52 -610Q120 -560 138 -552L140 -640M-40 -600Q-30 -500 40 -430M-120 -350Q-60 -372 90 -384', 6)), K2)*et)
    f = sum(svg(P([(x-r, y+r, 1), (x-r*.8, y-r*.3), (x-r*.2, y-r*1.9), (x+r*.15, y-r*.9), (x+r*.5, y-r*2.5), (x+r, y-r*.2), (x+r, y+r, 1)]), K2) for x, y, r in feux); b = np.maximum(b, f)
    lu = np.clip(f+np.exp(-np.hypot(XX-fx, (YY-820)*1.5)/150)*1.25, 0, 1); return imprime(b, lisse(.42, .62, lu+.10*bruit(H*K2, W*K2, 60, 8)))
def G2():
    """« les mineurs se mettent en grève. » La foule descend comme une coulée."""
    R = np.hypot(XX+60, YY-60); A = np.arctan2(YY-60, XX+60); b = taille(.30+.62*(np.sin(A*34+.5*np.sin(R/90)) > .1)*np.ones_like(R), A*560, R, 13, 5)
    G = foule(120, 7, lambda u, r: ((x := r.uniform(-90, 1130)), 560+.44*x+(z := u**1.1)*960-110, 170+370*z)); J = np.zeros_like(b); rr = random.Random(3)
    plaine = svg(P([(-20, 470), (260, 560), (560, 720), (820, 850), (1100, 940, 1), (1100, 1400, 1), (-20, 1400, 1)]), K2); b = b*(1-plaine)
    for y, q, h, x in G:
        m = svg(q, K2); y0, y1 = max(0, int((y-h*1.5)*K2)), min(H*K2, int((y+20)*K2)); x0, x1 = max(0, int((x-h*.6)*K2)), min(W*K2, int((x+h*.7)*K2))
        if y1 <= y0 or x1 <= x0: continue
        s = np.s_[y0:y1, x0:x1]; mm = m[s]; l = lisse(.35, .6, lisere(mm, -.75, -.66, 1.6+h*.011)); haut = lisse(-.30, -.62, (YY[s]-y)/h); cou = cv2.dilate(mm, np.ones((7, 7))); hach = (np.sin((XX[s]*.5+YY[s])/(1.1+h*.006)) > .1)
        b[s] = b[s]*(1-cou)+np.maximum(l*haut, l*(1-haut)*hach*.0)+0*mm
        if h > 200: b[s] = np.maximum(b[s], taille(mm*.20*lisse(-.12, -.34, (XX[s]-x)/h+.1)*lisse(-.72, -.5, (YY[s]-y)/h), YY[s]-(XX[s]-x)*.4, XX[s], h*.038, int(x+900), ond=.2)*mm)
    return imprime(b, 1-plaine)


# ============================================================ F : LE FUSAIN. Le film est dessiné avec du charbon.
def fusain(D, touches, seed=2, papier='#e8e0d0', noir='#1b1917', craie=None, ccol='#eaa21d', clair=None):
    """D : la noirceur voulue, de 0 à 1. touches : l'angle des coups de bâton, en degrés."""
    h, w = D.shape; grain = bruit(h, w, 2.2, seed, 1)*.55+bruit(h, w, 5, seed+1, 2)*.45; n = np.random.default_rng(seed+2).uniform(-1, 1, (h, w)).astype('float32'); k = 61; ker = np.zeros((k, k), 'float32'); a = math.radians(touches)
    for i in np.linspace(-30, 30, 200): ker[int(round(30+i*S(a))), int(round(30+i*C(a)))] = 1
    coups = cv2.filter2D(n, -1, ker/ker.sum()); coups = coups/coups.std()*.34; coups = cv2.GaussianBlur(coups, (0, 0), .8)
    d = D+.13*bruit(h, w, 150, seed+5, 3)*(D > .03)*(1-D*.5); x = lisse(-.42, .42, d*1.55-.62+grain*.42+coups*.50*(1-d*.55)); x = .86*x+.14*cv2.GaussianBlur(x, (0, 0), 7); x = np.where(D > .004, x, x*.0+.03*(grain > .6))
    im = hexa(papier)+(grain*5+bruit(h, w, 300, seed+9)*5)[..., None]
    if craie is not None: c = lisse(-.35, .35, craie*1.5-.55+grain*.45+coups*.3)[..., None]; im = im*(1-c)+hexa(ccol)*c
    im = im*(1-x[..., None])+hexa(noir)*x[..., None]
    if clair is not None: c = lisse(-.3, .3, clair*1.5-.6+grain*.45)[..., None]; im = im*(1-c)+hexa(papier)*1.03*c
    return np.clip(im, 0, 255).astype('uint8')
y_, x_ = np.mgrid[0:H, 0:W].astype('float32')
flou = lambda m, s: cv2.GaussianBlur(m, (0, 0), s)
def traine(m, l, a=0):
    """La trace du doigt : le charbon étalé dans une direction."""
    ker = np.zeros((2*l+1, 2*l+1), 'float32')
    for i in np.linspace(0, l, 3*l): ker[int(round(l+i*S(a))), int(round(l+i*C(a)))] = 1-i/l*.9
    return cv2.filter2D(m, -1, ker/ker.sum())
def F1():
    """Le même matin. Une montagne de charbon, et un homme."""
    t = svg(P([(300, 1010, 1), (420, 820), (560, 560), (690, 330), (770, 250), (850, 300), (960, 470), (1120, 640, 1), (1120, 1010, 1)])); n = bruit(H, W, 90, 3, 3); D = .05+.20*lisse(900, 0, y_)*(1+.7*n); D += .10*lisse(700, 1000, y_)
    D = np.maximum(D, flou(t, 5)*(.80+.20*bruit(H, W, 60, 4, 3)+.10*lisse(300, 900, y_))); D = np.maximum(D, .5*traine(flou(t, 9), 120, math.pi)*.9)
    eb = bruit(H, W, (26, 70), 6, 2); D = D-t*.34*lisse(.25, .9, eb)*lisse(1080, 500, x_)
    ch = svg(chevalement(330, 1006, 1.28)); fum = svg(P([(108, 690), (80, 610), (150, 540), (260, 520), (420, 440), (620, 400), (700, 300), (520, 330), (330, 390), (170, 450), (60, 540), (70, 640)])); D = np.maximum(D, flou(ch, 1.2)*.92); D = np.maximum(D, traine(flou(ch, 3), 60, -.1)*.5); D = np.maximum(D, flou(fum, 26)*.72*(1+.4*n))
    neige = lisse(996, 1012, y_+6*bruit(H, W, 60, 8)); D = D*(1-neige)+neige*(.03+.13*lisse(.1, .8, bruit(H, W, (240, 26), 9, 2))+.10*lisse(1150, 1360, y_)); D = np.maximum(D, .9*svg(T('M-10 1008Q300 1000 520 1010T1100 1004', 4)))
    et = svg(g('translate(556 1236) scale(.222)', vent(1.0, 4))); om = svg(g('translate(556 1236) skewX(-66) scale(.222 -.12)', vent(1.0, 4))); D = np.maximum(D, flou(om, 3)*.55); D = np.maximum(D, et*1.0); pas_ = ''.join(f'<ellipse cx="{506-i*37-(i*i)*.5:.0f}" cy="{1240+i*6+(8 if i % 2 else 0)}" rx="{9+i*.5}" ry="{3.4+i*.2}"/>' for i in range(13)); D = np.maximum(D, svg(pas_)*.5)
    lu = svg('<circle cx="322" cy="952" r="9"/><circle cx="268" cy="966" r="6"/><circle cx="436" cy="972" r="6"/>'); cr = np.clip(flou(lu, 20)*5+flou(lu, 6)*2+lu, 0, 1); D = D*(1-.92*np.clip(flou(lu, 7)*2.2+lu, 0, 1)); return fusain(D, -52, craie=cr*lisse(1.1, .2, D+.15))
def F2():
    """Ils arrivent. On ne distingue pas encore les visages."""
    r = random.Random(12); n = bruit(H, W, 120, 5, 3); D = .10+.16*lisse(700, 0, y_)*(1+n)
    def buste(x, y, k, t):                                   # de face, sans visage : des épaules, une tête, une coiffe
        q = P([(-44, -150), (-120, -122), (-166, -50), (-186, 120), (-196, 900, 1), (196, 900, 1), (186, 120), (166, -50), (120, -122), (44, -150)])+P([(-42, -130, 1), (-50, -190), (-64, -240), (-58, -310), (0, -346), (58, -310), (64, -240), (50, -190), (42, -130, 1)])
        q += P([(-70, -286, 1), (-84, -330), (-50, -376), (16, -388), (72, -362), (90, -316), (74, -282, 1), (0, -298)]) if t == 0 else P([(-86, -120, 1), (-92, -240), (-62, -350), (0, -376), (62, -350), (92, -240), (86, -120, 1)]) if t == 1 else P([(-66, -250), (-74, -320), (-36, -366), (30, -368), (74, -318), (66, -250), (40, -310), (-36, -312)])
        return g(f'translate({x:.0f} {y:.0f}) scale({k:.3f})', q)
    for j, (y, k, d, e) in enumerate(((560, .20, .26, 7), (604, .27, .36, 5), (668, .37, .48, 4), (760, .52, .62, 3), (892, .74, .80, 2), (1110, 1.08, .98, 1.2))):
        pas = 340*k; m = svg(''.join(buste(x*pas+r.uniform(-.25, .25)*pas-40, y+r.uniform(-.16, .16)*300*k, k*r.uniform(.9, 1.08), r.choice((0, 0, 1, 2))) for x in range(int(1200/pas)+2))); m = flou(m, e); D = D*(1-m)+m*(d+.10*bruit(H, W, 50, 20+j, 3)); bord = np.clip(m-np.roll(flou(m, 2), (7, 5), (0, 1)), 0, 1); D = D-bord*.62*d
    pi = Z0('M-11 1000L11 1000L9 -40H-9Z')+P([(-210, 40, 1), (-110, -22), (-30, -46, 1), (30, -46, 1), (120, -18), (196, 30, 1), (120, 12), (30, 6, 1), (-30, 6, 1), (-110, 10)]); D = np.clip(D, 0, 1); px = svg(g('translate(196 596) rotate(-24)', pi)+g('translate(742 486) rotate(17) scale(1.1)', pi)+g('translate(960 640) rotate(-14) scale(.7)', pi)); D = np.maximum(D, flou(px, 1.4)*.97)
    lu = svg('<ellipse cx="470" cy="1016" rx="26" ry="36"/>'); c = np.clip(flou(lu, 90)*9+flou(lu, 26)*2.4, 0, 1); D = D*(1-.80*np.clip(flou(lu, 60)*7+lu, 0, 1)); D = np.maximum(D, svg(T('M434 964V1066M506 964V1066M428 962H512M424 1070H516M446 958Q470 900 494 958', 10))*.95); return fusain(D, 64, seed=7, craie=c*.95)


# ============================================================ P : LE PAPIER DÉCHIRÉ. La terre est une pile de feuilles ; la grève, une déchirure.
def papier(c, seed, fibre=7):
    a = bruit(H, W, 3, seed, 2)*4+bruit(H, W, 420, seed+1)*6+bruit(H, W, (90, 4), seed+2)*2.4; r = random.Random(seed); f = svg(''.join(T(f'M{(x := r.uniform(0, W)):.0f} {(y := r.uniform(0, H)):.0f}q{r.uniform(-20, 20):.0f} {r.uniform(-20, 20):.0f} {r.uniform(-40, 40):.0f} {r.uniform(-30, 30):.0f}', .9) for _ in range(260))); s = 1 if hexa(c).mean() < 120 else -1
    return hexa(c)+(a+s*f*fibre*2)[..., None]
class Pile:
    def __init__(s, c, seed=1): s.im = papier(c, seed); s.n = seed
    def pose(s, m, c, amp=16, fibre=11, omb=16, bord='#efe7d8', dy=7):
        """Une feuille de plus. amp : la déchirure ; 0 : découpée aux ciseaux."""
        s.n += 11; sd = dist(m); z = bruit(H, W, 62, s.n, 4)*amp+bruit(H, W, 7, s.n+1, 2)*amp*.22; haut = sd+z; bas = haut+(fibre*(.55+.9*np.abs(bruit(H, W, 74, s.n+2, 2)))+bruit(H, W, 4, s.n+3)*2.6 if fibre else 0)
        a, b = lisse(-1, 1, haut)[..., None], lisse(-1, 1, bas)[..., None]; o = cv2.warpAffine(flou(b[..., 0], omb), np.float32([[1, 0, 4], [0, 1, dy]]), (W, H), borderMode=cv2.BORDER_REPLICATE)[..., None]; s.im = s.im*(1-.50*o*(1-b)); s.im = s.im*(1-b)+papier(bord, s.n+5)*b; s.im = s.im*(1-a)+papier(c, s.n+6)*a; return s
    def fin(s): return np.clip(s.im, 0, 255).astype('uint8')
def P1():
    """Il marche sur la neige ; il ne sait pas ce qu'il y a dessous."""
    b = lambda y, d=0, a=26, w=300: P([(-60, y)]+[(x, y+a*S(x/w*2+d)) for x in range(60, 1100, 160)]+[(1160, y), (1160, 1500, 1), (-60, 1500, 1)]); s = Pile('#8d9a9b', 3)
    s.pose(svg(P([(-60, 190), (300, 120), (700, 210), (1160, 130), (1160, 1500, 1), (-60, 1500, 1)])), '#a9b3b0').pose(svg(P([(520, 470, 1), (700, 300), (800, 236), (900, 300), (1140, 450, 1), (1140, 600, 1), (520, 600, 1)])), '#5f6b6e', 10)
    s.pose(svg(chevalement(250, 452, .92)), '#1d1b1a', 1.0, 0, 5).pose(svg(b(436, 1)), '#f1ece0', 12, 8).pose(svg(g('translate(640 500) scale(.17)', vent(1, 3))), '#1d1b1a', .6, 0, 4, dy=4)
    for y, c, d in ((560, '#8a6b4c', 0), (650, '#5d4634', 2), (742, '#3a322c', 4), (842, '#23201e', 1)): s.pose(svg(b(y, d, 20, 260)), c, 17, 12)
    trou = svg(P([(300, 1100), (330, 1020), (470, 976), (640, 984), (790, 1030), (830, 1100), (770, 1160), (600, 1178), (420, 1168)])); s.pose(1-trou, '#1b1918', 0, 0, 1) if False else None
    s.pose(trou, '#e9a81f', 14, 15, 2, dy=0); s.pose(svg(P([(330, 1174, 1), (420, 1150), (600, 1156), (780, 1146, 1), (790, 1200, 1), (330, 1200, 1)])), '#23201e', 5, 0, 3)
    corps = M([(0, 0), (64, -18), (20, -70)], (11, 15, 20))+M([(20, -66), (66, -104), (104, -92)], (24, 24, 17))+'<circle cx="124" cy="-104" r="17"/>'+P([(108, -112, 1), (112, -126), (136, -126), (146, -108, 1)])+M([(86, -96), (120, -66), (150, -84)], (10, 8, 6))+T('M108 -52L206 -112', 6)+P([(186, -142, 1), (206, -122), (212, -84, 1), (198, -110)]); s.pose(svg(g('translate(470 1152) scale(.92)', corps)), '#171513', .5, 0, 4, dy=3)
    s.pose(svg(T('M700 1010V1040', 3)+Z0('M688 1040H712V1078H688Z')), '#171513', .3, 0, 3, dy=3).pose(svg(Z0('M694 1046H706V1068H694Z')), '#fdf3d2', .2, 0, 1, dy=0)
    for y, c, d in ((1236, '#3a322c', 2), (1310, '#15130f', 0)): s.pose(svg(b(y, d, 16, 220)), c, 15, 11)
    return s.fin()
def P2():
    """La feuille noire se déchire, et le bord de la déchirure, c'est eux."""
    s = Pile('#e9a81f', 5); s.pose(svg(P([(-60, 300), (300, 250), (700, 320), (1160, 240), (1160, 1500, 1), (-60, 1500, 1)])), '#d78f16', 16, 0, 6); s.pose(svg(P([(-60, -60, 1), (1160, -60, 1), (1160, 230), (980, 150), (760, 250), (560, 130), (330, 240), (140, 160), (-60, 260)])), '#1b1918', 24, 20, 20)
    r = random.Random(5)
    for j, (y, h, c) in enumerate(((640, 250, '#7d6a52'), (800, 340, '#4a4038'), (1000, 470, '#1b1918'))):
        q = ''.join(g(f'translate({x+r.uniform(-20, 20):.0f} {y+r.uniform(-20, 24)+h*.55:.0f}) scale({h/870*r.uniform(.92, 1.08):.3f})', vent(r.uniform(.6, 1.1), r.uniform(-10, 4), ('leve', 'col', 'pic', 'poche', 'leve')[(i*2+j) % 5], ('casquette', 'fichu', 'nu')[(i+j) % 3])) for i, x in enumerate(range(-20, 1160, int(h*.40)))); s.pose(svg(q+Z0(f'M-60 {y+h*.02}H1160V1500H-60Z')), c, 2.0, 6, 14)
    return s.fin()


# ============================================================ C : LE CÂBLE. Un seul fil, du début à la fin : il dessine tout, et c'est lui qui relie les plans.
def contour(q, sol):
    """La silhouette posée sur son sol, suivie d'un seul trait, de gauche à droite."""
    m = ((svg(q, 2)+svg(Z0(f'M-20 {sol}H1100V1380H-20Z'), 2)) > .5).astype('uint8'); m = (flou(m.astype('float32'), 2.4) > .5).astype('uint8'); m = cv2.copyMakeBorder(m, 4, 4, 4, 4, cv2.BORDER_CONSTANT, value=0); c = max(cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=len)[:, 0, :].astype('float32')/2-2
    return c
def trait(im, pts, col, w, seed=1, flux=.22):
    """Le fil : une épaisseur qui respire, un petit tremblé."""
    pts = np.asarray(pts, 'float32'); d = np.r_[0, np.cumsum(np.hypot(*np.diff(pts, axis=0).T))]; n = max(2, int(d[-1]/2)); u = np.linspace(0, d[-1], n); q = np.c_[np.interp(u, d, pts[:, 0]), np.interp(u, d, pts[:, 1])]; r = np.random.default_rng(seed)
    b = np.interp(np.arange(n), np.arange(0, n+40, 40), r.uniform(-1, 1, len(np.arange(0, n+40, 40)))); q[:, 0] += .7*b; q[:, 1] += .7*np.roll(b, 17); K = 4
    for i in range(n-1): cv2.line(im, tuple(int(a*2*8) for a in q[i]), tuple(int(a*2*8) for a in q[i+1]), col, max(1, int(round(w*2*(1+flux*b[i])))), cv2.LINE_AA, 3)
    return im
def toile(seed): h, w = H*2, W*2; return np.clip(np.array([17, 16, 17], 'float32')+(bruit(h, w, 4, seed, 2)*3+bruit(h, w, 500, seed+1)*4)[..., None], 0, 255).astype('uint8').copy()
CR, JA = (238, 230, 212), (240, 176, 34)
reduit = lambda im: cv2.resize(im, (W, H), interpolation=cv2.INTER_AREA)
def courbe(pts, n=14):
    Q = []
    for i in range(len(pts)-1):
        a, b, c, d = (np.array(pts[min(max(i+k, 0), len(pts)-1)], float) for k in (-1, 0, 1, 2))
        for u in np.linspace(0, 1, n, endpoint=False): Q.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    return Q+[pts[-1]]
def ouvre(c, sol):
    """Coupe le contour fermé : on garde la ligne du haut, du bord gauche au bord droit."""
    i = int(np.argmin(np.hypot(c[:, 0]-0, c[:, 1]-sol))); c = np.roll(c, -i, 0); j = int(np.argmin(np.hypot(c[:, 0]-W, c[:, 1]-sol))); a, b = c[:j], c[j:][::-1]; h = a if a[:, 1].mean() < b[:, 1].mean() else b; return h[(h[:, 0] > .5) & (h[:, 0] < W-.5)]
def C1():
    """Le fil part de gauche, fait l'homme, fait la mine, passe sur la roue et descend au fond chercher la lampe."""
    im = toile(3); s = 620; c = ouvre(contour(g('translate(300 620) scale(.50)', vent(1.05, 4)), s), s); c = c[c[:, 0] < 690]; trait(im, c, CR, 5.2, 2)
    L = [(690, 620), (712, 620), (752, 380), (748, 372), (742, 372), (790, 372), (786, 380), (768, 380)]; trait(im, [(690, 620), (716, 620), (752, 372), (800, 372), (834, 620), (716, 620), (826, 560), (728, 540), (818, 492), (738, 466), (808, 420), (748, 400), (804, 372), (752, 372)], CR, 4, 4)
    a = np.linspace(math.pi*.5, math.pi*3.35, 90); ro = [(776+46*C(t), 326+46*S(t)) for t in a]; trait(im, [(776, 372)]+ro, CR, 5.2, 5); trait(im, [ro[-1], (824, 700), (776, 800), (776, 900)], CR, 4, 6) if False else None
    for t in range(4): trait(im, [(776+44*C(t*math.pi/4), 326+44*S(t*math.pi/4)), (776-44*C(t*math.pi/4), 326-44*S(t*math.pi/4))], CR, 2, 7+t)
    trait(im, [(834, 620), (880, 620), (880, 548), (936, 512), (992, 548), (992, 620), (1090, 622)], CR, 5.2, 8)
    trait(im, courbe([(822, 326), (820, 400), (806, 620), (802, 800), (812, 930), (770, 1010), (690, 1000), (668, 940), (720, 916), (742, 968), (680, 1036), (590, 1040), (552, 1066), (548, 1100)]), CR, 5.2, 9, .1)
    la = [(548, 1100), (520, 1112), (518, 1128), (578, 1128), (576, 1112), (548, 1100)]; trait(im, la, JA, 5, 10); trait(im, [(524, 1128), (516, 1200), (580, 1200), (572, 1128)], JA, 5, 11); trait(im, [(548, 1188), (534, 1172), (550, 1142), (562, 1172), (548, 1188)], JA, 4.4, 12)
    ca = contour(g('translate(330 1290) scale(.36)', M([(-130, -14), (0, -40), (60, -190)], (26, 40, 60))+M([(20, -60), (110, -14)], (40, 22))+M([(60, -190), (200, -300), (300, -290)], (66, 64, 40))+P([(290, -270, 1), (270, -340), (310, -400), (376, -396), (404, -350), (420, -320), (400, -300), (396, -262), (340, -244, 1)])+P([(272, -344, 1), (282, -410), (340, -430), (400, -400), (446, -372, 1), (396, -366)])+M([(230, -270), (340, -170), (440, -230)], (34, 26, 18))), 1290); ca = ouvre(ca, 1290); ca = ca[ca[:, 0] < 530]; trait(im, ca, CR, 5, 13); trait(im, [(530, 1290), (600, 1292), (700, 1286), (880, 1294), (1090, 1288)], CR, 5, 14); trait(im, [(488, 1206), (590, 1244), (640, 1150)], CR, 4, 15) if False else None
    trait(im, courbe([(318, 318), (352, 352), (376, 346), (375, 300)]), CR, 3.6, 31); trait(im, courbe([(272, 380), (262, 420), (330, 436)]), CR, 3.6, 32)
    b = np.zeros((H*2, W*2), 'float32'); cv2.circle(b, (1096, 2330), 150, 1, -1); im = np.clip(im+(cv2.GaussianBlur(b, (0, 0), 90)*.16)[..., None]*hexa('#f0b022'), 0, 255).astype('uint8'); return reduit(im)
def C2():
    """La grève : le même fil, lancé d'un seul geste, fait toute la foule. En haut, le câble de la mine est coupé."""
    im = toile(5); r = random.Random(9)
    for j, (sol, h) in enumerate(((560, 190), (690, 250), (850, 330), (1050, 440), (1300, 580))):
        q = ''.join(g(f'translate({x+r.uniform(-18, 18):.0f} {sol+6}) scale({h/870*r.uniform(.9, 1.08):.3f})', vent(r.uniform(.5, 1.0), r.uniform(-12, 2), ('leve', 'col', 'poche', 'pic', 'col', 'leve')[(i*5+j) % 6], ('casquette', 'fichu', 'nu')[(i+2*j) % 3], (i+2*j) % 3 == 1)) for i, x in enumerate(range(-30+j*17, 1160, int(h*.52)))); m = svg(q, 2); im = (im*(1-.985*m[..., None])+np.array([17, 16, 17])*.985*m[..., None]).astype('uint8'); pen = S(j*1.3)*20
        c = ouvre(contour(q, sol), sol); k = j/4; trait(im, c, tuple(int(a*(.42+.58*k)) for a in CR), 2.4+2.9*k, 20+j)
    trait(im, [(812, -10), (808, 120), (816, 236)], CR, 6, 40, .05)
    for a, l in ((-.5, 46), (-.1, 60), (.35, 52), (.8, 34)): trait(im, [(816, 232), (816+l*S(a)*.6, 232+l*.6), (816+l*S(a)*1.5, 232+l)], CR, 2.4, int(50+a*10))
    trait(im, [(1090, 1302), (960, 1326), (800, 1318), (640, 1334), (430, 1322), (200, 1336), (-10, 1324)], JA, 6, 45); return reduit(im)


I = {'G1': ('1 · GRAVURE · il arrive', G1), 'F1': ('2 · FUSAIN · il arrive', F1), 'P1': ('3 · PAPIER DÉCHIRÉ · il arrive', P1), 'C1': ('4 · LE CÂBLE · il arrive', C1),
     'G2': ('1 · GRAVURE · la grève', G2), 'F2': ('2 · FUSAIN · la grève', F2), 'P2': ('3 · PAPIER DÉCHIRÉ · la grève', P2), 'C2': ('4 · LE CÂBLE · la grève', C2)}
if __name__ == '__main__':
    O = Path('out/germinal-atelier-4'); O.mkdir(parents=True, exist_ok=True)
    for k in sys.argv[1:] or I: Image.fromarray(I[k][1]()).save(O/f'{k}.png')
    F_ = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 23); w, h = 480, 604; im = Image.new('RGB', (4*(w+14)+14, 2*(h+54)+14), '#f4efe4'); d = ImageDraw.Draw(im)
    for i, k in enumerate(I):
        x, y = 14+i % 4*(w+14), 14+i//4*(h+54); d.text((x, y), I[k][0], '#241e21', font=F_)
        if (O/f'{k}.png').exists(): im.paste(Image.open(O/f'{k}.png').resize((w, h), Image.LANCZOS), (x, y+36))
    im.save(O/'feuille.jpg', quality=93)
