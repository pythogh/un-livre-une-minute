"""Matière d'affiche imprimée : papier gaufré, encre foulée, manques d'encre, grain. Une seule recette pour tout l'épisode.
imprimee(image RGB uint8, k) ; k change doucement le grain (3 états), le papier ne bouge pas."""
from functools import lru_cache
import cv2, numpy as np


def _b(r, h, w, s, ech=1):
    n = r.normal(0, 1, (h//ech+2, w//ech+2)).astype('float32')
    n = cv2.GaussianBlur(n, (0, 0), s) if s else n
    n = cv2.resize(n, (w, h), interpolation=cv2.INTER_CUBIC)
    return n/n.std()


@lru_cache(4)
def papier(h, w):
    r = np.random.default_rng(1866)
    # relief : grain du papier, martelage, fibres couchées dans le sens de la feuille
    relief = .5*_b(r, h, w, 1.4) + 1.1*_b(r, h, w, 3.6) + 1.3*_b(r, h, w, 4, 2)
    fibre = cv2.GaussianBlur(r.normal(0, 1, (h, w)).astype('float32'), (0, 0), sigmaX=9, sigmaY=.8); relief += .55*fibre/fibre.std()
    jour = cv2.filter2D(relief, -1, np.array([[1, .6, 0], [.6, 0, -.6], [0, -.6, -1]], 'float32')); jour /= jour.std()
    encrage = .6*_b(r, h, w, 6, 8) + .4*_b(r, h, w, 9, 2)                       # rouleau : plages plus ou moins chargées
    trous = (1.0*_b(r, h, w, 1.0) + .75*relief/relief.std() + .45*_b(r, h, w, 7, 4))
    poudre = _b(r, h, w, .7) + .7*_b(r, h, w, 10, 6)
    return jour, encrage, trous, poudre


@lru_cache(4)
def grain(h, w, k):
    r = np.random.default_rng(40+k)
    return .75*_b(r, h, w, .55) + .5*_b(r, h, w, 1.3)


FORCE = 1.55            # réglage unique de l'épisode : 1 = léger, 1.55 = marqué


def foulage(im, force=FORCE):
    """Seule matière gravée dans les images : les bords des masses s'enfoncent dans le papier."""
    a = im.astype('float32'); B = cv2.GaussianBlur(a @ np.array([.3, .59, .11], 'float32'), (0, 0), 2.2)
    d = np.clip(np.roll(B, (3, 3), (0, 1)) - np.roll(B, (-3, -3), (0, 1)), -90, 90)*.20*force
    return (a+d[..., None]).clip(0, 255).astype('uint8')


def matiere(im, k=0, force=FORCE):
    """Images du lecteur : papier, grain, encre usée et plis se règlent dans le volet de droite (textures.py)."""
    return foulage(im, force)


def imprimee(im, k=0, force=FORCE):
    """Tirage complet, pour une image isolée hors du lecteur."""
    h, w = im.shape[:2]
    jour, encrage, trous, poudre = papier(h, w)
    a = im.astype('float32'); L = a @ np.array([.3, .59, .11], 'float32')
    noir = np.clip((78-L)/40, 0, 1); clair = np.clip((L-190)/45, 0, 1); encre = 1-clair
    d = np.zeros_like(L)
    # foulage : les bords des masses s'enfoncent dans le papier, lumière en haut à gauche
    B = cv2.GaussianBlur(L, (0, 0), 2.2)
    bord = (np.roll(B, (3, 3), (0, 1)) - np.roll(B, (-3, -3), (0, 1)))
    d += np.clip(bord, -90, 90)*.20
    d += jour*(6.5 + 3.5*clair - 1.5*noir)                                       # gaufrage
    d += encrage*(5.5*encre-3*noir)                                                     # densité d'encre
    d += grain(h, w, k)*(9.5 - 2.5*noir)
    a += (d*force)[..., None]
    # manques d'encre : le papier perce dans les aplats de couleur, la poudre éclaircit les noirs
    m = np.clip((trous-(3.25-.3*force))*1.6, 0, 1)*encre*(1-noir)*min(.9, .75*force)
    a += (np.array([246, 232, 203], 'float32')-a)*m[..., None]
    q = np.clip((poudre-(2.35-.2*force))*1.3, 0, 1)*noir*.42*force
    a += (np.array([150, 118, 84], 'float32')-a)*q[..., None]
    return a.clip(0, 255).astype('uint8')
