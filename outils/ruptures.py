"""Repère les coupures : ce qui surgit ou disparaît d'un coup. Entre deux images, le dessin doit changer d'autant moins que l'on resserre le temps. On resserre par moitiés, du côté qui change le plus, puis on compare aux instants voisins : ce qui change d'un seul coup est une coupure.
Usage : python3 outils/ruptures.py livres/<slug>/affiche <module> debut fin   (le module contient dessin(t), et MOT ou MOTIFS s'il a ses propres trames, ou vue(t) : l'image en 405 × 510).
À lancer avant chaque envoi, sur les plans modifiés et leurs raccords. preuve.py ne voit que les sauts de toute l'image ; ici, un oiseau suffit."""
import sys, importlib, io, concurrent.futures as cf
from functools import lru_cache
import numpy as np, cv2
sys.path[:0] = [sys.argv[1], 'outils']; M = importlib.import_module(sys.argv[2])        # le dossier du livre d'abord, comme au rendu : L'Étranger a son propre marche.py
import resvg_py
from PIL import Image
import affiche; MOT = next((getattr(M, k) for k in ('MOT', 'MOTIFS') if hasattr(M, k)), None) or affiche.trames()        # les mêmes trames qu'au rendu
a, b = (float(x) for x in sys.argv[3:5]) if len(sys.argv) > 4 else (0, 80); FPS = 15
@lru_cache(12)
def vue(t):
    if hasattr(M, 'vue'): return cv2.GaussianBlur(M.vue(t), (3, 3), 0)
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1360">{MOT}{M.dessin(t)}</svg>'
    return cv2.GaussianBlur(np.asarray(Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=s, width=405, height=510))).convert('RGB')), (3, 3), 0)
def ecart(u, v):
    d = cv2.absdiff(vue(round(u, 6)), vue(round(v, 6))).max(2); return d, int((d > 14).sum())
def fouille(i):
    u, v = i/FPS, (i+1)/FPS
    try:
        if ecart(u, v)[1] < 25: return None
        for _ in range(10):        # jusqu'au quinze-millième de seconde : le geste le plus rapide n'y bouge plus, une coupure y reste entière
            m = (u+v)/2; g, d = ecart(u, m)[1], ecart(m, v)[1]; u, v = (u, m) if g >= d else (m, v)
            if max(g, d) < 12: return None
        h = v-u; d = ecart(u, v)[0]; K = np.ones((3, 3), np.uint8); n1, n2 = (cv2.dilate(ecart(*q)[0], K) for q in ((max(0, u-h), u), (v, v+h)))        # un mouvement change autant avant et après ; une coupure, non
        m = ((d > 12) & (d > 3*n1.astype(int)) & (d > 3*n2.astype(int))).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)); k, _, s, _ = cv2.connectedComponentsWithStats(m); r = 1080/405; L = sorted((q for q in s[1:] if q[4] > 9), key=lambda q: -q[4])
        return (u, sum(int(q[4]) for q in L), int(d[m > 0].max()), '  '.join(f'[{q[0]*r:.0f},{q[1]*r:.0f} {q[2]*r:.0f}x{q[3]*r:.0f}]' for q in L[:3])) if L else None
    except Exception as e: return u, 0, 0, repr(e)[:120]
if __name__ == '__main__':
    n = 0
    with cf.ProcessPoolExecutor(2) as ex:
        for r in ex.map(fouille, range(int(a*FPS), int(b*FPS)), chunksize=8):
            if r: g = r[1] == 0 or r[1] >= 150 and r[2] >= 65; n += g; print(f'{r[0]:7.3f} s  surface {r[1]:6d}  écart {r[2]:3d}  {r[3]}'+('   << À REGARDER' if g else ''), flush=True)
    print(n, 'à regarder ; les autres lignes sont des bords qui bougent de moins d’un pixel')
