"""L'Étranger, piste « lumière » : palette, outils et personnages. Mécanique du livre 11 (couches découpées, un point de fuite, filet de lumière), dessins neufs."""
import json, math, random, sys
from pathlib import Path
ICI = Path(__file__).resolve().parent; RACINE = ICI.parents[2]
sys.path.insert(0, str(RACINE/'outils'))
from affiche import *
import marche as MA

# le jaune et le bleu, du presque noir au très clair
J0, J1, J2, J3, J4, J5, J6 = '#fff2c4', '#ffd566', '#ffb612', '#e59b08', '#c47e00', '#7f4f08', '#38230a'
B0, B1, B2, B3, B4, B5, B6, B7 = '#cfe0ea', '#82b0dd', '#3d87d3', '#1f6fc4', '#154a86', '#0f2f5c', '#0a1c38', '#070f20'
P, PO, N = '#f7ecd2', '#d9c491', '#0a090d'

def S(pts, c, op=1, n=8): return p(poly(lissage(pts, n)), c, op=op)
def D(pts, c, op=1): return p(poly(pts), c, op=op)
def L(*q): return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in q)
def au(x, y, k, s, r=0, sx=1): return g(f'translate({x:.1f} {y:.1f}) rotate({r:.2f}) scale({k*sx:.4f} {k:.4f})', s)
class Cam:
    """Un seul point de fuite : sol, murs, objets et personnages y sont tous posés."""
    def __init__(s, vx, vy, f, h): s.vx, s.vy, s.f, s.h = vx, vy, f, h
    def __call__(s, X, Y, Z): return s.vx+s.f*X/Z, s.vy+s.f*(s.h-Y)/Z
    def k(s, Z): return s.f/Z
def halo(x, y, r, c, n=6, op=.1, ry=1., graine=1):
    R = random.Random(graine); s = ''
    for i in range(n):
        q = r*(1-i/n*.82); s += S([(x+q*(1+R.uniform(-.02, .02))*math.cos(a*math.pi/12), y+ry*q*(1+R.uniform(-.02, .02))*math.sin(a*math.pi/12)) for a in range(24)], c, op, 5)
    return s
def poussiere(n, zone, c=J0, graine=2):
    R = random.Random(graine); a, b, d, e = zone; return ''.join(el(f'{R.uniform(a, d):.0f}', f'{R.uniform(b, e):.0f}', q, q, c, op=f'{R.uniform(.3, .8):.2f}') for q in [round(R.uniform(1.5, 4.2), 1) for _ in range(n)])
def hach(x0, y0, x1, y1, n, c, w=3, graine=1):
    R = random.Random(graine); d = ''
    for i in range(n): x = mix(x0, x1, (i+R.random())/n); a, b = R.uniform(0, .35), R.uniform(.5, 1); d += f'M{x:.0f} {mix(y0, y1, a):.0f}V{mix(y0, y1, b):.0f}'
    return tr(d, c, w)
def nuage(x, y, w, c, op=1):
    h = w*.07; return S([(x-w/2, y+h*.3), (x-w*.3, y-h*.35), (x-w*.05, y-h*.2), (x+w*.18, y-h*.8), (x+w*.34, y-h*.15), (x+w/2, y+h*.1), (x+w*.2, y+h*.5), (x-w*.2, y+h*.45)], c, op)

# ------------------------------------------------------------ le texte du télégramme, en vraies lettres de machine, tracées
_G = json.loads((ICI/'lettres.json').read_text(encoding='utf-8'))
def ecrit(t, x, y, h, c, esp=1., gras=26, graine=0):
    """h : hauteur des capitales ; chaque lettre est frappée un peu de travers. Renvoie (svg, fin)."""
    k = h/562; R = random.Random(graine); s = ''
    for i, ch in enumerate(t):
        if ch != ' ': s += f'<path transform="translate({x+i*600*k*esp:.1f} {y+(R.uniform(-1.6, 1.6) if graine else 0):.1f}) rotate({R.uniform(-1.2, 1.2) if graine else 0:.2f}) scale({k:.5f} {-k:.5f})" d="{_G[ch]}" fill="{c}" stroke="{c}" stroke-width="{gras}" stroke-linejoin="round"/>'
    return s, x+len(t)*600*k*esp

# ------------------------------------------------------------ les personnages : silhouettes noires, un filet de lumière. Repère : sol entre les pieds, 138 de haut
CHEM = '#14406f'; CHEMO = '#0a2143'
def filet(f, lum, d=(-1.6, -.8)): return g(f'translate({d[0]} {d[1]})', f(lum))+f(None)
def _meursault_dos(c=None):
    """Lui, de dos : tête nue, chemisette bleue, col de papier, pantalon noir. Le même partout."""
    n, b, bo, col = c or N, c or CHEM, c or CHEMO, c or P; s = ''
    for z in (-1, 1):
        s += S([(z*10.6, -66, 1), (-z*.4, -66, 1), (z*1.3, -34), (z*2.4, -5, 1), (z*8.6, -5, 1), (z*9.8, -34)], n)+S([(z*2, -6, 1), (z*9, -6, 1), (z*10.4, 0, 1), (z*1.8, 0, 1)], n)
        s += S([(z*13.2, -92), (z*17.8, -90), (z*18.2, -76), (z*17, -63), (z*15.6, -57), (z*12.8, -58), (z*12.8, -66), (z*13.6, -77)], n)
        s += S([(z*8, -113), (z*14.6, -110.6), (z*18.4, -103), (z*19.4, -87, 1), (z*12.6, -86, 1), (z*11.4, -98)], bo if z > 0 else b)
    s += S([(0, -113), (7, -114.6), (14, -111), (14.6, -102), (11.8, -84), (12.2, -61, 1), (-12, -62.4, 1), (-11.8, -84), (-14.6, -102), (-14, -111), (-7, -114.6)], b)
    s += S([(5, -114), (14, -111), (14.6, -102), (11.8, -84), (12.2, -61, 1), (6, -61.4, 1), (7.4, -86)], bo)
    s += S([(-3.9, -111, 1), (-3.7, -121, 1), (3.7, -121, 1), (3.9, -111, 1)], n)+S([(-6.6, -112.4, 1), (-5.2, -117, 1), (0, -115.4), (5.2, -117, 1), (6.6, -112.4, 1), (0, -110.4)], col)
    for z in (-1, 1): s += S([(z*8, -128), (z*10.3, -127.4), (z*9.7, -121.8), (z*7.6, -121.4)], n)
    return s+S([(0, -138.6), (5.2, -137.6), (8.6, -133), (9, -126.6), (7.2, -120), (3.6, -116.8), (-3.6, -116.8), (-7.2, -120), (-9, -126.6), (-8.6, -133), (-5.2, -137.6)], n)
def meursault_dos(lum=J1): return filet(_meursault_dos, lum)
TETE = [(-4.4, -114, 1), (-6.6, -121), (-8.8, -127), (-7.6, -134), (-2, -138.4), (4.4, -137.4), (7.8, -132.6), (8, -128.4), (9.8, -124.6), (8.2, -122.6), (7.6, -118.4), (4.4, -116.4), (3.6, -112, 1)]
def _bras(q, i, court, peau, k=1.):
    b = q['bras'][i]; E, C, M, H_ = b['epaule'], b['coude'], b['poignet'], b['main']
    from scene import membre
    if court: m = (mix(E[0], C[0], .72), mix(E[1], C[1], .72)); return membre([m, C, M, H_], (3.1*k, 2.9*k, 2.2*k, 2.5*k), peau)+membre([E, m], (5.2*k, 4.6*k), court)
    return membre([E, C, M, H_], (5.2*k, 4.4*k, 3.4*k, 2.6*k), peau)
def _meursault_profil(cycle, pose=0.):
    def f(c=None):
        n, b, bo, col = c or N, c or CHEM, c or CHEMO, c or P
        def habit(q):
            s = _bras(q, 0, bo, n)+S([(-5, -113.6), (2, -114.4), (8.4, -110), (10.6, -100), (9.4, -82), (9.4, -54, 1), (-9.8, -53, 1), (-9.6, -82), (-10.8, -100), (-9, -109.6)], b)
            s += S([(-9, -109.6), (-10.8, -100), (-9.6, -82), (-9.8, -53, 1), (-3, -53.4, 1), (-3.6, -84), (-3, -104)], bo)
            return s+g(f"rotate({q['tete']:.2f} 0 -112)", S(TETE, n)+S([(-6.6, -113, 1), (-5.4, -118, 1), (0, -115), (4.6, -116.4, 1), (6.6, -111.6, 1), (0, -110.6)], col))+_bras(q, 1, b, n)
        return MA.figure(cycle, habit, n, 1.02, pose=pose)
    return f
def meursault_profil(cycle, lum=J1, pose=0., d=(-1.6, -.9)): return filet(_meursault_profil(cycle, pose), lum, d)
def _coiffe(k, n):
    return {'feutre': S([(-9, -129, 1), (-8.6, -139), (-3, -142), (1, -140), (5, -142), (8.4, -138), (8.4, -129, 1)], n)+S([(-15, -128.6), (-8, -131.4), (8, -131.4), (15.6, -128), (8, -126.4), (-8, -126.6)], n),
            'foulard': S([(-3, -140.6), (6, -138.6), (8.6, -131), (5, -122), (3, -114), (-5, -110), (-12, -113), (-10.6, -126), (-9, -135)], n),
            'beret': S([(-11, -133), (-9, -139.6), (0, -142), (9, -139), (11.6, -133.4), (2, -131), (-8, -130)], n), 'nu': ''}[k]
def _passant(cycle, coiffe='feutre', robe=0, large=1., pose=0., bras=1):
    """Ceux du cortège, de profil : costume, robe noire, coiffes variées."""
    def f(c=None):
        n = c or N
        def habit(q):
            a, d = q['pan']; s = _bras(q, 0, None, n) if bras else ''
            if robe: s += S([(-5, -113.4), (3, -114), (8.4, -109), (9.6, -98), (7, -82), (10+d, -50), (14+1.4*d, -17, 1), (-15+1.4*a, -17, 1), (-11+a, -50), (-8, -82), (-10.6, -99), (-8.6, -109)], n)
            else: s += S([(-5*large, -114), (3, -114.6), (9.4*large, -109.6), (11.4*large, -98), (10*large, -78), (11*large+d*.5, -50, 1), (-12*large+a*.5, -50, 1), (-10.6*large, -78), (-12*large, -99), (-10*large, -109.6)], n)
            return s+g(f"rotate({q['tete']+2:.2f} 0 -112)", S(TETE, n)+_coiffe(coiffe, n))+(_bras(q, 1, None, n) if bras else '')
        return MA.figure(cycle, habit, n, 1.05, pose=pose)
    return f
def _face(coiffe='feutre', large=1.):
    """Debout, de face ou de dos, les mains jointes devant : un seul contour."""
    def f(c=None):
        n = c or N; s = ''
        for z in (-1, 1): s += S([(z*11, -62, 1), (0, -62, 1), (z*1.4, -30), (z*2.2, -4, 1), (z*9, -4, 1), (z*10, -30)], n)+S([(z*1.8, -6, 1), (z*9, -6, 1), (z*10.6, 0, 1), (z*1.4, 0, 1)], n)
        w = large; s += S([(0, -114), (8*w, -115), (15.6*w, -111), (19*w, -102), (19.6*w, -84), (17*w, -70), (13.6*w, -62), (13*w, -48, 1), (-13*w, -48, 1), (-13.6*w, -62), (-17*w, -70), (-19.6*w, -84), (-19*w, -102), (-15.6*w, -111), (-8*w, -115)], n)
        s += S([(-4.2, -110, 1), (-4, -122, 1), (4, -122, 1), (4.2, -110, 1)], n)+S([(0, -138), (6, -136.6), (8.8, -130), (8, -122), (4, -116), (-4, -116), (-8, -122), (-8.8, -130), (-6, -136.6)], n)
        return s+_coiffe(coiffe, n)
    return f
def rendu(s): return image(s, '')
