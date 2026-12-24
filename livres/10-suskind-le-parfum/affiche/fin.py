"""Livre 10 · le carrosse (24), la place en grand (25 à 27), le mur du jardin (28), Paris la nuit (29), le cimetière des Innocents (30 à 35)."""
from base import *
import place as Z, paris as A
from grasse import SX, SY, SR
from marche import en_marche


# ------------------------------------------------------------ 24 : dans le carrosse, derrière lui. Par la portière, la place du plan 1
def cadre_porte(): return [(452, 214), (980, 196), (1000, 930), (440, 946)]
def carrosse_dedans(t):
    L = rampe(54.3, 54.75, t); q = lambda c: teinte(NN, c, L); s = fond(q('#2b0a0e')); vib = 3*S(t*5.3)*S(t*1.9)
    c = Z.Cam(-.6+.05*(t-54), 2.5, 1.5+.22*(t-54.3), SY+222, 1150); vue = Z.place_a(c, t, soleil=(SX, SY, SR), vue_tour=lambda p_: rampe(57.2, 58.0, t)*(-1 if p_[0] > 0 else 1))
    for i in range(7): s += p(cale([(-20+i*66, -20), (30+i*66, -20), (26+i*66, 1400), (-24+i*66, 1400)], 3, 1000+i), q('#3a0f14' if i % 2 else '#330d12'))   # le capiton
    for i in range(6):
        for j in range(8): s += el(38+i*66+(j % 2)*30, 90+j*150, 6, 5, q(RM))
    F = cale(cadre_porte(), 5, 1010); s += p(cale([(404, 160), (1030, 140), (1056, 1420), (384, 1420)], 5, 1011), q(NN))+p(cale([(416, 176), (1018, 156), (1034, 984), (404, 1000)], 4, 1012), q('#6b2320'))+clip(F, dep(0, vib, vue)+(noir(1-L) if L < 1 else ''))
    if L < 1: s += el(SX, SY, SR, SR, PA, op=1-L)
    s += p(cale([(404, 990), (1034, 974), (1050, 1420), (390, 1420)], 4, 1013), q(CF))+p(cale([(452, 1040), (988, 1028), (1000, 1420), (446, 1420)], 4, 1014), q('#541015'))+boite(396, 940, 640, 46, q(RM), 4, 1015)+boite(396, 938, 640, 10, q(RS), 3, 1016)
    s += p(forme([(452, 206, 1), (560, 214), (590, 330), (548, 520), (470, 660), (444, 700, 1), (440, 420)]), q(CA))+p(forme([(500, 210, 1), (560, 214), (590, 330), (548, 520), (520, 570), (556, 420), (546, 300)]), q('#d0525a'))+p(forme([(452, 206, 1), (490, 210), (500, 330), (476, 500), (444, 640, 1), (440, 420)]), q(CF))   # un rideau
    s += p(poly([(440, 960), (1000, 940), (720, 1420), (60, 1420)]), RS, op=.10*L)
    return s
def nuque(t):
    """Lui, de dos, tout près : cheveux noirs mal coupés, col blanc, une épaule plus haute. Une goutte, rose, sur la nuque."""
    L = rampe(54.35, 54.9, t); q = lambda c: teinte(NN, c, L); b = 5*S(t*1.9); s = ''
    D_ = forme([(150, 960-b), (20, 1004-b), (-110, 1100), (-160, 1420, 1), (760, 1420, 1), (716, 1210), (620, 1086-b), (470, 1002-b), (390, 966-b)]); s += p(D_, q(RS))+clip(D_, dep(-9, 7, p(D_, NN)))
    s += p(forme([(196, 800-b), (190, 900-b), (170, 980-b), (420, 986-b), (396, 900-b), (384, 800-b)]), q('#8a4a40'))+p(forme([(330, 800-b), (384, 800-b), (396, 900-b), (420, 986-b), (350, 980-b), (346, 880-b)]), q(RD))
    s += p(forme([(150, 930-b), (190, 912-b), (290, 940-b), (396, 908-b), (440, 940-b), (446, 1010-b), (300, 1050-b), (140, 1016-b)]), q(PA))
    H_ = forme([(286, 470-b), (196, 492-b), (134, 568-b), (122, 672-b), (142, 760-b), (120, 822-b, 1), (176, 812-b), (182, 868-b, 1), (222, 830-b), (252, 884-b, 1), (290, 838-b), (330, 880-b, 1), (356, 824-b), (404, 850-b, 1), (410, 790-b), (448, 772-b, 1), (446, 680-b), (440, 580-b), (384, 496-b)])
    s += p(forme([(436, 668-b), (462, 656-b), (474, 690-b), (460, 734-b), (438, 742-b)]), q(RD))+p(H_, q(RS))+clip(H_, dep(-8, 5, p(H_, NN)))
    u = rampe(56.45, 57.0, t)*(1-rampe(57.35, 57.8, t)); x, y = 352, 884-b
    if u > .01: s += lueur(x, y, 90*u, .8)+p(forme([(x, y-40*u), (x+19*u, y-6*u), (x+22*u, y+13*u), (x, y+30*u), (x-22*u, y+13*u), (x-19*u, y-6*u)]), '#f0b0a6')+el(x-8*u, y+5*u, 5*u, 8*u, PA)
    return s
def plan24(t):
    q = _f(57.35, 58.3, t); f = zoom(1, 3.0, q**1.7)*(1+.075*_f(54.3, 58.3, t)); n = nuque(t)
    P = spline([(366, 880), (420, 800), (500, 830), (600, 720), (700, 760), (780, 600), (742, 500), (690, 440), (760, 380)], 100); k = rampe(56.9, 58.1, t)
    s = carrosse_dedans(t); s = cam2(742, 560, f, s, ox=742, oy=560); s += dep(-1100*q**1.5, 420*q**1.5, cam2(742, 560, f, n, ox=742, oy=560))
    if k > 0: s += cam2(742, 560, f, voile(onde(tronque(P, 0, k), t, 12, 7), np.linspace(26, 130, 100), t, VIF, 9, 81, .5), ox=742, oy=560)
    return s
def grand_voile(t):
    """Le voile passe devant l'objectif : on est dehors, avec lui."""
    k = _f(57.75, 58.85, t)
    if not 0 < k < 1: return ''
    x = mix(-1500, 2300, k); P = spline([(x-1700, 900), (x-900, 600), (x-100, 760), (x+700, 560), (x+1300, 700)], 140); return p(poly(np.r_[P+[0, -1500], (P+[0, 1500])[::-1]]), CA, op=0)+voile(onde(P, t, 30, 4), 2700*np.ones(140), t, (CA, CV, CF, CA, '#e8505a', CA, CV, '#b81826'), 14, 82, .97, .55, bouts=(.0, .0))


# ------------------------------------------------------------ 25 à 27 : depuis l'échafaud, le soleil dans le dos
F25 = Z.semis(-17, 17, 5.2, 54, 1.0, 11)
ENCB = ((NO, '#f3c9b8', RB), (RN, '#f3c9b8', BF), (CN, '#eeb7a5', RM), ('#4a1518', '#f3c9b8', RD), (RB, '#f7ddd0', CF), (NN, '#eeb7a5', CF))
def allee(z): return .95+.055*z
def cam25(t):
    k = douce(62.6, 65.4, t); a = .16*(t-58)
    return Cam(0, 4.35+.5*k, -.4+a+2.2*k, mix(372, -330, k), mix(1020, 1500, k))
def place_b(t):
    c = cam25(t); hy = c.hy; s = fond('#a93f3c')+p(f'M-20 {hy+40}V{hy-190:.0f}C240 {hy-250:.0f} 520 {hy-170:.0f} 760 {hy-225:.0f}S1000 {hy-190:.0f} 1110 {hy-230:.0f}V{hy+40}Z', '#c9635a')+nuages(t-55, '#e6a090', [(220, hy-250, 300, 30), (850, hy-300, 320, 34)], .8)
    if hy > -200:
        s += Z.fond_ville(c, '#e0a493', '#c98474', BF, tour=False)
        pal = (('#eab9a6', RD, BN, BF, '#f9e8de'), ('#c98474', RM, BN, BF, '#f0cfc2')); s += Z.cotes(c, -19, 19, pal, 0)
    s += p(c.poly([(-19, 0, c.z+.6), (19, 0, c.z+.6), (19, 0, 58), (-19, 0, 58)]), Z.SOL2 if 0 else '#dc9f8d')+paves(c, -9, 9, max(3, c.z+2), 40, '#b9705f', 15, 330)
    o = douce(60.95, 62.5, t); part = lambda z, f: douce(63.25+.35*f/6.3+.012*(z-5), 66.1, t)
    pa = c.poly([(-allee(4)*o, 0, max(c.z+.6, 3)), (allee(4)*o, 0, max(c.z+.6, 3)), (allee(56)*o, 0, 56), (-allee(56)*o, 0, 56)]); s += p(pa, '#f7dccd', op=.9)+clip(pa, paves(c, -4, 4, max(3, c.z+2), 40, RD, 16, 160)) if o > .01 else ''
    if t > 65: e_ = 0
    def bouge(q):
        x, z, k, h, cc, f = q; sg = 1 if x >= 0 else -1; w = allee(z)*o; X = sg*(w+abs(x)*(1-w/19)); a = part(z, f); return X-x+.8*a*S(f), 21*a
    voi = lambda q: rampe(58.6+.035*q[1]+.03*abs(q[0]), 59.2+.035*q[1]+.03*abs(q[0]), t)*(1 if q[0] < 0 else -1)*(1-.6*rampe(60.6, 61.2, t))
    vague = lambda q: 1
    s += Z.ombres_foule(c, F25, 1.7, '#5a1f1d', .62, bouge, 1)
    F_ = [q for q in F25 if t < 63.2 or c.d(q[0], q[1]+bouge(q)[1]) > .9]
    loin = [q for q in F_ if q[1] > 17]; pres = [q for q in F_ if q[1] <= 17]; vent = 9
    s += Z.foule(c, loin, t, ENCB, bouge, voi, 2, PA, vent=vent)+voile_place(c, t)+Z.foule(c, pres, t, ENCB, bouge, voi, 2, PA, vent=vent)
    # le bord de l'échafaud : des planches, la barre de fer par terre
    ed = 2.75; pl = c.poly([(-9, 2.7, c.z+.3), (9, 2.7, c.z+.3), (9, 2.7, ed), (-9, 2.7, ed)], .25)
    if pl:
        s += p(pl, '#7a2c25')+''.join(p(c.poly([(x, 2.7, c.z+.3), (x+.03, 2.7, c.z+.3), (x+.03, 2.7, ed), (x, 2.7, ed)], .25), '#4a1712') for x in np.arange(-3.6, 3.7, .42))+p(c.poly([(-9, 2.7, ed), (9, 2.7, ed), (9, 2.45, ed), (-9, 2.45, ed)], .25), BN)+p(c.poly([(-9, 2.71, ed), (9, 2.71, ed), (9, 2.7, ed-.05), (-9, 2.7, ed-.05)], .25), RS)
        r0, r1 = (-1.05, 2.38), (.98, 2.12); n = lambda w, y: [(r0[0], y, r0[1]-w), (r1[0], y, r1[1]-w), (r1[0], y, r1[1]+w), (r0[0], y, r0[1]+w)]
        s += p(c.poly([(x+.05, y, z-.05) for x, y, z in n(.05, 2.7)], .25), NN, op=.6)+p(c.poly([(r0[0], 2.7, r0[1]-.03), (r1[0], 2.7, r1[1]-.03), (r1[0], 2.77, r1[1]-.03), (r0[0], 2.77, r0[1]-.03)], .25), NN)+p(c.poly(n(.03, 2.77), .25), RM)+p(c.poly([(r0[0], 2.775, r0[1]-.03), (r1[0], 2.775, r1[1]-.03), (r1[0], 2.775, r1[1]-.015), (r0[0], 2.775, r0[1]-.015)], .25), RL)
    s += ombre_seule(t); return s
def voile_place(c, t):
    q = rampe(58.2, 60.1, t); v = rampe(63.1, 65.9, t); s = ''
    for i, (pts, w) in enumerate((([(2, 2.6, 5), (-4, 2.5, 9), (-8, 2.7, 15), (0, 2.7, 21), (8, 2.9, 27), (3, 3, 36), (-9, 3.6, 46)], 2.3), ([(-1, 2.7, 6), (5, 2.6, 10), (9, 2.8, 16), (3, 2.7, 24), (-7, 3, 31), (-2, 3.4, 42)], 1.7))):
        pts = [(x, y+2.5*v+.25*S(t*1.5+z*.3), z+24*v) for x, y, z in pts]; P = spline([c(*u) for u in pts], 110); k = np.interp(np.linspace(0, 1, 110), np.linspace(0, 1, len(pts)), [c.F/max(1.2, c.d(u[0], u[2]))*max(.62, min(1, 7/max(1, c.d(u[0], u[2])))) for u in pts]); s += voile(onde(tronque(P, .0, q), t, 11, 9, 2.6, i), w*k*(1-.35*v), t, VIF, 11, 83+i, .55, 2.2, bouts=(.4, 0))
    return s
XO, YO, EO = 540, 1120, 5.2                                                # son ombre : même place, même taille sur la place puis sur le mur
def ombre_seule(t):
    a = douce(61.9, 63.7, t)
    if a <= 0: return ''
    pas_ = 1-rampe(63.3, 63.7, t); c = cam25(t)      # longue, les pieds hors cadre : c'est bien une ombre, pas un homme ; les pavés passent dessus
    return g(f'translate({XO} {mix(2700, 1590, a):.1f}) skewX({-5+1.6*S(t*1.7):.2f}) scale({EO*1.12:.3f} {EO*1.56:.3f})', groupe(MA.figure(MA.JOINT, lambda q: grenouille_dos(q, '#2a0c10'), '#2a0c10', pose=1, face=1, dos=pas_, pw=PI*1.5*(t-61.9)), .86))+(paves(c, -4, 4, max(3, c.z+2), 40, '#6b2a27', 16, 160, .5) if t > 63.6 else '')


# ------------------------------------------------------------ 28 : à l'aube, le mur d'un jardin
YM = 268
def jardin(t):
    s = ''; r = random.Random(28)
    m = cale([(-60, YM), (1160, YM-14), (1160, 1470), (-60, 1470)], 5, 1100); s += p(m, '#c67c6d')
    for i in range(70):
        j = i//7; x = -60+(i % 7)*176+(j % 2)*80+20*_al(1, i); y = YM+46+j*92+10*_al(2, i); w = 96+46*_al(3, i); s += p(cale([(x, y), (x+w, y+5*_al(4, i)), (x+w-6, y+58), (x+6, y+62)], 7, 1101+i), ('#d6917f', '#b96b5d', '#cf8877', '#e0a896')[r.randrange(4)], op=.75)
    s += p(cale([(-60, YM-34), (1160, YM-50), (1160, YM+6), (-60, YM+22)], 6, 1180), '#8a4a40')+p(cale([(-60, YM-36), (1160, YM-52), (1160, YM-38), (-60, YM-22)], 4, 1181), RL)
    s += p(poly([(-20, YM+20), (420, YM+14), (1100, 900), (1100, 1140), (600, 1140), (-20, 560)]), '#f3cdbd', op=.32)
    s += p(cale([(-60, 1118), (1160, 1108), (1160, 1500), (-60, 1500)], 5, 1182), '#4a1a1a')+p(cale([(-60, 1116), (1160, 1106), (1160, 1122), (-60, 1132)], 3, 1183), '#7a3229')
    for i in range(30): x = -20+i*38; h = 34+26*_al(6, i); s += p(f'M{x-8} 1136Q{x+5*S(t*2+i):.1f} {1130-h*.6:.0f} {x+14+7*S(t*2+i):.1f} {1126-h:.0f}Q{x+8} {1130-h*.3:.0f} {x+10} 1138Z', '#35110f')
    return s
def arbres(t):
    """Le jardin derrière le mur : une masse de feuillage, deux cyprès."""
    s = p(forme([(-120, 330, 1), (-130, -260), (40, -420), (190, -330), (330, -470), (520, -360), (700, -480), (880, -350), (1040, -440), (1220, -250), (1210, 330, 1)]), '#35110f')
    for x, h, w in ((250, 1000, 74), (842, 1130, 86)): v = 6*S(t*1.1+x); s += p(forme([(x-w, 330, 1), (x-w*1.1, 330-h*.4), (x-w*.6+v*.5, 330-h*.8), (x+v, 330-h, 1), (x+w*.6+v*.5, 330-h*.8), (x+w*1.1, 330-h*.4), (x+w, 330, 1)]), '#250a0d')
    for i in range(70): x, y = -80+i*17.3, -300+540*(.5+.5*_al(7, i)); a = 5*S(t*1.7+i); s += p(forme([(x-18+a, y+6), (x+a, y-12), (x+22+a, y-2), (x+6+a, y+12)]), ('#5a2320', '#7a3229', '#4a1a1a')[i % 3])
    return s
def branche(t):
    b = 5*S(t*1.6); s = p(forme([(700, YM-30, 1), (672, YM+40), (640, YM+110), (600+b, YM+176), (590+b, YM+172), (626, YM+100), (654, YM+34), (676, YM-30, 1)]), '#35110f')
    for x, y, a in ((676, YM+30, -20), (640, YM+96, 160), (610+b, YM+152, 20)): s += g(f'translate({x} {y}) rotate({a})', p('M0 -5L26 0L0 6Z', '#35110f'))
    for i, (x, y) in enumerate(((700, YM+20), (612, YM+84), (668, YM+120), (574+b, YM+140))): s += p(forme([(x-24, y+4), (x-4, y-14), (x+24, y-6), (x+6, y+14)]), ('#6b2320', '#7a3229')[i % 2])
    return s+''.join(el(x+4*C(m*1.26), y+4*S(m*1.26), 11, 10, c) for x, y in ((716, YM-6),) for m, c in enumerate((RL, PA, RS, RL, PA)))
def plan28(t):
    L = rampe(66.78, 67.1, t); s = jardin(t); d0, f0 = 66.95, 68.95; x, sv = en_marche(t, XO, XO+300, d0, f0, YO, EO*138, elan=.3, frein=.5, costume=lambda q: grenouille_profil(q, '#1a080a'), c='#1a080a')
    br = 68.02; X0, Y0 = 304+5*S(t*1.6), YM+168; ep = (x-21*EO, YO-98*EO); fil = ''
    if t < br: P = spline([(X0, Y0), (mix(X0, ep[0], .5), mix(Y0, ep[1], .5)+mix(70, 0, rampe(66.9, br, t))), ep], 50); fil = voile(onde(P, t, 5*(1-rampe(67, br, t)), 6), mix(26, 9, rampe(66.9, br, t)), t, VIF, 5, 91, .5, bouts=(.6, .6))
    else:
        u = t-br; P = spline([(X0, Y0), (X0+6, Y0+50+20*S(6*u)*math.exp(-2*u)), (X0-10+40*S(5*u)*math.exp(-2*u), Y0+110), (X0+18+60*S(5*u+1)*math.exp(-2*u), Y0+160)], 50); fil = voile(P, 14, t, VIF, 5, 91, .5, bouts=(.7, 0))
        R_ = spline([(ep[0]-10-60*u, ep[1]+90*u), (ep[0]-60-120*u, ep[1]-10+200*u), (ep[0]-130-150*u, ep[1]+30+330*u)], 40); fil += voile(onde(R_, t, 8, 6), 16*(1-rampe(.35, .85, u)), t, VIF, 5, 92, .5) if u < .85 else ''
    s += groupe(sv, .84)+dep(-300, 0, branche(t))+fil
    return s+(noir_sauf(1-L) if L < 1 else '')
def noir_sauf(k): return noir(k)


# ------------------------------------------------------------ 29 : la rue aux Fers, la nuit. Son ombre va droit au cimetière
def cam29(t): u = _f(69.0, 71.35, t); d = zoom(20.5, 1.7, u**1.12); b = (t-68.5)*2*PI*.8; return Cam(.03*S(b), 1.7+.03*abs(S(b)), A.Z_ARC-d, 640, 1000)
def plan29(t):
    c = cam29(t); P = A.NUIT; s = A.rue(c, P, t, 0, lambda k: '#c9614f' if k % 11 == 4 else None)
    f = lambda u, v: (u, v, A.Z_ARC-.02); X, Y = c(0, 1.4, A.Z_ARC); e = c.F/max(.5, A.Z_ARC-c.z); fl = 1+.08*S(t*13)
    s += clip(c.poly([f(*u) for u in arche(.05, 1.16, 4.2)]), lueur(X, Y+1.2*e, 2.4*e*fl, .8, 'braise'))
    zs = c.z+3.4; b = (t-68.5)*2*PI*.8
    s += clip(c.poly([(-5, 0, c.z+.5), (5, 0, c.z+.5), (5, 0, A.Z_ARC), (-5, 0, A.Z_ARC)]), ombre_sol(lambda u, v: c(u*2.1+.10*S(b)*v+.05, 0, zs+v*9.5), NN, .88))      # sa tête passe déjà sous l'arcade
    ce = Cam(c.x+2.95, c.y, c.z-8.6, c.hy, c.F)
    if ce.z < A.ZT-1.1: s += A.etal(ce, t, P, 0)
    return s+noir(rampe(70.85, 71.26, t))
def scene_retour(t):
    if t < 68.65: return arbres_devant(t, 0)
    q = douce(68.65, 69.65, t); return plan29(t)+arbres_devant(t, q) if q < 1 else plan29(t)
def arbres_devant(t, q):
    """On passe par-dessus le mur : le mur, puis le feuillage, descendent ; Paris apparaît derrière, la nuit."""
    n = rampe(68.55, 69.2, t); L = rampe(66.78, 67.1, t); s = (rect(-60, -300, 1200, 700, '#f0c9b9') if q < .001 else '')
    if L < 1: s += noir(1-L)
    a = arbres(t)+(p('M-60 -300H1140V330H-60Z', NN, op=1-L) if L < 1 else '')
    return dep(0, 2050*q, s+dep(0, -150*q, a)+plan28(t))+('' if n <= 0 else '')


# ------------------------------------------------------------ 30 à 35 : le cimetière des Innocents
XG, YG, EG = 540, 1000, 4.75
def feu(x, y, k, t):
    s = lueur(x, y-40*k, 330*k*(1+.05*S(t*15)), .8)
    for i, (dx, h, w, c) in enumerate(((-34, 92, 26, BR), (30, 104, 28, BR), (0, 150, 38, '#ef9a78'), (-14, 92, 22, RL), (12, 74, 18, PA))): a = 12*S(t*(9+i*1.7)+i*2)*k; hh = h*k*(1+.13*S(t*(12+i)+i)); s += p(forme([(x+dx*k-w*k, y), (x+dx*k-w*k*1.05, y-hh*.35), (x+dx*k-w*.3*k+a*.4, y-hh*.7), (x+dx*k+a, y-hh, 1), (x+dx*k+w*.6*k+a*.3, y-hh*.6), (x+dx*k+w*k, y-hh*.25), (x+dx*k+w*.8*k, y)]), c)
    return s+''.join(p(cale([(x-70*k, y-6), (x+66*k, y-20), (x+70*k, y-4), (x-66*k, y+12)], 3, 1200), NN) for _ in (0,))+p(cale([(x-64*k, y-22), (x-58*k, y-34), (x+72*k, y+4), (x+66*k, y+16)], 3, 1201), '#35110f')
def charnier(t, L=1, feu_=1):
    """Le mur des charniers à la lueur d'un petit feu : arcs, crânes rangés sous le toit, dalles."""
    f = L*(1+.045*S(t*14)+.03*S(t*23.7)); q = lambda c, k=1: teinte(NN, c, max(0, min(1, f*k))); s = fond(NN)
    s += p(cale([(-60, 120), (1140, 108), (1140, 1006), (-60, 1010)], 4, 1210), q('#7a3029', .8))
    for i, (rx, ry, c) in enumerate(((640, 640, '#8d3b31'), (500, 520, '#a34c3f'), (370, 400, '#b86150'))): s += p(forme([(540+rx*C(a)*(1+.05*_al(i, k)), 700+ry*S(a)*(1+.05*_al(i+4, k))) for k, a in enumerate(np.linspace(0, 2*PI, 18, endpoint=False))]), q(c), op=.8) if 0 else clip('M-60 120H1140V1006H-60Z', p(forme([(540+rx*C(a)*(1+.05*_al(i, k)), 720+ry*S(a)*(1+.05*_al(i+4, k))) for k, a in enumerate(np.linspace(0, 2*PI, 18, endpoint=False))]), q(c), op=.85))
    r = random.Random(30)
    for i in range(46): x, y = r.uniform(120, 960), r.uniform(190, 960); w = r.uniform(40, 110); s += p(cale([(x, y), (x+w, y+4), (x+w-5, y+r.uniform(26, 40)), (x+4, y+34)], 5, 1220+i), q(('#8d3b31', '#c67463')[i % 2]), op=.38)
    for sg, x in ((-1, 34), (1, 1046)):                                        # deux arcades, noires, d'où ils sortent
        s += p(poly([(x-150, 1010), (x-150, 470)]+[(x-150*C(PI*k/12), 470-150*S(PI*k/12)) for k in range(13)]+[(x+150, 1010)]), q('#c67463'))+p(poly([(x-118, 1010), (x-118, 474)]+[(x-118*C(PI*k/12), 474-122*S(PI*k/12)) for k in range(13)]+[(x+118, 1010)]), NN)
    s += p(cale([(-60, -20), (1140, -20), (1140, 40), (-60, 48)], 4, 1270), q('#250a0d'))+rect(-60, 44, 1200, 84, q('#170609'))
    for i in range(21): x = -20+i*54; y = 96+5*_al(8, i); s += p(forme([(x-19, y), (x-17, y-22), (x, y-32), (x+17, y-22), (x+19, y), (x+11, y+11), (x+9, y+24), (x-9, y+24), (x-11, y+11)]), q(RD, .75))+el(x-7, y-3, 5, 6, NN)+el(x+7, y-3, 5, 6, NN)+p(f'M{x} {y+5}l-3 7h6Z', NN)
    s += p(cale([(-60, 118), (1140, 110), (1140, 146), (-60, 154)], 4, 1271), q(RM))+p(cale([(-60, 116), (1140, 108), (1140, 116), (-60, 124)], 2, 1272), q(RS))
    s += p(cale([(-60, 1002), (1140, 996), (1140, 2400), (-60, 2400)], 4, 1273), q('#2b0c10'))+p(cale([(-60, 1000), (1140, 994), (1140, 1010), (-60, 1016)], 3, 1274), q(RM))
    for i, (x, y, w, h) in enumerate(((60, 1062, 230, 60), (420, 1040, 190, 44), (850, 1070, 260, 64), (250, 1150, 300, 84), (640, 1140, 280, 80))): s += p(cale([(x, y), (x+w, y-6), (x+w*1.12, y+h), (x-w*.10, y+h+6)], 6, 1280+i), q('#401419'))
    for x, y, k in ((150, 1300, 1.15), (968, 1330, 1.35)): s += mets(x, y, k, p(cale([(-14, 60), (14, 60), (12, -230), (-12, -230)], 3, 1290), NN)+p(cale([(-78, -160), (78, -166), (78, -136), (-78, -132)], 3, 1291), NN), 4 if x < 500 else -6)
    return s
def bras_flacon(t): return rampe(71.75, 72.7, t)*(1-.0*t)
def ombre30(t):
    """Son ombre sur le mur : elle lève le flacon et le renverse."""
    l = bras_flacon(t); inc = mix(8, -142, rampe(72.3, 72.95, t))
    return mets(XG, YG, EG, silhouette_dos(leve=max(.012, l), flacon=inc, c=NN))
def coulee(t, op=1):
    """Le parfum, rose, qui devient voile en coulant le long de l'ombre."""
    s = ''; v = 7
    for i, (pts, w, t0) in enumerate((([(566, 372), (516, 352), (462, 420), (398, 540), (420, 690), (384, 840), (372, 992)], 60, 72.75), ([(568, 374), (610, 410), (650, 520), (694, 640), (654, 780), (706, 900), (722, 994)], 56, 72.85), ([(566, 376), (548, 440), (516, 560), (572, 690), (520, 820), (534, 992)], 54, 72.8))):
        q = rampe(t0, t0+1.15, t); s += voile(onde(tronque(spline(pts, 100), 0, q), t, v, 8, 2.6, i), w, t, (ROSEE, CV, ROSEE, '#e8505a', '#f0b8ae', CV, ROSEE), 8, 95+i, .42, 1.8, bouts=(.12, .1)) if q > .01 else ''
    return groupe(s, op)
# les autres : capes, chapeaux crevés, une lame à la ceinture
CB = '#22090c'
def cape(q, c=CB, chap=0, lame=False):
    a, d = q['pan']; s = ''
    if lame: s += p('M12 -58L46 -47L50 -44L44 -44L11 -53Z', c)+p('M9 -62L14 -49L17 -50L12 -63Z', c)
    s += p(poly(lissage([(-4, -113), (-14, -108), (-18, -92), (-19, -66), (-25+a, -16, 1), ((a+d)/2-6, -20), (2, -15, 1), (10, -21), (20+d, -17, 1), (17, -60), (16, -92), (13, -108), (5, -113)], 8)), c)
    t_ = p(poly(lissage([(-6, -108), (-8, -118), (-7, -128), (0, -133), (8, -130), (10, -124), (13.5, -119.5, 1), (10, -117), (9, -111), (4, -107)], 6)), c)
    if chap == 0: t_ += p(poly(lissage([(-20, -124, 1), (-10, -127), (-10.5, -139), (-6, -144.5), (0, -142), (6, -143), (9.5, -137), (10, -127), (21, -121, 1), (8, -121), (-8, -121)], 6)), c)
    elif chap == 1: t_ += p(poly(lissage([(-9, -108), (-13, -120), (-8, -134), (2, -139), (11, -132), (11, -125), (4, -128), (-1, -118), (0, -107)], 6)), c)
    elif chap == 2: t_ += p(poly(lissage([(-17, -122, 1), (-13, -133), (0, -138), (14, -132), (21, -122, 1), (8, -126), (-4, -125)], 6)), c)
    else: t_ += p(poly(lissage([(-9, -118), (-10, -129), (-3, -137), (6, -135), (11, -127), (3, -127), (-3, -122)], 6)), c)
    return s+g(f"rotate({q['tete']+4:.1f} 0 -108)", t_)
def jupe(q, c=CB):
    a, d = q['pan']; return MA.manches(q, c)+p(poly(lissage([(-5, -112), (-12, -106), (-13, -90), (-10, -74), (-19, -46), (-27+a, -6, 1), (0, -3), (27+d, -6, 1), (19, -46), (10, -74), (13, -90), (11, -106), (5, -112)], 8)), c)+g(f"rotate({q['tete']:.1f} 0 -108)", p(poly(lissage([(-6, -106), (-9, -118), (-8, -130), (0, -136), (9, -130), (10, -122), (13, -118, 1), (9, -115), (6, -106)], 6)), c)+el(-9, -128, 6.5, 6, c))
#        côté, arrivée, seconde place, sortie, taille, départ, costume
BANDE = [(-1, 300, 452, 62, 690, 73.75, 0, 0), (1, 782, 632, 1016, 720, 73.85, 1, 1), (-1, 196, 400, 18, 640, 74.35, 2, 0), (1, 892, 690, 1068, 660, 74.5, 3, 0), (-1, 384, 520, 88, 610, 74.1, 4, 0), (1, 690, 570, 992, 640, 74.2, 2, 0), (-1, 108, 350, -50, 700, 74.95, 0, 1), (1, 980, 742, 1136, 690, 75.05, 1, 0)]
def bande(t):
    s = ''
    for i, (sg, x1, x2, x3, h, t0, k, lame) in enumerate(BANDE):
        cos = (lambda q, k=k, l=lame: jupe(q, CB) if k == 4 else cape(q, CB, k, l)); x0 = 34 if sg < 0 else 1046; x0 += sg*40; f1 = t0+1.75+.12*(i % 3)
        if t < t0: continue
        if t < 76.55+.05*i: x, sv = en_marche(t, x0, x1, t0, f1, YG-2+i % 3, h, .3, .6, cos, CB)
        elif t < 78.88+.04*i: x, sv = en_marche(t, x1, x2, 76.55+.05*i, 77.75+.05*i, YG-2+i % 3, h, .4, .5, cos, CB)
        else: x, sv = en_marche(t, x2, x3, 78.88+.04*i, 80.45+.05*i, YG-2+i % 3, h, .4, .6, cos, CB)
        # chacun respire, se balance
        s += g(f'rotate({1.5*S(t*2.2+i*1.7):.2f} {x:.0f} {YG})', sv)
    return s
def masse(t):
    """Une seule masse, qui bouge."""
    k = rampe(77.2, 77.95, t)*(1-rampe(78.8, 79.3, t))
    if k <= 0: return ''
    n = 15; hau = [(mix(560, 540, k)-330*k+660*k*i/(n-1), YG+6-(110+520*S(PI*(i+.6)/(n+.2))**.7+34*S(t*6+i*1.9)+22*S(t*9.3+i*2.7))*k) for i in range(n)]; return p(forme([(540-350*k, YG+6, 1)]+hau+[(540+350*k, YG+6, 1)]), CB)
def police(mots, taille, chemin):
    from fontTools.ttLib import TTFont; from fontTools.pens.svgPathPen import SVGPathPen
    return None
@lru_cache(4)
def _fonte():
    from fontTools.ttLib import TTFont; import glob, os
    return TTFont(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'EBGaramond.ttf'))
@lru_cache(200)
def mot(txt, taille):
    """Un mot en tracés. Renvoie (tracé, largeur)."""
    from fontTools.pens.svgPathPen import SVGPathPen; F = _fonte(); G_ = F.getGlyphSet(); cm = F.getBestCmap(); k = taille/F['head'].unitsPerEm; x = 0; s = ''
    for ch in txt: n = cm[ord(ch)]; pen = SVGPathPen(G_); G_[n].draw(pen); s += f'<path transform="translate({x*k:.2f} 0) scale({k:.5f} {-k:.5f})" d="{pen.getCommands()}"/>'; x += F['hmtx'][n][0]
    return s, x*k
LIGNES = [(('«', 80.32), ('Pour', 80.32), ('la', 80.56), ('première', 80.72), ('fois,', 81.12)), (('ils', 81.44), ('avaient', 81.76), ('fait', 82.0)), (('quelque', 82.24), ('chose', 82.64)), (('par', 82.88), ('amour.', 83.04), ('»', 83.3))]
def citation(t):
    s = ''; y = 420
    for L, T in zip(LIGNES, (88, 88, 88, 116)):
        M = [mot(m, T) for m, _ in L]; e = T*.24; W_ = sum(m[1] for m in M)+e*(len(M)-1); x = 540-W_/2
        for (d, w), (_, t0) in zip(M, L):
            a = rampe(t0-.12, t0+.28, t); 
            if a > 0: s += g(f'translate({x:.1f} {y})', f'<g fill="#2b0a0e" transform="translate(4 5)" opacity="{.6*a:.3f}">{d}</g><g fill="{teinte("#b86150", PA, a)}" opacity="{min(1, a*1.6):.3f}">{d}</g>')
            x += w+e
        y += 112 if T < 100 else 0
    d, w = mot('Patrick Süskind', 52); a = rampe(83.2, 83.75, t); s += g(f'translate({540-w/2:.1f} {y+104})', f'<g fill="{RL}" opacity="{a:.3f}">{d}</g>') if a > 0 else ''
    return s
def cimetiere(t, L):
    s = charnier(t, L)
    if t < 78.0:
        s += groupe(ombre30(t), .95)+coulee(t, 1)
    s += bande(t)
    if t > 77.1: s += masse(t)
    if 77.0 < t < 78.75:                                                  # le rouge s'éteint au milieu
        k = 1-rampe(77.3, 78.7, t); s += voile(onde(spline([(500, 960), (560, 860), (510, 740), (570, 620), (530, 480)], 60), t, 14, 7, 3), 150*k, t, VIF, 9, 99, .5*k+.1, 1.6, op=min(1, k*2)*rampe(77.0, 77.5, t))
    return s


# ------------------------------------------------------------ 35 : le flacon couché, une dernière goutte
GX, GY = 640, 612                                                          # le bord du goulot
def rayon(t): return mix(7, 42, rampe(84.5, 87.4, t))
def flacon_couche(t):
    """Le flacon vide, couché sur une dalle, le goulot dans le vide ; des braises en contrebas."""
    q = lambda c: c; fl = 1+.04*S(t*13); s = p(cale([(-60, -60), (1160, -60), (1160, 1500), (-60, 1500)], 3, 1300), '#2b0c10')
    for i, (x, y, w, h) in enumerate(((-40, 60, 330, 74), (420, 40, 300, 60), (800, 90, 330, 80), (690, 250, 420, 96), (-50, 230, 400, 90), (880, 440, 300, 110))): s += p(cale([(x, y), (x+w, y-6), (x+w*1.1, y+h), (x-w*.08, y+h+6)], 6, 1310+i), '#3a1217')
    s += lueur(880, 1010, 660*fl, .95, 'braise')
    for i in range(30):
        x, y = 640+(i*83)%520+16*_al(10, i), 985+(i*37)%120+16*_al(11, i); r = 26+13*_al(12, i); b = .5+.5*S(t*(2+.4*(i % 4))+i); s += p(forme([(x+r*(1+.25*_al(13, i*7+m))*C(m*PI/3.5), y+r*.72*(1+.25*_al(14, i*7+m))*S(m*PI/3.5)) for m in range(7)], 4), teinte('#4a1512', '#d9573a', b) if i % 3 else teinte('#7f2a1f', '#f2a184', b))
    for i in range(9): u = (t*.42+i*.37) % 1; s += el(760+i*34+22*S(t*1.7+i*2), 960-520*u, 4.2*(1-u), 4.2*(1-u), '#f2a184')
    s += p(cale([(-60, 734), (548, 722), (590, 800), (560, 1500), (-60, 1500)], 6, 1301), '#1c080b')+p(cale([(-60, 734), (548, 722), (590, 800), (-60, 822)], 5, 1302), '#7a3229')+p(cale([(-60, 734), (548, 722), (556, 738), (-60, 752)], 3, 1303), RD)+p(cale([(548, 722), (590, 800), (560, 1500), (536, 1500), (562, 806)], 4, 1304), '#a5564a')
    s += el(420, 738, 170, 9, NN, op=.75)
    F = flacon_forme(); s += g(f'translate({GX-318} {GY-0}) rotate(90) scale(1.9 2.1)', p(F, '#8a4a40')+clip(F, p('M58 -160H12V10H58Z', '#5a2a27')+p('M-62 -92H-38V-8H-62Z', RS, op=.85)+p('M-30 -96H-22V-10H-30Z', RL, op=.7))+p('M-27 -152H27V-139H-27Z', RL))
    return s
def goutte35(t, lum=0):
    """Elle grossit au bord et ne tombe pas."""
    r = rayon(t)*(1+.015*S(t*5)*(1-lum)); X, Y = GX+2, GY+50+r*.9; c = teinte('#e4606a', PA, lum); h = (r*1.9)*(1-lum)
    s = lueur(X, Y, r*3.2, .35+.45*lum)+p(f'M{X-r:.1f} {Y:.1f}C{X-r:.1f} {Y-r*.62:.1f} {X-r*.30:.1f} {Y-max(r, h*.72):.1f} {X:.1f} {Y-max(r, h):.1f}C{X+r*.30:.1f} {Y-max(r, h*.72):.1f} {X+r:.1f} {Y-r*.62:.1f} {X+r:.1f} {Y:.1f}Z', c)+el(X, Y, r, r, c)
    return s+(groupe(p(f'M{X+r*.2:.1f} {Y+r*.86:.1f}A{r*.88:.1f} {r*.88:.1f} 0 0 0 {X+r*.86:.1f} {Y-r*.2:.1f}Q{X+r*.6:.1f} {Y+r*.5:.1f} {X+r*.2:.1f} {Y+r*.86:.1f}Z', ROSEE)+el(X-r*.36, Y-r*.2, r*.15, r*.26, PA), 1-lum))
def descente(t):
    q = douce(83.72, 84.75, t); k = rampe(84.75, 87.6, t); f = zoom(1, 104/42, k); X, Y = GX+2, GY+50+42*.9; n = rampe(87.15, 87.7, t)
    m = lambda s: cam2(X, Y, f, s, ox=mix(X, 610, k), oy=mix(Y, 372, k)); s = ''
    if q < 1: s += dep(0, -1360*q, cimetiere(t, 1)+citation(t))
    return s+dep(0, 1360*(1-q), clip('M-4 -4H1084V1420H-4Z', m(flacon_couche(t)))+noir(n)+m(goutte35(t, rampe(87.05, 87.65, t))))


def scene_fin(t):
    if t < 57.8: return plan24(t)
    if t < 58.32: return plan24(t)+grand_voile(t)
    if t < 66.86:
        s = place_b(t)+grand_voile(t); return s+noir(rampe(66.55, 66.84, t))
    if t < 71.27: return scene_retour(t)
    L = rampe(71.24, 71.6, t)
    if t < 83.75: return cimetiere(t, L)+(citation(t) if t > 80.1 else '')
    return descente(t)
