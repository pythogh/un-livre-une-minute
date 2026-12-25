"""Du miroir à l'église (29 → 30) : rien ne s'éteint, tout se transforme.
Les perles du rideau quittent leurs fils et deviennent les verres de la rosace et des trois fenêtres ; la baie s'arrondit ; le même sol change de carreaux ;
les murs du salon passent derrière nous. Lila marche d'un vrai pas, sur une seule ligne ; Ludo l'attendait, caché derrière elle."""
import functools
from lumiere import *
from lumiere import cadre
import commun
from marche import de_dos, JOINT, CADENCE

AX, BAIE = 540, (407.4, 672.6, 366.3, 691.7)                                                 # la baie du salon, dans son repère
VITRES = [(x, 8.6) for x in (-1.0, 0, 1.0)]

@functools.lru_cache(None)
def perles():
    """Chaque perle du rideau ouvert, comme dans salon() : (fil, hauteur 0-1, x, y, couleur). L'onde s'ajoute à part."""
    x0, x1, y0, y1 = BAIE; R = random.Random(12); o = []
    for i in range(19):
        for q in range(30):
            v = (q+.5)/30; y = mix(y0, y1, v)+R.uniform(-1, 1); m_ = (abs(i-9)+q) % 10; x = fil_x(i, v); xm = 540
            h = y0+110*(1-math.sqrt(max(0, 1-((x-xm)/132.6)**2)))*.92                       # l'arrondi de la baie cache les perles des coins
            if y > h: o.append((i, v, x, y, (V, VP, BL, AC, VP, V, I, VP, BL, V)[m_]))
    return o
def fil_x(i, v):
    x0, x1 = BAIE[:2]; u = (i+.5)/19; z = -1 if u < .5 else 1; bord = mix(x0, x1, .5+z*(.5-.17*(1-abs(u-.5)*2)-.02)); return mix(mix(x0, x1, u), bord, 1-(1-v)**5.5)
@functools.lru_cache(None)
def verres(cx=540, cy=372, r=172):
    """Les morceaux de verre de rosace() et des trois fenêtres : (contour, couleur, fenêtre ou None)."""
    P_ = lambda q, a: (cx+q*r*math.cos(a), cy+q*r*math.sin(a)); L = []
    for n, a0, a1, k in ((24, .80, .97, 0), (12, .52, .78, 1), (12, .27, .50, 2)):
        for i in range(n):
            t0, t1 = 2*math.pi*i/n+.02, 2*math.pi*(i+1)/n-.02; m = (t0+t1)/2
            if k == 1: L += [([P_(a0, m), P_(.65, t0), P_(a1, m), P_(.65, t1)], VT[(i*3) % 5], None), ([P_(a0, t0), P_(a0, m), P_(.65, t0)], VT[(i+5) % 10], None), ([P_(a1, t0), P_(a1, m), P_(.65, t0)], VT[(i*7+2) % 10], None), ([P_(a1, t1), P_(a1, m), P_(.65, t1)], VT[(i*7+4) % 10], None)]
            else: L.append(([P_(a0, t0), P_(a0, t1), P_(a1, t1), P_(a1, t0)], VT[(i*(3 if k else 7)+k) % 10], None))
    c = Cam(cx, 640, 620, 1.5)
    for j, (x, z) in enumerate(VITRES):
        a, b = c(x-.34, .9, z), c(x+.34, 2.5, z)
        for q in range(19):
            X, Y = a[0]+(q % 3)*17, b[1]-50+(q//3)*22; L.append((brut([(X, Y), (X+16, Y), (X+16, Y+21), (X, Y+21)], 0, 70, 1+int(X+Y)), VT[(q*3+int(x*4)) % 10], j))
    return L
def vitre_d(j):
    c = Cam(540, 640, 620, 1.5); x, z = VITRES[j]; a, b = c(x-.34, .9, z), c(x+.34, 2.5, z); mx = (a[0]+b[0])/2
    return f'M{a[0]:.1f} {a[1]:.1f}V{b[1]:.1f}Q{a[0]:.1f} {b[1]-26:.1f} {mx:.1f} {b[1]-46:.1f}Q{b[0]:.1f} {b[1]-26:.1f} {b[0]:.1f} {b[1]:.1f}V{a[1]:.1f}Z', a[1]
@functools.lru_cache(None)
def partage(ax, ay, ak):
    """Quelle perle va dans quel verre : chacun reçoit des perles selon sa surface, prises au plus près."""
    from scipy.optimize import linear_sum_assignment
    B, W = perles(), verres(); R = random.Random(3); aire = [abs(sum(x0*y1-x1*y0 for (x0, y0), (x1, y1) in zip(P, P[1:]+P[:1])))/2 for P, *_ in W]; n = len(B); T = [(w, 0.) for w in range(len(W))]
    q = [1]*len(W)
    while len(T) < n: w = max(range(len(W)), key=lambda j: aire[j]/(q[j]+.5)); q[w] += 1; T.append((w, 1.))
    pts = []
    for w, ec in T:
        P = W[w][0]; c = np.mean(P, 0); s = P[R.randrange(len(P))]; e = P[R.randrange(len(P))]; u = R.random(); pts.append(tuple(c+ec*.62*((np.array(s)*(1-u)+np.array(e)*u)-c)))
    C = np.array([[(ax+ak*b[2]-x)**2+(ay+ak*b[3]-y)**2 for x, y in pts] for b in B]); I_, J_ = linear_sum_assignment(C); return [(T[j][0], pts[j]) for j in J_]

def carreaux(k, zoom, ax, ay, ak):
    """Un seul sol, celui du salon qui devient celui de l'église : mêmes dalles, la perspective et les couleurs glissent de l'une à l'autre."""
    cam = camera(k, zoom, ay, ak); s = D([cam(-2.05, 7.7), cam(2.05, 7.7), cam(2.6, .9), cam(-2.6, .9)], teinte('#0c0806', DN, k))
    Zs = lambda j: min(1.25+.4*j, 7.6); Ze = lambda j: 1.35*1.115**j if j >= 0 else .9; ch = lambda c, q, op: teinte(c, DN, op) if q < 1 else c
    for j in range(17):
        z0, z1 = Zs(j), Zs(j+1); y0, y1 = Ze(j), Ze(j+1)
        for i in range(12):
            a = i-1; b = min(max(a, 0), 9); mx, mz = -2+a*.4+.2, (z0+z1)/2; q = abs(mx)/((.60+.20*(7.6-mz))*1.15); cl = (a+j) % 2; q_ = (I, V) if q < .55 else (VP, '#6f9a1a') if q < 1 else (V, VS) if q < 1.22 else ('#1d130d', '#0f0a08')
            if mz > 6 and q >= 1: q_ = ('#2a1a11', '#140d09')
            cs = q_[0] if cl else q_[1]; ex, ez = -1.86+i*.31+.155, (y0+y1)/2; e = math.hypot(ex/.98, (ez-3.0)/1.7); ce = ('#2a180f', '#20120b')[(i+j) % 2] if e > 1 else teinte(VT[(i*3+j*7) % 10] if e < .86 else AC, DN, .10+.5*e**3)
            # les dalles changent l'une après l'autre, du fond vers nous
            kc = rampe(0, 1, max(0, min(1, k*1.7-.7*(1-j/16)))); X0, X1 = -2+max(0, min(10, a))*.4, -2+max(0, min(10, a+1))*.4; E0, E1 = -1.86+i*.31, -1.55+i*.31; g_ = mix(.012, .008, k)
            xa, xb = mix(X0, E0, k)+g_, mix(X1, E1, k)-g_*(1 if X1 > X0 or k > .1 else 0); za, zb = mix(z0+.012, y0*1.004, k), mix(z1, y1, k)
            if xb > xa and zb > za+.002: s += D([cam(xa, za), cam(xb, za), cam(xb, zb), cam(xa, zb)], teinte(cs, ce, kc))
    return s
def camera(k, zoom, ay, ak):
    """L'œil, du salon à l'église : une seule caméra qui passe de l'une à l'autre. (x, z) au sol → l'image."""
    vy, f, h = mix(ay+ak*520, 372+268*zoom, k), math.exp(mix(math.log(900*ak), math.log(620*zoom), k)), mix(1.45, 1.5, k); return lambda x, z, y=0.: (540+f*x/z, vy+f*(h-y)/z)

def lila_marche(robe, ombre_, corps, lum, pousse, cyc, m):
    """Lila tondue, de dos, avec les jambes de la marche validée ; à l'arrêt, exactement lila_r."""
    if m <= .002: return lila_r(robe, ombre_, corps, lum, pousse)
    J, (bx, by, bas, ep, _) = de_dos(cyc, m, corps, .95); L = de_dos(cyc, m, lum, .95)[0]; s = lila_r(robe, ombre_, corps, lum, pousse); ch = re.findall(r'<path[^>]*/>|</?g[^>]*>', s); o, n = '', 0
    for x in ch:                                                                              # les jambes debout sont les quatre premiers tracés de chaque passe
        if x.startswith('<path'):
            n += 1
            if n in JAMBES: continue
        o += x
    return g('translate(-1.5 -.5)', L)+J+g(f'translate({.5*bx:.2f} {by:.2f}) rotate({.6*bas:.2f} 0 -60)', o)
JAMBES = set()
def _compte():
    n1 = len(re.findall('<path', lila(0, 1, I, IO, DN, jambe=DN))); r1 = 2; JAMBES.update({1, 2, 3, 4}); JAMBES.update({n1+r1+q for q in (1, 2, 3, 4)})
_compte()

def passage(t, c, A):
    """A : le module anim. De c-1.15 à c+1.10."""
    P = A.P; u = t-A.DEB[28]; e_, rp = A.e_, lambda a, b: rampe(c+a, c+b, t); G = 2*(1+.014*u)-1; ax, ay, ak = 540-540*1.465*G, 520-915*G, 1.465*G
    E = (1+.014*u)*math.exp(1.55*A.part(t, c-1.05, c+.30)); k = rp(-.85, .95); zoom = A.zc(30, t-c, 'figs')
    b = A.nef(A.Pile(30, t-c).ote('eux ludo lila sol'), A.vient(t, c-.40, c+.95)); zm = A.zc(30, t-c, 'mur'); M = lambda x, y: (540+(x-540)*zm, 372+(y-372)*zm); TM = f'translate({540*(1-zm):.3f} {372*(1-zm):.3f}) scale({zm:.5f})'
    commun.TEMPS.update(u=max(1e-6, u), d=A.d_(29), t=t); T_ = f'translate({ax:.2f} {ay:.2f}) scale({ak:.5f})'; sa = dict(couches(salon(1., 5.6)))
    # les murs du salon passent derrière nous, le mur du fond s'ouvre et prend la couleur de l'église
    S_ = math.exp(1.9*A.part(t, c-1.05, c+.55)); vy = ay+ak*520; pas_ = lambda n, s: g(f'translate({540*(1-n):.2f} {vy*(1-n):.2f}) scale({n:.5f})', g(T_, s)); w = 237*ak*S_; mur = teinte('#1a0f0a', '#7a411c', rp(-.75, .55))
    s = pas_(S_, sa['fond'])+D([(540-w, vy-195.4*ak*S_), (540+w, vy-195.4*ak*S_), (540+w, 1500), (540-w, 1500)], mur)
    s += carreaux(k, zoom, ax, ay, ak); hal = 1-rp(-.6, .4)
    if hal > .003: s += g(T_, halo(540, 529, 400, VP, 6, .07*hal, 1.05))
    # les trois fenêtres montent de leur appui
    for j in range(3):
        d, y = vitre_d(j); v = rp(-.55+.07*j, .05+.07*j)
        if v > .002: s += g(TM, g(f'translate(0 {y*(1-v):.2f}) scale(1 {v:.4f})', p(d, DN)+tr(d, AC, 5)))
    # la baie s'arrondit ; on voit toujours le jardin derrière
    q = rp(-.62, .40); x0, x1, y0, y1 = BAIE; r = 172*zm; F_ = A.melange([(ax+ak*x, ay+ak*y) for x, y in A.arc(x0, x1, y0, y1)], [M(*w_) for w_ in A.disque(540, 372, 172)], q); d = poly([tuple(w_) for w_ in F_])
    jardin = fond(I)+halo(540, y0+130, 190, VP, 4, .16)+S([(x0, y1-74), (x0+70, y1-96), (560, y1-80), (x1, y1-104), (x1, y1, 1), (x0, y1, 1)], VP)+S([(x0, y1-34), (540, y1-50), (x1, y1-30), (x1, y1, 1), (x0, y1, 1)], V)
    s += tr(d, '#5a2c14', 2*.12*r*q)+tr(d, AC, mix(5*ak, 2*.06*r, q))+clip(d, D([(-20, -20), (1100, -20), (1100, 1400), (-20, 1400)], I)+g(T_, jardin)+D([(-20, -20), (1100, -20), (1100, 1400), (-20, 1400)], DN, rp(-.05, .55)))
    # les fils remontent, les perles partent, les verres se forment
    X_, B, W = partage(540-540*1.465, 520-915., 1.465), perles(), verres(); fils = ''
    for i in range(19):
        v1 = 1-rp(-1.05+.012*i, -.1+.012*i)
        if v1 > .01: fils += tr('M'+'L'.join(f'{fil_x(i, v)+onde(2.1, i*.7, 5*v*v):.1f} {mix(y0, y1, v):.1f}' for v in [v1*n/8 for n in range(9)]), '#33190e', 1.2)
    s += clip(d, g(T_, fils)); vol, reste, arr = '', '', {}
    for n, ((i, v, x, y, cc), (w_, (tx, ty))) in enumerate(zip(B, X_)):
        dep = c-1.08+.46*(1-v)+.012*((n*7) % 11); f = rampe(dep, dep+.80, t); arr.setdefault(w_, []).append(dep+.80); X, Y = ax+ak*(x+onde(2.1, i*.7, 5*v*v)), ay+ak*y; U, Z = M(tx, ty); co = math.sin(math.pi*f)*(.10+.05*(n % 3)); bx, by = mix(X, U, f)-(Z-Y)*co*(1 if X < 540 else -1)*.5, mix(Y, Z, f)-abs(U-X)*co*.6
        z_ = el(round(bx, 1), round(by, 1), 4.3*ak, 4.8*ak, teinte(cc, W[w_][1], rampe(.35, .95, f)))
        if f < 1: vol += z_
        elif t < max(arr[w_])+.5: reste += z_
    V_, vit = '', ['', '', '']
    for j, (F, cc, fen) in enumerate(W):
        a0, a1 = min(arr[j]), max(arr[j]); v = rampe(a0-.12, max(a1, a0+.1)+.22, t)
        if v > .003: m_ = np.mean(F, 0); q_ = D([(m_[0]+(x-m_[0])*v, m_[1]+(y-m_[1])*v) for x, y in F], cc); V_, vit = (V_+q_, vit) if fen is None else (V_, [a_+(q_ if n == fen else '') for n, a_ in enumerate(vit)])
    pl = rp(.05, .65); c0 = rp(-.35, .45); plomb = ''
    if pl > .003:
        for n, a0, a1 in ((24, .80, .97), (12, .52, .78), (12, .27, .50)):
            for i in range(n): a = 2*math.pi*i/n+.02; plomb += tr(f'M{540+a0*172*math.cos(a):.1f} {372+a0*172*math.sin(a):.1f}L{540+a1*172*math.cos(a):.1f} {372+a1*172*math.sin(a):.1f}', DN, 5*pl)
        plomb += ''.join(el(540, 372, 172*z, 172*z, 'none', DN, 7*pl) for z in (.51, .79))
    s += g(TM, V_+plomb+(el(540, 372, 172*.26*c0, 172*.26*c0, I)+au(540, 376, 172*.0019*c0, oiseau(V, VS, DN)) if c0 > .003 else '')+''.join(clip(vitre_d(j)[0], vit[j])+(tr(vitre_d(j)[0], AC, 5) if rp(-.55+.07*j, .05+.07*j) > .99 else '') for j in range(3)))+reste+vol
    # le reste du salon s'en va sur les côtés, les piliers et les bancs de l'église viennent se poser
    s += pas_(S_, sa['miroirs']) if S_ < 5.5 else ''
    s += pas_(S_**1.15, sa['globes']); ra = 1-rp(-.95, -.1); s += g('scale(1)', g(T_, sa['air']), ra) if ra > .003 else ''
    s += b.svg('n* banc*')+b.va('rais air eclats', op=rp(-.2, .8)).svg('rais air'); s += pas_(S_**1.5, sa['fauteuil'])
    # Lila marche jusqu'à Ludo : une seule ligne, une seule vitesse, de vrais pas ; lui ne bouge pas, on le découvre
    k_ = k; cam = camera(k_, zoom, ay, ak); zl = mix(5.6, 3.55, k_); fy = cam(0, zl)[1]+4*ak*(1-k_); f1 = A.perso(30, t-c, 580, 640+620*1.5/3.55, 1.62); l1 = A.perso(30, t-c, 496, 640+620*1.5/3.55, 1.72)
    lx, lk = mix(540, f1[0], k_), math.exp(mix(math.log(ak*1.86*6.9/5.6), math.log(f1[2]), k_)); m = rampe(c-1.05, c-.70, t)*(1-rampe(c+.55, c+1.0, t)); cyc = JOINT+CADENCE/2*max(0, t-(c-1.05))
    zi = mix(13., 3.55, k_); uy = cam(0, zi)[1]; uk = l1[2]*math.exp(mix(math.log(.40), 0, k_)); ux = mix(mix(540, lx, .6), l1[0], k_**1.5)
    s += ombre(ux, uy, 26*uk/l1[2], mix(540, 420, k_), 1400, 80, DN, .72*rp(-.5, .5))+au(ux, uy, uk, ludo_n(VP, DN)) if k_ > .02 else ''
    s += ombre(lx, fy, mix(24*ak, 26, k_), mix(ax+ak*555, 640, k_), 1400, mix(115*ak*.95, 80, k_), teinte('#1c2912', DN, k_), mix(.9, .72, k_))+au(lx, fy, lk, lila_marche(teinte('#ddd2b4', I, k), teinte('#8a7f5e', IO, k), teinte('#14100b', DN, k), teinte(I, VP, k), 1-k, cyc, m))
    # la glace, ses reflets et son cadre passent autour de nous, ensemble
    G0, G1 = P.ovale29(); verre = g(f'translate({540*(1-E):.2f} {520*(1-E):.2f}) scale({E:.4f})', D([(250, 60), (360, 60), (250, 1000), (90, 1000)], I, .08)+D([(400, 60), (430, 60), (320, 1000), (280, 1000)], I, .07)+commun.biseau(G0, G1))
    return clip(poly(A.ovale(540, 520, 336*E)), s+verre)+(trou_(A, E, couches(P.miroir('', E))[0][1]) if E < 5 else '')
def trou_(A, E, s): return g('scale(1)', A.trou(A.ovale(540, 520, 336*E), s))
def ombre(x, y, w, x2, y2, w2, c=DN, op=.8): return D([(x-w, y), (x+w, y), (x2+w2, y2), (x2-w2, y2)], c, op)
