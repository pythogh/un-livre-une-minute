"""Livre 9 · l'eau (18, 19, 31), la fenêtre (22), Amsterdam (23), les éléments du bar, le placard et le tableau (25, 26)."""
from commun import *
from commun import _f

# ------------------------------------------------------------ 13, 14 : les deux sourires deviennent l'arche et son reflet, puis le pont entier. Arche centrale en (540, 700)
# ------------------------------------------------------------ 15 à 17, 20, 21, 30 : sur le trottoir. Réverbère en 700, elle en 850
KC = .43
def xc(t):
    """Où il est. Il s'approche, hésite, passe, puis s'arrête net."""
    a = 90+205*(max(0, min(t, 34.55))-32.0); 
    if t > 34.0: u = min(t, 34.75)-34.0; a = 90+205*2.0+205*(u-u*u/1.5)
    b = a; 
    if t > 35.55: u = t-35.55; b = a+(226*u-226*.35*(1-math.exp(-u/.35)))
    if t > 39.25: u = min(t-39.25, .5); b = a+226*3.7-226*.35+226*(u-u*u)
    return b
def allure(t): x = xc(t); return (x-90)/(472*KC)*2*PI, (t < 34.7 or 35.55 < t < 39.7)
def lui(t, x=None, detail='#2c2523'):
    x = xc(t) if x is None else x; ph, va = allure(t); y = SOL+62
    return el(x, y+2, 80, 12, NN, op=.8)+mets(x, y, KC, profil(ph if va else None, lum=RO, detail=detail, pan=9*S(t*2.1), tete=1.2*S(t*1.5)))


# ------------------------------------------------------------ 18, 19 : l'eau vue d'en haut, un seul rond ; 31 : l'eau lisse
def anneau(x, y, r, e, c, ap=.66, t=0, op=1):
    """Un rond un peu irrégulier, plein puis délié."""
    if e < .4 or r < 2: return ''
    P = lambda R, d: [(x+(R+R*.012*S(5*a+t*2+d))*C(a), y+ap*(R+R*.012*S(4*a-t*1.6+d))*S(a)) for a in [i*PI/36 for i in range(72)]]
    return pair(poly(P(r+e/2, 0))+poly(P(r-e/2, .5)), c, op=op)
RX, RY, T0 = 560, 560, 39.74
def scene_eau(t):
    u = max(0, t-T0); calme = rampe(41.9, 43.2, t); s = fond('#221b1a')
    s += eau(-20, 1400, t*(1-.4*calme), ('#292220', ED, '#191413', '#261f1e'), 11, 120, amp=16*(1-.7*calme), w=(5, 8), l=(90, 170))
    f = 1+3.2*math.exp(-u*.9)*min(1, u*4)*(1-calme)
    s += reflet(760, -20, 1400, 120, t, RO, 13, 34, f, .95)+reflet(760, 0, 1400, 52, t+1.3, RC, 14, 47, f, .95)
    for i in range(6):
        v = u-i*.24; 
        if v <= 0: continue
        r = 330*v**.80; e = (30-3*i)*math.exp(-v*.52)*(1-.0*calme); s += anneau(RX, RY, r+e*.7, e*.8, NN, t=t+i)+anneau(RX, RY, r, e, (EC, ET, EC, EF, ET, EF)[i], t=t+i)
    if u < .8: k = S(PI*min(1, u/.62)); s += ''.join(p(forme([(RX+dx*(.4+u*1.5)-5, RY-h*k), (RX+dx*(.4+u*1.5), RY-h*k-14*k), (RX+dx*(.4+u*1.5)+5, RY-h*k), (RX+dx*(.4+u*1.5), RY-h*k+8*k)]), EC) for dx, h in ((-70, 120), (-34, 190), (6, 240), (44, 170), (82, 110)) if u < .62)
    return s
def scene_eau_lisse(t):
    """31 : le réverbère s'y reflète tout droit ; son reflet à lui s'en va, le jour se lève."""
    j = rampe(74.0, 75.9, t); s = fond(teinte('#22100a', '#a5401a', j)) ; c1 = teinte('#292220', RO, j); c2 = teinte('#191413', RF, j)
    s += rect(-20, -20, 1120, 92, NN)+rect(-20, 72, 1120, 12, EF)
    s += reflet(330, 100, 1400, 92, t*.8, teinte(RO, RC, j), 17, 30, .35)+reflet(330, 100, 1400, 40, t*.8+1, teinte(RC, PA, j), 18, 41, .35)
    x = 640+62*max(0, t-73.0); ph = (x/(472*.62))*2*PI; L = g(f'translate({x:.1f} 96) scale(.62 -.62)', profil(ph, detail=None, c=NN, lum=teinte(ET, RC, j))); h = 34
    for i in range(20): y = 84+i*h; s += clip(f'M-20 {y}H1100V{y+h+.6}H-20Z', dep((2+.55*i)*S(t*2.1+i*.9), 0, L))
    return s+eau(170, 1390, t*.6, (c2, teinte(ED, RC, j)), 19, 26, amp=8, w=(3, 5), l=(60, 200))


# ------------------------------------------------------------ 22 : sa fenêtre, et la flaque
FX, FY = 640, 470
def scene_fenetre(t):
    al = rampe(48.66, 48.74, t)*(1-rampe(50.02, 50.10, t)); s = fond('#1a1514'); lum = teinte('#211b1a', RC, al); mur = '#292220'
    s += rect(-40, -200, 1160, 1190, mur)+''.join(rect(-40, y, 1160, 12, ED)+rect(-40, y+12, 1160, 5, NN) for y in (108, 640))+''.join(tr(f'M-40 {y}H1120', '#241e1c', 4) for y in range(-160, 980, 44))
    for i, x in enumerate((130, 385, 640, 895)):
        for j, y in enumerate((-60, FY-90, 800)):
            on = (x, j) == (640, 1); h = 250 if j < 2 else 190
            s += rect(x-84, y-20, 168, h+30, EF if on and al > .5 else ED)+rect(x-66, y, 132, h, lum if on else '#1c1615')
            if on:
                s += clip(f'M{x-66} {y}h132v{h}h-132Z', (p(f'M{x-66} {y}h132v60l-132 90Z', PA, op=.55*al) if al else '')+mets(x+34-26*rampe(48.6, 49.6, t), y+h+230, .92, clamence(lum=None, detail=None, ruban=None, c=NN if al else '#191413', tete=2*S(t*2), souffle=3*S(t*2.4))))
                s += p(f'M{x-66} {y}h34Q{x-26} {y+130} {x-54} {y+h}h-12Z', RO if al > .5 else '#241d1c')+p(f'M{x+66} {y}h-34Q{x+26} {y+130} {x+54} {y+h}h12Z', RO if al > .5 else '#241d1c')
            s += tr(f'M{x} {y}V{y+h}M{x-66} {y+76}H{x+66}', EF if on and al > .5 else ED, 8)
            if j < 2: s += rect(x-92, y+h-62, 184, 6, NN)+''.join(rect(x-88+k*16, y+h-60, 5, 60, NN) for k in range(12))+rect(x-96, y+h-2, 192, 14, EF)
    s += rect(-40, 985, 1160, 26, EF)+rect(-40, 1008, 1160, 8, NN)+rect(-40, 1014, 1160, 700, '#201a19')
    r = random.Random(2)
    for j in range(9):
        for i in range(16): x = i*78-40+38*(j % 2); y = 1026+j*40+j*j*1.4; s += p(f'M{x} {y}q36 -9 70 0v{26+j*2}q-36 7 -70 0Z', r.choice(('#241e1c', '#27201e', '#221c1b')))
    fl = forme([(60, 1190), (180, 1106), (420, 1078), (700, 1070), (930, 1108), (1010, 1180), (900, 1268), (640, 1306), (330, 1300), (130, 1262)]); e = '#191413'
    o = p(fl, e)+(dep(0, 0, reflet(FX, 1086, 1310, 118, t, RO, 21, 19, .8, al)+reflet(FX, 1092, 1300, 60, t+1, RC, 22, 27, .8, al)) if al else '')
    o += tr('M150 1150Q300 1100 420 1104M780 1290Q900 1262 960 1210', EF, 5)
    s += clip(fl, o+ronds22(t))+tr(fl, EF, 4)
    if t < 49.7: return cam(540, 640, 1+.035*(t-49.7), s)
    v = _f(50.42, 50.97, t); v = v*v*(3-2*v); return vers(PX, PY, 540, 640, 1+.03*(t-49.7), zoom(1, 7, v), v, s, ty=CY)
PX, PY = 540, 1190
def ronds22(t):
    s = ''
    for i in range(5):
        v = t-50.34-i*.13
        if v > 0: r = 190*v**.8+1; s += anneau(PX, PY, r, 11*math.exp(-v*.5), (EC, ET, EC, ET, EC)[i], .32, t)
    return s


# ------------------------------------------------------------ 23 : les ronds deviennent les canaux d'Amsterdam
CX, CY = 540, 520
RAY = [120, 215, 310, 405, 505, 615, 740, 880, 1040]
def scene_amsterdam(t):
    k = sort(50.93, 51.75, t); terre = rampe(51.15, 51.85, t); ap = mix(.32, 1, sort(50.93, 51.6, t)); eau_ = '#191413'; s = fond(eau_)
    cEau = teinte(eau_, EC, terre); s = rect(-600, -600, 2300, 2600, cEau); r = random.Random(6); W_ = ''
    rr = [mix((195, 395, 574, 740, 900, 1090, 1300, 1530, 1780)[i], R, k) for i, R in enumerate(RAY)]
    if terre > 0:
        for i, (a, b) in enumerate(zip([34]+rr, rr)):                # îlots entre deux canaux
            r1, r2 = a+(13 if i else 0), b-13; n = max(5, int(2+i*3.1)); 
            for j in range(n):
                a0, a1 = 2*PI*j/n+.35*i, 2*PI*(j+1)/n+.35*i; m = 13/((r1+r2)/2); a0 += m; a1 -= m; am = (r1+r2)/2; e = (r2-r1)/2*terre
                arcp = lambda R, u, v: [(CX+R*C(u+(v-u)*q/8), CY+ap*R*S(u+(v-u)*q/8)) for q in range(9)]
                s += p(poly(arcp(am+e, a0, a1)+arcp(am-e, a0, a1)[::-1]), '#261f1e')+p(poly(arcp(am+e*.9, a0, a1)+arcp(am-e*.9, a0, a1)[::-1]), ED)
                if terre > .35:                                     # deux rangs de maisons à pignon, la lumière d'un côté
                    q = min(1, (terre-.35)/.5)
                    for R, sg in ((r2-19, 1), (r1+19, -1)):
                        nb = max(1, int(R*(a1-a0)/31))
                        for h in range(nb):
                            u = a0+(a1-a0)*(h+.5)/nb; c = r.choice((EF, '#4c413c', EF, ED, RF, '#534741', ED)); w = r.uniform(11, 14.5)*q; l = r.uniform(13, 18)*q
                            W_ += g(f'translate({CX+R*C(u):.1f} {CY+ap*R*S(u):.1f}) rotate({math.degrees(u)+90:.1f})', rect(-w, -l, w, 2*l, c)+rect(0, -l, w, 2*l, teinte(c, NN, .38))+(rect(-w*.6, sg*-l-(3 if sg > 0 else 0), 5, 6, RC) if r.random() < .4 else ''))
                            r.random()
    s += W_
    for i, R in enumerate(rr):                                        # l'eau brille encore, en ronds
        s += pair(poly([(CX+R*C(a)*1.0, CY+ap*R*S(a)) for a in [q*PI/60+.0 for q in range(120)]]), 'none')+f'<ellipse cx="{CX}" cy="{CY}" rx="{R:.1f}" ry="{R*ap:.1f}" fill="none" stroke="{teinte(EC, ET, terre)}" stroke-width="{mix(mix(46, 12, k), 3.5, terre):.1f}" stroke-dasharray="{"none" if terre < .05 else f"{60+14*i} {8+30*terre:.0f}"}" stroke-dashoffset="{-26*(t-50):.1f}" opacity=".85"/>'
        if terre > .6 and i in (1, 2, 3, 4):
            a = .9*i+.10*(t-50)*(1 if i % 2 else -1); s += g(f'translate({CX+R*C(a):.1f} {CY+ap*R*S(a):.1f}) rotate({math.degrees(a)+90:.1f}) scale({min(1, (terre-.6)/.3):.2f})', p('M-24 0C-20 -10 14 -10 28 0C14 10 -20 10 -24 0Z', NN)+rect(-14, -5, 18, 10, PA))
    s += el(CX, CY, 33*mix(.3, 1, terre), 33*ap*mix(.3, 1, terre), RF)+el(CX, CY, 22*mix(.3, 1, terre), 22*ap*mix(.3, 1, terre), RO)+el(CX, CY, 11*mix(.3, 1, terre), 11*ap*mix(.3, 1, terre), PA)
    v = _f(52.2, 52.97, t); v = v*v*(3-2*v); return cam(CX, CY, zoom(1, 78, v)*(1+.05*(t-51)), s, r=5*(t-51), ox=540, oy=mix(640, 330, v))


# ------------------------------------------------------------ 24, 27 à 29 : le bar. Lampe (540, 250), table à y = 905, chaise vide au premier plan
CAD = (120, 238, 232, 290)                                             # au mur, le rectangle clair d'un tableau absent
def mur_bar(): 
    s = rect(-200, -300, 1500, 1200, EF)+''.join(rect(-200+i*75, -300, 71, 1200, '#443a36' if i % 3 else '#3c332f') for i in range(20))+''.join(tr(f'M{-200+i*75+(i*31)%60} {(i*137)%700-60}v{60+(i*53)%90}', ED, 3) for i in range(20))
    s += rect(-200, 640, 1500, 16, ED)+rect(-200, 656, 1500, 400, ED)+''.join(rect(-190+i*150, 676, 130, 330, '#2e2724') for i in range(10))
    for y in (286, 430, 574):                                        # étagères du genièvre
        s += rect(742, y, 420, 13, NO)+rect(742, y+13, 420, 6, '#2c2523'); r = random.Random(y)
        for i in range(9): x = 754+i*37; h = r.uniform(62, 98); c = r.choice((NO, RF, ED, EC, RO, '#534741')); s += p(f'M{x} {y}V{y-h*.6:.0f}Q{x} {y-h*.72:.0f} {x+9} {y-h*.76:.0f}V{y-h:.0f}H{x+17}V{y-h*.76:.0f}Q{x+26} {y-h*.72:.0f} {x+26} {y-h*.6:.0f}V{y}Z', c)+rect(x+4, y-h*.42, 18, h*.2, PA if c in (NO, RF, ED) else NO)
    return s
MUR = mur_bar()
def cadre_vide(int_=None):
    x, y, w, h = CAD; return rect(x, y, w, h, PALE)+rect(x, y, 0, 0, '#94806b')+(clip(f'M{x} {y}h{w}v{h}h{-w}Z', int_) if int_ else '')+tr(f'M{x} {y}h{w}v{h}h{-w}Z', '#352d2a', 5)+el(x+w/2, y-13, 5, 5, NO)
def patron(t):
    a = 5*S(t*2.2); s = p(forme([(-40, 0, 1), (-52, -190), (-150, -238), (-196, -330), (-214, -470), (-220, -900, 1), (220, -900, 1), (214, -470), (196, -330), (150, -238), (52, -190), (40, 0, 1)]), NN)
    s = p(forme([(-250, 620, 1), (-246, 330), (-216, 190), (-120, 132), (-70, 108), (-74, 40), (-70, -30), (0, -66), (70, -30), (74, 40), (70, 108), (120, 132), (216, 190), (246, 330), (250, 620, 1)]), NN)+el(-76, 26, 13, 24, NN)+el(76, 26, 13, 24, NN)
    s += tr('M-150 158L120 470M150 158L-120 470', '#2d2624', 15)+tr('M-52 84Q0 100 52 84M-48 62Q0 76 48 62', '#2d2624', 5)
    return g(f'translate({905+a:.1f} 452) scale(.92)', s)
def verre(x, y, k=1, ni=1, t=0):
    b = 2.5*S(t*3+x); return mets(x, y, k, el(0, 4, 40, 9, NN, op=.5)+p('M-34 -108Q-36 -56 -8 -44V-8H8V-44Q36 -56 34 -108Z', EC, op=.55)+p(f'M-33 {-92+b:.1f}Q-30 -54 -8 -46H8Q30 -54 33 {-92-b:.1f}Z', RC)+p('M-26 -4Q0 -14 26 -4Q0 6 -26 -4Z', PA)+tr('M-34 -108Q-36 -56 -8 -44V-8M8 -8V-44Q36 -56 34 -108', PA, 4)+el(0, -108, 34, 7, 'none', PA, 4))
def lampe(a, tir=1):
    """Suspension ; a : angle en degrés autour du plafond."""
    return tr('M0 -700V-54', NN, 8)+p('M-18 -58H18L30 -34C84 -26 118 4 128 44H-128C-118 4 -84 -26 -30 -34Z', RO)+p('M-30 -34C-84 -26 -118 4 -128 44H-86C-76 6 -50 -22 -14 -34Z', RC)+p('M-128 44H128L122 56H-122Z', RF)+el(0, 58, 34, 20, PA)
def chaise(t):
    """La nôtre, vue de dos au premier plan, dans l'ombre."""
    return ''.join(tr('M318 1420C300 1240 330 1036 540 1030C750 1036 780 1240 762 1420', c, w)+tr('M402 1420C392 1270 420 1130 540 1126C660 1130 688 1270 678 1420', c, w*.62) for c, w in ((RF, 40), (NN, 30)))+tr('M352 1180C372 1096 440 1052 530 1046', RO, 5)
def scene_bar(t):
    """24, puis 27 et 28 : la même table. Il s'accuse tête basse, il se redresse pour juger."""
    fin = t > 60; ang = (1.6+2.6*rampe(63.5, 65, t))*S(t*1.5); a = math.radians(ang); lx, ly = 540-700*S(a)*.35, 250; d = 700*S(a)*1.3; s = MUR+cadre_vide()+patron(t)
    s += p(f'M{lx-120:.0f} {ly+56}L{lx-430-d:.0f} 905H{lx+430-d:.0f}L{lx+120:.0f} {ly+56}Z', RO, op=.46)+p(f'M{lx-60:.0f} {ly+56}L{lx-250-d:.0f} 905H{lx+250-d:.0f}L{lx+60:.0f} {ly+56}Z', RC, op=.34)
    s += rect(-200, 905, 1500, 900, '#231c1a')+''.join(tr(f'M{540+(i-6)*110} 905L{540+(i-6)*210} 1500', NN, 5) for i in range(13))+p('M500 960H580L600 1330L700 1400H380L480 1330Z', NN)
    bas = douce(63.9, 64.9, t)*(1-douce(65.35, 66.3, t)); haut = douce(65.35, 66.5, t); k = 1.68*(1+.16*haut)
    s += clip('M-200 -300H1300V955H-200Z', mets(540+4*S(t*1.1), 1262+44*bas+40*haut, k, clamence(lum=RC, dx=4, detail=None, souffle=3*S(t*2.7)+2*S(t*4.3), tete=.9*S(t*1.6)+5*bas, face=True)))
    s += el(540, 960, 560, 74, NN)+el(540, 946, 560, 74, RF)+el(540-d*.5, 944, 330, 42, RO)+tr('M-10 966Q540 1048 1090 966', RC, 5)+verre(410, 950, 1, 1, t)+verre(655, 990, 1.22, 1, t+2)
    v = _f(66.42, 66.94, t); v = v*v*v                                # la suspension balance vers nous et passe devant
    s += chaise(t)+g(f'translate({mix(lx, 540, v):.1f} {mix(ly, 700, v):.1f}) rotate({ang*(1-v):.2f}) scale({zoom(1, 17, v):.3f})', lampe(0))
    if not fin:
        q = sort(52.93, 53.95, t)
        if q < 1: return vers(540, 309, 540, 640, 1, zoom(40, 1, q), 1-q, s, ty=330)
        z = 1+.022*(t-53.95); v = douce(56.35, 57.05, t); return vers(CAD[0]+CAD[2]/2, CAD[1]+CAD[3]/2, 540, 640, z, zoom(1, 4.9, v), v, s)
    v = 1-douce(62.42, 63.2, t); z = 1+.03*_f(63, 66.4, t); return vers(CAD[0]+CAD[2]/2, CAD[1]+CAD[3]/2, 540, 640, z, zoom(1, 4.9, v), v, s)


# ------------------------------------------------------------ 25, 26 : le placard, et les juges à cheval (dessin original)
def cheval(c, c2, br=RO, t=0, j=0):
    n = 3.5*S(t*1.7+j*1.3); s = p(forme([(-150, 640, 1), (-170, 420), (-120, 300), (-40, 240), (20, 150), (70, 60), (110, 30), (150, 120), (150, 250), (110, 420), (120, 640, 1)]), c)
    t_ = p(forme([(70, 70), (84, -6), (110, -40), (118, -74, 1), (132, -36), (176, -6), (226, 60), (262, 116), (268, 150), (244, 172), (212, 166), (180, 140), (142, 132), (120, 150), (86, 140)]), c)
    t_ += p(forme([(66, 60), (74, -14), (106, -52), (96, 0), (92, 60), (60, 150), (10, 230), (-30, 262), (10, 170)]), c2)+el(166, 40, 8, 6, NN if c != NN and c2 != c else c)+(tr('M206 150L226 92L150 62L106 84M226 92L244 160M150 62L140 128', br, 9)+tr('M212 158C170 250 60 300 -30 330', br, 8) if br else '')
    return s+g(f'rotate({n:.2f} 90 120)', t_)
def juge(c, c2, coiffe, col=PA, t=0, j=0):
    b = 3*S(t*1.7+j*1.3+.8); s = p(forme([(-150, 640, 1), (-160, 380), (-140, 170), (-96, 84), (-40, 56), (40, 56), (84, 96), (110, 200), (150, 330), (120, 420), (110, 640, 1)]), c)
    if c2 != c: s += p('M20 62C50 180 70 330 40 640H-6C30 380 20 200 -14 62Z', c2)+p('M-52 66Q0 100 58 70L48 44H-44Z', col)
    s += p(forme([(-40, 60), (-46, 0), (-44, -44), (0, -64), (38, -44), (44, -14), (62, 8, 1), (46, 16), (44, 38), (24, 56), (10, 66)]), NN if c2 != c else c)
    H_ = {0: p(forme([(-78, -22), (-70, -92), (-10, -124), (66, -100), (84, -40), (50, -26), (0, -34), (-40, -14)]), coiffe), 1: p('M-52 -30L-62 -150H56L46 -30Z', coiffe)+p('M-60 -44H54V-18H-58Z', c2 if c2 != c else coiffe), 2: p(forme([(-120, -14), (-40, -34), (-44, -96), (0, -116), (42, -96), (44, -34), (120, -24), (60, -8), (-50, -2)]), coiffe), 3: p(forme([(-60, -14), (-66, -76), (0, -108), (54, -76), (56, -26), (0, -30)]), coiffe)+p(forme([(-56, -40), (-110, 0), (-106, 120), (-76, 130), (-72, 40), (-44, 0)]), coiffe)}
    return g(f'translate(0 {b:.1f})', s+H_[j % 4])
CV = [(300, 430, .92, EC, ET, ED, EF, NO, 1), (620, 390, .92, NO, ED, RF, RN, RO, 3), (110, 560, 1.1, '#534741', EF, RO, RF, NO, 0), (820, 520, 1.05, ED, NO, EC, ET, RF, 1), (90, 850, 1.2, PA, EC, RF, RO, NO, 2), (900, 900, 1.25, ET, EF, RO, RC, PA, 0)]
def cavaliers(t, plat=None, nuit=0):
    s = ''
    for j, (x, y, k, c, c2, m, m2, h, tp) in enumerate(CV):
        if nuit: c, c2, m, m2, h = (teint(a, nuit) for a in (c, c2, m, m2, h))
        if plat: c = c2 = m = m2 = h = plat
        s += mets(x, y, k, dep(-60, -150, juge(m, m2, h, teint(PA, nuit) if not plat else plat, t, tp+4*j))+cheval(c, c2, None if plat else teint(RO if m != teint(RO, nuit) else NO, nuit), t, j))
    if t > 61.6 and not plat:                                       # une lumière de lampe tombe derrière lui : celle du bar
        q = rampe(61.7, 62.3, t); B = lambda x, y: (JX+(540+(x-540)*q-540)/1.68*1.9, JY+(y-590)/1.68*1.9)
        s += p(poly([B(-400, 100), B(1480, 100), B(1480, 1100), B(-400, 1100)]), '#0f0b0a', op=q)+p(poly([B(420, 306), B(100, 905), B(980, 905), B(660, 306)]), RF, op=q)+p(poly([B(456, 306), B(240, 905), B(840, 905), B(624, 306)]), RO, op=q)
    return s+mets(JX, JY+1.9*400, 1.9, p('M-150 -200C-190 60 -180 240 -200 420H200C180 240 190 60 150 -200Z', '#0f0b0a')+clamence(lum=RC, dx=4, detail=None, face=True, c='#0f0b0a', souffle=2*S(t*2)))
JX, JY = 540, 560
def riders(t, nuit=0):
    """Le panneau peint : rochers, ciel rouille, cavaliers en file."""
    s = fond(teinte(RC, '#5f514a', nuit)); s += p('M-10 -10H1100V260C900 200 760 300 560 230C360 170 200 280 -10 210Z', teinte(PA, '#756558', nuit))+p('M-10 480L90 190L190 260L300 80L430 300L560 160L700 320L860 120L960 260L1100 170V700H-10Z', teinte(RF, '#594c46', nuit))+p('M300 80L430 300L380 480L300 300ZM860 120L960 260L900 460L840 300ZM90 190L190 260L150 420Z', teinte(RN, '#534741', nuit))
    return s+cavaliers(t)
def teint(c, n): return teinte(c, '#282120', n)
PALE = '#cbb89a'
def porte(a, x0, y0, w, h, ep=58, D=2400):
    """Porte à panneaux en volume, charnières à gauche, ouverte de a radians vers nous."""
    c_, s_ = C(a), S(a)
    def P(u, v, n):                                                   # n : profondeur dans l'épaisseur, 0 = face visible quand elle est fermée
        X, Z = x0+u*w*c_+n*s_, u*w*s_-n*c_; f = D/(D-Z); return 540+(X-540)*f, 640+(y0+v*h-640)*f
    def aire(L): return sum(p_[0]*q[1]-q[0]*p_[1] for p_, q in zip(L, L[1:]+L[:1]))
    q4 = lambda u0, v0, u1, v1, n: [P(u0, v0, n), P(u1, v0, n), P(u1, v1, n), P(u0, v1, n)]; s = ''
    for n, sens, ec in ((0, 1, 1), (ep, -1, -1)):
        if aire(q4(0, 0, 1, 1, n))*sens <= 0: continue
        o = 1-.30*min(1, a/1.4) if n == 0 else .62; T_ = lambda c: teinte(NN, c, o); cl, fo, ch, mo = T_('#eadbbf'), T_('#8d7757'), T_(PALE), T_('#b8a27f')
        s += p(poly(q4(0, 0, 1, 1, n)), ch)
        for i in range(9): v = .02+i*.012; u = (.03, .06, .09, .91, .94, .965, .47, .53, .5)[i]; s += tr('M%.1f %.1fL%.1f %.1f' % (*P(u, .03+v, n), *P(u+.004, .93-v, n)), mo, 3)
        for u0, v0, u1, v1 in ((.13, .045, .455, .40), (.545, .045, .87, .40), (.13, .50, .455, .93), (.545, .50, .87, .93)):
            for (a0, b0, a1, b1), e, A_, B_ in (((u0, v0, u1, v1), .022, fo, cl), ((u0+.045, v0+.027, u1-.045, v1-.027), .016, cl, fo)):
                O, I = q4(a0, b0, a1, b1, n), q4(a0+e, b0+e*.6, a1-e, b1-e*.6, n)
                s += ''.join(p(poly([O[k], O[(k+1) % 4], I[(k+1) % 4], I[k]]), (A_, B_, B_, A_)[k]) for k in range(4))+p(poly(I), mo if e > .02 else ch)
        (kx, ky), (px, py) = P(.945, .455, n-ec*44), P(.945, .455, n); r = 25
        s += p(poly(q4(.918, .405, .972, .515, n)), T_(RF))+tr(f'M{px:.1f} {py:.1f}L{kx:.1f} {ky:.1f}', NN, 17)+el(kx+4, ky+6, r, r, NN)+el(kx, ky, r, r, RO)+el(kx-7, ky-8, 9, 7, RC)
    e = [P(1, 0, 0), P(1, 0, ep), P(1, 1, ep), P(1, 1, 0)]
    if abs(aire(e)) > 40: s += p(poly(e), '#6b5a43')+tr('M%.1f %.1fL%.1f %.1f' % (*e[0], *e[3]), '#f3e6cc', 4)+p(poly([P(1, .425, ep*.3), P(1, .425, ep*.7), P(1, .485, ep*.7), P(1, .485, ep*.3)]), NN)
    return s
def scene_placard(t):
    """La porte s'ouvre sur un placard profond ; le panneau attend au fond. Puis elle se referme."""
    o = douce(57.12, 58.75, t); lu = rampe(57.4, 59.0, t)
    x0, y0, w, h = 130, 60, 820, 1500; s = rect(-900, -900, 2900, 3400, EF)+''.join(rect(-900+i*92, -900, 5, 3400, ED) for i in range(32))
    s += rect(x0-74, y0-74, w+148, h+200, ED)+rect(x0-74, y0-74, w+148, 10, '#7d6a5e')+rect(x0-74, y0-74, 10, h+200, '#7d6a5e')+rect(x0-20, y0-20, w+40, h+100, NN)
    # la profondeur : côtés, étagère, fond
    fx0, fx1, fy0, fy1 = 214, 866, 168, 1262
    q = rect(x0, y0, w, h, '#1b1413')+p(f'M{x0} {y0}L{fx0} {fy0}V{fy1}L{x0} {y0+h}Z', '#3a2f2b')+p(f'M{x0+w} {y0}L{fx1} {fy0}V{fy1}L{x0+w} {y0+h}Z', '#2a2220')+p(f'M{x0} {y0}H{x0+w}L{fx1} {fy0}H{fx0}Z', '#211a18')+p(f'M{fx0} {fy1}H{fx1}L{x0+w} {y0+h}H{x0}Z', '#4a3a31')+''.join(tr(f'M{fx0+i*108.7:.0f} {fy1}L{x0+i*136.7:.0f} {y0+h}', '#2a2220', 4) for i in range(1, 6))
    q += p(f'M{x0} 196L{fx0} 262H{fx1}L{x0+w} 196V214L{fx1} 276H{fx0}L{x0} 214Z', '#5a493e')+mets(330, 262, .95, chapeau(NN, RF))+p('M560 262V206C560 196 700 196 700 206V262Z', '#4a3a31')+rect(552, 200, 156, 14, '#66543f')
    q += p('M250 1240L238 356H852L866 1240Z', NN, op=.55)+rect(228, 330, 624, 876, RF)+rect(236, 338, 608, 860, RO)+tr('M236 338H844V1198H236Z', RC, 5)+rect(252, 354, 576, 828, NN)+clip('M256 358H824V1178H256Z', mets(254, 356, .545, riders(t)))
    q += p(f'M{fx0} {fy1}L{fx0+14} 1206H852L{fx1} {fy1}Z', NN, op=.5)
    if lu < 1: b = mix(x0-40, 1520, lu); q += p(f'M{x0} {y0}H{x0+w}V{y0+h}H{x0}Z', NN, op=.72*(1-lu))+p(f'M{b:.0f} {y0}H1900V{y0+h}H{b-460:.0f}Z', NN, op=.72)
    s += clip(f'M{x0} {y0}H{x0+w}V{y0+h}H{x0}Z', q)+porte(math.radians(118*o), x0, y0, w, h)
    z = zoom(1.5, 1.0, rampe(57.05, 58.3, t))*zoom(1, 1.38, rampe(58.2, 61.4, t)); v = _f(61.35, 62.45, t); v = v*v*(3-2*v)
    X, Y = 254+.545*JX, 356+.545*JY; return vers(X, Y, 540, mix(640, 740, rampe(58.2, 61.4, t)), z, zoom(1, 1.68*2.2/(1.9*.545)/z, v), v, s, ty=600)
