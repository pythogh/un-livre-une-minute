"""Livre 05, plans 3 à 9 : l'horloge, la terrasse, la place, le chat. Temps absolu de la voix."""
import sys
from commun import *
from affiche import _f
from corps import pli
from scene import chute, soulier as _soulier
membre = bras
def soulier(x, y, sens=1, a=0, k=1): return _soulier(x, y, sens, a, k, NO)
import pilotes as L0

# ------------------------------------------------------------ 3 : l'horloge du clocher
HORL = (540, 470)                                                     # centre du cadran ; la terrasse est 1500 plus bas
def polaire(r, a): return r*S(a), -r*C(a)


def aiguille(a, l, w, c=NO):
    return g(f'rotate({a:.2f})', p(f'M{-w} {.16*l:.1f}L{-w*.62:.1f} {-.62*l:.1f}L{-w*1.5:.1f} {-.66*l:.1f}L0 {-l}L{w*1.5:.1f} {-.66*l:.1f}L{w*.62:.1f} {-.62*l:.1f}L{w} {.16*l:.1f}Z', c))


def cadran(t):
    """Rayon 1000 → mis à l'échelle. La corne de la vitrine devient la grande aiguille, qui remonte le temps."""
    e = rampe(5.95, 6.45, t); R = 1000; s = el(0, 0, R, R, CR)
    s += p('M0 -1000A1000 1000 0 0 1 700 714Z', OM, op=.55*e)
    if e > 0:
        q = mix(1.35, 1, sort(5.95, 6.5, t))
        for i in range(60):
            a = i*PI/30; r0, r1 = (.80, .93) if i % 5 == 0 else (.885, .93); x0, y0 = polaire(R*r0*q, a); x1, y1 = polaire(R*r1*q, a); s += tr(f'M{x0:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}', NO, (44 if i % 15 == 0 else 30) if i % 5 == 0 else 9)
        for i, m in ((0, 'XII'), (3, 'III'), (6, 'VI'), (9, 'IX')):
            x, y = polaire(R*.655*q, i*PI/6); s += f'<text x="{x:.0f}" y="{y+58:.0f}" text-anchor="middle" font-family="Liberation Serif, Georgia, serif" font-weight="bold" font-size="170" fill="{NO}">{m}</text>'
    v = 1-rampe(6.35, 7.78, t); tic = 1.5*S(30*t)*math.exp(-5*(t-7.78)) if t > 7.78 else 0
    if e > .02: s += g(f'rotate({-96*v+tic:.2f}) scale({min(1, e*1.3):.3f})', aiguille(0, 560, 40, RO))
    n = rampe(5.95, 6.35, t)
    s += g(f'rotate({-1080*v+tic:.2f})', g(f'scale({1000/288:.5f})', L0.corne_vivante(_f(5.66, 6.3, t), n)))
    return s+el(0, 0, 58*e, 58*e, NO)+el(0, 0, 22*e, 22*e, RO)


def cloche(t, a):
    return g(f'rotate({a:.1f} 0 -70)', p('M-10 -78H10V-60H-10Z', NO)+p('M-58 40C-44 20 -46 -60 0 -62C46 -60 44 20 58 40Q0 54 -58 40Z', OM)+p('M12 -60C46 -54 44 20 58 40Q36 48 16 48C34 10 32 -40 12 -60Z', JF)+el(-a*.5, 52, 11, 11, NO))


def clocher(t):
    """La tour, du beffroi au pavé ; même axe que le cadran."""
    s = p('M150 -260L540 -900L930 -260Z', NO)+p('M540 -900L930 -260H700Z', RN)
    s += p('M190 -260H890V1900H190Z', RN)+p('M190 -260H470L250 1900H190Z', '#55200f')
    r = random.Random(6)
    for y in range(-240, 1900, 46):
        for x in range(200, 790, 92):
            if r.random() < .22: s += p(carre(x+(y//46 % 2)*40, y, 74, 30), '#5b2415' if x < 420 else '#4a180f')
    s += p('M340 70V-60C340 -230 740 -230 740 -60V70Z', NO)+g('translate(540 -20) scale(1.25)', cloche(t, 24*S(5.2*(t-7.6))*rampe(7.7, 8.0, t)))
    for y in (76, 900, 1180, 1330): s += p(carre(160, y, 760, 26), OM)+p(carre(160, y+26, 760, 14), NO)
    s += p('M486 1000h108v130h-108Z', NO)+tr('M540 1000v130M486 1064h108', RF, 7)
    return s


def toits(t, y):
    """La petite ville derrière la tour."""
    r = random.Random(9); s = ''; x = -120
    while x < 1200:
        w = r.choice((90, 120, 150)); h = r.choice((120, 170, 230, 280)); c = r.choice((RM, RF)); s += p(f'M{x} {y+900}V{y-h}l{w/2} -58l{w/2} 58V{y+900}Z', c)
        s += ''.join(p(carre(x+18+i*(w-36)/2, y-h+34+j*62, 18, 28), RN) for i in range(2) for j in range(5)); x += w-6
    return s


def ciel3(t):
    s = p('M-600 -1400H1700V1700H-600Z', RO)
    for x, y, w, c in ((130, -80, 300, '#cf5a3e'), (980, 160, 280, '#cf5a3e'), (60, 520, 240, '#cf5a3e'), (1010, 640, 300, '#cf5a3e')):
        X = x+15*(t-6); s += p(f'M{X-w} {y}Q{X-w*.7:.0f} {y-50} {X-w*.3:.0f} {y-34}Q{X:.0f} {y-92} {X+w*.35:.0f} {y-40}Q{X+w*.7:.0f} {y-52} {X+w} {y}Z', c)
    return s


def vol(t):
    """Un vol de pigeons : il entre par le bord gauche, hors champ, passe devant la tour et ressort à droite. Rien n'apparaît dans l'image."""
    s = ''
    for i, (dx, dy, k) in enumerate(((0, 0, 1.55), (-130, -84, 1.25), (-170, 56, 1.4), (-300, -30, 1.15), (-330, 96, 1.3), (-450, 10, 1.1))):
        u = t-6.95; x = -110+dx+700*u; y = 800+dy-150*u+16*S(2.1*t+i); f = S(13*t+i*1.7); h, r = 40*f, 6*S(13*t+i*1.7-1.1)
        if not -110 < x < 1190: continue
        s += g(f'translate({x:.1f} {y-4*f:.1f}) rotate(-9) scale({k})', p(f'M4 -5C-6 {-16-h*.5:.1f} -26 {-14-h*.9+r:.1f} -50 {-6-h+r:.1f}C-34 {2-h*.6:.1f} -26 {4-h*.2:.1f} -14 5Z', '#3a281f')+p('M-40 -3L-58 -9L-55 6L-34 5C-14 12 14 10 27 0L36 -2L28 -7C22 -15 12 -12 6 -8C-8 -10 -26 -8 -40 -3Z', NO)+p(f'M12 -5C8 {-18-h*.5:.1f} -4 {-20-h*.9+r:.1f} -22 {-12-h*1.15+r:.1f}C-14 {0-h*.6:.1f} -14 {4-h*.2:.1f} -8 6Z', NO))
    return s


def dessin_3(t):
    """La vitrine, puis l'horloge, puis la caméra descend la tour jusqu'à la terrasse."""
    x0, y0 = 540, 612; R0 = 288*1.09
    k = rampe(5.62, 6.02, t); q = douce(6.02, 6.75, t); R = zoom(zoom(R0, 1120, k), 318, q); cy = mix(y0, HORL[1], q); bas = douce(7.88, 9.15, t)
    if t < 6.02:
        z = R/R0; return g(f'translate({x0} {y0}) scale({z:.4f}) translate({-x0} {-y0})', L0.dessin_facade(t, True))+g(f'translate({x0} {y0}) scale({R/1000:.4f})', cadran(t))+g(f'translate({x0} {y0}) scale({z:.4f}) translate({-x0} {-y0})', L0.dessin_facade(t, seule=True))
    f = R/318; s = ciel3(t)+toits(t, 1120)+clocher(t)+el(*HORL, 352, 352, NO)+el(*HORL, 338, 338, RO)+g(f'translate({HORL[0]} {HORL[1]}) scale(.318)', cadran(t))+vol(t)
    s += g('translate(0 1900)', terrasse(t)) if t > 7.6 else ''
    return g(f'translate(0 {-1900*bas:.1f}) translate({HORL[0]} {cy:.1f}) scale({f:.4f}) translate({-HORL[0]} {-HORL[1]})', s)


# ------------------------------------------------------------ 4 et 5 : la terrasse au pied de la tour
COUPS = (12.92, 13.24, 13.72, 14.10)                                   # la canne bat la mesure
TY = 862                                                               # le dessus de la table
VERRES = [(84, 6, .80, 9.20), (180, -22, .72, 9.44), (258, 34, .90, 9.68), (346, -14, .76, 9.92), (424, 42, .92, 10.16), (500, -20, .72, 10.40), (572, 16, .84, 10.72)]      # x, décalage en profondeur, taille, instant où il se vide
BOUT = (446, -44, .92)                                                 # la bouteille : place, profondeur, taille
PLEIN = (686, 44, .96)                                                 # le verre de trop


def bouteille():
    return p('M-34 0V-196C-34 -236 -14 -240 -14 -276V-330H14V-276C14 -240 34 -236 34 -196V0Z', '#2f3a14')+p('M8 0V-206C8 -240 2 -250 4 -330H14V-276C14 -240 34 -236 34 -196V0Z', '#1d2410')+p('M-34 -150H34V-52H-34Z', CR)+p('M12 -150H34V-52H12Z', OM)+p('M-24 -128H24M-24 -110H10', 'none', RO, 7)+p('M-17 -334H17V-318H-17Z', RO)


def ombre_verre(x, y, k, n=0, op=1):
    """L'ombre d'un verre, couchée sur la nappe vers la gauche ; le vin y laisse une lueur."""
    s = p(f'M{x+34*k:.1f} {y+4:.1f}C{x+20*k:.1f} {y+15*k:.1f} {x-24*k:.1f} {y+15*k:.1f} {x-34*k:.1f} {y+6:.1f}L{x-122*k:.1f} {y+17*k:.1f}C{x-142*k:.1f} {y+12*k:.1f} {x-140*k:.1f} {y-5*k:.1f} {x-120*k:.1f} {y-7*k:.1f}L{x-30*k:.1f} {y-9*k:.1f}Z', '#b8a277', op=.62*op)
    return s+(el(x-66*k, y+4*k, 34*k*min(1, n), 6*k*min(1, n), '#d9674a', op=.75*op) if n > .06 else '')


def pose(x, dy, k, **q):
    """Un verre posé sur la table : son ombre, puis lui ; dy avance ou recule sur le plateau."""
    return ombre_verre(x, TY+dy, k, q.get('niv', 0))+verre3d(x, TY+dy-62*k, k=k, **q)


def verres(t):
    """Il boit : les verres se vident l'un après l'autre, en désordre sur la table ; le dernier se remplit à ras bord."""
    s = ''; X, dY, K = PLEIN; v = rampe(10.72, 11.2, t)
    L = [(dy, pose(x, dy, k, a=3*S(PI*rampe(d, d+.34, t))+0, niv=.9*(1-rampe(d, d+.34, t)))) for x, dy, k, d in VERRES]
    q = pose(X, dY, K, niv=.05+.95*v); yb = TY+dY-124*K
    if 10.72 < t < 11.22: q += p(f'M{X-4} {TY-352}C{X+4} {TY-310} {X-4} {TY-250} {X-4} {yb+100*K*(1-v)+14:.0f}h8C{X+4} {TY-250} {X+13} {TY-310} {X+6} {TY-356}Z', RF)
    # la bouteille se soulève, penche, verse, puis revient à sa place
    m = rampe(10.12, 10.66, t)*(1-rampe(11.55, 12.15, t)); inc = 118*rampe(10.40, 10.72, t)*(1-rampe(11.40, 11.85, t)); bx, bd, bk = BOUT; L.append((bd, ombre_verre(bx, TY+bd, .95, 0, 1-m)+g(f'translate({mix(bx, X-150, m):.1f} {mix(TY+bd-150*bk, TY-424, m)-40*S(PI*m):.1f}) rotate({inc:.1f}) scale({mix(bk, 1, m):.3f})', g('translate(0 150)', bouteille()))))
    return ''.join(q_ for _, q_ in sorted(L+[(dY, q)], key=lambda e: e[0]))


def berenger_table(t, tas):
    """Bérenger derrière la table, de profil vers la gauche : la tête descend à chaque verre. Ni bras ni mains."""
    iv = sum(rampe(d, d+.4, t) for *_, d in VERRES)/len(VERRES); f = .55*iv+.45*rampe(11.2, 11.9, t); r = 1.6*S(1.9*t)
    b = p('M-82 -20C-104 60 -104 150 -96 260H96C98 150 92 40 68 -20Z', NO)+L0.accessoire('epi', 0)+buste(0, HOMME, NO, None, r)+echarpe(t)
    return g(f'translate({915-10*f:.0f} {TY+34+42*f+70*tas:.1f}) scale(-2.35 2.35) rotate({6+15*f+7*tas+1.5*S(1.3*t):.2f} -20 0)', b)


def jean(t, arme):
    """Jean, impeccable : ombre de 1000 de haut, tournée vers la droite, d'un seul tenant. arme : la canne levée, 0 à 1."""
    m = (mix(168, 236, arme), mix(-540, -704, arme)); c = pli((56, -716), m, 128, 132, 1); an = math.radians(mix(84, -34, arme))
    s = souple([lissage([(-104, -742), (-120, -640), (-104, -470), (-160, -300, 1), (-30, -410), (92, -424), (110, -620), (88, -742), (0, -770)], 6), ([(-36, -420), (-28, -220), (-30, -10)], (52, 40, 30)), ([(44, -420), (56, -220), (66, -10)], (50, 40, 30)), ([(56, -716), c, m], (40, 31, 20)), ([(-70, -716), (-108, -600), (-60, -500)], (38, 32, 26)), ([(6, -760), (8, -800)], (44, 38))], NO, 26)
    s += p('M-60 -26H0Q46 -14 50 0H-60ZM34 -26H92Q140 -14 144 0H34Z', NO)
    te = p(lisse([(-46, -790), (-56, -850), (-48, -900), (40, -906), (58, -880), (62, -866), (86, -846), (66, -838), (74, -826), (92, -822), (68, -814), (66, -800), (40, -780), (-10, -770)], 5), NO)+p('M-92 -892Q0 -918 104 -896Q110 -884 100 -880Q0 -896 -88 -876Q-98 -882 -92 -892Z', NO)+p('M-56 -896L-66 -1034Q0 -1056 74 -1038L62 -896Z', NO)
    return s+g(f'rotate({3*S(2.4*t)+4*arme:.2f} 6 -780)', te)+tr(f'M{m[0]-50*C(an):.0f} {m[1]-50*S(an):.0f}L{m[0]+330*C(an):.0f} {m[1]+330*S(an):.0f}', NO, 15)


def mur_cafe():
    s = p('M-600 -420H1700V1500H-600Z', RO)+p('M-600 -420H1700V40L-600 700Z', RM)
    r = random.Random(14)
    for y in range(-400, 1400, 42):
        for x in range(-560, 1660, 96):
            if r.random() < .10: s += p(carre(x+(y//42 % 2)*44, y, 76, 24), RM if y > 700-(x+600)*.287 else '#80200f')
    return s+p(carre(-600, -470, 2300, 30), OM)+p(carre(-600, -440, 2300, 26), NO)


def store(t, y=60):
    s = p(carre(-600, y-70, 2300, 78), NO)
    s += f'<text x="560" y="{y-12}" text-anchor="middle" font-family="Liberation Serif, Georgia, serif" font-weight="bold" font-size="60" letter-spacing="26" fill="{CR}">CAFÉ DE LA PLACE</text>'
    for i in range(-5, 15):
        x = i*112; b = 5*S(1.6*t+i*.8); c, o = (CR, OM) if i % 2 else (RF, RN)
        s += p(f'M{x} {y+8}H{x+112}L{x+112} {y+130+b:.1f}Q{x+56} {y+166+b:.1f} {x} {y+130+b:.1f}Z', c)+p(f'M{x} {y+100+b:.1f}H{x+112}V{y+130+b:.1f}Q{x+56} {y+166+b:.1f} {x} {y+130+b:.1f}Z', o)
    return s


def pave(y0, c=RN, j='#5a2113'):
    s = p(f'M-900 {y0}H2000V{y0+900}H-900Z', c)
    for i in range(1, 12): y = y0+8*i**1.85; s += tr(f'M-900 {y:.0f}H2000', j, 4+.4*i)
    for i in range(1, 12):
        ya, yb = y0+8*(i-1)**1.85 if i > 1 else y0, y0+8*i**1.85; pas = 60+34*i
        for q in range(-14, 26): x = 540+(q+.5*(i % 2))*pas; s += tr(f'M{x:.0f} {ya:.0f}L{x+(x-540)*.05:.0f} {yb:.0f}', j, 4+.4*i) if -900 < x < 2000 else ''
    return s


TX, TRX, TRY, TH = 490, 520, 116, 262                                # la table : axe, rayons du plateau, chute de la nappe
def nappe(x, y, rx, ry, h, clair=0, ombre=1):
    """Un guéridon rond sous une nappe : le plateau quadrillé en perspective, le tissu qui tombe en plis, l'ombre dessous.
    clair : le quadrillage s'efface ; h : longueur de la chute."""
    s = ''; A = lambda a, q=1, dy=0: (x+rx*q*C(a), y+ry*q*S(a)+dy); N = 13; k = rx/TRX
    if h > 4:
        fr = lambda a: C(N*2*(a-PI/2))*min(1, 2.6*S(a)); ourlet = lambda a: h*(1+.055*fr(a))+ry*.10*S(a); bas = [(x+(rx+26*k+9*k*fr(a))*C(a), y+ry*1.10*S(a)+ourlet(a)) for a in np.linspace(0, PI, 160)]
        if ombre: s += el(x, y+h+ry*1.02, rx*1.06, ry*.92, '#1a0d08')+p(f'M{x-34} {y+h*.6:.0f}h68V{y+h+ry*1.3:.0f}h-68Z', NO)
        haut = [A(a) for a in np.linspace(PI, 0, 60)]; d = poly(bas+haut); s += p(d, '#e9dcbe'); pl = ''
        for i in range(N+1):                                          # chaque pli : une face claire, un creux ; il naît au bord et s'ouvre en bas
            a0 = PI*(i-.5)/N; cr, li = a0+PI/N*.50, a0+PI/N*.16; f = lambda a, q: (mix(A(a)[0], x+(rx+30*k)*C(a), q), mix(A(a)[1], y+ry*1.10*S(a)+h*1.08, q)); l = .5+.5*C(a0-PI*.30)
            pl += p(poly([f(cr, 0), f(cr+.050, .45), f(cr+.088, 1), f(cr-.050, 1), f(cr-.018, .45)]), teinte('#b59f74', '#cdb98f', l))
            pl += p(poly([f(li, .03), f(li+.034, .5), f(li+.055, 1), f(li-.040, 1), f(li-.026, .5)]), teinte('#efe3c8', '#fbf4e4', l))
        pl += p(poly([A(a) for a in np.linspace(0, PI, 50)]+[A(a, 1, 26*k) for a in np.linspace(PI, 0, 50)]), '#b59f74', op=.55)      # l'ombre du bord du plateau
        q = [(X, Y-25*k) for X, Y in bas]; pl += fil(q, RO, 6*k)+fil([(X, Y-13*k) for X, Y in q], RO, 2.5*k)
        s += clip(d, pl)
    s += el(f'{x:.1f}', f'{y:.1f}', f'{rx:.1f}', f'{ry:.1f}', CR); g_ = ''
    if clair < 1:                                                     # le quadrillage, projeté : les carreaux se resserrent vers le fond
        co = teinte('#e6d6b2', CR, clair); c2 = teinte('#d8c59c', CR, clair); n = 9; P = lambda u, v: (x+rx*u*(1+.13*v), y+ry*(v+.13*(v*v-1)))
        for i in range(-n, n):
            for j in range(-n, n):
                if (i % 2) or (j % 2): g_ += p(poly([P(i/n, j/n), P((i+1)/n, j/n), P((i+1)/n, (j+1)/n), P(i/n, (j+1)/n)]), c2 if (i % 2) and (j % 2) else co)
        g_ += p(poly([A(a, 1.02) for a in np.linspace(PI*.62, PI*1.52, 40)]+[A(a, .72) for a in np.linspace(PI*1.52, PI*.62, 40)]), '#fffaf0', op=.0)
        s += clip(poly([A(a) for a in np.linspace(0, 2*PI, 90)]), g_)
    e = 1-34*k/rx; s += ''.join(el(f'{x:.1f}', f'{y:.1f}', f'{rx*v:.1f}', f'{ry*v:.1f}', 'none', RO, w*(.6+.4*k)) for v, w in ((e, 6), (e-.022, 2.5)))
    return s+fil([A(a, .997) for a in np.linspace(.04*PI, .96*PI, 50)], '#fffaf0', 5*k)


def table(y=None): return nappe(TX, (y or TY)+30, TRX, TRY, TH)


def chaise():
    """La chaise de Bérenger, cannée, derrière la nappe."""
    return tr('M1010 1290V1010M1064 1290V1010', NO, 17)+tr('M968 1016H1076', NO, 20)


COIN, PART, GL0, GL1 = -90, 1500, 14.02, 16.1                         # l'angle du café ; le chemin qu'il fait pour sortir à droite ; quand
HO, SOL6, SOL5 = 600, 730, 1066                                       # horizon, pied des maisons de la place, pied du mur du café
def glisse(t): return PART*mix(_f(GL0, GL1, t), douce(GL0, GL1, t), .72) if GL0 < t < GL1 else PART*(t >= GL1)


def sol_place(w, c=RN, j='#5a2113'):
    """Les pavés, du pied des maisons jusqu'à nous : un seul sol pour la terrasse et la place. w : chemin fait par le mur ; chaque rang avance selon sa profondeur."""
    s = p(f'M-900 {SOL6}H2000V{SOL6+1000}H-900Z', c); q_ = lambda y: (w-PART)*(y-HO)/(SOL5-HO)
    for i in range(1, 13):
        ya, yb = SOL6+(8*(i-1)**1.85 if i > 1 else 0), SOL6+8*i**1.85; pas = 60+34*i; s += tr(f'M-900 {yb:.0f}H2000', j, 4+.4*i); a = .5*(i % 2)
        for q in range(int((-150-540-q_(ya))/pas)-1, int((1250-540-q_(ya))/pas)+2): x = 540+(q+a)*pas; s += tr(f'M{x+q_(ya):.0f} {ya:.0f}L{x+(x-540)*.05+q_(yb):.0f} {yb:.0f}', j, 4+.4*i)
    return s


def cafe(t, w):
    """Le mur du café, son store et l'ombre de Jean : un bloc, avec un angle. w : de combien il a glissé vers la droite."""
    om = rampe(11.55, 12.5, t); arme = .18; s = mur_cafe()
    for c in COUPS: arme = mix(arme, 1, rampe(c-.2, c-.03, t))*(1-.72*sort(c-.02, c+.09, t))
    if om > 0: s += g(f'translate({mix(-420, 235, om):.0f} 1080) scale(.94)', jean(t, arme).replace(NO, RN))
    s += p(carre(-660, 1040, 2400, 26), RN)
    for i, y in enumerate(range(-460, 1040, 75)): L = (74, 46)[i % 2]; s += p(carre(COIN, y, L, 71), OM)+p(carre(COIN+L-12, y, 12, 71), '#b8a277')+p(carre(COIN, y+63, L, 8), '#b8a277')      # la chaîne d'angle, en pierre
    s = g(f'translate({w:.1f} 0)', clip(carre(COIN, -470, 2300, SOL5+470), s)+clip(carre(COIN-26, -200, 2300, 900), store(t))); xe = COIN+w
    if xe > 545:                                                      # passé le milieu, on voit la tranche du bâtiment : le mur en retour
        r = .66; xb = 540+(xe-540)*r; f = lambda u, y: (mix(xe, xb, u), 600+(y-600)*mix(1, r, u)); q = lambda u0, u1, y0, y1: poly([f(u0, y0), f(u1, y0), f(u1, y1), f(u0, y1)]); m = p(q(0, 1, -470, SOL5), RN)
        for y in (-240, 60, 360): m += p(q(.24, .74, y, y+190), NO)+p(q(.20, .78, y+190, y+206), OM)+p(q(.47, .51, y, y+190), RF)
        m += p(q(.3, .7, 700, 1040), NO)+p(q(0, 1, 1040, SOL5), NO)+p(q(0, .12, -470, SOL5), '#b8a277'); s = m+s
    return s


def attable(t, dy, leve=0):
    """Bérenger et sa chaise : ils ne bougent pas quand le décor change. leve : il relève la tête."""
    tas = sum(.26*rampe(c, c+.14, t) for c in COUPS)*(1-.85*leve); return g(f'translate(0 {dy:.1f})', berenger_table(t, tas)+chaise())


def terrasse(t): return cafe(t, 0)+clip(carre(-900, SOL5, 2900, 900), sol_place(0))+attable(t, 0)+table()+verres(t)


def dessin_45(t):
    if t < 9.15: return dessin_3(t)
    b = rampe(11.7, 12.9, t); z = 1+.018*(t-9.15); return fond(NO)+g(f'translate(540 620) scale({z:.4f}) translate({-mix(540, 520, b):.2f} -620)', terrasse(t))


# ------------------------------------------------------------ 6 et 7 : le rhinocéros traverse la place
def maison(x, w, h, c, o, y=868):
    s = p(f'M{x} {y}V{y-h}H{x+w}V{y}Z', c)+p(f'M{x+w*.7:.0f} {y}V{y-h}H{x+w}V{y}Z', o)+p(f'M{x-14} {y-h}L{x+26} {y-h-84}H{x+w-26}L{x+w+14} {y-h}Z', NO)
    n = max(2, int(w//84)); e = w/n
    for i in range(n):
        for j in range(int((h-150)//120)): X, Y = x+e*(i+.5)-20, y-h+36+j*120; s += p(carre(X, Y, 40, 66), RN)+p(carre(X-6, Y+66, 52, 7), OM)
    return s+p(carre(x+w*.5-26, y-104, 52, 104), NO)


def fond_place(t):
    s = p('M-300 -200H1500V1000H-300Z', '#a52b1a')+el(840, 330, 112, 112, CR)
    for x, y, w in ((250, 170, 210), (620, 330, 170)): X = x+10*(t-15); s += p(f'M{X-w} {y}Q{X-w*.5:.0f} {y-54} {X-w*.1:.0f} {y-34}Q{X+w*.3:.0f} {y-70} {X+w} {y}Z', '#c65238')
    s += maison(-90, 250, 470, RM, RF)+maison(150, 190, 610, RO, RM)+maison(700, 230, 540, RO, RM)+maison(925, 260, 430, RM, RF)
    s += p('M350 868V330L455 60L560 330V868Z', RF)+p('M470 868V98L560 330V868Z', RN)+el(455, 410, 56, 56, CR)+tr('M455 410V368M455 410V376', NO, 8)+p('M425 868V760Q455 716 485 760V868Z', NO)
    s += maison(560, 160, 380, RM, RF)
    return s





def poussiere(t, x, y, n, k=1, c=POUS, g0=3):
    s = ''; r = random.Random(g0)
    for i in range(n):
        v = r.uniform(.5, 1); u = (t*1.35*v+r.random()) % 1; X = x+r.uniform(-90, 90)*k-150*u*k; Y = y-70*u*k*v; R = (9+30*u*v)*k*(1-u**3)
        if R > 1: s += el(f'{X:.1f}', f'{Y:.1f}', f'{R:.1f}', f'{R*.55:.1f}', c)
    return s


CHOC = 16.80
DISQUE = 1010
def plateau(f, ty):
    """La table bascule vers nous : son plateau rond se redresse, le quadrillage s'éclaircit, et il remplit l'image. f : de 0 à 1."""
    e = f**1.4; return nappe(mix(TX, 540, e), mix(ty+30, 640, e), mix(TRX, DISQUE, e), mix(TRY, DISQUE, e), TH*max(0, 1-f/.6), rampe(.45, .95, f), f <= 0)


def dessin_67(t):
    """Aucune coupe avec le 5 : la table, les verres et Bérenger restent en place ; le mur du café glisse et découvre la place.
    Un seul plan : la table de Bérenger devant, la place derrière. À chaque pas les verres sautent ; au dernier, tout s'envole."""
    PAS = (15.45, 15.85, 16.25, 16.55, CHOC); x = mix(-1050, 560, _f(14.95, 17.1, t)); pas = 1610/2.15*(t-14.95)/(47*1.62); z = 1.62; u = t-CHOC
    ch = sum(amorti(t-c, 7+4*(i == 4)*3, 9, 40) for i, c in enumerate(PAS)); av = rampe(CHOC, 17.4, t); so = 730
    w = glisse(t); e = w/PART; loin = (w-PART)*(SOL6-HO)/(SOL5-HO); s = g(f'translate({loin:.1f} {so-868})', fond_place(t))+sol_place(w); x += (w-PART)*(so+52-HO)/(SOL5-HO)
    s += p(f'M{x-900} {so+30}H{x+1000}V{so+74}H{x-900}Z', '#2b0e09')+g(f'translate({x:.1f} {so+52}) scale({z})', rhino_c(t, pas, tete_a=6))+poussiere(t, x-560, so+52, 16, 1.7)
    if w < PART: s += cafe(t, w)
    ty = TY+40*e; leve = rampe(15.5, 16.0, t); s += attable(t, 40*e+max(0, -ch)*0-9*sum(S(PI*_f(c, c+.2, t)) for c in PAS), leve)
    bond = lambda i: sum(max(0, 60+14*S(i*2.3))*max(0, S(PI*_f(c+.02*(i % 3), c+.26+.02*(i % 3), t)))*(.5+.14*j) for j, c in enumerate(PAS[:-1]))
    fl = rampe(CHOC+.04, 17.34, t); s += table(ty) if fl <= 0 else plateau(fl, ty)
    for i, (X, dy, kk) in sorted(enumerate([v[:3] for v in VERRES]+[PLEIN, BOUT]), key=lambda e: e[1][1]):
        r = random.Random(30+i); n = 1 if i == 7 else 0; Y0 = ty+dy-62*kk
        if i == 8:                                                      # la bouteille saute comme les verres, puis s'envole avec eux
            if u <= 0: h = bond(i)*.45; s += ombre_verre(X, ty+dy, .95, 0, 1-h/160)+g(f'translate({X} {ty+dy-h:.1f}) rotate({4*S(9*t)*min(1, h/15):.1f}) scale({kk})', bouteille())
            else: pr = 1+(u/.24)**3; X1, Y1 = 540+(X-330*u-540)*pr, 560+(ty+dy-150-1500*u+1500*u*u-560)*pr; s += g(f'translate({X1:.0f} {Y1:.0f}) rotate({-420*u:.0f}) scale({kk*pr**.6:.3f})', g('translate(0 150)', bouteille()))
            continue
        if u <= 0:
            h = bond(i)*.8; s += ombre_verre(X-h*.5, ty+dy, kk*(1-h/260), n, 1-h/160)+verre3d(X, Y0-h, (7*S(7*t+i*2))*min(1, h/20), .24, kk, n)
        else:                                                           # il tourne sur lui-même dans les trois dimensions
            vx = (X-540)*1.7+r.uniform(-160, 160); vy = -r.uniform(900, 1700); w = r.uniform(200, 420)*r.choice((-1, 1)); f = r.uniform(4, 7); X1, Y1 = X+vx*u, Y0-bond(i)*.8+vy*u+1500*u*u; pr = 1+(u/.24)**3; X1, Y1 = 540+(X1-540)*pr, 560+(Y1-560)*pr; a = w*u; az = max(-.92, min(.92, .24+(S(f*u+.24)-S(.24))*.95)); A = math.radians(a)
            if n > .5: s += ''.join(el(f'{X1+S(A)*60+(40+26*j)*S(j*2.1+i)*u*4:.0f}', f'{Y1-C(A)*60-(300+70*j)*u+900*u*u:.0f}', f'{17-1.7*j:.1f}', f'{21-2*j:.1f}', RO) for j in range(7))
            s += verre3d(X1, Y1, a, az, kk*(1+.9*u*r.uniform(.4, 2))*pr**.6, max(0, n-2.6*u), JF)
    z6 = zoom(1+.018*(t-9.15), 1+.02*(t-14.88), e); return fond(RN)+g(f'translate(540 {620+ch:.1f}) scale({z6:.4f}) translate({-mix(520, 540, e):.2f} -620)', s)


# ------------------------------------------------------------ 8 et 9 : le chat
def chat_dos(t, leve=0):
    """Assis de dos, 230 de haut ; collier clair."""
    q = 22*S(3*t); s = tr(f'M44 -14C104 0 {134+q*.4:.0f} -36 {112+q:.0f} -86', NO, 18)+p(lisse([(-60, 0, 1), (-66, -48), (-44, -112), (-30, -140), (30, -140), (44, -112), (66, -48), (60, 0, 1)]), NO)+p('M-34 -146Q0 -128 34 -146L38 -130Q0 -110 -38 -130Z', CR)
    o = 5*S(9*t)*leve; return s+g(f'rotate({3*S(2*t):.1f} 0 -140) translate(0 {-8*leve:.1f})', p(f'M-50 -172L{-56-o:.0f} -232L-24 -204Q0 -212 24 -204L{56+o:.0f} -232L50 -172C48 -140 24 -128 0 -128C-24 -128 -48 -140 -50 -172Z', NO))


def grelot(x, y, a, k=1): return g(f'translate({x:.1f} {y:.1f}) rotate({a:.1f}) scale({k})', el(0, 0, 14, 14, JA)+p('M2 -14A14 14 0 0 1 2 14C10 6 10 -6 2 -14Z', JO)+tr('M-13 3H13', NO, 3)+el(0, 8, 3.4, 3.4, NO))


def jambe_face(sg, lv, c, ox=0):
    x = lambda v: sg*v+ox; return p(lisse([(x(64), -330), (x(214), -330), (x(200), -120-lv), (x(208), -34-lv), (x(216), -lv, 1), (x(86), -lv, 1), (x(94), -34-lv), (x(92), -120-lv)]), c)+''.join(p(f'M{x(v)-15:.0f} {-lv:.0f}q15 -34 30 0Z', NO) for v in (112, 150, 188))


def rhino_face(t, ph, pas=0, lv=0):
    """La bête de face, au galop : 600 de haut, origine au sol. Rend (le corps, la patte qui se pose) ; pas : le galop devient ce pas-là, lv sa hauteur."""
    import lot3 as L3
    q = 1-pas; b = 16*abs(S(ph))*q-24*pas; s = p(lisse([(-250, -330), (-190, -540), (0, -620), (190, -540), (250, -330), (190, -200), (0, -150), (-190, -200)]), JO)+p(lisse([(-250, -330), (-190, -540), (0, -620), (60, -600), (96, -420), (60, -170), (0, -150), (-190, -200)]), JA)+p('M-226 -420C-180 -300 -120 -230 -40 -190C-120 -190 -200 -260 -226 -420ZM226 -420C180 -300 120 -230 40 -190C120 -190 200 -260 226 -420Z', NO)+jambe_face(1, 90*max(0, -S(ph))*q, JO)
    return g(f'translate(0 {-b:.1f})', s)+g(f'translate({10*S(ph)*q+34*pas:.1f} {-300-b*1.5-20*pas:.1f}) rotate({4*S(ph)*q+5*pas:.1f}) scale(1.32)', L3.face()), jambe_face(-1, mix(90*max(0, S(ph)), lv, pas), JA, -58*pas)


V8 = (540, 400)
def rue_midi(t, v=1):
    """La place vue du sol, en profondeur : façades fuyantes, pavés, lumière de midi."""
    x0, y0 = V8; w_ = 1-v; R = zoom(DISQUE, 150, v); s = p(carre(-900, -1300, 2900, 2900), '#cf4a2c')+el(f'{mix(540, 610, v):.1f}', f'{mix(640, 300, v):.1f}', f'{R:.1f}', f'{R:.1f}', CR)
    for x, y, w in ((250, 130, 230), (880, 190, 200)): X = x+20*(t-17)+(-900 if x < 540 else 900)*w_; s += p(f'M{X-w:.0f} {y}Q{X-w*.5:.0f} {y-46} {X-w*.1:.0f} {y-28}Q{X+w*.3:.0f} {y-60} {X+w} {y}Z', '#e0704f')
    P = lambda x, y, z: (x0+x/z, y0+y/z)                              # x, y en unités du premier plan
    s += g(f'translate(0 {1000*w_:.1f})', p(f'M430 {y0+4}V250L470 190L510 250V{y0+4}Z', RF)+el(470, 290, 17, 17, CR)); sol = s
    for sg, L_ in ((-1, [(5.2, 7.5, 1500), (3.6, 5.2, 1150), (2.4, 3.6, 1380), (1.5, 2.4, 1000), (.7, 1.5, 1300)]), (1, [(5, 7, 1100), (3.4, 5, 1450), (2.2, 3.4, 1050), (1.4, 2.2, 1350), (.7, 1.4, 1500)])):
        s = ''
        for i, (z0, z1, h) in enumerate(L_):
            c = ((RM, RF), (RF, RN))[sg > 0][i % 2]; X = sg*900; q = lambda *a: poly([P(*b) for b in a]); s += p(q((X, 480, z0), (X, 480, z1), (X, -h, z1), (X, -h, z0)), c)+p(q((X, -h, z0), (X, -h, z1), (X-60*sg, -h-150, z1), (X-60*sg, -h-150, z0)), NO)
            for u in (.2, .6):
                a, b = 1/mix(1/z0, 1/z1, u), 1/mix(1/z0, 1/z1, u+.24)
                for j in range(int((h+100)//330)): y = -h+110+j*330; s += p(q((X, y, a), (X, y, b), (X, y+190, b), (X, y+190, a)), RN)+p(q((X, y+190, a), (X, y+190, b), (X, y+214, b), (X, y+214, a)), OM)
        sol += g(f'translate({sg*760*w_:.1f} 0)', s)
    s = p(f'M-900 {y0+62}H2000V1500H-900Z', '#d9593a'); r = random.Random(3)
    Z = [7.7*.905**i for i in range(44)]
    for i in range(43):
        ya, yb = y0+480/Z[i], y0+480/Z[i+1]
        if ya > 1400: break
        for q in range(-12, 12):
            if r.random() < .30: a = 230*(q+.5*(i % 2)); s += p(poly([(x0+a/Z[i], ya), (x0+(a+230)/Z[i], ya), (x0+(a+230)/Z[i+1], yb), (x0+a/Z[i+1], yb)]), r.choice(('#e2704f', '#cc4a2d', '#e88463')))
        s += tr(f'M-900 {ya:.1f}H2000', '#b63a22', 2+3*(ya-y0)/700)
    return sol+g(f'translate(0 {1000*w_:.1f})', s+p('M2000 650L700 462L2000 462ZM2000 1400V640L760 470H700L560 1400Z', '#b5381f', op=.55))


IM, RECUL = 18.62, 18.80                                              # la patte se pose ; puis la caméra recule : la scène était une affiche (lot 2)
def dessin_89(t, nu=False):
    """Le plateau de la table, devenu disque, est le soleil d'une rue vide. Le deuxième en sort, vient droit sur nous, d'un seul mouvement ;
    sa patte se pose là où était le chat. nu : la scène sans caméra, pour l'affiche du 10."""
    v = 1-(1-_f(17.36, 17.86, t))**3; mt = 1000*(1-v); X, Y = 440, 836; st = _f(18.16, IM, t); K = .15*math.exp(2.2*(min(t, IM)-17.36)); q = K**1.6; yr = 400+540*q/(q+.45); ph = 15*(t-17)
    xr = mix(600+230*K, X+20+208*K, rampe(0, 1, st)); lv = 150*S(PI*min(1, st)**.75); u = t-IM; ch = (3+6*min(1, K))*S(46*t)*(u < 0)*v+amorti(u, 30, 6, 44)
    corps, pied = rhino_face(t, ph, rampe(0, .35, st), lv); T = f'translate({xr:.1f} {yr+mt:.1f}) scale({K:.4f})'; s = rue_midi(min(t, 19.2), v)
    s += el(xr, yr+mt, 270*K, 26*K, '#8f2a17')+''.join(el(f'{xr+(-330+94*i)*K+10*S(9*t+i):.0f}', f'{yr+mt-(20+26*(i % 3))*K:.0f}', f'{(58+14*(i % 2))*K*(1-_f(0, .4, u)):.0f}', f'{(40+12*(i % 3))*K*(1-_f(0, .4, u)):.0f}', '#eb9a7c', op=.8) for i in range(8))+g(T, corps)
    if u < 0: s += el(X+20, Y+mt+10, 96+190*st**2, 16+22*st**2, '#8f2a17')+g(f'translate({X} {Y+mt:.1f}) scale(1.24)', chat_dos(t, rampe(17.75, 17.95, t)))
    else: s += el(X+24, yr+4, 200, 30, '#8f2a17')
    s += g(T, pied)
    if 0 < u < .7:                                                     # la poussière sort de dessous
        for i in range(14): r = random.Random(80+i); sg = -1 if i % 2 else 1; k = (1-u/.7)**.8; s += el(f'{X+24+sg*(170+r.uniform(0, 460)*(u/.7)**.5):.0f}', f'{yr-4-r.uniform(0, 130)*u**.6:.0f}', f'{r.uniform(34, 74)*k:.0f}', f'{r.uniform(24, 50)*k:.0f}', '#eb9a7c', op=.9)
    if nu: return g(f'translate(0 {ch:.1f})', s)
    return fond(NO)+g(f'translate(0 {ch:.1f}) translate(540 640) scale({Z9(t):.4f}) translate(-540 -640)', s)


def Z9(t): return 1.04+.013*rampe(17.4, 18.7, t)


def dessin(t):
    if t < 5.6: return L0.dessin_facade(t)
    if t < 9.15: return dessin_3(t)
    if t < GL0: return dessin_45(t)
    if t < 17.36: return dessin_67(t)
    if t < RECUL: return dessin_89(t)
    import lot2; return lot2.dessin(t)


if __name__ == '__main__':
    T = [float(a) for a in sys.argv[1:]]; rendre(dessin, 'out/rhino-ep', 5.6, 19.35, instants=T or None)
