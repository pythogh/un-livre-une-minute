"""Livre 8 · plans 15 à 19 : une seule image. Il reste au centre, sur la crête ; le soleil, l'orage, le théâtre et sa mère viennent à lui."""
import re
from commun import *
from affiche import _f
A16, B16, NOM = 33.41, 36.59, 35.29
FX, FY, SOLR = 540, 752, 172
ECL = [(37.42, 250, 1), (37.62, 300, 2), (38.22, 838, 3)]
def fige(svg): return re.sub(r'#[0-9a-f]{6}', lambda m: '#'+m[0][1:].upper(), svg)
def crete(e=0.): return f'M-400 {790+e}C-100 {772+e} 240 {750+e} 540 {750+e}S1180 {772+e} 1500 {796+e}V1900H-400Z'
def eclair(a, x, sd, t):
    u = t-a
    if not 0 <= u < .36: return ''
    q = random.Random(sd); X, Y = x, 60; P = [(X, Y)]; w = 1-u/.38
    while Y < 770: X += q.uniform(-70, 62); Y += q.uniform(46, 96); P.append((X, min(Y, 776)))
    b = [P[3], (P[3][0]+80, P[3][1]+66), (P[3][0]+104, P[3][1]+150), (P[3][0]+180, P[3][1]+206)]
    return rais([(x-50, 40), (x+50, 40), (P[-1][0]+290, 790), (P[-1][0]-290, 790)], PC, .24*w)+fil(P, BC, 28*w)+fil(b, BC, 13*w)+fil(P, PC, 12*w)+fil(b, PC, 5*w)
def cloture(t, c, l):
    """Deux rangs de poteaux qui filent vers lui : la réserve."""
    s = ''
    for sg in (-1, 1):
        P = []
        for i in range(9): q = 1/(1+i*.62); P.append((FX+sg*(66+640*q), 756+540*q, 300*q, q))
        for e in (.92, .62, .32): s += ''.join(tr(f'M{a[0]:.0f} {a[1]-a[2]*e:.0f}Q{(a[0]+b[0])/2:.0f} {(a[1]+b[1])/2-(a[2]+b[2])/2*e+10*b[3]+2*S(t*2+i):.0f} {b[0]:.0f} {b[1]-b[2]*e:.0f}', c, max(1.4, 5*b[3])) for i, (a, b) in enumerate(zip(P, P[1:])))
        for x, y, h, q in P[::-1]: s += p(f'M{x-9*q:.1f} {y:.1f}L{x-7*q:.1f} {y-h:.1f}H{x+8*q:.1f}L{x+10*q:.1f} {y:.1f}Z', c)+tr(f'M{x-sg*7*q:.1f} {y:.1f}V{y-h:.1f}', l, max(1, 3.4*q))
    return s
def nuages(t, k, l):
    """Ils arrivent des deux côtés et se referment sur le soleil ; k : 0 hors du cadre, 1 refermés."""
    s = ''
    for j, (y, h, c) in enumerate(((560, 120, '#1b2c55'), (430, 130, '#16244a'), (290, 150, '#121e3e'), (120, 170, NN))):
        R = random.Random(j+3)
        for sg in (-1, 1):
            d = sg*980*(1-k); ou = min(1, (1-k)*14); C_ = [(540+sg*(40+i*130)+R.uniform(-30, 30)+d+14*S(t*.7+i+j), y+R.uniform(-24, 24), R.uniform(80, 150), R.uniform(.34, .60)*h) for i in range(7)]+([(540+sg*(26-34*(i % 2))+d, y-h*(.55+.62*i), (92+16*(i % 3))*ou, h*.62*ou) for i in range(5)] if ou > 0 else []); x0, x1 = sorted((540-sg*30+d, 540+sg*1100+d))
            f = lambda q: rect(x0, -300, x1-x0, y+300, q)+''.join(el(round(e[0], 1), round(e[1]+6, 1), round(e[2]), round(e[3]), q) for e in C_); s += dep(0, 5, f(teinte('#24386a', BC, l)))+f(teinte(c, BF, l*.55))
    return s
M0, M1, MX = 38.6, 41.0, 66                                     # sa mère : entrée par le bord, arrêt, écart avec lui
def sa_mere(t, c, lum):
    """De profil, longue robe et chignon : la marche de outils/marche.py. Elle vient le long de la crête, s'arrête, lui pose la main sur l'épaule."""
    k = rampe(40.75, 41.3, t); y0 = FY+3
    def robe(q, c):
        a, d = q['pan']; G, A = [j['genou'] for j in q['jambes']], [j['cheville'] for j in q['jambes']]; av, ar = max(x for x, _ in G)+6.5, min(x for x, _ in G)-6.5; bv, br = max(x for x, _ in A)+4.5, min(x for x, _ in A)-5      # la jupe suit les genoux et les chevilles
        proche, loin = q['bras'][1], q['bras'][0]; s = manches(dict(q, bras=[loin]), c)
        s += p(poly(lissage([(-5, -114), (-10, -106), (-12, -92), (-9.5, -78), (-13, -64), (min(-17+a*.5, ar), -34), (min(-21+a, br), -8, 1), (max(15+d, bv), -8, 1), (max(12+d*.5, av), -32), (max(10, av*.62+2), -60), (8, -78), (11, -92), (9.5, -106), (5, -114)], 8)), c)
        E = proche['epaule']; H = proche['main']; hx, hy = mix(H[0], 31, k), mix(H[1], -60, k)-5*S(PI*k); dx, dy = hx-E[0], hy-E[1]; L = max(1e-6, math.hypot(dx, dy)); h = math.sqrt(max(0, 26**2-(min(L, 51.5)/2)**2)); C_ = (E[0]+dx/2-dy/L*h*.9, E[1]+dy/2+dx/L*h*.9)
        s += tr(f'M{E[0]:.2f} {E[1]:.2f}L{C_[0]:.2f} {C_[1]:.2f}L{hx:.2f} {hy:.2f}', c, 8.6)
        return s+g(f"rotate({q['tete']+9*k:.2f} 0 -112)", tr('M0 -108V-122', c, 6.4)+p(poly(lissage([((x-502)*.29, -137+(y-714)*.29, *([1] if n > 6 else [])) for n, (x, y) in enumerate(TETE_PROFIL)], 8)), c)+el(-10.5, -131, 7, 6.6, c)+el(-3, -135, 9, 5, c))
    f = lambda c: en_marche(t, FX+MX+294, FX+MX, M0, M1, y0, 247, elan=0, frein=.8, costume=lambda q: robe(q, c), c=c)[1]
    return dep(0, -3.5, f(lum))+f(c)
def camera15(t): q = distance(t, 31.0, 41.35, 1, 1.4, 1.4); return q, 1.85**q
def halo(t, r=SOLR):
    """Les deux cercles autour du soleil, (rayon, opacité) : ils partent de son bord, à zéro, et s'élargissent lentement, l'un après l'autre."""
    return (r+(236-SOLR)*rampe(30.85, 33.1, t), rampe(30.95, 32.3, t)), (r+(204-SOLR)*rampe(31.35, 33.4, t), rampe(31.45, 32.8, t))
def plaine(t, v=2, astre=None):
    """v : proposition pour « Shakespeare ». 2 le crâne (retenu) ; écartées : 1 la tempête, 3 la page. astre : (décalage, svg) pendant le raccord 14-15, quand le soleil est encore la pilule."""
    if v: from propositions import devant18, derriere18, sol18
    from propositions import retour, lune
    d = 1-rampe(36.15, 36.95, t); o = rampe(36.15, 37.0, t)*(1-rampe(38.0, 39.3, t)); th = rampe(38.1, 39.4, t); jr = retour(t); m = douce(39.62, 40.55, t); bas = douce(A16-.2, B16+.1, t); h = rampe(NOM-.35, NOM+.75, t); E = max([0]+[math.exp(-(t-a)*6) for a, _, _ in ECL if t >= a])*(t < 38.9); l = o*(.18+.82*E)
    c = lambda jour, orage, scene: teinte(teinte(scene, jour, d), orage, o); vent = mix(6, 13, o)*(1-.75*th)+mix(5, 9, o)*S(t*6.1)*(1-.8*th)
    s = (rect(-400, -2400, 1900, 2010, BN) if astre else '')+rect(-400, -400, 1900, 1300, c(BF, NN, NN))+p('M-400 -400H1500V300C1000 210 420 360 -400 240Z', c(BN, NN, NN))+p('M-400 900V560C100 500 620 610 1500 520V900Z', c(BL, '#15244a', NN))+traits(4, -100, 1180, 40, 470, 22, c('#2160a0', NN, NN), (80, 220), -2, 4)
    # le soleil ; il ne bouge pas, l'orage le couvre, puis il éclaire la scène
    if astre: s += dep(0, -astre[0], astre[1])
    else: a_ = lambda jour, scene: teinte(c(jour, NO, scene), scene, jr); (r1, o1), (r2, o2) = halo(t); s += el(FX, 560, r1, r1, a_(VE, BN), op=o1)+el(FX, 560, r2, r2, a_('#a5d0c3', BF), op=o2)+el(FX, 560, SOLR, SOLR, lune(t) if jr > 0 else teinte(PC, NO, o))      # il revient doucement, bleu d'abord, pendant que les nuages s'écartent
    if d > .02:
        for i, (x, y, w) in enumerate(((180, 300, 210), (840, 380, 190), (300, 460, 130), (930, 190, 230))): X = x+(22-5*i)*(t-31); s += p(f'M{X-w:.0f} {y}C{X-w*.4:.0f} {y-20} {X+w*.2:.0f} {y-2} {X+w*.5:.0f} {y-11}S{X+w:.0f} {y-5} {X+w*1.1:.0f} {y+2}C{X+w*.4:.0f} {y+9} {X-w*.4:.0f} {y+8} {X-w:.0f} {y}Z', c((BC, VE, BC, BL)[i], NN, NN))
    kn = rampe(36.1, 37.15, t)*(1-max(0, min(1, (t-37.5)/2.3))**1.5)
    if v: s += derriere18(t, v)
    if kn > 0: s += nuages(t, kn, l)
    if o > 0: s += ''.join(eclair(a, x, sd, t) for a, x, sd in ECL)
    # la crête : une grande masse sombre, une allée de lumière qui descend jusqu'à nous
    s += p(crete(-9), c(PF, teinte(BF, BC, E), BF))+p(crete(), c('#1a2545', '#0f1830', '#101a33'))
    s += p('M470 752H610C660 880 760 1100 960 1500H120C320 1100 420 880 470 752Z', c(PN, '#1b2c55', VN))+p('M496 752H584C624 880 690 1100 830 1500H250C390 1100 456 880 496 752Z', c(PA, teinte('#22386a', BC, E*.7), VF))
    for i, (y, w) in enumerate(((792, 54), (838, 84), (900, 122), (985, 172), (1095, 236), (1240, 320))): s += tr(f'M{FX-w+10*S(t*.9+i):.0f} {y}Q{FX-w*.3:.0f} {y-8-i*2} {FX} {y}T{FX+w+10*S(t*.9+i):.0f} {y-2}', c(PF, teinte(BL, PC, E), VE), 4+i*1.3)
    s += traits(11, -40, 1120, 830, 1380, 60, c('#26345c', '#1b2a4e', '#17254a'), (50, 190), 2, 4)
    if th < 1: s += dep(0, 700*th*th, cloture(t, NN, c(PF, teinte('#22386a', PC, E), NN)))
    if v: s += sol18(t, v)
    # son ombre : enfant, puis homme ; sur la scène, elle porte une couronne
    L = mix(240, 520, bas)*mix(.86, 1.06, h)*(1-.56*th)*(1-.24*m)
    def ombre(x, y): q = max(0, -y)/mix(300, 420, h); return FX+x*mix(.46, 1.35, q)*(L/520)**.5, FY+L*(q*.72+.28*q*q)
    J = lissage(john(h, vent*.5), 5); O = []
    for a, b in zip(J, J[1:]+J[:1]): O += [ombre(mix(a[0], b[0], j/3), mix(a[1], b[1], j/3)) for j in range(3)]
    s += p(poly(O), NN, op=max(d, th, E*.8))
    kc = rampe(38.7, 39.6, t)
    if kc > 0 and v in (0, 2): s += p(poly([ombre(x, y) for x, y in [(-44, -404)]+[(x, -404+(y+404)*kc) for x, y in ((-52, -470), (-24, -440), (0, -486), (24, -440), (52, -470))]+[(44, -404)]]), NN, op=max(d, th, E*.8))      # la couronne pousse
    # le théâtre : un rideau se referme autour de lui, puis se rouvre sur elle
    if v: s += devant18(t, v)
    if th > 0: s += rais([(500, -400), (580, -400), (820, 1300), (260, 1300)], PC, .10*th)+poussiere(t, 380, 760, 250, 1100, 20, PC, 6)
    s += mets(FX, FY, .52, john_fig(0, vent*1.2, NN, c(BC, teinte(BL, PC, E), PC), t=t, col=c(BC, teinte(BF, BC, .4+.6*E), BC)))
    if t > M0: s += sa_mere(t, NN, teinte(NN, PC, rampe(39.3, 39.85, t)))
    if o > 0:
        pl = lambda n, a, v, q: ''.join(f'M{(i*97+a+t*v*.36) % 1300-110:.0f} {(i*211+t*v) % 1500-80:.0f}l{-q*.27:.0f} {q}' for i in range(n)); s += tr(pl(46, 0, 1300, 50), teinte('#2c4a80', BC, E), 2.4, o)+tr(pl(26, 50, 1900, 104), teinte('#40639c', PC, E), 4, o)
    # un seul travelling du 15 au 19, droit sur lui : il reste exactement au milieu, et la caméra s'arrête quand l'écran commence à reculer
    q, z = camera15(t); return g(f'translate(540 {mix(752, 860, q):.1f}) scale({z:.4f}) translate(-540 -752)', s)
