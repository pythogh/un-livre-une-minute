"""Germinal animé : dessin(t), t en secondes de la voix. Pour l'instant, plans 1 à 5 (0 à 9,26 s).
Rien ne se coupe : 1 → 2, la foule sort des sillons ; 2 → 3, elle s'y enfonce et les pioches restent ; 3 → 4, le tas de charbon monte devant la mine, le soleil ne bouge pas ; 4 → 5, le soleil descend dans la bouche de la mine.

    python3 livres/12-zola-germinal/affiche/anim.py out/germinal-anim [début fin]"""
import functools, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from debut import *
import marche as W_
from affiche import rendre
from shapely.affinity import affine_transform

FIN = 9.26                                                                    # fin du dernier plan animé
T2, T3, T4, T5 = 1.95, 3.39, 5.34, 6.94                                        # les coupes
def r_(t, a, b):
    """De 0 à 1 entre a et b, sans à-coup au départ ni à l'arrivée."""
    u = max(0., min(1., (t-a)/(b-a))); return u*u*(3-2*u)
def lin(t, a, b): return max(0., min(1., (t-a)/(b-a)))
def dep(dx, dy, s, op=1): return g(f'translate({dx:.2f} {dy:.2f})', s, op) if s else ''
def jaune(): M.ton('jaune')


# ------------------------------------------------------------ le ciel et la mine, vivants
@functools.lru_cache(None)
def _ciel():
    jaune(); s = M.ciel(r=0, nuages=False); R_ = random.Random(3); o = ''
    for _ in range(30): a, b, l = R_.uniform(-60, 1000), R_.uniform(30, HZ-70), R_.uniform(50, 170); o += '' if math.hypot(a+l/2-M.SX, b-M.SY) < M.SR*1.66 else tr(f'M{a:.0f} {b:.0f}h{l:.0f}', M.T['n3'], 3, .8)
    return s, o
def nuages(t):
    jaune(); return ''.join(M.nuage(a+v*t, b, l, e, M.T[c]) for a, b, l, e, c, v in ((130, 96, 260, 24, 'n2', 5), (900, 236, 300, 26, 'n2', -6), (120, 372, 230, 20, 'n3', 7), (985, 420, 200, 16, 'n3', -5)))
@functools.lru_cache(None)
def _pays(b, graine, vide=(0, 0)): jaune(); return pays2(b, graine, vide)
@functools.lru_cache(None)
def _mine():
    """La mine sans ses rayons ni sa fumée : ils tournent et montent à part."""
    jaune(); s = M.mine(fumee=False); n = M.T['mine']
    for i in range(10): q = i*math.tau/10+.16; a = tr(f'M{M.SX+12*math.cos(q):.1f} {M.SY+12*math.sin(q):.1f}L{M.SX+86*math.cos(q):.1f} {M.SY+86*math.sin(q):.1f}', n, 5); assert a in s; s = s.replace(a, '')
    return s
def mine_(t):
    jaune(); n = M.T['mine']; w = .16+t*.62
    ro = ''.join(tr(f'M{M.SX+12*math.cos(q):.1f} {M.SY+12*math.sin(q):.1f}L{M.SX+86*math.cos(q):.1f} {M.SY+86*math.sin(q):.1f}', n, 5) for q in [i*math.tau/10+w for i in range(10)])
    f = lambda x, y, k: (x, y+k*9*math.sin(x/64-t*2.1))
    H_ = [(722, 412, 1), f(742, 372, .15), f(800, 344, .5), f(880, 338, .8), f(960, 310, 1), (*f(1100, 300, 1.2), 1)]; B_ = [(*f(1100, 352, 1.4), 1), f(985, 360, 1.1), f(890, 386, .8), f(800, 388, .4), (752, 412, 1)]
    return p(poly(lissage(H_+B_, 8)), M.T['n1'])+_mine()+ro
@functools.lru_cache(None)
def _champ(): jaune(); return champ()
@functools.lru_cache(None)
def _nuit(): return nuit(540, 600)
def corbeaux(t): return oiseaux(t, ((860, 330, .7), (930, 290, .55), (820, 270, .5)), vitesse=36, col=NUIT)


# ------------------------------------------------------------ Étienne marche
def buste_(bal=0., ep=0.):
    """Étienne de dos, sans les jambes : un seul contour, le même que la planche. Unité : 100 = debout. bal : le balancier des bras."""
    B = [forme([(-5, -84), (-12, -81), (-14.6, -72), (-12, -58), (-12.6, -39, 1), (12.6, -39, 1), (12, -58), (14.6, -72), (12, -81), (5, -84)]), membre([(0, -82, 3.6), (0, -90, 3.6)]), translate(scale(tete_('casquette'), .60, .60, origin=(0, 0)), 0, -92.6)]
    for sg in (-1, 1):
        z = sg*bal; ex, ey = sg*11.8, -77; cx, cy = ex+sg*(5.6-.4*z), ey+16.4-.8*max(0, z); hx, hy = cx-sg*(.2+1.6*max(0, z)), cy+16.4-4.2*max(0, z); B.append(membre([(ex, ey, 4.3), (cx, cy, 3.3), (hx, hy, 2.7)])); B.append(Point(hx, hy+1.6).buffer(3.1))
    return fondu(unary_union(B), .35)
def de_dos_marche(x, y, t_, cycle, m, bord=J[3], pivot=None, buste=None):
    """La marche validée de la série, de dos, avec le buste d'Étienne. t_ : sa taille en pixels."""
    e = t_/104; k = e*100/138; jb, (dx, dy, bas, ep, bal) = W_.de_dos(cycle, m, NUIT, pivot=pivot, ecart=5.4, largeur=.92); P_ = buste if buste is not None else buste_(bal*m); P_ = rotate(P_, ep*.5, origin=(0, -46)); P_ = translate(scale(P_, e, e, origin=(0, 0)), x+dx*k, y+dy*k)
    return g(f'translate({x:.2f} {y:.2f}) scale({k:.4f})', jb)+G_(P_, NUIT)+lisere(P_, 0, -3*e, bord)
@functools.lru_cache(None)
def _ombre(): return translate(scale(orateur((14, 6), (-14, -6)), 1.25, -1.35, origin=(0, 0)), 0, -2)
def ou_lui(t):
    """Il s'éloigne vers la mine d'un pas égal : la taille et la hauteur suivent la perspective, le pied posé ne glisse pas. Il ralentit quand le tas arrive sous lui."""
    d = W_.distance(t+2, 0, TC+2, (TC+2-.6)*1., .01, .8); z = 8.5+(d-1.99)*W_.CADENCE*W_.PAS/W_.HAUT; h = 1003/z*.94; return F0+h/.592, h, .29+(d-1.99)*W_.CADENCE/2
def lui(t):
    y, h, cyc = ou_lui(t); e = h/104; m = 1-r_(t, TC-.45, TC-.05); return G_(translate(scale(_ombre(), e, e, origin=(0, 0)), 540+.6*m*math.sin(cyc*math.tau), y), NUIT, .60)+de_dos_marche(540, y, h, cyc, m)
TC = 5.70                                                                     # le tas passe sous ses pieds ; valeur recalculée plus bas


# ------------------------------------------------------------ 2, 3 · la foule sort des sillons, puis s'y enfonce ; quatorze pioches restent
@functools.lru_cache(None)
def _foule():
    """Tout le monde, du fond vers nous : contours, pieds, tons. Le même dessin que le plan 2."""
    r = random.Random(37); y = 812; k = .30; o = []
    while y < 1500:
        pas = 58*k; L = []; v = 34+(y-F0)*.27+26*k
        for sg in (-1, 1):
            x = v+r.uniform(0, .3)*pas
            while x < 600: L.append(540+sg*x); x += pas*r.uniform(.85, 1.15)
        for X in L:
            e = k*r.uniform(.92, 1.06); yy = y-164*e+r.uniform(-6, 6)*k; T_, C_ = ouvrier(r.choice(GENRES[:10]), r); r.random(); C_, T_ = place(C_, X, yy, e), place(T_, X, yy, e); dx = max(-2.6, min(2.6, (540-X)/90))*(.5+k*.6); dy = -2.8*(.5+k*.6); t = 1.8+abs(X-540)/330; pied = yy+165*e
            if min(C_.bounds[0], T_.bounds[0]) > 1085 or max(C_.bounds[2], T_.bounds[2]) < -5: continue
            S_ = (G_(C_, NUIT if k > .5 else J[10])+lisere(C_, dx, dy, lum(t+.5))+G_(T_, J[9])+lisere(T_, dx, dy, lum(t))); O_ = G_(translate(scale(C_, 1, -.55, origin=(X, y)), 0, 0), NUIT) if y < 1130 else ''
            o.append(dict(x=X, y=pied, e=e, svg=S_, ombre=O_, h=190*e, a=r.random(), b=r.random(), rang=(y-812)/690))
        y += 120*k*.72; k *= 1.20
    return o
@functools.lru_cache(None)
def _pioches():
    r = random.Random(9); o = []
    for i, (u, z) in enumerate([(u, z) for z, us in ((92, (-3.15, -1.45, 1.45, 3.15)), (176, (-1.62, -.60, .60, 1.62)), (292, (-1.42, -.70, .70, 1.42)), (452, (-.68, .68))) for u in us]):
        y = HZ+z; x = M.u_(u, y); t = .47*(z+34); e = t/138; a = r.uniform(-7, 7); m = r.uniform(-2, 2)
        F = unary_union([Polygon([(-3.8, 4), (3.8, 4), (3+m, -60), (3.6, -134), (-3.6, -134), (-3+m, -60)]), forme([(-50, -100, 1), (-26, -119), (-7, -126), (-6.4, -137), (6.4, -137), (7, -126), (27, -119), (47, -103, 1), (24, -111), (0, -115), (-24, -111)])]); F = rotate(F, a, origin=(0, 0)); P_ = place(F, x, y, e)
        o.append(dict(x=x, y=y, h=t, svg=G_(P_, NUIT)+lisere(P_, (1 if x < 540 else -1)*2.2, -2.6, J[2]), ombre=G_(translate(scale(F, e*1.1, -e*.8, origin=(0, 0)), x, y), NUIT), motte=S([(x-t*.17, y+t*.03, 1), (x-t*.08, y-t*.05), (x+t*.02, y-t*.07), (x+t*.11, y-t*.035), (x+t*.18, y+t*.03, 1), (x, y+t*.055)], J[8])))
    return o
def sort(q, v, corps, i):
    """v : 0 sous la neige, 1 debout. Coupé net à la ligne du sol, pas de transparence."""
    if v <= 0: return ''
    if v >= 1: return corps
    return f'<clipPath id="s{i}"><path d="M{q["x"]-q["h"]:.1f} {q["y"]-q["h"]*1.6:.1f}H{q["x"]+q["h"]:.1f}V{q["y"]:.1f}H{q["x"]-q["h"]:.1f}Z"/></clipPath><g clip-path="url(#s{i})">{dep(0, (1-v)*q["h"]*1.04, corps)}</g>'
def foule(t):
    if t < 1.45 or t > 5.3: return ''
    o = ''; L = []
    for i, q in enumerate(_foule()):
        a = 1.50+.95*q['rang']+.22*q['a']; b = 3.16+.52*(1-q['rang'])+.16*q['b']; v = r_(t, a, a+.55)*(1-r_(t, b, b+.52)); L.append((q, v, i))
    for q, v, i in L:
        if v > 0 and q['ombre']: o += g('', q['ombre'], .35*v)
    P_ = _pioches(); vp = [r_(t, 1.75+.9*(q['y']-HZ)/460, 2.35+.9*(q['y']-HZ)/460) for q in P_]; o += ''.join(g('', q['ombre'], .42*w*r_(t, 3.5, 4.2)) for q, w in zip(P_, vp) if w > 0)
    T_ = [(q['y'], 0, q, v, i) for q, v, i in L if v > 0]+[(q['y'], 1, q, w, 1000+i) for i, (q, w) in enumerate(zip(P_, vp)) if w > 0]
    for y, k, q, v, i in sorted(T_, key=lambda z: (z[0], z[1])):
        if k: o += sort(q, v, q['svg'], i)+g('', q['motte'], v)
        else: ph = q['a']*6.3; o += sort(q, v, g(f'rotate({.75*math.sin(t*2.0+ph):.2f} {q["x"]:.1f} {q["y"]:.1f})', q['svg']), i)
    return o


# ------------------------------------------------------------ 4 · le tas de charbon
PENTE = [(-60, 968), (90, 902), (250, 812), (400, 716), (540, 621), (660, 536), (742, 484), (800, 470), (850, 500), (930, 592), (1010, 700), (1130, 842)]
@functools.lru_cache(None)
def _cr(): return courbe(PENTE, 14)
def cr(x):
    A = _cr()
    for (a, c), (d, e) in zip(A, A[1:]):
        if a <= x <= d: return c+(e-c)*(x-a)/(d-a)
    return 1000
@functools.lru_cache(None)
def _tas():
    """Le tas du plan 4, sans lui ni le fond : on reprend son dessin, entre la première masse noire et sa silhouette. Il est prolongé vers le bas."""
    jaune(); s = p4(); i = s.index('<path', s.index('M-10 858H1100V1400H-10Z')); j = s.index(G_(place(marcheur(.62), 540, cr(540)+2, 1.02), NUIT)); return p('M-20 1380H1100V2400H-20Z', NUIT)+s[i:j]
def costume(q):
    """La veste courte et la casquette du plan 4, les mains dans les poches."""
    k = 1.38; V = forme([(3, -84), (-5, -81), (-8.6, -70), (-7.4, -56), (-8.4, -40, 1), (8.6, -41, 1), (9.4, -56), (11, -70), (9.6, -81)]); B = membre([(.6, -78, 4.2), (-5.4, -63, 3.7), (3.6, -52, 3.2)]); T_ = forme([(1.6, -84), (.6, -90), (.2, -97), (4, -102), (10, -101.4), (13, -97), (13.2, -94), (15.4, -91), (13.3, -90), (13, -86.6), (9.4, -84.4), (8.4, -82)]); C = forme([(-1.4, -95.6, 1), (-2, -101), (3, -106), (10, -105.6), (14, -101), (14.2, -98.4), (20, -96.4, 1), (13, -95.8)])
    P_ = fondu(unary_union([V, B, rotate(unary_union([T_, C, membre([(4, -80, 4), (6, -88, 3.6)])]), q['tete']*.4, origin=(4, -80))]), .35); return G_(scale(P_, k, k, origin=(0, 0)), NUIT)
E4 = 1.02*100/138                                                             # l'échelle du marcheur
def montee(t): return (1-r_(t, T4-.46, T4+.94))*960                           # de combien le tas est encore en dessous de sa place
def baisse(t): return 100*r_(t, T4-.42, T4+.92)                               # de combien la plaine est descendue
for _ in range(12):                                                           # l'instant où la crête, en x = 540, atteint ses pieds
    TC = next(q/200 for q in range(980, 1300) if cr(540)+2+montee(q/200) <= ou_lui(q/200)[0]+baisse(q/200))
def grimpe(t):
    """Sa position sur la pente et sa silhouette. Tout est cisaillé selon la pente : les pieds la suivent, le corps reste droit."""
    d = W_.distance(t, TC+.18, 99, (99-TC-.18-.3)*1.25*W_.PAS*E4, .6, .01); x = 540+d; y = cr(x)+2; pt = -(cr(x+14)-cr(x-14))/28; k = mix(ou_lui(TC)[1]/104, 1.02, r_(t, TC, TC+.5))/1.02; tr_ = r_(t, TC, TC+.34)
    if tr_ < 1: a = math.pi/2*tr_; return x, y, de_dos_marche(x, y, 104*1.02*k, .29, 0, bord=J[3] if tr_ < .5 else NUIT, pivot=(a, a, a, 0, 0), buste=Polygon([tuple(q) for q in mix(_dos(), _profil(), tr_)]).buffer(0))
    return x, y, f'<g transform="translate({x:.2f} {y:.2f}) skewY({-math.degrees(math.atan(pt)):.2f})">'+g(f'scale({E4*k:.4f})', W_.figure(.29+d/(2*W_.PAS*E4), costume, NUIT, pose=1-r_(t, TC+.18, TC+.6)))+'</g>'


# ------------------------------------------------------------ 5 · la nuit, la bête, la file
BX, BY = 668, 606
@functools.lru_cache(None)
def _p5():
    """Le plan 5 découpé en couches : ciel, bête, sol. Sans la bouche allumée (c'est le soleil), sans la file."""
    jaune(); s = p5(); f = '<path d="M-20 690H1100V1400H-20Z"'; j = s.index(f); w = s.index('<g transform="translate(267.2'); ciel, bete, reste = s[:w], s[w:j], s[j:]
    b = lissage([(BX-92, 706, 1), (BX-94, 600), (BX-74, 528), (BX-30, 496), (BX+26, 494), (BX+72, 526), (BX+94, 598), (BX+92, 706, 1)], 7); i = bete.index(p(poly(b), J[5])); bete = bete[:i]+p(poly(b), NUIT)+'</g>'
    k = reste.index('</g>', reste.rindex('<clipPath')) if '<clipPath' in reste else 0
    pays = ciel.index('<path', ciel.index(p('M0 0', '#1a252c')[:5])) ; return ciel, bete, b
@functools.lru_cache(None)
def _sol5():
    r = random.Random(15); jaune(); s = p('M-20 690H1100V1400H-20Z', J[10])
    for y0, c in ((712, J[9]), (820, '#11181b'), (980, '#0e1417'), (1170, NUIT)): s += S([(-20, y0+14, 1), (180, y0-8), (420, y0+12), (700, y0-6), (900, y0+12), (1100, y0-4, 1), (1100, 1400, 1), (-20, 1400, 1)], c)
    def nv(x, y): u = max(.001, (y-706)/590)**(1/1.55); return min(9.7, abs(x-cx5(u))/lw5(u)*2.5+2.7+u*1.6-(1.0 if u < .2 else 0))
    return s+terre(712, 1420, nv, 5, vx=600, vy=600)
cx5 = lambda u: 668-330*math.sin(u*2.55)*u**.8+70*u**3
cy5 = lambda u: 706+590*u**1.55
lw5 = lambda u: 20+118*u**1.3
@functools.lru_cache(None)
def _ciel5():
    """Le ciel de nuit, sans le pays : il s'installe quand le soleil descend."""
    r = random.Random(15); return p('M-20 -20H1100V1400H-20Z', '#141d23')+S([(-20, -20, 1), (1100, -20, 1), (1100, 190, 1), (820, 236), (520, 180), (240, 246), (-20, 196, 1)], '#0f171c')+S([(-20, 420, 1), (220, 372), (520, 420), (840, 364), (1100, 410, 1), (1100, 760, 1), (-20, 760, 1)], '#1a252c')+''.join(el(round(r.uniform(0, 1080)), round(r.uniform(10, 380)), q := r.choice((1.8, 2.4, 3)), q, N[3]) for _ in range(40))
@functools.lru_cache(None)
def _gens():
    """Ceux de la file : un buste chacun, sans jambes ; les pieds à +164."""
    r = random.Random(51); o = []
    for i in range(34):
        g_ = r.choice(GENRES[:9]); T_, _ = de_dos_(g_, r); l = r.uniform(.92, 1.10); f = g_ in ('fichu', 'chignon'); C_ = fondu(unary_union([membre([(0, 5, 5), (0, 16, 6)]), forme([(-6, 10), (-16*l, 15), (-22*l, 25), (-20*l, 50), (-19*l, 78), ((-24 if f else -20)*l, 124 if f else 108, 1), ((24 if f else 20)*l, 124 if f else 108, 1), (19*l, 78), (20*l, 50), (22*l, 25), (16*l, 15), (6, 10)])]+[membre([(sg*19*l, 26, 6.4), (sg*24*l, 52, 5.4), (sg*22*l, 78, 4.4)]) for sg in (-1, 1)]), .8)
        o.append((T_, C_, 1 if r.random() < .72 else -1, r.uniform(-.10, .10), r.random()))
    return o
def file5(t):
    """Ils marchent vers la bouche. s : le rang dans la file ; l'écart rétrécit avec la distance, donc tout le monde avance du même pas."""
    o = ''; av = (t-7.6)*1.5; L = []
    for i, q in enumerate(_gens()):
        s = i*1.0-av-8.0                                                     # le premier est déjà loin dedans ; le dernier part de u = .80
        u = .233*(math.exp(.06*s)-1) if s > 0 else 0
        if .012 < u < .90: L.append((u, i, q))
    for u, i, (T_, C_, sg, dv, ph) in sorted(L):
        h = 20+122*u; e = h/185*min(1, (u-.012)/.02); x, y = cx5(u)+dv*lw5(u), cy5(u); cyc = ph+t*.66; jb, (dx, dy, _, ep, bal) = W_.de_dos(cyc, 1., NUIT, ecart=5.2); k = e*183/138; bob = dy*k; X, Y = x+dx*k, y-164*e+bob; A, B = place(C_, X, Y, e), place(T_, X, Y, e); bl = .5+.5*math.sin(cyc*math.tau); lx, ly = X+sg*31*e+bal*2*e, Y+70*e
        o += el(round(lx, 1), round(y+3, 1), round(74*e+4, 1), round(15*e+2, 1), J[4], op=.30)+el(round(lx, 1), round(y+3, 1), round(44*e+3, 1), round(9*e+1, 1), J[2], op=.34)+g(f'translate({x:.2f} {y:.2f}) scale({k:.4f})', jb)
        o += G_(A, NUIT)+lisere(A, sg*3.0*e+sg*.6, .4, J[3])+G_(B, NUIT)+lisere(B, sg*2.2*e+sg*.4, 1.4*e, J[3])
        o += g('', halo(round(lx, 1), round(ly+20*e, 1), (62*e, 40*e, 25*e), (J[5], J[4], J[2]), i), .34)+(lampe(lx, ly, round(.50*e, 3), False) if e > .3 else el(round(lx, 1), round(ly+16*e, 1), round(9*e+1, 1), round(12*e+1, 1), J[0]))
    return o
@functools.lru_cache(None)
def _bouche():
    """L'arche de la porte, à sa vraie place, en 240 points ; et les trois lueurs de l'intérieur."""
    z = .60; f = lambda P_: [(BX*(1-z)+x*z, 706*(1-z)+2+y*z) for x, y in P_]; b = lissage([(BX-92, 706, 1), (BX-94, 600), (BX-74, 528), (BX-30, 496), (BX+26, 494), (BX+72, 526), (BX+94, 598), (BX+92, 706, 1)], 7); return contour(f(b), 120)
def soleil(t):
    """Le même astre du début à la fin : un disque et ses trois anneaux ; en 4 → 5 il descend, se serre et prend la forme de la porte."""
    v = r_(t, T5-.30, T5+1.30); X, Y = mix(M.SX, 668, v), mix(M.SY, 667, v); R0 = mix(M.SR, 60, v**.9); a = M.T['anneaux']; A = _bouche(); w = r_(t, T5+.85, T5+1.45); s = ''; n = 240
    C = lambda R_: contour([(X+R_*math.sin(i/n*math.tau), Y-R_*math.cos(i/n*math.tau)) for i in range(n)], 120)
    for k, c in zip((1.566, 1.358, 1.18), a): s += p(poly([tuple(q) for q in C(R0*mix(k, 1.0, w))]), c, op=1-.999*w) if w < .99 else ''
    d = poly([tuple(q) for q in mix(C(R0), A, w)]); s += p(d, mix_c(M.T['soleil'], J[5], w))
    if w > 0: s += clip(d, ''.join(p(onde(668, 666, a_*.6*mix(1.7, 1, w), a_*.9*mix(1.7, 1, w), 3+i), mix_c(M.T['soleil'], c, w)) for i, (a_, c) in enumerate(zip((92*(1+.02*math.sin(t*5)), 66*(1+.03*math.sin(t*6+1)), 40*(1+.05*math.sin(t*7+2))), (J[4], J[3], J[2])))))
    return s
def mix_c(a, b, k): return teinte(a, b, k)
@functools.lru_cache(None)
def _neige5(): r = random.Random(4); return [(r.uniform(0, 1080), r.uniform(0, 1400), r.choice((3, 4, 5, 7)), r.uniform(.7, 1.3)) for _ in range(46)]
def neige5(t, v): return ''.join(el(round((x+16*math.sin(t*.9+y))%1100-10, 1), round((y+t*74*k)%1400-20, 1), q, q, N[3], op=.95*v) for x, y, q, k in _neige5()) if v > 0 else ''
@functools.lru_cache(None)
def _profil(): return contour(list(fondu(unary_union([scale(orateur((14, 6), (-14, -6)), .62, 1, origin=(0, 0)).intersection(box(-50, -110, 50, -39))]), .1).exterior.coords), 140)


# ------------------------------------------------------------ l'ensemble
def dessin(t):
    jaune(); s = ''
    nv = r_(t, T5-.25, T5+.95)                                                # la nuit tombe
    des = r_(t, T5-.35, T5+1.35)*980                                          # tout ce qui est devant descend
    if t < T5+1.4:
        fond_, lignes = _ciel(); s += fond_
        if nv < 1: s += soleil(t) if nv == 0 else ''; s += dep(6*t, 0, lignes)+nuages(t) if nv == 0 else ''
    if nv > 0: s += g('', _ciel5(), nv)+(g('', dep(6*t, 0, _ciel()[1]), 1-nv) if nv < 1 else '')
    ch = r_(t, T4-.42, T4+.92); bas = baisse(t)+des
    if t < T5+1.0: s += dep(0, bas, _pays(HZ, 4, (300, 860)))                 # du plus loin au plus près : le pays, la bête, l'astre, la terre de nuit, puis la plaine qui s'en va
    if nv > 0:                                                                # la bête se lève de derrière la terre ; le soleil descend devant elle jusqu'à sa bouche
        ciel, bete, _ = _p5(); up = 1-r_(t, T5-.05, T5+1.15); s += clip(f'M-20 -20H1100V{712+180*up:.1f}H-20Z', dep(0, up*180, _pays(708, 5))+dep(0, up*640, bete)); s += soleil(t)+(g('', nuages(t), (1-nv)**2) if nv < 1 else '')
        s += dep(0, up*180, _sol5()+file5(t))
    if t < T5+1.0:                                                            # la mine et la plaine du début : la mine passe derrière la plaine quand le tas monte
        if ch < 1: s += clip(f'M-20 -20H1100V{HZ+3+bas:.1f}H-20Z', dep(0, bas+430*ch, mine_(t)))
        s += dep(0, bas, _champ())+(dep(0, bas, lui(t)) if t < TC else '')
        s += dep(0, bas, foule(t)) if t < 5.3 else ''
        if t >= 5.3 and ch < 1: s += dep(0, bas, ''.join(g('', q['ombre'], .42)+q['svg']+q['motte'] for q in _pioches()))
        s += corbeaux(t) if t < 7.2 else ''
    s += neige5(t, r_(t, T5+.5, T5+1.5))
    # le tas et lui
    if t > T4-.46:
        m = montee(t); y4 = m+des
        if y4 < 940 or m > 0: s += dep(0, y4, _tas())
        x, y, L_ = grimpe(min(t, T5+.62)); tn = r_(t, T5+.52, T5+1.0); Y = y+y4; Yf = 1262
        if t < TC: pass
        elif Y < Yf and tn == 0: s += dep(0, y4, L_)
        else:
            Y = min(Y, Yf); u = r_(t, T5+.6, T5+1.2); h = mix(104*1.02, 104*1.42, u); X = mix(x, 540, u); a = math.pi/2*(1-tn); P_ = Polygon([tuple(q) for q in mix(_profil(), _dos(), tn)]).buffer(0); m_ = r_(t, 8.55, 8.95)
            Yp = Y-max(0, t-8.75)*9; s += G_(translate(scale(orateur((14, 6), (-14, -6)), h/104, -h/104*.42, origin=(0, 0)), X, Yp), NUIT, .55*u)+de_dos_marche(X, Yp, h, .29+max(0, t-8.6)*.66, m_, bord=NUIT, pivot=(a, a, a, 0, 0) if tn < 1 else None, buste=P_ if tn < 1 else None)
    s += (_nuit() if nv == 0 else g('', _nuit(), 1-nv) if nv < 1 else '')
    return s
@functools.lru_cache(None)
def _dos(): return contour(list(buste_(0).exterior.coords), 140)


if __name__ == '__main__':
    a = sys.argv[1:]; rendre(dessin, a[0], *(map(float, a[1:3]) if len(a) > 2 else (0, FIN)))
