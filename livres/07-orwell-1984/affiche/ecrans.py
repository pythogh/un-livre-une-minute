"""Livre 7 · plans 16 à 19 : la chambre louée tout entière, puis le mur d'écrans du Parti (choix de l'artiste, 28 décembre 2026).
15 → 16 : la fenêtre, la lampe et le lit du plan 15 ne bougent pas, on recule et la chambre apparaît autour. 17 : la gravure tombe, la lumière de l'écran coupe la pièce en deux.
18 : on recule encore, la chambre n'est qu'une image dans une salle de surveillance ; autour, tous leurs moments. 19 : les écrans où est Julia s'éteignent ; le grand devient la salle carrelée du 20, on y entre.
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
RACINE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
F_, X0C, YC, HY, ZB = 930, -.42, 2.35, 470, 7.0
KF, AXF, AYF = .316, 691, 434                                   # le plan 15, posé tel quel sur le mur du fond
XL, XR, HT = -3.05, 4.2, 3.25; GX = -.805; KG = .375
def P(x, y, z): return 540+F_*(x-X0C)/z, HY-F_*(y-YC)/z
def Po(L, c, **k): return p(poly([P(*q) for q in L]), c, **k)
def Li(A, B, c, w, **k): a, b = P(*A), P(*B); return tr(f'M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}', c, w, **k)
gx, gy = P(GX, 2.16, ZB); TG = f'translate({gx-536*KG:.1f} {gy+202*KG:.1f}) scale({KG})'
T15 = f'translate({AXF-300*KF:.2f} {AYF-236*KF:.2f}) scale({KF})'
CHUTE = 41.46


def _decor():
    """Ce qui ne bouge pas : plafond, murs de côté, plancher, bibliothèque, horloge."""
    r = random.Random(4); s = p(cadre(-300, -300, 1700, 2000), '#1a0705')
    s += Po([(XL, HT, ZB), (XR, HT, ZB), (XR, HT, 1.), (XL, HT, 1.)], '#210a07')
    for i in range(28): x = mix(XL, XR, i/28); s += Li((x, HT, ZB), (x, HT, 1.), '#160604', 3)
    for z in (6.3, 5.2, 4.2, 3.3, 2.6, 2.1): s += Po([(XL, HT-.22, z), (XR, HT-.22, z), (XR, HT-.22, z+.24), (XL, HT-.22, z+.24)], '#0b0405')+Po([(XL, HT-.22, z+.24), (XR, HT-.22, z+.24), (XR, HT, z+.24), (XL, HT, z+.24)], '#4a160d')+Li((XL, HT-.22, z+.24), (XR, HT-.22, z+.24), '#8a2a18', 2.5)
    s += Po([(XL, 0, ZB), (XL, HT, ZB), (XL, HT, 1.), (XL, 0, 1.)], '#2c0d08'); z = ZB
    while z > 1.4: s += Po([(XL, .95, z), (XL, HT, z), (XL, HT, z-.16), (XL, .95, z-.16)], '#35110a'); z -= .32
    s += Po([(XL, 0, ZB), (XL, .95, ZB), (XL, .95, 1.), (XL, 0, 1.)], '#170605')+Li((XL, .95, ZB), (XL, .95, 1.), '#6a2417', 5)
    for z in np.arange(1.6, ZB, .6): s += Li((XL, .12, z), (XL, .86, z), '#2a0c08', 4)
    sol = ''; n = 32
    for i in range(n):
        a, b = mix(XL, XR, i/n), mix(XL, XR, (i+1)/n); sol += Po([(a, 0, ZB), (b, 0, ZB), (b, 0, 1.), (a, 0, 1.)], r.choice(('#47150d', '#51190f', '#3f120b', '#5a1d12'))); z = ZB-r.uniform(.2, 1.2)
        while z > 1.4: sol += Li((a, 0, z), (b, 0, z), '#210906', 2+3/z); z -= r.uniform(.9, 1.6)
        sol += Li((a, 0, ZB), (a, 0, 1.), '#210906', 2.5)
    def boite3(x0, x1, y0, y1, z0, z1, face, cote): return (Po([(x1, y0, z0), (x1, y0, z1), (x1, y1, z1), (x1, y1, z0)], cote) if x1 < X0C else '')+(Po([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], '#2a0c08') if y1 < YC else '')+Po([(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)], face)
    m = boite3(-2.98, -1.92, 0, 1.95, 6.62, ZB, '#1c0806', '#0f0405')
    for j in range(4):
        y = .16+j*.45; m += Po([(-2.90, y, 6.62), (-2.0, y, 6.62), (-2.0, y+.38, 6.62), (-2.90, y+.38, 6.62)], '#0a0304'); x = -2.88
        while x < -2.12:
            w = r.uniform(.045, .10); h = r.uniform(.22, .34)
            if r.random() < .86: m += Po([(x, y, 6.62), (x+w, y, 6.62), (x+w, y+h, 6.62), (x, y+h, 6.62)], r.choice(('#7a2214', '#96230f', '#4a160d', '#b0533c', '#5c2015', '#c9a48f')))
            x += w+.008
        m += Li((-2.98, y, 6.62), (-1.92, y, 6.62), '#5c2015', 3)
    a, b = P(-2.45, 2.2, 6.62); m += p(cadre(a-34, b-22, 68, 62), '#0b0405')+p(f'M{a-34:.0f} {b-22:.0f}Q{a:.0f} {b-62:.0f} {a+34:.0f} {b-22:.0f}Z', '#0b0405')+el(a, b, 24, 24, '#f0c9b4')
    return s, sol, m, (a, b)
_FOND, _SOL, _MEUBLES, _HOR = _decor()
_bas = P(0, 0, ZB)[1]
def fauteuil():
    """Au premier plan à gauche : une masse sombre qui ferme l'image."""
    d = 'M-90 {b}V985C-20 905 60 880 130 896C196 912 214 960 214 1030L222 1090C268 1078 306 1104 308 1150L320 {b}'
    return p(d.format(b=1500)+'Z', '#0b0405')+tr('M-90 985C-20 905 60 880 130 896C196 912 214 960 214 1030L222 1090C268 1078 306 1104 308 1150L320 1500', '#7a2a1c', 4)
def soleil(k):
    """Le couchant, couché sur le plancher ; il s'efface quand l'écran prend la pièce."""
    if k <= 0: return ''
    q = lambda u, v: (mix(1.30, -.45, v)+u*mix(1.15, 1.45, v)-.35, 0, mix(6.3, 3.3, v)); s = ''
    for u0, u1 in ((0, .47), (.53, 1)):
        for v0, v1 in ((0, .62), (.68, 1)): s += Po([q(u0, v0), q(u1, v0), q(u1, v1), q(u0, v1)], '#c43a22')+Po([q(u0, v0), q(mix(u0, u1, .45), v0), q(mix(u0, u1, .45), v1), q(u0, v1)], '#dd5236')
    s += ''.join(Li((mix(XL, XR, i/32), 0, ZB), (mix(XL, XR, i/32), 0, 1.), '#3a0f08', 2.2, op=.55) for i in range(8, 28)); return g('', s, round(k, 3)) if k < 1 else s
def mur15(t):
    """Le mur du plan 15, tel quel : papier, fenêtre, lampe et lit. Leurs ombres s'écartent sur le voilage ; la ceinture est ramassée par-dessus le fer du lit."""
    ec = rampe(38.42, 39.25, t); vieux = L2.ombres15
    if ec > 0: L2.ombres15 = lambda q: vieux(mix(38.4, 35.05, ec))
    u = rampe(38.46, 38.95, t); s = L2.chambre15(max(t, 36.5), couple=False, tableau='translate(0 -9000)'); v = voilage(t, 238, 192, 892, 1120); L2.ombres15 = vieux
    x0, y0, x1, y1 = 300, 236, 830, 980; m = lueur(x0-60, y0-40, x1-x0+120, y1-y0+80, 190, 'gR', .55)+clip(cadre(x0-62, y0-44, x1-x0+124, 1100), v)
    for sg, xa in ((-1, x0-60), (1, x1+60)):
        for n in range(4): w_ = 5*S(1.7*t+n); m += p(f'M{xa-sg*n*30} {y0-50}H{xa-sg*(n+1)*30}L{xa-sg*(n+1)*27+w_:.1f} {y1+60}H{xa-sg*n*27+w_:.1f}Z', (VF, '#7a1c0e')[n % 2])
    m += p(cadre(x0-90, y0-62, x1-x0+180, 20), '#0b0608')+p('M936 1000V700H964V1000Z', '#0b0608')+p('M890 1000H1010V1300H890Z', '#0b0608')+p('M878 716L912 566H988L1022 716Z', PA)+p('M980 566H988L1022 716H1000Z', '#f7c9ba')
    if u < 1: m_c = clip(cadre(300, 898, 170, 420), g(f'translate(0 {-340*u:.1f})', ceinture_lit(t)))
    papier = s[:s.index(m[:40])] if m[:40] in s else PI.plan15(t, tableau='translate(0 -9000)', boule=False, avant='')
    return papier, m, lit()+bas_lit()+(m_c if u < 1 else '')
def bas_lit():
    """Le bas du lit, hors cadre au plan 15 : la couverture tombe, les barreaux descendent, les pieds se posent."""
    s = p(cadre(-215, 1420, 1510, 300), '#5c140a')+p(cadre(-215, 1560, 1510, 160), '#2a0a06')+''.join(tr(f'M{x-14.6:.1f} 1345L{x-24} 1556', '#5c140a', 7) for x in range(-60, 1220, 130))+''.join(tr(f'M{x} 1400V1600', '#0b0608', 13) for x in range(-60, 1200, 120))+tr('M-190 1590H1270', '#0b0608', 24)+tr('M-190 1582H1270', '#5c2a22', 5)
    return s+''.join(p(cadre(x-17, 1300, 34, 440), '#0b0608')+el(x, 1738, 30, 12, '#0b0608') for x in (-190, 1270))
_OMBRE_LIT = Po([(X0C+.0, 0, 7.), (XR, 0, 7.), (XR, 0, 4.55), (X0C-.12, 0, 4.55)], '#0b0304', op=.62)
def lisj(c): return p('M42 -304C58 -294 66 -262 66 -214L61 -214C60 -258 54 -286 38 -298Z', c)
def couple(t, k_):
    """Eux deux, debout, tout petits, face à la gravure. k_ : 0 au couchant, 1 sous l'écran. Quand le cadre tombe, ils se serrent."""
    z, x = 4.35, -.80; k = F_/z*1.74/400; a, b = P(x-.21, 0, z), P(x+.27, 0, z); ch = amorti(t-CHUTE-.30, 9, 5, 30) if t > CHUTE+.30 else 0; se = 5*rampe(CHUTE+.2, CHUTE+.7, t); c = teinte('#f0876c', TC, k_)
    w = winston()+lisere(c, 1)+(g('', lisere(TC, -1), round(k_, 3)) if k_ > 0 else ''); r1, r2 = .5*S(1.3*t), .5*S(1.3*t+1)
    s = g(f'translate({a[0]+se*.6:.2f} {a[1]:.2f}) rotate({r1-.10*ch:.3f}) scale({k:.4f} {k*(1+.004*S(2*t)):.5f})', w)
    return s+g(f'translate({b[0]-se:.2f} {b[1]:.2f}) rotate({r2-.12*ch:.3f}) scale({k*.97:.4f} {k*.97*(1+.004*S(2.2*t+1)):.5f})', julia(t=t)+lisj(c)), a, b, k
def oeil17(t):
    x, y = RG.suit(t, [(41, 0, 0), (42.0, -10, 78, .4), (43.1, 14, 78), (43.9, -8, 80)]); ou = rampe(41.60, 41.98, t)-.8*max(0, S(math.pi*_f(43.30, 43.54, t)))
    return oeil(.93*ou-.0011*max(0, y)*ou, 150+RG.pupille(t)+26*(1-rampe(41.7, 42.3, t)), fond(NO), t, 1, x, y)
def gravure17(t):
    """Elle bat avec la voix ; puis elle tombe droit, touche le sol et bascule vers nous, à plat ventre sur le plancher."""
    u = max(0, t-CHUTE); T = .36; hb = (P(0, 0, ZB)[1]-gy-(202+156)*KG)/KG; h = hb*min(1, u/T)**2; v = max([math.exp(-6*(t-x))*rampe(x-.07, x, t) for x in (40.10, 40.62, 41.14, 41.40)]); th = 90*min(1, max(0, u-T)/.42)**1.9
    if th <= 0: return g(TG, g(f'translate({4*v*S(60*t)*(t < CHUTE):.2f} {h:.2f}) rotate({1.6*S(math.pi*min(1, u/T)):.3f} 536 156)', PI.gravure())), v
    L = 580*KG*ZB/F_/2; H = 716*KG*ZB/F_; a = math.radians(th); q = lambda x, d: P(GX+x, d*C(a), ZB-d*S(a)); A, B, D, E = q(-L, 0), q(L, 0), q(L, H), q(-L, H); reb = 0
    if D[1] < A[1]-2:                                           # on voit encore l'image
        kx = (abs(D[0]-E[0])+abs(B[0]-A[0]))/2/(580*KG); ky = (A[1]-D[1])/(716*KG); return g(f'translate({(A[0]+B[0])/2:.2f} {A[1]:.2f}) scale({KG*kx:.4f} {KG*ky:.4f}) translate(-536 -156)', clip(cadre(246, -560, 596, 716), PI.gravure())), v
    m = lambda x, y: (mix(mix(A[0], B[0], x), mix(E[0], D[0], x), y), mix(A[1], D[1], y)); som = lambda o: p(poly([(x+o, y+8) for x, y in (A, B, D, E)]), '#05080b', op=.6)
    return som(0)+p(poly([A, B, D, E]), NO)+p(poly([m(.06, .06), m(.94, .06), m(.94, .94), m(.06, .94)]), '#4a2418')+p(poly([m(.47, .06), m(.53, .06), m(.53, .94), m(.47, .94)]), '#2a120c')+tr('M%.1f %.1fL%.1f %.1f' % (*E, *D), '#39404d', 4), v
def chambre(t, ech=1.):
    """La chambre entière. Tout est rouge ; k passe la pièce sous la lumière de l'écran."""
    k = rampe(41.95, 42.75, t); d = rampe(CHUTE+.12, CHUTE+.50, t); papier, fen, pied = mur15(t); grav, v = gravure17(t); a = (.5*rampe(39.5, 40.1, t)+.5*rampe(40.5, 41.4, t))*(1-rampe(CHUTE, CHUTE+.22, t))
    mur = clip(poly([P(XL, 0, ZB), P(XR, 0, ZB), P(XR, HT, ZB), P(XL, HT, ZB)]), g(T15, papier))+Po([(XL, 0, ZB), (XR, 0, ZB), (XR, .13, ZB), (XL, .13, ZB)], '#1a0705')
    hor = tr(f'M{_HOR[0]:.0f} {_HOR[1]:.0f}v-16M{_HOR[0]:.0f} {_HOR[1]:.0f}l{11*C(.5+.02*t):.1f} {11*S(.5+.02*t):.1f}', '#0b0405', 3)
    base = _FOND+mur+_SOL+soleil(1-rampe(41.6, 42.4, t))+_MEUBLES+hor+_OMBRE_LIT+g(T15, fen); e = 10+14*v
    cerne = g(TG, lueur(246, -560, 580, 716, 420*a, 'gT', round(min(1, a), 3))+p(cadre(246-e*a, -560-e*a, 580+2*e*a, 716+2*e*a), teinte(TU, PA, .3+.6*v))) if a > 0 else ''
    s = virer(base, k)+cerne+g(T15, virer(pied, k, sauf=(VE, '#b52c19') if t < 39 else ()))
    if t >= CHUTE-.01:
        w, h = 1080*.467*KG/2, 800*.467*KG/2; ty = P(0, 2.16, ZB)[1]+0; cy = gy+(-388+RG.OH*.467/2+202)*KG; po = g(TG, RG.poste(284, -388, .467, fin(oeil17(t), .467*KG*ech, .2), t, KG*ech, 1.)); lum = g(TG, lueur(284, -388, 504, 373, 330, 'gT', round(d, 3))); base2 = lambda q: q
        if k < 1 and d > 0:                                     # le faisceau descend du verre jusqu'à nous : dedans, tout est déjà turquoise
            yb = mix(cy+h, 1500, d); f = lambda y: (y-cy-h)/(1500-cy-h); co = poly([(gx-w, cy-h), (gx+w, cy-h), (gx+w+f(yb)*560, yb), (gx-w-f(yb)*520, yb)]); s += clip(co, virer(base, 1)+g(T15, virer(pied, 1)))
        yb = mix(cy+h, 1500, d); f = lambda y: (y-cy-h)/(1500-cy-h); s += p(poly([(gx-w+8, cy+h), (gx+w-8, cy+h), (gx+w+f(yb)*560, yb), (gx-w-f(yb)*520, yb)]), TC, op=round(.24*d, 3))+lum+po
    c, A, B, kc = couple(t, rampe(41.6, 42.1, t)); om = ''
    q = 1-rampe(41.55, 42.0, t)
    if q > 0: om += p(poly([(A[0]-16, A[1]-4), (B[0]+20, B[1]-4), (B[0]-190, 1500), (A[0]-370, 1500)]), '#120504', op=round(.72*q, 3))
    if d > 0:
        for (x, y), w_ in ((A, 58), (B, 52)): L_ = mix(y, 1500, d); r_ = (L_-y)/(1500-y); dx = (x-gx)*.9*r_; om += p(poly([(x-w_*.8*kc, y-4), (x+w_*.8*kc, y-4), (x+dx+w_*(.8*kc+1.5*r_), L_), (x+dx-w_*(.8*kc+1.5*r_), L_)]), '#071518', op=.92)
    return s+(virer(grav, max(k, d)) if max(k, d) > 0 else grav)+om+c+virer(fauteuil(), k)+(p(cadre(-300, -300, 1700, 2000), TU, op=round(.10*k, 3)) if k > 0 else '')+ombre_bords(mix(.66, .34, k)*rampe(38.4, 39.6, t))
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
    return g(f'translate(540 {YF:.2f}) scale({Z:.5f}) translate(-540 {-YF:.2f})', s)+(g(f'translate(540 {(906+416*Zh**.55 if t > 45 else YF+Zh*(1322-YF)):.1f}) scale({Zh**(.55 if t > 45 else 1):.4f})', p('M-64 -6L64 -6L220 160H-220Z', '#020506', op=.85)+homme(t)) if (YF+Zh*(890-YF) < 1380 or t > 45) and t < T_OMBRE[0] else devient_ombre(t, Z, Zh) if T_OMBRE[0] <= t < T_OMBRE[1] else '')+ombre_bords(.62*min(1, max(0, (1/KT-Z)/.8)))
def _px(M):
    """Une ombre du 20, en pixels, d'un seul contour."""
    G = []
    for Z in (PI.box(-9, -9, 9, 0), PI.box(-9, 0, 9, PI.H_)):
        I = M.intersection(Z).intersection(PI.box(-PI.W_, -4.2, PI.W_, 20))
        for h in getattr(I, 'geoms', [I]):
            if h.geom_type == 'Polygon' and h.area > .01: G.append(Pg([PI.pli(a) for a in h.segmentize(.3).exterior.coords]).buffer(.6))
    return unary_union(G)
def _par_reperes(G, R, n=170):
    """Contour de G, n points entre deux repères consécutifs : bas gauche, cou gauche, cou droit, bas droit."""
    c = np.array(max(getattr(G, 'geoms', [G]), key=lambda a: a.area).segmentize(2).exterior.coords)[:-1]
    if not Pg(c).exterior.is_ccw: c = c[::-1]
    I = [int(np.argmin(((c-np.array(r))**2).sum(1))) for r in R]; o = []
    for a, b in zip(I, I[1:]+I[:1]):
        l = c[a:b+1] if b > a else np.vstack([c[a:], c[:b+1]]); d = np.r_[0, np.cumsum(np.hypot(*np.diff(l, axis=0).T))]; q = np.linspace(0, d[-1], n, endpoint=False); o.append(np.stack([np.interp(q, d, l[:, 0]), np.interp(q, d, l[:, 1])], 1))
    return np.vstack(o)
def _par_angle(G, n=360):
    c = np.array(G.segmentize(1).exterior.coords)[:-1]; x, y = G.centroid.x, G.centroid.y; a = np.arctan2(c[:, 1]-y, c[:, 0]-x); i = np.argsort(a); q = np.linspace(-np.pi, np.pi, n, endpoint=False); r = np.hypot(c[i, 0]-x, c[i, 1]-y); r = np.interp(q, a[i], r, period=2*np.pi); return np.stack([x+r*np.cos(q), y+r*np.sin(q)], 1)
@functools.lru_cache(1)
def FORMES():
    """L'homme de dos et la grande ombre, chacun en deux morceaux qui se répondent : corps, tête."""
    I = [(14, -340), (34, -330), (62, -316), (98, -296), (112, -240), (112, -150), (96, -120), (76, -116), (72, -60), (70, 0, 1), (90, 420, 1)]; A = Pg([q[:2] for q in lissage(sym(I), 8)]).buffer(0)
    Ta = unary_union([Pg([(33*C(a), -368+42*S(a)) for a in np.linspace(0, 6.283, 80)[:-1]]), Pg([(-42, -384), (-40, -402), (-26, -413), (0, -416), (26, -413), (40, -402), (42, -384), (54, -374), (-54, -374)]), Pg([(-14, -345), (14, -345), (16, -318), (-16, -318)])])
    b = Pg(lissage([(1.02, 3.6, 1), (1.02, 3.9), (.93, 4.7), (1.0, 5.3), (1.4, 5.78), (2.0, 5.86), (2.55, 5.7), (2.86, 5.2), (2.9, 4.6), (2.78, 3.9), (2.78, 3.6, 1)], 8)); E = [affinity.scale(PI.Point(x, 4.62).buffer(.2), 1, 1) for x in (.92, 2.96)]; Tb = _px(unary_union([b]+E))
    M = PI.silhouette_party(0., 0., 0.).difference(PI.box(.2, 3.98, 3.4, 9)); B = _px(M); m = B.bounds; V = PI.V3
    return _par_reperes(A, [(-90, 420), (-14, -340), (14, -340), (90, 420)]), _par_angle(Ta), _par_reperes(B, [(m[0], m[3]) if 0 else PI.pli((-.9, -4.2)), V(.75, 3.98, PI.ZB), V(2.95, 3.98, PI.ZB), (m[2], m[3])]), _par_angle(Tb)
T_ROULE, T_OMBRE = (45.10, 45.46), (45.70, 46.90)
VW = (0., 0., 1.)                                               # où est Winston dans l'image d'avant : pied x, y, échelle
def contenu20(t):
    """L'image du 20 dans l'écran : Winston y est d'abord exactement où il était dans la mansarde ; la salle s'ouvre autour de lui."""
    X, Y = PI.V3(-2., 0, 8.2); k = PI.FO/8.2*1.76/400; q = trap(45.46, 46.98, t, .3); s = zoom(VW[2]/k, 1, q); v = (s-VW[2]/k)/(1-VW[2]/k); return s, mix(VW[0], X, v), mix(VW[1], Y, v), X, Y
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
def avant18(t, ech):
    zs = mix(1, 1.5, trap(42.9, 45.0, t, .3)); return g(f'translate(520 690) scale({zs:.4f}) translate({-mix(520, 500, _f(1, 1.5, zs)):.2f} {-mix(690, 745, _f(1, 1.5, zs)):.2f})', chambre(t, ech*zs))
def scene(t, suite):
    """suite(t) : le plan 20, plein cadre."""
    if t < 42.30:                                               # 16 et 17 : un seul recul, à vitesse égale, depuis la fenêtre du 15
        ax, ay = AXF-300*KF, AYF-236*KF; Z0 = 1.05/KF; u = trap(38.4, 40.75, t, .28); Z = zoom(Z0, 1, u); fx, fy = [( -Z0*o+c)/(1-Z0) for o, c in ((ax, 540-1.05*540), (ay, 640-1.05*640))]
        s = chambre(t, Z); return g(f'translate({fx:.3f} {fy:.3f}) scale({Z:.5f}) translate({-fx:.3f} {-fy:.3f})', s) if Z > 1.0001 else s
    Zm = 1/KT; a = trap(42.30, 43.75, t, .30); b = trap(45.55, 46.98, t, .30); Z = zoom(zoom(Zm, 1, a), Zm, b); net = min(rampe(0, .5, a), 1-rampe(.55, 1, b))
    k_ = min(1, max(0, _f(*T_ROULE, t)))
    if k_ < 1: im = avant18(t, Z*KT)
    if k_ > 0:                                                  # l'image roule, comme sur un vieux poste : la salle descend, Winston ne bouge pas
        ap = dans20(t, PI.plan20(t, 0, 0, monte=12.) if t < T_OMBRE[1] else suite(t)); y = -60+1480*k_
        im = ap if k_ >= 1 else im+clip(cadre(-60, -80, 1200, y+80), ap)+p(cadre(-60, y-26, 1200, 26), '#061013')+p(cadre(-60, y, 1200, 9), PA)
    return salle(t, Z, im, net)
