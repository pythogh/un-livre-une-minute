"""Livre 05, l'épisode entier, en temps de voix. Depuis la racine du dépôt :
PYTHONPATH=outils python3 livres/05-ionesco-rhinoceros/affiche/episode.py [début fin]  →  out/rhino-episode/0000.jpg…
Puis : python3 outils/decoupe.py rhinoceros out/rhino-episode"""
import sys
from commun import *
import affiche, cv2, resvg_py, io
import lot1, lot2, lot3, lot4

_image = affiche.image
def image_mate(svg, motifs=None):
    """Le relief gravé partout, sauf sur le papier du journal : sur ses bords, il lui donnait l'air d'un plastique."""
    if not MAT: return _image(svg, motifs)
    brut = lambda q: np.asarray(Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}">{q}</svg>', width=W, height=H))).convert('RGB'))
    a = brut(svg); m = cv2.GaussianBlur(brut(fond('#000000')+''.join(MAT))[..., 0].astype('float32')/255, (0, 0), 1.2)[..., None]; return (a*m+affiche.foulage(a)*(1-m)).astype('uint8')
affiche.image = image_mate

def dessin(t):
    MAT.clear(); return next(m.dessin(t) for m, fin in ((lot1, 18.80), (lot2, 34.84), (lot3, 50.4), (lot4, 1e9)) if t < fin)

if __name__ == '__main__':
    a, b = map(float, sys.argv[1:3]) if len(sys.argv) > 2 else (0, 72.27); rendre(dessin, 'out/rhino-episode', a, b)
