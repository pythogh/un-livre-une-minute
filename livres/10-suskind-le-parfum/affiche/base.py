"""Livre 10 · palette, caméra en perspective et éléments à dessin unique : le voile d'odeur, l'ombre de Grenouille, la foule, le flacon, la barre de fer.
Le voile est le rouge le plus vif de l'image. Grenouille n'est qu'une ombre. Les bords sont irréguliers dans le monde, pas à l'écran : ils ne tremblent pas."""
import math, random
import numpy as np
from functools import lru_cache
from affiche import *
from affiche import _f
import marche as MA
import affiche as _AF
# La transparence se pose sur l'encre, pas sur l'élément : resvg perd des tracés quand un élément transparent est dans un groupe lui-même transparent et découpé (le décor « popait »)
def p(d, fill='none', st='none', w=6, op=1): return f'<path d="{d}" fill="{fill}"'+(f' fill-opacity="{op:.3f}"' if op < 1 and fill != 'none' else '')+(f' stroke="{st}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"'+(f' stroke-opacity="{op:.3f}"' if op < 1 else '') if st != 'none' else '')+'/>'
def el(x, y, rx, ry, fill, st='none', w=6, op=1): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}"'+(f' fill-opacity="{op:.3f}"' if op < 1 else '')+(f' stroke="{st}" stroke-width="{w}"' if st != 'none' else '')+'/>'
_AF.p, _AF.el, MA.p = p, el, p
S, C, PI = math.sin, math.cos, math.pi
CV, CA, CF, CN = '#d62331', '#a5141f', '#6b0d15', '#3a070c'                # carmins : vif (l'odeur), carmin, foncé, nuit
BR, BF, BN = '#b8452f', '#7f2a1f', '#4a1712'                               # briques
RL, RS, RV, RD, RM, RB, RN = '#f0cfc2', '#e0a896', '#cc8877', '#b9705f', '#8a4a40', '#5a2a27', '#371619'   # roses, du poudré au brun
ROSEE = '#e8a19a'                                                        # le parfum liquide : rose, jamais rouge
PA, NO, NN = '#f7ece4', '#1e0c0e', '#120607'


def _hac(i, c, pas, e, a): return f'<pattern id="{i}" width="{pas}" height="{pas}" patternUnits="userSpaceOnUse" patternTransform="rotate({a})"><rect width="{e}" height="{pas}" fill="{c}"/></pattern>'
def _rad(i, *arrets): return f'<radialGradient id="{i}">'+''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in arrets)+'</radialGradient>'
def _lin(i, *arrets, x=0, y=1): return f'<linearGradient id="{i}" x1="0" y1="0" x2="{x}" y2="{y}">'+''.join(f'<stop offset="{o}" stop-color="{c}" stop-opacity="{a}"/>' for o, c, a in arrets)+'</linearGradient>'
MOTIFS = ('<defs>'+_hac('hn', NO, 13, 5, -38)+_hac('hf', CF, 13, 5, -38)+_hac('hb', BN, 14, 5, -52)+_hac('hd', RD, 13, 4, -38)+_hac('hm', RM, 13, 4, 40)
          + _rad('lueur', (0, '#f6c6ae', .78), (.3, '#e3937a', .42), (.65, BR, .14), (1, BR, 0))+_rad('braise', (0, '#ef8a62', .8), (.35, '#b8452f', .42), (1, '#4a1712', 0))+_rad('lueurr', (0, CV, .55), (.5, CA, .25), (1, CA, 0))+_rad('trou', (0, NN, 1), (.55, NN, .9), (1, NN, 0))
          + _rad('coin', (0, NN, 0), (.62, NN, 0), (1, NN, .86))+_lin('bas', (0, NN, 0), (1, NN, .92))+_lin('haut', (0, NN, .92), (1, NN, 0))+_lin('gau', (0, NN, .95), (1, NN, 0), x=1, y=0)+_lin('dro', (0, NN, 0), (1, NN, .95), x=1, y=0)
          + '<filter id="flou" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="14"/></filter><filter id="flou2" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="34"/></filter></defs>')


# ------------------------------------------------------------ outils à plat
def dep(x, y, s): return g(f'translate({x:.1f} {y:.1f})', s)
def mets(x, y, k, s, r=0, kx=None): return g(f'translate({x:.1f} {y:.1f}) rotate({r:.2f}) scale({kx if kx is not None else k:.4f} {k:.4f})', s)
def cam2(cx, cy, z, s, r=0, ox=540, oy=640): return g(f'translate({ox:.2f} {oy:.2f}) rotate({r:.2f}) scale({z:.4f}) translate({-cx:.2f} {-cy:.2f})', s)
def rect(x, y, w, h, c, **k): return p(f'M{x:.1f} {y:.1f}h{w:.1f}v{h:.1f}h{-w:.1f}Z', c, **k)
def forme(pts, n=8): return poly(lissage(pts, n))
def groupe(s, op): return f'<g opacity="{op:.3f}">{s}</g>' if op > .004 else ''
def grand(c, op): return p('M-1600 -1600H2700V3000H-1600Z', c, op=op)
def noir(k, c=NN): return (grand(CN, min(1, k)*.85) if k < .97 else '')+grand(c, min(1, k)**1.8 if k < .97 else 1) if k > .004 else ''     # la lumière qui baisse passe par le carmin, jamais par le gris
def lisere(d, c, lum, dx=5, dy=3): return p(d, lum)+clip(d, g(f'translate({dx} {dy})', p(d, c)))
def coins(op=1): return groupe('<ellipse cx="540" cy="640" rx="900" ry="1060" fill="url(#coin)"/>'+'', op)
def lueur(x, y, r, op=1, i='lueur', ry=None): return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r:.1f}" ry="{ry or r:.1f}" fill="url(#{i})" fill-opacity="{op:.3f}"/>'


@lru_cache(200000)
def _al(s, i): return random.Random(s*7919+i*104729).uniform(-1, 1)
def bruit(s, u): i = math.floor(u); f = u-i; f = f*f*(3-2*f); return _al(s, i)*(1-f)+_al(s, i+1)*f
def irr(pts, a=3, graine=1, pas=40):
    """Contour droit → contour taillé à la main : coins un peu déplacés, côtés un peu courbes."""
    out = []; N = len(pts); q = [(x+a*_al(graine, 2*i), y+a*_al(graine, 2*i+1)) for i, (x, y) in enumerate(pts)]
    for i in range(N):
        (x, y), (u, v) = q[i], q[(i+1) % N]; L = math.hypot(u-x, v-y); n = max(1, min(14, int(L/pas)))
        for j in range(n):
            f = j/n; b = a*.8*_al(graine+31, i*40+j) if j else 0; out.append((x+(u-x)*f-(v-y)/(L or 1)*b, y+(v-y)*f+(u-x)/(L or 1)*b))
    return out
def cale(pts, a=3, graine=1, pas=40): return poly(irr(pts, a, graine, pas))
def boite(x, y, w, h, c, a=3, graine=1, **k): return p(cale([(x, y), (x+w, y), (x+w, y+h), (x, y+h)], a, graine), c, **k)


# ------------------------------------------------------------ la caméra : mètres → écran
class Cam:
    """x, y, z : l'œil ; hy : l'horizon à l'écran ; F : focale ; lacet en degrés (droite positif)."""
    def __init__(s, x=0, y=1.7, z=0, hy=600, F=1000, lacet=0, ox=540): s.x, s.y, s.z, s.hy, s.F, s.ox = x, y, z, hy, F, ox; a = math.radians(lacet); s.c, s.s = C(a), S(a)
    def v(s, X, Y, Z): dx, dz = X-s.x, Z-s.z; return dx*s.c-dz*s.s, Y-s.y, dx*s.s+dz*s.c
    def __call__(s, X, Y, Z): a, b, d = s.v(X, Y, Z); d = max(d, .12); return s.ox+s.F*a/d, s.hy-s.F*b/d
    def k(s, X, Z): return s.F/max(.12, s.v(X, 0, Z)[2])
    def d(s, X, Z): return s.v(X, 0, Z)[2]
    def poly(s, pts, pres=.2):
        """Polygone du monde, coupé au plan de l'objectif."""
        V = [s.v(*q) for q in pts]; out = []
        for a, b in zip(V, V[1:]+V[:1]):
            if a[2] >= pres: out.append(a)
            if (a[2] >= pres) != (b[2] >= pres): f = (pres-a[2])/(b[2]-a[2]); out.append(tuple(a[i]+(b[i]-a[i])*f for i in (0, 1, 2)))
        return poly([(max(-9e4, min(9e4, s.ox+s.F*a/d)), max(-9e4, min(9e4, s.hy-s.F*b/d))) for a, b, d in out]) if len(out) > 2 else ''


def mur(cam, f, pts, c, a=.03, graine=1, pas=.8, op=1):
    """Surface irrégulière dessinée dans un plan f(u, v) → (x, y, z)."""
    d = cam.poly([f(*q) for q in irr(pts, a, graine, pas)]); return p(d, c, op=op) if d else ''
def pave(cam, f, u, v, w, h, c, a=.03, graine=1, pas=.8, op=1): return mur(cam, f, [(u, v), (u+w, v), (u+w, v+h), (u, v+h)], c, a, graine, pas, op)
def sol(x, z): return (x, 0, z)


# ------------------------------------------------------------ le voile : une odeur, souple comme une chevelure
VIF = (CA, CV, CV, '#e8505a', CA, CV, '#b81826', CV, '#f07f7a')
def voile(P, w, t=0, cols=VIF, brins=9, graine=1, corps=.5, tours=1.5, op=1, bouts=(.0, .0), vit=2.2):
    """P : ligne du milieu (n points) ; w : largeur, nombre ou tableau. Un corps de gaze qui se vrille et des mèches qui coulent. bouts : largeur gardée aux deux extrémités."""
    P = np.asarray(P, float); n = len(P); T = np.gradient(P, axis=0); T /= np.maximum(np.hypot(*T.T), 1e-6)[:, None]; N = np.c_[-T[:, 1], T[:, 0]]
    u = np.linspace(0, 1, n); w = np.broadcast_to(np.asarray(w, float), n); e0, e1 = bouts
    env = np.minimum(np.clip(e0+(1-e0)*np.sin(np.clip(u/.5, 0, 1)*PI/2)**.9, 0, 1), np.clip(e1+(1-e1)*np.sin(np.clip((1-u)/.4, 0, 1)*PI/2)**.9, 0, 1)); W_ = np.minimum(w, .34*np.hypot(*np.diff(P, axis=0).T).sum())*env; r = random.Random(graine); s = ''
    def bande(m, e, c, o=1): G, D = P+N*(m+e)[:, None], P+N*(m-e)[:, None]; return p(poly(np.r_[G, D[::-1]]), c, op=o)
    a0 = r.uniform(0, 6)
    if corps:
        for q, c in ((0, cols[0]), (1.9, cols[1])): s += bande(W_*.12*np.sin(a0+q+5*u-vit*.6*t), W_*(.36+.13*np.sin(a0+q*2+2*PI*tours*u-vit*t)), c, corps)
    for k in range(brins):
        a = r.uniform(0, 6.3); f = tours*r.uniform(.75, 1.25); m = W_*(.36*np.sin(a+2*PI*f*u-vit*t)+.16*np.sin(2.3*a+5*PI*u-vit*1.4*t)); s += bande(m, W_*r.uniform(.05, .12)*(.65+.35*np.cos(a*3+2*PI*f*u-vit*t))+.6*env, cols[k % len(cols)])
    return groupe(s, op) if op < 1 else s
def courbe(pts, n=60): return bez('M'+' '.join(f'{x:.1f} {y:.1f}' for x, y in pts[:1])+'C'+' '.join(f'{x:.1f} {y:.1f}' for x, y in pts[1:]), n)
def spline(pts, n=70):
    """Ligne souple qui passe par tous les points."""
    p_ = np.asarray(pts, float); q = np.r_[[2*p_[0]-p_[1]], p_, [2*p_[-1]-p_[-2]]]; o = []
    for i in range(1, len(q)-2):
        for h in np.linspace(0, 1, 12, endpoint=i == len(q)-3): o.append(.5*((2*q[i])+(-q[i-1]+q[i+1])*h+(2*q[i-1]-5*q[i]+4*q[i+1]-q[i+2])*h*h+(-q[i-1]+3*q[i]-3*q[i+1]+q[i+2])*h**3))
    return regulier(np.array(o)[:, :2], n)
def onde(P, t, a=14, k=5, vit=2., ph=0):
    """Fait respirer une ligne ; les deux bouts aussi."""
    P = np.asarray(P, float); u = np.linspace(0, 1, len(P)); T = np.gradient(P, axis=0); T /= np.maximum(np.hypot(*T.T), 1e-6)[:, None]
    return P+np.c_[-T[:, 1], T[:, 0]]*(a*np.sin(ph+k*u-vit*t)+a*.4*np.sin(2*ph+2.3*k*u-1.7*vit*t))[:, None]
def tronque(P, a, b):
    """La portion a → b (0 à 1) d'une ligne : une odeur qui avance."""
    P = np.asarray(P, float); n = len(P); u = np.linspace(0, 1, n); q = np.linspace(max(0, a), min(1, max(a+.0015, b)), n); return np.c_[np.interp(q, u, P[:, 0]), np.interp(q, u, P[:, 1])]


# ------------------------------------------------------------ Grenouille : une silhouette, jamais un visage. Petit, mince, habit à basques, cheveux noués d'un ruban sur la nuque. Il boite à peine
BUSTE = [(-5, -112), (-12.5, -109), (-16, -103), (-15, -92), (-11.5, -76), (-14.5, -58), (-21, -37, 1), (0, -34), (21, -37, 1), (14.5, -58), (11.5, -76), (15, -92), (16, -103), (12.5, -109), (5, -112)]
NUQUE = [(-4.6, -108), (-4.8, -113), (-8, -116), (-9.4, -121), (-10.6, -122.5), (-10, -126), (-8.6, -131), (-4.6, -135), (0, -136.2), (4.6, -135), (8.6, -131), (10, -126), (10.6, -122.5), (9.4, -121), (8, -116), (4.8, -113), (4.6, -108)]
NOEUD = [(0, -113.6), (-4.6, -116.4), (-9.2, -116.2, 1), (-7.8, -113), (-8.8, -109.8, 1), (-4, -110.6), (0, -111.8), (4, -110.6), (8.8, -109.8, 1), (7.8, -113), (9.2, -116.2, 1), (4.6, -116.4)]
def grenouille_profil(q, c=NN):
    """Costume pour outils/marche.py, tourné vers la droite : le buste s'incline un peu sur un pas sur deux."""
    a, d = q['pan']; x = q['jambes'][0]['cheville'][0]; b = 3.2*x/24*q['m']; o = q['ouvre']
    s = p(poly(lissage([(3, -112), (-6, -110), (-11.5, -102), (-12, -90), (-8.5, -77), (-13+a*.4, -58), (-20+a, -37, 1), ((a+d)/2-3, -34.5-.6*o), (13+d, -38, 1), (10+d*.3, -60), (8.5, -78), (11.5, -92), (10.5, -104)], 8)), c)+MA.manches(q, c)
    t = g(f"rotate({5+q['tete']:.2f} 3 -110)", p(poly(lissage([(-2, -106, 1), (-3, -113), (-5.6, -119), (-5.4, -126), (-1.6, -132.6), (5, -135.4), (11, -132.6), (13.4, -127), (13, -123), (16.8, -118, 1), (13.4, -116.6), (14, -113.6), (11.4, -109.4), (7, -108.6), (7.4, -104, 1)], 6)), c)
          + p(poly(lissage([(-4, -118), (-8, -118.6), (-13.4, -121.5, 1), (-12.4, -116.6), (-14, -112, 1), (-8.4, -114), (-10.6, -106), (-11.6, -98), (-9.4, -94.6, 1), (-7, -101), (-5, -110)], 6)), c))
    return g(f'rotate({b:.2f} 0 -52)', s+t)
def grenouille_dos(q, c=NN, leve=0, flacon=None, angles=None):
    """De dos ou de face. leve : 0 à 1, le bras droit monte (épaule puis coude)."""
    a, d = q['pan']; bu = [(x+(a if y > -40 and x < 0 else d if y > -40 and x > 0 else 0), y, *z) for x, y, *z in BUSTE]
    s = MA.manches(dict(q, bras=q['bras'][:1] if leve > .01 or angles else q['bras']), c)+p(poly(lissage(bu, 8)), c)
    s += g(f"rotate({q['tete']:.2f} 0 -108)", p(poly(lissage(NUQUE, 6)), c)+p(poly(lissage(NOEUD, 6)), c))
    if leve > .01 or angles:
        k1, k2 = rampe(0, .7, leve), rampe(.3, 1, leve); a1 = math.radians(mix(10, 150, k1)); a2 = math.radians(mix(4, 188, k2)); a1, a2 = [math.radians(v) for v in angles] if angles else (a1, a2); E = (13.5, -103); K = (E[0]+26*S(a1), E[1]+26*C(a1)); M = (K[0]+25*S(a2), K[1]+25*C(a2))
        from scene import membre
        s += membre([E, K, M], (6, 4.8, 3.6), c)+(g(f'translate({M[0]:.2f} {M[1]:.2f}) rotate({flacon:.1f})', mets(0, 4, .15, flacon_ombre(c))) if flacon is not None else '')
    return s
def silhouette_dos(leve=0, flacon=None, c=NN, dos=0, pw=0, angles=None, **k): return MA.figure(MA.JOINT, lambda q: grenouille_dos(q, c, leve, flacon, angles), c, .86, pose=1, face=1, dos=dos, pw=pw, **k)
def grenouille_marche(t, x0, x1, debut, fin, sol, taille, c=NN, **k): return MA.en_marche(t, x0, x1, debut, fin, sol, taille, costume=lambda q: grenouille_profil(q, c), c=c, largeur=.86, **k)


# le même, en contour : pour poser son ombre sur un sol en perspective. (écart, hauteur), 1 = sa taille
CONTOUR = [(-.02, .26), (-.03, .03), (-.045, 0), (-.10, 0), (-.095, .035), (-.075, .07), (-.085, .2)]+[(x/138, -y/138, *z) for x, y, *z in [(-14.5, -34, 1), (-21, -37, 1), (-14.5, -58), (-12.5, -70), (-17, -78), (-21, -88), (-20, -100), (-14, -109), (-6, -112), (-11, -107, 1), (-11.6, -114.6, 1)]+NUQUE[2:15]+[(11.6, -114.6, 1), (11, -107, 1), (6, -112), (14, -109), (20, -100), (21, -88), (17, -78), (12.5, -70), (14.5, -58), (21, -37, 1), (14.5, -34, 1)]]+[(.085, .2), (.075, .07), (.095, .035), (.10, 0), (.045, 0), (.03, .03), (.02, .26)]
def ombre_sol(f, c=NN, op=.92): D = [f(*q) for q in lissage(CONTOUR, 5)]; return p(poly(D), c, op=op)


# ------------------------------------------------------------ le flacon : petit, bouché, épaule ronde
def flacon_forme(): return forme([(-20, -150, 1), (-20, -118), (-46, -100), (-62, -64), (-62, -18), (-50, 0, 1), (50, 0, 1), (62, -18), (62, -64), (46, -100), (20, -118), (20, -150, 1)])
def flacon_ombre(c): return p(flacon_forme(), c)+rect(-28, -166, 56, 20, c)
def flacon(plein=0, verre=RS, jus=ROSEE, clair=PA, fonce=RM, bouchon=NO, incline=0):
    """Base en (0, 0), 180 de haut. plein : 0 à 1."""
    F = flacon_forme(); s = p(F, verre, op=.62)
    if plein: s += clip(F, g(f'rotate({-incline:.1f} 0 -50)', rect(-160, mix(0, -108, plein), 320, 300, jus)))
    s += clip(F, p('M30 -160H90V20H22C44 -30 44 -90 30 -160Z', fonce, op=.55)+p('M-46 -84C-54 -60 -54 -30 -46 -14L-36 -16C-42 -34 -42 -62 -34 -86Z', clair, op=.9))
    return s+p('M-26 -152H26V-140H-26Z', clair, op=.8)+(p(forme([(-15, -146, 1), (-17, -176), (-22, -186), (0, -194), (22, -186), (17, -176), (15, -146, 1)]), bouchon) if bouchon else '')


# ------------------------------------------------------------ la barre de fer du bourreau : longue, à section carrée, irrégulière. De (0, 0), la pointe, à (0, -L)
def barre(L=900, e=20, c=NO, lum=RS, mi=RM): return p(cale([(-e*.7, 0), (e*.6, 2), (e, -L), (-e, -L)], 2, 5, 90), c)+p(cale([(-e*.7, 0), (-e*.25, 0), (-e*.42, -L), (-e, -L)], 1.5, 6, 90), mi)+p(cale([(-e*.66, -8), (-e*.46, -8), (-e*.72, -L), (-e*.94, -L)], 1, 7, 90), lum)


# ------------------------------------------------------------ la foule : chapeaux et bonnets, vus d'un peu haut. Unité : le mètre ×100, l'origine au sommet du crâne
CORPS_L = 'M-46 162C-40 128 -34 110 -38 84C-42 50 -37 30 -14 21L-9 6H9L14 21C36 29 43 50 40 84C36 110 42 128 48 162Q0 168 -46 162Z'      # jusqu'au sol : personne ne flotte
EPAULES = 'M-40 98C-42 50 -37 30 -14 21L-9 6H9L14 21C36 29 43 50 41 98Z'
TETES = [
    ('M-29 0C-22 -9 -14 -15 -5 -15C2 -25 10 -21 12 -14C22 -12 27 -5 30 3C18 7 8 12 0 11C-10 12 -20 6 -29 0Z', 'M-19 -5C-12 -12 -5 -13 1 -12C9 -13 17 -9 22 -3C15 -8 8 -10 1 -9C-6 -10 -12 -9 -19 -5Z'),        # tricorne
    ('M-36 3C-28 -5 -18 -6 -13 -7C-13 -20 -6 -25 1 -24C9 -25 14 -18 14 -7C22 -6 30 -4 36 4C24 12 -22 13 -36 3Z', 'M-14 -7Q0 -1 14 -7V-2Q0 4 -14 -2Z'),   # chapeau rond
    ('M-15 11C-21 0 -18 -17 -6 -21C4 -25 16 -18 18 -6C20 2 17 8 15 12C6 16 -8 16 -15 11Z', 'M-17 6Q0 14 18 6L15 13Q0 19 -15 12Z'),                     # bonnet
    ('M-17 14C-24 -2 -17 -18 -3 -24C12 -20 22 -4 18 14C8 20 -8 20 -17 14Z', 'M-2 -20C1 -10 1 4 0 15L3 15C4 2 4 -10 1 -21Z'),                                       # capuche
    ('M-27 -3C-20 -13 -12 -9 -8 -20C2 -28 14 -20 14 -10C22 -14 27 -8 29 0C16 10 -14 11 -27 -3Z', 'M-20 -5C-12 -9 -6 -9 2 -8C10 -9 18 -7 24 -2C16 -5 8 -6 2 -5C-6 -6 -12 -6 -20 -5Z')]                         # tricorne de biais
def personne(k, c, lum, det, dx=3, dy=3, ep=True, tour=0):
    a, b = TETES[k]; s = (p(EPAULES, lum)+g(f'translate({dx} {dy})', p(EPAULES, c)) if ep else '')
    return s+g(f'rotate({7*tour:.1f}) scale({1-.22*abs(tour):.3f} 1) translate({5*tour:.1f} 0)', p(a, lum)+g(f'translate({dx*.8} {dy*.8})', p(a, c))+p(b, det))


# ------------------------------------------------------------ architecture : façades dans un plan, pavés, arches
def facade(cam, f, L, Ht, graine, c, ombre, fen, volet=None, clair=None, etage=2.9, larg=2.3, bas=3.2, allume=None, detail=1, porte=True):
    """Une maison dans le plan f(u, v). c : crépi ; ombre : ton foncé ; fen : baie ; volet : bois ; clair : arête éclairée ; allume(i) → couleur ou None."""
    r = random.Random(graine); s = pave(cam, f, 0, 0, L, Ht, c, .06, graine, 1.6)
    if not s: return ''
    s += pave(cam, f, 0, 0, L, .55, ombre, .05, graine+1, 1.2)+pave(cam, f, -.12, Ht-.28, L+.24, .34, ombre, .05, graine+2, 1.2)
    for _ in range(3 if detail else 0):                                        # crépi usé
        u, v, a = r.uniform(.4, L-.6), r.uniform(1, Ht-1), r.uniform(.3, .9); s += mur(cam, f, [(u+a*C(q*1.05)*r.uniform(.6, 1.2), v+a*.6*S(q*1.05)*r.uniform(.6, 1.2)) for q in range(6)], ombre, .05, graine+3, .4, .45)
    n = max(1, int(L/larg)); pas = L/n; k = 0; ip = r.randrange(n)
    for i in range(n):
        for j in range(int((Ht-bas-.9)/etage)+1):
            u = (i+.5)*pas+r.uniform(-.12, .12); v = bas+j*etage+r.uniform(-.1, .1); h = 1.55*(1-.09*j); k += 1; gr = graine*37+k; a = allume(k) if allume else None; w = .46
            if v+h > Ht-.45: continue
            s += pave(cam, f, u-w-.09, v-.12, 2*w+.18, h+.24, ombre, .03, gr)+pave(cam, f, u-w, v, 2*w, h, a or fen, .03, gr+1)
            if a and detail: s += pave(cam, f, u-.04, v, .08, h, ombre, .01, gr+2)+pave(cam, f, u-w, v+h*.55, 2*w, .07, ombre, .01, gr+3)
            if volet:
                for sg in (-1, 1):
                    if r.random() < .16 and not a: s += pave(cam, f, u-w if sg < 0 else u+.02, v, w-.03, h, volet, .03, gr+4+sg)
                    else: s += pave(cam, f, u+sg*(w+.27)-.25, v-.05, .5, h+.08, volet, .04, gr+4+sg)
            if clair and detail: s += pave(cam, f, u-w-.12, v-.2, 2*w+.24, .1, clair, .02, gr+8)
    if porte: u = (ip+.5)*pas; s += mur(cam, f, [(u-.62, 0), (u+.62, 0), (u+.62, 2.0)]+[(u+.62*C(a), 2.0+.5*S(a)) for a in (.6, 1.2, 1.9, 2.5)]+[(u-.62, 2.0)], fen, .03, graine+9, .6)
    return s
def paves(cam, x0, x1, z0, z1, c, graine=1, n=260, op=.8, y=0):
    """Pavés usés : quelques-uns seulement, comme en gravure ; plus serrés vers l'œil."""
    r = random.Random(graine); s = ''
    for i in range(n):
        x, z = r.uniform(x0, x1), z0+(z1-z0)*r.random()**1.7; w, h = r.uniform(.16, .30), r.uniform(.10, .19); d = cam.d(x, z)
        if d < .4: continue
        X, Y = cam(x, y, z); K = cam.F/d
        if not (-90 < X < 1170 and Y < 1460): continue
        K = min(K, 330); q = max(.6, K*h*max(.12, min(.6, (cam.y-y)/d))); a = K*w; s += f'M{X-a:.1f} {Y:.1f}C{X-a:.1f} {Y-q*1.2:.1f} {X+a*.9:.1f} {Y-q*1.3:.1f} {X+a:.1f} {Y:.1f}C{X+a*.8:.1f} {Y-q*.55:.1f} {X-a*.7:.1f} {Y-q*.5:.1f} {X-a:.1f} {Y:.1f}Z'
    return p(s, c, op=op) if s else ''
def arche(x, w, h, n=9): return [(x-w, 0)]+[(x-w*C(PI*i/n), h-w+w*S(PI*i/n)) for i in range(n+1)]+[(x+w, 0)]
def nuages(t, c, L, op=1, v=5):
    """Bancs de nuages couchés, mous, irréguliers. L : (x, y, demi-longueur, épaisseur)."""
    s = ''
    for i, (x, y, w, h) in enumerate(L):
        X = x+v*t+6*S(t*.4+i); r = [(X-w, y), (X-w*.62, y-h*.7), (X-w*.2, y-h*.45), (X+w*.12, y-h), (X+w*.5, y-h*.5), (X+w, y+h*.1), (X+w*.45, y+h*.35), (X-w*.1, y+h*.18), (X-w*.55, y+h*.45)]; s += p(forme(r), c, op=op)
    return s
__all__ = [n for n in dir() if not n.startswith('__')]
