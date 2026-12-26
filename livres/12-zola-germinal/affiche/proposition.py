"""Plans 1 à 6, proposition en images fixes, avec les raccords. Jaune doré, lumière blanche (chaud.py).
   Une seule règle de mouvement : tout avance vers la droite, au pas. Le soleil ne bouge jamais.
   Quand une chose noire passe devant nous (la foule, Étienne, un pilier de la mine), le décor a changé derrière elle.
   python3 livres/12-zola-germinal/affiche/proposition.py out/germinal-proposition"""
import chaud as CH
from chaud import *
NO, CR = '#0d0a06', '#fbeec2'
def fond_(): return ciel()+terrils()+neige()
def ballot(x, y, h):
    """Son petit paquet, noué dans un mouchoir à carreaux, serré contre lui (I, 1)."""
    e = h/138; u, v = x-15*e, y-74*e; P_ = lissage([(u-15*e, v+1*e), (u-10*e, v-9*e), (u+2*e, v-10*e), (u+9*e, v-3*e), (u+9*e, v+8*e), (u-2*e, v+12*e), (u-12*e, v+9*e)], 5); d = poly(P_)
    return p(d, '#e3b32b')+clip(d, ''.join(p(f'M{u+k*e:.1f} {v-14*e:.1f}h{3*e:.1f}v{30*e:.1f}h{-3*e:.1f}Z', NO, op=.75) for k in range(-16, 12, 7))+''.join(p(f'M{u-20*e:.1f} {v+k*e:.1f}h{36*e:.1f}v{3*e:.1f}h{-36*e:.1f}Z', NO, op=.45) for k in range(-9, 12, 7)))+S([(u-9*e, v-8*e, 1), (u-15*e, v-14*e), (u-10*e, v-14.5*e), (u-5*e, v-10*e, 1), (u-3*e, v-15.5*e), (u+1*e, v-14*e), (u-2*e, v-8*e, 1)], '#a87f1c', n=4)
def lui1(x, y=None, h=262, cyc=.06, L=2.3, paquet=True):
    y = crete_(x)+4 if y is None else y; o, q = homme(x, y, h, cyc, 'casquette', L=L); return o, q+(ballot(x, y, h) if paquet else '')
@functools.lru_cache(None)
def _gens():
    r = random.Random(17); G_L = ['casquette', 'fichu', 'cuir', 'casquette', 'nu', 'casquette', 'long', 'cuir', 'casquette', 'fichu']; o = []
    for rang, (dy, h, pas, c) in enumerate(((-8, 236, 47, '#2a1f0b'), (18, 254, 55, '#18120a'), (56, 276, 64, NO))):
        x = -1500+rang*13
        while x < 0: o.append((rang, x+r.uniform(-7, 7)-rang*30, dy, h*r.uniform(.94, 1.06), r.random(), r.choice(G_L), c, r.random() < .10)); x += pas*r.uniform(.82, 1.18)
    return o
def foule(x1, x0=-90):
    """La grève : une masse, de x0 à x1, et son ombre."""
    O, Q = '', ''
    for rang, x, dy, h, cy, g_, c, ou in _gens():
        X = x+x1
        if x0 < X < 1180: a, b = homme(X, crete_(X)+dy, h, cy, g_, c, '#f2c933' if rang < 2 else CR, ou, 1.5); O += a; Q += b
    return O, Q
def pioches_():
    """Quatorze, qu'on peut compter : sept sur la crête, sept un peu plus près, dans les intervalles."""
    r = random.Random(5); O, Q = '', ''
    for i in range(14):
        av = i >= 7; k_ = i % 7; x = (84 if not av else 158)+k_*(146 if not av else 143)+r.uniform(-12, 12); x = min(x, 1030); y = crete_(x)+(5 if not av else 74)+r.uniform(-3, 6); e = r.uniform(1.10, 1.24) if not av else r.uniform(1.34, 1.48); pioche(r); a = r.uniform(-8, 8); M_, F = (translate(rotate(scale(q, e, e, origin=(0, 0)), a, origin=(0, 0)), x, y) for q in pioche.formes); T = unary_union([M_, F]); c = '#1c150a' if not av else NO
        O += G_(translate(affine_transform(translate(T, -x, -y), [1, -(x-LX)/150*.8, 0, -1.7, 0, 0]), x, y), '#1a1408'); Q += G_(T, c)+lisere(F, (LX-x)/220, -2.8, CR)
        k = .50 if not av else .60; lx, ly = x+(22 if k_ % 2 else -22), y-70*k+8; Q += lueur_(lx, ly+34*k, 60, '#f8e08a', .7)+chaud(lanterne(lx, ly, k, 2., i))+S([(x-26, y+8, 1), (x-9, y-7), (x+8, y-6), (x+28, y+8, 1), (x, y+12)], '#c4951f', n=4)
    return O, Q
def buste(dx=0.):
    """Étienne, tout près de nous, de profil : casquette, nez droit, une petite moustache, le col relevé."""
    T = Polygon(lissage([(414, 540), (388, 520), (366, 470), (378, 404), (440, 352), (540, 326), (640, 338), (716, 384), (738, 430), (728, 452, 1), (768, 482), (774, 496, 1), (740, 500), (702, 492), (700, 516), (712, 538), (712, 560), (730, 588), (751, 616), (744, 628), (718, 632), (722, 642), (738, 652), (722, 658), (727, 668), (718, 676), (724, 688), (709, 704), (722, 728), (712, 758), (672, 778), (650, 800), (650, 860), (560, 880), (440, 800), (424, 700), (420, 640), (404, 592)], 6)).buffer(0)
    C_ = Polygon(lissage([(408, 690), (440, 676, 1), (470, 742), (560, 800), (640, 800), (672, 806), (682, 860), (706, 960), (726, 1120), (734, 1420, 1), (150, 1420, 1), (168, 1180), (210, 1010), (286, 890), (372, 820), (396, 760)], 6)).buffer(0)
    P_ = translate(fondu(unary_union([T, C_]), 1.2), dx, 0); return G_(P_, CR, 1).replace('<path', '<path transform="translate(5 -5)"', 1)+G_(translate(P_, -4, -3), CR)+G_(P_, NO)+trait([(x+dx, y) for x, y in courbe([(470, 742), (540, 830), (600, 990), (612, 1200), (606, 1400)], 8)], 3, 5, '#35280d')
def fosse_():
    dy = LY-452; b = 766+dy; return chaud(g(f'translate(0 {dy})', FO.mine(2, 1.)))+p('M-20 896H1100V950H-20Z', '#4a3810', op=0), b
def ext(mil=('', ''), n=150): return fond_()+mil[0]+mil[1]+flocons(n)
def p5_(x=560, y=1150, h=236):
    m, b = fosse_(); o, q = lui1(x, y, h, L=1.1) if x is not None else ('', ''); jaune(); return ciel()+terrils(b)+m+g(f'translate(0 {b-905+16:.0f})', neige(a=.35))+o+q+flocons()
def p6_(sans=False):
    """La galerie des planches, descendue pour que sa lumière soit exactement à la place du soleil."""
    dy = LY-FY-20; jaune(); s = p6b(); i, j = s.index('<!--w-->'), s.index('<!--/w-->')
    s = re.sub(r'(<path d="[^"]*2400[^"]*" fill=")#f0e9a4("[^>]*opacity=")[\d.]+', r'\1#a4a038\g<2>.30', s); i = s.index('<!--ombre6-->') if '<!--ombre6-->' in s else i
    k = s.rindex('<g transform', 0, i); a, b = chaud(s[:k]), chaud(s[k:]); R = 150
    lum = ''.join(el(FX, FY+20, r, round(r*1.05), c, op=o) for r, c, o in ((R*1.75, '#f2c933', .22), (R*1.35, '#f2c933', .42)))+el(FX, FY+20, 118, 124, BLANC)+el(FX, FY+20, 118, 124, 'none', '#f8e08a', 10, .6)
    return fond('#0b0906')+g(f'translate(0 {dy})', a+lum+b)+p('M-10 -10H1090V60H-10Z', '#0b0906')+bords()
def v1(): return ext(lui1(560))+bords()
def v2(): a, b = lui1(640), foule(500); return ext((b[0]+a[0], b[1]+a[1]))+bords()
def v3(): return ext(pioches_())+bords()
def v4(): return ext()+buste()+bords()
def v5(): return p5_()+bords()
def cote(x, s, g_=True): return clip(f'M{-10 if g_ else x:.0f} -10H{x if g_ else 1090:.0f}V1400H{-10 if g_ else x:.0f}Z', s)
def r12(): a, b = lui1(585), foule(150); return ext((b[0]+a[0], b[1]+a[1]))+bords()
def r23(): b = foule(1660, 560); q = pioches_(); return fond_()+cote(640, q[0]+q[1])+b[0]+b[1]+flocons()+bords()
def r34(): q = pioches_(); return fond_()+cote(200, q[0]+q[1], False)+flocons()+buste(-330)+bords()
def r45(): return cote(800, p5_(None))+cote(800, ext(), False)+buste(330)+bords()
def pilier(x, l=330):
    """Un gros montant de la mine, en bois, qui passe tout près de nous."""
    r = random.Random(3); s = p(poly([(x-l/2, -10), (x+l/2-6, -10), (x+l/2+8, 1400), (x-l/2-8, 1400)]), NO)+trait([(x-l/2+6, -10), (x-l/2, 1400)], 7, 7, '#e3b32b')
    for i in range(9): u = x-l/2+28+i*(l-50)/9+r.uniform(-8, 8); s += trait(courbe([(u, -10), (u+r.uniform(-9, 9), 430), (u+r.uniform(-9, 9), 900), (u+r.uniform(-5, 5), 1400)], 6), 3, 5, '#2a1f0b')
    return s+trait([(x+l/2-8, -10), (x+l/2+6, 1400)], 5, 5, '#a87f1c')
def r56(): return cote(560, p5_(330, 1150, 236)+bords())+cote(560, p6_(), False)+pilier(560)
IM = [v1, v2, v3, v4, v5, p6_, r12, r23, r34, r45, r56]
R_T = [('1 → 2', 'La foule entre derrière lui, au même pas.', 0, 6, 1), ('2 → 3', 'Elle passe et sort à droite ; derrière elle, il reste les pioches.', 1, 7, 2), ('3 → 4', 'Étienne passe tout près de nous ; les pioches disparaissent derrière lui.', 2, 8, 3), ('4 → 5', 'Il continue ; derrière lui, la mine était là.', 3, 9, 4), ('5 → 6', 'On suit son pas, un pilier passe : on est dans la galerie. La lumière n\'a pas bougé.', 4, 10, 5)]
if __name__ == '__main__':
    from PIL import ImageDraw, ImageFont
    o = sys.argv[1]; rendre(lambda t: IM[round(t)](), o, 0, 11, instants=[int(x) for x in sys.argv[2:]] or range(11)); F = lambda n, b='': ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{b}.ttf', n); I = lambda i, w, h: Image.open(f'{o}/{i*15:04}.jpg').resize((w, h), Image.LANCZOS)
    W_1, H_1 = 640, 806; im = Image.new('RGB', (3*W_1+96, 2*(H_1+70)+30), '#f4efe4'); d = ImageDraw.Draw(im)
    for i in range(6): x, y = 24+(i % 3)*(W_1+24), 20+(i//3)*(H_1+70); im.paste(I(i, W_1, H_1), (x, y)); d.text((x, y+H_1+12), str(i+1), '#111', F(26, '-Bold')); d.text((x+34, y+H_1+15), TXT[i], '#333', F(21))
    im.save(f'{o}/germinal-proposition-plans-1-a-6.jpg', quality=93)
    W_2, H_2 = 400, 504; im = Image.new('RGB', (3*W_2+96, 5*(H_2+66)+20), '#f4efe4'); d = ImageDraw.Draw(im)
    for k, (n, t, *q) in enumerate(R_T):
        y = 14+k*(H_2+66); d.text((24, y+8), n, '#111', F(24, '-Bold')); d.text((124, y+11), t, '#333', F(20))
        for c, i in enumerate(q): im.paste(I(i, W_2, H_2), (24+c*(W_2+24), y+46))
    im.save(f'{o}/germinal-proposition-raccords.jpg', quality=92)
