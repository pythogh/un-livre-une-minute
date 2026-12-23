"""Livre 8 · tout l'épisode en volume, 0 à 79 s, en temps absolu de la voix.
PYTHONPATH=outils python3 livres/08-huxley-le-meilleur-des-mondes/affiche/film.py [début fin] | essai <instants>"""
import sys, os, concurrent.futures as cf
from pathlib import Path
from PIL import Image
def dessin(t):
    if t < 27.05: from monde1 import debut; return debut(t)
    from monde2 import suite; return suite(t)
OUT = Path('out/huxley-vol')
def _une(a): i, d = a; Image.fromarray(dessin(i/15)).save(Path(d)/f'{i:04}.jpg', quality=95)
if __name__ == '__main__':
    A = sys.argv[1:]; essai = A[:1] == ['essai']; D = Path(str(OUT)+'-essai') if essai else OUT; D.mkdir(parents=True, exist_ok=True)
    I = [round(float(x)*15) for x in A[1:]] if essai else range(*(round(float(x)*15) for x in (A if len(A) > 1 else (0, 79))))
    with cf.ProcessPoolExecutor(os.cpu_count()) as ex: list(ex.map(_une, [(i, D) for i in I], chunksize=3))
