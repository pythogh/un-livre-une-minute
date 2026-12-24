"""Images fixes : python3 voir.py sortie.jpg 1 2 5 …  (planche) ; python3 voir.py --tout  → out/parfum-fixe/pXX.jpg"""
import sys, concurrent.futures as cf
from pathlib import Path
sys.path[:0] = [__file__.rsplit('/', 1)[0], 'outils']
from PIL import Image
from base import image
def un(n):
    import fixes; from lum import MOT
    return n, image(getattr(fixes, f'p{n:02}')(), MOT)
if __name__ == '__main__':
    tout = sys.argv[1] == '--tout'; N = list(map(int, sys.argv[2:])) or list(range(1, 36))
    with cf.ProcessPoolExecutor(2) as ex: I = [Image.fromarray(x) for _, x in ex.map(un, N)]
    if tout:
        O = Path('out/parfum-fixe'); O.mkdir(parents=True, exist_ok=True)
        for n, x in zip(N, I): x.save(O/f'p{n:02}.jpg', quality=96)
    else:
        c = min(len(I), 4 if len(I) > 6 else 3); w, h = (460, 579) if c == 4 else (620, 781); im = Image.new('RGB', (c*(w+6), -(-len(I)//c)*(h+6)), 'white')
        for k, x in enumerate(I): im.paste(x.resize((w, h), Image.LANCZOS), (k % c*(w+6), k//c*(h+6)))
        im.save(sys.argv[1], quality=90)
