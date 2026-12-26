"""Plans 1 à 6, avec ses choix : soleil S2, pioche P3, lanterne ronde L2, Catherine C1.
   1 on marche avec Étienne ; 2 la caméra recule, la plaine est pleine d'hommes ; 3 leur lumière s'éteint, ils rentrent dans la terre ; derrière Étienne, à mesure qu'il avance, quatorze pioches se dressent ;
   4 il continue seul ; 5 dans la terre noire, une petite lumière ; on s'en approche ; 6 la galerie, Catherine pousse.
   python3 livres/12-zola-germinal/affiche/ouverture6.py out/germinal-ouverture [début fin]"""
import inspect
import catherine3 as C3_
from catherine3 import *
from foule3000 import _caisse, _sym
from voyage import _t
XE, VM = 420, 1.72*W_.PAS*H0/138
_q = np.array([1-doux3(.9, 3.0, x) for x in _t]); _k = np.concatenate([[0], np.cumsum(VM*_q[:-1]*np.diff(_t))])
def cam(t): return float(np.interp(t, _t, _k))
VO.cam = F3.cam = cam
def lui_x(t): return XE+VM*t-cam(t)
GG, MG = 850, .15
def vue(t):
    a = .9*pose(.35, 4.6, t)+.1*doux3(0, 5.6, t); z = math.exp(mix(math.log(1.42), math.log(.60), a)); y = mix(1150, 440, a); b = pose(5.55, 9.35, t); m = MG*math.exp(b*math.log(1/MG))
    return (z, y, m) if b <= 0 else (z*m/MG, mix(y+GG*z, LY, b)-GG*z*m/MG, m)
# ------------------------------------------------------------ le ciel, la terre
R_S, Y_S = SR_['moyen']
@functools.lru_cache(None)
def _fc(): return fond('#120e07')+''.join(re.findall(r'<ellipse[^>]*/>', ciel_r(R_S, Y_S)))
def ciel6(t): return _fc()+''.join(M.nuage(a+v*t, b, l, e, c) for a, b, l, e, c, v in ((-60, 150, 420, 26, '#1e170a', 9), (700, 236, 460, 30, '#2b200b', -7), (-90, 400, 330, 20, '#4b380f', 6), (800, 470, 330, 18, '#4b380f', -10)))
exec(inspect.getsource(F3.plaine).replace('def plaine(t)', 'def plaine6(t, PL=142.)').replace('190*k', 'PL*k').replace('380*k', '2*PL*k').replace('190+u*190', 'PL+u*PL'), globals()); from foule3000 import _b2
@functools.lru_cache(None)
def _noir():
    """La terre noire : du charbon ; quelques facettes y accrochent la lumière."""
    r = random.Random(2); s = p(poly(lissage([(x, 1292+r.uniform(-20, 16)) for x in range(-480, 1600, 34)], 4)[:-4]+[(1580, 2900), (-480, 2900)]), NO)
    for _ in range(420):
        x, y = r.uniform(-420, 1500), 1330+r.random()**1.2*900; d = math.hypot(x-540, y-905-GG)
        if d < 95: continue
        a = r.uniform(7, 24); q = [(x+a*math.cos(k/5*math.tau+.4)*r.uniform(.7, 1.2), y+a*.6*math.sin(k/5*math.tau+.4)*r.uniform(.7, 1.2)) for k in range(5)]; s += p(poly(q), r.choice(('#15100a', '#1a1409', '#120d07')))+tr('M%.1f %.1fL%.1f %.1f' % (*q[3], *q[4]), r.choice(('#5e4712', '#3a2b0e', '#8a6817')), r.uniform(1.2, 2.4))
    return s
# ------------------------------------------------------------ la foule
@functools.lru_cache(None)
def _gens3():
    r = random.Random(31); o = []; y = 365
    while y < 1900:
        h = 205+(y-365)*.105; x = -960+r.uniform(0, 60)
        while x < 1520: o.append((x+r.uniform(-8, 8), y+r.uniform(-9, 9), h*r.uniform(.93, 1.07), r.randrange(8), r.random(), r.random())); x += h*r.uniform(.30, .40)
        y += h*.235
    return sorted(o, key=lambda q: q[1])
def foule6(t, z, y0):
    D_, s = {}, _noir(); bas = (1400-y0)/z; av = VM*min(t, 4.4)-cam(min(t, 4.4))
    if t > 5.6: return s
    for x, y, h, i, a, b in _gens3():
        if y-h > bas+20: continue
        X = x+av
        if not -470 < X < 1560: continue
        w = 1-pose(3.75+.9*b, 4.55+.9*b, t)                                    # il rentre dans la terre
        if w <= 0: continue
        k = pose(3.1+(1500-y)*.00030, 4.2+(1500-y)*.00022, t); l = max(0, 1-abs(X-540)/1150)*max(.35, 1-(y-365)/2600); c = teinte(teinte('#6d5314', '#fbe08a', l), NO, k); e = h/138; ph = int((VM*min(t, 4.4)/P2(h)+a)*16) % 16
        D_[(i, ph)] = 1; s += f'<use href="#h{i}_{ph}" color="{c}" transform="translate({X:.1f} {905+y+(1-w)*h*1.05:.1f}) scale({e:.4f})"/>'
    return '<defs>'+''.join(_sym(*q) for q in D_)+'</defs>'+s
# ------------------------------------------------------------ les quatorze pioches, derrière lui
@functools.lru_cache(None)
def _quatorze():
    r = random.Random(12); L = [(-262+i*166+r.uniform(-14, 14), 0) for i in range(7)]+[(-182+i*160+r.uniform(-14, 14), 1) for i in range(7)]
    return sorted([(x, av, (1.62 if av else 1.24)*r.uniform(.95, 1.08), r.uniform(-9, 9), r.choice((1, -1))) for x, av in L])
def pioches6(t):
    A_, B_ = '', ''
    for n, (x, av, e, a, sg) in enumerate(_quatorze()):
        tm = 3.42+.122*n; v = pose(tm, tm+.62, t)
        if v <= 0: continue
        y = crete_(x+cam(12))+(104 if av else 6); M_, F = (translate(rotate(scale(q, e*sg, e, origin=(0, 0)), a, origin=(0, 0)), x, y) for q in pio3()); T = unary_union([M_, F]); dy = 146*e*(1-v)
        O = G_(translate(affine_transform(translate(T, -x, -y), [1, -(x-LX)/150*.6*v, 0, -.95*max(.02, v), 0, 0]), x, y), '#1a1408')
        s = O+clip(f'M{x-260:.0f} {y-420:.0f}H{x+260:.0f}V{y+3:.0f}H{x-260:.0f}Z', g(f'translate(0 {dy:.1f})', pic(2, x, y, e, a, CRE, NO if av else '#1c150a', 0, sg)))+S([(x-22*v, y+8, 1), (x-8*v, y-7*v), (x+7*v, y-6*v), (x+24*v, y+8, 1), (x, y+12)], '#8a6817', n=4)
        if av: B_ += s
        else: A_ += s
    return A_, B_
# ------------------------------------------------------------ la galerie
exec(inspect.getsource(lampe2).replace('def lampe2()', 'def lampe_v(t, a)').replace("flamme_(-23, 24, 5.2, (JA_, '#ffe9a0', '#fffaf0'))", "vive_(t, a)"), globals())
def vive_(t, a): v = gres(t, a); return g(f'translate(0 -23) skewX({9*math.sin(t*4.1+a)+4*math.sin(t*9.7+a*2):.2f}) scale({1-.10*v:.3f} {1+.24*v:.3f}) translate(0 23)', flamme_(-23, 24, 5.2, (JA_, '#ffe9a0', '#fffaf0')))
def pendue(x, y0, e, h_, t, a):
    c = y0-37*e; v = gres(t, a); return ''.join(el(x, c, round(r*e*(1+k*v), 1), round(r*e*(1+k*v), 1), q, op=o) for r, q, o, k in ((112, OR, .15, .03), (76, JA_, .18, .05), (46, CRE, .26, .09)))+tr(f'M{x} {h_}V{y0-96*e}', NO, 3.6)+g(f'translate({x} {y0}) scale({e})', lampe_v(t, a))
@functools.lru_cache(None)
def _elle(): s, b = c1(), bord(464, 624); assert s.endswith(b); return s[:-len(b)], b
@functools.lru_cache(None)
def _ch(): return charbon_ar()
def equipage6(t):
    """Le chariot roule sur ses roues et cahote aux joints ; elle pousse, une épaule après l'autre, les mains sur le bord arrière."""
    y, a = cahot(t); cs, w = _caisse(); k = 1/dist_(t); c = 1.75*math.pi*t; b, r_ = _elle(); pas_ = math.sin(c)
    om = p(poly([(372, 926), (708, 926), (900, 1500), (180, 1500)]), NO, op=.42)
    corps = g(f'translate({3.4*pas_:.2f} {2.6*math.cos(2*c):.2f}) rotate({1.5*pas_:.3f} 544 640)', b)
    return g(f'translate({FX*(1-k):.2f} {FY*(1-k):.2f}) scale({k:.4f})', om+corps+g(f'translate(0 {y*.35:.2f})', w)+g(f'translate(0 {y:.2f}) rotate({a:.3f} 540 884)', r_+_ch()+cs))
def galerie6(t):
    a0, a1, b0, w, c0, c1_ = F3._g7(); R = 94*(1+.006*math.sin(t*1.7))
    lum = ''.join(el(FX, FY+20, q, round(q*1.05), c, op=o) for q, c, o in ((240, JA_, .20), (170, JA_, .36)))+el(FX, FY+20, round(R, 1), round(R*1.05, 1), BLANC)+el(FX, FY+20, round(R, 1), round(R*1.05, 1), 'none', '#f8e08a', 9, .6)
    return fond(NO)+g(f'translate(0 {DY})', a0+a1+lum+pendue(FX+6, round(FY-.92*500+142), 1.15, FY-.92*500, t, .4)+b0+c0+pendue(548, 268, 1.75, 58, t, 2.3)+equipage6(t)+c1_)
# ------------------------------------------------------------ l'ensemble
def dessin(t):
    jaune()
    if t >= 9.35: q = 1+.010*(t-9.35); return g(f'translate(540 {LY}) scale({q:.4f}) translate(-540 {-LY})', galerie6(t))+bords()
    z, y0, m = vue(t); mo = ''
    if y0 > -900: mo += ciel6(t)+VO.loin_(t)
    if y0 > -420*z: mo += plaine6(t)
    if y0 > -420*z:
        x = lui_x(t); y = crete_(x+cam(t))+4; c = VM*t/P2(H0); a, b = pioches6(t); mo += a+VO.ombre_homme(x, y, H0, c, 'casquette', 1.0)+marcheur(x, y, H0, c, 'casquette', NO, CR)+b
    s = fond(NO if y0 < -300 else '#120e07')+g(f'translate(540 {y0:.2f}) scale({z:.5f}) translate(-540 -905)', mo+foule6(t, z, y0)); o = 1-pose(6.3, 7.5, t)
    if o > 0: s += g('', neige_(t), round(o, 3))
    al = pose(5.15, 6.05, t)
    if al > 0:
        yg = y0+GG*z; mm = m*al; s += f'<radialGradient id="trou" gradientUnits="userSpaceOnUse" cx="540" cy="{yg:.1f}" r="{1350*mm:.1f}"><stop offset=".66" stop-color="{NO}" stop-opacity="1"/><stop offset="1" stop-color="{NO}" stop-opacity="0"/></radialGradient><circle cx="540" cy="{yg:.1f}" r="{1350*mm:.1f}" fill="url(#trou)"/>'
        s += g(f'translate(540 {yg:.2f}) scale({mm:.5f}) translate(-540 {-LY})', clip('M-10 -10H1090V1400H-10Z', galerie6(t)+ouate(1-pose(8.4, 9.35, t))))+(lueur_(540, yg, 330*mm+110*al*(1-pose(6.0, 7.8, t)), OR, .42*al*(1-pose(6.6, 8.2, t))) if t < 8.2 else '')
    return s+bords()
if __name__ == '__main__':
    a = sys.argv[1:]
    if a[1:2] == ['vues']: rendre(dessin, a[0], 0, 12, instants=[float(x) for x in a[2:]])
    else: rendre(dessin, a[0], *(map(float, a[1:3]) if len(a) > 2 else (0, 11.6)))
