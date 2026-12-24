"""L'épisode entier : dessin(t), en secondes de la voix. Les plans viennent de planches.py ; ici, la caméra, l'horloge et les 31 raccords.
Une seule idée relie presque tout : la lumière reste, et change de forme. Entre deux de ces passages, toujours autre chose : un décor qui passe tout près, la caméra qui monte, un cadre où l'on entre.

    python3 livres/11-gary-les-cerfs-volants/affiche/anim.py out/gary-anim [début fin]"""
import json, os, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import planches as P
from planches import *
import commun
RAC = Path(__file__).resolve().parents[3]
_m = json.loads((RAC/'voix/11-gary-les-cerfs-volants.timings.json').read_text()); FIN = 79.15
DEB = [0.]+[next(w for w in m if w)[0] for m in _m['words'][1:]]+[FIN]                       # DEB[n-1] : début du plan n
d_ = lambda n: DEB[n]-DEB[n-1]
ARG = {}                                                                                     # réglages passés à un plan pour un raccord

# ------------------------------------------------------------ un plan à l'instant u : son horloge, sa caméra lente et droite
FOC = {1: (540, 560), 2: (540, 560), 3: None, 4: (540, 520), 5: (540, 640), 6: (540, 500), 7: (540, 560), 8: (540, 480), 9: (560, 420), 10: (540, 430), 11: (520, 740), 12: (540, 480), 13: (540, 1010), 14: (540, 600), 15: (540, 640),
       16: (540, 610), 17: (540, 350), 18: (540, 700), 19: (540, 520), 20: (560, 520), 21: (540, 690), 22: (540, 560), 23: (540, 500), 24: (540, 470), 25: (540, 420), 26: (540, 560), 27: (540, 640), 28: (550, 640), 29: None, 30: (540, 372), 31: (540, 560), 32: (540, 420)}
V_ = .017                                                                                    # une seule vitesse : 1,7 % par seconde
def zc(n, u):
    if FOC[n] is None: return 1.
    if n == 2: u += DEB[1]
    return 1+V_*max(0, u+(.6 if n not in (1, 2, 4) else 0))
def cam(n, u, x, y): (fx, fy), z = FOC[n] or (0, 0), zc(n, u); return fx+(x-fx)*z, fy+(y-fy)*z
def plan(n, u, part='tout', **k):
    commun.TEMPS.update(u=u if u else 1e-6, d=d_(n), part=part)
    if n <= 2: t = u+DEB[n-1]; s = salon(rampe(1.5, 3.7, t))
    elif n == 3: s = p03(1+.012*max(0, u)) if not k else p03(**k)
    elif n == 29: s = p29(1+.016*max(0, u))
    else: s = getattr(P, f'p{n:02}')(**k)
    if FOC[n]: (x, y), z = FOC[n], zc(n, u); s = g(f'translate({x*(1-z):.3f} {y*(1-z):.3f}) scale({z:.5f})', s)
    return s

# ------------------------------------------------------------ les formes de la lumière
def disque(x, y, r): return [(x+r*math.sin(a*math.pi/40), y-r*math.cos(a*math.pi/40)) for a in range(80)]
def ovale(x, y, r): return [(x+r*math.sin(a*math.pi/40), y-1.26*r*math.cos(a*math.pi/40)) for a in range(80)]
def arc(x0, x1, y0, y1, h=110, pointe=0):
    xm = (x0+x1)/2; H_ = [(x0+(xm-x0)*(1-math.cos(q*math.pi/20)), y0+h*(1-math.sin(q*math.pi/20))-(pointe*q/10 if pointe else 0)) for q in range(11)]; return H_+[(2*xm-x, y) for x, y in H_[-2::-1]]+[(x1, y1), (x0, y1)]
def quad(*p_): return list(p_)
ETO = [(300+300*(1 if q % 2 == 0 else .5774)*math.sin(q*math.pi/6-.157), 330-300*(1 if q % 2 == 0 else .5774)*math.cos(q*math.pi/6-.157)) for q in range(12)]
_dd = [(540, 170), (720, 214), (806, 380), (812, 560), (772, 720), (690, 820), (690, 900), (390, 900), (390, 820), (308, 720), (268, 560), (274, 380), (360, 214)]
_q20 = lambda u, v: (mix(230, 930, u)+90*(v-.5)+8*math.sin(v*5), mix(120, 850, v)-90*(u-.5)-40*math.sin(math.pi*u)*(1-v))
MUR = [_q20(u, 0) for u in (0, .33, .66, 1)]+[_q20(1, 1), _q20(.5, 1), _q20(0, 1)]
BARN = [(326, 900), (326, 470), (540, 268), (754, 470), (754, 900)]
# coupe (n → n+1) : forme et couleur de la lumière des deux côtés
LUM = {2: (arc(407, 673, 366, 692), I, ovale(540, 520, 336), VP), 4: (disque(540, 206, 96), I, disque(540, 640, 196), I), 9: (disque(560, 420, 210), VP, disque(540, 430, 150), I),
       11: (arc(390, 474, 738, 812, 30), BL, disque(540, 480, 142), I), 14: (ETO, J, BARN, BL), 16: (disque(540, 610, 190), I, disque(540, 350, 196), I), 19: (lissage(_dd, 8), VP, MUR, BL),
       21: (disque(540, 690, 150), I, None, BL), 23: (disque(540, 500, 128), I, arc(318, 762, 170, 852, 250), VP), 25: (arc(190, 890, 128, 1010, 122), VP, arc(150, 930, 176, 884, 294), BL),
       28: (quad((300, 316), (800, 316), (806, 1010), (294, 1010)), '#d5dca0', ovale(540, 520, 336), I), 30: (disque(540, 372, 172), VP, arc(250, 830, 120, 900, 310), I)}
def mur22():
    c = Cam(540, 560, 860, 1.75); a, b = c(-1.22, 0, 4.5), c(1.22, 4.3, 4.5); return quad((a[0], b[1]), (b[0], b[1]), (b[0], a[1]), (a[0], a[1]))
def rayons(F_, n=180):
    """Le contour vu de son centre, un point par angle : deux formes se mélangent sans se tordre."""
    Q = np.asarray([q[:2] for q in F_], float); x, y = Q.T; X, Y = np.roll(x, -1), np.roll(y, -1); w = x*Y-X*y; A2 = w.sum()*3; c = np.array([((x+X)*w).sum()/A2, ((y+Y)*w).sum()/A2]); r = []
    for i in range(n):
        a = 2*math.pi*i/n; ux, uy = math.sin(a), -math.cos(a); ax, ay = x-c[0], y-c[1]; ex, ey = X-x, Y-y; de = ux*ey-uy*ex
        with np.errstate(all='ignore'): l = (ax*ey-ay*ex)/de; m = (ax*uy-ay*ux)/de
        ok = (np.abs(de) > 1e-9) & (l > 0) & (m >= -1e-6) & (m <= 1+1e-6); r.append(l[ok].max() if ok.any() else r[-1])
    return c, np.array(r)
def melange(F1, F2, k):
    (c1, r1), (c2, r2) = rayons(F1), rayons(F2); c, r = mix(c1, c2, k), mix(r1, r2, k); return [(c[0]+q*math.sin(2*math.pi*i/len(r)), c[1]-q*math.cos(2*math.pi*i/len(r))) for i, q in enumerate(r)]
def forme_nuit(t, n):
    """La lumière reste seule un instant : le décor s'éteint, elle change de forme, le décor suivant se rallume autour d'elle."""
    c = DEB[n]; A_, ca, B_, cb = LUM[n]; B_ = B_ or mur22(); h = .33 if min(d_(n), d_(n+1)) > 1.2 else .27; v = .075
    if not c-h < t < c+h: return ''
    al = rampe(c-h, c-v, t) if t < c else 1-rampe(c+v, c+h, t); k = rampe(c-.15, c+.15, t)
    A_ = [cam(n, t-DEB[n-1], *q) for q in A_]; B_ = [cam(n+1, t-c, *q) for q in B_]; Q = A_ if k <= 0 else B_ if k >= 1 else melange(A_, B_, k)
    return fond(DN, al)+p(poly(Q), teinte(ca, cb, k), op=al)

# ------------------------------------------------------------ on entre dans une lumière : le cadre s'ouvre et sort par les bords
def trou(forme, s):
    P_ = [tuple(q) for q in contour(forme)]; a = sum(x0*y1-x1*y0 for (x0, y0), (x1, y1) in zip(P_, P_[1:]+P_[:1]))
    if a > 0: P_ = P_[::-1]
    return clip('M-3000 -3000H4000V4400H-3000Z'+poly(P_), s)
OUVRE = {15: (BARN, (540, 690), I, 4.6), 20: (MUR, (580, 480), BL, 3.6), 31: (arc(250, 830, 120, 900, 310), (540, 560), I, 3.4)}
def entree(t, n):
    """Sur la fin du plan n, sa lumière éblouit ; puis on y entre, et le plan n+1 est derrière."""
    f, (x, y), col, zm = OUVRE[n]; c = DEB[n]; a, b, e = c-.30, c-.06, c+.62
    if not a < t < e: return None
    f = [cam(n, t-DEB[n-1], *q) for q in f]; (x, y) = cam(n, t-DEB[n-1], x, y); d = poly([tuple(q) for q in contour(f)])
    u = t-DEB[n-1]; dec = plan(n, u, part='decor') if n != 20 else plan(n, u); qui = plan(n, u, part='figures') if n != 20 else ''
    if t < b: return dec+p(d, col, op=rampe(a, b, t))+qui
    k = _f_(b, e, t); z = math.exp(math.log(zm)*k**1.25); T_ = f'translate({x*(1-z):.2f} {y*(1-z):.2f}) scale({z:.4f})'
    return plan(n+1, t-c)+g(T_, p(d, col), 1-rampe(b, b+.40, t))+g(T_, trou(f, dec)+qui)
def _f_(a, b, t): return max(0., min(1., (t-a)/(b-a)))

# ------------------------------------------------------------ un décor passe tout près de nous
def tronc_passe(v, c0, c1, lum, sens=1, bouleau=0):
    """Un arbre, contre l'objectif : il couvre tout au milieu de sa course."""
    x = mix(1960, -880, v) if sens > 0 else mix(-880, 1960, v); R = random.Random(5); w = 690; bx = lambda y: 26*math.sin(y/210)
    G = [(x-w+bx(y), y) for y in range(-40, 1441, 80)]; D2 = [(x+w+bx(y+300), y) for y in range(-40, 1441, 80)]; s = D(G+D2[::-1], c0)
    for i in range(26): q = x+R.uniform(-.92, .92)*w; s += S([(q-16, -40, 1), (q+R.uniform(-30, 10), 400), (q-8, 900), (q-20, 1440, 1), (q+R.uniform(8, 34), 1440, 1), (q+R.uniform(4, 40), 800), (q+22, 300), (q+12, -40, 1)], c1, .55)
    if bouleau:
        for i in range(34): q = x+R.uniform(-.9, .9)*w; y = R.uniform(0, 1360); l = R.uniform(60, 210); s += S([(q-l, y), (q, y-R.uniform(6, 14)), (q+l, y+4), (q+l*.2, y+R.uniform(10, 24))], DN)
    return s+tr('M'+'L'.join(f'{a:.0f} {b}' for a, b in G), lum, 12)+tr('M'+'L'.join(f'{a:.0f} {b}' for a, b in D2), lum, 12)
def papiers_passent(v):
    """La tornade nous arrive dessus."""
    R = random.Random(31); s = ''; F_ = []
    for i in range(120):
        a = R.uniform(0, 2*math.pi); r0 = 900*math.sqrt(R.random()); de = R.uniform(-.13, .13); q = _f_(0, 1, (v+de)); e = 1-abs(2*q-1); z = 1 if q < .5 else 1
        rr = r0+mix(1500, 0, min(1, q*2)) if q < .5 else r0+1700*(2*q-1)**1.3
        F_.append((i, 540+rr*math.cos(a+.7*q), 690+rr*math.sin(a+.7*q), R.uniform(3.6, 5.2), R.uniform(0, 360)+90*q))
    q = abs(2*v-1)
    for i in range(20): a = 2.4*i+R.uniform(-.2, .2); rr = 40+22*i+2100*q**1.5; F_.append((i, 540+rr*math.cos(a), 670+rr*math.sin(a), 6.4, R.uniform(0, 360)+60*v))
    return ''.join(feuillet(x, y, k, r, i) for i, x, y, k, r in F_ if -500 < x < 1580 and -500 < y < 1860)
def rideaux(k):
    """Les rideaux de la fenêtre se tirent (k = 1 : fermés)."""
    s = ''
    for z in (-1, 1):
        X = lambda a: 540+z*a; b = mix(640, -14, k); s += S([(X(b+8), -30, 1), (X(b+26), 300), (X(b), 700), (X(b+18), 1100), (X(b), 1400, 1), (X(720), 1400, 1), (X(720), -30, 1)], '#5a2c14')
        s += ''.join(tr(f'M{X(b+20+i*mix(20, 62, k)):.1f} -30Q{X(b+40+i*mix(20, 62, k)):.1f} 500 {X(b+16+i*mix(20, 62, k)):.1f} 1400', ('#33190e', '#6b3813')[i % 2], 13-3*(i % 2)) for i in range(11))+tr(f'M{X(b+8):.1f} -30Q{X(b+34):.1f} 300 {X(b):.1f} 700T{X(b):.1f} 1400', AC, 6)
    return s
def perles(k):
    """Le rideau de perles du salon, tout contre nous (k = 1 : fermé)."""
    C_ = (V, VP, BL, AC, VP, V, I, VP, BL, V); s = ''
    for i in range(20):
        u = (i+.5)/20; z = -1 if u < .5 else 1; ferme = -20+1120*u; ouv = ferme+z*(640+60*abs(u-.5)); x = lambda v: mix(ouv, ferme, min(1, max(0, k*1.25-.25*(1-v))))
        Q = [(x(v), 1420*v-20) for v in (0, .25, .5, .75, 1)]; s += tr('M'+'L'.join(f'{a:.1f} {b:.1f}' for a, b in Q), '#1a2f0e', 58)
        for q in range(25): v = (q+.5)/25; s += el(x(v), 1420*v-20, 26, 27, C_[(abs(i-10)+q) % 10])+el(x(v)-8, 1420*v-29, 6, 6, I, op=.5)
    return s
def orage(v):
    """Un banc de nuages noirs descend, couvre tout, et passe : derrière, le ciel a changé."""
    y = mix(-1700, 1560, v); R = random.Random(9); s = ''
    for dy, cc, m in ((0, '#2f6414', 0), (46, VS, 30), (96, VN, 60), (150, VX, 95)):
        X = list(range(-120, 1201, 120)); B = [(x, y+1500-dy+R.uniform(-46, 46)+(40 if i % 2 else -30)) for i, x in enumerate(X)]; T_ = [(x, y+dy+R.uniform(-46, 46)+(40 if i % 2 else -30)) for i, x in enumerate(X)]; s += D(lissage(T_+B[::-1], 6), cc)
    return s
def fenetre(t, n, a, b): return _f_(DEB[n]-a, DEB[n]+b, t)

# ------------------------------------------------------------ la caméra monte ou descend d'un décor à l'autre
def pano(t, n, sens, couture, a=.34, b=.40):
    """sens 1 : on monte (le plan n descend et sort par le bas) ; -1 : on descend."""
    c = DEB[n]
    if not c-a < t < c+b: return None
    k = rampe(c-a, c+b, t); H2 = 1360; y0, y1 = sens*H2*k, sens*H2*(k-1); ys = y0 if sens > 0 else y1
    return g(f'translate(0 {y0:.1f})', clip('M-10 -10H1090V1370H-10Z', plan(n, t-DEB[n-1])))+g(f'translate(0 {y1:.1f})', clip('M-10 -10H1090V1370H-10Z', plan(n+1, t-c)))+g(f'translate(0 {ys:.1f})', couture)
_R = random.Random(3)
COUT = {0: ''.join(S([(-160+dx, y), (120+dx, y-90-h), (420+dx, y-60), (760+dx, y-110-h), (1120+dx, y-50), (1240+dx, y+30), (800+dx, y+86), (300+dx, y+70)], cc) for dx, y, h, cc in ((0, -40, 30, '#7aa01c'), (60, 30, 10, '#2f6414'), (-60, 90, 0, VN))),
        12: bloc(-20, -90, 1120, 120, '#1d120c')+tr('M-20 -90H1100', '#5a2c14', 6)+''.join(bloc(x, -90, 26, 120, '#33190e', a=0) for x in range(40, 1080, 170)),
        13: ''.join(S([(-160+dx, y), (160+dx, y-60-h), (520+dx, y-40), (860+dx, y-80-h), (1240+dx, y), (820+dx, y+66), (300+dx, y+50)], cc) for dx, y, h, cc in ((0, -30, 20, '#14100a'), (40, 34, 0, '#0a0f06'))),
        26: S([(-60, -46), (200, -70), (540, -34), (880, -72), (1140, -40), (1140, 60), (700, 86), (300, 66), (-60, 90)], '#071404')}

# ------------------------------------------------------------ l'épisode
def dessin(t):
    n = max(1, sum(t >= x-1e-6 for x in DEB[:-1])); u = t-DEB[n-1]
    for m, sens in ((12, 1), (13, 1), (26, -1)):
        r = pano(t, m, sens, COUT[m])
        if r: return r
    for m in OUVRE:
        r = entree(t, m)
        if r: return r
    # 3 → 4 : on entre dans le miroir ; dedans, c'est déjà la place
    c = DEB[3]
    if c-.35 < t < c+.55:
        k = _f_(c-.35, c+.55, t); E = 1+.012*(d_(3)-.35); return plan(3, t-DEB[2], E=E*math.exp(1.15*k**1.4), k=rampe(0, 1, k)) if t < c else g('', (lambda s4: s4+miroir_seul(E*math.exp(1.15*k**1.4), t, k))(plan4(t, k)))
    s = plan(n, u, **reglage(n, t))
    for m in LUM: s += forme_nuit(t, m)
    v = fenetre(t, 6, .32, .34)
    if 0 < v < 1: s += tronc_passe(v, VX, DN, V)
    v = fenetre(t, 8, .42, .36)
    if 0 < v < 1: s += orage(v)
    v = fenetre(t, 10, .32, .34)
    if 0 < v < 1: s += tronc_passe(v, '#c9d3a0', '#7f9a4a', I, -1, 1)
    if DEB[7]-.36 < t < DEB[7]:                                                              # le cerf-volant arrive, tout près
        q = 1-_f_(DEB[7]-.36, DEB[7], t); s += au(KX, KY-5600*q**1.15, KE, voile8(), -16)
    v = fenetre(t, 17, .42, .50)
    if 0 < v < 1: s += parachute_v(540, mix(-380, 3150, v), 13.5, 0, (V, VP, '#5f8a1c', V, VP, VS), 0)
    v = fenetre(t, 18, .55, .55)
    if 0 < v < 1: s += papiers_passent(v)
    c = DEB[24]
    if c-.50 < t < c+.55: s += rideaux(rampe(c-.50, c-.03, t) if t < c else 1-rampe(c+.03, c+.55, t))
    c = DEB[29]
    if c-.45 < t < c+.50: s += perles(rampe(c-.45, c-.03, t) if t < c else 1-rampe(c+.03, c+.50, t))
    return s
KE = 50; KX, KY = 540-KE*36*.961-KE*30*.2756, 660-KE*36*-.2756+KE*30*.961                              # l'aile couvre tout le cadre
def voile8(): return re.sub(r'stroke-width="([\d.]+)"', lambda m: f'stroke-width="{float(m[1])*.5:.2f}"', oiseau_v(0, (I, VP, V, BL, AC, V)))
def plan4(t, k):
    r = commun.TEMPS; r.update(u=max(1e-6, t-DEB[3]), d=d_(4)); return g(f'translate(0 {-110*(1-rampe(0, 1, k)):.2f})', p04())
def miroir_seul(E, t, k): return trou_ov(E, miroir('', E))
def trou_ov(E, s): return trou(ovale(540, 520, 334*E), s)
def reglage(n, t):
    u = t-DEB[n-1]
    if n == 5: return dict(ferme=max(1-rampe(-.1, .0, u) if 0 else 0, rampe(DEB[5]-.55, DEB[5]-.03, t)))
    if n == 8: k = _f_(0, 1.15, u); q = 1-(1-k)**1.45; return dict(k8=zoom(KE, 4.3, q), dx8=(KX-450)*(zoom(KE, 4.3, q)-4.3)/(KE-4.3), dy8=(KY-470)*(zoom(KE, 4.3, q)-4.3)/(KE-4.3))
    if n == 28: return dict(e=rampe(-.25, .62, u)) if u < .62 else {}
    return {}
_d0 = dessin
def dessin(t):
    s = _d0(t)
    c = DEB[5]                                                                               # les lilas s'écartent sur le sous-bois
    if c <= t < c+.62: s += lilas_devant(1-rampe(c+.02, c+.62, t))
    c = DEB[27]                                                                              # le drap monte devant nous
    if c-.34 < t < c: q = rampe(c-.34, c-.02, t); commun.TEMPS.update(u=1e-6, d=4); e0 = rampe(-.25, .62, 0); a_, b_ = mix(-160, 300, e0), mix(1240, 800, e0); h_, l_ = (mix(x, 0, q)+y for x, y in ((1560, mix(-120, 300, e0)), (1560, mix(1540, 1010, e0)))); s += drap(a_, b_, h_, l_, '#d5dca0', 4, 0, I, halo(560, 560, 330, I, 5, .22))+drap(a_, b_, h_, l_, 'none', 4, 7, I)
    return s
def lilas_devant(f):
    """Les mêmes grappes qu'au plan 5, fermées puis écartées vers les bords."""
    commun.TEMPS.update(u=d_(5)); s = p05_grappes(f, mix(1., 2.1, 1-f)); return s

if __name__ == '__main__':
    os.chdir(RAC); a = sys.argv; rendre(dessin, a[1], float(a[2]) if len(a) > 2 else 0, float(a[3]) if len(a) > 3 else FIN)
