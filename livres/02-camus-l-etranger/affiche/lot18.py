"""Livre 2 · 2 → 3 → 4. La caméra s'approche du télégramme jusqu'à ce qu'il remplisse l'image ; il le baisse, et le chemin est là.
PYTHONPATH=outils python3 …/lot18.py [instants…]"""
from lot16 import *
import lot16 as L16, lot15 as L15, lot3 as L3
from affiche import _f
OUT = 'out/camus-lot18'
PX, PY, PK = L3.PX, L3.PY, L3.PK
TZ, S0, S1, CY_ = (3.80, 4.72), 8.70, 10.62, -30             # l'approche ; grossissement à l'arrivée, puis quand il l'approche de ses yeux ; hauteur visée sur le papier
PRES = (5.10, 6.12)
TB = (6.08, 7.72)                                            # il baisse le papier, sur « et tout est déjà là »
def cam(t):
    """La caméra, puis la même avec le repère du personnage."""
    k = douce(*TZ, t); z = 1+.02*max(0, min(t, TZ[1])-2.6); a = math.radians(-9); lx, ly = -148-CY_*S(a), -504+CY_*C(a); x, y = 700+(PX+lx*PK-700)*z, 560+(PY+ly*PK-560)*z
    s = S0; Z = zoom(1, s/(PK*z), k); w = (1-1/Z)/(1-PK*z/s); e = zoom(1, S1/S0, rampe(*PRES, t))*(1+.022*_f(4.3, 5.4, t))
    c = f'translate({mix(540, 540, w):.2f} 640) scale({e:.5f}) rotate({8*k:.3f}) scale({Z:.5f}) translate({-mix(540, x, w):.3f} {-mix(640, y, w):.3f})'; return c, c+f' translate(700 560) scale({z:.5f}) translate(-700 -560) translate({PX} {PY}) scale({PK})'


def chemin(t):
    """Le plan 4, tel qu'il est : le même dessin et la même marche que dans lot15."""
    v = L15.grand(min(t, L15.A45)); a, b = L3.sur(L15.u_c(t)); e = L15.loupe(min(t, L15.A45)); x, y = L3.sur(L3._LG*.13)
    c = g(f'translate({a:.2f} {b-L15.HAUT_:.2f}) scale({1/e:.5f}) translate({-v.o[0]:.2f} {-v.o[1]:.2f})', L15.boite(t, v)); e = L15.loupe(t)
    return g(f'translate(540 640) scale({e:.5f}) translate(-540 -640)', L3.pays(t, 1)+carre(x-34, y-66, 74, 26, INK)+L15.gens(t, L15.Plat(), c))
def souffle(t):
    """Le vent dans le papier : 0 pendant le plan 2, plein quand on est tout près."""
    return rampe(4.10, 4.70, t)*(1-.35*rampe(5.6, 6.1, t))
def onde(y, t):
    """De combien le papier s'écarte, à la hauteur y (0 en haut, 1222 en bas) ; il est tenu près du bas."""
    h = max(0, 1010-y)/1010; return souffle(t)*(17*h**1.4*S(2.9*t-3.0*h)+7*h**1.2*S(5.3*t-6.5*h+1))
def papier(t):
    """Le télégramme découpé en fines bandes qui glissent l'une sur l'autre : il ondule. Les plis prennent la lumière."""
    f = L3.TELEGRAMME(); k = souffle(t)
    if k <= 0: return f
    u = .5+.5*S(2.9*t-1.2); v = .5+.5*S(2.3*t+.8); H = 26; q = ''
    ombre_ = g(f'translate(-54 -95) scale({L3.KT:.6f})', p('M440 124H880V1222H440Z', '#c9b27c', op=k*(.06+.13*u))+p('M0 560H880V1222H0Z', '#c9b27c', op=k*(.03+.10*v)))
    f = f.replace('</g>', '</g>')+ombre_
    for i in range(math.ceil(1222/H)):
        y0, y1 = -95+L3.KT*H*i, -95+L3.KT*min(1222, H*(i+1)); d0, d1 = onde(H*i, t)*L3.KT, onde(H*(i+1), t)*L3.KT; m = (d1-d0)/(y1-y0)
        q += g(f'matrix(1 0 {m:.5f} 1 {d0-m*y0:.4f} 0)', clip(f'M-60 {y0-.03:.3f}H60V{y1+.05:.3f}H-60Z', f))
    return q
def plan23(t):
    """La main ne serre pas une planche : elle respire, le papier flotte ; il l'approche de ses yeux, puis le baisse."""
    c, cc = cam(t)
    if t < 4.10: return g(c, L3.plan12(t))
    d = rampe(*TB, t); k = souffle(t); bouge = f'translate({-90*d+6*k*S(1.9*t):.2f} {1830*d+9*k*S(2.5*t+1):.2f}) rotate({-7*d+.9*k*S(1.7*t+.4):.3f} 760 1200)'
    kw = dict(t=t, mar=(16, -346), mav=L3.MAIN, tete=-9+2*S(1.7*t)*(1-rampe(4.1, 4.7, t)), main_av=False); pap = g(cc, homme(**kw)+g('translate(-148 -504) rotate(-9)', papier(t))+L3.PINCE)
    # derrière, la place tant qu'on la voit ; le chemin prend sa place quand le papier couvre toute l'image
    return (chemin(t) if t >= PRES[1]-.04 else g(cam(min(t, 5.0))[0], L3.plan12(min(t, 4.7), False)) if t < 5.9 else fond(JA))+g(bouge, pap)


def episode(t):
    if TZ[0] <= t < TB[1]: return plan23(t)
    if TB[1] <= t < 9.30: return chemin(t)
    return L16.episode(t)
dessin = episode


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, 0, 0, instants=A)
