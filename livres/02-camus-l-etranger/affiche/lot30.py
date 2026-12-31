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


def episode(t): return L29_episode(t)
L29_episode = L27.episode
dessin = episode


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, *A) if len(A) == 2 else rendre(episode, OUT, 0, 0, instants=A)
