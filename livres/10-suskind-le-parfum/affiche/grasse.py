"""Livre 10 · la grotte (15 à 18), la soupente (19), les champs, la ville, l'auberge (20 à 22), la rue aux torches (23)."""
from base import *
from place import TRIC
MON = 0


def rocher(cx, cy, rx, ry, gr, n=26, a=.10):
    """Contour de roche : cassé, jamais rond."""
    r = random.Random(gr); return [(cx+rx*(1+a*r.uniform(-1, 1))*C(2*PI*i/n), cy+ry*(1+a*r.uniform(-1, 1))*S(2*PI*i/n), *([1] if r.random() < .5 else [])) for i in range(n)]
# ------------------------------------------------------------ 15 à 18 : la grotte
def dehors(t):
    """Le Plomb du Cantal par la bouche de la grotte. Neige, herbe, neige : les années passent."""
    w = .5+.5*C(2*PI*(t-34.5)/1.75) if t < 36.25 else 1-rampe(36.25, 37.0, t)*.55; q = lambda n, h: teinte(h, n, w); s = rect(-700, -700, 1600, 1500, q('#ecc9bb', '#dd8d78'))
    s += nuages((t-34)*9, q(PA, RL), [(-420, -210, 160, 30), (-120, -150, 190, 26), (-700, -90, 160, 22), (-900, -240, 170, 24)], .9, 26)
    s += p(forme([(-700, 60, 1), (-330, -10), (-120, -90), (-20, -150, 1), (60, -132, 1), (170, -40), (420, 30), (900, 20, 1), (900, 700, 1), (-700, 700, 1)]), q('#d8a295', RM))+p(cale([(-20, -150), (60, -132), (120, -76), (60, -84), (30, -52), (-10, -96), (-52, -72), (-92, -104)], 5, 4), q(PA, RD))
    s += p(forme([(-700, 150, 1), (-300, 90), (-60, 128), (160, 80), (420, 120), (900, 90, 1), (900, 700, 1), (-700, 700, 1)]), q(PA, BR))+p(forme([(-700, 230, 1), (-200, 190), (80, 226), (330, 186), (900, 210, 1), (900, 700, 1), (-700, 700, 1)]), q(RL, BF))
    r = random.Random(3); ne = max(0, w*1.5-.5)
    if ne > .02 and t < 37: s += ''.join(el(r.uniform(-330, 330)+14*S(t*2+i), -330+(r.uniform(0, 640)+r.uniform(130, 230)*(t-34)) % 640, *(2*[r.uniform(4, 8.5)*ne]), PA) for i in range(70))
    return s
def tas(t, lum, k=0):
    """Des couvertures : c'est lui. Elles respirent. k : il se redresse, elles glissent."""
    b = 5*S(t*2.1); d = forme([(-215, 0, 1), (-204, -46), (-150, -84-b*.4), (-96, -132-b), (-20, -158-b*1.3), (62, -140-b), (112, -98-b*.6), (176, -70), (222, -22), (226, 0, 1)])
    s = p(d, lum)+clip(d, dep(9, 13, p(d, '#2a0d11')))+clip(d, p(forme([(-150, -70), (-60, -112-b), (40, -92), (120, -40), (30, -50), (-70, -58)]), '#3d1419')+p(forme([(-60, -30), (50, -46), (170, -26), (60, -6)]), '#3d1419')); return s
def ombre_grotte(t):
    """Son ombre se redresse : la hanche monte, puis le dos pivote. Plus tard il baisse la tête, il se cherche."""
    k = douce(36.75, 37.85, t); cherche = rampe(39.1, 39.7, t); q = MA.squelette(MA.JOINT, pose=1); q['tete'] = mix(26, 0, k)+26*cherche+2*S(t*1.3); q['bras'] = q['bras']; a = mix(74, 4, k)+4*cherche+1.6*S(t*2.3)*k; dy = mix(34, 0, rampe(36.75, 37.6, t)); e = 5.3
    haut = g(f'translate(0 {dy:.2f}) rotate({a:.2f} 0 -48)', grenouille_profil(q, NN)); bas_ = p(forme([(-24-10*(1-k), 4, 1), (-25-8*(1-k), -24+dy*.4), (-17, -54+dy), (12, -54+dy), (20+6*(1-k), -22+dy*.4), (25+12*(1-k), 4, 1)]), NN)
    return g(f'scale({-e} {e})', clip('M-90 -190H90V3H-90Z', haut+bas_))
def paroi(L):
    """La paroi de droite et la tache de jour. L : 0 à 1."""
    q = lambda c: teinte(NN, c, L); s = ''
    for i, (rx, ry, c) in enumerate(((420, 560, '#42151a'), (372, 500, '#6b2a27'), (330, 450, '#a5564a'))): s += p(poly(lissage(rocher(1290, 500, rx, ry, 510+i, 22, .09), 4)), q(c))
    r = random.Random(6)
    for i in range(26): x, y = r.uniform(1040, 1520), r.uniform(140, 900); w = r.uniform(24, 80); s += p(cale([(x, y), (x+w, y+r.uniform(-14, 14)), (x+w*.7, y+r.uniform(12, 26))], 4, 520+i), q('#7f362f' if i % 2 else '#b0594b'), op=.6)
    return s
def odeurs_grotte(t):
    s = ''
    for pts, w, c, t0, gr in (([(430, 430), (700, 330), (900, 330), (1080, 80), (1290, 20), (1480, 130), (1560, 420), (1800, 470)], 120, (RD, BR, RD, '#c85a45', RV), 38.0, 1), ([(430, 560), (660, 610), (880, 560), (1010, 330), (1080, 150), (1270, 90), (1450, 190), (1530, 480), (1800, 600)], 84, (PA, RL, PA, RS, RL), 38.3, 2), ([(430, 700), (700, 880), (930, 830), (1020, 560), (1030, 320), (1130, 170), (1310, 140), (1450, 300), (1490, 700), (1800, 860)], 104, (BR, '#d3664c', BF, BR, RV), 38.6, 3)):
        s += voile(onde(tronque(spline(pts, 100), rampe(t0+1.1, t0+3.4, t)*.6, rampe(t0, t0+1.5, t)), t, 11, 8, ph=gr), w, t, c, 8, gr+40, .4, op=1-rampe(40.5, 41.5, t))
    return s
def grotte(t):
    k = zoom(.16, 1, sort(34.28, 35.5, t))*(1+.05*_f(35, 37, t)); pan = 560*douce(36.35, 37.35, t); L = 1-rampe(40.45, 41.62, t); q = lambda c: teinte(NN, c, L); s = fond(NN); cx, cy = 590, 520
    B = rocher(0, 0, 268, 318, 501, 24, .11); ann = ''
    for i, (e, c) in enumerate(((3.3, '#1b080b'), (2.6, '#2a0d11'), (2.0, '#40161a'), (1.55, '#642722'), (1.2, '#8e4338'))): ann += p(poly(lissage([(x*e+14*_al(i, 1), y*e*(.92 if i < 3 else 1)+10*_al(i, 2), *z) for x, y, *z in rocher(0, 0, 268, 318, 501+i, 24, .13)], 4)), q(c))
    bo = poly(lissage(B, 4)); d = clip(bo, dehors(t))+(clip(bo, rect(-700, -700, 1500, 1500, NN)) if L < .01 else clip(bo, g('translate(-540 -700)', noir(1-L))) if L < 1 else '')
    m = g(f'translate({cx} {cy}) scale({k:.4f})', ann+d)
    s2 = paroi(L*rampe(34.6, 35.6, t))
    s2 = m+s2; ps = L*rampe(34.8, 35.6, t)
    s2 += p(cale([(-500, 946), (340, 930), (900, 934), (1900, 950), (1900, 1500), (-500, 1500)], 12, 530), q('#170609'))+p(forme([(440, 936, 1), (760, 936, 1), (980, 1080), (900, 1240), (420, 1250), (330, 1090)]), teinte(NN, '#5e2320', ps), op=.9)
    if t > 36.6: s2 += g('translate(1300 940)', groupe(ombre_grotte(t), .95))
    s2 += dep(470, 1090, tas(t, teinte(NN, RS, max(.03, ps)))) if L > .02 else ''
    if t > 37.9: s2 += odeurs_grotte(t)
    return s+dep(-pan, 0, s2)


# ------------------------------------------------------------ 19 : la soupente. Vingt-cinq flacons vides, le soleil les traverse un par un
LX_, LY_ = 160, 520                                                          # la lucarne prend la place de la bouche de la grotte
LW, LH = 124, 150
def f_petit(i, c, d, lum):
    F = (forme([(-10, -88, 1), (-10, -66), (-30, -52), (-34, -10), (-26, 0, 1), (26, 0, 1), (34, -10), (30, -52), (10, -66), (10, -88, 1)]), forme([(-8, -112, 1), (-9, -76), (-24, -46), (-26, -6), (-18, 0, 1), (18, 0, 1), (26, -6), (24, -46), (9, -76), (8, -112, 1)]), forme([(-15, -74, 1), (-15, -62), (-28, -54), (-29, 0, 1), (29, 0, 1), (28, -54), (15, -62), (15, -74, 1)]))[i % 3]
    return F, p(F, c, op=.9)+clip(F, p('M5 -120H46V10H3C18 -16 18 -54 5 -120Z', d, op=.8)+p('M-30 -50H-18V-8H-26Z', lum, op=.9))+tr(('M-14 -88H14', 'M-12 -112H12', 'M-19 -74H19')[i % 3], lum, 7)
FL = []
for j, (y, n, k) in enumerate(((900, 9, 1.0), (972, 8, 1.22), (1062, 8, 1.5))):
    for i in range(n): FL.append((250+(i+.5)*(850+j*60)/n-j*50+16*_al(60+j, i)+(j % 2)*24, y+13*_al(63+j, i), k*(1+.10*_al(66+j, i)), i*2+j))
ORDRE = sorted(range(25), key=lambda i: FL[i][0]+60*_al(70, i))
def soupente(t, vue):
    s = rect(-600, -600, 2600, 2900, '#4a1a1a'); L = rampe(41.62, 42.2, t)
    s += ''.join(p(cale([(-600, y), (2000, y+30), (2000, y+38), (-600, y+8)], 4, 600+i, 120), '#3a1214') for i, y in enumerate((210, 330, 452, 570, 690, 800)))
    s += p(cale([(-600, -600), (2000, -600), (2000, -40), (560, 40), (-600, 250)], 4, 610), '#2a0c0f')+''.join(p(cale([(x, -300), (x+70, -300), (x+30, 130-(x-0)*.13+110), (x-40, 130-(x-0)*.13+120)], 4, 611+i), '#5b2320') for i, x in enumerate((-130, 210, 560, 900)))
    s += p(poly([(LX_+LW, LY_-LH), (LX_+LW, LY_+LH), (1160, 880), (1160, 190), (560, 130)]), RS, op=.13*L)
    pan = cale([(500, 226), (1086, 160), (1120, 772), (520, 806)], 5, 616); s += p(pan, teinte('#4a1a1a', '#e2a18f', L))   # le pan de mur au soleil
    taches = ''
    for r_, i in enumerate(ORDRE):
        a = rampe(42.55+r_*.118, 42.85+r_*.118, t); x, y, k, ty = FL[i]
        if L > 0: X = 566+(r_ % 5)*112+14*_al(80, r_)+(r_//5 % 2)*18; Y = 346+(r_//5)*108+10*_al(81, r_)-.10*(X-545); F, _ = f_petit(ty, NN, NN, NN); s_ = 1.06+.12*_al(82, r_); taches += g(f'translate({X+3*S(t*1.7+r_):.1f} {Y:.1f}) skewX(-9) scale({s_*1.12:.3f} {s_:.3f})', p(F, teinte('#cf8a7b', (CV, CA, '#e2404a', CV)[r_ % 4], a), op=.9*L)+clip(F, p('M-22 -40H-14V-8H-20Z', teinte('#dd9f90', '#f7a59b', a), op=.9*L)))
    s += clip(pan, taches)
    b = cale([(LX_-LW-34, LY_-LH-34), (LX_+LW+34, LY_-LH-34), (LX_+LW+34, LY_+LH+30), (LX_-LW-34, LY_+LH+30)], 4, 620); s += p(b, teinte(NN, RB, .4+.6*L))
    fen = cale([(LX_-LW, LY_-LH), (LX_+LW, LY_-LH), (LX_+LW, LY_+LH), (LX_-LW, LY_+LH)], 2, 621); s += clip(fen, vue)+p(cale([(LX_-LW-46, LY_+LH+4), (LX_+LW+46, LY_+LH+4), (LX_+LW+50, LY_+LH+34), (LX_-LW-50, LY_+LH+34)], 3, 622), RD)
    o = 1-rampe(45.0, 45.9, t)*1; bt = p(cale([(LX_-LW, LY_-LH), (LX_-LW-88, LY_-LH+44), (LX_-LW-88, LY_+LH+58), (LX_-LW, LY_+LH)], 3, 623), RM)+p(poly([(LX_-LW-10, LY_-LH+26), (LX_-LW-76, LY_-LH+66), (LX_-LW-76, LY_+LH+22), (LX_-LW-10, LY_+LH-20)]), RS, op=.6); s += bt
    # la table
    s += p(cale([(196, 846), (1300, 836), (1500, 1112), (96, 1124)], 5, 630), '#6e2b26')+''.join(p(cale([(150-i*18, 900+i*66), (1400, 892+i*66), (1400, 897+i*66), (150-i*18, 905+i*66)], 2, 631+i, 90), '#551d1b') for i in range(3))+boite(86, 1116, 1500, 46, RB, 5, 636)+rect(-600, 1156, 2600, 1500, '#1c080b')+boite(86, 1112, 1500, 9, RD, 2, 637)
    for i in sorted(range(25), key=lambda i: FL[i][1]):
        x, y, k, ty = FL[i]; r_ = ORDRE.index(i); a = rampe(42.55+r_*.118, 42.85+r_*.118, t); F, d = f_petit(ty, teinte('#8f4a42', '#e0525a', a), teinte('#b9705f', '#f0a093', a), teinte(RS, PA, a))
        s += g(f'translate({x:.1f} {y:.1f}) skewX(-58) scale({k*1.0:.3f} {k*-.0+k*.62:.3f})', p(F, NN, op=.42) if 0 else '')+p(forme([(x-30*k, y-4), (x+20*k, y-12*k), (x+130*k, y+14*k), (x+150*k, y+26*k), (x+30*k, y+10*k)]), teinte('#3d1215', CA, a), op=.75)+mets(x, y, k, d)
    return s
S0 = .204
def scene_soupente(t):
    vue = g(f'translate({LX_} {LY_}) scale({S0}) translate(-540 -680)', champs(t)); L = rampe(41.6, 42.05, t)
    if L < 1: vue += groupe(rect(-600, -200, 1700, 1500, NN), 1-L)
    f = zoom(1, 1/S0, douce(45.0, 46.5, t))*1.0; k = (f-1)/(1/S0-1); f *= 1+.045*_f(41.6, 45.2, t)*(1-k)
    # un seul mouvement : le centre de la lucarne va au centre de l'écran quand elle le remplit
    X, Y = mix(LX_, 540, k), mix(LY_, 680, k); s = g(f'translate({X:.2f} {Y:.2f}) scale({f:.4f}) translate({-LX_} {-LY_})', soupente(t, vue))
    return s+noir(1-L)


# ------------------------------------------------------------ 20, 21 : les champs sous Grasse, puis la même colline le soir
def cueilleuse(t, i, coiffe, hc, robe, corsage, tourne=0):
    """De dos, à mi-corps dans les fleurs. Unité : mètre ×100, pieds en (0, 0), 164 de haut."""
    b = .8*S(t*1.9+i); inc = 4*S(t*.9+i*2)+tourne; c0, c1, c2 = hc
    s = p(forme([(-15, -98, 1), (15, -98, 1), (30, -70), (44, 0, 1), (-44, 0, 1), (-30, -70)]), robe)+p(forme([(6, -98, 1), (15, -98, 1), (30, -70), (44, 0, 1), (22, 0, 1), (16, -60)]), teinte(robe, PA, .22))
    h = p(forme([(-21, -134), (-29, -122), (-31, -104), (-27, -88), (-19, -88), (-18, -108), (-14, -126)]), PA)+p(forme([(21, -134), (29, -122), (32, -104), (29, -86), (21, -86), (19, -108), (14, -126)]), RL)
    h += p(forme([(-14, -138-b), (-20, -128), (-17, -110), (-14, -97, 1), (14, -97, 1), (17, -110), (20, -128), (14, -138-b)]), corsage)+p(forme([(-13, -139-b), (0, -132), (13, -139-b), (7, -143), (-7, -143)]), PA)+p('M-5 -150H5V-138Q0 -134 -5 -138Z', RV)
    v = 5*S(t*2.2+i)
    if coiffe == 'tresse':
        T = p(forme([(-10.5, -150), (-12, -160), (-6, -168), (3, -169), (10, -163), (11.5, -153), (7, -145), (-6, -145)]), c0)+p(forme([(1, -168), (10, -163), (11.5, -153), (7, -146), (6, -158)]), c1)
        for j in range(8): y = -146+j*6.6; x = v*(j/8)**1.6; T += p(forme([(x-4.6+j*.2, y), (x, y-2.6), (x+4.8-j*.2, y+1), (x+2.4, y+6.4), (x-2.6, y+6)]), c1 if j % 2 else c0)
        T += p(forme([(v-2.4, -94), (v+2.4, -94), (v*1.2+3.4, -84), (v*1.3, -80), (v*1.2-3, -85)]), c0)+rect(v-3, -96, 6, 3, PA)
    elif coiffe == 'chignon': T = p(forme([(-10.5, -149), (-12, -159), (-6, -167), (4, -168), (10.5, -162), (11, -152), (6, -145), (-6, -145)]), c0)+p(forme([(2, -167), (10.5, -162), (11, -152), (7, -147), (6, -158)]), c1)+el(1, -167, 8, 7, c0)+p(forme([(1, -173), (8, -170), (8.6, -164), (3, -161), (5, -167)]), c1)
    elif coiffe == 'bonnet': T = p(forme([(-6, -146), (-9, -132), (-7+v*.3, -118), (0+v*.6, -108), (7+v*.4, -120), (9, -133), (6, -146)]), c0)+p(forme([(1, -146), (4+v*.4, -120), (7+v*.4, -120), (9, -133), (6, -146)]), c1)+p(forme([(-12, -150), (-14, -160), (-7, -170), (3, -171), (12, -165), (13.5, -154), (9, -147), (-8, -147)]), PA)+p(forme([(3, -171), (12, -165), (13.5, -154), (9, -147), (6, -158)]), RS)
    else:
        P = [spline([(-5+4*k, -165), (-9+6*k+v*.1, -148), (-10+7*k+v*.7, -128), (-6+8*k+v*1.7, -108), (2+9*k+v*3, -92+4*k)], 40) for k in (0, 1, 2)]
        T = p(forme([(-10.5, -149), (-12, -159), (-6, -168), (4, -169), (11, -162), (12, -150), (12+v*.4, -134), (14+v*1.2, -112), (12+v*2.2, -94), (4+v*2, -99), (-2+v*1.6, -90), (-8+v*1.3, -98), (-13+v*.8, -112), (-14+v*.3, -132)]), c0)+''.join(voile(onde(q, t, .7, 6, ph=k), 11, t, (c0, c1, c2, c1), 4, 60+i*3+k, .4, 1, bouts=(.5, .1)) for k, q in enumerate(P))
    return s+g(f'rotate({inc:.2f} 0 -98)', h+g(f'rotate({-inc*.5:.2f} 0 -146)', T))
ROUX, ROUX2, ROUX3, BRUNE = (CA, CV, '#f07f7a'), ('#b3341f', '#d9573a', '#f09a78'), ('#8f1a1c', '#c23a33', '#e0705f'), (RN, RB, RM)
FILLES = [(-.62, 3.0, 'libre', ROUX, BN, CF, 0), (.78, 4.0, 'tresse', ROUX2, RM, RB, -3), (-1.75, 5.4, 'chignon', BRUNE, CF, RM, 4), (.02, 6.4, 'bonnet', ROUX3, RB, BR, 0), (2.1, 6.9, 'libre', ROUX2, BN, RB, -4), (-1.0, 8.8, 'tresse', ROUX, BF, RN, 2), (1.15, 9.6, 'libre', BRUNE, CF, RB, 0), (-3.1, 10, 'chignon', ROUX3, RM, BN, 3), (3.6, 11.5, 'bonnet', ROUX, BN, RB, 0)]
def soir(n, d, j): return teinte(teinte(n, d, j), '#a83a34', 2.4*j*(1-j))     # le jour baisse par le rouge, pas par le gris
def colline(cam, t, j, seul=False):
    """La colline et la ville au-dessus. j : 1 le jour, 0 la nuit. Vingt-cinq fenêtres."""
    q = lambda d, n: soir(n, d, j); Z = 62; f = lambda u, v: (u, v, Z); s = ''; r = random.Random(21)
    if not seul: s += mur(cam, lambda u, v: (u, v, 120), [(-90, 0), (-90, 16), (-60, 23), (-34, 17), (-6, 25), (22, 18), (50, 27), (90, 19), (90, 0)], q('#d9998a', '#2b0c14'), .6, 700, 6)
    s += mur(cam, f, [(-80, 0), (-80, 3), (-40, 5), (-22, 9.5), (-10, 12.4), (0, 13.6), (11, 12.6), (24, 8.6), (44, 5.4), (80, 3), (80, 0)], q('#b9705f', '#250a10'), .3, 701, 3)
    M = [(x+.6*_al(90, i), 7.6+4.9*math.exp(-(x/13.)**2)-1.5*rg+rg*0, rg) for rg in (0, 1, 2) for i, x in enumerate(np.arange(-17+rg*2, 19-rg*2, 3.1))]; M.sort(key=lambda a: a[2]); n = 0
    s += pave(cam, f, 1.2, 12, 3.4, 11, q('#a5584b', '#1c070c'), .08, 702)+mur(cam, f, [(.9, 22.8), (4.9, 22.8), (4.6, 24.2), (2.9, 26.4), (1.2, 24.2)], q(BF, '#14060a'), .06, 703)+mur(cam, f, [(u+2.9, v+19) for u, v in arche(0, .55, 2.5)], q(BN, '#0b0305'), .03, 704)
    s += pave(cam, f, 3.6, 12, 7, 6.4, q('#b26a5d', '#1f080d'), .08, 705)+mur(cam, f, [(3.4, 18.2), (10.9, 18.2), (10.2, 20), (4, 20.1)], q(BF, '#14060a'), .06, 706)
    fen = []
    for i, (x, y, rg) in enumerate(M):
        w, h = 2.9+.5*_al(91, i), 4.2+1.1*_al(92, i)-.5*rg; c = q(teinte('#c98474', '#e6b5a4', .5+.5*_al(93, i)), teinte('#210910', '#31101a', .5+.5*_al(93, i)))
        s += pave(cam, f, x-w/2, y-1.5, w, h+1.5, c, .06, 710+i*3)+mur(cam, f, [(x-w/2-.2, y+h-.05), (x+w/2+.2, y+h), (x+w/2-.4, y+h+.95), (x-w/2+.5, y+h+1.0)], q(BF, '#12050a'), .05, 711+i*3)
        for k in (-1, 1): fen.append((x+k*w*.24, y+h-1.9-.3*_al(94, i+k)))
    ch = sorted(range(len(fen)), key=lambda k: _al(95, k)); L25 = set(ch[:25]); ro = {k: a for a, k in enumerate(sorted(L25, key=lambda k: _al(96, k)))}
    for k, (x, y) in enumerate(fen):
        c = q(BN, '#0d0406')
        if k in ro and t > 48.4: e = rampe(48.5+ro[k]*.02, 49.1+ro[k]*.02, t); a = e*(1-_f(49.62+ro[k]*.052, 49.80+ro[k]*.052, t)); c = teinte(c, '#f6c9a6', a) if a > .5 else teinte(c, '#b8452f', a*2); 
        s += pave(cam, f, x-.29, y, .58, .95, c, .02, 800+k)
    for i in range(22): x = -44+i*4.2+1.4*_al(97, i); y = 4.0+6*math.exp(-(x/17.)**2)-.6; s += mur(cam, f, [(x-.7, y), (x+.7, y), (x+.35, y+2.8), (x, y+4.2+_al(98, i)), (x-.35, y+2.8)], q('#8a4a40', '#160609'), .08, 860+i)
    return s
def cam20(t): k = douce(48.35, 49.75, t); return Cam(.10*(t-46.4)*(1-k), mix(1.55, 6.5, k), .32*(t-45.5)*(1-k)+.32*3*k-.5, mix(610, 1120, k), zoom(900, 2050, k)*(1+.09*_f(49.2, 51.5, t)))
def champs(t):
    c = cam20(t); j = 1-rampe(48.3, 49.55, t); q = lambda d, n: soir(n, d, j); hy = c.hy
    s = rect(-900, -900, 2900, 3000, q('#f1d3c6', '#240a13'))+p(f'M-900 {hy+60}V{hy-250:.0f}C-300 {hy-330:.0f} 200 {hy-220:.0f} 560 {hy-290:.0f}S1300 {hy-230:.0f} 1990 {hy-300:.0f}V{hy+60}Z', q('#f9e8de', '#4d1720'))+nuages(t, q(PA, '#4f1a20'), [(260, hy-430, 330, 34), (880, hy-520, 300, 38), (520, hy-640, 260, 26), (300, hy-820, 360, 30)], .9)
    s += colline(c, t, j)
    zf = 46; s += p(c.poly([(-60, 0, .6+c.z), (60, 0, .6+c.z), (60, 0, 62), (-60, 0, 62)]), q('#a5584b', '#1f080d'))
    for i in range(-16, 17):                                                   # les rangs, un peu tordus
        x = i*1.5+.35; w = .52; s += p(c.poly([(x-w, .5, c.z+.7), (x+w, .5, c.z+.7), (x+w+.2, .5, 24), (x+w, .4, 60), (x-w, .4, 60), (x-w+.2, .5, 24)]), q((CF, '#8f2a2c', '#7d2025')[i % 3], ('#150508', '#1a070a', '#12040 7'.replace(' ', ''))[i % 3]))
    r = random.Random(33); FLE = []
    for i in range(760): z = 1.5+34*r.random()**2.3; row = r.randint(-9, 9); FLE.append((row*1.5+.35+r.uniform(-.6, .6)+.01*z, z, r.uniform(.42, .66), r.random(), i))
    Q = [(z, 0, (x, h, k, i)) for x, z, h, k, i in FLE]+[(a[1], 1, a) for a in FILLES]
    for z, ty, a in sorted(Q, key=lambda o: -o[0]):
        d = z-c.z
        if d < .75: continue
        if ty == 0:
            x, h, k, i = a; X, Y = c(x+.03*S(t*2+i), h, z); e = c.F/d*.05
            if not (-60 < X < 1140 and Y < 1480): continue
            cc = q((PA, RL, RS, '#e8505a', PA)[int(k*5)], ('#6b3a38', '#5a2a2c', '#4a1c20', '#5d0c14', '#6b3a38')[int(k*5)])
            s += p(f'M{X-e*1.7:.1f} {Y+e*.4:.1f}Q{X-e*1.2:.1f} {Y+e*2.6:.1f} {X+e*.2:.1f} {Y+e*5:.1f}Q{X+e*1.6:.1f} {Y+e*2.2:.1f} {X+e*1.8:.1f} {Y+e*.2:.1f}Z', q(CN, NN))+(el(X, Y, e*1.15, e, cc) if e < 9 else p(forme([(X+e*1.3*(.82+.25*(m % 2))*C(m*PI/5+i), Y+e*1.1*(.82+.25*(m % 2))*S(m*PI/5+i)) for m in range(10)], 4), cc)+el(X, Y, e*.35, e*.32, q(RD, RN)))
        elif j > .02 or t < 49.7:
            x, z_, co, hc, ro, cs, to = a; X, Y = c(x, 0, z_); m = lambda h_: teinte('#14050a', h_, .12+.88*j); s += mets(X, Y, c.F/d/100, cueilleuse(t, int(z_*10), co, tuple(m(u) for u in hc), m(ro), m(cs), to) if j > .999 else cueilleuse_nuit(t, int(z_*10), co, hc, ro, cs, to, j))
    # leurs odeurs montent et se rejoignent
    k = _f(46.9, 48.4, t)*1.0
    if k > 0 and t < 49.6:
        for n, a in enumerate(FILLES[:5]):
            X, Y = c(a[0], 1.55, a[1]); e = c.F/max(.8, a[1]-c.z)/100; P = spline([(X, Y), (X+30*e, Y-34*e), (X-6*e, Y-84*e), (X+46*e, Y-150*e), (X+20*e, Y-240*e)], 60); s += voile(onde(tronque(P, 0, rampe(46.8+n*.12, 48.2+n*.12, t)), t, 5*e, 6, ph=n), 26*e, t, VIF, 7, 70+n, .45, op=.92*(1-rampe(48.5, 49.4, t)))
    return s
def cueilleuse_nuit(t, i, co, hc, ro, cs, to, j): return cueilleuse(t, i, co, tuple(teinte('#3a0a10', h, .25+.75*j) for h in hc), teinte('#14050a', ro, .1+.9*j), teinte('#14050a', cs, .1+.9*j), to)+(p('M-60 -180H60V10H-60Z', '#14050a', op=0) if 0 else '')


# ------------------------------------------------------------ 22 : l'auberge au bord de l'eau
def auberge(t):
    s = rect(-60, -900, 1200, 2400, '#240a13')+p('M-60 700V170C200 110 460 210 700 150S1000 190 1140 130V700Z', '#4d1720')+nuages(t, '#5a1d22', [(240, 330, 330, 30), (860, 220, 300, 32), (560, 110, 280, 24)], .9, 14)
    s += lueur(250, 470, 330, .45)+el(250, 470, 74, 74, RL)
    s += p(cale([(-60, 640), (1160, 636), (1160, 1420), (-60, 1420)], 3, 900), '#2a0b12')
    r = random.Random(4)
    for i in range(38): f = r.random(); y = 652+330*f**1.3; w = mix(26, 120, f)*(1-.4*abs(_al(3, i))); x = 250+(r.uniform(-1, 1)*mix(40, 210, f))+7*S(t*3+i); s += p(f'M{x-w/2:.1f} {y:.1f}Q{x:.1f} {y-5-5*f:.1f} {x+w/2:.1f} {y:.1f}Q{x:.1f} {y+4+5*f:.1f} {x-w/2:.1f} {y:.1f}Z', (RL, RD, RS)[i % 3], op=.8)
    for i in range(20): y = 680+i*17; x = 560+(i*97) % 560; s += p(f'M{x} {y}q40 -8 {90+i*3} 0q-44 9 {-90-i*3} 0Z', '#4a161c')
    s += p(forme([(-60, 1010, 1), (120, 960), (300, 990), (420, 930), (640, 900), (1160, 880, 1), (1160, 1440, 1), (-60, 1440, 1)]), '#12050a')+p(forme([(-60, 1010, 1), (120, 960), (300, 990), (420, 930), (640, 900), (640, 912), (424, 944), (300, 1004), (120, 974), (-60, 1026, 1)]), RM)
    # la maison
    s += p(cale([(520, 470), (930, 462), (938, 940), (512, 944)], 5, 905), '#5b2320')+p(cale([(930, 462), (1120, 520), (1130, 930), (938, 940)], 5, 906), '#24090e')+p(cale([(486, 484), (560, 330), (960, 322), (1160, 500), (1140, 530), (944, 470), (520, 484)], 5, 907), '#1a070b')+p(cale([(486, 484), (944, 470), (944, 486), (490, 500)], 3, 908), RD)
    s += boite(620, 270, 60, 90, '#24090e', 4, 909)+boite(612, 262, 76, 16, RM, 3, 910)
    for x, y in ((560, 740), (826, 740), (826, 556)): s += boite(x-6, y-6, 82, 118, '#24090e', 3, 911+x+y)+boite(x+4, y+4, 62, 98, '#0f0407', 3, 912+x+y)+boite(x-34, y-2, 30, 110, RB, 3, 913+x+y)+boite(x+74, y-2, 30, 110, RB, 3, 914+x+y)
    s += p(cale([(690, 944), (692, 800), (730, 774), (768, 800), (770, 944)], 3, 915), '#0f0407')
    s += lueur(640, 610, 170, .6)+boite(588, 546, 100, 132, '#24090e', 3, 916)+boite(596, 554, 84, 116, '#f2c3a4', 3, 917)+p(cale([(596, 554), (560, 540), (560, 690), (596, 670)], 2, 918), RM)+p(cale([(680, 554), (650, 566), (650, 682), (680, 670)], 2, 919), RB)
    q = 5*S(t*3)*0; s += p(cale([(452, 950), (464, 950), (612, 640), (602, 636)], 1.5, 920), NN)+p(cale([(508, 954), (520, 954), (660, 644), (650, 640)], 1.5, 921), NN)
    for i in range(9): f = (i+.6)/9; s += p(cale([(mix(456, 606, f), mix(948, 642, f)-4), (mix(514, 655, f), mix(952, 646, f)-4), (mix(514, 655, f), mix(952, 646, f)+4), (mix(456, 606, f), mix(948, 642, f)+4)], 1, 922+i), NN)
    P = spline([(642, 610), (612, 660), (566, 730), (560, 800), (486, 868), (470, 950), (360, 1010), (250, 1080), (60, 1110), (-160, 1230)], 100); s += voile(onde(tronque(P, 0, rampe(50.75, 52.2, t)), t, 10, 7), np.linspace(44, 170, 100), t, VIF, 9, 77, .5, bouts=(.3, 0))
    for i in range(12): x = -20+i*60; h = 40+22*_al(5, i); s += p(f'M{x} 1240Q{x+6*S(t*2+i):.1f} {1240-h*.6:.0f} {x+22+9*S(t*2+i):.1f} {1236-h:.0f}Q{x+14} {1240-h*.4:.0f} {x+16} 1250Z', '#2a0b12')
    return s
def scene_grasse(t):
    if t < 41.64: return grotte(t)
    if t < 46.5: return scene_soupente(t)
    if t < 50.75: return champs(t)
    if t < 51.45: q = douce(50.75, 51.45, t); return dep(0, 420*(1-q), auberge(t))+masque_ciel(t, q)
    if t < 52.4: return auberge(t)
    return rue_torches(t)
def masque_ciel(t, q):
    """On passe par-dessus la colline : elle descend, la mer et l'auberge apparaissent derrière."""
    c = cam20(t); s = colline(c, t, 0, True); s += p(c.poly([(-60, 0, 2), (60, 0, 2), (60, 0, 62), (-60, 0, 62)]), '#1f080d')+rect(-60, c.hy, 1200, 2000, '#1f080d')
    return dep(0, 1500*q, s)


# ------------------------------------------------------------ 23 : une rue en pente, des torches. Son ombre boite sur les façades, la lumière l'encercle
SX, SY, SR = 742, 486, 84
def rue_torches(t):
    c = Cam(-1.6, 2.0, -2.2+.25*(t-52.4), 660, 900, 27); s = fond('#12050a')+rect(-10, -10, 1100, 520, '#26090f'); X = 2.9; k = rampe(53.15, 53.95, t)
    T = [(-2.4, 3.9, 956), (1.5, 3.8, 951), (5.3, 3.6, 952), (8.9, 4.2, 953), (13.1, 3.8, 954), (16.9, 5, 955)]
    def mur_(L): return ''.join(facade(c, lambda u, v, z=z: (X, v, z+u), l, 7.2+.5*(gr % 3), gr, teinte('#170609', '#c0705c', L), teinte('#0f0407', '#7a3229', L), teinte(NN, '#35110f', L), teinte('#0f0407', '#7f2a1f', L), teinte('#170609', RS, L), etage=2.7, larg=1.9, bas=3.2) for z, l, gr in T[::-1])
    s += ''.join(facade(c, lambda u, v, z=z: (-3.6, v, z+u), l, 7+.6*(gr % 2), gr, '#1f090d', '#12050a', NN, '#160609', None, etage=2.7, larg=2, bas=3.2) for z, l, gr in ((14, 5, 963), (9.5, 4.5, 962), (5, 4.5, 961)))
    s += p(c.poly([(-3.6, 0, c.z+1), (X, 0, c.z+1), (X, 0, 22), (-3.6, 0, 22)]), '#2a0c10')+paves(c, -3.5, 2.8, c.z+1.2, 20, '#4a1a1c', 95, 150)
    s += mur_(.18)
    fin = rampe(53.95, 54.32, t); fl = 1+(.05*S(t*17)+.03*S(t*29))*(1-fin); zs = mix(6.4, 4.2, _f(52.3, 54.0, t)); xs, ys = c(X, 2.1, zs); xs, ys = mix(xs, SX, fin), mix(ys, SY, fin); R = mix(mix(620, 330, k), SR, fin)*fl      # la lumière le serre
    disque = el(xs, ys, R, R*1.12, NN).split('/>')[0]; _d = f'M{xs-R:.1f} {ys:.1f}a{R:.1f} {R*1.12:.1f} 0 1 0 {2*R:.1f} 0a{R:.1f} {R*1.12:.1f} 0 1 0 {-2*R:.1f} 0Z'; R2 = R*1.32; _d2 = f'M{xs-R2:.1f} {ys:.1f}a{R2:.1f} {R2*1.12:.1f} 0 1 0 {2*R2:.1f} 0a{R2:.1f} {R2*1.12:.1f} 0 1 0 {-2*R2:.1f} 0Z'
    s += clip(_d2, mur_(.5))+clip(_d, mur_(1)+p(c.poly([(-3.6, 0, c.z+1), (X, 0, c.z+1), (X, 0, 22), (-3.6, 0, 22)]), '#a5584b')+paves(c, -3.5, 2.8, c.z+1.2, 20, RS, 95, 150))
    # l'ombre qui boite, plaquée sur le mur fuyant
    cy = MA.JOINT+(t-52.3)*1.15; arr = rampe(53.6, 53.95, t); a, b = c(X, .05, zs+.45), c(X, .05, zs-.45); h = c.F*4.3/c.d(X, zs); sl = (b[1]-a[1])/(b[0]-a[0]); sx = (b[0]-a[0])/.9*6.6/138
    s += clip(_d2, g(f'matrix({sx:.4f} {sl*sx:.4f} 0 {h/138:.4f} {(a[0]+b[0])/2:.1f} {(a[1]+b[1])/2:.1f})', groupe(MA.figure(cy, grenouille_profil, NN, pose=arr), .93)))
    for sg, x, y0 in ((-1, 150, 900), (1, 960, 1010), (-1, 330, 1080)):              # les torches entrent des deux côtés
        q = rampe(52.75+.12*(x % 5), 53.7, t); X_ = x+sg*(1-q)*620; y = y0+10*S(t*6+x); s += lueur(X_, y-330, 260, .8)+p(cale([(X_-13, y-250), (X_+13, y-250), (X_+9, y+500), (X_-9, y+500)], 3, x), NN)+p(cale([(X_-24, y-290), (X_+24, y-290), (X_+15, y-222), (X_-15, y-222)], 3, x+1), BN)
        f_ = 9*S(t*13+x); s += p(forme([(X_-34, y-292), (X_-44, y-346), (X_-16+f_, y-396), (X_+f_*1.6, y-470, 1), (X_+16+f_*.6, y-398), (X_+42, y-344), (X_+32, y-292), (X_, y-276)]), '#ef9a78')+p(forme([(X_-18, y-292), (X_-20, y-336), (X_+f_*.7, y-404, 1), (X_+20, y-334), (X_+16, y-292)]), PA)
    if fin > 0: s += noir(fin)+lueur(SX, SY, R*2.6, .8*fin)+p(_d, teinte('#ef9a78', PA, fin), op=fin)      # les torches ne sont plus qu'un disque : le soleil bas de la place
    return s
