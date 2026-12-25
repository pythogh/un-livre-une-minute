"""Germinal en jaune, plans 32 à 34 : l'eau, le noir. python3 livres/12-zola-germinal/affiche/anarchiste.py [numéros] → out/germinal-jaune"""
from retour import *


# ------------------------------------------------------------ 21 · le même mur qu'au 11
# ------------------------------------------------------------ 26 · le pont
def feutre(): return unary_union([tete_('nu'), forme([(-19, -6), (-10, -9.6), (-9.6, -20), (-3, -23), (4, -21.4), (9.6, -19), (10, -9.6), (19, -7), (12, -3.6), (-12, -3.4)])])
def debout(tete, r, bras=None):
    """Un corps d'ouvrier avec la coiffe voulue ; bras = (côté, angle épaule, angle coude) remplace un bras. Pieds à +164."""
    _, C_ = ouvrier('casquette', r); L = [C_, tete]
    if bras: sg, a, b = bras; L.append(bras_((sg*16, 28), sg*a, sg*b, 27, 27, (6.2, 5.4, 4.4)))
    return unary_union(L)
# ------------------------------------------------------------ 27 · il regarde le monde
# ------------------------------------------------------------ 28 · le vieux monde s'écroule
def facade(w, h, r, style):
    """Une façade riche, posée en (0, 0), qui monte."""
    o = p(poly([(-w/2, 0), (-w/2, -h), (w/2, -h), (w/2, 0)]), NUIT)
    if style == 0: o += S([(-w/2-6, -h, 1), (-w/2+8, -h-w*.36), (w/2-8, -h-w*.36), (w/2+6, -h, 1)], J[10])+p(poly([(-w*.3, -h-w*.3), (-w*.3, -h-w*.56), (-w*.18, -h-w*.56), (-w*.18, -h-w*.3)]), NUIT)
    if style == 1: o += p(poly([(-w/2-8, -h), (0, -h-w*.34), (w/2+8, -h)]), NUIT)+trait([(-w/2-6, -h), (0, -h-w*.34)], 4, 3, J[4])
    if style == 2: o += S([(-w*.42, -h, 1), (-w*.40, -h-w*.30), (0, -h-w*.62), (w*.40, -h-w*.30), (w*.42, -h, 1)], NUIT)+trait([(0, -h-w*.6), (0, -h-w*.86)], 6, 2, NUIT)
    o += trait([(-w/2-5, -h), (w/2+5, -h)], 8, 8, J[9])+trait([(-w/2-5, -h-3), (w/2+5, -h-3)], 2.4, 2.4, J[5]); n = max(2, int(w/34))
    for y in range(26, int(h)-26, 50):
        o += trait([(-w/2, -y+8), (w/2, -y+8)], 2, 2, J[8])
        for i in range(n): x = -w/2+(i+.5)*w/n; o += S([(x-7, -y, 1), (x-7, -y-22), (x, -y-29), (x+7, -y-22), (x+7, -y, 1)], J[3] if r.random() < .3 else J[8], n=3)
    A = [(r.uniform(-.2, .2)*w, -h)]
    while A[-1][1] < -h*.18: A.append((A[-1][0]+r.uniform(-.17, .17)*w, A[-1][1]+r.uniform(.07, .14)*h))
    return o+trait(A, 9, 1.5, J[3])
# ------------------------------------------------------------ 29 · il scie
# ------------------------------------------------------------ 30, 31 · la mince paroi
# ------------------------------------------------------------ 32 · l'eau
def p32():
    """La galerie du 6, même cadre. L'eau arrive du fond et vient sur nous. Pour animer : la vague grossit, les lampes du plafond s'éteignent l'une après l'autre."""
    r = random.Random(320); s = fond(NUIT); D = [1.12, .92, .75, .61, .495, .40, .32, .255, .205]; s += p('M150 100H930V900H150Z', J[6])+halo(FX, FY+30, (330, 268, 212, 160), (J[7], J[6], J[5], J[4]), 3, 1.06)
    for i in range(len(D)-2, -1, -1):
        s += roche(D[i], D[i+1], 11+i)+(cadre(D[i], 31+i) if i else '')
        if i in (1, 4): z = D[i]; s += g('', halo(FX+6, FY-z*386, (150*z, 104*z, 66*z), (J[4], J[3], J[2]), i), .5)+trait([(FX+4, FY-z*500), (FX+6, FY-z*430)], 5*z, 5*z, NUIT)+lampe(FX+6, FY-z*430, round(1.3*z, 2), False)
    # la vague : des murs d'eau de plus en plus proches
    for i, (y, a, x0, x1, c) in enumerate(((500, 40, 390, 690, '#4b626c'), (560, 70, 320, 780, '#3f555f'), (650, 90, 210, 890, '#344852'), (770, 96, 60, 1040, '#293b44'), (930, 90, -80, 1160, '#1f2e36'), (1120, 80, -120, 1200, '#16232a'))):
        f = lambda u: y-a*(.55*math.sin(u*2.3+i*2.1)+.45*math.sin(u*5.6+i))*.8; n = 60; L = [(x0+(x1-x0)*j/n, f(j/n*math.pi)) for j in range(n+1)]; P_ = L+[(x1+60, 1420), (x0-60, 1420)]
        s += p(poly(P_), c); k = .4+i*.24
        e = [(8+7*math.sin(j*.9+i)+5*math.sin(j*2.1+i*3)+r.uniform(-3, 3))*k for j in range(n+1)]; s += p(poly(lissage([(x, v-2*k) for x, v in L]+[(x, v+max(2, q)) for (x, v), q in list(zip(L, e))[::-1]], 3)), N[2])+p(poly(lissage([(x, v-3*k) for x, v in L]+[(x, v+max(1, q*.42)) for (x, v), q in list(zip(L, e))[::-1]], 3)), N[1])
        for _ in range(60): j = r.randint(0, n); x, v = L[j]; q = r.uniform(2, 9)*k; s += S(galet(x+r.uniform(-8, 8), v+r.uniform(-9, 12)*k, q*1.5, q*.8, r, .25, 7), N[1] if r.random() < .6 else N[2], n=3)
        for _ in range(26): j = r.randint(2, n-4); x, v = L[j]; l = r.uniform(40, 150)*k; d = r.uniform(18, 120)*k; s += trait(courbe([(x, v+d*.3), (x+l*.4, v+d*.75), (x+l, v+d)], 4), 5*k, 1, teinte(c, N[1], r.uniform(.12, .4)))
        for _ in range(12): j = r.randint(0, n); x, v = L[j]; q = r.uniform(2, 6)*k; s += el(round(x+r.uniform(-20, 20)), round(v-r.uniform(10, 90)*k), round(q, 1), round(q*1.2, 1), N[0], op=.85)
        if i == 2: s += g('translate(560 690) rotate(-17)', p('M-80 -36H80L62 40H-62Z', NUIT)+trait([(-84, -36), (84, -36)], 10, 10, NUIT)+trait([(-80, -40), (80, -40)], 3, 3, J[3])+el(-38, 46, 15, 15, NUIT)+el(38, 46, 15, 15, NUIT))
        if i == 4: s += g('translate(250 1010) rotate(24)', g('', halo(0, 30, (120, 80, 48), (J[4], J[3], J[2]), 4), .42)+lampe(0, 0, 1.0, False))+g('translate(800 1056) rotate(-12)', p('M-120 -10H110V10H-110Z', NUIT)+trait([(-116, -9), (108, -9)], 3, 3, N[2]))
        if i == 3: s += S([(690, 868), (708, 848), (742, 844), (772, 858), (786, 870, 1), (740, 876)], NUIT)+trait(courbe([(694, 864), (710, 848), (742, 844), (770, 857)], 4), 3, 2, N[1])
    return s+cadre(D[0], 77)+nuit(540, 620)


# ------------------------------------------------------------ 33, 34 · dans la roche
PX, PY = 540, 850
def tapi(sens=1, bonnet=False):
    """Quelqu'un d'assis par terre, de profil, les genoux remontés, la tête baissée. Assis en (0, 0). Unité : 60 = assis."""
    C = unary_union([forme([(-15, 0, 1), (-17, -14), (-15, -30), (-8, -42), (2, -44), (8, -36), (4, -20), (8, 0, 1)]), membre([(-6, -7, 8), (22, -29, 6), (27, -4, 4.4)]), forme([(22, -5), (21, 0, 1), (37, 0, 1), (35, -5)]), membre([(-2, -36, 5), (12, -20, 4.2), (25, -25, 3.2)]), membre([(0, -40, 4), (5, -46, 4)])]); T_ = rotate(place(tete_('bonnet' if bonnet else 'casquette'), 9, -53, .72), 18, origin=(9, -53)); return scale(fondu(C, .6), sens, 1, origin=(0, 0)), scale(T_, sens, 1, origin=(0, 0))
def poche(jour=False):
    r = random.Random(330); s = fond('#06090b'); lx, ly = PX, PY+10; trou = forme([(256, 884), (276, 806), (352, 742), (462, 716), (560, 694), (664, 724), (768, 764), (822, 846), (812, 930), (740, 986), (560, 1004), (380, 990), (284, 950)]); puits = forme([(492, -40, 1), (590, -40, 1), (584, 180), (598, 420), (582, 640), (600, 760, 1), (486, 760, 1), (500, 600), (488, 380), (500, 160)])
    libre = trou.union(puits) if jour else trou; L_ = LineString([(540, -20), (540, 780)])
    niv = (lambda x, y: 5.6+min(math.hypot(x-lx, (y-ly)*1.0)/170, L_.distance(Point(x, y))/74+1.2)) if jour else (lambda x, y: 6.1+math.hypot(x-lx, y-ly)/125)
    s += eclats(semis(r, -120, -120, 1200, 1500, 74, .8), niv, r, lx, ly, vif=.6, ech=.9)
    s += G_(libre.buffer(15), '#06090b')+G_(libre, J[8] if not jour else J[7])
    d = chem(libre); a = ''
    if jour: a += p(poly([(500, -40), (584, -40), (590, 720), (720, 1010), (380, 1010), (494, 720)]), J[4])+p(poly([(512, -40), (572, -40), (574, 720), (650, 1010), (440, 1010), (508, 720)]), J[2])+p(poly([(524, -40), (560, -40), (562, 720), (600, 1010), (490, 1010), (520, 720)]), J[0])
    else: a += halo(lx, ly+20, (236, 170, 108, 60), (J[7], J[6], J[5], J[4]), 5, .8)
    s += clip(d, a+clip('M0 926H1080V1100H0Z', p('M0 926H1080V1100H0Z', '#16232a')))
    # le rebord, l'eau
    R_ = forme([(262, 906), (340, 896), (470, 902), (600, 898), (730, 906), (820, 900), (820, 930), (700, 936), (540, 930), (400, 938), (268, 928)]); s += clip(d, G_(R_, NUIT)+trait(courbe([(262, 906), (340, 896), (470, 902), (600, 898), (730, 906), (820, 900)], 6), 4, 4, J[3] if not jour else J[1]))
    for _ in range(46): x, y = r.uniform(290, 780), r.uniform(944, 998); l = r.uniform(16, 80); s += clip(d, trait([(x, y), (x+l, y)], 3.4, 1.4, (J[3] if not jour else J[1]) if abs(x+l/2-540) < 100 else N[4], .75))
    return s, d
def p33():
    """Presque tout est noir. Au milieu de la roche, une poche ; eux deux, une lampe. Pour animer : la lampe faiblit, l'eau tremble, des jours passent : la lumière baisse et remonte."""
    s, d = poche(); e = 1.25
    for x, sg, b in ((440, 1, True), (646, -1, False)):
        C, T_ = tapi(sg, b); C, T_ = place(C, x, 902, e), place(T_, x, 902, e); s += G_(C, NUIT)+lisere(C, sg*2.4, -1, J[3])+G_(T_, J[3] if b else NUIT)+lisere(T_, sg*2.2, -1, J[1] if b else J[3])
    return s+g('', halo(540, 880, (62, 42, 26), (J[4], J[3], J[2]), 3), .5)+lampe(540, 862, .58, False)+nuit(540, 830, op=.34)
def p34():
    """Le noir s'ouvre. Des lampes, des hommes derrière la brèche ; Étienne debout devant eux, de dos, les cheveux blancs. Près de nous, deux lampes : la sienne brûle encore, celle de Catherine est éteinte, son bonnet posé contre. Pour animer : la brèche s'agrandit, la lumière avance jusqu'aux deux lampes ; une seule se rallume."""
    from repris import corps
    r = random.Random(340); bx, by, sol = 540, 560, 968; s = fond('#06090b'); br = forme([(250, 990), (222, 820), (262, 640), (330, 470), (440, 340), (560, 300), (690, 352), (790, 480), (846, 660), (838, 840), (812, 990)]); L_ = br.boundary
    s += eclats(semis(r, -120, -120, 1200, 1100, 82, .8), lambda x, y: 4.6+br.distance(Point(x, y))/62, r, bx, by, vif=.6, ech=.9)
    # derrière la brèche : une galerie pleine de lampes
    d = chem(br); o = p('M0 0H1080V1100H0Z', J[4])+halo(bx, 850, (330, 235, 150, 90), (J[3], J[2], J[1], J[0]), 5, .85)
    for x, y, t, g_ in ((352, 880, 210, 'casquette'), (724, 884, 220, 'cuir'), (430, 852, 176, 'casquette'), (650, 850, 180, 'casquette'), (292, 912, 250, 'cuir'), (792, 916, 262, 'casquette')):
        e = t/190; T_, C_ = ouvrier(g_, random.Random(int(x))); P_ = place(unary_union([C_, T_]), x, y-164*e, e); sg = 1 if x < 540 else -1; lx, ly = x+sg*32*e, y-92*e; o += G_(P_, J[9])+lisere(P_, sg*2.6, -1.6, J[1])+g('', halo(lx, ly+16, (46, 30, 18), (J[2], J[1], J[0]), int(x)), .4)+lampe(lx, ly-6, .5*e+.1, False)
    s += G_(br.buffer(13), '#06090b')+clip(d, o)+lisere(br, 0, 6, J[7])
    for _ in range(46): a = r.uniform(0, 1); P_ = L_.interpolate(a, normalized=True); q = r.uniform(14, 40); Q = Polygon(lissage([(*z, 1) if r.random() < .7 else z for z in galet(P_.x, P_.y, q, q*.7, r, .25, 6)], 3)).buffer(0); s += G_(Q, J[10])+lisere(Q, (bx-P_.x)/90, (640-P_.y)/110, J[2])
    # le sol : des éboulis, la lumière qui vient jusqu'à nous
    s += S([(-20, 1000, 1), (180, 972), (420, 958), (660, 956), (900, 976), (1100, 1004, 1), (1100, 1400, 1), (-20, 1400, 1)], '#0b1012')+p(poly([(330, 962), (760, 962), (1010, 1400), (70, 1400)]), J[7], op=.8)+p(poly([(420, 962), (668, 962), (800, 1400), (280, 1400)]), J[5], op=.62)
    for _ in range(190): y = 972+r.random()**1.2*430; k = (y-900)/300; x = r.uniform(-20, 1100); q = r.uniform(8, 24)*k; t = 3.4+abs(x-540)/120+(y-960)/170; s += S([(*z, 1) if r.random() < .6 else z for z in galet(x, y, q, q*.5, r, .25, 6)], J[9], n=3)+(trait([(x-q*.7, y-q*.36), (x+q*.6, y-q*.4)], 3*k, 1, lum(t)) if t < 9 else '')
    # lui
    t = 470; e = t/185; X, Y = 540, 1004; ch = scale(tete_('epis').union(tete_('nattes')), 1.08, 1.08, origin=(0, 6)); P_ = place(corps(rotate(ch, 5, origin=(0, 8)), ((-1, -13, -2, 27), (1, 13, 2, 27)), 3), X, Y-164*e, e); H = place(rotate(ch, 5, origin=(0, 8)), X, Y-164*e, e)
    s += p(poly([(X-20*e, Y-4), (X+20*e, Y-4), (X+46*e, 1400), (X-46*e, 1400)]), NUIT, op=.72)+G_(P_, NUIT)+lisere(P_, 5, -3, J[1])+lisere(P_, -5, -3, J[1])+G_(H.buffer(5), NUIT)+G_(H, '#ffffff')+lisere(H, -7, 5, N[2])+''.join(trait(courbe([(X+a*e, Y-(176)*e), (X+a*1.25*e, Y-168*e), (X+a*1.1*e, Y-160*e)], 4), 3, 1.4, N[3]) for a in ())
    # les deux lampes, le bonnet
    k = .70; s += S(galet(818, 1290, 210, 44, r, .06, 14), J[4], .7)+S(galet(818, 1288, 130, 27, r, .06, 14), J[2], .7)+g('', halo(818, 1200, (190, 134, 80), (J[4], J[3], J[2]), 5), .34)+g(f'translate(818 1292) scale({k})', lanterne(k, False))
    s += S(galet(280, 1300, 150, 22, r, .08, 12), NUIT, .7)+g(f'translate(250 1296) rotate(-7) scale({k})', lanterne(k, True))
    B = forme([(300, 1302, 1), (306, 1262), (330, 1232), (366, 1224), (402, 1240), (420, 1272), (424, 1304, 1), (362, 1312)]); s += G_(B, J[2])+lisere(B, 3, -7, J[0])+trait(courbe([(302, 1290), (360, 1300), (424, 1291)], 6), 13, 13, J[4])+''.join(trait(courbe([(a, 1286), (a+(a-362)*-.18, 1256), (362+(a-362)*.5, 1232)], 5), 3, 1.6, J[4]) for a in (322, 342, 362, 384, 404))+trait(courbe([(420, 1300), (446, 1296), (462, 1306), (484, 1300)], 5), 7, 3, J[3])
    return s+nuit(540, 720, op=.22)+poussiere(40, 300, 360, 800, 940, 34)


if __name__ == '__main__':
    out = Path('out/germinal-jaune'); out.mkdir(parents=True, exist_ok=True)
    for n in ([int(a) for a in sys.argv[1:]] or [32, 33, 34]): Image.fromarray(image(globals()[f'p{n}']())).save(out/f'p{n:02}.jpg', quality=95)
