"""Diagnostic du dépôt seul. Sans rendu ni écriture."""
import argparse
import json
from pathlib import Path

from book import load_books, slug

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT/'.agents/skills/un-livre-une-minute'
BIB = ROOT/'outils/bibliotheque'


def verifier(numero=None):
    for path in [ROOT/'AGENTS.md', SKILL/'SKILL.md',
                 *(SKILL/'references'/f'{name}.md' for name in ('regles','direction','refus','raccords','relecture','relecteur','production','style','script','sons','storyboard'))]:
        if not path.is_file():
            raise FileNotFoundError(path)
    books = load_books((ROOT/'index.html').read_text())
    found = False
    for book in books.values():
        folder = ROOT/'livres'/slug(book)
        n = int(folder.name.split('-',1)[0])
        if numero is not None and numero != n:
            continue
        found = True
        fiche = folder/'README.md'
        if not fiche.is_file():
            raise FileNotFoundError(fiche)
        print(f'{fiche.relative_to(ROOT)} · {len(book["P"])} plans')
        montage = folder/'montage.json'
        if montage.exists():
            data = json.loads(montage.read_text())
            if data.get('version') != 1 or not isinstance(data.get('cuts'),dict):
                raise ValueError(f'Montage invalide {montage}')
            if data.get('transition','coupe') not in ('coupe','fondu','riso','mixte'):
                raise ValueError(f'Transition invalide {montage}')
            for key,cut in data['cuts'].items():
                if not 0 < int(key) < len(book['P']) or cut['voice'] != book['P'][int(key)][1]:
                    raise ValueError(f'Coupe {key} décalée dans {montage}')
    if not found:
        raise ValueError(f'Livre inconnu {numero}')
    print('Référence visuelle ·', (BIB/'affiches-gary.jpg').relative_to(ROOT))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('numero',nargs='?',type=int,help='Numéro du livre à contrôler')
    args = parser.parse_args()
    verifier(args.numero)
