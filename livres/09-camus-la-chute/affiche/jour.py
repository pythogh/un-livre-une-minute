"""Livre 9 · le pont des Arts (1 à 4, 32), le palais (5, 6), la rue qui est une scène (7 à 10), le salon (11, 12)."""
from commun import *
from commun import _f

# ------------------------------------------------------------ 1, 2, 32 : le pont des Arts au crépuscule. Tablier à y = 800, lui en (430, 790)
HX = 430
def garde(y, h, c, x0=-20, x1=1100, w=4):
    """Garde-corps à croisillons."""
    s = rect(x0, y-h, x1-x0, 7, c)+rect(x0, y-6, x1-x0, 6, c)
    for x in range(x0, x1, 45): s += tr(f'M{x} {y-h}V{y}M{x} {y-h+6}L{x+45} {y-5}M{x+45} {y-h+6}L{x} {y-5}', c, w*.45 if w < 4 else 2)+rect(x-2, y-h-3, 5, h+3, c)
    return s


def pont_arts(t, homme=1, vol=1, coucher=0):
    s = fond(RO)
    for x, y, w, h in ((230, 130, 420, 26), (860, 215, 380, 22), (330, 330, 460, 20), (930, 410, 330, 14), (120, 455, 260, 12)):
        X = x+9*t % 60*0+7*S(t*.25+y); s += p(f'M{X-w:.0f} {y}C{X-w*.5:.0f} {y-h*1.6:.0f} {X-w*.1:.0f} {y-h*.4:.0f} {X+w*.2:.0f} {y-h:.0f}C{X+w*.6:.0f} {y-h*1.5:.0f} {X+w*.8:.0f} {y-h*.2:.0f} {X+w:.0f} {y}C{X+w*.4:.0f} {y+h*.8:.0f} {X-w*.4:.0f} {y+h*.5:.0f} {X-w:.0f} {y}Z', RC)
    s += el(742, 548, 132, 132, PA)+rect(-10, 560, 1100, 180, RO)*0
    # la rive : la coupole de l'Institut, les toits
    s += toits(5, -30, 1100, 700, '#7a5a4e', None, (70, 130))+toits(6, -40, 1100, 706, EF, None, (40, 92), clair='#7a6b65')
    s += p('M206 620V560H222C222 500 262 470 290 464V436H302V464C330 470 370 500 370 560H386V620Z', EF)+rect(168, 600, 256, 108, EF)+p('M232 556C236 508 264 484 286 478V556Z', '#7a6b65')+''.join(rect(186+i*30, 622, 9, 60, '#7a6b65') for i in range(8))+rect(292, 416, 8, 24, EF)
    s += rect(-10, 700, 1100, 14, ED)
    # la Seine
    s += rect(-10, 712, 1100, 700, ET)+eau(724, 1390, t, (EC, EF, EC, '#a8a3a0'), 3, 120, w=(2, 8))+reflet(742, 722, 1330, 190, t, PA, 4, 21)+reflet(742, 740, 1290, 330, t+2, RC, 6, 37)
    # arches légères en fer, piles de pierre
    for i in range(-1, 5):
        a = i*270+15; s += p(f'M{a} 806H{a+270}V836Q{a+135} 772 {a} 836Z', 'none')+tr(f'M{a+18} 916Q{a+135} 756 {a+252} 916', EN, 13)+tr(f'M{a+30} 914Q{a+135} 782 {a+240} 914', EN, 4)
        for k in range(1, 9): u = k/9; x = a+18+234*u; y = 916-320*u*(1-u); s += tr(f'M{x:.0f} 806V{y:.0f}', EN, 4)
        s += p(f'M{a-20} 806H{a+20}V1010L{a} 1026L{a-20} 1010Z', ED)+rect(a-28, 900, 56, 16, EF)+rect(a+4, 916, 15, 96, NO, op=.4)
        for j in range(4): s += tr(f'M{a-46+j*4} {1034+j*13}h{92-j*8}', EN, 5)
    s += garde(770, 44, ED)+rect(-10, 768, 1100, 34, '#8a7a72')+''.join(tr(f'M{x} 770L{x-6} 800', EF, 2) for x in range(-10, 1100, 22))
    if homme: s += p(f'M{HX-20} 794L{HX-230} 806H{HX-90}L{HX+22} 796Z', NO, op=.55)+mets(HX, 794, .30, clamence(souffle=3*S(t*2.6), tete=-.35-.25*rampe(1.6, 2.4, t) if t < 10 else 0, vent=6*S(t*2)))
    s += rect(-10, 800, 1100, 13, NO)+rect(-10, 811, 1100, 5, EF)+garde(802, 46, NO)
    for x in (180, 640, 980): s += rect(x-3, 640, 6, 120, NO)+el(x, 632, 11, 13, PA)+tr(f'M{x-11} 646H{x+11}', NO, 5)
    return s


VOL = [(150, .30, 0, -1), (212, .31, .16, -1), (300, .29, .05, -1), (350, .32, .22, -1), (520, .30, .02, 1), (585, .31, .12, 1), (700, .30, .20, 1), (820, .29, .09, 1), (905, .31, .26, 1)]
def mouettes_pont(t, t0=2.70):
    """Elles attendent sur la rambarde, puis partent toutes au rire."""
    s = ''
    for j, (x, k, d, sg) in enumerate(VOL):
        u = t-t0-d
        if u < 0: s += mets(x, 757, k*sg if sg < 0 else k, posee(NO, 3*S(t*5+j*2) if (t*1.3+j*.7) % 2 > 1.4 else 0), ky=k)
        else: a = u*u; s += mets(x+sg*(20*u+150*a)+(x-HX)*.5*a, 742-75*u-105*a, k*(.62+.9*u+.8*a), mouette(bat(u*1.35, j)), sg*(-8), None)
    return s


def scene_arts(t):
    if t > 60:                                                        # 32 : le même cadre que 2, sans lui
        u = t-75.7; z = zoom(2.7, 1.55, rampe(0, 1.94, u)); m = sort(76.05, 77.0, t); s = pont_arts(t, 0)
        for x, k, q in ((236, .31, 0), (640, .30, 2)): s += mets(x, 757, k, posee(NO, 3*S(t*4+q)))
        x, y = mix(HX+190, HX, m), mix(560, 757, m); s += mets(x, y-10*(1-m), .33, posee(NO, 3*S(t*5))) if m > .985 else mets(x, y-10, .34, mouette(bat(t*1.2)))
        return cam(HX+60*rampe(0, 1.9, u), 720, z, s, ox=mix(500, 520, rampe(0, 1.9, u)))
    q = rampe(-.35, 2.6, t); q0 = rampe(-.35, 2.6, 0); q = (q-q0)/(1-q0); z = zoom(1.0, 2.75, q)*(1+.02*max(0, t-2.4))
    s = cam(mix(540, HX, q), mix(640, 722, q), z, pont_arts(t)+mouettes_pont(t), ox=mix(540, 520, q))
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
    s += toits(12, -30, 1100, 566, ET, None, (40, 90))+rect(300, 470, 480, 98, EF)+p('M452 470L540 410L628 470Z', EF)+p('M500 568V520Q540 480 580 520V568Z', NO)+''.join(rect(318+i*28, 492, 11, 26, ET)+rect(318+i*28, 532, 11, 30, ET) for i in range(17) if not 6 <= i <= 9)+rect(300, 464, 480, 8, ED)
    s += rect(-10, 566, 1100, 900, ET)+eau(580, 1300, t, (EC, EF, EC), 8, 60)
    # le tablier, lames en travers ; la caméra avance un peu
    a = 330; pl = lambda P, c, **k: p(poly([D3(*q) for q in P]), c, **k); av = .5*u
    s += pl([(-a, 9), (a, 9), (a, .3), (-a, .3)], RO)
    for i in range(60):
        z = 9-((i*.15+av) % 9); 
        if z > .32: s += pl([(-a, z), (a, z), (a, z*.985), (-a, z*.985)], RF)
        if i % 3 == 0 and z > .5: x = -a+97*(i % 7); s += pl([(x, z), (x+8, z), (x+8, z-.15*min(1, z/2)), (x, z-.15*min(1, z/2))], RF)
        if i % 5 == 0 and z > .5: x = -a+66*((i*7) % 10); s += pl([(x, z), (x+66, z), (x+66, z-.14*min(1, z/2)), (x, z-.14*min(1, z/2))], RC, op=.8)
    # son ombre, seule sur les planches : le soleil est derrière nous
    s += p(ombre(lambda e, h: D3(e*1.15+10*S(t*2)*(h/474), 1/(1/.42-(1/.42-1/2.6)*(h/474)**.62))), NO, op=.9)
    for sg in (-1, 1):
        X = a*sg; s += pl([(X, 9, 150), (X, .3, 150), (X, .3, 138), (X, 9, 138)], NO)+pl([(X, 9, 12), (X, .3, 12), (X, .3, 0), (X, 9, 0)], NO)
        for i in range(34):
            z = 6*.9**(i-(av*2 % 1)); 
            if z < .33: break
            z2 = z*.9; s += pl([(X, z, 150), (X, z*.985, 150), (X, z*.985, 0), (X, z, 0)], NO)+tr('M%.1f %.1fL%.1f %.1fM%.1f %.1fL%.1f %.1f' % (*D3(X, z, 140), *D3(X, z2, 8), *D3(X, z, 8), *D3(X, z2, 140)), NO, 4/z**.7)
        for z in (3.4, 1.7, .95): z = z/(1+.1*u); (x, y), (x2, y2) = D3(X, z), D3(X, z, 520); s += tr(f'M{x:.0f} {y:.0f}L{x2:.0f} {y2:.0f}', NO, 15/z)+el(x2, y2-22/z, 26/z, 32/z, PA, NO, 6/z)+rect(x2-20/z, y2-62/z, 40/z, 12/z, NO)
    # les oiseaux s'éloignent, une plume tombe
    for j, (x, y, d) in enumerate(((-300, 330, 0), (-120, 420, .1), (90, 300, .05), (260, 390, .15), (380, 250, .2), (-420, 200, .12), (30, 460, .22))):
        k = 1/(1+1.5*max(0, u+.25+d)); s += mets(VX+x*(.35+.75*k), 470-y*(.25+.85*k), .13+.62*k, mouette(bat(t*1.1, j)), 6*(-1)**j)
    s += mets(690+60*S(t*2.3), 250+230*u, .62, plume(1, PA)+plume(0), 22*S(t*2.3+1)-10)
    return s+(grande_aile(1+_f(4.0, 4.55, t)) if t < 4.55 else mets(700-26*(t-4.55), 250+16*(t-4.55), .62/(1+.8*(t-4.55)), mouette(.5-.5*C(16+(t-4.55)*11)), 8))


# ------------------------------------------------------------ 4 : son reflet se brise ; les bandes deviennent les marches du palais
def plan4(t):
    u = t-6.0; s = fond(ET)
    r0 = rampe(6.75, 8.1, t); L4 = el(540, 800, 330, 330, RO)+g('translate(540 -120) scale(2.15 -2.15)', clamence(lum=RC, dx=5, detail=None))
    s += eau(120, 1390, t, (EC, EF, '#a8a3a0'), 12, 80, w=(3, 8))
    n = 30; h = 44; q = rampe(7.75, 8.5, t); amp = 5+170*r0**1.6
    for i in range(n):
        y = 60+i*h; f = 1+.25*S(i*1.3); dx = amp*S(i*2.4+t*(2.2+.5*S(i)))*f*(1-.0*q)+(-1)**i*260*r0**2*S(i*.9+.6); m = 2+7*r0
        s += clip(f'M-400 {y+m*S(t*3+i):.1f}Q540 {y-20*S(t*2.4+i*1.2):.1f} 1500 {y+m*S(t*3+i+1):.1f}V{y+h-m*.8+m*S(t*3+i+1.4):.1f}Q540 {y+h-20*S(t*2.4+i*1.2):.1f} -400 {y+h-m*.8+m*S(t*3+i+.5):.1f}Z', dep(dx, 0, L4))
    s += rect(-10, -10, 1100, 74, NO)+rect(-10, 64, 1100, 10, EF)
    return s
def marches4(t, dy):
    """Les bandes d'eau s'étirent et deviennent les marches : mêmes hauteurs que dans palais()."""
    s = ''
    for i in range(6, 47):
        y = 860+i*MH-dy; q = sort(7.70+.022*((i*7) % 18), 8.18+.022*((i*7) % 18), t); l = 760*q; x = 540+130*S(i*2.1)*(1-q)
        if q > 0: k = 1-q; s += p(f'M{x-l:.0f} {y+MH*.5*k:.0f}Q{x:.0f} {y-14*k:.0f} {x+l:.0f} {y+MH*.5*k:.0f}V{y+MH*(1-.5*k):.0f}Q{x:.0f} {y+MH+10*k:.0f} {x-l:.0f} {y+MH*(1-.5*k):.0f}Z', '#39322f')+tr(f'M{x-l:.0f} {y+MH*.5*k+3:.0f}Q{x:.0f} {y-14*k+3:.0f} {x+l:.0f} {y+MH*.5*k+3:.0f}', EF, 6)
    return s


# ------------------------------------------------------------ 5, 6 : le palais de justice. Un rond de lumière le suit.
MH = 34
def palais(l):
    """l = 1 : vu dans la lumière ; 0 : dans la nuit."""
    a, b, c, d, e = (RO, RC, PA, RF, '#b5441a') if l else ('#1c1817', EN, ED, NN, '#292321')
    s = fond(a)+p('M-60 -900H1140V-60H-60Z', a)
    if not l:
        for y in (-420, -250, 20, 130): s += p(f'M-20 {y}C300 {y-40} 700 {y+34} 1100 {y-14}V{y+16}C700 {y+60} 300 {y-6} -20 {y+34}Z', '#241f1d')
    s += p('M60 252L540 40L1020 252Z', b)+p('M150 236L540 66L930 236Z', d)+rect(40, 250, 1000, 26, c)+rect(60, 276, 960, 62, b)+rect(40, 336, 1000, 14, c)
    s += el(540, 176, 40, 40, b)+tr('M540 146V206M508 166H572M508 166L496 190H520ZM572 166L560 190H584Z', c, 5)+''.join(rect(120+i*60, 292, 30, 30, d) for i in range(15) if i != 7)
    s += rect(80, 350, 920, 510, d)+rect(440, 470, 200, 390, NO)+rect(424, 452, 232, 18, b)+tr('M540 470V860', a, 5)+''.join(rect(456+j*92, 500+i*116, 76, 92, d) for i in range(3) for j in range(2))
    for x in (140, 276, 412, 668, 804, 940):
        x -= 0; s += rect(x-46, 350, 92, 24, c)+p(f'M{x-36} 374H{x+36}L{x+42} 836H{x-42}Z', b)+p(f'M{x-36} 374H{x-14}L{x-18} 836H{x-42}Z', c)+''.join(tr(f'M{x+o} 380L{x+o*1.16:.0f} 830', d, 4) for o in (-4, 10, 24))+rect(x-52, 836, 104, 26, c)
    for i in range(50): y = 860+i*MH; s += rect(-60, y, 1200, MH+1, e if l else '#39322f')+rect(-60, y, 1200, 7, c if l else EF)
    for sg in (-1, 1): x = 540+sg*430; s += p(f'M{x-60} 860L{x-60} 1052H{x+60}V860Z', b)+rect(x-74, 1040, 148, 24, c)+rect(x-74, 846, 148, 22, c)+rect(x-9, 640, 18, 210, NO)+el(x, 618, 30, 36, PA if l else EF, NO, 6)
    return s
PAL = palais(0), palais(1)
def grimpe(t):
    """Ses pieds et son échelle : une marche après l'autre."""
    k = min(1, max(0, (t-8.5)/2.55)); n = k*13; f = n-math.floor(n); y = 860+(13-math.floor(n)-f*f*(3-2*f))*MH; return y, mix(.66, .46, k), n*PI
def scene_palais(t, disque=1):
    """disque : 1, ou (x, y, r, couleur) à l'écran quand l'auréole s'en va vers la rue."""
    y, e, ph = grimpe(t); haut = t > 11.05; z = zoom(1, 2.15, douce(10.85, 11.95, t)); q = rampe(8.30, 9.75, t); h = y-300*e
    cy = mix(1700, 640, q); cy = mix(cy, 700, douce(10.85, 11.95, t))
    ty = y-405*e; r = mix(250, 118, douce(10.95, 11.85, t)); yc = mix(h, ty, douce(10.95, 11.85, t)); halo = rampe(11.35, 11.85, t)
    s = PAL[0]+((el(540+(disque[0]-540)/2.15, 700+(disque[1]-640)/2.15, disque[2]/2.15, disque[2]/2.15, disque[3]) if len(disque) > 3 else '') if disque != 1 else clip(rond(540, yc, r), PAL[1]+(rect(-60, -100, 1200, 1700, PA, op=1) if halo >= 1 else rect(-60, -100, 1200, 1700, PA, op=halo) if halo else '')))
    if halo < 1: s += p(f'M540 {yc-4*r*0-900:.0f}L{540-r:.0f} {yc:.0f}A{r:.0f} {r:.0f} 0 0 1 {540+r:.0f} {yc:.0f}Z', RO, op=.16*(1-halo))
    if halo and disque == 1: s += tr(rond(540, yc, r+17), RO, 9*halo*(1-.97*rampe(11.8, 11.99, t)))
    s += p(f'M{540-34*e:.0f} {y:.0f}h{68*e:.0f}l{150*e:.0f} {150*e:.0f}h{-190*e:.0f}Z', NN, op=.6)+mets(540, y+4, e, clamence(None if haut else ph, tete=.5*S(t*1.7), souffle=3*S(t*3)))
    return cam(540, cy, z, s), (540, 640+z*(yc-cy), r*z)


# ------------------------------------------------------------ 7 à 10 : la rue, qui est une scène
RUE = 1010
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
def auto(x, y, k, c=NO, ph=RC):
    """Une berline noire des années cinquante, de face."""
    s = el(0, 4, 190, 16, NO, op=.4)+rect(-138, -46, 44, 48, NN)+rect(94, -46, 44, 48, NN)
    s += p('M-104 -196C-96 -232 -60 -240 0 -240C60 -240 96 -232 104 -196L120 -128H-120Z', c)+p('M-88 -194C-80 -216 -50 -222 -6 -222V-148H-104ZM88 -194C80 -216 50 -222 6 -222V-148H104Z', EC)+p('M-88 -194C-80 -216 -70 -220 -50 -221L-84 -148H-104Z', PA)
    s += p('M-170 -30C-176 -100 -140 -130 -96 -124L-56 -118L-40 -150H40L56 -118L96 -124C140 -130 176 -100 170 -30Z', c)+p('M-44 -140Q0 -160 44 -140L50 -40Q0 -26 -50 -40Z', EF)+''.join(tr(f'M{-36+i*12} -140L{-40+i*13.3:.0f} -40', NO, 4) for i in range(7))+tr('M-46 -138Q0 -160 46 -138L51 -40Q0 -25 -51 -40Z', EC, 6)
    s += ''.join(el(sg*98, -96, 27, 27, EC)+el(sg*98, -96, 20, 20, ph) for sg in (-1, 1))+rect(-160, -34, 320, 14, EC)+rect(-34, -30, 68, 17, PA)
    return mets(x, y, k, s)
def lampadaire(x, y): return rect(x-5, y-420, 10, 420, NO)+rect(x-13, y-60, 26, 60, NO)+p(f'M{x-22} {y-424}L{x-30} {y-486}H{x+30}L{x+22} {y-424}Z', PA)+tr(f'M{x-22} {y-424}L{x-30} {y-486}H{x+30}L{x+22} {y-424}Z', NO, 6)+p(f'M{x-38} {y-484}L{x} {y-516}L{x+38} {y-484}Z', NO)
FACADES = immeuble(-60, 250, 560, '#b7b1ae', EC, EF, 1)+immeuble(190, 220, 470, '#a59f9c', EC, '#7a6b65', 2)+immeuble(410, 300, 610, EC, PA, EF, 3)+immeuble(710, 200, 500, '#aca6a3', EC, '#7a6b65', 4)+immeuble(910, 240, 580, '#b7b1ae', EC, EF, 5)
def rue(t, soleil=(800, 190, 118, RO)):
    s = p('M-40 -40H1120V1400H-40Z', PA)
    for x, y, w, h in ((200, 90, 300, 22), (560, 40, 260, 16), (980, 300, 200, 14)): X = x+8*S(t*.4+x); s += p(f'M{X-w:.0f} {y}C{X-w*.4:.0f} {y-h*2:.0f} {X:.0f} {y-h*.3:.0f} {X+w*.3:.0f} {y-h*1.4:.0f}C{X+w*.6:.0f} {y-h*2:.0f} {X+w*.8:.0f} {y} {X+w:.0f} {y}Z', EC)
    s += (el(*soleil[:3], soleil[2], soleil[3]) if soleil else '')+FACADES
    # rez-de-chaussée : le café et son store
    s += rect(-40, 690, 1160, 126, ED)+rect(-40, 690, 1160, 9, EC)+''.join(rect(20+i*150, 716, 96, 96, NO)+rect(26+i*150, 722, 84, 70, EF)+p(f'M{26+i*150} 792V750L{70+i*150} 722H{96+i*150}L{40+i*150} 792Z', '#7a6b65') for i in range(8))
    b = 3*S(t*1.6); s += p(f'M396 684H724L752 {752+b:.0f}H368Z', RO)+''.join(p(f'M{396+i*41} 684H{416.5+i*41}L{392+i*48} {752+b:.0f}H{368+i*48}Z', PA) for i in range(8))+''.join(p(f'M{368+i*24} {751+b:.0f}h24v10a12 12 0 0 1 -24 0Z', RO if i % 2 else PA) for i in range(16))
    s += rect(-40, 814, 1160, 60, '#a59f9c')+rect(-40, 872, 1160, 12, EC)+rect(-40, 884, 1160, 10, EF)+rect(-40, 892, 1160, 510, ET)
    for i in range(16): s += tr(f'M{-30+i*76} {900+i%3*9}h36', EF, 4)
    return s
def clous():
    s = ''
    for j, y in enumerate((968, 1098)):
        for i in range(-1, 24): s += el(i*50+(12 if j else 0), y, 12+3*j, 6+1.5*j, EF)+el(i*50+(12 if j else 0), y-3, 11+3*j, 5+1.5*j, PA)
    return s
K7 = .46
def marche7(t):
    """x de Clamence, x de l'aveugle : ils traversent ensemble, puis Clamence s'arrête au bord et l'autre continue."""
    a = 190+128*max(0, min(t, 15.35)-12.1); b = 190+182+128*max(0, min(t, 15.35)-12.1)+92*max(0, t-15.35); return a, b
def scene_rue(t, soleil=(800, 190, 118, RO)):
    a, b = marche7(t); s = rue(t, soleil)
    lv = douce(15.75, 16.75, t); s8 = rampe(15.4, 16.9, t)
    if s8 > 0:                                                       # son ombre monte sur les façades, chapeau levé
        k = K7*mix(1.02, 1.24, s8); o = profil(None, '#5b504c', None, False, detail=None, bras=bras8(lv))+chap8(lv, '#5b504c', NO)
        s += clip('M-40 40H1120V884H-40Z', g(f'translate({a-70-130*s8:.1f} {884+60*s8:.1f}) scale({k:.3f})', o))
    s += auto(255, 930, .92, NO)+auto(700, 940, 1.0, '#2b2523')+clous()+lampadaire(1010, 900)
    pas = (a-190)/(472*K7)*2*PI; va = t < 15.35
    s += el(a-10, RUE+34, 74, 13, NO, op=.45)
    if b < 1240: s += el(b-6, RUE+34, 66, 12, NO, op=.45)+mets(b, RUE+34, K7, aveugle((b-370)/(336*K7)*2*PI, canne=70*S(t*5)))
    if va: s += mets(a, RUE+34, K7, profil(pas, bras=((110, -640), (268, -610))))
    else: w = rampe(15.35, 15.75, t); s += mets(a, RUE+34, K7, profil(None, chap=False, bras=bras8(lv, w), pan=5*S(t*2))+chap8(lv, NO, RO, 3*S(t*2.2)*lv))
    if t > 18.4: s += theatre(t)
    z = zoom(1, 1.26, douce(15.2, 16.6, t))*zoom(1, .434, douce(18.75, 20.75, t))*(1+.035*_f(16.4, 18.9, t)-.03*_f(20.4, 21.4, t))*zoom(1, 3.6, douce(21.32, 21.9, t)); q = douce(15.2, 16.6, t); o = douce(18.75, 20.75, t); v = douce(21.32, 21.9, t)
    return cam(mix(mix(mix(540, 575, q), 540, o), 466, v), mix(mix(mix(640, 690, q), 850, o), 640, v), z, s)
def bras8(k, w=1): return (mix(110, mix(120, 190, k), w), mix(-640, mix(-650, -900, k), w)), (mix(268, mix(60, 128, k), w), mix(-610, mix(-470, -1140, k), w))
def chap8(k, c, r, o=0): x, y, a = mix(-6, 96, k), mix(-1000, -1196, k)+o, -20*k; return g(f'translate({x:.0f} {y:.1f}) rotate({a:.1f})', chapeau_profil(c, r))


def rideau(x0, x1, y0, y1, t, n=9, c=RO, c2=RF, c3=RC, ouv=0):
    """Étoffe à gros plis ; les plis respirent."""
    w = (x1-x0)/n; s = rect(x0, y0, x1-x0, y1-y0, c)
    for i in range(n):
        x = x0+i*w; d = w*.10*S(t*1.4+i*1.1); s += p(f'M{x+w*.56:.1f} {y0}C{x+w*.50+d:.1f} {mix(y0, y1, .3):.0f} {x+w*.62-d:.1f} {mix(y0, y1, .7):.0f} {x+w*.54+d:.1f} {y1}H{x+w:.1f}V{y0}Z', c2)+p(f'M{x+w*.16:.1f} {y0}C{x+w*.12+d:.1f} {mix(y0, y1, .3):.0f} {x+w*.22:.1f} {mix(y0, y1, .7):.0f} {x+w*.15+d:.1f} {y1}h{w*.10:.1f}C{x+w*.30:.1f} {mix(y0, y1, .7):.0f} {x+w*.24+d:.1f} {mix(y0, y1, .3):.0f} {x+w*.24:.1f} {y0}Z', c3)
    return s
def tete_public(x, y, k, i, t):
    y += 11*S(t*3.4+i*1.7); x += 7*S(t*2.1+i*2.3); s = p('M-86 190C-88 70 -56 44 -24 36V8H24V36C56 44 88 70 86 190Z', NN)+el(0, -26, 41, 50, NN)
    s += [chapeau(NN, None), p('M-44 -30C-50 -84 -20 -92 0 -90C30 -92 52 -78 44 -30C50 0 40 10 30 8L-34 6C-46 0 -46 -10 -44 -30Z', NN), el(0, -76, 26, 22, NN)+el(0, -40, 45, 42, NN), '', dep(0, -14, p('M-40 -30C-44 -74 44 -74 40 -30L54 -22H-54Z', NN))][i % 5] if i % 5 else dep(0, -44, chapeau(NN, None))
    return mets(x, y, k, s)
def theatre(t):
    """Tout autour de la rue : le cadre de scène, la rampe, la salle."""
    q = _f(21.10, 21.62, t); q = q*q*(3-2*q); X = 1180*q/2
    s = p('M-60 -60H-1200V-1400H2300V3000H-1200V-60H-60V1398H1140V-60Z', '#171312')
    s += rect(-1200, 1398, 3500, 34, RC)+rect(-1200, 1432, 3500, 150, RF)+rect(-1200, 1432, 3500, 12, NO)+''.join(rect(-1190+i*120, 1460, 96, 96, RN) for i in range(30))
    for sg in (-1, 1):                                                 # montants et rideau
        x = 540+sg*690; s += rect(x-64, -400, 128, 1800, ED)+rect(x-64, -400, 16, 1800, EF)+rect(x+40, -400, 10, 1800, NO)+''.join(rect(x-26, -300+i*170, 52, 110, EF) for i in range(10))
    s += rideau(-86, -86+110+X, -330, 1404, t, 5)+rideau(1166-110-X, 1166, -330, 1404, t+1, 5)
    s += rect(-230, -420, 1540, 210, RF)+''.join(p(f'M{-226+i*154} -230H{-72+i*154}C{-80+i*154} -60 {-218+i*154} -60 {-226+i*154} -230Z', RO)+tr(f'M{-222+i*154} -200C{-206+i*154} -76 {-92+i*154} -76 {-76+i*154} -200', RC, 10) for i in range(10))+rect(-250, -470, 1580, 60, EF)
    s += ''.join(p(f'M{-150+i*115} 1404a34 34 0 0 1 68 0Z', NO)+p(f'M{-138+i*115} 1404a22 22 0 0 1 44 0Z', PA) for i in range(13))
    for j, (y, k, n) in enumerate(((1700, 1.35, 13), (1890, 1.65, 11), (2130, 2.1, 9), (2420, 2.6, 8))):
        s += ''.join(tete_public(540+(i-(n-1)/2)*(190+42*j)+40*(j % 2), y, k, i*3+j*2, t) for i in range(n)).replace(NN, ('#2b2220', '#221b19', '#1a1514', '#100d0c')[j])
    return s


# ------------------------------------------------------------ 11, 12 : le salon, puis le miroir (1560, 520)
MX, MY = 1560, 560
def salon(t):
    s = rect(-200, -400, 2600, 1500, EN)+''.join(rect(-200+i*64, -400, 26, 1500, '#3a3330') for i in range(41))+rect(-200, 940, 2600, 24, EF)+rect(-200, 964, 2600, 110, '#3f3733')+rect(-200, 1070, 2600, 12, NN)
    s += rect(-200, 1082, 2600, 700, RN)+''.join(tr(f'M-200 {1082+a}H2400', NN, 4) for a in (40, 92, 160, 250))+''.join(tr(f'M{-200+i*170+(i*53)%80} {(1082, 1122, 1174, 1242)[i%4]}l-20 {(40, 52, 68, 90)[i%4]}', NN, 4) for i in range(16))
    # la fenêtre et la nuit
    s += rect(268, 60, 544, 900, EF)+rect(292, 84, 496, 860, '#26211f')+el(640, 260, 62, 62, EC)+toits(31, 292, 788, 944, NN, (RO, RC), (90, 190), .2)+p('M292 1000V84H-10V1000Z', EN, op=0)
    s += rect(531, 84, 18, 860, EF)+rect(292, 330, 496, 12, EF)+rect(292, 640, 496, 12, EF)+p(f'M330 1090L250 1500H860L760 1090Z', EC, op=.10)
    # un fauteuil vide, une lampe
    s += rect(1010, 440, 9, 610, NO)+p('M946 450L976 330H1054L1084 450Z', RO)+p('M946 450L976 330H1000L978 450Z', RC)+el(1015, 1056, 56, 12, NO)
    s += p('M900 1130V900C896 800 930 760 1000 760H1130C1200 760 1230 800 1226 900V1130Z', NO)+p('M880 1130V960C880 920 936 920 936 960V1040H1190V960C1190 920 1246 920 1246 960V1130Z', '#2b2523')+tr('M936 960V1040H1190V960', EF, 5)+rect(900, 1130, 16, 40, NO)+rect(1210, 1130, 16, 40, NO)
    # la cheminée et le trumeau
    s += rect(1190, 950, 740, 34, EC)+rect(1220, 984, 680, 200, EF)+rect(1330, 1030, 460, 160, NN)+rect(1220, 984, 680, 12, NO)+rect(1190, 950, 740, 8, PA)
    s += rect(1262, 100, 596, 850, RF)+rect(1276, 114, 568, 822, RO)+rect(1300, 138, 520, 774, NO)+p('M1262 100Q1560 -40 1858 100Z', RO)+p('M1330 92Q1560 -6 1790 92Z', RF)+el(1560, 62, 24, 20, RC)
    g_ = rect(1306, 144, 508, 762, '#6f625d')+''.join(rect(1306+i*46, 144, 18, 762, '#7a6c66') for i in range(12))+p('M1306 906V560L1720 144H1814V300L1500 906Z', ET, op=.35)
    sou = 3*S(t*2.4); g_ += dep(0, 0, mets(MX+20, 1190, 1.72, clamence(lum=RC, dx=-6, detail=None, souffle=sou, tete=.4*S(t*1.2), face=True)))
    g_ += sourires(t); return s+clip('M1306 144h508v762h-508Z', g_)
SX, SY = MX+20, 536
def arc(x, y, l, f, e, c):
    """Croissant : l demi-largeur, f flèche (positif = sourire), e épaisseur."""
    return p(f'M{x-l:.1f} {y:.1f}Q{x:.1f} {y+2*f:.1f} {x+l:.1f} {y:.1f}Q{x:.1f} {y+2*f-2*e:.1f} {x-l:.1f} {y:.1f}Z', c)
def sourires(t):
    a = douce(24.75, 25.5, t); b = douce(25.95, 26.55, t); s = ''
    if b > 0: s += arc(SX, SY+21*b, 30, 11, 7, RO)
    return s+arc(SX, SY, mix(18, 32, a), mix(1.5, 13, a), mix(2, 7, a), PA)
def ouverture(t): return douce(22.25, 23.5, t)
def scene_salon(t):
    o = ouverture(t); s = salon(t); l = mix(330, 128, o)
    s += tr('M190 34H890', NO, 16)+el(186, 34, 17, 17, RO)+el(894, 34, 17, 17, RO)
    s += rideau(210, 210+l, 44, 1066, t*1.3, 5, )+rideau(870-l, 870, 44, 1066, t*1.3+2, 5)
    # la plume du pont est entrée par la fenêtre
    f = _f(22.6, 25.4, t); 
    if f > 0: x = mix(560, 1250, f**1.1)+46*S(t*2.6); y = mix(330, 930, f**.9)-60*S(PI*min(1, f*1.2)); s += mets(x, y, .52, plume(1), 24*S(t*2.6+1.2)*(1-_f(24.9, 25.4, t))-8)
    q = douce(23.35, 24.55, t); z = zoom(4.2, .92, sort(21.85, 23.1, t))*zoom(1, 1.42, q)*zoom(1, 1.05, _f(24.5, 26.5, t))
    v = _f(26.5, 27.15, t); v = v*v*(3-2*v); z *= zoom(1, 10.9, v)
    s += mets(1250, 1700, 2.35, clamence(lum=RO, dx=6, souffle=3*S(t*2.4), tete=.4*S(t*1.2)))
    return cam(mix(mix(540, 1500, q), SX, v), mix(mix(600, 590, q), SY+9, v), z, s)
