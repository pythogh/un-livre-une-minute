"""Plans 1 à 6. 1 on marche avec Étienne ; 2 la caméra recule : sous ses pieds, toute la plaine est pleine d'hommes ; 3 leur lumière s'éteint, ils ne sont plus qu'une masse noire, et quatorze d'entre eux deviennent quatorze pioches avec leur lanterne ;
   4 il continue seul, au-dessus ; 5 cette masse noire, c'est le charbon : une quinzième lumière s'y allume, on s'en approche ; 6 c'était la lampe d'une galerie, et Catherine.
   python3 livres/12-zola-germinal/affiche/foule3000.py out/germinal-3000 [début fin]"""
import voyage as VO
from voyage import *
from anim6 import _g6
from voyage import _t
XE, V = 430, 1.7*W_.PAS*H0/138
_r = np.array([1-doux3(2.7, 4.5, x) for x in _t]); _c2 = np.concatenate([[0], np.cumsum(V*_r[:-1]*np.diff(_t))])
def cam(t): return float(np.interp(t, _t, _c2))
VO.cam = cam
GG = 860                                                                       # la galerie : sous la crête, dans le noir
def vue_(t):
    """(z, y de la crête) puis l'approche vers la quinzième lumière. Une seule fois en arrière, une seule fois en avant, sans à-coup."""
    a = pose(.35, 4.55, t)*.9+.1*doux3(0, 5.6, t); z = math.exp(mix(math.log(1.5), math.log(.60), a)); y = mix(1130, 440, a); b = pose(5.35, 9.45, t); m = MG*math.exp(b*math.log(1/MG))
    if b <= 0: return z, 540, y, m
    z2 = z*m/MG; yG = mix(y+GG*z, LY, b); return z2, 540, yG-GG*z2, m
MG = .125
# ------------------------------------------------------------ la plaine
@functools.lru_cache(None)
def _b2(): r = random.Random(6); return [(r.uniform(-900, 2100), r.random()**1.1, r.uniform(24, 130), r.uniform(1.4, 4.6), r.randrange(3)) for _ in range(2600)]
def plaine(t):
    d = cam(t); X = list(range(-460, 1560, 16)); C = [(x, crete_(x+d)) for x in X]; fo = poly(C+[(1560, 2600), (-460, 2600)]); s = p(fo, '#4a3810')
    for k, c in ((1.5, '#6d5314'), (1.0, '#a87f1c'), (.58, '#e3b32b'), (.26, '#f8e08a')): s += p(poly([(LX-190*k, 870), (LX+190*k, 870), (LX+380*k, 1300), (LX-380*k, 1300)]), c)
    L = []
    for X0, u, l, e, j in _b2():
        x = (X0-d*(1+.5*u)+460) % 2020-460; q = abs(x-LX)/(190+u*190); T = ('#fbeec2', '#e3b32b', '#c4951f') if q < .5 else ('#e3b32b', '#8a6817', '#a87f1c') if q < 1 else ('#8a6817', '#5e4712', '#35280d') if q < 1.6 else ('#5e4712', '#35280d', '#2a1f0b'); L.append((x, crete_(x+d)*(1-u)+905*u+5+u*330, l*(.5+u), e*(.6+u), .05, T[j]))
    return clip(fo, s+MT.coups(L))+tr('M'+'L'.join(f'{x} {y:.1f}' for x, y in C), '#f8e08a', 3)
# ------------------------------------------------------------ trois mille hommes
QUI = ['casquette', 'fichu', 'cuir', 'casquette', 'nu', 'long', 'casquette', 'cuir']
QUAT = [(-190, 420), (1240, 400), (120, 470), (900, 450), (-60, 640), (1080, 660), (260, 700), (820, 730), (-230, 880), (1300, 900), (170, 960), (935, 1000), (20, 1180), (1130, 1200)]
@functools.lru_cache(None)
def _masse():
    r = random.Random(31); o = []; g_ = 365; n = 0
    while g_ < 1900:
        h = 205+(g_-365)*.105; x = -480+r.uniform(0, 60)
        while x < 1560: o.append((x+r.uniform(-8, 8), g_+r.uniform(-9, 9), h*r.uniform(.93, 1.07), r.randrange(8), r.random())); x += h*r.uniform(.30, .40)
        g_ += h*.235
    for x, y in QUAT:                                                          # quatorze d'entre eux
        i = min(range(len(o)), key=lambda i: abs(o[i][0]-x)+2*abs(o[i][1]-y)); o[i] = (*o[i][:5], n); n += 1
    return sorted(o, key=lambda q: q[1])
@functools.lru_cache(None)
def _sym(i, ph):
    f = lambda c: W_.figure(ph/16, habit(QUI[i], c), c); return f'<g id="h{i}_{ph}"><g transform="translate(1.7 -2.2)">'+re.sub(r'#0d0a06', 'currentColor', f(NO))+f'</g>{f(NO)}</g>'
@functools.lru_cache(None)
def _ordre(): L = list(range(14)); random.Random(8).shuffle(L); return {i: 3.45+.115*n for n, i in enumerate(L)}
def eteint(t, y): return pose(3.15+(1500-y)*.00035, 4.55+(1500-y)*.00025, t)    # la lumière s'en va, des derniers rangs vers la crête
@functools.lru_cache(None)
def _terreau():
    r = random.Random(2); return p(poly(lissage([(x, 1292+r.uniform(-20, 16)) for x in range(-480, 1600, 34)], 4)[:-4]+[(1580, 2700), (-480, 2700)]), NO)
def masse3(t, z, y0):
    D_, s, P3 = {}, '', []; d = cam(t); bas = (1400-y0)/z
    s += _terreau()
    for q in _masse():
        x, y, h, i, a = q[:5]
        if y-h > bas+20: continue
        n = q[5] if len(q) > 5 else None; Y = 905+y; e = h/138; ph = int((d/P2(h)+a)*16) % 16; k = eteint(t, y); lum_ = max(0, 1-abs(x-540)/1150)*max(.35, 1-(y-365)/2600); c = teinte(teinte('#6d5314', '#fbe08a', lum_), NO, k)
        w = 1
        if n is not None: tm = _ordre()[n]; w = 1-pose(tm-.12, tm+.22, t); c = teinte(c, '#fbeec2', pose(tm-.55, tm-.12, t))      # il s'éclaire, une dernière fois
        if w > 0: D_[(i, ph)] = 1; s += f'<use href="#h{i}_{ph}" color="{c}" transform="translate({x:.1f} {Y+(1-w)*h*.9:.1f}) scale({e:.4f} {e*(.25+.75*w):.4f})"/>'
        if n is not None and t > tm: P3.append(pioche3(n, x, Y-h*.12, h, t, tm))
    return '<defs>'+''.join(_sym(*k) for k in D_)+'</defs>'+s+''.join(P3)
@functools.lru_cache(None)
def _pi3(i): r = random.Random(60+i); pioche(r); a = r.uniform(-9, 9); return [rotate(q, a, origin=(0, 0)) for q in pioche.formes]
def pioche3(i, x, y, h, t, tm):
    v = pose(tm, tm+.55, t); l = pose(tm+.35, tm+.8, t); e = 2.15*h/250; M_, F = (translate(scale(q, e, e, origin=(0, 0)), x, y+150*e*(1-v)) for q in _pi3(i)); sg = 1 if i % 2 else -1; k = 1.55*h/250; lx, ly = x+sg*27*e, y-72*k
    s = (lueur_(x, y-60*e, 135*e, '#a87f1c', .34*l) if l > .02 else '')+clip(f'M{x-300:.0f} {y-600:.0f}H{x+300:.0f}V{y+4:.0f}H{x-300:.0f}Z', G_(M_, '#94701a')+G_(F, '#2a1f0b')+lisere(F, .4, -5.5, '#fbeec2')+lisere(M_, sg*2.6, 0, '#f8e08a'))
    if l > .02: s += lueur_(lx, ly+34*k, 112*k*l*(1+.08*gres(t, i)), '#f2c933', .75)+g(f'translate({lx:.1f} {ly+70*k:.1f}) scale({l:.3f})', chaud(lanterne(0, -70*k, k, t, i*1.7)))
    return s
# ------------------------------------------------------------ 6 : Catherine, derrière son chariot
def cahot(t):
    """Les joints des rails : un petit choc, qui s'amortit. (hauteur, bascule)"""
    y = a = 0
    for n in range(int(t/.46)+1):
        u = t-n*.46
        if 0 <= u < .9: y += -8.5*math.exp(-u*8)*math.sin(u*24); a += (1 if n % 2 else -1)*.75*math.exp(-u*7)*math.sin(u*19)
    return y, a
@functools.lru_cache(None)
def _caisse():
    """Le chariot de face : une caisse de planches, ferrée, posée sur ses roues ; on voit le jour dessous. (caisse, roues)"""
    r = random.Random(4); s = p(poly([(330, 652), (750, 652), (712, 852), (368, 852)]), NO)
    for i in range(4): a = 664+i*46; k = 4+i*8.6; s += p(poly([(340+k, a), (740-k, a), (733-k, a+40), (347+k, a+40)]), '#1e170a')+trait([(344+k, a+2), (736-k, a+2)], 2.4, 2.4, '#5e4712')+''.join(trait(courbe([(x := r.uniform(360+k, 660-k), y := a+r.uniform(10, 34)), (x+24, y+r.uniform(-3, 3)), (x+r.uniform(44, 80), y)], 3), 2.6, 1, '#35280d') for _ in range(5))
    for a, b in ((352, 386), (728, 694), (540, 540)): s += trait([(a, 650), (b, 852)], 22, 19, NO)+trait([(a+(7 if a < 541 else -7), 656), (b+(6 if a < 541 else -6), 848)], 3.6, 3, '#8a6817')+''.join(el(round(a+(b-a)*v), round(652+200*v), 4.4, 4.4, '#cb9a20') for v in (.12, .38, .64, .9))
    s += trait([(314, 650), (766, 650)], 24, 24, NO)+trait([(320, 640), (760, 640)], 5, 5, '#fbeec2')+trait([(356, 852), (724, 852)], 16, 16, NO)
    w = trait([(392, 884), (688, 884)], 13, 13, NO)+trait([(400, 879), (680, 879)], 2.6, 2.6, '#8a6817')
    for sg in (-1, 1): x = 540+sg*128; w += p(f'M{x-15} 846q15 -9 30 0v76q-15 9 -30 0Z', NO)+p(f'M{x+sg*15} 852q{sg*7} 32 0 66Z', '#5e4712')+trait([(x-sg*10, 854), (x-sg*10, 914)], 4, 4, '#e3b32b')
    return s, w
@functools.lru_cache(None)
def _charbon():
    r = random.Random(6); s = ''
    for i in range(30): u = r.random(); X = 348+u*384; Y = 650-math.sin(math.pi*u)*r.uniform(0, 22); a = r.uniform(15, 30); q = galet(X, Y, a, a*.78, r, .2, 7); s += p(poly(lissage([(*z, 1) if r.random() < .5 else z for z in q], 4)), NO if i % 3 else '#17110a')+trait(courbe([q[4], q[5], q[6]], 4), 4, 1.4, '#cb9a20' if abs(X-540) < 120 else '#8a6817')
    return s
def catherine_(t):
    """Elle, debout derrière la caisse, penchée en avant ; ses deux mains tiennent le bord. Elle pousse à chaque pas, une épaule puis l'autre."""
    c = 1.9*math.pi*t; bal = math.sin(c); X = 540+5*bal; Y = 3.5*math.cos(2*c); V_, S_, O_ = '#6d5314', '#17110a', '#fbeec2'; e1, e2 = 6*bal, -6*bal
    T = forme([(X-20, 508+Y), (X-46, 524+Y+e1*.5), (X-57, 550+Y+e1*.5), (X-52, 610+Y), (X-52, 690), (X+52, 690), (X+52, 610+Y), (X+57, 550+Y+e2*.5), (X+46, 524+Y+e2*.5), (X+20, 508+Y)])
    B = [membre([(X+sg*49, 546+Y+(e1 if sg < 0 else e2)*.5, 15), (540+sg*104+3*bal, 590+(e1 if sg < 0 else e2)*.6, 12), (540+sg*118, 634, 9.5)]) for sg in (-1, 1)]
    s = G_(T, V_)+lisere(T, 0, -4.5, O_)+trait([(X, 524+Y), (X, 690)], 3.4, 3.4, '#35280d')+''.join(el(round(X+7, 1), round(544+Y+i*24, 1), 3.4, 3.4, '#e3b32b') for i in range(5))
    for b in B: s += G_(b, '#5e4712')+lisere(b, 0, -4, '#f2c933')
    s += trait([(X, 520+Y), (X, 490+Y)], 24, 22, S_)+S([(X-25, 470+Y), (X-23, 490+Y), (X-11, 506+Y), (X, 510+Y), (X+11, 506+Y), (X+23, 490+Y), (X+25, 470+Y), (X, 446+Y)], S_)
    s += S([(X-32, 480+Y), (X-34, 456+Y), (X-20, 432+Y), (X, 426+Y), (X+20, 432+Y), (X+34, 456+Y), (X+32, 480+Y), (X+24, 484+Y, 1), (X+18, 466+Y), (X, 460+Y), (X-18, 466+Y), (X-24, 484+Y, 1)], '#e3b32b')+trait(courbe([(X-25, 440+Y), (X-14, 430+Y), (X, 427+Y), (X+14, 430+Y), (X+25, 440+Y)], 6), 3, 3, '#fffaf0')
    s += ''.join(trait(courbe([(X+a*4, 430+Y), (X+a*5.2, 444+Y), (X+a*5, 460+Y)], 4), 3, 1.6, '#a87f1c') for a in (-4, 0, 4))+S([(X-18, 506+Y), (X-26, 520+Y), (X-3, 528+Y, 1), (X, 518+Y), (X+3, 528+Y, 1), (X+26, 520+Y), (X+18, 506+Y), (X, 514+Y)], '#c4951f', n=4)
    return s, ''.join(S([(540+sg*118-15, 634), (540+sg*118-11, 626), (540+sg*118+11, 626), (540+sg*118+15, 634), (540+sg*118+12, 650), (540+sg*118-12, 650)], '#6d5314', n=4)+trait([(540+sg*118-11, 627), (540+sg*118+11, 627)], 3, 3, O_) for sg in (-1, 1))
def dist_(t): return 1.66-.265*max(0, t-8.3)                                    # il roule vers nous à vitesse égale
def equipage(t):
    y, a = cahot(t); (cs, w), (c, m) = _caisse(), catherine_(t); k = 1/dist_(t)
    om = p(poly([(372, 926), (708, 926), (900, 1500), (180, 1500)]), NO, op=.42)
    return g(f'translate({FX*(1-k):.2f} {FY*(1-k):.2f}) scale({k:.4f})', om+c+g(f'translate(0 {y*.35:.2f})', w)+g(f'translate(0 {y:.2f}) rotate({a:.3f} 540 884)', _charbon()+cs+m)), k
@functools.lru_cache(None)
def _g7():
    L = list(_g6()); L[0] = L[0][:L[0].rindex('<g transform=""')]; L[2] = re.sub(r'<!--ombre6-->.*?<!--/ombre6-->', '', L[2], flags=re.S); return L
def galerie7(t):
    a0, a1, b0, w, c0, c1 = _g7(); r = 1+.006*math.sin(t*1.7)
    lum = ''.join(el(FX, FY+20, round(q*r, 1), round(q*1.05*r, 1), c, op=o) for q, c, o in ((262, '#f2c933', .22), (202, '#f2c933', .42)))+el(FX, FY+20, 118, 124, BLANC)+el(FX, FY+20, 118, 124, 'none', '#f8e08a', 10, .6)
    W, k = equipage(t); L0 = lampe_(552, 176, 1.35, t, 2.3, 58); L1 = lampe_(FX+6, round(FY-.92*430), 1.2, t, .4, FY-.92*500)
    return fond(NO)+g(f'translate(0 {DY})', a0+a1+lum+L1+b0+c0+L0+W+c1)
def ouate(o): return f'<radialGradient id="oua" gradientUnits="userSpaceOnUse" cx="540" cy="{LY}" r="760" gradientTransform="translate(540 0) scale(.80 1) translate(-540 0)"><stop offset=".30" stop-color="{NO}" stop-opacity="0"/><stop offset=".86" stop-color="{NO}" stop-opacity="1"/></radialGradient><rect x="-20" y="-20" width="1120" height="1430" fill="url(#oua)" opacity="{o:.3f}"/>' if o > .005 else ''
# ------------------------------------------------------------ l'ensemble
def dessin(t):
    jaune(); z, x0, y0, m = vue_(t)
    if t >= 9.45: q = 1+.010*(t-9.45); return g(f'translate(540 {LY}) scale({q:.4f}) translate(-540 {-LY})', galerie7(t))+bords()
    s = fond('#120e07'); mo = ''
    if y0 > -900: mo += _ciel_v(t)+VO.loin_(t)
    mo += plaine(t) if y0 > -400*z else ''
    xe = XE+V*t-cam(t); ye = crete_(xe+cam(t))+4; cy = V*t/P2(H0)
    if y0 > -60: mo += VO.ombre_homme(xe, ye, H0, cy, 'casquette', 1.0)+marcheur(xe, ye, H0, cy, 'casquette', NO, CR)
    mo += masse3(t, z, y0); s += g(f'translate({x0} {y0:.2f}) scale({z:.5f}) translate(-540 -905)', mo)+(g('', neige_(t), 1) if t < 7.6 else '')*(y0 > -300)
    al = pose(5.0, 5.9, t)
    if al > 0: xg, yg = 540, y0+GG*z; mm = m*al; s += f'<radialGradient id="trou" gradientUnits="userSpaceOnUse" cx="540" cy="{yg:.1f}" r="{1350*mm:.1f}"><stop offset=".66" stop-color="{NO}" stop-opacity="1"/><stop offset="1" stop-color="{NO}" stop-opacity="0"/></radialGradient><circle cx="540" cy="{yg:.1f}" r="{1350*mm:.1f}" fill="url(#trou)"/>'+g(f'translate(540 {yg:.2f}) scale({mm:.5f}) translate(-540 {-LY})', clip('M-10 -10H1090V1400H-10Z', galerie7(t)+ouate(1-pose(8.5, 9.45, t))))+(lueur_(540, yg, 330*mm+60*(1-pose(5.6, 7.6, t)), '#cb9a20', .45*(1-pose(6.4, 8.2, t))) if t < 8.2 else '')
    return s+bords()
def _ciel_v(t): return ciel_(t)
if __name__ == '__main__':
    a = sys.argv[1:]
    if a[1:2] == ['vues']: rendre(dessin, a[0], 0, 12, instants=[float(x) for x in a[2:]])
    else: rendre(dessin, a[0], *(map(float, a[1:3]) if len(a) > 2 else (0, 11.6)))
