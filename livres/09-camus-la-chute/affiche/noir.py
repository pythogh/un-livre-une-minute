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


# ------------------------------------------------------------ 5, 6 : l'enfilade. Il est debout, immobile, le soleil dans le dos ; c'est la caméra qui avance
HOR = 745
def avance(t): return 1.5*max(0, t-8.0)*rampe(7.6, 9.0, t)+(0 if t < 10.6 else 7.25*(1-math.exp(-1))*0+dolly(t))
ZLUI = 14.6                                                            # il ne bouge pas de là
def dolly(t):
    """De 10,6 à 12,5 s on file vers son dos, à vitesse d'agrandissement constante."""
    d0 = ZLUI-1.5*2.6; u = _f(10.6, 12.5, t); return d0-zoom(d0, .62, u**1.5)-1.5*(t-10.6)
def enfilade(t):
    av = avance(t); cx = 1.5*(1-sort(8.0, 9.3, t)); P0 = persp(760, HOR, 1.72); P = lambda x, y, z: P0(x-cx, y, z)
    s = fond(RO)+p(poly([(-20, 420), (1100, 330), (1100, 420), (-20, 500)]), RC, op=.8)+el(540, HOR, 150, 150, PA)
    zf = 27-av; yf = P(0, 0, zf)[1]; g4 = lambda x0, x1, X0, X1, c: p(poly([P(x0, 0, zf), P(x1, 0, zf), P(X1, 0, .8), P(X0, 0, .8)]), c)
    s += rect(-10, yf, 1100, 900, RN)+g4(-3.4, 3.4, -3.4, 3.4, RO)+g4(-1.9, 1.9, -1.9, 1.9, RC); d = ZLUI-av
    a = 4.4; Z = sorted((z for z in (4.7*i+3-av for i in range(-1, 6)) if z > .7), reverse=True); fait = 0
    for z in Z+[-1]:
        if not fait and z < d:                                         # lui et son ombre, à leur place dans la profondeur
            e = 760*1.80/474/d; X, Y = P(0, 0, d); fait = 1
            s += p(ombre(lambda q, h: P(q/113*.43, 0, 1/(1/d+(1/min(d*.45, 1.1)-1/d)*(h/474)))), NU, op=.96)+mets(X, Y, e, clamence(lum=RO if d > 1.6 else None, detail='#2c2422' if d > 1.6 else None, vent=6*S(t*1.7)+2*S(t*3.9), souffle=2.5*S(t*2.2)))
        if z < 0: break
        q = max(0, min(1, (z-2)/18)); face = teinte(NU, RN, q); chant = teinte(RF, RO, q)
        for z_, c in ((z+1.5, chant), (z, face)):
            pts = [P(-a, 0, z_), P(-a, 6.2, z_)]+[P(a*C(PI-PI*i/18), 6.2+a*S(PI*i/18), z_) for i in range(1, 18)]+[P(a, 6.2, z_), P(a, 0, z_)]; s += pair('M-9000 -9000H9000V9000H-9000Z'+poly(pts+[P(a, -30, z_), P(-a, -30, z_)]), c)
        w = 760/z
        for sg in (-1, 1): X = P(sg*a, 0, z)[0]; s += p(f'M{X-sg*.16*w:.1f} {P(0, 6.35, z)[1]:.1f}H{X+sg*4*w:.1f}V{P(0, 5.95, z)[1]:.1f}H{X-sg*.16*w:.1f}Z', chant)+p(f'M{X-sg*.13*w:.1f} {P(0, .55, z)[1]:.1f}H{X+sg*4*w:.1f}V{P(0, 0, z)[1]:.1f}H{X-sg*.13*w:.1f}Z', chant)
    return s+rect(-10, -10, 1100, 1400, NU, op=rampe(12.3, 12.5, t))
def pilier(t, avant, apres):
    """4 → 5 : la caméra glisse derrière un pilier noir et découvre l'enfilade."""
    q = douce(7.75, 8.75, t); x = mix(1120, -900, q); s = clip(f'M-20 -20H{x+40:.0f}V1400H-20Z', dep(-260*q, 0, avant)) if x > -40 else ''
    return s+(clip(f'M{x+740:.0f} -20H1100V1400H{x+740:.0f}Z', apres) if x < 340 else '')+rect(x, -20, 780, 1420, NU)+rect(x+752, -20, 28, 1420, RF)+rect(x+772, -20, 8, 1420, RO)


# ------------------------------------------------------------ 7 : on traverse à sa place ; à droite, une canne blanche tâte le sol
def voiture(c=NU):
    """L'avant d'une berline arrêtée, de profil, tourné vers la droite. Unités : 100 = 1 m."""
    s = p('M-420 -20V-150C-330 -168 -250 -150 -210 -100L-196 -98C-150 -112 -60 -112 -14 -92C16 -78 24 -56 22 -30L10 -18Z', c)+p('M-420 -150C-330 -168 -250 -150 -210 -100L-196 -98C-150 -112 -60 -112 -14 -92', 'none', RF, 4)
    s += p('M-400 -138C-330 -150 -268 -138 -236 -102H-400Z', RN)+el(-92, -22, 36, 36, '#050303')+el(-92, -22, 17, 17, EF)+p('M-150 -30C-146 -86 -38 -86 -32 -30L-50 -30C-56 -66 -128 -66 -134 -30Z', BR)
    return s+rect(-10, -34, 44, 10, EF)+el(12, -66, 13, 20, RC)+el(16, -66, 9, 16, PA)
def devant_z(q, zn):
    """Coupe un polygone (x, z) au plan z = zn : ce qui est derrière la caméra ne se projette pas."""
    r = []
    for (x0, z0), (x1, z1) in zip(q, q[1:]+q[:1]):
        if z0 >= zn: r.append((x0, z0))
        if (z0 >= zn) != (z1 >= zn): k = (zn-z0)/(z1-z0); r.append((mix(x0, x1, k), zn))
    return r
def scene_traverse(t):
    k = rampe(12.5, 12.95, t); u = t-12.4; va = 1-rampe(14.9, 15.3, t); cz = 1.22*(min(u, 2.6)+max(0, min(u-2.6, .6))*.5); b = 7*S(t*11.2)*va; P0 = persp(820, 545+b, 1.62); P = lambda x, y, z: P0(x, y, z-cz); L = lambda c: teinte(NU, c, k)
    s = fond(NU); zm = 9.6                                              # le trottoir d'en face, un café éclairé
    s += rect(-10, 200+b, 1100, P(0, .16, zm)[1]-200-b, L('#170f0d')); f = lambda x0, y0, x1, y1, c: p(poly([P(x0, y0, zm), P(x1, y0, zm), P(x1, y1, zm), P(x0, y1, zm)]), L(c))
    for i in range(-5, 6): s += f(i*1.5+.35, 3.9, i*1.5+1.0, 5.4, '#2c1a14' if i % 4 else RO)
    s += f(-3.0, .16, 3.0, 2.9, RF)+f(-2.8, .8, 2.8, 2.7, RO)+''.join(f(-2.8+i*1.4-.04, .8, -2.8+i*1.4+.04, 2.7, NU) for i in range(5))+f(.5, .16, 1.3, 2.6, RC)
    for i in range(12): s += p(poly([P(-3.2+i*.533, 3.3, zm), P(-3.2+(i+1)*.533, 3.3, zm), P(-3.4+(i+1)*.567, 2.75, zm-.9), P(-3.4+i*.567, 2.75, zm-.9)]), L(RO if i % 2 else PA))
    s += p(poly([P(-9, 0, max(cz+.5, 0)), P(9, 0, max(cz+.5, 0)), P(9, 0, zm-1.4), P(-9, 0, zm-1.4)]), L('#1a1210'))+p(poly([P(-9, .16, zm-1.4), P(9, .16, zm-1.4), P(9, .16, zm), P(-9, .16, zm)]), L(BR))+p(poly([P(-9, 0, zm-1.4), P(9, 0, zm-1.4), P(9, .16, zm-1.4), P(-9, .16, zm-1.4)]), L(EF))
    for sg, z in ((1, 6.3), (-1, 4.5)):                                 # deux voitures arrêtées, leurs phares barrent la chaussée
        x0 = -sg*2.35                                                   # coupés au ras de l'objectif : on les enjambe, ils ne sautent pas
        for a, b, c in ((.18, 1.5, RO), (.08, .6, RC)):
            q = devant_z([(x0, z-a), (x0, z+a), (x0+sg*9, z+b), (x0+sg*9, z-b)], cz+.3)
            if len(q) > 2: s += p(poly([P(x, 0, w) for x, w in q]), L(c))
    for sg in (-1, 1):                                                  # les clous du passage
        for i in range(int(cz/.45)+1, 19):
            z = i*.45+.1
            if .7 < z-cz and z < zm-1.5: X, Y = P(sg*1.35, 0, z); w = 820*.085/(z-cz); s += el(X, Y+w*.12, w, w*.40, NU)+el(X, Y, w, w*.36, L(PA))
    for sg, z in ((1, 6.3), (-1, 4.5)):
        if z-cz > .8: e = 820/(z-cz)/100; X, Y = P(-sg*2.35, 0, z); s += mets(X, Y, e*sg, voiture(), ky=e)
    bal = S(t*4.9)*va; tap = 26*abs(C(t*4.9))*va; x, y = 620+165*bal, 1035-tap+b; X0, Y0 = 1080+40*bal, 1500+b
    if k > .3: s += p(poly([(x-4, 1047+b), (x+18, 1055+b), (X0+190, 1480), (X0+120, 1500)]), NU, op=.7)+''.join(tr(f'M{X0:.0f} {Y0:.0f}L{x:.0f} {y:.0f}', L(c), w) for w, c in ((46, NU), (32, PA)))+tr(f'M{X0+10:.0f} {Y0:.0f}L{x+9:.0f} {y+3:.0f}', L(EC), 8)+tr(f'M{mix(x, X0, .22):.0f} {mix(y, Y0, .22):.0f}L{x:.0f} {y:.0f}', L(RO), 32)+tr(f'M{mix(x, X0, .035):.0f} {mix(y, Y0, .035):.0f}L{x:.0f} {y:.0f}', L(NU), 32)
    return s


# ------------------------------------------------------------ 8, 9 : les lunettes noires de l'aveugle. Le salut est dedans ; puis plus rien
def salueur(k, t):
    """Petit, de face. k : la main au chapeau, qu'elle soulève à peine. Un bras le long du corps, un seul levé."""
    corps = forme([(-20, -372), (-52, -358), (-88, -336), (-103, -290), (-112, -236), (-101, -188), (-90, -178), (-92, -98, 1), (0, -92), (90, -98, 1), (84, -180), (80, -250), (82, -300), (84, -338), (52, -358), (20, -372)])
    s = ''.join(p(f'M{x-19} -130H{x+19}L{x+15} -10H{x-15}Z', NU)+p(forme([(x-17, -18), (x+17, -18), (x+24, -3), (x+15, 0, 1), (x-15, 0, 1), (x-24, -3)]), NU) for x in (-27, 27))
    co, ma = (mix(112, 158, k), mix(-246, -322, k)), (mix(96, 78, k), mix(-190, -424-26*k, k))
    s += membre([(72, -326), co, ma], (50, 40, 30), NU)+p(corps, NU)+p('M-24 -372H24V-330H-24Z', NU)+el(0, -392, 33, 40, NU)+p('M-20 -352L0 -286L20 -352Z', PA)+p('M-5 -338H5L8 -300L0 -284L-8 -300Z', RO)
    return s+mets(6*k, -414-34*k+1.5*S(t*3), 1, chapeau(NU, RO), 13*k)
VER = ((286, 610), (794, 610)); RV = 226
def scene_lunettes(t):
    k = douce(15.95, 16.55, t)*(1-.35*douce(17.1, 17.6, t)); nuit = rampe(17.75, 18.45, t); s = fond(NU)
    s += p('M-20 -20H1100V250C900 330 740 352 540 352C340 352 180 330 -20 250Z', '#1a110f')+tr('M-20 250C180 330 340 352 540 352C740 352 900 330 1100 250', RN, 7)   # la visière
    for j, (x, y) in enumerate(VER):
        s += el(x, y+12, RV+42, RV+42, '#050303')+el(x, y, RV+30, RV+30, EF)+el(x-3, y-3, RV+25, RV+25, EC)+el(x+2, y+2, RV+20, RV+20, EF)+el(x, y, RV+9, RV+9, '#050303'); q = (-1, 1)[j]*16
        if nuit < 1:
            im = el(x, y, RV, RV, RO)+el(x+70-q, y+30, 96, 96, PA)+p(f'M{x-260} {y+64}Q{x} {y+34} {x+260} {y+64}V{y+300}H{x-260}Z', RN)+toits(61, x-250, x+250, y+56, BR, None, (26, 70))+p(f'M{x-60+q} {y+52}L{x+60+q} {y+52}L{x+190} {y+260}H{x-190}Z', RF)
            im += mets(x+q-10, y+176+2*S(t*1.7), .60, salueur(k, t)); s += clip(rond(x, y, RV), im+rect(x-RV, y-RV-20, 2*RV, (2*RV+60)*nuit, NU)+(rect(x-RV, y-RV-20+(2*RV+60)*nuit-10, 2*RV, 10, RF) if nuit > 0 else ''))
        s += clip(rond(x, y, RV), p(f'M{x-230} {y-20}L{x-20} {y-230}H{x+50}L{x-230} {y+50}Z', RC, op=mix(.30, .10, nuit)))
    s += tr('M512 566Q540 528 568 566', EF, 24)+tr('M512 561Q540 523 568 561', EC, 6)+tr('M30 560L-30 536M1050 560L1110 536', EF, 24)
    v = _f(18.7, 20.45, t); v = v*v*(3-2*v); b = 3*S(t*2.1); return vers(VER[1][0], VER[1][1], 540, 640-b, 1+.03*_f(15.4, 18.7, t), zoom(1, 5.4, v), v, s)


# ------------------------------------------------------------ 10, 11 : la salle. Elle applaudit, puis elle rit. 12, 13 : le projecteur devient le miroir
MIR = (540, 600, 318)
def scene_salle(t):
    k = rampe(20.44, 20.62, t); rire = rampe(21.7, 22.0, t); bas = douce(23.55, 24.3, t); m = rampe(23.9, 24.5, t); n = rampe(22.0, 24.1, t)
    x, y, r = 540, mix(540, MIR[1], bas), mix(330, MIR[2], bas); fo = teinte(NU, teinte(RO, NU, n), k); s = fond(fo)
    if n < 1:
        for i in range(-7, 8): s += p(poly([(540+i*60, 540), (540+i*60+26, 540), (540+i*330+140, 1500), (540+i*330, 1500)]), teinte(fo, RF, .55*k*(1-n)))
    s += mur12(t, m)+el(x, y, r+60, r+60, RF, op=k*(1-m)*(1-n))+(el(x+26*m, y+24*m, r+34, r+34, '#050303', op=.8*m)+el(x, y, r+34*m, r+34*m, RO)+el(x, y, r+20*m, r+20*m, RF)+el(x, y, r+9*m, r+9*m, NU) if m > 0 else '')
    s += el(x, y, r, r, teinte(NU, PA, k))
    if m > 0: s += clip(rond(x, y, r), p(poly([(x-340, y+120), (x+130, y-340), (x+260, y-340), (x-340, y+250)]), EC, op=m)+dep(0, 620*(1-sort(24.0, 24.75, t)), buste(NU, RF, dy=2*S(t*2.4))))
    if bas < 1:
        for j, (Y, e, nb, c) in enumerate(((1010, .92, 9, RN), (1130, 1.3, 7, BR), (1300, 1.85, 5, NU))):
            for i in range(nb):
                ph = i*1.9+j*2.4; X = 540+(i-(nb-1)/2)*(146+62*j)+40*(j % 2)-20; h = (6*S(t*5.2+ph))*(1-rire)+rire*(13*S(t*15+ph)*(.6+.4*S(t*2.3+ph))-10); a = rire*(5*S(t*2.6+ph)+2.2*S(t*15+ph)); f = (i*2+j) % 4
                b = p('M-104 330C-104 96 -66 62 -26 50V10H26V50C66 62 104 96 104 330Z', c)+g(f'rotate({a:.2f})', el(0, -26, 45, 54, c)+[p('M-40 -62H40L36 -148H-36ZM-66 -66Q0 -48 66 -66L60 -54Q0 -36 -60 -54Z', c), el(0, -84, 27, 24, c), dep(0, -46, p(poly(lissage([(u, -w) for u, w in CHAPO], 4)), c)), ''][f])
                s += mets(X, Y+h*e+900*bas, e, b)
    return s if k > .02 else fond(NU)
def mur12(t, k):
    """Un mur presque noir, papier à raies, la tablette du lavabo."""
    if k <= 0: return ''
    return ''.join(rect(-60+i*150, -20, 58, 1400, '#1c1210', op=k) for i in range(20))+rect(-60, 1090, 3000, 16, RF, op=k)+rect(-60, 1106, 3000, 400, '#0a0706', op=k)+tr(f'M{MIR[0]} {MIR[1]+MIR[2]+20}V1090', '#050303', 30, k)+tr(f'M{MIR[0]-7} {MIR[1]+MIR[2]+30}V1088', RF, 5, k)
def buste(c, lum=None, a=0, dy=0): return mets(MIR[0], MIR[1]+930+dy, 2.15, clamence(c=c, lum=lum, dx=-5, detail=None, ruban=RO, tete=a, face=True) if c == NU else clamence(c=c, lum=None, detail=None, ruban=None, tete=a))
FEN = (1480, 250, .55)
def scene_miroir(t):
    """12 : l'encre rouille se décale, il est double. 13 : la caméra quitte le miroir, il pleut derrière la fenêtre, on y entre."""
    s = rect(-400, -400, 3200, 2400, NU)+mur12(t, 1); x, y, r = MIR; d = douce(25.35, 26.35, t); sb = 2*S(t*2.4); fx, fy, k = FEN; w, h = 1080*k, 1360*k
    if t < 27.6:
        s += el(x+26, y+24, r+34, r+34, '#050303', op=.8)+el(x, y, r+34, r+34, RO)+el(x, y, r+20, r+20, RF)+el(x, y, r+9, r+9, NU)
        s += clip(rond(x, y, r), el(x, y, r, r, PA)+p(poly([(x-340, y+120), (x+130, y-340), (x+260, y-340), (x-340, y+250)]), EC)+(dep(100*d, -36*d, buste(RO, a=1.5*d, dy=sb)) if d > 0 else '')+buste(NU, RF, dy=sb))
    if t > 26.4:
        pl = _f(27.3, 28.2, t); s += rect(fx-58, fy-58, w+116, h+116, '#050303')+rect(fx-46, fy-46, w+92, h+92, RN)+rect(fx-46, fy-46, w+92, 9, RF)+rect(fx-46, fy-46, 9, h+92, RF)
        im = mets(fx, fy, k, scene_pont(t)); r_ = random.Random(8)     # l'eau court sur la vitre
        for i in range(16): X = fx+r_.uniform(10, w-10); v = r_.uniform(60, 190); Y = fy+(r_.uniform(0, h)+v*t) % (h+80)-40; im += tr(f'M{X:.0f} {Y-r_.uniform(30, 90):.0f}q{5*S(i):.0f} 20 0 {r_.uniform(28, 80):.0f}', EC, 3, .45*(1-pl))+el(X, Y, 4.5, 7, EC, op=.8*(1-pl))
        s += clip(f'M{fx} {fy}h{w:.1f}v{h:.1f}h{-w:.1f}Z', im)+rect(fx-74, fy+h+46, w+148, 26, RF)+rect(fx-74, fy+h+72, w+148, 12, '#050303')
    q = douce(26.5, 27.45, t); v = _f(27.15, 28.25, t); v = v*v*(3-2*v); z = 1+.03*_f(24.5, 26.5, t); return vers(fx+w/2, fy+h/2, mix(540, fx+w/2, q), mix(640, fy+h/2, q), z, zoom(1, 1/k/z, v), v, s, ty=680, oy=mix(640, 680, q))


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
def pont3d(t, cz, lampes, F=900, hy=520, hc=1.62, k=1, bob=0, trem=0, aube=0, ciel=1):
    """Rend (fond, fonction de projection). lampes : [(x, z, allumée)]. Lointain d'abord."""
    hy = hy+bob; P0 = persp(F, hy, hc); P = lambda x, y, z: P0(x, y, z-cz); L = lambda c: teinte(NU, c, k); s = fond(teinte(L('#15100f'), RO, aube))
    for y, w in ((90, 60), (240, 44), (360, 30)): s += p(f'M-20 {y+bob}C300 {y-w+bob} 700 {y+w*.6+bob} 1100 {y-w*.5+bob}V{y+w*.4+bob}C700 {y+w*1.5+bob} 300 {y+bob} -20 {y+w+bob}Z', teinte(L('#1d1513'), RC, aube))
    if aube: s += el(540, mix(hy+340, 557, aube), 321, 321, PA)
    if not ciel: s = ''
    s += dep(0, hy-520, toits(51, -60, 1140, 524, L('#0d0908'), None, (30, 96))+toits(52, -60, 1140, 526, L('#1a100d'), (RO, RC, PA) if k > .6 else None, (18, 60), .13))+rect(-10, hy+3, 1100, 900, L('#120d0c'))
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
def marcheur(P, F, x, z, s, lum=RC):
    """Lui, de dos, qui s'éloigne. s : distance parcourue ; le pied posé reste à sa place sur les dalles, l'autre passe devant."""
    e = F/z*1.8/474; X, Y = P(x, 0, z); o = ''; pas = 1.6; va = s > 0 and s < 99
    for i, sg in ((0, -1), (1, 1)):
        u = (s/pas+i/2) % 1; dz = mix(.36, -.36, u/.6) if u < .6 else mix(-.36, .36, rampe(.6, 1, u)); lv = 0 if u < .6 else .15*S(PI*(u-.6)/.4)
        if not va: dz = lv = 0
        fx, fy = P(x+sg*.10, lv, z+dz); fx, fy = (fx-X)/e, (fy-Y)/e; w = 17 if lv == 0 else 15
        o += p(poly([(sg*27-21, -200), (sg*27+21, -200), (fx+w, fy-12), (fx-w, fy-12)]), NU)+p(forme([(fx-17, fy-20), (fx+17, fy-20), (fx+20, fy-4), (fx+14, fy+1, 1), (fx-14, fy+1, 1), (fx-20, fy-4)]), NU)+(p(forme([(fx-13, fy-15), (fx+13, fy-15), (fx+14, fy-3), (fx-14, fy-3)]), RF) if lv > .05 else '')
    ph = 2*PI*s/pas if va else 0; reb = 7*abs(S(ph))*va; roule = 1.3*S(ph)*va
    man = forme([(-20, -372), (-52, -358), (-88, -336), (-103, -290), (-112-5*S(ph), -236), (-101-7*S(ph), -186), (-88, -176), (-90+9*S(ph), -128, 1), (0+9*S(ph), -120), (90+9*S(ph), -128, 1), (88, -176), (101-7*S(ph), -186), (112-5*S(ph), -236), (103, -290), (88, -336), (52, -358), (20, -372)])
    h = lisere(man, NU, lum, 9, 3)+tr(f'M0 -336V-226M0 -196L{6*S(ph):.0f} -130M-56 -214Q0 -204 56 -214', '#3a2a24', 5)+el(0, -396, 32, 36, NU)+lisere(forme([(-30, -352), (-32, -384), (0, -392), (32, -384), (30, -352)]), NU, lum, 9, 3)+mets(0, -414, 1, chapeau(NU, RO, lum, 9))
    return mets(X, Y, e, o+g(f'translate(0 {-reb:.1f}) rotate({roule:.2f})', h))
def loin(t):
    """Distance parcourue au plan 21 : il part, d'un pas régulier."""
    u = max(0, t-45.75); return 2.55*(u-.35*(1-math.exp(-u/.35)))
UMB = (400, 905, 2.15)                                                 # place et taille à l'écran
def scene_seul(t, homme=1, k=1, umb=1):
    """Vue basse. Le parapluie au premier plan ; lui, de dos, immobile (20), puis il s'éloigne (21) et les réverbères s'éteignent derrière lui."""
    et = [1-rampe(a, a+.12, t) if t < 60 else 1 for a in (48.15, 47.7, 47.95, 48.05)]; j = rampe(74.0, 75.45, t) if t > 60 else 0
    la = [(x, z, e*(1-rampe(.3, .95, j))) for (x, z), e in zip(((-2.3, 3.1), (2.3, 7.4), (-2.3, 13.5), (2.3, 21)), et)]; s, P = pont3d(t, 0, la, F=900, hy=600, hc=1.05, k=k, aube=j)
    return s+devant(t, P, et, homme, k, umb)
def devant(t, P, et, homme, k, umb):
    s = ''
    if homme: d = loin(t); z = 6.3+d; s += p(ombre(lambda a, h: P(.85+a/113*.40-.25*h/474, .005, z-.45*z*(h/474)*.6)), NU, op=.9*max(et))+(marcheur(P, 900, .85, z, d) if max(et) > .02 else '')
    if t > 60: a = rampe(70.0, 71.9, t)*(1-rampe(72.5, 73.5, t)); s += ombre_pont(P, .75, mix(.7, -.12, a), 1.06, mix(1.1, 3.0, a), .40) if a > .01 else ''
    if umb:
        x, y, r = UMB; v = _f(73.55, 74.95, t); w = v*v; X = x+1150*w; Y = y-150*abs(S(PI*1.5*v**1.3))*min(1, 3*v)-60*w; e = r*(1-.35*w)   # le vent l'emporte
        s += el(X+20, y+100*r-6-40*w, 100*e, 17*e, NU, op=.85*et[0]*k*(1-.5*min(1, 4*v)))+(mets(X, Y, 1, ombrelle(e), 7*S(t*1.6)*(1-v)+3*S(t*3.7)*(1-v)+430*w) if et[0] > .02 and v < 1 else '')
    return s+pluie(t, EC, 80, .5*k*(1-(rampe(70, 72.5, t) if t > 60 else 0)), w=3)
def scene_aube(t, arts):
    """31 → 32 : le soleil ne bouge plus ; ce pont descend, l'autre monte à sa place."""
    q = rampe(75.3, 75.85, t); q2 = rampe(75.45, 76.05, t); la = [(-2.3, 3.1, 0), (2.3, 7.4, 0), (-2.3, 13.5, 0), (2.3, 21, 0)]; s, P = pont3d(t, 0, la, F=900, hy=600, hc=1.05, aube=1, ciel=0)
    return arts(t, 0)+(dep(0, 900*q, s) if q < 1 else '')+dep(0, 760*(1-q2), arts(t, 1))
# ------------------------------------------------------------ 24, 27, 28 : le bar, presque noir. 26 : le juge du milieu lui ressemble
def scene_bar(t):
    fin = t > 60; ang = 1.7*S(t*1.5); a = math.radians(ang); lx, ly = 540-700*S(a)*.35, 250; d = 700*S(a)*1.3; s = N.MUR+N.patron(t)+rect(-300, -400, 1700, 1500, NU, op=.66)+N.cadre_vide()
    f = _f(64.5, 66.6, t) if fin else 0; pres = zoom(1, 17, f**1.9)   # la caméra entre dans le noir de son visage
    s += p(f'M{lx-120:.0f} {ly+56}L{lx-440-d:.0f} 905H{lx+440-d:.0f}L{lx+120:.0f} {ly+56}Z', RF, op=.9)+p(f'M{lx-84:.0f} {ly+56}L{lx-300-d:.0f} 905H{lx+300-d:.0f}L{lx+84:.0f} {ly+56}Z', RO)
    s += rect(-300, 905, 1700, 900, NU)+p('M500 960H580L600 1330L700 1400H380L480 1330Z', '#070505')
    il = mets(540+4*S(t*1.1), 1262, 1.68, clamence(lum=RC if pres < 3 else None, dx=4, detail=None, souffle=3*S(t*2.7)+2*S(t*4.3), tete=.5*S(t*1.6), face=True, c=NU))
    ta = el(540, 960, 560, 74, NU)+el(540, 946, 560, 74, RF)+el(540-d*.5, 944, 330, 42, RO)+tr('M-10 966Q540 1048 1090 966', RC, 5)+N.verre(410, 950, 1, 1, t)+N.verre(655, 990, 1.22, 1, t+2)
    s += g(f'translate({lx:.1f} {ly:.1f}) rotate({ang:.2f})', lampe11(0))
    if fin and t < 63.2:                                               # la fente s'évase en cône de lampe et le découpe en noir ; le bar sort ensuite de l'ombre
        o, q = douce(62.5, 62.9, t), rampe(62.84, 63.2, t); A = [(530, -20), (546, -20), (546, 1400), (530, 1400)]; B = [(lx-84, ly+56), (lx+84, ly+56), (lx+300-d, 905), (lx-300-d, 905)]
        co = poly([(mix(a[0], b[0], o), mix(a[1], b[1], o)) for a, b in zip(A, B)])
        return s+rect(-300, -400, 1700, 2200, NU, op=1-q)+p(co, teinte(PA, RO, o))+clip(co if o < 1 else 'M-300 -400H1400V955H-300Z', il+(rect(-300, 960, 1700, 900, NU) if o < 1 else ''))+(f'<g opacity="{q:.3f}">{ta}</g>' if q > 0 else '')
    s += (clip('M-300 -400H1400V955H-300Z', il)+ta) if pres < 3 else il
    if pres > 1: return vers(540, 1262-1.68*385, 540, 640, 1, pres, rampe(1, 3, pres), s, ty=640)+rect(-10, -10, 1100, 1400, NU, op=rampe(66.38, 66.56, t))
    if not fin:
        q = rampe(52.75, 53.25, t); z = 1+.022*max(0, t-53.2); s = cam(540, 640, z, s+N.chaise(t))+rect(-10, -10, 1100, 1400, NU, op=1-q)
        if q < 1: s += el(540, 308, 34, 20, PA)
        v = rampe(56.3, 56.85, t)                                      # tout s'éteint sauf la trace claire au mur : elle devient la fente
        if v > 0: x, y, w, h = N.CAD; X, Y = 540+(x-540)*z, 640+(y-640)*z; f_ = douce(56.4, 57.1, t); s += rect(-10, -10, 1100, 1400, NU, op=v)+rect(mix(X, 530, f_), mix(Y, -20, f_), mix(w*z, 16, f_), mix(h*z, 1420, f_), teinte(N.PALE, PA, f_))
        return s
    return s


def lampe11(f):
    """La suspension. f = 0 : vue de côté ; 1 : elle nous fait face."""
    if f <= 0: return N.lampe(0)
    h = 1-f; ry = mix(12, 128, f); return tr(f'M0 -700V{mix(-54, -20, f):.0f}', NN, 8)+(p(f'M-18 {-58*h:.0f}H18L30 {-34*h:.0f}C84 {-26*h:.0f} 118 {4*h:.0f} 128 44H-128C-118 {4*h:.0f} -84 {-26*h:.0f} -30 {-34*h:.0f}Z', RO) if h > .02 else '')+el(0, 44, 128, ry, RF)+el(0, 44, 118, ry*.92, RO)+el(0, 46, mix(34, 84, f), mix(20, 84, f), PA)
def scene_lampe(t):
    """29 : tout est noir, la lampe pivote et nous vise. Puis son disque prend des baleines : c'est le parapluie."""
    f = douce(67.0, 67.95, t); de = 420*(1-sort(66.5, 67.1, t)); v = douce(69.0, 69.75, t); a = 2.2*S((t-67)*2.3)*(1-v); s = scene_seul(t, 0, rampe(.25, 1, v), 0) if v > .2 else fond(NU)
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
