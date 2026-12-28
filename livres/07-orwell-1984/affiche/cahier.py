"""Livre 7 · plan 8 : le cahier, dessiné à plat et à l'encre, vu d'en haut. La chambre et la caméra sont dans regard.py.
Repère : la page de droite, 420 × 529, centrée en (0, 0) ; agrandie, c'est exactement l'image du plan 9."""
from commun import *
from affiche import _f
W, H = 420, 529; ZF = 1080/W


def main(P, a=2.2, g_=1, n=5):
    """Un contour droit redessiné à la main : il tremble un peu, toujours pareil."""
    r = random.Random(g_); R = []
    for (x0, y0), (x1, y1) in zip(P, P[1:]+P[:1]):
        for i in range(n): u = i/n; k = a*.55 if i else a*.3; R.append((x0+(x1-x0)*u+r.uniform(-k, k), y0+(y1-y0)*u+r.uniform(-k, k)))
    return poly(R)
def rect(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def feuille(c, k, graine, rouge=False, y=0.):
    """Un feuillet (ou la couverture) qui tourne autour de la reliure, à gauche de la page. c : de 1 (à droite) à -1 (à gauche) ; k : soulèvement."""
    x0 = -W/2-6; e = 15 if rouge else 0; L = (W+6+e)*c; t, b = -H/2-e, H/2+e; P = [(x0, t), (x0+L*.5, t-k*.75), (x0+L, t-k), (x0+L, b+k*.55), (x0+L*.5, b+k*.35), (x0, b)]
    if not rouge: s = p(main(P, 1.6, graine), PA if c < 0 else PO); return s+p(main([(x0, t), (x0+L*(.11+.05*c), t-k*.3), (x0+L*(.11+.05*c), b+k*.15), (x0, b)], 1, graine+1), '#c3c7bd' if c > 0 else PO)
    s = p(main(P, 2.4, graine), VE if c > 0 else VF); q = lambda u, v: (x0+L*u, t+(b-t)*v-k*u*(1-v)*.9+k*u*v*.5)
    if c > 0:
        s += p(main([q(0, 0), q(.11, 0), q(.11, 1), q(0, 1)], 1.5, 5), VF)+p(main([q(.62, 0), q(1, 0), q(1, 1), q(.30, 1)], 1.5, 6), 'url(#hr)')
        s += p(main([q(.30, .17), q(.82, .165), q(.825, .33), q(.295, .335)], 1.6, 7, 2), PA)+tr('M%.1f %.1fL%.1f %.1fM%.1f %.1fL%.1f %.1f' % (*q(.36, .225), *q(.75, .222), *q(.36, .275), *q(.62, .273)), '#9aa19a', 4)
        s += p(poly([q(.93, 0), q(1.01, -.01), q(1.01, .05)]), '#7a1e10')+p(poly([q(.94, 1), q(1.01, 1.01), q(1.01, .95)]), '#7a1e10')+tr('M%.1f %.1fQ%.1f %.1f %.1f %.1f' % (*q(.5, .62), *q(.6, .58), *q(.72, .66)), '#b52c19', 5)
    else: s += p(main([q(.05, .025), q(.965, .03), q(.965, .97), q(.05, .975)], 1.6, 8), PO)
    return s


def lignes_gauche():
    s = ''
    for i, y in enumerate((190, 370, 550, 730, 910)): Y = -H/2+y/ZF; s += tr(f'M{-W/2-W-2} {Y+2:.1f}C{-W/2-W*.7:.0f} {Y-2:.1f} {-W/2-W*.3:.0f} {Y+3:.1f} {-W/2-8} {Y:.1f}', '#8fb5b3', 2.4)
    return s
def livre(o, page, creux=1.):
    """o : 0 fermé, 1 ouvert."""
    s = p(main(rect(-W/2-20-(W+16)*max(0, min(1, (o-.45)/.4)), -H/2+12, W/2+34, H/2+40), 4, 3), '#05070a')          # son ombre
    s += p(main(rect(-W/2-10, -H/2-15, W/2+15, H/2+15), 2.4, 11), VF)
    for i in (3, 2, 1): s += p(main(rect(-W/2-4, -H/2, W/2+i*3.2, H/2), 1.6, 20+i), ('#aab0a7', PO, '#bfc4ba')[i-1])
    s += p(main(rect(-W/2-6, -H/2, W/2+2, H/2), 1.4, 30), PA)
    if o > .02: s += clip(poly(rect(-W/2, -H/2, W/2, H/2)), page)
    s += p(main([(-W/2-6, -H/2), (-W/2+15, -H/2+4), (-W/2+9, 0), (-W/2+16, H/2-4), (-W/2-6, H/2)], 1.4, 31), PO, op=round(.9*creux, 3))
    F = []
    for i, (a, b) in enumerate(((0, .74), (.20, .88), (.32, 1.0))): u = _f(a, b, o); u = u*u*(3-2*u); F.append((math.cos(math.pi*u), 46*math.sin(math.pi*u), i))
    for c, k, i in [f for f in F if f[0] <= 0]+[f for f in F if f[0] > 0][::-1]: s += feuille(c, k, 40+7*i, i == 0)
    if o > .9: s += g('', lignes_gauche(), round(rampe(.9, 1, o), 3))
    if o > .74: s += '' if creux <= 0 else tr(f'M{-W/2-6} {-H/2-6}C{-W/2-2} {-H/6} {-W/2-9} {H/6} {-W/2-5} {H/2+6}', '#8b938f', 3, op=round(creux*rampe(.74, .9, o), 3))
    return s


def _corps():
    """Lui, vu d'en haut, une fois pour toutes : des volumes humains, réunis puis lissés. Le cahier est en haut ; le milieu des épaules en (0, 0)."""
    from shapely.geometry import Polygon, Point
    from shapely.ops import unary_union
    from shapely import affinity
    def membre(P):                                             # un membre qui s'affine : (x, y, demi-largeur)…
        G = []
        for (xa, ya, ra), (xb, yb, rb) in zip(P, P[1:]): G.append(unary_union([Point(xa, ya).buffer(ra), Point(xb, yb).buffer(rb)]).convex_hull)
        return unary_union(G)
    L = lambda P: Polygon(lissage(P, 9)).buffer(0); doux = lambda G, r: G.buffer(r).buffer(-2*r).buffer(r)
    dos = L([(-52, -76), (-108, -66), (-160, -36), (-180, 12), (-172, 80), (-158, 150), (-146, 226), (0, 244), (144, 224), (156, 148), (170, 78), (176, 8), (154, -40), (106, -68), (50, -78)])
    return dos, affinity, membre, doux
DOS_, _aff, _membre, _doux = _corps()
def _d(G): return ''.join(poly(h.exterior.coords[:-1]) for h in getattr(G, 'geoms', [G]) if h.geom_type == 'Polygon' and h.area > 20)


# L'échelle : lui, le lit et la table sont justes entre eux (environ 8,5 unités par centimètre) ; le cahier et le stylo sont ramenés à la leur.
KB, KS = .48, .66                                               # taille du cahier (un peu plus large que sa tête), taille du stylo et de l'encrier
LUI, POSE = (-52, 640), (-12, 216)                              # le milieu de ses épaules ; le milieu de la page de droite
HAUT, AVANT = 150, 262                                          # son bras (vu de haut), son avant-bras : longueurs fixes
def cles(K, t):
    """Entre des poses clés, sans à-coup."""
    t = min(max(t, K[0][0]), K[-1][0]); i = max(j for j in range(len(K)-1) if K[j][0] <= t); a, b = K[i], K[i+1]; u = (t-a[0])/(b[0]-a[0]); u = u*u*u*(u*(6*u-15)+10); return [x+(y-x)*u for x, y in zip(a[1:], b[1:])]
# Les gestes (plans 7 et 8), dans son repère. Il ne bouge pas tant que la lumière passe ; puis il prend le stylo, ouvre le cahier de la main gauche et pose la plume sur la page.
OUVRE = (21.00, 22.00)                                          # la couverture et les feuillets tournent
PRIS = 20.50                                                    # l'instant où il tient le stylo
DROITE = [(19.85, 174, -312), (20.42, 246, -304), (20.56, 246, -304), (21.10, 216, -300), (21.40, 216, -300), (21.92, 124, -308), (22.40, 128, -308), (23.05, 262, -286)]
TETE = [(18.55, 2, 0, 0), (19.05, 9, 2, 0), (19.60, 9, 2, 0), (19.80, 9, 2, 0), (20.35, 21, 9, -3), (20.60, 21, 9, -3), (21.05, 8, 4, -5), (21.55, -9, -5, -6), (22.05, 4, 3, -7), (23.2, 4, 3, -7)]      # angle, x, y : vers le stylo, puis la couverture, puis la page
def ouverture(t): return _f(*OUVRE, t)
def main_droite(t):
    x, y = cles(DROITE, t); e = rampe(21.92, 22.05, t)*(1-rampe(22.25, 22.40, t)); return x+2.2*math.sin(15*t)*e, y+1.5*math.sin(22*t)*e
def main_gauche(t):
    """Posée contre le cahier ; elle prend le bas de la couverture, la tourne, puis tient la page."""
    u = _f(0, .74, ouverture(t)); u = u*u*(3-2*u); c, k = math.cos(math.pi*u), 46*math.sin(math.pi*u); q = .55
    X = POSE[0]-LUI[0]+KB*(-W/2-6+(W+21)*c*q); Y = POSE[1]-LUI[1]+KB*(H/2+15+k*.27)+9      # le point de la couverture qu'elle tient
    a = rampe(20.50, 20.98, t); b = rampe(21.62, 22.0, t); x, y = -104+(X+104)*a, -312+(Y+312)*a+26*math.sin(math.pi*a); return x+(-206-x)*b, y+(-280-y)*b
def membre2(hx, hy, cote):
    """Le bras entier, longueurs fixes : l'épaule et la main commandent, le coude suit, vers l'extérieur."""
    sx, sy = 136*cote, 0; dx, dy = hx-sx, hy-sy; n = min(math.hypot(dx, dy), (HAUT+AVANT)*.995); c = (HAUT**2+n*n-AVANT**2)/(2*HAUT*n); w = math.atan2(dy, dx)+cote*math.acos(max(-1, min(1, c))); ex, ey = sx+HAUT*math.cos(w), sy+HAUT*math.sin(w)
    m = math.hypot(hx-ex, hy-ey); ux, uy = (hx-ex)/m, (hy-ey)/m; g_ = lambda a, b, u: a+(b-a)*u
    P = [(g_(g_(sx, ex, .60+.40*v), g_(ex, hx, .26*v), v), g_(g_(sy, ey, .60+.40*v), g_(ey, hy, .26*v), v), 45-6*v) for v in (0, .25, .5, .75, 1)]      # le coude, arrondi
    B = _doux(_membre([(sx, sy, 47)]+P+[(hx-36*ux, hy-36*uy, 26)]), 14); M_ = _doux(_membre([(hx-38*ux, hy-38*uy, 20), (hx-12*ux, hy-12*uy, 27), (hx+7*ux+4*uy*cote, hy+7*uy-4*ux*cote, 23)]), 5)
    return B, M_, (hx-33*ux, hy-33*uy, ux, uy), math.degrees(math.atan2(ux, -uy))
TIENT, PRISE = -36, -44                                  # penchant du stylo par rapport à l'avant-bras ; où il le tient
def penche(t): return rampe(19.85, 20.42, t)
def stylo(t):
    """Posé là où sa main va le prendre ; puis dans sa main."""
    T_ = max(t, PRIS); hx, hy = main_droite(T_); a = membre2(hx, hy, 1)[3]+TIENT; w = math.radians(a); e = rampe(PRIS, 20.9, t); f = penche(T_); x, y = LUI[0]+4*f+hx+PRISE*math.sin(w), LUI[1]-6*f+hy-PRISE*math.cos(w)
    q = 'M-7 112H6L1 164Z'; c = 'M-9 -124H7L4 112H-6Z'; T = f'rotate({a:.2f}) scale({KS} {-KS})'
    return g(f'translate({x+4+5*e:.2f} {y+5+6*e:.2f}) {T}', p(c, '#05070a')+p(q, '#05070a'), .7)+g(f'translate({x:.2f} {y:.2f}) {T}', p(c, VE)+p('M-1 -124H7L4 112H-1Z', VF)+p(q, PA)+tr(q, NO, 3)+p('M0 112H6L1 164Z', '#39404d')+tr('M-1 128V158', NO, 2))
def encrier():
    return g(f'translate({POSE[0]+178} {POSE[1]-92}) scale({KS})', p(poly(rect(-52, -50, 56, 58)), '#05070a')+p(poly(rect(-56, -58, 48, 46)), '#2a3140')+el(-4, -6, 34, 34, '#0b0d12')+el(-4, -6, 24, 24, '#4a140c')+p('M-22 -14a20 20 0 0 1 20 -12l-2 7a13 13 0 0 0 -12 8Z', PA))


def lui(t):
    """Winston à sa table, vu d'en haut : frêle, le dos rond, les coudes sur la table, les mains près du cahier. Il respire, sa tête suit ce qu'il fait."""
    b = 1+.010*math.sin(2*t); N0, N1, N2, N3 = '#0c1016', '#10131a', '#171b24', '#2e3848'; dep = _aff.translate; s = g('translate(20 26)', p(_d(DOS_), '#05070a')); f = penche(t); dx, dy = LUI[0]+4*f, LUI[1]-6*f
    def bras(G): return p(_d(G), N1)+p(_d(G.intersection(dep(G, 9, -11))), N2)+p(_d(G.difference(dep(G, -7, 6)).difference(DOS_)), TN)
    # le dossier de la chaise, derrière lui
    s += p(poly(lissage([(-160, 222), (0, 252), (160, 222), (168, 246), (0, 282), (-168, 246)], 8)), '#05070a')+tr('M-160 230Q0 262 160 230', '#39404d', 5)
    # les bras, les coudes sur la table : une face claire, une face sombre, l'ombre dessous
    for (hx, hy), c in ((main_gauche(t), -1), (main_droite(t), 1)): B, M_, (px, py, ux, uy), _ = membre2(hx, hy, c); s += p(_d(dep(B.union(M_), 13, 16)), '#05070a', op=.8)+bras(M_)+bras(B)+tr(f'M{px+25*uy:.1f} {py-25*ux:.1f}L{px-25*uy:.1f} {py+25*ux:.1f}', N0, 5)
    # le dos : l'échine, les omoplates ; la lumière vient de la droite
    q = p(_d(DOS_), N1)+p(_d(DOS_.intersection(dep(DOS_, 12, -14))), N2)
    q += p(poly(lissage([(20, -44), (96, -46), (142, -6), (148, 80), (134, 206), (60, 226), (24, 120)], 9)), '#1b202b')      # le côté éclairé du dos rond
    q += tr('M4 -30C10 40 8 120 2 226', N0, 5)+tr('M-138 178Q0 204 138 176', N0, 6)+tr('M-118 -40C-132 -10 -136 24 -132 60M116 -42C130 -10 132 24 128 60', N0, 5); q += p(_d(DOS_.difference(dep(DOS_, -8, 5))), TN)
    s += g(f'scale({b:.4f} {b:.4f})', q)
    # le col, la nuque, la tête penchée en avant
    s += p(poly(lissage([(-70, -62), (-44, -24), (0, -12), (44, -24), (70, -62), (46, -86), (-46, -86)], 7)), N0)+tr('M-66 -54Q0 -4 66 -54', '#4a5468', 4)+p(poly(lissage([(-42, -88), (-38, -48), (0, -34), (38, -48), (42, -88)], 6)), '#07090d')
    te = ''.join(p(poly(lissage([(sg*70, -8), (sg*88, -14), (sg*92, 8), (sg*82, 28), (sg*68, 24)], 6)), '#07090d') for sg in (-1, 1))
    C0 = [(-34, 80), (-60, 60), (-76, 24), (-79, -20), (-67, -64), (-41, -96), (-10, -108), (4, -126, 1), (14, -108), (34, -118, 1), (40, -98), (62, -100, 1), (62, -78), (80, -62, 1), (76, -34), (76, 24), (58, 62), (40, 90, 1), (26, 78), (10, 96, 1), (-4, 80), (-20, 94, 1)]; H_ = poly(lissage(C0, 8))
    te += p(H_, PA)+clip(H_, p(poly(lissage([(26, -130), (60, -100), (100, -20), (90, 60), (40, 110), (30, 70), (52, 20), (50, -40)], 7)), PO)+p(poly(lissage([(-90, 20), (-50, 44), (0, 60), (50, 50), (90, 20), (80, 110), (-80, 110)], 7)), '#c3c9be', op=.75))
    te += ''.join(tr(f'M{x0} {y0}Q{x1} {y1} {x2} {y2}', '#9aa297', 5) for x0, y0, x1, y1, x2, y2 in ((4, 20, -34, -20, -36, -70), (14, 18, 6, -34, 8, -92), (22, 24, 46, -8, 48, -54), (-4, 34, -40, 34, -56, 12)))
    ta, tx, ty = cles(TETE, t); T = f'translate({tx:.2f} {-122+ty:.2f}) rotate({ta:.2f} 0 60)'; s += g('translate(6 8)', g(T+' scale(.98)', p(H_, '#05070a', op=.55)))+g(T, te)
    return g(f'translate({dx:.1f} {dy:.1f})', s)
