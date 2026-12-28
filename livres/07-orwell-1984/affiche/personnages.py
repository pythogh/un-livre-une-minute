"""Livre 7 · Winston et Julia, un seul dessin pour tout l'épisode (choisi par l'artiste le 28 décembre 2026).
Des silhouettes noires d'un seul tenant, un signe chacun : lui, ses cheveux clairs en bataille ; elle, son carré ondulé et son ruban rouge. Bras épais, le long du corps, mains dans les poches ; elle, bras croisés devant. Ni vide en « O » contre le corps, ni couture."""
import math
from affiche import *
from shapely.geometry import Point, Polygon, box
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
from shapely import affinity
NO, PA, TF, TC, VE = '#14171f', '#eef0ea', '#1f7f84', '#a9dcda', '#d8371f'
CORPS, MANCHE = '#0b0d13', '#262d3b'
def F(L, n=9): return Polygon([q[:2] for q in lissage([tuple(q) for q in L], n)]).buffer(0)
def D(G):
    d = ''
    for h in getattr(G, 'geoms', [G]):
        if h.geom_type != 'Polygon' or h.area <= 3: continue
        h = orient(h); d += poly(list(h.exterior.coords)[:-1])+''.join(poly(list(i.coords)[:-1]) for i in h.interiors)
    return d
def capsule(P): return unary_union([unary_union([Point(xa, ya).buffer(ra), Point(xb, yb).buffer(rb)]).convex_hull for (xa, ya, ra), (xb, yb, rb) in zip(P, P[1:])])
def filet(G, dx, dy, zone): return D(G.difference(affinity.translate(G, dx, dy)).intersection(zone))
KW, KJ = 400/410, .97                                           # lui : 400 de haut ; elle : 385

# ------------------------------------------------------------ lui
_v = F([(-13, -340), (-24, -332), (-44, -322), (-60, -308), (-67, -286), (-71, -254), (-75, -226), (-74, -206), (-66, -192), (-59, -184), (-60, -164, 1), (-28, -160), (4, -159), (32, -161), (58, -165, 1), (57, -185), (65, -194), (72, -208), (72, -228), (68, -256), (64, -287), (57, -309), (41, -323), (22, -333), (13, -340)])
_j = F([(-50, -176, 1), (-50, -120), (-47, -60), (-43, -16), (-52, -7), (-54, 0, 1), (-12, 0, 1), (-11, -14), (-9, -70), (-1, -136, 1), (8, -72), (11, -15), (13, 0, 1), (53, 0, 1), (51, -7), (42, -16), (45, -60), (48, -120), (48, -176, 1)])
VESTE = unary_union([_v, capsule([(0, -330, 12), (1, -352, 10.5)])]); LUI_ = unary_union([VESTE, _j])
_plis = tr('M-49 -276C-52 -250 -54 -224 -50 -200M47 -276C50 -250 52 -224 48 -200', MANCHE, 2.6)
CRANE = unary_union([F([(-23, -372), (-22, -392), (0, -402), (22, -392), (23, -372), (16, -350), (0, -343), (-16, -350)]), F([(-24, -376), (-30, -378), (-29, -366), (-24, -360)]), F([(24, -376), (30, -378), (29, -366), (24, -360)])])
CHEV = F([(-22, -349), (-27, -363), (-28, -379), (-23, -394), (-10, -404), (3, -404), (12, -416, 1), (15, -404), (28, -405, 1), (26, -394), (33, -383, 1), (28, -374), (26, -360), (20, -348), (15, -337, 1), (8, -343), (2, -334, 1), (-4, -342), (-11, -335, 1), (-17, -343)], 6)
FRANGE = F([(-27, -360, 1), (-29, -380), (-23, -396), (-10, -405), (3, -404), (12, -416, 1), (15, -404), (28, -404, 1), (26, -393), (30, -380), (27, -360, 1), (22, -378), (14, -387), (4, -376), (-8, -370), (-20, -376)], 6)
PENCHE = 4
def tete(c=CORPS, cheveux=PA):
    s = p(D(CRANE), c)+p(D(CHEV), cheveux)
    return s+(p(D(CHEV.difference(affinity.translate(CHEV, 8, -1))), '#aeb6ab')+''.join(tr(q, '#9aa297', 1.9) for q in ('M8 -402C-6 -396 -17 -384 -19 -364', 'M12 -400C2 -388 -4 -374 -3 -354', 'M16 -398C18 -386 16 -372 12 -356')) if cheveux == PA else '')
def noeud(t=0):
    """Le ruban de Julia, noué au poignet ; il flotte un peu. Dans le repère de lui, 400 de haut, avant scale(.9 1)."""
    a, b = 7*math.sin(3*t), 9*math.sin(3*t-1)
    return p('M57 -190L88 -194L89 -172L57 -170Z', VE)+p(f'M74 -176C96 -154 {80+a:.1f} -126 {98+b:.1f} -96L{84+b:.1f} -102L{76+b:.1f} -88C{66+a:.1f} -122 78 -144 64 -172Z', VE)+tr(f'M66 -182L82 -184M76 -168C90 -150 {76+a:.1f} -128 {88+b:.1f} -104', '#f0644a', 2.5)
def winston(ruban=False, c=NO, cheveux=PA):
    """De dos, les mains dans les poches. Pieds en (0, 0), 400 de haut. ruban : celui de Julia, à son poignet. c, cheveux : pour l'assombrir ou le passer dans la lumière."""
    k = CORPS if c == NO else c; s = p(D(LUI_), k)+(_plis if c == NO else '')+g(f'rotate({PENCHE} 0 -340)', tete(k, cheveux))
    return g(f'scale({KW:.4f})', s)+(g('scale(.9 1)', noeud(0 if ruban is True else ruban)) if ruban is not False else '')
def winston_face(k=0, lum=TC):
    """De face, à contre-jour : pas de traits. k : il baisse la tête."""
    return g(f'scale({KW:.4f})', p(D(LUI_), CORPS)+_plis+g(f'translate(0 {10*k:.1f}) rotate({3*k-3:.1f} 0 -340)', p(D(CRANE), CORPS)+p(D(FRANGE), PA)))
_z = lambda sg: box(-6, -340, 200, -4) if sg > 0 else box(-200, -340, 6, -4)
_f = {sg: filet(affinity.scale(LUI_, KW, KW, origin=(0, 0)), -3.2*sg, 1.5, _z(sg)) for sg in (-1, 1)}
def lisere(c=TC, cote=-1): return p(_f[-1 if cote < 0 else 1], c)
_o = affinity.scale(unary_union([LUI_, affinity.rotate(unary_union([CRANE, CHEV]), PENCHE, origin=(0, -340))]), KW, KW, origin=(0, 0)); OMBRE_LUI = D(_o.buffer(2).buffer(-2))
def winston_marche(a, c=NO, cheveux=PA, ruban=False, t=0., extra=''):
    """Il s'éloigne : les deux jambes se lèvent tour à tour, le corps suit. a : phase du pas."""
    k = CORPS if c == NO else c; s = ''; S = math.sin
    for sg in (-1, 1):
        l = max(0, S(a+(0 if sg > 0 else math.pi))); y = -26*l; s += p(poly(lissage([(sg*3, -170, 1), (sg*50, -170, 1), (sg*49, -80), (sg*45, -12+y, 1), (sg*52, y, 1), (sg*11, y, 1), (sg*8, -70)], 6)), k)
    b = 5*abs(S(a)); w = 2.2*S(a); q = p(D(VESTE), k)+(_plis if c == NO else '')+g(f'rotate({PENCHE} 0 -340)', tete(k, cheveux))
    return g(f'scale({KW:.4f})', s)+g(f'translate({w:.1f} {-b:.1f}) rotate({w*.5:.2f} 0 -160)', g(f'scale({KW:.4f})', q)+(g('scale(.9 1)', noeud(t)) if ruban is not False else '')+extra)
def buste_lui(filets=(TU_:='#35b3b5', TF)):
    """De près, de dos, assis à sa table : le même, agrandi. Le bas de l'image est en (0, 0)."""
    z = 3.3; return g(f'translate(0 303) scale({z})', winston()+p(_f[-1], filets[0])+p(_f[1], filets[1]))

# ------------------------------------------------------------ elle
_vj = F([(-9, -318), (-14, -306), (-32, -299), (-46, -287), (-53, -266), (-58, -240), (-55, -226), (-43, -219), (-31, -214), (-37, -194), (-49, -145), (-61, -92, 1), (-30, -85), (4, -84), (36, -86), (63, -94, 1), (52, -145), (39, -194), (32, -214), (45, -219), (57, -227), (60, -241), (54, -267), (47, -288), (33, -300), (14, -306), (9, -318)])
_jj = unary_union([F([(-27, -95, 1), (-25, -50), (-21, -14), (-28, -5), (-29, 0, 1), (-4, 0, 1), (-5, -16), (-4, -52), (-2, -95, 1)]), F([(7, -95, 1), (8, -50), (10, -16), (8, 0, 1), (34, 0, 1), (32, -6), (25, -14), (29, -50), (32, -95, 1)])])
ELLE_ = unary_union([_vj, _jj, Polygon([(-25, -328), (25, -328), (33, -296), (-33, -296)])])      # la nuque, cachée sous les cheveux : pas de jour entre le carré et les épaules
CARRE = F([(0, -396), (-18, -392), (-31, -380), (-37, -362), (-38, -344), (-43, -328), (-42, -314), (-34, -308, 1), (-27, -315), (-19, -305, 1), (-10, -314), (0, -303, 1), (10, -313), (19, -305, 1), (27, -314), (37, -309, 1), (44, -318), (43, -334), (37, -348), (36, -366), (29, -383), (17, -393)])
_MECHES = [D(F(m, 6).intersection(CARRE)) for m in ([(4, -390), (16, -372), (18, -346), (14, -322), (20, -318), (27, -342), (24, -370), (12, -388)], [(-6, -388), (-20, -368), (-22, -344), (-28, -324), (-22, -322), (-14, -344), (-12, -368)])]
def carre(lum=None, cote=1):
    """Son carré ondulé, en deux tons."""
    s = p(D(CARRE), '#241014')+p(D(CARRE.intersection(affinity.translate(CARRE, 11, -4))), '#3a171c')+''.join(p(m, '#54232a') for m in _MECHES)
    return s+(p(filet(CARRE, -2.8*cote, 1.4, box(6, -420, 120, -250) if cote > 0 else box(-120, -420, -6, -250)), lum) if lum else '')
_RUB = p('M-31 -224Q0 -214 32 -225L32 -209Q0 -198 -31 -209Z', VE)+p('M-6 -208C-14 -186 -6 -166 -20 -138L-10 -142L-6 -130C4 -156 2 -182 6 -206Z', '#b52c19')+p('M-2 -210C10 -186 6 -164 20 -128L25 -141L35 -138C24 -164 24 -188 10 -211Z', VE)+p('M-7 -221L8 -223L10 -204L-5 -203Z', '#ea5236')
CEINT = g(f'scale({KJ})', _RUB)
_mj = tr('M-35 -282C-38 -262 -40 -244 -36 -230M36 -282C39 -262 41 -244 37 -230', MANCHE, 2.4)
def julia(ceinture=True, t=0, bras=0., lum=None):
    """De dos, les bras croisés devant elle. Pieds en (0, 0), 385 de haut."""
    return g(f'scale({KJ})', p(D(ELLE_), CORPS)+_mj+(_RUB if ceinture else '')+g(f'rotate({.7*math.sin(1.7*t):.2f} 0 -318)', carre(lum)))
_fj = {sg: filet(affinity.scale(ELLE_, KJ, KJ, origin=(0, 0)), -3.2*sg, 1.5, box(-2, -297, 200, -4) if sg > 0 else box(-200, -297, 2, -4)) for sg in (-1, 1)}
def lisere_julia(c=TC, cote=1): return p(_fj[-1 if cote < 0 else 1], c)
def buste_julia(lum='#f7a78f'):
    """De près, de dos. Le bas de l'image est en (0, 0)."""
    z = 3.2; return g(f'translate(0 262) scale({z})', julia(lum=lum)+lisere_julia(lum))
def julia_face(lum=None):
    """De face, à contre-jour : le carré encadre un visage dans l'ombre, sans traits ; la raie sur le côté."""
    v = F([(-24, -362), (-10, -372), (14, -372), (25, -358), (24, -338), (14, -320), (0, -311), (-14, -320), (-24, -338)])
    m = [F(q, 6) for q in ([(10, -396), (-14, -394), (-33, -376), (-39, -350), (-41, -326), (-37, -312), (-24, -318), (-24, -340), (-16, -360), (2, -374), (12, -388)], [(10, -396), (26, -388), (36, -368), (39, -344), (43, -326), (37, -311), (25, -318), (26, -340), (22, -362), (12, -378)])]
    return g(f'scale({KJ})', p(D(CARRE), '#241014')+p(D(ELLE_), CORPS)+_mj+_RUB+p(D(v), CORPS)+p(D(m[0]), '#3a171c')+p(D(m[1]), '#54232a')+(p(filet(unary_union([CARRE, m[1]]), -2.8, 1.4, box(28, -400, 120, -318)), lum) if lum else ''))
