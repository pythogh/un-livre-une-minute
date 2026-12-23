"""Livre 8 · scènes en volume. Des maillages, une caméra, une à trois lumières dont une projette les ombres ; chaque matière a cinq tons de la palette,
posés en aplats francs, avec des hachures à l'entrée de l'ombre et un bord un peu irrégulier : la perspective est calculée, le rendu reste une affiche. Seuls les objets marqués ombre=True portent une ombre.
Repère : x à droite, y en haut, z devant, en mètres."""
import ctypes as C_, math, os, subprocess, functools
from pathlib import Path
import cv2, numpy as np
from commun import Cam, W, H, NN, NO, BN, BF, BL, BC, VE, VC, VF, VN, PA, PC, PF, PN, RO
_ici = Path(__file__).parent; _so = Path(f'/tmp/relief-{os.getuid()}.so')
if not _so.exists() or _so.stat().st_mtime < (_ici/'relief.c').stat().st_mtime: subprocess.run(['gcc', '-O3', '-march=native', '-ffast-math', '-shared', '-fPIC', '-o', str(_so), str(_ici/'relief.c'), '-lm'], check=True)
_L = C_.CDLL(str(_so)); _p = lambda a: a.ctypes.data_as(C_.c_void_p); _f = C_.c_float
rgb = lambda h: [int(h[i:i+2], 16) for i in (1, 3, 5)]

# ------------------------------------------------------------ matières : cinq tons, du creux au reflet ; (lueur propre, brillance, douceur, serrage)
MAT = {}; _RAMP = np.zeros((96, 15), 'float32'); _PROP = np.zeros((96, 4), 'float32')
def matiere(n, tons, lueur=0, brille=0, doux=.25, serre=30):
    i = MAT[n][0] if n in MAT else len(MAT); MAT[n] = (i,); _RAMP[i] = np.ravel([rgb(c) for c in tons]); _PROP[i] = lueur, brille, doux, serre
matiere('vert', ('#0d2733', '#1c4a58', '#3f8582', '#80bcb0', '#dcefe3')); matiere('vertf', ('#0a1c29', '#123540', '#1f5663', '#3f8582', '#80bcb0')); matiere('bleu', ('#0a1122', '#122c55', '#1a4880', '#2667aa', '#8fb8dc')); matiere('bleuf', ('#080d1a', '#0f1d3a', '#14305c', '#1f5290', '#5f92c8'))
matiere('ciel', ('#122c55', '#2a5c96', '#6f9fc9', '#a5c8dd', '#e4f0ee')); matiere('creme', ('#28304e', '#77717d', '#c0a888', '#eee0c6', '#fffaf0')); matiere('sable', ('#2a2a40', '#6d5c50', '#a98f6c', '#d3bd97', '#f7eedb')); matiere('peau', ('#2a2440', '#76503f', '#b78a62', '#e6cba4', '#fdf0dc'), doux=.4)
matiere('noir', ('#070b16', '#0d1426', '#16203a', '#24365f', '#6b93c4'), brille=.10, serre=22); matiere('cheveu', ('#060913', '#0b1120', '#131c34', '#213158', '#5580b5'), brille=.22, serre=26); matiere('menthe', ('#1c4a58', '#3f8582', '#80bcb0', '#bfdccf', '#f4faf2'))
matiere('sol', ('#0d2733', '#1c4a58', '#357a7a', '#6fb0a6', '#cfe6da'), brille=.18, serre=60); matiere('solb', ('#070c18', '#0d1a35', '#143056', '#235c98', '#83b1da'), brille=.22, serre=70); matiere('lampe', (PC,)*5, lueur=1); matiere('lueur', (VC,)*5, lueur=1); matiere('bleulampe', (BC,)*5, lueur=1); matiere('feu', ('#f2dfb8',)*5, lueur=1); matiere('rouge', ('#3a1620', '#7c3322', '#c3593b', '#d97a57', '#f2b496'))
matiere('terre', ('#1d1a2c', '#4b3a3a', '#8a6c52', '#c39f74', '#f2dcb0'), doux=.35); matiere('trou', (NN,)*5, lueur=1); matiere('laine', ('#0e1430', '#1b2a5a', '#2c4f8f', '#5b8dbd', '#cfe2ea'), doux=.45)
_g = np.random.default_rng(8); _b = _g.random((512, 512)).astype('float32'); _b = cv2.GaussianBlur(np.tile(_b, (3, 3)), (0, 0), .82)[512:1024, 512:1024]; _o = np.argsort(np.argsort(_b.ravel())); BRUIT = (_o/_o.size).reshape(512, 512).astype('float32').copy(order='C')
def _flou(s, g): q = cv2.GaussianBlur(np.tile(_g.random((512, 512)).astype('float32'), (3, 3)), (0, 0), s)[512:1024, 512:1024]; return (q-q.min())/(q.max()-q.min())
ONDE = np.ascontiguousarray(.62*_flou(17, 0)+.38*_flou(5, 0), 'float32')                    # l'irrégularité des bords
_xx, _yy = np.meshgrid(np.arange(W, dtype='float32'), np.arange(H, dtype='float32')); _dx, _dy = (cv2.resize(cv2.GaussianBlur(_g.normal(size=(170, 135)).astype('float32'), (0, 0), 1.6), (W, H), interpolation=cv2.INTER_CUBIC) for _ in range(2)); MAIN = (_xx+_dx*4.0, _yy+_dy*4.0)      # une coupe à la main : 1 à 3 pixels


# ------------------------------------------------------------ maillages : (points, normales, triangles)
def normales(V, T):
    n = np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]]); N = np.zeros_like(V)
    for i in range(3): np.add.at(N, T[:, i], n)
    return N/(np.linalg.norm(N, axis=1, keepdims=True)+1e-9)
def grille(P):
    """Surface à partir d'une grille de points (n, m, 3)."""
    n, m = P.shape[:2]; i = np.arange((n-1)*(m-1)); r, c = i//(m-1), i % (m-1); a = r*m+c; T = np.r_[np.c_[a, a+1, a+m], np.c_[a+1, a+m+1, a+m]]; V = P.reshape(-1, 3).astype('float32'); return V, normales(V, T), T
def tour(prof, n=40):
    """Solide tourné autour de y ; prof : [(rayon, hauteur)…]."""
    a = np.linspace(0, 2*np.pi, n+1); r = np.array(prof, float); P = np.stack([r[:, :1]*np.cos(a), np.repeat(r[:, 1:], n+1, 1), r[:, :1]*np.sin(a)], -1); V, _, T = grille(P)
    d = np.gradient(r, axis=0); nr = np.c_[d[:, 1], -d[:, 0]]; nr /= np.linalg.norm(nr, axis=1, keepdims=True)+1e-9; N = np.stack([nr[:, :1]*np.cos(a), np.repeat(nr[:, 1:], n+1, 1), nr[:, :1]*np.sin(a)], -1).reshape(-1, 3); return V, N.astype('float32'), T
@functools.lru_cache(512)
def pave(sx, sy, sz, r=.03, n=5):
    """Boîte aux arêtes adoucies, centrée ; sx, sy, sz : dimensions."""
    h = np.array([sx, sy, sz])/2; r = min(r, *(h*.98)); u = np.r_[-1, -1+1e-4, 1-1e-4, 1]; k = np.linspace(0, 1, n); VV, NN_, TT = [], [], []; o = 0
    for ax in range(3):
        for sg in (-1, 1):
            b, c = (ax+1) % 3, (ax+2) % 3; s = np.r_[-1-k[::-1]*0, 1]; tb = np.r_[-h[b]+r-r*np.tan(np.pi/4*k[::-1]), h[b]-r+r*np.tan(np.pi/4*k)]; tc = np.r_[-h[c]+r-r*np.tan(np.pi/4*k[::-1]), h[c]-r+r*np.tan(np.pi/4*k)]
            B, C0 = np.meshgrid(tb, tc, indexing='ij'); Q = np.zeros(B.shape+(3,)); Q[..., ax] = sg*h[ax]; Q[..., b] = B; Q[..., c] = C0; I = np.clip(Q, -(h-r), h-r); d = Q-I; d /= np.linalg.norm(d, axis=-1, keepdims=True)+1e-12; V, _, T = grille(I+r*d); VV.append(V); NN_.append(d.reshape(-1, 3)); TT.append(T+o); o += len(V)
    return np.concatenate(VV).astype('float32'), np.concatenate(NN_).astype('float32'), np.concatenate(TT)
def boule(rx, ry=None, rz=None, n=24, e=1.):
    """Ellipsoïde ; e < 1 : plus carré, comme un coussin."""
    ry, rz = ry or rx, rz or rx; s = lambda v: np.sign(v)*np.abs(v)**e; a = np.linspace(-np.pi/2, np.pi/2, n); b = np.linspace(0, 2*np.pi, 2*n+1); A, B = np.meshgrid(a, b, indexing='ij'); V, N, T = grille(np.stack([rx*s(np.cos(A))*s(np.cos(B)), ry*np.sin(A), rz*s(np.cos(A))*s(np.sin(B))], -1)); return V, normales_sans_couture(V, T), T
def normales_sans_couture(V, T):
    k = np.round(V, 4); u, inv = np.unique(k, axis=0, return_inverse=True); inv = inv.ravel(); n = np.cross(V[T[:, 1]]-V[T[:, 0]], V[T[:, 2]]-V[T[:, 0]]); N = np.zeros((len(u), 3))
    for i in range(3): np.add.at(N, inv[T[:, i]], n)
    N /= np.linalg.norm(N, axis=1, keepdims=True)+1e-9; return N[inv].astype('float32')
def tuyau(P, r, n=10):
    """Tube le long d'une ligne ; r : rayon, ou un rayon par point."""
    P = np.asarray(P, float); r = np.broadcast_to(r, len(P)); t = np.gradient(P, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True)+1e-9; u0 = np.cross(t[0], (0, 1, 0) if abs(t[0][1]) < .9 else (1, 0, 0)); u = [u0/np.linalg.norm(u0)]
    for i in range(1, len(P)): q = u[-1]-t[i]*(u[-1]@t[i]); u.append(q/(np.linalg.norm(q)+1e-9))      # le repère suit la ligne sans se retourner
    u = np.array(u); v = np.cross(t, u); a = np.linspace(0, 2*np.pi, n+1); return grille(P[:, None]+r[:, None, None]*(np.cos(a)[None, :, None]*u[:, None]+np.sin(a)[None, :, None]*v[:, None]))
def plan(x0, x1, z0, z1, y=0., n=2): X, Z = np.meshgrid(np.linspace(x0, x1, n), np.linspace(z0, z1, n), indexing='ij'); V, N, T = grille(np.stack([X, np.full_like(X, y), Z], -1)); return V, np.tile(np.float32([0, 1, 0]), (len(V), 1)), T
def modele(parts, pas=.014, k=.03, marge=.04, coupe=None):
    """Forme souple : cônes arrondis (a, b, ra, rb) fondus entre eux ; a, b en mètres."""
    from skimage.measure import marching_cubes
    A = np.array([p[0] for p in parts], float); B = np.array([p[1] for p in parts], float); R = np.array([p[2:4] for p in parts], float); lo = np.minimum(A, B).min(0)-R.max()-marge; hi = np.maximum(A, B).max(0)+R.max()+marge
    G = np.stack(np.meshgrid(*[np.arange(l, h+pas, pas) for l, h in zip(lo, hi)], indexing='ij'), -1).astype('float32'); acc = np.zeros(G.shape[:3], 'float32')
    for a, b, (ra, rb) in zip(A, B, R): d = b-a; q = G-a.astype('float32'); h = np.clip(q@d.astype('float32')/max(d@d, 1e-9), 0, 1); acc += np.exp(-(np.linalg.norm(q-h[..., None]*d.astype('float32'), axis=-1)-(ra+(rb-ra)*h))/k)
    s = -k*np.log(acc+1e-30)
    if coupe is not None: q0, n0 = (np.asarray(x, 'float32') for x in coupe); s = np.maximum(s, -((G-q0)@(n0/np.linalg.norm(n0))))      # un ourlet franc
    V, T, N, _ = marching_cubes(s, 0., spacing=(pas,)*3); V = (V+lo).astype('float32'); return V, normales(V, T).astype('float32')*-1, T


# ------------------------------------------------------------ placement
def pose(x=0, y=0, z=0, ry=0., rx=0., rz=0., k=1.):
    """Matrice : échelle, puis rotations rz, rx, ry (degrés), puis position."""
    a, b, c = map(math.radians, (rx, ry, rz)); X = np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]]); Y = np.array([[math.cos(b), 0, math.sin(b)], [0, 1, 0], [-math.sin(b), 0, math.cos(b)]]); Z = np.array([[math.cos(c), -math.sin(c), 0], [math.sin(c), math.cos(c), 0], [0, 0, 1]])
    M = np.eye(4); M[:3, :3] = Y@X@Z*np.broadcast_to(k, 3); M[:3, 3] = x, y, z; return M
def NN_L(N, M): return N@np.linalg.inv(M[:3, :3])
class Scene:
    def __init__(s): s.o = []; s.base = None           # base : un décalage commun à ce qui suit
    def met(s, m, mat, M=None, ombre=True, vu=True, dedans=False):
        """m : un maillage, ou une liste (maillage, matière) déjà montée. dedans : verre, on ne garde que la paroi du fond."""
        if isinstance(m, list):
            for a, b in m: s.met(a, mat.get(b, b) if isinstance(mat, dict) else b, M, ombre, vu, dedans)
            return s
        s.o.append((m, MAT[mat][0], M if s.base is None else s.base@(np.eye(4) if M is None else M), ombre, vu, dedans)); return s
    def monde(s, f, oeil=None):
        VV, NN_, TT, MM = [], [], [], []; o = 0
        for (V, N, T), m, M, omb, vu, ded in s.o:
            if not f(omb, vu): continue
            if M is not None: R = M[:3, :3]; V = (V@R.T+M[:3, 3]).astype('float32'); N = N@np.linalg.inv(R)
            if ded and oeil is not None: c = V.mean(0); q = V[T].mean(1); n = (N if M is None else NN_L(N, M))[T].mean(1); n = n*np.sign(((q-c)*n).sum()); T = T[(n*(oeil-q)).sum(1) <= 0]
            VV.append(V); NN_.append(N); TT.append(T+o); MM.append(np.full(len(T), m, 'uint8')); o += len(V)
        if not VV: return None
        return np.ascontiguousarray(np.concatenate(VV), 'float32'), np.ascontiguousarray(np.concatenate(NN_), 'float32'), np.ascontiguousarray(np.concatenate(TT), 'int32'), np.concatenate(MM)
def soleil(d, force=.8, vise=(0, 0, 0), cadre=8., doux=3., ombre=True): return dict(t=0, d=d, force=force, vise=vise, cadre=cadre, doux=doux, ombre=ombre)
def lampe(pos, force=.9, portee=4., vise=None, angle=110., doux=4., ombre=True): return dict(t=1, d=pos, force=force, portee=portee, vise=vise, angle=angle, doux=doux, ombre=ombre and vise is not None)
def _repere(k):
    k = np.asarray(k, float); k = k/np.linalg.norm(k); i = np.cross((0, 1, 0) if abs(k[1]) < .95 else (1, 0, 0), k); i /= np.linalg.norm(i); return np.stack([i, np.cross(k, i), k])
def rendu(sc, cam, lumieres, amb=(.16, .16, .0, .10), brume=(8, 40, .0, NN, NN), grain=.60, creux=(.28, 2.6), ss=1.6, larg=W, haut=H, profondeur=False):
    """amb : fond, ciel, côté, liseré. brume : (début, fin, force, haut, bas) ; ses couleurs sont aussi le fond. → image RVB."""
    w, h = round(larg*ss), round(haut*ss); q = w/W; V, N, T, M = sc.monde(lambda o, v: v, cam.o); att0 = np.c_[N, V].astype('float32'); Vc = ((V-cam.o)@cam.R.T).astype('float32'); zb = np.full(w*h, 1e9, 'float32'); att = np.zeros(w*h*6, 'float32'); mb = np.zeros(w*h, 'uint8')
    _L.raster(w, h, _p(Vc), _p(att0), _p(T), _p(M), len(T), _f(cam.f*q), _f(cam.cx*q), _f(cam.cy*q), 0, _p(zb), _p(att), _p(mb))
    SW = 2048; cartes = []; LL = np.zeros((max(1, len(lumieres)), 24), 'float32'); po = sc.monde(lambda o, v: o) if any(l['ombre'] for l in lumieres) else None
    for i, l in enumerate(lumieres):
        d = np.asarray(l['d'], float); LL[i, 0] = l['t']; LL[i, 4] = l['force']; LL[i, 6] = -1; LL[i, 5] = l.get('portee', 1)
        if l['t'] == 0: d = d/np.linalg.norm(d)
        LL[i, 1:4] = d
        if l['ombre'] and po is not None:
            if l['t'] == 0: R = _repere(-d); o = np.asarray(l['vise'], float)+d*60; f = SW/(2*l['cadre']); orth = 1; biais = .012*l['cadre']/8+.006
            else: R = _repere(np.asarray(l['vise'], float)-d); o = d; f = SW/2/math.tan(math.radians(l['angle']/2)); orth = 0; biais = .02
            z = np.full(SW*SW, 1e9, 'float32'); Vl = ((po[0]-o)@R.T).astype('float32'); _L.raster(SW, SW, _p(Vl), None, _p(po[2]), None, len(po[2]), _f(f), _f(SW/2), _f(SW/2), orth, _p(z), None, None)
            LL[i, 6] = len(cartes); LL[i, 7] = l['doux']*.28; LL[i, 8] = f; LL[i, 9:12] = o; LL[i, 12:21] = R.ravel(); LL[i, 21] = orth; LL[i, 22] = biais; cartes.append(z)
    sm = np.concatenate(cartes) if cartes else np.zeros(1, 'float32'); ao = np.ones(w*h, 'float32')
    if creux: _L.creux(w, h, _p(zb), _p(att), _f(cam.f*q), _f(creux[0]), _p(BRUIT), 512, _f(creux[1]), _p(ao)); ao = np.ascontiguousarray(cv2.blur(ao.reshape(h, w), (7, 7)).ravel())
    fog = np.float32([brume[0], brume[1], brume[2], 0, *rgb(brume[3]), 0, *rgb(brume[4]), 0, .10, 0, 0, 0, 1/(13.*ss)]); out = np.zeros(w*h*3, 'uint8'); am = np.float32(amb); co = np.float32(cam.o)
    _L.ombrage(w, h, _p(zb), _p(att), _p(mb), _p(co), _f(cam.f*q), _p(LL), len(lumieres), _p(sm), SW, _p(_RAMP), _p(_PROP), _p(am), _p(fog), _p(BRUIT), _p(ONDE), 512, _p(ao), _f(grain), _p(out))
    im = cv2.resize(out.reshape(h, w, 3), (larg, haut), interpolation=cv2.INTER_AREA); im = cv2.remap(im, *MAIN, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101)
    return (im, cv2.remap(cv2.resize((zb.reshape(h, w) < 1e8).astype('uint8')*255, (larg, haut), interpolation=cv2.INTER_AREA), *MAIN, cv2.INTER_LINEAR)) if profondeur else im


# ------------------------------------------------------------ caméra et images
def vise(o, cible, f=1000, cx=540, cy=680, roulis=0.):
    d = np.asarray(cible, float)-np.asarray(o, float); return Cam(o, math.degrees(math.atan2(-d[1], math.hypot(d[0], d[2]))), math.degrees(math.atan2(d[0], d[2])), f, cx, cy, roulis)
def teindre(n, tons, lueur=None):
    """Change les tons d'une matière pour cette image."""
    i = MAT[n][0]; _RAMP[i] = np.ravel([rgb(c) if isinstance(c, str) else c for c in tons])
    if lueur is not None: _PROP[i, 0] = lueur
def fondu(im, k, c=NN):
    """Vers une couleur : 0 l'image, 1 la couleur."""
    return im if k <= 0 else cv2.addWeighted(im, 1-min(1, k), np.full_like(im, rgb(c)), min(1, k), 0)
def pose_sur(im, svg):
    """Quelques traits de dessin par-dessus une image (pluie, faisceaux, lettres)."""
    import io, resvg_py
    from PIL import Image
    a = np.asarray(Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{svg}</svg>', width=W, height=H))).convert('RGBA')).astype('float32'); k = a[..., 3:]/255; return (im*(1-k)+a[..., :3]*k).astype('uint8')
def colle(im, tex, coins):
    """Colle une image RVBA (un texte) sur un quadrilatère de l'écran : haut gauche, haut droit, bas droit, bas gauche."""
    h, w = tex.shape[:2]; a = cv2.warpPerspective(tex, cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32(coins)), (W, H), flags=cv2.INTER_AREA).astype('float32'); k = a[..., 3:]/255; return (im*(1-k)+a[..., :3]*k).astype('uint8')
