"""Livre 1 · plans 12 à 21 en affiche, raccords compris.
PYTHONPATH=outils python3 livres/01-kafka-la-metamorphose/affiche/lot2.py [instants…]"""
from lot1 import *
import lot1 as L1, pilotes as P
from affiche import _f
from corps import pli
from shapely.geometry import Polygon
from shapely.ops import unary_union
OUT = 'out/kafka-lot2'
SOMBRE, PLINTHE = '#0d2c21', '#081d16'


# ------------------------------------------------------------ Grete, un seul dessin
def grete(bras=(), dos=0, t=0, bat=1, pas=None, avec_jambes=True):
    """Grete, de profil vers la gauche, 690 de haut. Origine : le sol entre ses pieds. bras : [(cible x, y, côté du coude)…]."""
    q = ''
    for x, sg in ((-20, -1), (26, -1)): q += membre([(x+4, -170), (x+4, -30)], (17, 13))+g(f'translate({x+6} 0) scale(.62)', soulier(0, 0, sg))
    b = 5*S(2.3*t)*bat; rb = 0
    if pas is not None: a_, b_, rb = L1.jambes(pas, -300, 132, ((24, 19, 13), .62), 74); q = a_+b_; b += 9*S(pas)
    jb, q = q if avec_jambes else '', ''
    q += L_([(-34, -400, 1), (-62, -290), (-106+b, -138, 1), (0, -126), (100+b, -138, 1), (66, -290), (34, -400, 1), (46, -470), (44, -540), (14, -572, 1), (-16, -572, 1), (-42, -540), (-50, -470)], INK)
    q += ''.join(tr(f'M{x*.35:.0f} -380L{x+b:.0f} -146', CAR, 5) for x in (-56, 0, 54))+membre([(0, -560), (-4, -610)], (15, 15))+p('M-22 -576H20L16 -560H-20Z', '#fdf5e2')
    q += L_([(-6, -690), (-42, -676), (-52, -646), (-66, -626, 1), (-52, -620), (-54, -604), (-40, -588), (-10, -582), (24, -594), (44, -624), (46, -660), (26, -684)], INK)
    q += membre([(36, -622), (56, -560), (52+b, -490), (58+1.6*b, -440)], (15, 15, 12, 5))+noeud(44, -634, .50, OR, -14+b*1.4)
    for x, y, s in bras:
        ep = (-2, -530); co = pli(ep, (x, y), 118, 112, s); q += membre([ep, co, (x, y)], (19, 15, 10))+tr(f'M{x+(co[0]-x)*.16:.0f} {y+(co[1]-y)*.16:.0f}L{x+(co[0]-x)*.10:.0f} {y+(co[1]-y)*.10:.0f}', '#fdf5e2', 20)+el(x, y, 12, 12, PAP)
    return jb+g(f'translate(0 {-rb:.1f})', q)


# ------------------------------------------------------------ la chambre dans le noir, face à la porte : 12, 13 et 18
PX, PW, PH, PS = 390, 282, 600, 760                         # porte : gonds à gauche, serrure à droite
def face(ouv, dedans='', sol_plus='', s=1., mot=1):
    """ouv : 0 = fermée, 1 = grande ouverte. dedans : ce qu'on voit par l'ouverture. s : grossissement du plan de la porte (la caméra avance)."""
    hy = 560; Z = lambda q: g(f'translate(540 {hy}) scale({s:.4f}) translate(-540 {-hy})', q) if s != 1 else q
    q = p('M-900 -900H2000V760H-900Z', SOMBRE)+''.join(motif(x+(75 if (y//150) % 2 else 0), y, '#12402f', .9) for y in range(-240, 760, 150) for x in range(-150, 1300, 150) if not (PX-90 < x+(75 if (y//150) % 2 else 0) < PX+PW+90 and y > PS-PH-90))
    q += p('M-900 700H2000V760H-900Z', '#0a231a')+p('M-900 760H2000V2400H-900Z', '#1a1416')+tr('M-900 760H2000', INK, 8)
    for i in range(-14, 15): q += tr(f'M{540+i*90} 764L{540+i*300} 2000', '#2c2226', 5)
    th = math.radians(100*ouv); ex = PX+PW*C(th); k = 1+.42*S(th); y0, y1 = hy+(PS-PH-hy)*k, hy+(PS-hy)*k; g0 = max(PX, min(PX+PW, ex)); d0 = PX+PW
    q += p(f'M{PX-26} {PS}V{PS-PH-26}H{d0+26}V{PS}Z', INK)+p(f'M{PX-16} {PS}V{PS-PH-16}H{d0+16}V{PS}Z', '#0b4a34')
    q += p(f'M{PX} {PS}V{PS-PH}H{d0}V{PS}Z', PAP); q = Z(q)
    if ouv > 0:                                              # la lumière du salon sur le plancher
        a = 540+(g0-540)*3.6; b = 540+(d0-540)*3.6; tri = f'M{g0:.1f} {PS}H{d0}L{b:.1f} {PS+520}L{b+(d0-540)*2.4:.0f} 2000H{a+(g0-540)*2.4:.0f}L{a:.1f} {PS+520}Z'
        q += Z(p(tri, OR)+clip(tri, ''.join(tr(f'M{540+i*47} {PS}L{540+i*300} 2000', ORF, 6) for i in range(-4, 5)))+clip(tri, sol_plus))
    if dedans: q += clip(f'M{540+(PX-540)*s:.1f} {hy+(PS-hy)*s:.1f}V{hy+(PS-PH-hy)*s:.1f}H{540+(d0-540)*s:.1f}V{hy+(PS-hy)*s:.1f}Z', dedans)
    r_ = lambda x, y: (540+(x-540)*.935, hy+(y-hy)*.935); a, b, c_ = r_(PX, PS-PH), r_(d0, PS-PH), r_(d0, PS)     # l'épaisseur du mur dans l'embrasure
    d = p(poly([(PX, PS-PH), (d0, PS-PH), b, a]), '#0b4a34')+p(poly([(d0, PS-PH), (d0, PS), (c_[0], PS), b]), '#1f9265')+fil([a, b, (c_[0], PS)], INK, 4)
    d += p(f'M{PX} {PS-12}H{d0}V{PS+3}H{PX}Z', '#ff9a63', op=round(1-rampe(.05, .45, ouv), 3))     # le jour sous la porte : toujours là, le battant ne monte ni ne descend
    d += P.battant3d(PX, 0, -100*ouv, PW, PH-9, 34, (540, hy), 953, PS-9, teinte('#0b4a34', VT, rampe(0, .30, ouv)), '#0b4a34', SOMBRE, 1, (80, 104, 496, 520), 308)[0]
    return q+Z(d)


def cam12(t):
    """Du ras du sol, contre la porte qui vient de claquer, jusqu'à la pièce entière."""
    k = douce(23.72, 24.62, t); z = zoom(4.6, 1, k); u = t-23.4667; a = 15*math.exp(-7*u)
    return f'translate({540+a*S(75*u):.1f} {mix(520, 760, k)+a*.7*S(61*u):.1f}) scale({z:.4f}) translate({-mix(531, 540, k):.1f} -760)'


# ------------------------------------------------------------ 13 : l'assiette
def tache(x, y, w, c):
    q = ''.join(el(x+w*a, y+w*b, w*d, w*d*.72, c) for a, b, d in ((0, 0, .72), (-.6, .22, .44), (.55, -.24, .48), (.34, .36, .40), (-.30, -.36, .34)))
    return q+''.join(el(x+w*a, y+w*b, w*.09+1, w*.08+1, '#0b1f18') for a, b in ((-.2, -.05), (.25, .1), (.05, .3), (-.55, .2), (.5, -.25), (.1, -.25)))


def repas(pourri):
    """Pain, fromage et feuille. La même chose, fraîche ou avariée."""
    a, b, c, d, e = ('#e8a35c', '#a8541f', OR, '#ffc49a', VT) if not pourri else ('#24553f', '#0f2c21', '#3f7d3c', '#6fae5a', '#4a3a26')
    q = p(poly(lissage([(-196, 14), (-206, -58), (-150, -112), (-70, -118), (-14, -70), (-20, 8), (-60, 34), (-150, 38)], 8)), b)+p(poly(lissage([(-178, 6), (-188, -56), (-142, -98), (-76, -102), (-34, -64), (-40, 2), (-70, 20), (-146, 22)], 8)), a)
    q += tr('M-150 -62Q-120 -76 -96 -66M-140 -24Q-104 -38 -72 -24', b, 6)
    q += p('M24 -26L196 -96L214 -28L40 34Z', c)+p('M24 -26L196 -96L150 -112L10 -52Z', d)+el(96, -22, 15, 11, b)+el(150, -56, 19, 13, b)+el(172, -20, 9, 7, b)+el(62, 2, 8, 6, b)
    q += p(poly(lissage([(-24, 66, 1), (28, 34), (96, 34), (146, 62, 1), (92, 84), (26, 88)], 8)), e)+tr('M-10 66L130 62', INK, 5)
    if pourri:
        r = random.Random(4)
        for x, y, w in ((-150, -70, 26), (-92, -30, 32), (-70, -80, 18), (70, -46, 22), (166, -46, 28), (118, -84, 15), (30, 58, 17), (-128, 4, 16)):
            q += tache(x, y, w, '#8fc47c')+''.join(el(x+r.uniform(-w, w), y+r.uniform(-w*.6, w*.6), 3.5, 3, '#0b1f18') for _ in range(5))
    return q


def mouche(x, y, k, t, a=0):
    b = S(95*t+x)
    return g(f'translate({x:.1f} {y:.1f}) rotate({a:.0f}) scale({k})', el(-8, -14-5*b, 20, 8, '#cfe6d6', op=.95)+el(8, -14+5*b, 20, 8, '#cfe6d6', op=.95)+el(0, 0, 19, 11, INK)+el(18, -1, 9, 8, INK)+el(21, -3, 3, 3, OR))


def assiette(x, y, k, a, bord_, t):
    """Vue de trois quarts. bord_ : le tracé de la zone éclairée ; dehors, tout est avarié."""
    def dessin_(o):
        b, c, l = ('#fdf5e2', SAB, VT) if o else ('#3a6a55', '#1d4433', '#0d2c21')
        d_, h_ = ('#b98f55', '#ffffff') if o else ('#12291f', '#4c7f68')
        s = el(16, 74, 318, 138, '#8f3515' if o else '#0e0b0c')+el(0, 54, 214, 122, d_)+el(0, 27, 312, 141, d_)+el(0, 14, 321, 142, c)+el(0, -9, 325, 143, h_)+el(0, -5, 320, 139, b)+f'<ellipse cx="0" cy="-9" rx="296" ry="126" fill="none" stroke="{l}" stroke-width="9"/>'+el(0, -6, 238, 97, d_)+el(0, 3, 236, 92, c)+el(0, 14, 224, 80, b)      # le creux : l'ombre du bord, puis le fond
        s += ''.join(el(272*C(u+a), -9+116*S(u+a), 9, 5, OR if o else '#6b2c14') for u in np.linspace(0, 2*math.pi, 13)[:-1])
        return g(f'translate({x:.1f} {y:.1f}) scale({k:.4f})', s+g('scale(1.06)', repas(not o)))
    return dessin_(False)+(clip(bord_, dessin_(True)) if bord_ else '')


def mouches(t):
    """Elles arrivent du bord du cadre, tournent sur l'assiette, et repartent quand la lumière s'en va."""
    q = ''
    if t > 25.5:
        for i, (d, r1, r2, w) in enumerate(((25.62, 210, 70, 3.1), (25.95, 150, 96, -2.6), (26.4, 260, 60, 2.2), (26.9, 110, 60, -3.4))):
            e = 1-sort(d, d+.6, t); v = w*t+i*1.7; f = _f(27.52+.03*i, 27.90+.03*i, t)**2
            if t > d and f < 1: q += mouche(540+r1*C(v)+(700*e+900*f)*(-1)**i, 1000+r2*S(v*1.3)-300*e-420*f+14*S(9*t+i), 1.15, t, 20*S(v))
    return q


def plan13(t, plat=1):
    ouv = 1.02*sort(24.02, 24.56, t)*(1-douce(26.02, 27.62, t))
    if ouv < .004: ouv = 0
    # Grete, dans la lumière ; l'assiette part de ses pieds et vient vers nous
    p_ = sort(24.72, 25.62, t); lache = rampe(24.62, 24.90, t); ch = rampe(25.2, 25.7, t)
    gx, gy = 556, PS-4; mx, my = mix(-104, -140, lache)*(1-.35*ch), mix(-392, -300, lache)-70*ch
    dedans = p(f'M0 -300H1100V{PS}H0Z', PAP)+''.join(motif(x+(37 if j % 2 else 0), y, '#ead9b4', .5) for j, y in enumerate(range(150, 700, 84)) for x in range(350, 760, 76))+p('M300 -300H800V250L300 420Z', '#d9bd86', op=.7)+p(f'M0 {PS-34}H1100V{PS}H0Z', '#fdf5e2')
    dedans += g(f'translate({gx} {gy}) scale(.66)', grete([(mx, my, -1), (mx+10, my+14, -1)], t=t))
    y = mix(PS-6, 1066, p_); s_ = (y-560)/506; x = mix(PX+PW/2, 540, p_)
    th = math.radians(100*ouv); g0 = max(PX, min(PX+PW, PX+PW*C(th))); d0 = PX+PW; ax = lambda u, yy: 540+(u-540)*(1+(yy-PS)*2.6/520)
    b_ = max(540+(PX+PW*C(th)+q_*S(th)-540)*953/(953-PW*S(th)+q_*C(th)) for q_ in (0, 34)); gb = min(d0, max(g0, b_))     # le bord libre du battant : l'assiette reste derrière lui
    clair = f'M{gb:.1f} {PS-300}V{PS}L{ax(g0, 1500):.1f} 1500H{ax(d0, 1500):.1f}L{d0} {PS}V{PS-300}Z' if ouv > 0 else ''
    s = face(ouv, dedans)
    if t < 24.62: s = g(cam12(t), s+(clip(clair, assiette(x, y, s_*.98, 1.1, clair, t)) if clair else ''))   # l'assiette est déjà à ses pieds quand la porte s'ouvre
    if t < 24.40:
        u = t-23.4667; r = random.Random(12)
        for i in range(34): x_, v, y_ = r.uniform(20, 1060), r.uniform(.5, 1.2), r.uniform(120, 300); yy = y_+u*300*v+150*u*u; s += el(x_+18*S(5*u+i), yy, 5, 4, SAB if t < 24.0 else SAB, op=round(max(0, 1-u*1.15), 2)) if u < .85 else ''
    if t < 24.72: s += '' if t < 24.5 else ''
    if t >= 24.62 and plat: s += assiette(x, y, s_*.98, 1.1*(1-p_), clair, t)
    if plat: s += mouches(t)
    z = 1+.035*_f(24.6, 27.7, t); return g(f'translate(540 {mix(760, 900, _f(24.6, 27, t)):.0f}) scale({z:.4f}) translate(-540 {-mix(760, 900, _f(24.6, 27, t)):.0f})', s)


# ------------------------------------------------------------ 14 et 15 : la chambre entière, le monde à l'envers
RW, RH = 2200, 1900; VX, VY = RW/2, RH/2; EL = 1260          # la chambre, à la profondeur où vit Gregor ; tout fuit vers son centre
FOND = .60; LAX, LAY = 1500, 420                            # le mur du fond ; la lampe
Q3 = lambda x, y, s: (VX+(x-VX)*s, VY+(y-VY)*s)              # un point de la pièce ; s : 1 = le plan de Gregor, plus petit = plus loin
PLAT, PLAT_K, PLAT_E = Q3(1580, RH, .90), .60, .36            # l'assiette de Grete, posée sur le plancher : place, échelle, écrasement
def bete(t, marche=0, k=1.):
    """Gregor au loin : une petite ombre posée sur sa surface, tournée vers la gauche."""
    q = ''; v = 7*S(2.2*t)*(1-marche)
    for i, (x, sg) in enumerate(((-50, -1), (-8, -1), (22, 1), (60, 1))):
        d = 15*S(17*t+i*2.2)*marche; q += fil([(x, -34), (x+sg*34+d*.6, -62-abs(d)*.3), (x+sg*52+d, 0)], INK, 9)
    q += L_([(-92, -34), (-70, -74-v*.4), (0, -100-v), (70, -78-v*.6), (100, -30, 1), (60, -14), (-60, -14)], INK)+el(-98, -42, 27, 24, INK)+tr('M-64 -58Q0 -92 76 -46', '#12402f', 5)
    for s_ in (0, 1): q += tr(f'M-112 -58Q-140 {-84-s_*14+4*S(3*t+s_):.0f} -168 {-78-s_*26+6*S(3*t+s_):.0f}', INK, 5)
    return g(f'scale({k})', q)


def gros(t, marche=0, peur=0):
    """Gregor, long comme son lit : une ombre, tournée vers la gauche, posée sur sa surface."""
    q = ''; v = 6*S(2.2*t)*(1-marche)
    def jambe(x, sg, ph, col=INK):
        w = S(13*t+ph)*marche; j = peur*14*S(31*t+ph); a = (-36-14*w+j, 78-14*w, 14-10*abs(w))
        return patte(x, -84-v*.4, a if sg > 0 else [180-u for u in a], .60, col)
    for x, sg, ph in ((-118, -1, 2.1), (10, 1, 4.2), (116, 1, 0.4)): q += jambe(x, sg, ph, '#0b3d2c')
    for x, sg, ph in ((-150, -1, 0), (-30, -1, 3.1), (84, 1, 1.6)): q += jambe(x, sg, ph)
    q += L_([(-158, -60), (-140, -142-v*.5), (-40, -190-v), (90, -178-v), (196, -110), (232, -50, 1), (120, -34), (-60, -36)], INK)
    q += L_([(-226, -58), (-222, -118), (-176, -146-v*.4), (-140, -132), (-134, -54), (-180, -42)], INK)+el(-236, -84, 36, 33, INK)
    q += tr(f'M-128 -148Q-20 {-184-v:.0f} 80 {-160-v:.0f}Q170 -134 214 -62', '#1c7a53', 7)+tr('M-124 -104Q20 -128 190 -66', '#12402f', 6)+tr(f'M-90 {-164-v:.0f}Q-40 {-178-v:.0f} 10 {-176-v:.0f}', PAP, 8)+tr('M-206 -118Q-188 -134 -164 -132', '#1c7a53', 6)
    for s_ in (0, 1): q += tr(f'M-258 -104Q-312 {-156-s_*24+8*S(3*t+s_):.0f} -362 {-138-s_*50+12*S(3*t+s_)+peur*16*S(40*t):.0f}', INK, 9)
    return q


@lru_cache(None)
def lit_cote():
    """Le lit du plan 1, de côté : la même couverture rayée."""
    q = p('M0 0V-330H26V0ZM600 0V-250H626V0Z', INK)+p('M20 -96H610V-52H20Z', INK)+p('M24 -176H604V-92H24Z', '#fdf5e2')+L_([(34, -176, 1), (40, -226), (150, -232), (170, -180, 1)], '#fdf5e2')+tr('M60 -204Q100 -216 140 -204', SAB, 5)
    B = [176+i*36 for i in range(13)]; cv = 'M176 -186Q300 -222 420 -204Q540 -200 612 -186V-40Q560 -28 500 -40Q420 -26 340 -40Q260 -26 176 -40Z'
    return q+p(cv, VT)+clip(cv, ''.join(p(f'M{x} -260H{x+18}V0H{x}Z', VF) for x in B))+p('M160 -196Q190 -206 214 -200V-38Q190 -30 160 -40Z', '#fdf5e2')


@lru_cache(None)
def piece():
    """Une vraie pièce, vue de l'intérieur : plancher orange, plafond clair, deux murs qui fuient, le mur du fond. Elle déborde toujours du cadre."""
    A, B = FOND, 3.4; pan = lambda P0, P1: poly([Q3(*P0, A), Q3(*P1, A), Q3(*P1, B), Q3(*P0, B)]); s = ''
    tl, tr_, bl, br = (0, 0), (RW, 0), (0, RH), (RW, RH)
    s += p(pan(tl, tr_), '#f0dcb4')+p(pan(bl, br), OR)+p(pan(tl, bl), VF)+p(pan(tr_, br), '#078a4c')
    for i in range(0, 12): x = RW*i/11; s += fil([Q3(x, RH, A), Q3(x, RH, B)], ORF, 6)+fil([Q3(x, 0, A), Q3(x, 0, B)], '#dcc391', 5)
    r = random.Random(6)
    for i in range(11):                                      # les bouts de lames
        for _ in range(3): s_ = r.uniform(.64, 2.2); s += fil([Q3(RW*i/11, RH, s_), Q3(RW*(i+1)/11, RH, s_)], ORF, 5)
    for d_ in range(-780, 800, 215):                          # le papier peint des deux murs, en perspective
        s_ = EL/(EL+d_)
        for j, y in enumerate(range(150, 1700, 230)):
            dd = d_+(107 if j % 2 else 0); s_ = EL/(EL+dd)
            if s_ < FOND+.03: continue
            for x, c, m in ((0, '#0a4a32', -1), (RW, '#0b7a48', 1)): X, Y = Q3(x, y, s_); k = s_*s_/EL*m; s += g(f'matrix({(x-VX)*k*1.35:.4f} {(y-VY)*k*1.35:.4f} 0 {s_*1.35:.4f} {X:.1f} {Y:.1f})', motif(0, 0, c))
    # le mur du fond, le jour en biais
    x0, y0 = Q3(0, 0, A); x1, y1 = Q3(RW, RH, A); cadre = f'M{x0:.0f} {y0:.0f}H{x1:.0f}V{y1:.0f}H{x0:.0f}Z'
    s += p(cadre, VT)+clip(cadre, ''.join(motif(x+(65 if j % 2 else 0), y, '#078a4c', .78) for j, y in enumerate(range(int(y0)+70, int(y1), 130)) for x in range(int(x0)+30, int(x1)+60, 130))+p(f'M{x0:.0f} {y0:.0f}H{x1:.0f}V{y0+170:.0f}L{x0:.0f} {y0+760:.0f}Z', VF, op=.55))
    # plinthes et corniches : elles dessinent la profondeur
    for x in (0, RW): s += p(poly([Q3(x, RH, A), Q3(x, RH, B), Q3(x, RH-84, B), Q3(x, RH-84, A)]), '#0a3d2a')+fil([Q3(x, RH-84, A), Q3(x, RH-84, B)], INK, 5)+p(poly([Q3(x, 0, A), Q3(x, 0, B), Q3(x, 46, B), Q3(x, 46, A)]), '#fdf5e2')+fil([Q3(x, 46, A), Q3(x, 46, B)], INK, 5)
    s += p(f'M{x0:.0f} {y1-52:.0f}H{x1:.0f}V{y1:.0f}H{x0:.0f}Z', '#0a3d2a')+tr(f'M{x0:.0f} {y1-52:.0f}H{x1:.0f}', INK, 5)+p(f'M{x0:.0f} {y0:.0f}H{x1:.0f}V{y0+28:.0f}H{x0:.0f}Z', '#fdf5e2')+tr(f'M{x0:.0f} {y0+28:.0f}H{x1:.0f}', INK, 5)
    for u in (tl, tr_, bl, br): s += fil([Q3(*u, A), Q3(*u, B)], INK, 8)
    s += tr(cadre, INK, 8)
    # le soir entre par la fenêtre et se pose sur le plancher
    q = lambda x, s_: Q3(x, RH, s_)
    s += p(poly([q(830, .70), q(1180, .70), q(1290, 1.16), q(860, 1.16)]), '#ff9a63')+fil([q(1000, .70), q(1068, 1.16)], OR, 16)+fil([q(844, .89), q(1226, .89)], OR, 14)
    # la fenêtre : Prague sous un ciel orange
    f_ = p('M536 520H840V1010H536Z', INK)+p('M552 536H824V994H552Z', OR)+el(742, 700, 62, 62, PAP)
    f_ += clip('M552 536H824V994H552Z', p('M552 900l30 -40l24 30v-60l22 -46l22 46v40l40 -34l34 34v-80l18 -60l18 60v70l36 -30l34 40V1000H552Z', VF)+''.join(p(f'M{x} {y}h9v13h-9Z', '#ffc49a') for x, y in ((600, 930), (640, 950), (700, 930), (768, 950), (668, 912), (800, 934))))
    f_ += tr('M688 536V994M552 740H824', INK, 12)+p('M516 1004H860V1028H516Z', '#fdf5e2')+tr('M516 1028H860', INK, 6)
    s += g(f'translate({FEN[0]} {FEN[1]}) scale({FEN[2]}) translate(-536 -520)', f_)
    # le cadre : la dame au manchon n'est qu'une forme
    s += g('translate(1330 690) scale(.86) translate(-1130 -640)', p('M1130 640H1330V900H1130Z', INK)+p('M1144 654H1316V886H1144Z', OR)+p('M1162 672H1298V868H1162Z', PAP)+el(1230, 742, 30, 34, INK)+p('M1180 868Q1186 790 1230 784Q1274 790 1280 868Z', INK)+p('M1192 722Q1230 676 1268 722Z', ORF))
    # la commode, la cruche ; le lit
    s += el(590, 1560, 150, 12, '#8f3515')+g('translate(470 1556)', p('M0 0V-218H232V0H212V-22H20V0Z', INK)+p('M10 -190H222V-30H10Z', '#7a2d12')+tr('M10 -136H222M10 -84H222', INK, 6)+''.join(el(x, y, 7, 7, '#ffb184') for x in (70, 162) for y in (-163, -110, -57))+p('M-10 -232H242V-212H-10Z', INK)+p('M52 -234Q34 -286 62 -306L58 -326H96L92 -306Q120 -286 104 -234Z', '#fdf5e2')+tr('M102 -300Q134 -290 106 -256', '#fdf5e2', 7)+p('M136 -234Q140 -262 128 -270H212Q200 -262 202 -234Z', VT))
    x, y = Q3(RW, RH, .74); s += el(1510, y+4, 300, 16, '#8f3515')+g(f'translate(1240 {y:.0f}) scale(.88)', lit_cote())
    return s


FEN = (770, 610, .94)                                        # la fenêtre : coin haut gauche, échelle
LUNE = (FEN[0]+FEN[2]*(742-536), FEN[1]+FEN[2]*(692-520))
OUV14 = (30.72, 31.92)                                       # la porte s'ouvre : quelqu'un vient
PZ, PL, PHT, EP14 = 560, 400, 880, 44                        # le fond de la baie, la largeur, la hauteur et l'épaisseur de la porte
def baie14():
    a, b = EL/(EL+PZ), EL/(EL+PZ-PL); return [Q3(0, RH, a), Q3(0, RH-PHT, a), Q3(0, RH-PHT, b), Q3(0, RH, b)]


def porte14(t):
    """La porte de la chambre, dans le mur de gauche : gonds à gauche, serrure à droite quand on lui fait face, comme aux plans 13, 18 et 22.
    Fermée, elle est au ras du mur : son épaisseur reste cachée dedans. Elle s'ouvre vers nous et se rabat contre le mur."""
    o = douce(*OUV14, t); a, b = EL/(EL+PZ), EL/(EL+PZ-PL); V = baie14(); c1, c2 = EL/(EL+PZ+36), EL/(EL+PZ-PL-36); s = ''
    if o > 0:                                                # la nappe de lumière grandit avec l'ouverture
        f = S(math.radians(90*min(1, o*1.15))); s += p(poly([Q3(0, RH, a), Q3(0, RH, b), Q3(680*f, RH, mix(b, 1.12, f)), Q3(520*f, RH, mix(a, .86, f))]), '#ffd9b0')
    s += p(poly([Q3(0, RH, c1), Q3(0, RH-PHT-36, c1), Q3(0, RH-PHT-36, c2), Q3(0, RH, c2)]), INK)+p(poly([Q3(0, RH, c1+.005), Q3(0, RH-PHT-27, c1+.005), Q3(0, RH-PHT-27, c2-.008), Q3(0, RH, c2-.008)]), '#0b4a34')      # le même cadre vert qu'au 13
    s += p(poly(V), PAP)
    e = lambda y, s_: Q3(-90, y, s_); s += p(poly([V[0], V[1], e(RH-PHT, a), e(RH, a)]), '#1f9265')+clip(poly(V), p(poly([V[1], V[2], e(RH-PHT, b), e(RH-PHT, a)]), '#0b4a34'))+clip(poly(V), fil([e(RH, a), e(RH-PHT, a), e(RH-PHT, b)], INK, 4))     # l'épaisseur du mur
    s += tr(poly(V), INK, 6)
    phi = 90-172*o; A = math.radians(phi); bat = P.battant3d(0, PZ-PL, phi, PL, PHT, EP14, (VX, VY), EL, RH, VT, '#0b6b46', VF, 1)[0]
    # ce qui est dans l'épaisseur du mur ne se voit que par la baie ; ce qui est entré dans la pièce se voit en entier
    X_ = lambda u, q: u*C(A)-q*S(A); vus = [poly(V)]; coins = ((0, 0), (PL, 0), (PL, EP14), (0, EP14))
    for (u0, q0), (u1, q1) in zip(coins, coins[1:]+coins[:1]):
        x0, x1 = X_(u0, q0), X_(u1, q1)
        if max(x0, x1) <= .5: continue
        f0, f1 = (0 if x0 >= 0 else x0/(x0-x1)), (1 if x1 >= 0 else x0/(x0-x1))
        def pt(f, y): u, q = mix(u0, u1, f), mix(q0, q1, f); return Q3(X_(u, q), y, EL/(EL+PZ-PL+u*S(A)+q*C(A)))
        F_ = [pt(f0, RH-PHT), pt(f1, RH-PHT), pt(f1, RH), pt(f0, RH)]; aire = sum(m[0]*n[1]-n[0]*m[1] for m, n in zip(F_, F_[1:]+F_[:1])); v = F_ if aire > 0 else F_[::-1]
        vus.append(poly(v))
    aV = sum(m[0]*n[1]-n[0]*m[1] for m, n in zip(V, V[1:]+V[:1])); vus[0] = poly(V if aV > 0 else V[::-1])
    return s, clip(''.join(vus), bat), o


RC = 430                                                    # il coupe les angles : son corps est trop long pour s'y plier
X0 = 1130                                                   # d'où il part, à côté de l'assiette
LG = [X0-RC, RC*math.pi/2, RH-2*RC, RC*math.pi/2, 430]; TL = sum(LG); XPL = RC+LG[4]
MONTE = (28.12, 30.72)
def chemin14(t):
    """Sa position et son inclinaison : plancher, mur de gauche, plafond."""
    d = 180*rampe(28.05, 28.5, t)+(TL-180)*mix(rampe(*MONTE, t), _f(*MONTE, t), .55*S(math.pi*_f(*MONTE, t))**.5); e = d   # vitesse presque égale : la pièce roule sans à-coup
    if e < LG[0]: return d, X0-e, RH, 0
    e -= LG[0]
    if e < LG[1]: a = e/RC; return d, RC-RC*S(a), RH-RC+RC*C(a), math.degrees(a)
    e -= LG[1]
    if e < LG[2]: return d, 0, RH-RC-e, 90
    e -= LG[2]
    if e < LG[3]: a = e/RC; return d, RC-RC*C(a), RC-RC*S(a), 90+math.degrees(a)
    return d, RC+e-LG[3], 0, 180


def traces(d):
    """Sa trace collante, posée sur le plancher, le mur, puis le plafond."""
    q = ''; m = LG[1]/2; K = np.cumsum([0, LG[0]+m, LG[2]+2*m, LG[4]+m]); D_ = np.cumsum([0, X0, RH, XPL])
    for j in range(int(d//62)):
        e = float(np.interp(j*62, K, D_))
        if j*62 > d-250: break
        s_ = 1.03+.045*(j % 2)
        if e < X0: X, Y = Q3(X0-e, RH, s_); u = (13, 6)
        elif e < X0+RH: X, Y = Q3(0, RH-(e-X0), s_); u = (6, 13)
        else: X, Y = Q3(e-X0-RH, 0, s_); u = (13, 6)
        q += el(round(X, 1), round(Y, 1), *u, '#fdf5e2' if e < X0+RH else VT)
    return q


def lampe14(t): return 5*S(2.3*t)+13*S(8*(t-32.44))*math.exp(-1.3*(t-32.44))*(t > 32.44)


# le père, dans la même pièce ; il entre la tête en bas, puisqu'on est au plafond avec Gregor
JETS = (32.24, 33.62, 34.02, 34.44); FPX, FPK = 600, .80
GXF = 1120                                                   # Gregor, tombé sur le plancher
def bras15(t):
    lv = 1
    for i, u in enumerate(JETS): lv = min(lv, 1-_f(u-.10, u+.03, t)**1.6) if t < u+.07 else (rampe(u+.07, u+.26, t) if i < 3 else 0)
    return lv
def main15(t):
    lv = bras15(t); m = main_pere(lv, -188)[1]; pen = math.radians(mix(-9, 6, lv)); x, y = m[0], m[1]+400
    return FPX-FPK*(x*C(pen)-y*S(pen)), RH+4+FPK*(x*S(pen)+y*C(pen)-400)
def dos_vise(): return GXF+30, RH-196


def compotier(t):
    """Le père vient avec le compotier : ses pommes sortent de là, une par une. Coordonnées du père."""
    n = 3-sum(t > u+.07 for u in JETS[:3]); co = pli((14, -690), (-196, -520), 176, 170, -1)
    q = L1.membre([(14, -690), co, (-196, -520)], (50, 40, 27))+tr(f'M{co[0]-20:.0f} {co[1]+30:.0f}L-170 -492', '#5a464b', 5)
    for x, y, a in ((-326, -596, 24), (-222, -592, -8), (-280, -664, -20))[:n]: q += g(f'translate({x} {y}) scale(-1 1)', pomme(0, 0, 57, a, cerne=14))
    q += p('M-398 -592H-150Q-160 -486 -240 -478H-308Q-388 -486 -398 -592Z', INK)+p('M-386 -582H-162Q-174 -496 -244 -490H-304Q-374 -496 -386 -582Z', '#fdf5e2')+p('M-378 -552H-170L-178 -530H-370Z', VT)
    return q+el(-206, -486, 30, 17, PAP)+tr('M-226 -484L-216 -474M-206 -486L-198 -474', INK, 4)


def pommes15(t):
    """Chaque pomme part de la main ; la première touche le plafond, deux tapent le sol, la dernière est pour son dos."""
    q = ''; x0 = lambda u: main15(u)
    S0 = RH-45; B = ((XPL+150, 60, .22, -150), (960, S0, .26, -120), (1330, S0, .30, -190), dos_vise()+(.62, -250))
    for i, (u, (bx, by, d, h)) in enumerate(zip(JETS, B)):
        if t < u: continue
        a = main15(u); f = (t-u)/d
        if f <= 1: X, Y = mix(a[0], bx, f), mix(a[1], by, f)+h*S(math.pi*f)*(i > 0)
        else:
            v = t-u-d
            if i == 0: X, Y = bx+210*v, by+150*v+1500*v*v
            else: X, Y = bx+(560 if i == 2 else -190)*v, by-abs(210*S(6.2*v))*math.exp(-2.2*v)
            if Y > S0: Y = S0-abs(110*S(8*(v-.95)))*math.exp(-3*(v-.95))
        if i == 3: continue                                  # la dernière se dessine à l'écran : voir vol()
        if X < RW-60: q += (el(X, RH, 44, 9, '#8f3515', op=.8) if Y > 1500 else '')+pomme(X, Y, 46, 420*(t-u), cerne=14)
    return q


Z14, ZF = .47, .74; VUE = (850, 1262)                       # l'échelle quand il se promène, puis face au père ; le centre de cette dernière vue
def cam15(t):
    """(angle, échelle, point visé, place à l'écran). La pièce roule autour de lui comme une boîte posée au sol ; lui reste en bas, et traverse un peu le cadre."""
    d, x, y, phi = chemin14(t); z = Z14*zoom(1.5, 1, sort(27.92, 28.5, t))*(1+.05*_f(30.4, 32.4, t)); place = lambda z, x, y, phi: 540+.55*z*((x-VX)*C(math.radians(phi))+(y-VY)*S(math.radians(phi)))
    if t < 32.46: return -phi, z, (x, y), (place(z, x, y, phi), mix(1090, 1050, rampe(28.3, 30.2, t)))
    c = _f(32.46, 32.98, t); G = (mix(XPL, GXF, c), RH*c*c); r_ = douce(32.46, 33.04, t)
    ang, z, F, E_ = -180-180*r_, mix(z, ZF, r_), G, (mix(place(z, XPL, 0, 180), 540+ZF*(GXF-VUE[0]), r_), mix(1050, 640+ZF*(RH-VUE[1]), r_))
    if t > 33.04: z = ZF*(1+.05*_f(33.04, 34.44, t)); F = VUE; E_ = (540, 640)
    if t > JETS[3]:                                          # on part avec la dernière pomme ; la lune, derrière elle, grandit et devient le ciel du 16
        f = _f(JETS[3], 35.30, t); k = f*f*(3-2*f); h = rampe(0, .6, f); z1 = ZF*1.05
        z = zoom(z1, 23/FEN[2], k); F = LUNE; E_ = (mix(540+z1*(LUNE[0]-VUE[0]), 560, h), mix(640+z1*(LUNE[1]-VUE[1]), 520, h))
    return ang, z, F, E_


def ecran14(t, X, Y):
    """Où tombe à l'écran un point de la chambre."""
    a, z, F, E_ = cam15(t); a = math.radians(a); u, v = X-F[0], Y-F[1]; return E_[0]+z*(u*C(a)-v*S(a)), E_[1]+z*(u*S(a)+v*C(a))


CERNE = 12                                                  # le même trait autour de la pomme, de la main du père à la pourriture
PLANTE = 35.68                                              # « plante »
def vol(t):
    """15 → 16 : la dernière pomme, à l'écran. Elle grossit une seule fois, tourne d'un tour, flotte, puis tombe. (x, y, rayon, angle, cerne)"""
    f = _f(JETS[3], 35.34, t); k = sort(0, 1, f); a = main15(JETS[3]); x0, y0 = ecran14(JETS[3], *a)
    y = mix(y0, 318, rampe(0, 1, f))-70*S(math.pi*f)*(1-f); c = _f(35.44, PLANTE, t)
    return mix(x0, CXA, k), mix(y, CYA-14, c*c), zoom(46*ZF*1.05, RA, rampe(0, 1, f)), mix(-20, 374, sort(0, 1, _f(JETS[3], 35.6, t))), mix(14, CERNE, k)


def suite16(t):
    """La pomme et la carapace qui monte à sa rencontre ; la carapace est devant, la pomme s'y enfonce."""
    x, y, r, a, c = vol(t); m = 1-sort(34.94, 35.52, t)
    return pomme(x, y, r, a, 0, cerne=c)+(g(f'translate(0 {900*m+13*S(2.6*t):.1f})', dos(t)) if m < 1 else '')


def plan14(t):
    """14 et 15 : une seule pièce, une seule caméra, du calme au plafond jusqu'aux pommes."""
    d, x, y, phi = chemin14(t); mar = 1-rampe(30.45, 30.78, t); ang, z, F, E_ = cam15(t); peur = 0
    if t > 32.46: c = _f(32.46, 32.98, t); x, y = mix(XPL, GXF, c), RH*c*c; phi = -ang; peur = rampe(32.46, 32.6, t)
    im = t-32.98; tasse = 1-.20*math.exp(-9*im)*C(22*im) if im > 0 else 1
    if t > 33.0: x += sum(26*rampe(u+.24, u+.40, t) for u in JETS[1:3])
    bas, bat, o14 = porte14(t); s = piece()+bas; pere_ = ''
    if t > ENTRE[0]:                                         # le père passe la porte et vient à la hauteur de Gregor
        e = _f(*ENTRE, t); e = 1-(1-e)**1.6; k = mix(EL/(EL+PZ-PL*.52), 1, rampe(.25, 1, e)); px, py = Q3(mix(-330, FPX, e), RH, k); M = main15(t); lib = [u for u in JETS if t >= u]
        q = el(FPX, RH+6, 196, 15, '#8f3515')+g(f'translate({FPX} {RH+4}) scale({-FPK} {FPK})', pere_pose(bras15(t), 0, lambda m: compotier(t), -188, 2*math.pi*1.3*e if e < 1 else None))
        if not lib: q += pomme(M[0]+4, M[1]-26, 46, -20, cerne=14)
        elif lib[-1] != JETS[3] and t > lib[-1]+.07: q += pomme(M[0]+4, M[1]-26, 46, -20, cerne=14)
        pere_ = g(f'translate({px:.1f} {py:.1f}) scale({k:.4f}) translate({-FPX} {-RH})', q)
        if e < 1:                                            # tant qu'il n'a pas franchi le seuil, on ne le voit que par la baie
            V = baie14(); X_ = V[3][0]; pere_ = clip(poly(V)+f'M{X_:.1f} -900H5000V5000H{X_:.1f}Z', pere_)
    if t >= 28.46: s += g(f'translate({PLAT[0]:.1f} {PLAT[1]:.1f}) scale({PLAT_K} {PLAT_K*PLAT_E:.4f})', assiette(0, 0, 1, 0, '', t))   # elle reste là : elle ne disparaît jamais du 14 au 15
    s += traces(d)+(bat+pere_ if o14 > .86 else pere_+bat)+el(LAX, Q3(LAX, 0, .8)[1], 34, 12, '#c2a467')+el(LAX, Q3(LAX, 0, .8)[1], 20, 7, INK)+lampe(LAX, Q3(LAX, 0, .8)[1], LAY-Q3(LAX, 0, .8)[1]-58, lampe14(t))
    if y > RH-100 and t > 32.9: s += el(x, RH+6, 250, 16, '#8f3515')
    om = '#8f3515' if phi % 360 < 45 or t > 32.8 else '#072a1d' if phi < 135 else '#c2a467'
    s += g(f'translate({x:.1f} {y:.1f}) rotate({phi:.1f}) scale({2-tasse:.3f} {tasse:.3f})', (el(0, 5, 232, 15, om) if t < 32.47 else '')+gros(t, mar if t < 32.4 else .5*peur, peur))
    if t > ENTRE[0]: s += pommes15(t)
    sec = amorti(t-32.98, 12, 9, 46)+sum(amorti(t-u-e, 6, 13, 52) for u, e in ((32.24, .22), (33.62, .26), (34.02, .30)))
    return g(f'translate({E_[0]:.1f} {E_[1]+sec:.1f}) rotate({ang:.2f}) scale({z:.4f}) translate({-F[0]:.1f} {-F[1]:.1f})', s)+(suite16(t) if t >= JETS[3] else '')


ENTRE = (31.42, 32.16)
def passage13(t):
    """13 → 14 : dans le noir il ne reste que l'assiette ; elle s'éloigne, se met de profil, et la chambre se rallume autour d'elle."""
    k = rampe(27.72, 28.22, t); n = 1-rampe(27.98, 28.44, t); z = cam15(t)[1]; px, py = ecran14(t, *PLAT)
    s = plan14(t) if t > 27.94 else plan13(t, 0)
    if t > 27.94: s += p('M-10 -10H1100V1400H-10Z', '#0f1a16', op=round(n, 3)) if n > 0 else ''
    else: s += p('M-10 -10H1100V1400H-10Z', '#0f1a16', op=round(rampe(27.72, 27.94, t), 3))
    X, Y = mix(540, px, k), mix(900+166*1.035, py, k)
    q = g(f'scale(1 {mix(1, PLAT_E, k):.3f})', assiette(0, 0, 1, 0, '', t)); return s+g(f'translate({X:.1f} {Y:.1f}) scale({mix(.98*1.035, PLAT_K*z, k):.4f})', q)+g('translate(540 900) scale(1.035) translate(-540 -900)', mouches(t))


# ------------------------------------------------------------ 15 : les pommes
def pomme(x, y, r, a=0, e=0, tige=1, feuille=1, cerne=0):
    """e : 0 = fraîche, 1 = pourrie. Rayon r."""
    P0 = [(0, -78), (-40, -98), (-88, -74), (-104, -14), (-90, 46), (-46, 94), (0, 93), (46, 94), (90, 46), (104, -14), (88, -74), (40, -98)]
    P1 = [(0, -58), (-44, -70), (-86, -56), (-96, -4), (-90, 44), (-34, 74), (4, 82), (30, 72), (72, 62), (102, 6), (78, -48), (34, -78)]
    P_ = [(mix(u[0], v[0], e), mix(u[1], v[1], e)) for u, v in zip(P0, P1)]; c = teinte(OR, '#7a3316', min(1, e*2)) if e < .5 else teinte('#7a3316', '#2a1a17', e*2-1); d = teinte(ORF, '#1c1214', e); ct = poly(lissage(P_, 9))
    q = (tr(ct, INK, cerne) if cerne else '')+p(ct, c)+clip(ct, p('M110 -110Q60 10 -70 110H120Z', d))+(tr('M-74 -28Q-70 -60 -42 -72', PAP, 10, op=round(max(0, 1-e*2.2), 2)) if e < .45 else '')
    if e > .12:
        for i, (u, v, w) in enumerate(((-40, 10, 30), (34, -26, 24), (12, 48, 27), (-62, -40, 16), (62, 18, 17))):
            f = min(1, max(0, (e-.12-.09*i)*3.2)); q += clip(ct, tache(u, v, w*1.15*f, '#2f8f5b')) if f > 0 else ''
    q += tr('M-36 -84Q0 -58 36 -84', d, 7)
    if tige: q += tr(f'M0 -70Q{4+8*e:.0f} -106 {14+14*e:.0f} {-134+16*e:.0f}', INK, 11)
    if feuille: q += g(f'translate(8 -112) rotate({-24+118*e:.0f})', p('M0 0Q34 -40 84 -22Q56 20 0 0Z', teinte(VT, '#4a3a26', min(1, e*1.5)))+tr('M4 -1L66 -16', teinte(VF, INK, e), 5))
    return g(f'translate({x:.1f} {y:.1f}) rotate({a:.1f}) scale({r/100:.4f})', q)


# ------------------------------------------------------------ 16 et 17 : la colline et le soleil
CXA, CYA, RA = 612, 560, 186
def dos(t):
    """La carapace, en très gros plan : deux élytres sombres, fines stries, la fente au milieu."""
    f = lambda u, y: 612+u*930*math.sqrt(max(0, 1-((y-1560)/1010)**2)); Y = np.linspace(551, 1420, 50); q = ''
    q += p(poly([(f(-1, y), y) for y in Y]+[(f(1, y), y) for y in Y[::-1]]), VF)
    q += p(poly([(f(-1, y), y) for y in Y]+[(f(-.60, y), y) for y in Y[::-1]]), VT)+p(poly([(f(.62, y), y) for y in Y]+[(f(1, y), y) for y in Y[::-1]]), NUIT)
    for u in (-.84, -.60, -.42, -.26, -.12, .12, .26, .42, .62, .82): q += fil([(f(u, y), y) for y in Y[2:]], NUIT if u < .5 else '#081d16', 7)
    q += p(poly([(612-4-34*((y-551)/870)**1.3, y) for y in Y]+[(612+4+34*((y-551)/870)**1.3, y) for y in Y[::-1]]), INK)
    q += p(poly([(f(-.52, y), y) for y in Y[8:30]]+[(f(-.52+.055*S(math.pi*(i/21)), y), y) for i, y in list(enumerate(Y[8:30]))[::-1]]), PAP)
    return q+fil([(f(-1, y), y) for y in Y[::-1]]+[(f(1, y), y) for y in Y], INK, 11)


def plan1617(t):
    jours = [(37.0, 37.9), (37.9, 38.8), (38.8, 39.7)]; nuit = 0
    for i, (a, b) in enumerate(jours): nuit = max(nuit, S(math.pi*_f(a+.25, b+.05, t))**2*.0)
    e = _f(36.96, 39.9, t); e = (rampe(0, .28, e)*.30+rampe(.30, .62, e)*.35+rampe(.62, 1, e)*.35)
    im = t-PLANTE; choc = amorti(im, 1, 7, 34) if im > 0 else 0
    ciel = teinte(PAP, teinte('#ffb184', OR, rampe(37.2, 38.6, t)), rampe(36.6, 38.2, t)) if t < 38.8 else teinte(OR, '#5c200c', rampe(38.8, 39.9, t))
    s = fond(ciel)
    for i, (a, b) in enumerate(jours):                       # le jour passe par la fenêtre, trois fois
        u = _f(a, b, t)
        if 0 < u < 1: x = mix(-900, 1500, u); s += p(f'M{x:.0f} -10H{x+430:.0f}L{x+130:.0f} 1400H{x-300:.0f}Z', '#fdf5e2', op=.75)
    if im < 0: return s+suite16(t)
    ciel_ = s; s = ''
    r = RA*(1+.05*choc); x, y = CXA, CYA-14+26*e+10*choc; ap = pomme(x, y, r, 14+5*choc+16*e, e, cerne=CERNE)
    d = dos(t); bx = 0
    s2 = g(f'translate(0 {22*choc+13*S(2.6*t):.1f})', d)
    s += ap+s2                                           # à moitié enfoncée : la carapace passe devant
    k = sort(PLANTE, 35.90, t)
    for P_ in ([(612, 560), (560, 616), (590, 670), (516, 742), (540, 800), (470, 880)], [(630, 560), (700, 624), (676, 682), (760, 752), (742, 812), (820, 884)], [(612, 566), (628, 640), (604, 690), (632, 756)]):
        n = 2+int(k*(len(P_)-1.01)); Q = P_[:max(2, n)]; w = [max(3, 26*(1-i/len(P_))) for i in range(len(Q))]
        s += g(f'translate(0 {22*choc+13*S(2.6*t):.1f})', ''.join(tr(f'M{a[0]} {a[1]}L{b[0]} {b[1]}', INK, c) for a, b, c in zip(Q, Q[1:], w)))
    if t > 37.9:
        for i in range(3): u = 2.4*t*(1 if i % 2 else -1)+2*i; e_ = 1-sort(37.9+.4*i, 38.7+.4*i, t); s += mouche(CXA+(230+30*i)*C(u)+900*e_*(-1)**i, CYA-60+(90+16*i)*S(1.3*u)-260*e_, 1.1, t) if e_ < 1 and t < 40.25 else ''   # elles arrivent de dehors
    z = 1+.05*_f(35.68, 40.2, t); Z = lambda q, y=0: g(f'translate(612 {560+y:.1f}) scale({z:.4f}) translate(-612 -560)', q)
    if t < NUIT17[0]: return Z(ciel_+s)
    # la nuit balaie l'image comme les jours avant elle ; le ciel était le mur de la chambre. Puis la caméra se relève.
    n, k = _f(*NUIT17, t), douce(40.02, LEVE, t); x = mix(-60, 1480, n); b = s
    for a, c in ((VF, '#0a3f2c'), (VT, '#0c6040'), (NUIT, '#06150f'), (PAP, '#7fa08d'), ('#2f8f5b', '#1f6b45')): b = b.replace(a, c)
    nuit_ = g(f'translate(0 {500*(1-k):.1f})', plan18(t))+Z(b, 1120*k)
    return nuit_ if n >= 1 else Z(ciel_+s)+clip(f'M-400 -10H{x:.0f}L{x-300:.0f} 1400H-400Z', nuit_)


NUIT17 = (39.52, 40.10); LEVE = 40.86


# ------------------------------------------------------------ 18 : le violon
ARCHET = 2*math.pi/1.05
def violon(k=1):
    """Petit violon tenu, manche vers la gauche. Origine : le menton."""
    return g(f'scale({k})', p(poly(lissage([(4, 0), (-6, -26), (-34, -30), (-54, -17), (-74, -17), (-98, -25), (-118, -14), (-122, 0), (-118, 14), (-98, 25), (-74, 17), (-54, 17), (-34, 30), (-6, 26)], 7)), INK)+p(poly(lissage([(-2, 0), (-10, -20), (-34, -23), (-54, -11), (-74, -11), (-98, -18), (-111, -10), (-115, 0), (-111, 10), (-98, 18), (-74, 11), (-54, 11), (-34, 23), (-10, 20)], 7)), OR)+tr('M-84 0H-206', INK, 9)+tr('M-206 0q-14 -2 -12 -12', INK, 9)+tr('M-40 -3H-190', PAP, 2.5))


def notes(t):
    """Des notes s'échappent du violon, une par temps, montent et se balancent."""
    q = ''
    for i in range(13):
        t0 = 41.25+.37*i; u = (t-t0)/1.75
        if not 0 < u < 1: continue
        x, y = -128-120*u-64*S(i*2.4)*(.4+u)+(12+12*u)*S(4*t+i), -672-400*u; k = sort(0, .18, u)*(1-rampe(.78, 1, u))*(1+.18*(i % 3)); c = (INK, OR, INK, VT)[i % 4]
        d = el(0, 0, 21, 15, c)+tr('M18 -4V-82', c, 7)
        d += (tr('M18 -80Q48 -66 44 -34', c, 8) if i % 3 else el(62, -8, 21, 15, c)+tr('M80 -12V-90', c, 7)+p('M15 -86L83 -94V-74L15 -66Z', c))
        q += g(f'translate({x:.1f} {y:.1f}) rotate({12*S(3*t+i*1.3):.1f}) scale({k:.3f})', d)
    return q


def joueuse(t):
    u = S(ARCHET*(t-40.9)); vio = (-34, -566); a = -8
    A = math.radians(a); pt = lambda x, y: (vio[0]+x*C(A)-y*S(A), vio[1]+x*S(A)+y*C(A)); cd = pt(-66, -6); av = math.radians(-112+5*u)
    main = (cd[0]-(-46+58*u)*C(av)*-1-0, cd[1]-(-46+58*u)*S(av)*-1)
    f = 96+58*u; mn = (cd[0]-f*C(av), cd[1]-f*S(av)); bt = (mn[0]+260*C(av), mn[1]+260*S(av)); gm = pt(-176, 12)
    s = notes(t)+grete([(gm[0], gm[1], -1)], t=t, bat=1.2)+g(f'translate({vio[0]} {vio[1]}) rotate({a})', violon())
    s += tr(f'M{mn[0]:.1f} {mn[1]:.1f}L{bt[0]:.1f} {bt[1]:.1f}', INK, 8)+tr(f'M{mn[0]+7:.1f} {mn[1]+3:.1f}L{bt[0]+4:.1f} {bt[1]+2:.1f}', PAP, 3)
    ep = (-2, -530); co = pli(ep, mn, 118, 112, -1); return g(f'rotate({1.6*u:.2f} 0 -300)', s+membre([ep, co, mn], (19, 15, 10))+el(*mn, 13, 13, PAP))


LARG = 1200
def glisse(t): return douce(45.12, 45.76, t)
def passage18(t):
    """18 → 19 : le même mur ; la caméra glisse vers ceux qui écoutaient, derrière le pilier."""
    k = LARG*glisse(t); pil = p('M1086 -10H1184V1400H1086Z', INK)+p('M1095 -10H1175V1400H1095Z', '#fdf5e2')+p('M1147 -10H1175V1400H1147Z', '#d9bd86')
    return g(f'translate({-k:.1f} 0)', plan18(t)+g(f'translate({LARG} 0)', clip('M-60 -10H1500V1400H-60Z', plan19(t)))+pil)


def plan18(t):
    """Le parquet est un manche de violon : quatre cordes de lumière vont d'elle à nous."""
    ouv = .012+1.0*douce(40.56, 41.42, t); m = .80*douce(43.0, 45.1, t)+.05*_f(41, 43, t); s_ = 1/(1-m); hy = 560
    f = lambda G: 1/(1+G-m); sg, sm = f(.5), f(1.05); gy = hy+200*sg; gx = 540+mix(-6, 10, m)*sg
    d = p('M-900 -900H2000V2400H-900Z', PAP); ym = hy+200*sm
    for j, y in enumerate(range(-6, 4)):
        for x in range(-9, 10): d += motif(540+(x*150+(75 if y % 2 else 0))*sm, ym-60*sm+(y-3)*150*sm, '#ead9b4', .9*sm)
    d += p(f'M-900 -900H2000V{ym-560*sm:.0f}L-900 {ym-120*sm:.0f}Z', '#d9bd86', op=.7)+p(f'M-900 {ym-60*sm:.0f}H2000V{ym:.0f}H-900Z', '#fdf5e2')+tr(f'M-900 {ym-60*sm:.0f}H2000', '#d9bd86', 5)
    d += p(f'M-900 {ym:.0f}H2000V2400H-900Z', OR)+tr(f'M-900 {ym:.0f}H2000', INK, 7)+el(gx, gy+3, 130*sg*.66, 11*sg, '#8f3515')
    tendu = max(.02, rampe(41.15, 41.85, t))                  # les cordes se tendent, d'elle jusqu'à nous
    vib = lambda x0, x1, ph: [(mix(gx+x0*sg, 540+x1, h**1.5)+9*S(math.pi*h)*S(2*math.pi*3*h)*S(38*t+ph)*abs(C(ARCHET*(t-40.9)))*(.4+h), mix(gy+4, 1420, h)) for h in np.linspace(0, tendu, 40)]
    cordes = ''.join(fil(vib(x0, x1, i), INK, 11)+fil(vib(x0, x1, i), PAP, 6) for i, (x0, x1) in enumerate(((-54, -300), (-18, -100), (18, 100), (54, 300))))
    perso = g(f'translate({gx:.1f} {gy:.1f}) scale({.66*sg:.4f})', joueuse(t))
    if m < .775 : s = face(ouv, d+perso, s=s_)
    else: s = d+perso
    if ouv > .3 or m >= .775: s += clip(f'M-10 {gy+2:.0f}H1100V1400H-10Z', cordes) if t > 41.15 else ''
    if m < .775: s += ''
    if t > 43.7:                                             # son ombre entre dans la lumière
        k = sort(43.9, 45.2, t); y = mix(1700, 1130, k); w = 8*S(5*t)
        s += g(f'translate({540+w-.35*LARG*glisse(t):.1f} {y:.1f})', L_([(-330, 420, 1), (-300, 170), (-196, 60), (-96, 30, 1), (-92, -40), (0, -96), (92, -40), (96, 30, 1), (196, 60), (300, 170), (330, 420, 1)], INK)+fil([(-44+(-150)*u-20*S(3*u+3*t)*u, -70-250*u+70*u*u) for u in np.linspace(0, 1, 14)], INK, 15)+fil([(44+150*u+20*S(3*u+3*t+1)*u, -70-250*u+70*u*u) for u in np.linspace(0, 1, 14)], INK, 15))
    if ouv < .10: s += tr(f'M{PX+PW-4} {PS-PH}V{PS}', '#ffb184', 9, op=round(1-rampe(.012, .10, ouv), 3))
    return s


# ------------------------------------------------------------ 19 : les locataires
def plan19(t):
    """Les trois locataires, de front ; leurs lunettes s'allument l'une après l'autre, et dans chaque verre, lui."""
    s = mur(PAP, '#ead9b4', -150, 1300, -150, 1400)+p('M-10 -10H1100V330L-10 700Z', '#d9bd86', op=.75)
    for x, y, k, u, sg in ((214, 470, .92, 45.68, -1), (872, 500, .90, 46.08, 1), (542, 390, 1.06, 45.88, 1)):
        o = sort(u, u+.16, t); c = mix(.12, 1, o); sec = amorti(t-u-.1, 6, 10, 40)
        q = L_([(-66, 190, 1), (-150, 236), (-218, 300), (-246, 440), (-262, 1300, 1), (262, 1300, 1), (246, 440), (218, 300), (150, 236), (66, 190, 1)], INK)
        q += p('M-62 214L0 520L62 214Z', '#fdf5e2')+p('M-18 300H18L30 470L0 520L-30 470Z', VT)+p('M-96 226L-50 214L4 540L-20 560L-120 330L-84 316Z', CAR)+p('M96 226L50 214L-4 540L20 560L120 330L84 316Z', CAR)+tr('M0 560V1100', CAR, 6)+el(16, 640, 9, 9, OR)+el(16, 760, 9, 9, OR)
        t_ = el(-138, 6, 22, 36, INK)+el(138, 6, 22, 36, INK)+L_([(-134, -60), (-112, -168), (0, -206), (112, -168), (134, -60), (136, 60), (120, 160), (70, 268), (0, 306), (-70, 268), (-120, 160), (-136, 60)], INK)
        t_ += ''.join(tr(f'M{a} 140Q{a*.8:.0f} 210 {a*.45:.0f} {272-abs(a)*.4:.0f}', CAR, 6) for a in (-84, -42, 0, 42, 84))+tr('M-58 118Q-24 92 0 108Q24 92 58 118', CAR, 10)+tr('M-84 -150Q-40 -182 20 -186', CAR, 7)
        for v in (-1, 1):
            X = v*74*mix(.55, 1, o)+sg*46*(1-o); r = 60
            t_ += el(X, 0, (r+12)*c+4, r+12, OR)+el(X, 0, r*c+1, r, '#fdf5e2')
            if o > .3: t_ += clip(f'M{X-r*c:.1f} 0A{r*c:.1f} {r} 0 1 0 {X+r*c:.1f} 0A{r*c:.1f} {r} 0 1 0 {X-r*c:.1f} 0Z', p(f'M{X-r} 22H{X+r}V80H{X-r}Z', ORF)+g(f'translate({X+6*v:.1f} 25) scale({c:.2f} 1)', bete(t, .8, .42))+p(f'M{X-r} -20L{X} -70H{X+22}L{X-r} 10Z', '#ffffff', op=.7))
        t_ += tr(f'M{-16*c:.0f} -6Q0 -18 {16*c:.0f} -6', OR, 11)
        s += g(f'translate({x} {y}) scale({k})', q+g(f'translate({sec:.1f} {-10*o:.1f})', t_))
    z = 1+.05*_f(45.6, 46.84, t); return g(f'translate(540 620) scale({z:.4f}) translate(-540 -620)', s)


# ------------------------------------------------------------ 20 : la musique casse ; 21 : Grete
def _demi(P_): return P_+[(-x, y) for x, y in P_[::-1]]
CORPS_V = _demi([(0, -250), (62, -246), (128, -216), (158, -160), (150, -100), (112, -46), (98, 10), (116, 62), (172, 112), (204, 190), (192, 284), (128, 340), (0, 356)])
def violon_grand(t):
    q = ''; M = [(-26, -250), (-20, -560), (20, -560), (26, -250)]
    q += p('M-34 -560Q-40 -600 -30 -640Q-34 -700 6 -704Q46 -700 40 -662Q34 -636 8 -646Q28 -620 34 -560Z', INK)+el(6, -668, 11, 11, OR)
    for y, sg in ((-590, -1), (-616, 1), (-642, -1), (-582, 1)): q += tr(f'M0 {y}H{sg*64}', INK, 12)+el(sg*72, y, 15, 11, ORF, INK, 5)
    q += p(poly(lissage(CORPS_V, 8)), '#a83c16')+tr(poly([(x*.90, 53+(y-53)*.93) for x, y in lissage(CORPS_V, 8)]), '#5c200c', 6)+clip(poly(lissage(CORPS_V, 8)), p('M40 -300Q150 60 -60 400H260V-300Z', '#8f3515', op=.8))+fil(lissage(CORPS_V, 8)+lissage(CORPS_V, 8)[:1], INK, 13)
    for sg in (-1, 1): q += tr(f'M{sg*62} -40C{sg*92} -20 {sg*48} 50 {sg*78} 74', INK, 13)+el(sg*60, -42, 11, 11, INK)+el(sg*80, 76, 13, 13, INK)
    q += p('M-26 -590H26L34 -30H-34Z', INK)+p('M-62 86H62L54 70H-54Z', PAP)+p('M-34 336L-22 180H22L34 336Z', INK)
    u = t-46.98                                              # les cordes sautent, l'une après l'autre
    for i, x in enumerate((-15, -5, 5, 15)):
        v = u-.03-.05*i
        if v <= 0: q += tr(f'M{x*.8} -588L{x*1.4} 76L{x} 186', PAP, 5)
        else:
            a = min(1, v*4.5); sg = -1 if i < 2 else 1
            q += fil([(x*1.4+sg*(150+60*(i % 2))*h*a+34*S(7*h+16*v+i)*h*a, 76-(300-60*i)*h*(1-.25*a)+240*h*h*a) for h in np.linspace(0, 1, 26)], PAP, 6)+fil([(x*.8+sg*(90+50*(i % 2))*h*a+22*S(6*h+18*v+i)*h*a, -588+(230+30*i)*h) for h in np.linspace(0, 1, 22)], PAP, 6)
    return q


def _ombre_grete():
    P_ = [Polygon([q[:2] for q in lissage([(-34, -400, 1), (-62, -290), (-106, -138, 1), (0, -126), (100, -138, 1), (66, -290), (34, -400, 1), (46, -470), (44, -540), (14, -572, 1), (-16, -572, 1), (-42, -540), (-50, -470)], 8)]).buffer(0), Polygon([(-16, -560), (16, -560), (12, -610), (-18, -610)]),
          Polygon(lissage([(-6, -690), (-42, -676), (-52, -646), (-66, -626, 1), (-52, -620), (-54, -604), (-40, -588), (-10, -582), (24, -594), (44, -624), (46, -660), (26, -684)], 8)).buffer(0)]
    return contour(list(unary_union(P_).buffer(2).exterior.coords))
_G = _ombre_grete()
_V = contour(list(unary_union([Polygon([q[:2] for q in lissage(CORPS_V, 8)]).buffer(0), Polygon([(-30, -240), (-26, -600), (-34, -640), (-20, -700), (30, -700), (40, -650), (26, -600), (30, -240)]).buffer(4)]).exterior.coords))


def parq(v=1):
    s = fond(OR)
    for i in range(-6, 14): s += tr(f'M{i*150-300} 1400L{i*150+500} -10', ORF, 6, op=v)
    return s


GX, GY, GK = 366, 1130, 1.02                                 # Grete devant la porte, à la fin ; elle regarde à droite
DX = 520                                                     # le bord gauche de la porte
CASSE = 46.90                                                # les cordes sautent
def serrure_ecran(): return DX+46*1.04, GY-440*1.04


def cle_porte(x, y, k, a, lum=1):
    """La clé dans la serrure, vue de face : son anneau, qui tourne."""
    return g(f'translate({x:.1f} {y:.1f}) rotate({a:.1f}) scale({k})', el(0, 0, 40, 74, INK)+el(0, 0, 30, 64, '#ff9a63')+el(0, -26, 12, 18, INK)+el(0, 26, 12, 18, INK)+p('M-9 -9H9V9H-9Z', ORF)+tr('M-20 -34Q-16 -52 -2 -56', PAP, 5))


def battant(x, sol, k, f, dedans='', tour=0):
    """La porte de Gregor vue du salon, en train de se fermer (f : 0 = ouverte vers l'intérieur, 1 = fermée). Renvoie (dessin, x du bord libre)."""
    w = 430; T = 44; F_ = 2257
    q = p('M-30 0V-945H460V0Z', INK)+p('M-18 0V-933H448V0Z', '#fdf5e2')+p('M0 0V-915H430V0Z', '#081d16')+clip('M0 0V-915H430V0Z', dedans)
    if f < .995: q += p('M0 0V-915L26 -889V-10L0 0Z', '#d9bd86')+p('M0 -915H430V-889H26Z', '#a98d5a')+tr('M26 -8V-889H430', INK, 5)     # l'épaisseur du mur
    d, pr = P.battant3d(w, T, 180-78*(1-f), w, 915, T, (w, -430), F_, 0, VT, '#075c3c', VF, 1, plaque=None)
    c = pr(w-46, T, 440); r = pr(w-56, T, 440); cc = max(.06, abs(r[0]-c[0])/10); x1 = min(pr(w, 0, 0)[0], pr(w, T, 0)[0])
    d += g(f'translate({c[0]:.1f} {c[1]:.1f}) scale({.088*cc:.4f} .088)', g(f'scale({1/P.LK:.4f}) translate({-P.LX} {-P.LY})', P.serrure()))+(g(f'translate({c[0]:.1f} {c[1]:.1f}) scale({cc:.3f} 1)', cle_porte(0, 0, .5, tour)) if tour is not None else '')
    q += clip('M0 0V-915H430V0Z', d)
    return g(f'translate({x} {sol}) scale({k})', q), x+k*x1


def note(i, c):
    d = el(0, 0, 21, 15, c)+tr('M18 -4V-82', c, 7); return d+(tr('M18 -80Q48 -66 44 -34', c, 8) if i % 3 else el(62, -8, 21, 15, c)+tr('M80 -12V-90', c, 7)+p('M15 -86L83 -94V-74L15 -66Z', c))


def chute_objet(u, y0, sol, v0=0, g_=3600, e=.34):
    """Tombe, rebondit deux fois, se pose. Renvoie (y, part du chemin)."""
    if u <= 0: return y0, 0
    T = (-v0+math.sqrt(v0*v0+2*g_*(sol-y0)))/g_
    if u < T: return y0+v0*u+g_*u*u/2, u/T
    v = (v0+g_*T)*e; u -= T
    for _ in range(3):
        D_ = 2*v/g_
        if u < D_: return sol-v*u+g_*u*u/2, 1
        u -= D_; v *= e
    return sol, 1


def grete2021(t, pose=False):
    """« Scandale » : le violon lui échappe. Elle porte la main à sa bouche, marche vers la porte, la referme, tourne la clé."""
    mar = _f(47.86, 48.78, t); X = mix(212, GX, mar*mar*(3-2*mar)); pas = 2*math.pi*1.5*mar if 0 < mar < 1 else None; L = lambda x, y: (-(x-X)/GK, (y-GY)/GK); u = t-CASSE+(1.2 if pose else 0)
    lx, ly = serrure_ecran(); q = ''
    vio = (-34, -566); A = math.radians(-8); pt = lambda x, y: (vio[0]+x*C(A)-y*S(A), vio[1]+x*S(A)+y*C(A)); ar = .5*S(7*(min(t, CASSE)-46.7)); cd = pt(-66, -6); av = math.radians(-112+5*ar); f = 96+58*ar
    gm, mn = pt(-176, 12), (cd[0]-f*C(av), cd[1]-f*S(av))
    lim = lambda m: m if math.hypot(m[0]+2, m[1]+530) < 224 else (-2+(m[0]+2)*224/math.hypot(m[0]+2, m[1]+530), -530+(m[1]+530)*224/math.hypot(m[0]+2, m[1]+530))
    # la main de devant : violon, le long du corps, sur le montant, puis la porte et la clé
    f_ = fermeture(t); bord = battant(DX, GY, 1.04, f_)[1]
    K = [(CASSE, gm), (47.22, (-120, -400)), (47.6, (-42, -326)), (48.45, (-52, -330)), (48.92, L(DX-14, GY-610+8*S(2.4*t))), (49.62, L(DX-14, GY-610+8*S(2.4*t))), (49.92, L(min(bord+20, DX+150), GY-470)), (50.38, L(DX+30, GY-458)), (50.62, L(lx-12, ly+2)), (CLE, L(lx-12, ly+2))]
    a = K[0][1]
    for (t0, p0), (t1, p1) in zip(K, K[1:]):
        if t >= t0: w = rampe(t0, t1, t); a = (mix(p0[0], p1[0], w), mix(p0[1], p1[1], w))
    if t >= CLE: w = _f(CLE, CLE+.28, t)**1.4; a = L(lx-12-RETR*w, ly+2)
    a = lim(a)
    # l'autre main : l'archet, la bouche, puis elle retombe
    b = mn if u <= 0 else (lambda w, v: (mix(mix(mn[0], -50, w), 44, v), mix(mix(mn[1], -598, w), -326, v)))(rampe(47.0, 47.28, t), rampe(47.80, 48.25, t))
    b = (b[0]+(16*S(pas) if pas else 0), b[1])
    rec = -5*rampe(CASSE, 47.06, t)*(1-rampe(47.5, 48.0, t))+3*S(math.pi*mar)*(-1)
    corps = grete([(a[0], a[1], -1)], t=t, bat=1.3, pas=pas); ep = (-2, -530); co = pli(ep, b, 118, 112, -1)
    corps += membre([ep, co, b], (19, 15, 10))+tr(f'M{b[0]+(co[0]-b[0])*.16:.0f} {b[1]+(co[1]-b[1])*.16:.0f}L{b[0]+(co[0]-b[0])*.10:.0f} {b[1]+(co[1]-b[1])*.10:.0f}', '#fdf5e2', 20)+el(*b, 12, 12, PAP)
    G = lambda s_, x=X: g(f'translate({x:.1f} {GY}) scale({-GK} {GK})', s_)
    # le violon et l'archet, puis tout tombe
    if u <= 0: q += G(g(f'translate({vio[0]} {vio[1]}) rotate(-8)', violon())+tr(f'M{mn[0]:.1f} {mn[1]:.1f}L{mn[0]+260*C(av):.1f} {mn[1]+260*S(av):.1f}', INK, 8))
    s = el(X, GY+8, 150, 14, '#8f3515')+G(g(f'rotate({rec:.2f} 0 -120)', corps))+q
    if u > 0:
        y, w = chute_objet(u, -566, -26, -120); yb, wb = chute_objet(u-.05, mn[1], -8, -200); ec = ''
        for i in range(4):                                   # les cordes cassées fouettent l'air, puis frémissent
            sg = -1 if i % 2 else 1; e = sort(0, .16, u); ec += fil([(-46-(42+20*i)*h*e+16*S(6*h+22*u+i)*h*math.exp(-1.2*u), -4-sg*(40+10*i)*h*e*(1-.35*h)+12*S(9*h+26*u+i)*h*math.exp(-1.5*u)) for h in np.linspace(0, 1, 18)], INK, 6)+fil([(-46-(42+20*i)*h*e+16*S(6*h+22*u+i)*h*math.exp(-1.2*u), -4-sg*(40+10*i)*h*e*(1-.35*h)+12*S(9*h+26*u+i)*h*math.exp(-1.5*u)) for h in np.linspace(0, 1, 18)], PAP, 3)
        s += el(212+GK*(-40+34+100*min(1, w)), GY+6, 120*w, 10*w, '#8f3515')+G(g(f'translate({-34-60*w:.1f} {y:.1f}) rotate({-8+188*w+amorti(u-.55, 7, 7, 30):.1f})', violon()+ec), 212)
        s += G(g(f'translate({mn[0]-150*wb:.1f} {yb:.1f}) rotate({-112-68*wb-180*wb+amorti(u-.62, 9, 8, 34):.1f})', tr('M0 0H260', INK, 9)+tr('M4 7H256', PAP, 3)), 212)
    r = random.Random(5)
    for i in range(0 if pose else 7):                        # les notes s'arrêtent, puis tombent comme des cailloux
        x0, y0 = 318+26*i, GY-700-(40, 210, 110, 300, 60, 250, 150)[i]; d = CASSE+.02+.03*i; v = t-d; y, w = chute_objet(v, y0, GY+16+12*(i % 3), 0, 3400, .30); x = mix(x0, (300, 120, 430, 205, 480, 40, 372)[i], min(1, max(0, v)*1.5))+(6*S(4*t+i) if v < 0 else 0)
        s += g(f'translate({x:.1f} {y:.1f}) rotate({(10*S(3*t+i) if v < 0 else 0)+r.choice((-96, 84, 100))*w:.1f}) scale(1.05)', note(i, (INK, OR, INK, VT)[i % 4]))
    return s


CLE, RETR = 51.72, 150
def fermeture(t): return douce(49.74, 50.40, t)


def plan2021(t, pose=False, cam=None):
    lx, ly = serrure_ecran(); ret = rampe(47.5, 49.5, t); peur = rampe(46.95, 47.1, t)*(1-ret)
    s = p('M-300 -500H1500V1700H-300Z', PAP)+clip(f'M-300 -500H1500V{GY}H-300Z', mur(PAP, '#ead9b4', -300, 1500, -500, GY))+p('M-300 -500H1500V60L-300 560Z', '#d9bd86', op=.75)+p(f'M-300 {GY-70}H1500V{GY}H-300Z', '#fdf5e2')+tr(f'M-300 {GY-70}H1500', '#d9bd86', 6)+p(f'M-300 {GY}H1500V1700H-300Z', OR)+tr(f'M-300 {GY}H1500', INK, 8)
    for i in range(-8, 9): s += tr(f'M{540+i*110} {GY+4}L{540+i*190} 1700', ORF, 6)
    # Gregor est sur le seuil ; il recule dans le noir
    bete_ = g(f'translate({330+430*ret:.0f} -4) scale(.92)', gros(t, S(math.pi*ret), peur)).replace(INK, '#1a5a44')
    porte_, bord = battant(DX, GY, 1.04, fermeture(t), bete_, 90*douce(51.42, 51.70, t) if t < CLE else None); s += porte_
    if t >= CLE: s += cle_porte(lx-RETR*_f(CLE, CLE+.28, t)**1.4, ly, .52, 90)   # elle emporte la clé
    s += grete2021(t, pose)
    q = douce(47.02, 47.86, t); h = douce(50.5, 52.0, t); z = zoom(1.75, 1.0, q)*(1+.08*_f(47.8, 50.5, t)+.44*h); fx, fy = mix(mix(352, 540, q), DX+223, h), mix(mix(560, 640, q), ly, h)
    im = t-CASSE-.40; sec = amorti(im, 9, 12, 48)+amorti(t-50.38, 5, 14, 44)
    if cam is not None: return g(cam, s)
    return g(f'translate(540 {640+sec:.1f}) scale({z:.4f}) translate({-fx:.1f} {-fy:.1f})', s)


def dessin(t):
    if t < 23.46: return L1.dessin(t)
    if t < 27.72: return plan13(t)
    if t < 28.46: return passage13(t)
    if t < 35.30: return plan14(t)
    if t < LEVE: return plan1617(t)
    if t < 45.12: return plan18(t)
    if t < 45.76: return passage18(t)
    if t < 46.83: return plan19(t)
    if t < SER[0]: return plan2021(t)
    if t < REC[1]+.1: return passage21(t)
    return P.plan22(t)


SER = (51.44, 52.06); NUIT21 = (52.02, 52.34); REC = (52.28, 52.96)
def passage21(t):
    """21 → 22 : on suit la clé jusqu'à la serrure ; la nuit tombe sur la plaque ; on recule, et c'est l'autre face de la porte."""
    lx, ly = serrure_ecran(); K = lambda ox, oy, z: f'translate(540 640) scale({z:.4f}) translate({-ox:.3f} {-oy:.3f})'
    def salon_():
        q = douce(*SER, t); h = douce(50.5, 52.0, SER[0]); z0 = 1+.08*_f(47.8, 50.5, SER[0])+.44*h; z1 = 1.25/(.088*1.04); z = zoom(z0, z1, q)
        fx, fy = mix(540, DX+223, h), mix(640, ly, h); a = (z0/z-z0/z1)/(1-z0/z1); return plan2021(t, True, K(mix(lx, fx, a), mix(ly+(640-EY)/z, fy, a), z))
    def chambre_():
        q = douce(*REC, t); z1 = mix(.665, .70, _f(52.24, 58.6, t)*1.7); z0 = 1.25/P.LK; z = zoom(z0, z1, q)
        a = (z1/z-z1/z0)/(1-z1/z0) if q < 1 else 1; return P.plan22(t, cam=K(mix(P.LX, 454, a), mix(P.LY+(640-EY)/z, 800, a), z), clair=rampe(NUIT21[1], REC[1]+.1, t))
    n = _f(*NUIT21, t)
    if n <= 0: return salon_()
    if n >= 1: return chambre_()
    x = mix(-60, 1480, n); return salon_()+clip(f'M-400 -10H{x:.0f}L{x-300:.0f} 1400H-400Z', chambre_())


def _img(a):
    i, o = a; t = i/FPS; im = image(dessin(t)); Image.fromarray(im).save(Path(o)/f'{i:04}.jpg', quality=96)
def rendu(debut=0, fin=0, instants=None, sortie=None):
    o = sortie or OUT; Path(o).mkdir(parents=True, exist_ok=True); ids = [round(t*FPS) for t in instants] if instants else range(round(debut*FPS), round(fin*FPS))
    with cf.ProcessPoolExecutor(os.cpu_count()) as ex: list(ex.map(_img, [(i, o) for i in ids], chunksize=4))


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    if A: rendu(instants=A)
    else: rendu(0, 55.88)
