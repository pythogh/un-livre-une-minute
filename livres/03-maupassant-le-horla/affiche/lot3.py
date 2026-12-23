"""Livre 3 · 19 à 25 (le Brésil, le banquet, la carafe au chapeau, la buée, la glace) et 27 à 32 (le feu, les pas, la fin)."""
import sys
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
def plan19(t):
    t0 = 47.48; mo = douce(49.3, 50.25, t); a = 1.4*S(1.5*t); zo = douce(50.12, 50.72, t)
    s = fond(VF)+papier(-270, 1400, -300, 1500, V, 155, 1.29)
    b = p('M96 96L540 74L984 96L996 1290L540 1310L84 1290Z', '#2d1a57', op=.45)+p('M90 70L540 92L990 70V1264L540 1286L90 1264Z', PAP)+p('M540 92L620 88V1282L540 1286Z', '#e6dcf5')
    b += f'<text x="540" y="262" font-family="DejaVu Serif" font-weight="bold" font-size="176" text-anchor="middle" textLength="700" lengthAdjust="spacingAndGlyphs" fill="{INK}">BRÉSIL</text>'
    b += R(150, 306, 930, 316, INK)+R(150, 328, 930, 333, INK)
    b += ''.join(tr(f'M{x} {y}H{x+w}', '#8d7bb0', 9) for y in range(1070, 1230, 30) for x, w in ((150, 210), (420, 210 if y < 1190 else 120), (700, 226)))+''.join(tr(f'M{x} 372H{x+w}', '#8d7bb0', 9) for x, w in ((150, 330), (560, 366)))
    b += clip('M180 420H900V960H180Z', gravure(t)+(p(f'M170 {mix(1000, 470, mo):.0f}'+''.join(f'q30 {-22+8*S(7*t+i)} 60 0t60 0' for i in range(7))+'V980H170Z', G, op=1) if mo else ''))+tr('M180 420H900V960H180Z', INK, 12)
    if mo > .15:                                          # le vert passe le cadre et coule sur la page
        for i, (x, l, w) in enumerate(((236, 250, 30), (330, 130, 22), (468, 290, 36), (610, 170, 24), (742, 320, 34), (850, 150, 26))):
            q = rampe(49.55+i*.05, 50.5, t); s_ = 960+l*q; b += R(x-w, 944, x+w, s_, G)+el(x, s_, w, w*1.2, G)
        b += R(174, 940, 906, 972, G)
    # ses deux mains
    for d in (-1, 1):
        b += g(f'translate({540+d*452} 1010) scale({d} 1)', p(poly(lissage([(-54, -58), (-8, -84), (52, -76), (86, -10), (80, 66), (20, 96), (-40, 74), (-66, 58), (-28, 34), (-70, 20), (-30, -2), (-72, -20), (-34, -34)], 8)), INK)+tr('M-22 34H24M-22 0H26M-26 -34H22', V, 6)+p(poly([(48, 66), (110, 24), (150, 96), (86, 140)]), PAP)+p(poly([(82, 120), (150, 70), (420, 420), (240, 560)]), INK))
    s += g(f'translate({4*S(1.1*t):.1f} {8*S(1.6*t):.1f}) rotate({a*.5:.2f} 540 700)', b)
    z = mix(1, 1.06, _f(t0, 50.1, t))*zoom(1, 5.2, zo); fx, fy = mix(540, 520, zo), mix(680, 760, zo)
    return fond(VF)+g(f'translate(540 680) scale({z:.4f}) translate({-fx:.1f} {-fy:.1f})', s)


def verre(x, y, a, plein, c, k=1.):
    """Un verre penché de a degrés ; le liquide reste horizontal. plein : 1 = plein, 0 = vide."""
    D = 'M-74 -118C-82 -50 -88 40 -66 104Q0 126 66 104C88 40 82 -50 74 -118Z'; r = math.radians(a); h = 118*abs(C(r))+74*abs(S(r)); y0 = mix(h+6, -h*.62, plein)
    liq = g(f'rotate({-a:.2f})', R(-260, y0, 260, 260, c)+R(-260, y0, 260, y0+9, teinte(c, '#ffffff', .5))) if plein > .01 else ''
    return g(f'translate({x:.1f} {y:.1f}) rotate({a:.2f}) scale({k})', p(D, PAP, op=.2)+clip(D, liq)+tr(D, LIL, 9)+el(0, -118, 74, 13, 'none', LIL, 7)+tr('M-54 -84C-60 -20 -62 30 -52 72', PAP, 8))
def plan20(t):
    t0 = 50.54; o = rampe(50.4, 50.98, t); s = fond(VN)+el(540, 470, 330, 330, V)+el(540, 470, 214, 214, PAP)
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
    if t >= 54.96:
        l = sort(55.2, 55.55, t)*(1-.0*t); dy = -138*l+6*S(6*t)*l-700*rampe(56.05, 56.5, tv); rot = mix(-4, 24, l)+4*S(5*t)*l
        s += g(f'translate({540+44*l:.1f} {1230-846+dy:.1f}) rotate({rot:.1f}) scale(2.35)', canotier())
    z = mix(1, 1.05, _f(53.68, 56.1, t)); return g(f'translate(540 760) scale({z:.4f}) translate(-540 -760)', s)


# ------------------------------------------------------------ 23 → 25 : il lui passe une étiquette au col ; elle se retourne, c'est la glace ; son reflet se vide
CADRE = (120, 80, 960, 1240)
def cadre():
    x0, y0, x1, y1 = CADRE; return f'<path fill-rule="evenodd" d="M{x0-46} {y0-46}H{x1+46}V{y1+46}H{x0-46}ZM{x0} {y0}H{x1}V{y1}H{x0}Z" fill="{INK}"/>'+tr(f'M{x0-24} {y0-24}H{x1+24}V{y1+24}H{x0-24}Z', V, 7)
def reflet(t):
    s = R(100, 60, 980, 1300, VF)+papier(-270, 1400, -300, 1040, '#5a30b0', 155, 1.29); tr_ = 1+.018*S(11*t); s += clip('M100 60H980V1040H100Z', el(420, 700, 560*tr_, 560*tr_, V)+el(420, 700, 330*tr_, 330*tr_, LIL))
    s += R(100, 1040, 980, 1300, '#2d1a57')+R(100, 1024, 980, 1042, INK)
    s += g('translate(690 1050) scale(.56)', lit(t, 0, 1, dormeur=0, c1=LIL))
    # lui, dans la glace : une silhouette pleine, qui se vide comme la carafe
    L = mix(330, 1320, douce(60.66, 61.95, t)); b = 5*S(2*t)
    v_ = rampe(60.62, 60.75, t)*(1-rampe(61.62, 61.96, t))                 # l'enveloppe reste, comme du verre
    if L < 1319:
        CO = poly(lissage([(540, 392), (612, 404), (650, 470), (640, 560), (612, 622), (596, 650, 1), (600, 706, 1), (700, 748), (812, 800), (862, 940), (890, 1330, 1), (190, 1330, 1), (218, 940), (268, 800), (380, 748), (480, 706, 1), (484, 650, 1), (468, 622), (440, 560), (430, 470), (468, 404)], 8)); H = p(CO, INK)+el(434, 545, 17, 34, INK)+el(646, 545, 17, 34, INK)
        H += tr('M500 412C470 440 452 480 450 520M560 402C590 420 622 450 630 500', VF, 8)+p('M470 690L540 742L610 690L626 742L556 800H524L454 742Z', PAP)+p('M540 772C500 740 446 752 440 786C446 822 504 828 540 796C576 828 634 822 640 786C634 752 580 740 540 772ZM526 800L486 906L536 880L596 906L556 800Z', V)+tr('M524 830L430 1330M556 830L650 1330', VF, 8)
        H = g(f'translate(0 {b:.1f})', H); w = 9*S(10*t)
        if v_: s += g(f'translate(0 {b:.1f})', p(CO, PAP, op=round(.16*v_, 3))+tr(CO, PAP, 9, round(v_, 2)))
        s += clip(f'M90 {L-w:.1f}Q540 {L+6:.1f} 990 {L+w:.1f}V1330H90Z', H)
        if L > 400:
            hw = float(np.interp(L, [392, 470, 620, 650, 706, 750, 800, 940, 1330], [0, 110, 72, 56, 60, 160, 272, 322, 350])); s += el(540, L+b, hw, 13+hw*.045, VF)
    return s
def plan2325(t):
    x0, y0, x1, y1 = CADRE
    s = fond(VN)+clip(f'M{x0} {y0}H{x1}V{y1}H{x0}Z', reflet(t)+p(f'M{x0} 760L{x1} 250V420L{x0} 930Z', PAP, op=.10)+p(f'M{x0} 980L{x1} 470V520L{x0} 1030Z', PAP, op=.10))+cadre()
    s += bras_bougie(300-420*(1-sort(58.95, 59.6, t)), 1010+4*S(2.1*t)+3*S(13*t)*rampe(61, 61.4, t), t, 2*S(2*t))
    z = mix(1.0, 1.05, _f(59.7, 62.18, t)); return g(f'translate(540 680) scale({z:.4f}) translate(-540 -680)', s)


# ------------------------------------------------------------ 27 : la maison miniature, les volets, l'allumette ; 28, 29 : la lucarne
def feu(t, x0, x1, y, h, c, n, seed=0):
    P = []; m = n*8
    for i in range(m+1):
        u = i/m; e = S(math.pi*u)**.45; f = abs(S(math.pi*u*n+.6*S(5*t+u*9+seed)))**1.5; P.append((x0+(x1-x0)*u+16*S(7*t+u*21+seed)*f, y-h*e*(.34+.66*f*(.72+.28*S(8*t+u*17+seed)))))
    return p(poly([(x0, y+4)]+P+[(x1, y+4)]), c)
def coiffe(): return p('M-78 4C-104 -60 -70 -124 0 -128C70 -124 104 -60 78 4C50 -22 -50 -22 -78 4Z', PAP)+p('M-84 6C-60 -34 60 -34 84 6C66 26 44 -2 22 16C6 -4 -8 -4 -22 16C-44 -2 -66 26 -84 6Z', LIL)
def plan2829(t):
    t0 = 68.46; u = _f(t0, 69.96, t); fu = rampe(69.62, 70.2, t); s = fond(VF)
    s += p('M-10 1400V640L540 -160L1090 640V1400Z', VN) if False else ''
    s += R(-10, 520, 1090, 1400, VN)+''.join(p(f'M{x-62} {y}Q{x} {y+66} {x+62} {y}Z', '#2d1a57')+tr(f'M{x-62} {y}Q{x} {y+66} {x+62} {y}', VF, 6) for j, y in enumerate(range(540, 1400, 62)) for x in range(-20+(62 if j % 2 else 0), 1160, 124))
    s += p('M196 1180V470L540 190L884 470V1180Z', PAP)+p('M700 1180V320L884 470V1180Z', LIL)+p('M120 500L540 150L960 500L928 548L540 226L152 548Z', INK)+tr('M196 1180V520M884 1180V520M196 1180H884', INK, 20)
    vi = 'M320 1080V600C320 470 760 470 760 600V1080Z'; s += p('M288 1112V600C288 428 792 428 792 600V1112Z', INK)
    d = p(vi, G)+el(540, 1080, 330, 240+18*S(9*t), LIL)
    for x, k, ph in ((430, 1.0, 0), (655, .92, 1.6)):
        y = 830+7*S(13*t+ph); d += g(f'translate({x+9*S(7*t+ph):.1f} {y:.1f}) scale({k})', p(poly(lissage([(-150, 300, 1), (-128, 130), (-46, 86), (-34, 40), (34, 40), (46, 86), (128, 130), (150, 300, 1)], 8)), INK)+el(0, -10, 62, 78, INK)+g('translate(0 -28)', coiffe())+p('M-60 118L0 170L60 118L74 146L0 214L-74 146Z', PAP))
    # des paumes contre la vitre
    for x, ph in ((374, 0), (548, 2.1), (722, 1.1)):
        k = .5+.5*S(17*t+ph); y = 928-30*k; d += p(poly([(x-15, y+20), (x+15, y+20), (x+22, 1100), (x-22, 1100)]), INK)+el(x, y, 27, 31, INK)+''.join(tr(f'M{x+q*.7:.0f} {y-14:.0f}L{x+q*1.35:.0f} {y-58+abs(q)*.6:.0f}', INK, 12) for q in (-26, -9, 9, 26))
    s += clip(vi, d)+tr('M540 494V1080M320 770H760', INK, 15)
    s += feu(t, -160, 1240, 1400, 300+260*u, V, 7, 1)+feu(t+.5, -160, 1240, 1410, 170+190*u, LIL, 8, 3)+feu(t+.8, -160, 1240, 1420, 90+90*u, PAP, 9, 6)
    if fu:                                                 # la fumée monte et couvre tout ; une coiffe s'envole
        y = mix(1560, -170, fu); s += p(f'M-60 {y:.0f}'+''.join(f'q{62} {-150-30*S(5*t+i*2):.0f} 124 {(-1)**i*20}' for i in range(10))+'V1500H-60Z', INK)+''.join(el(60+i*170, y+170+40*S(3*t+i), 84, 70, '#2a2430') for i in range(7))
    v = _f(69.82, 70.44, t)
    if v: s += g(f'translate({560+70*S(5*v):.0f} {980-820*v:.0f}) rotate({-20+60*v:.0f}) scale(1.35)', coiffe())
    z = mix(1, 1.09, _f(t0, 70.44, t)); return g(f'translate(540 720) scale({z:.4f}) translate(-540 -720)', s)


# ------------------------------------------------------------ 30 : les pas dans la cendre ; 31 : ils deviennent la dernière ligne ; 32 : la carafe
JX, JY = 1385, 1282
def vue(t): return mix(1.0, 1.05, _f(77.5, 80.5, t)), 540, 700
VISAGE = [(31, 66, 1), (22, 84), (20, 100), (27, 114, 1), (15, 134), (3, 150), (9, 158), (24, 161, 1), (18, 171), (20, 178), (26, 181, 1), (21, 188), (24, 197), (28, 203), (22, 214), (27, 230), (46, 239), (76, 233), (92, 226, 1), (94, 300, 1), (176, 300, 1), (166, 222), (184, 206, 1), (192, 170), (198, 122), (190, 66), (158, 16), (108, -6), (58, -4), (28, 18), (15, 46, 1), (27, 52), (40, 52, 1)]
def buveur(t):
    """L'ombre de l'homme qui boit, de profil, tourné à gauche. L'origine : le bout du nez en x, le haut du crâne en y."""
    b = douce(79.3, 79.88, t); v = douce(79.78, 80.4, t); a = 9*v; r = math.radians(a); PX, PY = 130, 240
    tourne = lambda x, y: (PX+(x-PX)*C(r)-(y-PY)*S(r), PY+(x-PX)*S(r)+(y-PY)*C(r))
    lx, ly = tourne(17, 181); gx, gy = mix(20, lx, b), mix(330, ly, b); w = 4+46*v; q = math.radians(w)   # le bord du verre vient aux lèvres, puis le verre bascule
    s = p(poly(lissage([(98, 262, 1), (66, 300), (40, 356), (36, 430), (48, 640, 1), (420, 640, 1), (380, 340), (300, 288), (176, 262, 1)], 8)), VN)+g(f'rotate({a:.2f} {PX} {PY})', p(poly(lissage(VISAGE, 8)), VN))+p('M88 246L182 246L190 282L84 282Z', VN)
    ve = 'M-74 0L-64 104H-10L0 0Z'
    s += g(f'translate({gx:.1f} {gy:.1f}) rotate({w:.1f})', p(ve, VF)+clip(ve, g(f'rotate({-w:.1f})', R(-200, mix(26, mix(7, 26, _f(80.0, 80.5, t)), rampe(79.78, 80.0, t)), 200, 260, G)))+tr(ve, VN, 8))
    hx, hy = gx-34*C(q)-98*S(q), gy-34*S(q)+98*C(q); e = pli((160, 350), (hx+6, hy+10), 168, 176, -1)
    return s+membre([(160, 350), e, (hx+6, hy+10)], (54, 42, 27), VN)+g(f'translate({hx:.1f} {hy:.1f}) rotate({w*.8:.1f}) scale(.86)', p(poly(lissage([(-44, -20), (-10, -26), (34, -22), (44, 6), (24, 34), (-16, 34), (-46, 14)], 8)), VN))
def plan32(t):
    z, cx, cy = vue(t); s = R(-600, -300, 2600, 960, VN)+papier(-540, 2400, -300, 960, '#2d1a57'); x = 250+6*(t-77)+120*rampe(77.2, 79.6, t)
    PA = poly([(x, -40), (x+640, -140), (x+760, 960), (x+120, 960)]); s += clip('M-600 -300H2600V960H-600Z', p(PA, V))
    om = rampe(78.95, 79.5, t)
    if om:                                                 # « ou folie » : son ombre à lui, qui boit
        s += clip('M-600 -300H2600V960H-600Z', clip(PA, g(f'translate({mix(1180, 880, om):.1f} 386)', buveur(t))))
    s += p(poly([(x+300, -100), (x+330, -104), (x+450, 960), (x+420, 960)]), VN)+p(poly([(x+44, 340), (x+696, 300), (x+700, 332), (x+48, 372)]), VN)
    s += R(-600, 914, 2600, 960, VF)+R(-600, 960, 2600, 1500, INK)
    s = g(f'translate(540 640) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})', s); dx = (cx-1290)*0+(cx-540)*0
    a = R(-900, 1092, 3200, 2600, INK)+R(-900, 1092, 3200, 1106, VF)+''.join(tr(f'M-900 {y}H{400+i*90}M{560+i*70} {y+16}H3200', VN, 5, .7) for i, y in enumerate((1150, 1215, 1300, 1395)))
    u = -640
    for i, d in enumerate((77.95, 78.45, 78.95, 79.4, 79.85)): u += ((-480, -372, -262, -140, -10)[i]-(-640, -480, -372, -262, -140)[i])*rampe(d, d+.5, t)
    a += p('M380 1150C300 1160 100 1200 -60 1260H300C480 1230 640 1190 700 1150Z', '#0d0a11')+g('translate(540 1150)', carafe(u, t, 0))
    return fond(INK)+s+g(f'translate(540 640) scale({z:.4f}) translate({-cx:.1f} {-cy:.1f})', a)
def empreinte(x, y, a, k, c, e=.62, r=1.):
    return g(f'translate({x:.1f} {y:.1f}) scale({k:.3f} {k*e:.3f}) rotate({a:.1f})', p(poly(lissage([(-46*r, -10), (-40*r, 14), (-8, 12), (24*r, 24), (50*r, 12), (52*r, -12), (22*r, -24), (-10, -12), (-34*r, -18)], 8)), c)+(''.join(el(66-abs(q)*3-(5 if q > 1 else 0), q*10, 8 if q > -2 else 11, 5.5 if q > -2 else 8, c) for q in (-2, -1, 0, 1, 2)) if r > .4 else ''))
def dessin3(t):
    if 47.46 <= t < 50.52: return plan19(t)
    if 50.52 <= t < 53.66: return plan20(t)
    if 53.66 <= t < 56.08: return plan2122(t)
    if 56.08 <= t < 61.99: return plan2325(t)
    if 69.02 <= t < 70.42: return plan2829(t)
    if t >= 77.5: return plan32(t)
