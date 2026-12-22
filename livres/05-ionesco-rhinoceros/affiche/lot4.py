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


def dessin_25(t):
    """Le trou de la porte s'ouvre sur la ville ; à chaque rue, le troupeau file vers la droite."""
    z = 1.16-.06*_f(50.5, 53.2, t); s = p('M-300 -300H1400V1600H-300Z', '#a52b1a')+el(800, 70, 92, 92, CR)+toits25(9, 214, 120, .34)
    for l, (y, k, h, n) in enumerate(RUES):
        s += p(carre(-300, y-70*k, 1700, 900), JF if l < 3 else RN); v = (150, 215, 330, 470)[l]; e = 1010*k; L = e*n
        arr = sort(50.5+.28*l, 51.3+.28*l, t)
        for q in range(n):
            x = (q*e+v*(t-50)*1.25) % L-e*.75; x -= 1500*(1-arr); pas = v*(t-50)*1.25/(47*k)+q*1.7; yy = y+7*k*S(q*2.3)*3
            s += p(f'M{x-430*k:.0f} {yy-8*k:.0f}H{x+420*k:.0f}V{yy+16*k:.0f}H{x-430*k:.0f}Z', RN, op=.6)+g(f'translate({x:.1f} {yy:.1f}) scale({k})', rhino_c(t+q, pas, teinte(JO, JA, .4+.2*l), teinte(JF, JO, .3+.2*l), JF, tete_a=4))
        s += L1.poussiere(t+l, 160+l*230, y, 9, 1.5*k, teinte(JF, JO, .5) if l < 3 else POUS, 20+l)
        if h: s += toits25(l, y+h*.95, h*.62, k*1.25)
    return g(f'translate(540 560) scale({z:.4f}) translate(-540 -560)', s)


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
    s = p('M-44 120L-48 322H-76Q-74 304 -52 300L-8 300V322L2 120ZM2 120L8 300L52 300Q74 304 76 322H48L46 120Z', c)+p('M-62 60L-66 178H66L62 60Z', c)
    return s


def elle(t, j, pas=None, tete_=0):
    """Daisy de dos ; j : le jaune qui la gagne, de 0 à 1."""
    s = dos_entier(t, 'elle', NO, .6, pas); s = p('', NO)+s
    if j > 0: s += clip(carre(-260, 340-620*j, 520, 640*j+4), dos_entier(t, 'elle', JA, .6, pas)+clip('M-300 -260H300V340H-300Z', p('M-44 -160C-50 -216 -24 -232 0 -232C24 -232 50 -216 44 -160C46 -120 34 -96 26 -92C10 -86 -10 -86 -26 -92C-34 -96 -46 -120 -44 -160Z', JO)+tr('M-14 84C-18 150 -38 200 -50 262M16 84C22 150 40 200 50 262', JO, 6)+tr('M-46 70Q0 84 46 70', JO, 6)))
    return s


def lui(t, m=0):
    """Bérenger de dos, cheveux ébouriffés, l'écharpe rouge au cou."""
    r = 2*S(2*t+3); s = dos_entier(t, 'lui')+p(f'M-92 70C-104 -10 -96 -70 -34 {-96-r:.1f}L-24 -122H24L34 {-96-r:.1f}C96 -70 104 -10 92 70Q0 92 -92 70Z', NO)+''.join(g(f'scale({sg} 1)', p(lisse([(-60, -80), (-92, -50), (-106, 20), (-108, 100), (-98, 120), (-84, 108), (-80, 30), (-66, -20)]), NO)+tr('M-78 104C-78 50 -72 20 -66 0', '#3d2d22', 4)) for sg in (-1, 1))
    te = p('M-40 -150C-42 -196 -26 -212 0 -212C26 -212 42 -196 40 -150C38 -124 22 -108 0 -108C-22 -108 -38 -124 -40 -150Z', NO)+el(-41, -152, 7, 13, NO)+el(41, -152, 7, 13, NO)+p('M-44 -150C-60 -168 -58 -192 -42 -198C-44 -216 -24 -226 -12 -218C-2 -232 18 -230 24 -218C40 -222 52 -206 44 -194C60 -184 56 -162 44 -150Z', NO)
    return s+p(f'M8 -96L38 -98C{48+4*S(2*t):.0f} -60 {44+4*S(2*t):.0f} -10 {52+4*S(2*t):.0f} 36L{20+4*S(2*t):.0f} 40C{16+4*S(2*t):.0f} 0 {22+4*S(2*t):.0f} -50 8 -96Z', EO, NO, 4)+p('M-40 -94Q0 -72 40 -94L36 -122Q0 -106 -36 -122Z', EC, NO, 4)+tr('M-37 -108Q0 -90 38 -108', EO, 4)+g(f'rotate({3*S(1.1*t)+m:.2f} 0 -110) translate(0 {-r:.1f})', te)


def dehors(t, v=230):
    """Ce qu'on voit par la fenêtre : la ville jaune et le troupeau qui passe."""
    s = p(carre(150, 60, 800, 760), JA)+p('M150 60H950V200L150 560Z', '#eee65a', op=rampe(56.8, 57.5, t))
    for l, (y, k, c) in enumerate(((560, .40, JO), (700, .62, JF))):
        for q in range(5): e = 960*k; x = (q*e+v*(1+.6*l)*(t-50)) % (5*e)-e*.6; s += g(f'translate({x:.1f} {y}) scale({k})', rhino(c, c, 4+3*S(5*t+q)))
        s += p(carre(150, y-4, 800, 400), c)
    return s


def chambre(t, porte=0, ombres=0, tab=1):
    """La pièce entière, monde large ; fenêtre au centre, porte à droite. porte : ouverture, de 0 à 1."""
    s = p(carre(-1700, -1500, 4500, 2700), '#4a180f'); s += p('M-1700 -1500H2800V-900L-1700 600Z', RN)
    s += ''.join(p(carre(x, -1500, 8, 2700), RN) for x in range(-1650, 2800, 190))
    if ombres > 0:
        for q in range(4): e = 1500; x = (q*e+520*(t-50)) % (4*e)-2300; s += g(f'translate({x:.0f} 1180) scale(2.35)', rhino('#2b0f09', '#2b0f09', 4+3*S(4*t+q)))
    s += p(carre(-1700, 1180, 4500, 40), NO)+p(carre(-1700, 1220, 4500, 1600), '#2b1009')+''.join(p(f'M{540+(x-540)*.5:.0f} 1220L{x} 2800h16L{548+(x-540)*.5:.0f} 1220Z', NO) for x in range(-2600, 3800, 330))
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
    mx_, my_ = -300, 850; s += el(mx_, 1476, 190, 16, '#1c0a06')+tr(f'M{mx_-176} {my_+10}V1470M{mx_+176} {my_+10}V1470M{mx_-216} 1470H{mx_-136}M{mx_+136} 1470H{mx_+216}M{mx_-176} 1370H{mx_+176}', NO, 17)+el(mx_, my_, 180, 250, NO)+el(mx_, my_, 169, 239, JF)
    ov_ = f'M{mx_-156} {my_}a156 226 0 1 1 312 0a156 226 0 1 1 -312 0Z'; s += clip(ov_, p(carre(mx_-200, my_-260, 400, 520), RM)+p(f'M{mx_-200} {my_-260}H{mx_+200}V{my_-90}L{mx_-200} {my_+190}Z', RF)+p(f'M{mx_-70} {my_-260}L{mx_-190} {my_+260}h46L{mx_-10} {my_-260}Z', CR, op=.13))
    # une table, deux chaises
    if tab:
        for x, sg in ((-560, 1), (-1010, -1)): s += g(f'translate({x} 1470) scale({sg*1.25} 1.25)', tr('M-50 0V-190M60 0V-190M60 -190L78 -400M-62 -190H70M66 -300H74', NO, 17))
        s += p(carre(-960, 1130, 330, 22), NO)+p(carre(-810, 1150, 22, 320), NO)+g('translate(-860 1128) scale(1.1)', p('M-20 -54H20L14 0H-14Z', CR))+g('translate(-730 1128) scale(1.1)', p('M-20 -54H20L14 0H-14Z', CR))
    return s


def dessin_27_29(t):
    """Une seule pièce, une seule caméra."""
    j = rampe(57.05, 58.75, t); part = max(0, t-59.0); pas = 7.6*part if part else None; go = rampe(59.0, 59.25, t)
    xe = 640+(620*max(0, part-.08)*(1+.8*part) if part else 0); porte = rampe(59.05, 59.5, t)*(1-rampe(60.12, 60.42, t)); rec = douce(59.55, 61.05, t)
    s = chambre(t, porte, rampe(59.6, 60.2, t)); K = 1.42; Y = 1010
    pen = 5*S(1.0*t)*(1-go)
    s += g(f'translate(350 {Y}) scale({K})', lui(t, 7*rampe(59.2, 59.7, t)+4*rampe(57.4, 58, t)))
    if xe < 2300:
        sb = 6*abs(S(pas)) if pas else 0
        s += g(f'translate({xe:.1f} {Y-sb:.1f}) scale({K}) rotate({(1.6*S(pas) if pas else 0):.2f} 0 300)', elle(t, j, pas)+g(f'rotate({pen+8*rampe(57.6, 58.6, t):.2f} 0 -110)', '')+g('translate(-34 -206)', marguerite(.95, 20*S(1.3*t))))
    # un pétale reste
    if t > 59.05: u = min(1, (t-59.05)/1.5); s += g(f'translate({700+90*S(7*u)*(1-u):.0f} {mix(720, 1490, u**1.2):.0f}) rotate({300*u:.0f}) scale(2.6)', p('M0 -9C-9 -18 -8 -34 0 -38C8 -34 9 -18 0 -9Z', CR))
    z = zoom(1.0+.035*_f(56.2, 59, t), .40, rec)*(1-.02*max(0, t-61.05)); cy = mix(690, 640, rec); cx = mix(540, 300, rec)
    oy = mix(680, 560, rec); e = 1-(1-_f(56.2, 57.1, t))**2.6; n = _f(61.2, 61.7, t)**1.9
    if e < 1: z0 = z; z = zoom(5.6, z0, e); w = (1/z-1/5.6)/(1/z0-1/5.6); cx, cy = mix(345, cx, w), mix(195, cy, w)
    if n > 0: z0 = z; z = zoom(z0, 10.8, n); w = (1/z0-1/z)/(1/z0-1/10.8); cx, cy, oy = mix(cx, 286, w), mix(cy, 1036, w), mix(oy, 680, w)          # on entre dans le noir de son dos
    return fond(RN)+g(f'translate(540 {oy:.1f}) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})', s)


# ------------------------------------------------------------ 30 : le miroir
def dessin_30(t):
    """Devant la glace, il se force ; le reflet y arrive un instant, puis retombe. Lui n'a pas bougé d'un poil. Ni bras ni mains."""
    force = rampe(62.2, 63.1, t)*(1-rampe(64.1, 64.45, t)); k = rampe(62.75, 63.7, t)*(1-rampe(64.14, 64.6, t)); lasse = rampe(64.3, 65.0, t); z = 1.02+.03*_f(61.7, 65.1, t); s = chambre_mur(t)
    MX, MY = 318, 452; ov = f'M{MX-240} {MY}A240 340 0 1 1 {MX+240} {MY}A240 340 0 1 1 {MX-240} {MY}Z'; tremb = 2.4*S(44*t)*force
    s += tr(f'M{MX-268} {MY+20}V1080M{MX+268} {MY+20}V1080M{MX-330} 1080H{MX-206}M{MX+206} 1080H{MX+330}M{MX-268} 960H{MX+268}', NO, 22)+el(MX, MY, 272, 372, NO)+el(MX, MY, 260, 360, JF)
    glace = fond(RO)+p('M-10 -10H700V200L-10 760Z', RM)
    kj = rampe(62.75, 63.7, t); sort_ = rampe(64.5, 64.92, t); f = _f(64.72, 65.11, t); f = f*f*(3-2*f); zm = zoom(1, 4.7, f)
    if kj > 0: glace += clip(rond(MX+40, MY+60, 520*kj), fond(JA)+p('M-10 -10H700V200L-10 760Z', JO))
    resp = 1.5*S(2.2*t); col = echarpe(t); pen = 9*force-7*lasse+1.4*S(1.3*t)
    glace += g(f'translate({MX-60+tremb:.1f} {MY+330+30*lasse+620*sort_:.0f}) rotate({pen*(1-k):.2f}) scale(2.95)', L0.accessoire('epi', k)+buste(k, HOMME, NO, JA, resp)+g(f'translate(0 {190*rampe(0, .5, k):.1f})', col))
    s += clip(ov, glace+p(f'M{MX-150+20*S(t):.0f} -20L{MX-330} 900h70L{MX-60+20*S(t):.0f} -20Z', CR, op=.13)+p(f'M{MX-30+20*S(t):.0f} -20L{MX-210} 900h26L{MX+2+20*S(t):.0f} -20Z', CR, op=.13))
    fig = p('M-74 -34C-92 40 -100 130 -96 200H92C96 130 90 40 58 -26Z', NO)+g(f'rotate({pen:.2f} -20 0)', L0.accessoire('epi', 0)+buste(0, HOMME, NO, None, resp)+col)
    s += g(f'translate({842+tremb:.1f} {880+34*lasse:.0f}) scale(-3.05 3.05)', fig)
    e = 1-(1-_f(61.68, 62.5, t))**2.8; cx, cy, oy, zz = 540, 560, 560, z
    if e < 1: zz = zoom(4.6, z, e); w = (1/zz-1/4.6)/(1/z-1/4.6); cx, cy, oy = mix(842, cx, w), mix(1215, cy, w), mix(680, oy, w)                    # on sort du noir de son manteau
    T = f'translate(540 {oy:.1f}) scale({zz:.4f}) translate({-cx:.1f} {-cy:.1f})'; s = fond(RN)+g(T, s)
    if t > 64.5:                                                       # dans la glace, le dehors ; on passe au travers
        X, Y = 540+zz*(MX-cx), oy+zz*(MY-cy); ol = f'M{X-240*zz*zm:.1f} {Y:.1f}a{240*zz*zm:.1f} {340*zz*zm:.1f} 0 1 1 {480*zz*zm:.1f} 0a{240*zz*zm:.1f} {340*zz*zm:.1f} 0 1 1 {-480*zz*zm:.1f} 0Z'
        s = g(f'translate({X:.1f} {Y:.1f}) scale({zm:.4f}) translate({-X:.1f} {-Y:.1f})', s)+clip(ol, clip(rond(X, Y+500*(1-rampe(64.5, 64.95, t)), 30+1500*rampe(64.5, 65.0, t)), dessin_31(t)))
    return s


def chambre_mur(t):
    s = p(carre(-300, -300, 1700, 1500), '#a92d1b')+p('M-300 -300H1400V-60L-300 640Z', RM)+''.join(p(carre(x, -300, 8, 1500), RM) for x in range(-250, 1400, 170))
    for q in range(3): e = 1300; x = (q*e+300*(t-50)) % (3*e)-1300; s += g(f'translate({x:.0f} 1010) scale(1.75)', rhino(RF, RF, 4+3*S(4*t+q)))
    return s+p(carre(-300, 1010, 1700, 26), NO)+p(carre(-300, 1036, 1700, 800), RN)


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
    if t < 50.98:                                                     # on passe par le trou de la porte
        k = _f(50.42, 50.98, t)**1.5; z = zoom(1, 5.2, k); O = [(-150, -40), (-96, -128), (-20, -96), (30, -176), (84, -92), (170, -60), (120, 16), (176, 104), (64, 92), (10, 168), (-54, 96), (-160, 92), (-104, 20)]; e = 1.42*(1+.5*rampe(50.38, 50.6, t))*z*L3.zoom_porte(t)
        return g(f'translate(540 560) scale({z:.4f}) translate(-540 -560)', L3.dessin_porte(t))+(clip(poly([(540+x*e, 560+y*e) for x, y in O]), dessin_25(t)) if t > 50.36 else '')
    if t < 53.14: return dessin_25(t)+(passage(t) if t > 52.6 else '')
    if t < 56.24: return dessin_26(t)+(passage(t) if t < 53.7 else '')
    if t < 61.72: return dessin_27_29(t)
    if t < 65.11: return dessin_30(t)
    return dessin_31(t) if t < 68.72 else dessin_32(t)


if __name__ == '__main__':
    T = [float(a) for a in sys.argv[1:]]; rendre(dessin, 'out/rhino-ep', 50.4, 72.2, instants=T or None)
