"""Livre 2 · 19 → 22, essai animé : l'image se brise comme une vitre. Silence, puis chaque balle la fait éclater ; au cinquième coup elle tombe en morceaux et le soleil du tribunal monte derrière.
PYTHONPATH=outils python3 …/choc.py [début fin | instants…]"""
from lot30 import *
import lot30 as L30
from shapely.geometry import LineString, Point, box
from shapely.ops import polygonize, unary_union
OUT = 'out/camus-choc'
TI = G_.TIRS; TR = L25.L2.TROUS if hasattr(L25.L2, 'TROUS') else G_.TROUS
IMP = [(540+388*x, 440+388*y) for x, y, _ in TR]             # chaque impact tombe là où sera le trou, puis le juge
CHUTE, LEVE = 46.68, (46.78, 47.56)
CADRE = box(-60, -60, 1140, 1420)


@lru_cache(None)
def fissures(n):
    """Toutes les fêlures après n + 1 coups : des rayons brisés jusqu'au bord, reliés par des anneaux irréguliers."""
    L = [CADRE.exterior]
    for i in range(n+1):
        r = random.Random(40+7*i); X, Y = IMP[i]; m = 13 if i == 0 else 10; A = [2*math.pi*k/m+r.uniform(-.17, .17) for k in range(m)]; loin = 1700 if i == 0 else (430, 520, 470, 1700)[i-1]; R_ = []
        for a in A:
            P = [(X, Y)]; d = 0; b = a
            while d < loin: q = r.uniform(70, 150)*(1+d/500); d += q; b = a+r.uniform(-.09, .09); P.append((X+d*C(b), Y+d*S(b)))
            R_.append(LineString(P)); L.append(R_[-1])
        for ray in ((44, 128, 292, 560) if i == 0 else (40, 112, 236)):
            q = [R_[k].interpolate(ray*r.uniform(.80, 1.22)) for k in range(m)]; L.append(LineString([(o.x, o.y) for o in q+q[:1]]))
    return [e for e in polygonize(unary_union([l.intersection(CADRE) if i else l for i, l in enumerate(L)])) if e.area > 60]
@lru_cache(None)
def eclats(n):
    """Les morceaux après n + 1 coups, chacun avec le morceau dont il vient."""
    F = fissures(n); av = eclats(n-1) if n else None; S_ = []
    for k, e in enumerate(F):
        c = e.representative_point(); par = None
        if av: par = next((j for j, (q, *_) in enumerate(av) if q.contains(c)), None)
        r = random.Random(1000*n+k); S_.append((e, (e.centroid.x, e.centroid.y), par, r.uniform(-1, 1), r.uniform(.7, 1.35), r.uniform(0, 1)))
    return S_
def pousse(n, k, t):
    """Déplacement et rotation d'un morceau : la somme des chocs qu'il a reçus."""
    e, (cx, cy), par, tw, f, _ = eclats(n)[k]; dx = dy = a = 0
    if n and par is not None: dx, dy, a = pousse(n-1, par, t)
    X, Y = IMP[n]; u = t-TI[n]; d = math.hypot(cx-X, cy-Y)+1
    if u < 0: return dx, dy, a
    w = (1-math.exp(-26*u))+.10*min(u, 1.2)+amorti(u, .35, 9, 38); F_ = (46 if n == 0 else 40)*f*math.exp(-d/(620 if n == 0 else 330))+(9 if n == 0 else 3)
    return dx+F_*w*(cx-X)/d, dy+F_*w*(cy-Y)/d, a+tw*w*(9*math.exp(-d/260)+1.2)
def lieu(t):
    s = fond(JA)+L25.sans_tir(lambda: L16.scene(t, 0))
    for a, b in L23.APRES: s = s.replace(a, a+b)
    return re.sub(r'<path d="M0 -26L40 -60L58[^>]*/>', '', s)      # pas d'éclair au bout du bras : on ne le voit pas tirer
def derriere(t):
    """La nuit, et le soleil du tribunal qui monte, déjà percé de cinq trous : c'est l'image par laquelle commence le 22."""
    y = 1500*(1-sort(*LEVE, t)**1.0) if t < LEVE[1] else 0; s = fond(NUIT)
    return s if t < LEVE[0] else s+g(f'translate(0 {y:.1f})', el(540, 440, 388, 388, JA)+g('translate(540 440) scale(.388)', ''.join(L25.trou(i, max(t, 47.5)) for i in range(5)).replace(JF, JA)))


def choc(t):
    n = sum(t >= u for u in TI)-1
    if n < 0: return lieu(t)
    v = sum(amorti(t-u, 1, 13, 52) for u in TI if t >= u); s = derriere(t); q = ''
    for k, (e, (cx, cy), par, tw, f, h) in enumerate(eclats(n)):
        X, Y = min(IMP[:n+1], key=lambda o: math.hypot(cx-o[0], cy-o[1]))
        if math.hypot(cx-X, cy-Y) < 40: continue                # au point d'impact, il ne reste rien
        dx, dy, a = pousse(n, k, t); c = t-CHUTE-.24*h*(1-cy/1700)
        if c > 0: dy += 3500*c*c+120*c; a += tw*150*c; dx += tw*170*c
        if cy+dy > 1700: continue
        E_ = e.buffer(-1.2)
        if E_.is_empty: continue
        d = L30._dd(E_); q += f'<clipPath id="e{k}"><path d="{d}"/></clipPath><g transform="translate({dx:.1f} {dy:.1f}) rotate({a:.2f} {cx:.1f} {cy:.1f})"><g clip-path="url(#e{k})"><use href="#lieu"/></g><path d="{d}" fill="none" stroke="{LUM}" stroke-width="2.2" opacity=".75"/></g>'
    return f'<defs><g id="lieu">{lieu(t)}</g></defs>'+s+g(f'translate({16*v:.1f} {-13*v:.1f}) rotate({.7*v:.2f} 540 680)', q)
LUM = '#fffaec'


def episode(t): return choc(t) if L16.A20 <= t < 47.60 else L27.episode(t)
dessin = episode
if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, *A) if len(A) == 2 else rendre(episode, OUT, 0, 0, instants=A)
