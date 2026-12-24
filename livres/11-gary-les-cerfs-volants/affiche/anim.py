"""L'épisode entier : dessin(t), en secondes de la voix.
Un théâtre de papier : chaque planche est un empilement de couches (planches.py, COU('nom')). La caméra avance dedans, chaque couche à sa vitesse.
Règle des 31 raccords : quelque chose TRAVERSE la coupe sans s'éteindre (le soleil, un personnage, une forme), et le décor s'en va couche par couche pendant que le suivant arrive. Ni noir, ni cache, ni fondu d'image.

    python3 livres/11-gary-les-cerfs-volants/affiche/anim.py out/gary-anim [début fin]"""
import fnmatch, json, os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import planches as P
from planches import *
import commun
from lumiere import etoiles7
RAC = Path(__file__).resolve().parents[3]
_m = json.loads((RAC/'voix/11-gary-les-cerfs-volants.timings.json').read_text()); FIN = 79.15
DEB = [0.]+[next(w for w in m if w)[0] for m in _m['words'][1:]]+[FIN]                       # DEB[n-1] : début du plan n ; DEB[n] : coupe n → n+1
d_ = lambda n: DEB[n]-DEB[n-1]

# ------------------------------------------------------------ les couches et la caméra
FOC = {1: (540, 560), 2: (540, 560), 3: (540, 520), 4: (540, 500), 5: (540, 640), 6: (540, 500), 7: (540, 560), 8: (560, 470), 9: (560, 420), 10: (540, 430), 11: (520, 740), 12: (540, 480), 13: (540, 1010), 14: (540, 700), 15: (540, 640),
       16: (540, 850), 17: (540, 350), 18: (540, 780), 19: (540, 520), 20: (560, 480), 21: (540, 690), 22: (540, 560), 23: (540, 500), 24: (540, 500), 25: (540, 420), 26: (540, 560), 27: (540, 640), 28: (550, 640), 29: (540, 520), 30: (540, 372), 31: (540, 560), 32: (540, 420)}
PROF = {'ciel': 0, 'soleil': 0, 'fond': .45, 'mur': .45, 'nuages': .3, 'rive': .5, 'loin': .7, 'feuillage': .5, 'maisons': .5, 'clocher': .45, 'plaine': .4, 't0': .6, 'b0': .6, 't1': .85, 'b1': .85, 't2': 1.5, 'b2': 1.5, 't3': 2.3, 'b3': 2.3,
        'pres': 3., 'bas': 2.6, 'herbes': 1.6, 'herbe': 1.5, 'air': .3, 'poussiere': 1.3, 'envol': 1.6, 'l0': .6, 'l1': 1., 'l2': 1.8, 'l3': 3., 'foule_loin': .7, 'foule_pres': 2.2, 'collines': .7, 'coteau': 1., 'route': 1., 'rayons': .2, 'anneaux': 0, 'envol19': 0, 'arbre': 1.7, 'fauteuil': 2.2, 'miroirs': 1.,
        'table': 1.1, 'devant': 1.7, 'derriere': 1.2, 'passant': 1.8, 'gens': 1.4, 'foin': 2., 'roseaux': 2., 'berge': 1.6, 'nenuphars': 1.4, 'rides': .9, 'lames': .8, 'eau': .5, 'foule0': 1.2, 'foule1': 1.8, 'foule2': 2.6, 'halos': 0, 'rais': .5,
        'n72': .5, 'n55': .7, 'n41': .9, 'n30': 1.2, 'n21': 1.7, 'n15': 2.4, 'banc46': .9, 'banc36': 1.1, 'banc28': 1.4, 'banc22': 1.8, 'banc18': 2.3, 'chaise': 1.4, 'lui': 1.1, 'champs': 1., 'oiseau': 1.5, 'queue': 1.4}
VIT = .034                                                                                   # l'avancée de la caméra, la même partout
def prof(nom):
    b = nom.split('~')[0]
    for q in (b, b.rstrip('gd'), re.sub(r'\d+$', '', b)):
        if q in PROF: return PROF[q]
    return 1.
def zc(n, u, nom):
    if n == 2: u += DEB[1]
    return math.exp(VIT*prof(nom)*max(0, u+(.7 if n not in (1, 2, 3) else 0)))
def ou(n, u, x, y, nom='figs'):
    (a, b), z = FOC[n], zc(n, u, nom); return a+(x-a)*z, b+(y-b)*z
class Pile:
    """Les couches d'un plan à l'instant u, que l'on peut pousser, retirer, remplacer."""
    def __init__(s, n, u, brut=None):
        s.n, s.u = n, u; commun.TEMPS.update(u=u if abs(u) > 1e-6 else 1e-6, d=d_(n), part='tout', t=DEB[n-1]+u)
        q = brut() if callable(brut) else brut if brut is not None else getattr(P, f'p{n:02}')()
        s.L = [[a, b, '', 1.] for a, b in couches(q)]
        for c in s.L:
            z = zc(n, u, c[0]); x, y = FOC[n]
            if z != 1: c[2] = f'translate({x*(1-z):.3f} {y*(1-z):.3f}) scale({z:.5f})'
    def _q(s, noms): return [c for c in s.L if any(fnmatch.fnmatch(c[0], a) for a in noms.split())]
    def va(s, noms, dx=0, dy=0, k=1., c=(540, 560), op=1., r=0):
        """Pousse des couches : décalage, échelle autour de c, rotation, opacité (pour l'air et le ciel seulement)."""
        T = f'translate({c[0]+dx:.2f} {c[1]+dy:.2f}) rotate({r:.2f}) scale({k:.5f}) translate({-c[0]:.2f} {-c[1]:.2f}) '
        for q in s._q(noms): q[2] = T+q[2]; q[3] *= op
        return s
    def pousse(s, noms, v, y0):
        """Des couches qui poussent du sol (v : 0 à 1), pied en y0 dans le dessin."""
        for q in s._q(noms): q[1] = P.pousse(q[1], v, y0)
        return s
    def par(s, noms, f):
        """Change le dessin d'une couche, avant la caméra."""
        for q in s._q(noms): q[1] = f(q[1])
        return s
    def ote(s, noms): M_ = [id(c) for c in s._q(noms)]; s.L = [c for c in s.L if id(c) not in M_]; return s
    def svg(s, noms='*', sauf=''):
        X = [id(c) for c in s._q(sauf)] if sauf else []; return ''.join(('' if c[3] <= .002 else commun.g(c[2] or 'scale(1)', c[1], round(min(1, c[3]), 3))) for c in s._q(noms) if id(c) not in X)
def trou(forme, s):
    P_ = [tuple(q[:2]) for q in forme]; a = sum(x0*y1-x1*y0 for (x0, y0), (x1, y1) in zip(P_, P_[1:]+P_[:1]))
    return clip('M-4000 -4000H5000V5400H-4000Z'+poly(P_[::-1] if a > 0 else P_), s)
def autour(P_, k, c, dx=0, dy=0): return [(c[0]+dx+(q[0]-c[0])*k, c[1]+dy+(q[1]-c[1])*k) for q in P_]

# ------------------------------------------------------------ les formes de la lumière
def disque(x, y, r): return [(x+r*math.sin(a*math.pi/60), y-r*math.cos(a*math.pi/60)) for a in range(120)]
def ovale(x, y, r): return [(x+r*math.sin(a*math.pi/60), y-1.26*r*math.cos(a*math.pi/60)) for a in range(120)]
def arc(x0, x1, y0, y1, h=110, pointe=0):
    xm = (x0+x1)/2; H_ = [(x0+(xm-x0)*(1-math.cos(q*math.pi/40)), y0+h*(1-math.sin(q*math.pi/40))) for q in range(21)]; return H_+[(2*xm-x, y) for x, y in H_[-2::-1]]+[(x1, y1), (x0, y1)]
_q20 = lambda u, v: (mix(230, 930, u)+90*(v-.5)+8*math.sin(v*5), mix(120, 850, v)-90*(u-.5)-40*math.sin(math.pi*u)*(1-v))
MUR = [_q20(u, 0) for u in (0, .2, .4, .6, .8, 1)]+[_q20(1, 1), _q20(.5, 1), _q20(0, 1)]
BARN = [(326, 900), (326, 470), (540, 268), (754, 470), (754, 900)]
def mur22(): c = Cam(540, 560, 860, 1.75); a, b = c(-1.22, 0, 4.5), c(1.22, 4.3, 4.5); return [(a[0], b[1]), (b[0], b[1]), (b[0], a[1]), (a[0], a[1])]
def rayons(F_, n=180):
    """Le contour vu de son centre, un point par angle : deux formes se mélangent sans se tordre."""
    Q = np.asarray([q[:2] for q in F_], float); x, y = Q.T; X, Y = np.roll(x, -1), np.roll(y, -1); w = x*Y-X*y; A2 = w.sum()*3; c = np.array([((x+X)*w).sum()/A2, ((y+Y)*w).sum()/A2]); r = []
    for i in range(n):
        a = 2*math.pi*i/n; ux, uy = math.sin(a), -math.cos(a); ax, ay = x-c[0], y-c[1]; ex, ey = X-x, Y-y; de = ux*ey-uy*ex
        with np.errstate(all='ignore'): l = (ax*ey-ay*ex)/de; m = (ax*uy-ay*ux)/de
        ok = (np.abs(de) > 1e-9) & (l > 0) & (m >= -1e-6) & (m <= 1+1e-6); r.append(l[ok].max() if ok.any() else r[-1])
    return c, np.array(r)
def melange(F1, F2, k):
    if k <= 0: return [q[:2] for q in F1]
    if k >= 1: return [q[:2] for q in F2]
    (c1, r1), (c2, r2) = rayons(F1), rayons(F2); c, r = mix(c1, c2, k), mix(r1, r2, k); return [(c[0]+q*math.sin(2*math.pi*i/len(r)), c[1]-q*math.cos(2*math.pi*i/len(r))) for i, q in enumerate(r)]
SOL = {4: (540, 206, 96, I), 5: (540, 640, 196, I), 6: (540, 500, 128, I), 7: (540, 560, 170, I), 8: (790, 100, 84, I), 9: (560, 420, 210, VP), 10: (540, 430, 150, I), 11: (760, 300, 104, I), 13: (540, 1010, 118, I), 16: (540, 850, 236, I), 17: (540, 350, 196, I), 21: (540, 690, 150, I), 23: (540, 500, 128, I), 32: (540, 380, 230, I)}
def soleil(a, b, k):
    """Le même soleil, qui passe d'une place à l'autre sans jamais quitter l'image."""
    A_, B_ = SOL[a] if isinstance(a, int) else a, SOL[b] if isinstance(b, int) else b; k = float(k); x = mix(A_[0], B_[0], k); y = mix(A_[1], B_[1], k); return el(x, y, *[mix(A_[2], B_[2], k)]*2, teinte(A_[3], B_[3], k))

# ------------------------------------------------------------ outils de passage
def e_(t, a, b): return douce(a, b, t)                                                       # départ et arrivée doux
def part(t, a, b): f = max(0., min(1., (t-a)/(b-a))); return f**2.2/(f**2.2+(1-f)**1.2) if 0 < f < 1 else f   # s'en va : lent, puis vite
def vient(t, a, b): return 1-part(a+b-t, a, b)                                               # arrive : vite, puis se pose
def fig(f, a, b, k): x, y, s = (mix(u, v, k) for u, v in zip(a, b)); return au(x, y, s, f)
def pas(k, n=4, h=5): return -h*abs(math.sin(math.pi*n*k)) if 0 < k < 1 else 0               # on marche : le corps monte et descend
def perso(n, u, x, y, k, nom='figs'): X, Y = ou(n, u, x, y, nom); return X, Y, k*zc(n, u, nom)
BOIS_G, BOIS_D = 't0g t1g t2g t3g b0g b1g b2g b3g', 't0d t1d t2d t3d b0d b1d b2d b3d'
def cloche(k): return math.sin(math.pi*max(0, min(1, k)))**.6                                   # la force du pas, du départ à l'arrêt
def va_(f, k, H=138, ph=0.): return marche(f, cloche(k), H, ph=ph)                            # la silhouette marche pendant que k avance
SOLS = {'t0': 838, 't1': 898, 't2': 998, 't3': 1158, 'b0': 960, 'b1': 1020, 'b2': 1120, 'b3': 1280}
def foret_pousse(b, i, deb=-.55, d=.95, pas_=.07):
    """Les arbres sortent de terre, les plus lointains d'abord ; puis le feuillage s'ouvre."""
    for q in range(4): b.pousse(f't{q}*', i(deb+pas_*q, deb+d+pas_*q), SOLS[f't{q}']).pousse(f'b{q}*', i(deb+pas_*q, deb+.6+pas_*q), SOLS[f'b{q}'])
    return b
def porte_(s, x, q):
    """Un battant sur ses gonds en x : q = 0 fermé, 1 grand ouvert."""
    return g(f'translate({x:.2f} 0) scale({max(.02, math.cos(q*math.pi/2)):.4f} 1) translate({-x:.2f} 0)', s)
def battants2(s, x0, x1, q, xm=None):
    xm = (x0+x1)/2 if xm is None else xm
    return porte_(clip(f'M-3000 -3000H{xm:.1f}V5000H-3000Z', s), x0, q)+porte_(clip(f'M{xm:.1f} -3000H4000V5000H{xm:.1f}Z', s), x1, q) if q < .995 else ''
def tronc_cotes(p_, k, D_=(560, 640, 800, 1000)):
    """Les arbres glissent sur les côtés (k = 1 : sortis), les plus proches d'abord."""
    for i, q in enumerate(D_): v = min(1, k*(1+.22*i)); p_.va(f't{i}g b{i}g', dx=-q*v).va(f't{i}d b{i}d', dx=q*v)
    return p_
def battants(p_, noms, x, dx, k=1., c=(540, 560)):
    """Une croisée ou un voilage qui s'ouvre : la moitié gauche part à gauche, la droite à droite (dx = 0 : fermé)."""
    q = p_.svg(noms); T_ = f'translate({c[0]*(1-k):.2f} {c[1]*(1-k):.2f}) scale({k:.5f})'
    if dx < .05 and k == 1: return q
    return g(f'translate({-dx:.2f} 0)', g(T_, clip(f'M-3000 -3000H{x}V5000H-3000Z', q)))+g(f'translate({dx:.2f} 0)', g(T_, clip(f'M{x} -3000H4000V5000H{x}Z', q)))
def lila_g(vent=.0, lum=I): return lila_n(lum, vent, corps=DN)
def lila_blanche(p_=1): return lila_r(I, IO, DN, I, p_)

# ------------------------------------------------------------ les 31 raccords. c : la coupe ; [c-a, c+b] : la durée du passage
TR = {}
def raccord(n, a, b):
    def d(f): TR[n] = (a, b, f); return f
    return d
def salle(t): commun.TEMPS.update(u=max(1e-6, t), d=5, t=t); return salon(rampe(1.45, 3.3, t))
def place_miroir(t):
    """La place, telle qu'on la voit dans le miroir : exactement celle du plan 4."""
    return Pile(4, max(-.7, t-DEB[3])).svg()

@raccord(2, .80, .75)                                                                        # on s'approche d'un des miroirs du mur : son ovale grandit, la place glisse dedans, il est devant nous
def r2(t, c, A_, B_):
    f = (t-c+.80)/1.55; k = f*f*(3-2*f); a = Pile(2, t-DEB[1], salle(t)); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y)); C3 = Cam(540, 520, 900, 1.45)
    ov = lambda r: [ou(2, t-DEB[1], *C3(-1.99, 1.72+.62*r*math.sin(q*math.pi/60), 3.2-.62*r*3.2**.25*math.cos(q*math.pi/60)), 'miroirs') for q in range(120)]
    x0, y0 = np.mean(ov(1.), 0); ry0 = (max(q[1] for q in ov(.96))-min(q[1] for q in ov(.96)))/2; S_ = math.exp(math.log(423/ry0)*k); X, Y = mix(x0, 540, k), mix(y0, 520, k)
    a.va('*', k=S_, c=(x0, y0), dx=X-x0, dy=Y-y0); e = e_(t, c-.35, c+.72); E = 1+.014*max(0, t-c)
    bord = lambda r, R_: melange(autour(ov(r), S_, (x0, y0), X-x0, Y-y0), ovale(540, 520, R_), e); lum = bord(.96, 336*E); d = poly3(lum); xs, ys = [q[0] for q in lum], [q[1] for q in lum]; mx, my = (min(xs)+max(xs))/2, (min(ys)+max(ys))/2; kx, ky = (max(xs)-min(xs))/672/E, (max(ys)-min(ys))/847/E
    commun.TEMPS.update(u=max(1e-6, t-c), d=d_(3)); L_ = couches(P.miroir('')); mur = L_[0][1]; reflet = g(f'translate({mx-540*kx:.2f} {my-520*ky:.2f}) scale({kx:.4f} {ky:.4f})', g(f'translate({1000*(1-i(-.66, .30)):.1f} -110)', place_miroir(t)))
    return a.svg()+g('scale(1)', planches29(), e_(t, c-.05, c+.45))+g(f'translate({540*(1-E):.2f} {520*(1-E):.2f}) scale({E:.5f})', g(f'translate(0 {520*(1-i(-.05, .72)):.2f})', TABLE29()))+p(poly3(bord(1.18, 396*E)), teinte(A, AF, e))+p(poly3(bord(1.12, 380*E)), AC)+p(poly3(bord(1.04, 352*E)), '#5a2c14')+clip(d, reflet)
def planches29(): return fond(DN)+''.join(bloc(x, 0, 60, 1040, '#130d0a', a=1) for x in range(-20, 1100, 120))+P.halo(540, 520, 540, '#5f8a1c', 5, .05, 1.2)
def plan3(t, E=None, k=0.):
    commun.TEMPS.update(u=max(1e-6, t-DEB[2]), d=d_(3)); E = E or 1+.014*max(0, t-DEB[2]); return miroir(g(f'translate(0 {-110*(1-k):.2f})', place_miroir(t)), E)
@raccord(3, .75, .75)                                                                        # on entre dans le miroir ; la place y était déjà
def r3(t, c, A_, B_):
    f = (t-c+.75)/1.5; k = e_(t, c-.75, c+.75); E = (1+.014*(d_(3)-.75))*math.exp(1.25*(.35*f**2+.65*f**3)); s = plan3(t, E, k); return s
@raccord(4, .75, .85)                                                                        # le soleil descend vers elle, la place s'enfonce, les lilas poussent
def r4(t, c, A_, B_):
    a, b = Pile(4, t-DEB[3]).ote('soleil'), Pile(5, t-c).ote('soleil'); k = e_(t, c-.7, c+.75); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y))
    a.va('foule_pres', dy=1250*o(-.75, .1)).va('elle foule_loin sol rais', dy=1000*o(-.62, .3)).va('clocher', dy=1000*o(-.52, .4)).va('maisons', dy=1000*o(-.45, .45)).va('nuages', dx=-900*o(-.6, .5)).va('air', op=1-k)
    b.va('sol taches', dy=640*(1-i(-.1, .75))).va('fille elle', dy=640*(1-i(-.1, .75))).va('bas', dy=700*(1-i(.05, .85))).va('air envol', op=k)
    for q, x in enumerate((.0, -.08, -.18, -.28)): b.va(f'l{q}', k=1+7*(1-i(x, x+.85)), c=(540, 640))
    return a.svg('ciel')+b.va('ciel', op=k).svg('ciel')+soleil(4, 5, k)+a.svg('*', 'ciel')+b.svg('*', 'ciel')
S5 = ([(-20, 860), (260, 820), (540, 806), (820, 820), (1100, 860), (1100, 1400), (-20, 1400)], [(-20, 800), (260, 800), (540, 800), (820, 800), (1100, 800), (1100, 1400), (-20, 1400)])
C5 = ([(486, 812), (594, 812), (660, 960), (820, 1400), (260, 1400), (420, 960)], [(470, 800), (610, 800), (700, 1000), (930, 1400), (150, 1400), (380, 1000)])
def sol56(u5, u6, k):
    """Un seul sol pour les deux plans : la pelouse s'aplanit, le chemin s'élargit, les couleurs descendent d'un ton."""
    pt = lambda F: [tuple(mix(a, b, k) for a, b in zip(ou(5, u5, *x, 'sol'), ou(6, u6, *y, 'sol'))) for x, y in zip(*F)]; s5, s6 = pt(S5), pt(C5); V_ = lambda L, n: [(*q, 1) if i in n else q for i, q in enumerate(L)]
    return S(V_(s5, (4, 5, 6)), teinte(VS, VN, k))+S(V_(s6, (0, 1, 3, 4)), teinte('#7aa01c', '#4d7a18', k))
@raccord(5, .85, .95)                                                                        # elle ne bouge pas, le sol non plus : les lilas s'ouvrent, les arbres poussent autour d'elle, le garçon arrive à pied
def r5(t, c, A_, B_):
    a, b = Pile(5, t-DEB[4]).ote('soleil fille elle'), Pile(6, t-c).ote('soleil fille garcon'); k = e_(t, c-.75, c+.8); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y))
    for q, x in enumerate((-.30, -.45, -.6, -.75)): a.va(f'l{q}', k=1+4.2*o(x, x+1.15), c=(540, 640))
    ta = a.par('sol', lambda s: P.grossir(''.join(re.findall(r'<ellipse[^>]*/>', s)), 1-e_(t, c-.7, c+.15))).svg('sol'); a.va('bas', dy=600*o(-.75, .1)).va('envol air', op=1-k)
    foret_pousse(b, i, -.62, 1.05); b.par('feuillage', lambda s: P.eclore(s, e_(t, c-.35, c+.9))).par('taches', lambda s: P.grossir(s, e_(t, c-.45, c+.75))).pousse('tronc', i(-.1, .8), 905).va('pres', k=1+1.4*(1-i(-.1, .9)), c=(540, 500)).va('bas', dy=420*(1-i(-.1, .9))).va('air envol poussiere', op=k)
    p0, p1 = perso(5, t-DEB[4], 540, 900, 2.45, 'fille'), perso(6, t-c, 548, 862, 1.45); q0 = perso(6, t-c, 540, 1130, 2.6); m = e_(t, c-.35, c+.9)
    return a.svg('ciel')+b.va('ciel', op=k).svg('ciel')+soleil(5, 6, k)+sol56(t-DEB[4], t-c, k)+ta+b.svg('loin taches feuillage t* b?g b?d')+a.svg('air')+b.svg('air')+ombre(mix(p0[0], p1[0], k), mix(p0[1], p1[1], k), 17*(1-k)+1, 552, mix(1330, 930, k), mix(74, 6, k), VN, .8*(1-k))+fig(fillette_n(I, VX, vent=mix(6, 5, k)), p0, p1, k)+b.svg('tronc')\
        +ombre(q0[0], q0[1]+960*(1-m), 28*q0[2]/2.6, 552, 1400+960*(1-m), 70, VX, .8)+au(q0[0]+60*(1-m), q0[1]+960*(1-m), q0[2]*mix(1.75, 1, m), va_(enfant_n(VP, DN), .15+.85*m, 101))+b.svg('poussiere envol pres bas')+a.svg('l* bas envol')
@raccord(6, .95, .80)                                                                        # on avance jusqu'au tronc où elle l'attend ; il marche et la rejoint
def r6(t, c, A_, B_):
    f = max(0, min(1, (t-c+.95)/1.70)); k = f*f*(3-2*f); cy, r = mix(500, 560, k), mix(128, 170, k); u6, u7 = t-DEB[5], t-c
    a = Pile(6, u6, lambda: P.p06(cy, r)).ote('fille garcon figs tronc'); b = Pile(7, u7, lambda: P.p07(cy, r)).ote('fille garcon tronc soleil ciel feuillage t?g t?d b?g b?d sol taches air envol poussiere')
    for q in a.L:
        z6 = mix(zc(6, u6, q[0]), zc(7, u7, q[0]), k); q[2] = f'translate({540*(1-z6):.3f} {cy*(1-z6):.3f}) scale({z6:.5f})'
    a.va('pres bas', k=1+.9*k, c=(540, 560)); b.va('banc herbes', dy=560*(1-vient(t, c-.7, c+.7))).va('pres bas', k=1+.9*(1-k), c=(540, 560))
    F0, F1 = perso(6, u6, 548, 862, 1.45, 'fille'), perso(7, u7, 706, 1066, 4.3, 'fille'); G0, G1 = perso(6, u6, 540, 1130, 2.6, 'garcon'), perso(7, u7, 380, 1072, 4.5, 'garcon')
    S_ = math.exp(mix(math.log(F0[2]), math.log(F1[2]), k)); v = (S_-F0[2])/(F1[2]-F0[2]); X, Y = mix(F0[0], F1[0], v), mix(F0[1], F1[1], v); q = S_/4.3; w = 1-(1-k)**1.5; gx, gy, gk = mix(G0[0], G1[0], w), mix(G0[1], G1[1], k), mix(G0[2], G1[2], k)
    fille = au(X, Y, S_, fillette_n(I, VX, vent=5)); tronc_ = g(f'translate({X-706*q:.2f} {Y-1066*q:.2f}) scale({q:.5f})', P.tronc7()); garcon = au(gx, gy, gk, va_(enfant_n(VP, DN), k, 101))
    return a.svg('*', 'pres bas')+g('scale(1)', g(f'translate({X-706*q:.2f} {Y-1066*q:.2f}) scale({q:.5f})', D([(250, 990), (830, 990), (1010, 1400), (70, 1400)], VN, .55)), rampe(.1, .6, k))+ombre(gx, gy, 28*gk/2.6, 552, 1400, 70, VX, .8*(1-k))+fille+garcon+tronc_+(g('scale(1)', garcon, 1-e_(t, c+.05, c+.30)) if t < c+.30 else '')+b.svg('herbes')+a.svg('pres bas')+b.svg('pres bas')
VOL = [(-260, 1650, 7.5, 40), (250, 980, 6.2, 12), (450, 470, 4.3, 0)]
def cerf(b, x, y, k, r):
    """Le cerf-volant et sa queue, ensemble."""
    return b.va('oiseau queue', dx=x-450, dy=y-470, k=k/4.3, c=(450, 470), r=r)
@raccord(7, 1.05, 1.45)                                                                      # le cerf-volant monte devant nous, couvre tout de son papier ; quand il s'éloigne, on vole avec lui
def r7(t, c, A_, B_):
    a, b = Pile(7, t-DEB[6]), Pile(8, t-c).ote('fil'); u = t-c; e = e_(t, c-1.03, c-.02); s_ = e_(t, c+.04, c+1.42); i = lambda x, y: vient(t, c+x, c+y)
    if u < .04: K_, L_, E_, r = math.exp(mix(math.log(7.), math.log(31.), e)), (55, -28), (540, mix(2050, 690, e)), mix(-26, 0, e)
    else: K_, L_, E_, r = math.exp(mix(math.log(31.), math.log(4.3), s_)), (mix(55, 0, s_), mix(-28, 0, s_)), (mix(540, 450, s_), mix(690, 470, s_)), 0
    w = math.radians(-16+r); ox = E_[0]-K_*(L_[0]*math.cos(w)-L_[1]*math.sin(w)); oy = E_[1]-K_*(L_[0]*math.sin(w)+L_[1]*math.cos(w)); cerf(b, ox, oy, K_, r)
    if u < .02: a.va('pres bas herbes', dy=240*e).va('air envol poussiere', op=1-e); return a.svg()+b.svg('queue oiseau')
    b.va('champs maisons garcon', k=1+.55*(1-s_), c=(790, 420), dy=130*(1-s_)).va('nuages', dx=300*(1-s_)); X, Y = ox+20*K_/4.3, oy+170*K_/4.3; m = 1+.55*(1-s_); gx, gy = 790+(803-790)*m, 420+(948-420)*m+130*(1-s_)
    return b.svg('ciel soleil nuages champs maisons garcon')+tr(f'M{gx:.1f} {gy:.1f}Q{(gx+X)/2+60:.1f} {(gy+Y)/2+90:.1f} {X:.1f} {Y:.1f}', I, 4)+b.svg('queue oiseau')
@raccord(8, .75, .40)                                                                        # le vent l'arrache, le soleil tombe, les avions prennent le ciel
def r8(t, c, A_, B_):
    a, b = Pile(8, t-DEB[7]).ote('soleil fil'), Pile(9, t-c).ote('soleil'); k = e_(t, c-.7, c+.35); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y))
    v = o(-.75, .12); cerf(a, 450-520*v, 470-1500*v, 4.3*(1+.5*v), -70*v); a.va('champs maisons garcon', dy=1250*o(-.62, .3)).va('nuages', dx=-1100*o(-.7, .1))
    b.va('colline garcon herbe', dy=560*(1-i(-.35, .38))).va('nuages', dy=-1000*(1-i(-.45, .35))).va('rais', op=k)
    for q, x in zip(('av50*', 'av80*', 'av125*', 'av260'), (-.5, -.42, -.34, -.26)): b.va(q, dy=-1250*(1-i(x, x+.66)))
    return a.svg('ciel')+b.va('ciel', op=k).svg('ciel')+soleil(8, 9, k)+b.svg('rais nuages')+a.svg('nuages champs maisons garcon')+b.svg('colline garcon herbe')+a.svg('queue oiseau')+b.svg('av*')
@raccord(9, .42, .75)                                                                        # les avions passent au-dessus de nous ; derrière, la lune et les bouleaux
def r9(t, c, A_, B_):
    a, b = Pile(9, t-DEB[8]).ote('soleil'), Pile(10, t-c).ote('soleil'); k = e_(t, c-.4, c+.6); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y))
    for q, x in zip(('av260', 'av125*', 'av80*', 'av50*'), (-.42, -.38, -.33, -.28)): v = o(x, x+.72); a.va(q, dy=1500*v, k=1+2.2*v, c=(560, 420))
    a.va('nuages', dy=-1500*o(-.40, .28)).va('colline garcon herbe', dy=620*o(-.38, .35)).va('rais', op=1-k)
    tronc_cotes(b, 1-i(-.3, .7)); b.va('feuillage', k=1+7*(1-i(-.42, .7)), c=(540, 430)).va('sol taches loin fille figs', dy=640*(1-i(-.3, .6))).va('pres', k=1+1.2*(1-i(-.05, .75))).va('bas', dy=420*(1-i(-.05, .75))).va('air envol poussiere', op=k)
    return a.svg('ciel')+b.va('ciel', op=k).svg('ciel')+soleil(9, 10, k)+a.svg('rais')+b.svg('*', 'ciel pres bas')+a.svg('nuages colline garcon herbe')+b.svg('pres bas')+a.svg('av*')
MAN = lambda x, y: (540+1.02*x, 822+1.02*y)
MUR10, TOIT10, PIG10 = [(-150, 0), (-146, -90), (-138, -132), (140, -132), (148, -88), (152, 0)], [(-176, -118), (-140, -170), (-116, -214), (0, -222), (118, -212), (142, -168), (178, -116), (90, -126), (0, -130), (-90, -126)], [(-84, -140), (-40, -190), (0, -262), (40, -190), (84, -138), (0, -150)]
MUR11, TOIT11, CHE11 = [(300, 830), (306, 720), (330, 690), (700, 684), (744, 716), (748, 834)], [(246, 742), (300, 620), (372, 540), (520, 520), (668, 536), (744, 612), (806, 736), (640, 716), (520, 722), (400, 716)], [(620, 562), (622, 500), (636, 479), (656, 478), (670, 500), (674, 562)]
@raccord(10, .95, .95)                                                                       # on avance entre les bouleaux vers les fenêtres allumées ; quand on arrive, c'est la maison de Ludo
def r10(t, c, A_, B_):
    a, b = Pile(10, t-DEB[9]).ote('soleil loin figs'), Pile(11, t-c).ote('soleil maison'); f = (t-c+.95)/1.9; v = f*f*(3-2*f); k = e_(t, c-.6, c+.8); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y)); u0, u1 = t-DEB[9], t-c
    for q, z in enumerate((1.45, 1.75, 2.1, 2.6)): a.va(f't{q}* b{q}*', k=math.exp(z*min(1, f*1.12)**1.7), c=(540, 760))
    a.va('feuillage', k=math.exp(1.9*f**1.7), c=(540, 640)).va('sol taches', k=math.exp(1.1*v), c=(540, 806)).va('pres bas', k=1+3*o(-.95, -.2), c=(540, 700)).va('air envol poussiere', op=1-k)
    b.va('collines', dy=720*(1-i(-.55, .75))).va('herbes', dy=560*(1-i(-.25, .9))).pousse('arbre', i(-.2, .92), 1010).va('nuages', dx=-900*(1-i(-.6, .85))); mz = e_(t, c+.25, c+.9); vraie = Pile(11, u1).va('maison', op=mz).svg('maison')
    M_ = lambda F1, F2, n=0: [tuple(mix(p_, q_, k) for p_, q_ in zip(ou(10, u0, *MAN(*x), 'loin'), ou(11, u1, *y, 'maison')))+((1,) if j in (n if n else ()) else ()) for j, (x, y) in enumerate(zip(F1, F2))]
    maison_ = S(M_(MUR10, MUR11, (0, 2, 3, 5)), '#1d140e')+S(M_(PIG10, CHE11), '#0b0705')+S(M_(TOIT10, TOIT11), '#0b0705')
    F_ = lambda x, w, y0, h: [(x, y0+h), (x, y0+.42*h), (x+.06*w, y0+.12*h), (x+w/2, y0), (x+.94*w, y0+.12*h), (x+w, y0+.42*h), (x+w, y0+h)]; fen = ''
    for x, c_ in ((-116, 390), (-78, 390), (62, 590), (100, 590)): fen += p(poly(M_(F_(x, 18, -94, 50), F_(c_, 84 if c_ < 500 else 80, 738, 74))), BL, '#33200f', mix(1, 9, k))
    z = 1-e_(t, c-.7, c-.1); X, Y = ou(10, u0, 540, 822, 'loin'); porte = au(X, Y, 1.02*max(.001, z), p('M-20 0V-58Q-18 -80 0 -82Q18 -80 20 -58V0Z', BL)+p('M-12 -166Q0 -186 12 -166V-150H-12Z', BL)) if z > .01 else ''
    lum = ''.join(D([tuple(mix(p_, q_, k) for p_, q_ in zip(x, y)) for x, y in zip([(500, 822), (580, 822), (760, 1400), (320, 1400)], [(x0+6, 836), (x0+78, 836), (x1+110, 1190), (x1-90, 1190)])], BL, mix(.07, .2, k)) for x0, x1 in ((390, 378), (590, 675)))
    s_ = 1+1.9*v; w = f**1.6; L0 = perso(10, u0, 548, 1010, 1.9); lx, ly, lk = 540+(L0[0]-540)*s_-760*w, 790+(L0[1]-790)*s_, L0[2]*s_
    return a.svg('ciel')+b.va('ciel', op=k).svg('ciel')+soleil(10, 11, k)+b.svg('nuages')+a.svg('sol taches')+b.svg('collines')+g('scale(1)', lum, 1-mz)+maison_+fen+porte+vraie+a.svg('air')+b.svg('herbes arbre')+a.svg('feuillage t0* b0* t1* b1*')+(ombre(lx, ly, 18*lk/1.9, 552, ly+420, 60*s_, VX, .85*(1-v))+au(lx, ly, lk, va_(lila_n(VP, .3, corps=DN), f)) if lx > -260 else '')+a.svg('t2* b2* t3* b3* envol poussiere pres bas')
F11 = arc(390, 474, 738, 812, 30)
@raccord(11, .95, 1.0)                                                                       # on entre par sa fenêtre : les battants s'ouvrent, l'atelier était derrière, lui n'a pas bougé
def r11(t, c, A_, B_):
    u0, u1 = t-DEB[10], t-c; a, b = Pile(11, u0), Pile(12, u1).ote('lui'); f = (t-c+.95)/1.95; k = f*f*(3-2*f); o = lambda x, y: e_(t, c+x, c+y); w = [ou(11, u0, *q, 'maison') for q in F11]; x0, y0 = ou(11, u0, 432, 775, 'maison'); zf = zc(11, u0, 'maison')
    S_ = math.exp(math.log(27.)*k); r = (S_-1)/26; X, Y = mix(x0, 540, r**.75), mix(y0, 690, r**.75); a.va('*', k=S_, c=(x0, y0), dx=X-x0, dy=Y-y0)
    for q, z in (('soleil nuages ciel', .35), ('arbre', 1.3)): a.va(q, k=S_**(z-1), c=(X, Y))
    M0, M1 = (*ou(11, u0, 420, 830, 'maison'), .62*zf), perso(12, u1, 540, Cam(540, 640, 720, 1.5)(0, 0, 3.7)[1], 1.72, 'lui'); si = math.exp(mix(math.log(M0[2]/M1[2]), 0, o(-.8, .98))); ri = (si-M0[2]/M1[2])/(1-M0[2]/M1[2]); hx, hy = X+(M0[0]-x0)*S_, Y+(M0[1]-y0)*S_; q = rampe(0, .30, r); mx, my = mix(hx, mix(M0[0], M1[0], ri), q), mix(hy, mix(M0[1], M1[1], ri), q)
    d = poly3(autour(w, S_, (x0, y0), X-x0, Y-y0)); T_ = f'translate({mx-M1[0]*si:.2f} {my-M1[1]*si:.2f}) scale({si:.5f})'; voile = 1-o(-.62, .15); bx = lambda x: X+(ou(11, u0, x, 0, 'maison')[0]-x0)*S_; by = lambda y: Y+(ou(11, u0, 0, y, 'maison')[1]-y0)*S_
    croix = tr(f'M{bx(432):.1f} {by(700):.1f}V{by(830):.1f}M{bx(380):.1f} {by(776):.1f}H{bx(484):.1f}', '#33200f', 5*S_*zf)
    dedans = b.svg()+(D([(-3000, -3000), (4000, -3000), (4000, 4000), (-3000, 4000)], BL, voile) if voile > .003 else '')+ombre(M1[0], M1[1], 24, 540, 1330, 96, DN, .8*(1-voile))+au(M1[0], M1[1], M1[2], facteur_n(teinte(I, VP, 1-voile), DN))
    return a.svg()+clip(d, fond(BL)+g(T_, dedans)+battants2(croix, bx(390), bx(474), o(-.72, .02), bx(432)))+tr(d, '#33200f', 9*S_*zf)
@raccord(12, .75, .80)                                                                       # la caméra monte à travers le toit, d'un seul mouvement
def r12(t, c, A_, B_):
    a, b = Pile(12, t-DEB[11]), Pile(13, t-c); k = e_(t, c-.75, c+.8); D_ = 1450
    a.va('*', dy=D_*k).va('volants pantin', dy=170*k); b.va('*', dy=-D_*(1-k)).va('nuages', dy=500*(1-k)).va('ciel soleil plaine', dy=260*(1-k)); y = D_*k
    toit = D([(-20, y-96), (1100, y-96), (1100, y+14), (-20, y+14)], '#1d120c')+tr(f'M-20 {y-96}H1100', '#5a2c14', 7)+''.join(bloc(x, y-90, 26, 104, '#33190e', a=0) for x in range(40, 1080, 170))+herbe(y-100, y-92, VN, 60, 3, 60)
    return fond('#0b1f07')+b.svg()+clip(f'M-10 {y-96:.1f}H1090V4000H-10Z', a.svg())+toit
X13, O13 = (-90, 110, 320, 540, 760, 970, 1170), (1, 5, 6, 0, 3, 4, 2)                          # O13[étoile du 14] : son fil au 13
@raccord(13, .85, .92)                                                                       # on recule : au bout de ses sept fils, il y avait sept étoiles
def r13(t, c, A_, B_):
    u0, u1 = t-DEB[12], t-c; k = e_(t, c-.8, c+.85); a = Pile(13, u0).ote('lui fils'); p0, p1 = perso(13, u0, 540, 1074, 1.45, 'lui'), perso(14, u1, 556, 1112, .92, 'lui'); z = p1[2]/p0[2]; H0, H1 = ou(13, u0, 546, 958, 'fils'), ou(14, u1, 560, 1105, 'e'); main = tuple(mix(x, y, k) for x, y in zip(H0, H1)); i = lambda x, y: vient(t, c+x, c+y)
    def fil13(j, L_=1.75):
        """Le fil du 13, prolongé sur sa propre courbe jusqu'à l'étoile qui vole plus haut que l'image."""
        n = O13[j]; commun.TEMPS.update(u=max(1e-6, u0), t=t); P2 = ou(13, u0, X13[n]+onde(1.1, n, 26), -30, 'fils'); w_ = .05*(1 if X13[n] > 540 else -1)+onde(1.6, n*1.3, .018); d_l = math.dist(H0, P2); P1 = ((H0[0]+P2[0])/2+d_l*w_, (H0[1]+P2[1])/2+d_l*w_)
        return tuple(x_+(y_-x_)*L_ for x_, y_ in zip(H0, P1)), tuple((1-L_)**2*x_+2*L_*(1-L_)*y_+L_*L_*z_ for x_, y_, z_ in zip(H0, P1, P2))
    CT = {j: fil13(j)[0] for j in range(7)}
    def etat(j, x, y, ks, r):
        ex, ey = fil13(j)[1]; X, Y = ou(14, u1, x, y, 'e'); q = e_(t, c-.8+.035*(j % 4), c+.72+.035*(j % 4)); return mix(ex, X, q), mix(ey, Y, q), ks*zc(14, u1, 'e'), r+(1-q)*(30 if x > 540 else -30)
    b = Pile(14, 0, lambda: (commun.TEMPS.update(u=u1, t=t), etoiles7(None, etat, main, k, CT.get))[1]).ote('lui'); commun.TEMPS.update(u=u1, t=t)
    for q in b.L: q[2] = '' if q[0][0] == 'e' or q[0] == 'halos' else f'translate({FOC[14][0]*(1-zc(14, u1, q[0])):.3f} {FOC[14][1]*(1-zc(14, u1, q[0])):.3f}) scale({zc(14, u1, q[0]):.5f})'
    B13, B14 = [(-20, 1160), (200, 1115), (540, 1070), (880, 1115), (1100, 1160), (1100, 1400), (-20, 1400)], [(-20, 1170), (300, 1140), (560, 1104), (820, 1148), (1100, 1168), (1100, 1400), (-20, 1400)]
    but = [tuple(mix(x, y, k) for x, y in zip(ou(13, u0, *q, 'colline'), ou(14, u1, *w, 'butte')))+((1,) if n > 3 else ()) for n, (q, w) in enumerate(zip(B13, B14))]
    a.va('soleil', dy=420*e_(t, c-.8, c+.3)).va('plaine', dy=300*k).va('maisons', k=mix(1, .75, k), c=(540, 1080), dy=260*e_(t, c-.4, c+.6)).va('nuages', k=mix(1, .7, k), c=(540, 900), op=1-e_(t, c-.1, c+.75)).va('herbe', dy=300*k); b.pousse('colline', i(-.25, .85), 1160).va('halos nuages fond', op=k)
    return a.svg('ciel')+b.svg('fond')+a.svg('nuages')+b.svg('nuages halos')+a.svg('plaine soleil maisons')+b.svg('e?')+b.svg('colline')+S(but, teinte(DN, '#050403', k))+fig(facteur_n(teinte(VP, JT[1], k), teinte(DN, '#050403', k), mix(1.5, 2.2, k)), p0, p1, k)+a.svg('herbe')
FEN = [(330+i*37, 7+(i % 3)*3) for i in range(12)]
def grange(t, u, fermeture, lumiere_, dedans):
    """La grange vue de l'intérieur : les planches de la porte, une par une, sur ce qu'il y a derrière."""
    d = poly(BARN); s = clip(d, dedans+(g('scale(1)', bloc(300, 240, 480, 680, I, a=0), lumiere_) if lumiere_ > .003 else '')); X = [300]+[q for x, w in FEN for q in (x, x+w)]+[790]; pl = ''
    for j in range(13):
        q = max(0, min(1, fermeture*1.6-.05*((j*5) % 13))); q = q*q*(3-2*q); pl += D([(X[2*j]-.5, 230-760*(1-q)), (X[2*j+1]+.5, 230-760*(1-q)), (X[2*j+1]+.5, 920-760*(1-q)), (X[2*j]-.5, 920-760*(1-q))], '#1d110b')
    q = rampe(.55, 1, fermeture); pl += ''.join(D([(326-460*(1-q)*z, y), (754-460*(1-q)*z, y), (754-460*(1-q)*z, y+h), (326-460*(1-q)*z, y+h)], '#120b08') for y, h, z in ((640, 28, 1), (440, 22, -1)))
    return s+clip(d, pl)
def recul15(p15, S_, dedans, t, fermeture, lum):
    """Le cadre de la grange (S_ grand : tout contre nous), et ce qu'on voit par sa porte."""
    T_ = f'translate({540*(1-S_):.2f} {690*(1-S_):.2f}) scale({S_:.5f})'; return g(T_, trou(BARN, p15.svg('fond')))+tr(poly(autour(BARN, S_, (540, 690))), '#33200f', 12*S_)
@raccord(14, .70, .75)                                                                       # on recule dans la grange : les étoiles sont dehors, les planches se ferment devant elles
def r14(t, c, A_, B_):
    a, b = Pile(14, t-DEB[13]), Pile(15, t-c); k = e_(t, c-.7, c+.45); S_ = math.exp(math.log(5.2)*(1-k)); f = e_(t, c-.25, c+.55); l = e_(t, c-.2, c+.45); T_ = f'translate({540*(1-S_):.2f} {690*(1-S_):.2f}) scale({S_:.5f})'; z = mix(1, .62, k)/S_
    nuit = D([(-3000, -3000), (4000, -3000), (4000, 4000), (-3000, 4000)], '#070604')+a.va('*', k=z, c=(540, 690)).svg(); i = lambda x, y: vient(t, c+x, c+y); b.va('enfants', dy=560*(1-i(-.1, .7))).va('foin', dy=520*(1-i(-.2, .6))).va('rais air', op=e_(t, c+.2, c+.7))
    return fond('#070604')+g(T_, grange(t, 0, f, l, nuit))+recul15(b, S_, '', t, f, l)+b.svg('rais foin enfants air')
@raccord(15, .75, .74)                                                                       # la porte s'ouvre à deux battants, on sort : c'est le matin, et il est là
def r15(t, c, A_, B_):
    a, b = Pile(15, t-DEB[14]), Pile(16, t-c); f = (t-c+.75)/1.55; o = lambda x, y: part(t, c+x, c+y); q = e_(t, c-.72, c+.12); k = max(0, (f-.18)/.82)**2; S_ = math.exp(math.log(6.2)*k); T_ = f'translate({540*(1-S_):.2f} {690*(1-S_):.2f}) scale({S_:.5f})'; z = mix(.62, 1, f*f*(3-2*f)); lum = e_(t, c-.6, c)
    enf = a.va('enfants', k=1+2.2*k, c=(540, 900), dy=900*k).svg('enfants'); a.va('foin', dy=700*k, k=1+k).va('rais air', op=1-e_(t, c-.7, c-.2)); dehors = g(f'translate({540*(1-z):.2f} {860*(1-z):.2f}) scale({z:.5f})', D([(-900, 1300), (2000, 1300), (2000, 2600), (-900, 2600)], VS)+b.svg())
    sol_ = D([(326, 900), (754, 900), (mix(754, 1060, q), 1500), (mix(326, 20, q), 1500)], BL, .55*lum)
    return dehors+g(T_, clip(poly(BARN), battants2(a.svg('arche'), 326, 754, q)))+recul15(a, S_, '', t, 0, 0)+g(T_, sol_)+a.svg('rais foin')+enf+a.svg('air')
@raccord(16, .70, .95)                                                                       # la même colline : le soleil monte et devient la lune, l'oncle passe la crête, Ludo arrive
def r16(t, c, A_, B_):
    a, b = Pile(16, t-DEB[15]).ote('soleil figs'), Pile(17, t-c).ote('soleil lui lanterne lueur'); k = e_(t, c-.65, c+.85); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y))
    a.va('rayons air envol', op=1-e_(t, c-.6, c+.1)).va('nuages', dx=-1900*o(-.65, .75)).va('collines coteau', op=1-e_(t, c+.4, c+.8)).va('route', op=1-e_(t, c-.5, c+.35)); b.va('nuages', dx=1500*(1-i(-.6, .9))).va('air', op=k).pousse('arbres', i(-.3, .85), 1010).va('collines coteau herbe', op=e_(t, c-.55, c+.45))
    for j, x in enumerate((-.45, -.3, -.2, -.5)): b.va(f'p{j}', dy=-1300*(1-i(x, .9)))
    F0 = perso(16, t-DEB[15], 540, 1086, 1.6); q = e_(t, c-.65, c+.3); f_ = au(F0[0], F0[1]+230*q, F0[2]*mix(1, .8, q), va_(facteur_n(teinte(I, VP, q), DN), q)) if q < .99 else ''
    L1 = perso(17, t-c, 524, 1108, 1.55, 'lui'); w = e_(t, c-.35, c+.85); lx, ly, lk = L1[0], L1[1]+820*(1-w), L1[2]*mix(1.7, 1, w); LA = perso(17, t-c, 566, 1108, .55, 'lanterne'); l_ = au(LA[0]+(1-w)*30, ly, LA[2]*mix(1.7, 1, w), lanterne17())
    return a.svg('ciel')+b.va('ciel', op=k).svg('ciel')+a.svg('rayons nuages')+soleil(16, 17, k)+b.svg('nuages air p*')+b.svg('arbres')+a.svg('collines')+b.svg('collines')+f_+a.svg('coteau')+b.svg('coteau')+a.svg('route')+(b.svg('coteau') if 0 else '')+b_lueur(t, c, w)+a.svg('herbe')+b.svg('herbe')+l_+au(lx, ly, lk, va_(ludo_n(BL, DN), w, ph=1.))+a.svg('envol air')
def lanterne17(): return bloc(-14, -60, 28, 50, AC)+bloc(-9, -54, 18, 38, I)+tr('M-14 -60Q0 -96 14 -60', AC, 5)
def b_lueur(t, c, w): return Pile(17, t-c).va('lueur', op=rampe(.5, 1, w)).svg('lueur')
def arc18(): yb = Cam(540, 640, 780, 1.5)(0, 0, 4.6)[1]; return arc(262, 818, 226, yb, 244)
@raccord(17, .85, 1.0)                                                                       # la lune descend se poser derrière lui et devient l'âtre ; les pierres se posent autour ; le feu prend. Lui ne bouge pas.
def r17(t, c, A_, B_):
    a, b = Pile(17, t-DEB[16]).ote('lui soleil'), Pile(18, t-c).ote('lui'); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y)); k = e_(t, c-.8, c+.7); m = e_(t, c-.75, c+.15); yb = Cam(540, 640, 780, 1.5)(0, 0, 4.6)[1]; q = e_(t, c+.05, c+.92)
    L0, L1 = perso(17, t-DEB[16], 524, 1108, 1.55, 'lui'), perso(18, t-c, 540, 1110, 2.5, 'lui'); B2 = [ou(18, t-c, *w, 'feu') for w in arc18()]; s0 = SOL[17]; D0 = disque(mix(s0[0], 540, m), mix(s0[1], 640, m), mix(s0[2], 250, m)); F_ = melange(D0, B2, e_(t, c-.35, c+.35)); d = poly3(F_)
    a.va('p0 p1 p2 p3', dy=1150*o(-.85, .2)).va('nuages', dx=1100*o(-.8, .3)).va('air', op=1-m).va('arbres', dy=520*o(-.6, .35)).va('collines coteau herbe lanterne lueur', dy=560*o(-.5, .6)); g_mur = P.assembler(b.par('mur', lambda s: P.assembler(s, e_(t, c-.62, c+.62), 540, 660)).svg('mur'), 1, 0, 0)
    commun.TEMPS.update(u=max(1e-6, t-c), d=d_(18), t=t); feu = g(b._q('feu')[0][2] or 'scale(1)', P.feu18(yb, q)); ch = e_(t, c-.65, c-.05); br = e_(t, c-.1, c+.3); teinte_ = teinte(teinte(I, '#e08a3a', ch), '#3a160a', br); cadre = (e_(t, c-.30, c+.25)); f0 = g(f'translate(0 {130*(1-i(-.38, .5)):.1f})', g(b._q('fond')[0][2] or 'scale(1)', clip(f'M-60 {yb:.1f}H1140V1500H-60Z', b._q('fond')[0][1])))
    b.va('atre', dy=460*(1-i(-.35, .6))).va('manteau', dy=-330*(1-i(-.1, .8))).par('derriere devant', lambda s: P.eclore(s, e_(t, c-.15, c+.98))).va('derriere devant', k=1+.8*(1-i(-.1, .95)), c=(540, 900)).va('lueur', op=q).va('etincelles', op=q).va('air', op=q); haut = g(b._q('fond')[0][2] or 'scale(1)', b._q('fond')[0][1], e_(t, c+.35, c+.75))
    return a.svg('ciel nuages')+clip(f'M-10 -10H1090V{yb:.1f}H-10Z', haut)+g_mur+b.svg('lueur')+a.svg('air')+p(d, teinte_)+(clip(d, g('scale(1)', feu, e_(t, c+.12, c+.32))) if t > c+.12 else '')+(tr(d, '#120a07', 44*cadre)+tr(d, '#6b3813', 26*cadre)+tr(d, AC, 6*cadre) if cadre > .01 else '')+a.svg('p*')+a.svg('arbres')+f0+b.svg('atre manteau etincelles')+b.svg('derriere')+a.svg('collines coteau lueur herbe lanterne')\
        +ombre(mix(L0[0], L1[0], k), mix(L0[1], L1[1], k), 30, 540, 1400, 90, DN, .82*k)+au(mix(L0[0], L1[0], k), mix(L0[1], L1[1], k), mix(L0[2], L1[2], k), ludo_n(BL, DN))+b.svg('devant air')
def tete19(b):
    """La tête de dos : son liseré, puis le noir, dans la même caméra."""
    T_ = next(q[2] for q in b.L if q[0] == 'tete') or 'scale(1)'; return b.svg('tete')+commun.g(T_, p(TD, DN)+D([(-30, 1390), (1110, 1390), (1110, 5200), (-30, 5200)], DN)+oreilles(DN))
TD = re.search(r'd="([^"]+)"', tete_dos(N)).group(1)
@raccord(18, .95, .95)                                                                       # un seul mouvement vers sa nuque ; le feu tombe, et le sous-bois pousse dans sa tête
def r18(t, c, A_, B_):
    f = (t-c+.95)/1.45; f = max(0, min(1, f)); k = f*f*(3-2*f); a, b = Pile(18, t-DEB[17]).ote('lui'), Pile(19, t-c); L0 = perso(18, t-DEB[17], 540, 1110, 2.5, 'lui'); L1 = perso(19, t-c, P.X19, P.Y19, P.K19, 'tete'); K_ = math.exp(mix(math.log(L0[2]), math.log(L1[2]), k)); r = (K_-L0[2])/(L1[2]-L0[2]); X = mix(L0[0], L1[0], r); h0, h1 = L0[1]-128*L0[2], L1[1]-128*L1[2]; hy = mix(h0, h1, r**.6); Y = hy+128*K_
    z = K_/L0[2]; am = mix(2.2, P.A19, k); yb = Cam(540, 640, 780, 1.5)(0, 0, 4.6)[1]; feu = 1-e_(t, c-.75, c+.05); q = e_(t, c-.05, c+.95)
    commun.TEMPS.update(u=t-DEB[17], d=d_(18), t=t); ancien = b_feu(a, yb, feu); a.va('*', k=z**.72, c=(L0[0], h0), dx=X-L0[0], dy=hy-h0).va('derriere devant etincelles', k=z**.35, c=(X, hy)).va('derriere devant etincelles air lueur', op=1-e_(t, c-.45, c+.2)); commun.TEMPS.update(u=max(1e-6, t-c), d=d_(19), t=t)
    an = lueur19(b, X, hy, e_(t, c-.62, c-.05), e_(t, c-.80, c+.30)); k9 = L1[2]/P.K19
    return a.svg('*', 'devant air')+an+a.svg('devant air')+ombre(X, Y, 30*z, X, Y+290*z, 90*z, DN, .82)*(k < .8)+P.dos19(X, Y, K_, teinte(BL, V, k), am, mix(3.75, 6*k9, k))+(P.tete19(X, Y, K_, am, foret_en(X, hy, k9*(K_/L1[2])**.6, q)) if q > 0 else '')+b.va('envol air', op=q).svg('envol air')
def lueur19(q, X, hy, noir, v):
    """Le feu s'éteint, puis une lueur verte monte de derrière sa tête (v : 0 à 1)."""
    return (g('scale(1)', q.svg('fond'), noir) if noir > .003 else '')+(g(f'translate({X:.2f} {hy:.2f}) scale({v:.4f}) translate(-540 -480)', q.svg('anneaux')) if v > .01 else '')
def foret_en(X, hy, z, q): return g(f'translate({X-540*z:.2f} {hy-480*z:.2f}) scale({z:.5f})', P.foret19(q))
def b_feu(a, yb, q):
    """Le feu du 18, plus ou moins haut."""
    a.par('feu', lambda s: re.sub(r'(<g clip-path="[^"]*">)(.*)(</g>)(?=<path)', lambda m: m[1]+P.feu18(yb, q)+m[3], s, count=1, flags=re.S)); return a
@raccord(19, .80, .95)                                                                       # on recule : c'est toujours lui, assis à table, seul
def r19(t, c, A_, B_):
    a, b = Pile(19, t-DEB[18]), Pile(20, t-c); f = max(0, min(1, (t-c+.50)/1.40)); k = f*f*(3-2*f); i = lambda x, y: vient(t, c+x, c+y); L0, L1 = perso(19, t-DEB[18], P.X19, P.Y19, P.K19, 'tete'), perso(20, t-c, 330, 1500, 4.3, 'lui'); K_ = math.exp(mix(math.log(L0[2]), math.log(L1[2]), k)); r = (K_-L1[2])/(L0[2]-L1[2]); X = mix(L1[0], L0[0], r**.8); h0, h1 = L0[1]-128*L0[2], L1[1]-128*L1[2]; hy = mix(h1, h0, r**.8); Y = hy+128*K_; am = mix(P.A19, .8, k); q = 1-e_(t, c-.80, c+.05)
    zb = math.exp(math.log(2.6)*(1-k)); hb = (L1[0], h1); b.va('*', k=zb, c=hb, dx=X-hb[0], dy=hy-hb[1]).va('table chaise noir dossier', dy=1700*(1-i(-.10, .92))); ra = 1300*(1-e_(t, c-.55, c+.30)); commun.TEMPS.update(u=t-DEB[18], d=d_(19), t=t)
    an = lueur19(a, X, hy, 1-e_(t, c-.50, c+.20), 1-e_(t, c-.35, c+.55))
    return b.svg('fond vitres ombres air')+an+b.svg('noir table chaise')+P.dos19(X, Y, K_, teinte(V, BL, k), am, mix(6, 5.2, k))+(P.tete19(X, Y, K_, am, foret_en(X, hy, L0[2]/P.K19*(K_/L0[2])**.6, q)) if q > .002 else '')+b.svg('dossier')+a.va('envol air', op=q).svg('envol air')
@raccord(20, .75, .90)                                                                       # les deux ombres sortent du mur : ce sont eux, sur le pont
def r20(t, c, A_, B_):
    a, b = Pile(20, t-DEB[19]).ote('ombres'), Pile(21, t-c).ote('ludo lila figs soleil'); k = e_(t, c-.65, c+.7); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y)); u = t-DEB[19]
    S_ = math.exp(math.log(3.6)*o(-.6, .5)); C_ = (580, 480); T_ = f'translate({C_[0]*(1-S_):.2f} {C_[1]*(1-S_):.2f}) scale({S_:.5f})'; M2 = [ou(20, u, *q, 'fond') for q in MUR]
    a.va('table chaise noir lui dossier', dy=900*o(-.7, .25)).va('air', op=1-k)
    b.va('feuillage', k=1+2.2*(1-i(-.35, .75)), c=(540, 690)).va('tablier rambarde pont', dy=820*(1-i(-.45, .75))).va('eau lames rides nenuphars rive', dy=620*(1-i(-.4, .7))).va('berge*', dy=760*(1-i(-.2, .8))).va('roseaux', dy=700*(1-i(-.1, .85))).va('pres', k=1+1.3*(1-i(-.05, .85))).va('envol air', op=k)
    xl = P.x21(t-c); dy_ = P.dy21(P.LU21)+3; dl = P.dy21(xl)+3; w = K20(u); p1, p2 = perso(20, u, 438, 1046, 4.6, 'fond'), perso(20, u, 728, 1046, 4.4, 'fond'); q1, q2 = perso(21, t-c, P.LU21, dy_, 2.3), perso(21, t-c, xl, dl, 2.2); co, lu = teinte('#33170c', DN, k), teinte('#33170c', I, k)
    ds = 1-e_(t, c-.62, c-.3); d = poly(autour(M2, S_, C_)); f1 = au(mix(p1[0], q1[0], k), mix(p1[1], q1[1], k), mix(p1[2], q1[2], k), ludo_n(lu, co, 1.5*k), mix(5*w, 0, k)); f2 = au(mix(p2[0], q2[0], k), mix(p2[1], q2[1], k), mix(p2[2], q2[2], k), filet(lambda x: marche(vivre(lila_plein(x or co), 1.1), P.m21(t-c)), lu, 1.5*k), mix(-6*w, 0, k))
    duo = (clip(d, f1+f2) if k < .35 else f1+f2)
    return b.svg('ciel feuillage')+soleil((540, 690, 150, I), 21, 1)+b.svg('rive eau lames rides tablier berge*')+g(T_, g('scale(1)', clip(poly(M2), D(M2, '#3a1d10')+a.svg('vitres')), 1-e_(t, c-.5, c+.15)))+g(T_, trou(M2, a.svg('fond')))+duo+b.svg('rambarde roseaux nenuphars pres envol air')+a.svg('noir table chaise lui dossier')
def K20(u): return rampe(0, 1.6, u)
def assise22(): return filet(EL22, BL, 1.5)+g('translate(0 17) rotate(4 0 -112)', cheveux())
def EL22(q):
    c_ = q or DN; s = S([(-8, -34, 1), (-1.6, -34, 1), (-2, -14), (-2.4, 0, 1), (-7, 0, 1), (-7.4, -14)], c_)+S([(8, -34, 1), (1.6, -34, 1), (2, -14), (2.4, 0, 1), (7, 0, 1), (7.4, -14)], c_)+S([(-9, -4), (-2, -4), (-1.8, 2, 1), (-9.6, 2, 1)], c_)+S([(9, -4), (2, -4), (1.8, 2, 1), (9.6, 2, 1)], c_)
    s += S([(-9, -66), (9, -66), (17, -54), (18, -42), (14, -26, 1), (0, -24), (-14, -26, 1), (-18, -42), (-17, -54)], c_)+S([(0, -98), (6, -98.4), (11.6, -95), (12.4, -88), (9.6, -76), (9.6, -60, 1), (-9.6, -60, 1), (-9.6, -76), (-12.4, -88), (-11.6, -95), (-6, -98.4)], c_)
    for z in (-1, 1): s += S([(z*8, -96), (z*13, -93), (z*16, -80), (z*17, -66), (z*11, -52), (z*4, -46), (z*3, -51), (z*10, -60), (z*11.6, -72), (z*9, -86)], c_)
    return s+S([(-3, -94, 1), (-2.8, -104, 1), (2.8, -104, 1), (3, -94, 1)], c_)
SY22 = Cam(540, 560, 860, 1.75)(0, 0, 3.2-.16)[1]
@raccord(21, .95, .95)                                                                       # on s'approche d'elle ; les murs d'une chambre se referment, le soleil n'est plus qu'un pan de lumière, elle s'assoit
def r21(t, c, A_, B_):
    u0, u1 = t-DEB[20], t-c; a, b = Pile(21, u0).ote('soleil lila'), Pile(22, u1).ote('elle'); f = max(0, min(1, (t-c+.95)/1.25)); k = f*f*(3-2*f); xl = P.x21(u0); L0, L1 = perso(21, u0, xl, P.dy21(xl)+3, 2.2, 'lila'), perso(22, u1, 540, SY22, 2.5); S_ = math.exp(math.log(1.75)*k); X, Y = mix(L0[0], L1[0], k), mix(L0[1], L1[1], k); lk = mix(L0[2]*S_, L1[2]*1.18, e_(t, c-.2, c+.5)); i = lambda x, y: vient(t, c+x, c+y)
    a.va('tablier rambarde ludo pont figs', k=S_, c=(L0[0], L0[1]), dx=X-L0[0], dy=Y-L0[1])
    for q, z in (('feuillage', .5), ('rive', .4), ('eau rides lames', .45), ('berge* roseaux nenuphars', 1.2), ('pres', 1.6)): a.va(q, k=S_**z, c=(L0[0], L0[1]), dx=(X-L0[0])*z, dy=(Y-L0[1])*z)
    s0 = (540+(X-L0[0])*.35, 690+(Y-L0[1])*.35, 150*S_**.4); F_ = melange(disque(*s0), [ou(22, u1, *q, 'lumiere') for q in mur22()], e_(t, c-.6, c+.45)); d = poly3(F_); w = e_(t, c-.70, c+.16); T_ = [ou(22, u1, *q, 'lumiere') for q in mur22()]; xg, xd = T_[0][0], T_[1][0]
    b.va('lit', dy=760*(1-i(-.5, .45))).va('cadre', dx=-420*(1-i(-.1, .85))).va('air', op=k); murs = g(f'translate({-640*(1-w):.1f} 0)', clip(f'M-900 -100H{540:.1f}V1500H-900Z', b.svg('fond')))+g(f'translate({640*(1-w):.1f} 0)', clip(f'M{540:.1f} -100H1900V1500H{540:.1f}Z', b.svg('fond')))
    m = e_(t, c+.12, c+.62); deb = au(X, Y, lk, va_(lila_n(BL, .05, corps=DN), 0)) ; j = rampe(.42, .58, m); ass = au(L1[0], L1[1], L1[2], assise22())
    debout = g(f'translate({X:.2f} {Y:.2f}) scale(1 {mix(1, .80, m):.4f}) translate({-X:.2f} {-Y:.2f})', deb); av = e_(t, c-.02, c+.18)
    return a.svg('ciel feuillage')+p(d, teinte(I, BL, k))+a.svg('rive eau rides lames')+a.svg('tablier berge*')+a.svg('ludo')+a.svg('rambarde roseaux nenuphars pres envol air')+(trou(F_, murs) if av < 1 else murs)+p(d, teinte(I, BL, k), op=av)+(clip(d, b.va('lumiere', op=e_(t, c+.1, c+.6)).svg('lumiere')) if t > c+.1 else '')+(b.va('ombre ombre_sol', op=e_(t, c+.4, c+.93)).svg('ombre ombre_sol') if t > c+.4 else '')+b.svg('cadre lit')+(debout if j < 1 else '')+(g('scale(1)', ass, j) if j > 0 else '')+b.svg('air')
@raccord(22, .70, .80)                                                                       # elle reste encore : l'ombre se retire, les murs s'ouvrent, elle redevient la petite fille du sous-bois
def r22(t, c, A_, B_):
    a, b = Pile(22, t-DEB[21]).ote('elle'), Pile(23, t-c).ote('soleil fille homme figs'); k = e_(t, c-.6, c+.7); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y))
    a.va('ombre', dy=720*o(-.7, .1)).va('ombre_sol', dy=700*o(-.7, .1)).va('lit', dy=760*o(-.5, .35)).va('cadre', dy=-500*o(-.6, .2)).va('air', op=1-k).va('fond', op=1-e_(t, c-.3, c+.35), k=1+.5*o(-.4, .4))
    tronc_cotes(b, 1-i(-.35, .75)); b.va('feuillage', k=1+7*(1-i(-.5, .75)), c=(540, 500)).va('pres', k=1+1.4*(1-i(0, .8))).va('bas', dy=420*(1-i(0, .8))).va('air envol poussiere', op=k).va('sol taches', op=e_(t, c-.3, c+.3))
    F_ = melange([ou(22, t-DEB[21], *q, 'lumiere') for q in mur22()], disque(540, 500, 128), e_(t, c-.45, c+.55)); d = poly([tuple(q) for q in F_]); lp = a.va('lumiere', op=1-e_(t, c-.4, c)); p0, p1 = perso(22, t-DEB[21], 540, SY22, 2.5), perso(23, t-c, 548, 872, 1.7); x, y, s_ = mix(p0[0], p1[0], k), mix(p0[1], p1[1], k), mix(p0[2], p1[2]*1.0, k); m = e_(t, c-.35, c+.1); H1 = perso(23, t-c, 400, 1250, 3.6, 'figs'); q = i(-.2, .8)
    return b.svg('ciel')+a.svg('fond')+p(d, teinte(BL, I, k))+clip(d, a.svg('lumiere ombre'))+b.svg('sol taches feuillage air')+b.svg('t* b?g b?d')+a.svg('ombre_sol lit cadre')+ombre(x, y, 14, 552, mix(1400, 950, k), 26, VN, .8*k)+(g('scale(1)', au(x, y, s_, assise22()), 1-m) if m < 1 else '')+(g('scale(1)', au(x, y, s_*mix(1.32, 1, k), fillette_n(I, VX, vent=5)), m) if m > 0 else '')\
        +ombre(H1[0], H1[1], 52, 330, 1400, 80, DN, .8*q)+au(H1[0]-120*(1-q), H1[1]+950*(1-q), H1[2], va_(ludo_n(VP, DN), q))+b.svg('poussiere envol pres bas')
A24 = arc(318, 762, 170, 852, 250)
def yb24(): return Cam(540, 660, 720, 1.5)(0, 0, 3.6)
@raccord(23, .95, 1.05)                                                                      # elle marche jusqu'à lui et grandit en chemin ; on recule, le sous-bois rentre sous terre : c'était la vue de leur fenêtre
def r23(t, c, A_, B_):
    a, b = Pile(23, t-DEB[22]).ote('fille homme figs soleil'), Pile(24, t-c).ote('ludo lila figs'); f = (t-c+.95)/2.; k = f*f*(3-2*f); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y)); S_ = math.exp(math.log(3.8)*(1-k)); C_ = (540, 520); T_ = f'translate({C_[0]*(1-S_):.2f} {C_[1]*(1-S_):.2f}) scale({S_:.5f})'
    X, Y = yb24(); A2 = [ou(24, t-c, *q, 'vue') for q in A24]; F2 = autour(A2, S_, C_); d = poly3(F2)
    for q in range(4): a.pousse(f't{q}*', 1-e_(t, c-.35+.05*(3-q), c+.55+.05*(3-q)), SOLS[f't{q}']).pousse(f'b{q}*', 1-e_(t, c-.1, c+.6), SOLS[f'b{q}'])
    a.par('feuillage', lambda s: P.eclore(s, 1-e_(t, c-.6, c+.35))).par('taches', lambda s: P.grossir(s, 1-e_(t, c-.4, c+.4))).va('sol', dy=640*o(-.2, .85)).va('taches', dy=640*o(-.2, .85)).va('pres bas', k=1+2.2*o(-.95, .1), c=(540, 560)).va('air envol poussiere', op=1-e_(t, c-.6, c))
    m = e_(t, c-.2, c+.9); commun.TEMPS.update(u=max(1e-6, t-c), d=d_(24), t=t); v = P.vue24(); zv = b._q('vue')[0][2] or 'scale(1)'; sx, sy, sr = (mix(x, y, m) for x, y in zip((540, 500, 128), (*ou(24, t-c, 640, 380, 'vue'), 96*zc(24, t-c, 'vue'))))
    dehors = a.svg('ciel')+g(zv, g('scale(1)', v[0], m))+el(sx, sy, sr, sr, I)+g(zv, g(f'translate({-700*(1-i(-.3, .9)):.1f} 0)', v[2])+g(f'translate(0 {420*(1-i(-.15, .85)):.1f})', v[3])+g(f'translate({-520*(1-i(0, 1.)):.1f} {-300*(1-i(0, 1.)):.1f})', v[4]))+a.svg('sol taches feuillage t* b?g b?d air')
    H0, H1 = perso(23, t-DEB[22], 400, 1250, 3.6, 'homme'), perso(24, t-c, X-42, Y, 2.35); G0, G1 = perso(23, t-DEB[22], 548, 872, 1.7, 'fille'), perso(24, t-c, X+42, Y, 2.2); w = e_(t, c-.95, c+.80); gx, gy = mix(G0[0], G1[0], w), mix(G0[1], G1[1], w); g_ = rampe(.30, .62, w); h = mix(G0[2]*102, G1[2]*138, w)
    fille = (au(gx, gy, h/102, va_(fillette_n(I, VX, vent=5), w, 102)) if g_ < 1 else '')+(g('scale(1)', au(gx, gy, h/138, va_(lila_n(teinte(I, VP, w), .06, corps=teinte(VX, DN, w)), w)), g_) if g_ > 0 else '')
    if g_ > .5: fille = g('scale(1)', au(gx, gy, h/102, va_(fillette_n(I, VX, vent=5), w, 102)), 1-rampe(.5, 1, g_))*(g_ < 1)+au(gx, gy, h/138, va_(lila_n(teinte(I, VP, w), .06, corps=teinte(VX, DN, w)), w))
    b.va('rideaux', k=S_, c=C_).va('air', op=k); fx = [q[0] for q in F2]; cr = g(T_, b.svg('croisee')); qf = 1-e_(t, c+.10, c+.98); croisee = battants2(cr, min(fx), max(fx), qf) if qf < .99 else ''
    return clip(d, dehors)+g(T_, trou(A2, b.svg('fond')))+croisee+b.svg('rideaux air')+ombre(mix(H0[0], H1[0], k), mix(H0[1], H1[1], k), 40, 330, 1400, 90, DN, .8)+ombre(gx, gy, 28*w+8, 750, 1380, 90, DN, .8*w)+fig(va_(ludo_n(VP, DN), 0), H0, H1, k)+fille
A25 = arc(190, 890, 128, 1010, 122)
@raccord(24, 1.0, 1.0)                                                                       # la même fenêtre : elle s'ouvre, Lila sort dans la rue à pied, Ludo s'en va, le village s'installe derrière les voilages
def r24(t, c, A_, B_):
    u0, u1 = t-DEB[23], t-c; a, b = Pile(24, u0).ote('ludo lila figs'), Pile(25, u1, lambda: P.p25(0)); f = (t-c+1.)/2.; k = f*f*(3-2*f); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y)); m = e_(t, c-.8, c+.7)
    A2, B2 = [ou(24, u0, *q, 'vue') for q in A24], [ou(25, u1, *q, 'vue') for q in A25]; F_ = melange(A2, B2, k); d = poly3(F_); bb = lambda L: (min(q[0] for q in L), min(q[1] for q in L), max(q[0] for q in L), max(q[1] for q in L)); x0, y0, x1, y1 = bb(F_); xa, ya, xb, yb = bb(A2); sx, sy = (x1-x0)/(xb-xa), (y1-y0)/(yb-ya); TA = f'translate({x0-xa*sx:.2f} {y0-ya*sy:.2f}) scale({sx:.5f} {sy:.5f})'
    commun.TEMPS.update(u=u0, d=d_(24), t=t); v4 = P.vue24(); commun.TEMPS.update(u=u1, d=d_(25), t=t); v5 = P.vue25(0); z4, z5 = a._q('vue')[0][2] or 'scale(1)', b._q('vue')[0][2] or 'scale(1)'; W = lambda s, op=1: g(z5, g('scale(1)', s, op)); S4 = (*ou(24, u0, 640, 380, 'vue'), 96*zc(24, u0, 'vue')); S5_ = (*ou(25, u1, 540, 330, 'vue'), 78*zc(25, u1, 'vue')); sx_, sy_, sr = (mix(p_, q_, m) for p_, q_ in zip(S4, S5_))
    X, Y = yb24(); H0, G0 = perso(24, u0, X-42, Y, 2.35), perso(24, u0, X+42, Y, 2.2); gx1, gy1, gk1 = P.pos25(u1); G1 = perso(25, u1, gx1, gy1, gk1, 'vue'); w = e_(t, c-.95, c+.85); q = f**1.5; pav = i(-.75, .5)
    vue = g(z4, v4[0])+W(v5[0], m)+el(sx_, sy_, sr, sr, I)+g(z4, g(f'translate({-700*o(-.9, .3):.1f} 0)', v4[2]))+W(g(f'translate({700*(1-i(-.6, .8)):.1f} 0)', v5[2]))+W(P.pousse(v5[3], i(-.55, .75), 660))+g(z4, g(f'translate(0 {330*o(-.9, .15):.1f})', v4[3]))+W(g(f'translate(0 {470*(1-pav):.1f})', v5[4]))+g(z4, g(f'translate({560*o(-.95, .2):.1f} {-620*o(-.95, .2):.1f})', v4[4]))
    ch = au(mix(H0[0], -330, q), mix(H0[1], 1420, q), H0[2]*mix(1, 1.55, q), va_(ludo_n(VP, DN), f)) ; py = mix(G0[1], G1[1], w); el_ = ombre(mix(G0[0], G1[0], w), py, 13*mix(1.6, 1, w), 440, mix(1380, 980, w), 28, VX, .85*rampe(0, 46, abs(py-y1+2)))+au(mix(G0[0], G1[0], w), mix(G0[1], G1[1], w), math.exp(mix(math.log(G0[2]), math.log(G1[2]), w)), marche(lila_n(teinte(VP, I, w), mix(.06, .3, w), corps=DN), .9*rampe(0, .12, f)))
    fa = a._q('fond')[0]; b.va('fond', op=e_(t, c-.45, c+.45)); mur = g('scale(1)', g(TA, trou(A2, g(fa[2] or 'scale(1)', fa[1]))), 1)+g('scale(1)', trou(F_, b._q('fond')[0][1]), e_(t, c-.55, c+.4)); cr = battants2(g(TA, a.svg('croisee')), x0, x1, e_(t, c-.98, c-.25)); cr5 = battants2(g(f'translate({x0-190*(x1-x0)/700:.2f} {y0-128*(y1-y0)/882:.2f}) scale({(x1-x0)/700:.5f} {(y1-y0)/882:.5f})', b._q('cadre')[0][1]), x0, x1, 1-e_(t, c+.05, c+.9))
    for n, (g__, x, r_) in enumerate((('gens', -.25, -520), ('gens~2', .0, 0), ('gens~3', -.12, 520))): z = 1-i(x, x+.98); b.va(g__, dy=640*z, dx=r_*z, r=(-16, 0, 16)[n]*z, c=((250, 1300), (560, 1300), (862, 1300))[n])
    a.va('air', op=1-m).va('rideaux', dx=0); rid = battants2(g(TA, a.svg('rideaux')), -260*k, 1080+260*k, 0) if 0 else g(f'translate({-520*o(-.9, .4):.1f} 0)', clip('M-3000 -3000H540V5000H-3000Z', g(TA, a.svg('rideaux'))))+g(f'translate({520*o(-.9, .4):.1f} 0)', clip('M540 -3000H4000V5000H540Z', g(TA, a.svg('rideaux'))))
    dedans = mix(G0[1], G1[1], w) > y1-2                                     # ses pieds sont encore de notre côté de l'appui
    return clip(d, vue+('' if dedans else el_))+mur+cr+rid+(el_ if dedans else '')+clip(d, battants(b, 'voilage', 540, 480*(1-i(-.15, .95))))+cr5+a.svg('air')+ch+b.svg('gens*')
@raccord(25, .95, .95)                                                                       # on passe entre eux, on la suit dans la rue ; la lumière au bout, c'est un café
def r25(t, c, A_, B_):
    u0, u1 = t-DEB[24], t-c; a, b = Pile(25, u0, lambda: P.p25(0)), Pile(26, u1); f = (t-c+.95)/1.9; k = f*f*(3-2*f); Q = (540, 648); S_ = math.exp(2.2*k); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y))
    commun.TEMPS.update(u=u0, d=d_(25), t=t); v5 = P.vue25(0); z5 = a._q('vue')[0][2] or 'scale(1)'; F_ = autour([ou(25, u0, *q, 'vue') for q in A25], S_**.95, Q); d = poly3(F_); T_ = lambda z: f'translate({Q[0]*(1-S_**z):.2f} {Q[1]*(1-S_**z):.2f}) scale({S_**z:.5f})'
    a.va('voilage cadre fond', k=S_**.95, c=Q); fx = [q[0] for q in F_]; cad = trou(F_, a.svg('fond'))+clip(d, a.svg('voilage'))+battants2(a.svg('cadre'), min(fx), max(fx), e_(t, c-.95, c-.15), 540+(ou(25, u0, 540, 0, 'cadre')[0]-540)*S_**.95)
    for g__, x, z in (('gens', -700, 1.35), ('gens~2', 0, 1.5), ('gens~3', 700, 1.35)): a.va(g__, k=S_**(z*.5), c=(540, 1100), dx=x*o(-.95, .15), dy=900*o(-.95, .2))
    zb = math.exp(math.log(.045)*(1-k)); cx, cy = mix(540, 540, k), mix(652, 680, k); por = e_(t, c-.9, c-.45); TB = f'translate({cx-540*zb:.2f} {cy-680*zb:.2f}) scale({zb:.5f})'; b.va('passant', dx=520*(1-i(-.1, .93)), dy=120*(1-i(-.1, .93)))
    bat = D([(-560, 940), (-560, -40), (-700, -40), (-420, -620), (1500, -620), (1780, -40), (1640, -40), (1640, 940)], '#120b08')+D([(-700, -40), (-420, -620), (1500, -620), (1780, -40)], '#1d2a0e')+tr('M-700 -40L-420 -620H1500L1780 -40', V, 26)+D([(1100, -600), (1100, -860), (1300, -860), (1300, -600)], '#120b08'); trottoir = D([(-3000, 900), (4000, 900), (4000, 4200), (-3000, 4200)], '#0f1a08'); so = e_(t, c-.05, c+.75); mv = clip('M-10 -10H1090V929H-10Z', b.svg('fond salle croisee'))
    facade = g(TB, P.pousse(bat+mv, por, 929)+g('scale(1)', trottoir+b.svg('sol'), so)+(g('scale(1)', b.svg('fond', '')+b.svg('salle croisee sol air air~2'), e_(t, c+.6, c+.9)) if t > c+.6 else '')) if por > .01 else ''; halo_ = P.halo(cx, cy-120*zb, 900*zb+60, BL, 5, .09*por*(1-k))
    gx, gy, gk = P.pos25(u0); G0 = perso(25, u0, gx, gy, gk, 'vue'); w = e_(t, c-.95, c+.25); C0 = (cx+(546-540)*zb, cy+(1064-680)*zb, 3.0*zb); lx, ly, lk = mix(G0[0], C0[0], w), mix(G0[1], C0[1]-0*zb, w), math.exp(mix(math.log(G0[2]), math.log(max(.05, C0[2])), w)); dehors = w < .8
    elle_ = au(lx, ly, lk, marche(lila_n(I, .3*(1-w), corps=DN), .9)) if w < .97 else ''
    return fond('#0c1606')+clip(d, g(T_(.25), g(z5, v5[0]+v5[1]+v5[2]))+g(T_(.85), g(z5, v5[3]))+g(T_(1.), g(z5, v5[4]))+D([(-900, 1090+300*k), (2000, 1090+300*k), (2000, 5000), (-900, 5000)], '#12330b')*0+halo_+facade+g('scale(1)', elle_, 1-rampe(.72, .97, w)))+cad+b.svg('passant')+a.svg('gens*')
@raccord(26, .70, .85)                                                                       # on baisse les yeux : des pavés du café à ceux de la place
def r26(t, c, A_, B_):
    a, b = Pile(26, t-DEB[25]), Pile(27, t-c); k = e_(t, c-.7, c+.8); D_ = 1520; i = lambda x, y: vient(t, c+x, c+y); a.va('*', dy=-D_*k).va('passant', dy=-420*k); b.va('fond faisceau elle', dy=D_*(1-k))
    for j, w in enumerate((8, 36, 62, 88, 115, 141, 168, 192, -14)): q = 1-i(-.05+.03*j, .7+.02*j); b.va(f'o{j}', dx=900*q*math.cos(math.radians(w)), dy=1050*q*max(.25, math.sin(math.radians(w)))+D_*(1-k)*.4)
    y = D_*(1-k); nuit = ''.join(S([(-60, y-40-h), (200, y-70-h), (540, y-36-h), (880, y-74-h), (1140, y-40-h), (1140, y+130), (-60, y+130)], cc, op) for h, cc, op in ((66, '#0d280a', .45), (34, '#0d280a', .7), (4, '#0d280a', 1)))
    return b.svg('fond')+a.svg()+nuit+(b.svg('fond') if 0 else '')+clip(f'M-10 {y+60:.1f}H1090V2800H-10Z', b.svg('fond'))+b.svg('faisceau elle o*')
def drap28(F_, u, c1='#d5dca0', pli=.35):
    """Un drap de forme quelconque, avec ses plis."""
    X = [q[0] for q in F_]; Y = [q[1] for q in F_]; x0, x1, y0, y1 = min(X), max(X), min(Y), max(Y); w = x1-x0; R = random.Random(4); s = ''
    for n, op in ((7, .35), (8, pli-.35)):                                       # ses plis ; quelques-uns de plus quand il est tout près
        for j in range(n if op > .01 else 0): x = x0+w*(j+R.uniform(.25, .75))/n+.02*w*math.sin(1.8*u+j); s += D([(x, y0), (x+.03*w, (y0+y1)/2), (x-.02*w, y1), (x+.06*w, y1), (x+.08*w, (y0+y1)/2)], I if j % 2 and n == 7 else teinte(c1, DN, .22), op)
    d = poly([tuple(q) for q in F_]); return p(d, c1)+clip(d, halo((x0+x1)/2+.02*w, mix(y0, y1, .37), .66*w, I, 5, .22)+s)
def drap_vent(u, x, l, amp):
    """Un drap emporté par le vent : bords qui ondulent, grand comme l'image."""
    H_ = [(x+l*j/10, -90+amp*math.sin(j*.7-5*u)) for j in range(11)]; D_ = [(x+l+amp*1.5*math.sin(j*.9+6*u), -90+1540*j/8) for j in range(1, 8)]; B_ = [(x+l*(1-j/14), 1450+amp*math.sin(j*.8+6.5*u)) for j in range(15)]; G_ = [(x+amp*1.7*math.sin(j*.9-6*u), 1450-1540*j/8) for j in range(1, 8)]; return H_+D_+B_+G_
@raccord(27, .85, 1.15)                                                                      # un drap passe dans le vent, tout près de nous ; quand il retombe sur sa corde, six semaines ont passé
def r27(t, c, A_, B_):
    a, b = Pile(27, t-DEB[26]), Pile(28, t-c).ote('drap'); u = t-c; e = e_(t, c-.85, c-.10); s_ = e_(t, c-.10, c+1.08); i = lambda x, y: vient(t, c+x, c+y); X = mix(1330, -90, e); F0 = drap_vent(t, X, 1270, 26+54*(1-e))
    if u < -.1: F_ = F0
    else: F_ = melange(drap_vent(t, -90, 1270, 26), q28(u), s_)
    coul = teinte(I, '#d5dca0', e_(t, c-.2, c+.9)); linge = drap28(F_, t, coul, mix(.8, .35, s_))+tr(poly3([tuple(q[:2]) for q in F_]), teinte(IO, '#b9cc6a', s_), 3*(1-s_)+.01)
    if u < -.1:
        for q in range(9): a.va(f'o{q}', dx=40*e*math.cos(q))
        return a.svg()+(p(poly3([(q[0]-34, q[1]+18) for q in F_]), DN, op=.22))+linge
    b.va('nuages', dx=260*(1-s_)).va('draps', k=1+.8*(1-s_), c=(540, 330)).va('corde', dy=-300*(1-i(.05, 1.05))).va('pre', k=1+.4*(1-s_), c=(540, 900)).va('herbes ombre', dy=260*(1-i(.05, 1.1))); m = e_(t, c+.35, c+1.0)
    return b.svg('ciel nuages pre draps')+linge+(clip(poly3([tuple(q[:2]) for q in F_]), g('scale(1)', silh28(u), m)) if m > 0 else '')+b.svg('corde ombre herbes air')
def q28(u):
    """Le drap du plan 28, bas ondulant."""
    H_ = [(mix(300, 800, j/8), 300+16*math.sin(math.pi*j/8)) for j in range(9)]; B_ = [(mix(822, 284, j/20), 1010+26*math.sin(j*.75+4+3.1*u)+9*math.sin(j*1.7+5*u)) for j in range(21)]; return [ou(28, u, *q, 'drap') for q in H_+[(810+9*math.sin(2.3*u), 650)]+B_+[(294+9*math.sin(2.3*u+1), 650)]]
def silh28(u):
    x, y = ou(28, u, 552, 1096, 'drap'); return au(x, y, 4.6*zc(28, u, 'drap'), SIL28('#4d5f2c'), 1.3*math.sin(1.2*u))
def SIL28(k): return S([(0, -112), (7, -113), (14, -109), (15.6, -101), (11, -86), (10, -76), (17, -40), (24, 6, 1), (-24, 6, 1), (-17, -40), (-10, -76), (-11, -86), (-15.6, -101), (-14, -109), (-7, -113)], k)+S([(-3.8, -108, 1), (-3.4, -121, 1), (3.4, -121, 1), (3.8, -108, 1)], k)+S([(0, -139), (6.4, -136.6), (8.8, -129), (7.6, -120), (0, -114.6), (-7.6, -120), (-8.8, -129), (-6.4, -136.6)], k)+S([(-8.4, -128), (-10.6, -127), (-9.8, -121.4), (-7.8, -121)], k)+S([(8.4, -128), (10.6, -127), (9.8, -121.4), (7.8, -121)], k)+tr(DUV, k, 1.1)
_r = random.Random(5); DUV = ''.join(f'M{8.4*math.sin(a):.2f} {-129.4-8.6*math.cos(a):.2f}l{_r.uniform(.7, 1.5)*math.sin(a+_r.uniform(-.3, .3)):.2f} {-_r.uniform(.7, 1.5)*math.cos(a+_r.uniform(-.3, .3)):.2f}' for a in [mix(-1.75, 1.75, i/52) for i in range(53)])
def plan28(u): b = Pile(28, u).ote('drap'); return b.svg('ciel nuages pre draps')+drap28(q28(u), u)+clip(poly([tuple(q) for q in q28(u)]), silh28(u))+b.svg('corde ombre herbes air')
def plan29(t, E=None):
    commun.TEMPS.update(u=max(1e-6, t-DEB[28]), d=d_(29)); return P.p29(E or 1+.014*max(0, t-DEB[28]))
@raccord(28, .80, .85)                                                                       # le drap s'arrondit et devient le miroir ; son ombre devient son reflet
def r28(t, c, A_, B_):
    a = Pile(28, t-DEB[27]).ote('drap'); k = e_(t, c-.7, c+.6); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y)); F_ = melange(q28(t-DEB[27]), ovale(540, 520, 336), k); d = poly([tuple(q) for q in F_]); m = e_(t, c-.05, c+.6)
    a.va('draps', dy=-1200*o(-.7, .15)).va('corde', dy=-520*o(-.75, .0)).va('nuages', dx=-1000*o(-.7, .2)).va('pre', dy=640*o(-.5, .4)).va('herbes ombre', dy=600*o(-.65, .25)).va('air', op=1-k)
    commun.TEMPS.update(u=max(1e-6, t-c), d=d_(29), t=t); L_ = couches(P.p29(1+.014*max(0, t-c))); mur = L_[0][1]; dedans = L_[1][1]; q = i(-.35, .75)
    planches_ = ''.join(D([(x, -20+1420*(1-0)*0-1500*(1-vient(t, c-.6+.022*((j*7) % 19), c+.25+.022*((j*7) % 19)))), (x+60.6, -20-1500*(1-vient(t, c-.6+.022*((j*7) % 19), c+.25+.022*((j*7) % 19)))), (x+60.6, 1400-1500*(1-vient(t, c-.6+.022*((j*7) % 19), c+.25+.022*((j*7) % 19)))), (x, 1400-1500*(1-vient(t, c-.6+.022*((j*7) % 19), c+.25+.022*((j*7) % 19))))], ('#130d0a', DN)[j % 2]) for j, x in enumerate(range(-20, 1100, 60)))
    bord = tr(d, '#5a2c14', 88*k)+tr(d, AC, 60*k)+tr(d, '#5a2c14', 24*k); fin = e_(t, c+.62, c+.82)
    s0 = ou(28, t-DEB[27], 552, 1096, 'drap'); sx, sy = mix(s0[0], 540, k), mix(s0[1], 830, k); sil = au(sx, sy, mix(4.6*zc(28, t-DEB[27], 'drap'), 2.95, k), SIL28(teinte('#4d5f2c', '#0a1d08', k)), 1.3*math.sin(1.2*(t-DEB[27]))*(1-k))
    s = a.svg('ciel nuages pre draps')+planches_+a.svg('corde ombre herbes air')+g(f'translate(0 {640*(1-q):.2f})', TABLE29())+bord+drap28(F_, t, teinte('#d5dca0', VP, k))+clip(d, g('scale(1)', dedans, m)+g('scale(1)', sil, 1-e_(t, c+.1, c+.65)))
    return s if fin <= 0 else s+g('scale(1)', mur+dedans, fin)
def TABLE29():
    """La tablette du miroir : la même qu'aux plans 3 et 29, sans le mur ni le cadre."""
    m = miroir(''); L_ = couches(m)[0][1]; i = L_.index(TAB_); return L_[i:].rsplit('</g>', 1)[0]
TAB_ = D([(-20, 1040), (1100, 1040), (1100, 1080), (-20, 1080)], A)
def nef(b, k, sens=1.):
    """La nef : les piliers et les bancs viennent de derrière nous (k = 0 : encore dehors)."""
    for j, q in enumerate(('n72', 'n55 banc46', 'n41 banc36', 'n30 banc28', 'n21 banc22', 'n15 banc18')): v = max(0, min(1, k*1.5-.09*(5-j))); v = v*v*(3-2*v); b.va(q, k=1+sens*(3.2-.2*j)*(1-v), c=(540, 640))
    return b
@raccord(29, .80, .85)                                                                       # on entre dans le miroir avec elle ; ses pas la mènent à l'église, il la rejoint
def r29(t, c, A_, B_):
    k = e_(t, c-.8, c+.6); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y)); u = t-DEB[28]; E = (1+.014*u)*math.exp(1.35*o(-.8, .35)); b = nef(Pile(30, t-c).ote('eux ludo lila'), vient(t, c-.45, c+.75))
    commun.TEMPS.update(u=u, d=d_(29)); L_ = couches(P.p29(E)); G_ = 2*(1+.014*u)-1; ax, ay, ak = 540-791*G_, 520-915*G_, 1.465*G_; zq = 5.6; y56 = 520+900*1.45/zq+4; Lx, Ly, Lk = ax+ak*540, ay+ak*y56, ak*1.86*6.9/zq
    X, Y = Cam(540, 640, 620, 1.5)(0, 0, 3.55); f1, l1 = perso(30, t-c, X+27, Y, 1.62), perso(30, t-c, X-24, Y, 1.72); q = i(-.25, .75)
    commun.TEMPS.update(u=u, d=d_(29)); sa = Pile(2, 0, salon(1., 9.)); d = poly(ovale(540, 520, 336*E)); bay = [(ax+ak*x, ay+ak*y) for x, y in arc(407, 673, 366, 692)]; ros = [ou(30, t-c, *w, 'mur') for w in disque(540, 372, 172*1.12)]; F_ = melange(bay, ros, e_(t, c-.35, c+.5)); T_ = f'translate({ax:.2f} {ay:.2f}) scale({ak:.5f})'; m = e_(t, c-.45, c+.2)
    sol_ = b.va('sol rais air eclats', op=e_(t, c-.35, c+.3)).svg('mur' if 0 else 'sol')
    dedans = g(T_, sa.ote('elle').svg())+g('scale(1)', b.svg('mur'), m)+g('scale(1)', p(poly([tuple(w) for w in F_]), teinte(VP, I, k))+tr(poly([tuple(w) for w in F_]), AC, 8), 1-e_(t, c+.15, c+.6))+sol_+b.svg('n* banc* rais air')
    eux = ombre(mix(Lx, f1[0], k), mix(Ly, f1[1], k), 26, mix(560, 640, k), 1400, 80, DN, .72)+au(l1[0]-560*(1-q), l1[1]+60*(1-q), l1[2]*mix(1.4, 1, q), va_(ludo_n(VP, DN), q))+au(mix(Lx, f1[0], k), mix(Ly, f1[1], k), mix(Lk, f1[2], k), va_(lila_r(teinte('#ddd2b4', I, k), teinte('#8a7f5e', IO, k), DN, teinte(I, VP, k), mix(1, 0, k)), k))
    return clip(d, dedans+eux)+(g('scale(1)', trou(ovale(540, 520, 336*E), L_[0][1])) if E < 5 else '')
A31 = arc(250, 830, 120, 900, 310)
@raccord(30, .75, .75)                                                                       # eux ne bougent pas : la nef passe derrière nous, la rosace descend et devient la grande arche ouverte
def r30(t, c, A_, B_):
    a, b = Pile(30, t-DEB[29]).ote('eux ludo lila'), Pile(31, t-c).ote('ludo lila eux'); k = e_(t, c-.7, c+.6); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y)); u = t-DEB[29]
    nef(a, 1-o(-.7, .5)); a.va('rais air eclats', op=1-e_(t, c-.6, c)); X, Y = Cam(540, 640, 620, 1.5)(0, 0, 3.55); l0, f0 = perso(30, u, X-24, Y, 1.72), perso(30, u, X+27, Y, 1.62); l1, f1 = perso(31, t-c, 492, 918, 2.05), perso(31, t-c, 588, 916, 1.95)
    S_ = math.exp(math.log(3.)*(1-i(-.45, .7))); C_ = (540, 560); T_ = f'translate({C_[0]*(1-S_):.2f} {C_[1]*(1-S_):.2f}) scale({S_:.5f})'; A2 = [ou(31, t-c, *q, 'vue') for q in A31]; F_ = melange([ou(30, u, *q, 'mur') for q in disque(540, 372, 172)], autour(A2, max(1., S_**.5), C_), e_(t, c-.6, c+.55)); d = poly([tuple(q) for q in F_])
    jour = p(d, teinte(VP, I, k), op=e_(t, c-.6, c-.15))+clip(d, g('scale(1)', b.svg('vue'), e_(t, c-.25, c+.4)))+tr(d, AC, 14)
    return a.svg('mur')+a.svg('sol')+b.va('sol', op=e_(t, c-.35, c+.35)).svg('sol')+jour+g(T_, trou(A2, b.svg('fond')))+b.svg('sol')*0+(b.svg('sol') if t > c-.35 else '')+a.svg('n* banc* rais air')+b.va('air', op=k).svg('air')\
        +ombre(mix(l0[0], l1[0], k), mix(l0[1], l1[1], k), 26, 420, 1360, 88)+ombre(mix(f0[0], f1[0], k), mix(f0[1], f1[1], k), 26, 660, 1360, 88)+fig(ludo_n(VP, DN), l0, l1, k)+fig(lila_r(I, IO, DN, teinte(VP, I, k), 0), f0, f1, k)
@raccord(31, .75, .90)                                                                       # on sort avec eux : l'arche passe derrière nous, ils montent sur la colline, le village se lève devant
def r31(t, c, A_, B_):
    a, b = Pile(31, t-DEB[30]).ote('ludo lila eux'), Pile(32, t-c).ote('ludo lila eux'); k = e_(t, c-.7, c+.75); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y)); u = t-DEB[30]
    S_ = math.exp(math.log(3.4)*o(-.7, .45)); C_ = (540, 600); T_ = f'translate({C_[0]*(1-S_):.2f} {C_[1]*(1-S_):.2f}) scale({S_:.5f})'; A2 = [ou(31, u, *q, 'vue') for q in A31]; l0, f0 = perso(31, u, 492, 918, 2.05), perso(31, u, 588, 916, 1.95); l1, f1 = perso(32, t-c, 520, 864, 1.), perso(32, t-c, 562, 864, .95)
    a.va('sol', dy=720*o(-.65, .35), k=1+.6*o(-.65, .35), c=(540, 912)).va('air', op=1-k).va('vue', op=1-e_(t, c-.55, c+.1), k=S_**.3, c=C_); b.va('oiseau fil', dy=-1100*(1-i(-.4, .85))).va('collines', dy=420*(1-i(-.45, .6))).va('nuages', dx=0, k=1+1.4*(1-i(-.35, .8)), c=(540, 380)).va('rais air', op=k)
    for j, x in enumerate((-.1, .0, .1)): b.va(f'foule{j}', dy=520*(1-i(x, x+.8)))
    return b.svg('ciel soleil nuages rais collines')+a.svg('vue')+a.svg('sol')*0+g(T_, trou(A2, a.svg('fond')))+a.svg('sol')+b.svg('fil')+ombre(mix(l0[0], l1[0], k), mix(l0[1], l1[1], k), mix(26, 12, k), mix(420, 480, k), mix(1360, 980, k), mix(88, 30, k), DN, .7)+ombre(mix(f0[0], f1[0], k), mix(f0[1], f1[1], k), mix(26, 12, k), mix(660, 590, k), mix(1360, 980, k), mix(88, 30, k), DN, .7)\
        +b.svg('oiseau')+fig(va_(ludo_n(VP, DN), k), l0, l1, k)+fig(va_(lila_r(I, IO, DN, I, 0), k, ph=2.), f0, f1, k)+b.svg('foule* air')+a.svg('air')

# ------------------------------------------------------------ l'épisode
def dessin(t): return plat(_dessin(t))
SOUDE = {2: (.08, .35), 6: (.08, .24), 13: (.08, .24), 21: (.07, .24), 3: (.2, .6), 7: (.01, .25), 9: (.1, .24), 10: (.4, .5), 11: (.08, .3), 14: (.2, .4), 15: (.1, .2), 17: (.15, .35), 20: (.35, .3), 22: (.35, .3), 24: (.15, .3), 25: (.15, .3), 27: (.01, .25), 29: (.4, .3), 30: (.3, .35), 31: (.3, .3)}
def _plan(t, n):
    u = t-DEB[n-1]
    if n <= 2: return Pile(n, u, salle(t)).svg()
    if n == 3: return plan3(t)
    if n == 28: return plan28(u)
    if n == 29: return plan29(t)
    return Pile(n, u).svg()
def _dessin(t):
    commun.TEMPS['t'] = t
    """Aux deux bords d'un passage, le plan fixe et le passage montrent la même image à une ombre près : elle se dépose en quelques images."""
    for n, (a, b, f) in TR.items():
        x, y = DEB[n]-a, DEB[n]+b
        if x < t < y:
            s = f(t, DEB[n], None, None); u, v = SOUDE.get(n, (.24, .24)); q0, q1 = 1-e_(t, x, x+u), e_(t, y-v, y)
            return s+(commun.g('scale(1)', plat(_plan(t, n)), round(q0, 3)) if q0 > .002 else '')+(commun.g('scale(1)', plat(_plan(t, n+1)), round(q1, 3)) if q1 > .002 else '')
    return _plan(t, max(1, sum(t >= x-1e-6 for x in DEB[:-1])))
if __name__ == '__main__':
    os.chdir(RAC); a = sys.argv; rendre(dessin, a[1], float(a[2]) if len(a) > 2 else 0, float(a[3]) if len(a) > 3 else FIN)
