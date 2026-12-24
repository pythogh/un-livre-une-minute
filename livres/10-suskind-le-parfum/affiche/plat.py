"""Livre 10, troisième version · tout est à plat, de face, composé autour de l'axe x = 540. Aucune caméra en volume : on glisse, on s'approche, on recule.
Éléments à dessin unique : le parfum (une fumée de fils), Grenouille (la silhouette de outils/marche.py, tête nue), le flacon rond, Notre-Dame, le disque."""
from base import *
from affiche import _f
from base import _al

AX = 540
NUI, ENC, BOR, BRI = '#160609', '#2a0b10', '#5c141a', '#a8392f'            # nuit, encre, bordeaux, brique
PEAU, CREME, IVO = '#e6b3a2', '#f1d6c9', '#f9ece2'                         # rose poudré, crème, ivoire


# ------------------------------------------------------------ dessin
def sym(s): return s+f'<g transform="translate({2*AX} 0) scale(-1 1)">{s}</g>'
def R(x, y, w, h, c, **k): return rect(x, y, w, h, c, **k)
def pg(*pts, c, **k): return p(poly(pts), c, **k)
def jour3(n, d, j): return teinte(n, BRI, 2*j) if j < .5 else teinte(BRI, d, 2*j-1)      # de la nuit au jour, par la brique
def eteins(c, k): return teinte(c, BOR, k*1.7) if k < .5 else teinte(teinte(c, BOR, .85), NN, 2*k-1)      # la lumière qui baisse passe par le bordeaux, jamais par le gris
def degr(i, y0, c0, y1, c1): return f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="0" y1="{y0}" x2="0" y2="{y1}"><stop offset="0" stop-color="{c0}"/><stop offset="1" stop-color="{c1}"/></linearGradient>'
def pres(z, s, cx=AX, cy=640): return g(f'translate({cx:.2f} {cy:.2f}) scale({z:.4f}) translate({-cx:.2f} {-cy:.2f})', s)
def ciel(c, c2, t, y=520, L=((250, 300, 330, 22), (870, 210, 300, 18), (760, 470, 260, 14), (180, 560, 240, 12)), v=7):
    """Un aplat, trois ou quatre longs nuages plats."""
    s = R(-1200, -1600, 3500, 4600, c)
    for i, (x, yy, w, h) in enumerate(L): X = x+v*(1 if i % 2 else -1)*(t % 100-3 if t < 100 else 0)*.6; s += p(f'M{X-w:.1f} {yy}Q{X-w*.4:.1f} {yy-h*1.6:.1f} {X+w*.1:.1f} {yy-h*.7:.1f}T{X+w:.1f} {yy}Q{X+w*.2:.1f} {yy+h*.5:.1f} {X-w:.1f} {yy}Z', c2)
    return s
def disque(x, y, r, c=IVO, halo=None): return (el(x, y, r*1.22, r*1.22, halo) if halo else '')+el(x, y, r, r, c)


# ------------------------------------------------------------ le parfum : une fumée de fils très fins, un voile à peine posé. Jamais de trait plein
ROUGE = (CV, '#e4404a', CV, CA, CV, '#f0777a', CV)
def fum(P, w, t, col=ROUGE, n=20, op=1., tours=1.1, gr=1, ep=2.6, vit=.9, gaze=.13, bouts=(0., .0), a=10):
    """P : la ligne ; w : la demi-largeur (nombre ou tableau). Les fils naissent d'un point, s'ouvrent, se croisent, s'effilent."""
    P = np.asarray(P, float)
    if len(P) < 4 or op < .01: return ''
    P = onde(P, t, a, 5, 1.1, gr); w = np.interp(np.linspace(0, 1, len(P)), np.linspace(0, 1, len(w)), w) if np.ndim(w) else w; m = len(P); T = np.gradient(P, axis=0); T /= np.maximum(np.hypot(*T.T), 1e-6)[:, None]; N = np.c_[-T[:, 1], T[:, 0]]; u = np.linspace(0, 1, m)
    cr = np.hypot(*np.gradient(T, axis=0).T)/np.maximum(np.hypot(*np.gradient(P, axis=0).T), 1e-6); K_ = np.convolve(np.pad(np.minimum(cr, .2), 6, mode='edge'), np.hanning(15)[1:-1]/np.hanning(15)[1:-1].sum(), 'valid')      # dans un virage serré, la fumée se resserre : les fils ne se replient pas
    env = np.minimum(bouts[0]+(1-bouts[0])*np.sin(np.clip(u/.45, 0, 1)*PI/2), bouts[1]+(1-bouts[1])*np.sin(np.clip((1-u)/.5, 0, 1)*PI/2)); W_ = np.broadcast_to(np.asarray(w, float), m)*env; W_ = W_/np.sqrt(1+(1.5*W_*K_)**2); s = ''; O = []
    for k in range(n):
        f = k/(n-1); ph = PI*1.05*f+gr*1.7
        o = W_*(.78*np.sin(ph+2*PI*tours*u-vit*t)+.30*np.sin(2.1*ph+2*PI*tours*1.9*u-vit*1.6*t+gr)); O.append(P+N*o[:, None])
    if gaze:
        for i, j in ((0, n//2), (n//3, n-1)): s += p(poly(np.r_[O[i], O[j][::-1]]), col[0], op=gaze*op)
    for k, q in enumerate(O):
        e = ep*(.55+.75*(.5+.5*_al(gr, k))); h = np.minimum(np.clip(u/.12, 0, 1), np.clip((1-u)/.28, 0, 1))*e/2+.25; s += p(poly(np.r_[q+N*h[:, None], (q-N*h[:, None])[::-1]]), col[k % len(col)], op=op*(.62+.38*(.5+.5*_al(gr+3, k))))
    return s
def pousse(P, a, b=1.): return tronque(P, a, b)


# ------------------------------------------------------------ Grenouille : la marche validée de la série, tête nue, habit au genou
def homme(q, c=NN):
    """Sa silhouette : l'habit de la marche du livre 04, une tête nue, les cheveux courts et mal coupés. Pas de ruban, pas de chapeau : c'est à cela qu'on le reconnaît."""
    f = q['face']; e, nez = mix(.74, 1, f), 1-f; a, d = q['pan']; o = q['ouvre']; s = MA.manches(q, c)
    s += p(poly(lissage([(x*e+dx, y) for x, y, dx in [(-5, -115, 0), (-12.5, -110.5, 0), (-16, -101, 0), (-13, -80, 0), (-13.4, -66, a*.3), (-17, -42, a)]]+[(-17*e+a, -39, 1), (-2+(a+d)/2, -38, 1), ((a+d)/2, -52+2*o, 1), (2+(a+d)/2, -38, 1), (17*e+d, -39, 1)]+[(x*e+dx, y) for x, y, dx in [(17, -42, d), (13.4, -66, d*.3), (13, -80, 0), (16, -101, 0), (12.5, -110.5, 0), (5, -115, 0)]], 8)), c)
    s += p(poly(lissage([(x*mix(.8, 1, f), y, *z) for x, y, *z in [(-8.4, -111), (-7.4, -119, 1), (-3, -116.4), (3, -116.4), (7.4, -119, 1), (8.4, -111)]], 6)), c)
    Tf = [(-4.6, -114), (-5.4, -119), (-7.6, -121.5), (-8.6, -126), (-8.2, -131), (-6.6, -134.6, 1), (-5.4, -136.4), (-3, -136.2, 1), (-.6, -138.6), (2.4, -136.8, 1), (4.6, -137.4), (7, -134, 1), (8.4, -130.5), (8.4, -125.5), (7.4, -121.5), (5.4, -119), (4.6, -114)]
    Tp = [(-5, -113), (-5.4, -118, 1), (-8.4, -119.4), (-10.2, -126), (-9.4, -133), (-5, -137.4, 1), (-1, -138), (3.6, -137), (6.4, -133.8, 1), (6.8, -130), (9.8, -126, 1), (7.2, -124.8), (7.6, -122.4), (6, -119.6), (3, -118.6), (3.2, -113)]
    return s+g(f"rotate({q['tete']*(1 if f < .5 else .4):.2f} 0 -112)", p(poly(lissage(Tf, 6) if f > .999 else lissage(Tp, 6) if f < .001 else mix(contour(lissage(Tp, 6), 60), contour(lissage(Tf, 6), 60), f)), c))
def _fig(cy, c, **k): return MA.figure(cy, lambda q: homme(q, c), c, .84, **k)
def dos(x, y, h, c=NN, lum=None, t=0, marche=0., pw=0., dl=3.2):
    """De dos, pieds en (x, y). marche 0 à 1 ; lum : filet de lumière sur les épaules."""
    e = h/138; b = .35*S(1.5*t); F = lambda c: _fig(MA.JOINT, c, pose=1, face=1, dos=marche, pw=pw); T = f'translate({x:.1f} {y:.1f}) scale({e:.4f} {e*(1+.0022*b):.4f})'
    return (g(f'translate({-dl if dl > 0 else -dl:.1f} {-abs(dl)*.6:.1f})', g(T, F(lum)))+'' if lum else '')+g(T, F(c))
def profil(t, x0, x1, a, b, sol, h, c=NN, **k): return MA.en_marche(t, x0, x1, a, b, sol, h, costume=lambda q: homme(q, c), c=c, largeur=.84, **k)
def ombre_longue(x, y, w, L, c=NN, op=.55, ev=1.6): return pg((x-w, y), (x+w, y), (x+w*ev, y+L), (x-w*ev, y+L), c=c, op=op)


# ------------------------------------------------------------ le flacon rond : le même partout. Centre du ventre en (0, 0), rayon 100
def flacon(plein=0., t=0, verre='#5a1a1c', trait=PEAU, liquide=CV, bouchon=True, op=1., cou=None, reflet=None):
    V = rond(0, 0, 100); s = p('M-25 -92L-22 -150H22L25 -92Z', cou or verre, op=op)+el(0, 0, 100, 100, verre, op=op)
    if plein > .004:
        y = 100-200*plein; N_ = [(-110, 120)]+[(-110+i*11, y+3.4*S(i*.75+3.2*t)) for i in range(21)]+[(110, 120)]; s += clip(rond(0, 0, 91), p(poly(N_), liquide)+p(poly([(x_, y_+(0 if i in (0, 22) else 6)) for i, (x_, y_) in enumerate(N_)]), liquide)+pg(*[(x_, y_) for x_, y_ in N_[1:-1]], *[(x_, y_+7) for x_, y_ in N_[1:-1]][::-1], c=teinte(liquide, PEAU, .45)))
    s += f'<path d="{V}" fill="none" stroke="{trait}" stroke-width="7"/>'+p('M-25 -96L-22 -150H22L25 -96', 'none', trait, 6)+boite(-31, -160, 62, 14, trait, 1.5, 7)
    s += p('M-70 -34A78 78 0 0 1 -34 -70L-28 -60A66 66 0 0 0 -59 -29Z', reflet or trait)+el(-72, -8, 6, 11, reflet or trait)
    if bouchon: s += p('M-15 -160L-13 -178H13L15 -160Z', verre)+el(0, -196, 24, 24, verre)+el(0, -196, 24, 24, 'none', trait, 6)
    return s


# ------------------------------------------------------------ architecture de face
def fenetres(x, y, nx, ny, dx, dy, w, h, c, allum=(), ca=IVO): return ''.join(R(x+i*dx-w/2, y+j*dy, w, h, ca if (i, j) in allum else c) for i in range(nx) for j in range(ny))
def notre_dame(x, y, k, c, c2, c3):
    """La façade, reconnaissable en un coup d'œil : deux tours, la rose, la galerie, trois portails. Pied en (x, y), 100 de large par unité."""
    s = p('M-9 -300L0 -420L9 -300Z', c)+R(-62, -300, 124, 40, c)                       # la flèche derrière
    s += R(-100, -262, 200, 262, c)
    for sg in (-1, 1):
        X = sg*66; s += R(X-34, -372, 68, 120, c)+R(X-37, -378, 74, 9, c)+R(X-37, -266, 74, 7, c2)
        for dx in (-14, 14): s += p(f'M{X+dx-8} -272V-342Q{X+dx-8} -358 {X+dx} -362Q{X+dx+8} -358 {X+dx+8} -342V-272Z', c3)
        for dx in (-33, 27): s += R(X+dx, -372, 6, 372, c2)
    s += R(-100, -262, 200, 5, c2)+''.join(p(f'M{-94+i*11.05:.1f} -240V-250Q{-90+i*11.05:.1f} -258 {-86+i*11.05:.1f} -250V-240Z', c3) for i in range(18))
    s += el(0, -186, 34, 34, c2)+el(0, -186, 28, 28, c3)+''.join(p(f'M0 -186L{28*C(a-.13):.1f} {-186+28*S(a-.13):.1f}L{28*C(a+.13):.1f} {-186+28*S(a+.13):.1f}Z', c) for a in [PI*i/6 for i in range(12)])+el(0, -186, 7, 7, c2)
    for sg in (-1, 1): s += p(f'M{sg*66-17} -152V-196Q{sg*66-17} -216 {sg*66} -222Q{sg*66+17} -216 {sg*66+17} -196V-152Z', c3)+R(sg*66-1.5, -218, 3, 66, c)
    s += R(-100, -134, 200, 6, c2)+''.join(R(-97+i*9.4, -127, 5, 15, c3) for i in range(21))
    for X, w in ((-66, 21), (0, 24), (66, 21)): s += ''.join(p(f'M{X-w+d} 0V{-56+d*.4}Q{X-w+d} -88 {X} -{104-d*1.3:.0f}Q{X+w-d} -88 {X+w-d} {-56+d*.4}V0Z', cc) for d, cc in ((-3, c2), (3, c), (8, c3)))
    return g(f'translate({x:.1f} {y:.1f}) scale({k:.4f})', s)
def maison(x, y, w, h, c, toit, fen, gr=0, allum=(), larg=.34, ca=IVO, ny=None):
    """Une maison de Paris, de face : étages, toit haut, lucarnes, cheminées. (x, y) : pied, au milieu."""
    nx = max(2, round(w/62)); d = w/nx; ny = ny or max(2, int(h/92)); th = 62+18*_al(gr, 1); s = p(poly([(x-w/2, y-h), (x-w/2+w*.10, y-h-th), (x+w/2-w*.10, y-h-th), (x+w/2, y-h)]), toit)
    for sg in (-1, 1): s += R(x+sg*w*.36-10, y-h-th-30, 20, 60, toit)+R(x+sg*w*.36-13, y-h-th-34, 26, 7, toit)
    s += R(x-w/2, y-h, w, h+4, c)+R(x-w/2-4, y-h-5, w+8, 9, toit)
    s += ''.join(p(poly([(x-w/2+d*(i+.5)-13, y-h-6), (x-w/2+d*(i+.5)-13, y-h-34), (x-w/2+d*(i+.5), y-h-48), (x-w/2+d*(i+.5)+13, y-h-34), (x-w/2+d*(i+.5)+13, y-h-6)]), fen) for i in range(nx) if nx < 5 or i % 2)
    return s+fenetres(x-w/2+d/2, y-h+26, nx, ny, d, (h-10)/ny, d*larg*1.15, (h-10)/ny*.56, fen, allum, ca)


# ------------------------------------------------------------ têtes coiffées, de dos : une seule masse sombre qui descend jusqu'au bas du cadre
def tete(x, y, k, type_, c, lum):
    """type_ 0 tricorne, 1 feutre rond, 2 bonnet, 3 cheveux noués."""
    corps = 'M-60 2600V900C-60 200 -58 70 -50 46C-42 20 -22 8 -10 0V-14H10V0C22 8 42 20 50 46C58 70 60 200 60 2600H-60Z'
    T = ('M-37 -30Q-24 -40 -17 -42Q-12 -62 0 -62Q12 -62 17 -42Q24 -40 37 -30Q20 -22 0 -24Q-20 -22 -37 -30ZM-14 -30H14V-12Q0 0 -14 -12Z', 'M-34 -32Q-20 -40 -16 -42V-58Q0 -66 16 -58V-42Q20 -40 34 -32Q0 -22 -34 -32ZM-14 -30H14V-12Q0 0 -14 -12Z',
         'M-19 -20Q-24 -56 0 -60Q24 -56 19 -20Q10 -8 0 -8Q-10 -8 -19 -20Z', 'M-16 -18Q-20 -52 0 -54Q20 -52 16 -18Q8 -8 0 -6Q-8 -8 -16 -18Z')[type_]
    return g(f'translate({x:.1f} {y:.1f}) scale({k:.3f})', g('translate(-3 -3)', p(corps, lum)+p(T, lum))+p(corps, c)+p(T, c))
def foule(rangs, t, coul, coul2, lum, sg=0, trou=0., gr=5):
    """rangs : [(y, échelle, teinte 0-1)], du fond vers nous. trou : demi-largeur laissée libre au milieu du premier rang."""
    s = ''
    for j, (y, k, f) in enumerate(rangs):
        c = teinte(coul, coul2, f); l = teinte(lum, coul2, f*.55); n = int(1400/(78*k))+2
        for i in range(-n//2, n//2+1):
            x = AX+(i+(.5 if j % 2 else 0))*78*k+9*k*_al(gr+j, i); 
            if trou and abs(x-AX) < trou*(k/rangs[0][1])+44*k: continue
            s += tete(x, y+7*k*_al(gr+j+40, i)+2.2*k*S(1.7*t+3*_al(gr, i*7+j)), k*(1+.06*_al(gr+9, i+j)), (0, 1, 0, 2, 0, 3)[int(3+2.99*_al(gr+j+70, i))], c, l)
    return s

__all__ = [n for n in dir() if not n.startswith('__')]
