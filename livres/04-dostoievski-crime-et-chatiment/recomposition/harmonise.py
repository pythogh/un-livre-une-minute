"""Planches 07, 25, 26a et 31 avec le même bicorne et la même silhouette. Sorties : recomposition/planches/."""
import io, re
from pathlib import Path
import numpy as np, resvg_py
from PIL import Image
import planches as Q, affiches as A
from affiches import L, p, el, g, clip, poly, lissage, INK, OCRE, SABLE, CREAM, ROUGE
from matiere import matiere
from personnages import bicorne, profil, BUSTE, RG

REFLET = lambda k=1.: g(f'translate(576 668) rotate(4) scale({1.02*k:.3f})', bicorne())


def p07(): return L(7, 0, 1, 2, 3, 4) + p(poly(lissage(BUSTE)), INK, op=.93) + g('translate(497 782)', bicorne())
def p25(): return L(25, range(0, 8)) + REFLET() + L(25, range(9, 14))
def p31(): return L(31, 0, 1, 2) + g('', profil(520, 300, 4.9), .81) + L(31, 4, 5) + g('translate(752 1086) rotate(-13.6) scale(.92)', bicorne())


def p26a():
    s = p('M-10 -10H1100V1400H-10Z', INK) + g('', L(25, 1), .5) + p('M-10 -10H1100V1400H-10Z', INK, op=.55)
    ov = 'M175 628A392 532 0 1 1 959 628A392 532 0 1 1 175 628Z'; verre = 'M193 628A374 513 0 1 1 941 628A374 513 0 1 1 193 628Z'
    s += el(567, 628, 414, 554, OCRE) + el(567, 628, 392, 532, ROUGE) + clip(ov, p('M-10 -10H1100V250L-10 860Z', INK, op=.5))
    for (d, (dx, dy), a, (cx, cy)), col in zip(Q.MORCEAUX, (SABLE, SABLE, OCRE, CREAM, SABLE)):
        fond = p('M0 0H1100V1400H0Z', col) + (p('M222 567L819 310L888 456L224 736Z', CREAM) if col == SABLE else '')
        s += g(f'translate({dx} {dy}) rotate({a} {cx} {cy})', clip(d, clip(verre, fond + REFLET(1.14))))
    for q in ['M150 330L214 300L196 392Z', 'M960 236L1020 286L948 300Z', 'M1000 700L1052 742L984 790Z', 'M82 806L150 830L96 884Z', 'M520 1230L596 1262L540 1322Z', 'M930 1160L990 1180L950 1250Z']:
        s += p(q, SABLE)
    return s


if __name__ == '__main__':
    out = Path(__file__).resolve().parent/'planches'
    for n, f in (('07', p07), ('25', p25), ('26a', p26a), ('31', p31)):
        s = re.sub(r' filter="url\(#papier[0-9]+\)"', '', f())
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1360">{Q.riso.defs(3)}{A.TRAMES}{s}</svg>'
        im = np.asarray(Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=svg, width=1080, height=1360))).convert('RGB'))
        Image.fromarray(matiere(im)).save(out/f'p{n}.jpg', quality=92); print(n)
