"""Livre 7 · lot 2, plans 7 à 15 (17,8 à 38,4 s).
6 → 7 l'ombre emplit l'image, la lumière de l'écran rouvre la chambre · 7 → 8 on s'approche du coin noir · 8 → 9 la page vient à nous · 9 → 10 on suit les oiseaux, le mur du fond est un ministère
10 → 11 la foule passe devant nous · 11 → 12 on suit le papier · 12 → 13 le rouge du mot est le ciel d'une fenêtre · 13 → 14 on recule par la fenêtre jusqu'à la rue · 14 → 15 on monte et on entre par la fenêtre"""
import sys
from lot1 import *
from lot1 import _f, _pts
import lot1 as L1
import commun as CM
import cahier as CA
import papier as PP
import pilotes as PI
from pilotes import cahier, sous_pente, porte_plume, oiseau_vol, ENCRE, corail
MOT = L1.MOT+'<defs>'+''.join(_pts(f'g{k}', '#8a9a98', 11, r) for k, r in enumerate((1.7, 2.8, 4.0)))+_pts('p0', VF, 12, 2.6)+_pts('p1', VF, 12, 4.0)+_pts('q0', VN, 12, 3.0)+CM._lueur('gS', '#fbd3c4', .8)+'</defs>'


def marche(t, c=NO, cheveux=PA, ruban=False, v=1.9, extra=''):
    """Winston marche, de dos : les deux jambes se lèvent tour à tour, le corps suit. Pieds en (0, 0)."""
    a = v*math.pi*t; s = ''
    for sg in (-1, 1):
        l = max(0, S(a+(0 if sg > 0 else math.pi))); y = -26*l; s += p(poly(lissage([(sg*6, -170, 1), (sg*60, -170, 1), (sg*60, -80), (sg*55, -12+y, 1), (sg*60, y, 1), (sg*10, y, 1), (sg*8, -70)], 6)), c)
    b = 5*abs(S(a)); w = 2.2*S(a)
    corps_ = p(poly(lissage(sym([(16, -330), (50, -318), (74, -286), (82, -215), (80, -158), (68, -146), (60, -152, 1), (0, -146, 1)]), 8)), c)
    corps_ += (p('M-21 -350C-20 -334 -27 -322 -46 -315H46C27 -322 20 -334 21 -350Z', c)+tete_dos() if cheveux == PA and c == NO else p('M-21 -350C-20 -334 -27 -322 -46 -315H46C27 -322 20 -334 21 -350Z', c)+el(-29, -350, 6, 10, c)+el(27, -350, 6, 10, c)+p('M-28 -352C-34 -386 -16 -400 2 -398L12 -404L14 -395C28 -390 31 -372 26 -350C24 -338 20 -330 14 -326Q0 -318 -15 -326C-22 -330 -26 -338 -28 -352Z', cheveux))+tr('M-54 -196Q0 -188 54 -196', TF, 4)
    if ruban is not False: corps_ += noeud(t)
    return g('scale(.9 1)', s+g(f'translate({w:.1f} {-b:.1f}) rotate({w*.5:.2f} 0 -160)', corps_+extra))
def julia(ceinture=True, t=0, bras=0.):
    """De dos : cheveux noirs épais, taille fine, la ceinture rouge. Pieds en (0, 0), 385 de haut."""
    m = [(14, -314), (44, -304), (64, -274), (66, -214), (62, -160), (50, -150), (46, -168), (42, -196), (58, -150), (58, -70), (48, -10, 1), (54, 0, 1), (8, 0, 1), (6, -70)]
    s = p(poly(lissage(sym(m)[:14]+[(0, -138, 1)]+sym(m)[14:], 8)), NO)
    b = 5*S(2.2*t); s += p(f'M-32 -336C-36 -378 34 -380 32 -336C36 -306 {40+b:.0f} -286 {30+b:.0f} -262C{20+b:.0f} -248 {-16+b:.0f} -246 {-28+b:.0f} -264C-40 -290 -34 -310 -32 -336Z', '#241317')+tr(f'M-14 -362C-20 -330 -14 -300 {-14+b:.0f} -262M8 -364C14 -330 10 -300 {8+b:.0f} -258', '#5a2a26', 4)
    return s+(CEINT if ceinture else '')
CEINT = p('M-45 -206Q0 -194 45 -206L46 -182Q0 -170 -46 -182Z', VE)+p('M20 -190L38 -120L26 -126L16 -114L8 -186Z', '#b52c19')


# ------------------------------------------------------------ 9 : les lignes du cahier sont des fils ; deux oiseaux s'y posent, puis deux
FILS = (190, 370, 550, 730, 910)
PLIE = [(44, -16, 1), (16, -30), (-24, -26), (-132, 4, 1), (-122, 9, 1), (-110, 8, 1), (-98, 12, 1), (-86, 11, 1), (-74, 15, 1), (-62, 14, 1), (-48, 17, 1), (-34, 16, 1), (-12, 16, 1), (6, 10, 1)]
def moineau(k, pl=0., c1=VE, pattes=0.):
    """L'oiseau du cahier. k : battement (0 haut, 1 bas) ; pl : ailes repliées le long du corps, de 0 à 1."""
    def aile(d, e, c, c2):
        P = [(mix(mix(a[0], b[0], k), q[0], pl)+d, mix(mix(a[1], b[1], k), q[1], pl)+e)+tuple(a[2:]) for a, b, q in zip(PI.HAUT, PI.BAS, PLIE)]; cv = P[:3]+[(mix(P[3][0], P[4][0], .3), mix(P[3][1], P[4][1], .3), 1)]+[(mix(P[n][0], P[1][0], .42), mix(P[n][1], P[1][1], .42)) for n in (6, 8, 10)]+[P[-1]]
        return p(poly(lissage(P, 6)), c2)+p(poly(lissage(cv, 6)), c)
    s = tr(f'M-4 26L-8 {26+26*pattes:.1f}M14 24L12 {24+28*pattes:.1f}', NO, 5) if pattes > .05 else ''
    s += g('', aile(22, -4, VF, '#6d180b'), round(1-rampe(.55, .9, pl), 3)) if pl < .9 else ''
    s += p('M108 -8L84 -18C68 -34 42 -30 20 -20C-16 -10 -60 2 -104 6L-168 -14L-146 10L-176 26L-104 26C-52 38 10 32 52 12C70 4 80 0 88 -4Z', c1)+p('M70 4C36 28 -40 34 -104 26C-60 18 -10 16 36 4C50 0 62 0 70 4Z', VF)+el(72, -15, 5, 5, NO)+p('M108 -8L88 -14L88 -5Z', NO)
    return s+aile(0, 0, '#ea5236', mix(0, 1, 0) or '#b52c19')
OI = ((23.80, 26.02, 190, 0), (23.95, 26.24, 400, .4), (24.60, 26.50, 680, .2), (24.80, 26.74, 890, .7))
DEP = (27.24, 27.40, 27.30, 27.48)
def etat(t, i):
    """Position, angle, battement, repli, pattes de l'oiseau i : il arrive de la gauche, plane, se pose, repart."""
    t0, t1, x1, ph = OI[i]; y1 = FILS[2]-40; h = .5-.5*C(2*math.pi*(2.7*t+ph))
    if t < t0: return None
    if t < t1:
        u = (t-t0)/(t1-t0); e = 1-(1-u)**1.7; x = mix(-230, x1, e); y = mix((620, 180, 420, 40)[i], y1, e*e)-(-40, 120, 150, 190)[i]*S(math.pi*e); f = rampe(.72, 1, u); return x, y, mix(-4, -24, f)+7*S(3*t+i)*(1-f), mix(h, .12, f), rampe(.90, 1, u)*.5, f
    d = DEP[i]
    if t < d: u = t-t1; return x1, y1+creux(t, x1), -24+6*math.exp(-3*u)*S(14*u)+2*S(2.3*t+2*i)*min(1, 3*u), .12, .5+.5*rampe(0, .22, u), 1
    u = t-d; e = u*u; return x1+190*u+90*e, y1+creux(d, x1)*(1-min(1, u*4))-330*u-420*e, mix(-24, -34, min(1, u*2))+2*S(2.3*t+2*i)*(1-min(1, u*5)), mix(.12, h, rampe(0, .14, u)), 1-rampe(0, .16, u), 1-rampe(0, .3, u)
def creux(t, x):
    """Le fil plie sous leur poids et vibre."""
    y = 0
    for i, (t0, t1, x1, ph) in enumerate(OI):
        if t > t1: u = t-t1; q = t-DEP[i]; w = 11*(1-math.exp(-4.5*u)*C(17*u)) if q < 0 else 11*math.exp(-9*q)*C(20*q); y += w*math.exp(-((x-x1)/170)**2)
    return y
def fils(t, barbe=0., c=TF):
    s = ''
    for n, y in enumerate(FILS):
        P = [(x, y+5*S(1.3*t+n+x*.004)*(x+40)*(1120-x)/3.4e5+(creux(t, x) if n == 2 else 0)) for x in range(-40, 1130, 26)]
        s += fil(P, c, mix(6, 8, barbe))
        if barbe > .02:
            for k in range(1, len(P)-1, 4): x, q = P[k]; b = 17*barbe; s += tr(f'M{x-b:.1f} {q-b:.1f}L{x+b:.1f} {q+b:.1f}M{x+b:.1f} {q-b:.1f}L{x-b:.1f} {q+b:.1f}', c, 6)
    return s
def oiseaux9(t):
    s = ''
    for i in range(4):
        v = etat(t, i)
        if v and v[1] > -200: s += g(f'translate({v[0]:.1f} {v[1]:.1f}) rotate({v[2]:.1f}) scale(.80)', moineau(v[3], v[4], pattes=v[5]))
    return s
def page9(t):
    q = 1-rampe(23.6, 24.6, t) if t > 23.6 else 1; return fond(PA)+p('M-10 -10H1100V1400H-10Z'+rond(540, 620, 620), 'url(#mo)', op=round(.5*(1-q)*(1-rampe(26.2, 27.2, t)), 4)).replace('<path ', '<path fill-rule="evenodd" ')+tr('M118 -10V1400', '#e9a08d', 6)+fils(t)+oiseaux9(t)


# ------------------------------------------------------------ 10 : le ministère bouche le ciel
def ministere(t, om=0., ciel=True):
    """Tout est à l'échelle finale ; vu de près, son mur est exactement le fond du plan 9."""
    s = p(cadre(-600, -700, 2300, 2300), TF) if ciel else ''
    for k, y in enumerate((120, 330, 520, 700)): s += '' if not ciel else p(f'M-600 {y}C100 {y-80} 500 {y+30} 900 {y-40}C1200 {y-80} 1400 {y} 1700 {y-50}V1200H-600Z', f'url(#c{k+1})')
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
def plan10(t):
    """Les lignes du cahier ne bougent pas : le jour tombe, elles deviennent les barbelés du ministère."""
    k = rampe(27.35, 28.35, t); m = sort(27.55, 28.75, t); s = fond(teinte(PA, TF, k))
    s += g(f'translate(0 {1450*(1-m):.1f})', ministere(t, rampe(28.7, 30.0, t), False))
    return g(f'translate(540 680) scale({1+.03*_f(27.3, 30.3, t):.4f}) translate(-540 -680)', s+tr('M118 -10V1400', teinte('#e9a08d', TF, k), 6*(1-k)+.01)+fils(t, rampe(27.5, 28.2, t), teinte(TF, NO, k))+oiseaux9(t))
def passants(t, t0, n=4, v=2300, y=330, k=7.6, graine=1, sens=-1):
    """Une foule de dos et de profil perdu qui passe tout près de nous : elle couvre l'image, puis la libère."""
    r = random.Random(graine); s = ''
    for i in range(n):
        x = (1500 if sens < 0 else -420)+sens*(t-t0)*v*(1+.05*r.random())-sens*i*360; kk = k*r.uniform(.92, 1.08); b = 16*abs(S(6.4*t+i*1.3)); j = r.uniform(-60, 60)
        if -2000 < x < 3000: s += g(f'translate({x:.1f} {2560+y+j-b:.1f}) scale({kk:.2f})', winston(cheveux=('#241317', NO, '#2a3140')[i % 3])+lisere(TF)+tr('M-34 -322Q0 -306 34 -322M0 -309V-200', '#2a3140', 3))
    return s


# ------------------------------------------------------------ 11 : le couloir ; 12 : le mot
def couloir(t, cam=None, pres=False):
    """cam : l'œil ; pres : seulement ceux de la foule qui passent devant nous."""
    cam = cam or PP.regard(0); s = fond(TF); q = cam.face; L, H, Z = 2.4, 3.3, 14
    s += q([(-L, 0, Z), (L, 0, Z), (L, H, Z), (-L, H, Z)], TC)+q([(-L, H, Z), (L, H, Z), (L, H, .8), (-L, H, .8)], TN)+q([(-L, 0, Z), (L, 0, Z), (L, 0, -1), (-L, 0, -1)], '#1a6c71')
    s += q([(-L, 0, Z), (-L, H, Z), (-L, H, .8), (-L, 0, .8)], TU)+q([(L, 0, Z), (L, H, Z), (L, H, .8), (L, 0, .8)], TF)+q([(L, 0, Z), (L, H, Z), (L, H, .8), (L, 0, .8)], 'url(#ht)')
    for i in range(12):                                        # le carrelage, puis les reflets des lampes
        for j in range(24):
            if (i+j) % 2: x, zz = -L+i*.4, .1+j*.4; s += cam.face([(x, 0, zz), (x+.4, 0, zz), (x+.4, 0, zz+.4), (x, 0, zz+.4)], '#155a60')
    for z in (12, 9.6, 7.6, 6, 4.6, 3.5, 2.6, 1.9):
        s += q([(-.7, H, z), (.7, H, z), (.7, H, z-.28), (-.7, H, z-.28)], PA)+q([(-L, 0, z), (-L, 2.2, z), (-L, 2.2, z-.62), (-L, 0, z-.62)], TN)+q([(-L, .08, z-.06), (-L, 2.12, z-.06), (-L, 2.12, z-.56), (-L, .08, z-.56)], '#176167')+q([(L, 0, z), (L, 2.2, z), (L, 2.2, z-.62), (L, 0, z-.62)], TN)
        s += q([(-L, 1.05, z-.10), (-L, 1.13, z-.10), (-L, 1.13, z-.18), (-L, 1.05, z-.18)], PA)+q([(-.8, 0, z), (.8, 0, z), (.88, 0, z-.45), (-.88, 0, z-.45)], TU, op=.55)+q([(-.55, 0, z-.08), (.55, 0, z-.08), (.6, 0, z-.36), (-.6, 0, z-.36)], TC, op=.35)
    # un écran au bout, comme partout
    import regard as RG; (x, y), e_ = cam.pt((-.75, 2.7, Z)), cam.ech((0, 2, Z)); k = 1.5*e_/1172; s += RG.poste(x+46*k, y+46*k, k, fin(oeil(.9, 155, fond(NO), t, 1, *RG.suit(t, [(30, 60, 40), (31.0, -50, 55, 1.1)])), k, .2), t, 1)
    r = random.Random(3); F_ = []; s = '' if pres else s
    for i in range(18):                                         # la foule s'éloigne ou s'avance ; chacun garde sa file
        sens = 1 if i % 2 else -1; x = (r.uniform(.98, 1.95) if sens > 0 else -r.uniform(.98, 1.95)); z = .3+((i*.77+sens*(t-30)*1.15+2.1) % 12.6); F_.append((z, x, i, sens))
    for z, x, i, sens in sorted(F_, reverse=True):
        if (z < 2.55) != pres: continue
        X, Y = cam.pt((x, 0, z)); k = cam.ech((x, 0, z))*1.72/400; c = teinte(NO, TN, min(.75, z/16)); s += g(f'translate({X:.2f} {Y:.2f}) scale({k:.4f})', marche(t+i*.31, c=c, cheveux=c if i % 3 else teinte(c, '#5a6a6a', .5)))
    return s
def scene11(t):
    cam = PP.regard(t); s = couloir(t, cam); u = t-31.0                                  # lui s'avance vers le fond ; elle vient de droite et le croise
    xw, zw = -.18+.03*S(1.3*t), 3.05+.10*(t-30.2); (X, Y), kw = cam.pt((xw, 0, zw)), cam.ech((xw, 0, zw))*1.74/400
    xj = mix(2.3, -1.9, _f(30.25, 32.0, t)); zj = 2.55; (XJ, YJ), kj = cam.pt((xj, 0, zj)), cam.ech((xj, 0, zj))*1.68/385
    w = g(f'translate({X:.2f} {Y:.2f}) scale({kw:.4f})', marche(t, v=1.7)); a = 2*math.pi*t; j = g(f'translate({XJ:.2f} {YJ-10*abs(S(a)):.2f}) rotate({2*S(a):.1f}) scale({kj:.4f})', julia(t=t))
    q = PP.papier3d(cam, t) if t > 31.12 else ''; return s+w+(q+j if t < 31.42 else j+q)+couloir(t, cam, True)      # le papier sort de derrière elle

# ------------------------------------------------------------ 14 : la boutique, le vieil homme, la fenêtre
AUV = (120, 620, 700, 170)                                     # x, y, largeur, hauteur de l'auvent
def auvent(x, y, w, h, t=0, n=10, raye=1.):
    s = ''
    for i in range(n):
        a, b = i/n, (i+1)/n; x0, x1, X0, X1 = x+30+(w-60)*a, x+30+(w-60)*b, x+w*a, x+w*b; dy = 5*S(2.6*t+i*.8); s += p(f'M{x0:.1f} {y}H{x1:.1f}L{X1:.1f} {y+h:.1f}V{y+h+16+dy:.1f}Q{(X0+X1)/2:.1f} {y+h+58+dy:.1f} {X0:.1f} {y+h+16+dy:.1f}V{y+h:.1f}Z', (VE, PA)[i % 2] if raye >= 1 else VE)
        if raye < 1 and i % 2: m, o = (x0+x1)/2, raye; s += p(f'M{m-(m-x0)*o:.1f} {y}H{m+(x1-m)*o:.1f}L{(X0+X1)/2+(X1-X0)/2*o:.1f} {y+h+30:.1f}H{(X0+X1)/2-(X1-X0)/2*o:.1f}Z', PA)
    return s+p(f'M{x} {y+h:.1f}H{x+w}V{y+h+8:.1f}H{x}Z', '#0a0c11', op=.35)+p(cadre(x+24, y-12, w-48, 14), NO)
def antiquaire(d=0., t=0):
    """Courbé (d = 0) puis droit (d = 1). De profil vers la gauche : manteau, dos rond, casquette, canne qui tombe. Pieds en (0, 0)."""
    A = [(-34, 0, 1), (-40, -120), (-52, -190), (-74, -232), (-60, -262), (-20, -278), (24, -272), (56, -238), (66, -180), (58, -90), (54, 0, 1)]; B = [(-38, 0, 1), (-44, -130), (-52, -230), (-54, -300), (-40, -344), (-8, -362), (28, -352), (52, -318), (62, -230), (58, -110), (56, 0, 1)]
    P = [(mix(a[0], b[0], d), mix(a[1], b[1], d))+tuple(a[2:]) for a, b in zip(A, B)]; hx, hy = mix(-92, -14, d), mix(-262, -400, d); a = mix(-34, 0, d)
    s = p(poly(lissage(P, 8)), NO)+g(f'translate({hx:.1f} {hy+2*S(1.4*t):.1f}) rotate({a:.1f})', p(poly(lissage([(0, -40), (30, -26), (34, 8), (22, 34), (24, 58, 1), (-10, 56, 1), (-12, 40), (-28, 36), (-30, 20), (-42, 10, 1), (-32, -4), (-30, -24)], 6)), NO)+p('M-44 -18C-46 -52 34 -62 40 -14L36 -8Z', '#2a3140'))
    if d < .98: s += tr(f'M{mix(-86, -150, d):.0f} {mix(-150, -20, d):.0f}L{mix(-104, -230, d):.0f} {0:.0f}', '#5a2a26', 9)+p(f'M-60 -214L{mix(-92, -60, d):.0f} {mix(-140, -120, d):.0f}L{mix(-78, -44, d):.0f} {mix(-130, -112, d):.0f}L-34 -196Z', '#07090d')
    return s
WX, WY, WW, WH = 372, 150, 250, 330                             # la fenêtre de l'étage
def boutique(t, dedans='', lum=1., raye=1.):
    s = p(cadre(-500, -900, 2100, 2900), VN); r = random.Random(5)
    for j in range(-16, 30):
        for i in range(-5, 16): s += p(cadre(i*120+(j % 2)*60, j*46, 112, 39), r.choice(['#54180e', '#4f160d', '#5c1c11', '#470f08']))
    s += p('M-500 -900H1600V-240L-500 700Z', '#1a0806', op=.35)+p(cadre(-500, 548, 2100, 26), NO)+p(cadre(-500, 548, 2100, 7), '#8a3a28')
    # l'étage : deux fenêtres, une seule s'éclaire
    for x in (WX-330, WX+340): s += p(cadre(x-16, WY-16, WW+32, WH+32), NO)+p(cadre(x, WY, WW, WH), '#240c09')+p(f'M{x} {WY+WH}L{x+WW*.7:.0f} {WY}H{x+WW}V{WY+60}L{x+90} {WY+WH}Z', '#3a120c')+tr(f'M{x+WW/2} {WY}V{WY+WH}M{x} {WY+120}H{x+WW}', NO, 11)+p(cadre(x-28, WY+WH+12, WW+56, 18), '#8a3a28')
    s += lueur(WX, WY, WW, WH, 230, 'gR', .8*lum) if lum > .02 else ''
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
    s += auvent(*AUV, t, raye=raye)
    s += p(cadre(200, 566, 540, 66), NO)+p(cadre(200, 566, 540, 5), '#8a3a28')+g(f'translate({470-w*.42:.0f} 617) scale(.84)', p(d, PA))
    return s
def lit():
    """Le grand lit de fer, vu du pied : il ferme le bas de l'image."""
    s = p('M-170 1010C100 960 980 960 1250 1010V1700H-170Z', VF)+p('M-170 1010C100 960 980 960 1250 1010V1060C980 1010 100 1010 -170 1060Z', '#c4452e')
    s += ''.join(tr(f'M{x} 1020L{x-20} 1500', '#7a1c0e', 6) for x in range(-60, 1220, 130))
    s += tr('M-190 930H1270M-190 1180H1270', '#0b0608', 20)+tr('M-190 924H1270', '#5c2a22', 5)+''.join(tr(f'M{x} 930V1400', '#0b0608', 13) for x in range(-60, 1200, 120))
    return s+''.join(p(cadre(x-15, 880, 30, 800), '#0b0608')+el(x, 868, 26, 26, '#0b0608')+el(x-8, 860, 7, 7, '#c9a48f') for x in (-190, 1270))
LUI = [(-150, 420, 1), (-158, 120), (-150, 20), (-120, -34), (-84, -52), (-76, -74), (-92, -104), (-90, -146), (-56, -170), (-22, -158), (-10, -132), (-4, -118, 1), (4, -106, 1), (-8, -98), (-6, -88), (-12, -78), (-26, -66), (-36, -44), (-8, -14), (40, 30), (52, 70), (40, 100), (20, 110), (10, 420, 1)]
ELLE = [(-6, 420, 1), (-2, 150), (-12, 90), (4, 30), (18, -12), (30, -34), (24, -48), (12, -56), (10, -66), (14, -74), (2, -88, 1), (10, -104), (16, -128), (40, -146), (74, -138), (90, -106), (86, -66), (96, -30), (92, 6), (112, 50), (116, 110), (104, 160), (124, 420, 1)]
def ombres15(t):
    """Eux, en ombre sur le voilage : ils se rapprochent, se touchent. Le tissu bouge, leurs ombres avec."""
    e = 1-douce(36.3, 37.7, t); K = 2.02; loin = 300*(1-rampe(35.05, 36.0, t)); ox, oy = 566, 700
    def P(l, dx, c, rot=0., venu=0.):
        Q = []
        for x, y in lissage([tuple(a) for a in l], 8):
            y_ = 250-y; x = x+venu+dx*e+(rot*e+.012*S(1.5*t))*y_; X, Y = ox+K*x, oy+K*y; Q.append((X+7*S(2.0*t+X*.021)+4*S(1.3*t+Y*.012), Y+3*S(1.7*t+X*.017)))
        return p(poly(Q), c)
    return P(ELLE, 46, '#6d180b', .05, loin)+P(LUI, -44, '#6d180b', -.05, -loin)
def voilage(t, x0, y0, x1, y1):
    """Le voilage tiré devant la fenêtre : le soleil derrière, des plis qui courent."""
    s = p(cadre(x0, y0, x1-x0, y1-y0), '#ee7f63')+el(690, 330, 420, 420, 'url(#gS)')+el(690, 330+4*(t-36), 74, 74, '#f7d9cb')+ombres15(t); n = 15
    for i in range(n):
        a = lambda y, i=i: x0+(x1-x0)*i/n+9*S(1.6*t+i*1.1+y*.0035)*(y-y0)/(y1-y0); w = (x1-x0)/n; Y = np.linspace(y0, y1, 9)
        s += p(poly(lissage([(a(y)+w*.10, y) for y in Y], 3)+lissage([(a(y)+w*(.44+.10*S(t+i)), y) for y in Y[::-1]], 3)), '#8a2413', op=.20)+p(poly([(a(y)+w*.62, y) for y in Y]+[(a(y)+w*.80, y) for y in Y[::-1]]), '#fbd3c4', op=.26)
    return s
def ceinture_lit(t):
    """La ceinture rouge, jetée sur le fer du lit : elle se balance."""
    a, b = 10*S(1.8*t), 15*S(1.8*t-.7); return p(f'M352 912C366 900 402 900 414 912L{420+a*.5:.0f} 1060C{424+a:.0f} 1120 {404+b:.0f} 1150 {412+b:.0f} 1214L{372+b:.0f} 1206C{366+b:.0f} 1140 {384+a:.0f} 1100 {376+a*.5:.0f} 1050Z', VE)+p(f'M352 912L330 {1020}C{326-a*.6:.0f} 1070 {342-b*.5:.0f} 1096 {334-b*.6:.0f} 1140L{366-b*.6:.0f} 1146C{374-b*.5:.0f} 1100 {362-a*.6:.0f} 1070 366 1020L384 914Z', '#b52c19')+tr(f'M396 908L{400+a*.5:.0f} 1060C{404+a:.0f} 1120 {386+b:.0f} 1150 {392+b:.0f} 1204', '#f0644a', 4)
def _dos_julia():
    """Julia de dos, en gros plan, comme Winston au plan 3 : cheveux épais jusqu'aux omoplates, taille fine, la ceinture rouge. Bas de l'image en (0, 0)."""
    from shapely import affinity
    from shapely.geometry import box
    F = lambda P: Polygon(lissage(P, 9)).buffer(0); d = lambda G: ''.join(poly(h.exterior.coords[:-1]) for h in getattr(G, 'geoms', [G]) if h.geom_type == 'Polygon' and h.area > 12)
    D_ = [(0, -640), (76, -634), (150, -602), (204, -556), (222, -470), (196, -400), (150, -300), (136, -236), (150, -170), (196, -90), (214, 60, 1)]; tronc = F(D_+[(-q[0],)+tuple(q[1:]) for q in D_[::-1]][:-1])
    bras = lambda sg: F([(sg*150, -604), (sg*212, -572), (sg*246, -500), (sg*258, -380), (sg*262, -250), (sg*276, -120), (sg*280, 60, 1), (sg*216, 60, 1), (sg*214, -110), (sg*204, -250), (sg*190, -390), (sg*170, -480)])
    corps = tronc.union(bras(-1)).union(bras(1))
    ch = F([(0, -1012), (62, -1000), (108, -958), (126, -890), (124, -810), (134, -720), (152, -630), (150, -540), (126, -470), (104, -436, 1), (88, -462), (62, -418, 1), (40, -450), (8, -404, 1), (-22, -446), (-52, -412, 1), (-74, -456), (-108, -430, 1), (-128, -490), (-148, -570), (-144, -660), (-126, -740), (-124, -820), (-128, -900), (-106, -962), (-58, -1002)])
    H = '#f7a78f'; s = p(d(corps), NO)+p(d(corps.difference(affinity.translate(corps, -11, 5)).intersection(box(100, -640, 400, 60))), H)+p(d(corps.difference(affinity.translate(corps, 8, 6)).intersection(box(-400, -620, -150, 60))), VF)
    s += tr('M0 -420V-250M-120 -600C-150 -520 -156 -440 -148 -380M120 -600C150 -520 156 -440 148 -380', '#2a3140', 5)+tr('M-86 -330C-60 -300 -52 -280 -54 -256M86 -330C60 -300 52 -280 54 -256M-110 -120C-80 -90 -70 -40 -72 40M110 -120C80 -90 70 -40 72 40', '#20262f', 6)
    # la ceinture : large, nouée derrière, deux pans
    s += p('M-141 -262C-60 -236 60 -236 141 -262L150 -176C60 -148 -60 -148 -150 -176Z', VE)+tr('M-140 -236C-60 -210 60 -210 142 -236M-146 -204C-60 -178 60 -178 147 -204', '#b52c19', 5)+p('M-150 -176C-60 -148 60 -148 150 -176L149 -186C60 -160 -60 -160 -149 -186Z', VF)
    s += p('M18 -196L74 -20L40 -34L14 -4L-6 -188Z', '#b52c19')+p('M-14 -196L-52 -44L-22 -58L0 -30L26 -186Z', VE)+p('M-34 -250H36L42 -160H-38Z', '#ea5236')+tr('M-18 -248C-8 -220 -10 -190 -20 -162M18 -248C10 -220 12 -190 22 -162', '#b52c19', 5)
    # les cheveux, en masses et en mèches
    s += p(d(ch), '#2b1518')+p(d(ch.difference(affinity.translate(ch, 26, 10))), '#1c0d10')+p(d(ch.difference(affinity.translate(ch, -9, 7)).intersection(box(0, -1020, 200, -430))), H)
    s += ''.join(tr(q, '#5a2a26', 6) for q in ('M4 -1004C-40 -960 -58 -860 -56 -760C-54 -660 -70 -560 -62 -470', 'M8 -1004C10 -900 -8 -780 -6 -660C-4 -580 -14 -500 -8 -440', 'M14 -1004C62 -950 74 -850 70 -750C68 -650 88 -560 76 -470'))+''.join(tr(q, '#8a3a2c', 4) for q in ('M12 -996C40 -900 34 -780 38 -680C40 -600 44 -540 40 -486', 'M-10 -990C-84 -930 -96 -820 -94 -730C-94 -650 -112 -580 -104 -500', 'M36 -986C96 -920 100 -820 100 -740C102 -660 120 -600 112 -520'))
    return s
DOSJ = _dos_julia()
def julia13(t):
    """Elle est dans la chambre louée, face à la fenêtre ouverte. Quand on la regarde de la rue, elle s'éloigne, le voilage se tire."""
    if t < 33.1 or t > 35.6: return ''
    k = 1-rampe(33.21, 33.96, t); u = _f(34.86, 35.5, t); return g(f'translate({548+3*S(1.2*t)+1150*u*u:.1f} {1404+1100*k-14*abs(S(9*t))*min(1, 6*u):.1f}) scale({.93+.5*k:.4f})', DOSJ)
def chambre15(t, couple=True, **kw):
    """La chambre louée : la gravure au mur, le lit, eux. Aucun turquoise."""
    x0, y0, x1, y1 = 300, 236, 830, 980; q = p(cadre(x0, y0, x1-x0, y1-y0), '#f0876c')+p(cadre(x0, y0, x1-x0, 250), VE)+p(cadre(x0, y0+190, x1-x0, 130), 'url(#pr)')+el(742, round(322+5*(t-36.5), 1), 52, 52, PA)
    q += p(f'M{x0} 760h46v-50h40v30h62v-92l26 -40l26 40v72h70v-46h58v60h90v-40h64v66h48V{y1}H{x0}Z', VF)
    m = p(cadre(x0-26, y0-26, x1-x0+52, y1-y0+60), '#0b0608')+clip(cadre(x0, y0, x1-x0, y1-y0), q)+tr(f'M{(x0+x1)/2} {y0}V{y1}M{x0} {y0+230}H{x1}', '#0b0608', 14)
    v = rampe(34.95, 35.45, t) if couple else 0                # le voilage se tire des deux côtés
    if v > 0: L_ = (x1-x0+124)/2*v; m = lueur(x0-60, y0-40, x1-x0+120, y1-y0+80, 190, 'gR', .55*v)+(m if v < 1 else '')+clip(cadre(x0-62, y0-44, L_, 1100)+cadre(x1+62-L_, y0-44, L_, 1100), voilage(t, x0-62, y0-44, x1+62, y1+140))
    for sg, xa in ((-1, x0-60), (1, x1+60)):                   # les rideaux ondulent
        for n in range(4): w_ = 5*S(1.7*t+n); m += p(f'M{xa-sg*n*30} {y0-50}H{xa-sg*(n+1)*30}L{xa-sg*(n+1)*27+w_:.1f} {y1+60}H{xa-sg*n*27+w_:.1f}Z', (VF, '#7a1c0e')[n % 2])
    m += p(cadre(x0-90, y0-62, x1-x0+180, 20), '#0b0608')
    m += p('M936 1000V700H964V1000Z', '#0b0608')+p('M890 1000H1010V1300H890Z', '#0b0608')+p('M878 716L912 566H988L1022 716Z', PA)+p('M980 566H988L1022 716H1000Z', '#f7c9ba')          # la lampe de chevet
    return PI.plan15(t, boule=False, avant=m+lit()+(clip(cadre(300, 880, 170, 360*rampe(35.2, 35.7, t)), ceinture_lit(t)) if couple and t > 35.2 else '')+julia13(t), **kw)
K15 = WW/1080*.955
def EMB15(): return f'translate({WX+WW/2-540*K15:.2f} {WY+WH/2-660*K15:.2f}) scale({K15:.5f})'


# ------------------------------------------------------------ le montage
def dessin(t):
    if t < 16.95: return L1.dessin(t)
    if t < 23.62:                                               # 7 et 8 : l'écran balaie la chambre sans le voir ; le cahier s'ouvre, la page vient à nous
        import regard as RG; return RG.passage(t)
    if t < 27.3: return page9(t)
    if t < 30.27: q = rampe(30.14, 30.26, t); return plan10(t)+(g('', scene11(t), round(q, 3)) if q > 0 else '')+(passants(t, 29.65) if t > 29.2 else '')
    if t < 33.21:                                               # 11 et 12
        s = scene11(t); s = s
        return s+(passants(t, 29.65) if t < 31.4 else '')
    if t < 34.16:                                               # 13 : le rouge du mot est le ciel d'une fenêtre ; on recule, Julia est devant
        k = trap(33.21, 33.98, t, .34)*.95+.05*rampe(33.6, 34.16, t); Z = zoom(7.4, 1, k); q = (1-1/Z)/(1-1/7.4); return g(f'translate(540 680) scale({Z:.4f}) translate({-mix(540, 454, q):.2f} {-mix(680, 340, q):.2f})', chambre15(t))
    if t < 36.5:                                                # 13 → 14 : le même recul nous sort par la fenêtre, une boutique est dessous ; puis on remonte et on entre
        b = 1-douce(34.16, 35.12, t) if t < 35.2 else douce(35.2, 36.5, t); Z = zoom(1, 1/K15, b); s = boutique(t, g(EMB15(), fin(chambre15(t), Z*K15, .35)))
        e = (Z-1)/(1/K15-1); q = 1-(1-e)/Z; return g(f'translate(540 680) scale({Z:.4f}) translate({-mix(540, WX+WW/2, q):.2f} {-mix(720, WY+WH/2+20*K15, q):.2f})', s)
    k = rampe(36.5, 38.4, t); return g(f'translate(540 640) scale({1+.05*k:.4f}) translate(-540 -640)', chambre15(t))


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(dessin, OUT, 17.8, 38.4, motifs=MOT, instants=A or None)
