"""Livre 7 · plans 16 à 20, d'une seule caméra (choix de l'artiste, 28 décembre 2026).
16 : du baiser au tableau. 17 : il tombe, l'œil s'ouvre, ils sont dans sa pupille ; on y plonge. 18 : c'est une image sur un mur d'écrans. 19 : l'image roule autour de Winston. 20 : on entre dans l'écran et l'homme qui regardait devient l'ombre ; loin(t) et cam20(t) sont une même avancée, ne pas les régler l'une sans l'autre.
Les petits écrans montrent les images déjà en ligne (img/) : les recalculer en dernier."""
import base64, functools, glob, io, os, re
from lot2 import *
from affiche import _f
from shapely.geometry import Polygon as Pg
from shapely.ops import unary_union
from shapely import affinity
import lot2 as L2, pilotes as PI, regard as RG
from PIL import Image
def mix_formes(A, B, k): return A*(1-k)+B*k
import mansarde as MA
RACINE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
CHUTE = 41.46                                                    # le verre se brise à 41.86, sur le bruitage du plan 17


# ------------------------------------------------------------ 16 et 17 : du baiser au tableau, du tableau à l'œil, de l'œil à eux
EX, EY = -1150+.2, 472.9                                        # le milieu de l'œil, sur le mur du plan 15
KP = .467*PI.KG15                                               # l'échelle de l'œil dans ce mur
T_PLONGE = (41.68, 43.04); ZP = 3.30/KP; ZL = .60; YSOL = 1740      # ZL : le mur vu en entier, du tableau au plancher
def bas_lit():
    """Le bas du lit, hors cadre au plan 15 : la couverture tombe, les barreaux descendent, les pieds se posent."""
    s = p(cadre(-215, 1420, 1510, 300), '#5c140a')+p(cadre(-215, 1560, 1510, 160), '#2a0a06')+''.join(tr(f'M{x-14.6:.1f} 1345L{x-24} 1556', '#5c140a', 7) for x in range(-60, 1220, 130))+''.join(tr(f'M{x} 1400V1600', '#0b0608', 13) for x in range(-60, 1200, 120))+tr('M-190 1590H1270', '#0b0608', 24)+tr('M-190 1582H1270', '#5c2a22', 5)
    return s+''.join(p(cadre(x-17, 1300, 34, 440), '#0b0608')+el(x, 1738, 30, 12, '#0b0608') for x in (-190, 1270))
def voix(t): return max([math.exp(-5*(t-x))*rampe(x-.12, x, t) for x in (40.10, 40.62, 41.14)])
def doux(a, b, t): u = _f(a, b, t); return u*u*u*(u*(6*u-15)+10)
def camera17(t):
    """Une seule caméra, d'un seul élan : elle quitte la fenêtre en s'éloignant du mur, glisse jusqu'au tableau, puis entre dans l'œil. Jamais de retour en arrière, jamais d'arrêt."""
    u = doux(37.0, 40.9, t); d = doux(*T_PLONGE, t); z = math.exp(mix(mix(0, math.log(ZL), u)+.15*_f(39.5, 41.9, t)**2, math.log(ZP), d)); y1 = mix(326, 680, d)
    return z, mix(540, EX, u), mix(680, EY+(680-y1)/z, u), d
def plancher():
    """Le bas du mur et le plancher, sous le tableau ; une malle, des livres, la lampe à pétrole."""
    r = random.Random(5); s = p(cadre(-2800, YSOL, 5000, 700), '#3f120b'); fx = -1150
    for i in range(-16, 17):
        a, b = fx+i*150, fx+(i+1)*150; k = 1.55; s += p(poly([(a, YSOL), (b, YSOL), (fx+(b-fx)*k, YSOL+620), (fx+(a-fx)*k, YSOL+620)]), r.choice(('#47150d', '#51190f', '#3f120b', '#5a1d12')))+tr(f'M{a} {YSOL}L{fx+(a-fx)*k:.0f} {YSOL+620}', '#210906', 6)
        y = r.uniform(40, 420); q = 1+.55*y/620; s += tr(f'M{fx+(a-fx)*q:.0f} {YSOL+y:.0f}H{fx+(b-fx)*q:.0f}', '#210906', 6)
    s += p(cadre(-2800, YSOL-70, 5000, 72), '#1a0705')+p(cadre(-2800, YSOL-70, 5000, 7), '#7a2a1c')
    s += p('M-2020 1840H-1540L-1500 1880H-1990Z', '#120504', op=.6)+p(cadre(-1990, 1450, 440, 400), '#2a0d08')+p(cadre(-1990, 1450, 440, 16), '#8a2a18')+tr('M-1990 1560H-1550M-1890 1466V1850M-1650 1466V1850', '#160604', 12)+p(cadre(-1794, 1536, 48, 60), '#c9a48f')
    y = 1450
    for w, h, c, o in ((300, 46, '#96230f', 0), (260, 34, '#c9a48f', 22), (280, 50, '#5c2015', 6)): y -= h; s += p(cadre(-1960+o, y, w, h), c)+p(cadre(-1960+o, y+h-6, w, 6), '#160604', op=.6)
    s += lueur(-1650, 1250, 60, 60, 330, 'gR', 1.)+p('M-1664 1450h88l-18 -30h-52Z', '#0b0405')+el(-1620, 1402, 32, 24, '#3a120c')+p('M-1639 1380C-1656 1342 -1635 1316 -1633 1282H-1607C-1605 1316 -1584 1342 -1601 1380Z', '#fbe3d6')
    return s
def chute(t):
    """L'attache lâche, net : le cadre tombe droit, de tout son poids ; il touche le plancher, le verre se brise, il bascule vers nous, face contre terre."""
    u = max(0, t-CHUTE); T = .40; H = (1812-851)/PI.KG15; h = H*min(1, u/T)**2; r = -4*min(1, u/T)**2; th = 90*min(1, max(0, u-T)/.34)**1.8; K = PI.KG15
    if th <= 0: return g(f'translate({536+0:.1f} {92+h:.2f}) rotate({r:.3f}) translate(-536 -92)', PI.gravure())
    c = C(math.radians(th)); s_ = S(math.radians(th)); yb = 92+H; L = 310; e = 1+.30*s_; hh = 532
    if c > .10: return g(f'translate(536 {yb:.2f}) rotate({r*c:.3f}) matrix(1 0 0 {c:.4f} 0 0) translate(-536 -92)', (PI.gravure()+_felures()).replace('M536 -540L330 -432M536 -540L742 -432', 'M330 -440Q536 -410 742 -440'))
    y1 = yb+hh*.36*s_; return p(poly([(536-L, yb), (536+L, yb), (536+L*e, y1), (536-L*e, y1)]), NO)+p(poly([(536-L*.92, yb+12), (536+L*.92, yb+12), (536+L*e*.93, y1-14), (536-L*e*.93, y1-14)]), '#4a2418')+tr(f'M{536-L*e:.0f} {y1:.0f}H{536+L*e:.0f}', '#39404d', 6)
@functools.lru_cache(1)
def _felures():
    """Le verre fêlé depuis le coin qui a touché : de longues lignes brisées."""
    r = random.Random(8); d = ''; x0, y0 = 300, 60
    for i in range(9):
        a = math.radians(-6-10.5*i); x, y = x0, y0; d += f'M{x} {y}'
        for k in range(5): l = r.uniform(70, 130); a2 = a+r.uniform(-.30, .30); x += l*C(a2); y += l*S(a2); d += f'L{x:.0f} {y:.0f}'
        if i % 2: d += f'M{x0+150*C(a):.0f} {y0+150*S(a):.0f}L{x0+190*C(a-.35):.0f} {y0+190*S(a-.35):.0f}'
    return clip(cadre(*PI.TROU), tr(d, PA, 3.5, op=.9))
def verre(t):
    """Le verre, au choc : des éclats qui sautent, retombent et glissent sur le plancher."""
    u = t-CHUTE-.40
    if u <= 0: return ''
    r = random.Random(4); s = ''; y0 = 92+(1812-851)/PI.KG15
    for i in range(34):
        x = r.uniform(250, 822); vx = (x-536)*r.uniform(1.0, 2.6)+r.uniform(-120, 120); vy = -r.uniform(250, 1050); G = 3400; sol = r.uniform(10, 190); q = r.uniform(12, 34)*(1.3 if i % 5 == 0 else 1); w = r.uniform(-900, 900)
        T = (-vy+math.sqrt(vy*vy+2*G*sol))/G; v = min(u, T); g_ = max(0, u-T); X = x+vx*v+vx*.10*(1-math.exp(-9*g_)); Y = y0+vy*v+.5*G*v*v; pl = 1 if u < T else .45
        s += g(f'translate({X:.1f} {Y:.1f}) scale(1 {pl}) rotate({w*v+i*40:.1f})', p(poly([(-q, q*.5), (q*.2, -q*.9), (q*.9, q*.4)]), PA if i % 3 else TC, op=.92))
    return s
def mur17(t):
    z, cx, cy, d = camera17(t); ouv = rampe(41.76, 42.08, t); der = ''; pose = lambda q: g(f'translate({PI.GRAV[0]:.1f} {PI.GRAV[1]:.1f}) scale({PI.KG15})', q)
    if t > CHUTE:                                               # la place du tableau, plus claire, et le poste qu'il cachait
        r = 206+97*rampe(0, .60, d); m = zoom(.60, 1/(KP*ZP), d); ded = g(f'translate(540 640) scale({m:.5f}) translate(-540 -680)', clip(cadre(-60, -60, 1200, 1480), fin(MA.vue(t, rampe(42.42, 42.92, t)), KP*z*m, .25)))
        o_ = oeil(.97*ouv, r, ded, t, 1, 0, 0, 1-_f(.45, .9, d)); der = p(cadre(226, -440, 620, 532), '#e7c4b0', op=.13)+lueur(284, -388, 504, 373, 330, 'gT', round(ouv, 3))+RG.poste(284, -388, .467, fin(o_, KP*z, .2), t, PI.KG15*z, 1-rampe(.55, .92, d), False)
    a = (.35*rampe(39.6, 40.3, t)+.65*voix(t))*(1-rampe(CHUTE-.05, CHUTE+.1, t)); halo = lueur(250, -416, 572, 484, 300, 'gT', round(a, 3)) if a > .01 else ''; clou = el(536, -540, 9, 9, '#c9a48f')
    sol = plancher()+(p(f'M-1477 852H-823L-560 2400H-1740Z', TC, op=round(.20*ouv, 3)) if ouv > 0 else '')
    s = L2.chambre15(t, derriere=halo+der+clou, tableau='translate(0 -9000)', dessus=sol+pose(chute(t)+verre(t)))+bas_lit()
    return g(f'translate(540 680) scale({z:.5f}) translate({-cx:.3f} {-cy:.3f})', s)+ombre_bords(round(.40*rampe(37.4, 39.6, t)*(1-d), 3))
def ombre_bords(o): return p(cadre(-300, -300, 1700, 2000), 'url(#bord16)', op=o)
MOTIFS16 = '<defs><radialGradient id="bord16" gradientUnits="userSpaceOnUse" cx="540" cy="620" r="940"><stop offset=".30" stop-color="#050304" stop-opacity="0"/><stop offset="1" stop-color="#050304" stop-opacity="1"/></radialGradient></defs>'


# ------------------------------------------------------------ 18 et 19 : le mur d'écrans
OV = 1.075                                                      # l'image déborde un peu du verre : à pleine taille, ses coins arrondis sont hors du cadre
KT = .415; TX, TY = 540-540*KT*OV, 250; YF = (TY+680*KT*(OV-1))/(1-KT); CL = 232
@functools.lru_cache(64)
def vue(n, i, y=.5):
    """Une image de l'épisode, telle que l'écran l'a vue : tout en turquoise."""
    L = sorted(glob.glob(f'{RACINE}/img/07-orwell-1984/07-orwell-1984-p{n:02}_*.webp'), key=lambda x: int(re.findall(r'_(\d+)\.', x)[0])); im = Image.open(L[max(0, min(len(L)-1, i))]).convert('RGB'); W, H = im.size; h = int(W*800/1080); y0 = int((H-h)*y)
    A = np.asarray(im.crop((0, y0, W, y0+h)).resize((500, 370), 3)).astype(float); q = (.42*A[..., 0]+.45*A[..., 1]+.13*A[..., 2])/255*1.12; T = [(0, (5, 8, 11)), (.12, (10, 31, 35)), (.26, (16, 71, 77)), (.45, (31, 127, 132)), (.62, (53, 179, 181)), (.82, (169, 220, 218)), (1, (238, 240, 234))]
    b = io.BytesIO(); Image.fromarray(np.stack([np.interp(q, [a for a, _ in T], [c[j] for _, c in T]) for j in range(3)], -1).astype('uint8')).save(b, 'JPEG', quality=90); return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
# (x, y, plan, première image, cadrage, Julia y est-elle, instant où il s'éteint)
MUR = [(16, 10, 15, 8, .35, 44.62), (832, 10, 13, 9, .60, 44.70), (288, -4, 14, 12, .55, 45.02), (560, -4, 15, 0, .35, 44.86), (16, 250, 11, 10, .55, 44.94), (832, 250, 3, 2, .75, 0), (16, 490, 4, 14, .60, 0), (832, 490, 15, 14, .35, 44.78), (16, 730, 14, 18, .35, 45.08), (832, 730, 12, 6, .50, 0)]
def ferme(im, u):
    """Un tube qu'on éteint : l'image s'écrase en une ligne, la ligne en un point."""
    if u <= 0: return im
    a = 1-rampe(0, .45, u); b = 1-rampe(.45, 1, u); y = 636; s = p('M-600 -900H1700V2300H-600Z', '#061013')
    return s+(g(f'translate(0 {y*(1-a):.1f}) scale(1 {max(a, .004):.4f})', im) if a > 0 else '')+(p(cadre(540-540*b, y-5, 1080*b, 10), PA, op=round(rampe(.2, .45, u), 3)) if b > 0 else '')
def petit(x, y, n, i0, cy, off, t, Z):
    i = 3 if n == 12 else i0+abs(int(max(0, t-42)*10) % 16-8); im = f'<image x="0" y="236" width="1080" height="800" preserveAspectRatio="none" href="{vue(n, i, cy)}"/>'; u = _f(off, off+.26, t) if off else 0
    return (lueur(x, y+8, CL, CL*.74, 40, 'gT', round(.5*(1-u), 3)) if u < 1 else '')+RG.poste(x, y+8, CL/1080, ferme(im, u), t+x*.013+y*.007, Z, 1-.75*u, False)
def homme(t):
    """L'homme du Parti, de dos, casquette : il regarde."""
    I = [(30, -352), (34, -330), (62, -316), (98, -296), (112, -240), (112, -150), (96, -120), (74, -124), (72, -60), (68, 0, 1), (12, 0, 1), (6, -110)]; b = 1+.004*S(1.7*t); tt = 2.0*S(.8*(t-42))
    c = p(poly(lissage(sym(I), 8)), '#04080b')+tr('M46 -322C84 -310 104 -286 111 -240V-160M-46 -322C-84 -310 -104 -286 -111 -240V-160', TU, 4)
    return g(f'scale(1 {b:.4f})', c+g(f'translate({tt:.2f} 0)', el(0, -368, 33, 42, '#04080b')+p('M-42 -384C-44 -424 44 -424 42 -384L54 -374H-54Z', '#04080b')+tr('M-40 -392C-36 -418 36 -418 40 -392', TU, 3)))
def salle(t, Z, image_, net):
    """Tout le mur. Z : la caméra, autour du point où l'image du grand écran et le cadre coïncident."""
    s = p(cadre(-900, -900, 2900, 3200), '#050a0d'); vu = lambda x, y, w, h: 540+Z*(x+w-540) > -20 and 540+Z*(x-540) < 1100 and YF+Z*(y+h-YF) > -20 and YF+Z*(y-YF) < 1380
    for x in (-12, 262, 802, 1076): s += p(cadre(x-10, -300, 20, 1310), '#0d1a20')+p(cadre(x-10, -300, 4, 1310), '#1b323a')
    for y in (236, 476, 716, 956): s += p(cadre(-10, y+5, 1100, 7), '#0d1a20')
    for a in MUR: s += petit(*a, t, Z) if vu(a[0]-30, a[1]-30, CL+60, 260) else ''
    s += p(cadre(-300, 1000, 1700, 10), '#1b323a')+p('M-300 1010H1400V1700H-300Z', '#071216')+p('M200 1010H880L1290 1700H-210Z', '#0f3b41', op=.75)+p('M330 1010H750L940 1700H140Z', '#1f7f84', op=.35)
    s += ''.join(tr(f'M{540+(x-540)*.62:.0f} 1010L{540+(x-540)*3.4:.0f} 1700', '#050a0d', 3) for x in range(-240, 1321, 120))+''.join(tr(f'M-300 {y}H1400', '#050a0d', 3) for y in (1040, 1086, 1152, 1246, 1380, 1560))
    oy, oh = RG.OY, RG.OH; RG.OY, RG.OH = 0, 1360
    try: grand = RG.poste(TX, TY, KT*OV, g(f'translate(540 680) scale({1/OV:.5f}) translate(-540 -680)', image_), t, Z, net, False)
    finally: RG.OY, RG.OH = oy, oh
    s += lueur(TX, TY, 1080*KT*OV, 1360*KT*OV, 130, 'gT', .8)+grand; Zh = Z**1.35
    return g(f'translate(540 {YF:.2f}) scale({Z:.5f}) translate(-540 {-YF:.2f})', s)+(g(f'translate(540 {(906+416*Zh**.55 if t > T_BAS else YF+Zh*(1322-YF)):.1f}) scale({Zh**(.55 if t > T_BAS else 1):.4f})', p('M-64 -6L64 -6L220 160H-220Z', '#020506', op=.85)+homme(t)) if (YF+Zh*(890-YF) < 1380 or t > T_BAS) and t < T_OMBRE[0] else devient_ombre(t, Z, Zh) if T_OMBRE[0] <= t < T_OMBRE[1] else '')+ombre_bords(.62*min(1, max(0, (1/KT-Z)/.8)))
def _px(M):
    """Une ombre du 20, en pixels, d'un seul contour."""
    G = []
    for Z in (PI.box(-9, -9, 9, 0), PI.box(-9, 0, 9, PI.H_)):
        I = M.intersection(Z).intersection(PI.box(-PI.W_, -4.2, PI.W_, 20))
        for h in getattr(I, 'geoms', [I]):
            if h.geom_type == 'Polygon' and h.area > .01: G.append(Pg([PI.pli(a) for a in h.segmentize(.3).exterior.coords]).buffer(.6))
    return unary_union(G)
def _par_reperes(G, R, n=500):
    """Contour de G, n points entre deux repères consécutifs : bas gauche, cou gauche, cou droit, bas droit."""
    c = np.array(max(getattr(G, 'geoms', [G]), key=lambda a: a.area).segmentize(2).exterior.coords)[:-1]
    if not Pg(c).exterior.is_ccw: c = c[::-1]
    I = [int(np.argmin(((c-np.array(r))**2).sum(1))) for r in R]; o = []
    for a, b in zip(I, I[1:]+I[:1]):
        l = c[a:b+1] if b > a else np.vstack([c[a:], c[:b+1]]); d = np.r_[0, np.cumsum(np.hypot(*np.diff(l, axis=0).T))]; q = np.linspace(0, d[-1], n, endpoint=False); o.append(np.stack([np.interp(q, d, l[:, 0]), np.interp(q, d, l[:, 1])], 1))
    return np.vstack(o)
def _par_angle(G, n=1080):
    c = np.array(G.segmentize(1).exterior.coords)[:-1]; x, y = G.centroid.x, G.centroid.y; a = np.arctan2(c[:, 1]-y, c[:, 0]-x); i = np.argsort(a); q = np.linspace(-np.pi, np.pi, n, endpoint=False); r = np.hypot(c[i, 0]-x, c[i, 1]-y); r = np.interp(q, a[i], r, period=2*np.pi); return np.stack([x+r*np.cos(q), y+r*np.sin(q)], 1)
@functools.lru_cache(1)
def FORMES():
    """L'homme de dos et la grande ombre, chacun en deux morceaux qui se répondent : corps, tête."""
    I = [(14, -340), (34, -330), (62, -316), (98, -296), (112, -240), (112, -150), (96, -120), (76, -116), (72, -60), (70, 0, 1), (90, 420, 1)]; A = Pg([q[:2] for q in lissage(sym(I), 8)]).buffer(0)
    Ta = unary_union([Pg([(33*C(a), -368+42*S(a)) for a in np.linspace(0, 6.283, 80)[:-1]]), Pg([(-42, -384), (-40, -402), (-26, -413), (0, -416), (26, -413), (40, -402), (42, -384), (54, -374), (-54, -374)]), Pg([(-14, -345), (14, -345), (16, -318), (-16, -318)])])
    Tb = _px(unary_union([PI.silhouette_party(0., 0., 0.).intersection(PI.box(.2, 3.97, 3.4, 9)), PI.box(1.15, 3.6, 2.65, 3.98)]))
    M = PI.silhouette_party(0., 0., 0.).difference(PI.box(.2, 3.98, 3.4, 9)); B = _px(M); m = B.bounds; V = PI.V3
    return _par_reperes(A, [(-90, 420), (-14, -340), (14, -340), (90, 420)]), _par_angle(Ta), _par_reperes(B, [(m[0], m[3]) if 0 else PI.pli((-.9, -4.2)), V(.75, 3.98, PI.ZB), V(2.95, 3.98, PI.ZB), (m[2], m[3])]), _par_angle(Tb)
T_ROULE, T_OMBRE = (45.10, 45.46), (45.70, 46.90)
T_BAS, T_ENTRE = 44.42, 46.95                                   # le bout du recul ; l'instant où l'écran a quitté le cadre
def _hermite(a, b, pa, pb, va, vb, t): h = b-a; u = (t-a)/h; return pa*(2*u**3-3*u*u+1)+va*h*(u**3-2*u*u+u)+pb*(3*u*u-2*u**3)+vb*h*(u**3-u*u)
def loin(t):
    """La taille du grand écran, en logarithme : 0, il emplit l'image. On recule, puis on avance sans plus s'arrêter."""
    if t < T_BAS: return math.log(KT)*rampe(T_PLONGE[1], T_BAS, t)
    return _hermite(T_BAS, T_ENTRE, math.log(KT), 0, 0, .50, t)
def _w20():
    """La même avancée, vue par la salle : une courbe d'un seul trait, du grand écran jusqu'à la main levée."""
    from scipy.interpolate import CubicSpline
    k = PI.FO/8.2*1.76/400; l0 = math.log(MA.LUI18[2]/k); a = T_ROULE[0]; v = (loin(a+.01)-loin(a-.01))/.02; x0 = PI.V3(-2., 0, 8.2)[0]-(MA.LUI18[0]-540)/math.exp(l0)
    return lambda t: _hermite(a, 49.95, l0+loin(a), math.log(1.355), v, 0, t), l0, CubicSpline([a, 47.35, 49.95], [x0, 472, 300], bc_type=((1, 0.), (1, 0.)))
W20, L0, X20 = _w20()
def cam20(t):
    """Échelle et centre de la salle du 20, plein cadre ; de 45.10 à 49.95."""
    X, Y = PI.V3(-2., 0, 8.2); w = math.exp(W20(t)); s0 = math.exp(L0); h = _f(T_ROULE[0], 49.4, t); h = h*h*h*(h*(6*h-15)+10)
    return w, float(X20(t)), mix(Y-(MA.LUI18[1]-YF)/s0-(YF-680)/w, 640, h)
def plein20(t, q): w, cx, cy = cam20(t); return g(f'translate(540 680) scale({w:.5f}) translate({-cx:.3f} {-cy:.3f})', q)
def contenu20(t):
    """Où poser la salle dans l'écran pour que, dans l'image finale, elle suive cam20."""
    X, Y = PI.V3(-2., 0, 8.2); w, cx, cy = cam20(t); e = math.exp(loin(t)); return w/e, 540+w*(X-cx)/e, YF+(680+w*(Y-cy)-YF)/e, X, Y
def dans20(t, q): s, x, y, X, Y = contenu20(t); return g(f'translate({x:.3f} {y:.3f}) scale({s:.5f}) translate({-X:.3f} {-Y:.3f})', q)
def lunettes(o):
    """Ses verres s'allument : une ligne, puis la vitre."""
    if o <= 0: return ''
    V = PI.V3; c = 4.6; s = ''.join(p(poly(lissage([V(x+u, c+(y-c)*o, PI.ZB) for u, y in ((0, 4.42), (0, 4.82), (.1, 4.9), (.5, 4.9), (.58, 4.8), (.54, 4.44), (.42, 4.32), (.12, 4.32))], 6)), TU) for x in (1.36, 2.12))
    return s+tr('M%.0f %.0fL%.0f %.0f' % (*V(1.92, 4.78, PI.ZB), *V(2.14, 4.78, PI.ZB)), TU, 6)
def devient_ombre(t, Z, Zh):
    """L'homme qui les regardait est celui qui l'interroge : sa silhouette s'étale, passe dans l'écran et devient l'ombre du 20, d'un seul contour."""
    k = _f(*T_OMBRE, t); e = k*k*k*(k*(6*k-15)+10); z = Z*KT; s, x, y, X, Y = contenu20(t); A, Ta, B, Tb = FORMES(); q = _f(T_OMBRE[0], 46.9, t); Zq = Zh**.55; h0 = 906
    a_ = lambda c: c*Zq+[540, h0+416*Zq]                        # lui : il ne descend pas quand on avance, il grandit
    def b_(c): c = (c-[X, Y])*s+[x, y]; return np.stack([540+z*(c[:, 0]-540), YF+z*(c[:, 1]-YF)], 1)
    G = unary_union([Pg(mix_formes(a_(A), b_(B), e)).buffer(0), Pg(mix_formes(a_(Ta), b_(Tb), e)).buffer(0)]); j_ = 1-rampe(0, .30, k); G = G.difference(Pg([(540+Zq*x, h0+Zq*(416+y)) for x, y in ((0, -112), (12*j_, 0), (22*j_, 460), (-22*j_, 460), (-12*j_, 0))]).buffer(0)) if j_ > 0 else G; d = ''.join(poly(list(h.exterior.coords)[:-1]) for h in getattr(G, 'geoms', [G]))
    ecran = lambda q: g(f'translate(540 {YF:.2f}) scale({z:.5f}) translate(-540 {-YF:.2f})', dans20(t, q)); n = 1-rampe(.45, 1, k)
    return clip(d, ecran(PI.plan20(t, noir=True))+(p(cadre(-600, -600, 2300, 2600), '#04080b', op=round(n, 3)) if n > 0 else ''))+g(f'translate(540 {h0+416*Zq:.1f}) scale({Zq:.4f})', p('M-64 -6L64 -6L220 160H-220Z', '#020506', op=.85)+homme(t), round(1-rampe(0, .28, k), 3))+ecran(lunettes(rampe(46.70, 46.90, t)))
def scene(t, suite):
    """De 38.4 à 47 ; suite(t) : la salle du 20."""
    if t < T_PLONGE[1]: return mur17(t)
    l = loin(min(t, T_ENTRE)); Z = math.exp(l)/KT; net = rampe(0, .5, _f(T_PLONGE[1], T_BAS, t)) if t < T_BAS else 1-rampe(math.log(.62), math.log(.95), l)
    if t >= T_ENTRE: return plein20(t, suite(t))
    k_ = _f(*T_ROULE, t); im = MA.vue(t) if k_ < 1 else ''
    if k_ > 0:                                                  # l'image roule, comme sur un vieux poste : la salle descend, Winston ne bouge pas
        ap = dans20(t, PI.plan20(t, 0, 0, monte=12.) if t < T_OMBRE[1] else suite(t)); y = -60+1480*k_
        im = ap if k_ >= 1 else im+clip(cadre(-60, -80, 1200, y+80), ap)+p(cadre(-60, y-26, 1200, 26), '#061013')+p(cadre(-60, y, 1200, 9), PA)
    return salle(t, Z, im, net)
