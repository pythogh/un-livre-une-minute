"""Livre 9 · deuxième relecture : grands noirs, une seule lumière, de la profondeur.
4 à 6 l'eau et l'enfilade · 7 à 10 les phares · 11 à 13 la chambre · 14 à 17, 20, 21, 30 le pont en perspective · 24, 27, 28 le bar · 29 la lampe."""
from commun import *
from commun import _f
import nuit as N
NU, BR = '#0f0b0a', '#241410'                                          # noir profond, brun de nuit


def persp(F, hy, hc):
    """(x, y, z) en mètres → écran. hc : hauteur de l'œil, hy : horizon."""
    def P(x, y, z): z = max(z, .35); return 540+F*x/z, hy+F*(hc-y)/z
    return P
# ------------------------------------------------------------ sa silhouette en points : la même pour lui et pour son ombre
CORPS = [(0, 40), (92, 42), (98, 92), (180, 92), (192, 104), (236, 113), (290, 103), (336, 88), (358, 52), (376, 30), (396, 33), (420, 34), (438, 25), (447, 9)]
CHAPO = [(-74, 3), (-66, 10), (-43, 5), (-43, 24), (-36, 50), (-20, 57), (-2, 50), (18, 58), (36, 50), (43, 24), (43, 5), (66, 10), (74, 3), (58, -9), (0, -14), (-58, -9)]
def dense(P, n=5): return [(a[0]+(b[0]-a[0])*i/n, a[1]+(b[1]-a[1])*i/n) for a, b in zip(P, P[1:]+P[:1]) for i in range(n)]
def salut(k):
    """Trois formes : corps, bras, chapeau. k = 0 couvert, 1 chapeau levé."""
    corps = lissage([(-w, h) for h, w in CORPS]+[(w, h) for h, w in CORPS[::-1]], 4)
    a = math.radians(-24*k); cx, cy = 78*k, 414+118*k; ch = [(cx+x*C(a)-y*S(a), cy+x*S(a)+y*C(a)) for x, y in lissage(CHAPO, 4)]
    if k < .02: return [corps, ch]
    ep, co, ma = (72, 330), (mix(104, 158, k), mix(240, 372, k)), (mix(100, 112, k), mix(190, 528, k)); br = []
    for sg in (1, -1):
        for (x, y), (u, v), l in ((ep, co, 24), (co, ma, 18)) if sg == 1 else ((co, ma, 18), (ep, co, 24)):
            n = math.hypot(u-x, v-y); nx, ny = -(v-y)/n*l*sg, (u-x)/n*l*sg; br += [(x+nx, y+ny), (u+nx*.8, v+ny*.8)] if sg == 1 else [(u+nx*.8, v+ny*.8), (x+nx, y+ny)]
    return [corps, br, ch]
def silhouette(k, f, c, ruban=None):
    s = ''.join(p(poly([f(*q) for q in dense(P)]), c) for P in salut(k))
    if ruban: a = math.radians(-24*k); cx, cy = 78*k, 414+118*k; s += p(poly([f(cx+x*C(a)-y*S(a), cy+x*S(a)+y*C(a)) for x, y in ((-43, 4), (-43, 19), (0, 11), (43, 19), (43, 4), (0, -5))]), ruban)
    return s


# ------------------------------------------------------------ 4 : la plume touche l'eau, son reflet se défait en ronds
SOL4 = (540, 745, 300)
def anneau_clip(x, y, r0, r1): return f'M{x-r1:.1f} {y}a{r1:.1f} {r1:.1f} 0 1 0 {2*r1:.1f} 0a{r1:.1f} {r1:.1f} 0 1 0 {-2*r1:.1f} 0Z'+(f'M{x-r0:.1f} {y}a{r0:.1f} {r0:.1f} 0 1 1 {2*r0:.1f} 0a{r0:.1f} {r0:.1f} 0 1 1 {-2*r0:.1f} 0Z' if r0 > 1 else '')
def plan4(t):
    x, y, R = SOL4; u = t-6.55; casse = rampe(6.55, 8.1, t); part = rampe(7.7, 8.35, t); s = fond(NU)
    s += eau(120, 1390, t, (BR, '#1d1412', EN), 12, 46, w=(4, 9), l=(80, 190))
    R = mix(R, 150, rampe(7.75, 8.35, t)); im = el(x, y, R, R, PA)+dep(0, -900*part, g(f'translate({x} -150) scale(2.05 -2.05)', clamence(lum=RO, dx=5, detail=None)))
    if u <= 0: s += im
    else:                                                             # chaque couronne d'eau décale un peu l'image, puis tout se calme
        n = 13; q = 64
        for i in range(n):
            front = rampe(i*.055, i*.055+.35, u); A = 46*front*casse*(1-rampe(7.75, 8.4, t)); a = i*2.3+u*2.2; s += clip(anneau_clip(x, y+40, i*q, (i+1)*q+.8), dep(A*C(a), A*.55*S(a*1.3), im))
        for i in range(4):
            v = u-i*.22
            if v > 0: r = 560*v**.75; e = 13*math.exp(-v*1.1); s += tr(rond(x, y+40, r), RO if i % 2 else RC, e) if e > .6 and r > 3 else ''
    f = 1-_f(6.0, 6.55, t); s += mets(x+36*S(t*5)*f, y+40-430*f, .8, plume(1), 20*S(t*5+1)*f-12) if u < .9 else mets(x+30*(u-.9), y+40, .8*(1-rampe(.9, 1.4, u))+.01, plume(1), -12)
    return s


# ------------------------------------------------------------ 5, 6 : l'enfilade. Une arche après l'autre, le soleil au bout, lui au milieu
HOR = 745
def enfilade(t, k=1, nuit=0):
    """k : la lumière monte. nuit : elle s'en va."""
    P = persp(760, HOR, 1.72); av = 1.25*(t-8.35)+2.6*rampe(10.8, 12.3, t); L = lambda c: teinte(teinte(NU, c, k), NU, nuit)
    s = fond(L(RO)); x, y, r = 540, HOR, 150; yf = mix(HOR+170, P(0, 0, 23.4-av)[1], rampe(8.4, 9.1, t))
    s += p(poly([(-20, 420), (1100, 330), (1100, 420), (-20, 500)]), L(RC), op=.8)
    if not nuit: s += el(x, y, r, r, PA)
    s += rect(-10, yf, 1100, 700, L(RN))+p(poly([(540-r, yf), (540+r, yf), (1000, 1400), (80, 1400)]), L(RO))+p(poly([(540-r*.6, yf), (540+r*.6, yf), (790, 1400), (290, 1400)]), L(RC))
    a = 4.4; Z = sorted((z for z in (4.7*i+3-av for i in range(-1, 5)) if z > .7), reverse=True)
    for j, z in enumerate(Z):
        q = max(0, min(1, (z-2)/18)); face = teinte(NU, RN, q); chant = teinte(RF, RO, q)
        for z_, c, da in ((z+1.5, chant, 0), (z, face, 0)):
            pts = [P(-a, 0, z_), P(-a, 6.2, z_)]+[P(a*C(PI-PI*i/18), 6.2+a*S(PI*i/18), z_) for i in range(1, 18)]+[P(a, 6.2, z_), P(a, 0, z_)]
            s += pair('M-2000 -4000H3080V4000H-2000Z'+poly(pts+[P(a, -30, z_), P(-a, -30, z_)]), L(c)) if z_ != z else ''
            if z_ == z: s += pair('M-2000 -4000H3080V4000H-2000Z'+poly(pts+[P(a, -30, z_), P(-a, -30, z_)]), L(c))
        (x0, y0), (x1, y1) = P(-a, 4.9, z), P(-a, 5.3, z); w = 760/z
        for sg in (-1, 1): X = 540+sg*a*w; s += p(f'M{X-sg*.16*w:.1f} {P(0, 6.35, z)[1]:.1f}H{X+sg*4*w:.1f}V{P(0, 5.95, z)[1]:.1f}H{X-sg*.16*w:.1f}Z', L(chant))+p(f'M{X-sg*.13*w:.1f} {P(0, .55, z)[1]:.1f}H{X+sg*4*w:.1f}V{P(0, 0, z)[1]:.1f}H{X-sg*.13*w:.1f}Z', L(chant))
    return s
def taille6(t): return mix(9.2, 4.7, rampe(8.4, 12.0, t))            # à quelle distance il marche devant nous
def scene_enfilade(t):
    k = rampe(8.35, 9.0, t); s = enfilade(t, k); d = taille6(t); e = 760*1.80/474/d; y = HOR+760*1.72/d; m = 1-sort(8.35, 9.05, t); pas = t*8.2
    b = abs(S(pas))*5; s += p(ombre(lambda a, h: (540+a*760*1.80/474/(1/(1/d+(1/1.1-1/d)*(h/474))), HOR+760*1.72*(1/d+(1/1.1-1/d)*(h/474)))), NU, op=.95*k)
    return s+clip('M-20 -20H1100V%.0fH-20Z' % mix(HOR+140, 1400, k), mets(540+4*S(pas), y-b+330*m, e, clamence(pas, lum=RO, detail='#2c2422', vent=5*S(pas*.5))))


# ------------------------------------------------------------ 7 à 10 : la rue, la nuit. Deux phares, une canne blanche, son ombre qui salue
PF = persp(820, 610, 1.55)
ZL, ZV = 4.4, 5.1
def lev(t): return douce(15.75, 16.75, t)
def phares(t, ar=1):
    """ar : la voiture arrive et s'arrête."""
    s = fond(NU); q = ar; r = 20+22*q; dx = mix(0, 178, q); yl = mix(HOR-40, 640, q)
    # la voiture, une masse à peine cernée
    s += p('M240 880C226 730 252 664 318 648C338 500 372 430 460 416H620C708 430 742 500 762 648C828 664 854 730 840 880Z', BR, op=q)+p('M356 640C372 520 402 466 468 456H612C678 466 708 520 724 640Z', '#a33f12', op=q)+tr('M318 648C338 500 372 430 460 416H620C708 430 742 500 762 648', RF, 5, q)
    s += ''.join(tr(f'M{470+i*20} 676V812', RF, 4, .8*q) for i in range(8))+rect(262, 830, 556, 20, RN, op=q)
    # la lumière au sol : deux nappes franches qui s'ouvrent vers nous
    yb = PF(0, 0, ZV)[1]
    for sg in (-1, 1): X = 540+sg*dx; s += p(poly([(X-26, yb-6), (X+26, yb-6), (540+sg*mix(300, 1010, q), 1400), (540-sg*mix(20, 160, q), 1400)]), RF, op=.95*q)
    s += p(poly([(540-dx*.8, yb-2), (540+dx*.8, yb-2), (960, 1400), (120, 1400)]), RO, op=q)
    for sg in (-1, 1): X = 540+sg*dx; s += p(poly([(X-r*.7, yl), (X+r*.7, yl), (X+sg*430, 1400) if sg > 0 else (X+240, 1400), (X-240, 1400) if sg > 0 else (X-430, 1400)]), RC, op=.20*q)
    # passage clouté : deux rangs de clous, en travers
    for z in (3.75, 2.15):
        for i in range(-9, 10): X, Y = PF(i*.42+.1, 0, z); w = 820*.10/z; s += el(X, Y+3, w, w*.36, NU, op=q)+el(X, Y, w, w*.36, PA, op=q)
    lum = 1+.05*S(t*9)
    for sg in (-1, 1): X = 540+sg*dx; s += el(X, yl, r*1.75*lum, r*1.75*lum, RF, op=q)+el(X, yl, r*1.35, r*1.35, RO)+el(X, yl, r, r, PA)
    return s
def lui_phares(t, ar=1):
    k = lev(t); d = mix(taille6(12.2), ZL, ar); e = mix(760*1.80/474/d, 820*1.80/474/ZL, ar); y0 = mix(HOR+760*1.72/d, PF(0, 0, ZL)[1], ar); o = 5*S(t*1.9)
    sol = lambda a, h: PF((a/474*1.8+o*.002*h/100)*(1+.12*h/474), 0, 1/(1/ZL+(1/1.02-1/ZL)*(max(0, h)/560)**1.1))
    s = silhouette(k, sol, NU) if ar > .5 else ''
    return clip('M-20 %.0fH1100V1400H-20Z' % (y0-4), s)+silhouette(k, lambda a, h: (540+a*e, y0-h*e-(2*S(t*2.6) if h > 200 else 0)), NU, RO)
def canne(t):
    """Elle entre par la gauche et tâte le sol ; elle traverse l'ombre sans rien remarquer."""
    q = _f(12.8, 19.8, t); x = mix(30, 730, q)-260*(1-sort(12.7, 13.6, t))+46*S(t*4.6); lv = 24*abs(C(t*4.6)); y = 1130-lv; X0, Y0 = x-1050, y-1425; s = ''
    s += p(poly([(x-6, 1136), (x+16, 1142), (x-420, 1252), (x-440, 1232)]), NU, op=.8)
    for w, c in ((40, NU), (27, PA)): s += tr(f'M{X0:.0f} {Y0:.0f}L{x:.0f} {y:.0f}', c, w)
    return s+tr(f'M{X0+10:.0f} {Y0-4:.0f}L{x+6:.0f} {y-6:.0f}', EC, 7)+tr(f'M{x-70:.0f} {y-95:.0f}L{x:.0f} {y:.0f}', RO, 27)+tr(f'M{x-8:.0f} {y-10:.0f}L{x:.0f} {y:.0f}', NU, 27)
def rideau_noir(x0, x1, t, n=5, sg=1):
    w = (x1-x0)/n; s = rect(x0, -20, x1-x0, 1400, RF)
    for i in range(n):
        x = x0+i*w; d = w*.12*S(t*1.6+i); s += p(f'M{x+w*.1:.1f} -20C{x+w*.02+d:.1f} 450 {x+w*.2-d:.1f} 900 {x+w*.1+d:.1f} 1380H{x+w*.5+d:.1f}C{x+w*.62-d:.1f} 900 {x+w*.42+d:.1f} 450 {x+w*.5:.1f} -20Z', RO)+p(f'M{x+w*.72:.1f} -20C{x+w*.66+d:.1f} 450 {x+w*.8:.1f} 900 {x+w*.7+d:.1f} 1380H{x+w+1:.1f}V-20Z', NU)
    return s
def tetes(t, q):
    s = ''; r = random.Random(5)
    for j, (y, k, n, c) in enumerate(((1120, 1.0, 9, BR), (1250, 1.45, 7, '#170f0d'), (1420, 2.0, 5, NU))):
        for i in range(n):
            x = 540+(i-(n-1)/2)*(142+58*j)+38*(j % 2)-19; Y = y+420*(1-sort(j*.10, .75+j*.1, q))+7*S(t*3.1+i*1.7+j); f = (i*2+j) % 4
            b = p('M-104 230C-104 96 -66 62 -26 50V10H26V50C66 62 104 96 104 230Z', c)+el(0, -26, 45, 54, c)
            b += [p('M-40 -62H40L36 -148H-36ZM-66 -66Q0 -48 66 -66L60 -54Q0 -36 -60 -54Z', c), el(0, -84, 27, 24, c), dep(0, -46, p(poly(lissage([(a, -b_) for a, b_ in CHAPO], 4)), c)), ''][f]
            s += mets(x, Y, k, dep(5, -3, g('', b.replace(c, RF))) if j < 2 else '')+mets(x, Y, k, b)
    return s
def scene_phares(t):
    q = rampe(19.5, 20.75, t); z = 1-.20*q+.035*_f(12.75, 19, t); s = phares(t)+lui_phares(t)+(canne(t) if t > 12.9 else '')
    s = rect(-10, -10, 1100, 1400, NU)+cam(540, 640, z, s)
    if q > 0:
        f = _f(21.02, 21.58, t); f = f*f*(3-2*f); l = 172*rampe(0, .8, q)+(520-172)*f; s += tetes(t, q)+rideau_noir(-240+l, l, t, 4)+rideau_noir(1080-l, 1320-l, t+1, 4)
        if f < 1: s += dep(0, -230*(1-rampe(.1, .9, q)), rect(-10, -20, 1100, 96, RF)+''.join(p(f'M{-20+i*125} 70H{105+i*125}C{98+i*125} 176 {-13+i*125} 176 {-20+i*125} 70Z', RO)+p(f'M{52+i*125} 70H{105+i*125}C{101+i*125} 146 {70+i*125} 160 {52+i*125} 150Z', RF) for i in range(9)))
        else: s += dep(0, 0, rect(-10, -20, 1100, 96, RF)+''.join(p(f'M{-20+i*125} 70H{105+i*125}C{98+i*125} 176 {-13+i*125} 176 {-20+i*125} 70Z', RO)+p(f'M{52+i*125} 70H{105+i*125}C{101+i*125} 146 {70+i*125} 160 {52+i*125} 150Z', RF) for i in range(9)))
    return s


# ------------------------------------------------------------ 11 à 13 : la chambre noire. Une fente devient une diagonale de lumière.
MIR = (1640, 600, 318)
def lumiere11(t):
    """Fente du rideau, puis nappe oblique qui traverse tout le mur."""
    q = rampe(21.62, 22.35, t); A = [(522, -400), (558, -400), (558, 1800), (522, 1800)]; B = [(760, -400), (2900, -400), (2300, 1800), (-140, 1800)]; return [(mix(a[0], b[0], q), mix(a[1], b[1], q)) for a, b in zip(A, B)]
def buste(c, lum=None, a=0, dy=0): return mets(MIR[0], MIR[1]+930+dy, 2.15, clamence(c=c, lum=lum, dx=-5, detail=None, ruban=RO if c == NU else RF, tete=a, face=c == NU) if c == NU else clamence(c=c, lum=None, detail=None, ruban=None, tete=a))
def double(t): return douce(25.35, 26.35, t)
def chambre(t):
    s = rect(-400, -400, 3300, 2200, NU); L = lumiere11(t); s += p(poly(L), RO); q = rampe(21.9, 22.6, t)
    if q > 0:                                                         # papier peint à raies, moulure ; l'arête de la lumière est hachurée
        s += clip(poly(L), ''.join(rect(-400+i*150, -400, 58, 2200, '#bd4915') for i in range(22)))+p(poly([(L[0][0], L[0][1]), (L[0][0]+66, L[0][1]), (L[3][0]+66, L[3][1]), (L[3][0], L[3][1])]), 'url(#hn)', op=.75*q)
        s += rect(-400, 1130, 3300, 26, BR, op=q)+rect(-400, 1156, 3300, 700, '#140e0c', op=q)
    # la plume est petite, son ombre est une mouette
    f = _f(21.95, 26.0, t)
    if f > 0:
        x = mix(300, 1240, f)+60*S(t*2.2); y = mix(-60, 1560, f**1.15)-34*S(t*4.4); s += clip(poly(L), mets(x+230, y+30, 2.3*rampe(0, .16, f), mouette(bat(t*.55), NU), -10+8*S(t*1.7)))+mets(x, y, .95, plume(1), 26*S(t*2.2+1.2)-6)
    # le miroir rond, sur son bras
    x, y, r = MIR; s += tr(f'M{x} {y+r+10}V1130', NU, 26)+p(f'M{x-150} 1134Q{x} 1080 {x+150} 1134Z', NU)+el(x+26, y+24, r+34, r+34, NU, op=.55)+el(x, y, r+34, r+34, NU)+el(x, y, r+20, r+20, RF)+el(x, y, r+9, r+9, NU)
    d = double(t); va = douce(26.6, 27.3, t); sb = 2*S(t*2.4)
    gl = el(x, y, r, r, PA)+p(poly([(x-340, y+120), (x+130, y-340), (x+260, y-340), (x-340, y+250)]), EC)
    gl += dep(96*d*(1-va), -34*d*(1-va), buste(RO, a=1.5*d*(1-va), dy=sb))+dep(0, 900*va, buste(NU, RF, dy=sb))
    n = rampe(26.75, 27.35, t); gl = gl if n < .001 else el(x, y, r, r, PA)+p(poly([(x-400, y-400), (x-400+1700*n, y-400), (x-400+1700*n-880, y+400), (x-400-880, y+400)]), NU)+dep(0, 0, gl.split('</g>', 0)[0]*0)+dep(0, 0, buste(RO, dy=sb))+dep(0, 900*va, buste(NU, RF, dy=sb))
    return s+clip(rond(x, y, r), gl)
def cam11(t): q = douce(23.75, 24.85, t); return mix(540, MIR[0], q), mix(640, 620, q), 1+.03*_f(22, 27, t)
def scene_chambre(t):
    cx, cy, z = cam11(t); v = _f(26.6, 27.42, t); v = v*v*(3-2*v); return vers(MIR[0], MIR[1], cx, cy, z, zoom(1, 2.2, v), v, chambre(t))


# ------------------------------------------------------------ le pont, en perspective. Tablier de ±2,3 m, un réverbère tous les 13 m
DEM = 2.3
ZELLE = 13.2                                                          # où elle se tient
def marche(t):
    """Où est l'œil, en mètres. Il avance, hésite, passe, s'arrête net."""
    a = 1.42*(min(t, 33.6)-27.4)
    if t > 33.6: u = min(t-33.6, 1.0); a += 1.42*(u-u*u/2)
    if t > 35.45: u = t-35.45; a += 1.55*(u-.4*(1-math.exp(-u/.4)))
    if t > 39.05: u = t-39.05; a -= 1.55*(u-.22*(1-math.exp(-u/.22)))
    return a
def pont3d(t, cz, lampes, F=900, hy=520, hc=1.62, k=1, bob=0, trem=0, pl=60):
    """Rend (fond, fonction de projection). lampes : [(x, z, allumée)]. Lointain d'abord."""
    hy = hy+bob; P0 = persp(F, hy, hc); P = lambda x, y, z: P0(x, y, z-cz); L = lambda c: teinte(NU, c, k); s = fond(L('#15100f'))
    for y, w in ((90, 60), (240, 44), (360, 30)): s += p(f'M-20 {y+bob}C300 {y-w+bob} 700 {y+w*.6+bob} 1100 {y-w*.5+bob}V{y+w*.4+bob}C700 {y+w*1.5+bob} 300 {y+bob} -20 {y+w+bob}Z', L('#1d1513'))
    s += dep(0, bob, toits(51, -60, 1140, 524, L('#0d0908'), None, (30, 96))+toits(52, -60, 1140, 526, L('#1a100d'), (RO, RC, PA) if k > .6 else None, (18, 60), .13))+rect(-10, hy+3, 1100, 900, L('#120d0c'))
    r = random.Random(3)
    if k > .5:
        for i in range(16): x = r.uniform(-20, 1100); s += reflet(x, hy+8, hy+90, r.uniform(8, 22), t, r.choice((RF, RO, RN)), i, 15, .3)
    zn, zf = cz+.5, cz+90; q4 = lambda pts, c, op=1: p(poly([P(*u) for u in pts]), L(c), op=op)
    s += q4([(-DEM, 0, zn), (DEM, 0, zn), (DEM, 0, zf), (-DEM, 0, zf)], '#1a1210')
    for i in range(int(cz/1.1), int(cz/1.1)+34):                      # joints des dalles
        z = i*1.1
        if z > zn+.15: s += q4([(-DEM, 0, z), (DEM, 0, z), (DEM, 0, z+.035), (-DEM, 0, z+.035)], '#0c0807')+(tr('M%.1f %.1fL%.1f %.1f' % (*P(-1.1+1.2*(i % 3), 0, z), *P(-1.1+1.2*(i % 3), 0, z+1.1)), L('#0c0807'), 2.5) if z-cz < 14 else '')
    for x, z, al in sorted(lampes, key=lambda u: -u[1]):               # nappes de lumière sur les dalles mouillées
        if al > 0 and z-cz > -1.5:
            for R, c in ((2.7, RF), (1.9, RO), (1.05, RC)):
                pts = [P(max(-DEM, min(DEM, x*.72+R*C(a))), 0, z+R*1.25*S(a)) for a in [PI*i/18 for i in range(36)] if z+R*1.25*S(a) > zn+.1]
                if len(pts) > 3: s += p(poly(pts), L(c), op=al*(1-.25*abs(trem)))
    for sg in (-1, 1):                                                # parapets : face, dessus éclairé
        s += q4([(sg*DEM, 0, zn), (sg*DEM, 1.02, zn), (sg*DEM, 1.02, zf), (sg*DEM, 0, zf)], '#241815')+q4([(sg*DEM, 1.02, zn), (sg*(DEM+.5), 1.02, zn), (sg*(DEM+.5), 1.02, zf), (sg*DEM, 1.02, zf)], '#4a3029')
        for i in range(int(cz/2.2), int(cz/2.2)+14):
            z = i*2.2
            if z > zn+.2: s += tr('M%.1f %.1fL%.1f %.1f' % (*P(sg*DEM, 0, z), *P(sg*DEM, 1.0, z)), L('#0c0807'), max(1, 10/(z-cz)))
        s += tr('M%.1f %.1fL%.1f %.1fM%.1f %.1fL%.1f %.1f' % (*P(sg*DEM, .5, zn), *P(sg*DEM, .5, zf), *P(sg*DEM, 1.0, zn), *P(sg*DEM, 1.0, zf)), L('#0c0807'), 4)
        for x, z, al in lampes:
            if al > 0 and x*sg > 0 and z-cz > -1: a_, b_ = max(zn, z-2.6), z+2.6; s += q4([(sg*DEM, 0, a_), (sg*DEM, 1.02, a_), (sg*DEM, 1.02, b_), (sg*DEM, 0, b_)], RF, .8*al)+q4([(sg*DEM, 0, max(zn, z-1.3)), (sg*DEM, 1.02, max(zn, z-1.1)), (sg*DEM, 1.02, z+1.1), (sg*DEM, 0, z+1.3)], RO, .8*al)
    for x, z, al in sorted(lampes, key=lambda u: -u[1]):
        if z-cz < .9: continue
        X, Y = P(x+(.25 if x > 0 else -.25), 1.02, z); e = F/(z-cz)*4.0/700
        if al > 0: A = P(max(-DEM, x*.72-2.2), 0, z)[0], P(min(DEM, x*.72+2.2), 0, z)[0]; B = P(0, 0, z)[1]; s += p(poly([(X-14*e, Y-600*e), (X+14*e, Y-600*e), (A[1], B), (A[0], B)]), L(RO), op=.30*al)+p(poly([(X-12*e, Y-600*e), (X+12*e, Y-600*e), (mix(X, A[1], .6), B), (mix(X, A[0], .6), B)]), L(RC), op=.26*al)
        s += mets(X, Y, e, reverbere(0, 1 if al > .4 else 0, 0)) if k > .02 else ''
    return s, P
def elle(t, P, F, x, z, cz):
    e = F/(z-cz)*1.68/400; X, Y = P(x, 0, z); return el(X, Y, 60*e, 9*e, NU, op=.8)+mets(X, Y, e, femme(10+8*S(t*2.1)+3*S(t*5.3), souffle=2*S(t*2.4), lum=RC, dx=4)+tr('M22 -250L18 -420', NU, 7)+mets(10, -300, 1.22, parapluie(), 7+2*S(t*1.7)+1.2*S(t*4.1)))
def ombre_pont(P, x0, x1, z0, z1, larg=.36, bal=0):
    """Son ombre couchée sur les dalles, des pieds (près de nous) jusqu'au chapeau."""
    return p(ombre(lambda a, h: P(mix(x0, x1, h/474)+a/113*larg*(1+.5*h/474)+bal*h/474, .005, 1/(1/z0+(1/z1-1/z0)*(h/474)**.8))), NU, op=.96)
LAMPES = [(2.3, -9, 1), (-2.3, 4, 0), (2.3, ZELLE+.9, 1), (-2.3, ZELLE+14, 1), (2.3, ZELLE+27, 1), (-2.3, ZELLE+40, 1)]
def bobs(t): va = 0 if 34.6 < t < 35.45 or t > 39.3 else 1; return va*(7*S(t*11.6)), va*.05*S(t*5.8)
def scene_pont(t, k=1):
    cz = marche(t); b, h = bobs(t); trem = amorti(t-39.35, 1, 1.4, 11) if t > 39.35 else 0; s, P = pont3d(t, cz, LAMPES, k=k, bob=b, trem=trem)
    if ZELLE-cz > .7: s += elle(t, P, 900, 1.32, ZELLE, cz)
    s = s if k < .9 else s+ombre_sujet(t, P, cz, h)
    v = 0; return s+pluie(t, EC, 90, .55*k, w=3)
def ombre_sujet(t, P, cz, h):
    """La lampe derrière lui pousse son ombre devant : elle va vers elle, hésite, puis revient au milieu du pont."""
    g_ = rampe(29.2, 30.6, t); v = rampe(33.0, 34.5, t)*(1-rampe(35.3, 36.3, t)); L = mix(1.6, 3.6, g_)+.5*v; return ombre_pont(P, -.1, mix(-.35, .85, v), cz+1.02, cz+1.02+L, bal=h)


# ------------------------------------------------------------ 20, 21, 30 : le parapluie seul, au premier plan ; lui, loin, de dos
def ombrelle(r=1, k=1, c=PA, c2=EC, c3='#b99f78'):
    """Le parapluie ouvert, la toile vers nous. Rayon 100 × r. k = 0 : un simple disque, 1 : huit pans et des baleines."""
    n = 8; R = 100*r; pts = [(R*C(2*PI*i/n+.2), R*S(2*PI*i/n+.2)) for i in range(n)]; d = f'M{pts[0][0]:.1f} {pts[0][1]:.1f}'
    for i in range(n): a, b = pts[i], pts[(i+1) % n]; m = 2*PI*(i+.5)/n+.2; q = mix(2*R-R*C(PI/n)*1.0, R*.86, k) if k < 1 else R*.86; q = mix(R*1.083, R*.86, k); d += f'Q{q*C(m):.1f} {q*S(m):.1f} {b[0]:.1f} {b[1]:.1f}'
    s = p(d+'Z', c)
    if k > 0:
        s += clip(d+'Z', ''.join(p(poly([(0, 0), pts[i], pts[(i+1) % n]]), c2, op=k) for i in (0, 1, 2, 5))+p(poly([(0, 0), pts[1], pts[2]]), '#cdb48c', op=k))
        s += ''.join(tr(f'M0 0L{x*k:.1f} {y*k:.1f}', c3, 3.2*r) for x, y in pts)+el(0, 0, 8*r*k, 8*r*k, RF)
    return s
UMB = (400, 905, 2.15)                                                 # place et taille à l'écran
def scene_seul(t, homme=1, k=1, umb=1, loin=None):
    """Vue basse. Le pont s'étire derrière le parapluie ; les réverbères s'éteignent un à un."""
    d = douce(45.8, 47.9, t) if t < 60 else 0; D = mix(9.4, 24, d); et = [1-rampe(47.5+i*.22, 47.62+i*.22, t) if t < 60 else 1 for i in range(4)]
    la = [(-2.3, 3.1, et[0]), (2.3, D+.5, et[2]), (-2.3, D*.55+1.7, 0), (2.3, D+14, et[1])]; s, P = pont3d(t, 0, la, F=900, hy=600, hc=1.05, k=k)
    if homme:
        z = D; e = 900/z*1.8/474; X, Y = P(.75, 0, z); s += p(ombre(lambda a, h: P(.75+a/113*.40+.3*h/474, .005, z-.55*z*(h/474)*.6)), NU, op=.9*et[2])+(mets(X, Y, e, clamence(lum=RC, dx=9, detail=None, souffle=3*S(t*2.4), vent=7*S(t*2.1))) if et[2] > .02 else '')
    if t > 60:                                                        # 30 : son ombre vient jusqu'au parapluie, puis se retire
        a = rampe(70.0, 71.9, t)*(1-rampe(72.45, 73.3, t)); s += ombre_pont(P, .75, mix(.7, -.12, a), 1.06, mix(1.1, 3.0, a), .40) if a > .02 else ''
    if umb: x, y, r = UMB; s += el(x+20, y+100*r-6, 100*r, 17*r, NU, op=.85*et[0]*k)+(mets(x, y, 1, ombrelle(r), 7*S(t*1.6)+3*S(t*3.7)) if et[0] > .02 else '')
    return s+pluie(t, EC, 80, .5*k*(1-(rampe(70, 72.5, t) if t > 60 else 0)), w=3)


# ------------------------------------------------------------ 24, 27, 28 : le bar, presque noir. 26 : le juge du milieu lui ressemble
def scene_bar(t):
    fin = t > 60; ang = 1.7*S(t*1.5); a = math.radians(ang); lx, ly = 540-700*S(a)*.35, 250; d = 700*S(a)*1.3; s = N.MUR+N.patron(t)+rect(-300, -400, 1700, 1500, NU, op=.66)+N.cadre_vide()
    if fin: s += rect(N.CAD[0]-14, N.CAD[1]-40, N.CAD[2]+28, N.CAD[3]+60, NU, op=.66)
    f = _f(65.0, 66.6, t) if fin else 0; pres = zoom(1, 17, f*f*f*(1.6-.6*f))   # la caméra entre dans le noir de son visage
    s += p(f'M{lx-120:.0f} {ly+56}L{lx-440-d:.0f} 905H{lx+440-d:.0f}L{lx+120:.0f} {ly+56}Z', RF, op=.9)+p(f'M{lx-84:.0f} {ly+56}L{lx-300-d:.0f} 905H{lx+300-d:.0f}L{lx+84:.0f} {ly+56}Z', RO)
    s += rect(-300, 905, 1700, 900, NU)+p('M500 960H580L600 1330L700 1400H380L480 1330Z', '#070505')
    il = mets(540+4*S(t*1.1), 1262, 1.68, clamence(lum=RC if pres < 3 else None, dx=4, detail=None, souffle=3*S(t*2.7)+2*S(t*4.3), tete=.5*S(t*1.6), face=True, c=NU))
    ta = el(540, 960, 560, 74, NU)+el(540, 946, 560, 74, RF)+el(540-d*.5, 944, 330, 42, RO)+tr('M-10 966Q540 1048 1090 966', RC, 5)+N.verre(410, 950, 1, 1, t)+N.verre(655, 990, 1.22, 1, t+2)
    s += g(f'translate({lx:.1f} {ly:.1f}) rotate({ang:.2f})', lampe11(0))
    s += (clip('M-300 -400H1400V955H-300Z', il)+ta) if pres < 3 else il
    if pres > 1: return vers(540, 1262-1.68*385, 540, 640, 1, pres, rampe(1, 3, pres), s, ty=640)+rect(-10, -10, 1100, 1400, NU, op=rampe(66.38, 66.56, t))
    if not fin:
        s += N.chaise(t); q = sort(52.93, 53.95, t)
        if q < 1: return vers(540, 309, 540, 640, 1, zoom(40, 1, q), 1-q, s, ty=330)
        z = 1+.022*(t-53.95); v = douce(56.35, 57.05, t); return vers(N.CAD[0]+N.CAD[2]/2, N.CAD[1]+N.CAD[3]/2, 540, 640, z, zoom(1, 4.9, v), v, s)
    q = 1-douce(62.45, 63.75, t); return vers(540, YT, 540, 640, 1, zoom(1, ZT, q), q, s, ty=600)
YT, ZT = 1262-1.68*400, 2.2                                           # son visage : même place, même taille que celui du tableau


def lampe11(f):
    """La suspension. f = 0 : vue de côté ; 1 : elle nous fait face."""
    if f <= 0: return N.lampe(0)
    h = 1-f; ry = mix(12, 128, f); return tr(f'M0 -700V{mix(-54, -20, f):.0f}', NN, 8)+(p(f'M-18 {-58*h:.0f}H18L30 {-34*h:.0f}C84 {-26*h:.0f} 118 {4*h:.0f} 128 44H-128C-118 {4*h:.0f} -84 {-26*h:.0f} -30 {-34*h:.0f}Z', RO) if h > .02 else '')+el(0, 44, 128, ry, RF)+el(0, 44, 118, ry*.92, RO)+el(0, 46, mix(34, 84, f), mix(20, 84, f), PA)
def scene_lampe(t):
    """29 : tout est noir, la lampe pivote et nous vise. Puis son disque prend des baleines : c'est le parapluie."""
    f = douce(67.05, 67.85, t); de = 420*(1-sort(66.5, 67.1, t)); v = douce(69.0, 69.75, t); a = 2.2*S((t-67)*2.3)*(1-v); s = scene_seul(t, 0, rampe(.25, 1, v), 0) if v > .2 else fond(NU)
    x, y = mix(540-6*a, UMB[0], v), mix(mix(250, 560, f)-de, UMB[1], v); e = mix(1, 2.7, f)*(1+.10*_f(67.6, 69, t)); R = 84*e
    if f > .3 and v < 1:                                              # le faisceau, trois plans francs
        o = rampe(.3, 1, f)*(1-rampe(0, .5, v))
        for l, c, w in ((1.0, BR, 760), (1, RN, 520), (1, RF, 350)): s += p(poly([(x-118*e, y+44*e), (x+118*e, y+44*e), (x+w*1.15, 1420), (x-w*1.15, 1420)]), c, op=o)
    if v < 1:
        k = 1-rampe(0, .6, v); s += g(f'translate({x:.1f} {y-44*e*0:.1f}) rotate({a:.2f}) scale({e*mix(.35, 1, k):.3f})', dep(0, -44*f, lampe11(f))) if k > .02 else ''
        r = mix(R/100, UMB[2], v)
        if f > .95: s += el(x, y, r*100, r*100, PA) if v <= 0 else mets(x, y, 1, ombrelle(r, rampe(.05, .75, v)), 7*S(t*1.6)*v+3*S(t*3.7)*v)
    else: s = scene_seul(t, 0)
    return s
