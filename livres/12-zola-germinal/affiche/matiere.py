"""Germinal : la matière. Rien de lisse ni de bombé : la neige est faite de coups de pinceau secs, les pavés sont cassés, les bords sont rongés comme une gravure tirée à la main.
   Tout ce qui est au sol est attaché au sol (les traits avancent avec lui) ; seuls le grain et l'usure des bords appartiennent au papier.
   brancher(module d'animation) remplace le sol lisse et les voiles ovales ; image_(svg) remplace affiche.image."""
import functools, io, math, random
import affiche as AF
import cv2, numpy as np, resvg_py
from PIL import Image
from jaune import *
import fosse as FO, monde as M
F0, KX, KY = FO.F0, FO.KX, FO.KY

# ------------------------------------------------------------ le papier
@functools.lru_cache(None)
def _papier():
    r = np.random.default_rng(12); n = lambda s, k=1.: (lambda a: a/a.std())(cv2.GaussianBlur(r.standard_normal((AF.H, AF.W)).astype('float32'), (0, 0), s))
    y, x = np.mgrid[0:AF.H, 0:AF.W].astype('float32'); ux = n(1.3)*.34+n(6)*.26; uy = n(1.3)*.34+n(6)*.26
    sec = n(.8)*.62+n(2.2)*.5+n(26)*.45                                         # le grain, les manques d'encre, les nuages de l'encre
    v = np.hypot((x-540)/760, (y-600)/860); v = np.clip((v-.52)/.72, 0, 1)**1.4*.50; v = np.clip(v+(n(1.0)*.05+n(3)*.04)*(v > .01)*np.minimum(1, v*5), 0, .62)      # l'ombre des bords, au pulvérisé
    return x+ux, y+uy, sec, v[..., None]
def image_(svg, motifs=None):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {AF.W} {AF.H}">{svg}</svg>'; im = np.asarray(Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=s, width=AF.W, height=AF.H))).convert('RGB'))
    ux, uy, sec, v = _papier(); a = cv2.remap(im, ux, uy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype('float32')
    a = a*(1-v)+np.array([12, 16, 18], 'float32')*v; L = a @ np.array([.3, .59, .11], 'float32'); k = 1.6+5.4*np.clip(L/95, 0, 1)        # l'encre noire prend mieux que les gris
    a += (sec*k)[..., None]; return AF.foulage(a.clip(0, 255).astype('uint8'), .30)

# ------------------------------------------------------------ les coups de pinceau
def coups(L):
    """L : [(x, y, longueur, épaisseur, pente, teinte)]. Un trait sec : une lame qui s'affine aux deux bouts. Un seul tracé par teinte."""
    o = {}
    for x, y, l, e, m, c in L: o.setdefault(c, []).append(f'M{x-l/2:.1f} {y-m*l/2:.1f}L{x-l*.1:.1f} {y-e*.6-m*l*.1:.1f}L{x+l/2:.1f} {y+m*l/2:.1f}L{x+l*.15:.1f} {y+e*.4+m*l*.15:.1f}Z')
    return ''.join(p(''.join(d), c) for c, d in o.items())
BASE = '#4b5b63'
TONS = ['#38464e', '#42525a', '#566870', '#63767e', '#2d3a41', '#7b8d94']
@functools.lru_cache(None)
def _traits():
    r = random.Random(77); o = []
    for i in range(6400):
        Z = -1.2+math.exp(r.random()*math.log(46))-.2 if i % 5 else r.uniform(-1.2, 7); X = r.choice((-1, 1))*r.uniform(.50, max(2.6, (Z+1.6)*.66)); champ = math.sin(X*1.3+Z*.55)+.8*math.sin(X*.5-Z*.9+2)          # des plages d'ombre et de lumière, pas des taches
        t = 5 if champ > 1.1 and r.random() < .5 else 3 if champ > .5 else 2 if champ > 0 else 1 if champ > -.7 else 0 if champ > -1.2 else 4; t = r.randrange(6) if r.random() < .12 else t
        o.append((Z, X, r.uniform(.10, .42)*(1+max(0, Z)*.05), r.uniform(.008, .026), .10*math.sin(X*.8+Z*.3)+r.uniform(-.03, .03), TONS[t]))
    return o
@functools.lru_cache(None)
def _terre():
    r = random.Random(5); o = []
    for i in range(210):
        Z = -1.2+math.exp(r.random()*math.log(34)); X = r.choice((-1, 1))*r.uniform(.60, max(2.2, (Z+1.4)*.64)); a = r.uniform(.018, .06); n = r.randint(5, 7); o.append((Z, X, [(a*math.cos(k/n*math.tau)*r.uniform(.6, 1.3), a*.55*math.sin(k/n*math.tau)*r.uniform(.6, 1.3)) for k in range(n)]))
    return sorted(o, reverse=True)
@functools.lru_cache(None)
def _casse():
    """Les pavés de la fosse, recassés : angles vifs, éclats, rayures."""
    r = random.Random(31); o = []
    for Z, C, c, cl_, a, cb in FO._pierres():
        w = max(x for x, _ in C)-min(x for x, _ in C); h = max(z for _, z in C)-min(z for _, z in C); j = lambda q: r.uniform(-q, q); D = [(x+j(.035*w), z+j(.06*h)) for x, z in C]
        if r.random() < .3: k = r.choice((0, 2, 4, 6)); D[k] = (mix(D[k][0], sum(x for x, _ in D)/8, .22), mix(D[k][1], sum(z for _, z in D)/8, .22))        # un coin qui a sauté
        x0, z0 = min(x for x, _ in C), min(z for _, z in C); o.append((Z, D, teinte(c, '#2f3536', r.uniform(0, .30)), teinte(c, '#8b8d80', .22), teinte(c, NUIT, .45), [(x0+w*r.uniform(.15, .85), z0+h*r.uniform(.15, .85), w*r.uniform(.10, .42), r.random()) for _ in range(9)]))
    return o
def sol(d=0., route=True):
    P_ = FO.P_; y0 = P_(0, FO.ZM, d)[1]; s = p(f'M-20 {y0:.1f}H1100V1400H-20Z', BASE); L = []
    for Z, X, l, e, m, c in _traits():
        z = Z-d
        if z < 1.9 or Z > FO.ZM-1: continue
        q = KX/z; x, y = 540+X*q, F0+KY/z
        if l*q > 3 and -60 < x < 1140 and y < 1390: L.append((x, y, l*q, max(1., e*q), m*min(1, 4/z), c))
    s += coups(L)
    for Z, X, G in _terre():
        z = Z-d
        if z < 1.9: continue
        q = KX/z; x, y = 540+X*q, F0+KY/z
        if -30 < x < 1110: s += p(poly([(x+u*q, y+v*q) for u, v in G]), '#20292d')+p(poly([(x+u*q, y+v*q-.018*q) for u, v in G if v < .01]+[(x, y-.006*q)]), '#5c6e76')
    if not route: return s
    B_ = FO._bords(); r = random.Random(3); vu = lambda L: [P_(X, Z, d) for X, Z in L if Z-d > 1.6]; G, D = vu(B_[-1]), vu(B_[1]); bas = lambda L: [(540+(L[0][0]-540)*1.5, F0+(L[0][1]-F0)*1.5)]+L; G, D = bas(G), bas(D); cl = poly(G+D[::-1]); s += p(cl, '#12181a'); o = ''; R1, R2 = [], []
    for Z, C, c, c1, c2, T in _casse():
        z = Z-d
        if z < 1.8: continue
        Q = [P_(x, max(d+1.2, z_), d) for x, z_ in C]; h = Q[0][1]-Q[5][1]
        if min(y for _, y in Q) > 1390: continue
        o += p(poly(Q), c)
        if h > 9:
            o += p(poly([Q[3], Q[4], Q[5], Q[6], Q[7], (mix(Q[7][0], Q[6][0], .4)+h*.06, mix(Q[7][1], Q[6][1], .62)), (mix(Q[5][0], Q[1][0], .5), mix(Q[5][1], Q[1][1], .17)), (mix(Q[3][0], Q[4][0], .4)-h*.06, mix(Q[3][1], Q[4][1], .62))]), c1, op=.75)        # l'arête du fond, frottée
            for x, z_, l, a in T: u, v = P_(x, z_, d); q = KX/max(1.2, z_-d); (R1 if a < .55 else R2).append((u, v, l*q, max(1., .010*q), (a-.5)*.5, c2 if a < .55 else c1))
    s += clip(cl, o+coups(R1+R2)); r = random.Random(14); E = []                                                 # la neige soufflée sur les bords
    for sg, L_ in ((-1, G), (1, D)):
        for (x, y), (x1, y1) in zip(L_, L_[1:]):
            q = (y-F0)*KX/KY
            for _ in range(3 if q > 40 else 1): k = r.random(); E.append((mix(x, x1, k)+sg*q*r.uniform(-.05, .05), mix(y, y1, k), q*r.uniform(.05, .20), max(1., q*r.uniform(.010, .026)), r.uniform(-.1, .1), r.choice(TONS[2:4]+TONS[5:])))
    return s+coups(E)

# ------------------------------------------------------------ les talus, le ciel
def talus(Z, h, crete, ecran, i, sg, n):
    r = random.Random(50+i*2+(sg > 0)); Xm = .75*Z+1.4; X = [sg*(.56+(Xm-.56)*(k/60)**1.25) for k in range(61)]; C = [ecran(Z, x, crete(i, x)) for x in X]; e = KX/Z; ton = lambda c: teinte(c, NUIT, .40*n); b = ecran(Z, 0, 0)[1]
    bas = [(x+r.uniform(-.05, .05)*e, b+r.uniform(-.02, .05)*e) for x, _ in C[::-1]]; forme_ = poly(C+bas); s = p(forme_, ton(teinte(BASE, '#3f4e56', .2+.15*i))); L = []
    for q in range(int(1000+Z*22)):
        x = sg*r.uniform(.6, Xm); y0 = crete(i, x); v = r.random()**1.35*(y0+.08); pente = -(crete(i, x+.06)-crete(i, x-.06))/.12*(1-v/(y0+.2)); f = v/(y0+.1)+.22*math.sin(x*1.7+i)+r.uniform(-.18, .18)
        c = TONS[5] if f < .10 else TONS[3] if f < .30 else TONS[2] if f < .5 else TONS[1] if f < .72 else TONS[0] if f < .95 else TONS[4]; u, w = ecran(Z, x, y0-v); L.append((u, w, e*r.uniform(.12, .5), max(1., e*r.uniform(.008, .026)), max(-.8, min(.8, pente)), ton(c)))
    return s+clip(forme_, coups(L))
@functools.lru_cache(None)
def ciel_traits():
    """Le ciel au pinceau sec, autour du soleil ; et le soleil lui-même, un peu usé."""
    r = random.Random(61); L = []
    for _ in range(900):
        x, y = r.uniform(-40, 1120), r.uniform(-10, FO.HZ-20)
        if math.hypot(x-M.SX, y-M.SY) > M.SR*1.66: k = y/FO.HZ; L.append((x, y, r.uniform(40, 190), r.uniform(1.2, 3.6), r.uniform(-.03, .03), r.choice([teinte('#18222a', '#26343d', k), teinte('#131c22', '#1e2b33', k), teinte('#1d2932', '#2f404a', k)])))
    return coups(L)
def degrade(x, y, R, tons):
    """Une lueur en dégradé, sans bord : le grain du papier fait le reste."""
    _n = f'dg{abs(hash((round(x), round(y), round(R[0]), tons))) % 10**8}'; a = R[0]; T = sorted(zip(R, tons), key=lambda q: q[0]); st = ''.join(f'<stop offset="{q/a*.86:.3f}" stop-color="{c}" stop-opacity="{1 if j < len(T)-1 else .85}"/>' for j, (q, c) in enumerate(T))
    return f'<radialGradient id="{_n}" gradientUnits="userSpaceOnUse" cx="{x:.1f}" cy="{y:.1f}" r="{a:.1f}">{st}<stop offset="1" stop-color="{T[-1][1]}" stop-opacity="0"/></radialGradient>'+f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{a:.1f}" fill="url(#{_n})"/>'
def brancher(A):
    """Remplace, dans l'animation, tout ce qui faisait plastique."""
    FO.sol = sol; A._nuit = lambda: ''; ciel0 = A._ciel
    @functools.lru_cache(None)
    def _ciel(): a, b = ciel0(); return a+ciel_traits(), b
    A._ciel = _ciel; h0 = A.halo; A.halo = lambda x, y, R, tons, graine=1, ky=1.: degrade(x, y, tuple(R), tuple(tons)) if R[0] > 60 else h0(x, y, R, tons, graine, ky); AF.image = image_
def imprimer(dossier, papier=.10, grain=.10):
    """Pour les vidéos d'essai : le grain et le gaufrage que le lecteur ajoute, au même calcul (lumière dure)."""
    import subprocess
    rel = np.asarray(Image.open('img/matiere/relief.webp').convert('RGB').resize((AF.W, AF.H)), 'float32')/255; q = Image.open('img/matiere/grain.webp').convert('RGB').resize((512, 512)); G_ = np.tile(np.asarray(q, 'float32')/255, (4, 4, 1))
    dur = lambda a, b: np.where(b < .5, 2*a*b, 1-2*(1-a)*(1-b))
    for i, f in enumerate(sorted(Path(dossier).glob('[0-9]*.jpg'))):
        x, y = ((0, 0), (17, 31), (33, 9), (7, 22))[int(i/3) % 4]; a = np.asarray(Image.open(f), 'float32')/255; a = a+(dur(a, rel)-a)*papier; b = G_[y*10:y*10+AF.H, x*10:x*10+AF.W]; a = a+(dur(a, b)-a)*grain; o = Path(dossier+'-papier'); o.mkdir(exist_ok=True); Image.fromarray((a.clip(0, 1)*255).astype('uint8')).save(o/f.name, quality=95)
from pathlib import Path
