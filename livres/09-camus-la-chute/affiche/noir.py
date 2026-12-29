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
ALLURE = .30                                                           # le travelling avant, du 6 à la voiture : tout grandit de 30 % par seconde, sans jamais s'arrêter
def dolly(t):
    """À partir de 10,6 s la caméra accélère un peu, puis garde la même allure jusqu'à la voiture."""
    d0 = ZLUI-1.5*2.6; u = max(0, t-10.6); r0 = 1.5/d0; return d0-d0*math.exp(-(r0*u+(ALLURE-r0)*(u*u/1.6 if u < .8 else u-.4)))-1.5*(t-10.6)
def loin6(t): return ZLUI-avance(t)                                    # la distance de lui à nous
def ouvre(t): return 24*_f(11.95, 12.80, t)**1.9                       # les arches s'écartent autour de lui
def enfilade(t, seul=False):
    """seul : rien que les arches, qui s'ouvrent."""
    av = avance(t); cx = 1.5*(1-sort(8.0, 9.3, t)); P0 = persp(760, HOR, 1.72); P = lambda x, y, z: P0(x-cx, y, z)
    s = fond(RO)+p(poly([(-20, 420), (1100, 330), (1100, 420), (-20, 500)]), RC, op=.8)+el(540, HOR, 150, 150, PA)
    if seul: s = ''; av += ouvre(t)
    zf = max(1, 27-av); yf = P(0, 0, zf)[1]; g4 = lambda x0, x1, X0, X1, c: p(poly([P(x0, 0, zf), P(x1, 0, zf), P(X1, 0, .8), P(X0, 0, .8)]), c)
    if not seul: s += rect(-10, yf, 1100, 900, RN)+g4(-3.4, 3.4, -3.4, 3.4, RO)+g4(-1.9, 1.9, -1.9, 1.9, RC); d = ZLUI-av
    a = 4.4; Z = sorted((z for z in (4.7*i+3-av for i in range(-1, 6)) if z > .7), reverse=True); fait = 0
    for z in Z+[-1]:
        if not seul and not fait and z < d:                                         # lui et son ombre, à leur place dans la profondeur
            e = 760*1.80/474/d; X, Y = P(0, 0, d); fait = 1
            s += p(ombre(lambda q, h: P(q/113*.43, 0, 1/(1/d+(1/min(d*.45, 1.1)-1/d)*(h/474)))), NU, op=.96)+mets(X, Y, e, clamence(c=NU, lum=teinte(NU, RO, rampe(1.7, 4.2, d)) if d > 1.7 else None, detail=teinte(NU, '#2c2422', rampe(1.7, 4.2, d)) if d > 1.7 else None, ruban=teinte(NU, RO, rampe(.7, 1.6, d)), vent=6*S(t*1.7)+2*S(t*3.9), souffle=2.5*S(t*2.2)))
        if z < 0: break
        q = max(0, min(1, (z-2)/18)); face = teinte(NU, RN, q); chant = teinte(RF, RO, q)
        for z_, c in ((z+1.5, chant), (z, face)):
            pts = [P(-a, 0, z_), P(-a, 6.2, z_)]+[P(a*C(PI-PI*i/18), 6.2+a*S(PI*i/18), z_) for i in range(1, 18)]+[P(a, 6.2, z_), P(a, 0, z_)]; s += pair('M-9000 -9000H9000V9000H-9000Z'+poly(pts+[P(a, -30, z_), P(-a, -30, z_)]), c)
        w = 760/z
        for sg in (-1, 1): X = P(sg*a, 0, z)[0]; s += p(f'M{X-sg*.16*w:.1f} {P(0, 6.35, z)[1]:.1f}H{X+sg*4*w:.1f}V{P(0, 5.95, z)[1]:.1f}H{X-sg*.16*w:.1f}Z', chant)+p(f'M{X-sg*.13*w:.1f} {P(0, .55, z)[1]:.1f}H{X+sg*4*w:.1f}V{P(0, 0, z)[1]:.1f}H{X-sg*.13*w:.1f}Z', chant)
    return s
def pilier(t, avant, apres):
    """4 → 5 : la caméra glisse derrière un pilier noir et découvre l'enfilade."""
    q = douce(7.75, 8.75, t); x = mix(1120, -900, q); s = clip(f'M-20 -20H{x+40:.0f}V1400H-20Z', dep(-260*q, 0, avant)) if x > -40 else ''
    return s+(clip(f'M{x+740:.0f} -20H1100V1400H{x+740:.0f}Z', apres) if x < 340 else '')+rect(x, -20, 780, 1420, NU)+rect(x+752, -20, 28, 1420, RF)+rect(x+772, -20, 8, 1420, RO)


# ------------------------------------------------------------ 7, début : « Il défend les pauvres ». Le palais de justice, la nuit ; lui, tout petit, devant la grande porte
def cercles(x, y, C_, r0, pas, k=1.13):
    R_ = [r0]
    for _ in C_[1:]: R_.append(R_[-1]*k+pas)
    return ''.join(el(x, y, f'{r:.0f}', f'{r:.0f}', c) for r, c in list(zip(R_, C_))[::-1])
def colonne(x, y0, y1, w, f):
    """Une colonne cannelée, éclairée du côté de la porte (à droite si f > 0)."""
    s = ''; T_ = ('#1d0d08', '#2c130b', '#43190b', '#6b270b', RF, RO, RC); n = 7; tr_ = lambda u, y: x+(u-.5)*w*(1-.10*(y1-y)/(y1-y0))
    for i in range(n): j = i if f > 0 else n-1-i; a, b = i/n, (i+1)/n; s += p(poly([(tr_(a, y0), y0), (tr_(b, y0)+.6, y0), (tr_(b, y1)+.6, y1), (tr_(a, y1), y1)]), T_[j])+p(poly([(tr_(a, y0), y0), (tr_(a, y0)+2.2, y0), (tr_(a, y1)+2.4, y1), (tr_(a, y1), y1)]), '#120907', op=.55)
    c = lambda dx, y, h, c_: rect(x-w/2-dx, y, w+2*dx, h, c_)
    s += c(3, y0-10, 12, '#6b270b')+c(11, y0-24, 15, RF)+c(11, y0-24, 4, RC)+p(f'M{x-w/2-11} {y0-10}q8 14 -3 18q-13 -2 -10 -18ZM{x+w/2+11} {y0-10}q-8 14 3 18q13 -2 10 -18Z', RF)
    return s+c(5, y1-4, 10, '#6b270b')+c(11, y1+5, 15, RF)+c(11, y1+5, 4, RC)
def nuage7(x, y, w, h, c, op=1): return p(f'M{x-w} {y}C{x-w*.4:.0f} {y-h*1.6:.0f} {x+w*.1:.0f} {y-h*.3:.0f} {x+w*.4:.0f} {y-h}C{x+w*.7:.0f} {y-h*1.4:.0f} {x+w*.9:.0f} {y-h*.2:.0f} {x+w} {y}C{x+w*.4:.0f} {y+h*.7:.0f} {x-w*.5:.0f} {y+h*.8:.0f} {x-w} {y}Z', c, op=op)
PORTE = [(456, 862, 1), (456, 566), (464, 520), (490, 486), (540, 470), (590, 486), (616, 520), (624, 566), (624, 862, 1)]
def palais(t, q=1):
    """q : la lumière de la porte, de 0 (le soleil du 6) à 1."""
    s = cercles(540, 600, ['#8c3510', '#7a2f0e', '#6b270b', '#5d230b', RN, '#35160c', '#2a120b', '#20100b'], 330, 40, 1.13)
    for x, y, w, h, v in ((170, 96, 260, 15, 9), (930, 150, 250, 14, -7), (90, 268, 210, 11, 6), (1010, 330, 190, 11, -8)): s += nuage7(x+v*(t-12.5), y, w, h, '#170d0a', .6)
    s += p('M392 214Q396 96 540 84Q684 96 688 214Z', '#35160c')+p('M452 214Q452 104 540 86Q628 104 628 214Z', '#4a1f11')+''.join(tr(f'M{540+d} 214Q{540+d*.8:.0f} 128 540 86', '#22100a', 4) for d in (-96, -48, 0, 48, 96))+rect(376, 206, 328, 26, '#43190b')+rect(376, 206, 328, 5, RF)+rect(526, 46, 28, 42, '#43190b')+tr('M540 46V12', '#43190b', 6)   # le dôme
    s += rect(-420, 420, 1920, 470, '#22100a')+rect(-430, 404, 1940, 22, '#4a1f11')+rect(-430, 404, 1940, 5, RF)            # les deux ailes, leurs fenêtres
    for x in (-236, -166, -96, -26, 44, 114, 934, 1004, 1074, 1144, 1214, 1284): s += p(f'M{x-6} 700V540Q{x-6} 500 {x+16} 500Q{x+38} 500 {x+38} 540V700Z', '#4a1f11')+p(f'M{x} 696V542Q{x} 508 {x+16} 508Q{x+32} 508 {x+32} 542V696Z', '#120907')+tr(f'M{x+16} 510V696M{x} 600H{x+32}', '#4a1f11', 4)
    for j in range(9): s += tr(f'M-420 {446+j*52}H1500', '#1a0c08', 4)
    s += rect(164, 424, 752, 450, '#1c0d08'); r = random.Random(7)
    for j in range(9):                                                 # le mur du fond, chaud près de la porte
        for i in range(12): x = 168+i*63+31*(j % 2); y = 430+j*48; k = max(0, 1-math.hypot(x+28-540, (y-660)*.8)/330); s += rect(x, y, 58, 43, teinte('#24110b', RO, .72*k**1.3)) if x < 880 else ''
    s += p('M432 866V566C434 500 470 444 540 440C610 444 646 500 648 566V866Z', RF)+p('M444 866V566C446 508 480 458 540 454C600 458 634 508 636 566V866Z', RC)+p(forme(PORTE, 8), PA)
    s += p('M118 380L540 176L962 380Z', '#43190b')+p('M196 366L540 200L884 366Z', '#26120c')+tr('M118 380L540 176L962 380', RC, 9)+tr('M196 366L540 200L884 366Z', '#6b270b', 5)                                  # le fronton
    s += g('translate(540 318) scale(.54) translate(-540 -318)', tr('M540 232V340M456 254Q498 230 540 244Q582 230 624 254M456 254l-26 50M456 254l26 50M624 254l-26 50M624 254l26 50', RC, 7)+p('M422 304H490Q482 332 456 332Q430 332 422 304ZM590 304H658Q650 332 624 332Q598 332 590 304Z', RC)+p('M508 350Q512 334 540 334Q568 334 572 350Z', RC)+el(540, 230, 8, 8, PA))      # la balance, au large dans le triangle
    s += rect(110, 380, 860, 44, '#4a1f11')+rect(110, 380, 860, 6, RC)+rect(110, 402, 860, 4, '#2c130b')+''.join(rect(124+i*28.5, 410, 15, 10, '#2c130b') for i in range(30))
    for x in (214, 314, 414, 666, 766, 866): s += colonne(x, 450, 842, 56, 1 if x < 540 else -1)
    for sg in (-1, 1):                                                 # les rayons entre les colonnes
        for a, b in ((464, 500), (510, 530)): s += p(poly([(540+sg*(540-a), 880), (540+sg*(540-b), 880), (540+sg*(540-b)*3.4, 1400), (540+sg*(540-a)*4.4, 1400)]), RC, op=.10)
    s += rect(84, 862, 912, 16, '#6b270b')+rect(84, 862, 912, 5, RC)+rect(40, 878, 1000, 20, '#43190b')+rect(40, 878, 1000, 5, RF)
    s += rect(-420, 898, 1920, 1100, '#1f100b')+p(poly(ALLEE), RF)
    for j in range(13):                                                # le parvis
        y = 903+j*j*4.4+j*16; h = 13+j*8.6; w = 34+j*14
        for i in range(-14, 15):
            x = 540+(i+.5*(j % 2))*w; k = abs(x-540)/(84+j*50); c = PA if k < .34 else '#f2b48c' if k < .58 else RC if k < .82 else RO if k < 1.08 else '#4a1f11' if k < 1.7 else '#2a130c'; s += p(forme([(x-w*.45, y+h*.08), (x, y), (x+w*.45, y+h*.08), (x+w*.47, y+h*.84), (x, y+h*.93), (x-w*.47, y+h*.84)], 4), (PA, '#f6e6cc', EC, '#f1d3ae')[(i*7+j*3) % 4] if c == PA else teinte(c, RO, .13*((i*7+j*3) % 4)) if k < 1.08 else c)
    return s
ALLEE = [(446, 898), (634, 898), (1356, 1900), (-276, 1900)]
def monture(cx, cy, r, sol, k=1):
    """Un réverbère à globe, noir, planté devant le palais. k : son échelle."""
    a = lambda dx, dy=0: f'{cx+dx*k:.1f}'; return p(f'M{a(-7)} {cy+r-2:.1f}H{a(7)}L{a(9)} {sol-60*k:.1f}H{a(-9)}Z', NU)+p(forme([(cx-9*k, sol-72*k, 1), (cx+9*k, sol-72*k, 1), (cx+15*k, sol-40*k), (cx+26*k, sol-8*k), (cx+30*k, sol, 1), (cx-30*k, sol, 1), (cx-26*k, sol-8*k), (cx-15*k, sol-40*k)]), NU)+rect(cx-20*k, cy+r-4*k, 40*k, 10*k, NU)+rect(cx-13*k, cy+r+26*k, 26*k, 7*k, NU)+p(f'M{a(-16)} {cy-r+3*k:.1f}H{a(16)}L{a(7)} {cy-r-12*k:.1f}H{a(-7)}Z', NU)
AX = 745                                                              # la hauteur de l'œil : le palais grandit autour de ce point
def ZP(t): return .50*math.exp(ALLURE*(t-11.95))                       # la même allure que dans le 6 : pas de pause devant le palais
def vue(t, x, y): z = ZP(t); return 540+(x-540)*z, AX+(y-AX)*z
LAMPES7 = [(338, 640), (742, 648)]
def vers_phares(t):
    """Un seul mouvement : les globes sont immobiles devant le palais, partent doucement et rejoignent les phares sans jamais s'arrêter.
    Rend (échelle, dx, dy) : toute la voiture est posée sur ses phares, donc sur les globes."""
    H_ = scene_traverse(t, sonde=True); w = rampe(13.05, 14.85, t); G_ = [(mix(vue(t, *l)[0], h[0], w), mix(vue(t, *l)[1], h[1], w)) for l, h in zip(LAMPES7, H_)]
    e = (G_[1][0]-G_[0][0])/(H_[1][0]-H_[0][0]); return e, G_[0][0]-e*H_[0][0], (G_[0][1]+G_[1][1]-e*(H_[0][1]+H_[1][1]))/2
def globes(t):
    e, dx, dy = vers_phares(t); u = rampe(13.05, 13.52, t); z = ZP(t); return [(dx+e*h[0], dy+e*h[1], mix(43*z, e*h[2], u), mix(43*z, e*h[3], u)) for h in scene_traverse(t, sonde=True)]
def flaque7(t):
    """L'allée de lumière du palais s'élargit : c'est la route devant les phares. À l'écran."""
    e, dx, dy = vers_phares(t); m = douce(13.24, 13.86, t); A = contour([vue(t, *u) for u in ALLEE], 80); B = contour([(dx+e*x, dy+e*y) for x, y in scene_traverse(t, sonde='sol')], 80)
    return [(mix(a[0], b[0], m), mix(a[1], b[1], m)) for a, b in zip(A, B)]
def scene_palais(t):
    """6 → 7 : il ne bouge pas ; les arches s'ouvrent, le jour tombe, le soleil devient la grande porte. Puis les deux globes restent allumés : ce sont les phares."""
    q = rampe(11.95, 12.62, t); nuit = rampe(13.30, 13.52, t); z = ZP(t); Z = lambda s_: cam(540, AX, z, s_, oy=AX); d6 = loin6(t); HP = 760*1.8/d6; yf = HOR+HP*1.72/1.8; zf = 27-ZLUI+d6; y0 = HOR+760*1.72/zf
    s = fond(teinte(RO, '#170d0a', q))
    if q < 1: s += p(poly([(-20, 420), (1100, 330), (1100, 420), (-20, 500)]), teinte(RC, '#170d0a', q), op=round(.8*(1-q), 3))
    s += g('scale(1)', Z(palais(t)), round(rampe(11.95, 12.2, t), 3))                                       # il est au bout de la galerie, on arrive vers lui
    if q < 1:
        A = contour([(540+150*C(a), HOR+150*S(a)) for a in [2*PI*i/60 for i in range(60)]], 80); B = contour([vue(t, *u) for u in lissage(PORTE, 8)], 80); d = poly([(mix(a[0], b[0], q), mix(a[1], b[1], q)) for a, b in zip(A, B)])
        sol = mix(y0, vue(t, 0, 898)[1], q); s += clip(f'M-20 -20H1100V{sol:.0f}H-20Z', p(d, PA))
        u = 1-rampe(12.25, 12.62, t)
        if u > 0:
            s += rect(-10, sol, 1100, 700, RN, op=round(u, 3))
            for w0, w1, c in ((760*3.4/zf, 1335, RO), (760*1.9/zf, 746, RC)): s += p(poly([(540-w0, sol), (540+w0, sol), (540+w1, 1420), (540-w1, 1420)]), c, op=round(u, 3))
    al = rampe(12.0, 12.3, t)
    if nuit > 0: s += rect(-10, -10, 1100, 1400, NU, op=round(nuit, 3))
    if t > 13.24: s += p(poly(flaque7(t)), RF, op=round(rampe(13.24, 13.46, t), 3))
    om = 1-rampe(13.26, 13.44, t)
    def ou(a, u): d_ = d6; zz = 1/(1/d_+(1/min(d_*.45, 1.1)-1/d_)*(u/474)); return 540+760*a/113*.43/zz, HOR+760*1.72/zz
    s += p(ombre(ou), NU, op=round(.93*om, 3)) if om > .01 else ''
    if nuit < 1: s += mets(540, yf, HP/474, clamence(c=NU, lum=teinte(RC, NU, nuit), dx=7, detail=None, ruban=teinte(RO, NU, nuit), souffle=2.5*S(t*2.2), vent=6*S(t*1.7)))
    if al > 0:
        for (x, y, rx, ry), l in zip(globes(t), LAMPES7):
            lu = 1-rampe(13.40, 13.60, t); s += (el(f'{x:.1f}', f'{y:.1f}', f'{rx*2.4:.1f}', f'{ry*2.4:.1f}', RO, op=round(.16*lu*al, 3))+el(f'{x:.1f}', f'{y:.1f}', f'{rx*1.62:.1f}', f'{ry*1.62:.1f}', RO, op=round(.30*lu*al, 3)))+(g('scale(1)', monture(x, y, ry, vue(t, 0, 985)[1], z), round(al*(1-nuit), 3)) if nuit < 1 else '')+el(f'{x:.1f}', f'{y:.1f}', f'{rx:.1f}', f'{ry:.1f}', PA, op=round(al, 3))
    return s+(enfilade(t, True) if ouvre(t) < 21 else '')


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

TOLE = ((NU, '#6a280e', RO), (2.0, 4.3))                               # trois tons et leurs deux seuils
ACIER = (('#17100e', '#6a280e', EC), (1.7, 4.1))
def berline(W, pr, L, ech, ya):
    """Une berline d'avant-guerre, face avant en z = 0. Laque noire : une lampe de rue en haut à gauche, la chaussée éclairée qui renvoie par-dessous."""
    lum = lambda n: max(0, sum(a*b for a, b in zip(n, (-.52, .74, -.42))))
    laque = (lambda n: .1+6.9*lum(n)**2.3+2.6*max(0, -.35*n[1]-.9*n[2])**3, *TOLE); chrome = (lambda n: 4.9*lum(n)**1.2, *ACIER)
    F_ = []; D = lambda pts, c, biais=.12: F_.append((sum(pr(x, z) for x, y, z in pts)/len(pts)-biais, poly([W(*u) for u in pts]), c))
    def N_(G, ton):
        """Une surface en volume, en aplats francs : la valeur de lumière est calculée aux nœuds, et chaque ton est découpé net le long de son seuil."""
        va, co, se = ton; I, K = len(G), len(G[0]); c = [sum(q[i] for r in G for q in r)/(I*K) for i in range(3)]
        def normale(i, k):
            a, b, u_, v_ = G[max(0, i-1)][k], G[min(I-1, i+1)][k], G[i][max(0, k-1)], G[i][min(K-1, k+1)]; u, v = [b[q]-a[q] for q in (0, 1, 2)], [v_[q]-u_[q] for q in (0, 1, 2)]
            n = [u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0]]; l = math.sqrt(sum(x*x for x in n)) or 1; return [x/l for x in n]
        n = normale(I//2, K//2); m = G[I//2][K//2]; sg = 1 if sum(n[q]*(m[q]-c[q]) for q in (0, 1, 2)) > 0 else -1
        X_ = [[W(*q) for q in r] for r in G]; Z_ = [[pr(q[0], q[2]) for q in r] for r in G]; V = [[va([sg*x for x in normale(i, k)]) for k in range(K)] for i in range(I)]
        for i in range(I-1):
            for k in range(K-1):
                N4 = ((i, k), (i, k+1), (i+1, k+1), (i+1, k)); z = sum(Z_[a][b] for a, b in N4)/4; q = [(X_[a][b], V[a][b]) for a, b in N4]; vs = [v for _, v in q]; b0 = sum(min(vs) >= t_ for t_ in se)
                F_.append((z, poly([x for x, _ in q]), co[b0]))
                for r, t_ in enumerate(se[b0:], b0+1):
                    if max(vs) <= t_: break
                    o = []
                    for (x0, v0), (x1, v1) in zip(q, q[1:]+q[:1]):
                        if v0 >= t_: o.append(x0)
                        if (v0 >= t_) != (v1 >= t_): f = (t_-v0)/(v1-v0); o.append((mix(x0[0], x1[0], f), mix(x0[1], x1[1], f)))
                    if len(o) > 2: F_.append((z-1e-5*r, poly(o), co[r]))
    sup = lambda c, e: (abs(c)**e)*(1 if c > 0 else -1)
    arc = lambda w, y0, h, z, n=36, e=.72: [(w*sup(C(PI*i/n), e), y0+(h-y0)*sup(S(PI*i/n), e), z) for i in range(n+1)]
    # habitacle, puis capot
    N_([arc(w, .55, h, z, 30, .5) for z, w, h in ((1.46, .62, 1.08), (1.50, .62, 1.20), (1.56, .62, 1.36), (1.64, .62, 1.49), (1.76, .63, 1.555), (1.95, .64, 1.59), (2.2, .65, 1.61), (2.6, .66, 1.62), (3.0, .65, 1.55), (3.4, .62, 1.34), (3.7, .56, 1.0))], laque)
    N_([arc(w, .45, h, z) for z, w, h in [(.02, .27, .97)]+[(.10+i*.1, .30+.0215*i, 1.0+.022*min(1, i/3)+.0045*i) for i in range(15)]], laque)
    # pare-brise en deux glaces, reflet, essuie-glaces ; vitres de côté
    g_ = lambda x, k: (x*mix(.50, .44, k), mix(1.14, 1.42, k), mix(1.46, 1.56, k)); gz = pr(0, 1.51)
    V_ = lambda pts, c, r: F_.append((gz-.05-r, poly([W(*u) for u in pts]), c))
    V_([g_(-1.1, -.12), g_(1.1, -.12), g_(1.1, 1.12), g_(-1.1, 1.12)], NU, .30)
    for a, b in ((-1, -.05), (.05, 1)): V_([g_(a, 0), g_(b, 0), g_(b, 1), g_(a, 1)], '#1d0e0a', .34)
    V_([g_(-.85, 0), g_(-.55, 0), g_(-.12, 1), g_(-.42, 1)], RF, .38); V_([g_(.30, 0), g_(.62, 0), g_(1, .85), g_(1, 1), g_(.74, 1)], RN, .38)
    for sg in (-1, 1):
        # flancs, portes, vitres
        c_ = .655*sg; vu = sg*S(ya) > .02
        N_([[(sg*.66, y, z) for y in (.30, .5, .75, 1.0)] for z in (1.45, 2.0, 2.6, 3.2, 3.7)], (lambda n: 0, ('#241410',), ()))
        if vu:
            for a, b in ((1.92, 2.42), (2.52, 3.0)): D([(c_, 1.10, a), (c_, 1.10, b), (sg*.60, 1.42, b-.03), (sg*.60, 1.42, a+.10)], '#1d0e0a', .25); D([(c_, 1.10, a+.12), (c_, 1.10, a+.24), (sg*.60, 1.42, a+.36), (sg*.60, 1.42, a+.24)], RF, .28)
            [D([(sg*.68, 1.02, 1.5+i*.2), (sg*.68, 1.02, 1.71+i*.2), (sg*.68, 1.045, 1.71+i*.2), (sg*.68, 1.045, 1.5+i*.2)], RO, .3) for i in range(10)]; D([(sg*.67, .4, 2.46), (sg*.67, 1.0, 2.46), (sg*.67, 1.0, 2.485), (sg*.67, .4, 2.485)], '#050303', .2)
        # roues : pneu, jante, enjoliveur
        for zc in (.50, 3.0):
            ro = lambda r, x: [(sg*x, .31+r*C(2*PI*i/28), zc+r*S(2*PI*i/28)) for i in range(29)]
            N_([ro(.31, .68), ro(.31, .80), ro(.29, .86), ro(.22, .88)], (lambda n: 0, ('#050303',), ()))
            if vu: D(ro(.215, .885), NU, .1); D(ro(.17, .888), RF, .12); D(ro(.07, .905), NU, .14)
        # ailes : un boudin qui part du pare-chocs, passe la roue et file en marchepied
        for prof in (((-.06, .30), (-.09, .44), (-.04, .60), (.08, .73), (.26, .81), (.46, .83), (.68, .79), (.90, .69), (1.12, .56), (1.34, .44), (1.56, .36), (1.85, .33)), ((2.35, .34), (2.45, .52), (2.62, .70), (2.85, .81), (3.1, .82), (3.35, .72), (3.55, .54), (3.68, .34))):
            Q = [tuple(.5*(2*B[q]+(C_[q]-A_[q])*f+(2*A_[q]-5*B[q]+4*C_[q]-E[q])*f*f+(3*B[q]-A_[q]-3*C_[q]+E[q])*f**3) for q in (0, 1)) for A_, B, C_, E in zip((prof[0],)+prof, prof, prof[1:], prof[2:]+(prof[-1],)) for f in (0, .25, .5, .75)]+[prof[-1]]
            G = []
            for i, (z, y) in enumerate(Q):
                z0, y0 = Q[max(0, i-1)]; z1, y1 = Q[min(len(Q)-1, i+1)]; l = math.hypot(z1-z0, y1-y0) or 1; nz, ny = -(y1-y0)/l, (z1-z0)/l
                G.append([(sg*(.765+.185*sup(C(PI*k/28), .8)), y+ny*(.13*sup(S(PI*k/28), .8)-.10), z+nz*(.13*sup(S(PI*k/28), .8)-.10)) for k in range(29)])
            N_(G, laque)
        # le phare : une coupelle chromée sur son pied
        cu = lambda r, z: [(sg*.55+r*C(2*PI*i/28), .74+r*S(2*PI*i/28), z) for i in range(29)]
        N_([cu(.012, .24), cu(.07, .21), cu(.115, .15), cu(.150, .07), cu(.172, -.02), cu(.182, -.09)], chrome); D(cu(.186, -.10), NU, .04)
        D([(sg*.53, .60, .02), (sg*.57, .60, .02), (sg*.60, .44, .06), (sg*.52, .44, .06)], NU, 0)
    # calandre : une coque chromée en écu, des lames en creux
    ecu = lambda k, z: [(x*k, .66+(y-.66)*k, z) for x, y in lissage([(0, .985), (.13, .965), (.235, .89), (.285, .75), (.27, .56), (.20, .37), (0, .325), (-.20, .37), (-.27, .56), (-.285, .75), (-.235, .89), (-.13, .965)], 3)]
    ex, inn = ecu(1.0, .03), ecu(.86, -.07); N_([r+[r[0]] for r in (ecu(1.03, .06), ecu(.99, -.03), ecu(.93, -.075), inn)], chrome); D(inn, '#0a0504', .02)
    for i in range(-4, 5):
        x = i*.054; hh = .285*math.sqrt(max(0, 1-(x/.262)**2)); hb = .30*(1-(abs(x)/.262)**2.6)
        if hh > .04: zc = -.085-.03*(1-(x/.26)**2); D([(x-.015, .66-hb, zc+.02), (x+.012, .66-hb, zc+.02), (x+.012, .66+hh*.95, zc+.03), (x-.015, .66+hh*.95, zc+.03)], (RO if i < 3 else RF), .06)
    D([(-.010, 1.0, .06), (.010, 1.0, .06), (.012, 1.09, 1.48), (-.012, 1.09, 1.48)], RO, .2)
    # pare-chocs : une lame ronde et cintrée, deux butoirs, une plaque vierge
    ba = [(-1.0+i*.1) for i in range(21)]; bz = lambda x: -.27+.20*abs(x)**2.4
    N_([[(x, .36+.055*C(PI*(k/8-.0)), bz(x)-.05*S(PI*k/8)) for k in range(9)] for x in ba], (lambda n: n[1], (NU, '#6a280e', PA), (-.15, .5)))
    for x in (-.36, .36): N_([[(x+.035*C(PI*k/6), y, bz(x)-.05-.05*S(PI*k/6)*(1 if .28 < y < .48 else .3)) for k in range(7)] for y in (.25, .29, .36, .43, .49, .52)], chrome)
    D([(-.19, .19, -.24), (.19, .19, -.24), (.19, .28, -.24), (-.19, .28, -.24)], '#050303', .1); D([(-.175, .20, -.245), (.175, .20, -.245), (.175, .27, -.245), (-.175, .27, -.245)], '#6a280e', .12)
    F_.sort(key=lambda q: -q[0]); return ''.join(f'<path d="{q}" fill="{L(c)}" stroke="{L(c)}" stroke-width="1"/>' for _, q, c in F_)
def scene_traverse(t, sonde=None):
    """7 : on passe devant une voiture arrêtée, la canne blanche devant nous. Ses deux phares grossissent : ce seront les deux verres du plan 8."""
    k = rampe(13.50, 13.88, t); v = mix(.72, 1, _f(13.05, 15.35, t)**1.9); fin = rampe(14.75, 15.35, t); L = lambda c: teinte(teinte(NU, c, k), NU, fin)
    b = 0; ya = math.radians(mix(44, 0, v)); d = mix(4.5, 1.95, v); X0 = mix(-.55, 0, v); F = 900; hy = mix(455, 610, v)+b; hc = mix(1.42, .74, v)
    def W(x, y, z):                                                   # repère de la voiture : x en largeur, z vers l'arrière
        u = x*C(ya)+z*S(ya)+X0; w = max(.28, z*C(ya)-x*S(ya)+d); return 540+F*u/w, hy+F*(hc-y)/w
    Q = lambda pts, c, **q: p(poly([W(*u) for u in pts]), L(c), **q); T = lambda pts, c, w: tr('M'+'L'.join('%.1f %.1f' % W(*u) for u in pts), L(c), w)
    if sonde is True:
        o = []
        for sg in (-1, 1): f_ = [W(*u) for u in arc3(sg*.55, .74, -.12, .150, .150, 0, 2*PI, 72)]; xs, ys = [a[0] for a in f_], [a[1] for a in f_]; o.append(((min(xs)+max(xs))/2, (min(ys)+max(ys))/2, (max(xs)-min(xs))/2, (max(ys)-min(ys))/2))
        return o
    tr7 = vers_phares(t) if t < 14.85 else (1, 0, 0); s = rect(-500, -400, 2100, 2200, L('#120c0b')); px = mix(150, -40, v)                      # la rue derrière, presque éteinte
    for i in range(-3, 9):
        x = px+i*190; s += rect(x, -300, 178, hy+310, L('#1c120f' if i % 2 else '#180f0d'))
        for j in range(4): s += rect(x+24, 20+j*130, 42, 78, L(RO if (i*3+j) % 7 == 0 else '#2a1913'))+rect(x+108, 20+j*130, 42, 78, L(RC if (i*5+j) % 9 == 4 and j < 3 else '#2a1913'))
    s += rect(-500, hy+26, 2100, 1600, L('#17100e'))
    def pan(q):                                                       # un aplat au sol, coupé au ras de l'objectif
        r = []; q = [(x*C(ya)+z*S(ya)+X0, z*C(ya)-x*S(ya)+d) for x, z in q]
        for (x0, z0), (x1, z1) in zip(q, q[1:]+q[:1]):
            if z0 >= .3: r.append((x0, z0))
            if (z0 >= .3) != (z1 >= .3): g_ = (.3-z0)/(z1-z0); r.append((mix(x0, x1, g_), .3))
        return poly([(540+F*x/z, hy+F*hc/z) for x, z in r]) if len(r) > 2 else ''
    if sonde == 'sol': return [tuple(map(float, u.split())) for u in pan([(-.8, 0), (.8, 0), (3.6, -7), (-3.6, -7)])[1:-1].split('L')]
    sol = lambda q, c: p(pan(q), L(c)) if pan(q) else ''
    s += (p(poly([((x-tr7[1])/tr7[0], (y-tr7[2])/tr7[0]) for x, y in flaque7(t)]), RF) if t < 13.86 else sol([(-.8, 0), (.8, 0), (3.6, -7), (-3.6, -7)], RF))+''.join(sol([(a*.55-.14, -.1), (a*.55+.14, -.1), (a*1.1+1.0, -7), (a*1.1-1.0, -7)], RO) for a in (-1, 1))+sol([(-1.1, 3.9), (1.1, 3.9), (1.0, -.12), (-1.0, -.12)], '#050303')
    ba = [pan([(i*.92-.24, -.75), (i*.92+.24, -.75), (i*.92+.24, -4.2), (i*.92-.24, -4.2)]) for i in range(-9, 10)]; ba = [q for q in ba if q]   # le passage piéton : crème dans les phares, brun dans l'ombre
    s += ''.join(p(q, L('#5b463b')) for q in ba)+clip(pan([(-.8, 0), (.8, 0), (3.6, -7), (-3.6, -7)]), ''.join(p(q, teinte(teinte(RF, PA, k), NU, fin)) for q in ba))
    s += berline(W, lambda x, z: z*C(ya)-x*S(ya)+d, L, 1/d, ya)
    m = rampe(14.3, 15.38, t); D_ = []                                # les phares : un disque dans sa cuvette ; l'éblouissement les fait grandir
    for sg, V in zip((-1, 1), VER):
        w = W(sg*.55, .74, -.12); f_ = [W(*u) for u in arc3(sg*.55, .74, -.12, .150, .150, 0, 2*PI, 72)]; c = (V[0], V[1]); D_.append(poly([(mix(x, c[0]+RV*C(2*PI*i/72), m), mix(y, c[1]-RV*S(2*PI*i/72), m)) for i, (x, y) in enumerate(f_)]))
    for q, V in zip(D_, VER):                                         # le halo, puis le verre ; ses stries s'effacent dans l'éblouissement
        X_ = [float(a) for a in q[1:-1].replace('L', ' ').split()]; hx, hy_ = (min(X_[::2])+max(X_[::2]))/2, (min(X_[1::2])+max(X_[1::2]))/2; rr = (max(X_[1::2])-min(X_[1::2]))/2
        s += ''.join(el(f'{hx:.1f}', f'{hy_:.1f}', f'{rr*f_:.1f}', f'{rr*f_:.1f}', L(RO), op=o_) for f_, o_ in ((1.55, .28),))
    for q in D_: s += p(q, teinte(NU, PA, 1 if t < 14 else k))
    # la canne : elle balaie le sol devant nous, puis sort par la droite
    bal = S(t*4.9); tap = 24*abs(C(t*4.9)); o = 900*rampe(14.35, 15.1, t); x, y = 560+130*bal+o, 1130-tap+b; X1, Y1 = 1200+30*bal+o, 210+b
    if k > .3 and o < 890:
        a = lambda q: (mix(x, X1, q), mix(y, Y1, q)); se = lambda q0, q1, c, w: tr('M%.1f %.1fL%.1f %.1f' % (*a(q0), *a(q1)), teinte(NU, c, k), w)
        s += p(poly([(x-6, 1140+b), (x+14, 1144+b), (x-120, 1480), (x-190, 1480)]), NU, op=.75)+se(0, 1, NU, 50)+se(.004, 1, PA, 34)+se(.004, .17, RO, 34)+se(.0, .03, NU, 36)+dep(9, 7, se(.03, 1, EC, 8))
    return g(f'translate({tr7[1]:.2f} {tr7[2]:.2f}) scale({tr7[0]:.4f})', s) if t < 14.85 else s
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
    # la scène s'allume tout au fond des verres, là où il saluait ; un seul travelling avant traverse le verre et arrive au théâtre
    v = _f(18.75, 20.62, t); v = v*v*(3-2*v); b = 3*S(t*2.1); z0 = 1+.03*_f(15.4, 18.7, t); z = zoom(z0, 5.4, v); X = mix(540+(VER[1][0]-540)*z0, 540, v); Y = mix(640+(VER[1][1]-640+b)*z0, 520, v)
    out = fond(NU)+g(f'translate({X:.2f} {Y:.2f}) scale({z:.4f}) translate({-VER[1][0]} {-VER[1][1]})', s); lum = rampe(18.78, 19.2, t)
    if lum > 0:
        K = zoom(.5, 1, v); sc = scene_salle(t, lum)
        for x in ((X, X+(VER[0][0]-VER[1][0])*z) if X+(VER[0][0]-VER[1][0]+RV)*z > 0 else (X,)): out += clip(rond(x, Y, RV*z), mets(x-540*K, Y-520*K, K, sc))
    return out


# ------------------------------------------------------------ 10, 11 : la salle. Elle applaudit, puis elle rit. 12, 13 : le projecteur devient le miroir
MIR = (540, 600, 318)
def eclat(t): return -40+62*(t-23.9)                                    # l'éclat du verre glisse lentement : le miroir ne bouge pas, la lumière si
def scene_salle(t, k=1):
    rire = rampe(21.7, 22.0, t); bas = douce(23.55, 24.3, t); m = rampe(23.9, 24.5, t); n = rampe(22.0, 24.1, t)
    x, y, r = 540, mix(520, MIR[1], bas), mix(330, MIR[2], bas); E = lambda c: teinte(NU, teinte(c, NU, n), k); s = fond(NU)
    if n < 1:                                                         # le rideau de scène, en plis, et sa frange ; les planches
        for i in range(-9, 22):                                       # plus large que le cadre : on la voit d'abord de loin, dans le verre
            X = i*92+4*S(t*1.1+i); s += rect(X, -720, 93, 1600, E(RF))+rect(X, -720, 30, 1600, E('#6d290b'))+rect(X+62, -720, 14, 1600, E('#a8440f'))
        s += rect(-900, 846, 2900, 12, E(RO))+''.join(rect(i*22, 858, 12, 30, E(RO)) for i in range(-40, 90))+rect(-900, 888, 2900, 900, E('#a8440f'))+''.join(p(poly([(540+i*120, 888), (540+i*120+5, 888), (540+i*230+9, 1400), (540+i*230, 1400)]), E(RF)) for i in range(-11, 12))
        s += p(poly([(-322, -617), (x+r*.72, y-r*.69), (x-r*.69, y+r*.72)]), RC, op=.42*k*(1-n))+p(poly([(-234, -508), (x+r*.45, y-r*.45), (x-r*.45, y+r*.45)]), PA, op=.25*k*(1-n))   # le faisceau de la poursuite
    s += mur12(t, m)+(el(x+26*m, y+24*m, r+34, r+34, '#050303', op=.8*m)+el(x, y, r+34*m, r+34*m, RO)+el(x, y, r+20*m, r+20*m, RF)+el(x, y, r+9*m, r+9*m, NU) if m > 0 else '')
    # le rond : la lumière de la poursuite, et lui debout dedans. Il y reste quand elle devient le miroir
    il = mets(mix(540, MIR[0], bas), mix(842, MIR[1]+930+2*S(t*2.4), bas), mix(1.30, 2.15, bas), clamence(c=NU, lum=RF, dx=-5, detail=None, ruban=RO, face=True, tete=.5*S(t*1.4)*(1-bas), souffle=2*S(t*2.2)*(1-bas)))
    s += el(x, y, r, r, chaud(PA, 1-k))+clip(rond(x, y, r), (p(poly([(x-560+eclat(t), y+335), (x+130+eclat(t), y-340), (x+260+eclat(t), y-340), (x-560+eclat(t), y+465)]), EC, op=m) if m > 0 else '')+(p(f'M{x-400} 838H{x+400}V1400H{x-400}Z', EC, op=1-bas) if bas < 1 else '')+il)
    if bas < 1:
        for j, (Y, e, nb, c) in enumerate(((985, .92, 9, teinte(RN, NU, n)), (1105, 1.3, 7, BR), (1285, 1.85, 5, NU))):
            for i in range(-2, nb+2):
                ph = i*1.9+j*2.4; X = 540+(i-(nb-1)/2)*(146+62*j)+40*(j % 2)-20; h = (6*S(t*5.2+ph))*(1-rire)+rire*(13*S(t*15+ph)*(.6+.4*S(t*2.3+ph))-10); a = rire*(5*S(t*2.6+ph)+2.2*S(t*15+ph)); f = (i*2+j) % 4
                b = p('M-104 330C-104 96 -66 62 -26 50V10H26V50C66 62 104 96 104 330Z', c)+g(f'rotate({a:.2f})', el(0, -26, 45, 54, c)+[p('M-40 -62H40L36 -148H-36ZM-66 -66Q0 -48 66 -66L60 -54Q0 -36 -60 -54Z', c), el(0, -84, 27, 24, c), dep(0, -46, p(poly(lissage([(u, -w) for u, w in CHAPO], 4)), c)), ''][f])
                s += mets(X, Y+h*e+900*bas, e, b)
    return s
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
    Z = zoom(1, 3.1, v); Y = mix(y, 640, v); r2 = r*Z
    s = g(f'translate({540:.1f} {Y:.1f}) scale({Z:.4f}) translate({-x} {-y})', s+el(x+26, y+24, r+34, r+34, '#050303', op=.8)+el(x, y, r+34, r+34, RO)+el(x, y, r+20, r+20, RF)+el(x, y, r+9, r+9, NU))
    K = zoom(.62, 1, v); im = (mets(540-540*K, Y-640*K, K, scene_pont(t, rampe(26.7, 27.15, t))) if no > .55 else fond(NU)) if no > 0 else ''
    im += rect(-10, -10, 1100, 1400, chaud(PA, no/.6), op=1-rampe(.6, 1, no)) if no < 1 else ''
    il = (dep(100*d, -36*d, buste(RO, dy=sb)) if d > 0 else '')+buste(NU, RF, dy=sb)
    e = p(poly([(x-560+eclat(t), y+335), (x+130+eclat(t), y-340), (x+260+eclat(t), y-340), (x-560+eclat(t), y+465)]), EC, op=1-rampe(0, .4, no))
    if no > 0:                                                        # sans lumière, il n'est plus qu'une ombre : elle descend et devient celle du pont
        for c in (PA, RO, RF, '#2c2523'): il = il.replace(c, teinte(c, NU, no))
    q = 760*douce(26.8, 27.7, t); im += g(f'translate(540 {Y:.1f}) scale({Z:.4f}) translate({-x} {-y})', e+(dep(0, q, il) if q < 755 else ''))
    return s+clip(rond(540, Y, r2+3*Z), im)+f'<circle cx="540" cy="{Y:.3f}" r="{r2+5*Z:.3f}" fill="none" stroke="{NU}" stroke-width="{9*Z:.3f}"/>'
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
def pont3d(t, cz, lampes, F=900, hy=520, hc=1.62, k=1, bob=0, trem=0, aube=0, ciel=1, cite=1, camx=0, bout=None, fin=1e9, m=1, dc=0, dv=0, avant=None, sol=None, lampe=None, cle=(3.1, 7.4)):
    """Rend (fond, fonction de projection). lampes : [(x, z, allumée)]. Lointain d'abord.
    m : les parapets et les réverbères sortent du sol (0 → 1). avant, sol, lampe : ce que le raccord 19 → 20 dessine lui-même ; dc, dv : le ciel et la ville un peu décalés."""
    hy = hy+bob; P0 = persp(F, hy, hc); P = lambda x, y, z: P0(x-camx, y, z-cz); L = lambda c: teinte(NU, c, k); s = fond(teinte(L('#15100f'), RO, aube))
    for y, w in ((90+dc, 60), (240+dc, 44), (360+dc, 30)): s += p(f'M-20 {y+bob}C300 {y-w+bob} 700 {y+w*.6+bob} 1100 {y-w*.5+bob}V{y+w*.4+bob}C700 {y+w*1.5+bob} 300 {y+bob} -20 {y+w+bob}Z', teinte(L('#1d1513'), RO, aube))
    if aube: s += cam(540, 700, 1.07, nuages(t, teinte(L('#15100f'), RC, aube)), oy=700)+el(540, mix(hy+340, 557, aube), 321, 321, PA)
    if not ciel: s = ''
    if cite: s += ville(hy+4+dv, teinte(L('#0d0908'), VLOIN, aube), teinte(L('#1a100d'), VPRES, aube), teinte(L('#0a0706'), VTRAIT, aube), tuple(teinte(teinte(L('#1a100d'), VPRES, aube), c, rampe(.6, .95, k)) for c in (RO, RC, PA)) if k > .6 else None)
    s += rect(-10, hy+3+dv, 1100, 1100, L('#120d0c')) if cite else ''
    r = random.Random(3)
    if k > .5:
        for i in range(16): x = r.uniform(-20, 1100); s += reflet(x, hy+8+dv*1.23, hy+90+dv*1.54, r.uniform(8, 22), t, r.choice((RF, RO, RN)), i, 15, .3)
    s += (bout(P) if bout else '')+(avant(P) if avant else ''); zn, zf = cz+.5, min(fin, cz+90); q4 = lambda pts, c, op=1: p(poly([P(*u) for u in pts]), L(c), op=op)
    s += q4([(-DEM, 0, zn), (DEM, 0, zn), (DEM, 0, zf), (-DEM, 0, zf)], '#1a1210', m)
    for i in range(int(cz/1.1), int(cz/1.1)+34):                      # joints des dalles
        z = i*1.1
        if zn+.15 < z < fin-1: s += q4([(-DEM, 0, z), (DEM, 0, z), (DEM, 0, z+.035), (-DEM, 0, z+.035)], '#0c0807', m)+(tr('M%.1f %.1fL%.1f %.1f' % (*P(-1.1+1.2*(i % 3), 0, z), *P(-1.1+1.2*(i % 3), 0, z+1.1)), L('#0c0807'), 2.5, m) if z-cz < 14 else '')
    for x, z, al in sorted(lampes, key=lambda u: -u[1]):               # nappes de lumière sur les dalles mouillées
        if sol and z == cle[0]: s += sol(P)
        elif al > 0 and z-cz > -1.5:
            for R, c in ((2.7, RF), (1.9, RO), (1.05, RC)):
                pts = [P(max(-DEM, min(DEM, x*.72+R*C(a))), 0, z+R*1.25*S(a)) for a in [PI*i/18 for i in range(36)] if z+R*1.25*S(a) > zn+.1]
                if len(pts) > 3: s += p(poly(pts), L(c), op=al*m*(1-.25*abs(trem)))
    if m > 0:
        s_ = s; s = ''
        for sg in (-1, 1):                                                # parapets : face, dessus éclairé
            s += q4([(sg*DEM, 0, zn), (sg*DEM, 1.02*m, zn), (sg*DEM, 1.02*m, zf), (sg*DEM, 0, zf)], '#241815')+q4([(sg*DEM, 1.02*m, zn), (sg*(DEM+.5), 1.02*m, zn), (sg*(DEM+.5), 1.02*m, zf), (sg*DEM, 1.02*m, zf)], '#4a3029')
            for i in range(int(cz/2.2), int(cz/2.2)+14):
                z = i*2.2
                if zn+.2 < z < fin: s += tr('M%.1f %.1fL%.1f %.1f' % (*P(sg*DEM, 0, z), *P(sg*DEM, 1.0*m, z)), L('#0c0807'), max(1, 10/(z-cz)))
            s += tr('M%.1f %.1fL%.1f %.1fM%.1f %.1fL%.1f %.1f' % (*P(sg*DEM, .5*m, zn), *P(sg*DEM, .5*m, zf), *P(sg*DEM, 1.0*m, zn), *P(sg*DEM, 1.0*m, zf)), L('#0c0807'), 4)
            for x, z, al in lampes:
                if al > 0 and x*sg > 0 and z-cz > -1: a_, b_ = max(zn, z-2.6), z+2.6; s += q4([(sg*DEM, 0, a_), (sg*DEM, 1.02*m, a_), (sg*DEM, 1.02*m, b_), (sg*DEM, 0, b_)], RF, .8*al*m)+q4([(sg*DEM, 0, max(zn, z-1.3)), (sg*DEM, 1.02*m, max(zn, z-1.1)), (sg*DEM, 1.02*m, z+1.1), (sg*DEM, 0, z+1.3)], RO, .8*al*m)
        s = s_+(g('scale(1)', s, round(rampe(0, .3, m), 3)) if m < .3 else s)
    for x, z, al in sorted(lampes, key=lambda u: -u[1]):
        if lampe and z == cle[1]: s += lampe(P); continue
        if z-cz < .9 or m <= 0: continue
        X, Y = P(x+(.25 if x > 0 else -.25), 1.02*m, z); e = F/(z-cz)*4.0/700*m
        if al > 0: A = P(max(-DEM, x*.72-2.2), 0, z)[0], P(min(DEM, x*.72+2.2), 0, z)[0]; B = P(0, 0, z)[1]; s += p(poly([(X-14*e, Y-600*e), (X+14*e, Y-600*e), (A[1], B), (A[0], B)]), L(RO), op=.30*al*m**4)+p(poly([(X-12*e, Y-600*e), (X+12*e, Y-600*e), (mix(X, A[1], .6), B), (mix(X, A[0], .6), B)]), L(RC), op=.26*al*m**4)
        s += mets(X, Y, e, reverbere(0, 1 if al > .4 else 0, 0)) if k > .02 else ''
    return s, P
def elle(t, P, F, x, z, cz):
    e = F/(z-cz)*1.68/400; X, Y = P(x, 0, z); return el(X, Y, 60*e, 9*e, NU, op=.8)+mets(X, Y, e, tr('M4 -270L10 -440', NU, 7)+femme(t, NU, RC)+mets(8, -368, 1.22, parapluie(), 7+2*S(t*1.7)+1.2*S(t*4.1)))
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
def marcheur(P, F, x, z, s, lum=RC, cz=0, pose=0):
    """Lui, de dos, qui s'éloigne. s : distance parcourue ; le pied posé reste à sa place sur les dalles, l'autre passe devant."""
    e = F/(z-cz)*1.8/474; X, Y = P(x, 0, z); o = ''; pas = 1.6; va = s > 0 and s < 99
    for i, sg in ((0, -1), (1, 1)):
        u = (s/pas+i/2) % 1; dz = mix(.36, -.36, u/.6) if u < .6 else mix(-.36, .36, rampe(.6, 1, u)); lv = 0 if u < .6 else .15*S(PI*(u-.6)/.4)
        if not va: dz = lv = 0
        dz, lv = dz*(1-pose), lv*(1-pose)
        fx, fy = P(x+sg*.10, lv, z+dz); fx, fy = (fx-X)/e, (fy-Y)/e; w = 17 if lv == 0 else 15
        o += p(poly([(sg*27-21, -200), (sg*27+21, -200), (fx+w, fy-12), (fx-w, fy-12)]), NU)+p(forme([(fx-17, fy-20), (fx+17, fy-20), (fx+20, fy-4), (fx+14, fy+1, 1), (fx-14, fy+1, 1), (fx-20, fy-4)]), NU)+(p(forme([(fx-13, fy-15), (fx+13, fy-15), (fx+14, fy-3), (fx-14, fy-3)]), RF) if lv > .05 else '')
    ph = 2*PI*s/pas if va else 0; sp = S(ph)*(1-pose); reb = 7*abs(sp)*va; roule = 1.3*sp*va
    man = forme([(-20, -372), (-52, -358), (-88, -336), (-103, -290), (-112-5*sp, -236), (-101-7*sp, -186), (-88, -176), (-90+9*sp, -128, 1), (0+9*sp, -120), (90+9*sp, -128, 1), (88, -176), (101-7*sp, -186), (112-5*sp, -236), (103, -290), (88, -336), (52, -358), (20, -372)])
    h = lisere(man, NU, lum, 9, 3)+tr(f'M0 -336V-226M0 -196L{6*sp:.0f} -130M-56 -214Q0 -204 56 -214', '#3a2a24', 5)+el(0, -396, 32, 36, NU)+lisere(forme([(-30, -352), (-32, -384), (0, -392), (32, -384), (30, -352)]), NU, lum, 9, 3)+mets(0, -414, 1, chapeau(NU, RO, lum, 9))
    return mets(X, Y, e, o+g(f'translate(0 {-reb:.1f}) rotate({roule:.2f})', h))
def arrive(t): return -5.62*(1-sort(43.25, 44.5, t))                    # au 20, il nous dépasse par la droite, fait ses derniers pas et s'arrête
def loin(t):
    """Distance parcourue au plan 21 : il part, d'un pas régulier."""
    u = max(0, t-45.75); return 2.55*(u-.35*(1-math.exp(-u/.35)))
UMB = (400, 905, 2.15)                                                 # place et taille à l'écran
def scene_seul(t, homme=1, k=1, umb=1):
    """Vue basse. Le parapluie au premier plan ; lui, de dos, immobile (20), puis il s'éloigne (21) et les réverbères s'éteignent derrière lui."""
    if t < 60: return vers_chez_lui(t, k)
    et = [1, 1, 1, 1]; j = rampe(74.0, 75.2, t) if t > 60 else 0
    la = [(x, z, e*(1-rampe(.3, .95, j))) for (x, z), e in zip(((-2.3, 3.1), (2.3, 7.4), (-2.3, 13.5), (2.3, 21)), et)]; s, P = pont3d(t, 0, la, F=900, hy=600, hc=1.05, k=k, aube=j)
    return s+devant(t, P, et, homme, k, umb)
ZIM, DF = 30, 6.75                                                     # son immeuble, au bout du pont ; la distance d'où on le regarde au 22
FIN20 = 44.25                                                          # le raccord 19 → 20 est fini
def naissance(t):
    """19 → 20 : l'eau calmée devient le sol du pont. Le même réverbère reste allumé et s'approche, sa lumière sur l'eau devient celle des dalles, le pont vu du quai s'enfonce, les parapets et les autres réverbères poussent."""
    w = douce(N.TR, FIN20, t); m = rampe(43.0, 44.0, t); sk = rampe(42.95, 43.75, t)
    return passage(t, w, m, sk, N.calme(t), (-2.3, 3.1), (2.3, 7.4), 600, 1.05), w, m
def passage(t, w, m, sk, vif, nap, lam, hy1, hc1, cle=None):
    """Entre l'eau vue du quai (w = 0) et le pont (w = 1). nap, lam : sur le pont, la lampe qui prend la flaque de lumière et celle qui reste allumée (x, distance).
    m : les parapets hors du sol ; sk : le pont vu du quai, enfoncé ; vif : l'eau, de calme (0) à vive (1)."""
    hy, hc = mix(430, hy1, w), mix(3.2, hc1, w)
    def sol(P):
        x0, z0 = mix(.15, nap[0]*.72, w), mix(9.6, nap[1], w); lim = mix(9, DEM, m); s = ''
        if vif > 0 and hy < 485:                                     # l'eau bouge
            val, pen = N.surface(t, max(0, t-N.T0), x0, z0, 900, hy, hc, vif, mix(1, .69, w), mix(1, 1.25, w)); T_ = lambda c: teinte(c, '#17100e', m)
            for M, c in ((pen < -.62, T_('#0c0808')), (pen > .50, T_('#221713')), (pen > .95, T_('#38241d')), (val > .20, teinte(RN, RF, w)), (val > .47, teinte(RF, RO, w)), (val > .78, teinte(RO, RC, w)), (val > 1.13, RC)): s += N.pair(N.bords_(M), c)
            return s
        for R0, R1, c0, c1 in ((3.92, 2.7, RN, RF), (2.72, 1.9, RF, RO), (1.27, 1.05, RO, RC)):
            q = [(x0+mix(R0, R1, w)*C(a), z0+mix(R0, R1*1.25, w)*S(a)) for a in [PI*i/36 for i in range(72)]]; s += p(poly([P(max(-lim, min(lim, x)), 0, z+cz_) for x, z in q if z > .6]), teinte(c0, c1, w))
        return s
    cz_ = cle[1] if cle else 0
    def lampe(P0):
        P = lambda x, y, z: P0(x, y, z+cz_); sg = 1 if lam[0] > 0 else -1; x, y, z = mix(1.76, lam[0]+.25*sg, w), mix(7.4, 1.02, sk), mix(19.22, lam[1], w); X, Y = P(x, y, z); e = 900/z*4.0/700; h = Y-mix(620, 600, w)*e
        A = P(max(-DEM, lam[0]*.72-2.2), 0, lam[1])[0], P(min(DEM, lam[0]*.72+2.2), 0, lam[1])[0]; b1 = P(0, 0, lam[1])[1]; Y0 = P(0, 0, 9.6)[1]; o = ''
        for a, b, c, n0, n1, k0, k1, col in ((250, 830, 14, *A, .24, .30, RO), (385, 695, 10, mix(X, A[0], .6), mix(X, A[1], .6), .24, .26, RC)):
            l = mix(c, (14 if c == 14 else 12)*e, w); o += p(poly([(X-l, h), (X+l, h)]+[(mix(mix(b, a, i/30), mix(n1, n0, i/30), w), mix(Y0+26*S(PI*i/30)+7*S(i*1.9+t*3)*S(PI*i/30), b1, w)) for i in range(31)]), col, op=round(mix(k0, k1, w), 3))
        X_, Yb = P(x, 0, z); return o+(tr(f'M{X:.1f} {Y-20*e:.1f}L{X_:.1f} {Yb:.1f}', NU, 15*e, round(min(1, 4*sk)*min(1, 5*(1-m)), 3)))+mets(X, Y, e, reverbere(0, 1, 0))
    return dict(hy=hy, hc=hc, m=m, dc=-30*(1-w), dv=26*(1-w), avant=(lambda P: N.pont_pierre(lambda x, y, z: P(x, y, z+cz_), 900, sk)) if sk < 1 else None, sol=sol, lampe=lampe, cle=(cle[0], cle[0]) if cle else (3.1, 7.4))
TV = 37.95                                                             # 17 → 18 : on quitte ses yeux
def vers_eau(t):
    """17 → 18, le même passage dans l'autre sens : la caméra le dépasse, le réverbère reste allumé, sa lumière sur les dalles glisse sur l'eau, les parapets rentrent dans le sol, le pont se dresse vu du quai. Sur le bruit, l'eau est là."""
    v = douce(TV, 39.55, t); w = 1-v; cz = marche(t); b, h = bobs(t); d = LAMPES[3][1]
    n = passage(t, w, 1-rampe(38.25, 39.3, t), 1-rampe(38.35, 39.45, t), rampe(38.75, 39.6, t), (-2.3, d-cz), (-2.3, d-cz), 520, 1.62, (d, cz)); s, P = pont3d(t, cz, LAMPES, bob=b*(1-rampe(TV, 38.4, t)), **n)
    k = zoom(1, 4.2, _f(TV, 38.75, t)**1.6); s += '' if k > 4 else dep(-150*(k-1), 0, g(f'translate(540 520) scale({k:.3f}) translate(-540 -520)', ombre_sujet(t, lambda x, y, z: persp(900, 520, 1.62)(x, y, z-cz), cz, h)))
    return s+(dep(0, 420*(1-rampe(38.5, 39.5, t)), N.bord_quai()) if t > 38.5 else '')+pluie(t, EC, 90 if v < .5 else 80, mix(.5, .55, w), w=3)
def vers_chez_lui(t, k):
    """20, 21 → 22 : il s'éloigne, les réverbères s'éteignent derrière lui. La caméra passe au-dessus du parapluie, puis file vers la seule fenêtre qui s'allume : c'est la façade du 22."""
    q = rampe(0, 1, _f(46.7, 49.85, t)**1.7); D = zoom(ZIM, DF, q); cz = ZIM-D; hc = mix(1.05, 385*DF/900, q); camx = .5*q; et = [1]+[1-rampe(a, a+.14, t) for a in (47.7, 47.95, 48.05)]
    def bout(P):
        e = DF/D; X, Y = P(.5, 0, ZIM); h, b = N.facade(t); T = lambda ky, s: g(f'translate({X:.2f} {Y:.2f}) scale({e:.4f} {ky:.4f}) translate(-540 -985)', s); nuit = 1-rampe(.10, .75, q)
        s = T(e*mix(.36, 1, q), b)+T(e, h)
        for c in ('#292220', ED, EF, '#1c1615', '#211b1a', NN, '#241e1c', '#201a19', '#27201e', '#221c1b', '#241d1c', '#120e0d', '#191413'): s = s.replace(f'"{c}"', f'"{teinte(c, "#0c0807", .72*nuit)}"')   # de loin, elle se confond avec la ville
        return s
    ne, w_, m_ = naissance(t) if t < FIN20 else (dict(hy=600, hc=hc), 1, 1); s, P = pont3d(t, cz, [(x, z, e) for (x, z), e in zip(((-2.3, 3.1), (2.3, 7.4), (-2.3, 13.5), (2.3, 21)), et)], F=900, k=k, camx=camx, bout=(lambda P: g('scale(1)', bout(P), round(m_, 3))) if m_ < 1 else bout, fin=25, **ne)
    ici = t > 45; d = loin(t) if ici else arrive(t); z = 6.3+d; xl = .85 if ici else .85-.17*d; n = max(et[1:])
    if n > .01 and z-cz > .6 and t > 43.25:
        m = marcheur(P, 900, xl, z, d if ici else 50+.42*d, cz=cz, pose=0 if ici else rampe(44.0, 44.5, t))
        for c in (RC, RO, RF, '#3a2a24'): m = m.replace(f'"{c}"', f'"{teinte(NU, c, n)}"')
        s += p(ombre(lambda a, h: P(xl+a/113*.40-.25*h/474, .005, z-.45*z*(h/474)*.6)), NU, op=round(.9*n, 3)) if cz < 6 else ''; s += m
    zu = 1.82-cz                                                      # le parapluie reste où il est : c'est nous qui passons au-dessus
    if zu > .42:
        x, y, r = UMB; f = 1.82/zu; X, Y = P(-.283, .433, 1.82)
        if t < FIN20: X, Y = x, y
        s += '' if t < 43.95 else el(round(X+20*f, 1), round((P(0, .0, 1.82)[1] if t > FIN20 else 1120)-6*f, 1), round(100*r*f, 1), round(17*r*f, 1), NU, op=.85)
        rond_ = N.dernier_rond(t, (x, y, 100*r), douce(43.0, 43.95, t)) if t < 43.95 else ''
        s += mets(X, Y, f, ombrelle(r), (7*S(t*1.6)+3*S(t*3.7))*rampe(43.95, 44.7, t)) if t >= 43.95 else ''
    if t < FIN20: s = cam(540, 700, mix(1+.014*(N.TR-N.T0), 1, w_), s+(dep(0, 420*rampe(N.TR, 43.7, t), N.bord_quai()) if t < 43.7 else ''), oy=700)+rond_
    return N.lent(t, s)+pluie(t, EC, 80, .5*k*(1-rampe(48.5, 49.8, t)), w=3)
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
    PREC[0] = 4 if t > 64.5 else 1
    try: return bar(t)
    finally: PREC[0] = 1
VOILE = ((RO, .36), (RC, .42))                                         # la lumière d'une lampe : un voile large, un voile étroit
PLEIN = teinte(teinte(NU, RO, VOILE[0][1]), RC, VOILE[1][1])
def poussiere(t, x0, x1, y0, y1, n, seed=4):
    """Les poussières qui flottent dans la lumière, comme à la planche 36 du Meilleur des mondes."""
    r = random.Random(seed); s = ''
    for i in range(n):
        a, b, k, v = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(2, 5), r.uniform(8, 26); q = ((b-y0-t*v) % (y1-y0))/(y1-y0); k *= min(1, 10*q, 10*(1-q))
        s += el(round(a+22*S(t*.7+i*2.1), 1), round(y0+q*(y1-y0), 1), round(k, 2), round(k, 2), PA, op=.75)
    return s
def bar(t):
    fin = t > 60; ang = 1.7*S(t*1.5); a = math.radians(ang); lx, ly = 540-700*S(a)*.35, 250; d = 700*S(a)*1.3; s = N.MUR+''.join(rect(x, -400, 46, 1305, '#4a3a33') for x in range(-300, 700, 92))+N.patron(t)+rect(-300, -400, 1700, 1500, NU, op=.66)+N.cadre_vide()
    f = _f(64.5, 66.6, t) if fin else 0; pres = zoom(1, 17, f**1.9)   # la caméra entre dans le noir de son visage
    s += p(f'M{lx-70:.1f} {ly+50}L{lx-440-d:.1f} 905H{lx+440-d:.1f}L{lx+70:.1f} {ly+50}Z', VOILE[0][0], op=VOILE[0][1])+p(f'M{lx-50:.1f} {ly+50}L{lx-290-d:.1f} 905H{lx+290-d:.1f}L{lx+50:.1f} {ly+50}Z', VOILE[1][0], op=VOILE[1][1])   # la recette de la planche 36 du Meilleur des mondes : deux voiles transparents, le décor se voit à travers
    s += rect(-300, 905, 1700, 900, NU)+p('M500 960H580L600 1330L700 1400H380L480 1330Z', '#070505')
    il = mets(540+4*S(t*1.1), 1262, 1.68, clamence(lum=RC, dx=4, detail=None, souffle=3*S(t*2.7)+2*S(t*4.3), tete=.5*S(t*1.6), face=True, c=NU)+dep(0, -414-3*S(t*2.7)-2*S(t*4.3), tr('M-31 12Q0 14 31 12', NU, 5)))
    ta = el(540, 960, 560, 74, NU)+el(540, 946, 560, 74, RN)+el(540-d*.5, 945, 455, 58, RF)+el(540-d*.5, 944, 320, 40, RO)+tr('M-10 966Q540 1048 1090 966', RC, 5)+N.verre(410, 950, 1, 1, t)+N.verre(655, 990, 1.22, 1, t+2)
    s += g(f'translate({lx:.1f} {ly:.1f}) rotate({ang:.2f})', N.lampe(0))
    if fin and t < 63.2:                                               # la fente s'évase en cône de lampe et le découpe en noir ; le bar sort ensuite de l'ombre
        o, q = douce(62.5, 62.9, t), rampe(62.84, 63.2, t); A = [(530, -20), (546, -20), (546, 1400), (530, 1400)]; B = [(lx-50, ly+50), (lx+50, ly+50), (lx+290-d, 905), (lx-290-d, 905)]
        co = poly([(mix(a[0], b[0], o), mix(a[1], b[1], o)) for a, b in zip(A, B)])
        return s+rect(-300, -400, 1700, 2200, NU, op=1-q)+p(co, teinte(PA, PLEIN, o), op=1-q*q)+clip(co if o < 1 else 'M-300 -400H1400V955H-300Z', il+(rect(-300, 960, 1700, 900, NU) if o < 1 else ''))+(f'<g opacity="{q:.3f}">{ta}</g>' if q > 0 else '')
    s += (clip('M-300 -400H1400V955H-300Z', il)+ta) if pres < 3 else il
    if f < .4: s += g('scale(1)', poussiere(t, 240, 840, 330, 900, 22), round((1-rampe(0, .4, f))*(rampe(63.2, 63.7, t) if fin else 1), 3))
    if pres > 1: return vers(540, 1262-1.68*385, 540, 640, 1, pres, rampe(1, 3, pres), s, ty=640)+(ruban_lampe(t) if t > TRU else '')
    if not fin:
        s = cam(540, 640, 1+.018*max(0, t-54.0), s+N.chaise(t))
        return s
    return s


PROFIL = ((14, -58), (18, -56), (28, -36), (62, -22), (98, 0), (120, 26), (128, 44))
def lampe11(a, on=1):
    """La suspension, surface de révolution. a : bascule en radians, 0 de profil, pi/2 face à nous. Le bord reste en (0, 44). on : éteinte (0) à allumée (1)."""
    if a <= 0: return N.lampe(0)
    c_, s_ = C(a), S(a); R = lambda r, h, f0=0, f1=2*PI, n=80: [(r*C(f0+(f1-f0)*i/n), 44+(h-44)*c_+r*S(f0+(f1-f0)*i/n)*s_) for i in range(n+1)]
    o = ''
    for (r0, h0), (r1, h1) in zip(PROFIL, PROFIL[1:]): o += p(coque(R(r0, h0)+R(r1, h1)), RO)+p(poly(R(r0, h0, PI*.98, PI*1.22, 6)+R(r1, h1, PI*.98, PI*1.22, 6)[::-1]), RC)
    return o+el(0, 44+3*c_, 128, math.hypot(14*c_, 128*s_), teinte(RN, RF, on))+el(0, 44+5*c_, 122, math.hypot(12*c_, 122*s_), ampoule(on))
def ampoule(on): return teinte(RN, RC, 2*on) if on < .5 else teinte(RC, PA, 2*on-1)
TRU, TLA = 66.33, 66.92                                                # 28 → 29 : le ruban du chapeau devient l'abat-jour
def pose_lampe(t):
    """La lampe du 29 : (x, y, échelle, balancement, avancée m, passage v vers le parapluie)."""
    m = rampe(66.3, 68.75, t); v = douce(68.45, 69.75, t); b = 2.6*S((t-66.5)*2.1)*(1-v)*(1-.6*m)
    return mix(540-7*b, UMB[0], v), mix(mix(60, 600, m), UMB[1], v), zoom(1.25, 2.9, m), b, m, v
def ruban_lampe(t):
    """28 → 29 : pendant qu'on entre dans le noir de son visage, le ruban orange du chapeau reste en haut du cadre ; il se resserre et se bombe, c'est l'abat-jour de la lampe. Jamais de noir."""
    def ecran(t):
        so = 3*S(t*2.7)+2*S(t*4.3); te = .5*S(t*1.6); a = math.radians(te*1.6); pr = zoom(1, 17, _f(64.5, 66.6, t)**1.9); v = rampe(1, 3, pr); y0 = 1262-1.68*385
        return lambda u, h: (540+(4*S(t*1.1)+1.68*(te*1.2+u*C(a)-h*S(a)))*pr, mix(y0, 640, v)+(1262+1.68*(-414-so+u*S(a)+h*C(a))-y0)*pr)
    P = ecran(t); Q = ecran(TRU+.12*(1-math.exp(-(t-TRU)/.12))); w = douce(TRU, TLA, t); x, y, e, b, m, _ = pose_lampe(t); c_, s_ = C(math.radians(b)), S(math.radians(b)); L = lambda u, h: (x+e*(u*c_-h*s_), y+e*(u*s_+h*c_))
    U = [i/30 for i in range(-30, 31)]; bas = lambda u: -4*u*u*1.3+.3                                   # le bord du chapeau, vu de face
    def dome(u):                                                       # l'abat-jour de profil : hauteur au rayon |u|
        r = abs(u)*128
        for (r0, h0), (r1, h1) in zip(PROFIL, PROFIL[1:]):
            if r <= r1: return h0 if r <= r0 else mix(h0, h1, (r-r0)/(r1-r0))
        return 44
    mel = lambda A, B: (mix(A[0], B[0], w), mix(A[1], B[1], w)); haut = [mel(Q(42*u, -18+5*(1-u*u)), L(128*u, dome(u))) for u in U]; sol = [mel(Q(42*u, bas(u)), L(128*u, 44)) for u in U]; lev = [mel(Q(42*u, bas(u)+4.4), L(128*u, 44)) for u in U]
    s = p(poly([(-20, -400)]+[P(60*u, bas(u)+5.2) for u in U]+[(1100, -400)]), NU) if t < 66.6 else ''   # le vrai chapeau, lui, sort par le haut
    if t > 66.72: o_ = douce(66.72, TLA, t); s += ''.join(p(poly([L(r*C(PI*k/30), 44+(h+q*S(PI*k/30))*o_) for k in range(60)]), RN) for r, h, q in ((128, 3, 14),))   # la bouche de la lampe, encore éteinte, se bombe sous l'abat-jour
    ec = .115*rampe(.35, 1, w)
    s += p(poly(lev+sol[::-1]), RC)+p(poly(haut+sol[::-1]), RO)
    if ec > 0: s += p(poly([haut[i] for i in range(0, 25)]+[(mix(haut[i][0], sol[30][0], ec*2), haut[i][1]) for i in range(24, -1, -1)]), RC)
    return s
def lueur(t, x, y, e, a, g_, fin=1, rot=0):
    """La lumière de la lampe au 29 : les deux voiles transparents du bar (VOILE), bords francs, jamais de flou ni de bloc plein. Quand la lampe se tourne vers nous (a : 0 → pi/2), ils deviennent deux ronds autour d'elle.
    g_ : la lumière s'évase depuis un trait, comme la fente du 27 (0 → 1) ; fin : elle rentre dans la lampe (1 → 0)."""
    if g_ <= 0: return ''
    c_, s_ = C(a), S(a); s = ''; cr, sr = C(math.radians(rot)), S(math.radians(rot)); M = lambda u, h: (x+u*cr-h*sr, y+u*sr+h*cr)
    cercle = lambda r, h, q: [M(r*C(2*PI*k/96), h+r*q*S(2*PI*k/96)) for k in range(96)]
    w = s_**1.6
    for (c, op), o, b, bout, halo in ((VOILE[0], .605, 70, 1.0, 250), (VOILE[1], .393, 50, .74, 112)):
        L = mix(2300, 760*bout, w); r = mix(b*e+L*o, 128*e+halo, w)*g_; r = mix(128*e-8, r, fin) if fin < 1 else r; b = mix(b, 124, s_)*e*g_
        s += p(coque(cercle(b, 44*e*c_, s_)+cercle(r, (44*e+L)*c_, max(s_, .13))), c, op=op)
    return s
def scene_lampe(t):
    """29 : dans le noir, la lampe descend et se tourne vers nous d'un seul geste, sans arrêt. Son disque prend des baleines : c'est le parapluie."""
    x, y, e, b, m, v = pose_lampe(t); a = PI/2*rampe(TLA-.05, 68.75, t); f = S(a)
    if v >= 1: return scene_seul(t, 0)
    s = fond(NU)
    if v > .2:
        s = scene_seul(t, 0, rampe(.25, 1, v), 0)+rect(-10, -10, 1100, 1400, NU, op=1-rampe(.2, .45, v))
        h = rampe(.3, 1, v); s += el(UMB[0]+20, UMB[1]+100*UMB[2]-6, 100*UMB[2]*h, 17*UMB[2]*h, NU, op=.85)   # l'ombre s'élargit pendant que le parapluie se pose
    on = rampe(66.95, 67.08, t); g_ = douce(67.04, 67.40, t)    # dans l'ordre : la lampe, l'ampoule qui s'allume, puis la lumière qui en sort ; à la fin elle rentre dans la lampe
    if t >= TLA and f < .7: s += g(f'translate({x:.1f} {y:.1f}) rotate({b:.2f}) scale({e:.3f}) translate(0 {-44*f:.1f})', tr(f'M0 -760V{50-102*C(a):.1f}', NN, 8*(1-rampe(.15, .7, f))))   # le fil, derrière la lumière
    s += lueur(t, x+44*e*f*S(math.radians(b)), y, e*mix(.35, 1, 1-rampe(0, .6, v)), a, g_, 1-rampe(0, .42, v), b*C(a)) if v < .45 else ''
    po = g_**4*(1-rampe(.45, .92, f)); s += g('scale(1)', poussiere(t, 180, 900, y+70*e, 1330, 26, 9), round(po, 3)) if po > 0 else ''
    if t < TLA: return s+ruban_lampe(t)
    k = 1-rampe(0, .6, v); q = e*mix(.35, 1, k)
    if k > .02: s += g(f'translate({x:.1f} {y:.1f}) rotate({b:.2f}) scale({q:.3f}) translate(0 {-44*f:.1f})', lampe11(max(a, .001), on))
    if v > 0:                                                         # le disque de l'ampoule, encore un peu de biais, devient la toile
        r_ = 122; ky = math.hypot(12*C(a), r_*f)/r_; s += dep(0, e*(44*(1-f)+5*C(a)), mets(x, y, 1, ombrelle(mix(r_/100*e, UMB[2], v), rampe(.05, .75, v)), 7*S(t*1.6)*v+3*S(t*3.7)*v, ky=ky))
    return s
