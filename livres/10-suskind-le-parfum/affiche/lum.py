"""Livre 10, cinquième version, « la lumière traverse » · outils communs : lueurs en anneaux, rais, pavés, foule, panier, feu, silhouette."""
import re
from plat import *
from base import _al, MOTIFS as _M
import acte1 as A1, acte2 as A2, acte3 as A3, cour as CO


# ------------------------------------------------------------ pas de dégradé : chaque lueur du premier dessin devient des anneaux
def _marches(m):
    A = [(float(o), c, float(a)) for o, c, a in re.findall(r'offset="([\d.]+)" stop-color="(#\w+)" stop-opacity="([\d.]+)"', m[2])]; n = 7; s = ''
    for i in range(n):
        u = (i+.5)/n; j = max(k for k in range(len(A)-1) if A[k][0] <= u); f = (u-A[j][0])/(A[j+1][0]-A[j][0]); c = teinte(A[j][1], A[j+1][1], f); a = mix(A[j][2], A[j+1][2], f)*(0 if i == n-1 else 1)
        s += ''.join(f'<stop offset="{o:.4f}" stop-color="{c}" stop-opacity="{a:.3f}"/>' for o in (i/n, (i+1)/n))
    return f'<radialGradient id="{m[1]}">{s}</radialGradient>'
MOT = re.sub(r'<radialGradient id="(\w+)">(.*?)</radialGradient>', _marches, _M)
def anneaux(x, y, r, c, n=6, op=.10, ry=1., gr=1, mini=.18):
    """Une lueur en anneaux découpés à la main."""
    s = ''
    for i in range(n): q = r*(1-i/n*(1-mini)); s += p(forme([(x+q*(1+.03*_al(gr+i, a))*C(a*PI/9), y+ry*q*(1+.03*_al(gr+i+9, a))*S(a*PI/9)) for a in range(18)], 5), c, op=op)
    return s
def cercles(x, y, L): return ''.join(el(x, y, r, r, c) for r, c in L)      # du plus grand au plus petit
RAI = '#e2866c'
def rai(x0, y0, w0, x1, y1, w1, c=RAI, op=.12): return pg((x0-w0, y0), (x0+w0, y0), (x1+w1, y1), (x1-w1, y1), c=c, op=op)
def poussiere(n, zone, c=PEAU, gr=2, r=(1.4, 3.8), op=.75): R_ = random.Random(gr); a, b, d, e = zone; return ''.join(el(round(R_.uniform(a, d), 1), round(R_.uniform(b, e), 1), q, q, c, op=op*R_.uniform(.35, 1)) for q in [round(R_.uniform(*r), 1) for _ in range(n)])
def ombre(x, y, w, L, x1=None, ev=2.3, c='#26090e', op=.88): x1 = x if x1 is None else x1; return pg((x-w, y), (x+w, y), (x1+w*ev, y+L), (x1-w*ev, y+L), c=c, op=op)
def lui(x, y, h, lum=PEAU, t=1., cote=1, **k): e = max(1.6, h/120); return dos(x, y, h, NN, None, t, **k) if lum is None else clip('M-99 -99H1200V1500H-99Z', dep(-cote*e*.9, -e*.5, dos(x, y, h, lum, None, t, **k)))+dos(x, y, h, NN, None, t, **k)


# ------------------------------------------------------------ le pavé usé : chaque pierre prend ou non la lumière
TONS = (IVO, CREME, PEAU, '#cf8d7b', RD, '#8a3230', BOR, '#3f1016', ENC)
def pave(hy, val, f=900, h=1.6, z0=2.0, z1=15., w=.40, joint='#160609', gr=1, vx=540, y0=None, tons=TONS, pas=.30, bas=1400):
    """val(X, Z) → 0 plein soleil … 1 dans l'ombre. Les pierres sont irrégulières, le joint reste sombre."""
    B = {}; z = z0; j = 0; n = len(tons)-1
    while z < z1:
        dz = max(pas, z*.055); X = (vx+80)*z/f+w; i = 0; x = -X-w*(.5 if j % 2 else 0); r = random.Random(gr*999+j)
        while x < X:
            l = w*r.uniform(.78, 1.22)*max(1, z/9); xm, zm = x+l/2, z+dz/2; v = val(xm, zm)+r.uniform(-.10, .10); c = tons[max(0, min(n, round(v*n)))]
            q = [(x+.022*w*2, z+.03), (x+l-.03, z+.03), (x+l-.03, z+dz*.93), (x+.022*w*2, z+dz*.93)]; q = [(vx+f*(a+.03*r.uniform(-1, 1))/b, hy+f*h/b) for a, b in q]; (a, b), (c_, d), (e_, f_), (g_, k) = q; m = lambda u, v_: ((u[0]+v_[0])/2, (u[1]+v_[1])/2); M = [m(q[t_], q[(t_+1) % 4]) for t_ in range(4)]
            k_ = .72; s = 'M'
            for t_ in range(4):
                P0, Q0, P1 = M[t_-1], q[t_], M[t_]; a0 = (mix(P0[0], Q0[0], k_), mix(P0[1], Q0[1], k_)); a1 = (mix(P1[0], Q0[0], k_), mix(P1[1], Q0[1], k_)); s += f'{"" if t_ == 0 else "L"}{a0[0]:.1f} {a0[1]:.1f}Q{Q0[0]:.1f} {Q0[1]:.1f} {a1[0]:.1f} {a1[1]:.1f}'
            B.setdefault(c, []).append(s+'Z'); x += l
        z += dz; j += 1
    yh = hy+f*h/z if y0 is None else y0
    return R(-20, yh, 1120, bas-yh, joint)+''.join(p(''.join(v), c) for c, v in B.items())
def axe(l0=.55, l1=.16, dur=1.): return lambda X, Z: min(1, max(0, (abs(X)/(l0+l1*Z)-.35)*dur))
def rond_lum(cx, cz, rx, rz, coeur=.35): return lambda X, Z: min(1, max(0, (math.hypot((X-cx)/rx, (Z-cz)/rz)-coeur)/(1.25-coeur)))


# ------------------------------------------------------------ la foule : autant de têtes que la scène en demande
def rangs(y0, y1, k0, k1, n, f0=.75, f1=0.): return [(mix(y0, y1, u**1.35), mix(k0, k1, u**1.2), mix(f0, f1, u)) for u in [i/(n-1) for i in range(n)]]
def dense(L, lum=PEAU, coul=NUI, coul2=BOR, t=1., trou=0, gr=5, pas=66, penche=0., x0=-60, x1=1140):
    """Rangs serrés, de dos, du fond vers nous. trou(k, y) : demi-largeur laissée libre au centre. penche : tout le monde tourne la tête du même côté."""
    s = ''
    for j, (y, k, f) in enumerate(L):
        c, l = teinte(coul, coul2, f), teinte(lum, coul2, .22+f*.35); n = int((x1-x0)/(pas*k))+2; tr_ = trou(k, y) if trou else 0
        for i in range(-n//2, n//2+1):
            x = AX+(i+(.5 if j % 2 else 0))*pas*k+11*k*_al(gr+j, i)
            if tr_ and abs(x-AX) < tr_: continue
            if not x0-60*k < x < x1+60*k: continue
            q = tete(0, 0, 1, (0, 0, 2, 0, 3, 1, 0)[int(3.5+3.49*_al(gr+j+70, i))], c, l); q = q.replace('M-60 2600V900C-60 200 -58 70', 'M-66 330C-62 200 -58 70').replace('58 70 60 200 60 2600H-60Z', '58 70 62 200 66 330Q0 345 -66 330Z') if trou else q; a = penche*(12+8*_al(gr+3, i+j)); kk = k*(1+.10*_al(gr+9, i+j)); s += g(f'translate({x+a*k*.8:.1f} {y+15*k*_al(gr+j+40, i)+2.2*k*S(1.7*t+i):.1f}) rotate({a+3.5*_al(gr+13, i*3+j):.1f}) scale({kk:.3f})', q)
    return s
def maisons(L, c, toit, fen, lum=None, ca=IVO, al=()): return ''.join(maison(x, y, w, h, c, toit, fen, i, al if i % 2 else (), ca=ca) for x, y, w, h, i in L)
def chute(x, y, k, r, c, lum): return A1.tricorne(x, y, k, c, lum, r)


# ------------------------------------------------------------ le panier et son paquet de linge : pas de visage
def berceau(x, y, k=1., L=1., t=0., oeil=0.):
    """Le nouveau-né dans son panier : sa tête, sa joue sur le linge, son poing. oeil : il ouvre les yeux."""
    q = lambda c: teinte(NN, c, L); F = forme([(-226, -84, 1), (226, -84, 1), (198, -28), (166, 0, 1), (-166, 0, 1), (-198, -28)])
    s = el(0, 2, 186, 12, NN, op=.8)+p(forme([(-222, -86, 1), (-206, -112), (-120, -104), (0, -100), (120, -106), (208, -114), (222, -86, 1)]), q('#5c211f'))+g('translate(2 -88) scale(1.12)', A1.bebe(1., t, 1-L, oeil))
    s += p(F, q('#7a3b30'))+clip(F, ''.join(R(-250+i*38+(19 if j % 2 else 0), -82+j*17, 20, 15, q(('#a8584b', '#8a3f35')[(i+j) % 2])) for i in range(14) for j in range(6)))
    s += ''.join(el(-218+i*24.2, -85, 14.5, 9, q(('#b9705f', '#8a4a40')[i % 2])) for i in range(19))+p('M-208 -88Q-180 -97 0 -97T208 -88', 'none', q(PEAU), 3)
    return g(f'translate({x} {y}) scale({k})', s)
def panier(x, y, k=1., L=1.):
    """Un nouveau-né emmailloté, vu de derrière le bonnet : on devine l'enfant, on ne voit pas de visage."""
    q = lambda c: teinte(NN, c, L); co = forme([(-96, -84, 1), (-108, -130), (-92, -172), (-46, -192), (20, -192), (92, -172), (150, -136), (184, -96), (186, -84, 1)]); s = p(co, q(CREME))
    s += clip(co, p(forme([(-120, -112), (-20, -132), (80, -122), (200, -92), (200, -60), (-120, -60)]), q(RS))+p(forme([(-60, -200), (30, -160), (110, -128), (190, -100), (190, -112), (120, -142), (40, -176), (-40, -210)]), q('#e6c2b2'))+''.join(tr(d, q('#cf9a87'), 3.5) for d in ('M-70 -176Q-10 -140 60 -132', 'M-84 -140Q-30 -118 30 -112', 'M20 -184Q80 -150 130 -118')))
    s += p(forme([(-92, -84, 1), (-104, -128), (-86, -176), (-66, -170), (-80, -128), (-70, -84, 1)]), q('#b9705f'))
    s += ''.join(el(-140+64*C(a), -132+60*S(a), 15, 14, q((IVO, PEAU)[i % 2])) for i, a in enumerate([2*PI*i/20 for i in range(20)]))+el(-140, -132, 60, 56, q(CREME))+''.join(tr(f'M{-140+12*C(a):.1f} {-132+11*S(a):.1f}L{-140+44*C(a):.1f} {-132+41*S(a):.1f}', q('#dba28f'), 3) for a in [2*PI*i/11 for i in range(11)])+el(-140, -132, 10, 9, q(RD))
    F = forme([(-212, -100, 1), (212, -100, 1), (188, -34), (156, 0, 1), (-156, 0, 1), (-188, -34)]); s += p(F, q('#7a3b30'))+clip(F, ''.join(R(-230+i*38+(19 if j % 2 else 0), -98+j*17, 20, 15, q(('#a8584b', '#8a3f35')[(i+j) % 2])) for i in range(13) for j in range(7)))
    s += ''.join(el(-206+i*23, -101, 14, 9, q(('#b9705f', '#8a4a40')[i % 2])) for i in range(19)); s += p(f'M-196 -104Q-170 -114 0 -114T196 -104', 'none', q(PEAU), 3)
    return g(f'translate({x} {y}) scale({k})', el(0, 2, 176, 12, NN, op=.8)+s)
def feu(x, y, k=1., t=1., gr=1):
    s = ''.join(g(f'rotate({a})', R(-62, -9, 124, 18, '#2a0b10')+R(-62, -9, 124, 5, '#a8584b')) for a in (18, -16, 4))
    for n, (w, h, c) in enumerate(((58, 176, '#a8392f'), (46, 142, '#d9674a'), (33, 106, '#f0a586'), (18, 66, IVO))): s += p(forme([(-w, -4), (-w*1.05, -h*.24), (-w*.62, -h*.42), (-w*.70, -h*.68, 1), (-w*.22, -h*.56), (w*.10, -h, 1), (w*.34, -h*.58), (w*.80, -h*.70, 1), (w*.72, -h*.36), (w*1.06, -h*.20), (w, -4), (0, 6)]), c)
    return g(f'translate({x} {y}) scale({k})', s+''.join(el(70*_al(gr, i), -150-190*abs(_al(gr+1, i)), 2.6, 3.4, '#f0a586') for i in range(16)))
def ciel_rond(x, y, L, fond_): return R(-20, -20, 1120, 1440, fond_)+cercles(x, y, L)
def nuees(L, c): return ''.join(p(f'M{x-w} {y}Q{x-w*.4} {y-h*1.6} {x+w*.1} {y-h*.7}T{x+w} {y}Q{x+w*.2} {y+h*.5} {x-w} {y}Z', c) for x, y, w, h in L)
def soleil(x, y, r, coul=('#7a2326', '#8f2d27', '#a53a2d', '#ba4d3b', '#cc6b56'), pas=.42, fond_='#66191d'): n = len(coul); return ciel_rond(x, y, [(r*(1+pas*(n-i)), c) for i, c in enumerate(coul)]+[(r, IVO)], fond_)
__all__ = [n for n in dir() if not n.startswith('__')]+['_al']

_mir = CO.mirabelle                                                             # le seul jaune de l'épisode : les mirabelles
CO.mirabelle = lambda *a, **k: _mir(*a, **k).replace(RD, '#d3932a').replace(RS, '#efc04c').replace(RB, '#6b2a14').replace(PA, '#fbe9b0')
