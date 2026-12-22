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


def coffre():
    """Le coffre de l'usurière, ouvert, avec les gages : un collier, une montre. Repère du trésor."""
    B, H, F_ = '#5b1a22', '#7a2430', '#2b1216'
    s = p('M-262 -196L-236 -372Q-96 -402 44 -372L70 -196Z', F_, TRAIT, 5)+p('M-240 -206L-218 -352Q-96 -378 26 -352L48 -206Z', '#1b0d10')
    s += ''.join(p(f'M{a} -202L{b} -386L{b+16} -388L{a+18} -202Z', OCRE, TRAIT, 3) for a, b in ((-226, -204), (18, -4)))
    s += p('M-270 -200H78V6H-270Z', B, TRAIT, 5)+p('M-270 -200H78V-178H-270Z', H)+''.join(tr(f'M-268 {y}H76', F_, 4) for y in (-132, -86, -40))
    s += ''.join(p(f'M{x} -202h24V6h-24Z', OCRE, TRAIT, 3)+''.join(el(x+12, y, 4, 4, TRAIT) for y in (-184, -140, -96, -52, -10)) for x in (-228, 16))
    s += p('M-122 -206H-70V-142Q-96 -122 -122 -142Z', OCRE, TRAIT, 4)+el(-96, -172, 7, 7, TRAIT)+p('M-99 -170H-93L-90 -150H-102Z', TRAIT)
    for i in range(23):                                      # le collier de perles, qui déborde
        u = i/22; x = -196+88*u; y = -204+math.sin(math.pi*u)*92; s += el(x, y, 6.4, 6.4, CREAM, TRAIT, 2)
    return s


def montre():
    s = ''.join(g(f'translate({-46-15.5*i:.1f} {14+9*math.sin(i*.75):.1f}) rotate({22*math.cos(i*.75):.0f})', f'<ellipse rx="9.5" ry="{5.6 if i % 2 else 2.4}" fill="none" stroke="{TRAIT}" stroke-width="6"/><ellipse rx="9.5" ry="{5.6 if i % 2 else 2.4}" fill="none" stroke="{OCRE}" stroke-width="3"/>') for i in range(11))
    s += el(-36, 6, 9, 9, 'none', TRAIT, 7)+el(-36, 6, 9, 9, 'none', OCRE, 3.4)+el(0, 0, 33, 33, OCRE, TRAIT, 4)+el(0, 0, 26, 26, CREAM, TRAIT, 2.4)
    s += ''.join(tr(f'M{20*math.cos(a):.1f} {20*math.sin(a):.1f}L{24*math.cos(a):.1f} {24*math.sin(a):.1f}', TRAIT, 2.4) for a in (i*math.pi/6 for i in range(12)))
    return s+tr('M0 0L-9 -12M0 0L15 -6', TRAIT, 3)+el(0, 0, 3, 3, ROUGE)


def lampadaire(x):
    from anim_11_20 import LAMPE
    s = p(f'M{x-6} {SOL+30}L{x+6} {SOL+30}L{x+150} {SOL+420}L{x+108} {SOL+420}Z', FONCE)
    s += g(f'translate({x} {SOL+30}) scale(.56)', p(LAMPE, INK)+p('M-50 -806H50L82 -984H-82Z', SABLE)+p('M8 -806H50L82 -984H22Z', OCRE)+tr('M0 -806V-984', INK, 8)+p('M-24 -640H24V-622H-24ZM-22 -420H22V-404H-22Z', INK)+tr('M-46 -700Q0 -672 46 -700', INK, 9))
    return s


@lru_cache(None)
def loin():
    """Le paysage du 04, celui vers lequel on marche depuis le début : la ville d'un côté, l'eau de l'autre."""
    from anim_4_10 import arbre, net, suite, S
    z = list(net(arbre(4))[1]); return S(z[1]), suite(z[4:230]), [S(x) for x in z[231:417]], [len(x.get('d', '')) > 140 for x in z[231:417]]


BRUME = {'#221d1f': '#b18a40', '#d0142c': '#cc8a44', '#f6f0e4': '#ddbd72', '#c9a227': '#d3ae58'}
SOLC = {'#221d1f': '#a30f22', '#c9a227': '#e23a35'}
def encre(s, table, k):
    import re, anim_1_3 as D
    m = {a: D.teinte(b, a, k) for a, b in table.items()}; return re.sub('|'.join(m), lambda x: m[x[0]], s)


def paysage(t, hy):
    """Le ciel, le soleil, la ville et le sol. L'approche ne s'arrête jamais : au 04, on y est."""
    from anim_4_10 import avance, VILLE, EAU
    import anim_1_3 as D
    q = smooth5(6.45, 8.10, t); c = mix(mix(.46, .52, smooth5(1.2, 5.6, t)), 1, q); ax = -20*(1-q); k = doux(6.75, 7.90, t); hz, ville, eau, long_ = loin()
    s = p('M-10 -10H1100V1400H-10Z', D.teinte(SABLE, '#f6f0e4', k))
    b = mix(0, 1500, doux(6.5, 7.7, t))                      # l'ombre du ciel se retire vers le haut
    s += p(f'M-10 -10H1100V{hy-685-b:.1f}L-10 {hy-240-b:.1f}Z', D.teinte(OCRE, '#e3cf98', k)) if b < 1400 else ''
    s += hz
    r = random.Random(5)
    for i in range(9):                                       # de longs nuages gravés
        x, y, l = r.uniform(-100, 1000), hy-r.uniform(210, 640), r.uniform(150, 420); h = r.uniform(2.5, 6)*(1-doux(6.6, 7.5, t)); x += (t-3)*r.uniform(6, 14)
        if h > .1: s += p(f'M{x-l/2:.1f} {y:.1f}Q{x:.1f} {y-h*1.7:.1f} {x+l/2:.1f} {y:.1f}Q{x:.1f} {y+h:.1f} {x-l/2:.1f} {y:.1f}Z', '#a9842c' if i % 2 else '#f0dca6')
    T = f'translate({ax:.2f} {hy-711*c:.2f}) scale({c:.4f})'; trois = lambda d: d+(g('translate(2160 0) scale(-1 1)', d)+g('scale(-1 1)', d) if c < .999 else '')
    a = doux(7.95, 8.30, t)
    s += g(T, el(719, 404, 217, 217, D.teinte('#b98a24', '#c9a227', k))+(el(719+10*a, 404-4*a, 217, 217, 'none', '#221d1f', 4, a) if a > 0 else ''))
    s += g(T, g(avance(t, VILLE), trois(encre(ville, BRUME, k))))
    e = mix(.80, 1, q); w = doux(7.6, 8.3, t); tr_ = ''.join(g(f'translate({13*math.sin(2.2*t+(j+231)*.34)*w:.1f} 0)', x) if w and long_[j] else x for j, x in enumerate(eau))
    s += p(f'M-10 {hy:.1f}H1100V1400H-10Z', ROUGE)+g(f'translate({-60*(1-q):.1f} {hy-711*e:.2f}) scale({e:.4f})', g(avance(t, EAU), trois(encre(tr_, SOLC, k))))
    return s


def monde(t):
    """L'horizon, l'or, l'homme et son ombre ; puis on passe entre les barreaux."""
    from anim_11_20 import marcheur, PAS
    z, tx, ty = camera(t); mt = -1190*(1-doux(1.12, 2.40, t)) if t < 2.4 else 0
    s = paysage(t, SOL*z+ty+mt); fond = s; s = ''
    x = XM(t); reste = pas(9)-pas(t)
    if x < 1e4: s += lampadaire(38)
    if t < 6.3:
        or_, om = tresor(); s += g(f'translate(930 {SOL+16})', om+p('M-270 0H78L190 260Q30 300 -150 262Z', FONCE)+coffre()+or_)
        s += p(f'M856 {SOL+92}H930L960 {SOL+150}H884Z', FONCE)+g(f'translate(886 {SOL+72}) scale(1 .92)', montre())
        r = 47; X = mix(840, 712, 1-(1-max(0, min(1, (t-1.95)/1.35)))**2); b = 9*math.exp(-2.6*max(0, t-3.3))*math.sin(7*(t-3.3)) if t > 3.3 else 0
        s += p(f'M{X-r*.7:.1f} {SOL+44}Q{X} {SOL+36} {X+r*.95:.1f} {SOL+44}L{X+r*1.5:.1f} {SOL+140}Q{X+r*.7:.1f} {SOL+160} {X-r*.1:.1f} {SOL+140}Z', FONCE)+debout(X, SOL+46, r, (X-712)/r*57.3+b)
    k = max(0., min(1., (t-4.34)/1.16))
    if t >= 2.46: s += g(f'translate({x:.1f} {SOL+6})', ombre(k))
    lui = marcheur(.29-reste/(2*PAS*ECHM), smooth5(5.28, 5.72, t), 0, smooth5(5.5, 6.0, t))
    s += g(f'translate({x:.1f} {SOL+8}) scale({-ECHM:.4f} {ECHM:.4f})', lui)
    m = smooth5(5.50, 6.12, t); H_ = 330*m*(1+.05*math.sin(9*(t-6.0))*math.exp(-6*max(0, t-6.0))*(t > 6.0))
    if m > 0:                                                # l'ombre se redresse : la grille se lève devant lui
        L_ = 2.5*B0+8; gr = ''
        for i in IDX:
            gr += p(f'M{i*B0-5.5:.1f} {-H_:.1f}H{i*B0+5.5:.1f}V8H{i*B0-5.5:.1f}Z', INK)+tr(f'M{i*B0-2.6:.1f} {-H_+12:.1f}V2', OCRE, 1.5, .85)
            gr += p(f'M{i*B0-4} {-H_-6:.1f}L{i*B0-11} {-H_-24:.1f}L{i*B0} {-H_-52:.1f}L{i*B0+11} {-H_-24:.1f}L{i*B0+4} {-H_-6:.1f}Z', INK)+tr(f'M{i*B0-6} {-H_-24:.1f}L{i*B0} {-H_-42:.1f}', OCRE, 1.6, .85)
        gr += p(f'M{-L_} {-H_-8:.1f}H{L_}V{-H_+8:.1f}H{-L_}Z', INK)+tr(f'M{-L_+5} {-H_-3.5:.1f}H{L_-5}', OCRE, 1.8, .9)
        if m > .5:
            y = -H_*.52; gr += p(f'M{-L_+4} {y-5:.1f}H{L_-4}V{y+5:.1f}H{-L_+4}Z', INK)+tr(f'M{-L_+7} {y-2:.1f}H{L_-7}', OCRE, 1.5, .85)+''.join(el(i*B0, y, 8.5, 8.5, INK)+el(i*B0, y, 3, 3, OCRE) for i in IDX)
            gr += p(f'M{-2.5*B0-15} {y-34:.1f}h36v68h-36Z', INK, OCRE, 2)+el(-2.5*B0+3, y-6, 5, 5, OCRE)+p(f'M{-2.5*B0+1} {y-4:.1f}h4l3 20h-10Z', OCRE)
        s += g(f'translate({x:.1f} {SOL+6})', gr)
    Zn = math.exp(math.log(30)*doux(6.34, 7.60, t)**1.2); fx, fy = 540+1.42*116, 711-1.42*238      # entre deux barreaux, au-dessus de son épaule
    if t > 7.04:
        from anim_4_10 import cadre4
        fond += cadre4(t, Zn)
    if Zn > 29.5: return fond
    s = g(f'translate({tx:.1f} {ty+mt:.1f}) scale({z:.4f})', s); return fond+(s if Zn < 1.0001 else g(f'translate({fx:.1f} {fy:.1f}) scale({Zn:.4f}) translate({-fx:.1f} {-fy:.1f})', s))


def scene(t):
    s = monde(t)
    if t < 2.46:                                             # la hache du 01 s'abat, et devient son ombre
        k = doux(1.17, 2.46, t); th = math.radians(13); hx, hy = 778+math.cos(th)*(765-778)-math.sin(th)*(1480-536), 536+math.sin(th)*(765-778)+math.cos(th)*(1480-536)
        fx, fy = mix(hx, XM(t), k), mix(hy, SOL+12, k); s += g(f'translate({fx:.1f} {fy:.1f}) rotate({mix(13, -176, k):.2f}) scale({math.exp(math.log(.37)*k):.4f}) translate(-765 -1480)', axe())
    return s
