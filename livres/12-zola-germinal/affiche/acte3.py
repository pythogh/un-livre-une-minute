"""Germinal, planches 21 à 41 : le rejet, le retour, le sabotage, l'eau, le printemps. python3 …/acte3.py [numéros]"""
from acte2 import *


def vue_mine(e=.46, x=SX, b=HZ):
    """La même mine, plus loin."""
    return g(f'translate({x-SX*e:.1f} {b-HZ*e:.1f}) scale({e})', mine(ouverte=True, fumee=False)+p(poly(lissage([(722, 412, 1), (742, 372), (800, 344), (880, 338), (970, 306), (1080, 312), (1190, 270, 1), (1090, 336), (985, 360), (890, 386), (800, 388), (752, 412, 1)], 8)), T['n1']))
def pousse(x, y, h, r=None, c='#4f8a2c', cl='#7fae3c', feuilles=4, l=None):
    """Une pousse : tige courbe, feuilles par deux."""
    r = r or random.Random(int(x*7+h)); q = r.uniform(-.14, .14)*h; l = l or max(2.4, h*.045); s = tr(f'M{x:.1f} {y:.1f}Q{x+q:.1f} {y-h*.55:.1f} {x+q*.4:.1f} {y-h:.1f}', c, l)
    for i in range(feuilles):
        u = .34+.62*i/max(1, feuilles-1); X = x+2*u*(1-u)*q+u*u*q*.4; Y = y-h*u; sg = 1 if i % 2 else -1; L = h*(.40-.14*u)*r.uniform(.85, 1.15); a = sg*L; d = -L*r.uniform(.45, .75)
        s += p(f'M{X:.1f} {Y:.1f}Q{X+a*.25:.1f} {Y+d*1.05:.1f} {X+a:.1f} {Y+d:.1f}Q{X+a*.75:.1f} {Y-d*.02:.1f} {X:.1f} {Y:.1f}Z', cl if sg > 0 else c)+tr(f'M{X:.1f} {Y:.1f}Q{X+a*.45:.1f} {Y+d*.5:.1f} {X+a*.85:.1f} {Y+d*.9:.1f}', c if sg > 0 else cl, max(1, l*.35))
    return s


# ------------------------------------------------------------ le rejet
def p21():
    """La rue du village. Aux portes, des silhouettes ; les pierres tombent autour de lui."""
    n = T['noir']; r = random.Random(8); s = ciel()+p(f'M-10 {HZ-20}H1100V1400H-10Z', T['sol'][1])+p(poly([(508, 730), (572, 730), (1000, 1400), (80, 1400)]), T['sol'][0])
    ks = [.24*1.27**i for i in range(12)]
    for i, k in enumerate(ks):
        b = 700+150*k; l = 150*k; c = teinte(T['entre'], T['mine'], min(1, i/7))
        for sg in (-1, 1):
            x = 540+sg*(62+176*k); X = x-(l if sg < 0 else 0); s += maison(X, b, l, l*.82, c, True, i < 10, r)
            px = X+l*.70; s += p(f'M{px-l*.12:.1f} {b}v{-l*.62:.1f}h{l*.24:.1f}v{l*.62:.1f}Z', T['vitre'])
            if 3 <= i <= 9: s += g(f'translate({px:.1f} {b+l*.02:.1f})', dos(random.Random(i*7+sg), l*.60, n, n, 0, genre=('c', 'f', 'b')[(i+sg) % 3]))+tr(f'M{px+l*.05:.1f} {b-l*.42:.1f}l{-sg*l*.13:.1f} {-l*.16:.1f}', n, l*.045)
            s += p(poly(lissage([(X-l*.1, b+l*.02, 1), (X+l*.2, b-l*.09), (X+l*.55, b-l*.05), (X+l*1.1, b+l*.02, 1), (X+l*1.1, b+l*.3, 1), (X-l*.1, b+l*.3, 1)], 5)), T['sol'][1])
    s += lui(1040, 300, paquet=False)
    for x, y, a, e in [(330, 640, 20, 1.0), (420, 560, -30, .85), (690, 600, 44, .95), (776, 700, 10, 1.15), (300, 850, 60, 1.35), (640, 720, -50, .85), (440, 730, 24, .9), (800, 880, -14, 1.4), (548, 610, 70, .75)]: s += brique(x, y, a, e*.9, n, T['anneaux'][1])
    for x, y, a, e in [(290, 1140, 10, 1.3), (770, 1190, -24, 1.4), (400, 1270, 30, 1.6), (680, 1090, 16, 1.0)]: s += el(x+6, y+12*e, 32*e, 8*e, T['ombre'], op=.45)+brique(x, y, a, e, n, T['anneaux'][1])
    return s+flocons(60, 12)
def traces(P_, c, e0=.5, e1=2.):
    """Des pas dans la neige, le long d'un chemin."""
    s = ''; m = len(P_)
    for i, (x, y) in enumerate(P_):
        a, b = P_[max(0, i-1)], P_[min(m-1, i+1)]; t = math.atan2(b[1]-a[1], b[0]-a[0]); e = mix(e0, e1, i/m); sg = 1 if i % 2 else -1
        s += g(f'translate({x-sg*8*e*math.sin(t):.1f} {y+sg*8*e*math.cos(t):.1f}) rotate({math.degrees(t):.0f}) scale({e:.2f} {e*.62:.2f})', p('M-15 -7Q0 -10 5 -7Q18 -8 18 0Q18 8 5 7Q0 10 -15 7Q-20 0 -15 -7Z', c))
    return s
def p22():
    """Le soir. Il tourne le dos à la mine et s'en va ; ses pas partent de la porte."""
    ton('soir'); s = ciel()+pays()+mine()+sol(False)
    P_ = [(540-300*u**1.7+30*math.sin(u*5), HZ+16+330*u**1.35) for u in [i/26 for i in range(27)]]; s += traces(P_, T['sol2'][4], .35, 1.9)
    f = profil('casquette', B=[((8, -84), (15, -64)), ((-14, -84), (-10, -62))], penche=8, pas=2); X, Y, t = 226, 1130, 330
    s += pose(f, X, Y, t, -1, T['filet'], 4, 2)
    s += p(poly(lissage([(-20, Y-90, 1), (110, Y-t*.30), (230, Y-t*.27), (350, Y-t*.31), (520, Y-46), (760, Y+6), (1100, Y-30, 1), (1100, 1400, 1), (-20, 1400, 1)], 7)), T['sol'][2])+p(poly(lissage([(-20, 1190, 1), (240, 1150), (560, 1206), (840, 1160), (1100, 1200, 1), (1100, 1400, 1), (-20, 1400, 1)], 7)), T['sol'][1])
    s += ''.join(tr(f'M{x} {Y-70+(x*7)%60}q5 -20 20 -28', T['herbe'][(x//10) % 2], 3) for x in range(60, 420, 37))
    return s+flocons(70, 5)+corbeaux([(860, 330, .7), (930, 290, .55)])
def p23():
    """La même table, le même plafond. Deux chaises vides, plus de pain."""
    L = [(a, q, None if i in (3, 6) else e) for i, (a, q, e) in enumerate(NEUF)]
    return table(L, False)


# ------------------------------------------------------------ le retour à la mine
def chemin_mine(P0=(-120, 1400), larg=230):
    """La route qui serpente jusqu'à la mine, au loin."""
    X = lambda u: 540+(1-u)**1.25*math.sin((1-u)*3.3+.25)*330; Y = lambda u: HZ+6+(1-u)**1.7*640; return X, Y
def decor_retour():
    ton('soir', ciel='#9fb0b8', n1='#8c9fa9', n2='#b3c0c4', n3='#c9d0ce', anneaux=('#c0b2ad', '#d79f8c', '#e27f60')); s = ciel()+pays()+vue_mine(.60)+p(f'M-10 {HZ}H1100V1400H-10Z', T['sol'][1]); X, Y = chemin_mine(); r = random.Random(3)
    for i in range(8): y = HZ+20+i*i*9.5; s += p(poly(lissage([(-20, y, 1)]+[(x, y+(6+i*3)*math.sin(x/(90+i*22)+i*2)) for x in range(60, 1080, 80)]+[(1100, y, 1), (1100, 1400, 1), (-20, 1400, 1)], 5)), T['sol' if i % 2 else 'sol2'][min(4, i//2)])
    U = [i/40 for i in range(41)]; w = lambda u: 9+(1-u)**1.8*170
    s += p(poly([(X(u)-w(u), Y(u)) for u in U]+[(X(u)+w(u), Y(u)) for u in U[::-1]]), T['route'][1])+''.join(p(poly([(X(u)+k*w(u)-w(u)*.05, Y(u)) for u in U]+[(X(u)+k*w(u)+w(u)*.05, Y(u)) for u in U[::-1]]), T['sol2'][2]) for k in (-.5, .5))
    s += poteaux([(1010, 1080, 400), (846, 920, 210), (770, 850, 122), (728, 815, 74), (706, 797, 48)], T['noir'])
    for _ in range(120): y = HZ+20+r.random()**1.5*600; k = (y-HZ)/620; x = r.uniform(0, 1080); l = 9+36*k; s += tr(f'M{x:.0f} {y:.0f}q{l*.15:.0f} {-l*.6:.0f} {l*.7:.0f} {-l*.75:.0f}', T['herbe'][r.choice((0, 1))], 1.8+2.5*k)
    return s, X, Y, w
def file_(X, Y, w, us, graine=4, tete_=None):
    """La file des mineurs, de dos, tête basse, jusqu'à la porte."""
    r = random.Random(graine); s = ''
    for u in us:
        y = Y(u); t = 30+(y-HZ)*.80; x = X(u)+r.uniform(-.3, .3)*w(u); s += g(f'translate({x:.1f} {y:.1f})', dos(r, t, teinte(T['pan'], T['noir'], min(1, (1-u)*1.4)), T['filet'], 1+t*.008))
        s += p(poly(lissage([(x-t*.24, y+t*.05, 1), (x-t*.2, y-t*.22), (x, y-t*.29), (x+t*.2, y-t*.22), (x+t*.24, y+t*.05, 1), (x, y+t*.08)], 6)), T['route'][1])
    return s
def lampiste(x, y, t, fig): return fig+p(poly(lissage([(x-t*.44, y+t*.05, 1), (x-t*.26, y-t*.24), (x-t*.05, y-t*.30), (x+t*.2, y-t*.25), (x+t*.44, y+t*.05, 1), (x, y+t*.10)], 6)), T['route'][1])
def p24():
    """La file retourne à la mine. Catherine, son bonnet clair, ferme la marche."""
    s, X, Y, w = decor_retour(); s += file_(X, Y, w, [.97, .93, .89, .85, .81, .77, .72, .67, .61, .55, .48])
    x, y, t = 706, 1330, 520; return s+buste(round(x), y, t*.86, 'f', T['noir'])+p(poly(lissage([(x-330, 1400, 1), (x-200, y-26), (x-80, y-66), (x+60, y-52), (x+190, y-78), (x+400, y-20, 1), (x+400, 1420, 1), (x-330, 1420, 1)], 7)), T['sol'][2])
def p25():
    """Il l'a rattrapée. Deux silhouettes côte à côte, deux lignes de pas."""
    s, X, Y, w = decor_retour(); s += file_(X, Y, w, [.97, .93, .89, .85, .80, .75, .69])
    n = T['noir']; s += buste(640, 1330, 440, 'f', n)+etienne(400, 1390, 590, noir=n, filet=T['filet'], larg=4.5, paquet=False)
    return s+p(poly(lissage([(-20, 1290, 1), (160, 1262), (330, 1290), (470, 1262), (620, 1296), (780, 1258), (960, 1290), (1100, 1262, 1), (1100, 1420, 1), (-20, 1420, 1)], 7)), T['sol'][2])
SOIR2 = dict(ciel='#8397a3', n1='#718794', n2='#97a9b1', n3='#b0bec2', anneaux=('#a89a99', '#c98a78', '#dd7253'))
def camarade(n, main=None, clope=True, chapeau=True):
    """L'homme mince, à la cigarette : chapeau mou, barbe en pointe, col relevé, long manteau ouvert sur les jambes."""
    B = [((9, -92), main or (13, -72)), ((-7, -84), (3, -66))]
    s = bras((1, -104), *B[0], n)+p(poly(lissage([(-4, -115), (-11, -109), (-13, -96), (-11.5, -76), (-13, -52), (-16.5, -30, 1), (-7, -29, 1), (-6, -20, 1), (1, -20, 1), (2, -34, 1), (5, -20, 1), (12, -20, 1), (11.4, -30, 1), (14.5, -30, 1), (12.6, -54), (11, -76), (12.6, -93), (9.5, -108), (4, -115)], 5)), n)
    s += tete('feutre' if chapeau else 'barbe', n, 0, -113)+p('M-10 -107L-9.6 -121L0 -113L7.6 -119L8 -105Z', n)+bras((-1, -104), *B[1], n)
    return s+(tr('M10 -121L18.5 -119.6', T['blanc'], 1.7)+el(19.3, -119.4, 1.8, 1.8, '#ff7a4a') if clope else '')
def fumee(x, y, e=1., c=None): return p(poly(lissage([(x, y, 1), (x+14*e, y-34*e), (x-4*e, y-78*e), (x+26*e, y-126*e), (x+8*e, y-182*e), (x+44*e, y-244*e, 1), (x+30*e, y-184*e), (x+46*e, y-124*e), (x+12*e, y-76*e), (x+24*e, y-34*e), (x+4*e, y, 1)], 7)), c or T['n3'])
def cloture(y, h, n, graine=1):
    r = random.Random(graine); return ''.join(p(f'M{x} {y+60}V{y-h+r.uniform(-9, 9):.0f}l13 -14l13 14V{y+60}Z', n)+p(f'M{x-1} {y-h-2}l14 -15l14 15v7l-14 -13l-14 13Z', T['blanc']) for x in range(-20, 1100, 58))+p(f'M-10 {y-h*.62:.0f}H1100v13H-10Z', n)+p(f'M-10 {y-h*.62-6:.0f}H1100v6H-10Z', T['blanc'])
def p26():
    """Sur la route, un homme les arrête, la main levée."""
    ton('soir', **SOIR2); n = T['noir']; s = ciel(bas=880)+g('translate(0 120)', pays())+p('M-10 878H1100V1400H-10Z', T['sol'][1])
    s += poteaux([(66, 980, 560), (1016, 972, 540)], T['moyen'])
    Y, t = 1010, 520; s += pose(profil('bonnet', B=[((8, -86), (12, -68)), ((-5, -84), (2, -64))], robe=False), 860, Y, t*.90, -1, T['filet'], 4, 2)+pose(profil('casquette', B=[((9, -86), (14, -68)), ((-8, -84), (0, -64))], pas=2), 700, Y, t, -1, T['filet'], 4, 2)
    s += pose(camarade(n, (33, -113)), 356, Y, t*1.02, 1, T['filet'], -4, 2)+fumee(430, 562, .82)
    s += p(poly(lissage([(-20, 890, 1), (150, 872), (330, 868), (520, 884), (700, 866), (890, 874), (1100, 890, 1), (1100, 1400, 1), (-20, 1400, 1)], 7)), T['sol'][0])+p(poly(lissage([(-20, 1090, 1), (260, 1060), (560, 1110), (840, 1070), (1100, 1110, 1), (1100, 1400, 1), (-20, 1400, 1)], 7)), T['sol'][1])
    return s+traces([(1090-26*i, 1016+3*math.sin(i)) for i in range(11)], T['sol2'][4], 1.5, 1.6)+flocons(60, 21)
def p27():
    """Seul, derrière la palissade. La braise, la fumée, le disque."""
    ton('soir', **SOIR2); n = T['noir']; s = ciel(bas=1000)+g('translate(0 250)', pays())
    s += pose(camarade(n), 520, 1250, 830, 1, T['filet'], -5, 3); s += fumee(638, 526, 1.8, T['n3'])
    return s+cloture(1090, 190, n)+p(poly(lissage([(-20, 1050, 1), (200, 1022), (430, 1048), (680, 1016), (900, 1044), (1100, 1020, 1), (1100, 1400, 1), (-20, 1400, 1)], 7)), T['sol'][0])+flocons(70, 33)
def immeuble(w, h, n, a, r, style=0):
    """Une belle façade de bourgeois : corniche, mansarde, fenêtres."""
    s = p(f'M0 40V{-h}H{w}V40Z', n)+p(f'M-8 {-h}H{w+8}v-13H-8Z', n)
    s += p(f'M4 {-h-13}L{w*.16:.0f} {-h-66}H{w*.84:.0f}L{w-4} {-h-13}Z', a)+p(f'M{w*.2:.0f} {-h-66}v-40h20v40ZM{w*.7:.0f} {-h-66}v-54h16v54Z', n) if style != 1 else p(f'M0 {-h-13}L{w/2} {-h-110}L{w} {-h-13}Z', a)+tr(f'M{w/2} {-h-108}v-46', n, 5)
    for j in range(int(h/62)):
        for i in range(max(2, int(w/40))): x = (i+.5)*w/max(2, int(w/40)); s += p(f'M{x-8:.1f} {-h+22+j*62}h16v30h-16Z', T['vitre'] if r.random() < .5 else a)
        s += tr(f'M0 {-h+62+j*62}H{w}', a, 3)
    return s
def p28():
    """Son idée : la vieille ville s'écroule, et des tiges poussent dans les ruines."""
    n = T['noir']; r = random.Random(19); s = ciel(bas=900)+p('M-10 860H1100V1400H-10Z', T['sol'][2])
    for x, w, h, a, st, dy in [(-40, 150, 380, -9, 0, 40), (86, 120, 300, 13, 1, 60), (196, 150, 430, -5, 0, 30), (352, 96, 210, 20, 0, 90), (640, 120, 250, -21, 0, 80), (752, 150, 440, 8, 0, 30), (892, 124, 330, -12, 1, 60), (1000, 150, 400, 10, 0, 40)]:
        f = immeuble(w, h, n, T['pan'], r, st); s += g(f'translate({x} {900+dy}) rotate({a} {w/2} 0)', g('translate(3 -2)', f.replace(n, T['filet']).replace(T['pan'], T['filet']).replace(T['vitre'], T['filet']))+f+tr(f'M{w*.5:.0f} {-h}l{-w*.12:.0f} {h*.2:.0f}l{w*.2:.0f} {h*.14:.0f}l{-w*.16:.0f} {h*.22:.0f}l{w*.1:.0f} {h*.2:.0f}', T['anneaux'][2], 4))
    for x, y, a, e in [(300, 560, 24, 1.6), (430, 640, -40, 1.2), (668, 560, 60, 1.5), (612, 690, 12, 1.1), (380, 760, 50, 1.4), (720, 720, -20, 1.1), (520, 780, 34, 1.5)]: s += brique(x, y, a, e, n, T['anneaux'][1])
    C = [(x, 980+34*math.sin(x/83)-120*math.exp(-((x-540)/330)**2)+r.uniform(-14, 14)) for x in range(-40, 1141, 36)]
    s += houille(poly([(-40, 1420)]+C+[(1140, 1420)]), 7, lambda x, y, r: 4.8+(y-900)/130+abs(x-540)/400+r.uniform(-1.5, 1.5)-(2.6 if r.random() < .10 else 0), 56, y0=800)
    for x, h in [(540, 400), (440, 250), (650, 290), (350, 180), (744, 200), (236, 130), (850, 150), (590, 170), (492, 150)]: y = 990+34*math.sin(x/83)-120*math.exp(-((x-540)/330)**2); s += pousse(x+3, y-3, h, random.Random(x), T['filet'], T['filet'], 6)+pousse(x, y, h, random.Random(x), n, n, 6)
    return s


# ------------------------------------------------------------ le puits, le bois, l'eau
def planches(x, w, y0=-20, y1=1400, trou=None):
    """La paroi de bois du puits, en coupe : des madriers empilés."""
    s = ''; r = random.Random(int(x)); y = y0
    while y < y1:
        h = r.choice((52, 60, 68)); c = r.choice(('#c98a6c', '#bd7d60', '#d39878'))
        if not (trou and trou[0] < y+h/2 < trou[1]): s += p(f'M{x} {y}h{w}v{h-4}h{-w}Z', c)+p(f'M{x} {y}h{w}v8h{-w}Z', '#e6b498')+tr(f'M{x+6} {y+h*.5}q{w*.4} -6 {w-14} 2', '#a5684d', 2.4)+p(f'M{x-5} {y+h*.3:.0f}h{w+10}v6h{-w-10}Z', PU[8])
        y += h
    return s
def p29():
    """La nuit, dans le puits. À cheval sur une poutre, il scie la paroi."""
    n = T['noir']; s = houille(None, 21, lambda x, y, r: 6.2+abs(x-540)/170+r.uniform(-1.2, 1.2), 64)
    s += p('M250 -20H830V1400H250Z', PU[8])+''.join(p(irreg(SX, SY, k, k*1.02, i, k=.03), c) for i, (k, c) in enumerate(((SR*1.9, PU[7]), (SR*1.62, '#6b5a5e'), (SR*1.36, '#a9604c'), (SR*1.16, PU[1]))))+el(SX, SY, SR, SR, T['soleil'])
    s = clip('M-20 -20H1100V1400H-20Z', s); s += planches(196, 58)+planches(826, 58)
    for y in (70, 1010, 1270): s += p(f'M252 {y}H828v34H252Z', PU[9])+p(f'M252 {y}H828v7H252Z', PU[6])
    s += tr('M330 -20V1400M352 -20V1400', PU[9], 7)+''.join(tr(f'M330 {y}h22', PU[9], 6) for y in range(10, 1400, 44))                                  # les échelles
    f = accroupi('barbe', n, B=[((20, -66), (47, -62)), ((16, -62), (45, -57))], a=6)
    s += pose(f, 560, 706, 460, 1, PU[0], -4)+p('M252 690H828v44H252Z', n)+p('M252 690H828v8H252Z', PU[1])
    s += p('M706 486L854 508L852 524L704 498Z', '#dfe4e2')+''.join(p(f'M{712+i*11} {499+i*1.7:.1f}l5 9l6 -8Z', '#dfe4e2') for i in range(13))+p('M690 474q22 -6 24 12v18q-22 8 -28 -8Z', n)+p('M826 496h58v12h-58Z', n)      # la scie et l'entaille
    r = random.Random(3); s += ''.join(el(round(840-r.uniform(-20, 60)), round(530+r.uniform(0, 330)), 3.4, 3.4, PU[0]) for _ in range(34))
    s += el(438, 660, 30, 30, PU[1], op=.5)+tr('M438 690v-22', PAIN, 5)+p('M438 640Q450 658 444 667Q438 674 432 667Q427 658 438 640Z', '#ffd9a0')            # l'allumette, plantée dans la poutre
    return s+tr('M520 724V860M600 724V840', n, 1) if 0 else s
EAU = ['#7fa6b3', '#5f8c9c', '#467484', '#335c6c', '#244655', '#183340']
def coupe(etat='intacte'):
    """Le puits coupé en deux : la houille, le vide, la paroi de bois, et de l'autre côté l'eau."""
    s = fond(PU[7])+disque(an=('#53636e', '#8a6a66', '#cf7257'))
    s += houille('M-20 -20H130V1400H-20Z', 12, lambda x, y, r: 6.4+r.uniform(-1.6, 1.6), 54, x1=180)+p('M130 -20H146V1400H130Z', PU[9])
    for y in range(40, 1400, 190): s += p(f'M146 {y}H470v14H146Z', PU[8], op=.85)
    s += tr('M176 -20V1400M196 -20V1400', PU[9], 6)+''.join(tr(f'M176 {y}h20', PU[9], 5) for y in range(8, 1400, 40))
    r = random.Random(5)                                          # la mer souterraine, en grandes lames
    s += p('M524 -20H1100V1400H524Z', EAU[3], op=.80)
    for i in range(11):
        y = -30+i*132; c = EAU[(1, 2, 3, 2, 3, 4, 3, 4, 5, 4, 5)[i]]; s += p(poly(lissage([(524, y, 1)]+[(524+j*58, y+26*math.sin(j*1.15+i*1.9)) for j in range(1, 10)]+[(1100, y, 1), (1100, y+74, 1)]+[(1046-j*58, y+74+24*math.sin(j*1.1+i*2.3)) for j in range(0, 9)]+[(524, y+70, 1)], 5)), c, op=.62)
        for _ in range(4): X = r.uniform(560, 1020); s += tr(f'M{X:.0f} {y+r.uniform(10, 60):.0f}q26 -11 52 0t52 0', EAU[0], 3.4, .75)
    for _ in range(26): s += el(round(r.uniform(550, 1060)), round(r.uniform(20, 1340)), (q := r.choice((4, 6, 9))), q, 'none', EAU[0], 2.4, .8)
    return s
def jet(x, y, l, h, c=None): return p(f'M{x} {y-4}Q{x-l*.6:.0f} {y-2} {x-l} {y+h}Q{x-l*.5:.0f} {y+12} {x} {y+5}Z', c or EAU[0])+''.join(el(round(x-l+6*i), round(y+h+12+9*i), 4, 6, c or EAU[0]) for i in range(3))
def p30():
    """D'un côté le vide, de l'autre une mer. Entre les deux, une paroi de bois."""
    s = coupe()+planches(470, 54); s += p('M462 606H532V622H462Z', PU[9])+jet(468, 612, 86, 120)+jet(468, 560, 54, 84)+jet(468, 694, 66, 104)
    return s+tr('M476 560l18 22l-10 26l22 30l-12 28l14 26', PU[9], 5)
def p31():
    """La plateforme passe tout contre la paroi fendue."""
    s = coupe()+planches(470, 54); n = T['noir']; x, y = 322, 560
    s += tr(f'M{x} -20V{y-150}', n, 7)+tr(f'M{x} {y-154}L{x-92} {y-48}M{x} {y-154}L{x+92} {y-48}', n, 5)+g(f'translate({x} {y}) scale(1.3)', plateforme(0, 0, n, gens=((-46, 88, 'b'), (48, 84, 'c')), etienne_=None)+g('translate(-14 1)', etienne(0, 0, 94, noir=n, filet=None, paquet=False))+g('translate(18 1)', dos(random.Random(5), 86, n, n, 0, genre='f')))
    s += p('M462 606H532V622H462Z', PU[9])+jet(468, 612, 40, 150)+jet(468, 694, 74, 124)+jet(468, 540, 26, 70)
    return s+tr('M476 540l18 32l-10 36l22 30l-12 38l14 36', PU[9], 6)
def p32():
    """La paroi cède. La mer entre."""
    s = coupe(); s += planches(470, 54, trou=(380, 800)); r = random.Random(8)
    V = [(540, 372, 1), (440, 404), (330, 480), (236, 610), (190, 760), (166, 960), (146, 1130, 1), (146, 1400, 1), (600, 1400, 1), (572, 1240), (628, 1090), (566, 930), (622, 790), (570, 650), (606, 520), (562, 430)]
    s += p(poly(lissage(V, 9)), EAU[2])
    for k, c in ((.82, EAU[1]), (.62, EAU[0]), (.36, '#b9d0d4')): s += p(poly(lissage([(690, 480, 1), (440+(1-k)*40, 420+(1-k)*150), (340+(1-k)*70, 510+(1-k)*150), (256+(1-k)*110, 650+(1-k)*140), (222+(1-k)*130, 800+(1-k)*140), (204+(1-k)*150, 1010+(1-k)*110, 1), (290+(1-k)*110, 830+(1-k)*60), (376+(1-k)*70, 660+(1-k)*60), (470, 560+(1-k)*60), (590, 530+(1-k)*20)], 7)), c, op=.85)
    C = lissage([(536, 366), (440, 398), (384, 432), (330, 478), (282, 540), (238, 612), (212, 690), (190, 770), (178, 850), (164, 940), (152, 1060), (150, 1110)], 7)[:77]
    E_ = [(x+r.uniform(-16, 12), y+r.uniform(-14, 14), r.uniform(9, 27)*(1.1 if i % 4 == 0 else .8)) for i, (x, y) in enumerate(C)]
    s += ''.join(el(round(x+5), round(y+8), round(q), round(q*.9), EAU[1]) for x, y, q in E_)+''.join(el(round(x), round(y), round(q*.95), round(q*.84), T['blanc']) for x, y, q in E_)+''.join(tr(f'M{x+20:.0f} {y+26:.0f}q-20 40 -26 84', T['blanc'], 4, .7) for x, y in C[6:66:6])
    s += p(poly(lissage([(146, 1130, 1), (210, 1104), (290, 1138), (370, 1100), (450, 1134), (540, 1108), (640, 1136), (720, 1120, 1), (640, 1220), (690, 1300), (610, 1400, 1), (146, 1400, 1)], 7)), EAU[3])+''.join(el(x, y, q, q*.8, T['blanc']) for x, y, q in [(160+i*13+r.uniform(-6, 6), 1112+r.uniform(-14, 16), r.uniform(9, 26)) for i in range(24)])
    for x, y, a in [(300, 370, -38), (232, 470, 24), (392, 330, -14), (180, 620, -60), (420, 250, 30)]: s += g(f'translate({x} {y}) rotate({a})', p('M-62 -15H62L54 0L64 15H-58L-66 2Z', '#c98a6c')+p('M-62 -15H62V-8H-62Z', '#e6b498')+tr('M-40 4q40 -7 84 0', '#a5684d', 2.6))
    for _ in range(40): s += el(round(r.uniform(150, 470)), round(r.uniform(250, 1080)), (q := r.choice((4, 6, 8))), q, T['blanc'])
    return s


# ------------------------------------------------------------ enfermés
def poche(c, an, graine=17, dec=0.):
    """Une poche dans la roche, autour du disque."""
    s = houille(None, graine, lambda x, y, r: 2.6+dec+(math.hypot((x-SX)*.92, y-SY)-SR)/70+r.uniform(-1., 1.), 64)
    r = random.Random(4); d = poly(lissage([(SX+(SR*1.45+r.uniform(-26, 34))*math.cos(i/26*math.tau), SY+30+(SR*1.40+r.uniform(-26, 30))*math.sin(i/26*math.tau)) for i in range(26)], 2)); return s+p(d, an[0])+el(SX, SY, SR*1.22, SR*1.22, an[1])+el(SX, SY, SR*1.10, SR*1.10, an[2])+el(SX, SY, SR, SR, c)
def assis(genre, n, B=None, a=0):
    """Assis au bord, de profil : les jambes pendent dans l'eau, on ne les voit pas."""
    s = accroupi(genre, n, B, a); return s
def p33():
    """Une poche d'air, une lampe, de l'eau partout."""
    n = T['noir']; s = poche('#b8432c', ('#4a3b41', '#6e4540', '#94493a'), dec=1.2)
    s += pose(assis('casquette', n, [((13, -56), (28, -46)), ((8, -58), (27, -50))], 12), 436, 730, 390, 1, PU[1], 3)+pose(assis('bonnet', n, [((13, -56), (28, -48)), ((8, -58), (26, -50))], 20), 652, 730, 362, -1, PU[1], -3)
    s += houille(poly([(300, 716), (420, 698), (560, 706), (700, 696), (800, 716), (860, 800), (240, 800)]), 5, lambda x, y, r: 7.4+r.uniform(-1.4, 1.2), 44, x0=200, x1=900, y0=660, y1=830)+lampe(544, 664, 96)
    y0 = 760; s += p(poly(lissage([(-20, y0, 1)]+[(x, y0+7*math.sin(x/38)) for x in range(20, 1080, 46)]+[(1100, y0, 1), (1100, 1400, 1), (-20, 1400, 1)], 5)), EAU[5])
    r = random.Random(7)
    for i in range(17): y = y0+22+i*i*2.0+i*4; w = (190-i*3)*(1+.25*math.sin(i*2.1)); s += p(irreg(540+14*math.sin(i*1.7), y, w, 5+i*.75, i, k=.05), ('#b8432c', '#94493a')[i % 2], op=.95-.03*i)
    for _ in range(38): y = y0+16+r.random()*580; x = r.choice((r.uniform(-20, 300), r.uniform(780, 1080))); l = 30+(y-y0)*.16; s += tr(f'M{x:.0f} {y:.0f}q{l*.5:.0f} -9 {l:.0f} 0t{l:.0f} 0', EAU[3], 3.6)
    return s
def p34():
    """Un trou de jour. Il est seul, les cheveux blancs ; le bonnet est à côté de lui."""
    n = T['noir']; J = T['blanc']; s = poche('#bfced2', ('#738892', '#8da1aa', '#a7b8be'), dec=0.)
    for a, b in ((-210, -70), (-30, 110), (150, 240)): s += p(poly([(SX+a*.5, SY+90), (SX+b*.5, SY+90), (SX+b*1.9, 1400), (SX+a*1.9, 1400)]), J, op=.13)
    s += clip(rond(SX, SY, SR), p(poly([(SX-150, SY-SR), (SX+150, SY-SR), (SX+230, SY+SR), (SX-230, SY+SR)]), J, op=.55))
    s += tr(f'M{SX+84} 246V930M{SX+134} 246V930', PU[8], 8)+''.join(tr(f'M{SX+82} {y}H{SX+136}', PU[8], 7)+tr(f'M{SX+88} {y-3}H{SX+130}', PU[1] if y > 664 else J, 2) for y in range(276, 930, 42))      # l'échelle des sauveteurs
    s += gravats2(935)
    s += pose(accroupi('cheveux', n, [((14, -52), (22, -34)), ((8, -54), (20, -36))], 26).replace(p(poly(lissage([(-7.6, -5), (-10, -14), (-8, -24), (0, -28.4), (6, -26), (8, -19), (3, -20), (-3, -14)], 5)), n), p(poly(lissage([(-7, -3), (-10.5, -13), (-9, -24), (0, -29.4), (7, -26), (8.6, -18.6), (3, -19), (-1, -12)], 5)), PAPIER)), 470, 1050, 430, 1, J, 4, 3)
    s += gravats2(1005, 23)
    return s+g('translate(716 1040) rotate(-10) scale(.95)', beguin())+lampe(272, 1050, 110, False)
def gravats2(y0, graine=9):
    r = random.Random(graine); C = [(x, y0+22*math.sin(x/140)+r.uniform(-13, 13)) for x in range(-40, 1141, 34)]
    return houille(poly([(-40, 1420)]+C+[(1140, 1420)]), graine, lambda x, y, r: 3.9+(y-y0)/140+max(0, abs(x-SX)-150)/120+r.uniform(-1.1, 1.1), 52, tons=['#eef1ee', '#dbe3e2', '#c3cfd2', '#a5b5bc', *PU[4:]], y0=y0-70)


# ------------------------------------------------------------ la fin
def p35():
    """La roue tourne de nouveau. Tous rentrent, tête basse."""
    s = ciel()+pays()+mine(ouverte='grand')+sol(); n = T['noir']; s += ''.join(tr(f'M{SX+r_*math.cos(a):.0f} {SY+r_*math.sin(a):.0f}A{r_} {r_} 0 0 1 {SX+r_*math.cos(a+.5):.0f} {SY+r_*math.sin(a+.5):.0f}', T['blanc'], 5) for r_, a in ((112, -2.2), (112, .4), (124, -1.0), (124, 2.2)))
    r = random.Random(12); z = 30
    while z < 760:
        t = .74*z+18
        for sg in (-1, 1):
            x = 540+sg*(.13*(z+34)+3)+r.uniform(-.04, .04)*t; y = HZ+z+r.uniform(-.06, .06)*t; s += g(f'translate({x:.1f} {y:.1f})', dos(r, t*r.uniform(.92, 1.04), teinte(T['pan'], n, min(1, z/300)), T['filet'], 1+t*.007))
        y = HZ+z; w = t*.60; c = T['route'][min(4, bande(y))]
        if y-t*.3 < 1380: s += p(poly(lissage([(540-w, y+t*.14, 1), (540-w*.7, y-t*.18), (540-w*.3, y-t*.27), (540, y-t*.22), (540+w*.3, y-t*.27), (540+w*.7, y-t*.18), (540+w, y+t*.14, 1)], 6)), c)
        z = z*1.24+4
    return s
def printemps_pays():
    r = random.Random(3); s = pays()
    for x in (322, 352, 384, 700, 730): s += peuplier(x, HZ+3, r.uniform(120, 168), T['moyen'], r)+''.join(el(round(x+r.uniform(-15, 15)), round(HZ-r.uniform(36, 150)), 6, 9, r.choice(('#7fae3c', '#97c055', '#62923a'))) for _ in range(34))
    return s
def champ(route=True): return sol(route)+''.join(pousse(x, y, h, random.Random(i), '#4b7f2a', '#a9cf5e', 2, 1.6+h*.03) for i, (x, y, h) in enumerate(sorted([(540+(1 if i % 2 else -1)*(((i*37) % 97)/97*560+30), HZ+16+((i*61) % 101)/101*600, 0) for i in range(150)], key=lambda q: q[1])) for h in [10+(y-HZ)*.085] if abs(x-540) > (.36*(y-F0) if route else 0))
def p36():
    """Avril. Le vert arrive d'un coup. Étienne s'en va sur la route, les cheveux blancs."""
    ton('printemps'); s = ciel()+printemps_pays()+champ(); y, t = 1010, 206; f = etienne(540, y, t, cycle=.12, m=1, noir=T['noir'], filet=T['filet'], larg=3.4)
    s += ombre(540, y, t, etienne(0, 0, 138, cycle=.12, m=1, noir='#b7a98c', filet=None), 1.6)+f; e = t/138; s += p(f'M{540-7.6*e:.1f} {y-128.2*e:.1f}H{540+7.6*e:.1f}L{540+6.4*e:.1f} {y-119*e:.1f}Q540 {y-116*e:.1f} {540-6.4*e:.1f} {y-119*e:.1f}Z', PAPIER)
    s += p(poly(lissage([(540-t*.4, y+t*.03, 1), (540-t*.2, y-t*.22), (540, y-t*.24), (540+t*.2, y-t*.22), (540+t*.4, y+t*.03, 1), (540, y+t*.07)], 6)), T['route'][3])+''.join(tr(f'M{x:.0f} {y+6+q:.0f}q{h*.1:.0f} {-h*.7:.0f} {h*.45*d:.0f} {-h:.0f}', c, 3) for x, q, h, d, c in [(w.uniform(488, 596), w.uniform(-8, 8), w.uniform(18, 50), w.choice((-1, 1)), w.choice(('#4b7f2a', '#6f9e3a', '#97c055'))) for w in map(random.Random, range(26))])
    return s+corbeaux([(250, 250, .8), (320, 214, .6), (820, 180, .7), (770, 226, .5)])
def alveole(x, y, r_, fig=None, c=None):
    """Une petite galerie dans la terre : un rond de lumière, un mineur dedans."""
    k = r_/SR; return p(irreg(x, y, r_*1.36, r_*1.30, int(x), k=.05), '#6b4a48')+p(irreg(x, y, r_*1.18, r_*1.14, int(y), k=.04), PU[1])+el(x, y, r_, r_, c or T['soleil'])+(clip(rond(x, y, r_), fig) if fig else '')
def mineur(x, y, t, sens=1):
    """Un mineur coupé à la taille, le pic levé."""
    n = '#12151b'; f = profil('cuir', n, [((17, -104), (27, -122)), ((14, -98), (22, -110))], 8)+g('translate(16 -98) rotate(30) scale(.60)', pioche(n)); return pose(f, x, y, t, sens, PU[0], 2, 1.4, n)
TROUS = [(540, 452, 212, 1), (168, 330, 76, 1), (914, 352, 84, -1), (226, 640, 98, -1), (884, 668, 104, 1), (108, 902, 70, 1), (420, 850, 88, 1), (676, 908, 80, -1), (980, 940, 66, -1), (250, 1110, 86, -1), (540, 1150, 92, 1), (828, 1170, 84, 1), (60, 1240, 56, -1), (1030, 1240, 54, -1)]
def sous_terre():
    """La plaine n'est plus qu'une bande verte, tout en haut ; dessous, la terre noire."""
    ton('printemps'); s = fond(T['ciel'])+p('M-10 60Q300 40 560 66T1100 52V140H-10Z', T['n2'])
    r = random.Random(3); s += ''.join(maison(x, 128, 26, 17, T['moyen'], r=r) for x in range(-10, 250, 28))+chevalet(300, 128, 86, T['moyen'], 4)+cheminee(338, 128, 74, 6, T['moyen'], T['n1'])+''.join(peuplier(x, 130, r.uniform(58, 84), T['entre'], r) for x in (700, 724, 900, 980, 1004))
    s += houille(poly([(-20, 1420), (-20, 176)]+[(x, 176+6*math.sin(x/60)) for x in range(20, 1080, 40)]+[(1100, 176), (1100, 1420)]), 44, lambda x, y, r: 7.6+r.uniform(-1.7, 1.4)-(1.6 if r.random() < .12 else 0), 60, y0=120)
    s += p(poly([(-20, 126)]+[(x, 124+4*math.sin(x/80)) for x in range(20, 1080, 40)]+[(1100, 126), (1100, 176)]+[(x, 178+6*math.sin(x/60)) for x in range(1080, 0, -40)]+[(-20, 176)]), '#5f9134')+p(poly([(-20, 126)]+[(x, 124+4*math.sin(x/80)) for x in range(20, 1080, 40)]+[(1100, 126), (1100, 142), (-20, 142)]), '#97c055')
    s += ''.join(tr(f'M{x} 128q{(x*7)%9-4} -9 {(x*5)%13-6} -16', '#6f9e3a', 2.6) for x in range(4, 1080, 9))
    return s
def racines(graine=2):
    r = random.Random(graine); return ''.join(tr(f'M{x} 176q{r.uniform(-14, 14):.0f} 24 {r.uniform(-8, 8):.0f} {r.uniform(34, 78):.0f}', '#7d6a4a', r.uniform(2, 3.6)) for x in range(14, 1080, 38))
def p37():
    """Sous ses pieds, toute la terre travaille."""
    s = sous_terre()+racines(); s += etienne(560, 150, 104, cycle=.12, m=1, noir=T['noir'], filet=T['filet'], larg=1.6)+''.join(tr(f'M{x} 150q2 -13 {(x*3)%9-4} -24', '#6f9e3a', 3) for x in range(532, 592, 6))
    return s+''.join(alveole(x, y, r_, mineur(x-sg*r_*.26, y+r_*1.62, r_*2.05, sg)) for x, y, r_, sg in TROUS)
def graine_(x, y, r_):
    c = T['soleil']; return p(irreg(x, y, r_*1.30, r_*1.26, int(x), k=.05), '#6b4a48')+p(irreg(x, y, r_*1.14, r_*1.10, int(y), k=.04), PU[1])+el(x, y, r_, r_, c)+p(poly(lissage([(x-r_*.02, y-r_, 1), (x-r_*.5, y-r_*.5), (x-r_*.62, y+r_*.1), (x-r_*.3, y+r_*.66), (x, y+r_*.96, 1), (x-r_*.1, y+r_*.3), (x-r_*.16, y-r_*.3)], 7)), '#b8382a')+tr(f'M{x} {y-r_*.96:.1f}Q{x-r_*.2:.1f} {y:.1f} {x} {y+r_*.96:.1f}', PU[0], max(2, r_*.03))
def p38():
    """Les lumières sont devenues des graines. Chacune fait monter une pousse vers le jour."""
    s = sous_terre(); r = random.Random(6); v, w = '#5f9134', '#97c055'
    for x, y, r_, sg in sorted(TROUS, key=lambda q: q[1]):        # la tige contourne les autres et sort de terre
        X = x+(0 if abs(x-540) > 30 else 0); d = r.uniform(-26, 26); hb = r.uniform(26, 70) if r_ < 150 else 92; H_ = y-r_*.96
        lat = 0 if not any(abs(x-a) < c+16 and b < y for a, b, c, _ in TROUS) else (1 if (x > 540) else -1)
        cx = x+lat*(130 if y > 700 else 70)+d; s += tr(f'M{x} {H_:.0f}C{x} {H_-60:.0f} {cx:.0f} {H_-40:.0f} {cx:.0f} {(H_+150)/2:.0f}S{x+d:.0f} 210 {x+d:.0f} {150-hb*.3:.0f}', v, max(6, r_*.085))
        s += pousse(x+d, 156, hb+30, random.Random(int(x)), v, w, 4, max(4, r_*.05))
    for x, y, r_, sg in TROUS:
        s += graine_(x, y, r_)+''.join(tr(f'M{x+q*r_*.5:.0f} {y+r_*.86:.0f}q{q*r_*.1:.0f} {r_*.3:.0f} {q*r_*.34:.0f} {r_*.62:.0f}', '#d8cfae', max(2.4, r_*.03)) for q in (-1, -.3, .5, 1))
    return s
def sortant(x, y, t, r, n, f, genre=None):
    """Un homme qui sort de terre, coupé à la taille, une motte autour de lui."""
    o = r.choice((None, None, 'pic', 'barre')); s = clip(f'M{x-t} {y-t*2}H{x+t}V{y+t*.03}H{x-t}Z', g(f'translate({x:.1f} {y+t*.40:.1f})', dos(r, t, n, f, 1.2+t*.009, o, genre))); b = bande(min(1399, y)); q = random.Random(int(x+y))
    P_ = [(x-t*.36, y+t*.06, 1), (x-t*.26, y-t*.05), (x-t*.10, y-t*.02), (x+t*.04, y-t*.07), (x+t*.18, y-t*.02), (x+t*.29, y-t*.05), (x+t*.37, y+t*.06, 1), (x, y+t*.11)]
    return s+p(poly(lissage(P_, 6)), '#3a2a26')+''.join(p(f'M{x+q.uniform(-.34, .30)*t:.0f} {y+q.uniform(-.03, .08)*t:.0f}l{t*.05:.0f} {-t*.03:.0f}l{t*.04:.0f} {t*.035:.0f}Z', '#5b413a') for _ in range(5))+''.join(pousse(x+k*t, y+t*.07, t*q.uniform(.16, .30), q, '#4b7f2a', '#a9cf5e', 3, t*.016) for k in (-.33, -.18, .20, .35))
def armee(z0, z1, raison, dens, graine, taille=.62, vide=0):
    r = random.Random(graine); z = z0; k = 0; s = ''
    while z < z1:
        t = taille*z+8; pas = z*dens; x = 540-pas*20+(k % 2)*pas*.5; L = []
        while x < 1160:
            if -70 < x < 1150: L.append(x+r.uniform(-.05, .05)*pas)
            x += pas
        for x in L: s += sortant(x, HZ+z+r.uniform(-.03, .03)*t, t*r.uniform(.9, 1.06), r, teinte(T['pan'], T['noir'], min(1, z/260)), T['filet'])
        z *= raison; k += 1
    return s
def p39():
    """Entre les sillons, des hommes noirs sortent de terre."""
    ton('printemps'); return ciel()+printemps_pays()+champ(False)+armee(120, 700, 1.62, .62, 5, .80)
def p40():
    """Ils sont partout, rang après rang, jusqu'à l'horizon."""
    ton('printemps'); return ciel()+printemps_pays()+champ(False)+armee(26, 640, 1.27, .40, 9, .46)
def p41():
    """Les quatorze pioches du début. Leur bois s'est remis à pousser."""
    ton('printemps'); s = ciel()+printemps_pays()+mine()+champ(); r = random.Random(9); n = T['noir']
    for i, (u, z) in enumerate(QUATORZE):
        y = HZ+z; x = u_(u, y); t = .56*z+44; pen = r.uniform(-7, 7); f = pioche(n, False, pen); q = random.Random(i); a = math.radians(pen); e = t/138
        s += ombre(x, y, t, pioche(T['ombre'], False, pen), 1.25)+g(f'translate({x+2.4:.1f} {y-1.6:.1f}) scale({e:.3f})', f.replace(n, T['filet']))+g(f'translate({x:.1f} {y:.1f}) scale({e:.3f})', f)
        for j, h in enumerate((30, 52, 74, 96)):                  # les feuilles, le long du manche
            X, Y = x+h*e*math.sin(a), y-h*e*math.cos(a); sg = 1 if j % 2 else -1; L = t*q.uniform(.17, .25); s += p(f'M{X:.1f} {Y:.1f}Q{X+sg*L*.2:.1f} {Y-L*.8:.1f} {X+sg*L:.1f} {Y-L*.62:.1f}Q{X+sg*L*.8:.1f} {Y-L*.02:.1f} {X:.1f} {Y:.1f}Z', ('#7fae3c', '#a9cf5e')[j % 2])+tr(f'M{X:.1f} {Y:.1f}L{X+sg*L*.8:.1f} {Y-L*.5:.1f}', '#4b7f2a', max(1.2, t*.009))
        X, Y = x+130*e*math.sin(a), y-132*e*math.cos(a); s += pousse(X, Y, t*.26, q, '#4b7f2a', '#a9cf5e', 4, t*.022)+''.join(pousse(x+k*t, y+2, t*q.uniform(.10, .2), q, '#4b7f2a', '#7fae3c', 2, t*.014) for k in (-.12, -.05, .06, .13))
    return s+corbeaux([(860, 330, .7), (930, 290, .55)])


if __name__ == '__main__': main(range(21, 42), globals())
