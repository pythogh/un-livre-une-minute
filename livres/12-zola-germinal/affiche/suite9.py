"""Plans 7 à 10, animés, à la suite de ouverture6.py. Une même lumière : la lanterne de la galerie (6, 7) reste en place, on passe au-dessus d'elle (8), son reflet au fond d'un bol vide est la lampe de la Compagnie (9), la dernière pièce devient le soleil (10).
   python3 livres/12-zola-germinal/affiche/suite9.py out/germinal-suite [début fin]          (10,87 à 19,98 s ; avant 10,85 s, c'est ouverture6)"""
import inspect
import ouverture6 as O6, recul as RC, debut as DE, jaune as JA
from ouverture6 import *
from ouverture6 import _elle, _ch, _caisse
from suite7 import _etienne7, _catherine7
del vue                                                                        # le nom est réservé à outils/ruptures.py
JA.nuit = DE.nuit = lambda *a, **k: ''
CX, CY = 540, 610                                                              # la lumière, du 7 au 8 : elle ne bouge plus
def trap(a, b, t, r=.25):
    """Vitesse égale, départ et arrivée doux."""
    u = max(0., min(1., (t-a)/(b-a))); v = 1/(1-r); return v*u*u/(2*r) if u < r else 1-v*(1-u)**2/(2*r) if u > 1-r else v*(u-r/2)
def au(x, y, k, X=None, Y=None, ky=None): return f'translate({x if X is None else X:.2f} {y if Y is None else Y:.2f}) scale({k:.5f} {k if ky is None else ky:.5f}) translate({-x:.2f} {-y:.2f})'
# ============================================================ 6 → 7 : on avance vers la lanterne ; le chariot passe sous nous
LG = (237.6+.56*548, 206.8+.56*(268-37*1.75)+DY); EG = .56*1.75; EL = 3.0
def approche(t):
    """(agrandissement, où est la lanterne) ; avant 10,85 s, exactement la caméra de ouverture6."""
    q = 1+.010*(t-9.35); Z1 = EL/EG; u = trap(10.85, 12.85, t); Z = math.exp(mix(math.log(q), math.log(Z1), u)); a = (Z-q)/(Z1-q)
    return Z, mix(540+q*(LG[0]-540), CX, a), mix(LY+q*(LG[1]-LY), CY, a), u
def galerie(t, th):
    a0, a1, b0, w, c0, c1_ = F3._g7(); Z, lx, ly, u = approche(t); Zb = Z*(1+.022*max(0, t-12.6)); c, s_ = math.cos(th), math.sin(th); T = f'translate({lx:.2f} {ly-1000*s_:.2f}) scale({Zb:.5f} {Zb*c:.5f}) translate({-LG[0]:.2f} {-LG[1]:.2f}) translate(0 {DY})'
    R = 94*(1+.006*math.sin(t*1.7)); lum = ''.join(el(FX, FY+20, q, round(q*1.05), k, op=o) for q, k, o in ((240, JA_, .20), (170, JA_, .36)))+el(FX, FY+20, round(R, 1), round(R*1.05, 1), BLANC)+el(FX, FY+20, round(R, 1), round(R*1.05, 1), 'none', '#f8e08a', 9, .6)
    haut = pendue(FX+6, round(FY-.92*500+142), 1.15, FY-.92*500, t, .4); v = trap(10.95, 12.7, t, .4)
    if u > 0: haut = g(f'translate(0 {-190*u:.1f})', haut)                      # la première lanterne, plus près de nous, sort par le haut
    s = fond(NO)+g(T, a0+a1+lum+(haut if u < .995 else ''))
    ch = '' if v >= .995 else g(f'translate(0 {560*v:.1f}) {au(540, 560, math.exp(.62*v))}', equipage6(t))
    fil_ = tr(f'M{lx:.1f} {ly+(DY+206.8+.56*58-LG[1])*Zb*c-1000*s_:.1f}V{ly-59*EG*Z:.1f}', NO, 3.6*.56*Z) if th == 0 else ''
    return s+fil_+(halo_l(lx, ly, EG*Z, t)+lant3(lx, ly, EG*Z, t, 0) if th == 0 else '')+g(T, b0+c0+ch+c1_)
def halo_l(x, y, e, t): v = gres(t, 2.3); return ''.join(el(round(x, 1), round(y, 1), round(r*e*(1+k*v), 1), round(r*e*(1+k*v), 1), q, op=o) for r, q, o, k in ((112, OR, .15, .03), (76, JA_, .18, .05), (46, CRE, .26, .09)))
# ------------------------------------------------------------ la lanterne ronde, qu'on peut voir de face (0) jusqu'au-dessus (90°)
def lant3(x, y, e, t, th):
    if th == 0: return g(f'translate({x:.2f} {y+37*e:.2f}) scale({e:.4f})', lampe_v(t, 2.3))
    c, s_ = math.cos(th), math.sin(th); Y = lambda h: -(h-37)*c
    def dq(r, h): return Polygon([(r*math.cos(k*math.tau/40), Y(h)+r*s_*math.sin(k*math.tau/40)) for k in range(40)]) if s_ > .01 else Polygon([(-r, Y(h)-.01), (r, Y(h)-.01), (r, Y(h)+.01), (-r, Y(h)+.01)])
    def pile(*L): return unary_union([unary_union([dq(*a), dq(*b)]).convex_hull for a, b in zip(L, L[1:])])
    ov = lambda r, h, k, q: el(0, round(-(h)*c, 2), r, round(math.hypot(k*c, r*s_), 2), q)
    q = G_(pile((19, 0), (17, 13), (9, 18)), NO)+ov(19, 0, 21, OR)+ov(16, 0, 18, JA_)+ov(11, -1, 13, CRE)+g(f'translate(0 {(37-23)*c:.2f}) scale(1 {max(.12, c):.3f}) translate(0 23)', vive_(t, 2.3))
    fil3 = lambda P, w: tr('M'+'L'.join(f'{a:.2f} {Y(-b):.2f}' for a, b in P), NO, w)
    for sg in (-1, 1): q += fil3(regulier(bez(f'M{15*sg} -8C{29*sg} -22 {29*sg} -54 {13*sg} -64'), 14), 4)
    q += quad(OR, *[(a, Y(-b)) for a, b in ((-16, -5), (6, -5), (6, -7.4), (-15.4, -7.4))])+G_(pile((14, 56), (17, 62), (10, 68), (7, 77)), NO)
    if s_ > .3: k = min(1, (s_-.3)/.5); q += ''.join(el(0, round(Y(h), 2), round(r, 1), round(r*s_, 2), 'none', OR, round(w*k, 2)) for r, h, w in ((15.6, 62, 1.0), (7, 77, .9)))
    q += fil3(np.r_[regulier(bez('M-21 -52C-24 -84 -12 -97 0 -97'), 14), regulier(bez('M0 -97C12 -97 24 -84 21 -52'), 14)], 2.6)
    return g(f'translate({x:.2f} {y:.2f}) scale({e:.4f})', q)
# ============================================================ 7 : lui, elle, la tartine rompue
CUT = [(6, 0), (-3, -17), (7, -34), (-6, -52), (5, -68), (-2, -84)]
def demie(sg):
    """Une moitié de la tranche ; les deux cassures s'emboîtent."""
    ext = [(44*sg, -92), (84*sg, -84), (97*sg, -58), (87*sg, -38), (90*sg, 0, 1)]; C = [(a, b, 1) for a, b in CUT]+ext; I = [(a-1.2*sg, b+(-6 if i == 0 else 7 if i == 5 else 0), 1) for i, (a, b) in enumerate(CUT)]+[(44*sg, -83), (77*sg, -76), (87*sg, -57), (78*sg, -37), (80*sg, -7, 1)]
    return S(C, '#8a6716')+S(I, BLANC)+''.join(el(sg*u, v, a, a*.7, '#e3b32b') for u, v, a in ((26, -54, 4), (46, -30, 5), (60, -60, 4), (32, -18, 3), (68, -22, 3.4)))
@functools.lru_cache(None)
def _bustes():
    mv = lambda P, dx, dy, k, ox=540: translate(scale(P, k, k, origin=(ox, 1360)), dx, dy); E = mv(_etienne7(), -316, 60, .88); T, B, Ch, K_ = _catherine7(); K_, B, Ch = (mv(P, 284, 92, .90) for P in (K_, B, Ch))
    a = fondu(unary_union([E, box_(60, 1330, 405, 1700)]), 1); b = fondu(unary_union([K_, box_(695, 1330, 1090, 1700)]), 1)
    e = G_(translate(a, 6, -5), CRE)+G_(a, NO)+trait([(x-274, y+82) for x, y in courbe([(470, 742), (540, 830), (600, 990), (612, 1200), (606, 1400)], 8)], 3, 5, '#35280d')
    k = G_(translate(unary_union([b, Ch]), -6, -5), CRE)+G_(Ch, NO)+G_(b, NO)+G_(B, '#5e4712')+lisere(B, -2, -5, CRE)+meche([(912, 742), (926, 796), (914, 836)], 5, 1)+meche([(930, 728), (950, 776), (942, 814)], 4, 1)
    return e, k
def box_(a, b, c, d): return Polygon([(a, b), (c, b), (c, d), (a, d)])
XP, YP = 548, 1096                                                            # la tartine, devant la lumière du fond
def duo(t):
    """Ils se penchent dans la lumière, chacun de son côté ; ils tiennent la même tartine, elle se rompt."""
    e, k = _bustes(); ia, ib = 1-pose(11.5, 12.75, t), 1-pose(11.8, 12.95, t); o = pose(12.98, 13.6, t); rec = 190*(1-pose(12.3, 13.0, t)); s = ''; resp = 1.3*math.sin(t*2.1)
    dxa, dxb = -500*ia, 520*ib; ec = 46*o
    leve = pose(12.4, 13.0, t); ma, mb = (mix(330, XP-70-ec, leve)+dxa*1.02, mix(1290, YP-8, leve)), (XP+70+ec+dxb*1.3+rec, YP-8+rec*.25)
    def bras(ep, m, L, c): P = [ep, ((ep[0]+m[0])/2+L[0], (ep[1]+m[1])/2+L[1]), m]; b = membre([(*P[0], 74), (*P[1], 56), (*P[2], 25)]); return G_(translate(b, c, -6), CRE)+G_(b, NO)
    A_ = g(f'translate({dxa:.1f} {30*ia:.1f}) rotate({-11*ia+.12*resp-.8*o:.3f} 200 1500)', e)+bras((230+dxa*1.3, 1330), ma, (-10, 40), 4); B_ = g(f'translate({dxb:.1f} {30*ib:.1f}) rotate({11*ib-.12*resp+.8*o:.3f} 900 1500)', k)+bras((858+dxb*1.3, 1330), mb, (10, 40), -4)
    dxp = dxb*1.3+rec; yp = YP+36+rec*.25; p0 = g(f'translate({XP-ec+dxp:.1f} {yp:.1f}) rotate({-7*o:.2f} -60 0) scale(1.12)', demie(-1)); p1 = g(f'translate({XP+ec+dxp:.1f} {yp:.1f}) rotate({7*o:.2f} 60 0) scale(1.12)', demie(1))
    for x, y0, t0, r_, v in ((3, -30, 13.14, 4.4, -14), (-4, -52, 13.18, 3.4, 10), (5, -12, 13.21, 5, 18), (-2, -20, 13.26, 3.6, -22), (1, -64, 13.16, 3, 4)):      # les miettes tombent
        u = t-t0
        if u > 0: s += el(round(XP+x+v*u*2, 1), round(YP+36+y0+1500*u*u, 1), r_, r_*.8, '#f8e08a')
    pouce = lambda x, y, a: g(f'translate({x:.1f} {y:.1f}) rotate({a})', p('M-34 10C-20 -14 4 -20 16 -12C24 -6 20 6 8 9C-6 12 -20 22 -30 30Z', NO))
    return s+A_+B_+p0+p1+(pouce(XP-94-ec+dxa*1.02+(mix(330, XP-70-ec, leve)-(XP-70-ec)), YP+22+mix(1290, YP-8, leve)-(YP-8), 0))+g(f'translate({2*(XP+94+ec+dxp):.1f} 0) scale(-1 1)', pouce(XP+94+ec+dxp, YP+22+rec*.25, 0))
# ============================================================ 8 : la table, vue du plafond, en couches
_src = inspect.getsource(JA.p8b); _i = _src.index("    s += el(BX, BY+3, 31, 30"); _src = _src[:_i]+"    return s[:W0]+meubles(r), s[W0:]\n"
exec(_src.replace('def p8b(', 'def p8c(').replace("    # le banc et les tabourets\n", "    s += '<!--§-->'\n").replace("    # la famille\n", "    s += '<!--§-->'\n").replace("+G_(translate(T_, -ux*6", "+'<!--t-->'+G_(translate(T_, -ux*6"), JA.__dict__)
Z8 = .64; loc = lambda x, y: (540*(1-Z8)+x*Z8, 610*(1-Z8)+20+y*Z8)
GENS = [(332, 446), (532, 432), (728, 448), (196, 604), (884, 622), (312, 806), (462, 808), (606, 808), (766, 802)]
@functools.lru_cache(None)
def _table():
    jaune(); a, b = JA.p8c(); sol, tab, fam = b.split('<!--§-->'); om = re.search(r'<!--ombres8-->(.*?)<!--/ombres8-->', sol, re.S); z = lambda q: g(f'translate({540*(1-Z8):.1f} {610*(1-Z8)+20:.1f}) scale({Z8})', chaud(q))
    F = [m.split('<!--t-->') for m in re.findall(r'<!--f\d-->(.*?)<!--/f\d-->', fam, re.S)]; return chaud(a), z(sol[:om.start()]), z(om[1]), z(sol[om.end():]), z(tab), [(z(c), z(c[:c.index('/>')+2]), z(h)) for c, h in F]
K0 = 1.5; BOL = loc(462, 704); RB = 23.6*Z8; TD, TF = 14.45, 17.35; W8 = math.log(880/(RB*K0)); S0 = .046
def plongee(t): w = trap(TD, TF, t, .3); return w, K0*math.exp(W8*w), math.exp(math.log(S0)*(1-w))
def cam8(t, th):
    w, k, s9 = plongee(t); bx, by = CX+K0*(BOL[0]-540), CY+K0*(BOL[1]-630); f = pose(0, 1, min(1, w*1.6)); return k, mix(bx, 540, f), mix(by, 640, f)
D8 = 1130
def monde8(t, th):
    c, s_ = math.cos(th), math.sin(th); k, X, Y = cam8(t, th); a, sol, om, obj, tab, F = _table(); w, _, s9 = plongee(t)
    P = lambda h: (X-k*BOL[0], Y-(CY+K0*(BOL[1]-630))+CY+(D8-h)*c+ (k*(630-BOL[1])*s_+K0*(BOL[1]-630)))      # le plan à la hauteur h
    def M8(h, q): x, y = P(h); return f'<g transform="matrix({k:.5f} 0 0 {k*s_:.5f} {x:.2f} {y-630*k*s_:.2f})">{q}</g>'
    fl = 1+.010*math.sin(t*8.5)+.007*math.sin(t*21); s = M8(0, clip('M-60 -12H1140V1420H-60Z', a)+clip('M24 34H1052V1330H24Z', sol+g(au(540, 630, fl), om)+obj)); ht = 128
    if c > .0008: (x0, y0), (x1, y1) = loc(256, 500), loc(828, 737); px, py = P(ht); s += p(f'M{px+k*x0+14:.1f} {py+(y0-630)*k*s_:.1f}H{px+k*x1-14:.1f}V{py+(y1-630)*k*s_+110*c:.1f}H{px+k*x0+14:.1f}Z', NO)
    # le bol vide : son fond est noir ; le reflet de la lanterne, tout au fond, c'est la lampe du plan suivant
    bx, by = BOL; L9 = (LAMPE[0], LAMPE[1]); q = (1-s9)/(1-S0); lx, ly = L9[0]+(X-L9[0])*q, L9[1]+(Y-L9[1])*q; o = 1-pose(.62, .97, w)
    m9 = g(f'translate({bx+(lx-X)/k:.3f} {by+(ly-Y)/k:.3f}) scale({s9/k:.6f}) translate({-L9[0]} {-L9[1]})', monde9(t)+(cotes9(t) if w > .5 else '')+ombre9(1-pose(.88, 1, w))) if w < 1 else ''
    bol = el(round(bx, 2), round(by, 2), RB*1.06, RB*1.06, '#35280d')+clip(rond_(bx, by, RB), p(rond_(bx, by, RB*1.1), NO)+m9+(f'<radialGradient id="bo" gradientUnits="userSpaceOnUse" cx="{bx:.2f}" cy="{by:.2f}" r="{RB:.2f}"><stop offset=".45" stop-color="{NO}" stop-opacity="0"/><stop offset=".95" stop-color="{NO}" stop-opacity="1"/></radialGradient>'+g('', p(rond_(bx, by, RB*1.1), 'url(#bo)'), round(o, 3)) if o > 0 else ''))
    s += M8(ht, tab+bol)
    for i, (co, plat, te) in enumerate(F):
        hx, hy = loc(*GENS[i]); dx, dy = .9*math.sin(t*1.7+i*2.1), 1.1*math.cos(t*1.4+i*1.3)
        if c > .0008: s += ''.join(M8(h, plat) for h in (10, 40, 70, 100))
        s += M8(130, g(f'translate({dx*.5:.2f} {dy*.5:.2f})', co)); x, y = P(178); ky = max(s_, .86); s += f'<g transform="matrix({k:.5f} 0 0 {k*ky:.5f} {x+k*dx:.2f} {y+k*s_*(hy-630)+k*dy*s_-k*ky*hy:.2f})">{te}</g>'
    if w < .75:                                                                # la lanterne, au-dessus de la table : plus près de nous, elle sort la première
        r = (k/K0)**1.25; lx, ly = X+(CX-(CX+K0*(BOL[0]-540)))*r, Y+(CY-(CY+K0*(BOL[1]-630)))*r; hl = 1-pose(.22, .6, w); s += g('', halo_l(lx, ly, EL*r, t), round(hl, 3)) if hl > 0 else ''
        if c > .004: s += tr(f'M{lx:.1f} {ly-60*EL*c:.1f}V{ly-60*EL*c-c*(70+1000*s_*(1+.8*s_)):.1f}', NO, 5)
        s += lant3(lx, ly, EL*r, t, th)
    return s
def ombre9(o): return '' if o <= 0 else f'<radialGradient id="o9" gradientUnits="userSpaceOnUse" cx="540" cy="720" r="740" gradientTransform="translate(540 0) scale(.86 1) translate(-540 0)"><stop offset=".60" stop-color="{NO}" stop-opacity="0"/><stop offset=".97" stop-color="{NO}" stop-opacity="1"/></radialGradient>'+g('', p('M-400 -400H1500V1900H-400Z', 'url(#o9)'), round(o, 3))
def rond_(x, y, r): return f'M{x-r:.3f} {y:.3f}a{r:.3f} {r:.3f} 0 1 0 {2*r:.3f} 0a{r:.3f} {r:.3f} 0 1 0 {-2*r:.3f} 0Z'
# ============================================================ 9 : la paie
LAMPE = (214, 722)
_s9 = inspect.getsource(DE.p9).replace('def p9(', 'def p9c(').replace('bx, by = 214, 560', 'bx, by = 214, 700').replace("    # de l'autre côté du comptoir", "    s += '<!--§-->'\n    # de l'autre côté").replace("    # le comptoir\n", "    s += '<!--§-->'\n")
_s9 = re.sub(r"    s \+= el\(bx, 846, 90, 16.*\n", "    s += '<!--@lampe-->'\n", _s9); exec(_s9, DE.__dict__)
N0, N1, PX = (15, 14, 13, 12, 11), (15, 10, 6, 3, 1), ((392, 962), (530, 974), (664, 966), (794, 976), (914, 968))
@functools.lru_cache(None)
def _paie():
    jaune(); C = {}; DE.poussiere = lambda *a, **k: ''
    def pr(m): C[m[1]] = chaud(m[2]); return f'<!--@{m[1]}-->'
    return [re.sub(r'<!--([a-z0-9_]+)-->(.*?)<!--/\1-->', pr, q, flags=re.S) for q in chaud(DE.p9c(N0)).split('<!--§-->')], C
T0P = 18.02                                                                    # la dernière pièce part
def lampe9(t, o=1.): e = 3.35; x, y = LAMPE; return lueur_(x, y, 330, CRE, .40)+el(x, 850, 84, 13, '#5e4712', op=.8)+(g('', halo_l(x, y, e, t), round(o, 3)) if o > 0 else '')+lant3(x, y, e, t, 0)
def couches9(t):
    (mur, mine_, dev), C = _paie(); C = dict(C); C['lampe'] = lampe9(t, 1-pose(18.1, 18.6, t))
    for j in range(5):
        n = N0[j]; reste = float(n); x, y = PX[j]
        for i in range(N1[j], n):
            u = t-(16.92+.08*j+(n-1-i)*.086)                                      # la plus haute part la première, glisse vers nous, tombe dans les sacs de la Compagnie
            if u > 0: b = y-i*17; gl = min(u/.16, 1); dy = 30*gl*gl+max(0, u-.10)**2*3300; sg = 1 if i % 2 else -1; reste -= pose(0, .2, u); C[f'c{j}_{i}'] = '' if b+dy > 1330 else g(f'translate({x+sg*46*min(1, u/.45):.1f} {b+dy:.1f}) rotate({sg*220*max(0, u-.10):.1f}) translate({-x} {-b})', C[f'c{j}_{i}'])
        if j == 4: reste -= pose(T0P, T0P+.2, t)
        h = reste*17; w = 47*min(1, reste); C[f'cs{j}'] = p(poly([(x-w*.6, y+10), (x+w*.9, y-8), (x+w+h*.95+30*min(1, reste), y-14+h*.05), (x+w+h*.95+16*min(1, reste), y+24+h*.05)]), chaud(J[8]), op=.72) if reste > .02 else ''
    if t >= T0P: C['c4_0'] = ''
    ms = lambda s: re.sub(r'<!--@([a-z0-9_]+)-->', lambda m: C.get(m[1], ''), s); pa = C.pop('patron'); C['patron'] = ''
    return ms(mur), g(au(690, 1000, mix(1, 1.10, trap(16.2, 18.4, t))), pa), ms(mine_), ms(dev)
def cotes9(t):
    """Un peu de comptoir et de mur de chaque côté du cadre, pour l'arrivée au fond du bol."""
    q = monde9(16.9); return p('M-300 1380H1400V1800H-300Z', NO)+g('translate(-16 0) scale(-1 1)', clip('M0 -10H128V1395H0Z', q))+g('translate(2184 0) scale(-1 1)', clip('M880 -10H1090V1395H880Z', q))
def monde9(t): return ''.join(couches9(t))
# ============================================================ 9 → 10 : la dernière pièce, lancée en l'air, devient le soleil ; on passe au-dessus du comptoir ; dehors, la mine
SX_, SY_, RS = 540, 602, 212
def soleil(t):
    """La pièce : elle monte en tournant sur elle-même, se présente de face et reste là."""
    u = max(0., min(1., (t-T0P)/.68)); v = 1-(1-u)**2.2; x, y = mix(PX[4][0], SX_, v), mix(PX[4][1]-10, SY_, v)-120*math.sin(math.pi*v)*(1-v*.3); R = math.exp(mix(math.log(47), math.log(RS), pose(0, 1, u)*.6+u*.4)); a = math.acos(11/47)*(1-u)+3*math.pi*(1-(1-(1-u))**1.0)*0; an = mix(-math.acos(.24), 3*math.pi, 1-(1-u)**1.7); f = max(.10, abs(math.cos(an))); return x, y, R, f, u
def ciel10(t, x, y, R, k):
    L = re.findall(r'<ellipse cx="([\d.-]+)" cy="([\d.-]+)" rx="([\d.]+)" ry="[\d.]+" fill="(#\w+)"', ciel_r(RS, SY_)); s = ''
    for i, (_, cy, r, c) in enumerate(L[:7]): q = R/RS; r1 = float(r)*q; kk = pose(0, 1, max(0, min(1, k*1.25-.04*i))); s += el(round(x, 1), round(y+(float(cy)-SY_)*q*kk, 1), round(mix(R*.98, r1, kk), 1), round(mix(R*.98, r1, kk), 1), teinte('#dcaa25', c, pose(.15, 1, kk))) if kk > 0 else ''
    return s
@functools.lru_cache(None)
def _fosse():
    """La mine du plan 10 : les fenêtres sont éteintes, plus de fumée ; les rayons de la roue sont à part."""
    dy = 150; f_, fu = FO.FEN, FO.fumee_; FO.FEN = []; FO.fumee_ = lambda *a, **k: ''; m = FO.mine(2, 0); FO.FEN = f_; FO.fumee_ = fu; r = rayons_(.16+2*.62); assert r in m; a, b = m.split(r); m = lambda q: chaud(q); return m(a), m(b+FO.fen(f_, '#1a1f20')), dy
def rayons_(w): X, Y = M.SX, M.SY; return ''.join(tr(f'M{X+12*math.cos(q):.1f} {Y+12*math.sin(q):.1f}L{X+86*math.cos(q):.1f} {Y+86*math.sin(q):.1f}', FO.A1, 5) for q in [i*math.tau/10+w for i in range(10)])
def tour(t): a, b = 17.8, 19.72; u = min(max(t-a, 0), b-a); return 1.9*(u-u*u/(2*(b-a)))      # la roue ralentit et s'arrête sur « grève »
@functools.lru_cache(None)
def _greve():
    r = random.Random(4); L = []; z = 7.6
    while z > 1.25:
        X = -.62*z-.3+r.uniform(0, .2)
        while X < .62*z+.4: L.append((z+r.uniform(-.1, .1), X, r.randrange(14), r.uniform(.94, 1.06), r.random())); X += r.uniform(.40, .50)
        z -= .62
    return [(chaud(q).replace(ocre(J[3].lower()), JA_), z_) for z_, X, i, k, a in sorted(L, key=lambda q: -q[0]) if (q := RC.quelquun(z_, X, i, k, a, 0.))]
@functools.lru_cache(None)
def _sol10(): return plaine6(0, 170.)
def monde10(t, k):
    """k : l'avancée, de 0 (tout est encore caché derrière le comptoir) à 1."""
    b = 916; a_, b_, dy = _fosse(); e = math.exp(mix(math.log(.17), 0, k)); z = mix(.90, 1, k)
    s = g(f'translate(0 {(SY_+(b-SY_)*z)-b:.2f}) {au(540, b, e)}', terrils(b)+g(f'translate(0 {dy})', a_+chaud(rayons_(1.4+tour(t)-tour(30)))+b_))
    ge = ''.join(g(f'translate({(1.5+3/z_)*math.sin(t*1.3+i*2.4):.2f} {(.7+1.4/z_)*math.sin(t*2.2+i*1.7):.2f})', q) for i, (q, z_) in enumerate(_greve()))
    return s+g(au(SX_, SY_, z), p('M-200 1000H1300V1900H-200Z', NO)+g(f'translate(0 {b-905+14})', _sol10())+g(f'translate(0 {dy-10})', ge))
def flocons_(t, k, n=120):
    r = random.Random(3); s = ''
    for i in range(n): x, y, q, o, v = r.uniform(0, 1080), r.uniform(0, 1400), r.choice((2.2, 3, 4, 5.4, 7)), r.choice((.55, .8, .95)), r.uniform(70, 130); kk = pose(0, 1, max(0, min(1, k*2-1-.0*i))); Y = (y+v*(t-17)) % 1420-20; s += el(round(x+12*math.sin(t*1.1+i), 1), round(Y, 1), round(q*kk, 2), round(q*kk, 2), BLANC, op=o) if kk > 0 else ''
    return s
def sortie(t):
    """Du comptoir à la grève."""
    push = 1+.014*max(0, t-TF)-.0*t; P_ = au(540, 602, push)
    if t < T0P: return g(P_, monde9(t))
    x, y, R, f, u = soleil(t); k = trap(18.12, 19.36, t, .4); kc = trap(18.05, 19.15, t, .45); col = teinte(JA_, BLANC, pose(.45, 1, u)); s = ''
    if kc < 1:
        mur, pat, mi, dev = couches9(t); s += g(au(540, 602, math.exp(.25*kc)), mur)
    s += ciel10(t, x, y, R, (t-18.66)/.80) if t > 18.66 else ''
    if k > .3: q = 1-pose(.3, 1, k); s += ''.join(g(f'translate({sg*760*q:.1f} 0)', M.nuage(a+4*(t-19)*-sg, b, l, e, c)) for a, b, l, e, c, sg in ((-60, 150, 420, 26, '#1e170a', -1), (700, 236, 460, 30, '#2b200b', 1), (-90, 400, 330, 20, '#4b380f', -1), (800, 470, 330, 18, '#4b380f', 1)))
    if kc < 1: s += g(f'translate(0 {1150*pose(18.05, 18.95, t):.1f})', pat)                 # la lumière monte : l'ombre du patron descend et sort
    piece = el(round(x, 1), round(y+R*.09*(1-u), 1), round(R, 1), round(R*f, 1), '#6d5314')*(u < 1)+el(round(x, 1), round(y, 1), round(R, 1), round(R*f, 1), col)
    if u < 1: o = (1-pose(.35, .95, u)); piece += g('', el(round(x, 1), round(y, 1), round(R*.76, 1), round(R*.76*f, 1), 'none', '#8a6817', round(R*.055, 1))+el(round(x, 1), round(y, 1), round(R*.40, 1), round(R*.40*f, 1), 'none', '#8a6817', round(R*.04, 1)), round(o, 3))
    s = s if u < .55 else s+piece                                                # tant qu'elle est en l'air, elle passe devant tout ; ensuite, elle est au fond du ciel
    if k > 0: s += monde10(t, k)
    if kc < 1: s += g(f'translate(0 {900*kc:.1f}) {au(540, 602, math.exp(.85*kc))}', mi+dev)
    if u < .55: s += piece
    return g(P_, s)+flocons_(t, k)
# ============================================================ l'ensemble
TA, TB = 13.58, 14.98
def angle(t): return math.pi/2*trap(TA, TB, t, .35)
def dessin(t):
    jaune()
    if t < 10.85: return O6.dessin(t)
    th = angle(t)
    if t < TB:
        s = galerie(t, th)
        if th > 0: s += monde8(t, th)
        if t > 11.35 and th < 1.2: c, s_ = math.cos(th), math.sin(th); s += g(f'translate(0 {CY+1500*s_:.1f}) scale({1+.02*max(0, t-12.6):.4f} {c:.4f}) translate(0 {-CY})', duo(t))
        return s+bords()
    if t < TF: return monde8(t, math.pi/2)+bords()
    return sortie(t)+bords()
if __name__ == '__main__':
    a = sys.argv[1:]
    if a[1:2] == ['vues']: rendre(dessin, a[0], 0, 20, instants=[float(x) for x in a[2:]])
    else: rendre(dessin, a[0], *(map(float, a[1:3]) if len(a) > 2 else (10.86, 20)))
