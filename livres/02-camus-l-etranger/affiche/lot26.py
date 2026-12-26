"""Livre 2 · le télégramme (1 à 4) : une feuille presque vide, le ruban du télégraphe qui porte les deux phrases. Plus de cases, de nom, de tampon ni de plis.
PYTHONPATH=outils python3 …/lot26.py [début fin | instants…]"""
from lot25 import *
import re, lot25 as L25, lot3 as L3
from plan3b import F1
OUT = 'out/camus-lot26'
L3.TELEGRAMME = lru_cache(None)(F1)


def episode(t):
    s = L25.episode(t); return re.sub(r'<path[^>]*#c9b27c[^>]*/>', '', s) if t < 9 else s
dessin = episode


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, *A) if len(A) == 2 else rendre(episode, OUT, 0, 0, instants=A)
