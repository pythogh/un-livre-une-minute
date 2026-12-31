"""Livre 2 · essai, le 16 : une plage immense, le soleil haut, deux hommes minuscules sur le même sol et à la même échelle (image fixe, à juger).
PYTHONPATH=outils python3 …/paysages5.py"""
from paysages4 import *
OUT = 'out/camus-paysages5'
HZ, SOL, KP = 452, 842, .150
def rive(d, a=1., f=0.):
    """Le bord de l'eau en perspective : il part de l'horizon et vient vers nous ; d : décalage vers le large."""
    P = []
    for u in np.linspace(0, 1, 220):
        y = HZ+(1430-HZ)*u**1.7; z = (y-HZ)/390; P.append((700-560*(1-math.exp(-1.5*z))-60*z-d*z+a*16*z**.8*S(7.5*math.log(z+.10)+f), y))
    return P
def cote(P, c): return p(poly(P+[(-30, 1430), (-30, HZ)]), c)
def p16():
    s = ciel(540, 214, 118)
    s += p(poly(lissage([(-20, 420, 1), (120, 396), (260, 408), (420, HZ+2, 1), (-20, HZ+2, 1)], 12)), '#2a64a8')+carre(-10, HZ, 1100, 990, JA)
    # la mer à gauche, en bandes qui suivent le rivage
    s += cote(rive(-74), JO)+cote(rive(-14), '#a9cdf2')+cote(rive(0), CR)+cote(rive(40, 1., .15), CI3)+cote(rive(96, 1.1, .4), CI2)+cote(rive(160, 1.2, .8), CR)+cote(rive(176, 1.2, .84), CI1)+cote(rive(250, 1., 1.3), BL)+cote(rive(345, 1.2, 1.7), CR)+cote(rive(360, 1.2, 1.74), '#1b5ca4')+cote(rive(470, 1., 2.3), BF)
    s += tr(f'M-10 {HZ}H640', '#a9cdf2', 3)
    # les rochers, à droite : trois masses rondes et sombres, un seul croissant de soleil sur chacune
    s += p(poly(lissage([(690, HZ+8, 1), (760, 428), (850, 418), (960, 388), (1100, 380, 1), (1100, 520, 1), (900, 492)], 12)), JO)
    omb = p(poly(lissage([(690, SOL+6, 1), (660, SOL+40), (720, SOL+84), (880, SOL+112), (1100, SOL+124, 1), (1100, SOL-60, 1)], 12)), JF); s += omb
    adoucir = lambda P, r=7: Pg(P).buffer(0).buffer(-r).buffer(2*r).buffer(-r)
    def roc(G_, D_, H_):
        """Un bloc : la face à gauche, la face à droite, plus sombre, et le dessus au soleil."""
        return p(dd(UU([adoucir(G_), adoucir(D_)]).buffer(3).buffer(-3)), N2)+p(dd(adoucir(D_, 5)), N1)+p(dd(adoucir(H_, 5)), BL)
    s += roc([(930, 520), (1000, 560), (1010, SOL), (900, SOL), (906, 640)], [(1000, 560), (1110, 520), (1120, SOL), (1010, SOL)], [(930, 520), (984, 474), (1060, 462), (1120, 482), (1120, 524), (1000, 566)])
    s += roc([(806, 640), (872, 672), (884, SOL+20), (764, SOL+10), (786, 740)], [(872, 672), (960, 636), (984, 740), (980, SOL+24), (884, SOL+20)], [(806, 640), (850, 598), (912, 590), (964, 634), (872, 680)])
    s += roc([(938, 744), (1010, 776), (1018, SOL+44), (912, SOL+30), (918, 800)], [(1010, 776), (1120, 742), (1130, SOL+60), (1018, SOL+44)], [(938, 744), (984, 712), (1060, 700), (1120, 716), (1120, 750), (1010, 784)])
    s += roc([(744, 776), (788, 796), (796, SOL+24), (738, SOL+14)], [(788, 796), (846, 772), (858, SOL+26), (796, SOL+24)], [(744, 776), (776, 750), (816, 746), (850, 772), (788, 802)])
    # l'homme, assis à l'ombre contre la pierre ; Meursault, debout, sur la même ligne et à la même échelle
    s += assis(716, SOL+20, KP, CR)
    s += ''.join(el(388-i*22.2, SOL+14+(3 if i % 2 else -3), 6, 3, JF) for i in range(1, 7))
    return s+g(f'translate(400 {SOL+12}) scale({-KP} {KP})', g('matrix(1 0 0 -.42 0 0)', homme(pas=2.2, vide=JF))+homme(pas=2.2))
if __name__ == '__main__':
    def dessine(k): return p16()
    rendre(dessine, OUT, 0, 0, instants=[0])
