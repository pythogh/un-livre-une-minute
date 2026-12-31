"""Livre 2 · 20 et 21, idée A reprise dans le cadre du plan 19 : même plage, mêmes hommes ; les oiseaux s'envolent du rocher (images fixes, à juger).
PYTHONPATH=outils python3 …/tirs2.py"""
from tirs import *
OUT = 'out/camus-tirs2'
def lieu(t):
    s = fond(JA)+L25.sans_tir(lambda: L16.scene(t, 0))
    for a, b in L23.APRES: s = s.replace(a, a+b)
    return s
def nuee(n, seed, portee):
    """Ils partent du haut du rocher et s'ouvrent en éventail vers la gauche ; rien ne passe devant les deux hommes."""
    r = random.Random(seed); P = []; X, Y = 940, 330
    for i in range(6000):
        if len(P) == n: break
        a = math.radians(r.uniform(146, 262)); d = 70+portee*r.random()**.72; x, y = X+d*C(a), Y+d*S(a)*.80; k = .30+.62*(d/1100)*r.uniform(.7, 1.25)
        if not (-30 < x < 1060 and 24 < y < 700) or (x > 800 and y > 290) or any(math.hypot(x-u, y-v) < 62*(k+w) for u, v, w in P): continue
        P.append((x, y, k))
    return ''.join(oiseau(x, y, k, math.degrees(math.atan2(y-Y, x-X))*.0+r.uniform(-24, 16), r.uniform(-.6, 1)) for x, y, k in P)
def dessine(k):
    k = int(round(k)); return [lambda: lieu(43.0), lambda: lieu(G_.TIRS[0]+.30)+nuee(6, 5, 260), lambda: lieu(46.2)+nuee(74, 8, 1120)][k]()
if __name__ == '__main__':
    rendre(dessine, OUT, 0, 0, instants=range(3))
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 32); w, h, m = 860, 1083, 26; im = Image.new('RGB', (3*w+4*m, h+64+m), '#f4efe6'); d = ImageDraw.Draw(im)
    for i, n in enumerate(('juste avant', '« il tire »', '« encore quatre fois »')): x = m+i*(w+m); im.paste(Image.open(f'{OUT}/{15*i:04}.jpg').resize((w, h), Image.LANCZOS), (x, 60)); d.text((x, 14), n, font=f, fill='#241e21')
    im.save('out/envoi/coups-de-feu-oiseaux.jpg', quality=91)
