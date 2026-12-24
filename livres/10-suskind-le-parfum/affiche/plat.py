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


# ------------------------------------------------------------ le parfum : un voile de soie (choix de l'artiste, « A1 ») : des plis transparents qui se recouvrent, quelques fibres prises dedans
ROUGE = (CV, CA, '#e4404a')
def fum(P, w, t, col=ROUGE, n=9, op=1., tours=.85, gr=1, ep=2.4, vit=.9, gaze=0, bouts=(0., .05), a=10, tr=.80):
    """P : la ligne ; w : la demi-largeur (nombre ou tableau) ; col : clair, dense, fibre. n : nombre de fibres."""
    P = np.asarray(P, float)
    if len(P) < 5 or op < .01: return ''
    w = np.interp(np.linspace(0, 1, len(P)), np.linspace(0, 1, len(w)), w) if np.ndim(w) else np.full(len(P), float(w)); n = min(n, 9); col = (tuple(col)*3)[:3]
    P = onde(P, t, a, 5, 1.1, gr); m = len(P); T = np.gradient(P, axis=0); T /= np.maximum(np.hypot(*T.T), 1e-6)[:, None]; N = np.c_[-T[:, 1], T[:, 0]]; u = np.linspace(0, 1, m)
    env = np.minimum(bouts[0]+(1-bouts[0])*np.sin(np.clip(u/.4, 0, 1)*PI/2), bouts[1]+(1-bouts[1])*np.sin(np.clip((1-u)/.45, 0, 1)*PI/2))
    K = np.hypot(*np.gradient(T, axis=0).T)/np.maximum(np.hypot(*np.gradient(P, axis=0).T), 1e-6); K = np.convolve(np.pad(np.minimum(K, .2), 6, mode='edge'), np.hanning(15)[1:-1]/np.hanning(15)[1:-1].sum(), 'valid')
    W_ = np.minimum(w, .20*np.hypot(*np.diff(P, axis=0).T).sum())*env; W_ = W_/np.sqrt(1+(1.2*W_*K)**2); wm = float(np.max(w))
    pli = lambda f: W_*(.80*np.sin(PI*1.15*f+gr+2*PI*tours*u-vit*t)+.26*np.sin(2*PI*f+4*PI*tours*u-1.55*vit*t)); O = [P+N*pli(f)[:, None] for f in np.linspace(0, 1, 9)]; s = ''
    for i, j, c, o in ((0, 8, 0, .30), (0, 4, 0, .40), (4, 8, 1, .44), (1, 3, 0, .56), (5, 7, 0, .52), (3, 5, 1, .50)): s += p(poly(np.r_[O[i], O[j][::-1]]), col[c], op=o*tr*op)
    for k in range(n):
        f = (k+.5)/n+.03*_al(gr+20, k); e = .10*wm*_al(gr+21, k)*u**1.6*(1+.5*np.sin(5*u+k-1.2*t)); d, b = max(0, .10*_al(gr+22, k)), 1-.22*(.5+.5*_al(gr+23, k)); q = P+N*(pli(f)*1.04+e)[:, None]
        h = ep*(.55+.45*(.5+.5*_al(gr+24, k)))*np.sin(PI*np.clip((u-d)/(b-d), 0, 1))**.6/2+.05; n0, n1 = int(d*m), max(int(b*m), 4); s += p(poly(np.r_[(q+N*h[:, None])[n0:n1], (q-N*h[:, None])[n0:n1][::-1]]), col[k % 3], op=.85*op) if n1-n0 > 2 else ''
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


# ------------------------------------------------------------ le flacon rond : le même partout. Centre du ventre en (0, 0), rayon 100. Du verre épais : fond, parois, reflets, surface du liquide en ellipse
def flacon(plein=0., t=0, verre='#5a1a1c', trait=PEAU, liquide=CV, bouchon=True, op=1., cou=None, reflet=None, fort=1., det=1.):
    """verre : la teinte dans l'ombre ; trait : la lumière sur les arêtes. fort : intensité des reflets."""
    re = reflet or trait; som = teinte(verre, '#3a070c', .42); cl = teinte(verre, re, .30); mi = teinte(verre, re, .13); V = rond(0, 0, 100); co = 'M-27 -88Q-23 -104 -23 -118V-148H23V-118Q23 -104 27 -88Z'
    s = p(co, cou or cl, op=op)+el(0, 0, 100, 100, cl, op=op)+el(0, 0, 93, 93, verre, op=op)
    d = p('M-88 30A93 93 0 0 0 88 30Q60 86 0 88Q-60 86 -88 30Z', som, op=op)+p('M20 -91A93 93 0 0 1 40 84Q78 30 62 -26Q52 -66 20 -91Z', som, op=.75*op)+p('M-92 6A93 93 0 0 1 -30 -88Q-74 -52 -74 4Q-74 40 -58 68Q-88 44 -92 6Z', mi, op=op)
    if plein > .004:
        y = 84-160*plein; h = math.sqrt(max(4., 84**2-y*y)); e = min(13, h*.17)+1.2*S(3.1*t); x = np.linspace(-1, 1, 21); vg = lambda b: [(q*h, y+b*e*math.sqrt(max(0, 1-q*q))+2.2*S(4*q+3.2*t)) for q in x]; r84 = rond(0, 0, 84)
        d += clip(r84, p(poly(vg(1)+[(110, 110), (-110, 110)]), liquide)+p('M22 -84A84 84 0 0 1 34 78Q70 30 56 -20Q46 -60 22 -84Z', teinte(liquide, CN, .45), op=.8)+(p(f'M-60 {max(y+16, -50):.1f}Q-72 20 -52 52Q-34 66 -44 40Q-56 16 -46 {max(y+20, -40):.1f}Z', teinte(liquide, PEAU, .5), op=.75) if plein > .25 else '')+p('M-46 68Q0 92 46 68Q20 80 0 80Q-20 80 -46 68Z', teinte(liquide, PEAU, .4), op=.8))+p(poly(vg(1)+vg(-1)[::-1]), teinte(liquide, PEAU, .34))+p(poly(vg(1)+[(a, b-2.6) for a, b in vg(1)][::-1]), teinte(liquide, PEAU, .75))
    if det < 1: d = groupe(d, det)
    s += d+f'<path d="{V}" fill="none" stroke="{trait}" stroke-width="5"/>'
    s += p('M-72 -30A78 78 0 0 1 -30 -72L-24 -58Q-48 -44 -57 -22Z', re, op=fort)+p('M-52 -36L-36 -52L-32 -45L-46 -31Z', verre, op=.55*fort)+el(-73, -8, 6, 12, re, op=fort)+p('M64 46A78 78 0 0 1 30 72L27 65A70 70 0 0 0 57 42Z', re, op=.65*fort)
    s += p('M-27 -88Q-23 -104 -23 -118V-148', 'none', trait, 5)+p('M27 -88Q23 -104 23 -118V-148', 'none', trait, 5)+p('M-15 -146V-118Q-15 -106 -18 -96L-12 -94Q-8 -106 -8 -118V-146Z', re, op=.7*fort)+p('M-29 -93Q0 -82 29 -93L28 -86Q0 -75 -28 -86Z', trait, op=.85)
    s += p('M-33 -162Q0 -170 33 -162V-150Q0 -141 -33 -150Z', trait)+p('M-33 -150Q0 -141 33 -150V-154Q0 -146 -33 -154Z', teinte(trait, verre, .55))
    if bouchon: s += p('M-14 -166L-12 -180H12L14 -166Z', cl)+el(0, -200, 26, 25, verre)+p('M8 -224A26 25 0 0 1 12 -178Q26 -200 8 -224Z', som)+el(0, -200, 26, 25, 'none', trait, 4.5)+p('M-18 -206A20 19 0 0 1 -4 -219L-2 -213Q-11 -209 -13 -202Z', re, op=fort)
    return s


# ------------------------------------------------------------ architecture de face
def fenetres(x, y, nx, ny, dx, dy, w, h, c, allum=(), ca=IVO): return ''.join(R(x+i*dx-w/2, y+j*dy, w, h, ca if (i, j) in allum else c) for i in range(nx) for j in range(ny))
@lru_cache(12)
def _nd(c, c2, c3, cl):
    """c : pierre ; c2 : ombre et moulures ; c3 : les creux ; cl : la pierre au soleil."""
    og = lambda x, y, w, h, q: p(f'M{x-w} {y}V{y-h*.62:.1f}Q{x-w} {y-h*.9:.1f} {x} {y-h}Q{x+w} {y-h*.9:.1f} {x+w} {y-h*.62:.1f}V{y}Z', q)
    s = p('M-6 -300L0 -452L6 -300Z', c2)+''.join(p(f'M{-9+i*.9:.1f} {-318-i*17}L{-13+i*1.1:.1f} {-324-i*17}L{-7+i*.8:.1f} {-326-i*17}ZM{9-i*.9:.1f} {-318-i*17}L{13-i*1.1:.1f} {-324-i*17}L{7-i*.8:.1f} {-326-i*17}Z', c2) for i in range(6))+R(-14, -318, 28, 14, c2)
    s += pg((-58, -262), (-50, -304), (50, -304), (58, -262), c=c2)+''.join(R(-46+i*11.5, -302, 1.6, 40, c) for i in range(9))
    s += R(-100, -262, 200, 262, c)+R(-100, -262, 40, 262, cl)+R(-34, -262, 14, 262, cl, op=.6)
    for sg in (-1, 1):                                                         # les tours
        X = sg*66; s += R(X-34, -374, 68, 122, c)+R(X-34, -374, 24, 122, cl)
        for dx in (-34, -3, 28): s += R(X+dx, -380, 6, 380, c2)+pg((X+dx-1, -380), (X+dx+3, -392), (X+dx+7, -380), c=c2)
        s += R(X-38, -384, 76, 6, c2)+''.join(R(X-36+i*6.2, -391, 3.4, 8, c) for i in range(12))+R(X-37, -393, 74, 3, c2)
        for dx in (-15.5, 15.5):
            s += og(X+dx, -270, 12, 94, c2)+og(X+dx, -270, 9.4, 88, c3)+R(X+dx-.9, -350, 1.8, 80, c)+''.join(R(X+dx-9, -286-i*11, 18, 2.4, c2) for i in range(5))+el(X+dx, -340, 4, 4, c2)
        s += p(f'M{X+sg*36} -374l{sg*12} -3l{-sg*3} 5l{-sg*9} 3Z', c2)+p(f'M{X+sg*36} -262l{sg*11} -3l{-sg*3} 5l{-sg*8} 3Z', c2)
    s += R(-104, -266, 208, 5, c2)+''.join(og(-94+i*11.05, -242, 3.9, 16, c3)+R(-89.2+i*11.05, -258, 1.6, 17, cl) for i in range(18))+R(-102, -242, 204, 4, c2)      # la galerie à jour
    s += R(-33, -232, 66, 88, c2, op=.55)+el(0, -188, 36, 36, c2)+el(0, -188, 31, 31, c3)       # la rose
    s += ''.join(p(f'M{8*C(a):.1f} {-188+8*S(a):.1f}L{30*C(a-.035):.1f} {-188+30*S(a-.035):.1f}L{30*C(a+.035):.1f} {-188+30*S(a+.035):.1f}Z', cl) for a in [2*PI*i/24 for i in range(24)])+''.join(el(26*C(a), -188+26*S(a), 3.1, 3.1, c2) for a in [2*PI*(i+.5)/12 for i in range(12)])+el(0, -188, 18, 18, 'none', cl, 1.6)+el(0, -188, 7.5, 7.5, c2)+el(0, -188, 4, 4, cl)
    for sg in (-1, 1): X = sg*66; s += og(X, -150, 24, 78, c2)+og(X, -150, 21, 73, c)+''.join(og(X+dx, -150, 8.6, 56, c3)+R(X+dx-.7, -196, 1.4, 46, c2) for dx in (-10.5, 10.5))+el(X, -206, 5.4, 5.4, c3)
    s += R(-102, -146, 204, 5, c2)+R(-100, -141, 200, 25, c3)+''.join(p(f'M{-94+i*8.55:.1f} -117V-129Q{-94+i*8.55:.1f} -134 {-91.5+i*8.55:.1f} -135A2.4 2.6 0 1 1 {-90+i*8.55:.1f} -135Q{-87.6+i*8.55:.1f} -134 {-87.6+i*8.55:.1f} -129V-117Z', cl) for i in range(22))+''.join(R(-97.6+i*8.55, -141, 1.6, 25, c2) for i in range(24))+R(-102, -117, 204, 4, c2)      # les rois
    for X, w, h in ((-66, 23, 88), (0, 27, 100), (66, 23, 88)):                       # les portails
        for d, q in ((0, c2), (3, cl), (6, c2), (9, c), (12, c2)): s += og(X, 0, w-d, h-d*1.5, q)
        w2 = w-13.5; s += R(X-w2, -h*.52, 2*w2, h*.52, c3)+p(f'M{X-w2} {-h*.52:.1f}Q{X-w2} {-h*.72:.1f} {X} {-h*.80:.1f}Q{X+w2} {-h*.72:.1f} {X+w2} {-h*.52:.1f}Z', c)+''.join(el(X+i*3.6, -h*.57, 1.3, 2.6, c2) for i in (-1.4, -.5, .5, 1.4))+R(X-1.4, -h*.52, 2.8, h*.52, c2)+R(X-w2, -h*.52, 2*w2, 2.4, c2)
    return s+R(-108, -4, 216, 4, c2)
def notre_dame(x, y, k, c, c2, c3, cl=None):
    """La façade, reconnaissable en un coup d'œil. Pied en (x, y)."""
    return g(f'translate({x:.1f} {y:.1f}) scale({k:.4f})', _nd(c, c2, c3, cl or teinte(c, PEAU, .16)))
@lru_cache(400)
def _mais(w, h, c, toit, fen, gr, allum, larg, ca, ny):
    nx = max(2, round(w/62)); d = w/nx; ny = ny or max(2, int(h/92)); th = 70+22*_al(gr, 1); cl = teinte(c, PEAU, .13); om = teinte(c, NN, .30); tc = teinte(toit, PEAU, .12); s = ''
    for sg in (-1, 1): s += R(sg*w*.34-13, -h-th-32, 26, 70, toit)+R(sg*w*.34-13, -h-th-32, 8, 70, tc)+R(sg*w*.34-16, -h-th-36, 32, 7, toit)+''.join(R(sg*w*.34-11+i*9, -h-th-47, 6, 12, toit) for i in range(3))
    s += p(poly([(-w/2, -h), (-w/2+w*.09, -h-th), (w/2-w*.09, -h-th), (w/2, -h)]), toit)+''.join(R(-w/2+w*.09*(i/4)+4, -h-th*i/4-1.4, w-w*.18*(i/4)-8, 2.2, tc, op=.6) for i in (1, 2, 3))+R(-w/2+w*.09, -h-th-3, w-w*.18, 5, tc)
    s += R(-w/2, -h, w, h+4, c)+R(-w/2, -h, w*.16, h+4, cl)+R(w/2-w*.10, -h, w*.10, h+4, om, op=.6)+R(-w/2-5, -h-6, w+10, 9, toit)+R(-w/2-3, -h+3, w+6, 4, cl)
    for i in range(nx):
        if nx < 5 or i % 2: X = -w/2+d*(i+.5); s += p(poly([(X-15, -h-6), (X-15, -h-36), (X, -h-51), (X+15, -h-36), (X+15, -h-6)]), tc)+p(poly([(X-19, -h-34), (X, -h-55), (X+19, -h-34), (X+15, -h-33), (X, -h-49), (X-15, -h-33)]), toit)+R(X-9, -h-34, 18, 27, fen)+R(X-1, -h-34, 2, 27, tc)+R(X-9, -h-22, 18, 2, tc)
    H_ = (h-10)/ny; ww, wh = d*larg*1.15, H_*.56
    for j in range(ny):
        y = -h+24+j*H_; s += R(-w/2, y+wh+H_*.24, w, 2.6, cl, op=.8) if j < ny-1 else ''
        for i in range(nx):
            X = -w/2+d*(i+.5); a = (i, j) in allum; v = (gr*7+i*3+j*5) % 6; q = ca if a else fen
            if j == ny-1 and i == nx//2 and not a: s += p(f'M{X-ww*.62:.1f} 2V{-H_*.46:.1f}Q{X:.1f} {-H_*.74:.1f} {X+ww*.62:.1f} {-H_*.46:.1f}V2Z', om)+p(f'M{X-ww*.48:.1f} 2V{-H_*.44:.1f}Q{X:.1f} {-H_*.66:.1f} {X+ww*.48:.1f} {-H_*.44:.1f}V2Z', fen); continue
            s += R(X-ww/2-3, y-3, ww+6, wh+6, cl)+R(X-ww/2, y, ww, wh, q)+R(X-1, y, 2, wh, om)+R(X-ww/2, y+wh*.34, ww, 2, om)+R(X-ww/2, y+wh*.67, ww, 2, om)+R(X-ww/2-6, y+wh+2, ww+12, 4, om)
            if v in (0, 3): s += R(X-ww/2-ww*.46, y-1, ww*.40, wh+2, toit)+R(X+ww/2+ww*.06, y-1, ww*.40, wh+2, toit)
            elif v == 1 and j < ny-1: s += R(X-ww*.8, y+wh*.70, ww*1.6, 2.4, toit)+''.join(R(X-ww*.8+k*ww*.2, y+wh*.70, 1.6, wh*.36, toit) for k in range(9))
    return s
def maison(x, y, w, h, c, toit, fen, gr=0, allum=(), larg=.34, ca=IVO, ny=None):
    """Une maison de Paris, de face : corniches, volets, balcons, lucarnes, cheminées. (x, y) : pied, au milieu."""
    return g(f'translate({x:.1f} {y:.1f})', _mais(w, h, c, toit, fen, gr, tuple(allum), larg, ca, ny))
def lointain(y, c, c2, gr=1, k=1.):
    """La ville au loin, en une seule masse : toits, dômes, clochers. Symétrique, large de deux écrans."""
    r = random.Random(gr); s = ''; x = 0
    while x < 1100:
        w = r.uniform(46, 92)*k; h = r.uniform(50, 118)*k; s += pg((x-w/2, y+400), (x-w/2, y-h), (x-w/2+w*.14, y-h-26*k), (x+w/2-w*.14, y-h-26*k), (x+w/2, y-h), (x+w/2, y+400), c=c)+R(x+w*.14, y-h-44*k, 9*k, 30*k, c)+''.join(R(x-w*.28+i*w*.26, y-h+14*k+j*24*k, 7*k, 11*k, c2) for i in range(3) for j in range(3)); x += w*.92
    for x, h, ty in ((210*k, 250*k, 0), (420*k, 200*k, 1), (560*k, 285*k, 0), (760*k, 215*k, 1)):
        if ty: s += R(x-26*k, y-h, 52*k, 500, c)+p(f'M{x-32*k:.1f} {y-h:.1f}Q{x-32*k:.1f} {y-h-52*k:.1f} {x:.1f} {y-h-58*k:.1f}Q{x+32*k:.1f} {y-h-52*k:.1f} {x+32*k:.1f} {y-h:.1f}Z', c)+R(x-7*k, y-h-80*k, 14*k, 26*k, c)+pg((x-8*k, y-h-78*k), (x, y-h-104*k), (x+8*k, y-h-78*k), c=c)
        else: s += R(x-15*k, y-h+60*k, 30*k, 500, c)+pg((x-19*k, y-h+62*k), (x, y-h-50*k), (x+19*k, y-h+62*k), c=c)+R(x-4*k, y-h+84*k, 8*k, 22*k, c2)
    return g('translate(540 0)', s)+g('translate(540 0) scale(-1 1)', s)
def pontneuf(y, c, c2, c3, cl, n=5, w=250, h=150, x0=540):
    """Un pont de pierre, de face : arches, claveaux, piles rondes à demi-lunes, corniche à mascarons, parapet. y : le tablier."""
    s = ''
    for i in range(-(n//2), n//2+1):
        X = x0+i*w; R_ = w*.38; yb = y+h; s += p(f'M{X-w/2:.1f} {y}H{X+w/2+1:.1f}V{yb+8}H{X+R_:.1f}V{yb-h*.18:.1f}A{R_:.1f} {R_*.92:.1f} 0 0 0 {X-R_:.1f} {yb-h*.18:.1f}V{yb+8}H{X-w/2:.1f}Z', c)
        for k in range(13): a = PI*k/12; s += tr(f'M{X-R_*C(a):.1f} {yb-h*.18-R_*.92*S(a):.1f}L{X-R_*1.16*C(a):.1f} {yb-h*.18-R_*1.10*S(a):.1f}', c2, 2.4)
        s += p(f'M{X-R_:.1f} {yb+8}V{yb-h*.18:.1f}A{R_:.1f} {R_*.92:.1f} 0 0 1 {X+R_:.1f} {yb-h*.18:.1f}', 'none', cl, 4)
        XP = X+w/2; s += p(f'M{XP-w*.10:.1f} {yb+14}V{y+h*.36:.1f}Q{XP:.1f} {y+h*.24:.1f} {XP+w*.10:.1f} {y+h*.36:.1f}V{yb+14}Q{XP:.1f} {yb+26} {XP-w*.10:.1f} {yb+14}Z', c2)+p(f'M{XP-w*.10:.1f} {yb+14}V{y+h*.36:.1f}Q{XP-w*.06:.1f} {y+h*.30:.1f} {XP-w*.03:.1f} {y+h*.28:.1f}V{yb+20}Z', cl)+p(f'M{XP-w*.12:.1f} {y+4}V{y-16}H{XP+w*.12:.1f}V{y+4}Q{XP:.1f} {y+22} {XP-w*.12:.1f} {y+4}Z', c)
    a, b = x0-(n//2+.5)*w, x0+(n//2+.5)*w; s += R(a, y-14, b-a, 14, c)+R(a, y-18, b-a, 5, cl)+R(a, y+2, b-a, 4, c2); m = int((b-a)/22)
    return s+''.join(R(a+8+i*22, y+6, 8, 9, c2) for i in range(m))


# ------------------------------------------------------------ têtes coiffées, de dos : une seule masse sombre qui descend jusqu'au bas du cadre
TETES3 = ('M-38 -31Q-41 -45 -28 -45Q-20 -45 -16 -40Q-14 -55 0 -56Q14 -55 16 -40Q20 -45 28 -45Q41 -45 38 -31Q20 -21 0 -21Q-20 -21 -38 -31ZM-13 -26H13V-10Q0 0 -13 -10Z',
          'M-13 -30H13V-10Q0 0 -13 -10ZM-15 -34Q-17 -54 0 -56Q17 -54 15 -34Q12 -24 0 -24Q-12 -24 -15 -34ZM-4 -26H4L6 -2L0 8L-6 -2ZM0 -20L-13 -27L-11 -14ZM0 -20L13 -27L11 -14Z',
          'M-24 -26Q-32 -34 -27 -44Q-24 -62 0 -64Q24 -62 27 -44Q32 -34 24 -26Q28 -18 20 -13Q14 -8 9 -12Q4 -6 0 -10Q-4 -6 -9 -12Q-14 -8 -20 -13Q-28 -18 -24 -26Z',
          'M-19 -30Q-21 -54 0 -56Q21 -54 19 -30L30 -4L14 -8L0 6L-14 -8L-30 -4Z')
LUM3 = ('M-38 -31Q-41 -45 -28 -45Q-20 -45 -16 -40Q0 -35 16 -40Q20 -45 28 -45Q41 -45 38 -31Q36 -41 28 -41Q21 -41 17 -36Q0 -30 -17 -36Q-21 -41 -28 -41Q-36 -41 -38 -31Z', '', 'M-26 -31Q0 -23 26 -31L25 -26Q0 -18 -25 -26Z', '')
def tete(x, y, k, type_, c, lum):
    """De dos. type_ 0 tricorne bordé d'un galon, 1 perruque nouée, 2 bonnet à ruban, 3 fichu noué."""
    corps = 'M-60 2600V900C-60 200 -58 70 -50 46C-42 20 -22 8 -10 0V-14H10V0C22 8 42 20 50 46C58 70 60 200 60 2600H-60Z'; T = TETES3[type_]; bl = type_ in (1, 2); ct = teinte(c, lum, .42 if type_ == 2 else .26) if bl else c
    return g(f'translate({x:.1f} {y:.1f}) scale({k:.3f})', g('translate(-3 -3)', p(corps, lum)+p(T, lum))+p(corps, c)+p(T, ct)+(p(LUM3[type_], c if type_ == 2 else lum) if LUM3[type_] else ''))
def foule(rangs, t, coul, coul2, lum, sg=0, trou=0., gr=5):
    """rangs : [(y, échelle, teinte 0-1)], du fond vers nous. trou : demi-largeur laissée libre au milieu du premier rang."""
    s = ''
    for j, (y, k, f) in enumerate(rangs):
        c = teinte(coul, coul2, f); l = teinte(lum, coul2, f*.55); n = int(1400/(78*k))+2
        for i in range(-n//2, n//2+1):
            x = AX+(i+(.5 if j % 2 else 0))*78*k+9*k*_al(gr+j, i); 
            if trou and abs(x-AX) < trou*(k/rangs[0][1])+44*k: continue
            s += tete(x, y+7*k*_al(gr+j+40, i)+2.2*k*S(1.7*t+3*_al(gr, i*7+j)), k*(1+.06*_al(gr+9, i+j)), (0, 1, 2, 0, 3, 0)[int(3+2.99*_al(gr+j+70, i))], c, l)
    return s

__all__ = [n for n in dir() if not n.startswith('__')]
