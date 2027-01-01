"""Germinal au fusain (choisi le 1er janvier 2027) : un film sur le charbon, dessiné au charbon.
Papier, noir, gomme, et une seule craie : jaune pour les lampes, verte une seule fois, au printemps. Images fixes de l'atelier, tour 5.

    python3 livres/12-zola-germinal/affiche/fusain.py [01 02 …]   → out/germinal-fusain/"""
import io, math, random, sys
from pathlib import Path
import cv2, numpy as np, resvg_py
sys.path.insert(0, str(Path(__file__).parent))
import corps as K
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


# ------------------------------------------------------------ la mine
def chevalement(x, y, k):
    """La tour du puits, vue de biais, tordue par le vent : 300 de haut à k = 1."""
    q = T('M-34 0L-14 -236M34 0L16 -236M120 0L18 -228', 9)+T('M-30 -40L28 -84L-26 -84L24 -132L-22 -132L20 -178L-18 -178L17 -222M30 -40L-26 -84M26 -84L-22 -132M22 -132L-18 -178M18 -178L-14 -222M96 -52L66 -126M70 -110L40 -184', 4.5)+T('M-34 -238H38', 9)
    q += '<circle cx="2" cy="-262" r="32" fill="none" stroke="#fff" stroke-width="7"/>'+T('M2 -294V-230M-30 -262H34M-21 -285L25 -239M25 -285L-21 -239', 3.4)+Z0('M-46 -296L2 -318L50 -296V-288H-46Z')+T('M-38 -290V-238M42 -290V-238', 4)
    q += Z0('M-190 0V-58L-140 -84L-90 -58V-74L-40 -96L6 -74V0Z')+Z0('M60 0V-46L112 -72L164 -46V0Z')+Z0('M-172 -60L-168 -236H-150L-144 -60Z')
    return g(f'translate({x} {y}) scale({k})', q)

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



def sym(P_): return P_+[(-a[0], *a[1:]) for a in P_[::-1]]
def ombre_(tete='casquette', jupe=False):
    """Quelqu'un dans la masse, tout petit : une tache, 860 de haut."""
    if jupe: q = P(sym([(0, -700), (44, -694), (112, -650), (140, -560), (120, -450), (96, -410), (130, -240), (168, -14, 1), (0, 0)]))
    else:
        q = ''.join(M([(s_*46, -350), (s_*52, -190), (s_*60, -36)], (54, 38, 26))+P([(s_*34, -54, 1), (s_*86, -54, 1), (s_*96, -20), (s_*92, 2, 1), (s_*32, 2, 1)]) for s_ in (-1, 1))
        q += P(sym([(0, -712), (38, -706), (74, -680), (124, -650), (150, -580), (164, -480), (150, -424), (122, -396), (126, -330, 1), (0, -320)]))
    q += P(sym([(0, -858), (38, -848), (54, -806), (50, -762), (38, -730), (40, -690, 1)]))
    if tete == 'casquette': q += P([(-58, -798, 1), (-78, -822), (-66, -862), (-10, -884), (52, -872), (80, -832), (62, -798, 1), (0, -790)])
    elif tete == 'fichu': q += P(sym([(0, -880), (48, -864), (68, -806), (62, -742), (84, -676, 1), (0, -650)]))
    return q
pose = lambda x, y, h, q, ref=860: g(f'translate({x} {y}) scale({h/ref:.4f})', q)


# ------------------------------------------------------------ les gens : des corps en volume (corps.py), passés au charbon
def homme_(W_, H_, x, y, h, lum=(-.6, .5, -.5), clair_=.55, trait=.8, ss=2, points=(), clairs=(), **k):
    """Un corps → (silhouette, noirceur) : noir, avec un peu de papier laissé du côté de la lumière et entre deux épaisseurs."""
    r = K.rendu(W_*ss, H_*ss, x*ss, y*ss, h*ss, points=points, **k); Z, I_, N = r[:3]; m = (I_ > 0).astype('float32'); l = np.array(lum, float); l /= np.linalg.norm(l); e = h*ss/17.5
    li = lisse(.30, .92, N@l)*m*np.where(I_ == K.PEAU, .30, 1); li = cv2.GaussianBlur(li, (0, 0), max(.6, e*.10)); Zf = np.where(I_ > 0, Z, -1e5).astype('float32'); k_ = max(3, int(e*.13) | 1); arr = Zf-cv2.erode(Zf, np.ones((k_, k_))); saut = ((arr > e*.55) & (arr < 9e4)).astype('float32')*m*np.where(I_ == K.PEAU, 0, 1)*(cv2.erode(m, np.ones((k_+2, k_+2))) > 0)
    d = np.clip(.98-clair_*li-trait*cv2.GaussianBlur(saut, (0, 0), .7), 0, 1)*m
    if clairs:                                               # une étoffe claire : le papier, une ombre à l'opposé de la lumière, un bord
        cl = np.isin(I_, clairs).astype('float32'); b_ = np.clip(cl-(cv2.erode(cl, np.ones((3, 3)), iterations=max(1, int(e*.055))) > 0), 0, 1)*(1 if h > 170 else .85); omb = (.10 if h > 170 else .27)+.55*lisse(.50, -.45, N@l); c_ = np.clip(np.maximum(omb, .92*np.maximum(b_, cv2.GaussianBlur(saut, (0, 0), .7)*1.2)), 0, 1); d = np.where(cl > 0, c_, d)
    f_ = lambda a: cv2.resize(a.astype('float32'), (W_, H_), interpolation=cv2.INTER_AREA); m, d = f_(m), f_(d); d = np.where(m > .02, d/np.maximum(m, .02), 0)
    return (m, d, {a: (b[0]/ss, b[1]/ss) for a, b in r[3].items()}) if points else (m, d)
def gens(D, x, y, h, halo=0, **k):
    """Pose quelqu'un sur le dessin. (x, y) : le sol entre ses pieds ; h : la taille d'un homme debout à cet endroit, en pixels."""
    w = int(h*.75)+4; x0, y0 = max(0, int(x-w)), max(0, int(y-h*1.5)); x1, y1 = min(W, int(x+w)), min(H, int(y+h*.5)+4)
    if x1 <= x0 or y1 <= y0: return D
    r = homme_(x1-x0, y1-y0, x-x0, y-y0, h, **k); m, d = r[:2]; D = D.copy(); z = D[y0:y1, x0:x1]; z = z*(1-halo*np.clip(flou(cv2.dilate(m, np.ones((5, 5))), 2.2)*1.3, 0, 1)) if halo else z; D[y0:y1, x0:x1] = z*(1-m)+d*m; return (D, {a: (b[0]+x0, b[1]+y0) for a, b in r[2].items()}) if len(r) > 2 else D
@__import__('functools').lru_cache(None)
def modele(i, dos=False):
    """Seize personnes de la foule, toutes différentes, prêtes à être posées en petit."""
    r = random.Random(i*13+5); f = i % 4 == 1; q, t = (K.DEBOUT, K.penche(r.uniform(-2, 10), r.uniform(-4, 12))) if i % 3 else K.marche(r.random(), .1); return homme_(300, 420, 150, 410, 380*r.uniform(.93, 1.04), ss=1, qui=K.FEMME if f else K.HOMME, coiffe='fichu' if f else ('casquette', 'casquette', 'cheveux')[i % 3], jupe=f, pose=q, tours=t, tourne=(180 if dos else 0)+r.uniform(-28, 28), mains=False, lum=(0, .9, -.5), clair_=.7)
def petit(D, x, y, h, i, ton=1., dos=False):
    m, d = modele(i % 16, dos); k = h/380; a = cv2.INTER_AREA; m, d = (cv2.resize(u, None, fx=k, fy=k, interpolation=a) for u in (m, d)); hh, ww = m.shape; x0, y0 = int(x-150*k), int(y-410*k); a0, b0, a1, b1 = max(0, x0), max(0, y0), min(W, x0+ww), min(H, y0+hh)
    if a1 > a0 and b1 > b0: c = np.s_[b0-y0:b1-y0, a0-x0:a1-x0]; z = D[b0:b1, a0:a1]; D[b0:b1, a0:a1] = z*(1-m[c])+d[c]*m[c]*ton+m[c]*(1-ton)*.25
def berline(): return Z0('M0 -330L40 -66H430L470 -330Z')+P([(0, -326, 1), (50, -380), (120, -372), (170, -430), (240, -410), (310, -440), (380, -388), (430, -392), (470, -326, 1)])+''.join(f'<circle cx="{x}" cy="-44" r="44"/>' for x in (110, 360))
ell = lambda x, y, a, b: f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{a:.1f}" ry="{b:.1f}"/>'
def dessin(D, q, n=.98, s=.9): return np.maximum(D, flou(svg(q), s)*n)
def griffes(x0, x1, y0, y1, n, l, a, w, seed):
    """Des coups secs, de fusain ou de gomme."""
    r = random.Random(seed); q = ''
    for _ in range(n): x, y, k, b = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(.4, 1)*l, a+r.uniform(-.14, .14); q += T(f'M{x:.0f} {y:.0f}q{k*.5*C(b)+r.uniform(-6, 6):.0f} {k*.5*S(b)+r.uniform(-6, 6):.0f} {k*C(b):.0f} {k*S(b):.0f}', r.uniform(.5, 1)*w)
    return svg(q)
def lueur(pts, k=1.):
    m = svg(''.join(ell(x, y, r_, r_*1.3) for x, y, r_ in pts)); return np.clip(flou(m, 22*k)*3.4+flou(m, 7*k)*1.6+m, 0, 1), m


# ------------------------------------------------------------ la galerie, de près (pour l'essai animé)
def galerie(dx=0, f=None):
    """« Au fond, une jeune ouvrière, Catherine, » Toute la terre au-dessus d'elle."""
    n = bruit(H, W, 120, 4, 3); D = np.ones((H, W), 'float32')*.93+.10*n; D = D-.26*griffes(-60, 1080, 40, 930, 190, 150, .12, 5, 3)-.20*griffes(0, 1080, 60, 900, 60, 90, 1.2, 4, 5)
    haut, bas = 968+14*np.sin(x_/90)+10*bruit(H, W, 50, 8, 2), 1222+8*np.sin(x_/130); gal = lisse(-4, 4, y_-haut)*lisse(4, -4, y_-bas); d = np.hypot((x_-748)/470, (y_-1090)/250); D = D*(1-gal)+gal*np.clip(.02+.92*lisse(.25, 1.35, d)+.10*n, 0, 1)
    bois = ''.join(T(f'M{x} {1230}L{x+r_} {960}', w)+T(f'M{x+r_-46} {972+e}L{x+r_+52} {966-e}', w*.9) for x, r_, w, e in ((110, 10, 30, 3), (250, -8, 26, -3), (486-60, 6, 24, 2), (1010, -12, 30, -2))); D = dessin(D, bois, .97)
    D = dessin(D, g(f'translate({622+dx} 1222) scale(.47)', berline())+T('M-10 1226H1090', 7)); D = np.maximum(D, .8*svg(''.join(Z0(f'M{x} 1230h46l6 16h-56Z') for x in range(-10, 1080, 92))))
    D = gens(D, 506+dx, 1224, 322, qui=K.FILLE, coiffe='beguin', clairs=(K.COIFFE,), pose=(_q := K.pousse() if f is None else K.pousse_(f))[0], tours=_q[1], lum=(.5, .9, .2), clair_=.75)
    c, m = lueur([(908, 1036, 12)]); D = D*(1-.9*np.clip(flou(m, 9)*2+m, 0, 1)); D = dessin(D, T('M908 966V1014M892 1020H924M894 1056H922', 5)); return fusain(D, 18, seed=11, craie=c, clair=.55*griffes(700, 860, 1000, 1030, 4, 60, .05, 3, 4))


# ------------------------------------------------------------ les affiches : on prend de la distance, le paysage est immense, les gens minuscules
def souffle(a, lx, ly, seed, n=3):
    """De grands gestes dans une direction (a, en degrés)."""
    b = bruit(2000, 2000, (lx, ly), seed, n); return cv2.warpAffine(b, cv2.getRotationMatrix2D((1000, 1000), a, 1), (2000, 2000), borderMode=cv2.BORDER_REFLECT)[320:320+H, 460:460+W]
def mont(D, x, y, l, h, seed, ton=.96, flanc=.34, sx=.5):
    """Un terril : une masse noire, des coulées à la gomme qui suivent la pente."""
    r = random.Random(seed); G = [(x-l*(1-i/9)+r.uniform(-.012, .012)*l, y-h*(i/9)**1.16) for i in range(9)]; R_ = [(x+l*i/9+r.uniform(-.012, .012)*l, y-h*(1-i/9)**1.10) for i in range(1, 10)]; m = flou(svg(P([(G[0][0], y+4, 1)]+G[1:]+[(x, y-h)]+R_[:-1]+[(x+l, y+4, 1)])), 1.6)
    u = (x_-x)/np.maximum(l*np.clip((y_-(y-h))/h, .03, 1), 1); c_ = bruit(H, W, 9, seed+2)*0+np.interp((u*23+1.2*bruit(H, W, 130, seed+3)) % 40, np.arange(41), np.random.default_rng(seed).uniform(-1, 1, 41)); g_ = lisse(.05, .9, c_+.5*bruit(H, W, (30, 90), seed+4))*lisse(-.9, .2, (u if sx > 0 else -u)*-1+.1)*lisse(0, .25, (y_-(y-h))/h)
    return D*(1-m)+m*np.clip(ton-flanc*g_, 0, 1)
def traces(pts, n, t0, t1, seed=1):
    """Des pas dans la neige, le long d'une courbe ; t0 : la taille près de nous, t1 : au loin."""
    Q = np.array(pts, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(Q, axis=0).T))]; d /= d[-1]; q = ''
    for i in range(n):
        u = 1-(1-i/n)**1.0; k = t0*(t1/t0)**u; v = (t0/t1)**0; w = (1-(t1/t0)**u)/(1-t1/t0); x, y = np.interp(w, d, Q[:, 0]), np.interp(w, d, Q[:, 1]); q += ell(x+(k*.9 if i % 2 else -k*.9), y, k*.62, k*.27)
    return svg(q)
def courbe(pts, n=24):
    Q = []
    for i in range(len(pts)-1):
        a, b, c, d = (np.array(pts[min(max(i+k, 0), len(pts)-1)], float) for k in (-1, 0, 1, 2)); Q += [.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3) for u in np.linspace(0, 1, n, endpoint=False)]
    return Q+[np.array(pts[-1], float)]
def fumee(D, x, y, pts, e0, e1, ton):
    Q = courbe([(x, y)]+pts, 30); q = ''.join(f'<circle cx="{a[0]:.0f}" cy="{a[1]:.0f}" r="{e0+(e1-e0)*(i/len(Q))**.8:.1f}"/>' for i, a in enumerate(Q)); m = flou(svg(q), e1*.22); return np.maximum(D, m*ton*(.80+.45*bruit(H, W, (150, 60), int(x+y), 3)))


def arrive():
    """« Il cherchait juste du travail. » Une plaine sans fin, des montagnes de charbon, et un homme."""
    v = souffle(14, 520, 46, 3); D = np.clip(.40+.34*v+.34*lisse(330, 0, y_)-.52*np.exp(-((x_-395)/250)**2-((y_-430)/170)**2), .02, .95)
    D = mont(D, 95, 560, 330, 190, 4, .52, .16); D = mont(D, 800, 566, 470, 470, 9, .97, .42); D = fumee(D, 262, 372, [(210, 300), (90, 250), (-60, 190)], 7, 46, .80); D = fumee(D, 300, 392, [(262, 330), (150, 300), (-60, 270)], 6, 34, .62); D = dessin(D, g('translate(394 566) scale(.66)', chevalement(0, 0, 1))+Z0('M252 566V372H272V566ZM292 566V392H308V566Z'), .96, 1.0)
    s_ = lisse(560, 568, y_+3*bruit(H, W, 90, 8)); ne = np.clip(.02+.16*lisse(.15, .95, souffle(4, 420, 40, 12))+.34*lisse(1120, 1420, y_+.00022*(x_-540)**2)+.10*lisse(700, 566, y_), 0, 1); D = D*(1-s_)+s_*ne; D = np.maximum(D, .34*flou(svg(P([(330, 568, 1), (1270, 568, 1), (900, 606), (560, 600)])), 14))
    ch = courbe([(905, 1400), (790, 1210), (520, 1080), (360, 960), (420, 850), (566, 786)]); D = np.maximum(D, .62*traces(ch, 74, 25, 4.2)); D = np.maximum(D, .5*flou(svg(P([(580, 784), (670, 808), (790, 838), (786, 845), (660, 816), (572, 790)])), 2.4)); q, t = K.marche_(.02, .7); D = gens(D, 574, 788, 124, ss=4, pose=q, tours=t, mains=False, tourne=118, clairs=(K.VESTE,), lum=(-.6, .6, .3), clair_=.3)
    c, m = lueur([(352, 548, 5), (420, 552, 4), (466, 550, 3.4)], .7); D = D*(1-.9*np.clip(flou(m, 5)*2+m, 0, 1)); return fusain(D, -20, seed=3, craie=c)


def fond():
    """« Au fond, une jeune ouvrière, Catherine, » La terre, et tout en bas, elle."""
    so = 232; D = np.clip(.30+.30*souffle(8, 420, 50, 5)+.2*lisse(160, 0, y_)-.35*np.exp(-((x_-700)/260)**2-((y_-170)/120)**2), .02, .9); D = mont(D, 210, so, 300, 120, 7, .80, .3); D = fumee(D, 584, 132, [(520, 90), (380, 70), (120, 20)], 5, 30, .7); D = dessin(D, g(f'translate(716 {so}) scale(.62)', chevalement(0, 0, 1)), .97, .9)
    st = souffle(-3, 900, 30, 21); te = lisse(so-2, so+4, y_+5*bruit(H, W, 120, 3)); D = D*(1-te)+te*np.clip(.965+.05*st-.17*lisse(.45, .95, np.sin(y_/31+1.5*bruit(H, W, (620, 210), 6)+.0021*x_))*lisse(-.2, .7, bruit(H, W, (260, 40), 9))-.10*griffes(-60, 1080, 270, 1340, 260, 120, -.03, 4, 3), 0, 1); D = D*(1-.95*svg(P([(-20, so-3, 1), (400, so-7), (1100, so-3, 1), (1100, so+15, 1), (700, so+20), (300, so+13), (-20, so+18, 1)])))
    px = 716; D = D-.80*svg(Z0(f'M{px-17} {so+8}H{px+17}V1216H{px-17}Z'))*lisse(1500, 200, y_)*(.75+.3*bruit(H, W, (30, 50), 4)); D = np.maximum(D, .97*svg(T(f'M{px} {so-60}V772', 3)+''.join(T(f'M{px-17} {y}H{px+17}', 3) for y in range(so+40, 1210, 46))))
    pts = [(px, 792, 7)]; r = random.Random(5)
    for y, a, b in ((430, 300, 706), (566, 726, 1010), (700, 90, 706), (900, 726, 1060), (1010, 210, 706)):
        D = D-.55*flou(svg(P([(a, y-10, 1), ((a+b)/2, y-15), (b, y-12, 1), (b, y+13, 1), (a, y+12, 1)])), 1.5)*(.7+.5*bruit(H, W, (60, 20), y)); D = np.maximum(D, .96*svg(''.join(T(f'M{x} {y-16}V{y+14}', 4) for x in range(a+20, b-10, 52))))
        for _ in range(3): x = r.uniform(a+30, b-30); pts.append((x, y-2, 2.6)); D = gens(D, x+14, y+13, 24, ss=5, pose=K.marche(r.random(), .6)[0], tours=K.penche(30, 0), tourne=90 if r.random() < .5 else -90)
    D = np.maximum(D, .97*svg(Z0(f'M{px-15} 774H{px+15}V816H{px-15}Z'))); D = D-.9*svg(Z0(f'M{px-11} 782H{px+11}V808H{px-11}Z'))
    gal = flou(svg(P([(96, 1216, 1), (120, 1150), (240, 1126), (480, 1120), (px+20, 1128, 1), (px+20, 1218, 1)])), 1.4); D = D*(1-gal)+gal*np.clip(.02+.9*lisse(.35, 1.25, np.hypot((x_-470)/330, (y_-1180)/120))+.10*bruit(H, W, 60, 3, 2), 0, 1); D = dessin(D, ''.join(T(f'M{x} 1220V1126M{x-22} 1128H{x+22}', 8) for x in (236, 352, 620))+T('M90 1219H740', 5), .97)
    D = dessin(D, g('translate(462 1216) scale(.158)', berline())); q, t = K.pousse_(.06); D = gens(D, 424, 1217, 108, ss=4, qui=K.FILLE, coiffe='beguin', clairs=(K.COIFFE,), pose=q, tours=t, lum=(.5, .9, .2), clair_=.5); pts.append((576, 1152, 6)); c, m = lueur(pts, .55); D = D*(1-.95*np.clip(m+flou(m, 3)*1.5, 0, 1)); return fusain(np.clip(D, 0, 1), 6, seed=11, craie=c)


def coron():
    """« Pourtant, chez elle aussi, on a faim. » Des centaines de toits sous la neige ; une seule fenêtre."""
    r = random.Random(8); D = np.clip(.74+.20*souffle(-10, 420, 60, 5)-.30*lisse(200, 470, y_), .05, .98); D = mont(D, 300, 486, 520, 330, 5, .97, .22); D = mont(D, 930, 486, 260, 150, 8, .86, .2); D = dessin(D, g('translate(742 486) scale(.50)', chevalement(0, 0, 1)), .97, 1); s_ = lisse(478, 486, y_); D = D*(1-s_)+s_*.10; cible = None
    for j in range(13):
        k = 15*1.222**j; y = 492+(k-15)*4.05; n = int(1100/(k*1.25))+3; x0 = -k*(.3+.55*(j % 2)); noir, blanc, vit, gris = '', '', '', ''
        for i in range(n):
            x = x0+i*k*1.25+r.uniform(-.03, .03)*k; yy = y+r.uniform(-.05, .05)*k
            if j == 10 and cible and x < cible[0]+cible[2]*1.15 and x+k > cible[0]-cible[2]*.15: continue
            if j < 12 and abs((x+k/2)-(560+60*S(j*.9))) < k*.62: continue        # une rue qui monte
            noir += Z0(f'M{x:.1f} {yy:.1f}V{yy-.52*k:.1f}L{x+k/2:.1f} {yy-.95*k:.1f}L{x+k:.1f} {yy-.52*k:.1f}V{yy:.1f}ZM{x+k*.68:.1f} {yy-.7*k:.1f}V{yy-1.12*k:.1f}H{x+k*.82:.1f}V{yy-.6*k:.1f}Z'); blanc += Z0(f'M{x-k*.09:.1f} {yy-.46*k:.1f}L{x+k/2:.1f} {yy-.99*k:.1f}L{x+k*1.09:.1f} {yy-.46*k:.1f}L{x+k*1.08:.1f} {yy-.57*k:.1f}L{x+k/2:.1f} {yy-1.11*k:.1f}L{x-k*.08:.1f} {yy-.57*k:.1f}Z'); vit += ''.join(Z0(f'M{x+k*a:.1f} {yy-.16*k:.1f}v{-.20*k:.1f}h{.17*k:.1f}v{.20*k:.1f}Z') for a in (.17, .62))
            if j == 9 and 250 < x < 400 and cible is None: cible = (x, yy, k)
        D = dessin(D, noir, .97, .7); D = D-.34*svg(vit); D = D*(1-.93*flou(svg(blanc), .6)); D = np.maximum(D, .30*flou(svg(Z0(f'M-20 {y:.0f}H1100V{y+k*.16:.0f}H-20Z')), k*.09)*lisse(0, 1, np.full_like(D, 1.)))
    x, y, k = cible; fe = svg(Z0(f'M{x+k*.16:.1f} {y-.12*k:.1f}v{-.32*k:.1f}h{.62*k:.1f}v{.32*k:.1f}Z')); c = np.clip(flou(fe, 26)*.9, 0, 1)*.55; D = D*(1-.5*np.clip(flou(fe, 20)*1.6, 0, 1))*(1-fe); q = ''.join(ell(x+k*a, y-.12*k-h*k*.62, .034*k, .042*k)+Z0(f'M{x+k*(a-.055):.1f} {y-.12*k:.1f}v{-h*k*.42:.1f}q{.055*k:.1f} {-.07*k:.1f} {.11*k:.1f} 0v{h*k*.42:.1f}Z') for a, h in ((.24, .30), (.34, .21), (.43, .17), (.53, .22), (.66, .31))); D = np.maximum(D, .96*svg(q)*fe); c = np.maximum(c, fe*.95)
    fl = ''.join(ell(r.uniform(0, W), r.uniform(0, H), a, a) for a in [r.uniform(1.6, 4.2) for _ in range(190)]); return fusain(np.clip(D, 0, 1), -12, seed=14, craie=c, clair=.9*svg(fl))


def foret():
    """« Une nuit, dans la forêt, il lance à trois mille mineurs : » Une cathédrale de troncs."""
    r = random.Random(4); n = bruit(H, W, 150, 9, 3); D = np.clip(.60-.60*np.exp(-((x_-540)/190)**2)*lisse(-200, 700, y_)+.34*lisse(520, 0, y_)+.12*n, .02, 1); a_ = np.arctan2(x_-620, y_+260); D = D-.20*lisse(.55, .95, np.sin(a_*34+1.1))*np.exp(-((a_)/.34)**2)*lisse(0, 500, y_)
    for nb, d, l, e, ec in ((16, .40, 20, 4, 60), (10, .64, 44, 2, 150), (4, .84, 78, 1.4, 285), (4, .97, 138, 1.1, 430)):
        q = ''
        for i in range(nb): sg = 1 if i % 2 else -1; x = 540+sg*(ec+(i//2)*l*r.uniform(1.7, 2.7)+r.uniform(-10, 10)); b = 1110+(20-nb)*5; w = l*r.uniform(.85, 1.15); q += P([(x-w*.95, b+20, 1), (x-w*.56, b-60), (x-w*.46, 500), (x-w*.40, -30, 1), (x+w*.40, -30, 1), (x+w*.46, 500), (x+w*.56, b-60), (x+w*.95, b+20, 1)])
        m = flou(svg(q), e); ec_ = lisse(.35, .95, bruit(H, W, (l*.28+3, 150), nb, 2)); D = D*(1-m)+m*np.clip(d+.05*n-.20*ec_*(d > .5), 0, 1); D = D-.34*np.clip(m-cv2.warpAffine(m, np.float32([[1, 0, 5], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_REPLICATE), 0, 1)*(x_ < 540)-.34*np.clip(m-cv2.warpAffine(m, np.float32([[1, 0, -5], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_REPLICATE), 0, 1)*(x_ > 540)
    s_ = lisse(1086, 1106, y_+6*n); D = D*(1-s_)+s_*np.clip(.05+.75*lisse(190, 560, np.hypot(x_-540, (y_-1230)*2.1))+.10*n, 0, 1); pts = []
    for j in range(15):
        y = 1082+j*9+j*j*.72; h = 30+j*3.4; trou = 0 if j < 5 else 26+(j-4)*19; q = ''.join(pose(round(x+r.uniform(-4, 4), 1), round(y+r.uniform(-3, 3), 1), h*r.uniform(.9, 1.08), ombre_(r.choice(('casquette', 'casquette', 'nu', 'fichu')))) for x in np.arange(-10+j*5 % 17, 1095, h*.40) if abs(x-540) > trou); m = flou(svg(q), .6); D = D*(1-m)+m*min(.97, .42+.045*j); D = D-.26*np.clip(m-cv2.warpAffine(m, np.float32([[1, 0, 1], [0, 1, 2]]), (W, H)), 0, 1); pts += [(x, y-h*.42, 1.5+.11*j) for x in (r.uniform(0, 1080) for _ in range(13)) if abs(x-540) > trou+14]
    D = D*(1-.80*np.exp(-((x_-540)/70)**2-((y_-1180)/90)**2)); D = dessin(D, P([(502, 1282), (508, 1254, 1), (572, 1254, 1), (580, 1284), (540, 1292)])); D = np.maximum(D, .6*flou(svg(P([(512, 1284, 1), (570, 1284, 1), (600, 1380, 1), (486, 1380, 1)])), 8)); D = gens(D, 540, 1256, 112, ss=4, pose=K.DEBOUT, tours=K.penche(4, 4), tourne=180, mains=False, clairs=(K.VESTE,), lum=(-.4, .8, .5)); c, m = lueur(pts, .42); return fusain(np.clip(D-.9*m, 0, 1), 86, seed=17, craie=np.clip(c*1.4, 0, 1))


def quatorze():
    """« Quatorze morts. » La mine, énorme. Devant, la neige, les traces de ceux qui ont fui, et quatorze lampes."""
    r = random.Random(7); D = np.clip(.46+.34*souffle(-9, 560, 70, 6)+.2*lisse(260, 0, y_)-.34*np.exp(-((x_-560)/420)**2-((y_-400)/130)**2), .04, .95)
    for x, y, q, e, t in ((170, 150, [(260, 90), (480, 60), (800, -30)], 44, .95), (300, 190, [(390, 140), (620, 120), (1120, 40)], 40, .9), (905, 130, [(980, 70), (1120, 20)], 40, .95)): D = fumee(D, x, y, q, 13, e, t)
    ba = Z0('M-20 520V392L90 346L200 392V372L330 318L460 372V410H520V352L660 290L800 352V396L900 350L1000 396V372L1100 330V520Z')+''.join(Z0(f'M{x-w} 520L{x-w*.62} {y}H{x+w*.62}L{x+w} 520Z') for x, y, w in ((170, 150, 24), (300, 190, 21), (905, 130, 26))); D = dessin(D, ba+g('translate(590 420) scale(1.02)', chevalement(0, 0, 1)), .97, 1.2); D = D-.13*griffes(0, 1080, 360, 510, 70, 70, 0, 4, 3)
    s_ = lisse(508, 518, y_+4*bruit(H, W, 70, 2)); D = D*(1-s_)+s_*np.clip(.02+.11*lisse(.2, .95, souffle(3, 380, 34, 12))+.16*lisse(1180, 1420, y_), 0, 1); D = np.maximum(D, .42*flou(svg(P([(-40, 514, 1), (1120, 514, 1), (1120, 560, 1), (600, 590), (-40, 556, 1)])), 15))
    tr_ = np.zeros((H, W), 'float32')
    for i in range(26): a = -1.25+2.5*i/25+r.uniform(-.04, .04); x0, y0 = 560+r.uniform(-120, 120), 690+r.uniform(-40, 60); L_ = 900; tr_ = np.maximum(tr_, traces(courbe([(x0+L_*S(a)*1.1, y0+L_*C(a)*.95), (x0+L_*.5*S(a)+r.uniform(-50, 50), y0+L_*.42*C(a)), (x0, y0)]), 46, 15, 2.6))
    D = np.maximum(D, .40*tr_); la = lambda: T('M-34 -96Q-40 -160 0 -164Q40 -160 34 -96', 8)+Z0('M-46 -100L-30 -124H30L46 -100Z')+Z0('M-44 0H44V24H-44Z')+T('M-38 -100V0M38 -100V0M0 -100V0', 9)
    L_ = [(452, 676, .22), (652, 664, .22), (556, 728, .26), (764, 736, .27), (344, 760, .28), (474, 820, .33), (676, 840, .35), (872, 862, .37), (226, 884, .38), (380, 968, .45), (880, 1030, .52), (176, 1110, .60), (730, 1150, .64)]
    for i, (x, y, k) in enumerate(L_): a = r.uniform(-14, 14)+(78 if i in (2, 7, 11) else -80 if i in (4, 9) else 0); D = np.maximum(D, .46*flou(svg(g(f'translate({x} {y}) scale({k})', P([(-40, 14, 1), (44, 14, 1), (150, 130), (250, 214, 1), (226, 226, 1), (90, 130)]))), 9*k)); D = dessin(D, g(f'translate({x} {y}) rotate({a:.0f}) scale({k})', la()), .97, .6)
    x, y, k = 546, 1030, .56; D = D*(1-.9*flou(svg(ell(x, y-28, 74, 72)), 20)); c, m = lueur([(x, y-28, 19)], 1.6); D = dessin(D, g(f'translate({x} {y}) scale({k})', T('M-34 -96Q-40 -160 0 -164Q40 -160 34 -96', 9)+Z0('M-46 -100L-30 -124H30L46 -100Z')+Z0('M-44 0H44V24H-44Z')+T('M-38 -100V0M38 -100V0', 9)), .97, .6); return fusain(np.clip(D, 0, 1), 20, seed=21, craie=c)


def printemps():
    """« Au printemps, Étienne s'en va. » La terre verte à perte de vue ; la mine n'est plus qu'un trait au loin."""
    so = 560; r = random.Random(3); D = np.clip(.10+.30*lisse(.0, .9, souffle(-16, 520, 110, 9))*lisse(620, 60, y_)+.10*lisse(200, 0, y_), 0, 1); D = mont(D, 170, so, 120, 74, 6, .66, .3); D = dessin(D, g(f'translate(302 {so}) scale(.24)', chevalement(0, 0, 1)), .74, .8); D = fumee(D, 264, 502, [(300, 470), (420, 440), (640, 420)], 2.5, 15, .34); s_ = lisse(so-3, so+3, y_+4*bruit(H, W, 200, 2)); D = D*(1-s_)+s_*.06
    V = (690, so-14); xs = np.arange(-5200, 6600, 170); Y = np.clip(y_-so, 1, None)/(H-so); dr = V[0]+20*S(0)+(x_-V[0])/np.maximum(Y+.02, .01)*1.0; on = np.sin(dr/170*2*math.pi+1.1*bruit(H, W, (300, 90), 7)); D = np.maximum(D, s_*lisse(.25, 1, on)*lisse(.03, .5, Y)*.74*(.85+.3*bruit(H, W, (40, 120), 5)))
    ro = courbe([(690, 560), (668, 604), (724, 668), (660, 770), (470, 920), (520, 1130), (700, 1400)], 40); q = ''.join(f'<ellipse cx="{a[0]:.0f}" cy="{a[1]:.0f}" rx="{max(1.5, (a[1]-552)*.155):.1f}" ry="{max(1, (a[1]-552)*.045):.1f}"/>' for a in ro); ch = flou(svg(q), 1.6); D = D*(1-ch)+ch*(.03+.05*bruit(H, W, (90, 20), 4)); D = np.maximum(D, .55*np.clip(ch-cv2.warpAffine(ch, np.float32([[1, 0, -4], [0, 1, 0]]), (W, H)), 0, 1))
    v = ''
    for z in np.geomspace(1, 46, 62):
        y = so+(H-so)/z*1.02; k = 1.55/z
        for d_ in xs:
            X = V[0]+(d_-V[0]+85+r.uniform(-16, 16))*(y-so)/(H-so)
            if -15 < X < 1095 and r.random() < .86: yy = y+r.uniform(-7, 7)*k; w = r.uniform(-7, 7)*k; v += T(f'M{X:.1f} {yy:.1f}q{-4*k:.1f} {-16*k:.1f} {-20*k:.1f} {-26*k:.1f}M{X:.1f} {yy:.1f}q{2*k:.1f} {-22*k:.1f} {4*k+w:.1f} {-42*k:.1f}M{X:.1f} {yy:.1f}q{6*k:.1f} {-14*k:.1f} {22*k:.1f} {-22*k:.1f}', max(1.3, 7*k))
    ve = np.clip(svg(v)*1.1+.55*s_*lisse(150, 0, y_-so)*(.8+.3*bruit(H, W, (160, 14), 3)), 0, 1)*(1-ch); q, t = K.marche_(.02, 0); ho = np.zeros((H, W), 'float32'); ho = gens(ho, 590, 838, 132, pose=q, tours=t, mains=False, tourne=150); D = np.maximum(D, .5*flou(svg(P([(584, 838), (540, 852), (470, 880), (478, 886), (560, 860), (602, 842)])), 2.5)); D = gens(D, 590, 838, 132, ss=4, pose=q, tours=t, mains=False, tourne=150, clairs=(K.VESTE,), lum=(.25, .5, .9), clair_=.3); oi = ''.join(T(f'M{x-20*k} {y-8*k}q{10*k} {-8*k} {20*k} {8*k}q{10*k} {-16*k} {22*k} {-8*k}', 5*k) for x, y, k in ((760, 300, .9), (822, 262, .66), (872, 300, .5), (700, 262, .5), (930, 244, .4), (800, 342, .42))); D = dessin(D, oi, .85); return fusain(np.clip(D, 0, 1), -62, seed=31, craie=ve*(ho < .05), ccol='#5f9440')


# ------------------------------------------------------------ 07 : l'eau
def eau():
    """« Catherine et lui restent enfermés des jours, dans le noir. »"""
    n = bruit(H, W, 150, 2, 3); D = np.clip(.97-.10*np.abs(n), 0, 1); e = np.exp(-((x_-560)/270)**2-((y_-640)/210)**2); D = D-.90*e*(1+.25*n); D = D-.15*griffes(0, 1000, 60, 560, 90, 120, .5, 5, 8)
    D = dessin(D, P([(-40, 860, 1), (120, 800), (300, 776), (430, 764, 1), (740, 764, 1), (860, 800), (1120, 850, 1), (1120, 900, 1), (-40, 900, 1)]), .97); _q = K.blotti(); D = gens(D, 402, 774, 440, clairs=(K.VESTE,), pose=_q[0], tours=_q[1], lum=(.8, .3, .2), clair_=.6, coiffe='cheveux'); D = gens(D, 736, 774, 440, clairs=(K.COIFFE,), qui=K.FILLE, coiffe='beguin', pose=_q[0], tours=_q[1], tourne=-90, lum=(-.8, .3, .2), clair_=.7); ea = lisse(858, 864, y_); h_ = np.sin(y_/5.2+2*np.sin(x_/90+y_/40)); refl = np.exp(-((x_-562)/(60+.16*np.abs(y_-860)))**2)*lisse(1330, 900, y_); D = D*(1-ea)+ea*np.clip(.95-.95*refl*lisse(-.1, .5, h_+.5*bruit(H, W, (90, 7), 4))-.20*lisse(.55, 1, np.sin(y_/11+1.6*bruit(H, W, (190, 30), 6)))*lisse(700, 200, np.abs(x_-560))+.05*n, 0, 1)
    D = np.maximum(D, .97*svg(Z0('M0 872L60 878L40 890L0 888Z')+T('M180 1010L330 992', 15)+T('M800 1120L950 1146', 17))); c, m = lueur([(566, 738, 12)], 1.5); c = np.clip(c+.55*refl*ea*lisse(.0, .6, h_), 0, 1); D = D*(1-.9*np.clip(m+flou(m, 8)*2, 0, 1)); D = dessin(D, T('M548 758H584M553 716H579M566 716V698', 6)); return fusain(D, 4, seed=25, craie=c)


# ------------------------------------------------------------ 09 : Étienne
def etienne():
    """La feuille du personnage : en marche, de dos, assis, au loin. Casquette, col relevé, veste courte, les mains dans les poches."""
    n = bruit(H, W, 160, 5, 3); D = np.clip(.03+.05*n, 0, 1); S_ = lambda x, y, w: P([(x-w, y+4), (x, y-8), (x+w, y+2), (x+w*.7, y+16), (x-w*.6, y+18)]); D = np.maximum(D, .5*flou(svg(S_(250, 720, 190)+S_(590, 720, 110)+S_(890, 720, 120)+S_(190, 1262, 130)+S_(470, 1262, 90)+S_(690, 1262, 90)+S_(870, 1262, 60)+S_(990, 1262, 26)), 7))
    lu = dict(lum=(.7, .6, .25), clair_=.62); et = dict(lu, clairs=(K.VESTE,)); ca = dict(lu, clairs=(K.COIFFE,)); _q = K.marche(.02, .9); D = gens(D, 250, 716, 610, pose=_q[0], tours=_q[1], mains=False, **et); D = gens(D, 590, 716, 610, pose=K.DEBOUT, tours=K.penche(3, 2), tourne=180, mains=False, **et); D = gens(D, 890, 716, 610, pose=K.DEBOUT, tours=K.penche(3, 4), tourne=38, mains=False, **et)
    _q = K.blotti(); D = gens(D, 170, 1260, 520, pose=_q[0], tours=_q[1], **et); b_ = K.membres((2, 3, 0, 0), (-2, 3, 0, 0), (-6, 9, 22, -14), (-6, 9, 22, -14)); D = gens(D, 470, 1260, 560, qui=K.FILLE, coiffe='beguin', pose=b_, tours=K.penche(3, 6), tourne=34, mains=False, **ca); D = gens(D, 690, 1260, 480, qui=K.FEMME, coiffe='fichu', jupe=True, pose=b_, tours=K.penche(6, 10), tourne=30, mains=False, **lu); _q = K.marche(.0, .6); D = gens(D, 870, 1260, 190, pose=_q[0], tours=_q[1], mains=False, **et); D = gens(D, 990, 1260, 76, pose=_q[0], tours=_q[1], mains=False, **et); return fusain(D, -44, seed=35)


I = {'01': ('01 · Il arrive', arrive), '02': ('02 · Au fond', fond), '03': ('03 · La faim', coron), '04': ('04 · La forêt', foret), '05': ('05 · La grève', greve),
     '06': ('06 · Quatorze morts', quatorze), '07': ("07 · Dans l'eau", eau), '08': ('08 · Le printemps', printemps), '09': ('09 · Étienne, Catherine, sa mère', etienne)}
if __name__ == '__main__':
    O = Path('out/germinal-fusain'); O.mkdir(parents=True, exist_ok=True)
    for k in sys.argv[1:] or I: Image.fromarray(I[k][1]()).save(O/f'{k}.png')
    F_ = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 23); w, h = 440, 554; im = Image.new('RGB', (5*(w+14)+14, 2*(h+54)+14), '#f4efe4'); d = ImageDraw.Draw(im)
    for i, k in enumerate(I):
        x, y = 14+i % 5*(w+14), 14+i//5*(h+54); d.text((x, y), I[k][0], '#241e21', font=F_)
        if (O/f'{k}.png').exists(): im.paste(Image.open(O/f'{k}.png').resize((w, h), Image.LANCZOS), (x, y+36))
    im.save(O/'feuille.jpg', quality=93)
