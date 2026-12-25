"""Livre 05 : palette et dessins uniques de l'épisode (tête de rhinocéros, rhinocéros entier, bustes, façade).
Le jaune, c'est la rhinocérite ; le rouge, ce qui résiste. Le troupeau regarde et marche vers la droite, Bérenger vers la gauche."""
import math, random
from functools import lru_cache
from affiche import *
from affiche import _f
S, C, PI = math.sin, math.cos, math.pi
RO, JA, CR, NO = '#b8321e', '#e3db1c', '#f5ecd9', '#221813'
RM, RF, RN = '#8f2415', '#651a10', '#3f130d'            # rouges à l'ombre, foncé, nuit
JO, JF, OL = '#c2b417', '#8f8412', '#5c560f'            # jaunes à l'ombre, foncé, olive
OM = '#d8c8a6'                                          # papier à l'ombre


MAT = []                                                              # les zones de papier de l'image en cours, en blanc : sans relief gravé (episode.py)


def lisse(pts, n=6): return poly(lissage(pts, n))
def carre(x, y, w, h): return f'M{x:.1f} {y:.1f}h{w:.1f}v{h:.1f}h{-w:.1f}Z'


# ------------------------------------------------------------ têtes : 180 de haut, origine au milieu de la base, regard à droite
# mêmes repères dans le même ordre : l'homme devient rhinocéros point par point
HOMME = [(-80, 0, 1), (-77, -34), (-50, -62), (-27, -78), (-30, -102), (-37, -128), (-33, -150), (-20, -167), (0, -174), (20, -168), (32, -152), (35, -138), (34, -130), (47, -114), (37, -108), (40, -101), (36, -94), (36, -84), (18, -76), (13, -64), (44, -50), (66, -26), (70, 0, 1)]
FEMME = [(-66, 0, 1), (-63, -36), (-40, -60), (-19, -78), (-26, -100), (-37, -124), (-36, -148), (-22, -167), (-1, -173), (18, -167), (29, -152), (32, -138), (31, -130), (43, -116), (33, -110), (37, -103), (32, -96), (31, -87), (13, -80), (8, -66), (32, -50), (54, -30), (56, 0, 1)]
RHINO = [(-104, 0, 1), (-110, -54), (-98, -104), (-74, -134), (-55, -142), (-60, -186), (-36, -178), (-24, -140), (-6, -133), (14, -122), (32, -113), (52, -113), (72, -110), (92, -97), (100, -78), (95, -58), (80, -47), (58, -42), (38, -34), (28, -20), (38, -12), (46, -5), (48, 0, 1)]


def corne(k=1, c=CR, o=OM, petite=True, traits=True):
    """Cornes posées sur le museau ; k : pousse, de 0 à 1. Courbées, jamais droites au sommet du crâne."""
    if k <= .02: return ''
    d = 'M46 -108C62 -116 78 -132 82 -196C104 -166 112 -128 96 -92Q70 -84 46 -108Z'
    s = p(d, c)
    if traits: s += clip(d, p('M82 -200C100 -166 96 -124 80 -88H130V-200Z', o)+tr('M50 -106Q74 -112 100 -100M62 -120Q80 -124 104 -116', JF, 3, .6))
    s = g(f'translate(74 -100) scale({mix(.35, 1, k):.3f} {k:.3f}) translate(-74 100)', s)
    if petite:
        q = max(0, k*1.5-.5); d = 'M8 -122C18 -128 24 -138 26 -160C40 -146 44 -128 40 -110Z'
        s = g(f'translate(24 -116) scale({mix(.35, 1, q):.3f} {q:.3f}) translate(-24 116)', p(d, c)+(clip(d, p('M26 -165C36 -146 34 -128 28 -108H50V-165Z', o)) if traits else ''))+s
    return s


def buste(k, base=HOMME, c=NO, oeil=None, respire=0):
    """Silhouette en contre-jour : k = 0 homme, 1 rhinocéros."""
    P = [(mix(a[0], b[0], k), mix(a[1], b[1], k)-respire*min(1, -a[1]/60))+(tuple(a[2:]) if len(a) > 2 else ()) for a, b in zip(base, RHINO)]
    s = g(f'translate({P[13][0]-92:.1f} {P[13][1]+97:.1f})', corne(rampe(.2, 1, k), c, c, traits=False))+p(lisse(P), c)
    if k > .7 and oeil: s += el(20, -88, 7, 5*rampe(.7, 1, k), oeil)
    return s


def tete(c=JA, o=JO, n=NO, corne_c=CR, corne_o=OM, clin=1, oreille=0, bouche=0, forme=None, petite=True):
    """La tête en couleur : un aplat, des plis noirs taillés, presque pas de trait. Lumière venant de la droite."""
    d = lisse(forme or RHINO); s = p('M-30 -140C-30 -168 -14 -184 -4 -188C4 -170 0 -148 -10 -132Z', n)
    s += p(d, c)
    s += clip(d, p('M-120 10V-160H-60C-100 -110 -96 -50 -84 10Z', n)+p('M110 -56C74 -40 48 -52 26 -60C34 -34 16 -18 22 10H110Z', o)
              + p('M-70 -140C-30 -100 -34 -50 -74 -6C-58 -56 -56 -96 -70 -140Z', n)                  # plis du cou, en croissants
              + p('M-34 -62C-14 -36 12 -30 44 -30C10 -18 -26 -26 -34 -62Z', n)
              + p('M48 -104C58 -82 74 -78 88 -84C74 -66 50 -74 48 -104Z', o))
    s += g(f'rotate({oreille:.1f} -44 -140)', p('M-58 -138C-62 -164 -58 -180 -52 -190C-38 -180 -28 -162 -28 -134Z', c)+p('M-50 -140C-53 -160 -51 -170 -48 -178C-40 -166 -37 -152 -38 -136Z', n))
    s += p(f'M-2 -98Q16 -112 36 -92Q24 {-92+10*clin:.1f} 12 {-91+8*clin:.1f}Q2 {-92+4*clin:.1f} -2 -98Z', n)+(el(18, -96, 3.4, 2.8*clin, CR) if clin > .3 else '')
    s += p('M84 -84q8 -6 9 4q-6 8 -10 3Z', n)+p(f'M97 -64C82 -66 68 -64 54 {-54+bouche*.3:.0f}C68 {-56+bouche:.0f} 84 {-56+bouche:.0f} 97 -64Z', n)
    return s+corne(1, corne_c, corne_o, petite=petite, traits=False)+clip('M46 -108C62 -116 78 -132 82 -196C104 -166 112 -128 96 -92Q70 -84 46 -108Z', p('M80 -205C86 -160 74 -126 40 -100L40 -205Z', corne_o))


# ------------------------------------------------------------ rhinocéros entier : 520 de haut, sol à 0, il avance vers la droite
CORPS_T = RHINO[1:19]+[(4, -8), (-40, 34, 1), (-100, 30, 1)]
def rhino(c=NO, cornes=None, tete_a=0, pas=0):
    """tete_a : la tête s'abaisse ; elle tourne autour du garrot."""
    corps = [(-405, -330), (-300, -396), (-150, -398), (0, -380), (110, -424), (200, -432), (262, -392), (300, -320), (322, -230), (306, -150), (290, -95), (292, -34), (312, 0, 1), (196, 0, 1), (204, -60), (186, -138), (90, -122), (-90, -112), (-176, -136), (-190, -76), (-176, 0, 1), (-296, 0, 1), (-292, -50), (-336, -110), (-392, -190), (-424, -262)]
    s = p('M150 -150L250 -160L232 -40L246 0H146L158 -50Z', c)+p('M-330 -190L-210 -160L-232 -60L-214 0H-318L-316 -60Z', c)
    s += p(lisse(corps), c)+p('M150 -420C230 -440 300 -420 340 -392L330 -300H200Z', c)+tr('M-412 -300C-452 -262 -440 -210 -452 -170', c, 13)+el(-453, -164, 11, 20, c)
    s += g(f'rotate({tete_a:.2f} 240 -330)', g('translate(372 -190) rotate(9) scale(1.5)', corne(1, cornes or c, cornes or c, traits=False)+p(lisse(CORPS_T), c)))
    return s


def patte(x, y, ph, c, k=1, n=None):
    """Une patte qui marche : (x, y) la hanche, ph la phase ; à l'appui il recule à vitesse constante (47 par radian), puis il se lève et revient devant."""
    u = (ph/PI) % 2; dx, lv = 74*(1-2*u if u < 1 else -C(PI*(u-1))), 52*max(0, -S(ph)); fx, fy = x+dx, -lv; gx, gy = x+dx*.45+18, (y+fy)*.52
    s = p(lisse([(x-62*k, y), (x+62*k, y), (gx+48*k, gy), (fx+44*k, fy-46), (fx+58*k, fy-6, 1), (fx-54*k, fy-6, 1), (fx-46*k, fy-50), (gx-50*k, gy)], 5), c)
    if n: s += ''.join(p(f'M{fx+a*k:.0f} {fy-6:.0f}q{12*k:.0f} -26 {24*k:.0f} 0Z', n) for a in (-14, 14, 38 if k < 1 else 34))
    return s


def rhino_c(t, pas, c=JA, o=JO, f=JF, n=NO, tete_a=0, clin=1, corne_c=CR, corne_o=OM, avec_tete=True):
    """Le rhinocéros en couleur, qui marche : 520 de haut, sol à 0, vers la droite. pas : phase en radians."""
    reb = 7*abs(S(pas)); s = patte(-205, -190, pas+PI, f)+patte(205, -170, pas+.5, f)
    b = tr(f'M-412 -300C-452 -262 {-440+16*S(3*t):.0f} -210 {-452+30*S(3*t):.0f} -170', c, 13)+el(f'{-453+32*S(3*t):.0f}', -164, 11, 20, n)
    tor = [(-405, -330), (-300, -396), (-150, -398), (0, -380), (110, -424), (200, -432), (270, -396), (312, -330), (326, -240), (300, -150), (190, -118), (60, -104), (-100, -104), (-230, -120), (-360, -160), (-424, -250)]
    te = g(f'rotate({tete_a+2*S(pas):.2f} 240 -330)', g('translate(372 -190) rotate(9) scale(1.5)', tete(c, o, n, corne_c=corne_c, corne_o=corne_o, clin=clin, forme=CORPS_T, oreille=6*S(4*t))))
    d = lisse(tor); b += (te if avec_tete else '')+p(d, c)+clip(d, p('M-460 -100V-190C-300 -130 100 -120 360 -190V-80H-460Z', o)+p('M150 -440C96 -360 100 -220 176 -110C140 -220 140 -340 190 -430Z', n)+p('M300 -410C250 -340 250 -220 300 -140C284 -220 286 -330 330 -390Z', n)
             + p('M-196 -400C-160 -330 -156 -270 -172 -206C-196 -262 -212 -330 -240 -400Z', n)+p('M-420 -300C-380 -260 -360 -220 -360 -170C-390 -210 -410 -250 -440 -280Z', o))
    return s+g(f'translate(0 {-reb:.1f})', b)+patte(-265, -200, pas, c, 1.08, n)+patte(150, -180, pas+PI+.5, c, 1.08, n)


EC, EO = '#ec7352', '#da5a3b'                                         # l'écharpe : un rouge plus clair, qui se détache des murs
def echarpe(t, vent=0):
    """L'écharpe rouge de Bérenger, sur le profil `HOMME` : un tour de cou et un pan. C'est son seul signe distinctif."""
    w = 3*S(2*t); s = p(f'M-2 -62C6 -44 {12+w:.0f} -20 {10+w:.0f} 14L{34+w:.0f} 12C{36+w:.0f} -16 28 -44 18 -64Z', EO, NO, 4)
    return s+p('M-31 -86C-18 -77 6 -75 20 -83C27 -76 27 -66 21 -60C4 -50 -20 -51 -36 -60C-40 -70 -37 -80 -31 -86Z', EC, NO, 4)+tr('M-32 -70C-16 -62 4 -62 20 -70', EO, 4)


def bras(points, largeurs, c=NO):
    from scene import membre
    return membre(points, largeurs, c)


POUS = teinte(RN, OM, .22)                                             # poussière


def souple(membres, c=NO, r=16):
    """Une seule silhouette sans joint visible. membres : [(points, demi-largeurs)…] ou contours tout faits ; les creux sont arrondis."""
    from shapely.geometry import MultiPoint, Point, Polygon
    from shapely.ops import unary_union
    F = []
    for m in membres:
        if len(m) == 2 and hasattr(m[0][0], '__len__') and not hasattr(m[1][0], '__len__'):
            for (a, b), (u, v) in zip(zip(m[0], m[0][1:]), zip(m[1], m[1][1:])): F.append(unary_union([Point(a).buffer(u), Point(b).buffer(v)]).convex_hull)
        else: F.append(Polygon([q[:2] for q in m]).buffer(0))
    U = unary_union(F).buffer(r).buffer(-2*r*.8).buffer(r*.6); G = [U] if U.geom_type == 'Polygon' else list(U.geoms)
    return p(''.join(poly(g_.exterior.coords[:-1])+''.join(poly(i.coords[:-1]) for i in g_.interiors) for g_ in G), c)


def verre3d(x, y, a=0, az=.24, k=1, niv=0., trait=None, vin=RO, vin2=RM, h=128, R=46, r=36):
    """Un vrai verre en volume. (x, y) : son centre ; a : inclinaison en degrés ; az : profondeur de l'axe, de -1 (on voit le fond) à 1 (on voit dedans)."""
    from shapely.geometry import MultiPoint
    A = math.radians(a); L = math.sqrt(max(0, 1-az*az)); dx, dy = S(A)*L, -C(A)*L; H_ = h/2
    def cercle(q, ray): cx, cy = dx*q*H_, dy*q*H_; return [(cx+ray*C(t)*C(A)-ray*abs(az)*S(t)*-S(A)*-1, cy+ray*C(t)*S(A)+ray*abs(az)*S(t)*C(A)) for t in [2*PI*i/28 for i in range(28)]]
    def tronc(q0, q1): f = lambda q: mix(r, R, (q+1)/2); return poly(list(MultiPoint(cercle(q0, f(q0))+cercle(q1, f(q1))).convex_hull.exterior.coords)[:-1])
    ha, bas = poly(cercle(1, R)), poly(cercle(-1, r)); co = tronc(-1, 1); s = p(co, CR, op=.26)
    def dans(q0, q1): f = lambda q: mix(r, R, (q+1)/2)-7; return poly(list(MultiPoint(cercle(q0, f(q0))+cercle(q1, f(q1))).convex_hull.exterior.coords)[:-1])
    if niv > .02:                                                     # le vin reste à l'intérieur des parois
        n = mix(-.80, .62, min(1, niv)); s += p(dans(-.80, n), vin)+clip(dans(-.80, n), g(f'rotate({a})', p(f'M{R*.2:.0f} -200H{R+20}V200H{R*.2:.0f}Z', vin2)))+(p(poly(cercle(n, mix(r, R, (n+1)/2)-7)), '#d8563c') if az > 0 else '')
    s += clip(co, g(f'rotate({a})', p(f'M{R*.50:.0f} -200h{R*.7:.0f}V200h{-R*.7:.0f}Z', OM, op=.30)))
    # un seul reflet, court, qui suit la paroi
    u0, u1 = (-R*.80*C(A)+dx*.55*H_, -R*.80*S(A)+dy*.55*H_), (-r*.98*C(A)+dx*-.25*H_, -r*.98*S(A)+dy*-.25*H_); s += tr(f'M{u0[0]:.1f} {u0[1]:.1f}L{u1[0]:.1f} {u1[1]:.1f}', '#fffaf0', 5, .85)
    s += tr(co, CR, 4)+(tr(ha, CR, 5) if az > 0 else '')+p(tronc(-1, -.88), CR, op=.85)
    if az < 0: s += p(bas, OM, op=.9)+tr(bas, CR, 4)
    if trait: s = tr(co, trait, 10)+(tr(ha, trait, 10) if az > 0 else '')+s
    return g(f'translate({x:.1f} {y:.1f}) scale({k:.3f})', s)


def trace(d, n=12):
    """Les points d'un tracé (M L H V C Q, absolus), un groupe par segment."""
    import re
    G, x, y = [], 0, 0
    for c, a in re.findall('([MLHVCQZ])([^MLHVCQZ]*)', d):
        v = [float(q) for q in re.findall(r'-?\d*\.?\d+', a)]
        if c == 'M': x, y = v[:2]; v = v[2:]; G.append([(x, y)]); c = 'L'
        while v:
            if c == 'L': P, v = [(x, y), (v[0], v[1])], v[2:]
            elif c == 'H': P, v = [(x, y), (v[0], y)], v[1:]
            elif c == 'V': P, v = [(x, y), (x, v[0])], v[1:]
            else: k = 6 if c == 'C' else 4; P, v = [(x, y)]+[(v[i], v[i+1]) for i in range(0, k, 2)], v[k:]
            q = []
            for i in range(1, n+1):
                u = i/n; w = 1-u; b = {2: (w, u), 3: (w*w, 2*w*u, u*u), 4: (w**3, 3*w*w*u, 3*w*u*u, u**3)}[len(P)]; q.append((sum(e*r[0] for e, r in zip(b, P)), sum(e*r[1] for e, r in zip(b, P))))
            G.append(q); x, y = q[-1]
    return G


def points(d, n=12): return [q for s_ in trace(d, n) for q in s_]


def egal(P, n=90):
    """n points à distances égales sur un contour fermé."""
    P = [q[:2] for q in P]; P = P+[P[0]]; d = np.concatenate([[0], np.cumsum([math.hypot(b[0]-a[0], b[1]-a[1]) for a, b in zip(P, P[1:])])]); t = np.linspace(0, d[-1], n, endpoint=False)
    return np.stack([np.interp(t, d, [q[0] for q in P]), np.interp(t, d, [q[1] for q in P])], 1)


def accorde(A, B):
    """Deux contours de même taille : fait tourner B pour que chaque point parte vers le plus proche."""
    a, b = A-A.mean(0), B-B.mean(0); a, b = a/np.abs(a).max(), b/np.abs(b).max(); m = None
    for C_, Bq in ((b, B), (b[::-1], B[::-1])):
        for i in range(len(b)):
            e = ((a-np.roll(C_, i, 0))**2).sum()
            if m is None or e < m[0]: m = (e, np.roll(Bq, i, 0))
    return m[1]


def prisme(P, ep, x, y, k, rx, ry, rz, c, nuit=RN):
    """Un morceau de bois en volume : le contour P (centré), d'épaisseur ep, tourné dans les trois axes (radians), éclairé d'en haut à gauche."""
    a, b, g_ = rx, ry, rz; Rx = np.array([[1, 0, 0], [0, C(a), -S(a)], [0, S(a), C(a)]]); Ry = np.array([[C(b), 0, S(b)], [0, 1, 0], [-S(b), 0, C(b)]]); Rz = np.array([[C(g_), -S(g_), 0], [S(g_), C(g_), 0], [0, 0, 1]]); R = Rz@Ry@Rx
    Q = np.array([(u, v) for u, v in P]); n = len(Q); H = [np.c_[Q, np.full(n, z)]@R.T for z in (ep/2, -ep/2)]; aire = sum(Q[i][0]*Q[(i+1) % n][1]-Q[(i+1) % n][0]*Q[i][1] for i in range(n))
    L = np.array([-.42, -.62, .66]); F = []
    def face(V, N):
        if N[2] <= .02: return
        m = max(0, float(N@L)); co = teinte(nuit, c, min(1, .30+.75*m)) if m < .93 else teinte(c, '#e88463', .35); F.append((V[:, 2].mean(), p(poly([(x+k*v[0], y+k*v[1]) for v in V]), co, co, .8)))
    face(H[0], R@np.array([0, 0, 1.])); face(H[1], R@np.array([0, 0, -1.])); som = [F.pop()] if F else []
    for i in range(n):
        j = (i+1) % n; e = Q[j]-Q[i]; l = math.hypot(*e)
        if l > .5: N = np.array([e[1], -e[0], 0])/l*(1 if aire > 0 else -1); face(np.array([H[0][i], H[0][j], H[1][j], H[1][i]]), R@N)
    return ''.join(f for _, f in sorted(F, key=lambda q: q[0]))+''.join(f for _, f in som)


def fondues(formes, r):
    """Plusieurs ombres qui se touchent se rejoignent comme deux gouttes : les creux entre elles s'arrondissent."""
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    U = unary_union([f if hasattr(f, 'buffer') else Polygon(f).buffer(0) for f in formes]); V = U.buffer(r).buffer(-r); G = [V] if V.geom_type == 'Polygon' else list(V.geoms)
    return ''.join(poly(q.exterior.coords[:-1])+''.join(poly(i.coords[:-1]) for i in q.interiors) for q in G if q.area > 4)


def ciel_rouge(y0=-10, y1=1400): return p(f'M-600 {y0}H1700V{y1}H-600Z', RO)


if __name__ == '__main__':
    import sys
    f = lambda q: fond(CR)+carreau(q)
    def essai(t):
        s = fond(RO)
        for i in range(5): s += g(f'translate({130+i*205} 230) scale(1)', buste(i/4, HOMME, NO, JA))
        for i in range(5): s += g(f'translate({130+i*205} 470) scale(1)', buste(i/4, FEMME, NO, JA))
        s += g('translate(230 860) scale(1.9)', tete())+g('translate(700 860) scale(1.9)', buste(1, HOMME, NO, JA))
        s += g('translate(500 1330) scale(.8)', rhino())
        return s
    rendre(essai, 'out/r-essai', 0, 1, instants=[0])
