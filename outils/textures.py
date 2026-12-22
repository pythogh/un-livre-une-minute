"""Textures du volet « Image » pour les livres en affiche : papier gaufré et grain.
Écrit img/matiere/*.webp, communes à tous les livres ; le lecteur et l'export les posent en direct selon les curseurs.
Depuis la racine : python3 outils/textures.py"""
from pathlib import Path
import cv2, numpy as np
from PIL import Image

W, H, OUT = 1080, 1360, Path('img/matiere')


def bruit(r, h, w, s, ech=1, boucle=False):
    n = r.normal(0, 1, (h//ech+(0 if boucle else 2), w//ech+(0 if boucle else 2))).astype('float32')
    if s:
        m = int(4*s)+2; n = np.pad(n, m, mode='wrap' if boucle else 'reflect'); n = cv2.GaussianBlur(n, (0, 0), s)[m:-m, m:-m]
    if ech > 1: n = cv2.resize(n, (w, h), interpolation=cv2.INTER_CUBIC)
    return n[:h, :w]/n.std()


def gris(a, nom): Image.fromarray(np.clip(128+a, 0, 255).astype('uint8')).convert('RGB').save(OUT/nom, quality=72, method=6)


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True); r = np.random.default_rng(1866)
    # gaufrage : martelage et fibres éclairés d'en haut à gauche, rouleau plus ou moins chargé ; gris neutre = rien
    relief = .5*bruit(r, H, W, 1.4)+1.1*bruit(r, H, W, 3.6)+1.3*bruit(r, H, W, 4, 2)
    f = cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype('float32'), (0, 0), sigmaX=9, sigmaY=.8); relief += .55*f/f.std()
    jour = cv2.filter2D(relief, -1, np.array([[1, .6, 0], [.6, 0, -.6], [0, -.6, -1]], 'float32')); jour /= jour.std()
    gris(21*jour+13*(.6*bruit(r, H, W, 6, 8)+.4*bruit(r, H, W, 9, 2)), 'relief.webp')
    # grain : tuile sans couture, déplacée quelques fois par seconde
    g = np.random.default_rng(40); gris(30*(.75*bruit(g, 512, 512, .6, boucle=True)+.5*bruit(g, 512, 512, 1.3, boucle=True)), 'grain.webp')
    for p in sorted(OUT.glob('*.webp')): print(p, p.stat().st_size//1024, 'Ko')
