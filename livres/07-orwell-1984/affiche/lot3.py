"""Livre 7 · lot 3, plans 16 à 27 (38,4 à 65 s).
15 → 16 la caméra monte au tableau · 16 → 18 il tombe, l'écran prend la pièce · 18 → 19 l'image se déchire entre eux et découvre la salle · 19 → 23 une seule scène, la lumière agit
23 → 24 le ruban ne bouge pas, on descend · 24 → 25 la porte s'ouvre · 25 → 27 la cage vient à nous"""
import sys
from lot2 import *
from lot2 import _f, _pts
import lot2 as L2
from shapely.geometry import LineString, Polygon as Pg, box
from shapely.ops import unary_union
from shapely import affinity
import cage as CG
import zero as ZR
import regard as RG
import salle101 as S1
from cage import table3d
from volume import *
MOT = L2.MOT


# ------------------------------------------------------------ 16 à 18 : le tableau, puis l'écran
def oeil18(t):
    """L'œil du poste caché : il s'ouvre quand la gravure tombe, nous voit, puis descend sur eux et passe de l'un à l'autre."""
    x, y = RG.suit(t, [(41, 0, -10), (42.25, -34, 70, .5), (43.15, 46, 72), (43.75, -30, 72), (44.40, 88, 40)]); ou = rampe(41.62, 41.95, t)-.8*max(0, S(math.pi*_f(43.30, 43.54, t)))
    return oeil(.93*ou-.0011*max(0, y)*ou, 150+RG.pupille(t)+26*(1-rampe(41.7, 42.3, t)), fond(NO), t, 1, x, y)
def ecran_mur(a, v=0., t=0.):
    """Le poste caché derrière la gravure, le même que chez Winston. a : lumière qui déborde ; v : la voix, elle bat."""
    if a <= 0: return ''
    e = 10+16*v; n = 1-rampe(41.47, 41.78, t); s = lueur(246, -560, 580, 716, 420*a, 'gT')
    if n > 0: m = 1-n; s += p(cadre(mix(246-e*a, 276, m), mix(-560-e*a, -318, m), mix(580+2*e*a, 520, m), mix(716+2*e*a, 440, m)), teinte(TU, PA, .3+.6*v))      # la lumière cerne la gravure ; quand elle tombe, elle se referme derrière le poste
    return s+(RG.poste(284, -310, .467, oeil18(t), t, .9) if t > 41.3 else '')
def piece(t):
    """La chambre du plan 15, entière : table, porte, les deux amants, le vieil homme."""
    a = .55*rampe(39.45, 39.95, t)+.45*rampe(41.44, 41.95, t); v = mix(max([math.exp(-6*(t-x))*rampe(x-.07, x, t) for x in (40.54, 40.62, 41.10, 41.38)]), .6+.1*S(9*t), rampe(41.40, 41.9, t))
    u = max(0, t-41.46); chute_ = 5000*u*u; rot = 9*sort(0, .2, u)+16*rampe(.1, .5, u); tremble = 5*v*S(60*t)*(39.5 < t < 41.47)
    k = rampe(41.5, 42.15, t); T_ = f'translate({tremble:.1f} {min(chute_, 3000):.1f}) rotate({rot:.1f} 330 -540)'
    s = virer(L2.chambre15(t, couple=t < 41.55, tableau=T_, derriere=ecran_mur(a, v, t)), k)
    return s
CX18, AX, AY = -874, -964, 215                                  # le pan de mur nu ; eux, au premier plan, sous l'écran
def amants(t, qui='wj'):
    s = ''
    if 'w' in qui: s += g(f'translate({-60+2*S(1.3*t):.1f} 1600) scale(2.15)', winston()+tr('M-34 -322Q0 -306 34 -322', '#39404d', 4)+lisere(TC, 1))
    if 'j' in qui: s += g(f'translate({196+2*S(1.3*t+1):.1f} 1600) scale(2.12)', julia(t=t)+p('M42 -304C58 -294 66 -262 66 -214L61 -214C60 -258 54 -286 38 -298Z', TC))
    return g(f'translate({AX} {AY+1000*(1-sort(41.75, 42.85, t)):.1f})', s)


# ------------------------------------------------------------ 25 à 27 : la pièce, l'ombre qui change, la cage
def U(*G): return unary_union([LineString(a).buffer(r) if len(a) > 1 else Point(a[0]).buffer(r) for a, r in G])
def _formes():
    n = lambda P: [q[:2] for q in lissage([tuple(a) for a in P], 6)][:-5]
    bo = Pg([(-190, -250), (190, -250), (206, 40), (-206, 40)]).buffer(12)
    ar = [Point(0, -120).buffer(92), affinity.scale(Point(0, -250).buffer(124), 1, 1.12)]
    for sg in (-1, 1):
        for a, b, c in (((60, -170), (250, -330), (390, -90)), ((70, -140), (290, -210), (440, 40)), ((70, -110), (250, -60), (330, 130)), ((50, -80), (150, 20), (170, 170))): ar.append(LineString([(sg*a[0], a[1]), (sg*b[0], b[1]), (sg*c[0], c[1])]).buffer(15))
    ar = unary_union(ar)
    se = unary_union([LineString(n([(-330, 90, 1), (-200, 130), (0, 60), (190, 120), (290, 40), (200, -60), (0, -50), (-140, -110), (-120, -230), (0, -290), (70, -380, 1)])).buffer(38), affinity.rotate(affinity.scale(Point(110, -410).buffer(62), 1.35, .8), 25), LineString([(170, -400), (250, -370)]).buffer(6), LineString([(250, -370), (290, -390)]).buffer(5), LineString([(250, -370), (286, -346)]).buffer(5)])
    ra = unary_union([Pg(n([(-250, 90, 1), (-270, -40), (-180, -190), (0, -230), (130, -200), (230, -150), (330, -60), (372, -16, 1), (330, 14), (220, 30), (200, 92, 1)])), affinity.rotate(affinity.scale(Point(150, -222).buffer(50), .8, 1.1), 20), affinity.rotate(affinity.scale(Point(212, -188).buffer(36), .8, 1.15), 25), LineString(n([(-240, 60, 1), (-340, 96), (-430, 40), (-470, -90), (-420, -190, 1)])).buffer(13), LineString([(120, 80), (150, 104)]).buffer(18), LineString([(-160, 86), (-110, 104)]).buffer(20)])
    return [np.asarray(contour(list(G.buffer(.1).exterior.coords)[:-1])) for G in (bo, ar, se, ra)]
FORMES = _formes(); BOULE = np.asarray(contour([(178*C(a), -128+132*S(a)) for a in np.linspace(0, math.tau, 80, endpoint=False)]))
def ombre25(t):
    T = ((59.16, 59.62, 1, 2), (60.20, 60.68, 2, 3))      # dès le début une bête : une ombre de cage ne se comprenait pas
    f = FORMES[1]
    for a, b, i, j in T:                                        # la bête se ramasse en boule, puis la suivante se déplie : jamais de forme cassée
        if t >= a: m = (a+b)/2; f = FORMES[i]*(1-rampe(a, m, t))+BOULE*rampe(a, m, t) if t < m else BOULE*(1-rampe(m, b, t))+FORMES[j]*rampe(m, b, t)
    y = f[:, 1:]; return f+np.c_[7*np.sin(3*t+y/90), 5*np.sin(2.4*t+f[:, :1]/110)]
CY = 850
def salle101(t, rec=1.):
    """Le mur, l'ombre de la bête du côté opposé à la lampe, les tuyaux, le sol."""
    a = S1.balance(t); vide = 1-rampe(64.6, 65.3, t); s = p(cadre(-2500, -2500, 6000, 6000), TU) if vide < 1 else ''
    s += S1.mur101(t) if vide >= 1 else g('', S1.mur101(t), round(vide, 3))      # la salle se vide avant que la rue n'arrive
    f = ombre25(t)+np.array([[-95*a+1500*rampe(61.25, 62.05, t)**2, -14*abs(a)]]); f = f+np.c_[-.16*a*f[:, 1], 0*f[:, 1]]; k = 1.02+.03*S(1.3*t); P = [(540+x*k, 600+y*k) for x, y in f]
    s += p(poly([(540+(x-540)*1.035-16*a, 480+(y-480)*1.035) for x, y in P]), '#071518', op=.34)+p(poly(P), '#050f12')
    return s+(S1.devant101(t) if vide >= 1 else g('', S1.devant101(t), round(vide, 3)))


# ------------------------------------------------------------ le montage
def dessin(t):
    if t < 38.4: return L2.dessin(t)
    if t < 47.0:                                                # 16 à 19, une seule pièce
        a = douce(38.4, 39.8, t); b = rampe(41.62, 42.75, t); c = douce(42.95, 44.4, t)
        z = mix(mix(mix(1.05, 1.0, a)*(1+.07*_f(39.5, 41.7, t)), .85, b), .88, c); cx = mix(540, CX18, a); cy = mix(mix(640, 425, a), 829, b); sy = mix(640, 680, a); ch = amorti(t-41.86, 26, 7, 46)
        T_ = f'translate(540 {sy+ch:.1f}) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})'; base = piece(t)
        if t < 44.42: return g(T_, base+(amants(t) if t > 41.5 else ''))
        return separation(t, z, cx, cy, T_, base)
    if t < 55.35:                                               # 20 à 23
        s = salle20(t); k = douce(48.3, 49.95, t)*(1-douce(49.95, 50.8, t)); r_ = trap(53.4, 55.3, t, .3); xw, yw = ruban_pos()
        z = zoom(lent(t)+.30*k, 2.6, r_); q = 1-1/(z) if r_ > 0 else 0; q = 1-(1-(z-1.09)/(2.6-1.09))*1/z*1.09 if r_ > 0 else 0
        cx, cy = mix(540, 300, k), mix(680, 640, k)
        return cam20(cx, cy, xw, yw, q, z, r_, s)
    if t < 58.05: return scene24(t)                             # 24
    if t < 65.05: return scene25(t, False)                      # 25 à 27


FO20 = 1270
def ruban_pos():
    X, Y = PI.V3(-2.0, 0, 8.2); k = FO20/8.2*1.76/400; return X+k*.9*74, Y-k*150
def lent(t): return 1+.09*_f(44.42, 53.5, t)
def separation(t, z, cx, cy, T_, base):
    """19 → 20 : une seule ombre fait tout. Elle entre par la droite, avale Julia puis la chambre ; quand elle se retire, on est dans la salle carrelée et l'ombre est un homme."""
    Kw = 2.15*z; X0, Y0 = 540+z*(AX-60+2*S(1.3*t)-cx), 680+z*(1600+AY-cy); X1, Y1 = PI.V3(-2.0, 0, 8.2); K1 = FO20/8.2*1.76/400; e = _f(44.75, 46.98, t); e = e*e*e*(e*(6*e-15)+10)
    X, Y, K = mix(X0, X1, e), mix(Y0, Y1, e), zoom(Kw, K1*lent(47.0), e); L_ = lent(47.0); X, Y = mix(X0, 540+L_*(X1-540), e), mix(Y0, 680+L_*(Y1-680), e); Z = K/K1
    pose = lambda s: g(f'translate({X:.2f} {Y:.2f}) scale({Z:.4f}) translate({-X1:.2f} {-Y1:.2f})', s)
    o = _f(44.42, 45.24, t); ru = _f(44.62, 45.50, t); h = rampe(44.46, 44.95, t)
    moi = g(f'translate({X:.2f} {Y:.2f}) scale({K:.4f})', winston()+tr('M-34 -322Q0 -306 34 -322', '#39404d', 4)+(g('', clip(cadre(30, -340, 60, 62), lisere(TC, 1)), round(1-h, 3)) if h < 1 else '')+(g('', lisere(TC), round(h, 3)) if h > 0 else ''))
    # la ceinture de Julia : elle disparaît, sa ceinture reste ; le même ruban glisse jusqu'à son poignet
    bx, by, Kb = 540+z*(AX+196+2*S(1.3*t+1)-cx), 680+z*(1600+AY-cy), 2.12*z; u = ru*ru*ru*(ru*(6*ru-15)+10); fA, fB = forme_svg(CEINT)*Kb+[bx, by], forme_svg(g('scale(.9 1)', noeud(t)))*K+[X, Y]; f = mix_formes(fA, fB, u); f[:, 1] += np.sin(f[:, 0]/24+9*t)*7*S(math.pi*u); r_ = rampe(45.34, 45.5, t); dq = 1-rampe(44.42, 44.60, t)
    ruban = p(poly(f), VE)+(g(f'translate({bx:.2f} {by:.2f}) scale({Kb:.4f})', CEINT, round(dq, 3)) if dq > 0 else '')+(g(f'translate({X:.2f} {Y:.2f}) scale({K:.4f})', g('scale(.9 1)', noeud(t)), round(r_, 3)) if r_ > 0 else '')
    if o >= 1: q = zoom(5.2, 1, sort(45.24, 46.75, t)); return pose(salle20(t, gros=q)) if t >= 45.5 else pose(salle20(t, lui=False, gros=q))+moi+ruban
    q = o*o*(3-2*o)*.6+o*.4; G = PI.silhouette_party(0, 0); k = mix(330, 960, q*q); gx, gy = mix(2240, 560, q), mix(1050, 960, q); F = lambda P, d=0: poly([(gx+(x-1.9)*k-d, gy-(y-2.2)*k) for x, y in P])
    s = g(T_, base+g(f'translate({AX+196+2*S(1.3*t+1):.1f} {1600+AY}) scale(2.12)', julia(ceinture=False, t=t)+lisere_j())); H_ = list(G.exterior.coords)[:-1]
    return s+p(F(H_, 60), '#05080b', op=.35)+clip(F(H_), pose(PI.plan20(t, lui=False, noir=True)))+moi+ruban
def lisere_j(): return p('M42 -304C58 -294 66 -262 66 -214L61 -214C60 -258 54 -286 38 -298Z', TC)
def salle20(t, lui=True, gros=1.):
    b = _f(46.45, 47.85, t); d = _f(47.70, 48.25, t)*1.0; m = 0; fo = rampe(49.95, 50.2, t)*(1-rampe(52.0, 52.8, t))
    w = _f(50.5, 51.0, t)*(1-_f(51.9, 52.6, t)); x = .55*S(3.4*(t-50.5))*w+.03*S(1.5*t); du = rampe(50.75, 51.25, t)*(1-rampe(52.2, 52.9, t))
    return PI.plan20(t, b, d, m, x, du, fo, rampe(52.2, 53.9, t)**1.5, lui=lui, gros=gros)
def cam20(cx, cy, xw, yw, q, z, r_, s): return g(f'translate(540 {mix(680, 640, r_):.1f}) scale({z:.4f}) translate({-mix(cx, xw, q):.2f} {-mix(cy, yw-100, q):.2f})', s)
def scene23(t, lui=True):
    """La fin du plan 23, telle quelle, que la caméra laisse sur sa gauche."""
    xw, yw = ruban_pos(); return cam20(540, 680, xw, yw, 1, 2.6, 1, salle20(t, lui))


# ------------------------------------------------------------ 25 à 28 : la pièce et la cage
def cam25(t):
    """On s'approche de la cage jusqu'à sa porte : un vrai travelling, le mur du fond grandit moins vite qu'elle."""
    k = trap(60.95, 62.70, t); d = mix(zoom(2.35, .66, k), 0, 0)*(1-.03*_f(58.2, 60.95, t)*(1-k))-.03*_f(62.7, 65.05, t); q = (2.35-d)/(2.35-.66); q = min(1, max(0, q))
    return Cam((0, .25, -CG.D), d, mix(9, 0, q), 0, 1150, 540, mix(850, 680, q)), d, q
def forme_svg(svg, n=160):
    """Le contour exact d'un dessin, relevé sur son image : une forme qui se transforme arrive pile sur le dessin suivant."""
    import cv2, io, resvg_py; from PIL import Image
    a = np.asarray(Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-200 -460 400 480">{svg}</svg>', width=1600, height=1920))))[..., 3]
    C_ = max(cv2.findContours((a > 128).astype('uint8'), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)[0], key=cv2.contourArea)[:, 0]; return _bord(Pg(C_/4.-[200, 460]).buffer(.15), n)
def _tas(): return unary_union([affinity.scale(Point(x, 0).buffer(1), rx, ry) for x, rx, ry in ((-70, 92, 74), (30, 110, 92), (110, 70, 58))]).intersection(box(-400, -400, 400, 0))
def _bord(G, n=160):
    """Contour ramené à n points, partant du bas, dans le même sens."""
    c = np.array(max(getattr(G, 'geoms', [G]), key=lambda a: a.area).exterior.coords)[:-1]; l = LineString(np.vstack([c, c[:1]])); c = np.array([l.interpolate(i/600, True).coords[0] for i in range(600)])
    if Pg(c).exterior.is_ccw: c = c[::-1]
    i = np.argmin(abs(c[:, 0])+(-c[:, 1])*3); c = np.roll(c, -i, 0); return c[np.linspace(0, 599, n).astype(int)]
TAS = _bord(_tas())
def mix_formes(A, B, k): return A*(1-k)+B*k
def pied27(cam): X, Y = cam.pt((0, .014, -.05)); return X, Y, .43*cam.ech((0, .014, -.05))/385
def figure27(t, cam):
    """Les rats se tassent ; leur masse se redresse : c'est Julia, à sa place à lui. Un seul aplat du début à la fin ; les cheveux et la ceinture viennent dessus."""
    X, Y, K = pied27(cam); k = sort(62.95, 63.72, t); m = rampe(62.62, 62.95, t); f = mix_formes(TAS, forme_svg(julia(ceinture=False, t=t)), k)*[1, mix(m, 1, k)]; w = np.sin(f[:, 1]/38+7*t)*6*S(math.pi*k); c, o = rampe(63.55, 64.0, t), rampe(63.65, 64.05, t); b = 5*S(2.2*t)
    s = p(poly([(X-70*K, Y), (X+70*K, Y), (X+120*K, Y+46*K), (X-120*K, Y+46*K)]), '#05080b', op=.6*k)+p(poly([(X+K*(x+a), Y+K*y) for (x, y), a in zip(f, w)]), NO)
    if o > 0: s += g(f'translate({X:.2f} {Y:.2f}) scale({K:.4f})', tr(f'M-14 -362C-20 -330 -14 -300 {-14+b:.0f} -262M8 -364C14 -330 10 -300 {8+b:.0f} -258', '#2a3140', 4, op=round(o, 3)))
    return s+(g(f'translate({X:.2f} {Y:.2f}) scale({K:.4f})', clip(cadre(-60, -230, 120*c, 150), CEINT)) if c > 0 else '')
def scene25(t, lui=True, haut=0., bas=0., fig=True, milieu=''):
    """haut : la cage monte ; bas : la table descend (pixels)."""
    cam, d, q = cam25(t); kf = (2.35+2.2)/(d+2.2); s = g(f'translate(540 {mix(480, 640, q):.1f}) scale({kf:.4f}) translate(-540 -480)', salle101(t)); T = CG.ACIER
    y = cam.pt((0, -.08, -.42))[1]+bas; s += p(cadre(-10, y, 1110, 1700), '#06161a', op=rampe(.25, .6, q)*(1-rampe(64.6, 65.2, t))) if q > .25 else ''
    tas = rampe(62.40, 62.95, t); s += g(f'translate(0 {bas:.1f})', table3d(cam)+S1.tapis(cam, t)+CG.plateau(cam, 1))+g(f'translate(0 {-haut:.1f})', CG.arriere(cam, t, 1, 1-rampe(62.98, 63.3, t), 1-rampe(62.7, 62.95, t), tas))
    s += figure27(t, cam) if t > 62.62 and fig else milieu
    s += g(f'translate(0 {-haut:.1f})', CG.dessus(cam, CG.ACIER)+CG.devant(cam, 1))
    v = 1-rampe(64.45, 65.05, t); s += S1.noir101(t, q, v) if v > 0 else ''
    a = 2.35-d; k = 1.75/(1.75-a) if a < 1.68 else 0           # lui, devant nous : on le dépasse
    if lui and 0 < k < 9: s += dos(t, 540-254*k, 680+712*k, 1.28*k)
    return s
def dos(t, x, y, k, pas=0.):
    """Winston de dos, au premier plan, coupé par le bas de l'image. pas : il marche, le corps monte et penche."""
    a = 5.6*t; return g(f'translate({x+6*k*pas*S(a):.1f} {y-9*k*pas*abs(S(a)):.1f}) rotate({.9*pas*S(a):.2f}) scale({k:.4f})', winston(ruban=t)+lisere(TC)+tr('M-34 -322Q0 -306 34 -322', '#39404d', 4))


# ------------------------------------------------------------ 24 : 101 s'allume dans le mur ; on passe par le zéro
YB = 640+2.6*(PI.V3(0, 0, PI.ZB)[1]-(ruban_pos()[1]-100))      # pied du mur, à la fin du plan 23
def scene24(t):
    e = _f(55.35, 56.75, t); e = e*e*e*(e*(6*e-15)+10); k = trap(56.50, 58.05, t, .3); X1, Y1 = PI.V3(-2.0, 0, 8.2); s = zoom(2.6, 1.86, e); px, py = mix(YX, 322, e), mix(YY, 1196, e)       # on recule un peu : il est petit devant le nombre
    pose = lambda q: g(f'translate({px:.2f} {py:.2f}) scale({s:.4f}) translate({-X1:.2f} {-Y1:.2f})', q); mur = pose(salle20(56.0, False)); yb = py+s*(PI.V3(0, 0, PI.ZB)[1]-Y1)
    d = scene25(t, False) if k < 1 else ''; Z = zoom(1, 6.6, k); m = zoom(.40, 1, k); ded = g(f'translate({ZR.CX} {ZR.CY}) scale({m/Z:.5f}) translate(-540 -{mix(560, 680, k):.1f})', fin(d, m)) if t > ZR.QUAND[1] else ''
    K = YK*s/2.6; q = mur+ZR.au_sol(t, yb)+ZR.chiffres(t, ded); l = ZR.allume(t, ZR.QUAND[0])
    q += p(poly([(px-60*K, py), (px+50*K, py), (px+20*K, py+430), (px-150*K, py+430)]), '#05080b', op=.7*l)+dos(t, px, py, K)
    return g(f'translate(540 {mix(ZR.CY, 680, k):.2f}) scale({Z:.4f}) translate({-ZR.CX} {-ZR.CY})', q)
_v = PI.V3(-2.0, 0, 8.2); YX, YY, YK = 540+2.6*(_v[0]-ruban_pos()[0]), 640+2.6*(_v[1]-ruban_pos()[1]+100), 2.6*FO20/8.2*1.76/400


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(dessin, OUT, 38.4, 65.05, motifs=MOT, instants=A or None)
