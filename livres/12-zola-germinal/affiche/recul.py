"""Plans 1 à 6, UN SEUL MOUVEMENT : la caméra recule, tout droit, toujours à la même vitesse. Rien d'autre ne décide du passage d'un plan à l'autre.
   1 Étienne marche vers la fosse ; 2 en reculant, on était dans la foule ; 3 elle s'éloigne, quatorze pioches restent au premier plan et leurs lanternes s'allument ; 4 il est au bout de la route ;
   5 on recule dans la galerie, qui descend : ses cadres de bois entrent par les bords, un à un ; 6 Catherine et son wagonnet passent le seuil, à contre-jour, et nous suivent au pas.
   Dessins : ceux des planches (jaune.p6b, fosse.py). Pas de papier, pas de grain.
   python3 livres/12-zola-germinal/affiche/recul.py <dossier> [début fin]"""
import re
import anim as A
from anim import *
from debut import pioche
import matiere as MT, jaune as JA, affiche as AF
VC, FIN6 = 1.0, 11.6                                                           # la vitesse de la caméra, en hauteurs d'homme par seconde
VIT = W_.CADENCE*W_.PAS/W_.HAUT                                                # le pas d'Étienne et de la foule
def camera(t): return 3.4-VC*t
A.avance = camera; MT.brancher(A)
def image_(svg, motifs=None):
    """Le dessin seul : ni papier, ni grain, ni usure ; seule l'ombre des bords reste."""
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {AF.W} {AF.H}">{svg}</svg>'; a = np.asarray(Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=s, width=AF.W, height=AF.H))).convert('RGB')).astype('float32'); v = _bords_()
    return AF.foulage((a*(1-v)+np.array([12, 16, 18], 'float32')*v).clip(0, 255).astype('uint8'), .5)
import io, numpy as np, resvg_py
from PIL import Image
@functools.lru_cache(None)
def _bords_(): y, x = np.mgrid[0:AF.H, 0:AF.W].astype('float32'); v = np.hypot((x-540)/760, (y-600)/860); return (np.clip((v-.52)/.72, 0, 1)**1.4*.50)[..., None]
AF.image = image_

# ------------------------------------------------------------ la foule : elle marche derrière lui, nous étions dedans
@functools.lru_cache(None)
def _corps():
    r = random.Random(41); o = []
    for g_ in ('casquette', 'fichu', 'casquette', 'cuir', 'casquette', 'chignon', 'casquette', 'fichu', 'cuir', 'casquette', 'casquette', 'fichu', 'casquette', 'cuir'):
        T_, _ = de_dos_(g_, r); f = g_ in ('fichu', 'chignon'); l = r.uniform(.96, 1.14); b = 136 if f else 112
        C_ = [membre([(0, 5, 5.6), (0, 17, 7)]), forme([(-6, 9), (-17*l, 15), (-24*l, 26), (-22*l, 52), (-21*l, 80), ((-29 if f else -24)*l, b, 1), (0, b+2), ((29 if f else 24)*l, b, 1), (21*l, 80), (22*l, 52), (24*l, 26), (17*l, 15), (6, 9)])]+[membre([(sg*20*l, 27, 7), (sg*(26+r.uniform(-1, 2))*l, 54, 6), (sg*(23+r.uniform(-2, 3))*l, 84, 4.8)]) for sg in (-1, 1)]
        if f: C_.append(forme([(-9, 8), (-27*l, 22), (-29*l, 44), (0, 66), (29*l, 44), (27*l, 22), (9, 8)]))
        o.append(fondu(unary_union([T_, *C_]), .8))
    return o
T0 = 1.10                                                                      # personne d'autre que lui dans le cadre avant cet instant
@functools.lru_cache(None)
def _foule_():
    r = random.Random(29); o = []; z = 7.2; d0 = camera(T0)
    while z > -3.4:
        for sg in (-1, 1):
            X = max(.80, .573*z+.36)+r.uniform(0, .22)
            while X < .60*(max(z, 0)+5.5)+.4:
                Z = d0+z+r.uniform(-.13, .13)
                if not any(abs(sg*X-x) < .34 and Z < q+.2 for x, q, *_ in PIO): o.append((Z, sg*X, r.randrange(14), r.uniform(.94, 1.06), r.random()))
                X += r.uniform(.40, .52)
        z -= .50
    return o
@functools.lru_cache(None)
def _jambes(ph): return W_.de_dos(ph/24, 1., NUIT, largeur=1.12, decale=2.6)
@functools.lru_cache(None)
def _un(i, w): return G_(_corps()[i], NUIT)+lisere(_corps()[i], 0, -w, J[3])
def quelquun(z, X, i, k, a, t):
    e = FO.KX/z; u = 540+e*X; v = F0+FO.KY/z
    if not -.3*e < u < 1080+.3*e or v-1.1*e > 1400: return ''
    kk = e*k/190; jb, (dx, dy, _, ep, _) = _jambes(int((t*W_.CADENCE/2+a)*24) % 24)
    return g(f'translate({u:.2f} {v:.2f}) scale({e*k/138:.4f})', jb)+g(f'translate({u:.2f} {v-164*kk:.2f}) translate({dx*1.37*kk:.2f} {dy*1.37*kk:.2f}) rotate({ep*.4:.2f} 0 90) scale({kk:.4f})', _un(i, 2.6 if e < 160 else 1.9))
# ------------------------------------------------------------ quatorze pioches, plantées de chaque côté : (écart, distance)
PIO = [(x, z-.85) for x, z in [(-1.02, 4.2), (.94, 4.0), (-2.05, 3.9), (2.0, 4.3), (.88, 2.95), (-.90, 2.75), (1.72, 3.05), (-1.75, 3.1), (-1.05, 1.75), (1.10, 1.9), (1.95, 2.0), (-1.98, 1.95), (-.80, .85), (.84, 1.0)]]
@functools.lru_cache(None)
def _outil(i): r = random.Random(90+i); pioche(r); a = r.uniform(-7, 7); return ''.join(G_(scale(rotate(F, a, origin=(0, 0)), .66/140, .66/140, origin=(0, 0)).simplify(.0004), c).replace('d="', 'd="') for F, c in zip(pioche.formes, ('#2b2a22', '#11181b'))) if 0 else [scale(rotate(F, a, origin=(0, 0)), .66/140, .66/140, origin=(0, 0)) for F in pioche.formes]
def une_pioche(i, z, t):
    X = PIO[i][0]; e = FO.KX/z; u, v = 540+e*X, F0+FO.KY/z
    if not -.6*e < u < 1080+.6*e or v-.8*e > 1400: return ''
    M_, F = _outil(i); w = r_(t, 3.45+.115*i, 3.85+.115*i); q = lambda G, c: G_(translate(scale(G, e, e, origin=(0, 0)), u, v+.02*e), c); sg = 1 if X > 0 else -1; k = e*.0031; lx, ly = u-sg*e*.15, v-70*k+e*.02
    s = p(poly(lissage([(u-.13*e, v+.02*e, 1), (u-.05*e, v-.035*e), (u+.04*e, v-.03*e), (u+.14*e, v+.02*e, 1), (u, v+.035*e)], 5)), '#566870')
    c = lampe(round(lx, 1), round(ly, 1), round(k, 3), False).replace(J[2], teinte('#2b3438', J[2], w)).replace(J[0], teinte('#354045', J[0], w)).replace(J[4], teinte('#2b3438', J[4], w))
    return (g('', MT.degrade(lx, ly+34*k, (e*.36, e*.17), (J[5], J[3])), .42*w) if w > 0 else '')+q(M_, '#2b2a22')+q(F, '#11181b')+s+c
def dehors(t):
    d = camera(t); L = [(Z+(t-T0)*VIT-d, 0, (X, i, k, a)) for Z, X, i, k, a in _foule_()]+[(Z-d, 1, i) for i, (_, Z) in enumerate(PIO)]
    return ''.join(quelquun(z, *q, t) if k == 0 else une_pioche(q, z, t) for z, k, q in sorted(L, key=lambda q: -q[0]) if z > .8)
def paysage(t):
    jaune(); d = camera(t); y0 = FO.P_(0, FO.ZM, d)[1]; ds_ = f'M-20 -20H1100V{y0+4:.1f}H-20Z'; fond_, lignes = A._ciel(); s = fond_+dep(6*t, 0, lignes)+clip(ds_, A.soleil(0))+nuages(t)
    s += clip(ds_, g(f'translate(0 {y0-F0-(HZ-F0)*FO.ech(110, d):.2f})', FO.vers(A._pays(HZ, 4, (120, 1000)), 110, d))+FO.vers(FO.mine(t, 0), FO.ZM, d))
    return s+FO.sol(d)+FO.cour(d)+A.lui(t)+dehors(t)+corbeaux(t)

# ------------------------------------------------------------ 6 · la galerie : la planche p6b, avec une vraie profondeur
FX, FY = JA.FX, JA.FY; D = [1.12, .92, .75, .61, .495, .40, .32, .255, .205]
TF = 11.6                                                                      # l'instant où la caméra est à la place de la planche
def loin(s, t): return 1/s-VC*(TF-t)                                           # la distance d'une chose dessinée à la taille s
def ombre(s_): u = max(0., min(1., (s_-.26)/.80)); return .90*u**.62        # plus c'est près de nous, moins la lumière du fond y arrive
@functools.lru_cache(None)
def _vers_noir(c, k): return teinte(c, NUIT, k/40)
def noircir(at, k): k = round(max(0, min(1, k))*40); return re.sub('#[0-9a-f]{6}', lambda m: _vers_noir(m[0], k), at) if k else at
def manque(s_, s1): a, b = ombre(s_), ombre(s1); return max(0, 1-(1-b)/(1-a))   # ce qui manque d'ombre au dessin, une fois plus près
class Couche:
    """Un dessin de la planche dont chaque point connaît sa profondeur : on peut le regarder de plus près sans l'agrandir bêtement."""
    def __init__(o, svg, prof):
        svg = re.sub(r'd="M(-?[\d.]+) (-?[\d.]+)H(-?[\d.]+)V(-?[\d.]+)H(-?[\d.]+)Z"', lambda m: f'd="M{m[1]} {m[2]}L{m[3]} {m[2]}L{m[3]} {m[4]}L{m[5]} {m[4]}Z"', svg); o.L = []; P = []
        for m in re.finditer(r'<path d="([^"]*)"([^>]*)/>|<ellipse cx="([^"]*)" cy="([^"]*)" rx="([^"]*)" ry="([^"]*)"([^>]*)/>|<clipPath.*?</clipPath>|</?g[^>]*>', svg):
            if m[1] is not None:
                T = re.split(r'(-?\d[\d.]*[ ,]-?\d[\d.]*)', m[1]); n = len(P)
                for q in T[1::2]: P.append([float(v) for v in re.split('[ ,]', q)])
                w = re.search(r'stroke-width="([\d.]+)"', m[2]); o.L.append(('p', T[::2], n, len(P), re.sub(r'stroke-width="[\d.]+"', '', m[2]), float(w[1]) if w else 0))
            elif m[3] is not None: P.append([float(m[3]), float(m[4])]); o.L.append(('e', float(m[5]), float(m[6]), len(P)-1, re.sub(r'stroke-width="[\d.]+"', '', m[7])))
        o.P = np.array(P); x, y = o.P[:, 0]-FX, o.P[:, 1]-FY; o.s = np.maximum(.02, y/760 if prof == 'sol' else np.maximum(np.maximum(np.abs(x)/540, -y/513), y/775))
    def a(o, t):
        r = 1/np.maximum(1-o.s*VC*(TF-t), o.s/7); Q = (o.P-[FX, FY])*r[:, None]+[FX, FY]; F = [f'{x:.1f} {y:.1f}' for x, y in Q]; s = []; N_ = [manque(a, a*b) for a, b in zip(o.s, r)]
        for e in o.L:
            if e[0] == 'p':
                _, T, i, j, at, w = e
                if j == i: continue
                q = Q[i:j]
                if q[:, 0].max() < -20 or q[:, 0].min() > 1100 or q[:, 1].max() < -20 or q[:, 1].min() > 1380: continue
                s.append('<path d="'+''.join(a+b for a, b in zip(T, F[i:j]+['']))+f'" stroke-width="{w*r[i]:.2f}"{noircir(at, N_[i])}/>')
            else:
                _, a, b, i, at = e; s.append(f'<ellipse cx="{Q[i][0]:.1f}" cy="{Q[i][1]:.1f}" rx="{a*r[i]:.1f}" ry="{b*r[i]:.1f}"{noircir(at, N_[i])}/>')
        return ''.join(s)
@functools.lru_cache(None)
def _sol6(): return Couche(terre(FY+.205*756, 1420, lambda x, y: 2.4+abs(y-800)/112+max(0, abs(x-540)-120)/74, 5, vy=FY), 'sol'), Couche(rails6(), 'sol')
@functools.lru_cache(None)
def _roche6(i): return Couche(roche(D[i], D[i+1], 11+i), 'mur')
@functools.lru_cache(None)
def _cadre6(i): return cadre(D[i], 31+i if i else 77)
def pres(q, s, t, noir=True):
    """Une chose d'un seul tenant, à la profondeur s de la planche."""
    z = loin(s, t)
    if z < .16: return ''
    m = 1/(s*z); return g(f'translate({FX*(1-m):.2f} {FY*(1-m):.2f}) scale({m:.5f})', noircir(q, manque(s, 1/z)) if noir else q)
# la lampe : la même que sur la planche ; elle se balance à peine, sa flamme grésille
def gres(t, a):
    """La flamme : elle respire, et de temps en temps elle grésille."""
    v = .5*math.sin(t*3.1+a)+.3*math.sin(t*7.3+a*2.1); c = max(0, math.sin(t*1.7+a*1.3))**10; return v*.6+c*.9*math.sin(t*41+a)
def lampe6(s_, t, a, x=4):
    y = FY-s_*430; k = 1.3*s_; X = FX+x*s_; v = gres(t, a); h = 27*k*(1+.16*v); l = 7.2*k*(1-.06*v); px = 2.2*k*math.sin(t*4.3+a); b = y+50*k
    H = ''.join(el(X, round(y+36*k, 1), round(R*s_*(1+.05*v), 1), round(R*s_*(1+.05*v), 1), c, op=o) for R, c, o in ((205, J[4], .13), (142, J[3], .17), (88, J[2], .30)))
    F = p(f'M{X-15*k:.1f} {y+16*k:.1f}h{30*k:.1f}v{36*k:.1f}h{-30*k:.1f}Z', J[3])+p(f'M{X+px:.2f} {b-h:.2f}C{X+l*.5:.2f} {b-h*.62:.2f} {X+l:.2f} {b-h*.42:.2f} {X+l:.2f} {b-h*.22:.2f}A{l:.2f} {h*.24:.2f} 0 0 1 {X-l:.2f} {b-h*.22:.2f}C{X-l:.2f} {b-h*.42:.2f} {X-l*.5:.2f} {b-h*.62:.2f} {X+px:.2f} {b-h:.2f}Z', J[0])
    L = lampe(X, y, round(k, 3), False); vit = L.index('</path>') if '</path>' in L else 0
    parts = re.findall(r'<path[^>]*/>', L); q = parts[0]+parts[1]+F+''.join(parts[4:])          # l'anse, le toit ; notre verre et notre flamme ; les montants, le pied
    return g(f'rotate({2.6*math.sin(t*1.9+a):.2f} {X:.1f} {FY-s_*500:.1f})', H+trait([(X, FY-s_*500), (X, y-20*k)], 4*s_, 4*s_, NUIT)+q)
LAMPES = [(.92, .4), (.495, 2.3), (.32, 4.1)]
@functools.lru_cache(None)
def _wagon():
    s = p6b(); i, j = s.index('<!--w-->'), s.index('<!--/w-->'); return s[i+8:j]
S0 = (905-470)/760                                                             # la profondeur du wagonnet dans son dessin
TE, VW = 9.35, 1.22                                                            # il passe le seuil ; sa vitesse, celle d'un pas : à peine plus que la nôtre
def ou_wagon(t): return loin(.205, TE)-(VW-VC)*(t-TE)
def wagon(t):
    z = ou_wagon(t); k = 1/(S0*z); u = max(0, TE-t); creux = 1.4*u**1.45; y = FY+creux*FO.KX/z+1.1*math.sin(t*9)*k*(1 if u == 0 else .5)
    om = p(poly(lissage([(360, 905, 1), (720, 905, 1), (800, 1130), (940, 1500, 1), (140, 1500, 1), (280, 1130)], 6)), NUIT, op=round(.5*r_(t, TE-.6, TE+.5), 3)) if t > TE-.6 else ''
    return g(f'translate({FX*(1-k):.2f} {y-FY*k:.2f}) scale({k:.5f})', _wagon()), g(f'translate({FX*(1-k):.2f} {FY*(1-k):.2f}) scale({k:.5f})', om)
def galerie(t):
    m = 1/max(.05, loin(.205, t)); w, h, b = 520*m, FY-500*m, FY+757*m; o, om = '', ''; dedans = t >= TE
    if t > 7.3: o, om = wagon(t)
    trou = f'M{FX-w:.1f} {h:.1f}H{FX+w:.1f}V{b:.1f}H{FX-w:.1f}Z'; eb = r_(loin(.205, t), 1.7, 3.6)      # plus on s'enfonce, plus le jour éblouit
    s = p(trou, J[2], op=round(.93*eb, 3)) if eb > 0 else ''
    if o and not dedans: s += clip(trou, o)
    s += p(f'M-20 -20H1100V1400H-20ZM{FX-w:.1f} {h:.1f}V{b:.1f}H{FX+w:.1f}V{h:.1f}Z', NUIT).replace('fill=', 'fill-rule="evenodd" fill=', 1)
    a, r = _sol6(); s += clip(f'M-20 {b:.1f}H1100V1400H-20Z', a.a(t)+r.a(t)+('' if dedans else om)); zw = ou_wagon(t); mis = not dedans
    lamp = {next(i for i in range(len(D)) if abs(D[i]-s_) < .001): (s_, q) for s_, q in LAMPES}
    for i in range(len(D)-1, -1, -1):
        if not mis and loin(D[i], t) < zw: s += om+o; mis = True
        if i < len(D)-1: s += _roche6(i).a(t)
        s += pres(_cadre6(i), D[i], t)
        if i in lamp: s_, q = lamp[i]; s += pres(lampe6(s_, t, q), s_, t, False)
    s += g('', halo(FX, (h+b)/2-.1*w, (w*2.1, w*1.6), (J[4], J[3]), 3), .10*eb) if eb > 0 and not mis else ''
    r = random.Random(8)
    for x, y, q in [(60, 1290, 74), (165, 1335, 60), (-10, 1210, 66), (1020, 1300, 78), (930, 1350, 56), (1085, 1215, 62)]:
        P_ = galet(x, y, q, q*.74, r, .18, 8); s += pres(p(poly(lissage([(*z, 1) if r.random() < .5 else z for z in P_], 4)), J[10])+trait(courbe([P_[4], P_[5], P_[6], P_[7]], 4), 7, 2, J[6]), 1.08, t)
    return s
def dessin1(t):
    jaune(); return paysage(t)+(galerie(t) if loin(.205, t) > .62 else '')
if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) > 1 and a[1] == 'vues': rendre(dessin1, a[0], 0, 12, instants=[float(x) for x in a[2:]])
    else: rendre(dessin1, a[0], *(map(float, a[1:3]) if len(a) > 2 else (0, FIN6)))
