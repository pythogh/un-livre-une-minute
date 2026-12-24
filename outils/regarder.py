"""Regarder un passage image par image, sans rien calculer d'autre : la relecture avant de montrer.

    python3 outils/regarder.py livres/<slug>/affiche sortie.jpg <debut> <fin> [pas] [--zoom x y largeur]

pas : secondes entre deux images (0.13 pour un raccord, 0.07 pour un geste). --zoom : autour d'un point, dans le repère 1080 × 1360.
Le dossier doit contenir anim.py avec dessin(t) et image(svg), t en secondes de la voix."""
import concurrent.futures as cf, math, sys, traceback
from pathlib import Path


def une(q):
    t, z = q
    import anim as A
    from PIL import Image
    try: im = Image.fromarray(A.image(A.dessin(t)))
    except Exception: return traceback.format_exc()[-400:]
    if not z: return im.resize((216, 272), Image.LANCZOS)
    k = im.width/1080; x, y, w = (v*k for v in z); return im.crop((int(x-w/2), int(y-w*.7), int(x+w/2), int(y+w*.7))).resize((230, 322), Image.LANCZOS)


if __name__ == '__main__':
    from PIL import Image, ImageDraw
    a = sys.argv[1:]; z = None
    if '--zoom' in a: i = a.index('--zoom'); z = tuple(float(v) for v in a[i+1:i+4]); del a[i:i+4]
    if len(a) < 4: sys.exit(__doc__)
    ici = Path(__file__).resolve().parent; sys.path[:0] = [str(ici), str(Path(a[0]).resolve())]
    d, f, pas = float(a[2]), float(a[3]), float(a[4]) if len(a) > 4 else .2; T = [round((d+i*pas)*15)/15 for i in range(int((f-d)/pas+1e-6)+1)]; T = sorted(set(T))
    with cf.ProcessPoolExecutor() as ex: I = list(ex.map(une, [(t, z) for t in T]))
    w, h = (230, 322) if z else (216, 272); C = 8 if z else 9; o = Image.new('RGB', (C*(w+2), math.ceil(len(T)/C)*(h+2)), 'white'); g = ImageDraw.Draw(o)
    for i, (t, im) in enumerate(zip(T, I)):
        X, Y = i % C*(w+2), i//C*(h+2)
        if isinstance(im, str): print(f'{t:.2f}', im); continue
        o.paste(im, (X, Y)); g.text((X+4, Y+3), f'{t:.2f}', fill='red')
    o.save(a[1], quality=90); print(a[1], len(T), 'images')
