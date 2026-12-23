"""Livre 7 · la cage, en vraie 3D : barreaux ronds, plateau, porte sur ses gonds. On voit à travers. La même du plan 25 au plan 28."""
from volume import *
W, H, D = .35, .50, .23                                         # demi-largeur, hauteur, demi-profondeur ; posée en y = 0, devant en z = -D
DW, D0, D1 = .27, .035, .465                                    # la porte : demi-largeur, bas, haut
ACIER = ('#05080b', '#0f4a50', TF, TU, TC); FOND = ('#05080b', '#0a2b30', '#12454a')
F0 = 1150


def tons(l, T=ACIER, noir='#05080b'): return T if l >= 1 else tuple(teinte(noir, c, l) for c in T)
def tige(cam, A, B, r, T): return cylindre(cam, A, B, r, T)
def rat(cam, x, z, k, sens, t, i, c, lueur=1., oeil=1.):
    """Un rat en ombre : dos rond, oreilles, museau, queue. k : longueur du corps en mètres."""
    X, Y = cam.pt((x, .018, z)); K = cam.ech((x, .018, z))*k/200; b = 3*abs(math.sin(5*t+i)); m = 3*math.sin(9*t+i*2)
    s = tr(f'M-86 -18C-130 {-4+10*math.sin(2*t+i):.0f} -150 {-30+14*math.sin(2.3*t+i):.0f} -196 {-12+16*math.sin(2*t+i+1):.0f}', c, 8)
    s += p(poly(lissage([(-96, -6, 1), (-104, -44), (-78, -86), (-28, -104-b), (24, -92-b), (58, -74), (88, -52), (118, -30+m*.4, 1), (112, -20+m*.4, 1), (86, -16), (60, -6), (52, 0, 1), (30, 0, 1), (22, -8), (-30, -8), (-40, 0, 1), (-76, 0, 1)], 6)), c)+el(44, -88-b, 15, 17, c)+el(62, -80-b, 11, 14, teinte(c, TF, .35))
    s += tr(f'M108 -26L132 {-38+m:.1f}M108 -24L134 {-22+m:.1f}', c, 1.6)
    cl = .12 if (t*.9+i*.37) % 1 > .94 else 1
    if oeil > 0: s += el(86, -44, 6.4, 6.8*cl, teinte(c, PA, oeil))
    return g(f'translate({X:.1f} {Y:.1f}) scale({K*sens:.4f} {K:.4f})', s)


def panneau(cam, pts, T, n, r, cadre_=.010, milieu=(.5,)):
    """Un panneau de barreaux entre quatre coins (bas-gauche, bas-droite, haut-droite, haut-gauche)."""
    a, b, c, d = (np.asarray(q, float) for q in pts); s = ''
    for k in milieu: s += tige(cam, a+(d-a)*k, b+(c-b)*k, r*.9, T)
    for i in range(1, n): k = i/n; s += tige(cam, a+(b-a)*k, d+(c-d)*k, r, T)
    for u, v in ((a, b), (d, c), (a, d), (b, c)): s += tige(cam, u, v, cadre_, T)
    return s
def porte(cam, o, T):
    """La porte de la cage tourne sur ses gonds de gauche, vers l'intérieur."""
    a = math.radians(118)*o; V = lambda x, y: (-DW+(x+DW)*C_(a), y, -D-.012+(x+DW)*S_(a)); s = panneau(cam, [V(-DW, D0), V(DW, D0), V(DW, D1), V(-DW, D1)], T, 7, .0062, .0105, (.5,))
    A, B = V(DW-.05, .262), V(DW+.02, .262); s += tige(cam, A, B, .007, T)+tige(cam, V(DW-.035, .262), V(DW-.035, .236), .006, T)      # le loquet
    return s+''.join(tige(cam, (-DW-.004, y, -D-.014), (-DW-.004, y+.045, -D-.014), .014, T) for y in (.09, .36))


def plateau(cam, l=1.):
    """Le fond de la cage, sa paille."""
    s = boite(cam, -W-.015, -.03, -D-.015, W+.015, .012, D+.015, teinte('#05080b', '#0c363b', l), '#05080b', '#05080b', '#05080b')
    r = random.Random(2)
    for i in range(46): x, z, a = r.uniform(-W+.04, W-.04), r.uniform(-D+.03, D-.03), r.uniform(0, 3); s += cam.fil([(x, .014, z), (x+.05*C_(a), .016, z+.03*S_(a))], teinte('#05080b', ('#1f7f84', '#176167', '#12454a')[i % 3], l), .004)
    return s
def arriere(cam, t, l=1., rats=1., oeil=1., tas=0.):
    """Les barreaux du fond, les rats. l : lumière."""
    T = tons(l, FOND); s = ''
    s += panneau(cam, [(-W, .012, D), (W, .012, D), (W, H, D), (-W, H, D)], T, 9, .005, .009)
    s += panneau(cam, [(-W, .012, D), (-W, .012, -D), (-W, H, -D), (-W, H, D)], T, 5, .005, .009)+panneau(cam, [(W, .012, -D), (W, .012, D), (W, H, D), (W, H, -D)], T, 5, .005, .009)
    if rats > 0:
        q = ''
        for i, (x, z, k, sg, v) in enumerate(((.13, .13, .20, -1, .5), (-.17, .09, .22, 1, .37), (.10, -.03, .25, 1, .3), (-.10, -.12, .27, -1, .42))):
            q += rat(cam, (x+.05*math.sin(v*2*t+i*2))*(1-.72*tas), z, k, sg, t, i, teinte('#0c3036', '#04090b', i/3), l, oeil)
        s += q if rats >= 1 else g('', q, rats)
    return s
def dessus(cam, T):
    s = ''
    for i in range(0, 10): x = -W+2*W*i/9; s += tige(cam, (x, H, D), (x, H, -D), .005 if 0 < i < 9 else .009, T)
    s += tige(cam, (-W, H, 0), (W, H, 0), .005, T); P = [(.11*C_(a), H+.012+.085*S_(a), 0) for a in np.linspace(math.pi, 0, 9)]
    return s+''.join(tige(cam, a, b, .009, T) for a, b in zip(P, P[1:]))
def devant(cam, l=1., o=0.):
    """La façade : cadre, barreaux de part et d'autre, la porte."""
    T = tons(l); z = -D; s = ''
    for x0, x1 in ((-W, -DW), (DW, W)): s += tige(cam, ((x0+x1)/2, 0, z), ((x0+x1)/2, H, z), .0062, T)
    for y in (D0-.012, D1+.012): s += tige(cam, (-W, y, z), (W, y, z), .008, T)
    for sg in (-1, 1): s += tige(cam, (sg*(DW+.012), 0, z), (sg*(DW+.012), H, z), .009, T)+tige(cam, (sg*W, 0, z), (sg*W, H, z), .014, T)
    s += tige(cam, (-W, H, z), (W, H, z), .014, T)+tige(cam, (-W, .006, z), (W, .006, z), .014, T)
    return s+''.join(disque(cam, (sg*W, H, z), .016, T[-2]) for sg in (-1, 1))+porte(cam, o, T)


def table3d(cam):
    y = -.032; s = ''
    for x in (-.62, .62):
        for z in (.30, -.34): s += boite(cam, x-.03, -.95, z-.03, x+.03, y-.05, z+.03, NO, '#0a1f23', '#05080b', '#0c363b')
    s += boite(cam, -.72, y-.05, -.42, .72, y, .38, '#1a6c71', '#0a1f23', '#05080b', '#05080b')
    for z in (-.25, -.05, .15): s += cam.fil([(-.72, y+.001, z), (.72, y+.001, z)], '#176167', .006)
    s += cam.face(rect_sol(-W-.05, -D-.13, W+.05, D+.02, y+.001), '#071518', op=.85)+cam.fil([(-.72, y, -.42), (.72, y, -.42)], TC, .007)
    return s
