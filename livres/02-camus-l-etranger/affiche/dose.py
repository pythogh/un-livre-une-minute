"""Livre 2 · essai de dosage, sans rien redessiner : le noir prend la place du bleu, le bleu ne reste que sur la chemise de Meursault.
PYTHONPATH=outils python3 …/dose.py instants…   → out/camus-dose (avant : out/camus-episode)"""
import re, sys, colorsys
from lot29 import *
import pilotes
OUT = 'out/camus-dose'
CH = {'#1f6fc4': '#1f6fc5', '#154a86': '#154a87', '#1b2f52': '#1b2f53'}           # la chemise et les cheveux : marqués pour rester bleus
_h = pilotes.homme
class Marque(str):
    """Garde la marque quand un autre personnage est recoloré à partir de Meursault."""
    def replace(s, a, b, *n): return Marque(str.replace(str.replace(s, CH.get(a, a), b, *n), a, b, *n))
def homme_(*a, **k):
    s = _h(*a, **k)
    if k.get('vide'): return s
    for x, y in CH.items(): s = s.replace(x, y)
    return Marque(s)
for m in list(sys.modules.values()):
    for n, v in list(getattr(m, '__dict__', {}).items()):
        if v is _h and n != '_h': setattr(m, n, homme_)
GARDE = set(CH.values())
@lru_cache(None)
def noir(c):
    """Un bleu devient un noir chaud de même rang ; les bleus très clairs deviennent du papier."""
    if c in GARDE: return c
    r, g_, b = [int(c[i:i+2], 16)/255 for i in (1, 3, 5)]; h, l, s = colorsys.rgb_to_hls(r, g_, b)
    if not (.52 < h < .72 and s > .18): return c
    return teinte('#0d090b', '#33292c', l/.46) if l < .46 else teinte('#33292c', '#efe2c6', min(1, (l-.46)/.30))
def dose(s): return re.sub(r'#[0-9a-fA-F]{6}', lambda m: noir(m[0].lower()), s)
def dessin(t): return dose(episode(t))
if __name__ == '__main__': rendre(dessin, OUT, 0, 0, instants=[float(a) for a in sys.argv[1:]])
