"""Germinal, planches 6 à 20 : le fond, la faim, la grève, la forêt, l'hiver, la fusillade. python3 …/acte2.py [numéros]"""
from acte1 import *
PAIN, CROUTE = '#fbf4e6', '#e2936f'


# ------------------------------------------------------------ le fond de la mine
def boisage(ks=(1.22, 1.75, 2.55), cx=SX, cy=SY):
    s = ''
    for i, k in enumerate(ks):
        c = (PU[7], PU[8], PU[9])[i]; f = (PU[5], PU[7], PU[8])[i]; a, b, h, q = 236*k, 196*k, 238*k, 250*k; l = 15*k
        for sg in (-1, 1): s += p(poly([(cx+sg*a, cy+q), (cx+sg*(a+l*1.5), cy+q), (cx+sg*(b+l*1.5), cy-h), (cx+sg*b, cy-h)]), c)+p(poly([(cx+sg*a, cy+q), (cx+sg*(a+l*.35), cy+q), (cx+sg*(b+l*.35), cy-h), (cx+sg*b, cy-h)]), f)
        s += p(poly([(cx-b-l*2.6, cy-h-l*1.7), (cx+b+l*2.6, cy-h-l*1.7), (cx+b+l*2.6, cy-h), (cx-b-l*2.6, cy-h)]), c)+p(f'M{cx-b-l*2.4:.0f} {cy-h-l*.3:.0f}H{cx+b+l*2.4:.0f}V{cy-h:.0f}H{cx-b-l*2.4:.0f}Z', f)
    return s
def fond_mine(graine=6, dec=0., etais=True, pas=66):
    s = houille(None, graine, lambda x, y, r: 1.1+dec+(math.hypot(x-SX, (y-SY)*.95)-SR)/92+r.uniform(-.95, .95), pas)
    return s+(boisage() if etais else '')+el(SX, SY, SR+26, SR+26, PU[0])+el(SX, SY, SR, SR, T['soleil'])
def gravats(y0, graine=1, bosses=12):
    """Le sol de la galerie, au premier plan : il cache les jambes ; la lumière du disque y descend jusqu'à nous."""
    r = random.Random(graine); C = [(x, y0+r.uniform(-bosses, bosses)) for x in range(-40, 1141, 34)]
    return houille(poly([(-40, 1420)]+C+[(1140, 1420)]), graine, lambda x, y, r: 1.0+(y-y0)/125+max(0, abs(x-SX)-(70+(y-y0)*.30))/58+r.uniform(-1., 1.), 50, y0=y0-60)
def rails(y0=752):
    s = ''; X = lambda u, y: SX+u*(120+(y-y0)*.95)
    for i in range(9): y = y0+14*1.55**i; h = 3+(y-y0)*.055; s += p(poly([(X(-1.35, y), y), (X(1.35, y), y), (X(1.35, y+h), y+h), (X(-1.35, y+h), y+h)]), PU[8])+p(poly([(X(-1.35, y), y), (X(1.35, y), y), (X(1.35, y+h*.3), y+h*.3), (X(-1.35, y+h*.3), y+h*.3)]), PU[6]) if y < 1400 else ''
    for sg in (-1, 1): s += p(poly([(X(sg*.96, y0), y0), (X(sg*1.0, y0), y0), (X(sg*1.03, 1400), 1400), (X(sg*.93, 1400), 1400)]), PU[9])+p(poly([(X(sg*.97, y0), y0), (X(sg*.985, y0), y0), (X(sg*.985, 1400), 1400), (X(sg*.955, 1400), 1400)]), PU[1])
    return s


def p6():
    """Catherine pousse un wagonnet, de profil, devant la lumière de la galerie."""
    n = T['noir']; s = fond_mine()
    s += pose(profil('bonnet', B=[((12, -92), (33, -86)), ((10, -90), (32, -82))], penche=22, pas=-6), 424, 800, 350, 1, PU[0], -3)
    c = poly(lissage([(560, 546, 1), (590, 510), (628, 518), (664, 490), (712, 502), (748, 482), (786, 514), (806, 546, 1)], 5)); s += houille(c, 3, lambda x, y, r: 6.6+r.uniform(-1.6, 1.6), 26, x0=540, x1=830, y0=460, y1=570)
    s += p('M532 538H830L798 700H564Z', n)+p('M532 538H830V552H532Z', PU[7])+''.join(tr(f'M{x} 552L{x+(681-x)*.18:.0f} 700', PU[7], 5) for x in (596, 652, 710, 768))+''.join(el(x, 716, 29, 29, n)+el(x, 716, 10, 10, PU[6]) for x in (604, 758))
    s += gravats(738, 5)+rails(748)+lampe(196, 700, 96)+p('M176 640h40v7h-40Z', n)
    return s+g('translate(906 1080) rotate(58) scale(1.7)', pioche(n))+g('translate(150 1210) rotate(-64) scale(1.9)', g('translate(0 -10)', pelle(n)))


def quignon(x, y, e, sg):
    """Une moitié de tartine : croûte, mie, et le bord rompu."""
    return g(f'translate({x} {y}) scale({sg*e} {e})', p('M-2 -15L4 -9L-1 -3L5 3L0 9L3 15Q30 17 36 6Q40 -8 28 -15Q14 -21 -2 -15Z', CROUTE)+p('M-2 -11L4 -7L-1 -2L5 3L0 8L2 11Q26 12 31 4Q34 -6 25 -11Q12 -16 -2 -11Z', PAIN))
def p7():
    """Accroupis face à face, leurs lampes au sol. Elle a rompu le pain."""
    s = fond_mine(); y = 742; t = 400; e = t/138; M_ = lambda x, h, X: ((h[0]-x)/e*X, (h[1]-y)/e)
    a, b = (474, 566), (606, 566)
    s += pose(accroupi('casquette', B=[((16, -55), M_(404, a, 1)), ((15, -54), M_(404, (468, 572), 1))], a=4), 404, y, t, 1, PU[0], 3)+pose(accroupi('bonnet', B=[((16, -55), M_(678, b, -1)), ((15, -54), M_(678, (612, 572), -1))], a=4), 678, y, t*.93, -1, PU[0], -3)
    s += quignon(524, 560, 1.3, -1)+quignon(558, 560, 1.3, 1)+gravats(706, 8)
    return s+lampe(488, 742, 104)+lampe(598, 752, 104)+g('translate(860 1010) rotate(66) scale(1.5)', pioche(T['noir']))+g('translate(250 1090) rotate(-70) scale(1.6)', pioche(T['noir']))+g('translate(330 830) scale(1.25)', coiffe('b', T['noir']))


# ------------------------------------------------------------ la table, vue du plafond
def convive(a, r=306, genre='f', e=1., c=None):
    c = c or T['noir']; k = PU[8]; f = T['filet']; b = {'c': p(poly(lissage([(-27, -4), (-24, -24), (0, -32), (24, -24), (27, -4), (20, 18), (0, 25), (-20, 18)], 6)), k)+p('M-22 14Q0 38 22 14Q0 24 -22 14Z', c), 'f': el(0, -3, 27, 28, k)+tr('M-18 -20Q0 -8 18 -20M-23 -6Q0 8 23 -6', PU[6], 2.6), 'v': el(0, -2, 25, 27, PU[4])+el(0, -8, 13, 13, PU[3])}[genre]
    corps = poly(lissage([(-62, 4), (-54, -22), (-20, -32), (20, -32), (54, -22), (62, 4), (46, 24), (24, 26), (-24, 26), (-46, 24)], 6)); br = tr('M-54 6Q-58 50 -30 72M54 6Q58 50 30 72', c, 17)
    return g(f'translate({SX+r*math.cos(a):.1f} {SY+r*math.sin(a):.1f}) rotate({math.degrees(a)+90:.1f}) scale({e})', br+g('translate(0 2.5)', p(corps, f))+p(corps, c)+b)
def table(places, pain=True):
    """Le disque est devenu la table. places : [(angle, genre, échelle ou None si la chaise est vide)]."""
    s = fond('#6d848f'); q = 90
    for j in range(17):
        for i in range(13): c = ('#7d929b', '#748a95')[(i+j) % 2]; s += p(f'M{i*q-40} {j*q-30}h{q-3}v{q-3}h-{q-3}Z', teinte(c, '#c9b4ab', max(0, .85-math.hypot(i*q-SX, j*q-SY)/620)))
    s += el(SX+16, SY+30, SR+20, SR+18, '#4d616d', op=.6)
    for a, ge, e in places:                                       # les chaises, puis ceux qui y sont
        s += g(f'translate({SX+318*math.cos(a):.1f} {SY+318*math.sin(a):.1f}) rotate({math.degrees(a)+90:.1f})', p('M-38 -26H38V30H-38Z', PU[7])+p('M-42 -36H42V-24H-42Z', PU[8])+''.join(tr(f'M{x} -22V28', PU[6], 3) for x in (-22, -7, 8, 23)))
    for a, ge, e in places: s += convive(a, 306, ge, e) if e else ''
    s += el(SX, SY, SR+4, SR+4, '#b33b25')+el(SX, SY, SR, SR, T['soleil'])
    s += clip(rond(SX, SY, SR), ''.join(tr(f'M{x} {SY-SR}V{SY+SR}', '#c23c25', 4) for x in range(SX-SR+34, SX+SR, 61))+tr('M352 470q90 -12 170 4M600 380q70 10 130 0M420 590q60 8 120 -2', '#c23c25', 3))
    for a, ge, e in places: x, y = SX+146*math.cos(a), SY+146*math.sin(a); s += el(round(x+4), round(y+6), 35, 34, '#a5341f')+el(round(x), round(y), 34, 34, T['blanc'])+el(round(x), round(y), 25, 25, T['sol2'][2])+el(round(x+2), round(y+2), 21, 21, T['sol'][1])
    # la pièce autour : le poêle, le lit des petits, les sabots en rang
    s += p('M60 950H330V1220H60Z', PU[9])+p('M48 938H342V962H48Z', PU[8])+''.join(el(x, y, 46, 46, PU[8])+el(x, y, 34, 34, PU[7])+tr(f'M{x-20} {y}H{x+20}', PU[9], 5) for x, y in ((132, 1038), (258, 1038), (132, 1152)))+el(258, 1152, 50, 50, '#b33b25')+el(258, 1152, 37, 37, PU[8])
    s += p('M690 930H1010V1330H690Z', PU[8])+p('M704 944H996V1316H704Z', T['sol2'][2])+p('M704 1080H996V1316H704Z', '#c96a50')+p('M704 1080H996V1104H704Z', T['blanc'])+''.join(p(poly(lissage([(x, 962), (x+110, 958), (x+116, 1030), (x-4, 1034)], 5)), T['blanc']) for x in (726, 862))+''.join(tr(f'M704 {y}H996', '#b85a42', 3) for y in (1150, 1200, 1250, 1296))
    for i in range(6): x = 384+i*46; s += ''.join(p(f'M{x+d} 1236q-1 -34 9 -44q10 10 9 44q-1 28 -9 28q-8 0 -9 -28Z', PU[9])+el(x+d+9, 1244, 5.6, 13, PU[7]) for d in (0, 20))
    if pain: s += el(544, 460, 40, 26, '#a5341f')+p(irreg(540, 452, 38, 25, 3), CROUTE)+p(irreg(538, 449, 29, 17, 4), PAIN)+tr('M522 446l10 8M536 442l10 9M550 441l8 8', CROUTE, 3.4)+g('translate(596 424) rotate(28)', p('M-34 -3H6V4H-28Z', '#dfe4e2')+p('M6 -4H34V5H6Z', PU[9]))
    return s
NEUF = [(-1.57+i*math.tau/9, q, e) for i, (q, e) in enumerate(zip('vfccffcff', (1., .98, 1.06, 1., .7, .62, .78, .66, .92)))]
def p8(): return table(NEUF)


def pile(x, y, n, l=136):
    """Une pile de pièces, vue de côté."""
    s = p(f'M{x-l/2+16} {y}h{l+20}l-30 16h{-l+10}Z', PU[6], op=.35); r = random.Random(int(x))
    for i in range(n): X = x+r.uniform(-5, 5); Y = y-25*i; s += p(f'M{X-l/2:.1f} {Y-23}h{l}q6 11 0 23h{-l}q-6 -11 0 -23Z', PU[9])+p(f'M{X-l/2:.1f} {Y-23}h{l}q5 9 1 18h{-l-2}q-4 -9 1 -18Z', '#e9c8b4' if i % 2 else '#f3d9c8')+p(f'M{X+l*.16:.1f} {Y-23}h{l*.34:.0f}q5 9 1 18h{-l*.34:.0f}Z', '#d99a7e')+''.join(tr(f'M{X-l/2+9+j*12:.1f} {Y-19}v11', '#c98a70', 2.2) for j in range(int(l/12)))
    return s
def p9():
    """Les piles de pièces descendent en escalier, sous les yeux des mineurs."""
    s = ciel()+pays(900); s += p('M-10 900H1100V1400H-10Z', T['sol'][1])
    s += p('M-10 942H1100V1400H-10Z', T['mine'])+p('M-10 930H1100V950H-10Z', T['pan'])+p('M-10 926H1100V932H-10Z', T['anneaux'][2])
    for x, n in ((122, 23), (304, 18), (486, 13), (668, 8), (850, 4), (1000, 1)): s += pile(x, 928, n)
    s += foule(430, 860, 11, lambda z: 0, 0, 1.22, .32)
    return s+p(poly(lissage([(-20, 1240, 1), (150, 1214), (360, 1246), (560, 1216), (780, 1250), (960, 1220), (1100, 1244, 1), (1100, 1400, 1), (-20, 1400, 1)], 7)), T['sol'][0])


# ------------------------------------------------------------ la grève
def pelle(n): return tr('M0 4V-96', n, 7)+tr('M-14 -98H14', n, 8)+p('M-19 -2H19L20 34Q0 58 -20 34Z', n)
def outils_a_terre():
    n = T['noir']; s = ''
    for x, y, e, a, f in [(150, 1010, 1.5, 62, pioche), (330, 960, 1.05, -48, pelle), (870, 985, 1.3, -66, pioche), (740, 940, .95, 38, pelle), (60, 1190, 1.9, 24, pelle), (1010, 1170, 1.9, -30, pioche)]: s += g(f'translate({x+8} {y+10}) rotate({a}) scale({e} {e})', f(T['ombre'])).replace('opacity="1"', 'opacity=".6"')+g(f'translate({x} {y}) rotate({a}) scale({e})', f(n))
    return s
def tas(x, y, e=1.):
    """Les outils posés en faisceau, les fers en l'air : plus personne ne travaille."""
    n = T['noir']; s = el(x+20*e, y+6*e, 230*e, 26*e, T['ombre'], op=.5)
    for dx, a, h, f in [(-168, 38, 1.75, pioche), (160, -38, 1.75, pelle), (-104, 21, 2.05, pelle), (98, -21, 2.05, pioche), (-26, 4, 2.4, pioche)]:
        q = f(n) if f is pioche else g('translate(0 -100) rotate(180)', p('M-19 -2H19L20 34Q0 58 -20 34Z', n)+tr('M0 4V-104', n, 7)); s += g(f'translate({x+dx*e:.0f} {y}) rotate({a}) scale({h*e:.2f})', g('translate(2 -1.5)', q.replace(n, T['filet']))+q)
    return s+congere(x, y+8, 226*e, 44*e, 5)
def wagonnet(x, y, e, plein=False):
    n = T['noir']; s = p(f'M{x-150*e} {y-150*e}H{x+150*e}L{x+118*e} {y}H{x-118*e}Z', n)+p(f'M{x-150*e} {y-150*e}H{x+150*e}V{y-137*e}H{x-150*e}Z', T['pan'])+p(f'M{x-152*e} {y-156*e}H{x+152*e}V{y-149*e}H{x-152*e}Z', T['blanc'])
    s += ''.join(tr(f'M{x+d*e} {y-136*e}L{x+d*.78*e} {y}', T['pan'], 6*e) for d in (-90, -30, 30, 90))+''.join(el(round(x+d*e), round(y+12*e), 27*e, 27*e, n)+el(round(x+d*e), round(y+12*e), 9*e, 9*e, T['pan']) for d in (-76, 76)); return s
def p10():
    """La roue s'est arrêtée. Les outils sont en tas dans la neige."""
    s = ciel()+pays(fumees=False)+mine(ouverte=False, fumee=False)+sol()
    s += g('rotate(-9 170 930)', wagonnet(170, 930, .62))+congere(170, 948, 150, 40, 2)+g('rotate(12 930 960)', wagonnet(930, 960, .72))+congere(930, 984, 170, 46, 4)
    return s+tas(540, 1130, 1.12)+corbeaux([(420, 250, .8), (360, 215, .6), (760, 240, .7), (470, 205, .5)])
def p11():
    """Étienne, debout dans un wagonnet, au milieu d'eux."""
    s = ciel()+pays(fumees=False)+mine(ouverte='grand', fumee=False)+sol()
    s += etienne(540, 960, 292, noir=T['noir'], filet=T['blanc'], larg=4, paquet=False, bras_leve=(27, -150))+wagonnet(540, 986, .86)
    return s+foule(330, 900, 17, lambda z: max(0, 190-(z-330)*.55), .55, 1.17, .28)


# ------------------------------------------------------------ la forêt
def hetre(x, b, l, c, cl, r, h=1500, neige=True):
    """Un hêtre : tronc lisse, un peu courbe, grandes branches ; la lune en blanchit un bord."""
    q = r.uniform(-.5, .5)*l; sg = 1 if x < 540 else -1; P_ = lambda u, y: (x+u*l*(1-.28*(b-y)/h)+q*math.sin((b-y)/h*2.6), y); ys = [b-h*i/8 for i in range(9)]; s = ''
    s += p(poly(lissage([(x-l*1.15, b+l*.2, 1)]+[P_(-.5, y) for y in ys[1:]]+[P_(.5, y) for y in ys[:0:-1]]+[(x+l*1.15, b+l*.2, 1)], 6)), c)
    s += p(poly(lissage([P_(sg*.5, y) for y in ys[1:]]+[P_(sg*.30, y) for y in ys[:0:-1]], 6)), cl)
    for i in range(7):
        y = b-h*r.uniform(.28, .95); d = r.choice((-1, 1)); L = l*r.uniform(3, 6.5); d = (-1 if x < 540 else 1) if l > 40 and b-h*.55 < y or l > 40 else d; X = P_(0, y)[0]; s += p(poly(lissage([(X, y+l*.24, 1), (X+d*L*.45, y-L*.20), (X+d*L*.8, y-L*.62), (X+d*L*.9, y-L*.95, 1), (X+d*L*.70, y-L*.62), (X+d*L*.38, y-L*.30), (X, y-l*.24, 1)], 6)), c)+tr(f'M{X+d*L*.5:.0f} {y-L*.26:.0f}q{d*L*.2:.0f} {-L*.02:.0f} {d*L*.34:.0f} {-L*.16:.0f}M{X+d*L*.62:.0f} {y-L*.42:.0f}q{-d*L*.02:.0f} {-L*.14:.0f} {-d*L*.10:.0f} {-L*.28:.0f}', c, max(2.5, l*.08))
    for _ in range(9): y = b-r.uniform(.03, .9)*h; X = P_(r.uniform(-.3, .2), y)[0]; s += tr(f'M{X:.0f} {y:.0f}q{l*.14:.0f} {l*.05:.0f} {l*.26:.0f} 0', cl, 2, .6)
    return s
def clairiere(ly=SY, bras_=None):
    ton('nuit'); r = random.Random(23); s = ciel(SX, ly, SR, 800, True); L = T['loin'], T['entre'], T['moyen']
    s += p(poly(lissage([(-20, 800, 1), (-20, 700, 1)]+[(x, 700+r.uniform(-26, 26)) for x in range(40, 1080, 60)]+[(1100, 700, 1), (1100, 800, 1)], 5)), L[0])
    for i in range(34):
        x = r.uniform(-20, 1100); s += hetre(x, 786, r.uniform(12, 20), L[0], L[0], r, 760) if abs(x-540) > 170 or r.random() < .15 else ''
    s += p('M-10 780Q540 742 1100 780V1400H-10Z', T['sol'][1])
    for x in (30, 118, 214, 292, 800, 872, 962, 1052): s += hetre(x+r.uniform(-14, 14), 806, r.uniform(26, 34), L[1], T['n3'], r, 980)
    s += p('M-10 850Q540 792 1100 850V1400H-10Z', T['sol'][0])
    for x in (-18, 168, 916, 1096): s += hetre(x, 910, 62, L[2] if 0 else T['pan'], T['anneaux'][1], r, 1280)
    return s
def tronc(y=946):
    n = T['noir']; return p(poly(lissage([(300, y-34, 1), (420, y-44), (640, y-42), (782, y-36, 1), (794, y), (782, y+30, 1), (600, y+36), (400, y+34), (300, y+28, 1), (288, y)], 6)), n)+el(790, y-3, 17, 34, T['pan'])+el(790, y-3, 9, 19, T['n3'])+p(poly(lissage([(300, y-33, 1), (360, y-50), (470, y-54), (600, y-52), (720, y-48), (782, y-35, 1), (640, y-36), (420, y-36)], 6)), T['blanc'])+tr(f'M360 {y-36}l-34 -52M345 {y-60}l-20 -6', n, 9)
def p12():
    """La lune est encore basse. Étienne n'est qu'une barre d'ombre, debout derrière le tronc couché."""
    s = clairiere(590)+etienne(540, 962, 250, noir=T['noir'], filet=None, paquet=False)+tronc()
    return s+foule(300, 900, 41, lambda z: 0, .12, 1.17, .30, filet=T['n3'])
def p13():
    """La lune est montée : elle l'éclaire, le bras levé, puis toute la foule."""
    s = clairiere(SY); r = random.Random(2)
    for a, b in ((-560, -330), (-250, -120), (-60, 70), (130, 270), (350, 590)): s += p(poly([(SX+a*.10, SY+SR*.6), (SX+b*.10, SY+SR*.6), (SX+b*1.25, 1400), (SX+a*1.25, 1400)]), T['blanc'], op=.13)
    s += etienne(540, 962, 250, noir=T['noir'], filet=T['blanc'], larg=5, paquet=False, bras_leve=(21, -152))+tronc()
    return s+foule(300, 900, 41, lambda z: 0, .12, 1.17, .30, filet=T['blanc'])+flocons(26, 4, 900, T['blanc'])


# ------------------------------------------------------------ l'hiver
def p14():
    """Le village sous la neige : des toits tous pareils. Une seule cheminée fume encore."""
    r = random.Random(6); s = ciel(bas=720)+pays(690, False)+p('M-10 690H1100V1400H-10Z', T['sol'][2]); y = 742; k = 0
    while y < 1500:
        l = 46+(y-742)*.215; h = l*.62; x = -l*(1+.5*(k % 2)); c = teinte(T['moyen'], T['mine'], min(1, .15+(y-742)/560))
        while x < 1100:
            s += maison(x, y, l*1.02, h, c, True, True, r)
            if k == 3 and abs(x-620) < l*.6: X = x+l*.75; Y = y-h-l*.55; s += p(poly(lissage([(X-l*.05, Y, 1), (X-l*.10, Y-60), (X+l*.12, Y-130), (X+l*.02, Y-210), (X+l*.34, Y-290, 1), (X+l*.22, Y-200), (X+l*.32, Y-128), (X+l*.12, Y-60), (X+l*.08, Y, 1)], 7)), T['n1'])
            x += l*1.0
        s += p(poly(lissage([(-20, y-2, 1)]+[(q, y+r.uniform(-l*.05, l*.05)) for q in range(60, 1080, 90)]+[(1100, y-2, 1), (1100, y+l*.5, 1), (-20, y+l*.5, 1)], 5)), T['sol'][min(3, k)])
        y += l*.98; k += 1
    return s+flocons(150, 8)


# ------------------------------------------------------------ les soldats
def fusil(n, L=150): return p(f'M-34 6L-6 -5H{L*.62:.0f}V0H4L-28 17Z', n)+tr(f'M0 -4H{L*.86:.0f}', n, 5)+tr(f'M{L*.86:.0f} -5H{L*1.2:.0f}', n, 2.8)
def soldat(n, mode='port'):
    """Un soldat de profil : képi, capote, sac au dos, fusil et baïonnette."""
    sac = p('M-24 -108H-9V-76H-24Z', n)+p('M-27 -114H-8V-107H-27Z', n); B = [((13, -88), (24, -92)), ((6, -84), (17, -86))] if mode == 'port' else [((17, -97), (33, -104)), ((12, -90), (15, -103))]
    f = g('translate(20 -72) rotate(-74)', fusil(n, 92)) if mode == 'port' else g('translate(10 -103) rotate(-2)', fusil(n, 88)); return sac+profil('kepi', n, B, 0, True, -20)+f
def face(n, h=1.):
    """Un soldat vu de face, fusil dressé."""
    return dos(random.Random(3), 138, n, n, 0, genre='n')+p('M-9.5 -128L-8 -144Q0 -147 8 -144L9.5 -128Q0 -124 -9.5 -128Z', n)+p('M-10 -128Q0 -121 10 -128L9 -124Q0 -118 -9 -124Z', n)+tr('M17 -40V-150', n, 4)+tr('M17 -150V-176', n, 2.4)
def gueule(L, x, y, t, sens, graine, genres=None, filet=None):
    """Un camp : plusieurs rangs de profil, serrés, coupés par la neige."""
    r = random.Random(graine); s = ''
    for k in range(3):
        for i in range(L): X = x+sens*(i*t*.27+(k % 2)*t*.13)+r.uniform(-9, 9); Y = y+k*46; n = teinte(T['pan'], T['noir'], k/2); f = soldat(n) if genres is None else profil(r.choice(genres), n, r.choice([None, None, [((10, -90), (15, -112)), ((-6, -84), (2, -66))], [((-3, -84), (3, -66)), ((9, -92), (22, -104))]]), r.uniform(0, 7), False, -20); s += pose(f, round(X), Y, t*r.uniform(.93, 1.05), sens if genres is None else 1, filet or T['filet'], 3*(1 if genres is None else 1), 1.6, n)
    return s
def p15():
    """À l'aube, face à face devant la mine : la foule, et les soldats."""
    s = ciel()+pays()+mine(ouverte=False)+sol()
    s += gueule(4, -26, 1130, 400, 1, 5, ['casquette', 'casquette', 'cuir', 'bonnet', 'cheveux', 'cuir'])+gueule(4, 1110, 1130, 400, -1, 7)
    P_ = [(-20, 1050, 1)]+[(x, 1060+16*math.sin(x/70)+26*math.exp(-((x-540)/150)**2)) for x in range(40, 1060, 60)]+[(1100, 1050, 1), (1100, 1400, 1), (-20, 1400, 1)]
    return s+p(poly(lissage(P_, 6)), T['sol'][1])+p(poly(lissage([(q[0], q[1]+(90 if q[1] < 1300 else 0), *q[2:]) for q in P_], 6)), T['sol'][0])
def brique(x, y, a, e, c, d): return g(f'translate({x} {y}) rotate({a}) scale({e})', p('M-24 -11H18V11H-24Z', c)+p('M-24 -11L-16 -19H26L18 -11Z', d)+p('M18 -11L26 -19V3L18 11Z', teinte(c, '#000000', .3)))
VOL = [(206, 700, 20, 1.5), (268, 560, -30, 1.25), (352, 446, 48, 1.15), (452, 368, 12, 1.05), (560, 330, -24, 1.0), (664, 372, 66, .95), (742, 462, 30, .9), (330, 640, 80, 1.3), (606, 452, -52, .95), (468, 520, 34, 1.05), (806, 570, 8, .8)]
def ligne(y, t, n=11, pas=74):
    return ''.join(pose(face(T['noir']), 540+(i-(n-1)/2)*pas, y+(i % 2)*5, t, 1, T['filet'], 2, 2) for i in range(n))+p(poly(lissage([(110, y-2, 1)]+[(q, y-t*.32+6*math.sin(q/31)) for q in range(140, 960, 50)]+[(980, y-2, 1), (980, y+30, 1), (110, y+30, 1)], 5)), T['sol'][0])
def p16():
    """Les briques partent, par-dessus la neige, vers la rangée de soldats."""
    s = ciel()+pays()+mine(ouverte=False)+sol(False)+ligne(900, 170)
    for x, y, a, e in VOL: s += brique(x, y, a, e*1.2, T['noir'], T['anneaux'][1])
    return s+foule(430, 900, 29, lambda z: 0, 0, 1.2, .31)
def bouffee(x, y, r_, graine):
    r = random.Random(graine); L = [(x-r_*q*1.1, y+r_*.25*math.sin(q*3)-r_*.1*q, r_*(.62+.38*math.sin(1.1+q*1.7))) for q in (0, .55, 1.15, 1.8, 2.5)]
    return ''.join(el(round(a+4), round(b+7), round(c), round(c*.86), T['sol2'][3]) for a, b, c in L)+''.join(el(round(a), round(b), round(c*.97), round(c*.83), T['blanc']) for a, b, c in L)
def p17():
    """Même cadre que le 16. Une ligne de fumée court devant les soldats ; il n'y a plus personne en face."""
    n = T['noir']; s = ciel()+pays()+mine(ouverte=False)+sol(False); y, t, N, pas = 936, 214, 11, 86; r = random.Random(4)
    s += ''.join(pose(face(n), 540+(i-(N-1)/2)*pas, y+(i % 2)*5, t, 1, T['filet'], 2.4, 2) for i in range(N))
    L = [(x+r.uniform(-14, 14), y-t*.66+r.uniform(-15, 15)-22*math.sin(x/140), r.uniform(26, 48)) for x in range(76, 1010, 21)]; L += [(x+r.uniform(-20, 20), y-t*.98+r.uniform(-20, 12)-26*math.sin(x/140), r.uniform(12, 25)) for x in range(110, 980, 58)]
    s += ''.join(el(round(a+3), round(b+9), round(c*1.05), round(c*.82), T['sol2'][3]) for a, b, c in L)+''.join(el(round(a), round(b), round(c), round(c*.76), T['blanc']) for a, b, c in L)
    s += ''.join(tr(f'M{a-c*.4:.0f} {b+c*.1:.0f}q{c*.3:.0f} {-c*.5:.0f} {c*.8:.0f} {-c*.25:.0f}', T['sol2'][1], 3) for a, b, c in L[::3])
    s += p(poly(lissage([(-20, 880, 1)]+[(q, y-t*.30+7*math.sin(q/37)) for q in range(60, 1060, 60)]+[(1100, 880, 1), (1100, 1400, 1), (-20, 1400, 1)], 6)), T['sol'][1])+p(poly(lissage([(-20, 1010, 1), (240, 980), (560, 1026), (840, 984), (1100, 1016, 1), (1100, 1400, 1), (-20, 1400, 1)], 7)), T['sol'][0])
    for a in range(24): X, Y = r.uniform(40, 1040), r.uniform(1010, 1350); s += p(irreg(X, Y, 15+(Y-1000)*.03, 7+(Y-1000)*.014, a, k=.1), T['sol2'][2])           # la neige piétinée
    for a, b, q, e in [(170, 1070, 12, 1.4), (392, 1140, -20, 1.6), (610, 1080, 34, 1.4), (850, 1150, -8, 1.7), (250, 1240, 26, 2.0), (700, 1260, -30, 2.1), (980, 1070, 60, 1.4)]: s += el(a+8, b+13*e, 34*e, 9*e, T['ombre'], op=.45)+brique(a, b, q, e, n, T['anneaux'][1])
    return s
def beguin(e=1.):
    """Un bonnet blanc posé : la coiffe ronde, le bord froncé, les deux rubans."""
    O, W, D = T['ombre'], T['blanc'], T['sol2'][3]; q = 'M-38 20Q-54 34 -46 52Q-40 66 -54 78M38 20Q52 36 42 54Q36 68 50 80'; o = tr(q, O, 9)+tr(q, W, 6)
    d = lissage([(-39, 18, 1), (-41, -6), (-28, -32), (0, -42), (28, -32), (41, -6), (39, 18, 1)], 7); o += p(poly(d), O)+g('translate(0 1) scale(.95)', p(poly(d), W))
    o += tr('M-24 12Q-26 -14 -10 -32M-8 12Q-9 -14 -3 -34M8 12Q9 -14 3 -34M24 12Q26 -14 10 -32', D, 2.6)
    L = [(i*8.4, 21-abs(i)*.5) for i in range(-5, 6)]; o += ''.join(el(round(x, 1), y, 8.4, 9.6, O) for x, y in L)+''.join(el(round(x, 1), y, 6.8, 8, W) for x, y in L)
    return o+tr('M-40 11Q0 17 40 11', PU[1], 4)
def coiffe(genre, n):
    """Une coiffure tombée dans la neige, vue de trois quarts."""
    f = T['filet']; o = el(6, 12, 62, 22, T['ombre'], op=.5)
    if genre == 'c': return o+p(poly(lissage([(-46, 4), (-42, -20), (-12, -33), (26, -29), (46, -10), (44, 8), (10, 15), (-26, 14)], 6)), n)+p('M-40 6Q-66 12 -62 20Q-30 26 -8 15Z', n)+tr('M-36 -16Q0 -34 38 -16', f, 3)+el(4, -31, 4, 3, T['pan'])
    if genre == 'b': return o+el(0, 6, 60, 19, n)+p('M-34 4Q-36 -34 0 -38Q36 -34 34 4Z', n)+tr('M-27 -20Q-18 -35 4 -35', f, 3)+tr('M-34 0Q0 12 34 0', T['pan'], 5)
    return el(8, 12, 50, 34, T['ombre'], op=.5)+beguin()
QUATORZE2 = [(540, 452, 'b', 1.7, -6), (190, 180, 'c', 1., 20), (430, 120, 'f', .95, -12), (760, 170, 'c', 1.05, -30), (960, 330, 'b', 1.05, 14), (150, 440, 'f', 1.05, 24), (870, 560, 'c', 1.15, 40), (240, 700, 'b', 1.15, -22), (520, 790, 'c', 1.2, 8), (800, 830, 'f', 1.15, -16), (980, 1010, 'c', 1.25, 22), (170, 990, 'c', 1.25, -34), (440, 1080, 'b', 1.25, 12), (700, 1160, 'c', 1.3, -10)]
def p18():
    """La neige, vue de haut. Quatorze coiffures, et personne."""
    r = random.Random(31); s = fond(T['sol'][3])
    for i in range(26): x, y = r.uniform(-60, 1140), r.uniform(-40, 1400); s += p(irreg(x, y, r.uniform(120, 260), r.uniform(50, 110), i, k=.08), T['sol'][r.choice((1, 2, 2))])
    s += el(SX, SY, SR*1.566, SR*1.566, '#ecd9cf')+el(SX, SY, SR*1.30, SR*1.30, '#f0c4b2')+el(SX, SY, SR, SR, T['soleil'])
    for (x0, y0, a, n) in [(60, 1330, -64, 11), (1040, 1290, -118, 10), (330, 1340, -80, 7), (640, 60, 84, 5), (60, 80, 40, 6), (1040, 90, 128, 7)]:        # des pas qui partent dans tous les sens
        for i in range(n):
            X = x0+i*62*math.cos(math.radians(a+4*i)); Y = y0+i*62*math.sin(math.radians(a+4*i)); sg = 1 if i % 2 else -1; s += g(f'translate({X-14*sg*math.sin(math.radians(a)):.0f} {Y+14*sg*math.cos(math.radians(a)):.0f}) rotate({a+4*i})', p('M-19 -8Q0 -12 6 -8Q22 -9 22 0Q22 9 6 8Q0 12 -19 8Q-24 0 -19 -8Z', T['sol2'][4])) if math.hypot(X-SX, Y-SY) > SR+30 else ''
    for x, y, q, e, a in QUATORZE2: s += g(f'translate({x} {y}) rotate({a}) scale({e})', coiffe(q, T['noir']))
    return s


# ------------------------------------------------------------ la maison
def piece():
    """La chambre des Maheu : une fenêtre, le disque derrière les carreaux, les toits enneigés."""
    M, D, N = '#5b7280', '#4d616d', PU[8]; s = ciel(bas=700, nuages=False)+p('M-10 640H1100V760H-10Z', T['sol'][1]); r = random.Random(5)
    for i in range(9): s += maison(268+i*62, 706, 58, 40, T['moyen'], r=r)
    s += flocons(60, 3, 700)
    s += f'<path fill-rule="evenodd" d="M-10 -10H1100V1400H-10ZM296 200H784V706H296Z" fill="{M}"/>'
    for x in range(-10, 1100, 92): s += tr(f'M{x} -10V{1010}', D, 3, .8) if not 296 < x < 784 else tr(f'M{x} -10V200M{x} 706V1010', D, 3, .8)
    s += f'<path fill-rule="evenodd" d="M268 172H812V734H268ZM296 200H784V706H296Z" fill="{N}"/>'+p('M530 200H550V706H530ZM296 446H784V464H296Z', N)+p('M250 706H830V738H250Z', PU[9])+p('M296 690H784V706H296Z', T['blanc'])+tr('M296 200V690M550 200V444M296 464H530', T['filet'], 3)
    s += p('M-10 1010H1100V1400H-10Z', PU[7])+''.join(tr(f'M{540+(x-540)*.8:.0f} 1010L{540+(x-540)*1.6:.0f} 1400', PU[8], 4) for x in range(-300, 1400, 110))
    s += p('M330 1010H750L900 1400H180Z', '#c96a50', op=.55)+p('M536 1010H544L548 1400H532Z', PU[7])        # la lumière du disque, couchée sur le plancher
    return s
def chaise(x, y, e, n):
    """Une petite chaise de paille, vide."""
    s = p('M-52 -210H-38V0H-52ZM38 -210H52V0H38ZM-52 -204H52V-188H-52ZM-46 -168H46V-155H-46ZM-46 -138H46V-126H-46Z', n)+p('M-62 -92H62L70 -74H-70Z', n)+p('M-68 -74H-54V34H-68ZM54 -74H68V34H54ZM-62 -20H62V-10H-62Z', n)
    return g(f'translate({x} {y}) scale({e})', g('translate(4 -3)', s.replace(n, T['filet']))+s)
def catherine(n, c=None):
    """Catherine de dos : chignon sous le bonnet, fichu croisé, nœud du tablier. Toujours coupée à la taille."""
    c = c or PU[8]; f = PU[6]
    s = p(poly(lissage([(-7, -115), (-19, -108), (-26, -94), (-29, -66), (-28, -30), (-20, -26, 1), (-19, -44, 1), (-22, 20, 1), (22, 20, 1), (19, -44, 1), (20, -26, 1), (28, -30), (29, -66), (26, -94), (19, -108), (7, -115)], 7)), n)
    s += p(poly(lissage([(-8, -116), (-20, -107), (-25, -92, 1), (0, -56, 1), (25, -92, 1), (20, -107), (8, -116)], 6)), c)+tr('M-14 -104Q-9 -84 0 -62M14 -104Q9 -84 0 -62M-4 -110L0 -72L4 -110', n, 1.2)
    s += p('M-6.4 -112L-5.6 -124H5.6L6.4 -112Q0 -108 -6.4 -112Z', n)+p(poly(lissage([(-6, -121), (-13, -127), (-14.6, -139), (-9, -150), (0, -153.5), (9, -150), (14.6, -139), (13, -127), (6, -121), (0, -119)], 6)), n)
    B_, O = T['blanc'], '#9fb0b7'
    s += p(poly(lissage([(-15, -129, 1), (-15.6, -142), (-9, -152.5), (0, -155.5), (9, -152.5), (15.6, -142), (15, -129, 1), (8, -125.5), (0, -124), (-8, -125.5)], 6)), B_)+p(poly(lissage([(15, -129, 1), (15.6, -142), (9, -152.5), (4, -155), (10, -143), (7, -126, 1)], 6)), O, op=.6)
    s += ''.join(el(x, round(-125.6-abs(x)*.22, 1), 2.7, 2.7, B_) for x in range(-14, 15, 4))+tr('M-10 -141Q-3 -133 -2 -127M0 -147V-128M10 -141Q3 -133 2 -127', O, 1.1)+el(0, -121, 6.2, 4.6, n)+tr('M-4 -124L-8 -112M4 -124L8 -111', B_, 2)
    s += tr('M-19 -40H19', c, 3)+p('M0 -40Q-12 -50 -13 -41Q-12 -34 0 -40Q12 -50 13 -41Q12 -34 0 -40Z', c)+tr('M-2 -39L-7 -20M2 -39L6 -18', c, 2.4)
    return s
def buste(x, y, t, genre, n):
    f = catherine(n); q = f.replace(PU[8], T['filet']).replace(PU[6], T['filet']).replace(n, T['filet']).replace(T['blanc'], T['filet'])
    e = t/154; return g(f'translate({x+4} {y-3}) scale({e:.3f})', q)+g(f'translate({x} {y}) scale({e:.3f})', f)
def p19():
    """Une petite chaise vide devant la fenêtre. Catherine, de dos."""
    n = T['noir']; s = piece()+chaise(706, 1066, 1.02, n)+g('translate(736 872) rotate(-8) scale(.86)', beguin())
    return s+buste(366, 1384, 540, 'f', n)
def p20():
    """La veste et le chapeau du père, pendus au clou. Personne dedans."""
    n = T['noir']; s = piece()+chaise(790, 1090, .92, n); w = 150
    s += p(f'M52 560H262V576H52Z', PU[9])+''.join(tr(f'M{x} 576v10q0 12 12 12', PU[9], 7) for x in (92, w, 214))
    v = poly(lissage([(w-14, 610), (w-62, 640), (w-84, 700), (w-90, 830), (w-86, 902, 1), (w-60, 906, 1), (w-56, 760), (w-52, 880), (w-54, 968, 1), (w+54, 968, 1), (w+52, 880), (w+56, 760), (w+60, 906, 1), (w+86, 902, 1), (w+90, 830), (w+84, 700), (w+62, 640), (w+14, 610)], 6))
    s += p(v, PU[8], op=.5).replace('<path', '<path transform="translate(20 14)"', 1)+g('translate(4 -2)', p(v, T['filet']))+p(v, n)+tr(f'M{w} 640V960', T['pan'], 5)+''.join(el(w+9, y, 5, 5, T['pan']) for y in (690, 760, 830, 900))
    s += g(f'translate({w} 588) scale(1.18)', p('M-58 6Q0 24 58 6Q52 -8 34 -8Q36 -46 0 -48Q-36 -46 -34 -8Q-52 -8 -58 6Z', T['filet']).replace('<path', '<path transform="translate(3 -3)"', 1)+p('M-58 6Q0 24 58 6Q52 -8 34 -8Q36 -46 0 -48Q-36 -46 -34 -8Q-52 -8 -58 6Z', n)+tr('M-34 -8Q0 4 34 -8', T['pan'], 5))
    return s+buste(520, 1392, 500, 'f', n)


if __name__ == '__main__': main(range(6, 21), globals())
