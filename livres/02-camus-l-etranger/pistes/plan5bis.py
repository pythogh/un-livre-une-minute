"""Livre 2 · 4 → 5, nouvelles pistes en images fixes (25 décembre, tard). Le cortège s'arrêtait en plein milieu de la route : il lui faut une raison.
A : la tombe est au bord du chemin, ils y arrivent. B : la fourche ; eux vont à la tombe, lui continue tout droit, vers la mer.
PYTHONPATH=livres/02-camus-l-etranger/affiche:livres/02-camus-l-etranger/pistes:outils python3 livres/02-camus-l-etranger/pistes/plan5bis.py"""
from plans3et5 import *
import lot19 as L19, re
SORTIE = 'out/pistes-5bis'
def croix_(x, y, k=1): return g(f'translate({x} {y}) scale({k})', p('M0 0L-34 17L-29 21L6 3Z', JF)+tr('M0 2V-38M-13 -25H13', CR_, 8))
def cyp(x, y, k): return g(f'translate({x} {y}) scale({k})', p('M0 0L-70 34L-58 42L8 8Z', JF)+p(poly(lissage([(0, -120, 1), (15, -70), (17, -24), (0, 2, 1), (-17, -24), (-15, -70)], 8)), BF))
def tombe_ouverte(x, y):
    """La fosse, la terre sortie à côté, la pelle plantée."""
    s = p(poly(lissage([(x-8, y-14, 1), (x+18, y-48), (x+52, y-60), (x+92, y-46), (x+112, y-16, 1)], 8)), JF)+p(poly(lissage([(x+18, y-20, 1), (x+36, y-46), (x+54, y-57), (x+78, y-40), (x+70, y-18, 1)], 8)), JO)
    return s+p(f'M{x} {y-14}H{x+104}L{x+88} {y+22}H{x-16}Z', INK)+p(f'M{x} {y-14}H{x+104}L{x+101} {y-6}H{x-4}Z', '#5a3600')+tr(f'M{x+88} {y-44}L{x+100} {y-92}M{x+93} {y-94}L{x+107} {y-90}', INK, 5)
CIM = [(66, 470, .9), (112, 456, .9), (158, 472, .95), (92, 508, 1), (142, 516, 1), (190, 512, 1)]
def pays2(t, fourche=False):
    s = L3.pays(t, 1); s += ''.join(croix_(*q) for q in CIM)+cyp(26, 500, .85)+cyp(212, 446, .7)+tombe_ouverte(236, 664)
    if fourche:
        s += p(poly(lissage([(1200, 700, 1), (1030, 740), (985, 850), (1010, 1000), (960, 1130), (1000, 1420, 1), (1200, 1420, 1)], 10)), CR)+p(poly(lissage([(1200, 716, 1), (1050, 756), (1008, 854), (1034, 1002), (984, 1134), (1024, 1420, 1), (1200, 1420, 1)], 10)), BF)+''.join(tr(f'M{x} {y}q14 -8 28 0t28 0', MER, 5) for x, y in ((1040, 800), (1030, 880), (1056, 950), (1022, 1090), (1040, 1180), (1010, 1260)))
        s += p(poly(lissage([(800, 852, 1), (900, 836), (1016, 846, 1), (1012, 902, 1), (900, 900), (760, 936, 1)], 8)), CR)
    return s
def cam_(C1, Z, s): return fond(JA)+g(f'translate(540 640) scale({Z}) translate({-C1[0]} {-C1[1]})', s)
def lui(x, y, sens, t=9.42): return g(f'translate({x} {y}) scale({L19.taille(y):.4f})', ombre(g(f'scale({sens} 1)', homme(allure=L3.FILE.corps(t), vide=INK)), -1.3, .55, INK)+g(f'scale({sens} 1)', homme(allure=L3.FILE.corps(t))))
def A4(): return pays2(8.6)+L19.monde(8.6)
def A5(): return cam_((520, 742), 1.72, pays2(11.85)+L19.monde(11.85))
def B4(): return pays2(8.6, True)+L19.monde(8.6)
def B5():
    d0 = L19.pose19; L19.pose19 = lambda i, *a: '' if i < 0 else d0(i, *a)
    try: m = L19.monde(10.0)
    finally: L19.pose19 = d0
    return cam_((650, 760), 1.24, pays2(10.0, True)+m+lui(948, 880, -1))
if __name__ == '__main__':
    import os; os.makedirs(SORTIE, exist_ok=True)
    for f in (A4, A5, B4, B5): cv2.imwrite(f'{SORTIE}/{f.__name__}.jpg', cv2.cvtColor(image(f()), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 92])
