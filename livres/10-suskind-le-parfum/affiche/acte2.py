"""Livre 10, plans 9 à 23 : la nuit, la cour, le parfumeur, la grotte, les vingt-cinq flacons, les filles, Grasse, l'arrestation."""
from plat import *
from base import _al
from cour import *

# ------------------------------------------------------------ 9, 10 : la nuit, par ses yeux. On marche dans une ruelle ; on ne voit que ce que les odeurs touchent
FO, OEIL = 900, 1.5
ZW, ZB = 9.4, 15.6                                                              # le passage couvert ; l'auvent, au fond de la cour
T_FIN = 27.7
def bloc(v, F, a, b, y0, y1, q, c, gr, pres_=6.):
    """Une pierre dans un plan F(u, y) → monde : contour cassé, une arête qui accroche la lumière, une qui la perd, des éclats. Aucune couleur vive : la même pierre, un peu plus claire ou plus sombre."""
    r = random.Random(gr); w = lambda k: r.uniform(-k, k); e = .035; P = [(a+w(.02), y0+e+w(.02)), (a+e+w(.02), y0+w(.015)), ((a+b)/2, y0+w(.02)), (b-e+w(.02), y0+w(.015)), (b+w(.02), y0+e+w(.02)), (b+w(.02), y1-e+w(.02)), (b-e, y1+w(.015)), ((a+b)/2, y1+w(.02)), (a+e, y1+w(.015)), (a+w(.02), y1-e+w(.02))]
    k = r.uniform(-.09, .07); co = teinte(c, PEAU if k > 0 else NN, abs(k)*1.5); W = [F(*t) for t in P]; z = max(v.z+.2, min(t[2] for t in W)); s = v.q(W, q('#170a0d', co)); d = z-v.z
    if d < pres_:
        s += v.q([F(P[9][0], P[9][1]), F(*P[8]), F(*P[7]), F(*P[6]), F(P[5][0], P[5][1]), F(P[6][0], P[6][1]-.018), F(P[7][0], P[7][1]-.018), F(P[8][0], P[8][1]-.018)], q('#221014', teinte(co, PEAU, .16)))+v.q([F(*P[0]), F(*P[1]), F(*P[2]), F(*P[3]), F(*P[4]), F(P[3][0], P[3][1]+.022), F(P[2][0], P[2][1]+.022), F(P[1][0], P[1][1]+.022)], q('#0c0506', teinte(co, NN, .45)))
        for m in range(int(7*(1-d/pres_))+2):                                  # les éclats, les trous, le grain
            x, y, t_ = r.uniform(a+.04, b-.04), r.uniform(y0+.04, y1-.04), r.uniform(.008, .026); s += v.q([F(x-t_*1.6, y), F(x-t_*.3, y+t_), F(x+t_*1.5, y+t_*.3), F(x+t_*.6, y-t_*.8)], q('#0e0608' if m % 3 else '#24131a', teinte(co, NN if m % 3 else PEAU, .34 if m % 3 else .20)))
        if r.random() < .3 and d < 4: x = r.uniform(a+.1, b-.1); L_ = [(x, y1), (x+w(.05), (y0*.35+y1*.65)), (x+w(.09), (y0*.7+y1*.3))]; s += v.q([F(*L_[0]), F(*L_[1]), F(*L_[2]), F(L_[1][0]+.012, L_[1][1])], q('#0a0405', teinte(co, NN, .6)))      # une fissure
    return s
def pierres(v, sg, z0, z1, q, c):
    """Une vieille façade : un enduit taché, tombé par plaques ; dessous, la pierre. Le bas est humide."""
    s = ''; x = sg*(LM-.012); F = lambda z, y: (x, y, z); r = random.Random(int(z0*10)+sg*7+50)
    for j in range(24):                                                        # les coulures de l'enduit
        z, y, l, h = r.uniform(z0, z1), r.uniform(1.2, 8), r.uniform(.05, .2), r.uniform(.5, 1.8)
        if z-v.z > .3: s += v.q([F(z, y), F(z+l, y+.05), F(z+l*.7, y-h*.7), F(z+l*.45, y-h), F(z+l*.2, y-h*.6)], q('#0f0609', teinte(c, NN, .22)))
    for j in range(20):
        z = z0+r.uniform(-.3, 0); y = .04+j*.33
        while z < z1:
            l = r.uniform(.40, .72); a, b = max(z0, z)+.015, min(z1, z+l)-.015; z += l; n = S(a*1.9+sg*1.3)+S(y*1.7+a*.6+sg)+.7*S(a*3.1-y*2.3)
            if b-a < .12 or b < v.z+.25 or a > 9.35 or (n < .35 and y > .9): continue
            s += bloc(v, F, a, b, y, y+.305, q, c, int(a*997+y*131)+sg)
    return s
def appareil(v, F, u0, u1, y0, y1, q, c, trou, gr):
    """Un mur tout en pierres, par assises. trou(u, y) : ce qu'il ne faut pas couvrir."""
    s = ''; r = random.Random(gr); y = y0
    while y < y1:
        u = u0-r.uniform(0, .4)
        while u < u1:
            l = r.uniform(.38, .66); a, b = max(u0, u)+.012, min(u1, u+l)-.012; u += l
            if b-a > .08 and not trou(a, b, y, y+.30): s += bloc(v, F, a, b, y, y+.30, q, c, gr+int(a*577+y*223))
        y += .325
    return s
@lru_cache(4)
def _paves(L_, z0, z1, gr, w=.33, d=.27):
    r = random.Random(gr); o = []
    n = max(1, round((z1-z0)/d)); d = (z1-z0)/n
    for j in range(n):
        x = -L_-r.uniform(0, w)
        while x < L_:
            l = w*r.uniform(.72, 1.3); a, b = max(-L_, x), min(L_, x+l); x += l
            if b-a > .08: z = z0+j*d; e = r.uniform(-.02, .02); o.append(((a+.014, z+.014), (a+.05, z+.012), (b-.05, z+.012+e*.3), (b-.014, z+.04), (b-.014+e*.4, z+d-.04), (b-.05, z+d-.012), (a+.05, z+d-.014), (a+.012, z+d-.05), r.random()))
    return o
def paves(v, L_, z0, z1, q, val, gr=1):
    """Le pavé, ancré au sol. val(x, z) → 0 sombre … 1 clair."""
    B = {}
    for *P, u in _paves(L_, z0, z1, gr):
        if P[4][1] < v.z+.55: continue
        c = q(val((P[0][0]+P[3][0])/2, P[0][1])+.16*(u-.5)); near = P[0][1] < v.z+4.5; pts = [v(x, 0, max(z, v.z+.5)) for x, z in (P if near else (P[0], P[3], P[4], P[7]))]; B.setdefault(c, []).append(poly(pts))
    return ''.join(p(''.join(d), c) for c, d in B.items())
PAL = ('#0d0406', '#17070b', '#240a10', '#341016', '#47151a', '#5c1d20', '#743029', '#8f4638', '#a85c4a')
def ton(k): return PAL[max(0, min(8, int(k*9)))]
def jour_sol(x, z): return .17+.10*(1-min(1, abs(x)/1.6))+.72*math.exp(-((z-15.1)/2.9)**2-((x-.2)/2.2)**2)-(.10 if abs(x) < .16 and z < 9.4 else 0)      # une seule lumière pour tout le chemin : la bougie, au bout
def zc(t): return -1.0+MA.distance(t, 19.6, T_FIN, ZB-FO/780+1.0, .5, 2.6)
class Vue:
    """Une perspective à un seul point de fuite, droite et nette. x : mètres depuis l'axe ; y : hauteur ; z : profondeur."""
    def __init__(s, t):
        a = 1-rampe(25.4, 27.2, t); b = 2*PI*.95*(t-20.4); s.z = zc(t); s.x = .035*S(b)*a; s.y = OEIL+.03*abs(S(b))*a-.05*(1-a); s.hy = mix(610, 485, douce(23.8, T_FIN, t))
    def __call__(s, x, y, z): d = max(.04, z-s.z); return 540+FO*(x-s.x)/d, s.hy+FO*(s.y-y)/d
    def q(s, P, c, **k):
        """Une face ; coupée au plan de l'œil."""
        n = s.z+.16; o = []
        for i in range(len(P)):
            a, b = P[i], P[(i+1) % len(P)]
            if a[2] >= n: o.append(a)
            if (a[2] >= n) != (b[2] >= n): f = (n-a[2])/(b[2]-a[2]); o.append(tuple(a[m]+(b[m]-a[m])*f for m in range(3)))
        return p(poly([s(*u) for u in o]), c, **k) if len(o) > 2 else ''
LM = 1.62                                                                      # la demi-largeur de la ruelle
def ruelle(v, k):
    """k : 0 la nuit, 1 ce que l'odeur éclaire."""
    q = lambda a, b: teinte(a, b, k); s = ''; H = 11
    s += v.q([(-LM, 0, v.z), (LM, 0, v.z), (LM, 0, ZW), (-LM, 0, ZW)], q('#12060a', '#5c1a1e'))
    s = v.q([(-LM, 0, v.z), (LM, 0, v.z), (LM, 0, ZW), (-LM, 0, ZW)], '#070203')+paves(v, LM, -1.2, ZW, ton, lambda x, z: jour_sol(x, z)+.30*max(0, k-.25), 5)
    for sg in (-1, 1):
        x = sg*LM; f = lambda z0, z1, y0, y1, dx=0: [(x-sg*dx, y0, z0), (x-sg*dx, y0, z1), (x-sg*dx, y1, z1), (x-sg*dx, y1, z0)]
        for n, (z0, z1, c) in enumerate(((-2, 1.7, '#4a141a'), (1.7, 5.1, '#6b1f22'), (5.1, 7.4, '#4f161b'), (7.4, ZW, '#7a2729')) if sg < 0 else ((-2, .6, '#5c1a1e'), (.6, 3.6, '#43121a'), (3.6, 6.6, '#6e2124'), (6.6, ZW, '#54181c'))):
            if z1 < v.z: continue
            s += v.q(f(z0, z1, 0, H), q(('#13060a', '#17080c')[n % 2], c))+pierres(v, sg, z0, z1, q, c)+v.q(f(z0, z1, 0, .42), q('#0e0407', teinte(c, NN, .4)))+v.q(f(z0, z1, .42, .48), q('#1f0b10', teinte(c, PEAU, .22)))
            for y in (2.75, 5.3, 7.9): s += v.q(f(z0, z1, y, y+.09), q('#1f0b10', teinte(c, PEAU, .18)))
            if z1 < ZW-.1: s += ''.join(bloc(v, lambda z, y: (x-sg*.02, y, z), z1-(.30 if m % 2 else .19), z1+(.17 if m % 2 else .28), .02+m*.40, .40+m*.40, q, teinte(c, PEAU, .10), 900+m+int(z1*10)+sg) for m in range(20))
            m = int((z1-z0)/1.25)
            for i in range(m):
                a = z0+(z1-z0)*(i+.5)/m
                for j, y in enumerate((.75, 3.25, 5.8, 8.4)):
                    if j == 0 and (i+n) % 2: continue
                    h = 1.25 if j else 1.1; w = .36; s += v.q(f(a-w-.07, a+w+.07, y-.08, y+h+.08), q('#200c11', teinte(c, PEAU, .26)))+v.q(f(a-w, a+w, y, y+h), q('#080304', '#1c070a'))+v.q(f(a-.02, a+.02, y, y+h), q('#17080c', teinte(c, PEAU, .10)))+v.q(f(a-w, a+w, y+h*.6, y+h*.6+.04), q('#17080c', teinte(c, PEAU, .10)))
                    if j and (i+j+n) % 3 == 0: s += ''.join(v.q(f(a+u, a+u+w*.92, y-.02, y+h+.02, .05), q('#1a090d', '#3a0f14')) for u in (-2*w, w*1.08))
        for z, w in (((3.1, .5), (6.3, .48)) if sg < 0 else ((1.9, .48), (5.0, .52))):      # les portes, avec leur marche
            s += v.q(f(z-w-.1, z+w+.1, 0, 2.3), q('#200c11', RM))+v.q(f(z-w, z+w, 0, 2.2), q('#0a0305', '#3a0f14'))+''.join(v.q(f(z-w+i*w*.5, z-w+i*w*.5+.03, .05, 2.15), q('#050102', NN)) for i in (1, 2, 3))
            s += v.q([(x, .16, z-w-.15), (x-sg*.3, .16, z-w-.15), (x-sg*.3, .16, z+w+.15), (x, .16, z+w+.15)], q('#1a090d', RD))+v.q([(x-sg*.3, 0, z-w-.15), (x-sg*.3, 0, z+w+.15), (x-sg*.3, .16, z+w+.15), (x-sg*.3, .16, z-w-.15)], q('#0d0406', BOR))
    return s
def arcade(v, z, k, h=3.5, ep=.45):
    """Un arc jeté d'un mur à l'autre."""
    if z-v.z < .2: return ''
    q = lambda a, b: teinte(a, b, k); r = LM-.12; A_ = [(-r*C(PI*i/24), h-r*.62+r*.62*S(PI*i/24)) for i in range(25)]; s = ''
    s += ''.join(v.q([(*A_[i], z), (*A_[i+1], z), (*A_[i+1], z+ep), (*A_[i], z+ep)], q('#0d0406', teinte('#3a0f14', '#8a3230', abs(i-12)/12))) for i in range(24))
    X = [v(-LM, h-r*.62, z)]+[v(a, b, z) for a, b in A_]+[v(LM, h-r*.62, z), v(LM, h+1.5, z), v(-LM, h+1.5, z)]; s += p(poly(X), q('#180a0e', '#7a2729'))
    F = lambda x, y: (x, y, z); co = '#7a2729'; pt = lambda a, k: (-r*k*C(a), h-r*.62+r*(.62 if k < 1.05 else .62*k*1.04)*S(a))
    for i in range(15):                                                        # les claveaux
        a0, a1 = PI*(i+.05)/15, PI*(i+.95)/15; P = [pt(a0, 1.01), pt((a0+a1)/2, 1.01), pt(a1, 1.01), pt(a1, 1.17), pt((a0+a1)/2, 1.19), pt(a0, 1.17)]; cc = teinte(co, PEAU, .13+.05*_al(61, i)); s += p(poly([v(a, b, z) for a, b in P]), q('#200e12', cc))+p(poly([v(a, b, z) for a, b in (P[3], P[4], P[5], (P[5][0]*.99, P[5][1]-.02), (P[4][0]*.99, P[4][1]-.022), (P[3][0]*.99, P[3][1]-.02))]), q('#2a1519', teinte(cc, PEAU, .22)))
        for m in range(4): a = mix(a0, a1, .5+.4*_al(62, i*4+m)); kk = 1.09+.06*_al(63, i*4+m); X_, Y_ = pt(a, kk); s += v.q([(X_-.02, Y_, z), (X_, Y_+.014, z), (X_+.022, Y_, z), (X_, Y_-.012, z)], q('#10060a', teinte(cc, NN, .35)))
    s += appareil(v, F, -LM, LM, h+.12, h+1.4, q, co, lambda a, b, y0, y1: False, 40+int(z))
    return s+''.join(v.q([(-LM, y, z), (LM, y, z), (LM, y+.06, z), (-LM, y+.06, z)], q('#200c11', RD)) for y in (h+.55, h+1.44))
def passage(v, k):
    """Le mur du fond, et le porche bas qui mène à la cour."""
    q = lambda a, b: teinte(a, b, k); r, h = .82, 2.25; z = ZW; A_ = [(-r, 0)]+[(-r*C(PI*i/24), h-r+r*S(PI*i/24)) for i in range(25)]+[(r, 0)]; s = ''
    if z-v.z > .16:
        s = f'<path d="{poly([v(-9, 0, z), v(-9, 14, z), v(9, 14, z), v(9, 0, z)])}{poly([v(a, b, z) for a, b in A_])}" fill="{q("#14070b", "#5c1a1e")}" fill-rule="evenodd"/>'
        s += appareil(v, lambda x, y: (x, y, z), -LM, LM, .02, 7.4, q, '#5c1a1e', lambda a, b, y0, y1: (y0 < 2.62 and b > -1.0 and a < 1.0), 70)
        for a, b in ((-1.1, 3.1), (.45, 3.1), (-1.1, 5.7), (.45, 5.7)): s += v.q([(a-.06, b-.08, z), (a+.71, b-.08, z), (a+.71, b+1.28, z), (a-.06, b+1.28, z)], q('#200c11', RM))+v.q([(a, b, z), (a+.65, b, z), (a+.65, b+1.2, z), (a, b+1.2, z)], q('#080304', '#1c070a'))
        for i in range(len(A_)-1): (a0, b0), (a1, b1) = A_[i], A_[i+1]; e = 1.16; s += p(poly([v(a0, b0, z), v(a1, b1, z), v(a1*e, (b1-h+r)*e+h-r if b1 > h-r else b1, z), v(a0*e, (b0-h+r)*e+h-r if b0 > h-r else b0, z)]), q('#200c11', RD if i % 2 else '#a8584b'))
    B_ = [(-r, y) for y in np.linspace(0, h-r, 5)]+[(-r*C(a), h-r+r*S(a)) for a in np.linspace(0, PI, 12)[1:-1]]+[(r, y) for y in np.linspace(h-r, 0, 5)]; i_ = ''.join(v.q([(*B_[i], z), (*B_[i+1], z), (*B_[i+1], z+1.5), (*B_[i], z+1.5)], '#240a10') for i in range(len(B_)-1))
    for i in range(len(B_)-1):                                                 # sous l'arche : les mêmes pierres que dehors, rang par rang
        (x0, y0), (x1, y1) = B_[i], B_[i+1]; F = lambda u, w: (mix(x0, x1, w), mix(y0, y1, w), z+u); co = teinte('#33101a', '#5c1d20', .20+.80*(abs(i-(len(B_)-2)/2)/((len(B_)-2)/2))**1.2); u = -.2 if i % 2 else 0
        while u < 1.5:
            a, b = max(0, u)+.004, min(1.5, u+.52)-.004; u += .52
            if b-a > .06 and z+b > v.z+.2: s_ = bloc(v, lambda q_, w: F(q_, .02+.96*w), a, b, 0, 1, lambda m, n: n, co, 500+i*7+int(a*9), 3.); i_ += s_
    i_ += v.q([(-r, 0, z), (r, 0, z), (r, 0, z+1.5), (-r, 0, z+1.5)], '#070203')+paves(v, r-.01, z, z+1.5, ton, jour_sol, 5)
    return s, i_, [v(a, b, z+1.5) for a, b in A_] if z+1.5-v.z > .16 else None
@lru_cache(1)
def puits():
    """La margelle est un vrai cylindre : les rangs suivent la courbe (plus ronde en bas, on la voit d'en haut), les pierres se serrent vers les bords, la lumière de la bougie vient de droite et tourne autour."""
    ry = lambda h: 13+15*(75-h)/75; pt = lambda a, h, r=52: (r*S(a), -h+ry(h)*r/52*C(a)); jour = lambda a: max(0, C(a-.62))**1.5; r = random.Random(7)
    arc = lambda h, a, b, r_=52, n=8: [pt(a+(b-a)*i/n, h, r_) for i in range(n+1)]; H2 = PI/2
    s = el(5, 6, 74, 33, NN, op=.55)+p(poly(arc(0, -H2, H2, n=30)+arc(72, H2, -H2, n=30)), '#1c070b')
    for j in range(5):
        h0, h1 = j*13.2+1, j*13.2+12.6; a = -H2-(.24 if j % 2 else 0)
        while a < H2:
            b = a+.46+r.uniform(-.06, .06); u, q = max(-H2, a)+.022, min(H2, b)-.022; a = b
            if q-u < .05: continue
            for m in range(4):                                                 # quatre pans par pierre : le ton tourne avec le mur
                x0, x1 = mix(u, q, m/4), mix(u, q, (m+1)/4); k = jour((x0+x1)/2); s += p(poly(arc(h0, x0, x1+.012, n=2)+arc(h1, x1+.012, x0, n=2)), teinte(teinte('#24090e', '#5c1a1e', min(1, 2*k)), '#a8584b', max(0, 2*k-1)*.85+r.uniform(-.03, .03) if k > .5 else 0))
            k = jour((u+q)/2); s += p(poly(arc(h1, u, q, n=4)+arc(h1-1.5, q, u, n=4)), teinte('#33101a', '#c4705c', .8*k))
    rl = lambda h, k_=30: arc(h, -H2, H2, 59, k_)                                # la margelle : un anneau de pierre épais, qui dépasse
    for m in range(9): a, b = -H2+PI*m/9, -H2+PI*(m+1)/9; k = jour((a+b)/2); s += p(poly(arc(68, a+.012, b-.012, 59)+arc(78, b-.012, a+.012, 59)), teinte(teinte('#2a0b10', '#6b1f22', min(1, 2*k)), '#b9705f', max(0, 2*k-1)))
    s += el(0, -78, 59, ry(78)*59/52, '#7a3b30')
    for m in range(16): a, b = 2*PI*m/16+.02, 2*PI*(m+1)/16-.02; f = lambda q, R_: (R_*S(q), -78+ry(78)*R_/52*C(q)); s += p(poly([f(mix(a, b, i/4), 58) for i in range(5)]+[f(mix(b, a, i/4), 44) for i in range(5)]), teinte('#8a4a40', '#c4806c', .5+.5*C((a+b)/2-1.2)))
    tr_ = lambda: rond(0, 0, 1); O = poly([(43*S(q), -78+ry(78)*43/52*C(q)) for q in np.linspace(0, 2*PI, 48)]); s += p(O, NN)+clip(O, ''.join(p(poly([(43*S(q), -78+ry(78)*43/52*C(q)+d) for q in np.linspace(PI*.55, PI*1.45, 24)]+[(43*S(q), -78+ry(78)*43/52*C(q)+d+4) for q in np.linspace(PI*1.45, PI*.55, 24)]), c) for d, c in ((0, '#5c1a1e'), (4.6, '#3a0f14'), (9.2, '#24090e'))))
    s += R(-55, -200, 8, 122, '#240a0f')+R(-49, -200, 2, 122, '#5c1a1e')+R(47, -200, 8, 122, '#33101a')+R(53, -200, 2, 122, '#8a4a40')+R(-50, -176, 100, 6, '#33101a')+el(0, -173, 9, 9, '#5c1a1e')+el(0, -173, 3, 3, NN)
    return s+tr('M0 -166V-122', '#a8584b', 1.6)+p('M-10 -122H10L7.5 -100Q0 -97 -7.5 -100Z', '#5c1a1e')+p('M3 -122H10L7.5 -100L4 -99Z', '#a8584b')+el(0, -122, 10, 2.6, '#33101a')
def cour_vue(v, t):
    """La cour : on la voit d'abord entière, avec ses murs, son puits, son lierre ; au fond, l'auvent, la bougie, elle."""
    z0, z1, L_ = ZW+1.5, ZB+.35, 2.7; s = R(-10, -10, 1100, 1400, '#1c070d'); et = random.Random(4)
    s += ''.join(el(540+et.uniform(-1, 1)*620, et.uniform(-40, 420), 2.2, 2.2, RD) for _ in range(26))
    s += v.q([(-L_, 0, v.z), (L_, 0, v.z), (L_, 0, z1), (-L_, 0, z1)], '#070203')+paves(v, L_, z0, ZB+.2, ton, jour_sol, 5)
    e = FO/((ZB-v.z)*780); X, Y = v(0, 1616/780, ZB); f = g(f'translate({X:.2f} {Y:.2f}) scale({e:.5f}) translate(-540 0)', clip('M-1580 -2700H2660V1640H-1580Z', cour(t)+elle(t)+chevelure(t)))
    s += f                                                                     # le mur du fond d'abord : le puits et les murs de côté sont devant lui
    for sg in (-1, 1):
        x = sg*L_; s += v.q([(x, 0, z0), (x, 0, z1), (x, 5.6, z1), (x, 5.6, z0)], '#2a0b10' if sg < 0 else '#33101a')+''.join(bloc(v, lambda z, y: (x-sg*.01, y, z), z0+i*.60+(.3 if j % 2 else 0), z0+i*.60+.58+(.3 if j % 2 else 0), .04+j*.36, .37+j*.36, lambda m, n: n, '#33101a', 700+i*31+j+sg, 5.) for j in range(15) for i in range(8) if S(i*1.3+sg)+S(j*.9+i*.7) > -.3)+''.join(v.q([(x, y, z), (x, y, z+.8), (x, y+1.2, z+.8), (x, y+1.2, z)], '#0d0406') for y in (.9, 3.2) for z in (12.0, 13.9))
        for j in range(70):                                                    # le lierre : des feuilles, serrées en haut, qui pendent
            z = 11.7+3.2*(.5+.5*_al(5, j+90*sg)); y = 5.5-2.6*(.5+.5*_al(6, j+90*sg))**1.8*(.5+.5*S(z*2.6+sg)); d_ = z-v.z
            if d_ > .5: X, Y = v(x-sg*.05, y, z); r_ = .10*FO/d_*(.8+.4*abs(_al(7, j))); s += p(forme([(X, Y-r_, 1), (X+r_*.8, Y-r_*.3), (X+r_*.5, Y+r_*.5), (X, Y+r_, 1), (X-r_*.5, Y+r_*.5), (X-r_*.8, Y-r_*.3)], 3), ('#4a1016', '#3a0d13', '#5c1a1e')[j % 3])
    if 13.2-v.z > .3:                                                           # le puits : une margelle de pierres, une poulie, un toit de planches
        e = FO/(13.2-v.z); X, Y = v(-1.80, 0, 13.2); P = lambda s_: g(f'translate({X:.2f} {Y:.2f}) scale({e/100:.5f})', s_); w = puits()
        w += pg((-76, -194), (0, -252), (76, -194), c='#1c070b')+pg((0, -252), (76, -194), (62, -194), (0, -240), c='#5c1a1e')+''.join(tr(f'M{x} -196L{x*.35:.0f} {-232+abs(x)*.05:.0f}', '#3a0f14', 2) for x in (-50, -28, 28, 50)); s += P(w)
    return s
ODEURS = [([(-LM, 3.9, 6.2), (-1.1, 3.4, 5.7), (-.7, 2.4, 4.8), (-1.15, 1.7, 3.7), (-.7, 2.3, 2.6), (-1.1, 2.9, 1.2), (-.9, 3.2, 0)], .34, (PEAU, RV, CREME), 20.6, 2),
          ([(LM, 1.1, 7.6), (1.05, 1.5, 7.0), (.7, 2.5, 6.0), (1.15, 2.9, 4.8), (.8, 2.0, 3.5), (1.2, 1.5, 2.2)], .32, (RD, RM, PEAU), 21.0, 3),
          ([(-LM, 1.2, 8.8), (-.95, 1.6, 8.2), (-.45, 2.8, 7.2), (-1.05, 3.2, 6.0), (-.7, 2.3, 4.6), (-1.0, 1.7, 3.4)], .30, (CREME, PEAU, IVO), 21.5, 4),
          ([(LM, 4.0, 9.2), (.95, 3.6, 8.7), (.55, 2.7, 7.9), (1.05, 2.0, 6.9), (.6, 2.4, 5.6)], .30, (RV, RD, CREME), 22.0, 5)]
def trace(v, pts, a, b, devant=.42):
    """Une odeur dans la rue → (ligne à l'écran, largeurs). Coupée devant l'œil."""
    q = np.array(pts, float); q = np.c_[[spline(q[:, [0, 1]]*100, 140)[:, 0]/100]].T if 0 else _s3(tuple(pts)); n = len(q); q = q[int(a*(n-1)):max(int(b*(n-1)), int(a*(n-1))+2)+1]; lim = v.z+devant; ok = q[:, 2] > lim
    if ok.sum() < 6: return None
    i = np.where(ok)[0]; q = q[i[0]:i[-1]+1]; P = np.array([v(*u) for u in q]); k = FO/np.maximum(.42, q[:, 2]-v.z); return regulier(P, 110), np.interp(np.linspace(0, 1, 110), np.linspace(0, 1, len(k)), k)
@lru_cache(32)
def _s3(pts):
    a = np.array(pts, float); q = np.r_[[2*a[0]-a[1]], a, [2*a[-1]-a[-2]]]; o = []
    for i in range(1, len(q)-2):
        for h in np.linspace(0, 1, 26, endpoint=False): o.append(.5*((2*q[i])+(-q[i-1]+q[i+1])*h+(2*q[i-1]-5*q[i]+4*q[i+1]-q[i+2])*h*h+(-q[i-1]+3*q[i]-3*q[i+1]+q[i+2])*h**3))
    return np.array(o)
def scene_rue(t):
    v = Vue(t); ap = 1; s = R(0, 0, 1080, 1360, NN)+v.q([(-LM, 11, v.z), (LM, 11, v.z), (LM, 11, ZW), (-LM, 11, ZW)], '#12060a'); mk = []; F = ''
    m0, i0, trou = passage(v, .12)
    if trou or ZW+1.5-v.z <= .16:
        c = cour_vue(v, t); s += clip(poly(trou), c) if trou else c
    dedans = i0 if ZW+1.5-v.z > .16 else ''
    if ZW-v.z > -.2 or dedans: s += (dedans+m0 if ZW-v.z > .16 else dedans)
    # les odeurs : où elles passent, on voit
    pal = rampe(23.0, 24.0, t)
    for pts, w, col, t0, gr in ODEURS:
        a = rampe(t0-.25, t0+1.0, t); r = trace(v, pts, 0, a) if a > .10 else None
        if r is None: continue
        P, k = r; F += fum(P, w*k, t, col, n=7, op=(1-pal)*rampe(.10, .38, a), gr=gr, a=9, bouts=(.12, .05)); mk += [(P[i][0], P[i][1], 1.05*k[i], (1-.8*pal)*a*rampe(.10, .40, a)) for i in range(0, 110, 12)]
    RG = [(-.10, .97, ZB), (-.13, .62, ZB-.3), (-.06, .22, ZB-.7), (.24, .07, ZB-1.5), (-.30, .07, ZB-2.6), (.26, .08, ZB-3.9), (-.28, .10, ZB-5.4), (.24, .12, ZB-7.0), (-.22, .15, ZB-8.8)]; a = rampe(22.3, 24.0, t)
    rg = ''
    if a > .02:
        r = trace(v, RG, 0, a, 1.25); k_ = douce(25.7, 27.5, t); e = FO/((ZB-v.z)*780); X, Y = v(0, 1616/780, ZB); Q, w_ = queue(t); Q = np.c_[X+(Q[:, 0]-540)*e, Y+Q[:, 1]*e]; Q = regulier(Q, 110)
        if r is not None: P, k = r; mk += [(P[i][0], P[i][1], 1.0*k[i], a) for i in range(0, 110, 10) if k[i] > FO/7]; P, W_ = mix(P, Q, k_), mix(np.minimum(.15*k, 70), np.linspace(120, 90, 110)*e, k_)
        else: P, W_ = Q, np.linspace(120, 90, 110)*e
        rg = fum(P, W_, t, gr=7, a=mix(9, 10, k_), bouts=(mix(.1, .8, k_), .05))
    if ZW-v.z > .16:
        amb = .25
        s += ruelle(v, amb)+''.join(arcade(v, z, amb) for z in (7.7, 4.3))
        _n[0] += 1; id_ = f'mk{_n[0]}'; lit = m0*0+passage(v, .95)[0]+ruelle(v, .95)+''.join(arcade(v, z, .95) for z in (7.7, 4.3))
        s += f'<radialGradient id="gm"><stop offset="0" stop-color="#fff" stop-opacity=".62"/><stop offset=".45" stop-color="#fff" stop-opacity=".30"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient><mask id="{id_}" maskUnits="userSpaceOnUse" x="0" y="0" width="1080" height="1360">'+''.join(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r_:.1f}" ry="{r_:.1f}" fill="url(#gm)" fill-opacity="{o:.3f}"/>' for x, y, r_, o in mk)+f'</mask><g mask="url(#{id_})">{lit}</g>'
        if trou: s += clip(poly(trou), c)
    s += F+rg
    return s+(R(0, 0, 1080, 1360, NN, op=1-ap) if ap < 1 else '')
_n = [0]


# ------------------------------------------------------------ 11 à 13 : la cour ; il est derrière elle ; la bougie soufflée ; le parfum s'efface avec elle
def scene_cour(t):
    if t < 30.42:
        Q, w = queue(t); n = rampe(29.7, 30.36, t); s = cour(t)+elle(t)+chevelure(t)+fum(regulier(Q, 110), np.linspace(120, 90, 110), t, gr=7, bouts=(.8, .05))
        return s+(noir(n)+lueur(BX, BY-40, mix(640, 250, n), .8*n)+bougie(t) if n > 0 else '')
    return boutique(t)
def chandelle(t):
    """La même bougie du plan 11 au plan 14 : elle ne bouge pas d'un pixel."""
    v = rampe(30.62, 30.80, t); k = 1-rampe(30.74, 30.90, t); br = rampe(30.80, 30.92, t)*(1-rampe(31.6, 32.6, t)); return v, k, br


# ------------------------------------------------------------ 13 → 14 : la même bougie, éteinte, sur le comptoir du parfumeur
XF, YF, RF = 540, 520, 250                                                      # l'ouverture : la fenêtre, puis la grotte, puis le flacon
def arc_fen(n=80): return contour([(XF-190+0*i, 880) for i in (0,)]+[(XF-190, 880-i*20) for i in range(1, 20)]+[(XF-190*C(a), 480-190*S(a)) for a in np.linspace(0, PI, 40)]+[(XF+190, 500+i*20) for i in range(20)], n)
def bocal(x, y, k, i, c, c2, c3):
    f = i % 5
    if f == 0: s = R(-26, -86, 52, 86, c)+R(-14, -108, 28, 24, c)+R(-19, -116, 38, 10, c3)+R(-26, -58, 52, 30, c2)
    elif f == 1: s = el(0, -36, 36, 36, c)+R(-11, -96, 22, 40, c)+R(-16, -104, 32, 9, c3)+el(-12, -46, 6, 10, c2)
    elif f == 2: s = p('M-34 0L-13 -70V-104H13V-70L34 0Z', c)+R(-18, -112, 36, 9, c3)+p('M-34 0L-25 -30H25L34 0Z', c2)
    elif f == 3: s = R(-34, -62, 68, 62, c)+R(-38, -72, 76, 12, c3)+R(-34, -44, 68, 22, c2)
    else: s = R(-15, -120, 30, 120, c)+R(-19, -128, 38, 9, c3)+R(-15, -76, 30, 34, c2)
    return g(f'translate({x} {y}) scale({k})', s)
def alambic(x, y, q): return p(forme([(x-92, y, 1), (x-100, y-60), (x-84, y-130), (x-30, y-158), (x+30, y-158), (x+84, y-130), (x+100, y-60), (x+92, y, 1)]), q(BRI))+p(forme([(x-84, y-16), (x-90, y-64), (x-76, y-118), (x-50, y-134), (x-66, y-70), (x-62, y-16)]), q(PEAU))+R(x-34, y-196, 68, 44, q(BRI))+p(forme([(x-46, y-192), (x-48, y-250), (x, y-286), (x+48, y-250), (x+46, y-192)]), q('#c86a58'))+p(f'M{x} {y-286}Q{x-40} {y-340} {x-110} {y-300}L{x-206} {y-110}L{x-190} {y-104}L{x-98} {y-286}Q{x-40} {y-318} {x+4} {y-268}Z', q(BRI))+R(x-100, y-40, 200, 14, q(BOR))
def boutique(t):
    L = (1 if t > 31.55 else 0)*(1-rampe(34.05, 34.6, t)); LV = rampe(32.3, 33.5, t)*(1-rampe(34.05, 34.6, t)) if t < 34.05 else L; q = lambda c: eteins(c, 1-L) if L < 1 else c; ve, k, br = chandelle(t); s = fond(NN)
    if L > .004:
        b = R(-200, -200, 1500, 1600, q(ENC))
        for j, y in enumerate((250, 452, 654, 856)):
            b += sym(R(-40, y-158, 352, 158, q(BOR))+R(-40, y-158, 352, 20, q('#3a0f14'))+''.join(bocal(38+i*78, y, .96, i*3+j*2, q(('#8a2f2c', '#a8392f', '#7a2326')[(i+j) % 3]), q((PEAU, RV, CV, CREME)[(i*2+j) % 4]), q(PEAU))+R(38+i*78-17, y-60, 5, 44, q(PEAU), op=.5) for i in range(4))+R(-40, y, 352, 16, q(NUI))+R(-40, y, 352, 4, q(PEAU)))
        A_ = arc_fen(); b += p(forme([(XF-216, 900, 1), (XF-216, 480), (XF-150, 316), (XF, 256), (XF+150, 316), (XF+216, 480), (XF+216, 900, 1)]), q(BRI))+p(poly(A_), q(teinte('#5c1a1e', CREME, rampe(31.7, 33.2, t))))+clip(poly(A_), el(XF, YF-20+330*(1-douce(31.5, 33.9, t)), 150, 150, q(IVO))+toits_seine(q)); b0 = s; s = b
        s += vif(540, 1190, 760, t, lum=q(teinte(NN, CREME, LV)), dl=5)
        s += pg((-20, 872), (1100, 872), (1100, 1400), (-20, 1400), c=q(RM))+R(-20, 872, 1120, 22, q(RD))+R(-20, 1000, 1120, 420, q(BOR))+R(-20, 1000, 1120, 8, q(RM))+''.join(R(60+i*250, 1040, 210, 280, q(ENC))+R(60+i*250, 1040, 210, 5, q('#7a2326')) for i in range(4))
        s += alambic(196, 882, q)+el(372, 892, 60, 9, q(BOR))+g('translate(372 838) scale(.52)', flacon(.45, t, q('#7a2326'), q(IVO), q(CV), bouchon=False))
        s += fum(np.array([(6+16*S(u*5-1.3*t)*u+30*u, 772-190*u) for u in np.linspace(0, 1, 40)])+np.array([0, 0]), np.linspace(5, 30, 40), t, (PEAU, RV, CREME), n=4, gr=6, op=.55*LV)      # la vapeur de l'alambic
        s += pg((420, 896), (660, 896), (730, 1000), (350, 1000), c=PEAU, op=.42*LV)+pg((492, 896), (588, 896), (616, 1000), (464, 1000), c='#2a0b10', op=.75*LV)
        if t < 34.05:                                                              # le jour entre par la fenêtre et gagne la pièce, de proche en proche
            r_ = mix(560, 1900, douce(32.2, 34.0, t)); s = b0+f'<radialGradient id="jour14" gradientUnits="userSpaceOnUse" cx="540" cy="560" r="{r_:.1f}"><stop offset="0" stop-color="#fff" stop-opacity="{rampe(31.55, 32.9, t):.3f}"/><stop offset=".22" stop-color="#fff" stop-opacity="{.95*rampe(31.55, 33.0, t):.3f}"/><stop offset=".55" stop-color="#fff" stop-opacity="{.60*rampe(31.7, 33.4, t):.3f}"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient><mask id="mj14" maskUnits="userSpaceOnUse" x="-20" y="-20" width="1120" height="1400"><path d="M-20 -20H1100V1380H-20Z" fill="url(#jour14)"/></mask><g mask="url(#mj14)">{s}</g>'
        else: s = b0+s
    lu = max(LV, .30+.70*k if t < 32 else mix(.30, .16, rampe(32.0, 32.8, t))); s += lueur(BX, BY-40, 250, .8*k)+(bougie(t, k, lu*(1-rampe(34.35, 34.6, t)) if t > 34.3 else lu, ve, br) if t < 34.6 else '')
    if t > 30.78 and t < 33.4:                                                  # son parfum monte de la mèche, et s'en va tout entier par le haut
        P = spline([(BX, 704), (BX+34, 600), (BX-66, 470), (BX+46, 310), (BX-84, 150), (BX+20, -40), (BX-30, -240)], 130); s += fum(pousse(P, rampe(31.5, 33.2, t), rampe(30.78, 32.0, t)), np.linspace(26, 92, 130), t, gr=9)
    return s
def toits_seine(q): return sym(''.join(maison(x, 830, 104, h, q('#c86a58'), q(BRI), q(BOR), i, ny=2) for i, (x, h) in enumerate(((372, 150), (470, 100)))))+R(300, 826, 480, 80, q(RV))


# ------------------------------------------------------------ 15 à 18 : la grotte. Il n'a pas bougé ; la fenêtre est devenue l'ouverture
def bouche(): return contour([(XF+(330+26*S(3*a+1)+18*S(7*a)+9*_al(77, int(a*4)))*C(a), YF+60+(395+24*S(4*a)+16*S(9*a+2))*S(a)) for a in np.linspace(0, 2*PI, 90, endpoint=False)], 80)
def rond80(): return contour_flacon(XF, YF+60, RF, 80)      # le flacon entier, col compris
def cantal(t, L=1.):
    """Le Plomb du Cantal : un volcan, la neige qui vient et s'en va, le soleil qui passe. Sept ans."""
    u = _f(34.4, 36.75, t); u = u*3.0; f = u % 1 if u < 2.5 else mix(.5, .5, 1); jour = S(PI*f); fin = rampe(36.3, 36.75, t); jour = mix(jour, 1, fin) if u >= 2.5 else jour
    if u >= 2.5: f = .5; jour = 1
    n = .5-.5*C(2*PI*min(u, 2.5)*.8); s = R(-300, -300, 1700, 1800, jour3('#3a0c12', CREME, jour))+el(XF+(f-.5)*1100, YF+30+330*(1-S(PI*f)), 175, 175, teinte(PEAU, IVO, jour)); m = jour3('#2a0b10', RD, jour)
    s += p(forme([(-200, 760, 1), (120, 700), (330, 560), (452, 418, 1), (520, 436), (600, 414, 1), (740, 556), (960, 700), (1300, 760, 1), (1300, 1300, 1), (-200, 1300, 1)]), m)
    s += p(forme([(330, 560), (452, 418, 1), (520, 436), (600, 414, 1), (740, 556), (786, 590, 1), (730, 584), (690, 626, 1), (650, 590), (600, 650, 1), (556, 604), (510, 662, 1), (470, 600), (420, 636, 1), (376, 588), (290, 606, 1)]), teinte(m, teinte(PEAU, IVO, jour), n))
    return s+p(forme([(-200, 780, 1), (200, 742), (540, 776), (860, 738), (1300, 790, 1), (1300, 1300, 1), (-200, 1300, 1)]), teinte(jour3('#1c070a', BRI, jour), teinte(PEAU, CREME, jour), n*.85))
def odeurs17(t, dr):
    """Les odeurs du dehors entrent, le contournent, repartent. dr : il n'est plus là, elles passent tout droit."""
    s = ''
    for i, (h, c, t0, gr, d) in enumerate(((1, (RD, BRI, RM), 37.0, 3, 0), (-1, (BRI, RD, BOR), 37.35, 4, 0), (1, (RM, RD, BRI), 37.8, 5, 46), (-1, (BRI, RM, RD), 38.2, 6, 46))):
        o = lambda x, y, k=1.: (540-h*(x+d)*(1-dr*k), y-d*.6); P = spline([o(236, 60, 0), o(170, 260, .3), o(196, 450, .8), o(262, 650), o(232, 880), o(262, 1050), o(430, 1190, .4), o(760, 1300, 0)], 110)
        s += fum(pousse(P, rampe(40.75+.10*i, 41.85+.06*i, t), rampe(t0, t0+1.5, t)), 44, t, c, n=7, gr=gr, op=rampe(t0, t0+.3, t))
    return s
@lru_cache(1)
def paroi15():
    """La roche autour : des pans taillés, des fissures, des coulées. Très sombre, on la devine."""
    r = random.Random(12); s = ''; E = [(a, k) for k in (1.34, 1.62, 1.95, 2.35) for a in np.linspace(0, 2*PI, 26, endpoint=False)]
    pt = lambda a, k: (XF+(345*k+22*S(5*a+k*7))*C(a), YF+60+(410*k+20*S(4*a+k*5))*S(a))
    for j, (k0, k1) in enumerate(((1.30, 1.56), (1.56, 1.86), (1.86, 2.25), (2.25, 2.8))):
        n = 22-2*j
        for i in range(n):
            a0, a1 = 2*PI*(i+.12*_al(20+j, i))/n, 2*PI*(i+1+.12*_al(20+j, i+1))/n; P = [pt(a0, k0), pt(a1, k0+.05*_al(24+j, i)), pt(a1, k1), pt((a0+a1)/2, k1+.06), pt(a0, k1+.05*_al(25+j, i))]
            c = ('#1c080c', '#170609', '#220b10', '#1a070b', '#2a0d12')[(i*3+j) % 5]; s += p(cale(P, 5, i*5+j), c)
            if _al(26+j, i) > .1: q0, q1 = pt(a0, k0+.02), pt(a1, k0+.02); s += tr(f'M{q0[0]:.0f} {q0[1]:.0f}L{q1[0]:.0f} {q1[1]:.0f}', ('#4a1a1c', '#33101a')[j > 1], 3)
            if _al(27+j, i) > .35: q0, q1, q2 = pt(a0+.05, k0+.04), pt((a0+a1)/2, (k0+k1)/2), pt((a0+a1)/2+.04, k1); s += tr(f'M{q0[0]:.0f} {q0[1]:.0f}L{q1[0]:.0f} {q1[1]:.0f}L{q2[0]:.0f} {q2[1]:.0f}', '#0b0304', 3)
    return s
@lru_cache(1)
def _sol15():
    s = ''; r = random.Random(6)
    for i in range(190):
        z = (i/190)**.9; y = 1046+z*340; x = 540+r.uniform(-1, 1)*(330+520*z); q = abs(x-540)/(120+260*z); w = (20+56*z)*r.uniform(.7, 1.3); c = ('#a8584b', '#7a3029', '#54181c', '#33101a', '#200a0e', '#180609')[min(5, int(q*3.0+r.uniform(0, 1.6)))]
        s += p(forme([(x-w, y), (x-w*.5, y-w*.24), (x+w*.3, y-w*.26), (x+w, y-w*.04), (x+w*.5, y+w*.17), (x-w*.4, y+w*.18)], 4), c)
    return clip('M-20 1036Q540 1004 1100 1036V1500H-20Z', s)
def sol15(t): return _sol15()+pg((468, 1010), (612, 1010), (760, 1420), (320, 1420), c='#0d0405', op=.80)      # la lumière du dehors sur la pierre, et son ombre
def grotte(t):
    m = rampe(34.05, 34.95, t); r = rampe(41.0, 41.95, t); O = mix(arc_fen(), bouche(), m) if r <= 0 else mix(bouche(), rond80(), r); d = poly(O); z = zoom(1, 1.22, douce(36.5, 38.6, t))*zoom(1, 1/1.22, douce(40.6, 41.95, t)); L = rampe(34.05, 34.5, t)
    ei = O.mean(0); anneau = lambda k, c: p(poly((O-ei)*k+ei), c)
    s = groupe(paroi15(), rampe(34.4, 35.2, t)*(1-min(1, 1.6*r)))+anneau(1.42, teinte(NN, '#220a0e', m*(1-r)))+anneau(1.24, teinte(NN, '#3d1016', m*(1-r)))+anneau(1.09, teinte(BRI, BOR, m) if r <= 0 else teinte(BOR, NN, r))
    s += clip(d, cantal(t)+(R(0, 0, 1080, 1360, CREME, op=1-m) if m < 1 else '')+(R(0, 0, 1080, 1360, IVO, op=r) if r > 0 else ''))
    s += roche(O, m, r)+(gouttes(t)*1 if t < 41.0 else '')
    x = rampe(40.45, 41.3, t); s += groupe(vif(540, 1190, 760, t, lum='#e0a896', dl=4), 1-x) if x < 1 else ''      # « comme s'il n'existait pas » : on voit à travers lui
    s += (sol_roche(rampe(34.6, 35.3, t)*(1-r))+bord(t)+groupe(sol15(t), rampe(34.45, 35.1, t)*(1-min(1, 1.6*r)))) if r < 1 else ''
    s += odeurs17(t, rampe(40.5, 41.3, t)) if t > 37 else ''
    return R(-600, -600, 2300, 2600, NN)+pres(z, s, 540, 600)
def scene_atelier(t):
    if t < 34.05: return boutique(t)
    if t < 34.6: a = rampe(34.05, 34.6, t); return fond(NN)+groupe(boutique(t), 1-a*.0) if a <= 0 else grotte_sur(t, a)
    return grotte(t)
STAL = [(352, 196, 25), (404, 70, 19), (468, 46, 28), (596, 66, 26), (650, 140, 20), (704, 236, 25), (752, 84, 18)]
def roche(O, m, r):
    """Ce qui dit la grotte : les bancs de pierre fendus, les stalactites au bord de l'ouverture, les stalagmites en bas, l'eau qui goutte."""
    k = m*max(0, 1-2.2*r)
    if k < .02: return ''
    ei = O.mean(0); s = ''
    for j, (e, c) in enumerate(((1.34, '#2a0b10'), (1.17, '#4a1016'), (1.055, '#7a2326'))):
        for i in range(0, 160, 5):
            a, b = (O[i]-ei)*e+ei, (O[i]-ei)*(e+.055+.03*_al(60+j, i))+ei; n = (O[(i+3) % 160]-O[i])*.10
            if _al(61+j, i) > -.35: s += p(poly([a, b, b+n*2, a+n*.6]), teinte(NN, c, k))
    st = ''; h_ = O[O[:, 1] < ei[1]]; h_ = h_[np.argsort(h_[:, 0])]; toit = lambda x: float(np.interp(x, h_[:, 0], h_[:, 1]))
    for x, h, w in STAL:                                                       # la pointe pend du plafond : ses deux bords rejoignent la roche là où elle est, même en pente, et s'y évasent
        yg, yd = toit(x-w*1.5), toit(x+w*1.5); ym = max(toit(x-w*.5), toit(x+w*.5)); yt = ym+h*k; f = lambda a, b: mix(a, yt, b)
        P = [(x-w*1.6, yg-60, 1), (x-w*1.45, yg-3), (x-w*.72, f(max(ym, toit(x-w*.72)), .16)), (x-w*.36, f(ym, .52)), (x-w*.10, f(ym, .90)), (x, yt, 1), (x+w*.12, f(ym, .88)), (x+w*.40, f(ym, .48)), (x+w*.76, f(max(ym, toit(x+w*.76)), .14)), (x+w*1.45, yd-3), (x+w*1.6, yd-60, 1)]
        _n[0] += 1; st += '<defs>'+degr(f'stl{_n[0]}', ym-4, BOR, ym+h*k*.5+8, teinte(BOR, NUI, .75))+'</defs>'+p(forme(P), f'url(#stl{_n[0]})')+p(forme([(x+1, yt, 1), (x+w*.12, f(ym, .88)), (x+w*.40, f(ym, .48)), (x+w*.76, f(max(ym, toit(x+w*.76)), .14)), (x+w*1.0, max(yd, ym), 1), (x+w*.44, f(ym, .16)), (x+w*.18, f(ym, .52))]), '#7a2326')
    return groupe(s, min(1, 3*k))+clip(poly((O-ei)*1.055+ei), st)
def sol_roche(m):
    s = ''
    for x, h, w in ((140, 128, 46), (214, 70, 34), (300, 104, 36), (786, 88, 34), (868, 146, 48), (950, 78, 36)): h *= m; y = 1016; s += p(forme([(x-w, y+30, 1), (x-w*.55, y-h*.42), (x-w*.14, y-h, 1), (x+w*.16, y-h*.94, 1), (x+w*.5, y-h*.38), (x+w, y+30, 1)]), NN)+p(forme([(x-w*.14, y-h, 1), (x-w*.02, y-h*.9), (x-w*.22, y-h*.4), (x-w*.5, y+20, 1), (x-w*.86, y+20, 1), (x-w*.5, y-h*.42)]), '#7a2326')
    return s
def gouttes(t):
    s = ''
    for i, (x, h, w) in enumerate((STAL[0], STAL[4], STAL[5], STAL[6])):
        u = ((t*.62+i*.31) % 1); y0 = 300+h*.6; y = y0+(990-y0)*max(0, (u-.35)/.65)**2
        s += p(f'M{x} {y-13:.1f}Q{x+6} {y-2:.1f} {x} {y+3:.1f}Q{x-6} {y-2:.1f} {x} {y-13:.1f}Z', IVO, op=min(1, u*5)) if u < .985 else ''
        if u < .22 and t > 35.5: s += el(x, 1002, 8+110*u, 2+17*u, 'none', PEAU, 2.4*(1-u/.22))
    return s
def bord(t, c=NN):
    """Le comptoir devient le rocher : la même masse, au même endroit."""
    m = rampe(34.05, 34.95, t); X = (-60, 120, 300, 540, 780, 960, 1140); Y = (1010, 968, 1004, 986, 1006, 966, 1012); return p(forme([(x, mix(872, y, m), 1) if i in (0, 6) else (x, mix(872, y, m)) for i, (x, y) in enumerate(zip(X, Y))]+[(1140, 1900, 1), (-60, 1900, 1)]), c)
def grotte_sur(t, a):
    """La boutique s'éteint autour de lui ; l'ouverture reste allumée et change de forme."""
    m = rampe(34.05, 34.95, t); O = mix(arc_fen(), bouche(), m); L = 1-rampe(34.05, 34.6, t); ei = O.mean(0); A = lambda k, c: groupe(p(poly((O-ei)*k+ei), c), min(1, 5*a))
    return boutique(t)+A(1.42, teinte(NN, '#220a0e', m))+A(1.24, teinte(NN, '#3d1016', m))+A(1.09, teinte(BRI, BOR, m))+groupe(clip(poly(O), clip(f'M-10 -10H1100V{mix(872, 1100, rampe(34.35, 34.6, t)):.1f}H-10Z', cantal(t)+R(0, 0, 1080, 1360, CREME, op=1-m))), rampe(34.05, 34.25, t))+clip(f'M-10 -10H1100V{mix(872, 1010, rampe(34.35, 34.6, t)):.1f}H-10Z', vif(540, 1190, 760, t, lum='#e0a896', dl=4))+groupe(bord(t), rampe(34.05, 34.35, t))


# ------------------------------------------------------------ 19 : l'ouverture est le ventre d'un flacon. Vingt-cinq flacons
GX, GY, KG, ZF = 192, 222, .64, 15.
ORDRE = sorted(range(25), key=lambda i: (abs(i % 5-2)+abs(i//5-2), _al(4, i)))
def flacons(t):
    k = douce(42.0, 43.5, t); zi = douce(44.75, 46.55, t); z = zoom(RF/(100*KG), 1, k)*zoom(1, ZF, zi); cy = YF+60; oy = mix(cy, 645, k); oy = mix(oy, 640, zi); s = R(0, 0, 1080, 1360, NN)
    L = rampe(42.35, 43.3, t); b = ''
    for j in range(5):
        y = cy+(j-2)*GY+100*KG; b += R(-500, y-GY+12, 2080, GY-12, teinte(NN, '#4a1016', L))+R(-500, y-GY+12, 2080, 26, teinte(NN, '#2a0b10', L))+''.join(R(540+(i-2.5)*GX-1.5, y-GY+12, 3, GY-12, teinte(NN, '#360c12', L)) for i in range(-1, 8))+R(-500, y, 2080, 12, teinte(NN, BRI, L))+R(-500, y+12, 2080, 12, NN)
    b += sym(R(-500, -900, 520, 3200, teinte(NN, NUI, L))+R(20, -900, 7, 3200, teinte(NN, BRI, L)))
    for r, i in enumerate(ORDRE):
        x, y = 540+(i % 5-2)*GX, cy+(i//5-2)*GY; a = 1 if i == 12 else rampe(43.1+r*.055, 43.45+r*.055, t); c = i == 12; vv = teinte('#5c1a1e', IVO if c else '#c4604f', a)
        if c and k < 1: vv = teinte(IVO, '#f1c9ba', 0)
        dt = rampe(42.1, 43.0, t) if c else 1; f = flacon(0, t, vv, teinte('#a8584b', IVO, a), CV, bouchon=False, **({} if c else dict(pale=a, cerne='#3d1115')))
        if c and dt < 1: f += p(poly(contour_flacon(0, 0, 100)), IVO, op=1-dt)      # le même contour que l'entrée de la grotte
        b += (el(x+10, y+100*KG+1, 96*KG, 10*KG, NN, op=.75*L)+p(f'M{x-58*KG:.1f} {y+100*KG+3:.1f}H{x+70*KG:.1f}L{x+92*KG:.1f} {y+100*KG+12:.1f}H{x-40*KG:.1f}Z', teinte(NN, '#e8705f', a), op=.65*a*L))+(lueur(x, y, 150*KG*1.5, .5*a) if not c else '')+groupe(g(f'translate({x} {y}) scale({KG})', f), 1 if c else rampe(41.97, 42.6, t))
        if c and zi > 0: b += g(f'translate({x} {y}) scale({KG})', clip(rond(0, 0, 98), groupe(g(f'scale({1/(ZF*KG):.5f}) translate(-540 -640)', champs(t)), rampe(44.8, 45.35, t))))
    e = rampe(43.6, 44.7, t); s += g(f'translate(540 {oy:.2f}) scale({z:.4f}) translate(-540 {-cy:.2f})', b+(fum(pousse(spline([(540, cy+40), (505, cy-10), (575, cy-52), (530, cy-120), (600, cy-210), (500, cy-330), (590, cy-460), (540, cy-640)], 110), 0, e), np.linspace(24, 60, 110), t, gr=5, op=1-rampe(44.8, 45.35, t)) if e > .02 and t < 45.35 else ''))
    return s


# ------------------------------------------------------------ 20 à 22 : les filles, la ville, le flacon
def fille(x, y, h, coif, ch, ch2, t, i, robe=IVO, omb=PEAU, corsage=BOR, L=1.):
    """De dos : robe claire, corsage sombre, chevelure vive. Trois couleurs, jamais celles du champ."""
    q = lambda c: eteins(c, 1-L); b = 1.2*S(1.8*t+i); v = 4*S(1.6*t+i*2); e = h/138
    s = p(forme([(-9, -86, 1), (9, -86, 1), (20, -60), (33+v*.3, 0, 1), (-33+v*.3, 0, 1), (-20, -60)]), q(robe))+p(forme([(3, -86, 1), (9, -86, 1), (20, -60), (33+v*.3, 0, 1), (15+v*.3, 0, 1), (12, -50)]), q(omb))
    for sg in (-1, 1): s += p(forme([(sg*11, -112-b*.3), (sg*18, -104), (sg*21, -88), (sg*17, -74), (sg*12, -76), (sg*13, -90), (sg*9, -100)]), q(robe if sg < 0 else omb))
    s += p(forme([(-6, -114-b*.3), (-12.5, -109), (-11, -96), (-9, -84, 1), (9, -84, 1), (11, -96), (12.5, -109), (6, -114-b*.3)]), q(corsage))+R(-3.6, -120, 7.2, 9, q(RV))+R(-10, -87, 20, 4, q(ch2))
    if coif == 0: H_ = [(0, -138), (-8.6, -133), (-10, -122), (-12, -108), (-14+v*.5, -92), (-10+v, -76), (-3+v, -82), (2+v*1.2, -72), (8+v, -82), (13+v*.5, -92), (12, -108), (10, -122), (8.6, -133)]
    elif coif == 1: H_ = [(0, -138), (-8.8, -132), (-9, -122), (-5, -116), (-4.4, -104), (-5+v*.5, -90), (-3+v, -74), (1.5+v*1.2, -66, 1), (4+v, -76), (5+v*.5, -92), (4.4, -104), (5, -116), (9, -122), (8.8, -132)]
    else: H_ = [(-6, -138), (-6, -145), (0, -149), (6, -145), (6, -138), (9, -132), (8.6, -121), (4, -115.6), (-4, -115.6), (-8.6, -121), (-9, -132)]
    d = forme(H_); s += p('M0 -84L-15 -78L-13 -90ZM0 -84L15 -78L13 -90ZM-3 -86H3L9 -58L3 -60L0 -80L-3 -60L-9 -58Z', q(ch2)) if coif else ''; s += p(d, q(ch))+clip(d, p(forme([(5, -140), (12, -134), (18+v, -90), (12+v, -70), (8.5+v, -92), (8.5, -116)]), q(ch2))+p(forme([(-3, -134), (-5, -112), (-6+v*.6, -90), (-1+v, -78, 1), (-3+v*.5, -100)]), q(CF)))
    if coif == 1: s += ''.join(p(f'M{-5+v*.12*j} {-110+j*9}L{0+v*.12*j} {-105+j*9}L{5+v*.12*j} {-110+j*9}L{0+v*.12*j} {-107.5+j*9}Z', q(CF)) for j in range(4))
    return g(f'translate({x:.1f} {y:.1f}) scale({e:.4f}) rotate({.9*S(1.1*t+i):.2f})', s)
FIL = [(372, 850, 250, 2, '#e0533f', '#f0897a', 3), (708, 850, 250, 1, CA, CV, 4), (196, 1060, 430, 1, CV, '#f0777a', 1), (884, 1060, 430, 0, '#6b2a22', '#8a3b30', 2), (540, 1260, 560, 0, CV, '#f0777a', 0)]
RUES = [(300, 470, 210, 190, 2), (780, 470, 210, 190, 2)]+[(x, 690, 200, 210, 2) for x in (96, 318, 540, 762, 984)]+[(x, 930, 206, 230, 2) for x in (30, 246, 540, 834, 1050)]
def _fens():
    F = [(540, 250)]
    for x, y, w, h, n in RUES: F += [(x-46, y-h+44), (x+46, y-h+44)]
    return F
FENS = _fens(); assert len(FENS) == 25
RANG = {k: i for i, k in enumerate(sorted(range(25), key=lambda k: _al(96, k)))}
def eteint(k): return 49.68+RANG[k]*.05
def cypres(x, y, h, c, c2): return p(forme([(x-h*.11, y, 1), (x-h*.15, y-h*.34), (x-h*.09, y-h*.76), (x, y-h, 1), (x+h*.09, y-h*.76), (x+h*.15, y-h*.34), (x+h*.11, y, 1)]), c)+p(forme([(x-h*.10, y-2, 1), (x-h*.14, y-h*.34), (x-h*.08, y-h*.76), (x-h*.01, y-h*.97, 1), (x-h*.05, y-h*.6), (x-h*.05, y-h*.2)]), c2)
def ville21(t, j):
    """Grasse, de face. j : 1 le jour, 0 la nuit. Vingt-cinq fenêtres, une jeune fille dans chacune ; autour, la vraie ville : toits de tuiles, volets, escaliers, rempart, cyprès."""
    q = lambda d, n: teinte(teinte(n, d, j), BRI, 1.6*j*(1-j)); s = p(forme([(-900, 1000, 1), (-300, 760), (60, 520), (320, 400), (540, 360), (760, 400), (1020, 520), (1380, 760), (1980, 1000, 1), (1980, 1500, 1), (-900, 1500, 1)]), q('#c86a58', '#2a0b10'))
    pt = ''
    for i, (x, y, w, h) in enumerate(((205, 430, 92, 96), (118, 500, 108, 84), (20, 566, 104, 90), (-90, 650, 118, 92), (-200, 742, 122, 96), (408, 398, 78, 84), (-40, 800, 130, 104), (-170, 880, 140, 110), (-310, 900, 140, 120))):
        c = q(('#cf8675', '#dba190', '#c4705c')[i % 3], ('#35101 5'.replace(' ', ''), '#3a1218', '#2f0d13')[i % 3]); pt += R(x-w/2, y-h, w, h+120, c)+pg((x-w/2-6, y-h), (x-w/2+12, y-h-22), (x+w/2-12, y-h-22), (x+w/2+6, y-h), c=q(BRI, NUI))+''.join(R(x-w/2+14+a*(w-28)/2-6, y-h+18+b*34, 12, 19, q(BOR, NUI)) for a in range(3) for b in range(2))
    s += sym(pt+cypres(262, 452, 150, q('#5c141a', NUI), q('#8a3230', '#1c070a'))+cypres(64, 610, 170, q('#5c141a', NUI), q('#8a3230', '#1c070a'))+cypres(-140, 790, 180, q('#5c141a', NUI), q('#8a3230', '#1c070a')))
    c, cl, om = q('#b5564a', '#3a0f15'), q('#cf7a68', '#4a141a'), q('#7a2326', '#1c070a')      # le clocher
    s += R(470, 150, 140, 400, c)+R(470, 150, 34, 400, cl)+R(590, 150, 20, 400, om, op=.7)+pg((452, 154), (540, 34), (628, 154), c=q(BOR, NUI))+pg((452, 154), (540, 34), (524, 84), (486, 154), c=q('#8a3230', '#1c070a'))+R(458, 148, 164, 13, q('#7a2326', '#12050a'))+R(462, 368, 156, 12, q('#7a2326', '#12050a'))+R(535, 4, 10, 36, om)+R(524, 14, 32, 7, om)
    s += el(540, 200, 26, 26, om)+el(540, 200, 21, 21, q(CREME, '#5c1a1e'))+R(538.4, 184, 3.2, 17, om)+R(540, 198.4, 13, 3.2, om)+''.join(R(480+i*40, 384, 6, 8, om) for i in range(4))+''.join(R(470+(i % 2)*70, 402+i*20, 66, 2, om, op=.5) for i in range(6))
    for i, (x, y, w, h, n) in enumerate(RUES):
        m = q(('#e0a392', '#d48f7e', '#c97f6e')[i % 3], ('#4a141a', '#3f1016', '#350d13')[i % 3]); ml = teinte(m, PEAU, .20 if j > .5 else .07); to = q(BRI, NUI); tl = q('#c86a58', '#200a0e')
        s += R(x-w/2, y-h, w, h+80, m)+R(x-w/2, y-h, 16, h+80, ml)+''.join(R(x-w/2+(2 if k % 2 else 0), y-h+14+k*22, 12 if k % 2 else 17, 11, teinte(m, PEAU, .34 if j > .5 else .10)) for k in range(int((h+60)/22)))+R(x-w/2, y-h+150, w, 4, ml)
        s += pg((x-w/2-14, y-h), (x-w/2+22, y-h-40), (x+w/2-22, y-h-40), (x+w/2+14, y-h), c=to)+''.join(p(f'M{x-w/2-12+a*13:.1f} {y-h}a6.5 7 0 0 0 13 0Z', to)+tr(f'M{x-w/2-6+a*13:.1f} {y-h-2}L{x-w/2+26+a*(w-52)/((w+24)/13):.1f} {y-h-38}', tl, 2.4) for a in range(int((w+24)/13)))+R(x+w*.22, y-h-66, 22, 40, m)+R(x+w*.22-4, y-h-70, 30, 7, to)
        for sg in (-1, 1): X = x+sg*46; s += ''.join(R(X+dx, y-h+66, 15, 80, q('#8a3230', '#200a0e'))+''.join(R(X+dx+2, y-h+72+b*9, 11, 2.4, q('#b5564a', '#35121 8'.replace(' ', ''))) for b in range(8)) for dx in ((-50, 35) if w > 190 else (-49, 34)))
        if y > 900: s += p(f'M{x-22} {y+80}V{y+26}A22 22 0 0 1 {x+22} {y+26}V{y+80}Z', q('#5c141a', NN))+p(f'M{x-22} {y+80}V{y+26}A22 22 0 0 1 {x+22} {y+26}V{y+80}', 'none', ml, 4)
    for k, (x, y) in enumerate(FENS):
        a = rampe(48.55+.02*RANG[k], 49.15+.02*RANG[k], t)*(1-_f(eteint(k), eteint(k)+.3, t)); d = f'M{x-27} {y+98}V{y+27}A27 27 0 0 1 {x+27} {y+27}V{y+98}Z'; s += p(f'M{x-33} {y+104}V{y+27}A33 33 0 0 1 {x+33} {y+27}V{y+104}Z', q(BOR, '#7d2529'))+p(d, teinte(q(ENC, NN), IVO if a > .5 else BRI, a))
        if a > .03: hc = (CV, CA, '#e0533f', CV, '#6b2a22')[k % 5]; m = lambda c: teinte(NN, c, min(1, a*1.5)); v = 2*S(1.7*t+k); s += clip(d, groupe(p(forme([(x-25, y+110, 1), (x-22, y+74), (x-9, y+62), (x+9, y+62), (x+22, y+74), (x+25, y+110, 1)]), m('#c98576'))+R(x-4, y+54, 8, 12, m('#c98576'))+p(forme([(x, y+27), (x-10, y+31), (x-13, y+42), (x-13+v*.3, y+62), (x-12+v, y+88), (x-4+v, y+82), (x+2+v, y+91), (x+11+v, y+86), (x+13+v*.3, y+62), (x+13, y+42), (x+10, y+31)]), m(hc)), min(1, 2*a)))
        s += R(x-1.2, y+2, 2.4, 96, q(BOR, '#5c1a1e'))+R(x-27, y+44, 54, 2.4, q(BOR, '#5c1a1e'))+R(x-38, y+103, 76, 6, q('#e0a392', '#5c1a1e'))+(R(x-30, y+94, 60, 10, q('#7a2326', '#2a0b10'))+''.join(el(x-24+b*12, y+91, 6, 5, q((CV, PEAU, '#e0533f')[(b+k) % 3], '#4a141a')) for b in range(5)) if k % 3 == 1 else '')
    s += R(-900, 1002, 2900, 60, q('#b5564a', '#240a0f'))+R(-900, 1002, 2900, 6, q('#dba190', '#4a141a'))+''.join(R(-880+i*46, 988, 26, 16, q('#b5564a', '#240a0f')) for i in range(62))+''.join(R(-890+i*58+(b % 2)*29, 1016+b*15, 50, 2, q('#8a3230', '#160609')) for b in range(3) for i in range(50))      # le rempart
    return s
def champs(t):
    k = douce(48.3, 49.55, t); j = 1-rampe(48.35, 49.5, t); q = lambda d, n: teinte(teinte(n, d, j), BRI, 1.6*j*(1-j)); z = zoom(.40, 1.0, k)*(1+.04*_f(49.4, 52.4, t)); zc = 1+.05*_f(46.3, 48.6, t)
    s = R(-3000, -3000, 7000, 7000, q(CREME, '#1c070a'))+el(540, mix(300, 330, k), 240*zoom(1, 1.3, k), 240*zoom(1, 1.3, k), q(IVO, '#3a0f15'))
    s += p('M-3000 640H-60Q180 470 420 560T1140 520H4000V900H-3000Z', q(PEAU, '#240a0e'))+g(f'translate(540 {mix(610, 590, k):.1f}) scale({z*zc:.4f}) translate(-540 {-mix(930, 560, k):.1f})', ville21(t, j))
    yh = 604+520*k; c1, c2 = q('#4a1016', '#12050a'), q('#54151a', '#170609')
    s += p(f'M-3000 {yh+30:.1f}H-60Q540 {yh-26:.1f} 1140 {yh+30:.1f}H4000V4000H-3000Z', c1)
    for i in range(-14, 15):                                                       # les rangs : de grands rayons qui partent de la ville
        a0, a1 = (i-.26)*.30, (i+.26)*.30; s += pg((540+a0*70, yh+6), (540+a1*70, yh+6), (540+a1*5100, yh+2470), (540+a0*5100, yh+2470), c=c2)
    for i in range(-6, 7):                                                       # dans les allées, la terre retournée
        for n in range(16):
            u = ((n+.5+.35*_al(18, i*17+n))/16)**1.7; x = 540+(i+.5+.10*_al(19, i*17+n))*.30*mix(70, 1700, u); y = yh+8+794*u; w = 3+34*u
            if -40 < x < 1120 and y < 1400: s += p(f'M{x-w:.1f} {y:.1f}Q{x-w*.2:.1f} {y-w*.34:.1f} {x+w:.1f} {y-w*.05:.1f}Q{x+w*.1:.1f} {y+w*.14:.1f} {x-w:.1f} {y:.1f}Z', q('#6b1c20', '#1c070b') if n % 3 else q('#2f0b11', '#0d0406'))
    B_ = []
    for i in range(-8, 9):                                                       # sur chaque rang, des touffes de feuilles et leurs fleurs
        for n in range(32): B_.append((((n+.5+.22*_al(8, i*32+n))/32)**1.6, i, n))
    for u, i, n in sorted(B_):
        x = 540+i*.30*mix(70, 1700, u)+3*S(1.6*t+i+n)*u; y = yh+7+794*u; w = 5+62*u
        if not (-70 < x < 1150 and y-w < 1370): continue
        sg = 1 if _al(9, i*19+n) > 0 else -1; T_ = [(-1., .08), (-1.02, -.22), (-.78, -.40), (-.62, -.70), (-.30, -.72), (-.06, -.94), (.24, -.78), (.52, -.80), (.74, -.46), (1.02, -.28), (.98, .08)]
        s += p(forme([(x+sg*a*w, y+b*w*.72, *([1] if m in (0, 10) else [])) for m, (a, b) in enumerate(T_)], 4), q(('#7a2326', '#6b1c20', '#8a2b28')[(i+n) % 3], ('#1c070b', '#180609', '#200a0e')[(i+n) % 3]))
        if w > 13: s += p(forme([(x+sg*a*w*.72-w*.06, y-w*.12+b*w*.52) for a, b in T_[1:-1]]+[(x+sg*.5*w, y-w*.24), (x-sg*.5*w, y-w*.20)], 4), q(('#a8423a', '#973530', '#b04c42')[(i+n) % 3], '#260c11'))
        for m in range(5 if w > 22 else 3 if w > 9 else 1):
            a, b = .72*_al(10, i*95+n*5+m), -.30-.42*(.5+.5*_al(11, i*95+n*5+m)); r = (.105+.035*_al(12, m+n))*w+.9; X, Y = x+a*w, y+b*w*.8; cc = (PEAU, CREME, RV)[(i+n+m) % 3]
            s += el(X, Y, r, r*.86, q(cc, '#4a1a20'))+(p(f'M{X-r*.7:.1f} {Y-r*.1:.1f}Q{X:.1f} {Y+r*.8:.1f} {X+r*.75:.1f} {Y-r*.15:.1f}Q{X+r*.2:.1f} {Y+r*.25:.1f} {X-r*.7:.1f} {Y-r*.1:.1f}Z', q('#c4705c', '#35141a'))+el(X, Y-r*.12, r*.30, r*.24, q('#a8392f', '#2a0b10')) if r > 4.5 else '')
    if k < 1:
        for x, y, h, co, a, b, i in FIL: f = h/640; s += dep(0, 1500*k*(.55+.6*f), pres(zc, fille(x, y, h, co, a, b, t, i), 540, 640))
        for n, (x, y, h, co, a, b, i) in enumerate(FIL):
            X, Y = 540+(x-540)*zc, 640+(y-h*.90-640)*zc; P = spline([(X, Y), (X+36, Y-70), (mix(X, 540, .3)-30, mix(Y, 330, .4)), (mix(X, 540, .7)+30, mix(Y, 200, .72)), (560, 120), (520, -80)], 80); s += dep(0, 900*k, fum(pousse(P, 0, rampe(46.85+n*.1, 48.2+n*.1, t)), 20+h*.03, t, n=12, gr=n+3, op=.95*(1-rampe(48.15, 48.6, t))))
    if t > 49.5: s += fiole(t)
    return s
def fiole(t):
    d = 700*(1-douce(49.85, 51.1, t))+620*_f(51.5, 52.15, t)**2; X, Y, K = 540, 1010, 1.62; s = dep(0, d, R(-20, Y+100*K, 1120, 700, NN)+R(-20, Y+100*K, 1120, 7, BRI))
    zz = 1.0*(1+.04*_f(49.4, 52.4, t)); f = ''
    for k, (x, y) in enumerate(FENS):
        t0 = eteint(k); a, b = rampe(t0+.5, t0+1.35, t), rampe(t0, t0+.95, t)
        if b < .02 or a > .98: continue
        x0, y0 = 540+(x-540)*zz, 590+(y+60-560)*zz; sg = 1 if x > 540 else -1 if x < 540 else 1; P = spline([(x0, y0), (x0+sg*30, y0-60), (mix(x0, 540, .4), y0-90+.12*(700-y0)), (540+sg*46, mix(y0, 700, .62)), (540, 748), (540, 850), (540+sg*30, 1000)], 70); f += fum(pousse(P, a, b), 34, t, n=3, gr=k+1, ep=2.6)
    pl = .74*rampe(50.3, 51.7, t); s += f+dep(0, d, lueur(X, Y, 330, .6*pl, 'lueurr')+el(X+14, Y+101*K, 92*K, 9*K, NN)+p(f'M{X-60*K} {Y+102*K}H{X+70*K}L{X+118*K} {Y+124*K}H{X-30*K}Z', CV, op=.45*pl)+g(f'translate({X} {Y}) scale({K})', flacon(pl, t, '#4a1016', IVO, CV, bouchon=False)))
    return s


# ------------------------------------------------------------ 23 : on l'arrête. Un rond de lumière, des piques
def pique(a, r, k=1.):
    """Une hallebarde qui pointe vers le centre ; r : distance de la pointe."""
    s = p('M0 0L-15 -62L15 -62Z', NN)+R(-6, -1500, 12, 1445, NN)+p('M-6 -78Q-64 -70 -58 -128Q-30 -112 -6 -116Z', NN)+p('M6 -84L44 -98L6 -112Z', NN)+R(-9, -140, 18, 9, BRI); return g(f'translate(540 520) rotate({a:.1f}) translate(0 {-r:.1f}) scale({k})', s)
def lanterne(t):
    """Le rond d'une lanterne : il s'allume, tremble, le cherche, le trouve."""
    k = douce(53.7, 54.3, t); a = (1-k)*(1-.55*rampe(52.5, 53.1, t)); x = 540+a*(95*S(2.5*(t-52.4)+2.2)+16*S(7.3*t)); y = mix(560, 500, k)+a*(38*S(3.1*(t-52.4)+1)+9*S(8.7*t)); on = rampe(52.40, 52.50, t)*(1-.75*rampe(52.52, 52.55, t)*(1-rampe(52.60, 52.66, t)))
    return x, y, mix(368+7*S(6.1*t), 300, k), on, k
def lance(x, y, a, sg, k=1.):
    """Une hallebarde tenue hors champ, à l'horizontale. (x, y) : la pointe ; sg : 1 elle vient de la gauche, -1 de la droite."""
    s = p('M0 0L-66 -14L-66 14Z', NN)+p('M0 0L-66 -14L-66 -6Z', PEAU)+R(-1400, -6, 1340, 12, NN)+R(-1400, -6, 1340, 3, '#c4705c')+p('M-78 -6Q-70 -58 -126 -54Q-112 -28 -116 -6Z', NN)+p('M-78 -6Q-70 -58 -126 -54Q-76 -52 -84 -6Z', '#c4705c')+p('M-84 6L-98 42L-112 6Z', NN)+R(-140, -9, 16, 18, '#a8493d'); return g(f'translate({x:.1f} {y:.1f}) scale({sg*k:.3f} {k:.3f}) rotate({a:.1f})', s)
LANCES = [(1, 150, 470, 9, .95, 0), (-1, 160, 500, 7, 1., 1), (1, 118, 590, 3, 1.1, 2), (-1, 122, 620, 2, 1.1, 3), (1, 128, 716, -4, 1.15, 4), (-1, 120, 745, -5, 1.15, 5), (1, 170, 400, 14, .85, 6), (-1, 178, 420, 13, .85, 7), (1, 150, 835, -9, 1.2, 8), (-1, 146, 860, -10, 1.2, 9)]
YS = 1420                                                             # l'arête du mur et du sol ; ses pieds
@lru_cache(2)
def mur23(clair):
    """Un mur de rue et son pavé. clair : ce que la lanterne en montre."""
    c = '#dc9a86' if clair else '#1f0a0f'; s = R(-20, -20, 1120, YS+20, c)
    for b in range(28):
        for i in range(-1, 10): x = i*122+(61 if b % 2 else 0)-30; y = b*50-10; s += p(cale([(x, y), (x+113, y), (x+113, y+42), (x, y+42)], 3, i*17+b), (('#eab8a6', '#e0a390', '#e6af9c') if clair else ('#26090f', '#1c080c', '#2a0c12'))[(i*3+b*5) % 3])
    s = clip(f'M-20 -20H1100V{YS}H-20Z', s)+R(-20, YS, 1120, 520, '#7a3b30' if clair else '#0d0405'); r = random.Random(3); y, h = YS+4, 17
    while y < 1400:                                                            # le pavé, en rangs qui s'élargissent
        k = (y-560)/340; x = 540-(900+r.uniform(0, 80))*k
        while x < 1100:
            w = r.uniform(66, 104)*k
            if x+w > -20: s += p(cale([(x, y), (x+w-5*k, y), (x+w-5*k, y+h-4*k), (x, y+h-4*k)], 2.2*k, int(x+y)), (('#e6af9c', '#cf8d7b', '#c07a69', '#dba090') if clair else ('#240a0f', '#1c070b', '#2a0c12', '#1a060a'))[r.randrange(4)])
            x += w
        y += h; h *= 1.17
    return s
TETE_F = [(-4.6, -114), (-5.4, -119), (-7.6, -121.5), (-8.6, -126), (-8.2, -131), (-6.6, -134.6, 1), (-5.4, -136.4), (-3, -136.2, 1), (-.6, -138.6), (2.4, -136.8, 1), (4.6, -137.4), (7, -134, 1), (8.4, -130.5), (8.4, -125.5), (7.4, -121.5), (5.4, -119), (4.6, -114)]
TETE_P = [(-5, -113), (-5.4, -118, 1), (-8.4, -119.4), (-10.2, -126), (-9.4, -133), (-5, -137.4, 1), (-1, -138), (3.6, -137), (6.4, -133.8, 1), (6.8, -130), (9.8, -126, 1), (7.2, -124.8), (7.6, -122.4), (6, -119.6), (3, -118.6), (3.2, -113)]
def corps23(c, cyc, m, a, at, pieds=(0, 0, 0, 0), tete=0., penche=0., bras=0.):
    """Un seul personnage du premier pas au dernier geste : le squelette de outils/marche.py, regardé sous n'importe quel angle. a : l'angle du corps (0 de profil, PI/2 face à nous) ; at : celui de la tête, qui part la première ; pieds : ceux de MA.demi_tour."""
    f, ft = S(a), S(at); q = MA.squelette(cyc, pose=1-m, face=f, bras=bras); ja = ''; x, y = q['corps']
    for j in q['jambes']:                                                      # les pieds à plat ; chacun tourne quand il est levé
        i = 0 if j['cote'] > 0 else 1; h = pieds[2+i]; (kx, ky), (ax, ay) = j['genou'], j['cheville']; j = {**j, 'genou': (kx, ky-.6*h), 'cheville': (ax, ay-h)}; ja += MA.jambes({**q, 'face': S(pieds[i]), 'jambes': [j]}, c, .84)
    T = lissage(TETE_F, 6) if ft > .999 else lissage(TETE_P, 6) if ft < .001 else mix(contour(lissage(TETE_P, 6), 60), contour(lissage(TETE_F, 6), 60), ft)
    return ja+g(f"translate({x:.2f} {y:.2f}) rotate({q['buste']+penche:.2f} 0 -56)", homme({**q, 'sans': 1}, c)+g(f"rotate({q['tete']*(1 if ft < .5 else .4)+tete:.2f} 0 -112)", p(poly(T), c)))
H23, PI23, ARR23, TOUR23 = 720, 1150, 52.86, (52.84, 53.06)                     # sa taille, ses pieds (toujours dans le noir), l'arrêt net, le sursaut
def marcheur23(t, c=NN):
    """Il file le long du mur, d'un bon pas. La lumière tombe sur lui : il sursaute et se retourne d'un coup, les épaules en arrière, les bras qui s'écartent, puis il se fige. On ne le voit qu'à partir des genoux."""
    e = H23/138; V = 2.05*MA.PAS*e; x = 540-V*max(0, ARR23-t)+16*(1-math.exp(-max(0, t-ARR23)/.07)); m = 1-rampe(ARR23, ARR23+.14, t); u = (t-TOUR23[0])/(TOUR23[1]-TOUR23[0]); a = PI/2*rampe(0, 1, u); at = PI/2*rampe(-.25, .6, u)
    w = max(0, t-TOUR23[0]); su = (1-math.exp(-w/.06))*math.exp(-w/.30); x -= 16*(1-math.exp(-w/.07)); v = rampe(53.5, 53.9, t)
    return x, lui_face(t, x, PI23-13*su, H23, c, None, v, 0, (MA.JOINT-(540-x)/(2*MA.PAS*e) if t < ARR23 else MA.JOINT, m, a, at, (a, a, 0, 0), -7*su*(1-.5*S(a)), .20*su))
def lui_face(t, x, y, h, c=NN, lum=None, amp=1., dl=7, pas=None):
    """Debout face à nous, vivant, comme `vif` ; avec les jambes de la marche : du 23 au 24, rien ne change de dessin."""
    e = h/138; cyc, m, a, at, pi_, pe, br = pas or (MA.JOINT, 0, PI/2, PI/2, (PI/2, PI/2, 0, 0), 0., 0.); tt = amp*(9*S(.9*t)+5*S(.53*t+1))*.4
    T = lambda s: g(f'translate({x:.1f} {y:.1f}) skewX({amp*(1.0*S(.75*t+.4)+.35*S(1.9*t)):.3f}) scale({e*(1+.006*amp*S(1.7*t)):.5f} {e*(1+.008*amp*S(1.7*t)):.5f})', s); F = lambda q_: corps23(q_, cyc, m, a, at, pi_, tt, pe, br)
    return (g(f'translate({-dl:.1f} {-dl*.6:.1f})', T(F(lum))) if lum else '')+T(F(c))
T23, F23 = 51.55, 53.95                                                          # la lune devient la lanterne ; la lanterne devient le soleil
def lanterne(t):
    """La grande lune du 22 ne s'en va pas : elle s'allume, devient le rond d'une lanterne, fouille le mur, puis tombe sur lui."""
    k = douce(F23, 54.45, t); u = douce(T23+.15, 52.35, t); v = douce(52.50, 53.02, t); x = mix(mix(540, 742, u), 540, v)+(1-v)*u*16*S(4*t); y = mix(mix(330, 560, u), mix(652, 500, k), v); return x, y, mix(mix(312*(1+.04*_f(49.4, 52.4, t)), 330, u), mix(368+5*S(6.1*t), 300, k), v), rampe(T23+.05, 52.25, t), k
def arrestation(t):
    x, y, r, on, k = lanterne(t); X, f = marcheur23(t) if t < F23 else (540, ''); s = '<defs><linearGradient id="bas23" gradientUnits="userSpaceOnUse" x1="0" y1="900" x2="0" y2="1060"><stop offset="0" stop-color="#120607" stop-opacity="0"/><stop offset="1" stop-color="#120607"/></linearGradient></defs>'+(ciel24(t) if k > 0 else R(0, 0, 1080, 1360, NN)); som = marcheur23(t, '#b9705f')[1] if k < 1 else ''
    s += groupe(mur23(0), 1-k) if k < 1 else ''
    s += el(x, y, r*1.42, r*1.42, '#c86a58', op=.09*(1-k)*on)+el(x, y, r*1.18, r*1.18, '#c86a58', op=.22*(1-k)*on)
    de = math.sqrt(max(1, r*r-(YS-y)**2)) if r > abs(YS-y) else 0; dq = rond(x, y, r); d2 = .80*r
    if k <= 0: dq = (f'M{x-de:.1f} {YS}A{r:.1f} {r:.1f} 0 1 1 {x+de:.1f} {YS}Z' if de else dq)+(f'M{x-d2:.1f} {YS}H{x+d2:.1f}A{d2:.1f} {.36*d2:.1f} 0 0 1 {x-d2:.1f} {YS}Z' if y > 440 else '')
    mu = groupe(mur23(1)+el(x, y, r*.62, r*.62, IVO, op=.30)+clip(f'M-20 -20H1100V{YS}H-20Z', g(f'translate({-(x-X)*.25-95:.1f} 0) translate({X:.1f} {PI23}) scale(1.10) translate({-X:.1f} {-PI23})', groupe(som, .55))), 1-k) if k < 1 else ''
    s += (clip(dq, R(0, 0, 1080, 1360, IVO, op=k)) if k > 0 else '')+(clip(dq, R(0, 0, 1080, 1360, '#4a1418')) if on < 1 else '')+groupe(clip(dq, mu), on)
    s += (R(-20, 0, 1120, 1360, 'url(#bas23)', op=1-k) if k < 1 else '')+(ville24(t) if k > 0 else '')+(f if t < F23 else lui24(t))
    for i, (sg, gap, yy, an, e, n) in enumerate(LANCES): u = sort(53.36+.022*n, 53.68+.022*n, t); d = gap+40+900*(1-u)+1000*rampe(F23+.02, 54.42, t)+6*S(5*t+i*2); s += lance(540-sg*d, yy+3*S(4*t+i), an+.6*S(3*t+i), sg, e) if d < 760 else ''
    if t < 52.45:                                                              # 22 → 23 : la lumière de cette lune gagne l'image depuis le rond, sans bord ; la ville endormie devient le mur
        q = douce(T23, 52.4, t); a = lambda u: rampe(u*.55, u*.55+.45, q); _n[0] += 1; i_ = f'm23{_n[0]}'
        s = champs(t)+f'<radialGradient id="g{i_}" gradientUnits="userSpaceOnUse" cx="{x:.1f}" cy="{y:.1f}" r="1250">'+''.join(f'<stop offset="{u}" stop-color="#fff" stop-opacity="{a(u):.3f}"/>' for u in (0, .22, .3, .42, .56, .72, .88, 1))+f'</radialGradient><mask id="{i_}" maskUnits="userSpaceOnUse" x="0" y="0" width="1080" height="1360"><path d="M0 0H1080V1360H0Z" fill="url(#g{i_})"/></mask><g mask="url(#{i_})">{s}</g>'
    return s
from acte1 import ville, foule
def jour24(t): return rampe(54.18, 55.1, t)
def ciel24(t): L = jour24(t); q = lambda c: teinte(NN, c, L); return ciel(q(BRI), q('#c05a47'), t)
def ville24(t):
    """La place monte de sous l'image, encore noire, passe devant le disque, et le jour la prend : rien n'est posé d'un coup."""
    L = jour24(t); q = lambda c: teinte(NN, c, L); m = 1-rampe(53.95, 55.20, t); m2 = 1-rampe(54.05, 55.32, t)
    return dep(0, 1120*m, ville(905, q('#7a2326'), q(BOR), q('#96362f'), fond_=q(BRI), L=L)+R(-100, 900, 1300, 1700, q('#4a1016')))+(dep(0, 700*m2, foule([(985, .62, .8), (1060, .82, .5), (1160, 1.08, .15)], t, q(NUI), q(BOR), q(PEAU))) if t > 54.05 else '')
def lui24(t):
    """On s'approche de lui : la même silhouette, du plan 23 au plan 24. Il respire, il bouge un peu les épaules et la tête."""
    k = douce(F23, 55.1, t); return lui_face(t, 540, mix(PI23, 1990, k), zoom(H23, 1560, k), NN, teinte(NN, BRI, rampe(54.35, 55.0, t)) if t > 54.35 else None, mix(1, 1.15, k)*rampe(53.5, 53.9, t), 7*rampe(54.35, 55.0, t))
def ville_nuit(L): return sym(''.join(maison(x, 1080, w, h, teinte(NN, ENC, L), teinte(NN, NUI, L), NN, i) for x, w, h, i in ((40, 220, 760, 1), (250, 190, 560, 2))))+R(-10, 1080, 1100, 400, teinte(NN, BOR, L))+pg((300, 1080), (780, 1080), (1000, 1400), (80, 1400), c=teinte(NN, BRI, L))


def acte2(t):
    if t < T_FIN: return scene_rue(t)
    if t < 30.42: return scene_cour(t)
    if t < 41.95: return scene_atelier(t)
    if t < 46.55: return flacons(t)
    if t < T23: return champs(t)
    return arrestation(t)
