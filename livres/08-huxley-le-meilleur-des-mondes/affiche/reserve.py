"""Livre 8 · plans 15 à 20 : le sol de la réserve. Tout est posé une fois pour toutes et bouge avec la plaine ; seules les pointes des herbes suivent le vent.
c(jour, orage, scène) : les mêmes formes changent de couleur d'un plan à l'autre, aucune n'apparaît ni ne disparaît."""
from commun import *
from affiche import _f
Y0, Y1 = 752, 1500
_G, _D = (np.array(list(bez(d, 80))) for d in ('M496 752C456 880 390 1100 250 1500', 'M584 752C624 880 690 1100 830 1500'))      # le sable clair
_GE, _DE = (np.array(list(bez(d, 80))) for d in ('M470 752C420 880 320 1100 120 1500', 'M610 752C660 880 760 1100 960 1500'))    # la terre au bord
_x = lambda P, y: float(np.interp(y, P[:, 1], P[:, 0]))
def ech(y): return (_x(_D, y)-_x(_G, y))/580                     # l'échelle à cette hauteur : 1 tout près, .15 à la crête
def pos(u, y): a, b = _x(_G, y), _x(_D, y); return (a+b)/2+u*(b-a)/2      # u : -1 et 1 sont les bords du sable
def prof(q): return Y0+(Y1-Y0)*(math.exp(2.1*q)-1)/(math.exp(2.1)-1)      # q : 0 la crête, 1 tout près ; plus serré au loin
def sol_crete(x): return 750+abs(x-540)**1.9*.00021
def _bord(P, seed, amp):
    r = random.Random(seed); O = [tuple(P[0])]
    for y in [prof(q) for q in np.linspace(.03, 1, 38)]: O.append((_x(P, y)+r.uniform(-amp, amp)*ech(y), y))
    return O
_SABLE = lissage([(x, y, 1) if i in (0,) else (x, y) for i, (x, y) in enumerate(_bord(_G, 1, 13)+_bord(_D, 2, 13)[::-1])], 4)
_TERRE = lissage([(x, y, 1) if i in (0,) else (x, y) for i, (x, y) in enumerate(_bord(_GE, 3, 24)+_bord(_DE, 4, 24)[::-1])], 4)
def _lentille(x, y, w, h, pente=0.): return f'M{x-w:.1f} {y-pente*w:.1f}Q{x-w*.2:.1f} {y-h:.1f} {x+w:.1f} {y+pente*w:.1f}Q{x+w*.1:.1f} {y+h*.7:.1f} {x-w:.1f} {y-pente*w:.1f}Z'
def _pose():
    r = random.Random(16); K = dict(rides=[], clair=[], pas=[], pierres=[], terre=[], herbe=[], agaves=[])
    for i in range(120): y = prof(r.uniform(.02, 1)); e = ech(y); K['rides' if i % 3 else 'clair'].append(_lentille(pos(r.uniform(-.84, .84), y), y, r.uniform(22, 78)*e, r.uniform(3, 6.5)*e, r.uniform(-.03, .03)))
    for sg in (-1, 1):                                           # deux ornières de charrette, usées par endroits
        q = .02
        while q < 1:
            q2 = min(1.04, q+r.uniform(.16, .34)); N = max(4, int((q2-q)*46)); L = [prof(v) for v in np.linspace(q, q2, N)]; g_ = [(pos(sg*.60-r.uniform(.022, .046)*min(1, i*.7, (N-1-i)*.7), y), y) for i, y in enumerate(L)]; d_ = [(pos(sg*.60+r.uniform(.022, .046)*min(1, i*.7, (N-1-i)*.7), y), y) for i, y in enumerate(L)]
            K['rides'].append(poly(lissage(g_+d_[::-1], 3))); q = q2+r.uniform(.006, .014)
    q, n = .055, 0                                               # ses pas, seuls, du bord de l'image jusqu'à lui
    while q < 1:
        y = prof(q); e = ech(y); x = pos(.27*S(q*4.2)*min(1, q*3), y)+(17 if n % 2 else -17)*e; o = 1 if n % 2 else -1; K['pas'] += [poly(lissage([(x+o*u*e, y+w*e) for u, w in ((-1, -17), (7, -13), (9, -4), (5, 4), (-4, 4), (-8, -3), (-7, -12))], 4)), ell(x-o*.5*e, y+10.5*e, 5.6*e, 4.4*e)]; q += 58*e/(prof(q+.01)-y)*.01; n += 1
    def pierre(x, y, k): a = r.uniform(0, 6); P = [(x+k*(1+.2*S(a+i*2.1))*C(PI+i*PI/6), y-k*.66*(1+.2*S(a+i*1.7))*S(i*PI/6)) for i in range(7)]; K['pierres'].append((y, poly([(P[0][0], y)]+P[1:-1]+[(P[-1][0], y)]), x, k))
    for i in range(74):
        y = prof(r.uniform(.03, 1)); e = ech(y); sg = r.choice((-1, 1)); u = sg*r.gauss(1.12, .13) if i % 5 else r.uniform(-.9, .9); pierre(pos(u, y), y, (r.uniform(5, 15) if i % 5 else r.uniform(3, 7))*e)
    for i in range(46): q = r.uniform(.05, 1); y = prof(q); sg = r.choice((-1, 1)); e = ech(y); K['terre'].append(_lentille(pos(sg*r.uniform(1.9, 5.2), y), y, r.uniform(60, 210)*e, r.uniform(5, 12)*e, sg*.03))
    def touffe(x, y, n, h, w, ton):
        for _ in range(n): u = r.gauss(0, 1); K['herbe'].append((y, x+u*h*.22, h*r.uniform(.55, 1.1)*(1-.1*abs(u)), u*h*.20, w, ton))
    for q in np.linspace(.04, 1, 50):                            # l'herbe sèche déborde sur la terre du chemin
        for sg in (-1, 1): y = prof(q+r.uniform(-.008, .008)); e = ech(y); touffe(pos(sg*r.uniform(1.36, 1.56), y), y, r.randint(3, 6), r.uniform(28, 58)*e, 5.2*e, r.choice((1, 1, 2)))
    for i in range(130): y = prof(r.uniform(.04, 1)); e = ech(y); touffe(pos(r.choice((-1, 1))*r.uniform(1.75, 7), y), y, r.randint(3, 6), r.uniform(26, 54)*e, 5*e, r.choice((0, 0, 1)))
    for x in np.arange(-380, 1480, 11):                          # la crête : une frange, sauf là où il se tient
        x = x+r.uniform(-5, 5)
        if abs(x-540) > 84: touffe(x, sol_crete(x)+3, 2, r.uniform(7, 19), 2.6, 3)
    for x, q, k in ((262, .20, .9), (842, .27, 1.), (60, .34, 1.1), (1010, .15, .9), (118, .58, 1.05), (985, .62, 1.0), (408, .075, .8), (690, .10, .8)): y = prof(q); K['agaves'].append((y, x, k*(ech(y)*.9+.10), r.random()*6))
    K['herbe'].sort(key=lambda b: b[0]); K['pierres'].sort(key=lambda b: b[0]); return K
def ell(x, y, a, b): return f'M{x-a:.1f} {y:.1f}a{a:.1f} {b:.1f} 0 1 0 {2*a:.1f} 0a{a:.1f} {b:.1f} 0 1 0 {-2*a:.1f} 0Z'
_K = _pose()
def agave(x, y, k, a, v, c, l):
    """Une rosette de feuilles pointues, à contre-jour."""
    s = ''
    for i in sorted(range(9), key=lambda i: -abs(i-4)):
        an = (i-4)*.36+.05*S(a+i); L = (108-7*abs(i-4))*k*(1+.08*S(a*2+i*3)); tx, ty = x+L*S(an)+v*.10*k, y-L*C(an)*.86; mx, my = x+L*.5*S(an*1.15), y-L*.5*C(an*1.1); w = 10*k
        d = f'M{x-w*.6:.1f} {y:.1f}Q{mx-w:.1f} {my:.1f} {tx:.1f} {ty:.1f}Q{mx+w:.1f} {my:.1f} {x+w*.6:.1f} {y:.1f}Z'; s += p(d, c)+tr(f'M{mx-w*.55:.1f} {my:.1f}Q{(mx+tx)/2-w*.3:.1f} {(my+ty)/2:.1f} {tx:.1f} {ty:.1f}', l, max(.8, 2.6*k))
    return s
def village(c, E):
    """Au loin, à gauche : quelques maisons de terre, basses, en terrasses ; trois fenêtres allumées, une échelle."""
    a, b, f = c('#1c3f78', '#131f42', NN), c('#17356a', '#101a38', NN), c(PC, teinte(PF, PC, E), '#1b3a5e'); s = ''
    for x, y, w, h, q in ((40, 0, 78, 34, a), (92, 0, 70, 52, b), (148, 0, 74, 38, a), (104, -52, 42, 24, a), (206, 0, 46, 24, b), (-26, 0, 60, 22, b)): s += p(poly(lissage([(x, 774+y, 1), (x+1, 774+y-h+3), (x+4, 774+y-h, 1), (x+w-4, 774+y-h-1, 1), (x+w-1, 774+y-h+3), (x+w, 774+y, 1)], 4)), q)
    s += tr('M166 736h-8M176 736h8M84 740h-10', b, 3)+rect(60, 751, 7, 9, f)+rect(120, 736, 7, 10, f)+rect(190, 748, 7, 9, f)+tr('M140 772L150 716M148 772L158 716M142 762h8M144 750h8M146 738h8M148 726h8', c('#2a5596', '#1d2f5c', NN), 2)
    return s
def reserve(t, c, E, vent):
    """Le chemin et la terre autour. À dessiner sur la crête, sous la clôture et sous l'ombre de John."""
    v = vent-6; s = p(''.join(_K['terre']), c('#222f58', '#16234a', '#152248'))
    s += p(poly(_TERRE), c(PN, '#1b2c55', VN))+p(poly(_SABLE), c(PA, teinte('#22386a', BC, E*.7), VF))
    s += p(''.join(_K['rides']), c(PF, teinte('#1b2d59', BL, E), '#36757a'))+p(''.join(_K['clair']), c(PC, teinte('#2f4c88', PC, E), '#4f9592'))+p(''.join(_K['pas']), c('#b79d76', teinte('#16254c', BF, E), '#2a626b'))
    P = _K['pierres']; s += p(''.join(ell(x+k*.1, y+k*.34, k*1.05, k*.42) for y, _, x, k in P), c('#7d6a50', '#101c3c', '#143c48'), op=.8)+p(''.join(d for _, d, _, _ in P), c(PF, teinte('#38558f', PC, E), VE))+p(''.join(poly([(x-k*.86, y-k*.02), (x-k*.7, y-k*.42), (x+k*.1, y-k*.52), (x+k*.82, y-k*.30), (x+k*.92, y)]) for y, _, x, k in P), c('#8f7a5c', '#1c2f5c', '#2d6a72'))
    T = (c('#2e4070', '#1c2d58', '#1a2c50'), c('#3c4f7c', '#233765', '#1f4a58'), c(PN, teinte('#33508a', PC, E), '#357a7e'), c(NN, NN, NN)); tas = [[], [], [], []]
    for y, x, h, b, w, k in _K['herbe']:
        d = h*(v*.012+.05*S(t*2.3-x*.011+y*.006)); X, Y = x+b+d, y-h+abs(b+d)*.15; mx, my = x+b*.3+d*.25, y-h*.55
        tas[k].append(f'M{x-w*.3:.1f} {y:.1f}Q{mx-w*.5:.1f} {my:.1f} {X:.1f} {Y:.1f}Q{mx+w*.5:.1f} {my:.1f} {x+w*.3:.1f} {y:.1f}Z')
    s += ''.join(p(''.join(q), T[i]) for i, q in enumerate(tas) if q)
    return s+''.join(agave(x, y, k, a, v, c('#0f1830', NN, NN), c('#6076a6', teinte('#34558f', PC, E), '#2d6272')) for y, x, k, a in sorted(_K['agaves']))
