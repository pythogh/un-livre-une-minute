"""Germinal au fusain (choisi le 1er janvier 2027) : un film sur le charbon, dessiné au charbon.
Papier, noir, gomme, et une seule craie : jaune pour les lampes, verte une seule fois, au printemps. Images fixes de l'atelier, tour 5.

    python3 livres/12-zola-germinal/affiche/fusain.py [01 02 …]   → out/germinal-fusain/"""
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
    if tete == 'casquette': k += P([(78, -776, 1), (54, -826), (84, -876), (160, -890), (222, -858), (226, -820, 1), (246, -796, 1), (240, -784), (204, -792, 1), (140, -800)])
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
def arrive():
    """Le même matin. Une montagne de charbon, et un homme."""
    t = svg(P([(300, 1010, 1), (420, 820), (560, 560), (690, 330), (770, 250), (850, 300), (960, 470), (1120, 640, 1), (1120, 1010, 1)])); n = bruit(H, W, 90, 3, 3); D = .05+.20*lisse(900, 0, y_)*(1+.7*n); D += .10*lisse(700, 1000, y_)
    D = np.maximum(D, flou(t, 5)*(.80+.20*bruit(H, W, 60, 4, 3)+.10*lisse(300, 900, y_))); D = np.maximum(D, .5*traine(flou(t, 9), 120, math.pi)*.9)
    eb = bruit(H, W, (26, 70), 6, 2); D = D-t*.34*lisse(.25, .9, eb)*lisse(1080, 500, x_)
    ch = svg(chevalement(330, 1006, 1.28)); fum = svg(P([(108, 690), (80, 610), (150, 540), (260, 520), (420, 440), (620, 400), (700, 300), (520, 330), (330, 390), (170, 450), (60, 540), (70, 640)])); D = np.maximum(D, flou(ch, 1.2)*.92); D = np.maximum(D, traine(flou(ch, 3), 60, -.1)*.5); D = np.maximum(D, flou(fum, 26)*.72*(1+.4*n))
    neige = lisse(996, 1012, y_+6*bruit(H, W, 60, 8)); D = D*(1-neige)+neige*(.03+.13*lisse(.1, .8, bruit(H, W, (240, 26), 9, 2))+.10*lisse(1150, 1360, y_)); D = np.maximum(D, .9*svg(T('M-10 1008Q300 1000 520 1010T1100 1004', 4)))
    et = svg(g('translate(556 1236) scale(.222)', vent(1.0, 4))); om = svg(g('translate(556 1236) skewX(-66) scale(.222 -.12)', vent(1.0, 4))); D = np.maximum(D, flou(om, 3)*.55); D = np.maximum(D, et*1.0); pas_ = ''.join(f'<ellipse cx="{506-i*37-(i*i)*.5:.0f}" cy="{1240+i*6+(8 if i % 2 else 0)}" rx="{9+i*.5}" ry="{3.4+i*.2}"/>' for i in range(13)); D = np.maximum(D, svg(pas_)*.5)
    lu = svg('<circle cx="322" cy="952" r="9"/><circle cx="268" cy="966" r="6"/><circle cx="436" cy="972" r="6"/>'); cr = np.clip(flou(lu, 20)*5+flou(lu, 6)*2+lu, 0, 1); D = D*(1-.92*np.clip(flou(lu, 7)*2.2+lu, 0, 1)); return fusain(D, -52, craie=cr*lisse(1.1, .2, D+.15))
def greve():
    """Ils arrivent. On ne distingue pas encore les visages."""
    r = random.Random(12); n = bruit(H, W, 120, 5, 3); D = .10+.16*lisse(700, 0, y_)*(1+n)
    def buste(x, y, k, t):                                   # de face, sans visage : des épaules, une tête, une coiffe
        q = P([(-44, -150), (-120, -122), (-166, -50), (-186, 120), (-196, 900, 1), (196, 900, 1), (186, 120), (166, -50), (120, -122), (44, -150)])+P([(-42, -130, 1), (-50, -190), (-64, -240), (-58, -310), (0, -346), (58, -310), (64, -240), (50, -190), (42, -130, 1)])
        q += P([(-70, -286, 1), (-84, -330), (-50, -376), (16, -388), (72, -362), (90, -316), (74, -282, 1), (0, -298)]) if t == 0 else P([(-86, -120, 1), (-92, -240), (-62, -350), (0, -376), (62, -350), (92, -240), (86, -120, 1)]) if t == 1 else P([(-66, -250), (-74, -320), (-36, -366), (30, -368), (74, -318), (66, -250), (40, -310), (-36, -312)])
        return g(f'translate({x:.0f} {y:.0f}) scale({k:.3f})', q)
    for j, (y, k, d, e) in enumerate(((560, .20, .26, 7), (604, .27, .36, 5), (668, .37, .48, 4), (760, .52, .62, 3), (892, .74, .80, 2), (1110, 1.08, .98, 1.2))):
        pas = 340*k; m = svg(''.join(buste(x*pas+r.uniform(-.25, .25)*pas-40, y+r.uniform(-.16, .16)*300*k, k*r.uniform(.9, 1.08), r.choice((0, 0, 1, 2))) for x in range(int(1200/pas)+2))); m = flou(m, e); D = D*(1-m)+m*(d+.10*bruit(H, W, 50, 20+j, 3)); bord = np.clip(m-np.roll(flou(m, 2), (7, 5), (0, 1)), 0, 1); D = D-bord*.62*d
    pi = Z0('M-10 1000L10 1000L9 -66H-9Z')+P([(-186, 16, 1), (-100, -16), (-26, -30, 1), (26, -30, 1), (100, -20), (168, 0, 1), (172, 12, 1), (100, 4), (26, 6, 1), (-26, 6, 1), (-100, 4)]); D = np.clip(D, 0, 1); px = svg(g('translate(206 560) rotate(-34)', pi)+g('translate(770 430) rotate(22) scale(1.05)', pi)+g('translate(960 600) rotate(-12) scale(.7)', pi)+g('translate(420 640) rotate(14) scale(.5)', pi)); D = np.maximum(D, flou(px, 1.3)*.97)
    lu = svg('<ellipse cx="470" cy="1016" rx="26" ry="36"/>'); c = np.clip(flou(lu, 90)*9+flou(lu, 26)*2.4, 0, 1); D = D*(1-.80*np.clip(flou(lu, 60)*7+lu, 0, 1)); D = np.maximum(D, svg(T('M434 964V1066M506 964V1066M428 962H512M424 1070H516M446 958Q470 900 494 958', 10))*.95); return fusain(D, 64, seed=7, craie=c*.95)



# ------------------------------------------------------------ les autres corps
def sym(P_): return P_+[(-a[0], *a[1:]) for a in P_[::-1]]
def debout(tete='casquette', jupe=False):
    """De dos ou de face, 860 de haut : les épaules tombent, les mains sont dans les poches."""
    if jupe: q = P(sym([(0, -700), (44, -694), (112, -650), (140, -560), (120, -450), (96, -410), (130, -240), (168, -14, 1), (0, 0)]))
    else:
        q = ''.join(M([(s_*46, -350), (s_*52, -190), (s_*60, -36)], (54, 38, 26))+P([(s_*34, -54, 1), (s_*86, -54, 1), (s_*96, -20), (s_*92, 2, 1), (s_*32, 2, 1)]) for s_ in (-1, 1))
        q += P(sym([(0, -712), (38, -706), (74, -680), (124, -650), (150, -580), (164, -480), (150, -424), (122, -396), (126, -330, 1), (0, -320)]))
    q += P(sym([(0, -858), (38, -848), (54, -806), (50, -762), (38, -730), (40, -690, 1)]))
    if tete == 'casquette': q += P([(-58, -798, 1), (-78, -822), (-66, -862), (-10, -884), (52, -872), (80, -832), (62, -798, 1), (0, -790)])
    elif tete == 'fichu': q += P(sym([(0, -880), (48, -864), (68, -806), (62, -742), (84, -676, 1), (0, -650)]))
    return q
def pousse():
    """Catherine : le corps couché contre la berline, 520 de haut."""
    q = M([(0, -300), (-74, -176), (-214, -66)], (62, 42, 26))+P([(-240, -86, 1), (-254, -50), (-214, -18), (-160, 0, 1), (-148, -16), (-184, -60), (-196, -84, 1)])+M([(10, -300), (106, -206), (60, -44)], (64, 46, 28))+P([(32, -60, 1), (30, 0, 1), (132, 0, 1), (138, -16), (96, -40), (90, -60, 1)])
    q += P([(-62, -290), (-50, -360), (40, -440), (150, -486), (230, -480), (262, -430), (236, -376), (150, -330), (60, -256), (-30, -240)])+M([(226, -440), (300, -352), (404, -356)], (34, 25, 18))+M([(214, -430), (262, -326), (404, -320)], (32, 24, 17))
    return q+P([(240, -430, 1), (252, -500), (290, -546), (348, -548), (384, -516), (392, -490, 1), (410, -468), (396, -458, 1), (396, -430), (366, -408), (310, -404)])
def berline(): return Z0('M0 -330L40 -66H430L470 -330Z')+P([(0, -326, 1), (50, -380), (120, -372), (170, -430), (240, -410), (310, -440), (380, -388), (430, -392), (470, -326, 1)])+''.join(f'<circle cx="{x}" cy="-44" r="44"/>' for x in (110, 360))
def assis():
    """Assis, les genoux contre la poitrine, vers la droite, 470 de haut."""
    return P([(-90, 0, 1), (-120, -90), (-104, -210), (-50, -300), (20, -330), (80, -300), (96, -230), (60, -120), (60, 0, 1)])+M([(-20, -50), (150, -210), (170, -24)], (54, 40, 26))+P([(146, -40, 1), (146, 0, 1), (240, 0, 1), (236, -18), (196, -40, 1)])+M([(50, -270), (110, -170), (176, -190)], (32, 24, 18))+P([(26, -300, 1), (26, -360), (50, -420), (104, -436), (150, -410), (160, -372, 1), (176, -350), (160, -340, 1), (156, -312), (110, -296, 1)])
pose = lambda x, y, h, q, ref=860, sx=1: g(f'translate({x} {y}) scale({sx*h/ref:.4f} {h/ref:.4f})', q)
ell = lambda x, y, a, b: f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{a:.1f}" ry="{b:.1f}"/>'
def dessin(D, q, n=.98, s=.9): return np.maximum(D, flou(svg(q), s)*n)
def griffes(x0, x1, y0, y1, n, l, a, w, seed):
    """Des coups secs, de fusain ou de gomme."""
    r = random.Random(seed); q = ''
    for _ in range(n): x, y, k, b = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(.4, 1)*l, a+r.uniform(-.14, .14); q += T(f'M{x:.0f} {y:.0f}q{k*.5*C(b)+r.uniform(-6, 6):.0f} {k*.5*S(b)+r.uniform(-6, 6):.0f} {k*C(b):.0f} {k*S(b):.0f}', r.uniform(.5, 1)*w)
    return svg(q)
def lueur(pts, k=1.):
    m = svg(''.join(ell(x, y, r_, r_*1.3) for x, y, r_ in pts)); return np.clip(flou(m, 22*k)*3.4+flou(m, 7*k)*1.6+m, 0, 1), m


# ------------------------------------------------------------ 03 : le fond
def fond():
    """« Au fond, une jeune ouvrière, Catherine, » Toute la terre au-dessus d'elle."""
    n = bruit(H, W, 120, 4, 3); D = np.ones((H, W), 'float32')*.93+.10*n; D = D-.26*griffes(-60, 1080, 40, 930, 190, 150, .12, 5, 3)-.20*griffes(0, 1080, 60, 900, 60, 90, 1.2, 4, 5)
    haut, bas = 968+14*np.sin(x_/90)+10*bruit(H, W, 50, 8, 2), 1222+8*np.sin(x_/130); gal = lisse(-4, 4, y_-haut)*lisse(4, -4, y_-bas); d = np.hypot((x_-748)/470, (y_-1090)/250); D = D*(1-gal)+gal*np.clip(.02+.92*lisse(.25, 1.35, d)+.10*n, 0, 1)
    bois = ''.join(T(f'M{x} {1230}L{x+r_} {960}', w)+T(f'M{x+r_-46} {972+e}L{x+r_+52} {966-e}', w*.9) for x, r_, w, e in ((110, 10, 30, 3), (250, -8, 26, -3), (486-60, 6, 24, 2), (960, -12, 30, -2))); D = dessin(D, bois, .97)
    D = dessin(D, g('translate(512 1222) scale(.40)', pousse())+g('translate(676 1222) scale(.42)', berline())+T('M-10 1226H1090', 7)); D = np.maximum(D, .8*svg(''.join(Z0(f'M{x} 1230h46l6 16h-56Z') for x in range(-10, 1080, 92))))
    c, m = lueur([(900, 1044, 11)]); D = D*(1-.9*np.clip(flou(m, 9)*2+m, 0, 1)); D = dessin(D, T('M900 966V1022M886 1028H914M888 1062H912', 5)); return fusain(D, 18, seed=11, craie=c, clair=.55*griffes(700, 860, 1000, 1030, 4, 60, .05, 3, 4))


# ------------------------------------------------------------ 04 : la table
def table():
    """« Pourtant, chez elle aussi, on a faim. » Vue du plafond : sept autour d'un pain."""
    n = bruit(H, W, 140, 6, 3); cx, cy = 540, 660; d = np.hypot((x_-cx), (y_-cy)*.98); D = np.clip(.03+.95*lisse(220, 640, d+40*n)+.07*n, 0, 1); D = np.maximum(D, .30*svg(''.join(T(f'M{x} -10V1380', 4) for x in range(40, 1080, 118)))*lisse(700, 300, d))
    Q = [(250, 470, 1), (250, 690, 0), (262, 880, 1), (830, 470, 0), (836, 680, 2), (820, 880, 0), (540, 962, 2)]; om = ''
    for x, y, k in Q: a = math.atan2(y-cy, x-cx); e = (1.0, .92, .70)[k]; om += Z0(f'M{x+70*e*C(a+1.57):.0f} {y+70*e*S(a+1.57):.0f}L{x+900*C(a+.16):.0f} {y+900*S(a+.16):.0f}L{x+900*C(a-.16):.0f} {y+900*S(a-.16):.0f}L{x-70*e*C(a+1.57):.0f} {y-70*e*S(a+1.57):.0f}Z')
    D = np.maximum(D, flou(svg(om), 9)*.86); tb = svg(Z0('M352 372L730 366L736 888L346 894Z')); D = D*(1-tb)+tb*(.10+.10*n); D = np.maximum(D, .5*svg(T('M478 372L474 892M606 370L610 890', 4))); D = dessin(D, T('M352 372L730 366L736 888L346 894Z', 9), .95)
    go = ''
    for x, y, k in Q:
        a = math.degrees(math.atan2(y-cy, x-cx)); e = (1.0, .92, .70)[k]; t = f'translate({x} {y}) rotate({a:.0f}) scale({e})'; D = dessin(D, g(t, P([(-30, -92), (18, -98), (44, -60), (48, 0), (44, 60), (18, 98), (-30, 92), (-22, 40), (-20, -40)])+M([(-10, -78), (-70, -62), (-96, -24)], (24, 18, 12))+M([(-10, 78), (-70, 62), (-96, 24)], (24, 18, 12))+ell(-4, 0, 46, 43))); go += g(t, T('M-38 24A46 43 0 0 1 -38 -24M-22 -82Q-62 -70 -84 -40M-22 82Q-62 70 -84 40', 5)+(T('M-6 -40Q10 0 -6 40', 4) if k == 1 else T('M-34 -34L-56 -14M-34 34L-56 14M-56 -14Q-64 0 -56 14', 5) if k == 0 else ''))
    for x, y in ((404, 486), (402, 680), (408, 842), (676, 482), (680, 676), (668, 836), (540, 846)): b = svg(ell(x, y, 33, 31)); D = D*(1-b); D = dessin(D, T(f'M{x-33} {y}a33 31 0 1 0 66 0a33 31 0 1 0 -66 0', 5)+T(f'M{x-20} {y+12}a24 22 0 0 0 40 0', 3), .9)
    D = dessin(D, P([(508, 640), (530, 618), (566, 622), (580, 648), (560, 672), (522, 670)]), .62); D = np.maximum(D, .9*svg(T('M528 630L536 662M546 626L554 662', 4))); c = np.clip(flou(svg(ell(540, 560, 60, 60)), 90)*1.5, 0, .42); return fusain(D, -38, seed=14, craie=c, clair=.8*svg(go))


# ------------------------------------------------------------ 05 : la forêt
def foret():
    """« Une nuit, dans la forêt, il lance à trois mille mineurs : »"""
    n = bruit(H, W, 130, 9, 3); r = random.Random(4); D = np.clip(.52-.46*np.exp(-((x_-560)/330)**2-((y_-700)/430)**2)+.14*n+.30*lisse(500, 0, y_), .02, 1)
    for k, d, w, s_ in ((20, .30, 13, 4), (15, .50, 22, 2.4), (9, .78, 36, 1.4)):
        q = ''
        for _ in range(k):
            x = r.uniform(-20, 1100); x = x if k == 20 or abs(x-560) > (170 if k == 15 else 320) else (x-560)*2.4+560; a = r.uniform(-26, 26); y = 780+(13-k*.3)*14; q += M([(x, y+r.uniform(0, 40)), (x+a*.4, 400), (x+a, -40)], (w*r.uniform(.8, 1.2), w*.72, w*.5))+''.join(T(f'M{x+a*.4:.0f} {(v := r.uniform(60, 560)):.0f}q{(z := r.choice((-1, 1)))*w*2:.0f} -20 {z*w*r.uniform(3, 5):.0f} {-r.uniform(50, 120):.0f}', w*.26) for _ in range(3))
        D = np.maximum(D, flou(svg(q), s_)*(d+.16*n))
    nei = lisse(820, 850, y_+10*n); D = D*(1-nei*.9)+nei*np.clip(.05+.55*lisse(1060, 1380, y_+.00045*(x_-540)**2)+.10*n, 0, 1)
    pts = []
    for j in range(13):
        y = 818+j*13+j*j*.55; h = 66+j*6.5; q = ''.join(pose(round(x+r.uniform(-9, 9)), round(y+r.uniform(-5, 5)), h*r.uniform(.9, 1.06), debout(r.choice(('casquette', 'casquette', 'nu', 'fichu')))) for x in np.arange(-20+j*9 % 31, 1110, h*.40) if abs(x-540) > 0); m = flou(svg(q), .8); D = D*(1-m)+m*(.34+.040*j); D = D-.30*np.clip(m-cv2.warpAffine(m, np.float32([[1, 0, 2], [0, 1, 3]]), (W, H)), 0, 1)
        pts += [(r.uniform(0, 1080), y-h*.42, 2.3+.22*j) for _ in range(9)]
    D = D*(1-.86*np.exp(-((x_-556)/128)**2-((y_-1000)/170)**2)); cl = svg(P([(200, 1140), (360, 1064), (560, 1040), (760, 1066), (900, 1150), (830, 1260), (560, 1300), (270, 1250)])); D = D*(1-.95*flou(cl, 16)); D = dessin(D, g('translate(556 1216)', P([(-96, 22), (-84, -44, 1), (84, -44, 1), (100, 24), (0, 44)]))); b = svg(ell(556, 1172, 84, 15)); D = D*(1-b*.75); D = dessin(D, T('M472 1172a84 15 0 1 0 168 0a84 15 0 1 0 -168 0M510 1172a46 8 0 1 0 92 0', 4), .9); D = dessin(D, pose(556, 1174, 300, debout())); D = np.maximum(D, .6*flou(svg(P([(480, 1250, 1), (640, 1250, 1), (700, 1380, 1), (470, 1380, 1)])), 14)); c, m = lueur([a_ for a_ in pts if abs(a_[0]-556) > 110], .6); return fusain(np.clip(D-.8*m, 0, 1), 84, seed=17, craie=np.clip(c*1.5, 0, 1))


# ------------------------------------------------------------ 06 : quatorze
def quatorze():
    """« Quatorze morts. » La neige, quatorze lampes ; une seule brûle encore."""
    n = bruit(H, W, 200, 3, 3); D = np.clip(.02+.09*lisse(.1, .9, bruit(H, W, (260, 40), 5, 2))+.30*lisse(330, 0, y_+40*n)*(1+.3*n), 0, 1); D = np.maximum(D, .55*flou(svg(P([(-40, 250), (200, 226), (420, 240), (700, 214), (1120, 240, 1), (1120, 268, 1), (600, 250), (-40, 276, 1)])), 7)); D = dessin(D, g('translate(770 232) scale(.34)', chevalement(0, 0, 1)), .8, 1.3)
    L_ = [(190, 400, .34), (420, 372, .30), (640, 420, .36), (880, 392, .33), (300, 520, .46), (560, 560, .50), (820, 540, .48), (130, 690, .62), (430, 740, .70), (960, 700, .64), (250, 930, .92), (850, 910, .90), (110, 1190, 1.24), (880, 1210, 1.28)]; r = random.Random(7)
    la = lambda: T('M-34 -96Q-40 -160 0 -164Q40 -160 34 -96', 7)+Z0('M-44 -100L-30 -122H30L44 -100Z')+Z0('M-42 0H42V22H-42Z')+T('M-36 -100V0M36 -100V0M0 -100V0', 7)
    for i, (x, y, k) in enumerate(L_): a = r.uniform(-16, 16); a += 74*(1 if i in (3, 9, 12) else -1 if i == 4 else 0); D = np.maximum(D, .42*flou(svg(g(f'translate({x} {y}) scale({k})', P([(-40, 20), (30, 8), (210, 46), (230, 66), (60, 56)]))), 5*k)); D = dessin(D, g(f'translate({x} {y}) rotate({a:.0f}) scale({k})', la()), .97)
    x, y, k = 560, 1030, 1.06; D = D*(1-.8*flou(svg(ell(x, y-40, 130, 110)), 40)); c, m = lueur([(x, y-52, 30)], 2.2); D = dessin(D, g(f'translate({x} {y}) scale({k})', la())); pas_ = ''.join(ell(1010-i*26-(i % 2)*16, 1350-i*52, 15-i*.9, 9-i*.5) for i in range(14)); D = np.maximum(D, .32*svg(pas_)); return fusain(D, 24, seed=21, craie=c)


# ------------------------------------------------------------ 07 : l'eau
def eau():
    """« Catherine et lui restent enfermés des jours, dans le noir. »"""
    n = bruit(H, W, 150, 2, 3); D = np.clip(.97-.10*np.abs(n), 0, 1); e = np.exp(-((x_-560)/270)**2-((y_-640)/210)**2); D = D-.90*e*(1+.25*n); D = D-.15*griffes(0, 1000, 60, 560, 90, 120, .5, 5, 8)
    D = dessin(D, P([(-40, 860, 1), (120, 800), (300, 776), (430, 764, 1), (740, 764, 1), (860, 800), (1120, 850, 1), (1120, 900, 1), (-40, 900, 1)]), .97); D = dessin(D, pose(470, 768, 196, assis(), 436)+pose(660, 768, 180, assis(), 436, -1)); ea = lisse(858, 864, y_); h_ = np.sin(y_/5.2+2*np.sin(x_/90+y_/40)); refl = np.exp(-((x_-562)/(60+.16*np.abs(y_-860)))**2)*lisse(1330, 900, y_); D = D*(1-ea)+ea*np.clip(.95-.95*refl*lisse(-.1, .5, h_+.5*bruit(H, W, (90, 7), 4))-.20*lisse(.55, 1, np.sin(y_/11+1.6*bruit(H, W, (190, 30), 6)))*lisse(700, 200, np.abs(x_-560))+.05*n, 0, 1)
    D = np.maximum(D, .97*svg(Z0('M0 872L60 878L40 890L0 888Z')+T('M180 1010L330 992', 15)+T('M800 1120L950 1146', 17))); c, m = lueur([(566, 742, 9)], 1.5); c = np.clip(c+.55*refl*ea*lisse(.0, .6, h_), 0, 1); D = D*(1-.9*np.clip(m+flou(m, 8)*2, 0, 1)); D = dessin(D, T('M552 756H580M556 722H576M566 722V708', 5)); return fusain(D, 4, seed=25, craie=c)


# ------------------------------------------------------------ 08 : germinal
def printemps():
    """« Au printemps, Étienne s'en va. » La même montagne, loin derrière ; et la seule couleur verte du film."""
    n = bruit(H, W, 200, 8, 3); D = np.clip(.02+.10*lisse(600, 0, y_)*(1+n), 0, 1); D = np.maximum(D, flou(svg(P([(90, 560, 1), (190, 430), (252, 372), (318, 440), (400, 560, 1)])), 3)*.58); D = dessin(D, g('translate(452 560) scale(.40)', chevalement(0, 0, 1)), .62, 1.2); D = np.maximum(D, .26*flou(svg(P([(386, 462), (500, 420), (700, 410), (860, 360), (700, 380), (480, 396)])), 12)); s_ = lisse(556, 566, y_+3*n); D = D*(1-s_)+s_*.05
    sil = ''.join(T(f'M{540+(x-540)*.10+30:.0f} 562Q{540+(x-540)*.42+20:.0f} 800 {x} 1390', w) for x, w in zip(range(-1900, 3000, 150), [9]*40)); D = np.maximum(D, flou(svg(sil), 2.2)*lisse(540, 1150, y_)*(.70+.3*n)); D = np.maximum(D, .55*flou(svg(sil.replace('stroke-width="9"', 'stroke-width="34"')), 12)*lisse(700, 1360, y_))
    r = random.Random(3); v = ''
    for z in np.geomspace(1, 17, 34):
        y = 562+830/z
        for x in range(-1900, 3000, 150):
            u = (y-562)/828; X = (1-u)**2*(540+(x-540)*.10+30)+2*u*(1-u)*(540+(x-540)*.42+20)+u*u*x
            if -20 < X < 1100 and r.random() < .80: k = 1.7/z*r.uniform(.7, 1.2); X += r.uniform(-20, 20)*k; w_ = r.uniform(-9, 9)*k; y_0 = y; y = y+r.uniform(-9, 9)*k; v += T(f'M{X:.0f} {y:.0f}q{-4*k:.0f} {-16*k:.0f} {-20*k:.0f} {-26*k:.0f}M{X:.0f} {y:.0f}q{2*k:.0f} {-22*k:.0f} {4*k+w_:.0f} {-42*k:.0f}M{X:.0f} {y:.0f}q{6*k:.0f} {-14*k:.0f} {22*k:.0f} {-22*k:.0f}', max(1.6, 6.4*k)); y = y_0
    D = dessin(D, pose(742, 1016, 420, vent(1.0, 0, 'poche'), 870)); D = np.maximum(D, .45*flou(svg(g('translate(742 1016) skewX(-58) scale(.48 -.20)', vent(1.0, 0, 'poche'))), 5)); oi = ''.join(T(f'M{x-20*k} {y-8*k}q{10*k} {-8*k} {20*k} {8*k}q{10*k} {-16*k} {22*k} {-8*k}', 5*k) for x, y, k in ((700, 220, 1.1), (770, 180, .8), (820, 236, .6), (620, 190, .6))); D = dessin(D, oi, .85); ho = svg(pose(742, 1016, 420, vent(1.0, 0, 'poche'), 870)); return fusain(D, -60, seed=31, craie=np.clip(svg(v)*1.1*(1-ho), 0, 1), ccol='#5f9440')


# ------------------------------------------------------------ 09 : Étienne
def etienne():
    """La feuille du personnage : en marche, de dos, assis, au loin. Casquette, col relevé, veste courte, les mains dans les poches."""
    n = bruit(H, W, 160, 5, 3); D = np.clip(.03+.05*n, 0, 1); S_ = lambda x, y, w: P([(x-w, y+4), (x, y-8), (x+w, y+2), (x+w*.7, y+16), (x-w*.6, y+18)]); D = np.maximum(D, .5*flou(svg(S_(300, 720, 210)+S_(790, 720, 130)+S_(290, 1262, 170)+S_(640, 1262, 90)+S_(820, 1262, 46)+S_(950, 1262, 26)), 7))
    a = pose(290, 720, 600, vent(1.0, 2)); b = pose(790, 720, 600, debout()); c_ = pose(290, 1262, 330, assis(), 436); q = a+b+c_+pose(640, 1262, 290, vent(1.1, 3, 'poche'), 870)+pose(820, 1262, 130, vent(.9, 3), 870)+pose(950, 1262, 56, debout()); D = dessin(D, q, .97)
    go = T('M306 292Q354 352 372 366M284 312Q268 400 320 440M196 482Q260 462 350 474', 4)+T('M790 236V488M726 250Q704 330 716 420M854 250Q876 330 864 420M700 446L744 438M880 446L836 438', 4)+T('M748 232Q790 250 832 232', 5)+T('M296 1020Q280 1120 330 1150M330 1060Q372 1110 420 1118', 4); return fusain(D, -44, seed=35, clair=.62*svg(go))


I = {'01': ('01 · Il arrive', arrive), '02': ('02 · Le fond', fond), '03': ('03 · La faim', table), '04': ('04 · La forêt', foret), '05': ('05 · La grève', greve),
     '06': ('06 · Quatorze morts', quatorze), '07': ("07 · Dans l'eau", eau), '08': ('08 · Le printemps', printemps), '09': ('09 · Étienne', etienne)}
if __name__ == '__main__':
    O = Path('out/germinal-fusain'); O.mkdir(parents=True, exist_ok=True)
    for k in sys.argv[1:] or I: Image.fromarray(I[k][1]()).save(O/f'{k}.png')
    F_ = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 23); w, h = 440, 554; im = Image.new('RGB', (5*(w+14)+14, 2*(h+54)+14), '#f4efe4'); d = ImageDraw.Draw(im)
    for i, k in enumerate(I):
        x, y = 14+i % 5*(w+14), 14+i//5*(h+54); d.text((x, y), I[k][0], '#241e21', font=F_)
        if (O/f'{k}.png').exists(): im.paste(Image.open(O/f'{k}.png').resize((w, h), Image.LANCZOS), (x, y+36))
    im.save(O/'feuille.jpg', quality=93)
