"""Livre 06, plans 3 à 13. Temps absolu provisoire (durées du script), à recaler sur la voix.
PYTHONPATH=outils python3 livres/06-celine-voyage-au-bout-de-la-nuit/affiche/lot1.py [instants…]"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from pilotes import *
from affiche import _f
GR = '#2a2730'; GC = '#453f4b'; GS_ = '#6d6670'                                      # terres de nuit


# ------------------------------------------------------------ 3 : sur le bord de la tasse, seul à contresens
def plan3(t):
    k = douce(3.5, 4.35, t); Z = zoom(.88, 6.4, k)*(1+.012*(t-3.5)); yr = mix(622, 905, k)
    s = fond(BM)+p('M-10 -10H1100V1400H-10Z', BF, op=.55)
    q34 = OPT.get('3', 0); s += el(mix(540, 500, q34), mix(mix(372, 610, k), 690, q34), mix(mix(170, 455, k), 440, q34), mix(mix(170, 455, k), 440, q34), CR)
    for x, y, w in ((60, 300, 330), (1010, 480, 340), (190, 700, 240)):
        X = x+34*(t-3.5)+(1500 if x > 540 else -1500)*q34**2; s += g(f'translate(0 {80*(1-k):.0f})', p(f'M{X-w:.0f} {y}Q{X-w*.5:.0f} {y-40} {X:.0f} {y-22}Q{X+w*.6:.0f} {y-46} {X+w:.0f} {y}Q{X:.0f} {y+18} {X-w:.0f} {y}Z', BF, op=k))
    q = douce(3.5, 4.1, t); s += g(f'translate({-216*q:.0f} {430*q+900*q34:.0f}) scale({1+.4*q:.3f})', immeubles())
    f = lambda q: g(f'translate(540 {yr+RY*Z+760*q34**2:.2f}) scale({Z:.4f})', q)
    if k < .6:
        tb = el(0, 352, 640, 226, NO)+el(0, 334, 640, 226, BL)+el(0, 334, 606, 208, 'none', BM, 5)+g('translate(70 0)', el(0, 330, 372, 92, BF))+el(0, 312, 372, 92, OM)+el(0, 304, 372, 92, CR)+el(0, 304, 318, 74, 'none', BL, 7)+el(30, 312, 176, 42, OM)
        s += f(tb)
    import pilotes
    v = pilotes.gens; pilotes.gens = lambda *a: ''; s += f(tasse(t, 1-k)); pilotes.gens = v
    # la colonne se resserre sur lui
    bx = mix(3, -15, rampe(3.75, 4.4, t))+mix(0, 13, rampe(4.65, 5.1, t)); sens = 1 if t < 3.72 or t > 4.72 else -1
    yb = lambda X: -RY*math.sqrt(max(0, 1-(X/RX)**2))*.955
    G = ''; dt = max(0, t-3.6)
    for n in (5, 4, 3, 2, 1):
        for sg in (-1, 1):
            d = max(39+(n-1)*17, 75*n-50*dt) if t > 3.6 else 75*n; X = sg*d+3; vise = sort(4.3+.05*n, 4.62+.05*n, t); e = .33*.86
            mar = 75*n-d; bouge = d > 39+(n-1)*17+.1; y = yb(X)
            G += g(f'translate({X:.2f} {y:.2f}) scale({e*(-sg if t > 3.66 else 1):.4f} {e:.4f}) rotate({1.2*S(2.1*t+n*1.3):.2f})', soldat(mar/e*.9+17, fige=None if bouge else .28, arme=vise*(1+.02*S(6*t+n)), lame='#7d8a97'))
    G += g(f'translate({bx:.2f} {yb(bx):.2f}) scale({.33*.86*sens:.4f} {.33*.86:.4f}) rotate({2.5*S(17*t)*rampe(4.6, 4.8, t):.2f})', soldat(bx*3.4, bardamu='uni', arme=None, fige=None if t < 5.1 else .35))
    s += f(G)
    if k < .4: s += f(gens(t, k, True))
    y = 700*sort(3.5, 3.95, t)
    if t < 3.95: s += g(f'translate({158-y:.1f} 1066)', poing(BN, '#0a1a2c'))+g(f'translate({930+y:.1f} 1066) scale(-1 1)', poing(NO, '#38303a'))+g(f'translate(0 {-300*sort(3.5, 3.95, t):.1f})', store(t))
    return s


# ------------------------------------------------------------ 4 : la cuillère tourne à l'envers, le jour revient
def plan4(t):
    u = t-5.8; j = rampe(6.6, 8.7, t); an = -2*PI*(1.75*u/3.5+.09*S(1.8*u))-.5; q4 = sort(5.8, 6.3, t); ta = teinte(teinte(BM, BF, .55+.45*q4), BL, j); s = fond(ta); q5 = sort(5.95, 6.45, t)
    for i in range(-3, 7): s += tr(f'M{-200+i*190} -20L{180+i*190} 1400', teinte(ta, teinte(BN, BM, j), q4), 6)
    cx, cy = 500, 690; oa = mix(.55, 2.75, j); L = mix(330, 150, S(PI*min(1, j)))                                # l'ombre recule comme celle d'un cadran
    om = teinte(BN, BM, j)
    L *= q4; ox, oy = L*C(oa), L*S(oa); s += tr(f'M{cx} {cy}L{cx+ox:.0f} {cy+oy:.0f}', om, 878)
    s += el(cx, cy, 440, 440, teinte(CR, '#cfd6d8', q4*(1-j)))+el(cx, cy, 398, 398, 'none', BL, 9*q4)+el(cx, cy, 360, 360, 'none', BL, 4*q4)
    s += clip(rond(cx, cy, 440), tr(f'M{cx} {cy}L{cx+ox*.42:.0f} {cy+oy*.42:.0f}', OM, 610, q5))
    blanc = teinte('#d5d8d6', CR, j)
    s += f'<g transform="translate({cx} {cy}) scale({max(.001, q4):.4f}) translate({-cx} {-cy})">'
    s += tr(f'M{cx+250} {cy+120}L{cx+424} {cy+204}', OM, 78)+tr(f'M{cx+250} {cy+110}L{cx+420} {cy+192}', blanc, 64)
    s += el(cx, cy, 306, 306, blanc)+el(cx, cy, 268, 268, OM)+el(cx, cy, 256, 256, NO)
    R = mix(250, 26, rampe(6.0, 9.15, t)); vr = mix(1.35, .25, rampe(6.0, 9.2, t))                              # la crème se réenroule jusqu'à la goutte
    for b in range(3):
        a0 = an*1.0+b*2*PI/3; G, Dt = [], []
        for i in range(41):
            q = i/40; r = R*q; a = a0-vr*2*PI*q; w = (30*(1-q)**.7+5)*min(1, R/90)*(.75+.25*S(q*9+t)); G.append((cx+(r+w)*C(a), cy+(r+w)*S(a))); Dt.append((cx+max(0, r-w)*C(a), cy+max(0, r-w)*S(a)))
        s += clip(rond(cx, cy, 256), p(poly(G+Dt[::-1]), CR))
    s += el(cx, cy, 24, 24, CR)+'</g>'
    px, py = cx+150*C(an), cy+150*S(an); s += clip(rond(cx, cy, 256), ''.join(tr('M'+'L'.join(f'{cx+rr*C(an+w):.1f} {cy+rr*S(an+w):.1f}' for w in [.25+i*.09 for i in range(n)]), BM, 6, q5) for rr, n in ((150, 14), (190, 9), (112, 8))))
    dq = 1500*(1-q5); s += f'<g transform="translate({dq:.0f} {-1.05*dq:.0f})">' ; ma = math.atan2(py-(-260), px-1240); qx, qy = px-1300*C(ma), py-1300*S(ma)                                    # le manche vient du coin, il pivote avec la main
    s += tr(f'M{px+34:.0f} {py+46:.0f}L{qx+90:.0f} {qy+110:.0f}', '#0f0d10', 30, .35)
    nx, ny = -S(ma), C(ma); pt = lambda l, w: (px-l*C(ma)+nx*w, py-l*S(ma)+ny*w)
    s += p(poly([pt(-20, 15), pt(300, 11), pt(620, 24), pt(1300, 44), pt(1300, -44), pt(620, -24), pt(300, -11), pt(-20, -15)]), '#dfe3e2')+p(poly([pt(-20, 15), pt(300, 11), pt(620, 24), pt(1300, 44), pt(1300, 6), pt(-20, 3)]), '#9fb0bb')
    s += g(f'translate({px:.1f} {py:.1f}) rotate({math.degrees(ma):.1f})', p('M-26 -20C10 -52 62 -34 66 0C62 34 10 52 -26 20Z', NO, op=.8)+p('M-26 -16C4 -30 30 -24 34 -8L-26 2Z', '#dfe3e2', op=.9))
    s += '</g>'
    for x, y, a in ((905, 1175, 12), (820, 1240, -20)): s += g(f'translate({x+700*(1-q5):.0f} {y}) rotate({a})', p('M-34 -20H50V48H-34Z', om)+p('M-42 -30H42V34H-42Z', blanc)+p('M-42 14H42V34H-42Z', OM))
    return s


# ------------------------------------------------------------ 5 : la planche d'anatomie
def squelette(sal):
    """Hauteur 900, origine au milieu du bassin ; sal : 0 bras le long du corps, 1 salut militaire."""
    o = lambda d, w: tr(d, CR, w)
    def os_(a, b, w):                                              # un os long : fût et deux têtes
        return tr(f'M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}', CR, w)+''.join(el(f'{x:.1f}', f'{y:.1f}', w*.78, w*.70, CR) for x, y in (a, b))
    s = ''.join(p(f'M{-15+i*.2} {y}h{30-i*.4}l4 7l-4 7h{-30+i*.4}l-4 -7Z', CR) for i, y in enumerate(range(-412, -60, 21)))
    for i, (y, w, h) in enumerate(((-372, 74, 26), (-342, 96, 34), (-312, 110, 40), (-281, 118, 44), (-250, 120, 46), (-219, 114, 44), (-188, 100, 34))):   # côtes
        for sg in (-1, 1): s += o(f'M{sg*14} {y}C{sg*w*.8:.0f} {y-26} {sg*w*1.12:.0f} {y+4} {sg*w} {y+h*.6:.0f}C{sg*w*.86:.0f} {y+h*1.35:.0f} {sg*44} {y+h*1.25:.0f} {sg*22} {y+h*.8:.0f}', 11)
    s += p('M-13 -386H13L16 -250L0 -214L-16 -250Z', CR)+o('M-20 -398Q-80 -414 -136 -392M20 -398Q80 -414 136 -392', 14)
    s += p('M-20 -66C-60 -104 -118 -84 -112 -28C-106 6 -72 18 -52 44Q-30 62 -14 44L0 30L14 44Q30 62 52 44C72 18 106 6 112 -28C118 -84 60 -104 20 -66Z', CR)+el(-46, 12, 17, 21, BN)+el(46, 12, 17, 21, BN)+p('M-13 -58H13L0 14Z', BM)
    for sg in (-1, 1):
        s += os_((sg*84, 2), (sg*62, 212), 23)+el(sg*62, 224, 21, 18, CR)+os_((sg*58, 246), (sg*52, 428), 19)+o(f'M{sg*76} 254L{sg*68} 420', 8)+p(f'M{sg*42} 432H{sg*70}L{sg*112} 462H{sg*40}Z', CR)
    def bras(sg, c, m):
        e = (sg*136, -384); r = os_(e, c, 19); d = math.hypot(m[0]-c[0], m[1]-c[1]); vx, vy = (m[0]-c[0])/d, (m[1]-c[1])/d; nx, ny = -vy, vx
        r += tr(f'M{c[0]+nx*7:.1f} {c[1]+ny*7:.1f}L{m[0]+nx*7:.1f} {m[1]+ny*7:.1f}M{c[0]-nx*7:.1f} {c[1]-ny*7:.1f}L{m[0]-nx*7:.1f} {m[1]-ny*7:.1f}', CR, 9)+el(f'{m[0]+vx*12:.1f}', f'{m[1]+vy*12:.1f}', 15, 15, CR)
        for k in (-1.5, -.5, .5, 1.5):
            a = (m[0]+vx*18+nx*k*8, m[1]+vy*18+ny*k*8); b = (a[0]+vx*(56-5*abs(k))+nx*k*3, a[1]+vy*(56-5*abs(k))+ny*k*3); r += tr(f'M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}', CR, 7)
        return r
    s += bras(-1, (-160, -210), (-152, -48))
    a1 = math.radians(mix(97, -30, sal)); a2 = math.radians(mix(88, -160, sal)); c = (136+168*C(a1), -384+176*S(a1)); m = (c[0]+162*C(a2), c[1]+162*S(a2))
    cr = p('M-62 -520C-74 -604 -40 -640 0 -640C40 -640 74 -604 62 -520C60 -500 46 -500 42 -484L38 -452Q0 -434 -38 -452L-42 -484C-46 -500 -60 -500 -62 -520Z', CR)
    cr += p('M-44 -540C-40 -566 -12 -562 -10 -540C-12 -512 -40 -512 -44 -540ZM44 -540C40 -566 12 -562 10 -540C12 -512 40 -512 44 -540ZM0 -520L11 -496H-11Z', BN)+tr('M-28 -474H28', BN, 5)+tr('M-18 -484V-462M-6 -486V-460M6 -486V-460M18 -484V-462', BN, 4)
    return s+g(f'rotate({mix(0, -4, sal):.1f} 0 -430)', cr)+bras(1, c, m)


def plan5(t):
    u = t-9.3; ou = sort(9.3, 9.95, t)*(1-rampe(10.98, 11.26, t)); bas = mix(120, 1140, ou)+(8*math.exp(-6*(t-9.95))*S(26*(t-9.95)) if t > 9.95 else 0)
    s = fond(BL)+p('M-10 -10H420L-10 760Z', '#5b95c9')+p('M-10 1130H1100V1400H-10Z', BF)+p('M-10 1130H1100V1146H-10Z', BN)
    for y in (300, 560, 820): s += tr(f'M-10 {y}H1100', BM, 5)
    s += '<!--mur-->'
    mur = s; s = ''; s += p(f'M262 96H886V{bas+26:.0f}H262Z', BM)
    pl = f'M230 80H850V{bas:.0f}H230Z'; s += p(pl, CR)
    dess = p('M254 104H826V1112H254Z', BN)+g('translate(540 720) scale(.86)', squelette(rampe(10.25, 10.62, t)*(1+.012*S(9*t))))
    for x0, y0, x1, y1 in ((470, 500, 300, 470), (600, 930, 770, 960), (485, 690, 300, 720)): dess += tr(f'M{x0} {y0}L{x1} {y1}', '#6f8fae', 4)+tr(f'M{x1-22} {y1-16}h46M{x1-22} {y1-2}h30', '#6f8fae', 5)
    s += clip(pl, dess)
    s += p('M206 58H874V96H206Z', NO)+el(206, 77, 17, 19, NO)+el(874, 77, 17, 19, NO)+p(f'M210 {bas-16:.0f}H870V{bas+18:.0f}H210Z', NO)+p(f'M210 {bas-16:.0f}H870V{bas-8:.0f}H210Z', GC)+el(540, f'{bas+46:.0f}', 13, 13, 'none', RO, 7)+tr(f'M540 {bas+18:.0f}V{bas+34:.0f}', RO, 6)
    pla = s; s = mur+('' if '5' in OPT else pla)
    if OPT.get('5') == 'seul': return pla
    # au mur : bocaux sur une étagère, tableau noir ; devant : la chaire, livres, microscope, crâne
    s = s.replace('<!--mur-->', p('M-10 640H190V654H-10Z', '#6b4a38')+p('M-10 654H190V664H-10Z', '#4a3228')+''.join(p(f'M{x} 640v-{h}q0 -10 10 -10h{w-20}q10 0 10 10v{h}Z', '#9dbdd2')+p(f'M{x+5} 640v-{h*.62:.0f}h{w-10}v{h*.62:.0f}Z', c)+p(f'M{x+6} {640-h-24}h{w-12}v16h-{w-12}Z', NO)+p(f'M{x+w*.25:.0f} {640-h*.42:.0f}h{w*.5:.0f}v18h-{w*.5:.0f}Z', CR)+el(x+w*.5, f'{640-h*.74+4*S(1.6*t+x):.0f}', w*.2, w*.26, '#e6d3b5') for x, w, h, c in ((6, 52, 84, '#5b95c9'), (68, 44, 62, '#a8606a'), (122, 58, 98, '#5b95c9')))
        + p('M904 300H1100V640H904Z', '#6b4a38')+p('M918 314H1100V626H918Z', '#1f2b2a')+tr('M940 360q30 -26 60 0t60 0M940 410h110M940 440h84M950 560q20 -70 60 -70t50 70M980 520h60', '#cfd8d2', 5)+p('M904 640H1100V654H904Z', '#4a3228')+p('M960 632h34v9h-34Z', CR))
    s += p('M610 1190H1100V1214H610Z', '#8a5f45')+p('M610 1208H1100V1218H610Z', '#4a3228')+p('M634 1218H1100V1400H634Z', '#6b4a38')+''.join(tr(f'M{x} 1240h120v150h-120Z', '#4a3228', 6) for x in (660, 806, 952))
    s += p('M912 1190V1166H1064V1190Z', RF)+p('M922 1166V1144H1052V1166Z', CR)+p('M922 1150H1052V1156H922Z', OM)+p('M906 1144V1122H1040V1144Z', BF)+p('M930 1122H944V1144H930Z', '#d9b765' if False else OM)
    s += p('M676 1190H772V1178H746Q770 1150 752 1118L738 1128Q748 1152 730 1170H676Z', NO)+g('rotate(-24 730 1120)', p('M718 1070H742V1140H718Z', '#2b2730')+p('M722 1048H738V1070H722ZM714 1096H746V1106H714Z', GS_)+p('M724 1140H736V1156H724Z', GS_))+p('M690 1156H740V1162H690Z', GS_)
    s += g('translate(842 1190)', p('M-38 -30C-46 -78 -18 -92 6 -92C36 -92 50 -66 42 -40Q40 -28 30 -26L28 -4H-14L-18 -20Z', CR)+p('M20 -44q-2 -18 14 -16q8 8 2 20q-10 6 -16 -4ZM40 -34l4 10h-8Z', NO)+tr('M2 -14H28M8 -20v14M16 -20v14M24 -20v14', NO, 3)+p('M-38 -30C-46 -78 -18 -92 -4 -92Q-30 -60 -14 -4L-18 -20Z', OM))
    s += el(212, 1296, 92, 15, BN)+g(f'translate(206 1296) scale({1.42+.012*u:.3f})', bardamu_dos(t))
    return s


# ------------------------------------------------------------ 6 à 8 : la place Clichy, de jour
def place(dx=0, pal=('#8fb2cd', '#a9c5d8'), ciel=CR, y0=900, ks=1.):
    s = fond(ciel); r = random.Random(23); x = -120+dx
    for i in range(9):
        w, h = r.choice((160, 190, 210)), r.choice((330, 400, 460, 370))*ks; c = pal[i % 2]; y = y0-h
        s += p(f'M{x} {y0+60}V{y:.0f}L{x+20} {y-56:.0f}H{x+w-20}L{x+w} {y:.0f}V{y0+60}Z', c)+p(f'M{x+w*.3:.0f} {y-50:.0f}v-44h26v44Z', c)+tr(f'M{x} {y:.0f}H{x+w}', CR, 5)
        for a in range(3):
            for b in range(int(h//92)): s += p(f'M{x+20+a*(w-40)/3:.0f} {y+26+b*88:.0f}h{(w-40)/3-14:.0f}v50h-{(w-40)/3-14:.0f}Z', teinte(c, BL, .55))
        x += w-3
    return s


def assis(col, omb, t, geste, chapeau=False):
    """Assis de profil, tourné vers la droite, 150 de haut ; origine au sol sous l'assise. Le bras tient la cigarette."""
    s = tr('M-34 0L-26 -62L-40 -128M22 0L18 -62M-30 -62H22', NO, 6)
    s += tr('M-12 -70L38 -70L42 -8', omb, 22)+p('M32 -10H54L66 0H31Z', NO)+tr('M-12 -72L34 -74L32 -8', NO if chapeau else BF, 22)+p('M22 -10H44L56 0H21Z', NO)
    b = p('M-28 -64C-34 -100 -30 -130 -10 -136Q10 -136 14 -118C18 -98 14 -80 14 -62Z', col)+p('M-8 -138H8V-128L0 -122Z', CR)
    b += el(2, -152, 12.5, 14.5, PEAU)
    if chapeau: b += p('M-10 -158Q-14 -146 -8 -142L-4 -156Z', NO)+p('M-22 -160H26V-155H-22Z', CR)+p('M-11 -178H15V-160H-11Z', CR)+p('M-11 -168H15V-160H-11Z', RO)+p('M8 -146h11l-2 4h-9Z', NO)
    else: b += p('M-12 -146Q-14 -166 -8 -170L-6 -176L-1 -171L4 -177L7 -170L13 -172L13 -160Q2 -164 -4 -154L-6 -142Z', NO)
    c = (24, -98-10*geste); m = (50+4*geste, -120-26*geste)
    b += tr(f'M-4 -118L{c[0]} {c[1]:.1f}L{m[0]:.1f} {m[1]:.1f}', omb, 13)+el(f'{m[0]+3:.1f}', f'{m[1]-3:.1f}', 7, 7, PEAU)+tr(f'M{m[0]+5:.1f} {m[1]-6:.1f}l9 -7', CR, 4)
    return s+g(f'rotate({3*geste:.1f} 0 -62)', b)


def nuee(cx, cy, k, t, col, omb, sg, ox, oy):
    """Fumée : un filet qui part de la cigarette et gonfle en une énorme masse qui pousse l'autre."""
    s = ''; n = 90
    for i in range(n):
        f = i/(n-1); q = min(1, k*1.5-f*.5)
        if q <= 0: continue
        x = mix(ox, cx-sg*170, f**1.4)+18*S(f*8-3*t)*f; y = mix(oy, cy+150, f**.8); r = (4+46*f**2)*q; s += el(f'{x:.1f}', f'{y:.1f}', f'{r:.1f}', f'{r:.1f}', col)
    b = ''; h = ''; rr = random.Random(5 if sg > 0 else 8)
    for i in range(15):
        a = rr.uniform(0, 2*PI); d = rr.random()**.5; r = rr.uniform(78, 128)*k*(1+.05*S(3*t+i)); x = cx-sg*110+d*215*C(a)*k; y = cy+d*150*S(a)*k+7*S(2*t+i*2)
        b += el(f'{x:.1f}', f'{y:.1f}', f'{r:.1f}', f'{r*.92:.1f}', col); h += el(f'{x-12:.1f}', f'{y+26:.1f}', f'{r*.86:.1f}', f'{r*.66:.1f}', omb)
    return s, b


def cafe(t, der, gestes, x0=0):
    """La façade du café ; der : store déroulé de 0 à 1."""
    s = p('M150 830H930V1160H150Z', BN)+p('M150 1150H930V1162H150Z', NO)
    for i in range(4): s += p(f'M{186+i*184} 900h150v210h-150Z', '#f3d9a8' if False else CR)+tr(f'M{261+i*184} 900v210M{186+i*184} 960h150', BN, 7)
    h = mix(6, 150, der); n = 10; w = 860/n
    for i in range(n):
        x = 110+i*w; X = 150+i*78; c = RO if i % 2 == 0 else CR; y = 806+h; f = 26*der*(1+.12*S(4*t+i))
        s += p(f'M{X:.0f} 800H{X+78:.0f}L{x+w:.0f} {y:.0f}H{x:.0f}Z', c)+p(f'M{x:.1f} {y:.1f}H{x+w:.1f}v{f*.4:.1f}Q{x+w/2:.1f} {y+f*2:.1f} {x:.1f} {y+f*.4:.1f}Z', RF if i % 2 == 0 else OM)
    return s+p('M130 782H950V812H130Z', NO)


def plan6(t):
    u = t-11.4; z = 1+.035*u; s = place(dx=-8*u)
    s += p('M-10 940H1100V1400H-10Z', OM)+p('M-10 1160H1100V1400H-10Z', '#e6d9bb')+cafe(t, sort(11.56, 12.05, t), None)
    ga = .5+.5*S(5.2*t); gb = .5-.5*S(5.2*t+.5)
    s += el(545, 1276, 250, 15, OM)
    s += g('translate(400 1274) scale(1.18)', tr('M-34 0L-26 -62L-40 -128M22 0L18 -62M-30 -62H22', NO, 6) if '6' in OPT else assis(BL, BM, t, ga))+g('translate(690 1274) scale(-1.18 1.18)', assis(NO, '#3a333c', t, gb, True))
    s += tr('M545 1272V1186', NO, 9)+el(545, 1184, 62, 11, NO)+el(545, 1181, 60, 9, CR)+p('M534 1160h22l-4 18h-14Z', CR, BL, 3)
    k = sort(11.85, 12.95, t)*(1-rampe(13.7, 14.25, t)); po = 42*S(3.4*(t-12.2))*rampe(12.4, 12.9, t); fr = 540+po
    f1, b1 = nuee(fr-150, 430, k, t, BL, BM, 1, 484, 1112); f2, b2 = nuee(fr+150, 430, k, t, RO, RF, -1, 606, 1112)
    s += f1+f2
    s += g(f'translate(540 430) scale({z:.3f}) translate(-540 -430)', b1+b2)
    return s


def caisse(x, y, r, t, coup, rot=0, nu=0.):
    """La grosse caisse, de face et à plat : le même rond de papier que la lune du plan 9. Le bord suit la taille ; nu : 1 = il ne reste que le rond."""
    v = sum(amorti(t-c, 1, 9*r/372, 40) for c in coup); b = (10+.054*r)*(1-nu); s = el(x, y, r+b, r+b, RO) if b > .3 else ''
    if b > 1.5:
        for i in range(16):
            a = 2*PI*i/16+rot; s += tr(f'M{x+(r+.13*b)*C(a):.1f} {y+(r+.13*b)*S(a):.1f}L{x+(r+.9*b)*C(a+.1):.1f} {y+(r+.9*b)*S(a+.1):.1f}L{x+(r+.13*b)*C(a+.2):.1f} {y+(r+.13*b)*S(a+.2):.1f}', CR, .23*b)
    s += el(x, y, r, r, CR); om = teinte(OM, CR, nu); w = .35+.65*r/372
    for c in coup:
        q = (t-c)/.5
        if 0 < q < 1: s += el(x, y, f'{r*q:.1f}', f'{r*q:.1f}', 'none', om, (12*(1-q)+2)*w)
    return s+el(x, y, f'{r*.93+4*v:.1f}', f'{r*.93+4*v:.1f}', 'none', om, 5*w)


C7 = (14.12, 14.58, 15.04)
def xc7(t): return -700+736*(t-13.3)                                # la grosse caisse roule d'un bord à l'autre, sans à-coup


def plan7(t):
    """Même place, même terrasse qu'au 6 : la fanfare passe devant ; quand elle est passée, sa chaise est vide."""
    x = xc7(t); sa = sum(amorti(t-c, 11, 8, 34) for c in C7)
    if x > 400: OPT['6'] = 1
    s = g(f'translate(0 {-abs(sa):.1f})', plan6(t)); OPT.pop('6', None); r = random.Random(2); n7 = rampe(13.8, 14.3, t)
    for i in range(34):
        X = r.uniform(-60, 1140)+40*S(1.4*t+i); Y = r.uniform(-1300, -30)+520*(t-13.75); s += g(f'translate({X:.0f} {Y:.0f}) rotate({200*t+i*40:.0f})', p('M-9 -5H9V5H-9Z', r.choice((RO, BL, BL, RO))))
    s += el(x+20, 1322, 420, 20, '#b7a680')
    if '7' not in OPT: s += caisse(x, 686, 372, t, C7, .5*(t-14))
    s += p(f'M{x-470:.0f} 1092H{x+490:.0f}V1116H{x-470:.0f}Z', NO)
    for i in range(9): X = x-420+i*105; s += g(f'translate({X:.1f} 1322) scale(2.02)', soldat((X+900)/2.02+i*9, arme=None))
    return s+g(f'translate({x+640:.1f} 1322) scale(2.02)', soldat((x+900)/2.02, drapeau=True)+g('translate(21 -166)', etoffe(t)))

def soldat_dos(a, bardamu=False):
    """De dos, il marche vers le fond ; a : phase. 100 de haut."""
    s = ''; m = 1.6*abs(S(a)); pt = BF if bardamu else RO
    for sg in (-1, 1): l = max(0, sg*S(a)); s += tr(f'M{sg*7} -44V{-6-15*l:.1f}', pt if l < .5 else (BN if bardamu else RF), 12-2*l)+p(f'M{sg*7-7} {-4-15*l:.1f}h14v{5}h-14Z', NO)
    b = p('M-9 -82Q-19 -80 -20 -68L-22 -36H22L20 -68Q19 -80 9 -82Z', BL if bardamu else NO)+tr('M-20 -70L-24 -46M20 -70L24 -46', BM if bardamu else GR, 7)
    b += el(0, -90, 8.5, 9.5, NO)
    if bardamu: b += p('M-8 -86Q-12 -100 -5 -102L-3 -105L0 -102L4 -105L6 -102Q12 -99 8 -86Z', NO)+p('M-6 -86H6V-80H-6Z', PEAU)+p('M-9 -82H9V-78H-9Z', CR)+el(-9, -91, 2.6, 4, PEAU)+el(9, -91, 2.6, 4, PEAUO)
    else: b += p('M-14 -72H14V-44H-14Z', '#5a4a48')+p('M-17 -80H17V-71H-17Z', OM)+p('M-10 -91L-9 -103Q0 -106 9 -103L10 -91Z', RO)+tr('M12 -50L19 -126', NO, 4)+tr('M19 -126L21 -142', CR, 3)
    return s+g(f'translate(0 {-m:.1f}) rotate({2.4*S(a):.1f})', b)


# capitales gravées : Cinzel Bold (licence OFL), converties en tracés ; hauteur de capitale 700
CAPIT = {'C': ('M722 292 731 120Q709 83 672 53Q635 23 580 4Q525 -14 450 -14Q328 -13 236 30Q145 74 95 155Q45 236 45 351Q45 463 94 544Q143 626 234 670Q326 714 453 714Q533 714 596 698Q660 682 703 659L704 488H695Q668 587 607 630Q546 672 464 672Q384 672 327 633Q270 594 239 523Q208 452 208 353Q208 254 238 182Q267 110 322 70Q376 30 450 28Q527 28 580 53Q633 78 666 136Q698 194 714 292Z', 780), 'A': ('M354 720 656 60Q671 36 690 25Q714 10 737 10H745V0H427V10H436Q456 10 471 26Q486 43 474 73L425 196H190L138 69Q132 52 136 39Q141 25 153 18Q165 10 177 10H186V0H-28V10H-19Q4 10 29 25Q48 36 62 60L296 589Q299 595 306 612Q314 628 322 649Q331 670 338 690Q345 709 345 720ZM208 238H408L310 484Z', 717), 'S': ('M277 714Q297 714 326 712Q356 710 388 707Q399 705 409 704H476L475 692Q475 692 475 692L463 557H453Q453 609 414 640Q376 672 312 672Q254 672 218 644Q183 616 181 576Q180 546 200 524Q220 502 251 483L442 359Q488 333 512 291Q535 249 532 193Q527 95 457 40Q387 -14 267 -14Q223 -14 182 -6Q140 1 108 14Q76 28 57 47Q49 69 50 100Q51 131 60 163Q68 195 81 216H90Q86 165 108 122Q131 78 174 52Q218 27 278 28Q344 29 380 62Q416 94 416 140Q416 171 398 196Q379 221 337 244L162 360Q109 390 85 437Q61 484 66 539Q71 591 97 630Q123 670 168 692Q214 714 277 714Z', 578), 'E': ('M606 205 560 0H42V10H55Q81 10 100 28Q118 47 119 73V627Q118 653 100 672Q81 690 55 690H42V700H423Q445 700 470 703Q494 706 515 710Q536 714 545 718V543H535V555Q535 601 508 629Q484 653 447 657H269V366H401Q438 367 462 392Q486 416 486 453V460H496V230H486V238Q486 275 462 299Q438 323 401 324H269V43H400Q450 43 488 62Q526 82 553 118Q580 155 596 205Z', 632), 'R': ('M122 73V627Q121 653 102 672Q84 690 58 690H45V700H388Q433 700 476 690Q519 680 552 658Q586 636 606 600Q626 564 626 511Q626 469 608 428Q591 386 555 356Q519 327 462 321Q494 311 520 285Q547 259 564 233Q565 231 576 215Q586 199 602 176Q617 152 634 128Q651 104 665 86Q687 59 705 42Q723 26 743 18Q763 11 789 10V0H691Q637 0 593 10Q549 19 515 42Q481 65 456 104Q448 116 438 134Q429 153 419 174Q409 195 400 214Q390 234 383 250Q376 266 373 275Q360 307 342 323Q325 339 305 342V352H336Q363 352 388 363Q414 374 434 399Q454 424 462 468Q464 477 466 489Q467 501 466 516Q463 588 430 622Q397 655 348 656Q334 657 318 656Q301 656 288 656H272V73Q272 47 291 28Q310 10 336 10H348V0H45V10H58Q84 10 102 28Q121 47 122 73Z', 747), 'N': ('M108 715 613 234V629Q612 655 594 672Q577 690 551 690H532V700H835V690H817Q792 690 774 672Q756 655 755 629V114Q755 77 758 48Q761 18 764 2L767 -14H758L252 467L253 71Q253 46 271 28Q289 10 314 10H333V0H30V10H49Q74 10 92 28Q110 46 110 71V590Q110 646 104 681L98 715Z', 865), 'M': ('M780 714H789L875 68Q881 42 900 27Q921 10 947 10H963V0H663V9H678Q695 9 706 22Q717 36 717 52V55L678 414L491 90L481 73Q471 55 462 30Q452 5 452 -20H442L185 412L146 55V52Q146 36 158 22Q169 9 185 9H200V0H-9V10H7Q34 10 55 27Q73 40 78 64L163 714H172L483 204Z', 953), 'D': ('M405 700Q523 700 609 658Q695 615 742 536Q788 458 788 350Q788 242 742 164Q695 85 609 42Q523 0 405 0H42V10H55Q81 10 100 28Q118 47 119 73V627Q119 653 100 672Q81 690 55 690H43L42 700ZM269 658V42H393Q465 42 517 80Q569 117 597 186Q625 255 625 350Q625 445 597 514Q569 583 517 620Q465 658 393 658Z', 828), 'I': ('M119 73V627Q118 653 100 672Q81 690 55 690H42V700H346V690H333Q307 690 288 672Q270 653 269 627V73Q270 47 288 28Q307 10 333 10H346V0H42V10H55Q81 10 100 28Q118 47 119 73Z', 387)}
def grave(txt, cx, y, h, c, esp=.12, ombre=None):
    """Texte centré en cx, base en y, capitales de hauteur h ; É accepté."""
    k = h/700; L = [(q, *CAPIT['E' if q == 'É' else q]) for q in txt]; e = esp*1000; tot = sum(w+e for _, _, w in L)-e; x = -tot/2; s = ''
    for q, d, w in L: s += f'<path d="{d}" transform="translate({x:.0f} 0)"/>'+(f'<path d="M{x+w*.42:.0f} 760l90 170h130l-90 -170Z"/>' if q == 'É' else ''); x += w+e
    f = lambda c, dy: f'<g fill="{c}" transform="translate({cx} {y+dy}) scale({k:.4f} {-k:.4f})">{s}</g>'
    return (f(ombre, h*.055) if ombre else '')+f(c, 0)



def _arc(n=14):                                                       # le demi-cintre du porche : distance au gond, hauteur
    o = []
    for i in range(n+1): q = .5*i/n; o.append((250*(1-q)**3+750*(1-q)**2*q+2490*(1-q)*q*q+830*q**3-250, 560-930*q*(1-q)))
    return o
ARC8 = _arc()
CLOUS = [(sg, r_, y) for y in (400, 462, 592, 664, 736, 808, 880, 1052, 1100) for r_ in (29, 87, 145, 203, 261) for sg in (-1, 1) if y > float(np.interp(r_, [a for a, _ in ARC8], [b for _, b in ARC8]))+34]
def ferme8(t):
    """L'angle des vantaux, en radians : 90° = ouverts, rabattus contre les murs du passage. Lourds : ils partent lentement, claquent, tremblent un peu."""
    q = _f(15.72, 16.60, t); a = 90*(1-q*q*(1.7-.7*q)); w = t-16.60
    return math.radians(a+(2.6*abs(S(26*w))*math.exp(-11*w) if w > 0 else 0))


def vantaux(t, m=0.):
    """Les deux battants, sur leurs gonds, en perspective. m : la porte fermée se fond en ciel de nuit (ferrures et lignes prennent sa couleur) ; les clous sont dessinés à part."""
    ph = ferme8(t); c, z_ = C(ph), S(ph); face = teinte('#0f2338', BF, c**.7); s = ''
    def P(sg, r_, y, ep=0): d = r_*z_-ep*c; x = -290+r_*c+ep*z_; k = 900/(900+d); return 540+sg*x*k, 770+(y-770)*k
    for sg in (1, -1):
        q = lambda *A: poly([P(sg, a, b) for a, b in A]); L = teinte('#10263f', BF, m); fe = teinte('#0c1626', BF, m)
        s += p(q((0, 1130), *ARC8, (290, 1130)), face)
        for r_ in (58, 116, 174, 232): yh = float(np.interp(r_, [a for a, _ in ARC8], [b for _, b in ARC8])); s += p(q((r_-3, yh), (r_+3, yh), (r_+3, 1130), (r_-3, 1130)), L)
        for y in (527, 972): s += p(q((0, y-20), (246, y-13), (268, y), (246, y+13), (0, y+20)), fe)+p(q((0, y-20), (246, y-13), (246, y-9), (0, y-14)), teinte(BM, BF, m))
        s += p(q((284, 330), (290, 330), (290, 1130), (284, 1130)), L)                          # l'arête où ils se rejoignent
        a, b = P(sg, 262, 790); s += el(f'{a:.1f}', f'{b:.1f}', f'{13*max(.15, c):.1f}', 15, 'none', teinte('#8d8894', BF, m), 5)
        s += p(q((0, 1130), (0, 500), (-1, 500), (-1, 1130)), L)
    return s
def clou8(sg, r_, y, t): ph = ferme8(t); k = 900/(900+r_*S(ph)); return 540+sg*(-290+r_*C(ph))*k, 770+(y-770)*k, max(.2, C(ph))


def plan8(t):
    u = t-15.4; nu = 0; T = lambda c: teinte(c, NO, nu)
    z = 1+.10*u; A = 'M250 1130V560C250 250 830 250 830 560V1130Z'
    s = fond(T('#8fb2cd'))+p('M-10 -10H1100V1130H-10Z', T(BM))
    for j in range(14):                                                                        # grand mur de pierre
        s += tr(f'M-10 {60+j*82}H1100', T(BF), 5)+''.join(tr(f'M{x+(j % 2)*90} {60+j*82}v82', T(BF), 5) for x in range(-20, 1100, 180))
    s += p('M190 1130V560C190 170 890 170 890 560V1130Z', T(OM))+p('M540 268v-62', 'none', T(BF), 6)
    ded = p('M200 200H900V1140H200Z', NO)+p('M430 1140L520 760H560L650 1140Z', GR)
    q = _f(15.4, 16.6, t); r7 = mix(128, 66, q); yc = mix(640, 560, q); tb8 = '' if '8' in OPT else caisse(540, yc, r7, t, (15.5, 15.96), .4*u)
    for i in range(5, -1, -1):
        d = i*.55+1.1*u+.5; k = 2.5/(1+d*.62); y = 770+420/(1+d*.75); ded += ''.join(g(f'translate({540+sg*k*46:.0f} {y:.0f}) scale({k:.3f})', soldat_dos(9*t+i*1.3)) for sg in (-1, 1))
    s += clip(A, ded+'<!--bardamu-->')
    s += p('M-10 1130H1100V1400H-10Z', T('#e6d9bb'))+p('M250 1130H830L1010 1400H70Z', T(OM))
    s += '<!--facade-->'; yb = mix(1392, 1118, sort(15.4, 16.2, t)); kb = mix(4.0, 2.35, sort(15.4, 16.2, t)); b = g(f'translate(540 {yb:.0f}) scale({kb:.3f})', soldat_dos(15*t, True))
    qb = _f(16.0, 16.5, t)
    s += clip(A, vantaux(t)+''.join(el(f'{x:.1f}', f'{y:.1f}', f'{6*k:.1f}', 6, '#8d8894') for x, y, k in (clou8(*e, t) for e in CLOUS)))
    if t < 16.0: s += b
    else: s = s.replace('<!--bardamu-->', g(f'translate(540 {mix(1118, 990, qb):.1f}) scale({mix(2.35, 1.6, qb):.3f})', soldat_dos(15*t, True)))
    # la façade : inscription, drapeau, lanternes, fenêtres grillagées, guérites et factionnaires
    dv = p('M196 176H884V270H196Z', T(OM))+p('M182 160H898V180H182ZM188 266H892V284H188Z', T(CR))+p('M182 176H898V182H182ZM188 280H892V286H188Z', T('#b7a680'))+p('M214 188H866V260H214Z', T('#e9dcc0'))+tr('M222 196H858V252H222Z', T('#b7a680'), 3)+grave('CASERNE', 540, 246, 44, T('#2b2730'), .20, T('#fff8e8'))
    for x in (70, 1010): dv += p(f'M{x-46} 330h92v150h-92Z', T(BN))+p(f'M{x-60} 480h120v16h-120ZM{x-56} 312h112v18h-112Z', T(OM))+''.join(tr(f'M{x-30+q*20} 330v150', T(GS_), 6) for q in range(4))+tr(f'M{x-46} 405h92', T(GS_), 6)
    dv += tr('M540 162V20', T(NO), 11)+el(540, 18, 11, 11, T(OM)); L = 250
    for q, c in enumerate((BL, CR, RO)): P1 = [(540+(q*L/3+z*L/21), 34+12*S(7*t-(q*L/3+z*L/21)/34)*(q*7+z)/21) for z in range(8)]; dv += p(poly(P1+[(a, b+128) for a, b in P1[::-1]]), T(c))
    for x in (160, 920): dv += tr(f'M{x} 560v40', T(NO), 8)+p(f'M{x-26} 600h52l-10 66h-32Z', T('#fff1cf'))+p(f'M{x-32} 600L{x} 572L{x+32} 600ZM{x-18} 666h36v9h-36Z', T(NO))+el(x, 636, 92, 92, T('#fff1cf'), op=.13*(1-nu))
    for sg in (-1, 1):
        x = 540+sg*438; dv += p(f'M{x-92} 1172V800L{x} 716L{x+92} 800V1172Z', T(CR))+clip(f'M{x-92} 1172V800L{x} 716L{x+92} 800V1172Z', ''.join(p(f'M{x-92} {760+q*132}l184 -92v44l-184 92Z', T(BL))+p(f'M{x-92} {826+q*132}l184 -92v44l-184 92Z', T(RO)) for q in range(5)))+p(f'M{x-52} 1172V880Q{x} 812 {x+52} 880V1172Z', T(NO))+p(f'M{x-108} 806L{x} 706L{x+108} 806L{x+92} 812L{x} 728L{x-92} 812Z', T(NO))
        fa = g(f'translate({x+sg*-4} 1186) scale({-sg*2.75} 2.75)', soldat(0, fige=1.35, coul='#2b2730')); dv += el(x, 1188, 86, 11, T(OM))+(re.sub(r'#[0-9a-f]{6}', lambda m: T(m[0]), fa) if nu > 0 else fa)
    for a in range(5):                                                                            # pavés, dans la fuite
        y = 1150+a*a*9+a*22; dv += ''.join(tr(f'M{540+(q-7)*(78+a*15)+(a % 2)*40:.0f} {y}q{26+5*a} -9 {52+9*a} 0', T('#c9b88f'), 5) for q in range(15))
    dv += p('M514 214h52l-9 74h-34Z', T(CR), T(OM), 5) if False else ''
    s = s.replace('<!--facade-->', dv) if '<!--facade-->' in s else s
    s += tb8                                                                                    # le portail se ferme derrière le rond : il reste, et ce sera la lune
    return g(f'translate(540 640) scale({z:.3f}) translate(-540 -640)', s)


# ------------------------------------------------------------ 9 : la caisse est devenue la lune
def peuplier(x, y, h, t, c=NO):
    b = 5*S(1.5*t+x*.02); w = h*.115
    return tr(f'M{x} {y}V{y-h*.3:.0f}', c, max(4, h*.025))+p(f'M{x} {y-h*.12:.0f}C{x-w*1.2:.0f} {y-h*.2:.0f} {x-w+b*.5:.0f} {y-h*.75:.0f} {x+b:.0f} {y-h:.0f}C{x+w+b*.5:.0f} {y-h*.7:.0f} {x+w*1.2:.0f} {y-h*.2:.0f} {x} {y-h*.12:.0f}Z', c)


def touffe(x, y, h, n, t, g_, c=('#2f2b36', '#4a4452')):
    """Une touffe d'herbe : des brins pleins, en éventail, pris dans la terre ; ceux de devant accrochent la lune."""
    r = random.Random(g_); s = ''; v = 3.5*S(1.7*t+x*.012)
    for i in range(n):
        e = (i+.5)/n*2-1; e += r.uniform(-.12, .12); l = h*r.uniform(.6, 1)*(1-.35*abs(e)); bx = x+e*h*.26; px, py = bx+e*l*.62+v*l/h, y-l; w = h*.045+1.6
        s += p(f'M{bx-w:.1f} {y+3:.1f}Q{bx+e*l*.12-w*.6:.1f} {y-l*.6:.1f} {px:.1f} {py:.1f}Q{bx+e*l*.12+w*.9:.1f} {y-l*.5:.1f} {bx+w:.1f} {y+3:.1f}Z', c[i % 2])
    return s+el(x, y+3, h*.36, h*.07, '#17151b')


def corbeau9(t):
    """Posé sur le poteau, de profil ; origine : ses pattes."""
    h = 4*S(1.3*t); q = 3*S(2.1*t)
    return tr('M-5 1L-6 -13M5 1L6 -13', '#0d0c0f', 3.4)+g(f'rotate({q*.4:.1f})', p('M-26 -22L-70 -4L-64 -14L-74 -13L-30 -38Z', '#0d0c0f')+p('M-36 -24Q-28 -50 2 -52Q26 -52 26 -34Q22 -12 -4 -11Q-26 -11 -36 -24Z', '#0d0c0f')+p('M-44 -14Q-30 -44 0 -42Q10 -34 -4 -24Q-22 -14 -44 -14Z', '#2b3a4c')
        + g(f'rotate({h:.1f} 16 -46)', p('M4 -44Q6 -70 26 -70Q42 -68 41 -56Q40 -40 22 -36Z', '#0d0c0f')+p('M38 -63Q54 -61 64 -53Q50 -51 38 -52Z', '#3a333c')+p('M10 -58Q14 -70 27 -70Q36 -69 39 -64Q26 -67 10 -58Z', '#2b3a4c')+el(30, -60, 2.7, 2.7, CR)))


def devant9(t):
    """Le bas de la plaine : labours, chemin de boue à deux ornières qui part vers la colonne, flaque sous la lune, borne, clôture et corbeau."""
    s = ''.join(p(f'M{540+(x-540)*.52:.0f} 902L{x-13:.0f} 1060H{x+13:.0f}Z', '#132a42') for x in range(-560, 1700, 118))                       # labours, vers l'horizon
    s += p('M-10 1046Q90 1020 210 1030T470 1018T760 1032T1100 1008V1400H-10Z', '#17151b')
    s += tr('M-10 1046Q90 1020 210 1030T470 1018T760 1032T1100 1008', '#3a4a5c', 6)                                                                       # la lune sur la crête
    # le chemin : large devant, étroit au loin
    s += p('M150 1400C300 1290 420 1210 560 1140C640 1100 700 1070 716 1032L764 1033C780 1080 790 1130 800 1180C818 1260 850 1330 900 1400Z', '#2a2730')
    s += p('M250 1400C390 1290 500 1212 610 1142C670 1102 712 1068 724 1033L731 1033C724 1074 690 1112 640 1150C548 1222 452 1300 356 1400Z', '#0f0d11')+p('M660 1400C676 1300 700 1210 726 1140C742 1100 750 1066 750 1033L756 1033C762 1070 762 1106 754 1146C744 1216 750 1310 770 1400Z', '#0f0d11')
    s += tr('M356 1400C452 1300 548 1222 640 1150C690 1112 724 1074 731 1034', '#4a4452', 5)+tr('M770 1400C750 1310 744 1216 754 1146C762 1106 762 1070 756 1034', '#4a4452', 5)
    for x, y, w in ((560, 1340, 30), (620, 1286, 22), (520, 1384, 26), (666, 1226, 16), (596, 1240, 14), (700, 1170, 10)): s += p(f'M{x-w} {y}Q{x-w*.6:.0f} {y-w*.5:.0f} {x} {y-w*.42:.0f}T{x+w} {y}Q{x} {y+w*.28:.0f} {x-w} {y}Z', '#3a343f')      # mottes
    # la flaque, dans l'ornière de gauche ; la lune s'y brise
    F = 'M318 1262C326 1240 372 1244 412 1234C446 1226 470 1212 520 1214C566 1216 574 1228 612 1230C650 1233 668 1246 652 1262C638 1276 600 1272 578 1284C548 1300 500 1296 462 1294C426 1292 408 1300 372 1290C344 1284 312 1280 318 1262Z'
    s += g('translate(0 7)', p(F, '#4a4452'))+p(F, '#1f4c78')+clip(F, p('M300 1200H680V1240Q560 1250 480 1246T300 1262Z', '#163a5e')+''.join(p(f'M{x-w+q:.1f} {y}Q{x-w*.3+q:.1f} {y-h} {x+w+q:.1f} {y-1}Q{x+w*.2+q:.1f} {y+h} {x-w+q:.1f} {y}Z', CR) for i, (x, y, w, h) in enumerate(((530, 1226, 34, 5), (512, 1239, 66, 6), (536, 1252, 48, 6), (506, 1265, 78, 7), (532, 1278, 40, 5), (506, 1289, 22, 3))) for q in (5*S(2.2*t+i*1.3),)))
    # la borne : ronde, coiffée de rouge, enfoncée dans l'herbe
    s += el(196, 1296, 86, 12, '#0d0c0f')+g('rotate(-3 184 1290)', p('M124 1296V1184Q126 1160 150 1152Q184 1143 218 1152Q242 1160 244 1184V1296Z', '#cdbd9b')+p('M208 1150Q242 1158 244 1184V1296H212V1184Q212 1162 208 1150Z', '#8a7a5e')+p('M124 1212V1184Q126 1160 150 1152Q184 1143 218 1152Q242 1160 244 1184V1212Z', RO)+p('M208 1150Q242 1158 244 1184V1212H212V1184Q212 1162 208 1150Z', RF)
        + tr('M130 1186Q132 1164 152 1157Q182 1149 204 1154', '#e0675f', 5)+tr('M144 1236H194M144 1254H182', '#8a7a5e', 6)+p('M124 1264L140 1272L132 1284L142 1296H124Z', '#a89878'))
    # la clôture : trois poteaux, une lisse entière, une lisse cassée qui pend
    bois = lambda x, y, h, a_: g(f'translate({x} {y}) rotate({a_})', p(f'M-12 4L-11 {-h}L-3 {-h-13}L11 {-h+3}L12 4Z', '#3b343d')+p(f'M3 4L2 {-h-8}L11 {-h+3}L12 4Z', '#211e26')+tr(f'M-10 {-h+4}V-6', '#6d6670', 3.6)+tr(f'M-3 {-h*.75:.0f}Q-1 {-h*.5:.0f} -4 {-h*.3:.0f}', '#211e26', 3))
    s += p('M872 1200L1100 1176V1194L872 1219Z', '#3b343d')+tr('M872 1201L1100 1177', '#6d6670', 3.6)+p('M880 1254L972 1246L996 1252L978 1258L990 1266L880 1274Z', '#3b343d')+tr('M880 1255L972 1247', '#6d6670', 3.6)+p('M1062 1240L1100 1236V1254L1050 1259L1062 1250L1052 1246Z', '#3b343d')
    s += p('M984 1262L1018 1316L1002 1324L972 1274Z', '#332d36')
    s += bois(880, 1302, 146, -2)+bois(1034, 1296, 142, 5)+''.join(el(x, y, 3.2, 3.2, '#8a8391') for x, y in ((880, 1210), (882, 1264), (1036, 1194)))
    s += g('translate(872 1147)', corbeau9(t))
    for x, y, h, n, k in ((40, 1066, 34, 6, 1), (118, 1062, 26, 5, 2), (300, 1062, 30, 6, 3), (396, 1052, 22, 5, 4), (610, 1052, 22, 5, 5), (850, 1062, 28, 6, 6), (980, 1050, 30, 6, 7), (60, 1150, 48, 8, 8), (300, 1158, 44, 7, 9), (930, 1128, 40, 7, 10),
                          (140, 1310, 62, 9, 11), (236, 1312, 54, 8, 12), (30, 1290, 70, 9, 13), (842, 1318, 56, 8, 14), (912, 1322, 66, 9, 15), (1046, 1318, 64, 9, 16), (86, 1372, 84, 10, 17), (980, 1384, 86, 10, 18)): s += touffe(x, y, h, n, t, k)
    return s


def dep9(y, s): return g(f'translate(0 {y:.1f})', s)
ETOILES9 = 46
def etoiles9():
    q5 = random.Random(19); return [(q5.uniform(0, 1080), q5.uniform(30, 700), z) for z in [q5.choice((2.2, 2.8, 3.6)) for _ in range(ETOILES9)]]


def plan9(t):
    u = t-16.8; a = 1; o9 = OPT.get('9', 0); s = '' if o9 else fond(BF); k9 = douce(16.7, 17.75, t); k0 = douce(16.7, 17.75, 16.8); k9 = (k9-k0)/(1-k0); r9 = mix(75.2, 215, k9); y = mix(548.8, 470, k9)
    ct = 1-rampe(16.95, 17.45, t)
    s += '<!--ciel-->'+el(540, y, r9, r9, CR)+g(f'translate(540 {y:.1f}) scale({r9/215:.3f})', ''.join(el(x, v, a_, b_, teinte(CR, '#e9dfc6', 1-ct)) for x, v, a_, b_ in ((-40, -50, 40, 34), (70, 70, 58, 44), (-70, 90, 24, 20))))
    ciel9, s = s, ''
    m = rampe(17.2, 18.95, t)
    for x0, y0, w, h, v in ((-340, 430, 420, 90, 700), (1420, 560, 380, 70, -560)):
        X = x0+v*m*.75+26*u-(300 if v > 0 else -300)*(1-o9 if o9 else 0); s += p(f'M{X-w:.0f} {y0}C{X-w*.7:.0f} {y0-h} {X-w*.2:.0f} {y0-h*.4:.0f} {X:.0f} {y0-h*1.3:.0f}C{X+w*.4:.0f} {y0-h*1.5:.0f} {X+w*.6:.0f} {y0-h*.3:.0f} {X+w:.0f} {y0}C{X+w*.5:.0f} {y0+h*.5:.0f} {X-w*.5:.0f} {y0+h*.5:.0f} {X-w:.0f} {y0}Z', BN)
    ciel9 += s if o9 else ''; s = '' if o9 else s
    s += p('M-10 900Q300 872 560 890T1100 880V1400H-10Z', teinte(NO, '#0c1c2e', a))
    q5 = random.Random(19); ciel9 = ciel9.replace('<!--ciel-->', '' if o9 else ''.join(el(q5.uniform(0, 1080), q5.uniform(30, 700), z, z, teinte(NO, CR, a)) for z in [q5.choice((2.2, 2.8, 3.6)) for _ in range(46)]))
    vi = teinte(NO, '#0f2338', a); s += p('M420 900V812L446 790L472 812V780L486 690L500 780V806L540 782L584 806V900ZM600 900V842L632 818L664 842V900Z', vi)+tr('M486 692V664M476 674H496', vi, 5)+''.join(p(f'M{x} {y}h12v16h-12Z', teinte(NO, '#ffeec4', a)) for x, y in ((452, 836), (556, 834), (628, 862)))      # un village au loin
    s += ''.join(peuplier(x, 896, h, t, teinte(NO, BN, a)) for x, h in ((60, 300), (128, 260), (190, 225), (244, 195), (290, 170), (820, 170), (874, 200), (940, 236), (1016, 280)))
    for i in range(9): X = 250+i*66+46*u; s += g(f'translate({X:.1f} {888+2*S(X/80):.1f}) scale(.98)', soldat(X/.98, bardamu='uni' if i == 0 else False, coul=NO))
    if o9: return ciel9+dep9(840*(1-o9), s)+dep9(900*(1-o9), devant9(t))
    s += devant9(t)
    if a < 1: s = re.sub(r'#[0-9a-f]{6}', lambda m_: teinte(NO, m_[0], a), s)                      # tout sort du noir ensemble
    return ciel9+s


# ------------------------------------------------------------ 10 : l'arbre est trop maigre
TIRS = [(19.10, -1, 640), (19.42, 1, 760), (19.70, -1, 850), (19.94, 1, 560), (20.12, -1, 720), (20.30, 1, 900), (20.44, 1, 660), (20.58, -1, 600), (20.72, 1, 800), (20.84, -1, 900), (20.96, 1, 520), (21.06, -1, 770)]


def plan10(t):
    u = t-18.9; s = fond(BN)+p('M-10 560Q540 500 1100 560V1100H-10Z', BF)
    for sg, x0 in ((-1, 0), (1, 1080)):                                                        # deux horizons ennemis, sans personne à voir
        s += p(f'M{x0} 940V870'+''.join(f'L{x0-sg*(40+i*42)} {[846, 880, 852, 892, 874, 912, 930][i]}' for i in range(7))+f'L{x0-sg*330} 960H{x0}Z', NO)
    s += p('M-10 1000Q280 950 540 1052T1100 990V1400H-10Z', NO)+tr('M-10 1150Q420 1110 1100 1170M-10 1262Q500 1220 1100 1275', GR, 7)
    pen = sum(sg*-1*amorti(t-c-.05, 5, 6, 22) for c, sg, y in TIRS)
    # il passe d'un côté à l'autre du tronc
    cote = 0; pr = -1
    X = 17
    for c, v in ((19.34, -17), (19.62, 17), (19.86, -17), (20.06, 17), (20.24, -17), (20.5, 17), (20.66, -17), (20.9, 17)): X = mix(X, v, rampe(c, c+.11, t))
    ge = 1+.05*abs(X)/34
    corps = g(f'translate({540+X:.1f} 1082) scale({(-1 if X > 0 else 1)*3.7:.2f} {3.7*(.93+.03*S(23*t)):.3f})', soldat(0, bardamu='uni', arme=None, fige=.9+.25*abs(S(9*t))))
    arb = g(f'rotate({pen*.25:.2f} 540 1090)', p('M526 1096C534 900 524 700 535 480C538 330 532 160 540 -20H556C552 170 558 330 552 490C548 700 562 900 566 1096Q548 1084 526 1096Z', '#6a5a55')+p('M548 1090C552 900 546 700 552 480C556 330 550 160 554 -20H556C552 170 558 330 552 490C548 700 562 900 566 1096Z', NO)
              + tr('M538 420L430 300L396 210M446 316L380 316M548 330L650 200L664 120M628 230L708 214M540 560L470 500', '#6a5a55', 13))
    fe = ''; r = random.Random(12)
    for x, y in ((396, 206), (376, 316), (430, 296), (664, 116), (712, 212), (640, 200), (466, 496)):
        for _ in range(4): a = r.uniform(0, 360); fe += g(f'translate({x+r.uniform(-34, 34):.0f} {y+r.uniform(-30, 26):.0f}) rotate({a+9*S(3*t+a):.0f})', p('M0 0Q14 -15 32 0Q14 15 0 0Z', BL))
    if '10' in OPT: i0 = arb.index('<path', 5); i0 = arb.index('<path', i0+5); arb = g(f'rotate({pen*.25:.2f} 540 1090)', tr('M538 420L430 300L396 210M446 316L380 316M548 330L650 200L664 120M628 230L708 214M540 560L470 500', '#6a5a55', 13))
    if OPT.get('10') == 'lui': return g('translate(540 1010) scale(1.24) translate(-545 -960)', el(546, 1090, 150, 14, '#0f0d10')+corps)
    if '10' in OPT: corps = ''
    s += (el(546, 1090, 150, 14, '#0f0d10') if corps else '')+corps+arb+g(f'rotate({pen*.25:.2f} 540 1090)', fe)
    for i, (c, sg, y) in enumerate(TIRS):                                                      # les tirs traversent
        q = (t-c)/.27
        if 0 < q < 1.5:
            x1 = 540-sg*620+sg*1240*q; L = 330; X0 = 0 if sg > 0 else 1080
            s += p(f'M{x1:.0f} {y+(q-.5)*24*sg:.0f}L{x1-sg*L:.0f} {y-7+(q-.7)*24*sg:.0f}v14Z', CR if i % 3 else RO)
        q = (t-c+.05)/.13
        if 0 < q < 1: X0 = 1080 if sg < 0 else 0; rr = 70*S(PI*q); s += p(poly([(X0+(rr if a % 2 else rr*.45)*C(a*PI/8), 878+(rr if a % 2 else rr*.45)*S(a*PI/8)) for a in range(16)]), RO)
        w = t-c-.1
        if 0 < w < 1.2: s += g(f'translate({540+sg*(60+150*w)*(1 if i % 2 else .5):.0f} {y+40*w+520*w*w:.0f}) rotate({500*w:.0f})', p('M0 0Q14 -15 32 0Q14 15 0 0Z', BL) if i % 2 else p('M-10 -4H12L6 6H-8Z', '#6a5a55'))
    s = g('translate(540 1010) scale(1.24) translate(-545 -960)', s)
    for y0, a, w, c in ((1195, 26, 9, GS_), (1290, 34, 12, '#8d8894')):                            # barbelés, tout devant
        P = [(x, y0+a*S(x/170+y0)+3*S(2*t+x/90)) for x in range(-20, 1110, 14)]; s += fil(P, c, w)
        for x, y in P[2::7]: s += tr(f'M{x-15} {y-19:.0f}L{x+13} {y+17:.0f}M{x+13} {y-19:.0f}L{x-15} {y+17:.0f}', c, w*.62)
    for x, a in ((150, -7), (905, 6)): s += g(f'translate({x} 1400) rotate({a})', p('M-17 0V-300L0 -326L17 -300V0Z', '#0f0d10')+p('M4 0V-318L17 -300V0Z', GC))
    return s


# ------------------------------------------------------------ 11 : le colonel
def kepi(x, y, k, a=0): return g(f'translate({x:.1f} {y:.1f}) rotate({a:.1f}) scale({k})', p('M-46 0L-40 -56Q4 -70 44 -56L48 0Q0 10 -46 0Z', RO)+p('M-45 -8L-43 -26Q2 -18 47 -26L48 -6Q0 6 -45 -8Z', CR)+p('M-40 -56Q4 -46 44 -56Q4 -70 -40 -56Z', RF)+p('M14 2L48 -6Q78 0 84 14Q48 8 14 10Z', NO))


def colonel(t):
    """De profil vers la droite, 520 de haut, origine aux talons."""
    s = p('M-38 -14C-40 -80 -46 -150 -44 -226H18C20 -150 6 -90 6 -14Z', RF)+p('M-26 -14C-22 -80 -36 -160 -34 -232H44C46 -150 24 -90 24 -14Z', RO)+tr('M8 -226C10 -150 0 -110 0 -70', NO, 7)
    s += p('M-42 -96C-42 -50 -40 -30 -40 0H42Q40 -16 14 -20C12 -50 12 -70 14 -96Z', NO)+p('M-26 -100C-24 -50 -24 -30 -24 0H62Q60 -18 30 -22C28 -50 32 -70 32 -100Z', '#0f0d10')
    s += p('M-20 -414C-50 -404 -60 -370 -58 -320L-50 -262L-64 -186Q-10 -172 58 -190L48 -262C58 -310 56 -360 44 -392Q30 -414 12 -416Z', NO)+tr('M-52 -262Q0 -250 50 -262', CR, 10)
    s += ''.join(el(f'{44+3*S(i)}', -376+i*27, 5, 5, CR) for i in range(4))+p('M-24 -424H20L22 -402Q0 -394 -26 -404Z', RO)
    s += p('M-26 -420C-34 -452 -30 -490 -2 -494C20 -494 32 -484 32 -466L42 -446L32 -442V-428Q26 -418 6 -418Z', PEAU)+p('M-26 -424C-36 -452 -32 -484 -14 -488L-8 -458L-14 -440Z', NO)+p('M20 -444Q40 -450 54 -434Q36 -432 22 -436Z', NO)
    s += kepi(2, -474, .78, 1)
    h = 2.2*S(1.7*t); v = 9*S(5*t)
    s += tr(f'M-14 -376L-6 -300L64 {-322+h:.1f}', GC, 30)+tr(f'M-14 -376L-6 -300L62 {-323+h:.1f}', NO, 25)
    s += g(f'translate(78 {-330+h:.1f}) rotate(-12)', p(f'M-6 -70L70 -84Q{84+v:.0f} -40 {76+v:.0f} 14L0 28Z', CR)+''.join(tr(f'M12 {-54+i*17}L{58+v*.3:.0f} {-62+i*17}', '#8d8fa0', 4) for i in range(4))+el(0, 0, 15, 14, CR, OM, 4))
    return s


def route11(q):
    """La route ; à q = 0, c'est encore le tronc de l'arbre du plan 10."""
    A = ((527.6, -205), (553.6, -205), (566, 1178), (516, 1178)); B = ((505, 806), (575, 806), (960, 1400), (120, 1400)); e = q; P = [(mix(a[0], b[0], e), mix(a[1], b[1], e)) for a, b in zip(A, B)]
    s = p(poly(P), teinte('#6a5a55', OM, e))
    return s+p(poly([P[0], (mix(P[0][0], P[1][0], .2), P[0][1]), (mix(P[3][0], P[2][0], .15), P[3][1]), P[3]]), teinte('#5a4a45', '#b7a680', e))+''.join(tr(f'M{mix(P[0][0], P[1][0], a):.0f} {P[0][1]+6:.0f}L{mix(P[3][0], P[2][0], b):.0f} {P[3][1]:.0f}', '#b7a680', 8, max(0, e*2-1)) for a, b in ((.62, .72), (.4, .38)) if e > .5)


def plan11(t):
    u = t-21.2; g0 = _f(22.35, 23.8, t)**2.4; s = fond(BF)
    for i, (x, y, w) in enumerate(((200, 250, 260), (860, 380, 300), (300, 520, 200))): X = x+20*u; s += p(f'M{X-w:.0f} {y}Q{X-w*.5:.0f} {y-34} {X:.0f} {y-18}Q{X+w*.6:.0f} {y-38} {X+w:.0f} {y}Q{X:.0f} {y+16} {X-w:.0f} {y}Z', BN)
    s += p('M-10 820Q540 790 1100 820V1400H-10Z', BN)
    for x, h, y in ((60, 520, 860), (232, 330, 838), (330, 220, 828), (1030, 480, 858), (862, 310, 838), (770, 210, 826)): s += peuplier(x, y, h, t, NO)
    s += route11(OPT.get('11', 1))
    z = 1.42*(1+.02*u)
    a11 = OPT.get('11', 1); s += p('M470 1196L-60 1290L-60 1330L560 1210Z', NO, op=.55*rampe(.6, 1, a11))
    if g0 > 0: s += el(540, f'{mix(1198, 1230, g0):.0f}', f'{mix(20, 1500, g0):.0f}', f'{mix(5, 900, g0**1.5):.0f}', '#0a1524')
    r = random.Random(31)
    for i in range(26):                                                                         # les balles passent, il ne lève pas la tête
        c = 21.15+i*.1; q = (t-c)/.24; sg = r.choice((-1, 1)); y = r.choice((r.uniform(300, 480), r.uniform(700, 1120), r.uniform(560, 700))); de = r.uniform(-30, 30); av = r.random() < .4
        if 0 < q < 1.4: x = 540+sg*(-760+1520*q); s += p(f'M{x:.0f} {y+de*q:.0f}L{x-sg*260:.0f} {y-5+de*(q-.17):.0f}v10Z', CR if i % 4 else RO)
    s += g(f'translate(530 {mix(812, 1200, a11**2):.1f}) scale({z*mix(.03, 1, a11**2):.4f})', colonel(t))
    return s


# ------------------------------------------------------------ 12 : BRAOUM
LET = {'B': 'M0 0H52Q84 4 82 32Q80 50 62 54Q92 60 90 94Q86 126 50 126H0ZM26 24V44H48Q58 42 57 34Q56 25 46 24ZM26 68V102H50Q64 100 63 85Q62 69 48 68Z', 'R': 'M0 0H54Q90 2 90 40Q90 68 66 76L96 126H64L40 80H28V126H0ZM28 24V56H50Q62 54 62 40Q61 25 48 24Z',
       'A': 'M34 0H66L104 126H74L68 100H34L26 126H-4ZM50 32L40 76H62Z', 'O': 'M52 -2Q104 -2 104 62Q104 128 52 128Q0 128 0 62Q0 -2 52 -2ZM52 26Q30 26 30 62Q30 100 52 100Q74 100 74 62Q74 26 52 26Z',
       'U': 'M0 0H29V76Q30 100 47 100Q65 100 65 76V0H94V78Q92 128 47 128Q2 128 0 78Z', 'M': 'M0 126V0H30L56 56L82 0H112V126H84V54L64 98H48L28 54V126Z'}


def eclat(cx, cy, r1, r2, n, g_, rot=0):
    q = random.Random(g_); return poly([(cx+(r1 if i % 2 else r2)*q.uniform(.78, 1.2)*C(2*PI*i/(2*n)+rot), cy+(r1 if i % 2 else r2)*q.uniform(.78, 1.2)*S(2*PI*i/(2*n)+rot)) for i in range(2*n)])


def plan12(t):
    u = t-23.8; e = sort(23.8, 24.12, t); tr_ = amorti(u, 22, 5, 60); s = fond(RO)
    s += p(eclat(540, 980, 1500*e+200, 620*e+100, 13, 3, .05*u), RF)+p(eclat(540, 1010, 980*e+90, 440*e+60, 12, 8, -.08*u), NO)+p(eclat(540, 1040, 560*e+50, 270*e+40, 11, 5, .12*u), CR)+p(eclat(540, 1070, 300*e, 150*e, 9, 6, -.2*u), RO)
    r = random.Random(4)
    for i in range(26):
        a = r.uniform(-PI, 0); d = (200+r.uniform(300, 1100)*sort(23.8, 24.7, t)); s += g(f'translate({540+d*C(a):.0f} {1040+d*S(a)+380*u*u:.0f}) rotate({r.uniform(-400, 400)*u:.0f}) scale({r.uniform(.7, 1.9):.2f})', p('M-16 -10L10 -16L18 6L-6 16Z', NO))
    x = 0; L = 'BRAOUM'; W_ = {'B': 100, 'R': 104, 'A': 108, 'O': 116, 'U': 106, 'M': 116}; tot = sum(W_[c] for c in L); K = 1.52
    for i, c in enumerate(L):
        d = i-2.5; en = sort(23.8+.015*i, 24.02+.015*i, t); q = random.Random(i*3+2); X = 540+(x+W_[c]/2-tot/2)*K*mix(.2, 1, en); Y = mix(980, 610+16*d*d*.9-22*(i % 2), en)
        G = f'translate({X+tr_*q.uniform(-1, 1):.1f} {Y+tr_*q.uniform(-1, 1):.1f}) rotate({d*4.5+q.uniform(-5, 5):.1f}) scale({K*mix(.2, 1.06, en)*(1+.05*u):.3f}) translate(-50 -63)'
        dd = LET[c]; s += g(G, f'<path d="{dd}" fill="{NO}" stroke="{NO}" stroke-width="20" stroke-linejoin="round" fill-rule="evenodd" transform="translate(4 6)"/><path d="{dd}" fill="{CR}" fill-rule="evenodd"/>'); x += W_[c]
    ky = 800-1700*u+1450*u*u; return s+kepi(560+130*u, ky, 1.9, 420*u)


# ------------------------------------------------------------ 13 : au fond du trou
def roule(t):
    """Assis en boule au fond du trou, en uniforme : capote, sac, pantalon et képi rouges. 200 de large, origine sous lui."""
    b = 2.0*S(31*t)+1.1*S(23*t+1)
    s = p('M-118 -8V-86Q-118 -98 -104 -98H-62V-8Z', '#5a4a48')+p('M-122 -112H-60V-90H-122Z', OM)+el(-122, -101, 9, 11, '#b7a680')+tr('M-104 -88V-10', '#453a38', 6)      # sac, couverture roulée
    s += p('M-78 0C-92 -46 -74 -104 -22 -112C20 -114 34 -84 32 -50L38 0Z', BL)+p('M-78 0C-92 -46 -74 -104 -44 -108Q-50 -50 -22 0Z', BM)
    s += tr('M-30 -14L40 -72L58 -8', RF, 29)+tr('M-22 -12L52 -76L72 -10', RO, 29)+p('M54 -18H84L108 -8V4H54Z', NO)+p('M38 -14H62L80 -6V4H38Z', '#0f0d10')
    s += g(f'translate({b*.5:.1f} {b*.35:.1f}) rotate(16 6 -118)', p('M-10 -112H18V-98H-10Z', PEAU)+el(8, -132, 27, 29, PEAU)+p('M-20 -128Q-22 -146 -14 -152H4L-4 -130L-10 -118Z', NO)+kepi(8, -148, .72, 0).replace(CR, RF))
    s += tr(f'M-26 -92L14 -58L{66+b*.4:.0f} -62', BF, 24)+el(f'{72+b*.4:.0f}', -63, 12, 11, PEAU)
    return s

ASSIS13 = (505, 800, .56)                                                                       # où il est assis au fond du trou, et sa taille
def homme13(t):
    from lot2 import lui_dos
    X, Y, K = ASSIS13; return el(X, Y+56, 142, 24, '#050405')+g(f'translate({X} {Y}) scale({K})', lui_dos(t-24.6, 0, 1, 1))


def plan13(t):
    u = t-24.6; z = 1.16-.07*u; cx, cy = 540, 660; s = fond('#3a333c')
    r = random.Random(14)
    for i in range(60): X, Y = r.uniform(-100, 1180), r.uniform(-60, 1420); s += tr(f'M{X:.0f} {Y:.0f}q26 -12 58 0', GR, 7)
    s += p(poly([(cx+(515+36*S(a*5)+22*S(a*11+1))*C(a), cy+(580+34*S(a*4+2)+20*S(a*9))*S(a)) for a in [2*PI*i/120 for i in range(120)]]), '#8a7a6a')
    for f, c in ((.90, GC), (.74, GR), (.55, '#1a1519'), (.36, '#0c0a0d')):
        s += p(poly([(cx+f*(500+30*S(a*5+f*3)+18*S(a*9))*C(a), cy+30*(1-f)+f*(560+28*S(a*4+2+f*4)+16*S(a*8))*S(a)) for a in [2*PI*i/120 for i in range(120)]]), c)
    for i in range(18): a = 2*PI*i/18+.1; s += tr(f'M{cx+250*C(a):.0f} {cy+30+290*S(a):.0f}L{cx+(395+20*S(i*7))*C(a+.03):.0f} {cy+10+(440+20*S(i*5))*S(a+.03):.0f}', '#5a525f' if C(a) < .2 else '#1a1519', 7)
    # autour et dedans : barbelés, roue brisée, planches, souches, douille, fusil, racines, cailloux
    r3 = random.Random(8)
    for i in range(46):
        a = r3.uniform(0, 2*PI); d = r3.uniform(.40, 1.0); X, Y = cx+490*d*C(a), cy+20+555*d*S(a); q = r3.uniform(6, 17); s += p(poly([(X+q*r3.uniform(.7, 1.1)*C(b*PI/3), Y+q*.72*r3.uniform(.7, 1.1)*S(b*PI/3)) for b in range(6)]), r3.choice(('#6b5f58', '#5a525f', '#2a2730')))
    for a, l in ((2.7, 90), (3.35, 70), (.35, 84), (5.6, 76), (1.9, 66)): X, Y = cx+452*C(a), cy+505*S(a); s += tr(f'M{X:.0f} {Y:.0f}q{-l*.5*C(a)+14:.0f} {-l*.3*S(a)+20:.0f} {-l*C(a):.0f} {-l*S(a):.0f}m{l*.4*C(a):.0f} {l*.4*S(a):.0f}q-16 10 -18 34', '#4a3b34', 7)
    s += g('translate(300 1010) rotate(-24)', el(6, 8, 96, 74, '#0f0d10', op=.6)+el(0, 0, 92, 70, 'none', '#7a5a45', 17)+''.join(tr(f'M0 0L{84*C(b*PI/5):.0f} {62*S(b*PI/5):.0f}', '#7a5a45', 9) for b in range(10) if b not in (2, 3))+el(0, 0, 21, 16, '#4a3228'))
    s += ''.join(g(f'translate({x} {y}) rotate({b})', p('M-76 -12H70L82 -3L68 3L80 12H-76Z', '#7a5a45')+p('M-76 4H72L80 12H-76Z', '#553d30')+el(-58, -2, 3.5, 3.5, NO)) for x, y, b in ((800, 960, 32), (846, 1000, -14), (258, 420, 58)))
    s += g('translate(716 1050) rotate(-38)', p('M-96 -7H20L62 -14L78 6L58 12L16 7H-96Z', '#7a5a45')+p('M-150 -5H-20V4H-150Z', GS_)+tr('M-2 8q6 12 18 0', GS_, 4))
    s += g('translate(806 352) rotate(28)', p('M-20 -52H20V44H-20Z', '#a8854a' if False else OM)+p('M4 -52H20V44H4Z', '#8f7f60')+p('M-25 40H25V52H-25Z', '#8f7f60')+el(0, -52, 20, 8, NO))
    for x, y, h in ((96, 250, 120), (986, 240, 150), (1010, 1190, 110)): s += p(f'M{x-26} {y}L{x-18} {y-h}L{x-6} {y-h+30}L{x+4} {y-h-18}L{x+14} {y-h+26}L{x+20} {y-h+8}L{x+28} {y}Z', '#5a4a48')+p(f'M{x+4} {y-h-18}L{x+14} {y-h+26}L{x+20} {y-h+8}L{x+28} {y}H{x+6}Z', '#3b3034')
    for y0, sg in ((70, 1), (1262, -1)):
        P = [(x, y0+22*S(x/120+y0)+2.5*S(1.8*t+x/80)) for x in range(-60, 1150, 16)]; s += fil(P, '#8d8894', 7)+''.join(tr(f'M{x-13} {y-15:.0f}L{x+11} {y+14:.0f}M{x+11} {y-15:.0f}L{x-13} {y+14:.0f}', '#8d8894', 5) for x, y in P[2::6])
    if OPT.get('13') == 'bord': return g(f'translate(540 720) scale({z:.3f}) translate(-540 -720)', s)
    s += homme13(t)
    # son képi à lui n'existe pas : celui du colonel retombe et dévale jusqu'à lui
    q = _f(24.6, 25.0, t); q2 = sort(25.0, 25.75, t)
    if t < 25.0: X, Y, a, k = mix(760, 830, q), mix(-140, 420, q*q), 300+260*q, mix(2.0, 1.15, q)
    else: X, Y, a, k = mix(830, 772, q2), mix(420, 818, q2)-34*abs(S(PI*q2*2.0))*(1-q2), 560+160*q2, mix(1.15, .74, q2)
    s += kepi(X, Y, k, a)
    q = random.Random(6); chu = OPT.get('13c', 0)
    if '13c' in OPT: s = ''
    for i in range(34):                                                                        # la terre et les cendres retombent
        x, y, v = q.uniform(0, 1080), q.uniform(-1300, 1300), q.uniform(170, 330); s += g(f'translate({x+16*S(2*t+i):.0f} {y+v*u+chu:.0f}) rotate({90*t+i*50:.0f})', p('M-7 -5L6 -7L8 5L-5 7Z', OM if i % 3 else RO))
    return g(f'translate(540 720) scale({z:.3f}) translate(-540 -720)', s)


PLANS = [(3.5, plan3), (5.8, plan4), (9.3, plan5), (11.4, plan6), (14.0, plan7), (15.4, plan8), (16.8, plan9), (18.9, plan10), (21.2, plan11), (23.8, plan12), (24.6, plan13)]
FIN = 26.5
def dessin(t):
    f = dessin_tasse
    for d, q in PLANS:
        if t >= d-1e-6: f = q
    return f(t)


if __name__ == '__main__':
    T = [float(a) for a in sys.argv[1:]]; rendre(dessin, 'out/celine-lot1', 3.5, FIN, instants=T or None)
