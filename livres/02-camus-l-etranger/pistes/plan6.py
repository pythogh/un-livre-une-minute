"""Livre 2 · plan 6 « Il fume, il boit un café au lait… » : deux pistes en images fixes (25 décembre, tard), pour aller avec la fourche (plan 5, piste B).
A : le ponton. B : le café, l'enterrement par la porte. Il ne s'assoit plus sur le cercueil.
PYTHONPATH=livres/02-camus-l-etranger/affiche:livres/02-camus-l-etranger/pistes:outils python3 livres/02-camus-l-etranger/pistes/plan6.py"""
from plan5bis import *
import lot7 as L7
from lot1 import cigarette, fumee
SORTIE = 'out/pistes-6'
def tasse(k=1): return g(f'scale({k})', p(poly(lissage([(-46, -58, 1), (-44, -26), (-24, -2), (24, -2), (44, -26), (46, -58, 1)], 8)), CR_)+tr('M44 -46Q74 -46 66 -26Q58 -10 36 -16', CR_, 9)+el(0, -58, 46, 9, '#c98f4e')+p('M-66 0H66L52 9H-52Z', SAB))
def assis(x, y, k, coupe=True, vide=None, t=14.0):
    """Assis, tourné vers la droite, la cigarette dans une main ; (x, y) : l'assise."""
    mv, mr = (-200, -520), (30, -346); s = L7.corps_pose(x, y-14*k/.4, 0, k, (-158, 152), (-150, 146), -.25, 1, mv, mr, -4); cx, cy = x-k*(mv[0]-30), y-14*k/.4+k*(mv[1]+346-16)
    return s+g(f'translate({cx:.1f} {cy:.1f}) scale({k})', g('scale(.72)', cigarette(t, 96))), (cx+69*k, cy-4)
def etoiles(n, y1, graine=5): r = random.Random(graine); return ''.join(el(r.uniform(0, 1080), r.uniform(0, y1), a, a, MER) for a in [r.choice((2.5, 3, 4)) for _ in range(n)])
def petit(x, y, k, sens, c, i, chap=True): return g(f'translate({x} {y}) scale({sens*k} {k})', homme(t=i, vide=c, penche=-10, tete=-12)+('' if not chap else ''))


# ---------------------------------------------------------------- A : au bout du chemin, le ponton
def p6A():
    HZ = 760; s = fond(BF)+etoiles(90, 640)+halo(770, 330, 128, BF, '#2f66a8', 5, 44)+el(770, 330, 128, 128, JA)
    s += carre(-60, HZ, 1220, 700, BN)
    r = random.Random(4)                                       # la mer, et la lune dedans
    for i in range(60): y = HZ+8+(560)*((i/60)**1.25); w = r.uniform(24, 90)*(.5+(y-HZ)/420); x = r.uniform(-40, 1080); s += tr(f'M{x:.0f} {y:.0f}q{w*.25:.0f} {-7-(y-HZ)*.01:.0f} {w*.5:.0f} 0t{w*.5:.0f} 0', '#1f4a86', 4+(y-HZ)/160)
    for i in range(15): y = HZ+10+36*i*(1+.03*i); w = (118 if i % 2 else 82)*(1-.030*i)+r.uniform(-12, 16); s += p(f'M{770-w:.0f} {y:.0f}h{2*w:.0f}l-14 {8+i*.7:.0f}h{-2*w+28:.0f}Z', JA)
    # la colline derrière lui, le chemin, et là-haut l'enterrement qui continue sans lui
    s += p(poly(lissage([(-60, 560, 1), (90, 540), (220, 556), (330, 610), (420, 690), (520, 752), (560, 764, 1), (-60, 764, 1)], 10)), '#0c1f3a')+p(poly(lissage([(560, 764, 1), (440, 730), (380, 690), (300, 640), (250, 600), (206, 562, 1), (226, 566, 1), (276, 602), (330, 640), (412, 690), (470, 728), (610, 764, 1)], 10)), '#5b87bf')
    s += ''.join(g(f'translate({x} {y}) scale({k})', p(poly(lissage([(0, -120, 1), (15, -70), (17, -24), (0, 2, 1), (-17, -24), (-15, -70)], 8)), '#081528')) for x, y, k in ((24, 552, 1.0), (62, 548, .8), (262, 580, .8)))
    s += el(150, 512, 76, 60, '#3d3a24')+el(150, 520, 50, 40, '#6b5215')+el(150, 520, 26, 22, '#c98600')
    s += ''.join(petit(x, y, .066, sg, '#050c18', i) for i, (x, y, sg) in enumerate(((98, 548, -1), (114, 550, -1), (128, 552, -1), (178, 552, 1), (194, 554, 1), (212, 558, 1))))+p('M132 540L170 538L176 546L172 556H136L129 548Z', '#050c18')+tr('M152 512V500', '#050c18', 3)+el(152, 518, 6, 8, JA)
    s += ponton(); y = 1010
    b, (cx, cy) = assis(742, y-18, .66); s += g(f'translate(604 {y-16})', tasse(.92)+tr('M-10 -78Q-26 -104 -6 -126T-14 -176', CR_, 6, .8))+b+fumee(cx, cy, 14, 470, CR, 2.3); return s
def ponton(eau='#1f4a86'):
    y = 1010; s = ''.join(carre(x, y+20, 26, 420, '#060f1d')+carre(x+20, y+20, 6, 420, '#6b4b10') for x in (60, 300, 540, 760))+''.join(tr(f'M{x+13} {y+70}L{x+253} {y+230}', '#060f1d', 13) for x in (60, 300, 520))
    s += p(f'M-20 {y-34}H812L846 {y}H-20Z', '#5a3f12')+''.join(tr(f'M{x} {y-34}L{x+22} {y}', '#2a1c0c', 4) for x in range(-10, 830, 56))+p(f'M-20 {y}H846V{y+30}H-20Z', '#14100c')+tr(f'M-20 {y-34}H812', JO, 4)
    s += ''.join(p(f'M{x+13-w:.0f} {yy}h{2*w}l-6 7h{-2*w+12}Z', eau) for x in (60, 300, 540, 760) for yy, w in ((1236, 40), (1262, 26)))
    return s
def p8A():
    """Le lendemain, même ponton, plein soleil : il plonge."""
    HZ = 760; s = fond(JA)+halo(770, 330, 150, JA, '#ffe08a', 5, 50)+el(770, 330, 150, 150, CR_)+p(poly(lissage([(-60, 560, 1), (90, 540), (220, 556), (330, 610), (420, 690), (520, 752), (560, 764, 1), (-60, 764, 1)], 10)), JO)
    s += p(poly(lissage([(560, 764, 1), (440, 730), (380, 690), (300, 640), (250, 600), (206, 562, 1), (226, 566, 1), (276, 602), (330, 640), (412, 690), (470, 728), (610, 764, 1)], 10)), CR)+''.join(cyp(x, y, k) for x, y, k in ((24, 552, 1.0), (62, 548, .8), (262, 580, .8)))+''.join(croix_(x, y, .8) for x, y in ((112, 546), (142, 552), (172, 548)))
    s += carre(-60, HZ, 1220, 700, BL)+carre(-60, HZ-3, 1220, 6, CR); r = random.Random(4)
    for i in range(60): y = HZ+8+560*((i/60)**1.25); w = r.uniform(24, 90)*(.5+(y-HZ)/420); x = r.uniform(-40, 1080); s += tr(f'M{x:.0f} {y:.0f}q{w*.25:.0f} {-7-(y-HZ)*.01:.0f} {w*.5:.0f} 0t{w*.5:.0f} 0', MER if i % 3 else BF, 4+(y-HZ)/160)
    s += ponton(BF)+g('translate(560 994) rotate(8)', '')+L7.corps_pose(905, 690, 98, .66, (-10, 312), (0, 311), -1.05, -50, (-110, -756), (-90, -764), 6)
    return s


# ---------------------------------------------------------------- B : le café ; par la porte, on enterre sa mère
def arcade(x0, x1, y0, yb): r = (x1-x0)/2; return f'M{x0} {yb}V{y0+r}A{r} {r} 0 0 1 {x1} {y0+r}V{yb}Z'
def dehors():
    d0 = L19.pose19; L19.pose19 = lambda i, *a: '' if i < 0 else d0(i, *a)
    try: m = L19.monde(10.3)
    finally: L19.pose19 = d0
    return pays2(10.3)+m
def p6B():
    N, M = '#0a1526', '#10294b'; s = fond(M); ar = arcade(120, 830, 110, 1010)
    s += ''.join(carre(x, -10, 70, 780, '#123058') for x in range(-10, 1100, 140))+carre(-60, 770, 1220, 250, '#0c1f3a')+carre(-60, 764, 1220, 9, '#1f4a86')
    s += p(arcade(92, 858, 82, 1010), '#0a1a31')+clip(ar, g('translate(-52 90) scale(1.02)', dehors()))+f'<path d="{ar}" fill="none" stroke="{JO}" stroke-width="7"/>'
    s += p('M120 1010V465L64 440V1040Z', BL)+''.join(p(f'M110 {y}L74 {y-6}V{y+56}L110 {y+58}Z', BF) for y in (500, 590, 680, 770, 860))                  # le battant ouvert
    s += carre(-60, 1010, 1220, 400, N)
    for j in range(5):                                          # le carrelage, et le soleil qui entre
        for i in range(-8, 9):
            f = lambda yy: .6+.9*(yy-1010)/350; a, b = 1010+350*(j/5)**1.3, 1010+350*((j+1)/5)**1.3
            if (i+j) % 2: s += p(poly([(540+i*118*f(a), a), (540+(i+1)*118*f(a), a), (540+(i+1)*118*f(b), b), (540+i*118*f(b), b)]), '#12305a')
    s += p('M120 1010H830L1010 1400H-60Z', JO, op=.92)+p('M160 1010H790L940 1400H20Z', JA)
    # le comptoir, les bouteilles, la lampe
    s += carre(900, 250, 240, 12, N)+carre(900, 420, 240, 12, N)+''.join(p(f'M{x} {y}v{-h}q0 -14 7 -20v-26h12v26q7 6 7 20v{h}Z', c) for x, y, h, c in ((912, 250, 62, JO), (950, 250, 50, BL), (988, 250, 70, N), (1026, 250, 56, JA), (1060, 250, 64, BL), (918, 420, 54, BL), (956, 420, 70, N), (996, 420, 58, JO), (1036, 420, 66, BF)))
    s += tr('M880 -10V120', N, 7)+p('M830 160Q836 112 880 112T930 160Z', JO)
    # lui, le dos à la porte ; sa chaise, sa table, son café
    k = .80; x, y = 560, 1108; b, (cx, cy) = assis(x, y, k); gr = y+186*k
    om = p(poly([(500, gr), (900, gr), (1010, 1400), (560, 1400)]), '#8a5a10')
    s += om+tr(f'M{x-58} {y+6}L{x-72} {gr}M{x+60} {y+6}L{x+66} {gr}M{x-56} {y+6}L{x-84} {y-230}', N, 15)+p(f'M{x-74} {y-6}H{x+74}V{y+12}H{x-74}Z', N)+tr(f'M{x-80} {y-226}Q{x-60} {y-250} {x-66} {y-120}', N, 13)
    tx, ty = 872, 1062; s += tr(f'M{tx} {ty}V{gr+20}', N, 17)+el(tx, gr+24, 74, 13, N)+b+el(tx, ty+8, 142, 25, N)+el(tx, ty, 142, 23, '#c9dcf2')+g(f'translate({tx+18} {ty+2})', tasse(1.12)+tr('M-10 -82Q-30 -112 -6 -140T-14 -200', CR_, 7, .85))
    return s+fumee(cx, cy, 14, 560, CR, 2.6)


if __name__ == '__main__':
    import os; os.makedirs(SORTIE, exist_ok=True)
    for n, f in (('A', p6A), ('A8', p8A), ('B', p6B)): cv2.imwrite(f'{SORTIE}/{n}.jpg', cv2.cvtColor(image(f()), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 92])
