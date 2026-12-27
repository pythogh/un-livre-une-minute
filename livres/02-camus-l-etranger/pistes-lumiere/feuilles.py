"""Les feuilles à montrer. python3 feuilles.py <dossier des planches> : planches.jpg (à côté du livre 11), controle.jpg (sous-titres à leur place, dans l'ordre), et plan-1.jpg à plan-10.jpg, sans matière."""
import json, os, sys
from pathlib import Path
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
ICI = Path(__file__).resolve().parent; RAC = ICI.parents[2]; os.chdir(RAC); sys.path.insert(0, 'outils')
from scene import matiere_lecteur
M = matiere_lecteur(); d = Path(sys.argv[1]); W, H = 540, 680; FD = (244, 238, 221); G = '11-gary-les-cerfs-volants'
F = lambda t: ImageFont.truetype('livres/11-gary-les-cerfs-volants/affiche/EBGaramond.ttf', t)
def mat(im): return Image.fromarray(cv2.cvtColor(M(cv2.resize(im, (1080, 1360), interpolation=cv2.INTER_CUBIC), 0), cv2.COLOR_BGR2RGB))
A = [mat(cv2.imread(str(d/f'p{i}.png'))) for i in range(1, 11)]
B = [('plan 15', 'p15_8'), ('plan 25', 'p25_12'), ('plan 14', 'p14_10'), ('plan 4', 'p04_20'), ('plan 30', 'p30_16')]
o = Image.new('RGB', (5*(W+14)+14, 3*(H+60)+14), FD); g = ImageDraw.Draw(o)
for i, im in enumerate(A): x = 14+i%5*(W+14); y = i//5*(H+60); g.text((x, y+8), f"L'Étranger, plan {i+1}", fill=(20, 20, 30), font=F(34)); o.paste(im.resize((W, H), Image.LANCZOS), (x, y+54))
for i, (n, f) in enumerate(B): x = 14+i*(W+14); y = 2*(H+60); g.text((x, y+8), f'Les Cerfs-volants, {n}', fill=(20, 20, 30), font=F(34)); o.paste(mat(cv2.imread(f'img/{G}/{G}-{f}.webp')).resize((W, H), Image.LANCZOS), (x, y+54))
o.save(ICI/'planches.jpg', quality=90)
V = json.load(open('voix/02-camus-l-etranger.timings.json'))['voices']; o = Image.new('RGB', (5*(W+14)+14, 2*(H+14)+14), FD)
for i, im in enumerate(A):
    im = im.copy(); g = ImageDraw.Draw(im); f = F(52); L = ['']
    for w in V[i].split():
        if g.textlength(L[-1]+' '+w, font=f) > 800: L.append('')
        L[-1] = (L[-1]+' '+w).strip()
    for n, l in enumerate(L): w = g.textlength(l, font=f); y = 909+n*92; g.rectangle((540-w/2-10, y+18, 540+w/2+34, y+94), fill=(31, 111, 196)); g.rectangle((540-w/2-22, y+6, 540+w/2+22, y+82), fill=(255, 253, 247)); g.text((540-w/2, y+10), l, fill=(34, 29, 31), font=f)
    o.paste(im.resize((W, H), Image.LANCZOS), (14+i%5*(W+14), 14+i//5*(H+14)))
o.save(ICI/'controle.jpg', quality=90)
for i in range(1, 11): cv2.imwrite(str(ICI/f'plan-{i}.jpg'), cv2.imread(str(d/f'p{i}.png')), [1, 92])
