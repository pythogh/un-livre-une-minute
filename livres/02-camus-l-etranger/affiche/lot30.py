"""Livre 2 · 16 à 18 : la plage en ligne, avec une autre mer et sans cailloux. Le soleil, le rocher, les deux hommes et la caméra ne changent pas.
PYTHONPATH=outils python3 …/lot30.py [début fin | instants…]"""
from lot29 import *
import lot23 as L23, large as G_, re
OUT = 'out/camus-lot30'
CL = ('#4a93dd', '#6faae6', '#a9cdf2')
# plus rien de semé sur le sable : ni grains, ni galets, ni algues, ni bois flotté
_g1, _g2 = grains(-60, 1140, 830, 1420, 58, 3, JO), grains(-1700, 2800, 1100, 4000, 70, 8, JO)
L23.APRES[:] = [(a, b) for a, b in L23.APRES if a not in (_g1, _g2)]
MER0 = p('M-1800 420H3000V900H-1800Z', BF); HO = 422
def _bez(P, n=70): return [tuple(sum(c*q[i] for c, q in zip(((1-u)**3, 3*u*(1-u)**2, 3*u*u*(1-u), u**3), P)) for i in (0, 1)) for u in np.linspace(0, 1, n)]
@lru_cache(None)
def rive():
    """La ligne du rivage déjà en ligne."""
    P = _bez([(-1800, 1050), (-900, 1010), (-400, 900), (-60, 772)])+_bez([(-60, 772), (160, 700), (330, 604), (620, 596)])+_bez([(620, 596), (910, 588), (1000, 560), (1160, 536)])+_bez([(1160, 536), (1320, 512), (2000, 500), (3000, 505)])
    x = np.linspace(-1800, 3000, 700); return x, np.interp(x, [a for a, _ in P], [b for _, b in P])
def ligne(w, f, a=1.):
    """Une ligne entre l'horizon (w = 0) et le rivage (w = 1), qui ondule d'autant plus qu'elle est proche."""
    x, y = rive(); d = (y-HO)*w; return np.c_[x, HO+d+a*.055*d*(np.sin(x/92+f)+.5*np.sin(x/41+1.7*f))]
def nappe(L_, c): return p('M'+'L'.join(f'{a:.1f} {b:.1f}' for a, b in L_)+'L3000 1100L-1800 1100Z', c)
def mer_(t):
    o = lambda i: .018*S(1.1*t+1.3*i); s = ''
    for i, (w, c) in enumerate(((.10, '#17508f'), (.26, '#1b5ca4'), (.44, BL), (.62, '#2f7fd2'), (.78, CL[0]), (.90, CL[1]))): s += nappe(ligne(w+o(i), .8*i+.12*t), c)
    for i in range(4):                                         # les rouleaux : ils naissent fins au large, grossissent en venant, et s'effilent en arrivant
        z = (t/5.6+i/4) % 1; w = .06+.84*z**1.25; e = .078*S(math.pi*z)**1.25
        if e > .0004: A, B = ligne(w, 1.9*i+.12*t), ligne(w+e, 1.9*i+.12*t+.08); s += p('M'+'L'.join(f'{a:.1f} {b:.1f}' for a, b in np.r_[A, B[::-1]])+'Z', CR)
    return s
_plage = G_.plage
def plage(t, *a, **k):
    v = G_.vagues; G_.vagues = lambda *q: ''
    try: s = _plage(t, *a, **k)
    finally: G_.vagues = v
    assert MER0 in s; x, y = rive(); b = .022*S(1.9*t)
    bord = lambda w0, w1, c: p('M'+'L'.join(f'{a:.1f} {q:.1f}' for a, q in np.r_[np.c_[x, HO+(y-HO)*w0], np.c_[x, HO+(y-HO)*w1][::-1]])+'Z', c)
    s = s.replace(_g1, '').replace(_g2, '').replace(MER0, MER0+mer_(t), 1); m = re.search(r'<path d="M-1800 1050C[^>]*stroke-width="17"[^>]*/>', s); assert m
    return s[:m.start()]+bord(.97, 1.20, JO)+bord(.955+b, 1.055+b, CR)+bord(1.05+b, 1.075+b, CL[2])+s[m.end():]
G_.plage = plage
for _m in list(sys.modules.values()):
    if getattr(_m, 'plage', None) is _plage: _m.plage = plage



# ------------------------------------------------------------ l'homme sans nom : un vrai corps assis, puis couché, d'un seul tenant
import lot11 as L11, lot16 as L16, lot25 as L25, lot20 as L20, plan20 as P20
from corps import pli
from shapely.ops import unary_union as UU
from shapely.geometry import Polygon as Pg
from shapely.affinity import rotate as RT, translate as TL
def _dd(G):
    G = [G] if G.geom_type == 'Polygon' else list(G.geoms); return ''.join('M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in r.coords)+'Z' for a in G for r in (a.exterior, *a.interiors))
def pose19(t):
    """L'inclinaison du dos et la place de la main avant : celles de lot11.py, pour que le couteau reste juste."""
    d = 19+7*rampe(42.35, 42.9, t)+.8*S(1.5*t); (mx, my), b = L11.main19(t); r = math.radians(d); x, y = mx, my+346; return d, b, (x*C(r)-y*S(r), x*S(r)+y*C(r)-40)
def corps19(c, d, main, tete, genou, pied1, pied2, main2, coude=-1, b1=0, b2=52):
    """Bassin en (0, -42) ; d : dos penché en arrière. Une jambe pliée (genou levé, pied à plat), l'autre allongée ; l'avant-bras posé sur le genou."""
    r = math.radians(d); H = (0, -42); ep = (H[0]+206*S(r), H[1]-206*C(r)); mi = (H[0]+100*S(r)+9, H[1]-100*C(r)+5); cou = (ep[0]+34*S(r)-4, ep[1]-34*C(r)); F = []
    F += [os2(H, 43, mi, 41), os2(mi, 41, ep, 39), os2(ep, 24, cou, 17)]
    n = [(x*.96, y*.96) for x, y in lissage(TETE, 8)]; F.append(TL(RT(Pg(n).buffer(0), tete, origin=(0, 68)), cou[0], cou[1]-60))
    for a, bas, sg in ((pied1, b1, 1), (pied2, b2, 1)):
        k = pli(H, a, 156, 156, sg); F += [os2(H, 36, k, 25), os2(k, 25, a, 17), RT(Pg([(a[0]+x, a[1]+y) for x, y in ((20, 26), (24, -10), (-16, -18), (-50, 4), (-70, 14), (-72, 26))]).buffer(3), bas, origin=a)]
    k = pli(ep, main, 122, 112, coude); bras_ = UU([os2(ep, 27, k, 20), os2(k, 20, main, 13), Pg([(main[0]+16*C(q), main[1]+12*S(q)) for q in np.linspace(0, 6.28, 16)])]); k2 = pli(ep, main2, 122, 112, coude); F += [os2(ep, 25, k2, 19), os2(k2, 19, main2, 13)]
    T_ = UU([q.buffer(0) for q in F]+[bras_]).buffer(5).buffer(-5); dos = UU([os2(mi, 41, ep, 39), os2(H, 43, mi, 41)])
    s = p(_dd(T_), c)
    return s+(p(_dd(bras_.difference(TL(bras_, 2, -7)).intersection(dos.buffer(-3))), SAB) if c in (PAP, CR) else '')                         # sous le bras, une ombre fine
def assis17(t, c=PAP, lame=True):
    d, b, m = pose19(t); s = corps19(c, d, m, -9+3*S(.9*t)+7*b, None, (-122, -30), (-306, -24), (-40, -104))
    if lame and b > .02: s += g(f'rotate({d:.2f} 0 -40)', g('translate(0 306)', L11.couteau19(L11.main19(t)[0], rampe(42.80, 42.97, t), -d-6)))
    return s
def homme20(t, u, c=PAP):
    """Touché, il glisse le long du rocher et reste couché sur le dos, un genou plié."""
    if u <= 0: return assis17(t, c, False)
    T0 = L16.TIRS_[0]; re = amorti(t-T0-.40, 3, 9, 26) if t > T0+.40 else 0; d0, _, m0 = pose19(T0); V = lambda a, b, k: (mix(a[0], b[0], k), mix(a[1], b[1], k)); d = mix(d0, 87, u)-re; r = math.radians(d); ep = (206*S(r), -42-206*C(r))
    m = V(m0, (ep[0]-150, -20), u); m2 = V((-40, -104), (ep[0]+120, -24), u); return corps19(c, d, m, mix(-2, 74, u), None, V((-122, -30), (-128, -30), u), V((-306, -24), (-308, -24), u), m2)
for _m in list(sys.modules.values()):
    for _n, _a, _b in (('assis17', L11.assis17, assis17), ('homme20', L16.homme20, homme20)):
        if _m is not sys.modules[__name__] and getattr(_m, _n, None) is _a and _m not in (L11, L16): setattr(_m, _n, _b)
L11.assis17, L16.homme20, G_.autre = assis17, homme20, assis17


# ------------------------------------------------------------ deux hommes plus loin l'un de l'autre, et de nous
ECART, BASE = 190, .73                                        # Meursault part plus à gauche ; la caméra reste plus loin
L25._o -= ECART/.30; L25.Marcheur.X = [x-ECART/.30 for x in L25.Marcheur.X]
_z17 = G_.z17
def zb(t): return mix(1, BASE, douce(36.7, 38.75, t))
def z17(t): return zb(t)*_z17(t)
for _m in list(sys.modules.values()):
    if getattr(_m, 'z17', None) is _z17 and _m is not sys.modules[__name__]: _m.z17 = z17
L20._S1 = 1.20; L20._X1 = 540-1.20*590; L20._Y1 = 1120-1.20*900
def recule(s, t):
    """Le ciel couvre toujours l'image, et le soleil garde sa taille à l'écran."""
    z = zb(t)
    if z > .9999: return s
    s = s.replace('M-10 -10H1100V1400H-10Z', 'M-900 -900H2000V2300H-900Z').replace('M-60 420H1160V1500H-60Z', 'M-900 420H2000V2300H-900Z')
    return re.sub(r'<ellipse cx="470" cy="326" rx="([\d.]+)" ry="([\d.]+)"', lambda m: f'<ellipse cx="{540-70/z:.2f}" cy="{420-94/z:.2f}" rx="{float(m[1])/z:.2f}" ry="{float(m[2])/z:.2f}"', s)
_pl = plage
def plage(t, *a, **k): return recule(_pl(t, *a, **k), t)
G_.plage = plage
for _m in list(sys.modules.values()):
    if getattr(_m, 'plage', None) is _pl: _m.plage = plage
_1819 = L11.plan1819
L11.plan1819 = lambda t: recule(_1819(t), t)


def episode(t): return L29_episode(t)
L29_episode = L27.episode
dessin = episode


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, *A) if len(A) == 2 else rendre(episode, OUT, 0, 0, instants=A)
