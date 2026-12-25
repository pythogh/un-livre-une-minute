"""Germinal : le monde commun aux 41 planches. Neige, ciel gris-bleu, disque orange, silhouettes noires coupées aux genoux.
   ton('neige' | 'nuit' | 'soir' | 'printemps') choisit la lumière ; le grand disque reste en (SX, SY), rayon SR."""
from commun import *
from scipy.spatial import Delaunay
SX, SY, SR, HZ = 540, 452, 212, 760
F0 = HZ-34                                                        # le point de fuite de la plaine
TONS = dict(
 jaune=dict(ciel='#4a5c65', n1='#3a4a53', n2='#5c6f77', n3='#73868c', anneaux=('#6c7763', '#949446', '#bdb83f'), soleil='#e5dd55', loin='#43555e', entre='#35454e', moyen='#293840', mine='#0e1316', pan='#20292d', vitre='#e5dd55', blanc='#e8ebdf',
            sol=['#d9dccb', '#b9c2be', '#98a6a8', '#778990', '#596c75'], sol2=['#c6cbbd', '#a5b0af', '#849499', '#667a82', '#4a5d66'], route=['#f0e9a4', '#dfe0b8', '#d3d8cb', '#bcc7c6', '#a0afb1'], herbe=('#141b1f', '#4d6069', '#e8ebdf'),
            noir='#0c1012', filet='#e5dd55', ombre='#2a3840', op=.8),
 neige=dict(ciel='#c3ced0', n1='#b2c0c4', n2='#d3dbda', n3='#e4e6e0', anneaux=('#d6cfc8', '#e2b7a4', '#e88f74'), soleil='#dc452b', loin='#a9babf', entre='#8fa4ad', moyen='#6d848f', mine='#15181e', pan='#2a3038', vitre='#e8603f', blanc='#f6f3ea',
            sol=['#f6f3ea', '#eceae2', '#e0e2dd', '#d0d6d5', '#bcc6c9'], sol2=['#e6e5de', '#dadedb', '#ccd4d4', '#bac5c9', '#a5b3b9'], route=['#fbd9c8', '#f3e6da', '#f6f1e6', '#f3f0e8', '#ebebe5'], herbe=('#39444e', '#7d929b', '#f6f3ea'),
            noir='#12151b', filet='#ef8a6e', ombre='#5b7280', op=.78),
 nuit=dict(ciel='#40586a', n1='#354b5b', n2='#4d6779', n3='#5f7b8c', anneaux=('#56707f', '#7b95a1', '#b6c7cb'), soleil='#f6f3ea', loin='#34495a', entre='#2c3f4e', moyen='#243542', mine='#10141a', pan='#1d262f', vitre='#e8603f', blanc='#dbe5e6',
            sol=['#dbe5e6', '#bccbd1', '#9bafb9', '#7b929e', '#5d7583'], sol2=['#c6d4d8', '#a6b8c0', '#879ca8', '#69818e', '#4e6573'], route=['#f0f3ee', '#dbe5e6', '#c4d2d6', '#a9bbc3', '#8ba1ac'], herbe=('#1d2933', '#4d6676', '#dbe5e6'),
            noir='#0e1218', filet='#dbe5e6', ombre='#2f4452', op=.8),
 soir=dict(ciel='#8a9fab', n1='#788f9d', n2='#9db0b8', n3='#b6c4c7', anneaux=('#ab9fa0', '#c98f7e', '#de7657'), soleil='#e24f30', loin='#6d8593', entre='#5b7381', moyen='#48606e', mine='#12161c', pan='#232c35', vitre='#f08a5f', blanc='#e6e8e2',
            sol=['#ecdcd0', '#d3d8d6', '#b9c5c8', '#9fb0b7', '#8499a3'], sol2=['#dccdc4', '#c2cbcc', '#a8b7bc', '#8fa2ab', '#748b97'], route=['#f3c4ab', '#ead2c4', '#dcdcd6', '#c9d1d1', '#b3c0c4'], herbe=('#25313b', '#60798a', '#e6e8e2'),
            noir='#0f1319', filet='#f0a184', ombre='#3f5664', op=.8),
 printemps=dict(ciel='#cfe1da', n1='#bdd5cd', n2='#dfebe2', n3='#f3f5e8', anneaux=('#e3e2c4', '#f4d3a2', '#f4a873'), soleil='#e8562f', loin='#a5c4b8', entre='#86ab9b', moyen='#62897a', mine='#171d1c', pan='#2b3634', vitre='#f4a873', blanc='#f6f3ea',
            sol=['#dfe8a6', '#bdd574', '#96bd50', '#719e3d', '#527f31'], sol2=['#cddd8f', '#a9c863', '#82ad43', '#5f8c34', '#436c2a'], route=['#fbe6c8', '#f6ecd6', '#f3eedd', '#ece8d6', '#dfdcc6'], herbe=('#2f5a24', '#6f9e3a', '#eef2bd'),
            neige=0, noir='#12161a', filet='#f4c79a', ombre='#3b6230', op=.7))
PU = ['#f3b49b', '#e88f74', '#dc6a4d', '#a99a9c', '#8599a3', '#667d89', '#4d616d', '#38464f', '#262f38', '#181d24']   # la houille, de la flamme au noir
T = {}
def ton(nom='neige', **k): T.clear(); T.update(TONS[nom]); T.update(k)
ton()


# ------------------------------------------------------------ ciel
def nuage(x, y, l, e, c): return p(poly(lissage([(x-l, y, 1), (x-l*.5, y-e*.7), (x+l*.05, y-e), (x+l*.55, y-e*.55), (x+l, y+3, 1), (x+l*.4, y+e*.4), (x-l*.3, y+e*.3)], 8)), c)
def disque(x=SX, y=SY, r=SR, c=None, an=None): return ''.join(el(x, y, r*k, r*k, a) for k, a in zip((1.566, 1.358, 1.18), an or T['anneaux']))+el(x, y, r, r, c or T['soleil'])
def ciel(x=SX, y=SY, r=SR, bas=HZ, nuages=True, graine=3):
    s = fond(T['ciel']); R_ = random.Random(graine)
    s += p(poly(lissage([(-20, -20, 1), (1100, -20, 1), (1100, 150, 1), (820, 196), (520, 150), (240, 205), (-20, 160, 1)], 8)), T['n1'])
    s += p(poly(lissage([(-20, bas-200, 1), (220, bas-240), (520, bas-194), (840, bas-245), (1100, bas-204, 1), (1100, bas+5, 1), (-20, bas+5, 1)], 8)), T['n2'])
    if r: s += disque(x, y, r)
    if nuages:
        for a, b, l, e, c in [(130, 96, 260, 24, T['n2']), (900, 236, 300, 26, T['n2']), (120, 372, 230, 20, T['n3']), (985, 420, 200, 16, T['n3'])]: s += nuage(a, b, l, e, c)
        for _ in range(30): a, b, l = R_.uniform(-60, 1000), R_.uniform(30, bas-70), R_.uniform(50, 170); s += '' if r and math.hypot(a+l/2-x, b-y) < r*1.66 else tr(f'M{a:.0f} {b:.0f}h{l:.0f}', T['n3'], 3, .8)
    return s
def flocons(n=90, graine=1, y1=1360, c=None):
    r = random.Random(graine); return ''.join(el(f'{r.uniform(0, 1080):.0f}', f'{r.uniform(0, y1):.0f}', f'{(q := r.choice((3, 4, 5, 7))):.0f}', f'{q:.0f}', c or T['blanc'], op=.95) for _ in range(n))
def corbeaux(L): return oiseaux(0, L, col=T['noir'])


# ------------------------------------------------------------ le pays noir, au loin
def chevalet(x, b, h, c, e=5):
    """Un petit beffroi de mine, au loin."""
    r = h*.2; s = tr(f'M{x-h*.24:.0f} {b}L{x-h*.06:.0f} {b-h*.72:.0f}H{x+h*.06:.0f}L{x+h*.24:.0f} {b}M{x-h*.18:.0f} {b-h*.25:.0f}L{x+h*.12:.0f} {b-h*.5:.0f}M{x+h*.18:.0f} {b-h*.25:.0f}L{x-h*.12:.0f} {b-h*.5:.0f}M{x} {b-h*.8:.0f}L{x+h*.6:.0f} {b}', c, e)
    return s+el(x, round(b-h*.8), round(r), round(r), 'none', c, e)+tr(f'M{x-r:.0f} {b-h*.8:.0f}h{2*r:.0f}M{x} {b-h*.8-r:.0f}v{2*r:.0f}', c, e*.6)
def cheminee(x, b, h, l, c, fumee=None, sens=1):
    s = p(f'M{x-l} {b}L{x-l*.68:.1f} {b-h}H{x+l*.68:.1f}L{x+l} {b}ZM{x-l*.95:.1f} {b-h}h{l*1.9:.1f}v-7h-{l*1.9:.1f}Z', c)
    if fumee: q = l*.6; X = lambda u: x+sens*u; s += p(poly(lissage([(X(-q), b-h-8, 1), (X(q*.4), b-h-24), (X(34), b-h-40), (X(84), b-h-46), (X(168), b-h-64, 1), (X(96), b-h-30), (X(40), b-h-20), (X(q), b-h-8, 1)], 7)), fumee)
    return s
def maison(x, b, l, h, c, neige=True, vit=True, r=None):
    """Une maison de coron : pignon, cheminée, toit de neige."""
    s = p(f'M{x} {b}v{-h}l{l/2} {-l*.42:.1f}l{l/2} {l*.42:.1f}v{h}Z', c)+p(f'M{x+l*.66:.1f} {b-h-l*.1:.1f}v{-l*.42:.1f}h{l*.16:.1f}v{l*.5:.1f}Z', c)
    if neige and T.get('neige', 1): s += p(f'M{x-l*.05:.1f} {b-h+l*.03:.1f}l{l*.55:.1f} {-l*.47:.1f}l{l*.55:.1f} {l*.47:.1f}v{l*.09:.1f}l{-l*.55:.1f} {-l*.45:.1f}l{-l*.55:.1f} {l*.45:.1f}Z', T['blanc'])+p(f'M{x+l*.64:.1f} {b-h-l*.52:.1f}h{l*.2:.1f}v{l*.07:.1f}h{-l*.2:.1f}Z', T['blanc'])
    if vit: s += p(f'M{x+l*.2:.1f} {b-h*.42:.1f}h{l*.2:.1f}v{-h*.36:.1f}h{-l*.2:.1f}Z', T['vitre'] if (r or random).random() < .6 else T['pan'])+p(f'M{x+l*.6:.1f} {b}h{l*.2:.1f}v{-h*.6:.1f}h{-l*.2:.1f}Z', T['pan'], op=.6)
    return s
def peuplier(x, b, h, c, r):
    s = tr(f'M{x} {b}V{b-h:.0f}', c, max(2, h*.03))
    for i in range(int(h/7)): y = b-h*.18-i*6.2; l = h*.12*(1-(i*7/h)**2)+3; sg = 1 if i % 2 else -1; s += tr(f'M{x} {y:.0f}q{sg*l*.5:.1f} {-l*.4:.1f} {sg*l*.7:.1f} {-l*1.5:.1f}', c, max(1.4, h*.014))
    return s
def poteaux(L, c):
    """Poteaux du télégraphe et leurs fils. L : (x, pied, hauteur)."""
    s = ''
    for x, b, h in L: s += tr(f'M{x} {b}v{-h}M{x-h*.16:.1f} {b-h*.93:.1f}h{h*.32:.1f}M{x-h*.12:.1f} {b-h*.80:.1f}h{h*.24:.1f}', c, max(2.4, h*.035))
    for (x, b, h), (u, d, k) in zip(L, L[1:]):
        for q, f in ((.95, .16), (.95, -.16), (.82, .12)): s += tr(f'M{x+h*f:.1f} {b-h*q:.1f}Q{(x+u)/2:.1f} {(b-h*q+d-k*q)/2+abs(u-x)*.10:.1f} {u+k*f:.1f} {d-k*q:.1f}', c, 1.8)
    return s
def wagonnets(x, y, n, e, c, sens=1):
    s = ''
    for i in range(n): X = x+sens*i*52*e; s += p(f'M{X:.1f} {y-30*e:.1f}h{44*e:.1f}l{-6*e:.1f} {22*e:.1f}h{-32*e:.1f}Z', c)+p(poly(lissage([(X+3*e, y-29*e, 1), (X+12*e, y-39*e), (X+24*e, y-36*e), (X+34*e, y-40*e), (X+41*e, y-29*e, 1)], 5)), c)+el(round(X+12*e, 1), round(y-5*e, 1), 5*e, 5*e, c)+el(round(X+32*e, 1), round(y-5*e, 1), 5*e, 5*e, c)
    return s


def pays(b=HZ, fumees=True):
    """Trois rangs de lointains, du plus pâle au plus sombre."""
    r = random.Random(4); L, E, M = T['loin'], T['entre'], T['moyen']; fu = T['n1'] if fumees else None; s = ''
    for q in ([(-20, b-70, 1), (70, b-116), (142, b-176), (170, b-178), (300, b-70), (420, b+4, 1), (-20, b+4, 1)], [(660, b+4, 1), (800, b-78), (884, b-150), (916, b-151), (1010, b-84), (1100, b-60, 1), (1100, b+4, 1)], [(230, b+4, 1), (330, b-88), (372, b-92), (470, b+4, 1)]): s += p(poly(lissage(q, 6)), L)
    for q in () if not T.get('neige', 1) else ([(142, b-176, 1), (170, b-178, 1), (214, b-142), (186, b-128), (168, b-146), (150, b-134), (120, b-150)], [(884, b-150, 1), (916, b-151, 1), (962, b-114), (934, b-104), (908, b-122), (886, b-108), (850, b-124)]): s += p(poly(lissage(q, 5)), T['blanc'], op=.8)
    s += chevalet(66, b-60, 118, L)+chevalet(1024, b-50, 128, L)
    for x, h, l in ((206, 206, 10), (246, 168, 9), (962, 196, 9), (1062, 232, 11)): s += cheminee(x, b, h, l, L, fu)
    s += p(f'M300 {b}v-92h26v92ZM298 {b-90}l15 -58l15 58Z', E)+tr(f'M313 {b-146}v-16M307 {b-156}h12', E, 3)                                          # le clocher
    s += p('M'+' '.join(f'{118+i*24} {b-52}l0 -22l24 22' for i in range(6)).replace(' ', ' ', 1)+f'V{b}H118Z', E)                                              # l'usine à dents de scie
    s += p(f'M846 {b}v-66h74v66Z', E)+el(883, b-66, 37, 12, E)+''.join(tr(f'M{x} {b-84}V{b}', E, 4) for x in (840, 883, 926))+tr(f'M840 {b-84}H926', E, 4)      # le gazomètre
    s += p(f'M948 {b}v-40h132v40Z', E)+''.join(p(f'M{958+i*20} {b-6}v-14q6 -8 12 0v14Z', T['vitre'], op=.85) for i in range(6))                                 # les fours à coke
    for i in range(9): s += peuplier(8+i*13+r.uniform(-2, 2), b+2, r.uniform(66, 92), E, r)
    for x0, n in ((-26, 9), (812, 9)):
        for i in range(n): s += maison(x0+i*33, b+6, 30, 21, M, r=r)
    s += tr(f'M-10 {b+2}H318M770 {b+2}H1100', M, 3)+''.join(tr(f'M{x} {b+8}v-13', M, 2.4) for x in [*range(-4, 316, 11), *range(812, 1090, 11)])                   # les palissades
    return s


def mine(b=HZ, ouverte=True, fumee=True):
    """La mine à contre-jour, la grande roue au milieu du disque : beffroi, bâtiments, passerelle, toits de neige."""
    n, a, w = T['mine'], T['pan'], T['blanc'] if T.get('neige', 1) else T['pan']; s = ''
    s += tr(f'M{SX} {SY}L812 {b-70}M{SX+34} {SY+12}L842 {b-70}', n, 5)
    # la passerelle de bois, à gauche, et ses wagonnets
    s += p(f'M150 {b-60}H330v9H150Z', n)+''.join(tr(f'M{x} {b-52}V{b+4}M{x} {b-50}L{x+30} {b+2}M{x+30} {b-50}L{x} {b+2}', n, 4) for x in range(158, 320, 32))+wagonnets(166, b-60, 3, .8, n)
    for x0, x1, x2, x3 in ((414, 430, 500, 512), (650, 666, 568, 580)): s += p(f'M{x0} {b}L{x2} 540H{x3}L{x1} {b}Z', n)
    s += tr('M437 706H643M462 646H618M484 592H596M437 706L618 646M643 706L462 646M462 646L596 592M618 646L484 592', n, 8)
    s += p('M470 524H610V546H470Z', n)+p('M486 546L520 470H532L508 546ZM594 546L560 470H548L572 546Z', n)+p('M466 518H614V525H466Z', w)
    s += tr(f'M424 {b}L494 548M418 {b-20}l10 3M430 {b-48}l10 3M438 {b-76}l10 3M447 {b-104}l10 3M456 {b-132}l10 3', n, 3)
    s += el(SX, SY, 92, 92, 'none', n, 15)+el(SX, SY, 74, 74, 'none', n, 3)+el(SX, SY, 15, 15, n)
    for i in range(10): q = i*math.tau/10+.16; s += tr(f'M{SX+12*math.cos(q):.1f} {SY+12*math.sin(q):.1f}L{SX+86*math.cos(q):.1f} {SY+86*math.sin(q):.1f}', n, 5)
    s += p(f'M318 {b+6}V668L352 640H452V{b+6}Z', n)+p(f'M628 {b+6}V640H756L800 674V{b+6}Z', n)+p('M344 646L402 604L460 646Z', a)+p('M620 646L692 598L764 646Z', a)
    s += p('M340 648L402 602L464 648L452 648L402 612L352 648ZM616 648L692 596L768 648L754 648L692 606L630 648Z', w)
    s += p(f'M780 {b+6}V690H876V{b+6}Z', n)+p('M776 692L828 660L880 692Z', a)+p('M772 694L828 658L884 694L872 694L828 667L784 694Z', w)
    s += p('M716 616L722 424H752L758 616Z', n)+p('M716 432H758V416H716Z', n)+tr('M720 470H754M719 520H755M718 570H756', a, 3)+cheminee(606, b-120, 58, 7, n)
    if fumee: s += p(poly(lissage([(722, 412, 1), (742, 372), (800, 344), (880, 338), (960, 310), (1100, 300, 1), (1100, 352, 1), (985, 360), (890, 386), (800, 388), (752, 412, 1)], 8)), T['n1'])
    for y in range(660, b, 13):                                   # l'appareil de briques, à peine
        for x0, x1 in ((322, 448), (632, 796)): s += tr(f'M{x0} {y}H{x1}', a, 1.6, .55)
    for x, y in ((344, 676), (376, 676), (408, 676), (344, 712), (408, 712), (662, 676), (694, 676), (726, 676), (662, 712), (694, 712), (758, 712), (812, 722), (842, 722)): s += p(f'M{x} {y}v-13q7 -8 14 0v13Z', T['vitre'])+tr(f'M{x+7} {y}v-16M{x} {y-8}h14', n, 2)
    s += p(f'M494 {b+6}V706Q540 662 586 706V{b+6}Z', T['noir'])+tr(f'M494 706Q540 662 586 706', a, 5)
    if ouverte: s += p(f'M516 {b+6}V728Q540 704 564 728V{b+6}Z' if ouverte is True else f'M500 {b+6}V710Q540 672 580 710V{b+6}Z', T['anneaux'][2])
    s += tr(f'M604 {b}v-50q0 -12 12 -12', n, 4)+p(f'M611 {b-62}h11l3 11h-17Z', T['vitre'])
    return s


# ------------------------------------------------------------ le sol
def u_(u, y): return 540+u*(y-F0)
def sol(route=True, herbes=330, larg=.30):
    """La plaine sous la neige : les sillons filent vers l'horizon, la route au milieu."""
    s = p(f'M-10 {HZ}H1100V1400H-10Z', T['sol'][2]); Y = [HZ, 800, 868, 972, 1130, 1400]
    for b in range(5):
        for i in range(-60, 61):
            if abs(i*.15*(Y[b]-F0)) < 640 or abs(i*.15*(Y[b+1]-F0)) < 640: s += p(poly([(u_(i*.15, Y[b]), Y[b]), (u_((i+1)*.15, Y[b]), Y[b]), (u_((i+1)*.15, Y[b+1]+1), Y[b+1]+1), (u_(i*.15, Y[b+1]+1), Y[b+1]+1)]), T['sol' if i % 2 else 'sol2'][b])
    if route:
        for b in range(5):
            s += p(poly([(u_(-larg, Y[b]), Y[b]), (u_(larg, Y[b]), Y[b]), (u_(larg, Y[b+1]+1), Y[b+1]+1), (u_(-larg, Y[b+1]+1), Y[b+1]+1)]), T['route'][b])
            for a in (-.17, .17): s += p(poly([(u_(a-.022, Y[b]), Y[b]), (u_(a+.022, Y[b]), Y[b]), (u_(a+.022, Y[b+1]+1), Y[b+1]+1), (u_(a-.022, Y[b+1]+1), Y[b+1]+1)]), T['sol'][min(4, b+1)])
    r = random.Random(12)
    for _ in range(herbes):
        y = HZ+10+(r.random()**1.5)*620; k = (y-HZ)/630; sg = r.choice((-1, 1)); bord = r.random() < .5 and route
        x = 540+sg*(larg*(y-F0)+r.uniform(-3, 22*k+5)) if bord else 540+sg*r.uniform((larg+.06)*(y-F0) if route else 0, 620); l = 8+34*k; c = T['herbe'][0 if r.random() < .4 else 1] if bord or r.random() < .6 else T['herbe'][2]
        s += tr(f'M{x:.0f} {y+3:.0f}q{l*.15:.0f} {-l*.6:.0f} {l*.7:.0f} {-l*.75:.0f}', c, 1.8+2.6*k)
    return s
def bande(y): return sum(y >= q for q in (800, 868, 972, 1130))
def congere(x, y, l, h, graine=0, c=None):
    """Un bourrelet de neige (ou d'herbe) au pied de quelqu'un : on ne voit rien sous les genoux."""
    r = random.Random(graine); b = bande(y); P_ = [(x-l, y+h*.28, 1), (x-l*.72, y-h*.30), (x-l*.36, y-h*r.uniform(.72, .95)), (x, y-h), (x+l*.4, y-h*r.uniform(.62, .9)), (x+l*.74, y-h*.24), (x+l, y+h*.28, 1)]
    s = p(poly(lissage(P_, 7)), c or T['sol2'][b])+p(poly(lissage([(q[0]+l*.05, q[1]+h*.16, *q[2:]) for q in P_], 7)), T['sol'][b])
    for _ in range(int(4+l/16)): X = x+r.uniform(-.75, .75)*l; q = h*r.uniform(.3, .7); s += tr(f'M{X:.0f} {y+h*.2:.0f}q{q*.12:.0f} {-q*.7:.0f} {q*.55:.0f} {-q:.0f}', T['herbe'][r.choice((0, 1, 1))], 1.6+h*.03)
    return s
def ombre(x, y, t, fig, long=1.7):
    """L'ombre portée : la même silhouette couchée vers nous, dans l'axe du soleil."""
    d = math.hypot(x-540, y-F0); ux, uy = (x-540)/d, (y-F0)/d; L = t/138*long
    return f'<g transform="matrix({t/138*1.05:.4f} 0 {-ux*L:.4f} {-uy*L:.4f} {x:.1f} {y:.1f})" opacity="{T["op"]}">{fig}</g>'
def lui(y=1010, t=196, x=540, cycle=.12, neige=True, **k):
    """Étienne, de dos, sur la route ; la neige lui monte aux genoux."""
    f = etienne(x, y, t, cycle=cycle, m=1, noir=T['noir'], filet=T['filet'], larg=3.4, **k); o = etienne(0, 0, 138, cycle=cycle, m=1, noir=T['ombre'], filet=None, **k)
    if not neige: return ombre(x, y, t, o, 1.6)+f
    Y = y-t*.25                                                    # il enfonce jusqu'aux genoux : l'ombre part de là
    return clip(f'M-20 {Y-2:.1f}H1100V1400H-20Z', ombre(x, Y-t*.30, t, o, 1.6))+clip(f'M-20 -20H1100V{Y:.1f}H-20Z', f)+el(x, Y, t*.155, t*.024, T['sol2'][min(4, bande(y)+1)])+clip(f'M-20 -20H1100V{Y:.1f}H-20Z', f)
def foule(z0=292, z1=860, graine=37, vide=lambda z: 46+.17*z, outils=.4, raison=1.16, dens=.30, noir=None, filet=None):
    """Rang après rang, dans la neige jusqu'aux genoux ; les derniers sont coupés par le bas de l'image."""
    r = random.Random(graine); z = z0; k = 0; s = ''; n = noir or T['noir']
    while z < z1:
        t = .78*z; pas = t*dens; q = min(1, (z-z0)/300); nv = teinte(T['pan'], n, q); x = 540-pas*24+(k % 2)*pas*.5; L = []; v = vide(z)
        while x < 1180+t*.2:
            u = x+r.uniform(-.09, .09)*t
            if -90 < u < 1170 and abs(u-540) > v+t*.1: L.append((u, r.uniform(-.05, .05)*t, r.choice((.80, .88, .93, .97, 1, 1.03, 1.06) if z < 470 else (.92, .96, 1, 1.03, 1.06))))
            x += pas
        r.shuffle(L)
        for u, dy, h in L: s += g(f'translate({u:.1f} {HZ+z+dy:.1f}) rotate({r.uniform(-3, 3):.1f})', dos(r, t*h, nv, filet or T['filet'], 2+2.2*q, r.choice(['pic', 'barre', 'pelle']) if z < 520 and r.random() < outils else None))
        if HZ+z-.3*t < 1370:                                     # la neige du rang, qui cache le bas des jambes
            y = HZ+z; b = bande(y); w = random.Random(k)
            for sg in ((-1, 1) if v > 4 else (0,)):
                A_ = 540+sg*(v-t*.16) if sg else -60; B_ = 540+sg*720 if sg else 1140; X = [A_+(B_-A_)*i/11 for i in range(12)]
                P_ = ([(A_-sg*t*.10, y+t*.06, 1), (A_-sg*t*.04, y-t*.12)] if sg else [(A_, y+t*.1, 1)])+[(q_, y-t*(.35+w.uniform(-.04, .04))) for q_ in X]+[(B_, y+t*.6, 1), (A_, y+t*.6, 1)]
                s += p(poly(lissage(P_, 6)), T['sol'][b])
        z = 830 if z*raison >= z1 and z < 780 else z*raison; k += 1; z1 = max(z1, 840)
    return s


# ------------------------------------------------------------ la houille
def houille(d, graine, choix, pas=62, tons=None, x0=-60, y0=-60, x1=1140, y1=1420):
    """Une masse de charbon taillée à facettes. choix(x, y, r) donne le rang du ton dans PU."""
    tons = tons or PU; r = random.Random(graine); a = np.array([(x+r.uniform(-.42, .42)*pas+.5*pas*(j % 2), y+r.uniform(-.40, .40)*pas*.88) for j, y in enumerate(np.arange(y0, y1, pas*.88)) for x in np.arange(x0, x1, pas)]); o = ''
    for t in Delaunay(a).simplices: q = a[t]; m = q.mean(0); c = tons[int(max(0, min(len(tons)-1, choix(m[0], m[1], r))))]; o += p(poly(q), c, c, 1)
    return clip(d, o) if d else o


# ------------------------------------------------------------ de profil, tourné vers la droite, coupé au-dessus des genoux
def os_(a, b, ra, rb, c):
    L = max(.01, math.hypot(b[0]-a[0], b[1]-a[1])); n = (-(b[1]-a[1])/L, (b[0]-a[0])/L)
    return p(poly([(a[0]+n[0]*ra, a[1]+n[1]*ra), (b[0]+n[0]*rb, b[1]+n[1]*rb), (b[0]-n[0]*rb, b[1]-n[1]*rb), (a[0]-n[0]*ra, a[1]-n[1]*ra)]), c)+el(round(a[0], 1), round(a[1], 1), ra, ra, c)+el(round(b[0], 1), round(b[1], 1), rb, rb, c)
def bras(E, C_, M_, c): return os_(E, C_, 4.9, 4.0, c)+os_(C_, M_, 4.0, 2.9, c)+el(round(M_[0], 1), round(M_[1], 1), 3.4, 3.2, c)
def tete(genre, c, x=0, y=0, a=0):
    """Tête de profil, cou en (0, 0)."""
    s = p(poly(lissage([(-4.6, 2, 1), (-5.4, -5), (-7.8, -10), (-8, -18), (-4, -24), (3, -24.4), (7, -20), (7.6, -15.4), (10, -11, 1), (7.8, -9.6), (7.8, -6.4), (5.4, -3.2), (3.6, -3), (4, 2, 1)], 5)), c)
    if genre == 'casquette': s += p(poly(lissage([(-9.2, -15.4, 1), (-10, -21), (-5.4, -26.4), (3, -27), (8, -22.4), (8.4, -18.6, 1), (13.4, -16.6, 1), (13, -14.8, 1), (6, -16.4, 1)], 5)), c)
    if genre == 'bonnet': s += p(poly(lissage([(-6, 0, 1), (-9.6, -5), (-11.4, -14), (-8, -24), (0, -28), (6, -26), (8.4, -20.4), (6.4, -17.4, 1), (1, -14), (-2, -5), (-3, 0, 1)], 5)), c)
    if genre == 'cuir': s += p(poly(lissage([(-12.4, -14, 1), (-9.4, -17), (-8.6, -24), (0, -28.4), (7.6, -24.6), (8.6, -18), (13, -15.4, 1), (12, -14, 1), (0, -16)], 5)), c)
    if genre == 'kepi': s += p('M-8.4 -17L-7 -30L6.4 -28L8.4 -18L13.4 -15.4L12.6 -13.8L6 -16Z', c)
    if genre == 'cheveux': s += p(poly(lissage([(-7.6, -5), (-10, -14), (-8, -24), (0, -28.4), (6, -26), (8, -19), (3, -20), (-3, -14)], 5)), c)
    if genre in ('feutre', 'barbe'):                               # le camarade : cheveux courts, barbe en pointe, chapeau mou
        s += p(poly(lissage([(7.6, -10, 1), (8.6, -4), (6.4, 1.5, 1), (2, -1), (-1, -5), (2, -9)], 5)), c)+p(poly(lissage([(-7, -4), (-9.2, -13), (-7.6, -23), (0, -26.6), (6, -24), (7, -19), (0, -18), (-3, -12)], 5)), c)
        if genre == 'feutre': s += p(poly(lissage([(-15, -15.5, 1), (-9, -19), (-8.4, -26), (-3, -31), (1, -29), (5, -30.4), (8, -25), (8.6, -19), (15.4, -16.4, 1), (14, -14.6, 1), (0, -17), (-13, -13.6, 1)], 5)), c)
    if genre == 'fichu': s += p(poly(lissage([(-14, 6, 1), (-11, -8), (-10, -20), (-2, -27), (6, -24), (7.4, -18), (2, -13), (2, -2), (8, 6, 1)], 5)), c)
    return g(f'translate({x} {y}) rotate({a})', s)
def profil(genre='casquette', c=None, B=None, penche=0, robe=False, bas=-24, pas=0):
    """Debout, de profil. B : deux bras (coude, main), le lointain puis le proche."""
    c = c or T['noir']; B = B or [((-3, -84), (3, -66)), ((-5, -84), (0, -65))]
    corps = [(-4, -115), (-10.5, -109), (-12, -96), (-10, -78), (-11.5, -52)]+([(-19, bas, 1), (18, bas, 1)] if robe else [(-13, -44), (-17+pas, bas, 1), (-5+pas, bas, 1), (0, -40, 1), (5-pas*.3, bas, 1), (16-pas*.3, bas, 1), (13, -44)])+[(12, -52), (11, -76), (12.6, -93), (9.5, -108), (4, -115)]
    s = bras((1, -104), *B[0], c)+p(poly(lissage(corps, 6)), c)+tete(genre, c, 0, -113, -penche*.5)+bras((-1, -104), *B[1], c)
    return g(f'rotate({penche} 0 -50)', s)
def accroupi(genre='casquette', c=None, B=None, a=0):
    """Accroupi dans la taille, de profil ; les gravats cachent le bas."""
    c = c or T['noir']; B = B or [((12, -54), (26, -46)), ((9, -53), (24, -44))]
    s = bras((3, -70), *B[0], c)+p(poly(lissage([(0, -83), (-8, -80), (-14, -66), (-16, -44), (-15, -22), (-10, -8, 1), (36, -8, 1), (38, -30), (30, -40), (12, -38), (12, -56), (11, -72), (6, -82)], 6)), c)
    return s+tete(genre, c, 3, -82, a)+bras((1, -70), *B[1], c)
def pose(svg, x, y, t, sens=1, filet=None, l=3, dy=1.6, noir=None):
    """Place une figure (138 de haut) avec son filet de lumière."""
    e = t/138; n = noir or T['noir']; f = g(f'translate({x} {y}) scale({sens*e:.4f} {e:.4f})', svg)
    return (g(f'translate({l} {-dy})', f.replace(n, filet)) if filet else '')+f
