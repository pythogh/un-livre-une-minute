"""Livre 05, pilotes : 1 et 2 (la façade, la vitrine), 15 (le journal plié), 31 (le cri). Temps absolu de la voix.
PYTHONPATH=outils python3 livres/05-ionesco-rhinoceros/affiche/pilotes.py [facade|journal|cri] [instants…]"""
import sys
from commun import *
from affiche import _f

# ------------------------------------------------------------ 1 : la façade, fenêtre par fenêtre
COL, ETA = (165, 415, 665, 915), (60, 420, 780, 1140)                # axe et appui des fenêtres
LF, HF = 172, 256
FOYER = (1, 2)                                                       # la fenêtre du début, et de la fin (plan 32)
GENS = {}
_r = random.Random(12)
for j in range(4):
    for i in range(4): GENS[i, j] = dict(b=_r.choice((HOMME, FEMME)), sens=_r.choice((1, 1, -1)), acc=_r.choice(('melon', '', 'chignon', 'pipe', '')), ph=_r.uniform(0, 6), dx=_r.uniform(-8, 8), k=_r.uniform(.84, .96))
GENS[1, 2] = dict(b=HOMME, sens=1, acc='epi', ph=0, dx=-6, k=.92)
GENS[2, 2].update(b=FEMME, sens=-1, acc='chignon'); GENS[0, 2].update(b=HOMME, sens=1, acc='melon'); GENS[3, 1].update(b=HOMME, acc='melon', sens=-1)
GENS[2, 1].update(b=HOMME, acc='pipe', sens=1); GENS[1, 1].update(b=FEMME, acc='chignon', sens=1); GENS[1, 3].update(b=FEMME, sens=-1, acc=''); GENS[2, 3].update(b=HOMME, acc='melon', sens=1)


def depart(i, j):
    if (i, j) == FOYER: return .12
    d = math.hypot((i-FOYER[0])*.8, j-FOYER[1]); return 1.12+.36*d+.1*((i*7+j*3) % 4)


def accessoire(a, k):
    x, y = mix(0, -8, k), mix(-172, -134, k); s = ''
    if a == 'melon': s = g(f'translate({x+2:.1f} {y+12:.1f}) rotate({mix(0, 14, k):.1f})', p('M-54 4Q0 -10 56 4Q50 14 0 10Q-46 14 -54 4Z', NO)+p('M-37 4C-40 -48 40 -48 38 4Z', NO))
    if a == 'chignon': s = el(mix(-34, -70, k), mix(-166, -146, k), 19, 17, NO)
    if a == 'epi': s = g(f'translate({x:.1f} {y+4+16*k:.1f}) scale({1-.75*k:.2f})', p('M-37 46C-52 26 -50 6 -38 0C-40 -12 -26 -20 -14 -15C-6 -26 10 -26 16 -17C28 -20 38 -10 35 0C42 8 40 18 34 24C22 12 0 8 -18 16C-26 22 -30 34 -30 46Z', NO))
    if a == 'pipe': s = tr(f'M{mix(36, 90, k):.0f} {mix(-99, -58, k):.0f}l24 10v-8', NO, 6)+p(f'M{mix(52, 106, k):.0f} {mix(-108, -67, k):.0f}h18v18h-14Z', NO)
    return s


def fenetre(t, i, j, forme=None, monte=0):
    """Origine : milieu de l'appui."""
    q = GENS[i, j]; d = depart(i, j) if forme is None else forme; k = rampe(d, d+(.85 if (i, j) == FOYER else .6), t); ja = sort(d+.12, d+.75, t)
    v = carre(-LF/2, -HF, LF, HF)
    def piece(m, f, fr):                                             # le même intérieur, en rouge puis en jaune
        s = p(v, m)+''.join(p(f'M{x} {y}q6 -9 0 -18q-6 9 0 18Z', f) for a, x in enumerate(range(-76, 90, 19)) for y in range(-228+(a % 2)*16, 0, 32))
        s += p(f'M-86 0V-90L86 -{HF}V-{HF+10}H-86Z', f, op=.0)
        s += tr('M34 -256V-214', NO, 3)+p('M14 -196Q18 -216 34 -216Q50 -216 54 -196Z', NO)+el(34, -194, 9, 6, CR)
        o = 5*S(1.5*t+q['ph'])
        s += p(f'M-86 -256H-46C{-44+o:.0f} -170 {-60+o:.0f} -110 -72 0H-86Z', fr)+tr(f'M-70 -256C{-66+o*.6:.0f} -150 {-76+o*.4:.0f} -80 -80 0', f, 4)+p(f'M86 -256H60C{62-o:.0f} -170 {70-o:.0f} -110 76 0H86Z', fr)
        return s
    s = piece(RO, RM, RF)
    if ja > 0: s += clip(rond(20*q['sens'], -90, 235*ja), piece(JA, JO, JF))
    b = 3*S(1.9*t+q['ph']); pen = 2.2*S(1.1*t+q['ph'])+5*S(PI*k)-3*k
    s += g(f'translate({q["dx"]+b:.1f} {4+monte:.1f}) scale({q["sens"]*q["k"]*mix(1, .82, k):.3f} {q["k"]*mix(1, .95, k):.3f}) rotate({pen:.2f})', accessoire(q['acc'], k)+buste(k, q['b'], NO, JA, 1.5*S(2.4*t+q['ph']))+(g(f'translate(0 {190*rampe(0, .5, k):.1f})', echarpe(t)) if (i, j) == FOYER else ''))
    s = clip(v, s)
    # croisée haute, garde-corps, encadrement
    s += tr(f'M{-LF/2} -200H{LF/2}M0 -200V-{HF}', NO, 6)
    s += tr(f'M{-LF/2} -44H{LF/2}M{-LF/2} -8H{LF/2}', NO, 5)+''.join(tr(f'M{x} -44v36', NO, 3.4)+el(x, -26, 5, 5, NO) for x in range(-74, 80, 21))
    s += tr(v, OM, 9)+p(f'M{-LF/2-16} 0H{LF/2+16}V18H{-LF/2-16}Z', CR)+p(f'M{-LF/2-10} 18H{LF/2+10}V28H{-LF/2-10}Z', NO)+p(f'M{-LF/2-18} {-HF-22}H{LF/2+18}V{-HF-6}H{-LF/2-18}Z', CR)
    for sg in (-1, 1):                                               # volets
        x = sg*(LF/2+24)-17; s += p(carre(x, -HF, 34, HF), RF)+p(carre(x if sg < 0 else x, -HF, 34, HF), 'none')+''.join(tr(f'M{x+7} {y}h20', NO, 4) for y in range(-HF+18, -8, 15))
    return s


def mur():
    r = random.Random(4); s = p('M-400 -700H1480V1330H-400Z', RN)+p('M-400 -700H1480V-120L-400 900Z', '#4f1a11')
    for y in range(-300, 1300, 30):                                  # quelques briques, pas toutes
        for x in range(-300, 1400, 62):
            if r.random() < .13: s += p(f'M{x+(y//30 % 2)*31} {y}h54v22h-54Z', '#5e2217' if y < 900-(x+400)*.54-0 else '#4f1a11')
    for y in (120, 480, 840, 1200): s += p(f'M-400 {y}H1480v12H-400Z', RF)+p(f'M-400 {y+12}H1480v7H-400Z', NO)
    return s


# ------------------------------------------------------------ 2 : la vitrine, au rez-de-chaussée de la même façade
VX, VY, VL, VH = 110, 1420, 860, 740                                 # vitre
def dos(t, genre, ph, c=NO, chapeau=0, lum=0):
    """Buste de dos, 230 de haut, origine en bas. chapeau : hauteur à laquelle il est soulevé."""
    b = 2.2*S(2*t+ph)
    s = p(f'M-108 40C-112 -52 -92 -84 -30 {-96-b:.1f}L-24 -122H24L30 {-96-b:.1f}C92 -84 112 -52 108 40Z', c)
    h = p('M-40 -150C-42 -196 -26 -212 0 -212C26 -212 42 -196 40 -150C38 -124 22 -108 0 -108C-22 -108 -38 -124 -40 -150Z', c)+el(-41, -152, 7, 13, c)+el(41, -152, 7, 13, c)
    if genre == 'femme': h += el(0, -204, 25, 22, c)+p('M-42 -150C-46 -200 46 -200 42 -150C40 -118 30 -104 0 -104C-30 -104 -40 -118 -42 -150Z', c)
    if genre == 'plume': h += p('M-66 -178Q0 -198 66 -178Q40 -166 0 -168Q-40 -166 -66 -178Z', c)+p('M-34 -180C-34 -222 34 -222 34 -180Z', c)+p('M-35 -190Q0 -204 35 -190L36 -179Q0 -192 -36 -179Z', CR)
    s += g(f'rotate({3*S(1.4*t+ph):.2f} 0 -100) translate(0 {-b:.1f})', h)
    if genre in ('melon', 'canotier'):
        y = -186-chapeau; a = -.10*chapeau
        cp = p('M-60 4Q0 -12 60 4Q50 14 0 12Q-50 14 -60 4Z', c)+p('M-41 4C-44 -54 44 -54 41 4Z', c)+p('M-42 -6Q0 -16 42 -6L42 3Q0 -7 -42 3Z', RO) if genre == 'melon' else p('M-70 6Q0 -8 70 6Q50 16 0 14Q-50 16 -70 6Z', c)+p('M-42 -36H42L44 6H-44Z', c)+p('M-43 -14H43L44 -2H-44Z', RO)
        s += g(f'translate(0 {y-b:.1f}) rotate({a:.1f})', cp)
        if chapeau > 0:
            m = (62, y-b+2); e = (92, -72); L1 = 104; d = math.hypot(m[0]-e[0], m[1]-e[1]); L = max(d/2+4, 78); cx, cy = (m[0]+e[0])/2, (m[1]+e[1])/2; hh = math.sqrt(max(0, L*L-d*d/4)); nx, ny = -(e[1]-m[1])/d, (e[0]-m[0])/d
            co = (cx+abs(nx)*hh, cy+ny*hh*(1 if nx > 0 else -1)); s += tr(f'M{e[0]} {e[1]}L{co[0]:.1f} {co[1]:.1f}L{m[0]} {m[1]:.1f}', c, 34)+el(m[0], m[1], 17, 15, c)
    return s


FOULE = [  # x, taille, genre, phase, chapeau levé à
    (120, 1.18, 'plume', .4, 0), (300, 1.0, 'femme', 2, 0), (478, 1.12, 'melon', 3.1, 0), (672, .98, 'femme', 4.4, 0), (835, 1.16, 'canotier', 1.2, 0), (1010, 1.06, 'plume', 5.2, 0)]


# --- la corne exposée : un seul dessin, de la vitrine (k = 0) à l'aiguille de l'horloge (k = 1) ; stries et ombres restent accrochées à elle
NU = 60
@lru_cache(None)
def corne_repere():
    """Les deux bords de la corne exposée, de la base à la pointe, et tous ses détails notés (hauteur u, travers f) sur elle-même."""
    G = egal_ouvert(trace('M-132 214C-40 160 40 10 -126 -206', 80)[1], NU+1); Dr = egal_ouvert(trace('M134 214C186 0 60 -190 -126 -206', 80)[1], NU+1)
    v = np.linspace(0, 1, 3001); it = lambda B: np.stack([np.interp(v, np.linspace(0, 1, NU+1), B[:, i]) for i in (0, 1)], -1); A, L = it(G), it(Dr)-it(G)
    def un(q):
        W = np.array(q)-A; c = L[:, 0]*W[:, 1]-L[:, 1]*W[:, 0]; f = (W*L).sum(-1)/np.maximum((L*L).sum(-1), 1e-6); best = None
        for i in np.nonzero(c[:-1]*c[1:] <= 0)[0]:
            w = c[i]/(c[i]-c[i+1]) if c[i] != c[i+1] else 0; k = (float(v[i]+w*(v[i+1]-v[i])), float(f[i]+w*(f[i+1]-f[i])))
            if -.06 < k[1] < 1.06 and (best is None or k[0] < best[0]): best = k
        return best or (0., float(f[0]))
    def note(P): return [un(q) for q in P]
    from shapely.geometry import Polygon
    corps = Polygon([tuple(q) for q in G]+[tuple(q) for q in Dr[::-1]]).buffer(0)
    def dedans(P):
        I = Polygon(P).buffer(0).intersection(corps); I = [I] if I.geom_type == 'Polygon' else [q for q in getattr(I, 'geoms', []) if q.geom_type == 'Polygon']; return [note([tuple(q) for q in egal([tuple(q) for q in i.exterior.coords[:-1]], 90)]) for i in I if i.area > 20]
    stries = [q for y, h in ((150, 13), (112, 11), (78, 9), (48, 7)) for q in dedans(points(f'M-150 {y}Q0 {y+42} 150 {y-10}L150 {y-10+h}Q0 {y+44+h} -150 {y+h}Z', 24))]
    lim = lambda d_: note([q for q in points(d_, 60) if corps.buffer(1).contains(__import__('shapely').geometry.Point(q))])
    return G, Dr, lim('M-130 -210C50 -110 82 60 52 240'), lim('M-130 -210C90 -130 136 60 98 240'), stries


def egal_ouvert(P, n):
    d = np.concatenate([[0], np.cumsum([math.hypot(b[0]-a[0], b[1]-a[1]) for a, b in zip(P, P[1:])])]); t = np.linspace(0, d[-1], n)
    return np.stack([np.interp(t, d, [q[0] for q in P]), np.interp(t, d, [q[1] for q in P])], 1)


def corne_bords(k):
    """Les bords à l'instant k, dans le repère de la vitrine : elle se redresse et s'affine ; la flèche ne se forme qu'à la fin."""
    G, Dr = corne_repere()[:2]; u = np.linspace(0, 1, NU+1); fl = rampe(.72, 1, k); la = np.array([mix(40-34*v*v, 40-14*v if v < .74 else 82*(1-v)/.26, fl) for v in u]); ya = mix(160, -840, u); m = rampe(0, 1, k)
    A, B = G+(np.stack([-la, ya], 1)*.288-G)*m, Dr+(np.stack([la, ya], 1)*.288-Dr)*m
    bas = [((1-w)*B[0][0]+w*A[0][0], (1-w)*B[0][1]+w*A[0][1]+72*w*(1-w)*(1-m)) for w in np.linspace(.08, .92, 12)]
    return A, B, poly([tuple(q) for q in A]+[tuple(q) for q in B[::-1]]+bas)


def corne_vivante(k, noir=0):
    """noir : elle vire au noir de l'aiguille, stries et ombres comprises, toutes ensemble."""
    A, B, d = corne_bords(k); _, _, l1, l2, stries = corne_repere(); x = np.linspace(0, 1, NU+1); co = lambda c: teinte(c, NO, noir)
    def pt(u, f): return tuple((1-f)*np.interp(u, x, A[:, i])+f*np.interp(u, x, B[:, i]) for i in (0, 1))
    bord = [tuple(q) for q in B]; T = lambda l: [pt(*q) for q in l]; s = p(d, co(JA)); fond_ = lambda l, c: p(poly(T(l)+[(T(l)[-1][0], T(l)[-1][1]+40), (bord[0][0]+60, bord[0][1]+40)]+[(X+60, Y) for X, Y in bord]), co(c))
    return s+clip(d, fond_(l1, JO)+fond_(l2, JF)+''.join(p(poly(T(q)), co(JF)) for q in stries))


def presentoir(t):
    """La corne exposée ; repère : centre du rond de lumière. Rond de rayon 250."""
    e = rampe(4.7, 5.3, t); R = 262+5*S(2*t)+26*e
    soc = p('M-176 420L-146 236H146L176 420Z', RO)+p('M52 236H146L176 420H86Z', RM)+tr('M-96 250L-112 420M-20 250L-22 420', RM, 9)
    s = el(0, 0, R+52, R+52, RF)+el(0, 0, R, R, CR)+g(f'translate(0 {420*rampe(5.3, 5.6, t)**2:.1f})', soc+p('M-170 212H170V240H-170Z', CR)+p('M60 212H170V240H60Z', OM))
    fin = rampe(5.3, 5.6, t); a = 2.2*S(1.3*t)*(1-fin); d = corne_bords(0)[2]
    c = corne_vivante(0)+clip(d, g(f'translate({mix(-330, 330, (t*.62) % 1):.0f} 0)', p('M-26 240L-90 -240H-54L18 240Z', '#f6f2a0', op=1-rampe(5.0, 5.25, t))))
    if fin < 1: c += g(f'translate(0 {420*fin**2:.1f})', p('M-160 214C-150 176 -70 184 0 190C70 184 150 176 160 214Q0 262 -160 214Z', RF)+p('M30 188C80 184 150 176 160 214Q112 232 60 236Z', RN)+el(-158, 204, 10, 10, JA)+el(158, 204, 10, 10, JA))
    return s+g(f'rotate({a:.2f} 0 190)', c)


def boutique(t):
    x, y, l, h = VX, VY, VL, VH
    s = p('M-400 1300H1480V2300H-400Z', RF)+p('M-400 1216H1480V1300H-400Z', NO)+p('M-400 1300H1480v26H-400Z', CR)+p('M-400 1326H1480v14H-400Z', NO)
    s += ''.join(p(f'M{a} 1300v-34q12 -14 24 0v34Z', OM) for a in range(-380, 1480, 58))
    for a in (-170, 992): s += p(carre(a, 1380, 88, 800), RM)+p(carre(a+18, 1410, 52, 330), RF)+p(carre(a+18, 1770, 52, 380), RF)
    v = carre(x, y, l, h); r = random.Random(3)
    inte = p(v, RN)
    inte += p(f'M{x+l/2-70} {y}H{x+l/2+70}L{x+l/2+400} {y+h}H{x+l/2-400}Z', '#54190f')
    inte += g(f'translate(540 {y+330})', presentoir(t))
    for sg in (-1, 1):                                               # rideaux de théâtre retenus
        o = 6*S(1.4*t+sg)
        inte += g(f'translate(540 {y}) scale({sg} 1)', p(f'M430 0H196C{210+o:.0f} 190 {300+o:.0f} 330 392 400L380 430C{372+o:.0f} 560 {360+o:.0f} 640 352 740H430Z', RO)
                  + ''.join(p(f'M{a} 0C{a+14+o:.0f} 180 {a*.5+190+o:.0f} 320 {396+n*8} 402L{392+n*8} 402C{a*.5+160+o:.0f} 320 {a-18+o:.0f} 180 {a-22} 0Z', RM) for n, a in enumerate((262, 324, 388)))
                  + p('M376 392Q400 420 430 404V446Q396 452 372 428Z', JA)+tr(f'M396 440C{386+o:.0f} 560 {380+o:.0f} 650 376 740', RM, 13))
    s += clip(v, inte)
    s += tr(v, NO, 26)+tr(v, OM, 9)
    s += clip(v, g(f'translate({40*S(.5*t):.0f} 0)', p(f'M{x+40} {y+h}L{x+300} {y}h60L{x+100} {y+h}Z', CR, op=.10)+p(f'M{x+130} {y+h}L{x+390} {y}h22L{x+152} {y+h}Z', CR, op=.10)))
    return s


def col(q):
    """Un peu de matière dans la masse noire : écharpe, col de fourrure, manteau rayé."""
    b = 'M-34 -92Q0 -76 34 -92L40 -74Q0 -54 -40 -74Z'
    return (p(b, RO), p('M-52 -86Q0 -60 52 -86L60 -62Q0 -34 -60 -62Z', '#4a2a1c'), p(b, CR), p('M-52 -86Q0 -60 52 -86L60 -62Q0 -34 -60 -62Z', RF), p(b, OM), p(b, RO))[q]+tr('M0 -40V60', '#3a2a20', 4)


def foule(t):
    """Deux rangs, toujours dans le même ordre : ceux du fond, puis ceux de devant. Ni bras ni main : ils se penchent tous vers la corne et se haussent.
    Quand la caméra entre dans la lumière, ils restent devant elle et sortent par le bas."""
    e = rampe(4.5, 5.35, t); s = ''; arr = sort(2.6, 3.7, t); so = _f(5.42, 5.86, t)**2*430
    for q, (x, k, gn, ph, _) in sorted(enumerate(FOULE), key=lambda f: f[1][1]):
        cote = -1 if x < 540 else 1; X = x+cote*150*(1-arr)*(1+.3*(q % 3))+(540-x)*.10*e; hop = rampe(4.6+.07*(q*5 % 6), 5.0+.07*(q*5 % 6), t); Y = 2300-34*e-20*hop-7*abs(S(4.2*t+ph))*hop+3*S(2.7*t+ph)+so
        s += g(f'translate({X:.1f} {Y:.1f}) rotate({(540-x)*.026*e+1.4*S(2.3*t+ph)*e:.2f} 0 40) scale({k*1.22:.3f})', p(carre(-108, 30, 216, 260), NO)+dos(t, gn, ph, NO, 0)+col(q))
    return s


def dessin_facade(t, sans_foule=False, seule=False):
    a = douce(.78, 2.25, t); d = douce(2.72, 4.05, t)
    fx, fy = COL[FOYER[0]], ETA[FOYER[1]]-HF/2+6
    z0 = zoom(4.55, 1, a)*(1+.035*t*(1-a)); z = z0*zoom(1, 1.05, d)*(1+.018*max(0, t-3.4))
    x, y = mix(fx, 540, a if a < 1 else 1), mix(mix(fy, 668, a)-6*max(0, t-2.2)*(1-d), 1812, d)
    if 0 < a < 1:                                                    # la fenêtre recule sans bondir : l'écart suit l'échelle
        w = (1/z0-1/4.55)/(1-1/4.55); w = max(0, min(1, w)); x, y = mix(fx, 540, w), mix(fy, 668, w)-6*max(0, t-2.2)
    s = mur()
    for (i, j) in GENS:
        X, Y = COL[i], ETA[j]
        if abs(X-x)*z < 540+150*z and abs(Y-HF/2-y)*z < 680+190*z: s += g(f'translate({X} {Y})', fenetre(t, i, j))
    if seule: return g(f'translate(540 680) scale({z:.4f}) translate({-x:.2f} {-y:.2f})', foule(t))
    if y+680/z > 1190: s += boutique(t)+('' if sans_foule else foule(t))
    return fond(NO)+g(f'translate(540 680) scale({z:.4f}) translate({-x:.2f} {-y:.2f})', s)


# ------------------------------------------------------------ 15 : le journal se plie en rhinocéros
def charniere(a, b, q):
    """Pli autour de la droite a → b : q = 1 à plat, -1 rabattu de l'autre côté. Matrice 3 × 3."""
    d = math.hypot(b[0]-a[0], b[1]-a[1]); nx, ny = -(b[1]-a[1])/d, (b[0]-a[0])/d; m = 1-q; c = nx*a[0]+ny*a[1]
    return np.array([[1-m*nx*nx, -m*nx*ny, m*nx*c], [-m*nx*ny, 1-m*ny*ny, m*ny*c], [0, 0, 1]])


def mat(M): return f'matrix({M[0,0]:.4f} {M[1,0]:.4f} {M[0,1]:.4f} {M[1,1]:.4f} {M[0,2]:.2f} {M[1,2]:.2f})'


def une():
    """La une du journal : 760 × 1000, centrée."""
    s = p(carre(-380, -500, 760, 1000), CR)
    T = lambda x, y, h, m, w='': f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Liberation Serif, Georgia, serif" font-weight="bold" font-size="{h}" fill="{NO}" {w}>{m}</text>'
    s += T(0, -424, 74, 'LE JOURNAL')+tr('M-350 -398H350M-350 -386H350', NO, 5)+T(0, -288, 90, 'UN RHINOCÉROS !', 'textLength="690" lengthAdjust="spacingAndGlyphs"')
    s += p(carre(-350, -252, 700, 400), RO)+clip(carre(-350, -252, 700, 400), p('M-350 148V60Q0 30 350 70V148Z', RN)+g('translate(-34 112) scale(.62)', rhino(JA)+p('M399 -329Q418 -343 437 -324Q418 -309 399 -329Z', NO)))
    r = random.Random(2)
    for c in range(4):
        for l in range(14): s += p(carre(-350+c*180, 178+l*22, 160 if r.random() < .8 else 90, 9), '#8d8069' if l else NO)
    return s


def verso(l, h, g0=9):
    """Dos imprimé, tout en colonnes grises."""
    s = p(carre(-l/2, -h/2, l, h), CR); r = random.Random(int(l+h))
    for c in range(int(l//100)):
        for k in range(int((h-40)//24)):
            if r.random() < .9: s += p(carre(-l/2+22+c*98, -h/2+24+k*24, 78 if r.random() < .8 else 44, g0), '#a89a7e')
    return s


# facettes de l'origami, repère du paquet plié : corps de 400 × 320, centré
CORPS = [(-200, -76), (-130, -130), (116, -130), (200, -92), (200, 66), (150, 130), (-150, 130), (-200, 84)]
FAC = [  # nom, points, charnière, parent, début, teinte, inclinaison du texte ; derrière d'abord
    ('patteAR2', [(-84, 130), (-6, 130), (-22, 226), (-74, 226)], (0, 1), None, .92, 2, 90),
    ('patteAV2', [(70, 130), (150, 130), (134, 226), (84, 226)], (0, 1), None, 1.0, 2, 90),
    ('croupe', [(-200, -76), (-200, 84), (-262, 74), (-292, 0), (-262, -62)], (0, 1), None, .96, 1, 80),
    ('queue', [(-262, -62), (-292, 0), (-322, 66)], (0, 1), 'croupe', 1.2, 2, 30),
    ('cou', [(200, -92), (200, 66), (292, 62), (296, -76)], (0, 1), None, .96, 1, 60),
    ('machoire', [(292, 62), (452, 66), (380, 100), (318, 92)], (0, 1), 'cou', 1.2, 2, 6),
    ('tete', [(296, -76), (292, 62), (452, 66), (486, 40), (470, -2), (400, -30)], (0, 1), 'cou', 1.12, 0, 12),
    ('oreille', [(292, -78), (334, -60), (330, -150), (306, -138)], (0, 1), 'cou', 1.34, 1, 70),
    ('petite', [(362, -45), (404, -28), (402, -104)], (0, 1), 'tete', 1.44, 'j', 0),
    ('corne', [(420, -24), (474, 4), (500, -92), (494, -176), (450, -110)], (0, 1), 'tete', 1.54, 'J', 0),
    ('patteAR', [(-150, 130), (-48, 130), (-62, 248), (-142, 248)], (0, 1), None, .84, 1, 90),
    ('patteAV', [(20, 130), (118, 130), (108, 248), (30, 248)], (0, 1), None, .9, 1, 90)]
OMBRE = {0: 0, 1: .22, 2: .46}


def facette(nom, pts, te, inc, q, n):
    """Une face de papier : imprimée, assombrie selon son inclinaison."""
    c = CR if te not in ('J', 'j') else (JA if te == 'J' else JO); d = poly(pts); cx = sum(a[0] for a in pts)/len(pts); cy = sum(a[1] for a in pts)/len(pts); s = p(d, c)
    if te not in ('J', 'j'):
        r = random.Random(n); s += clip(d, g(f'translate({cx:.0f} {cy:.0f}) rotate({inc})', ''.join(p(carre(-190+k*96, -190+l*21, 78 if r.random() < .8 else 40, 8), '#a89a7e') for k in range(4) for l in range(18))))
    elif te == 'J': s += clip(d, p('M446 -10L494 -180L520 -90L480 30Z', JF))
    o = OMBRE.get(te, 0)+.42*(1-abs(q))
    if o > .01: s += p(d, NO, op=min(.75, o))
    return s


def origami(u):
    """u : secondes depuis le début du pliage. Le paquet déplie ses pattes, son cou, sa tête, puis sa corne."""
    M = {}; s = ''; av = ''
    for n, (nom, pts, (a, b), par, d, te, inc) in enumerate(FAC):
        q = -C(PI*sort(d, d+.34, u)); K = charniere(pts[a], pts[b], q); M[nom] = (M[par] if par else np.eye(3)) @ K
        if u < d+.01: continue
        f = g(mat(M[nom]), facette(nom, pts, te, inc, q, n)+(p('M356 -14L394 -4L366 8Z', NO) if nom == 'tete' and q > 0 else ''))
        if nom.startswith('patteA') and nom[-1] in 'RV': av += f
        else: s += f
    co = p(poly(CORPS), CR); r = random.Random(8); co += clip(poly(CORPS), g('rotate(-8)', ''.join(p(carre(-230+k*98, -190+l*22, 78 if r.random() < .8 else 40, 8), '#a89a7e') for k in range(5) for l in range(18)))
        + p('M-200 -76L-20 10L150 130H-150L-200 84Z', NO, op=.34*rampe(.8, 1.3, u))+p('M116 -130L-20 10L200 66V-92Z', NO, op=.13*rampe(.8, 1.3, u))+tr('M-130 -130L-20 10L200 66M-20 10L-150 130', NO, 3, .5*rampe(.8, 1.3, u)))
    return s+av+co


T15 = 32.5
def pliage(u):
    """La feuille : trois plis, puis quatre coins. Rend le SVG centré sur le paquet."""
    f1, f2, f3, f4 = (rampe(a, b, u) for a, b in ((.04, .34), (.27, .56), (.5, .74), (.68, .86)))
    def bat(q): return -.42*(1-abs(q))
    if u < .3:                                                        # la moitié droite se rabat sur la gauche
        q = C(PI*f1); s = clip(carre(-380, -500, 380, 1000), une()); m = une() if q > 0 else g('scale(-1 1)', verso(760, 1000))
        s += g(mat(charniere((0, -500), (0, 500), q)), clip(carre(0, -500, 380, 1000), m)+p(carre(0, -500, 380, 1000), NO, op=.45*(1-abs(q)))); return g(f'translate({190*f1:.1f} 0)', s)
    if u < .53:                                                       # le haut se rabat sur le bas : 380 × 500
        q = C(PI*f2); s = g('translate(-190 0)', clip(carre(-190, 0, 380, 500), verso(380, 1000))+'')
        s += g(mat(charniere((-380, 0), (0, 0), q)), g('translate(-190 0)', clip(carre(-190, -500, 380, 500), verso(380, 1000))+p(carre(-190, -500, 380, 500), NO, op=.45*(1-abs(q)))))
        return g(f'translate(190 {-250*f2:.1f})', s)
    if u < .72:                                                       # le bas remonte : 380 × 330
        q = C(PI*f3); s = clip(carre(-190, -250, 380, 250), g('scale(1 -1)', verso(380, 500)))
        s += g(mat(charniere((-190, 0), (190, 0), q)), clip(carre(-190, 0, 380, 250), verso(380, 500))+p(carre(-190, 0, 380, 250), NO, op=.12+.4*(1-abs(q))))
        return g(f'translate(0 {125*f3:.1f})', s)
    s = origami(u); q = C(PI*f4)                                      # les coins se rabattent
    if f4 < 1:
        for tri_ in ([(-200, -76), (-130, -130), (-200, -130)], [(116, -130), (200, -92), (200, -130)], [(200, 66), (150, 130), (200, 130)], [(-150, 130), (-200, 84), (-200, 130)]):
            s += g(mat(charniere(tri_[0], tri_[1], q)), p(poly(tri_), CR if q > 0 else OM)+p(poly(tri_), NO, op=.4*(1-abs(q))))
    return s


def dessin_journal(t):
    u = t-T15; pose = 1.72; Z = zoom(1, 1.06, rampe(.1, 2.3, u)); s = fond(RO)
    s += p('M-10 -10H1110V330L-10 760Z', RM)
    for x in range(40, 1100, 118): s += p(f'M{x} -10h6V1000h-6Z', RM)
    s += p('M-10 700H1100V716H-10Z', RF)+p('M-10 716H1100V1100H-10Z', RM)+''.join(p(carre(x, 742, 190, 260), RF) for x in range(-40, 1100, 224))
    # l'ombre au mur : un vrai rhinocéros, qui grandit quand le jouet se pose
    k = rampe(1.28, 2.2, u); a = 11*S(2.3*max(0, u-1.9))*rampe(1.9, 2.3, u)
    if u > 1.3: s += g(f'translate({mix(450, 318, k):.0f} {mix(1012, 1018, k):.0f}) scale({mix(.5, 1.2, k):.3f})', rhino(NO, NO, 3+a, 0))
    # le bureau
    s += p('M-10 1010H1100V1400H-10Z', NO)+p('M-10 1010H1100V1034H-10Z', JF)+p('M620 1010H1100V1034H760Z', JO)
    s += ''.join(p(carre(x, 1086, 300, 170), 'none', '#4a3a2c', 6)+p(carre(x+112, 1156, 76, 16), JF) for x in (40, 390, 740))
    s += p(carre(-20, 958, 190, 52), RF)+p(carre(-20, 918, 172, 40), OM)+p(carre(-20, 872, 184, 46), RN)+p(carre(-20, 958, 190, 8), CR)       # dossiers
    s += p('M930 1010C930 970 1050 970 1050 1010Z', RF)+tr('M990 980V790', RF, 13)+p('M900 800C906 690 1074 690 1080 800Z', CR)+p('M1000 718C1050 728 1076 760 1080 800H1010Z', OM)
    # la feuille
    h = mix(520, 742, rampe(.3, 1.0, u)); sc = mix(.98, .82, rampe(.1, .8, u))*mix(1, .98, rampe(.8, 1.2, u))
    sol = 1012-330*sc
    if u > .75: y = mix(h, sol-150*4*_f(.75, pose, u)*(1-_f(.75, pose, u)), rampe(.75, 1.05, u)) if u < pose else sol-abs(amorti(u-pose, 16, 9, 22))
    else: y = h
    an = -5*S(PI*_f(0, .5, u))+7*S(PI*_f(.5, 1.7, u))
    x = mix(540, 440, rampe(.5, 1.1, u))+14*S(3*u)*(1-_f(1, 1.6, u))
    if u > 1.2: s += el(x+30, 1020, 290*rampe(1.2, 1.75, u), 9, '#0e0906')
    s += g(f'translate({x:.1f} {y:.1f}) rotate({an:.2f}) scale({sc:.3f})', pliage(max(0, u)))
    return g(f'translate(540 740) scale({Z:.4f}) translate(-540 -740)', s)


# ------------------------------------------------------------ 31 : le cri
SYL = (67.18, 67.30, 67.46, 67.64, 67.82, 68.04)                       # Je ne ca-pi-tule pas
BOUCHE = (738, 648)
def ouverture(t):
    """Longueur du cri, de 0 à 1."""
    a = .30*sort(65.42, 65.72, t)*(1-rampe(65.95, 66.5, t))
    for i, q in enumerate(SYL): a = mix(a, (.42, .54, .70, .80, .90, 1.06)[i], sort(q-.02, q+.13, t))
    return a if a < .02 else a+.012*S(40*t)*rampe(65.42, 65.6, t)*(1-rampe(66, 66.6, t))+.014*S(34*t)*rampe(67.2, 67.4, t)


# la vague : trois rangs de têtes en contre-jour, du plus lointain au plus proche (x, y de la base, taille)
VAGUE = [
    (JO, None, 1.5, [(-30, 300), (190, 372), (395, 470), (585, 610), (760, 800)]),
    (JF, None, 1.95, [(-120, 590), (130, 680), (370, 810), (600, 1010), (840, 1220)]),
    (NO, JA, 2.5, [(-110, 950), (190, 1130), (500, 1300), (800, 1440)])]


def rang(t, o, l):
    c, oe, k, P = VAGUE[l]; av = rampe(65.0, 66.9, t); s = ''; bas = []; x0, y0 = BOUCHE
    for n, (x, y) in enumerate(P):
        ph = n*1.7+l*2.1; X = x+34*av*(1+.3*l)+6*S(1.8*t+ph); Y = y-26*av+10*S(2.3*t+ph)
        d = max(1, math.hypot(X-x0, Y-120*k-y0)); f = min(1.1, o)*math.exp(-(d/1500)**2)
        X -= (120, 190, 150)[l]*f; Y += (150, 330, 210)[l]*f*(1.1-.10*n)                             # le cri les fait reculer et baisser la tête
        s = g(f'translate({X:.1f} {Y:.1f}) rotate({2.5*S(1.5*t+ph)-(26-3*n)*f:.2f}) scale({k})', buste(1, HOMME, c, None)+(el(20, -88, 8, 6*(.15 if (t*.6+ph) % 2.3 < .1 else 1), oe) if oe else ''))+s
        bas.append((X, Y))
    return p('M-300 1700V'+f'{bas[0][1]-60:.0f}'+''.join(f'L{x-104*k:.0f} {y-60:.0f}L{x+40*k:.0f} {y-16:.0f}' for x, y in bas)+'L1100 1700Z', c)+s


def chaussure(x):
    """Une chaussure de profil, pointe à gauche ; sa semelle plate pose exactement sur le sol, rien ne dépasse dessous."""
    return g(f'translate({x:.1f} 0)', p(lisse([(12, 0, 1), (-25, 0, 1), (-30, -4), (-27, -10), (-16, -14), (-9, -24), (9, -24), (13, -11)], 6), NO))


def berenger(t, o):
    """Debout, de profil vers la gauche, 262 de haut, origine aux pieds. Le corps part avec la voix, l'écharpe vole derrière."""
    f = min(1, o*1.1); tremb = 1.2*S(38*t)*f; pen = mix(2, -9, f)
    s = membre2([(4, -128), (mix(20, 30, f), -66), (mix(16, 40, f), -18)], (16, 12, 9))+chaussure(mix(16, 40, f))
    s += membre2([(0, -128), (mix(-6, -30, f), -68), (mix(-4, -26, f), -18)], (17, 12, 9))+chaussure(mix(-4, -26, f))
    b = membre2([(8, -196), (mix(26, 52, f), mix(-160, -176, f)), (mix(20, 74, f), mix(-122, -138, f)+tremb)], (10, 8, 6))+el(mix(20, 76, f), mix(-116, -132, f)+tremb, 8, 8, NO)
    b += p('M-20 -206C-28 -176 -24 -150 -22 -120L26 -116C34 -150 34 -184 22 -206Q2 -216 -20 -206Z', NO)+p('M-22 -128L28 -126L36 -100L-24 -104Z', NO)
    v = 8*S(13*t); q = lambda x, y: (x*mix(.5, 1, f)-6, -202+y*1.0+mix(.62, -.30, f)*x+v*(x/90)**2*S(x/26+13*t)*1.2)
    haut = [q(x, -w) for x, w in ((4, 6), (30, 7), (58, 10), (84, 13))]; bas = [q(x, w) for x, w in ((84, 13), (58, 10), (30, 7), (4, 6))]
    ech = p(poly(haut+bas), EC, NO, 3)+p('M-20 -220C-8 -212 6 -212 14 -219L16 -200C6 -192 -10 -192 -22 -200Z', EC, NO, 3)
    tt = [(-12, -200), (-10, -216), (-20, -218), (-27, -217, 1), (-30, -221-3*f, 1), (-17, -226, 1), (-31, -230-3*f, 1), (-29, -236), (-36, -241, 1), (-29, -250), (-26, -264), (-10, -272), (8, -266), (15, -250), (11, -232), (9, -216), (12, -200)]
    b += g(f'rotate({mix(0, 14, f):.1f} 0 -212)', p(lisse(tt, 5), NO)+p('M-31 -248C-40 -254 -38 -268 -28 -268C-28 -278 -14 -284 -6 -277C2 -285 16 -280 16 -271C26 -270 28 -258 21 -252C27 -244 22 -234 13 -230L4 -240Z', NO))
    b += membre2([(-6, -196), (mix(-10, 16, f), mix(-160, -166, f)), (mix(-14, 40, f), mix(-122, -118, f)-tremb)], (10, 8, 6))+el(mix(-14, 42, f), mix(-116, -112, f)-tremb, 8, 8, NO)
    return s+g(f'rotate({pen:.2f} 2 -122)', b+ech)


def membre2(P, L, c=NO):
    from scene import membre
    return membre(P, L, c)


def dessin_cri(t):
    o = ouverture(t); q = douce(65.25, 67.3, t); z = zoom(1.5, 1.0, q)*(1+.01*(t-67.3) if t > 67.3 else 1); w = (1/z-1/1.5)/(1-1/1.5) if z > 1 else 1; w = max(0, min(1, w)); cx, cy = mix(712, 540, w), mix(860, 790, w)
    s = p('M-300 -200H1400V1700H-300Z', JA)+rang(t, o, 0)+rang(t, o, 1)
    # le cri : un coin rouge, rayé de rayons qui partent de la bouche
    bx, by = BOUCHE; L = 1250*o
    if o > .01:
        R = lambda a, l: (bx-l*C(a), by-l*S(a)); a0, a1 = -.42, .62; dents = []
        for i in range(17): dents.append(R(mix(a0, a1, i/16), L*(1 if i % 2 == 0 else .86+.03*S(23*t+i))))
        s += p(poly([(bx, by)]+dents), RO)
        for i in range(5):
            m = mix(a0, a1, (i+.5+.12*S(9*t+2*i))/5); s += p(poly([R(m, 60), R(m-.045, L*.84), R(m+.045, L*.84)]), RM)
    s += rang(t, o, 2)
    # l'immeuble et le balcon
    s += p('M900 -200H1500V1700H900Z', RN)+p('M900 -200H914V1700H900Z', OM)
    for y in (250, 610, 970, 1330):
        s += g(f'translate(1032 {y})', fenetre(t-72.2, 1, 2, 1e6, 420) if y == 970 else fenetre(t-72.2, 3 if y == 250 else 0, 1 if y == 250 else 2 if y == 610 else 3, -1e6))
    s += p('M914 990H650V966H914Z', CR)+p('M664 990H914V1000H664Z', NO)+p('M914 1000H790Q900 1010 914 1110Z', NO)
    s += g('translate(792 966) scale(1.38)', berenger(t, o))
    s += tr('M660 884H914', NO, 8)+''.join(tr(f'M{x} 884V962', NO, 4) for x in range(664, 912, 24))
    return fond(JA)+g(f'translate(540 680) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})', s)


SCENES = {'facade': (dessin_facade, 0, 5.87), 'journal': (dessin_journal, 32.4, 34.74), 'cri': (dessin_cri, 65.0, 68.53)}
if __name__ == '__main__':
    A = sys.argv[1:]; noms = [a for a in A if a in SCENES] or list(SCENES); T = [float(a) for a in A if a not in SCENES]
    for n in noms:
        f, a, b = SCENES[n]; rendre(f, f'out/rhino-{n}', a, b, instants=T or None)
