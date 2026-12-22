"""Livre 1 · plan 20, « Scandale. » : le cri d'un locataire ; sa bouche devient la porte ouverte de Gregor (raccord 20 → 21)."""
from lot3 import *
import lot2 as L2, lot3 as L3
from affiche import _f
from corps import pli
DEB = 46.80
HOMMES = ((214, 470, .92, -1), (872, 500, .90, 1), (542, 390, 1.06, 1))      # leurs places à la fin du plan 19


def locataire(t, cri=0, saut=0, bras=None, corps=True, pas=0):
    """Un locataire du plan 19. cri : la mâchoire tombe ; saut : les lunettes décollent ; bras : 0 → 1, il lève les bras ; corps : en pied."""
    j = 120*cri; q = ''; mv_ = lambda P_: [(x*(1+.05*cri), y+(j*min(1, (y-60)/200) if y > 60 else 0), *z) for x, y, *z in P_]
    if bras is not None:                                     # les jambes, puis les bras derrière le buste
        for sg in (-1, 1): d = 60*S(9*t+sg)*pas; q += membre([(sg*92, 1080), (sg*(110+.4*d), 1560), (sg*108+d, 1990)], (104, 84, 62))+g(f'translate({sg*108+d:.0f} 2050) scale(1.7)', soulier(0, 0, sg))
        for sg in (-1, 1):
            a = 7*S(17*t+sg); m = (sg*mix(290, 500, bras), mix(1000, -300, bras)+a*3); ep = (sg*182, 376); k = pli(ep, m, 370, 360, -sg if bras > .5 else sg)
            q += membre([ep, k, m], (72, 64, 48))+p(f'M{m[0]-46:.0f} {m[1]+44:.0f}h92v36h-92Z', '#fdf5e2')+g(f'translate({m[0]:.0f} {m[1]:.0f}) rotate({-90 if bras > .5 else 90}) scale(2.6)', main_ouverte(0, 0, 0, sg))
    q += L_([(-66, 190, 1), (-150, 236), (-218, 300), (-246, 440), (-236, 1130, 1), (236, 1130, 1), (246, 440), (218, 300), (150, 236), (66, 190, 1)] if bras is not None else [(-66, 190, 1), (-150, 236), (-218, 300), (-246, 440), (-262, 1300, 1), (262, 1300, 1), (246, 440), (218, 300), (150, 236), (66, 190, 1)], INK)
    q += p('M-62 214L0 520L62 214Z', '#fdf5e2')+g(f'rotate({4*cri*S(21*t):.1f} 0 300)', p('M-18 300H18L30 470L0 520L-30 470Z', VT))+p('M-96 226L-50 214L4 540L-20 560L-120 330L-84 316Z', CAR)+p('M96 226L50 214L-4 540L20 560L120 330L84 316Z', CAR)+tr('M0 560V1100', CAR, 6)+el(16, 640, 9, 9, OR)+el(16, 760, 9, 9, OR)
    h = el(-138, 6, 22, 36, INK)+el(138, 6, 22, 36, INK)+L_(mv_([(-134, -60), (-112, -168), (0, -206), (112, -168), (134, -60), (136, 60), (120, 160), (70, 268), (0, 306), (-70, 268), (-120, 160), (-136, 60)]), INK)
    h += ''.join(tr(f'M{a} {140+j*.7:.0f}Q{a*.8:.0f} {210+j:.0f} {a*.45:.0f} {272-abs(a)*.4+j:.0f}', CAR, 6) for a in ((-104, -72, 72, 104) if cri > .2 else (-84, -42, 0, 42, 84)))+tr('M-84 -150Q-40 -182 20 -186', CAR, 7)
    if cri > .02: h += el(0, 150+j*.42, 30+44*cri, 8+74*cri, INK)+el(0, 150+j*.42, 26+40*cri, 4+70*cri, OR)+el(0, 150+j*.42, 12+36*cri, 60*cri, PLINTHE)
    h += tr(f'M-58 {118-8*cri}Q-24 {92-14*cri} 0 {108-14*cri}Q24 {92-14*cri} 58 {118-8*cri}', CAR, 12)
    l = ''
    for v in (-1, 1):
        X = v*74; r = 60; l += el(X, 0, 76, 72, OR)+el(X, 0, 61, 60, '#fdf5e2')+clip(rond(X, 0, 60), p(f'M{X-r} 22H{X+r}V80H{X-r}Z', ORF)+g(f'translate({X+6*v:.1f} 25)', bete(t, .8, .42))+p(f'M{X-r} -20L{X} -70H{X+22}L{X-r} 10Z', '#ffffff', op=.7))
    l += tr('M-16 -6Q0 -18 16 -6', OR, 11)
    if saut > .02: h += ''.join(tr(f'M{v*74-34} {-6}Q{v*74} {-40-18*cri} {v*74+34} {-6}', CAR, 10) for v in (-1, 1))
    return q+h+g(f'translate(0 {-88*saut:.1f}) rotate({9*S(15*t)*saut:.1f}) scale({1+.10*saut:.3f})', l)


# ------------------------------------------------------------ A : le cri
def rayons(t, cx, cy, k):
    """Le fond éclate derrière lui : de grands rayons verts, un filet de papier entre deux."""
    s = p('M-900 -900H2000V2300H-900Z', VF); n = 22; a0 = .16*(t-DEB)
    for i in range(n):
        a = a0+2*math.pi*i/n; w = math.pi/n*(.92+.16*S(3*i)); R = 1900; s += p(poly([(cx, cy), (cx+R*C(a), cy+R*S(a)), (cx+R*C(a+w), cy+R*S(a+w))]), VT if i % 2 else '#078a4c')
        b = a+w*1.5; r0 = 430+110*S(5*i)+70*S(19*t+i); s += tr(f'M{cx+r0*C(b):.1f} {cy+r0*S(b):.1f}L{cx+R*C(b):.1f} {cy+R*S(b):.1f}', PAP, 13)
    return clip(rond(cx, cy, 10+1500*k), s)


BOUCHE = 47.36
def planA(t):
    """« Scandale. » : on se rue sur celui du milieu ; ses lunettes sautent, sa bouche s'ouvre, et on tombe dedans : c'est la porte de Gregor."""
    if t >= 47.60: return ouverture(t)
    k = sort(DEB, 47.02, t); cri = sort(46.86, 47.06, t)*(1+.05*S(33*t)); sa = sort(46.88, 47.08, t)+amorti(t-47.08, .16, 6, 30); fr = _f(BOUCHE, 47.60, t)**1.9
    x, y, e = mix(542, 540, k), mix(378, 470, k), mix(1.113, 1.78, k)*(1+.05*_f(47.0, 47.4, t)); s = L2.plan19(46.83)
    s += rayons(t, 540, 640, _f(46.84, 47.04, t)**.8)
    for i, (hx, hy, hk, sg) in enumerate(HOMMES[:2]):        # les deux autres sont poussés hors du cadre
        if k < .98: s += g(f'translate({hx+sg*900*k:.1f} {hy:.1f}) scale({hk*1.05})', locataire(t))
    tb = 7*S(47*t)*cri*(1-fr); my = 150+120*cri*.42           # le centre de la bouche, dans son repère
    z = zoom(1, 26, fr); X, Y = x+tb, y; bx, by = X, Y+e*my; tx, ty = mix(bx, 540, rampe(0, .5, fr)), mix(by, 640, rampe(0, .5, fr))
    s += g(f'translate({X:.1f} {Y:.1f}) scale({e:.3f})', locataire(t, cri, sa))
    if fr > 0: s = g(f'translate({tx:.1f} {ty:.1f}) scale({z:.3f}) translate({-bx:.1f} {-by:.1f})', s)
    return s


def ouverture(t):
    """On ressort par la porte de Gregor : le noir de la bouche est celui de sa chambre."""
    k = douce(47.50, 48.10, t); z = zoom(2.9, 1, k)*(1+.08*_f(47.8, 50.5, t)); fx, fy = mix(DX+200, 540, k), mix(690, 640, k)
    return L2.plan2021(t, True, f'translate(540 640) scale({z:.4f}) translate({-fx:.1f} {-fy:.1f})' if t < 48.10 else None)
