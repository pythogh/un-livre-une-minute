"""L'épisode entier : dessin(t), en secondes de la voix.
Un théâtre de papier : chaque planche est un empilement de couches (planches.py, COU('nom')). La caméra avance dedans, chaque couche à sa vitesse.
Règle des 31 raccords : quelque chose TRAVERSE la coupe sans s'éteindre (le soleil, un personnage, une forme), et le décor s'en va couche par couche pendant que le suivant arrive. Ni noir, ni cache, ni fondu d'image.

    python3 livres/11-gary-les-cerfs-volants/affiche/anim.py out/gary-anim [début fin]"""
import functools
import fnmatch, functools, json, os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import planches as P
from planches import *
import commun
from lumiere import etoiles7
import suite as Q
RAC = Path(__file__).resolve().parents[3]
_m = json.loads((RAC/'voix/11-gary-les-cerfs-volants.timings.json').read_text()); FIN = 79.15
DEB = [0.]+[next(w for w in m if w)[0] for m in _m['words'][1:]]+[FIN]                       # DEB[n-1] : début du plan n ; DEB[n] : coupe n → n+1
d_ = lambda n: DEB[n]-DEB[n-1]

# ------------------------------------------------------------ les couches et la caméra
FOC = {20: (560, 480), 21: (540, 690), 22: (540, 560), 24: (540, 500), 25: (540, 420), 1: (540, 560), 2: (540, 560), 3: (540, 520), 4: (540, 500), 5: (540, 640), 6: (540, 500), 7: (540, 560), 8: (560, 470), 9: (560, 420), 10: (540, 430), 11: (540, 430), 12: (540, 480), 13: (540, 480), 14: (540, 700), 15: (540, 640),
       16: (540, 850), 17: (540, 350), 18: (540, 780), 19: (540, 520), 23: (540, 500), 26: (540, 560), 27: (540, 640), 28: (550, 640), 29: (540, 520), 30: (540, 372), 31: (540, 560), 32: (540, 420)}
PROF = {'ciel': 0, 'soleil': 0, 'fond': .45, 'mur': .45, 'nuages': .3, 'rive': .5, 'loin': .7, 'feuillage': .5, 'maisons': .5, 'clocher': .45, 'plaine': .4, 't0': .6, 'b0': .6, 't1': .85, 'b1': .85, 't2': 1.5, 'b2': 1.5, 't3': 2.3, 'b3': 2.3,
        'pres': 3., 'bas': 2.6, 'herbes': 1.6, 'herbe': 1.5, 'air': .3, 'poussiere': 1.3, 'envol': 1.6, 'l0': .6, 'l1': 1., 'l2': 1.8, 'l3': 3., 'foule_loin': .7, 'foule_pres': 2.2, 'collines': .7, 'coteau': 1., 'cerf': 0, 'verre': .5, 'croix': .5, 'lucarne': .5, 'halos': 0, 'route': 1., 'rayons': .2, 'anneaux': 0, 'envol19': 0, 'arbre': 1.7, 'fauteuil': 2.2, 'miroirs': 1.,
        'table': 1.1, 'devant': 1.7, 'derriere': 1.2, 'passant': 1.8, 'gens': 1.4, 'foin': 2., 'roseaux': 2., 'berge': 1.6, 'nenuphars': 1.4, 'rides': .9, 'lames': .8, 'eau': .5, 'foule0': 1.2, 'foule1': 1.8, 'foule2': 2.6, 'halos': 0, 'rais': .5,
        'n72': .5, 'n55': .7, 'n41': .9, 'n30': 1.2, 'n21': 1.7, 'n15': 2.4, 'banc46': .9, 'banc36': 1.1, 'banc28': 1.4, 'banc22': 1.8, 'banc18': 2.3, 'chaise': 1.4, 'lui': 1.1, 'champs': 1., 'oiseau': 1.5, 'queue': 1.4}
VIT = .034                                                                                   # l'avancée de la caméra, la même partout
def prof(nom):
    b = nom.split('~')[0]
    for q in (b, b.rstrip('gd'), re.sub(r'\d+$', '', b)):
        if q in PROF: return PROF[q]
    return 1.
def zc(n, u, nom):
    if n in (11, 15, 22): return 1.                                                    # au 11, la caméra est celle du vol (suite.py)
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
SOL = {4: (540, 206, 96, I), 5: (540, 640, 196, I), 6: (540, 500, 128, I), 7: (540, 560, 170, I), 8: (790, 100, 84, I), 9: (560, 420, 210, VP), 10: (540, 430, 150, I), 11: (760, 300, 104, I), 13: (540, 1010, 118, I), 16: (540, 850, 236, I), 17: (540, 350, 196, I), 23: (540, 500, 128, I), 32: (540, 380, 230, I)}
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
def salle(t): commun.TEMPS.update(u=max(1e-6, t), d=5, t=t); return salon(rampe(1.35, 3.75, t))
def place_miroir(t):
    """La place, telle qu'on la voit dans le miroir : exactement celle du plan 4."""
    return Pile(4, max(-.7, t-DEB[3])).svg()

V3 = [(DEB[2]-.95, 0.), (DEB[2]-.25, 1.75), (DEB[2]+.75, .62), (DEB[2]+2.55, .42), (DEB[3]+.30, .42), (DEB[3]+.85, .034)]   # la vitesse de la caméra : elle ne s'arrête jamais
def chemin3(t):
    """Le chemin parcouru, en logarithme : la somme de la vitesse, adoucie entre deux repères."""
    s = 0.
    for (a, u), (b, v) in zip(V3, V3[1:]):
        f = max(0, min(1, (t-a)/(b-a))); s += (b-a)*(u*f+(v-u)*(f**3-f**4/2))
    return s
def travelling(t):
    """2 → 4 : on avance vers un miroir du mur, la place est dedans, on y entre. Le plan 3 est ce passage."""
    c = DEB[2]; u1 = t-DEB[1]; commun.TEMPS['t'] = t; C3 = Cam(540, 520, 900, 1.45); i = lambda x, y: vient(t, c+x, c+y)
    ov = lambda r: [ou(2, min(u1, c+.9-DEB[1]), *C3(-1.99, 1.72+.62*r*math.sin(q*math.pi/60), 3.2-.62*r*3.2**.25*math.cos(q*math.pi/60)), 'miroirs') for q in range(120)]
    x0, y0 = np.mean(ov(1.), 0); O_ = ov(.96); ry0 = (max(q[1] for q in O_)-min(q[1] for q in O_))/2; S_ = math.exp(chemin3(t)*math.log(3.0*423/ry0)/chemin3(DEB[3]+.85)); m = S_*ry0/423; e = e_(t, c-.65, c+.45); k = e_(t, c-.95, c+.55); X, Y = mix(x0, 540, k), mix(y0, 520, k)
    e_r = lambda R_: ovale(540, 520, R_*m); bord = lambda r, R_: melange(autour(ov(r), S_, (x0, y0), X-x0, Y-y0), e_r(R_), e)
    d = poly3(bord(.96, 336)); sp = m; sp = sp/(1+sp**6)**(1/6); dans = g(f'translate({X*1.-540*sp:.2f} {Y-520*sp:.2f}) scale({sp:.5f})', g(f'translate({1000*(1-i(-.72, .10)):.1f} {-110*(1-e_(t, c+.6, DEB[3]+.5)):.1f})', place_miroir(t)))
    mur = ''
    if m < 2.95: a = Pile(2, min(u1, c+.9-DEB[1]), salle(min(t, c+.9))); a.va('*', k=S_, c=(x0, y0), dx=X-x0, dy=Y-y0); mur = a.svg()
    w = m; G = commun.tour_(autour(ov(.96), S_, (x0, y0), X-x0, Y-y0)); G1 = commun.tour_(autour(ov(1.115), S_, (x0, y0), X-x0, Y-y0)); F0 = commun.tour_(e_r(336)); F1 = commun.dehors(F0, 46*m); G, G1 = mix(G, F0, e), mix(G1, F1, e); d = poly([tuple(q) for q in G])
    return (mur+commun.cadre(G, G1) if w < 3 else '')+clip(d, D([(-20, -20), (1100, -20), (1100, 1400), (-20, 1400)], VS)+dans+commun.biseau(G, G1, 22*m))
def planches29(): return fond(DN)+''.join(bloc(x, 0, 60, 1040, '#130d0a', a=1) for x in range(-20, 1100, 120))+P.halo(540, 520, 540, '#5f8a1c', 5, .05, 1.2)
@raccord(4, .75, .85)                                                                        # le soleil descend vers elle, la place s'enfonce, les lilas poussent
def r4(t, c, A_, B_):
    a, b = Pile(4, t-DEB[3]).ote('soleil'), Pile(5, t-c).ote('soleil'); k = e_(t, c-.7, c+.75); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y))
    a.va('foule_pres', dy=1250*o(-.75, .1)).va('elle foule_loin sol rais', dy=1000*o(-.62, .3)).va('clocher', dy=1000*o(-.52, .4)).va('maisons', dy=1000*o(-.45, .45)).va('nuages', dx=-900*o(-.6, .5)).va('air', op=1-k)
    b.va('sol taches', dy=640*(1-i(-.1, .75))).va('fille elle', dy=640*(1-i(-.1, .75))).va('bas', dy=700*(1-i(.05, .85))).va('air envol', op=k)
    for q, x in enumerate((.0, -.08, -.18, -.28)): b.va(f'l{q}', k=1+7*(1-i(x, x+.85)), c=(540, 640))
    return a.svg('ciel')+b.va('ciel', op=k).svg('ciel')+soleil(4, 5, k)+a.svg('*', 'ciel')+b.svg('*', 'ciel')
def lilas_ouverts(t):
    """5 → 6 : les lilas s'ouvrent sur la clairière ; elle n'a pas bougé."""
    c = DEB[5]; a = Pile(5, t-DEB[4]); o = lambda x, y: part(t, c+x, c+y); k = e_(t, c-.75, c+.6)
    for q, x in enumerate((-.30, -.45, -.6, -.75)): a.va(f'l{q}', k=1+4.6*o(x, x+1.15), c=(540, 640))
    a.va('bas', dy=600*o(-.75, .1)).va('envol air', op=1-k); return a.svg('l* air envol bas')
def suite5a11(t):
    """Plans 6 à 10 : suite.py."""
    commun.TEMPS.update(u=max(1e-6, t-DEB[4]), d=5., t=t)
    if t < DEB[7]-1.03: return Q.scene67(t)+(lilas_ouverts(t) if t < DEB[5]+.62 else '')
    return Q.suite(t)
F11 = arc(390, 474, 738, 812, 30)
@raccord(11, .95, 1.0)                                                                       # on entre par sa fenêtre : les battants s'ouvrent, l'atelier était derrière, lui n'a pas bougé
def r11(t, c, A_, B_):
    u0, u1 = t-DEB[10], t-c; a, b = Pile(11, u0), Pile(12, u1).ote('lui'); f = (t-c+.95)/1.95; k = f*f*(3-2*f); o = lambda x, y: e_(t, c+x, c+y); kz = Q.echelle11(t); M_ = lambda x, y: (Q.FX+(x-Q.FX)*kz, Q.FY+(y-Q.FY)*kz); w = [M_(*q) for q in F11]; x0, y0 = M_(432, 775); zf = kz
    S_ = math.exp(math.log(27.)*k); r = (S_-1)/26; X, Y = mix(x0, 540, r**.75), mix(y0, 690, r**.75); a.va('*', k=S_, c=(x0, y0), dx=X-x0, dy=Y-y0)
    for q, z in (('soleil ciel', .35), ('arbre', 1.3)): a.va(q, k=S_**(z-1), c=(X, Y))
    M0, M1 = (*M_(420, 830), .62*zf), perso(12, u1, 540, Cam(540, 640, 720, 1.5)(0, 0, 3.7)[1], 1.72, 'lui'); si = math.exp(mix(math.log(M0[2]/M1[2]), 0, o(-.8, .98))); ri = (si-M0[2]/M1[2])/(1-M0[2]/M1[2]); hx, hy = X+(M0[0]-x0)*S_, Y+(M0[1]-y0)*S_; q = rampe(0, .30, r); mx, my = mix(hx, mix(M0[0], M1[0], ri), q), mix(hy, mix(M0[1], M1[1], ri), q)
    d = poly3(autour(w, S_, (x0, y0), X-x0, Y-y0)); T_ = f'translate({mx-M1[0]*si:.2f} {my-M1[1]*si:.2f}) scale({si:.5f})'; voile = 1-o(-.62, .15); bx = lambda x: X+(M_(x, 0)[0]-x0)*S_; by = lambda y: Y+(M_(0, y)[1]-y0)*S_
    croix = tr(f'M{bx(432):.1f} {by(700):.1f}V{by(830):.1f}M{bx(380):.1f} {by(776):.1f}H{bx(484):.1f}', '#33200f', 5*S_*zf)
    dedans = b.svg()+D([(-1500, 1385), (2600, 1385), (2600, 4000), (-1500, 4000)], '#1d110b')+(D([(-3000, -3000), (4000, -3000), (4000, 4000), (-3000, 4000)], BL, voile) if voile > .003 else '')+ombre(M1[0], M1[1], 24, 540, 1330, 96, DN, .8*(1-voile))+au(M1[0], M1[1], M1[2], facteur_n(teinte(I, VP, 1-voile), DN))
    return a.svg()+clip(d, fond(BL)+g(T_, dedans)+battants2(croix, bx(390), bx(474), o(-.72, .02), bx(432)))+tr(d, '#33200f', 9*S_*zf)
@raccord(12, .85, .95)                                                                       # ses cerfs-volants s'envolent ; la lucarne s'ouvre et on passe au travers, tout droit ; la lune et lui ne bougent pas
def r12(t, c, A_, B_):
    u0 = t-DEB[11]; a, b = Pile(12, u0), Pile(13, t-c).ote('lui herbe'); k = e_(t, c-.50, c+.95); m = e_(t, c-.85, c+.95); x0, y0 = ou(12, u0, 540, 480, 'verre'); r0 = 142*zc(12, u0, 'verre'); S_ = math.exp(math.log(8.4)*k); T_ = f'translate({x0*(1-S_):.2f} {y0*(1-S_):.2f}) scale({S_:.5f})'
    s0, s1 = (x0, y0, r0), (*ou(13, t-c, 540, 480, 'soleil'), 142*zc(13, t-c, 'soleil')); lx, ly, lr = (mix(u, v, m) for u, v in zip(s0, s1)); H0, H1 = perso(12, u0, 540, 932, 1.72, 'lui'), perso(13, t-c, 540, 932, 1.72, 'lui'); vit = trou([(q[0], q[1]) for q in disque(x0, y0, r0)], '%s')
    lum = 1-e_(t, c-.80, c+.10); a.va('air halo12', op=lum).va('table', dy=1500*part(t, c-.85, c+.05)); o = lambda x: part(t, c+x, c+x+.85)
    piece = trou([(q[0], q[1]) for q in disque(x0, y0, r0)], a.svg('fond halo12 lucarne table'))+a.svg('air'); croix = porte_(a.svg('croix'), x0-r0, e_(t, c-.80, c-.15))
    L_ = a._q('volants')[0][1]; G_ = re.findall(r'<path[^>]*/><g transform="translate\([^)]*\) rotate.*?</g>(?=<path|$)', L_, re.S); Tv = a._q('volants')[0][2] or 'scale(1)'; vols = ''.join(g(f'translate({(-60, 60, -30, 40)[n % 4]*o((-.72, -.62, -.85, -.78)[n % 4]):.1f} {-1500*o((-.72, -.62, -.85, -.78)[n % 4]):.1f})', x) for n, x in enumerate(G_)) if len(G_) == 4 else g(f'translate(0 {-1500*o(-.8):.1f})', L_)
    omb = ombre(H0[0], H0[1], 24*H0[2]/1.72, 540, 1330, 96, DN, .8*(1-e_(t, c-.6, c+.15)))
    return b.svg('ciel fil3')+el(lx, ly, lr, lr, I)+b.svg('colline')+Pile(13, t-c).svg('herbe')+g(T_, piece+(croix if t < c-.15 else ''))+b.svg('fils')+g(Tv, vols)+a.va('pantin', dy=-1500*o(-.70)).svg('pantin')+omb+a.va('air~2', op=lum).svg('air~2')+fig(facteur_n(VP, DN), H0, H1, m)
def hexagramme(r=0.): return [((100 if i % 2 else 100/math.sqrt(3))*math.cos(math.radians(30*i+r)), (100 if i % 2 else 100/math.sqrt(3))*math.sin(math.radians(30*i+r))) for i in range(12)]
def ETOILE4(t): return 585+onde(1.5, 5.2, 20), 640+onde(1.8, 8.4, 18), 1.15, 5+onde(1.3, 7.6, 10)
X13, O13 = (-90, 110, 320, 540, 760, 970, 1170), (1, 5, 6, 0, 3, 4, 2)                          # O13[étoile du 14] : son fil au 13
@raccord(13, .85, .80)                                                                       # on recule : au bout de ses sept fils, il y avait sept étoiles
def r13(t, c, A_, B_):
    u0, u1 = t-DEB[12], t-c; k = e_(t, c-.8, c+.85); a = Pile(13, u0).ote('lui fils'); p0, p1 = perso(13, u0, 540, 932, 1.72, 'lui'), perso(14, u1, 556, 1112, .92, 'lui'); z = p1[2]/p0[2]; H0, H1 = ou(13, u0, *P.MAIN13, 'fils'), ou(14, u1, 560, 1105, 'e'); main = tuple(mix(x, y, k) for x, y in zip(H0, H1)); i = lambda x, y: vient(t, c+x, c+y)
    def fil13(j, L_=1.75):
        """Le fil du 13, prolongé sur sa propre courbe jusqu'à l'étoile qui vole plus haut que l'image."""
        n = O13[j]; commun.TEMPS.update(u=max(1e-6, u0), t=t); P2 = ou(13, u0, X13[n]+onde(1.1, n, 26), -30, 'fils'); w_ = .05*(1 if X13[n] > 540 else -1)+onde(1.6, n*1.3, .018); d_l = math.dist(H0, P2); P1 = ((H0[0]+P2[0])/2+d_l*w_, (H0[1]+P2[1])/2+d_l*w_)
        return tuple(x_+(y_-x_)*L_ for x_, y_ in zip(H0, P1)), tuple((1-L_)**2*x_+2*L_*(1-L_)*y_+L_*L_*z_ for x_, y_, z_ in zip(H0, P1, P2))
    CT = {j: fil13(j)[0] for j in range(7)}; LU = (*ou(13, u0, 540, 480, 'soleil'), 142*zc(13, u0, 'soleil')); CT[4] = ((H0[0]+LU[0])/2, (H0[1]+LU[1])/2)
    def etat(j, x, y, ks, r):
        ex, ey = fil13(j)[1] if j != 4 else LU[:2]; X, Y = ou(14, u1, x, y, 'e'); q = e_(t, c-.8+.035*(j % 4), c+.72+.035*(j % 4)); return mix(ex, X, q), mix(ey, Y, q), ks*zc(14, u1, 'e'), r+(1-q)*(30 if x > 540 else -30)
    b = Pile(14, 0, lambda: (commun.TEMPS.update(u=u1, t=t), etoiles7(None, etat, main, k, CT.get))[1]).ote('lui'); commun.TEMPS.update(u=u1, t=t)
    for q in b.L: q[2] = '' if q[0][0] == 'e' or q[0] == 'halos' else f'translate({FOC[14][0]*(1-zc(14, u1, q[0])):.3f} {FOC[14][1]*(1-zc(14, u1, q[0])):.3f}) scale({zc(14, u1, q[0]):.5f})'
    B13, B14 = [(-20, 1038), (200, 983), (540, 928), (880, 983), (1100, 1038), (1100, 1400), (-20, 1400)], [(-20, 1170), (300, 1140), (560, 1104), (820, 1148), (1100, 1168), (1100, 1400), (-20, 1400)]
    but = [tuple(mix(x, y, k) for x, y in zip(ou(13, u0, *q, 'colline'), ou(14, u1, *w, 'butte')))+((1,) if n > 3 else ()) for n, (q, w) in enumerate(zip(B13, B14))]
    a.va('plaine', dy=300*k).va('maisons', k=mix(1, .75, k), c=(540, 1080), dy=260*e_(t, c-.4, c+.6)).va('nuages', k=mix(1, .7, k), c=(540, 900), op=1-e_(t, c-.1, c+.75)).va('herbe', op=1-e_(t, c+.15, c+.75)); y0h, y1h = ou(13, u0, 540, 928, 'colline')[1], ou(14, u1, 560, 1104, 'butte')[1]; a._q('herbe')[0][2] = f'translate(0 {mix(y0h, y1h, k):.2f}) scale(1 {mix(1, .5, k):.4f}) translate(0 {-y0h:.2f}) '+a._q('herbe')[0][2]; b.pousse('colline', i(-.25, .85), 1160).va('halos nuages fond', op=k)
    (ax, ay, ak, ar), ct = etat(4, *ETOILE4(t)), CT[4]; cote = [(ax+ak*q[0], ay+ak*q[1]) for q in hexagramme(ar)]; mo = e_(t, c-.45, c+.45); F_ = melange(disque(ax, ay, mix(LU[2], 100*ak, e_(t, c-.7, c+.4))), cote, mo); op4 = e_(t, c+.10, c+.50); b.va('e2', op=op4)
    fil4 = tr(f'M{main[0]:.1f} {main[1]:.1f}Q{mix(ct[0], (main[0]+ax)/2, k):.1f} {mix(ct[1], (main[1]+ay)/2, k):.1f} {ax:.1f} {ay:.1f}', teinte(JT[1], '#e9d9a0', k), mix(6, 2.6, k)); lune = p(poly3(F_), teinte(I, JT[1], e_(t, c-.6, c+.2)))
    return a.svg('ciel')+b.svg('fond')+a.svg('nuages')+b.svg('nuages halos')+a.svg('plaine maisons')+g('scale(1)', fil4+lune, 1-e_(t, c+.45, c+.80))+b.svg('e?')+b.svg('colline')+S(but, teinte(DN, '#050403', k))+a.svg('herbe')+fig(facteur_n(teinte(VP, JT[1], k), teinte(DN, '#050403', k), mix(1.5, 2.2, k)), p0, p1, k)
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
def pano(t, a, b, r=.24):
    """Une vitesse égale, avec un départ et une arrivée adoucis : ni coup d'accélérateur, ni coup de frein."""
    f = max(0., min(1., (t-a)/(b-a))); V = 1/(1-r)
    return V*f*f/(2*r) if f < r else V*(f-r/2) if f < 1-r else 1-V*(1-f)**2/(2*r)
@raccord(14, .82, .85)                                                                       # la caméra descend : sous les étoiles, sous la terre, il y a la grange et les enfants
def r14(t, c, A_, B_):
    a, b = Pile(14, t-DEB[13]), Pile(15, t-c); D_ = 1500; k = pano(t, c-.82, c+.85); y = D_*(1-k); a.va('*', dy=-D_*k).va('fond nuages halos', dy=.45*D_*k); b.va('*', dy=y)
    y0_ = y; y = y-190; terre_ = ''.join(S([(-60, y-60-h), (190, y-92-h), (430, y-58-h), (700, y-96-h), (930, y-62-h), (1140, y-88-h), (1140, y+90, 1), (-60, y+90, 1)], cc) for h, cc in ((70, '#120d06'), (30, '#0d0905'), (0, '#080604')))
    return a.svg()+clip(f'M-10 {y+60:.1f}H1090V3400H-10Z', fond(DN)+b.svg())+terre_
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
    a, b = Pile(17, t-DEB[16]).ote('lui soleil'), Pile(18, t-c).ote('lui'); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y)); k = e_(t, c-.8, c+.7); m = e_(t, c-.75, c+.15); yb = Cam(540, 640, 780, 1.5)(0, 0, 4.6)[1]; q = 0.
    L0, L1 = perso(17, t-DEB[16], 524, 1108, 1.55, 'lui'), perso(18, t-c, 540, 1110, 2.5, 'lui'); B2 = [ou(18, t-c, *w, 'feu') for w in arc18()]; s0 = SOL[17]; D0 = disque(mix(s0[0], 540, m), mix(s0[1], 640, m), mix(s0[2], 250, m)); F_ = melange(D0, B2, e_(t, c-.35, c+.35)); d = poly3(F_)
    a.va('p0 p1 p2 p3', dy=1150*o(-.85, .2)).va('nuages', dx=1100*o(-.8, .3)).va('air', op=1-m).va('arbres', dy=520*o(-.6, .35)).va('collines coteau herbe lanterne lueur', dy=560*o(-.5, .6)); g_mur = P.assembler(b.par('mur', lambda s: P.assembler(s, e_(t, c-.62, c+.62), 540, 660)).svg('mur'), 1, 0, 0)
    commun.TEMPS.update(u=max(1e-6, t-c), d=d_(18), t=t); feu = g(b._q('feu')[0][2] or 'scale(1)', P.feu18(yb, 0., 1.)); ch = e_(t, c-.65, c-.05); br = e_(t, c-.1, c+.3); teinte_ = teinte(I, P.LUNE18, ch); cadre = (e_(t, c-.30, c+.25)); f0 = g(f'translate(0 {130*(1-i(-.38, .5)):.1f})', g(b._q('fond')[0][2] or 'scale(1)', clip(f'M-60 {yb:.1f}H1140V1500H-60Z', b._q('fond')[0][1])))
    b.va('atre', dy=460*(1-i(-.35, .6))).va('manteau', dy=-330*(1-i(-.1, .8))).par('derriere devant', lambda s: P.eclore(s, e_(t, c-.15, c+.98))).va('derriere devant', k=1+.8*(1-i(-.1, .95)), c=(540, 900)).va('lueur air', op=e_(t, c+.05, c+.9)); haut = g(b._q('fond')[0][2] or 'scale(1)', b._q('fond')[0][1], e_(t, c+.35, c+.75))
    return a.svg('ciel nuages')+clip(f'M-10 -10H1090V{yb:.1f}H-10Z', haut)+g_mur+b.svg('lueur')+a.svg('air')+p(d, teinte_)+(clip(d, g('scale(1)', feu, e_(t, c+.12, c+.32))) if t > c+.12 else '')+(tr(d, '#120a07', 44*cadre)+tr(d, '#6b3813', 26*cadre)+tr(d, AC, 6*cadre) if cadre > .01 else '')+a.svg('p*')+a.svg('arbres')+f0+b.svg('atre manteau etincelles')+b.svg('derriere')+a.svg('collines coteau lueur herbe lanterne')\
        +ombre(mix(L0[0], L1[0], k), mix(L0[1], L1[1], k), 30, 540, 1400, 90, DN, .82*k)+au(mix(L0[0], L1[0], k), mix(L0[1], L1[1], k), mix(L0[2], L1[2], k), ludo_n(BL, DN))+b.svg('devant air')
def tete19(b):
    """La tête de dos : son liseré, puis le noir, dans la même caméra."""
    T_ = next(q[2] for q in b.L if q[0] == 'tete') or 'scale(1)'; return b.svg('tete')+commun.g(T_, p(TD, DN)+D([(-30, 1390), (1110, 1390), (1110, 5200), (-30, 5200)], DN)+oreilles(DN))
TD = re.search(r'd="([^"]+)"', tete_dos(N)).group(1)
@raccord(18, .95, .95)                                                                       # un seul mouvement vers sa nuque ; le feu tombe, et le sous-bois pousse dans sa tête
def r18(t, c, A_, B_):
    f = (t-c+.95)/1.45; f = max(0, min(1, f)); k = f*f*(3-2*f); a, b = Pile(18, t-DEB[17]).ote('lui'), Pile(19, t-c); L0 = perso(18, t-DEB[17], 540, 1110, 2.5, 'lui'); L1 = perso(19, t-c, P.X19, P.Y19, P.K19, 'tete'); K_ = math.exp(mix(math.log(L0[2]), math.log(L1[2]), k)); r = (K_-L0[2])/(L1[2]-L0[2]); X = mix(L0[0], L1[0], r); h0, h1 = L0[1]-128*L0[2], L1[1]-128*L1[2]; hy = mix(h0, h1, r**.6); Y = hy+128*K_
    z = K_/L0[2]; am = mix(2.2, P.A19, k); yb = Cam(540, 640, 780, 1.5)(0, 0, 4.6)[1]; feu = 1-e_(t, c-.36, c+.12); q = e_(t, c-.05, c+.95)
    commun.TEMPS.update(u=t-DEB[17], d=d_(18), t=t); ancien = b_feu(a, yb, feu); a.va('*', k=z**.72, c=(L0[0], h0), dx=X-L0[0], dy=hy-h0).va('derriere devant etincelles', k=z**.35, c=(X, hy)).va('derriere devant etincelles air lueur', op=1-e_(t, c-.32, c+.2)); commun.TEMPS.update(u=max(1e-6, t-c), d=d_(19), t=t)
    an = lueur19(b, X, hy, e_(t, c-.40, c+.02), e_(t, c-.62, c+.32)); k9 = L1[2]/P.K19
    return a.svg('*', 'devant air')+an+a.svg('devant air')+ombre(X, Y, 30*z, X, Y+290*z, 90*z, DN, .82)*(k < .8)+P.dos19(X, Y, K_, teinte(BL, V, k), am, mix(3.75, 6*k9, k))+(P.tete19(X, Y, K_, am, foret_en(X, hy, k9*(K_/L1[2])**.6, q)) if q > 0 else '')+b.va('envol air', op=q).svg('envol air')
def lueur19(q, X, hy, noir, v):
    """Le feu s'éteint, puis une lueur verte monte de derrière sa tête (v : 0 à 1)."""
    return (g('scale(1)', q.svg('fond'), noir) if noir > .003 else '')+(g(f'translate({X:.2f} {hy:.2f}) scale({v:.4f}) translate(-540 -480)', q.svg('anneaux')) if v > .01 else '')
def foret_en(X, hy, z, q): return g(f'translate({X-540*z:.2f} {hy-480*z:.2f}) scale({z:.5f})', P.foret19(q))
def b_feu(a, yb, q):
    """Le feu du 18, plus ou moins haut."""
    a.par('feu', lambda s: re.sub(r'(<g clip-path="[^"]*">)(.*)(</g>)(?=<path)', lambda m: m[1]+P.feu18(yb, q)+m[3], s, count=1, flags=re.S)); return a
def K20(u): return rampe(0, 1.6, u)
SY22 = Cam(540, 560, 860, 1.75)(0, 0, 3.2-.16)[1]
# ------------------------------------------------------------ 19 à 25 : elle reste au milieu ; le monde change autour d'elle
T0 = DEB[18]+.95                                                                             # l'entrée dans la tête de Ludo
C2, C3 = DEB[21], DEB[22]                                                                    # la chambre ; le retour au bois
A24, A25 = arc(318, 762, 170, 852, 250), arc(190, 890, 128, 1010, 122)
PIED = (540, 1055)                                                                           # où sont ses pieds, dès le 21
def R_01(t, a, b): return rampe(a, b, t)
def doux5(t, a, b): q = max(0., min(1., (t-a)/(b-a))); return q*q*q*(q*(6*q-15)+10)
def marche_m(t):
    """Elle marche du souvenir jusqu'au café, d'un même pas ; elle ne s'arrête que pour s'asseoir au bord du lit."""
    return R_01(t, 41.6, 41.9)-R_01(t, C2-.42, C2-.04)+R_01(t, C3+1.04, C3+1.50)-R_01(t, DEB[25]+.10, DEB[25]+.45)
def assise(t): d = lambda a, b: (lambda q: q*q*(3-2*q))(max(0., min(1., (t-a)/(b-a)))); return d(C2+.52, C2+1.50)-d(C3-.42, C3+.42)
TS = math.radians(126)                                                                       # assise de trois quarts : on voit les genoux et la nuque penchée
def tour(t):
    """Elle se retourne aux deux tiers pour s'asseoir au bord du lit, et revient par le même chemin pour repartir."""
    from marche import demi_tour
    a, b = max(0., min(1., (t-C2+.16)/.80)), max(0., min(1., (t-C3-.34)/.80))
    if 0 < a < 1: return demi_tour(a, TS)
    if 0 < b < 1: q = demi_tour(b, TS); return (TS-q[0], TS-q[1], TS-q[2], q[3], q[4])
    return (TS, TS, TS, 0, 0) if a >= 1 and b <= 0 else None
def age(t):
    """Son âge, du 19 au 24 : l'enfant du souvenir, celle qui revient, l'enfant pour lui, la femme de nouveau."""
    d = lambda a, b: max(0., min(1., (t-a)/(b-a))); s = lambda q: q*q*(3-2*q); return s(d(DEB[20]-.45, DEB[20]+1.05))-s(d(C3+.55, C3+2.05))+s(d(DEB[23]-.15, DEB[23]+1.45))
PAS_M = 41/138*1.65                                                                          # la longueur d'un pas, en mètres
_T = np.arange(40., 62., 1/240); _D = np.cumsum([marche_m(x)*PAS_M*commun.CAD*mix(.86, 1, age(x))/240 for x in _T]); _C = np.cumsum([(1.12 if x < DEB[18] else marche_m(x)*mix(.86/.742, 1, age(x)))*commun.CAD/2/240 for x in _T])   # l'enfant fait des pas plus courts, un peu plus vifs
def chemin_fait(t): return float(np.interp(t, _T, _D))
CP = 892.                                                                                    # la perspective du sol : à z mètres, il est à 800+CP/z
def cycle(t): return float(np.interp(t, _T, _C))
def recul(t): return 7.4-3.9*pano(t, T0+.2, DEB[20]+1.5, .25)                                # à quelle distance on la suit
def cam(t): return chemin_fait(t)-recul(t)+7.4
def pose(t):
    """Où sont ses pieds et sa hauteur : une seule courbe, du 19 au 24."""
    k = 3.5/recul(t); return mix(302, 407, age(t))*k, 800+255*k
def lila21(x, y, h, lum=I, corps=None, m=0., age=1., a_=0., r_=None, vue=(86, 293)): return au(x, y, h/138, commun.lila_age(age, lum, corps, .12, m, a_, r_, cycle(commun.TEMPS.get('t') or 50.), vue))
def elle21(t, lum=0.): h, y = pose(t); return lila21(540, y, h, teinte(I, BL, lum), None, marche_m(t), age(t), assise(t), tour(t))
def ombre_enfant(x, y, h, op=.72, m=0.):
    """Son ombre, couchée vers nous. Quoi qu'elle soit devenue, c'est celle de la petite fille ; elle marche avec elle."""
    k = h/138; s = commun.lila_age(0., VX, VX, .1, m, 0, None, cycle(commun.TEMPS.get('t') or 50.)); s = re.sub(r'(fill|stroke)="(?!none)#[^"]*"', lambda q: f'{q[1]}="{VX}"', s); return g(f'translate({x:.2f} {y+2:.2f}) scale({k:.4f} {-k*.98:.4f})', s, op)
Z23 = 5.0                                                                                    # le panier, posé au bord du chemin : on le voit venir, puis on le dépasse
def panier21(t, op=1.):
    z = Z23-(cam(t)-cam(C3+.3)); s = CP/max(.5, z)
    if s > 720 or op < .004: return ''
    e = s/255; x, y = 540-150*e, 800+s; return g('scale(1)', ombre(x, y, 38*e, x-14*e, y+270*e, 62*e, VX, .6)+au(x, y, .82*e, P.panier7()), op)
def ton(s, T=((20, '#a4c247'), (34, '#5f8a1c'), (60, '#3f7315'), (110, VS), (210, VN), (360, VX), (600, DN))):
    """La couleur d'un arbre selon la distance : clair au loin, noir tout près."""
    for (a, c), (b, d) in zip(T, T[1:]):
        if s < b: return teinte(c, d, max(0, (s-a)/(b-a)))
    return DN
_RA = random.Random(12)
RANGEES = [(1.7+4.7*i+_RA.uniform(-.4, .4), [[_RA.uniform(-1, 1) for _ in range(8)] for _ in (0, 1)]) for i in range(12)]
TACHES = [(_RA.uniform(0, 15), max(-1.7, min(1.7, _RA.gauss(0, .55))), _RA.uniform(.6, 1.5), _RA.uniform(.55, .95)) for _ in range(230)]
TOUFFES = [(_RA.uniform(0, 14), _RA.choice((-1, 1))*_RA.uniform(.62, 2.6), _RA.uniform(.6, 1.3), _RA.randrange(4), _RA.uniform(-1, 1)) for _ in range(170)]
FEUILLES = [(_RA.random(), _RA.uniform(math.pi*.97, math.pi*2.03), _RA.uniform(.75, 1.3), _RA.uniform(0, 360), _RA.randrange(9), _RA.randrange(3), _RA.random()) for _ in range(330)]
F_ETE, F_AUT = P.VTV, (I, BL, VP, AC, V, BL, '#c98a3c', VP, '#a8a03a')
def rangee(s, R2, q):
    """Deux ou trois arbres de chaque côté du chemin, leur talus et son herbe, à la distance s (le sol y est à 800+s). q : ils rentrent en terre."""
    c = ton(s); yb = 800+s; o = ''; nais = R_01(s, 29, 44); w = (6+.30*s)*nais; d = 108+1.45*s; L0 = 80+.35*s; av = .32*(1-R_01(s, 30, 330)); e = rampe(av, av+.56, q)
    if e >= .999 or w < .4: return ''
    for z, r in zip((-1, 1), R2):
        t_ = ''
        for j in range(3):
            x = 540+z*(d+j*w*3.3+r[j]*.16*s); L = z*L0
            if abs(x-540)-w*1.1 > 575: continue
            t_ += S([(x-w*.9, yb+.05*s, 1), (x-w*.5, yb-w), (x-w*.42, 560), (x-w*.4-L*.3, 180), (x-w*.5-L, -40, 1), (x+w*.5-L, -40, 1), (x+w*.4-L*.3, 180), (x+w*.42, 560), (x+w*.55, yb-w), (x+w, yb+.05*s, 1)], c)
            t_ += tr(f'M{x-z*w*.46:.1f} {yb-w*1.2:.1f}Q{x-z*w*.36:.1f} 560 {x-z*w*.40-L*.32:.1f} 180', teinte(VP, '#5f8a1c', R_01(s, 30, 300)), max(1, .02*w+2.2*nais))
            for f in (-.16, .02, .2): t_ += tr(f'M{x+z*w*(f+.05):.1f} {mix(300, 420, .5+.5*r[j+3]):.1f}Q{x+z*w*f:.1f} 600 {x+z*w*f:.1f} {yb-w*1.3:.1f}', teinte(c, DN, .4), max(.8, .035*w))
        if e > 0 and t_: t_ = clip(f'M-3000 -3000H4000V{yb+.05*s:.1f}H-3000Z', g(f'translate(0 {(yb+60)*e:.1f})', t_))
        X = lambda v: 540+z*v; b = S([(X(560), yb-.14*s, 1), (X(d*1.15), yb-.03*s), (X(d*.75), yb+.14*s), (X(d*1.1), yb+.47*s), (X(560), yb+.68*s, 1)], ton(s*.72)) if d*.75 < 560 else ''
        o += t_+(g(f'translate({z*700*e:.1f} 0)', b) if e > 0 else b)
    return o
def foret(dz, k=0., q=0., fond_='', formes='', milieu='', astre=True):
    """Le sous-bois sans fin, où l'on a avancé de dz mètres. k : 0, l'été de leurs dix ans ; 1, les feuilles d'après.
    q : il s'en va, les arbres rentrent en terre, le feuillage se referme ; derrière, fond_ prend sa place, puis formes (la lumière) et milieu."""
    L = dict(foret_fixe(False)); T_ = lambda z: f'translate({540*(1-z):.2f} {800*(1-z):.2f}) scale({z:.5f})'; s = L['ciel']+(el(540, 500, 128, 128, I) if astre and q <= 0 else '')+g(T_(1.27), L['sol'])
    if q < .5:                                                               # l'herbe de chaque côté
        for z0, x, h, cc, pe in sorted(((z0-dz) % 14+1.3, *r) for z0, *r in TOUFFES)[::-1]:
            u = CP/z0; X, Y, H_ = 540+x*u*1.02+(70 if x > 0 else -70)*.5, 800+u, .20*u*h*R_01(z0, 15.3, 13)*(1-2*q)
            if -40 < X < 1120 and Y < 1400 and H_ > 1: s += tr(''.join(f'M{X+j*H_*.22:.1f} {Y:.1f}q{pe*H_*.1:.1f} {-H_*.6:.1f} {(j+pe)*H_*.24:.1f} {-H_*(1-.12*abs(j)):.1f}' for j in (-1.5, -.5, .5, 1.5)), ('#2f6414', '#4d7a18', '#1c4a0f', '#5f8a1c')[cc], max(1, .06*H_))
    s += fond_+formes; g0 = 1-R_01(q, 0, .55)
    if g0 > 0:
        for z0, x, r, op in TACHES:
            z = (z0-dz) % 15+1.45; u = CP/z; X, Y = 540+x*u*.62, 800+u
            if Y < 1400: r_ = .125*u*r*g0*R_01(z, 16.45, 14); s += el(X, Y, r_, r_*.30, (I, VP, V)[min(2, int(abs(x)*1.6))], op=op)
    if q > 0 and milieu: s += milieu
    for f, a, r, ro, i9, i3, od in FEUILLES:                                 # le feuillage s'ouvre autour du soleil et passe au-dessus de nous
        u = (f+.075*dz) % 1; R_ = 150*4.6**u; n = i9 if u > .36 else i3; T9 = teinte(F_ETE[n % len(F_ETE)], F_AUT[n], k); v = R_01(u, 0, .10)*(1-R_01(q, .45*od, .45*od+.25) if q > 0 else 1)
        x, y = 540+R_*math.cos(a)*1.05, 500+R_*math.sin(a)
        if v > .01 and -40 < x < 1120 and y > -40: s += P.feuille(x, y, 24*r*(.72+.75*u)*v, ro, T9, .95)
    per = 12*4.7
    for z, R2 in sorted((((z0-dz) % per, R2) for z0, R2 in RANGEES), key=lambda w: -w[0]):
        if 1.75 < z < 31: s += rangee(CP/z, R2, q)
    a_ = 1-R_01(q, 0, .5)
    if a_ > .003: s += g('scale(1)', L['air']+L['poussiere'], a_)
    commun.TEMPS.update(u=commun.TEMPS.get('t')); return s+(g('scale(1)', envol(7, 43, (VP, AC, I) if k > .5 else (V, VP, I), 150, 250, 1100, (14, 26)), 1-R_01(q, .1, .6)) if q < .6 else '')
@functools.lru_cache(4)
def foret_fixe(auburn):
    s = dict(commun.TEMPS); commun.TEMPS.clear(); commun.TEMPS.update(u=None, d=1.); L = couches(bois(500, '', near=0)); commun.TEMPS.clear(); commun.TEMPS.update(s); return L
def foret_tete(q):
    """Le même sous-bois, qui pousse dans sa tête : le soleil d'abord, puis les arbres, les feuilles, et elle, qui marche déjà."""
    t = commun.TEMPS.get('t') or DEB[18]+1.2; h, y = pose(t); m = foret(cam(t), 0., 1-q if q < 1 else 0., astre=q >= 1); fi = ombre(540, y, 14*h/204, 540, y+1.5*h, 26*h/204, VX, .7)+elle21(t)
    if q < 1:
        v = rampe(.45, .95, q); m += P.pousse(fi, v, y); m = clip(rond(540, 500, max(.5, 1100*rampe(0, .75, q))), m)+el(540, 500, 128*rampe(0, .35, q), 128*rampe(0, .35, q), I)
    else: m += fi
    return g('translate(97 40) scale(.82)', m)
def chemin21(): return [(540+(x-540)*1.27, 800+(y-800)*1.27) for x, y in ((470, 800), (610, 800), (700, 1000), (930, 1400), (150, 1400), (380, 1000))]
def elle(t):
    commun.TEMPS.update(u=max(1e-6, t-DEB[18]), d=3., t=t); aut = R_01(t, DEB[20]-.2, DEB[20]+1.0) if t < C2+1.2 else 0.; dz = cam(t)
    if t > DEB[23]+2.2: return rue(t)
    if t < C2-1.45: return tete_de_ludo(t, dz, aut)
    q = R_01(t, C2-1.45, C2+.12)-R_01(t, C3-.18, C3+1.35); s = chambre(t, dz, aut, q); g_ = R_01(t, C3+.95, C3+1.6); h, y = pose(t)       # sous ses pieds : son ombre, puis celle de l'enfant qu'elle est restée
    if g_ < 1: r = R_01(t, C2-1.45, C2+.12); s += ombre(540, y, mix(14*h/204, 34, r), 540, mix(y+1.5*h, 1400, r), mix(26*h/204, 74, r), teinte(VX, '#33180d', q), mix(.7, .8, r)*(1-g_))
    if g_ > 0: s += ombre_enfant(540, y, 302, .72*g_, marche_m(t))
    dev = Z23-(cam(t)-cam(C3+.3)) < recul(t); pa = panier21(t, R_01(t, C3+.25, C3+.85)) if t > C3 else ''
    return s+(pa+elle21(t, q) if not dev else elle21(t, q)+pa)
def tete_de_ludo(t, dz, aut):
    """19 → 21 : on entre dans sa tête, d'un pas égal ; le souvenir devient le monde, et elle marche devant nous."""
    a = Pile(19, min(t, T0+.01)-DEB[18]); L0 = perso(19, min(t, T0+.01)-DEB[18], P.X19, P.Y19, P.K19, 'tete'); commun.TEMPS.update(t=t); h, y = pose(t); K_ = L0[2]*math.exp(2.0*pano(t, T0, DEB[19]+1.35, .30)); hy = mix(L0[1]-128*L0[2], 500, min(1, (K_-L0[2])/60)); Y = hy+128*K_; q = R_01(math.log(K_/L0[2]), 0, 1.2); z = mix(.82*L0[2]/P.K19, 1, q); cx, cy = mix(L0[0]+(97+540*.82-540)*L0[2]/P.K19, 540, q), mix(hy+(40+500*.82-480)*L0[2]/P.K19, 500, q)
    monde = foret(dz, aut)+ombre(540, y, 14*h/204, 540, y+1.5*h, 26*h/204, VX, .7)+elle21(t); monde = g(f'translate({cx-540*z:.2f} {cy-500*z:.2f}) scale({z:.5f})', monde) if z < .9999 else monde
    if K_ > L0[2]*7.0: return monde
    return a.svg('fond anneaux')+P.dos19(L0[0], Y, K_, V, P.A19*L0[2]/K_, 6*L0[2]/P.K19)+P.tete19(L0[0], Y, K_, P.A19*L0[2]/K_, monde)
def pan(F0, F1, k, r):
    """Un rectangle aux coins ronds, entre deux rectangles : le rond du soleil devient le mur éclairé."""
    x0, y0, x1, y1 = (mix(a, b, k) for a, b in zip(F0, F1)); r = max(.01, r*(1-k)); r = min(r, (x1-x0)/2, (y1-y0)/2); return f'M{x0+r:.1f} {y0:.1f}H{x1-r:.1f}A{r:.1f} {r:.1f} 0 0 1 {x1:.1f} {y0+r:.1f}V{y1-r:.1f}A{r:.1f} {r:.1f} 0 0 1 {x1-r:.1f} {y1:.1f}H{x0+r:.1f}A{r:.1f} {r:.1f} 0 0 1 {x0:.1f} {y1-r:.1f}V{y0+r:.1f}A{r:.1f} {r:.1f} 0 0 1 {x0+r:.1f} {y0:.1f}Z'
def chambre(t, dz, aut, q):
    """21 ↔ 22 ↔ 23. q : 0, le bois ; 1, la chambre. Les arbres rentrent en terre, le mur était derrière ; le soleil devient le mur éclairé, le chemin la lumière au sol ; le lit monte derrière elle, elle s'y assoit."""
    if q <= .0005: return foret(dz, aut)
    b = Pile(22, t-C2).ote('elle'); b.va('ombre ombre_sol', op=1-R_01(t, C3-.16, C3+.28))
    commun.TEMPS.update(u=max(1e-6, t-DEB[18]), t=t); m = mur22(); k = rampe(.10, .80, q); F_ = pan((412, 372, 668, 628), (m[0][0], m[0][1], m[2][0], m[2][1]), k, 128)
    sol_ = [(307, 894), (773, 894), (846, 1000), (1127, 1408), (-47, 1408), (234, 1000)]; ch = [tuple(mix(x_, w_, k) for x_, w_ in zip(x, w)) for x, w in zip(chemin21(), sol_)]; fin = rampe(.72, 1, q)
    if q >= .9995: return b.svg('fond lumiere')+clip(poly(m), b.svg('ombre'))+b.svg('ombre_sol cadre lit air')
    lit = g('scale(1)', b.svg('lumiere'), fin)+clip(poly(m), b.svg('ombre'))+g('scale(1)', b.svg('ombre_sol cadre'), fin)
    for w in b._q('lit'): lit += P.pousse(w[1], rampe(.62, .98, q), 960)
    formes = (D(ch, teinte('#4d7a18', BL, rampe(.1, .8, q)), (1-fin)*rampe(0, .2, q)) if fin < 1 else '')+p(F_, teinte(I, BL, rampe(.2, .9, q)))
    return foret(dz, aut, q, g('scale(1)', b.svg('fond'), rampe(.04, .50, q)), formes, lit)+(g('scale(1)', b.svg('air'), fin) if fin > .003 else '')
def rue(t):
    """24 → 25 : on recule, on la regardait d'une fenêtre. Le bois devient la rue ; elle, au milieu, s'en va."""
    c = DEB[24]; u1 = t-c; a0, a1 = c-.85, c+.70
    if t >= a1: return Pile(25, u1).svg()
    commun.TEMPS.update(u=max(1e-6, u1), d=d_(25), t=t); k = pano(t, a0, a1, .30); q = R_01(t, c-.75, c+.45); b = Pile(25, u1, lambda: P.p25(0, None, .9*(1-rampe(.15, .95, k)))); S_ = math.exp(math.log(3.7)*(1-k)); C_ = (540, 600); T_ = f'translate({C_[0]*(1-S_):.2f} {C_[1]*(1-S_):.2f}) scale({S_:.5f})'
    v5 = P.vue25(0); z5 = b._q('vue')[0][2] or 'scale(1)'; x1, y1, kk = P.pos25(u1); X1, Y1, K1 = perso(25, u1, x1, y1, kk, 'vue'); h = math.exp(mix(math.log(407), math.log(K1*138), k)); y = mix(PIED[1], Y1, (h-407)/(K1*138-407) if k > 0 else 0)
    au_sol = lambda s_, Y: f'translate({540*(1-s_):.2f} {y-Y*s_:.2f}) scale({s_:.5f})'; sb, sr = h/407, h/(K1*138)          # le bois et la rue sont tous les deux calés sous ses pieds, à sa taille : elle ne glisse sur aucun des deux
    m1 = ou(25, u1, 540, 330, 'vue'); m1 = (540, y+(m1[1]-Y1)*sr, 78*zc(25, u1, 'vue')*sr); m0 = (540, y+(500-PIED[1])*sb, 128*sb); lune = [mix(x, w, rampe(.1, .95, q)) for x, w in zip(m0, m1)]
    bois_ = g(au_sol(sb, PIED[1]), D([(-1500, -1500), (2600, -1500), (2600, 3000), (-1500, 3000)], '#1c4a0f')+foret(cam(t), astre=False)); rue_ = g(au_sol(sr, Y1), g(z5, v5[0]+''.join(v5[2:]))); dv = rampe(.10, .80, q)
    d = poly3(autour([ou(25, u1, *w, 'vue') for w in A25], S_, C_)); n = rampe(0, .8, q)
    vue = bois_+g('scale(1)', rue_, dv)+p(poly3(disque(*lune)), I)+(ombre_enfant(540, y, 302*h/407, .72*(1-n), 1.) if n < 1 else '')+ombre(540, y, 13*h/207, 540, y+170*h/207, 28*h/207, VX, .85*n)+panier21(t, 1-rampe(0, .45, q))+lila21(540, y, h, I, None, marche_m(t), vue=(mix(86, 200, k), mix(293, 500, k)))
    return clip(d, vue)+g(T_, trou([ou(25, u1, *w_, 'vue') for w_ in A25], b.svg('fond'))+clip(poly3([ou(25, u1, *w_, 'vue') for w_ in A25]), b.svg('voilage'))+b.svg('cadre gens*'))
def cafe(t):
    """25 → 26 : la même fenêtre, les mêmes voisins, qui se penchent sur elle. La rue devient le café où on l'a vue ; deux officiers viennent l'encadrer."""
    c = DEB[25]; u0, u1 = t-DEB[24], t-c; k = pano(t, c-1.42, c+.12, .30); q = R_01(t, c-.42, c+.42); of = 1-(1-max(0, min(1, (t-c+.10)/.95)))**2.2
    commun.TEMPS.update(u=max(1e-6, u0), d=d_(25), t=t); z5 = Pile(25, u0, lambda: P.p25(0, '')); T5 = z5._q('voilage')[0][2] or 'scale(1)'; v5 = P.vue25(0); x0, y0, k0 = P.pos25(u0); G0 = perso(25, u0, x0, y0, k0, 'vue')
    commun.TEMPS.update(u=max(1e-6, u1), d=d_(26), t=t); v6 = P.vue26(of, 0); z6 = zc(25, u0, 'vue'); T6 = z5._q('voilage')[0][2] or 'scale(1)'
    h0, h1 = G0[2]*138, 2.76*138*z6; h = math.exp(mix(math.log(h0), math.log(h1), k)); Y6 = FOC[25][1]+(1045-FOC[25][1])*z6; y = mix(G0[1], Y6, (h-h0)/(h1-h0)); S_ = h/h0; zr = f'translate({540*(1-S_):.2f} {y-G0[1]*S_:.2f}) scale({S_:.5f})'      # la rue grandit avec elle, calée sous ses pieds
    d = poly3([ou(25, u0, *w, 'vue') for w in A25]); m = 1-R_01(t, c-1.0, c-.45); vue = (g(zr, g(T5, ''.join(v5))) if q < 1 else '')+g(T6, g('scale(1)', v6[0], q)+v6[1])+ombre(540, y, 13*h/207, 540, y+170*h/207, 28*h/207, VX, .85*(1-q))+lila21(540, y, h, I, None, marche_m(t), vue=(200, 500))+g(T6, g(f'translate(0 {330*(1-R_01(t, c-.45, c+.35)):.1f})', v6[3]))
    ouv = R_01(t, c-.5, c+.6); f = Pile(25, u0, lambda: P.p25(0, '', ouv)); return f.svg('fond')+clip(d, vue+f.svg('voilage'))+f.svg('cadre gens*')
@raccord(26, .85, .87)                                                                       # on baisse les yeux : des pavés du café à ceux de la place
def r26(t, c, A_, B_):
    a, b = Pile(26, t-DEB[25]), Pile(27, t-c); k = pano(t, c-.85, c+.85); D_ = 1520; i = lambda x, y: vient(t, c+x, c+y); a = g(f'translate(0 {-D_*k:.2f})', cafe(t)); b.va('fond faisceau elle', dy=D_*(1-k))
    for j, w in enumerate((8, 36, 62, 88, 115, 141, 168, 192, -14)): q = 1-i(-.05+.03*j, .7+.02*j); b.va(f'o{j}', dx=900*q*math.cos(math.radians(w)), dy=1050*q*max(.25, math.sin(math.radians(w)))+D_*(1-k)*.4)
    y = D_*(1-k); nuit = ''.join(S([(-60, y-40-h), (200, y-70-h), (540, y-36-h), (880, y-74-h), (1140, y-40-h), (1140, y+130), (-60, y+130)], cc, op) for h, cc, op in ((66, '#0d280a', .45), (34, '#0d280a', .7), (4, '#0d280a', 1)))
    return b.svg('fond')+a+nuit+clip(f'M-10 {y+60:.1f}H1090V2800H-10Z', b.svg('fond'))+b.svg('faisceau elle o*')
def drap28(F_, u, c1='#d5dca0', pli=.35):
    """Un drap de forme quelconque, avec ses plis."""
    X = [q[0] for q in F_]; Y = [q[1] for q in F_]; x0, x1, y0, y1 = min(X), max(X), min(Y), max(Y); w = x1-x0; R = random.Random(4); s = ''
    for n, op in ((7, .35), (8, pli-.35)):                                       # ses plis ; quelques-uns de plus quand il est tout près
        for j in range(n if op > .01 else 0): x = x0+w*(j+R.uniform(.25, .75))/n+.02*w*math.sin(1.8*u+j); s += D([(x, y0), (x+.03*w, (y0+y1)/2), (x-.02*w, y1), (x+.06*w, y1), (x+.08*w, (y0+y1)/2)], I if j % 2 and n == 7 else teinte(c1, DN, .22), op)
    d = poly([tuple(q) for q in F_]); return p(d, c1)+clip(d, halo((x0+x1)/2+.02*w, mix(y0, y1, .37), .66*w, I, 5, .22)+s)
@raccord(27, .90, .95)                                                                       # la foule s'en va ; on relève les yeux de la place, et c'est un jardin, six semaines plus tard
def r27(t, c, A_, B_):
    u = t-c; a = Pile(27, t-DEB[26]); k = pano(t, c-.90, c+.95); D_ = 1500; y = -D_*(1-k)
    for j, w in enumerate((8, 36, 62, 88, 115, 141, 168, 192, -14)): q = e_(t, c-.90+.03*j, c-.05+.03*j); a.va(f'o{j}', dx=560*q*math.cos(math.radians(w)), dy=560*q*max(.25, math.sin(math.radians(w))))
    a.va('*', dy=D_*k); R = random.Random(6); bord = ''.join(tr(f'M{x:.0f} {y+1400+R.uniform(20, 130):.0f}q{R.uniform(-5, 5):.0f} -{h*.6:.0f} {R.uniform(-14, 14)+onde(1.6, x*.012, 7):.1f} -{h:.0f}', (DN, VX, VS)[i_ % 3], 7) for i_, (x, h) in enumerate((R.uniform(-10, 1090), R.uniform(70, 150)) for _ in range(150)))
    pre = ''.join(S([(-60, y+1330+h), (200, y+1302+h), (520, y+1334+h), (860, y+1300+h), (1140, y+1330+h), (1140, y+1640-h, 1), (-60, y+1640-h, 1)], cc, op) for h, cc, op in ((0, VN, 1), (60, '#0d280a', 1), (120, VX, 1)))
    return a.svg()+clip(f'M-10 -3000H1090V{y+1400:.1f}H-10Z', g(f'translate(0 {y:.2f})', plan28(u)))+pre+bord
def q28(u):
    """Le drap du plan 28, bas ondulant."""
    H_ = [(mix(300, 800, j/8), 300+16*math.sin(math.pi*j/8)) for j in range(9)]; B_ = [(mix(822, 284, j/20), 1010+26*math.sin(j*.75+4+3.1*u)+9*math.sin(j*1.7+5*u)) for j in range(21)]; return [ou(28, u, *q, 'drap') for q in H_+[(810+9*math.sin(2.3*u), 650)]+B_+[(294+9*math.sin(2.3*u+1), 650)]]
def silh28(u):
    x, y = ou(28, u, 552, 1096, 'drap'); return au(x, y, 4.6*zc(28, u, 'drap'), SIL28('#4d5f2c'), 1.3*math.sin(1.2*u))
def SIL28(k): return S([(0, -112), (7, -113), (14, -109), (15.6, -101), (11, -86), (10, -76), (17, -40), (24, 6, 1), (-24, 6, 1), (-17, -40), (-10, -76), (-11, -86), (-15.6, -101), (-14, -109), (-7, -113)], k)+S([(-3.8, -108, 1), (-3.4, -121, 1), (3.4, -121, 1), (3.8, -108, 1)], k)+S([(0, -139), (6.4, -136.6), (8.8, -129), (7.6, -120), (0, -114.6), (-7.6, -120), (-8.8, -129), (-6.4, -136.6)], k)+S([(-8.4, -128), (-10.6, -127), (-9.8, -121.4), (-7.8, -121)], k)+S([(8.4, -128), (10.6, -127), (9.8, -121.4), (7.8, -121)], k)+tr(DUV, k, 1.1)
_r = random.Random(5); DUV = ''.join(f'M{8.4*math.sin(a):.2f} {-129.4-8.6*math.cos(a):.2f}l{_r.uniform(.7, 1.5)*math.sin(a+_r.uniform(-.3, .3)):.2f} {-_r.uniform(.7, 1.5)*math.cos(a+_r.uniform(-.3, .3)):.2f}' for a in [mix(-1.75, 1.75, i/52) for i in range(53)])
def plan28(u):
    commun.TEMPS['t'] = DEB[27]+u
    b = Pile(28, u).ote('drap'); return b.svg('ciel nuages pre draps')+drap28(q28(u), u)+clip(poly([tuple(q) for q in q28(u)]), silh28(u))+b.svg('corde ombre herbes air')
def plan29(t, E=None):
    commun.TEMPS.update(u=max(1e-6, t-DEB[28]), d=d_(29)); return P.p29(E or 1+.014*max(0, t-DEB[28]))
@raccord(28, .80, .85)                                                                       # le drap s'arrondit et devient le miroir ; son ombre devient son reflet
def r28(t, c, A_, B_):
    a = Pile(28, t-DEB[27]).ote('drap'); k = e_(t, c-.7, c+.6); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y)); F_ = melange(q28(t-DEB[27]), ovale(540, 520, 336*(1+.014*max(0, t-c))), k); d = poly([tuple(q) for q in F_]); m = e_(t, c-.05, c+.6)
    a.va('draps', dy=-1200*o(-.7, .15)).va('corde', dy=-520*o(-.75, .0)).va('nuages', dx=-1000*o(-.7, .2)).va('pre', dy=640*o(-.5, .4)).va('herbes ombre', dy=600*o(-.65, .25)).va('air', op=1-k)
    commun.TEMPS.update(u=max(1e-6, t-c), d=d_(29), t=t); L_ = couches(P.p29(1+.014*max(0, t-c))); mur = L_[0][1]; dedans = L_[1][1]; q = i(-.35, .75)
    planches_ = ''.join(D([(x, -20+1420*(1-0)*0-1500*(1-vient(t, c-.6+.022*((j*7) % 19), c+.25+.022*((j*7) % 19)))), (x+60.6, -20-1500*(1-vient(t, c-.6+.022*((j*7) % 19), c+.25+.022*((j*7) % 19)))), (x+60.6, 1400-1500*(1-vient(t, c-.6+.022*((j*7) % 19), c+.25+.022*((j*7) % 19)))), (x, 1400-1500*(1-vient(t, c-.6+.022*((j*7) % 19), c+.25+.022*((j*7) % 19))))], ('#130d0a', DN)[j % 2]) for j, x in enumerate(range(-20, 1100, 60)))
    Ez = 1+.014*max(0, t-c); G0 = commun.tour_(q28(t-DEB[27])); G2, G3 = P.ovale29(); G2 = np.array([540, 520])+(G2-np.array([540, 520]))*Ez; G_ = mix(G0, G2, k); GB = commun.dehors(G_, 46*Ez*rampe(.05, 1, k)); bord = commun.cadre(G_, GB); d = poly([tuple(q_) for q_ in G_]); F_ = [tuple(q_) for q_ in G_]; fin = e_(t, c+.62, c+.82)
    s0 = ou(28, t-DEB[27], 552, 1096, 'drap'); sx, sy = mix(s0[0], 540, k), mix(s0[1], 830, k); sil = au(sx, sy, mix(4.6*zc(28, t-DEB[27], 'drap'), 2.95, k), SIL28(teinte('#4d5f2c', '#0a1d08', k)), 1.3*math.sin(1.2*(t-DEB[27]))*(1-k))
    s = a.svg('ciel nuages pre draps')+planches_+a.svg('corde ombre herbes air')+g(f'translate(0 {640*(1-q):.2f})', TABLE29())+bord+drap28(F_, t, teinte('#d5dca0', VP, k))+clip(d, g('scale(1)', dedans, m)+g('scale(1)', sil, 1-e_(t, c+.1, c+.65))+commun.biseau(G_, GB, 22*k))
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
    X, Y = Cam(540, 640, 620, 1.5)(0, 0, 3.55); f1, l1 = perso(30, t-c, X+40, Y, 1.62), perso(30, t-c, X-44, Y, 1.72); q = i(-.25, .75)
    commun.TEMPS.update(u=u, d=d_(29)); sa = Pile(2, 0, salon(1., 9.)); d = poly(ovale(540, 520, 336*E)); bay = [(ax+ak*x, ay+ak*y) for x, y in arc(407, 673, 366, 692)]; ros = [ou(30, t-c, *w, 'mur') for w in disque(540, 372, 172*1.12)]; F_ = melange(bay, ros, e_(t, c-.35, c+.5)); T_ = f'translate({ax:.2f} {ay:.2f}) scale({ak:.5f})'; m = e_(t, c-.45, c+.2)
    sol_ = b.va('sol rais air eclats', op=e_(t, c-.35, c+.3)).svg('mur' if 0 else 'sol')
    dedans = g(T_, sa.ote('elle').svg())+g('scale(1)', b.svg('mur'), m)+g('scale(1)', p(poly([tuple(w) for w in F_]), teinte(VP, I, k))+tr(poly([tuple(w) for w in F_]), AC, 8), 1-e_(t, c+.15, c+.6))+sol_+b.svg('n* banc* rais air')
    w = pano(t, c-.80, c+.83, .22); lx, ly, lk = mix(Lx, f1[0], rampe(0, .5, w)), mix(Ly, f1[1], w), math.exp(mix(math.log(Lk), math.log(f1[2]), w)); la = e_(t, c+.02, c+.24)   # il est déjà là, il l'attend ; elle marche jusqu'à lui
    eux = (g('scale(1)', ombre(l1[0], l1[1], 26, 420, 1400, 80, DN, .72)+au(l1[0], l1[1], l1[2], ludo_n(VP, DN)), la) if la > .003 else '')+ombre(lx, ly, 26, mix(560, 640, w), 1400, 80, DN, .72)+au(lx, ly, lk, va_(lila_r(teinte('#ddd2b4', I, k), teinte('#8a7f5e', IO, k), DN, teinte(I, VP, k), mix(1, 0, k)), w))
    return clip(d, dedans+eux)+(g('scale(1)', trou(ovale(540, 520, 336*E), L_[0][1])) if E < 5 else '')
A31 = arc(250, 830, 120, 900, 310)
@raccord(30, .75, .75)                                                                       # eux ne bougent pas : la nef passe derrière nous, la rosace descend et devient la grande arche ouverte
def r30(t, c, A_, B_):
    a, b = Pile(30, t-DEB[29]).ote('eux ludo lila'), Pile(31, t-c).ote('ludo lila eux'); k = e_(t, c-.7, c+.6); o, i = (lambda x, y: part(t, c+x, c+y)), (lambda x, y: vient(t, c+x, c+y)); u = t-DEB[29]
    nef(a, 1-o(-.7, .5)); a.va('rais air eclats', op=1-e_(t, c-.6, c)); X, Y = Cam(540, 640, 620, 1.5)(0, 0, 3.55); l0, f0 = perso(30, u, X-44, Y, 1.72), perso(30, u, X+40, Y, 1.62); l1, f1 = perso(31, t-c, 492, 918, 2.05), perso(31, t-c, 588, 916, 1.95)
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
SOUDE = {18: (.05, .24), 13: (.08, .24), 11: (.08, .3), 12: (.1, .3), 14: (.05, .10), 15: (.1, .2), 17: (.15, .35), 26: (.0005, .06), 27: (.05, .1), 29: (.12, .3), 30: (.3, .35), 31: (.3, .3)}
def _plan(t, n):
    u = t-DEB[n-1]
    if n <= 2: return Pile(n, u, salle(t)).svg()
    if n == 28: return plan28(u)
    if n == 29: return plan29(t)
    return Pile(n, u).svg()
def _dessin(t):
    commun.TEMPS['t'] = t
    if DEB[18]+.95 <= t < DEB[24]+.70: return elle(t)
    if DEB[25]-1.44 < t <= DEB[26]-.85: return cafe(t)
    if DEB[2]-.95 < t < DEB[3]+.85: return travelling(t)
    if DEB[5]-.75 < t < DEB[10]+1.25: return suite5a11(t)
    """Aux deux bords d'un passage, le plan fixe et le passage montrent la même image à une ombre près : elle se dépose en quelques images."""
    for n, (a, b, f) in TR.items():
        x, y = DEB[n]-a, DEB[n]+b
        if x < t < y:
            s = f(t, DEB[n], None, None); u, v = SOUDE.get(n, (.24, .24)); q0, q1 = 1-e_(t, x, x+u), e_(t, y-v, y)
            return s+(commun.g('scale(1)', plat(_plan(t, n)), round(q0, 3)) if q0 > .002 else '')+(commun.g('scale(1)', plat(_plan(t, n+1)), round(q1, 3)) if q1 > .002 else '')
    return _plan(t, max(1, sum(t >= x-1e-6 for x in DEB[:-1])))
if __name__ == '__main__':
    os.chdir(RAC); a = sys.argv; rendre(dessin, a[1], float(a[2]) if len(a) > 2 else 0, float(a[3]) if len(a) > 3 else FIN)
