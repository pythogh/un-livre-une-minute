"""Livre 2 · plan 5 et raccord 4 → 5 : deux pistes en images fixes (25 décembre). La caméra reste avec le cercueil, sur la route.
A : la halte, vue du ciel. B : la halte, à hauteur d'homme.
PYTHONPATH=livres/02-camus-l-etranger/affiche:livres/02-camus-l-etranger/pistes:outils python3 livres/02-camus-l-etranger/pistes/plan5.py"""
from plans3et5 import *
import lot16
SORTIE = 'out/pistes-5'
def ouvert(X, Y, k, sens=1, lueur=CR_):
    """Le cercueil ouvert sur ses tréteaux, le couvercle levé ; k = 1 : 420 de long."""
    s = tr('M-150 0L-130 -92M-102 0L-122 -92M150 0L130 -92M102 0L122 -92', INK, 13)+p('M-210 -180H210L190 -88H-188Z', INK)+p('M-210 -180H210L207 -166H-207Z', JA)
    s += ''.join(carre(x, -136, 74, 9, JA)+carre(x+8, -146, 7, 12, JO)+carre(x+59, -146, 7, 12, JO) for x in (-148, 74))+p('M196 -180H210L350 -470L316 -486Z', '#3b3439')+p('M196 -180L316 -486L304 -490L184 -182Z', JA)
    return g(f'translate({X} {Y}) scale({sens*k} {k})', s)
def penche_(x, y, k, sens, i, chap=False, om=INK, **kw): return debout(x, y, k, sens, i, chap=chap, om=om, **(kw or dict(penche=-13, tete=-16)))
def halte_ciel():
    """Le cortège s'est arrêté là où il était. Personne n'a changé de sens, sauf lui."""
    Z, C0 = 1.9, (640, 775); W = lambda x, y: (540+Z*(x-C0[0]), 640+Z*(y-C0[1])); k = lambda y: (.075+.052*y/1360)*Z; uc = 1262; x, y = L3.sur(uc)
    s = g(f'translate(540 640) scale({Z}) translate({-C0[0]} {-C0[1]})', L3.pays(9.7, 1)); R = []; X, Y = W(x, y); kk = k(y)
    R.append((Y, p(poly([(X-86, Y-4), (X+88, Y-2), (X+10, Y+44), (X-160, Y+42)]), INK, op=.85)+ouvert(X, Y, .40)))
    for a, b, sg, i in ((-96, -30, -1, 1), (-30, -40, -1, 2), (52, -40, 1, 3), (108, 22, 1, 4)): R.append((Y+b, penche_(X+a, Y+b, kk, sg, i) if i < 4 else debout(X+a+22, Y+b, kk, 1, i, chap=False, om=INK, mav=(-90, -600), mar=(-70, -560))))
    for j in range(8): u = uc+160+j*48; a, b = W(*L3.sur(u)); R.append((b, debout(a, b, k(L3.sur(u)[1]), 1, j, om=INK) if a > 0 else ''))
    a, b = W(*L3.sur(uc+160+7*48+215)); c = L3.FILE.corps(9.42); h = k(1000)
    R.append((b, g(f'translate({a:.1f} {b:.1f}) scale({h:.4f})', ombre(homme(allure=c, vide=INK), -1.3, .55, INK)+homme(allure=c)))); return s+''.join(q for _, q in sorted(R))
def halte_sol(nuit=0):
    HZ = 830; s = fond(JA)+halo(560, 560, 250, JA, '#ffe08a', 6, 58)+el(560, 560, 250, 250, CR_)
    s += p(f'M-20 {HZ-60}Q200 {HZ-120} 430 {HZ-34}T1100 {HZ-70}V{HZ+60}H-20Z', JO)+carre(-60, HZ, 1220, 700, JO)+p(f'M-20 {HZ+4}Q300 {HZ-26} 640 {HZ+2}T1100 {HZ-8}V{HZ+40}H-20Z', '#ffc94f')+''.join(cyp(x, y, k) for x, y, k in ((60, HZ-20, .9), (112, HZ-10, .7), (836, HZ-30, .8), (1046, HZ-14, .75)))
    s += p(f'M-20 1010H1100V1190H-20Z', CR)+p('M-20 1190H1100V1204H-20Z', SAB)+grains(-60, 1140, 1220, 1400, 26, 5, JF)+grains(-60, 1140, 880, 1000, 16, 9, JF)
    for i, (x, sg) in enumerate(((222, -1), (326, -1), (524, 1))): s += debout(x, 1012, .60, sg, i, chap=False, biais=0, lon=0, penche=-13, tete=-18)
    s += p('M196 1096H640L720 1190H150Z', JF)+ouvert(410, 1104, 1.0)+debout(748, 1108, .60, 1, 5, chap=False, biais=.2, lon=.12, om=JF, mav=(-90, -600), mar=(-70, -560))
    c = L3.FILE.corps(9.42); return s+g('translate(940 1176) scale(.66)', ombre(g('scale(-1 1)', homme(allure=c, vide=JF)), .3, .14, JF)+g('scale(-1 1)', homme(allure=c)))
def cyp(x, y, k): return g(f'translate({x} {y}) scale({k})', p(poly(lissage([(0, -150, 1), (18, -84), (21, -30), (0, 4, 1), (-21, -30), (-18, -84)], 8)), BF))
if __name__ == '__main__':
    import os; os.makedirs(SORTIE, exist_ok=True)
    for n, f in (('A', halte_ciel), ('B', halte_sol)): cv2.imwrite(f'{SORTIE}/{n}.jpg', cv2.cvtColor(image(f()), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 92])
