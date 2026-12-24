"""Livre 10, cinquième version · les 35 images fixes, dans la direction « la lumière traverse ». Une fonction par plan. Voir decoupage.md."""
from lum import *


# ------------------------------------------------------------ 1 à 4 : la place de Grasse
SX, SY = 540, 610
def cotes(k=1., dx=0, c1=ENC, c2=NUI):
    """Les maisons serrent les bords, en trois rangs, de plus en plus noires."""
    s = sym(maison(196-dx*.4, 930, 176, 420, '#6b1c20', BOR, '#3a0f14', 3)+maison(62-dx*.6, 960, 190, 600, '#4a1418', '#3a0f14', NUI, 4, ((1, 2),), ca='#cc6b56'))
    return s+sym(maison(-34-dx, 1080, 236, 900, c1, c2, NN, 5, ((2, 4),), ca='#a8392f'))
def grasse(y, c, c2):
    """La ville monte derrière la place."""
    return sym(''.join(maison(x, y+d, w, h, c, c2, '#8a2b26', i) for x, d, w, h, i in ((150, -40, 120, 190, 7), (262, -20, 104, 130, 8), (356, -6, 92, 84, 9), (60, -30, 120, 250, 2))))+R(-20, y-6, 1120, 60, c2)
def p01():
    s = soleil(SX, SY, 215)+nuees(((240, 200, 300, 20), (840, 300, 280, 18), (700, 110, 240, 14)), '#a53a2d')+oiseaux(1, [(330, 210, .5), (400, 170, .4), (720, 230, .45)], 0, 0, BOR)
    s += grasse(852, '#8f2d27', '#7a2326')+cotes()
    s += g('translate(540 860) scale(.60) translate(-540 -905)', dep(0, 0, A1.supplice(4.9)))
    s += dense(rangs(905, 1400, .30, 1.30, 11, .55, 0))
    for a, b, w in ((300, 330, 60), (540, 540, 60), (780, 750, 60), (420, 60, 90), (660, 1020, 90)): s += rai(mix(540, a, .35), 700, 16, mix(540, a, 2.1), 1400, w*1.7, RAI, .13)
    for sg in (-1, 1): s += pg((540+sg*46, 860), (540+sg*88, 860), (540+sg*560, 1400), (540+sg*330, 1400), c=NN, op=.42)      # l'ombre de la croix, couchée sur les têtes
    return s+poussiere(90, (150, 380, 930, 1100))


def berline(x, y, k):
    """Le carrosse, entier, de côté ; le soleil bas traverse ses trois vitres. (x, y) : le sol, au milieu."""
    c, m, l = '#4a1016', '#6b1a1f', PEAU; s = ''
    for sg in (-1, 1):
        for r, X in ((78, sg*182),): s += el(X, -r, r, r, 'none', NN, 13)+el(X, -r, r-8, r-8, 'none', '#8a3230', 2.4)+''.join(tr(f'M{X} {-r}L{X+(r-6)*C(a*PI/6+.2):.1f} {-r+(r-6)*S(a*PI/6+.2):.1f}', NN, 6) for a in range(12))+el(X, -r, 15, 15, NN)+el(X, -r, 6, 6, RD)
    s += tr('M-240 -92Q0 -60 240 -92', NN, 11); B_ = 'M-232 -404Q0 -444 232 -404L226 -384Q240 -240 206 -160Q180 -104 120 -92H-120Q-180 -104 -206 -160Q-240 -240 -226 -384Z'
    s += p(B_, c)+clip(B_, R(-250, -232, 500, 34, m)+R(-250, -232, 500, 4, RD)+R(-250, -200, 500, 4, RD)+pg((-250, -200), (250, -200), (250, -60), (-250, -60), c='#3a0c12'))
    s += p('M-246 -404Q0 -452 246 -404L240 -394Q0 -438 -240 -394Z', NN)+p('M-246 -404Q0 -452 246 -404L246 -407Q0 -457 -246 -407Z', l)+el(0, -440, 12, 9, NN)+el(0, -452, 6, 6, NN)
    for a, w in ((-142, 48), (0, 50), (142, 48)): d = f'M{a-w} -246V-350Q{a-w} -376 {a} -378Q{a+w} -376 {a+w} -350V-246Z'; s += p(d, NN)+p(f'M{a-w+7} -252V-348Q{a-w+7} -368 {a} -370Q{a+w-7} -368 {a+w-7} -348V-252Z', IVO)+R(a-1.6, -368, 3.2, 116, NN)
    s += p('M-58 -92V-384M58 -92V-384', 'none', NN, 4)+R(34, -186, 14, 6, l)+R(-40, -84, 80, 9, NN)+R(-34, -58, 68, 7, NN)
    for sg in (-1, 1): s += R(sg*214-9, -352, 18, 30, NN)+R(sg*214-6, -348, 12, 22, CREME)+R(sg*214-3, -324, 6, 30, NN)
    return g(f'translate({x} {y}) scale({k})', s)
def p02():
    s = soleil(540, 560, 250)+nuees(((210, 230, 280, 20), (880, 170, 260, 18)), '#a53a2d')+grasse(800, '#8f2d27', '#7a2326')+cotes()
    s += g('translate(540 690) scale(.50) translate(-540 -905)', A1.croix(905)+A1.echafaud(1, 905))
    s += dense(rangs(786, 900, .30, .52, 5, .6, .3))
    y0 = 905; s += clip(f'M-20 {y0}H1100V1400H-20Z', pave(620, lambda X, Z: min(1, max(0, .10+min(abs(X+.62*Z*.0-c) for c in (-.95, 0, .95))/.62-.10*Z*.3)) if abs(X) < 1.75 else 1, f=900, h=1.6, z0=1.8, z1=5.6, joint='#2a0b10', y0=y0))
    for a in (-142, 0, 142): s += rai(540+a*1.02, 640, 38, 540+a*2.7, 1400, 92, RAI, .16)
    P = spline([(560, 960), (640, 905), (790, 880), (900, 760), (850, 560), (900, 380), (820, 200), (900, 40), (860, -80)], 150)
    s += berline(540, 968, 1.03)+ombre(540, 1105, 26, 340, op=.8)
    s += fum(P, np.linspace(14, 66, 150), 3, gr=3)+lui(540, 1112, 300, CREME)
    return s+dense(rangs(1240, 1420, 1.15, 1.55, 3, .12, 0), trou=lambda k, y: 215)+poussiere(70, (200, 500, 880, 1150))


def echaf_pres(t, s0=1.): return A1.supplice(t)
def scene34(t):
    s = soleil(540, 500, 292, pas=.34)+nuees(((180, 210, 260, 20), (930, 150, 260, 18), (830, 420, 200, 12)), '#a53a2d')
    s += dep(0, 6, grasse(890, '#8f2d27', '#7a2326'))+cotes(dx=60)
    return s+pres(.94, A1.supplice(t), 540, 905)
def rais_croix():
    s = ''
    for a, w in ((-330, 90), (0, 90), (330, 90)): s += rai(540+a*.25, 700, 30, 540+a*1.5, 1400, w*1.5, RAI, .13)
    for sg in (-1, 1): s += pg((540+sg*110, 905), (540+sg*165, 905), (540+sg*520, 1400), (540+sg*330, 1400), c=NN, op=.38)
    return s
def p03():
    s = scene34(5.80); P = spline([(-60, 900), (70, 800), (120, 560), (190, 300), (380, 140), (620, 120), (830, 230), (905, 430), (850, 600), (770, 690)], 170)
    return s+fum(P, np.linspace(70, 34, 170), 5, gr=1, tours=1.6)+dense(rangs(990, 1420, .62, 1.45, 7, .5, 0))+rais_croix()+poussiere(80, (150, 300, 930, 1000))
def p04():
    s = scene34(5.95)+fum(spline([(-60, 700), (120, 560), (200, 300), (400, 130), (640, 110), (860, 250), (960, 520), (1150, 640)], 170), 62, 6, gr=1, tours=1.6, op=.9)
    s += dense(rangs(1010, 1420, .62, 1.45, 7, .5, 0)); r = random.Random(12); H_ = []
    while len(H_) < 60:
        x, y = r.uniform(20, 1060), r.uniform(50, 1000); k = mix(.9, 3.0, r.random()**1.5)
        if 235 < x < 850 and y > 470: continue
        if all(math.hypot(x-a, y-b) > 44*(k+q) for a, b, q in H_): H_.append((x, y, k))
        elif r.random() < .0015: break
    for i, (x, y, k) in enumerate(sorted(H_, key=lambda q: q[2])): s += chute(x, y, k, 38*_al(3, i), (NN, NUI, '#3a0f14')[i % 3], (PEAU, CREME, RV)[i % 3])
    return s+rais_croix()+poussiere(80, (100, 100, 980, 1000))


# ------------------------------------------------------------ 5, 6 : Paris, l'étal, dessous
def etal5():
    s = R(170, 800, 740, 250, '#1c070b')+anneaux(540, 830, 330, BRI, 4, .16)
    for x, sg in ((330, 1), (750, -1)): s += g(f'translate({x} 926) scale(.92)', A1.marchande(0, 0, sg, '#8a3230', CREME))
    for i, x in enumerate((236, 292, 470, 540, 610, 790, 846)): s += R(x-1, 790, 2.5, 34, PEAU)+A1.poisson(x, 866, 96, -90, (CREME, PEAU)[i % 2], RV)
    s += p('M182 1040L212 990H868L898 1040Z', '#7a2f28')+''.join(A1.poisson(x, 1016+7*(i % 2), 152, 0, (CREME, IVO, PEAU)[i % 3], RV, 1 if x < 540 else -1) for i, x in enumerate((262, 372, 482, 600, 710, 820)))
    s += R(168, 1038, 744, 40, '#2a0b10')+R(168, 1038, 744, 5, PEAU)+R(196, 1078, 26, 150, NN)+R(858, 1078, 26, 150, NN)+R(222, 1078, 636, 128, NN)+R(222, 1078, 636, 30, '#1c070b')
    n = 9; w = 780/n                                                          # la bâche : le soleil passe à travers les bandes claires
    for i in range(n): x = 150+i*w; c = CA if i % 2 else IVO; s += p(f'M{180+i*720/n:.1f} 682H{180+(i+1)*720/n+.6:.1f}L{x+w+.6:.1f} 800A{w/2:.1f} 26 0 0 1 {x:.1f} 800Z', c)+p(f'M{x:.1f} 786L{x+w:.1f} 786V800A{w/2:.1f} 26 0 0 1 {x:.1f} 800Z', CF if i % 2 else PEAU)
    return s+R(172, 672, 736, 12, NN)+R(150, 684, 14, 540, NN)+R(916, 684, 14, 540, NN)+R(152, 684, 4, 540, '#a8584b')
def p05():
    s = soleil(540, 330, 210, (CREME, '#f3dccf', '#f5e2d6', '#f7e8dd'), .5, PEAU)+nuees(((180, 150, 240, 18), (900, 110, 240, 16), (860, 330, 200, 12)), CREME)
    s += lointain(520, '#d6978a', PEAU, 7, .8)+g('translate(0 0)', notre_dame(540, 640, 1.52, '#8a3230', BOR, ENC))+el(540, 354, 40, 40, CREME, op=.0)
    s += el(540, 640-188*1.52, 9, 9, IVO)+''.join(rai(540, 354, 5, 540+a, 700, 34, IVO, .16) for a in (-260, -130, 0, 130, 260))
    s += oiseaux(1, [(250, 210, .5), (310, 250, .4), (800, 180, .45)], 0, 0, BOR)
    s += sym(maison(226, 720, 190, 400, '#8a3230', BOR, ENC, 1)+maison(96, 800, 180, 580, '#5c141a', ENC, NUI, 2, ((0, 3),), ca=PEAU)+maison(-22, 1010, 230, 900, ENC, NUI, NN, 5, ((2, 4),), ca='#cc6b56'))
    s += R(-20, 780, 1120, 200, NUI)+R(-20, 780, 1120, 5, BOR)
    n = 9; stripes = lambda X, Z: (0.02 if int(math.floor((X/(.205*1.0)+4.5*1.0)))%2 == 0 else .52) if abs(X) < .205*4.5+.02 else .92
    s += pave(560, lambda X, Z: (.03 if math.floor(X*(4.4/Z**0.0)*.92+4.5) % 2 == 0 else .50) if abs(X) < 1.0+.02*Z else .93, f=900, h=1.6, z0=1.6, z1=4.0, w=.24, pas=.16, y0=930)
    s += etal5()+''.join(rai(150+(i+.5)*780/9, 806, 40, 540+(i-4)*165, 1400, 74, RAI, .10) for i in range(0, 9, 2))
    for x, y, h, sg in ((96, 1230, 250, 1), (985, 1260, 262, -1)): s += ombre(x, y, 24, 200, x-sg*40)+MA.s_eloigne(1.3, x, y, taille=h, debut=0, cadence=1.2, costume=A1.nourrice if sg > 0 else lambda q: homme(q, NN)+A1.tricorne(0, -131, .62, NN, RD), c=NN)
    s += dep(0, 0, ''.join(fum(spline([(x, 990), (x+30*sg, 900), (x-10*sg, 800), (x+90*sg, 700), (x+60*sg, 560)], 80), np.linspace(8, 26, 80), 2, (PEAU, RV, CREME), gr=i+2, op=.8) for i, (x, sg) in enumerate(((290, -1), (800, 1)))))
    return s+poussiere(60, (160, 700, 920, 1300), IVO)


def jupes(x, sg, c, y0=250, y1=870, w=150, bas=CREME):
    return p(forme([(x-w*.45, y0, 1), (x-w*.62, y0+320), (x-w*.86, y1-110, 1), (x+w*.86, y1-110, 1), (x+w*.62, y0+320), (x+w*.45, y0, 1)]), c)+''.join(R(x+q-13, y1-110, 26, 90, bas)+p(f'M{x+q-16} {y1}V{y1-28}H{x+q+16}L{x+q+16+sg*14} {y1}Z', NN) for q in (-38, 32))+''.join(tr(f'M{x+a} {y0+60}Q{x+a*1.3} {y0+260} {x+a*1.7} {y1-120}', teinte(c, NN, .5), 5) for a in (-34, 4, 40))
def p06():
    s = R(-20, -20, 1120, 1440, NN)+R(110, 230, 860, 660, '#a53a2d')+cercles(540, 640, ((400, '#ba4d3b'), (310, '#cc6b56'), (220, '#e0a392')))
    s = clip('M-20 230H1100V892H-20Z', s+sym(maison(210, 850, 150, 380, '#7a2326', BOR, '#3a0f14', 2))+R(-20, 846, 1120, 60, '#8a2b26')+''.join(jupes(x, sg, c, y1=y) for x, sg, c, y in ((236, 1, '#5c141a', 868), (372, 1, '#4a1016', 846), (720, -1, '#5c141a', 850), (862, -1, '#3a0f14', 872))))
    s += pave(560, lambda X, Z: (.05 if (X*3.1+20.25) % 1 < .5 else .55) if abs(X) < .95 else .95, f=900, h=1.1, z0=1.1, z1=3.05, w=.26, pas=.15, y0=884)
    s += R(-20, 0, 1120, 1, NN)
    # le plateau de l'étal, vu d'en dessous : des planches disjointes, le jour passe entre elles
    s += R(-20, -20, 1120, 256, NN)
    for i in range(9): a, b = 540+(i-4.5)*150, 540+(i-3.5)*150-9; s += pg((a*1.0+(a-540)*.35, -20), (b+(b-540)*.35, -20), (540+(b-540)*.72, 206), (540+(a-540)*.72, 206), c=('#2a0b10', '#33101a', '#240a0f')[i % 3])+pg((b+(b-540)*.35, -20), (b+12+(b-540)*.35, -20), (540+(b+8-540)*.72, 206), (540+(b-540)*.72, 206), c=IVO)
    s += R(60, 204, 960, 40, NUI)+R(60, 238, 960, 5, '#cc6b56')
    for i, x in enumerate((180, 330, 750, 900)): s += A1.poisson(x, 322, 130, 90, (RV, PEAU)[i % 2], RD)+R(x-1.5, 240, 3, 26, RD)
    for x, w in ((-20, 150), (950, 150)): s += R(x, -20, w, 1440, NN)
    s += R(126, 240, 6, 760, '#a8392f')+R(948, 240, 6, 760, '#a8392f')
    for i in range(1, 8): b = 540+(i-3.5)*150-5; x0 = 540+(b-540)*.8; s += rai(x0, 200, 5, 540+(b-540)*1.35, 1400, 44, RAI, .14)
    T_ = [((IVO, PEAU, CREME), 470, -1), ((RV, RD, PEAU), 560, 1), ((PEAU, CREME, RV), 660, -1)]
    for i, (c, y, sg) in enumerate(T_): L_ = [(-60, y+60), (170, y-10), (300, y+60), (400, y-20-i*20), (540, 620-i*46), (690, y-20-i*20), (790, y+60), (930, y-10), (1150, y+50)]; s += fum(spline(L_[::sg], 150), 40, 2+i, c, gr=i+3, tours=1.5, op=.95)
    s += ombre(540, 1076, 230, 330, ev=1.5, op=.8)+A1.paille(1086, '#cc8877', 30)+panier(540, 1090, 1.12)
    return s+poussiere(80, (180, 250, 900, 1200), IVO)


# ------------------------------------------------------------ 7, 8 : le porche du cloître, le même mur, la même place
AR7 = 'M300 820V430Q300 190 540 190Q780 190 780 430V820Z'
def mur7(c0=NN, c1='#240a0f', c2='#1a070b'):
    s = R(-20, -20, 1120, 1440, c0)
    for j in range(13):
        for i in range(-1, 9): s += p(cale([(i*150+(75 if j % 2 else 0)-56, j*74-30), (i*150+(75 if j % 2 else 0)+88, j*74-30), (i*150+(75 if j % 2 else 0)+88, j*74+38), (i*150+(75 if j % 2 else 0)-56, j*74+38)], 3, i*31+j*7+9), teinte(c1, c2, .5+.5*_al(j+5, i)))
    for d, c in ((92, NN), (80, '#3f1016'), (52, BOR), (24, '#2a0b10'), (8, '#8a3230')): s += p(f'M{300-d} 830V430Q{300-d} {190-d} 540 {190-d}Q{780+d} {190-d} {780+d} 430V830Z', c)
    return s+''.join(g(f'translate({540+300*C(a):.1f} {430-298*S(a):.1f}) rotate({90-math.degrees(a):.1f})', R(-2, -26, 4, 54, NN)) for a in [PI*i/13 for i in range(14)])+''.join(R(sg_+0, 470+i*74, 72, 4, NN) for sg_ in (222, 786) for i in range(5))
def p07():
    s = mur7(); b = soleil(540, 470, 118, (PEAU, '#efc6b6', '#f3d5c7', CREME, '#f5e2d6'), .55, RS)+nuees(((420, 330, 150, 12), (690, 290, 130, 10)), CREME)
    b += lointain(660, '#cf8d7b', PEAU, 3, .55)+sym(maison(336, 770, 130, 280, RD, '#8a3230', BOR, 3)+maison(430, 740, 80, 170, '#cf8d7b', RD, '#8a3230', 4))+R(280, 700, 520, 140, PEAU)
    s += clip(AR7, b)+clip('M-20 700H1100V1400H-20Z', clip('M300 700H780V822H300Z', pave(560, axe(.62, .09), f=900, h=1.6, z0=2, z1=11, y0=706, joint='#8a3230'))+pave(560, axe(.50, .17, 1.0), f=900, h=1.6, z0=1.6, z1=5.6, y0=820))
    s += p('M300 820H780', 'none', '#2a0b10', 10)
    for sg in (-1, 1):                                                        # les deux battants, ouverts vers nous, contre le mur
        f = pg((300, 826), (300, 300), (214, 236), (214, 892), c='#33101a')+''.join(pg((300-i*21.5, 826+i*16.5), (300-i*21.5, 300-i*16), (296-i*21.5, 298-i*16), (296-i*21.5, 828+i*16.5), c=NN) for i in (1, 2, 3))+pg((300, 410), (214, 372), (214, 390), (300, 426), c='#8a3f35')+pg((300, 716), (214, 756), (214, 774), (300, 732), c='#8a3f35')+R(297, 300, 4, 526, PEAU); s += f if sg < 0 else g('translate(1080 0) scale(-1 1)', f)
    X, Y, H_ = 540, 800, 250; s += ombre(X, Y, 20, 300, ev=2.0, op=.72)
    P = spline([(556, 610), (620, 560), (596, 470), (660, 400), (640, 300), (560, 250), (600, 170)], 110)
    s += clip(AR7, fum(P, np.linspace(12, 40, 110), 2, (BRI, '#8a2b26', '#c4553f'), gr=4))+MA.s_eloigne(1.35, X, Y, taille=H_, debut=0, cadence=1.2, costume=A1.nourrice, c=NN)
    s += rai(540, 826, 240, 540, 1400, 470, RAI, .08)+rai(540, 826, 110, 540, 1400, 220, RAI, .08)
    return s+ombre(540, 1130, 200, 270, ev=1.35, op=.75)+panier(540, 1146, 1.0)+poussiere(80, (300, 350, 780, 1200), IVO)
FT = (344, 408, 474, 606, 672, 736)
def p08():
    s = mur7()+clip(AR7, R(290, 180, 500, 660, '#2a0b10')+''.join(R(290+i*66-14, 180, 60, 660, ('#33101a', '#2a0b10', '#3a0f14')[i % 3])+tr(f'M{300+i*66} 240Q{308+i*66} 520 {298+i*66} 810', '#1c070b', 3) for i in range(9)))
    s += pave(560, lambda X, Z: min(.95, .02+min(abs(X-(q-540)/900*3.6*(1+.55*(3.4-Z)))for q in FT)/.30+max(0, (3.6-Z)*.10)), f=900, h=1.6, z0=1.6, z1=5.4, y0=828)
    b = ''
    for q in FT: b += rai(q, 500, 4, 540+(q-540)*2.6, 1400, 46, RAI, .20)
    s += clip(AR7, anneaux(540, 500, 330, BRI, 4, .13)+''.join(pg((q-3, 230), (q+3, 230), (q+6, 822), (q-5, 822), c=IVO)+pg((q-9, 250), (q+9, 250), (q+13, 822), (q-13, 822), c='#f0a586', op=.35) for q in FT))+''.join(R(290, y, 500, 26, '#4a1016')+R(290, y, 500, 4, '#8a3f35')+''.join(el(316+i*50, y+13, 5, 5, NN) for i in range(10)) for y in (370, 690))
    s += R(296, 822, 488, 7, IVO)+el(540, 536, 34, 46, '#1c070b')+el(540, 526, 11, 11, IVO)+pg((535, 528), (545, 528), (551, 562), (529, 562), c=IVO)+b
    s += ombre(540, 1130, 200, 270, ev=1.35, op=.72)+panier(540, 1146, 1.0, .92)
    CO_ = [(PEAU, RV, CREME), (BRI, '#c4553f', '#f0a586'), (CREME, IVO, PEAU), (CV, CA, '#e4404a'), (RD, RV, PEAU), (IVO, PEAU, CREME)]
    for i, q in enumerate(FT): y = (430, 600, 330, 300, 560, 470)[i]; sg = 1 if q > 540 else -1; s += fum(spline([(q, y), (q+sg*22, y+60), (mix(q, 540, -.35), 760+12*i), (540+sg*(190-26*i % 90), 880), (540+sg*60, 930+6*i), (428, 960), (400, 1000)], 130), np.linspace(20, 34, 130), 2+i, CO_[i], gr=i+3, bouts=(.05, .1), op=.95)
    return s+poussiere(110, (250, 300, 830, 1200), IVO)


# ------------------------------------------------------------ 9, 10 : la ruelle, par ses yeux ; gardés. Le pavé et la lueur du porche passent dans la nouvelle matière
def p09():
    t = 21.95; v = A2.Vue(t); zf = A2.ZW-v.z; s = A2.scene_rue(t); x0, y0 = v(-A2.LM, 0, A2.ZW); x1, _ = v(A2.LM, 0, A2.ZW); e = 1.62*A2.FO/1.0
    sol = clip(poly([(x0, y0), (x1, y0), v(A2.LM, 0, v.z+1.2), v(-A2.LM, 0, v.z+1.2)]), pave(v.hy, lambda X, Z: min(1, .06+abs(X)*.95/(.55+.10*Z)*.62+max(0, 3.4-Z)*.10), f=A2.FO, h=v.y, z0=1.3, z1=zf-.02, w=.34, tons=('#c4705c', '#a8493d', '#7a2a28', '#4a1418', '#240a0f', '#14070b'), joint='#0a0305'))
    s = A2.scene_rue(t) if 0 else s; F = [fum(P, w_*k, t, col, n=7, gr=gr, a=9, bouts=(.12, .05), op=.95) for pts, w_, col, t0, gr in A2.ODEURS for r in [A2.trace(v, pts, 0, rampe(t0-.25, t0+1.0, t))] if r for P, k in [r]]
    return s+sol+''.join(F)+poussiere(40, (380, 480, 700, 900), '#e0806a')
def p10():
    """On passe sous le porche : au bout, la cour du plan 11, déjà entière."""
    AR = 'M210 1010V520Q210 170 540 170Q870 170 870 520V1010Z'; e = .62
    s = R(-20, -20, 1120, 1440, NN)+''.join(p(cale([(i*158+(79 if j % 2 else 0)-70, j*82-30), (i*158+(79 if j % 2 else 0)+80, j*82-30), (i*158+(79 if j % 2 else 0)+80, j*82+44), (i*158+(79 if j % 2 else 0)-70, j*82+44)], 4, i*13+j*5), ('#1c070b', '#240a0f', '#2a0b10')[(i*3+j) % 3]) for j in range(14) for i in range(-1, 8))
    for d, c in ((96, NN), (84, '#5c1a1e'), (58, '#3a0f14'), (30, '#7a2a28'), (10, '#2a0b10')): s += p(f'M{210-d} 1020V520Q{210-d} {170-d} 540 {170-d}Q{870+d} {170-d} {870+d} 520V1020Z', c)
    s += ''.join(g(f'translate({540+330*C(a):.1f} {520-350*S(a):.1f}) rotate({90-math.degrees(a):.1f})', R(-2, -62, 4, 50, NN)) for a in [PI*(i+.5)/15 for i in range(15)])
    s += clip(AR, g(f'translate(520 610) scale({e}) translate(-540 -640)', scene11(True)))
    s += pave(620, lambda X, Z: min(1, abs(X)/(1.5+.1*Z)*.95+max(0, 2.7-Z)*.12), f=900, h=1.6, z0=1.6, z1=3.72, w=.32, pas=.2, y0=1006, tons=('#c4705c', '#a8493d', '#7a2a28', '#5c1a1e', '#33101a', '#1c070b', '#12060a'))
    X, Y = 540+(590-560)*e, 610+(800-640)*e; P = spline([(X-20, Y), (X-14, Y+80), (X-46, Y+150), (X+46, Y+230), (X-70, 1010), (X+130, 1110), (X-60, 1220), (300, 1420)], 170)
    pale = ''.join(fum(spline(L, 90), np.linspace(10, 44, 90), 2, c, gr=i+4, op=.42) for i, (L, c) in enumerate((([(60, 860), (130, 640), (60, 420), (150, 180), (60, -60)], (PEAU, RV, CREME)), ([(1010, 960), (950, 720), (1030, 500), (940, 260), (1040, -60)], (RD, RM, PEAU)))))
    return s+pale+fum(P, np.linspace(14, 88, 170), 4, gr=7, bouts=(.7, .1))+poussiere(60, (280, 420, 800, 1100), '#f0a586')


# ------------------------------------------------------------ 11 à 13 : la cour entière ; l'ombre ; la bougie soufflée
def cour11(t, nuit=0.):
    q = lambda c: teinte(c, NN, nuit); s = R(-20, -20, 1120, 1440, q('#2a0b10'))+cercles(800, 70, ((360, q('#3a0f14')), (250, q('#4a1418')), (150, q('#6b1f22'))))
    r = random.Random(8); s += ''.join(tr(f'M{800+30*C(a):.0f} {70+30*S(a):.0f}L{800+L_*C(a):.0f} {70+L_*S(a)+L_*.12:.0f}', q((RV, '#e4604a', PEAU)[i % 3]), 3)+el(800+(L_+14)*C(a), 70+(L_+14)*S(a)+L_*.12, 4, 4, q(CREME)) for i, (a, L_) in enumerate([(2*PI*i/17, r.uniform(62, 128)) for i in range(17)]))+''.join(el(r.uniform(180, 900), r.uniform(10, 170), 1.8, 1.8, q(PEAU)) for _ in range(26))      # la fête, au loin
    s += p('M-20 900V230H190L300 178H780L890 230H1100V900Z', q('#3a0f14'))+'<!--A-->'+p('M170 236L292 128H788L910 236Z', q('#1c070b'))+''.join(tr(f'M{300+i*30} 132L{190+i*44} 232', q('#33101a'), 4) for i in range(17))
    s += p(cale([(196, 236), (884, 236), (884, 880), (196, 880)], 3, 5), q('#5c1a1e'))+anneaux(612, 700, 420, q('#c4553f'), 5, .17)
    for j in range(16):
        for i in range(9):
            if _al(40+j, i) > .1: x, y = 206+i*76+(38 if j % 2 else 0), 246+j*40; s += p(cale([(x, y), (x+62, y), (x+62, y+28), (x, y+28)], 4, i*17+j), q(teinte('#7a2a28', '#8a3a32', .5+.5*_al(41+j, i))), op=.55) if x < 820 else ''
    for i, (x, y) in enumerate([(a, b) for b in (292, 452) for a in (262, 398, 612, 748)]): al = i == 2; s += R(x-10, y-10, 90, 124, q('#2a0b10'))+R(x-4, y-4, 78, 108, q('#f0a586' if al else NN))+R(x+33, y-4, 4, 108, q('#2a0b10'))+R(x-4, y+34, 78, 4, q('#2a0b10'))+R(x-18, y+110, 106, 9, q('#a8493d'))+''.join(R(x+dx, y-6, 26, 114, q('#3f1016'))+''.join(R(x+dx+3, y+2+b*13, 20, 3, q('#6b2a26')) for b in range(8)) for dx in (-38, 84))
    s += '<!--B-->'
    for sg in (-1, 1):                                                        # les deux ailes, dans l'ombre
        f = pg((-20, -20), (150, 60), (212, 236), (212, 890), (-20, 1240), c=q('#1c070d'))+''.join(pg((a, b), (a+c_, b+14), (a+c_, b+14+h), (a, b+h+30), c=q(NN))+pg((a+c_, b+14), (a+c_+4, b+15), (a+c_+4, b+14+h), (a+c_, b+14+h), c=q('#8a3230')) for a, b, c_, h in ((30, 240, 70, 150), (128, 300, 48, 118), (30, 560, 70, 150), (128, 580, 48, 118)))+pg((208, 236), (214, 238), (214, 888), (208, 892), c=q('#8a3230'))
        s += f if sg < 0 else g('translate(1080 0) scale(-1 1)', f)
    s += '<!--C-->'+''.join(p(forme([(X-k, Y), (X-k*.3, Y-k*.9), (X+k*.7, Y-k*.6), (X+k, Y+k*.2), (X+k*.1, Y+k*.9), (X-k*.7, Y+k*.6)]), q(('#4a1418', '#3a0f14', '#6b2422')[i % 3])) for i, (X, Y, k) in enumerate([(884+44*_al(50, i)-24*(i/60), 250+i*9.6, 15+9*abs(_al(51, i))) for i in range(60)]))      # le lierre
    s += '<!--D-->'+pave(560, lambda X, Z: min(1, math.hypot((X-.05)/1.9, (Z-3.8)/2.2)*.88), f=900, h=1.6, z0=1.65, z1=4.6, w=.32, pas=.22, y0=876, tons=tuple(q(c) for c in ('#efb09a', '#d98a78', '#b9604c', '#8a3230', BOR, '#3a0f14', '#1c070b', '#12060a')))
    W_ = lambda x, y, k: g(f'translate({x} {y}) scale({k})', p('M-92 0V-104H92V0Q0 30 -92 0Z', q('#5c1a1e'))+''.join(R(-90+i*31+(14 if j % 2 else 0), -96+j*26, 26, 20, q('#7a2a28')) for i in range(6) for j in range(4) if -92 < -90+i*31+(14 if j % 2 else 0) < 68)+el(0, -106, 98, 20, q('#b9604c'))+el(0, -108, 74, 13, NN)+R(-86, -262, 11, 158, q('#2a0b10'))+R(75, -262, 11, 158, q('#2a0b10'))+pg((-120, -250), (0, -322), (120, -250), c=q('#2a0b10'))+pg((-120, -250), (0, -322), (0, -314), (-108, -250), c=q('#a8493d'))+R(-80, -222, 160, 9, q('#5c1a1e'))+tr('M0 -216V-150', q('#a8493d'), 3)+p('M-14 -150H14L10 -120H-10Z', q('#5c1a1e')))
    return s+'<!--E-->'+W_(296, 1010, 1.0)
def p11(): return scene11()
def scene11(loin=False):
    t = 27.75; s = cour11(t); e = .37; X, Y = 590, 1010                              # l'auvent, la table, la bougie, elle : le dessin validé, à sa place dans la cour
    a = clip('M-60 60H1140V1640H-60Z', R(-80, 0, 1240, 1660, '#170609')+CO.cour(t)+CO.elle(t)+CO.chevelure(t))+A2.toit_auvent()
    s += g(f'translate({X} {Y}) scale({e}) translate(-540 -1616)', a)
    Q = spline([(X-40, 800), (X-30, 900), (X-52, 1000), (X+10, 1080), (X-90, 1170), (X-20, 1280), (X-180, 1420)], 130)
    return s+('' if loin else fum(Q, np.linspace(26, 78, 130), t, gr=7, bouts=(.7, .1), a=6)+poussiere(70, (300, 430, 860, 1100), '#f0a586'))
def cadre12(s): return pres(.80, s, 600, 690)
def p12():
    t = 29.5; Q, w = A2.queue(t); return cadre12(CO.cour(t)+CO.elle(t)+CO.chevelure(t)+fum(regulier(Q, 110), np.linspace(120, 90, 110), t, gr=7, bouts=(.8, .05)))+poussiere(60, (300, 300, 1000, 1000), '#f0a586')
def p13():
    t = 31.3; s = cadre12(CO.cour(29.0, sans=True, table=True))+R(-20, -20, 1120, 1440, NN, op=.86); P = spline([(742, 704), (776, 600), (676, 470), (790, 310), (640, 150), (770, -40), (700, -200)], 150)
    return s+cadre12(anneaux(742, 706, 210, CA, 5, .12)+CO.bougie(31.4, 0, .34, 0, 1.)+fum(P, np.linspace(24, 104, 150), t, gr=9))


# ------------------------------------------------------------ 14 à 18 : lui, à la même place ; la fenêtre devient la grotte
def _petit(f, h=520, y=1060):
    d0 = A2.dos; A2.dos = lambda x, yy, hh, c=NN, lum=None, t=0, **k: lui(x, y, h, CREME, t) if hh == 760 else d0(x, yy, hh, c, lum, t, **k)
    try: return f()
    finally: A2.dos = d0
def p14():
    t = 33.7; s = _petit(lambda: A2.boutique(t)); s += rai(540, 872, 190, 540, 1400, 400, RAI, .10)+rai(540, 872, 80, 540, 1400, 190, RAI, .10)
    s += pg((400, 896), (680, 896), (760, 1000), (320, 1000), c=PEAU, op=.60)+pg((512, 896), (568, 896), (592, 1000), (488, 1000), c=NN, op=.62)
    for x, c in ((40, CV), (112, PEAU), (196, '#e8705f'), (320, CV), (742, IVO), (842, CV), (918, PEAU), (1000, '#e8705f')): s += pg((x-15, 900), (x+15, 900), (x+30+(x-540)*.10, 994), (x-12+(x-540)*.10, 994), c=c, op=.55)      # les flacons se couchent en couleurs sur le comptoir
    return s+poussiere(90, (250, 260, 830, 1000), IVO)
def sol_grotte(vert=0.):
    """La lumière de l'ouverture se couche jusqu'à nous, sur la roche."""
    s = ''; r = random.Random(6)
    for i in range(210):
        z = r.random()**.8; y = 1036+z*350; x = 540+r.uniform(-1, 1)*(300+560*z); q = abs(x-540)/(150+330*z); w = (22+58*z)*r.uniform(.7, 1.3); c = (PEAU, '#d98a78', '#a8493d', '#6b1f22', '#33101a', '#1c070b')[min(5, int(q*3.4+r.uniform(0, 1.2)))]
        s += p(forme([(x-w, y), (x-w*.5, y-w*.24), (x+w*.3, y-w*.26), (x+w, y-w*.04), (x+w*.5, y+w*.17), (x-w*.4, y+w*.18)], 5), c)
    return clip('M-20 1020Q540 990 1100 1020V1400H-20Z', s)
def sapins(neige=False):
    """Au premier plan du paysage, des sapins et des rochers ; ils donnent l'échelle."""
    s = ''; r = random.Random(4); c, l = ('#7a2a28', CREME) if neige else ('#5c1a1e', '#8a3230')
    for x in sorted([r.uniform(180, 900) for _ in range(34)], key=lambda x: abs(x-540)):
        h = r.uniform(26, 46)+abs(x-540)*.16; y = 790+abs(x-540)*.10+r.uniform(-14, 26)
        for j in range(4): w = h*(.12+.09*j); yy = y-h+h*.22*(j+1); s += pg((x, yy-h*.26), (x+w, yy+h*.06), (x-w, yy+h*.06), c=c)+(pg((x, yy-h*.26), (x-w*.2, yy-h*.02), (x-w, yy+h*.06), c=l) if neige or j < 3 else '')
    return s
def grotte18(t, om=1., extra='', neige=False):
    d0 = A2.dos; A2.dos = lambda *a, **k: ''; o0 = A2.odeurs17; A2.odeurs17 = lambda *a: ''
    try: s = A2.grotte(t)
    finally: A2.dos = d0; A2.odeurs17 = o0
    z = zoom(1, 1.22, douce(36.5, 38.6, t))*zoom(1, 1/1.22, douce(40.6, 41.95, t))
    s += clip('M-20 -20H1100V1024H-20Z', pres(z, clip(poly(A2.bouche()), sapins(neige)+extra), 540, 600))+A2.bord(35) *0+sol_grotte()
    s += (ombre(540, 1040, 40, 350, ev=2.0, op=.86*om) if om > 0 else '')+(lui(540, 1062, 470, CREME, t) if om >= 1 else groupe(lui(540, 1062, 470, None, t), om) if om > .02 else '')
    return s+(pres(z, A2.odeurs17(t, rampe(40.5, 41.3, t)), 540, 600) if t > 37 else '')
def flocons(n, gr, c=IVO): r = random.Random(gr); return clip(poly(A2.bouche()), ''.join(el(r.uniform(200, 880), r.uniform(200, 960), q, q, c, op=.9) for q in [r.uniform(2, 6.5) for _ in range(n)]))
def p15(): return grotte18(34.99, extra=flocons(120, 3), neige=True)
def p16(): return grotte18(37.9)+poussiere(60, (300, 300, 780, 1000), IVO)
def p17(): return grotte18(39.8)+poussiere(60, (300, 300, 780, 1000), IVO)
def p18(): return grotte18(40.95, .30)+poussiere(60, (300, 300, 780, 1000), IVO)


# ------------------------------------------------------------ 19 à 23
def p19():
    t = 44.35; s = A2.flacons(t); cy = A2.YF+60; b = ''                         # le soleil les traverse : chacun jette sa couleur sur la planche et sur le fond
    for i in range(25):
        x, y = 540+(i % 5-2)*A2.GX, 645+(i//5-2)*A2.GY; 
        if i != 12: b += pg((x-40, y+64), (x+44, y+64), (x+78, y+78), (x-14, y+78), c='#f0a586', op=.75)
    for x in (250, 540, 830): b += rai(540, -120, 70, 540+(x-540)*2.0, 1400, 170, RAI, .10)
    return s+b+poussiere(110, (120, 120, 960, 1260), IVO)
def p20():
    s = A2.champs(47.95); o = ''
    k = 1+.05*_f(46.3, 48.6, 47.95)
    for x, y, h, *_ in A2.FIL: X, Y = 540+(x-540)*k, 640+(y-640)*k; o += ombre(X, Y-4, h*.10, h*.62, X+(X-540)*.42, 1.5, '#26090e', .62)
    r = random.Random(3); pe = ''.join(g(f'translate({r.uniform(20, 1060):.0f} {r.uniform(260, 1240):.0f}) rotate({r.uniform(0, 360):.0f}) scale({r.uniform(.5, 1.3):.2f})', p('M0 -9Q9 -6 7 3Q3 10 -4 7Q-9 0 0 -9Z', c)) for c in [r.choice((IVO, PEAU, CV, CREME)) for _ in range(46)])
    for x, y, h, co, a_, b_, ii in A2.FIL:                                    # des plis dans la robe, des fleurs devant l'ourlet : elles sont dans le champ
        X, Y = 540+(x-540)*k, 640+(y-640)*k; e = h*k/138; o2 = ''.join(p(forme([(X+q*.34*e, Y-60*e), (X+q*e, Y-3*e, 1), (X+(q+4.5)*e, Y-3*e, 1)]), '#dba28f') for q in (-25, -15, -5, 5))
        o2 += ''.join(A2.p(forme([(X+q*e-7*e, Y+3*e), (X+q*e-6*e, Y-4*e-u), (X+q*e-1*e, Y-7*e-u), (X+q*e+5*e, Y-5*e-u), (X+q*e+8*e, Y+3*e)]), ('#7a2326', '#8a2b28')[n % 2])+el(X+q*e-2*e, Y-3*e-u, 2.1*e, 1.8*e, CREME)+el(X+q*e+3.4*e, Y-1.5*e, 1.8*e, 1.5*e, PEAU) for n, q in enumerate(range(-36, 40, 9)) for u in [2.4*e*_al(77, n+ii*9)]); s += o2
    i = s.rindex('<g transform="translate(0.0 0.0)">') if '<g transform="translate(0.0 0.0)">' in s else len(s)
    return s+pe+''.join(rai(540, 300, 40, 540+a, 1400, 120, IVO, .07) for a in (-520, 0, 520))
def p21(): return A2.champs(50.12)+poussiere(70, (100, 100, 980, 1000), '#f0a586')
def p22():
    s = A2.champs(52.2); return s+pg((450, 1172), (630, 1172), (760, 1400), (320, 1400), c=CV, op=.34)+pg((500, 1172), (580, 1172), (630, 1400), (450, 1400), c='#f07f7a', op=.34)+poussiere(70, (250, 700, 830, 1300), '#f07f7a')
def p23():
    v0 = A2.ville_nuit; A2.ville_nuit = lambda L: v0(L)+pave(760, lambda X, Z: min(1, .10+math.hypot((X-.15)/1.5, (Z-2.6)/2.6)*.8), f=900, h=1.6, z0=1.8, z1=4.5, y0=1080, tons=('#e2866c', '#b9553f', '#8a3230', BOR, '#3a0f14', '#1c070b', '#12060a'))
    try: return A2.arrestation(53.35)+poussiere(70, (250, 250, 850, 1150), '#f0a586')
    finally: A2.ville_nuit = v0


# ------------------------------------------------------------ 24 à 28 : la même place
def p24():
    s = soleil(540, 600, 260)+nuees(((230, 170, 300, 20), (860, 250, 260, 16)), '#a53a2d')+oiseaux(1, [(300, 330, .45), (780, 300, .4)], 0, 0, BOR)+grasse(852, '#8f2d27', '#7a2326')+cotes()
    s += g('translate(540 860) scale(.66) translate(-540 -905)', ''.join(R(540+sg*x-13, 935, 26, 420, NUI) for sg in (-1, 1) for x in (110, 310))+R(160, 905, 760, 34, NUI)+R(160, 905, 760, 6, PEAU))
    s += fum(spline([(556, 740), (600, 700), (570, 630), (640, 560), (610, 470), (690, 400), (650, 320)], 130), np.linspace(3, 17, 130), 2, gr=3, n=5, ep=1.8)+lui(540, 862, 260, None)
    s += dense(rangs(905, 1400, .30, 1.30, 11, .55, 0))+pg((524, 868), (556, 868), (640, 1400), (440, 1400), c=NN, op=.45)
    for a in (-300, -120, 120, 300): s += rai(540+a*.5, 880, 26, 540+a*2.1, 1400, 90, RAI, .12)
    return s+poussiere(90, (150, 380, 930, 1100))
def p25():
    d = A3.chapeaux; A3.chapeaux = lambda t: ''
    try: s = A3.place_haut(60.6)
    finally: A3.chapeaux = d
    s += pg((540-26, 640), (540+26, 640), (540+60, 740), (540-16, 740), c=NN, op=.0)
    return s
def allee_(y0, l0=.62, l1=.05): return pave(600, axe(l0, l1, 1.25), f=900, h=1.6, z0=1.8, z1=9.5, y0=y0, joint='#2a0b10')
def bord_allee(marge=44): return lambda k, y: marge+(y-770)*.80+44*k
def p26():
    s = soleil(540, 520, 250)+nuees(((230, 170, 300, 20), (860, 250, 260, 16)), '#a53a2d')+grasse(790, '#8f2d27', '#7a2326')+cotes()+allee_(752)
    s += rai(540, 770, 60, 540, 1400, 470, RAI, .10)+ombre(540, 960, 24, 440, ev=2.6)
    s += dense(rangs(800, 1420, .26, 1.5, 12, .6, 0), trou=bord_allee())
    P = spline([(556, 830), (620, 790), (660, 690), (590, 590), (650, 470), (560, 350), (640, 220), (560, 80), (640, -80)], 150)
    return s+fum(P, np.linspace(10, 62, 150), 3, gr=3)+lui(540, 966, 250, CREME, marche=.8, pw=.2)+poussiere(80, (180, 380, 900, 1100))
def p27():
    s = soleil(540, 520, 250)+nuees(((230, 170, 300, 20), (860, 250, 260, 16)), '#a53a2d')+grasse(790, '#8f2d27', '#7a2326')+cotes()+pave(600, axe(1.0, .05, 1.1), f=900, h=1.6, z0=1.8, z1=9.5, y0=752, joint='#2a0b10')
    s += ombre(540, 960, 24, 440, ev=2.6)+dense(rangs(800, 1420, .26, 1.5, 12, .6, 0), trou=lambda k, y: 96+(y-770)*1.05+44*k, penche=1.)
    P = spline([(430, 600), (500, 450), (620, 340), (760, 330), (880, 240), (980, 90), (1160, 40)], 170)
    return s+fum(P, np.linspace(16, 100, 170), 3, gr=8, bouts=(.05, .05))+lui(540, 966, 250, CREME)+poussiere(80, (180, 380, 900, 1100))
def p28():
    cs = ('#3a0f14', '#4a1418', '#5c1a1e', '#7a2326', '#a53a2d'); s = soleil(540, 690, 250, cs, .40, '#2a0b10').replace(IVO, '#eb9a80')+nuees(((230, 250, 320, 20), (860, 330, 280, 16), (300, 470, 220, 12)), '#4a1418')
    s += grasse(800, '#5c1a1e', '#4a1016')+sym(maison(196, 930, 176, 420, '#4a1016', '#3a0f14', NUI, 3)+maison(62, 960, 190, 600, '#33101a', '#240a0f', NUI, 4))+sym(maison(-34, 1080, 236, 900, NUI, NN, NN, 5))
    s += pave(600, axe(.72, .05, 1.1), f=900, h=1.6, z0=1.8, z1=8.4, y0=768, joint='#1c070b', tons=('#eb9a80', '#d97a62', '#b9553f', '#8a3230', BOR, '#3a0f14', '#240a0f', '#160609'))
    return s+pg((520, 926), (560, 926), (900, 1400), (180, 1400), c='#1c070b', op=.95)+lui(540, 932, 250, '#eb9a80')+poussiere(60, (250, 500, 830, 1000), '#eb9a80')


# ------------------------------------------------------------ 29 : Paris, la nuit
def toits(y, k, gr, c, t_, f, al, n=9, trou=0, ca='#f0a586'):
    r = random.Random(gr); s = ''
    for i in range(n+1):
        x = 540+(i-n/2)*150*k+r.uniform(-14, 14)*k; h = r.uniform(120, 250)*k; w = r.uniform(130, 170)*k
        if abs(x-540) < trou: continue
        s += maison(x, y+r.uniform(-8, 8)*k+40*k, w, h+40*k, c, t_, f, i+gr, tuple((a, b) for a in range(3) for b in range(3) if r.random() < al), ca=ca, ny=None)
    return s
def p29():
    s = ciel_rond(540, 330, ((560, '#240a0f'), (440, '#33101a'), (330, '#4a1418'), (240, '#6b1f22')), '#1c070d')+A3.etoiles(1, 520, 70)+A3.lune(540, 330, 168, CREME, PEAU)
    s += lointain(590, '#4a1418', '#8a3230', 11, .55)+lointain(620, '#3f1016', '#c4705c', 5, .62)+toits(640, .42, 3, '#5c1a1e', '#33101a', NUI, .10, 19)+toits(676, .52, 5, '#4a1418', '#240a0f', NUI, .12, 16)
    s += notre_dame(540, 726, .98, '#8a3230', '#4a1016', ENC)+toits(740, .66, 8, '#4a1016', '#1c070b', NUI, .12, 13, 118)+toits(824, .86, 9, '#3f1016', '#1c070b', NN, .13, 11, 150)+toits(940, 1.12, 12, '#33101a', '#160609', NN, .12, 9, 215)
    s += clip('M380 700H700L1000 1400H80Z', pave(560, axe(.40, .10, 1.0), f=900, h=1.6, z0=1.7, z1=9.5, y0=714, joint='#12050a', w=.34, tons=(CREME, PEAU, '#c4705c', '#8a3230', '#5c1a1e', '#3a0f14', '#240a0f', '#160609')))
    s += sym(maison(150, 1130, 300, 470, '#240a0f', NUI, NN, 21, ((3, 1),), ca='#f0a586')+maison(-60, 1330, 330, 760, NUI, NN, NN, 22, ((4, 2),), ca='#f0a586'))
    e = ''.join(R(x, 0, 9, 190, NN) for x in (0, 211))+''.join(p(f'M{i*24+4} -46H{i*24+28}L{i*24+30} 0A13 9 0 0 1 {i*24-2} 0Z', ('#d9b0a2', '#7a1620')[i % 2]) for i in range(9))+R(-6, 100, 232, 16, '#4a1016')+R(-6, 100, 232, 3, '#c4705c')+''.join(tr(f'M{30+i*32} 4V26', '#c4705c', 2) for i in range(6))      # le même étal, nu
    s += g('translate(214 1010) scale(1.05)', e+pg((20, 190), (210, 190), (190, 206), (0, 206), c=NN))
    return s+ombre(540, 1080, 20, 320, ev=2.4)+lui(540, 1086, 220, CREME, marche=.8, pw=.2)+poussiere(50, (200, 400, 880, 1200), PEAU)


# ------------------------------------------------------------ 30 à 33 : le cimetière des Innocents
def charnier(L=1., plein=None):
    """Les galeries autour de la cour : le toit, les crânes rangés dessous, les arcades. Le feu du milieu les éclaire. Un seul lieu pour quatre plans."""
    q = lambda c: teinte(NN, c, L); s = R(-20, 300, 1120, 90, q('#240a0f'))+pg((40, 392), (110, 296), (970, 296), (1040, 392), c=q('#1c070b'))+''.join(tr(f'M{150+i*30} 300L{92+i*34.5} 390', q('#3a0f14'), 4) for i in range(27))
    s += R(-20, 388, 1120, 12, q('#a8493d'))+R(-20, 400, 1120, 66, q('#1c070b'))+''.join(A3.crane(30+i*46, 460, 1.02, q((PEAU, RV, RS)[i % 3]), NN) for i in range(23))+R(-20, 464, 1120, 12, q('#a8493d'))+R(-20, 476, 1120, 400, q('#5c1a1e'))+anneaux(540, 760, 560, q('#c4553f'), 5, .17, .62)
    for j in range(9):
        for i in range(17):
            if _al(90+j, i) > .0: x = -20+i*68+(34 if j % 2 else 0); s += p(cale([(x, 482+j*42), (x+58, 482+j*42), (x+58, 514+j*42), (x, 514+j*42)], 3, i*7+j), q('#7a2a28'), op=.45)
    for i in range(7):
        x = 540+(i-3)*170; d = lambda e: f'M{x-62-e} 876V640Q{x-62-e} {556-e} {x} {552-e}Q{x+62+e} {556-e} {x+62+e} 640V876Z'
        s += p(d(12), q('#a8493d'))+p(d(4), q('#3a0f14'))+p(d(0), plein or NN)+R(x+72, 476, 26, 400, q('#6b1f22'))+R(x+72, 476, 6, 400, q('#c4553f'))+R(x+66, 624, 38, 10, q('#c4553f'))+(R(x-26, 760, 6, 116, q('#33101a'))+R(x-48, 786, 50, 6, q('#33101a')) if i % 2 else '')
    return s+R(-20, 872, 1120, 8, q('#c4553f'))
TF = ('#f3c0ab', '#e2866c', '#c4553f', '#8a3230', BOR, '#3a0f14', '#240a0f', '#160609')
def terre(cx=0, cz=3.0, y0=872, rx=2.3, rz=2.2, tons=TF, hy=560): return pave(hy, lambda X, Z: min(1, math.hypot((X-cx)/rx, (Z-cz)/rz)*.92), f=900, h=1.6, z0=1.65, z1=900*1.6/(y0-hy), w=.30, pas=.2, y0=y0, tons=tons, joint='#12050a')
def nuit30(ly=150): return ciel_rond(540, ly, ((430, '#240a0f'), (320, '#33101a'), (230, '#4a1418')), '#1c070d')+A3.etoiles(1, 300, 60)+A3.lune(540, ly, 118, CREME, PEAU)+lointain(320, '#33101a', '#8a3230', 5, .62)+p('M700 330V170L724 90L748 170V330Z', '#33101a')
def croix_t(x, y, k): return g(f'translate({x} {y}) scale({k})', R(-7, -120, 14, 124, NN)+R(-38, -92, 76, 13, NN)+R(-7, -120, 4, 124, '#a8493d')+p('M-26 6Q0 -14 26 6Z', NN))
def rode(x, y, k, e, dosb=True, L=.95, arme=0., r=0): return g(f'translate({x} {y}) rotate({r}) scale({e})', A3.assassin(k, 1.+k, L, 0 if dosb else 1., arme, NN, dosb))
def p30():
    s = nuit30()+charnier()+terre(0, 3.1)+croix_t(110, 930, .9)+croix_t(972, 940, .95)+croix_t(210, 890, .55)+croix_t(880, 892, .55)
    s += anneaux(540, 1080, 330, '#f0a586', 5, .09, .8)
    X, Y = 540, 948; s += clip('M478 876V640Q478 556 540 552Q602 556 602 640V876Z', R(470, 540, 140, 340, '#3a0f14'))
    v, (vx, vy) = A3.verseur(73.35); G = lambda q: g('translate(540 952) scale(.60) translate(-540 -1050)', q)      # le geste validé : il lève le flacon, le parfum tombe en voiles
    s += G(groupe(A3.cascade(73.9, vx, vy), .9))+G(dep(-4, -3, '')+v)+G(groupe(A3.cascade_dev(73.9, vx, vy), .55))
    s += feu(540, 1120, 1.05)+rode(300, 1130, 0, .86)+rode(770, 1126, 1, .84)+rode(186, 1170, 2, .92)+rode(894, 1172, 3, .94)
    return s+rode(60, 1330, 4, 1.35, L=.7)+rode(1024, 1340, 0, 1.36, L=.7)+rode(300, 1420, 1, 1.35, L=.75)+rode(778, 1424, 2, 1.38, L=.75)+poussiere(80, (300, 600, 780, 1100), '#f0a586')
def p31():
    """Le feu est au milieu : leurs ombres montent, immenses, sur les arcades."""
    s = pres(1.10, nuit30()+charnier(1, '#7a2a28')+anneaux(540, 760, 520, '#c4553f', 5, .12, .62), 540, 880)
    om = ''.join(g(f'translate({x} {y}) rotate({r}) scale({e})', A3.assassin(k, 1, 0, 0, a, '#1c070b', True)) for x, y, k, e, a, r in ((168, 968, 1, 1.86, 1, -3), (912, 968, 0, 1.92, 1, 3), (382, 952, 2, 1.42, 0, -2), (712, 952, 3, 1.46, 1, 2)))
    s += clip('M-20 300H1100V900H-20Z', groupe(om, .93))+terre(0, 3.0, y0=880)+anneaux(540, 1090, 340, '#f0a586', 5, .09, .8)
    s += fum(spline([(540, 905), (500, 820), (580, 740), (520, 640), (590, 540), (540, 420), (600, 280)], 120), np.linspace(60, 26, 120), 3, gr=4)+lui(540, 975, 230, '#f0a586')+''.join(fum(spline([(540+dx*.3, 790), (540+dx*.7, 870), (540+dx, 960), (540+dx*2.2, 996)], 70), 18, 3, gr=i+2, a=4, n=6, bouts=(.2, .3)) for i, dx in enumerate((-70, -34, 30, 72)))
    s += feu(540, 1140, .95)
    for x, y, k, e, r in ((330, 1110, 1, .80, 5), (750, 1110, 0, .82, -5), (200, 1160, 2, .92, 6), (880, 1160, 4, .92, -6), (84, 1240, 3, 1.1, 6), (1000, 1240, 1, 1.1, -6)): s += rode(x, y, k, e, False, 1., 1., r)
    return s+poussiere(80, (300, 500, 780, 1100), '#f0a586')
def p32():
    """Vus de plus haut : le cercle se ferme. Le feu et le rouge passent encore entre les corps."""
    s = nuit30(60)+dep(0, -150, charnier())+terre(0, 2.35, y0=722, rx=1.55, rz=1.5, hy=420)
    s += anneaux(540, 850, 430, '#f0a586', 6, .13, .72)+anneaux(540, 850, 260, CV, 4, .22, .8)+feu(640, 880, 1.0)+feu(440, 880, .8, gr=3)*0
    s += ''.join(fum(spline([(540, 850), (540+a*.5, 800-b*.4), (540+a*.8, 740-b), (540+a*1.4, 640-b*1.5)], 90), np.linspace(60, 18, 90), 3, gr=i+3) for i, (a, b) in enumerate(((-190, 70), (-50, 170), (90, 150), (230, 60))))
    r = random.Random(5); C_ = []
    for ring, (rx, ry, n, e) in enumerate(((150, 60, 9, .62), (270, 130, 13, .80), (420, 230, 15, 1.05), (600, 360, 14, 1.42))):
        for i in range(n):
            a = 2*PI*(i+.5*(ring % 2))/n+r.uniform(-.09, .09); x, y = 540+rx*C(a), 870+ry*S(a)
            if ring > 1 and S(a) < -.55 or ring > 0 and S(a) > .4 and abs(C(a)) < .20+.12*ring: continue
            C_.append((y+230*e*.78, x, (i*3+ring) % 5, e*r.uniform(.94, 1.06), -11*C(a), ring))
    for y, x, k, e, ro, ring in sorted(C_): q = rode(round(x), round(y), k, round(e, 3), True, .95, 0, round(ro, 1)); s += q.replace(teinte(NN, '#c4553f', .95), ('#f3b79c', '#e2866c', '#c4553f', '#8a3230')[ring])
    return s+poussiere(90, (300, 500, 780, 1000), '#f07f7a')
def p33():
    s = pres(1.12, nuit30()+charnier(), 540, 880)+terre(0, 2.7, y0=880, rx=1.9)+anneaux(540, 1000, 380, '#f0a586', 5, .09, .7)+feu(540, 985, .80)
    for x, y, k, e in ((334, 1010, 4, .95), (748, 1010, 3, .95), (206, 1090, 0, 1.22), (858, 1090, 1, 1.22), (50, 1200, 2, 1.55), (1056, 1200, 0, 1.55)): s += ombre(x, y-4, 60*e, 260, x+(x-540)*.8, 1.6)+rode(x, y, k, e, False, 1., 1., 0)
    s += p('M390 1236Q540 1204 700 1236Q750 1256 690 1276Q540 1300 390 1272Q340 1254 390 1236Z', '#e2866c', op=.35)+pg((560, 1240), (650, 1236), (820, 1330), (640, 1352), c='#e4604a', op=.55)+g('translate(536 1230) rotate(-72) scale(.52)', flacon(.12, 1, '#4a1016', IVO, CV, bouchon=False))
    return s+poussiere(80, (300, 500, 780, 1100), '#f0a586')


# ------------------------------------------------------------ 34, 35
def p34():
    s = A3.ciel34(84)+A3.toit34(84); return s+A3.phrase(83.9)
def p35():
    s = ciel_rond(540, 520, ((620, '#240a0f'), (520, '#33101a'), (430, '#4a1418'), (360, '#6b1f22')), '#1c070d')+A3.etoiles(1, 900, 70)+A3.lune(540, 520, 290, CREME, PEAU)
    s += lointain(960, '#33101a', '#6b1f22', 5, .55)+R(-20, 956, 1120, 500, '#240a0f')
    s += pave(700, lambda X, Z: min(1, abs(X)/(.62+.02*Z)*.72+.10), f=900, h=1.2, z0=1.4, z1=4.1, w=.42, pas=.26, y0=962, joint='#12050a', tons=(PEAU, '#cf8d7b', '#a8584b', '#6b2a28', '#3f1016', '#240a0f', '#160609'))
    s += pg((470, 1100), (610, 1100), (800, 1400), (280, 1400), c='#e4604a', op=.45)+pg((512, 1100), (568, 1100), (640, 1400), (440, 1400), c='#f7a79c', op=.65)+el(540, 1100, 150, 16, NN, op=.7)
    s += g('translate(540 945) scale(1.52)', flacon(.13, 2, '#8a2b2c', IVO, CV, reflet=IVO, bouchon=False))+p('M560 704Q574 698 590 702Q597 708 594 722Q606 744 604 758Q601 773 589 773Q577 773 575 758Q574 742 583 724Q582 714 574 712Q566 712 560 704Z', '#ef8f86')+el(584, 755, 3.4, 6, '#f9ece2')
    return s+poussiere(80, (300, 600, 780, 1300), IVO)
