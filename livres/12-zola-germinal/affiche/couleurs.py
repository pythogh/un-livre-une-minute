"""La même image dans une autre couleur : toutes les teintes passent par une seule gamme, du noir au blanc. python3 .../couleurs.py out/germinal-couleurs"""
from chaud import *
import chaud as CH
GAMMES = {'Jaune doré (actuel)': None,
 'Jaune citron': [(0, '#0a0a07'), (14, '#0f0f09'), (32, '#1d1d0c'), (48, '#33320f'), (72, '#5a5814'), (112, '#8f8c1c'), (160, '#c6c125'), (198, '#efe636'), (222, '#faf6c4'), (255, '#fffef0')],
 'Rouge': [(0, '#0b0606'), (14, '#100808'), (32, '#220c0c'), (48, '#3a1010'), (72, '#641515'), (112, '#9c1d1b'), (160, '#cf2c25'), (198, '#ee5a45'), (222, '#fbe3d8'), (255, '#fff8f3')]}
def teindre(s, G):
    if not G: return s
    @functools.lru_cache(None)
    def f(h):
        r, v, b = (int(h[i:i+2], 16) for i in (1, 3, 5)); L = .3*r+.59*v+.11*b; (a, c), (a2, c2) = next(q for q in zip(G, G[1:]) if L <= q[1][0]); return teinte(c, c2, (L-a)/(a2-a))
    return re.sub(r'#[0-9a-fA-F]{6}', lambda m: f(m[0].lower()), s)
if __name__ == '__main__':
    from PIL import ImageDraw, ImageFont
    o = sys.argv[1]; N = list(GAMMES); rendre(lambda t: teindre(h3(), GAMMES[N[round(t)]]), o, 0, 3, instants=range(3)); W_1, H_1 = 640, 806; im = Image.new('RGB', (3*W_1+96, H_1+90), '#f4efe4'); d = ImageDraw.Draw(im)
    for i, n in enumerate(N): x = 24+i*(W_1+24); im.paste(Image.open(f'{o}/{i*15:04}.jpg').resize((W_1, H_1), Image.LANCZOS), (x, 20)); d.text((x, H_1+34), n, '#111', ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26))
    im.save(f'{o}/germinal-trois-couleurs.jpg', quality=93)
