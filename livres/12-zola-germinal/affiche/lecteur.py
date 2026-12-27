"""Met le livre à jour dans le lecteur : planche, descriptions du découpage, images animées, et une image fixe pour les plans pas encore animés.
Plans 1 à 6 : out/germinal-ouverture (ouverture6.py). Plans 7 à 11 : l'ancienne animation, reprise telle quelle dans img/ tant que la suite n'est pas refaite. python3 livres/12-zola-germinal/affiche/lecteur.py"""
import re, shutil, subprocess, sys
from pathlib import Path
from PIL import Image
sys.path.insert(0, 'outils'); import book
A = 'livres/12-zola-germinal/'; K7 = 173; D_ = Path('out/germinal-lecteur'); shutil.rmtree(D_, ignore_errors=True); D_.mkdir(parents=True); k = K7
for i in range(K7): shutil.copy(f'out/germinal-ouverture/{i:04}.jpg', D_/f'{i:04}.jpg')
for n in range(7, 12):
    N_ = len(list(Path('img/12-zola-germinal').glob(f'*-p{n:02}_*.webp')))
    for i in range(N_): Image.open(f'img/12-zola-germinal/12-zola-germinal-p{n:02}_{i}.webp').save(D_/f'{k:04}.jpg', quality=96); k += 1
    shutil.copy(D_/f'{k-6:04}.jpg', f'out/germinal-jaune/p{"8b" if n == 8 else f"{n:02}"}.jpg')
for n, i in ((1, 6), (2, 44), (3, 66), (4, 88), (5, 112), (6, 170)): shutil.copy(D_/f'{i:04}.jpg', f'out/germinal-jaune/p{"6b" if n == 6 else f"{n:02}"}.jpg')
subprocess.run([sys.executable, A+'affiche/planche.py'], check=True)
D = [c[4].strip() for l in open(A+'decoupage.md') if re.match(r'\| \d+ \|', l) for c in [l.strip().strip('|').split(' | ')]]
h = open('index.html', encoding='utf-8').read(); e = book.load_books(h)['germinal']; assert len(D) == len(e['P'])
for q, d in zip(e['P'], D): q[2] = d
e['continu'] = 1; e['fx'].update(papier=0, grain=0, trame=0)                     # l'artiste refuse l'effet papier pour ce livre
open('index.html', 'w', encoding='utf-8').write(book.add_book(h, 'germinal', e))
subprocess.run([sys.executable, 'outils/decoupe.py', 'germinal', 'out/germinal-lecteur', '--reste', 'out/germinal-jaune/lecteur'], check=True)
