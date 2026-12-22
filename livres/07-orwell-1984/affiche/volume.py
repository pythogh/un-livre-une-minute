"""Livre 7 · vraie 3D pour les objets : caméra, boîtes, cylindres, feuilles qui se courbent. Les faces sont coupées au plan proche, dessinées du fond vers nous.
Repère : x à droite, y en haut, z devant."""
import numpy as np
from commun import *


class Cam:
    def __init__(s, cible, d, plongee, lacet=0., f=1150, cx=540, cy=680):
        """Regarde cible à la distance d ; plongee en degrés (90 : à la verticale)."""
        a, b = math.radians(plongee), math.radians(lacet); T = np.asarray(cible, float); s.f, s.cx, s.cy, s.d = f, cx, cy, d
        s.k = np.array([S_(b)*C_(a), -S_(a), C_(b)*C_(a)]); s.i = np.array([C_(b), 0, -S_(b)]); s.j = np.cross(s.k, s.i); s.o = T-d*s.k
    balance = 0.                                                # phase d'une lampe qui se balance
    def loc(s, q): v = np.asarray(q, float)-s.o; return np.array([v@s.i, v@s.j, v@s.k])
    def pt(s, q): x, y, z = s.loc(q); z = max(z, 1e-3); return s.cx+s.f*x/z, s.cy-s.f*y/z
    def z(s, q): return s.loc(q)[2]
    def ech(s, q): return s.f/max(1e-3, s.z(q))
    def pol(s, P, pres=.04):
        """Polygone 3D → points écran, coupé devant la caméra."""
        L = [s.loc(q) for q in P]; R = []
        for a, b in zip(L, L[1:]+L[:1]):
            if a[2] >= pres: R.append(a)
            if (a[2] >= pres) != (b[2] >= pres): t = (pres-a[2])/(b[2]-a[2]); R.append(a+t*(b-a))
        return [(s.cx+s.f*x/z, s.cy-s.f*y/z) for x, y, z in R]
    def face(s, P, c, **k):
        q = s.pol(P); return p(poly([(round(x, 1), round(y, 1)) for x, y in q]), c, **k) if len(q) > 2 else ''
    def fil(s, P, c, w):
        """Ligne 3D ; w en mètres."""
        L = [q for q in P if s.z(q) > .04]
        return ''.join(tr('M%.1f %.1fL%.1f %.1f' % (*s.pt(a), *s.pt(b)), c, round(max(.8, w*(s.ech(a)+s.ech(b))/2), 1)) for a, b in zip(L, L[1:])) if len(L) > 1 else ''
def S_(a): return math.sin(a)
def C_(a): return math.cos(a)


def rect_sol(x0, z0, x1, z1, y=0.): return [(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)]
def boite(cam, x0, y0, z0, x1, y1, z1, dessus, avant, gauche, droite, arriere=None):
    """Boîte droite ; seules les faces tournées vers la caméra sont dessinées."""
    s = ''; ox, oy, oz = cam.o
    if arriere and oz > z1: s += cam.face([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], arriere)
    if ox < x0: s += cam.face([(x0, y0, z0), (x0, y0, z1), (x0, y1, z1), (x0, y1, z0)], gauche)
    if ox > x1: s += cam.face([(x1, y0, z0), (x1, y0, z1), (x1, y1, z1), (x1, y1, z0)], droite)
    if oz < z0: s += cam.face([(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)], avant)
    return s+(cam.face(rect_sol(x0, z0, x1, z1, y1), dessus) if oy > y1 else '')
def cylindre(cam, A, B, r, tons, lum=-1):
    """Barre ronde : du plus sombre (bord) au plus clair (reflet), en bandes décalées vers la lumière. tons : 3 à 5 couleurs."""
    if cam.z(A) < .05 or cam.z(B) < .05: return ''
    (xa, ya), (xb, yb) = cam.pt(A), cam.pt(B); ea, eb = r*cam.ech(A), r*cam.ech(B); n = math.hypot(xb-xa, yb-ya) or 1; ux, uy = -(yb-ya)/n, (xb-xa)/n
    if ux*lum < 0: ux, uy = -ux, -uy
    s = ''; m = len(tons)
    for i, c in enumerate(tons):
        q = i/m; w = (1, .80, .52, .24, .10)[i] if m <= 5 else 1-q; o = (0, .13, .26, .40, .46)[i]
        s += p(poly([(xa+ux*ea*(o-w), ya+uy*ea*(o-w)), (xa+ux*ea*(o+w), ya+uy*ea*(o+w)), (xb+ux*eb*(o+w), yb+uy*eb*(o+w)), (xb+ux*eb*(o-w), yb+uy*eb*(o-w))]), c)
    return s
def disque(cam, c, r, coul, n=28, rz=None, **k): return cam.face([(c[0]+r*C_(a), c[1], c[2]+(rz or r)*S_(a)) for a in np.linspace(0, math.tau, n, endpoint=False)], coul, **k)
