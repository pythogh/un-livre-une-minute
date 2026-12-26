"""Ce qui manquait à Germinal : la couleur dans toute l'image, une lumière blanche, et cette lumière qui touche le sol et les gens.
   Images fixes, plans 1 à 6 : les compositions B1 à B5 et la galerie des planches (jaune.p6b).   python3 livres/12-zola-germinal/affiche/chaud.py out/germinal-chaud"""
import compositions as CP
from compositions import *
RAMPE = [(0, '#0b0906'), (14, '#0f0c07'), (32, '#1e170a'), (48, '#35280d'), (72, '#5e4712'), (112, '#94701a'), (160, '#cb9a20'), (198, '#f2c933'), (222, '#fbeec2'), (255, '#fffaf0')]
BLANC = '#fdf4dc'
@functools.lru_cache(None)
def ocre(h):
    r, v, b = (int(h[i:i+2], 16) for i in (1, 3, 5)); L = .3*r+.59*v+.11*b
    for (a, c), (a2, c2) in zip(RAMPE, RAMPE[1:]):
        if L <= a2: return teinte(c, c2, (L-a)/(a2-a))
    return RAMPE[-1][1]
def chaud(s): return re.sub(r'#[0-9a-fA-F]{6}', lambda m: ocre(m[0].lower()), s)
def ciel(x=LX, y=LY, r=LR):
    """Tout le ciel est dans la lumière : elle part du soleil et s'éteint vers les bords."""
    B = ((3.6, '#1a1409'), (2.95, '#2b200b'), (2.42, '#43320e'), (1.98, '#624a12'), (1.62, '#876617'), (1.34, '#b0851c'), (1.14, '#dcaa25'))
    s = fond('#120e07')+''.join(el(x, y, round(r*k), round(r*k), c) for k, c in B)+el(x, y, r, r, BLANC); q = random.Random(4)
    for a, b, l, e, c in ((-60, 150, 420, 26, '#1e170a'), (700, 236, 460, 30, '#2b200b'), (-90, 372, 330, 20, '#4b380f'), (820, 452, 330, 18, '#4b380f')): s += M.nuage(a, b, l, e, c)
    return s
def terrils(b=905):
    s = S([(-60, b+40, 1), (40, b-70), (128, b-150), (152, b-154), (236, b-60), (340, b+40, 1)], '#35280d')+S([(800, b+40, 1), (900, b-50), (985, b-128), (1010, b-130), (1150, b+40, 1)], '#35280d')
    s += S([(128, b-150), (152, b-154), (190, b-112), (160, b-122), (140, b-104), (100, b-118)], '#c4951f', n=4)+S([(985, b-128), (1010, b-130), (1046, b-92), (1008, b-102), (984, b-84), (956, b-102)], '#c4951f', n=4)
    return s+''.join(FO.chem_(x, b+20, h, 9, '#2a1f0b') for x, h in ((262, 170), (300, 120), (846, 140), (880, 104)))
def neige(xs=(LX,), a=1.):
    """La neige : sombre sur les côtés, et la lumière couchée dessus, qui vient jusqu'à nous."""
    X = list(range(-20, 1110, 12)); C = [(x, crete_(x, a)) for x in X]; fo = poly(C+[(1110, 1400), (-20, 1400)]); r = random.Random(6); s = p(fo, '#4a3810')
    for k, c in ((1.5, '#6d5314'), (1.0, '#a87f1c'), (.58, '#e3b32b'), (.26, '#f8e08a')): s += clip(fo, p(poly(lissage([(LX-190*k, 880, 1), (LX+190*k, 880, 1), (LX+260*k, 1080), (LX+470*k, 1420, 1), (LX-470*k, 1420, 1), (LX-260*k, 1080)], 6)), c))
    L = []
    for _ in range(1500):
        x, u = r.uniform(-30, 1110), r.random()**1.2; y = crete_(x, a)+6+u*480; d = abs(x-LX)/(190+u*280); T = ['#fbeec2', '#e3b32b', '#c4951f'] if d < .5 else ['#e3b32b', '#8a6817', '#a87f1c'] if d < 1 else ['#8a6817', '#5e4712', '#35280d'] if d < 1.6 else ['#5e4712', '#35280d', '#2a1f0b']; L.append((x, y, r.uniform(24, 130)*(.5+u), r.uniform(1.4, 4.6)*(.6+u), .09*math.sin(x/140+u*3), r.choice(T)))
    for x, y, l, h, c in ((150, 1010, 210, 26, '#8a6817'), (930, 1040, 230, 30, '#8a6817'), (70, 1190, 260, 40, '#6d5314'), (1010, 1230, 280, 44, '#6d5314')): s += clip(fo, S([(x-l, y+h*.5, 1), (x-l*.4, y-h*.4), (x+l*.15, y-h*.7), (x+l*.6, y-h*.1), (x+l, y+h*.5, 1), (x+l*.2, y+h*.25), (x-l*.4, y+h*.35)], c))
    return s+clip(fo, MT.coups(L))+tr('M'+'L'.join(f'{x} {y:.1f}' for x, y in C), '#f8e08a', 3)
def flocons(n=150, graine=3):
    """Il neige : sans cela, on se croirait dans le désert."""
    r = random.Random(graine); return ''.join(el(round(r.uniform(0, 1080)), round(r.uniform(0, 1330)), q := r.choice((2.2, 3, 4, 5.4, 7)), q, BLANC, op=r.choice((.55, .8, .95))) for _ in range(n))
def bords(): return '<radialGradient id="bd" gradientUnits="userSpaceOnUse" cx="540" cy="640" r="900"><stop offset=".55" stop-color="#0b0906" stop-opacity="0"/><stop offset="1" stop-color="#0b0906" stop-opacity=".62"/></radialGradient><rect x="-10" y="-10" width="1100" height="1400" fill="url(#bd)"/>'
def homme(x, y, h, cyc, coiffe, c='#0d0a06', bord='#fbeec2', outil=False, L=2.3, omb='#1a1408'):
    """Lui, et son ombre longue, couchée vers nous : la lumière est derrière."""
    e = h/138; dx = (x-LX)*.62; o = g(f'matrix({e:.4f} 0 {-dx/138/1:.4f} {-e*L:.4f} {x:.1f} {y:.1f})', W_.figure(cyc, habit(coiffe, omb), omb)); return o, marcheur(x, y, h, cyc, coiffe, c, bord, outil)
def h1(): o, q = homme(560, crete_(560)+4, 262, .06, 'casquette'); return ciel()+terrils()+neige()+o+q+flocons()+bords()
def h2():
    r = random.Random(17); O, Q = '', ''; G_L = ['casquette', 'fichu', 'cuir', 'casquette', 'nu', 'casquette', 'long', 'cuir', 'casquette', 'fichu']
    for rang, (dy, h, pas, x1, c) in enumerate(((-8, 236, 46, 462, '#2a1f0b'), (18, 254, 54, 436, '#18120a'), (56, 276, 62, 392, '#0d0a06'))):
        x = -40+rang*13
        while x < x1: X = x+r.uniform(-7, 7); a, b = homme(X, crete_(X)+dy, h*r.uniform(.94, 1.06), r.random(), r.choice(G_L), c, '#f2c933' if rang < 2 else '#fbeec2', r.random() < .10, 1.5); O += a; Q += b; x += pas*r.uniform(.82, 1.18)
    a, b = homme(600, crete_(600)+4, 262, .06, 'casquette'); return ciel()+terrils()+neige()+O+a+Q+b+flocons()+bords()
def h3():
    r = random.Random(5); O, Q = '', ''
    for i in range(14):
        x = 66+i*73+r.uniform(-15, 15); y = crete_(x)+(6 if i % 3 else 34)+r.uniform(0, 10); e = r.uniform(1.15, 1.42); pioche(r); a = r.uniform(-9, 9); M_, F = (translate(rotate(scale(q, e, e, origin=(0, 0)), a, origin=(0, 0)), x, y) for q in pioche.formes); T = unary_union([M_, F])
        O += G_(translate(affine_transform(translate(T, -x, -y), [1, -(x-LX)/150*.8, 0, -1.9, 0, 0]), x, y), '#1a1408'); Q += G_(T, '#0d0a06')+lisere(F, (LX-x)/220, -2.6, '#fbeec2')
        k = .50; lx, ly = x+(20 if i % 2 else -20), y-70*k+8; Q += lueur_(lx, ly+34*k, 60, '#f8e08a', .7)+chaud(lanterne(lx, ly, k, 2., i))
    return ciel()+terrils()+neige()+O+Q+flocons()+bords()
def h4():
    e = 12.4; F_ = lambda c: W_.figure(.06, habit('casquette', c, True), c); return ciel()+terrils()+neige()+g(f'translate(507 2068) scale({e})', F_('#fbeec2'))+g(f'translate(500 2075) scale({e})', F_('#0d0a06'))+flocons()+bords()
def h5():
    dy = LY-452; b = 766+dy; m = chaud(g(f'translate(0 {dy})', FO.mine(2, 1.))); o, q = homme(560, 1150, 236, .06, 'casquette', L=1.1); jaune()
    return ciel()+terrils(b)+m+g(f'translate(0 {b-905+16:.0f})', neige(a=.35))+o+q+flocons()+bords()
def h6():
    jaune(); s = p6b(); s = re.sub(r'(<path d="M[^"]*2400[^"]*" fill=")#f0e9a4', r'\1#f2c933', chaud(re.sub(r'(<path d="[^"]*2400[^"]*" fill=")#f0e9a4', r'\1#e5dd55', s))); c = f'M{FX-107} {FY-103:.0f}H{FX+107}V{FY+157:.0f}H{FX-107}Z'; return s+bords()
VUES = [h1, h2, h3, h4, h5, h6]
if __name__ == '__main__':
    from PIL import ImageDraw, ImageFont
    o = sys.argv[1]; rendre(lambda t: VUES[round(t)](), o, 0, 6, instants=[int(x) for x in sys.argv[2:]] or range(6)); F = lambda n, b='': ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{b}.ttf', n)
    W_1, H_1 = 640, 806; im = Image.new('RGB', (3*W_1+4*24, 2*(H_1+70)+30), '#f4efe4'); d = ImageDraw.Draw(im)
    for i in range(6): x, y = 24+(i % 3)*(W_1+24), 20+(i//3)*(H_1+70); im.paste(Image.open(f'{o}/{i*15:04}.jpg').resize((W_1, H_1), Image.LANCZOS), (x, y)); d.text((x, y+H_1+12), str(i+1), '#111', F(26, '-Bold')); d.text((x+34, y+H_1+15), TXT[i], '#333', F(21))
    im.save(f'{o}/germinal-lumiere-partout.jpg', quality=93)
