import numpy as np
"""Les Cerfs-volants : palette et éléments à dessin unique. Un seul dessin par élément dans tout l'épisode."""
import math, random, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3]/'outils'))
from affiche import *

V, VP, VS, VN, VX = '#8fb81f', '#cad76b', '#285a11', '#11330b', '#0a1d08'     # vert anis, pâle, sapin, nuit, presque noir
A, AF, AC = '#8a4a1e', '#431f14', '#b8743c'                                    # auburn, foncé, clair
I, IO, N, J = '#f4eedd', '#d9cfae', '#171310', '#f5c518'                       # ivoire, ivoire à l'ombre, noir, jaune des étoiles
DN = '#0d0a08'
BL = '#e9d9a0'                                                                  # les cheveux de Lila

# Couches : une planche est un théâtre de papier. COU('nom') ouvre une couche ; dans un groupe, les marques tombent d'elles-mêmes.
_g, _clip, _image = g, clip, image
def COU(nom): return f'\x01{nom}\x02'
def plat(s): return re.sub('\x01.*?\x02', '', s) if '\x01' in s else s
def g(t, s, op=1): return _g(t, plat(s), op)
def clip(d, s): return _clip(d, plat(s))
def image(s, motifs=None): return _image(plat(s), motifs)
def couches(s):
    q = re.split('\x01(.*?)\x02', s); L = [('fond', q[0])] if q[0] else []; vus = {}
    for n, x in zip(q[1::2], q[2::2]):
        if not x: continue
        vus[n] = vus.get(n, 0)+1; L.append((n if vus[n] == 1 else f'{n}~{vus[n]}', x))
    return L
TEMPS = {'u': None, 'd': 1.}                                                    # secondes dans le plan ; None : image fixe
def tt(): return TEMPS['u'] or 0.
def K(a, b): return 1. if TEMPS['u'] is None else rampe(a, b, TEMPS['u'])        # une action, de a à b secondes ; achevée sur l'image fixe
def onde(w, ph=0., a=1.): return a*(math.sin(w*tt()+ph)-math.sin(ph)) if TEMPS['u'] is not None else 0.   # part de l'image fixe, sans à-coup

FINESSE = [1]                                                                   # 3 : courbes très fines, pour un corps vu de tout près
def poly3(P): return 'M'+'L'.join(f'{x:.3f} {y:.3f}' for x, y in P)+'Z'
def S(pts, c, op=1, n=8): return p(poly(lissage(pts, n)) if FINESSE[0] == 1 else poly3(lissage(pts, n*FINESSE[0])), c, op=op)
# ------------------------------------------------------------ des corps vivants : on déplace les points du dessin, jamais le dessin entier
_J = re.compile(r'<g transform="([^"]*)"|</g>|<path d="([^"]*)"|<ellipse cx="([^"]+)" cy="([^"]+)"')
def _mat(t):
    M = np.eye(3)
    for n, a in re.findall(r'(\w+)\(([^)]*)\)', t):
        v = [float(q) for q in re.split('[ ,]+', a.strip())]; Q = np.eye(3)
        if n == 'translate': Q[0, 2] = v[0]; Q[1, 2] = v[1] if len(v) > 1 else 0
        elif n == 'scale': Q[0, 0] = v[0]; Q[1, 1] = v[-1]
        else:
            c_, s_ = math.cos(math.radians(v[0])), math.sin(math.radians(v[0])); Q[:2, :2] = ((c_, -s_), (s_, c_))
            if len(v) > 1: T1, T2 = np.eye(3), np.eye(3); T1[:2, 2] = v[1:]; T2[:2, 2] = [-q for q in v[1:]]; Q = T1@Q@T2
        M = M@Q
    return M
def _plie(s, W):
    pile = [np.eye(3)]
    def pts(P):
        M = pile[-1]; a = np.asarray(P, float).reshape(-1, 2); q = a@M[:2, :2].T+M[:2, 2]; x, y = W(q[:, 0], q[:, 1]); return (np.stack([x, y], 1)-M[:2, 2])@np.linalg.inv(M[:2, :2]).T
    def f(m):
        if m[0] == '</g>': pile.pop(); return m[0]
        if m[0].startswith('<g'): pile.append(pile[-1]@_mat(m[1])); return m[0]
        if m[0].startswith('<ell'): (x, y), = pts([[m[3], m[4]]]); return f'<ellipse cx="{x:.3f}" cy="{y:.3f}"'
        o, P, cur = [], [], (0., 0.)                                             # les commandes absolues ; les relatives suivent leur départ
        for c_, a in re.findall(r'([A-Za-z])([^A-Za-z]*)', m[2]):
            v = [float(q) for q in re.findall(r'-?[\d.]+', a)]
            if c_ == 'V': c_, v = 'L', [cur[0], v[0]]
            elif c_ == 'H': c_, v = 'L', [v[0], cur[1]]
            if c_ in 'MLQCT': o.append((c_, len(P)//2, len(v)//2)); P += v; cur = (v[-2], v[-1])
            else: o.append((c_+a, 0, 0))
        if not P: return m[0]
        q = pts(P); return '<path d="'+''.join(c_+' '.join(f'{x:.3f} {y:.3f}' for x, y in q[i:i+n]) if n else c_ for c_, i, n in o)+'"'
    return _J.sub(f, s)
def _sm(u, a, b): f = np.clip((u-a)/(b-a), 0, 1); return f*f*(3-2*f)
def vivre(s, ph=0., a=2.2, H=138., assis=0, m=0., pas=0.):
    """Un corps debout, de dos, qui respire : le poids passe d'une jambe à l'autre, la poitrine se soulève, la tête suit avec retard.
    m : il marche (0 à 1) ; pas : où il en est de son pas, en radians. Repère du dessin : sol entre les pieds, H de haut."""
    t = TEMPS.get('t')
    if t is None: return s
    w, b, e = math.sin(.95*t+ph), .5+.5*math.sin(1.9*t+1.3*ph), H/138; th = math.radians(a*(2.6*math.sin(.62*t+2.1*ph)+1.6*math.sin(1.43*t+ph))); sp = math.sin(pas)
    def W(x, y):
        x, y = x/e, y/e; u = -y/138; X, Y = x.copy(), y.copy()
        X += a*w*np.interp(u, *(([0, .4, .6, .8, 1.02], [0, 0, .5, 1.1, 1.7]) if assis else ([0, .22, .45, .62, .8, 1.02], [0, .9, 2.2, 1.6, .7, 1.4])))
        Y -= a*1.1*b*_sm(u, .5, .8); X += x*.022*a*b*_sm(u, .5, .66)*(1-_sm(u, .8, .86)); Y += a*.035*w*x*_sm(u, .55, .78)*(1-_sm(u, .83, .88))
        if m:
            z = np.tanh(x/1.5); L = np.maximum(0, sp*z); j = 1-_sm(u, .38, .5)
            Y -= m*.17*L*j*(np.maximum(y, -62)+62)
            X -= m*z*1.4*L*j*(1-u/.5); X += m*2.3*(-sp)*np.interp(u, [0, .45, .8, 1.02], [0, 1, .55, .8]); Y -= m*1.7*abs(math.cos(pas))*_sm(u, .1, .45)
            Y += m*.05*sp*x*_sm(u, .55, .78)*(1-_sm(u, .83, .88)); br = _sm(np.abs(x), 10.5, 14)*_sm(u, .36, .46)*(1-_sm(u, .6, .78)); Y += m*3.2*sp*z*br; X += m*z*1.*br
        q = _sm(u, .80, .87); nx, ny = a*w*(1.1 if assis else .9), -114.; dx, dy = X-nx, Y-ny; c_, s_ = math.cos(th), math.sin(th)
        X = X+q*(dx*c_-dy*s_-dx+a*.8*math.sin(.5*t+ph)); Y = Y+q*(dx*s_+dy*c_-dy)
        return X*e, Y*e
    return _plie(s, W)
def marche(s, m, H=138., v=6.4, ph=0.):
    """Un vrai pas, vu de dos : un pied se lève, le poids passe sur l'autre, les épaules répondent."""
    return s if m <= .004 or TEMPS.get('t') is None else vivre(s, 0, 0, H, 0, m, v*TEMPS['t']+ph)
def D(pts, c, op=1): return p(poly(pts), c, op=op)
def sym(d): return list(d)+[(-x, *r) for x, *r in d[::-1]]                      # demi-contour droit, de haut en bas
def au(x, y, k, s, r=0, sx=1): return g(f'translate({x:.1f} {y:.1f}) rotate({r:.3f}) scale({k*sx:.4f} {k:.4f})', s)
def brut(pts, a=3, pas=60, graine=1):
    """Un bord droit devient un bord de papier découpé à la main."""
    R = random.Random(graine); o = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]+pts[:1]):
        m = max(1, int(math.hypot(x1-x0, y1-y0)/pas))
        for i in range(m): o.append((mix(x0, x1, i/m)+(R.uniform(-a, a) if i else 0), mix(y0, y1, i/m)+(R.uniform(-a, a) if i else 0)))
    return o
def bloc(x, y, w, h, c, op=1, a=2.5, s=1): return D(brut([(x, y), (x+w, y), (x+w, y+h), (x, y+h)], a, 70, s+int(x+y)), c, op)

# ------------------------------------------------------------ ciel, terre, arbres
def nuage(x, y, w, c, op=1):
    h = w*.075; x += 7*tt(); return S([(x-w/2, y+h*.3), (x-w*.3, y-h*.35), (x-w*.05, y-h*.2), (x+w*.18, y-h*.8), (x+w*.34, y-h*.15), (x+w/2, y+h*.1), (x+w*.2, y+h*.5), (x-w*.2, y+h*.45)], c, op)
def terre(y, c, creux=30, graine=1, bas=1400):
    R = random.Random(graine); P = [(x, y+creux*math.sin(x/260+graine*1.7)+R.uniform(-4, 4)) for x in range(-20, 1121, 60)]
    return D([(u, v) for u, v in lissage(P+[(1110, bas, 1), (-20, bas, 1)], 5)], c)
def herbe(y0, y1, c, n=60, graine=1, h=26):
    R = random.Random(graine); s = ''
    for _ in range(n):
        x, y = R.uniform(-10, 1090), R.uniform(y0, y1); k = h*(.4+.9*(y-y0)/max(1, y1-y0)); s += f'M{x:.0f} {y:.0f}q{R.uniform(-3, 3):.0f} {-k*.6:.0f} {R.uniform(-.4, .5)*k+onde(1.7, x*.013, k*.10):.1f} {-k:.0f}'
    return tr(s, c, 5)
def feuillage(x, y, r, c, graine=1, k=.8):
    R = random.Random(graine); m = 13
    return S([(x+r*(1+R.uniform(-.13, .13))*math.cos(2*math.pi*i/m), y+k*r*(1+R.uniform(-.15, .15))*math.sin(2*math.pi*i/m)) for i in range(m)], c)
def arbre(x, y, h, c, graine=1, tronc=None):
    R = random.Random(graine); s = D([(x-h*.025, y), (x-h*.014, y-h*.5), (x+h*.014, y-h*.5), (x+h*.03, y)], tronc or c)
    return s+''.join(feuillage(x+R.uniform(-.14, .14)*h, y-h*(.5+.13*i), h*(.23-.035*i), c, graine*7+i) for i in range(4))
def tronc(x, y, w, c, penche=0, graine=1):
    R = random.Random(graine); j = lambda: R.uniform(-.06, .06)*w
    return S([(x-w*.95, y+8, 1), (x-w*.56, y-w*.7), (x-w*.45+j(), y-420), (x-w*.4+penche*.6+j(), y-900), (x-w*.38+penche, -30, 1), (x+w*.38+penche, -30, 1), (x+w*.42+penche*.6+j(), y-900), (x+w*.47+j(), y-420), (x+w*.6, y-w*.7), (x+w*1.05, y+8, 1)], c)
def rai(x0, y0, x1, y1, w0, w1, c=I, op=.16): return D([(x0-w0, y0), (x0+w0, y0), (x1+w1, y1), (x1-w1, y1)], c, op)

# ------------------------------------------------------------ le village de Cléry
def maison(x, y, w, h, mur, toit, volets=None, lum=None, pente=.62, graine=1):
    R = random.Random(graine); s = bloc(x, y-h, w, h+6, mur, s=graine)
    s += D([(x-w*.05, y-h+4), (x+w*.13, y-h-w*pente*.62), (x+w*.87, y-h-w*pente*.62), (x+w*1.05, y-h+4)], toit)
    s += bloc(x+w*(.2 if graine % 2 else .68), y-h-w*pente*.62-w*.13, w*.1, w*.2, toit, s=graine)
    if volets:
        nb = max(1, int(w/72)); fw = w/nb*.36
        for e in range(max(1, int(h/125))):
            for i in range(nb):
                fx, fy = x+w*(i+.5)/nb-fw/2, y-h+26+e*118
                if fy+66 > y-14: continue
                s += bloc(fx-fw*.42, fy-3, fw*1.84, 66, volets, a=1)+bloc(fx, fy, fw, 60, lum if lum and R.random() < .35 else N, a=1)+bloc(fx+fw/2-1.5, fy, 3, 60, volets, a=0)
    return s
def clocher(x, y, h, mur, toit):
    w = h*.2; return bloc(x-w/2, y-h*.62, w, h*.62+6, mur)+D([(x-w*.62, y-h*.6), (x-w*.16, y-h*.78), (x, y-h*1.12), (x+w*.16, y-h*.78), (x+w*.62, y-h*.6)], toit)+tr(f'M{x} {y-h*1.1}v{-h*.07}M{x-h*.02} {y-h*1.14}h{h*.04}', toit, 5)+S([(x-w*.16, y-h*.36, 1), (x-w*.16, y-h*.48), (x, y-h*.53), (x+w*.16, y-h*.48), (x+w*.16, y-h*.36, 1)], N)
def village(y, k, mur, toit, volets=None, lum=None, x0=540):
    M = [(-520, 170, 92), (-330, 130, 120), (-185, 120, 84), (110, 150, 104), (285, 120, 134), (420, 190, 96)]
    return clocher(x0-10*k, y, 330*k, mur, toit)+''.join(maison(x0+a*k, y, w*k, h*k, mur, toit, volets, lum, graine=i+2) for i, (a, w, h) in enumerate(M))

# ------------------------------------------------------------ les personnages, toujours de dos, repère : sol entre les pieds, 138 de haut
def cheveux(k=0., long=1., c=BL):
    """Lila : cheveux mi-courts, souples, qui s'arrêtent aux épaules et couvrent la nuque. k : le vent les pousse d'un côté."""
    q = '#120c08' if c == BL else c; v = lambda x, y: (x+k*13*max(0, (y+128)/24)**1.4, y-abs(k)*3*max(0, (y+122)/18))
    P = [v(*a[:2])+tuple(a[2:]) for a in ((0.6, -141.6), (6.6, -140), (11, -134), (12.4, -126), (12.8, -117), (15.4, -108), (17.6, -104.6, 1), (11.6, -102.6), (5, -103.8), (0, -102.8), (-5, -103.8), (-11, -102.8), (-15.6, -105.4, 1), (-13.2, -110), (-12.6, -118), (-12, -127), (-10.4, -134.6), (-6, -140))]
    return (g('translate(1.3 -.7)', S(P, I)) if c == BL else '')+S(P, q)
def elle_chaise(elle=1):
    """La chaise, et Lila assise dessus, de dos : le dossier passe devant son dos, sa robe déborde de l'assise, ses pieds sont dessous."""
    P1, P2, P3 = '#5a2c14', A, AC
    s = S([(-14.5, -48, 1), (-11.5, -48, 1), (-12, -14, 1), (-14.4, -14, 1)], AF)+S([(14.5, -48, 1), (11.5, -48, 1), (12, -14, 1), (14.4, -14, 1)], AF)+tr('M-13 -24H13', AF, 2.2)
    if elle: s += S([(-8, -46, 1), (-2.4, -46, 1), (-3.4, -28), (-4, -17, 1), (-7, -17, 1), (-7.8, -28)], '#2a160c')+S([(8, -46, 1), (2.4, -46, 1), (3.4, -28), (4, -17, 1), (7, -17, 1), (7.8, -28)], '#2a160c')+S([(-8.2, -18.6), (-3, -18.6), (-2.6, -14), (-8.8, -14)], DN)+S([(8.2, -18.6), (3, -18.6), (2.6, -14), (8.8, -14)], DN)
    s += S([(-16, -55, 1), (16, -55, 1), (19.6, -47, 1), (-19.6, -46, 1)], BL)+''.join(tr(f'M{-16+i*4} -55L{-19.6+i*4.9} -47', '#c9a04a', .7) for i in range(1, 8))+S([(-20.4, -47.4, 1), (20.4, -47.4, 1), (20, -41, 1), (-20, -41, 1)], P2)+tr('M-20 -47H20', P3, 1.2)
    if elle:
        s += S([(-9, -72), (-17, -66), (-24.6, -57), (-27.6, -47), (-25, -40), (-20.6, -46), (-10, -49.6), (0, -50.4), (10, -49.6), (20.6, -46), (25, -40), (27.6, -47), (24.6, -57), (17, -66), (9, -72)], I)+S([(3, -72), (9, -72), (17, -66), (24.6, -57), (27.6, -47), (25, -40), (20.6, -46), (10, -49.6), (13, -58)], IO)+tr('M-7 -66Q-16 -60 -21 -49M-3 -64Q-8 -58 -9 -52M4 -66Q9 -60 10 -52', '#b9ad84', .9)
        socle, s = s, ''
        for z in (-1, 1): s += S([(z*10, -104), (z*15, -101), (z*19, -88), (z*18.6, -75), (z*13, -64), (z*9.6, -66), (z*13.2, -77), (z*12.6, -88), (z*9, -96)], DN)
        s += S([(0, -106), (7, -106.6), (13, -103.4), (13.6, -97), (10.6, -86), (9.4, -74, 1), (-9.4, -74, 1), (-10.6, -86), (-13.6, -97), (-13, -103.4), (-7, -106.6)], I)+S([(5, -106.4), (13, -103.4), (13.6, -97), (10.6, -86), (9.4, -74, 1), (3, -74, 1), (5.4, -90)], IO)
        s += S([(-3.6, -103, 1), (-3.4, -114, 1), (3.4, -114, 1), (3.6, -103, 1)], DN)+S([(-8.4, -122), (-10.4, -121), (-9.8, -115.6), (-7.8, -115)], DN)+S([(8.4, -122), (10.4, -121), (9.8, -115.6), (7.8, -115)], DN)+S([(0, -133), (6.2, -131), (8.8, -124), (7.6, -115), (3.6, -109.4), (-3.6, -109.4), (-7.6, -115), (-8.8, -124), (-6.2, -131)], '#cf9f63')+S([(-7.6, -115), (-3.6, -109.4), (3.6, -109.4), (7.6, -115), (4, -112.6), (-4, -112.6)], '#8a5a2a')+tr('M-1 -133Q7 -131.6 8.6 -124Q8.8 -118.6 7 -114.6', I, 1.3); s = socle+vivre(s, 1.1, 1.0, 133, 1)
    for y, h in ((-93, 7.6), (-77, 6)): s += S([(-18, y, 1), (-9, y-1.8), (0, y-2.4), (9, y-1.8), (18, y, 1), (17.6, y+h, 1), (9, y+h-1.4), (0, y+h-2), (-9, y+h-1.4), (-17.6, y+h, 1)], P2)+tr(f'M-17.6 {y+.2}Q0 {y-4.6} 17.6 {y+.2}', P3, 1.2)
    for z in (-1, 1): s += S([(z*16, -98), (z*18, -101), (z*20.6, -98), (z*21.6, -50), (z*23.4, 0, 1), (z*18.6, 0, 1), (z*17.2, -50)], P1)+tr(f'M{z*19.8} -96L{z*20.8} -50L{z*22.4} -2', P3 if z > 0 else P2, 1.2)
    return s+tr('M-19 -19H19', P1, 2.6)
def lila(vent=0., rasee=0, robe=I, ombre=IO, peau=AC, assise=0, jambe=AF):
    s = ''
    if not assise:
        s += S([(-6.8, -40, 1), (-1.6, -40, 1), (-2.2, -22), (-2.8, -4, 1), (-5.8, -4, 1), (-7.4, -22)], peau)+S([(6.8, -40, 1), (1.6, -40, 1), (2.2, -22), (2.8, -4, 1), (5.8, -4, 1), (7.4, -22)], peau)
        s += S([(-8, -6, 1), (-2, -6, 1), (-2, 0, 1), (-9, 0, 1)], jambe)+S([(8, -6, 1), (2, -6, 1), (2, 0, 1), (9, 0, 1)], jambe)
    # bras le long du corps, repliés vers l'avant
    for z in (1, -1): s += S([(z*7, -110), (z*11.4, -108), (z*13.6, -100), (z*14.4, -86), (z*15.4, -72), (z*14.8, -60), (z*13, -55), (z*11.6, -59), (z*12, -71), (z*10.4, -85), (z*8, -98)], peau)
    s += S([(0, -110.4), (5, -112), (10.8, -109.4), (12.2, -103), (9.4, -92), (7.4, -82), (10.4, -70), (13.4, -54), (16+vent*2, -33, 1), (8, -31), (-1, -32.6), (-9, -31), (-16+vent*2, -33, 1), (-13.4, -54), (-10.4, -70), (-7.4, -82), (-9.4, -92), (-12.2, -103), (-10.8, -109.4), (-5, -112)], robe)
    s += S([(1, -82), (7.4, -82), (10.4, -70), (13.4, -54), (16+vent*2, -33, 1), (8, -31), (5, -50)], ombre)+S([(-7.5, -83.4, 1), (7.5, -83.4, 1), (7.8, -80, 1), (-7.8, -80, 1)], A)
    s += S([(-4.4, -108.6, 1), (-2.9, -114), (-2.8, -121, 1), (2.8, -121, 1), (2.9, -114), (4.4, -108.6, 1)], peau)
    s += S([(0, -138.5), (6, -136.6), (8.6, -130), (8, -122), (4.4, -116), (-4.4, -116), (-8, -122), (-8.6, -130), (-6, -136.6)], peau)
    s += S([(-8.6, -128), (-10.4, -127), (-9.8, -122), (-8, -121.5)], peau)+S([(8.6, -128), (10.4, -127), (9.8, -122), (8, -121.5)], peau)
    if rasee: s += S([(0, -139), (6.2, -137), (8.7, -130.5), (7.6, -124), (3.4, -120.6), (-3.4, -120.6), (-7.6, -124), (-8.7, -130.5), (-6.2, -137)], '#cf9f63')
    else: s += cheveux(vent)
    return s
def ludo(chemise=I, ombre=IO, pant=N, peau=AC, chev=AF, bretelle=A, bras=(1, -1)):
    s = S([(-10, -62, 1), (0, -62, 1), (-1, -30), (-1.6, -4, 1), (-8.4, -4, 1), (-10, -30)], pant)+S([(10, -62, 1), (0, -62, 1), (1, -30), (1.6, -4, 1), (8.4, -4, 1), (10, -30)], pant)
    s += S([(-9.6, -6, 1), (-1.4, -6, 1), (-1.4, 0, 1), (-10.6, 0, 1)], AF)+S([(9.6, -6, 1), (1.4, -6, 1), (1.4, 0, 1), (10.6, 0, 1)], AF)
    for z in bras: s += S([(z*10, -112), (z*17, -107), (z*20, -90), (z*18.6, -72), (z*12.5, -66), (z*10.5, -72), (z*13, -86), (z*10, -98)], ombre if z > 0 else chemise)
    s += S([(0, -113), (7, -114.5), (15.5, -110), (16, -100), (12.6, -80), (11.4, -60, 1), (-11.4, -60, 1), (-12.6, -80), (-16, -100), (-15.5, -110), (-7, -114.5)], chemise)
    s += S([(4, -113), (15.5, -110), (16, -100), (12.6, -80), (11.4, -60, 1), (5, -60, 1), (6.6, -84)], ombre)
    s += tr('M-8.4 -112.6L0 -86L8.4 -112.6M0 -86V-62', bretelle, 2.6)
    s += S([(-3.8, -110, 1), (-3.6, -121, 1), (3.6, -121, 1), (3.8, -110, 1)], peau)+S([(-8.2, -128), (-10.4, -127), (-9.6, -121.4), (-7.6, -121)], peau)+S([(8.2, -128), (10.4, -127), (9.6, -121.4), (7.6, -121)], peau)
    return s+S([(0, -140), (5, -139), (8.6, -134.6), (9, -127), (7, -119.6), (3, -116.6), (-3, -116.6), (-7, -119.6), (-9, -127), (-8.8, -134), (-5, -139.4)], chev)
def bras_plie(epaule, main, l1=22., l2=20., sens=1, c=DN, k=1., paume=1):
    """Un vrai bras : épaule, coude, poignet, main. Les longueurs ne changent jamais ; si la main est trop loin, le bras se tend et s'arrête là."""
    from scene import membre
    from corps import pli
    dx, dy = main[0]-epaule[0], main[1]-epaule[1]; q = math.hypot(dx, dy) or 1; m = min(q, (l1+l2)*.985); main = (epaule[0]+dx/q*m, epaule[1]+dy/q*m); co = pli(epaule, main, l1, l2, sens); a = math.atan2(main[1]-co[1], main[0]-co[0])
    return membre([epaule, co, main], (5.2*k, 4.2*k, 3.1*k), c)+(g(f'translate({main[0]+3.4*k*math.cos(a):.2f} {main[1]+3.4*k*math.sin(a):.2f}) rotate({math.degrees(a):.1f})', el(0, 0, 5.2*k, 3.5*k, c)) if paume else '')
def enfant(c=N):
    """Ludo à dix ans : casquette, chemise bouffante, culottes courtes, jambes maigres."""
    s = S([(-8.4, -26, 1), (-3.4, -26, 1), (-3.8, -3, 1), (-7.4, -3, 1)], c)+S([(8.4, -26, 1), (3.4, -26, 1), (3.8, -3, 1), (7.4, -3, 1)], c)+S([(-9.6, -5, 1), (-3, -5, 1), (-3, 0, 1), (-10.6, 0, 1)], c)+S([(9.6, -5, 1), (3, -5, 1), (3, 0, 1), (10.6, 0, 1)], c)
    s += S([(-9.4, -50, 1), (9.4, -50, 1), (11.4, -23, 1), (1.6, -23, 1), (0, -36, 1), (-1.6, -23, 1), (-11.4, -23, 1)], c)
    for z in (1, -1): s += S([(z*7, -76), (z*12.6, -72), (z*16.4, -58), (z*15, -45), (z*11, -44), (z*11.4, -56), (z*8, -64)], c)
    s += S([(0, -77), (8, -76), (11, -68), (9.6, -48, 1), (-9.6, -48, 1), (-11, -68), (-8, -76)], c)+S([(-3, -74, 1), (-3, -82, 1), (3, -82, 1), (3, -74, 1)], c)
    return s+S([(0, -101), (7.4, -98), (9, -89), (6.4, -81.6), (0, -79), (-6.4, -81.6), (-9, -89), (-7.4, -98)], c)+S([(-10.4, -91.6), (-11.4, -98.4), (-4, -104), (5, -104), (12, -98), (10.6, -91.6), (0, -90)], c)
def fillette(c=N, robe=None, chev=BL, vent=0):
    s = S([(-6, -30, 1), (-1.4, -30, 1), (-2, 0, 1), (-7, 0, 1)], c)+S([(6, -30, 1), (1.4, -30, 1), (2, 0, 1), (7, 0, 1)], c)
    s += S([(0, -80), (10, -77), (13, -66), (10, -56), (19, -26, 1), (0, -23), (-19, -26, 1), (-10, -56), (-13, -66), (-10, -77)], robe or c)
    return s+(g('translate(0 14.6) scale(.84 .82)', cheveux(c=chev)) if chev != 'none' else '')
def facteur(veste=VS, ombre=VN, peau=AC):
    """Ambroise : large d'épaules, képi, sacoche en bandoulière."""
    s = S([(-12, -60, 1), (0, -60, 1), (-1.4, -4, 1), (-10, -4, 1)], N)+S([(12, -60, 1), (0, -60, 1), (1.4, -4, 1), (10, -4, 1)], N)+S([(-11, -6, 1), (-1, -6, 1), (-1, 0, 1), (-12, 0, 1)], AF)+S([(11, -6, 1), (1, -6, 1), (1, 0, 1), (12, 0, 1)], AF)
    for z in (1, -1): s += S([(z*12, -112), (z*20, -106), (z*23.4, -88), (z*21.6, -68), (z*15, -63), (z*13, -70), (z*15.6, -86), (z*12, -98)], ombre if z > 0 else veste)
    s += S([(0, -113), (8, -115), (18, -110), (19, -98), (16, -74), (17, -50, 1), (-17, -50, 1), (-16, -74), (-19, -98), (-18, -110), (-8, -115)], veste)+S([(5, -114), (18, -110), (19, -98), (16, -74), (17, -50, 1), (8, -50, 1), (9, -84)], ombre)
    s += tr('M-12 -112L14 -68', AC, 3.4)+S([(8, -74, 1), (25, -72, 1), (26, -52), (9, -50)], A)+S([(8, -74, 1), (25, -72, 1), (24, -62), (17, -58.6), (9, -62)], AC)
    s += S([(-4.6, -110, 1), (-4.4, -121, 1), (4.4, -121, 1), (4.6, -110, 1)], peau)+S([(0, -134), (8.6, -131), (9.4, -124), (7, -117.6), (-7, -117.6), (-9.4, -124), (-8.6, -131)], IO)
    return s+S([(-10, -128, 1), (-10.6, -141, 1), (0, -143), (10.6, -141, 1), (10, -128, 1), (0, -126.4)], ombre)+S([(-10, -132, 1), (0, -130.4), (10, -132, 1), (10, -127.6, 1), (0, -126), (-10, -127.6, 1)], AC)

# ------------------------------------------------------------ la foule du village, vue de dos : une masse qui descend jusqu'en bas
def tete(k, c, l):
    """k : béret, foulard, feutre, casquette, chignon, crâne. l : le côté pris par la lumière."""
    cou = S([(-15, 40, 1), (-13, 8, 1), (13, 8, 1), (15, 40, 1)], c)
    t = S([(0, -36), (17, -30), (23, -8), (18, 14), (0, 23), (-18, 14), (-23, -8), (-17, -30)], c)
    o = {'beret': S([(-27, -14), (-33, -27), (-10, -41), (18, -41), (35, -26), (28, -13), (0, -9)], l)+tr('M2 -40v-7', l, 4),
         'foulard': S([(0, -41), (20, -34), (27, -8), (22, 16), (9, 27), (0, 44), (-9, 27), (-22, 16), (-27, -8), (-20, -34)], l)+tr('M-22 14Q0 26 22 14', c, 4),
         'feutre': S([(-18, -16, 1), (-20, -44), (-7, -52), (0, -47), (7, -52), (20, -44), (18, -16, 1)], l)+S([(-40, -15), (-20, -22), (20, -22), (40, -15), (20, -8), (-20, -8)], l)+D([(-18.6, -26), (18.6, -26), (18, -17), (-18, -17)], c),
         'casquette': S([(-25, -10), (-28, -30), (-9, -44), (13, -43), (29, -29), (25, -10), (0, -6)], l),
         'chignon': S([(0, -40), (19, -33), (25, -8), (19, 10), (0, 14), (-19, 10), (-25, -8), (-19, -33)], l)+S([(-12, 2), (0, -8), (12, 2), (10, 17), (0, 22), (-10, 17)], c),
         'nu': S([(0, -39), (18, -32), (23.6, -10), (17, 6), (0, 9), (-17, 6), (-23.6, -10), (-18, -32)], l)}[k]
    return cou+t+o
TYPES = ['beret', 'foulard', 'feutre', 'chignon', 'casquette', 'nu', 'beret', 'foulard', 'feutre']
def rang(y, k, n, c, l, graine=1, t=0., trou=None, baisse=0):
    """Un rang de villageois. trou : (x0, x1) laissé libre ; baisse : têtes baissées."""
    R = random.Random(graine); o = [(i+.5)/n for i in range(n)]; hb = y+96*k
    s = ''.join(bloc(a, hb, b-a, 1400-hb, c, a=0) for a, b in (((-20, trou[0]-70*k), (trou[1]+70*k, 1100)) if trou else ((-20, 1100),)))
    for i, u in enumerate(o):
        x = -40+1160*u+R.uniform(-16, 16)*k; dy = R.uniform(-16, 14)*k; ty = TYPES[(i*2+graine) % len(TYPES)]; b = 2.2*math.sin(t*1.7+i*1.9+graine)*k
        if trou and trou[0] < x < trou[1]: continue
        corps = S([(-15, 30), (15, 30), (50, 46), (66, 78), (72, 130, 1), (74, 900, 1), (-74, 900, 1), (-72, 130, 1), (-66, 78), (-50, 46)], c)
        s += au(x+b, y+dy, k, corps+g(f'translate(0 {13*baisse}) rotate({(R.uniform(-5, 5)):.1f})', tete(ty, c, l)))
    return s

# ------------------------------------------------------------ les cerfs-volants des Fleury
def losange(c1, c2, os=N, h=100): return D([(0, -h), (h*.72, -h*.18), (0, h), (-h*.72, -h*.18)], c1)+D([(0, -h), (h*.72, -h*.18), (0, h)], c2)+tr(f'M0 {-h}V{h}M{-h*.72} {-h*.18}H{h*.72}', os, 4)
def queue(n, c, t=0., l=52, amp=22, y0=100, c2=None):
    P = [(amp*math.sin(i*.85-t*2.4)*min(1, i/2), y0+i*l) for i in range(n+1)]; s = 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in lissage(P, 6)[:-6*1-6]); s = tr(s, c, 4)
    for i in range(1, n): x, y = P[i]; s += D([(x, y), (x-19, y-10), (x-17, y+11)], c2 if c2 and i % 2 else c)+D([(x, y), (x+19, y-10), (x+17, y+11)], c2 if c2 and i % 2 else c)
    return s
def etoile(c=J, r=100, cadre=N):
    """L'étoile de David : deux triangles, tendus sur leurs baguettes."""
    T = lambda s: [(r*math.sin(2*math.pi*i/3+s), -r*math.cos(2*math.pi*i/3+s)) for i in range(3)]
    return D(T(0), c)+D(T(math.pi), c)+tr('M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in T(0))+'Z', cadre, 4)+tr('M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in T(math.pi))+'Z', cadre, 4)
def oiseau(c1=V, c2=VP, os=N, t=0.):
    b = 9*math.sin(t*2.1); s = ''
    for z in (1, -1): s += S([(0, -26, 1), (z*62, -66-b), (z*128, -52-b, 1), (z*104, -20-b*.6), (z*76, -26, 1), (z*62, 4), (z*36, -4, 1), (z*16, 30), (0, 34, 1)], c1 if z < 0 else c2)+tr(f'M0 -18Q{z*60} {-46-b} {z*128} {-52-b}', os, 4)
    return s+S([(0, -78), (11, -62), (13, -20), (9, 42), (24, 96, 1), (0, 80, 1), (-24, 96, 1), (-9, 42), (-13, -20), (-11, -62)], os if c1 != os else c2)
def penseur(c=I, habit=A, h2=AF, perruque=IO):
    """Un philosophe des Lumières en papier : perruque, jabot, habit, bras ouverts."""
    s = S([(-22, -30), (22, -30), (96, -56, 1), (104, -28, 1), (40, 6), (34, 104, 1), (0, 92), (-34, 104, 1), (-40, 6), (-104, -28, 1), (-96, -56, 1)], habit)+S([(0, -30), (22, -30), (96, -56, 1), (104, -28, 1), (40, 6), (34, 104, 1), (0, 92)], h2)
    s += S([(0, -98), (24, -90), (33, -66), (30, -40), (18, -32), (-18, -32), (-30, -40), (-33, -66), (-24, -90)], perruque)+S([(0, -84), (15, -78), (18, -60), (11, -42), (0, -37), (-11, -42), (-18, -60), (-15, -78)], c)+el(-6.5, -62, 2.4, 3, N)+el(6.5, -62, 2.4, 3, N)+tr('M0 -60L-2 -52H2M-4 -46Q0 -43 4 -46', N, 2.4)
    return s+S([(-11, -34), (11, -34), (8, -16), (13, 0), (0, 10), (-13, 0), (-8, -16)], c)+tr('M-96 -42H96M0 92V6', N, 3)+''.join(el(0, y, 3, 3, c) for y in (28, 48, 68))
def ficelle(x0, y0, x1, y1, c=I, w=3, mou=.06, op=1): d = math.hypot(x1-x0, y1-y0); return tr(f'M{x0:.1f} {y0:.1f}Q{(x0+x1)/2+d*mou:.1f} {(y0+y1)/2+d*mou:.1f} {x1:.1f} {y1:.1f}', c, w, op)

# ------------------------------------------------------------ chez Chinot
def lettres(txt, x, y, taille, c, esp=0., op=1):
    """Enseigne en vraie police, tracée."""
    from fontTools.ttLib import TTFont
    from fontTools.pens.svgPathPen import SVGPathPen
    F = _police(); gs, cm = F.getGlyphSet(), F.getBestCmap(); k = taille/F['head'].unitsPerEm; L = []; w = 0
    for ch in txt: n_ = cm[ord(ch)]; q = SVGPathPen(gs); gs[n_].draw(q); L.append((w, q.getCommands())); w += gs[n_].width+esp/k
    return f'<g transform="translate({x-(w*k-esp)/2:.1f} {y}) scale({k:.5f} {-k:.5f})" fill="{c}" opacity="{op}">'+''.join(f'<path transform="translate({a:.0f} 0)" d="{d}"/>' for a, d in L)+'</g>'
@lru_cache
def _police():
    from fontTools.ttLib import TTFont
    return TTFont(str(Path(__file__).with_name('EBGaramond.ttf')))
def fauteuil(c=AF, c2=A, l=AC, metal=IO):
    """Le fauteuil du coiffeur, de trois quarts dos. Repère : sol au centre."""
    s = S([(-46, 0, 1), (-30, -12), (-8, -18, 1), (-8, -70, 1), (8, -70, 1), (8, -18, 1), (30, -12), (46, 0, 1)], metal)
    s += S([(-60, -72, 1), (60, -72, 1), (66, -92), (62, -104, 1), (-62, -104, 1), (-66, -92)], c)
    s += S([(-52, -100, 1), (-58, -200), (-46, -246), (0, -258), (46, -246), (58, -200), (52, -100, 1)], c2)+S([(8, -256), (46, -246), (58, -200), (52, -100, 1), (20, -100, 1), (28, -200)], c)
    s += S([(-26, -268), (0, -276), (26, -268), (28, -290), (0, -300), (-28, -290)], c2)+tr('M-14 -258V-270M14 -258V-270', metal, 6)
    for z in (1, -1): s += S([(z*52, -152, 1), (z*82, -152), (z*88, -140), (z*82, -128), (z*52, -130, 1)], c if z > 0 else l)+tr(f'M{z*74} -130V-90', metal, 7)
    return s
def chaise(c=A, l=AC, paille=IO):
    """La chaise de paille de la place, de trois quarts dos."""
    s = tr('M-30 0V-78M34 -10V-78M-8 -20V-78M54 -30V-78', c, 9)+D([(-38, -78), (36, -78), (62, -98), (-10, -98)], paille)+D([(-38, -78), (36, -78), (36, -68), (-38, -68)], l)+D([(36, -78), (62, -98), (62, -88), (36, -68)], c)
    return s+tr('M-34 -70L-40 -186M32 -70L36 -186', c, 10)+S([(-42, -186, 1), (-40, -160, 1), (36, -160, 1), (38, -186, 1), (0, -196)], l)+S([(-38, -138, 1), (-37, -120, 1), (35, -120, 1), (36, -138, 1), (0, -144)], l)+tr('M-30 -34H34L54 -52', c, 6)

# ------------------------------------------------------------ les mêmes, à contre-jour : c'est ainsi qu'on les montre
def filet(f, c, d=1.6):
    """Un filet de lumière d'un seul côté : la forme claire décalée, la forme sombre par-dessus."""
    return g(f'translate({-d} {-abs(d)*.35:.2f})', f(c))+f(None)
def lila_n(lum=AC, vent=0., rasee=0, corps=N, chev=BL, d=1.5): return vivre(_lila_n(lum, vent+(.05*math.sin(1.1*TEMPS['t']) if TEMPS.get('t') is not None else 0), rasee, corps, chev, d), 1.1)
def _lila_n(lum, vent, rasee, corps, chev, d):
    def f(c):
        k = c or corps; s = lila(vent, 1, k, k, k, jambe=k).replace('#cf9f63', k).replace(A, k)
        return s
    s = filet(f, lum, d)
    if rasee: return s+S([(-8.2, -131), (-6, -136.8), (0, -139), (6.2, -137), (2, -134.6), (-3, -131), (-5, -125), (-6.6, -122)], chev)
    return s+cheveux(vent, c=chev)
def ludo_n(lum=AC, corps=N, d=1.5, a=2.2): return vivre(filet(lambda c: ludo(*[c or corps]*6).replace(AF, c or corps), lum, d), .2, a)
def facteur_n(lum=AC, corps=N, d=1.5):
    def f(c):
        k = c or corps; s = facteur(k, k, k)
        for z in (AC, A, AF, IO): s = s.replace(z, k)
        return s
    return vivre(filet(f, lum, d), 2.3)
def enfant_n(lum=AC, corps=N, d=1.5): return vivre(filet(lambda c: enfant(c or corps), lum, d), .7, 2.4, 101)
def fillette_n(lum=AC, corps=N, chev=BL, vent=0, d=1.5): return vivre(filet(lambda c: fillette(c or corps, None, c or corps, vent), lum, d)+fillette('none', 'none', chev, vent), 1.6, 2.4, 102)
def coins(c=N, op=.55, h=1): return D([(-10, -10), (420, -10), (150, 200), (-10, 560)], c, op)+D([(1090, -10), (760, -10), (960, 190), (1090, 480)], c, op*h)

def lila_r(robe=I, ombre=IO, corps=N, lum=AC, pousse=1., vent=0.):
    """Lila tondue, de dos : la nuque dans la lumière. pousse : 0 rasée, 1 six semaines après."""
    f = lambda c: lila(vent, 1, c or robe, c or ombre, c or corps, jambe=c or corps).replace(A, c or robe).replace('#cf9f63', c or teinte('#a9784a', BL, .55*pousse))
    r = lambda c: S([(-9.2, -84, 1), (9.2, -84, 1), (13, -64), (22+vent*2, -20, 1), (11, -16.6), (0, -19), (-11, -16.6), (-22+vent*2, -20, 1), (-13, -64)], c or robe)+S([(2, -84, 1), (9.2, -84, 1), (13, -64), (22+vent*2, -20, 1), (11, -16.6), (7, -44)], c or ombre)
    return vivre(g('translate(-1.5 -.5)', f(lum)+r(lum))+f(None)+r(None)+tr('M-9 -84Q0 -81.4 9 -84', '#c9bd98', 1.4), 1.1)
def assise(robe=I, ombre=IO, corps=N, rasee=1, lum=BL):
    """Lila sur la chaise, de dos, sage, les mains sur les genoux."""
    def f(c):
        s = S([(0, -112), (6, -113), (13, -109.5), (14.5, -103), (10.8, -90), (9.4, -76), (15, -60), (16, -50, 1), (-16, -50, 1), (-15, -60), (-9.4, -76), (-10.8, -90), (-14.5, -103), (-13, -109.5), (-6, -113)], c or robe)+S([(4, -112), (13, -109.5), (14.5, -103), (10.8, -90), (9.4, -76), (15, -60), (16, -50, 1), (7, -50, 1), (5, -76)], c or ombre)
        for z in (1, -1): s += S([(z*10, -111), (z*15.4, -106), (z*18, -90), (z*17, -74), (z*13, -66), (z*11, -72), (z*13, -86), (z*10.6, -98)], c or corps)
        s += S([(-3.6, -110, 1), (-3.4, -120, 1), (3.4, -120, 1), (3.6, -110, 1)], c or corps)+S([(0, -136), (6, -134), (8.4, -127), (7.6, -119), (4, -114), (-4, -114), (-7.6, -119), (-8.4, -127), (-6, -134)], c or corps)
        return s
    s = g('translate(-1.5 -.4)', f(lum))+f(None)
    return s+(S([(0, -136.6), (6.2, -134.6), (8.5, -128), (7.6, -121), (3.4, -117.6), (-3.4, -117.6), (-7.6, -121), (-8.5, -128), (-6.2, -134.6)], '#cf9f63') if rasee else g('translate(0 3)', cheveux()))

CAD = 1.4                                                                    # pas par seconde : la cadence validée
def lila_age(a, lum=I, corps=None, vent=.12, m=0., assise=0., tour=None, cycle=None, vue=(86, 293)):
    """Lila, à tout âge : 0, la petite fille ; 1, la jeune femme. Un seul contour, dont chaque point voyage : jamais deux silhouettes superposées. Haute de 138.
    m : elle marche (0 à 1), sur la marche validée de outils/marche.py, vue de dos ; cycle : où elle en est (un cycle, deux pas) ; assise : 0 debout, 1 au bord du lit.
    tour : le pivot de marche.demi_tour ; chaque hauteur du corps est une ellipse (large de face, plus mince de profil) que l'on fait tourner : on la voit de dos, de profil, de face."""
    from marche import JOINT, _enveloppe, de_dos, s_asseoir
    t = TEMPS.get('t'); e = 138/102; c0 = corps or teinte(VX, DN, a); v = vent*a+(.05*math.sin(1.1*t)*a if t is not None else 0); cy = JOINT+(CAD/2*(t or 0) if cycle is None else cycle); (_, (bx, by, bas, ep, bal0)) = de_dos(cy, m, 'none', .8, 2.7, *vue); z_ = 0.; za = max(0., min(1., assise)); th = tour[0] if tour else 0.; co, si = math.cos(th), math.sin(th); pen = 0.
    if za > .002: (Hf, Hh), (Kf, Kh), le = s_asseoir(za)
    PRJ = lambda x, fw, h: (lambda k_: ((x+fw*si)*k_, -146+(146-h)*k_))(254/(254+fw*co))          # un point du corps assis : de côté, en avant, en hauteur ; l'œil est celui de la chambre
    def DOS(u): l_ = le+math.radians(9*za*u/52); return Hf+u*math.sin(l_), Hh+u*math.cos(l_)          # le long du dos, à partir du bassin
    if tour: bx += .30*(tour[4]-tour[3])*co
    YK = (-138, -118, -112, -98, -82, -66, -33, 0); prof_ = lambda y: np.interp(y, YK, (1.12, .95, .58, .72, .76, .84, .78, .8)); av = lambda y: np.interp(y, YK, (1.2, .3, .2, 2.0*a, .3, -1.8, -.2, 0))
    def W(L): return L if abs(si) < 1e-4 else [(x*math.sqrt(co*co+(prof_(y)*si)**2)+av(y)*si, y, *k) for x, y, *k in L]
    def WB(L, z): X = z*mix(9.5*e*.72, 13., a); return L if abs(si) < 1e-4 and co > 0 else [(X*co+(x-X)*math.tanh(4*co), y, *k) for x, y, *k in L]
    def pt(A, B, C): return [(mix(mix(x*e, X, a), u, z_), mix(mix(y*e, Y, a), w, z_)+5*pen*max(0, min(1, (-mix(y*e, Y, a)-58)/50)), *k) for (x, y), (X, Y, *k), (u, w, *_) in zip(A, B, C)]
    def cou_(c):
        """Le cou, la tête et les oreilles, pour la pose assise (elle est toujours adulte)."""
        q = math.sqrt(co*co+(1.1*si)**2); return S([(-4.4*.95, -106, 1), (-2.9, -114), (-2.8, -121, 1), (2.8, -121, 1), (2.9, -114), (4.4*.95, -106, 1)], c)+S([(x*q+1.2*si, y) for x, y in ((0, -138.5), (6, -136.6), (8.6, -130), (8, -122), (4.4, -116), (-4.4, -116), (-8, -122), (-8.6, -130), (-6, -136.6))], c)
    def assis_(c):
        """Le corps qui s'assoit : le buste sur sa colonne, la jupe tendue du bassin aux genoux, les bras qui viennent sur les cuisses."""
        haut = []
        for x, y in ((0, -110.4), (5, -112), (10.8, -109.4), (12.2, -103), (9.4, -92), (7.4, -82), (10.4, -70), (11.6, -61), (12.2, -56)): haut.append((x, y))
        def pt3(x, y): fw, h = DOS(-y-56); return PRJ(x*math.sqrt(co*co+(prof_(y)*si)**2), fw+av(y), h)
        b = S([pt3(x, y) for x, y in haut]+[pt3(-x, y) for x, y in haut[:0:-1]], c); R_ = []
        for u, lat, pro, ht in ((13, 10., 7.6, 2.), (2.5, 12., 9.4, mix(3., 8.4, za))):          # la taille, puis les hanches, rondes
            fw, h = DOS(u)
            for i in range(28): q = 2*math.pi*i/28; x_, y_ = PRJ(0, fw-1.0, h); R_.append((x_+math.cos(q)*math.sqrt((lat*co)**2+(pro*si)**2), y_+math.sin(q)*ht))
        tf, tz = Kf-Hf, Kh-Hh; L_ = math.hypot(tf, tz); tf, tz = tf/L_, tz/L_; k_ = mix(.87, 1.02, za); cf, ch = Hf+(Kf-Hf)*k_, Hh+(Kh-Hh)*k_; lat, pro = mix(16, 12, za), mix(12.6, 6.6, za)
        for i in range(24): q = 2*math.pi*i/24; X, D = lat*math.cos(q), pro*math.sin(q); f_, h_ = cf-tz*D, ch+tf*D; P_ = PRJ(0, f_, h_); R_.append((P_[0]+X*co, P_[1]))
        P_ = PRJ(0, Kf+4.5*za, Kh-7*za); R_ += [(P_[0]+z*10*za*co, P_[1]) for z in (-1, 1)] if za > .5 else []; b += S(_enveloppe(R_), c, n=3)
        for z in (-1, 1):                                                        # les bras : l'épaule suit le dos, la main se pose sur la cuisse
            E_ = DOS(52); C0, M0 = (E_[0]+1.5, E_[1]-23), (E_[0]+3.5, E_[1]-48); C1, M1 = (E_[0]-5, E_[1]-24), (Hf+(Kf-Hf)*.74, Hh+(Kh-Hh)*.74+7.5); w = za**.8
            ax_ = [PRJ(z*9.6*co, *E_), PRJ(z*mix(12.4, 13.5, w)*co, mix(C0[0], C1[0], w), mix(C0[1], C1[1], w)), PRJ(z*mix(11.5, 7.5, w)*co, mix(M0[0], M1[0], w), mix(M0[1], M1[1], w))]
            g_, d_ = [], []
            for i in range(9):
                q = i/8; A_ = [(1-q)**2*a+2*q*(1-q)*(2*b_-(a+c_)/2)+q*q*c_ for a, b_, c_ in zip(*ax_)]; B_ = [2*(1-q)*((2*b_-(a+c_)/2)-a)+2*q*(c_-(2*b_-(a+c_)/2)) for a, b_, c_ in zip(*ax_)]; l_ = math.hypot(*B_) or 1; e_ = mix(3., 1.7, q)*(1 if q < .88 else 1.12); g_.append((A_[0]-B_[1]/l_*e_, A_[1]+B_[0]/l_*e_)); d_.append((A_[0]+B_[1]/l_*e_, A_[1]-B_[0]/l_*e_))
            b += S(g_+d_[::-1], c)
        return b
    def f(c):
        s = de_dos(cy, m, c, mix(.86, .76, a), 2.9, *((146, 254) if za > .002 else vue), tour, ((Hf, Hh), (Kf, Kh)) if za > .002 else None)[0]; b = ''
        if za > .002: return s, assis_(c)
        for z in (-1, 1):
            q = lambda L: [(z*x, *r) for x, *r in L]; bal = 2.2*bal0*z
            A = [(5, -76), (8, -75), (10, -70), (10.4, -63), (9.4, -56), (10, -50), (9, -46), (7, -48), (7, -56), (6, -62), (5, -70)]; B = [(7, -110), (11.4, -108), (13.6, -100), (14.4, -86), (15.4, -72+bal*.6), (14.8, -60+bal), (13, -55+bal), (11.6, -59+bal), (12, -71+bal*.6), (10.4, -85), (8, -98)]
            b += S(WB(pt(q(A), q(B), q([(6, -77), (11.8, -75), (15.4, -67), (18, -56), (16.4, -47), (9, -41), (2, -40), (2, -46), (7, -50), (8, -58), (7, -68)])), z), c)
        o = -.9*bx; d0 = [(5, -79.4), (10, -77), (13, -66), (11.4, -61), (10, -56), (12.6, -47), (15.8, -37), (19, -26), (9.5, -24)]; d1 = [(5, -112), (10.8, -109.4), (12.2, -103), (9.4, -92), (7.4, -82), (10.4, -70), (13.4, -54), (16, -33, 1), (8, -31)]; d2 = [(5, -78.6), (11.2, -76), (13, -69), (11.6, -60), (12, -53), (20, -47), (25, -38), (21.5, -20), (9, -17.6)]
        jupe = lambda L, z: [(z*x+(o*max(0, (y+60)/28) if y > -60 else 0), y, *k) for x, y, *k in L]; w2 = lambda L: [(x+(v*2 if k else 0), y, *k) for x, y, *k in L]
        b += S(W(pt([(0, -80)]+jupe(d0, 1)+[(o*1.3, -23)]+jupe(d0, -1)[::-1], [(0, -110.4)]+w2(jupe(d1, 1))+[(-1+o, -32.6)]+w2(jupe(d1, -1))[::-1], [(0, -77)]+d2+[(0, -20)]+[(-x, y) for x, y in d2[::-1]])), c)
        b += S(W(pt([(-4, -76), (-2.6, -80), (-2.5, -86), (2.5, -86), (2.6, -80), (4, -76)], [(-4.4, -108.6, 1), (-2.9, -114), (-2.8, -121, 1), (2.8, -121, 1), (2.9, -114), (4.4, -108.6, 1)], [(-4.4, -75), (-2.9, -79.6), (-2.8, -86), (2.8, -86), (2.9, -79.6), (4.4, -75)])), c)
        T = [(0, -138.5), (6, -136.6), (8.6, -130), (8, -122), (4.4, -116), (-4.4, -116), (-8, -122), (-8.6, -130), (-6, -136.6)]; b += S(W(pt([(.8*x, 14.6+.82*y) for x, y in T], T, [(x, y+35.5) for x, y in T])), c)
        for z in (-1, 1): T = [(8.6*z, -128), (10.4*z, -127), (9.8*z, -122), (8*z, -121.5)]; b += S([(x*co if abs(si) > 1e-4 else x, y, *k) for x, y, *k in pt([(.8*x, 14.6+.82*y) for x, y in T], T, [(x, y+35.5) for x, y in T])], c)
        return s, b
    T_ = f'translate({bx:.3f} {by:.3f}) rotate({.45*bas:.3f} 0 -56)'; d = mix(1.5*e, 1.5, a); hx, hy = mix(.84*e, 1, a), mix(.82*e, 1, a); (l0, b0), (l1, b1) = f(lum), f(c0); L_ = f'translate({-d:.3f} {-.35*d:.3f})'
    TH = ''
    if za > .002: x0_, y0_ = PRJ(0, *DOS(56)); ba = 15*za+5*math.sin(math.pi*za); TH = f'translate({x0_:.3f} {y0_+112+.16*ba*abs(co):.3f}) rotate({(math.degrees(le)*.55+ba)*si:.3f} 0 -112)'
    tete = g(f'translate(0 {mix(mix(14.6*e, 0, a), 35.5, z_)+5*pen:.3f}) scale({hx:.4f} {hy:.4f})', g(f'translate({-2.4*si:.3f} 0) scale({math.sqrt(co*co+(.94*si)**2):.4f} 1)', cheveux((v-.035*bx)*co, c=BL))+(S([(x*si, y) for x, y in ((8, -132), (10.4, -128.4), (12.7, -123.2), (10.9, -121.2), (11.2, -118.8), (9.2, -115), (4, -115.8))], '#120c08') if abs(si) > .05 else '')); s = g(L_, l0+g(T_, b0+(g(TH, cou_(lum)) if TH else '')))+l1+g(T_, b1+(g(TH, cou_(c0)+tete) if TH else tete))
    return vivre(s, 1.1, 2.2*(1-.75*m))

# ------------------------------------------------------------ le miroir du coiffeur : un cadre de bois tourné et doré, le même du premier au dernier plan
def tour_(F_, n=240):
    """Un contour fermé, en n points régulièrement espacés, à partir du haut, dans le sens des aiguilles."""
    Q_ = np.asarray([q[:2] for q in F_], float); c = Q_.mean(0)
    if np.sum(Q_[:, 0]*np.roll(Q_[:, 1], -1)-np.roll(Q_[:, 0], -1)*Q_[:, 1]) < 0: Q_ = Q_[::-1]
    a = np.arctan2(Q_[:, 0]-c[0], -(Q_[:, 1]-c[1])); Q_ = np.roll(Q_, -int(np.argmin(np.abs(a))), 0); Q_ = np.vstack([Q_, Q_[:1]]); l = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(Q_, axis=0).T))]); u = np.linspace(0, l[-1], n, endpoint=False)
    return np.stack([np.interp(u, l, Q_[:, 0]), np.interp(u, l, Q_[:, 1])], 1)
def dehors(G, e):
    """Le même contour, e plus loin : la même épaisseur partout."""
    d = np.roll(G, -3, 0)-np.roll(G, 3, 0); d /= np.maximum(1e-6, np.hypot(*d.T))[:, None]; return G+e*np.stack([d[:, 1], -d[:, 0]], 1)
def cadre(G, G1, fin=1, op=1.):
    """G : le bord du verre ; G1 : le bord extérieur du cadre (deux contours de même longueur, voir tour_).
    Un cadre de barbier, fin et sobre : une baguette de noyer arrondie, un croissant de lumière en haut à gauche, un filet de laiton contre le verre. Rien d'autre."""
    n = len(G); ep = float(np.mean(np.hypot(*(G1-G).T))); an = lambda h: poly([tuple(q) for q in G+(G1-G)*h])
    if ep < .8: return ''
    s = p(an(1.16), '#060403', op=.5)+p(an(1.0), '#1c0f08')+p(an(.93), '#4a2413')
    u = np.arange(n)/n; k = np.clip(np.cos(2*math.pi*(u-.88)), 0, 1)**.8; m_ = .66; a = G+(G1-G)*(m_+.17*k)[:, None]; b = G+(G1-G)*(m_-.17*k)[:, None]; i0 = [i for i in np.argsort((u-.38) % 1) if k[i] > 0]
    s += p(poly([tuple(a[i]) for i in i0]+[tuple(b[i]) for i in i0[::-1]]), '#8f5029')
    k2 = np.clip(np.cos(2*math.pi*(u-.38)), 0, 1); a2 = G+(G1-G)*.93; b2 = G+(G1-G)*(.93-.22*k2)[:, None]; i1 = [i for i in np.argsort((u-.88) % 1) if k2[i] > 0]
    s += p(poly([tuple(a2[i]) for i in i1]+[tuple(b2[i]) for i in i1[::-1]]), '#2e160b')
    s += p(an(.26), '#1c0f08')+p(an(.17), '#c99a55')+p(an(.05), '#1c0f08'); return s if op >= 1 else g('scale(1)', s, op)
def biseau(G, G1, ep=22):
    """Le bord taillé du verre, par-dessus le reflet : deux arêtes, plus claires en haut à gauche."""
    d = G1-G; d = d/np.maximum(1e-6, np.hypot(*d.T))[:, None]; H_ = G-d*ep; n = len(G); s = ''
    for i in range(0, n, 6): j = np.arange(i, i+7) % n; k = .5+.5*math.cos(2*math.pi*(i/n-.88)); s += D([tuple(q) for q in G[j]]+[tuple(q) for q in H_[j][::-1]], I, .05+.20*k)
    return s+tr(poly([tuple(q) for q in H_]), I, 1.6, .35)
