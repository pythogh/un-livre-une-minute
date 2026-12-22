"""Livre 9 · le pont des Arts (1 à 3, 32)."""
from commun import *
from commun import _f

# ------------------------------------------------------------ 1, 2, 32 : le pont des Arts au crépuscule. Tablier à y = 800, lui en (430, 790)
HX = 540
def garde(y, h, c, x0=-400, x1=1480):
    """Garde-corps simple : une main courante, des barreaux."""
    s = rect(x0, y-h, x1-x0, 13, c)+rect(x0, y-h+26, x1-x0, 5, c)+rect(x0, y-9, x1-x0, 9, c)
    return s+''.join(rect(x-2.5, y-h+26, 5, h-30, c) for x in range(x0+18, x1, 36))+''.join(rect(x-7, y-h-8, 14, h+8, c)+el(x, y-h-12, 9, 9, c) for x in range(x0, x1, 252))+''.join(tr(f'M{x} {y-h+30}L{x+36} {y-12}M{x+36} {y-h+30}L{x} {y-12}', c, 2.5) for x in range(x0, x1, 36))
def pont_arts(t, homme=1, part=None):
    """Une seule image : le soleil, le pont, lui. Tablier à y = 862."""
    s = rect(-400, -400, 1900, 2300, RO)
    s += nuages(t, RC)
    s += el(HX, 566, 300, 300, PA)
    if part == 0: return s
    if part == 1: s = ''
    if part != 1: s += mets(540, 846, 1.35, dep(-540, 0, ville(0, VLOIN, VPRES, VTRAIT, (RO, RC, PA))))   # la même ville qu'au plan 31
    s += rect(-400, 838, 1900, 1100, EN)
    # le reflet du soleil et l'ombre du pont sur l'eau
    s += reflet(HX, 1062, 1420, 400, t, RO, 6, 30, .8)+reflet(HX, 1076, 1400, 230, t+2, PA, 4, 36, .8)+eau(1050, 1390, t, (EF, ED), 3, 16, x0=-300, x1=1400, w=(4, 7), l=(90, 200))
    # l'arche de fer : deux membrures, des croisillons, des rivets ; les piles en pierre de taille
    Y = lambda u, d=0: 1046-240*.5*(1-u*u)*1.0+d
    for cx in (-430, HX, 1510):
        U = [i/8 for i in range(-8, 9)]
        s += ''.join(tr(f'M{cx+a*455:.0f} 884L{cx+b*455:.0f} {Y(b):.0f}M{cx+b*455:.0f} 884L{cx+a*455:.0f} {Y(a):.0f}', '#2c211d', 5) for a, b in zip(U, U[1:]))+''.join(tr(f'M{cx+u*455:.0f} 868V{Y(u):.0f}', NO, 8) for u in U)
        s += tr(f'M{cx-455} 1046Q{cx} 806 {cx+455} 1046', NO, 26)+tr(f'M{cx-455} 1036Q{cx} 796 {cx+455} 1036', RN, 4)+''.join(el(cx+u*455, Y(u)+1, 4, 4, RN) for u in U)
    for x in (HX-485, HX+485):
        s += p(f'M{x-44} 868H{x+44}V1090H{x-44}Z', '#2e221d')+rect(x+14, 868, 30, 222, NO)+''.join(rect(x-44, y, 88, 4, NO)+rect(x-44+(22 if (y//37) % 2 else 50), y, 4, 37, NO) for y in range(900, 1086, 37))+rect(x-56, 1026, 112, 24, '#4a3029')+rect(x-56, 1046, 112, 6, NN)+rect(x-64, 1088, 128, 12, NN)
    for x in (164, 916): s += mets(x, 868, .60, reverbere(0, 1 if t < 60 else 0, 0))
    if homme: s += mets(HX, 866, .80, clamence(souffle=3*S(t*2.6), tete=-.6*rampe(2.1, 2.9, t), vent=6*S(t*2), dx=5))
    return s+garde(866, 118, NO)+rect(-400, 860, 1900, 26, NO)+rect(-400, 886, 1900, 6, '#4a3029')+''.join(el(x, 873, 3.2, 3.2, RN) for x in range(-390, 1490, 36))
RAIL = 745
VOL = [(96, .56, .16, -1), (232, .60, 0, -1), (352, .52, .24, -1), (752, .58, .06, 1), (884, .54, .2, 1), (1010, .6, .3, 1)]
def mouettes_pont(t, t0=2.70):
    """Elles attendent sur la rambarde, puis partent toutes au rire."""
    s = ''
    for j, (x, k, d, sg) in enumerate(VOL):
        u = t-t0-d
        if u < 0: s += mets(x, RAIL, k*sg, posee(NO, 3*S(t*5+j*2)), ky=k)
        else: a = u*u; s += mets(x+sg*(30*u+190*a), RAIL-24-170*u-190*a, k*(.72+.5*u+.5*a), mouette(bat(u*1.35, j)), sg*(-8))
    return s


def scene_arts(t, part=None):
    if t > 60:                                                        # 32 : la même image, sans lui ; une mouette se pose à sa place
        m = sort(76.0, 77.0, t); s = pont_arts(t, 0, part); z_ = mix(1.07, 1.0, rampe(75.4, 77.6, t))
        if part == 0: return cam(HX, 700, z_, s, oy=700)
        for x, k, sg, *_ in ((232, .60, -1), (884, .54, 1)): s += mets(x, RAIL, k*sg, posee(NO, 3*S(t*4+x)), ky=k)
        x, y = mix(HX+420, HX+10, m), mix(330, RAIL, m); s += mets(x, y, .62, posee(NO, 3*S(t*5))) if m > .985 else mets(x, y-26, .60, mouette(bat(t*1.2)), -10*(1-m))
        return cam(HX, 700, mix(1.07, 1.0, rampe(75.4, 77.6, t)), s, oy=700)
    s = cam(HX, 700, 1+.045*t, pont_arts(t)+mouettes_pont(t), oy=700)
    f = _f(3.42, 4.0, t)                                              # une mouette fonce sur la caméra ; on se retourne avec elle
    return s+grande_aile(f) if f > 0 else s
def grande_aile(f):
    """0 → 1 : elle arrive et couvre tout ; 1 → 2 : elle s'éloigne vers le ciel d'en face."""
    if f <= 1: k = zoom(.55, 46, f**1.25); return mets(mix(90, 540, f), mix(700, 640, f)-90*S(PI*f), k, mouette(.5-.5*C(7*f)), -12*(1-f))
    q = 1-(2-f)**2; return mets(mix(540, 700, q), mix(640, 250, q), zoom(46, .62, 1-(2-f)**2.4), mouette(.5-.5*C(7+9*(f-1))), 8*q)


# ------------------------------------------------------------ 3 : il se retourne, le pont vide
VX, VY = 540, 560
def D3(x, z, y=0): return VX+x/z, VY+(420-y)/z                         # x, y en pixels à z = 1
def plan3(t):
    u = t-3.9; s = fond(EC)
    for x, y, w, h in ((180, 170, 380, 30), (820, 110, 420, 26), (640, 330, 420, 18), (90, 400, 260, 14)): X = x-10*u; s += p(f'M{X-w:.0f} {y}C{X-w*.4:.0f} {y-h*2:.0f} {X:.0f} {y-h*.3:.0f} {X+w*.3:.0f} {y-h*1.4:.0f}C{X+w*.6:.0f} {y-h*2:.0f} {X+w*.8:.0f} {y} {X+w:.0f} {y}C{X+w*.3:.0f} {y+h*.7:.0f} {X-w*.5:.0f} {y+h*.6:.0f} {X-w:.0f} {y}Z', PA)
    lo, pr, tt = '#a08970', '#33261f', '#7d6a57'
    s += toits(51, -30, 1110, 570, lo, None, (30, 96))+dome(540, 500, .86, '#55443a', '#33261f')+toits(52, -30, 330, 572, pr, (RO, RC, PA), (24, 66), .2)+toits(53, 750, 1110, 572, pr, (RO, RC, PA), (24, 66), .2)
    s += rect(300, 474, 480, 96, '#3d2e27')+p('M452 474L540 424L628 474Z', '#33261f')+tr('M462 472L540 428L618 472', tt, 4)+''.join(rect(462+i*22, 478, 9, 86, tt) for i in range(8) if i not in (3, 4))+p('M518 568V520Q540 494 562 520V568Z', NO)
    s += ''.join(rect(314+i*28, 492, 11, 24, RC if i in (1, 13) else '#1d1511')+rect(314+i*28, 530, 11, 30, RO if i in (3, 12, 15) else '#1d1511') for i in range(17) if not 5 <= i <= 11)+rect(296, 466, 488, 9, tt)+rect(296, 520, 160, 4, tt)+rect(624, 520, 160, 4, tt)
    s += rect(-10, 566, 1100, 900, EF)+eau(580, 1300, t, (EC, ED, ET), 8, 60)
    # le tablier, lames en travers ; la caméra avance un peu
    a = 330; pl = lambda P, c, **k: p(poly([D3(*q) for q in P]), c, **k); av = 0
    s += pl([(-a, 9), (a, 9), (a, .3), (-a, .3)], RO)
    for i in range(60):
        z = 9-((i*.15+av) % 9); 
        if z > .32: s += pl([(-a, z), (a, z), (a, z*.985), (-a, z*.985)], RF)
        if i % 3 == 0 and z > .5: x = -a+97*(i % 7); s += pl([(x, z), (x+8, z), (x+8, z-.15*min(1, z/2)), (x, z-.15*min(1, z/2))], RF)
        if i % 5 == 0 and z > .5: x = -a+66*((i*7) % 10); s += pl([(x, z), (x+66, z), (x+66, z-.14*min(1, z/2)), (x, z-.14*min(1, z/2))], RC, op=.8)
    # son ombre, seule sur les planches : le soleil est derrière nous
    tour = 1-sort(3.95, 4.9, t); pli = 7*S(t*1.8)                       # il se retourne : l'ombre pivote sur ses pieds, puis reste là
    s += p(ombre(lambda e, h: D3(e*.82*(1-.35*tour)-520*tour*(h/474)**1.2+(pli*S(PI*(h-92)/244)*(1 if e > 0 else .4) if 92 < h < 336 else 0), 1/(1/.42-(1/.42-1/2.0)*(h/474)**.62))), NO, op=.92)
    for sg in (-1, 1):
        X = a*sg; s += pl([(X, 9, 150), (X, .3, 150), (X, .3, 138), (X, 9, 138)], NO)+pl([(X, 9, 12), (X, .3, 12), (X, .3, 0), (X, 9, 0)], NO)
        for i in range(34):
            z = 6*.9**(i-(av*2 % 1)); 
            if z < .33: break
            z2 = z*.9; s += pl([(X, z, 150), (X, z*.985, 150), (X, z*.985, 0), (X, z, 0)], NO)+tr('M%.1f %.1fL%.1f %.1fM%.1f %.1fL%.1f %.1f' % (*D3(X, z, 140), *D3(X, z2, 8), *D3(X, z, 8), *D3(X, z2, 140)), NO, 4/z**.7)
        for z in (3.4, 1.7, .95): (x, y), (x2, y2) = D3(X, z), D3(X, z, 520); s += mets(x, y, (y-y2)/700, reverbere(0, 1, 0))
    # les oiseaux s'éloignent, une plume tombe
    for j, (x, y, d) in enumerate(((-300, 330, 0), (-120, 420, .1), (90, 300, .05), (260, 390, .15), (380, 250, .2), (-420, 200, .12), (30, 460, .22))):
        k = 1/(1+1.5*max(0, u+.25+d)); s += mets(VX+x*(.35+.75*k), 470-y*(.25+.85*k), .13+.62*k, mouette(bat(t*1.1, j)), 6*(-1)**j)
    s += mets(690+60*S(t*2.3), 250+230*u, .62, plume(1, PA)+plume(0), 22*S(t*2.3+1)-10)
    s = cam(VX, VY, 1+.03*u, s, oy=VY)
    return s+(grande_aile(1+_f(4.0, 4.55, t)) if t < 4.55 else mets(700-26*(t-4.55), 250+16*(t-4.55), .62/(1+.8*(t-4.55)), mouette(.5-.5*C(16+(t-4.55)*11)), 8))


# ------------------------------------------------------------ 4 : son reflet se brise ; les bandes deviennent les marches du palais
def plan4(t):
    u = t-6.0; s = fond(EF)
    r0 = rampe(6.75, 8.1, t); L4 = el(540, 800, 330, 330, RO)+g('translate(540 -120) scale(2.15 -2.15)', clamence(lum=RC, dx=5, detail=None))
    s += eau(120, 1390, t, (EC, ED, '#ad9a80'), 12, 80, w=(3, 8))
    n = 30; h = 44; q = rampe(7.75, 8.5, t); amp = 5+170*r0**1.6
    for i in range(n):
        y = 60+i*h; f = 1+.25*S(i*1.3); dx = amp*S(i*2.4+t*(2.2+.5*S(i)))*f*(1-.0*q)+(-1)**i*260*r0**2*S(i*.9+.6); m = 2+7*r0
        s += clip(f'M-400 {y+m*S(t*3+i):.1f}Q540 {y-20*S(t*2.4+i*1.2):.1f} 1500 {y+m*S(t*3+i+1):.1f}V{y+h-m*.8+m*S(t*3+i+1.4):.1f}Q540 {y+h-20*S(t*2.4+i*1.2):.1f} -400 {y+h-m*.8+m*S(t*3+i+.5):.1f}Z', dep(dx, 0, L4))
    s += rect(-10, -10, 1100, 74, NO)+rect(-10, 64, 1100, 10, EF)
    return s


# ------------------------------------------------------------ 5, 6 : le palais de justice. Un rond de lumière le suit.
MH = 34
def palais(l):
    """l = 1 : vu dans la lumière ; 0 : dans la nuit."""
    a, b, c, d, e = (RO, RC, PA, RF, '#b5441a') if l else ('#1b1615', EN, ED, NN, '#231d1b')
    s = fond(a)+p('M-60 -900H1140V-60H-60Z', a)
    if not l:
        for y in (-420, -250, 20, 130): s += p(f'M-20 {y}C300 {y-40} 700 {y+34} 1100 {y-14}V{y+16}C700 {y+60} 300 {y-6} -20 {y+34}Z', '#201a19')
    s += p('M60 252L540 40L1020 252Z', b)+p('M150 236L540 66L930 236Z', d)+rect(40, 250, 1000, 26, c)+rect(60, 276, 960, 62, b)+rect(40, 336, 1000, 14, c)
    s += el(540, 176, 40, 40, b)+tr('M540 146V206M508 166H572M508 166L496 190H520ZM572 166L560 190H584Z', c, 5)+''.join(rect(120+i*60, 292, 30, 30, d) for i in range(15) if i != 7)
    s += rect(80, 350, 920, 510, d)+rect(440, 470, 200, 390, NO)+rect(424, 452, 232, 18, b)+tr('M540 470V860', a, 5)+''.join(rect(456+j*92, 500+i*116, 76, 92, d) for i in range(3) for j in range(2))
    for x in (140, 276, 412, 668, 804, 940):
        x -= 0; s += rect(x-46, 350, 92, 24, c)+p(f'M{x-36} 374H{x+36}L{x+42} 836H{x-42}Z', b)+p(f'M{x-36} 374H{x-14}L{x-18} 836H{x-42}Z', c)+''.join(tr(f'M{x+o} 380L{x+o*1.16:.0f} 830', d, 4) for o in (-4, 10, 24))+rect(x-52, 836, 104, 26, c)
    for i in range(50): y = 860+i*MH; s += rect(-60, y, 1200, MH+1, e if l else '#2c2523')+rect(-60, y, 1200, 7, c if l else EF)
    for sg in (-1, 1): x = 540+sg*430; s += p(f'M{x-60} 860L{x-60} 1052H{x+60}V860Z', b)+rect(x-74, 1040, 148, 24, c)+rect(x-74, 846, 148, 22, c)+rect(x-9, 640, 18, 210, NO)+el(x, 618, 30, 36, PA if l else EF, NO, 6)
    return s


# ------------------------------------------------------------ 7 à 10 : la rue, qui est une scène
def immeuble(x, l, h, c, c2, v, seed, bout=None):
    r = random.Random(seed); y = 800-h; s = rect(x, y, l, h+14, c)+p(f'M{x-6} {y}L{x+16} {y-86}H{x+l-16}L{x+l+6} {y}Z', EF)+tr(f'M{x+20} {y-70}H{x+l-20}M{x+12} {y-40}H{x+l-12}', ED, 3)+rect(x-8, y-5, l+16, 14, c2)
    n = max(2, round(l/92)); w = l/n
    for i in range(n):
        X = x+i*w+w*.5; s += p(f'M{X-18} {y-8}V{y-48}Q{X} {y-70} {X+18} {y-48}V{y-8}Z', c)+rect(X-11, y-46, 22, 36, NO)
        for j in range(int((h-150)//112)):
            Y = y+34+j*112; ou = r.random() < .3; s += rect(X-17, Y, 34, 66, NO if not ou else RC)+tr(f'M{X} {Y}V{Y+66}', c2, 3)
            for sg in (-1, 1): s += rect(X+sg*26-8.5, Y-2, 17, 70, v)+''.join(tr(f'M{X+sg*26-6} {Y+8+k*12}h12', c, 2) for k in range(5))
            s += rect(X-38, Y+68, 76, 6, c2)+''.join(rect(X-36+k*9, Y+52, 2.5, 18, NO) for k in range(9))
    return s
FACADES = immeuble(-60, 250, 560, '#d1bfa2', EC, EF, 1)+immeuble(190, 220, 470, '#9f8c74', EC, '#514640', 2)+immeuble(410, 300, 610, EC, PA, EF, 3)+immeuble(710, 200, 500, '#baa78b', EC, '#514640', 4)+immeuble(910, 240, 580, '#d1bfa2', EC, EF, 5)
def rue(t, soleil=(800, 190, 118, RO)):
    s = p('M-40 -40H1120V1400H-40Z', PA)
    for x, y, w, h in ((200, 90, 300, 22), (560, 40, 260, 16), (980, 300, 200, 14)): X = x+8*S(t*.4+x); s += p(f'M{X-w:.0f} {y}C{X-w*.4:.0f} {y-h*2:.0f} {X:.0f} {y-h*.3:.0f} {X+w*.3:.0f} {y-h*1.4:.0f}C{X+w*.6:.0f} {y-h*2:.0f} {X+w*.8:.0f} {y} {X+w:.0f} {y}Z', EC)
    s += (el(*soleil[:3], soleil[2], soleil[3]) if soleil else '')+FACADES
    # rez-de-chaussée : le café et son store
    s += rect(-40, 690, 1160, 126, ED)+rect(-40, 690, 1160, 9, EC)+''.join(rect(20+i*150, 716, 96, 96, NO)+rect(26+i*150, 722, 84, 70, EF)+p(f'M{26+i*150} 792V750L{70+i*150} 722H{96+i*150}L{40+i*150} 792Z', '#514640') for i in range(8))
    b = 3*S(t*1.6); s += p(f'M396 684H724L752 {752+b:.0f}H368Z', RO)+''.join(p(f'M{396+i*41} 684H{416.5+i*41}L{392+i*48} {752+b:.0f}H{368+i*48}Z', PA) for i in range(8))+''.join(p(f'M{368+i*24} {751+b:.0f}h24v10a12 12 0 0 1 -24 0Z', RO if i % 2 else PA) for i in range(16))
    s += rect(-40, 814, 1160, 60, '#9f8c74')+rect(-40, 872, 1160, 12, EC)+rect(-40, 884, 1160, 10, EF)+rect(-40, 892, 1160, 510, EF)
    for i in range(16): s += tr(f'M{-30+i*76} {900+i%3*9}h36', EF, 4)
    return s
def clous():
    s = ''
    for j, y in enumerate((968, 1098)):
        for i in range(-1, 24): s += el(i*50+(12 if j else 0), y, 12+3*j, 6+1.5*j, EF)+el(i*50+(12 if j else 0), y-3, 11+3*j, 5+1.5*j, PA)
    return s


# ------------------------------------------------------------ 11, 12 : le salon, puis le miroir (1560, 520)
MX, MY = 1560, 560
def salon(t):
    s = rect(-200, -400, 2600, 1500, EN)+''.join(rect(-200+i*64, -400, 26, 1500, '#2d2523') for i in range(41))+rect(-200, 940, 2600, 24, EF)+rect(-200, 964, 2600, 110, '#2f2725')+rect(-200, 1070, 2600, 12, NN)
    s += rect(-200, 1082, 2600, 700, RN)+''.join(tr(f'M-200 {1082+a}H2400', NN, 4) for a in (40, 92, 160, 250))+''.join(tr(f'M{-200+i*170+(i*53)%80} {(1082, 1122, 1174, 1242)[i%4]}l-20 {(40, 52, 68, 90)[i%4]}', NN, 4) for i in range(16))
    # la fenêtre et la nuit
    s += rect(268, 60, 544, 900, EF)+rect(292, 84, 496, 860, '#221b1a')+el(640, 260, 62, 62, EC)+toits(31, 292, 788, 944, NN, (RO, RC), (90, 190), .2)+p('M292 1000V84H-10V1000Z', EN, op=0)
    s += rect(531, 84, 18, 860, EF)+rect(292, 330, 496, 12, EF)+rect(292, 640, 496, 12, EF)+p(f'M330 1090L250 1500H860L760 1090Z', EC, op=.10)
    # un fauteuil vide, une lampe
    s += rect(1010, 440, 9, 610, NO)+p('M946 450L976 330H1054L1084 450Z', RO)+p('M946 450L976 330H1000L978 450Z', RC)+el(1015, 1056, 56, 12, NO)
    s += p('M900 1130V900C896 800 930 760 1000 760H1130C1200 760 1230 800 1226 900V1130Z', NO)+p('M880 1130V960C880 920 936 920 936 960V1040H1190V960C1190 920 1246 920 1246 960V1130Z', '#241e1c')+tr('M936 960V1040H1190V960', EF, 5)+rect(900, 1130, 16, 40, NO)+rect(1210, 1130, 16, 40, NO)
    # la cheminée et le trumeau
    s += rect(1190, 950, 740, 34, EC)+rect(1220, 984, 680, 200, EF)+rect(1330, 1030, 460, 160, NN)+rect(1220, 984, 680, 12, NO)+rect(1190, 950, 740, 8, PA)
    s += rect(1262, 100, 596, 850, RF)+rect(1276, 114, 568, 822, RO)+rect(1300, 138, 520, 774, NO)+p('M1262 100Q1560 -40 1858 100Z', RO)+p('M1330 92Q1560 -6 1790 92Z', RF)+el(1560, 62, 24, 20, RC)
    g_ = rect(1306, 144, 508, 762, '#4b403b')+''.join(rect(1306+i*46, 144, 18, 762, '#524640') for i in range(12))+p('M1306 906V560L1720 144H1814V300L1500 906Z', ET, op=.35)
    sou = 3*S(t*2.4); lui_ = lambda a: mets(MX+20, 1190, 1.72, clamence(lum=RC, dx=-6, detail=None, souffle=sou, tete=a+.4*S(t*1.2), face=True))
    f = douce(25.35, 25.75, t); d = douce(25.7, 26.5, t); F_ = [(1604, 140), (1572, 250), (1600, 330), (1566, 452), (1592, 540), (1560, 650), (1586, 760), (1554, 910)]
    if d <= 0: g_ += lui_(0)
    else:                                                             # la fêlure le coupe en deux, chaque moitié prend son côté
        G, D = 'M1200 140'+''.join(f'L{x} {y}' for x, y in F_)+'H1200Z', 'M1900 140'+''.join(f'L{x} {y}' for x, y in F_)+'H1900Z'
        g_ += clip(G, dep(-30*d, 26*d, lui_(-2.5*d)))+clip(D, dep(34*d, -30*d, lui_(3*d))+p('M1300 140H1900V910H1300Z', NN, op=.16*d))
    if f > 0:
        n = f*(len(F_)-1); m = int(n); P_ = F_[:m+1]+([(mix(F_[m][0], F_[m+1][0], n-m), mix(F_[m][1], F_[m+1][1], n-m))] if m < len(F_)-1 else []); g_ += fil(P_, PA, 7)
        for (x, y), (u, w), z in ((F_[2], (120, -70), 0), (F_[3], (-130, -40), .1), (F_[4], (140, 60), .15), (F_[5], (-110, 80), .2)):
            e = rampe(.3+z, .8+z, f); g_ += tr(f'M{x} {y}l{u*e*.5:.0f} {w*e*.3:.0f}l{u*e*.5:.0f} {w*e*.7:.0f}', PA, 4) if e > 0 else ''
    e = _f(26.5, 27.4, t)
    if e > 0:                                                         # le souvenir remonte
        y = mix(930, 110, e*e*(3-2*e)); g_ += p('M1290 960'+''.join(f'L{x} {y+9*S(x*.022+t*5)+5*S(x*.05-t*3.4):.1f}' for x in range(1290, 1841, 14))+'V960Z', '#362e2b')+fil([(x, y+9*S(x*.022+t*5)+5*S(x*.05-t*3.4)) for x in range(1290, 1841, 14)], EC, 5)+clip(f'M1290 {y+16:.0f}H1840V960H1290Z', eau(y+20, 930, t, ('#8a7768', EN, EF), 6, 60, x0=1290, x1=1830, l=(40, 90), w=(2, 4)))
    return s+clip('M1306 144h508v762h-508Z', g_)
