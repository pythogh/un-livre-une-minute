"""Livre 7 · la mansarde louée, vue par l'œil caché derrière le tableau : l'autre bout de la pièce, la porte, le pied du lit tout près ; eux deux, face à nous, pris dans son rond de lumière."""
import functools
from commun import *
from lot1 import *
from personnages import CARRE, CHEV, CORPS, CRANE, D, ELLE_, KJ, KW, LUI_, julia_face
F_, X0C, YC, HY, ZB = 930, -.42, 2.35, 470, 7.0
AX_, HA, KN, L_, R_ = -.25, 4.7, 1.25, -3.1, 3.1                # le faîte, la hauteur des murs, les bords
def P(x, y, z): return 540+F_*(x-X0C)/z, HY-F_*(y-YC)/z
def Po(L, c, **k): return p(poly([P(*q) for q in L]), c, **k)
def Li(A, B, c, w, **k): a, b = P(*A), P(*B); return tr(f'M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}', c, w, **k)
def pente(x): return HA-(HA-KN)*(abs(x-AX_)/((R_-AX_) if x > AX_ else (AX_-L_)))
def bloc(x0, x1, y0, y1, z0, z1, face, cote, dessus):
    s = Po([(x0, y0, z0), (x0, y0, z1), (x0, y1, z1), (x0, y1, z0)], cote) if x0 > X0C else ''
    s += Po([(x1, y0, z0), (x1, y0, z1), (x1, y1, z1), (x1, y1, z0)], cote) if x1 < X0C else ''
    return s+(Po([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], dessus) if y1 < YC else '')+Po([(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)], face)
@functools.lru_cache(1)
def piece():
    r = random.Random(9); s = p(cadre(-300, -300, 1700, 2000), '#120504')
    for sg, X, c0, c1 in ((-1, L_, '#2a0c08', '#31100a'), (1, R_, '#240a07', '#2b0d08')):          # les deux pans du toit
        for i in range(11):
            a, b = [(mix(AX_, X, u), mix(HA, KN, u)) for u in (i/11, (i+1)/11)]; s += Po([(*a, ZB), (*b, ZB), (*b, 1.), (*a, 1.)], (c0, c1)[i % 2])+Li((*b, ZB), (*b, 1.), '#120403', 2.5)
        for z in (6.2, 5.2, 4.3, 3.5, 2.8): s += Po([(AX_, HA-.20, z), (X, KN-.12, z), (X, KN, z), (AX_, HA, z)], '#0d0404')+Po([(AX_, HA-.20, z+.16), (X, KN-.12, z+.16), (X, KN-.12, z), (AX_, HA-.20, z)], '#4a160d')+Li((AX_, HA-.20, z+.16), (X, KN-.12, z+.16), '#9a331d', 2.5)
        s += Po([(X, 0, ZB), (X, KN, ZB), (X, KN, 1.), (X, 0, 1.)], '#1a0705')
    q = lambda u, v: (mix(1.30, 2.20, u), pente(mix(1.30, 2.20, u)), mix(4.95, 3.75, v))             # la lucarne
    s += Po([q(-.12, -.1), q(1.12, -.1), q(1.12, 1.1), q(-.12, 1.1)], '#0b0405')+Po([q(0, 0), q(1, 0), q(1, 1), q(0, 1)], '#f0876c')+Po([q(0, 0), q(1, 0), q(1, .5), q(0, .42)], VE)+Li(q(.5, 0), q(.5, 1), '#0b0405', 7)+Li(q(0, .5), q(1, .5), '#0b0405', 7)
    G = [P(L_, 0, ZB), P(L_, KN, ZB), P(AX_, HA, ZB), P(R_, KN, ZB), P(R_, 0, ZB)]; w = ''; x = L_; i = 0
    while x < R_: w += Po([(x, 0, ZB), (x+.24, 0, ZB), (x+.24, HA, ZB), (x, HA, ZB)], ('#5a1c11', '#641f13', '#521910')[i % 3])+Li((x, 0, ZB), (x, HA, ZB), '#2a0c08', 2.5); x += .24; i += 1
    for _ in range(40): w += el(*P(r.uniform(L_, R_), r.uniform(.2, 3.8), ZB), 4, 2.4, '#3a120c')
    a, b = P(-.1, 2.2, ZB); s += clip(poly(G), w+lueur(a-60, b-60, 120, 120, 360, 'gR', .85))+Po([(L_, 0, ZB), (R_, 0, ZB), (R_, .12, ZB), (L_, .12, ZB)], '#1a0705')+tr(poly(G), '#1a0705', 8)
    for i in range(24):
        a, b = mix(L_, R_, i/24), mix(L_, R_, (i+1)/24); s += Po([(a, 0, ZB), (b, 0, ZB), (b, 0, 1.), (a, 0, 1.)], r.choice(('#47150d', '#51190f', '#3f120b', '#5a1d12'))); z = ZB-r.uniform(.2, 1.2)
        while z > 1.4: s += Li((a, 0, z), (b, 0, z), '#210906', 2+3/z); z -= r.uniform(.9, 1.6)
        s += Li((a, 0, ZB), (a, 0, 1.), '#210906', 2.5)
    for x0, x1, z0, z1, c in ((-1.75, .85, 5.6, 3.5, '#7a1c0e'), (-1.62, .72, 5.48, 3.62, '#96230f'), (-1.40, .50, 5.3, 3.8, '#7a1c0e')): s += Po([(x0, 0, z0), (x1, 0, z0), (x1, 0, z1), (x0, 0, z1)], c)
    for k in range(9): c = -1.30+.21*k; s += ''.join(Po([(c, 0, z), (c+.07, 0, z-.06), (c, 0, z-.12), (c-.07, 0, z-.06)], '#d98a72') for z in (5.42, 3.76))
    # la porte, un manteau pendu, une malle et des livres
    s += Po([(-.62, 0, 6.98), (.42, 0, 6.98), (.42, 2.12, 6.98), (-.62, 2.12, 6.98)], '#1a0705')+Po([(-.54, 0, 6.97), (.34, 0, 6.97), (.34, 2.04, 6.97), (-.54, 2.04, 6.97)], '#7a2415')
    s += ''.join(Po([(x0, y0, 6.96), (x1, y0, 6.96), (x1, y1, 6.96), (x0, y1, 6.96)], '#5a1c11') for y0, y1 in ((.18, .92), (1.06, 1.88)) for x0, x1 in ((-.44, -.14), (-.06, .24)))+el(*P(.26, 1.0, 6.95), 6, 6, '#e7c4b0')
    a, b = P(1.35, 1.85, 6.95); s += p(cadre(a-60, b-6, 120, 10), '#0b0405')+p(f'M{a-26:.0f} {b:.0f}C{a-44:.0f} {b+40:.0f} {a-40:.0f} {b+120:.0f} {a-46:.0f} {b+168:.0f}H{a+34:.0f}C{a+36:.0f} {b+100:.0f} {a+30:.0f} {b+40:.0f} {a+4:.0f} {b:.0f}Z', '#160604')
    s += bloc(-2.5, -1.6, 0, .6, 6.2, 6.9, '#2a0d08', '#160604', '#6a2417'); y = .6
    for w, h, c in ((.55, .09, '#96230f'), (.50, .07, '#c9a48f'), (.52, .10, '#5c2015')): s += bloc(-2.4, -2.4+w, y, y+h, 6.3, 6.7, c, '#160604', '#7a2a1c'); y += h
    y, z = 2.72, 6.97; w = (HA-y)/(HA-KN); a, b = AX_-w*(AX_-L_), AX_+w*(R_-AX_); return s+Po([(a, y, z), (b, y, z), (b, y+.20, z), (a, y+.20, z)], '#1a0705')+Li((a, y, z), (b, y, z), '#9a331d', 3)
def pied_du_lit():
    s = p('M790 1400L812 1190Q950 1150 1120 1160V1400Z', '#f0cdbd')+p('M790 1400L800 1330Q930 1290 1120 1306V1400Z', '#96230f')+tr('M770 1130H1120M770 1290H1120', '#0b0608', 18)+tr('M770 1123H1120', '#5c2a22', 4)
    return s+''.join(tr(f'M{x} 1130V1400', '#0b0608', 12) for x in range(840, 1120, 78))+p(cadre(752, 1080, 30, 400), '#0b0608')+el(767, 1066, 26, 26, '#0b0608')
XV, ZV = -.42, 3.55; _a = P(XV, 0, ZV); KV = F_*1.76/400/ZV
LUI18 = (_a[0]-38*KV, _a[1], KV)                                # où est Winston dans cette image : pied x, y, échelle
@functools.lru_cache(1)
def _fonds():
    from shapely import affinity as af; from shapely.ops import unary_union as uu
    e = lambda G, k, x: af.translate(af.scale(G, k, k, origin=(0, 0)), x, 0); o = uu([e(LUI_, KW, -38), e(uu([CRANE, CHEV]), KW, -38), e(uu([ELLE_, CARRE]), KJ, 44)]).buffer(1)
    b = piece(); return b, virer(b)+p(cadre(-60, -60, 1200, 1500), TC, op=.20), D(o)
def vue(t, k=1.):
    """k : 0, la pièce rouge, telle qu'on la voit dans la pupille ; 1, le rond de lumière est sur eux et leur ombre monte jusqu'au toit."""
    b, v, o = _fonds(); cx, cy, R = 540, 690, 470; s = b+p(cadre(-60, -60, 1200, 1500), '#f0876c', op=round(.18*(1-k), 3)); x, y = _a
    if k > 0:
        r_ = R*(.55+.45*k); s += p(cadre(-60, -60, 1200, 1500), '#080405', op=round(.45*k, 3))+g('', clip(rond(cx, cy, r_+34), v+p(cadre(-60, -60, 1200, 1500), '#0a2b30', op=.45))+clip(rond(cx, cy, r_), v+g(f'translate({x:.1f} {y-130*k:.1f}) scale({KV*mix(1.05, 1.42, k):.4f})', p(o, '#06181b', op=.82))), round(min(1, 1.6*k), 3))
    c = teinte('#fbd3c4', PA, k); d = 1+.003*S(2*t); duo = g('translate(44 0)', julia_face(c)+lisere_julia(c))+g('translate(-38 0)', winston_face()+lisere(c, -1))
    return s+(p(poly([(x-90*KV, y-4), (x+90*KV, y-4), (x+200*KV, 1420), (x-200*KV, 1420)]), '#120504', op=round(.6*(1-k), 3)) if k < 1 else '')+g(f'translate({x:.1f} {y:.1f}) scale({KV:.4f} {KV*d:.5f})', duo)+pied_du_lit()+p(cadre(-60, -60, 1200, 1500), 'url(#bord16)', op=.72)
