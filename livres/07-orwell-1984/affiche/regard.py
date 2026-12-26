"""Livre 7 · plans 3, 6 → 7, 7 et 8, d'après « Regard », l'ébauche animée de l'artiste : sa composition, nos dessins.
3 : lui, en pied et petit, au bout d'un plancher qui fuit vers la pupille ; l'écran, un vieux poste à tube, est la seule lumière. On avance droit dans la pupille (4).
6 → 7 : l'ombre de l'effacé descend du trottoir sur le mur de la chambre ; la caméra la suit et trouve l'écran.
7 : vue du ciel, penchée ; l'écran balaie le plancher, sa lumière s'arrête avant la table ; lui est à gauche, dans le noir. 7 → 8 → 9 : une seule caméra.
Tout ce qui suit le 6 est dessiné dans le repère du cahier (cahier.py). L'œil suit la caméra : regard3, regard7."""
from lot2 import *
import meubles as ME
from affiche import _f
ENTREE = 8.85                                                  # la pupille est devenue la chambre du plan 4
BRUN, SANG = '#6d1b0f', '#b52c19'


def tube(x, y, w, h, b=.030):
    """Écran bombé, plus large que haut."""
    r = .075*w; a, c = b*w, b*h
    return f'M{x+r:.1f} {y:.1f}Q{x+w/2:.1f} {y-c:.1f} {x+w-r:.1f} {y:.1f}Q{x+w:.1f} {y:.1f} {x+w:.1f} {y+r:.1f}Q{x+w+a*.6:.1f} {y+h/2:.1f} {x+w:.1f} {y+h-r:.1f}Q{x+w:.1f} {y+h:.1f} {x+w-r:.1f} {y+h:.1f}Q{x+w/2:.1f} {y+h+c:.1f} {x+r:.1f} {y+h:.1f}Q{x:.1f} {y+h:.1f} {x:.1f} {y+h-r:.1f}Q{x-a*.6:.1f} {y+h/2:.1f} {x:.1f} {y+r:.1f}Q{x:.1f} {y:.1f} {x+r:.1f} {y:.1f}Z'
OY, OH = 236, 800                                               # la bande de l'œil que l'écran montre
def poste(x, y, k, oeil_, t, px, net=1., saute=True):
    """Un vieux poste à tube : coffre épais, boutons, haut-parleur ; verre bombé, lignes de balayage courbes, barre qui descend, image qui saute, neige.
    (x, y) : coin du verre ; k : échelle de l'œil ; px : pixels par unité, à l'écran ; net : 1 → 0, les effets s'effacent quand on entre dans l'image ; saute : des lignes décrochent (non en très gros plan, on dirait un défaut)."""
    w, h = 1080*k, OH*k; u = k/.65; b = 30*u; T = tube(x, y, w, h); C_ = tube(x-b, y-b, w+2*b, h+3.6*b)
    s = p(C_, '#07090d')+g(f'translate({-3*u:.2f} {-4*u:.2f})', p(C_, '#1b212c'))+tr(tube(x-b, y-b, w+2*b, h+3.6*b), '#4a5468', 3*u)+p(tube(x-.42*b, y-.42*b, w+.84*b, h+.84*b), '#05070a')
    yb = y+h+1.52*b                                             # sous le verre : le haut-parleur, deux boutons, le voyant
    s += ''.join(p(cadre(x+.07*w+i*11*u, yb-.42*b, 4*u, .84*b), '#4a5468') for i in range(26))
    for i, a in ((0, .5), (1, -.8)): X = x+w*(.80+.085*i); s += el(round(X, 1), round(yb, 1), round(.50*b, 1), round(.50*b, 1), '#05070a')+el(round(X-1.5*u, 1), round(yb-1.5*u, 1), round(.40*b, 1), round(.40*b, 1), '#39404d')+tr(f'M{X:.1f} {yb:.1f}l{.34*b*S(a):.1f} {-.34*b*C(a):.1f}', TC, 3*u)
    s += el(round(x+w*.955, 1), round(yb, 1), round(.13*b, 1), round(.13*b, 1), TC)
    n = int(t*15); r = random.Random(n*7+1); im = lambda q: g(f'translate({x} {y-OY*k:.2f}) scale({k:.5f})', q)
    q = im(oeil_)
    if net > .02 and px*k > .12:
        q += g(f'translate({9*k:.2f} 0)', q, .20*net)           # l'image fantôme, à droite
        c = (t+.35) % 1.45                                      # de temps en temps, quelques lignes décrochent
        if c < .30 and saute:
            for j in range(3): d = (26, -16, 9)[j]*S(math.pi*c/.30)*net; y0 = y+h*((c*1.5+.18*j+.3*(int(t/1.45) % 3)) % 1); q += clip(cadre(x, y0, w, h*(.045+.02*j)), g(f'translate({d*k:.2f} 0)', im(oeil_)))
    f = y+h*((t*.42) % 1.35); q += p(cadre(x, f-h*.34, w, h*.34), 'url(#bal)', op=round(.55*net, 3))
    pas = 15; a = min(1, max(0, (px*k*pas-3)/3))*net            # les lignes se fondent quand elles deviendraient plus fines que l'image
    if a > 0:
        for i in range(-3, int(OH/pas)+4): v = (i+.5)*pas; e = (v/OH-.5)*62; q += tr(f'M{x:.1f} {y+(v-e*.5)*k:.2f}Q{x+w/2:.1f} {y+(v+e*1.5)*k:.2f} {x+w:.1f} {y+(v-e*.5)*k:.2f}', '#05080b', 5.2*k, round(.40*a, 3))
        q += ''.join(p(cadre(x+w*r.random(), y+k*pas*r.randrange(int(OH/pas)), k*r.uniform(14, 90), 5*k), PA, op=round(r.uniform(.2, .6)*a, 3)) for _ in range(20))
    q += p(cadre(x, y, w, h), 'url(#vig)', op=round(net, 3))
    # le verre : une fenêtre s'y reflète, et un filet de lumière dans le coin
    q += p(poly(lissage([(x+.055*w, y+.10*h, 1), (x+.20*w, y+.055*h), (x+.33*w, y+.045*h, 1), (x+.25*w, y+.40*h, 1), (x+.14*w, y+.42*h), (x+.05*w, y+.46*h, 1), (x+.043*w, y+.28*h)], 8)), PA, op=round(.13*net, 3))+tr(f'M{x+.030*w:.1f} {y+.30*h:.1f}Q{x+.026*w:.1f} {y+.05*h:.1f} {x+.085*w:.1f} {y+.045*h:.1f}Q{x+.2*w:.1f} {y+.02*h:.1f} {x+.36*w:.1f} {y+.016*h:.1f}', PA, 6*u, round(.75*net, 3))
    return s+clip(T, q)+tr(T, TF, 4*u)


def suit(t, K, vif=.15):
    """Un regard : il se pose, glisse à peine, puis saute. K : (instant, x, y, durée) ; une durée courte est un saut de l'œil, une longue suit quelque chose."""
    x, y = K[0][1:3]
    for a, X, Y, *d in K[1:]: q = rampe(a, a+(d[0] if d else vif), t); x, y = mix(x, X, q), mix(y, Y, q)
    return x+2.2*S(5.1*t)+1.4*S(11.3*t+1), y+1.8*S(4.3*t+2)     # l'œil fixe ne l'est jamais tout à fait
def pupille(t): return 5*S(2.3*t)+3*S(5.7*t+1)                  # elle respire


# ------------------------------------------------------------ 3
K3, X3, Y3 = .64, 194.4, 118; PUP = Y3+(640-OY)*K3; SOL = 806
def regard3(t):
    """On arrive par la fenêtre, en bas à gauche : il nous suit pendant qu'on approche, baisse les yeux vers Winston, cligne, puis nous regarde entrer."""
    x, y = suit(t, [(0, -88, 26), (4.55, -58, 34, 1.1), (5.72, 4, 74), (6.72, 0, 0, .12)]); n = 1-rampe(7.0, 7.7, t); return x*n, y*n
def oeil3(t, r=None, dedans=None, ombre=1.):
    x, y = regard3(t); cl = max(0, S(math.pi*_f(6.60, 6.90, t))); return oeil(.93-.0011*y-.80*cl, r or 150+pupille(t)-10*rampe(6.75, 6.95, t)+10*rampe(7.0, 7.4, t), dedans or fond(NO), t, 1, x, y, ombre)
def piece3(t, ech=1., oeil_=None, net=1.):
    lui_ = True
    F = lambda x, y: (540+(x-540)*(y-PUP)/(1360-PUP), y)         # x compté en bas de l'image ; tout fuit vers la pupille
    s = p(cadre(-700, -600, 2500, 1500), VN); cx, cy = 540, PUP+20
    for q, c in ((1.95, '#5c170c'), (1.60, BRUN), (1.30, '#82200f'), (1.04, VF), (.80, SANG)): s += el(cx, round(cy), round(560*q), round(440*q), c)
    for i in range(-12, 25): s += p(cadre(i*62-18, -600, 30, 1500), '#2a0904', op=.13)
    s += p(cadre(-700, SOL-30, 2500, 30), '#2a0b06')+p(cadre(-700, SOL-30, 2500, 5), SANG)
    # le plancher : la lumière de l'écran en éclaire sept lames
    L = 196; r = random.Random(8); lit = {0: PA, 1: TC, 2: TU}
    for i in range(-16, 17):
        x0, x1 = 540+(i-.5)*L, 540+(i+.5)*L; n = abs(i); c = lit.get(n) or ('#4a140c' if i % 2 else '#3a0f08')
        s += p(Q(F(x0, SOL), F(x1, SOL), F(x1, 2200), F(x0, 2200)), c)
        z = r.uniform(0, .3)
        for k in range(7):
            y = PUP+(SOL-PUP)*(1.02+z)*1.36**k
            if y > SOL+6: a, b = F(x0, y), F(x1, y); s += tr(f'M{a[0]:.1f} {y:.1f}H{b[0]:.1f}', TN if n < 3 else '#210804', 2+.004*(y-SOL))
        a, b = F(x0, SOL), F(x0, 2200); s += tr(f'M{a[0]:.1f} {a[1]}L{b[0]:.1f} {b[1]}', TN if -2 <= i <= 3 else '#210804', 4)
        for q in ((.3, .62) if n < 3 else ()): a, b = F(mix(x0, x1, q), r.uniform(900, 1050)), F(mix(x0, x1, q), r.uniform(1130, 1330)); s += tr(f'M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}', TF, 2, .55)
    s += p(Q((X3+30, Y3+OH*K3+30), (X3+1080*K3-30, Y3+OH*K3+30), F(540+2.5*L, 2200), F(540-2.5*L, 2200)), TC, op=.10)
    s += tr(f'M{540} {Y3-20}V-600', NO, 12)+poste(X3, Y3, K3, fin(oeil_ or oeil3(t), ech*K3, .2), t, ech, net)
    def M(x, h, d): k = 1100/(10.3-d); return 540+x*k, PUP+3.937*k-h*k
    s += ME.lit(M, True, .60)+ME.bureau(M, True, -.60)            # la même chambre qu'au 4 et au 7
    if lui_:
        X, Y, k = 540, 1052, .74; o = 58
        s += p(Q((X-o*.62, Y-6), (X+o*.62, Y-6), (X+o*2.3, 2200), (X-o*2.3, 2200)), NO)
        s += g(f'translate({X+2*S(.9*t):.1f} {Y}) scale({k} {k*(1+.004*S(2*t)):.4f})', winston()+lisere(TC, -1)+lisere(TC, 1))
    return s
def cadre3(t):
    """Du 3 au 4 : la caméra avance droit dans la pupille, qui s'ouvre ; la chambre qu'elle voit s'y allume, et finit par emplir l'image."""
    Z1 = 4.75; Z = zoom(1, Z1, trap(6.96, ENTREE, t, .3)); q = (1-1/Z)/(1-1/Z1); e = _f(1.15, 4.0, Z); r = mix(150+pupille(t), 303, e*e*(3-2*e)); v = None; n = _f(1.75, 2.9, Z)
    if n > 0: m = zoom(.52, 1/(K3*Z1), _f(1.75, Z1, Z)); v = fond(NO)+g(f'translate(540 640) scale({m:.5f}) translate(-540 -680)', clip(cadre(-10, -10, 1100, 1380), vue4(t)))+(fond(NO, op=round(1-n, 3)) if n < 1 else '')
    s = g(f'translate(540 680) scale({Z:.4f}) translate(-540 {-mix(680, PUP, q):.3f})', piece3(t, Z, oeil3(t, r, v, 1-rampe(2.0, 3.9, Z)), 1-_f(2.2, 3.6, Z)))
    k = 1+.03*_f(8.0, 11.55, t); return g(f'translate(540 680) scale({k:.4f}) translate(-540 -680)', s) if k > 1 else s


# ------------------------------------------------------------ 7 et 8, dans le repère du cahier
MUR, TX0, TX1, TY0, TY1 = -1330, -1150, 560, -560, 545          # le pied du mur ; la table
Z8, V8 = 1.42, (610, 450)                                       # la caméra du plan 8 : échelle, place de la page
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
def regard7(t):
    """L'écran entre dans l'image : l'œil suit la caméra qui descend, puis sa lumière qui balaie, par petits sauts ; il frôle la table et repart à droite. Il ne l'a pas vu."""
    return suit(t, [(0, -30, -62), (17.15, 78, 26, .85), (18.30, 40, 34), (18.72, -6, 38), (19.12, -52, 42), (19.62, 84, 20, .17), (20.0, 60, -30, .7)])
def balayage(t): return rampe(18.0, 19.45, t)-.22*rampe(19.60, 21.2, t)
def piece7(b=.5, t=18.2, px=S7):
    s = p(cadre(-4000, -5200, 9500, 9500), '#0b0d12')+plancher(('#10151d', '#121923', '#0e131a'), '#080a0e', 3)
    P = faisceau(b); s += clip(poly(P), plancher((TU, '#4abfc0', '#68cbc9', '#2b9da0', '#8ad4d2'), TN, 5)
        +''.join(p(Q((EX7+500+q*420, MUR), (EX7+640+q*420, MUR), (900+q*1300+900*(1-b), 3600), (420+q*1300+900*(1-b), 3600)), PA, op=.13) for q in range(4))
        +p(Q((1330, 460), (1330, 1200), (1500, 2400), (2500, 2400), (2130, 1200)), TN, op=.85)+lit7(1770, 360, 0))
    # le mur, l'écran
    s += p(cadre(-4000, -5200, 9500, 5200+MUR), '#0f2226'); cx, cy = EX7+540*KE7, MUR-OH*KE7/2-190
    s += clip(cadre(-4000, -5200, 9500, 5200+MUR), ''.join(el(cx, cy, 1080*q, 860*q, c) for q, c in ((1.55, '#0d2b30'), (1.28, '#0e383d'), (1.04, TN))))
    s += p(cadre(-4000, MUR-46, 9500, 46), '#0a1418')+tr(f'M-4000 {MUR-46}H5500', TF, 8)
    x, y = regard7(t); cl = max(0, S(math.pi*_f(19.50, 19.74, t))); s += poste(EX7, MUR-OH*KE7-215, KE7, oeil(.90-.0011*y-.78*cl, 150+pupille(t), fond(NO), t, 1, x, y), t, px)
    # la table et sa chaise, dans l'angle mort
    s += p(cadre(TX0+60, TY0+70, TX1-TX0+10, TY1-TY0+60), '#05070a', op=.85)
    s += p(cadre(TX0, TY0, TX1-TX0, TY1-TY0), '#0b0d12'); bois = ''
    for i in range(-7, 7): bois += tr(f'M-1500 {i*92}C-900 {i*92+14*S(i*2.1):.0f} -300 {i*92-12*S(i):.0f} 300 {i*92+9*C(i*1.7):.0f}S1200 {i*92+8} 1600 {i*92}', '#1b212c', 4)+tr(f'M{(i*337)%900-700} {i*92+38}q90 -13 190 4', '#161b25', 4)
    return s+clip(cadre(TX0, TY0, TX1-TX0, TY1-TY0), bois)+tr(f'M{TX0} {TY0}H{TX1}V{TY1}', TF, 8)+tr(f'M{TX1} {TY1}H{TX0}', '#2a3140', 7)
XR, YR, KR = 940, -5330, 1.26/S7                                # la rue du plan 6, posée au-dessus du mur : même taille, même endroit au départ
def rue7(t):
    """La rue, puis l'ombre de l'absent : elle couvre le pavé, passe le bord du trottoir et descend sur le mur."""
    o = rampe(16.95, 17.75, t); s = clip(cadre(-1200, -700, 3500, 1800), rue(1, 1, .55*o, t))
    if o > 0: s += clip(cadre(-1200, -700, 3500, 1801), p(poly(lissage([(mix(330, 210, o), mix(800, 640, o)), (mix(430, 640, o), mix(790, 650, o)), (mix(400, 1500, o), mix(860, 900, o)), (mix(380, 2500, o), mix(900, 1500, o)), (mix(300, 400, o), mix(910, 1700, o)), (mix(230, -1500, o), mix(890, 1500, o)), (mix(270, -500, o), mix(850, 890, o))], 12)), NO))
    return g(f'translate({XR} {YR}) scale({KR:.5f}) translate(-540 -500)', s)
def passage(t):
    """Du 6 au 9, une seule caméra : elle descend de la rue à la chambre en se penchant, attend que la lumière balaie, puis descend jusqu'à la page."""
    a = trap(16.95, 18.45, t, .34); e = _f(19.25, 21.20, t); e = e*e*e*(e*(6*e-15)+10); f = _f(21.98, 23.60, t); f = f*f*f*(f*(6*f-15)+10); o = CA.ouverture(t); W_, H_ = CA.W, CA.H
    Z0 = S7*(1+.035*_f(18.2, 19.6, t)); Z = zoom(zoom(Z0, Z8, e), CA.ZF/CA.KB, f); u = _f(Z0, Z8, Z); q = 1-(1-u)*Z0/Z; R = mix(mix(R7, -5, q), 0, f)
    ici = lambda R, Z: (Z*(CA.POSE[0]*C(math.radians(R))-CA.POSE[1]*S(math.radians(R))), Z*(CA.POSE[0]*S(math.radians(R))+CA.POSE[1]*C(math.radians(R))))      # la page, vue depuis le repère
    b = ici(R7, Z0); d = ici(R, Z); X, Y = mix(mix(C7[0]+b[0], V8[0], q), 540, f)-d[0], mix(mix(C7[1]+b[1], V8[1], q), 680, f)-d[1]
    if a < 1:                                                   # le point visé glisse de la rue au plan 7, à vitesse égale
        w = math.radians(R7); dx, dy = (540-C7[0])/S7, (680-C7[1])/S7; F = (dx*C(w)+dy*S(w), -dx*S(w)+dy*C(w)); P = (mix(XR, F[0], a), mix(YR+(0)*KR, F[1], a)); R = R7*rampe(.15, 1, a); w = math.radians(R); Z = S7
        P = (P[0], P[1]); X, Y = 540-Z*(P[0]*C(w)-P[1]*S(w)), mix(640, 680, a)-Z*(P[0]*S(w)+P[1]*C(w))
    v = rampe(.35, .9, o); s = piece7(balayage(t), t, Z) if f < .97 else ''; s += rue7(t) if a < .8 else ''
    c = p(CA.main(CA.rect(-W_*1.5-60, -H_/2-60, W_/2+76, H_/2+82), 10, 61, 5), '#1d2430', op=v) if v > 0 else ''
    c += CA.livre(o, g(f'translate({-W_/2} {-H_/2}) scale({W_/1080:.6f})', page9(t)), 1-rampe(.55, 1, f))
    s += CA.encrier()+g(f'translate({CA.POSE[0]} {CA.POSE[1]}) scale({CA.KB})', c)+CA.stylo(t)+CA.lui(t)
    return g(f'translate({X:.2f} {Y:.2f}) rotate({R:.3f}) scale({Z:.5f})', fin(s, Z, .12))
