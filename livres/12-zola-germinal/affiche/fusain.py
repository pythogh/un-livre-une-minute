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
def arrive():
    """Le même matin. Une montagne de charbon, et un homme."""
    t = svg(P([(300, 1010, 1), (420, 820), (560, 560), (690, 330), (770, 250), (850, 300), (960, 470), (1120, 640, 1), (1120, 1010, 1)])); n = bruit(H, W, 90, 3, 3); D = .05+.20*lisse(900, 0, y_)*(1+.7*n); D += .10*lisse(700, 1000, y_)
    D = np.maximum(D, flou(t, 5)*(.80+.20*bruit(H, W, 60, 4, 3)+.10*lisse(300, 900, y_))); D = np.maximum(D, .5*traine(flou(t, 9), 120, math.pi)*.9)
    eb = bruit(H, W, (26, 70), 6, 2); D = D-t*.34*lisse(.25, .9, eb)*lisse(1080, 500, x_)
    ch = svg(chevalement(330, 1006, 1.28)); fum = svg(P([(108, 690), (80, 610), (150, 540), (260, 520), (420, 440), (620, 400), (700, 300), (520, 330), (330, 390), (170, 450), (60, 540), (70, 640)])); D = np.maximum(D, flou(ch, 1.2)*.92); D = np.maximum(D, traine(flou(ch, 3), 60, -.1)*.5); D = np.maximum(D, flou(fum, 26)*.72*(1+.4*n))
    neige = lisse(996, 1012, y_+6*bruit(H, W, 60, 8)); D = D*(1-neige)+neige*(.03+.13*lisse(.1, .8, bruit(H, W, (240, 26), 9, 2))+.10*lisse(1150, 1360, y_)); D = np.maximum(D, .9*svg(T('M-10 1008Q300 1000 520 1010T1100 1004', 4)))
    D = np.maximum(D, .5*flou(svg(P([(540, 1234), (470, 1262), (380, 1296), (350, 1300), (372, 1306), (480, 1276), (590, 1240)])), 4)); D = gens(D, 556, 1238, 214, clairs=(K.VESTE,), pose=(_q := K.marche(.0, .9))[0], tours=_q[1], mains=False, lum=(.9, .4, .1), clair_=.35); pas_ = ''.join(f'<ellipse cx="{506-i*37-(i*i)*.5:.0f}" cy="{1240+i*6+(8 if i % 2 else 0)}" rx="{9+i*.5}" ry="{3.4+i*.2}"/>' for i in range(13)); D = np.maximum(D, svg(pas_)*.5)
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
        cl = np.isin(I_, clairs).astype('float32'); b_ = np.clip(cl-(cv2.erode(cl, np.ones((3, 3)), iterations=max(1, int(e*.055))) > 0), 0, 1)*(1 if e > 9 else .6); omb = .10+.62*lisse(.50, -.45, N@l); c_ = np.clip(np.maximum(omb, .92*np.maximum(b_, cv2.GaussianBlur(saut, (0, 0), .7)*1.2)), 0, 1); d = np.where(cl > 0, c_, d)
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


# ------------------------------------------------------------ 03 : le fond
def fond(dx=0, f=None):
    """« Au fond, une jeune ouvrière, Catherine, » Toute la terre au-dessus d'elle."""
    n = bruit(H, W, 120, 4, 3); D = np.ones((H, W), 'float32')*.93+.10*n; D = D-.26*griffes(-60, 1080, 40, 930, 190, 150, .12, 5, 3)-.20*griffes(0, 1080, 60, 900, 60, 90, 1.2, 4, 5)
    haut, bas = 968+14*np.sin(x_/90)+10*bruit(H, W, 50, 8, 2), 1222+8*np.sin(x_/130); gal = lisse(-4, 4, y_-haut)*lisse(4, -4, y_-bas); d = np.hypot((x_-748)/470, (y_-1090)/250); D = D*(1-gal)+gal*np.clip(.02+.92*lisse(.25, 1.35, d)+.10*n, 0, 1)
    bois = ''.join(T(f'M{x} {1230}L{x+r_} {960}', w)+T(f'M{x+r_-46} {972+e}L{x+r_+52} {966-e}', w*.9) for x, r_, w, e in ((110, 10, 30, 3), (250, -8, 26, -3), (486-60, 6, 24, 2), (1010, -12, 30, -2))); D = dessin(D, bois, .97)
    D = dessin(D, g(f'translate({622+dx} 1222) scale(.47)', berline())+T('M-10 1226H1090', 7)); D = np.maximum(D, .8*svg(''.join(Z0(f'M{x} 1230h46l6 16h-56Z') for x in range(-10, 1080, 92))))
    D = gens(D, 506+dx, 1224, 322, qui=K.FILLE, coiffe='beguin', clairs=(K.COIFFE,), pose=(_q := K.pousse() if f is None else K.pousse_(f))[0], tours=_q[1], lum=(.5, .9, .2), clair_=.75)
    c, m = lueur([(908, 1036, 12)]); D = D*(1-.9*np.clip(flou(m, 9)*2+m, 0, 1)); D = dessin(D, T('M908 966V1014M892 1020H924M894 1056H922', 5)); return fusain(D, 18, seed=11, craie=c, clair=.55*griffes(700, 860, 1000, 1030, 4, 60, .05, 3, 4))


# ------------------------------------------------------------ 04 : la table
def table():
    """« Pourtant, chez elle aussi, on a faim. » Vue du plafond : sept autour d'un pain."""
    n = bruit(H, W, 140, 6, 3); cx, cy = 540, 660; d = np.hypot((x_-cx), (y_-cy)*.98); D = np.clip(.03+.95*lisse(220, 640, d+40*n)+.07*n, 0, 1); D = np.maximum(D, .30*svg(''.join(T(f'M{x} -10V1380', 4) for x in range(40, 1080, 118)))*lisse(700, 300, d))
    Q = [(250, 470, 1), (250, 690, 0), (262, 880, 1), (830, 470, 0), (836, 680, 2), (820, 880, 0), (540, 962, 2)]; om = ''
    for x, y, k in Q: a = math.atan2(y-cy, x-cx); e = (1.0, .92, .70)[k]; om += Z0(f'M{x+70*e*C(a+1.57):.0f} {y+70*e*S(a+1.57):.0f}L{x+900*C(a+.16):.0f} {y+900*S(a+.16):.0f}L{x+900*C(a-.16):.0f} {y+900*S(a-.16):.0f}L{x-70*e*C(a+1.57):.0f} {y-70*e*S(a+1.57):.0f}Z')
    D = np.maximum(D, flou(svg(om), 9)*.86); tb = svg(Z0('M352 372L730 366L736 888L346 894Z')); D = D*(1-tb)+tb*(.10+.10*n); D = np.maximum(D, .5*svg(T('M478 372L474 892M606 370L610 890', 4))); D = dessin(D, T('M352 372L730 366L736 888L346 894Z', 9), .95)
    for x, y, k in Q:
        a = math.degrees(math.atan2(y-cy, x-cx)); cote = 90 if x < 400 else -90 if x > 700 else 180; qui, co, h = ((K.HOMME, 'casquette', 640), (K.FEMME, 'fichu', 640), (K.FILLE, 'cheveux', 620))[k]; q, t = K.assis(((44, 14, 86, -24), (44, 14, 86, -24)), 24, 26); r = math.radians(cote); D = gens(D, x-math.sin(r)*h*.15, y-math.cos(r)*h*.13*-1*(1 if cote == 180 else 0)*-1, h, halo=.5, qui=qui, coiffe=co, jupe=k == 1, pose=q, tours=t, tourne=cote, plonge=86, lum=(-S(r)*-1, -C(r)*1, .8) if False else ((540-x)/300, (y-660)/-300, .55), clair_=.85)
    for x, y in ((404, 486), (402, 680), (408, 842), (676, 482), (680, 676), (668, 836), (540, 846)): b = svg(ell(x, y, 33, 31)); D = D*(1-b); D = dessin(D, T(f'M{x-33} {y}a33 31 0 1 0 66 0a33 31 0 1 0 -66 0', 5)+T(f'M{x-20} {y+12}a24 22 0 0 0 40 0', 3), .9)
    D = dessin(D, P([(508, 640), (530, 618), (566, 622), (580, 648), (560, 672), (522, 670)]), .62); D = np.maximum(D, .9*svg(T('M528 630L536 662M546 626L554 662', 4))); c = np.clip(flou(svg(ell(540, 560, 60, 60)), 90)*1.5, 0, .42); return fusain(D, -38, seed=14, craie=c)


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
        y = 818+j*13+j*j*.55; h = 66+j*6.5; q = ''.join(pose(round(x+r.uniform(-9, 9)), round(y+r.uniform(-5, 5)), h*r.uniform(.9, 1.06), ombre_(r.choice(('casquette', 'casquette', 'nu', 'fichu')))) for x in np.arange(-20+j*9 % 31, 1110, h*.40) if abs(x-540) > 0); m = flou(svg(q), .8); D = D*(1-m)+m*(.34+.040*j); D = D-.30*np.clip(m-cv2.warpAffine(m, np.float32([[1, 0, 2], [0, 1, 3]]), (W, H)), 0, 1)
        pts += [(r.uniform(0, 1080), y-h*.42, 2.3+.22*j) for _ in range(9)]
    D = D*(1-.86*np.exp(-((x_-556)/128)**2-((y_-1000)/170)**2)); cl = svg(P([(200, 1140), (360, 1064), (560, 1040), (760, 1066), (900, 1150), (830, 1260), (560, 1300), (270, 1250)])); D = D*(1-.95*flou(cl, 16)); D = dessin(D, g('translate(556 1216)', P([(-96, 22), (-84, -44, 1), (84, -44, 1), (100, 24), (0, 44)]))); b = svg(ell(556, 1172, 84, 15)); D = D*(1-b*.75); D = dessin(D, T('M472 1172a84 15 0 1 0 168 0a84 15 0 1 0 -168 0M510 1172a46 8 0 1 0 92 0', 4), .9); D = gens(D, 556, 1178, 300, pose=K.DEBOUT, tours=K.penche(4, 4), tourne=180, mains=False, clairs=(K.VESTE,), lum=(-.5, .7, .5)); D = np.maximum(D, .6*flou(svg(P([(480, 1250, 1), (640, 1250, 1), (700, 1380, 1), (470, 1380, 1)])), 14)); c, m = lueur([a_ for a_ in pts if abs(a_[0]-556) > 110], .6); return fusain(np.clip(D-.8*m, 0, 1), 84, seed=17, craie=np.clip(c*1.5, 0, 1))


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
    D = dessin(D, P([(-40, 860, 1), (120, 800), (300, 776), (430, 764, 1), (740, 764, 1), (860, 800), (1120, 850, 1), (1120, 900, 1), (-40, 900, 1)]), .97); _q = K.blotti(); D = gens(D, 402, 774, 440, clairs=(K.VESTE,), pose=_q[0], tours=_q[1], lum=(.8, .3, .2), clair_=.6, coiffe='cheveux'); D = gens(D, 736, 774, 440, clairs=(K.COIFFE,), qui=K.FILLE, coiffe='beguin', pose=_q[0], tours=_q[1], tourne=-90, lum=(-.8, .3, .2), clair_=.7); ea = lisse(858, 864, y_); h_ = np.sin(y_/5.2+2*np.sin(x_/90+y_/40)); refl = np.exp(-((x_-562)/(60+.16*np.abs(y_-860)))**2)*lisse(1330, 900, y_); D = D*(1-ea)+ea*np.clip(.95-.95*refl*lisse(-.1, .5, h_+.5*bruit(H, W, (90, 7), 4))-.20*lisse(.55, 1, np.sin(y_/11+1.6*bruit(H, W, (190, 30), 6)))*lisse(700, 200, np.abs(x_-560))+.05*n, 0, 1)
    D = np.maximum(D, .97*svg(Z0('M0 872L60 878L40 890L0 888Z')+T('M180 1010L330 992', 15)+T('M800 1120L950 1146', 17))); c, m = lueur([(566, 738, 12)], 1.5); c = np.clip(c+.55*refl*ea*lisse(.0, .6, h_), 0, 1); D = D*(1-.9*np.clip(m+flou(m, 8)*2, 0, 1)); D = dessin(D, T('M548 758H584M553 716H579M566 716V698', 6)); return fusain(D, 4, seed=25, craie=c)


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
    D = np.maximum(D, .45*flou(svg(P([(700, 1016), (610, 1060), (500, 1118), (470, 1130), (510, 1134), (640, 1080), (790, 1020)])), 7)); _q = K.marche(.02, .0); D = gens(D, 742, 1020, 430, clairs=(K.VESTE,), pose=_q[0], tours=_q[1], mains=False, tourne=74, lum=(.7, .6, .2), clair_=.5); ho = (homme_(W, H, 742, 1020, 430, pose=_q[0], tours=_q[1], mains=False, tourne=74))[0]; oi = ''.join(T(f'M{x-20*k} {y-8*k}q{10*k} {-8*k} {20*k} {8*k}q{10*k} {-16*k} {22*k} {-8*k}', 5*k) for x, y, k in ((700, 220, 1.1), (770, 180, .8), (820, 236, .6), (620, 190, .6))); D = dessin(D, oi, .85); return fusain(D, -60, seed=31, craie=np.clip(svg(v)*1.1*(1-ho), 0, 1), ccol='#5f9440')


# ------------------------------------------------------------ 09 : Étienne
def etienne():
    """La feuille du personnage : en marche, de dos, assis, au loin. Casquette, col relevé, veste courte, les mains dans les poches."""
    n = bruit(H, W, 160, 5, 3); D = np.clip(.03+.05*n, 0, 1); S_ = lambda x, y, w: P([(x-w, y+4), (x, y-8), (x+w, y+2), (x+w*.7, y+16), (x-w*.6, y+18)]); D = np.maximum(D, .5*flou(svg(S_(250, 720, 190)+S_(590, 720, 110)+S_(890, 720, 120)+S_(190, 1262, 130)+S_(470, 1262, 90)+S_(690, 1262, 90)+S_(870, 1262, 60)+S_(990, 1262, 26)), 7))
    lu = dict(lum=(.7, .6, .25), clair_=.62); et = dict(lu, clairs=(K.VESTE,)); ca = dict(lu, clairs=(K.COIFFE,)); _q = K.marche(.02, .9); D = gens(D, 250, 716, 610, pose=_q[0], tours=_q[1], mains=False, **et); D = gens(D, 590, 716, 610, pose=K.DEBOUT, tours=K.penche(3, 2), tourne=180, mains=False, **et); D = gens(D, 890, 716, 610, pose=K.DEBOUT, tours=K.penche(3, 4), tourne=38, mains=False, **et)
    _q = K.blotti(); D = gens(D, 170, 1260, 520, pose=_q[0], tours=_q[1], **et); b_ = K.membres((2, 3, 0, 0), (-2, 3, 0, 0), (-6, 9, 22, -14), (-6, 9, 22, -14)); D = gens(D, 470, 1260, 560, qui=K.FILLE, coiffe='beguin', pose=b_, tours=K.penche(3, 6), tourne=34, mains=False, **ca); D = gens(D, 690, 1260, 480, qui=K.FEMME, coiffe='fichu', jupe=True, pose=b_, tours=K.penche(6, 10), tourne=30, mains=False, **lu); _q = K.marche(.0, .6); D = gens(D, 870, 1260, 190, pose=_q[0], tours=_q[1], mains=False, **et); D = gens(D, 990, 1260, 76, pose=_q[0], tours=_q[1], mains=False, **et); return fusain(D, -44, seed=35)


I = {'01': ('01 · Il arrive', arrive), '02': ('02 · Le fond', fond), '03': ('03 · La faim', table), '04': ('04 · La forêt', foret), '05': ('05 · La grève', greve),
     '06': ('06 · Quatorze morts', quatorze), '07': ("07 · Dans l'eau", eau), '08': ('08 · Le printemps', printemps), '09': ('09 · Étienne, Catherine, sa mère', etienne)}
if __name__ == '__main__':
    O = Path('out/germinal-fusain'); O.mkdir(parents=True, exist_ok=True)
    for k in sys.argv[1:] or I: Image.fromarray(I[k][1]()).save(O/f'{k}.png')
    F_ = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 23); w, h = 440, 554; im = Image.new('RGB', (5*(w+14)+14, 2*(h+54)+14), '#f4efe4'); d = ImageDraw.Draw(im)
    for i, k in enumerate(I):
        x, y = 14+i % 5*(w+14), 14+i//5*(h+54); d.text((x, y), I[k][0], '#241e21', font=F_)
        if (O/f'{k}.png').exists(): im.paste(Image.open(O/f'{k}.png').resize((w, h), Image.LANCZOS), (x, y+36))
    im.save(O/'feuille.jpg', quality=93)
