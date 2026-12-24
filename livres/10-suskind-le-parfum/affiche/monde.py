"""Livre 10 · un seul monde, une seule caméra. Tout objet est planté sur le sol, à sa distance ; quand la caméra bouge, tout suit la même perspective.
Interdit ici : faire glisser ou grossir un calque à part. Une planche validée sert de modèle : ref() retrouve la place réelle d'un objet d'après sa place dans la planche."""
from film1 import *
import film1 as F1
FOC = 900.


class Cam:
    """x, z : où l'on est ; h : la hauteur de l'œil ; hy : la ligne d'horizon à l'écran (lever ou baisser les yeux)."""
    def __init__(s, z=0., h=1.6, hy=560., x=0.): s.x, s.z, s.h, s.hy = x, z, h, hy
    def __call__(s, X, Y, Z): d = max(.02, Z-s.z); return 540+FOC*(X-s.x)/d, s.hy+FOC*(s.h-Y)/d
    def d(s, Z): return Z-s.z
def camera(t, K):
    """K : [(t, z, h, hy[, x])] — toutes les grandeurs passent ensemble par les mêmes repères."""
    return Cam(*(cle(t, [(k[0], (k+(0.,))[j]) for k in K]) for j in (1, 2, 3, 4)))
def ref(c, xs, ys, ks, Z=None):
    """La place réelle d'un objet dont le pied est en (xs, ys) à l'échelle ks, vu par c → (X, Z, mètres par unité, hauteur du pied)."""
    if Z is None: Z = c.z+FOC*c.h/(ys-c.hy); Y = 0.
    else: Y = c.h-(ys-c.hy)*(Z-c.z)/FOC
    return c.x+(xs-540)*(Z-c.z)/FOC, Z, ks*(Z-c.z)/FOC, Y
class Lieu:
    """On pose des choses ; elles se dessinent de la plus loin à la plus proche."""
    def __init__(s, c): s.c, s.L, s.n = c, [], 0
    def pose(s, X, Z, m, svg, Y=0., avant=0.):
        """svg : dessin dont le pied est en (0, 0) ; m : mètres par unité ; avant : passe devant à distance égale."""
        d = s.c.d(Z)
        if d < .30: return
        k = FOC*m/d; x, y = s.c(X, Y, Z); s.n += 1
        s.L.append((-Z+avant, s.n, svg if callable(svg) else None, x, y, k, svg))
    def libre(s, Z, svg): s.n += 1; s.L.append((-Z, s.n, None, None, 0, 0, svg))
    def dessin(s):
        o = ''
        for _, _, f, x, y, k, svg in sorted(s.L, key=lambda q: q[:2]):
            o += svg if x is None else g(f'translate({x:.2f} {y:.2f}) scale({k:.5f})', svg() if f else svg) if -4000 < x < 5000 else ''
        return o
def quad(c, P, col, op=1, pres=.22):
    """Une face plane du monde (murs, planches, plafonds), coupée devant l'œil."""
    n = c.z+pres; o = []
    for a, b in zip(P, P[1:]+P[:1]):
        if a[2] >= n: o.append(a)
        if (a[2] >= n) != (b[2] >= n): f = (n-a[2])/(b[2]-a[2]); o.append(tuple(a[i]+(b[i]-a[i])*f for i in range(3)))
    return p(poly([c(*q) for q in o]), col, op=op) if len(o) > 2 else ''


# ------------------------------------------------------------ le pavé : des pierres ancrées dans le monde. Leur teinte tient à leur place, elle ne change jamais quand on bouge
TP = (IVO, CREME, '#e9bfae', '#d59a87', '#bd7463', '#984a3f', '#742c2a', '#52191d', '#38101a', '#240a10', '#180709')
@lru_cache(6000)
def _rang(gr, j, w, larg):
    r = random.Random(gr*7919+j); x = -larg+w*r.uniform(0, 1); o = []
    while x < larg: l = w*r.uniform(.72, 1.32); o.append((x, l, r.uniform(-1, 1), tuple(r.uniform(-1, 1) for _ in range(4)))); x += l
    return o
def paves(c, val, w=.30, pas=.21, zmax=16., joint='#12060a', gr=1, tons=TP, fond_=None, larg=9., x0=None, x1=None, var=.055, zmin=None):
    """val(X, Z), en mètres du monde : 0 plein soleil … 1 dans l'ombre."""
    n = len(tons)-1; B = {}; hy, h = c.hy, c.h; ymax = 1400; dmin = max(.42, FOC*h/max(1., ymax-hy)-pas) if ymax > hy else 99; dm = max(dmin, (zmin or -99)-c.z)
    ton = lambda v: tons[max(0, min(n, round(v*n)))]
    y1 = hy+FOC*h/(zmax-c.z) if zmax-c.z > .5 else 1400
    if y1 > 1400: return ''
    for j in range(int((c.z+dm)/pas), int(zmax/pas)):
        Z = j*pas; d = Z-c.z
        if d < dm-pas or d < .40: continue
        X = 600*d/FOC+w; ya, yb = hy+FOC*h/(d+.012), hy+FOC*h/(d+pas-.012)
        if ya < -20: continue
        for x, l, al, ji in _rang(gr, j, w, larg):
            if x+l < c.x-X or x > c.x+X or x0 is not None and (x+l*.5 < x0 or x+l*.5 > x1): continue
            v = val(x+l/2, Z+pas/2)
            if v is None: continue
            a, b = x+.012+.006*ji[0], x+l-.012+.006*ji[1]; ea, eb = 540+FOC*(a-c.x)/(d+.012), 540+FOC*(b-c.x)/(d+.012); fa, fb = 540+FOC*(a+.010*ji[2]-c.x)/(d+pas-.012), 540+FOC*(b+.010*ji[3]-c.x)/(d+pas-.012); q = B.setdefault(ton(min(1, max(0, v+var*al))), [])
            if eb-ea > 26: u = .16*(eb-ea); w_ = .16*(fb-fa); e = .26*(ya-yb); q.append(f'M{ea+u:.1f} {ya:.1f}L{eb-u:.1f} {ya:.1f}Q{eb:.1f} {ya:.1f} {mix(eb, fb, .26):.1f} {ya-e:.1f}L{mix(eb, fb, .74):.1f} {yb+e:.1f}Q{fb:.1f} {yb:.1f} {fb-w_:.1f} {yb:.1f}L{fa+w_:.1f} {yb:.1f}Q{fa:.1f} {yb:.1f} {mix(ea, fa, .74):.1f} {yb+e:.1f}L{mix(ea, fa, .26):.1f} {ya-e:.1f}Q{ea:.1f} {ya:.1f} {ea+u:.1f} {ya:.1f}Z')
            else: q.append(f'M{ea:.1f} {ya:.1f}L{eb:.1f} {ya:.1f}L{fb:.1f} {yb:.1f}L{fa:.1f} {yb:.1f}Z')
    s = R(-20, y1, 1120, 1420-y1, joint) if x0 is None else quad(c, [(x0, 0, max(c.z+.3, zmin or -99)), (x1, 0, max(c.z+.3, zmin or -99)), (x1, 0, zmax), (x0, 0, zmax)], joint)
    return s+''.join(p(''.join(v), k) for k, v in B.items())
def lum_axe(l0, l1=0., z0=0., fl=.55, x=0.): return lambda X, Z: min(1, max(0, (abs(X-x)/(l0+l1*(Z-z0))-1+fl)/(2*fl)))**.9
def lum_rond(cx, cz, rx, rz, coeur=.2): return lambda X, Z: min(1, max(0, (math.hypot((X-cx)/rx, (Z-cz)/rz)-coeur)/(1-coeur)))
def lum_mix(a, b, k): return a if k <= 0 else b if k >= 1 else (lambda X, Z: mix(a(X, Z), b(X, Z), k))


# ------------------------------------------------------------ le ciel : à l'infini. Il ne change ni de taille ni de place, il suit seulement le regard
def ciel(c, el_, r, cols, fond_, pas=.42, n=(), nc='#a53a2d', t=0, etoiles=0., soleil_=IVO, x=540):
    y = c.hy-el_; m = len(cols); s = R(-20, -20, 1120, 1440, fond_)+cercles(x, y, [(r*(1+pas*(m-i)), q) for i, q in enumerate(cols)])
    if etoiles > 0: s += groupe(''.join(el(round(540+620*_al(71, i), 1), round(y+900*_al(72, i), 1), 1.6+1.5*abs(_al(73, i)), 1.6+1.5*abs(_al(73, i)), PEAU, op=.35+.45*abs(S(1.1*t+i))) for i in range(130)), etoiles)
    s += nuees([(a+v*t, y+b, w, h) for a, b, w, h, v in n], nc) if n else ''
    return s+(el(x, y, r, r, soleil_) if soleil_ else '')
def lune(c, el_, r, x=540): return A3.lune(x, c.hy-el_, r, CREME, PEAU)


# ------------------------------------------------------------ les gens
MT = 1.70/386                                                                   # une tête coiffée et son manteau : 386 unités, 1,70 m
def corps(ty, c, l): return dep(0, -330, _tete(ty, c, l))
def debout(h_m, lum=PEAU, t=1., **k): return lambda: lui(0, 0, 276, lum, t, **k)      # 276 unités de haut
M_LUI = lambda h: h/276
@lru_cache(64)
def _passant(ph, sg, c, l, ch):
    """Un homme de profil qui marche, chapeau sur la tête : seize moments d'un pas, dessinés une fois."""
    q = MA.figure(ph/16, lambda q: homme(q, c)+(A1.tricorne(1, -131, .62, c, l) if ch else ''), c, .9); return g(f'scale({sg} 1)', q)
def marcheur(dist, sg, c=NN, l=PEAU, ch=True):
    """dist : le chemin parcouru, en mètres ; le pas suit exactement. 138 unités = 1,70 m."""
    return _passant(int(dist/(2*MA.PAS*1.70/138)*16) % 16, sg, c, l, ch)
__all__ = [n for n in dir() if not n.startswith('__')]+['_f', '_al', '_tete', '_rang']
