"""Textures du volet « Image » pour les livres en affiche : papier gaufré, grain, encre usée, plis.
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
def calque(rgb, a, nom): Image.fromarray(np.dstack([np.broadcast_to(np.array(c, 'float32') if np.ndim(c) == 0 else c, (H, W)) for c in rgb]+[np.clip(a, 0, 1)*255]).astype('uint8'), 'RGBA').save(OUT/nom, quality=70, alpha_quality=75, method=6)


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True); r = np.random.default_rng(1866)
    # gaufrage : martelage et fibres éclairés d'en haut à gauche, rouleau plus ou moins chargé ; gris neutre = rien
    relief = .5*bruit(r, H, W, 1.4)+1.1*bruit(r, H, W, 3.6)+1.3*bruit(r, H, W, 4, 2)
    f = cv2.GaussianBlur(r.normal(0, 1, (H, W)).astype('float32'), (0, 0), sigmaX=9, sigmaY=.8); relief += .55*f/f.std()
    jour = cv2.filter2D(relief, -1, np.array([[1, .6, 0], [.6, 0, -.6], [0, -.6, -1]], 'float32')); jour /= jour.std()
    gris(21*jour+13*(.6*bruit(r, H, W, 6, 8)+.4*bruit(r, H, W, 9, 2)), 'relief.webp')
    # grain : tuile sans couture, déplacée quelques fois par seconde
    g = np.random.default_rng(40); gris(30*(.75*bruit(g, 512, 512, .6, boucle=True)+.5*bruit(g, 512, 512, 1.3, boucle=True)), 'grain.webp')
    # encre usée : le papier perce, par plages
    t = bruit(r, H, W, 1.0)+.75*relief/relief.std()+.75*bruit(r, H, W, 7, 6); calque((246, 232, 203), np.clip((t-2.35)*1.5, 0, 1)*.95, 'usure.webp')
    # plis : affiche pliée en quatre puis en huit ; crête claire, creux sombre, encre cassée sur l'arête
    y, x = np.mgrid[0:H, 0:W].astype('float32'); a = np.zeros((H, W), 'float32'); l = np.zeros((H, W), 'float32')
    for sens, c, force in (('v', 540, 1.), ('h', 340, .8), ('h', 680, 1.), ('h', 1020, .8)):
        long_, d = (y, x) if sens == 'v' else (x, y); m = np.interp(long_[:, 0] if sens == 'v' else long_[0], np.linspace(0, H, 60), 3.2*bruit(r, 1, 60, 2)[0])
        d = d-c-(m[:, None] if sens == 'v' else m[None, :]); casse = np.clip(.55+.5*bruit(r, H, W, 5, 4), 0, 1.3)
        arete = np.exp(-(d/2.3)**2)*casse*force; ombre = np.exp(-((d-9)/9)**2)*.30*force; jourp = np.exp(-((d+10)/11)**2)*.16*force
        for o, v in ((ombre, 0.), (jourp, 1.), (arete, 1.)): l = np.where(o+a > 0, (l*a*(1-o)+v*o)/np.maximum(a*(1-o)+o, 1e-6), l); a = a*(1-o)+o
        e = np.clip((bruit(r, H, W, 1.6)*np.exp(-(d/20)**2)-1.35)*1.4, 0, 1)*force; l = (l*a*(1-e)+e)/np.maximum(a*(1-e)+e, 1e-6); a = a*(1-e)+e
    calque([20+(v-20)*l for v in (246, 232, 203)], a, 'plis.webp')
    for p in sorted(OUT.glob('*.webp')): print(p, p.stat().st_size//1024, 'Ko')
