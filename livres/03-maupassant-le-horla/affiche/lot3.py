"""Livre 3 · 19 à 25 (le Brésil, le banquet, la carafe au chapeau, la buée, la glace) et 27 à 32 (le feu, les pas, la fin)."""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from lot2 import *
from pilotes import S, R, _f, _c
C = math.cos


# ------------------------------------------------------------ 19 : l'épidémie déborde de la gravure ; 20 : le banquet des invisibles
def palme(x, y, h, t, c, k=1.):
    s = tr(f'M{x} {y}Q{x+h*.16:.0f} {y-h*.5:.0f} {x+h*.08:.0f} {y-h:.0f}', c, 13*k); X, Y = x+h*.08, y-h
    for a in (-165, -135, -100, -60, -28, 5, 185):
        r_ = math.radians(a+4*S(1.8*t+a)); l = 120*k; ex, ey = X+l*C(r_), Y+l*S(r_)*.8+34*k; mx, my = X+l*.55*C(r_), Y+l*.7*S(r_)-16*k
        s += p(f'M{X:.0f} {Y:.0f}Q{mx:.0f} {my-14*k:.0f} {ex:.0f} {ey:.0f}Q{mx:.0f} {my+16*k:.0f} {X:.0f} {Y:.0f}Z', c)
    return s
def gravure(t):
    s = R(180, 420, 900, 960, LIL)+el(690, 560, 66, 66, PAP)
    s += p('M180 760C230 700 260 720 300 640C330 560 352 500 392 498C440 500 452 600 480 680C520 640 560 610 606 640C660 680 700 700 760 690C820 660 860 700 900 690V960H180Z', V)+p('M392 498C440 500 452 600 480 680L470 760H420C430 660 420 560 392 498Z', VF)
    r = random.Random(3); x = 186
    while x < 890:
        w = r.randint(58, 88); h = r.randint(96, 190); s += R(x, 900-h, x+w-6, 960, r.choice((PAP, PAP, '#e4d8f8')))+p(f'M{x-5} {900-h}L{x+w/2-3} {900-h-34}L{x+w-1} {900-h}Z', VF)
        for a in range(2):
            for b in range(int(h//52)): s += R(x+12+a*(w-6)/2, 900-h+18+b*50, x+12+a*(w-6)/2+13, 900-h+42+b*50, INK)
        x += w
    return s+palme(236, 960, 250, t, INK, .8)+palme(820, 960, 330, t, INK, .9)
LEVE = 47.16, 48.62        # il lève le journal devant lui, dans la même bibliothèque
def plan19(t):
    """La bibliothèque du 18 ne bouge pas ; le journal monte du bas du cadre, tenu à deux mains."""
    t0 = 47.48; mo = douce(49.3, 50.25, t); a = 1.4*S(1.5*t); zo = douce(50.12, 50.72, t)
    s = plan1718(t); lv = rampe(*LEVE, t)
    b = p('M96 96L540 74L984 96L996 1290L540 1310L84 1290Z', '#2d1a57', op=.45)+p('M90 70L540 92L990 70V1264L540 1286L90 1264Z', PAP)+p('M540 92L620 88V1282L540 1286Z', '#e6dcf5')
    b += f'<text x="540" y="262" font-family="DejaVu Serif" font-weight="bold" font-size="176" text-anchor="middle" textLength="700" lengthAdjust="spacingAndGlyphs" fill="{INK}">BRÉSIL</text>'
    b += R(150, 306, 930, 316, INK)+R(150, 328, 930, 333, INK)
    b += ''.join(tr(f'M{x} {y}H{x+w}', '#8d7bb0', 9) for y in range(1070, 1230, 30) for x, w in ((150, 210), (420, 210 if y < 1190 else 120), (700, 226)))+''.join(tr(f'M{x} 372H{x+w}', '#8d7bb0', 9) for x, w in ((150, 330), (560, 366)))
    b += clip('M180 420H900V960H180Z', gravure(t)+(p(f'M170 {mix(1000, 470, mo):.0f}'+''.join(f'q30 {-22+8*S(7*t+i)} 60 0t60 0' for i in range(7))+'V980H170Z', G, op=1) if mo else ''))+tr('M180 420H900V960H180Z', INK, 12)
    if t > 49.6:                                          # le vert passe le cadre et coule sur la page : chaque goutte part de derrière l'eau
        for i, (x, l, w) in enumerate(((236, 250, 30), (330, 130, 22), (468, 290, 36), (610, 170, 24), (742, 320, 34), (850, 150, 26))):
            q = rampe(49.7+i*.04, 50.5, t); s_ = mix(948-1.2*w, 960+l, q); b += (R(x-w, 930, x+w, s_, G) if s_ > 930 else '')+(el(x, round(s_, 1), w, w*1.2, G) if q else '')
        e = rampe(49.6, 50.0, t); b += R(186-12*e, 940, 894+12*e, 948+24*e, G)
    # ses deux mains
    for d in (-1, 1):
        pc, b_ = effile([(92, 84), (22, 26), (-46, -46)], (40, 33, 26, 18))      # le pouce devant, les doigts derrière la page
        b += g(f'translate({540+d*428} 1120) scale({d} 1)', p(poly(lissage([(20, 128, 1), (58, 240), (70, 480, 1), (420, 480, 1), (300, 240), (190, 90, 1)], 8)), INK)+p(poly(lissage([(20, 128, 1), (44, 200), (54, 300), (70, 480, 1), (130, 480, 1), (96, 280), (70, 116, 1)], 8)), OMB)
            +p('M10 104C30 124 40 140 46 160L210 96L170 30Z', PAP)+p('M10 104C30 124 40 140 46 160L84 145L56 88Z', '#a98aee')+el(100, 108, 8, 8, V)
            +p(poly(lissage([(30, 0), (56, -22), (100, -28), (160, -10), (190, 50), (120, 104), (56, 130), (22, 106), (16, 60)], 8)), INK)+p(pc, INK)+el(*b_, b_[2], INK)+tr('M-14 -46C6 -30 24 -12 38 10', TRT, 5))
    s += g(f'translate({4*S(1.1*t):.1f} {8*S(1.6*t)+1400*(1-lv):.1f}) rotate({a*.5+5*(1-lv):.2f} 540 700)', b) if lv else ''
    z = mix(1, 1.06, _f(t0, 50.1, t))*zoom(1, 5.2, zo); fx, fy = mix(540, 520, zo), mix(680, 760, zo)
    return fond(VF)+g(f'translate(540 680) scale({z:.4f}) translate({-fx:.1f} {-fy:.1f})', s)


def verre(x, y, a, plein, c, k=1.):
    """Un verre penché de a degrés ; le liquide reste horizontal. plein : 1 = plein, 0 = vide."""
    D = 'M-74 -118C-82 -50 -88 40 -66 104Q0 126 66 104C88 40 82 -50 74 -118Z'; r = math.radians(a); h = 118*abs(C(r))+74*abs(S(r)); y0 = mix(h+6, -h*.62, plein)
    liq = g(f'rotate({-a:.2f})', R(-260, y0, 260, 260, c)+R(-260, y0, 260, y0+9, teinte(c, '#ffffff', .5))) if plein > .01 else ''
    return g(f'translate({x:.1f} {y:.1f}) rotate({a:.2f}) scale({k})', p(D, PAP, op=.2)+clip(D, liq)+tr(D, LIL, 9)+el(0, -118, 74, 13, 'none', LIL, 7)+tr('M-54 -84C-60 -20 -62 30 -52 72', PAP, 8))
def plan20(t):
    t0 = 50.54; o = rampe(50.5, 51.04, t); s = fond(VN)+el(540, 470, 330, 330, V)+el(540, 470, 214, 214, PAP)
    s += palme(70, 980, 760, t, GN, 2.0)+palme(1010, 980, 640, t, GN, 1.9)
    for x in (165, 415, 665, 915): s += p(f'M{x-92} 1010V716C{x-92} 640 {x+92} 640 {x+92} 716V1010H{x+62}V728C{x+58} 690 {x-58} 690 {x-62} 728V1010Z', INK)+''.join(R(x+d-6, 690, x+d+6, 1010, INK) for d in (-26, 26))+tr(f'M{x-92} 720C{x-88} 640 {x+88} 640 {x+92} 720', VF, 7)
    s += p('M-10 970H1090V1400H-10Z', PAP)+p('M-10 1024'+''.join(f'q{27} {64} 55 0' for _ in range(20))+'V1400H-10Z', LIL)+R(-10, 966, 1090, 980, '#ffffff')
    for i, (x, c, d, sg) in enumerate(((165, G, 52.3, 1), (415, '#fffaf0', 52.95, -1), (665, G, 52.42, 1), (915, '#fffaf0', 53.05, -1))):
        l = douce(50.95+i*.07, 51.6+i*.07, t); b = rampe(d-.3, d+.3, t); f = 1-rampe(d, d+.52, t)
        y = mix(866, 560+(i % 2)*40, l)+10*S(2.6*t+i*1.7)*l; s += el(x, 992, 60*(1-.5*l), 11, '#b9a3dc', op=.8)+verre(x+sg*16*b, y-30*b, sg*mix(4*S(2.2*t+i)*l, 66, b), f, c)
    if o < 1: s += p(f'M-10 {mix(-40, 1420, o):.0f}'+''.join(f'q46 {-24+10*S(9*t+i)} 92 0t92 0' for i in range(7))+'V1420H-10Z', G)
    z = mix(1.02, 1.08, _f(t0, 53.68, t)); return g(f'translate(540 680) scale({z:.4f}) translate(-540 -680)', s)


# ------------------------------------------------------------ 21 : le bateau est dans la carafe ; 22 : la carafe lui rend son salut
def plan2122(t, tv=None, seul=False):
    tv = tv or t
    s = fond(V)+papier(-270, 1400, -300, 1130, '#8f5bec', 155, 1.29); x = 210+14*(t-53.7); s += p(poly([(x, -40), (x+640, -140), (x+760, 1120), (x+120, 1120)]), LIL)+p(poly([(x+300, -100), (x+330, -104), (x+450, 1120), (x+420, 1120)]), V)+p(poly([(x+44, 380), (x+696, 340), (x+700, 372), (x+48, 412)]), V)
    s += R(-10, 1110, 1090, 1400, INK)+R(-10, 1110, 1090, 1124, VF)+p('M380 1230C300 1240 100 1290 -60 1340H300C480 1320 640 1280 700 1230Z', '#0d0a11')
    if seul: return g('translate(540 760) scale(1.05) translate(-540 -760)', s)
    u = -232; ro = 5*S(2.3*tv); q = clip(CAR, g(f'translate({26-16*(tv-53.7)*.6:.1f} {u+4:.1f}) rotate({ro:.2f}) scale(.232)', navire(tv)))
    s += g('translate(540 1230)', q+carafe(u, tv, 0, houle=1.6)+clip(CAR, ''.join(tr(f'M{-250+((i*90+70*tv)%480):.0f} {u+34+i*30}h{60+i*8}', PAP, 6, .8) for i in range(5))))
    if t >= 54.64:                                         # le canotier tombe sur la carafe, puis la salue
        l = sort(55.2, 55.55, t)*(1-.0*t); dy = -900*(1-_f(54.62, 54.96, t)**2)-abs(amorti(t-54.96, 16, 14, 26))-138*l+6*S(6*t)*l-700*rampe(56.05, 56.5, tv); rot = mix(-4, 24, l)+4*S(5*t)*l
        s += g(f'translate({540+44*l:.1f} {1230-846+dy:.1f}) rotate({rot:.1f}) scale(2.35)', canotier())
    z = mix(1, 1.05, _f(53.68, 56.1, t)); return g(f'translate(540 760) scale({z:.4f}) translate(-540 -760)', s)


# ------------------------------------------------------------ 20 → 21 : un verre vide se redresse et devient la carafe ; elle se remplit, le bateau remonte avec l'eau
_vb = np.array(bez('M-74 -118C-82 -50 -88 40 -66 104Q0 126 66 104C88 40 82 -50 74 -118', 300)); _VE = contour(_vb-(0, 112), 140); _CA = contour(_c, 140)
A21, B21 = 53.08, 54.62
def plan2021(t):
    """Le banquet s'en va sous la table et sur les côtés ; l'anneau violet devient le mur, la lune sa fenêtre."""
    z1, z2 = mix(1.02, 1.08, _f(50.54, 53.68, t)), mix(1, 1.05, _f(53.68, 56.1, t)); E1 = lambda q: g(f'translate(540 680) scale({z1:.4f}) translate(-540 -680)', q); E2 = lambda q: g(f'translate(540 760) scale({z2:.4f}) translate(-540 -760)', q)
    m = rampe(A21, 54.05, t); d = rampe(53.12, 53.95, t); cy = 680+z1*(470-680)
    s = fond(VN)+E1(g(f'translate({-420*d:.0f} 0)', palme(70, 980, 760, t, GN, 2.0))+g(f'translate({420*d:.0f} 0)', palme(1010, 980, 640, t, GN, 1.9)))
    rr = zoom(330*z1, 1500, m); s += el(540, round(cy, 1), round(rr, 1), round(rr, 1), V)+(clip(rond(540, cy, rr), E2(g('', papier(-270, 1400, -300, 1130, '#8f5bec', 155, 1.29), round(m, 3)))) if m else '')
    x = 210+14*(t-53.7); T2 = lambda P: [(540+z2*(a-540), 760+z2*(b-760)) for a, b in P]; a_ = np.linspace(-math.pi/2, 1.5*math.pi, 200)[:-1]
    Q4 = T2([(x, -40), (x+640, -140), (x+760, 1120), (x+120, 1120)]); mx, my = np.mean(Q4, 0); RO, FE = [], []      # chaque point de la lune part tout droit vers le bord de la fenêtre
    for q in a_:
        dx, dy = C(q), S(q); r_ = min(u for (x0, y0), (x1, y1) in zip(Q4, Q4[1:]+Q4[:1]) for de in (dx*(y1-y0)-dy*(x1-x0),) if abs(de) > 1e-9 for u, w in ((((x0-mx)*(y1-y0)-(y0-my)*(x1-x0))/de, ((x0-mx)*dy-(y0-my)*dx)/de),) if u > 0 and -1e-6 <= w <= 1+1e-6)
        RO.append((540+214*z1*dx, cy+214*z1*dy)); FE.append((mx+r_*dx, my+r_*dy))
    q = mix(np.array(RO), np.array(FE), m); s += p(poly(q), teinte(PAP, LIL, m))
    if m > .5: s += clip(poly(q), E2(g('', p(poly([(x+300, -100), (x+330, -104), (x+450, 1120), (x+420, 1120)]), V)+p(poly([(x+44, 380), (x+696, 340), (x+700, 372), (x+48, 412)]), V), round(rampe(.5, 1, m), 3))))
    # les chaises et les trois autres verres descendent derrière la table
    ch = ''.join(p(f'M{a-92} 1010V716C{a-92} 640 {a+92} 640 {a+92} 716V1010H{a+62}V728C{a+58} 690 {a-58} 690 {a-62} 728V1010Z', INK)+''.join(R(a+e-6, 690, a+e+6, 1010, INK) for e in (-26, 26))+tr(f'M{a-92} 720C{a-88} 640 {a+88} 640 {a+92} 720', VF, 7) for a in (165, 415, 665, 915))
    ve = ''; b3 = None
    for i, (a, c, e, sg) in enumerate(((165, G, 52.3, 1), (415, '#fffaf0', 52.95, -1), (665, G, 52.42, 1), (915, '#fffaf0', 53.05, -1))):
        b = rampe(e-.3, e+.3, t); f = 1-rampe(e, e+.52, t); y = 560+(i % 2)*40+10*S(2.6*t+i*1.7)
        if i == 2: b3 = (a+sg*16*b, y-30*b, sg*66*b)
        else: ve += g(f'translate(0 {760*rampe(53.3+.06*i, 54.1+.06*i, t):.0f})', verre(a+sg*16*b, y-30*b, sg*mix(4*S(2.2*t+i), 66, b), f, c))
    s += E1(g(f'translate(0 {520*d:.0f})', ch)+ve)
    s += E2(R(-60, 1110, 1140, 1500, INK)+R(-60, 1110, 1140, 1124, VF)+p('M380 1230C300 1240 100 1290 -60 1340H300C480 1320 640 1280 700 1230Z', '#0d0a11', op=round(rampe(53.8, 54.5, t), 3)))
    s += E1(g(f'translate(0 {470*d:.0f})', p('M-60 970H1140V1500H-60Z', PAP)+p('M-65 1024'+''.join('q27 64 55 0' for _ in range(22))+'V1500H-65Z', LIL)+R(-60, 966, 1140, 980, '#ffffff')+''.join(el(a, 992, 30, 11, '#b9a3dc', op=round(.8*(1-d), 3)) for a in (165, 415, 665, 915))))
    # le verre du milieu : il se redresse, grandit, se pose
    k = rampe(53.3, 54.12, t); an = b3[2]*(1-rampe(A21, 53.62, t)); gx, gy = 540+z1*(b3[0]-540), 680+z1*(b3[1]-680); bx, by = mix(gx, 540, k), mix(gy+112*z1, 760+z2*(1230-760), k)
    F = mix(_VE*z1, _CA*z2, k); F[:, 0] += 0; D_ = poly(F); ho = mix(-230*z1, -852*z2, k); rx = mix(74*z1, 100*z2, k); e = rampe(54.12, B21, t)
    u = mix(-6, -232, rampe(53.95, B21, t)); ro = 5*S(2.3*t); W = ''
    if k > .75: W = g(f'scale({z2:.4f})', g(f'translate({26-16*(t-53.7)*.6:.1f} {u+4+330*(1-rampe(53.95, 54.55, t)):.1f}) rotate({ro:.2f}) scale(.232)', navire(t))) 
    o = p(D_, G, op=.13)+p(D_, PAP, op=round(.2*(1-k), 3))+clip(D_, W+(g(f'scale({z2:.4f})', re.sub(r'<path d="M-170 0 C-290[^>]*stroke-width="9"[^>]*/>', '', carafe(u, t, 0, houle=1.6))+''.join(tr(f'M{-250+((i*90+70*t)%480):.0f} {u+34+i*30}h{60+i*8}', PAP, 6, .8) for i in range(5) if u+34+i*30 < -20)) if k == 1 else ''))
    o += tr(D_, LIL, 9*mix(z1, z2, k))+el(0, round(ho, 1), round(rx, 1), round(mix(13*z1, 15*z2, k), 1), 'none', LIL, 8)
    if k < 1: o += tr(f'M{mix(-54, -292, k):.0f} {mix(-196, -345, k):.0f}C{mix(-60, -300, k):.0f} {mix(-132, -260, k):.0f} {mix(-62, -288, k):.0f} {mix(-82, -170, k):.0f} {mix(-52, -250, k):.0f} {mix(-40, -112, k):.0f}', PAP, mix(8, 13, k))
    else: o += g(f'scale({z2:.4f})', el(0, -852, 100, 15, 'none', LIL, 8)+tr('M-292 -345C-300 -260 -288 -170 -250 -112', PAP, 13)+tr('M-36 -770V-640', PAP, 9, round(e, 2))+tr('M262 -210C250 -150 228 -106 196 -76', PAP, 7, round(.7*e, 2))+p('M-168 -4C-90 -34 90 -34 168 -4C90 14 -90 14 -168 -4Z', LIL, op=round(.55*e, 2)))
    return s+g(f'translate({bx:.1f} {by:.1f}) rotate({an:.2f} 0 {-112*z1:.1f})', o)


# ------------------------------------------------------------ 23 → 25 : il lui passe une étiquette au col ; elle se retourne, c'est la glace ; son reflet se vide
CADRE = (120, 80, 960, 1240)
def cadre():
    x0, y0, x1, y1 = CADRE; return f'<path fill-rule="evenodd" d="M{x0-46} {y0-46}H{x1+46}V{y1+46}H{x0-46}ZM{x0} {y0}H{x1}V{y1}H{x0}Z" fill="{INK}"/>'+tr(f'M{x0-24} {y0-24}H{x1+24}V{y1+24}H{x0-24}Z', V, 7)
CHAP = 'M-66 0Q0 14 66 0L62 -14H40L37 -52Q0 -58 -37 -52L-40 -14H-62Z'      # le canotier, en silhouette
def reflet(t):
    s = R(100, 60, 980, 1300, VF)+papier(-270, 1400, -300, 1040, '#5a30b0', 155, 1.29); tr_ = 1+.018*S(11*t); s += clip('M100 60H980V1040H100Z', el(420, 700, 560*tr_, 560*tr_, V)+el(420, 700, 330*tr_, 330*tr_, LIL))
    s += R(100, 1040, 980, 1300, '#2d1a57')+R(100, 1024, 980, 1042, INK)
    s += g('translate(690 1050) scale(.56)', lit(t, 0, 1, dormeur=0, c1=LIL))
    # lui, dans la glace : une silhouette pleine, qui se vide comme la carafe
    L = mix(250, 1320, douce(60.62, 61.95, t)); coiffe_ = lambda q: g('translate(540 452) rotate(-4) scale(3.15)', q); b = 5*S(2*t)
    v_ = rampe(60.62, 60.75, t)*(1-rampe(61.62, 61.96, t))                 # l'enveloppe reste, comme du verre
    if L < 1319:
        CO = poly(lissage([(540, 392), (612, 404), (650, 470), (640, 560), (612, 622), (596, 650, 1), (600, 706, 1), (700, 748), (812, 800), (862, 940), (890, 1330, 1), (190, 1330, 1), (218, 940), (268, 800), (380, 748), (480, 706, 1), (484, 650, 1), (468, 622), (440, 560), (430, 470), (468, 404)], 8)); H = p(CO, INK)+el(434, 545, 17, 34, INK)+el(646, 545, 17, 34, INK)
        H += tr('M500 412C470 440 452 480 450 520M560 402C590 420 622 450 630 500', VF, 8)+p('M470 690L540 742L610 690L626 742L556 800H524L454 742Z', PAP)+p('M540 772C500 740 446 752 440 786C446 822 504 828 540 796C576 828 634 822 640 786C634 752 580 740 540 772ZM526 800L486 906L536 880L596 906L556 800Z', V)+tr('M524 830L430 1330M556 830L650 1330', VF, 8)
        H = g(f'translate(0 {b:.1f})', H+coiffe_(canotier())); w = 9*S(10*t)
        if v_: s += g(f'translate(0 {b:.1f})', p(CO, PAP, op=round(.16*v_, 3))+tr(CO, PAP, 9, round(v_, 2))+coiffe_(p(CHAP, PAP, op=round(.16*v_, 3))+tr(CHAP, PAP, 2.8, round(v_, 2))))
        s += clip(f'M90 {L-w:.1f}Q540 {L+6:.1f} 990 {L+w:.1f}V1330H90Z', H)
        if L > 400:
            hw = float(np.interp(L, [392, 470, 620, 650, 706, 750, 800, 940, 1330], [0, 110, 72, 56, 60, 160, 272, 322, 350])); s += el(540, L+b, hw, 13+hw*.045, VF)
    return s
def plan2325(t):
    x0, y0, x1, y1 = CADRE
    s = fond(VN)+clip(f'M{x0} {y0}H{x1}V{y1}H{x0}Z', reflet(t)+p(f'M{x0} 760L{x1} 250V420L{x0} 930Z', PAP, op=.10)+p(f'M{x0} 980L{x1} 470V520L{x0} 1030Z', PAP, op=.10))+cadre()
    s += bras_bougie(300-420*(1-sort(58.95, 59.6, t)), 1010+4*S(2.1*t)+3*S(13*t)*rampe(61, 61.4, t), t, 2*S(2*t), lisere=1.)
    z = mix(1.0, 1.05, _f(59.7, 62.18, t)); return g(f'translate(540 680) scale({z:.4f}) translate(-540 -680)', s)


# ------------------------------------------------------------ 27 : la maison miniature, les volets, l'allumette ; 28, 29 : la lucarne
def feu(t, x0, x1, y, h, c, n, seed=0):
    P = []; m = n*8
    for i in range(m+1):
        u = i/m; e = S(math.pi*u)**.45; f = abs(S(math.pi*u*n+.6*S(5*t+u*9+seed)))**1.5; P.append((x0+(x1-x0)*u+16*S(7*t+u*21+seed)*f, y-h*e*(.34+.66*f*(.72+.28*S(8*t+u*17+seed)))))
    return p(poly([(x0, y+4)]+P+[(x1, y+4)]), c)
def coiffe(): return p('M-78 4C-104 -60 -70 -124 0 -128C70 -124 104 -60 78 4C50 -22 -50 -22 -78 4Z', PAP)+p('M-84 6C-60 -34 60 -34 84 6C66 26 44 -2 22 16C6 -4 -8 -4 -22 16C-44 -2 -66 26 -84 6Z', LIL)


# ------------------------------------------------------------ 30 : les pas dans la cendre ; 31 : ils deviennent la dernière ligne ; 32 : la carafe
JX, JY = 1385, 1282
def vue(t): return mix(1.0, 1.05, _f(77.5, 80.5, t)), 540, 700
# la silhouette de la glace (24, 25) ; elle sert aussi d'ombre au 23 et au 32
LUI = [(540, 392), (612, 404), (650, 470), (640, 560), (612, 622), (596, 650, 1), (600, 706, 1), (700, 748), (812, 800), (862, 940), (890, 1330, 1), (190, 1330, 1), (218, 940), (268, 800), (380, 748), (480, 706, 1), (484, 650, 1), (468, 622), (440, 560), (430, 470), (468, 404)]
def plan32(t):
    z, cx, cy = vue(t); s = R(-600, -300, 2600, 960, VN)+papier(-540, 2400, -300, 960, '#2d1a57'); x = 250+6*(t-77)+120*rampe(77.2, 79.6, t)
    PA = poly([(x, -40), (x+640, -140), (x+760, 960), (x+120, 960)]); s += clip('M-600 -300H2600V960H-600Z', p(PA, V))
    s += p(poly([(x+300, -100), (x+330, -104), (x+450, 960), (x+420, 960)]), VN)+p(poly([(x+44, 340), (x+696, 300), (x+700, 332), (x+48, 372)]), VN)
    om = rampe(78.85, 79.9, t)
    if om > 0:                                             # « ou folie » : son ombre à lui se lève derrière la carafe, et respire
        s += g(f'translate(540 {200+760*(1-om):.1f}) scale(1.02 {1.02*(1+.006*S(2.6*t)):.4f}) translate(-540 -392)', p(poly(lissage(LUI, 8)), INK)+el(434, 545, 17, 34, INK)+el(646, 545, 17, 34, INK))
    s += R(-600, 914, 2600, 960, VF)+R(-600, 960, 2600, 1500, INK)
    s = g(f'translate(540 640) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})', s); dx = (cx-1290)*0+(cx-540)*0
    a = R(-900, 1092, 3200, 2600, INK)+R(-900, 1092, 3200, 1106, VF)+''.join(tr(f'M-900 {y}H{400+i*90}M{560+i*70} {y+16}H3200', VN, 5, .7) for i, y in enumerate((1150, 1215, 1300, 1395)))
    u = -640
    for i, d in enumerate((77.95, 78.45, 78.95, 79.4, 79.85)): u += ((-480, -372, -262, -140, -10)[i]-(-640, -480, -372, -262, -140)[i])*rampe(d, d+.5, t)
    a += p('M380 1150C300 1160 100 1200 -60 1260H300C480 1230 640 1190 700 1150Z', '#0d0a11')+g('translate(540 1150)', carafe(u, t, 0))
    return fond(INK)+s+g(f'translate(540 640) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})', a)
def dessin3(t):
    if LEVE[0] <= t < 50.52: return plan19(t)
    if 50.52 <= t < A21: return plan20(t)
    if A21 <= t < B21: return plan2021(t)
    if B21 <= t < 56.08: return plan2122(t)
    if 56.08 <= t < 61.99: return plan2325(t)
    if t >= 77.5: return plan32(t)
