"""Boîte à outils des épisodes en affiche : dessin SVG, mouvement, transformation d'une forme en une autre, rendu.
Le temps `t` est toujours en secondes de la voix. Un épisode = une fonction dessin(t) qui rend le SVG de l'instant t.

    from affiche import *
    def dessin(t): return fond('#dcbd72') + el(540, mix(900, 400, rampe(0, 1, t)), 200, 200, '#bc2332')
    if __name__ == '__main__': rendre(dessin, 'out/essai', 0, 3)

Démonstration : PYTHONPATH=outils python3 outils/affiche.py"""
import concurrent.futures as cf, io, math, os, re, sys
from functools import lru_cache
from pathlib import Path
import cv2, numpy as np, resvg_py
from PIL import Image

W, H, FPS = 1080, 1360, 15
NOIR = '#241e21'

# ------------------------------------------------------------ dessin
def p(d, fill='none', st='none', w=6, op=1): return f'<path d="{d}" fill="{fill}" stroke="{st}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op}"/>'
def tr(d, st=NOIR, w=6, op=1): return p(d, 'none', st, w, op)
def el(x, y, rx, ry, fill, st='none', w=6, op=1): return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{fill}" stroke="{st}" stroke-width="{w}" opacity="{op}"/>'
def g(t, s, op=1): return f'<g transform="{t}" opacity="{op}">{s}</g>'
def fond(c, op=1): return p('M-10 -10H1100V1400H-10Z', c, op=op)
_n = [0]
def clip(d, s):
    _n[0] += 1; return f'<clipPath id="cl{_n[0]}"><path d="{d}"/></clipPath><g clip-path="url(#cl{_n[0]})">{s}</g>'
def poly(pts): return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)+'Z'
def fil(pts, c, w, op=1): return tr('M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts), c, w, op) if len(pts) > 1 else ''
def rond(x, y, r): r = round(float(r), 2); return f'M{x-r:.2f} {y:.2f}a{r:.2f} {r:.2f} 0 1 0 {2*r:.2f} 0a{r:.2f} {r:.2f} 0 1 0 {-2*r:.2f} 0Z'     # ouverture en iris, pour clip() ; le diamètre est exactement le double du rayon écrit, sinon le rond saute de quelques pixels


def lissage(pts, n=10):
    """Contour fermé et souple ; un point (x, y, 1) reste un angle vif."""
    out, N = [], len(pts)
    for i in range(N):
        a, b, c, d = (pts[(i+k) % N] for k in (-1, 0, 1, 2))
        ta = (0, 0) if len(b) > 2 else ((c[0]-a[0])/2, (c[1]-a[1])/2); tb = (0, 0) if len(c) > 2 else ((d[0]-b[0])/2, (d[1]-b[1])/2)
        for j in range(n):
            t = j/n; h = 2*t**3-3*t*t+1, t**3-2*t*t+t, -2*t**3+3*t*t, t**3-t*t
            out.append(tuple(h[0]*b[k]+h[1]*ta[k]+h[2]*c[k]+h[3]*tb[k] for k in (0, 1)))
    return out


# ------------------------------------------------------------ mouvement
def _f(a, b, t): return max(0., min(1., (t-a)/(b-a)))
def rampe(a, b, t): f = _f(a, b, t); return f*f*(3-2*f)                    # départ et arrivée doux
def sort(a, b, t): return 1-(1-_f(a, b, t))**3                             # départ franc, arrivée douce : entrées
def douce(a, b, t): f = _f(a, b, t); return f**3*(f*(6*f-15)+10)           # caméra
def amorti(u, a, k, w): return a*math.exp(-u*k)*math.sin(u*w) if u > 0 else 0   # choc qui s'éteint ; u = temps depuis le choc
def mix(a, b, k): return a+(b-a)*k
def zoom(a, b, k): return math.exp(mix(math.log(a), math.log(b), k))       # une échelle se mélange en logarithme, sinon la caméra bondit
def teinte(a, b, k): return '#%02x%02x%02x' % tuple(round(mix(int(a[i:i+2], 16), int(b[i:i+2], 16), k)) for i in (1, 3, 5))


def battre(t, x, y, nombre=3, distance=104, battements=3, couleur=NOIR):
    """Des oiseaux qui battent des ailes (dessin du Horla). t : progression du vol, de 0 à 1."""
    o = []
    for j in range(nombre):
        v = math.cos(math.tau*(battements+.14*j)*t+1.6*j); h, w = 12+19*v, 42-6*v
        o.append(f'<g opacity="1" transform="translate({x+distance*t+(-1)**j*((j+1)//2)*82+0} {y-35*t+48*j+4*v+0}) rotate({9*math.sin(j)}) scale({.72+.28*math.cos(j)}) translate(0 0)">'
                 f'<path d="M{-w} {-h} Q-13 {-h-3} 0 0 Q13 {-h-3} {w} {-h-3}" fill="none" stroke="{couleur}" stroke-width="7" stroke-linecap="round"/></g>')
    return ''.join(o)


def oiseaux(t, groupe, t0=0, vitesse=30, col=NOIR):
    """Vol du Horla : les ailes battent, chacun à son rythme. groupe : [(x, y, échelle)…]."""
    return ''.join(g(f'translate({x+vitesse*(t-t0):.1f} {y-7*(t-t0)+7*math.sin(1.3*t+j*2):.1f}) scale({k})',
                     battre((t-t0)/10+j*.037, 0, 35*((t-t0)/10+j*.037), 1, distance=0, battements=17+2.3*(j % 3), couleur=col)) for j, (x, y, k) in enumerate(groupe))


# ------------------------------------------------------------ une forme devient une autre : même nombre de points, même départ, même sens
def regulier(P, n):
    P = np.asarray(P, float); s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; u = np.linspace(0, s[-1], n); return np.c_[np.interp(u, s, P[:, 0]), np.interp(u, s, P[:, 1])]


def bez(d, n=60):
    """n points réguliers le long d'un tracé (M, L, C et Q absolus)."""
    v = [float(x) if x not in 'MLCQ' else x for x in re.findall(r'[MLCQ]|-?[\d.]+', d)]; P = []; i = 0; c = 'M'; cur = None
    while i < len(v):
        if isinstance(v[i], str): c = v[i]; i += 1
        m = {'M': 2, 'L': 2, 'Q': 4, 'C': 6}[c]; q = [np.array(v[i+k:i+k+2]) for k in range(0, m, 2)]; i += m
        if c == 'M': cur = q[0]; P.append(cur); continue
        for w in np.linspace(0, 1, 40)[1:]:
            r = [cur]+q
            while len(r) > 1: r = [a*(1-w)+b*w for a, b in zip(r, r[1:])]
            P.append(r[0])
        cur = q[-1]
    return regulier(P, n)


def contour(pts, n=160):
    """Silhouette fermée → 2n points, du sommet au milieu de la base puis retour. Deux contours se mélangent avec mix(a, b, k)."""
    c = np.asarray(pts, float)[:, :2]; x, y = c.T
    if np.sum(x*np.roll(y, -1)-np.roll(x, -1)*y) > 0: c = c[::-1]
    c = np.roll(c, -c[:, 1].argmin(), 0); base = np.where(c[:, 1] > c[:, 1].max()-6)[0]; xm = (c[base, 0].min()+c[base, 0].max())/2; b = base[np.abs(c[base, 0]-xm).argmin()]
    return np.r_[regulier(c[:b+1], n), regulier(np.r_[c[b:], c[:1]], n)]


# ------------------------------------------------------------ rendu
def foulage(im, force=1.55):
    """Seule matière gravée dans les images. Le papier, le grain et l'impression se règlent dans le lecteur."""
    a = im.astype('float32'); B = cv2.GaussianBlur(a @ np.array([.3, .59, .11], 'float32'), (0, 0), 2.2)
    E = np.pad(B, 3, mode='edge'); D = E[:-6, :-6]-E[6:, 6:]                    # bords prolongés, pas repris du côté opposé
    return (a+(np.clip(D, -90, 90)*.20*force)[..., None]).clip(0, 255).astype('uint8')


def trames(couleur=NOIR, second='#c49a36'):
    """Motifs à utiliser en remplissage : url(#tr) hachures, url(#pt) points, url(#pt2) points de la seconde encre."""
    return (f'<defs><pattern id="tr" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(-35)"><rect width="4" height="9" fill="{couleur}"/></pattern>'
            + ''.join(f'<pattern id="{i}" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(18)"><circle cx="5" cy="5" r="{r}" fill="{c}"/></pattern>' for i, r, c in (('pt', 2.6, couleur), ('pt2', 2.1, second)))+'</defs>')


def image(svg, motifs=None):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{trames() if motifs is None else motifs}{svg}</svg>'
    return foulage(np.asarray(Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=s, width=W, height=H))).convert('RGB')))


_job = {}
def _une(i): Image.fromarray(image(_job['f'](i/FPS), _job['m'])).save(Path(_job['o'])/f'{i:04}.jpg', quality=96)
def rendre(dessin, sortie, debut, fin, motifs=None, instants=None):
    """Une image par quinzième de seconde, numérotée en temps absolu (0750.jpg = 50 s). instants : seulement ces secondes, pour un contrôle."""
    Path(sortie).mkdir(parents=True, exist_ok=True); _job.update(f=dessin, o=sortie, m=motifs)
    ids = [round(t*FPS) for t in instants] if instants else range(round(debut*FPS), round(fin*FPS))
    with cf.ProcessPoolExecutor(os.cpu_count()) as ex: list(ex.map(_une, ids, chunksize=4))


def planche(sortie, debut, fin, fichier, pas=1, colonnes=8):
    """Planche contact d'un passage ; à regarder pour chaque raccord."""
    from PIL import ImageDraw
    I = [i for i in range(round(debut*FPS), round(fin*FPS)+1, pas) if (Path(sortie)/f'{i:04}.jpg').exists()]; w, h = 250, 315
    im = Image.new('RGB', (colonnes*(w+4), -(-len(I)//colonnes)*(h+18)), 'white'); d = ImageDraw.Draw(im)
    for k, i in enumerate(I):
        x, y = k % colonnes*(w+4), k//colonnes*(h+18); im.paste(Image.open(Path(sortie)/f'{i:04}.jpg').resize((w, h)), (x, y+14)); d.text((x+2, y+1), f'{i/FPS:.2f}', fill='black')
    im.save(fichier, quality=88)


def _demo(t):
    from corps import silhouette, chemin, GENOU
    s = fond('#bc2332')+el(448, 640, 392, 392, '#c49a36')+oiseaux(t, [(300, 260, .9), (420, 200, .7)])
    return s+p(chemin(silhouette(t-.3, GENOU)), NOIR)+p('M-10 1004H1100V1400H-10Z', NOIR)


if __name__ == '__main__':
    rendre(_demo, 'out/affiche-demo', 0, 2.6); planche('out/affiche-demo', 0, 2.6, 'out/affiche-demo.jpg', 3); print('out/affiche-demo.jpg')
