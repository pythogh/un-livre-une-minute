"""Germinal animé : dessin(t), t en secondes de la voix. Pour l'instant, plans 1 à 5 (0 à 9,26 s).
Rien ne se coupe : 1 → 2, la foule sort des sillons ; 2 → 3, elle s'y enfonce et les pioches restent ; 3 → 4, même route, on avance vers Étienne, seul debout ; 4 → 5, la nuit tombe, la mine devient une bête et le soleil descend dans sa bouche.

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
    """Il s'éloigne vers la mine d'un pas égal : la taille et la hauteur suivent la perspective, le pied posé ne glisse pas."""
    z = 8.5+t*W_.CADENCE*W_.PAS/W_.HAUT; h = 1003/z*.94; return F0+h/.592, h, .29+t*W_.CADENCE/2
def lui(t):
    y, h, cyc = ou_lui(t); e = h/104; return G_(translate(scale(_ombre(), e, e, origin=(0, 0)), 540+.6*math.sin(cyc*math.tau), y), NUIT, .60)+de_dos_marche(540, y, h, cyc, 1.)
def cam(t):
    """La caméra avance vers lui, tout droit, à vitesse égale, à partir de « Il s'appelle Étienne »."""
    u = max(0, t-4.45); d = u*u/1.4 if u < .7 else u-.35; return math.exp(.28*d)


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
def _pioches(): jaune(); return pioches()
def sort(q, v, corps, i):
    """v : 0 sous la neige, 1 debout. Coupé net à la ligne du sol, pas de transparence."""
    if v <= 0: return ''
    if v >= 1: return corps
    return f'<clipPath id="s{i}"><path d="M{q["x"]-q["h"]:.1f} {q["y"]-q["h"]*1.6:.1f}H{q["x"]+q["h"]:.1f}V{q["y"]:.1f}H{q["x"]-q["h"]:.1f}Z"/></clipPath><g clip-path="url(#s{i})">{dep(0, (1-v)*q["h"]*1.04, corps)}</g>'
def foule(t):
    if t < 1.45 or t > 7.7: return ''
    o = ''; L = []
    for i, q in enumerate(_foule() if t < 4.6 else ()):
        a = 1.50+.95*q['rang']+.22*q['a']; b = 3.16+.52*(1-q['rang'])+.16*q['b']; v = r_(t, a, a+.55)*(1-r_(t, b, b+.52)); L.append((q, v, i))
    for q, v, i in L:
        if v > 0 and q['ombre']: o += g('', q['ombre'], .35*v)
    P_ = _pioches(); vp = [r_(t, 1.75+.9*(q['y']-HZ)/460, 2.35+.9*(q['y']-HZ)/460)*(1-r_(t, 6.45+.5*(q['y']-HZ)/460, 7.05+.5*(q['y']-HZ)/460)) for q in P_]; o += ''.join(g('', q['ombre'], .42*w*r_(t, 3.5, 4.2)) for q, w in zip(P_, vp) if w > 0)
    T_ = [(q['y'], 0, q, v, i) for q, v, i in L if v > 0]+[(q['y'], 1, q, w, 1000+i) for i, (q, w) in enumerate(zip(P_, vp)) if w > 0]
    for y, k, q, v, i in sorted(T_, key=lambda z: (z[0], z[1])):
        if k: o += sort(q, v, q['svg'], i)+g('', q['motte'], v)
        else: ph = q['a']*6.3; o += sort(q, v, g(f'rotate({.75*math.sin(t*2.0+ph):.2f} {q["x"]:.1f} {q["y"]:.1f})', q['svg']), i)
    return o


# ------------------------------------------------------------ 5 · la nuit, la bête, la file
BX, BY = 668, 606
Q5 = 1.12                                                                     # la bête du plan 5, un peu plus grande, sa porte au bout de la route
@functools.lru_cache(None)
def _p5():
    """Le plan 5 découpé en couches : ciel, bête, sol. Sans la bouche allumée (c'est le soleil), sans la file."""
    jaune(); s = p5(); f = '<path d="M-20 690H1100V1400H-20Z"'; j = s.index(f); w = s.index('<g transform="translate(267.2'); ciel, bete, reste = s[:w], s[w:j], s[j:]
    b = lissage([(BX-92, 706, 1), (BX-94, 600), (BX-74, 528), (BX-30, 496), (BX+26, 494), (BX+72, 526), (BX+94, 598), (BX+92, 706, 1)], 7); i = bete.index(p(poly(b), J[5])); bete = bete[:i]+p(poly(b), NUIT)+'</g>'
    k = reste.index('</g>', reste.rindex('<clipPath')) if '<clipPath' in reste else 0
    pays = ciel.index('<path', ciel.index(p('M0 0', '#1a252c')[:5])) ; return ciel, bete, b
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
    """La file, sur la route, devant lui. Ils sortent du bas-côté, lampe allumée, de la mine vers nous ; puis ils marchent vers la porte. Tout est en profondeur (z, en hauteurs d'homme), donc rien ne glisse."""
    if t < 6.2: return ''
    o = ''; L = []; v_ = W_.CADENCE*W_.PAS/W_.HAUT
    for i, q in enumerate(_gens()):
        z = 17.2+i*.95+(t-7)*v_; a = 6.15+1.1*(33-i)/33; v = r_(t, a, a+.55)
        if z < 46.5 and v > 0: L.append((z, i, q, v, a))
    for z, i, (T_, C_, sg, dv, ph), v, a in sorted(L, key=lambda q: -q[0]):
        h = 943/z*(.94+.12*ph)*min(1, (46.5-z)/.8); y = F0+943/z/.592; e = h/185; co = -1 if i % 2 else 1; w = .235*(y-F0); x = 540+co*w*mix(1.55, .46+dv, r_(t, a+.25, a+1.35)); sg = co if ph < .8 else -co; cyc = ph+t*W_.CADENCE/2; jb, (dx, dy, _, ep, bal) = W_.de_dos(cyc, 1., NUIT, ecart=5.2); k = e*183/138; X, Y = x+dx*k, y-164*e+dy*k; A, B = place(C_, X, Y, e), place(T_, X, Y, e); lx, ly = X+sg*31*e+bal*2*e, Y+70*e
        c = g(f'translate({x:.2f} {y:.2f}) scale({k:.4f})', jb)+G_(A, NUIT)+lisere(A, sg*3.0*e+sg*.5, .3, J[3])+G_(B, NUIT)+lisere(B, sg*2.2*e+sg*.4, 1.4*e, J[3])+g('', halo(round(lx, 1), round(ly+20*e, 1), (62*e, 40*e, 25*e), (J[5], J[4], J[2]), i), .34)+(lampe(lx, ly, round(.50*e, 3), False) if e > .22 else el(round(lx, 1), round(ly+16*e, 1), round(9*e+.8, 1), round(12*e+.8, 1), J[0]))
        o += el(round(lx, 1), round(y+2, 1), round(100*e+3, 1), round(20*e+1.5, 1), J[4], op=.34*v)+el(round(lx, 1), round(y+2, 1), round(58*e+2, 1), round(12*e+1, 1), J[2], op=.40*v)+sort(dict(x=x, y=y+2*e, h=h*1.1), v, c, 2000+i)
    return o
@functools.lru_cache(None)
def _bouche():
    """L'arche de la porte, à sa vraie place, en 240 points ; et les trois lueurs de l'intérieur."""
    z = .60*Q5; f = lambda P_: [(540+(x-BX)*z, HZ+2+(y-706)*z) for x, y in P_]; b = lissage([(BX-92, 706, 1), (BX-94, 600), (BX-74, 528), (BX-30, 496), (BX+26, 494), (BX+72, 526), (BX+94, 598), (BX+92, 706, 1)], 7); return contour(f(b), 120)
def soleil(t):
    """Le même astre du début à la fin : un disque et ses trois anneaux ; en 4 → 5 il descend, se serre et prend la forme de la porte."""
    v = r_(t, T5-.75, T5+.95); X, Y = 540, mix(M.SY, HZ-41, v); R0 = mix(M.SR, 66, v**.9); a = M.T['anneaux']; A = _bouche(); w = r_(t, T5+.55, T5+1.15); s = ''; n = 240
    C = lambda R_: contour([(X+R_*math.sin(i/n*math.tau), Y-R_*math.cos(i/n*math.tau)) for i in range(n)], 120)
    for k, c in zip((1.566, 1.358, 1.18), a): s += p(poly([tuple(q) for q in C(R0*mix(k, 1.0, w))]), c, op=1-.999*w) if w < .99 else ''
    d = poly([tuple(q) for q in mix(C(R0), A, w)]); s += p(d, mix_c(M.T['soleil'], J[5], w))
    if w > 0: s += clip(d, ''.join(p(onde(540, HZ-42, a_*.67*mix(1.7, 1, w), a_*1.0*mix(1.7, 1, w), 3+i), mix_c(M.T['soleil'], c, w)) for i, (a_, c) in enumerate(zip((92*(1+.02*math.sin(t*5)), 66*(1+.03*math.sin(t*6+1)), 40*(1+.05*math.sin(t*7+2))), (J[4], J[3], J[2])))))
    return s
def mix_c(a, b, k): return teinte(a, b, k)
@functools.lru_cache(None)
def _neige5(): r = random.Random(4); return [(r.uniform(0, 1080), r.uniform(0, 1400), r.choice((3, 4, 5, 7)), r.uniform(.7, 1.3)) for _ in range(46)]
def neige5(t, v): return ''.join(el(round((x+16*math.sin(t*.9+y))%1100-10, 1), round((y+t*74*k)%1400-20, 1), q, q, N[3], op=.95*v) for x, y, q, k in _neige5()) if v > 0 else ''


# ------------------------------------------------------------ l'ensemble
def dessin(t):
    jaune(); s = ''; k = cam(t); ds = 34*(k-1)                                # k : tout ce qui est au sol grandit autour du point de fuite ; ds : la ligne du sol descend d'autant
    nv = r_(t, T5-.85, T5+.55)                                                # la nuit tombe
    loin = lambda q, m: g(f'translate({540*(1-m):.2f} {HZ*(1-m)+ds:.2f}) scale({m:.5f})', q); sol = lambda q: g(f'translate({540*(1-k):.2f} {F0*(1-k):.2f}) scale({k:.5f})', q) if k > 1 else q
    m1, m2 = 1+(k-1)*.04, 1+(k-1)*.12                                         # le pays bouge à peine, la mine un peu plus
    fond_, lignes = _ciel()
    if nv < 1: s += fond_+(loin(soleil(t), m2) if nv == 0 else '')+(dep(6*t, 0, lignes)+nuages(t) if nv == 0 else '')
    if nv > 0: s += g('', _ciel5(), nv)+(g('', dep(6*t, 0, lignes), 1-nv) if nv < 1 else '')
    ds_ = f'M-20 -20H1100V{HZ+3+ds:.1f}H-20Z'
    s += clip(ds_, loin(_pays(HZ, 4, (300, 860)), m1))
    if nv > 0:                                                                # la bête se lève derrière la mine, le soleil descend devant elle jusqu'à sa bouche
        _, bete, _ = _p5(); up = 1-r_(t, T5-.55, T5+.75); s += clip(ds_, loin(g(f'translate({540-BX*Q5:.2f} {HZ-(706*Q5)+2+up*760:.2f}) scale({Q5})', bete), m2))
        s += clip(ds_, loin(soleil(t), m2))+(g('', nuages(t), (1-nv)**2) if nv < 1 else '')
        if up < .05: s += ''
    ch = r_(t, T5-.65, T5+.60)
    if ch < 1: s += clip(ds_, loin(dep(0, 440*ch, mine_(t)), m2))
    s += sol(_champ())+(p(f'M-20 {HZ+ds:.1f}H1100V1400H-20Z', NUIT, op=.46*nv) if nv > 0 else '')
    if nv > 0: s += clip(f'M0 {HZ+ds:.1f}H1080V1400H0Z', g('', halo(540, HZ+ds+4, (190, 128, 70), (J[6], J[5], J[4]), 5, .50), .55*r_(t, T5+.3, T5+1.1)))     # la lueur de la porte, par terre
    s += sol(foule(t)+file5(t)+lui(t)) if t > 4.4 else foule_et_lui(t)
    s += corbeaux(t) if t < 7.2 else ''
    return s+(_nuit() if nv == 0 else g('', _nuit(), 1-.5*nv))+neige5(t, r_(t, T5+.3, T5+1.4))
def foule_et_lui(t): return lui(t)+foule(t)


if __name__ == '__main__':
    a = sys.argv[1:]; rendre(dessin, a[0], *(map(float, a[1:3]) if len(a) > 2 else (0, FIN)))
