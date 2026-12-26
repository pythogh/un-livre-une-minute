"""Convertit en WebP les images d'un livre terminé : python3 outils/webp.py <id>
Les JPG doivent d'abord être dans le dépôt un-livre-une-minute-archive : le WebP perd un peu, on ne revient pas au JPG d'origine depuis lui.
Le livre porte alors "ext": "webp" dans index.html ; decoupe.py et preuve.py suivent."""
import concurrent.futures as cf, json, sys
from pathlib import Path
from PIL import Image
QUALITE = 82   # réglage prudent : environ 1,7 fois plus léger, sans différence visible


def convertir(f): Image.open(f).convert('RGB').save(f.with_suffix('.webp'), quality=QUALITE, method=6)


if __name__ == '__main__':
    lignes = Path('index.html').read_text().split('\n'); tete = f'"{sys.argv[1]}": '; k = next(i for i, l in enumerate(lignes) if l.startswith(tete))
    livre, n = json.JSONDecoder().raw_decode(lignes[k][len(tete):]); suite = lignes[k][len(tete)+n:]
    if livre.get('ext') == 'webp': sys.exit('Ce livre est déjà en WebP.')
    D = Path('img')/livre['P'][0][3].split('/')[0]; F = sorted(D.glob('*.jpg')); avant = sum(f.stat().st_size for f in F)
    with cf.ThreadPoolExecutor(4) as ex: list(ex.map(convertir, F))
    for f in F: f.unlink()
    livre['ext'] = 'webp'; lignes[k] = tete+json.dumps(livre, ensure_ascii=False)+suite; Path('index.html').write_text('\n'.join(lignes))
    print(f"{len(F)} images : {avant/1e6:.1f} Mo → {sum(f.stat().st_size for f in D.glob('*.webp'))/1e6:.1f} Mo")
