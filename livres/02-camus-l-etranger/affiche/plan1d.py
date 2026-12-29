"""Livre 2 · plans 1 et 2, le télégraphe refait en symétrie (images fixes, à valider). Tout est construit sur l'axe x = 540.
Deux rangées de poteaux mènent à l'asile. 0 : une fenêtre allumée. 1 : elle est éteinte, la nouvelle court des deux côtés à la fois. 2 : le jour, il a le télégramme.
Écarté : un seul poteau au centre (il semblait lui sortir de la tête).
PYTHONPATH=outils python3 …/plan1d.py"""
from plan1c import *
from lot28 import lui1
OUT = 'out/camus-plan1d'
def deux(s): return s+g('translate(1080 0) scale(-1 1)', s)
def sol(y, h=0):
    """Le sol : une ligne de collines, puis du jaune uni."""
    return p(f'M-10 {y-h}C160 {y-h-46} 330 {y-h-30} 540 {y-h+6}C750 {y-h-30} 920 {y-h-46} 1090 {y-h}V1400H-10Z', JO)+p(f'M-10 {y+34}Q540 {y-22} 1090 {y+34}V1400H-10Z', JA)
def asile(k, y):
    """L'asile, de face : une moitié dessinée, l'autre en miroir ; une fenêtre seule au milieu."""
    d = carre(350, 520, 130, 140, PAP)+carre(350, 646, 130, 14, SAB)+carre(340, 506, 140, 18, CR)+carre(344, 524, 136, 5, OMB_)
    for x, y_, c in [(a, b, CR) for b in (540, 602) for a in (372, 428)]+[(492, 474, PAP)]: d += carre(x-3, y_-3, 24, 39, c)+carre(x, y_, 18, 33, BF)+carre(x-11, y_-1, 7, 35, BL)+carre(x+22, y_-1, 7, 35, BL)+carre(x-5, y_+35, 28, 4, CR if c == CR else SAB)
    m = carre(474, 452, 132, 208, CR)+carre(464, 438, 152, 17, CR)+carre(468, 455, 144, 5, OMB_)+carre(525, 398, 30, 42, CR)+carre(520, 392, 40, 7, CR)+ar(532, 408, 16, 22, BF)+tr('M540 392V368', BF, 4)
    m += ar(512, 590, 56, 70, PAP)+ar(517, 596, 46, 64, BL)+tr('M540 598V660', BF, 3)+carre(502, 658, 76, 6, CR)+carre(494, 664, 92, 6, PAP)
    m += carre(526, 527, 28, 43, PAP)+carre(530, 531, 20, 35, BF)+carre(518, 530, 8, 37, BL)+carre(554, 530, 8, 37, BL)
    return g(f'translate(540 {y}) scale({k}) translate(-540 -664)', deux(d+cypres(312, 664, .92)+cypres(272, 668, .62))+m)
def fen(k, y): return g(f'translate(540 {y}) scale({k}) translate(-540 -664)', carre(524, 525, 32, 47, '#ffd873')+carre(529, 530, 22, 37, JA)+tr('M540 530V567M529 547H551', JF, 2.2))
def poteau(x, y, h, c, ci, H=1010, bras=((70, 96), (170, 78))):
    s = p(f'M{x-13*h:.1f} {y}L{x-9*h:.1f} {y-H*h:.1f}h{18*h:.1f}L{x+13*h:.1f} {y}Z', c); T = []
    for dy, l in bras:
        yb = y-H*h+dy*h; s += carre(x-l*h, yb, 2*l*h, 15*h, c)
        for a in (x-(l-12)*h, x+(l-12)*h): s += carre(a-7*h, yb-26*h, 14*h, 26*h, ci); T.append((a, yb-24*h))
    return s, T
def fl(a, b, c, w, pend=.13): return f'<path d="M{a[0]:.1f} {a[1]:.1f}Q{(a[0]+b[0])/2:.1f} {(a[1]+b[1])/2+abs(b[0]-a[0])*pend:.1f} {b[0]:.1f} {b[1]:.1f}" fill="none" stroke="{c}" stroke-width="{w:.1f}"/>'
def pt(a, b, u, pend=.13): m = ((a[0]+b[0])/2, (a[1]+b[1])/2+abs(b[0]-a[0])*pend); return tuple((1-u)**2*a[i]+2*u*(1-u)*m[i]+u*u*b[i] for i in (0, 1))


_r = random.Random(12); ETO = [(_r.uniform(8, 530), _r.uniform(10, 610), _r.choice((2.5, 3, 4, 5)), CR if i % 5 else JA) for i in range(46)]
def J(k):
    j = k == 2
    HZ = 640; KA = .86; YA = 672
    s = asile(KA, YA); s = sol(HZ)+s
    P = [(540-455/z, HZ+ (560)/z, 1/z) for z in (1., 1.55, 2.3)]
    r = random.Random(4); t_ = ''.join(L20.touffe(x, y, .6+(y-700)/520) for x, y in ((250, 1010), (330, 905), (180, 1200), (360, 1140), (60, 1290)))
    s += deux(t_)
    s = fond(BL)+el(540, 250, 122, 122, JA)+s if j else fond(BN)+deux(''.join(el(round(x), round(y), a, a, c) for x, y, a, c in ETO))+nuit(s)+(fen(KA, YA) if k == 0 else '')
    c, ci, cf = (INK, CR, INK) if j else ('#04101f', '#8fb8ea', '#4f80bd'); q = ''; T = []
    for x, y, h in P:
        a, b = poteau(x, y, h, c, ci); q = a+q; T.append(b)
        if j: s += deux(p(f'M{x-12*h:.1f} {y}L{x-(9+70)*h:.1f} {y+250*h:.1f}h{18*h:.1f}L{x+12*h:.1f} {y}Z', JF))
    T = [[(a-330, b-300) for a, b in T[0]]]+T+[[(540-66*KA, YA+(462+7*i-664)*KA) for i in range(4)]]
    for n, (A, B) in enumerate(zip(T, T[1:])): q += ''.join(fl(a, b, cf, max(2, 5*(abs(b[0]-a[0])/300)**.5)) for a, b in zip(A, B))
    if k == 1:                                              # la nouvelle vient des deux côtés à la fois
        a, b = T[2][1], T[3][1]; q += fil([pt(a, b, u) for u in np.linspace(.35, 1, 14)], JA, 5)+el(*[round(v, 1) for v in pt(a, b, .35)], 21, 21, '#ffd873', op=.35)+el(*[round(v, 1) for v in pt(a, b, .35)], 13, 13, JA)
    return s+deux(q)+(lui(540, 1010, .42, .0, .52) if j else g('translate(540 1010) scale(.42)', lui1(0).replace('#1b2f52', '#3f6ea8')))


ID = ['« maman est morte »', 'la nouvelle part', '« ou peut-être hier »']
def dessine(k): return J(int(round(k)))
if __name__ == '__main__':
    rendre(dessine, OUT, 0, 0, instants=range(3))
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 32); w, h, m = 860, 1083, 26; im = Image.new('RGB', (3*w+4*m, h+64+m), '#f4efe6'); d = ImageDraw.Draw(im)
    for i, nom in enumerate(ID): x = m+i*(w+m); im.paste(Image.open(f'{OUT}/{15*i:04}.jpg').resize((w, h), Image.LANCZOS), (x, 60)); d.text((x, 14), nom, font=f, fill='#241e21')
    im.save('out/envoi/plan-1-telegraphe-symetrique.jpg', quality=91)
