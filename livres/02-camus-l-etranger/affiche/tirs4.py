"""Livre 2 · 20 et 21, trois autres idées pour les cinq coups (images fixes, à choisir).
E : à chaque coup, un soleil de plus, et une ombre de plus. F : à chaque coup, l'ombre de Meursault s'allonge ; au cinquième elle recouvre l'homme. G : à chaque coup, le ciel se fend.
PYTHONPATH=outils python3 …/tirs4.py"""
from tirs3 import *
OUT = 'out/camus-tirs4'
def horizon(HZ, X=540, l=0):
    s = carre(-10, HZ, 1100, 900, BF)
    for i, (y, c) in enumerate(((10, '#17508f'), (24, BL), (42, '#2f7fd2'))): s += p(poly([(x, HZ+y+(2+1.5*i)*S(x/95+i*1.7)) for x in np.linspace(-10, 1090, 120)]+[(1090, HZ+200), (-10, HZ+200)]), c)
    f = lambda d, a: poly([(x, HZ+64+d+a*S(x/170+.6)) for x in np.linspace(-10, 1090, 120)]+[(1090, 1400), (-10, 1400)]); return s+p(f(-5, 6), CR)+p(f(7, 6), '#a9cdf2')+p(f(12, 6), JO)+p(f(38, 5), JA)
def ombres(x, y, k, D, c=JF): return ''.join(g(f'translate({x} {y}) scale({k})', g(f'matrix(-1 0 {-a} {-b} 0 0)', homme(vide=c))) for a, b in D)
def moi(x, y, k): return g(f'translate({x} {y}) scale({-k} {k})', homme())


def Ee(j):
    HZ = 640; s = fond(BL); L = [(540, 180, 98)] if not j else [(132, 452, 98), (308, 262, 98), (540, 180, 98), (772, 262, 98), (948, 452, 98)]
    s += ''.join(el(x, y, r*1.26, r*1.26, '#2f7fd2') for x, y, r in L)
    s += ''.join(el(x, y, r, r, JA) for x, y, r in L)+horizon(HZ)
    X, Y = 300, 830; D = [(0, 1.0)] if not j else [((X-x)/330*(-1), 1.25 if abs(x-540) < 300 else .95) for x, _, _ in L]
    D = [(0.12, 1.0)] if not j else [(-1.5, .72), (-.78, 1.12), (.0, 1.3), (.78, 1.12), (1.5, .72)]
    s += ombres(X, Y, .19, [(-a, b) for a, b in D])
    x, y, k = 760, 836, .19; s += el(x+8, y+8, 74 if not j else 104, 9 if not j else 15, JF)
    return s+g(f'translate({x} {y}) scale({k})', homme20(46.2, 1))+moi(X, Y, .19)


def Ff(j):
    """Le soleil est bas, à gauche, hors du cadre. L'ombre part vers l'homme."""
    b = lambda d: [(x, 260+d+x*.10+20*S(x/118+.4)+9*S(x/52+1.2)) for x in np.linspace(-20, 1100, 160)]; e = P4.eau
    s = fond(JA)+e(b(52), JO)+e(b(12), '#a9cdf2')+e(b(0), CR)+e(b(-26), CI3)+e(b(-66), CI2)+e(b(-104), CR)+e(b(-118), CI1)+e(b(-176), BL)+e(b(-240), CR)+e(b(-252), '#1b5ca4')
    X, Y, k = 196, 690, .155; L = .55 if not j else 6.6                         # la longueur de l'ombre, en hauteurs d'homme
    s += g(f'translate({X} {Y}) scale({k})', g(f'matrix({-(1 if not j else 1.0)} 0 {-L} {-.12*L:.3f} {0} 0)', '') )
    H = 700*k; dx, dy = L*H, .16*L*H; w0, w1 = 30, 34 if not j else 96
    # une vraie silhouette, qui s'élargit en s'éloignant
    def proj(x, y): u = -y/700; w = mix(1, w1/w0, max(0, u)); return X+dx*u-x*k*w*.10, Y+dy*u+x*k*w*.98
    from paysages4 import dd as _d4
    sil = lissage([(-36, 0, 1), (-40, -200), (-54, -340), (-66, -470), (-66, -548), (-46, -588), (-20, -604), (-20, -620), (-42, -636), (-52, -668), (-38, -702), (0, -718), (38, -702), (52, -668), (42, -636), (20, -620), (20, -604), (46, -588), (66, -548), (66, -470), (54, -340), (40, -200), (36, 0, 1), (6, 0, 1), (0, -250, 1), (-6, 0, 1)], 10)
    s += p(poly([proj(x, y) for x, y in sil]), '#1a4b8c' if j else JF)
    s += g('translate(796 786) scale(.155)', homme20(46.2, 1) if not j else homme20(46.2, 1, '#a9cdf2'))
    return s+moi(X, Y, k)


def Gg(j):
    HZ = 760; s = fond(JA)
    T = [(-20, -20), (1100, -20), (1100, HZ+4), (-20, HZ+4)]; F = [[(560, -20), (522, 120), (596, 236), (548, 372), (602, 500), (566, 640), (590, HZ+4)]]
    if j: F += [[(180, -20), (226, 130), (164, 250), (232, 404), (190, 560), (222, HZ+4)], [(850, -20), (806, 150), (880, 300), (822, 450), (868, 610), (846, HZ+4)], [(-20, 210), (164, 250), (330, 214), (548, 372)], [(596, 236), (720, 190), (880, 300), (1100, 236)]]
    from shapely.geometry import LineString
    def eclat(q, w0, w1):
        n = len(q); return UU([Pg([(a[0]-u/2, a[1]-u*.12), (a[0]+u/2, a[1]+u*.12), (b[0]+v/2, b[1]+v*.12), (b[0]-v/2, b[1]-v*.12)]).convex_hull if abs(b[1]-a[1]) > abs(b[0]-a[0])*.7 else Pg([(a[0], a[1]-u/2), (a[0], a[1]+u/2), (b[0], b[1]+v/2), (b[0], b[1]-v/2)]) for i, (a, b) in enumerate(zip(q, q[1:])) for u, v in [(mix(w0, w1, i/(n-1)), mix(w0, w1, (i+1)/(n-1)))]])
    W = [(58, 3)] if not j else [(120, 8), (92, 4), (84, 4), (56, 22), (22, 52)]; fente = UU([eclat(q, *w) for q, w in zip(F, W)])
    c = Pg(T).difference(fente); P = [c] if c.geom_type == 'Polygon' else list(c.geoms); r = random.Random(2)
    for i, q in enumerate(P):
        if q.area < 900: continue
        s += p(dd_(q), (BL, '#1b66b6', '#2576cb')[i % 3 if j else 0])
    s += horizon(HZ)
    X, Y = 300, 912; s += ombres(X, Y, .18, [(.10, .9)])
    return s+couche_(760, 918, .18)+moi(X, Y, .18)


ID = [('E · les cinq soleils', Ee), ("F · l'ombre", Ff), ('G · le ciel se fend', Gg)]
def dessine(k): k = int(round(k)); return ID[k//2][1](k % 2)
if __name__ == '__main__':
    rendre(dessine, OUT, 0, 0, instants=range(6))
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 32); w, h, m = 800, 1007, 26; im = Image.new('RGB', (3*w+4*m, 2*(h+64)+m), '#f4efe6'); d = ImageDraw.Draw(im)
    for i, (n, _) in enumerate(ID):
        for j in (0, 1): x, y = m+i*(w+m), j*(h+64); im.paste(Image.open(f'{OUT}/{15*(2*i+j):04}.jpg').resize((w, h), Image.LANCZOS), (x, y+60)); d.text((x, y+14), '« encore quatre fois »' if j else n+' · « il tire »', font=f, fill='#241e21')
    im.save('out/envoi/coups-de-feu-autres-idees.jpg', quality=91)
