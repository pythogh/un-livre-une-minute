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
    # le bras pend de l'épaule : vu d'en haut il est court ; c'est l'avant-bras, posé sur la table, qu'on voit en long
    gauche = doux(membre([(-138, 2, 47), (-186, -44, 44), (-206, -84, 41), (-198, -122, 39), (-168, -186, 35), (-130, -262, 30), (-98, -352, 26)]), 20); droite = doux(membre([(136, 0, 47), (182, -52, 44), (200, -94, 41), (192, -132, 39), (164, -194, 35), (132, -268, 30), (104, -354, 26)]), 20)
    return dos, gauche, droite, affinity
DOS_, GAU_, DRO_, _aff = _corps()
def _d(G): return ''.join(poly(h.exterior.coords[:-1]) for h in getattr(G, 'geoms', [G]) if h.geom_type == 'Polygon' and h.area > 20)


def lui(t, dx, dy):
    """Winston à sa table, vu d'en haut : frêle, le dos rond, la tête penchée, les avant-bras sur la table, les mains sous le bord du cahier. Il respire ; sa tête ne bouge pas."""
    b = 1+.010*math.sin(2*t); N0, N1, N2, N3 = '#0c1016', '#171d27', '#222a37', '#2e3848'; dep = _aff.translate; s = g('translate(20 26)', p(_d(DOS_), '#05070a')+p(_d(GAU_), '#05070a')+p(_d(DRO_), '#05070a'))
    # le dossier de la chaise, derrière lui
    s += p(poly(lissage([(-160, 222), (0, 252), (160, 222), (168, 246), (0, 282), (-168, 246)], 8)), '#05070a')+tr('M-160 230Q0 262 160 230', '#39404d', 5)
    # les bras : les coudes sur la table, une face claire, une face sombre ; les mains tiennent le cahier par en dessous, on ne les voit pas
    for G, u in ((GAU_, 9), (DRO_, 9)): s += p(_d(G), N1)+p(_d(G.intersection(dep(G, u, -11))), N2)+p(_d(G.difference(dep(G, -7, 6)).difference(DOS_)), TN)
    # le dos : l'échine, les omoplates ; la lumière vient de la droite
    q = p(_d(DOS_), N1)+p(_d(DOS_.intersection(dep(DOS_, 12, -14))), N2)
    q += p(poly(lissage([(20, -44), (96, -46), (142, -6), (148, 80), (134, 206), (60, 226), (24, 120)], 9)), '#283140')      # le côté éclairé du dos rond
    q += tr('M4 -30C10 40 8 120 2 226', N0, 5)+tr('M-138 178Q0 204 138 176', N0, 6)+tr('M-118 -40C-132 -10 -136 24 -132 60M116 -42C130 -10 132 24 128 60', N0, 5); q += p(_d(DOS_.difference(dep(DOS_, -8, 5))), TN)
    s += g(f'scale({b:.4f} {b:.4f})', q)
    # le col, la nuque, la tête penchée en avant
    s += p(poly(lissage([(-70, -62), (-44, -24), (0, -12), (44, -24), (70, -62), (46, -86), (-46, -86)], 7)), N0)+tr('M-66 -54Q0 -4 66 -54', '#4a5468', 4)+p(poly(lissage([(-42, -88), (-38, -48), (0, -34), (38, -48), (42, -88)], 6)), '#7a1e10')
    te = ''.join(p(poly(lissage([(sg*70, -8), (sg*88, -14), (sg*92, 8), (sg*82, 28), (sg*68, 24)], 6)), '#7a1e10' if sg < 0 else '#9c2c18') for sg in (-1, 1))
    C0 = [(-30, 84), (-58, 62), (-75, 24), (-78, -20), (-66, -64), (-40, -96), (-8, -110), (10, -122, 1), (18, -108), (46, -94), (68, -60), (78, -16), (74, 28), (56, 64), (34, 82), (22, 96, 1), (12, 86), (2, 98, 1), (-8, 87), (-20, 95, 1)]; H_ = poly(lissage(C0, 8))
    te += p(H_, PA)+clip(H_, p(poly(lissage([(26, -130), (60, -100), (100, -20), (90, 60), (40, 110), (30, 70), (52, 20), (50, -40)], 7)), PO)+p(poly(lissage([(-90, 20), (-50, 44), (0, 60), (50, 50), (90, 20), (80, 110), (-80, 110)], 7)), '#c3c9be', op=.75))
    te += ''.join(tr(f'M{x0} {y0}Q{x1} {y1} {x2} {y2}', '#aeb6ab', 4) for x0, y0, x1, y1, x2, y2 in ((4, 20, -34, -20, -36, -70), (14, 18, 6, -34, 8, -92), (22, 24, 46, -8, 48, -54), (-4, 34, -40, 34, -56, 12)))
    s += g('translate(6 8)', g('translate(0 -122) scale(.98)', p(H_, '#05070a', op=.55)))+g(f'translate(0 -122) rotate(-5 0 60)', te)
    return g(f'translate({dx:.1f} {dy:.1f})', s)
