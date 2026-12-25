"""Les deux sœurs, en volume comme Raskolnikov : le même dessin sous tous les angles, tout noir, un seul signe chacune.
    usuriere_(yaw, torse)  : voûtée, chignon bas, foulard rouge noué au cou        lizaveta_(yaw, torse) : grande, fichu noué sous le menton, panier
    yaw : 0 de dos, 90 profil vers la droite, -90 vers la gauche ; torse : les épaules tournées vers nous. Repère : le sol entre les pieds."""
import math
from raskolnikov import Vue, VISAGE, NEZ, OREILLES, NOIR, anneau, interp, chemin, rad
from shapely.ops import unary_union
def boule(c, r, n=5): return [[(c[0]+r[0]*math.cos(t)*math.cos(v), c[1]+r[1]*math.sin(t)*math.cos(v), c[2]+r[2]*math.sin(v)) for t in [i*math.pi/10 for i in range(20)]] for v in [-1.5+3*k/n for k in range(n+1)]]
def corde(P, R): return [[(p[0]+r*x, p[1]+r*y, p[2]+r*z) for x, y, z in ((1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1),(.6,.6,.5),(-.6,.6,.5),(.6,-.6,.5),(-.6,-.6,.5),(.6,.6,-.5),(-.6,.6,-.5),(.6,-.6,-.5),(-.6,-.6,-.5))] for p, r in zip(P, R)]
JUPE = [(0, 0, 20.5, 25, 22.6, 0), (6, 0, 20.4, 25, 22.4, 0), (22, 0, 18.8, 23.4, 21, 0), (40, 0, 16, 20, 18.6, 0), (54, 0, 12.6, 16, 15.8, 0), (63, 0, 10, 11.6, 13, 0), (70, 0, 8, 8.4, 10, 0), (76, 0, 7.8, 7.4, 9.6, 0)]
def femme(vieille):
    P = {}; pen, av, bas = (.02, 7.5, 5.5) if vieille else (.05, 1.6, 0)          # le dos voûté, la tête en avant, la tête plus basse
    def dos(p):                                                               # la colonne s'incline à partir de la taille
        f, l, h = p; u = max(0, min(1.25, (h-72)/40)); return f+av*u*u, l, h-bas*u*u
    def tete(p): f, l, h = p; r = h-113; a = pen; f, h = f*.94, 113+r*.94; r = h-113; return dos((f*math.cos(a)+r*math.sin(a), l*.94, 113+r*math.cos(a)-f*math.sin(a)))
    A = lambda T, g_, n=4: [[g_(x) for x in anneau(r, 36)] for r in interp(T, n)]
    P['jupe'] = [A(JUPE, dos)]
    # le buste et les bras croisés sous le châle : des épaules tombantes, un bord qui s'évase
    r_ = 1.08 if vieille else .93
    P['chale'] = [A([(60, .6, 13*r_, 12.6*r_, 16.0*r_, .22), (66, 1.2, 13.4*r_, 11.6*r_, 16.2*r_, .18), (76, 1.6, 12.8*r_, 10.6*r_, 15.8*r_, .08), (87, 1, 10.8*r_, 10.8*r_, 15.4*r_, .04), (95, 0, 8.8*r_, 10.6*r_, 14.6*r_, 0), (101, -.6, 7, 8.8, 12.2, 0), (105.5, -.8, 5.4, 6.6, 8.4, 0), (110, -.6, 4.2, 4.6, 5, 0), (114, -.2, 3.9, 4.2, 4.4, 0)], dos)]
    nez = [(h, c, dv*(1.12 if vieille else 1.12), dr, l, p) for h, c, dv, dr, l, p in NEZ]
    P['tete'] = [A(VISAGE if vieille else [(h, c, dv*(.9 if h < 121 else 1), dr, l*.94, p) for h, c, dv, dr, l, p in VISAGE], tete), A(nez, tete)]
    if vieille:                                                               # cheveux tirés, raie au milieu, chignon bas sur la nuque
        P['cheveux'] = [A([(121, -3.8, 1.6, 4.4, 6.2, 0), (124, -2.4, 2.2, 6.6, 7.6, 0), (128, -1.4, 4.6, 8.4, 8.2, 0), (132, -.8, 8.3, 8.6, 7.7, 0), (135, -.8, 6.4, 7, 5.9, 0), (136.8, -.9, 3.8, 4.4, 3.5, 0), (137.5, -1, 1, 1.2, 1, 0)], tete), [[tete(x) for x in t] for t in boule((-7.6, 0, 138.6), (4.9, 5.1, 4.8), 8)], [[tete(x) for x in t] for t in corde([(-4, 0, 134), (-7, 0, 137.4)], [4.4, 3.8])]]
        # le foulard : un tour souple autour du cou, un nœud devant, deux pans courts
        P['pointe'] = [[[dos((f_, l*w, h)) for l in (-1, 0, 1) for f_ in (g_, g_+2)] for h, g_, w in ((108, -8.6, 7), (103, -11.6, 9.6), (97, -12.6, 6), (89, -12.8, .8))]]
        P['foulard'] = [A([(103.4, -.4, 9.4, 9.8, 11.4, .10), (106.4, -.6, 8.6, 8.6, 9.6, .16), (110, -.6, 7, 7.4, 7.6, .20), (113.4, -.6, 6.4, 7.2, 7, .24), (115.4, -.6, 5.4, 6.2, 6, .26)], dos), [[dos(x) for x in t] for t in boule((8.6, 0, 105.2), (2.6, 3, 2.6), 6)]]+[[[dos(x) for x in t] for t in corde([(8.8, 0, 104.6), (11, s*2.6, 99.4), (11.6, s*4.4, 93.4)], [1.6, 2.2, 1.0])] for s in (1, -1)]
    else:                                                                     # le fichu : il épouse le crâne, couvre la nuque, se noue sous le menton
        P['cheveux'] = [A([(117, -3.6, 3.4, 6, 6, 0), (119.4, -3, 4.4, 7.4, 7.8, 0), (123, -2.4, 3.8, 8.6, 8.6, 0), (127, -1.6, 4.2, 9.2, 8.8, 0), (131, -.8, 7.4, 9.3, 8.5, 0), (134.6, -.8, 7.6, 8, 7, 0), (137.2, -1, 5, 5.6, 4.6, 0), (138.6, -1.2, 1.4, 1.8, 1.4, 0)], tete), [[tete(x) for x in t] for t in corde([(4.2, 0, 115.6), (-1.6, 0, 118)], [1.3, 4.6])],
                        [[tete((a, l*w, h)) for a in (-2, b) for l in (-1, 1)]+[tete((b-1, 0, h))] for h, b, w in ((126, -10, 7.6), (120, -10.6, 8.2), (114, -11.6, 7.8), (108.6, -12.8, 5.2), (103.6, -13.8, 1))]]
    return P
def silhouette_(vieille, yaw, torse=0, haut=5, encre=NOIR, rouge='#c8182c', ombre='#8f1526'):
    P = femme(vieille); v = Vue(yaw, haut); vt = Vue(yaw+torse, haut); t = lambda d, c: f'<path d="{d}" fill="{c}"/>'
    # la tête garde son angle ; le corps tourne sous elle, autour du cou
    F = {n: (v if n in ('tete', 'cheveux') else vt).forme(x) for n, x in P.items()}; from shapely import affinity
    c = lambda w: w((7.5 if vieille else 1.6, 0, 108))[:2]; a, b = c(v), c(vt); F = {n: affinity.translate(G, 0, 0) if n in ('tete', 'cheveux') else affinity.translate(G, a[0]-b[0], a[1]-b[1]) for n, G in F.items()}
    s = t(chemin(unary_union([G for n, G in F.items() if n not in ('foulard', 'pointe')]), .5), encre)
    if vieille:
        face = math.cos(rad(yaw+torse)) < .35; F['foulard'] = vt.forme(P['foulard'] if face else P['foulard'][:1]+P['pointe']); F['foulard'] = affinity.translate(F['foulard'], a[0]-b[0], a[1]-b[1])      # de dos, la pointe du foulard ; de face, le nœud
        G = F['foulard']; s += t(chemin(G, .5), rouge)
        s += t(chemin(unary_union([F['tete'], F['cheveux']]), .5), encre)
    return s
def usuriere_(yaw=90, torse=0, **k): return silhouette_(1, yaw, torse, **k)
def lizaveta_(yaw=-90, torse=0, **k): return silhouette_(0, yaw, torse, **k)
