"""Plans 1 à 6 : les images d'ouverture6.py, gardées à sa demande (31 décembre 2026). Trois choses changent, rien d'autre :
   le disque (un reste de jour bas, derrière la crête), la marche d'Étienne et de la foule (etienne.py), le bout de la galerie (une ouverture carrée, plus un disque).
   python3 livres/12-zola-germinal/affiche/ouverture7.py out/germinal-ouverture 0 11.6     ·     … suite out/germinal-suite 10.8 20  (7 à 10, en attendant les nouveaux)"""
import ouverture6 as O6, etienne as ET
from ouverture6 import *
from ouverture6 import _t
from jaune import onde
del vue
def _fc():
    """La lumière reste au même endroit, mais sans soleil : une lueur basse, large, aux bords irréguliers."""
    s = fond('#120e07')
    for i, (a, b, c) in enumerate(((1120, 780, '#1a1409'), (960, 640, '#2b200b'), (800, 505, '#43320e'), (655, 385, '#624a12'), (520, 280, '#876617'), (400, 195, '#b0851c'), (330, 116, '#dcaa25'), (430, 44, '#f2d25a'), (330, 27, CRE))): s += p(onde(LX, 915, a, b, 40+i, .05, 26), c)
    return s
O6._fc = functools.lru_cache(None)(_fc)
VM = ET.CAD*W_.PAS*ET.PASE*H0/138                                              # il avance d'autant que ses pas
O6.VM = VM; O6._k = np.concatenate([[0], np.cumsum(VM*O6._q[:-1]*np.diff(_t))])
O6.P2 = lambda h: 2*W_.PAS*ET.PASE*h/138
O6.marcheur = lambda x, y, h, c, coiffe, n=NO, b=CRE, *k: ET.marcheur(x, y, h, c, coiffe, n, b)
O6.VO.ombre_homme = lambda x, y, h, c, coiffe, L: g(f'matrix({h/138:.4f} 0 {-(x-LX)*.62/138*min(1, L/1.6):.4f} {-h/138*L:.4f} {x:.1f} {y:.1f})', ET.figure(c, coiffe, '#3a2b0e'))
QUI7 = ('casquette', 'cuir', 'fichu', 'casquette', 'nu', 'casquette', 'cuir', 'casquette')
def _sym(i, ph): return f'<g id="h{i}_{ph}"><g transform="translate(1.7 -2.2)">{ET.figure(ph/64, QUI7[i % 8], "currentColor")}</g>{ET.figure(ph/64, QUI7[i % 8], NO)}</g>'
O6._sym = functools.lru_cache(None)(_sym)
_f6 = inspect.getsource(O6.foule6); assert '*16) % 16' in _f6; exec(_f6.replace('*16) % 16', '*64) % 64'), O6.__dict__)      # quatre fois plus de poses : les jambes de la foule ne sautent plus
def bout(t):
    """Le bout de la galerie : une ouverture taillée, comme le cadre de bois qui l'entoure."""
    x0, x1, y0, y1 = FX-88, FX+88, FY-92, FY+104; k = 1+.02*math.sin(t*1.7)
    return S([(x0-46, y0-34), (FX, y0-52), (x1+46, y0-34), (x1+58, FY+20), (x1+44, y1), (x0-44, y1), (x0-58, FY+20)], JA_, .26*k)+p(poly([(x0, y0+4), (x1, y0), (x1+3, y1), (x0-3, y1)]), '#f2c933')+S([(x0+13, y1, 1), (x0+17, y0+30), (FX-40, y0+13), (FX+42, y0+11), (x1-16, y0+34), (x1-12, y1, 1)], CRE)
_src = inspect.getsource(O6.galerie6); i = _src.index("    lum = "); j = _src.index("\n", i); exec(_src[:i]+"    lum = bout(t)"+_src[j:], O6.__dict__.update(bout=bout) or O6.__dict__)
def dessin(t): return O6.dessin(t)
if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'suite':
        import suite9 as S9
        src = inspect.getsource(S9.galerie); i = src.index("R = 94*"); j = src.index("\n", i); S9.bout = bout; exec(src[:i]+"lum = bout(t)"+src[j:], S9.__dict__); rendre(S9.dessin, a[1], float(a[2]), float(a[3]))
    elif a[1:2] == ['vues']: rendre(dessin, a[0], 0, 12, instants=[float(x) for x in a[2:]])
    else: rendre(dessin, a[0], *(map(float, a[1:3]) if len(a) > 2 else (0, 11.6)))
