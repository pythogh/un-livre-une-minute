"""Livre 9 · le pont Royal (13 à 21, 30), l'eau (18, 19, 31), la fenêtre (22), Amsterdam (23), le bar (24, 27 à 29), le placard (25, 26)."""
from commun import *
from commun import _f

# ------------------------------------------------------------ 13, 14 : les deux sourires deviennent l'arche et son reflet, puis le pont entier. Arche centrale en (540, 700)
AX, AY, AL, AH = 540, 760, 118, 92                                     # naissance de l'arche, demi-largeur, flèche
ARC = [(-520, 96, 66), (-262, 112, 82), (0, 118, 92), (262, 112, 82), (520, 96, 66)]
def tab(x): return 636+34*(abs(x-540)/620)**1.7                        # dos d'âne
def voute(cx, l, h, n=24, sens=1, y=AY): return [(cx-l*C(PI*i/n), y-sens*h*S(PI*i/n)) for i in range(n+1)]
def pont_royal(t, k=1):
    """k : la nuit s'éclaire de 0 à 1."""
    cl = lambda c: teinte(NN, c, k); s = fond(cl('#211c1b'))+rect(-400, -400, 1900, 2300, cl('#211c1b'))
    for y in (150, 280, 380): s += p(f'M-400 {y}C100 {y-50} 700 {y+40} 1500 {y-20}V{y+30}C800 {y+80} 200 {y+4} -400 {y+46}Z', cl('#2b2523'))
    s += toits(41, -380, 1480, 668, cl('#3d3633'), None, (70, 150))+toits(42, -380, 1480, 700, cl('#332c2a'), (RO, RC, EC) if k > .7 else None, (50, 110), .14)
    s += rect(-400, 700, 1900, 1200, cl('#3a3431'))+eau(790, 1390, t, (cl(EF), cl('#2b2523'), cl(ED)), 6, 80, x0=-300, x1=1400)
    # reflet du pont, puis le pont
    X = list(range(-380, 1481, 20)); dos = [(x, tab(x)) for x in X]
    s += p(poly([(x, 2*AY-y+26+5*S(t*2+x*.05)) for x, y in dos]+[(1480, AY), (-380, AY)]), cl('#262120'))
    for d, l, h in ARC: s += p(poly(voute(540+d, l-3, h-4, sens=-1)), cl('#4a423e' if d else ED))
    s += p(poly(dos+[(1480, AY+10), (-380, AY+10)]), cl(EF))
    for j in (674, 700, 726): s += tr(f'M-380 {j}H1480', cl(ED), 3)
    for i in range(-10, 38): s += tr(f'M{i*40} 672v26M{i*40+20} 700v26M{i*40} 726v36', cl(ED), 3)
    for d, l, h in ARC:
        P = voute(540+d, l, h); s += p(poly(P+[(540+d+l, AY+12), (540+d-l, AY+12)]), cl('#1a1615' if d else '#241f1d'))+fil(voute(540+d, l+7, h+7), cl(ET), 9)
        s += ''.join(tr('M%.1f %.1fL%.1f %.1f' % (*voute(540+d, l+3, h+3)[i], *voute(540+d, l+12, h+12)[i]), cl(ED), 2) for i in range(2, 23, 2))
    for d in (-391, -131, 131, 391): x = 540+d; s += p(f'M{x-20} {AY+16}V712L{x} 690L{x+20} 712V{AY+16}Z', cl(ET))+p(f'M{x} 690L{x+20} 712V{AY+16}H{x}Z', cl('#6f655f'))+rect(x-26, AY+6, 52, 12, cl(ED))
    s += p(poly([(x, y-13) for x, y in dos]+[(x, y+3) for x, y in dos[::-1]]), cl(ET))+fil([(x, y+5) for x, y in dos], cl(NN), 3)+fil([(x, y-14) for x, y in dos], cl(EC), 3)
    return s
L14 = (764, 90)                                                        # réverbère allumé, hauteur
def vie_pont(t, k=1):
    """Réverbères, elle, lui, vus de loin."""
    s = ''; e = L14[1]/700
    for x in (76, 306, 536, L14[0], 994):
        y = tab(x)-8; al = x == L14[0]
        if al: s += p(f'M{x-3} {y-76}L{x-46} {y+8}H{x+46}L{x+3} {y-76}Z', RO, op=.62*k)+p(f'M{x-3} {y-76}L{x-24} {y+8}H{x+24}L{x+3} {y-76}Z', RC, op=.6*k)+reflet(x, 800, 1330, 62, t, RO, 7, 24, .7, k)+reflet(x, 812, 1250, 26, t+1, RC, 8, 31, .7, k)
        s += mets(x, y+4, e, reverbere(0, 1 if al else 0, 0))
    s += mets(L14[0]+17, tab(781)-7, e*.98, femme(8+6*S(t*2.2)))
    x = 475+58*(t-28.3); s += mets(x, tab(x)-7, 68/1080, profil((x/(472*68/1080))*2*PI, detail=None, lum=EC))
    return s
def scene_pont_loin(t):
    q = douce(27.15, 28.35, t); k = rampe(27.75, 28.6, t); z = zoom(3.9, 1.32, q)
    if t < 28.25:                                                     # deux croissants : celui du haut se retourne, celui du bas l'attend
        a = douce(27.05, 27.8, t); n = 24; s = fond(NN)
        def cr(l, h, e, y): P = [(540-l*C(PI*i/n), y+h*S(PI*i/n)**mix(1.25, 1, a)) for i in range(n+1)]; return poly(P+[(x, b-e*S(PI*i/n)) for i, (x, b) in zip(range(n, -1, -1), P[::-1])])
        l = AL+4; s = (pont_royal(t, k) if k > 0 else fond(NN)); o = 1-rampe(28.0, 28.25, t)
        s += p(cr(l, mix(48, -AH-4, a), mix(26, 9, a), mix(AY-78, AY, a)), teinte(PA, ET, k), op=o)+p(cr(mix(114, l, a), mix(41, 88, a), mix(26, 9, a), mix(AY+4, AY+6, a)), teinte(RO, RF, k), op=o)
        return cam(mix(540, 580, q), mix(AY-45, 700, q), z, s+(vie_pont(t, k) if k > .5 else ''))
    s = pont_royal(t, k)+vie_pont(t, k)+pluie(t, EC, 60, .5*k)
    f = _f(31.35, 31.95, t); f = f*f*(3-2*f); lx, ly = L14[0], tab(L14[0])-8-L14[1]*.86
    return vers(lx, ly, 580, 700, z*(1+.075*(t-28.3)), zoom(1, 2.68, f), f, s, ty=400)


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
X20 = xc(40)
def lui(t, x=None, detail='#3a3230'):
    x = xc(t) if x is None else x; ph, va = allure(t); y = SOL+62
    return el(x, y+2, 80, 12, NN, op=.8)+mets(x, y, KC, profil(ph if va else None, lum=RO, detail=detail, pan=9*S(t*2.1), tete=1.2*S(t*1.5)))
def scene_trottoir(t):
    if t < 40.4:
        z = zoom(.566, 1, sort(31.9, 32.9, t)); q = sort(31.9, 32.9, t); x = xc(t); suivre = max(0, x-690)*(1 if t < 34.8 else 1); cx = 640+suivre
        cx = 640+max(0, x-560-90*rampe(34.8, 36, t))*rampe(35.2, 36.4, t); cx = mix(700, cx, q); cy = mix(357, 720, q); oy = mix(400, 640, q)
        tremb = 1.8*amorti(t-39.30, 1, 1.2, 9) if t > 39.3 else 0
        s = pont_nuit(t, -900, 3300, ((700, 1),), trem=abs(tremb)*2)+reverbere(700)+reverbere(1900, 0)+reverbere(-500, 0)
        s += mets(850, SOL+14, 1, femme(12+9*S(t*2.1)+3*S(t*5.3), souffle=2*S(t*2.4)))
        o = ombre_sol(x, x+(x-700)*.95) if abs(x-700) > 60 else ''        # la lampe porte l'ombre du côté opposé
        return cam(cx, cy, z, s+o+lui(t)+pluie(t, EC, 130, .5, cx-1000, cx+1200, -300, 1700))
    if t < 60:                                                       # 20, 21 : plus personne sous le réverbère ; le pont s'étire
        d = douce(45.75, 47.9, t); z = zoom(zoom(1, 1.04, _f(43.5, 45.8, t)), .47, d); lx = 700-1050*d; X = X20
        s = pont_nuit(t, -2400, 3600, ((lx, 1),))+reverbere(lx)+''.join(reverbere(lx+(i+1)*(X-lx+520)/(4), 0) for i in range(3) if d > 0 and i < 3 and abs(lx+(i+1)*(X-lx+520)/4-X) > 60)*0+reverbere(1900, 0)
        s += ombre_sol(X, X+(X-700)*.95+260*d)+lui(t, X)
        cx = mix(lx+390, (lx+X)/2+30, d) if d else 1090; cx = mix(1090, (lx+X)/2+30, d); w = 1300/z
        s += pluie(t, EC, int(70/z), .5, cx-w/2, cx+w/2+200, 700-900/z, 700+900/z, w=3/z**.5)
        v = douce(48.12, 48.62, t); cy = mix(720, 760, d); return vers(lx, SOL-624, cx, cy, z, zoom(1, 26, v), v, s, tx=640, ty=560)
    # 30 : la même lampe, personne ; son ombre s'approche, puis se retire
    a = 760*rampe(70.1, 72.0, t)*(1-.98*rampe(72.55, 73.7, t)); s = pont_nuit(t, -900, 3000, ((700, 1),))+reverbere(700)+reverbere(1900, 0)
    s += ombre_sol(1560, 1540-a, SOL+58)+pluie(t, EC, int(60*(1-rampe(70, 72.5, t)))+1, .4, -300, 1900, -300, 1700)
    return s
def cam30(t): return 700+70*rampe(70.3, 73, t), SOL-610+390, 1.0
def scene_retour(t): cx, cy, z = cam30(t); return cam(cx, cy, z, scene_trottoir(t))


# ------------------------------------------------------------ 18, 19 : l'eau vue d'en haut, un seul rond ; 31 : l'eau lisse
def anneau(x, y, r, e, c, ap=.66, t=0, op=1):
    """Un rond un peu irrégulier, plein puis délié."""
    if e < .4 or r < 2: return ''
    P = lambda R, d: [(x+(R+R*.012*S(5*a+t*2+d))*C(a), y+ap*(R+R*.012*S(4*a-t*1.6+d))*S(a)) for a in [i*PI/36 for i in range(72)]]
    return pair(poly(P(r+e/2, 0))+poly(P(r-e/2, .5)), c, op=op)
RX, RY, T0 = 560, 560, 39.74
def scene_eau(t):
    u = max(0, t-T0); calme = rampe(41.9, 43.2, t); s = fond('#262120')
    s += eau(-20, 1400, t*(1-.4*calme), ('#332d2b', ED, '#1a1615', '#2e2826'), 11, 120, amp=16*(1-.7*calme), w=(5, 8), l=(90, 170))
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
    j = rampe(74.0, 75.9, t); s = fond(teinte('#262120', '#a5401a', j)); c1 = teinte('#332d2b', RO, j); c2 = teinte('#1a1615', RF, j)
    for i in range(9): y = 150*i-40; s += p(f'M-20 {y}Q540 {y-20+7*S(t+i)} 1100 {y}V{y+62+8*S(t*.8+i)}Q540 {y+44} -20 {y+62}Z', c1, op=.55)
    s += rect(-20, -20, 1120, 92, NN)+rect(-20, 72, 1120, 12, EF)
    s += reflet(330, 100, 1400, 92, t*.8, teinte(RO, RC, j), 17, 30, .35)+reflet(330, 100, 1400, 40, t*.8+1, teinte(RC, PA, j), 18, 41, .35)
    x = 640+62*max(0, t-73.0); ph = (x/(472*.62))*2*PI; L = g(f'translate({x:.1f} 96) scale(.62 -.62)', profil(ph, detail=None, c=NN, lum=teinte(ET, RC, j))); h = 34
    for i in range(20): y = 84+i*h; s += clip(f'M-20 {y}H1100V{y+h+.6}H-20Z', dep((2+.55*i)*S(t*2.1+i*.9), 0, L))
    return s+eau(170, 1390, t*.6, (c2, teinte(ED, RC, j)), 19, 26, amp=8, w=(3, 5), l=(60, 200))


# ------------------------------------------------------------ 22 : sa fenêtre, et la flaque
FX, FY = 640, 470
def scene_fenetre(t):
    al = 1-rampe(50.02, 50.10, t); s = fond('#1b1716'); lum = teinte('#26201e', RC, al); mur = '#332d2b'
    s += rect(-40, -200, 1160, 1190, mur)+''.join(rect(-40, y, 1160, 12, ED)+rect(-40, y+12, 1160, 5, NN) for y in (108, 640))+''.join(tr(f'M-40 {y}H1120', '#2a2523', 4) for y in range(-160, 980, 44))
    for i, x in enumerate((130, 385, 640, 895)):
        for j, y in enumerate((-60, FY-90, 800)):
            on = (x, j) == (640, 1); h = 250 if j < 2 else 190
            s += rect(x-84, y-20, 168, h+30, EF if on and al > .5 else ED)+rect(x-66, y, 132, h, lum if on else '#1d1918')
            if on:
                s += clip(f'M{x-66} {y}h132v{h}h-132Z', (p(f'M{x-66} {y}h132v60l-132 90Z', PA, op=.55*al) if al else '')+mets(x+34-26*rampe(48.6, 49.6, t), y+h+230, .92, clamence(lum=None, detail=None, ruban=None, c=NN if al else '#1a1615', tete=2*S(t*2), souffle=3*S(t*2.4))))
                s += p(f'M{x-66} {y}h34Q{x-26} {y+130} {x-54} {y+h}h-12Z', RO if al > .5 else '#2c2422')+p(f'M{x+66} {y}h-34Q{x+26} {y+130} {x+54} {y+h}h12Z', RO if al > .5 else '#2c2422')
            s += tr(f'M{x} {y}V{y+h}M{x-66} {y+76}H{x+66}', EF if on and al > .5 else ED, 8)
            if j < 2: s += rect(x-92, y+h-62, 184, 6, NN)+''.join(rect(x-88+k*16, y+h-60, 5, 60, NN) for k in range(12))+rect(x-96, y+h-2, 192, 14, EF)
    s += rect(-40, 985, 1160, 26, EF)+rect(-40, 1008, 1160, 8, NN)+rect(-40, 1014, 1160, 700, '#241f1d')
    r = random.Random(2)
    for j in range(9):
        for i in range(16): x = i*78-40+38*(j % 2); y = 1026+j*40+j*j*1.4; s += p(f'M{x} {y}q36 -9 70 0v{26+j*2}q-36 7 -70 0Z', r.choice(('#2b2523', '#2f2927', '#282220')))
    fl = forme([(60, 1190), (180, 1106), (420, 1078), (700, 1070), (930, 1108), (1010, 1180), (900, 1268), (640, 1306), (330, 1300), (130, 1262)]); e = '#1a1615'
    o = p(fl, e)+(dep(0, 0, reflet(FX, 1086, 1310, 118, t, RO, 21, 19, .8, al)+reflet(FX, 1092, 1300, 60, t+1, RC, 22, 27, .8, al)) if al else '')
    o += tr('M150 1150Q300 1100 420 1104M780 1290Q900 1262 960 1210', EF, 5)
    s += clip(fl, o+ronds22(t))+tr(fl, EF, 4)
    if t < 49.7: q = sort(48.6, 49.6, t); return vers(FX, FY+35, 540, 640, 1, zoom(7.6, 1, q), 1-q, s, tx=640, ty=560)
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
    k = sort(50.93, 51.75, t); terre = rampe(51.15, 51.85, t); ap = mix(.32, 1, sort(50.93, 51.6, t)); eau_ = '#1a1615'; s = fond(eau_)
    cEau = teinte(eau_, EC, terre); s = rect(-600, -600, 2300, 2600, cEau); r = random.Random(6); W_ = ''
    rr = [mix((195, 395, 574, 740, 900, 1090, 1300, 1530, 1780)[i], R, k) for i, R in enumerate(RAY)]
    if terre > 0:
        for i, (a, b) in enumerate(zip([34]+rr, rr)):                # îlots entre deux canaux
            r1, r2 = a+(13 if i else 0), b-13; n = max(5, int(2+i*3.1)); 
            for j in range(n):
                a0, a1 = 2*PI*j/n+.35*i, 2*PI*(j+1)/n+.35*i; m = 13/((r1+r2)/2); a0 += m; a1 -= m; am = (r1+r2)/2; e = (r2-r1)/2*terre
                arcp = lambda R, u, v: [(CX+R*C(u+(v-u)*q/8), CY+ap*R*S(u+(v-u)*q/8)) for q in range(9)]
                s += p(poly(arcp(am+e, a0, a1)+arcp(am-e, a0, a1)[::-1]), '#2e2826')+p(poly(arcp(am+e*.9, a0, a1)+arcp(am-e*.9, a0, a1)[::-1]), ED)
                if terre > .35:                                     # deux rangs de maisons à pignon, la lumière d'un côté
                    q = min(1, (terre-.35)/.5)
                    for R, sg in ((r2-19, 1), (r1+19, -1)):
                        nb = max(1, int(R*(a1-a0)/31))
                        for h in range(nb):
                            u = a0+(a1-a0)*(h+.5)/nb; c = r.choice((EF, '#6f655f', EF, ED, RF, '#7a6e68', ED)); w = r.uniform(11, 14.5)*q; l = r.uniform(13, 18)*q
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
    s = rect(-200, -300, 1500, 1200, EF)+''.join(rect(-200+i*75, -300, 71, 1200, '#645854' if i % 3 else '#574c48') for i in range(20))+''.join(tr(f'M{-200+i*75+(i*31)%60} {(i*137)%700-60}v{60+(i*53)%90}', ED, 3) for i in range(20))
    s += rect(-200, 640, 1500, 16, ED)+rect(-200, 656, 1500, 400, ED)+''.join(rect(-190+i*150, 676, 130, 330, '#3d3532') for i in range(10))
    for y in (286, 430, 574):                                        # étagères du genièvre
        s += rect(742, y, 420, 13, NO)+rect(742, y+13, 420, 6, '#3a322f'); r = random.Random(y)
        for i in range(9): x = 754+i*37; h = r.uniform(62, 98); c = r.choice((NO, RF, ED, EC, RO, '#7a6e68')); s += p(f'M{x} {y}V{y-h*.6:.0f}Q{x} {y-h*.72:.0f} {x+9} {y-h*.76:.0f}V{y-h:.0f}H{x+17}V{y-h*.76:.0f}Q{x+26} {y-h*.72:.0f} {x+26} {y-h*.6:.0f}V{y}Z', c)+rect(x+4, y-h*.42, 18, h*.2, PA if c in (NO, RF, ED) else NO)
    return s
MUR = mur_bar()
def cadre_vide(int_=None):
    x, y, w, h = CAD; return rect(x, y, w, h, '#a59b96')+(clip(f'M{x} {y}h{w}v{h}h{-w}Z', int_) if int_ else '')+tr(f'M{x} {y}h{w}v{h}h{-w}Z', '#4c423e', 5)+el(x+w/2, y-13, 5, 5, NO)
def patron(t):
    a = 5*S(t*2.2); s = p(forme([(-40, 0, 1), (-52, -190), (-150, -238), (-196, -330), (-214, -470), (-220, -900, 1), (220, -900, 1), (214, -470), (196, -330), (150, -238), (52, -190), (40, 0, 1)]), NN)
    s = p(forme([(-250, 620, 1), (-246, 330), (-216, 190), (-120, 132), (-70, 108), (-74, 40), (-70, -30), (0, -66), (70, -30), (74, 40), (70, 108), (120, 132), (216, 190), (246, 330), (250, 620, 1)]), NN)+el(-76, 26, 13, 24, NN)+el(76, 26, 13, 24, NN)
    s += tr('M-150 158L120 470M150 158L-120 470', '#3d3431', 15)+tr('M-52 84Q0 100 52 84M-48 62Q0 76 48 62', '#3d3431', 5)
    return g(f'translate({905+a:.1f} 452) scale(.92)', s)
def verre(x, y, k=1, ni=1, t=0):
    b = 2.5*S(t*3+x); return mets(x, y, k, el(0, 4, 40, 9, NN, op=.5)+p('M-34 -108Q-36 -56 -8 -44V-8H8V-44Q36 -56 34 -108Z', EC, op=.55)+p(f'M-33 {-92+b:.1f}Q-30 -54 -8 -46H8Q30 -54 33 {-92-b:.1f}Z', RC)+p('M-26 -4Q0 -14 26 -4Q0 6 -26 -4Z', PA)+tr('M-34 -108Q-36 -56 -8 -44V-8M8 -8V-44Q36 -56 34 -108', PA, 4)+el(0, -108, 34, 7, 'none', PA, 4))
def lampe(a, tir=1):
    """Suspension ; a : angle en degrés autour du plafond."""
    return tr('M0 -700V-54', NN, 8)+p('M-18 -58H18L30 -34C84 -26 118 4 128 44H-128C-118 4 -84 -26 -30 -34Z', RO)+p('M-30 -34C-84 -26 -118 4 -128 44H-86C-76 6 -50 -22 -14 -34Z', RC)+p('M-128 44H128L122 56H-122Z', RF)+el(0, 58, 34, 20, PA)
def chaise(k, t):
    """La nôtre : dossier en bois courbé, vu de derrière. k : lumière qui tombe dessus."""
    c = teinte(NN, '#d9662a', k); c2 = teinte(NN, RC, k); c3 = teinte(NN, RF, k); y = 0
    s = p('M330 1330C420 1296 660 1296 750 1330L790 1420H290Z', c)+(p('M352 1330C436 1306 644 1306 728 1330C650 1344 430 1344 352 1330Z', c2) if k > .05 else '')
    s += tr('M318 1420C300 1240 330 1036 540 1030C750 1036 780 1240 762 1420', c3, 40)+tr('M318 1420C300 1240 330 1036 540 1030C750 1036 780 1240 762 1420', c, 28)
    s += tr('M402 1420C392 1270 420 1130 540 1126C660 1130 688 1270 678 1420', c3, 26)+tr('M402 1420C392 1270 420 1130 540 1126C660 1130 688 1270 678 1420', c, 16)
    return s+(tr('M352 1180C372 1096 440 1052 530 1046', PA, 6, .9*k) if k > .05 else '')
def scene_bar(t):
    fin = t > 60; c = douce(64.0, 64.6, t); u = max(0, t-64.0); ang = 15*S(u*2.25)*rampe(64.0, 65.0, t)*(1-rampe(66.5, 67.6, t))+3.2*S((t-67)*2.6)*rampe(67, 68, t)*(1-rampe(68.9, 69.22, t)) if fin else 1.6*S(t*1.5)
    ver = douce(66.95, 68.45, t) if fin else 0                       # la lumière se tourne vers nous
    a = math.radians(ang); lx, ly = 540-700*S(a)*.35, 250-6*abs(ang)*.3; s = MUR
    if fin and t < 64.3: r = rampe(62.75, 63.9, t); s += cadre_vide(mets(CAD[0]-20, CAD[1]-8, .268, riders(t, 1), 0) if t < 62.95 else (dep(560*r, 0, mets(CAD[0]-20, CAD[1]-8, .268, riders(t, 1)))))
    else: s += cadre_vide()
    if fin and 61.9 < t < 64.6:                                       # les cavaliers glissent sur le mur et se fondent dans son ombre
        r = rampe(62.75, 64.2, t); s += clip(f'M{CAD[0]} {CAD[1]}h{CAD[2]}v{CAD[3]}h{-CAD[2]}Z' if t < 62.8 else f'M{CAD[0]} -300H1300V{mix(CAD[1]+CAD[3], 900, rampe(62.8, 63.4, t)):.0f}H{CAD[0]}Z', dep(300*r, 110*r, mets(CAD[0]-20, CAD[1]-8, .268*(1+.35*r), cavaliers(t, plat='#332b28'))))
    # son ombre au mur
    if fin: g_ = rampe(62.7, 64.0, t); K = mix(1.55, 2.32, rampe(64.2, 66.3, t)); m = rampe(64.9, 66.0, t); ox = 540+(lx-540)*-1.2-150*rampe(64.0, 65.6, t); s += clip('M-200 -300H1300V905H-200Z', p(ombre(lambda e, h: (ox+e*K, 1240+90*(K-1.5)-h*K), m=TOQUE, k=m), '#2c2523', op=g_)+(rect(ox-68*K, 1240+90*(K-1.5)-430*K, 136*K, 9, EF, op=m*.9) if m > .3 else ''))
    s += patron(t) if not fin or t < 0 else patron(t)
    # lumière : cône franc
    d = 700*S(a)*1.3; ho = ver
    if ho > 0: s += rect(-200, -300, 1500, 1900, NN, op=.80*ho)
    s += p(f'M{lx-120:.0f} {ly+56:.0f}L{lx-430-d:.0f} 905H{lx+430-d:.0f}L{lx+120:.0f} {ly+56:.0f}Z', RO, op=.42*(1-ho))+p(f'M{lx-60:.0f} {ly+56:.0f}L{lx-250-d:.0f} 905H{lx+250-d:.0f}L{lx+60:.0f} {ly+56:.0f}Z', RC, op=.30*(1-ho))
    # lui, en contre-jour, derrière la table
    parle = 3*S(t*2.7)+2*S(t*4.3); s += rect(-200, 905, 1500, 900, '#231c1a')+''.join(tr(f'M{540+(i-6)*110} 905L{540+(i-6)*210} 1500', NN, 5) for i in range(13))+p('M500 960H580L600 1330L700 1400H380L480 1330Z', NN)
    s += clip('M-200 -300H1300V955H-200Z', mets(540+4*S(t*1.1), 1262, 1.68, clamence(lum=RC if ho < .5 else EF, dx=4, detail=None, souffle=parle, tete=.9*S(t*1.6), face=True)))
    s += el(540, 960, 560, 74, NN)+el(540, 946, 560, 74, teinte(RF, '#2a1610', ho))+el(540-d*.5, 944, 330, 42, RO, op=1-ho)+tr('M-10 966Q540 1048 1090 966', teinte(RC, EF, ho), 5)
    s += verre(410, 950, 1, 1, t)
    if ho > 0: q = ho; s += p(f'M{lx-122} {ly+56}L{mix(lx-300, 170, q):.0f} {mix(905, 1440, q):.0f}H{mix(lx+300, 910, q):.0f}L{lx+122} {ly+56}Z', RO, op=.60*q)+p(f'M{lx-64} {ly+56}L{mix(lx-180, 300, q):.0f} {mix(905, 1440, q):.0f}H{mix(lx+180, 780, q):.0f}L{lx+64} {ly+56}Z', RC, op=.5*q)
    s += verre(655, 990, 1.22, 1, t+2)+g(f'translate({lx:.1f} {ly:.1f}) rotate({ang:.2f})', lampe(0))+chaise(.12+.88*rampe(67.5, 68.6, t) if fin else .12, t)
    if not fin:
        q = sort(52.93, 53.95, t)
        if q < 1: return vers(540, 309, 540, 640, 1, zoom(40, 1, q), 1-q, s, ty=330)
        z = 1+.022*(t-53.95); cx = 540; cy = oy = 640
        v = douce(56.35, 57.05, t); return vers(CAD[0]+CAD[2]/2, CAD[1]+CAD[3]/2, cx, cy, z, zoom(1, 4.9, v), v, s, oy=oy)
    v = 1-douce(62.0, 62.95, t); z = 1.06*zoom(1, 1.05, _f(63, 67, t))*zoom(1, .92, douce(66.9, 68.3, t)); return vers(CAD[0]+CAD[2]/2, CAD[1]+CAD[3]/2, 540, 640, z, zoom(1, 4.62, v), v, s)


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
CV = [(300, 430, .92, EC, ET, ED, EF, NO, 1), (620, 390, .92, NO, ED, RF, RN, RO, 3), (110, 560, 1.1, '#7a6e68', EF, RO, RF, NO, 0), (520, 600, 1.16, EC, ET, NO, ED, RC, 2), (820, 520, 1.05, ED, NO, EC, ET, RF, 1), (170, 810, 1.26, PA, EC, RF, RO, NO, 2), (790, 860, 1.34, ET, EF, RO, RC, PA, 0)]
def cavaliers(t, plat=None, nuit=0):
    s = ''
    for j, (x, y, k, c, c2, m, m2, h, tp) in enumerate(CV):
        if nuit: c, c2, m, m2, h = (teint(a, nuit) for a in (c, c2, m, m2, h))
        if plat: c = c2 = m = m2 = h = plat
        s += mets(x, y, k, dep(-60, -150, juge(m, m2, h, teint(PA, nuit) if not plat else plat, t, tp+4*j))+cheval(c, c2, None if plat else teint(RO if m != teint(RO, nuit) else NO, nuit), t, j))
    return s
def riders(t, nuit=0):
    """Le panneau peint : rochers, ciel rouille, cavaliers en file."""
    s = fond(teinte(RC, '#8f8580', nuit)); s += p('M-10 -10H1100V260C900 200 760 300 560 230C360 170 200 280 -10 210Z', teinte(PA, '#9c918c', nuit))+p('M-10 480L90 190L190 260L300 80L430 300L560 160L700 320L860 120L960 260L1100 170V700H-10Z', teinte(RF, '#857a75', nuit))+p('M300 80L430 300L380 480L300 300ZM860 120L960 260L900 460L840 300ZM90 190L190 260L150 420Z', teinte(RN, '#7a6f6a', nuit))
    return s+(cavaliers(t) if not nuit else '')
def teint(c, n): return teinte(c, '#332b28', n)
def scene_placard(t):
    """Une porte claire, elle s'ouvre, la lumière entre avant nous."""
    o = douce(57.15, 58.75, t); s = fond('#a59b96'); lu = rampe(57.4, 59.0, t); n_ = rampe(61.55, 62.0, t)
    x0, y0, x1, y1 = 130, 60, 950, 1330; s += rect(x0-46, y0-46, x1-x0+92, 1500, EF)+rect(x0-22, y0-22, x1-x0+44, 1500, NN)
    q = rect(x0, y0, x1-x0, 1400, '#1a1514')+rect(x0, 150, x1-x0, 14, ED)+tr('M130 118H950', EF, 10)+''.join(p(f'M{250+i*140} 118q-14 -26 8 -30M{250+i*140} 118', 'none', ET, 6) for i in range(5))
    pn = mets(190, 210, .65, clip('M0 0H1080V1500H0Z', (riders(t) if n_ == 0 else riders(t, n_)+cavaliers(t, nuit=n_)))); q += rect(168, 190, 744, 1012, RF)+rect(178, 200, 724, 992, RO)+tr('M178 200H902V1192H178Z', RC, 5)+clip('M194 216H886V1176H194Z', pn)
    q += p(f'M{x0} {y0}H{x1}V1460H{x0}Z', NN, op=.86*(1-lu)) if lu < 1 else ''
    b = mix(x0, 1500, lu); q += p(f'M{b:.0f} {y0}H{x1+900}V1460H{b-420:.0f}Z', NN, op=.74) if lu < 1 else ''
    q += p(f'M190 1200H890L930 1330H150Z', NN)+rect(x0, 1212, x1-x0, 20, ED)
    s += clip(f'M{x0} {y0}H{x1}V1460H{x0}Z', q)
    a = math.radians(112*o); w = x1-x0; X = lambda u: x0+u*w*C(a)*1400/(1400-u*w*S(a)); Y = lambda u, y: 640+(y-640)*1400/(1400-u*w*S(a)) if S(a)*w*u < 1200 else y
    P = lambda u0, v0, u1, v1, c: p(poly([(X(u0), Y(u0, v0)), (X(u1), Y(u1, v0)), (X(u1), Y(u1, v1)), (X(u0), Y(u0, v1))]), c)
    s += P(0, y0, 1, 1460, teinte('#a59b96', '#5b504c', o)); a_p = rampe(56.9, 57.2, t); f = teinte('#a59b96', teinte('#8f8580', ED, o), a_p); f2 = teinte('#a59b96', teinte('#b7aeaa', '#6c605b', o), a_p)
    s += ''.join(P(.12, a_, .88, b_, f)+P(.16, a_+30, .84, b_-30, f2) for a_, b_ in ((140, 620), (700, 1230)))+(P(.90, 680-40*a_p, .95, 680+40*a_p, RO) if o < .75 else '')
    z = zoom(1.5, 1.04, rampe(57.05, 58.3, t))*zoom(1, 1.32, douce(59.0, 61.6, t)); v = douce(61.55, 62.05, t); return vers(520, 581, 540, mix(640, 690, douce(59, 61.6, t)), z, zoom(1, 1.905/z, v), v, s)
