"""Livre 2 · 19 → 22 : on ne voit plus Meursault tirer. L'éclat du couteau l'avale ; les balles trouent cette lumière ; elle prend tout, le corps aussi ;
elle se resserre en soleil et les trous deviennent les trois juges. 16 → 19 : Meursault marche d'un seul pas, sans jamais s'arrêter.
PYTHONPATH=outils python3 …/lot25.py [début fin | instants…]"""
from lot24 import *
import lot24 as L24, marche, lot2 as L2, lot16 as L16, lot11 as L11, large as G_, lot3 as L3
from affiche import _f
OUT = 'out/camus-lot25'
LUM = '#fffaec'                                              # un blanc un peu crème, comme le papier
AVALE, TOUT, SERRE = (43.46, 43.98), (46.60, 46.98), (46.94, 47.58)


# ------------------------------------------------------------ 16 à 19 : une seule marche, du même pas, jusqu'à ce que la lumière l'avale
_pas = marche.Marche(45.0, .66, 160, 17); _o = 663-_pas.bassin(43.5)
class Marcheur:
    X = [x+_o for x in _pas.X]
    def __getattr__(s, n): return getattr(_pas, n)
    def bassin(s, t): return _o+_pas.bassin(min(t, 44.2))
    def corps(s, t): return _pas.corps(min(t, 44.2))
L11.AV = G_.M1 = L2.M1 = Marcheur()


def moi_aveugle(t):
    """La main au front, et plus rien d'autre."""
    c = L11.AV.corps(t); b = rampe(43.08, 43.26, t); m = (mix(c[3][0], -62, b), mix(c[3][1], -668, b)); al = (c[0], c[1], c[2], m, mix(c[4], 6, b), -7*b)
    return (lambda v=None: homme(t=t, allure=al, vide=v)), '', (0, 0)
def sans_tir(f):
    a, b = L16.moi20, L16.TIRS_; L16.moi20, L16.TIRS_ = moi_aveugle, [b[0], 1e9]
    try: return f()
    finally: L16.moi20, L16.TIRS_ = a, b
def lumiere(t, V):
    """La lumière du couteau : un trait, qui s'ouvre, le recouvre, puis remplit l'image."""
    px, py = L11.sur_lame(min(t, G_.TIRS[0]), *L11.REFLET); X, Y = V(px, py); x1 = 268+.30*L11.AV.bassin(t); A = V(x1+10, 900-.30*664); an = math.degrees(math.atan2(A[1]-Y, A[0]-X)) % 360
    k, o = rampe(*AVALE, t), rampe(*TOUT, t); r = mix(30, 2600, rampe(43.44, 43.62, t)); w = 5.2
    h, b = mix(mix(an+w, 259, k), an+181, o), mix(mix(an-w, 121, k), an-181, o); return X, Y, p(poly([(X, Y)]+[(X+r*C(math.radians(a)), Y+r*S(math.radians(a))) for a in np.linspace(b, h, 40)]), LUM)
def mort(t, x, y, k):
    """L'homme sans nom, touché puis couché, et son couteau."""
    u = L16.tombe(t); return g(f'translate({x-4*k/.3:.2f} {y+7*k/.3:.2f}) scale({k:.4f})', L16.homme20(t, u, '#a8712a'))+g(f'translate({x:.2f} {y:.2f}) scale({k:.4f})', L16.homme20(t, u)+L16.couteau20(t, u))


def plan1921(t):
    n = sum(amorti(t-u, 1, 11, 44) for u in G_.TIRS); _, Z, V = L11.vue19(t); s0 = Z*G_.z17(t); r = rampe(*SERRE, t); X0, Y0 = V(L16.XA_, L16.YA_); k0 = .30*s0
    if r <= 0:
        s = fond(JA)+sans_tir(lambda: L16.scene(t, 0)).replace('"#ffffff"', f'"{LUM}"')
        for a, b in APRES: s = s.replace(a, a+b)              # les veines du rocher
        if t > 43.44: s += lumiere(t, V)[2]
    else: s = fond(NUIT)+el(540, 440, *(2*(zoom(1240, 388, r),)), teinte(LUM, JA, rampe(.45, 1, r)))
    q = rampe(46.80, SERRE[1], t); X, Y, z = mix(424, 540, q), mix(366, 440, q), zoom(560, 388, q)
    s += g(f'translate({X:.1f} {Y:.1f}) scale({z*(1+.03*n)/1000:.4f})', ''.join(trou(i, t) for i in range(5)).replace(JF, teinte(JF, JA, _f(47.1, 47.58, t))))
    if t > 43.44 and t < TOUT[1]:                              # lui reste devant la lumière : c'est de lui qu'elle vient
        if L16.tombe(t) > 0: m = mort(t, X0, Y0, k0); f = mix(500, 1190, rampe(*TOUT, t)); s += clip(f'M{f+90:.1f} 900H1400V1300H{f-60:.1f}Z', m) if t > TOUT[0] else m      # la lumière le recouvre, des pieds à la tête
        else:
            s += g(f'translate({X0:.2f} {Y0:.2f}) scale({k0:.4f})', L11.assis17(t)); px, py = L11.sur_lame(t, *L11.REFLET); a, b = V(px, py)
            s += g(f'translate({a:.1f} {b:.1f}) rotate({26*_f(42.96, 43.80, t):.1f}) scale({.20*s0*(1+.35*rampe(*AVALE, t)):.3f})', p('M0 -210Q12 -12 150 0Q12 12 0 210Q-12 12 -150 0Q-12 -12 0 -210Z', '#ffffff'))
    return g(f'translate({9*n:.1f} {-7*n:.1f})', s) if abs(n) > .01 and r <= 0 else s


_p22 = L3.plan22
def plan22(t):
    """Le procès, sans le mort : on n'en parle pas, on ne le voit pas."""
    L3.sol21 = lambda t: ''; s = _p22(t); v = rampe(48.85, 49.85, t)
    debout = g('translate(960 1130) scale(.27)', homme(t=t, vide=teinte('#f7ecd2', BN, v)))
    if t >= 48.30: assert debout in s or _f(47.60, 48.35, t) < .9; s = s.replace(debout, '')
    return s
L3.plan22 = plan22


def episode(t): return plan1921(t) if L16.A20 <= t < 47.60 else L24.episode(t)
dessin = episode


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, *A) if len(A) == 2 else rendre(episode, OUT, 0, 0, instants=A)
