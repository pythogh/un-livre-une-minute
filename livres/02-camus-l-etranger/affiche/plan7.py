"""Livre 2 · 7, « et il ne pleure pas » : quatre idées à la place des grosses gouttes (images fixes, à choisir).
A : une pluie fine, en traits, sauf sur lui. B : le ciel pleure des étoiles. C : la lune laisse tomber une seule goutte, elle devient la mer. D : rien ne tombe.
PYTHONPATH=outils python3 …/plan7.py"""
from lot26 import *
import lot21 as L21, lot26 as L26, lot7 as L7
OUT = 'out/camus-plan7'
P1_, P2_ = '#8fb8ea', '#4f7fbd'


def A7(t):
    """Des traits fins, bien répartis, sur deux distances ; il reste une bande sèche autour de lui."""
    X, Y, z = L21.cadre(t); s = ''; r = random.Random(5); ye = L7.eau_y7(t)
    for loin in (1, 0):
        pas, l, w, v = (44, 58, 2.6, 900) if loin else (66, 104, 4.2, 1400)
        for i in range(-1, int(1080/pas)+2):
            for j in range(-1, 9):
                H = 1500/8; x = i*pas+r.uniform(-.36, .36)*pas; y = (j*H+r.uniform(0, .8)*H+v*t) % 1700-150; L_ = l*r.uniform(.7, 1.15)
                bas = Y+8 if loin else ye-4
                if X-150 < x < X+215 or y > bas: continue
                s += tr(f'M{x:.1f} {y:.1f}V{min(bas, y+L_):.1f}', P2_ if loin else P1_, w)
    for i in range(16):                                         # ce qui tombe sur le haut du mur
        x = 20+i*70+r.uniform(-20, 20)
        if not X-170 < x < X+235: q = (2.3*t+r.random()) % 1; s += el(x, Y+3, 5+15*q, 1.5+4*q, 'none', P1_, 3*(1-q)+.4)
    return s


def B7(t):
    """Le ciel laisse tomber ses étoiles, derrière les collines."""
    s = ''; a = math.radians(118); u, v = C(a), S(a)
    for x, y, L_, w in ((150, 250, 210, 8), (332, 118, 150, 6), (418, 330, 250, 9), (600, 170, 180, 7), (760, 292, 150, 6), (905, 140, 230, 8), (1010, 330, 190, 7), (246, 62, 90, 4.5), (820, 70, 80, 4.5)):
        s += p(f'M{x-u*L_:.1f} {y-v*L_:.1f}L{x+v*w:.1f} {y-u*w:.1f}L{x-v*w:.1f} {y+u*w:.1f}Z', '#5d8ac4')+p(f'M{x-u*L_*.6:.1f} {y-v*L_*.6:.1f}L{x+v*w*.7:.1f} {y-u*w*.7:.1f}L{x-v*w*.7:.1f} {y+u*w*.7:.1f}Z', CR)
        k = w*2.1; s += p(''.join(f'{"M" if i == 0 else "L"}{x+(k if i % 2 == 0 else k*.42)*C(math.pi*i/5-math.pi/2):.1f} {y+(k if i % 2 == 0 else k*.42)*S(math.pi*i/5-math.pi/2):.1f}' for i in range(10))+'Z', CR)
    return s


def lune(x, y, R): return p(f'M{x+R*.42:.1f} {y-R*.91:.1f}A{R} {R} 0 1 0 {x+R*.42:.1f} {y+R*.91:.1f}A{R*.96:.1f} {R*.96:.1f} 0 0 1 {x+R*.42:.1f} {y-R*.91:.1f}Z', CR)
def larme(x, y, a, c, l):
    """Une goutte bien dessinée : pointe longue, ventre rond, un seul reflet."""
    return p(f'M{x} {y-2.5*a:.1f}C{x+.18*a:.1f} {y-1.5*a:.1f} {x+a:.1f} {y-.85*a:.1f} {x+a:.1f} {y}A{a} {a} 0 0 1 {x-a:.1f} {y}C{x-a:.1f} {y-.85*a:.1f} {x-.18*a:.1f} {y-1.5*a:.1f} {x} {y-2.5*a:.1f}Z', c)+f'<path d="M{x-.58*a:.1f} {y+.06*a:.1f}A{.6*a:.1f} {.6*a:.1f} 0 0 0 {x-.08*a:.1f} {y+.6*a:.1f}" fill="none" stroke="{l}" stroke-width="{.2*a:.1f}" stroke-linecap="round"/>'
def C7(t): return lune(300, 210, 104)+larme(344, 700, 34, P1_, CR)
def D7(t): return ''
IDEES7 = [(A7, 15.93), (B7, 15.93), (C7, 15.80), (D7, 15.93)]
def image(k):
    f, t = IDEES7[int(round(k))]; a = L21.pluie7; L21.pluie7 = f
    try: return L26.episode(t)
    finally: L21.pluie7 = a


if __name__ == '__main__': rendre(image, OUT, 0, 0, instants=[0, 1, 2, 3])
