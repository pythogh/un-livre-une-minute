"""Livre 10 · le cloître (7), le fond du panier (8), Paris vu par le nez (9, 10), la cour et la bougie (11 à 13), l'atelier de Baldini (14)."""
from base import *
import paris as A
from paris import ballot


# ------------------------------------------------------------ 7 : la porte du cloître, vue du dedans. Le panier ne bouge pas, le monde change autour
CC = Cam(0, .46, 0, 560, 1000); ZP = 5.4
def nourrice(q):
    """Bonnet, fichu, jupe large ; pour outils/marche.py."""
    a, d = q['pan']; c = NN
    return MA.manches(q, c)+p(poly(lissage([(-6, -112), (-14, -108), (-16, -94), (-12, -76), (-20, -60), (-29+a, -8, 1), (0, -5), (29+d, -8, 1), (20, -60), (12, -76), (16, -94), (14, -108), (6, -112)], 8)), c)+g(f"rotate({q['tete']:.1f} 0 -112)", p(poly(lissage([(-6, -108), (-9, -116), (-13, -124), (-11, -134), (0, -140), (11, -134), (13, -124), (9, -116), (6, -108)], 8)), c)+p('M-12 -120Q0 -112 12 -120L15 -112Q0 -106 -15 -112Z', c))
def cloitre(t):
    ouv = 1-douce(15.7, 17.85, t); c = CC; f = lambda u, v: (u, v, ZP); s = fond(NN)
    for i, (z, x) in enumerate(((3.1, 2.1), (4.3, 2.25))):              # piliers et nervures, à peine plus clairs que le noir
        fz = lambda u, v, z=z: (u, v, z)
        for sg in (-1, 1): s += pave(c, fz, sg*x-.22, 0, .44, 2.6, '#260b0f', .02, 400+i*3+sg)+pave(c, fz, sg*x-.3, 2.5, .6, .16, '#34111a', .015, 410+i*3+sg)
        s += tr('M'+'L'.join('{:.1f} {:.1f}'.format(*c(x*C(PI*k/20), 2.6+x*.8*S(PI*k/20), z)) for k in range(21)), '#260b0f', .3*1000/z)
    s += pave(c, f, -6, 0, 12, 7, '#1c080c', .02, 420)
    ar = arche(0, .98, 2.95); s += mur(c, f, arche(0, 1.24, 3.2), '#4a1a1c', .02, 421, .4)
    d = c.poly([f(*q) for q in irr(ar, .012, 422, .4)]); w = .98*ouv
    if ouv > .003:
        n = 0; fente = c.poly([(-w, 0, ZP), (w, 0, ZP), (w, 3, ZP), (-w, 3, ZP)])
        ru = rect(0, 0, 1080, 1400, '#f3dacd')+p(c.poly([(-9, 0, 5), (9, 0, 5), (9, 0, 40), (-9, 0, 40)]), RS)+p(c.poly([(-2.2, 0, 14), (-2.2, 0, 26), (-2.2, 9, 26), (-2.2, 9, 14)]), RD)+p(c.poly([(-5, 0, 26), (5, 0, 26), (5, 6.5, 26), (-5, 6.5, 26)]), RV)+p(c.poly([(-5, 6.4, 26), (5, 6.4, 26), (4, 9, 26), (-4, 9, 26)]), RM)
        ru += ''.join(p(c.poly([(x, 2, 25.9), (x+.7, 2, 25.9), (x+.7, 3.6, 25.9), (x, 3.6, 25.9)]), RM) for x in (-1.5, .1, 1.5))+paves(c, -3, 3, 5.5, 20, RD, 4, 60)
        dn = mix(6.3, 12.5, rampe(15.2, 17.9, t)*.55+.45*_f(15.0, 18.2, t)); X, Y = c(.1*S(t)*0+.05, 0, dn); h = 1000*1.62/dn; marche_ = t > 15.4
        ru += p(poly([(X-h*.13, Y), (X+h*.13, Y), (X+h*.2, Y+h*.8), (X-h*.2, Y+h*.8)]), NO, op=.45)+MA.s_eloigne(t, X, Y, taille=h, debut=15.05, cadence=1.7, costume=nourrice, c=NN)
        P = spline([(X-.05*h, Y-.68*h), (X-.22*h, Y-.80*h), (X-.34*h, Y-.62*h), (X-.46*h, Y-.86*h), (X-.62*h, Y-.74*h)], 60); ru += voile(onde(P, t, 6, 6), h*.17, t, (BR, '#c85a45', RD, BR, RS), 6, 8)
        s += clip(d, clip(fente, ru))+clip(d, p(c.poly([(-w, 0, ZP), (w, 0, ZP), (w, 3, ZP), (-w, 3, ZP)]), RL, op=.0))
        sol_ = c.poly([(-w, 0, ZP), (w, 0, ZP), (w*2.1, 0, .45), (-w*2.1, 0, .45)]); s += p(sol_, '#b9705f')+clip(sol_, p(c.poly([(-w*.55, 0, ZP), (w*.55, 0, ZP), (w*1.2, 0, .45), (-w*1.2, 0, .45)]), RS)+paves(c, -3, 3, 1.2, ZP, RM, 6, 80))
        # son ombre, longue, vient jusqu'au panier puis se retire
        if t < 17.9: q = 1-rampe(15.1, 17.3, t); z1 = mix(ZP, 1.25, q); s += clip(sol_, p(c.poly([(-.26, 0, ZP), (.30, 0, ZP), (.34, 0, mix(ZP, z1, .5)), (.24, 0, mix(ZP, z1, .72)), (.26, 0, mix(ZP, z1, .9)), (0, 0, z1), (-.24, 0, mix(ZP, z1, .9)), (-.22, 0, mix(ZP, z1, .72)), (-.34, 0, mix(ZP, z1, .5))]), NN, op=.82))
    # deux battants épais qui se rabattent
    a = math.radians(mix(0, 96, ouv))
    for sg in (-1, 1):
        q = lambda u, v, e=0: (sg*(.98-u*.98*C(a)-e*S(a)), v, ZP-u*.98*S(a)-e*C(a)); top = lambda u: 1.97+math.sqrt(max(0, .98**2-(.98*(1-u))**2)); U = [i/8 for i in range(9)]
        s += p(c.poly([q(1, 0), q(1, 0, .11), q(1, top(1), .11), q(1, top(1))]), RM if ouv > .02 else '#2a0e10')+p(c.poly([q(0, 0), q(1, 0)]+[q(u, top(u)) for u in U[::-1]]), '#2f0f12')+''.join(p(c.poly([q(u, .1), q(u+.018, .1), q(u+.018, top(u)-.06), q(u, top(u)-.06)]), '#190709') for u in (.25, .5, .75))
        for v in (.55, 1.75): s += p(c.poly([q(.05, v), q(.92, v+.02), q(.92, v+.09), q(.05, v+.09)]), '#4a1a1c')
    s += p(c.poly([(-1.4, 0, ZP+.1), (1.4, 0, ZP+.1), (1.4, 0, ZP-.25), (-1.4, 0, ZP-.25)]), RD if ouv > .1 else '#3a1416', op=max(.25, ouv))
    return s
def pan_fixe(t): c = A.cam5(14.75); return c
def scene_cloitre(t):
    """6 → 7 : le linge ne bouge pas. Le marché s'éteint ; quand la lumière revient, il est dans un panier, sur le seuil du cloître."""
    k = rampe(14.3, 14.76, t); c = A.cam5(min(t, 14.8)); X, Y = c(0, 0, A.ZT+.42); e = c.k(0, A.ZT+.42)*.62/200; j = rampe(14.78, 15.5, t)
    s = A.scene_marche(t)+noir(k) if t < 14.8 else cloitre(t)+noir(1-j)
    if t >= 14.8: s += p(forme([(X-160, Y-4, 1), (X+160, Y-4, 1), (X+250, 1420, 1), (X-250, 1420, 1)]), teinte(NN, '#4a1a1c', j*(1-douce(15.8, 17.8, t))))
    lum = max(.03, 1-k) if t < 14.8 else .03+(.12+.85*(1-douce(15.8, 17.8, t)))*j; s += el(X, Y, 130*e, 17*e, NN)
    b = lambda q: teinte(NN, q, lum); d = t >= 14.8; s += mets(X, Y, e, ballot(b(PA), b(RD if d else RS), b(RD), t, b(RB if d else RM), b(NN if d else RN), b(RM if d else RD), osier=d, lum=lum))
    if t > 17.3: s += noir(rampe(17.55, 17.95, t))
    return cam2(540, 900, 1+.075*_f(14.8, 17.95, t), s, ox=540, oy=900)


# ------------------------------------------------------------ 8 : du fond du panier, les odeurs plongent vers nous
def fond_panier(t):
    s = fond(NN); R0 = mix(60, 415, sort(17.85, 18.7, t))*(1+.05*_f(18.5, 20.4, t)); cx, cy = 540+10*S(t*.9), 560+8*S(t*1.2); L = rampe(17.86, 18.25, t)*(1-rampe(20.05, 20.42, t))
    r = lambda a: R0*(1+.012*S(5*a)+.01*S(9*a+1)); O = [(cx+r(a)*C(a), cy+r(a)*.94*S(a)) for a in np.linspace(0, 2*PI, 60, endpoint=False)]; o = poly(O)
    v = rect(-10, -10, 1100, 1400, '#5a2322')                             # la voûte, très haut ; un rai de jour par une haute fenêtre
    for i, a in enumerate((-2.75, -.4, .75, 2.35)): v += p(poly([(cx+18*C(a+1.57), cy-40+18*S(a+1.57)), (cx+700*C(a)+46*C(a+1.57), cy-40+700*S(a)+46*S(a+1.57)), (cx+700*C(a)-46*C(a+1.57), cy-40+700*S(a)-46*S(a+1.57)), (cx-18*C(a+1.57), cy-40-18*S(a+1.57))]), RM)+p(poly([(cx+18*C(a+1.57), cy-40+18*S(a+1.57)), (cx+700*C(a)+46*C(a+1.57), cy-40+700*S(a)+46*S(a+1.57)), (cx+700*C(a)+20*C(a+1.57), cy-40+700*S(a)+20*S(a+1.57)), (cx, cy-40)]), RD)
    v += el(cx, cy-40, 44, 42, RD)+el(cx, cy-40, 26, 25, RM)+p(poly([(cx-150, cy-420), (cx-30, cy-440), (cx+330, cy+420), (cx-60, cy+470)]), RS, op=.30)
    f = [(cx-128+x*.9, cy-300+y*.9) for x, y in ((-46, 90), (-52, -10), (-30, -62), (0, -84), (28, -62), (46, -12), (40, 92))]; v += p(forme(f), PA)+tr(f'M{cx-128} {cy-376}V{cy-216}M{cx-174} {cy-300}H{cx-86}', RM, 7)
    s += groupe(clip(o, v), L)
    ri = 1.0; n = 30                                                       # la vannerie, vue du dedans
    for k in range(7):
        ra, rb = ri, ri*1.27; ri = rb
        for i in range(n):
            a0, a1 = 2*PI*(i+(k % 2)*.5)/n, 2*PI*(i+.86+(k % 2)*.5)/n; q = lambda a, z: (cx+r(a)*z*C(a), cy+r(a)*.94*z*S(a)); c = teinte('#6b3029', NN, min(1, k/5.0+.22*(1-S((a0-1.2)))*.5)); am = (a0+a1)/2
            s += p(poly([q(a0, ra*1.02), q(am, ra*.995), q(a1, ra*1.02), q(a1, rb*.97), q(am, rb*1.0), q(a0, rb*.97)]), c, op=L if L < 1 else 1)
    for k, c, w in ((1.0, RD, 16), (1.03, RM, 14)): s += tr(poly([(cx+r(a)*k*C(a), cy+r(a)*.94*k*S(a)) for a in np.linspace(0, 2*PI, 60, endpoint=False)]), teinte(NN, c, L), w)
    VO = [(2.5, 18.15, ROSE, 1), (-.5, 18.4, CIRE, 2), (.9, 18.65, PIERRE, 3), (-2.2, 18.9, BRUN, 4), (3.6, 19.2, ROSE, 5), (-1.3, 19.45, BRUN, 6), (.2, 19.6, CIRE, 7)]
    for a, t0, cols, gr in VO:
        q = rampe(t0, t0+1.15, t)
        if q > .01: P = spline([(cx+430*C(a), cy+400*S(a)), (cx+270*C(a+.35), cy+250*S(a+.35)), (cx+110*C(a+1.2), cy+100*S(a+1.2)), (cx+260*C(a+2.4), cy+250*S(a+2.4)), (cx+720*C(a+3), cy+760*S(a+3)), (cx+1300*C(a+3.2), cy+1400*S(a+3.2))], 90); s += voile(onde(tronque(P, 0, q), t, 12, 7, ph=gr), np.linspace(26, 26+330*q, 90), t, cols, 8, gr, .45, bouts=(.1, 0), op=1-rampe(20.1, 20.45, t))
    return s
ROSE, CIRE, PIERRE, BRUN = (RS, RL, RV, RL, BR, RS), (PA, RL, '#f3d9cb', RS, PA), (RM, RD, RB, RM, RV), (BR, '#c85a45', BF, BR, RD)


# ------------------------------------------------------------ 9, 10 : la ruelle. Rien n'existe que ce que l'odeur touche
Z0, VIT = 0, 1.55; ZW, ZC = 8.9, 12.0                                       # le passage bas ; la cour derrière
FM = 27.45
def avance9(t): v = max(0, min(t, FM)-26.0); return VIT*(min(t, 26.0)-20.4)+VIT*v-VIT*v*v/(2*(FM-26.0))
def cam9(t): u = t-20.4; b = u*2*PI*.85; ba = 1-rampe(25.6, 26.6, t); return Cam(.035*S(b)*ba, 1.42+.028*abs(S(b))*ba-.20*rampe(24.6, 26.0, t), avance9(t), 620, 900)
def ruelle(c, t, k=1.):
    """k : 1 = tons révélés par l'odeur, 0 = presque noir."""
    q = lambda a: teinte(NN, a, k); s = p(c.poly([(-1.7, 0, c.z+.3), (1.7, 0, c.z+.3), (1.7, 0, ZW), (-1.7, 0, ZW)]), q('#5a2322'))+paves(c, -1.6, 1.6, c.z+.5, ZW, q(RD), 14, 150)
    for sg, Ls in ((-1, ((-2, 3.4, 51), (1.4, 3, 52), (4.4, 3.4, 53), (7.8, 1.1, 54))), (1, ((-2, 2.6, 61), (.6, 3.4, 62), (4, 3.2, 63), (7.2, 1.7, 64)))):
        for z, l, gr in Ls[::-1]:
            f = lambda u, v, z=z: (sg*1.7, v, z+u); s += facade(c, f, l, 6.2+gr % 3, gr, q(RM if sg < 0 else BF), q(RN), q(NN), q(RB), q(RS), etage=2.3, larg=1.6, bas=2.7)
            for i in range(int(l*3)): u, v = l*(.1+.8*(.5+.5*_al(gr, i))), .5+1.6*(.5+.5*_al(gr+5, i)); s += pave(c, f, u, v, .34, .16, q(RD if i % 2 else RB), .02, gr*9+i, op=.7)
    for i in range(3): z = 5.2+i*.34; s += p(c.poly([(-1.7, .13*(i+1), z), (-.75, .13*(i+1), z), (-.75, .13*(i+1), z+.34), (-1.7, .13*(i+1), z+.34)]), q(RS))+p(c.poly([(-1.7, .13*i, z), (-.75, .13*i, z), (-.75, .13*(i+1), z), (-1.7, .13*(i+1), z)]), q(RM))
    for z, h in ((3.6, 3.5), (7.0, 3.9)):                                      # deux arcs enjambent la ruelle
        f = lambda u, v, z=z: (u, v, z); f2 = lambda u, v, z=z: (u, v, z+.5); B = [(-1.75, h-1.2)]+[(-1.45*C(PI*i/10), h-1.2+.95*S(PI*i/10)) for i in range(11)]+[(1.75, h-1.2), (1.75, h+.5), (-1.75, h+.5)]; s += mur(c, f2, B, q(RB), .02, 71, .5)+mur(c, f, B, q(RD), .02, 72, .5)
        for i in range(9): a = PI*(i+.5)/9; s += tr('M{:.1f} {:.1f}L{:.1f} {:.1f}'.format(*c(-1.45*C(a), h-1.2+.95*S(a), z), *c(-1.62*C(a), h-1.2+1.28*S(a), z)), q(RM), max(1.5, 900*.02/max(.4, z-c.z))) if z-c.z > .4 else ''
    x, z = 1.7, 5.6; s += p(c.poly([(x, 3.1, z), (x-.62, 3.1, z), (x-.62, 3.18, z), (x, 3.18, z)]), q(RN))+p(c.poly([(x-.85, 2.55, z), (x-.35, 2.55, z), (x-.35, 3.02, z), (x-.85, 3.02, z)]), q(RL))
    return s
def mur_passage(c, t, k, ciel):
    f = lambda u, v: (u, v, ZW); W_ = [(-3, 0)]+arche(.05, .86, 2.02)+[(3, 0), (3, 5.4), (-3, 5.2)]; q = lambda a: teinte(NN, a, k)
    s = mur(c, f, W_, q('#7a3029'), .02, 81, .6)+mur(c, f, [(-3, 5.1), (3, 5.3), (2.8, 6.7), (-2.8, 6.6)], q(RN), .04, 82)+pave(c, f, -1.2, 3.1, .6, 1.1, q(NN), .02, 83)+pave(c, f, .7, 3.2, .6, 1.1, q(NN), .02, 84)
    P1, P2 = arche(.05, .86, 2.02), arche(.05, 1.04, 2.22); s += mur(c, f, P2+P1[::-1], q(RD), .012, 85, .4)
    fz = lambda u, v: (u, v, ZW+.8); B = arche(.05, .86, 2.02)
    e = ''.join(p(c.poly([(*B[i], ZW), (*B[i+1], ZW), (*B[i+1], ZW+.8), (*B[i], ZW+.8)]), q(RB if i < 6 else RM)) for i in range(len(B)-1)); return s, e
def feu_artifice(t, x, y, t0, r, n, c, gr):
    u = t-t0
    if not 0 < u < 1.5: return ''
    s = lueur(x, y, r*2.3, .85*max(0, 1-u/1.3)*rampe(0, .12, u), 'lueur'); R = r*sort(0, 1.1, u); f = 1-_f(.55, 1.4, u)
    for i in range(n):
        a = 2*PI*i/n+.3*_al(gr, i); l = R*(.72+.28*_al(gr+1, i)); g_ = 60*u*u; x1, y1 = x+l*C(a), y+l*S(a)+g_; x0, y0 = x+l*.62*C(a), y+l*.62*S(a)+g_*.6; s += p(poly([(x0, y0), (x1-4*f*S(a), y1+4*f*C(a)), (x1+5*f*C(a), y1+5*f*S(a)), (x1+4*f*S(a), y1-4*f*C(a))]), c, op=f)
    return s
def bandes(L, c_, f=1.):
    """Le décor n'existe que dans ces ronds."""
    _n[0] += 1; d = ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r*f:.1f}"/>' for x, y, r in L); return f'<clipPath id="bd{_n[0]}">{d}</clipPath><g clip-path="url(#bd{_n[0]})">{c_}</g>' if d else ''
_n = [0]
CHEM = [([(-1.2, .7, 1.2), (-1.35, 1.0, 3), (-1.2, 1.7, 5), (-.5, 1.2, 7), (-.9, 1.5, 9), (-.2, 1.2, 11)], .55, PIERRE, 20.05, 2), ([(1.4, 2.4, 1), (1.3, 1.9, 2.6), (1.45, 2.5, 4.4), (.9, 2.9, 6), (1.3, 2.3, 8), (.4, 1.6, 10.8)], .5, CIRE, 20.5, 3),
        ([(-.9, 3.4, 1.8), (-.2, 3.1, 3.5), (.7, 3.2, 5.2), (1.1, 1.5, 6.6), (.2, .8, 8.4), (.1, 1.1, 11)], .5, ROSE, 21.3, 4)]
VOIE = [(.15, .75, .6), (-.35, .9, 2.4), (.4, 1.15, 4.2), (-.15, .95, 6), (.30, 1.0, 7.8), (.02, .7, 9.4), (-.16, .45, 11), (-.17, .36, ZC)]
def trace(c, pts, t, a, gr):
    """Une odeur dans la ruelle : ligne à l'écran et largeur vraie, coupée devant l'œil."""
    q = np.array(spline3(pts)); lim = c.z+.55; ok = np.where(q[:, 2] <= lim)[0]
    if len(ok) and ok[-1] < len(q)-1: i = ok[-1]; h = (lim-q[i, 2])/(q[i+1, 2]-q[i, 2]); q = np.r_[[q[i]+(q[i+1]-q[i])*h], q[i+1:]]      # coupée exactement au même plan : la ligne ne saute pas
    elif len(ok): return None
    if len(q) < 8: return None
    P = np.array([c(*u) for u in q]); k = c.F/np.array([max(.3, c.d(u[0], u[2])) for u in q]); n = 90; u = np.linspace(0, len(P)-1, n); P = np.c_[np.interp(u, range(len(P)), P[:, 0]), np.interp(u, range(len(P)), P[:, 1])]; k = np.interp(u, range(len(k)), k); P = np.c_[[np.convolve(np.pad(P[:, i], 6, mode='edge'), np.hanning(15)[1:-1]/np.hanning(15)[1:-1].sum(), 'valid') for i in (0, 1)]].T; return onde(P, t, a, 8, ph=gr), k
def halos(c, pts, w, a):
    """Ce que l'odeur touche : des ronds fixés dans la rue, qui s'ouvrent à son passage et se referment près de l'œil. Rien ne saute."""
    q = spline3(pts); N_ = len(q); o = []
    for i in range(N_):
        s_ = 1-i/N_; r = w*rampe(0, .10, a*1.12-s_)*rampe(.35, 1.3, q[i, 2]-c.z)
        if r > .01: X, Y = c(*q[i]); o.append((X, Y, r*c.F/c.d(q[i, 0], q[i, 2])))
    return o
@lru_cache(64)
def _s3(pts):
    a = np.array(pts, float); q = np.r_[[2*a[0]-a[1]], a, [2*a[-1]-a[-2]]]; o = []
    for i in range(1, len(q)-2):
        for h in np.linspace(0, 1, 24, endpoint=False): o.append(.5*((2*q[i])+(-q[i-1]+q[i+1])*h+(2*q[i-1]-5*q[i]+4*q[i+1]-q[i+2])*h*h+(-q[i-1]+3*q[i]-3*q[i+1]+q[i+2])*h**3))
    return np.array(o)
def spline3(pts): return _s3(tuple(pts))
def scene_ruelle(t):
    c = cam9(t); s = fond(NN); pal = rampe(23.5, 24.7, t); ap = rampe(20.4, 20.8, t)
    ciel = rampe(23.4, 24.2, t); X, Y = c(0, 5.4, ZW)
    s += rect(-10, -10, 1100, 700, teinte(NN, '#35101a', ciel))
    if t > 23.5:                                                         # au-dessus des toits, la fête
        s += lueur(560, 300, 520, .30*ciel)
        for x, y, t0, r, n, co, gr in ((610, 210, 23.9, 190, 22, RL, 1), (430, 150, 24.75, 220, 26, PA, 2), (640, 260, 25.5, 200, 22, RS, 3)): s += feu_artifice(t, x, y, t0, r, n, co, gr)
    fe = sum(.5*max(0, 1-(t-t0)/1.0)*rampe(t0, t0+.12, t) for t0 in (23.9, 24.75, 25.5)); amb = .20*ap-.10*rampe(21, 22, t)+.16*ciel+.22*fe*ciel
    d = ZC-c.z; e = 2.2/d; m, ep = mur_passage(c, t, amb+.05, 0)
    XC, YC = c(.0, 1.05, ZC); cour_ = ''
    if t > 21.4:                                                         # la cour est là depuis le début : la lueur de la bougie la fait sortir du noir
        cour_ = g(f'translate({XC:.2f} {YC:.2f}) scale({e:.4f}) translate(-540 -690)', cour(t)+elle(t)+chevelure(t, 0))+(noir(1-rampe(21.4, 24.3, t)) if t < 24.3 else '')
        if ZW+.8-c.z > .25: cour_ = clip(c.poly([(*q, ZW+.8) for q in arche(.05, .86, 2.02)]), cour_)
    s += m+cour_+ep+ruelle(c, t, amb)
    L = []; V = ''
    for pts, w, cols, t0, gr in CHEM:
        q = trace(c, pts, t, 10, gr)
        if q is None: continue
        P, k = q; a = rampe(t0, t0+1.3, t); P = P[::-1]; k = k[::-1]; P2 = tronque(P, 0, a); k2 = np.interp(np.linspace(0, a, 90), np.linspace(0, 1, 90), k); pr_ = rampe(8, 30, int((_s3(tuple(pts))[:, 2] > c.z+.55).sum())); L += halos(c, pts, w*1.25, a); V += voile(P2, k2*w*.62*pr_, t, cols, 8, gr, .4, op=(1-pal)*.95*pr_, bouts=(.2, 0))
    P, k = trace(c, VOIE, min(t, 26.6), 9*(1-rampe(25, 26.4, t)), 1) if t < 26.6 else (np.tile([[540., 700.]], (90, 1))+np.arange(90)[:, None], np.ones(90)); a = rampe(20.9, 22.2, t); P = P[::-1]; k = k[::-1]; P2 = tronque(P, 0, a); k2 = np.interp(np.linspace(0, a, 90), np.linspace(0, 1, 90), k)
    Lr = halos(c, VOIE, .78, rampe(20.9, 22.2, t))
    m1, e1 = mur_passage(c, t, .9, 0); ta = m1+e1+ruelle(c, t, .92); ta0 = m1+ruelle(c, t, .45)
    s += groupe(bandes(L+Lr, ta0, 1.55), .8*(1-.75*pal)*ap)+groupe(bandes(L, ta), (1-pal)*ap)+groupe(bandes(Lr, ta), a*(1-rampe(25.2, 26.5, t)))
    s += cour_
    Q, w_ = queue(t); Q = np.c_[XC+(Q[:, 0]-540)*e, YC+(Q[:, 1]-690)*e]; m = douce(24.6, 26.9, t); s += (groupe(V, ap) if ap < 1 else V)+voile(mix(P2, Q, m), mix(k2*.42, w_*e, m), t, VIF, 10, 1, .5, bouts=(mix(.25, .8, m), .12*m))      # la même mèche, de la ruelle à sa nuque
    return s


# ------------------------------------------------------------ 11 à 13 : la cour, la bougie, les mirabelles
BX, BY = 742, 706                                                          # le pied de la mèche
def flamme(x, y, t, k=1):
    a = 9*S(t*9)+5*S(t*14.3); h = (92+8*S(t*11))*k; return p(f'M{x-19*k:.1f} {y-14*k:.1f}C{x-26*k:.1f} {y-46*k:.1f} {x-6*k+a*.5:.1f} {y-66*k:.1f} {x+a:.1f} {y-h:.1f}C{x+10*k+a*.4:.1f} {y-60*k:.1f} {x+26*k:.1f} {y-44*k:.1f} {x+18*k:.1f} {y-14*k:.1f}Q{x:.1f} {y+4:.1f} {x-19*k:.1f} {y-14*k:.1f}Z', PA)+p(f'M{x-8*k:.1f} {y-10*k:.1f}Q{x-10*k:.1f} {y-34*k:.1f} {x+a*.3:.1f} {y-46*k:.1f}Q{x+11*k:.1f} {y-30*k:.1f} {x+8*k:.1f} {y-10*k:.1f}Z', RS) if k > .02 else ''
def bougie(t, k=1, lum=1):
    q = lambda c: teinte(NN, c, lum); s = p(forme([(BX-74, 858), (BX-40, 846), (BX+40, 846), (BX+74, 858), (BX+40, 872), (BX-40, 872)]), q(RM))+tr(f'M{BX+66} 856C{BX+112} 846 {BX+112} 890 {BX+64} 866', q(RM), 9)
    s += p(cale([(BX-22, 726), (BX+22, 722), (BX+25, 856), (BX-25, 856)], 2, 91), q(RL))+p(cale([(BX-22, 726), (BX-6, 724), (BX-7, 856), (BX-25, 856)], 2, 92), q(PA))+p(forme([(BX+10, 720), (BX+24, 722), (BX+26, 770), (BX+17, 784), (BX+12, 750)]), q(PA)); return s+tr(f'M{BX} 726Q{BX+2} 712 {BX} {BY}', NN, 5)+flamme(BX, BY+2, t, k)
MIR = [(560, 866, 25), (604, 876, 27), (586, 838, 25), (632, 850, 24), (888, 872, 27), (934, 880, 25), (966, 866, 26), (912, 846, 25), (946, 838, 24), (520, 880, 24)]
def mirabelle(x, y, r, a=0, lum=1): q = lambda c: teinte(NN, c, lum); return el(x+5, y+r-3, r, 6, NN, op=.6)+g(f'translate({x:.1f} {y:.1f}) rotate({a:.1f})', el(0, 0, r, r*.96, q(RD))+p(forme([(-r*.2, -r*.9), (r*.7, -r*.6), (r*.88, .1*r), (r*.3, r*.72), (r*.1, -.1*r)]), q(RS))+el(r*.42, -r*.4, r*.17, r*.17, q(PA))+tr(f'M0 {-r*.9:.1f}Q3 {-r*1.25:.1f} 10 {-r*1.4:.1f}', q(RB), 4))
def chevelure(t, k=1):
    """Sa chevelure, de dos : une seule masse souple, qui finit en voile et sort du cadre vers nous."""
    v = 7*S(t*1.4); M = forme([(396, 366), (322, 388), (284, 452), (292, 540), (300, 604), (262, 690), (238+v, 790), (262+v, 880), (300+v*1.4, 985), (356+v*1.6, 930), (404+v*1.5, 1010), (452+v*1.3, 940), (500+v, 985), (532+v*.6, 870), (548, 750), (524, 664), (488, 596), (504, 530), (508, 450), (466, 386)])
    s = p(M, CA)+clip(M, ''.join(voile(onde(spline([(400+dx*.3, 372), (396+dx, 470), (392+dx*1.45, 640), (396+dx*1.7+v, 820), (400+dx*1.5+v*1.4, 1030)], 50), t, 6, 5, 1.6, i), w, t, co, 5, 20+i, .55, 1.0, bouts=(.5, .6)) for i, (dx, w, co) in enumerate(((-84, 90, (CF, CA, CF, CA, CF)), (-46, 84, (CA, CV, CA, CF, CV)), (4, 90, VIF), (52, 84, (CV, '#e8505a', CV, CA, CV)), (88, 62, ('#f07f7a', CV, '#e8505a', CV, RS))))))
    return s+(voile(*queue(t), t, VIF, 10, 1, .5, bouts=(.8, .12)) if k else '')
def queue(t):
    """La mèche qui sort du cadre : c'est elle qu'on suivait dans la ruelle."""
    v = 7*S(t*1.4); P = spline([(440+v, 860), (470+v, 1000), (400, 1130), (520, 1260), (420, 1420), (600, 1560)], 90); return onde(P, t, 14, 6), np.linspace(200, 150, 90)
def cour(t, sans=False, table=True):
    s = rect(-900, -700, 2900, 2800, '#2a0c10')
    s += p(cale([(-900, 120), (2000, 120), (2000, 1010), (-900, 1010)], 4, 101), '#7a2f28')+lueur(BX, BY-40, 640, .95)
    r = random.Random(17)
    for i in range(38): x, y = r.uniform(-200, 1180), r.uniform(190, 830); w = r.uniform(60, 130); s += p(cale([(x, y), (x+w, y+r.uniform(-4, 4)), (x+w, y+r.uniform(30, 46)), (x, y+38)], 5, 110+i), r.choice((BF, BF, RM, '#8d3b31')), op=.5)
    s += boite(-60, 330, 190, 460, '#1b080b', 5, 151)+boite(-60, 310, 214, 26, '#43171a', 4, 152)         # une porte, dans l'ombre
    if not sans and t > 28.55: s += ombre_mur(t)
    s += p(cale([(-900, -700), (2000, -700), (2000, 96), (-900, 96)], 3, 160), '#1a070b')
    s += p(cale([(-300, 40), (1380, 40), (1240, 214), (-160, 214)], 5, 161), '#3c1417')+''.join(p(cale([(-260+i*118, 40), (-206+i*118, 40), (-126+i*104, 210), (-172+i*104, 210)], 4, 162+i), '#54201d') for i in range(13))
    s += boite(-300, 206, 1700, 34, RB, 5, 180)+boite(-300, 230, 1700, 10, RD, 3, 181)
    for x in (24, 1010): s += boite(x, 220, 44, 800, '#2a0d10', 4, 182+x)+boite(x+(36 if x < 500 else -2), 240, 8, 640, RD, 2, 184+x)
    if table:
        s += p(cale([(150, 872), (1120, 862), (1300, 1000), (30, 1010)], 4, 190), RM)+p(cale([(420, 868), (1080, 862), (1200, 960), (360, 968)], 6, 191), RD)+boite(20, 1002, 1300, 44, RB, 4, 192)+rect(-900, 1040, 2900, 1200, '#170609')
        s += ''.join(p(cale([(60+i*250, 1046), (120+i*250, 1046), (110+i*250, 1400), (70+i*250, 1400)], 3, 193+i), '#240a0d') for i in (0, 4))
        s += p(forme([(840, 878), (860, 912, 1), (990, 912, 1), (1012, 876), (930, 892)]), RB)
        for i, (x, y, q) in enumerate(MIR): s += mirabelle(x, y, q)
        x, y, a = roule(t); s += mirabelle(x, y, 27, a) if t < 31 else ''
        s += bougie(t)
    return s
def roule(t):
    """Une mirabelle roule au bord et tombe."""
    u = max(0, t-28.95); x = 660+90*rampe(0, 1.0, u)*u; y = 884+128*_f(0, .85, u)**1.5; a = (y-884)*2.1+(x-660)*1.4
    if u > .85: v = u-.85; y = 1012+120*v+1500*v*v; a += v*300
    return x, y, a
def elle(t):
    """De dos, sans âge : des épaules, un fichu clair, sa chevelure."""
    b = 3*S(t*1.8); s = p(forme([(330, 640+b), (232, 668+b), (176, 742), (160, 880), (150, 1060), (60, 2300, 1), (760, 2300, 1), (650, 1060), (640, 880), (618, 740), (560, 664+b), (470, 638+b)]), '#2c0b10')
    s += p(forme([(560, 664+b), (618, 740), (640, 880), (650, 1060), (640, 1064), (631, 892), (610, 746), (552, 668+b)]), RS)
    return s+p(forme([(330, 640+b), (262, 668+b), (240, 720), (390, 800), (560, 716), (530, 662+b), (470, 638+b)]), RV)
def ombre_mur(t):
    """La fête, derrière lui, projette son ombre : elle monte le long du mur et couvre tout."""
    e = zoom(6.9, 24, rampe(29.65, 30.4, t)); y = mix(1000, 268, rampe(28.55, 29.6, t))-300*rampe(29.7, 30.4, t); return g(f'translate({mix(742, 620, rampe(29.5, 30.4, t)):.1f} {y+134*e:.1f}) scale({e:.3f})', groupe(silhouette_dos(c=NN), .93))
def scene_cour(t):
    if t < 30.45:
        s = cour(t)+elle(t)+chevelure(t); n = rampe(29.75, 30.4, t)
        z = zoom(1.0, 1.05, rampe(27.4, 30.4, t)); s = cam2(BX, 700, z, s, ox=BX, oy=700)
        return s+noir(n)+(groupe(cam2(BX, 700, z, bougie(t), ox=BX, oy=700), _f(29.7, 30.2, t)) if n > 0 else '')
    z = 1.05; k = 1-rampe(30.72, 30.95, t); lum = .42+.58*k; s = fond(NN)
    s += groupe(p(cale([(150, 872), (1120, 862), (1300, 1000), (30, 1010)], 4, 190), teinte(NN, RM, .30+.35*k))+boite(20, 1002, 1300, 44, teinte(NN, RB, .35+.3*k), 4, 192)+lueur(BX, BY-30, 300, .5*k), rampe(30.4, 30.75, t)*(1-rampe(32.2, 32.55, t)))
    s += groupe(bougie(t, k, lum), 1-rampe(32.15, 32.55, t)); return cam2(BX, 700, z, s, ox=BX, oy=700)+fumee(t)
def fumee(t):
    """La fumée de la bougie ; le rouge s'y effile. Puis c'est la vapeur de l'alambic."""
    u = t-30.8
    if u < 0: return ''
    a = rampe(0, .9, u); X, Y = BX, 706; P = spline([(X, Y), (X-14, Y-90), (X+34, Y-200), (X-40, Y-330), (X+30, Y-470), (X-30, Y-640), (X+20, Y-820)], 80); f = 1-rampe(32.9, 33.6, t)
    s = voile(onde(tronque(P, 0, a), t, 13, 8, 2.6), np.linspace(16, 130, 80), t, (RM, RD, RV, RB, RM), 7, 31, .38, 1.4, op=.8*f)
    r = 1-rampe(31.1, 32.35, t); w = 4+190*r
    Q = spline([(300, 1420), (330, 1160), (430, 930), (620, 800), (X-10, Y-60), (X+34, Y-200), (X-40, Y-330), (X+30, Y-470), (X-30, Y-640), (X+20, Y-820)], 110); d = rampe(31.5, 33.0, t)
    if d < .99: s += voile(onde(tronque(Q, d, rampe(30.8, 31.5, t)), t, 12, 8, 2.2), w, t, VIF, 10, 32, .5*r+.1, op=1)
    return s


# ------------------------------------------------------------ 14 : l'atelier de Baldini, sur le pont
def petit_flacon(x, y, k, i, L=1):
    c, d = ((RS, RV), (CF, CA), (RD, RL), (BN, BR), (RL, PA), (CA, CV))[i % 6]
    F = (forme([(-10, -70, 1), (-10, -50), (-26, -38), (-28, -6), (-22, 0, 1), (22, 0, 1), (28, -6), (26, -38), (10, -50), (10, -70, 1)]), forme([(-7, -92, 1), (-8, -60), (-20, -34), (-22, -4), (-16, 0, 1), (16, 0, 1), (22, -4), (20, -34), (8, -60), (7, -92, 1)]), forme([(-14, -56, 1), (-14, -46), (-24, -40), (-24, 0, 1), (24, 0, 1), (24, -40), (14, -46), (14, -56, 1)]))[i % 3]
    return mets(x, y, k, p(F, c)+clip(F, p('M4 -100H40V10H2C16 -14 16 -44 4 -100Z', d))+rect(-9, (-78, -100, -66)[i % 3], 18, 11, NN)+el(-13, -22, 4, 9, PA, op=.8))
GX_, GY_ = 540, 1052                                                          # la gueule du fourneau
def atelier(t):
    s = rect(-60, -60, 1200, 1500, '#5e211f')
    s += p(cale([(-60, 1130), (1160, 1120), (1160, 1440), (-60, 1440)], 4, 201), '#34100f')+lueur(230, 420, 620, .55)
    # la fenêtre et la Seine
    F = forme([(56, 700, 1), (52, 250, 1), (92, 150), (214, 110), (336, 150), (378, 250, 1), (380, 700, 1)]); eau = ''.join(tr(f'M{70+(i*83)%280+8*S(t*2+i):.0f} {520+i*15}h{40+i*4}', RL if i % 2 else RD, 6) for i in range(12))
    vue = rect(0, 0, 420, 760, '#f3dacd')+rect(0, 500, 420, 260, RV)+p('M0 512V430L30 412L58 430V398L96 372L130 398V440L170 420L214 440V404L250 380L290 404V436L340 420L420 440V512Z', RD)+p('M0 560V520H420V560C400 600 370 600 356 560H300C286 604 240 604 226 560H170C156 604 110 604 96 560H60C48 590 20 600 0 590Z', RM)+eau
    s += p(cale([(26, 730), (24, 90), (408, 84), (410, 730)], 5, 202), '#3a1213')+clip(F, vue)+tr('M214 112V700M54 300H378M54 500H378', '#3a1213', 13)+boite(20, 700, 400, 36, RM, 4, 203)+boite(20, 700, 400, 9, RL, 2, 204)
    s += p(poly([(60, 736), (380, 736), (900, 1420), (330, 1420)]), RS, op=.16)
    # les rayons
    for j, y in enumerate((190, 352, 514)):
        s += boite(520, y, 620, 22, '#2a0c0e', 3, 210+j)+boite(520, y, 620, 7, RD, 2, 214+j)
        for i in range(8): s += petit_flacon(562+i*72+5*_al(j, i), y+1, 1.02+.12*_al(j+3, i), i*2+j*3+i//3)
    for i in range(5): x = 470+i*18; s += tr(f'M{x} -10V{70+20*(i % 2)}', RB, 4)+p(forme([(x-22, 60+20*(i % 2)), (x, 150+16*(i % 3)), (x+22, 60+20*(i % 2)), (x, 48)]), (RM, BR, RD)[i % 3])
    # le fourneau de brique et l'alambic de cuivre
    s += p(cale([(286, 880), (800, 874), (830, 1440), (256, 1440)], 5, 220), BF)
    for j in range(11):
        for i in range(6): x = 262+i*98+(j % 2)*46; s += p(cale([(x, 892+j*50), (x+86, 892+j*50), (x+86, 930+j*50), (x, 930+j*50)], 4, 230+j*7+i), (BR, '#92382b', BF)[(i*2+j) % 3]) if x < 740 else ''
    s += p(forme([(330, 880), (322, 800), (380, 712), (480, 676), (600, 676), (704, 712), (760, 800), (752, 880), (540, 912)]), '#c65f49')+p(forme([(330, 880), (322, 800), (380, 712), (452, 684), (396, 760), (386, 884)]), RM)+p(forme([(640, 690), (704, 716), (744, 800), (738, 870), (700, 880), (712, 800), (676, 722)]), RL)
    s += p(forme([(452, 686), (470, 620), (440, 560), (470, 480), (540, 446), (614, 478), (646, 552), (618, 620), (634, 686), (540, 700)]), '#c65f49')+p(forme([(452, 686), (470, 620), (440, 560), (470, 480), (520, 452), (488, 540), (506, 620), (498, 694)]), RM)+boite(444, 664, 200, 26, RB, 3, 240)
    s += p('M622 508C700 470 776 520 838 660L902 866L872 876L806 676C758 566 706 540 640 566Z', '#c65f49')+p('M622 508C700 470 776 520 838 660L902 866L893 869L828 668C770 540 700 492 630 520Z', RL)
    s += mets(890, 1120, 1.5, flacon(.35+.1*_f(32.6, 34, t), RS, ROSEE, PA, RD, None))+boite(770, 1112, 330, 40, '#2a0c0e', 4, 241)+boite(770, 1112, 330, 8, RD, 2, 242)
    u = (t*1.7) % 1; s += el(888, 872+u*u*150, 7, 10, ROSEE) if u < .95 else ''
    M_ = [(404, 1332)]+[(GX_-136*C(PI*i/10), 1030-120*S(PI*i/10)) for i in range(11)]+[(676, 1332)]
    import grasse as K; s += p(cale(M_, 2, 243), NN)+(clip(poly(M_), g(f'translate(540 {CYM}) scale({S14}) translate(-540 -680)', K.grotte(t))) if t > 32.9 else '')+tr(poly(M_), RM, 13); return s
    s += p(cale([(404, 1200)]+[(GX_-136*C(PI*i/8), 1040+118*-S(PI*i/8)) for i in range(9)]+[(676, 1200)], 3, 243), NN)+tr(poly([(404, 1200)]+[(GX_-136*C(PI*i/8), 1040-118*S(PI*i/8)) for i in range(9)]+[(676, 1200)]), RM, 13)
    return s
S14, CYM = .225, 1136
def scene_atelier(t):
    u = _f(32.9, 34.40, t); z = zoom(1, 1/S14, .35*u*u+.65*douce(32.9, 34.40, t)); s = cam2(540, CYM, z, atelier(t), ox=540, oy=mix(CYM, 680, (z-1)/(1/S14-1)))
    return s+noir(1-rampe(32.45, 32.95, t))+fumee(t)
def scene_nuit(t):
    if t < 17.95: return scene_cloitre(t)
    if t < 20.42: return fond_panier(t)
    if t < FM: return scene_ruelle(t)
    if t < 32.5: return scene_cour(t)
    return scene_atelier(t)
