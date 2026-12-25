"""Livre 8 · palette, caméra 3D et dessins uniques de l'épisode.
Dans le Centre et à Londres, les habitants n'ont pas d'ombre, seulement des reflets. Le rouge est réservé à la vanne."""
import math, random
import numpy as np
from affiche import *
S, C, PI = math.sin, math.cos, math.pi
VE, VC, VF, VN = '#80bcb0', '#bfdccf', '#3f8582', '#1c4a58'
BL, BF, BN, BC = '#2667aa', '#1a4880', '#122c55', '#6f9fc9'
PA, PC, PF, PN = '#eee0c6', '#fbf3e2', '#d3bd97', '#a98f6c'
NO, NN = '#16203a', '#0d1426'


def _pts(i, c, pas, r, a=22): return f'<pattern id="{i}" width="{pas}" height="{pas}" patternUnits="userSpaceOnUse" patternTransform="rotate({a})"><circle cx="{pas/2}" cy="{pas/2}" r="{r}" fill="{c}"/></pattern>'
def _hac(i, c, pas, e, a): return f'<pattern id="{i}" width="{pas}" height="{pas}" patternUnits="userSpaceOnUse" patternTransform="rotate({a})"><rect width="{e}" height="{pas}" fill="{c}"/></pattern>'
def _deg(i, a, b, x=0, y=1): return f'<linearGradient id="{i}" x1="0" y1="0" x2="{x}" y2="{y}"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
MOTIFS = '<defs>'+''.join(_pts(f'{n}{k}', c, 13, r) for n, c in (('n', NO), ('b', BF), ('v', VF), ('p', PC), ('f', PN)) for k, r in enumerate((1.7, 2.8, 4.)))+_hac('hn', NO, 11, 4, -38)+_hac('hb', BF, 12, 4, -38)+_hac('hf', PF, 12, 5, -38)+_hac('hv', VF, 12, 4, 52)+'</defs>'


# ------------------------------------------------------------ le temps des dessins
CLES = ((16.11, 16.11, 1), (18.0, 17.55, .6), (19.4, 18.16, .35), (20.43, 18.43, .5))
def temps(t):
    """La phrase « Et à détester tout le reste. » a été ajoutée après coup : le plan 8 dure 2 s de plus, et tous les dessins gardent leur temps d'avant (celui des fichiers usine, enfance, suite…)."""
    if t <= CLES[0][0]: return t
    if t >= CLES[-1][0]: return t-2
    for (a, u, m), (b, v, n) in zip(CLES, CLES[1:]):
        if t <= b: h = b-a; q = (t-a)/h; return u*(2*q**3-3*q*q+1)+h*m*(q**3-2*q*q+q)+v*(3*q*q-2*q**3)+h*n*(q**3-q*q)


# ------------------------------------------------------------ outils
def dep(x, y, s): return g(f'translate({x:.1f} {y:.1f})', s)
def mets(x, y, k, s, r=0, ky=None): return g(f'translate({x:.1f} {y:.1f}) rotate({r:.2f}) scale({k:.4f} {ky if ky is not None else k:.4f})', s)
def rect(x, y, w, h, c, **k): return p(f'M{x:.1f} {y:.1f}h{w:.1f}v{h:.1f}h{-w:.1f}Z', c, **k)
def forme(pts, n=8): return poly(lissage(pts, n))
def bord(d, c, lum, dx=0, dy=6): return p(d, lum)+clip(d, g(f'translate({dx} {dy})', p(d, c)))      # contre-jour : un filet de lumière


# ------------------------------------------------------------ caméra : x à droite, y en haut, z devant, en mètres
from marche import distance, en_marche, manches, s_eloigne, TETE_PROFIL
class Cam:
    """Placée en o. plongee en degrés : 90 vers le sol, -90 vers le ciel. lacet : vers la droite."""
    def __init__(s, o, plongee=0., lacet=0., f=1000, cx=540, cy=680, roulis=0.):
        a, b, r = math.radians(plongee), math.radians(lacet), math.radians(roulis); s.f, s.cx, s.cy, s.o = f, cx, cy, np.asarray(o, float)
        s.k = np.array([S(b)*C(a), -S(a), C(b)*C(a)]); i = np.array([C(b), 0, -S(b)]); j = np.cross(s.k, i); s.i = i*C(r)+j*S(r); s.j = j*C(r)-i*S(r); s.R = np.stack([s.i, s.j, s.k])
    def loc(s, q): return s.R@(np.asarray(q, float)-s.o)
    def z(s, q): return s.loc(q)[2]
    def pt(s, q): x, y, z = s.loc(q); z = max(z, 1e-3); return s.cx+s.f*x/z, s.cy-s.f*y/z
    def pol(s, P, pres=.05):
        L = [s.loc(q) for q in P]; R = []
        for a, b in zip(L, L[1:]+L[:1]):
            if a[2] >= pres: R.append(a)
            if (a[2] >= pres) != (b[2] >= pres): t = (pres-a[2])/(b[2]-a[2]); R.append(a+t*(b-a))
        return [(s.cx+s.f*x/z, s.cy-s.f*y/z) for x, y, z in R]
    def face(s, P, c, **k):
        q = s.pol(P)
        if len(q) < 3: return ''
        X = [a for a, _ in q]; Y = [b for _, b in q]
        if max(X) < -5 or min(X) > 1085 or max(Y) < -5 or min(Y) > 1365: return ''
        return p(poly([(max(-9e3, min(9e3, x)), max(-9e3, min(9e3, y))) for x, y in q]), c, **k)
    def cote(s, x0, x1, y0, y1, z, c, **k): return s.face([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], c, **k)      # panneau face à nous
    def flanc(s, x, y0, y1, z0, z1, c, **k): return s.face([(x, y0, z0), (x, y0, z1), (x, y1, z1), (x, y1, z0)], c, **k)   # panneau de côté
    def plat(s, x0, x1, y, z0, z1, c, **k): return s.face([(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], c, **k)     # sol, plafond


# ------------------------------------------------------------ le comprimé : épais, bord arrondi, une rainure
def comprime(cam, q, n, r, ep=.42, tons=(PC, PF, PN), rainure=0.):
    """Au point q, tourné vers la direction n ; r : rayon ; ep : épaisseur rapportée au rayon."""
    q = np.asarray(q, float); n = np.asarray(n, float); n = n/np.linalg.norm(n)
    if cam.z(q) < r*1.3: return ''
    if n@(cam.o-q) < 0: n = -n
    u = np.cross(n, (0, 1, 0) if abs(n[1]) < .9 else (1, 0, 0)); u = u/np.linalg.norm(u); v = np.cross(n, u); u, v = u*C(rainure)+v*S(rainure), v*C(rainure)-u*S(rainure)
    def cercle(h, k): return [cam.pt(q+n*h*r+r*k*(C(a)*u+S(a)*v)) for a in np.linspace(0, 2*PI, 30 if cam.f*r/cam.z(q) < 180 else 90, endpoint=False)]
    from shapely.geometry import MultiPoint
    x, y = cam.pt(q); R = cam.f*r/cam.z(q)
    if x < -R*2 or x > W+R*2 or y < -R*2 or y > H+R*2: return ''
    corps = list(MultiPoint(cercle(-ep, .9)+cercle(-ep*.6, 1)+cercle(ep*.6, 1)).convex_hull.exterior.coords); ch = list(MultiPoint(cercle(ep*.6, 1)).convex_hull.exterior.coords)
    s = p(poly(corps), tons[2])+p(poly(ch), tons[1])+p(poly(cercle(ep, .84)), tons[0])
    if R > 14: a, b = cam.pt(q+n*ep*r+u*r*.74), cam.pt(q+n*ep*r-u*r*.74); s += tr(f'M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}', tons[1], max(1.5, R*.09))
    return s


PEAU, PEAUF = '#e6cba4', '#a98260'


# ------------------------------------------------------------ rose et livre d'images
def rose(k=0, tige=300, c=(PC, PA, PF, PN)):
    """Pied de la tige en (0, 0). k : léger balancement."""
    s = tr(f'M0 0Q{-14+k:.1f} {-tige*.5:.0f} {k:.1f} {-tige:.0f}', VN, 13)
    for sg, h in ((1, .34), (-1, .56)): s += mets(-7*S(h*PI)+k*h, -tige*h, sg, p('M0 0C24 -46 78 -58 116 -36C96 2 46 18 0 0Z', VF)+tr('M4 -2Q56 -26 104 -34', VN, 5), 0, 1)
    f = p('M-46 8C-40 34 -18 44 0 46C18 44 40 34 46 8L64 26L38 22L20 50H-20L-38 22L-64 26Z', VN)
    f += p(forme([(-46, 20), (-104, -8), (-118, -62), (-84, -104), (-30, -128), (40, -126), (92, -100), (116, -54), (98, -4), (44, 22), (0, 30)]), c[2])
    f += p(forme([(-104, -92), (-128, -50), (-104, 4), (-40, 28), (6, 18), (-34, -10), (-62, -50)]), c[1])+p(forme([(106, -88), (126, -40), (96, 10), (30, 32), (-14, 16), (40, -8), (64, -46)]), c[0])
    f += p(forme([(-66, -78), (-60, -30), (-20, 2), (24, 0), (62, -32), (66, -82), (30, -110), (-30, -112)]), c[3])
    f += p(forme([(-70, -88), (-52, -106), (-18, -96), (18, -74), (46, -30), (18, -2), (-22, -2), (-58, -34)]), c[1])+p(forme([(72, -90), (48, -112), (4, -110), (-22, -92), (10, -84), (34, -60), (40, -28), (64, -46)]), c[0])
    f += p(forme([(-34, -88), (-10, -104), (26, -98), (36, -74), (14, -58), (-18, -62)]), c[3])+p(forme([(-26, -86), (-6, -98), (18, -92), (22, -76), (4, -66), (-16, -70)]), c[1])+tr('M-14 -82Q2 -92 12 -80', c[3], 5)
    return s+mets(k, -tige-26, 1, f, k*.35)


def livre_images(o=0., motif=0):
    """Grand livre debout, ouvert vers nous ; pied en (0, 0), 330 de haut."""
    s = p('M-206 -10L-214 -330L-8 -300L8 -300L214 -330L206 -10L8 16H-8Z', BN)+p('M-206 -10L-8 16V-300L-214 -330Z', BF)
    for i in range(4): e = i*5; s += p(f'M{-194+e} {-22-e*.2}L0 {2-e*.3}V{-296+e*.2}Q-90 {-326+e*.3} {-202+e} -322Z', (PN, PF, PA, PC)[i])+p(f'M{194-e} {-22-e*.2}L0 {2-e*.3}V{-296+e*.2}Q90 {-326+e*.3} {202-e} -322Z', (PN, PF, PF, PA)[i])
    s += p('M0 -2V-296Q-26 -306 -48 -308L-44 -4Z', 'url(#f0)')
    if motif == 0:                                               # un poisson, une étoile
        s += p('M-160 -168C-140 -216 -88 -218 -60 -180L-34 -204V-142L-60 -164C-88 -124 -140 -124 -160 -168Z', BL)+el(-132, -176, 7, 7, PC)+tr('M-104 -196Q-90 -170 -104 -142', BC, 6)
        s += p(poly([(106+(62 if i % 2 == 0 else 27)*S(i*PI/5), -172-(62 if i % 2 == 0 else 27)*C(i*PI/5)) for i in range(10)]), VF)
    else:                                                        # un oiseau, un bateau
        s += p('M-168 -178C-144 -186 -122 -174 -110 -160C-96 -196 -70 -214 -40 -218C-44 -178 -66 -138 -104 -130C-132 -126 -152 -142 -168 -178Z', VF)+el(-146, -168, 5, 5, PC)
        s += p('M44 -130H168C160 -104 146 -96 104 -96C64 -96 50 -108 44 -130Z', BL)+p('M100 -140V-236L48 -140ZM112 -140V-222L156 -140Z', BC)
    return s


# ------------------------------------------------------------ John : cheveux souples jusqu'au col, long manteau usé, l'écharpe rayée de sa mère. De dos, pieds en (0, 0), 420 de haut
HOMME = [(-40, 0, 1), (-38, -14), (-31, -26, 1), (-34, -56), (-35, -84, 1), (-55, -80, 1), (-53, -140), (-52, -192), (-57, -174), (-67, -162), (-76, -174), (-79, -216), (-77, -276), (-66, -308), (-34, -325), (-20, -336), (-29, -352), (-37, -372), (-37, -396), (-26, -412), (-9, -416), (3, -425), (18, -416), (37, -414), (39, -392), (45, -374), (32, -352), (34, -325), (66, -308), (78, -276), (81, -216), (78, -174), (69, -162), (58, -174), (53, -192), (56, -140), (62, -84, 1), (36, -82, 1), (35, -60), (32, -26, 1), (40, -14), (42, 0, 1), (9, 0, 1), (4, -80, 1), (-4, -80, 1), (-9, 0, 1)]
def _enfant(x, y, *q): return (x*.76, y*.60, *q) if y > -330 else (x*.98, -330*.60+(y+330)*1.0, *q)
ENFANT = [_enfant(*q) for q in HOMME]
def john(h=1., vent=0.):
    """Contour, immobile ; h : 0 enfant, 1 homme. vent : en pixels, sur les cheveux et le pan du manteau. Pour le faire marcher : john_marche."""
    out = []
    for k, (a, b) in enumerate(zip(ENFANT, HOMME)):
        x, y = mix(a[0], b[0], h), mix(a[1], b[1], h)
        if k == 36: x += vent*1.9; y -= abs(vent)*.7
        elif k in (35, 23): x += vent*(.9 if k == 35 else .8)
        elif k in (19, 21, 22): x += vent*.6
        out.append((x, y, *a[2:]))
    return out
def john_marche(t, x, sol, taille, debut, fin, vent=0., lum=None, col=None, cadence=1.4):
    """Il s'éloigne, de dos : le squelette de outils/marche.py, habillé de son manteau et de son écharpe."""
    d = poly(lissage([q for q in john(1, vent) if q[1] < -78], 8)); habit = lambda q: g(f'scale({138/420:.4f})', bord(d, NN, lum or BC, 2.5, 4)+echarpe(vent, t, col))
    return s_eloigne(t, x, sol, taille, debut, fin, cadence, habit, NN)
def echarpe(vent=0., t=0., c=None, o=None):
    """Autour du cou, un pan au vent. Repère de john(1)."""
    c, o = c or BC, o or BN; v = vent; P = [(20, -334), (54+v, -340+v*.5+4*S(t*5)), (92+v*2, -322+7*S(t*5-1)), (134+v*3, -336+10*S(t*5-2))]
    q = np.array([[(1-u)**3, 3*u*(1-u)**2, 3*u*u*(1-u), u**3] for u in np.linspace(0, 1, 15)])@np.array(P); n = np.gradient(q, axis=0); n = np.c_[-n[:, 1], n[:, 0]]/np.hypot(*n.T)[:, None]; w = np.linspace(9, 14, 15)[:, None]
    a, b = q+n*w, q-n*w; s = p(poly(list(a)+list(b[::-1])), c)+''.join(p(poly([a[i], a[i+1], b[i+1], b[i]]), o) for i in (10, 12))
    s += ''.join(tr(f'M{mix(a[-1][0], b[-1][0], k):.1f} {mix(a[-1][1], b[-1][1], k):.1f}l{11+2*S(t*6+k*4):.1f} {-3+3*S(t*5+k*5):.1f}', c, 3) for k in (.08, .36, .64, .92))
    return s+p('M-32 -340Q0 -326 33 -342L38 -326Q2 -306 -38 -324Z', c)+p('M-36 -330Q0 -312 37 -331L38 -326Q2 -306 -38 -324Z', teinte(c, o, .45))+tr('M-30 -333Q0 -318 33 -335', o, 3)
def john_fig(h=1., vent=0., c=None, lum=None, det=None, dx=0, dy=5, t=0., col=None, relief=0):
    """Lui, en entier : une masse noire, un filet de lumière, l'écharpe. Aucun pli dessiné. relief : de près, deux tons de plus du côté de la lumière."""
    c, lum = c or NN, lum or BC; d = poly(lissage(john(h, vent), 8)); k = mix(.72, 1, h); s = bord(d, c, lum, dx, dy)
    if relief: M = lambda x, y, q: dep(x, y, p(d, q)); s = p(d, lum)+clip(d, M(dx, dy, BL)+M(dx-3, dy+4, BN)+M(dx-9, dy+13, '#101b38')+M(dx-20, dy+30, c))+clip(d, p('M-80 -326Q0 -286 80 -326V-300Q0 -262 -80 -300Z', NN, op=.75))
    return s+(mets(0, 0, 1, echarpe(vent, t, col)) if h == 1 else mets(0, -330*mix(.60, 1, h)+330*k, k, echarpe(vent, t, col)))
def tete_j(x, y, k, c=None, lum=None, sg=1, incl=0., vent=0., t=0., dx=-3, dy=4):
    """Sa tête, de profil vers la droite (sg = -1 : vers la gauche) ; base du cou en (x, y)."""
    d = forme([(-17, 8), (-18, -10), (-30, -14), (-40, -32), (-44, -58), (-36, -80), (-18, -88), (-10, -99), (4, -90), (22, -96), (36, -84), (46, -74), (37, -56), (46, -39, 1), (38, -35), (39, -23), (28, -13), (12, -12), (12, 8)]); c, lum = c or NN, lum or BC
    s = bord(d, c, lum, dx, dy); return mets(x, y, k*sg, s, incl*sg, k)


def raies(x0, x1, y0, y1, pas, c, w=.5, b=0.):
    """Rayures d'un mur, à peine plus claires que lui ; b : elles s'écartent vers le bas."""
    return ''.join(p(f'M{x:.0f} {y0}H{x+pas*w:.0f}L{x+pas*w+(x+pas*w-540)*b:.0f} {y1}H{x+(x-540)*b:.0f}Z', c) for x in np.arange(x0, x1, pas))
def traits(seed, x0, x1, y0, y1, n, c, l=(30, 110), a=90, w=4, op=1.):
    """Quelques traits de gravure, irréguliers."""
    r = random.Random(seed); u, v = C(math.radians(a)), S(math.radians(a)); return tr(''.join((lambda x, y, k: f'M{x:.0f} {y:.0f}q{u*k*.5+r.uniform(-4, 4):.0f} {v*k*.5:.0f} {u*k:.0f} {v*k:.0f}')(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(*l)) for _ in range(n)), c, w, op)
def lattes(y0, vx, c, pas=150, evase=3.6, y1=1400, w=4, joints=9, seed=1):
    """Un plancher qui fuit vers (vx, …)."""
    s = ''.join(tr(f'M{vx+i*pas*.42:.0f} {y0}L{vx+i*pas*evase*.5:.0f} {y1}', c, w) for i in range(-14, 15)); r = random.Random(seed)
    for _ in range(joints):
        i = r.randrange(-6, 6); q = r.uniform(.12, .95); X = lambda j: vx+j*pas*mix(.42, evase*.5, q); Y = mix(y0, y1, q); s += tr(f'M{X(i):.0f} {Y:.0f}H{X(i+1):.0f}', c, w)
    return s
def rais(P, c=None, op=.16): return p(poly(P), c or PC, op=op)                 # une lumière ou une ombre qui coupe l'image
def poussiere(t, x0, x1, y0, y1, n, c, seed=5, r0=(2, 5)):
    r = random.Random(seed); s = ''
    for i in range(n): a, b, k = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(*r0); s += el(round(a+22*S(t*.7+i*2.1), 1), round(y0+(b-y0-t*r.uniform(8, 26)) % (y1-y0), 1), k, k, c, op=.75)
    return s


# ------------------------------------------------------------ passer par le noir : les couleurs s'éteignent, rien ne se superpose
import re
def noir(svg, k, c=NN):
    """k : 0 l'image, 1 la couleur c partout."""
    if k <= 0: return svg
    if k > .55: svg = re.sub(r'url\(#[nbvpfh]\w+\)', 'none', svg)
    return re.sub(r'#[0-9a-f]{6}', lambda m: teinte(m[0], c, min(1, k)), svg)
def passe(t, a, m, b, A, B, c=NN):
    """De la scène A à la scène B par la couleur c : A s'éteint de a à m, B s'allume de m à b."""
    return noir(A(), rampe(a, m, t), c) if t < m else noir(B(), 1-rampe(m, b, t), c)


# ------------------------------------------------------------ le flacon et le petit être ; pied en (0, 0), 200 de large, 470 de haut
CAPS = 'M-92 -96V-350C-92 -412 -52 -446 0 -446C52 -446 92 -412 92 -350V-96C92 -50 52 -26 0 -26C-52 -26 -92 -50 -92 -96Z'
_CO = forme([(-6, -52), (26, -40), (46, -2), (40, 40), (12, 66), (-18, 62), (-26, 44), (-6, 38), (8, 20), (4, -4), (-14, -20)])
_JA = [(6, 26), (-22, 22), (-40, 34), (-36, 46), (-16, 44), (8, 42)]
_BR = [(6, -14), (-16, -8), (-34, 4), (-30, 14), (-10, 8), (8, 6)]
_TT = [(-6, -112), (28, -104), (42, -74), (30, -42), (0, -34), (-28, -44), (-42, -64), (-36, -92)]
def _tranches(pts, ep, n=26):
    """Un contour de profil → des tranches ovales : hauteur, milieu, demi-largeur, demi-épaisseur (ep au plus fort)."""
    P = np.array(lissage(pts, 10)); Q = np.roll(P, -1, 0); y0, y1 = P[:, 1].min(), P[:, 1].max(); R = []
    for u in np.linspace(0, 1, n):
        y = mix(y0, y1, .5-.5*C(PI*u)); y = min(max(y, y0+.05), y1-.05); X = [a[0]+(b[0]-a[0])*(y-a[1])/(b[1]-a[1]) for a, b in zip(P, Q) if (a[1] <= y) != (b[1] <= y)]
        R.append((y, (min(X)+max(X))/2, (max(X)-min(X))/2, ep*math.sqrt(max(0, 1-(2*(y-y0)/(y1-y0)-1)**2))))
    return R
_VOL = dict(corps=_tranches([(-6, -52), (26, -40), (46, -2), (40, 40), (12, 66), (-18, 62), (-26, 44), (-6, 38), (8, 20), (4, -4), (-14, -20)], 37), jambe=_tranches(_JA, 12), bras=_tranches(_BR, 10), tete=_tranches(_TT, 39))
def _tourne(nom, a, z=0.):
    """La même forme, pleine, tournée de a autour de la verticale ; z : écart vers la gauche ou la droite du corps."""
    G, D = [], []
    for y, cx, l, e in _VOL[nom]: x = cx*C(a)+z*S(a); w = math.hypot(l*C(a), e*S(a)); G.append((x-w, y)); D.append((x+w, y))
    return poly(D+G[::-1])
def etre(tour=0., c=PA, o=PF):
    """Tout petit, tout rond. tour : 0 vers la gauche, 1 vers la droite ; entre les deux il pivote vraiment, en volume, en passant de face : la tête part la première, le corps suit, les jambes traînent."""
    if 0 < tour < 1:
        v = S(PI*tour)**2; at, ac, aj = (PI*(tour+q*v) for q in (.13, 0, -.10)); f = S(ac); b, t = _tourne('corps', ac), _tourne('tete', at)
        s = p(b, o)+clip(b, dep(-7*C(ac), -4, p(b, c)))
        for sg in (sorted((-1, 1), key=lambda q: q*C(ac))): d = _tourne('jambe', aj, sg*17); s += dep(0, -3.5*S(aj), p(d, o))+p(d, c)
        s += ''.join(dep(0, -5*S(ac), p(_tourne('bras', ac, sg*mix(17, 12, S(ac))), o)) for sg in (sorted((-1, 1), key=lambda q: q*C(ac))))
        y = ''; ph = mix(math.radians(59), math.radians(27), S(at))
        for sg in (1, -1):                                       # les deux yeux clos, sur la rondeur de la tête
            a = at+sg*ph; k = S(a)/S(math.radians(59)); x = -38*C(a); w = 6.5*min(1, k)
            if k > .12: y += tr(f'M{x-w:.1f} -70Q{x:.1f} -64 {x+w:.1f} -70', PN, 4*min(1, k*2))
        return g(f'translate(0 {-5*v:.1f}) rotate({7*S(2*PI*tour)*v:.2f})', s+p(t, o)+clip(t, dep(-6*C(at), -5, p(t, c)))+y)
    b, t = _CO, forme(_TT); s = p(b, o)+clip(b, dep(-7, -4, p(b, c)))+p(forme(_JA), c)+p(forme(_BR), o)
    return g(f'scale({1 if tour <= 0 else -1} 1)', s+p(t, o)+clip(t, dep(-6, -5, p(t, c)))+tr('M-26 -70Q-20 -64 -13 -69', PN, 4))
def flacon(t=0., lit=1., niveau=.86, tour=0., taille=1., i=0, fin=True):
    """lit : la lumière du flacon ; niveau : hauteur du liquide ; taille : celle du petit être ; fin : tous les détails."""
    m = lambda a, b: teinte(a, b, lit); y = mix(-40, -430, niveau); o = 3*S(t*1.6+i)
    s = p(CAPS, m(BN, VE))
    liq = p(f'M-100 {y+o:.1f}Q-46 {y-o:.1f} 0 {y:.1f}T100 {y-o:.1f}V0H-100Z', m(BN, BL))+p(f'M-100 -120Q0 -70 100 -120V0H-100Z', m(NO, BF))+(p(f'M52 {y:.1f}H100V0H30Q62 -60 58 -160Z', m(NO, BF)))
    s += clip(CAPS, liq)
    if not fin: return s+(dep(0, -205+5*S(t*1.1+i), g(f'scale({taille:.3f})', p(forme([(-6, -112), (30, -100), (44, -62), (46, 0), (30, 52), (-18, 60), (-6, 20), (-34, -40), (-38, -88)], 4), m(BF, PF)))))+rect(-70, -30, 140, 30, m(NN, VF))
    s += dep(0, -196+6*S(t*1.1+i), g(f'rotate({5*S(t*.9+i*2):.1f}) scale({taille:.3f})', etre(tour, m(BC, PC), m(BL, PF))))
    for j in range(3): u = (t*.33+j*.37+i*.21) % 1; yy = mix(-60, y+16, u); s += el(-52+j*50+6*S(u*9+j), yy, 5+j, 5+j, m(BF, VC)) if yy > y+10 else ''
    s += clip(CAPS, p('M-74 -372C-70 -404 -52 -420 -36 -426L-28 -410C-44 -400 -54 -384 -56 -360V-150L-74 -140Z', m(BF, VC))+rect(66, -340, 9, 190, m(BF, BC)))+tr(CAPS, m(NO, BC), 6)
    s += p('M-58 -434Q0 -456 58 -434L48 -462H-48Z', m(NN, VF))+rect(-30, -492, 60, 34, m(NN, VN))+rect(-30, -492, 14, 34, m(NO, VE))
    return s+p('M-86 -52H86L100 0H-100Z', m(NN, VF))+p('M-86 -52H86L90 -38H-90Z', m(NO, VE))+p('M20 -52H86L100 0H26Z', m(NN, VN))


# ------------------------------------------------------------ la vanne : la seule chose rouge ; centre en (0, 0), rayon 100
RO, ROC, ROF = '#c3593b', '#e08a68', '#7c3322'
def vanne(a=0., tons=(ROC, RO, ROF), ep=1., tige=True):
    """a : angle en degrés ; ep : épaisseur."""
    def roue(c): return p(rond(0, 0, 100)+rond(0, 0, 80), c).replace('<path ', '<path fill-rule="evenodd" ')+''.join(g(f'rotate({a+j*60})', p('M-7 -84L-9 -20H9L7 -84Z', c)) for j in range(6))+el(0, 0, 25, 25, c)
    s = (el(8*ep, 14*ep, 17, 17, tons[2]) if tige else '')
    return s+dep(6*ep, 11*ep, roue(tons[2]))+dep(3*ep, 5.5*ep, roue(tons[2]))+roue(tons[1])+(p(rond(0, 0, 97)+rond(0, 0, 91), tons[0]).replace('<path ', '<path fill-rule="evenodd" ') if ep > .05 else '')+el(0, 0, 13, 13, tons[0] if ep > .05 else tons[1])


# ------------------------------------------------------------ les habitants : de dos, tous pareils. Base du cou en (0, 0), 260 de large
_hc = lambda P: contour(lissage(P, 8), 60)
_TD = _hc([(-20, 4), (-24, -22), (-46, -44), (-52, -84), (-38, -124), (0, -138), (38, -124), (52, -84), (46, -44), (24, -22), (20, 4)])
_TP = _hc([(-18, 4), (-20, -16), (-44, -14), (-54, -30), (-52, -46), (-66, -54), (-54, -80), (-48, -112), (-16, -136), (28, -132), (54, -100), (52, -56), (30, -26), (22, 4)])
_CD = _hc([(-34, -26), (-54, -46), (-58, -88), (-42, -130), (0, -146), (42, -130), (58, -88), (54, -46), (34, -26), (0, -20)])
_CP = _hc([(-8, -50), (-16, -84), (-46, -96), (-54, -116), (-22, -146), (30, -142), (62, -104), (58, -52), (40, -26), (22, -24), (6, -34)])
def habitant(k=0., c=VE, o=VF, tete=0., dy=0., peau=(PEAU, PEAUF), chev=(NO, BF), bas=190):
    """k : 0 de dos, 1 la tête détournée ; tete : inclinaison, en degrés."""
    ep = forme([(-26, 2), (-70, 16), (-118, 38), (-136, 84), (-142, bas, 1), (142, bas, 1), (136, 84), (118, 38), (70, 16), (26, 2)])
    s = bord(ep, c, VC if c != VC else PC, 0, 7)+clip(ep, p(f'M34 0Q70 60 62 {bas}H150V0Z', o))+tr(f'M0 26V{bas}', o, 4)
    t = poly(mix(_TD, _TP, k)); h = poly(mix(_CD, _CP, k))
    T = p(t, peau[1])+clip(t, dep(-9, -3, p(t, peau[0])))+p(h, chev[0])+tr(f'M{mix(-34, -30, k):.0f} -116Q{mix(-14, 4, k):.0f} -136 {mix(18, 34, k):.0f} -122', chev[1], 6)
    if k > .3: T += el(mix(40, 10, k), -62, 8*k, 13*k, peau[1])
    return s+mets(0, dy, 1, T, tete)+p('M-34 6Q0 22 34 6L38 26Q0 42 -38 26Z', PC if c != PC else PA)


def tete_bebe(incl=0., cote=0.):
    """Une tête de bébé, de dos, et le haut du dos ; cou en (0, 0), 150 de haut."""
    tor = forme([(-26, -4), (-66, 14), (-98, 54), (-112, 130), (-108, 900, 1), (108, 900, 1), (112, 130), (98, 54), (66, 14), (26, -4)])
    s = bord(tor, BF, BC, 0, 8)+clip(tor, p('M40 0Q90 90 60 900H130V0Z', BN)+p('M-120 150Q0 100 120 150V260H-120Z', 'url(#n1)'))+tr('M-58 26Q0 46 58 26', BN, 5)
    t = forme([(-24, 6), (-56, -16), (-70, -62), (-54, -112), (0, -132), (54, -112), (70, -62), (56, -16), (24, 6)])
    T = el(-68, -54, 14, 20, PEAUF)+el(68, -54, 14, 20, PEAUF)+el(-70, -57, 9, 13, PEAU)+bord(t, '#cfae83', PC, 0, 9)+clip(t, p('M-80 -34Q0 10 80 -34V20H-80Z', PEAUF)+p('M22 -140Q74 -70 30 10H90V-140Z', '#b99468'))
    T += p(forme([(-40, -86), (-48, -108), (-26, -132), (6, -142), (38, -124), (48, -102), (30, -88), (12, -100), (-12, -84)]), NO)+tr('M4 -134C-6 -168 32 -178 30 -156C30 -144 16 -144 16 -154', NO, 7)
    return s+mets(cote, 0, 1, T, incl)


# ------------------------------------------------------------ mots dessinés : une vraie police, en tracés
def mots(txt, taille, c, police='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf', centre=True):
    from fontTools.ttLib import TTFont
    from fontTools.pens.svgPathPen import SVGPathPen
    global _POL
    if '_POL' not in globals(): _POL = TTFont(police)
    G, cm = _POL.getGlyphSet(), _POL.getBestCmap(); x = 0; s = ''
    for ch in txt: n = cm[ord(ch)]; q = SVGPathPen(G); G[n].draw(q); s += g(f'translate({x} 0)', p(q.getCommands(), c)); x += G[n].width+60
    k = taille/_POL['head'].unitsPerEm; return g(f'scale({k:.5f} {-k:.5f}) translate({-x/2 if centre else 0:.0f} 0)', s)


import json as _js
from pathlib import Path as _P
MOTS = _js.loads((_P(__file__).resolve().parents[3]/'voix/08-huxley-le-meilleur-des-mondes.timings.json').read_text())['words']
def voix(t):
    """Force de la voix, 0 à 1, d'après les mots."""
    v = 0
    for w in MOTS:
        for x in w:
            if x and x[0]-.06 < t < x[1]+.14: v = max(v, rampe(x[0]-.06, x[0]+.05, t)*(1-rampe(x[1]-.02, x[1]+.14, t)))
    return v
