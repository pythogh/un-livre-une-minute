"""Planche des images clés : python3 planche.py fixes1 1 16 sortie.jpg"""
import sys
from commun import *
import concurrent.futures as cf
from PIL import ImageDraw, ImageFont
def une(a): m, n = a; return n, image(getattr(__import__(m), f'p{n:02}')())
if __name__ == '__main__':
    m, a, b, o = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; C = int(sys.argv[5]) if len(sys.argv) > 5 else 6; w, h = 330, 416
    with cf.ProcessPoolExecutor(2) as ex: R = list(ex.map(une, [(m if m != 'tout' else ('fixes1' if n < 17 else 'fixes2'), n) for n in range(a, b+1)]))
    Path('out/gary').mkdir(parents=True, exist_ok=True); im = Image.new('RGB', (C*(w+10)+10, -(-len(R)//C)*(h+34)+10), '#f4eedd'); d = ImageDraw.Draw(im); f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 18)
    for k, (n, x) in enumerate(R):
        x = Image.fromarray(x); x.save(f'out/gary/p{n:02}.jpg', quality=95); X, Y = 10+k % C*(w+10), 6+k//C*(h+34); d.text((X, Y), f'{n:02}', fill=N, font=f); im.paste(x.resize((w, h), Image.LANCZOS), (X, Y+24))
    im.save(o, quality=90)
