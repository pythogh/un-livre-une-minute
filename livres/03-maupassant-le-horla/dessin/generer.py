"""Rendu d’un plan ou de l’épisode complet, depuis les dessins."""
import argparse
from pathlib import Path
import numpy as np
from PIL import Image
from sources_horla import P, root
from moteur import rendu
import anime, suite_anim, suite22, dernier


def plan(i):
    if i <= 8:
        return anime.live(i)
    if i <= 16:
        return suite_anim.live(i)
    if i <= 22:
        return suite22.plan(i)
    return dernier.plan(i)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('plans', type=int, nargs='*')
    parser.add_argument('--mode', choices=['fixe', 'essai', 'final'], default='final')
    args = parser.parse_args()
    if any(i < 1 or i > 32 for i in args.plans):
        parser.error('Plan hors de la plage 1 à 32')
    grain = Image.open(Path(__file__).with_name('grain.png'))
    for i in args.plans or range(1, 33):
        folder = root / 'out' / 'horla' / f'{i:02}'
        p = plan(i)
        assert p.n == P[i-1][4], i
        print(i, rendu(p, folder, args.mode), flush=True)
        if args.mode != 'final':
            continue
        sig = 11 if i == 5 else 10 if i >= 7 else 7
        noise = np.random.default_rng(42).normal(0, sig, (680, 540, 1))
        noise = (noise + np.maximum(0, noise-10)*4).astype('int16')
        for j in range(p.n):
            frame = Image.open(folder / f'{j:03}.png').convert('RGBA')
            frame.alpha_composite(grain)
            pixels = np.asarray(frame.convert('RGB').resize((540, 680), Image.Resampling.LANCZOS))
            image = Image.fromarray((pixels + noise).clip(0, 255).astype('uint8'))
            image.save(root / 'img' / f'{P[i-1][3]}_{j}.jpg', quality=92, subsampling=0)
