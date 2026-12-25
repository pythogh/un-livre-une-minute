"""Germinal animé : dessin(t), t en secondes de la voix. Pour l'instant, plans 1 à 5 (0 à 9,26 s).
Rien ne se coupe : 1 → 2, la foule sort de la neige ; 2 → 3, elle s'y enfonce et les pioches restent ; 3 → 4, même route, on avance vers Étienne, seul debout ; 4 → 5, la nuit tombe, le soleil se couche derrière la mine et sa porte s'allume.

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
def _nuit(): return nuit(540, 600)
def corbeaux(t): return oiseaux(t, ((860, 330, .7), (930, 290, .55), (820, 270, .5)), vitesse=36, col=NUIT)


# ------------------------------------------------------------ Étienne marche
@functools.lru_cache(None)
def _tete(): return translate(scale(tete_('casquette'), .60, .60, origin=(0, 0)), 0, -92.6)
def buste_(bal=0., ep=0.):
    """Étienne de dos : le manteau jusqu'aux genoux, comme tous les marcheurs de la série ; un seul contour. Unité : 100 = debout. bal : le balancier des bras."""
    B = [forme([(-4.4, -85), (-10, -82.6), (-13.4, -76), (-13, -62), (-12.2, -50), (-13.4, -36), (-14.4, -24.5, 1), (0, -23.6), (14.4, -24.5, 1), (13.4, -36), (12.2, -50), (13, -62), (13.4, -76), (10, -82.6), (4.4, -85)]), membre([(0, -82, 3.8), (0, -90, 3.6)]), _tete()]
    for sg in (-1, 1): z = sg*bal; a = max(0, z); B.append(membre([(sg*11, -78, 4.2), (sg*(14.8-.5*a), -62-1.2*a, 3.6), (sg*(14.4-1.8*a), -45.5-4.6*a, 2.9)]))
    return fondu(unary_union(B), .35)
def de_dos_marche(x, y, t_, cycle, m, bord=J[3]):
    """La marche validée de la série (outils/marche.py), telle quelle, sans toucher à l'écart des pieds ; seul le buste est à lui. t_ : sa taille en pixels."""
    e = t_/104; k = e*100/138; jb, (dx, dy, bas, ep, bal) = W_.de_dos(cycle, m, NUIT, largeur=1.12, decale=2.6); P_ = rotate(buste_(bal*m), ep*.5, origin=(0, -46)); P_ = translate(scale(P_, e, e, origin=(0, 0)), x+dx*k, y+dy*k)
    return g(f'translate({x:.2f} {y:.2f}) scale({k:.4f})', jb)+G_(P_, NUIT)+(lisere(P_, 0, -2.4*e, bord) if bord else '')
def avance(t):
    """La caméra le suit, tout droit : elle part doucement sur « Il s'appelle Étienne », puis va à vitesse égale."""
    u = max(0, t-4.45); return 1.65*(u*u/1.4 if u < .7 else u-.35)
def ou_lui(t):
    """Il s'éloigne vers la mine d'un pas égal : le pied posé ne glisse pas sur les pavés."""
    z = 8.5+t*W_.CADENCE*W_.PAS/W_.HAUT-avance(t); return F0+FO.KY/z, FO.KX/z, .29+t*W_.CADENCE/2
def lui(t):
    y, h, cyc = ou_lui(t); return g(f'translate(540 {y:.2f}) scale(1 -1.25)', de_dos_marche(0, 0, h, cyc, 1., None), .55)+de_dos_marche(540, y, h, cyc, 1.)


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
@functools.lru_cache(None)
def _porteurs():
    """Quatorze personnes de la foule, une par pioche : la plus proche de l'endroit où elle sera plantée. {numéro dans la foule : numéro de la pioche}"""
    F = _foule(); o = {}
    for j, q in enumerate(_pioches()): i = min((i for i in range(len(F)) if i not in o), key=lambda i: math.hypot(F[i]['x']-q['x'], (F[i]['y']-q['y'])*1.6)); o[i] = j
    return o
def lanterne14(j, t, v=None):
    """La lanterne de la pioche j. Dans la foule, quelqu'un la tient levée ; quand il s'enfonce, elle descend et se pose au pied de la pioche. Elle ne s'éteint jamais. Renvoie (dessin, lueur au sol)."""
    q = _pioches()[j]; F = _foule(); i = next(a for a, b in _porteurs().items() if b == j); f = F[i]; sg = 1 if q['x'] < 540 else -1; H = q['h']/1.12; k = H*.0040
    a = 1.50+.95*f['rang']+.22*f['a']; b = 3.16+.52*(1-f['rang'])+.16*f['b']; m = r_(t, a, a+.55); w = r_(t, b, b+.75)
    xa, ya = f['x']+sg*33*f['e'], f['y']-190*f['e']+(1-m)*200*f['e']; xs, ys = q['x']+sg*H*.13, q['y']+H*.035-70*k; x, y = mix(xa, xs, w), mix(ya, ys, w)
    if m <= 0: return '', '', ''
    R = H*mix(.19, .20, w)*(1+.03*math.sin(t*5+j*2)); cx, cy = round(x, 1), round(y+34*k, 1); s = g('', halo(cx, cy, (R, R*.62), (J[5], J[3]), j), .34*m)+lampe(cx, round(y, 1), round(k, 3), False)
    bras = G_(membre([(f['x']+sg*17*f['e'], f['y']-136*f['e'], 6*f['e']), (f['x']+sg*31*f['e'], f['y']-146*f['e'], 5*f['e']), (f['x']+sg*33*f['e'], f['y']-188*f['e'], 3.6*f['e'])]), NUIT)
    sol_ = g('', el(cx, round(q['y']+H*.03, 1), round(H*.30, 1), round(H*.062, 1), J[5])+el(cx, round(q['y']+H*.03, 1), round(H*.18, 1), round(H*.037, 1), J[3]), .42*w) if w > 0 else ''
    return s, sol_, bras
def sort(q, v, corps, i):
    """v : 0 sous la neige, 1 debout. Coupé net à la ligne du sol, pas de transparence."""
    if v <= 0: return ''
    if v >= 1: return corps
    return f'<clipPath id="s{i}"><path d="M{q["x"]-q["h"]:.1f} {q["y"]-q["h"]*1.6:.1f}H{q["x"]+q["h"]:.1f}V{q["y"]:.1f}H{q["x"]-q["h"]:.1f}Z"/></clipPath><g clip-path="url(#s{i})">{dep(0, (1-v)*q["h"]*1.04, corps)}</g>'
def foule(t):
    if t < 1.45: return ''
    o = ''; L = []
    for i, q in enumerate(_foule() if t < 4.45 else ()):
        a = 1.50+.95*q['rang']+.22*q['a']; b = 3.16+.52*(1-q['rang'])+.16*q['b']; v = r_(t, a, a+.55)*(1-r_(t, b, b+.52)); L.append((q, v, i))
    for q, v, i in L:
        if v > 0 and q['ombre']: o += g('', q['ombre'], .35*v)
    P_ = _pioches(); d = avance(t); vp = [r_(t, 1.75+.9*(q['y']-HZ)/460, 2.35+.9*(q['y']-HZ)/460) for q in P_]
    if d > 0: return ''.join(FO.vers(g('', q['ombre'], .26)+L14[1]+q['svg']+q['motte']+L14[0], Z, d) for j, q in enumerate(P_) if (L14 := lanterne14(j, t)) and (Z := FO.KY/(q['y']-F0))-d > .9)      # elles restent plantées ; c'est nous qui passons entre elles
    o += ''.join(g('', q['ombre'], .26*w*r_(t, 3.5, 4.2)) for q, w in zip(P_, vp) if w > 0)
    PO = _porteurs(); LA = {j: lanterne14(j, t) for j in range(14)}; o += ''.join(x[1] for x in LA.values())
    T_ = [(q['y'], 0, q, v, i) for q, v, i in L if v > 0]+[(q['y'], 1, q, w, 1000+i) for i, (q, w) in enumerate(zip(P_, vp)) if w > 0]
    T_ += [(max(P_[j]['y'], _foule()[i]['y'])+.5, 2, None, 1, j) for i, j in PO.items()]
    for y, k, q, v, i in sorted(T_, key=lambda z: (z[0], z[1])):
        if k == 2: o += LA[i][0]
        elif k: o += sort(q, v, q['svg'], i)+g('', q['motte'], v)
        else: ph = q['a']*6.3; o += sort(q, v, g(f'rotate({.75*math.sin(t*2.0+ph):.2f} {q["x"]:.1f} {q["y"]:.1f})', q['svg']+(LA[PO[i]][2] if i in PO else '')), i)
    return o


# ------------------------------------------------------------ 5 · la nuit, la bête, la file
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
    o = ''; L = []; d = avance(t); v_ = W_.CADENCE*W_.PAS/W_.HAUT
    for i, q in enumerate(_gens()):
        z = 17.2+i*.95+(t-7)*v_; a = 6.15+1.1*(33-i)/33; v = r_(t, a, a+.55)
        if z < 46.5 and v > 0: L.append((z, i, q, v, a))
    for z, i, (T_, C_, sg, dv, ph), v, a in sorted(L, key=lambda q: -q[0]):
        zz = z-d; h = FO.KX/zz*(.94+.12*ph)*min(1, (46.5-z)/.8); y = F0+FO.KY/zz; e = h/185; co = -1 if i % 2 else 1; w = .27*(y-F0); x = 540+co*w*mix(1.55, .46+dv, r_(t, a+.25, a+1.35)); sg = co if ph < .8 else -co; cyc = ph+t*W_.CADENCE/2; jb, (dx, dy, _, ep, bal) = W_.de_dos(cyc, 1., NUIT, largeur=1.12, decale=2.6); k = e*183/138; X, Y = x+dx*k, y-164*e+dy*k; A, B = place(C_, X, Y, e), place(T_, X, Y, e); lx, ly = X+sg*31*e+bal*2*e, Y+70*e
        c = g(f'translate({x:.2f} {y:.2f}) scale({k:.4f})', jb)+G_(A, NUIT)+lisere(A, sg*3.0*e+sg*.5, .3, J[3])+G_(B, NUIT)+lisere(B, sg*2.2*e+sg*.4, 1.4*e, J[3])+g('', halo(round(lx, 1), round(ly+20*e, 1), (62*e, 40*e, 25*e), (J[5], J[4], J[2]), i), .34)+(lampe(lx, ly, round(.50*e, 3), False) if e > .22 else el(round(lx, 1), round(ly+16*e, 1), round(9*e+.8, 1), round(12*e+.8, 1), J[0]))
        o += el(round(lx, 1), round(y+2, 1), round(100*e+3, 1), round(20*e+1.5, 1), J[4], op=.34*v)+el(round(lx, 1), round(y+2, 1), round(58*e+2, 1), round(12*e+1, 1), J[2], op=.40*v)+sort(dict(x=x, y=y+2*e, h=h*1.1), v, c, 2000+i)
    return o
def soleil(t):
    """Le même astre du début à la fin. En 4 → 5 il se couche derrière la fosse, et c'est la porte qui prend le relais."""
    v = lin(t, T5-1.0, T5+1.0); v = v*v*(2-v); X, Y = 540, M.SY+v*560; return ''.join(el(X, round(Y, 1), M.SR*k, M.SR*k, c) for k, c in zip((1.566, 1.358, 1.18), M.T['anneaux']))+el(X, round(Y, 1), M.SR, M.SR, M.T['soleil']) if v < 1 else ''
def mix_c(a, b, k): return teinte(a, b, k)
@functools.lru_cache(None)
def _neige5(): r = random.Random(4); return [(r.uniform(0, 1080), r.uniform(0, 1400), r.choice((3, 4, 5, 7)), r.uniform(.7, 1.3)) for _ in range(46)]
def neige5(t, v): return ''.join(el(round((x+16*math.sin(t*.9+y))%1100-10, 1), round((y+t*74*k)%1400-20, 1), q, q, N[3], op=.95*v) for x, y, q, k in _neige5()) if v > 0 else ''


# ------------------------------------------------------------ l'ensemble
def dessin(t):
    jaune(); d = avance(t); y0 = FO.P_(0, FO.ZM, d)[1]; ds_ = f'M-20 -20H1100V{y0+4:.1f}H-20Z'; nv = r_(t, T5-.8, T5+.8)          # la nuit tombe
    fond_, lignes = _ciel(); s = fond_+(g('', _ciel5(), nv) if nv > 0 else '')+(g('', dep(6*t, 0, lignes), 1-nv) if nv < 1 else '')
    s += clip(ds_, g('', FO.vers(halo(540, 660, (520, 400, 290), ('#1b2524', '#262e26', '#353a27'), 4, .86), FO.ZM, d), nv)) if nv > 0 else ''     # la lueur de la fosse dans la nuit
    s += clip(ds_, soleil(t))+(g('', nuages(t), (1-nv)**1.5) if nv < 1 else '')
    s += clip(ds_, g(f'translate(0 {y0-F0-(HZ-F0)*FO.ech(110, d):.2f})', FO.vers(_pays(HZ, 4, (300, 860)), 110, d))+FO.vers(FO.mine(t, r_(t, T5-.5, T5+.7)), FO.ZM, d))
    s += FO.sol(d)
    if nv > 0:
        s += p(f'M-20 {y0:.1f}H1100V1400H-20Z', NUIT, op=.40*nv)
        s += clip(f'M0 {y0:.1f}H1080V1400H0Z', g('', halo(540, y0+4, (230, 150, 80), (J[6], J[5], J[4]), 5, .34), .42*r_(t, T5-.1, T5+.8)))     # la lueur de la porte, par terre
    s += FO.cour(d)
    s += foule(t)+file5(t)+lui(t) if t > 4.45 else foule_et_lui(t)
    s += corbeaux(t) if t < 7.2 else ''
    return s+(_nuit() if nv == 0 else g('', _nuit(), 1-.4*nv))+neige5(t, r_(t, T5+.3, T5+1.4))
def foule_et_lui(t): return lui(t)+foule(t)


if __name__ == '__main__':
    a = sys.argv[1:]; rendre(dessin, a[0], *(map(float, a[1:3]) if len(a) > 2 else (0, FIN)))
