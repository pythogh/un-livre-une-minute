"""Livre 7 · la chambre 101 (24 à 28) : une cave de carrelage, très loin sous terre ; quelques tuyaux ; une table couverte d'un tapis de feutre, la cage dessus (roman, III, 5). Rien d'autre.
Tout vient de la lumière : une seule lampe se balance ; son rond glisse sur le mur, l'ombre part de l'autre côté, le reste est noir. Elle faiblit chaque fois que l'ombre change."""
from commun import *
from affiche import _f, clip
from volume import *
def _r(x, y, w, h): return f'M{x:.1f} {y:.1f}h{w:.1f}v{h:.1f}h{-w:.1f}Z'
def tuyau(d, e, dec=(0, -1)):
    """Un tuyau rond : trois tons, un reflet."""
    return tr(d, '#04090b', e+9)+tr(d, '#0f444b', e)+g(f'translate({dec[0]*e*.18:.1f} {dec[1]*e*.18:.1f})', tr(d, '#1b6a70', e*.45)+g(f'translate({dec[0]*e*.10:.1f} {dec[1]*e*.10:.1f})', tr(d, '#4fb9b8', max(2, e*.10))))
def balance(t):
    """L'angle de la lampe, de -1 à 1 ; elle se calme quand la cage est devant nous."""
    return math.sin(math.tau*(t-57.35)/2.7)*mix(mix(1, .55, rampe(61.0, 62.6, t)), .16, rampe(63.0, 64.4, t))
def faible(t): return sum(math.sin(math.pi*_f(a-.08, b+.08, t)) for a, b in ((58.42, 58.80), (59.18, 59.60), (60.18, 60.72)))
def _mur():
    r = random.Random(101); s = ''; c = 72
    for _ in range(90): i, j = r.randrange(-12, 27), r.randrange(-14, 13); s += p(_r(i*c, 950-(j+1)*c, c, c), r.choice(['#071518', '#071518', TC]), op=round(r.uniform(.05, .15), 3))
    d = ''.join(f'M{i*c} -1200V950' for i in range(-14, 30))+''.join(f'M-1000 {950-j*c}H2100' for j in range(0, 30)); s += tr(d, '#0a2c31', 3.4, .72)+g('translate(2.4 2.4)', tr(d, TC, 1.2, .16))
    return s
MUR = _mur()
def rond_(x, y, a, b, rot): return poly([(x+a*math.cos(u)*math.cos(rot)-b*math.sin(u)*math.sin(rot), y+a*math.cos(u)*math.sin(rot)+b*math.sin(u)*math.cos(rot)) for u in np.linspace(0, math.tau, 72, endpoint=False)])
def mur101(t):
    a = balance(t); x, y, rot = 540+185*a, 478-16*abs(a), .16*a; s = p(_r(-2500, -2500, 6000, 3460), '#06161a')
    for k, c in ((1.34, '#0a2a2f'), (1.17, '#114a50'), (1.0, TF), (.88, TU)): s += p(rond_(x, y, 480*k, 400*k, rot), c)
    return s+p(rond_(x, y-30, 300, 240, rot), '#4fc3c2', op=.55)+MUR+faisceau101(t)
def lampe(a): w = .34*a; lx, ly = 540+430*math.sin(w), -300+430*math.cos(w); return lambda x, y: (lx+x*math.cos(w)+y*math.sin(w), ly-x*math.sin(w)+y*math.cos(w))
def faisceau101(t):
    """Le faisceau, derrière l'ombre des bêtes : elle reste d'un noir plein."""
    a = balance(t); u = lampe(a); mx, my = 540+185*a, 478; return p(poly([u(-46, 18), u(46, 18), (mx+455, my+110), (mx+250, 905), (mx-250, 905), (mx-455, my+110)]), TC, op=.085)
def devant101(t):
    """Les tuyaux, la lampe, le sol."""
    a = balance(t); s = tuyau('M-1000 58H2100', 34)+tuyau('M-1000 108H2100', 15)+tuyau('M62 58V950', 26, (-1, 0))+''.join(p(_r(x-9, 34, 18, 52), '#04090b') for x in (-300, 214, 870, 1240))+''.join(p(_r(40, y, 44, 16), '#04090b') for y in (250, 700))
    X = lambda x, y: 540+(x-540)*(1+(y-966)/534*2); Y = [966, 1000, 1042, 1096, 1166, 1258, 1380, 1540]; r = random.Random(7); s += p(_r(-2500, 960, 6000, 4000), '#081c20')
    q = p(_r(-2500, 960, 6000, 4000), '#16565c')
    for y0, y1 in zip(Y, Y[1:]):
        for i in range(-9, 10):
            if r.random() < .30: q += p(poly([(X(540+i*110, y0), y0), (X(650+i*110, y0), y0), (X(650+i*110, y1), y1), (X(540+i*110, y1), y1)]), r.choice(['#124a50', '#1b666c']))
    x = 540+300*a; s += p(rond_(x, 1190, 640, 190, .03*a), '#0d3237')+clip(rond_(x, 1190, 500, 140, .03*a), q)
    s += ''.join(tr(f'M-2500 {y}H3500', '#051114', 4) for y in Y)+''.join(tr(f'M{540+i*110} 966L{540+i*330} 1500', '#051114', 4) for i in range(-9, 10))+p(_r(-2500, 950, 6000, 16), '#04090b')
    # la lampe : un fil, un abat-jour de tôle
    u = lampe(a)
    return s+tr('M%.1f %.1fL%.1f %.1f' % (540, -300, *u(0, -30)), '#04090b', 7)+p(poly([u(-14, -40), u(14, -40), u(22, -22), u(58, 12), u(58, 20), u(-58, 20), u(-58, 12), u(-22, -22)]), '#04090b')+tr('M%.1f %.1fL%.1f %.1f' % (*u(-24, -18), *u(-54, 10)), '#2a9a9c', 4)+p(poly([u(24*math.cos(k), 20+13*math.sin(k)) for k in np.linspace(0, math.pi, 12)]), PA)
def noir101(t, q, op=1.):
    """Le noir qui entoure la lumière et bouge avec elle, par-dessus tout, cage comprise."""
    k = mix(1, 1.16, q); x = 540+150*balance(t)*mix(1, .7, q); s = g(f'translate({x:.1f} {mix(600, 660, q):.1f}) scale({k:.3f})', p(_r(-2600, -2600, 5200, 5200), 'url(#nuit101)', op=round(op, 3))); f = faible(t)*op
    return s+(p(_r(-20, -20, 1120, 1420), '#03090b', op=round(.62*f, 3)) if f > .01 else '')


def tapis(cam, t):
    """Le tapis de feutre : il couvre la table et retombe devant, avec ses plis. L'ombre de la cage y tourne avec la lampe."""
    y = -.030; n = 40; X = np.linspace(-.735, .735, n+1); bas = lambda x: y-.17-.018*math.sin(9*x+1)-.010*math.sin(23*x); s = cam.face([(-.735, y, -.43), (.735, y, -.43), (.735, y, .385), (-.735, y, .385)], '#1c6f74')
    for i in range(n):
        a, b = X[i], X[i+1]; k = .5+.5*math.sin(26*(a+b)/2+2*math.sin(5*a)); s += cam.face([(a, y, -.432), (b+.002, y, -.432), (b+.002, bas(b), -.436), (a, bas(a), -.436)], teinte('#0b3439', '#19666b', k))
    s += cam.fil([(x, y, -.432) for x in (-.735, 0, .735)], '#5cc6c5', .006)+cam.fil([(x, bas(x)+.012, -.437) for x in X], '#2a9a9c', .004); d = -.20*balance(t)
    return s+cam.face([(-.37, y+.001, -.25), (.37, y+.001, -.25), (.37+d, y+.001, .30), (-.37+d, y+.001, .30)], '#051114', op=.62)
