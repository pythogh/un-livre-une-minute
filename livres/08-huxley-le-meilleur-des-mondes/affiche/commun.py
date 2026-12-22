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


# ------------------------------------------------------------ outils
def dep(x, y, s): return g(f'translate({x:.1f} {y:.1f})', s)
def mets(x, y, k, s, r=0, ky=None): return g(f'translate({x:.1f} {y:.1f}) rotate({r:.2f}) scale({k:.4f} {ky if ky is not None else k:.4f})', s)
def rect(x, y, w, h, c, **k): return p(f'M{x:.1f} {y:.1f}h{w:.1f}v{h:.1f}h{-w:.1f}Z', c, **k)
def forme(pts, n=8): return poly(lissage(pts, n))
def bord(d, c, lum, dx=0, dy=6): return p(d, lum)+clip(d, g(f'translate({dx} {dy})', p(d, c)))      # contre-jour : un filet de lumière


# ------------------------------------------------------------ caméra : x à droite, y en haut, z devant, en mètres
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
    def cercle(h, k): return [cam.pt(q+n*h*r+r*k*(C(a)*u+S(a)*v)) for a in np.linspace(0, 2*PI, 30, endpoint=False)]
    from shapely.geometry import MultiPoint
    x, y = cam.pt(q); R = cam.f*r/cam.z(q)
    if x < -R*2 or x > W+R*2 or y < -R*2 or y > H+R*2: return ''
    corps = list(MultiPoint(cercle(-ep, .9)+cercle(-ep*.6, 1)+cercle(ep*.6, 1)).convex_hull.exterior.coords); ch = list(MultiPoint(cercle(ep*.6, 1)).convex_hull.exterior.coords)
    s = p(poly(corps), tons[2])+p(poly(ch), tons[1])+p(poly(cercle(ep, .84)), tons[0])
    if R > 14: a, b = cam.pt(q+n*ep*r+u*r*.74), cam.pt(q+n*ep*r-u*r*.74); s += tr(f'M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}', tons[1], max(1.5, R*.09))
    return s


# ------------------------------------------------------------ les bébés : de dos, à quatre pattes ; appui en (0, 0), 330 de haut
PEAU, PEAUF = '#e6cba4', '#a98260'
def bebe(ph, detail=True):
    """ph : phase du pas, en radians."""
    a, b = S(ph), S(ph+PI); bal = 9*a; s = ''
    for sg, q in ((-1, a), (1, b)):                              # mollet et plante du pied ; le genou avance, le pied glisse au ras du sol
        x = 82*sg+bal*.3; y = -4-16*max(0, q); k = 1-.10*q
        s += p(forme([(x-34*sg, -30), (x-26*sg, -118), (x+18*sg, -124), (x+40*sg, -76), (x+30*sg, -26)]), BF)
        pied = forme([(x-23*k, y-20), (x-25*k, y-52*k), (x-20*k, y-78*k), (x+20*k, y-78*k), (x+25*k, y-52*k), (x+22*k, y-20), (x+12*k, y), (x-12*k, y)]); s += p(pied, PEAUF)+clip(pied, dep(-5*sg, -5, p(pied, PEAU)))
        if detail: s += ''.join(el(x+sg*(-19+i*9.5)*k, y-81*k+abs(i-1)*2.2, 6.4-i*.6, 7.4-i*.7, PEAU) for i in range(5))
    tor = forme([(-66+bal*.5, -150), (-84+bal*.2, -206), (-70, -246), (-34, -262), (34, -262), (70, -246), (84+bal*.2, -206), (66+bal*.5, -150)])
    s += bord(tor, BL, VC, 0, 8)+clip(tor, p('M-90 -190Q0 -226 90 -190V-120H-90Z', 'url(#b2)'))
    dos = forme([(-60+bal, -44), (-104+bal, -80), (-112+bal, -136), (-82+bal, -186), (0+bal, -206), (82+bal, -186), (112+bal, -136), (104+bal, -80), (60+bal, -44), (0+bal, -36)])
    s += bord(dos, BF, BC, 0, 9)+clip(dos, p(f'M{-130+bal:.0f} -150Q{bal:.0f} -96 {130+bal:.0f} -150V-20H-130Z', 'url(#n1)')+p(f'M{-130+bal:.0f} -104Q{bal:.0f} -52 {130+bal:.0f} -104V-20H-130Z', BN))+tr(f'M{-92+bal:.0f} -168Q{bal:.0f} -186 {92+bal:.0f} -168', BN, 4)
    t = forme([(-22, -238), (-50, -258), (-60, -298), (-44, -340), (0, -356), (44, -340), (60, -298), (50, -258), (22, -238)])
    tete = el(-60, -290, 13, 17, PEAUF)+el(60, -290, 13, 17, PEAUF)+el(-61, -293, 8, 11, PEAU)+el(61, -293, 8, 11, PEAU)+bord(t, '#cfae83', PC, 0, 10)+clip(t, p('M-70 -276Q0 -230 70 -276V-220H-70Z', PEAUF))
    tete += p(forme([(-34, -318), (-40, -338), (-20, -358), (4, -366), (30, -352), (40, -332), (26, -320), (10, -330), (-10, -318)]), NO)+tr('M2 -360C-6 -388 24 -396 24 -378C24 -368 12 -368 12 -376', NO, 6)
    return s+mets(-bal*.35, -3*abs(a), 1, tete, -1.6*a)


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


# ------------------------------------------------------------ John : mince, cheveux au vent, chemise ouverte. De dos, pieds en (0, 0), environ 400 de haut
ENFANT = [(-26, 0, 1), (-22, -70), (-24, -130), (-34, -150), (-52, -120), (-64, -124), (-56, -178), (-36, -210), (-14, -218), (-15, -226), (-34, -240), (-38, -272), (-22, -298), (8, -306), (40, -300), (66, -306), (46, -284), (62, -272), (38, -262), (34, -238), (14, -226), (13, -218), (36, -210), (56, -178), (66, -126), (54, -120), (36, -150), (26, -130), (24, -70), (28, 0, 1), (8, 0, 1), (3, -92, 1), (-4, -92, 1), (-8, 0, 1)]
HOMME = [(-34, 0, 1), (-28, -96), (-32, -186), (-44, -204), (-52, -176), (-68, -172), (-66, -260), (-54, -318), (-14, -334), (-13, -346), (-27, -358), (-32, -384), (-22, -408), (2, -420), (30, -414), (64, -428), (48, -400), (74, -388), (42, -376), (28, -356), (13, -346), (14, -334), (54, -318), (68, -258), (92, -186), (70, -176), (46, -204), (32, -186), (28, -96), (36, 0, 1), (12, 0, 1), (4, -168, 1), (-4, -168, 1), (-12, 0, 1)]
def john(h=1., vent=0.):
    """Contour ; h : 0 enfant, 1 homme. vent : en pixels, sur les cheveux et la chemise."""
    out = []
    for a, b in zip(ENFANT, HOMME):
        x, y = mix(a[0], b[0], h), mix(a[1], b[1], h); hh = mix(306, 420, h)
        if -y > hh*.78 and x > 24: x += vent*(1.2 if x > 45 else .6)
        elif x > 40 and hh*.35 < -y < hh*.55: x += vent*.5*h
        out.append((x, y, *a[2:]))
    return out
