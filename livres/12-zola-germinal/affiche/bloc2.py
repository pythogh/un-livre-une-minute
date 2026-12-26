"""Plans 6 à 11, animés, dessin net (net.py). Une seule lumière ronde, au milieu, qui ne bouge presque pas : le bout de la galerie, la lampe, la table, la fenêtre du patron, le soleil, le mur du cabaret.
   Le monde change autour d'elle, par les pièces du décor (un cadre de bois, une table, un rideau, un mur). La caméra est calme ; dans chaque plan, une seule chose vit vraiment.
   python3 livres/12-zola-germinal/affiche/bloc2.py <dossier> [début fin]     (8.6 à 21.7 s ; avant 9.6 s, la fin du bloc 1)"""
import bloc1 as B1
from bloc1 import *
from net import *
from net import _dalles
import net as NE, debut as DE
PL = {6: 10.9, 7: 13.1, 8: 14.75, 9: 17.0, 10: 19.3, 11: 21.4}
T6, T7, T8, T9, T10, T11, T12 = 9.26, 11.58, 13.66, 15.82, 18.22, 19.98, 21.64
doux = rampe
def gliss(a, b, t): f = _f_(a, b, t); return f*f*f*(f*(6*f-15)+10)
def _f_(a, b, t): return max(0., min(1., (t-a)/(b-a)))
def vue(q, x, y, k, X=None, Y=None): return g(f'translate({x if X is None else X:.2f} {y if Y is None else Y:.2f}) scale({k:.5f}) translate({-x} {-y})', q)
def rim(P_, dx, dy, c=Y2, op=1): return lisere(P_, dx, dy, c, op)
def astre(x, y, r, c=Y2, k=1., tons=(Y6, Y5, Y4)): return ''.join(el(round(x, 1), round(y, 1), round(r*(1+(q-1)*k), 1), round(r*(1+(q-1)*k), 1), a) for q, a in zip((1.72, 1.42, 1.19), tons))+el(round(x, 1), round(y, 1), round(r, 1), round(r, 1), c)

# ------------------------------------------------------------ 6 · la galerie
VY = F0; EYE, HAUT, LG = FO.KY/FO.KX, 1.75, 1.32                               # l'œil, le plafond au-dessus de l'œil, la demi-largeur : en hauteurs d'homme
def cam6(t): return VIT*(t-8.6)                                                # au pas d'Étienne
ZF = 11.6
def coupe(z): e = KX/z; return 540-LG*e, 540+LG*e, VY-HAUT*e, VY+EYE*e         # gauche, droite, plafond, sol
def ton6(z, a, b): k = max(0, min(1, (z-2.2)/11))**.8; return teinte(a, b, k)
def bout(t):
    """L'ouverture lumineuse, au fond : d'abord exactement la porte de la mine, puis, à mesure qu'on avance, le bout de la galerie. (x, demi-largeur, haut, bas)"""
    z = ZF-cam6(t); e = KX/z; m = FO.ech(FO.ZM, B1.camera(t)); u = gliss(8.8, 10.2, t); return mix(41*m, 1.12*e, u), mix(F0+(676-F0)*m, VY-1.42*e, u), mix(F0+(766-F0)*m, VY+EYE*e, u)
def porte6(t):
    w, h, b = bout(t); r = min(w, (b-h)*.6); return f'M{540-w:.1f} {b:.1f}V{h+r:.1f}A{w:.1f} {r:.1f} 0 0 1 {540+w:.1f} {h+r:.1f}V{b:.1f}Z'
def p6(t, lui_=True, elle=True):
    d = cam6(t); s = fond(C0); w, h, b = bout(t); Zs = [z for z in [i*1.9+.8-d for i in range(12)] if 1.0 < z < ZF-d-.3]; Zs = [ZF-d]+Zs[::-1]
    for z1, z0 in zip(Zs, Zs[1:]+[.95]):                                       # du fond vers nous : le plafond, les parois, le sol, entre deux cadres
        a0, a1, a2, a3 = coupe(z1); b0, b1, b2, b3 = coupe(z0); zm = (z0+z1)/2
        s += p(Q((a0, a2), (a1, a2), (b1, b2), (b0, b2)), ton6(zm, C1, Y6))+p(Q((a0, a3), (a1, a3), (b1, b3), (b0, b3)), ton6(zm, C2, Y5))
        for x0, x1 in ((a0, b0), (a1, b1)):
            s += p(Q((x0, a2), (x1, b2), (x1, b3), (x0, a3)), ton6(zm, C2, Y5))
            for k in range(4): u0, u1 = k/4+.03, (k+1)/4-.03; s += p(Q((x0, mix(a2, a3, u0)), (x1, mix(b2, b3, u0)), (x1, mix(b2, b3, u1)), (x0, mix(a2, a3, u1))), ton6(zm, C3, Y4 if k % 2 else '#7d772c'))
    # le fond : la paroi, l'ouverture
    x0, x1, y0, y1 = coupe(ZF-d); s += p(Q((x0, y0), (x1, y0), (x1, y1), (x0, y1)), Y5)+p(porte6(t), Y2); s += lueur(540, (h+b)/2, w*5.2, Y2, .50+.03*souffle(t))
    # la voie et la lumière couchée sur le sol
    yb = 1400; g_ = lambda y, k: 540+k*(y-VY)/EYE; s += p(Q((g_(b, -.62), b), (g_(b, .62), b), (g_(yb, 1.05), yb), (g_(yb, -1.05), yb)), Y4, op=.42)
    z = .75-(d % .75)
    L = []
    while z < ZF-d: L.append(z); z += .75
    for z in L[::-1]:
        if z > .9: ya, yb_ = VY+KY/z, VY+KY/(z+.24); s += p(Q((g_(ya, -.74), ya), (g_(ya, .74), ya), (g_(yb_, .74), yb_), (g_(yb_, -.74), yb_)), ton6(z, C1, Y5))
    for k in (-.46, .46): s += p(Q((g_(b, k-.022), b), (g_(b, k+.022), b), (g_(1400, k+.030), 1400), (g_(1400, k-.030), 1400)), Y3)
    # Catherine, au fond, devant la lumière ; son wagonnet
    if elle: s += elle_(t)
    # les cadres de bois, et les lampes pendues, une sur deux
    for j, z in enumerate(Zs[1:]):
        a0, a1, a2, a3 = coupe(z); e = KX/z; q = .17*e; c = ton6(z, C1, '#3a3a1e'); cl = ton6(z, C4, Y3)
        s += p(Q((a0-q*.6, a3), (a0+q*.5, a3), (a0+q*.9, a2), (a0-q*.6, a2)), c)+p(Q((a1+q*.6, a3), (a1-q*.5, a3), (a1-q*.9, a2), (a1+q*.6, a2)), c)+p(Q((a0-q, a2-q*.2), (a1+q, a2-q*.2), (a1+q, a2+q*.95), (a0-q, a2+q*.95)), c)
        s += p(Q((a0+q*.38, a3), (a0+q*.5, a3), (a0+q*.9, a2+q), (a0+q*.78, a2+q)), cl)+p(Q((a1-q*.38, a3), (a1-q*.5, a3), (a1-q*.9, a2+q), (a1-q*.78, a2+q)), cl)+p(Q((a0+q*.9, a2+q*.85), (a1-q*.9, a2+q*.85), (a1-q*.9, a2+q*.97), (a0+q*.9, a2+q*.97)), cl)
        n_ = round((z+d-.8)/1.9)
        if n_ % 2 == 1 and z > 1.3: sg = 1 if n_ % 4 == 1 else -1; x = 540+sg*.52*e; an = 3.4*math.sin(t*1.7+n_); s += g(f'rotate({an:.2f} {x:.1f} {a2+q*.9:.1f})', lueur(x, a2+q*.9+.42*e, .95*e, Y2, .34)+tr(f'M{x:.1f} {a2+q*.9:.1f}V{a2+q*.9+.20*e:.1f}', C0, .018*e)+lanterne(x, a2+q*.9+.18*e, .0040*e, t, n_))
    return s+(etienne(t) if lui_ else '')
def elle_(t): return catherine(t, 10.7-cam6(t)-VIT*.35*(t-9.3), -.60)
def etienne(t): return A.lui_(t)
def cadre6(e):
    """Un cadre de bois de la galerie, à la taille e."""
    a0, a1, a2, a3 = 540-LG*e, 540+LG*e, VY-HAUT*e, VY+EYE*e; q = .17*e; c, cl = C1, C4
    return p(Q((a0-q*.6, a3), (a0+q*.5, a3), (a0+q*.9, a2), (a0-q*.6, a2)), c)+p(Q((a1+q*.6, a3), (a1-q*.5, a3), (a1-q*.9, a2), (a1+q*.6, a2)), c)+p(Q((a0-q, a2-q*.2), (a1+q, a2-q*.2), (a1+q, a2+q*.95), (a0-q, a2+q*.95)), c)+p(Q((a0+q*.9, a2+q*.85), (a1-q*.9, a2+q*.85), (a1-q*.9, a2+q*.97), (a0+q*.9, a2+q*.97)), cl)
def entree6(t, a, b):
    """5 → 6 : un cadre de bois sort de la porte éclairée et vient vers nous ; derrière lui, c'est la galerie. Étienne et la lumière ne bougent pas."""
    u = _f_(a, b, t)
    if u >= 1: return p6(t)
    s = A.dessin(t)
    if u <= 0: return s
    e = 25+760*(u*u*(3-2*u))**1.5; a0, a1, a2, a3 = 540-LG*e, 540+LG*e, VY-HAUT*e, VY+EYE*e
    return s+clip(Q((a0, a2), (a1, a2), (a1, a3), (a0, a3)), p6(t, False))+cadre6(e)+p(porte6(t), Y2, op=1 if e < 70 else 0)+etienne(t)
def halo6(t):
    """6 → 7 : la lumière du fond grandit, rond après rond, et prend toute la galerie : d'abord les ronds clairs, puis les sombres."""
    X, Y = P7; v = souffle(t); u = _f_(11.42, 12.24, t); F = 190+1070*(u*u*(3-2*u)); y = mix(745, Y, gliss(10.98, 11.95, t))
    return ''.join(el(X, round(y, 1), round(min(r0, F)*(1+.012*v), 1), round(min(r0, F)*(1+.012*v), 1), c) for r0, c in ((1250, C1), (640, C2), (520, '#25291f'), (420, Y6), (335, Y5), (262, Y4))) if u > 0 else ''
def astre6(t, k):
    """L'ouverture du fond s'arrondit et devient le rond de lumière du plan 7."""
    w, h, b = bout(t); X, Y = P7; R_ = 198*(1+.012*souffle(t)); kk = min(1., k/.38); y, R_ = mix(745, Y, k), mix(w, R_, k); w, h, b = mix(w, R_, kk), mix(h, y-R_, kk), mix(b, y+R_, kk); r = mix(min(w, (b-h)*.6), min(w, (b-h)/2), kk); q = max(.1, r*kk)
    return p(f'M{540-w+q:.1f} {b:.1f}A{q:.1f} {q:.1f} 0 0 1 {540-w:.1f} {b-q:.1f}V{h+r:.1f}A{w:.1f} {r:.1f} 0 0 1 {540+w:.1f} {h+r:.1f}V{b-q:.1f}A{q:.1f} {q:.1f} 0 0 1 {540+w-q:.1f} {b:.1f}Z', Y2)
@functools.lru_cache(None)
def _cath():
    B = [forme([(-4, -84), (-9.4, -81), (-12, -74), (-10.6, -60), (-11.4, -48), (-16, -26, 1), (0, -24.5), (16, -26, 1), (11.4, -48), (10.6, -60), (12, -74), (9.4, -81), (4, -84)]), membre([(0, -82, 3.6), (0, -90, 3.4)])]+[membre([(sg*10, -77, 3.8), (sg*13, -62, 3.2), (sg*12, -47, 2.6)]) for sg in (-1, 1)]
    return fondu(unary_union(B), .35), forme([(-7.6, -86), (-9.6, -93), (-8.4, -101), (0, -106), (8.4, -101), (9.6, -93), (7.6, -86), (0, -83.6)])
def catherine(t, z, x=0.):
    e = KX/z; X, y = 540+x*e, VY+KY/z; k = e*.90/104; jb, (dx, dy, _, ep, _) = W_.de_dos(t*W_.CADENCE/2*.8+.2, 1., C0, largeur=.95, decale=1.4); C_, T_ = (translate(scale(q, k, k, origin=(0, 0)), X+dx*k*.75, y+dy*k*.75) for q in _cath())
    wx, wy = X+1.16*e, y; wa = e*.40; W1 = p(Q((wx-wa, wy-.62*e), (wx+wa, wy-.62*e), (wx+wa*.78, wy-.12*e), (wx-wa*.78, wy-.12*e)), C0)+S([(wx-wa*.95, wy-.61*e, 1), (wx-wa*.5, wy-.78*e), (wx, wy-.84*e), (wx+wa*.5, wy-.76*e), (wx+wa*.95, wy-.61*e, 1)], C0)+tr(f'M{wx-wa:.1f} {wy-.62*e:.1f}H{wx+wa:.1f}', Y2, .02*e)+''.join(el(round(wx+q*wa, 1), round(wy-.08*e, 1), round(.09*e, 1), round(.09*e, 1), C0) for q in (-.5, .5))
    om = p(Q((X-.10*e, y), (X+.10*e, y), (X+.30*e*2.2, y+1.5*e), (X-.30*e*2.2, y+1.5*e)), C0, op=.45)
    return om+W1+g(f'translate({X:.2f} {y:.2f}) scale({k*.75:.4f})', jb)+G_(C_, C0)+G_(T_, Y3)+rim(T_, 0, -max(1, .012*e), Y1)

# ------------------------------------------------------------ 7 · la tartine
P7 = (540, 560)
@functools.lru_cache(None)
def _profils7(): a = place(DE.profil_ombre(False), 172, 640, 3.7, 1); b = place(DE.profil_ombre(True), 908, 655, 3.35, -1); return a, b
@functools.lru_cache(None)
def _bonnet7(): return place(forme([(39, -72, 1), (35, -97), (10, -114), (-19, -112), (-46, -93), (-54, -60), (-43, -28, 1), (-20, -40), (8, -62)]), 908, 655, 3.35, -1)
@functools.lru_cache(None)
def _plis7(): return [place(Polygon([(-20+i*17, -106+abs(i-1)*5), (-16+i*17, -106+abs(i-1)*5), (-24+i*15, -52-i*6), (-26+i*15, -52-i*6)]), 908, 655, 3.35, -1) for i in range(3)]
PAIN = forme([(-92, 46, 1), (-92, -18), (-106, -44), (-90, -76), (-44, -88), (0, -90), (44, -88), (90, -76), (106, -44), (92, -18), (92, 46, 1)])
CAS = [(3, -110), (-10, -74), (9, -50), (-8, -26), (11, 0), (-6, 22), (4, 70)]
@functools.lru_cache(None)
def _pain(sg):
    H = Polygon(CAS+[(sg*170, 70), (sg*170, -110)]).buffer(0); d = PAIN.intersection(H); m = PAIN.buffer(-13).intersection(H); r = random.Random(4); tr_ = ''.join(el(round(q.x, 1), round(q.y, 1), a, a*.7, Y3) for q, a in [(Point(sg*r.uniform(12, 88), r.uniform(-70, 34)), r.uniform(3, 6.5)) for _ in range(14)] if m.buffer(-7).contains(q))
    return G_(translate(d, 0, 9), '#5a4a1c')+G_(d, '#a8872f')+G_(m, Y1)+tr_
def fond7(t, k=1., debut=0):
    """Les ronds de lumière. k : 0 ils sont encore l'ouverture au bout de la galerie, 1 ils remplissent l'image."""
    X, Y = P7; v = souffle(t); u = 1-k; x, y = X, mix(Y-60, 745, u); s = ''
    for r0, c, r1 in ((1250, C1, 60), (640, C2, 66), (520, '#25291f', 72), (420, Y6, 78), (335, Y5, 84), (262, Y4, 90), (198, Y2, 96))[debut:]: r = mix(r0, r1, u)*(1+.012*v); s += el(x, round(y, 1), round(r, 1), round(r, 1), c)
    return s
def p7(t, avec_fond=True):
    X, Y = P7; e = gliss(11.22, 12.12, t)*(1-gliss(13.42, 14.10, t)); out = 1-e; s = fond7(t) if avec_fond else ''
    # les deux profils, noirs, bordés de lumière : elle se penche pour donner, il se penche pour recevoir
    a, b = _profils7(); bo = _bonnet7(); u = gliss(12.45, 13.30, t); w = gliss(12.20, 12.95, t)-.5*gliss(13.0, 13.5, t)
    for P_, q, sg in ((a, u, 1), (b, w, -1)):
        dx_ = -sg*620*out; P_ = translate(rotate(P_, sg*3.2*q, origin=(540-sg*380, 1100)), dx_, 0); s += G_(P_, C0)+rim(P_, sg*7, 0, Y2)
        if sg < 0: B_ = translate(rotate(bo, sg*3.2*q, origin=(540-sg*380, 1100)), dx_, 0); s += G_(B_, Y4)+rim(B_, -10, -3, Y1)+''.join(G_(translate(rotate(z_, sg*3.2*q, origin=(920, 1100)), dx_, 0), '#6f6927') for z_ in _plis7())
    # la lampe pendue : elle se balance lentement, la flamme vit
    s += g(f'translate(0 {-760*out:.1f}) rotate({1.9*math.sin(t*1.8):.2f} {X} -200)', tr(f'M{X} -740V{Y-196}', C0, 7)+lanterne(X, Y-200, 2.5, t))
    # la caisse, et la tartine : elle se rompt, une moitié glisse vers lui
    bas = 430*out; s += f'<g transform="translate(0 {bas:.1f})">'+p(Q((150, 1010), (930, 1010), (1040, 1120), (40, 1120)), Y3)+p(Q((300, 1010), (780, 1010), (850, 1120), (230, 1120)), Y2)+p('M40 1120H1040V1400H40Z', C2)+''.join(p(f'M40 {y}H1040v7H40Z', C0) for y in (1206, 1296))+p('M40 1120H1040v8H40Z', Y1)
    k = gliss(12.25, 12.62, t); dx = -430*gliss(12.55, 13.38, t); x0, y0 = 690, 1034
    for sg, x, an in ((1, x0+12*k, 3*k), (-1, x0-26*k+dx, -5*k*(1-gliss(13.0, 13.38, t)))): s += el(round(x+sg*46, 1), y0+50, 66, 9, Y5)+g(f'translate({x:.1f} {y0:.1f}) rotate({an:.2f} {sg*46} 46)', _pain(sg))
    r = random.Random(2)
    for i in range(9): t0 = 12.28+r.random()*.35; q = t-t0; xx = x0+r.uniform(-14, 14); yy = min(1080+r.uniform(-8, 16), y0-40+r.uniform(0, 60)+900*max(0, q)**2); s += el(round(xx+r.uniform(-60, 40)*min(1, max(0, q)*2.4), 1), round(yy, 1), 4, 3, Y1) if q > 0 else ''
    return s+'</g>'+ombre_bords(.6*e)

# ------------------------------------------------------------ 8 · dix bouches, un pain
P8, RT = (540, 600), 262
GENS8 = ['casquette', 'chignon', 'casquette', 'nu', 'tresse', 'bonnet', 'nu', 'tresse', 'casquette', 'cheveux']; TAILLE = [2.05, 1.9, 2.0, 1.6, 1.55, 1.8, 1.45, 1.6, 1.95, 1.75]
def angle8(i): return math.tau*i/10-math.pi/2
@functools.lru_cache(None)
def _salle8():
    """Le sol, vu d'aplomb : de grands carreaux, éclairés en ronds autour de la table."""
    X, Y = P8; s = fond(C0); r = random.Random(6)
    for i in range(-1, 11):
        for j in range(-1, 14):
            x, y = i*108-0, j*108-24; d = math.hypot(x+54-X, y+54-Y); q = d+r.uniform(-26, 26); c = Y4 if q < 330 else Y5 if q < 440 else Y6 if q < 560 else C3 if q < 680 else C2 if q < 800 else C1; s += p(f'M{x+3} {y+3}h102v102h-102Z', teinte(c, C0, r.uniform(0, .10)))
    return s
def p8(t):
    X, Y = P8; v = souffle(t); s = _salle8(); rot = 5*(t-14.7)
    q = ''
    for i in range(10):                                                        # les ombres, longues, qui respirent avec la flamme
        a = angle8(i)+.02*v; k = TAILLE[i]; ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux; x, y = X+350*ux, Y+350*uy; w0, w1, L = 26*k, 62*k, 330*k*(1+.02*v); q += p(poly([(x+nx*w0, y+ny*w0), (x+nx*w1+ux*L, y+ny*w1+uy*L), (x-nx*w1+ux*L, y-ny*w1+uy*L), (x-nx*w0, y-ny*w0)]), C0, op=.62)
    q += el(X, Y+10, RT+10, RT+10, C0, op=.7)+el(X, Y, RT, RT, '#6d5f24')+el(X, Y, RT-7, RT-7, Y3)+clip(rond(X, Y, RT-7), ''.join(p(f'M{X-RT} {Y-RT+k*88+2}h{2*RT}v3h{-2*RT}Z', Y4) for k in range(7))+el(X, Y, round(205*(1+.014*v), 1), round(205*(1+.014*v), 1), Y2)+''.join(p(f'M{X-RT} {Y-RT+k*88+2}h{2*RT}v3h{-2*RT}Z', Y3) for k in range(7))+el(X, Y, round(128*(1+.02*v), 1), round(128*(1+.02*v), 1), Y1))
    # les bols
    for i in range(10): a = angle8(i); x, y = X+202*math.cos(a), Y+202*math.sin(a); q += el(round(x+5*math.cos(a), 1), round(y+5*math.sin(a), 1), 37, 37, Y5)+el(round(x, 1), round(y, 1), 35, 35, C2)+el(round(x, 1), round(y, 1), 29, 29, S2)+el(round(x+3*math.cos(a), 1), round(y+3*math.sin(a), 1), 23, 23, S4)
    # le pain : une seule miche ; elle s'ouvre en dix parts, une par bol
    q += el(X, Y, 74, 74, '#8a6d24'); R_ = 68
    for i in range(10):
        a = angle8(i); t0 = 14.18+.045*((i*3) % 10); u = gliss(t0, t0+.85, t); D = 202*u; h = math.pi/10*(1-.06*min(1, u*8)); P_ = [(0, 0)]+[(R_*math.cos(b), R_*math.sin(b)) for b in [-h+2*h*j/8 for j in range(9)]]; P2 = [(8, 0)]+[((R_-10)*math.cos(b), (R_-10)*math.sin(b)) for b in [-h*.86+2*h*.86*j/8 for j in range(9)]]
        k = 1+.35*math.sin(math.pi*u)-.12*u; off = -40*u; cx = X+(D+off*k)*math.cos(a); cy = Y+(D+off*k)*math.sin(a); q += g(f'translate({cx+7*math.sin(math.pi*u):.1f} {cy+16*math.sin(math.pi*u):.1f}) rotate({math.degrees(a):.1f}) scale({k:.3f})', p(poly(P_), C0, op=.35)) if 0 < u < 1 else ''
        q += g(f'translate({cx:.1f} {cy:.1f}) rotate({math.degrees(a)+40*u*(1 if i % 2 else -1):.1f}) scale({k:.3f})', p(poly(P_), '#b08a2e')+p(poly(P2), Y0 if u > .02 else '#d9b44a'))
    if t < 14.3: q += g('', ''.join(tr(f'M{X-40*math.cos(b):.1f} {Y-40*math.sin(b):.1f}L{X+40*math.cos(b):.1f} {Y+40*math.sin(b):.1f}', '#8a6d24', 5) for b in (.6, 2.17)), 1-lin(t, 14.1, 14.3))
    for i in range(10):                                                        # les dix : ils se penchent quand le pain arrive
        a = angle8(i); k = TAILLE[i]; C_, T_ = JA_.dessus(GENS8[i]); f = lambda P_, dd: translate(rotate(scale(P_, k, k, origin=(0, 0)), math.degrees(a)-90+180+90*0, origin=(0, 0)), X+(352-dd)*math.cos(a), Y+(352-dd)*math.sin(a)); u = gliss(14.7+.03*i, 15.3+.03*i, t); C_ = f(C_, 9*u); T_ = f(T_, 20*u); lx, ly = -6*math.cos(a), -6*math.sin(a)
        q += G_(C_, C0)+rim(C_, lx, ly, Y2)+G_(T_, Y3 if GENS8[i] == 'bonnet' else C3)+rim(T_, lx*.8, ly*.8, Y1)
    return g(f'rotate({rot:.3f} {X} {Y})', vue(s, X, Y, 1.16)+q)+ombre_bords(.7)
import jaune as JA_

# ------------------------------------------------------------ 9 · la paie
P9 = (540, 440)
@functools.lru_cache(None)
def _patron():
    P_ = [forme([(-60, -250, 1), (-54, -372, 1), (0, -378), (54, -372, 1), (60, -250, 1)]), forme([(-108, -250), (-58, -262), (58, -262), (108, -250), (58, -236), (-58, -236)]), forme([(-52, -244), (52, -244), (56, -196), (44, -150), (0, -128), (-44, -150), (-56, -196)]), membre([(0, -150, 30), (0, -112, 40)]), forme([(-34, -128), (-130, -96), (-184, -30), (-206, 110), (-212, 300, 1), (212, 300, 1), (206, 110), (184, -30), (130, -96), (34, -128)])]
    return translate(scale(fondu(unary_union(P_), 3), 1.24, 1.24, origin=(0, 0)), 540, 600)
PILES = [(170, 15, 15), (318, 15, 10), (466, 15, 6), (614, 15, 3), (762, 15, 1)]
def sou(x, y, c=1.): return el(round(x, 1), round(y+9, 1), 54, 15, Y5)+p(f'M{x-54:.1f} {y:.1f}h108v9h-108Z', Y5)+el(round(x, 1), round(y, 1), 54, 15, Y2)+el(round(x, 1), round(y, 1), 39, 9.6, 'none', Y4, 3)
def rideau(o):
    """Le rideau du bureau, en deux pans. o : 0 fermé, 1 ouvert."""
    s = ''
    for sg in (-1, 1): s += g(f'translate({sg*585*o:.1f} 0)', p('M-40 0H542V1400H-40Z' if sg < 0 else 'M538 0H1120V1400H538Z', C1)+''.join(p(f'M{x} 0h45v1400h-45Z', C2)+p(f'M{x+45} 0h5v1400h-5Z', C0) for x in (range(-36, 500, 90) if sg < 0 else range(540, 1110, 90))))
    return s
def patron9(dy): P_ = translate(_patron(), 0, dy); return G_(P_, C0)+rim(P_, 0, -6, Y2)
def comptoir9(t, dy=0.):
    s = p('M-10 950H1090V1108H-10Z', Y4)+p(Q((230, 950), (850, 950), (960, 1108), (120, 1108)), Y3)+p('M-10 1108H1090v16H-10Z', Y1)+p('M-10 1124H1090V1400H-10Z', C2)+''.join(p(f'M{x} 1150h150v230h-150Z', C1) for x in range(15, 1080, 180))
    # le sac de la Compagnie : les sous y montent en ruban, un par un
    sx, sy = 944, 866; g_ = 1+.10*gliss(16.7, 18.0, t); sac = S([(-34, -128, 1), (-24, -96), (-84, -58), (-104, 24), (-92, 116), (-40, 132), (40, 132), (92, 116), (104, 24), (84, -58), (24, -96), (34, -128, 1), (0, -118)], C0)+tr('M-26 -98Q0 -86 26 -98', Y3, 9)+tr('M-86 -52Q-108 24 -92 108', Y3, 5)+el(0, 34, 34, 34, 'none', Y4, 6)
    vol = []; n_ = 0
    for j, (x, a, b) in enumerate(PILES):
        base = 1056; reste = a
        for i in range(a-1, b-1, -1):
            t0 = 16.50+.019*n_; n_ += 1; T_ = .74; u = _f_(t0, t0+T_, t)
            if u > 0: reste -= 1
            if 0 < u < 1: w = u*u*(3-2*u); x0, y0 = x, base-i*17; cx, cy = (x0+sx)/2-40, min(y0, 700)-230; vol.append(((1-w)**2*x0+2*w*(1-w)*cx+w*w*sx, (1-w)**2*y0+2*w*(1-w)*cy+w*w*(sy-120), 1-.45*w))
        s += p(Q((x-40, base+16), (x+46, base+6), (x+70+reste*5, base-20), (x+30+reste*5, base-24)), Y5, op=.8)+''.join(sou(x, base-i*17) for i in range(reste))
    s += ''.join(vue(sou(0, 0), 0, 0, k, a, b) for a, b, k in vol)+g(f'translate({sx} {sy+132}) scale({g_:.3f} {1+.5*(g_-1):.3f}) translate(0 -132)', sac)
    # devant, de dos, ceux qui attendent leur paie
    for i in range(9): x = 60+i*120; P_ = place(B1._corps()[(i*5) % 14][0], x, 1232+12*math.sin(i*2.1)+3*math.sin(t*1.5+i*1.9), 1.40); s += G_(P_, C0)+rim(P_, 0, -4, Y3)
    return g(f'translate(0 {dy:.1f})', s) if dy else s
def astre9(t): X, Y = P9; return lueur(X, Y, 640, Y3, .42)+astre(X, Y, 268, Y2, 1+.02*souffle(t, 1))
def p9(t): return rideau(0)+astre9(t)+patron9(0)+comptoir9(t)+ombre_bords(.5)

# ------------------------------------------------------------ 10 · la roue s'arrête
P10, Z10 = (540, 500), 2.0
EXT = [(i*7) % 15 for i in range(15)]
def tour_(t): T0, T1 = 17.6, 19.35; u = min(max(t-T0, -.5), T1-T0); return 62*(u-u*u/(2*(T1-T0)))
@functools.lru_cache(None)
def _sol10(): return FO.cour(0.)+NE.sol(0.)
@functools.lru_cache(None)
def _ciel10(): return M.ciel(r=0, bas=1240, nuages=True)
def p10(t, dy=0., milieu=None, neige=1.):
    jaune(); X, Y = M.SX, M.SY; n = FO.A1; F_ = FO.FEN; alu = [q for i, q in enumerate(F_) if t < 18.75+EXT[i]*.065]; FO.FEN = alu; w0 = .16+t*.62; m = FO.mine(t); FO.FEN = F_
    ray = lambda b: ''.join(tr(f'M{X+12*math.cos(q):.1f} {Y+12*math.sin(q):.1f}L{X+86*math.cos(q):.1f} {Y+86*math.sin(q):.1f}', n, 5) for q in [i*math.tau/10+b for i in range(10)]); assert ray(w0) in m; m = m.replace(ray(w0), ray(math.radians(tour_(t))+.3))+FO.fen([q for q in F_ if q not in alu], '#0d1316')
    s = _ciel10()+(milieu or astre(*P10, 262, Y2))+g(f'translate({P10[0]} {P10[1]+12+dy:.1f}) scale({Z10}) translate({-X} {-Y})', m+_sol10()); r = random.Random(4)
    for i in range(70): x, y0, v, q = r.uniform(-20, 1100), r.uniform(0, 1400), r.uniform(60, 120), r.choice((2.5, 3.5, 5)); s += el(round(x+16*math.sin(t*.9+i), 1), round((y0+v*t) % 1400-20, 1), round(q*neige, 2), round(q*neige, 2), S0 if i % 3 else N[0])
    return s+ombre_bords(.45)

# ------------------------------------------------------------ 11 · le chef
P11 = (540, 520)
@functools.lru_cache(None)
def _rangs11():
    X, Y = P11; L = []; r = random.Random(5); y = -12; j = 0
    while y < 1400:
        x = -60-(48 if j % 2 else 0); q = p(f'M-60 {y-1}H1140V{y+45}H-60Z', C0)
        while x < 1100: d = math.hypot(x+46-X, (y+22-Y)*.92)+r.uniform(-16, 16); c = Y2 if d < 250 else Y3 if d < 350 else Y4 if d < 455 else Y5 if d < 570 else Y6 if d < 690 else C2; q += p(f'M{x+2} {y+2}h92v40h-92Z', teinte(c, C0, r.uniform(0, .07))); x += 96
        L.append(q); y += 44; j += 1
    return L
def mur11(t, a, b):
    """Le mur se monte rang par rang, de bas en haut, un rang par la gauche, un rang par la droite."""
    L = _rangs11(); n = len(L); D = .55; s = ''
    for j, q in enumerate(L):
        t0 = a+(b-a-D)*max(0, 23-j)/23; u = _f_(t0, t0+D, t); u = 1-(1-u)**3
        if u > 0: s += q if u >= 1 else g(f'translate({(1-u)*1160*(1 if j % 2 else -1):.1f} 0)', q)
    return s
@functools.lru_cache(None)
def _chef(): return DE.orateur((16, 10), (-24, 26))
def p11(t): return fond(C0)+mur11(t, 0, 1)+scene11(t)+ombre_bords(.55)
def scene11(t, dy=0.):
    u = gliss(20.50, 21.52, t); v = souffle(t, 2); k = mix(2.0, 7.4, u)*(1+.006*v*u); O = place(_chef(), 540, 905, k); s = G_(O, '#20230f', .80) if u > 0 else ''
    s += p('M-10 905H1090V1400H-10Z', C1)+p('M-10 905H1090v7H-10Z', Y3)
    s += p(Q((380, 890), (700, 890), (726, 916), (354, 916)), Y2)+p('M354 916H726v16H354Z', C0)+p('M382 932h20v130h-20ZM678 932h20v130h-20Z', C0); F = place(_chef(), 540, 902, 2.0); s += G_(F, C0)+rim(F, -3, -2, Y1)
    s += lueur(430, 868, 120, Y1, .55)+lanterne(430, 822, .80, t, 3)
    for j, (y, k, n) in enumerate(((998, .74, 15), (1056, .98, 13), (1136, 1.26, 10), (1240, 1.62, 8))):
        for i in range(n): x = 540+(i-(n-1)/2+(.25 if j % 2 else -.25))*1180/n; P_ = place(B1._corps()[(i*5+j*3) % 14][0], x+2*math.sin(t*1.1+i+j), y+2.4*math.sin(t*1.6+i*1.7+j), k); s += G_(P_, C0)+rim(P_, (540-x)/160, -3.2*k, Y3 if j < 2 else Y4)
    return g(f'translate(0 {dy:.1f})', s) if dy else s

# ------------------------------------------------------------ les passages : la lumière reste, le décor change autour d'elle
def dessin6(t):
    jaune()
    if t < 10.4: return entree6(t, 8.72, 9.95)
    if t < 13.42:                                                              # 6 → 7 : la lumière du fond reste et grandit ; les deux profils entrent
        if t <= 10.98: return p6(t)
        if t >= 12.24: return p7(t)
        o = astre6(t, gliss(10.98, 11.95, t)); h = halo6(t); return p6(t, False, False)+o+elle_(t)+etienne(t)+(h+o if h else '')+p7(t, False)
    if t < 15.30:                                                              # 7 → 8 : ils s'écartent, la lampe remonte ; le rond de lumière se resserre et c'est la table
        k = gliss(13.42, 14.20, t); s = p8(t)
        if k < 1: r = 1250*(1-k); s += clip(rond(540, 600, r), g(f'translate(0 {100*gliss(13.42, 13.95, t):.1f})', fond7(t))) if r > 1 else ''; s += p7(t, False)
        return s
    if t < 17.85:                                                              # 8 → 9 : la lumière gagne la table, le rideau se ferme, le patron et son comptoir montent devant
        a, c, e = gliss(15.30, 15.75, t), gliss(15.45, 16.10, t), gliss(15.72, 16.50, t)
        if e >= 1: return p9(t)
        v = 1+.02*souffle(t, 1); y = mix(P8[1], P9[1], gliss(15.6, 16.3, t)); r = mix(0, 268, a); h = gliss(15.65, 16.3, t)
        return p8(t)+(rideau(1-c) if c > 0 else '')+(lueur(540, y, 640, Y3, .42*h) if h > 0 else '')+astre(540, y, r, Y2, h*v)+patron9(1270*(1-e))+comptoir9(t, 640*(1-e))+ombre_bords(.5)
    if t < 19.0:                                                               # 9 → 10 : ils redescendent, le rideau s'ouvre sur la nuit ; le rond devient le soleil, la mine monte devant
        e, c, m = gliss(17.85, 18.50, t), gliss(17.95, 18.62, t), gliss(18.0, 18.75, t)
        mil = (rideau(c) if c < 1 else '')+(lueur(540, 440, 640, Y3, .42*(1-c)) if c < 1 else '')+astre(540, mix(P9[1], P10[1], m), mix(268, 262, m), Y2); return p10(t, 960*(1-m), mil)+(patron9(1270*e)+comptoir9(t, 640*e) if e < 1 else '')
    if t >= 20.62: return p11(t)                                               # 10 → 11 : la mine s'enfonce, le mur du cabaret se monte devant le soleil, la salle monte
    m, n = gliss(19.50, 20.30, t), gliss(19.85, 20.58, t)
    if m <= 0: return p10(t)
    return p10(t, 960*m, astre(*P10, 262, Y2)+mur11(t, 19.55, 20.56), 1-_f_(19.5, 19.95, t))+scene11(t, 720*(1-n))
if __name__ == '__main__':
    a = sys.argv[1:]
    if a[1:2] == ['planches']: rendre(lambda t: {6: p6, 7: p7, 8: p8, 9: p9, 10: p10, 11: p11}[int(t)](PL[int(t)]), a[0], 6, 12, instants=range(6, 12))
    else: rendre(dessin6, a[0], *(map(float, a[1:3]) if len(a) > 2 else (8.6, 21.72)))
