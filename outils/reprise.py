"""Diagnostic du dépôt seul. Sans rendu ni écriture, sauf --planche."""
import argparse
import json
from pathlib import Path
from xml.etree import ElementTree as ET

from book import load_books, slug

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT/'.agents/skills/un-livre-une-minute'
BIB = ROOT/'outils/bibliotheque'


def verifier(planche=False, numero=None):
    for path in [ROOT/'AGENTS.md', SKILL/'SKILL.md', ROOT/'outils/V4.md',
                 *(SKILL/'references'/f'{name}.md' for name in ('style','script','storyboard'))]:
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
        source = folder/'valides/calques.json'
        if source.is_file():
            layers = json.loads(source.read_text())
            for key, group in layers.items():
                if not 1 <= int(key) <= len(book['P']):
                    raise ValueError(f'Plan hors limites {key}')
                for layer in group.values():
                    ET.fromstring('<svg>'+layer['dessin']+'</svg>')
            print('Calques validés ·',*sorted(map(int,layers)))
    if not found:
        raise ValueError(f'Livre inconnu {numero}')
    if planche:
        from atelier_v4 import catalogue
        catalogue(BIB)
    for name in ('references.jpg','archives.jpg'):
        if not (BIB/name).is_file():
            raise FileNotFoundError(BIB/name)
    print('Référence visuelle ·', (BIB/'references.jpg').relative_to(ROOT))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('numero',nargs='?',type=int,help='Numéro du livre à contrôler')
    parser.add_argument('--planche',action='store_true',help='Actualiser les deux planches de la bibliothèque')
    args = parser.parse_args()
    verifier(args.planche,args.numero)
