"""Met le livre à jour dans le lecteur : planche, descriptions du découpage, images animées de out/germinal-anim, et une image fixe pour les plans pas encore animés. python3 livres/12-zola-germinal/affiche/lecteur.py"""
import re, subprocess, sys
sys.path.insert(0, 'outils'); import book
A = 'livres/12-zola-germinal/'; subprocess.run([sys.executable, A+'affiche/planche.py'], check=True)
D = [c[4].strip() for l in open(A+'decoupage.md') if re.match(r'\| \d+ \|', l) for c in [l.strip().strip('|').split(' | ')]]
h = open('index.html', encoding='utf-8').read(); e = book.load_books(h)['germinal']; assert len(D) == len(e['P'])
for q, d in zip(e['P'], D): q[2] = d
e['continu'] = 1
open('index.html', 'w', encoding='utf-8').write(book.add_book(h, 'germinal', e))
subprocess.run([sys.executable, 'outils/decoupe.py', 'germinal', 'out/germinal-anim', '--reste', 'out/germinal-jaune/lecteur'], check=True)
