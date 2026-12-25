"""Il s'agenouille : le geste de la vidéo en ligne (mêmes poses, mêmes temps, voir ../recomposition/corps.py), avec la tête et le col du modèle de raskolnikov.py.
geste(u) : le contour, u en secondes depuis le début du geste (0 debout, 2.02 le front à terre). Tourné vers la gauche, sol à y = 1012, 540 de haut debout."""
import math
from shapely.geometry import Point, Polygon
from shapely.ops import unary_union
from shapely import affinity
from raskolnikov import Corps, Vue, chemin
SOL = 1012; FIN = 2.02; K = 3.95
# instant : hanche, nuque, tête (angle), cheville avant, cheville arrière, main avant, main arrière, dos rond
POSES = [
    (0.00, (700, 692), (686, 476), -12, (678, 990), (718, 990), (668, 752), (700, 756), 4),
    (0.24, (708, 722), (672, 506), -20, (670, 990), (752, 986), (640, 772), (690, 780), 10),
    (0.56, (720, 842), (676, 628), -24, (632, 990), (872, 986), (596, 838), (690, 880), 14),
    (0.86, (728, 846), (704, 630), -14, (852, 988), (880, 988), (668, 874), (712, 884), 6),
    (1.12, (730, 850), (700, 634), -26, (854, 988), (880, 988), (640, 868), (690, 884), 8),
    (1.46, (776, 868), (612, 742), -52, (866, 988), (888, 988), (540, 992), (578, 992), 30),
    (1.80, (806, 872), (532, 890), -78, (874, 988), (894, 988), (540, 994), (578, 994), 46),
    (2.02, (808, 874), (524, 903), -84, (874, 988), (894, 988), (540, 994), (578, 994), 48)]


def _tete():
    c = Corps('debout'); v = Vue(-90, 3); G = unary_union([v.forme(c.P[n]) for n in ('tete', 'cheveux')]).buffer(0)
    a, b, x, y = G.bounds; k = 132/(y-b); G = affinity.scale(G, k, k, origin=(0, 0)); a, b, x, y = G.bounds
    return affinity.translate(G, 2-(a+x)/2, -84-b)


TETE = _tete()


def pose(u):
    """Interpolation de Hermite monotone : pas d'à-coup, pas de dépassement."""
    plat = [[k[0]]+[c for v in k[1:] for c in (v if isinstance(v, tuple) else (v,))] for k in POSES]
    if u <= plat[0][0]: return plat[0][1:]
    if u >= plat[-1][0]: return plat[-1][1:]
    i = next(i for i in range(len(plat)-1) if u < plat[i+1][0]); a, b = plat[i], plat[i+1]; h = b[0]-a[0]; f = (u-a[0])/h; r = []
    def pente(k, j):
        if k in (0, len(plat)-1): return 0
        p, q = [(plat[k+n][j]-plat[k+n-1][j])/(plat[k+n][0]-plat[k+n-1][0]) for n in (0, 1)]
        return 0 if p*q <= 0 else 2*p*q/(p+q)
    for j in range(1, len(a)):
        m0, m1 = pente(i, j), pente(i+1, j); f2, f3 = f*f, f**3
        r.append((2*f3-3*f2+1)*a[j]+(f3-2*f2+f)*h*m0+(-2*f3+3*f2)*b[j]+(f3-f2)*h*m1)
    return r


def pli(a, b, l1, l2, s):
    dx, dy = b[0]-a[0], b[1]-a[1]; d = min(math.hypot(dx, dy), l1+l2-.5); n = math.hypot(dx, dy) or 1; ux, uy = dx/n, dy/n
    k = (l1*l1-l2*l2+d*d)/(2*d); h = math.sqrt(max(0, l1*l1-k*k)); return a[0]+ux*k-s*uy*h, a[1]+uy*k+s*ux*h


def os_(a, ra, b, rb): return unary_union([Point(a).buffer(ra), Point(b).buffer(rb)]).convex_hull


def geste(u, souffle=0):
    hx, hy, nx, ny, ta, ax, ay, bx, by, mx, my, ox, oy, dos = pose(u)
    ny -= souffle; H, N = (hx, hy), (nx, ny); F = []; genoux = []
    for cx, cy in ((ax, ay), (bx, by)):
        G = pli(H, (cx, cy), 158, 152, 1); G = (G[0], min(G[1], SOL-27)); genoux.append(G)
        couche = max(0, min(1, (cx-G[0])/110)); pied = (cx-44+92*couche, cy+8+2*couche)
        F += [os_(H, 46, G, 30), os_(G, 27, (cx, cy), 17), os_((cx, cy), 17, pied, 12)]
    L = math.hypot(nx-hx, ny-hy); vx, vy = (nx-hx)/L, (ny-hy)/L; px, py = -vy, vx
    if px < 0 and py > 0: px, py = -px, -py
    M = ((hx+nx)/2+px*dos, (hy+ny)/2+py*dos); E = (nx-vx*34, ny-vy*34)
    F += [os_(H, 60, M, 62), os_(M, 62, E, 50), os_(E, 46, N, 26)]
    F.append(os_((nx-vx*22, ny-vy*22), 40, (nx+vx*14+px*8, ny+vy*14+py*8), 33))                    # le col relevé
    bas = min(SOL-14, hy+178); pan = (hx+30+34*max(0, min(1, (hy-700)/150)), bas)
    F.append(unary_union([Point(H).buffer(62)]+[Point(g).buffer(34) for g in genoux]+[Point(pan).buffer(14)]).convex_hull)
    for m in ((mx, my), (ox, oy)):
        C = pli(E, m, 132, 124, -1); C = (C[0], min(C[1], SOL-20)); F += [os_(E, 34, C, 27), os_(C, 26, m, 18)]   # la manche va jusqu'au bout : pas de main
    a = math.radians(ta); d = math.radians(ta*(.62+1.10*(ta/86)**4)); tx, ty = nx-10*math.cos(d)+62*math.sin(d), ny-10*math.sin(d)-62*math.cos(d)
    ty = min(ty, SOL-54); F += [os_(N, 27, (tx+8*math.cos(a), ty+8*math.sin(a)), 24)]
    T = affinity.translate(affinity.rotate(TETE, ta, origin=(0, 0)), tx, ty)
    sol = Polygon([(-500, -500), (1600, -500), (1600, SOL), (-500, SOL)])
    return unary_union(F).buffer(12).buffer(-24).buffer(12).union(T).buffer(3).buffer(-3).intersection(sol)


def agenouille(u, t='#231d20', souffle=0): return f'<path d="{chemin(geste(u, souffle), .2, 60)}" fill="{t}"/>'
