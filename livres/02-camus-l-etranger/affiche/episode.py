"""Livre 2 · l'épisode entier, en temps de voix. Une image par quinzième de seconde.
PYTHONPATH=outils python3 livres/02-camus-l-etranger/affiche/episode.py [début fin | instants…]
puis python3 outils/decoupe.py camus out/camus-episode

pilotes.py : silhouettes, trous · marche.py : la marche · large.py : 2, 16 à 18, 20-21 · lot1.py : 1, 3 à 14 · lot2.py : 18, 19, 25 à 28 · lot3.py : 1 à 7, 15, 22 à 24 · lot4.py : 11 à 13, 29 · lot15.py : 4 → 5 et l'ordre de l'épisode · reprises*.py : dessins de départ"""
from lot18 import *
SORTIE = 'out/camus-episode'


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    if len(A) == 2: rendre(episode, SORTIE, *A)
    elif A: rendre(episode, SORTIE, 0, 0, instants=A)
    else: rendre(episode, SORTIE, 0, 69.94)
