"""03 : la cellule est ouverte, personne ne la garde ; il y entre tout seul. Et l'escalier du 12."""
import math
import numpy as np
from affiches import p, tr, el, g, clip, poly, INK, OCRE, SABLE, CREAM, NOIX
ROUGE, BORDEAUX = '#d0142c', '#8f1424'
mix = lambda a, b, k: a+(b-a)*k
def doux(a, b, t): f = max(0., min(1., (t-a)/(b-a))); return f*f*(3-2*f)


def semelle(x, y, a, kx, ky, sg, c):
    from anim_11_20 import lissage
    d = p(poly(lissage([(-15, 6), (-19, -22), (-15, -48), (0, -60), (15, -50), (20, -24), (14, 4, 1), (-14, 6, 1)], 8)), c)+p(poly(lissage([(-13, 16, 1), (13, 14, 1), (14, 34), (0, 46), (-14, 35)], 8)), c)
    return g(f'translate({x:.1f} {y:.1f}) scale({kx*sg:.3f} {ky:.3f}) rotate({a:.1f})', d)


PORTE = 'M400 985V360Q400 215 550 215Q700 215 700 360V985Z'
PT = (468, 604)                                             # le coin de lumière par où l'on arrive et par où l'on repart
def cellule(t):
    from anim_11_20 import marcheur
    s = p('M-900 -900H2000V2200H-900Z', INK)+p('M-900 -900H2000V-250L-900 990Z', NOIX)
    s += p('M-900 985H2000V2200H-900Z', '#35262a')
    s += p('M400 985H700L1000 1400L1400 2000H-110L250 1400Z', SABLE)
    dedans = p('M380 200H720V990H380Z', OCRE)+p('M570 200L400 640V200Z', SABLE)+p('M380 990H720L690 930H415Z', SABLE)+p('M380 990L415 930V200H380Z', '#a9842c')
    dedans += p('M606 330H672V440H606Z', CREAM)+''.join(tr(f'M{x} 325V445', INK, 7) for x in (622, 639, 656))+tr('M606 330H672V440H606Z', INK, 8)
    # il marche vers le fond : profondeur z, régulière ; ses pas restent derrière lui, rouges
    z = .33+.67*min(1, max(0, (t-4.45)/1.75)) if t < 5.9 else .33+.67*(1-(1-min(1, (t-4.45)/1.75))**1.0)
    pas = .135; w = math.pi*(z-.33)/pas; sol = lambda z_: 640+310/z_
    m = 1-doux(6.05, 6.25, t); tr_ = ''
    for j in range(6):
        zj = .30+pas*(j+.5)
        if zj < z-.02:
            k = .40/zj; sg = 1 if j % 2 else -1; tr_ += semelle(548+sg*15/zj, sol(zj), sg*7, k*1.15, k*.80, sg, ROUGE)
    s += clip(PORTE, dedans)+tr_
    y = sol(z); h = .70*(y-640); lui = g(f'translate({548+3*math.sin(w)*m/z:.1f} {y:.1f}) scale({h/138:.4f})', marcheur(0, 1, 0, 1, 0, m, w))
    # la grille, qui finit de s'ouvrir toute seule
    th = math.radians(mix(60, 118, doux(4.55, 5.75, t))+1.5*math.sin(2.2*(t-5.7))*doux(5.7, 6, t))
    def q(u, v): X = 700-300*u*math.cos(th); Z = 300*u*math.sin(th); f = 1/(1-Z/1450); return 550+(X-550)*f, 640+(v-640)*f
    L_ = lambda *P: 'M'+'L'.join('%.1f %.1f' % q(*a) for a in P)
    cad = L_((0, 985), (0, 285), (1, 285), (1, 985))+'Z'; bar = [L_((k, 285), (k, 985)) for k in (.2, .4, .6, .8)]+[L_((0, v), (1, v)) for v in (520, 760)]
    gr = tr(cad, INK, 30)+''.join(tr(b, INK, 22) for b in bar)+''.join(tr(b, OCRE, 12) for b in bar)+tr(cad, OCRE, 16)
    s += (gr+lui if z < .97 and y > 1010 else lui+gr)
    Z = 13**(1-doux(4.08, 5.12, t))*15**doux(6.30, 7.02, t)
    return g(f'translate({mix(PT[0], 540, 0 if Z < 1.001 else min(1, math.log(Z)/2.5)):.1f} {mix(PT[1], 680, 0 if Z < 1.001 else min(1, math.log(Z)/2.5)):.1f}) scale({Z:.4f}) translate({-PT[0]} {-PT[1]})', s)


def smooth5(a, b, t): f = max(0., min(1., (t-a)/(b-a))); return f**3*(f*(6*f-15)+10)


# ------------------------------------------------------------ 12
MINI, OX, OY = .17, 376, 236                                # la scène du 13, au bout de l'escalier : porte rouge et sonnette
YB, RHO, N12 = OY+1360*MINI, .765, 11
BAS = YB+(1500-YB)
y12 = lambda s: 425+(1500-425)*RHO**s if s <= SM else YB-(s-SM)*40
SM = math.log((YB-425)/(1500-425))/math.log(RHO)
def bords(y): k = (y-YB)/(1500-YB); return mix(OX, -420, k), mix(OX+1932*MINI, 1500, k)


def ombre12(n, inc):
    """Son ombre, cassée par chaque marche ; il tient la hache."""
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    d = [(.21, -.2), (.25, .26), (.17, .55), (.235, .79), (.15, .865), (.062, .885), (.088, .915), (.092, .95), (.066, .985), (0, 1.0)]
    corps = Polygon([(-x, v) for x, v in d]+[(x, v) for x, v in d[::-1][1:]])
    U = unary_union([corps, Polygon([(.19, .82), (.25, .79), (.40, .56), (.37, .50), (.31, .53), (.15, .70)]), Polygon([(.345, .40), (.385, .40), (.435, .80), (.395, .80)]),
                     Polygon([(.375, .635), (.455, .635), (.56, .585), (.625, .68), (.60, .79), (.47, .765), (.39, .77)])]).buffer(.012).buffer(-.02).buffer(.008)
    c = np.array(U.exterior.coords); o = []
    for a, b in zip(c[:-1], c[1:]):
        k = max(2, int(np.hypot(*(b-a))/.004)); o += [tuple(a+(b-a)*i/k) for i in range(k)]
    P = []
    for x, v in o:
        s = v*n*SM; i = math.floor(s); f = s-i; f2 = f*1.45*.55/.8 if f < .55 else .55*1.45*.55/.8+(f-.55)*(1-.55*1.45*.55/.8)/.45
        lis = doux(.80, .88, v); y = mix(y12(i+f2), y12(s), lis); l, r = bords(y); jag = (.020 if f < .55 else .020*(1-(f-.55)/.45*2))*(1-lis)   # la tête reste ronde
        P.append(((l+r)/2+(x*.62+jag+inc*v)*(r-l), y))
    return p(poly(P), INK)


def escalier(t, scene):
    k = smooth5(30.86, 32.08, t); VX, VY = OX+966*MINI, 372
    A, B_ = (OX, OY), (OX+1932*MINI, OY); C, D_ = (OX+1932*MINI, YB), (OX, YB)
    ray = lambda P, e: (VX+(P[0]-VX)*e, VY+(P[1]-VY)*e)
    s = p('M-2500 -2500H3500V3500H-2500Z', INK)
    def pan(P, Q_, cs):                                      # un mur : de grands rayons qui filent vers la porte
        o = ''; n = len(cs)
        for i, c in enumerate(cs):
            a = (mix(P[0], Q_[0], i/n), mix(P[1], Q_[1], i/n)); b = (mix(P[0], Q_[0], (i+1)/n), mix(P[1], Q_[1], (i+1)/n)); o += p(poly([a, b, ray(b, 14), ray(a, 14)]), c)
        return o
    s += pan(D_, A, ('#35262a', NOIX, '#35262a', INK))+pan(B_, C, (INK, INK, '#2d2226', INK))+pan(A, B_, (INK, '#2d2226', INK))
    # les marches : contremarche sombre, giron de lumière, un filet au nez
    for i in range(0, 13):
        y0, y1 = y12(i), y12(min(i+1, SM)); ym = mix(y0, y1, .55)
        if y0 <= YB+.5: break
        (a, b), (c, d), (e, f) = bords(y0), bords(ym), bords(y1); h = (y0-y1)
        s += p(poly([(a, y0), (b, y0), (d, ym), (c, ym)]), BORDEAUX)+p(poly([(c, ym), (d, ym), (f, y1), (e, y1)]), OCRE)+p(poly([(c, ym-h*.05), (d, ym-h*.05), (d, ym+h*.045), (c, ym+h*.045)]), SABLE)
    # l'ombre d'un côté, comme dans tout l'épisode
    u = max(0, min(1, (t-30.72)/1.30)); n = .60*u+.40*sum(doux(a, a+.26, t) for a in (30.72, 30.98, 31.24, 31.50, 31.76))/5
    (a, b), (c, d) = bords(YB), bords(1500)
    s += p(poly([(mix(a, b, .80), YB), (b, YB), (d, 1500), (mix(c, d, .80), 1500)]), INK, op=.55)
    s += ombre12(mix(.42, .985, n), -.035+.012*math.sin(12.1*(t-30.72)))
    s += g(f'translate({OX} {OY}) scale({MINI})', clip('M0 0H1932V1360H0Z', scene))+tr(f'M{OX} {YB}V{OY}H{B_[0]:.1f}V{YB:.1f}', INK, 9*(1-k)) if k < 1 else ''
    rai = 1-doux(31.10, 31.60, t); x = OX+852*MINI           # le rai de lumière, au bord de la porte
    if rai > 0: s += p(f'M{x-5*rai:.1f} {OY+4}H{x+5*rai:.1f}V{YB}H{x-5*rai:.1f}Z', CREAM)
    if k >= 1: return scene
    Z = (1/MINI)**k; inc = -7*(1-k); j = (Z-1)/(1/MINI-1); fx, fy = OX/(1-MINI), OY/(1-MINI)   # le point qui ne bouge pas pendant la montée
    b_ = 7*math.sin(12.1*(t-30.72))*(1-k)*doux(30.8, 31, t)
    s = g(f'translate({fx:.2f} {fy+b_:.2f}) scale({Z:.4f}) translate({-fx:.2f} {-fy:.2f}) rotate({inc:.2f} 540 560)', s)
    o = 1-doux(30.70, 31.02, t)
    return s+(p('M-10 -10H1100V1400H-10Z', INK, op=o)+p(poly(fente()), CREAM) if o > 0 else '')


def fente():
    """Le rai de lumière à l'écran, au tout début du 12 : c'est ce que devient le fil de la lame."""
    x = OX+852*MINI; a = math.radians(-7); f = lambda X, Y: (540+(X-540)*math.cos(a)-(Y-560)*math.sin(a), 560+(X-540)*math.sin(a)+(Y-560)*math.cos(a))
    return [f(x-5, OY+4), f(x+5, OY+4), f(x+5, YB), f(x-5, YB)]
