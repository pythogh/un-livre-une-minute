"""Reconstitue les études fixes retenues, sans écriture dans le lecteur."""
import json
import sys
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[3]/'outils'))
import riso as R
from moteur import Calque, Plan, rendu

SOURCE = Path(__file__).with_name('calques.json')
ROOT = SOURCE.parents[3]


def plan(numero, duree=1):
    R.use_palette('#d0142c', '#c9a227', shadow='#2a0a0e')
    R.use_finish('propre')
    calques = json.loads(SOURCE.read_text())[str(numero)]
    layers = {k: Calque(**v) for k,v in calques.items()}
    if int(numero)==19:
        layers['lampadaire'].position = lambda t: (440-1744*t,0)
    return Plan(duree,layers)


def quai():
    """Étude du travelling en 32 images, à recaler sur la voix au montage."""
    import io
    import math
    import numpy as np
    import resvg_py
    from PIL import Image

    def raster(c):
        svg = R.doc(c.dessin,7,c.sticker,wob=0 if c.sticker else 3)
        data = resvg_py.svg_to_bytes(svg_string=svg,width=540,height=680)
        return Image.open(io.BytesIO(data)).convert('RGBA')

    scene = plan(19)
    city,lamp = map(raster,scene.calques.values())
    noise = np.random.default_rng(42).normal(0,10,(680,540,1))
    frames = []
    for j in range(32):
        t = j/32
        image = city.copy()
        image.alpha_composite(lamp,(int(220-872*t),0))
        rgb = np.asarray(image.convert('RGB'))
        image = Image.fromarray((rgb+noise).clip(0,255).astype('uint8'))
        x,y = int(8+36*t),int(26+10*math.sin(6*math.pi*t))
        frames.append(image.resize((592,742)).crop((x,y,x+540,y+680)))
    dest = ROOT/'out/crime-valides/19'
    dest.mkdir(parents=True,exist_ok=True)
    frames[0].save(dest/'quai.webp',save_all=True,append_images=frames[1:],duration=60,loop=0)


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('numeros',nargs='*',choices=None)
    parser.add_argument('--quai',action='store_true')
    args = parser.parse_args()
    for number in args.numeros or ([] if args.quai else json.loads(SOURCE.read_text())):
        rendu(plan(int(number)), ROOT/'out'/'crime-valides'/f'{int(number):02}', 'fixe')
    if args.quai:
        quai()
