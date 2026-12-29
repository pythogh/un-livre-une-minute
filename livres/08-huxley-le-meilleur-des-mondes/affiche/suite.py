"""Livre 8 · plans 13 à 36."""
from commun import *
from affiche import _f
import pilotes as PI_
from plaine import plaine, camera15, halo, SOLR, fige
from scenes import cam26, salle26, avance, ZFIN, londres, deuil, hopital, RECUL24, cloche_fenetre, CF22, boite25, vide, offre
from enfance import dortoir, petale, oreiller


# ------------------------------------------------------------ 13-14 · l'ascenseur aux dos identiques ; le comprimé descend
LIFT = (26.00, 27.35, 26.68)                                     # on recule dans la cabine, de… à… ; départ de l'ascenseur
def etage(t): return dortoir(t)+mets(*oreiller(t), .60, petale(1, 0), -8)
def ascenseur(t):
    """12 et 13 en un seul mouvement : le dortoir est l'étage derrière la vitre. Les dos entrent par le bas, les montants par les bords, puis la cabine monte."""
    q = douce(LIFT[0], LIFT[1], t); u = max(0, t-LIFT[2]); D = 430*(u*u if u < .5 else u-.25)+560*rampe(LIFT[2], LIFT[2]+1.15, t); s = fond(BN)
    for i in range(1, 9):                                       # les étages passent, vus par la vitre
        y = D-380*i+44
        if not -400 < y < 1400: continue
        s += rect(-10, y, 1100, 250, BF)+rect(-10, y+250, 1100, 26, VC)+rect(-10, y+276, 1100, 60, NO)
        for j in range(4): X = 70+j*262; s += p(f'M{X} {y+250}V{y+110}Q{X+75} {y+20} {X+150} {y+110}V{y+250}Z', VN)+p(f'M{X+14} {y+250}V{y+114}Q{X+75} {y+40} {X+136} {y+114}V{y+250}Z', (VF, BL, VE, BL)[(i*3+j) % 4])
    if D < 1150: s += g(f'translate(0 {D:.2f})', clip('M-10 0H1090V1400H-10Z', etage(t)))
    s = noir(s, .34*rampe(26.4, 27.5, t), NN); m = 1+7*(1-q)**2
    for x in (-10, 344, 716, 1060): X = 540+(x+13-540)*m; s += rect(X-13*m, -10, 26*m, 1400, NN)+rect(X-13*m, -10, 7*m, 1400, VF)
    s += rect(-10, -10-90*(1-q), 1100, 74, NN)+rect(-10, 58-90*(1-q), 1100, 10, VE)
    b = rampe(27.75, 28.3, t)*(1-rampe(29.75, 30.25, t)); br = lambda i: 3*S(t*2.2+i); e = 1+.9*(1-q); foule = ''
    for y, k, X in ((800, .92, (-20, 190, 400, 620, 840, 1060)), (960, 1.22, (60, 356, 664, 980)), (1190, 1.62, (-60, 330, 750, 1140))):
        for i, x in enumerate(X):
            lui = k == 1.22 and i == 2; foule += mets(x, y+br(i+y), k, noir(habitant(0, (VE, BC, VE)[i % 3 if k < 1 else 0], (VF, BL, VF)[i % 3 if k < 1 else 0], 9*b if lui else 0, 26*b if lui else 0, bas=420, chev=(NN, BL)), .05 if lui else (.52 if k < 1 else .40 if k < 1.5 else .62)))
    lu = rampe(26.9, 27.5, t); s += (rais([(500, -10), (640, -10), (980, 1400), (380, 1400)], VC, .13*lu)+rais([(545, -10), (610, -10), (820, 1400), (520, 1400)], PC, .10*lu)+(poussiere(t, 420, 860, 80, 1000, 20, PC, 8) if lu > .5 else '')+rais([(-10, -10), (300, -10), (-10, 760)], NN, .5*lu) if lu > 0 else '')
    s += g(f'translate(540 {1360+1340*(1-q):.1f}) scale({e:.4f}) translate(-540 -1360)', foule) if q > 0 else ''
    return s
CF = Cam((0, 0, 0), 0, 0, f=1000, cx=0, cy=0)
def pastille(x, y, R, a=0., b=0., rainure=0., tons=(PC, PF, PN)):
    """Le comprimé en gros, à l'écran ; a, b : inclinaisons."""
    c = Cam((0, 0, 0), 0, 0, f=1000, cx=x, cy=y); return comprime(c, (0, 0, 5), (S(a)*C(b), S(b), -C(a)*C(b)), R/1000*5, .34, tons, rainure)
SX, SY = 540, 560
P15 = (29.55, 32.0)                                             # la caméra suit la pilule, de la salle à la plaine
def pilule(t):
    """14 → 15 : la pilule descend et la caméra la suit, sans s'arrêter. La salle remonte, son plancher passe devant nous, et dessous c'est le ciel : aucun fondu. La pilule, toujours au même endroit, est devenue le soleil ; son halo sort de derrière elle."""
    b = sort(28.75, 29.95, t); k = douce(*P15, t); g_ = rampe(30.3, 31.6, t); H = 900; a = 1-rampe(28.8, 31.0, t); y = mix(-240, SY, b)+8*S(t*2)*(1-rampe(29.6, 30.4, t))
    r = mix(150, SOLR, g_); r_ = r/(1+.204*r/1000*g_)            # vu de face, le bord avant du comprimé tombe pile sur le contour du soleil
    ton = lambda q: teinte(q, PC, g_); pi_ = pastille(SX, y, r_, 1.05*a, .5*a, 2.4*a, (PC, ton(PF), ton(PN))) if t > 28.7 else ''
    (r1, o1), (r2, o2) = halo(t, r); pi_ = (el(SX, SY, r1, r1, VE, op=o1) if o1 > 0 else '')+(el(SX, SY, r2, r2, '#a5d0c3', op=o2) if o2 > 0 else '')+pi_
    q, z = camera15(t); cadre = lambda v: g(f'translate(0 {H*(1-k):.2f}) translate(540 {mix(752, 860, q):.2f}) scale({z:.4f}) translate(-540 -752)', v); dy = H*(1-k)/z
    D = 1520*k; bas = 1352-D                                     # le plancher de la salle
    if bas+100 < -10: return g(f'translate(0 {H*(1-k):.2f})', plaine(t, astre=(dy, pi_)))
    sal = noir(ascenseur(t), .30*rampe(28.8, 29.5, t))
    if k <= 0: return sal+pi_
    sal = clip(f'M-10 -10H1100V{bas:.2f}H-10Z', dep(0, -D, sal))+rect(-10, bas, 1100, 100, NN)+rect(-10, bas, 1100, 16, VE)+rect(-10, bas+16, 1100, 10, VF)+rect(-10, bas+88, 1100, 12, BF)+''.join(rect(x, bas+40, 120, 14, NO) for x in range(20, 1080, 176))
    return g(f'translate(0 {H*(1-k):.2f})', plaine(t, astre=(dy, pi_)))+sal+clip(f'M-10 -10H1100V{bas+103:.2f}H-10Z', cadre(dep(0, -dy, pi_)))

def boite(x, y, k, c=1):
    return mets(x, y, k, p('M-110 -70L-92 -108H92L110 -70Z', PC)+rect(-110, -70, 220, 120, PA)+rect(-110, -30, 220, 34, VE)+p('M40 -70H110V50H60Z', PF)+p('M46 -30H110V4H52Z', VF)+el(-30, -13, 24, 24, PC)+tr('M-46 -13H-14', PF, 4))
def maree(t):
    """23 → 24 : le même hôpital. On recule de la chambre, le mur reste avec sa fenêtre et sa porte ; la foule monte devant lui, rang après rang, et l'engloutit. Puis le comptoir et les boîtes."""
    a = _f(52.6, 55.2, t); s = hopital(t); jour = rampe(52.9, 54.0, t)
    for r_ in range(9):
        q = r_/8; y = mix(496, 980, q**1.25)+20*a*(1+2*q); k = mix(.34, 1.16, q**1.15)*(1+.10*a); n = 13-r_; c = teinte(BC, NO, min(1, .18+q*.95)); pas = 300*k*.80
        e = rampe(52.08+.06*r_, 53.28+.06*r_, t); bas = (1-e)*(1420-y+150*k)
        if e <= 0: continue
        for i in range(-n//2, n//2+2):
            x = 540+(i+.5*(r_ % 2))*pas+14*k*S(t*3.1+r_*1.1); h = 15*k*abs(S(t*4.2+i*1.7+r_))+k*(1-e)*(90*S(i*2.3+r_)+34*abs(S(t*7+i*1.9)))
            if -200*k < x < 1080+200*k: s += mets(x, y-h+bas, k, p(_EP, c)+p(_TE, c)+tr('M-44 -104Q-30 -134 0 -138Q30 -134 44 -104', teinte(PC, BC, q*.8), 7)+tr('M-126 60Q-110 34 -66 18M126 60Q110 34 66 18', teinte(PC, BC, q*.8), 6))
        if r_ < 8: s += rect(-10, y+bas+150*k, 1100, 1400, c)      # un rang est plein jusqu'en bas
    s += rais([(30, 90), (225, 90), (640, 1130), (90, 1130)], PC, .11*jour)+rais([(855, 90), (1050, 90), (990, 1130), (440, 1130)], PC, .09*jour)+poussiere(t, 200, 1000, 120, 800, 20, PC, 3)
    co = 640*(1-sort(52.95, 54.0, t)); s += p(f'M-10 {1120+co:.1f}H1100V1900H-10Z', NO)+p(f'M-10 {1120+co:.1f}H1100v16H-10Z', VF)+dep(0, co, traits(4, 0, 1000, 1150, 1390, 26, '#22305a', (80, 220), 0, 4))
    for x, y, k in ((130, 1080, 1.05), (372, 1080, 1.05), (930, 1080, 1.05), (250, 962, 1.05), (985, 960, 1.05)): s += boite(x, y+co, k)
    # la boîte se soulève et vient à nous : le comprimé de l'étiquette va prendre la place exacte du rond clair, au fond de la cour (25)
    g_, ex, ey, R_ = boite25(t); ey += co; k = R_/24; th = math.radians(-10*g_); s += mets(ex+k*(30*C(th)-13*S(th)), ey+k*(30*S(th)+13*C(th)), k, g(f'rotate({-10*g_:.2f})', p('M-115 -71L-96 -114H96L115 -71V55H-115Z', NN, op=.85*rampe(.05, .4, g_))+boite(0, 0, 1)))
    n = rampe(54.8, 55.18, t); s = noir(s, n)
    return s+(el(ex, ey, 24*k, 24*k, PC)+tr(f'M{ex-16*k*C(th):.2f} {ey-16*k*S(th):.2f}L{ex+16*k*C(th):.2f} {ey+16*k*S(th):.2f}', teinte(PF, PC, rampe(54.95, 55.2, t)), 4*k) if n > 0 else '')
_EP = forme([(-26, 2), (-70, 16), (-118, 38), (-136, 84), (-142, 320, 1), (142, 320, 1), (136, 84), (118, 38), (70, 16), (26, 2)]); _TE = forme([(-24, 8), (-30, -28), (-52, -56), (-54, -96), (-36, -130), (0, -142), (36, -130), (54, -96), (52, -56), (30, -28), (24, 8)])


# ------------------------------------------------------------ 29-33 · le phare, toujours dans le même cadre
PX, PY = 540, 1010
PHARE0 = [(-86, 0, 1), (-62, -560, 1), (-92, -566, 1), (-92, -600, 1), (-54, -604, 1), (-50, -700, 1), (-58, -706, 1), (-30, -748), (0, -764), (30, -748), (58, -706, 1), (50, -700, 1), (54, -604, 1), (92, -600, 1), (92, -566, 1), (62, -560, 1), (86, 0, 1)]
LARGE = 1.5
def tourmente(t, k, c):
    """Lui, de face, qui se prend la tête à deux mains : le corps du plan 28, les coudes écartés. k : 0 les bras le long du corps, 1 levés."""
    v = 3.2*S(t*17)*k; y = 16*k; e = lambda a, b: mix(a, b, k)
    co = [(-40, 0, 1), (-38, -14), (-31, -26, 1), (-34, -56), (-35, -84, 1), (-55, -80, 1), (-52, -140), (-47, -196), (-52, -250), (-64, -290), (-58, -310), (-34, -324+y*.4), (-20, -334+y)]
    te = [(-29, -352), (-37, -372), (-37, -396), (-26, -412), (-9, -416), (3, -425), (18, -416), (37, -414), (39, -392), (45, -374), (32, -352)]
    q = co+[(x*(1-.04*k)+v, yy+y) for x, yy in te]+[(-x, *r) for x, *r in co[::-1][:-0 or None]]; s = p(poly(lissage(q+[(9, 0, 1), (4, -80, 1), (-4, -80, 1), (-9, 0, 1)], 8)), c)
    for sg in (-1, 1): s += tr(f'M{sg*54} -296Q{sg*e(66, 84):.1f} {e(-262, -300):.1f} {sg*e(68, 104)+v*.6:.1f} {e(-228, -330):.1f}Q{sg*e(68, 84)+v:.1f} {e(-200, -366):.1f} {sg*e(66, 40)+v:.1f} {e(-176, -384):.1f}', c, 29)
    return s
PHARE = [(q[0]*LARGE, *q[1:]) for q in PHARE0]                       # plus épais : son ombre y tient tout entière
def phare(ton, om, det, fen, porte, eclaire=0.):
    """fen : couleur de la fenêtre ; porte : 0 fermée, 1 grande ouverte."""
    d = poly(lissage(PHARE0, 6)); s = p(d, ton)+clip(d, p('M10 -800H120V10H26Z', om)+tr(''.join(f'M{-90+(j*37+i*53) % 150} {-18-i*22}h{26+(i*j*7) % 20}' for i in range(26) for j in range(2)), om, 3)+p('M-100 -560H100V-520Q0 -500 -100 -520Z', om, op=.7))
    s += tr('M-88 -584H88M-56 -704H56', det, 9)+''.join(tr(f'M{x} -600V-634', det, 5) for x in (-84, -56, 56, 84))+tr('M-90 -634H-54M54 -634H90', det, 5)+rect(-34, -694, 68, 84, NO)+tr('M-10 -694V-612M14 -694V-612', det, 5)+tr('M0 -764V-806', det, 6)
    s = g(f'scale({LARGE} 1)', s+p('M-60 0H60L74 16H-74Z', det))
    for y in (-450, -300): s += p(f'M-15 {y+44}V{y}Q0 {y-20} 15 {y}V{y+44}Z', NN if y != -300 else fen)
    s += p('M-42 0V-104Q0 -148 42 -104V0Z', det)+p('M-32 0V-100Q0 -134 32 -100V0Z', NN)
    if porte < 1: w = 64*(1-porte*.72); s += p(f'M{32-w:.1f} 0V-{100 if porte < .05 else 104}Q{32-w*.5:.1f} -134 32 -100V0Z', VN if porte < .05 else BF)+(rect(32-w-9*porte, -104, 9*porte, 104+3, BC) if porte > .05 else '')+el(32-w+10, -54, 4.5, 4.5, PA)
    return s
def lande(t, nuit, so=''):
    """nuit : 0 crépuscule, 1 nuit noire ; so : le soleil, toujours au milieu, derrière le phare. Le ciel s'assombrit vers le haut, la mer passe derrière la lande."""
    c = lambda a, b: teinte(a, b, nuit); s = fond(c(BN, NN))+traits(2, 0, 1080, 10, 420, 34, c(BF, NO), (60, 200), -4, 4)+p('M-10 360C240 300 700 420 1100 330V1100H-10Z', c(BF, NN))+p('M-10 560C300 500 760 610 1100 530V1100H-10Z', c(BL, NO))+p('M-10 720C300 670 760 760 1100 700V1100H-10Z', c(VF, NO))
    s += so; nu = rampe(T29+.2, T29+1.5, t) if t < 66 else sort(71.4, 72.8, t)*(1-rampe(74.2, 75.8, t)) if t > 70.9 else 1
    for i, (x, y, l) in enumerate(((760, 190, 230), (180, 330, 190), (900, 470, 160), (420, 610, 150))): X = x+9*(t-66)+((700, -520, 420, 0)[i]*(1-nu) if t > 70.9 else 0); l = l*(nu if t < 66 else i < 3 or t < 70.9); s += p(f'M{X-l:.0f} {y}C{X-l*.4:.0f} {y-26} {X+l*.2:.0f} {y-2} {X+l*.5:.0f} {y-14}S{X+l:.0f} {y-6} {X+l*1.1:.0f} {y+2}C{X+l*.4:.0f} {y+12} {X-l*.4:.0f} {y+10} {X-l:.0f} {y}Z', c((BF, BL, VE, VC)[i], NO))
    mer = 430*(1-rampe(71.15, 72.15, t)) if t > 70.9 else 0          # au retour du ciel, l'horizon remonte sous le soleil
    s += dep(0, mer, rect(-10, 830, 1100, 900, c(BN, NN))+''.join(tr(f'M{x+12*S(t*1.8+i):.0f} {y}h{l}', c(k, NO), w) for i, (x, y, l, k, w) in enumerate(((230, 844, 620, PC, 6), (300, 862, 480, VE, 5), (190, 880, 700, PC, 5), (330, 898, 420, VE, 4), (20, 850, 120, BF, 4), (900, 866, 180, BF, 4), (270, 960, 540, VE, 6), (170, 1010, 740, PC, 7), (320, 1070, 440, VE, 7), (110, 1140, 860, PC, 8), (260, 1230, 560, VE, 8)))))
    o = rampe(64.5, 65.2, t) if t < 70 else rampe(71.8, 72.4, t)*(1-rampe(74.3, 74.8, t)); s += f'<g opacity="{o:.3f}">'+oiseaux(t, [(760, 420, .5), (850, 380, .38), (690, 470, .34)], 64, 14, c(NO, NN))+'</g>' if nuit < .5 and o > 0 else ''
    return s
def colline(c): return p('M-10 960C120 900 260 910 380 930S700 940 860 900S1040 896 1100 916V1100H-10Z', c(VN, NO))+tr('M-10 960C120 900 260 910 380 930S700 940 860 900S1040 896 1100 916', c(VF, BN), 6)+traits(6, 0, 1060, 950, 1060, 30, c('#143a48', NN), (20, 60), 80, 4)
_C0, _C1, _C2 = (np.array(sum((list(bez(d, 90)) for d in D), [])) for D in (('M-10 960C120 900 260 910 380 930', 'M380 930C500 950 700 940 860 900', 'M860 900C1020 860 1040 896 1100 916'), ('M-10 1080C200 1040 380 1000 540 1002', 'M540 1002C700 1004 900 1050 1100 1070'), ('M-10 1190C260 1130 700 1150 1100 1200',)))
_crete = lambda P, x: float(np.interp(x, P[:, 0], P[:, 1]))
def _brins():
    """Chaque brin a sa place, une fois pour toutes : (x, pied, hauteur, courbure, largeur, ton, épi). Du plus loin au plus proche."""
    r = random.Random(83); B = []; chemin = lambda x, y: abs(x-(540-10*(y-1012)/388)) < mix(34, 172, (y-1012)/388)-8 if y > 1005 else abs(x-540) < 142
    def touffe(x, y, n, h, w, tons, epi=0.):
        for _ in range(n):
            u = r.gauss(0, 1); X = x+u*h*.20
            if not chemin(X, y): B.append((X, y+r.uniform(-.10, .22)*h, h*r.uniform(.55, 1.1)*(1-.12*abs(u)), u*h*.16+r.uniform(-.06, .16)*h, w*r.uniform(.75, 1.2), r.choice(tons), r.random() < epi))
    for x in np.arange(-10, 1096, 9): X = x+r.uniform(-4, 4); touffe(X, _crete(_C0, X)+3, 2, r.uniform(7, 15), 2.6, (0,))                      # la colline du fond
    for x in np.arange(-10, 1096, 7): X = x+r.uniform(-3, 3); touffe(X, _crete(_C1, X)+4, 2, r.uniform(12, 27), 3.4, (1, 1, 2))                # la crête, sous le phare
    L = []
    for _ in range(230): x = r.uniform(-10, 1090); y = _crete(_C1, x)+r.uniform(16, 150); L.append((y, x, r.randint(3, 6), mix(20, 40, _f(1000, 1200, y)), 4, (1, 2, 2, 3), .04)) if y < _crete(_C2, x)-4 else None
    for x in np.arange(-10, 1096, 11): X = x+r.uniform(-5, 5); L.append((_crete(_C2, X)+5, X, 3, r.uniform(26, 50), 5, (2, 4, 4, 5), .05))          # le premier plan
    for _ in range(210): x = r.uniform(-10, 1090); y = _crete(_C2, x)+r.uniform(14, 230)**1.0; L.append((y, x, r.randint(4, 7), mix(44, 104, _f(1150, 1400, y)), mix(5, 9, _f(1150, 1400, y)), (4, 4, 4, 0, 5, 5, 6), .07))
    for y in np.arange(1022, 1400, 13):                          # il déborde sur les bords du chemin
        for sg in (-1, 1): q = (y-1012)/388; L.append((y, 540-10*q+sg*(mix(34, 172, q)+3), 4, mix(15, 66, q), mix(3.2, 7.5, q), (2, 4, 5) if q < .4 else (4, 5, 6), .05))
    for y, x, n, h, w, tons, epi in sorted(L): touffe(x, y, n, h, w, tons, epi)
    return B
_HB = []
def prairie(t, c):
    """L'herbe de la lande : des touffes enracinées, trois profondeurs, quelques épis. Le pied ne bouge pas, une rafale passe et couche les pointes l'une après l'autre."""
    if not _HB: _HB.extend(_brins())
    T = [c('#235763', '#132045'), c('#1f5360', '#152449'), c('#184654', '#111c3e'), c('#3a7a7a', '#1b2d56'), c('#1c4a58', '#141f42'), c('#2b6469', '#192a50'), c('#4b9088', '#22365f')]; s = ''; tas = []; ton = None
    for x, y, h, b, w, k, epi in _HB+[(0, 0, 0, 0, 0, None, 0)]:
        if k != ton:
            if tas: s += p(''.join(tas), T[ton])
            tas, ton = [], k
            if k is None: break
        v = h*(.13+.13*S(t*1.7-x*.0075+y*.004)+.05*S(t*4.3+x*.05)); X, Y = x+b+v, y-h+abs(b+v)*.18; mx, my = x+b*.25+v*.22, y-h*.58
        tas.append(f'M{x-w*.12:.1f} {y:.1f}Q{mx-w*.62:.1f} {my:.1f} {X:.1f} {Y:.1f}Q{mx+w*.62:.1f} {my:.1f} {x+w*.12:.1f} {y:.1f}Z')
        if epi: a = math.atan2(X-mx, my-Y); e = h*.11; tas.append(poly([(X+u*C(a)+q*S(a), Y+u*S(a)-q*C(a)) for u, q in ((0, -e), (e*.34, 0), (e*.2, e*.9), (0, e*1.5), (-e*.2, e*.9), (-e*.34, 0))]))
    return s
def butte(c1, c2, ch): return p('M-10 1080C200 1040 380 1000 540 1002S900 1050 1100 1070V1400H-10Z', c1)+p('M-10 1190C260 1130 700 1150 1100 1200V1400H-10Z', c2)+p('M508 1012H572L700 1400H360Z', ch)
def devant(t, c, lum, monte, saut=1., n=0):
    """La foule, en noir, au premier plan. monte : 0 hors champ, 1 en place."""
    s = ''
    for r_, (y, k, X) in enumerate(((1180, .74, (40, 210, 380, 720, 880, 1050)), (1300, 1.05, (-30, 200, 385, 560, 735, 920, 1110)))):
        for i, x in enumerate(X):
            q = max(0, min(1, monte*1.5-.08*((i*5+r_*3) % 6))); q = q*q*(3-2*q); h = 16*k*abs(S(t*6.3+i*1.9+r_))*saut; s += mets(x, y+(1-q)*420-h, k, p(_EP, c)+p(_TE, c)+tr('M-44 -104Q-30 -134 0 -138Q30 -134 44 -104', lum, 7)+tr('M-126 60Q-110 34 -66 18M126 60Q110 34 66 18', lum, 6))
    return s
def helico(x, y, k, t, i=0):
    a = abs(C(t*38+i)); return mets(x, y, k, p('M-40 0C-40 -34 -10 -44 14 -40C44 -36 50 -14 46 4C40 26 -30 30 -40 0Z', '#2b4a80')+p('M40 -14L150 -26L156 -52L168 -50L164 -10L46 6Z', '#2b4a80')+p('M-36 -2C-34 -26 -14 -34 0 -34V2Z', VE)+tr('M4 -40V-58', '#2b4a80', 7)+p(f'M{4-130*a:.0f} -60H{4+130*a:.0f}V-54H{4-130*a:.0f}Z', '#4f77ad')+tr('M-34 34H40M-20 22V34M24 22V34', '#2b4a80', 6))
HEL = ((180, 330, .95, 1), (890, 250, 1.05, -1), (420, 170, .7, 1), (720, 440, .62, -1))
V31 = 2                                                          # 31 : 0 l'ombre (refusée), 2 le cercle vu du ciel ; le film (1), écarté, est dans l'historique
SOL = 1062                                                       # le sol, devant la porte
def rond_sol(t, i):
    """La tache de lumière de l'hélicoptère i : elle balaie la lande, puis les quatre se rejoignent au pied du phare."""
    q = douce(68.25+.04*i, 68.78, t); A, w, f = ((330, 3.3, 2.4), (360, 2.9, .3), (300, 3.7, 4.1), (380, 2.6, 5.4))[i]
    return mix(540+A*S(w*(t-67.4)+f), 540, q), SOL, mix((104, 118, 84, 76)[i], 130, q), .20
def faisceaux(t, pos):
    s = bords = taches = ''
    for i, (x, y, k, sg) in enumerate(pos):
        o = rampe(67.45+.09*i, 67.8+.09*i, t)
        if o <= 0: continue
        lx, ly = x-34*k*sg, y+8*k; gx, gy, rx, e = rond_sol(t, i)
        for q, a in ((1, .13), (.62, .16)): s += p(f'M{lx-7*k:.1f} {ly:.1f}L{gx-rx*q:.1f} {gy:.1f}A{rx*q:.1f} {rx*q*e:.1f} 0 0 0 {gx+rx*q:.1f} {gy:.1f}L{lx+7*k:.1f} {ly:.1f}Z', VC, op=a*o)
        bords += el(gx, gy, rx*1.22, rx*1.22*e, teinte(NO, VE, .5), op=o); taches += el(gx, gy, rx, rx*e, PC, op=o)
    return s+bords+taches
def flashs(t, L):
    r = ''
    for a, x, y, r_ in L:
        u = t-a
        if 0 <= u < .2: q = r_*(1-u/.22); r += p(poly([(x+(q if i % 2 == 0 else q*.30)*C(i*PI/8), y+(q if i % 2 == 0 else q*.30)*S(i*PI/8)) for i in range(16)]), PC)
    return r
def dessus(x, y, k, a, c, lu, echarpe_=False):
    """Quelqu'un vu du dessus, tourné vers a : les épaules, la tête."""
    r = p(forme([(-62, 0), (-54, -26), (-20, -34), (20, -34), (54, -26), (62, 0), (54, 26), (20, 30), (-20, 30), (-54, 26)]), c)+tr('M-56 -20Q-44 -32 -20 -35M56 -20Q44 -32 20 -35', lu, 5)
    if echarpe_: r += tr('M-26 6Q0 30 26 6', BC, 15)+tr(f'M20 14Q46 {40+echarpe_:.0f} 40 {84+echarpe_:.0f}', BC, 15)+tr(f'M43 {62+echarpe_*.8:.0f}l-7 14', NO, 5)
    return mets(x, y, k, r+el(0, -4, 33, 37, NN)+el(0, -4, 30, 34, '#1b2747' if c == NN else NO)+tr('M-19 -24Q0 -42 19 -24', lu, 5), math.degrees(a)+90)
T31, F31 = (68.80, 69.62), (71.0, 71.95)                         # la lumière des hélicoptères au sol devient le rond ; le rond devient le soleil du lendemain
def rond(t):
    """Le même disque blanc d'un bout à l'autre : (x, y, rayon, halo, arrivée, départ, aplatissement). Au sol il est vu de biais ; en montant, on le voit d'en haut."""
    a, b = douce(*T31, t), douce(*F31, t); z = zoom29(t); e = lambda x, y, q: (540+(x-540)*z, 800+(y-800)*z, q*z)
    x0, y0, r0 = e(540, SOL, 130); x2, y2, r2 = astre32(t)
    if b <= 0: return mix(x0, 540, a), mix(y0, 640, a), r0*(330/r0)**a*(1+.008*S(t*9)*a), a, a, 0, mix(.20, 1, a)
    return mix(540, x2, b), mix(640, y2, b), 330*(r2/330)**b*(1+.008*S(t*9)*(1-b)), 1, 1, b, 1
def disque31(t):
    CX, CY, R, h, a_, b_, ap = rond(t); D = lambda q, c: el(CX, CY, R*q, R*q*ap, c)
    return (D(mix(mix(1, 1.5, h), 1.36, b_), teinte('#12244a', VE, b_))+D(mix(mix(1, 1.22, h), 1.36, b_), teinte('#1d5a63', VE, b_)))+D(mix(mix(1, 1.08, h), 1.36, b_), VE)+D(1, PC)
def cercle31(t):
    """Vu du ciel : lui au milieu du rond, et la foule en anneaux qui se resserre."""
    CX, CY, *_ = rond(t); se = douce(69.6, 71.05, t); s = ''
    v = rampe(69.35, 69.65, t)*(1-rampe(70.95, 71.12, t))         # lui : il sort du blanc, il y retourne
    if v > 0:
        J = lissage(john(1, 6*S(t*3)), 6); l = .56*sort(69.4, 69.9, t); a = .95
        s += noir(p(poly([(CX+x*.42*S(a)+(-y)*l*C(a), CY-x*.42*C(a)+(-y)*l*S(a)) for x, y in J]), VC)+dessus(CX, CY, 1.2, -PI/2+.12*S(t*2.3), NN, VE, 8*S(t*4)+.1), 1-v, PC)
    loin = 640*(1-sort(69.0, 69.85, t))+900*_f(70.98, 71.45, t)**2   # la foule entre par les bords, et repart par les bords
    for r_ in range(7):
        rr = mix(470, 300, se)+r_*100+loin; n = max(6, round(2*PI*(385+r_*100)/158)); ob = min(.9, .05+.17*r_)
        for i in range(n):
            a = 2*PI*(i+.5*(r_ % 2))/n+.025*S(t*1.3+i*1.7)+.13*r_; q = rr+9*S(t*3.4+i*2.1+r_); x, y = 540+q*C(a), 640+q*S(a)
            if -90 < x < 1170 and -90 < y < 1450: s += dessus(x, y, 1.12, a+PI, teinte(('#24508a', '#1d5a63', '#2b4a80')[(i+r_) % 3], NN, ob), teinte(PC, NN, ob))
    return s+flashs(t, ((69.85, 210, 420, 60), (70.05, 880, 480, 66), (70.25, 330, 1010, 76), (70.5, 800, 960, 70), (70.72, 930, 760, 60)))
def spectacle(t):
    if t > 70.9: return noir(scene_phare(t), 1-rampe(71.15, 71.95, t)).replace('url(!#', 'url(#')+cercle31(t)      # le rond est déjà le soleil : le ciel se rallume autour de lui (il garde ses couleurs et son relief, d'où le « ! »), la lande et le phare montent devant
    k = rampe(68.80, 69.25, t); sc = noir(scene_phare(t), k) if k < 1 else ''
    if sc:                                                       # on monte au-dessus de la lumière : toute l'image grandit avec elle
        X, Y, R, *_ = rond(t); z = zoom29(t); sc = g(f'translate({X:.2f} {Y:.2f}) scale({R/(130*z):.4f}) translate(-540 {-(800+(SOL-800)*z):.2f})', sc)
    return fond(NN)+sc+disque31(t)+cercle31(t)
def fige_pc(q): return q.replace(PC, PC.upper())                # le disque reste clair quand tout s'éteint
def zoom29(t): return 1+.011*max(0, t-64.66)
def astre32(t): return 540, mix(YS, 552, rampe(71.5, 76.02, t)), 210.      # le soleil du lendemain, dans l'image : au milieu, il descend à peine, et finit exactement où commence le comprimé du 36
def helicos(t):
    ap = [sort(67.2+.15*i, 69.0+.12*i, t) for i in range(4)]; part = rampe(70.9, 71.6, t)
    return [(540+(x-540)*mix(.35, 1, a)+(-700 if sg > 0 else 700)*part, mix(820, y, a)+8*S(t*2+i)-260*part, k*mix(.10, 1, a), sg) for i, ((x, y, k, sg), a) in enumerate(zip(HEL, ap))]
def scene_phare(t):
    z = zoom29(t); return g(f'translate(540 800) scale({z:.4f}) translate(-540 -800)', _scene_phare(t))
def _scene_phare(t):
    """29 : le soir. 30-31 : la nuit et les projecteurs. 32-33 : le lendemain soir, même cadre, même soleil au milieu."""
    ecl_ = []; jour2 = t > 70.9; n1 = rampe(66.9, 67.8, t)*(1-(jour2 if V31 else rampe(70.95, 71.9, t))); pj = 0 if V31 else rampe(69.15, 69.5, t)*(1-rampe(70.85, 71.2, t)); z = zoom29(t)
    if jour2: x_, y_, r_ = astre32(t); so = fige(disque31(t)).replace('url(#', 'url(!#') if t < F31[1] else el(x_, y_, r_*1.36, r_*1.36, VE)+el(x_, y_, r_, r_, PC); so = g(f'translate(540 800) scale({1/z:.6f}) translate(-540 -800)', fige_pc(so))
    else: so = astre29(t) if t < 70 else ''
    ciel_ = lande(t, n1, so)
    c = lambda a, b: teinte(a, b, n1); pos = helicos(t)
    s = colline(c)+butte(c('#12303f', '#0d1630'), c(NO, NN), c(VF, '#1a2a4e'))
    lit = pj; T = lambda a, b, l: teinte(teinte(a, b, n1), l, lit)
    if n1 > 0 and t > 67.3 and lit > 0:                         # les faisceaux, coupés sur le phare
        for (x, y, k, sg), w in zip(pos, (150, 170, 110, 110)): s += p(poly([(x-sg*34*k, y-6*k), (x-sg*30*k, y+10*k), (PX-sg*20-w*.5, PY-60), (PX-sg*20+w*.5, PY-520)]), teinte(NO, '#3b5f8f', lit))
    lum = rampe(65.65, 65.9, t)*(1-rampe(66.65, 66.95, t)) if not jour2 else 0
    fen = teinte(NN, PC, rampe(65.3, 65.55, t)) if not jour2 else NN
    s += mets(PX, PY, 1, phare(T('#23477c', '#1b2b50', PC), T('#172c57', '#101b38', VC), T(NO, NO, BN), fen, rampe(65.25, 65.65, t)*(1-rampe(66.7, 67.1, t)) if not jour2 else .62*0+rampe(73.5, 74.1, t)))
    if jour2 and t > 73.5:                                       # la même porte éclairée, le même chemin de lumière ; mais personne
        o = rampe(73.5, 74.1, t); l_ = rampe(74.75, 75.25, t); cl = teinte(PC, NN, l_); s += clip(f'M{PX-32} 1012V910Q{PX} 876 {PX+32} 910V1012Z', clip(f'M{PX+32-64*o:.0f} 1012V880H{PX+32}V1012Z', rect(PX-40, 860, 80, 160, cl)))+p(poly([(PX+30-60*o, 1026), (PX+30, 1026), (PX+30+300*o, 1774), (PX+30-140*sort(0, .5, o)-360*o, 1774)]), teinte(VC, NO, l_))
    if not jour2 and 65.25 < t < 67.1:                           # la porte éclairée, lui sur le seuil, son ombre jusqu'à nous
        o = rampe(65.25, 65.65, t)*(1-rampe(66.7, 67.1, t)); s += clip(f'M{PX-32} 1012V910Q{PX} 876 {PX+32} 910V1012Z', clip(f'M{PX+32-64*o:.0f} 1012V880H{PX+32}V1012Z', rect(PX-40, 860, 80, 160, PC)+mets(PX, 1010, .235, john_fig(1, 5*S(t*6), NO, BF, t=t))))+p(poly([(PX+30-60*o, 1026), (PX+30, 1026), (PX+30+300*o, 1774), (PX+30-140*sort(0, .5, o)-360*o, 1774)]), VC)
        J = lissage(john(1, 9*S(t*3)), 6); H = 350*o; s += p(poly([(PX+x*mix(.23, .95, -y/420)*o-26*(-y/420), 1024+H*((-y/420)*.7+.3*(y/420)**2)) for x, y in J]), NO)
    if not V31 and (lit > .02 or 69.1 < t < 71.3):                                               # son ombre, énorme, sur le phare
        ko = teinte('#1b2b50', NO, lit); k_ = douce(69.75, 70.45, t); b_ = 5*S(t*3.1)*k_+3*S(t*11)*k_
        P_ = 'M-44 2V-104Q0 -152 44 -104V2Z'; s += dep(PX, PY, p(P_, PC, op=lit)+clip(P_, p('M34 -160H60V10H37Z', VC, op=lit)))   # la porte, prise dans la lumière des projecteurs
        s += dep(PX, PY, clip(poly(lissage(PHARE, 6)), mets(-6+b_, 6, .92*(1-.05*k_), tourmente(t, k_, ko), 2.2*S(t*3.1)*k_)))
        for a, x, y, r_ in ((69.52, 196, 1120, 74), (69.80, 838, 1150, 86), (70.08, 420, 1200, 70), (70.30, 930, 1110, 64), (70.52, 120, 1190, 80), (70.74, 700, 1130, 76), (70.95, 300, 1140, 66)):
            u = t-a
            if 0 <= u < .2: q = r_*(1-u/.22); ecl_.append(p(poly([(x+(q if i % 2 == 0 else q*.30)*C(i*PI/8), y+(q if i % 2 == 0 else q*.30)*S(i*PI/8)) for i in range(16)]), PC))
    if 67.4 < t < 70: s += faisceaux(t, pos)
    if n1 > 0 or t < 71.7 and not V31:
        for i, (x, y, k, sg) in enumerate(pos):
            if t > 67.15 and k > .02: s += g(f'translate({x:.0f} {y:.0f}) scale({k*sg:.3f} {k:.3f})', helico(0, 0, 1, t, i)+el(-34, 8, 11, 11, PC))
    s += prairie(t, c)
    k = 1/(1+(ZFIN-avance(t))/6.8) if t < 66.6 else 1
    if k < .9995:                                                # tout ce qui est posé sur la lande grandit d'un bloc vers nous, depuis l'horizon ; elle continue des deux côtés et devant
        C = colline(c)+butte(c('#12303f', '#0d1630'), c(NO, NN), c('#12303f', '#0d1630'))+prairie(t, c); av = p('M360 1399H700L960 2080H100Z', c(VF, '#1a2a4e'))
        s = ''.join(dep(q, 0, clip('M1 -10V1500H1081V-10Z', dep(0, 0, g('translate(1080 0) scale(-1 1)', C)))) for q in (-1080, 1080))+rect(-1100, 1399, 3280, 700, c(NO, NN))+''.join(dep(q, 330, prairie(t, c)) for q in (-420, -150, 200, 640))+av+s
        s = g(f'translate(540 830) scale({k:.5f}) translate(-540 -830)', s)
    if jour2:                                                    # 32 : la lande monte devant le soleil. 34 : on passe au-dessus du phare, tout droit, comme au-dessus de John au 28
        mo, pa = 1-douce(71.15, 72.35, t), douce(74.2, 75.95, t)
        s = g(f'translate(540 {830+1150*mo+950*pa:.2f}) scale({1+.35*pa:.4f}) translate(-540 -830)', s)
    s = ciel_+s
    m = rampe(68.1, 69.4, t)*(1-rampe(70.9, 71.5, t)) if t < 71.4 else sort(71.4, 72.8, t)*(1-douce(74.2, 75.3, t)); m = 0 if V31 and 70.9 < t < 71.4 else m; stop = 1-rampe(73.34, 73.42, t)
    return s+(devant(t if t < 73.42 else 73.42, NN if not jour2 else NO, teinte('#26355f', PC, lit) if not jour2 else VE, m, stop) if m > 0 else '')+''.join(ecl_)
T29 = 63.62                                                      # la vitre du disque commence à s'ouvrir
YS = 680-1000*3.6/(22-10.3)                                      # la hauteur du disque, la même du début à la fin
def rs29(): return 2350/(22-avance(T29))
def astre29(t):
    """Le soleil du 29 est exactement le disque de la verrière : même centre, même taille. Le soir venu, il se couche tout droit dans la mer."""
    r = rs29(); y = YS+(830+r*1.4-YS+20)*rampe(66.55, 68.15, t)**1.2; return el(540, y, r*1.36, r*1.36, VE)+el(540, y, r, r, PC) if y < 830+r*1.4 else ''
def traverse(t):
    """28 → 29 : tout droit. Le disque est une vitre, et derrière elle c'est le soleil. La vitre s'ouvre autour de lui, également de tous les côtés ; le phare grandit au milieu, devant lui."""
    cam = cam26(t); d = 22-cam.o[2]; ph = scene_phare(t)
    if d < 2.05: return ph
    X, Y = cam.pt((0, 4.9, 22)); R = 2350/d
    return salle26(t, clip(f'M{X-R:.2f} {Y:.2f}a{R:.2f} {R:.2f} 0 1 0 {2*R:.2f} 0a{R:.2f} {R:.2f} 0 1 0 {-2*R:.2f} 0Z', ph)+el(X, Y, R, R, 'none', NN, 45/d*rampe(T29, T29+1.2, t)**.5))
def suite(t):
    if t < LIFT[0]: return etage(t)
    if t < 28.35: return ascenseur(t)
    if t < P15[1]: return pilule(t)
    if t < 41.35: return plaine(t)
    if t < CF22[0]: return londres(t)
    if t < 48.75: return cloche_fenetre(t)
    if t < RECUL24[0]: return deuil(t)
    if t < 55.2: return maree(t)
    if t < 57.14: return vide(t)
    if t < 65.6: k = 1-rampe(57.14, 57.7, t); return noir(salle26(t), k) if t < T29 else traverse(t)
    if V31 and T31[0] < t < F31[1]: return spectacle(t)
    if t < 76.02: return noir(scene_phare(t), rampe(75.3, 75.98, t))      # tout s'éteint sauf le disque
    return offre(t)
