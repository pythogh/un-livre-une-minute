"""Plans 2 → 3 : la hache devient une paire de menottes. Le fer se referme en anneau, le manche se resserre en chaîne, son bout devient le second anneau.
Repère : le centre de la pièce, pour un rayon de 494."""
import io, math
from functools import lru_cache
import cv2, numpy as np, resvg_py
from PIL import Image
from affiches import p, tr, el, g, INK, CREAM


def anneau(ouvert, vif=1.):
    """Une menotte, suspendue par (0, 0) : le boîtier, la branche fixe à gauche, la mâchoire à droite, ouverte autour de la charnière du bas. vif : 0 = silhouette pleine, 1 = éclats et serrure."""
    cy, r = 208, 122; P = lambda a, q=r: (q*math.sin(math.radians(a)), cy-q*math.cos(math.radians(a)))
    arc = lambda a, b, q=r, sens=0: 'M%.1f %.1fA%d %d 0 0 %d %.1f %.1f' % (*P(a, q), q, q, sens, *P(b, q))
    s = tr('M0 -8V40', INK, 20) + el(0, -4, 17, 17, 'none', INK, 11)
    dents = ''.join(p('M%.1f %.1fL%.1f %.1fL%.1f %.1fZ' % (*P(a, r+12), *P(a+3, r+12+15*vif), *P(a+8, r+12)), INK) for a in range(24, 88, 8))
    mach = tr(arc(180, 24), INK, 30) + dents + tr(arc(160, 100, r-3), CREAM, 5, vif)
    s += g(f'rotate({ouvert:.1f} 0 {cy+r})', mach)
    s += tr(arc(-14, -180), INK, 42) + tr(arc(-62, -128, r+4), CREAM, 6, vif)
    s += p('M-62 58Q-62 34 -40 34H40Q58 34 62 52L70 92Q72 112 52 114L-22 122Q-78 142 -84 128Q-62 108 -62 58Z', INK)
    s += (g('', el(-4, 68, 10, 10, CREAM) + p('M-8 70H0L4 94H-12Z', CREAM), vif) if vif > 0 else '')
    return s + el(0, cy+r, 27, 27, INK) + (el(0, cy+r, 8, 8, CREAM) if vif > .5 else '')


INC, ECH, DIST = 38, .82, 276                               # la diagonale de la paire, sa taille, la distance du centre à chaque anneau
mix = lambda a, b, k: a+(b-a)*k
def pose(cote, dedans):                                     # les deux anneaux sont symétriques par rapport au centre de la pièce
    return g(f'rotate({INC+(180 if cote < 0 else 0)}) translate({DIST-208*ECH:.1f} 0) rotate(-90) scale({ECH})', dedans)


def contours(svg):
    """Bord extérieur et plus grand trou d'une silhouette noire, en points réguliers."""
    im = Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-600 -700 1200 1400"><rect x="-600" y="-700" width="1200" height="1400" fill="#fff"/>{svg}</svg>', width=3600, height=4200))).convert('L')
    c, h = cv2.findContours((np.asarray(im) < 128).astype('uint8'), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    def pts(a, n):
        a = a[:, 0].astype(float)/3-[600, 700]; b = np.r_[a, a[:1]]; q = np.r_[0, np.cumsum(np.hypot(*np.diff(b, axis=0).T))]; u = np.linspace(0, q[-1], n, endpoint=False)
        z = np.c_[np.interp(u, q, b[:, 0]), np.interp(u, q, b[:, 1])]; return z if np.sum(z[:, 0]*np.roll(z[:, 1], -1)-z[:, 1]*np.roll(z[:, 0], -1)) > 0 else z[::-1]
    e = max((a for a, y in zip(c, h[0]) if y[3] < 0), key=cv2.contourArea); t = [a for a, y in zip(c, h[0]) if y[3] >= 0]
    return pts(e, 480), pts(max(t, key=cv2.contourArea), 200) if t else None


def aligne(a, b):
    """Fait partir a du point qui raccourcit le plus les trajets vers b."""
    a0, b0 = a-a.mean(0), b-b.mean(0); k = min(range(0, len(a), 4), key=lambda i: np.sum((np.roll(a0, -i, 0)-b0)**2)); return np.roll(a, -k, 0)


@lru_cache(None)
def formes():
    from anim_1_3 import X, Y
    M = lambda d: g(f'scale(.83) translate({-X} {-Y}) rotate(13 778 536)', d)
    fer = contours(M(p('M724 238Q788 217 866 241L858 620L706 640Z', INK, INK, 20) + p('M140 283Q410 408 675 327L936 307L950 615L713 634Q420 672 167 922Q60 631 140 283Z', INK, INK, 14)))[0]
    bout = contours(M(p('M690 1200L848 1200L858 1480H672Z', INK, INK, 20)))[0]
    a1, t1 = contours(pose(-1, anneau(0, 0))); a2, t2 = contours(pose(1, anneau(0, 0)))
    th = math.radians(13); c, q = math.cos(th), math.sin(th); T = lambda x, y: np.array([(778+c*(x-778)-q*(y-536)-X)*.83, (536+q*(x-778)+c*(y-536)-Y)*.83])
    return aligne(fer, a1), a1, t1, aligne(bout, a2), a2, t2, T(782, 560), T(765, 1300)


def paire(k, ouvert=0., vif=1.):
    """k : 0 = la hache, 1 = les menottes fermées ; ouvert : les mâchoires, en degrés."""
    f = lambda a, b: (lambda u: u*u*(3-2*u))(max(0., min(1., (k-a)/(b-a))))
    fer, a1, t1, bout, a2, t2, A0, B0 = formes()
    d = np.array([math.cos(math.radians(INC)), math.sin(math.radians(INC))]); l = DIST-208*ECH+6
    # la chaîne : le manche se resserre, puis ses maillons s'ouvrent
    A, B = mix(A0, -d*l, f(0, .85)), mix(B0, d*l, f(0, .85)); v = B-A; n = 5; L_ = np.hypot(*v)/n; a = math.degrees(math.atan2(v[1], v[0])); w = f(.1, .9); s = ''
    nv = np.array([-v[1], v[0]])/np.hypot(*v); b0, b1 = 62*(1-f(0, .5)), 70*(1-f(0, .5))   # le manche plein, qui s'amincit
    if b0 > 3: s += p('M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in (A+nv*b0, B+nv*b1, B-nv*b1, A-nv*b0))+'Z', INK)
    for i in range(n):
        P = A+v*(i+.5)/n; e = 13 if i % 2 else 40; h = mix(104, e, w); lg = L_*mix(1.5, 1.62 if i % 2 == 0 else 1.12, w); tr_ = 14*f(.62, .95)
        d_ = f'M{-lg/2+min(h, lg)/2:.1f} {-h/2:.1f}H{lg/2-min(h, lg)/2:.1f}A{min(h, lg)/2:.1f} {h/2:.1f} 0 0 1 {lg/2-min(h, lg)/2:.1f} {h/2:.1f}H{-lg/2+min(h, lg)/2:.1f}A{min(h, lg)/2:.1f} {h/2:.1f} 0 0 1 {-lg/2+min(h, lg)/2:.1f} {-h/2:.1f}Z'
        trou = f'M{-lg/2+11:.1f} 0A{tr_*.7:.1f} {tr_*.7:.1f} 0 0 1 {-lg/2+11+tr_*.7:.1f} {-tr_*.7:.1f}H{lg/2-11-tr_*.7:.1f}A{tr_*.7:.1f} {tr_*.7:.1f} 0 0 1 {lg/2-11-tr_*.7:.1f} {tr_*.7:.1f}H{-lg/2+11+tr_*.7:.1f}A{tr_*.7:.1f} {tr_*.7:.1f} 0 0 1 {-lg/2+11:.1f} 0Z' if tr_ > .5 and i % 2 == 0 else ''
        s += g(f'translate({P[0]:.1f} {P[1]:.1f}) rotate({a:.1f})', f'<path d="{d_}{trou}" fill="{INK}" fill-rule="evenodd"/>')
    if k >= 1: return s + pose(-1, anneau(ouvert, vif)) + pose(1, anneau(ouvert, vif))
    ch = lambda P: 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in P)+'Z'
    for u, v_, t, dep in ((fer, a1, t1, 0), (bout, a2, t2, 0)):   # le trou s'ouvre du centre de l'anneau
        c = t.mean(0); o = f(.46, 1); c1 = mix(u.mean(0), c, f(dep, .92)); s += f'<path d="{ch(mix(u, v_, f(dep, .92)))}{ch(c1+(t-c)*o) if o > .02 else ""}" fill="{INK}" fill-rule="evenodd"/>'
    return s
