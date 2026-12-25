"""Livre 3 · propositions en images fixes : le plan 7 (« Dès le lendemain, la fièvre. ») et les rideaux.
07-c : la maison ne bouge pas, une seule fenêtre brûle ; la bougie du 8 est derrière la vitre. 07-d : la fièvre est un soleil dans la chambre ; il refroidit et devient la lune du 8.
Rideaux 1 : velours uni, grands plis. Rideaux 2 : lin clair.
PYTHONPATH=outils python3 livres/03-maupassant-le-horla/affiche/pistes_7.py"""
import re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import lot1, lot4, pilotes
from lot2 import *
from pilotes import lit, tete, flamme, _f
ICI = Path(__file__).resolve().parents[1]/'propositions'
NUIT = '#160c2c'


# ------------------------------------------------------------ C : une seule fenêtre
HZ, HS = 1.08, (540, 700)                                  # la maison du 6
def plan7c(Z=2.7, cy=500.):
    """La maison du 6, au même endroit, la nuit ; la caméra avance vers sa fenêtre."""
    vrai, on = lot1.maison, lot1.ondes; lot1.maison = lambda t, *a, **k: vrai(t, 0, 0, nuit=1.); lot1.ondes = lambda t, c: ''
    try: s = plan6(19.1)
    finally: lot1.maison, lot1.ondes = vrai, on
    z = mix(1.0, 1.10, _f(17.06, 20.5, 19.1)); s = g(f'translate(540 700) scale({1/z:.5f}) translate(-540 -700)', s)
    M = {'#e9def5': '#523a9c', '#b9a2ea': '#40297f', '#7f62cc': '#2f1c66', '#6b4cc0': '#2f1c66', '#43218f': '#24124f', '#33186e': '#1c0e40', '#25104f': '#170b36', V: '#2b1560', '#8d5bec': '#4a2c9c'}; s = re.sub('#[0-9a-f]{6}', lambda m: M.get(m[0], m[0]), s)+R(-400, -400, 1500, 1800, NUIT, .22)      # la nuit reste violette, jamais grise
    f = fenetre(); x0, y0, x1, y1 = -22, -212, 22, -140
    lueur = p(rond(0, -176, 62), V, op=.55)
    s += g(f'translate({HS[0]} {HS[1]}) scale({HZ})', lueur+R(x0-15, y0, x0-2, y1, '#5a3aa8')+R(x1+2, y0, x1+15, y1, '#5a3aa8')+R(x0-2, y0-2, x1+2, y1+2, '#efe6fb')+clip(f'M{x0} {y0}H{x1}V{y1}H{x0}Z', f)+R(x0-4, y1, x1+4, y1+4, '#efe6fb'))
    return g(f'translate(540 680) scale({Z}) translate(-540 {-cy})', s)
def fenetre():
    """Derrière la vitre : la bougie du 8 au milieu, lui à côté, la tête dans la main."""
    s = R(-30, -220, 30, -130, '#a57bf6')+p(rond(6, -181, 27), LIL)+p(rond(6, -181, 15), PAP)
    s += R(-30, -149, 30, -130, INK)
    s += R(3.6, -172, 8.4, -149, PAP)+R(6.6, -172, 8.4, -149, LIL)+R(0, -150, 12, -148.4, INK)+tr('M6 -172V-174', INK, .7)+g('translate(6 -173.4) scale(.12)', p('M0 4C-24 -8 -20 -38 0 -78C20 -38 24 -8 0 4Z', V))
    # le dos rond, la tête penchée, l'avant-bras qui la soutient
    s += p(poly(lissage([(-26, -130, 1), (-26, -158), (-22, -171), (-15, -176), (-8, -172), (-6, -160), (-4, -130, 1)], 8)), INK)
    s += g('translate(-12.6 -170.5) rotate(24) scale(.082) translate(0 850)', tete())
    s += tr('M-12 -156L-3 -149L-4.6 -169', INK, 4.8)+p('M-14 -166L-5 -164L-4 -148H-14Z', INK)
    return s


# ------------------------------------------------------------ D : le soleil dans la chambre
def plan7d():
    s = fond(VN)+papier(-270, 1400, -340, 1500, '#2d1a57', 155, 1.29); SX, SY, SR = 540, 640, 400
    s += p(rond(SX, SY, SR), V)
    s += R(-10, 960, 1090, 1400, INK)
    s += p('M208 960H872L990 1400H90Z', '#2d1a57')      # sa lumière au sol
    s += p('M150 1056H850L880 1108H120Z', '#0d0a11', op=.8)
    M = {'#6236bd': INK, '#33186e': '#0e0a15', '#8d62e6': VF, PAP: '#b797f5', LIL: '#8d5bec', '#a98aee': V, '#9a6bf2': '#2d1a57'}
    q = lit(21.2, 0, 1, c1='#2d1a57', lever=1.); q = re.sub('#[0-9a-f]{6}', lambda m: M.get(m[0], m[0]), q)
    s += g('translate(500 1060) scale(.62)', q)
    # la table de nuit, la bougie qui sera celle du 8
    s += R(884, 890, 996, 904, INK)+R(896, 904, 984, 1060, INK)+R(910, 924, 970, 966, '#2d1a57')+el(940, 945, 5, 5, V)+p('M916 886H964L956 892H924Z', INK)
    s += R(932, 826, 948, 888, PAP)+R(941, 826, 948, 888, LIL)+g('translate(940 824) scale(.42)', p('M0 4C-24 -8 -20 -38 0 -78C20 -38 24 -8 0 4Z', PAP))
    return s


# ------------------------------------------------------------ les rideaux
def drape(xo, xi, y0, y1, t, n, col, vent, pince, xp, yp):
    """Peu de plis, larges, inégaux ; deux ombres proches de la couleur du tissu. Ni motif, ni galon, ni frange."""
    H = y1-y0; clair, om, creux = col; Y = np.linspace(y0, y1+4, 40)
    def X(k, y):
        v = np.clip((y-y0)/H, 0, 1.02); x = xo+(xi-xo)*k+(k*.8+.2)*vent*v**1.5*(np.sin(2.3*t-3*v+k)+.9)+4*np.sin(1.7*t+9*k+2*v)*v
        if pince: e = np.exp(-((y-yp)/(95+60*(1-pince)))**2)*pince; x = x+(xp+(k-.5)*30-x)*e+pince*34*(k-.5)*np.exp(-((np.abs(y-yp)-190)/90)**2)
        return x
    B = np.array([0, .21, .47, .66, 1.]) if n == 4 else np.array([0, .30, .62, 1.])
    bas = lambda k: y1+2+7*np.sin(np.pi*np.interp(k, B, range(len(B))))**2
    K = np.linspace(0, 1, 60); C_ = poly([(float(X(0, y)), y) for y in Y[:-1]]+[(float(X(k, bas(k))), float(bas(k))) for k in K]+[(float(X(1, y)), y) for y in Y[:-1][::-1]])
    def ombre(k, l0, l1, c, a=0., b=1.):                  # une ombre : fine en haut, pleine au milieu, elle suit le tombé
        y = np.linspace(y0+H*a, y1+14 if b == 1 else y0+H*b, 30); u = np.linspace(0, 1, 30); w = (l0+(l1-l0)*u)*(np.clip(u*5, 0, 1) if a else 1)*(np.clip((1-u)*4, 0, 1) if b < 1 else 1)
        return p(poly(list(zip(X(k-w, y), y))+list(zip(X(k+w*.18, y), y))[::-1]), c)
    q = ''.join(ombre(k, .035, .125 if i % 2 else .095, om)+ombre(k, .012, .045 if i % 2 else .03, creux) for i, k in enumerate(B[1:-1]))
    q += ombre(.985, .02, .05, om)+ombre(B[1]*.55, 0, .03, om, .45)+ombre((B[-2]+1)/2+.03, .035, 0, om, 0, .5)
    s = p(C_, clair)+clip(C_, q)
    if pince > .2: s += tr(f'M{xp-19} {yp-9}Q{xp} {yp+4} {xp+19} {yp-9}M{xp-18} {yp+11}Q{xp} {yp+22} {xp+18} {yp+11}', INK, 6, round(pince, 2))
    return s
def avec(sorte, f):
    """Dessine f() avec l'un des deux rideaux."""
    def r(xo, xi, y0, y1, t, c, fo, vent=0., pince=0., xp=0, yp=0, n=5):
        nuit = y0 > 60; J = {'velours': ((V, '#6a34cc', '#5629ab') if not nuit else ('#6a34cc', '#5a2bb2', '#472193')), 'lin': ((PAP, '#e6dbf5', '#d3c3f0') if not nuit else ('#cdb9f3', '#b59ce8', '#9a7edb'))}[sorte]
        return drape(xo, xi, y0, y1, t, 4 if abs(xi-xo) > 230 else 3, J, vent, pince, xp, yp)
    v = pilotes.rideau, lot4.rideau; pilotes.rideau = lot4.rideau = r
    try: return f()
    finally: pilotes.rideau, lot4.rideau = v


if __name__ == '__main__':
    import episode
    ICI.mkdir(exist_ok=True); im = lambda svg: Image.fromarray(image(svg))
    def cote(n, L):
        o = Image.new('RGB', (len(L)*734-14, 906), 'white'); [o.paste(q.resize((720, 906), Image.LANCZOS), (i*734, 0)) for i, q in enumerate(L)]; o.save(ICI/f'{n}.jpg', quality=90)
    H8, C_, D_ = im(dessin2(22.33)), im(plan7c()), im(plan7d()); C_.save(ICI/'07-c.jpg', quality=93); D_.save(ICI/'07-d.jpg', quality=93)
    cote('07-c-raccords', (im(plan6(18.55)), C_, im(plan7c(11., 505.)), H8)); cote('07-d-raccords', (im(plan6(19.6)), D_, H8))
    for n, k in (('rideaux-1-velours', 'velours'), ('rideaux-2-lin', 'lin')): cote(n, [im(avec(k, lambda: episode.dessin(t))) for t in (5.6, 9.2, 26.1)])
