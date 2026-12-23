"""Livre 8 · plans 9 à 12 : on rampe vers le livre et la rose ; la sirène ; le livre seul ; le dortoir."""
from commun import *
from affiche import _f


def pouponniere(t):
    """Vue subjective, au ras du sol : c'est nous qui rampons. Les voisins ne sont que des têtes au bord du cadre."""
    peur = rampe(21.03, 21.22, t); u = t-18.43; ph = 2*PI*1.15*u; marche = 1-rampe(20.75, 21.05, t)
    av = mix(0, 1.75, _f(18.0, 20.95, t))-1.1*sort(21.08, 21.7, t); hor = 640-70*rampe(21.05, 21.4, t)*(1-rampe(22.0, 22.4, t)); f = 1000
    sol = lambda z: hor+560/z; y0 = sol(9); nuit = .72*peur; lueur = lambda c, d: teinte(c, d, peur)
    s = fond(NN); V = f'M96 {y0}V230Q540 -210 984 230V{y0}Z'
    s += p(V, VE)+clip(V, p(f'M96 {y0}V390Q540 50 984 390V{y0}Z', VC)+''.join(tr(f'M{x} -100V{y0}', BN, 15) for x in (250, 830))+tr('M90 250H990', BN, 15))+tr(V[:-1], BF, 34)+tr(V[:-1], BC, 8)
    for sg in (-1, 1): X = lambda x: 540+sg*x; s += p(poly([(X(446), y0+4), (X(446), 60), (X(640), -60), (X(640), 1400)]), BN)+p(poly([(X(474), y0+60), (X(474), -40), (X(520), -60), (X(520), y0+150)]), BF)+p(poly([(X(474), y0+60), (X(474), -40), (X(482), -60), (X(482), y0+70)]), BC)
    s += rect(-10, y0, 1100, 900, VN)+p(poly([(120, y0), (960, y0), (1700, 1400), (-620, 1400)]), VF)+p(poly([(300, y0), (780, y0), (1000, 1400), (80, 1400)]), VE)
    for i in range(-9, 10): s += tr(f'M{540+i*62:.0f} {y0:.0f}L{540+i*560:.0f} 1400', VN, 5)
    for i in range(18):
        z = .42+i*.62-(av % .62)
        if z > .3 and y0+4 < sol(z) < 1400: s += tr(f'M-10 {sol(z):.1f}H1090', VN, min(7, 6/z**.6))
    # le livre et la rose, qui grandissent
    zo = 4.35-av; e = 3.35/zo; tremble = 5*S(t*47)*peur*(1-rampe(21.6, 22.3, t)); refl = lambda x, y, k, d: mets(x, y, k, d, 0, -k*.42).replace('opacity="1"', 'opacity=".26"', 1)
    for x, z, k, d in ((-186, zo+.25, 1.06, livre_images()), (246, zo, 1.30, rose(8*S(t*1.7)+tremble, 330))): X, Y = 540+x*e+tremble, sol(z)+3; s += refl(X, Y, k*e, d)+mets(X, Y, k*e, d)
    s = noir(s, .56*peur, BN)
    # le haut-parleur, au mur ; il vibre quand il hurle
    h = 1+.05*S(t*60)*peur*(1-rampe(21.9, 22.3, t)); yy = mix(196, 262, rampe(21.02, 21.35, t))-(640-hor)*.2; gros = mix(1, 1.9, sort(21.02, 21.4, t))
    c = lambda a: teinte(a, NN, .15*peur)
    s += mets(108, yy, gros, tr('M-120 0H-40', NN, 16)+p('M-56 -26L-10 -38V38L-56 26Z', NN)+g(f'scale({h:.3f})', p(forme([(-14, -32), (40, -58), (84, -98, 1), (100, 0), (84, 98, 1), (40, 58), (-14, 32)]), c(VF))+p('M-14 -4Q40 -14 92 -20V20Q40 14 -14 4Z', c(VE))+el(86, 0, 28, 98, c(VE))+el(90, 0, 21, 82, VN)+el(94, 0, 11, 40, NN)))
    # les voisins : ils avancent du même pas que nous ; à la sirène ils rentrent la tête et reculent
    for x, y, k, d in ((880, 1010, 1.05, 1.1), (196, 1168, 1.72, 0)):
        b = abs(S(ph/2+d)); y += -26*k*b*marche+mix(0, 330*k, sort(21.12, 22.2, t)); s += mets(x+9*S(ph/2+d)*marche, y, k*(1-.05*peur), noir(tete_bebe(5*S(ph/2+d)*marche, 0), .45*peur))
    return g(f'translate(540 {680-13*abs(S(ph/2))*marche:.1f}) rotate({1.5*S(ph/2)*marche:.2f}) scale(1.05) translate(-540 -680)', s)


# ------------------------------------------------------------ 11 · un livre seul ; la rose perd ses pétales
PET = 'M-46 6C-40 -34 -6 -52 30 -40C54 -30 56 0 36 20C12 40 -30 40 -46 6Z'
def petale(k, tour, c=(PC, PF)): a = C(tour); return g(f'scale({k:.3f} {k*math.copysign(max(.16, abs(a)), a):.3f})', p(PET, c[0] if a > 0 else c[1])+tr('M-34 8Q0 -14 36 -12', PF if a > 0 else PN, 4))
def abandon(t):
    k = rampe(22.2, 24.5, t); s = fond(NN); z = mix(1, 1.10, k)
    s += p('M-10 -10H1100V900H-10Z', BN)+p('M640 -10H1100V900H900Z', NO)+p('M250 -10H520L900 960H60Z', BF)+p('M-10 860H1100V1400H-10Z', VN)+el(500, 1050, 500, 160, VF)+el(500, 1046, 372, 112, VE)
    for i in range(-6, 8): s += tr(f'M{520+i*120} 862L{520+i*330} 1400', NO, 4)
    for y in (930, 1030, 1180): s += tr(f'M-10 {y}H1100', NO, 4)
    # le grand livre, couché ouvert, ses pages se soulèvent
    v = 10*S(t*2.1)
    s += p('M150 1090L250 960L520 996L776 952L900 1078L532 1140Z', BN)+p('M170 1074L262 958L520 988L532 1122Z', PA)+p('M880 1064L768 950L520 988L532 1122Z', PC)+p('M532 1122L520 988L560 984L584 1114Z', PF)
    s += p(f'M532 1122L520 988Q{600+v:.0f} {900-v:.0f} {720+v:.0f} {912-v:.0f}Q{760+v:.0f} {990-v:.0f} {820+v:.0f} {1012-v:.0f}Q640 1010 532 1122Z', PA)+tr(f'M532 1122Q640 1010 {820+v:.0f} {1012-v:.0f}', PF, 5)
    s += p('M240 1040C262 1010 306 1012 326 1030L356 1016L348 1056L326 1044C300 1064 262 1062 240 1040Z', BL)+p('M614 1070L700 1056L742 1082L660 1096Z', VF)
    s += mets(880, 1004, 1.42, rose(6*S(t*1.4), 420), -4)
    r = random.Random(3)
    for i in range(5):                                         # des pétales tombés un à un ; le dernier est celui que l'on suit
        t0 = 21.95+i*.3; u = t-t0
        if u < 0: continue
        x0, y0, xs, ys = 760+i*30, 330+(i % 3)*40, (380, 930, 300, 800, 0)[i], (1150, 1160, 1220, 1235, 0)[i]
        if i < 4: q = min(1, u/1.25); s += mets(mix(x0, xs, q)+46*S(q*7+i)*(1-q), mix(y0, ys, q), .8, petale(1, mix(i, 2*PI, q)*1.0 if q < 1 else 0), 20*S(q*6+i)*(1-q))
    return g(f'translate(520 700) scale({z:.4f}) translate(-520 -700)', s)
def suivi(t):
    """Le pétale que l'on suit, jusqu'à l'oreiller."""
    a, b = 23.15, 24.95; q = _f(a, b, t)
    if t < a: return ''
    x = mix(800, oreiller(t)[0], q)+120*S(q*7.2)*(1-q); y = mix(370, oreiller(t)[1], q**.9); return mets(x, y, mix(.8, 1.12, q), petale(1, 6.6*PI*(1-q) if q < 1 else 0), 30*S(q*7)*(1-q)-8*q)


# ------------------------------------------------------------ 12 · le dortoir
def cam12(t): return Cam((0, 2.5, -.25+.13*(t-24.25)), 21, 0, f=1000, cy=600)
def oreiller(t): return cam12(t).pt((.72+.30, .78, 1.30))
def dortoir(t):
    u = t-24.25; av = .42*u; z0 = -av*.0; v = voix(t); cam = cam12(t); L = 3.1
    s = fond(NN)+cam.plat(-L-1, L+1, 0, .2, 40, NO)+cam.plat(-.5, .5, .004, .2, 40, BN)
    for sg in (-1, 1):
        s += cam.flanc(sg*L, 0, 6, .2, 40, BN if sg < 0 else '#0f2446')
        for i in range(12): z = 1.4+i*2.0; s += cam.flanc(sg*(L-.01), 1.6, 3.4, z, z+.9, NO)+cam.flanc(sg*(L-.02), 1.7, 3.3, z+.08, z+.82, BF)
    s += cam.cote(-L, L, 0, 6, 40, NN)
    for i in range(12, -1, -1):
        z = 1.55+i*2.0
        for sg in (1, -1):
            d = min(1, i/9); c = lambda a: teinte(a, NN, .42+.45*d); a, b = sorted((sg*.72, sg*(L-.1))); on = (.35+.65*v)*(1-.75*d); on = max(.25*(1-d), on)*rampe(24.5+i*.05, 24.9+i*.05, t)
            lu = lambda a_: teinte(a_, PC, on)
            # sommier, matelas, couverture ; la lueur est sous l'oreiller
            s += cam.cote(a, b, .12, .45, z-.42, c(VN))+cam.plat(a, b, .62, z-.42, z+.62, c(PA))+cam.cote(a, b, .45, .62, z-.42, c(PF))
            x1, x2 = (a+.72, b) if sg > 0 else (a, b-.72); xo = (a+.36) if sg > 0 else (b-.36); s += cam.plat(x1, x2, .66, z-.44, z+.64, c(BL))+cam.cote(x1, x2, .48, .66, z-.44, c(BF))+cam.plat(x1, x1+.14, .67, z-.44, z+.64, c(VC)) if sg > 0 else cam.plat(x1, x2, .66, z-.44, z+.64, c(BL))+cam.cote(x1, x2, .48, .66, z-.44, c(BF))+cam.plat(x2-.14, x2, .67, z-.44, z+.64, c(VC))
            E = lambda rx, rz, y, dx=0: [(xo+dx+rx*math.copysign(abs(C(q))**.6, C(q)), y, z+.08+rz*math.copysign(abs(S(q))**.6, S(q))) for q in np.linspace(0, 2*PI, 26, endpoint=False)]
            s += cam.face(E(.46, .56, .63), teinte(c(PA), VE, on*.9))+cam.face(E(.40, .49, .64), teinte(c(PA), VC, on))+cam.face(E(.33, .42, .66), lu(c(PF)))+cam.face(E(.315, .40, .74), teinte(c(BC), PC, .15+on*.6))
            tt = lambda rx, rz, dx, y: [(xo+sg*dx+rx*C(q), y, z+.06+rz*S(q)) for q in np.linspace(0, 2*PI, 22, endpoint=False)]
            s += cam.face(tt(.20, .19, .10, .80), c(PEAU))+cam.face(tt(.19, .20, -.02, .86), c(NO))+cam.face(tt(.05, .03, .12, .87), c(PEAUF))
    return s


def enfance(t):
    if t < 22.3: return pouponniere(t) if t < 22.12 else noir(pouponniere(t), rampe(22.12, 22.3, t))
    if t < 24.42: return noir(abandon(t), max(1-rampe(22.3, 22.6, t), rampe(24.0, 24.42, t)))+suivi(t)
    return noir(dortoir(t), 1-rampe(24.42, 24.85, t))+(suivi(t) if t < 24.95 else noir(mets(*oreiller(t), 1.12, petale(1, 0), -8), 0) if t < 27.6 else '')
