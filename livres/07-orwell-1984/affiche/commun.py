"""Livre 7 · palette et dessins uniques de l'épisode."""
import random, math
from affiche import *
TU, VE, NO, PA = '#35b3b5', '#d8371f', '#14171f', '#eef0ea'
TF, TN, TC, VF = '#1f7f84', '#10474d', '#a9dcda', '#96230f'
VN, PO = '#4a140c', '#d3d6cc'                                  # vermillon nuit, papier à l'ombre


def sym(R): return R+[(-q[0],)+tuple(q[1:]) for q in R[::-1]]


def tete_dos():
    """Sa tête, la même partout (demande de l'artiste) : cheveux très clairs, des mèches dessinées, la nuque et les oreilles. Celle du plan 5, réduite."""
    H = lissage([(-108, -842), (-116, -912), (-92, -976), (-40, -1010), (18, -1014), (30, -1038, 1), (44, -1010), (84, -982), (110, -920), (106, -844), (94, -792), (76, -752), (60, -728, 1), (46, -738), (34, -716, 1), (18, -730), (4, -710, 1), (-12, -728), (-28, -714, 1), (-42, -736), (-60, -724, 1), (-78, -754), (-98, -794)], 6)
    o = lambda sg: p(poly(lissage([(sg*98, -862), (sg*122, -872), (sg*134, -842), (sg*126, -800), (sg*108, -780), (sg*96, -794)], 5)), '#7a1e10')
    s = p('M-78 -800L-74 -700L-84 -664Q0 -620 80 -664L70 -700L76 -800Z', '#5a160c')+o(-1)+o(1)+p(poly(H), PA)+clip(poly(H), p('M60 -1040C96 -960 92 -820 40 -700H200V-1040Z', '#c3c9be'))
    s += ''.join(tr(q, '#9aa297', 10) for q in ('M30 -1000C-4 -985 -40 -950 -52 -890', 'M36 -996C24 -930 12 -880 10 -800', 'M44 -996C66 -950 72 -890 62 -820', 'M-70 -860C-72 -830 -66 -800 -52 -772'))
    return g('translate(1 -144) scale(.25)', s)


def winston(ruban=False, c=NO, cheveux=PA):
    """ruban : le ruban rouge de Julia noué au poignet. De dos, voûté, combinaison, cheveux très clairs. Pieds en (0, 0), 400 de haut."""
    corps = [(16, -330), (50, -318), (74, -286), (82, -215), (80, -158), (68, -146), (60, -160), (58, -140), (60, -70), (56, -12, 1), (62, 0, 1), (10, 0, 1), (8, -70), (0, -140)]
    s = p(poly(lissage(sym(corps[:-1])[:13]+[(0, -146, 1)]+sym(corps[:-1])[13:], 8)), c)
    s += p('M-21 -350C-20 -334 -27 -322 -46 -315H46C27 -322 20 -334 21 -350Z', c)+el(-29, -350, 6, 10, c)+el(27, -350, 6, 10, c)
    if cheveux == PA and c == NO: s += tete_dos()
    else: s += p('M-28 -352C-34 -386 -16 -400 2 -398L12 -404L14 -395C28 -390 31 -372 26 -350C24 -338 20 -330 14 -326Q0 -318 -15 -326C-22 -330 -26 -338 -28 -352Z', cheveux)
    s += tr('M-54 -196Q0 -188 54 -196', TF if c == NO else c, 4)                 # ceinture de la combinaison
    s += noeud(0 if ruban is True else ruban) if ruban is not False else ''
    return g('scale(.9 1)', s)                                          # frêle


def _lisere():
    """Le bord éclairé du bras : la différence entre le corps et le même corps décalé. Il suit donc exactement le contour."""
    from shapely.geometry import Polygon, box
    from shapely import affinity
    G = Polygon(lissage(sym([(16, -330), (50, -318), (74, -286), (82, -215), (80, -158), (68, -146), (60, -152, 1), (0, -146, 1)]), 8)).buffer(0); r = []
    for sg in (-1, 1):
        L = G.difference(affinity.translate(G, -sg*5.5, 3.5)).intersection(box(*((-90, -326, -20, -168) if sg < 0 else (20, -326, 90, -168)))); r.append(''.join(poly(h.exterior.coords[:-1]) for h in getattr(L, 'geoms', [L]) if h.area > 6))
    return r
LISERE = _lisere()
def lisere(c=TC, cote=-1): return p(LISERE[0 if cote < 0 else 1], c)


def oiseau(k=0, c=VE):
    """Trait de plume qui vole ; k = position des ailes, de 0 (hautes) à 1 (basses)."""
    a = mix(-128, 40, k); b = mix(-104, 62, k)
    return p(f'M-190 {a+20:.0f}C-150 {a-14:.0f} -70 {a*.35-20:.0f} -22 -8C-8 -26 14 -30 30 -20L62 -10L32 0C70 {b*.3:.0f} 130 {b*.75:.0f} 178 {b:.0f}C140 {b*.62+30:.0f} 84 46 26 34C6 44 -24 46 -58 66C-46 44 -44 34 -36 24C-84 14 -140 {a*.5+10:.0f} -190 {a+20:.0f}Z', c)


# ------------------------------------------------------------ encres : trames de points et hachures
def _pts(i, c, pas, r, a=22): return f'<pattern id="{i}" width="{pas}" height="{pas}" patternUnits="userSpaceOnUse" patternTransform="rotate({a})"><circle cx="{pas/2}" cy="{pas/2}" r="{r}" fill="{c}"/></pattern>'
def _lueur(i, c, o): return f'<radialGradient id="{i}">'+''.join(f'<stop offset="{q/8:.3f}" stop-color="{c}" stop-opacity="{o*(1-(max(0, q/8-.12)/.88))**2:.3f}"/>' for q in range(9))+'</radialGradient>'      # une lumière qui déborde : douce, jamais en points
def _hac(i, c, pas, e, a): return f'<pattern id="{i}" width="{pas}" height="{pas}" patternUnits="userSpaceOnUse" patternTransform="rotate({a})"><rect width="{e}" height="{pas}" fill="{c}"/></pattern>'
MOTIFS = trames(NO)+'<defs>'+''.join(_pts(f'c{k}', TF, 13, r) for k, r in enumerate((1.6, 2.6, 3.7, 4.9, 6.0)))+''.join(_pts(f'l{k}', TC, 12, r) for k, r in enumerate((1.4, 2.3, 3.3)))+_hac('hn', NO, 10, 4.5, -38)+_hac('hf', '#0a0c11', 9, 4, 52)+_hac('ht', TN, 10, 4, -38)+_hac('hr', VF, 9, 4, -38)+_pts('pr', VE, 11, 3.1)+_pts('lh', TU, 11, 2.7)+'<radialGradient id="nuit101">'+''.join(f'<stop offset="{a}" stop-color="#03090b" stop-opacity="{b}"/>' for a, b in ((0, 0), (.13, 0), (.19, .30), (.25, .66), (.33, .86), (1, .95)))+'</radialGradient><radialGradient id="vig" cx=".5" cy=".5" r=".72"><stop offset=".45" stop-color="#05080b" stop-opacity="0"/><stop offset=".8" stop-color="#05080b" stop-opacity=".34"/><stop offset="1" stop-color="#05080b" stop-opacity=".86"/></radialGradient><linearGradient id="bal" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a9dcda" stop-opacity="0"/><stop offset=".93" stop-color="#a9dcda" stop-opacity=".42"/><stop offset="1" stop-color="#eef0ea" stop-opacity=".75"/></linearGradient>'+_lueur('gR', '#ff6a48', .62)+_lueur('gT', TU, .60)+_lueur('gP', TC, .55)+'</defs>'


def lueur(x, y, w, h, d, c='gR', op=1.): return p(f'M{x-d:.1f} {y-d:.1f}h{w+2*d:.1f}v{h+2*d:.1f}h{-w-2*d:.1f}Z', f'url(#{c})', op=op)
def carre(x, y, w, h, c, **k): return p(f'M{x} {y}h{w}v{h}h{-w}Z', c, **k)


def fin(s, k, seuil=.3):
    """Dessin réduit à l'échelle k : sous le seuil, les trames deviennent invisibles et très lentes à calculer ; on les retire."""
    import re
    if seuil <= k < 1.9*seuil: return re.sub(r'(fill="url\(#\w+\)")(?! fill-op)', f'\\1 fill-opacity="{(k/seuil-1)/.9:.3f}"', s)          # elles s'effacent peu à peu, jamais d'un coup
    return s if k >= seuil else re.sub(r'<path [^>]*url\(#[^>]*/>|<ellipse [^>]*url\(#[^>]*/>', '', s)


def noeud(t=0):
    """Le ruban de Julia, noué au poignet ; il flotte un peu."""
    a, b = 7*math.sin(3*t), 9*math.sin(3*t-1)
    return p('M57 -186L88 -190L89 -168L57 -166Z', VE)+p(f'M74 -172C96 -150 {80+a:.1f} -122 {98+b:.1f} -92L{84+b:.1f} -98L{76+b:.1f} -84C{66+a:.1f} -118 78 -140 64 -168Z', VE)+tr(f'M66 -178L82 -180M76 -164C90 -146 {76+a:.1f} -124 {88+b:.1f} -100', '#f0644a', 2.5)


_RAMPE = ((0, '#05080b'), (.10, '#0a1f23'), (.22, TN), (.40, TF), (.58, TU), (.80, TC), (1, PA))
def virer(s, k=1., sauf=()):
    """Passe un dessin rouge sous la lumière de l'écran : chaque rouge devient un turquoise de même valeur."""
    import re
    def f(m):
        c = m[0]; R, G, B = (int(c[i:i+2], 16) for i in (1, 3, 5))
        if c in sauf or R < G+9: return c
        L = (.42*R+.45*G+.13*B)/255*1.18
        for (a, x), (b, y) in zip(_RAMPE, _RAMPE[1:]):
            if L <= b: return teinte(c, teinte(x, y, (L-a)/(b-a)), k)
        return teinte(c, PA, k)
    if k <= 0: return s
    s = re.sub(r'#[0-9a-fA-F]{6}', f, s); T = {'pr': 'lh', 'hr': 'ht', 'gR': 'gT'}
    if k >= 1: return re.sub(r'url\(#(pr|hr|gR)\)', lambda m: f'url(#{T[m[1]]})', s)
    def deux(m):                                               # la trame rouge s'efface pendant que la turquoise monte
        u = f'fill="url(#{m[2]})"'; return m[0].replace(u, u+f' fill-opacity="{1-k:.3f}"')+m[0].replace(u, f'fill="url(#{T[m[2]]})" fill-opacity="{k:.3f}"')
    return re.sub(r'<(path|ellipse|rect|circle) [^>]*?fill="url\(#(pr|hr|gR)\)"[^>]*/>', deux, s)


def trap(a, b, t, r=.22):
    """Avancée à vitesse presque constante, départ et arrivée doux : pour les longs zooms (donner le résultat à zoom())."""
    u = min(1, max(0, (t-a)/(b-a))); h = 1/(1-r)
    return h*u*u/(2*r) if u < r else 1-h*(1-u)**2/(2*r) if u > 1-r else h*(u-r/2)
