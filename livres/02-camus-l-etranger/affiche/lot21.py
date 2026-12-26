"""Livre 2 · 5 → 8 : on ne quitte plus Meursault. Il laisse les autres, s'assoit sur le muret, fume et boit son café (6) ; il pleut des larmes, l'eau monte (7) ;
le lendemain, le soleil se lève, il plonge du même mur (8), et la caméra le suit dans l'eau jusqu'à la mer du plan 9, inchangée.
PYTHONPATH=outils python3 …/lot21.py [début fin | instants…]"""
from lot20 import *
import lot20 as L20, lot19 as L19, lot7 as L7, lot1 as L1, lot3 as L3
from lot1 import cigarette, fumee, bol, goutte, nageur, sillage
from plan6 import comblee, passe
from affiche import _f
OUT = 'out/camus-lot21'
MONTE = (12.08, 13.14)
T0, T1 = 11.98, 13.46                                        # la caméra descend
AX, AY, HM = L20.AX6, MUR[2], MUR[3]
SX, SY, HOR, KS = 700, 860, 480, .60                         # au 6 : où il est assis, l'horizon, sa taille
ZF = KS/.108; PF = .0258; BASE = SY+HM*ZF; QF = (BASE-HOR)*PF/ZF
XS, YS, ZR = 500, 670, .40/KS                                # au 8 : la même place, vue de plus loin
XE = XS+160                                                  # où il entre dans l'eau


# ------------------------------------------------------------ son chemin : à l'intersection, il continue vers la droite, au même pas
L19.ZC, L19.VERS = 1.45, (443, 650)                          # au 5, la caméra garde dans l'image la tombe et lui
L19.DT = (98, 99)                                            # plus de demi-tour
_lieu = L19.lieu; VIT = .93*V0
_R = [_lieu(-1, t) for t in np.arange(5.6, 9.9, .02)]; _n = next(i for i, q in enumerate(_R) if q[0] >= 728); TJ = 5.6+.02*_n     # l'instant où il est à l'intersection
_Q = np.array(ouverte([_R[_n], (784, 906), (832, 903.5), (AX, AY-7.6), (AX+40, AY-6)], 60))
_QD = np.r_[0, np.cumsum(np.hypot(*np.diff(_Q, axis=0).T))]; _FIN = float(np.interp(AX, _Q[:, 0], _QD))
TA = TJ+_FIN/VIT                                             # l'instant où il serait au bord, sans ralentir ; il s'éteint en douceur autour
def lieu(i, t):
    if i >= 0 or t < TJ: return _lieu(i, t)
    a, d = TA-.22, .44; u = max(0, min(1, (t-a)/d)); q = VIT*(min(t, a)-TJ)+VIT*d*(u-u*u/2); return float(np.interp(q, _QD, _Q[:, 0])), float(np.interp(q, _QD, _Q[:, 1]))
L19.lieu = lieu; L19.trajet.cache_clear()
ASS = (12.96, 13.74)                                        # il s'assoit au bord, les jambes dans le vide


# ------------------------------------------------------------ le pays, du ciel jusqu'à hauteur d'homme
class Vue6:
    def __init__(s, t):
        u = rampe(T0, T1, t); X0, Y0, Z0 = L19.vue5(T0); s.Z = zoom(Z0, ZF, rampe(T0, T1-.06, t)); s.P = PF*rampe(T0, T1, t)**2.4; s.q = mix(1, QF, u); s.h = .15*u
        s.ox = mix(X0+(AX-L19.C1[0])*Z0, SX, u); s.oy = mix(Y0+(AY-L19.C1[1])*Z0, BASE, u); s.hor = s.oy-s.Z*s.q/s.P if s.P > 1e-6 else -1e6; s.drop = 0; s.k = rampe(*MONTE, t); s.bas = 660*(1-s.k)      # le mur est plus près que le reste : il entre par le bas de l'image
    def __call__(s, x, y):
        w = 1-s.P*(y-AY)
        if w < .13: return 0, 0, 0
        return s.ox+s.Z*(x-AX+s.h*(y-AY))/w, s.oy+s.Z*s.q*(y-AY)/w+(s.drop if y > AY else 0), s.Z/w
    def forme(s, G, c, dev):
        lim = AY+(.86/s.P if s.P > 1e-5 else 9e3); G = G.intersection(box(-6e3, AY, 8e3, max(AY+1, min(9e3, lim))) if dev else box(-6e3, -9e3, 8e3, AY+(.8 if s.P < .02 else 0))); d = ''
        for H in getattr(G, 'geoms', [G]):
            if H.is_empty or H.geom_type != 'Polygon': continue
            for a in (H.exterior, *H.interiors): d += poly([(lambda q: (q[0], q[1]))(s(x, y-1e-4 if not dev else y+1e-4)) for x, y in a.segmentize(30).coords])
        return f'<path d="{d}" fill="{c}" fill-rule="evenodd"/>' if d else ''
def bord(y, k):
    """Le chemin longe le mur, avec une bande d'herbe entre les deux ; ils arrivent avec lui."""
    r = random.Random(8); e = mix(84, 54, k); l = mix(64, 40, k); s = carre(-900, y-e-l, 3400, l+4, CR)+p('M-900 %.1fH2500V%.1fH-900Z' % (y-e, y+80), JA)
    for i in range(26): x, h = -140+66*i+r.uniform(-20, 20), r.uniform(.12, .8); q = r.uniform(1.6, 2.8); s += touffe(x, y-e*h, q, JF if i % 3 else JO) if abs(x-SX) > 150 else ''
    return s
@lru_cache(None)
def joints(x0, x1):
    """Où tombent les joints du premier rang."""
    r = random.Random(70); a = MUR[0]; Q = [a]
    while a < x1: a += r.uniform(12, 20); r.random(); Q.append(a)
    a = MUR[0]
    while a > x0: a -= r.uniform(12, 20); r.random(); Q.append(a)
    return Q
@lru_cache(None)
def sol_plat():
    F, _ = L15.pays_formes(); G, _ = terrain(); return [(a.buffer(0), c) for a, c in [*F, *G] if not a.is_empty]
@lru_cache(None)
def poses(ferme_):
    """Tout ce qui est posé sur le sol. ferme_ : la tombe est refermée, les hommes sont partis."""
    _, I = terrain(); I = list(I)+[(x, y, agave(x, y, k)) for x, y, k in ((1180, 660, 1.), (1330, 770, .9))]+[(x, y, touffe(x, y, 1)) for x, y in ((1150, 720), (1210, 800), (1290, 690), (1120, 830), (1400, 640), (1240, 560))]; I.append((120, 429, muret([(6, 432), (60, 424), (140, 422), (226, 430)], .72, 11)))
    for f, x, y, k, c in DECOR:
        if not (ferme_ and f is terre_): I.append((x, y, g(f'translate({x} {y}) scale({k})', f(c, JF, INK))))
    I += [(FX+44, FY+16, comblee())] if ferme_ else [(FX+40, FY+30, abord())]
    return sorted(I, key=lambda q: q[1])
NOIR_ = '#0c1e3b'
NUITB = [(JA, NOIR_), (JO, '#112747'), (JF, NOIR_), (BLE, '#102443'), (CR, '#2c4f80'), (PAP, '#254672'), (SAB, '#1b3862'), (OMB_, '#152e54'), (BF, '#091830'), (BL, '#102c56'), (INK, NOIR_), ('#5a3600', NOIR_), ('#e0d2ad', NOIR_), ('#443c42', NOIR_), ('#352e33', NOIR_)]
SOLB = [(a, {CR: '#132b4e', PAP: '#122949', SAB: '#10264a', OMB_: NOIR_}.get(a, b)) for a, b in NUITB]      # le pays est presque noir ; le mur, un peu moins
def nuit(s, k, D=NUITB):
    if k <= 0: return s
    for i, (a, _) in enumerate(D): s = s.replace(f'"{a}"', f'"@{i}@"')
    for i, (a, b) in enumerate(D): s = s.replace(f'"@{i}@"', f'"{passe(a, b, k)}"')
    return s
def ombre_nuit(t): return rampe(14.62, 15.36, t)*(1-rampe(16.22, 16.82, t))
JOUR2 = 15.80                                                # dans le noir : on est déjà au lendemain
def pays6(t):
    A = Vue6(t); n = ombre_nuit(t); lend = t > JOUR2; s = ''
    dedans = lambda X, Y, e: e > 0 and -460-90*e < X < 1640+130*e and -260 < Y-150*e*0 and Y-90*e < 1500
    if A.hor > -420:                                           # le ciel, le soleil qui se couche, puis se lève de l'autre côté
        s += carre(-900, -900, 3400, A.hor+1000, teinte(BL, '#123059', n)); r = random.Random(3)
        if n > 0:
            for i in range(80): a = r.choice((2.5, 3, 4.5))*n*(.8+.2*S(3*t+i)); s += el(r.uniform(-120, 1600), r.uniform(-140, 420), a, a, MER)
        sx, sy = (900, mix(A.hor-235, A.hor+150, _f(13.4, 15.25, t)**1.7)) if not lend else (330, mix(A.hor+150, A.hor-250, 1-(1-_f(16.10, 17.5, t))**2)); s += el(sx, sy, 118, 118, JA)
        H = A.hor; q = p(poly(lissage([(-900, H-20, 1), (-420, H-34), (-60, H-10), (160, H-60), (420, H-28), (700, H-82), (960, H-44), (1240, H-66), (1500, H-24), (2500, H-30, 1), (2500, H+60, 1), (-900, H+60, 1)], 8)), JO)
    else: q = ''
    q += carre(-900, max(-900, A.hor), 3400, AY and max(0, A.oy-max(-900, A.hor)), JA)
    for dev in (False, True):
        c = ''.join(A.forme(G, co, dev) for G, co in sol_plat())
        if not lend: c += A.forme(Poly_(FOSSE), INK, dev)
        R = []
        for i, x, y, k in L15.pays_formes()[1]:
            if (y > AY) == dev: X, Y, e = A(x, y); R.append((y, g(f'translate({X:.1f} {Y:.1f}) scale({e:.4f}) translate({-x} {-y})', arbre1(i, x, y, k, t)))) if dedans(X, Y, e) else None
        for x, y, d in poses(lend):
            if (y > AY) == dev:
                X, Y, e = A(x, y)
                if dedans(X, Y, e) and (e < 4.2 or dev or abs(X-600) > 420): R.append((y, g(f'translate({X:.1f} {Y:.1f}) scale({e:.4f}) translate({-x} {-y})', d)))
        if not lend and not dev:
            pc = L19.PC0; w = lambda y: 1-A.P*(y-AY)
            R.append((pc[1]-60, A.forme(Poly_([(pc[0]+a, pc[1]+b) for a, b in OMB]), INK, False)))
            X, Y, e = A(*pc); R.append((pc[1]+.5, L19.boite(X, Y, L15.TAILLE*e, t)))
            for i in range(N_):
                x, y = L19.lieu(i, t); X, Y, e = A(x, y)
                if y <= AY and e > 0 and -200 < X < 1500: R.append((y, pose19(i, t, X, Y, taille(y)*e, A.q/w(y))))
        R.sort(key=lambda a: a[0]); c += ''.join(b for _, b in R)
        if dev:                                               # la caméra descend de l'autre côté du mur : son haut monte dans l'image, d'un seul bloc
            z = ZF; top = SY+A.bas; m = ''
            if top < 1420:
                ep = 74*(1-A.k); X0 = SX-AX*z
                if ep > .5: m += carre(-900, top-ep, 2900, ep+4, CR)+''.join(tr(f'M{X0+a*z:.1f} {top}L{SX+(X0+a*z-SX)*.94:.1f} {top-ep:.1f}', SAB, 3) for a in joints(725, 1150))+carre(-900, top-ep-3, 2900, 3, OMB_)
                m += g(f'translate({X0:.3f} {top:.3f}) scale({z:.4f})', ''.join(g(f'translate(0 {HM*j})', rang(j, 725, 1150)) for j in range(16)))
            c = '' if A.k >= 1 else c
            if top < 1500: c += bord(top-74*(1-A.k)+2, A.k)
            c += devant(t, A, True) if t < 13.24 else ''
            q += c; return s+nuit(q, n, SOLB)+nuit(m, n), A
        q += c


# ------------------------------------------------------------ lui, en unités du corps ; (0, 0) : le haut du mur, sous lui
JA1, JA2 = (-112, 172), (-152, 160); MF, MR = (-132, -520), (44, -352)
def jambe(A): return (pli((0, 0), A, 158, 156, 1), A, 0)
ASSIS = (346, [jambe(JA1), jambe(JA2)], MR, MF, 1, 2)
PROF = 1330                                                  # il descend plus bas : le mur a quitté l'image quand la mer du plan 9 prend la suite
def cle(t, hx, hy, p1, p2, lean, mv, mr, tete, pitch=0, rot=0):
    """Une pose, en unités du corps, depuis le haut du mur : hanche (vers l'avant, hauteur), chevilles au même repère. Une main ('mur', x) est posée sur le mur."""
    def main(m):
        if m[0] != 'mur': return m
        x, y = -(m[1]-hx), -12-hy-6; a = math.radians(-lean); x, y = x*C(a)-y*S(a)-4, 212+x*S(a)+y*C(a); d = max(1, math.hypot(x, y)/228); return 4+x/d, -552+y/d      # le bras n'est jamais plus long que lui-même
    A = [(-(q[0]-hx), q[1]-hy) for q in (p1, p2)]; return (t, hx*.4, hy*.4, rot, *A[0], *A[1], pitch, lean, *main(mv), *main(mr), tete)
def suite(K, t):
    """D'une pose à l'autre, en position et en vitesse, sans à-coup."""
    T, V = K[:, 0], K[:, 1:]; t = max(T[0], min(T[-1], t)); i = min(len(T)-2, int(np.searchsorted(T, t, 'right'))-1); m = lambda j: 0*V[0] if j in (0, len(T)-1) else (V[j+1]-V[j-1])/(T[j+1]-T[j-1])
    h = T[i+1]-T[i]; u = (t-T[i])/h; return (2*u**3-3*u*u+1)*V[i]+(u**3-2*u*u+u)*h*m(i)+(3*u*u-2*u**3)*V[i+1]+(u**3-u*u)*h*m(i+1)
CUISSE = (-60, -372); P1, P2 = (152, 144), (112, 156)          # la main sur la cuisse ; les pieds, dans le vide
S_ASSEOIR = np.array([                                       # il se penche, descend, pose la main derrière lui, s'assoit, puis passe une jambe après l'autre
    cle(12.96, 24, -346, (40, -34), (10, -34), 0, (-14, -340), (10, -340), 2),
    cle(13.12, -8, -272, (40, -34), (10, -34), -22, (-70, -400), (66, -352), 8),
    cle(13.27, -38, -122, (40, -34), (12, -34), -34, (-110, -430), ('mur', -112), 10),
    cle(13.40, -46, -26, (44, -34), (58, -62), -18, (-96, -400), ('mur', -116), 8),
    cle(13.52, -24, -17, (74, -44), (112, 52), -8, (-76, -382), ('mur', -112), 5),
    cle(13.64, -4, -16, (146, 88), (114, 142), -2, (-62, -374), ('mur', -98), 3),
    cle(13.74, 0, -16, P1, P2, 1, CUISSE, MR, 2)], float)
SE_LEVER = np.array([                                        # les mains au mur, un pied puis l'autre sur le bord, il pousse, se redresse, prend son élan
    cle(16.05, 0, -16, P1, P2, 1, MF, MR, 2),
    cle(16.20, -12, -18, (150, 128), (116, 80), -12, ('mur', 40), ('mur', -84), 6),
    cle(16.33, -30, -30, (146, 90), (64, -38), -26, ('mur', 34), ('mur', -88), 10),
    cle(16.46, -26, -74, (82, -42), (50, -34), -38, (-120, -400), ('mur', -84), 12),
    cle(16.60, 24, -190, (78, -34), (48, -34), -34, (-96, -390), (-30, -360), 10),
    cle(16.76, 52, -334, (78, -34), (48, -34), -7, (-34, -346), (4, -342), 1),
    cle(16.84, 52, -338, (78, -34), (48, -34), -6, (10, -344), (30, -346), 2),
    cle(16.99, 26, -216, (78, -34), (48, -34), -46, (120, -430), (134, -436), 16),
    cle(17.08, 62, -300, (80, -40), (52, -40), -24, (-120, -470), (-96, -466), 4, -.35, 8)], float)
_L = L7._K.copy(); _L = _L[_L[:, 0] > 17.1]; _L[:, 1] += np.interp(_L[:, 0], [17.13, 17.32, 17.5, 17.66, 17.8, 17.94], [56, 40, 24, 12, 4, 0]); _L[-2, 2], _L[-1, 2] = 930, PROF; _L[0, 0] = 17.16
L7._K = np.vstack([SE_LEVER, _L])
def plonge(t, k): z = suite(L7._K, t); return z, lambda X, Y: g(f'translate({X:.2f} {Y:.2f}) scale(1 1)', L7.corps_pose(0, 0, z[2], k*mix(1, .72, rampe(17.95, 18.56, t)), (z[3], z[4]), (z[5], z[6]), z[7], z[8], (z[9], z[10]), (z[11], z[12]), z[13]))
FUME = np.array([(12.62, 0, 0), (12.92, -86, -604), (13.22, -86, -604), (13.44, -150, -500), (13.74, -152, -486), (14.22, -196, -496)], float)      # sur « il fume » : à la bouche en arrivant, puis il s'assoit avec
def main_fume(t, m):
    """La main à la cigarette. m : où elle serait sans ça ; elle quitte le balancement de la marche à 12,62 s."""
    if t <= FUME[0, 0]: return m
    if t < FUME[1, 0]: k = rampe(FUME[0, 0], FUME[1, 0], t); return mix(m[0], FUME[1, 1], k)-40*S(math.pi*k), mix(m[1], FUME[1, 2], k)
    i = min(len(FUME)-2, int(np.searchsorted(FUME[:, 0], t, 'right'))-1); k = rampe(FUME[i, 0], FUME[i+1, 0], t); return mix(FUME[i, 1], FUME[i+1, 1], k), mix(FUME[i, 2], FUME[i+1, 2], k)
_allure = L19.allure
def allure_fume(i, t): c = _allure(i, t); return (*c[:3], main_fume(t, c[3]), *c[4:]) if i < 0 and t > FUME[0, 0] else c
L19.allure = allure_fume
def clope(t, c):
    """La cigarette au bout des doigts, au repère du corps, et son bout allumé."""
    a = math.radians(c[4]); x, y = c[3][0], c[3][1]+340; x, y = x*C(a)-y*S(a)-12, x*S(a)+y*C(a)-340+346-c[0]-6; k = rampe(12.05, 12.40, t)
    return g(f'translate({x:.1f} {y:.1f}) rotate(180) scale({k:.3f})', cigarette(t, 92).replace(JO, JF)) if k > 0 else '', (x-92*k, y)
def filet(t, x, y, h):
    """Sa fumée, à l'échelle où on le voit."""
    r = rampe(12.45, 13.0, t)*h/KS; return fumee(x, y, t, 330*r, CR, 1.5*max(.25*h/KS, r), .95) if r > .012 else ''
def assis(t):
    """Assis : il fume, prend le bol posé derrière lui, boit, le repose."""
    pr = rampe(13.74, 13.90, t)*(1-rampe(15.46, 15.72, t)); so = rampe(13.88, 14.10, t)*(1-rampe(15.16, 15.46, t)); bh = rampe(14.08, 14.34, t)*(1-rampe(14.84, 15.12, t)); an = 30*rampe(14.26, 14.48, t)*(1-rampe(14.76, 14.96, t)); w_ = math.radians(an)
    rx, ry = 50*C(w_)+66*S(w_), 50*S(w_)-66*C(w_); hc = (mix(mix(BOL6[0], -92, so), -36-rx, bh), mix(mix(BOL6[1]-330, -392, so), -630-ry, bh)-60*S(math.pi*so)*(1-bh)*(so < 1)); mr = (mix(MR[0], hc[0]-14*mix(-1, 1, so), pr), mix(MR[1], hc[1]-34, pr))
    ta = rampe(13.98, 14.24, t)*(1-rampe(15.2, 15.5, t)); bo = S(math.pi*_f(13.84, 14.12, t)); a = rampe(ASS[1], 13.96, t); mv = (mix(mix(-60, MF[0], a), -196, ta)+34*bo, mix(mix(-370, MF[1], a), -496, ta)-50*bo); mv = main_fume(t, mv) if t < FUME[-1, 0] else mv
    c = (346, ASSIS[1], mr, mv, 1+1.0*S(1.6*t), 2+2*S(1.2*t)*(1-bh)+6*an/30); bl = g(f'translate({hc[0]:.1f} {hc[1]+330:.1f}) rotate({an:.1f}) scale({-BOL6[2]} {BOL6[2]})', bol(t)); cg = 1
    f = g('translate(0 330)', homme(t=0, allure=c)); q = bl+f if so < .97 else f+bl
    return q+(g(f'translate({mv[0]-12:.1f} {mv[1]+324:.1f}) rotate(180) scale({cg:.3f})', cigarette(t, 92).replace(JO, JF)) if cg > 0 else ''), (mv[0]-12-92, mv[1]+322)
def devant(t, A, om=False):
    """Lui, debout sur le sol ; om : son ombre seule, que le mur peut cacher."""
    x, y = L19.lieu(-1, t); a, b, e = A(x, y); h = taille(y)*e; k = 1-lisse_(ASS[0], 13.26, t)
    return g(f'translate({a:.1f} {b:.1f}) scale({h:.4f})', ombre(silhouette(-1, t, INK, True), -1.3*k, .55*min(1, A.q)*k+.001, INK) if om else silhouette(-1, t)+g('scale(-1 1)', clope(t, L19.allure(-1, t))[0]))
def lui6(t, A):
    """Il arrive devant le muret, s'y assoit ; au 7 il ne bouge pas."""
    X, Y = SX, SY; h = KS; B = lambda: g(f'translate({SX} {SY+A.bas:.2f}) scale({-KS} {KS})', bol6())
    if t < ASS[0]: (cx, cy), (a, b, e) = clope(t, L19.allure(-1, t))[1], A(*L19.lieu(-1, t)); h0 = taille(L19.lieu(-1, t)[1])*e; return B()+devant(t, A)+filet(t, a-h0*cx, b+h0*cy, h0)
    if t < ASS[1]:
        x, y = L19.lieu(-1, t); a, b, e = A(x, y); h0 = taille(y)*e; k = rampe(ASS[0], 13.24, t); h = mix(h0, KS, k); ox, oy = mix(a-24*h0, X, k), mix(b, Y, k); z = suite(S_ASSEOIR, t)
        J = [(pli((0, 0), q, 158, 156, 1), q, 0) for q in ((z[5], z[6]), (z[3], z[4]))]; c = (346, J, (z[11], z[12]), main_fume(t, (z[9], z[10])), z[8], z[13]); v = rampe(ASS[0], ASS[0]+.12, t)
        if v < 1: c0 = L19.allure(-1, t); c = (346, melange(c0[1], J, v), *(melange(p_, q_, v) for p_, q_ in zip(c0[2:], c[2:])))
        hx, hY = ox+h*z[0]/.4, oy+h*z[1]/.4; cl, (cx, cy) = clope(t, c); q = homme(t=0, allure=c)+cl
        return B()+g(f'translate({hx:.2f} {hY:.2f}) scale({-h:.4f} {h:.4f}) translate(0 346)', q)+filet(t, hx-h*cx, hY+h*(cy+346), h)
    q, (cx, cy) = assis(t); hf = 330; s = g(f'translate({X:.2f} {Y:.2f}) scale({-h:.4f} {h:.4f})', q)
    vb = rampe(14.0, 14.15, t)*0
    return s+(fumee(X-h*cx, Y+h*cy, t, hf, CR, 1.5*max(.25, hf/330), .95) if hf > 4 else '')


# ------------------------------------------------------------ 7 : tout pleure, sauf lui
def cadre(t):
    """La caméra recule pendant la nuit : on voit le mur entier et l'eau à son pied."""
    k = rampe(14.70, 16.34, t); z = zoom(1, ZR, k); w = (1/z-1)/(1/ZR-1); return mix(SX, XS, k), mix(SY, YS, k), z
def pluie7(t):
    s = ''; r = random.Random(12); X, Y, _ = cadre(t)
    for i in range(96):
        x, a, v = r.uniform(-10, 1090), r.uniform(12, 24), r.uniform(1150, 1500); t0 = 15.02+1.0*(i/96)**.8; w = t-t0; dvt = i % 3 > 0
        if w < 0: continue
        n = math.floor(max(0, v*w-90)/1500); y = v*w-90-1500*n
        if t0+(1500*n)/v > 16.10: continue
        if X-118 < x < X+190 and y > 60: continue                # il reste au sec, et son bol aussi
        lim = L7.eau_y7(t) if dvt else Y+4
        if y < lim-6: s += goutte(x, y, a, MER)+tr(f'M{x-a*.5:.0f} {y:.0f}q{a*.05:.1f} {a*.5:.1f} {a*.42:.1f} {a*.66:.1f}', CR, a*.16)
        elif y < lim+90: q = (y-lim+6)/96; s += tr(f'M{x-a*(.6+2*q):.0f} {lim-26*q:.0f}l{-a*.5:.0f} {-a*.5:.0f}M{x+a*(.6+2*q):.0f} {lim-26*q:.0f}l{a*.5:.0f} {-a*.5:.0f}', MER, 6*(1-q)+1)
    return s


# ------------------------------------------------------------ 5 → 8
def plan58(t):
    s, A = pays6(t); X, Y, z = cadre(t); ye = L7.eau_y7(t); lui = ''; c = rampe(17.42, 18.56, t); c = .35*c+.65*douce(17.42, 18.56, t); sx, sy = (L7.HX0-XE)*c, (L7.HY0-(YS+PROF))*c
    if t < 16.05: s += lui6(t, A)
    s = s if t < 14.70 else g(f'translate({X:.3f} {Y:.3f}) scale({z:.5f}) translate({-SX} {-SY})', s)
    if t >= 16.05:                                             # il se lève, le soleil aussi ; il plonge
        h = KS*z; zz, corps_ = plonge(t, h); r_ = h/.40; hx, hy = X+zz[0]*r_, Y+zz[1]*r_; s += g(f'translate({X:.2f} {Y:.2f}) scale({-h:.4f} {h:.4f})', bol6())+(corps_(hx, hy) if hy < ye+400 else '')
        if t < 16.5:                                            # il jette sa cigarette, la fumée s'en va
            k = 1-_f(16.05, 16.45, t); cx, cy = X-h*(MF[0]-12), Y+h*(MF[1]+324); s += fumee(cx+92*h, cy-200*(1-k), t, 330*z*k, CR, 1.5*z*k, .9*k)+(g(f'translate({cx+90*(1-k):.0f} {cy+1100*(1-k)**2:.0f}) rotate({500*(1-k):.0f}) scale({h:.3f})', cigarette(t, 92).replace(JO, JF)) if k > 0 else '')
    if 14.9 < t < 16.9: s += pluie7(t)
    if ye < 1420:
        pl = t-L7.ENTREE
        if pl > 0:
            pe = pl-.055                                        # l'eau saute quand ses mains la touchent, pas avant
            for sg in (-1, 1):                                  # deux éventails de petits traits, comme la pluie, de chaque côté de lui
                for i in range(6):
                    if pe <= 0: break
                    an = math.radians((16, 30, 43, 55, 66, 76)[i]); w = (620, 700, 660, 760, 690, 640)[i]; vx, v0 = sg*w*C(an), -w*S(an)*1.25; a, b, vy = XE+sg*(34-3*i)+vx*pe, ye+v0*pe+1900*pe*pe, v0+3800*pe
                    n = math.hypot(vx, vy); l = (30, 42, 28, 48, 34, 26)[i]*min(1, pe/.08+.2); s += tr(f'M{a:.1f} {b:.1f}L{a-vx/n*l:.1f} {min(ye, b-vy/n*l):.1f}', BL if i % 2 else '#5b96dd', 6.5 if i % 2 else 5) if b < ye-4 else ''
        s += p(L7.onde2(t, ye)+'V4200H-900Z', BL)+tr(L7.onde2(t, ye), CR, 12)
        if pl > 0: s += el(XE, ye+4, 40+330*pl, 9+40*pl, 'none', CR, max(1, 11-9*pl))
        s += ''.join(tr(f'M{x+14*S(1.5*t+x):.0f} {ye+dy:.0f}q30 -16 60 0t60 0', MER, 8) for x, dy in ((160, 80), (520, 130), (300, 150), (760, 100)))
        if t > 17.6:                                            # sous l'eau : la mer du plan 9, déjà en place
            ox, oy = -(L7.HX0-XE), -(L7.HY0-(YS+PROF)); s += clip(f'M-900 {ye+185:.0f}H2400V4200H-900Z', g(f'translate({ox:.1f} {oy:.1f})', L1.mer(t).replace(fond(BL), '')))+clip(f'M-900 {ye+12:.0f}H2400V4200H-900Z', g(f'translate({ox:.1f} {oy:.1f})', ''.join(ruban(sillage(1, t, sg), 16, 7, CR) for sg in (-1, 1))+nageur(1, t)))
            zz, corps_ = plonge(t, .40); a, b = XS+zz[0], YS+zz[1]; tet = b+120
            kk = rampe(17.98, 18.50, t)                       # sa traînée prend la forme de celle du plan 9
            if tet > ye+40:
                for sg in (-1, 1): s += ruban([(lambda Y_: (a+sg*mix(9+46*w**.8, 16+66*(max(0, min(b-60, tet)-Y_)/1050+.03), kk)+mix(5*S(9*w-7*t), 0, kk), Y_))(mix(min(b-mix(60, 32, kk), tet), ye+6, w)) for w in np.linspace(0, 1, 24)], 15, 7, CR) if b-60 > ye else ''
            s += clip(f'M-900 {ye:.0f}H2400V4200H-900Z', corps_(a, b))+(''.join(el(a+30*S(5*i+3*t), b-90-46*i-120*((t*1.7+i*.37) % 1), 11-1.2*i, 11-1.2*i, CR) for i in range(6)) if b > ye+60 else '')
    return g(f'translate({sx:.1f} {sy:.1f})', s) if sx or sy else s


def episode(t):
    if T0 <= t < 18.56: L19.forme(0 if t < 16 else 1); return fond(BL if t > 17 else JA)+plan58(t)+(L7.bulles(t) if t > 18.36 else '')
    return L20.episode(t)
dessin = episode


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, *A) if len(A) == 2 else rendre(episode, OUT, 0, 0, instants=A)
