"""Les décors de Germinal, bâtis en mètres, éclairés et photographiés, puis dessinés au fusain fin (estompe, grain, trait, gomme).
x vers la droite, y vers le haut, z vers le fond ; la caméra regarde vers z. Tout ce qui est posé porte sa vraie ombre."""
import io, math, random, sys
from functools import lru_cache
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import cv2, numpy as np, resvg_py
from numba import njit
from PIL import Image
import corps as K
W, H, SS = 1080, 1360, 2
C, S = math.cos, math.sin
NEIGE, CHARBON, BRIQUE, BOIS, FER, VITRE, FEU, TISSU, TERRE, CIEL = range(1, 11)


@njit(cache=True)
def _photo(P, A, F, M, W, H):
    """P : points à l'écran (x, y, proximité) ; A : normale et valeur de chaque point ; F : carrés ; M : matières."""
    Z = np.zeros((H, W), np.float32); I = np.zeros((H, W), np.uint8); O = np.zeros((H, W, 4), np.float32)
    for k in range(F.shape[0]):
        if min(P[F[k, 0], 2], P[F[k, 1], 2], P[F[k, 2], 2], P[F[k, 3], 2]) <= 0: continue
        for t in range(2):
            a, b, c = F[k, 0], F[k, 1+t], F[k, 2+t]; ax, ay, bx, by, cx, cy = P[a, 0], P[a, 1], P[b, 0], P[b, 1], P[c, 0], P[c, 1]; d = (bx-ax)*(cy-ay)-(cx-ax)*(by-ay)
            if abs(d) < 1e-9: continue
            x0, x1, y0, y1 = max(0, int(math.ceil(min(ax, bx, cx)))), min(W-1, int(max(ax, bx, cx))), max(0, int(math.ceil(min(ay, by, cy)))), min(H-1, int(max(ay, by, cy)))
            for y in range(y0, y1+1):
                for x in range(x0, x1+1):
                    u = ((x-ax)*(cy-ay)-(cx-ax)*(y-ay))/d; v = ((bx-ax)*(y-ay)-(x-ax)*(by-ay))/d
                    if u < -1e-5 or v < -1e-5 or u+v > 1.00001: continue
                    z = P[a, 2]*(1-u-v)+P[b, 2]*u+P[c, 2]*v
                    if z > Z[y, x]:
                        Z[y, x] = z; I[y, x] = M[k]
                        for j in range(4): O[y, x, j] = A[a, j]*(1-u-v)+A[b, j]*u+A[c, j]*v
    return Z, I, O
def bruit(h, w, pas, seed, n=1):
    r = np.random.default_rng(seed); px, py = pas if isinstance(pas, tuple) else (pas, pas); s = 0; a = 1; t = 0
    for i in range(n): s = s+a*cv2.resize(r.uniform(-1, 1, (int(h/max(1, py/2**i))+3, int(w/max(1, px/2**i))+3)).astype('float32'), (w, h), interpolation=cv2.INTER_CUBIC); t += a; a *= .5
    return s/t*1.3
def bruit2(x, z, pas, seed, n=4, ride=False):
    """Un relief, en coordonnées du monde : n octaves à partir de pas (mètres)."""
    g_ = np.random.default_rng(seed).uniform(-1, 1, (256, 256)).astype('float32'); s = np.zeros_like(x, 'float32'); a = 1.; t = 0
    for i in range(n):
        u, v = x/pas*2**i+17.3*i, z/pas*2**i+9.1*i; i0, j0 = np.floor(u).astype(int), np.floor(v).astype(int); fu, fv = u-i0, v-j0; fu, fv = fu*fu*(3-2*fu), fv*fv*(3-2*fv); g0 = lambda a_, b_: g_[a_ & 255, b_ & 255]
        q = (g0(i0, j0)*(1-fu)+g0(i0+1, j0)*fu)*(1-fv)+(g0(i0, j0+1)*(1-fu)+g0(i0+1, j0+1)*fu)*fv; s += a*((1-2*np.abs(q)) if ride else q); t += a; a *= .5
    return s/t
lisse = lambda a, b, x: (lambda u: u*u*(3-2*u))(np.clip((x-a)/(b-a), 0, 1))
flou = lambda m, s: cv2.GaussianBlur(m, (0, 0), s)


class Scene:
    def __init__(s, oeil=(0, 1.7, 0), hor=500, f=1300, pan=0.): s.P, s.F, s.M, s.V, s.n = [], [], [], [], 0; s.o = np.array(oeil, float); s.hor, s.f, s.pan = hor, f, math.radians(pan)
    def ajoute(s, P, F, mat, val, doux=False):
        """Une forme : ses points (mètres), ses faces, sa matière, sa clarté. doux : les arêtes sont fondues."""
        P = np.asarray(P, float); F = np.asarray(F, int); F = np.c_[F, F[:, -1]] if F.shape[1] == 3 else F; val = np.broadcast_to(val, (len(P),)).astype('float32') if np.ndim(val) < 2 else val
        if not doux: val = val[F].ravel(); P = P[F].reshape(-1, 3); F = np.arange(len(P)).reshape(-1, 4)
        s.P.append(P); s.F.append(F+s.n); s.M.append(np.broadcast_to(mat, (len(F),)).astype('uint8')); s.V.append(val); s.n += len(P)
    def ecran(s, P):
        Q = np.asarray(P, float)-s.o; c, d = C(s.pan), S(s.pan); x, z = Q[..., 0]*c-Q[..., 2]*d, Q[..., 0]*d+Q[..., 2]*c; zz = np.maximum(z, 1e-3); return np.stack([W/2+s.f*x/zz, s.hor-s.f*Q[..., 1]/zz, np.where(z > .15, 1/zz, -1.)], -1)
    # --- les formes
    def boite(s, x0, x1, y0, y1, z0, z1, mat=BRIQUE, val=.3, tourne=0, axe=None):
        P = np.array([(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)], float); P = s._t(P, tourne, axe or ((x0+x1)/2, (z0+z1)/2)); s.ajoute(P, [[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]], mat, val)
    def _t(s, P, a, c): a = math.radians(a); x, z = P[:, 0]-c[0], P[:, 2]-c[1]; return np.c_[c[0]+x*C(a)+z*S(a), P[:, 1], c[1]-x*S(a)+z*C(a)]
    def poutre(s, a, b, e, mat=FER, val=.10):
        a, b = np.array(a, float), np.array(b, float); d = (b-a)/max(1e-9, np.linalg.norm(b-a)); u = np.cross(d, (0, 1, 0)) if abs(d[1]) < .9 else np.cross(d, (1, 0, 0)); u /= np.linalg.norm(u); v = np.cross(d, u); P = [p_+e/2*(i*u+j*v) for p_ in (a, b) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; s.ajoute(P, [[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7], [0, 3, 2, 1], [4, 5, 6, 7]], mat, val)
    def tour(s, x, z, prof, mat=BRIQUE, val=.25, n=20):
        """Un objet rond : prof = [(rayon, hauteur)…]."""
        P = [(x+r*C(2*math.pi*i/n), y, z+r*S(2*math.pi*i/n)) for r, y in prof for i in range(n)]; s.ajoute(P, [[j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i] for j in range(len(prof)-1) for i in range(n)], mat, val, True)
    def maison(s, x, z, l, p_, h, faite, tourne=0, val=.26, neige=.93, fen=None, chem=1, long_x=True, r=None, hc=1.25):
        """Murs de brique, toit à deux pans chargé de neige, cheminées. l : le long du faîte ; p_ : la profondeur."""
        q = lambda P: s._t(np.array(P, float), tourne, (x, z)); a, b = l/2, p_/2; c_ = [(-a, -b), (a, -b), (a, b), (-a, b)]; g_ = lambda u, v: (x+u, z+v) if long_x else (x+v, z+u); pt = lambda u, v, y: (g_(u, v)[0], y, g_(u, v)[1])
        B_ = [pt(u, v, 0) for u, v in c_]+[pt(u, v, h) for u, v in c_]+[pt(-a, 0, faite), pt(a, 0, faite)]; s.ajoute(q(B_), [[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], BRIQUE, val); s.ajoute(q(B_), [[5, 6, 9], [7, 4, 8]], BRIQUE, val)
        d, e = .35, .28; k = (faite-h)/b; T_ = lambda o: [pt(-a-d, -b-d, h-k*d+o), pt(a+d, -b-d, h-k*d+o), pt(a+d, 0, faite+o), pt(-a-d, 0, faite+o), pt(a+d, b+d, h-k*d+o), pt(-a-d, b+d, h-k*d+o)]
        s.ajoute(q(T_(0)+T_(e)), [[6, 7, 8, 9], [9, 8, 10, 11], [0, 1, 7, 6], [5, 4, 10, 11]], NEIGE, neige); s.ajoute(q(T_(0)+T_(e)), [[1, 2, 8, 7], [2, 4, 10, 8], [0, 3, 9, 6], [3, 5, 11, 9]], NEIGE, neige)
        for i in range(chem): u = -a+l*(i+.5)/chem+.1*l; cx, cz = g_(u, .18*b); Pc = [(cx+i_*.34, y, cz+j_*.34) for y in (h, faite+hc) for i_, j_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; s.ajoute(q(Pc), [[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], BRIQUE, val*.8); Pn = [(cx+i_*.42, y, cz+j_*.42) for y in (faite+hc, faite+hc+.25) for i_, j_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; s.ajoute(q(Pn), [[0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7], [4, 5, 6, 7]], NEIGE, neige)
        for u, y0, lw, hh, cote, mat, v_ in (fen or []):     # baies : position le long, allège, largeur, hauteur, face (-1 devant, 1 derrière)
            w_ = cote*(b+.03); s.ajoute(q([pt(u-lw/2-.10, w_, y0-.1), pt(u+lw/2+.10, w_, y0-.1), pt(u+lw/2+.10, w_, y0+hh+.12), pt(u-lw/2-.10, w_, y0+hh+.12)]), [[0, 1, 2, 3]], BOIS, .55); w_ = cote*(b+.06); s.ajoute(q([pt(u-lw/2, w_, y0), pt(u+lw/2, w_, y0), pt(u+lw/2, w_, y0+hh), pt(u-lw/2, w_, y0+hh)]), [[0, 1, 2, 3]], mat, v_)
            if mat != BOIS:
                w_ = cote*(b+.09); s.ajoute(q([pt(u-.03, w_, y0), pt(u+.03, w_, y0), pt(u+.03, w_, y0+hh), pt(u-.03, w_, y0+hh)]), [[0, 1, 2, 3]], BOIS, .4); s.ajoute(q([pt(u-lw/2, w_, y0+hh*.55), pt(u+lw/2, w_, y0+hh*.55), pt(u+lw/2, w_, y0+hh*.55+.06), pt(u-lw/2, w_, y0+hh*.55+.06)]), [[0, 1, 2, 3]], BOIS, .4); s.ajoute(q([pt(u-lw/2-.12, w_+cote*.10, y0-.1), pt(u+lw/2+.12, w_+cote*.10, y0-.1), pt(u+lw/2+.12, w_, y0), pt(u-lw/2-.12, w_, y0)]), [[0, 1, 2, 3]], NEIGE, neige)
    def chevalement(s, x, z, tourne=0, k=1., val=.09):
        """La tour du puits, 32 m : quatre pieds entretoisés, les jambes de force, deux molettes, la halle au pied."""
        q = lambda p_: tuple(s._t(np.array([[x+p_[0]*k, p_[1]*k, z+p_[2]*k]], float), tourne, (x, z))[0]); po = lambda a, b, e: s.poutre(q(a), q(b), e*k, FER, val); w = lambda y: 4.2-2.0*y/27
        for i in (-1, 1):
            for j in (-1, 1): po((i*4.2, 0, j*4.2), (i*2.2, 27, j*2.2), .62)
        Y = [0, 5.5, 10.5, 15, 19, 22.8, 27]
        for a, b in zip(Y, Y[1:]):
            for i, j in ((0, -1), (0, 1), (-1, 0), (1, 0)):
                f_ = lambda t, y: (t*w(y), y, j*w(y)) if i == 0 else (i*w(y), y, t*w(y)); po(f_(-1, a), f_(1, b), .26); po(f_(1, a), f_(-1, b), .26); po(f_(-1, b), f_(1, b), .34)
        for j in (-1, 1):
            po((17, 0, j*4.6), (2.2, 26, j*2.0), .66)
            for t in np.linspace(.12, .88, 7): po((17-14.8*t, 26*t, j*(4.6-2.6*t)), (17-14.8*(t+.1), 26*(t+.1), -j*(4.6-2.6*(t+.1))), .2)
        for a, b in (((-3.4, 27, -3.2), (4.2, 27, -3.2)), ((-3.4, 27, 3.2), (4.2, 27, 3.2)), ((-3.4, 27, -3.2), (-3.4, 27, 3.2)), ((4.2, 27, -3.2), (4.2, 27, 3.2))): po(a, b, .5); po((a[0], 28.1, a[2]), (b[0], 28.1, b[2]), .14)
        for i in (-3.2, 4.0):
            for j in (-3.0, 3.0): po((i, 27, j), (i, 34.2, j), .24)
        for zz in (-1.3, 1.3):
            R_ = 2.75; n = 28; c_ = lambda a, r=R_: (.4+r*C(a), 30.2+r*S(a), zz)
            for i in range(n): po(c_(2*math.pi*i/n), c_(2*math.pi*(i+1)/n), .34)
            for i in range(8): po(c_(0, 0), c_(2*math.pi*i/8), .14)
            po((.4, 32.9, zz), (-.2, 0, zz*.3), .10); po((.4+R_*.7, 32.1, zz), (30, 5, zz*.6), .08)
        P = [q(a) for a in ((-4.2, 34, -3.8), (5, 34, -3.8), (5, 34, 3.8), (-4.2, 34, 3.8), (.4, 36.4, -3.8), (.4, 36.4, 3.8))]; s.ajoute(P, [[0, 4, 5, 3], [1, 2, 5, 4], [0, 1, 4, 4], [3, 5, 2, 2]], NEIGE, .8)
    def cheminee(s, x, z, h, r, val=.16): s.tour(x, z, [(r*1.25, 0), (r*1.25, h*.06), (r, h*.065), (r*.66, h*.94), (r*.82, h*.945), (r*.86, h*.975), (r*.7, h), (r*.5, h)], BRIQUE, val)
    def fosse(s, x, z, tourne=0, vit=.5, r=None):
        """La fosse entière : les halles, leurs fenêtres, les cheminées, le chevalement, les estacades."""
        r = r or random.Random(3); c0 = len(s.P); q = lambda u, v: tuple(s._t(np.array([[x+u, 0, z+v]], float), tourne, (x, z))[0][[0, 2]])
        for u, v, l, p_, h, f_, ng in ((0, 10, 46, 17, 13, 18.5, 2), (-36, 4, 34, 15, 9, 13.5, 1), (31, 2, 24, 13, 7.5, 11, 1), (-62, 6, 20, 12, 6.5, 10, 1), (52, 8, 18, 12, 6, 9.2, 1), (-16, -9, 18, 9, 6, 9, 1)):
            fen = []; n = int(l//3.6)
            for e in range(1 if h < 9 else 2 if h < 12 else 3):
                for i in range(n): a = -l/2+l*(i+.5)/n; feu = r.random() < vit; fen.append((a, 1.5+e*3.9, 1.5, 2.3, -1, FEU if feu else VITRE, .9 if feu else .10))
            cx, cz = q(u, v); s.maison(cx, cz, l, p_, h, f_, tourne, .20+.05*r.random(), fen=fen, chem=ng)
        for u, v, h, e in ((-27, 24, 46, 2.3), (-18, 26, 40, 2.1), (40, 24, 36, 2.0)): cx, cz = q(u, v); s.cheminee(cx, cz, h, e)
        cx, cz = q(6, -4); s.chevalement(cx, cz, tourne)
        for i in range(9): a, b = q(22+i*6, -10), q(22+i*6, -6); s.poutre((a[0], 0, a[1]), (a[0], 6.5-i*.35, a[1]), .35, BOIS, .12); s.poutre((b[0], 0, b[1]), (b[0], 6.5-i*.35, b[1]), .35, BOIS, .12)
        a, b = q(18, -8), q(74, -8); s.poutre((a[0], 6.9, a[1]), (b[0], 3.6, b[1]), 2.6, BOIS, .16)
    def sol(s, hauteur, valeur, mat=NEIGE, z0=1.2, z1=900, nz=760, nx=620, marge=1.25):
        """Le terrain, maillé fin près de nous et large au loin. hauteur(x, z), valeur(x, z, pente) : des fonctions du monde."""
        z = np.geomspace(z0, z1, nz); t = np.linspace(-1, 1, nx)*W/2/s.f*marge; c, d = C(s.pan), S(s.pan); zz, tt = np.meshgrid(z, t, indexing='ij'); u, v = tt*zz, zz; x, zw = s.o[0]+u*c+v*d, s.o[2]-u*d+v*c; y = hauteur(x, zw).astype(float); P = np.stack([x, y, zw], -1); i = np.arange(nz*nx).reshape(nz, nx); F = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4)
        gx = np.gradient(y, axis=1)/np.maximum(np.gradient(u, axis=1), 1e-6); gz = np.gradient(y, axis=0)/np.maximum(np.gradient(zz, axis=0), 1e-6); s.ajoute(P.reshape(-1, 3), F, mat, valeur(x, zw, np.hypot(gx, gz)).reshape(-1), True)
    def gens(s, x, z, y=0, qui=K.HOMME, pose=None, tours=None, tourne=0, taille=1.72, clairs=(), noir=.13, **k):
        """Quelqu'un, à sa vraie taille ; tourne : 0 face à nous, 90 vers la droite, 180 de dos."""
        P, F, M = K.habille(qui, pose or K.DEBOUT, tours, **k); e = taille/(17.48 if qui == K.HOMME else 16.05 if qui == K.FEMME else 12.67); P = P-[0, P[:, 1].min(), 0]; a = math.radians(tourne); X, Z_ = P[:, 0]*C(a)+P[:, 2]*S(a), -P[:, 0]*S(a)+P[:, 2]*C(a)
        v = np.full(len(P), noir); tab = {K.PEAU: .42, K.VESTE: noir, K.PANTALON: noir*1.1, K.SOULIER: noir*.7, K.COIFFE: noir*.9, K.JUPE: noir, K.ECHARPE: noir*1.5}; tab.update({m: .96 for m in clairs})
        for m, b in tab.items(): v[np.unique(F[M == m])] = b
        s.ajoute(np.c_[x+X*e, y+P[:, 1]*e, z-Z_*e], F[:, ::-1], TISSU, v.astype('float32'), True)
    # --- la lumière et la prise de vue
    def photo(s, soleil=(-.6, .5, -.3), ciel=.42, force=.85, brume=0., lampes=(), ombres=True, res=3000, brume_ton=1., abri=None):
        """Renvoie la clarté (0 à 1), la matière, la distance et les arêtes, en pleine définition."""
        P, F, M, V = np.concatenate(s.P), np.concatenate(s.F), np.concatenate(s.M), np.concatenate(s.V); N = K.normales(P, F); w, h = W*SS, H*SS; E = s.ecran(P); E[:, :2] = E[:, :2]*SS
        vers = np.sign(((s.o-P)*N).sum(1)); A = np.c_[N, V].astype('float32'); Z, I, O = _photo(E.astype('float64'), A, F.astype('int64'), M, w, h); N_ = O[..., :3]; N_ = N_/np.maximum(np.linalg.norm(N_, axis=2, keepdims=True), 1e-6)
        yy, xx = np.mgrid[0:h, 0:w].astype('float32'); z = np.where(Z > 0, 1/np.maximum(Z, 1e-9), 1e6); u = (xx/SS-W/2)/s.f*z; v = -(yy/SS-s.hor)/s.f*z; c, d = C(s.pan), S(s.pan); X = np.stack([s.o[0]+u*c+z*d, s.o[1]+v, s.o[2]-u*d+z*c], -1).astype('float32'); vue = s.o-X; vue /= np.maximum(np.linalg.norm(vue, axis=2, keepdims=True), 1e-6); N_ = N_*np.where((N_*vue).sum(2) < 0, -1, 1)[..., None]
        l = np.array(soleil, float); l /= np.linalg.norm(l); nl = np.clip((N_*l).sum(2), 0, 1); om = np.ones((h, w), 'float32')
        if ombres:
            a = np.cross(l, (0, 1, 0)); a /= np.linalg.norm(a); b = np.cross(a, l); vis = E[:, 2] > 0; Q = np.stack([P@a, P@b, P@l], -1); ok = vis & (1/np.maximum(E[:, 2], 1e-6) < 420); lo, hi = Q[ok].min(0), Q[ok].max(0); k = (res-3)/max(hi[0]-lo[0], hi[1]-lo[1]); R = np.c_[(Q[:, 0]-lo[0])*k+1, (Q[:, 1]-lo[1])*k+1, Q[:, 2]-lo[2]+1]; R[~ok, 2] = -1; Zs = _photo(R, A, F.astype('int64'), M, res, res)[0]
            qx, qy, qz = (X@a-lo[0])*k+1, (X@b-lo[1])*k+1, X@l-lo[2]+1; bi = 1.9/k/np.maximum(nl, .07)+.02; om = sum((cv2.remap(Zs, (qx+i).astype('float32'), (qy+j).astype('float32'), cv2.INTER_NEAREST, borderValue=0) <= qz+bi).astype('float32') for i in (-1.5, -.5, .5, 1.5) for j in (-1.5, -.5, .5, 1.5))/16
        if abri: om = np.where(abri(X), 0, om).astype('float32')     # sous terre, jamais de soleil
        va = O[..., 3]; L_ = va*(ciel*(.62+.38*N_[..., 1])+force*nl*om)
        for (lx, ly, lz, int_) in lampes: dv = np.array([lx, ly, lz])-X; r2 = (dv**2).sum(2); L_ = L_+va*int_*np.clip((N_*dv).sum(2)/np.sqrt(r2+1e-6), 0, 1)/(r2+.15)
        L_ = np.where(I == FEU, .95, L_); ar = np.zeros((h, w), 'float32'); dz = np.abs(cv2.Laplacian(np.where(Z > 0, np.log(np.maximum(z, 1e-3)), 9).astype('float32'), cv2.CV_32F, ksize=3)); dn = sum(np.abs(cv2.Laplacian(N_[..., i].astype('float32'), cv2.CV_32F, ksize=3)) for i in range(3)); ar = np.clip(dz*4, 0, 1)*.9+np.clip(dn*.10-.10, 0, .5)*(I != NEIGE)*(I != CHARBON)*(I != TERRE); ar = np.where((I == TISSU) & (z > 12), ar*np.clip(12/z, .18, 1), ar); br = 1-np.exp(-z*brume) if brume else 0
        L_ = np.where(I > 0, L_*(1-br)+brume_ton*br, 1.); return np.clip(L_, 0, 1).astype('float32'), I, z.astype('float32'), (ar*(1-br)).astype('float32'), om


# ------------------------------------------------------------ le fusain fin
_g = lambda s: np.random.default_rng(s)
@lru_cache(None)
def papier(seed=1):
    """Le grain du papier et les coups de bâton, en pleine définition, toujours les mêmes."""
    h, w = H*SS, W*SS; r = _g(seed); n = lambda s_: (lambda a: (a-a.mean())/a.std())(flou(r.standard_normal((h, w)).astype('float32'), s_)); gr = .62*n(.9)+.38*n(2.1); return gr/gr.std()
def coups(a, l, seed):
    k = int(l)*2+1; ker = np.zeros((k, k), 'float32'); t = math.radians(a)
    for i in np.linspace(-l, l, int(l)*6): ker[int(round(l+i*S(t))), int(round(l+i*C(t)))] = 1
    b = cv2.filter2D(_g(seed).standard_normal((H*SS, W*SS)).astype('float32'), -1, ker/ker.sum()); b = flou(b, .7); return b/b.std()
def dessine(L_, aretes=None, angle=-50, seed=1, craie=None, ccol='#efa51f', gomme=None, contraste=1.12, papier_='#ece4d3', noir='#171513', grain=.105, hachure=.07, trait=.75):
    """De la clarté au dessin : des gris fondus, un grain fin dans les demi-teintes, des hachures discrètes, un trait net aux arêtes, la gomme pour les blancs."""
    D = np.clip((1-L_-.5)*contraste+.5, 0, 1); D = D*D*(3-2*D)*.45+D*.55; gr, co = papier(seed), coups(angle, 26, seed+1); mi = np.sqrt(np.clip(D*(1-D)*4, 0, 1)); x = D+(grain*gr+hachure*co)*(.25+.75*mi)*lisse(.015, .12, D)*lisse(1.0, .90, D)+.018*gr*(D > .9)
    if aretes is not None: x = np.maximum(x, np.clip(flou(aretes, .8)*trait*(1+.25*gr), 0, .96))
    x = np.clip(x, 0, .985); pa = np.array([int(papier_[i:i+2], 16) for i in (1, 3, 5)], 'float32')+(1.6*gr+2.5*bruit(H*SS, W*SS, 700, seed+5))[..., None]; im = pa
    if craie is not None: c = np.clip(craie*(1+.16*gr), 0, 1)[..., None]; im = im*(1-c)+np.array([int(ccol[i:i+2], 16) for i in (1, 3, 5)], 'float32')*c; x = x*(1-.97*np.clip(craie, 0, 1))
    im = im*(1-x[..., None])+np.array([int(noir[i:i+2], 16) for i in (1, 3, 5)], 'float32')*x[..., None]
    if gomme is not None: g_ = np.clip(gomme*(1+.20*gr), 0, 1)[..., None]; im = im*(1-g_)+(pa+4)*g_
    return cv2.resize(np.clip(im, 0, 255).astype('uint8'), (W, H), interpolation=cv2.INTER_AREA)
def nuages(seed, a=-12, haut=.55, lum=(.5, -.5), pas=(900, 220), calme=.5):
    """Un ciel : des masses éclairées d'un côté, étirées par le vent. Renvoie une clarté."""
    h, w = H*SS, W*SS; n = 3000; b = sum(bruit(n, n, (pas[0]/2**i, pas[1]/2**i), seed+i)*.5**i for i in range(7)); M_ = cv2.getRotationMatrix2D((n/2, n/2), a, 1); b = cv2.warpAffine(b, M_, (n, n), borderMode=cv2.BORDER_REFLECT)[n//2-h//2:n//2-h//2+h, n//2-w//2:n//2-w//2+w]; f_ = flou(b, 3); gx, gy = cv2.Sobel(f_, cv2.CV_32F, 1, 0, ksize=5), cv2.Sobel(f_, cv2.CV_32F, 0, 1, ksize=5); r = flou(gx*lum[0]+gy*lum[1], 2); r /= r.std()+1e-6
    return np.clip(haut+calme*.45*b+.055*r, 0, 1)
def svg(q): b = resvg_py.svg_to_bytes(svg_string=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#000"/><g fill="#fff">{q}</g></svg>', width=W*SS, height=H*SS); return np.asarray(Image.open(io.BytesIO(bytes(b))).convert('L')).astype('float32')/255
def panache(pts, e0, e1, seed, t=1., phase=0.):
    """Une fumée : des volutes qui grossissent et se défont. pts : sa route à l'écran. Renvoie (épaisseur, clarté)."""
    r = random.Random(seed); P_ = np.array(pts, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(P_, axis=0).T))]; d /= d[-1]; h, w = H*SS, W*SS; m = np.zeros((h, w), 'float32'); l = np.zeros((h, w), 'float32')
    for i in sorted(range(260), key=lambda i: (i/260+phase) % 1):
        u = ((i/260+phase) % 1)**.85; r = random.Random(seed*1000+i); e = (e0+(e1-e0)*u)*SS; x, y = np.interp(u, d, P_[:, 0])*SS+r.gauss(0, e*.5), np.interp(u, d, P_[:, 1])*SS+r.gauss(0, e*.42); R_ = e*r.uniform(.5, .95); x0, x1, y0, y1 = int(max(0, x-R_)), int(min(w, x+R_)), int(max(0, y-R_)), int(min(h, y+R_))
        if x1 <= x0 or y1 <= y0: continue
        yy, xx = np.mgrid[y0:y1, x0:x1]; q = 1-((xx-x)**2+(yy-y)**2)/R_**2; a = np.clip(q, 0, 1)**.7*(1-u*.72); s_ = np.clip(.5-.45*(xx-x)/R_-.40*(yy-y)/R_, 0, 1); m[y0:y1, x0:x1] = np.maximum(m[y0:y1, x0:x1], a); l[y0:y1, x0:x1] = l[y0:y1, x0:x1]*(1-a)+s_*a
    b = bruit(h, w, 70, seed, 5); return np.clip(flou(m, 5)*(1.05+.5*b), 0, 1)*t, np.clip(flou(l, 3)+.25*b, 0, 1)

@lru_cache(8)
def _grand_ciel(seed, a, haut, lum, pas, calme):
    n = 3600; b = sum(bruit(n, n, (pas[0]/2**i, pas[1]/2**i), seed+i)*.5**i for i in range(7)); b = cv2.warpAffine(b, cv2.getRotationMatrix2D((n/2, n/2), a, 1), (n, n), borderMode=cv2.BORDER_REFLECT); f_ = flou(b, 3); gx, gy = cv2.Sobel(f_, cv2.CV_32F, 1, 0, ksize=5), cv2.Sobel(f_, cv2.CV_32F, 0, 1, ksize=5); r = flou(gx*lum[0]+gy*lum[1], 2); return (haut+calme*.45*b+.055*r/(r.std()+1e-6)).astype('float32')
def ciel_qui_passe(dx, dy, seed, a=-12, haut=.55, lum=(.5, -.5), pas=(900, 220), calme=.5, k=1.):
    """Le même ciel, qui dérive (dx, dy en pixels d'affiche) ; k : un peu plus grand ou plus petit."""
    g_ = _grand_ciel(seed, a, haut, lum, pas, calme); n = g_.shape[0]; M_ = np.float32([[k, 0, W*SS/2-k*(n/2-dx*SS)], [0, k, H*SS/2-k*(n/2-dy*SS)]]); return np.clip(cv2.warpAffine(g_, M_, (W*SS, H*SS), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT), 0, 1)
