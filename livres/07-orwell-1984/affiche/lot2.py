"""Livre 7 · lot 2, plans 7 à 15 (17,8 à 38,4 s).
6 → 7 l'ombre emplit l'image, la lumière de l'écran rouvre la chambre · 7 → 8 on s'approche du coin noir · 8 → 9 la page vient à nous · 9 → 10 on suit les oiseaux, le mur du fond est un ministère
10 → 11 la foule passe devant nous · 11 → 12 on suit le papier · 12 → 13 le vent emporte la page · 13 → 14 la ceinture devient l'auvent · 14 → 15 on monte et on entre par la fenêtre"""
import sys
from lot1 import *
from lot1 import _f, _pts
import lot1 as L1
import pilotes as PI
from pilotes import cahier, sous_pente, porte_plume, oiseau_vol, ENCRE, corail
MOT = L1.MOT+'<defs>'+''.join(_pts(f'g{k}', '#8a9a98', 11, r) for k, r in enumerate((1.7, 2.8, 4.0)))+_pts('p0', VF, 12, 2.6)+_pts('p1', VF, 12, 4.0)+_pts('q0', VN, 12, 3.0)+'</defs>'


def marche(t, c=NO, cheveux=PA, ruban=False, v=1.9, extra=''):
    """Winston marche, de dos : les deux jambes se lèvent tour à tour, le corps suit. Pieds en (0, 0)."""
    a = v*math.pi*t; s = ''
    for sg in (-1, 1):
        l = max(0, S(a+(0 if sg > 0 else math.pi))); y = -26*l; s += p(poly(lissage([(sg*6, -170, 1), (sg*60, -170, 1), (sg*60, -80), (sg*55, -12+y, 1), (sg*60, y, 1), (sg*10, y, 1), (sg*8, -70)], 6)), c)
    b = 5*abs(S(a)); w = 2.2*S(a)
    corps_ = p(poly(lissage(sym([(16, -330), (50, -318), (74, -286), (82, -215), (80, -158), (68, -146), (60, -152, 1), (0, -146, 1)]), 8)), c)
    corps_ += p('M-13 -336H13V-312H-13Z', c)+el(-29, -350, 6, 10, c)+el(27, -350, 6, 10, c)+p('M-28 -352C-34 -386 -16 -400 2 -398L12 -404L14 -395C28 -390 31 -372 26 -350C24 -338 20 -330 14 -326Q0 -318 -15 -326C-22 -330 -26 -338 -28 -352Z', cheveux)+tr('M-54 -196Q0 -188 54 -196', TF, 4)
    if ruban is not False: corps_ += noeud(t)
    return g('scale(.9 1)', s+g(f'translate({w:.1f} {-b:.1f}) rotate({w*.5:.2f} 0 -160)', corps_+extra))
def julia(ceinture=True, t=0, bras=0.):
    """De dos : cheveux noirs épais, taille fine, la ceinture rouge. Pieds en (0, 0), 385 de haut."""
    m = [(14, -314), (44, -304), (64, -274), (66, -214), (62, -160), (50, -150), (46, -168), (42, -196), (58, -150), (58, -70), (48, -10, 1), (54, 0, 1), (8, 0, 1), (6, -70)]
    s = p(poly(lissage(sym(m)[:14]+[(0, -138, 1)]+sym(m)[14:], 8)), NO)
    b = 5*S(2.2*t); s += p(f'M-32 -336C-36 -378 34 -380 32 -336C36 -306 {40+b:.0f} -286 {30+b:.0f} -262C{20+b:.0f} -248 {-16+b:.0f} -246 {-28+b:.0f} -264C-40 -290 -34 -310 -32 -336Z', '#241317')+tr(f'M-14 -362C-20 -330 -14 -300 {-14+b:.0f} -262M8 -364C14 -330 10 -300 {8+b:.0f} -258', '#5a2a26', 4)
    return s+(CEINT if ceinture else '')
CEINT = p('M-45 -206Q0 -194 45 -206L46 -182Q0 -170 -46 -182Z', VE)+p('M20 -190L38 -120L26 -126L16 -114L8 -186Z', '#b52c19')


# ------------------------------------------------------------ 7 : la lumière balaie, un triangle reste noir
def coin(t, entre=0., lum=1.):
    """La chambre de côté : l'écran à droite, l'alcôve à gauche. lum : de 0 à 1, la lumière s'ouvre depuis l'écran."""
    s = p(cadre(-400, -400, 1900, 2200), NO); r = random.Random(4)
    if lum > 0:
        X, Y = 1010, 470; dx = 860*(1-lum); F_ = poly([(200+dx, -420), (1900, -420), (1900, 1800), (386+dx, 1800)])        # la limite de la lumière glisse vers la gauche
        q = p(cadre(-400, -400, 1900, 1500), teinte(TU, TC, .25))
        for i in range(-4, 20): q += p(cadre(i*92, -400, 46, 1500), TU)
        for x, y, w, h in ((600, 120, 90, 120), (860, 760, 110, 150)): q += p(poly(lissage([(x+w*u, y+h*v) for u, v in ((0, 0), (.4, .1), (.9, -.1), (1, .5), (.7, .9), (.2, 1), (-.1, .5))], 5)), TF)+p(poly(lissage([(x+w*u, y+h*v) for u, v in ((0, 0), (.4, .1), (.9, -.1), (1, .5), (.7, .9), (.2, 1), (-.1, .5))], 5)), 'url(#ht)')
        q += p(cadre(-400, 1040, 1900, 900), '#1a6c71')+p(cadre(-400, 1024, 1900, 30), TN)
        for i in range(12): q += tr(f'M{-200+i*150} 1054L{-600+i*230} 1800', TN, 5)
        # une chaise et son ombre
        q += p('M610 1130L520 1150L330 1130L400 1112Z', TN)+tr('M640 830V1130M740 870V1130M640 830L648 700M648 706L742 742V870M640 950H740', NO, 13)+p('M630 936L752 936L760 958H624Z', NO)
        for k in range(3): q += p(poly([(X, Y-150), (X-280-k*210, -420), (X-150-k*210, -420), (X, Y-90)]), PA, op=.10)
        s += clip(F_, q)
        s += p(poly([(200+dx, -420), (386+dx, 1800), (424+dx, 1800), (238+dx, -420)]), 'url(#n1)')+p(poly([(200+dx, -420), (386+dx, 1800), (390+dx, 1800), (204+dx, -420)]), TC)
    # l'écran, vu de biais sur le mur de droite, et son pied de lumière
    s += p('M1004 270L1110 230V760L1004 690Z', NO)+p('M1012 296L1110 264V728L1012 664Z', teinte(NO, PA, min(1, lum*1.3)))+tr('M1012 296V664', teinte(NO, TC, min(1, lum*1.3)), 6)
    # lui : il quitte la lumière pour le coin
    k = rampe(0, 1, entre); x = mix(560, 194, k); c = teinte(NO, '#0a0c11', k); s += p(f'M{x-20:.0f} 1150L{x-250:.0f} 1172L{x-250:.0f} 1186L{x+30:.0f} 1160Z', TN, op=(1-k)*lum)
    return s+g(f'translate({x:.0f} {mix(1160, 1140, k):.0f}) scale({mix(1.32, 1.2, k):.3f})', marche(t if 0 < entre < 1 else .5, cheveux=teinte(teinte(PA, '#8a938f', k), NO, (1-lum)**1.5)))


# ------------------------------------------------------------ 8 et 9 : le cahier
def tableau8(t):
    """On regarde par-dessus son épaule, puis la caméra passe et la page emplit l'image."""
    k = douce(20.7, 23.5, t); o = rampe(21.75, 22.75, t); m = mix(.50, 1, k); s = sous_pente()
    b = 1+.004*S(2*t); s = g(f'translate(540 {mix(760, 1180, k):.1f}) scale({mix(.62, 1, k):.4f}) translate(-540 -1180)', s+g(f'translate(0 {980*(1-sort(20.42, 21.3, t)):.0f}) rotate({mix(-7, 0, o):.2f} 540 1290)', cahier(o, _f(22.75, 23.9, t)))+porte_plume())
    u = rampe(20.4, 21.5, t)
    if k < .97: z = mix(3.6, 3.1, u) if k <= 0 else zoom(mix(3.6, 3.1, u), 9.0, k); s += g(f'translate({mix(mix(500, 300, u), -260, k):.0f} {mix(mix(2001, 2140, u), 5400, k):.0f}) scale({z*b:.3f})', winston(cheveux=teinte('#8a938f', '#c9cec3', u))+tr('M-34 -322Q0 -306 34 -322M0 -309V-200', '#2a3140', 3)+p('M49 -318C66 -306 76 -288 79 -250L82 -214L77 -214C74 -262 66 -294 46 -312Z', TF))
    return s
_E = lissage([(30, 880, 1)]+ENCRE[1:-1]+[(398, 590, 1)], 10)[:-9]
OIS = ((26.02, (262, 236), 1.06, -10, 0), (26.22, (424, 540), .70, -16, .35), (26.50, (690, 290), 1.24, -12, .6), (26.72, (716, 520), .80, -4, .2))
def vol(t, i):
    """Naissance au bout du trait, trajet courbe, battement continu ; puis ils montent."""
    t0, (x1, y1), k1, a1, ph = OIS[i]; u = t-t0
    if u <= 0: return None
    e = sort(0, .95, u); x0, y0 = 398, 590; cx, cy = mix(x0, x1, .3), min(y0, y1)-60-40*i; x = (1-e)**2*x0+2*e*(1-e)*cx+e*e*x1; y = (1-e)**2*y0+2*e*(1-e)*cy+e*e*y1
    h = .5-.5*C(2*math.pi*(2.5*u+ph)); return x+10*S(2*u+i), y+16*S(2.6*u+2*i), mix(.10, k1, e), mix(-62, a1, e)+4*S(2*u+i), h
def oiseaux4(t, k=1., dec=(0, 0)):
    s = ''
    for i in (1, 3, 0, 2):
        v = vol(t, i)
        if v: s += g(f'translate({v[0]+dec[0]:.1f} {v[1]+dec[1]:.1f}) rotate({v[3]:.1f}) scale({v[2]:.3f})', oiseau_vol(v[4]))
    return s
def tableau9(t, fond_=True):
    s = (sous_pente() if fond_ else '')+cahier(1, _f(22.75, 23.9, t))+porte_plume()
    k = rampe(23.62, 25.95, t); q = rampe(26.2, 27.0, t); P = _E[int(len(_E)*q*.999):max(1, int(len(_E)*k))]
    if len(P) > 1: s += fil(P, NO, 15)+fil(P, VE, 11)
    for i in (0, 2):                                            # leur ombre sur la page
        v = vol(t, i)
        if v and v[2] > .3: s += clip(PI._bande(0, 262, 1), g(f'translate({v[0]*.36+650:.0f} {770+v[1]*.09:.0f}) scale({v[2]*.62:.2f} {v[2]*.19:.2f}) rotate(-6)', oiseau_vol(v[4], '#a4afa9')))
    return s+oiseaux4(t)


# ------------------------------------------------------------ 10 : le ministère bouche le ciel
def ministere(t, om=0.):
    """Tout est à l'échelle finale ; vu de près, son mur est exactement le fond du plan 9."""
    s = p(cadre(-600, -700, 2300, 2300), TF)
    for k, y in enumerate((120, 330, 520, 700)): s += p(f'M-600 {y}C100 {y-80} 500 {y+30} 900 {y-40}C1200 {y-80} 1400 {y} 1700 {y-50}V1200H-600Z', f'url(#c{k+1})')
    for x, y, l in ((40, 190, 260), (770, 110, 260), (820, 420, 240)): x += 14*(t-28); s += p(f'M{x:.0f} {y}C{x+l*.2:.0f} {y-34} {x+l*.45:.0f} {y-30} {x+l*.55:.0f} {y-12}C{x+l*.75:.0f} {y-26} {x+l:.0f} {y-8} {x+l*1.15:.0f} {y+6}C{x+l*.8:.0f} {y+14} {x+l*.3:.0f} {y+12} {x:.0f} {y}Z', TN)
    # la masse, en gradins, sans une fenêtre
    for k, (w, y0, y1) in enumerate(((150, 96, 250), (245, 250, 440), (350, 440, 1090))):
        s += p(f'M{540-w} {y0}H{540+w}L{540+w+22} {y1}H{540-w-22}Z', '#10131b')+p(f'M{540+w*.62:.0f} {y0}H{540+w}L{540+w+22} {y1}H{540+w*.62+14:.0f}Z', '#07090d')+p(f'M{540-w-14} {y0-14}H{540+w+14}V{y0+8}H{540-w-14}Z', '#232a36')+p(f'M{540-w-14} {y0-14}H{540+w+14}V{y0-8}H{540-w-14}Z', TC)
        s += ''.join(tr(f'M{540+x} {y0+8}L{540+x*1.05:.0f} {y1}', '#1b2029', 4) for x in range(-int(w/38)*38, w, 38))
    s += p('M536 -40H544V96H536Z', NO)+p('M544 -40H640L620 -10L640 20H544Z', TC)
    # la porte, le glacis, les barbelés, les réverbères
    s += p('M470 1090V900H610V1090Z', '#07090d')+p('M484 1090V916H596V1090Z', TU)+p('M484 1090V916H520V1090Z', TC)+p('M540 916V1090', '#07090d')+tr('M540 916V1090', NO, 7)
    s += p(cadre(-600, 1088, 2300, 900), '#1a6c71')+p('M484 1088H596L820 1500H260Z', TU)+p('M484 1088H596L820 1500H260Z', 'url(#l1)')
    for i in range(-8, 9): s += tr(f'M{540+i*70} 1088L{540+i*250} 1500', TN, 4)
    for y in (1112, 1150, 1206, 1290): s += tr(f'M-600 {y}H1700', TN, 4)
    for x in (90, 250, 830, 990): s += p(cadre(x-5, 960, 10, 150), NO)+tr(f'M{x-5} 962q-20 -22 -44 -16', NO, 7)
    for y in (985, 1020, 1055): s += tr(f'M-600 {y}H250M830 {y}H1700', NO, 4)
    s += ''.join(tr(f'M{x} {978+35*(i%3)}l10 14m-10 0l10 -14', NO, 4) for i, x in enumerate([*range(-20, 250, 30), *range(836, 1100, 30)]))
    if om > 0: s += p(f'M190 1088H890L{mix(890, 1200, om):.0f} {mix(1088, 1500, om):.0f}H{mix(190, -120, om):.0f}Z', '#0a1a1d', op=.82)
    y = 1212; s += p(f'M526 {y}L486 {y+120}L560 {y+120}L560 {y}Z', TN)+g(f'translate(540 {y}) scale(.47)', winston()+p('M58 -196H118V-120H58Z', VE)+p('M58 -196H68V-120H58Z', VF)+p('M114 -190H118V-124H114Z', PA))
    return s
RM = 38/140                                                    # une nervure du mur = une latte du plan 9
def passants(t, t0, n=4, v=2300, y=330, k=7.6, graine=1, sens=-1):
    """Une foule de dos et de profil perdu qui passe tout près de nous : elle couvre l'image, puis la libère."""
    r = random.Random(graine); s = ''
    for i in range(n):
        x = (1500 if sens < 0 else -420)+sens*(t-t0)*v*(1+.05*r.random())-sens*i*360; kk = k*r.uniform(.92, 1.08); b = 16*abs(S(6.4*t+i*1.3))
        if -900 < x < 2000: s += g(f'translate({x:.0f} {2560+y+r.uniform(-60, 60)-b:.0f}) scale({kk:.2f})', winston(cheveux=('#241317', NO, '#2a3140')[i % 3])+p('M-49 -318C-66 -306 -76 -288 -79 -250L-82 -214L-77 -214C-74 -262 -66 -294 -46 -312Z', TF)+tr('M-34 -322Q0 -306 34 -322M0 -309V-200', '#2a3140', 3))
    return s


# ------------------------------------------------------------ 11 : le couloir ; 12 : le mot
def couloir(t):
    s = fond(TF); q = lambda P, c, **k: p(poly([(540+900*x/z, 560-900*(y-1.6)/z) for x, y, z in P]), c, **k); L, H, Z = 2.4, 3.3, 14
    s += q([(-L, 0, Z), (L, 0, Z), (L, H, Z), (-L, H, Z)], TC)+q([(-L, H, Z), (L, H, Z), (L, H, .8), (-L, H, .8)], TN)+q([(-L, 0, Z), (L, 0, Z), (L, 0, .8), (-L, 0, .8)], '#1a6c71')
    s += q([(-L, 0, Z), (-L, H, Z), (-L, H, .8), (-L, 0, .8)], TU)+q([(L, 0, Z), (L, H, Z), (L, H, .8), (L, 0, .8)], TF)+q([(L, 0, Z), (L, H, Z), (L, H, .8), (L, 0, .8)], 'url(#ht)')
    for z in (12, 9.6, 7.6, 6, 4.6, 3.5, 2.6, 1.9):
        s += q([(-.7, H, z), (.7, H, z), (.7, H, z-.28), (-.7, H, z-.28)], PA)+q([(-L, 0, z), (-L, 2.2, z), (-L, 2.2, z-.62), (-L, 0, z-.62)], TN)+q([(-L, .08, z-.06), (-L, 2.12, z-.06), (-L, 2.12, z-.56), (-L, .08, z-.56)], '#176167')+q([(L, 0, z), (L, 2.2, z), (L, 2.2, z-.62), (L, 0, z-.62)], TN)
        s += q([(-L, 1.05, z-.10), (-L, 1.13, z-.10), (-L, 1.13, z-.18), (-L, 1.05, z-.18)], PA)+q([(-.8, 0, z), (.8, 0, z), (.95, 0, z-.5), (-.95, 0, z-.5)], TU)
    # un écran au bout, comme partout
    s += q([(-.75, 1.2, Z), (.75, 1.2, Z), (.75, 2.7, Z), (-.75, 2.7, Z)], NO)+q([(-.62, 1.32, Z), (.62, 1.32, Z), (.62, 2.58, Z), (-.62, 2.58, Z)], PA)
    r = random.Random(3); F_ = []
    for i in range(18):                                         # la foule s'éloigne ou s'avance ; chacun garde sa file
        sens = 1 if i % 2 else -1; x = (r.uniform(.5, 1.9) if sens > 0 else -r.uniform(.5, 1.9)); z = 2.4+((i*.77+sens*(t-30)*1.15) % 10.5); F_.append((z, x, i, sens))
    for z, x, i, sens in sorted(F_, reverse=True):
        if z < 2.6: continue
        X, Y = 540+900*x/z, 560+900*1.6/z; k = 900/z*1.72/400; c = teinte(NO, TN, min(.75, z/16)); s += g(f'translate({X:.0f} {Y:.0f}) scale({k:.4f})', marche(t+i*.31, c=c, cheveux=c if i % 3 else teinte(c, '#5a6a6a', .5)))
    return s
PAPIER = (31.12, 31.62)
def scene11(t):
    s = couloir(t); u = t-31.0                                  # lui s'avance vers le fond ; elle vient de droite et le croise
    xw, zw = -.18+.03*S(1.3*t), 3.05+.10*(t-30.2); X, Y = 540+900*xw/zw, 560+900*1.6/zw; kw = 900/zw*1.74/400
    xj = mix(2.3, -1.9, _f(30.25, 32.0, t)); zj = 2.55; XJ, YJ = 540+900*xj/zj, 560+900*1.6/zj; kj = 900/zj*1.68/385
    w = g(f'translate({X:.0f} {Y:.0f}) scale({kw:.4f})', marche(t, v=1.7)); a = 2*math.pi*t; j = g(f'translate({XJ:.0f} {YJ-10*abs(S(a)):.0f}) rotate({2*S(a):.1f}) scale({kj:.4f})', julia(t=t))
    return s+w+j
def ecriture(t):
    """Le mot, écrit à la main : on le voit, on ne l'entend qu'une fois."""
    d, w = lettres('Je t’aime.', 250, '/usr/share/texmf/fonts/opentype/public/tex-gyre/texgyrechorus-mediumitalic.otf'); x = 540-w/2; k = mix(0, 1, _f(32.0, 32.72, t))
    return clip(cadre(x-20, 380, (w+50)*k, 420), g(f'translate({x:.0f} 690) rotate(-4 {w/2:.0f} 0)', p(d, VE)+tr(f'M{w*.10:.0f} 74C{w*.35:.0f} 40 {w*.62:.0f} 96 {w*.95:.0f} 44', VE, 7)))
def feuille(o, t):
    """Une feuille pliée en quatre. o : 0 pliée, 1 ouverte. Dessinée pour emplir l'image à l'échelle 1."""
    h = mix(.0, 1, o); s = p('M-20 -20H1100V1400H-20Z', PA); r = random.Random(4)
    for y in range(120, 1400, 92): s += tr(f'M-20 {y}H1100', '#bfe0df', 5)
    s += tr('M150 -20V1400', '#e9a08d', 5)+p('M-20 672H1100V680H-20Z', '#b9bdb4')+p('M-20 680H1100V840H-20Z', 'url(#mo)', op=.5)+p('M536 -20H544V1400H536Z', '#c9cdc3')+p('M544 -20H640V1400H544Z', 'url(#mo)', op=.4)
    s += ecriture(t)
    return s
def papier(t):
    """Le papier tombe de sa manche, tourne sur lui-même, s'ouvre en venant vers nous."""
    k = _f(31.12, 32.06, t); e = k*k*(3-2*k); xj = mix(2.3, -1.9, _f(30.25, 31.18, 31.18)); K = zoom(.055, 1, douce(0, 1, max(0, (k-.18)/.82))); x = mix(520, 540, e); y = mix(720, 680, e)+230*S(math.pi*min(1, k*1.15))*(1-e)
    a = mix(210, 0, sort(0, 1, k)); f = mix(max(.18, abs(C(5.2*k*math.pi/1.2))), 1, rampe(.62, 1, k)); o = rampe(.55, .98, k); hy = mix(.5, 1, o)
    s = g(f'translate({x+30*(1-e):.0f} {y+46*(1-e):.0f}) rotate({a:.1f}) scale({K:.4f} {K*f*hy:.4f}) translate(-540 -680)', p('M-20 -20H1100V1400H-20Z', '#0a2024', op=.45)) if k < .97 else ''
    return s+g(f'translate({x:.0f} {y:.0f}) rotate({a:.1f}) scale({K:.4f} {K*f*hy:.4f}) translate(-540 -680)', fin(feuille(o, t), K, .4))


# ------------------------------------------------------------ 13 : la campagne ; la ceinture lancée
def ruban_vol(t):
    """La ceinture : une bande qui ondule. Rend l'axe et la demi-largeur, pour la dessiner ou la transformer."""
    k = _f(33.12, 33.72, t); e = sort(0, 1, k); P = []
    for i in range(25):
        u = i/24; x = mix(560, 640, e)+mix(-60, -200, e)+u*mix(110, 420, e); y = mix(905, 380, e)-190*S(math.pi*k)*.35+mix(8, 34, e)*S(7*t-5.2*u)*(.25+u)+(u-.5)*mix(-10, 60, e); P.append((x, y))
    return P, mix(11, 25, e)
def bande_poly(P, w):
    H, B_ = [], []
    for i, (x, y) in enumerate(P):
        a, b = P[max(0, i-1)], P[min(len(P)-1, i+1)]; dx, dy = b[0]-a[0], b[1]-a[1]; n = math.hypot(dx, dy) or 1; H.append((x-dy/n*w, y+dx/n*w)); B_.append((x+dy/n*w, y-dx/n*w))
    return B_+H[::-1]
def campagne(t):
    s = p(cadre(-500, -500, 2100, 2300), '#f0876c')+p(cadre(-500, -500, 2100, 800), VE)+p('M-10 230H1100V400H-10Z', 'url(#pr)'); s += el(770, 470, 176, 176, PA)
    s += p('M-10 640C160 560 330 610 520 580C740 540 900 600 1100 560V1400H-10Z', '#c4452e')+p('M-10 740C240 660 480 720 700 690C860 666 980 700 1100 676V1400H-10Z', VF)+p('M-10 740C240 660 480 720 700 690C860 666 980 700 1100 676V900H-10Z', 'url(#q0)', op=.6)
    r = random.Random(7)
    for i in range(7): x = 60+i*46; y = 664-10*S(i); s += p(f'M{x} {y+20:.0f}V{y-40:.0f}', VN)+el(x, y-46, 24+4*(i % 3), 34, VN)
    s += p('M-10 860C300 800 700 830 1100 800V1400H-10Z', '#6d180b')
    for i in range(120):                                        # l'herbe haute, couchée par le vent
        x = r.uniform(-20, 1100); y = 1400-r.random()**1.3*560; h = 40+(y-820)*.24; w = 14*S(2.4*t+x*.012)+20; s += p(f'M{x-5:.0f} {y:.0f}Q{x+w*.3:.0f} {y-h*.6:.0f} {x+w:.0f} {y-h:.0f}Q{x+w*.3+7:.0f} {y-h*.5:.0f} {x+6:.0f} {y:.0f}Z', (VN, '#8a2413', '#3a120c')[i % 3])
    # l'arbre, sa branche basse
    s += p('M940 1400C960 1100 930 900 960 700C980 560 1010 400 1000 -10H1100V1400Z', NO)+tr('M985 430C900 380 780 396 640 362C590 350 560 330 520 330', NO, 22)+tr('M800 388C760 340 720 330 690 300M900 392C880 340 860 310 820 290', NO, 12)
    for i in range(34): a = r.uniform(0, 6.3); x, y = [(540, 322), (690, 292), (820, 284), (960, 250), (880, 180), (1010, 330)][i % 6]; x += 70*C(a)*r.random(); y += 50*S(a)*r.random(); b = 6*S(3*t+i); s += p(f'M{x:.0f} {y:.0f}q{20+b:.0f} -26 {46+b:.0f} -6q-22 24 -46 6Z', (NO, VN)[i % 2])
    s += g(f'translate(520 1190) rotate({1.2*S(1.7*t):.2f}) scale(1.30)', julia(ceinture=False, t=1.6*t))
    P, w = ruban_vol(t); Q_ = bande_poly(P, w); return s+p(poly(Q_), VE)+fil(P, '#f0644a', 4)
def auvent_pts(): return [(170+x*740, 560) for x in (0, .25, .5, .75, 1)]


# ------------------------------------------------------------ 14 : la boutique, le vieil homme, la fenêtre
AUV = (120, 620, 700, 170)                                     # x, y, largeur, hauteur de l'auvent
def auvent(x, y, w, h, t=0, n=10):
    s = ''
    for i in range(n):
        a, b = i/n, (i+1)/n; x0, x1, X0, X1 = x+30+(w-60)*a, x+30+(w-60)*b, x+w*a, x+w*b; dy = 5*S(2.6*t+i*.8); s += p(f'M{x0:.1f} {y}H{x1:.1f}L{X1:.1f} {y+h:.1f}V{y+h+16+dy:.1f}Q{(X0+X1)/2:.1f} {y+h+58+dy:.1f} {X0:.1f} {y+h+16+dy:.1f}V{y+h:.1f}Z', (VE, PA)[i % 2])
    return s+p(f'M{x} {y+h:.1f}H{x+w}V{y+h+8:.1f}H{x}Z', '#0a0c11', op=.35)+p(cadre(x+24, y-12, w-48, 14), NO)
def antiquaire(d=0., t=0):
    """Courbé (d = 0) puis droit (d = 1). De profil vers la gauche : manteau, dos rond, casquette, canne qui tombe. Pieds en (0, 0)."""
    A = [(-34, 0, 1), (-40, -120), (-52, -190), (-74, -232), (-60, -262), (-20, -278), (24, -272), (56, -238), (66, -180), (58, -90), (54, 0, 1)]; B = [(-38, 0, 1), (-44, -130), (-52, -230), (-54, -300), (-40, -344), (-8, -362), (28, -352), (52, -318), (62, -230), (58, -110), (56, 0, 1)]
    P = [(mix(a[0], b[0], d), mix(a[1], b[1], d))+tuple(a[2:]) for a, b in zip(A, B)]; hx, hy = mix(-92, -14, d), mix(-262, -400, d); a = mix(-34, 0, d)
    s = p(poly(lissage(P, 8)), NO)+g(f'translate({hx:.1f} {hy+2*S(1.4*t):.1f}) rotate({a:.1f})', p(poly(lissage([(0, -40), (30, -26), (34, 8), (22, 34), (24, 58, 1), (-10, 56, 1), (-12, 40), (-28, 36), (-30, 20), (-42, 10, 1), (-32, -4), (-30, -24)], 6)), NO)+p('M-44 -18C-46 -52 34 -62 40 -14L36 -8Z', '#2a3140'))
    if d < .98: s += tr(f'M{mix(-86, -150, d):.0f} {mix(-150, -20, d):.0f}L{mix(-104, -230, d):.0f} {0:.0f}', '#5a2a26', 9)+p(f'M-60 -214L{mix(-92, -60, d):.0f} {mix(-140, -120, d):.0f}L{mix(-78, -44, d):.0f} {mix(-130, -112, d):.0f}L-34 -196Z', '#07090d')
    return s
WX, WY, WW, WH = 372, 150, 250, 330                             # la fenêtre de l'étage
def boutique(t, dedans='', lum=1.):
    s = p(cadre(-500, -900, 2100, 2900), VN); r = random.Random(5)
    for j in range(-16, 30):
        for i in range(-5, 16): s += p(cadre(i*120+(j % 2)*60, j*46, 112, 39), r.choice(['#54180e', '#4f160d', '#5c1c11', '#470f08']))
    s += p('M-500 -900H1600V-240L-500 700Z', '#1a0806', op=.35)+p(cadre(-500, 548, 2100, 26), NO)+p(cadre(-500, 548, 2100, 7), '#8a3a28')
    # l'étage : deux fenêtres, une seule s'éclaire
    for x in (WX-330, WX+340): s += p(cadre(x-16, WY-16, WW+32, WH+32), NO)+p(cadre(x, WY, WW, WH), '#240c09')+p(f'M{x} {WY+WH}L{x+WW*.7:.0f} {WY}H{x+WW}V{WY+60}L{x+90} {WY+WH}Z', '#3a120c')+tr(f'M{x+WW/2} {WY}V{WY+WH}M{x} {WY+120}H{x+WW}', NO, 11)+p(cadre(x-28, WY+WH+12, WW+56, 18), '#8a3a28')
    for d, n in ((130, 0), (70, 1)): s += trou(cadre(WX-d*lum, WY-d*lum, WW+2*d*lum, WH+2*d*lum), cadre(WX, WY, WW, WH)).replace(NO, f'url(#p{n})') if lum > .02 else ''
    s += p(cadre(WX-16, WY-16, WW+32, WH+32), NO)+p(cadre(WX, WY, WW, WH), teinte('#240c09', '#f0a48f', lum))+(clip(cadre(WX, WY, WW, WH), dedans) if dedans else '')
    if lum < 1: s += p(cadre(WX, WY, WW, WH), '#240c09', op=1-lum)
    s += p(cadre(WX-28, WY+WH+12, WW+56, 18), teinte('#8a3a28', PA, lum))
    # l'enseigne, la vitrine et ses vieilleries
    d, w = lettres('ANTIQUITÉS', 62); s += p(cadre(150, 584, 640, 84), NO)+p(cadre(150, 584, 640, 6), '#8a3a28') if False else ''
    s += p(cadre(100, 780, 740, 420), NO)+p(cadre(130, 800, 440, 360), '#f0a48f')+p('M130 1160L390 800H520L250 1160Z', '#f7c9ba')+p(cadre(130, 1090, 440, 70), VF)
    s += p('M170 1090V990H250V1090Z', NO)+el(210, 1010, 26, 26, PA)+tr('M210 1010V992M210 1010L222 1016', NO, 5)+p('M160 992L210 952L260 992Z', NO)                 # une pendule
    s += p('M290 1090Q286 1030 312 1010V976H336V1010Q362 1030 358 1090Z', VE)+el(324, 966, 20, 26, PA)                                             # une lampe
    s += p(cadre(388, 960, 110, 130), NO)+p(cadre(402, 974, 82, 102), VE)+p('M402 1076V1040L430 1016L456 1044L484 1024V1076Z', VN)+el(534, 1066, 24, 24, PA)+p('M520 1072L526 1056L532 1068L540 1050L546 1074Z', VE)            # un cadre ; le presse-papiers
    s += p(cadre(620, 800, 190, 400), '#2a0d09')+p(cadre(636, 816, 158, 250), '#f0a48f')+p('M636 1066L730 816H794L700 1066Z', '#f7c9ba')+el(780, 1120, 8, 8, PA)+tr('M715 816V1066', NO, 8)
    s += p(cadre(-500, 1200, 2100, 800), '#1d1012')+p(cadre(-500, 1200, 2100, 14), '#8a3a28')
    for i in range(12): s += tr(f'M{-300+i*160} 1214L{-900+i*270} 1700', '#331a19', 5)
    s += p('M130 1214H570L520 1330H20Z', '#6b2216')
    s += p('M880 1212L700 1240L640 1236L820 1206Z', '#0b0608')+g('translate(900 1216) scale(1.06)', antiquaire(0, t))
    s += auvent(*AUV, t)
    s += p(cadre(200, 566, 540, 66), NO)+p(cadre(200, 566, 540, 5), '#8a3a28')+g(f'translate({470-w*.42:.0f} 617) scale(.84)', p(d, PA))
    return s
def scene15(t, seul=False):
    k = _f(36.4, 38.4, t); return PI.plan15(t)
K15 = WW/1080*1.02
def EMB15(): return f'translate({WX+WW/2-540*K15:.2f} {WY+WH/2-660*K15:.2f}) scale({K15:.5f})'


# ------------------------------------------------------------ le montage
def dessin(t):
    if t < 17.8: return L1.dessin(t)
    if t < 20.35:                                               # 7
        l = max(.02, sort(17.8, 18.7, t)); e = _f(18.75, 20.15, t); k = douce(19.45, 20.35, t); Z = zoom(1+.02*_f(17.9, 19.5, t), 3.0, k); return g(f'translate(540 680) scale({Z:.4f}) translate({-mix(540, 207, k):.1f} {-mix(680, 700, k):.1f})', coin(t, e, l))
    if t < 23.5:                                                # 8 : sorti du noir, le cahier
        return tableau8(t)
    if t < 27.2: z = 1+.055*S(math.pi*_f(23.5, 27.2, t)); return g(f'translate(540 760) scale({z:.4f}) rotate({-.8*S(math.pi*_f(23.5, 27.2, t)):.3f}) translate(-540 -760)', tableau9(t))
    if t < 30.27:                                               # 9 → 10 : la caméra suit les oiseaux et recule, le mur est un ministère
        k = douce(27.2, 28.7, t); Z = zoom(1/RM, 1+.02*_f(28.7, 30.5, t), k); cx, cy = 540, mix(560, 680, k); fy = mix(700, 680, k)
        T_ = f'translate(540 {cy:.1f}) scale({Z:.4f}) translate(-540 {-fy:.1f})'; s = g(T_, fin(ministere(t, rampe(28.9, 30.1, t)), 1))
        kb = rampe(27.2, 28.1, t); y = 1750*kb*kb; s += g(f'translate(0 {y:.0f})', p('M-900 1130C250 1080 830 1080 2000 1130V3300H-900Z', '#0a0c11')+cahier(1, 1)+porte_plume()) if kb < 1 else ''
        if k < 1: s += p('M%.0f -1000H2000V1400H%.0fZ' % (mix(766, 2300, kb), mix(996, 2500, kb)), TU) if kb < .8 else ''
        m = rampe(27.2, 28.9, t); b = ''                                            # les quatre oiseaux, de plus en plus petits, passent par-dessus le toit
        for i in (1, 3, 0, 2):
            v = vol(min(t, 60), i); u = _f(27.2+.12*i, 29.7+.12*i, t); x, y_ = mix(v[0], (430, 520, 610, 700)[i], sort(0, 1, u)), mix(v[1], (-60, -30, -80, -40)[i], u**1.25); K = zoom(v[2], .15, sort(0, 1, u)); b += g(f'translate({x:.0f} {y_:.0f}) rotate({v[3]-16*u:.1f}) scale({K:.3f})', oiseau_vol(v[4])) if y_ > -120 else ''
        return s+b+(passants(t, 29.65) if t > 29.6 else '')
    if t < 32.06:                                               # 11
        k = _f(31.1, 32.0, t); s = scene11(t); s = g(f'translate(540 700) scale({1+.05*_f(30.5, 32, t):.4f}) translate(-540 -700)', s)
        return s+(passants(t, 29.65) if t < 31.4 else '')+(papier(t) if t > 31.12 else '')
    if t < 34.05:                                               # 12 → 13 : le vent emporte la feuille, la campagne est dessous
        k = _f(32.82, 33.32, t)
        if k <= 0: return g(f'translate(540 680) scale({1+.02*_f(32.06, 32.9, t):.4f}) translate(-540 -680)', feuille(1, t))
        z = douce(33.62, 34.05, t); Zc = zoom(1, 26, z*z); P, w = ruban_vol(t); cx, cy = P[12]
        s = g(f'translate({mix(540, 540, z):.0f} {mix(680, 680, z):.0f}) scale({Zc:.3f}) translate({-mix(540, cx, min(1, z*3)):.1f} {-mix(680, cy, min(1, z*3)):.1f})', campagne(t))
        e = k*k; return s+(g(f'translate({540+1300*e:.0f} {680-1500*e:.0f}) rotate({70*e:.1f}) scale({1-.45*k:.3f} {(1-.45*k)*(1-.55*S(math.pi*k)):.3f}) translate(-540 -680)', p('M0 40H1140V1440H0Z', NO, op=.35)+feuille(1, 33)) if k < 1 else '')
    if t < 36.5:                                                # 13 → 14 : on ressort du rouge, c'est l'auvent ; puis on monte
        a = douce(34.05, 34.75, t); b = douce(34.70, 36.5, t); x, y, w, h = AUV; bx = x+w*.45; Z = zoom(18, 1, 1-(1-a)**1.4) if b <= 0 else zoom(1, 1/K15, b)
        l = sort(34.95, 35.35, t); s = boutique(t, g(EMB15(), fin(PI.plan15(t), Z*K15, .35)) if t > 34.8 else '', l)
        if b <= 0: return g(f'translate(540 {mix(680, 680, a):.0f}) scale({Z:.4f}) translate({-mix(bx, 540, a):.1f} {-mix(y+h*.5, 720, a):.1f})', s)
        e = (Z-1)/(1/K15-1); q = 1-(1-e)/Z; return g(f'translate(540 680) scale({Z:.4f}) translate({-mix(540, WX+WW/2, q):.2f} {-mix(720, WY+WH/2+20*K15, q):.2f})', s)
    k = rampe(36.5, 38.4, t); return g(f'translate(540 640) scale({1+.05*k:.4f}) translate(-540 -640)', PI.plan15(t))


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(dessin, OUT, 17.8, 38.4, motifs=MOT, instants=A or None)
