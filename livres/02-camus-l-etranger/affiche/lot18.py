"""Livre 2 · 2 → 3 → 4. La caméra s'approche du télégramme jusqu'à ce qu'il remplisse l'image ; il le baisse, et le chemin est là.
PYTHONPATH=outils python3 …/lot18.py [instants…]"""
from lot16 import *
import lot16 as L16, lot15 as L15, lot3 as L3
from affiche import _f
OUT = 'out/camus-lot18'
PX, PY, PK = L3.PX, L3.PY, L3.PK
TZ, S0, S1, CY_ = (3.80, 4.72), 10.40, 10.75, -32.5             # l'approche ; grossissement à l'arrivée, puis lente avancée ; hauteur visée sur le papier
TB = (6.08, 7.72)                                            # il baisse le papier, sur « et tout est déjà là »
def cam(t):
    """La caméra, puis la même avec le repère du personnage."""
    k = douce(*TZ, t); z = 1+.02*max(0, min(t, TZ[1])-2.6); a = math.radians(-9); lx, ly = -148-CY_*S(a), -504+CY_*C(a); x, y = 700+(PX+lx*PK-700)*z, 560+(PY+ly*PK-560)*z
    s = S0; Z = zoom(1, s/(PK*z), k); w = (1-1/Z)/(1-PK*z/s); e = 1+(S1/S0-1)*_f(TZ[0]+.4, TB[1], t)*rampe(TZ[0]+.4, TZ[1]+.6, t)
    c = f'translate({mix(540, 540, w):.2f} 640) scale({e:.5f}) rotate({8*k:.3f}) scale({Z:.5f}) translate({-mix(540, x, w):.3f} {-mix(640, y, w):.3f})'; return c, c+f' translate(700 560) scale({z:.5f}) translate(-700 -560) translate({PX} {PY}) scale({PK})'


def chemin(t):
    """Le plan 4, tel qu'il est : le même dessin et la même marche que dans lot15."""
    v = L15.grand(min(t, L15.A45)); a, b = L3.sur(L15.u_c(t)); e = L15.loupe(min(t, L15.A45)); x, y = L3.sur(L3._LG*.13)
    c = g(f'translate({a:.2f} {b-L15.HAUT_:.2f}) scale({1/e:.5f}) translate({-v.o[0]:.2f} {-v.o[1]:.2f})', L15.boite(t, v)); e = L15.loupe(t)
    return g(f'translate(540 640) scale({e:.5f}) translate(-540 -640)', L3.pays(t, 1)+carre(x-34, y-66, 74, 26, INK)+L15.gens(t, L15.Plat(), c))
def plan23(t):
    c, cc = cam(t)
    if t < TZ[1]: return g(c, L3.plan12(t))
    d = rampe(*TB, t); bouge = f'translate({-90*d:.1f} {1830*d:.1f}) rotate({-7*d:.2f} 540 640)'
    kw = dict(t=t, mar=(16, -346), mav=L3.MAIN, tete=-9, main_av=False); pap = g(cc, homme(**kw)+g('translate(-148 -504) rotate(-9)', L3.TELEGRAMME())+L3.PINCE)
    return (chemin(t) if d > 0 else '')+g(bouge, pap)


def episode(t):
    if TZ[0] <= t < TB[1]: return plan23(t)
    if TB[1] <= t < 9.30: return chemin(t)
    return L16.episode(t)
dessin = episode


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, 0, 0, instants=A)
