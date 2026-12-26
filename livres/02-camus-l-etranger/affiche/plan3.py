"""Livre 2 · le télégramme, quatre idées pour que l'œil n'ait que le message à lire (images fixes, à choisir).
A : le même, vidé. B : le message remplit la page. C : un rai de soleil sur le message. D : papier bleu, deux bandes blanches.
PYTHONPATH=outils python3 …/plan3.py"""
from lot25 import *
import re, lot3 as L3
OUT = 'out/camus-plan3'
def T(x, y, m, h, c=INK, e=0): return f'<text x="{x}" y="{y}" font-family="Liberation Mono" font-weight="bold" font-size="{h}" letter-spacing="{e}" fill="{c}">{m}</text>'
def feuille(q): return g(f'translate(-54 -95) scale({L3.KT:.6f})', q)
def bande(x, y, m, h, d, om):
    w = len(m)*h*.6+44; return g(f'rotate({d} {x} {y})', p(f'M{x+6} {y-h*.88+7:.0f}h{w:.0f}v{h*1.34:.0f}h{-w:.0f}Z', om)+p(f'M{x} {y-h*.88:.0f}h{w:.0f}v{h*1.34:.0f}h{-w:.0f}Z', '#fffdf6')+T(x+22, y, m, h))
def A_(): return feuille(carre(0, 0, 880, 1222, PAP)+carre(0, 0, 880, 124, BL)+T(50, 82, 'TÉLÉGRAMME', 54, '#fffaf0', 12)+bande(30, 370, 'MÈRE DÉCÉDÉE.', 67, -.8, '#cdb988')+bande(30, 540, 'ENTERREMENT DEMAIN.', 67, .6, '#cdb988'))
def B_(): return feuille(carre(0, 0, 880, 1222, '#fffaf0')+carre(0, 0, 880, 124, BL)+''.join(T(56, y, m, 114) for y, m in ((300, 'MÈRE'), (424, 'DÉCÉDÉE.'), (612, 'ENTERREMENT'), (736, 'DEMAIN.'))))
def C_(): return feuille(carre(0, 0, 880, 1222, '#cbb27a')+carre(0, 0, 880, 124, BF)+p('M0 286L880 236V604L0 654Z', '#fffaf0')+T(54, 420, 'MÈRE DÉCÉDÉE.', 68)+T(54, 536, 'ENTERREMENT DEMAIN.', 68))
def D_(): return feuille(carre(0, 0, 880, 1222, BL)+bande(30, 370, 'MÈRE DÉCÉDÉE.', 67, -.8, BF)+bande(30, 540, 'ENTERREMENT DEMAIN.', 67, .6, BF))
IDEES = [A_, B_, C_, D_]
def dessin3(t, i):
    a = L3.TELEGRAMME; L3.TELEGRAMME = IDEES[i]
    try: s = episode(t)
    finally: L3.TELEGRAMME = a
    return re.sub(r'<path[^>]*#c9b27c[^>]*/>', '', s)          # plus de plis


if __name__ == '__main__':
    V = [(i, t) for i in range(4) for t in (4.02, 4.6, 5.7)]
    rendre(lambda k: dessin3(*V[int(round(k))][::-1]), OUT, 0, 0, instants=list(range(len(V))))
