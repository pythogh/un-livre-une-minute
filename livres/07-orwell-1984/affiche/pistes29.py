"""Livre 7 · deux pistes pour 28 → 29, en images fixes, à faire choisir par l'artiste. Rien n'est branché dans l'épisode.
A, « l'œil » : comme du 3 au 4, on entre dans la pupille de l'écran ; elle voit Winston au café, de face.
B, « les portes » : il est devant les portes du café, de dos ; il ne bouge pas, elles s'ouvrent : il est au café.
PYTHONPATH=outils python3 livres/07-orwell-1984/affiche/pistes29.py  → out/orwell-pistes/"""
from lot4 import *


# ------------------------------------------------------------ A
def cafe_face(t):
    """Le café vu par l'écran : Winston à sa table, de face, sans visage ; derrière lui la vitrine, la rue, l'enseigne à l'envers."""
    s = fond(TN); q = lambda P, c, **k: p(poly([V4(*a) for a in P]), c, **k); L, H, Z = 3.0, 3.1, 6.2
    s += q([(-L, 0, Z), (L, 0, Z), (L, H, Z), (-L, H, Z)], TU)+''.join(q([(-L+i*.4, 0, Z), (-L+i*.4+.2, 0, Z), (-L+i*.4+.2, H, Z), (-L+i*.4, H, Z)], '#3fbdbd') for i in range(15))
    s += q([(-L, H, Z), (L, H, Z), (L, H, .8), (-L, H, .8)], '#12454a')+q([(-L, 0, Z), (L, 0, Z), (L, 0, .8), (-L, 0, .8)], '#1a6c71')+q([(-L, 0, Z), (-L, H, Z), (-L, H, .8), (-L, 0, .8)], TF)+q([(L, 0, Z), (L, H, Z), (L, H, .8), (L, 0, .8)], '#17656a')
    for i in range(12):
        for j in range(9):
            if (i+j) % 2: x, z = -L+i*.5, 6.2-(j+1)*.6; s += q([(x, 0, z), (x+.5, 0, z), (x+.5, 0, z+.6), (x, 0, z+.6)], '#145a60')
    s += q([(-1.9, .75, Z), (1.9, .75, Z), (1.9, 2.75, Z), (-1.9, 2.75, Z)], NO)+q([(-1.8, .85, Z), (1.8, .85, Z), (1.8, 2.65, Z), (-1.8, 2.65, Z)], '#0c363b')
    (x0, y1), (x1, y0) = V4(-1.8, .85, Z), V4(1.8, 2.65, Z); s += clip(cadre(x0, y0, x1-x0, y1-y0), p(f'M{x0} {y1}V{y0+70}h70v-30h60v90h50v-60h80v60h40v-110h70v70h60v-40h90v120h60V{y1}Z', NO)+el(x1-90, y0+60, 30, 30, PA))
    d, w = lettres('CHÂTAIGNIER', 70, LIME); s += g(f'translate({540+w/2:.0f} {y0+105:.0f}) scale(-1 1)', p(d, PA, op=.85))+tr(f'M540 {y0}V{y1}', NO, 9)
    s += q([(-.95, 0, 1.2), (.95, 0, 1.2), (.9, 0, 5.6), (-.9, 0, 5.6)], TU, op=.8)
    for sg in (-1, 1):
        for z in (4.9, 3.2): X, Y = V4(sg*1.75, .75, z); s += tablevide(X, Y, 1.9/z*1.7)
    X, Y = V4(0, 0, 3.4); k = F4/3.4*1.74/400; s += p(poly([V4(-.3, 0, 3.3), V4(.3, 0, 3.3), V4(.55, 0, 5.8), V4(-.55, 0, 5.8)]), NO, op=.75)
    s += ''.join(tr(f'M{x} 0V{y}', '#071518', 6)+p(f'M{x-54} {y+42}Q{x} {y-34} {x+54} {y+42}Z', '#071518')+el(x, y+42, 48, 8, PA) for x, y in ((250, 170), (830, 170)))+clip(cadre(0, 0, 1080, 878), g(f'translate({X} {Y+62:.0f}) scale({k:.3f})', face(.7)))
    x, y = V4(.0, .74, 2.75); s += p(f'M{x-12} {y}h24v230h-24Z', '#05080b')+el(x, y+236, 74, 18, '#05080b')+el(x, y+13, 214, 50, '#05080b')+el(x, y, 214, 50, '#a3c4c1')+el(x, y, 200, 44, '#b7d5d1')
    s += p(f'M{x+92} {y-74}L{x+97} {y-8}Q{x+116} {y} {x+135} {y-8}L{x+140} {y-74}Z', '#d8ebe9')+p(f'M{x+94} {y-44}L{x+97} {y-8}Q{x+116} {y} {x+135} {y-8}L{x+138} {y-44}Z', TU)+el(x+116, y-24, 9, 9, VE)
    y_ = (t*420) % 1700-170; s += fond('url(#ba)', op=.16)+p(cadre(-10, y_, 1110, 90), TC, op=.16)
    return s+trou('M-10 -10H1100V1400H-10Z', 'M70 34H1010Q1050 34 1052 80L1062 680L1052 1280Q1050 1326 1010 1326H70Q30 1326 28 1280L18 680L28 80Q30 34 70 34Z')
def vers_oeil(z, n):
    s = g(f'translate(540 680) scale({z}) translate(-730 -401)', plan28(67.2)); return s
def pupille29(z, r, m): return g(f'translate(540 680) scale({z}) translate(-540 -640)', oeil(.93, r, fond(NO)+g(f'translate(540 640) scale({m}) translate(-540 -680)', cafe_face(68.4)), 68.2, 1, ombre=.3))


# ------------------------------------------------------------ B
PX0, PX1, PY0, PY1 = 100, 860, 92, 1200                         # l'ouverture des portes, dans le repère de la salle
def portes(o):
    """Deux battants vitrés sur leurs gonds ; ils s'ouvrent vers l'intérieur. o : 0 fermé, 1 ouvert."""
    s = ''; W_ = (PX1-PX0)/2; th = math.radians(82)*o; D = 1500; cx, cy = 480, 560
    for sg in (-1, 1):
        def P(u, v, e=0.):                                      # u : du gond (0) au milieu (1) ; v : hauteur ; e : épaisseur
            hx = PX0 if sg < 0 else PX1; x = hx-sg*(u*W_*math.cos(th)+e*math.sin(th)); z = u*W_*math.sin(th)-e*math.cos(th); f = D/(D+z); return cx+(x-cx)*f, cy+(mix(PY0, PY1, v)-cy)*f
        Q_ = lambda a, b, c, d, col, **k: p(poly([P(a, b), P(c, b), P(c, d), P(a, d)]), col, **k); dim = lambda c: teinte(c, '#05080b', .45*o)
        s += p(poly([P(1, 0), P(1, 0, 26), P(1, 1, 26), P(1, 1)]), '#4fa9a8') if o > .02 else ''                 # la tranche
        s += Q_(0, 0, 1, 1, dim('#10262b'))+Q_(.02, .006, .98, .994, dim('#163b41'))
        for v0, v1 in ((.045, .60),): s += Q_(.10, v0, .90, v1, '#05080b')+Q_(.12, v0+.007, .88, v1-.007, dim('#1f7f84'))+p(poly([P(.12, v1-.16), P(.88, v0+.05), P(.88, v0+.20), P(.12, v1-.01)]), TC, op=.16)
        s += Q_(.12, .30, .88, .312, '#05080b')
        for v0, v1 in ((.66, .80), (.835, .965)): s += Q_(.12, v0, .88, v1, '#0a1c20')+Q_(.14, v0+.008, .86, v1-.008, dim('#19484e'))
        a, b = P(.945, .50), P(.945, .60); s += tr('M%.1f %.1fL%.1f %.1f' % (*a, *b), PA, 11)+tr('M%.1f %.1fL%.1f %.1f' % (a[0]+3, a[1]+4, b[0]+3, b[1]), '#8fb5b3', 4)
        for v in (.09, .5, .91): x, y = P(0, v); s += p(cadre(x-7, y-24, 14, 48), '#4fa9a8')
    return s
def scene_b(k, o, lui=1.12, e=None):
    """k : la caméra s'approche (0 → 1) ; o : les portes ; e : place du projecteur."""
    S_ = mix(1, S1B, k); T_ = lambda q_: g(f'translate(680 680) scale({S_:.4f}) translate(-576.6 -564)', q_)
    f = p(cadre(-900, -900, 2900, 3000), '#0c2a2f')+''.join(p(cadre(x, y, 150, 60), '#0a2227') for y in range(-880, 1200, 66) for x in range(-900+(y//66 % 2)*78, 1900, 156))
    dedans = cafe(68.4, lui=0, chaise=False) if o > 0 else fond(NO)
    f += p(cadre(-900, PY1, 2900, 1500), '#1a6c71')+p(cadre(-900, PY1, 2900, 14), TC)+p(cadre(PX0-46, PY0-46, PX1-PX0+92, PY1-PY0+46), '#07090d')+p(cadre(PX0-46, PY0-46, 8, PY1-PY0+46), TF)+clip(cadre(PX0, PY0, PX1-PX0, PY1-PY0), dedans)+portes(o)
    f += g(f'translate({480-540*1.25:.1f} {PY0-50-577*1.25:.1f}) scale(1.25)', enseigne())
    s = T_(f)
    if e is not None: s += clip('M-10 -10H1100V1400H-10Z', el(e, 640, 330, 420, PA, op=.13)+el(e, 640, 300, 385, PA, op=.13))
    K = mix(1, 1.12*S1B, k); X, Y = 680+(540-680)*K, 680+(1289-680)*K
    s += (p(poly([(X-34*K, Y), (X+34*K, Y), (X+10*K, Y+110*K), (X-110*K, Y+110*K)]), '#0a2b30') if k < .7 else '')+g(f'translate({X:.1f} {Y:.1f}) scale({K:.4f})', winston()+g('', lisere(TC, 1)+lisere(TC), max(.35 if e is not None else 0, o)))
    return s
S1B = 1.45


FIXES = {'A1': lambda: plan28(66.6), 'A2': lambda: vers_oeil(2.5, 0), 'A3': lambda: pupille29(1.05, 262, .50), 'A4': lambda: cafe_face(68.6), 'A5': lambda: dessin(72.0),
         'B1': lambda: scene_b(0, 0, e=560), 'B2': lambda: scene_b(1, 0), 'B3': lambda: scene_b(1, .5), 'B4': lambda: cam(480, 564, 1.45, cafe(68.6, px=1.45)), 'B5': lambda: dessin(72.0)}
if __name__ == '__main__':
    O = Path('out/orwell-pistes'); O.mkdir(parents=True, exist_ok=True)
    for n in sys.argv[1:] or FIXES: PI.Image.fromarray(image(FIXES[n](), MOT)).save(O/f'{n}.jpg', quality=94)
