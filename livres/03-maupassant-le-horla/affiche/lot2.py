"""Livre 3 · 7, 8 (la fièvre, l'insomnie), 10, 11 (la carafe retournée, le verre), 15 à 18 (la rose, la pluie, la page, l'échelle)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lot1 import *
from pilotes import S, R, _f
from shapely.geometry import LineString, Polygon
from shapely.ops import unary_union
C = math.cos


# ------------------------------------------------------------ 7 → 8 : le thermomètre monte, puis devient la bougie qui fond
def plan78(t):
    ch = rampe(20.75, 21.9, t); k = douce(21.85, 22.25, t); X = 540+(5*S(61*t)*rampe(21.3, 21.8, t)*(1-k)); nu = k
    mu = teinte(teinte(LIL, V, ch), VN, nu); go = teinte(teinte('#bda4ef', '#9a6bf2', ch), '#2d1a57', nu)
    s = fond(mu)+g(f'translate(0 {(260*max(0, t-20.4)**1.6)%280:.1f})', papier(-270, 1400, -340, 1500, 'CC', 155, 1.29).replace('CC', go))
    # la nuit file derrière la bougie
    if k > 0:
        a = rampe(21.95, 23.1, t); zz = mix(1, 1.05, _f(20.1, 23.26, t)); mx, my = LUNE(t); mx, my = 540+(mx-540)/zz, 680+(my-680)/zz      # elle finit là où est la lune du 9
        s += el(round(mix(-150, mx, a), 1), round(mix(600, my, a)-170*S(math.pi*a), 1), round(mix(128, 96/zz, a), 1), round(mix(128, 96/zz, a), 1), PAP)
    yb = mix(1080, 1130, k); r = mix(128, 0, k); w = mix(54, 62, k); haut = mix(130, 300, k) if t < 22.25 else mix(300, 930, sort(22.25, 23.7, t)**1.2)
    if k < 1: s += p('M-400 2200V1070L1500 241V2200Z', VF, op=round(.35*(1-k), 2))
    s += R(-10, mix(1420, 1150, k), 1090, 1420, INK)
    if k < .5:
        q = 1-2*k; liq = mix(930, 205, ch)+7*S(9*t)*ch; tube = f'M{X-w} {haut+w}A{w} {w} 0 0 1 {X+w} {haut+w}V{yb-r*.88:.0f}H{X-w}Z'
        s += p(tube, PAP)+el(X, yb, r, r, PAP)+g('', R(X-24, liq, X+24, yb, V)+el(X, yb, max(2, r-24), max(2, r-24), V)+el(X, liq, 24, 14, '#a57bf6'))
        cn = tr(tube.split('H')[0], INK, 10)+tr(f'M{X-w} {haut+w}V{yb-r*.88:.0f}', INK, 10)+tr(f'M{X-w} {yb-r*.88:.0f}A{r} {r} 0 1 0 {X+w} {yb-r*.88:.0f}', INK, 10)
        cn += tr(f'M{X-r*.5} {yb-34}Q{X-r*.62} {yb+10} {X-r*.3} {yb+44}', PAP, 12)
        cn += ''.join(tr(f'M{X+w+16} {y}h{(74 if i%5==0 else 40)*q:.0f}', INK if i < 3 else PAP, 9 if i % 5 == 0 else 6) for i, y in enumerate(range(230, 920, 46))); s += cn
    else:
        s += p(f'M{X-190} {yb-6}H{X+190}L{X+150} {yb+44}H{X-150}Z', INK)+tr(f'M{X+176} {yb+6}C{X+280} {yb-40} {X+280} {yb+70} {X+166} {yb+34}', INK, 18)+tr(f'M{X-184} {yb-4}H{X+184}', LIL, 6)
        s += p(f'M{X-w} {haut+10:.0f}Q{X} {haut-14:.0f} {X+w} {haut+10:.0f}V{yb}H{X-w}Z', PAP)+p(f'M{X+14} {haut:.0f}Q{X+w} {haut} {X+w} {haut+10:.0f}V{yb}H{X+14}Z', LIL)
        f = _f(22.3, 23.3, t)
        for dx, l, ww in ((-52, 300, 17), (-20, 190, 14), (46, 380, 18)):
            y1 = min(yb-6, haut+30+l*(.3+f)); s += tr(f'M{X+dx} {haut+16:.0f}V{y1:.0f}', PAP if dx < 0 else LIL, ww*2)+el(X+dx, y1, ww*1.25, ww*1.5, PAP if dx < 0 else LIL)
        s += el(X, yb-4, 70+90*f, 20, PAP)
        fl = sort(22.1, 22.35, t)*(1-sort(22.82, 23.0, t)); s += tr(f'M{X} {haut}V{haut-26:.0f}', INK, 8)+g(f'translate({X} {haut-18:.1f}) scale({2.3*fl:.3f})', flamme(0, 0, t, 0)) if fl else ''
    z = mix(1, 1.05, _f(20.1, 23.26, t)); s = g(f'translate(540 680) scale({z:.4f}) translate(-540 -680)', s)
    if t > 22.98:                                          # la bougie s'éteint ; la chambre s'ouvre autour de la lune
        x, y = LUNE(t); q = _f(22.98, 23.7, t); q = q*q*(3-2*q); r_ = zoom(97, 1500, q); s += el(round(x, 1), round(y, 1), round(r_*1.10, 1), round(r_*1.10, 1), V, op=round(.45*(1-q), 3))+clip(rond(x, y, r_), plan9(t))+el(round(x, 1), round(y, 1), 97, 97, PAP, op=round(1-rampe(23.0, 23.25, t), 3))
    return s
def LUNE(t): return 846-6*(t-23.26), 325-5*(t-23.26)


# ------------------------------------------------------------ 15 → 16 : celle qui ne suit plus le vent ; la pluie dessine la main
PG, PD = 'M4 8C-62 6 -100 -44 -88 -104C-62 -100 -30 -84 -10 -44C0 -24 4 -8 4 8Z', 'M-4 8C62 6 100 -44 88 -104C62 -100 30 -84 10 -44C0 -24 -4 -8 -4 8Z'
def rose(c, f, o, g_=1, d_=1):
    """Une rose de profil. L'origine : le haut de la tige."""
    s = ''.join(p(f'M0 6C{d*30} 14 {d*62} -2 {d*86} -34C{d*50} -30 {d*20} -16 0 6Z', GN) for d in (-1, 1))
    s += p('M-64 -78C-70 -136 -24 -150 0 -140C26 -152 72 -134 64 -78C52 -4 22 8 0 8C-22 8 -52 -4 -64 -78Z', f)
    s += p('M-42 -96C-40 -146 42 -148 44 -98C44 -58 22 -36 2 -28C-20 -38 -42 -58 -42 -96Z', c)+p('M-30 -104C-22 -132 26 -134 32 -106C14 -92 -12 -90 -30 -104Z', f)+tr('M-16 -106C-8 -120 16 -118 14 -104C10 -96 -4 -98 -2 -106', o, 5)
    s += (p(PG, c)+tr('M-88 -104C-62 -100 -30 -84 -14 -58', o, 6) if g_ else '')+(p(PD, c)+tr('M88 -104C62 -100 34 -84 18 -60', o, 6) if d_ else '')
    s += p('M-54 -52C-22 -80 28 -76 58 -50C50 -4 24 9 0 9C-26 9 -48 -8 -54 -52Z', c)
    return s+tr('M-54 -52C-22 -80 28 -76 58 -50', o, 6)
def feuille(x, y, a, k, c, n): return g(f'translate({x:.1f} {y:.1f}) rotate({a:.1f}) scale({k})', p('M0 0C30 -46 96 -48 132 -8C92 24 34 28 0 0Z', c)+tr('M8 -2Q66 -18 116 -9', n, 4))
def tige(P, c, w): return tr('M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in P), c, w)
def plan1415(t):
    """La table et les linges descendent, le mur devient le ciel ; le soleil, lui, reste : la rose vient se placer devant."""
    u = rampe(38.36, 39.16, t); z = mix(1.0, 1.06, _f(31.5, 38.94, t)); s = fond(LIL)+g('', papier(-270, 1400, -300, 1500, '#bda4ef', 155, 1.29), round(1-rampe(38.36, 38.8, t), 3))
    s += el(540, mix(760-120*z, 430, u), mix(470*z, 205, u), mix(470*z, 205, u), PAP)+g(f'translate(0 {1050*(1-u):.1f})', plan1516(t, True))
    return s+(g(f'translate(0 {620*rampe(38.36, 38.98, t)**1.3*1.6:.1f})', plan12a14(t, True)) if u < .98 else '')
def plan1516(t, seul=False):
    t0 = 38.94; vent = lambda q: 46*S(2.7*q)+18*S(4.1*q+1); br = t-40.52; m = douce(40.62, 41.85, t); nuit = 0; cam = -800*m
    s = '' if seul else fond(LIL)+el(540, 430-cam, 205, 205, PAP)
    # le jardin, au vent
    n1, n2, n3 = '#1f6d63', '#175a53', '#2f8577'; SE = 'M-300 892C-60 880 220 872 470 878C540 882 500 900 420 910C220 934 0 944 -300 980Z'
    b = p('M-300 860C0 800 300 850 560 820S1000 800 1400 850V1700H-300Z', '#b79bf0')+lisiere(-60, 640, 858, 40, n3, 7)+lisiere(600, 1160, 848, 30, n3, 11)+p('M-300 872C0 846 300 858 560 846S1000 838 1400 856V1700H-300Z', GF)
    b += p(SE, G)+clip(SE, p('M-300 892C-60 880 220 872 470 878L470 890C220 888 -60 898 -300 912Z', '#58b5a1')+eau(t, -60, 480, 890, 960, 18, PAP, '#4aa592', .62, 17))+tr('M-300 980C0 944 220 934 420 910', PAP, 4, .7)+roseaux(t, 60, 950, 10, 46, n1, VF, 3, 8)+roseaux(t, 330, 926, 7, 38, n1, VF, 6, 7)
    b += p('M836 846H866C880 880 850 900 884 936C910 966 960 976 950 1040H886C880 990 830 976 812 940C796 904 834 880 836 846Z', LIL)+p('M836 846C834 880 796 904 812 940C830 976 880 990 886 1040H902C894 984 848 968 832 936C820 906 850 880 846 846Z', '#a98aee')
    b += tilleul(690, 846, 150, n1, n2, n3)+cypres(1040, 852, 190, n1, n2, n3)+g('translate(850 842) scale(.62)', maison(t))
    b += p('M-300 1010C100 960 700 1000 1400 960V1900H-300Z', teinte(GF, GN, nuit))+p('M-300 1060C100 1010 700 1052 1400 1010V1070C900 1104 300 1072 -300 1130Z', '#3ba18f')+p('M-300 1196C200 1150 800 1190 1400 1142V1206C900 1246 300 1216 -300 1270Z', '#3ba18f')+gazon(t, -40, 1120, 1010, 1240, 44, '#1f6d63', PAP, 1.0, 21)
    base = 1330
    for i, (x, h, k, col) in enumerate(((95, 640, .92, PAP), (265, 800, 1.05, PAP), (820, 760, 1.0, PAP), (985, 600, .88, PAP))):
        d = vent(t-i*.09); P = [(x+d*q*q, base-h*q) for q in np.linspace(0, 1, 14)]; b += tige(P, GN, 13)+feuille(*P[5], -28+d*.3, .9, GN, GF)+feuille(*P[8], 206+d*.3, .8, GN, GF)+g(f'translate({P[-1][0]:.1f} {P[-1][1]-20:.1f}) rotate({d*.35:.1f}) scale({k*.86})', rose(col, LIL, VF))
    # la rose violette s'immobilise, plie, casse
    calme = rampe(39.55, 39.95, t); d = vent(t+.06)*(1-calme); x, h = 540, 900; yb = base-470; pl = 34*rampe(40.1, 40.5, t); q_ = 470/900
    P = [(x+d*(q*q_)**2, base-470*q) for q in np.linspace(0, 1, 10)]; bx, by = P[-1]; b += tige(P, GN, 17)+feuille(*P[4], -30, 1.1, GN, GF)+feuille(*P[7], 208, 1, GN, GF)
    if br > 0: b += tr(f'M{bx-9} {by}l4 -20l7 12l5 -24l5 30', G, 6)
    # après la cassure : elle monte, tenue
    if br <= 0: rx, ry, a = bx, by, pl+d*.3
    else: k = douce(40.6, 41.8, t); rx, ry, a = mix(bx, 520, k), mix(by, 60, k)+8*S(2*t)*k, mix(34+18*math.exp(-br*5)*S(24*br), -12, k)+4*S(1.7*t)*k
    T1, T2 = 42.05, 42.72; a += amorti(t-T1-.2, 9, 6, 17)-amorti(t-T2-.2, 9, 6, 17)-7*rampe(T1-.1, T1+.2, t)*(t < T1+.2)+7*rampe(T2-.1, T2+.2, t)*(t < T2+.2)
    haut = tige([(d*(1-abs(1))*0+.12*0, -430*q) for q in (0, .5, 1)], GN, 17)+feuille(0, -150, 200, .9, GN, GF)+g('translate(0 -452) scale(1.32)', rose(V, VF, LIL, t < T1, t < T2))
    for x, y, l in () if seul else ((120, -330, 420), (640, -560, 520), (330, -120, 380), (760, 60, 460), (-60, -700, 400)): s += p(f'M{x-14*(t-41):.0f} {y-cam:.0f}q{l*.2:.0f} -46 {l*.42:.0f} -20q{l*.22:.0f} -44 {l*.6:.0f} 20z', PAP, op=.75)
    b += herbes(t*1.6, 1420, 46, 3, teinte(GN, '#0c2b2d', nuit), 90, 210)
    s += g(f'translate(0 {-cam:.1f})', b+g(f'translate({rx:.1f} {ry:.1f}) rotate({a:.1f})', haut))
    RX, RY, ra = rx, ry-cam, math.radians(a); fl = (RX+452*S(ra), RY-452*C(ra))            # le cœur de la rose, à l'écran
    u = t-T1                                              # le premier pétale : tiré, tenu, lâché
    if u > 0: k = sort(0, .22, u); v = max(0, u-.34); s += g(f'translate({fl[0]-84*k-60*S(2.4*v)*(v>0):.1f} {fl[1]-46*k+260*v+240*v*v:.1f}) rotate({a-16*k-70*v+26*S(4*v):.1f}) scale(1.32)', p(PG, V)+tr('M-88 -104C-62 -100 -30 -84 -14 -58', LIL, 6))
    m2 = douce(43.05, 44.05, t)
    if m2 > 0:                                            # le vent emporte le second à travers le mur, jusque dans la bibliothèque
        mur = R(1080, -20, 1250, 1400, PAP)+R(1080, -20, 1106, 1400, INK)+R(1222, -20, 1250, 1400, VF)+R(1080, 1010, 1250, 1036, INK)+R(1080, 250, 1250, 276, INK)+R(1096, 330, 1236, 830, LIL)+R(1084, 318, 1250, 338, INK)+R(1070, 826, 1262, 850, INK)
        s = g(f'translate({-1250*m2:.1f} 0)', s)+g(f'translate({-1250*m2:.1f} 0)', mur+g('translate(1250 0)', clip('M0 -10H1090V1400H0Z', plan1718(t))))
    if t > T2: s += petale(t, fl, a)
    if m2 > 0: return s
    z = mix(1, 1.05, _f(t0, 43.68, t)); return g(f'translate(540 680) scale({z:.4f}) translate(-540 -680)', s)


def petale(t, fl=None, a=0):
    """Le second pétale : arraché, tenu, puis porté par le vent jusqu'à la page. À l'écran."""
    T2 = 42.72; k = sort(T2, T2+.22, t); x0, y0 = PET[0] if fl is None else fl; f = _f(T2+.36, 44.75, t); f = f*f*(3-2*f); zl = 1.32+.18*_f(43.68, 46.44, 44.75); x1, y1 = 540-150*zl, 680+128*zl
    x = mix(x0+84*k, x1, f)+150*S(math.pi*f)+46*S(2.6*math.pi*f)*(1-f); y = mix(y0-46*k, y1, f)-150*S(math.pi*f)+40*S(4*math.pi*f)*(1-f)
    return g(f'translate({x:.1f} {y:.1f}) rotate({mix(a+16*k, 68, f)+60*S(3*math.pi*f)*(1-f):.1f}) scale({mix(1.32, .62*zl, f):.3f} {mix(1.32, .40*zl, f)*(1-.35*abs(S(4*math.pi*f))*(1-f)):.3f}) translate({mix(0, -40, f):.0f} {mix(0, 50, f):.0f})', p(PD, V)+tr('M88 -104C62 -100 34 -84 18 -60', LIL, 6))
PET = [(520-94, 860-442)]


# ------------------------------------------------------------ 17 → 18 : une page se tourne ; l'échelle roule toute seule
@lru_cache(None)
def rayons():
    r = random.Random(7); s = R(-400, -300, 1500, 1180, '#120b22')
    for j in range(7):
        y = 1150-j*205; x = -380
        while x < 1480:
            w = r.randint(24, 58); h = r.randint(120, 172); c = r.choice((VF, VF, V, '#5b34b5', GN, GF, '#2d1a57', LIL)); a = 0
            if r.random() < .06: x += 60
            q = R(x, y-h, x+w-4, y, c)+(R(x, y-h+18, x+w-4, y-h+27, PAP if c != LIL else V)+R(x, y-34, x+w-4, y-28, PAP if c != LIL else V) if r.random() < .45 else '')
            s += q; x += w
        s += R(-400, y, 1500, y+20, INK)+R(-400, y, 1500, y+5, VF)
    return s+''.join(R(x, -300, x+26, 1180, INK)+R(x, -300, x+6, 1180, VF) for x in (-60, 1114))
def fauteuil():
    """De profil, tourné vers le livre. L'origine : le bas du pied arrière, sur lequel il bascule."""
    s = p('M-222 0L-206 -76H-178L-196 0ZM-22 0L-34 -76H-4L0 0Z', INK)
    s += p('M-92 -70C-100 -190 -108 -330 -88 -404C-78 -446 -14 -450 0 -408C8 -300 6 -180 0 -62H-92Z', '#a57bf6')+p('M-34 -430C-14 -430 -4 -422 0 -408C8 -300 6 -180 0 -62H-40C-26 -190 -24 -330 -34 -430Z', V)
    s += p('M-232 -168C-240 -204 -226 -214 -200 -212H-84V-150H-232Z', PAP)+p('M-88 -404C-128 -392 -140 -330 -128 -262C-122 -232 -104 -214 -72 -210C-60 -270 -62 -350 -88 -404Z', LIL)
    return s+p('M-240 -62V-226C-244 -266 -186 -270 -182 -234C-150 -226 -110 -228 -46 -226V-62Z', LIL)+p('M-240 -62V-100H-46V-62Z', '#a57bf6')+tr('M-214 -238C-222 -222 -206 -212 -198 -224', VF, 6)+p('M-46 -226H-14L0 -62H-46Z', V)
def plan1718(t):
    """La page se tourne ; il bondit : personne. Le fauteuil bascule comme si quelqu'un s'enfuyait, la lampe s'éteint."""
    T1, T2 = 46.84, 47.12; b = _f(46.40, T1, t); an = 90*b**2.1-abs(amorti(t-T1, 9, 8, 22)); noir = sort(T2, T2+.1, t); ec = 1-noir if t < 46.97 or t > 47.02 else .25
    s = R(-900, -900, 2400, 1180, '#120b22')+rayons()+g('translate(1174 0)', clip('M-34 -400H700V1190H-34Z', rayons()))+R(-900, -900, 2400, 1170, '#120b22', round(.42*rampe(45.6, 46.7, t), 3))+R(-600, 1170, 1800, 1900, VF)+R(-600, 1170, 1800, 1186, V)
    a = 2.5*S(1.3*t)+(9*math.exp(-(t-T1)*1.6)*S(8*(t-T1)) if t > T1 else 0)
    lx = 540+a*8; s += p(poly([(lx-70, 250), (lx+70, 250), (900+a*14, 1300), (180+a*14, 1300)]), PAP, op=round(.17*ec, 3))
    # le pupitre et le livre ; une page se lève et passe
    s += p('M505 1000H575L600 1330H480Z', INK)+p('M270 1010L330 880H750L810 1010Z', INK)+R(270, 1006, 810, 1032, INK)+tr('M270 1012H810', V, 7)
    k = douce(45.0, 46.2, t); th = math.pi*(mix(.10, 1, k)+.03*S(3*t)*(1-k))
    s += p('M540 1000C470 966 370 970 296 992L352 852C420 836 490 838 540 862Z', PAP)+p('M540 1000C610 966 710 970 784 992L728 852C660 836 590 838 540 862Z', PAP)+p('M540 1000C522 990 506 984 488 980L506 846C520 850 532 856 540 862Z', LIL)
    for sg in (-1, 1): s += ''.join(tr(f'M{540+sg*52} {884+i*22-3}Q{540+sg*120} {872+i*22} {540+sg*(182+i*9)} {880+i*22}', VF, 5) for i in range(5))
    if 44.75 <= t: s += g('translate(390 928) rotate(68) scale(.62 .40) translate(-40 50)', p(PD, V)+tr('M88 -104C62 -100 34 -84 18 -60', LIL, 6)) if k < .97 else ''
    f = lambda u, w: (540+C(th)*u*mix(188, 244, w), mix(862, 1000, w)-S(th)*u*mix(210, 270, w)-34*S(math.pi*u)*(.5+.5*S(th))*(1 if th < 1.57 else .6)-10*u)
    P = [f(u, 0) for u in np.linspace(0, 1, 12)]+[f(u, 1) for u in np.linspace(1, 0, 12)]; s += p(poly(P), '#fffaf0' if th < 1.57 else LIL)+fil([f(u, 1) for u in np.linspace(0, 1, 12)], VF, 5)+fil([f(1, w) for w in np.linspace(0, 1, 4)], VF, 5)
    s += tr(f'M540 -300L{lx:.0f} 170', INK, 9)+p(f'M{lx-104:.0f} 252C{lx-96:.0f} 190 {lx-50:.0f} 160 {lx:.0f} 158C{lx+50:.0f} 160 {lx+96:.0f} 190 {lx+104:.0f} 252Z', teinte(GF, G, ec))+el(lx, 252, 104, 15, teinte(GN, PAP, ec))
    s += el(1010-110*(1-b)+190*b, 1262, mix(150, 230, b), 15, '#2a1557')+g(f'translate(1010 1258) rotate({an:.2f})', fauteuil())
    if noir: s += R(-900, -900, 2400, 2400, VN, round(.72*noir, 3))
    # un seul recul : la page retombe, on s'éloigne, le fauteuil entre dans l'image
    r_ = rampe(45.6, 46.85, t); ZF = .79; z = zoom(mix(1.32, 1.5, _f(43.68, 46.44, t)), ZF, r_); q = max(0, min(1, (1/z-1/1.5)/(1/ZF-1/1.5))) if r_ else 0; cx, cy = mix(540, 800, q), mix(800, 640, q)
    z *= 1+.045*_f(46.7, 47.46, t)**1.5
    return fond(INK)+g(f'translate(540 680) scale({z:.4f}) translate({-cx} {-cy})', s)+(petale(t) if 44.05 <= t < 44.75 else '')


def dessin2(t):
    if 20.5 <= t < 23.72: return plan78(t)
    if 38.3 <= t < 39.2: return plan1415(t)
    if 39.2 <= t < 44.05: return plan1516(t)
    if 44.05 <= t < 47.46: return plan1718(t)
