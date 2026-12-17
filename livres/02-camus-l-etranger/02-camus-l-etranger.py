"""L’Étranger · Rendu des 29 plans animés. Utilisation dans README.md."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SLUG = HERE.name
sys.path.insert(0, str(ROOT / 'outils'))
from book import load_books


def renderer(i):
    if i <= 4:
        return 'anime.py'
    if i in (5, 6, 8):
        return 'anime2.py'
    if i <= 12:
        return 'anime3.py'
    return 'anime4.py' if i <= 16 else 'anime5.py'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('plans', nargs='*', help='c1 c2 … c29, tous par défaut')
    parser.add_argument('--brouillon', action='store_true', help='rendre dans out sans modifier img')
    args = parser.parse_args()
    plans = load_books((ROOT / 'index.html').read_text())['camus']['P']
    selection = [int(p.removeprefix('c')) for p in args.plans] or range(1, len(plans)+1)
    target = ROOT / ('out' if args.brouillon else 'img') / SLUG
    target.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env['PYTHONPATH'] = os.pathsep.join([str(ROOT/'outils'), env.get('PYTHONPATH', '')])
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp)/'dessin'
        shutil.copytree(HERE/'dessin', src)
        (src/'motion').mkdir()
        for i in selection:
            if not 1 <= i <= len(plans):
                parser.error(f'Plan inconnu {i}')
            print(f'Plan {i:02}', flush=True)
            subprocess.run([sys.executable, renderer(i), str(i)], cwd=src, env=env, check=True)
            files = sorted((src/'motion').glob(f'{i}-*.jpg'))
            if len(files) != plans[i-1][4]:
                raise ValueError(f'Nombre d’images inattendu au plan {i}')
            for j, file in enumerate(files):
                with Image.open(file) as im:
                    im.resize((540, 680), Image.Resampling.LANCZOS).save(
                        target/f'{SLUG}-p{i:02}_{j}.jpg', quality=86, optimize=True)
                file.unlink()


if __name__ == '__main__':
    main()
