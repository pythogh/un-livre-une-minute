"""Les plans 1 à 10, images fixes. python3 planches.py <dossier> [numéros]"""
from base import *
from base import _passant, _face, _meursault_profil, _meursault_dos, CHEM, CHEMO, TETE

# ------------------------------------------------------------ 1 et 2 : la chambre d'Alger, puis la ville par la même fenêtre
LARG, HAUTF, CINTRE = 1.22, 3.2, .55                                                      # demi-largeur et hauteur de la porte-fenêtre
def arc(c, x, h, z, n=14, r=.55):
    """Le contour d'une ouverture au sommet doucement cintré."""
    return [c(-x, 0, z), c(-x, h-r, z)]+[c(-x*math.cos(math.pi*i/n), h-r+r*math.sin(math.pi*i/n)**.8, z) for i in range(1, n)]+[c(x, h-r, z), c(x, 0, z)]
def carrelage(c, zf, w, clair, z0=.9, t=.42):
    """Carreaux de ciment d'Alger : une étoile dans chaque carreau. clair : 0 à l'ombre, 1 au soleil."""
    fonds, et, co, ce = ((('#0c1a33', '#0a1529'), '#13294c', '#081120', '#1b3a66'), ((J1, '#ffe08a'), B3, J2, P))[clair]
    s = ''; z = zf; j = 0; n = int(w/t)+1
    while z-t > z0-.4:
        a, b = z-t, z
        if a < .55: break
        for i in range(-n, n):
            x = i*t; q = lambda u, v: c(x+t*u, 0, a+t*v)
            if q(0, 0)[0] > 1120 or q(1, 0)[0] < -40: continue
            s += D([q(.012, .012), q(.988, .012), q(.988, .988), q(.012, .988)], fonds[(i+j) % 2])
            s += ''.join(D([q(u, v), q(u+(.3 if u < .5 else -.3), v), q(u, v+(.3 if v < .5 else -.3))], co) for u in (.012, .988) for v in (.012, .988))
            s += D([q(.5+(.40 if k % 2 == 0 else .17)*math.cos(k*math.pi/4), .5+(.40 if k % 2 == 0 else .17)*math.sin(k*math.pi/4)) for k in range(8)], et)+D([q(.5, .41), q(.59, .5), q(.5, .59), q(.41, .5)], ce)
        z = a; j += 1
    return s
def volet(q):
    """Un battant de persienne, fermé ou ouvert : le même dessin, que l'animation fera tourner sur ses gonds. q(u, h) : u, 0 au gond, 1 au bord libre ; h, la hauteur.
    Son sommet suit le cintre de la porte-fenêtre. Il est opaque : entre les lames, on voit le jour, jamais le décor."""
    haut = lambda u: HAUTF-CINTRE+CINTRE*max(0, 1-(1-u)**2)**.4; U = [i/16 for i in range(17)]; bois = '#1f1309'; lames = ''
    s = D([q(0, 0), q(1, 0)]+[q(u, haut(u)) for u in U[::-1]], bois); n = 31; e = HAUTF/n
    for i in range(1, n):
        h = i*e
        if abs(h-1.42) < .09: continue
        a, b = .12, .88; lames += D([q(a, h-e*.42), q(b, h-e*.42), q(b, h+e*.10), q(a, h+e*.10)], '#7a4a0c')+D([q(a, h+e*.10), q(b, h+e*.10), q(b, h+e*.46), q(a, h+e*.46)], J1 if i % 4 else J0)
    s += clip(poly([q(.12, .1), q(.88, .1)]+[q(u, haut(u)-.13) for u in [.88-.76*v/24 for v in range(25)]]), lames)
    s += D([q(.0, 1.33), q(1, 1.33), q(1, 1.50), q(0, 1.50)], bois)
    return s+tr(L(q(.985, 0), q(.985, haut(1))), J2, 3)
def multi(polys): return ''.join(poly(q) for q in polys)
def table(c, x, z, soleil=1.):
    """Le guéridon et le télégramme posé dessus."""
    k = c.k(z); r = .37; T = lambda q, h: [(c(x, h, z)[0]+q*r*k*math.cos(a*math.pi/16), c(x, h, z)[1]+q*r*k*(c.h-h)/z*math.sin(a*math.pi/16)) for a in range(32)]
    b = c(x, 0, z); h = c(x, .74, z); s = ''
    for a in (-1, 1): s += tr(f'M{b[0]:.1f} {b[1]-.12*k:.1f}q{a*.10*k:.1f} {.01*k:.1f} {a*.22*k:.1f} {.13*k:.1f}', N, max(3, .035*k))
    s += D([(b[0]-.03*k, b[1]-.08*k), (b[0]+.03*k, b[1]-.08*k), (b[0]+.022*k, h[1]), (b[0]-.022*k, h[1])], N)+D([(x_, y_+.045*k) for x_, y_ in T(1, .74)], J6)+D(T(1, .74), J4)+D(T(.95, .74), B6)+''.join(D([T(.95, .74)[a], T(.95, .74)[(a+1) % 32], T(.86, .74)[(a+1) % 32], T(.86, .74)[a]], (B3, P, B4, J2)[a % 4]) for a in range(32))+D(T(.85, .74), J2)+D([((u-c(x, 0, z)[0])*.7+c(x, 0, z)[0], (v-c(x, .74, z)[1])*.7+c(x, .74, z)[1]) for u, v in T(.85, .74)], J1)
    q = lambda u, v: c(x-.03+.36*(u-.5)+.03*(v-.5), .745, z+.27*(v-.5))
    return s+D([(a+3, e+.016*k) for a, e in (q(0, 0), q(1, 0), q(1, 1), q(0, 1))], J5)+D([q(0, 0), q(1, 0), q(1, 1), q(0, 1)], '#fffaf0')+D([q(0, .74), q(1, .74), q(1, 1), q(0, 1)], B3)+tr(L(q(.12, .55), q(.6, .55))+L(q(.12, .32), q(.75, .32)), N, max(1.3, .012*k))
def mix_(a, b, k): return teinte(a, b, k)
def ombre_sol(x, y, w, x2, w2, op=.85, c=B7, y2=1400): return D([(x-w, y), (x+w, y), (x2+w2, y2), (x2-w2, y2)], c, op)

def volute(m, a, b, q=lambda x, y: (x, y)):
    """Le motif de la balustrade : deux crosses adossées, une boule entre elles. m : l'axe, a : le milieu, b : la demi-largeur."""
    o = ''
    for z in (-1, 1):
        P1 = [(m+z*b*(.46+.40*(1-i/34)**.7*math.cos(i*.27)), a-b*1.05+b*.42*(1-i/34)**.7*math.sin(i*.27)-0) for i in range(34)]; P2 = [(x, 2*a-y) for x, y in P1]
        o += L(*[q(*v) for v in P1])+L(*[q(*v) for v in P2])+L(*[q(m+z*b*(.86-.62*math.sin(math.pi*i/10)), a-b*1.05+2.1*b*i/10) for i in range(11)])
    return o
def p1():
    """Volets fermés : le soleil passe entre les lames et se couche en échelle jusqu'à nous."""
    c = Cam(540, 440, 900, 2.3); Zf, W_, Hp = 5.6, 2.05, 3.95; s = fond(N)
    # plafond, murs : presque noirs, mais habités
    s += D([c(-W_, Hp, Zf), c(W_, Hp, Zf), c(W_, Hp, .7), c(-W_, Hp, .7)], '#070b15')+D([c(-W_, 0, Zf), c(-W_, Hp, Zf), c(-W_, Hp, .7), c(-W_, 0, .7)], '#080f20')+D([c(W_, 0, Zf), c(W_, Hp, Zf), c(W_, Hp, .7), c(W_, 0, .7)], '#060b18')
    z = Zf
    while z > 1.5: s += D([c(-W_, Hp, z), c(W_, Hp, z), c(W_, Hp-.16, z), c(-W_, Hp-.16, z)], '#0f1c35')+D([c(-W_, Hp-.16, z), c(W_, Hp-.16, z), c(W_, Hp-.16, z*.965), c(-W_, Hp-.16, z*.965)], '#060c18'); z *= .8
    s += D([c(-W_, 0, Zf), c(W_, 0, Zf), c(W_, Hp, Zf), c(-W_, Hp, Zf)], '#0d1e3c')
    # papier peint à rayures et soubassement, sur les trois murs
    for i in range(15): x = -W_+.02+i*.28; s += D([c(x, 1.02, Zf), c(x+.12, 1.02, Zf), c(x+.12, Hp-.2, Zf), c(x, Hp-.2, Zf)], '#11284d')
    zz = Zf
    while zz > 1.0:
        for sg, t in ((-1, teinte('#13274a', '#080f20', min(1, (Zf-zz)/2.6))), (1, teinte('#0f1f3d', '#060b18', min(1, (Zf-zz)/2.2)))): s += D([c(sg*W_, 1.02, zz), c(sg*W_, Hp-.2, zz), c(sg*W_, Hp-.2, zz*.965), c(sg*W_, 1.02, zz*.965)], t)
        zz *= .925
    for sg in (-1, 1): s += D([c(sg*W_, 1.02, Zf), c(sg*W_, .94, Zf), c(sg*W_, .94, .7), c(sg*W_, 1.02, .7)], '#1a355f' if sg < 0 else '#13284a')
    s += D([c(-W_, 1.02, Zf), c(W_, 1.02, Zf), c(W_, .95, Zf), c(-W_, .95, Zf)], '#2a528b')
    s += halo(540, 590, 430, B3, 6, .10, 1.02)
    # le sol : à l'ombre, puis les raies de soleil, une par fente
    s += carrelage(c, Zf, W_, 0); n = 24; raies = []
    for i in range(n):
        h0 = .12+(HAUTF-.3)*i/n; h1 = h0+(HAUTF-.3)/n*.62; z0, z1 = Zf-.12-1.42*h1, Zf-.12-1.42*h0; e = lambda z: 1.05+.10*(Zf-z)
        for a, b in ((-1, -.05), (.05, 1)): raies.append([c(a*e(z0), 0, z0), c(b*e(z0), 0, z0), c(b*e(z1), 0, z1), c(a*e(z1), 0, z1)])
    s += clip(multi(raies), carrelage(c, Zf, W_, 1)+D([c(-2, 0, 3.4), c(2, 0, 3.4), (1100, 1400), (-20, 1400)], J2, .42))
    # la porte-fenêtre : le jour derrière, les lames devant
    A = arc(c, LARG, HAUTF, Zf); s += D([(540+(x-540)*1.10, 830+(y-830)*1.045) for x, y in A], '#0a1730')+D([(540+(x-540)*1.05, 830+(y-830)*1.022) for x, y in A], '#2f5f9d')
    vol = fond('#1f1309')+''.join(volet(lambda u, h, sg=sg: c(sg*(LARG-(LARG-.008)*u), h, Zf)) for sg in (-1, 1)); s += clip(poly(A), vol)
    # à gauche, l'armoire à glace jaunie : les raies s'y reflètent
    g0, g1, ha = 4.5, 3.15, 2.45; X = -W_+.5
    s += D([c(X, 0, g0), c(X+.22, 0, g0-.2), c(X+.22, 0, g1-.35), c(X, 0, g1)], B7, .8)+D([c(X, 0, g0), c(-W_, 0, g0), c(-W_, ha, g0), c(X, ha, g0)], '#1a1210')+D([c(X, 0, g0), c(X, ha, g0), c(X, ha, g1), c(X, 0, g1)], '#22150d')+D([c(X, ha, g0), c(X+.07, ha+.14, g0+.05), c(X+.07, ha+.14, g1-.05), c(X, ha, g1)], '#4a2d10')
    m = lambda u, h: c(X+.005, h, mix(g0, g1, u)); G = [m(.12, .42), m(.12, 2.05), m(.3, 2.22), m(.5, 2.27), m(.7, 2.22), m(.88, 2.05), m(.88, .42)]
    s += D(G, J5)+D([m(.16, .47), m(.16, 2.03), m(.32, 2.17), m(.5, 2.21), m(.68, 2.17), m(.84, 2.03), m(.84, .47)], '#33240f')
    s += clip(poly([m(.16, .47), m(.16, 2.03), m(.32, 2.17), m(.5, 2.21), m(.68, 2.17), m(.84, 2.03), m(.84, .47)]), D([m(.16, .4), m(.16, 2.3), m(.40, 2.3), m(.62, .4)], J4, .55)+D([m(.46, 2.3), m(.62, 2.3), m(.84, .9), m(.84, .4), m(.68, .4)], J2, .8)+D([m(.70, 2.3), m(.78, 2.3), m(.84, 1.8), m(.84, 1.35)], J0, .9)+''.join(tr(L(m(.16, .62+i*.2), m(.84, .62+i*.2)), '#33240f', 3, .55) for i in range(8))+D([m(.62, .3), m(.9, .3), m(.9, 2.3), m(.7, 2.3)], J1, .13))
    s += tr(L(c(X, 0, g0), c(X, ha, g0)), J2, 3)+el(*[f'{v:.1f}' for v in m(.93, 1.2)], 4, 5, J2)
    # à droite, le lit de cuivre, au premier plan ; ses boules accrochent le jour
    xl = lambda x, h, z: c(x, h, z)
    for z, H_, t in ((3.75, 1.45, 1), (1.95, 1.05, 0)):
        x0, x1 = 1.05, 2.05; k = c.k(z)
        if not t:
            s += D([c(1.02, .30, 3.72), c(1.02, .62, 3.72), c(1.02, .62, 1.97), c(1.02, .24, 1.97)], '#0d1d39')+D([c(1.02, .62, 3.72), c(2.05, .62, 3.72), c(2.05, .62, 1.97), c(1.02, .62, 1.97)], '#1b3c6d')+D([c(1.06, .63, 3.6), c(2.05, .63, 3.6), c(2.05, .63, 3.12), c(1.06, .63, 3.12)], PO)+D([c(1.06, .63, 3.6), c(2.05, .63, 3.6), c(2.05, .63, 3.4), c(1.06, .63, 3.4)], P)
            for q in range(6): zz = 3.0-q*.18; s += D([c(1.02, .625, zz), c(2.05, .625, zz), c(2.05, .625, zz-.07), c(1.02, .625, zz-.07)], J3 if q % 2 else J4, .8)
        for x in [x0+i*.2 for i in range(6)]:
            a, b = c(x, .18 if x > x0 else 0, z), c(x, H_-.05, z); w = (.05 if x == x0 else .024)*k; s += tr(L(a, b), '#1b1006', w)+tr(L((a[0]-w*.3, a[1]), (b[0]-w*.3, b[1])), J3 if x == x0 else J5, max(1.6, w*.26))
        for h in (H_-.08, .3): a, b = c(x0, h, z), c(2.3, h, z); w = .04*k; s += tr(L(a, b), '#1b1006', w)+tr(L((a[0], a[1]-w*.3), (b[0], b[1]-w*.3)), J2 if h > .5 else J5, max(1.6, w*.24))
        x, y = c(x0, H_+.03, z); s += el(x, y, .062*k, .062*k, '#1b1006')+S([(x-.05*k, y), (x-.03*k, y-.045*k), (x+.02*k, y-.05*k), (x-.02*k, y-.02*k)], J1)
    # l'ampoule éteinte
    x, y = c(0, 3.42, 3.3); s += tr(f'M{x} -10V{y-34:.0f}', '#050a14', 4)+S([(x-62, y, 1), (x-22, y-34), (x+22, y-34), (x+62, y, 1)], '#050a14')+S([(x-62, y, 1), (x, y-7), (x+62, y, 1), (x, y+5)], J3)
    # l'air rayé de lumière, lui, le guéridon
    for i in range(7): h = .5+i*.36; a, b = c(-LARG*.9, h, Zf), c(LARG*.9, h, Zf); z = max(1.1, Zf-1.42*h-.1); e = 1.05+.1*(Zf-z); q, r = c(e, 0, z), c(-e, 0, z); s += D([a, b, q, r], J1, .035)
    x, y = c(0, 0, 5.05); k = c.k(5.05)*1.76/138
    s += ombre_sol(x, y, 21, 540, 120)+table(c, .80, 5.0)+au(x, y, k, meursault_dos(J0))+poussiere(90, (180, 260, 900, 1250), J0, 3)
    return s

def ville(c, seed=4):
    """Alger, vue de haut : des centaines de terrasses blanches qui descendent vers le port. À contre-jour, les murs sont bleus, les terrasses prennent le soleil."""
    R = random.Random(seed); s = ''; hy = c.vy
    s += D([(-20, hy), (1100, hy), (1100, 1400), (-20, 1400)], B3)
    # la baie : le reflet du soleil brisé en lames, exactement sous lui
    for i in range(46):
        y = hy+4+i*2.6; w = 92*(1-.35*i/46)*R.uniform(.45, 1.05); s += D([(540-w+R.uniform(-14, 14), y), (540+w+R.uniform(-14, 14), y), (540+w*.8, y+2.4), (540-w*.8, y+2.4)], (J0, J1, J0, J2)[i % 4])
    for i in range(60): x, y = R.uniform(150, 930), hy+8+R.random()*110; s += D([(x-R.uniform(12, 50), y), (x+R.uniform(12, 50), y), (x, y+2.6)], (B2, B1, B4)[i % 3], .8)
    s += S([(120, hy+3, 1), (150, hy-18), (230, hy-34), (300, hy-20), (380, hy-9), (430, hy+3, 1)], '#8a5a14')+S([(700, hy+3, 1), (760, hy-12), (850, hy-24), (960, hy-40), (960, hy+3, 1)], '#8a5a14')
    # la jetée, les cargos, les grues
    s += D([(150, hy+92), (470, hy+76), (474, hy+82), (150, hy+102)], B6)+D([(600, hy+90), (930, hy+72), (930, hy+82), (600, hy+97)], B6)+D([(466, hy+80), (478, hy+80), (475, hy+44), (469, hy+44)], B6)+el(472, hy+42, 5, 5, J2)
    for x, y, k in ((330, hy+66, 1.), (745, hy+60, 1.25), (660, hy+30, .6)): s += au(x, y, k, D([(-44, -8), (46, -10), (38, 6), (-36, 6)], B7)+D([(-6, -10), (24, -10), (24, -24), (-6, -24)], B6)+D([(4, -24), (14, -24), (14, -40), (4, -40)], J4)+tr('M-30 -8V-34M36 -9V-30', B7, 2.4))
    for x in (250, 285, 850): s += tr(f'M{x} {hy+104:.0f}V{hy+50:.0f}L{x+40} {hy+38:.0f}M{x} {hy+50:.0f}L{x-12} {hy+58:.0f}', B7, 4)
    # les maisons, rang après rang, de plus en plus grandes
    y = hy+112; j = 0
    while y < 1000:
        k = .30+(y-hy-112)/360; x = 100-R.uniform(0, 50); f = min(1, (y-hy-112)/470)
        while x < 990:
            w = R.uniform(52, 104)*k*1.25; h = R.uniform(44, 100)*k*1.2; d = R.uniform(10, 22)*k; yy = y+R.uniform(-9, 9)*k; mur = teinte(R.choice(('#3f77b8', '#3568a8', '#4b86c6')), R.choice(('#0f2f5c', '#143a6c')), f**.7)
            toit = R.choice((J0, P, J1, P, '#ffe6a0')) if f < .85 else R.choice((J1, J2, PO)); ty = yy-h
            s += D([(x, yy+70), (x, ty), (x+w, ty), (x+w, yy+70)], mur)+D([(x+w*.76, yy+70), (x+w*.76, ty), (x+w, ty), (x+w, yy+70)], teinte(mur, B7, .35))
            s += D([(x-1, ty), (x+w+1, ty), (x+w-d*.5, ty-d), (x+d*.5, ty-d)], toit)+D([(x-1, ty), (x+w+1, ty), (x+w+1, ty+4.5*k), (x-1, ty+4.5*k)], teinte(mur, B0, .4))
            for q in range(max(1, int(w/(26*k)))):
                for r in range(max(1, int(h/(34*k)))):
                    if R.random() < .78: fx, fy = x+(q+.35)*26*k*.95+2, ty+(12+r*34)*k; s += D([(fx, fy), (fx+9*k, fy), (fx+9*k, fy+16*k), (fx, fy+16*k)], J2 if R.random() < .10 else B7)
            v = R.random()
            if v < .13: s += tr(f'M{x+w*.3:.0f} {ty-d*.5:.0f}v{-20*k:.0f}M{x+w*.8:.0f} {ty-d*.5:.0f}v{-20*k:.0f}M{x+w*.3:.0f} {ty-d*.5-18*k:.0f}h{w*.5:.0f}', B7, 2)+''.join(D([(x+w*(.34+.15*a), ty-d*.5-18*k), (x+w*(.45+.15*a), ty-d*.5-18*k), (x+w*(.44+.15*a), ty-d*.5-5*k), (x+w*(.35+.15*a), ty-d*.5-6*k)], (P, B2, J2)[a]) for a in range(3))
            elif v < .24: a = x+w*.5; b = ty-d*.4; r = 15*k; s += D([(a-r, b), (a+r, b), (a+r, b-r*.6), (a-r, b-r*.6)], mur)+S([(a-r, b-r*.6, 1), (a-r*.7, b-r*1.5), (a, b-r*1.85), (a+r*.7, b-r*1.5), (a+r, b-r*.6, 1)], toit)+S([(a, b-r*1.85), (a+r*.7, b-r*1.5), (a+r, b-r*.6, 1), (a+r*.3, b-r*.6, 1)], teinte(mur, B0, .25))
            elif v < .32: a = x+w*.7; s += D([(a, ty-d*.3), (a+8*k, ty-d*.3), (a+8*k, ty-d*.3-20*k), (a, ty-d*.3-20*k)], mur)
            x += w+R.uniform(-3, 6)*k
        if j in (3, 5):                                                       # un minaret, des palmiers
            a = (258, 0, 812)[j-3]; b = y-60*k; w = 15*k; s += D([(a-w, y), (a-w, b-150*k), (a+w, b-150*k), (a+w, y)], teinte('#3568a8', B5, f))+D([(a+w*.3, y), (a+w*.3, b-150*k), (a+w, b-150*k), (a+w, y)], B5)+D([(a-w*1.25, b-150*k), (a+w*1.25, b-150*k), (a+w*1.25, b-160*k), (a-w*1.25, b-160*k)], J1)+D([(a-w*.5, b-160*k), (a+w*.5, b-160*k), (a+w*.5, b-190*k), (a-w*.5, b-190*k)], B4)+S([(a-w*.6, b-190*k, 1), (a, b-212*k), (a+w*.6, b-190*k, 1)], J1)
        if j in (4, 6):
            for a in ((690, 726), (0, 0), (330, 300, 368))[j-4]:
                b = y-70*k; s += tr(f'M{a} {y}Q{a+6*k:.0f} {y-50*k:.0f} {a+2} {b-46*k:.0f}', B7, 6*k)+''.join(tr(f'M{a+2} {b-46*k:.0f}q{q*22*k:.0f} {-abs(3-abs(q)*2)*8*k:.0f} {q*30*k:.0f} {(8+abs(q)*9)*k:.0f}', B7, 5*k) for q in (-1.3, -.9, -.4, .4, .9, 1.3))
        y += 25+42*k; j += 1
    return s
def p2():
    """Volets ouverts : le soleil au ras de la mer. Lever ou coucher ? Il ne sait pas."""
    c = Cam(540, 330, 900, 2.3); Zf = 3.0; hy = 330; s = fond(N)
    A = arc(c, LARG, HAUTF, Zf); sy = hy-72
    ciel = fond(J3)+halo(540, sy, 640, J2, 6, .3)+halo(540, sy, 330, J1, 5, .28)+halo(540, sy, 190, J0, 3, .3)+nuage(300, 150, 330, J4, .8)+nuage(790, 205, 300, J4, .8)+nuage(690, 95, 260, J1, .8)+el(540, sy, 92, 92, '#fffaf0')
    vue = ciel+ville(c)
    # la balustrade de fer forgé
    zb = 4.5; Y = lambda h: c(0, h, zb)[1]; kb = c.k(zb); fer = ''
    for i in range(-7, 8):
        x = 540+i*.2*kb; fer += tr(f'M{x:.0f} {Y(0):.0f}V{Y(1.0):.0f}', N, 6)
        if i < 7: fer += tr(volute(x+.1*kb, Y(.49), .1*kb*1.25), N, 3.6)
    fer += tr(f'M150 {Y(1.0):.0f}H930', N, 13)+tr(f'M150 {Y(1.0)-6:.0f}H930', J1, 3)+tr(f'M150 {Y(.86):.0f}H930M150 {Y(.12):.0f}H930', N, 6)
    sol_b = D([c(-1.7, 0, zb), c(1.7, 0, zb), c(1.7, 0, Zf-.2), c(-1.7, 0, Zf-.2)], J3)+D([c(-1.7, 0, zb), c(1.7, 0, zb), c(1.7, 0, zb-.25), c(-1.7, 0, zb-.25)], J1)+clip(poly([c(-1.7, 0, zb), c(1.7, 0, zb), c(1.7, 0, Zf-.2), c(-1.7, 0, Zf-.2)]), ''.join(tr(L(c(i*.3, 0, zb), c(i*.3, 0, Zf-.2)), J4, 3) for i in range(-5, 6))+''.join(tr(L(c(-1.7, 0, zz), c(1.7, 0, zz)), J4, 3) for zz in (3.05, 3.4, 3.78, 4.16))+D([c(-1.7, 0, 3.4), c(1.7, 0, 3.4), c(1.7, 0, 2.7), c(-1.7, 0, 2.7)], J4, .35))
    # les volets, rabattus de biais dans l'ouverture : leurs lames laissent filer le jour
    vol = ''.join(volet(lambda u, h, sg=sg: c(sg*(LARG-LARG*u*math.cos(math.radians(79))), h, Zf+LARG*u*math.sin(math.radians(79)))) for sg in (-1, 1))
    # la chambre : murs dans l'ombre, tentures, et le sol qui reçoit tout
    for i in range(26):
        for sg in (-1, 1): x = LARG+.14+i*.10; a, b = c(sg*x, 0, Zf), c(sg*(x+.05), 4, Zf); s += D([a, (b[0], a[1]), b, (a[0], b[1])], '#0c1931')
    s += halo(540, 470, 620, B3, 4, .08, 1.1)+D([c(-3, 1.0, Zf), c(3, 1.0, Zf), c(3, .93, Zf), c(-3, .93, Zf)], '#1d3c6c')+D([c(-3, .0, Zf), c(3, 0, Zf), c(3, .9, Zf), c(-3, .9, Zf)], '#0b1730')
    s += carrelage(c, Zf+.1, 2.2, 0, .5, .36)
    e = lambda z: LARG*(1+.13*(Zf-z)); tache = [c(-e(Zf), 0, Zf+.1), c(e(Zf), 0, Zf+.1), c(e(1), 0, 1.0), c(-e(1), 0, 1.0)]; s += clip(poly(tache), carrelage(c, Zf+.1, 2.2, 1, .5, .36))
    s += D([(540+(x-540)*1.075, 1020+(y-1020)*1.03) for x, y in A], '#0a1730')+D([(540+(x-540)*1.045, 1020+(y-1020)*1.018) for x, y in A], '#3568a8')+D([(540+(x-540)*1.015, 1020+(y-1020)*1.006) for x, y in A], B6)
    x, y = c(0, 0, 4.1); k = c.k(4.1)*1.76/138; lui = au(x, y, k, meursault_dos('#fff6d8'))
    s += clip(poly(A), vue+sol_b+fer+vol+ombre_sol(x, y, 32, 540, 90, .88, B7)+lui+tr(poly(A), B6, 13))
    # l'ombre de la balustrade et la sienne, jusqu'à nous
    omb = ''.join(D([c(i*.2-.012, 0, Zf+.1), c(i*.2+.012, 0, Zf+.1), c(i*.27+.03, 0, 1.0), c(i*.27-.03, 0, 1.0)], B4, .38) for i in range(-5, 6) if i)
    x0 = c(0, 0, Zf+.1); s += clip(poly(tache), omb)+clip(poly(tache), ombre_sol(540, y, 32, 540, 90, .88, B7))
    s += D([c(-LARG*.95, 2.6, Zf), c(LARG*.95, 2.6, Zf), (1000, 1400), (80, 1400)], J0, .05)
    # rideau de toile, d'un côté et de l'autre ; le guéridon
    for sg in (-1, 1):
        for i, (a, b, t) in enumerate(((1.62, 1.95, '#060c19'), (1.48, 1.70, '#0a152b'), (1.36, 1.54, '#10244a'), (1.27, 1.40, '#1f4a86'))):
            f = lambda x, h: c(sg*x, h, Zf-.12); s += S([(*f(a, 3.6), 1), (*f(b, 3.6), 1), f(b+.02, 2.2), f(b+.10, 1.0), (*f(b+.05, .04), 1), (*f(a-.02, .04), 1), f(a+.05, 1.0), f(a, 2.2)], t)
    s += table(c, .80, 2.62)+poussiere(70, (200, 80, 900, 1300), J0, 5)
    return s
# ------------------------------------------------------------ 3 : le télégramme, posé sur le guéridon
def p3():
    """On se penche sur le guéridon. Le soleil passe par la balustrade ; ses volutes se couchent sur le papier."""
    s = fond(N); R = random.Random(8); cx, cy, r = 540, 560, 640
    # le carrelage de la chambre, à la verticale : dans l'ombre, sauf la nappe de soleil
    def sol(lit):
        a, e, co, ce = (('#0b1628', '#12264a', '#070e1c', '#1a3862'), (J3, B4, J4, J1))[lit]; o = ''; t = 190
        for i in range(-1, 7):
            for j in range(-1, 8):
                x, y = i*t-30, j*t+20; q = lambda u, v: (x+t*u, y+t*v); o += D([q(.012, .012), q(.988, .012), q(.988, .988), q(.012, .988)], a)+''.join(D([q(u, v), q(u+(.3 if u < .5 else -.3), v), q(u, v+(.3 if v < .5 else -.3))], co) for u in (.012, .988) for v in (.012, .988))
                o += D([q(.5+(.40 if k % 2 == 0 else .17)*math.cos(k*math.pi/4), .5+(.40 if k % 2 == 0 else .17)*math.sin(k*math.pi/4)) for k in range(8)], e)+D([q(.5, .41), q(.59, .5), q(.5, .59), q(.41, .5)], ce)
        return o
    nappe = [(150, -20), (930, -20), (1060, 1400), (20, 1400)]
    def grille(c, op, w=1.):
        """L'ombre de la balustrade du plan 2, couchée et étirée par le soleil."""
        X = lambda x, y: (540+(x-540)*(1+.16*(y-400)/900), y); o = ''
        for i in range(-3, 4):
            x = 540+i*170; o += D([X(x-8*w, -40), X(x+8*w, -40), X(x+12*w, 1400), X(x-12*w, 1400)], c, op)
            if i < 3: o += g('translate(0 0)', ''.join(tr(volute(x+85, y, 104, X), c, 13*w) for y in (60, 1090)), op)
        return o
    s += sol(0)+clip(poly(nappe), sol(1)+grille(B7, .7))+el(cx, cy+84, r+6, r+6, B7, op=.9)
    # le plateau de tôle jaune, cerclé de laiton et d'un rang de mosaïque ; brillant où le soleil tombe, éteint sur les bords
    s += el(cx, cy+18, r+8, r+8, '#160d06')+el(cx, cy, r+8, r+8, J4)+el(cx, cy, r-3, r-3, N); P_ = lambda q, a: (cx+q*r*math.cos(a), cy+q*r*math.sin(a))
    plat = el(cx, cy, r*.852, r*.852, J5)+''.join(tr(f'M{x:.0f} {y:.0f}q{R.uniform(20, 90):.0f} {R.uniform(-5, 5):.0f} {R.uniform(60, 190):.0f} {R.uniform(-8, 8):.0f}', '#6b4207', 3) for x, y in ((R.uniform(0, 1000), R.uniform(10, 1100)) for _ in range(90)))
    clair_ = fond(J3)+halo(540, 430, 560, J2, 5, .5, 1.1)+halo(540, 420, 330, J1, 4, .35, 1.1)+''.join(tr(f'M{x:.0f} {y:.0f}q{R.uniform(20, 90):.0f} {R.uniform(-5, 5):.0f} {R.uniform(60, 190):.0f} {R.uniform(-8, 8):.0f}', (J3, J1, J4)[i % 3], 3, .7) for i, (x, y) in enumerate((R.uniform(0, 1000), R.uniform(10, 1100)) for _ in range(120)))
    def tess(lit):
        o = ''
        for q0, q1, n, T in ((.955, .985, 120, (J3, J4)), (.865, .945, 84, (B3, P, B4, J2))):
            for i in range(n):
                a, b = 2*math.pi*(i+.07)/n, 2*math.pi*(i+.93)/n; c = T[i % len(T)] if lit else teinte(T[i % len(T)], B7, .74); o += D([P_(q0+.004, a), P_(q0+.004, b), P_(q1, b), P_(q1, a)], c)+(D([P_(q0+.004, (a+b)/2), P_(q1, b), P_(q1, a)], teinte(c, B7, .2)) if q1-q0 > .05 else '')
        return o
    s += plat+tess(0)+clip(rond(cx, cy, r-3), clip(poly([(165, -20), (915, -20), (1010, 1400), (70, 1400)]), clip(rond(cx, cy, r*.852), clair_)+tess(1)+grille('#4a2c06', .8)))
    # l'enveloppe bleue, dessous ; puis le papier, plié en trois, chaque pli prend la lumière autrement
    s += g('translate(760 850) rotate(13)', D([(-250, -160), (250, -160), (256, 176), (-244, 176)], B7, .7)+D([(-250, -166), (250, -166), (250, 160), (-250, 160)], B4)+D([(-250, -166), (250, -166), (0, 40)], B3)+D([(-250, 160), (0, -10), (250, 160)], B5))
    x0, x1, y0 = -432, 432, -310; pl = [y0, -92, 118, 330]; T = ['#fff6dc', P, '#eddcb0']; pap = D([(x0+14, y0+22), (x1+20, y0+16), (x1+22, pl[3]+26), (x0+18, pl[3]+30)], B7, .75)
    F = []
    for i in range(3): a, b = pl[i], pl[i+1]; da, db = (0, 6, -4, 5)[i], (0, 6, -4, 5)[i+1]; q = [(x0+da, a), (x1-da, a), (x1-db, b), (x0+db, b)]; F += q[:2]; pap += D(q, T[i])+D([(x0+da, a), (x1-da, a), (x1-da, a+9), (x0+da, a+9)], '#fffdf3' if i else T[0])
    cont = poly([(x0, y0), (x1, y0), (x1-6, pl[1]), (x1+4, pl[2]), (x1-5, pl[3]), (x0+5, pl[3]), (x0-4, pl[2]), (x0+6, pl[1])])
    pap += D([(x0, y0), (x1, y0), (x1-2, y0+78), (x0+2, y0+78)], B3)+D([(x0+2, y0+78), (x1-2, y0+78), (x1-2, y0+84), (x0+2, y0+84)], B5)+ecrit('TÉLÉGRAMME', x0+44, y0+56, 34, P, 1.34, 20)[0]+D([(x1-150, y0+22), (x1-40, y0+22), (x1-40, y0+58), (x1-150, y0+58)], J2)+tr(f'M{x1-138} {y0+34}H{x1-52}M{x1-138} {y0+46}H{x1-80}', B5, 4)
    pap += ''.join(tr(f'M{x0+44} {y}H{x1-44}', '#cdb988', 2.5) for y in (-186, -160))+tr(f'M{x0+44} -210H{x0+300}M{x0+44} 262H{x0+390}M{x0+44} 288H{x0+330}', '#b99f63', 5)
    # le tampon, illisible
    pap += g('translate(268 226) rotate(-14)', el(0, 0, 76, 76, 'none', B3, 6, .8)+el(0, 0, 56, 56, 'none', B3, 3, .8)+''.join(tr(f'M-96 {y}q48 {-14} 96 0t96 0', B3, 6, .75) for y in (-18, 2, 22)))
    pap += clip(cont, g('translate(-540 -562)', grille('#b98a34', .30)))
    # les deux bandes collées : la seconde deviendra la route
    for txt, y, a, gr in (('MÈRE DÉCÉDÉE.', -48, -1.2, 3), ('ENTERREMENT DEMAIN.', 78, .8, 7)):
        h = 37; w = len(txt)*600*h/562; X = x0+36; pap += g(f'rotate({a} {X} {y})', D([(X-12, y-66), (X+w+16, y-66), (X+w+20, y+30), (X-10, y+30)], '#8d6a22', .55)+D([(X-18, y-72), (X+w+12, y-73), (X+w+12, y+22), (X-18, y+23)], '#fffdf6')+D([(X-18, y+15), (X+w+12, y+14), (X+w+12, y+22), (X-18, y+23)], '#eadcb6')+ecrit(txt, X, y, h, N, 1, 34, gr)[0])
    s += g('translate(540 562) rotate(-3.2)', pap)
    s += D([(-10, -10), (190, -10), (60, 700), (110, 1400), (-10, 1400)], N, .42)+D([(1090, -10), (1000, -10), (1040, 700), (960, 1400), (1090, 1400)], N, .42)+poussiere(34, (150, 60, 950, 1200), J0, 6)
    return s
# ------------------------------------------------------------ 4 : la marche vers la tombe, vue de haut
def cyp(x, y, h, t=(B6, '#123a63', B4), omb=1, l=1.5, pente=-.42):
    """Un cyprès et son ombre, couchée vers nous."""
    w = h*.15; R = random.Random(int(x*7+y)); f = lambda c, e=0: S([(-w*.35+e, 4), (-w+e, -h*.18), (-w*.86+e, -h*.5), (-w*.42+e, -h*.82), (e, -h, 1), (w*.42, -h*.82), (w*.86, -h*.5), (w, -h*.18), (w*.35, 4)], c)
    s = f(t[0])+S([(-w*.9, -h*.2), (-w*.78, -h*.5), (-w*.36, -h*.82), (0, -h, 1), (-w*.05, -h*.7), (-w*.3, -h*.35), (-w*.4, -h*.05)], t[2])+''.join(tr(f'M{R.uniform(-w*.6, w*.6):.0f} {-h*R.uniform(.1, .75):.0f}q{R.uniform(-3, 3):.0f} {-h*.05:.0f} {R.uniform(-2, 2):.0f} {-h*.1:.0f}', t[1], 2.6) for _ in range(9))
    return (f'<g transform="matrix(1 0 {-pente} {-l} {x} {y})" opacity=".72">{f(B6)}</g>' if omb else '')+au(x, y, 1, s)
def houppe(x, y, r, tons, graine=1, n=46):
    """La tête d'un arbre vue d'en haut : des touffes de feuilles, le côté du soleil un peu plus clair."""
    R = random.Random(graine); s = S([(x+r*(1+R.uniform(-.13, .13))*math.cos(a*math.pi/8), y+r*.86*(1+R.uniform(-.13, .13))*math.sin(a*math.pi/8)) for a in range(16)], tons[0])
    for i in range(n):
        a = R.uniform(0, 2*math.pi); q = r*R.random()**.6*.98; u, v = x+q*math.cos(a), y+.86*q*math.sin(a); e = (v-y)/r; c = tons[2] if e < -.42 and R.random() < .62 else tons[1] if e < .15 else tons[0]; k = r*R.uniform(.10, .19)
        s += au(u, v, k, S([(0, -1.2, 1), (.6, -.2), (.35, .8), (0, 1.1, 1), (-.35, .8), (-.6, -.2)], c, 1, 3), R.uniform(0, 360))
    return s
ROUTE = [(-60, 1010), (60, 900), (110, 800), (190, 722), (330, 690), (520, 680), (700, 668), (850, 634), (960, 560), (985, 470), (900, 390), (760, 345), (640, 290), (600, 215), (650, 130), (760, 60), (820, -40)]
def spline(P, n=14):
    o = []
    for i in range(len(P)-1):
        a, b, c, d = P[max(0, i-1)], P[i], P[i+1], P[min(len(P)-1, i+2)]
        for j in range(n): t = j/n; o.append(tuple(.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(3*b[k]-a[k]-3*c[k]+d[k])*t**3) for k in (0, 1)))
    return o+[P[-1]]
def p4():
    """Vu de haut : la route blanche, le cercueil, le cortège, et lui, le dernier. La fosse est au bord du chemin."""
    R = random.Random(21); RT = spline(ROUTE); lr = lambda y: 26+30*max(0, min(1, y/760)); s = fond(J4)
    def bande(e, dy=0):
        A_, B_ = [], []
        for i, (x, y) in enumerate(RT):
            (a, b), (d, f) = RT[max(0, i-2)], RT[min(len(RT)-1, i+2)]; u, v = d-a, (f-b)*1.35; l = math.hypot(u, v) or 1; w = lr(y)*e*1.06; A_.append((x+v/l*w*1.15, y-u/l*w+dy)); B_.append((x-v/l*w*1.15, y+u/l*w+dy))
        return A_+B_[::-1]
    def route_y(x): return min(((abs(q[0]-x), q[1]) for q in RT if 600 < q[1] < 800), default=(0, 700))[1]
    s += halo(560, 640, 860, J3, 4, .5, .86)+halo(560, 640, 600, J2, 4, .5, .8)+halo(570, 650, 430, J1, 4, .30, .62)+halo(600, 670, 270, J0, 3, .22, .5)+D([(-20, -20), (1100, -20), (1100, 130), (560, 90), (-20, 170)], J5, .5)
    # des champs, des talus, des sillons
    for P_, c, o in (([(-20, 420), (260, 380), (470, 430), (420, 560), (180, 620), (-20, 600)], J3, .75), ([(300, 210), (560, 190), (560, 300), (720, 390), (520, 440), (300, 370)], J1, .45), ([(1100, 700), (860, 740), (700, 800), (760, 930), (1100, 960)], J3, .7), ([(180, 830), (420, 790), (650, 850), (600, 1000), (330, 1060), (120, 990)], J1, .35), ([(740, 90), (1100, 60), (1100, 330), (960, 360), (800, 260)], J4, .8), ([(-20, 40), (420, -20), (520, 120), (300, 220), (-20, 260)], J4, .9), ([(560, 960), (900, 900), (1100, 1010), (1100, 1200), (620, 1180)], J4, .7), ([(-20, 1090), (300, 1060), (560, 1130), (600, 1400), (-20, 1400)], J4, .9)): s += S(P_, c, o)
    for x0, y0, dx, n, l, a in ((40, 440, 26, 12, 130, .16), (330, 230, 24, 13, 110, .3), (770, 770, 26, 12, 130, -.28), (230, 850, 28, 12, 120, .12), (800, 110, 26, 11, 150, .2)):
        s += ''.join(tr(f'M{x0+i*dx} {y0+i*dx*a*.4:.0f}q{l*a*.5:.0f} {l*.5:.0f} {l*a*.4:.0f} {l}', J5 if i % 2 else J3, 3, .5) for i in range(n))
    # herbes sèches, pierres
    tf = []
    for i in range(1500): tf.append((R.uniform(-10, 1090), R.uniform(0, 1390)))
    for x, y in sorted(tf, key=lambda q: q[1]):
        if min((x-u)**2+(y-v)**2 for u, v in RT[::2]) < (lr(y)+14)**2: continue
        k = 6+11*y/1360; e = math.hypot((x-560)/520, (y-650)/460); c = R.choice((J1, J4, J0, J3) if e < .7 else (J3, J5, J4, J5) if e < 1.1 else (J5, J6, J4, B6)); s += tr(''.join(f'M{x+q*k*.3:.0f} {y:.0f}l{q*k*.35:.1f} {-k*R.uniform(.7, 1.1):.1f}' for q in (-1, 0, 1)), c, 1.4+.09*k)
    for i in range(70):
        x, y = R.uniform(0, 1080), R.uniform(120, 1200); k = R.uniform(5, 13)
        if min((x-u)**2+(y-v)**2 for u, v in RT[::2]) > (lr(y)+22)**2: s += S([(x-k, y+k*.3), (x+k*1.2, y+k*.3), (x+k*.7, y+k*1.3), (x-k*.7, y+k*1.2)], B6, .55)+S([(x-k, y+k*.3), (x-k*.6, y-k*.4), (x+k*.3, y-k*.6), (x+k, y), (x+k*.8, y+k*.5)], P if y > 300 else PO)
    # la route blanche : talus, ornières
    s += D(bande(1.2, 9), J5, .85)+D(bande(1.0), '#fff8e2')
    for i in range(26): x, y = R.choice(RT); s += el(f'{x+R.uniform(-8, 8):.0f}', f'{y+R.uniform(-.85, .85)*lr(y):.0f}', R.uniform(1.5, 4), 1.7, PO)
    # le petit cimetière, blanc, au pied d'un grand pin ; un cyprès seul, plus loin
    mur = lambda a, b, h=20: D([a, b, (b[0], b[1]-h), (a[0], a[1]-h)], B2)+D([(a[0], a[1]-h), (b[0], b[1]-h), (b[0]+3, b[1]-h-7), (a[0]+3, a[1]-h-7)], P)+D([a, b, (b[0]-12, b[1]+20), (a[0]-12, a[1]+20)], B6, .6)
    s += D([(372, 512), (690, 494), (716, 392), (420, 408)], J1, .75)+mur((420, 408), (716, 392), 14)
    for j, y in enumerate((444, 482)):
        for i in range(6):
            x = 446-j*20+i*48; yy = y-i*2.6
            if j and i == 4: continue
            s += D([(x-9, yy), (x+9, yy), (x, yy+24), (x-18, yy+24)], B6, .5)
            if (i+j) % 3 == 0: s += tr(f'M{x:.0f} {yy:.0f}V{yy-28:.0f}M{x-9:.0f} {yy-19:.0f}H{x+9:.0f}', P, 5)
            else: s += S([(x-9, yy, 1), (x-9, yy-15), (x, yy-22), (x+9, yy-15), (x+9, yy, 1)], P)+S([(x+3, yy, 1), (x+3, yy-19), (x+9, yy-15), (x+9, yy, 1)], B1)
    s += mur((372, 522), (560, 511), 12)+mur((636, 507), (690, 504), 12)
    ox, oy = 262, 440; s += S([(ox-20+128*(1+R.uniform(-.1, .1))*math.cos(a*math.pi/9), oy+96+60*(1+R.uniform(-.12, .12))*math.sin(a*math.pi/9)) for a in range(18)], B6, .72)+D([(ox-9, oy+22), (ox+11, oy+22), (ox+5, oy-90), (ox-5, oy-90)], N)
    s += ''.join(el(f'{ox-20+R.gauss(0, 58):.0f}', f'{oy+96+R.gauss(0, 24):.0f}', R.uniform(5, 13), R.uniform(3, 6), J1) for _ in range(26))+houppe(ox, oy-112, 118, (B7, B5, B4), 77, 120)+cyp(800, 262, 150, l=1.0, pente=-.34)
    # la fosse, au bord du chemin, au bout du cortège : terre, pelle, planches
    fx, fy = 936, 778
    s += S([(fx+18, fy-26), (fx+50, fy-64), (fx+92, fy-70), (fx+128, fy-34), (fx+118, fy+2), (fx+40, fy+4)], J5)+S([(fx+22, fy-28), (fx+52, fy-62), (fx+90, fy-68), (fx+106, fy-52), (fx+70, fy-40), (fx+44, fy-14)], J3)
    s += D([(fx-62, fy-14), (fx+48, fy-20), (fx+34, fy+40), (fx-80, fy+46)], J1)+D([(fx-54, fy-9), (fx+40, fy-14), (fx+27, fy+34), (fx-70, fy+39)], N)+D([(fx-54, fy-9), (fx+40, fy-14), (fx+36, fy+2), (fx-59, fy+8)], J5)+tr(f'M{fx+84} {fy-40}L{fx+104} {fy-112}M{fx+94} {fy-114}L{fx+115} {fy-108}', N, 6)
    # le cortège, de la gauche vers la droite : lui, un vide, les autres, le cercueil
    ks = .65; gens = []
    T_ = (('feutre', 0), ('foulard', 1), ('feutre', 0), ('beret', 0), ('nu', 1), ('feutre', 0), ('foulard', 1), ('feutre', 0), ('nu', 0), ('beret', 0), ('foulard', 1))
    for i, (co, ro) in enumerate(T_): x = 268+i*41+R.uniform(-5, 5); gens.append((x, route_y(x)+(12 if i % 2 else -10)+R.uniform(-3, 3), _passant(MA.JOINT+i*.137, co, ro), ks*R.uniform(.94, 1.03)))
    def pose(x, y, f, k): return f'<g transform="matrix({k} 0 {-.34*k:.3f} {-1.25*k:.3f} {x:.1f} {y:.1f})" opacity=".8">{f(B6)}</g>', au(x, y, k, filet(f, J0, (-2.2, -1.6)))
    X, Yc = 788, route_y(788)
    port = [(X-36, Yc-17), (X+56, Yc-23), (X-56, Yc+19), (X+42, Yc+13)]; F = [_passant(MA.JOINT+.16+.02*i, ('feutre', 'nu', 'nu', 'feutre')[i], 0) for i in range(4)]
    O, C_ = '', []
    for q in gens: o, c = pose(*q); O += o; C_.append((q[1], c))
    for (a, b), f in zip(port, F): O += pose(a, b, f, ks)[0]
    O += D([(X-54, Yc+22), (X+54, Yc+14), (X+26, Yc+72), (X-86, Yc+80)], B6, .8)
    mk = 135; mx = 142; my = route_y(142)-2; fm = lambda c: _meursault_profil(MA.JOINT+.17)(c); O += pose(mx, my, fm, ks*1.04)[0]
    s += O+''.join(c for _, c in sorted(C_))
    # quatre hommes portent le cercueil à bout de bras, deux de chaque côté
    s += ''.join(pose(a, b, f, ks)[1] for (a, b), f in zip(port[:2], F[:2])); h = 34
    y0 = Yc+4; s += D([(X-54, y0-h), (X-40, y0-h-21), (X+38, y0-h-26), (X+56, y0-h-9), (X+49, y0-h-1), (X-46, y0-h+7)], J2)+D([(X-54, y0-h), (X-46, y0-h+7), (X+49, y0-h-1), (X+56, y0-h-9), (X+56, y0-h+9), (X+49, y0-h+18), (X-46, y0-h+26), (X-54, y0-h+18)], '#6b3d08')+tr(L((X-46, y0-h+7), (X+49, y0-h-1)), J0, 3)+tr(L((X-20, y0-h-9), (X+28, y0-h-12))+L((X+12, y0-h-18), (X+16, y0-h-5)), J5, 4)
    s += ''.join(pose(a, b, f, ks)[1] for (a, b), f in zip(port[2:], F[2:]))
    s += au(mx, my, ks*1.04, filet(fm, J0, (-2.2, -1.6)))
    # au bord : la nuit des pins et des oliviers, vus d'en haut ; ils cadrent la lumière
    bord = [(40, 60, 150), (-10, 250, 130), (210, -20, 140), (420, -40, 110), (1010, 40, 150), (1090, 220, 120), (900, -40, 120), (-30, 470, 90), (1100, 420, 80), (-10, 1180, 170), (170, 1290, 190), (400, 1370, 170), (640, 1390, 150), (850, 1340, 180), (1040, 1220, 190), (1110, 1010, 120), (300, 1190, 80), (760, 1210, 70), (80, 1450, 150), (300, 1475, 150), (520, 1480, 150), (740, 1480, 150), (960, 1450, 160)]
    s += ''.join(S([(x+r*.95*math.cos(a*.63), y+r*.45+r*.95*math.sin(a*.63)) for a in range(10)], B6, .6) for x, y, r in bord)
    s += ''.join(houppe(x, y, r, (B7, '#0b1d38', '#17406e') if i % 3 else (N, '#1d1409', '#5c3a0a'), i+3, int(40+r*.5)) for i, (x, y, r) in enumerate(bord))
    for x, y in ((610, 900), (300, 915)): s += D([(x-14, y+8), (x+16, y+8), (x-6, y+44), (x-34, y+40)], B6, .55)+houppe(x, y, 24, (B5, B4, B3), int(x), 22)
    return fond(N)+g('translate(0 -64)', s+poussiere(40, (150, 300, 950, 1000), J0, 9))

# ------------------------------------------------------------ 5 à 7 : la salle blanche, sous sa verrière
def salle(c, Zf=8.2, nuit=0, lune=None):
    """« Une salle très claire, blanchie à la chaux et recouverte d'une verrière. » Du verre ordinaire, pas un vitrail. nuit : la même salle, le soir venu."""
    W_, Hm, Hf_ = 2.7, 3.5, 5.1; s = fond(N); zs = [z for z in (Zf-.98*i for i in range(12)) if z > .75]; R = random.Random(31)
    fb, fh, fs = (('#4583c4', '#5b97d2', '#235693'), ('#10294f', '#163461', '#0b1c38'))[nuit]
    for i, (a, b) in enumerate(zip(zs, zs[1:]+[.7])):
        t = min(1, i/6.)
        for sg in (-1, 1):
            m = teinte(('#24568f', '#0c1f3e')[nuit] if sg < 0 else ('#1c4778', '#0a1a34')[nuit], '#060a14', t**.6); Q = lambda h0, h1, col: D([c(sg*W_, h0, a), c(sg*W_, h1, a), c(sg*W_, h1, b), c(sg*W_, h0, b)], col)
            s += Q(0, Hm, m)+Q(0, 1.15, teinte(m, B7, .45))+Q(1.15, 1.2, teinte(m, J2, .3*(1-t)))
            for q in range(5): zz = mix(a, b, (q+.5)/5); s += tr(L(c(sg*W_, R.uniform(1.4, 2.0), zz), c(sg*W_, R.uniform(2.4, 3.3), zz)), teinte(m, B1, .10), max(2, 13/zz))
    # le mur du fond : la chaux, passée à grands coups de brosse
    x0, y1 = c(-W_, 1.15, Zf); x1, y0 = c(W_, Hm, Zf); yb = c(0, 0, Zf)[1]
    s += D([c(-W_, 0, Zf), c(-W_, Hm, Zf), c(0, Hf_, Zf), c(W_, Hm, Zf), c(W_, 0, Zf)], fb)+hach(x0+8, y0+6, x1-8, y1-8, 60, fh, 5, 4)+D([c(-W_, 0, Zf), c(W_, 0, Zf), c(W_, 1.15, Zf), c(-W_, 1.15, Zf)], fs)+hach(x0+8, y1+10, x1-8, yb-6, 44, teinte(fs, fh, .3), 5, 5)+D([c(-W_, 1.15, Zf), c(W_, 1.15, Zf), c(W_, 1.2, Zf), c(-W_, 1.2, Zf)], teinte(fs, J2, .3))
    # la verrière : deux pans de verre posés sur les murs, tenus par de fins fers
    clairs = (J0, '#ffe9a6', '#fff8e0', '#ffdf86', J0, '#fff3cf'); noirs = ('#123463', '#0f2c56', '#163b6e', '#0d2850')
    for i, (a, b) in enumerate(zip(zs, zs[1:]+[.7])):
        for sg in (-1, 1):
            for q in range(5):
                u0, u1 = q/5, (q+1)/5; pt = lambda u, z: c(sg*W_*(1-u), Hm+(Hf_-Hm)*u, z); col = teinte(noirs[(i*3+q+(sg > 0)) % 4], N, min(.6, i*.09)) if nuit else teinte(clairs[(i*2+q+(sg > 0)*3) % 6], J4, max(0, min(.8, (i-3)*.2)))
                s += D([pt(u0, a), pt(u1, a), pt(u1, b), pt(u0, b)], col)
    if nuit:
        ciel = [[c(sg*W_, Hm, Zf), c(0, Hf_, Zf), c(0, Hf_, .7), c(sg*W_, Hm, .7)] for sg in (-1, 1)]; ast = ''.join(el(f'{R.uniform(0, 1080):.0f}', f'{R.uniform(0, 420):.0f}', q, q, J0, op=.9) for q in [R.uniform(1.4, 3.4) for _ in range(120)])
        if lune: ast += halo(*lune, 150, B2, 4, .18)+el(*lune, 46, 46, '#fff6d8')
        s += clip(multi(ciel), ast)
    fer = '#0a1120'
    for sg in (-1, 1):
        s += ''.join(tr(L(c(sg*W_*(1-q/5), Hm+(Hf_-Hm)*q/5, Zf), c(sg*W_*(1-q/5), Hm+(Hf_-Hm)*q/5, .7)), fer, 3.4) for q in range(1, 5))
        s += ''.join(tr(L(c(sg*W_, Hm, z), c(0, Hf_, z)), fer, max(3, 26/z)) for z in zs)
        s += D([c(sg*W_, Hm+.03, Zf), c(sg*W_, Hm-.13, Zf), c(sg*W_, Hm-.13, .7), c(sg*W_, Hm+.03, .7)], fer)
    s += tr(L(c(0, Hf_, Zf), c(0, Hf_, .8)), fer, 8)
    # le dallage bleu et jaune, éclairé au milieu, éteint sur les bords
    TV = (J0, J1, P, J0, J2, B0, J1, P, B1); n = 14; t = 2*W_/n; z = Zf; j = 0
    while z > .9:
        a = max(.75, z-t)
        for i in range(n):
            x = -W_+i*t; e = math.hypot((x+t/2-.2)/1.45, ((a+z)/2-4.9*Zf/8.2)/2.35); som = teinte(('#12294c', '#0e2140')[(i+j) % 2], B7, min(1, max(0, (e-1)*.55))); v = TV[(i*4+j*7) % 9] if e < .84 else (J3, B3)[(i+j) % 2]
            col = som if e > 1.02 else teinte((B2, B3, B1, B4, B2, B0, B3, B1, B4)[(i*4+j*7) % 9], B6, .42+.3*min(1, e)) if nuit else v
            s += D([c(x+.012, 0, a+.012), c(x+t-.012, 0, a+.012), c(x+t-.012, 0, z), c(x+.012, 0, z)], col)
        z = a; j += 1
    return s
PAILLE = J3
def chaise(x, y, k, sens=1, siege=PAILLE):
    """La chaise de paille, de profil. Repère du personnage : 138 de haut."""
    return g(f'translate({x:.1f} {y:.1f}) scale({k*sens:.4f} {k:.4f})', tr('M-15 0L-13 -44L-18 -92M14 0V-43M-14 -20H14', N, 4.6)+tr('M-19.6 -91L-14.8 -46', J4, 1.4)+S([(-17, -48, 1), (17, -47, 1), (17.6, -42), (15, -40, 1), (-16, -41, 1)], siege)+tr('M-15 -41.6H15', J5, 2))
def flamme(x, y, h, n=5):
    """Une flamme de cierge, sa lueur en anneaux."""
    F = lambda k, c: S([(x, y-h*k, 1), (x+h*.17*k, y-h*.45*k), (x+h*.16*k, y-h*.12*k), (x, y+2), (x-h*.16*k, y-h*.12*k), (x-h*.15*k, y-h*.45*k)], c)
    return halo(x, y-h*.4, h*2.2, J3, n, .075)+halo(x, y-h*.4, h*1.1, J1, 3, .16)+tr(f'M{x} {y+h*.10:.0f}V{y-h*.12:.0f}', N, max(2, h*.03))+F(1, J2)+F(.74, J1)+F(.46, '#fffaf0')
def cierge(x, y0, y1, w, h, pleurs=0, graine=1):
    """Un cierge : la cire est claire en haut, sombre en bas. pleurs : ses larmes de cire."""
    R = random.Random(graine); s = D([(x-w/2, y0), (x+w/2, y0), (x+w/2, y1), (x-w/2, y1)], '#7d6433'); H_ = y1-y0
    for a, b, col in ((0, .62, '#b08c43'), (0, .40, '#d9b865'), (0, .24, '#f3dc9c'), (0, .11, '#fff4d2')): s += p(f'M{x-w/2:.1f} {y0:.1f}H{x+w/2:.1f}V{y0+H_*b:.1f}Q{x:.1f} {y0+H_*b+w*.30:.1f} {x-w/2:.1f} {y0+H_*b:.1f}Z', col)
    s += D([(x+w*.24, y0), (x+w/2, y0), (x+w/2, y1), (x+w*.24, y1)], '#5e4519', .45)
    for i in range(pleurs):
        px = x-w*.5+w*(i+.5)/pleurs+R.uniform(-.05, .05)*w; l = H_*R.uniform(.12, .5)*(1 if i % 2 else .7); r_ = w*R.uniform(.075, .105); yy = y0+l
        F = lambda d, c: S([(px-r_*.55+d, y0-3, 1), (px+r_*.55+d, y0-3, 1), (px+r_*.5+d, yy-r_*2.6), (px+r_+d, yy), (px+d, yy+r_*1.15), (px-r_+d, yy), (px-r_*.5+d, yy-r_*2.6)], c)
        s += F(r_*.45, '#6e5220')+F(0, '#fff4d2' if l < H_*.3 else '#f3dc9c')+el(px-r_*.3, yy-r_*.1, r_*.26, r_*.42, '#ffffff')
    s += el(x, y0, w/2+1, w*.13, '#fffaf0')+el(x, y0+w*.02, w*.34, w*.07, J1)
    return s+flamme(x, y0-w*.02, h)
def cercueil(cx, cy, k, ouvert=0.):
    """Le cercueil, planches au brou de noix, sur deux chevalets en X."""
    s = ''
    for a in (-.66, .66):
        X = cx+a*k; s += tr(L((X-.2*k, cy+.10*k), (X+.16*k, cy-.62*k))+L((X+.2*k, cy+.10*k), (X-.16*k, cy-.62*k)), N, .07*k)+tr(L((X-.2*k-3, cy+.10*k), (X+.16*k-3, cy-.62*k)), J3, 3)
    l, y0, y1 = 1.03*k, cy-.62*k, cy-1.0*k
    s += D([(cx-l, y0-.05*k), (cx-l*.93, y0), (cx+l*.93, y0), (cx+l, y0-.05*k), (cx+l, y1+.02*k), (cx-l, y1+.02*k)], '#6b3d08')+D([(cx-l, y1+.12*k), (cx+l, y1+.12*k), (cx+l, y1+.02*k), (cx-l, y1+.02*k)], '#8f560b')+''.join(tr(f'M{cx+q*l*.55-.15*k:.0f} {y1+.2*k:.0f}q{.15*k:.0f} {.11*k:.0f} {.3*k:.0f} 0', J1, 6) for q in (-1, 0, 1))+tr(f'M{cx-l*.93:.0f} {y0-2:.0f}H{cx+l*.93:.0f}', '#2a1705', 5)
    if ouvert: s += D([(cx-l+4, y1+.02*k), (cx+l-2, y1+.02*k), (cx+l-2, y1-.17*k)], N)
    s += g(f'translate({cx-l:.1f} {y1+.02*k:.1f}) rotate({-ouvert})', D([(0, 0), (2*l, 0), (2*l-6, -.10*k), (6, -.10*k)], '#a3650c')+D([(6, -.10*k), (2*l-6, -.10*k), (2*l*.94, -.24*k), (2*l*.07, -.24*k)], J2)+tr(f'M6 {-.10*k:.1f}H{2*l-6:.1f}', J0, 3)+tr(f'M{l*.55:.0f} {-.17*k:.0f}H{l*1.35:.0f}M{l*1.1:.0f} {-.22*k:.0f}V{-.12*k:.0f}', J5, 5))
    return s
def p5():
    """La salle blanchie à la chaux, sous sa verrière. On va ouvrir le cercueil ; lui a déjà tourné le dos."""
    c = Cam(540, 415, 860, 2.35); s = salle(c)
    for x0, w0, x1, w1, o in ((-.9, .22, -1.0, .5, .12), (-.35, .2, -.2, .5, .13), (.2, .2, .55, .5, .13), (.8, .24, 1.45, .55, .12)): a, b = c(x0-w0, 4.4, 6.4), c(x0+w0, 4.4, 6.4); d, e = c(x1+w1, 0, 4.0), c(x1-w1, 0, 4.0); s += D([a, b, d, e], J0, o)
    for z in (6.9, 5.7, 4.6):
        for sg in (-1, 1):
            if sg < 0 and z > 5: continue
            x, y = c(sg*2.3, 0, z); s += chaise(x, y, c.k(z)*1.76/138, -sg, J5)
    zc = 5.0; k = c.k(zc); cx, cy = c(.36, 0, zc); hu = c.k(5.45)*1.76/138
    for x in (-.98, 1.98): a, b = c(x, 0, 5.4); q = c.k(5.4); s += tr(f'M{a:.0f} {b:.0f}V{b-.8*q:.0f}M{a-.14*q:.0f} {b:.0f}H{a+.14*q:.0f}', N, .06*q)+cierge(a, b-1.5*q, b-.78*q, .085*q, .15*q)
    for x, co, l in ((-.24, 'feutre', 1.), (.38, 'nu', 1.05), (1.0, 'feutre', .96)): a, b = c(x, 0, 5.45); s += au(a, b, hu*l, filet(_face(co, .9), J0, (-1.8, -1.2)))
    s += D([(cx-1.0*k, cy-.05*k), (cx+1.0*k, cy-.05*k), (cx+1.3*k, cy+.75*k), (cx-1.25*k, cy+.75*k)], B7, .86)+cercueil(cx, cy, k, 5.)
    a, b = c(1.62, 0, 4.95); h2 = c.k(4.95)*1.76/138
    def ouvreur(col=None):
        from scene import membre
        n_ = col or N; return _passant(MA.JOINT, 'beret', 0, 1.05, 1., 0)(col)+membre([(3, -104), (17, -89), (32, -84)], (5.4, 4.2, 3), n_)
    s += ombre_sol(a, b, 24, a+90, 60, .75, B7, b+190)+g(f'translate({a:.1f} {b:.1f}) scale({-h2:.4f} {h2:.4f})', filet(ouvreur, J0, (1.8, -1.2)))
    x, y = c(-1.36, 0, 4.25); km = c.k(4.25)*1.76/138
    s += D([(x-34, y-4), (x+40, y-4), (x-30, 1400), (x-250, 1400)], B7, .84)+g(f'translate({x:.1f} {y:.1f}) scale({-km:.4f} {km:.4f})', meursault_profil(MA.JOINT+.19, J0, d=(-1.9, -.9)))
    return s+poussiere(70, (200, 200, 900, 1200), J0, 12)
def _assis(c_=None):
    """Lui, assis, de profil : le même corps, le bassin à hauteur de siège ; une main sur la cuisse, l'autre porte la cigarette."""
    from scene import membre
    n, b, bo, col = c_ or N, c_ or CHEM, c_ or CHEMO, c_ or P; so = lambda x: S([(x-5, 0, 1), (x-5, -6), (x+3, -7), (x+13, -2.6), (x+13, 0, 1)], n)
    s = membre([(1, -50), (31, -49), (32, -6)], (7, 5.6, 3.4), n)+so(32)+membre([(3, -92), (6, -70), (24, -58)], (4.4, 3.4, 2.4), n)+membre([(0, -50), (27, -50), (26, -6)], (7.6, 6, 3.6), n)+so(26)
    s += S([(-6, -104.6), (1, -105.4), (7.4, -101), (9.6, -91), (8.4, -73), (9, -46, 1), (-9.6, -45, 1), (-10.6, -73), (-11.8, -91), (-10, -100.6)], b)+S([(-10, -100.6), (-11.8, -91), (-10.6, -73), (-9.6, -45, 1), (-3, -45, 1), (-4.6, -75), (-4, -95)], bo)
    s += g('translate(-1 9) rotate(3 0 -112)', S(TETE, n)+S([(-6.6, -113, 1), (-5.4, -118, 1), (0, -115), (4.6, -116.4, 1), (6.6, -111.6, 1), (0, -110.6)], col))
    return s+membre([(11, -84), (18, -79), (17.6, -106)], (3., 2.9, 1.9), n)+membre([(0, -95), (12, -84)], (5.4, 4.6), b)
def meursault_assis(lum=J0, d=(1.5, -.9)): return filet(_assis, lum, d)+tr('M17 -109.4L28 -110.6', '#fffaf0', 2.2)+el(28.6, -110.7, 1.7, 1.7, J2)
def volutes(x, y, h, larg, graine=3, c=B0):
    """La fumée : un ruban fin qui monte droit, puis s'enroule en s'élargissant."""
    s = ''
    for v, (dx, op) in enumerate(((0, .72), (9, .45), (-8, .32))):
        A_, B_ = [], []
        for i in range(61): u = i/60; q = x+dx*u*3+larg*u**1.5*math.sin(u*8.4+v*.7)+18*u*math.sin(u*19+v); e = (1.8+u**1.2*(24+8*v)*abs(math.sin(u*7.3+v*1.1+.7))+2*u)*min(1, (1-u)*5)**.7; A_.append((q-e, y-h*u)); B_.append((q+e, y-h*u))
        s += D(A_+B_[::-1], c, op)
    return s
def p6():
    """La veillée. La nuit est tombée au-dessus de la verrière ; assis près du cercueil, il fume, son café au lait sur la chaise d'à côté."""
    c = Cam(540, 420, 860, 2.05); Zf = 6.5; s = salle(c, Zf, 1, (812, 84)); zc = 4.15; k = c.k(zc); cx, cy = c(.86, 0, zc)
    s += D([(735, 128), (850, 196), (900, 1400), (250, 1400)], B1, .13)+D([(770, 148), (815, 176), (720, 1400), (430, 1400)], B0, .10)
    for x in (-.52, 2.05): a, b = c(x, 0, 4.7); q = c.k(4.7); s += tr(f'M{a:.0f} {b:.0f}V{b-.8*q:.0f}M{a-.15*q:.0f} {b:.0f}H{a+.15*q:.0f}', N, .06*q)+D([(a-.10*q, b-.80*q), (a+.10*q, b-.80*q), (a+.06*q, b-.74*q), (a-.06*q, b-.74*q)], J4)+cierge(a, b-1.62*q, b-.80*q, .10*q, .20*q, 2, 4)
    s += D([(cx-1.0*k, cy-.05*k), (cx+1.0*k, cy-.05*k), (cx+1.35*k, cy+.7*k), (cx-1.1*k, cy+.7*k)], B7, .8)+cercueil(cx, cy, k)
    x, y = c(-1.02, 0, 3.72); m = c.k(3.72)*1.76/138; x2, y2 = c(-.18, 0, 3.6); m2 = c.k(3.6)*1.76/138
    s += D([(x-30, y-6), (x+70, y-6), (x-60, 1400), (x-340, 1400)], B7, .7)+D([(x2-34, y2-4), (x2+34, y2-4), (x2-60, y2+230), (x2-210, y2+230)], B7, .6)
    s += chaise(x, y, m)+au(x, y, m, meursault_assis())
    # le café au lait : un bol blanc et son pot, sur la paille
    s += chaise(x2, y2, m2, -1)+au(x2, y2-47*m2, m2, S([(-3, -9, 1), (9, -9, 1), (7.6, -2.6), (5, 0, 1), (1, 0, 1), (-1.6, -2.6)], '#fffaf0')+S([(4.6, -9, 1), (9, -9, 1), (7.6, -2.6), (5, 0, 1), (3.4, 0, 1)], PO)+el(3, -9, 6, 1.3, '#c98f4a')+S([(-13.4, 0, 1), (-14, -9), (-11.4, -15, 1), (-7, -15, 1), (-4.8, -9), (-5.4, 0, 1)], B2)+tr('M-14 -12q-4.6 3 0 8', B2, 1.6)+D([(-11.8, -15), (-6.6, -15), (-9.2, -17.6)], B1))
    s += volutes(x2+3*m2, y2-57*m2, 120, 12, 5, P)+volutes(x+28.6*m, y-112*m, 520, 70, 3, '#dfe9f0')
    return s+poussiere(50, (200, 260, 900, 1200), J0, 14)
def p7():
    """Les cierges pleurent leur cire. Lui, non."""
    c = Cam(540, 420, 860, 2.05); s = salle(c, 5.6, 1); s += fond('#0d0703', .88)+halo(540, 392, 820, '#6b3f08', 7, .13)+halo(540, 392, 420, J4, 4, .10)
    y = 868; m = 2.02; x = 527
    s += D([(x-60, y+4), (x+110, y+4), (x+330, 1400), (x-300, 1400)], N, .8)
    s += tr(f'M540 {y-20}V700M500 {y-14}H580', N, 16)+cierge(540, 452, 760, 46, 132, 3, 8)
    for x_, y0, w, h, n, gr in ((330, 505, 44, 92, 3, 12), (750, 485, 44, 92, 3, 15)): s += tr(f'M{x_} {y+6}V770M{x_-34} {y+8}H{x_+34}', N, 13)+D([(x_-36, 772), (x_+36, 772), (x_+20, 790), (x_-20, 790)], J4)+cierge(x_, y0, 772, w, h, n, gr)
    s += chaise(x, y, m)+au(x, y, m, meursault_assis(J0, (1.3, -1.2)))
    # au premier plan, deux grands cierges : leurs larmes de cire roulent, grossissent, tombent
    for x_, y0, w, h, gr in ((112, 470, 128, 190, 21), (968, 540, 136, 200, 26)):
        s += cierge(x_, y0, 1420, w, h, 7, gr)
    for x_, y_, r_ in ((214, 800, 9), (866, 850, 9), (208, 1190, 11), (872, 1230, 11), (374, 700, 5), (706, 690, 5)): s += S([(x_, y_-r_*2.6, 1), (x_+r_*.8, y_-r_*.5), (x_+r_*.7, y_+r_*.7), (x_, y_+r_*1.1), (x_-r_*.7, y_+r_*.7), (x_-r_*.8, y_-r_*.5)], '#fff4d2')
    return s+poussiere(40, (250, 200, 830, 1200), J0, 17)

# ------------------------------------------------------------ 8 et 9 : la mer, dessous puis dessus
def _nageur(c_=None):
    """Lui, qui remonte vers la lumière, bras tendus, vu de dos. Caleçon bleu."""
    n, b = c_ or N, c_ or B3; s = ''
    s += S([(-11, -62, 1), (-1, -62, 1), (-2.6, -34), (-5.4, -8), (-6.6, 12, 1), (-10, 14, 1), (-10.4, -8), (-11.4, -36)], n)+S([(11, -62, 1), (1, -62, 1), (4, -36), (9.6, -12), (13.4, 7, 1), (10, 9.6, 1), (4.6, -9), (-.4, -34)], n)
    for z in (-1, 1): s += S([(z*7, -112), (z*14.6, -109), (z*15.6, -120), (z*11, -138), (z*5, -158), (z*2.4, -172), (z*.2, -173), (z*.4, -158), (z*4.6, -138), (z*8, -122)], n)
    s += S([(0, -113), (8, -114), (14.8, -109), (14, -98), (11, -82), (11.4, -58, 1), (-11.4, -58, 1), (-11, -82), (-14, -98), (-14.8, -109), (-8, -114)], n)+S([(-11.2, -70, 1), (11.2, -70, 1), (12, -47, 1), (1.4, -48, 1), (0, -54), (-1.4, -48, 1), (-12.4, -46, 1)], b)
    return s+S([(0, -138), (6, -136), (8.6, -129), (7.6, -120), (4, -114), (-4, -114), (-7.6, -120), (-8.6, -129), (-6, -136)], n)
def p8():
    """Sous l'eau. Le soleil traverse la surface ; il remonte vers une bouée."""
    R = random.Random(41); sx, sy = 540, 392; s = fond(B6)+halo(sx, sy, 1150, B4, 7, .20)+halo(sx, sy, 700, B3, 5, .26)+halo(sx, sy, 420, B2, 4, .30)+halo(sx, sy, 250, B1, 3, .32)
    # la surface vue d'en dessous : des écailles de lumière, serrées autour du soleil, larges sur les bords
    for i in range(520):
        q = 100+R.random()**.62*690; a = R.uniform(0, 2*math.pi); x, y = sx+q*math.cos(a)*1.05, sy+q*math.sin(a)*.66
        if y > 640 or y < -30: continue
        k = (8+q*.075)*R.uniform(.6, 1.3); f = q/690; col = R.choice((J0, J1, '#fffaf0') if f < .22 else (J1, B0, J2, B1) if f < .42 else (B1, B2, J3) if f < .66 else (B3, B2, B4))
        s += S([(x-k*1.5, y, 1), (x-k*.4, y-k*.30), (x+k*.6, y-k*.24), (x+k*1.6, y+k*.05, 1), (x+k*.5, y+k*.26), (x-k*.5, y+k*.22)], col, .85 if y < 480 else .5, 4)
    s += S([(sx+(88+3*math.sin(a*2.1))*math.cos(a*math.pi/12), sy+(86+3*math.sin(a*1.7+1))*math.sin(a*math.pi/12)) for a in range(24)], '#fffaf0')
    # les rais qui descendent
    for a, w0, x1, w1, o in ((-70, 14, -120, 60, .10), (-45, 16, 130, 70, .14), (-15, 14, 350, 60, .12), (12, 16, 560, 74, .15), (40, 14, 760, 56, .11), (62, 16, 960, 70, .13), (80, 12, 1190, 60, .09)): s += D([(sx+a-w0, sy+20), (sx+a+w0, sy+20), (x1+w1, 1400), (x1-w1, 1400)], J0, o)
    # la bouée et sa chaîne, les jambes de Marie
    bx, by = 802, 330; ch = [(bx+6+18*math.sin(i*.16), by+34+i*22) for i in range(42)]
    s += ''.join(el(f'{x:.0f}', f'{y:.0f}', *((4, 9) if i % 2 else (8, 9)), 'none', B7, 5) for i, (x, y) in enumerate(ch))
    s += S([(bx-142, by+2, 1), (bx+142, by+2, 1), (bx+120, by+34), (bx+60, by+52), (bx-60, by+52), (bx-120, by+34)], B7)
    s += el(bx, by, 146, 34, J1)+el(bx, by+5, 143, 34, B7)+el(bx, by+20, 112, 27, '#122746')+el(bx, by+30, 74, 16, B7)+el(bx+6, by+33, 16, 7, J4)
    # un banc de poissons, qui s'ouvre à son passage
    for i in range(46):
        a = R.uniform(0, 1); x = 130+a*300+R.gauss(0, 26); y = 610-a*150+R.gauss(0, 34); k = R.uniform(.7, 1.25); s += au(x, y, k, S([(-15, 0, 1), (-4, -5), (8, -3), (13, 0, 1), (8, 3), (-4, 5)], (B7, B5, J1)[i % 3])+D([(-13, 0), (-21, -6), (-20, 6)], (B7, B5, J1)[i % 3]), R.uniform(-34, -14))
    # lui, et ses bulles
    s += au(520, 800, 2.1, filet(_nageur, J0, (-1.4, -1.4)), 14)
    for i in range(38): u = R.random(); x = 505-u*150+R.gauss(0, 10+34*u); y = 830+u*330+R.gauss(0, 16); q = R.uniform(3, 11)*(1-.4*u); s += el(f'{x:.0f}', f'{y:.0f}', f'{q:.1f}', f'{q:.1f}', B1, op=.75)+el(f'{x-q*.3:.0f}', f'{y-q*.3:.0f}', f'{q*.35:.1f}', f'{q*.35:.1f}', '#fffaf0')
    # le fond : rochers et herbes noirs, qui cadrent
    for sg in (-1, 1):
        X = lambda x: 540+sg*(x-540)
        for t, pts in (('#0b2140', [(1120, 380, 1), (1010, 520), (1000, 700), (900, 850), (850, 1040), (700, 1180), (620, 1400, 1), (1120, 1400, 1)]), (B7, [(1120, 600, 1), (1060, 760), (960, 900), (950, 1060), (820, 1190), (760, 1400, 1), (1120, 1400, 1)]), (N, [(1120, 900, 1), (1050, 1010), (1030, 1150), (900, 1260), (860, 1400, 1), (1120, 1400, 1)])): s += S([(X(x), y+(40 if sg < 0 else 0), *q) for x, y, *q in pts], t)
        for i in range(34): x = R.uniform(640, 1100); y = 1400-(x-600)*.62+R.uniform(0, 120); h = R.uniform(70, 170); b = R.uniform(-30, 30); s += S([(X(x-7), y, 1), (X(x-9+b*.3), y-h*.5), (X(x+b), y-h, 1), (X(x+9+b*.3), y-h*.5), (X(x+7), y, 1)], (B7, N, '#0d2748', '#123a66')[i % 4])
    return s+poussiere(60, (150, 420, 950, 1250), B0, 19)
def marie_dos(robe=P, ombre=PO, lum=J0, bain=0):
    """Marie, de dos : chignon, robe claire à rayures ou maillot clair. Même repère que lui."""
    def f(c_=None):
        n, b, bo = c_ or N, c_ or robe, c_ or ombre; s = ''
        for z in (-1, 1): s += S([(z*6, -108), (z*11.6, -106.4), (z*14, -98), (z*14.6, -84), (z*15, -70), (z*13.4, -58), (z*11.4, -59), (z*11.6, -72), (z*10.6, -85), (z*8.4, -97)], n)
        s += S([(-3, -106, 1), (-2.8, -120, 1), (2.8, -120, 1), (3, -106, 1), (9, -108), (11.6, -103), (9, -92), (7.4, -82), (10.6, -68), (13, -54), (12, -46, 1), (-12, -46, 1), (-13, -54), (-10.6, -68), (-7.4, -82), (-9, -92), (-11.6, -103), (-9, -108)], n)
        corps = [(-9.4, -94, 1), (0, -90), (9.4, -94, 1), (7.4, -82), (10.8, -68), (13.2, -54), (12.2, -45, 1), (-12.2, -45, 1), (-13.2, -54), (-10.8, -68), (-7.4, -82)] if bain else [(-8, -107.6), (0, -103), (8, -107.6), (12.2, -102), (9.6, -92), (7.8, -82), (11, -68), (13.6, -54), (13.6, -45, 1), (-13.6, -45, 1), (-13.6, -54), (-11, -68), (-7.8, -82), (-9.6, -92), (-12.2, -102)]
        s += S(corps, b)+(clip(poly(lissage(corps, 8)), ''.join(D([(x, -112), (x+2.6, -112), (x+2.9, -40), (x, -40)], J2 if c_ is None else b) for x in range(-14, 15, 5))+D([(5, -112), (16, -112), (16, -40), (7, -40)], bo, .45)) if not bain else S([(4, -91), (9.4, -94, 1), (7.4, -82), (10.8, -68), (13.2, -54), (12.2, -45, 1), (6, -45, 1), (5, -70)], bo))
        if bain: s += tr('M-6 -92L-5 -107M6 -92L5 -107', b, 1.8)
        return s+S([(0, -136.6), (6, -134.8), (8.6, -128), (7.4, -119.6), (3.4, -115), (-3.4, -115), (-7.4, -119.6), (-8.6, -128), (-6, -134.8)], n)+S([(-6.4, -131), (-7.6, -138.4), (0, -144), (7.6, -138.4), (6.4, -131), (0, -128.6)], n)
    return filet(f, lum, (1.6, -.9))
def _buste(c_=None):
    """Lui au bain, de dos, torse nu, assis."""
    n = c_ or N; s = _meursault_dos(n); return s+(S([(-12, -64, 1), (12, -64, 1), (14.4, -48, 1), (-14.4, -48, 1)], c_ or B3))
DUO = ((492, 0), (594, 5)); SOL_DUO, K_DUO = 846, 2.0                       # leur place, la même au 9 et au 10 : le décor change autour d'eux
def p9():
    """Le port, vu de dessous l'établissement de bains. Sur la bouée, au milieu du soleil, ils sont deux."""
    R = random.Random(51); hy, sx = 520, 540; s = fond(J3)+halo(sx, 392, 700, J2, 6, .3)+halo(sx, 392, 360, J1, 5, .28)+halo(sx, 392, 190, J0, 3, .3)+nuage(330, 250, 250, J4, .7)+nuage(770, 190, 280, J4, .7)+nuage(700, 440, 220, J1, .8)+el(sx, 392, 88, 88, '#fffaf0')
    s += S([(-20, hy+2, 1), (120, hy-40), (250, hy-66), (360, hy-30), (450, hy+2, 1)], '#a86a10')+S([(690, hy+2, 1), (800, hy-24), (930, hy-52), (1100, hy-20, 1), (1100, hy+2, 1)], '#a86a10')+D([(-20, hy), (1100, hy), (1100, 1400), (-20, 1400)], B3)
    s += D([(560, hy+4), (900, hy-4), (900, hy+8), (560, hy+12)], B6)+D([(566, hy+6), (582, hy+6), (579, hy-46), (569, hy-46)], B6)+el(574, hy-50, 7, 7, J2)
    for x, k in ((300, 1.1), (404, .7), (836, .9)): s += au(x, hy+12, k, D([(-3, -10), (-3, -86), (34, -14)], P)+D([(-7, -12), (-7, -74), (-32, -12)], PO)+S([(-34, -8, 1), (38, -8, 1), (26, 5), (-24, 5)], B7))
    # l'eau : des lames, et le chemin du soleil jusqu'à nous
    for i in range(420):
        v = R.random()**1.4; y = hy+6+v*860; k = 10+110*v; x = R.uniform(-20, 1100); d = abs(x-sx)/(70+330*v); col = R.choice((J0, J1, '#fffaf0')) if d < .8 else R.choice((J2, B1, B2)) if d < 1.3 else R.choice((B4, B2, B4, B5)); s += S([(x-k, y, 1), (x-k*.3, y-k*.10), (x+k*.5, y-k*.07), (x+k, y, 1), (x+k*.3, y+k*.09), (x-k*.4, y+k*.07)], col, .9, 3)
    # la bouée, large, ronde, qui flotte ; leurs reflets
    by = SOL_DUO-46*K_DUO+6; s += S([(330, by+60), (420, by+40), (660, by+40), (752, by+60), (700, by+120), (610, by+190), (470, by+190), (380, by+120)], B6, .75)+''.join(D([(540-w, by+76+i*17), (540+w, by+76+i*17), (540+w*.8, by+82+i*17), (540-w*.8, by+82+i*17)], (J1, J0, B1)[i % 3]) for i, w in enumerate((150, 96, 130, 70, 104, 50)))
    s += D([(352, by), (728, by), (728, by+42), (352, by+42)], J4)+el(540, by+42, 188, 30, J4)+D([(352, by+14), (728, by+14), (728, by+28), (352, by+28)], B4)+S([(352, by+28, 1), (440, by+42), (540, by+46), (640, by+42), (728, by+28, 1), (728, by+14, 1), (640, by+28), (540, by+32), (440, by+28), (352, by+14, 1)], B4)+el(540, by, 188, 30, J2)+el(540, by-2, 164, 24, J1)
    s += D([(478, by+2), (520, by+2), (500, by+26), (440, by+22)], J5, .6)+D([(574, by+2), (616, by+2), (640, by+22), (590, by+27)], J5, .6)
    s += au(DUO[0][0], SOL_DUO, K_DUO, clip('M-40 -160H40V-46H-40Z', filet(_buste, J0, (-1.6, -.9))), 0)+au(DUO[1][0], SOL_DUO, K_DUO, clip('M-40 -160H40V-46H-40Z', marie_dos(P, PO, '#fffaf0', 1)), -DUO[1][1])
    # au-dessus et autour de nous : les pilotis des bains, et le jour entre les planches
    c = Cam(540, 500, 700, 1.6)
    s += D([(-20, -20), (1100, -20), (1100, 60), (830, 150), (250, 150), (-20, 60)], N)
    for i in range(12):
        z = 5.6*.80**i; a, b = c(-9, 4.1, z), c(9, 4.1, z*.86); s += D([(-20, a[1]), (1100, a[1]), (1100, b[1]), (-20, b[1])], ('#1b1108', '#120b06')[i % 2])+D([(-20, a[1]-1), (1100, a[1]-1), (1100, a[1]+max(2, 11/z)), (-20, a[1]+max(2, 11/z))], J2 if z > 1.6 else J4)
    for z, w in ((5.4, .15), (3.9, .16), (2.75, .17), (1.9, .19)):
        for sg in (-1, 1):
            t = teinte('#2a190b', N, min(1, (5.4-z)/2.6)); x, y0 = c(sg*2.08, 4.2, z); x, y1 = c(sg*2.08, -.05, z); q = w*c.k(z); yb = min(y1, 1400)
            s += D([(x-q, y0-20), (x+q, y0-20), (x+q*1.05, yb), (x-q*1.05, yb)], t)+D([(x-sg*q, y0-20), (x-sg*q*.66, y0-20), (x-sg*q*.7, yb), (x-sg*q*1.05, yb)], J2 if z > 3 else J3 if z > 2 else J4)+D([(x-sg*q*.66, y0-20), (x-sg*q*.3, y0-20), (x-sg*q*.34, yb), (x-sg*q*.7, yb)], J5, .7)
            s += tr(L((x, mix(y0, y1, .02)), (x-sg*.62*c.k(z), y0-4)), t, q*.9)
            for h in (.35, .7, 1.0): yy = c(0, h, z)[1]; s += D([(x-q*1.1, yy), (x+q*1.1, yy), (x+q*1.1, yy+q*.3), (x-q*1.1, yy+q*.3)], B7, .5)
            if y1 < 1300: s += ''.join(D([(x-q*(1.5-.12*i), y1+4+i*15*3/z), (x+q*(1.5-.12*i), y1+4+i*15*3/z), (x+q*1.1, y1+10+i*15*3/z), (x-q*1.1, y1+10+i*15*3/z)], B7, .8) for i in range(6))
    return s+poussiere(40, (250, 180, 830, 900), J0, 23)

# ------------------------------------------------------------ 10 : le cinéma
def p10():
    """La salle rit. À l'écran, un chien se sauve avec le chapeau d'un petit monsieur. Eux deux, au milieu, n'ont pas bougé."""
    R = random.Random(61); s = fond('#05070e'); x0, x1, y0, y1 = 236, 844, 150, 508
    # la scène : un cadre à l'italienne, des tentures, une frise
    s += D([(-20, 60), (1100, 60), (1100, 720), (-20, 720)], '#0a1428')+halo(540, 330, 640, B3, 6, .10, .8)
    for sg in (-1, 1):
        for i in range(9): a, b = 314+i*32, 314+(i+1)*32; X = lambda v: 540+sg*v; t = (B3, B4, B5)[i % 3]; t = teinte(t, B7, i*.095); s += S([(X(a), 96, 1), (X(b), 96, 1), (X(b+5), 330), (X(b), 580, 1), (X(a), 580, 1), (X(a+5), 330)], t)
        s += S([(540+sg*314, 96, 1), (540+sg*470, 96, 1), (540+sg*440, 230), (540+sg*330, 330)], B4)+tr(f'M{540+sg*470} 100Q{540+sg*448} 236 {540+sg*330} 332', J2, 6)
        for z, w, t in ((560, 60, '#1d1208'), (556, 12, J4)): s += D([(540+sg*(z-w), 40), (540+sg*z, 40), (540+sg*z, 640), (540+sg*(z-w), 640)], t)
    s += S([(-20, -20, 1), (1100, -20, 1), (1100, 120, 1), (820, 96), (540, 84), (260, 96), (-20, 120, 1)], '#160e07')+tr('M-20 116Q540 60 1100 116', J3, 6)+''.join(S([(30+i*92-46, 112-10*math.sin(math.pi*i/11), 1), (30+i*92+46, 112-10*math.sin(math.pi*i/11), 1), (30+i*92+34, 146-10*math.sin(math.pi*i/11)), (30+i*92, 160-10*math.sin(math.pi*i/11)), (30+i*92-34, 146-10*math.sin(math.pi*i/11))], (B3, B4)[i % 2])+el(30+i*92, 162-10*math.sin(math.pi*i/11), 5, 7, J2) for i in range(12))
    # l'écran
    s += D([(x0-16, y0-14), (x1+16, y0-14), (x1+16, y1+14), (x0-16, y1+14)], N); E = D([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], '#fff6dc')+halo(540, 300, 300, '#ffffff', 3, .3)
    for i, (x, w, h) in enumerate(((236, 96, 210), (340, 74, 150), (420, 100, 240), (640, 84, 170), (730, 114, 226))): E += D([(x, y1), (x, y1-h), (x+w, y1-h), (x+w, y1)], ('#ecdcae', '#e2cf9b')[i % 2])+D([(x-4, y1-h), (x+w+4, y1-h), (x+w+4, y1-h-9), (x-4, y1-h-9)], '#cdb67b')+''.join(D([(x+w*(.18+.38*a), y1-h+24+b*46), (x+w*(.40+.38*a), y1-h+24+b*46), (x+w*(.40+.38*a), y1-h+50+b*46), (x+w*(.18+.38*a), y1-h+50+b*46)], '#bda56a') for a in (0, 1) for b in range(int((h-70)/46)))
    E += D([(x0, y1-44), (x1, y1-44), (x1, y1), (x0, y1)], '#d9c491')+tr(f'M{x0} {y1-44}H{x1}', '#a88f52', 4)+tr(f'M596 {y1-44}V{y1-250}q0 -22 22 -22', N, 7)+D([(606, y1-272), (632, y1-272), (627, y1-240), (611, y1-240)], N)
    from scene import membre
    n = N; bon = membre([(-6, -52), (-30, -40), (-50, -58)], (9, 7, 4.6), n)+S([(-46, -66), (-56, -68), (-60, -52), (-52, -44), (-48, -54)], n)+membre([(4, -52), (30, -48), (34, -16)], (9, 7, 4.6), n)+S([(30, -18), (40, -18), (54, -10), (54, -6, 1), (30, -6, 1)], n)
    bon += S([(-22, -52), (-26, -84), (-12, -112), (12, -114), (27, -92), (24, -62), (8, -46), (-10, -45)], n)+S([(-20, -60), (-46, -66), (-60, -84), (-38, -86), (-22, -84)], n)+membre([(10, -106), (36, -104), (62, -116)], (6.4, 5, 3.6), n)+membre([(2, -106), (-22, -112), (-38, -134)], (6.4, 5, 3.6), n)+''.join(tr(f'M{64} {-117}l{12*math.cos(a):.0f} {12*math.sin(a):.0f}', n, 3) for a in (-.9, -.2, .5))
    bon += S([(0, -114, 1), (2, -140), (12, -150), (26, -146), (30, -134), (38, -129), (30, -124), (26, -114), (14, -110)], n)+tr('M10 -152q-6 -12 2 -18M16 -152q2 -12 10 -14', n, 2.6)
    E += au(420, y1-16, 1.36, bon, 4)+S([(376, y1-12), (430, y1-18), (480, y1-12), (430, y1-6)], '#a88f52')
    chien = S([(-44, -34), (-20, -40), (14, -38), (30, -48), (40, -58), (52, -58), (68, -46), (66, -40), (50, -38), (40, -26), (22, -18), (-16, -18), (-40, -22)], n)+D([(40, -56), (36, -74), (50, -60)], n)+tr('M-42 -32q-18 -8 -16 -26', n, 6)+membre([(-34, -26), (-52, -16), (-66, -20)], (6, 4, 3), n)+membre([(-28, -24), (-36, -10), (-52, -4)], (6, 4, 3), n)+membre([(24, -24), (46, -14), (62, -20)], (5.6, 4, 3), n)+membre([(18, -22), (32, -8), (48, -2)], (5.6, 4, 3), n)
    E += au(700, y1-22, 1.12, chien+g('translate(76 -40) rotate(24)', S([(-9, 0, 1), (-9, -22), (6, -29), (22, -22), (22, 0, 1)], n)+S([(-20, 0), (6, -5), (33, 0), (6, 6)], n)+tr('M-8 -5H21', J2, 5)))+S([(640, y1-14), (700, y1-20), (764, y1-14), (700, y1-9)], '#a88f52')
    s += clip(poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]), E)+tr(poly([(x0-7, y0-7), (x1+7, y0-7), (x1+7, y1+7), (x0-7, y1+7)]), J3, 4)
    # le faisceau du projecteur, au-dessus de nos têtes, et la lumière de l'écran sur les fauteuils
    s += D([(x0, y1+14), (x1, y1+14), (1010, 1400), (70, 1400)], J0, .07)
    # les rangs : ils rient, chacun penche à sa façon ; un filet de lumière sur chaque tête
    types = ('feutre', 'nu', 'beret', 'nu', 'feutre')
    def rang(y, k, n_, t, gr, trou=None):
        R = random.Random(gr); o = ''; pas = 1200/n_
        o += ''
        for i in range(n_+1):
            x = -60+i*pas+R.uniform(-.1, .1)*pas
            if trou and trou[0] < x < trou[1]: continue
            f = lambda c_, co=types[(i*3+gr) % 5]: (lambda q: q)(_face(co, .92)(c_ or t)); a = R.uniform(-9, 9); o += au(x, y+R.uniform(-5, 4)*k, k, g(f'rotate({a:.1f} 0 -60)', filet(f, (J1, J0, B1)[i % 3] if k < 2.4 else J3, (R.choice((-.9, .9)), -1.8))))
        # les dossiers, arrondis, qui descendent jusqu'en bas
        for i in range(n_+1): x = -60+(i)*pas; w = pas*.47; o += S([(x-w, 1400, 1), (x-w, y-66*k), (x-w*.6, y-76*k), (x+w*.6, y-76*k), (x+w, y-66*k), (x+w, 1400, 1)], teinte(t, B5, .55))+tr(f'M{x-w*.9:.0f} {y-68*k:.0f}Q{x-w*.8:.0f} {y-76*k:.0f} {x-w*.5:.0f} {y-76*k:.0f}H{x+w*.5:.0f}Q{x+w*.8:.0f} {y-76*k:.0f} {x+w*.9:.0f} {y-68*k:.0f}', teinte(t, J3, .55), max(2, 2.2*k))
        return o
    s += rang(650, .86, 21, '#0d1c38', 3)+rang(706, 1.15, 16, '#0b1830', 7)+rang(774, 1.52, 12, '#091428', 11)
    # leur rang : les mêmes places qu'au plan 9
    pas = 102; k = K_DUO; y = SOL_DUO; s += D([(-20, y-60*k), (1100, y-60*k), (1100, 1400), (-20, 1400)], '#070e1c')
    X = [DUO[0][0]+i*pas for i in range(-5, 7)]; R2 = random.Random(9)
    for i, x in enumerate(X):
        if i in (5, 6): continue
        co = types[(i*2+1) % 5]; s += au(x, y+R2.uniform(-6, 6), k, g(f'rotate({R2.uniform(-9, 9):.1f} 0 -60)', filet(lambda c_, co=co: _face(co, .92)(c_ or '#070d1a'), J2 if i % 2 else B1, (R2.choice((-.9, .9)), -1.7))))
    s += au(DUO[0][0], y, k, meursault_dos('#fffaf0'))+au(DUO[1][0], y, k, marie_dos(P, PO, '#fffaf0'), -DUO[1][1])
    for x in X: w = pas*.46; s += S([(x-w, 1400, 1), (x-w, y-58*k), (x-w*.6, y-67*k), (x+w*.6, y-67*k), (x+w, y-58*k), (x+w, 1400, 1)], '#0f2648')+S([(x-w, y-58*k), (x-w*.6, y-67*k), (x+w*.6, y-67*k), (x+w, y-58*k), (x+w*.6, y-62*k), (x-w*.6, y-62*k)], J4)
    s += rang(1128, 2.75, 7, '#05080f', 17)+rang(1420, 3.7, 5, N, 23)
    s += D([(500, -20), (580, -20), (x1-20, y0+10), (x0+20, y0+10)], J0, .16)
    return s+poussiere(60, (250, 100, 830, 760), J0, 29)
#SUITE
PL = {}
def principal():
    import cv2, inspect
    G_ = globals(); d = Path(sys.argv[1]); d.mkdir(parents=True, exist_ok=True)
    for n in (sys.argv[2:] or range(1, 11)): cv2.imwrite(str(d/f'p{n}.png'), cv2.cvtColor(rendu(G_[f'p{n}']()), cv2.COLOR_RGB2BGR))
if __name__ == '__main__': principal()
