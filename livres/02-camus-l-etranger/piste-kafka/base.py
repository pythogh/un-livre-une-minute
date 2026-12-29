"""Livre 2 · piste dans la manière du livre 1 (images fixes) : couleurs, matière, personnages. Tout est dessiné pour ce livre.
Un objet qui dit deux choses, une grande diagonale d'ombre, beaucoup de noir, des rayures."""
import math, random, sys
from functools import lru_cache
import numpy as np
from affiche import *
JA, JO, JF, BRUN = '#ffb612', '#ec9d00', '#b97400', '#5a3508'
BL, BF, BN, CIEL = '#1f6fc4', '#154a86', '#0b2145', '#8fb8ea'
PAP, CR, SAB, INK, COUT = '#f7ecd2', '#fffaec', '#e4d0a0', '#241e21', '#51474a'
S, C = math.sin, math.cos
def rect(x, y, w, h, c): return p(f'M{x} {y}h{w}v{h}h{-w}Z', c)
def souple(P, c, n=8): return p(poly(lissage(P, n)), c)
def texte(x, y, m, h, c, e=0, f='Liberation Serif', a='middle'): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="{f}" font-weight="bold" font-size="{h}" letter-spacing="{e}" fill="{c}">{m}</text>'
def motif(x, y, c, k=1):
    """Le papier peint : un petit soleil et deux feuilles d'olivier."""
    return g(f'translate({x} {y}) scale({k})', el(0, -14, 11, 11, c)+''.join(tr(f'M{18*C(a):.1f} {-14+18*S(a):.1f}L{27*C(a):.1f} {-14+27*S(a):.1f}', c, 5) for a in np.linspace(0, 2*math.pi, 9)[:-1])+tr('M0 18V48', c, 5)+p('M0 44Q-30 40 -34 16Q-6 18 0 44Z', c)+p('M0 44Q30 40 34 16Q6 18 0 44Z', c))
@lru_cache(None)
def mur(c, m, x0=-60, x1=1140, y0=0, y1=1400, k=.9):
    s = rect(x0, y0, x1-x0, y1-y0, c)
    for j, y in enumerate(range(y0+60, y1, 150)):
        for x in range(x0+50+(75 if j % 2 else 0), x1, 150): s += motif(x, y, m, k)
    return s
def fumee(P, c=CR, w=16):
    """Un ruban de fumée, plein au milieu, fin aux bouts."""
    Q = np.array(lissage([(*P[0], 1), *P[1:-1], (*P[-1], 1)], 12)[:12*(len(P)-1)+1]); n = len(Q); D = np.gradient(Q, axis=0); D /= np.hypot(*D.T)[:, None]+1e-6; N = np.c_[-D[:, 1], D[:, 0]]; e = np.array([w*S(math.pi*(i/(n-1))**.8)**.7/2+.8 for i in range(n)])[:, None]
    return p(poly([*map(tuple, Q+N*e)]+[*map(tuple, (Q-N*e)[::-1])]), c)
def cigarette(x, y, l, a=0, k=1): return g(f'translate({x} {y}) rotate({a}) scale({k})', rect(0, -9, l*.3, 18, JO)+rect(l*.3, -9, l*.62, 18, CR)+rect(l*.92, -9, l*.08, 18, COUT)+rect(l*.88, -9, l*.05, 18, JA)+tr(f'M{l*.3} 5H{l*.86}', SAB, 5))


# ------------------------------------------------------------ les gens : profil vers la droite, pieds en (0, 0), 700 de haut
def tete(c=INK, nez=1): return p(f'M-40 -678C-20 -716 40 -714 50 -678L52 -652L{52+17*nez:.0f} -630L54 -622L57 -609L50 -604L51 -590C50 -574 26 -572 14 -574L16 -540H-34L-36 -596C-58 -616 -60 -652 -40 -678Z', c)
def bras(P, w, c, manche=None, u=.5, bord=None):
    """Épaule, coude, main : même épaisseur, la main au bout. manche : couleur jusqu'à la fraction u de l'avant-bras ; bord : manchette."""
    (a, b), (c0, d), (e, f) = P; s = fil(P, c, w)+el(e, f, w*.52, w*.52, c)
    if manche: s += fil([(a, b), (c0, d), (mix(c0, e, u), mix(d, f, u))] if u > 0 else [(a, b), (mix(a, c0, 1+u), mix(b, d, 1+u))], manche, w*1.16)
    if bord: k = .86; s += fil([(mix(c0, e, k-.06), mix(d, f, k-.06)), (mix(c0, e, k), mix(d, f, k))], bord, w*1.05)
    return s
def jambes(pas=0, c=INK, fil_=COUT):
    q = p(f'M-50 -350H48L{46-10*pas} -190L{44+60*pas} -14L{-6+60*pas} -14L{4+10*pas} -190L-4 -300L{-10-20*pas} -180L{-6-70*pas} -14L{-56-70*pas} -14L{-56-24*pas} -190Z', c)
    for x in (44+60*pas, -6-70*pas): q += p(f'M{x-52} -20H{x-2}L{x+34} -8Q{x+40} 0 {x+30} 2H{x-52}Z', c)
    return q+tr(f'M{22} -300L{24+24*pas:.0f} -60', fil_, 4)
def meursault(B, pas=0, dessus=''):
    """Chemise bleue à manches courtes, col ouvert, le brassard noir du deuil. B : [épaule, coude, main]."""
    s = jambes(pas)+tete()+p('M-34 -560L20 -560C50 -548 60 -500 56 -430L50 -340H-52C-66 -430 -70 -536 -34 -560Z', BL)+p('M-34 -560C-70 -536 -66 -430 -52 -340H-24C-40 -430 -40 -520 -16 -560Z', BF)+p('M-36 -566L22 -566L34 -532L8 -548L-30 -546Z', CR)+rect(-53, -350, 104, 14, INK)+rect(30, -351, 18, 16, JA)
    s += dessus+bras(B, 34, INK, BL, -.12); (a, b), (c, d), _ = B; an = math.degrees(math.atan2(d-b, c-a)); return s+g(f'translate({mix(a, c, .52):.1f} {mix(b, d, .52):.1f}) rotate({an:.1f})', rect(-13, -21, 26, 42, INK))
def monsieur(B=None, pas=0, acc=JA, coiffe='feutre', col=CR, ventre=0, manteau=1, moustache=None, boutons=True):
    """Un homme en noir : un filet de couleur dans le dos, des boutons, un col."""
    v = 30*ventre; s = jambes(pas)+tete()
    s += p(f'M-36 -562L22 -562C{52+v*.5} -546 {64+v} -470 {60+v} -400L{66+v*.6} {-190 if manteau else -330}H-66C-74 -330 -78 -530 -36 -562Z', INK)
    s += tr(f'M-58 -520C-72 -440 -68 -330 -60 {-200 if manteau else -340}', acc, 7)+p('M-37 -570L22 -570L30 -544L-32 -544Z', col)
    if boutons: s += ''.join(el(44+v*.9-6*(i == 0), -490+66*i, 7, 7, acc) for i in range(4))
    if moustache: s += p('M36 -618Q58 -622 74 -600Q52 -598 36 -608Z', moustache)
    if coiffe == 'feutre': s += p('M-74 -672Q0 -652 84 -676L80 -664Q0 -640 -72 -660Z', INK)+p('M-48 -668C-50 -740 -20 -752 4 -738C30 -752 54 -734 54 -670Z', INK)+p('M-49 -690Q4 -676 54 -692V-672Q4 -656 -48 -670Z', acc)
    if coiffe == 'casquette': s += p('M-52 -668C-54 -724 40 -736 52 -680L96 -662Q60 -654 -52 -662Z', INK)+tr('M-46 -672Q0 -662 50 -676', acc, 6)
    return s+(bras(B, 38, INK, None, 0, CR) if B else '')
def dame(B=None, robe=INK, acc=JA, chignon=True, ch=None):
    s = tete(nez=.8)+(el(-56, -664, 28, 26, INK) if chignon else p('M-46 -690C-86 -670 -84 -590 -66 -566L-24 -570L-20 -660Z', INK))
    s += p('M-34 -560L18 -560C44 -540 52 -480 40 -420L36 -380C60 -260 92 -140 100 -70H-104C-92 -160 -64 -280 -44 -380C-60 -440 -64 -530 -34 -560Z', robe)+rect(-34, -78, 22, 70, INK)+rect(16, -78, 22, 70, INK)+p('M-36 -14H-6L20 -2H-36ZM14 -14H44L70 -2H14Z', INK)+(tr('M-46 -386Q0 -372 40 -386', acc, 10) if acc else '')
    return s+(bras(B, 30, INK) if B else '')
