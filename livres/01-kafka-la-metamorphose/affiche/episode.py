"""Livre 1 · l'épisode entier, en temps de voix. Une image par quinzième de seconde.
PYTHONPATH=outils python3 livres/01-kafka-la-metamorphose/affiche/episode.py [début fin | instants…]
puis python3 outils/decoupe.py kafka out/kafka-episode

pilotes.py : 1, 2, 4, 5, 22 · lot1.py : 3, 6 à 8, 10, 11 · lot2.py : 12 à 19, 21 · scandale.py : 20 · lot3.py : 9, 23 à 26"""
import scandale as X
from lot3 import *
import lot2 as L2
SORTIE = 'out/kafka-episode'


def image_finale(t):
    if X.DEB <= t < PIV[0]: return image(X.planA(t))
    if PIV[0] < t < PIV[1]: return pivot(t, None, lambda u: L2.plan2021(min(u, 52.2), True))
    return image3(t)


def _une(i): Image.fromarray(bords(image_finale(i/FPS))).save(Path(SORTIE)/f'{i:04}.jpg', quality=96)
if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]; Path(SORTIE).mkdir(parents=True, exist_ok=True)
    ids = range(round(A[0]*FPS), round(A[1]*FPS)) if len(A) == 2 else [round(a*FPS) for a in A] or range(0, 992)
    with cf.ProcessPoolExecutor(os.cpu_count()) as ex: list(ex.map(_une, ids, chunksize=4))
