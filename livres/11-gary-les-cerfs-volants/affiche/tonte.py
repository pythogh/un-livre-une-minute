"""Du café à la place (26 → 27), et la tonte. Lila ne quitte pas le centre ; les trois voisins qui l'épiaient deviennent le premier rang de la foule ;
les pavés de la place se posent autour d'elle et recouvrent le café. Ses cheveux tombent ensuite, sur « on la tond »."""
import functools
from lumiere import *
import commun
QUAND = (.80, 1.75)                                                                          # secondes après la coupe : « on la tond »
def coiffe(q, c='#120c08', lum=I):
    """Ses cheveux longs, vus de dos ; q : 0, entiers ; 1, tombés. Le bas remonte, mèche après mèche, jusqu'à la nuque."""
    if q >= .999: return ''
    P = [(0.4, -136.4), (5.8, -135.2), (9.6, -130.4), (10.8, -123), (11.6, -114), (13.4, -105), (14.2, -99, 1), (9.4, -96.8), (5, -98), (0, -96.6), (-5, -98), (-9.4, -97), (-13.4, -99.6, 1), (-12.4, -107), (-11.4, -115), (-10.6, -123.6), (-9.2, -130.8), (-5.4, -135.2)]
    fin = rampe(.58, 1, q); ht = mix(-136.4, -132.8, fin); lg = lambda x: mix(1, .60, rampe(0, .66, max(0, q-.05-.05*math.sin(x*1.1+.5))))      # d'abord la longueur ; puis le duvet s'éclaircit jusqu'à la peau, sans calotte qui s'éteint
    c, lum = teinte(c, '#cf9f63', fin), teinte(lum, '#cf9f63', fin)
    f = lambda x, y: (x*mix(1, .84, rampe(0, .6, q)), ht+(y+136.4)*lg(x))
    R_ = []
    for n, (x, y, *r) in enumerate(P):                                                        # à la fin, chaque point rejoint le contour du crâne
        X, Y = f(x, y); w = 2*math.pi*n/len(P); R_.append((mix(X, 8.3*math.sin(w), fin), mix(Y, -121.2-11.4*math.cos(w), fin), *(r if fin < .3 else [])))
    return vivre(g(f'translate({1.2*(1-fin):.2f} {-.7*(1-fin):.2f})', S(R_, lum))+S(R_, c), 1.1, 1.0, 133, 1)       # il respire avec elle
@functools.lru_cache(None)
def meches_(n=16, g_=6):
    """Où tombent les mèches : les mêmes que sur la planche validée."""
    R = random.Random(g_); return [(R.gauss(0, 120), R.uniform(-10, 100), R.uniform(.16, .34), R.uniform(0, 360)) for _ in range(n)]
def tombees(cx, cy):
    """Les mèches tombent de sa tête, une à une, et restent au sol."""
    s = ''; F = lambda c: S([(0, -60), (18, -30), (6, 10), (24, 50), (8, 90, 1), (-2, 48), (-18, 8), (-10, -30)], c); a, b = QUAND
    for i, (dx, dy, k, r) in enumerate(meches_()):
        t0 = a+.02+(b-a)*.62*((i*7) % 16)/16; v = K(t0, t0+.58); w = K(t0-.05, t0+.10)
        if w > .01: x0 = 24*math.sin(i*2.4); s += au(cx+mix(x0, dx, v**.8), mix(cy-248, cy+dy, v*v), k*w, F(teinte('#120c08', I, rampe(.12, .5, v))), r-(1-v)*150*(1 if i % 2 else -1))
    return s
def sur_chaise(v):
    """Elle, assise ; v : le dossier de la chaise monte derrière elle (.45, encore sous le comptoir ; 1, en place)."""
    s = elle_chaise(1)
    if v >= .999: return s
    i = [m.start() for m in re.finditer('<path', s)][-9]; return s[:i]+g(f'scale(1 {v:.4f})', s[i:])
def nuance(s, k, de=DN): return s if k >= 1 else re.sub('#[0-9a-fA-F]{6}', lambda m: teinte(de, m[0].lower(), k), s)
_N = re.compile(r'-?\d+\.?\d*')
@functools.lru_cache(2)
def paves(s):
    """Les pavés du plan 27, un par un : (dessin, centre)."""
    o = []
    for m in re.findall(r'<path[^>]*/>', s)[1:]:
        q = [float(v) for v in _N.findall(re.search(r' d="([^"]*)"', m)[1])]; o.append((m, sum(q[::2])/len(q[::2]), sum(q[1::2])/len(q[1::2])))
    return o
# les voisins du 26 et leur place dans la foule du 27 : (x, y, taille, coiffe, tête, numéro)
VOISINS = ((250, 900, 3.7, 'beret', 7, 6), (560, 1080, 2.9, 'chignon', -3, 3), (862, 880, 3.9, 'foulard', -7, 0))
C25 = [(-15, 30), (15, 30), (50, 46), (66, 78), (72, 130, 1), (80, 420, 1), (-80, 420, 1), (-72, 130, 1), (-66, 78), (-50, 46)]
C27 = [(-13, 26), (13, 26), (44, 46), (58, 84), (74, 160), (96, 640, 1), (-96, 640, 1), (-74, 160), (-58, 84), (-44, 46)]
PLACE = {6: (168, 345, 1.75), 3: (88, 300, 2.05), 0: (8, 335, 1.75)}

def passage(t, c, A):
    u0, u1 = t-A.DEB[24], t-c; e = A.e_(t, c-.85, c+1.0); b = A.Pile(27, u1); ce = A.cafe(t, vide=True); commun.TEMPS.update(u=u1 if abs(u1) > 1e-6 else 1e-6, d=A.d_(27), t=t)
    # la caméra est attachée à Lila : même point, même échelle pour le café, pour elle et pour la place
    z6 = A.zc(25, u0, 'vue'); k0 = 2.76*z6; y0 = A.FOC[25][1]+(1045-A.FOC[25][1])*z6-3*k0; F = A.ou(27, u1, 540, 740, 'elle'); k1 = 2.25*A.zc(27, u1, 'elle')
    k, y = math.exp(mix(math.log(k0), math.log(k1), e)), mix(y0, F[1], e); s0, s1 = k/k0, k/k1
    T0 = f'translate({540*(1-s0):.2f} {y-y0*s0:.2f}) scale({s0:.5f})'; T1 = f'translate({540*(1-s1):.2f} {y-F[1]*s1:.2f}) scale({s1:.5f})'
    s = fond(DN)+g(T0, ce)
    # les pavés se posent autour d'elle, de proche en proche, et recouvrent le café
    R_ = 1500*A.part(t, c-.78, c+.80)**.9; f = b._q('fond')[0]; rho = lambda x, yy: math.hypot((x-540)/1.05, (yy-735)/.80); sol = ''
    if R_ > 1:
        for m, x, yy in paves(f[1]):
            v = max(0, min(1, (R_-rho(x, yy))/170)); v = v*v*(3-2*v)
            if v > .02: sol += m if v > .995 else f'<g transform="translate({x*(1-v):.1f} {yy*(1-v):.1f}) scale({v:.3f})">{m}</g>'
        r = max(0, R_-105); tache = [(540+1.05*r*(1+.03*math.sin(5*a+1)+.02*math.sin(11*a))*math.sin(a), 735-.80*r*(1+.03*math.sin(5*a+1)+.02*math.sin(11*a))*math.cos(a)) for a in [q*math.pi/40 for q in range(80)]]
        s += g(T1, g(f[2] or 'scale(1)', (D(tache, VX) if r > 0 else '')+sol))
    fa = A.e_(t, c-.1, c+.85); s += g(T1, b.svg('faisceau'), round(fa, 3)) if fa > .003 else ''
    # elle : la même, à contre-jour au comptoir, puis dans la lumière sur sa chaise ; le comptoir la cache tant que les pavés ne sont pas là
    om = A.e_(t, c-.15, c+.7); s += g(T1, b.svg('ombre_elle'), round(om, 3)) if om > .003 else ''
    lu = A.e_(t, c-.35, c+.65); bar = A.FOC[25][1]+(835-A.FOC[25][1])*A.zc(25, u0, 'voilage'); yb = y-y0*s0+bar*s0; elle = au(540, y, k, g(f'scale({mix(.80, 1, A.e_(t, c-.85, c-.35)):.4f} 1)', nuance(sur_chaise(mix(.45, 1, A.e_(t, c-.50, c+.12))), lu, '#120c08')+coiffe(0, lum=teinte('#120c08', I, lu))))
    rr = max(0, R_-60); vue = f'M-50 -400H1130V{yb:.1f}H-50Z'
    x_, z_ = A.e_(t, c-.85, c-.66), 1-A.e_(t, c-.66, c-.45); s += clip(vue, (g('scale(1)', au(540, y+3*k0*s0, k, lila_age(1., '#120c08', None, .12, 0., 0., None, A.cycle(t), (200, 500))), round(z_, 3)) if z_ > .003 else '')+(g('scale(1)', elle, round(x_, 3)) if x_ < 1 else elle))
    if rr > 0: s += clip(f'M-50 {yb-.5:.1f}H1130V1500H-50Z', g(f'translate(0 0)', clip(poly([(540+s1*1.05*rr*math.sin(q*math.pi/30), y+(735-F[1])*s1-s1*.80*rr*math.cos(q*math.pi/30)) for q in range(60)]), elle)))
    # les autres entrent par les bords ; les trois voisins, eux, étaient déjà là : ils se resserrent autour d'elle
    for j, w in enumerate((8, 36, 62, 88, 115, 141, 168, 192, -14)):
        if j in PLACE: continue
        q = 1-A.vient(t, c-.25+.03*j, c+.72+.02*j); b.va(f'o{j}', dx=900*q*math.cos(math.radians(w)), dy=1050*q*max(.25, math.sin(math.radians(w))))
    s += ''.join(b.svg(f'o{j}') for j in range(9) if j not in PLACE)
    e2 = A.e_(t, c-.80, c+.98); commun.TEMPS.update(u=u0, d=A.d_(25)); zg = A.zc(25, u0, 'gens'); G_ = []
    for x, yy, kk, ty, r, j in VOISINS:
        r += -5+onde(1.05, x*.01, 1.7); a0 = (*A.ou(25, u0, x+onde(.8, x*.02, 9), yy+onde(1.5, x*.013, 5), 'gens'), kk*zg); G_.append((a0, ty, r, j))
    commun.TEMPS.update(u=u1 if abs(u1) > 1e-6 else 1e-6, d=A.d_(27), t=t)
    for a0, ty, r, j in G_:
        w, q, kk = PLACE[j]; q = q-20*K(0, 3.6)+20; w = math.radians(w); X, Y = 540+q*1.12*math.cos(w), 770+q*math.sin(w); ro = math.degrees(math.atan2(730-Y, 540-X))+90; X, Y = A.ou(27, u1, X, Y, f'o{j}'); kk *= A.zc(27, u1, f'o{j}')
        P_ = [(mix(p0[0], p1[0], e2), mix(p0[1], p1[1], e2), *([1] if len(p0) > 2 else [])) for p0, p1 in zip(C25, C27)]; n1, n2, lum = teinte(DN, '#071404', e2), teinte('#1d110b', '#071404', e2), teinte(VP, '#071404', A.e_(t, c-.2, c+.8))
        f_ = lambda a, b_: S(P_, a)+g(f'rotate({r*(1-e2):.2f})', tete(ty, a, b_)); s += au(mix(a0[0], X, e2), mix(a0[1], Y, e2), math.exp(mix(math.log(a0[2]), math.log(kk), e2)), g('translate(0 -2.4)', f_(lum, lum))+f_(n1, n2), ro*e2)
    return s+b.va('air', op=e).svg('air')
