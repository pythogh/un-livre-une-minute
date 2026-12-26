"""Livre 2 · le télégramme, quatre idées pour que l'œil n'ait que le message à lire (images fixes, à choisir).
A : le même, vidé. B : le message remplit la page. C : un rai de soleil sur le message. D : papier bleu, deux bandes blanches.
E : A, en vrai télégramme d'époque (cadre, éclairs, rubans crantés).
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
def ruban(x, y, m, h, d, seed):
    """Le ruban du télégraphe : une bande étroite, coupée aux ciseaux crantés, tapée à la machine, collée un peu de travers."""
    w = len(m)*h*.6+50; a, b = y-h*.86, y+h*.36; n = 5; e = (b-a)/n; r = random.Random(seed)
    bord = f'M{x} {a:.1f}H{x+w:.1f}'+''.join(f'l{-11 if i % 2 == 0 else 11} {e/2:.1f}' for i in range(2*n))+f'H{x}'+''.join(f'l{11 if i % 2 == 0 else -11} {-e/2:.1f}' for i in range(2*n))+'Z'
    return g(f'rotate({d} {x} {y})', g('translate(5 8)', p(bord, '#cdb988'))+p(bord, '#fffdf6')+''.join(T(x+26+i*h*.6, round(y+r.uniform(-2.2, 2.2), 1), c, h) for i, c in enumerate(m) if c != ' '))
def E_():
    """Un vrai télégramme : cadre imprimé, titre centré entre deux filets, éclair du télégraphe, rubans collés. Tout ce qui n'est pas le message est de la couleur du papier ou du bandeau."""
    F = lambda x, y, m, h, e, c: f'<text x="{x}" y="{y}" text-anchor="middle" font-family="Liberation Serif" font-weight="bold" font-size="{h}" letter-spacing="{e}" fill="{c}">{m}</text>'
    ec = 'M10 -44L-20 6H-2L-12 44L22 -10H4Z'
    q = p('M0 0H880V1200'+''.join(f'l-11 {14 if i % 2 == 0 else -14}' for i in range(80))+'Z', PAP)
    q += f'<path d="M17 17H863V1168H17Z" fill="none" stroke="{BL}" stroke-width="7"/>'
    q += F(444, 126, 'TÉLÉGRAMME', 74, 7, BL)+g('translate(84 101)', p(ec, BL))+g('translate(796 101)', p(ec, BL))+tr('M17 176H863', BL, 7)
    return feuille(q+ruban(40, 372, 'MÈRE DÉCÉDÉE.', 66, -.9, 3)+ruban(40, 536, 'ENTERREMENT DEMAIN.', 66, .5, 8))
IDEES = [A_, B_, C_, D_, E_]
def dessin3(t, i):
    a = L3.TELEGRAMME; L3.TELEGRAMME = IDEES[i]
    try: s = episode(t)
    finally: L3.TELEGRAMME = a
    return re.sub(r'<path[^>]*#c9b27c[^>]*/>', '', s)          # plus de plis


if __name__ == '__main__':
    V = [(i, t) for i in (0, 4) for t in (4.02, 4.6, 5.7)]
    rendre(lambda k: dessin3(*V[int(round(k))][::-1]), OUT, 0, 0, instants=list(range(len(V))))
