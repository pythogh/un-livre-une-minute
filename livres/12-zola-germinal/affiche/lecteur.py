"""Met le livre à jour dans le lecteur : images animées, descriptions du découpage, planche.
Plans 1 à 6 : out/germinal-ouverture (ouverture6.py). Plans 7 à 10 : out/germinal-suite (suite9.py, à partir de 10,87 s). Le 11 (ancienne animation) et les images fixes 12 à 41 restent celles de img/, sans être réencodées. python3 livres/12-zola-germinal/affiche/lecteur.py"""
import re, shutil, subprocess, sys
from pathlib import Path
from PIL import Image
sys.path.insert(0, 'outils'); import book
A = 'livres/12-zola-germinal/'; S = '12-zola-germinal'; K7, K11 = 163, 299; D_, J_ = Path('out/germinal-lecteur'), Path('out/germinal-jaune'); shutil.rmtree(D_, ignore_errors=True); D_.mkdir(parents=True); J_.mkdir(parents=True, exist_ok=True)
G_ = Path('out/germinal-img'); shutil.rmtree(G_, ignore_errors=True); shutil.copytree(f'img/{S}', G_)
for i in range(K11): shutil.copy(f'out/germinal-{"ouverture" if i < K7 else "suite"}/{i:04}.jpg', D_/f'{i:04}.jpg')
N11 = len(list(G_.glob('*-p11_*.webp')))
for i in range(N11): Image.open(G_/f'{S}-p11_{i}.webp').save(D_/f'{K11+i:04}.jpg', quality=96)
shutil.copy(f'out/germinal-suite/{K11:04}.jpg', D_/f'{K11:04}.jpg')         # l'image de la coupe sert aux deux plans
M_ = {1: 6, 2: 44, 3: 66, 4: 88, 5: 112, 6: 160, 7: 199, 8: 226, 9: 262, 10: 296, 11: K11+N11-6}
for n in range(1, 42): Image.open(D_/f'{M_[n]:04}.jpg' if n in M_ else G_/f'{S}-p{n:02}_0.webp').convert('RGB').save(J_/f'p{ {6: "6b", 8: "8b", 13: "13b"}.get(n, f"{n:02}")}.jpg', quality=95)
subprocess.run([sys.executable, A+'affiche/planche.py'], check=True)
D = [c[4].strip() for l in open(A+'decoupage.md') if re.match(r'\| \d+ \|', l) for c in [l.strip().strip('|').split(' | ')]]
h = open('index.html', encoding='utf-8').read(); e = book.load_books(h)['germinal']; assert len(D) == len(e['P'])
for q, d in zip(e['P'], D): q[2] = d
e['continu'] = 1; e['fx'].update(papier=0, grain=0, trame=0)                     # l'artiste refuse l'effet papier pour ce livre
open('index.html', 'w', encoding='utf-8').write(book.add_book(h, 'germinal', e))
subprocess.run([sys.executable, 'outils/decoupe.py', 'germinal', str(D_), '--reste', str(J_/'lecteur')], check=True)
for f in Path(f'img/{S}').glob('*.webp'):
    if int(re.search(r'-p(\d+)_', f.name)[1]) >= 11 and (G_/f.name).exists(): shutil.copy(G_/f.name, f)      # les images qui n'ont pas changé
