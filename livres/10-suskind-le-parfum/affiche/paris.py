"""Livre 10 · le marché de Paris (5, 6), le cloître et la ruelle (7 à 10), la cour (11 à 13)."""
from monde import *
C5 = Cam(0, 1.6, 560)
from place import SKP, CB1, aube
NP = ((300, -1796, 300, 20, 5), (800, -1436, 280, 18, -5), (180, -180, 240, 18, 4), (900, -220, 240, 16, -4), (860, 0, 200, 12, 3))
# ------------------------------------------------------------ 5, 6 : la rue, Notre-Dame au bout, l'étal, et le panier dessous
@lru_cache(1)
def _rue5():
    L = [(*ref(C5, 540, 648, 1.52), notre_dame(0, 0, 1, '#8a3230', BOR, ENC)+el(0, -188, 6, 6, IVO)), (0, 30, .062, 0, dep(-540, -520, lointain(520, '#d6978a', PEAU, 7, 1.))+R(-900, 0, 1800, 60, '#c98072'))]
    for x, y, w, h, i, q, al, ca in ((372, 676, 120, 250, 7, ('#984038', BOR, ENC), (), IVO), (226, 720, 190, 400, 1, ('#8a3230', BOR, ENC), (), IVO), (92, 800, 190, 560, 2, ('#5c141a', ENC, NUI), ((0, 3),), PEAU), (-40, 1010, 240, 860, 5, (ENC, NUI, NN), ((2, 4),), '#cc6b56')):
        for sg in (-1, 1): s = maison(0, 0, w, h, *q, i, al, ca=ca); L.append((*ref(C5, 540+sg*(540-x), y, 1), s if sg < 0 else g('scale(-1 1)', s)))
    return L
ZT, WT = 2.9, 1.22                                                                # le bord de l'étal ; sa demi-largeur
ZB, MB = 3.52, .00125                                                              # le panier, sous la table
def etal(L, t):
    c = L.c; q = lambda P, col, **k: quad(c, P, col, **k)
    # le plateau : sa tranche, son dessous fait de planches ; quatre pieds
    L.libre(ZT-.005, ''.join(q([(-WT+i*.305+.012, .78, ZT), (-WT+(i+1)*.305-.012, .78, ZT), (-WT+(i+1)*.305-.012, .78, ZT+.8), (-WT+i*.305+.012, .78, ZT+.8)], ('#2a0b10', '#33101a', '#3a1218')[i % 3]) for i in range(8))+''.join(q([(-WT+i*.305-.012, .781, ZT), (-WT+i*.305+.012, .781, ZT), (-WT+i*.305+.012, .781, ZT+.8), (-WT+i*.305-.012, .781, ZT+.8)], IVO) for i in range(1, 8)))
    for x in (-WT+.06, WT-.06):
        for z in (ZT+.74, ZT+.04): L.libre(z, q([(x-.035, 0, z), (x+.035, 0, z), (x+.035, .80, z), (x-.035, .80, z)], NN)+q([(x-.035, 0, z-.01), (x-.022, 0, z-.01), (x-.022, .80, z-.01), (x-.035, .80, z-.01)], '#8a3230'))
    L.libre(ZT-.01, q([(-WT, .78, ZT), (WT, .78, ZT), (WT, .86, ZT), (-WT, .86, ZT)], '#1c070b')+q([(-WT, .85, ZT), (WT, .85, ZT), (WT, .865, ZT), (-WT, .865, ZT)], PEAU))
    if c.h > .87: L.libre(ZT+.78, q([(-WT, .862, ZT), (WT, .862, ZT), (WT, .862, ZT+.8), (-WT, .862, ZT+.8)], '#7a2f28'))
    for i, x in enumerate((-.98, -.60, -.20, .20, .60, .98)): L.pose(x, ZT+.12+.10*(i % 2), .00225, A1.poisson(0, -34, 200, 0, (CREME, IVO, PEAU)[i % 3], RV, 1 if x < 0 else -1), Y=.862)
    # deux poteaux, la bâche : le soleil passe à travers les bandes claires
    for x in (-WT-.05, WT+.05): L.libre(ZT-.02, q([(x-.02, 0, ZT-.02), (x+.02, 0, ZT-.02), (x+.02, 2.0, ZT-.02), (x-.02, 2.0, ZT-.02)], NN)+q([(x-.02, 0, ZT-.03), (x-.010, 0, ZT-.03), (x-.010, 2.0, ZT-.03), (x-.02, 2.0, ZT-.03)], '#a8584b'))
    s = ''; w = 2*(WT+.10)/9
    for i in range(9):
        a = -WT-.10+i*w; co = CA if i % 2 else IVO; s += q([(a*.93, 2.02, ZT+.55), ((a+w)*.93, 2.02, ZT+.55), (a+w, 1.70, ZT-.06), (a, 1.70, ZT-.06)], co); (x0, y0), (x1, _), (_, y1) = c(a, 1.70, ZT-.06), c(a+w, 1.70, ZT-.06), c(a, 1.62, ZT-.06); v = 3*S(1.7*t+i*.5); s += p(f'M{x0:.1f} {y0-1:.1f}H{x1+.4:.1f}V{y1+v:.1f}Q{(x0+x1)/2:.1f} {y1+(y1-y0)*.75+v:.1f} {x0:.1f} {y1+v:.1f}Z', CF if i % 2 else PEAU)
    L.libre(ZT-.05, s)
    for i, x in enumerate((-.98, -.72, 0, .72, .98)): L.pose(x, ZT+.05, .0016, g(f'rotate({2.4*S(1.3*t+i):.2f} 0 -180)', A1.poisson(0, -60, 150, -90, (CREME, PEAU)[i % 2], RV)+R(-1.5, -186, 3, 60, PEAU)), Y=1.32)
def poissonniere(L, X, Z, sg, c1, t):
    """D'un seul tenant : la jupe et les bas sous la table, le buste et la coiffe au-dessus."""
    s = p(forme([(-46, -300, 1), (-70, -190), (-104, -84, 1), (104, -84, 1), (70, -190), (46, -300, 1)]), c1)+''.join(tr(f'M{a} -290Q{a*1.5} -190 {a*2.2} -90', teinte(c1, NN, .45), 4) for a in (-24, 0, 24))+''.join(R(q-11, -86, 22, 72, CREME)+p(f'M{q-13} 0V-18H{q+14}L{q+15+sg*11} 0Z', NN) for q in (-32, 32))
    L.pose(X, Z, 1.62/560, s+g(f'translate(0 -440) rotate({1.2*S(1.3*t+X):.2f})', A1.marchande(0, 0, sg, c1, CREME)))
SANS = [0]                                                                       # 1 : le raccord dessine lui-même le panier
PANIERS = lambda L=1., t=0.: '' if SANS[0] else berceau(0, 0, 1, L, t, douce(18.05, 18.5, t))
def raies5(X, Z):
    if abs(X) < WT+.05: return .06 if math.floor((X+WT+.10)/(2*(WT+.10)/9)) % 2 == 0 else .44
    return .62+.10*min(3, abs(X)-WT)
def paris(t):
    k = 1500*(1-douce(7.95, 9.0, t)); c = camera(t, [(7.9, -.9, 1.72, 600), (10.6, -.1, 1.55, 566), (12.75, 2.33, .43, 744), (15, 2.40, .42, 746)]); c.hy += k
    L = Lieu(c)
    for X, Z, m, Y, s in _rue5(): L.pose(X, Z, m, s, Y=Y)
    L.libre(17.9, paves(c, lambda X, Z: mix(.50, raies5(X, Z), .9) if Z < ZT+.2 else .20+.10*min(3, abs(X)) if Z < 6 else .42+.05*min(4, abs(X)), zmax=17.8, w=.24, pas=.17))
    for X, Z, sg, c1 in ((-.62, ZT+1.02, 1, '#8a3230'), (.62, ZT+1.02, -1, '#7a2326')): poissonniere(L, X, Z, sg, c1, t)
    for X, Z0, v, sg in ((-2.0, 4.6, .55, 0), (2.1, 5.4, .5, 1), (1.5, 9.5, .45, 0), (-1.6, 11., .4, 1), (-.7, 13., .3, 0)): L.pose(X, Z0+v*(t-8), 1.66/138, lambda sg=sg: MA.s_eloigne(t, 0, 0, taille=138, debut=6, cadence=1.5, costume=A1.nourrice if sg == 0 else lambda q: homme(q, NN)+A1.tricorne(0, -131, .62, NN, RD), c=NN))
    etal(L, t); L.libre(ZB+.05, quad(c, [(-.28, 0, ZB), (.28, 0, ZB), (.46, 0, ZB-1.2), (-.46, 0, ZB-1.2)], '#26090e', .72)); L.pose(0, ZB, MB, PANIERS(1., t))
    s = ciel(c, 214, 210, mc(CB1, SKP, aube(t)), teinte('#66191d', PEAU, aube(t)), .5, NP, CREME, t)+oiseaux(t, [(150, c.hy-330, .5), (240, c.hy-290, .4), (820, c.hy-360, .45), (500, c.hy-640, .8), (640, c.hy-700, .6), (330, c.hy-580, .7)], 8.4, 30, BOR)+L.dessin()
    if t > 11.9:                                                                # les odeurs du marché, dans la pièce sous la table : elles passent au-dessus de lui
        for i, (co, y, sg) in enumerate((((IVO, PEAU, CREME), .50, -1), ((RV, RD, PEAU), .42, 1), ((PEAU, CREME, RV), .34, -1))):
            P = [(sg*x, yy, z) for x, yy, z in ((-1.6, y, 3.75), (-1.0, y+.06, 3.7), (-.55, y-.04, 3.6), (-.28, y+.02, 3.5), (0, .47+.04*i, 3.45), (.28, y+.02, 3.5), (.55, y-.04, 3.6), (1.0, y+.06, 3.7), (1.6, y, 3.75))]; a = rampe(12.1+.4*i, 13.7+.35*i, t); s += fum(pousse(spline_m(P, c, 150), 0, a), 34, t, co, gr=i+3, tours=1.5, op=.95) if a > .02 else ''
    return s+pous(60, (160, 500, 920, 1300), t, IVO)
from place import spline_m, _sp


# ------------------------------------------------------------ 7 à 13 : un seul chemin. Le panier, le porche du cloître, la ruelle, le passage, la cour
C7 = Cam(0, 1.6, 560); ZPA, ZW1 = ref(C7, 540, 1146, 1.0)[1], 900*1.6/260        # le panier (planche 7), le mur du cloître
MW = ZW1/900                                                                      # le mur : mètres par unité de planche
ZM2 = ZW1+7.4; ZM3 = ZM2+1.3                                                       # le mur du passage ; son autre face, côté cour
ZA = ZM3+4.4                                                                      # l'auvent, dans la cour
def trou(c, Z, demi, haut, n=20):
    """L'ouverture en arc d'un mur, vue par la caméra."""
    A_ = [(-demi, 0)]+[(-demi*C(PI*i/n), haut-demi+demi*S(PI*i/n)) for i in range(n+1)]+[(demi, 0)]; return [c(a, b, Z) for a, b in A_], A_
def mur(c, Z, demi, haut, dedans, tint, larg=9, op=None):
    """Un mur percé d'un arc : pierres et claveaux sont dans le plan du mur. dedans : ce qu'on voit au travers."""
    d = c.d(Z)
    if d < .30: return dedans
    tr_, A_ = trou(c, Z, demi, haut); k = FOC/d; X0, Y0 = c(0, 0, Z); T_ = lambda s: g(f'translate({X0:.2f} {Y0:.2f}) scale({k/100:.6f})', s); s = ''
    s += clip(poly(tr_), dedans); w = ''
    vx, vy = 620/k+1, (Y0+20)/k+.5
    for j in range(int(min(vy, 9)/.42)+1):
        for i in range(int(-min(vx, larg)/.86)-1, int(min(vx, larg)/.86)+2): x, y = i*86+(43 if j % 2 else 0), -j*42; w += p(cale([(x+1.2, y-1.2), (x+85, y-1.2), (x+85, y-41), (x+1.2, y-41)], 1.0, i*31+j*7+9, 30), tint[(i*3+j*5) % 3])
    def bande(a, b, col): A = lambda r: [(-r, 0)]+[(-r*C(PI*i/20), -(haut-demi)-r*S(PI*i/20)) for i in range(21)]+[(r, 0)]; return p('M'+'L'.join(f'{100*x:.1f} {100*y:.1f}' for x, y in A(demi+b)+A(demi+a)[::-1])+'Z', col)
    w += bande(0, .56, NN)+bande(.02, .50, '#4a1418')+bande(.02, .30, '#6b2024')+bande(.02, .09, '#a04a3e')+''.join(g(f'translate({100*(demi+.02)*C(a):.1f} {100*(-(haut-demi)-(demi+.02)*S(a)):.1f}) rotate({90-math.degrees(a):.1f})', p('M-1.2 0H1.2V-29H-1.2Z', NN)) for a in [PI*(i+.5)/13 for i in range(13)])
    d0 = poly([(-20, -20), (1100, -20), (1100, Y0), (-20, Y0)])+poly(tr_); i_ = f'mu{int(Z*100)}'; return s+f'<clipPath id="{i_}"><path d="{d0}" clip-rule="evenodd"/></clipPath><g clip-path="url(#{i_})">{R(-20, -20, 1120, max(0, Y0+20), NN)}{T_(w)}</g>'
DA, HA = 240*MW, 630*MW                                                             # l'arc du cloître
EP = .20                                                                         # l'épaisseur d'un battant
def embrasure(c):
    """Le mur a une épaisseur : on la voit dès que la porte s'ouvre."""
    if c.d(ZW1) < .5: return ''
    A_ = trou(c, ZW1, DA, HA)[1]; return ''.join(quad(c, [(*A_[i], ZW1), (*A_[i+1], ZW1), (*A_[i+1], ZW1+.55), (*A_[i], ZW1+.55)], teinte('#33101a', '#8a3a32', .10+.80*abs(i-10.5)/10.5), pres=.30) for i in range(len(A_)-1))
FE = [(q-540)*MW for q in FT]                                                       # les fentes de la porte
def porte(c, th, lu):
    """Deux battants dans le monde, sur leurs gonds. th > 0 : ils s'ouvrent vers nous ; < 0 : vers la ruelle. lu : la lumière dans les fentes."""
    s = ''
    if c.d(ZW1) < .5: return ''
    h = lambda u: HA-DA+DA*math.sqrt(max(0, 1-(1-u)**2))
    for sg in (-1, 1):
        cx, cz = c.x-sg*DA, c.z-ZW1; dev = cx*sg*S(th)-cz*C(th) > 0; E0, E1 = (0, EP) if dev else (EP, 0)      # la face tournée vers nous, l'autre
        def f(u, y, e=None): e = E0 if e is None else e; return c(sg*(DA-DA*u*C(th)-e*S(th)), y, ZW1-DA*u*S(th)+e*C(th))
        def pan(a, b, col, y0=0., y1=None, op=1, e=None): U = [mix(a, b, i/8) for i in range(9)]; return p(poly([f(u, (y1 if y1 is not None else h(u)), e) for u in U]+[f(u, y0, e) for u in U[::-1]]), col, op=op)
        if min(c.d(ZW1-DA*S(th)), c.d(ZW1)) < .3: continue
        if abs(th) > .01:                                                        # l'épaisseur : la face arrière, le dessus cintré, le chant
            U = [i/14 for i in range(15)]; tr2 = lambda a, b, col, v0=0., v1=1.: p(poly([f(1, a, mix(E0, E1, v0)), f(1, a, mix(E0, E1, v1)), f(1, b, mix(E0, E1, v1)), f(1, b, mix(E0, E1, v0))]), col)
            s += pan(0, 1, '#1c070b', e=E1)+''.join(p(poly([f(a, h(a), E0), f(b, h(b), E0), f(b, h(b), E1), f(a, h(a), E1)]), '#5c211f') for a, b in zip(U, U[1:]))
            s += p(poly([f(0, 0, E0), f(0, 0, E1), f(0, h(0), E1), f(0, h(0), E0)]), '#3a0f14')
            s += tr2(0, HA, '#8a3f35')+tr2(0, HA, '#b9705f', 0, .16)+tr2(0, HA, '#4a1a1c', .86, 1)+''.join(tr2(y-.08, y+.08, '#33101a') for y in (.80, 2.40))
        s += pan(0, 1, '#1c070b')+''.join(pan(i*.25+.008, i*.25+.242, ('#3a0f14', '#33101a', '#40141a', '#33101a')[i]) for i in range(4))
        for x in FE[:3]:
            u = (DA+x)/DA
            if lu > .01: s += pan(u-.030, u+.030, '#a8584b', op=.7*lu)+pan(u-.010, u+.010, teinte('#33101a', IVO, lu))
        for y in (.80, 2.40): s += pan(0, .985, '#4a1016', y-.08, y+.08)+pan(0, .985, '#8a3f35', y+.05, y+.08)
    if lu > .01 and abs(th) < .2: x, y = c(0, 1.72, ZW1); k = FOC/c.d(ZW1); s += g(f'translate({x:.1f} {y:.1f}) scale({k*MW:.4f})', groupe(el(0, 0, 34, 46, '#1c070b')+el(0, -10, 11, 11, IVO)+pg((-5, -8), (5, -8), (11, 26), (-11, 26), c=IVO)+R(-240, 284, 480, 7, IVO), lu))
    return s
@lru_cache(1)
def _dehors():
    c = C7; L = []
    for x, y, w, h, i, q in ((336, 772, 130, 280, 3, (RD, '#8a3230', BOR)), (430, 742, 80, 170, 4, ('#cf8d7b', RD, '#8a3230')), (300, 800, 150, 420, 5, ('#a8584b', BOR, ENC))):
        for sg in (-1, 1): s = maison(0, 0, w, h, *q, i); L.append((*ref(c, 540+sg*(540-x), y, 1), s if sg < 0 else g('scale(-1 1)', s)))
    L.append((0, 26, .034, 0, dep(-540, -660, lointain(660, '#cf8d7b', PEAU, 3, 1.))+R(-900, 0, 1800, 80, PEAU))); return L
def cam7(t): return camera(t, [(14, -.18, 1.6, 560), (19.1, .10, 1.6, 560)]) if t < 19.1 else None
def cloitre(t):
    """7, 8 : de jour. La porte se ferme, il ne reste que les fentes."""
    c = cam7(t); fe = douce(16.3, 18.0, t); th = math.radians(100*(1-fe)); L = Lieu(c); lu = rampe(17.75, 18.15, t)
    for X, Z, m, Y, s in _dehors(): L.pose(X, Z, m, s, Y=Y)
    u = _f(14.7, 18.0, t); Zn = mix(ZW1+.25, ZW1+3.1, u); jour = lum_axe(.62, .02, ZW1, .6); L.libre(24, paves(c, lambda X, Z: jour(X, Z)*.66+.18, zmax=23, zmin=ZW1))
    L.libre(Zn+.03, quad(c, [(-.15, 0, Zn), (.15, 0, Zn), (.34, 0, Zn-2.6), (-.34, 0, Zn-2.6)], '#5a2a27', .70)); L.pose(0, Zn, 1.60/138, lambda: MA.s_eloigne(t, 0, 0, taille=138, debut=14.3, cadence=1.25, costume=A1.nourrice, c=NN))
    b = ciel(c, 90, 118, (PEAU, '#efc6b6', '#f3d5c7', CREME, '#f5e2d6'), RS, .55, ((420, -230, 150, 12, 3), (690, -270, 130, 10, -3)), CREME, t)+L.dessin()
    if t > 15.0: b += fum(pousse(spline_m([(.05, 1.25, Zn), (.32, 1.55, Zn), (.18, 2.0, Zn-.1), (.5, 2.4, Zn-.1), (.35, 2.9, Zn-.2), (.1, 3.4, Zn-.2)], c), 0, rampe(15.0, 16.6, t)), np.linspace(8, 34, 60), t, (BRI, '#8a2b26', '#c4553f'), gr=4)
    # au sol : la porte ouverte jette un large rectangle ; fermée, six traits
    ou = lambda X, Z: min(1, max(0, (abs(X)/(max(.02, C(th*0)*DA*(1-fe))*(1+.28*(ZW1-Z))+.02)-.55)/.75)) if fe < .985 else 1
    tr_ = lambda X, Z: min(.95, .04+min(abs(X-q*(1+.33*(ZW1-Z))) for q in FE)/.17+.05*(ZW1-Z))
    val = lambda X, Z: min(.90, ou(X, Z)*.76+.15) if fe < .985 else .90
    s = mur(c, ZW1, DA, HA, b, ('#240a0f', '#1f090d', '#2a0c11'))+paves(c, val, zmax=ZW1, fond_=0)
    s += embrasure(c)+raies(c, lu)+porte(c, th, lu); L2 = Lieu(c); L2.libre(ZPA+.05, quad(c, [(-.52, 0, ZPA-.02), (.52, 0, ZPA-.02), (.80, 0, ZPA-1.0), (-.80, 0, ZPA-1.0)], '#1c070b', .78)); L2.pose(0, ZPA, ZPA/900, PANIERS(mix(1, .92, fe), t)); s += L2.dessin()
    return s+odeurs7(t, c)+pous(70, (250, 300, 830, 1200), t, IVO)
CO8_ = CO8
def raies(c, lu):
    """Le jour passe par les fentes et se couche au sol, en six rubans qui s'élargissent."""
    s = ''
    if lu < .01: return s
    for q in FE:
        for w, o, col in ((.055, .20, '#e2866c'), (.030, .62, '#f0c4b2')): s += quad(c, [(q-w*.4, 0, ZW1-.02), (q+w*.4, 0, ZW1-.02), (q*2.0+w*2.0, 0, ZW1-3.6), (q*2.0-w*2.0, 0, ZW1-3.6)], col, o*lu)
    return s
def odeurs7(t, c):
    s = ''; b = ZPA/900
    for i, q in enumerate(FE):
        y0 = (2.5, 1.45, 3.0, 3.1, 1.7, 2.2)[i]; sg = 1 if q > 0 else -1; t0 = 17.95+.13*((i*4) % 6)
        if not t0 < t < t0+2.0: continue
        P = [(q, y0, ZW1-.05), (q+sg*.12, y0-.45, ZW1-.4), (q*1.6, .95, ZW1-1.4), (sg*(.62-.05*(i % 3)), .55, ZPA+.5), (sg*.28, .46, ZPA+.05), (-.26, .40, ZPA-.02), (-.36, .34, ZPA-.05)]
        s += fum(pousse(spline_m(P, c, 140), rampe(t0+1.0, t0+1.95, t)*.985, rampe(t0, t0+1.0, t)), np.linspace(18, 32, 100), t, CO8_[i], gr=i+3, bouts=(.05, .1), op=.95)
    return s


# ------------------------------------------------------------ la nuit : la porte s'ouvre sur la ruelle ; on marche jusqu'à elle
LR = 1.62
C11 = lambda: Cam(0, 1.6, 560)
Z11 = ZA-3.2                                                                      # d'où la planche 11 est vue
XA = (590-540)*3.2/900
def cam8(t):
    T0, T1, T2 = 19.1, 26.9, 29.5; d = MA.distance(t, T0, T1, Z11-.10, .9, .9)
    if t <= T1: a = rampe(19.6, 20.6, t)*(1-rampe(25.6, 26.7, t)); w = 2*PI*.95*(t-19.6); return Cam(.10+d, 1.6+.018*abs(S(w))*a, 560, .020*S(w)*a)
    k = MA.distance(t, T1, T2, 1, .9, .9); return Cam(mix(Z11, ZA-1.184, k), 1.6, mix(560, 400, k), mix(0, XA, k))      # on finit exactement dans le cadre du 13 et du 14 : la bougie ne bouge plus
def murs_ruelle(L, k=1.):
    """Les façades de la ruelle : de vrais plans, de part et d'autre."""
    c = L.c; s = ''; H_ = 9; z0, z1 = ZW1, ZM2; q = lambda P, col, **kw: quad(c, P, col, pres=.32, **kw)
    if c.z > ZM2-.35: return ''
    for sg in (-1, 1):
        x = sg*LR; f = lambda a, b, y0, y1, dx=0.: [(x-sg*dx, y0, a), (x-sg*dx, y0, b), (x-sg*dx, y1, b), (x-sg*dx, y1, a)]
        for n, (a, b, col) in enumerate(((z0, z0+2.6, '#3a0f14'), (z0+2.6, z0+5.0, '#4a1418'), (z0+5.0, z1, '#3f1217')) if sg < 0 else ((z0, z0+1.7, '#451319'), (z0+1.7, z0+4.4, '#360e13'), (z0+4.4, z1, '#4a1418'))):
            g_ = lambda z: teinte(col, NN, .62*max(0, 1-(max(a, z)-z0)/(z1-z0)))
            m = 4
            for i in range(m): u0, u1 = mix(a, b, i/m), mix(a, b, (i+1)/m); s += q(f(u0, u1+.01, 0, H_), teinte(col, NN, .66*(1-((u0+u1)/2-z0)/(z1-z0))))
            for y in (.48, 2.75, 5.3): s += q(f(a, b, y, y+.08), teinte(col, PEAU, .14))
            s += q(f(b-.05, b, 0, H_), NN)
            for i in range(2):
                zc = a+(b-a)*(i+.5)/2
                for j, y in enumerate((.85, 3.25, 5.8)):
                    if j == 0 and (i+n) % 2: s += q(f(zc-.46, zc+.46, 0, 2.2, .01), teinte(col, PEAU, .16))+q(f(zc-.38, zc+.38, 0, 2.12, .02), '#1c070b')+q(f(zc-.01, zc+.01, 0, 2.12, .03), NN); continue
                    s += q(f(zc-.44, zc+.44, y-.08, y+1.33, .01), teinte(col, PEAU, .20))+q(f(zc-.36, zc+.36, y, y+1.25, .02), '#12050a')+q(f(zc-.02, zc+.02, y, y+1.25, .03), teinte(col, PEAU, .10))+q(f(zc-.36, zc+.36, y+.75, y+.79, .03), teinte(col, PEAU, .10))
                    if j: s += ''.join(q(f(zc+u, zc+u+.34, y-.02, y+1.27, .05), '#240a0f') for u in (-.76, .42))
        n = 9                                                                    # le soir : l'ombre mange les façades, il ne reste que ce que le porche éclaire
        for i in range(n): u0, u1 = mix(z0, z1, i/n), mix(z0, z1, (i+1)/n); s += q(f(u0, u1, 0, H_, .06), '#10050a', op=mix(.90, .52, ((i+.5)/n)**1.6))
    return s
def tunnel(c):
    A_ = trou(c, ZM2, .82, 2.25)[1]; return ''.join(quad(c, [(*A_[i], ZM2), (*A_[i+1], ZM2), (*A_[i+1], ZM3), (*A_[i], ZM3)], teinte('#1c070b', '#8a3a32', .15+.70*abs(i-10.5)/10.5), pres=.30) for i in range(len(A_)-1))
@lru_cache(1)
def _cour():
    """La planche 11, démontée : chaque chose reprend sa place dans la cour."""
    c = Cam(Z11, 1.6, 560); s = cour11(0); mo = lambda a, b=None: s[s.index(f'<!--{a}-->')+8:s.index(f'<!--{b}-->') if b else None]; Zf = ref(c, 540, 884, 1)[1]
    return [('fac', 0, Zf, (Zf-Z11)/900, dep(-540, -884, mo('A', 'B')+mo('C', 'D'))), ('puits', -1.13, ZA+.15, .74*3.2/900, dep(-296, -1010, mo('E')))], Zf
COMPTOIR = R(0, 1046, 1078, 600, '#2a0c10')+''.join(R(6+i*107, 1052, 99, 600, ('#33101a', '#2e0d13')[i % 2]) for i in range(10))+R(0, 1046, 1078, 26, '#14060a', op=.7)+R(0, 1046, 7, 600, '#8a3f35')+R(1070, 1046, 8, 600, '#7a3029')      # le devant de la table : des planches, deux bords nets
def cour(L, t):
    c = L.c; E, Zf = _cour(); q = lambda P, col, **k: quad(c, P, col, pres=.32, **k)
    for n, X, Z, m, s in E: L.pose(X, Z, m, s)
    w = 344*(Zf-Z11)/900                                                          # les deux ailes de la cour
    for sg in (-1, 1):
        x = sg*w; f = lambda a, b, y0, y1, dx=0.: [(x-sg*dx, y0, a), (x-sg*dx, y0, b), (x-sg*dx, y1, b), (x-sg*dx, y1, a)]
        s = ''.join(q(f(mix(ZM3, Zf, i/5), mix(ZM3, Zf, (i+1)/5)+.01, 0, 6.5), teinte('#1c070d', '#3a0f14', i/5)) for i in range(5))+''.join(q(f(z-.36, z+.36, y-.07, y+1.17, .01), '#4a1a1c')+q(f(z-.29, z+.29, y, y+1.1, .02), NN)+q(f(z-.02, z+.02, y, y+1.1, .03), '#33101a') for z in (ZM3+1.1, ZM3+2.7, Zf-1.0) for y in (.9, 2.7))
        L.libre(Zf-.01, s)
    a = lambda: clip('M24 60H1054V866L1100 1004V1046H1078V1640H0V1046H-22V1004L24 900Z', R(-80, 0, 1240, 1660, '#170609')+CO.cour(t)+COMPTOIR+(groupe(CO.elle(t)+CO.chevelure(t), 1-rampe(30.68, 31.0, t)) if t < 31.0 else ''))+A2.toit_auvent()
    L.pose(XA, ZA, .37*3.2/900, lambda: dep(-540, -1616, a()))
def voile_rouge(t, c):
    """Le voile rouge part de ses cheveux et court sur le pavé jusque dans la ruelle : on le suit."""
    a = rampe(21.9, 24.4, t); o = 1-rampe(30.65, 30.95, t)
    if a < .02 or o < .01: return ''
    P = [(XA-.14, 1.02, ZA-.02), (XA-.13, .72, ZA-.05), (XA-.17, .36, ZA-.12), (XA-.05, .12, ZA-.32), (XA-.24, .10, ZA-.75), (XA+.08, .10, ZA-1.3), (XA-.42, .12, ZA-2.1), (.22, .14, ZA-3.2), (-.40, .16, ZA-4.4), (.30, .18, ZA-5.8), (-.34, .2, ZA-7.2), (.34, .22, ZA-8.8), (-.3, .24, ZA-10.6)]
    q = _sp(tuple(P)); n = max(6, int(a*len(q))); q = q[:n]; q = q[q[:, 2] > c.z+.62]
    if len(q) < 6: return ''
    w = 62*FOC*.0021/np.maximum(.6, q[:, 2]-c.z); S_ = np.array([c(*v) for v in q]); w = np.minimum(w, 95); k = int((S_[:, 1] < 1500).sum())+2; S_, w = S_[:max(6, k)], w[:max(6, k)]
    return fum(regulier(S_, 150), np.interp(np.linspace(0, 1, 60), np.linspace(0, 1, len(w)), w), t, gr=7, bouts=(.6, .15), a=4, op=o)
OD9 = [([(-1.5, 3.9, 9.6), (-1.0, 3.3, 9.0), (-.62, 2.3, 8.2), (-1.0, 1.7, 7.4), (-.6, 2.3, 6.4), (-1.0, 2.9, 5.6)], .30, (PEAU, RV, CREME), 20.7, 2), ([(1.5, 1.1, 10.8), (.95, 1.6, 10.2), (.62, 2.5, 9.4), (1.05, 2.8, 8.4), (.7, 2.0, 7.4), (1.1, 1.6, 6.6)], .28, (RD, RM, PEAU), 21.0, 3), ([(-1.5, 1.2, 12.4), (-.85, 1.7, 11.8), (-.45, 2.7, 11.0), (-.95, 3.0, 10.0), (-.6, 2.2, 9.0)], .26, (CREME, PEAU, IVO), 21.4, 4)]
def nuit(t):
    """8 (fin) à 12 : une seule marche."""
    c = cam8(t); s = R(-20, -20, 1120, 1440, NN)
    # la cour
    L = Lieu(c); feu = lum_rond(XA+.15, ZA-.2, 2.0, 2.6, .12); r = random.Random(8); y0 = c.hy-490; fx = 540+260
    L.libre(ZA+3, paves(c, lambda X, Z: .30+.62*feu(X, Z), zmax=_cour()[1]+.02, zmin=ZM3-.02)); cour(L, t)
    b = R(-20, -20, 1120, 1440, '#2a0b10')+cercles(fx, y0, ((360, '#3a0f14'), (250, '#4a1418'), (150, '#6b1f22')))+''.join(tr(f'M{fx+30*C(a):.0f} {y0+30*S(a):.0f}L{fx+l*C(a):.0f} {y0+l*S(a)+l*.12:.0f}', (RV, '#e4604a', PEAU)[i % 3], 3)+el(round(fx+(l+14)*C(a)), round(y0+(l+14)*S(a)+l*.12), 4, 4, CREME) for i, (a, l) in enumerate([(2*PI*i/17, 50+60*abs(S(1.3*t+i*.2))+20*_al(4, i)) for i in range(17)]))+''.join(el(r.uniform(180, 900), y0+r.uniform(-60, 100), 1.8, 1.8, PEAU) for _ in range(26))+L.dessin()
    if c.z < ZM3-.32:                                                             # le passage
        if c.z < ZM2-.32:
            t2, _ = trou(c, ZM3, .82, 2.25); de = tunnel(c)+paves(c, lambda X, Z: .42+.34*abs(X), zmax=ZM3, zmin=ZM2, x0=-.82, x1=.82)+clip(poly(t2), b)
            ru = mur(c, ZM2, .82, 2.25, de, ('#1f090d', '#240a0f', '#1a070b'), larg=2.2); so = paves(c, lambda X, Z: min(.95, .30+.50*(abs(X)/.8)**1.2+.060*max(0, ZM2-Z)), zmax=ZM2, zmin=ZW1, x0=-LR, x1=LR)
            ru += so+murs_ruelle(L)+arcs(c)
            if c.z < ZW1-.32:
                rec = douce(19.35, 20.35, t); lu = 1-rampe(19.2, 19.6, t); tr_ = lambda X, Z: .90; nu = lambda X, Z: min(.95, .34+.5*abs(X)/(1+.3*(ZW1-Z)))
                s = mur(c, ZW1, DA, HA, ru, ('#240a0f', '#1f090d', '#2a0c11'))+paves(c, lum_mix(tr_, nu, rampe(19.15, 19.9, t)), zmax=ZW1)+embrasure(c)+raies(c, lu)+porte(c, -math.radians(97*rec), lu)
                L2 = Lieu(c); L2.libre(ZPA+.05, quad(c, [(-.52, 0, ZPA-.02), (.52, 0, ZPA-.02), (.80, 0, ZPA-1.0), (-.80, 0, ZPA-1.0)], '#1c070b', .78)); L2.pose(0, ZPA, ZPA/900, PANIERS(.92, t)); s += L2.dessin()+(odeurs7(t, c) if t < 20 else '')
            else: s = ru
        else: s = clip(poly(trou(c, ZM3, .82, 2.25)[0]), b)+''; s = R(-20, -20, 1120, 1440, NN)+tunnel(c)+paves(c, lambda X, Z: .42+.34*abs(X), zmax=ZM3, x0=-.82, x1=.82)+s
    else: s = b
    pal = rampe(22.9, 23.8, t)
    for P, w, co, t0, gr in OD9:
        a = rampe(t0, t0+1.2, t)
        if a > .05 and pal < 1:
            q = _sp(tuple(P)); q = q[:max(8, int(a*len(q)))]; q = q[q[:, 2] > c.z+.55]
            if len(q) > 8: S_ = np.array([c(*v) for v in q]); k = np.minimum(150, w*FOC*.5/np.maximum(.55, q[:, 2]-c.z)); s += fum(regulier(S_, 110), np.interp(np.linspace(0, 1, 60), np.linspace(0, 1, len(k)), k), t, co, n=7, gr=gr, a=7, bouts=(.12, .08), op=1-pal)
    return s+voile_rouge(t, c)+(pous(50, (300, 380, 780, 1100), t, '#f0a586') if t < 30.6 else '')
def arcs(c):
    """Deux arcs jetés d'un mur à l'autre."""
    s = ''
    for z in (ZW1+5.4, ZW1+2.5):
        if c.d(z) < .4: continue
        r, h = LR-.10, 3.7; A_ = [(-r*C(PI*i/20), h-r*.62+r*.62*S(PI*i/20)) for i in range(21)]
        s += ''.join(quad(c, [(*A_[i], z), (*A_[i+1], z), (*A_[i+1], z+.45), (*A_[i], z+.45)], teinte('#0d0405', '#2a0c11', abs(i-10)/10)) for i in range(20))+quad(c, [(-LR, h-r*.62, z)]+[(a, b, z) for a, b in A_]+[(LR, h-r*.62, z), (LR, h+1.2, z), (-LR, h+1.2, z)], '#1a070b')+quad(c, [(-LR, h+1.12, z), (LR, h+1.12, z), (LR, h+1.2, z), (-LR, h+1.2, z)], '#33101a')
    return s
def bougie13(t):
    """12 → 14 : la flamme s'éteint ; dans le noir, il ne reste que la braise et le rouge qui s'en va."""
    c = cam8(30.5); D = rampe(30.64, 30.98, t)*.88+.12*rampe(31.3, 31.75, t); s = nuit(min(t, 30.99)) if D < 1 else ''
    X0, Y0 = c(XA, 0, ZA); k = FOC*(.37*3.2/900)/c.d(ZA); m = douce(30.75, 31.8, t); sc, ox, oy = mix(k, 1, m), mix(X0-540*k, 0, m), mix(Y0-1616*k, 0, m)
    ve, fl, br = A2.chandelle(t); return s+R(-20, -20, 1120, 1440, NN, op=D)+g(f'translate({ox:.2f} {oy:.2f}) scale({sc:.4f})', groupe(anneaux(742, 706, 210, CA, 5, .12), br)+F1._bo(t, fl, .30+.70*fl, ve, br)+fumee13(t)) if t > 30.6 else s
