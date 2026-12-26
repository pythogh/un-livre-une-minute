"""Plans 1 à 6, UN SEUL MOUVEMENT : la caméra recule, tout droit, très lentement, toujours à la même vitesse.
   1 Étienne marche vers la fosse ; 2 ceux qui marchaient derrière nous nous dépassent, des deux côtés ; 3 ils s'éloignent, quatorze pioches étaient là, leurs lanternes s'allument ; 4 et 5 la route, la fosse ;
   5 → 6 le soleil reste où il est : la galerie se construit autour de lui, les parois par les côtés, le sol et le wagonnet de Catherine par le bas ; 6 plan fixe, elle avance doucement, la flamme bouge.
   La foule marche comme Lila (livre 11) : chacun avance exactement de la longueur de ses pas (outils/marche.py), bras et épaules à l'opposé des jambes.
   Dessins : ceux des planches (jaune.p6b, fosse.py). Pas de papier, pas de grain.
   python3 livres/12-zola-germinal/affiche/recul.py <dossier> [début fin]"""
import re
import anim as A
from anim import *
from debut import pioche
import matiere as MT, jaune as JA, affiche as AF
VC, FIN6 = .30, 11.6                                                           # la vitesse de la caméra, en hauteurs d'homme par seconde
VIT = W_.CADENCE*W_.PAS/W_.HAUT                                                # le pas d'Étienne et de la foule
CADF = 1.90                                                                    # la foule marche d'un bon pas
VF = CADF*W_.PAS/W_.HAUT                                                       # et avance exactement d'autant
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
    """Quatorze personnes de dos, sans leurs bras : (dos et tête, largeur d'épaules, jupe). Unité : 164 des pieds à la tête, moins la coiffe."""
    r = random.Random(41); o = []
    for g_ in ('casquette', 'fichu', 'casquette', 'cuir', 'casquette', 'chignon', 'casquette', 'fichu', 'cuir', 'casquette', 'casquette', 'fichu', 'casquette', 'cuir'):
        T_, _ = de_dos_(g_, r); f = g_ in ('fichu', 'chignon'); l = r.uniform(.96, 1.14); b = 134 if f else r.uniform(100, 114)
        C_ = [membre([(0, 5, 5.6), (0, 17, 7)]), forme([(-6, 9), (-16*l, 14), (-22*l, 24), (-19*l, 50), (-18*l, 78), ((-27 if f else -21)*l, b, 1), (0, b+2), ((27 if f else 21)*l, b, 1), (18*l, 78), (19*l, 50), (22*l, 24), (16*l, 14), (6, 9)])]
        if f: C_.append(forme([(-9, 8), (-25*l, 22), (-26*l, 42), (0, 62), (26*l, 42), (25*l, 22), (9, 8)]))
        o.append((fondu(unary_union([T_, *C_]), .8), l, f))
    return o
T0 = -.05                                                                      # personne d'autre que lui dans le cadre avant cet instant
@functools.lru_cache(None)
def _foule_():
    r = random.Random(29); o = []; z = 6.6; d0 = camera(T0)
    while z > -3.3:
        for sg in (-1, 1):
            X = max(1.44, .573*z+.32)+r.uniform(0, .14)
            while X < .60*(max(z, 0)+5.5)+.4:
                Z = d0+z+r.uniform(-.16, .16)
                o.append((Z, sg*X, r.randrange(14), r.uniform(.93, 1.06), r.random())); X += r.uniform(.38, .50)
        z -= .44
    return o
@functools.lru_cache(None)
def _jambes(ph): return W_.de_dos(ph/96, 1., NUIT, largeur=1.12, decale=2.6)
@functools.lru_cache(None)
def _un(i, w): return G_(_corps()[i][0], NUIT)+lisere(_corps()[i][0], 0, -w, J[3])
def quelquun(z, X, i, k, a, t):
    """Un marcheur : les jambes de la marche de la série, le bassin qui bascule, les épaules à l'opposé, les bras qui passent devant et derrière."""
    e = FO.KX/z; u = 540+e*X; v = F0+FO.KY/z
    if not -.3*e < u < 1080+.3*e or v-1.1*e > 1400: return ''
    kk = e*k/190; jb, (dx, dy, bas, ep, bal) = _jambes(int((t*CADF/2/k+a)*96) % 96); _, l, f = _corps()[i]; br = ''
    for sg in (-1, 1):                                                         # vu de dos, un bras qui avance raccourcit et rentre ; un bras qui recule descend et s'écarte
        w = sg*bal; c = max(0, w); d = max(0, -w); pts = [(sg*19.5*l, 25), (sg*(24.5-1.5*c+1.2*d)*l, 53-3*c+1*d), (sg*(23-5.5*c+2.4*d)*l, 84-13*c+2.5*d)]
        br += tr(f'M{pts[0][0]:.1f} {pts[0][1]:.1f}Q{pts[1][0]:.1f} {pts[1][1]:.1f} {pts[2][0]:.1f} {pts[2][1]:.1f}', NUIT, 11 if f else 12)
    return g(f'translate({u:.2f} {v:.2f}) scale({e*k/138:.4f})', jb)+g(f'translate({u+dx*1.37*kk:.2f} {v+(dy*1.37)*kk:.2f}) rotate({bas*.5:.2f}) scale({kk:.4f}) translate(0 -164)', g(f'rotate({ep*1.1:.2f} 0 60)', br+_un(i, 2.6 if e < 160 else 1.9)))
# ------------------------------------------------------------ quatorze pioches, plantées de chaque côté : (écart, distance)
PIO = [(-.98, 13.0), (.92, 12.4), (-.88, 10.9), (1.06, 10.3), (-1.05, 9.0), (.90, 8.7), (-.90, 7.6), (1.04, 7.2), (-1.02, 6.4), (.90, 6.1), (-.88, 5.4), (1.03, 5.1), (-1.0, 4.45), (.92, 4.2)]        # le long de la route, sept de chaque côté, là depuis la première image
@functools.lru_cache(None)
def _outil(i): r = random.Random(90+i); pioche(r); a = r.uniform(-7, 7); return ''.join(G_(scale(rotate(F, a, origin=(0, 0)), .66/140, .66/140, origin=(0, 0)).simplify(.0004), c).replace('d="', 'd="') for F, c in zip(pioche.formes, ('#2b2a22', '#11181b'))) if 0 else [scale(rotate(F, a, origin=(0, 0)), .66/140, .66/140, origin=(0, 0)) for F in pioche.formes]
def une_pioche(i, z, t):
    X = PIO[i][0]; e = FO.KX/z; u, v = 540+e*X, F0+FO.KY/z
    if not -.6*e < u < 1080+.6*e or v-.8*e > 1400: return ''
    M_, F = _outil(i); w = r_(t, 3.45+.115*i, 3.85+.115*i); q = lambda G, c: G_(translate(scale(G, e, e, origin=(0, 0)), u, v+.02*e), c); sg = 1 if X > 0 else -1; k = e*.0031; lx, ly = u-sg*e*.15, v-70*k+e*.02
    s = p(poly(lissage([(u-.13*e, v+.02*e, 1), (u-.05*e, v-.035*e), (u+.04*e, v-.03*e), (u+.14*e, v+.02*e, 1), (u, v+.035*e)], 5)), '#566870')
    c = lanterne(lx, ly, k, t, i*1.7, w)
    return (g('', MT.degrade(lx, ly+34*k, (e*.36, e*.17), (J[5], J[3])), .42*w*(1+.10*gres(t, i*1.7))) if w > 0 else '')+q(M_, '#2b2a22')+q(F, '#11181b')+s+c
def dehors(t):
    d = camera(t); L = [(Z+(t-T0)*VF-d, 0, (X, i, k, a)) for Z, X, i, k, a in _foule_()]+[(Z-d, 1, i) for i, (_, Z) in enumerate(PIO)]
    return ''.join(quelquun(z, *q, t) if k == 0 else une_pioche(q, z, t) for z, k, q in sorted(L, key=lambda q: -q[0]) if z > .8)
def paysage(t):
    jaune(); d = camera(t); bas = 460*pose(TA+.62, TB+.12, t)                    # à la fin, la fosse et sa plaine rentrent en terre ; le soleil reste
    y0 = FO.P_(0, FO.ZM, d)[1]; ds_ = f'M-20 -20H1100V{y0+4:.1f}H-20Z'; fond_, lignes = A._ciel(); s = ''; ciel_ = fond_+dep(6*t, 0, lignes)+A.soleil(0)+nuages(t)
    s += clip(ds_, g(f'translate(0 {y0-F0-(HZ-F0)*FO.ech(110, d):.2f})', FO.vers(A._pays(HZ, 4, (120, 1000)), 110, d))+FO.vers(FO.mine(t, 0), FO.ZM, d))
    s += FO.sol(d)+FO.cour(d)+A.lui(t)+dehors(t); return ciel_+(g(f'translate(0 {bas:.1f})', s) if bas else s)+corbeaux(t)

# ------------------------------------------------------------ 6 · la galerie : la planche p6b, avec une vraie profondeur
FX, FY = JA.FX, JA.FY; D = [1.12, .92, .75, .61, .495, .40, .32, .255, .205]
def gres(t, a):
    """La flamme : elle respire, et de temps en temps elle grésille. De -1 à 1."""
    v = .55*math.sin(t*3.3+a)+.35*math.sin(t*7.9+a*2.1); c = max(0, math.sin(t*1.9+a*1.3))**6; return v*.65+c*.45*math.sin(t*23+a)
def lanterne(x, y, k, t, a, allume=1.):
    """La lampe des planches (jaune.lampe). Elle ne bouge pas ; sa flamme, si : elle monte, se couche, se tord. allume : 0 éteinte, 1 allumée."""
    v = gres(t, a); b = y+50*k; h = 29*k*(1+.26*v)*(.35+.65*allume); l = 7.6*k*(1-.12*v); px = (4.6*math.sin(t*4.1+a)+2.2*math.sin(t*9.3+a*1.7))*k; c = lambda q, n: teinte(n, q, allume)
    f = lambda m, h_, l_: p(f'M{x+px*m:.2f} {b-h_:.2f}C{x+l_*.35+px*m*.6:.2f} {b-h_*.66:.2f} {x+l_:.2f} {b-h_*.46:.2f} {x+l_:.2f} {b-h_*.24:.2f}A{l_:.2f} {h_*.25:.2f} 0 0 1 {x-l_:.2f} {b-h_*.24:.2f}C{x-l_:.2f} {b-h_*.46:.2f} {x-l_*.35+px*m*.6:.2f} {b-h_*.66:.2f} {x+px*m:.2f} {b-h_:.2f}Z', c(J[2], '#2b3438') if m == 1 else c(J[0], '#354045'))
    q = re.findall(r'<path[^>]*/>', lampe(x, y, round(k, 4), False)); verre = p(f'M{x-14.5*k:.1f} {y+16*k:.1f}h{29*k:.1f}v{36*k:.1f}h{-29*k:.1f}Z', c(J[4], '#2b3438'))
    return q[0]+q[1]+verre+(f(1, h*1.12, l*1.35)+f(.85, h*.80, l*.80) if allume > .02 else '')+''.join(q[4:-1])
@functools.lru_cache(None)
def _sol6(): b = FY+.205*757; return clip(f'M-20 {b:.1f}H1100V1400H-20Z', terre(b, 1420, lambda x, y: 2.4+abs(y-800)/112+max(0, abs(x-540)-120)/74, 5, vy=FY)+rails6())
@functools.lru_cache(None)
def _baie(i, sg):
    """La moitié d'une travée : la roche entre deux cadres, puis le cadre le plus proche. sg : -1 à gauche, 1 à droite."""
    a, b = D[i], D[i+1]; x = lambda s_: FX+sg*s_*545; y = lambda s_: FY-s_*505; m = f'M{540 if sg > 0 else -900} -900H{1980 if sg > 0 else 540}V2300H{540 if sg > 0 else -900}Z'; dos = poly([(540, y(b)), (x(b), y(b)), (x(b), FY+b*775), (x(a)*1. if i else x(3), FY+(a if i else 3)*775), (x(a) if i else x(3), y(a) if i else y(3)), (540, y(a) if i else y(3))])
    fo = p(dos, NUIT) if i else p(poly([(540, y(b)), (x(b), y(b)), (x(b), FY+b*775), (x(a), FY+a*775), (x(a), y(a)), (540, y(a))]), NUIT)
    s = fo+roche(a, b, 11+i)+cadre(a, 31+i if i else 77)
    if i == 0:
        r = random.Random(8)
        for u, v, q in [(60, 1290, 74), (165, 1335, 60), (-10, 1210, 66), (1020, 1300, 78), (930, 1350, 56), (1085, 1215, 62)]:
            P_ = galet(u, v, q, q*.74, r, .18, 8); s += p(poly(lissage([(*z, 1) if r.random() < .5 else z for z in P_], 4)), J[10])+trait(courbe([P_[4], P_[5], P_[6], P_[7]], 4), 7, 2, J[6]) if (u > 540) == (sg > 0) else ''
    return clip(m, s)
LAMPES = {1: (.92, .4), 5: (.40, 2.3)}
def lampe6(s_, t, a):
    """La lampe pendue à sa poutre. Elle ne se balance pas : c'est la flamme, dedans, qui bouge, et sa lumière avec elle."""
    y = FY-s_*430; k = 1.35*s_; X = FX+4*s_; v = gres(t, a)
    return ''.join(el(X, round(y+36*k, 1), round(R*s_*(1+q*v), 1), round(R*s_*(1+q*v), 1), c, op=o) for R, c, o, q in ((205, J[4], .13, .03), (142, J[3], .17, .05), (88, J[2], .30, .08)))+trait([(X, FY-s_*500), (X, y-20*k)], 4*s_, 4*s_, NUIT)+lanterne(X, y, k, t, a)
@functools.lru_cache(None)
def _wagon():
    s = p6b(); i, j = s.index('<!--w-->'), s.index('<!--/w-->'); return s[i+8:j]
S0 = (905-470)/760                                                             # la profondeur du wagonnet dans son dessin
TA, TB = 7.95, 9.30                                                            # la galerie se construit
def ou_wagon(t): return 3.85-.32*(t-TB)                                        # au pas, vers nous, toujours à la même vitesse
def wagon(t):
    k = 1/(S0*ou_wagon(t)); y = .9*math.sin(t*8)
    om = p(poly(lissage([(360, 905, 1), (720, 905, 1), (800, 1130), (940, 1500, 1), (140, 1500, 1), (280, 1130)], 6)), NUIT, op=.5)
    return g(f'translate({FX*(1-k):.2f} {FY*(1-k)+y*k:.2f}) scale({k:.5f})', _wagon()), g(f'translate({FX*(1-k):.2f} {FY*(1-k):.2f}) scale({k:.5f})', om)
def pose(a, b, t): u = max(0., min(1., (t-a)/(b-a))); return u**3*(u*(6*u-15)+10)
def galerie(t):
    """Les parois glissent des deux côtés, du fond vers nous ; le sol monte avec les rails et le wagonnet. Au milieu, la lumière n'a pas bougé."""
    n = len(D)-1; up = (1-pose(TA+.05, TA+1.10, t))*860; c, om = wagon(t); zw = ou_wagon(t); mis = False; s = ''
    s += g(f'translate(0 {up:.1f})', _sol6()+om)
    for i in range(n-1, -1, -1):
        if not mis and 1/D[i] < zw: s += g(f'translate(0 {up:.1f})', c); mis = True
        a = TA+.075*i; q = 1-pose(a, a+.75, t)
        for sg in (-1, 1): s += _baie(i, sg) if q == 0 else g(f'translate({sg*q*(640 if i < 2 else 560):.1f} 0)', _baie(i, sg))
        if i in LAMPES: s_, f = LAMPES[i]; s += g(f'translate(0 {-q*700:.1f})', lampe6(s_, t, f)) if q < 1 else ''
    return s
def dessin1(t):
    jaune(); return paysage(t)+(galerie(t) if t > TA else '')
if __name__ == '__main__':
    a = sys.argv[1:]
    if len(a) > 1 and a[1] == 'vues': rendre(dessin1, a[0], 0, 12, instants=[float(x) for x in a[2:]])
    else: rendre(dessin1, a[0], *(map(float, a[1:3]) if len(a) > 2 else (0, FIN6)))
