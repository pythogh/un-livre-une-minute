"""La planche jaune, dans l'ordre et légendée, et une copie de chaque plan : out/germinal-jaune/ordre/plan-NN.jpg. python3 …/planche.py [dernier plan]"""
import glob, os, re, shutil, sys, textwrap
from PIL import Image, ImageDraw, ImageFont
D = 'livres/12-zola-germinal/'; N = int(sys.argv[1]) if len(sys.argv) > 1 else 41; NOM = {6: '6b', 8: '8b', 13: '13b'}
V = {int(m[1]): l.split(' | ')[3] for l in open(D+'decoupage.md') if (m := re.match(r'\| (\d+) \|', l))}
F = [f for f in glob.glob('/usr/share/fonts/**/*.ttf', recursive=True) if 'LiberationSans-Regular' in f or f.endswith('/DejaVuSans.ttf')][0]
f, b = ImageFont.truetype(F, 27), ImageFont.truetype(F, 46); W, H, T, C, G = 540, 680, 150, 6, 24
os.makedirs('out/germinal-jaune/ordre', exist_ok=True); S = Image.new('RGB', (C*(W+G)+G, -(-N//C)*(H+T+G)+G), 'white'); d = ImageDraw.Draw(S)
for n in range(1, N+1):
    x, y = G+(n-1) % C*(W+G), G+(n-1)//C*(H+T+G); src = f'out/germinal-jaune/p{NOM.get(n, f"{n:02}")}.jpg'
    if os.path.exists(src): S.paste(Image.open(src).resize((W, H), 1), (x, y)); shutil.copy(src, f'out/germinal-jaune/ordre/plan-{n:02}.jpg'); os.makedirs('out/germinal-jaune/lecteur', exist_ok=True); shutil.copy(src, f'out/germinal-jaune/lecteur/p{n:02}.jpg')
    else: d.rectangle((x, y, x+W, y+H), fill='#e6e8e4'); d.text((x+W/2, y+H/2), 'pas encore dessiné', fill='#666', font=f, anchor='mm')
    d.text((x, y+H+6), str(n), fill='#111', font=b); d.multiline_text((x+66, y+H+12), '\n'.join(textwrap.wrap(V[n], 32)), fill='#222', font=f, spacing=6)
S.save(D+'planche-jaune.jpg', quality=87)
