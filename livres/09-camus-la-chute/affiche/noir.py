"""Livre 9 · deuxième relecture : grands noirs, une seule lumière, de la profondeur.
4 à 6 l'eau et l'enfilade · 7 à 9 les phares, les lunettes · 10 à 13 la scène, le miroir · 14 à 17, 20, 21, 30 le pont en perspective · 24, 27, 28 le bar · 29 la lampe."""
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
def coque(P):
    """Enveloppe convexe de points à l'écran."""
    P = sorted(set((round(x, 1), round(y, 1)) for x, y in P)); H = []
    for Q in (P, P[::-1]):
        L = []
        for q in Q:
            while len(L) > 1 and (L[-1][0]-L[-2][0])*(q[1]-L[-2][1])-(L[-1][1]-L[-2][1])*(q[0]-L[-2][0]) <= 0: L.pop()
            L.append(q)
        H += L[:-1]
    return poly(H)
def arc3(x, y, z, rx, ry, a0=0, a1=2*PI, n=24): return [(x+rx*C(a0+(a1-a0)*i/n), y+ry*S(a0+(a1-a0)*i/n), z) for i in range(n+1)]

def scene_traverse(t):
    """7 : on passe devant une voiture arrêtée, la canne blanche devant nous. Ses deux phares grossissent : ce seront les deux verres du plan 8."""
    k = rampe(12.5, 12.95, t); v = rampe(12.3, 15.35, t); fin = rampe(14.75, 15.35, t); L = lambda c: teinte(teinte(NU, c, k), NU, fin)
    b = 6*S(t*11.2)*(1-rampe(14.4, 15.0, t)); ya = math.radians(mix(44, 0, v)); d = mix(4.5, 1.95, v); X0 = mix(-.55, 0, v); F = 900; hy = mix(520, 610, v)+b
    def W(x, y, z):                                                   # repère de la voiture : x en largeur, z vers l'arrière
        u = x*C(ya)+z*S(ya)+X0; w = max(.28, z*C(ya)-x*S(ya)+d); return 540+F*u/w, hy+F*(.74-y)/w
    Q = lambda pts, c, **q: p(poly([W(*u) for u in pts]), L(c), **q); T = lambda pts, c, w: tr('M'+'L'.join('%.1f %.1f' % W(*u) for u in pts), L(c), w)
    s = fond(L('#120c0b')); px = mix(150, -40, v)                      # la rue derrière, presque éteinte
    for i in range(-1, 7):
        x = px+i*190; s += rect(x, -20, 178, hy+30, L('#1c120f' if i % 2 else '#180f0d'))
        for j in range(4): s += rect(x+24, 20+j*130, 42, 78, L(RO if (i*3+j) % 7 == 0 else '#2a1913'))+rect(x+108, 20+j*130, 42, 78, L(RC if (i*5+j) % 9 == 4 else '#2a1913'))
    s += rect(-10, hy+26, 1100, 1400, L('#17100e'))
    def sol(q, c):                                                    # un aplat au sol, coupé au ras de l'objectif
        r = []; q = [(x*C(ya)+z*S(ya)+X0, z*C(ya)-x*S(ya)+d) for x, z in q]
        for (x0, z0), (x1, z1) in zip(q, q[1:]+q[:1]):
            if z0 >= .3: r.append((x0, z0))
            if (z0 >= .3) != (z1 >= .3): g_ = (.3-z0)/(z1-z0); r.append((mix(x0, x1, g_), .3))
        return p(poly([(540+F*x/z, hy+F*.74/z) for x, z in r]), L(c)) if len(r) > 2 else ''
    s += sol([(-.8, 0), (.8, 0), (3.6, -7), (-3.6, -7)], RF)+''.join(sol([(a*.55-.14, -.1), (a*.55+.14, -.1), (a*1.1+1.0, -7), (a*1.1-1.0, -7)], RO) for a in (-1, 1))+sol([(-1.1, 1.6), (1.1, 1.6), (1.0, -.12), (-1.0, -.12)], '#050303')
    for zc in (-.75, -2.0):                                           # les clous du passage
        for i in range(-16, 17):
            x = i*.34; w = zc*C(ya)-x*S(ya)+d
            if w > .75: X, Y = W(x, 0, zc); e = F*.055/w; s += el(X, Y+e*.15, e, e*.42, L(NU))+el(X, Y, e, e*.38, L(PA))
    # la voiture : habitacle, capot, ailes, calandre, pare-chocs. Un vrai volume, éclairé par le bord
    cab = lambda z, k_: [(-.74*k_, .9, z), (-.70*k_, 1.2, z), (-.56*k_, 1.52, z), (0, 1.60, z), (.56*k_, 1.52, z), (.70*k_, 1.2, z), (.74*k_, .9, z)]
    s += p(coque([W(*u) for u in cab(1.55, 1)+cab(3.2, 1)+[(-.8, .3, 3.2), (.8, .3, 3.2)]]), L(NU))+Q([(-.60, 1.02, 1.52), (-.50, 1.44, 1.56), (.50, 1.44, 1.56), (.60, 1.02, 1.52)], RN)+Q([(-.42, 1.02, 1.51), (-.20, 1.44, 1.55), (.02, 1.44, 1.55), (-.22, 1.02, 1.51)], RF)+T(cab(1.54, 1), RF, 5)+T([(0, 1.02, 1.5), (0, 1.44, 1.55)], NU, 7)
    for sg in (-1, 1):
        s += p(coque([W(*u) for u in arc3(sg*.76, .42, .05, .23, .36, 0, PI)+arc3(sg*.76, .52, 1.6, .24, .40, 0, PI)+[(sg*.98, .25, .1), (sg*.55, .25, .1), (sg*.98, .25, 1.6)]]), L(NU))+T(arc3(sg*.76, .42, .05, .23, .36, 0, PI), RF, 5)+p(coque([W(*u) for u in arc3(sg*.78, .26, .2, .10, .26)+arc3(sg*.78, .26, .5, .10, .26)]), L('#050303'))
    cap = lambda z, w, h: arc3(0, h-.34, z, w, .34, 0, PI, 16)
    s += p(coque([W(*u) for u in cap(.08, .40, .98)+cap(1.5, .62, 1.06)+[(-.40, .3, .08), (.40, .3, .08)]]), L('#150e0c'))+T(cap(.08, .40, .98), RO, 6)+T([(0, .98, .08), (0, 1.06, 1.5)], RF, 6)
    cal = [(-.29, .60, .05), (-.26, .80, .05), (-.14, .92, .05), (0, .95, .05), (.14, .92, .05), (.26, .80, .05), (.29, .60, .05), (.22, .36, .05), (-.22, .36, .05)]
    s += Q(cal, RN)+''.join(T([(x, .38, .04), (x, .94-abs(x)*.75, .04)], RO if i % 2 else RF, max(2, 9/d)) for i, x in enumerate((-.2, -.13, -.065, 0, .065, .13, .2)))+T(cal+cal[:1], EC, max(3, 14/d))
    s += p(coque([W(*u) for x in (-.98, .98) for u in ((x, .30, -.14), (x, .40, -.14), (x, .30, -.04), (x, .40, -.04))]), L(EF))+Q([(-.98, .40, -.14), (.98, .40, -.14), (.98, .365, -.14), (-.98, .365, -.14)], EC)+Q([(-.24, .20, -.13), (.24, .20, -.13), (.24, .30, -.13), (-.24, .30, -.13)], NU)
    m = rampe(14.3, 15.38, t); D_ = []                                # les phares : un disque dans sa cuvette ; l'éblouissement les fait grandir
    for sg, V in zip((-1, 1), VER):
        s += p(coque([W(*u) for u in arc3(sg*.55, .74, -.10, .19, .19)+arc3(sg*.55, .74, .16, .10, .10)]), L(NU))+p(coque([W(*u) for u in arc3(sg*.55, .74, -.11, .19, .19)]), L(EC))+p(coque([W(*u) for u in arc3(sg*.55, .74, -.115, .172, .172)]), L(RC))
        w = W(sg*.55, .74, -.12); f_ = [W(*u) for u in arc3(sg*.55, .74, -.12, .150, .150, 0, 2*PI, 72)]; c = (V[0], V[1]); D_.append(poly([(mix(x, c[0]+RV*C(2*PI*i/72), m), mix(y, c[1]-RV*S(2*PI*i/72), m)) for i, (x, y) in enumerate(f_)]))
    s += ''.join(p(q, teinte(NU, PA, k)) for q in D_)
    # la canne : elle balaie le sol devant nous, puis sort par la droite
    bal = S(t*4.9); tap = 24*abs(C(t*4.9)); o = 900*rampe(14.35, 15.1, t); x, y = 560+130*bal+o, 1130-tap+b; X1, Y1 = 1200+30*bal+o, 210+b
    if k > .3 and o < 890:
        a = lambda q: (mix(x, X1, q), mix(y, Y1, q)); se = lambda q0, q1, c, w: tr('M%.1f %.1fL%.1f %.1f' % (*a(q0), *a(q1)), teinte(NU, c, k), w)
        s += p(poly([(x-6, 1140+b), (x+14, 1144+b), (x-120, 1480), (x-190, 1480)]), NU, op=.75)+se(0, 1, NU, 50)+se(.004, 1, PA, 34)+se(.004, .17, RO, 34)+se(.0, .03, NU, 36)+dep(9, 7, se(.03, 1, EC, 8))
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
    k = douce(15.95, 16.55, t)*(1-.35*douce(17.1, 17.6, t)); nuit = rampe(17.75, 18.45, t); w = rampe(15.40, 15.85, t); s = fond(NU)
    M = lambda c: teinte(NU, c, w)
    s += p('M-20 -20H1100V250C900 330 740 352 540 352C340 352 180 330 -20 250Z', M('#1a110f'))+tr('M-20 250C180 330 340 352 540 352C740 352 900 330 1100 250', M(RN), 7)   # la visière
    for j, (x, y) in enumerate(VER):
        s += el(x, y+12, RV+42, RV+42, '#050303')+el(x, y, RV+30, RV+30, M(EF))+el(x-3, y-3, RV+25, RV+25, M(EC))+el(x+2, y+2, RV+20, RV+20, M(EF))+el(x, y, RV+9, RV+9, '#050303'); q = (-1, 1)[j]*16
        if nuit < 1:
            im = el(x, y, RV, RV, RO)+el(mix(x, x+70-q, w), mix(y, y+30, w), mix(RV, 96, w), mix(RV, 96, w), PA)+dep(0, 330*(1-w), p(f'M{x-260} {y+64}Q{x} {y+34} {x+260} {y+64}V{y+300}H{x-260}Z', RN)+toits(61, x-250, x+250, y+56, BR, None, (26, 70))+p(f'M{x-60+q} {y+52}L{x+60+q} {y+52}L{x+190} {y+260}H{x-190}Z', RF))
            im += mets(x+q-10, y+176+2*S(t*1.7)+330*(1-w), .60, salueur(k, t)); s += clip(rond(x, y, RV), im+rect(x-RV, y-RV-20, 2*RV, (2*RV+60)*nuit, NU)+(rect(x-RV, y-RV-20+(2*RV+60)*nuit-10, 2*RV, 10, RF) if nuit > 0 else ''))
        s += clip(rond(x, y, RV), p(f'M{x-230} {y-20}L{x-20} {y-230}H{x+50}L{x-230} {y+50}Z', RC, op=mix(.30, .10, nuit)*w))
    s += tr('M512 566Q540 528 568 566', M(EF), 24)+tr('M512 561Q540 523 568 561', M(EC), 6)+tr('M30 560L-30 536M1050 560L1110 536', M(EF), 24)
    v = _f(18.7, 20.45, t); v = v*v*(3-2*v); b = 3*S(t*2.1); return vers(VER[1][0], VER[1][1], 540, 640-b, 1+.03*_f(15.4, 18.7, t), zoom(1, 5.4, v), v, s)


# ------------------------------------------------------------ 10, 11 : la salle. Elle applaudit, puis elle rit. 12, 13 : le projecteur devient le miroir
MIR = (540, 600, 318)
def scene_salle(t):
    k = rampe(20.44, 20.62, t); rire = rampe(21.7, 22.0, t); bas = douce(23.55, 24.3, t); m = rampe(23.9, 24.5, t); n = rampe(22.0, 24.1, t)
    x, y, r = 540, mix(520, MIR[1], bas), mix(330, MIR[2], bas); E = lambda c: teinte(NU, teinte(c, NU, n), k); s = fond(NU)
    if n < 1:                                                         # le rideau de scène, en plis, et sa frange ; les planches
        for i in range(-1, 14):
            X = i*92+4*S(t*1.1+i); s += rect(X, -20, 93, 900, E(RF))+rect(X, -20, 30, 900, E('#6d290b'))+rect(X+62, -20, 14, 900, E('#a8440f'))
        s += rect(-10, 846, 1100, 12, E(RO))+''.join(rect(i*22, 858, 12, 30, E(RO)) for i in range(50))+rect(-10, 888, 1100, 600, E('#a8440f'))+''.join(p(poly([(540+i*120, 888), (540+i*120+5, 888), (540+i*230+9, 1400), (540+i*230, 1400)]), E(RF)) for i in range(-6, 7))
        s += p(poly([(-190, -330), (-60, -400), (x+r*.72, y-r*.69), (x-r*.69, y+r*.72)]), RC, op=.42*k*(1-n))+p(poly([(-150, -350), (-100, -380), (x+r*.45, y-r*.45), (x-r*.45, y+r*.45)]), PA, op=.25*k*(1-n))   # le faisceau de la poursuite
    s += mur12(t, m)+(el(x+26*m, y+24*m, r+34, r+34, '#050303', op=.8*m)+el(x, y, r+34*m, r+34*m, RO)+el(x, y, r+20*m, r+20*m, RF)+el(x, y, r+9*m, r+9*m, NU) if m > 0 else '')
    # le rond : la lumière de la poursuite, et lui debout dedans. Il y reste quand elle devient le miroir
    il = mets(mix(540, MIR[0], bas), mix(842, MIR[1]+930+2*S(t*2.4), bas), mix(1.30, 2.15, bas), clamence(c=NU, lum=RF, dx=-5, detail=None, ruban=RO, face=True, tete=2.2*S(t*1.4)*(1-bas), souffle=2*S(t*2.2)*(1-bas)))
    s += el(x, y, r, r, teinte(NU, PA, k))+clip(rond(x, y, r), (p(poly([(x-340, y+120), (x+130, y-340), (x+260, y-340), (x-340, y+250)]), EC, op=m) if m > 0 else '')+(p(f'M{x-400} 838H{x+400}V1400H{x-400}Z', EC, op=1-bas) if bas < 1 else '')+il)
    if bas < 1:
        for j, (Y, e, nb, c) in enumerate(((985, .92, 9, teinte(RN, NU, n)), (1105, 1.3, 7, BR), (1285, 1.85, 5, NU))):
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
def chaud(c, k): return teinte(c, RF, min(1, k*2)) if k < .5 else teinte(RF, NU, min(1, 2*k-1))      # une lumière qui s'éteint passe par la rouille, jamais par le gris
def scene_miroir(t):
    """12 : l'encre rouille se décale, il est double. 13 : la lumière s'éteint dans le miroir ; au fond, un pont s'allume, et on y entre."""
    s = rect(-400, -400, 3200, 2400, NU)+mur12(t, 1); x, y, r = MIR; d = douce(25.35, 26.35, t); sb = 2*S(t*2.4); no = rampe(26.55, 26.95, t); v = rampe(26.85, 28.25, t)
    if v >= 1: return scene_pont(t)
    Z = zoom(1+.03*_f(24.5, 26.5, t), 3.1, v); Y = mix(y, 640, v); r2 = r*Z
    s = g(f'translate({540:.1f} {Y:.1f}) scale({Z:.4f}) translate({-x} {-y})', s+el(x+26, y+24, r+34, r+34, '#050303', op=.8)+el(x, y, r+34, r+34, RO)+el(x, y, r+20, r+20, RF)+el(x, y, r+9, r+9, NU))
    K = zoom(.62, 1, v); im = (mets(540-540*K, Y-640*K, K, scene_pont(t, rampe(26.7, 27.15, t))) if no > .55 else fond(NU)) if no > 0 else ''
    im += rect(-10, -10, 1100, 1400, chaud(PA, no/.6), op=1-rampe(.6, 1, no)) if no < 1 else ''
    il = (dep(100*d, -36*d, buste(RO, a=1.5*d, dy=sb)) if d > 0 else '')+buste(NU, RF, dy=sb)
    e = p(poly([(x-340, y+120), (x+130, y-340), (x+260, y-340), (x-340, y+250)]), EC, op=1-rampe(0, .4, no))
    if no > 0:                                                        # sans lumière, il n'est plus qu'une ombre : elle descend et devient celle du pont
        for c in (PA, RO, RF, '#2c2523'): il = il.replace(c, teinte(c, NU, no))
    q = 760*douce(26.8, 27.7, t); im += g(f'translate(540 {Y:.1f}) scale({Z:.4f}) translate({-x} {-y})', e+(dep(0, q, il) if q < 755 else ''))
    return s+clip(rond(540, Y, r2), im)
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
def pont3d(t, cz, lampes, F=900, hy=520, hc=1.62, k=1, bob=0, trem=0, aube=0, ciel=1, cite=1):
    """Rend (fond, fonction de projection). lampes : [(x, z, allumée)]. Lointain d'abord."""
    hy = hy+bob; P0 = persp(F, hy, hc); P = lambda x, y, z: P0(x, y, z-cz); L = lambda c: teinte(NU, c, k); s = fond(teinte(L('#15100f'), RO, aube))
    for y, w in ((90, 60), (240, 44), (360, 30)): s += p(f'M-20 {y+bob}C300 {y-w+bob} 700 {y+w*.6+bob} 1100 {y-w*.5+bob}V{y+w*.4+bob}C700 {y+w*1.5+bob} 300 {y+bob} -20 {y+w+bob}Z', teinte(L('#1d1513'), RO, aube))
    if aube: s += cam(540, 700, 1.07, nuages(t, teinte(L('#15100f'), RC, aube)), oy=700)+el(540, mix(hy+340, 557, aube), 321, 321, PA)
    if not ciel: s = ''
    if cite: s += ville(hy+4, teinte(L('#0d0908'), VLOIN, aube), teinte(L('#1a100d'), VPRES, aube), teinte(L('#0a0706'), VTRAIT, aube), (RO, RC, PA) if k > .6 else None)
    s += rect(-10, hy+3, 1100, 900, L('#120d0c')) if cite else ''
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
    et = [1-rampe(a, a+.12, t) if t < 60 else 1 for a in (48.15, 47.7, 47.95, 48.05)]; j = rampe(74.0, 75.2, t) if t > 60 else 0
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
    """31 → 32 : le soleil et la ville restent ; le pont de pierre descend, le pont de fer monte."""
    q = rampe(75.2, 75.95, t); q2 = rampe(75.35, 76.1, t); la = [(-2.3, 3.1, 0), (2.3, 7.4, 0), (-2.3, 13.5, 0), (2.3, 21, 0)]; s, P = pont3d(t, 0, la, F=900, hy=600, hc=1.05, aube=1, ciel=0, cite=0)
    y = mix(604, 856, q2); return arts(t, 0)+mets(540, y, mix(1, 1.35*1.07, q2), dep(-540, 0, ville(0, VLOIN, VPRES, VTRAIT, (RO, RC, PA))))+rect(-10, y, 1100, 900, '#2a1a13')+(dep(0, 900*q, s) if q < 1 else '')+dep(0, 760*(1-q2), arts(t, 1))
# ------------------------------------------------------------ 24, 27, 28 : le bar, presque noir. 26 : le juge du milieu lui ressemble
def scene_bar(t):
    fin = t > 60; ang = 1.7*S(t*1.5); a = math.radians(ang); lx, ly = 540-700*S(a)*.35, 250; d = 700*S(a)*1.3; s = N.MUR+N.patron(t)+rect(-300, -400, 1700, 1500, NU, op=.66)+N.cadre_vide()
    f = _f(64.5, 66.6, t) if fin else 0; pres = zoom(1, 17, f**1.9)   # la caméra entre dans le noir de son visage
    s += p(f'M{lx-120:.0f} {ly+56}L{lx-440-d:.0f} 905H{lx+440-d:.0f}L{lx+120:.0f} {ly+56}Z', RF, op=.9)+p(f'M{lx-84:.0f} {ly+56}L{lx-300-d:.0f} 905H{lx+300-d:.0f}L{lx+84:.0f} {ly+56}Z', RO)
    s += rect(-300, 905, 1700, 900, NU)+p('M500 960H580L600 1330L700 1400H380L480 1330Z', '#070505')
    il = mets(540+4*S(t*1.1), 1262, 1.68, clamence(lum=RC if pres < 3 else None, dx=4, detail=None, souffle=3*S(t*2.7)+2*S(t*4.3), tete=.5*S(t*1.6), face=True, c=NU))
    ta = el(540, 960, 560, 74, NU)+el(540, 946, 560, 74, RF)+el(540-d*.5, 944, 330, 42, RO)+tr('M-10 966Q540 1048 1090 966', RC, 5)+N.verre(410, 950, 1, 1, t)+N.verre(655, 990, 1.22, 1, t+2)
    s += g(f'translate({lx:.1f} {ly:.1f}) rotate({ang:.2f})', N.lampe(0))
    if fin and t < 63.2:                                               # la fente s'évase en cône de lampe et le découpe en noir ; le bar sort ensuite de l'ombre
        o, q = douce(62.5, 62.9, t), rampe(62.84, 63.2, t); A = [(530, -20), (546, -20), (546, 1400), (530, 1400)]; B = [(lx-84, ly+56), (lx+84, ly+56), (lx+300-d, 905), (lx-300-d, 905)]
        co = poly([(mix(a[0], b[0], o), mix(a[1], b[1], o)) for a, b in zip(A, B)])
        return s+rect(-300, -400, 1700, 2200, NU, op=1-q)+p(co, teinte(PA, RO, o))+clip(co if o < 1 else 'M-300 -400H1400V955H-300Z', il+(rect(-300, 960, 1700, 900, NU) if o < 1 else ''))+(f'<g opacity="{q:.3f}">{ta}</g>' if q > 0 else '')
    s += (clip('M-300 -400H1400V955H-300Z', il)+ta) if pres < 3 else il
    if pres > 1: return vers(540, 1262-1.68*385, 540, 640, 1, pres, rampe(1, 3, pres), s, ty=640)+rect(-10, -10, 1100, 1400, NU, op=rampe(66.38, 66.56, t))
    if not fin:
        z = 1+.022*max(0, t-53.2); v = rampe(56.25, 57.1, t)           # on avance sur la trace claire du mur : elle vient à la place exacte du tableau
        x, y, w, h = N.CAD; s = cam(540, 640, z, s+N.chaise(t)) if v <= 0 else vers(x+w/2, y+h/2, 540, 640, z, zoom(1, 636/w/z, v), v, s+N.chaise(t), ty=N.TY)+rect(-10, -10, 1100, 1400, NU, op=rampe(.35, .95, v))
        if v > 0: f_ = 636/w/z; Z = z*zoom(1, f_, v); X, Y = mix(540+(x+w/2-540)*z, 540, v), mix(640+(y+h/2-640)*z, N.TY, v); H = mix(h*Z, 956, v); s += g(f'rotate({-2.2*v:.3f} {X:.1f} {Y:.1f})', rect(X-w*Z/2, Y-H/2, w*Z, H, chaud(N.PALE, rampe(57.05, 57.3, t))))
        return s
    return s


PROFIL = ((14, -58), (18, -56), (28, -36), (62, -22), (98, 0), (120, 26), (128, 44))
def lampe11(a):
    """La suspension, surface de révolution. a : bascule en radians, 0 de profil, pi/2 face à nous. Le bord reste en (0, 44)."""
    if a <= 0: return N.lampe(0)
    c_, s_ = C(a), S(a); R = lambda r, h, f0=0, f1=2*PI, n=80: [(r*C(f0+(f1-f0)*i/n), 44+(h-44)*c_+r*S(f0+(f1-f0)*i/n)*s_) for i in range(n+1)]
    o = tr(f'M0 -760V{44-102*c_:.1f}', NN, 8)
    for (r0, h0), (r1, h1) in zip(PROFIL, PROFIL[1:]): o += p(coque(R(r0, h0)+R(r1, h1)), RO)+p(poly(R(r0, h0, PI*.98, PI*1.22, 6)+R(r1, h1, PI*.98, PI*1.22, 6)[::-1]), RC)
    return o+p(poly(R(128, 44)), RF)+p(poly(R(119, 44)), teinte(RF, RO, s_))+(el(0, 44+14*c_, 34+50*s_, math.hypot(20*c_, (34+50*s_)*s_), PA))
def scene_lampe(t):
    """29 : dans le noir, la lampe descend et se tourne vers nous d'un seul geste, sans arrêt. Son disque prend des baleines : c'est le parapluie."""
    m = rampe(66.3, 68.75, t); a = PI/2*rampe(66.75, 68.75, t); f = S(a); v = douce(68.45, 69.75, t); b = 2.6*S((t-66.5)*2.1)*(1-v)*(1-.6*m); s = scene_seul(t, 0, rampe(.25, 1, v), 0) if v > .2 else fond(NU)
    x, y = mix(540-7*b, UMB[0], v), mix(mix(-30, 600, m), UMB[1], v); e = zoom(1, 2.9, m)
    if v < .5:                                                        # le faisceau, trois plans francs, qui se rabat sur nous
        o = rampe(0, .25, m)*(1-rampe(0, .5, v)); u = mix(44, 0, f)*e
        for c, w, l in ((BR, 760, 1), (RN, 520, .85), (RF, 350, .7)): s += p(poly([(x-128*e*l, y+u), (x+128*e*l, y+u), (x+w*1.15, 1420), (x-w*1.15, 1420)]), c, op=o)
    if v < 1:
        k = 1-rampe(0, .6, v); q = e*mix(.35, 1, k)
        if k > .02: s += g(f'translate({x:.1f} {y:.1f}) rotate({b:.2f}) scale({q:.3f}) translate(0 {-44*f:.1f})', lampe11(max(a, .001)))
        if v > 0: s += mets(x, y, 1, ombrelle(mix(.84*e, UMB[2], v), rampe(.05, .75, v)), 7*S(t*1.6)*v+3*S(t*3.7)*v)
    else: s = scene_seul(t, 0)
    return s
