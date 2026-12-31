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
    def roc(P, c):
        a = Pg(lissage(P, 14)).buffer(0); return p(dd(a), c)+p(dd(a.buffer(-1).difference(TL(a, 13, 15)).intersection(Pg([(0, 0), (1100, 0), (1100, SOL-70), (0, SOL-70)])).buffer(-2.5).buffer(2.5)), JA)
    s += roc([(884, SOL, 1), (880, 640), (916, 520), (990, 470), (1070, 480), (1130, 540), (1140, SOL+40, 1)], N3)
    s += roc([(742, SOL+14, 1), (738, 740), (768, 640), (830, 596), (900, 618), (944, 700), (960, SOL+36, 1)], N2)
    s += roc([(900, SOL+34, 1), (906, 780), (950, 716), (1020, 700), (1090, 730), (1130, SOL+60, 1)], N1)
    # l'homme, assis à l'ombre contre la pierre ; Meursault, debout, sur la même ligne et à la même échelle
    s += assis(728, SOL+16, KP, CR)
    s += ''.join(el(388-i*22.2, SOL+14+(3 if i % 2 else -3), 6, 3, JF) for i in range(1, 7))
    return s+g(f'translate(400 {SOL+12}) scale({-KP} {KP})', g('matrix(1 0 0 -.42 0 0)', homme(pas=2.2, vide=JF))+homme(pas=2.2))
if __name__ == '__main__':
    def dessine(k): return p16()
    rendre(dessine, OUT, 0, 0, instants=[0])
