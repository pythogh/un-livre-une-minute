"""12 : l'escalier. Un vrai couloir (lambris, papier peint, main courante, poutres) et une vraie porte, à l'échelle ; la sonnette est petite, à côté.
Tout se mesure depuis le mur du fond : k = 1 au fond, KP devant nous ; h = hauteur au-dessus des marches."""
import math
from functools import lru_cache
import numpy as np
from affiches import p, tr, el, g, clip, poly, INK, OCRE, SABLE, CREAM, NOIX, BRUN
ROUGE, BORDEAUX = '#d0142c', '#8f1424'
MUR, LAMBRIS, MOTIF, MOTIFC = '#423625', '#463330', '#372c24', '#94702f'
mix = lambda a, b, k: a+(b-a)*k
def doux(a, b, t): f = max(0., min(1., (t-a)/(b-a))); return f*f*(3-2*f)
def smooth5(a, b, t): f = max(0., min(1., (t-a)/(b-a))); return f**3*(f*(6*f-15)+10)


MINI, SOLU = .075, 2514                                     # l'échelle du 13 dans ce mur : la porte fait neuf fois la sonnette
YB, PF, KP = 470, 163.5, 7.3                                # pied de la porte, pente, premier plan
OX, OY = 500-852*MINI, YB-SOLU*MINI
XG, XD, VX, VY = 400, 680, 540, YB-PF
N12 = 12; RHO = KP**(-1/N12); SM = N12; HL, HC = (SOLU-1010)*MINI, 290
kk = lambda s: KP*RHO**s
y12 = lambda s: VY+PF*kk(s) if s <= SM else YB-(s-SM)*26
def bords(y): k = max(1, (y-VY)/PF); return VX+(XG-VX)*k, VX+(XD-VX)*k
def P(cote, k, h, e=0): return VX+cote*(140-e)*k, VY+(PF-h)*k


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
        s = v*(n*SM+6)-6; i = math.floor(s); f = s-i; f2 = f*1.45*.55/.8 if f < .55 else .55*1.45*.55/.8+(f-.55)*(1-.55*1.45*.55/.8)/.45
        lis = doux(.80, .88, v); y = mix(y12(i+f2), y12(s), lis); l, r = bords(y); jag = (.020 if f < .55 else .020*(1-(f-.55)/.45*2))*(1-lis)   # la tête reste ronde
        P.append(((l+r)/2+(x*.60-.03+jag+inc*v)*(r-l), y))
    return p(poly(P), INK)


def fleur(c): return p('M0 -16Q11 -4 0 10Q-11 -4 0 -16ZM-3 12Q-20 8 -21 -8Q-5 -4 -3 12ZM3 12Q20 8 21 -8Q5 -4 3 12Z', c)+el(0, 20, 3, 3, c)


@lru_cache(None)
def prolonge():
    """La porte continue exactement au-dessus et au-dessous du cadre du 13 : on lit ses bords et on les prolonge."""
    import io, resvg_py, planches as Q, affiches as A
    from PIL import Image
    from anim_11_20 import plan1314
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1932 1360">{Q.riso.defs(3)}{A.TRAMES}{plan1314(32.08)}</svg>'
    im = np.asarray(Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=svg, width=1932, height=1360))).convert('RGB')).astype(int); s = ''
    for v, y0, y1 in ((im[2], -520, 15), (im[-3], 1359, 2514)):
        i = 850
        for j in range(851, 1933):
            if j == 1932 or np.abs(v[j]-v[j-1]).sum() > 10:
                if j-i >= 5: s += p(f'M{i} {y0}H{j+1}V{y1}H{i}Z', '#%02x%02x%02x' % tuple(v[(i+j)//2]))
                i = j
    return s


def fond_():
    """Le mur du bout, autour de la scène du 13 : même papier, même lambris, la porte en entier."""
    s = p('M-481 -1400H3260V2514H-481Z', MUR)
    s += p('M1 955L-58 991H1Z', OCRE)
    for m in range(-20, 13):
        for i in range(-3, 17):
            x, y = 200*i+(100 if m % 2 == 0 else 0), 70+72*m
            if y < 960 and not 745 < x < 2040 and not (0 <= x < 770 and y > 0): s += g(f'translate({x} {y}) scale(1.22)', fleur(MOTIF))
    for x0, x1 in ((-481, 780), (2010, 3260)):
        s += p(f'M{x0} 990H{x1}V2514H{x0}Z', LAMBRIS)+p(f'M{x0} 990H{x1}V1018H{x0}Z', INK)+p(f'M{x0} 1028H{x1}V1040H{x0}Z', SABLE)+p(f'M{x0} 2400H{x1}V2514H{x0}Z', INK)
        s += ''.join(tr(f'M{x} 1085H{x+(126 if x == -137 else 149)}V2330H{x}Z', BRUN, 8) for x in range(int(x0//192)*192+55, x1-60, 192) if x > x0)
    s += p('M770 -600H2014V2514H770Z', INK)+p('M801 -569H1983V2514H1964V-550H820V2514H801Z', BRUN)
    s += p('M852 -518H1932V2514H852Z', '#bc2332')+p('M852 -518H1932V34L852 580Z', '#612028')
    s += prolonge() + p('M852 1900H1932V1938H852Z', LAMBRIS)
    return s


DEBUT, FIN12 = 30.72, 33.45
def approche(t):
    """Une longue montée, lente, vers la porte ; puis, quand la sonnette a tinté au loin, on va jusqu'à elle."""
    a, b, c = math.log(.56), math.log(1.30), math.log(1/MINI); u = max(0., min(1., (t-DEBUT)/1.95)); return math.exp(a+(b-a)*(u*1.18-.18*u*u*u)+(c-b)*smooth5(32.26, FIN12, t))


def cam12(t, s=None):
    Z = approche(t); k = smooth5(32.10, FIN12, t); inc = -6*(1-k); fx, fy = OX/(1-MINI), OY/(1-MINI)
    b_ = 6*math.sin(8.2*(t-DEBUT))*(1-k)*doux(30.9, 31.2, t)
    if s is not None: return g(f'translate({fx:.2f} {fy+b_:.2f}) scale({Z:.4f}) translate({-fx:.2f} {-fy:.2f}) rotate({inc:.2f} 540 560)', s)
    a = math.radians(inc); return lambda X, Y: (fx+Z*(540+(X-540)*math.cos(a)-(Y-560)*math.sin(a)-fx), fy+b_+Z*(560+(X-540)*math.sin(a)+(Y-560)*math.cos(a)-fy))


def escalier(t, scene):
    from anim_11_20 import melange
    if t >= FIN12: return scene
    Z = approche(t); K = [KP*RHO**i for i in range(-9, N12+1)]; n0 = K[0]
    nuit = lambda k: (1-max(0., min(1., math.log(max(k*Z, .3)/.62)/math.log(10))))**.62      # sa lumière ne va pas loin : au bout, la pénombre
    ton = lambda c, k, f='#1b1518': melange(c, f, min(1, nuit(k)))
    s = p('M-9000 -9000H9000V9000H-9000Z', '#1b1518')
    for a, b in zip(K[:-1], K[1:]): s += p(poly([P(-1, a, HC), P(1, a, HC), P(1, mix(a, b, .45), HC), P(-1, mix(a, b, .45), HC)]), ton('#3a2c31', a))
    lim = lambda k: ((HL+18)+((HL+165)*n0-HL-18)*(k-1)/(n0-1))/k
    for c in (-1, 1):
        for a, b in zip(K[:-1], K[1:]):
            b = b*.997 if b > 1 else 1; m = (a+b)/2; q = lambda h0, h1, col, h2=None, h3=None: p(poly([P(c, a, h0), P(c, b, h0), P(c, b, h1 if h2 is None else h2), P(c, a, h1)]), ton(col, m))
            s += q(HL, HC, MUR if c < 0 else '#2f2620')
            if c < 0: s += q(HL, lim(a), OCRE, lim(b))       # la lumière vient d'en bas, en biais
            for d in (.12, .62):
                u = mix(a, b, d)
                for j in range(5):
                    h = HL+20+34*j+(17 if d > .5 else 0)
                    if h > HC-22 or nuit(u) > .93: continue
                    X, Y = P(c, u, h); s += g(f'matrix({.42*u:.3f} {.42*u*c*(PF-h)/140:.3f} 0 {.46*u:.3f} {X:.1f} {Y:.1f})', fleur(ton((MOTIFC if h < lim(u)-6 else MOTIF) if c < 0 else '#251d1a', u, '#1b1518')))
            s += q(0, HL, LAMBRIS if c < 0 else '#30242a')+q(0, 9, INK)+q(HL-7, HL, INK)+q(HL, HL+5, SABLE if c < 0 else BRUN)+q(HC-9, HC, INK)
            u, v = mix(a, b, .14), mix(a, b, .86); s += p(poly([P(c, u, 20), P(c, v, 20), P(c, v, HL-18), P(c, u, HL-18)]), 'none', ton(BRUN if c < 0 else '#54402f', m), 1.5*u)
    for i in range(-9, N12):                                 # contremarche sombre, giron de lumière, un filet au nez
        y0, y1 = y12(i), y12(i+1); ym = mix(y0, y1, .55); (a, b), (c, d), (e, f) = bords(y0), bords(ym), bords(y1); h = y0-y1; m = kk(i)
        s += p(poly([(a, y0), (b, y0), (d, ym), (c, ym)]), ton(BORDEAUX, m))+p(poly([(c, ym), (d, ym), (f, y1), (e, y1)]), ton(OCRE, m))+p(poly([(c, ym-h*.05), (d, ym-h*.05), (d, ym+h*.045), (c, ym+h*.045)]), ton(SABLE, m))
    (a, b), (c, d) = bords(YB), bords(4200)
    s += p(poly([(mix(a, b, .80), YB), (b, YB), (d, 4200), (mix(c, d, .80), 4200)]), INK, op=.5)
    x = OX+852*MINI; l = 3.1/Z; q = (x-XG)/(XD-XG); yb = y12(N12-6); (a, b) = bords(yb); o = .42*(1-smooth5(32.3, 33.1, t))
    if o > .01: s += p(poly([(x-l, YB), (x+l, YB), (mix(a, b, q+.05), yb), (mix(a, b, q-.045), yb)]), CREAM, op=o)
    u = max(0, min(1, (t-DEBUT)/1.9)); n = .60*u+.40*sum(doux(a_, a_+.34, t) for a_ in (30.80, 31.18, 31.56, 31.94, 32.32))/5
    s += ombre12(mix(.30, .80, n), -.02+.012*math.sin(8.2*(t-DEBUT)))
    r = lambda h0, h1, e, col, a, b: p(poly([P(1, a, h0, e), P(1, b, h0, e), P(1, b, h1, e), P(1, a, h1, e)]), ton(col, (a+b)/2))
    for i in range(-9, N12, 2): X, Y = P(1, kk(i), 84, 8); X2, Y2 = P(1, kk(i), 70, 0); s += tr(f'M{X:.1f} {Y:.1f}L{X2:.1f} {Y2:.1f}', INK, 5*kk(i))
    for a, b in zip(K[:-1], K[1:]): s += r(80, 93, 9, INK, a, b)+r(83, 90, 9, OCRE, a, b)
    # le mur du fond et, dedans, la scène du 13 à sa vraie taille ; la pénombre recule quand on approche
    s += clip(f'M{XG} {VY+PF-HC}H{XD}V{YB}H{XG}Z', g(f'translate({OX} {OY}) scale({MINI})', fond_()+clip('M0 14H1932V1360H0Z', scene))+p('M300 100H800V600H300Z', '#1b1518', op=.80*(1-doux(32.0, 33.0, t))))
    # la porte ferme mal : un fil de lumière, qui ne s'éteint jamais et glisse sur les dernières marches
    s += p(f'M{x-l:.2f} {YB-226}H{x+l:.2f}V{YB}H{x-l:.2f}Z', CREAM)
    s = cam12(t, s); o = 1-doux(30.72, 31.25, t)
    return s+(p('M-10 -10H1100V1400H-10Z', '#241e21', op=o)+p(poly(fente(t)), CREAM) if o > 0 else '')


def fente(t=30.66):
    """Le rai de lumière à l'écran : c'est ce que devient le fil de la lame."""
    x = OX+852*MINI; l = 3.1/approche(t); f = cam12(t); return [f(x-l, YB-226), f(x+l, YB-226), f(x+l, YB), f(x-l, YB)]
