"""Germinal, le dessin net : de grands aplats, des bords francs, une seule lumière ronde. Ni grain, ni bord rongé, ni pierres bosselées.
   brancher(A) l'applique aux plans 1 à 5 ; bloc2.py s'en sert pour 6 à 11."""
import functools, math, random, io
import affiche as AF, numpy as np, resvg_py
from PIL import Image
from jaune import *
import fosse as FO, monde as M
F0, KX, KY = FO.F0, FO.KX, FO.KY
# les noirs, les gris de neige, les jaunes
C0, C1, C2, C3, C4 = '#0b0f11', '#12181b', '#1a2226', '#242f34', '#313e44'
Y0, Y1, Y2, Y3, Y4, Y5, Y6 = '#fbf7de', '#f3eca6', '#e5dd55', '#c6bb3a', '#938b2f', '#5d5a27', '#36381f'
S0, S1, S2, S3, S4 = '#8fa1a7', '#667a83', '#4d606a', '#3e4f58', '#314048'
def image_(svg, motifs=None):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {AF.W} {AF.H}">{svg}</svg>'; return AF.foulage(np.asarray(Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=s, width=AF.W, height=AF.H))).convert('RGB')), .35)
_u = [0]
def lueur(x, y, r, c, a=1., k=0.):
    """Une lumière qui s'éteint doucement, sans bord."""
    _u[0] += 1; i = f'lu{_u[0]}'; return f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}"><stop offset="{k}" stop-color="{c}" stop-opacity="{a:.3f}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient><circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="url(#{i})"/>'
def ombre_bords(a=.55):
    _u[0] += 1; i = f'ob{_u[0]}'; return f'<radialGradient id="{i}" gradientUnits="userSpaceOnUse" cx="540" cy="620" r="960"><stop offset=".52" stop-color="{C0}" stop-opacity="0"/><stop offset="1" stop-color="{C0}" stop-opacity="{a}"/></radialGradient><rect x="-10" y="-10" width="1100" height="1380" fill="url(#{i})"/>'
def Q(*pts): return poly(pts)

# ------------------------------------------------------------ plans 1 à 5 : la route, la neige, les talus
def sol(d=0., route=True):
    P_ = FO.P_; y0 = P_(0, FO.ZM, d)[1]; s = p(f'M-20 {y0:.1f}H1100V1400H-20Z', S3)
    # la plaine : de longues congères plates, deux tons
    for Z, X, l, h, c in _congeres():
        z = Z-d
        if z < 1.7: continue
        q = KX/z; x, y = 540+X*q, F0+KY/z; L = l*q; b = h*q*min(1, 3.2/z+.12)
        if -L < x < 1080+L and L > 5: s += S([(x-L, y, 1), (x-L*.35, y-b*.75), (x+L*.2, y-b), (x+L, y, 1), (x+L*.3, y+b*.35), (x-L*.4, y+b*.3)], c, n=6)
    if not route: return s
    e = FO.LARG; yb = 1420; g_ = lambda y, k: 540+k*e*(y-F0); s += p(Q((g_(y0, -1.10), y0), (g_(y0, 1.10), y0), (g_(yb, 1.10), yb), (g_(yb, -1.10), yb)), C1); o = ''
    for Z0, Z1, dalles in _dalles():
        z0, z1 = max(1.55, Z0-d), Z1-d
        if z1 < 1.7: continue
        a, b = F0+KY/z0, F0+KY/z1; j = (a-b)*.045
        if a-b < .9 or b > 1380: continue
        for u0, u1, c, cl in dalles:
            m = .012; o += p(Q((g_(a-j, u0+m), a-j), (g_(a-j, u1-m), a-j), (g_(b+j, u1-m), b+j), (g_(b+j, u0+m), b+j)), c)
            if a-b > 14: o += p(Q((g_(b+j, u0+m), b+j), (g_(b+j, u1-m), b+j), (g_(b+j*2.6, u1-m), b+j*2.6), (g_(b+j*2.6, u0+m), b+j*2.6)), cl)
    return s+o+''.join(p(Q((g_(y0, k), y0), (g_(y0, k*1.10), y0), (g_(yb, k*1.10), yb), (g_(yb, k), yb)), S1) for k in (-1, 1))
@functools.lru_cache(None)
def _congeres():
    r = random.Random(3); return sorted([(Z := -1.2+math.exp(r.random()*math.log(44)), r.choice((-1, 1))*r.uniform(.9, max(2.4, (Z+1.4)*.62)), r.uniform(.5, 1.3)*(1+Z*.05), r.uniform(.10, .22), r.choice((S2, S2, S4))) for _ in range(120)], reverse=True)
@functools.lru_cache(None)
def _dalles():
    r = random.Random(8); o = []; Z = -1.4; i = 0
    while Z < FO.ZM:
        h = .30*(1+(max(0, Z)/18)**2); k = max(0, min(1, (Z-6)/30)); n = 4; q = [-1]+[-1+2*(j+(.5 if i % 2 else 0)+r.uniform(-.06, .06))/n for j in range(0 if i % 2 else 1, n)]+[1]
        D = []
        for a, b in zip(q, q[1:]):
            if b-a < .08: continue
            c = teinte(r.choice(('#454f50', '#4e5857', '#3d4748', '#575f5a')), Y4, k*(.55-.35*abs(a+b)/2)); D.append((a, b, c, teinte(c, S0, .22)))
        o.append((Z, Z+h, D)); Z += h; i += 1
    return o[::-1]
def talus(Z, h, crete, ecran, i, sg, n):
    Xm = .75*Z+1.4; X = [sg*(.56+(Xm-.56)*(k/60)**1.25) for k in range(61)]; C = [ecran(Z, x, crete(i, x)) for x in X]; b = ecran(Z, 0, 0)[1]; ton = lambda c: teinte(c, NUIT, .40*n); e = KX/Z
    f = lambda a, u: [ecran(Z, x, crete(i, x)*(1-a)-u*min(1, abs(x)/2)) for x in X]
    return p(poly(C+[(C[-1][0], b), (C[0][0], b)]), ton(S2))+p(poly(f(.34, .02)+[(C[-1][0], b), (C[0][0], b)]), ton(S3))+p(poly(f(.72, .03)+[(C[-1][0], b), (C[0][0], b)]), ton(teinte(S3, S4, .6)))+p(poly(C+[(x, y+max(1.2, .028*e)) for x, y in C[::-1]]), ton(S1))
def brancher(A):
    FO.sol = sol; A._nuit = lambda: ombre_bords(.5); h0 = A.halo; A.halo = lambda x, y, R, tons, graine=1, ky=1.: lueur(x, y, R[0]*1.1, tons[-1], 1.) if R[0] > 60 else h0(x, y, R, tons, graine, ky); AF.image = image_

# ------------------------------------------------------------ la flamme : ce qui vit
def souffle(t, a=0.): return .55*math.sin(t*5.1+a)+.30*math.sin(t*8.3+a*2.1+1)+.15*math.sin(t*13.1+a*.7+2)      # lent, jamais saccadé
def flamme(x, y, h, t, a=0.):
    """Une flamme : le pied ne bouge pas, la pointe ondule et s'étire. (x, y) : son pied."""
    v = souffle(t, a); H_ = h*(1+.09*math.sin(t*6.7+a)+.05*math.sin(t*11+a)); def_ = lambda k, H, l: S([(x, y+h*.04), (x-l*.72, y-H*.12), (x-l+v*l*.18, y-H*.34), (x-l*.42+v*l*.75, y-H*.68), (x+v*l*1.35, y-H, 1), (x+l*.42+v*l*.62, y-H*.62), (x+l+v*l*.10, y-H*.32), (x+l*.72, y-H*.12)], k, n=9)
    return def_(Y3, H_*1.10, h*.31)+def_(Y2, H_*.98, h*.27)+def_(Y1, H_*.76, h*.20)+def_(Y0, H_*.50, h*.13)
def lanterne(x, y, e, t, a=0., allume=1.):
    """La lampe de mineur, nette. (x, y) : l'anneau ; 100*e de haut."""
    n = C0; v = p(Q((x-17*e, y+34*e), (x+17*e, y+34*e), (x+19*e, y+82*e), (x-19*e, y+82*e)), teinte(C3, '#8f8a34', allume))
    s = tr(f'M{x-15*e:.1f} {y+22*e:.1f}C{x-17*e:.1f} {y-6*e:.1f} {x+17*e:.1f} {y-6*e:.1f} {x+15*e:.1f} {y+22*e:.1f}', n, 3.4*e)+v+(g('', flamme(x, y+80*e, 38*e, t, a), allume) if allume > 0 else '')
    s += ''.join(tr(f'M{x+k*18*e:.1f} {y+34*e:.1f}L{x+k*20*e:.1f} {y+82*e:.1f}', n, 3.2*e) for k in (-1, 1))+tr(f'M{x-6*e:.1f} {y+34*e:.1f}V{y+82*e:.1f}M{x+6*e:.1f} {y+34*e:.1f}V{y+82*e:.1f}', n, 1.1*e, .55)
    return s+p(Q((x-9*e, y+16*e), (x+9*e, y+16*e), (x+22*e, y+34*e), (x-22*e, y+34*e)), n)+p(Q((x-23*e, y+82*e), (x+23*e, y+82*e), (x+25*e, y+99*e), (x-25*e, y+99*e)), n)+tr(f'M{x-20*e:.1f} {y+87*e:.1f}H{x+20*e:.1f}', Y4 if allume > .5 else C4, 2*e)
