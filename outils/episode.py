"""Entrée commune pour un livre. Les commandes écrivent dans out/ uniquement."""
import argparse
from pathlib import Path
from book import load_books, slug
from controle import atelier
from moteur import rendu


def episode(livre, recettes):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=['fixe','essai','final'])
    parser.add_argument('plans', type=int, nargs='*')
    parser.add_argument('--comparer', action='store_true')
    parser.add_argument('--preparer', action='store_true')
    args=parser.parse_args()
    root=Path(__file__).resolve().parents[1]
    entry=load_books((root/'index.html').read_text())[livre]
    dossier=root/'out'/'episodes'/slug(entry)/args.mode
    selection=args.plans or sorted(recettes)
    if not selection or set(selection)-recettes.keys():
        parser.error('Plan sans recette')
    if args.mode!='final' and (args.comparer or args.preparer):
        parser.error('Les animations complètes sont requises')
    for i in selection:
        plan=recettes[i](entry['P'][i-1][0])
        stats=rendu(plan,dossier/str(i),args.mode,1 if args.mode=='final' else .5)
        print(i,stats['images'],'images',stats['rasterisations'],'rendus SVG')
    print(atelier(livre,selection,dossier,args.comparer,args.preparer))
