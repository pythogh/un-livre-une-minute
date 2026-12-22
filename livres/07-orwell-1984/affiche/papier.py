"""Livre 7 · plan 12 : le papier plié en quatre, en vraie 3D. La caméra le suit jusqu'au sol, il se déplie, dedans tout est rouge ; on y entre."""
from volume import *
from affiche import _f
from shapely.geometry import MultiPoint
PW, PH = .215, .155                                            # un quart de feuille
SOL = np.array([.02, .012, 1.30])                              # où il se pose


def regard(t):
    """L'œil du couloir : debout, puis penché vers le papier, puis dedans."""
    a = douce(31.12, 31.95, t); b = trap(32.02, 33.04, t, .2); P0, P1 = np.array([0, 1.6, 0]), np.array([.02, .60, .70]); pl = mix(0, 43, a)
    o = P0+(P1-P0)*a; h = zoom(.60, .20, b); q = 1-(h-.20)/.40; o = o+(np.array([SOL[0], h, SOL[2]])-o)*np.array([q, 1, q]) if b > 0 else o; pl = mix(pl, 90, q); r = math.radians(pl)
    k = np.array([0, -S_(r), C_(r)]); return Cam(o+k, 1, pl, 0, 900, 540, mix(560, mix(660, 680, q), a))
def pose(t):
    """Position et bascule du papier : il tombe en feuille morte, de gauche à droite."""
    k = min(1, max(0, (t-31.12)/.70)); A = np.array([.30, .98, 2.45]); q = A+(SOL-A)*np.array([k**.9, 0, k**.9]); q[1] = mix(A[1], SOL[1], k**1.35); w = (1-k)**.8; q[0] += .20*S_(2*math.pi*1.1*k)*w
    return q, 38*S_(2*math.pi*1.1*k+.7)*w, 30*C_(2*math.pi*.9*k)*w, mix(75, -7, k*k*(3-2*k))
def rot(v, rx, rz, ry):
    x, y, z = v; a, b, c = map(math.radians, (rx, rz, ry)); y, z = y*C_(a)-z*S_(a), y*S_(a)+z*C_(a); x, y = x*C_(b)-y*S_(b), x*S_(b)+y*C_(b); return np.array([x*C_(c)+z*S_(c), y, -x*S_(c)+z*C_(c)])


def papier3d(cam, t):
    o1, o2, f = _f(31.84, 32.28, t), _f(32.10, 32.56, t), rampe(32.62, 33.0, t); o1, o2 = o1*o1*(3-2*o1), o2*o2*(3-2*o2)
    a1, a2 = mix(math.pi*.985, .46*(1-f), o1), mix(math.pi*.985, .40*(1-f), o2); c, rx, rz, ry = pose(t); n = 9; e = .0035
    glisse = mix(PW/2, 0, o1), mix(PH/2, 0, o2)
    def P(u, v):
        y = .006*(1-f)*o1*o2*math.sin(math.pi*abs(u)/PW)*math.sin(math.pi*abs(v)/PH); x, z = u, v
        if v > 0: y, z = v*S_(a2)+y*C_(a2)+e*(1-o2), v*C_(a2)-y*S_(a2)
        if u > 0: x, y = u*C_(a1)-y*S_(a1), u*S_(a1)+y*C_(a1)+2*e*(1-o1)
        return c+rot((x+glisse[0], y, z+glisse[1]), rx, rz, ry)
    Q = []; om = []
    for sx in (-1, 1):
        for sz in (-1, 1):
            G = [[P(sx*PW*i/n, sz*PH*j/n) for j in range(n+1)] for i in range(n+1)]; om.append(MultiPoint([((q-0*c)[0]-.35*q[1], q[2]+.18*q[1]) for l in G for q in l]).convex_hull)
            for i in range(n):
                for j in range(n):
                    A, B, C2, D2 = G[i][j], G[i+1][j], G[i+1][j+1], G[i][j+1]; m = (A+B+C2+D2)/4; N = np.cross(B-A, D2-A)*sx*sz; N = N/(np.linalg.norm(N) or 1); dedans = N@(cam.o-m) < 0                     # la face intérieure regarde vers le haut quand la feuille est ouverte
                    if not dedans: N = -N
                    N = N if N@(cam.o-m) > 0 else -N; l = max(0, min(1, .02+1.0*float(N@np.array([-.62, .74, -.25]))))
                    u_, v_ = (i+.5)/n*PW, (j+.5)/n*PH; l *= 1-.42*math.exp(-u_/.035)-.28*math.exp(-v_/.030)      # le papier se creuse vers les plis
                    col = teinte(teinte('#7d1d0f', '#f7694c', l), VE, f) if dedans else teinte('#8d9a96', PA, l); Q.append((-cam.z(m)+(.0 if not dedans else 0), i, [A, B, C2, D2], col, sx, sz))
    s = ''
    haut = min(1, c[1]/.9); U_ = om[0]
    for q in om[1:]: U_ = U_.union(q)
    for h in getattr(U_.buffer(.006+.03*haut), 'geoms', [U_.buffer(.006+.03*haut)]): s += cam.face([(x, .002, z) for x, z in list(h.exterior.coords)[:-1]], '#071518', op=mix(.8, .3, haut))
    pan = {}
    for z, i, R, col, sx, sz in Q: pan.setdefault((sx, sz), []).append((z, R, col))
    for k, L in [((x, z), pan[x, z]) for x in (-1, 1) for z in ((-1, 1) if x < 0 or a1 < math.pi/2 else (1, -1))]:
        for _, R, col in L: d = poly([(round(x, 1), round(y, 1)) for x, y in cam.pol(R)]); s += p(d, col)+tr(d, col, 1.4)
        sx, sz = k; bord = [P(sx*PW, sz*PH*j/4) for j in range(5)]+[P(sx*PW*i/4, sz*PH) for i in range(3, -1, -1)]; s += cam.fil(bord, '#f7d9cf' if o1 > .5 else '#ffffff', .0035*(1-f)+.0001)+cam.fil([P(0, 0), P(0, sz*PH*.5), P(0, sz*PH)], '#7a1e10' if o1 > .3 else '#8d9a96', .003*(1-f)+.00001) if f < 1 else ''
    return s
