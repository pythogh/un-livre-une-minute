"""Diagnostic du dépôt seul. Sans rendu ni écriture, sauf --planche."""
import argparse
import csv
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
    da = BIB/'direction.jpg'
    if planche:
        from atelier_v4 import planche as assembler
        items = []
        with (BIB/'selection.tsv').open(encoding='utf8') as file:
            for row in csv.DictReader(file,delimiter='\t'):
                plans = books[row['livre']]['P']
                number = int(row['plan'])
                if not 1 <= number <= len(plans):
                    raise ValueError(row)
                p = plans[number-1]
                path = ROOT/'img'/f'{p[3]}_{p[4]//2}.jpg'
                if not path.is_file():
                    raise FileNotFoundError(path)
                items.append((row['code']+'   '+row['livre'].capitalize(),path))
        assembler(items,da,4,236)
    if not da.is_file():
        raise FileNotFoundError(da)
    print('Référence visuelle ·',da.relative_to(ROOT))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('numero',nargs='?',type=int,help='Numéro du livre à contrôler')
    parser.add_argument('--planche',action='store_true',help='Actualiser la sélection publiée')
    args = parser.parse_args()
    verifier(args.planche,args.numero)
