"""Livre 7 · lot 4, plans 28 à 33 (65 à 79,6 s).
27 → 28 le noir de la cage s'éclaire, ses barreaux sont une grille qui s'ouvre · 28 → 29 la lumière glisse jusqu'au café, on y entre · 29 → 31 une seule caméra : la table, puis l'écran
32 → 33 on recule, c'était la cinquième fenêtre ; la même façade est dans l'œil du plan 1"""
import sys
from lot3 import *
from lot3 import _f, _pts
import lot3 as L3
from facade import facade, KE, _c, helico
MOT = L3.MOT+'<defs><linearGradient id="nuit" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0a2b30"/><stop offset=".04" stop-color="#0a2b30"/><stop offset="1" stop-color="#0a2b30" stop-opacity="0"/></linearGradient></defs>'
K29 = .66                                                       # l'écran du café : échelle de l'œil
LIME = str(Path(__file__).with_name('limelight.woff'))           # Limelight, l'enseigne des années 30 (licence libre, à côté)
def enseigne():
    """L'enseigne peinte : une planche, un double filet, deux lignes ; les lettres ont une épaisseur."""
    s = p(cadre(362, 456, 356, 112), '#07090d')+p(cadre(362, 456, 356, 5), TC)+p(cadre(366, 463, 348, 98), '#10262b')+tr(cadre(372, 469, 336, 86), '#4fa9a8', 1.6)+tr(cadre(376, 473, 328, 78), '#2a7f82', .8)
    for txt, c, y, esp in (('CAFÉ DU', 17, 494, 5), ('CHÂTAIGNIER', 45, 541, 1.4)):
        L = [lettres(k, c, LIME) for k in txt]; w = sum(q[1]+esp for q in L)-esp; x = 540-w/2; q = ''
        if c < 20: s += ''.join(p(f'M{540+sg*(w/2+12):.1f} 488l{sg*78} -1.6v3.2Z', TC)+p(f'M{540+sg*(w/2+100):.1f} 483l5 5l-5 5l-5 -5Z', TC) for sg in (-1, 1))
        for d, l in L: q += g(f'translate({x:.2f} {y})', p(d, PA) if d else ''); x += l+esp
        s += g(f'translate({c*.045:.2f} {c*.055:.2f})', q.replace(PA, TF))+q
    return s+p(cadre(362, 568, 356, 9), '#05080b')+p(cadre(362, 566, 356, 3), TF)


# ------------------------------------------------------------ 28 : la place, le café au pied d'un immeuble
HOR, HC, FC, ZC, S28 = 520, 3.5, 900, 9.9, .32                  # horizon, hauteur de l'œil (3,5 m), focale, distance du café, échelle de la salle dans la vitrine
W28 = (600, 999, .60)                                           # lui : 1,75 m, tout petit, sous l'écran. À la même échelle, la vitrine fait 2,3 m de haut, la porte 2,6 m
OX, OY = 600, 660                                               # la pupille, dans l'image
def P28(x, h, z): return 540+FC*x/z, HOR-FC*(h-HC)/z
def place(t, salle):
    """Une place, la nuit. L'immeuble du café à droite, le ministère au loin à gauche ; la vitrine éclaire le pavé."""
    q = lambda L_, c, **k: p(poly([P28(*a) for a in L_]), c, **k); r = random.Random(28); s = fond(TN)
    for k, y in enumerate((60, 170, 290, 400)): s += p(f'M-60 {y}C160 {y-60} 420 {y+20} 640 {y-34}C820 {y-70} 960 {y-10} 1160 {y-50}V700H-60Z', f'url(#c{k})')
    for x, y, l in ((20, 96, 190), (150, 250, 210)): s += p(f'M{x} {y}C{x+l*.2:.0f} {y-26} {x+l*.45:.0f} {y-22} {x+l*.55:.0f} {y-9}C{x+l*.75:.0f} {y-20} {x+l} {y-6} {x+l*1.15:.0f} {y+5}C{x+l*.8:.0f} {y+11} {x+l*.3:.0f} {y+9} {x} {y}Z', '#0c363b')
    for k in range(7): w, y = 16+k*15, 268+k*40; s += p(f'M{150-w} {y}H{150+w}L{150+w+7} {y+42}H{150-w-7}Z', '#0a2b30')+p(f'M{150-w} {y}H{150+w}V{y+4}H{150-w}Z', TF)+''.join(p(cadre(150-w+9+n*15, y+16, 5, 10), TU if (n*5+k*3) % 4 == 0 else '#071d21') for n in range(int(w*2/15)-1))      # le ministère
    s += p('M-20 548V500h40v-26h34v26h52v-40h12v40h60v18h44v-34h30v34h70v40Z', '#071d21')
    # le pavé, le trottoir du café
    s += p(cadre(-60, 545, 1200, 900), '#14555b')
    for i in range(-14, 15): s += tr('M%.0f %.0fL%.0f %.0f' % (*P28(i*.9, 0, 40), *P28(i*.9, 0, 3.2)), '#0e4247', 3)
    for z in (26, 19, 15, 12.4, 10.6, 9.2, 8.1, 7.2, 6.4, 5.7, 5.1, 4.6, 4.15, 3.8): y = P28(0, 0, z)[1]; s += tr(f'M-60 {y:.0f}H1140', '#0e4247', 3)
    s += q([(-2.45, 0, 9.9), (9, 0, 9.9), (9, 0, 8.7), (-2.45, 0, 8.7)], '#1f7f84')+q([(-2.45, 0, 8.7), (9, 0, 8.7), (9, -.13, 8.7), (-2.45, -.13, 8.7)], TC)+''.join(tr('M%.0f %.0fL%.0f %.0f' % (*P28(x, 0, 9.9), *P28(x, 0, 8.7)), TF if False else '#17686d', 3) for x in np.arange(-1.6, 8, .85))
    # l'immeuble : deux étages, la corniche, la devanture
    s += p(cadre(318, -40, 830, 880), '#101a21')+p(cadre(318, -40, 12, 880), '#2d3f4a')+''.join(tr(f'M330 {y}H1140', '#16232b', 3) for y in range(-20, 430, 34))
    for y in (8, 226):
        for i, x in enumerate((372, 526, 680, 834, 988)):
            l = (y, i) in ((8, 3), (226, 0)); s += p(cadre(x-9, y-9, 104, 156), '#05080b')+p(cadre(x, y, 86, 138), TU if l else '#0c2a30')+(p(cadre(x, y+80, 86, 58), TC) if l else p(f'M{x} {y+138}L{x+60} {y}H{x+86}L{x+26} {y+138}Z', '#12404a'))+tr(f'M{x+43} {y}V{y+138}M{x} {y+48}H{x+86}', '#05080b', 6)+p(cadre(x-16, y+147, 118, 13), '#3a4d58')
    s += p(cadre(318, 402, 830, 16), '#3a4d58')+p(cadre(318, 418, 830, 7), '#05080b')
    s += p(cadre(352, 425, 612, 413), '#0a1418')+p(cadre(352, 425, 612, 5), TF)
    x0, y0, w, h = 436, 566, 328, 212; s += p(cadre(x0-12, y0-10, w+24, h+22), '#2d3f4a')+p(cadre(x0-4, y0-3, w+8, h+6), '#05080b')+clip(cadre(x0, y0, w, h), g(f'translate({OX} {OY}) scale({S28}) translate(-540 -353.36)', salle))
    s += tr(f'M{x0+4} {y0+h-30}H{x0+w-4}', '#4fa9a8', 3)+''.join(p(f'M{x0+i*41} {y0+h-30}h41v30h-41Z', ('#1f7f84', '#186a70')[i % 2]) for i in range(8))      # le petit rideau de bistrot
    s += ''.join(p(cadre(x, 796, 96, 30), '#13262d')+tr(cadre(x+5, 801, 86, 20), '#2a4a54', 2) for x in (440, 552, 664))
    s += p(cadre(790, 582, 118, 256), '#2d3f4a')+p(cadre(798, 590, 102, 248), '#0e2228')+''.join(p(cadre(x, 602, 40, 150), TU)+p(f'M{x} 752L{x+40} 690V720L{x} 752Z', TC, op=.5)+p(cadre(x, 766, 40, 58), '#163a42') for x in (806, 852))+tr('M849 700V742', PA, 5)+p(cadre(786, 834, 126, 8), TC)      # la porte
    s += p(cadre(374, 590, 34, 200), '#13262d')+tr(cadre(379, 595, 24, 190), '#2a4a54', 2)+p(cadre(926, 590, 26, 200), '#13262d')
    s += g(f'translate({600-540*1.02:.1f} {556-577*1.02:.1f}) scale(1.02)', enseigne())
    # la lumière de la vitrine, couchée sur le pavé
    a, b = (436-540)/FC*9.9, (764-540)/FC*9.9; s += q([(a, 0, 9.8), (b, 0, 9.8), (b+.75, 0, 4.3), (a-.75, 0, 4.3)], TU, op=.62)+q([(a+.45, 0, 9.8), (b-.45, 0, 9.8), (b-.1, 0, 4.7), (a+.1, 0, 4.7)], TC, op=.42)
    for x, z in ((-3.3, 8.2), (4.6, 7.0)):                      # deux réverbères
        (X, Y), k = P28(x, 0, z), FC/z; s += tr(f'M{X:.0f} {Y:.0f}V{Y-3.6*k:.0f}', '#05080b', .09*k)+p(f'M{X-.16*k:.0f} {Y:.0f}h{.32*k:.0f}l{-.06*k:.0f} {-.5*k:.0f}h{-.2*k:.0f}Z', '#05080b')+p(f'M{X-.24*k:.0f} {Y-4.15*k:.0f}h{.48*k:.0f}l{-.1*k:.0f} {.56*k:.0f}h{-.28*k:.0f}Z', PA)+p(f'M{X-.3*k:.0f} {Y-4.13*k:.0f}h{.6*k:.0f}l{-.3*k:.0f} {-.26*k:.0f}Z', '#05080b')
    return s
def disque28(t):
    """Le rond du projecteur : il traverse la place, passe sur lui sans s'arrêter et s'en va."""
    e = _f(65.85, 67.25, t); return mix(-200, 1290, e), mix(960, 1040, e), 150
def lui28(t, op=1.):
    """Lui, de dos, debout, tout petit. Il ne marche pas : il respire."""
    x, y, K = W28; e = math.exp(-((disque28(t)[0]-x)/170)**2) if t > 65.8 else 0
    return g(f'translate({x} {y}) scale({K} {K*(1+.004*S(1.9*t)):.4f}) rotate({.35*S(.9*t):.3f})', winston()+g('', lisere(TC, 1)+lisere(TC), round(.55+.45*e, 3)), op)
def sol28(v, c='#0a2b30'):
    """Son ombre, de la cage (v = 0) à la place (v = 1), où la vitrine la couche vers nous. Dans le repère du corps."""
    A = [(-70, 0), (70, 0), (120, 46), (-120, 46)]; B = [(-36, -3), (36, -3), (84, 330), (-84, 330)]; return p(poly([(mix(a[0], b[0], v), mix(a[1], b[1], v)) for a, b in zip(A, B)]), c, op=round(mix(.6, .9, v), 3))
def plan28(t, lui=True, salle=None):
    s = place(t, salle or fin(cafe(t, lui=0, px=S28), S28)); x, y, K = W28; bx, by, rx = disque28(t); hx, hy = 236+8*S(1.3*t), 120+6*S(1.7*t); feu = 65.85 < t < 67.25
    if lui: s += g(f'translate({x} {y}) scale({K})', sol28(1))
    if feu: s += p(f'M{hx-4:.0f} {hy+12:.0f}L{bx-rx:.1f} {by:.1f}A{rx} {rx*.33:.1f} 0 0 0 {bx+rx:.1f} {by:.1f}L{hx+4:.0f} {hy+12:.0f}Z', PA, op=.17)+el(round(bx, 1), round(by, 1), rx, rx*.33, PA, op=.5)
    return s+helico(hx, hy, -5+2*S(1.4*t), .42, t)+(lui28(t) if lui else '')
T0, T1, Z28 = 66.60, 69.05, 3.04/(K29*S28)                      # on avance droit dans la pupille ; à la fin, ce qu'elle voit emplit l'image
def vers_oeil(t):
    """28 → 29 : comme du 3 au 4. On passe au-dessus de lui, la vitrine, l'écran, la pupille : elle le regarde encore, assis au café."""
    Z = zoom(1, Z28, trap(T0, T1, t, .3)); q = (1-1/Z)/(1-1/Z28); u = _f(math.log(Z28)-1.75, math.log(Z28)-.2, math.log(Z)); r_ = mix(150+RG.pupille(t), 303, u*u*(3-2*u)); n = _f(math.log(Z28)-1.35, math.log(Z28)-.65, math.log(Z)); v = fond(NO); x, y = RG.suit(t, [(65, 0, 40), (66.4, 0, 0, .5)]); c = 1-rampe(66.9, 67.3, t)
    if n > 0: m = zoom(.52, 1/3.04, _f(math.log(Z28)-1.35, math.log(Z28), math.log(Z))); v += g(f'translate(540 640) scale({m:.5f}) translate(-540 -680)', clip(cadre(-10, -10, 1100, 1380), cafe_face(t)))+(fond(NO, op=round(1-n, 3)) if n < 1 else '')
    o = oeil(.93, r_, v, t, 1, x*c, y*c, 1-_f(1.2, 2.2, math.log(Z))); salle = fin(cafe(t, lui=0, px=S28*Z, oeil_=o, net=1-_f(math.log(Z28)-1.3, math.log(Z28)-.5, math.log(Z))), S28*Z, .2)
    return g(f'translate({mix(OX, 540, q):.2f} {mix(OY, 680, q):.2f}) scale({Z:.4f}) translate({-OX} {-OY})', plan28(t, salle=salle))


def cafe_face(t, table_=True, leve=0.):
    """Le café vu par l'écran : Winston à sa table, de face, sans visage ; derrière lui la vitrine, la nuit, l'enseigne à l'envers."""
    s = fond(TN); q = lambda P, c, **k: p(poly([V4(*a) for a in P]), c, **k); L, H, Z = 3.0, 3.1, 6.2
    s += q([(-L, 0, Z), (L, 0, Z), (L, H, Z), (-L, H, Z)], TU)+''.join(q([(-L+i*.4, 0, Z), (-L+i*.4+.2, 0, Z), (-L+i*.4+.2, H, Z), (-L+i*.4, H, Z)], '#3fbdbd') for i in range(15))
    s += q([(-L, H, Z), (L, H, Z), (L, H, .8), (-L, H, .8)], '#12454a')+q([(-L, 0, Z), (L, 0, Z), (L, 0, .8), (-L, 0, .8)], '#1a6c71')+q([(-L, 0, Z), (-L, H, Z), (-L, H, .8), (-L, 0, .8)], TF)+q([(L, 0, Z), (L, H, Z), (L, H, .8), (L, 0, .8)], '#17656a')
    for i in range(12):
        for j in range(9):
            if (i+j) % 2: x, z = -L+i*.5, 6.2-(j+1)*.6; s += q([(x, 0, z), (x+.5, 0, z), (x+.5, 0, z+.6), (x, 0, z+.6)], '#145a60')
    s += q([(-1.9, .75, Z), (1.9, .75, Z), (1.9, 2.75, Z), (-1.9, 2.75, Z)], NO)+q([(-1.8, .85, Z), (1.8, .85, Z), (1.8, 2.65, Z), (-1.8, 2.65, Z)], '#0c363b')
    (x0, y1), (x1, y0) = V4(-1.8, .85, Z), V4(1.8, 2.65, Z); s += clip(cadre(x0, y0, x1-x0, y1-y0), p(f'M{x0} {y1}V{y0+70}h70v-30h60v90h50v-60h80v60h40v-110h70v70h60v-40h90v120h60V{y1}Z', NO)+el(x1-90, y0+60, 30, 30, PA))
    d, w = lettres('CHÂTAIGNIER', 70, LIME); s += g(f'translate({540+w/2:.0f} {y0+105:.0f}) scale(-1 1)', p(d, PA, op=.85))+tr(f'M540 {y0}V{y1}', NO, 9)
    s += q([(-.95, 0, 1.2), (.95, 0, 1.2), (.9, 0, 5.6), (-.9, 0, 5.6)], TU, op=.8)
    for sg in (-1, 1):
        for z in (4.9, 3.2): X, Y = V4(sg*1.75, .75, z); s += tablevide(X, Y, 1.9/z*1.7)
    X, Y = V4(0, 0, 3.4); k = F4/3.4*1.74/400; s += el(540, round(Y+2, 1), 96, 17, '#0a2b30', op=.6)
    s += ''.join(tr(f'M{x} 0V{y}', '#071518', 6)+p(f'M{x-54} {y+42}Q{x} {y-34} {x+54} {y+42}Z', '#071518')+el(x, y+42, 48, 8, PA) for x, y in ((250, 170), (830, 170)))+''.join(tr(f'M{X+x} 860L{X+x*1.12:.0f} {Y+4}', '#071518', 11) for x in (-52, 52))+clip(cadre(0, -400, 1080, 1268), g(f'translate({X} {Y+62-leve:.1f}) scale({k:.3f})', p(cadre(-73, -230, 146, 900), NO)+face(.7)+(p(cadre(-73, -190, 146, 860), NO) if leve > 0 else '')))
    s += table_face(t) if table_ else ''
    y_ = (t*420) % 1700-170; s += fond('url(#ba)', op=.16)+p(cadre(-10, y_, 1110, 90), TC, op=.16)
    return s+trou('M-10 -10H1100V1400H-10Z', 'M70 34H1010Q1050 34 1052 80L1062 680L1052 1280Q1050 1326 1010 1326H70Q30 1326 28 1280L18 680L28 80Q30 34 70 34Z')
def table_face(t): return g(f'translate(540 868) scale({ZT}) translate({-TX} {-TY})', table(t, 0))
ZT, T2, T3 = 1.09, 69.25, 71.0
def descente(t):
    """29 → 30 : on descend sur sa table ; c'est déjà celle du plan 30, son plateau s'ouvre pendant qu'on se penche."""
    k = trap(T2, T3, t, .35); z = zoom(ZT, 4.5, k); q = (z-ZT)/(4.5-ZT); X, Y = 540, mix(868, 680-4.5*8, q); tl = rampe(69.75, T3, t); f = rampe(70.42, 70.85, t)
    s = g(f'translate({X} {Y:.2f}) scale({z/ZT:.4f}) translate(-540 -868)', cafe_face(t, False, 300*rampe(69.95, 70.75, t)))
    if f > 0: s += g('', cam(TX, TY+8, 4.5, cafe(t, 1, px=4.5, lui=0, tables=False)), round(f, 3))
    return s+g(f'translate({X} {Y:.2f}) scale({z:.4f}) translate({-TX} {-TY})', table(t, tl))


def profil(svg):
    """Une silhouette, ligne par ligne : bord gauche, bord droit, et l'écart entre les jambes. Deux profils se mélangent sans jamais se croiser."""
    import io, resvg_py; from PIL import Image
    a = np.asarray(Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-200 -460 400 480">{svg}</svg>', width=1600, height=1920))))[..., 3] > 128
    L = np.where(a.any(1))[0]; h, b = L[0], L[-1]; R = []
    for u in np.linspace(0, 1, 220):
        n = int(round(mix(h, b, u))); x = np.where(a[n])[0]; g0, d0 = x[0], x[-1]; c = int(round((800))); e0 = e1 = 0.
        if u > .5 and not a[n, c]: i = c; j = c; i -= int(np.argmax(a[n, c::-1])); j += int(np.argmax(a[n, c:])); e0, e1 = (i-800)/4, (j-800)/4
        R.append((n/4-460, g0/4-200, d0/4-200, e0, e1))
    return np.array(R)
PJ, PW = profil(julia(ceinture=False, t=0)), profil(winston())
def fondu_profil(k):
    P = PJ*(1-k)+PW*k; H_ = [(a[1], a[0]) for a in P]; D = [(a[2], a[0]) for a in P[::-1]]; J = [(a[3], a[4], a[0]) for a in P if a[4]-a[3] > .6]
    if not J: return H_+D
    return H_+[(x, y) for x, _, y in J[::-1]]+[(x, y) for _, x, y in J]+D
W27 = (540, 1012.2, 1.572)                                      # la silhouette dans la cage
def releve(t):
    """27 → 28 : la cage se soulève. La silhouette reste debout : c'était Julia, c'est lui. La caméra recule, la place sort de la brume autour de lui : il est tout petit."""
    m = _f(64.50, 65.30, t); m = m*m*(3-2*m)*.6+m*m*.4; e = _f(64.70, 66.20, t); e = e*e*e*(e*(6*e-15)+10); a, b_ = W27, W28; K = zoom(a[2], b_[2], e); v = (K-a[2])/(b_[2]-a[2]); x, y = mix(a[0], b_[0], v), mix(a[1], b_[1], v)
    o = rampe(64.95, 65.75, t); k = rampe(64.70, 65.35, t); c = 1-rampe(64.52, 64.80, t); h = rampe(65.35, 65.70, t); pose = lambda q_, op=1.: g(f'translate({x:.2f} {y:.2f}) scale({K:.4f}) rotate({.35*S(.9*t)*k:.3f})', q_, op); monde = lambda q_, op=1.: g(f'translate({x:.2f} {y:.2f}) scale({K/b_[2]:.4f}) translate({-b_[0]} {-b_[1]})', q_, op)
    q = g(f'translate({x:.2f} {y:.2f}) scale({K:.4f})', sol28(rampe(64.6, 65.4, t), c=teinte('#05080b', '#0a2b30', o)))+(pose(p(poly(fondu_profil(k)), NO)) if h < 1 else '')
    if c > 0: b = 5*S(2.2*t); q += pose(CEINT+tr('M-14 -374C-22 -356 -18 -336 -22 -316M10 -374C18 -356 16 -336 20 -314', '#2a3140', 4), round(c, 3))
    if h > 0: q += monde(lui28(t, round(h, 3)))
    s = g(f'translate({x:.2f} {y:.2f}) scale({K/a[2]:.4f}) translate({-a[0]} {-a[1]})', L3.scene25(t, False, 1500*m, 760*m, False, '')) if o < 1 and o > 0 else L3.scene25(t, False, 1500*m, 760*m, False, q) if o <= 0 else ''
    if o > 0: r = monde(plan28(t, False)); s = (s+g('', r, round(o, 3)) if o < 1 else r)+q
    return s
# ------------------------------------------------------------ 29 à 32 : le café
TX, TY, TR = 660, 985, 196
def _courbe(P, n=9):
    """Courbe ouverte par tous les points ; un point marqué 1 garde son angle."""
    R = [P[0][:2]]; m = [np.array(a[:2], float) for a in P]
    for i in range(len(m)-1):
        a, b = m[i], m[i+1]; ta = (b-a) if i == 0 or len(P[i]) > 2 else (b-m[i-1])/2; tb = (b-a) if i == len(m)-2 or len(P[i+1]) > 2 else (m[i+2]-a)/2
        for k in range(1, n+1): u = k/n; R.append(tuple((2*u**3-3*u*u+1)*a+(u**3-2*u*u+u)*ta+(3*u*u-2*u**3)*b+(u**3-u*u)*tb))
    return R
def _geste():
    """2 + 2 = 5, du doigt : chaque trait est une suite de points de la table (de -1 à 1), avec son début et sa fin."""
    N = {'2': [[(.02, .27), (.10, .07), (.30, 0), (.47, .12), (.45, .33), (.24, .62), (0, .97, 1), (.26, .92), (.55, .95)]], '+': [[(0, .55), (.44, .52)], [(.23, .28), (.21, .80)]], '=': [[(0, .43), (.44, .40)], [(.01, .68), (.46, .65)]],
         '5': [[(.50, .02), (.30, .03), (.10, .04, 1), (.05, .42, 1), (.27, .35), (.48, .50), (.47, .80), (.24, 1.0), (0, .90)]]}
    R = []; h = .46
    for c, x, T in (('2', -.52, (71.22, 71.50)), ('+', -.285, (71.55, 71.66, 71.72, 71.82)), ('2', -.085, (71.90, 72.16)), ('=', .15, (72.24, 72.33, 72.39, 72.48)), ('5', .37, (72.58, 72.96))):
        for i, tr_ in enumerate(N[c]): R.append(([(x+q[0]*h*.62, -.20+q[1]*h) for q in (_courbe(tr_) if len(tr_) > 2 else [tuple(np.array(tr_[0])+(np.array(tr_[1])-np.array(tr_[0]))*u) for u in np.linspace(0, 1, 8)])], T[2*i], T[2*i+1]))
    return R
GESTE = _geste()
def table(t, tl, pied=True):
    """La table ronde ; tl : de 0 (vue de la salle) à 1 (la caméra se penche)."""
    b = TR*mix(.31, .74, tl); P = lambda x, y: (TX+TR*x, TY+b*y)
    s = (p(f'M{TX-16} {TY}V{TY+230}H{TX+16}V{TY}Z', '#05080b')+el(TX, TY+232, 84, 22, '#05080b') if pied else '')+el(TX, TY+12, TR, b, '#05080b')+el(TX, TY, TR, b, TN)+el(TX, TY, TR*.985, b*.985, '#8fb5b3')+el(TX, TY, TR*.94, b*.94, '#a3c4c1')
    r = random.Random(5)
    if tl > .001:
        f0 = len(s)
        for i in range(260):                                    # la poussière
            a, q = r.uniform(0, 6.28), .93*math.sqrt(r.random()); x, y = P(q*C(a), q*S(a)); s += el(round(x, 1), round(y, 1), round(r.uniform(.6, 2.0), 1), round(r.uniform(.5, 1.5)*mix(.5, .9, tl), 1), r.choice(['#7ba19e', '#c4dbd8', '#86aaa7']))
        for a in (.4, 2.2, 4.1): x, y = P(.5*C(a), .6*S(a)); s += tr(f'M{x:.0f} {y:.0f}q30 {-9*tl:.0f} 62 2', '#8fb5b3', 5)
        s = s[:f0]+g('', s[f0:], round(rampe(0, .5, tl), 3)) if tl < .5 else s
    for L_, a, z in GESTE:                                      # le doigt creuse la poussière : le marbre sombre dessous, un bourrelet clair au bord
        k = _f(a, z, t); k = k*k*(3-2*k)
        if k > 0:
            Q_ = [P(*q[:2]) for q in L_[:max(2, round(k*(len(L_)-1))+1)]]; s += fil([(x+1.6, y+1.8) for x, y in Q_], '#dcebe8', 11.5)+fil([(x-1, y-1.2) for x, y in Q_], '#7ba19e', 10.5)+fil(Q_, '#2b6266', 8.4)+fil([(x-.6, y-.9) for x, y in Q_], '#1b4b50', 4.6)
    # l'ombre de sa manche suit le geste ; pas de main
    T_ = [(70.6, (-.5, .1))]+[(mix(a, z, i/6), L_[round(i/6*(len(L_)-1))][:2]) for L_, a, z in GESTE for i in range(7)]+[(73.5, (.9, 1.6))]
    if 70.5 < t < 73.5:
        T1 = [q[0] for q in T_]; W_ = [t+.09*i/6 for i in range(-6, 7)]; m = [float(np.mean([np.interp(w, T1, [q[1][n] for q in T_]) for w in W_])) for n in (0, 1)]      # le geste est lié, sans à-coups
        o = rampe(70.5, 71.18, t); x, y = P(*m); q = poly(lissage([(x-3, y+2), (x+9, y+3), (x+34, y+30), (x+110, y+150), (x+190, y+260), (x+90, y+280), (x+16, y+120)], 8)); s += clip(f'M{TX-TR} {TY}a{TR} {b:.1f} 0 1 0 {2*TR} 0a{TR} {b:.1f} 0 1 0 {-2*TR} 0Z', g(f'translate({160*(1-o):.0f} {200*(1-o):.0f})', p(q, '#1a5358', op=.62)))
    # le verre et son point rouge ; deux pièces d'échecs
    x, y = P(-.62, -.42); h = mix(62, 40, tl); ro = 1-rampe(75.62, 76.15, t); s += p(f'M{x+6:.0f} {y+4:.0f}l44 {9*tl+6:.0f}l-8 11l-44 -7Z', '#6f9794')+p(f'M{x-20:.1f} {y-h:.1f}L{x-16:.1f} {y:.1f}Q{x:.1f} {y+8:.1f} {x+16:.1f} {y:.1f}L{x+20:.1f} {y-h:.1f}Z', '#d8ebe9')+p(f'M{x-18:.1f} {y-h*.55:.1f}L{x-16:.1f} {y:.1f}Q{x:.1f} {y+8:.1f} {x+16:.1f} {y:.1f}L{x+18:.1f} {y-h*.55:.1f}Z', TU)+el(round(x, 1), round(y-h, 1), 20, mix(5, 11, tl), PA)+el(round(x, 1), round(y-h, 1), 17, mix(3.6, 8.5, tl), TC)
    if ro > 0: b_ = 1+.08*S(4*t); s += p(f'M{x-17:.1f} {y-h*.5:.1f}L{x-15.5:.1f} {y-1:.1f}Q{x:.1f} {y+6:.1f} {x+15.5:.1f} {y-1:.1f}L{x+17:.1f} {y-h*.5:.1f}Z', '#f0876c', op=.55*ro)+el(round(x, 1), round(y-h*.30, 1), round(7.5*ro*b_, 1), round(7.5*ro*b_, 1), VE)+el(round(x-3, 1), round(y-h*.30-3, 1), 2.4*ro, 2.4*ro, '#f7c9ba')
    for u, v, c in ((.52, -.52, NO), (.72, -.30, PA)): x, y = P(u, v); s += el(round(x+9, 1), round(y+2, 1), 16, 5, '#6f9794')+p(f'M{x-11:.1f} {y:.1f}Q{x:.1f} {y+5:.1f} {x+11:.1f} {y:.1f}L{x+5:.1f} {y-26:.1f}H{x-5:.1f}Z', c)+el(round(x, 1), round(y-31, 1), 8, 8, c)
    return s
def tablevide(x, y, k):
    s = ''
    for sg in (-1, 1): s += tr(f'M{x+sg*118*k:.0f} {y-20*k:.0f}V{y+128*k:.0f}M{x+sg*70*k:.0f} {y+20*k:.0f}V{y+140*k:.0f}M{x+sg*118*k:.0f} {y-20*k:.0f}L{x+sg*128*k:.0f} {y-120*k:.0f}', '#071518', 9*k)+p(poly([(x+sg*a*k, y+b*k) for a, b in ((60, 14), (122, 0), (126, 26), (62, 40))]), '#071518')
    return s+p(f'M{x-7*k:.0f} {y:.0f}h{14*k:.0f}v{140*k:.0f}h{-14*k:.0f}Z', '#071518')+el(x, y+142*k, 44*k, 11*k, '#071518')+el(x, y+6*k, 84*k, 25*k, '#071518')+el(x, y, 84*k, 25*k, TF)+el(x, y-1, 76*k, 21*k, '#2a9a9c')
def oeil29(t):
    """Il regarde Winston, suit la caméra qui se penche sur la table ; quand elle remonte, il nous fixe, puis revient à lui. Sur « il l'aime », la pupille s'ouvre."""
    x, y = RG.suit(t, [(65, 0, 40), (66.4, 0, 0, .5), (69.5, 20, 84, 1.0), (73.2, 0, 0, .9), (74.5, -40, 70, .6), (75.4, -44, 74), (77.35, 0, 10, .5)]); cl = max(0, S(math.pi*_f(68.95, 69.2, t)))+max(0, S(math.pi*_f(74.95, 75.2, t)))+max(0, S(math.pi*_f(78.0, 78.25, t)))
    return oeil(.93-.0011*max(0, y)-.8*cl, 150+RG.pupille(t)+34*rampe(75.9, 76.9, t), fond(NO), t, 1, x, y)
def jambes_assis(c=NO):
    """Assis, de dos : le bassin s'élargit sur le siège ; dessous, les deux jambes descendent jusqu'au sol, talons vers nous."""
    c = '#0b0d13' if c == NO else c; s = p(poly(lissage([(-52, -178, 1), (-60, -150), (-68, -112), (-64, -80, 1), (64, -80, 1), (68, -112), (60, -150), (52, -178, 1)], 6)), c)
    for q in (-1, 1): s += p(poly(lissage([(q*12, -90, 1), (q*54, -90, 1), (q*50, -20), (q*46, 52), (q*53, 70), (q*52, 80, 1), (q*17, 80, 1), (q*16, 68), (q*20, 50), (q*16, -20)], 6)), c)
    return s
def cafe(t, tl=0., conv=0., lui=1., px=1., ty=None, chaise=True, tables=True, oeil_=None, net=1.):
    """La salle vide, l'écran immense, lui tout petit. conv : la lumière le gagne."""
    s = p(cadre(-1300, -1300, 3700, 2300), TN)
    for i in range(-13, 25): s += p(cadre(i*96, -1300, 48, 2100), '#12525a')
    s += lueur(150, 90, 780, 560, 420, 'gT')
    tv = t if ty is None else ty; s += tr('M540 60V-1300', '#071518', 12)+RG.poste(540-540*K29, 86, K29, fin(oeil_ or oeil29(tv), K29*px, .2), tv, px, net)      # le même poste que chez lui
    s += p(cadre(-1300, 800, 3700, 1500), '#0c363b')+p(cadre(-1300, 790, 3700, 16), '#071518')
    for a in range(-12, 13):
        for b in range(7):
            if (a+b) % 2: y0, y1 = 806+b*b*13+b*30, 806+(b+1)**2*13+(b+1)*30; k0, k1 = (y0-560)/246, (y1-560)/246; s += p(poly([(540+a*92*k0, y0), (540+(a+1)*92*k0, y0), (540+(a+1)*92*k1, y1), (540+a*92*k1, y1)]), '#164a50')
    s += p('M300 806H780L1000 1400H80Z', TF, op=.55)
    s += p(cadre(-1300, 640, 1230, 170), '#071518')+p(cadre(-1300, 632, 1236, 14), TF)+p(cadre(1150, 640, 1200, 170), '#071518')+p(cadre(1144, 632, 1200, 14), TF)
    for x in (-90, 1170): s += tr(f'M{x} -1300V300', '#071518', 7)+p(f'M{x-60} 340Q{x} 270 {x+60} 340Z', '#071518')+el(x, 342, 54, 9, PA)
    for x, y, k in ((150, 850, .8), (930, 850, .8), (-90, 960, 1.1), (1090, 1010, 1.15), (-420, 880, .9), (1450, 900, .9)): s += tablevide(x, y, k)
    s += table(t, tl) if tables else ''
    # lui, de dos, assis : le dossier de la chaise cache le bas du corps
    b = 1+.005*S(1.9*t); X, Y, K = 420, 1246, 1.12; s += '' if not chaise else p(f'M{X-60} 1330L{X-150} 1500H{X+150}L{X+70} 1330Z', '#071518')
    fig = lambda c, h: jambes_assis(c)+clip('M-200 -460H200V-150H-200Z', winston(c=c, cheveux=h)); s += '' if lui <= 0 else g(f'translate({X} {Y}) scale({K} {K*b:.4f})', fig(NO, PA)+clip('M-200 -460H200V-215H-200Z', lisere(TC, 1)+lisere(TC)), lui)
    ch = '' if not chaise else tr(f'M{X-82} 1040V1370M{X+82} 1040V1370', '#071518', 15)+p(f'M{X-90} 1036H{X+90}V1060H{X-90}ZM{X-82} 1092H{X+82}V1112H{X-82}Z', '#071518')+p(f'M{X-98} 1150H{X+98}L{X+106} 1180H{X-106}Z', '#071518')
    if conv > 0: s += g(f'translate({X} {Y}) scale({K} {K*b:.4f})', clip(f'M-200 -460H200V{mix(-420, -100, conv):.1f}H-200Z', fig(TU, PA)+p('M-30 -300C-10 -290 10 -290 30 -300L20 -150H-20Z', TC, op=.5)))
    return s+ch


# ------------------------------------------------------------ le montage
def cam(cx, cy, z, s, sy=680): return g(f'translate(540 {sy:.1f}) scale({z:.4f}) translate({-cx:.2f} {-cy:.2f})', s)
def dessin(t):
    if t < 64.50: return L3.dessin(t)
    if t < 66.20: return releve(t)
    if t < T0: return plan28(t)
    if t < T1: return vers_oeil(t)
    if t < T2: return cafe_face(t)
    if t < T3: return descente(t)
    if t < 77.02:
        u1, u2 = douce(73.15, 74.15, t), douce(74.05, 75.15, t); tl = 1-u1; z, cx, cy = 4.5*(1+.04*_f(70.95, 73.2, t)), TX, TY+8      # sur la table ; puis on remonte vers l'écran, et on le découvre assis
        if u1 > 0: z = zoom(zoom(4.5*(1+.04*_f(70.95, 73.2, 73.15)), 2.0, u1), 1.0, u2)*(1+.05*_f(75.2, 77, t)); cx = mix(mix(TX, 540, u1), 540, u2); cy = mix(mix(TY+8, 353, u1), 680, u2)
        return cam(cx, cy, z, cafe(t, tl, rampe(76.0, 76.9, t), px=z))
    k = trap(77.02, 79.45, t, .2); Z = zoom(1.05/KE, 1.32, k); e = (Z-1.32)/(1.05/KE-1.32); q = 1-(1-e)*1.32/Z      # 33 : un seul recul, c'était la cinquième fenêtre
    return cam(mix(590, _c[0], q), mix(690, _c[1], q), Z, virer(facade(TU, 1+.5*(1-rampe(77.3, 78.4, t)), .34+.05*_f(77, 79.6, t), t, fin(cafe(77.02, 0, 1, px=Z*KE, ty=t), Z*KE)), 1))


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(dessin, OUT, 65.05, 79.6, motifs=MOT, instants=A or None)
