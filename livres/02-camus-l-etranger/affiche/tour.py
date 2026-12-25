"""Se retourner pour de vrai : la tête mène, le buste suit, les pieds se lèvent et se posent l'un après l'autre. Le corps garde son épaisseur, on le voit passer de face.
lui(t, p, …), elle(t, p, …) : p de 0 (profil droit) à 1 (profil gauche) ; mêmes unités et mêmes extrémités que homme() et femme()."""
from pilotes import *
from affiche import _f
import importlib.util
from pathlib import Path
from corps import pli
_s = importlib.util.spec_from_file_location('marche_commune', Path(__file__).resolve().parents[3]/'outils/marche.py'); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
demi_tour = _m.demi_tour


def angles(p):
    """Tête, buste, pied droit, pied gauche (0 = profil gauche, 180 = profil droit) et hauteur des pieds."""
    T, A, B, LA, LB = demi_tour(p); q = _f(0, .72, p); return math.pi*(1-q*q*(3-2*q)), math.pi-T, math.pi-A, math.pi-B, 4.6*LA, 4.6*LB


def tourner(P, F, a):
    """Un contour de profil P et le même vu de face F (symétrique), tournés de a."""
    c, s, k = C(a)*abs(C(a)), S(a)**2, 1 if C(a) >= 0 else -1; return [(u[0]*c+v[0]*s*k, mix(u[1], v[1], s), *u[2:]) for u, v in zip(P, F)]


def bras3(e, k, m, manche, peau, ourlet, main=True, sens=1):
    q = p(lisse([os2(k, 19, m, 12), os2(e, 24, k, 20)], 4), peau)+(main_(m, -math.degrees(math.atan2(m[0]-k[0], m[1]-k[1])), peau, .92, sens) if main else '')
    v = .80; h = (mix(e[0], k[0], v), mix(e[1], k[1], v)); d = math.hypot(k[0]-e[0], k[1]-e[1]); nx, ny = -(k[1]-e[1])/d, (k[0]-e[0])/d
    q += p(poly([(e[0]+30*nx, e[1]+30*ny), (h[0]+30*nx, h[1]+30*ny), (h[0]-30*nx, h[1]-30*ny), (e[0]-30*nx, e[1]-30*ny)]), manche)+el(e[0], e[1], 30, 30, manche)
    return q+(tr(f'M{h[0]+27*nx:.1f} {h[1]+27*ny:.1f}L{h[0]-27*nx:.1f} {h[1]-27*ny:.1f}', ourlet, 6) if ourlet else '')


def les_bras(a, E, avant, arriere, couleur, sombre, peau, ourlet, large, main=True):
    """avant, arriere : mains (repère du profil gauche) du bras le plus proche, au début et à la fin ; rend (bras du fond, bras de devant)."""
    u = a/math.pi; c, s = C(a), S(a); R = []
    for cote, (m1, m0) in ((1, (arriere[0], avant[1])), (-1, (avant[0], arriere[1]))):         # bras gauche, bras droit : main au début (profil droit), à la fin (profil gauche)
        m = (mix(m0[0], m1[0], u), mix(m0[1], m1[1], u)); k = pli(E, m, 124, 116, -1); P = lambda q, l: (q[0]*c+cote*l*s, q[1])
        pres = cote*c > 0; o = _f(-.35, .35, cote*c); R.append((pres, bras3(P(E, large), P(k, large+16), P(m, large+10), teinte(sombre, couleur, o), peau, ourlet if pres else None, main, 1 if c > 0 else -1)))
    return ''.join(q for pr, q in R if not pr), ''.join(q for pr, q in R if pr)


def les_jambes(J, H, a, pieds, haut, r, c, sem, ecart=17):
    """J : genoux et chevilles du profil. Le bassin tourne avec le buste, chaque pied à son heure."""
    F = []
    for (G_, A_, d_), cote, ap, h in zip(J, (1, -1), pieds, haut):
        am = (a+ap)/2; hx = cote*ecart*S(a)*.8; kx, ky = G_[0]*C(am)+cote*ecart*S(am), G_[1]-H-.55*h; ax, ay = A_[0]*C(ap)+cote*ecart*S(ap), A_[1]-H-h; kx -= C(am)*.45*h
        F += [os2((hx, -H), r[0], (kx, ky), r[1])] if r[0] else []
        F += [os2((kx, ky), r[1], (ax, ay), r[2])]; cs, s_ = C(d_), S(d_); w = [(-(x*cs+y*s_)*C(ap), -x*s_+y*cs) for x, y in sem]
        f = Polygon(w).buffer(0) if abs(C(ap)) > .02 else Polygon(); b = max(y for _, y in w); l = r[2]*mix(.7, 1.0, abs(S(ap)))
        F += [Polygon([(ax+x, ay+y) for x, y in f.convex_hull.exterior.coords]) if abs(C(ap)) < .35 and not f.is_empty else Polygon([(ax+x, ay+y) for x, y in f.exterior.coords]) if not f.is_empty else f, Polygon([(ax-l*.8, ay-14), (ax+l*.8, ay-14), (ax+l, ay+b-6), (ax+l*.86, ay+b), (ax-l*.86, ay+b), (ax-l, ay+b-6)])]
    return p(lisse([f for f in F if not f.is_empty], 5), c)


SEM = lissage([(-20, 34, 1), (-24, 14), (-20, -18, 1), (26, -18, 1), (34, 8), (66, 17), (74, 28), (72, 34, 1)], 6)
SEMF = [(-16, 34), (-18, 6), (14, -8), (30, 14), (58, 24), (60, 34)]
TETE_F = [(0, -58), (-23, -52), (-37, -34), (-43, -12), (-44, 4), (-43, 13), (-40, 25), (-33, 40), (-24, 50), (-19, 56), (-18, 62, 1), (-22, 104, 1), (22, 104, 1), (24, 50), (42, 16), (44, -12), (30, -48)]
CHEV_F = [(0, -61), (-27, -55), (-46, -30, 1), (-22, -35), (0, -37), (24, -35), (46, -30, 1), (47, -29), (48, -28, 1), (47, -32), (42, -42), (28, -54)]
BUSTE = [(-20, -606, 1), (-46, -566), (-60, -506), (-54, -424), (-49, -350, 1), (50, -350, 1), (57, -430), (62, -520), (52, -578), (40, -604, 1)]
BUSTE_F = [(-26, -606, 1), (-66, -582), (-70, -506), (-60, -424), (-52, -350, 1), (52, -350, 1), (60, -424), (70, -506), (66, -582), (26, -606, 1)]
DOS = [(40, -604, 1), (52, -578), (62, -520), (57, -430), (50, -350, 1), (16, -350, 1), (32, -440), (28, -530)]
DOS_F = [(34, -604, 1), (66, -578), (70, -520), (60, -430), (52, -350, 1), (51, -350, 1), (59, -440), (68, -530)]
COL, COL_F = [(-22, -612), (40, -610), (44, -590), (-2, -580), (-26, -560), (-40, -584)], [(-27, -611), (27, -611), (38, -588), (20, -566), (0, -580), (-38, -588)]
CEINT, CEINT_F = [(-51, -362), (52, -362), (52, -345), (-51, -345)], [(-54, -362), (54, -362), (54, -345), (-54, -345)]


def lui(t, pr, c, avant, arriere, vide=None, tete=0):
    """c : allure debout (H, jambes, …). avant, arriere : ((x, y) au début, (x, y) à la fin) pour la main la plus proche et l'autre."""
    n, b, f = (vide,)*3 if vide else (INK, BL, BF); at, a, a1, a2, l1, l2 = angles(pr); H, J = c[0], c[1]; v = H-346; so = 2.4*S(2.4*t)
    dos, dev = les_bras(a, (4, -552), avant, arriere, b, f, n, None if vide else BF, 72)
    s = les_jambes([J[0], J[1]], H, a, (a1, a2), (l1, l2), (42, 34, 26), n, SEM)
    o = L_(tourner(TETE, TETE_F, at), n)+('' if vide else L_(tourner(CHEVEUX, CHEV_F, at), '#1b2f52')); o = g(f'rotate({tete:.2f} 10 -596)', g(f'translate(0 -664)', o))
    bas = [Polygon([q[:2] for q in tourner([(x, y) for x, y in ((-47, -372), (47, -372), (54, -318), (40, -270), (-36, -270), (-50, -318))], [(-52, -372), (52, -372), (56, -318), (48, -262), (-48, -262), (-56, -318)], a)])]
    s = p(lisse(bas, 6), n)+s; o += L_(tourner(BUSTE, BUSTE_F, a), b)
    if not vide:
        o += L_(tourner(DOS, DOS_F, a), f)+p(poly(tourner(CEINT, CEINT_F, a)), INK)+p(poly(tourner(COL, COL_F, a)), PAP)
        bx = -42*C(a); o += p(f'M{bx-8:.1f} -360H{bx+8:.1f}V-347H{bx-8:.1f}Z', JA)
    T_ = f'translate(0 {-v-so:.1f})'; return g(T_, dos)+g(f'translate(0 {-v:.1f})', '')+s+g(T_, o+dev)


F_TETE = [(4, -60), (-26, -54), (-41, -34), (-38, -8), (-53, 11, 1), (-42, 18), (-45, 29), (-40, 35), (-41, 48), (-24, 58), (-4, 50), (0, 66, 1), (0, 104, 1), (28, 104, 1), (28, 44), (46, 14), (50, -24), (32, -54)]
F_TETE_F = [(0, -60), (-26, -54), (-41, -34), (-44, -10), (-43, 8, 1), (-41, 18), (-38, 28), (-34, 36), (-28, 46), (-18, 54), (-14, 58), (-14, 66, 1), (-16, 104, 1), (16, 104, 1), (18, 54), (42, 14), (43, -20), (28, -53)]
F_CHEV = [(4, -62), (-28, -56), (-43, -34, 1), (-10, -36), (8, -14), (16, 26), (36, 36), (48, 12), (52, -24), (34, -56)]
F_CHEV_F = [(0, -62), (-30, -55), (-47, -28, 1), (-24, -36), (0, -39), (24, -36), (44, -30), (47, -27), (47, -31), (30, -55)]
ROBE = [(-18, -590, 1), (-46, -540), (-52, -480), (-36, -412, 1), (-70, -300), (-88, -196, 1), (0, -184), (92, -200, 1), (66, -310), (38, -412, 1), (46, -490), (40, -556), (24, -590, 1)]
ROBE_F = [(-26, -590, 1), (-56, -560), (-56, -480), (-40, -412, 1), (-72, -300), (-92, -198, 1), (0, -184), (92, -198, 1), (72, -300), (40, -412, 1), (56, -480), (56, -560), (26, -590, 1)]
R_DOS = [(24, -590, 1), (40, -556), (46, -490), (38, -412, 1), (66, -310), (92, -200, 1), (50, -190, 1), (30, -320), (14, -420), (22, -500)]
R_DOS_F = [(26, -590, 1), (56, -556), (56, -490), (40, -412, 1), (72, -310), (92, -200, 1), (90, -199, 1), (71, -310), (39, -414), (55, -500)]


def elle(t, pr, c, avant, arriere, vide=None, tete=0, robe=('#fffaf0', '#e0d2ad')):
    n, r, f = (vide,)*3 if vide else (INK, *robe); at, a, a1, a2, l1, l2 = angles(pr); H, J = c[0], c[1]; v = H-346; b = 8*S(1.8*t)
    dos, dev = les_bras(a, (2, -528), avant, arriere, r, f, n, None if vide else f, 66)
    s = les_jambes([J[0], J[1]], H, a, (a1, a2), (l1, l2), (0, 21, 13), n, SEMF, 15); pan = lambda P: [(x+(b if abs(x) > 85 else 0), *q) for x, *q in P]
    o = L_(tourner(pan(ROBE), pan(ROBE_F), a), r)
    if not vide: o += p(poly(tourner([(-38, -420), (40, -420), (40, -404), (-40, -404)], [(-42, -420), (42, -420), (42, -404), (-42, -404)], a)), INK)+L_(tourner(R_DOS, R_DOS_F, a), f)
    hc = n if vide else '#3a2a1c'; h = el(56*C(at), -30, 25, 27, hc)+L_(tourner(F_TETE, F_TETE_F, at), n)+('' if vide else L_(tourner(F_CHEV, F_CHEV_F, at), hc)+(el(56*C(at), -30, 25, 27, hc) if abs(C(at)) > .75 else '')+(tr(f'M{34*C(at):.1f} -44Q{40*C(at):.1f} -28 {36*C(at):.1f} -12', r, 9*abs(C(at))) if abs(C(at)) > .5 else ''))
    return s+g(f'translate(0 {-v:.1f})', dos+o+g(f'rotate({tete:.2f} 8 -580)', g('translate(0 -640)', h))+dev)


if __name__ == '__main__':
    import sys, cv2
    from affiche import image
    import lot9 as L9
    c = L9.moi9.__globals__['lui9'](22.0)[1]; e = L9.MA9.corps(23.4); s = fond(JA); H = c
    for i in range(9):
        q = i/8; x = 75+i*116
        s += g(f'translate({x} 600) scale(.62)', lui(1, q, c, (c[3], c[3]), (c[2], c[2]))); s += g(f'translate({x} 1200) scale(.62)', elle(1, q, e, ((-10, -330),)*2, ((16, -330),)*2))
    cv2.imwrite('/tmp/tour.png', cv2.cvtColor(image(s), 4))
