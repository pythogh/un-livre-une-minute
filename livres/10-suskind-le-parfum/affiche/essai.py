"""Contrôle : python3 essai.py module fonction sortie.jpg t1 t2 … — une planche de quelques instants."""
import sys, importlib, concurrent.futures as cf
sys.path[:0] = [__file__.rsplit('/', 1)[0], 'outils']
from PIL import Image
from base import *
def un(a): m, f, t = a; return Image.fromarray(image(getattr(importlib.import_module(m), f)(t), MOTIFS)).resize((400, 504), Image.LANCZOS)
if __name__ == '__main__':
    m, f, o, *T = sys.argv[1:]; n = min(6, len(T))
    with cf.ProcessPoolExecutor(2) as ex: I = list(ex.map(un, [(m, f, float(t)) for t in T]))
    im = Image.new('RGB', (n*404, -(-len(I)//n)*508), 'white')
    for i, x in enumerate(I): im.paste(x, (i % n*404, i//n*508))
    im.save(o, quality=88)
