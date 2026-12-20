"""Dessins et découpage publiés du Horla."""
import runpy
from pathlib import Path
from book import load_books

livre = Path(__file__).resolve().parents[1]
root = livre.parents[1]
H = runpy.run_path(str(livre / (livre.name + '.py')))
P = load_books((root / 'index.html').read_text())['horla']['P']
