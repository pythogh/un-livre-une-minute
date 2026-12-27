"""planches.jpg : la piste à côté des livres 8 et 11 ; controle.jpg : avec les sous-titres ; plan-4.jpg à plan-9.jpg. python3 feuilles.py <dossier des planches>"""
import glob, json, os, sys
from pathlib import Path
import cv2
from PIL import Image, ImageDraw, ImageFont
ICI = Path(__file__).resolve().parent; RAC = ICI.parents[2]; os.chdir(RAC); sys.path.insert(0, 'outils')
from scene import matiere_lecteur
M = matiere_lecteur(); d = Path(sys.argv[1]); W, H = 540, 680; FD = (244, 238, 221); G = '08-huxley-le-meilleur-des-mondes'; Ns = range(4, 10)
F = lambda t: ImageFont.truetype('livres/11-gary-les-cerfs-volants/affiche/EBGaramond.ttf', t)
def mat(im): return Image.fromarray(cv2.cvtColor(M(cv2.resize(im, (1080, 1360), interpolation=cv2.INTER_CUBIC), 0), cv2.COLOR_BGR2RGB))
def milieu(b, p): L = sorted(glob.glob(f'img/{b}/{b}-p{p:02d}_*.webp'), key=lambda f: int(f.split('_')[-1][:-5])); return cv2.imread(L[len(L)//2])
A = [mat(cv2.imread(str(d/f'p{i}.png'))) for i in Ns]; o = Image.new('RGB', (6*(W+14)+14, 2*(H+60)+14), FD); g = ImageDraw.Draw(o)
for r, L in enumerate(([(f"L'Étranger, plan {n}", im) for n, im in zip(Ns, A)], [(f'{t}, plan {p}', mat(milieu(b, p))) for t, b, p in (('Livre 11', '11-gary-les-cerfs-volants', 31), ('Livre 8', '08-huxley-le-meilleur-des-mondes', 22), ('Livre 11', '11-gary-les-cerfs-volants', 11), ('Livre 8', '08-huxley-le-meilleur-des-mondes', 29), ('Livre 11', '11-gary-les-cerfs-volants', 16), ('Livre 8', '08-huxley-le-meilleur-des-mondes', 15))])):
    for i, (n, im) in enumerate(L): x, y = 14+i*(W+14), r*(H+60); g.text((x, y+8), n, fill=(20, 20, 30), font=F(34)); o.paste(im.resize((W, H), Image.LANCZOS), (x, y+54))
o.save(ICI/'planches.jpg', quality=90)
V = json.load(open('voix/02-camus-l-etranger.timings.json'))['voices']; o = Image.new('RGB', (3*(W+14)+14, 2*(H+14)+14), FD)
for i, (n, im) in enumerate(zip(Ns, A)):
    im = im.copy(); g = ImageDraw.Draw(im); f = F(52); L = ['']
    for w in V[n-1].split():
        if g.textlength(L[-1]+' '+w, font=f) > 800: L.append('')
        L[-1] = (L[-1]+' '+w).strip()
    for q, l in enumerate(L): w = g.textlength(l, font=f); y = 909+q*92; g.rectangle((540-w/2-10, y+18, 540+w/2+34, y+94), fill=(31, 111, 196)); g.rectangle((540-w/2-22, y+6, 540+w/2+22, y+82), fill=(255, 253, 247)); g.text((540-w/2, y+10), l, fill=(34, 29, 31), font=f)
    o.paste(im.resize((W, H), Image.LANCZOS), (14+i % 3*(W+14), 14+i//3*(H+14))); cv2.imwrite(str(ICI/f'plan-{n}.jpg'), cv2.imread(str(d/f'p{n}.png')), [1, 92])
o.save(ICI/'controle.jpg', quality=90)
