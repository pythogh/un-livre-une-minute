"""Livre 2 · 1 et 2, le télégraphe en symétrie (plan1d.py), animé : la fenêtre s'éteint, la nouvelle court des deux côtés à la fois, le jour se lève derrière l'asile, il a le télégramme.
Tout reste sur l'axe x = 540 : la caméra recule tout droit, le soleil monte puis redescend au centre. Puis, comme avant, le télégramme (3) et le chemin (4).
PYTHONPATH=outils python3 …/lot29.py [début fin | instants…]"""
from lot28 import *
import lot28 as L28
import plan1d as PD
from plan1d import deux, asile, fen, poteau, fl, pt, ETO
OUT = 'out/camus-lot29'
L28.X1, L28.Y1_, L28.K1 = X1, Y1_, K1 = 540, 1010, .42
L18.TZ = (3.42, 4.72)                                        # l'approche du télégramme part plus tôt : elle est plus douce
KA, YA, HZ = .86, 672, 640
OFF, FILS, JOUR = (1.36, 1.46), (1.46, 2.72), (1.72, 2.52)
JAUNES = {JA, JO, JF, '#ffc94f'}


def base(t):
    """Tout droit vers l'arrière, de la fenêtre au paysage entier."""
    t = min(t, 4.7); q = douce(-.10, 3.75, t); Z = zoom(4.3, 1.0, q)*(1+.018*max(0, t-2.8)); return 540, mix(540, 680, q), max(Z, 1.0)
L28.base = base
def aube(b, a, k):
    """De la nuit au jour ; les jaunes passent par un orange chaud, jamais par un brun gris."""
    c = teinte(b, a, k); return teinte(c, '#d9821c', .75*math.sin(math.pi*k)) if a in JAUNES else c

@lru_cache(None)
def pays():
    s = p(f'M-400 {HZ+30}L-10 {HZ}C160 {HZ-46} 330 {HZ-30} 540 {HZ+6}C750 {HZ-30} 920 {HZ-46} 1090 {HZ}L1480 {HZ+30}V1800H-400Z', JO)+p(f'M-400 {HZ+80}L-10 {HZ+34}Q540 {HZ-22} 1090 {HZ+34}L1480 {HZ+80}V1800H-400Z', JA)+asile(KA, YA)
    return s+deux(''.join(L20.touffe(x, y, .6+(y-700)/520) for x, y in ((250, 1010), (330, 905), (180, 1200), (360, 1140), (60, 1290))))
P = [(540-455/z, HZ+560/z, 1/z) for z in (1., 1.55, 2.3)]
_T = [poteau(x, y, h, INK, CR)[1] for x, y, h in P]
T = [[(a-330, b-300) for a, b in _T[0]]]+_T+[[(540-66*KA, YA+(462+7*i-664)*KA) for i in range(4)]]
_L = np.array([pt(A[1], B[1], u) for A, B in list(zip(T, T[1:]))[::-1] for u in np.linspace(1, 0, 40)])
_D = np.r_[0, np.cumsum(np.hypot(*np.diff(_L, axis=0).T))]
def sur(d): return float(np.interp(d, _D, _L[:, 0])), float(np.interp(d, _D, _L[:, 1]))


def plan12(t, lui=True):
    k = rampe(*JOUR, t); lv = sort(1.90, 2.80, t); ds = douce(2.55, 4.15, t); s = fond(teinte(BN, BL, k)); q = ''
    if k < 1: q += deux(''.join(el(round(x), round(y), round(a*(1-k)*(.8+.2*S(3*t+i)), 2), round(a*(1-k)*(.8+.2*S(3*t+i)), 2), c) for i, (x, y, a, c) in enumerate(ETO)))
    if t > 1.90: q += el(540, round(mix(620, 236, lv)+150*ds, 2), 122, 122, JA)
    d = pays()
    if k < 1:
        for i, (a, b) in enumerate(L28.NUIB): d = d.replace(f'"{a}"', f'"@{i}"')
        for i, (a, b) in enumerate(L28.NUIB): d = d.replace(f'"@{i}"', f'"{aube(b, a, k)}"')
    q += d; al = 1-rampe(*OFF, t)
    if al > 0: q += g(f'translate(540 {YA}) scale({KA}) translate(-540 -664)', carre(524, 525, 32, 47, teinte('#234872', '#ffd873', al))+carre(529, 530, 22, 37, teinte('#0b1c36', JA, al))+tr('M540 530V567M529 547H551', teinte('#0b1c36', JF, al), 2.2))
    # les ombres viennent vers nous et s'allongent quand le soleil redescend
    oy = mix(.34, .78, ds)*lv; c, ci, cf = teinte('#04101f', INK, k), teinte('#8fb8ea', CR, k), teinte('#4f80bd', INK, k); m = ''
    if lv > 0:
        omb = teinte(teinte(aube('#122c52', JA, k), INK, .30), JF, rampe(.6, 1, k))       # toujours plus sombre que le sol
        m += ''.join(p(f'M{x-12*h:.1f} {y}L{x-(9+135*oy)*h:.1f} {y+480*oy*h:.1f}h{18*h:.1f}L{x+12*h:.1f} {y}Z', omb) for x, y, h in P)
    q += deux(m)+(g(f'translate({X1} {Y1_}) scale({K1})', ombre(lui1(t, True), 0., oy, INK)) if lv > 0 else ''); m = ''
    for x, y, h in P: m = poteau(x, y, h, c, ci)[0]+m
    for A, B in zip(T, T[1:]): m += ''.join(fl(a, b, cf, max(2, 5*(abs(b[0]-a[0])/300)**.5)) for a, b in zip(A, B))
    if FILS[0] < t < FILS[1]+.4:
        u = (t-FILS[0])/(FILS[1]-FILS[0]); f = lambda v: _D[-1]*(max(0, v)**2.0*.9+.1*max(0, v)); n = 26; V = np.linspace(u-.20, u, n)
        for v0, v1, e in zip(V, V[1:], np.linspace(.08, 1, n)):
            if v1 <= 0 or v0 >= 1: continue
            (a, b), (x, y) = sur(f(v0)), sur(f(min(1, v1))); m += tr(f'M{a:.1f} {b:.1f}L{x:.1f} {y:.1f}', JA, round(np.interp(f(v1)/_D[-1], (0, 1), (2.2, 9))*e, 2))
        if u < 1: a, b = sur(f(u)); R = np.interp(f(u)/_D[-1], (0, 1), (4.6, 18))*sort(0, .10, u); m += el(round(a, 1), round(b, 1), round(R*1.5, 2), round(R*1.5, 2), '#ffd873', op=.35)+el(round(a, 1), round(b, 1), round(R, 2), round(R, 2), JA)
    q += deux(m)
    if lui: q += g(f'translate({X1} {Y1_}) scale({K1})', lui1(t).replace('#1b2f52', teinte('#3f6ea8', '#1b2f52', k)))
    return s+g(L28.vue_(t), q)
L3.plan12 = plan12
def episode(t): return L27.episode(t)
dessin = episode


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, *A) if len(A) == 2 else rendre(episode, OUT, 0, 0, instants=A)
