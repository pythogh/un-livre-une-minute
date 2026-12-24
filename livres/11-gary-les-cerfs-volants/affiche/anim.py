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
       16: (540, 610), 17: (540, 350), 18: (540, 780), 19: (540, 520), 20: (560, 480), 21: (540, 690), 22: (540, 560), 23: (540, 500), 24: (540, 500), 25: (540, 420), 26: (540, 560), 27: (540, 640), 28: (550, 640), 29: (540, 520), 30: (540, 372), 31: (540, 560), 32: (540, 420)}
PROF = {'ciel': 0, 'soleil': 0, 'fond': .45, 'mur': .45, 'nuages': .3, 'rive': .5, 'loin': .7, 'feuillage': .5, 'maisons': .5, 'clocher': .45, 'plaine': .4, 't0': .6, 'b0': .6, 't1': .85, 'b1': .85, 't2': 1.5, 'b2': 1.5, 't3': 2.3, 'b3': 2.3,
        'pres': 3., 'bas': 2.6, 'herbes': 1.6, 'herbe': 1.5, 'air': .3, 'poussiere': 1.3, 'envol': 1.6, 'l0': .6, 'l1': 1., 'l2': 1.8, 'l3': 3., 'foule_loin': .7, 'foule_pres': 2.2, 'collines': .7, 'arbre': 1.7, 'fauteuil': 2.2, 'miroirs': 1.,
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
        s.n, s.u = n, u; commun.TEMPS.update(u=u if abs(u) > 1e-6 else 1e-6, d=d_(n), part='tout')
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
SOL = {4: (540, 206, 96, I), 5: (540, 640, 196, I), 6: (540, 500, 128, I), 7: (540, 560, 170, I), 8: (790, 100, 84, I), 9: (560, 420, 210, VP), 10: (540, 430, 150, I), 11: (760, 300, 104, I), 13: (540, 1010, 118, I), 16: (540, 610, 190, I), 17: (540, 350, 196, I), 21: (540, 690, 150, I), 23: (540, 500, 128, I), 32: (540, 380, 230, I)}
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
def salle(t): commun.TEMPS.update(u=max(1e-6, t), d=5); return salon(rampe(1.45, 3.3, t))
def place_miroir(t):
    """La place, telle qu'on la voit dans le miroir : exactement celle du plan 4."""
    return Pile(4, max(-.7, t-DEB[3])).svg()

@raccord(2, .75, .65)                                                                        # on tourne la tête vers le miroir
def r2(t, c, A_, B_):
    k = e_(t, c-.75, c+.65); a = Pile(2, t-DEB[1], salle(t)); D_ = 1260
    a.va('*', dx=D_*k).va('fauteuil', dx=900*k).va('miroirs', dx=160*k)
    x = 1200-D_*(1-k); poteau = D([(x-116, -20), (x+60, -20), (x+60, 1400), (x-116, 1400)], '#1d110b')+D([(x+22, -20), (x+60, -20), (x+60, 1400), (x+22, 1400)], '#33190e')+tr(f'M{x+60:.1f} -20V1400', AC, 6)+tr(f'M{x-111:.1f} -20V1400', '#33190e', 5)      # le montant du mur, à l'angle
    return fond('#0c0806')+a.svg()+g(f'translate({-D_*(1-k):.2f} 0)', plan3(t))+poteau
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
@raccord(5, .75, .85)                                                                        # la petite fille ne bouge pas : les lilas s'ouvrent, la forêt entre, le garçon arrive
def r5(t, c, A_, B_):
    a, b = Pile(5, t-DEB[4]).ote('soleil fille elle'), Pile(6, t-c).ote('soleil fille garcon'); k = e_(t, c-.7, c+.7); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y))
    for q, x in enumerate((-.35, -.5, -.62, -.75)): a.va(f'l{q}', k=1+3.6*o(x, x+1.0), c=(540, 640))
    a.va('sol', dy=640*o(-.55, .45)).va('bas', dy=600*o(-.7, .1)).va('envol', op=1-k).va('air', op=1-k)
    tronc_cotes(b, 1-i(-.45, .7)); b.va('feuillage', k=1+2.6*(1-i(-.4, .7)), c=(540, 500)).va('pres', k=1+1.4*(1-i(-.1, .8))).va('bas', dy=420*(1-i(-.1, .8))).va('air envol poussiere', op=k)
    p0, p1 = perso(5, t-DEB[4], 540, 900, 2.45, 'fille'), perso(6, t-c, 548, 862, 1.45); q0 = perso(6, t-c, 540, 1130, 2.6); m = i(-.25, .8)
    return a.svg('ciel')+b.va('ciel', op=k).svg('ciel')+soleil(5, 6, k)+b.svg('sol taches')+a.svg('sol')+b.svg('feuillage t* b?g b?d')+a.svg('air')+b.svg('air')+ombre(mix(540, 548, k), mix(p0[1], p1[1], k), 15, 552, mix(1330, 930, k), mix(74, 22, k), VN, .8)+fig(fillette_n(I, VX, vent=mix(6, 5, k)), p0, p1, k)\
        +au(q0[0]+90*(1-m), q0[1]+760*(1-m)+pas(m, 3, 9), q0[2]*mix(1.7, 1, m), enfant_n(VP, DN))+b.svg('poussiere envol pres bas')+a.svg('l* bas envol')
@raccord(6, .85, .75)                                                                        # même sous-bois, même caméra : ils avancent et s'assoient
def r6(t, c, A_, B_):
    k = e_(t, c-.85, c+.75); cy, r = mix(500, 560, k), mix(128, 170, k); u6, u7 = t-DEB[5], t-c
    a = Pile(6, u6, lambda: P.p06(cy, r)).ote('fille garcon figs'); b = Pile(7, u7, lambda: P.p07(cy, r)).ote('fille garcon soleil ciel feuillage t?g t?d b?g b?d sol taches air envol poussiere')
    for q in a.L:
        z6 = mix(zc(6, u6, q[0]), zc(7, u7, q[0]), k); q[2] = f'translate({540*(1-z6):.3f} {cy*(1-z6):.3f}) scale({z6:.5f})'
    z = 1-k; a.va('pres bas', k=1+.9*k, c=(540, 560)); b.va('banc tronc herbes', dy=620*(1-vient(t, c-.55, c+.6))).va('pres bas', k=1+.9*z, c=(540, 560))
    G, F_ = perso(6, u6, 540, 1130, 2.6), perso(6, u6, 548, 862, 1.45); G2, F2 = perso(7, u7, 380, 1072, 4.5), perso(7, u7, 706, 1066, 4.3); m = e_(t, c-.8, c+.55)
    qui = ombre(F_[0], F_[1], 12, 552, 940, 22, VN, .8*(1-m))+ombre(G[0], G[1], 28, 552, 1400, 70, VX, .8*(1-m)); f = au(mix(F_[0], F2[0], m), mix(F_[1], F2[1], m)+pas(m, 4, 8), mix(F_[2], F2[2], m), fillette_n(I, VX, vent=5)); h = au(mix(G[0], G2[0], m), mix(G[1], G2[1], m)+pas(m, 3, 10), mix(G[2], G2[2], m), enfant_n(VP, DN))
    return a.svg('*', 'pres bas')+qui+(f+h if m < .5 else h+f)+b.svg('banc tronc herbes')+a.svg('pres bas')+b.svg('pres bas')
VOL = [(-260, 1650, 7.5, 40), (250, 980, 6.2, 12), (450, 470, 4.3, 0)]
def cerf(b, x, y, k, r):
    """Le cerf-volant et sa queue, ensemble."""
    return b.va('oiseau queue', dx=x-450, dy=y-470, k=k/4.3, c=(450, 470), r=r)
@raccord(7, .70, .95)                                                                        # on s'envole : la forêt tombe sous nous, le cerf-volant nous dépasse
def r7(t, c, A_, B_):
    a, b = Pile(7, t-DEB[6]).ote('soleil'), Pile(8, t-c).ote('soleil fil'); k = e_(t, c-.65, c+.8); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y))
    a.va('pres bas herbes', dy=1500*o(-.7, .15)).va('banc fille garcon tronc', dy=1500*o(-.62, .3)).va('t3* b3*', dy=1700*o(-.6, .32)).va('t2* b2*', dy=1600*o(-.52, .42)).va('t1* b1*', dy=1500*o(-.45, .52)).va('t0* b0* sol taches', dy=1450*o(-.38, .6)).va('feuillage', dy=1500*o(-.45, .55), k=1+.25*o(-.65, .2)).va('air envol poussiere', op=1-k)
    b.va('champs maisons', dy=520*(1-i(-.45, .7))).va('garcon', dy=520*(1-i(-.45, .7))).va('nuages', dx=700*(1-i(-.3, .85)))
    v = i(-.42, .92); q = [(1-v)**2*x+2*v*(1-v)*y+v*v*z for x, y, z in zip(*VOL)]; cerf(b, *q); gx, gy = 800, 1010+520*(1-i(-.45, .7)); X, Y = q[0]+20*q[2]/4.3, q[1]+170*q[2]/4.3
    return a.svg('ciel')+b.va('ciel', op=k).svg('ciel')+soleil(7, 8, k)+b.svg('nuages champs maisons garcon')+a.svg('*', 'ciel')+tr(f'M{gx+3} {gy-62}Q{(gx+X)/2+60} {(gy+Y)/2+90} {X} {Y}', I, 4)+b.svg('queue oiseau')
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
@raccord(10, .75, .80)                                                                       # un long travelling : la Pologne s'en va à gauche, la Normandie arrive ; la lune suit
def r10(t, c, A_, B_):
    a, b = Pile(10, t-DEB[9]).ote('soleil'), Pile(11, t-c).ote('soleil'); k = e_(t, c-.75, c+.8); D_ = 1180
    for q, z in (('feuillage t0*', .9), ('sol taches loin b0* figs lila', 1.), ('t1* b1*', 1.06), ('t2* b2*', 1.2), ('t3* b3*', 1.4), ('pres bas', 1.7)): a.va(q, dx=-D_*z*k)
    a.va('air envol poussiere', op=1-k)
    for q, z in (('nuages', .5), ('collines', .96), ('maison', 1.), ('herbes', 1.04), ('arbre', 1.35)): b.va(q, dx=D_*z*(1-k))
    return a.svg('ciel')+b.va('ciel', op=k).svg('ciel')+soleil(10, 11, k)+b.svg('nuages collines')+a.svg('air sol taches loin feuillage t0* b0*')+b.svg('maison herbes')+a.svg('t1* b1* figs t2* b2* t3* b3* envol poussiere pres bas')+b.svg('arbre')
F11 = arc(390, 474, 738, 812, 30)
@raccord(11, .80, .85)                                                                       # on va jusqu'à sa fenêtre : elle devient la lucarne, on est dans l'atelier
def r11(t, c, A_, B_):
    a, b = Pile(11, t-DEB[10]), Pile(12, t-c); f = (t-c+.8)/1.0; k = e_(t, c-.8, c+.2); m = e_(t, c-.35, c+.3); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y))
    w = [ou(11, t-DEB[10], *q, 'maison') for q in F11]; x0, y0 = sum(q[0] for q in w)/len(w), 775; S_ = math.exp(math.log(3.45)*k); X, Y = mix(x0, 540, k), mix(y0, 480, k); a.va('*', k=S_, c=(x0, y0), dx=X-x0, dy=Y-y0)
    for q, z in (('soleil nuages ciel', .35), ('arbre', 1.35)): a.va(q, k=S_**(z-1), c=(X, Y))
    kf = S_; A2 = autour(w, kf, (x0, y0), X-x0, Y-y0); lum = melange(A2, disque(540, 480, 142), m); R_ = rayons(lum); cx, cy = R_[0]; rx = max(q[0] for q in lum)-cx; ry = cy-min(q[1] for q in lum); d = poly([tuple(q) for q in lum])
    for q, x in (('volants', -.2), ('pantin', -.05)): b.va(q, dy=-900*(1-i(x, x+.85)))
    b.va('table lui', dy=700*(1-i(-.1, .8))).va('air*', op=e_(t, c+.1, c+.8)).va('fond', op=e_(t, c-.35, c+.15), k=1+1.1*(1-i(-.4, .6)), c=(540, 480))
    v = p(d, teinte(BL, I, m), op=e_(t, c-.75, c-.35))+p(d, 'none', teinte('#33200f', AC, m), mix(9*min(S_, 1.6), 16, m))+clip(d, tr(f'M{cx} {cy-ry-20}V{cy+ry+30}M{cx-rx-20} {cy}H{cx+rx+20}', '#5a2c14', mix(5*min(S_, 1.8), 9, m)))
    return b.svg('fond') if t > c+.86 else a.svg()+b.svg('fond')+(b.va('lucarne', op=e_(t, c+.1, c+.3)).svg('lucarne') if t > c+.1 else '')+(v if t < c+.3 else '')+b.svg('volants pantin table air lui air~2')
@raccord(12, .75, .80)                                                                       # la caméra monte à travers le toit, d'un seul mouvement
def r12(t, c, A_, B_):
    a, b = Pile(12, t-DEB[11]), Pile(13, t-c); k = e_(t, c-.75, c+.8); D_ = 1450
    a.va('*', dy=D_*k).va('volants pantin', dy=170*k); b.va('*', dy=-D_*(1-k)).va('nuages', dy=500*(1-k)).va('ciel soleil plaine', dy=260*(1-k)); y = D_*k
    toit = D([(-20, y-96), (1100, y-96), (1100, y+14), (-20, y+14)], '#1d120c')+tr(f'M-20 {y-96}H1100', '#5a2c14', 7)+''.join(bloc(x, y-90, 26, 104, '#33190e', a=0) for x in range(40, 1080, 170))+herbe(y-100, y-92, VN, 60, 3, 60)
    return fond('#0b1f07')+b.svg()+clip(f'M-10 {y-96:.1f}H1090V4000H-10Z', a.svg())+toit
@raccord(13, .70, .75)                                                                       # le même homme, les mêmes fils : la nuit tombe et sept étoiles descendent au bout
def r13(t, c, A_, B_):
    k = e_(t, c-.65, c+.65); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y)); a = Pile(13, t-DEB[12]).ote('lui'); b = Pile(14, t-c, lambda: etoiles7(lambda j: 1500*(1-i(-.45+.07*((j*3) % 7), .28+.07*((j*3) % 7))))).ote('lui')
    p0, p1 = perso(13, t-DEB[12], 540, 1074, 1.45, 'lui'), perso(14, t-c, 556, 1112, .92, 'lui')
    a.va('soleil plaine', dy=420*o(-.6, .4)).va('maisons', dy=420*o(-.55, .4)).va('colline herbe', dy=380*o(-.35, .55)).va('nuages', dy=-500*o(-.6, .5)).va('fils', op=1-e_(t, c-.05, c+.35)); b.va('colline butte', dy=460*(1-i(-.4, .6))).va('halos nuages fond', op=k)
    return a.svg('ciel nuages plaine soleil maisons')+b.svg('fond nuages halos')+a.svg('fils')+b.va('e*', op=e_(t, c-.68, c-.1)).svg('e*')+b.svg('colline')+a.svg('colline herbe')+b.svg('butte')+fig(filet(lambda q: facteur_n(q or JT[1], q or '#050403', 2.2), VP, 0) if 0 else facteur_n(teinte(VP, JT[1], k), teinte(DN, '#050403', k), mix(1.5, 2.2, k)), p0, p1, k)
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
@raccord(15, .62, .60)                                                                       # les planches se relèvent, on sort dans le matin
def r15(t, c, A_, B_):
    a, b = Pile(15, t-DEB[14]), Pile(16, t-c); o = lambda x, y: part(t, c+x, c+y); f = 1-e_(t, c-.62, c+.05); l = 1-e_(t, c-.28, c+.25); k = o(-.45, .6); S_ = math.exp(math.log(5.4)*k); T_ = f'translate({540*(1-S_):.2f} {690*(1-S_):.2f}) scale({S_:.5f})'
    a.va('enfants', dy=900*o(-.3, .6), k=1+1.6*o(-.3, .6), c=(540, 1000)).va('foin', dy=700*o(-.45, .4), k=1+k).va('rais air', op=1-e_(t, c-.55, c-.05)); z = mix(.80, 1, vient(t, c-.45, c+.6))
    dehors = b.svg() if z > .999 else g(f'translate({540*(1-z):.2f} {610*(1-z):.2f}) scale({z:.5f})', b.svg())
    return dehors+g(T_, grange(t, 0, f, l, ''))+recul15(a, S_, '', t, f, l)+a.svg('rais foin enfants air')
@raccord(16, .60, .75)                                                                       # le soleil monte et devient la lune ; les arbres s'écartent, les parachutes descendent
def r16(t, c, A_, B_):
    a, b = Pile(16, t-DEB[15]).ote('soleil'), Pile(17, t-c).ote('soleil'); k = e_(t, c-.6, c+.7); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y))
    tronc_cotes(a, o(-.55, .5)); a.va('feuillage', k=1+8*o(-.55, .6), c=(540, 610)).va('sol taches figs', dy=760*o(-.5, .45)).va('pres', k=1+1.6*o(-.6, .2)).va('bas', dy=460*o(-.6, .2)).va('air envol poussiere', op=1-k)
    b.va('nuages', dx=0, k=1+1.9*(1-i(-.3, .75)), c=(540, 350)).va('arbres', dy=520*(1-i(-.3, .6))).va('collines lueur lui lanterne herbe', dy=520*(1-i(-.22, .7))).va('air', op=k)
    for j, x in enumerate((-.3, -.15, -.05, -.4)): b.va(f'p{j}', dy=-1300*(1-i(x, .72)))
    return a.svg('ciel')+b.va('ciel', op=k).svg('ciel')+soleil(16, 17, k)+b.svg('nuages air p*')+a.svg('air sol taches feuillage')+b.svg('arbres')+a.svg('t0* b0* t1* b1* figs')+b.svg('collines lueur lui lanterne herbe')+a.svg('t2* b2* t3* b3* envol poussiere pres bas')
def arc18(): yb = Cam(540, 640, 780, 1.5)(0, 0, 4.6)[1]; return arc(262, 818, 226, yb, 244)
@raccord(17, .75, .85)                                                                       # on s'approche de sa lanterne : sa lumière grandit et devient la cheminée ; lui reste devant
def r17(t, c, A_, B_):
    a, b = Pile(17, t-DEB[16]).ote('lui lanterne lueur'), Pile(18, t-c).ote('lui'); k = e_(t, c-.7, c+.65); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y))
    L0 = perso(17, t-DEB[16], 524, 1108, 1.55, 'lui'); L1 = perso(18, t-c, 540, 1110, 2.5, 'lui'); lx, ly, lk = perso(17, t-DEB[16], 566, 1108, .55, 'lui'); W_ = [(lx-9*lk, ly-54*lk), (lx+9*lk, ly-54*lk), (lx+9*lk, ly-16*lk), (lx-9*lk, ly-16*lk)]
    B2 = [ou(18, t-c, *q, 'feu') for q in arc18()]; lum = melange(W_, B2, k); d = poly([tuple(q) for q in lum]); S_ = math.exp(math.log(7)*o(-.7, .55)); a.va('*', k=S_, c=(lx, ly-30), dy=-300*k).va('ciel', k=1/S_, c=(lx, ly-30), op=1-e_(t, c-.3, c+.35)); a.va('air herbe', op=1-k).va('collines arbres herbe', dy=1700*S_*o(-.35, .6))
    b.va('fond mur lueur', op=e_(t, c-.35, c+.35)).va('manteau', dy=-1000*(1-i(.0, .8))).va('derriere devant etincelles air', op=e_(t, c+.05, c+.75)); q = rampe(.1, 1, (t-c+.2)/.9)
    lan = g('scale(1)', au(lx, ly, lk, tr('M-14 -60Q0 -96 14 -60', AC, 5)+bloc(-14, -60, 28, 50, AC)), 1-e_(t, c-.7, c-.45))
    main = (mix(17, geste(tt())[0], q), mix(-64, geste(tt())[1], q)); m = pas(0)
    return a.svg('ciel')+b.svg('fond mur lueur')+a.svg('*', 'ciel')+lan+p(d, I)+clip(d, b.svg('feu'))+p(d, I, op=1-e_(t, c-.45, c+.3))+(tr(d, AC, mix(3, 14, k)))+(g('scale(1)', b.svg('feu'), e_(t, c+.6, c+.8)) if t > c+.6 else '')+b.svg('manteau etincelles derriere')+ombre(L1[0], mix(L0[1], L1[1], k), 28, L1[0], 1400, 90, DN, .8*k)+au(mix(L0[0], L1[0], k), mix(L0[1], L1[1], k), mix(L0[2], L1[2], k), ludo_jette(0, 0, 1, main, q > .6))+b.svg('devant air')
def tete19(b):
    """La tête de dos : son liseré, puis le noir, dans la même caméra."""
    T_ = next(q[2] for q in b.L if q[0] == 'tete') or 'scale(1)'; return b.svg('tete')+commun.g(T_, p(TD, DN)+D([(-30, 1390), (1110, 1390), (1110, 5200), (-30, 5200)], DN)+oreilles(DN))
TD = re.search(r'd="([^"]+)"', tete_dos(N)).group(1)
@raccord(18, .85, .85)                                                                       # on s'approche de lui, de dos ; dans sa tête, le sous-bois s'allume
def r18(t, c, A_, B_):
    a, b = Pile(18, t-DEB[17]).ote('lui'), Pile(19, t-c); k = e_(t, c-.85, c+.45); L0 = perso(18, t-DEB[17], 540, 1110, 2.5, 'lui'); hx, hy = L0[0], L0[1]-128*L0[2]; z1 = 27.5/L0[2]; z = math.exp(math.log(z1)*k); X, Y = mix(hx, 540, k), mix(hy, 505, k)
    a.va('*', k=z**.80, c=(hx, hy), dx=X-hx, dy=Y-hy).va('derriere devant etincelles', k=z**.25, c=(X, Y)); f = 1-e_(t, c-.45, c+.25); q = e_(t, c-.05, c+.8); r = 760*q
    corps = au(X-(hx-L0[0])*z, Y+128*L0[2]*z, L0[2]*z, ludo_jette(0, 0, 1, (mix(geste(tt())[0], 17, rampe(-.8, -.3, t-c)), mix(geste(tt())[1], -64, rampe(-.8, -.3, t-c))), 0)); m = e_(t, c+.12, c+.45)
    return b.svg('fond')+''.join(g('scale(1)', x, f) for x in (a.svg('*', 'derriere devant'),))+a.va('derriere devant', op=f).svg('derriere devant')+g('scale(1)', corps, 1-e_(t, c+.4, c+.8))+(g('scale(1)', tete19(b), m) if m > 0 else '')+(clip(rond(540, 450, r), b.svg('foret')) if q > 0 else '')+b.va('feuilles', dy=900*(1-vient(t, c+.05, c+.8))).svg('feuilles')
@raccord(19, .75, .85)                                                                       # on recule : la tête redevient celle d'un homme seul, à table
def r19(t, c, A_, B_):
    a, b = Pile(19, t-DEB[18]), Pile(20, t-c); k = e_(t, c-.45, c+.75); L1 = perso(20, t-c, 330, 1500, 4.3, 'lui'); hx, hy = L1[0], L1[1]-126*L1[2]; z = math.exp(math.log(18*L1[2]/540)*k); X, Y = mix(540, hx, k), mix(505, hy, k); q = 1-e_(t, c-.75, c-.02); m = e_(t, c+.3, c+.75)
    T_ = f'translate({X-540*z:.2f} {Y-505*z:.2f}) scale({z:.5f})'; zb = math.exp(math.log(2.4)*(1-vient(t, c-.4, c+.8))); b.va('*', k=zb, c=(hx, hy)); i = lambda x, y: vient(t, c+x, c+y); b.va('table chaise noir', dy=560*(1-i(-.05, .85)))
    tete_ = tete19(a)+(clip(rond(540, 450, 760*q), a.svg('foret')) if q > .002 else '')+a.svg('feuilles')
    return a.svg('fond')+b.va('fond vitres ombres air', op=e_(t, c-.45, c+.25)).svg('fond vitres ombres air')+b.svg('noir table chaise')+(g(T_, tete_, 1-m) if m < 1 else '')+(b.va('lui', k=1/zb, c=(hx, hy), op=m).svg('lui') if m > 0 else '')
@raccord(20, .75, .90)                                                                       # les deux ombres sortent du mur : ce sont eux, sur le pont
def r20(t, c, A_, B_):
    a, b = Pile(20, t-DEB[19]).ote('ombres'), Pile(21, t-c).ote('ludo lila figs soleil'); k = e_(t, c-.65, c+.7); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y)); u = t-DEB[19]
    S_ = math.exp(math.log(3.6)*o(-.6, .5)); C_ = (580, 480); T_ = f'translate({C_[0]*(1-S_):.2f} {C_[1]*(1-S_):.2f}) scale({S_:.5f})'; M2 = [ou(20, u, *q, 'fond') for q in MUR]
    a.va('table chaise noir lui', dy=900*o(-.7, .25)).va('air', op=1-k)
    b.va('feuillage', k=1+2.2*(1-i(-.35, .75)), c=(540, 690)).va('tablier rambarde pont', dy=820*(1-i(-.45, .75))).va('eau lames rides nenuphars rive', dy=620*(1-i(-.4, .7))).va('berge*', dy=760*(1-i(-.2, .8))).va('roseaux', dy=700*(1-i(-.1, .85))).va('pres', k=1+1.3*(1-i(-.05, .85))).va('envol air', op=k)
    dy_ = 640-168*math.cos((372-540)/600*math.pi/2)+3; dl = 640-168*math.cos((742-540)/600*math.pi/2)+3; w = K20(u); p1, p2 = perso(20, u, 438, 1046, 4.6, 'fond'), perso(20, u, 728, 1046, 4.4, 'fond'); q1, q2 = perso(21, t-c, 372, dy_, 1.95), perso(21, t-c, 742, dl, 1.85); co, lu = teinte('#33170c', DN, k), teinte('#33170c', I, k)
    ds = 1-e_(t, c-.62, c-.3); d = poly(autour(M2, S_, C_)); f1 = au(mix(p1[0], q1[0], k), mix(p1[1], q1[1], k), mix(p1[2], q1[2], k), ludo_n(lu, co, 1.5*k), mix(5*w, 0, k)); f2 = au(mix(p2[0], q2[0], k), mix(p2[1], q2[1], k), mix(p2[2], q2[2], k), filet(lambda x: lila_plein(x or co), lu, 1.5*k), mix(-6*w, 0, k))
    duo = (clip(d, f1+f2) if k < .35 else f1+f2)
    return b.svg('ciel feuillage')+soleil((540, 690, 150, I), 21, 1)+b.svg('rive eau lames rides tablier berge*')+g(T_, g('scale(1)', clip(poly(M2), D(M2, '#3a1d10')+a.svg('vitres')), 1-e_(t, c-.5, c+.15)))+g(T_, trou(M2, a.svg('fond')))+duo+b.svg('rambarde roseaux nenuphars pres envol air')+a.svg('noir table chaise lui')
def K20(u): return rampe(0, 1.6, u)
def assise22(): return filet(EL22, BL, 1.5)+g('translate(0 17) rotate(4 0 -112)', cheveux())
def EL22(q):
    c_ = q or DN; s = S([(-8, -34, 1), (-1.6, -34, 1), (-2, -14), (-2.4, 0, 1), (-7, 0, 1), (-7.4, -14)], c_)+S([(8, -34, 1), (1.6, -34, 1), (2, -14), (2.4, 0, 1), (7, 0, 1), (7.4, -14)], c_)+S([(-9, -4), (-2, -4), (-1.8, 2, 1), (-9.6, 2, 1)], c_)+S([(9, -4), (2, -4), (1.8, 2, 1), (9.6, 2, 1)], c_)
    s += S([(-9, -66), (9, -66), (17, -54), (18, -42), (14, -26, 1), (0, -24), (-14, -26, 1), (-18, -42), (-17, -54)], c_)+S([(0, -98), (6, -98.4), (11.6, -95), (12.4, -88), (9.6, -76), (9.6, -60, 1), (-9.6, -60, 1), (-9.6, -76), (-12.4, -88), (-11.6, -95), (-6, -98.4)], c_)
    for z in (-1, 1): s += S([(z*8, -96), (z*13, -93), (z*16, -80), (z*17, -66), (z*11, -52), (z*4, -46), (z*3, -51), (z*10, -60), (z*11.6, -72), (z*9, -86)], c_)
    return s+S([(-3, -94, 1), (-2.8, -104, 1), (2.8, -104, 1), (3, -94, 1)], c_)
SY22 = Cam(540, 560, 860, 1.75)(0, 0, 3.2-.16)[1]
@raccord(21, .75, .80)                                                                       # elle reste ; le pont s'en va, le reflet du soleil devient la lumière sur le sol, le soleil devient le mur éclairé
def r21(t, c, A_, B_):
    a, b = Pile(21, t-DEB[20]).ote('soleil lila'), Pile(22, t-c).ote('elle'); k = e_(t, c-.7, c+.7); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y)); dl = 640-168*math.cos((742-540)/600*math.pi/2)+3
    a.va('tablier rambarde ludo figs pont', dx=-1250*o(-.6, .45)).va('feuillage', dy=-1000*o(-.6, .4)).va('pres', dy=-800*o(-.7, .2)).va('rive', dy=300*o(-.5, .3), op=1-e_(t, c-.3, c+.2)).va('bergeg', dx=-700*o(-.65, .2)).va('berged', dx=700*o(-.65, .2)).va('roseaux nenuphars', dy=900*o(-.7, .25)).va('eau rides', op=1-e_(t, c-.35, c+.3)).va('lames', op=1-e_(t, c-.05, c+.45), k=1+.5*k, c=(540, 800)).va('envol air', op=1-k)
    b.va('lit', dy=820*(1-i(-.2, .75))).va('cadre', dy=-500*(1-i(.1, .8))).va('air', op=k); p0, p1 = perso(21, t-DEB[20], 742, dl, 1.85), perso(22, t-c, 540, SY22, 2.5); x, y, s_ = (mix(u, v, k) for u, v in zip(p0, p1)); m = e_(t, c+.2, c+.6)
    F_ = melange(disque(540, 690, 150), [ou(22, t-c, *q, 'lumiere') for q in mur22()], e_(t, c-.5, c+.55)); d = poly([tuple(q) for q in F_])
    return a.svg('ciel feuillage')+b.va('fond', op=e_(t, c-.45, c+.25)).svg('fond')+a.svg('rive eau rides lames')+clip(f'M-10 -10H1090V{mix(700, 1400, e_(t, c-.6, c+.1)):.1f}H-10Z', p(d, teinte(I, BL, k)))+(clip(d, b.va('lumiere', op=e_(t, c+.1, c+.6)).svg('lumiere')) if t > c+.1 else '')+(b.va('ombre ombre_sol', op=e_(t, c+.35, c+.78)).svg('ombre ombre_sol') if t > c+.35 else '')+b.svg('cadre lit')+a.svg('tablier ludo rambarde berge* roseaux nenuphars pres envol air')+(au(x, y, s_, lila_g()) if m < 1 else '')+(g('scale(1)', au(x, y, s_, assise22()), m) if m > 0 else '')+b.svg('air')
@raccord(22, .70, .80)                                                                       # elle reste encore : l'ombre se retire, les murs s'ouvrent, elle redevient la petite fille du sous-bois
def r22(t, c, A_, B_):
    a, b = Pile(22, t-DEB[21]).ote('elle'), Pile(23, t-c).ote('soleil fille homme figs'); k = e_(t, c-.6, c+.7); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y))
    a.va('ombre', dy=720*o(-.7, .1)).va('ombre_sol', dy=700*o(-.7, .1)).va('lit', dy=760*o(-.5, .35)).va('cadre', dy=-500*o(-.6, .2)).va('air', op=1-k).va('fond', op=1-e_(t, c-.3, c+.35), k=1+.5*o(-.4, .4))
    tronc_cotes(b, 1-i(-.35, .75)); b.va('feuillage', k=1+7*(1-i(-.5, .75)), c=(540, 500)).va('pres', k=1+1.4*(1-i(0, .8))).va('bas', dy=420*(1-i(0, .8))).va('air envol poussiere', op=k).va('sol taches', op=e_(t, c-.3, c+.3))
    F_ = melange([ou(22, t-DEB[21], *q, 'lumiere') for q in mur22()], disque(540, 500, 128), e_(t, c-.45, c+.55)); d = poly([tuple(q) for q in F_]); lp = a.va('lumiere', op=1-e_(t, c-.4, c)); p0, p1 = perso(22, t-DEB[21], 540, SY22, 2.5), perso(23, t-c, 548, 872, 1.7); x, y, s_ = mix(p0[0], p1[0], k), mix(p0[1], p1[1], k), mix(p0[2], p1[2]*1.0, k); m = e_(t, c-.35, c+.1); H1 = perso(23, t-c, 400, 1250, 3.6, 'figs'); q = i(-.2, .8)
    return b.svg('ciel')+a.svg('fond')+p(d, teinte(BL, I, k))+clip(d, a.svg('lumiere ombre'))+b.svg('sol taches feuillage air')+b.svg('t* b?g b?d')+a.svg('ombre_sol lit cadre')+ombre(x, y, 14, 552, mix(1400, 950, k), 26, VN, .8*k)+(g('scale(1)', au(x, y, s_, assise22()), 1-m) if m < 1 else '')+(g('scale(1)', au(x, y, s_*mix(1.32, 1, k), fillette_n(I, VX, vent=5)), m) if m > 0 else '')\
        +ombre(H1[0], H1[1], 52, 330, 1400, 80, DN, .8*q)+au(H1[0]-120*(1-q), H1[1]+950*(1-q)+pas(q, 3, 10), H1[2], ludo_n(VP, DN))+b.svg('poussiere envol pres bas')
A24 = arc(318, 762, 170, 852, 250)
def yb24(): return Cam(540, 660, 720, 1.5)(0, 0, 3.6)
@raccord(23, .85, .90)                                                                       # elle vient à côté de lui ; on recule, et le sous-bois n'est plus que la vue d'une fenêtre
def r23(t, c, A_, B_):
    a, b = Pile(23, t-DEB[22]).ote('fille homme figs soleil'), Pile(24, t-c).ote('ludo lila figs'); k = e_(t, c-.85, c+.65); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y)); S_ = math.exp(math.log(3.4)*(1-vient(t, c-.7, c+.6))); C_ = (540, 560); T_ = f'translate({C_[0]*(1-S_):.2f} {C_[1]*(1-S_):.2f}) scale({S_:.5f})'
    X, Y = yb24(); A2 = [ou(24, t-c, *q, 'vue') for q in A24]; d = poly(autour(A2, S_, C_)); a.va('sol taches t* b* pres bas', dy=1100*o(-.05, .85)).va('feuillage', dy=-900*o(-.05, .85)).va('air envol poussiere', op=1-e_(t, c-.5, c+.1))
    sx, sy, sr = (mix(u, v, e_(t, c-.2, c+.8)) for u, v in zip((540, 500, 128), (640, 380, 96))); m = e_(t, c-.05, c+.6)
    p0, f0 = perso(23, t-DEB[22], 400, 1250, 3.6), perso(23, t-DEB[22], 548, 872, 1.7); p1, f1 = perso(24, t-c, X-42, Y, 2.35), perso(24, t-c, X+42, Y, 2.2); kf = e_(t, c-.85, c+.5)
    dehors = b.svg('vue')+g('scale(1)', a.svg('ciel'), 1-m)+el(sx, sy, sr, sr, I)+a.svg('*', 'ciel')
    fille = au(mix(f0[0], f1[0], kf), mix(f0[1], f1[1], kf)+pas(kf, 4, 7), mix(f0[2]*.80, f1[2], kf), lila_n(teinte(I, VP, kf), .06, corps=DN)); mf = e_(t, c-.7, c-.25)
    fille = g('scale(1)', au(mix(f0[0], f1[0], kf), mix(f0[1], f1[1], kf)+pas(kf, 4, 7), mix(f0[2], f1[2]*1.25, kf), fillette_n(I, VX, vent=5)), 1-e_(t, c-.4, c-.1))+g('scale(1)', fille, mf)
    b.va('rideaux', k=S_, c=C_).va('air', op=k)
    return clip(d, dehors)+g(T_, trou(A2, b.svg('fond')))+battants(b, 'croisee', 540, 900*(1-e_(t, c-.6, c+.75)), S_, C_)+b.svg('rideaux air')+ombre(p1[0], mix(p0[1], p1[1], k), 40, mix(330, 330, k), 1400, 90, DN, .8)+ombre(f1[0], mix(f0[1], f1[1], kf), 28, 750, 1380, 90, DN, .8*kf)+fig(ludo_n(VP, DN), p0, p1, k)+fille
A25 = arc(190, 890, 128, 1010, 122)
@raccord(24, .80, .85)                                                                       # on avance vers la fenêtre ; elle sort dans la rue ; des dos se lèvent devant nous
def r24(t, c, A_, B_):
    a, b = Pile(24, t-DEB[23]).ote('ludo lila figs'), Pile(25, t-c, lambda: P.p25(0)); k = e_(t, c-.75, c+.7); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y)); S_ = math.exp(math.log(3.2)*o(-.75, .4)); C_ = (540, 520)
    X, Y = yb24(); p0, f0 = perso(24, t-DEB[23], X-42, Y, 2.35), perso(24, t-DEB[23], X+42, Y, 2.2); f1 = perso(25, t-c, 462, 812, 1.5, 'vue'); A2 = [ou(24, t-DEB[23], *q, 'vue') for q in A24]; d = poly(autour(A2, S_, C_)); T_ = f'translate({C_[0]*(1-S_):.2f} {C_[1]*(1-S_):.2f}) scale({S_:.5f})'
    b.va('fond', op=e_(t, c-.2, c+.35))
    for q, x in (('gens', -.15), ('gens~2', .0), ('gens~3', -.08)): b.va(q, dy=720*(1-i(x, x+.85)))
    vue = b.svg('vue')+g('scale(1)', a.va('vue', k=S_**.45, c=C_).svg('vue'), 1-e_(t, c-.45, c+.2)); a.va('rideaux', k=S_**1.25, c=C_).va('air', op=1-k); q = o(-.7, .3); m = e_(t, c-.7, c+.6)
    return b.svg('fond')+vue+g(T_, trou(A2, a.svg('fond')))+battants(a, 'croisee', 540, 1100*o(-.72, .25), S_, C_)+ombre(mix(f0[0], f1[0], m), mix(f0[1], f1[1], m), 14, 440, mix(1380, 980, m), 28, VX, .85)+au(mix(f0[0], f1[0], m), mix(f0[1], f1[1], m)+pas(m, 5, 5), mix(f0[2], f1[2], m), lila_n(teinte(VP, I, m), mix(.06, .3, m), corps=DN))+battants(b, 'cadre', 540, 760*(1-i(-.45, .8)))+battants(b, 'voilage', 540, 760*(1-i(-.3, .8)))+a.svg('rideaux')+au(p0[0]-760*q, p0[1]+500*q, p0[2]*(1+.9*q), ludo_n(VP, DN))+b.svg('gens*')
@raccord(25, .75, .75)                                                                       # le même mur sombre, on glisse le long de la rue jusqu'au café
def r25(t, c, A_, B_):
    a, b = Pile(25, t-DEB[24]), Pile(26, t-c); k = e_(t, c-.75, c+.75); D_ = 1130
    a.va('fond vue voilage cadre', dx=-D_*k).va('gens', dx=-D_*1.5*k).va('gens~2', dx=-D_*1.3*k).va('gens~3', dx=-D_*1.7*k); b.va('*', dx=D_*(1-k)).va('passant', dx=620*(1-k))
    return fond('#120b08')+b.svg('*', 'passant')+a.svg()+b.svg('passant')
@raccord(26, .70, .85)                                                                       # on baisse les yeux : des pavés du café à ceux de la place
def r26(t, c, A_, B_):
    a, b = Pile(26, t-DEB[25]), Pile(27, t-c); k = e_(t, c-.7, c+.8); D_ = 1520; i = lambda x, y: vient(t, c+x, c+y); a.va('*', dy=-D_*k).va('passant', dy=-420*k); b.va('fond faisceau elle', dy=D_*(1-k))
    for j, w in enumerate((8, 36, 62, 88, 115, 141, 168, 192, -14)): q = 1-i(-.05+.03*j, .7+.02*j); b.va(f'o{j}', dx=900*q*math.cos(math.radians(w)), dy=1050*q*max(.25, math.sin(math.radians(w)))+D_*(1-k)*.4)
    y = D_*(1-k); nuit = ''.join(S([(-60, y-40-h), (200, y-70-h), (540, y-36-h), (880, y-74-h), (1140, y-40-h), (1140, y+130), (-60, y+130)], cc, op) for h, cc, op in ((66, '#0d280a', .45), (34, '#0d280a', .7), (4, '#0d280a', 1)))
    return b.svg('fond')+a.svg()+nuit+(b.svg('fond') if 0 else '')+clip(f'M-10 {y+60:.1f}H1090V2800H-10Z', b.svg('fond'))+b.svg('faisceau elle o*')
def drap28(F_, u, c1='#d5dca0'):
    """Un drap de forme quelconque, avec ses plis."""
    X = [q[0] for q in F_]; Y = [q[1] for q in F_]; x0, x1, y0, y1 = min(X), max(X), min(Y), max(Y); w = x1-x0; R = random.Random(4); s = ''
    for j in range(7): x = x0+w*(j+R.uniform(.25, .75))/7+.02*w*math.sin(1.8*u+j); s += D([(x, y0), (x+.03*w, (y0+y1)/2), (x-.02*w, y1), (x+.06*w, y1), (x+.08*w, (y0+y1)/2)], I if j % 2 else teinte(c1, DN, .22), .35)
    d = poly([tuple(q) for q in F_]); return p(d, c1)+clip(d, halo((x0+x1)/2+.02*w, mix(y0, y1, .37), .66*w, I, 5, .22)+s)
@raccord(27, .80, .90)                                                                       # sa blouse blanche grandit et devient un drap au soleil ; la foule recule, le pré monte
def r27(t, c, A_, B_):
    a, b = Pile(27, t-DEB[26]), Pile(28, t-c).ote('drap'); k = e_(t, c-.7, c+.65); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y)); u = t-DEB[26]
    for j, w in enumerate((8, 36, 62, 88, 115, 141, 168, 192, -14)): q = o(-.8+.02*j, -.05+.02*j); a.va(f'o{j}', dx=950*q*math.cos(math.radians(w)), dy=1000*q*max(.2, math.sin(math.radians(w))))
    a.va('fond', dy=1500*o(-.45, .5)).va('faisceau', op=1-k).va('elle', dy=1500*o(-.45, .5)); b.va('nuages', dx=900*(1-i(-.3, .8))).va('draps', dy=-1100*(1-i(-.1, .8))).va('corde', dy=-460*(1-i(-.05, .7))).va('pre', dy=620*(1-i(-.4, .6))).va('herbes ombre', dy=560*(1-i(-.2, .8))).va('air', op=k)
    B0 = [(q[0], q[1]) for q in (ou(27, u, x, y, 'elle') for x, y in ((520, 512), (560, 512), (570, 560), (566, 600), (598, 648), (482, 648), (514, 600), (510, 560)))]
    F_ = melange(B0, q28(t-c), k); m = e_(t, c+.1, c+.75)
    return b.svg('ciel nuages')+a.svg('fond faisceau')+b.svg('pre draps')+a.svg('elle')+g('scale(1)', drap28(F_, t, teinte(I, '#d5dca0', k)), e_(t, c-.8, c-.35))+(clip(poly([tuple(q) for q in F_]), g('scale(1)', silh28(t-c), m)) if m > 0 else '')+b.svg('corde ombre herbes air')+a.svg('o*')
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
    commun.TEMPS.update(u=max(1e-6, t-c), d=d_(29)); L_ = couches(P.p29(1+.014*max(0, t-c))); mur = L_[0][1]; dedans = L_[1][1]; q = i(-.35, .75)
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
    eux = ombre(mix(Lx, f1[0], k), mix(Ly, f1[1], k), 26, mix(560, 640, k), 1400, 80, DN, .72)+au(l1[0]-560*(1-q), l1[1]+60*(1-q)+pas(q, 4, 6), l1[2]*mix(1.4, 1, q), ludo_n(VP, DN))+au(mix(Lx, f1[0], k), mix(Ly, f1[1], k)+pas(k, 5, 5), mix(Lk, f1[2], k), lila_r(teinte('#ddd2b4', I, k), teinte('#8a7f5e', IO, k), DN, teinte(I, VP, k), mix(1, 0, k)))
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
        +b.svg('oiseau')+fig(ludo_n(VP, DN), l0, l1, k)+fig(lila_r(I, IO, DN, I, 0), f0, f1, k)+b.svg('foule* air')+a.svg('air')

# ------------------------------------------------------------ l'épisode
def dessin(t): return plat(_dessin(t))
SOUDE = {2: (.2, .2), 3: (.2, .6), 9: (.1, .24), 14: (.2, .4), 15: (.4, .2), 20: (.35, .3), 22: (.35, .3), 29: (.4, .3), 30: (.3, .35), 31: (.3, .3)}
def _plan(t, n):
    u = t-DEB[n-1]
    if n <= 2: return Pile(n, u, salle(t)).svg()
    if n == 3: return plan3(t)
    if n == 28: return plan28(u)
    if n == 29: return plan29(t)
    return Pile(n, u).svg()
def _dessin(t):
    """Aux deux bords d'un passage, le plan fixe et le passage montrent la même image à une ombre près : elle se dépose en quelques images."""
    for n, (a, b, f) in TR.items():
        x, y = DEB[n]-a, DEB[n]+b
        if x < t < y:
            s = f(t, DEB[n], None, None); u, v = SOUDE.get(n, (.24, .24)); q0, q1 = 1-e_(t, x, x+u), e_(t, y-v, y)
            return s+(commun.g('scale(1)', plat(_plan(t, n)), round(q0, 3)) if q0 > .002 else '')+(commun.g('scale(1)', plat(_plan(t, n+1)), round(q1, 3)) if q1 > .002 else '')
    return _plan(t, max(1, sum(t >= x-1e-6 for x in DEB[:-1])))
if __name__ == '__main__':
    os.chdir(RAC); a = sys.argv; rendre(dessin, a[1], float(a[2]) if len(a) > 2 else 0, float(a[3]) if len(a) > 3 else FIN)
