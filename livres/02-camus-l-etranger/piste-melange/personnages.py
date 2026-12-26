"""Meursault et Marie : les silhouettes en volume du mélange du livre 4 (homme et sonia), rhabillées pour Alger. Un seul modèle chacun, que l'on tourne.
Lui : veste courte, cheveux courts ; au bain, torse nu. Elle : chignon, robe ou maillot clair. Toujours une silhouette pure, sans filet de lumière."""
import math, sys
from pathlib import Path
L4 = Path(__file__).resolve().parents[2]/'04-dostoievski-crime-et-chatiment/pistes-lumiere'; sys.path.insert(0, str(L4))
import raskolnikov as R, femmes as F
from shapely.ops import unary_union
from shapely import affinity
NOIR = '#0e101a'
VESTE = [(51, 0, 9.6, 10.6, 14.6, 0), (57, 0, 9.2, 10.2, 14.0, 0)]+[r for r in R.MANTEAU if r[0] > 60]
TORSE = [(51, 0, 7.4, 8.6, 11.4, 0), (60, 0, 7.4, 8.0, 10.6, 0), (72, 0, 7.4, 7.6, 10.6, 0), (84, .2, 8.4, 8.6, 12.2, 0), (94, 0, 8.6, 9.6, 14.2, 0), (100, -.6, 7.2, 9, 13.6, 0), (104.4, -1, 5.8, 7.2, 10, 0), (108, -1, 4.8, 5.6, 6.4, 0), (112, -.8, 4.4, 5, 5, 0)]
COL = [(106.5, -.8, 6.0, 7.0, 7.8, .10), (110, -.8, 5.8, 6.4, 6.6, .16), (113, -.8, 5.6, 6.2, 6.0, .20)]
COURTS = [((6, 1.8, 134), (10.0, 2.2, 133.8), (10.8, 2.8, 131.0), 2.0), ((6, -1.6, 134.2), (9.6, -2.2, 133.6), (9.8, -3.0, 132.0), 2.0), ((-2, 1.5, 135), (-5.4, 2.0, 136.2), (-8.6, 2.6, 134.6), 1.5)]
CHEV = [(120.6, -4.6, 2.0, 3.6, 5.6, 0), (122.6, -3.8, 2.6, 5.2, 6.8, 0), (125, -2.6, 2.4, 6.8, 7.4, 0), (128, -1.8, 3.8, 7.6, 7.8, 0), (131, -1.0, 7.6, 8.6, 8.0, 0), (133.6, -.6, 8.8, 8.4, 7.6, 0), (135.6, -.4, 7.4, 6.8, 6.2, 0), (137, -.4, 4.2, 4, 3.8, 0), (137.5, -.4, 1.4, 1.4, 1.4, 0)]
_garde = {n: getattr(R, n) for n in ('MANTEAU', 'COL', 'MECHES', 'CHEVEUX')}
def lui(yaw=0, bain=0, encre=NOIR, **k):
    """yaw : 0 de dos, 90 profil vers la droite, -90 vers la gauche."""
    R.MANTEAU, R.COL, R.MECHES, R.CHEVEUX = TORSE if bain else VESTE, [(108, -.8, 4.6, 5, 5.2, 0), (110, -.8, 4.5, 5, 5, 0)] if bain else COL, COURTS, CHEV
    if bain: k.setdefault('bras', {0: 0})
    try: return R.homme(yaw=yaw, encre=encre, traits=0, **k)
    finally: [setattr(R, n, v) for n, v in _garde.items()]
def calecon(yaw=0, c='#5d8dc2', haut=6):
    v = R.Vue(yaw, haut); return f'<path d="{R.chemin(v.forme([[[x for x in R.anneau(r, 36)] for r in R.interp([(43, 0, 7.6, 8.4, 12, 0), (52, 0, 7.9, 9, 12, 0), (61, 0, 7.6, 8.2, 11, 0)], 4)]]))}" fill="{c}"/>'
def lui_nage(yaw=0, encre=NOIR, haut=5):
    """Dans l'eau jusqu'aux épaules : la même tête, des épaules nues."""
    R.MANTEAU, R.COL, R.MECHES, R.CHEVEUX = TORSE, [(108, -.8, 4.6, 5, 5.2, 0), (110, -.8, 4.5, 5, 5, 0)], COURTS, CHEV
    try: P = R.Corps('debout', None).P
    finally: [setattr(R, n, v) for n, v in _garde.items()]
    v = R.Vue(yaw, haut); ep = [[x for x in R.anneau(r, 36)] for r in R.interp([(60, 0, 8, 8.6, 13, 0), (78, 0, 9, 9.6, 17.4, 0), (88, 0, 9.2, 10.4, 19.2, 0), (95, -.2, 8.6, 10.4, 19, 0), (100, -.6, 7.4, 9.2, 16.4, 0), (103.6, -.9, 6.2, 7.4, 11, 0), (107, -1, 5.2, 6, 7.2, 0), (111, -.9, 4.7, 5.2, 5.6, 0)], 4)]
    return f'<path d="{R.chemin(unary_union([v.forme(P[n]) for n in ("cou", "tete", "cheveux")]+[v.forme([ep])]), .7)}" fill="{encre}"/>'
def elle(yaw=-90, bain=0, clair='#f6ead0', encre=NOIR, haut=5):
    """Le même corps que Sonia ; robe claire courte, ou maillot clair au bain."""
    P = F.sonia(); v = R.Vue(yaw, haut); A = lambda T: [[x for x in R.anneau(r, 36)] for r in R.interp(T, 4)]
    corps = [(40, 0, 8.4, 9.4, 12.6, 0), (52, 0, 8.6, 9.8, 13.2, 0), (62, .2, 7.4, 8, 10.6, 0), (70, .4, 6.8, 6.8, 9.2, 0), (80, .8, 8.4, 7.2, 10.4, 0), (90, .6, 8.6, 8.2, 11.8, 0), (96, -.2, 7.2, 8.4, 13.6, 0), (100.4, -.6, 5.6, 7, 11, 0), (103.4, -.6, 4.6, 5.4, 7, 0), (107, -.4, 4.2, 4.6, 4.9, 0), (115, 0, 4.1, 4.4, 4.5, 0)]
    G = {'corps': v.forme([A(corps)]), 'tete': v.forme(P['tete']), 'cheveux': v.forme(P['cheveux'])}; t = lambda q, c: f'<path d="{R.chemin(q, .4)}" fill="{c}"/>' if not q.is_empty else ''
    maillot = v.forme([A([(40, 0, 8.7, 9.7, 12.9, 0), (62, .2, 7.7, 8.3, 10.9, 0), (70, .4, 7.1, 7.1, 9.5, 0), (80, .8, 8.7, 7.5, 10.7, 0), (91, .6, 8.9, 8.5, 12, .06)])]) if bain else v.forme([A([(24, 0, 14, 16, 18, 0), (44, 0, 10.4, 12, 14.6, 0), (62, .2, 7.7, 8.3, 10.9, 0), (70, .4, 7.1, 7.1, 9.5, 0), (80, .8, 8.7, 7.5, 10.7, 0), (90, .6, 8.9, 8.5, 12.1, 0), (97, -.2, 7.1, 8.3, 12.3, 0), (101, -.6, 5.8, 7, 9.4, 0)])])
    jambes = '' if bain else ''.join(f'<path d="M{x-3.4} -28H{x+3.4}L{x+2.2} -5L{x+3} 0H{x-4}L{x-2.4} -5Z" fill="{encre}"/>' for x in (-4.6, 4.6))
    return jambes+t(unary_union(list(G.values())), encre)+t(maillot, clair)+t(unary_union([G['tete'], G['cheveux']]), encre)
def gardien(yaw=-90, encre=NOIR): return ''.join(f'<path d="M{x-5} -34H{x+5}L{x+4} -5L{x+4+3*(yaw>0)} 0H{x-5-4*(yaw<0)}L{x-4} -5Z" fill="{encre}"/>' for x in (-5, 5))+F.juge_(yaw, encre=encre)
