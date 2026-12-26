"""Plans 1 à 6, IMAGES FIXES : deux compositions à choisir avant toute animation.
   A, « face au soleil » : on est derrière Étienne ; le rond jaune ne bouge pas, tout change devant lui.
   B, « la ligne » : de profil ; une ligne et un rond jaune. La ligne est la crête, puis la route, puis les rails ; le rond est le soleil, puis la lampe.
   python3 livres/12-zola-germinal/affiche/compositions.py out/germinal-compositions"""
import recul as RC
from recul import *
# ============================================================ A
def _paysage(qui='', d=3.4, ciel=True):
    jaune(); y0 = FO.P_(0, FO.ZM, d)[1]; f, l = A._ciel()
    return f+l+A.soleil(0)+nuages(2)+g(f'translate(0 {y0-F0-(HZ-F0)*FO.ech(110, d):.2f})', FO.vers(A._pays(HZ, 4, (120, 1000)), 110, d))+FO.vers(FO.mine(2, 0), FO.ZM, d)+FO.sol(d)+FO.cour(d)+qui
def a1(): return _paysage(A.de_dos_marche(540, F0+FO.KY/6.2, FO.KX/6.2, .12, 1.)+corbeaux(2))
def a2():
    r = random.Random(12); L = []; z = 9.4
    while z > .95:
        for sg in (-1, 1):
            X = .74+.05*z+r.uniform(0, .12)
            while X < .60*z+.4: L.append((z+r.uniform(-.12, .12), sg*X, r.randrange(14), r.uniform(.93, 1.07), r.random())); X += r.uniform(.40, .50)
        z -= .46 if z > 2.4 else .38
    return _paysage(A.de_dos_marche(540, F0+FO.KY/7.4, FO.KX/7.4, .12, 1.)+''.join(quelquun(*q, 2.) for q in sorted(L, key=lambda q: -q[0])))
def a3(): return _paysage(''.join(une_pioche(i, z, 9.) for i, z in sorted(((i, PIO[i][1]-1.75) for i in range(14)), key=lambda q: -q[1])))
def a4():
    e = 19.5; P_ = translate(scale(fondu(buste_(0, 0), 1.5).buffer(2.2).buffer(-2.2), e, e, origin=(0, 0)), 540, 2430); return _paysage(G_(P_, NUIT)+lisere(P_, 0, -11, J[2]))
def a5():
    m = 1.92; jaune(); f, l = A._ciel(); v = lambda q: g(f'translate(540 452) scale({m}) translate(-540 -452)', q); y = 452+(766-452)*m
    s = f+l+A.soleil(0)+v(FO.mine(2, .75))+p(f'M-20 {y-8:.0f}H1100V1400H-20Z', '#4b5b63'); r = random.Random(3)
    s += MT.coups([(r.uniform(-30, 1110), Y := r.uniform(y, 1390), r.uniform(20, 120)*(.5+(Y-y)/300), r.uniform(1.5, 5), r.uniform(-.03, .03), r.choice(MT.TONS)) for _ in range(900)])
    s += p(poly([(478, y-6), (602, y-6), (800, 1400), (280, 1400)]), J[2], op=.30)+p(poly([(505, y-6), (575, y-6), (660, 1400), (420, 1400)]), J[2], op=.30)
    return s+p(poly([(528, 1118), (552, 1118), (590, 1400), (490, 1400)]), NUIT, op=.6)+A.de_dos_marche(540, 1120, 178, .12, 1.)
def a6(): jaune(); f, l = A._ciel(); RC.TA, RC.TB = 0, 1; s = f+A.soleil(0)+galerie(3.6); RC.TA, RC.TB = 7.95, 9.30; return s

# ============================================================ B
LX, LY, LR = 540, 610, 262
def disque(c=('#3b3f28', '#6b6a30', '#a09c38', J[2])): return ''.join(el(LX, LY, round(LR*k), round(LR*k), q) for k, q in zip((1.62, 1.38, 1.18, 1), c))
def crete_(x, a=1.): return 905+a*(16*math.sin(x/210+.6)+7*math.sin(x/83)-22*math.exp(-((x-560)/330)**2))
def _ciel_b():
    jaune(); f, l = A._ciel(); r = random.Random(8); s = f+l+p('M-20 756H1100V1000H-20Z', '#202e37')+disque(); b = 905
    s += S([(-60, b+40, 1), (40, b-70), (128, b-150), (152, b-154), (236, b-60), (340, b+40, 1)], '#1a252c')+S([(128, b-150), (152, b-154), (184, b-118), (146, b-112), (112, b-134)], '#33424b', n=4)+S([(800, b+40, 1), (900, b-50), (985, b-128), (1010, b-130), (1150, b+40, 1)], '#1a252c')+S([(985, b-128), (1010, b-130), (1040, b-96), (1000, b-92), (968, b-112)], '#33424b', n=4)
    return s+''.join(FO.chem_(x, b+20, h, 9, '#1a252c') for x, h in ((262, 150), (300, 110), (812, 130)))
def neige_b(a=1.):
    """La plaine sous la crête : grande, calme, des coups de pinceau secs qui suivent la pente."""
    X = list(range(-20, 1110, 12)); C = [(x, crete_(x, a)) for x in X]; fo = poly(C+[(1110, 1400), (-20, 1400)]); r = random.Random(6); L = []
    for _ in range(1500):
        x, u = r.uniform(-30, 1110), r.random()**1.25; y = crete_(x, a)+4+u*480; L.append((x, y, r.uniform(20, 120)*(.5+u), r.uniform(1.4, 4.4)*(.6+u), .10*math.sin(x/140+u*3)+r.uniform(-.02, .02), r.choice(MT.TONS if u > .1 else MT.TONS[2:4])))
    return p(fo, '#4b5b63')+clip(fo, MT.coups(L)+S([(-20, 1160, 1), (240, 1120), (560, 1190), (860, 1130), (1110, 1190, 1), (1110, 1410, 1), (-20, 1410, 1)], '#26333b', op=.45)+S([(-20, 1290, 1), (300, 1250), (700, 1310), (1110, 1270, 1), (1110, 1410, 1), (-20, 1410, 1)], '#1a252c', op=.5))+tr('M'+'L'.join(f'{x} {y:.1f}' for x, y in C), '#8a9aa1', 2.6)
def habit(coiffe='casquette', c=NUIT, buste=False, pousse=False, tete=None):
    """Un mineur de profil, sur le squelette de la série : veste courte, col, coiffe. Une masse, un peu voûtée par le froid."""
    def f(q):
        a, d = q['pan']; long_ = coiffe in ('fichu', 'long'); b = -30 if long_ else -37; k = .8
        s = p(poly(lissage([(-3, -114), (-10, -110), (-14.5, -99), (-13, -80), (-12.5, -64), (-14+a*k-(4 if long_ else 0), b, 1), (0, b+2), (14+d*k+(4 if long_ else 0), b, 1), (11.5, -62), (11.5, -84), (10.5, -100), (7, -111)], 8)), c)
        if pousse:
            for dy in (0, 3): s += tr(f'M4 {-102+dy}Q22 {-84+dy} 41 {-87+dy}', c, 8.5)
        elif buste: s += S([(-8, -113), (-9.5, -119.5), (-1, -121), (6, -117.5), (9, -111), (0, -105)], c, n=6)+S([(-3, -112), (-12, -109), (-18, -100), (-20.5, -84), (-20, -60), (-20, -20, 1), (12, -20, 1), (12.5, -70), (12, -96), (8, -109)], c, n=8)
        else: o = q['bras'][0]['angles'][0]*5; s += p(poly(lissage([(-7, -108), (-15, -98), (-18.5-o, -80), (-16-o*.6, -70), (4, -58), (8, -64), (-2, -76), (4, -100)], 8)), c)+S([(-8, -112), (-9, -119), (4, -118), (8, -111), (0, -107)], c, n=5)      # le coude dépasse : la main est dans la poche ; une écharpe au cou
        h = tr('M1 -108L3 -118', c, 9)+S([(-7, -125), (-6, -133), (1, -137), (8, -135), (10.4, -129), (10.6, -126.4), (13, -123.6), (10.6, -122.4), (10.4, -119), (7, -115), (0, -114), (-6, -118)], c, n=5)
        ct = tete or c
        if coiffe == 'casquette': h += S([(-9.5, -127), (-10, -134), (-3, -139.4), (6, -138.6), (10.8, -132.4), (11, -130.2, 1), (14.6, -128.6), (14, -127.2), (9.6, -127.8), (0, -127.4)], ct, n=5)
        elif coiffe == 'cuir': h += S([(-14, -128, 1), (-8, -130), (-6.6, -138), (1, -142), (8.4, -138), (10.6, -130), (16, -127, 1), (0, -125.6)], ct, n=5)
        elif coiffe == 'fichu': h += S([(-10, -120), (-11, -130), (-4, -139), (5, -138.6), (9.6, -132), (8, -126), (5, -116), (2, -110), (-8, -106), (-13, -111)], ct, n=5)
        elif coiffe == 'bonnet': h += S([(-10, -122), (-11, -130), (-6, -138), (3, -140), (10, -135), (10.6, -129.6, 1), (3, -129), (-3, -124), (-6, -119)], ct, n=5)
        else: h += S([(-9, -124), (-9.6, -132), (-3, -139), (5, -138.6), (10, -132), (4, -132), (-3, -127), (-6, -120)], ct, n=5)
        return s+g(f"rotate({q['tete']+4:.1f} 0 -112)", h)
    return f
def marcheur(x, y, h, cyc, coiffe, c=NUIT, bord=J[2], outil=False, r=None):
    """Lui, à contre-jour : la masse noire, et derrière elle la même, un peu plus à droite et plus haut, en jaune : c'est la lumière qui le découpe."""
    e = h/138; q = W_.figure(cyc, habit(coiffe, c), c); o = ''
    if outil: o = tr('M-26 -128L16 -84', c, 4.2)+S([(-44, -121, 1), (-34, -131), (-24, -139), (-12, -146, 1), (-22, -133), (-33, -125)], c, n=5)
    return g(f'translate({x+1.6:.1f} {y-2.2:.1f}) scale({e:.4f})', (W_.figure(cyc, habit(coiffe, bord), bord)+o.replace(c, bord)) if bord else '')+g(f'translate({x:.1f} {y:.1f}) scale({e:.4f})', q+o)
def lueur_(x, y, a, c=J[2], o=.55): n = f'lu{int(x*10)}_{int(y)}'; return f'<radialGradient id="{n}" gradientUnits="userSpaceOnUse" cx="{x:.1f}" cy="{y:.1f}" r="{a}"><stop offset="0" stop-color="{c}" stop-opacity="{o}"/><stop offset=".45" stop-color="{c}" stop-opacity="{o*.38}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient><circle cx="{x:.1f}" cy="{y:.1f}" r="{a}" fill="url(#{n})"/>'
def b1(): return _ciel_b()+neige_b()+marcheur(585, crete_(585)+3, 246, .06, 'casquette')
def b2():
    r = random.Random(17); s = ''; G_L = ['casquette', 'fichu', 'cuir', 'casquette', 'nu', 'casquette', 'long', 'cuir', 'casquette', 'fichu']
    for rang, (dy, h, pas, x1, c) in enumerate(((-8, 226, 46, 452, '#171f22'), (16, 242, 54, 424, '#11171a'), (50, 262, 62, 384, NUIT))):
        x = -30+rang*13; o = []
        while x < x1: o.append((x+r.uniform(-7, 7), r.uniform(.94, 1.06), r.choice(G_L), r.random(), r.random() < .15)); x += pas*r.uniform(.82, 1.18)
        s += ''.join(marcheur(x, crete_(x)+dy, h*k, cy, g_, c, J[3] if rang < 2 else J[2], ou) for x, k, g_, cy, ou in o)
    return _ciel_b()+neige_b()+marcheur(585, crete_(585)+3, 246, .06, 'casquette')+s
def b3():
    r = random.Random(5); s = ''
    for i in range(14):
        x = 74+i*72+r.uniform(-14, 14); y = crete_(x)+(4 if i % 3 else 22)+r.uniform(0, 8); e = r.uniform(.98, 1.16); pioche(r); M_, F = (translate(rotate(scale(q, e, e, origin=(0, 0)), a, origin=(0, 0)), x, y) for a in [r.uniform(-9, 9)] for q in pioche.formes); k = .46; lx, ly = x+(17 if i % 2 else -17), y-70*k+6
        s += G_(M_, NUIT)+G_(F, NUIT)+lisere(F, 0, -2.4, J[2])+lueur_(lx, ly+34*k, 74)+lanterne(lx, ly, k, 2., i)+S([(x-24, y+7, 1), (x-9, y-6), (x+7, y-5), (x+26, y+7, 1), (x, y+11)], '#5b6d75', n=4)
    return _ciel_b()+neige_b()+s
def b4():
    e = 13.2; F_ = lambda c: W_.figure(.06, habit('casquette', c, True), c); return _ciel_b()+neige_b()+g(f'translate(501 2154) scale({e})', F_(J[2]))+g(f'translate(496 2160) scale({e})', F_(NUIT))
def b5():
    dy = LY-452; b = 766+dy; m = g(f'translate(0 {dy})', FO.vers(A._pays(HZ, 4, (120, 1000)), 110, 0)+FO.mine(2, .6)); jaune(); f, l = A._ciel()
    return f+l+p('M-20 756H1100V1000H-20Z', '#202e37')+disque()+m+g(f'translate(0 {b-905+18:.0f})', neige_b(.35))+lueur_(540, b+30, 210, J[2], .5)+marcheur(300, 1150, 226, .06, 'casquette')
def b6():
    r = random.Random(9); jaune(); y0 = 905; h0 = 470; s = fond('#0f1518')                      # la roche, noire ; la galerie est une bande ouverte dedans
    def bl(y1, y2, dens, tons):
        o = ''
        for _ in range(dens): x, y = r.uniform(-30, 1110), r.uniform(y1, y2); a = r.uniform(26, 78); q = galet(x, y, a, a*r.uniform(.30, .5), r, .24, 7); d = math.hypot(x-LX, (y-LY)*1.1); o += p(poly([(u, v) for u, v in q]), r.choice(tons))+(trait([q[4], q[5], q[6]], 3, 1, J[5] if d < 520 else '#2b363b'))
        return o
    s += bl(-20, h0-10, 150, ['#141b1f', '#182126', '#11181b'])+bl(y0+30, 1390, 130, ['#141b1f', '#182126', '#11181b'])
    band = poly([(x, h0+9*math.sin(x/61)+6*math.sin(x/23)) for x in range(-20, 1110, 14)]+[(1110, y0+14), (-20, y0+14)]); s += clip(band, fond('#1c2521')+clip(poly([(-20, h0+20), (1110, h0+20), (1110, y0+20), (-20, y0+20)]), disque(('#2c3325', '#4e5030', '#8a8735', J[2]))))
    for x in (40, 268, 842, 1046):                                              # les étais
        s += trait([(x-3, y0+10), (x+2, h0+6)], 34, 29, NUIT)+trait([(x+(13 if x < 540 else -13), y0), (x+(15 if x < 540 else -11), h0+30)], 4, 4, J[4])
    s += trait([(-20, h0+16), (540, h0+10), (1100, h0+18)], 38, 38, NUIT)+trait([(-20, h0+35), (540, h0+30), (1100, h0+37)], 4, 4, J[4])
    s += tr(f'M{LX+4} {h0+24}V{LY-84}', NUIT, 4)+lanterne(LX+4, LY-92, 1.35, 2., 1.)
    s += p(f'M-20 {y0+8}H1100v12H-20Z', NUIT)+p(f'M-20 {y0+4}H1100v4H-20Z', J[2])+''.join(p(f'M{x} {y0+20}h46v13h-46Z', NUIT) for x in range(-10, 1100, 92))
    # le wagonnet et elle, qui pousse
    W0, W1, h = 520, 808, 164; y = y0+2; r2 = random.Random(4)
    for i in range(22): u = r2.random(); X = W0+16+u*(W1-W0-32); Y = y-h-12+8-math.sin(math.pi*u)*r2.uniform(0, 34); a = r2.uniform(17, 30); q = galet(X, Y, a, a*.8, r2, .2, 7); s += p(poly(q), NUIT)+trait([q[4], q[5], q[6]], 2.6, 1, J[3])
    s += p(poly([(W0-6, y-h-10), (W1+6, y-h-10), (W1-20, y-26), (W0+20, y-26)]), NUIT)+trait([(W0-8, y-h-11), (W1+8, y-h-11)], 9, 9, NUIT)+trait([(W0-6, y-h-15), (W1+6, y-h-15)], 3, 3, J[2])
    for i in range(4): yy = y-h+18+i*28; s += trait([(W0+6+i*4, yy), (W1-6-i*4, yy)], 2, 1.4, '#39402c')
    for x in (W0+52, W1-52): s += el(x, y-20, 22, 22, NUIT)+el(x, y-20, 15, 15, J[5])+el(x, y-20, 11, 11, NUIT)+''.join(tr(f'M{x} {y-20}L{x+14*math.cos(a):.1f} {y-20+14*math.sin(a):.1f}', J[5], 2.4) for a in [i*math.tau/6 for i in range(6)])
    q = W_.squelette(.10); e = 2.02; C = lambda c, t: W_.jambes(q, c)+g('translate(0 0) rotate(17 0 -56)', habit('bonnet', c, pousse=True, tete=t)(q))
    return s+g(f'translate(430.6 {y-2.6}) scale({e})', C(J[2], J[2]))+g(f'translate(428.6 {y}) scale({e})', C(NUIT, NUIT))
VUES = [a1, a2, a3, a4, a5, a6, b1, b2, b3, b4, b5, b6]
TXT = ['« Il cherchait juste du travail. »', '« Il va mener une grève. »', '« Et quatorze personnes vont en mourir. »', '« Il s\'appelle Étienne. »', '« Dans le Nord, une mine l\'embauche. »', '« Au fond, une jeune ouvrière, Catherine »']
def planche(o):
    from PIL import ImageDraw, ImageFont
    F = lambda n, b='': ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{b}.ttf', n)
    for j, nom in enumerate('AB'):
        W_1, H_1 = 640, 806; im = Image.new('RGB', (3*W_1+4*24, 2*(H_1+70)+30), '#f4efe4'); d = ImageDraw.Draw(im)
        for i in range(6): x, y = 24+(i % 3)*(W_1+24), 20+(i//3)*(H_1+70); im.paste(Image.open(f'{o}/{(j*6+i)*15:04}.jpg').resize((W_1, H_1), Image.LANCZOS), (x, y)); d.text((x, y+H_1+12), f'{nom}{i+1}', '#111', F(26, '-Bold')); d.text((x+58, y+H_1+15), TXT[i], '#333', F(21))
        im.save(f'{o}/composition-{nom}.jpg', quality=93)
if __name__ == '__main__':
    o = sys.argv[1]; k = [int(x) for x in sys.argv[2:]] or range(12); rendre(lambda t: VUES[round(t)](), o, 0, 12, instants=k); planche(o)
