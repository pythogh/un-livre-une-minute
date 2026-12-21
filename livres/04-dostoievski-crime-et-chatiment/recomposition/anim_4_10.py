"""Livre 4 · plans 4 à 10 animés avec leurs raccords, calés sur la voix (suite de anim_1_3.py).
PYTHONPATH=outils python3 livres/04-dostoievski-crime-et-chatiment/recomposition/anim_4_10.py [début fin]"""
import copy, io, math, re, sys, concurrent.futures as cf
from functools import lru_cache
from pathlib import Path
import numpy as np, resvg_py
from PIL import Image
from svgelements import Path as SP
from shapely.geometry import Polygon
from shapely.ops import unary_union
import mouvements as M
import planches as Q, affiches as A, anim_1_3 as D
from affiches import L, p, tr, el, g, clip, poly, lissage, HOMME, LAME, INK, OCRE, SABLE, CREAM, NOIX, ROUGE, ET, _c
from anim_1_3 import rampe, sort, S, mv, FPS, W, H
from matiere import matiere
from personnages import bicorne, BUSTE, CORPS

DEBUT, FIN = 6.40, 28.24
OUT = Path('out/anim-4-10')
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


CX7, CY7 = 497, 782
PLI = lambda x: 1021-272/1100*x                            # l'arête entre la table et le mur
@lru_cache(None)
def silhouettes():
    e = arbre(5)[87][0].get('d'); roi = arbre(6)[48]
    r = contour(unary_union([polygone(x.get('d')) for x in roi if x.get('d') and x.get('fill') != 'none']))
    # le pied de l'ombre suit exactement le pli du mur
    X = 640+.83*r[:, 0]-.06*r[:, 1]; r = np.c_[X, PLI(640+.83*r[:, 0])+.83*r[:, 1]+2]
    b = Polygon(lissage(BUSTE)).buffer(0).intersection(Polygon([(-50, 0), (1130, 0), (1130, 1372), (-50, 1372)]))
    h = Polygon([(x+CX7, y+CY7) for x, y in lissage(CORPS)]).buffer(0)
    z = arbre(8)[86]; f = unary_union([polygone(z[0].get('d')), Polygon([(475+34*math.cos(i/20*math.pi), 644+32*math.sin(i/20*math.pi)) for i in range(40)])])
    return contour(polygone(e, 'translate(-22 0)')), r, contour(b), contour(unary_union([b, h])), contour(f)-[49, 0]


# ------------------------------------------------------------ 3 → 4 : on passe la porte
def plan34(t):
    """La porte finit de s'ouvrir : dehors, c'est Saint-Pétersbourg. La caméra franchit le seuil."""
    s, q = D.couloir(t, True, True); u = rampe(6.74, 8.52, t); z = arbre(3)
    E = q*math.exp(math.log(9.4/1.2)*u); cx, cy = mix(566-26*q, 540, u), mix(860-111*q, 680, u)
    cam = f'translate({cx:.2f} {cy:.2f}) scale({E:.4f}) translate(-540 -749)'
    porte = 'M467 609H614V889H467Z'
    c = math.exp(math.log(.46)*(1-u)); X, Y = mix(cx+22*E*(1-u), 560, u), mix(cy, 480, u)
    o = g(cam, s)
    k = rampe(6.62, 7.02, t)
    if k > 0:
        x0, y0, x1, y1 = cx+(467-540)*E, cy+(609-749)*E, cx+(614-540)*E, cy+(889-749)*E
        c = max(c, min(1, 1.05*(y1-y0)/1360))                # la ville remplit toujours l'ouverture
        X = min(max(X, x1-530*c), x0+560*c) if x1-x0 < 1090*c else X; Y = min(max(Y, y1-910*c), y0+480*c) if y1-y0 < 1385*c else Y
        ville = p('M-10 -10H1100V1400H-10Z', '#f6f0e4') + g(f'translate({X:.2f} {Y:.2f}) scale({c:.4f}) translate(-560 -480)', plan45(t))
        o += g('', clip(f'M{x0:.1f} {y0:.1f}H{x1:.1f}V{y1:.1f}H{x0:.1f}Z', ville), k)
    f = 1-.86*rampe(6.55, 7.35, t)                           # le battant s'efface contre le mur
    o += g(cam, g(f'translate(467 0) scale({f:.3f} 1) translate(-467 0)', S(z[68])+S(z[69])))
    return o


SOL4, FEUILLES, OISEAUX = range(4, 456), range(460, 532), range(456, 460)
def plan45(t):
    z4 = net(arbre(4)); z = list(z4[1])
    u = rampe(10.92, 11.72, t); v = sort(11.02, 11.86, t)
    for j in range(211, 430):
        if z[j].tag == 'path' and len(z[j].get('d', '')) > 140 and j > 230: mv(z[j], f'translate({13*math.sin(2.2*t+j*.34):.1f} 0)')
    for j in FEUILLES:
        if z[j].tag == 'g': z[j].set('transform', z[j].get('transform')+f' rotate({3.5*math.sin(1.7*t+j*.6):.2f})')
    s = S(z[0]) + S(z[1]) + p('M-10 -10H1100V1400H-10Z', SABLE, op=u)
    # le soleil ne quitte pas l'image : il glisse, grandit et rougit
    c = rampe(10.55, 11.5, t); cx, cy, r = mix(719, 743, u), mix(404, 307, u), mix(217, 244, u)*(1+.012*math.sin(5*t)*rampe(9.4, 10.2, t))
    s += el(cx, cy, r, r, '#c9a227') + el(cx, cy, r, r, RG, op=c) + el(cx+10*(1-u), cy-4*(1-u), r, r, 'none', '#221d1f', 4, 1-u)
    if u < 1:
        s += g(f'translate(0 {1900*u**1.3:.1f})', suite(z[i] for i in SOL4)) + g(f'translate({-640*u**1.2:.1f} {-520*u**1.2:.1f})', suite(z[i] for i in FEUILLES))
    s += vol(t, VOLEE, 8.4)
    if v > 0: s += g(f'translate(0 {1250*(1-v):.1f})', toits(t))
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
    e = mix(1, 3.4, k); T = f'translate({mix(462, 600, k):.2f} {mix(820, 560, k):.2f}) scale({e:.4f}) translate(-462 -820)'
    c = silhouettes()[0]; c = (c-[462, 820])*e+[mix(462, 600, k), mix(820, 560, k)]
    s = g(T, fond+toits(t, False)) + g('', mur(15.30, False), rampe(14.98, 15.30, t))
    return s + p(poly(c), INK)


# ------------------------------------------------------------ 6 et 7 : un seul mur, trois ombres
def mur(t, bar=True):
    z6, z7 = arbre(6), net(arbre(7)); w = rampe(16.86, 17.50, t)
    s = suite(z6[0:2]) + g('', S(z7[1]), w)
    l = lambda a, b: mix(a, b, w)
    s += p(f'M-30 -30H1140V{l(-52, 240):.0f}L-30 {l(599, 848):.0f}Z', INK, op=l(.81, .74)) + p(f'M-30 -30H1140V{l(-34, 240):.0f}L-30 {l(668, 860):.0f}Z', INK, op=.26*(1-w))
    if bar and t > 19.9:
        x = 1130*rampe(20.02, 20.50, t); s += clip(f'M-20 0H{x:.0f}V1400H-20Z', S(z7[4]))
    return s


def plan67(t):
    s = mur(t); z6 = arbre(6); z7 = net(arbre(7)); et, roi, homme = silhouettes()[:3]
    et = (et-[462, 820])*3.4+[600, 560]
    w = rampe(16.86, 17.50, t); a = rampe(15.32, 15.86, t); b = rampe(16.90, 17.52, t)
    table = 700*w**1.5
    pion = sort(15.46, 16.02, t)
    tab = suite(z6[4:48]) + p(f'M232 1112L471 {PLI(471):.1f}L812 {PLI(812):.1f}L424 1128Z', INK, op=.93*rampe(15.80, 16.0, t))
    s += g(f'translate(0 {table+520*(1-sort(15.18, 15.62, t)):.1f})', tab) if w < 1 else ''
    c = mix(mix(et, roi, a), homme, b)
    h = np.clip(mix(PLI(c[:, 0]), 1372, b)-c[:, 1], 0, None); c = c + np.c_[h*.016*math.sin(1.8*t), 0*h]
    s += p(poly(c), INK, op=.93)
    if w < 1 and t > 15.44: s += g(f'translate({-520*(1-pion):.1f} {130*(1-pion)+table+(12*math.exp(-max(0, t-16.02)*9)*math.sin((t-16.02)*40) if t > 16.02 else 0):.1f})', S(z6[50]))
    if t > 18.30:                                           # « Napoléon » : le bicorne tombe
        u = max(0, t-18.72); y = -900*(1-min(1, (t-18.30)/.42)**2) - 30*abs(math.sin(u*15))*math.exp(-u*8)*(t > 18.72)
        dx = 1372*0+(1372-CY7)*.016*math.sin(1.8*t)
        s += g(f'translate({CX7+dx:.1f} {CY7+y:.1f}) rotate({-17*(1-rampe(18.30, 18.72, t)):.2f})', bicorne())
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
    b = mix(monde([(-10, 943), (1100, 741), (1100, 809), (-10, 1007)]), np.array([(417, 724), (513, 691), (537, 728), (439, 764)], float), m)
    vitre = 'M325 401h414v470h-414Z'
    s = suite(z[:86]) + g('', clip(vitre, g(f'translate(532 636) scale({mix(1/3, .394, rampe(20.92, 21.2, t)):.4f}) translate(-540 -680)', mur(20.9, False))), 1-rampe(21.3, 21.9, t))
    s += clip(vitre, p(poly(c), INK, op=mix(.93, 1, m)) + p(poly(b), RG)) + g('', suite(z[86:95]), n)
    s += g('', suite(z[95:97]), rampe(20.95, 21.45, t)) + suite(z[97:])
    if m < .35: s += clip(vitre, g('', g(f'translate({532+(CX7-540)/3:.2f} {636+(CY7-680)/3:.2f}) scale(.33333)', bicorne()), 1-m/.35))
    return g(f'translate({P[0]:.2f} {P[1]:.2f}) scale({e:.4f}) translate(-532 -636)', s)


def plan8(t):
    z = arbre(8); lampes(z, t)
    for i in (86, 87): mv(z[i], f'rotate({1.7*math.sin(3.4*(t-22.2))*rampe(22.2, 22.8, t):.2f} 470 875)')
    for i in range(89, 95): mv(z[i], f'rotate({3*math.sin(2.2*(t-22.2)):.2f} 644 816)')
    z[85].set('opacity', f'{1-.09*rampe(22.7, 23, t)*(.5+.5*math.sin(9*t)*math.sin(4.1*t)):.3f}')
    return suite(z[:131]) + p('M325 401h414v470h-414Z', INK, op=.55*rampe(23.62, 24.15, t)) + suite(z[131:])


# ------------------------------------------------------------ 9 : son ombre devient la hache
XH, YH, CX, CY = 640, 846, 262, 1016
@lru_cache(None)
def place():
    s = L(9, range(0, 188)) + p('M0 802H1100V1400H0Z', OCRE); ys = [802, 822, 846, 876, 914, 962, 1022, 1096, 1186, 1294, 1420]
    for i, (a, b) in enumerate(zip(ys, ys[1:])):
        s += tr(f'M-10 {a}H1100', INK, 1.6+i*.38, .75)
        for k in range(-14, 15):
            f = lambda y: 640+(k+(i % 2)*.5)*118*(y-690)/170
            if -60 < f(a) < 1140: s += tr(f'M{f(a):.0f} {a}L{f(b):.0f} {b}', INK, 1.6+i*.38, .75)
    return s


def plan9(t):
    m = rampe(24.75, 25.85, t); dx = 330*(1-m); marche = (1-m)*(m > 0)
    a = math.atan2(XH-CX, CY-YH); ux, uy = math.sin(a), -math.cos(a); nx, ny = -uy, ux; DL = math.hypot(XH-CX, CY-YH)
    d = mix(150, DL+52, rampe(26.10, 27.22, t)); q = lambda r, w: (XH+dx-ux*r+nx*w, YH-uy*r+ny*w)
    l = 13+27*d/(DL+52)
    f = max(0, t-27.24); b = 0 if f <= 0 else 1-math.exp(-f*17)*math.cos(f*21)
    # d'abord une ombre d'homme, avec sa tête ; sur « cela », la tête devient le fer
    s = place() + p(poly([q(d, -l), q(d-l*.9, -l*1.15), q(0, -13), q(0, 13), q(d-l*.9, l*1.15), q(d, l)]), INK)
    if b < .6:
        hx, hy = q(d+l*1.05, 0); s += el(hx, hy, l*.80, l*.80, INK) + p(poly([q(d-2, -l*.35), q(d-2, l*.35), q(d+l*.6, l*.35), q(d+l*.6, -l*.35)]), INK)
    if b: s += g(f'translate({CX} {CY}) rotate({math.degrees(a):.2f}) scale({1.24*b:.3f} {1.24*min(1, .55+.45*b):.3f})', p('M-104 -72L40 -74Q139 -74 214 -153Q277 -8 218 133Q124 68 40 67L-104 64Z', INK))
    s += p('M-10 -10H560L-10 980Z', INK, op=.80) + vol(t, [(600, 190, .62), (690, 132, .5), (742, 214, .44)], 24.6, 34)
    pas = 5*abs(math.sin(t*9.5))*(marche > .02)
    return s + g(f'translate({XH+dx:.1f} {YH-pas:.1f}) rotate({2.5*math.sin(t*9.5)*(marche > .02):.2f})', p(poly([(u*118, -v*118) for u, v in lissage(HOMME)]), INK, INK, 1))


def plan89(t):
    """L'ombre de la façade balaie l'écran et se pose sur la place."""
    o = 1420*(1-rampe(24.26, 25.0, t)); reg = f'M-900 -10H{560+o:.0f}L{-252+o:.0f} 1400H-900Z'
    s = plan9(t) + clip(reg, g('', plan8(t) + p('M-10 -10H1100V1400H-10Z', INK, op=rampe(24.22, 24.62, t)), 1-rampe(24.72, 25.0, t)))
    return s


# ------------------------------------------------------------ 10 : tchak
T10 = 27.72
def plan10(t):
    u = t-T10; k = min(1, u/.10); k = k*k
    fond = suite(arbre(10)[0:9]); z = arbre(10)
    x, y, a, e = mix(CX, 205, k), mix(CY, 798, k), mix(57.4, 69, k), mix(1.24, 1, k)
    v = max(0, u-.10); vib = 3.2*math.exp(-v*9)*math.sin(v*62)*(u > .1)
    axe = g(f'rotate({vib:.2f} 575 610) translate({x:.1f} {y:.1f}) rotate({a:.2f}) scale({e:.3f})', Q.HACHE)
    s = fond + p('M-10 -10H1100V1400H-10Z', ROUGE, op=.85*(1-rampe(.06, .20, u)))
    s += (g(f'translate(0 0)', S(z[9])) if k == 1 else '') + axe + suite(z[11:15])
    if .09 < u < .30:                                       # éclats du choc, aux deux crochets
        r = (u-.09)*420
        for cx, cy in ((359, 700), (791, 540)):
            for i in range(9):
                b = i*.698+.3; s += tr(f'M{cx+math.cos(b)*(58+r*.7):.0f} {cy+math.sin(b)*(58+r*.7):.0f}L{cx+math.cos(b)*(92+r):.0f} {cy+math.sin(b)*(92+r):.0f}', CREAM, 9*(1-(u-.09)/.21)+1)
    c = 15*math.exp(-v*13)*math.sin(v*70)*(u > .1)
    return g(f'translate({c:.1f} {-c*.6:.1f}) translate(540 680) scale(1.03) translate(-540 -680)', s)


def dessin(t):
    if t < 6.60: return D.plan3(t)
    if t < 8.52: return plan34(t)
    if t < 11.90: return plan45(t)
    if t < 15.30: return plan5(t)
    if t < 20.92: return plan67(t)
    if t < 22.2: return plan78(t)
    if t < 24.24: return plan8(t)
    if t < 25.02: return plan89(t)
    if t < T10: return plan9(t)
    return plan10(t)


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
