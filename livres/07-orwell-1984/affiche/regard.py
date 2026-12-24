"""Livre 7 · plans 3, 7 et 8 recomposés d'après « Regard », l'ébauche animée de l'artiste (images fixes, à valider avant d'animer).
3 : lui, en pied et petit, au bout d'un plancher qui fuit vers la pupille ; l'écran, large, est la seule lumière et couche son ombre vers nous.
7 : vue du ciel, penchée ; l'écran balaie le plancher, sa lumière s'arrête avant la table ; lui est à gauche, dans le noir.
Tout le plan 7 est dessiné dans le repère du cahier (cahier.py) : 7 → 8 est un seul mouvement de caméra.
PYTHONPATH=outils python3 livres/07-orwell-1984/affiche/regard.py   → out/orwell-regard/"""
from lot2 import *
from affiche import _f
import facade as FA
BRUN, SANG = '#6d1b0f', '#b52c19'


def tube(x, y, w, h, b=.030):
    """Écran bombé, plus large que haut."""
    r = .075*w; a, c = b*w, b*h
    return f'M{x+r:.1f} {y:.1f}Q{x+w/2:.1f} {y-c:.1f} {x+w-r:.1f} {y:.1f}Q{x+w:.1f} {y:.1f} {x+w:.1f} {y+r:.1f}Q{x+w+a*.6:.1f} {y+h/2:.1f} {x+w:.1f} {y+h-r:.1f}Q{x+w:.1f} {y+h:.1f} {x+w-r:.1f} {y+h:.1f}Q{x+w/2:.1f} {y+h+c:.1f} {x+r:.1f} {y+h:.1f}Q{x:.1f} {y+h:.1f} {x:.1f} {y+h-r:.1f}Q{x-a*.6:.1f} {y+h/2:.1f} {x:.1f} {y+r:.1f}Q{x:.1f} {y:.1f} {x+r:.1f} {y:.1f}Z'
OY, OH = 236, 800                                               # la bande de l'œil que l'écran montre
def poste(x, y, k, oeil_, bord=26):
    """L'écran : le même œil, dans un cadre large. (x, y) : son coin ; k : échelle de l'œil."""
    w, h = 1080*k, OH*k; b = bord*k/.65; s = p(tube(x-b, y-b, w+2*b, h+2.7*b), NO)+tr(tube(x-b, y-b, w+2*b, h+2.7*b), '#39404d', 3*k/.65)
    s += ''.join(p(cadre(x+w/2+i*11*k/.65-2, y+h+.75*b, 4*k/.65, .62*b), TF) for i in range(-9, 10))
    T = tube(x, y, w, h); return s+clip(T, g(f'translate({x} {y-OY*k:.2f}) scale({k:.5f})', oeil_))+tr(T, TC, 4*k/.65)


# ------------------------------------------------------------ 3
K3, X3, Y3 = .64, 194.4, 118; PUP = Y3+(640-OY)*K3; SOL = 806
def piece3(t, ech=1., oeil_=None, lui_=True):
    F = lambda x, y: (540+(x-540)*(y-PUP)/(1360-PUP), y)         # x compté en bas de l'image ; tout fuit vers la pupille
    s = p(cadre(-700, -600, 2500, 1500), VN); cx, cy = 540, PUP+20
    for q, c in ((1.95, '#5c170c'), (1.60, BRUN), (1.30, '#82200f'), (1.04, VF), (.80, SANG)): s += el(cx, round(cy), round(560*q), round(440*q), c)
    for i in range(-12, 25): s += p(cadre(i*62-18, -600, 30, 1500), '#2a0904', op=.13)
    s += p(cadre(-700, SOL-30, 2500, 30), '#2a0b06')+p(cadre(-700, SOL-30, 2500, 5), SANG)
    # le plancher : la lumière de l'écran en éclaire sept lames
    L = 196; r = random.Random(8); lit = {0: PA, 1: TC, 2: TU, 3: '#2b9da0'}
    for i in range(-16, 17):
        x0, x1 = 540+(i-.5)*L, 540+(i+.5)*L; n = abs(i); c = lit.get(n) or ('#4a140c' if i % 2 else '#3a0f08')
        s += p(Q(F(x0, SOL), F(x1, SOL), F(x1, 2200), F(x0, 2200)), c)
        z = r.uniform(0, .3)
        for k in range(7):
            y = PUP+(SOL-PUP)*(1.02+z)*1.36**k
            if y > SOL+6: a, b = F(x0, y), F(x1, y); s += tr(f'M{a[0]:.1f} {y:.1f}H{b[0]:.1f}', TN if n < 4 else '#210804', 2+.004*(y-SOL))
        a, b = F(x0, SOL), F(x0, 2200); s += tr(f'M{a[0]:.1f} {a[1]}L{b[0]:.1f} {b[1]}', TN if -3 <= i <= 4 else '#210804', 4)
        for q in ((.3, .62) if n < 4 else ()): a, b = F(mix(x0, x1, q), r.uniform(900, 1050)), F(mix(x0, x1, q), r.uniform(1130, 1330)); s += tr(f'M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}', TF, 2, .55)
    a, b = F(540-3.5*L, SOL), F(540+3.5*L, SOL)
    s += p(Q((X3+30, Y3+OH*K3+30), (X3+1080*K3-30, Y3+OH*K3+30), F(540+3.5*L, 2200), F(540-3.5*L, 2200)), TC, op=.10)
    s += tr(f'M{540} {Y3-20}V-600', NO, 12)+poste(X3, Y3, K3, fin(oeil_ if oeil_ else oeil(.93, 150, fond(NO), t, .35), ech*K3, .2))
    if lui_:
        X, Y, k = 540, 1052, .74; o = 58
        s += p(Q((X-o*.62, Y-6), (X+o*.62, Y-6), (X+o*2.3, 2200), (X-o*2.3, 2200)), NO)
        s += g(f'translate({X+2*S(.9*t):.1f} {Y}) scale({k} {k*(1+.004*S(2*t)):.4f})', winston()+lisere(TC, -1)+lisere(TC, 1))
    return s
def cadre3(t, Z=1.):
    """La caméra du 3 au 4 : elle avance droit dans la pupille."""
    q = (1-1/Z); r = mix(150, 300, _f(1, 5.2, Z)); v = None
    if Z > 1.9: n = _f(1.9, 3.4, Z); v = fond(TN)+g(f'translate(540 640) scale({.46*mix(1, .9, n):.4f}) translate(-540 -640)', vue4(8.6))+(fond(NO, op=round(1-n, 3)) if n < 1 else '')
    return g(f'translate(540 {mix(680, 680, q):.1f}) scale({Z:.4f}) translate(-540 {-mix(680, PUP, min(1, q*1.18)):.1f})', piece3(t, Z, oeil(.93, r, v or fond(NO), t, 1)))


# ------------------------------------------------------------ 7 et 8, dans le repère du cahier
MUR, TX0, TX1, TY0, TY1 = -1330, -1150, 560, -560, 545          # le pied du mur ; la table
S7, R7, C7 = .315, -15., (322, 850)                             # la caméra du plan 7 : échelle, penchant, place du cahier
KE7, EX7 = 1.27, 330                                            # l'écran : échelle de l'œil, bord gauche
def faisceau(b):
    """b : balayage, de 0 (il s'éloigne) à 1 (il rase la table). Bord gauche et bord droit de la lumière au sol."""
    return [(mix(620, 600, b), MUR), (EX7+1080*KE7+80, MUR), (mix(5200, 3900, b), 3600), (mix(3000, 760, b), 3600)]
def plancher(c, joint, graine, x0=-2400, x1=5200):
    r = random.Random(graine); s = ''; w = 232
    for i, x in enumerate(range(x0, x1, w)):
        y = MUR-r.uniform(0, 900)
        while y < 3400: h = r.uniform(820, 1350); s += p(cadre(x, max(y, MUR), w, y+h-max(y, MUR)), r.choice(c)) if y+h > MUR else ''; s += tr(f'M{x} {y+h:.0f}H{x+w}', joint, 9) if y+h > MUR else ''; s += ''.join(tr(f'M{x+w*q:.0f} {max(y, MUR)+h*.25:.0f}q9 {h*.15:.0f} 0 {h*.3:.0f}', joint, 5, .35) for q in (.3, .68)); y += h
        s += tr(f'M{x} {MUR}V3400', joint, 9)
    return s
def lit7(x, y, a):
    """Son lit vide, vu du ciel : le regard passe dessus et ne trouve personne."""
    b = p(cadre(-400, -760, 800, 1560), NO)+p(cadre(-370, -700, 740, 1440), PO)+p(cadre(-370, -700, 700, 1440), PA)+p(CA.main(CA.rect(-290, -650, 250, -330), 9, 21), '#ffffff')+p(CA.main([(-290, -372), (250, -380), (250, -330), (-290, -330)], 5, 22), PO)+tr('M-200 -560Q-60 -500 90 -540M-120 -450Q20 -420 160 -470', PO, 9)
    b += p(CA.main([(-385, -190), (385, -230), (388, 760), (-388, 760)], 8, 23), TF)+p(CA.main([(-385, -190), (385, -230), (385, -110), (-385, -70)], 6, 24), TC)+tr('M-260 40Q-200 360 -280 700M60 0Q120 340 40 720M250 60Q230 300 290 560', TN, 9)
    return g(f'translate({x} {y}) rotate({a})', b+''.join(tr(f'M-420 {v}H420', NO, 40)+tr(f'M-410 {v-9}H410', '#4a5468', 8)+el(-420, v, 34, 34, NO)+el(420, v, 34, 34, NO) for v in (-780, 800)))
def piece7(b=.5, t=18.2, regard=None):
    s = p(cadre(-4000, -5200, 9500, 9500), '#0b0d12')+plancher(('#10151d', '#121923', '#0e131a'), '#080a0e', 3)
    P = faisceau(b); s += clip(poly(P), plancher((TU, '#4abfc0', '#68cbc9', '#2b9da0', '#8ad4d2'), TN, 5)
        +''.join(p(Q((EX7+500+q*420, MUR), (EX7+640+q*420, MUR), (900+q*1300+900*(1-b), 3600), (420+q*1300+900*(1-b), 3600)), PA, op=.13) for q in range(4))
        +p(Q((1330, 760), (1330, 1500), (1500, 2700), (2500, 2700), (2130, 1500)), TN, op=.85)+lit7(1770, 660, 0))
    # le mur, l'écran
    s += p(cadre(-4000, -5200, 9500, 5200+MUR), '#0f2226'); cx, cy = EX7+540*KE7, MUR-OH*KE7/2-90
    s += clip(cadre(-4000, -5200, 9500, 5200+MUR), ''.join(el(cx, cy, 1080*q, 860*q, c) for q, c in ((1.55, '#0d2b30'), (1.28, '#0e383d'), (1.04, TN))))
    s += p(cadre(-4000, MUR-46, 9500, 46), '#0a1418')+tr(f'M-4000 {MUR-46}H5500', TF, 8)
    s += poste(EX7, MUR-OH*KE7-160, KE7, oeil(.86, 150, fond(NO), t, 1, regard if regard is not None else mix(150, 60, b)))
    # la table et sa chaise, dans l'angle mort
    s += p(cadre(TX0+60, TY0+70, TX1-TX0+10, TY1-TY0+60), '#05070a', op=.85)+p(cadre(-400, 560, 330, 330), '#0a0d12')+tr(cadre(-400, 560, 330, 330), '#2a3140', 7)
    s += p(cadre(TX0, TY0, TX1-TX0, TY1-TY0), '#0b0d12'); bois = ''
    for i in range(-7, 7): bois += tr(f'M-1500 {i*92}C-900 {i*92+14*S(i*2.1):.0f} -300 {i*92-12*S(i):.0f} 300 {i*92+9*C(i*1.7):.0f}S1200 {i*92+8} 1600 {i*92}', '#1b212c', 4)+tr(f'M{(i*337)%900-700} {i*92+38}q90 -13 190 4', '#161b25', 4)
    return s+clip(cadre(TX0, TY0, TX1-TX0, TY1-TY0), bois)+tr(f'M{TX0} {TY0}H{TX1}V{TY1}', TF, 8)+tr(f'M{TX1} {TY1}H{TX0}', '#2a3140', 7)
def scene78(e=0., o=0., b=.5, t=18.2):
    """e : 0 vue du ciel, 1 la table ; o : le cahier s'ouvre. Une seule caméra."""
    Z = zoom(S7, 1.04, e); u = (Z-S7)/(1.04-S7) if e else 0; q = 1-(1-u)*S7/Z; X, Y, R = mix(C7[0], 640, q), mix(C7[1], 560, q), mix(R7, -5, q); v = rampe(.35, .9, o); W_, H_ = CA.W, CA.H
    s = piece7(b, t)
    if v > 0: s += p(CA.main(CA.rect(-W_*1.5-60, -H_/2-60, W_/2+76, H_/2+82), 10, 61, 5), '#1d2430', op=v)
    s += CA.lui(t, -235, 640)
    s += g(f'translate({W_/2+150} -170)', p(cadre(-52, -50, 108, 108), '#05070a')+p(cadre(-56, -58, 104, 104), '#2a3140')+el(-4, -6, 34, 34, '#0b0d12')+el(-4, -6, 24, 24, '#4a140c')+p('M-22 -14a20 20 0 0 1 20 -12l-2 7a13 13 0 0 0 -12 8Z', PA))
    s += g(f'translate({W_/2+128} 90) rotate(13)', p('M-9 -124H7L4 112H-6Z', VE)+p('M-1 -124H7L4 112H-1Z', VF)+p('M-6 112H4L-1 164Z', PA)+tr('M-1 128V158', NO, 2))
    s += CA.livre(o, g(f'translate({-W_/2} {-H_/2}) scale({W_/1080:.6f})', page9(23.5)))
    return g(f'translate({X:.2f} {Y:.2f}) rotate({R:.3f}) scale({Z:.5f})', fin(s, Z, .12))


def fin6(b=.0):
    """La fin du 6 : on baisse les yeux vers le pavé. L'ombre de l'effacé couvre la gauche ; son bord est exactement celui de la lumière du 7."""
    r = random.Random(12); s = ''; P = faisceau(b)
    for i in range(-10, 24):
        for j in range(-16, 14): s += p(cadre(i*380+(j % 2)*190, j*380, 368, 368), r.choice([TF, '#23858a', '#1c757a', '#279094']))
    s = p(cadre(-4000, -6000, 9500, 9800), TN)+s; (x0, y0), (x1, y1) = P[0], P[3]; k = (x1-x0)/(y1-y0); X = lambda y: x0+k*(y-y0)
    return g(f'translate({C7[0]} {C7[1]}) rotate({R7}) scale({S7})', s+p(Q((-5000, -6000), (X(-6000), -6000), (X(3600), 3600), (-5000, 3600)), NO))


FIXES = {'2-fin': lambda: g('translate(540 680) scale(8) translate(%.2f %.2f)' % (-FA._c[0], -FA._c[1]), FA.facade(VE, 1.45, .40, 5.6, fin(piece3(5.6, 8*FA.KE), 8*FA.KE))),
         '3': lambda: piece3(6.6), '3-4a': lambda: cadre3(7.4, 1.8), '3-4b': lambda: cadre3(7.8, 3.6), '4': lambda: L1.dessin(9.4), '6': lambda: L1.dessin(16.9), '6-fin': fin6,
         '7a': lambda: scene78(b=.0), '7': lambda: scene78(b=.55), '7b': lambda: scene78(b=1.), '7-8': lambda: scene78(.5, 0, 1.), '8a': lambda: scene78(1., 0, 1.), '8': lambda: scene78(1., 1., 1.)}
if __name__ == '__main__':
    O = Path('out/orwell-regard'); O.mkdir(parents=True, exist_ok=True)
    for n in sys.argv[1:] or FIXES: PI.Image.fromarray(image(FIXES[n](), MOT)).save(O/f'{n}.jpg', quality=94)
