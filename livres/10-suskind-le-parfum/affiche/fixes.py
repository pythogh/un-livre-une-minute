"""Livre 10 · images fixes proposées pour les plans 26 à 35 (compositions refaites à la demande de l'artiste, 24 décembre 2026). À animer après son accord."""
from acte3 import *
from acte2 import paves as _pv, mur23, LANCES as _
from base import _al
import acte2 as A2
NU0, NU1, NU2 = '#1c070d', '#240a0f', '#33101a'
def anneaux(x, y, r, c, n=4, op=.10): return ''.join(el(x, y, r*(1+.32*i), r*(1+.32*i), c, op=op) for i in range(n, 0, -1))
def pave_plat(y0, hy, val, cx=540, gr=3, tons=(IVO, CREME, '#e9bfae', '#cf8d7b', '#a8584b', '#7a2f2a', '#54181c', '#33101a', '#1c070b'), joint='#12060a', y1=1400, u=74):
    """Le pavé vu à hauteur d'homme, en rangs vers l'horizon hy. val(x, y) → 0 clair … 1 sombre."""
    s = R(-20, y0, 1120, y1-y0, joint); r = random.Random(gr); d = 900*1.6/(y0-hy)
    while True:
        y = hy+1440/d; yb = hy+1440/max(.6, d-.20)
        if y > y1 or d < .75: break
        k = 900/d; x = cx-(int((cx+60)/(.30*k))+1)*.30*k-r.uniform(0, .3)*k
        while x < 1100:
            w = r.uniform(.22, .40)*k
            if x+w > -20: v = max(0, min(.999, val(x+w/2, (y+yb)/2)+r.uniform(-.09, .09))); e = lambda X: cx+(X-cx)*(yb-hy)/(y-hy); g_ = .012*k; h = yb-y; s += p(poly([(x+g_+w*.10, y+h*.05), (x+w-g_-w*.10, y+h*.05), (x+w-g_, y+h*.25), (e(x+w-g_), yb-h*.25), (e(x+w-g_-w*.08), yb-h*.07), (e(x+g_+w*.08), yb-h*.07), (e(x+g_), yb-h*.25), (x+g_, y+h*.25)]), tons[int(v*len(tons))])
            x += w
        d -= .20
    return s
def lum_astre(cx, y0, l0, l1): return lambda x, y: min(1, (abs(x-cx)/(l0+l1*(y-y0)))**1.4*.62+.04)
def ombre_sol(x, y, w, L, dx=0, ev=2.6, c='#1c070b', op=.88): return pg((x-w, y), (x+w, y), (x+dx+w*ev, y+L), (x+dx-w*ev, y+L), c=c, op=op)
def marche_p(x, y, h, cyc, sg=1, lum=None): e = h/138; F = lambda c: MA.figure(cyc, lambda q: homme(q, c), c, .84); return (g(f'translate({x+3*sg} {y-2}) scale({sg*e:.4f} {e:.4f})', F(lum)) if lum else '')+g(f'translate({x} {y}) scale({sg*e:.4f} {e:.4f})', F(NN))


# ------------------------------------------------------------ 26 : toujours vu du ciel. La foule s'ouvre ; il s'en va, seul, sur le chemin clair
def f26(t=62.2):
    z = .92; cx, cy = 540, 760; s = R(0, 0, 1080, 1360, '#c98a7b'); r = random.Random(4)
    for j in range(24):                                                        # le pavé de la place
        for i in range(-1, 19): x = i*62+(31 if j % 2 else 0)-20; y = j*58-10; s += p(cale([(x, y), (x+57, y), (x+57, y+53), (x, y+53)], 3, i*9+j), (CREME, IVO, '#efcabb', '#e6b3a2')[r.choice((0, 0, 1, 2, 2, 3))])
    ax = lambda y: 540+70*S((y-760)/420.)*(1 if y < 760 else .5); B = []
    for R0, a, k, e, f in RONDE:
        X, Y = cx+R0*z*C(a), cy+R0*z*S(a); g_ = 128 if Y < cy else max(92, 128-.10*(Y-cy)); d = X-ax(Y); sg = 1 if d >= 0 else -1
        if R0 < 150: continue
        X = ax(Y)+sg*(g_+abs(d)*(1-g_/1150)) if abs(d) < 1150 else X
        if -60 < X < 1140 and -70 < Y < 1430: B.append((X, Y, k, e, math.degrees(math.atan2(Y-(cy-120), X-ax(Y)))))
    s += ''.join(p(f'M{X-30*z:.1f} {Y+4:.1f}L{X-10*z:.1f} {Y+58*z:.1f}H{X+36*z:.1f}L{X+34*z:.1f} {Y:.1f}Z', '#7a2f2a', op=.50) for X, Y, *_ in B)+''.join(mets(X, Y, z, tete_haut(k, ENCH[e]), an+90) for X, Y, k, e, an in B)
    P = spline([(540, 800), (566, 900), (516, 1010), (560, 1130), (500, 1260), (560, 1420)], 120); s += fum(P, np.linspace(14, 60, 120), t, gr=5, a=7)
    s += p(f'M{540-40} 772L{540+40} 772L{540+92} 1090L{540-10} 1096Z', '#54181c', op=.62)+lui_haut(540, 770, 1.12); return s


# ------------------------------------------------------------ 27, 28 : il s'éloigne, tout petit dans le soleil ; eux regardent ailleurs : le parfum
SX, SY, SR = 300, 640, 236
def ciel27(cs=0.):
    c = teinte(BRI, '#3a0f14', cs); s = R(0, 0, 1080, 1360, teinte('#8f2d27', '#240a0f', cs)); s += ''.join(el(SX, SY, SR*k, SR*k, teinte(a, b, cs)) for k, a, b in ((4.2, '#96302a', '#2a0b10'), (3.2, BRI, '#3a0f14'), (2.35, '#b84a3a', '#4a1418'), (1.62, '#c86a56', '#6b1f22')))
    return s+''.join(p(f'M{x-w} {y}Q{x-w*.4} {y-h*1.6} {x+w*.1} {y-h*.7}T{x+w} {y}Q{x+w*.2} {y+h*.5} {x-w} {y}Z', teinte('#d98a78', '#5c1a1e', cs), op=.55) for x, y, w, h in ((760, 250, 260, 16), (150, 330, 220, 13), (900, 420, 190, 11)))+el(SX, SY, SR, SR, teinte(IVO, '#eb8f78', cs))
def grasse27(cs): q = lambda a, b: teinte(a, b, cs); return p('M-20 870V800Q160 770 330 806T700 770Q900 720 1100 760V870Z', q('#7a2326', '#2a0b10'))+''.join(maison(x, 852, w, h, q(a, '#33101a'), q(BOR, NUI), q('#4a1016', NN), i) for i, (x, w, h, a) in enumerate(((620, 92, 96, '#8f2d27'), (706, 86, 128, '#7a2326'), (800, 104, 110, '#96362f'), (900, 92, 150, '#7a2326'), (1000, 108, 122, '#8f2d27'), (40, 90, 92, '#8f2d27'))))
VAL27 = lambda x, y: min(1, (abs(x-(SX+(y-850)*.10))/(150+.62*(y-850)))**1.5*.55+.03)
def f27(t=65.2):
    s = ciel27()+grasse27(0)+pave_plat(850, 700, VAL27, SX); s += ombre_sol(SX, 942, 14, 300, 26, 3.0)+marche_p(SX, 942, 236, .10, -1, CREME)
    P = spline([(330, 800), (392, 742), (440, 640), (560, 590), (640, 470), (800, 440), (880, 300), (1010, 250), (1160, 120)], 160); s += fum(P, np.linspace(14, 118, 160), t, gr=3, a=9)
    for j, (y, k, f) in enumerate(((868, .34, .7), (910, .46, .55), (964, .62, .4), (1034, .84, .22), (1130, 1.12, .1), (1262, 1.5, 0))):      # la foule, de dos, tournée vers le parfum
        cc, ll = teinte(NUI, BOR, f), teinte(PEAU, BOR, f*.7); x = 560+j*(-26)+(20 if j % 2 else 0); i = 0
        while x < 1160:
            g_ = i*7+j*13; Y = y+8*k*_al(5, g_)-10*k*abs(S(4*t+g_)); a = 9+9*_al(6, g_)
            if g_ % 5 in (0, 2) and i: s += bras_leve(x+40*k, Y-(104+26*(g_ % 3))*k, k*.66, a, 0 if g_ % 7 else 1, cc, ll)
            s += tete(x, Y, k, (0, 1, 2, 0, 3, 0)[g_ % 6], cc, ll); x += 82*k; i += 1
    return s
def f28(t=67.4):
    s = ciel27(1.)+grasse27(1.)+pave_plat(850, 700, lambda x, y: min(1, .30+VAL27(x, y)*.85), SX, tons=('#eb9a80', '#d97a62', '#b9553f', '#8a3230', BOR, '#3a0f14', '#240a0f', '#1c070b', '#160609'))
    return s+pg((SX-18, 942), (SX+18, 942), (760, 1420), (-60, 1420), c='#160609', op=.92)+vif(SX, 942, 236, t, lum='#eb9a80', dl=2.4)


# ------------------------------------------------------------ 29 : le soleil est devenu la lune, à la même place. Le parvis de Notre-Dame ; il traverse Paris à pied
def etoiles_(t): return ''.join(el(round(540+620*_al(71, i), 1), round(330+400*_al(72, i), 1), 1.6+1.5*abs(_al(73, i)), 1.6+1.5*abs(_al(73, i)), PEAU, op=.35+.45*abs(S(1.1*t+i))) for i in range(90))
def halo(x, y, r): return ''.join(el(x, y, r*k, r*k, c) for k, c in ((3.6, '#240a0f'), (2.7, '#33101a'), (1.95, '#4a1418'), (1.42, '#6b1f22')))
def f29(t=70.2):
    s = R(0, 0, 1080, 1360, NU0)+halo(SX, 520, 200)+etoiles_(t)+lune(SX, 520, 200, CREME, PEAU)
    s += dep(0, 0, lointain(800, '#33101a', '#8a3230', 11, .62))+dep(-60, 40, lointain(812, '#2a0b10', '#c4705c', 5, .5))
    for x, w, h, i, al in ((70, 150, 210, 4, ((1, 1),)), (214, 128, 160, 7, ()), (338, 116, 196, 9, ((0, 0),)), (1040, 150, 260, 5, ((0, 1),))): s += maison(x, 950, w, h, ('#3a0f14', '#43121a', '#33101a')[i % 3], NUI, NN, i, al, ca='#f0b59c')
    s += notre_dame(690, 962, 2.02, '#7a2a28', '#3a0f14', NN, '#b05a4c')
    s += pave_plat(948, 800, lambda x, y: min(1, (abs(x-(SX+(y-950)*.55))/(190+.55*(y-950)))**1.4*.50+.10+.0003*(y-950)), SX+20, u=60)
    s += R(-20, 940, 1120, 12, '#1c070b')+pg((392, 1078), (432, 1078), (640, 1420), (520, 1420), c='#1c070b', op=.85)+marche_p(412, 1080, 268, .62, 1, CREME)
    s += p('M-20 1400V-20H92V300L104 306V1400Z', '#0d0405')+R(92, 300, 9, 1100, '#5c1a1e')+R(20, 520, 46, 78, '#f0b59c')+R(41, 520, 4, 78, '#0d0405')+R(20, 556, 46, 4, '#0d0405')+p('M1100 1400V240L1010 250V1400Z', '#0d0405')
    return s


# ------------------------------------------------------------ 30 à 33 : la cour des Innocents. Un seul lieu : le toit, les crânes sous les combles, les arcades, un feu
MX, MY, MR = SX, 250, 128
def cour30(t, feu=1.):
    s = R(0, 0, 1080, 1360, NU0)+halo(MX, MY, MR)+etoiles_(t)+lune(MX, MY, MR, CREME, PEAU)+pg((820, 330), (858, 150), (896, 330), c='#240a0f')+R(-20, 322, 1120, 80, '#240a0f')+dep(0, 0, lointain(338, '#240a0f', '#7a2326', 5, .42))
    s += pg((-20, 500), (-20, 372), (1100, 372), (1100, 500), c='#160609')+''.join(p(cale([(i*42-30, 376+j*26), (i*42+6, 376+j*26), (i*42+8, 400+j*26), (i*42-32, 400+j*26)], 2, i+j*40), ('#240a0f', '#2a0c12', '#1c070b')[(i*3+j) % 3]) for j in range(4) for i in range(28))
    s += R(-20, 478, 1120, 12, '#8a3f35')+R(-20, 490, 1120, 84, '#0d0405')+''.join(crane(30+i*54+(5 if i % 2 else 0), 566+2*_al(5, i), 1.12, teinte(PEAU, '#8a4a40', min(1, abs(30+i*54-600)/620)), NN) for i in range(21))+R(-20, 572, 1120, 14, '#a8584b')+R(-20, 586, 1120, 420, '#4a1418')
    s += pierres_plat(-20, 590, 1100, 990, '#5c1a1e', 9, 84, 40, .7, 3)
    for i in range(6):                                                          # les arcades : une épaisseur, un fond où il fait plus noir
        x = 0+i*216; s += p(f'M{x-86} 1010V760Q{x-86} 640 {x} 640Q{x+86} 640 {x+86} 760V1010Z', '#b9705f')+p(f'M{x-78} 1010V762Q{x-78} 650 {x} 650Q{x+78} 650 {x+78} 762V1010Z', '#7a2f2a')+p(f'M{x-64} 1010V772Q{x-64} 668 {x+6} 668Q{x+72} 668 {x+72} 772V1010Z', '#0d0405')
        for a in [PI*(k+.5)/9 for k in range(9)]: s += tr(f'M{x-78*C(a):.0f} {762-112*S(a):.0f}L{x-100*C(a):.0f} {762-134*S(a):.0f}', '#33101a', 3)
        s += R(x+94, 700, 28, 310, '#6b2422')+R(x+94, 700, 8, 310, '#a8584b')+R(x+88, 690, 40, 14, '#8a3f35')
    if feu: s += anneaux(FX, FY-90, 190, '#e2866c', 5, .075*feu)
    s += R(-20, 1004, 1120, 420, '#160609'); r = random.Random(8)
    for i in range(230):                                                        # la terre du cimetière, retournée, éclairée par le feu
        v = (i/230)**.8; y = 1014+v*360; x = r.uniform(-60, 1140); w = (13+44*v)*r.uniform(.7, 1.3); q = math.hypot((x-FX)/520, (y-FY)/210); s += p(forme([(x-w, y), (x-w*.4, y-w*.26), (x+w*.35, y-w*.22), (x+w, y), (x+w*.2, y+w*.16)], 4), teinte('#a8493d', '#1c070b', min(1, q*(.9 if feu else 2)+r.uniform(-.1, .15))))
    for x, y, k in ((96, 1040, 1.0), (984, 1052, 1.1), (246, 1016, .6), (876, 1018, .62)): s += g(f'translate({x} {y}) scale({k})', R(-7, -120, 14, 124, NN)+R(-38, -92, 76, 13, NN)+R(-7, -120, 4, 124, '#a8493d')+p('M-26 6Q0 -14 26 6Z', NN))
    return s
FX, FY = 770, 1120
def feu(x, y, k, t):
    s = ''.join(g(f'rotate({a})', R(-62, -9, 124, 18, '#2a0b10')+R(-62, -9, 124, 5, '#a8584b')) for a in (18, -16, 4))
    for n, (w, h, c) in enumerate(((58, 176, '#a8392f'), (46, 142, '#d9674a'), (33, 106, '#f0a586'), (18, 66, IVO))): b = 9*S(7*t+n); s += p(forme([(-w, -4), (-w*1.05, -h*.24), (-w*.62, -h*.42), (-w*.70+b*.4, -h*.68, 1), (-w*.22, -h*.56), (w*.10+b, -h, 1), (w*.34, -h*.58), (w*.80, -h*.70, 1), (w*.72, -h*.36), (w*1.06, -h*.20), (w, -4), (0, 6)]), c)
    return g(f'translate({x} {y}) scale({k})', s+''.join(el(70*_al(3, i), -150-190*abs(_al(4, i)), 2.6, 3.4, '#f0a586') for i in range(14)))
def assis(x, y, k, sg, c=NN, l='#e2866c'):
    """Un voleur accroupi près du feu, le dos rond sous sa couverture."""
    d = forme([(-74, 0, 1), (-82, -60), (-62, -128), (-22, -166), (20, -168), (48, -130), (66, -70), (92, -22), (96, 0, 1)]); T = forme([(-14, -150), (-20, -196), (8, -222), (40, -204), (42, -166), (22, -148)]); return g(f'translate({x} {y}) scale({k*sg:.3f} {k:.3f})', g('translate(5 -3)', p(d, l)+p(T, l))+p(d, c)+p(T, c))
XV, YV = 410, 1140                                                              # ses pieds
def verse(t):
    """Le bras levé bien haut, le flacon renversé au-dessus de sa tête : la tête reste visible, le parfum le couvre comme un manteau."""
    Q = {}; e = 490/138
    def cost(q): bras_a(q, (4, 152), (2, 176)); Q['m'] = q['bras'][1]['main']; return homme(q, NN)
    s = MA.figure(MA.JOINT, cost, NN, .84, pose=1, face=1); L = MA.figure(MA.JOINT, lambda q: (bras_a(q, (4, 152), (2, 176)), homme(q, '#f0a586'))[1], '#f0a586', .84, pose=1, face=1); mx, my = Q['m']; w = lambda x, y: (XV+x*e, YV+y*e); fx, fy = mx-4, my-6; gx, gy = w(fx-13, fy+4)
    arr = av = ''
    for i, (dx, l) in enumerate(((-150, 30), (-104, 28), (-60, 26), (62, 26), (108, 28), (156, 30))): arr += fum(spline([(gx, gy), (mix(gx, XV+dx*.3, .6), gy+16), (XV+dx*.62, YV-370), (XV+dx*.74, YV-250), (XV+dx*.9, YV-120), (XV+dx*1.2, YV-4), (XV+dx*2.0, YV+34)], 110), l, t, n=8, gr=i+2, a=6, bouts=(.12, .3))
    for i, dx in enumerate((-44, 6, 52)): av += fum(spline([(XV+dx*.7, YV-392), (XV+dx, YV-300), (XV+dx*1.1, YV-150), (XV+dx*1.5, YV+6)], 80), 15, t, n=5, gr=i+12, a=5, bouts=(.0, .3))
    fl = g(f'translate({XV+fx*e:.1f} {YV+fy*e:.1f}) rotate(-118) scale(.46)', flacon(.30, t, '#5a1a1c', IVO, CV, bouchon=False)); T = lambda q, d=0: g(f'translate({XV+d} {YV}) scale({e:.4f})', q)
    return el(XV, YV, 220, 26, CV, op=.32)+arr+T(L, 3.5)+T(s)+av+fl
def f30(t=73.6):
    s = cour30(t)
    for k, x, y, e in ((2, 636, 1096, .62), (4, 930, 1100, .60), (0, 1010, 1130, .72)): s += dep(x, y, g(f'scale({e})', assassin(k, t, .95, 0, 0, NN, True)))
    return s+feu(FX, FY, .72, t)+verse(t)
def f31(t=76.0):
    s = cour30(t); o = ''.join(g(f'translate({x} {1006}) scale({e})', assassin(k, 1, 0, 0, 1 if k != 4 else 0, '#240a0f', True)) for x, k, e in ((60, 1, 2.0), (1010, 0, 1.95), (560, 2, 1.45)))
    s += clip('M-20 372H1100V1006H-20Z', groupe(o, .80)); s += feu(FX, FY, .72, t)+verse(t)
    for k, x, y, e in ((0, 214, 1034, 1.0), (3, 80, 1100, 1.30), (4, 640, 1026, .92), (1, 900, 1064, 1.16), (6, 1030, 1150, 1.5)): s += dep(x, y, g(f'scale({e})', assassin(k, t, .95, 1., 1.)))
    return s
def f32(t=77.55): return cour30(t)+feu(FX, FY, .72, t)+verse(t)+premiers(t)
def f33(t=79.3):
    s = cour30(t)+anneaux(540, 900, 230, '#e2866c', 5, .09)+clip('M-20 0H1100V1006H-20Z', el(540, 900, 236, 236, '#c86a58')+el(540, 900, 168, 168, '#e6b3a2'))+feu(540, 1060, .9, t)
    for k, x, y, e in ((6, 196, 1090, 1.42), (2, 884, 1090, 1.42), (3, 372, 1072, 1.26), (4, 712, 1072, 1.26), (1, 60, 1150, 1.85), (0, 1022, 1150, 1.85)): s += pg((x-40*e, y), (x+40*e, y), (x+(x-540)*.55+70*e, 1420), (x+(x-540)*.55-70*e, 1420), c='#0d0405', op=.8)+dep(x, y, g(f'scale({e} {e*1.04:.3f})', assassin(k, t, .95, 1., .5)))
    return s+el(552, 1262, 118, 14, NN, op=.8)+pg((470, 1262), (640, 1262), (700, 1420), (400, 1420), c=CV, op=.20)+g('translate(540 1196) rotate(-74) scale(.66)', flacon(.05, t, '#54181c', '#f0b9a4', CV, bouchon=False))


# ------------------------------------------------------------ 34 : la phrase, simple, sur deux lignes
def f34(t=83.2):
    s = ciel34(t)+toit34(t, arbre=False)
    for txt, y in (('« Pour la première fois, ils avaient fait', 574), ('quelque chose par amour. »', 646)): d, w = mot(txt, 47); s += g(f'translate({540-w/2:.1f} {y})', f'<g fill="{NN}">{d}</g>')
    return s


# ------------------------------------------------------------ 35 : trois propositions
def f35a(t=86.4):
    """La même place vue du ciel qu'au 25 ; mais au milieu, il n'y a plus personne : le flacon vide."""
    z = 1.02; s = R(0, 0, 1080, 1360, '#c98a7b'); r = random.Random(4); B = []
    for j in range(24):
        for i in range(-1, 19): x = i*62+(31 if j % 2 else 0)-20; y = j*58-10; q = math.hypot(x+28-540, y+26-650); s += p(cale([(x, y), (x+57, y), (x+57, y+53), (x, y+53)], 3, i*9+j), teinte((CREME, IVO, '#efcabb')[r.randrange(3)], '#7a2f2a', max(0, min(.9, (q-250)/420))))
    for R0, a, k, e, f in RONDE:
        d = R0*z+215; X, Y = 540+d*C(a), 650+d*S(a)
        if -60 < X < 1140 and -70 < Y < 1430: B.append((X, Y, k, e, a))
    s += ''.join(p(f'M{X-30:.1f} {Y+4:.1f}L{X-10:.1f} {Y+58:.1f}H{X+36:.1f}L{X+34:.1f} {Y:.1f}Z', '#4a1418', op=.5) for X, Y, *_ in B)+''.join(mets(X, Y, z, tete_haut(k, ENCH[e]), math.degrees(a)+270) for X, Y, k, e, a in B)
    s += pg((478, 672), (604, 586), (742, 760), (604, 850), c='#7a2f2a', op=.50)+pg((512, 680), (596, 622), (704, 758), (606, 818), c='#e8a19a', op=.75); return s+g('translate(540 640) rotate(58) scale(.95)', flacon(.04, t, '#a8584b', IVO, CV, bouchon=False))
def f35b(t=86.4):
    """Un seul flacon, devant la lune ; deux ombres : une main ouverte, un couteau."""
    s = R(0, 0, 1080, 1360, NU0)+halo(540, 470, 270)+etoiles_(t)+lune(540, 470, 270, CREME, PEAU)+pave_plat(800, 640, lambda x, y: min(1, (abs(x-540)/(330+.75*(y-800)))**1.6*.60+.03), 540); s += pg((470, 812), (610, 812), (690, 1060), (390, 1060), c='#e4604a', op=.45)
    o = '#26080d'; s += p(forme([(492, 830, 1), (470, 900), (400, 990), (318, 1062), (300, 1110), (250, 1096), (170, 1120), (156, 1146), (238, 1146), (176, 1178), (120, 1222), (124, 1250), (222, 1204), (190, 1262), (170, 1318), (198, 1330), (262, 1236), (262, 1330), (292, 1340), (314, 1236), (372, 1190), (440, 1080), (540, 930), (548, 830, 1)]), o, op=.93)
    s += p(forme([(532, 830, 1), (560, 930), (620, 1020), (664, 1062, 1), (706, 1030, 1), (724, 1054, 1), (700, 1082, 1), (760, 1130), (850, 1220), (930, 1344, 1), (800, 1262), (700, 1160), (668, 1110, 1), (642, 1136, 1), (620, 1112, 1), (644, 1086, 1), (570, 1010), (520, 920), (496, 830, 1)]), o, op=.93)
    return s+el(540, 816, 120, 12, NN)+g('translate(540 690) scale(1.16)', flacon(.07, t, '#8a2b2c', IVO, CV, bouchon=False))
def f35c(t=86.4):
    """Lui, dans la lune ; il n'est plus fait que de parfum, et il s'en va."""
    s = R(0, 0, 1080, 1360, NU0)+halo(540, 560, 330)+etoiles_(t)+lune(540, 560, 330, CREME, PEAU)+pave_plat(1010, 860, lambda x, y: min(1, (abs(x-540)/(300+.7*(y-1010)))**1.6*.60+.05), 540)
    _n = dos(540, 1060, 640, NN, None, t); s += '<mask id="m35" maskUnits="userSpaceOnUse" x="0" y="0" width="1080" height="1360">'+_n.replace(f'"{NN}"', '"#fff"')+'</mask><g mask="url(#m35)">'+R(380, 380, 320, 720, '#8a1420')+''.join(fum(spline([(540+dx, 1080), (540+dx*1.2+30, 900), (540+dx-26, 720), (540+dx*.6+20, 560), (540+dx*.2, 400)], 110), w, t, gr=i+2, a=8) for i, (dx, w) in enumerate(((-70, 60), (0, 66), (70, 60))))+'</g>'
    for i, (dx, w) in enumerate(((-34, 40), (30, 44))): s += fum(spline([(540+dx, 480), (540-dx, 400), (590+dx, 300), (510-dx, 190), (620+dx*2, 80), (560, -80)], 120), np.linspace(20, w+40, 120), t, gr=i+7, a=10)
    return s+pg((490, 1062), (590, 1062), (680, 1400), (400, 1400), c='#8a1420', op=.5)+g('translate(706 1078) rotate(-74) scale(.36)', flacon(.0, t, '#54181c', '#f0b9a4', CV, bouchon=False))
TOUS = [('26', f26), ('27', f27), ('28', f28), ('29', f29), ('30', f30), ('31', f31), ('32', f32), ('33', f33), ('34', f34), ('35 A', f35a), ('35 B', f35b), ('35 C', f35c)]
def montre(i): return TOUS[int(i)][1]()
