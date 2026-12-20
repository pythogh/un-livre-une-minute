"""Diagnostic du dépôt seul. Sans rendu ni écriture, sauf --planche."""
import argparse
import json
from pathlib import Path
from xml.etree import ElementTree as ET

from book import load_books

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT/'.agents/skills/un-livre-une-minute'
LIVRE = ROOT/'livres/04-dostoievski-crime-et-chatiment'
DA = ROOT/'outils/bibliotheque/direction.jpg'
SOURCES = ('K01 K04 K10 K19 C04 C09 C11 C17 H04 H07 H12 H16 H21 H22 H24 H30').split()


def verifier(planche=False):
    for path in [ROOT/'AGENTS.md', SKILL/'SKILL.md', SKILL/'references/v4.md',
                 LIVRE/'README.md', LIVRE/'essais-v4/ensemble-avant.jpg']:
        if not path.is_file():
            raise FileNotFoundError(path)
    books = load_books((ROOT/'index.html').read_text())
    layers = json.loads((LIVRE/'valides/calques.json').read_text())
    for key, group in layers.items():
        for layer in group.values():
            ET.fromstring('<svg>'+layer['dessin']+'</svg>')
    keep = sorted(map(int,layers))
    print('Livre 4 ·', len(books['crime']['P']), 'plans · validés', *keep)
    items = []
    for code in SOURCES:
        book = dict(K='kafka',C='camus',H='horla')[code[0]]
        p = books[book]['P'][int(code[1:])-1]
        path = ROOT/'img'/f'{p[3]}_{p[4]//2}.jpg'
        if not path.is_file():
            raise FileNotFoundError(path)
        items.append((code+'   '+book.capitalize(),path))
    if planche:
        from atelier_v4 import planche as assembler
        assembler(items,DA,4,236)
    if not DA.is_file():
        raise FileNotFoundError(DA)
    print('Référence visuelle ·',DA.relative_to(ROOT))
    print('Reprise ·', (LIVRE/'README.md').relative_to(ROOT))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--planche',action='store_true',help='Actualiser les seize références publiées')
    verifier(parser.parse_args().planche)
