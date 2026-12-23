"""Livre 4 · plans 4 à 10 animés avec leurs raccords, calés sur la voix (suite de anim_1_3.py).
PYTHONPATH=outils python3 livres/04-dostoievski-crime-et-chatiment/recomposition/anim_4_10.py [début fin]"""
import copy, io, math, re, sys, concurrent.futures as cf
from functools import lru_cache
from pathlib import Path
import numpy as np, resvg_py
from PIL import Image
from svgelements import Path as SP
from shapely import affinity
from shapely.geometry import Polygon
from shapely.ops import unary_union
import mouvements as M
import planches as Q, affiches as A, anim_1_3 as D
from affiches import L, p, tr, el, g, clip, poly, lissage, HOMME, LAME, INK, OCRE, SABLE, CREAM, NOIX, ROUGE, ET, _c
from anim_1_3 import rampe, sort, S, mv, FPS, W, H
from matiere import matiere
from personnages import bicorne, CORPS

DEBUT, FIN = 6.40, 24.24
OUT = Path('out/anim-4-10')
OUT = Path(__import__('os').environ.get('SORTIE', OUT))
RG = '#bc2332'                                              # rouge des planches 5 à 10
mix = lambda a, b, k: a+(b-a)*k


def arbre(n): L(n, 0); return copy.deepcopy(_c[n])
def net(x):
    for y in x.iter(): y.attrib.pop('filter', None)
    return x
def suite(els): return ''.join(S(x) for x in els if x.tag != 'filter')


def vol(t, groupe, t0, vitesse=30, batt=1.7, col=INK, montee=1.):
    """Fonction `oiseaux` du Horla (outils/mouvements.py) : les ailes battent, chaque oiseau à son rythme."""
    n = 10.; o = ''
    for j, (x, y, k) in enumerate(groupe):
        u = (t-t0)/n; b = (batt+.23*(j % 3))*n
        o += g(f'translate({x+vitesse*(t-t0):.1f} {y-7*montee*(t-t0)+7*math.sin(1.3*t+j*2):.1f}) scale({k})', M.oiseaux(u+j*.037, 0, 35*(u+j*.037), 1, distance=0, battements=b, couleur=col))
    return o


VOLEE = [(330, 210, .95), (452, 158, .8), (540, 236, .7), (846, 262, .9)]


# ------------------------------------------------------------ silhouettes qui se changent l'une en l'autre
def affine(m):
    M = np.eye(3)
    for nom, v in re.findall(r'(\w+)\(([^)]*)\)', m or ''):
        v = [float(x) for x in re.split(r'[ ,]+', v.strip())]; T = np.eye(3)
        if nom == 'translate': T[:2, 2] = v[0], (v[1] if len(v) > 1 else 0)
        elif nom == 'scale': T[0, 0], T[1, 1] = v[0], v[-1]
        else: c, q = math.cos(math.radians(v[0])), math.sin(math.radians(v[0])); T[:2, :2] = [[c, -q], [q, c]]
        M = M @ T
    return M


def polygone(d, m=''):
    pts, M = [], affine(m)
    for sub in SP(d).as_subpaths():
        sub = SP(sub); a = np.array([(z.x, z.y, 1) for z in (sub.point(i/500) for i in range(500))]) @ M.T
        pts.append(a[:, :2])
    return unary_union([Polygon(a).buffer(0) for a in pts])


def contour(P, bas=None, n=160):
    """n points à gauche, n à droite, du sommet au milieu de la base."""
    if P.geom_type != 'Polygon': P = max(P.geoms, key=lambda a: a.area)
    c = np.array(P.exterior.coords)[:-1]
    if P.exterior.is_ccw: c = c[::-1]
    h = c[:, 1].argmin(); c = np.roll(c, -h, 0)
    yb = c[:, 1].max(); base = np.where(c[:, 1] > yb-6)[0]; xm = (c[base, 0].min()+c[base, 0].max())/2
    b = base[np.abs(c[base, 0]-xm).argmin()]
    def pas(a):
        s = np.r_[0, np.cumsum(np.hypot(*np.diff(a, axis=0).T))]; u = np.linspace(0, s[-1], n)
        return np.c_[np.interp(u, s, a[:, 0]), np.interp(u, s, a[:, 1])]
    return np.r_[pas(c[:b+1]), pas(np.r_[c[b:], c[:1]])]


H7 = (505, 640, 3.95)                                       # l'homme du 05 et du 31, le même dessin : haut du crâne, agrandissement
CX7, CY7, INC7 = 590, 722, -5                              # le bicorne : au milieu du crâne, bord au-dessus du sourcil, à peine relevé devant
BANDE = [(-10, 1046), (1100, 844), (1100, 912), (-10, 1110)]  # le bandeau rouge : toujours devant lui, sous le chapeau, du 07 au 08
PLI = lambda x: 1021-272/1100*x                            # l'arête entre la table et le mur
@lru_cache(None)
def silhouettes():
    e = arbre(5)[87][0].get('d'); roi = arbre(6)[48]
    r = contour(unary_union([polygone(x.get('d')) for x in roi if x.get('d') and x.get('fill') != 'none']))
    # le pied de l'ombre suit exactement le pli du mur
    X = 640+.83*r[:, 0]-.06*r[:, 1]; r = np.c_[X, PLI(640+.83*r[:, 0])+.83*r[:, 1]+2]
    b = affinity.affine_transform(polygone(e), [H7[2], 0, 0, H7[2], H7[0]-481*H7[2], H7[1]-714*H7[2]]).buffer(6).buffer(-12).buffer(6).intersection(Polygon([(-50, 0), (1130, 0), (1130, 1372), (-50, 1372)]))
    h = affinity.translate(affinity.rotate(Polygon(lissage(CORPS)).buffer(0), INC7, origin=(0, 0)), CX7, CY7)
    z = arbre(8)[86]; f = unary_union([polygone(z[0].get('d')), Polygon([(475+34*math.cos(i/20*math.pi), 644+32*math.sin(i/20*math.pi)) for i in range(40)])])
    return contour(polygone(e, 'translate(-22 0)')), r, contour(b), contour(unary_union([b, h])), contour(f)-[49, 0]


# ------------------------------------------------------------ 3 → 4 : on passe la porte
def avance(t, force):
    """Travelling du 04 : on avance lentement vers la ville. Plus c'est près, plus ça grandit ; l'horizon ne bouge pas."""
    v = t-7.5; c = 0 if v < 0 else v*v/1.6 if v < .8 else v-.4
    k = 1+force*c/3.6; return f'translate(650 705) scale({k:.5f}) translate(-650 -705)'
VILLE, EAU, RIVE, ARBRE = .07, .12, .20, .26


def bez(P, n=60):
    """Points d'une suite de courbes de Bézier (quadratiques ou cubiques)."""
    r = []
    for q in P:
        q = np.array(q, float); u = np.linspace(0, 1, n)[:, None]
        r.append((1-u)**2*q[0]+2*u*(1-u)*q[1]+u*u*q[2] if len(q) == 3 else (1-u)**3*q[0]+3*u*(1-u)**2*q[1]+3*u*u*(1-u)*q[2]+u**3*q[3])
    return np.concatenate(r)


BERGE = bez([[(-40, 920), (237, 919), (657, 1176)], [(657, 1176), (828, 1297), (1120, 1245)]])
TRONC = bez([[(-25, 1275), (190, 748), (-5, 419), (311, -30)]])[::-1]
BRANCHES = {461: bez([[(37, 599), (92, 166), (601, -41)]]), 531: bez([[(41, 263), (157, 39), (395, -15)]])}


def tiges(t):
    """Le vent dans les feuilles, le même avant et après la coupe."""
    z = list(net(arbre(4))[1])
    for j in FEUILLES:
        if z[j].tag == 'g': z[j].set('transform', z[j].get('transform')+f' rotate({3.5*math.sin(1.7*t+j*.6):.2f})')
    return z


def cadre4(t, Zn):
    """Rien n'entre par les bords : le dernier barreau ralentit et reste, c'est le tronc ; la traverse de la grille s'incline, c'est la rive.
    Zn : grossissement de la grille (ombre.monde)."""
    if t < 7.04: return ''
    z = tiges(t); fx, fy = 704.7, 373.
    y = np.linspace(-40, 1400, 90); xr = np.interp(y, TRONC[:, 1], TRONC[:, 0]); xb = fx-33.4*Zn
    xr = 38*np.logaddexp(xb/38, xr/38); xg = max(-60, fx-49*Zn)
    s = p(poly(np.r_[np.c_[xr, y], [(xg, 1400), (xg, -40)]]), INK)
    bord = lambda b: np.interp(b, y, xr)-34                  # les branches et les feuilles sortent du tronc, jamais détachées de lui
    k = smoother(7.22, 8.30, t)
    for j, B in BRANCHES.items():
        if k > 0: s += tr('M'+'L'.join(f'{mix(min(a, bord(b)), a, k):.1f} {b:.1f}' for a, b in B), INK, float(z[j].get('stroke-width')))
    for j in FEUILLES:
        if z[j].tag == 'g' and k > 0:
            T = z[j].get('transform'); a, b = map(float, T[T.index('(')+1:T.index(')')].split()[:2]); q = smoother(7.22+.10*(j % 5)/4, 8.20+.10*(j % 5)/4, t)
            z[j].set('transform', f'translate({mix(min(a, bord(b)), a, q):.1f} {b:.1f})'+T[T.index(')')+1:]+f' scale({.35+.65*q:.3f})'); s += S(z[j])
    s = g(avance(t, ARBRE), s)
    m = smoother(7.0, 8.30, t); haut = -50*np.logaddexp(-(fy+95.8*Zn)/50, -1230/50); Y = haut+(BERGE[:, 1]-haut)*m; bas = min(1400, fy+110*Zn)
    r = p(poly(np.r_[np.c_[BERGE[:, 0], Y], [(1120, bas), (-40, bas)]]), INK)
    for j in range(418, 456):
        a = z[j].get('d')[1:].split('q')[0].split(); x, y0 = float(a[0]), float(a[1]); k = smoother(7.35, 8.30, t)
        if k > .01: r += g(f'translate({x} {np.interp(x, BERGE[:, 0], Y)+y0-np.interp(x, BERGE[:, 0], BERGE[:, 1]):.1f}) scale({k:.3f}) translate({-x} {-y0})', S(z[j]))
    return s+g(avance(t, RIVE), r)


def oiseaux4(t):
    """Ils traversent le ciel en planant et ralentissent, sans à-coup à la coupe."""
    k = max(0, 1-(t-7.3)/2.6)**2.4 if t > 7.3 else 1
    return g(f'translate({-1000*k:.1f} {110*k:.1f})', vol(t, VOLEE, 8.4)) if t > 7.3 else ''


def plan34(t):
    """On passe entre les barreaux et on arrive à cette ville qu'on voyait au loin."""
    from ombre import scene
    return scene(t) + oiseaux4(t)


def smoother(a, b, t):
    f = max(0., min(1., (t-a)/(b-a))); return f**3*(f*(6*f-15)+10)


SOL4, FEUILLES, OISEAUX = range(4, 456), range(460, 532), range(456, 460)
def plan45(t):
    z4 = net(arbre(4)); z = list(z4[1])
    u = v = rampe(10.90, 11.74, t)                           # un seul rythme : la ville et l'arbre partent, les toits arrivent
    # en avançant encore un peu, chaque flèche se place dans l'axe d'une cheminée (166 et 938) : elle y descend tout droit
    m = rampe(10.45, 11.12, t); kv = float(avance(t, VILLE).split('scale(')[1].split(')')[0]); xg, xd = 650+(204.25-650)*kv, 650+(845.15-650)*kv
    q = mix(1, (938-166)/(xd-xg), m); axe = f'translate({mix(xg, 166, m):.2f} 705) scale({q:.5f}) translate({-xg:.2f} -705)'
    for j in range(211, 430):
        if z[j].tag == 'path' and len(z[j].get('d', '')) > 140 and j > 230: mv(z[j], f'translate({13*math.sin(2.2*t+j*.34):.1f} 0)')
    for j in FEUILLES:
        if z[j].tag == 'g': z[j].set('transform', z[j].get('transform')+f' rotate({3.5*math.sin(1.7*t+j*.6):.2f})')
    s = S(z[0]) + S(z[1]) + p('M-10 -10H1100V1400H-10Z', SABLE, op=u)
    # le soleil ne quitte pas l'image : il glisse, grandit et rougit
    c = rampe(10.55, 11.5, t); cx, cy, r = mix(719, 743, u), mix(404, 307, u), mix(217, 244, u)*(1+.012*math.sin(5*t)*rampe(9.4, 10.2, t))
    s += el(cx, cy, r, r, '#c9a227') + el(cx, cy, r, r, RG, op=c) + el(cx+10*(1-u), cy-4*(1-u), r, r, 'none', '#221d1f', 4, 1-u)
    if u < 1:
        s += g(f'translate(0 {1900*u**1.3:.1f}) '+axe, g(avance(t, VILLE), suite(z[4:230])) + g(avance(t, EAU), suite(z[230:417])) + g(avance(t, RIVE), suite(z[417:456]))) + g(f'translate({-640*u**1.2:.1f} {-520*u**1.2:.1f})', g(avance(t, ARBRE), suite(z[i] for i in FEUILLES)))
    s += oiseaux4(t)
    if v > 0: s += g(f'translate(0 {1400*(1-v):.1f})', toits(t))
    return s


# ------------------------------------------------------------ 5 : les toits, puis la lucarne
def toits(t, homme=True):
    z = arbre(5)
    f = ''                                                   # fumée de la cheminée
    for w, dec, op in ((17, 0, .62), (8, 1.3, .5)):
        for seg in range(5):                                 # le filet s'efface en montant
            P = [(190+dec*14+(6+46*h)*math.sin(5.2*h-2.3*t+dec)+34*h, 203-230*h) for h in np.linspace(seg/5, (seg+1)/5, 9)]
            f += tr('M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in P), CREAM, w*(1+.5*seg/5), op*(1-seg/5))
    z[84].set('fill', '#%02x%02x%02x' % tuple(int(c+d*math.sin(3.1*t)) for c, d in ((240, 6), (224, 9), (190, 13))))
    z[86].set('d', f'M379 642L{443+16*math.sin(1.6*t):.1f} 642L{410+18*math.sin(1.6*t-.6):.1f} 917H379Z')
    if homme: mv(z[87], f'rotate({1.6*math.sin(1.3*t):.2f} 465 918)')
    else: z[87].set('opacity', '0')
    return f + suite(z[5:])


def plan5(t):
    fond = p('M-10 -10H1100V1400H-10Z', SABLE) + el(743, 307, 244, 244, RG) + vol(t, VOLEE, 8.4)
    k = rampe(14.50, 15.34, t)**1.35
    if k == 0: return fond + toits(t)
    # on entre par le carreau où il se tient : la façade grossit plus vite que lui et sort de l'image ; derrière la vitre, sa chambre est déjà là
    e = 3.4**k; E = 8.8**k; X, Y = mix(462, 600, k), mix(820, 560, k); T = f'translate({mix(456, 560, k):.2f} {mix(807, 680, k):.2f}) scale({E:.4f}) translate(-456 -807)'
    c = (silhouettes()[0]-[462, 820])*e+[X, Y]; bas = c[:, 1].max(); pied = c[c[:, 1] > bas-30*e]
    corps = p(poly(c), INK) + p(f'M{pied[:, 0].min():.1f} {bas-4*e:.1f}H{pied[:, 0].max():.1f}V1500H{pied[:, 0].min():.1f}Z', INK)
    z = arbre(5); x = mix(340, 860, rampe(14.62, 15.14, t))
    vitre = clip(f'M{x} 600H1200V960H{x-110}Z', suite(z[84:87]) + suite(z[93:]))          # le reflet du jour glisse hors du verre
    dedans = f'<clipPath id="baie5"><path transform="{T}" d="M379 640H701V918H379Z"/></clipPath><g clip-path="url(#baie5)">{mur(15.30)}{g(T, vitre)}{corps}{etabli(t)}</g>'
    return g(T, fond+toits(t, False)) + dedans + g(T, suite(z[88:90]))


def etabli(t, w=0.):
    """La table du 06 ; elle monte pendant qu'on entre."""
    tab = suite(arbre(6)[4:48]) + p(f'M232 1112L471 {PLI(471):.1f}L812 {PLI(812):.1f}L424 1128Z', INK, op=.93*rampe(15.80, 16.0, t))
    return g(f'translate(0 {700*w**1.5+520*(1-sort(14.92, 15.34, t)):.1f})', tab)


# ------------------------------------------------------------ 6 et 7 : un seul mur, trois ombres
def mur(t):
    z6, z7 = arbre(6), net(arbre(7)); w = rampe(16.86, 17.50, t)
    s = suite(z6[0:2]) + g('', S(z7[1]), w)
    l = lambda a, b: mix(a, b, w)
    s += p(f'M-30 -30H1140V{l(-52, 240):.0f}L-30 {l(599, 848):.0f}Z', INK, op=l(.81, .74)) + p(f'M-30 -30H1140V{l(-34, 240):.0f}L-30 {l(668, 860):.0f}Z', INK, op=.26*(1-w))
    return s


def plan67(t):
    s = mur(t); z6 = arbre(6); z7 = net(arbre(7)); et, roi, homme = silhouettes()[:3]
    et = (et-[462, 820])*3.4+[600, 560]
    w = rampe(16.86, 17.50, t); a = rampe(15.32, 15.86, t); b = rampe(16.90, 17.52, t)
    table = 700*w**1.5
    pion = sort(15.46, 16.02, t)
    s += etabli(t, w) if w < 1 else ''
    et[:, 1] = np.minimum(np.where(et[:, 1] > et[:, 1].max()-40, PLI(et[:, 0]), et[:, 1]), PLI(et[:, 0]))
    c = mix(mix(et, roi, a), homme, b)
    h = np.clip(mix(PLI(c[:, 0]), 1372, b)-c[:, 1], 0, None); c = c + np.c_[h*.016*math.sin(1.8*t), 0*h]
    s += p(poly(c), INK, op=.93)
    if w < 1 and t > 15.44: s += g(f'translate({-520*(1-pion):.1f} {130*(1-pion)+table+(12*math.exp(-max(0, t-16.02)*9)*math.sin((t-16.02)*40) if t > 16.02 else 0):.1f})', S(z6[50]))
    if t > 20.0: s += clip(f'M-20 0H{1130*rampe(20.02, 20.50, t):.0f}V1400H-20Z', p(poly(BANDE), RG))
    if t > 18.30:                                           # « Napoléon » : le bicorne tombe
        u = max(0, t-18.72); y = -900*(1-min(1, (t-18.30)/.42)**2) - 12*abs(math.sin(u*13))*math.exp(-u*9)
        dx = (1372-CY7)*.016*math.sin(1.8*t)
        s += g(f'translate({CX7+dx:.1f} {CY7+y:.1f}) rotate({INC7+11*(1-rampe(18.30, 18.74, t))+2.2*math.exp(-u*8)*math.sin(u*26):.2f})', bicorne())
    return s


# ------------------------------------------------------------ 7 → 8 : le mur était une fenêtre parmi d'autres
VITRES = (102, 76, 60, 118, 126, 110, 68, 52)               # ordre d'extinction
def lampes(z, t):
    for i, j in enumerate(VITRES):
        k = 1-rampe(22.02+.075*i, 22.10+.075*i, t); a, b = (0xdc, 0xbd, 0x72), (0x38, 0x2b, 0x2b)
        z[j].set('fill', '#%02x%02x%02x' % tuple(round(mix(b[c], a[c], k)) for c in range(3)))
    z[131].set('opacity', f'{mix(.22, .76, rampe(22.0, 22.66, t)):.3f}')


def plan78(t):
    """La caméra recule : toutes les fenêtres sont allumées. Il en choisit une ; les autres s'éteignent."""
    z = arbre(8); lampes(z, t); k = rampe(20.92, 21.98, t); m = rampe(21.16, 21.86, t); n = rampe(21.70, 22.02, t)
    e = math.exp(math.log(3.)*(1-k)); P = (mix(540, 532, k), mix(680, 636, k))
    monde = lambda q: (np.asarray(q, float)-[540, 680])/3+[532, 636]
    _, _, _, chapeau, vieille = silhouettes()
    c = mix(monde(chapeau), vieille, m)
    b = mix(monde(BANDE), np.array([(417, 724), (513, 691), (537, 728), (439, 764)], float), m)
    vitre = 'M325 401h414v470h-414Z'
    s = suite(z[:86]) + g('', clip(vitre, g(f'translate(532 636) scale({mix(1/3, .394, rampe(20.92, 21.2, t)):.4f}) translate(-540 -680)', mur(20.9))), 1-rampe(21.3, 21.9, t))
    s += clip(vitre, p(poly(c), INK, op=mix(.93, 1, m)) + p(poly(b), RG)) + g('', suite(z[86:95]), n)
    s += g('', suite(z[95:97]), rampe(20.95, 21.45, t)) + suite(z[97:])
    if m < .35: s += clip(vitre, g('', g(f'translate({532+(CX7-540)/3:.2f} {636+(CY7-680)/3:.2f}) rotate({INC7}) scale(.33333)', bicorne()), 1-m/.35))
    return g(f'translate({P[0]:.2f} {P[1]:.2f}) scale({e:.4f}) translate(-532 -636)', s)


def plan8(t):
    z = arbre(8); lampes(z, t)
    for i in (86, 87): mv(z[i], f'rotate({1.7*math.sin(3.4*(t-22.2))*rampe(22.2, 22.8, t):.2f} 470 875)')
    for i in range(89, 95): mv(z[i], f'rotate({3*math.sin(2.2*(t-22.2)):.2f} 644 816)')
    z[85].set('opacity', f'{1-.09*rampe(22.7, 23, t)*(.5+.5*math.sin(9*t)*math.sin(4.1*t)):.3f}')
    return suite(z[:131]) + suite(z[131:])


def dessin(t):
    if t < 6.74: return D.plan3(t)
    if t < 8.38: return plan34(t)
    if t < 11.90: return plan45(t)
    if t < 15.30: return plan5(t)
    if t < 20.92: return plan67(t)
    if t < 22.2: return plan78(t)
    if t < 23.45: return plan8(t)
    from rue import rue
    return rue(t)                                            # le recul du 09 commence sur « qu'il juge inutile »


def image(i):
    t = i/FPS
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{Q.riso.defs(3)}{A.TRAMES}{dessin(t)}</svg>'
    im = np.asarray(Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=svg, width=W, height=H))).convert('RGB'))
    Image.fromarray(matiere(im, i//3 % 3)).save(OUT/f'{i:04}.jpg', quality=96)


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    a, b = map(float, sys.argv[1:3]) if len(sys.argv) > 2 else (DEBUT, FIN)
    ids = [round(float(x)*FPS) for x in sys.argv[3:]] or list(range(math.ceil(a*FPS), math.ceil(b*FPS)))
    with cf.ProcessPoolExecutor(2) as ex: list(ex.map(image, ids, chunksize=4))
