"""Livre 2 · 2 → 3 → 4. La caméra s'approche du télégramme jusqu'à ce qu'il remplisse l'image ; le soleil sort, et l'on devine le chemin à travers le papier.
Il baisse le papier : le chemin est là, exactement au même endroit.
PYTHONPATH=outils python3 …/lot18.py [instants…]"""
from lot16 import *
import lot16 as L16, lot15 as L15, lot3 as L3
from affiche import _f
import re
OUT = 'out/camus-lot18'
PX, PY, PK = L3.PX, L3.PY, L3.PK
TZ, S0, S1, CY_ = (3.80, 4.72), 10.40, 10.75, -32.5             # l'approche ; grossissement à l'arrivée, puis lente avancée ; hauteur visée sur le papier
TL_, TB = (5.75, 7.05), (7.20, 8.62)                         # le soleil sort ; il baisse le papier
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
CL = '#fff3cf'
def a_travers(t): return re.sub(r'#[0-9a-fA-F]{6}', lambda m: '#fffdf4' if m.group(0) in (CR, PAP) else teinte(m.group(0), CL, .60), chemin(t))


def plan23(t):
    c, cc = cam(t)
    if t < TZ[1]: return g(c, L3.plan12(t))
    d = rampe(*TB, t); bouge = f'translate({-90*d:.1f} {1830*d:.1f}) rotate({-7*d:.2f} 540 640)' if d > 0 else ''; q = _f(*TL_, t); q = .5*q+.5*q*q*(3-2*q); T_ = 'translate(-148 -504) rotate(-9)'
    kw = dict(t=t, mar=(16, -346), mav=L3.MAIN, tete=-9, main_av=False); f = L3.TELEGRAMME()
    pap = g(cc, homme(**kw)+g(T_, f))
    if q > 0:                                                   # la limite de l'ombre et du soleil traverse le papier ; au soleil, il devient transparent
        X = mix(-420, 1500, q); lum = f'M-900 -900H{X+420:.1f}L{X-420:.1f} 2300H-900Z'; impr = g(cc, g(T_, L3.telegramme3(None)))
        # le chemin ne bouge pas : il est derrière. On le voit entre le papier et ce qui est imprimé dessus.
        lumi = g(cc, g(T_, g(f'translate(-54 -95) scale({L3.KT:.6f})', carre(0, 0, 880, 1222, CL))))
        return (chemin(t) if d > 0 else '')+g(bouge or 'translate(0 0)', pap+clip(lum, lumi))+clip_papier(t, cc, T_, bouge, lum, a_travers(t))+g(bouge or 'translate(0 0)', clip(lum, impr)+g(cc, L3.PINCE))
    return g(bouge or 'translate(0 0)', pap+g(cc, L3.PINCE))
def clip_papier(t, cc, T_, bouge, lum, s):
    """s, dans le repère de l'écran, vu à travers la partie du papier qui est au soleil."""
    if bouge and rampe(*TB, t) >= 1: return ''
    P = [matrice(f'{bouge} {cc} {T_}', q) for q in ((-54, -95), (54, -95), (54, 55), (-54, 55))]; return clip(poly(P), s if not lum or t >= TL_[1] else clip(lum, s))
def matrice(tr_, q):
    M = np.eye(3)
    for n, a in re.findall(r'(\w+)\(([^)]*)\)', tr_):
        a = [float(v) for v in a.split()]
        if n == 'translate': N = [[1, 0, a[0]], [0, 1, a[1] if len(a) > 1 else 0], [0, 0, 1]]
        elif n == 'scale': N = [[a[0], 0, 0], [0, a[1] if len(a) > 1 else a[0], 0], [0, 0, 1]]
        else:
            r = math.radians(a[0]); u, v = a[1:] if len(a) > 1 else (0, 0); N = [[C(r), -S(r), u-u*C(r)+v*S(r)], [S(r), C(r), v-u*S(r)-v*C(r)], [0, 0, 1]]
        M = M@np.array(N, float)
    return tuple((M@np.array([*q, 1.]))[:2])


def episode(t):
    if TZ[0] <= t < TB[1]: return plan23(t)
    if TB[1] <= t < 9.30: return chemin(t)
    return L16.episode(t)
dessin = episode


if __name__ == '__main__':
    A = [float(a) for a in sys.argv[1:]]
    rendre(episode, OUT, 0, 0, instants=A)
