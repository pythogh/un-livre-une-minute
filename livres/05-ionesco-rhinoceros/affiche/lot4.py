"""Livre 05, plans 25 à 32 : le troupeau, Botard, Daisy, la chambre, le miroir, le cri, la dernière fenêtre."""
import sys
from commun import *
from affiche import _f
from corps import pli
from scene import jambes
import pilotes as L0, lot1 as L1, lot2 as L2, lot3 as L3

# ------------------------------------------------------------ 25 : les rues sont un fleuve jaune
RUES = [(250, .30, 118, 6), (430, .42, 165, 6), (690, .62, 235, 5), (1060, .95, 0, 4)]     # sol, taille, hauteur des maisons devant
def toits25(l, y, h, k):
    """Rangée de maisons devant une rue ; seuls les toits et le dernier étage dépassent."""
    r = random.Random(60+l); s = ''; x = -260
    while x < 1340:
        w = r.choice((200, 250, 300))*k*1.25; hh = h*r.uniform(.72, 1.08); c, o = r.choice(((RO, RM), (RM, RF), (RF, RN))); s += p(carre(x, y-hh, w, 700), c)+p(carre(x+w*.7, y-hh, w*.3, 700), o)+p(f'M{x-10*k:.0f} {y-hh:.0f}L{x+30*k:.0f} {y-hh-86*k:.0f}H{x+w-30*k:.0f}L{x+w+10*k:.0f} {y-hh:.0f}Z', NO)
        s += p(carre(x+w*.2, y-hh-128*k, 30*k, 60*k), RN)
        for i in range(3): s += p(carre(x+w*(.14+.26*i), y-hh+34*k, 34*k, 54*k), RN if r.random() < .75 or l != 9 else JA)
        x += w-1; r.choice((0, 0, 10))
    return s


HEROS = 1                                                             # la bête de la première rue dont la corne a crevé la porte : c'est Jean
K24, C24 = 3.35, (548, 505)                                           # à travers la porte : grossissement, et place du milieu de la corne dans l'image
LANCE0, LANCE1 = 50.32, 51.50
def bete25(l, q, t):
    """Place d'une bête : (x, y, échelle, phase du pas). Tout le monde avance vers la droite."""
    y, k, h, n = RUES[l]; v = (150, 215, 330, 470)[l]; e = 1010*k; x = (q*e+v*(t-50)*1.25+(DEC25 if l == 3 else 0)) % (e*n)-e*.75; return x, y+7*k*S(q*2.3)*3, k, v*(t-50)*1.25/(47*k)+q*1.7


DEC25 = 760-((HEROS*959.5+470*1.40*1.25) % (4*959.5)-719.6+.95*486)      # à 51,4 s, sa corne est à x = 760
def corne25(t):
    """Le milieu de la corne de Jean, en points de la rue."""
    x, y, k, pas = bete25(3, HEROS, t); a = math.radians(9); u, v = 1.5*76, 1.5*-140; X, Y = 372+u*C(a)-v*S(a), -190+u*S(a)+v*C(a); b = math.radians(4+2*S(pas)); X, Y = X-240, Y+330
    return x+k*(240+X*C(b)-Y*S(b)), y+k*(-330+X*S(b)+Y*C(b)-7*abs(S(pas)))


def cam25(t):
    """Tout contre la corne, puis un seul recul : la bête est une parmi les autres. Rend (zoom, point visé, sa place dans l'image)."""
    z1 = 1.16-.06*_f(50.5, 53.2, t); e = _f(LANCE0, LANCE1, t); e = 1-(1-e)**2.6 if e > 0 else 0; e = mix(e, douce(LANCE0, LANCE1, t), .55); z0 = K24*(1+.07*max(0, min(t, 50.9)-COUP24)); z = zoom(z0, z1, e); w = (1/z-1/z0)/(1/z1-1/z0); X, Y = corne25(t)
    return z, mix(X, 540, w), mix(Y, 560, w), mix(C24[0], 540, w), mix(C24[1], 560, w)


COUP24 = 49.94
def rue_25(t):
    z, cx, cy, ox, oy = cam25(t); return g(f'translate({ox:.2f} {oy:.2f}) scale({z:.4f}) translate({-cx:.2f} {-cy:.2f})', dessin_25(t))


def dessin_24(t):
    """La corne qui crève la porte est déjà celle de la bête qui court au 25. La porte vole en éclats autour d'elle ; la corne ne bouge pas."""
    z, cx, cy, ox, oy = cam25(t); u = t-COUP24; k = mix(.25, 1, sort(COUP24, COUP24+.10, t)); tr_ = 5*S(23*t)*(1-rampe(50.2, 50.3, t)); (X, Y) = corne25(t); x, y = ox+z*(X-cx), oy+z*(Y-cy)
    # la corne seule, exactement comme `rhino_c` la dessine
    _, _, k_, pas = bete25(3, HEROS, t); q = z*k_; co = g(f'translate({x+tr_:.2f} {y+210*(1-k):.2f}) scale({q*k:.4f}) rotate({4+2*S(pas)+9:.3f}) scale(1.5) translate(-76 140)', corne(1, CR, OM, petite=False, traits=False)+clip('M46 -108C62 -116 78 -132 82 -196C104 -166 112 -128 96 -92Q70 -84 46 -108Z', p('M80 -205C86 -160 74 -126 40 -100L40 -205Z', OM)))
    return fond(RN)+L3.PT.scene(t, co if u > 0 else '', rue_25(t) if t > 50.28 else '')


def dessin_25(t):
    """La ville ; à chaque rue, le troupeau file vers la droite."""
    s = p('M-900 -900H2000V2200H-900Z', '#a52b1a')+el(800, 70, 92, 92, CR)+toits25(9, 214, 120, .34)
    for l, (y, k, h, n) in enumerate(RUES):
        s += p(carre(-900, y-70*k, 2900, 1500), JF if l < 3 else RN)
        for q in range(n):
            x, yy, _, pas = bete25(l, q, t)
            s += p(f'M{x-430*k:.0f} {yy-8*k:.0f}H{x+420*k:.0f}V{yy+16*k:.0f}H{x-430*k:.0f}Z', RN, op=.6)+g(f'translate({x:.1f} {yy:.1f}) scale({k})', rhino_c(t+q, pas, teinte(JO, JA, .4+.2*l), teinte(JF, JO, .3+.2*l), JF, tete_a=4))
        s += L1.poussiere(t+l, 160+l*230, y, 9, 1.5*k, teinte(JF, JO, .5) if l < 3 else POUS, 20+l)
        if h: s += toits25(l, y+h*.95, h*.62, k*1.25)
    return s


def passage(t):
    """25 → 26 : une bête du troupeau passe tout contre la caméra ; derrière elle, on est au milieu des autres."""
    x = mix(-2850, 3400, _f(52.6, 53.7, t)); return g(f'translate({x:.0f} 1918) scale(5)', rhino_c(t, x/235))


# ------------------------------------------------------------ 26 : Botard cède
def rangee(t, y, k, v, c, o, ph=0, n=4):
    """Une file de têtes qui avance vers la droite, les corps en masse dessous."""
    e = 262*k; s = p(carre(-300, y-26*k, 1700, 900), c); L = e*(n+2)
    for q in range(n+2): x = (q*e+v*(t-50)+ph) % L-e; s += p(lisse([(x-300*k, y+60*k), (x-262*k, y-34*k), (x-170*k, y-78*k+7*S(7*t+q)), (x-70*k, y-60*k), (x-20*k, y+60*k)]), c)
    for q in range(n+2):
        x = (q*e+v*(t-50)+ph) % L-e; s += g(f'translate({x:.1f} {y+9*k*S(7*t+q*2.1)*.5:.1f}) rotate({3*S(3.5*t+q):.2f}) scale({k})', tete(c, o, NO, oreille=8*S(4*t+q), clin=1-.9*((t*.8+q*.37) % 1 < .06), forme=[(-104, 60, 1)]+RHINO[1:-1]+[(60, 60, 1)]))
    return s+p(carre(-300, y+7*k, 1700, 900), c)


def dessin_26(t):
    """Botard, à contre-courant, noir au milieu du jaune. Il cède : il devient l'un des leurs, point par point, et part avec eux."""
    k = rampe(54.42, 55.12, t); J = rampe(54.55, 55.25, t); av = max(0, t-55.25); X = 470+430*av**1.5; r = 1.5*S(2*t); z = 1+.012*(t-53.1)
    s = p(carre(-300, -300, 1700, 1300), RM)+''.join(L1.maison(x, w, h, c, o, 640) for x, w, h, c, o in ((-120, 300, 470, RO, RM), (190, 260, 610, RF, RN), (460, 330, 510, RO, RM), (800, 340, 640, RF, RN)))
    s += rangee(t, 520, 1.25, 260, teinte(JF, JO, .5), JF, 0, 5)+rangee(t, 720, 1.75, 380, JO, JF, 150, 4)
    # lui
    P = [(mix(a[0], b[0], k), mix(a[1], b[1], k)-r*min(1, -a[1]/60))+(tuple(a[2:]) if len(a) > 2 else ()) for a, b in zip(L2.BOTARD, RHINO)]; Q0 = P; P = [(P[0][0]-26, 330, 1), (P[0][0], 60)]+P[1:-1]+[(P[-1][0], 60), (P[-1][0]+30, 330, 1)]; d = lisse(P)
    nx, ny = P[14][0]-92, P[14][1]+97; cn = lambda c, o: g(f'translate({nx:.1f} {ny:.1f})', corne(rampe(.15, 1, k), c, o, petite=False, traits=False))
    moi = cn(NO, NO)+p(d, NO)
    if J > 0:
        pl = rampe(.75, 1, k); c_ = g('', p('M-120 90V-160H-60C-100 -110 -96 -50 -84 90L-96 340H-160Z', NO)+p('M-70 -140C-30 -100 -34 -50 -74 -6C-58 -56 -56 -96 -70 -140Z', NO)+p('M-34 -62C-14 -36 12 -30 44 -30C10 -18 -26 -26 -34 -62Z', NO)+p('M110 -56C74 -40 48 -52 26 -60C34 -34 16 -18 22 90L30 340H140Z', JO)+p('M84 -84q8 -6 9 4q-6 8 -10 3Z', NO)+p('M-2 -98Q16 -112 36 -92Q24 -82 12 -83Q2 -88 -2 -98Z', NO)+el(18, -96, 3.4, 2.8, CR)+p('M97 -64C82 -66 68 -64 54 -54C68 -56 84 -56 97 -64Z', NO), pl)
        moi += clip(rond(nx+90, ny-110, 680*J), p(d, JA)+(clip(d, c_) if pl > 0 else '')+cn(CR, OM))
    ub = max(0, t-54.5); A_, B_ = Q0[7], Q0[9]; bx, by, ba = (A_[0]+B_[0])/2, (A_[1]+B_[1])/2, math.degrees(math.atan2(B_[1]-A_[1], B_[0]-A_[0]))      # posé sur le crâne, il suit sa pente
    moi += g(f'translate({bx:.1f} {by:.1f}) rotate({ba-5*(1-k):.1f}) scale({mix(1, .70, k):.2f}) translate({mix(-2, -6, k):.1f} {mix(16, 13, k):.1f})', L2.beret(RO, RM))
    if ub < .7: moi += g(f'translate({30+90*ub:.0f} {-138-r-60*ub+620*ub*ub:.0f}) rotate({400*ub:.0f})', el(0, 0, 12, 12, 'none', CR, 4)+tr('M-12 -1L-64 -6', CR, 4))
    s += g(f'translate({X:.1f} {902-9*abs(S(8*av)):.1f}) rotate({2*S(1.7*t)-3*S(PI*k)+3*S(8*av):.2f}) scale(3.1)', moi)
    m = _f(55.62, 56.24, t)**1.8; Y = 1290-1700*m; s += rangee(t, Y, 2.5+1.2*m, 520, JA, JO, 420, 3)+(p(carre(-300, Y+100, 1700, 2600), JA) if m > 0 else '')      # la marée jaune remplit l'image
    return g(f'translate(0 {5*abs(S(11*t)):.1f}) translate(540 620) scale({z:.4f}) translate(-540 -620)', s)


# ------------------------------------------------------------ 27 à 29 : la chambre
FX, FY = 540, 470                                                     # centre de la fenêtre
def marguerite(k=1, a=0): return g(f'rotate({a:.1f}) scale({k})', ''.join(g(f'rotate({i*36})', p('M0 -9C-9 -18 -8 -34 0 -38C8 -34 9 -18 0 -9Z', CR if i % 2 else OM)) for i in range(10))+el(0, 0, 11, 11, JA)+el(3, 2, 6, 6, JO))


def dos_entier(t, qui, c=NO, ph=0, pas=None):
    """De dos, en entier : 560 de haut, origine sous les épaules comme `dos` ; les pieds à +330."""
    if qui == 'elle':
        b = 2*S(2*t+ph); w = 10*S(1.4*t+ph)+(26*S(pas) if pas is not None else 0)
        s = p('M-26 230V322H-56Q-54 306 -34 304V230ZM26 230V322H56Q54 306 34 304V230Z', c) if pas is None else ''.join(p(f'M{x-10} 220V{316-26*max(0, S(pas+f)):.0f}H{x+26}Q{x+22} {300-26*max(0, S(pas+f)):.0f} {x+8} {298-26*max(0, S(pas+f)):.0f}V220Z', c) for x, f in ((-20, 0), (14, PI)))
        s += p(f'M-78 -60C-84 -20 -58 40 -52 70C-60 140 {-110+w:.0f} 210 {-128+w:.0f} 262Q0 290 {128+w:.0f} 262C{110+w:.0f} 210 60 140 52 70C58 40 84 -20 78 -60C70 -86 40 -92 24 -98H-24C-40 -92 -70 -86 -78 -60Z', c)
        te = p('M-22 -92L-18 -130H18L22 -92Z', c)+p('M-44 -160C-50 -216 -24 -232 0 -232C24 -232 50 -216 44 -160C46 -120 34 -96 26 -92C10 -86 -10 -86 -26 -92C-34 -96 -46 -120 -44 -160Z', c)
        q = 9*S(pas) if pas is not None else 0; s += ''.join(g(f'scale({sg} 1) rotate({sg*q+3:.1f} -70 -70)', p(lisse([(-40, -92), (-72, -80), (-92, -36), (-99, 30), (-97, 96), (-88, 112), (-77, 98), (-74, 30), (-64, -20), (-44, -50)]), c)) for sg in (-1, 1))
        return s+te
    s = ''.join(g(f'scale({sg} 1)', p('M2 120L8 296C9 306 11 314 11 322H60C61 313 57 305 49 300L46 296L46 120Z', c)) for sg in (-1, 1))+p('M-62 60L-66 178H66L62 60Z', c)
    return s


def elle(t, j, pas=None, tete_=0):
    """Daisy de dos ; j : le jaune qui la gagne, de 0 à 1."""
    s = dos_entier(t, 'elle', NO, .6, pas); s = p('', NO)+s
    if j > 0: s += clip(carre(-260, 340-620*j, 520, 640*j+4), dos_entier(t, 'elle', JA, .6, pas)+clip('M-300 -260H300V340H-300Z', p('M-44 -160C-50 -216 -24 -232 0 -232C24 -232 50 -216 44 -160C46 -120 34 -96 26 -92C10 -86 -10 -86 -26 -92C-34 -96 -46 -120 -44 -160Z', JO)+tr('M-14 84C-18 150 -38 200 -50 262M16 84C22 150 40 200 50 262', JO, 6)+tr('M-46 70Q0 84 46 70', JO, 6)))
    return s


CARRURE = .85                                                         # Bérenger est mince, comme au 31 : ses épaules font moins de deux têtes
def lui(t, m=0):
    """Bérenger de dos, cheveux ébouriffés, l'écharpe rouge au cou."""
    r = 2*S(2*t+3); s = f'<g transform="scale({CARRURE} 1)">'+dos_entier(t, 'lui')+p(f'M-92 70C-104 -10 -96 -70 -34 {-96-r:.1f}L-24 -122H24L34 {-96-r:.1f}C96 -70 104 -10 92 70Q0 92 -92 70Z', NO)+''.join(g(f'scale({sg} 1)', p(lisse([(-60, -80), (-92, -50), (-106, 20), (-108, 100), (-98, 120), (-84, 108), (-80, 30), (-66, -20)]), NO)+tr('M-78 104C-78 50 -72 20 -66 0', '#3d2d22', 4)) for sg in (-1, 1))+'</g>'
    te = p('M-40 -150C-42 -196 -26 -212 0 -212C26 -212 42 -196 40 -150C38 -124 22 -108 0 -108C-22 -108 -38 -124 -40 -150Z', NO)+el(-41, -152, 7, 13, NO)+el(41, -152, 7, 13, NO)+p('M-44 -150C-60 -168 -58 -192 -42 -198C-44 -216 -24 -226 -12 -218C-2 -232 18 -230 24 -218C40 -222 52 -206 44 -194C60 -184 56 -162 44 -150Z', NO)
    return s+p(f'M8 -96L38 -98C{48+4*S(2*t):.0f} -60 {44+4*S(2*t):.0f} -10 {52+4*S(2*t):.0f} 36L{20+4*S(2*t):.0f} 40C{16+4*S(2*t):.0f} 0 {22+4*S(2*t):.0f} -50 8 -96Z', EO, NO, 4)+p('M-40 -94Q0 -72 40 -94L36 -122Q0 -106 -36 -122Z', EC, NO, 4)+tr('M-37 -108Q0 -90 38 -108', EO, 4)+g(f'rotate({3*S(1.1*t)+m:.2f} 0 -110) translate(0 {-r:.1f})', te)


def dehors(t, v=230):
    """Ce qu'on voit par la fenêtre : la ville jaune et le troupeau qui passe."""
    s = p(carre(150, 60, 800, 760), JA)+p('M150 60H950V200L150 560Z', '#eee65a', op=rampe(56.8, 57.5, t))
    for l, (y, k, c) in enumerate(((560, .40, JO), (700, .62, JF))):
        for q in range(5): e = 960*k; x = (q*e+v*(1+.6*l)*(t-50)) % (5*e)-e*.6; s += g(f'translate({x:.1f} {y}) scale({k})', rhino(c, c, 4+3*S(5*t+q)))
        s += p(carre(150, y-4, 800, 400), c)
    return s


def chambre(t, porte=0, ombres=0, tab=1, jour=0):
    """La pièce entière, monde large ; fenêtre au centre, porte à droite. porte : ouverture, de 0 à 1 ; jour : nos yeux se font à l'ombre quand on s'approche."""
    n = lambda a, b: teinte(a, b, jour); s = p(carre(-1700, -1500, 4500, 2700), n('#4a180f', '#93281a')); s += p('M-1700 -1500H2800V-900L-1700 600Z', n(RN, '#7a2012'))
    s += ''.join(p(carre(x, -1500, 8, 2700), n(RN, '#6b1a0f')) for x in range(-1650, 2800, 190))
    if ombres > 0:
        for q in range(4): e = 1500; x = (q*e+520*(t-50)) % (4*e)-2300; s += g(f'translate({x:.0f} 1180) scale(2.35)', rhino(n('#2b0f09', '#5a170d'), n('#2b0f09', '#5a170d'), 4+3*S(4*t+q)))
    s += p(carre(-1700, 1180, 4500, 40), NO)+p(carre(-1700, 1220, 4500, 1600), n('#2b1009', RN))+''.join(p(f'M{540+(x-540)*.5:.0f} 1220L{x} 2800h16L{548+(x-540)*.5:.0f} 1220Z', NO) for x in range(-2600, 3800, 330))
    s += p('M150 1220H930L1980 3400H-900Z', JF, op=.55)+p('M330 1220H750L1360 3400H-280Z', JO, op=.5)                 # la lumière de la fenêtre au sol
    s += p(carre(110, 20, 860, 860), NO)+clip(carre(150, 60, 780, 780), dehors(t))+tr('M540 60V840M150 330H930', NO, 22)+tr(carre(150, 60, 780, 780), RF, 14)+p(carre(70, 872, 940, 34), OM)+p(carre(70, 906, 940, 16), NO)
    for sg in (-1, 1):
        o = 8*S(1.2*t+sg); s += g(f'translate(540 0) scale({sg} 1)', p(f'M560 -40H400C{430+o:.0f} 260 {452+o:.0f} 600 {436+o:.0f} 1100H560Z', RM)+''.join(p(f'M{x} -40C{x+20+o:.0f} 300 {x+34+o:.0f} 640 {x+22+o:.0f} 1100h12C{x+48+o:.0f} 640 {x+34+o:.0f} 300 {x+14} -40Z', RF) for x in (436, 486, 530)))
    s += p(carre(-70, -78, 1220, 30), NO)
    # la porte, à droite
    s += p(carre(1420, 290, 420, 900), NO)
    if porte > 0: s += p(carre(1450, 320, 360, 860), JA)+clip(carre(1450, 320, 360, 860), g('translate(1500 1180) scale(1.3)', rhino(JO, JO, 4)))+p(f'M1450 1220H1810L{1810+300*porte:.0f} 1900H{1450-160*porte:.0f}Z', JO, op=.7*porte)
    w = 360*(1-porte)+36*porte; s += p(carre(1450, 320, w, 860), RM)+p(carre(1450+w*.14, 380, w*.72, 300), RF)+p(carre(1450+w*.14, 740, w*.72, 380), RF)+el(1450+w*.9, 760, 13*max(.3, 1-porte), 13, JF)
    # la psyché, déjà là, entre le rideau et la table
    s += el(-300, 1476, 190, 16, n('#1c0a06', '#2b0d08'))+g(f'translate(-300 850) scale({1/KP:.5f}) translate({-MX} {-MY})', psyche(t, jour))
    # une table, deux chaises
    if tab:
        s += '<g transform="translate(-90 0)">'
        for x, sg in ((-560, 1), (-1010, -1)): s += g(f'translate({x} 1470) scale({sg*1.25} 1.25)', tr('M-50 0V-190M60 0V-190M60 -190L78 -400M-62 -190H70M66 -300H74', NO, 17))
        s += p(carre(-960, 1130, 330, 22), NO)+p(carre(-810, 1150, 22, 320), NO)+g('translate(-860 1128) scale(1.1)', p('M-20 -54H20L14 0H-14Z', CR))+g('translate(-730 1128) scale(1.1)', p('M-20 -54H20L14 0H-14Z', CR))+'</g>'
    return s


def cam29(t): rec = douce(59.55, 61.05, t); return zoom(1.0+.035*_f(56.2, 59, t), .40, rec)*(1-.02*max(0, t-61.05)), mix(540, 300, rec), mix(690, 640, rec), mix(680, 560, rec)


def petale(t):
    u = min(1, (t-59.05)/1.5); return g(f'translate({700+90*S(7*u)*(1-u):.0f} {mix(720, 1490, u**1.2):.0f}) rotate({300*u:.0f}) scale(2.6)', p('M0 -9C-9 -18 -8 -34 0 -38C8 -34 9 -18 0 -9Z', CR))


def dessin_27_29(t):
    """Une seule pièce, une seule caméra."""
    j = rampe(57.05, 58.75, t); part = max(0, t-59.0); pas = 7.6*part if part else None; go = rampe(59.0, 59.25, t)
    xe = 640+(620*max(0, part-.08)*(1+.8*part) if part else 0); porte = rampe(59.05, 59.5, t)*(1-rampe(60.12, 60.42, t))
    s = chambre(t, porte, rampe(59.6, 60.2, t)); K = 1.42; Y = 1010
    pen = 5*S(1.0*t)*(1-go)
    s += g(f'translate(350 {Y}) scale({K})', lui(t, 7*rampe(59.2, 59.7, t)+4*rampe(57.4, 58, t)))
    if xe < 2300:
        sb = 6*abs(S(pas)) if pas else 0
        s += g(f'translate({xe:.1f} {Y-sb:.1f}) scale({K}) rotate({(1.6*S(pas) if pas else 0):.2f} 0 300)', elle(t, j, pas)+g(f'rotate({pen+8*rampe(57.6, 58.6, t):.2f} 0 -110)', '')+g('translate(-34 -206)', marguerite(.95, 20*S(1.3*t))))
    # un pétale reste
    if t > 59.05: s += petale(t)
    z, cx, cy, oy = cam29(t); e = 1-(1-_f(56.2, 57.1, t))**2.6
    if e < 1: z0 = z; z = zoom(5.6, z0, e); w = (1/z-1/5.6)/(1/z0-1/5.6); cx, cy = mix(345, cx, w), mix(195, cy, w)
    return fond(RN)+g(f'translate(540 {oy:.1f}) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})', s)


# ------------------------------------------------------------ 30 : le miroir, dans la même chambre
MX, MY, KP = 318, 452, 240/156                                        # le milieu de la glace dans l'image du 30 ; la chambre y est KP fois plus grande
TOURNE = 61.12                                                        # il se retourne, marche jusqu'au miroir ; la caméra l'accompagne, sans coupe
def dans30(x, y): return MX+KP*(x+300), MY+KP*(y-850)
def grimace(t): return rampe(62.35, 63.1, t)*(1-rampe(64.1, 64.45, t)), rampe(62.75, 63.7, t)*(1-rampe(64.14, 64.6, t)), rampe(64.3, 65.0, t)
def vie30(t): v = rampe(62.0, 62.4, t); return 1.5*S(2.2*t)*v, 9*grimace(t)[0]-7*grimace(t)[2]+1.4*S(1.3*t)*v


def psyche(t, jour=1):
    """Le miroir sur pied. Quand il s'en approche, son reflet vient à sa rencontre ; il devient un instant l'un d'eux, puis retombe."""
    force, k, lasse = grimace(t); (resp, pen) = vie30(t); tremb = 2.4*S(44*t)*force; kj = rampe(62.75, 63.7, t); sort_ = rampe(64.5, 64.92, t)
    ov = f'M{MX-240} {MY}A240 340 0 1 1 {MX+240} {MY}A240 340 0 1 1 {MX-240} {MY}Z'; bas = MY+KP*620
    s = tr(f'M{MX-268} {MY+20}V{bas:.0f}M{MX+268} {MY+20}V{bas:.0f}M{MX-330} {bas:.0f}H{MX-206}M{MX+206} {bas:.0f}H{MX+330}M{MX-268} {bas-150:.0f}H{MX+268}', NO, 24)+el(MX, MY, 272, 372, NO)+el(MX, MY, 260, 360, JF)
    glace = p(carre(MX-260, MY-360, 520, 720), teinte(RM, RO, jour))+p('M-10 80H700V200L-10 760Z', teinte(RF, RM, jour))
    if kj > 0: glace += clip(rond(MX+40, MY+60, 520*kj), p(carre(MX-260, MY-360, 520, 720), JA)+p('M-10 80H700V200L-10 760Z', JO))
    x = MX-60-KP*K30*TRAJET*(1-trajet(t))                              # le reflet est aussi loin de la glace que lui
    if x > MX-520: glace += g(f'translate({x+tremb:.1f} {MY+290+26*lasse+620*sort_:.1f}) rotate({pen*(1-k):.2f}) scale(2.55)', p(carre(mix(-47, -104, k), -2, mix(91, 152, k), 130), NO)+L0.accessoire('epi', k)+buste(k, MINCE, NO, JA, resp)+g(f'translate(0 {190*rampe(0, .5, k):.1f})', echarpe(t)))
    r = 20*S(t); return s+clip(ov, glace+p(f'M{MX-150+r:.0f} -20L{MX-330} 900h70L{MX-60+r:.0f} -20Z', CR, op=.13)+p(f'M{MX-30+r:.0f} -20L{MX-210} 900h26L{MX+2+r:.0f} -20Z', CR, op=.13))


K30, TRAJET = 1.42, 245                                               # sa taille ne change pas : il marche le long du mur, de la fenêtre au miroir ; la distance, dans son dessin
MARCHE0, MARCHE1 = 61.30, 62.28
def trajet(t): u = _f(MARCHE0, MARCHE1, t); return u*u*(3-2*u)


def tranches(P, Y):
    """Le bord gauche et le bord droit d'une silhouette, hauteur par hauteur."""
    from shapely.geometry import Polygon, LineString
    from shapely.ops import unary_union
    U = unary_union([Polygon([q[:2] for q in a]).buffer(.6) for a in P]); O = []
    for y in Y:
        I = U.intersection(LineString([(-400, y), (400, y)])); O.append((I.bounds[0], I.bounds[2]) if not I.is_empty else None)
    return O


def silhouettes(t, pen, resp):
    """Ses deux silhouettes, de dos et de profil (il regarde à gauche), en contours ; sans les jambes."""
    r = 2*S(2*t+3); a = math.radians(3*S(1.1*t)+11); R = lambda P: [(x*C(a)-(y+110-r)*S(a), -110+x*S(a)+(y+110-r)*C(a)) for x, y in (q[:2] for q in P)]
    D = [points(f'M-92 70C-104 -10 -96 -70 -34 {-96-r:.1f}L-24 -122L24 -122L34 {-96-r:.1f}C96 -70 104 -10 92 70Q0 92 -92 70Z'), [(-62, 60), (-66, 178), (66, 178), (62, 60)]]+[[(sg*q[0], q[1]) for q in lissage([(-60, -80), (-92, -50), (-106, 20), (-108, 100), (-98, 120), (-84, 108), (-80, 30), (-66, -20)], 6)] for sg in (-1, 1)]
    D += [R(points(d)) for d in ('M-40 -150C-42 -196 -26 -212 0 -212C26 -212 42 -196 40 -150C38 -124 22 -108 0 -108C-22 -108 -38 -124 -40 -150Z', 'M-44 -150C-60 -168 -58 -192 -42 -198C-44 -216 -24 -226 -12 -218C-2 -232 18 -230 24 -218C40 -222 52 -206 44 -194C60 -184 56 -162 44 -150Z')]
    D = [[(q[0]*CARRURE, q[1]) for q in P] if i < 4 else P for i, P in enumerate(D)]; b = math.radians(pen); M = lambda P: [(-(-20+(x+20)*C(b)-y*S(b)), (x+20)*S(b)+y*C(b)-30) for x, y in (q[:2] for q in P)]
    F = [M(lissage([(q[0], q[1]-resp*min(1, -q[1]/60))+tuple(q[2:]) for q in MINCE], 8)), M([(x, y-168) for x, y in (q[:2] for q in points('M-37 46C-52 26 -50 6 -38 0C-40 -12 -26 -20 -14 -15C-6 -26 10 -26 16 -17C28 -20 38 -10 35 0C42 8 40 18 34 24C22 12 0 8 -18 16C-26 22 -30 34 -30 46Z'))])]
    return D, F


def manteau(v=0):
    """Le manteau de profil, regard à gauche ; v : les pans, qui traînent un peu derrière lui quand il avance."""
    return [q[:2] for q in lissage([(-43, -34), (-43, 10), (-41, 70), (-45+3*v, 184, 1), (0+5*v, 189), (49+12*v, 182, 1), (44+4*v, 80), (47, 10), (47, -34), (36, -70), (0, -82), (-28, -72)], 7)]


JB = 89.6                                                               # la cuisse, le mollet
PIED_P = [(17, 0, 1), (-34, 0, 1), (-41, -5), (-37, -13), (-23, -19), (-14, -31), (13, -31), (18, -14)]      # une chaussure de profil, pointe à gauche, semelle à 0 ; la cheville est en (0, -26)
PIED_D = {-1: [(16, 0, 1), (-31, 0, 1), (-33, -8), (-29, -16), (-20, -22), (-19, -31), (18, -31), (18, -14)], 1: [(31, 0, 1), (-16, 0, 1), (-18, -8), (-18, -14), (-18, -22), (-18, -31), (19, -31), (29, -16)]}      # la même, de dos
def pose30(xb, lev, a, q=1, sg=1):
    """Un pied posé ou en l'air. xb : où est l'avant de la semelle ; a : l'angle (négatif, le talon se lève ; positif, la pointe se lève) ; lev : sa hauteur. Rend (contour, cheville)."""
    c, s_ = C(math.radians(a)), S(math.radians(a)); T = lambda x, y: ((x+26)*c-y*s_-26, (x+26)*s_+y*c); P = [tuple(mix(u*e_, v, q) for u, v, e_ in zip(d[:2], b[:2], (CARRURE, 1)))+tuple(b[2:]) for d, b in zip(PIED_D[sg], PIED_P)]
    bas = max(T(x, 0)[1] for x in (P[0][0], P[1][0])); L_ = [(xb+T(*m)[0], 322-lev-bas+T(*m)[1]) for m in (q_[:2] for q_ in lissage(P, 6))]; ax, ay = T(0, -26); return L_, (xb+ax, 322-lev-bas+ay)


def jambe30(hx, pied, q=1, sg=0, b=0):
    """Une jambe et sa chaussure, d'un seul tenant : hanche, genou qui plie vers l'avant, cheville."""
    L_, (ax, ay) = pied; hy = 118+b; dx, dy = ax-hx, ay-hy; d = min(2*JB-.5, math.hypot(dx, dy)); m = math.acos(max(-1, min(1, d/(2*JB)))); an = math.atan2(dy, dx)+m*q; kx, ky = hx+JB*C(an), hy+JB*S(an)
    return souple([([(hx, hy), (kx, ky), (ax, ay-4)], (18, 16.5, 13)), L_], NO, 5)


MANCHE = [(-13, -58), (8, -70), (29, -54), (28, 0), (23, 58), (19, 112), (8, 120), (-3, 110), (-5, 58), (-13, 0)]
MINCE = [(-47, 0, 1), (-47, -34), (-39, -60), (-27, -78)]+HOMME[4:18]+[(18, -76), (15, -64), (30, -51), (42, -28), (44, 0, 1)]      # le profil de Bérenger, aux épaules étroites
def bras30(a, c=NO):
    """La manche, de profil : elle balance depuis l'épaule."""
    return g(f'rotate({a:.1f} 14 -58)', p(lisse(MANCHE, 6), c)+tr('M-5 -30C-8 20 -5 60 -1 98', '#3d2d22', 3.4))


def berenger30(t, pen, resp):
    """Il tourne la tête et les épaules vers le miroir, y va en deux pas, s'arrête. Rend le dessin, dans le repère de `lui`, à son point de départ."""
    q = rampe(TOURNE, 61.46, t); m = trajet(t); X = -TRAJET*m; vit = 6*_f(MARCHE0, MARCHE1, t)*(1-_f(MARCHE0, MARCHE1, t))/1.5; v = _f(TOURNE, 61.46, t)
    # les pieds : chacun part, passe, se pose ; jamais ils ne glissent
    def pied(P, sg):
        x = P[0][2]; lev = a = 0
        for t0, t1, x0, x1, f in P:                                   # le talon se lève, le pied passe, il se pose par le talon
            if t >= t1: x = x1; a = 15*f*(1-_f(t1, t1+.09, t))
            elif t > t0: u = (t-t0)/(t1-t0); x = mix(x0, x1, u*u*(3-2*u)); a = f*float(np.interp(u, (0, .22, .62, .88, 1), (-40, -46, -6, 17, 15))); lev = 15*S(PI*u)
            elif t > t0-.13: a = -40*f*_f(t0-.13, t0, t)**1.5
        return pose30(x, lev, a*q, q, sg)
    G_ = pied([(61.32, 61.66, -22, -TRAJET*.5-40, .8), (61.94, 62.28, -TRAJET*.5-40, -TRAJET-20, .8)], -1); D_ = pied([(61.62, 62.00, 22, -TRAJET+2, 1)], 1)
    hx = lambda sg: X+sg*mix(22, 6, q); b = min(16, max(0, *(f_[1][1]-(JB*2-2)*math.sqrt(max(.2, 1-((f_[1][0]-hx(sg))/(JB*2-2))**2))-118 for f_, sg in ((G_, -1), (D_, 1)))))*q      # le bassin descend juste ce qu'il faut pour que les deux pieds touchent le sol
    s = jambe30(hx(1), D_, q, 1, b)+jambe30(hx(-1), G_, q, -1, b); bal = 25*S(2*PI*_f(61.30, 62.18, t)+.35)*vit
    if q >= 1:
        D, F = [], []; haut = g('scale(-1 1) translate(0 -30)', g(f'rotate({pen:.2f} -20 0)', L0.accessoire('epi', 0)+buste(0, MINCE, NO, None, resp)))
        ech = g('scale(-1 1) translate(0 -30)', g(f'rotate({pen:.2f} -20 0)', echarpe(t))); return s+g(f'translate({X:.2f} {b:.2f})', bras30(-bal)+p(poly(manteau(vit)), NO)+haut+bras30(bal)+ech)
    # il pivote : à chaque hauteur, ses deux bords glissent du dos vers le profil
    D, F = silhouettes(t, pen, resp); Y = list(np.arange(-244, 178, 3.0)); F = F+[manteau(vit)]; F.append([(14+(x-14)*C(math.radians(bal))-(y+58)*S(math.radians(bal)), -58+(x-14)*S(math.radians(bal))+(y+58)*C(math.radians(bal))) for x, y in (a[:2] for a in lissage(MANCHE, 6))])
    A_, B_ = tranches(D, Y), tranches(F, Y); ca, cb = [(sum(next(v for v in T_ if v))/2,)*2 for T_ in (A_, B_)]; A_, B_ = [a or (ca if c_ and i_ < 20 else None) for i_, (a, c_) in enumerate(zip(A_, B_))], [c_ or (cb if a and i_ < 20 else None) for i_, (a, c_) in enumerate(zip(A_, B_))]; V = [(y, mix(a[0], c_[0], q), mix(a[1], c_[1], q)) for y, a, c_ in zip(Y, A_, B_) if a and c_]; d = poly([(l, y) for y, l, _ in V]+[(r_, y) for y, _, r_ in V[::-1]]); w = 4*S(2*t); e3 = 3*S(2*t)
    # l'écharpe tourne avec lui : le pan du dos passe derrière, celui de devant arrive par la gauche
    dos_ = g(f'translate({100*q:.1f} 0) translate(30 0) scale({max(.05, C(q*PI/2)):.3f} 1) translate(-30 0)', p(f'M8 -96L38 -98C{48+w:.1f} -60 {44+w:.1f} -10 {52+w:.1f} 36L{20+w:.1f} 40C{16+w:.1f} 0 {22+w:.1f} -50 8 -96Z', EO, NO, 4)); dev = g(f'translate({-96*(1-q):.1f} -30) scale(-1 1)', p(f'M-2 -62C6 -44 {12+e3:.1f} -20 {10+e3:.1f} 14L{34+e3:.1f} 12C{36+e3:.1f} -16 28 -44 18 -64Z', EO, NO, 4))
    L_, R_ = [tranches(P, (-116, -92)) for P in (D, F)]; col = p('M'+f'{mix(-36, -20, q):.1f} {mix(-122, -113, q):.1f}Q{mix(0, 6, q):.1f} {mix(-106, -106, q):.1f} {mix(36, 31, q):.1f} {mix(-122, -116, q):.1f}Q{mix(41, 40, q):.1f} {mix(-106, -100, q):.1f} {mix(40, 36, q):.1f} {mix(-94, -90, q):.1f}Q{mix(0, 4, q):.1f} {mix(-72, -80, q):.1f} {mix(-40, -21, q):.1f} {mix(-94, -90, q):.1f}Q{mix(-39, -27, q):.1f} {mix(-108, -100, q):.1f} {mix(-36, -20, q):.1f} {mix(-122, -113, q):.1f}Z', EC, NO, 4)
    return s+g(f'translate({X:.2f} {b:.2f})', p(d, NO)+clip(d, dos_+dev)+col)


def dessin_30(t):
    """La même chambre, sans coupe. Il quitte la fenêtre, va au miroir et se force ; le reflet y arrive un instant, puis retombe. Lui n'a pas bougé d'un poil. Ni mains ni gestes."""
    force, k, lasse = grimace(t); resp, pen = vie30(t); tremb = 2.4*S(44*t)*force; z1 = 1.14+.03*_f(61.7, 65.1, t); f = _f(64.72, 65.11, t); f = f*f*(3-2*f); zm = zoom(1, 4.7, f)
    e = douce(TOURNE, 62.55, t); z, cx, cy, oy = cam29(t); z0 = z/KP; (cx, cy) = dans30(cx, cy); zz = zoom(z0, z1, e); w = (1/zz-1/z0)/(1/z1-1/z0) if e > 0 else 0; cx, cy, oy = mix(cx, 526, w), mix(cy, 546, w), 560
    s = g(f'translate({MX} {MY}) scale({KP:.5f}) translate(300 -850)', chambre(t, 0, 1, jour=e)+petale(t)); x, y = dans30(350, 1010); K = K30*KP
    s += g(f'translate({x+tremb:.2f} {y+24*lasse:.2f}) scale({K:.4f})', berenger30(t, pen, resp))
    s = fond(RN)+g(f'translate(540 {oy:.1f}) scale({zz:.4f}) translate({-cx:.1f} {-cy:.1f})', s)
    if t > 64.5:                                                       # dans la glace, le dehors ; on passe au travers
        X, Y = 540+zz*(MX-cx), oy+zz*(MY-cy); ol = f'M{X-240*zz*zm:.1f} {Y:.1f}a{240*zz*zm:.1f} {340*zz*zm:.1f} 0 1 1 {480*zz*zm:.1f} 0a{240*zz*zm:.1f} {340*zz*zm:.1f} 0 1 1 {-480*zz*zm:.1f} 0Z'
        s = g(f'translate({X:.1f} {Y:.1f}) scale({zm:.4f}) translate({-X:.1f} {-Y:.1f})', s)+clip(ol, clip(rond(X, Y+500*(1-rampe(64.5, 64.95, t)), 30+1500*rampe(64.5, 65.0, t)), dessin_31(t)))
    return s


# ------------------------------------------------------------ 31 et 32 : le cri rentre dans la fenêtre ; la façade
def dessin_31(t):
    """La caméra du cri, remontée au-dessus du sous-titre ; à la fin elle plonge dans la seule fenêtre rouge."""
    f = douce(68.28, 68.74, t); s = L0.dessin_cri(t)
    if f <= 0: return s
    z = zoom(1, 6.4, f); w = (1-1/z)/(1-1/6.4); x, y = mix(540, 1032, w), mix(680, 848-FEN31, w); return fond(RN)+g(f'translate(540 680) scale({z:.4f}) translate({-x:.1f} {-y:.1f})', s)


FEN31 = 110
def dessin_32(t):
    monte = 420*(1-sort(68.72, 69.35, t)); u = t-72.2; o = douce(68.7, 70.15, t); r = douce(70.75, 72.17, t); X, Y = L0.COL[1], L0.ETA[2]-L0.HF/2+6
    z = zoom(6.48, 1.0, o) if t < 70.15 else zoom(1.0+.012*(t-70.15), 4.55, r); zm = 6.48 if t < 70.15 else 4.55; w = max(0, min(1, (1/z-1/zm)/(1-1/zm))); x, y = mix(X, 540, w), mix(Y, 668, w); s = L0.mur()
    for (i, j) in L0.GENS:
        a, b = L0.COL[i], L0.ETA[j]
        if abs(a-x)*z < 540+150*z and abs(b-L0.HF/2-y)*z < 680+190*z: s += g(f'translate({a} {b})', L0.fenetre(u, i, j, 1e6 if (i, j) == L0.FOYER else -1e6, monte if (i, j) == L0.FOYER else 0))
    if y+680/z > 1190: s += L0.boutique(1.0)
    return fond(NO)+g(f'translate(540 680) scale({z:.4f}) translate({-x:.2f} {-y:.2f})', s)


def dessin(t):
    if t < 50.98:                                                     # la porte vole en éclats autour de la corne
        return dessin_24(t)
    if t < 53.14: return rue_25(t)+(passage(t) if t > 52.6 else '')
    if t < 56.24: return dessin_26(t)+(passage(t) if t < 53.7 else '')
    if t < TOURNE: return dessin_27_29(t)
    if t < 65.11: return dessin_30(t)
    return dessin_31(t) if t < 68.72 else dessin_32(t)


if __name__ == '__main__':
    T = [float(a) for a in sys.argv[1:]]; rendre(dessin, 'out/rhino-ep', 50.4, 72.2, instants=T or None)
