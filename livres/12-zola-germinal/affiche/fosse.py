"""Germinal : LA fosse et sa route, les mêmes dans tous les plans (1 à 5, 15, 41). Un seul dessin, une vraie profondeur.
   Tout se mesure en hauteurs d'homme : z, la distance ; X, l'écart à la route. d : de combien la caméra a avancé. La fosse est à ZM ; rien n'est « agrandi » au sol, tout vient vers nous."""
import functools
from jaune import *
import monde as M
HZ, F0 = M.HZ, M.F0
KX, KY = 943, 1593                                                             # un homme à la distance z mesure 943/z, ses pieds sont à F0+1593/z
ZM = KY/(HZ-F0); LARG = .29                                                    # la fosse ; la demi-largeur de la route, par rapport à (y-F0)
def P_(X, Z, d=0.): z = max(.9, Z-d); return 540+KX*X/z, F0+KY/z
def ech(Z, d): return Z/(Z-d)
def vers(q, Z, d): m = ech(Z, d); return g(f'translate({540*(1-m):.2f} {F0*(1-m):.2f}) scale({m:.5f})', q) if d else q
def pli(L, n=4): return poly(lissage(L, n))

# ------------------------------------------------------------ le sol
CLAIR = '#64767e'
PIERRE = ['#363d3f', '#3f4645', '#484c49', '#50514a', '#42484a', '#4a4842']      # du grès : gris, un peu brun
@functools.lru_cache(None)
def _pierres():
    r = random.Random(21); o = []; Z = 2.2; X1 = LARG*KY/KX
    while Z < ZM:
        h = .20*(1+(Z/17)**2); x = -X1*1.06-r.random()*.14
        while x < X1:
            l = min(.36, h*r.uniform(.95, 1.55)); a = lambda k: r.uniform(-k, k); e = l*.045; f = h*.07
            C = [(x+e+a(.012), Z+f+a(.1)*h), (x+l*.5, Z+f*.4+a(.06)*h), (x+l-e+a(.012), Z+f+a(.1)*h), (x+l-e*.4, Z+h*.5), (x+l-e*1.3+a(.012), Z+h-f+a(.08)*h), (x+l*.5, Z+h-f*.3+a(.05)*h), (x+e*1.4+a(.012), Z+h-f+a(.08)*h), (x+e*.5, Z+h*.5)]
            t = max(0, min(1, (Z-9)/34))*.50*max(0, 1-abs(x+l/2)/X1*.8); c = teinte(r.choice(PIERRE), '#8d8850', t); o.append((Z, C, c, teinte(c, '#aeb09a', .20), r.random(), teinte(c, NUIT, .30))); x += l
        Z += h
    return o[::-1]
@functools.lru_cache(None)
def _neige():
    """Ce qui est posé dans la plaine : de grandes ondulations de neige, basses et larges, et des mottes de terre gelée."""
    r = random.Random(64); o = []
    for i in range(74):
        Z = 2.4*math.exp(r.random()*math.log(ZM*.80/2.4)); X = r.choice((-1, 1))*r.uniform(.85, max(2.2, Z*.62)); l = r.uniform(.28, .62)*(.8+Z*.045); o.append((Z, 'bosse', X, l, r.uniform(.22, .34), r.random(), [r.uniform(.75, 1.15) for _ in range(6)]))
    for i in range(120):                                                        # la terre gelée qui affleure, par plaques déchirées
        Z = 2.4*math.exp(r.random()*math.log(ZM*.85/2.4)); X = r.choice((-1, 1))*r.uniform(.72, max(2., Z*.62)); l = r.uniform(.07, .22)*(.8+Z*.05); n = 11; o.append((Z, 'terre', X, l, 0, r.random(), [(math.cos(k/n*math.tau)*r.uniform(.72, 1.25), math.sin(k/n*math.tau)*r.uniform(.72, 1.15)) for k in range(n)]))
    for i in range(46):                                                         # assez pour que la plaine reste habitée quand on a avancé
        Z = r.uniform(9.5, 22); X = r.choice((-1, 1))*r.uniform(.8, 7); n = 11; l = r.uniform(.10, .30); o.append((Z, 'terre', X, l, 0, r.random(), [(math.cos(k/n*math.tau)*r.uniform(.72, 1.25), math.sin(k/n*math.tau)*r.uniform(.72, 1.15)) for k in range(n)]) if i % 3 else (Z, 'bosse', X, l*3, .26, r.random(), [r.uniform(.75, 1.15) for _ in range(6)]))
    for i in range(170):
        Z = 2.6*math.exp(r.random()*math.log(ZM*.8/2.6)); X = r.choice((-1, 1))*r.uniform(.62, max(1.8, Z*.6)); a = r.uniform(.02, .055); o.append((Z, 'motte', X, a, 0, r.random(), [(math.cos(k/7*math.tau)*r.uniform(.8, 1.2), math.sin(k/7*math.tau)*r.uniform(.8, 1.2)) for k in range(7)]))
    from debut import PIOCHES
    def libre(q):                                                              # rien de sombre autour des quatorze pioches
        x, y = P_(q[2], q[0]); return q[1] == 'motte' or all(abs(x-540-u*(HZ+z-F0)) > (z+34)*.34+KX*q[3]/q[0] or not -(z+34)*.50 < y-HZ-z < (z+34)*.22 for u, z in PIOCHES)
    return sorted([q for q in o if libre(q)], key=lambda q: -q[0])
@functools.lru_cache(None)
def _bords():
    """Le bord de la route : la neige mord sur les pavés, irrégulière ; dedans, quelques pierres."""
    r = random.Random(8); X1 = LARG*KY/KX; o = {}
    for sg in (-1, 1):
        L = []; Z = 2.0
        while Z < ZM: L.append((sg*(X1*r.uniform(.84, 1.03)), Z)); Z += .22*(1+(Z/14)**2)*r.uniform(.7, 1.4)
        o[sg] = L
    return o
def sol(d=0., route=True):
    y0 = P_(0, ZM, d)[1]; s = p(f'M-20 {y0:.1f}H1100V1400H-20Z', N[3])
    for Z, k, X, l, h, a, G in _neige():
        z = Z-d
        if z < 1.7: continue
        x, y = P_(X, Z, d); L = KX*l/z
        if x+L < -40 or x-L > 1120: continue
        if k == 'bosse':                                                       # une petite butte : le flanc à l'ombre, le dos à peine plus clair
            b = L*h; w = G; H_ = [(x-L, y, 1), (x-L*.62, y-b*.52*w[0]), (x-L*.18, y-b*w[1]), (x+L*.26, y-b*.86*w[2]), (x+L*.66, y-b*.40*w[3]), (x+L, y, 1)]
            s += S(H_+[(x+L*.5, y+b*.16), (x-L*.5, y+b*.18)], N[4], n=5)+S([(u, v-b*.05, *q) for u, v, *q in H_]+[(x+L*.34, y-b*.26), (x-L*.06, y-b*.50*w[4]), (x-L*.52, y-b*.16)], CLAIR, n=5)
        elif k == 'terre':
            b = L*min(.42, 2.2/z+.10); s += p(pli([(x+L*u, y+b*v) for u, v in G], 3), teinte(J[8], N[4], .80 if a < .5 else .62))
        else:
            q = KX*l/z
            if q > .9: s += p(pli([(x+q*u, y+q*.52*v) for u, v in G], 3), J[8])+S([(x-q*.9, y-q*.10), (x-q*.4, y-q*.55), (x+q*.25, y-q*.60), (x+q*.88, y-q*.14), (x+q*.2, y-q*.16)], N[3], n=3)
    if not route: return s
    B_ = _bords(); vu = lambda L: [P_(X, Z, d) for X, Z in L if Z-d > 1.6]; G, D = vu(B_[-1]), vu(B_[1]); bas = lambda L: [(540+(L[0][0]-540)*1.5, F0+(L[0][1]-F0)*1.5)]+L
    G, D = bas(G), bas(D); cl = pli(G+D[::-1], 4); s += p(cl, '#171d20'); o = ''
    for Z, C, c, cl_, a, cb in _pierres():
        if Z-d < 1.8 or Z-d > 60: continue
        Q = [P_(X, z, d) for X, z in C]; h = Q[0][1]-Q[5][1]
        if Q[4][1] > 1400: continue
        n = 4 if h > 9 else 2 if h > 3 else 1; o += p(pli(Q, n) if n > 1 else poly(Q), c)
        if h > 12 and a < .8:                                                  # la pierre usée : le dessus un peu plus clair, un creux
            cx, cy = sum(x for x, _ in Q)/8, sum(y for _, y in Q)/8; o += p(pli([(cx+(x-cx)*.72+(a-.4)*h*.2, cy+(y-cy)*.58-h*.10) for x, y in Q], 4), cl_, op=.55)
            if a < .3: o += trait(courbe([(cx-h*.5, cy+h*.1), (cx-h*.05, cy+h*.02), (cx+h*.42, cy+h*.16)], 3), max(1.2, h*.05), .7, cb)
    s += clip(cl, o)
    for sg, L in ((-1, G), (1, D)):                                            # le petit bourrelet de neige, du côté de la plaine : même ligne que le bord
        F = [(x+sg*max(1.2, (y-F0)*.016), y-(y-F0)*.006) for x, y in L]; s += p(pli(L+F[::-1], 4), CLAIR)
    return s

# ------------------------------------------------------------ la fosse
A1, A2, A3 = '#0a0e11', '#121a1f', '#1b272e'                                    # devant, au milieu, au fond
def fen(L, c, n=A1, k=1.): return ''.join(p(f'M{x} {y}v{-13*k:.1f}q{7*k:.1f} {-8*k:.1f} {14*k:.1f} 0v{13*k:.1f}Z', c)+tr(f'M{x+7*k:.1f} {y}v{-16*k:.1f}M{x} {y-8*k:.1f}h{14*k:.1f}', n, 1.8*k) for x, y in L)
def tour_eau(x, b, h, c): return ''.join(tr(f'M{x+a} {b}L{x+a*.72:.0f} {b-h*.6:.0f}', c, 5) for a in (-26, 0, 26))+tr(f'M{x-24} {b-h*.12:.0f}L{x+21} {b-h*.5:.0f}M{x+24} {b-h*.12:.0f}L{x-21} {b-h*.5:.0f}', c, 3)+p(f'M{x-30} {b-h*.58:.0f}L{x-33} {b-h*.9:.0f}Q{x} {b-h*1.12:.0f} {x+33} {b-h*.9:.0f}L{x+30} {b-h*.58:.0f}Q{x} {b-h*.50:.0f} {x-30} {b-h*.58:.0f}Z', c)
def neige_(pts, e=6): return p(poly(pts+[(x, y+e) for x, y in pts[::-1]]), '#7f9095')
def fumee_(x, y, t, k=1., c='#19252d'):
    f = lambda u, v, a: (x+u*k, y+v*k+a*9*k*math.sin(u/64-t*2.1+x)); H_ = [(x-13*k, y, 1), f(4, -40, .15), f(62, -68, .5), f(142, -74, .8), f(230, -104, 1), (*f(380, -116, 1.2), 1)]; B_ = [(*f(380, -72, 1.4), 1), f(246, -54, 1.1), f(150, -28, .8), f(62, -25, .4), (x+13*k, y, 1)]
    return p(poly(lissage(H_+B_, 8)), c)
def chem_(x, b, h, l, c): return p(f'M{x-l} {b}L{x-l*.70:.1f} {b-h}H{x+l*.70:.1f}L{x+l} {b}Z', c)+p(f'M{x-l*.95:.1f} {b-h+12}h{l*1.9:.1f}v-16h{-l*1.9:.1f}Z', c)
ARCHE = [(499, 766, 1), (499, 716), (508, 690), (526, 676), (554, 676), (572, 690), (581, 716), (581, 766, 1)]
@functools.lru_cache(None)
def _fond_():
    """Derrière : un grand terril de chaque côté, le second puits, le lavoir, le château d'eau, la rampe qui porte les déblais."""
    b = HZ+6; s = S([(-60, b, 1), (30, b-96), (112, b-186), (134, b-192), (210, b-120), (330, b, 1)], A3)+S([(112, b-186), (134, b-192), (166, b-164), (140, b-152), (124, b-166), (98, b-168)], N[4], n=4)
    s += S([(800, b, 1), (900, b-96), (978, b-206), (1004, b-210), (1064, b-140), (1150, b-60, 1), (1150, b, 1)], A3)+S([(978, b-206), (1004, b-210), (1034, b-176), (1008, b-166), (990, b-182), (962, b-184)], N[4], n=4)
    s += tr(f'M800 {b-96}L986 {b-212}', A2, 9)+''.join(tr(f'M{x} {b-96-(x-800)*.62:.0f}V{b}', A2, 4) for x in (836, 880, 924))+p(f'M974 {b-214}h26v-16h-26Z', A2)
    s += M.chevalet(86, b, 208, A2, 6)
    s += p(f'M186 {b}V{b-128}'+''.join(f'l0 -26l34 26' for _ in range(4))+f'V{b}Z', A2)+''.join(neige_([(187+i*34, b-153), (221+i*34, b-128)], 5) for i in range(4))+fen([(200+i*28, b-88) for i in range(4)], J[5], A2, .9)
    s += chem_(806, b, 262, 13, A2)+chem_(862, b, 214, 12, A2)
    s += p(f'M900 {b}V{b-78}Q938 {b-96} 976 {b-78}V{b}Z', A2)+''.join(tr(f'M{x} {b-100}V{b}', A2, 4) for x in (896, 938, 980))+tr(f'M896 {b-100}H980', A2, 4)
    s += tour_eau(1032, b, 140, A2)
    return s
@functools.lru_cache(None)
def _devant():
    b = HZ+6; n, a = A1, '#171f23'; X, Y = M.SX, M.SY; s = tr(f'M{X} {Y}L752 {b-120}M{X+34} {Y+12}L776 {b-112}', n, 5)
    s += p(f'M92 {b-66}H330v9H92Z', n)+''.join(tr(f'M{x} {b-58}V{b}M{x} {b-56}L{x+30} {b-2}M{x+30} {b-56}L{x} {b-2}', n, 4) for x in range(100, 320, 32))+M.wagonnets(108, b-66, 4, .8, n)
    # le beffroi, posé sur le bâtiment de la porte
    for x0, x1, x2, x3 in ((424, 440, 500, 512), (640, 656, 568, 580)): s += p(f'M{x0} {b-70}L{x2} 540H{x3}L{x1} {b-70}Z', n)
    s += tr('M462 646H618M484 592H596M462 646L596 592M618 646L484 592', n, 8)+p('M470 524H610V546H470Z', n)+p('M486 546L520 470H532L508 546ZM594 546L560 470H548L572 546Z', n)+neige_([(468, 519), (612, 519)], 6)
    s += el(X, Y, 92, 92, 'none', n, 15)+el(X, Y, 74, 74, 'none', n, 3)+el(X, Y, 15, 15, n)
    # les cheminées d'abord : leur pied descend derrière les toits, jamais dans le vide
    s += p('M713 720L722 424H752L761 720Z', n)+p('M716 432H758V416H716Z', n)+tr('M720 470H754M719 520H755M718 570H756', a, 3)+chem_(632, b-60, 134, 8, n)+chem_(338, b-60, 112, 8, n)
    # à gauche et à droite : deux corps de bâtiment, un appentis, la chaufferie
    s += p(f'M292 {b}V672L352 634H452V{b}Z', n)+p(f'M628 {b}V634H756L820 676V{b}Z', n)+p('M322 648L386 600L450 648Z', a)+p('M630 648L700 594L770 648Z', a)+neige_([(316, 650), (386, 598), (456, 650)], 8)+neige_([(624, 650), (700, 592), (776, 650)], 8)
    s += p(f'M806 {b}V694H930V{b}Z', n)+p('M800 696L866 660L936 696Z', a)+neige_([(796, 698), (866, 658), (940, 698)], 7)
    s += p(f'M236 {b}V714L268 700H300V{b}Z', n)+neige_([(232, 716), (268, 699), (304, 699)], 5)
    # le bâtiment de la porte : large, trapu, la roue au-dessus de lui ; deux fenêtres rondes
    s += p(f'M430 {b}V656L462 634L484 634V618H596V634H618L650 656V{b}Z', n)+neige_([(428, 657), (462, 633), (484, 633)], 5)+neige_([(596, 633), (618, 633), (652, 657)], 5)+neige_([(482, 616), (598, 616)], 6)
    for y in range(664, b, 11): s += ''.join(tr(f'M{x0} {y}H{x1}', a, 1.5, .7) for x0, x1 in ((300, 424), (440, 494), (586, 642), (656, 806)))
    s += trait(lissage([(x, y) for x, y, *_ in ARCHE], 5)[0:], 9, 9, a)
    for x, y, w, h in ((938, b, 60, 26), (1004, b, 44, 18), (20, b, 58, 24)): s += S([(x-w*.6, y, 1), (x-w*.3, y-h*.8), (x, y-h), (x+w*.35, y-h*.7), (x+w*.7, y, 1)], n)                     # des tas de charbon
    s += tr(f'M604 {b}v-46q0 -12 12 -12', n, 4)
    return s
FEN = [(322, 680), (354, 680), (404, 680), (322, 716), (404, 716), (666, 680), (698, 680), (730, 680), (666, 716), (698, 716), (764, 716), (830, 728), (862, 728), (894, 728), (250, 740)]
def gens_porte(t, nuit):
    """Ceux de la fosse, sous la porte, à contre-jour : ils sont là depuis le plan 1, dans la pénombre ; quand la porte s'allume, on les voit. Ils attendent, ils ne traversent rien."""
    r = random.Random(77); s = ''; L = [(512, 0), (529, 1), (547, 1), (565, 1), (519, 2), (537, 2), (556, 2), (572, 0)]
    for i, (x, k) in enumerate(sorted(L, key=lambda q: q[1])):
        T_, C_ = _gens_porte()[i]; e = (.098, .092, .108)[k]*r.uniform(.94, 1.06); y = (757, 754.5, 759.5)[k]; x += .5*math.sin(t*1.1+i*1.9); a = .9*math.sin(t*1.3+i*2.3)
        s += g(f'translate({x:.2f} {y}) rotate({a:.2f}) scale({e:.4f}) translate(0 -164)', G_(unary_union([C_, T_]), A1))+(el(round(x+3.2*(1 if i % 2 else -1), 1), y-9, 1.5, 2.1, J[1], op=.35+.65*nuit) if i in (1, 4, 6) else '')
    return s
@functools.lru_cache(None)
def _gens_porte():
    from debut import ouvrier
    r = random.Random(5); return [ouvrier(q, r) for q in ('casquette', 'fichu', 'casquette', 'cuir', 'casquette', 'casquette', 'chignon', 'casquette') ]
def mine(t=0., nuit=0., ouverte=True, gens=False):
    """La fosse, du premier au dernier plan. nuit : 0 le soir, 1 la nuit ; seules changent les lumières : la porte et les deux fenêtres rondes s'allument."""
    X, Y = M.SX, M.SY; w = .16+t*.62; b = HZ+6; s = fumee_(806, b-262, t, .8, '#1c2a32')+fumee_(862, b-214, t+1, .7, '#1c2a32')+_fond_()+fumee_(737, 412, t)
    s += _devant()+''.join(tr(f'M{X+12*math.cos(q):.1f} {Y+12*math.sin(q):.1f}L{X+86*math.cos(q):.1f} {Y+86*math.sin(q):.1f}', A1, 5) for q in [i*math.tau/10+w for i in range(10)])
    s += fen(FEN, J[4] if nuit < .01 else teinte(J[4], J[5], nuit))
    for x in (512, 568): s += el(x, 650, 11, 11, teinte('#3a3f2c', J[2], nuit))+tr(f'M{x} 638V662M{x-12} 650H{x+12}', A1, 2.6)
    if ouverte:
        A = poly(lissage(ARCHE, 6)); s += p(A, teinte('#5a5a30', J[4], nuit))+clip(A, ''.join(p(onde(540, 762, a*(1+.02*math.sin(t*5+i)), h, 3+i), teinte(c0, c1, nuit)) for i, (a, h, c0, c1) in enumerate(((36, 72, '#6d6c38', J[3]), (25, 50, '#807e3e', J[2]), (14, 30, '#949145', J[1])))))
    s += gens_porte(t, nuit) if gens else ''
    s += p(f'M611 {b-68}h11l3 11h-17Z', J[2])
    return s
@functools.lru_cache(None)
def _pied():
    """La cour, au pied des murs : la neige tassée et ce qui traîne ; elle cache la ligne où la plaine s'arrête."""
    r = random.Random(12); b = HZ; s = ''
    for x0, x1 in ((-30, 494), (586, 1110)):
        n = int((x1-x0)/26); L = [(x0+(x1-x0)*i/n, b-r.uniform(1, 9)*(1 if 0 < i < n else 0)) for i in range(n+1)]; s += p(poly(lissage(L, 4)+[(x1, b+9), (x0, b+9)]), N[4])+p(poly(lissage([(x, y+4) for x, y in L], 4)+[(x1, b+9), (x0, b+9)]), N[3])
    return s
def cour(d=0.):
    """Entre la plaine et les murs : des wagonnets, des piles de bois, des tas de charbon, une palissade, chacun à sa distance."""
    s = vers(_pied(), ZM, d); L = [(43, -10.5, 'pal'), (43, 11.5, 'pal'), (39, 6.6, 'char'), (36, -13.6, 'char'), (35, 10.2, 'wag'), (32, -7.6, 'wag'), (31, 14.2, 'bois'), (29, -13.5, 'bois'), (28.5, 7.0, 'char')]
    for Z, X, k in L:
        x, y = P_(X, Z, d); e = KX/(Z-d)/24
        if k == 'pal': s += ''.join(tr(f'M{x+i*9*e:.1f} {y+1:.1f}v{-(15+2*math.sin(i*5))*e:.1f}', A2, 4*e) for i in range(-9, 10))+tr(f'M{x-84*e:.1f} {y-9*e:.1f}h{168*e:.1f}', A2, 3*e)
        if k == 'bois':
            for j in range(3):
                for i in range(6-j): u, v = x+(i*11+j*5.5-30)*e, y-(5+j*9)*e; s += el(round(u, 1), round(v, 1), round(5.6*e, 1), round(5.2*e, 1), A1)+el(round(u, 1), round(v, 1), round(3.6*e, 1), round(3.2*e, 1), '#2a3337')
            s += S([(x-21*e, y-27*e), (x-6*e, y-31*e), (x+8*e, y-27*e), (x-6*e, y-26*e)], N[2], n=3)
        if k == 'char': s += S([(x-46*e, y+2, 1), (x-28*e, y-15*e), (x-6*e, y-27*e), (x+14*e, y-20*e), (x+34*e, y-9*e), (x+50*e, y+2, 1)], A1)+S([(x-26*e, y-16*e), (x-6*e, y-28*e), (x+13*e, y-21*e), (x+4*e, y-19*e), (x-8*e, y-21*e), (x-16*e, y-14*e)], N[3], n=3)
        if k == 'wag': s += tr(f'M{x-20*e:.1f} {y:.1f}h{130*e:.1f}', A1, 2.4*e)+M.wagonnets(x-10*e, y, 3, .72*e, A1)
        s += S([(x-60*e, y+2.5*e, 1), (x-30*e, y-1*e), (x+10*e, y+1*e), (x+56*e, y-1.5*e), (x+90*e, y+2.5*e, 1), (x, y+5*e)], N[3], n=3)
    return s
