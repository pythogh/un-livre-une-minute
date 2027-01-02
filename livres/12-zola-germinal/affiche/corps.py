"""Les gens de Germinal : de vrais corps en volume (corps.npz : homme, femme, jeune fille ; MakeHuman, libre de droits, CC0), qu'on fait poser puis qu'on habille.
Une pose = la direction de chaque membre, dans le repère du corps : x vers sa gauche, y vers le haut, z devant lui. Longueurs et articulations ne changent jamais.
rendu(...) renvoie la silhouette, la matière de chaque pixel et le côté éclairé ; le fusain dessine par-dessus."""
import math
from functools import lru_cache
from pathlib import Path
import numpy as np
from numba import njit
from scipy.interpolate import CubicSpline
from scipy.sparse import csr_matrix
_d = np.load(Path(__file__).with_name('corps.npz')); VS, F_, G_, JS = _d['V'].astype('float32'), _d['F'].astype('int32'), _d['G'], _d['J'].astype('float32'); IW, WW = _d['I'].astype('int32'), _d['W'].astype('float32'); B = {str(n): i for i, n in enumerate(_d['B'])}; PAR = _d['P']
HOMME, FEMME, FILLE = 0, 1, 2
PEAU, VESTE, PANTALON, SOULIER, COIFFE, JUPE, ECHARPE = 1, 2, 3, 4, 5, 6, 7
NV = VS.shape[1]
def _poids(*mots): k = [i for n, i in B.items() if any(m in n for m in mots)]; return (WW*np.isin(IW, k)).sum(1)
JAMBE, PIED, MAIN, TETE = _poids('upperleg', 'lowerleg'), _poids('foot', 'toe'), _poids('wrist', 'finger', 'metacarpal'), _poids('head', 'neck02', 'neck03', 'jaw', 'eye', 'oris', 'levator', 'tongue', 'risorius', 'temporalis', 'oculi', 'orbicularis', 'special')
BRAS = _poids('upperarm', 'lowerarm'); _e = np.r_[F_[:, [0, 1]], F_[:, [1, 2]], F_[:, [2, 3]], F_[:, [3, 0]]]; _e = np.r_[_e, _e[:, ::-1]]; _e = _e[_e[:, 0] != _e[:, 1]]
ADJ = csr_matrix((np.ones(len(_e), 'float32'), (_e[:, 0], _e[:, 1])), (NV, NV)); ADJ.data[:] = 1; DEG = np.maximum(np.asarray(ADJ.sum(1)).ravel(), 1)
unit = lambda v: v/max(1e-9, np.linalg.norm(v))
def _rot(a, u):
    c, s = math.cos(a), math.sin(a); x, y, z = u; return np.array([[c+x*x*(1-c), x*y*(1-c)-z*s, x*z*(1-c)+y*s], [y*x*(1-c)+z*s, c+y*y*(1-c), y*z*(1-c)-x*s], [z*x*(1-c)-y*s, z*y*(1-c)+x*s, c+z*z*(1-c)]])
def _vers(a, b):
    a, b = unit(a), unit(b); v = np.cross(a, b); n = np.linalg.norm(v); return np.eye(3) if n < 1e-6 else _rot(math.atan2(n, float(a@b)), v/n)
SUITE = {f'{a}.{c}': f'{b}.{c}' for a, b in (('upperleg01', 'lowerleg01'), ('lowerleg01', 'foot'), ('upperarm01', 'lowerarm01'), ('lowerarm01', 'wrist')) for c in 'LR'}      # un membre va d'une articulation à la suivante
def os_(qui, pose, tours=None):
    """Place le squelette. pose : {os: direction} ; tours : {os: (axe, degrés)}, appliqué avant la direction."""
    J = JS[qui].astype('float64'); n = len(J); R = np.zeros((n, 3, 3)); H = np.zeros((n, 3)); noms = {i: k for k, i in B.items()}
    for i in range(n):
        k = PAR[i]; Rp = R[k] if k >= 0 else np.eye(3); H[i] = H[k]+R[k]@(J[i, 0]-J[k, 0]) if k >= 0 else J[i, 0]; nom = noms[i]
        if tours and nom in tours: ax, a = tours[nom]; Rp = _rot(math.radians(a), unit(np.array(ax, float)))@Rp
        cot = nom[-1]
        if f'tors.{cot}' in pose and nom[:-2] in ('lowerarm02', 'wrist'):      # l'avant-bras tourne sur lui-même, moitié moitié
            e_ = J[B[f'wrist.{cot}'], 0]-J[B[f'lowerarm01.{cot}'], 0]; Rp = _rot(math.radians(pose[f'tors.{cot}']*.5), unit(Rp@e_))@Rp
        if f'serre.{cot}' in pose and nom[:6] == 'finger': Rp = Rp@_rot(math.radians(pose[f'serre.{cot}']*_PLI[nom][1]), _PLI[nom][0])      # les doigts se referment autour du manche
        if nom in pose: Rp = _vers(Rp@((J[B[SUITE[nom]], 0] if nom in SUITE else J[i, 1])-J[i, 0]), np.array(pose[nom], float))@Rp
        R[i] = Rp
    return R, H, J
def _pli():
    """L'axe autour duquel chaque doigt se plie, et de combien quand la main serre un manche."""
    r = {}
    for c in 'LR':
        h = lambda d, n: JS[0][B[f'finger{d}-{n}.{c}']].astype(float); k = unit(h(2, 1)[0]-h(5, 1)[0])
        for d in range(1, 6):
            a, b = unit(h(d, 1)[1]-h(d, 1)[0]), unit(h(d, 3)[1]-h(d, 3)[0]); x = np.cross(a, b)
            if d > 1: x = k*np.sign(x@k)
            for n in (1, 2, 3): r[f'finger{d}-{n}.{c}'] = (unit(x), (58, 88, 52)[n-1] if d > 1 else (16, 34, 40)[n-1])
    return r
_PLI = _pli()
def tient(qui, pose, tours, cote, d):
    """La main se referme sur un manche dirigé selon d (repère du corps) : on tourne l'avant-bras jusqu'à ce que les phalanges s'alignent. Renvoie (pose, le centre de la paume)."""
    d = unit(np.array(d, float)); best = None; q = {k: v for k, v in pose.items() if not (k.startswith('finger') and k.endswith(cote))}; q[f'serre.{cote}'] = 1.
    for a in range(-170, 180, 10):
        q[f'tors.{cote}'] = a; R, H, J = os_(qui, q, tours); k = unit(H[B[f'finger2-1.{cote}']]-H[B[f'finger5-1.{cote}']]); n = k@d-.0022*abs(a)
        if best is None or n > best[0]: best = (n, a)
    q[f'tors.{cote}'] = best[1]; R, H, J = os_(qui, q, tours); p = lambda m, e=0: H[B[f'finger{m}.{cote}']]; c = (p('2-1')+p('3-1')+p('4-1')+p('5-1')+p('2-3')+p('3-3')+p('4-3')+p('5-3'))/8; return q, c, math.degrees(math.acos(min(1, best[0]+.0022*abs(best[1]))))
def normales(P, F):
    a = np.cross(P[F[:, 2]]-P[F[:, 0]], P[F[:, 3]]-P[F[:, 1]]); N = np.zeros_like(P)
    for j in range(4): np.add.at(N, F[:, j], a)
    return N/np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-9)
def _lisse(P, m, n):
    for _ in range(n): Q = (ADJ@P)/DEG[:, None]; P = np.where(m[:, None], P*.35+Q*.65, P)
    return P


# ------------------------------------------------------------ les vêtements
def habille(qui, pose, tours=None, coiffe='casquette', jupe=False, ampleur=1., mains=True):
    """Renvoie (points, faces, matières)."""
    R, H, J = os_(qui, pose, tours); V = VS[qui]; P = np.zeros((NV, 3))
    for j in range(IW.shape[1]): i = IW[:, j]; P += WW[:, j, None]*(np.einsum('nij,nj->ni', R[i], V-J[i, 0])+H[i])
    k = (V[:, 1].max()-V[:, 1].min())/17.5; corps = np.zeros(NV, bool); corps[np.unique(F_[G_ == 0])] = True; jp = ~corps
    y = V[:, 1]; cou = y > J[B['neck01'], 0, 1]+.15*k; tronc = corps & ~cou & (PIED < .5) & (MAIN < .5); jam = corps & (JAMBE+PIED > .5) & (PIED < .5); pied = corps & (PIED >= .5)
    P = _lisse(P, tronc, 20); P = _lisse(P, pied, 5); P = _lisse(P, jp, 4); N = normales(P, F_); e = np.zeros(NV)
    hy, gy, cy = J[B['upperleg01.L'], 0, 1], J[B['lowerleg01.L'], 0, 1], J[B['foot.L'], 0, 1]; t = np.clip((hy-y)/(hy-cy), 0, 1)
    e[tronc] = .20; e[corps & (BRAS > .5)] = .24; av = np.clip((J[B['lowerarm01.L'], 0, 0]-np.abs(V[:, 0]))/-1.6, 0, 1); e += np.where(corps & (BRAS > .5), av*.13, 0)
    e = np.where(jam, .20+.34*np.clip((t-.25)/.6, 0, 1), e); e = np.where(pied, .17, e); e = np.where(jp, .22, e); P2 = P+N*(e*k*ampleur)[:, None]
    f = F_; m = np.full(len(f), PEAU); q = lambda c: c[f].mean(1); m[q(tronc) > .5] = VESTE; m[(q(jam) > .5)] = PANTALON; m[(q(PIED) >= .5)] = SOULIER; m[(m == PEAU) & (q(cou.astype(float)) < .5) & (q(MAIN) < .5) & (q(JAMBE+PIED) > .4)] = PANTALON; m[(m == PEAU) & (q(cou.astype(float)) < .5) & (q(MAIN) < .6)] = VESTE; yf = y[f].mean(1); m[(G_ == 0) & (yf < hy+.1*k) & (m == VESTE) & (q(BRAS) < .3)] = PANTALON; m[G_ == 1] = JUPE if jupe else VESTE
    garde = np.ones(len(f), bool); garde[(G_ == 1) & (yf < (hy-7.4*k if jupe else hy-1.25*k))] = False; garde[(G_ == 1) & (yf > hy+1.8*k)] = False
    if not mains: garde[q(MAIN) > .5] = False
    FF, MM = [f[garde]], [m[garde]]; PP = [P2]; n = NV
    def ajoute(pts, fa, mat, os__, envers=False):
        nonlocal n; fa = np.asarray(fa)[:, ::-1] if envers else fa
        i = B[os__]; PP.append((np.asarray(pts)-J[i, 0])@R[i].T+H[i]); FF.append(np.asarray(fa)+n); MM.append(np.full(len(fa), mat)); n += len(pts)
    def nappe(fn, nu, nv, ferme=True):
        pts = [fn(u/nu*2*math.pi if ferme else u/(nu-1), v/(nv-1)) for v in range(nv) for u in range(nu)]; fa = [[v*nu+u, v*nu+(u+1) % nu, (v+1)*nu+(u+1) % nu, (v+1)*nu+u] for v in range(nv-1) for u in range(nu if ferme else nu-1)]; return pts, fa
    ht = V[corps, 1].max(); s = k if qui != FILLE else k*1.12; zz = V[corps & (y > ht-1.1*s) & (y < ht-.4*s)][:, 2]; zt = (zz.min()+zz.max())/2
    if coiffe == 'casquette':                                # un bandeau, un fond mou qui déborde, une petite visière
        def fond(u, v): i_ = int(round(v*6)); r = [.98, 1.06, 1.16, 1.15, .96, .54, .02][i_]; h = [-.86, -.62, -.40, -.16, .04, .15, .19][i_]; return ((r*.90*math.sin(u)+.05*i_/6)*s, ht+(h-(.05+.20*min(1, i_/3))*math.cos(u)*r)*s, zt+(r*1.10*math.cos(u)+.10*min(1, i_/3))*s)
        def vis(u, v): a = (u-.5)*2.1; r = 1.0+.42*v*math.cos(a*.72); return (r*.90*math.sin(a)*s, ht+(-.84-.26*v*math.cos(a))*s, zt+(r*1.10*math.cos(a)+.02)*s)
        ajoute(*nappe(fond, 28, 7), COIFFE, 'head'); ajoute(*nappe(vis, 15, 4, False), COIFFE, 'head')
    elif coiffe == 'beguin':                                 # le béguin des mineuses : une coiffe serrée, nouée sur la nuque
        def bg(u, v): a = v*math.pi*.60; r = math.sin(a) if v else .02; d_ = math.cos(u); ar = max(0, -d_); ch_ = .52*ar**3*math.exp(-((v-.62)/.20)**2); bo = .10*max(0, v-.86)/.14; return ((1.0*r+bo)*math.sin(u)*s, ht+(-.86+1.02*math.cos(a)-.42*v*v*ar-.10*ch_)*s, zt+((1.20*r+bo+ch_)*d_-.12)*s)
        ajoute(*nappe(bg, 28, 9), COIFFE, 'head', True)
    elif coiffe == 'fichu':                                  # un châle sur la tête et les épaules
        def fi(u, v): r = [.02, .62, .94, 1.0, .90, 1.05, 1.55][int(round(v*6))]; h = [.20, .05, -.45, -1.1, -1.9, -2.5, -3.0][int(round(v*6))]; dz = .42 if math.cos(u) > .55 and 1 < v*6 < 4.5 else 0; return (.94*r*math.sin(u)*s, ht+h*s, zt+(1.14*r*math.cos(u)-.16-dz)*s)
        ajoute(*nappe(fi, 28, 7), COIFFE, 'head', True)
    elif coiffe == 'cheveux':
        def ch(u, v): a = v*math.pi*.56; r = math.sin(a) if v else .02; f_ = 1 if math.cos(u) < .2 else 1-.25*v; return (.97*r*math.sin(u)*s, ht+(-.86+1.0*math.cos(a)*f_)*s, zt+(1.20*r*math.cos(u)-.10)*s)
        ajoute(*nappe(ch, 28, 8), COIFFE, 'head', True)
    # le col relevé
    c0 = J[B['neck01'], 0]
    def col(u, v):                                           # le cache-nez, roulé autour du cou
        b = v*2*math.pi; r = .74+.07*math.sin(3*u+1); w_ = .27+.05*math.sin(5*u); return (c0[0]+(r+w_*math.cos(b))*1.05*math.sin(u)*k, c0[1]+(.16+w_*1.25*math.sin(b)-.26*math.cos(u)+.06*math.sin(2*u))*k, c0[2]+((r+w_*math.cos(b))*math.cos(u)+.06)*k)
    if coiffe != 'fichu': ajoute(*nappe(col, 28, 11), ECHARPE, 'neck01')
    return np.concatenate(PP), np.concatenate(FF), np.concatenate(MM)


# ------------------------------------------------------------ la photo
@njit(cache=True)
def _trame(P, N, F, M, W, H):
    Z = np.full((H, W), -1e9, np.float32); I = np.zeros((H, W), np.uint8); O = np.zeros((H, W, 3), np.float32)
    for k in range(F.shape[0]):
        for t in range(2):
            a, b, c = F[k, 0], F[k, 1+t], F[k, 2+t]; ax, ay, bx, by, cx, cy = P[a, 0], P[a, 1], P[b, 0], P[b, 1], P[c, 0], P[c, 1]; d = (bx-ax)*(cy-ay)-(cx-ax)*(by-ay)
            if abs(d) < 1e-9: continue
            for y in range(max(0, int(min(ay, by, cy))), min(H-1, int(max(ay, by, cy))+1)+1):
                for x in range(max(0, int(min(ax, bx, cx))), min(W-1, int(max(ax, bx, cx))+1)+1):
                    u = ((x-ax)*(cy-ay)-(cx-ax)*(y-ay))/d; v = ((bx-ax)*(y-ay)-(x-ax)*(by-ay))/d
                    if u < -1e-4 or v < -1e-4 or u+v > 1.0001: continue
                    z = P[a, 2]+u*(P[b, 2]-P[a, 2])+v*(P[c, 2]-P[a, 2])
                    if z > Z[y, x]:
                        Z[y, x] = z; I[y, x] = M[k]
                        for j in range(3): O[y, x, j] = N[a, j]*(1-u-v)+N[b, j]*u+N[c, j]*v
    return Z, I, O
def rendu(W, H, x, y, h, qui=HOMME, pose=None, tours=None, tourne=90, plonge=0, roule=0, ref=None, points=(), **k):
    """Le corps debout mesure h pixels ; (x, y) : le sol entre ses pieds. tourne : 0 de face, 90 vers la droite, 180 de dos. plonge : la caméra au-dessus."""
    P, F, M = habille(qui, pose or {}, tours, **k); V = VS[qui]; hm = ref or 17.48; e = h/hm; a, b = math.radians(tourne), math.radians(plonge)
    sol = P[:, 1].min(); P = P-np.array([0, sol, 0]); Ry = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]]); Rx = np.array([[1, 0, 0], [0, math.cos(b), -math.sin(b)], [0, math.sin(b), math.cos(b)]]); Q = P@(Rx@Ry).T; N = normales(Q, F)
    S_ = np.c_[x+Q[:, 0]*e, y-Q[:, 1]*e, Q[:, 2]*e]; r = _trame(S_, N, F.astype('int64'), M.astype('uint8'), W, H)
    if not points: return r
    Ro, Ho, J = os_(qui, pose or {}, tours); pt = {}
    for n in points: i = B[n]; q = (Rx@Ry)@(Ho[i]-np.array([0, sol, 0])); pt[n] = (x+q[0]*e, y-q[1]*e)
    return (*r, pt)


# ------------------------------------------------------------ les poses
d2 = lambda av, cote=0.: (math.sin(math.radians(cote)), -math.cos(math.radians(av))*math.cos(math.radians(cote)), math.sin(math.radians(av))*math.cos(math.radians(cote)))      # un membre qui pend : degrés vers l'avant, degrés vers l'extérieur
def penche(tronc=0, tete=0, tourne=0):
    """Le buste plie vertèbre par vertèbre ; la tête a son propre angle."""
    t = {n: ((1, 0, 0), tronc/4) for n in ('spine04', 'spine03', 'spine02', 'spine01')}; t['neck01'] = ((1, 0, 0), tete*.5); t['head'] = ((1, 0, 0), tete*.5); return t
_f = JS[0][B['foot.L']]; _PLAT = math.atan2(_f[0, 1]-_f[1, 1], _f[1, 2]-_f[0, 2])      # la pente de l'os du pied quand la semelle est à plat
def membres(G, D, bg, bd, poing=0):
    """G, D : (cuisse, genou, écart, pied) en degrés ; bg, bd : (bras avant, écart, avant-bras avant, avant-bras vers l'extérieur)."""
    q = {}
    for s, (c, g, e, pi) in (('L', G), ('R', D)): sg = 1 if s == 'L' else -1; q[f'upperleg01.{s}'] = d2(c, sg*e); q[f'lowerleg01.{s}'] = d2(c-g, sg*e*.6); a = math.radians(pi)+_PLAT; q[f'foot.{s}'] = (sg*.10, -math.sin(a), math.cos(a))
    for s, pi in (('L', G[3]), ('R', D[3])):
        if pi > 2:                                           # le talon monte : les orteils restent au sol
            for n in B:
                if n.startswith('toe') and n.endswith(s) and '-1' in n: v = JS[0][B[n], 1]-JS[0][B[n], 0]; q[n] = (float(v[0]), float(v[1]), float(v[2]))
    for s, (a, e, f, g) in (('L', bg), ('R', bd)): sg = 1 if s == 'L' else -1; q[f'upperarm01.{s}'] = d2(a, sg*e); q[f'lowerarm01.{s}'] = d2(f, sg*g)
    for s, sg in (('L', 1), ('R', -1)):                      # la main : 0 souple, 1 fermée
        av = np.array(q[f'lowerarm01.{s}']); de = unit(np.cross(av, (sg*1., 0, 0))); de = de if de[2] > 0 else -de; w_ = poing[0 if s == 'L' else 1] if isinstance(poing, tuple) else poing
        q[f'wrist.{s}'] = tuple(av)
        for j in range(1, 6):
            for n_ in (1, 2, 3): an = math.radians((14+12*n_)*(1-w_)+(20+62*(n_-1))*w_ if j > 1 else 18+20*w_*n_); q[f'finger{j}-{n_}.{s}'] = tuple(av*math.cos(an)+de*math.sin(an))
    return q
POCHES = ((-18, 13, 30, -12), (-18, 13, 30, -12))
_T = [0, .10, .25, .40, .50, .62, .75, .88, 1.0]                # une vraie marche : la hanche, le genou, le pied au fil du pas
_C, _G, _P = (CubicSpline(_T, v, bc_type='periodic') for v in ([27, 24, 9, -8, -17, -9, 16, 29, 27], [4, 15, 11, 5, 11, 44, 61, 25, 4], [-18, -4, 0, 4, 24, 50, 18, -10, -18]))
def marche(f, vent=0., bras=POCHES, poing=0):
    """Un pas, d'après une vraie marche. f : de 0 à 1 ; vent : il lutte."""
    def jambe(f): f %= 1; return float(_C(f))*(1+.10*vent), max(2, float(_G(f)))+8*vent, 3, float(_P(f))
    return membres(jambe(f), jambe(f+.5), *bras, poing), penche(5+24*vent, 2+10*vent)

DEBOUT = membres((2, 3, -1, 0), (-2, 3, -1, 0), *POCHES)
def assis(bras=((38, 10, 84, -16), (38, 10, 84, -16)), dos=22, tete=16, cuisse=84, genou=86): return membres((cuisse, genou, 6, 0), (cuisse, genou, 6, 0), *bras), penche(dos, tete)
def blotti(): return membres((118, 142, 2, 0), (112, 138, 2, 0), (52, 4, 86, -34), (52, 4, 84, -34), .3), penche(52, 22)
def pousse():
    """Elle pousse une berline : tout le corps en oblique, les bras tendus, la jambe arrière qui chasse."""
    q = membres((52, 62, 3, 0), (-34, 14, 3, 44), (62, 8, 84, 0), (66, 8, 86, 0), .2); t = penche(34, -42); t['root'] = ((1, 0, 0), 34); return q, t
def leve(f=.0, g=150, d=None, tronc=-4):
    """Il crie, un bras levé, le poing fermé ; d : l'autre bras aussi."""
    q, t = marche(f); q.update({k: v for k, v in membres((0, 0, 0, 0), (0, 0, 0, 0), (-14, 17, 30, -10), (g, 12, g+14, -4), (0, 1)).items() if 'arm' in k or 'finger' in k or 'wrist' in k}); t.update(penche(tronc, -8)); return q, t

def jambe_plantee(qui, f, avant, arriere, haut, pose_=.60, leve_=.9, roule=((0, -16), (.12, 0), (.36, 0), (.60, 44)), rebond=0.):
    """Une jambe calculée depuis le pied : tant qu'il est posé, il recule à vitesse constante sous le corps (donc il ne glisse pas), roule du talon à la pointe, puis passe. Renvoie (cuisse, genou, pied) en degrés."""
    J = JS[qui]; a = lambda n: J[B[n], 0].astype(float); L1, L2 = np.linalg.norm(a('lowerleg01.L')-a('upperleg01.L')), np.linalg.norm(a('foot.L')-a('lowerleg01.L')); k = (L1+L2)/8.61; hc, ta, po = .78*k, .55*k, 1.45*k      # la cheville : sa hauteur, le talon derrière, la plante devant
    f %= 1; T, V_ = zip(*roule); z0, z1 = avant*(L1+L2), arriere*(L1+L2); H = haut*(L1+L2)+hc+rebond*k*(-math.cos(4*math.pi*(f-.02)))
    def pied(u): p_ = math.radians(float(np.interp(u, T, V_))); z = z0+(z1-z0)*u/pose_; pv = po if p_ > 0 else -ta; return z+pv-pv*math.cos(p_)+hc*math.sin(p_), hc*math.cos(p_)+pv*math.sin(p_), p_
    if f <= pose_: z, y, p_ = pied(f)
    else: u = (f-pose_)/(1-pose_); w = u*u*(3-2*u); A_, B_ = pied(pose_), pied(0); z = A_[0]+(B_[0]-A_[0])*w; y = A_[1]+(B_[1]-A_[1])*w+leve_*k*math.sin(math.pi*u)*(1-.35*u); p_ = A_[2]*(1-u)**1.6+B_[2]*w
    d = H-y; r = min(math.hypot(z, d), (L1+L2)*.9985); al = math.atan2(z, d); b_ = math.acos((L1*L1+r*r-L2*L2)/(2*L1*r)); g_ = math.pi-math.acos((L1*L1+L2*L2-r*r)/(2*L1*L2)); return math.degrees(al+b_), math.degrees(g_), math.degrees(p_)
def _jambes(q, qui, f, ecart, **k):
    for s, u in (('L', f), ('R', f+.5)): a, b_, p_ = jambe_plantee(qui, u, **k); m = membres((a, b_, ecart, p_), (0, 0, 0, 0), *POCHES); m = {n: (v if s == 'L' else (-v[0], v[1], v[2])) for n, v in m.items()}; q.update({f'{n}.{s}': m[f'{n}.L'] for n in ('upperleg01', 'lowerleg01', 'foot')}); [q.pop(n) for n in [*q] if n.startswith('toe') and n.endswith(s)]; q.update({n[:-1]+s: v for n, v in m.items() if n.startswith('toe') and n.endswith('L')})
    return q
MARCHE = dict(avant=.35, arriere=-.49, haut=.958, rebond=.20, leve_=.7, roule=((0, -14), (.07, 0), (.38, 0), (.60, 48)))
POUSSE = dict(avant=.20, arriere=-.66, haut=.80, pose_=.60, leve_=.9, roule=((0, 0), (.22, 8), (.60, 50)))
def avancee(qui, d):
    """La distance d'un cycle entier (deux pas), pour une taille de 1 : constante, c'est le recul du pied posé."""
    J = JS[qui]; a = lambda n: J[B[n], 0].astype(float); return (d['avant']-d['arriere'])*(np.linalg.norm(a('lowerleg01.L')-a('upperleg01.L'))+np.linalg.norm(a('foot.L')-a('lowerleg01.L')))/d.get('pose_', .60)/17.5
def marche_(f, vent=0., qui=HOMME, bras=POCHES):
    """La marche à animer : vitesse constante, pied planté."""
    q, t = marche(0, vent, bras); _jambes(q, qui, f, 2, **MARCHE); t['root'] = ((0, 1, 0), 5*math.cos(2*math.pi*f)); return q, t
def pousse_(f):
    """Catherine : toujours une jambe qui chasse loin derrière, l'autre qui vient reprendre appui. Le wagon avance sans à-coup."""
    q, t = pousse(); return _jambes(q, FILLE, f, 3, **POUSSE), t
