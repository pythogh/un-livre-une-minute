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
def tas(t, lum, dim=1):
    """Des couvertures : c'est lui. Elles respirent. k : il se redresse, elles glissent."""
    b = 5*S(t*2.1); d = forme([(-215, 0, 1), (-204, -46), (-150, -84-b*.4), (-96, -132-b), (-20, -158-b*1.3), (62, -140-b), (112, -98-b*.6), (176, -70), (222, -22), (226, 0, 1)])
    s = p(d, lum)+clip(d, dep(9, 13, p(d, teinte(NN, '#2a0d11', dim))))+clip(d, p(forme([(-150, -70), (-60, -112-b), (40, -92), (120, -40), (30, -50), (-70, -58)]), teinte(NN, '#3d1419', dim))+p(forme([(-60, -30), (50, -46), (170, -26), (60, -6)]), teinte(NN, '#3d1419', dim))); return s
def ombre_grotte(t):
    """Son ombre se redresse : assis, la tête sur les genoux, puis debout. Plus tard il porte la manche à son nez, il se cherche."""
    k = douce(36.7, 37.9, t); ch = rampe(39.0, 39.7, t); Q = MA.squelette(MA.JOINT, pose=1); e = 5.0; Q['tete'] = mix(30, 0, k)+13*ch+1.6*S(t*1.7)
    hy = mix(-15, -56, k); hx = mix(-10, 0, k); a = mix(24, 0, k)+2.5*ch+1.2*S(t*1.3)*k; gx = mix(20, 2, k); gy = mix(-46, -30, k)
    from scene import membre
    s = membre([(hx, hy), (gx, gy), (mix(16, 1, k), -5)], (6.6, 5, 3.5), NN)+p(forme([(mix(12, -3, k), 0, 1), (mix(12, -3, k), -6), (mix(20, 6, k), -6), (mix(27, 12, k), -1.6), (mix(27, 12, k), 0, 1)]), NN)
    b = Q['bras']; E = (3, -103); a1, a2 = math.radians(mix(mix(6, 6, k), 34, ch)), math.radians(mix(mix(38, 12, k), 166, ch)); K = (E[0]+24*S(a1), E[1]+24*C(a1)); M = (K[0]+22*S(a2), K[1]+22*C(a2)); Q['bras'] = b[:1] if k > .5 else []
    haut = g(f'translate({hx:.2f} {hy+56:.2f}) rotate({a:.2f} 0 -56)', grenouille_profil(Q, NN)+membre([E, K, M], (5.8, 4.8, 3.4), NN)); return g(f'scale({-e} {e})', clip('M-90 -190H90V3H-90Z', s+haut))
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
    s = grotte_(t); n = 1-rampe(33.1, 34.2, t); return s+(noir(n) if n > 0 else '')
def grotte_(t):
    k = 1+.05*_f(33, 37, t); pan = 560*douce(36.35, 37.35, t)-510*douce(40.35, 41.7, t); L = 1-rampe(40.4, 41.5, t); q = lambda c: teinte(NN, c, L); s = fond(NN); cx, cy = 590, 520
    B = rocher(0, 0, 268, 318, 501, 24, .11); ann = ''
    for i, (e, c) in enumerate(((3.3, '#1b080b'), (2.6, '#2a0d11'), (2.0, '#40161a'), (1.55, '#642722'), (1.2, '#8e4338'))): ann += p(poly(lissage([(x*e+14*_al(i, 1), y*e*(.92 if i < 3 else 1)+10*_al(i, 2), *z) for x, y, *z in rocher(0, 0, 268, 318, 501+i, 24, .13)], 4)), q(c))
    bo = poly(lissage(B, 4)); m_ = douce(41.2, 41.95, t)
    if m_ > 0: bo = poly(mix(contour(lissage(B, 4)), contour([(x/k, y/k) for x, y in lissage([((q_[0]-540)*1.0, q_[1]-cy, *q_[2:]) for q_ in FEN_E()], 4)]), m_))
    d = clip(bo, dehors(t)+(rect(-700, -700, 1500, 1500, PA, op=rampe(40.7, 41.5, t)) if t > 40.7 else '')+(g(f'scale({1/k:.5f}) translate(-540 {-cy})', groupe(vue_fenetre(t), rampe(41.6, 41.95, t))) if t > 41.6 else ''))      # l'ouverture reste, blanche de jour ; elle prend la forme de la fenêtre
    m = g(f'translate({cx} {cy}) scale({k:.4f})', ann+d)
    s2 = paroi(L*rampe(33.4, 34.6, t))
    s2 = m+s2; ps = L*rampe(33.4, 34.6, t)
    s2 += p(cale([(-500, 946), (340, 930), (900, 934), (1900, 950), (1900, 1500), (-500, 1500)], 12, 530), q('#170609'))+p(forme([(440, 936, 1), (760, 936, 1), (980, 1080), (900, 1240), (420, 1250), (330, 1090)]), teinte(NN, '#5e2320', ps), op=.9)
    if t > 36.6: s2 += g('translate(1300 940)', groupe(ombre_grotte(t), .95))
    s2 += dep(470, 1090, tas(t, teinte(NN, RS, ps), ps)) if L > 0 else ''
    if t > 37.9: s2 += odeurs_grotte(t)
    return s+dep(-pan, 0, s2)


# ------------------------------------------------------------ 19 : une allée de flacons vides mène à la fenêtre. Le soleil les allume un à un
ZF, TB = 8.0, .82                                                            # le mur du fond ; la hauteur de la table
def cam19(t):
    u = _f(44.5, 46.45, t); d = zoom(ZF-.16*(min(t, 44.5)-42), 1.55, .4*u*u+.6*douce(44.5, 46.45, t)); return Cam(0, mix(1.55, 2.35, rampe(44.5, 46.2, t)), ZF-d, 640, 1000)
def FEN(n=9): return [(-1.5, .98), (-1.5, 2.9)]+[(-1.5*C(PI*i/n), 2.9+1.5*S(PI*i/n)) for i in range(1, n)]+[(1.5, 2.9), (1.5, .98)]
def FEN_E(): c = cam19(42); return [(*c(u, v, ZF), 1) if k in (0, 12) else c(u, v, ZF) for k, (u, v) in enumerate(FEN(10))]
def vue_fenetre(t): e = mix(.52, 1, douce(44.5, 46.45, t)); c = cam19(t); Y = c(0, 2.55, ZF)[1]; return g(f'translate(540 {mix(Y, 680, douce(44.9, 46.45, t)):.2f}) scale({e:.4f}) translate(-540 -680)', champs(t))
def f_petit(i, c, d, lum):
    F = (forme([(-10, -88, 1), (-10, -66), (-30, -52), (-34, -10), (-26, 0, 1), (26, 0, 1), (34, -10), (30, -52), (10, -66), (10, -88, 1)]), forme([(-8, -112, 1), (-9, -76), (-24, -46), (-26, -6), (-18, 0, 1), (18, 0, 1), (26, -6), (24, -46), (9, -76), (8, -112, 1)]), forme([(-15, -74, 1), (-15, -62), (-28, -54), (-29, 0, 1), (29, 0, 1), (28, -54), (15, -62), (15, -74, 1)]))[i % 3]
    return F, p(F, c, op=.9)+clip(F, p('M5 -120H46V10H3C18 -16 18 -54 5 -120Z', d, op=.8)+p('M-30 -50H-18V-8H-26Z', lum, op=.9))+tr(('M-14 -88H14', 'M-12 -112H12', 'M-19 -74H19')[i % 3], lum, 7)
FLAC = [(sg*(.56+.05*_al(60, i)), 1.75+i*.46+(.2 if sg > 0 else 0), i*2+(sg > 0), .33*(1+.16*_al(61, i*2+(sg > 0)))) for i in range(13) for sg in (-1, 1) if not (i == 12 and sg > 0)]      # vingt-cinq
def soupente(t):
    c = cam19(t); L = rampe(41.97, 42.7, t); q = lambda a, b=NN: teinte(b, a, L); f = lambda u, v: (u, v, ZF); s = fond(q('#1c080c'))
    for sg in (-1, 1):                                                          # murs de planches, rayons, poutres : tout file vers la fenêtre
        m = lambda u, v, sg=sg: (sg*3.1, v, u); s += p(c.poly([(sg*3.1, -.5, c.z+.3), (sg*3.1, -.5, ZF), (sg*3.1, 5.6, ZF), (sg*3.1, 5.6, c.z+.3)]), q('#3a1216' if sg < 0 else '#2b0d11'))
        for k, v in enumerate((.7, 1.55, 2.4, 3.25, 4.1, 4.95)): s += pave(c, m, c.z+.4, v, ZF-c.z-.4, .045, q('#1c080b'), .012, 640+k, 1.2)
        for k, v in enumerate((1.9, 2.9)):
            s += p(c.poly([(sg*3.08, v, 3), (sg*2.6, v, 3), (sg*2.6, v, ZF-.3), (sg*3.08, v, ZF-.3)]), q('#6b2a26'))+p(c.poly([(sg*2.6, v, 3), (sg*2.6, v+.07, 3), (sg*2.6, v+.07, ZF-.3), (sg*2.6, v, ZF-.3)]), q('#8a4036'))
            for n_ in range(9):
                z = 3.3+n_*.5; X, Y = c(sg*2.8, v+.07, z); e = c.k(sg*2.8, z)*.0032*(1+.2*_al(62+k, n_)) if c.d(0, z) > .5 else 0
                if e: s += mets(X, Y, e, p(f_petit(n_+k, NN, NN, NN)[0], q('#150609')))
    s += p(c.poly([(-3.1, 5.4, c.z+.3), (3.1, 5.4, c.z+.3), (3.1, 5.4, ZF), (-3.1, 5.4, ZF)]), q('#17070a'))
    for k in range(6):
        z = ZF-.5-k*1.3
        if z > c.z+.5: s += p(c.poly([(-3.1, 5.0, z), (3.1, 5.0, z), (3.1, 5.4, z), (-3.1, 5.4, z)]), q('#2b0d11'))+p(c.poly([(-3.1, 5.0, z), (3.1, 5.0, z), (3.1, 5.0, z+.35), (-3.1, 5.0, z+.35)]), q('#7a3229'))
    s += p(c.poly([(-3.1, -.5, ZF), (3.1, -.5, ZF), (3.1, 5.4, ZF), (-3.1, 5.4, ZF)]), q('#3a1216'))
    X, Y = c(0, 2.7, ZF); e = c.F/c.d(0, ZF); s += lueur(X, Y, 3.6*e, .75*L)
    s += mur(c, f, [(u*1.13, 2.7+(v-2.7)*1.10) for u, v in FEN(12)], q('#8a4036'), .015, 650, .5)
    d = c.poly([f(*u) for u in FEN(16)]); s += clip(d, vue_fenetre(t))
    s += pave(c, f, -1.85, .8, 3.7, .2, q(RS), .015, 651)
    # la table, longue, et sa nappe de soleil
    s += p(c.poly([(-1.05, TB, c.z+.25), (1.05, TB, c.z+.25), (1.05, TB, 7.5), (-1.05, TB, 7.5)]), q('#6b2822'))+p(c.poly([(-.36, TB, c.z+.25), (.36, TB, c.z+.25), (.30, TB, 7.5), (-.30, TB, 7.5)]), q('#d98f7c'), op=.9)
    for x in (-.7, .0, .7): s += p(c.poly([(x-.006, TB, c.z+.25), (x+.006, TB, c.z+.25), (x+.006, TB, 7.5), (x-.006, TB, 7.5)]), q('#4a1a18'))
    if c.z+.3 < 3:
        for sg in (-1, 1): s += p(c.poly([(sg*1.05, TB, c.z+.25), (sg*1.05, TB-.09, c.z+.25), (sg*1.05, TB-.09, 7.5), (sg*1.05, TB, 7.5)]), q('#3a1216'))
    for x, z, i, h in sorted(FLAC, key=lambda a: -a[1]):
        D_ = c.d(x, z)
        if D_ < -1.2: continue
        a = rampe(42.55+i*.092, 42.85+i*.092, t); X, Y = c(x, TB, z); e = c.F/max(.35, D_)*h/112
        s += p(c.poly([(x-.09, TB, z), (x+.09, TB, z), (x*1.10+.17, TB, z-1.25), (x*1.10-.17, TB, z-1.25)], .22), teinte(q('#2b0d10'), CV, a), op=.5+.38*a)      # son ombre, qui devient rouge
        if D_ < .35: continue
        F, dd = f_petit(i, teinte(q('#5a2420'), '#df3f49', a), teinte(q('#8a4036'), '#f28d84', a), teinte(q(RS), PA, a)); s += (lueur(X, Y-50*e, 95*e, .55*a, 'lueurr') if a > .02 else '')+mets(X, Y, e, dd)
    s += p(poly([c(-1.5, 4.0, ZF), c(1.5, 4.0, ZF), (1500, 1500), (-420, 1500)]), RS, op=.07*L*(1-rampe(44.8, 46, t)))
    return s
def scene_soupente(t):
    """L'ouverture de la grotte est devenue la fenêtre : même place, même taille."""
    return soupente(t)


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
FILLES = [(-.42, 3.0, 'libre', ROUX, BN, CF, 0), (1.10, 4.2, 'tresse', ROUX2, RM, RB, -3), (-1.92, 5.4, 'chignon', BRUNE, CF, RM, 4), (-.40, 6.6, 'bonnet', ROUX3, RB, BR, 0), (2.60, 6.9, 'libre', ROUX2, BN, RB, -4), (-1.9, 8.9, 'tresse', ROUX, BF, RN, 2), (1.12, 9.6, 'libre', BRUNE, CF, RB, 0), (-3.4, 10, 'chignon', ROUX3, RM, BN, 3), (4.1, 11.5, 'bonnet', ROUX, BN, RB, 0)]
MAISONS = [(-7.6, 11.4, 2), (7.4, 11.6, 2), (-12.0, 8.2, 2), (-6.2, 7.6, 2), (-.2, 8.6, 2), (5.8, 7.7, 2), (11.7, 8.3, 2), (-13.4, 3.8, 2), (-8.0, 3.2, 2), (-2.6, 3.4, 2), (2.9, 3.2, 1), (8.2, 3.3, 2), (13.4, 3.9, 2)]
FENS = [(x+sg*1.22+.12*_al(94, k*3+m), y0+2.55+.15*_al(95, k*3+m)) for k, (x, y0, n) in enumerate(MAISONS) for m, sg in enumerate((-1, 1) if n == 2 else (0,))]
assert len(FENS) == 25
RANG = {k: i for i, k in enumerate(sorted(range(25), key=lambda k: _al(96, k)))}
def eteint(k): return 49.62+RANG[k]*.048
def fenetre(cam, f, x, y, k, t, q):
    """Une fenêtre haute ; le soir, elle s'allume sur une jeune fille de dos, ses cheveux défaits. Puis elle s'éteint."""
    a = rampe(48.6+.03*RANG[k], 49.15+.03*RANG[k], t)*(1-_f(eteint(k), eteint(k)+.26, t)); A_ = arche(0, .66, 2.15, 6); s = mur(cam, f, [(x+u*1.2, y+v*1.06-.06) for u, v in A_], q('#8a4a40', '#4a1a1f'), .02, 800+k, .5)
    c = q(BN, '#0d0406'); c = teinte(teinte(c, '#b8452f', min(1, 2*a)), '#f7cfa9', max(0, 2*a-1)); s += mur(cam, f, [(x+u, y+v) for u, v in A_], c, .015, 830+k, .5)
    if a > .02:
        e = cam.F/cam.d(x, 62); X, Y = cam(x+.10*_al(97, k), y, 62); v = .02*S(t*1.8+k); m = lambda h: teinte('#0d0406', h, min(1, a*1.4)); hc = (CV, CA, '#d9573a', CV, RN)[k % 5]
        F_ = lambda P: forme([(X+u*e, Y-w*e, *z) for u, w, *z in P], 5)
        s += p(F_([(-.44, 0, 1), (-.40, .55), (-.22, .80), (.22, .80), (.40, .55), (.44, 0, 1)]), m('#4a1a1c' if k % 2 else CN))+p(F_([(-.20, 1.10), (-.21, 1.34), (0, 1.50), (.21, 1.34), (.20, 1.10), (.27+v, .72), (.24+v*2, .34), (.06+v*2, .22), (-.12+v*2, .30), (-.27+v, .66)]), m(hc))
    return s
VOL25 = {}
def filets(t):
    """Chaque fenêtre qui s'éteint lâche un filet rouge ; les vingt-cinq filent dans le flacon."""
    s = ''; c = cam20(t)
    for k, (x, y) in enumerate(FENS):
        t0 = eteint(k); a, b = rampe(t0+.45, t0+1.45, t), rampe(t0-.05, t0+1.05, t)
        if b < .01 or a > .985: continue
        X, Y = c(x, y+1.1, 62); sg = 1 if X > 540 else -1; h = 150+70*_al(98, k); P = spline([(X, Y), (X+sg*(24+20*_al(99, k)), Y-h*.6), (mix(X, 540, .35), Y-h), (mix(X, 540, .72)+sg*40, mix(Y-h, 640, .55)), (540+sg*14, 742), (540, 860), (540+sg*10, 1010)], 60)
        s += voile(onde(tronque(P, a, b), t, 9, 6, ph=k), 54, t, VIF, 6, 100+k, .5)
    return s
def fiole(t):
    """Au premier plan, l'appui de la fenêtre et le flacon qui prend leur odeur."""
    k = 1-douce(49.75, 51.0, t)
    if k >= 1: return filets(t)
    d = 640*k; pl = .62*rampe(50.3, 52.35, t); s = dep(0, d, lueur(540, 1060, 330, .75*rampe(50.5, 52.2, t), 'lueurr')+p(cale([(-60, 1196), (1140, 1190), (1140, 2300), (-60, 2300)], 4, 940), NN)+p(cale([(-60, 1194), (1140, 1188), (1140, 1199), (-60, 1206)], 2, 941), RD)+el(540, 1203, 175, 9, NN))
    F = flacon_forme(); s += dep(540, 1202+d, g('scale(2.35)', p(F, '#3a1216', op=.93)))+dep(0, 0, filets(t))
    G_ = p(F, '#7a3229', op=.38)+(clip(F, p(poly([(-90, 20)]+[(-90+i*12, -108*pl/.62*.62*1.0-(3.5*S(t*4+i*.7))) for i in range(16)]+[(90, 20)]), CV, op=.82)+p(poly([(-90, 20)]+[(-90+i*12, -108*pl+7-(3*S(t*3.4+i*.9))) for i in range(16)]+[(90, 20)]), ROSEE, op=.45)) if pl > .01 else '')
    G_ += clip(F, p('M30 -160H90V20H22C44 -30 44 -90 30 -160Z', NN, op=.35)+p('M-46 -84C-54 -60 -54 -30 -46 -14L-36 -16C-42 -34 -42 -62 -34 -86Z', PA, op=.85))+p('M-27 -152H27V-139H-27Z', RL)
    return s+dep(540, 1202+d, g('scale(2.35)', G_))
def soir(n, d, j): return teinte(teinte(n, d, j), '#a83a34', 2.4*j*(1-j))     # le jour baisse par le rouge, pas par le gris
def colline(cam, t, j, seul=False):
    """La colline et la ville au-dessus. j : 1 le jour, 0 la nuit. Vingt-cinq fenêtres."""
    q = lambda d, n: soir(n, d, j); Z = 62; f = lambda u, v: (u, v, Z); s = ''; r = random.Random(21)
    if not seul: s += mur(cam, lambda u, v: (u, v, 120), [(-90, 0), (-90, 16), (-60, 23), (-34, 17), (-6, 25), (22, 18), (50, 27), (90, 19), (90, 0)], q('#d9998a', '#2b0c14'), .6, 700, 6)
    s += mur(cam, f, [(-80, 0), (-80, 3), (-40, 5), (-22, 9.5), (-10, 12.4), (0, 13.6), (11, 12.6), (24, 8.6), (44, 5.4), (80, 3), (80, 0)], q('#b9705f', '#250a10'), .3, 701, 3)
    s += pave(cam, f, -1.9, 11, 3.8, 12, q('#a5584b', '#17060b'), .08, 702)+mur(cam, f, [(-2.2, 22.8), (2.2, 22.8), (1.9, 24.2), (0, 27.4), (-1.9, 24.2)], q(BF, '#10040a'), .06, 703)+mur(cam, f, [(u, v+18.6) for u, v in arche(0, .6, 2.8)], q(BN, '#0b0305'), .03, 704)
    for k, (x, y0, n) in enumerate(MAISONS):
        w, h = 5.3+.3*_al(91, k), 5.6+.5*_al(92, k); m = q(teinte('#c98474', '#e6b5a4', .5+.5*_al(93, k)), teinte('#2b0d15', '#3a141d', .5+.5*_al(93, k)))
        s += pave(cam, f, x-w/2, y0-2, w, h+2, m, .07, 710+k*3)+mur(cam, f, [(x-w/2-.35, y0+h-.05), (x+w/2+.35, y0+h), (x+w/2-.5, y0+h+1.3), (x-w/2+.7, y0+h+1.4)], q(BF, '#14060a'), .06, 711+k*3)
        if k % 3 == 0: s += pave(cam, f, x+1.1, y0+h+.8, .55, 1.3, q(BF, '#14060a'), .03, 760+k)
    for k, (x, y) in enumerate(FENS): s += fenetre(cam, f, x, y, k, t, q)
    for i in range(22): x = -44+i*4.2+1.4*_al(97, i); y = 4.0+6*math.exp(-(x/17.)**2)-.6; s += mur(cam, f, [(x-.7, y), (x+.7, y), (x+.35, y+2.8), (x, y+4.2+_al(98, i)), (x-.35, y+2.8)], q('#8a4a40', '#160609'), .08, 860+i)
    return s
def buisson(c, x, z, i, t, q):
    """Une touffe de la haie : feuillage bombé, jour sur le dessus, fleurs serrées."""
    X, Y = c(x+.012*S(t*1.8+i), 0, z); e = c.F/c.d(x, z)
    if not (-.8*e < X < 1080+.8*e and Y-.7*e < 1400): return ''
    h = .60*(1+.16*_al(35, i)); n = 9 if e > 60 else 6; P = [(-.40, .02), (-.52, -.10)]+[((-.50+k/(n-1))*(1+.05*_al(36, i*11+k)), -h*(.42+.58*S(PI*(k+.6)/(n+.2)))*(1+.10*_al(37, i*11+k))) for k in range(n)]+[(.52, -.10), (.40, .02)]
    s = p(forme([(X+u*e, Y+v*e, *w) for u, v, *w in P], 4), q(('#5a1219', '#64161c', '#50101a')[i % 3], ('#12050a', '#16070b', '#10040a')[i % 3]))
    if e < 26: return s+el(X, Y-h*.62*e, .34*e, .16*e, q((RS, '#d9707a', RL)[i % 3], '#2b0d13'))
    s += p(forme([(X+u*e*.86+.05*e, Y+(v*.80-.10)*e, *w) for u, v, *w in P[2:-2]]+[(X+.36*e, Y-.26*e), (X, Y-.34*e), (X-.34*e, Y-.24*e)], 4), q(('#8f2a2c', '#9c332f', '#84242a')[i % 3], '#1f090e'))
    for k in range(13 if e > 90 else 7):
        u = .42*_al(38, i*17+k); v = -h*(.50+.42*_al(39, i*17+k))*(1-.9*u*u); r = (.050+.016*_al(40, i*17+k))*e; cc = q((PA, RL, '#e8717a', PA, RS)[(i+k) % 5], '#4a1c22')
        s += el(X+u*e, Y+v*e, r, r*.86, cc)+(el(X+u*e+r*.1, Y+v*e+r*.1, r*.42, r*.36, q((RS, RV, CA, RS, RD)[(i+k) % 5], '#35141a')) if e > 110 else '')
    return s
def cam20(t): k = douce(48.35, 49.6, t); return Cam(.10*(t-46.4)*(1-k), mix(1.55, 6.5, k), .32*(t-45.5)*(1-k)+.32*3*k-.5, mix(610, 905, k), zoom(900, 1790, k)*(1+.05*_f(49.2, 52.4, t)))
def champs(t):
    c = cam20(t); j = 1-rampe(48.3, 49.55, t); q = lambda d, n: soir(n, d, j); hy = c.hy
    s = rect(-900, -900, 2900, 3000, q('#f1d3c6', '#240a13'))+p(f'M-900 {hy+60}V{hy-250:.0f}C-300 {hy-330:.0f} 200 {hy-220:.0f} 560 {hy-290:.0f}S1300 {hy-230:.0f} 1990 {hy-300:.0f}V{hy+60}Z', q('#f9e8de', '#4d1720'))+nuages(t, q(PA, '#4f1a20'), [(260, hy-430, 330, 34), (880, hy-520, 300, 38), (520, hy-640, 260, 26), (300, hy-820, 360, 30)], .9)
    s += colline(c, t, j)
    zf = 46; s += p(c.poly([(-60, 0, .6+c.z), (60, 0, .6+c.z), (60, 0, 62), (-60, 0, 62)]), q('#c98474', '#1f080d'))
    for i in range(-16, 17):                                                   # les rangs, un peu tordus
        x = i*1.5+.35; w = .52; s += p(c.poly([(x-w, .5, c.z+.7), (x+w, .5, c.z+.7), (x+w+.2, .5, 24), (x+w, .4, 60), (x-w, .4, 60), (x-w+.2, .5, 24)]), q(('#7a2226', '#8f2a2c', '#7d2025')[i % 3], ('#150508', '#1a070a', '#12040 7'.replace(' ', ''))[i % 3]))
    FLE = [(n_*1.5+.35+.10*_al(33, n_*50+m), 1.5+m*.62*(1+.012*m)+.12*_al(34, n_*50+m), n_*50+m) for n_ in range(-9, 10) for m in range(26)]
    Q = [(z, 0, (x, i_)) for x, z, i_ in FLE if t < 49.7]+[(a[1], 1, a) for a in FILLES]
    for z, ty, a in sorted(Q, key=lambda o: -o[0]):
        d = z-c.z
        if d < .62: continue
        if ty == 0: s += buisson(c, a[0], z, a[1], t, q)
        elif j > .02 or t < 49.7:
            x, z_, co, hc, ro, cs, to = a; X, Y = c(x, 0, z_); m = lambda h_: teinte('#14050a', h_, .12+.88*j); s += mets(X, Y, c.F/d/100, cueilleuse(t, int(z_*10), co, tuple(m(u) for u in hc), m(ro), m(cs), to) if j > .999 else cueilleuse_nuit(t, int(z_*10), co, hc, ro, cs, to, j))
    # leurs odeurs montent et se rejoignent
    k = _f(46.79, 48.4, t)*1.0
    if k > 0 and t < 49.6:
        for n, a in enumerate(FILLES[:5]):
            X, Y = c(a[0], 1.55, a[1]); e = c.F/max(.8, a[1]-c.z)/100; P = spline([(X, Y), (X+30*e, Y-34*e), (X-6*e, Y-84*e), (X+46*e, Y-150*e), (X+20*e, Y-240*e)], 60); s += voile(onde(tronque(P, 0, rampe(46.8+n*.12, 48.2+n*.12, t)), t, 5*e, 6, ph=n), 26*e, t, VIF, 7, 70+n, .45, op=.92*(1-rampe(48.5, 49.4, t)))
    return s
def cueilleuse_nuit(t, i, co, hc, ro, cs, to, j): return cueilleuse(t, i, co, tuple(teinte('#3a0a10', h, .25+.75*j) for h in hc), teinte('#14050a', ro, .1+.9*j), teinte('#14050a', cs, .1+.9*j), to)+(p('M-60 -180H60V10H-60Z', '#14050a', op=0) if 0 else '')


def scene_grasse(t):
    if t < 42.0: return grotte(t)
    if t < 46.45: return scene_soupente(t)
    if t < 52.4: return champs(t)+(fiole(t) if t > 49.5 else '')
    return rue_torches(t)


# ------------------------------------------------------------ 23 : une rue en pente, des torches. Son ombre boite sur les façades, la lumière l'encercle
SX, SY, SR = 540, 452, 168
def rue_torches(t):
    c = Cam(-1.6, 2.0, -2.2+.25*(t-52.4), 660, 900, 27); s = fond('#12050a')+rect(-10, -10, 1100, 520, '#26090f'); X = 2.9; k = rampe(53.15, 53.95, t)
    T = [(-2.4, 3.9, 956), (1.5, 3.8, 951), (5.3, 3.6, 952), (8.9, 4.2, 953), (13.1, 3.8, 954), (16.9, 5, 955)]
    def mur_(L): return ''.join(facade(c, lambda u, v, z=z: (X, v, z+u), l, 7.2+.5*(gr % 3), gr, teinte('#170609', '#c0705c', L), teinte('#0f0407', '#7a3229', L), teinte(NN, '#35110f', L), teinte('#0f0407', '#7f2a1f', L), teinte('#170609', RS, L), etage=2.7, larg=1.9, bas=3.2) for z, l, gr in T[::-1])
    s += ''.join(facade(c, lambda u, v, z=z: (-3.6, v, z+u), l, 7+.6*(gr % 2), gr, '#1f090d', '#12050a', NN, '#160609', None, etage=2.7, larg=2, bas=3.2) for z, l, gr in ((14, 5, 963), (9.5, 4.5, 962), (5, 4.5, 961)))
    s += p(c.poly([(-3.6, 0, c.z+1), (X, 0, c.z+1), (X, 0, 22), (-3.6, 0, 22)]), '#2a0c10')+paves(c, -3.5, 2.8, c.z+1.2, 20, '#4a1a1c', 95, 150)
    s += mur_(.18)
    fin = rampe(53.95, 54.32, t); fl = 1+(.025*S(t*11)+.012*S(t*19))*(1-fin); zs = mix(6.4, 4.2, _f(52.3, 54.0, t)); xs, ys = c(X, 2.1, zs); xs, ys = mix(xs, SX, fin), mix(ys, SY, fin); R = mix(mix(620, 330, k), SR, fin)*fl      # la lumière le serre
    OV = mix(1.12, 1, fin); disque = el(xs, ys, R, R*OV, NN).split('/>')[0]; _d = f'M{xs-R:.1f} {ys:.1f}a{R:.1f} {R*OV:.1f} 0 1 0 {2*R:.1f} 0a{R:.1f} {R*OV:.1f} 0 1 0 {-2*R:.1f} 0Z'; R2 = R*1.32; _d2 = f'M{xs-R2:.1f} {ys:.1f}a{R2:.1f} {R2*OV:.1f} 0 1 0 {2*R2:.1f} 0a{R2:.1f} {R2*OV:.1f} 0 1 0 {-2*R2:.1f} 0Z'
    s += clip(_d2, mur_(.5))+clip(_d, mur_(1)+p(c.poly([(-3.6, 0, c.z+1), (X, 0, c.z+1), (X, 0, 22), (-3.6, 0, 22)]), '#a5584b')+paves(c, -3.5, 2.8, c.z+1.2, 20, RS, 95, 150))
    # l'ombre qui boite, plaquée sur le mur fuyant
    cy = MA.JOINT+(t-52.3)*1.15; arr = rampe(53.6, 53.95, t); a, b = c(X, .05, zs+.45), c(X, .05, zs-.45); h = c.F*4.3/c.d(X, zs); sl = (b[1]-a[1])/(b[0]-a[0]); sx = (b[0]-a[0])/.9*6.6/138
    s += clip(_d2, g(f'matrix({sx:.4f} {sl*sx:.4f} 0 {h/138:.4f} {(a[0]+b[0])/2:.1f} {(a[1]+b[1])/2:.1f})', groupe(MA.figure(cy, grenouille_profil, NN, .86, pose=arr), .93)))
    for sg, x, y0 in ((-1, 150, 900), (1, 960, 1010), (-1, 330, 1080)):              # les torches entrent des deux côtés
        q = rampe(52.75+.12*(x % 5), 53.7, t); X_ = x+sg*(1-q)*620; y = y0+10*S(t*6+x); s += lueur(X_, y-330, 260, .8)+p(cale([(X_-13, y-250), (X_+13, y-250), (X_+9, y+500), (X_-9, y+500)], 3, x), NN)+p(cale([(X_-24, y-290), (X_+24, y-290), (X_+15, y-222), (X_-15, y-222)], 3, x+1), BN)
        f_ = 9*S(t*13+x); s += p(forme([(X_-34, y-292), (X_-44, y-346), (X_-16+f_, y-396), (X_+f_*1.6, y-470, 1), (X_+16+f_*.6, y-398), (X_+42, y-344), (X_+32, y-292), (X_, y-276)]), '#ef9a78')+p(forme([(X_-18, y-292), (X_-20, y-336), (X_+f_*.7, y-404, 1), (X_+20, y-334), (X_+16, y-292)]), PA)
    if fin > 0: s += noir(fin)+lueur(SX, SY, R*2.6, .8*fin)+p(_d, teinte('#ef9a78', PA, fin), op=fin)      # les torches ne sont plus qu'un disque : le soleil bas de la place
    return s
