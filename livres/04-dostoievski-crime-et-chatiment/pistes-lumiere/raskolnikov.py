"""Raskolnikov, LE modèle de l'épisode : un seul corps en volume, regardé sous tous les angles, rendu en aplats. Aucune planche ne le redessine.

    from raskolnikov import homme, ombre
    svg = homme(yaw=0)                          # 0 : de dos · 90 : profil vers la droite · -90 : vers la gauche · 180 : de face · 45 : trois quarts dos
    svg = homme(yaw=90, cycle=.10)              # il marche (squelette de outils/marche.py)
    svg = homme(yaw=70, pose='assis')           # assis, l'assise à 31 du sol
    svg = homme(yaw=90, torse=50)               # un buste : la tête de profil, les épaules tournées vers nous
    svg = homme(yaw=90, pose='genoux', tete=30) # à genoux ; pose='terre' : le front contre terre
    svg = homme(yaw=0, haut=90)                 # vu du plafond ; haut : la hauteur du regard, en degrés
    svg = ombre(yaw=0, haut=20, vers=(-1, -1))  # son ombre au sol, même corps, même pose ; vers : où elle part, vu par nous (droite, fond)
    au(x, y, k, svg)                            # repère : le sol entre ses pieds, 138 de haut

Repère du corps : f en avant de lui, l à sa droite, h en hauteur. Planche : python3 modele_raskolnikov.py"""
import math, sys
from pathlib import Path
B = str(Path(__file__).resolve().parents[3])
if B+'/outils' not in sys.path: sys.path.insert(0, B+'/outils')
from marche import squelette
from shapely.geometry import MultiPoint, Polygon, LineString
from shapely.ops import unary_union
from shapely import affinity
NOIR, TON, TRAIT, OCRE = '#0e0a06', '#3a2b2d', '#55403c', '#cfa63f'
rad = math.radians
CONTOUR = False          # ni filet de lumière, ni traits dans le noir (demande de l'artiste, 25 décembre) : une silhouette pure devant une zone éclairée


def interp(L, n):
    """Des anneaux intermédiaires, en courbe souple, entre ceux de la liste."""
    o = []
    for i in range(len(L)-1):
        a, b, c, d = L[max(0, i-1)], L[i], L[i+1], L[min(len(L)-1, i+2)]
        for k in range(n):
            t = k/n; o.append([.5*(2*q+(r-p_)*t+(2*p_-5*q+4*r-s)*t*t+(3*q-p_-3*r+s)*t**3) for p_, q, r, s in zip(a, b, c, d)])
    return o+[list(L[-1])]


# ------------------------------------------------------------ les volumes, au repos (h, centre f, devant, derrière, demi-largeur, pente)
MANTEAU = [(33.5, 0, 11.6, 14.2, 18.6, 0), (45, 0, 10.4, 12, 16.8, 0), (62, 0, 9, 10, 14, 0), (76, 0, 8.7, 9.8, 12.4, 0), (90, 0, 8.8, 10.7, 13.4, 0), (98, -.4, 8.4, 10.8, 15.6, 0), (103, -.8, 7.6, 10, 14.4, 0), (106.5, -1, 6.8, 8.8, 11.8, 0), (109.5, -1, 6, 7.4, 9.2, 0), (112, -1, 5.4, 6.4, 7.4, 0)]
COL = [(105.5, -.8, 6.8, 8.2, 10, .10), (109, -.8, 7.0, 7.9, 8.8, .20), (112.5, -.8, 7.5, 8.3, 8.7, .32), (115.6, -.8, 8.1, 9.1, 9.3, .42)]
COU = [(106, -.4, 4.6, 4.8, 4.9, 0), (120, .2, 4.4, 5, 4.7, 0)]
VISAGE = [(114.6, 0, 5.4, 2, 2.6, 0), (115.4, 0, 7.8, 3, 3.9, 0), (117, 0, 8.7, 4, 4.8, 0), (118.6, 0, 8.3, 5, 5.5, 0), (119.6, 0, 7.8, 5.5, 5.8, 0), (120.6, 0, 8.7, 6, 6.1, 0), (121.3, 0, 8.2, 6, 6.3, 0), (122.1, 0, 9.0, 6.4, 6.5, 0), (123.4, 0, 8.4, 6.8, 6.7, 0), (127.4, 0, 8.3, 7.5, 7, 0), (129.2, 0, 9.3, 8, 7.1, 0), (131.5, 0, 9.1, 8.4, 7.1, 0), (135, 0, 7, 7.4, 6, 0)]
NEZ = [(122.5, 8, .8, 1, 1.3, 0), (123.1, 8, 2.1, 1, 1.8, 0), (123.9, 8, 2.9, 1, 1.9, 0), (124.8, 8, 2.8, 1, 1.6, 0), (126.2, 8, 1.9, 1, 1.1, 0), (127.8, 8, 1.1, 1, .9, 0), (129.2, 8, 1.1, 1, .8, 0)]   # droit et court, la pointe ronde
CHEVEUX = [(118.8, -5.0, 1.8, 3.8, 5.0, 0), (121.2, -4.2, 2.6, 5.4, 6.6, 0), (124, -2.8, 2.4, 7.8, 7.7, 0), (127, -2.0, 3.8, 8.4, 8.5, 0), (130, -1.2, 7.4, 9.4, 8.9, 0), (133, -.6, 9.2, 9.2, 8.5, 0), (135.4, -.4, 8.0, 7.6, 7.2, 0), (137.2, -.4, 5.0, 4.8, 4.6, 0), (137.8, -.4, 2.0, 2, 2, 0)]
# les mèches : (départ, milieu, pointe) en (f, l, h) et leur épaisseur ; ce sont elles qui le font reconnaître
MECHES = [((6, 1.8, 134), (11.0, 2.4, 133.4), (12.0, 3.4, 128.2), 2.1), ((6, -1.6, 134.2), (10.2, -2.6, 133.2), (10.4, -4.0, 131.0), 2.1), ((4, 5, 132.8), (7.2, 7.2, 131), (6.8, 7.8, 126.4), 2.3), ((3.5, -5.4, 132.8), (6.4, -7.6, 131), (5.6, -8.2, 126.8), 2.2),
          ((-2, 1.5, 135), (-6.4, 2.4, 136.6), (-10.4, 3.4, 134.2), 1.7), ((2.5, -1, 135.4), (-.5, -2.4, 137.8), (-4.0, -4.6, 137.4), 1.5), ((3, 3, 134.4), (.4, 6.6, 134.6), (-1.4, 9.0, 131.8), 1.6), ((-6.5, 0, 133), (-10.4, -.4, 132.6), (-12.4, -1, 130), 1.9), ((-7, 3, 132), (-11.2, 4.2, 129.6), (-11.4, 5.0, 125.8), 2.4), ((-7.5, -2.4, 129), (-11.2, -3.2, 126), (-10.9, -4.2, 122.0), 2.4),
          ((-5.6, 4.2, 123.4), (-8.4, 5.4, 120.6), (-8.4, 6.0, 117.6), 2.2), ((-6, -3.4, 123), (-8.8, -4.4, 120.2), (-9.2, -5.4, 117.0), 2.2), ((-6.4, .4, 122.5), (-9.6, .4, 119.6), (-10.2, .8, 116.6), 2.3), ((-2, 6.4, 129), (-3, 8.4, 126.2), (-3.2, 7.6, 121.6), 2.1), ((-2.4, -6.4, 128.6), (-3.6, -8.4, 125.4), (-4.2, -7.4, 120.6), 2.1)]
OREILLES = [((-.6, s*7.4, 125.6), (-.9, s*8.0, 122.8)) for s in (1, -1)]
RAIES = [((3, 2, 137.4), (-4, 5, 137), (-9.6, 6, 131.5)), ((2, -2, 137.8), (-5.5, -1.5, 137), (-10.9, -.6, 130)), ((2, -5, 136.4), (-4, -7.4, 134.4), (-7.6, -7.4, 128)), ((5, 5, 135.6), (2, 8.4, 132.6), (-1.6, 9.2, 128)), ((5, -5, 135.6), (3, -8.4, 132.4), (.4, -9.2, 128)), ((7.4, 1, 135.8), (9.4, 1.6, 134.6), (10.8, 2, 132.2))]


def anneau(r, n=28, pans=(0, 0)):
    h, c, dv, dr, l, pente = r; o = []
    for i in range(n):
        a = 2*math.pi*i/n; f = c+(dv+pans[1] if math.cos(a) > 0 else dr-pans[0])*math.cos(a); o.append((f, l*math.sin(a), h-pente*(f-c)))
    return o


def disque(P, Q, r, n=14):
    """Un cercle autour de P, tourné vers Q : le bout net d'une manche."""
    d = [q-p for p, q in zip(P, Q)]; k = math.sqrt(sum(x*x for x in d)) or 1; d = [x/k for x in d]; u = (d[1], -d[0], 0) if abs(d[2]) < .9 else (0, d[2], -d[1]); k = math.sqrt(sum(x*x for x in u)); u = [x/k for x in u]
    v = (d[1]*u[2]-d[2]*u[1], d[2]*u[0]-d[0]*u[2], d[0]*u[1]-d[1]*u[0]); return [tuple(P[i]+r*(math.cos(2*math.pi*j/n)*u[i]+math.sin(2*math.pi*j/n)*v[i]) for i in range(3)) for j in range(n)]


def tube(P, R, doux):
    """Un membre d'un seul tenant : l'articulation du milieu s'arrondit un peu (doux), les bouts restent nets."""
    A, B_, C = P; o = []; m = lambda a, b, u: tuple(x+(y-x)*u for x, y in zip(a, b)); a, c = m(B_, A, doux), m(B_, C, doux)
    L = [(A, R[0]), (a, R[1]+(R[0]-R[1])*doux)]+[(m(m(a, B_, u), m(B_, c, u), u), R[1]+(R[0]-R[1])*doux*(1-u)**2+(R[2]-R[1])*doux*u*u) for u in (.2, .4, .6, .8)]+[(c, R[1]+(R[2]-R[1])*doux), (C, R[2])]
    for i, (p_, r) in enumerate(L): q0, q1 = L[max(0, i-1)][0], L[min(len(L)-1, i+1)][0]; o.append(disque(p_, tuple(x+y-z for x, y, z in zip(p_, q1, q0)), r, 20))
    return o


MARCHE = None                                                 # ouverture.py y met `pas_naturel`


def pas_naturel(cycle, pose=0, face=0):
    """La marche de outils/marche.py, le bassin au plus haut quand la jambe d'appui passe dessous : elle est tendue, l'autre pied rase le sol. Le pied posé garde sa vitesse exacte."""
    q = squelette(cycle, pose=0, face=0); b = 1.0+2.4*math.cos(4*math.pi*(cycle-.04)); q['bassin'], q['hanche'] = b, b-56; A = .58*41
    for j, d in zip(q['jambes'], (0, .5)):
        f = (cycle+d) % 1
        if f < .58: u = f/.58; x, y, a = A-2*A*u, 0, -13*max(0, 1-u/.2)+26*max(0, (u-.72)/.28)**1.5
        else: u = (f-.58)/.42; e = u*u*(3-2*u); x, y, a = -A+2*A*e, -5.2*math.sin(math.pi*u**.8), 26*(1-e)**2-13*e**3
        ax, ay = x-2*math.sin(rad(a)), y-4-3*max(0, math.sin(rad(a))); dx, dy = ax, ay-(b-56); r = min(math.hypot(dx, dy), 53.95); c = math.sqrt(max(0, 27**2-(r/2)**2))
        j.update(genou=(dx/2+dy/r*c, b-56+dy/2-dx/r*c), cheville=(ax, ay), angle=a)
    return q


class Corps:
    """Les pièces du corps dans une pose : {nom: [tranches de points]}, chaque pièce est l'union des enveloppes de deux tranches voisines."""
    def __init__(s, pose='debout', cycle=None, m=1., tete=None, bras=None, torse=0, pieds=None):
        s.P = {}; s.L = []; assis = pose == 'assis'; sol_ = pose if pose in ('genoux', 'terre') else None; q = (MARCHE or squelette)(cycle if cycle is not None else .29, pose=0, face=0); mm = m if cycle is not None else 0
        pans = [x*mm for x in q['pan']]; bassin = q['bassin']*mm; pencher = rad(24 if assis else q['buste']*mm); tete = rad(tete if tete is not None else (10 if assis else 5))
        def buste(P):                                       # le tronc pivote au bassin
            f, l, h = P; r = h-56; w_ = rad(torse); f, l = f*math.cos(w_)-l*math.sin(w_), f*math.sin(w_)+l*math.cos(w_)
            if sol_:                                            # à genoux, ou le front contre terre : le dos s'arrondit vertèbre par vertèbre
                a0, a1, F, H = (4, 30, -3, 33) if sol_ == 'genoux' else (50, 122, -14, 21); n = 24; a = rad(a0); st = r/n
                for i in range(n):
                    a = rad(a0+(a1-a0)*max(0, min(1, (i+.5)*st/57))); F += st*math.sin(a); H += st*math.cos(a)
                return F+f*math.cos(a), l, H-f*math.sin(a)
            if assis: a = pencher*min(1, max(0, r/34+.35)); F, H = -20, 32+4
            else: a = pencher; F, H = 0, 56-bassin
            return (F+f*math.cos(a)+r*math.sin(a), l, H+r*math.cos(a)-f*math.sin(a))
        def crane(P): f, l, h = P; r = h-113; f, h = f*math.cos(tete)+r*math.sin(tete), 113+r*math.cos(tete)-f*math.sin(tete); w_ = rad(-torse); return buste((f*math.cos(w_)-l*math.sin(w_), f*math.sin(w_)+l*math.cos(w_), h))
        # les jambes
        for j, sg in zip(q['jambes'], (1, -1)):
            if sol_: H_, K, A, an = ((-3, 4.6, 32) if sol_ == 'genoux' else (-15, 4.6, 25)), (1.5 if sol_ == 'genoux' else 6, 5, 5.4), (-25 if sol_ == 'genoux' else -20, 5.2, 5), 62
            elif assis: H_, K, A, an = (-19, 5, 37), (4, 6.6, 33), (4.5+2.5*sg, 5.6, 4), 0
            else:
                H_ = (0, 4.3, 56-bassin); K = (j['genou'][0]*mm+(1-mm)*1.2, 4.2, 29.5*(1-mm)-j['genou'][1]*mm); A = (j['cheville'][0]*mm+(1-mm)*(1.2*sg), 4.4-1.2*mm, 4*(1-mm)-j['cheville'][1]*mm); an = j['angle']*mm
                if pieds: K, A, an = pieds[sg]                   # l'escalier : chaque pied sur sa marche, genou déjà calculé
            H_, K, A = [(a, b*sg, c) for a, b, c in (H_, K, A)]; c_, s_ = math.cos(rad(an)), math.sin(rad(an))
            so = lambda f, h: (A[0]+f*c_+h*s_, A[2]-f*s_+h*c_)
            T = tube([H_, K, A], [6.0, 4.3, 3.1], .16)
            pied = [[(so(f, h)[0], A[1]+sg*max(0, f)*.07+w*x, so(f, h)[1]) for x in (-1, -.5, .5, 1) for h in (h0, h1)] for f, h0, h1, w in ((-4, -4, 1.2, 2.2), (-1, -4, 3.4, 2.9), (4, -4, 1.0, 3.0), (8, -4, -1.2, 2.9), (10.6, -4, -2.3, 1.7))]
            s.P['jambe%+d' % sg] = [T, pied]
            if assis: s.P['cuisse%+d' % sg] = [[disque((-22, 5*sg, 37), K, 8.4), disque((-8, 6*sg, 36.2), K, 8), disque((5.5, 6.6*sg, 33.2), H_, 6.4), [(6.5+x, 6.6*sg+y, 24.5) for x, y in ((-3, -5.5), (-3, 5.5), (2, -4), (2, 4))]]]
        # le manteau, le col, la tête
        t = interp(MANTEAU, 5)
        if assis: t = [r for r in t if r[0] > 52]
        s.P['manteau'] = [[[buste(x) for x in anneau(r, pans=[v*max(0, min(1, (66-r[0])/32)) for v in pans])] for r in t]]
        if assis: s.P['manteau'][0].insert(0, [(x*.94-20, y*1.06, 31.5) for x, y, _ in anneau(MANTEAU[1])]); s.P['pan'] = [[[(f, l*k, h) for f, l in ((-30-d, -8), (-30-d, 8), (-28.5-d, -13.5), (-28.5-d, 13.5), (-26-d, -14.5), (-26-d, 14.5))] for h, k, d in ((41, .9, -2.4), (36, .98, -.9), (33.5, 1.02, -.3), (31.6, 1.03, 0))]]
        if sol_:                                                # le manteau s'étale jusqu'au sol, par-dessus les mollets
            u = [(f*.9-(3 if sol_ == 'genoux' else 13), l, 20) for f, l, _ in anneau(MANTEAU[1])]; b_ = [(f*1.0-(6 if sol_ == 'genoux' else 12), l*1.08, .4) for f, l, _ in anneau(MANTEAU[0])]; 
            t = [r for r in t if r[0] > (46 if sol_ == 'genoux' else 50)]; s.P['manteau'] = [[[buste(x) for x in anneau(r)] for r in t]]
            bas_ = s.P['manteau'][0][0]; s.P['pan'] = [[bas_, u if sol_ == 'genoux' else b_, b_], [b_, [(-27, l, h) for l in (-9, 9) for h in (.4, 5)]]]
            if sol_ == 'terre':                                 # le devant du manteau touche le sol : un seul dos rond, posé
                g_ = lambda h: [buste(x) for x in anneau(next(r for r in t if r[0] >= h))]; s.P['pan'].append([w_ for h, d in ((56, 0), (66, 0), (76, 0), (86, 2), (95, 6), (101, 12)) for w_ in (g_(h)+[(f-d, l, .4) for f, l, _ in g_(h)],)]+[]); s.P['pan'].append([bas_, [(-39, l, .4) for l in (-13, 13)]+[(-37, l, 7) for l in (-11, 11)]+[(-8, l, .4) for l in (-17, 17)]])
        s.P['cou'] = [[[buste(x) for x in anneau(r)] for r in COU]]; s.P['col'] = [[[buste(x) for x in anneau(r)] for r in interp(COL, 4)]]
        vis = lambda T, n=4: [[crane(x) for x in anneau(r)] for r in interp(T, n)]
        s.P['tete'] = [vis(VISAGE), vis(NEZ)]+[[[tuple(crane((a+r*x, b+r*.6*y, c+r*z))) for x, y, z in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1), (.7, 0, .7), (-.7, 0, .7), (.7, 0, -.7), (-.7, 0, -.7))] for (a, b, c), r in ((o[0], 2.1), (o[1], 1.5))] for o in OREILLES]
        ch = [vis(CHEVEUX, 5)]
        for a, b, c, w in MECHES:
            tr = []
            for i in range(7):
                u = i/6; P = [(1-u)**2*x+2*u*(1-u)*(2*y-.5*(x+z))+u*u*z for x, y, z in zip(a, b, c)]; r = w*(1-u)**.75+.12; tr.append([crane((P[0]+r*x, P[1]+r*y, P[2]+r*z)) for x, y, z in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1), (.6, .6, .5), (-.6, .6, .5), (.6, -.6, .5), (-.6, -.6, .5), (.6, .6, -.5), (-.6, .6, -.5), (.6, -.6, -.5), (-.6, -.6, -.5))])
            ch.append(tr)
        s.P['cheveux'] = ch
        # les manches : l'épaule, le coude, le poignet, un bout de main
        for b_, sg in zip(q['bras'], (-1, 1)):
            if sol_: break                                      # les bras sont sous lui
            if not bras:                                        # les mains dans les poches (idée de l'artiste) : une épaule, un coude, une manche qui entre dans le manteau
                E, C, M = buste((-.8, sg*12.6, 99.8)), buste((-4.6, sg*20.6, 77.5)), buste((3.8, sg*11.6, 60))
                boule = [(E[0]+5.6*math.cos(t)*math.cos(v), E[1]+5.6*math.sin(t)*math.cos(v), E[2]+5.6*math.sin(v)) for v in (-1.3, -.9, -.45, 0, .45, .9, 1.3) for t in [i*math.pi/10 for i in range(20)]]
                s.P['bras%+d' % sg] = [[boule]+tube([E, C, M], [5.4, 4.5, 4.4], .3)]
                s.L.append(([buste(x) for x in ((9.3, sg*6.2, 65.5), (8.6, sg*8.6, 63), (7.4, sg*11, 60), (5.8, sg*13, 57))], buste, (0, 0, None), TRAIT, .8)); continue
            if assis: E, C, M = buste((1, sg*12.6, 99.4)), (-9.5, sg*17.6, 49), (8.5, sg*6.5, 42.5); D = (13.6, sg*1.8, 40)
            else:
                w = lambda P, l, r: (P[0]*mm+(1-mm)*r, sg*l, -P[1]); E = buste((-.6, sg*12.8, 99.6)); a, k = [x*mm for x in b_['angles']]; a += (1-mm)*rad(-3); k += (1-mm)*rad(7)
                C = (E[0]+25*math.sin(a), sg*16.0, E[2]-25*math.cos(a)); M = (C[0]+21*math.sin(k), sg*15.6, C[2]-21*math.cos(k)); D = (M[0]+6.5*math.sin(k+.12), sg*14.8, M[2]-6.5*math.cos(k+.12))
            if bras and sg in bras: C, M, D = bras[sg]
            boule = lambda P, r: [(P[0]+r*math.cos(t)*math.cos(v), P[1]+r*math.sin(t)*math.cos(v), P[2]+r*math.sin(v)) for v in (-1.3, -.9, -.45, 0, .45, .9, 1.3) for t in [i*math.pi/10 for i in range(20)]]
            s.P['bras%+d' % sg] = [[boule(E, 5.6)]+tube([E, C, M], [5.6, 4.7, 4.5], .34), [disque(M, C, 2.8), boule(D, 2.3)]]
        # quelques traits d'encre, attachés au volume : (points, normale, couleur, épaisseur)
        for R in RAIES: s.L.append(([crane([(1-u)**2*x+2*u*(1-u)*(2*y-.5*(x+z))+u*u*z for x, y, z in zip(*R)]) for u in [i/8 for i in range(9)]], crane, (0, 0, 128), TRAIT, .75))
        if not assis: s.L.append(([buste((-r[3]+r[1]-(-pans[0]*max(0, min(1, (66-r[0])/32))), 0, r[0])) for r in interp(MANTEAU, 5) if r[0] < 58], buste, (0, 0, None), TRAIT, .8))
        s.L.append(([buste((r[1]+r[2]+pans[1]*max(0, min(1, (66-r[0])/32))+.1, 1.5, r[0])) for r in interp(MANTEAU, 5) if r[0] < 108 and (r[0] > 58 or not assis)], buste, (0, 0, None), OCRE, .8))


class Vue:
    def __init__(s, yaw=0, haut=6, sol=None):
        s.a, s.b, s.sol = rad(yaw), rad(haut), sol
    def __call__(s, P):
        f, l, h = P
        if s.sol: v, k = s.sol; f, l, h = f+h*k*math.cos(rad(v)), l+h*k*math.sin(rad(v)), 0
        x = l*math.cos(s.a)+f*math.sin(s.a); d = f*math.cos(s.a)-l*math.sin(s.a); return x, -(h*math.cos(s.b)+d*math.sin(s.b)), h*math.sin(s.b)-d*math.cos(s.b)
    def forme(s, pieces):
        o = []
        for T in pieces:
            Q = [[s(x)[:2] for x in t] for t in T]; o += [MultiPoint(a+b).convex_hull for a, b in zip(Q, Q[1:])]
        return unary_union([x.buffer(.01) for x in o])


def chemin(F, doux=.35, trous=6):
    """Une forme en tracé SVG, les creux et les pointes à peine arrondis, comme découpés au canif."""
    if F.is_empty: return ''
    F = F.buffer(doux).buffer(-2*doux).buffer(doux).simplify(.03); G = getattr(F, 'geoms', [F]); trou = lambda r: Polygon(r).area > trous
    return ''.join('M'+'L'.join('%.2f %.2f' % c[:2] for c in r.coords)+'Z' for q in G if q.area > .15 for r in [q.exterior, *filter(trou, q.interiors)])


def silhouette(c, v): return unary_union([v.forme(x) for x in c.P.values()])


def homme(yaw=0, haut=6, pose='debout', cycle=None, lum='#f6ead0', vers=(1.5, -.8), traits=1, encre=NOIR, devant=None, **k):
    """Le noir, un filet de lumière d'un seul côté, et quelques traits qui séparent la tête, le col et les manches."""
    c = Corps(pose, cycle, **k); v = Vue(yaw, haut); F = {n: v.forme(x) for n, x in c.P.items()}
    if pose in ('genoux', 'terre'): F = {n: G.intersection(Polygon([(-300, -300), (300, -300), (300, 1.5), (-300, 1.5)])) for n, G in F.items()}
    tout = unary_union(list(F.values())); lum = lum if CONTOUR else None
    P = lambda d, t: f'<path d="{d}" fill="{t}"/>' if d else ''
    s = P(chemin(affinity.translate(tout, *vers).union(tout)), lum) if lum else ''; s += P(chemin(tout), encre)
    if not traits or (not CONTOUR and haut < 50): return s
    pres = {n: sum(v(p_)[2] for T in x for t in T for p_ in t)/sum(len(t) for T in x for t in T) for n, x in c.P.items()}
    pres['cheveux'] = max(pres['cheveux'], pres['tete'])+.1; pres['tete'] = pres['cheveux']-.05
    if haut < 50: pres['col'] = pres['tete']+(1 if math.cos(rad(yaw)) > -.2 else -1)
    fait = Polygon(); dx, dy = vers; n_ = math.hypot(dx, dy) or 1; dx, dy = dx/n_*.95, dy/n_*.95; coeur = tout.buffer(-.5); plis = []
    for n in sorted(F, key=pres.get):                       # du plus loin au plus près : le bord éclairé de chaque pièce posée sur les autres
        G = F[n]; plis = [x.difference(G) for x in plis]
        if n in ('col', 'cheveux', 'bras+1', 'bras-1', 'cuisse+1', 'cuisse-1'): plis.append(G.difference(affinity.translate(G, -dx, -dy)).intersection(fait).intersection(coeur))
        fait = fait.union(G)
    s += ''.join(P(chemin(x, .08), TRAIT) for x in plis if x.area > 1.3)
    if haut >= 50: s += P(chemin(F['cheveux'].buffer(-.7)), TON)
    noms = list(F)
    for pts, T, ctr, col, w in c.L:                          # un trait n'apparaît que s'il est sur la face qu'on voit
        crane_ = ctr[2] is not None; dessus = [n for n in noms if pres[n] > pres['cheveux' if crane_ else 'manteau']]; cache = unary_union([F[n] for n in dessus]) if dessus else Polygon()
        o = []
        for q in pts:
            if crane_: o.append(v(q)[2] > v(T((-.8, 0, 128)))[2]+2.4)
            else: o.append(v(q)[2] > v((T((0, 0, 60))[0] if pose != 'assis' else q[0]-(5 if col == OCRE else -5), 0, q[2]))[2]+4)
        seg = [v(q)[:2] for q, ok in zip(pts, o) if ok]
        if len(seg) < 3: continue
        L = LineString(seg).intersection(coeur.buffer(-.4)).difference(cache.buffer(.6))
        for g_ in getattr(L, 'geoms', [L]):
            if g_.length > 2: X = list(g_.coords); s += f'<path d="M{"L".join("%.2f %.2f" % x[:2] for x in X)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
    if devant:                                              # (côté, svg) : un objet posé sur lui, puis ce bras par-dessus (la hache dans le dos, la table)
        G = F['bras%+d' % devant[0]]; s += devant[1]+P(chemin(affinity.translate(G, *vers).union(G)), lum)+P(chemin(G), encre)
    return s


def bicorne(lum='#f6ead0', vers=(1.5, -.8), encre=NOIR, k=.066):
    """Le bicorne de l'épisode, vu de dos ou de face, posé sur sa tête ; même repère que homme()."""
    C = [(-296, 34, 1), (-262, -4), (-206, -52), (-138, -116), (-66, -160), (0, -172), (66, -160), (138, -116), (206, -52), (262, -4), (296, 34, 1), (262, 44), (196, 26), (110, 6), (0, 0), (-110, 6), (-196, 26), (-262, 44)]
    from marche import lissage
    G = Polygon([(x*k, y*k-129.5) for x, y in lissage(C)]); P = lambda F, t: f'<path d="{chemin(F, .1)}" fill="{t}"/>'
    return (P(affinity.translate(G, *vers).union(G), lum) if CONTOUR else '')+P(G, encre)+''.join(f'<path d="M{-262*k*u:.2f} {8*k-129.5:.2f}C{-206*k*u:.2f} {-36*k-129.5:.2f} {-150*k*u:.2f} {-92*k-129.5:.2f} {-74*k*u:.2f} {-122*k-129.5:.2f}" fill="none" stroke="{OCRE}" stroke-width=".7"/>' for u in (1, -1))


def ombre(yaw=0, haut=6, vers=(0, -1), long=1.6, pose='debout', cycle=None, t=NOIR, op=.7, **k):
    """Son ombre couchée au sol. vers : où elle part, vu par nous (vers la droite, vers le fond) ; long : sa longueur pour une hauteur de 1."""
    a = rad(yaw); x, d = vers; vers = math.degrees(math.atan2(x*math.cos(a)-d*math.sin(a), x*math.sin(a)+d*math.cos(a)))
    return f'<path d="{chemin(silhouette(Corps(pose, cycle, **k), Vue(yaw, haut, (vers, long))))}" fill="{t}" opacity="{op}"/>'
