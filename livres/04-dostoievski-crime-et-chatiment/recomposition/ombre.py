"""02 et 03 : une seule image. Il tourne le dos à l'or, son ombre est une hache ; puis la même ombre devient les barreaux d'une prison."""
import math, random
from functools import lru_cache
import numpy as np
from affiches import p, tr, el, g, clip, poly, INK, OCRE, SABLE, CREAM, NOIX, BRUN
ROUGE, FONCE = '#d0142c', '#9c0f22'
OMB, CLAIR, TRAIT = '#8f6a26', '#ead08a', '#3b2a15'         # l'or : ombre, lumière, gravure
mix = lambda a, b, k: a+(b-a)*k
def doux(a, b, t): f = max(0., min(1., (t-a)/(b-a))); return f*f*(3-2*f)
def smooth5(a, b, t): f = max(0., min(1., (t-a)/(b-a))); return f**3*(f*(6*f-15)+10)


# ------------------------------------------------------------ l'or
def feuille(x, y, a, l, w, c): return g(f'translate({x:.2f} {y:.2f}) rotate({a:.1f})', p(f'M0 0Q{l*.45:.2f} {-w:.2f} {l:.2f} 0Q{l*.45:.2f} {w:.2f} 0 0Z', c))


@lru_cache(None)
def rouble(r):
    """Le rouble de face : listel, grènetis, couronne de laurier, valeur."""
    s = el(0, 0, r, r, OCRE, TRAIT, r*.035) + el(0, 0, r*.925, r*.925, 'none', CLAIR, r*.075) + el(0, 0, r*.875, r*.875, OCRE, TRAIT, r*.022)
    s += ''.join(el(r*.805*math.cos(a), r*.805*math.sin(a), r*.019, r*.019, TRAIT) for a in (i*math.pi/36 for i in range(72)))
    for sg in (-1, 1):                                       # deux branches nouées en bas
        q = [(sg*r*.60*math.sin(b), r*.60*math.cos(b)) for b in (math.radians(8+i*11.5) for i in range(13))]
        s += tr('M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in q), TRAIT, r*.022)
        for i, (x, y) in enumerate(q[:-1]):
            d = math.degrees(math.atan2(q[i+1][1]-y, q[i+1][0]-x))
            for e in (-34, 34): s += feuille(x, y, d+e, r*.19, r*.062, TRAIT)
        s += feuille(*q[-1], math.degrees(math.atan2(q[-1][1]-q[-2][1], q[-1][0]-q[-2][0])), r*.17, r*.055, TRAIT)
    T = lambda y, h, m, e=0: f'<text x="{e/2:.1f}" y="{y:.1f}" text-anchor="middle" font-family="Liberation Serif" font-weight="bold" font-size="{h:.1f}" letter-spacing="{e:.1f}" fill="{TRAIT}">{m}</text>'
    s += T(r*.10, r*.56, '1') + T(r*.31, r*.19, 'РУБЛЬ', r*.012)
    return s + clip(f'M{-r*.86:.1f} 0A{r*.86:.1f} {r*.86:.1f} 0 1 1 {r*.86:.1f} .1A{r*.86:.1f} {r*.86:.1f} 0 1 1 {-r*.86:.1f} 0Z', p(f'M{-r*.75:.1f} {-r}H{-r*.18:.1f}L{-r*.72:.1f} {r}H{-r*1.3:.1f}Z', '#fff4cf', op=.30))


def debout(x, y, r, rot):                                    # une pièce sur sa tranche, vue de face, avec son épaisseur
    e = r*.13; s = el(x+e, y-r, r, r, OMB, TRAIT, r*.045)
    s += ''.join(tr(f'M{x+r*math.cos(a):.1f} {y-r+r*math.sin(a):.1f}h{e:.1f}', TRAIT, r*.018) for a in (math.radians(v) for v in range(-86, 90, 6)))
    return s + g(f'translate({x:.1f} {y-r:.1f}) rotate({rot:.1f})', rouble(r))


R0, RY, EP = 70, 17, 21
def couchee(x, y, r=R0, dessus=False):
    """Une pièce à plat : tranche striée, modelée en trois tons."""
    ry = r*RY/R0; b = f'M{x-r:.1f} {y-EP:.1f}V{y:.1f}A{r} {ry:.1f} 0 0 0 {x+r:.1f} {y:.1f}V{y-EP:.1f}A{r} {ry:.1f} 0 0 1 {x-r:.1f} {y-EP:.1f}Z'
    X = lambda a: x+r*math.sin(math.radians(a)); Y = lambda a: y-EP+ry*math.cos(math.radians(a))
    band = lambda a0, a1, c: p(poly([(X(a), Y(a)) for a in range(a0, a1+1, 4)]+[(X(a), Y(a)+EP) for a in range(a1, a0-1, -4)]), c)
    s = p(b, OCRE) + band(-62, -26, CLAIR) + band(38, 90, OMB)
    s += ''.join(tr(f'M{X(a):.1f} {Y(a)+4:.1f}v{EP-7}', TRAIT, 1.7, .62) for a in range(-84, 88, 7)) + p(b, 'none', TRAIT, 3.4)
    if dessus:
        s += el(x, y-EP, r, ry, CLAIR, TRAIT, 3.4) + el(x, y-EP+.6, r*.87, ry*.85, OCRE, TRAIT, 2) + el(x, y-EP+.6, r*.60, ry*.58, 'none', OMB, 2)
        s += p(f'M{x-r*.80:.1f} {y-EP:.1f}A{r*.80:.1f} {ry*.78:.1f} 0 0 1 {x-r*.1:.1f} {y-EP-ry*.77:.1f}L{x-r*.1:.1f} {y-EP-ry*.60:.1f}A{r*.62:.1f} {ry*.60:.1f} 0 0 0 {x-r*.62:.1f} {y-EP:.1f}Z', '#fff4cf', op=.45)
        s += g(f'translate({x:.1f} {y-EP+.6:.1f}) scale(1 {RY/R0*1.12:.3f})', f'<text y="{r*.27:.1f}" text-anchor="middle" font-family="Liberation Serif" font-weight="bold" font-size="{r*.80:.1f}" fill="{TRAIT}">1</text>')
    return s


PILES = [(-112, -26, 9), (152, -30, 11), (22, -20, 15), (-212, 0, 5), (92, 2, 8), (236, 4, 6), (-52, 14, 3)]   # x, avancée, nombre
@lru_cache(None)
def tresor():
    q = random.Random(12); s = o = ''
    for x, dy, n in PILES:
        h = n*EP; o += p(f'M{x-R0} {dy}L{x+R0} {dy}L{x+R0+h*.42:.0f} {dy+h*1.15:.0f}Q{x+h*.42:.0f} {dy+h*1.15+26:.0f} {x-R0+h*.42:.0f} {dy+h*1.15:.0f}Z', FONCE)
        for i in range(n): s += couchee(x+q.uniform(-4.5, 4.5), dy-i*EP, R0, i == n-1)
    return s, o


# ------------------------------------------------------------ l'ombre
def axe(): 
    import anim_1_3 as D
    return D.SIL


@lru_cache(None)
def parts():
    """La hache, puis les barreaux : mêmes morceaux. Repère : les pieds de l'homme."""
    from anim_4_10 import polygone, contour
    th = math.radians(-176); c, q = math.cos(th), math.sin(th); k = .37
    T = lambda P: np.c_[(c*(P[:, 0]-765)-q*(P[:, 1]-1480))*k, (q*(P[:, 0]-765)+c*(P[:, 1]-1480))*k+6]
    fer = polygone('M140 283Q410 408 675 327L936 307L950 615L713 634Q420 672 167 922Q60 631 140 283Z').buffer(7)
    man = polygone('M724 238Q788 217 866 241L836 751L858 1480H672L712 866Z').buffer(9)
    a, b = T(contour(fer)), T(contour(man)); n = len(a)
    L2 = 2.5*B1+11; u = np.linspace(-L2, L2, n//2); d = np.array([(x, BAS+11) for x in u]+[(x, BAS-11) for x in u[::-1]])   # la traverse du bas
    bar = np.array([(mix(-.5*B0, -.5*B1, v)-mix(5, 9, v), BAS*v) for v in np.linspace(0, 1, n//2)]+[(mix(-.5*B0, -.5*B1, v)+mix(5, 9, v), BAS*v) for v in np.linspace(1, 0, n//2)])
    al = lambda u, v: np.roll(u, -min(range(n), key=lambda i: np.sum((np.roll(u-u.mean(0), -i, 0)-(v-v.mean(0)))**2)), 0)
    sens = lambda z: z if np.sum(z[:, 0]*np.roll(z[:, 1], -1)-z[:, 1]*np.roll(z[:, 0], -1)) > 0 else z[::-1]
    a, b, d, bar = map(sens, (a, b, d, bar)); return al(a, d), d, al(b, bar), bar


B0, B1, BAS, IDX = 58, 92, 428, (-2.5, -1.5, -.5, .5, 1.5, 2.5)   # écart des barreaux aux pieds et en bas, longueur
def ombre(k):
    """k : 0 = la hache, 1 = une grille de prison, couchée devant lui."""
    a, d, b, bar = parts(); f = lambda u, v: smooth5(u, v, k); e = f(.05, 1)
    s = p(poly(mix(a, d, f(0, .85))), INK) + p(poly(mix(b, bar, f(0, .75))), INK)
    if k <= .05: return s
    for i in IDX[:2]+IDX[3:]:                                # le manche se divise en barreaux
        x0, x1 = i*B0*e, i*B1*e; y1 = mix(430, BAS, e); w0, w1 = 5, 9
        s += p(poly([(x0-w0, 2), (x0+w0, 2), (x1+w1, y1), (x1-w1, y1)]), INK)
    c = f(.6, 1); X = lambda y: 2.5*mix(B0, B1, y/BAS)*c
    for y, h in ((4, 6), (190, 8)):
        if c > 0: s += p(f'M{-X(y)-5*c:.1f} {y-h}H{X(y)+5*c:.1f}V{y+h}H{-X(y)-5*c:.1f}Z', INK)
    return s


# ------------------------------------------------------------ la scène
SOL = 792; ECHM = 250/138
def pas(t):                                                  # la distance parcourue : pas réguliers, il ralentit et s'arrête sur « personne »
    V, A, B, F = 104, 1.60, 5.62, .8; r = max(0, B-t); return V*((B-A)-F/2-(r*r/(2*F) if r < F else r-F/2))
XM = lambda t: 604-pas(t)


def camera(t):
    k = smooth5(4.05, 5.60, t); z = mix(1, 1.42, k); x = XM(t); return z, mix(x, 540, k)-z*x, mix(SOL, 711, k)-z*SOL


def monde(t, dx=0.):
    """L'horizon, l'or, l'homme et son ombre. dx : le travelling vers Saint-Pétersbourg."""
    from anim_11_20 import marcheur, PAS
    z, tx, ty = camera(t); mt = -1190*(1-doux(1.12, 2.40, t))      # l'horizon descend : la caméra se relève
    if t > 5.7: mt = 0
    x = XM(t); D = 604-x; reste = pas(9)-pas(t)
    s = p(f'M-1500 -1500H4500V{SOL}H-1500Z', SABLE)+p(f'M-1500 -1500H3000V-600L-1500 1130V{SOL}Z', OCRE)
    s = clip(f'M-1500 -1500H3000V{SOL}H-1500Z', s)
    or_, om = tresor(); s += p(f'M-1500 {SOL}H4500V3000H-1500Z', ROUGE)+(g(f'translate(930 {SOL+16})', om+or_) if t < 6.3 else '')
    # une pièce lui court après, et se couche contre rien : il ne se retourne pas
    r = 47; X = mix(840, 712, 1-(1-max(0, min(1, (t-1.95)/1.35)))**2); b = 9*math.exp(-2.6*max(0, t-3.3))*math.sin(7*(t-3.3)) if t > 3.3 else 0
    if t < 6.3: s += p(f'M{X-r*.7:.1f} {SOL+44}Q{X} {SOL+36} {X+r*.95:.1f} {SOL+44}L{X+r*1.5:.1f} {SOL+140}Q{X+r*.7:.1f} {SOL+160} {X-r*.1:.1f} {SOL+140}Z', FONCE)+debout(X, SOL+46, r, (X-712)/r*57.3+b)
    k = max(0., min(1., (t-4.34)/1.16))
    if t >= 2.46: s += g(f'translate({x:.1f} {SOL+6})', ombre(k))
    lui = marcheur(.29-reste/(2*PAS*ECHM), smooth5(5.28, 5.72, t), 0, smooth5(5.5, 6.0, t))
    s += g(f'translate({x:.1f} {SOL+8}) scale({-ECHM:.4f} {ECHM:.4f})', lui)
    # l'ombre se redresse : la grille se lève devant lui
    m = smooth5(5.50, 6.12, t); H_ = 330*m*(1+.05*math.sin(9*(t-6.0))*math.exp(-6*max(0, t-6.0))*(t > 6.0))
    if m > 0:
        gr = ''.join(p(f'M{i*B0-5.5:.1f} {-H_:.1f}H{i*B0+5.5:.1f}V8H{i*B0-5.5:.1f}Z', INK) for i in IDX); L_ = 2.5*B0+8
        gr += p(f'M{-L_} {-H_-8:.1f}H{L_}V{-H_+8:.1f}H{-L_}Z', INK)+(p(f'M{-L_+4} {-H_*.52-5:.1f}H{L_-4}V{-H_*.52+5:.1f}H{-L_+4}Z', INK) if m > .5 else '')
        s += g(f'translate({x:.1f} {SOL+6})', gr)
    return g(f'translate({tx+dx:.1f} {ty+mt:.1f}) scale({z:.4f})', s)


def scene(t, dx=0.):
    s = monde(t, dx)
    if t < 2.46:                                             # la hache du 01 s'abat, et devient son ombre
        k = doux(1.17, 2.46, t); th = math.radians(13); hx, hy = 778+math.cos(th)*(765-778)-math.sin(th)*(1480-536), 536+math.sin(th)*(765-778)+math.cos(th)*(1480-536)
        fx, fy = mix(hx, XM(t), k), mix(hy, SOL+12, k); s += g(f'translate({fx:.1f} {fy:.1f}) rotate({mix(13, -176, k):.2f}) scale({math.exp(math.log(.37)*k):.4f}) translate(-765 -1480)', axe())
    return s
