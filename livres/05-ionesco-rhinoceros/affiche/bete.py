"""Livre 05 : le rhinocéros de face, dessin C choisi le 29 décembre, avec une seule corne. Le même aux plans 8, 9, 10, 16 à 19."""
from commun import *

CORPS_F = [(-256, -300), (-236, -450), (-160, -566), (-40, -618), (60, -612), (170, -556), (240, -440), (256, -300), (196, -190), (0, -140), (-196, -190)]
TETE_F = [(0, -226), (58, -220), (100, -180), (112, -120), (92, -60), (80, -10), (104, 50), (110, 104), (84, 142), (40, 154), (0, 150), (-40, 154), (-84, 142), (-110, 104), (-104, 50), (-80, -10), (-92, -60), (-112, -120), (-100, -180), (-58, -220)]
CORNE_F = 'M-57 92C-54 20 -50 -50 -46 -100Q-42 -168 -20 -212C0 -150 45 -20 57 92Q0 124 -57 92Z'
def paires(L): return ''.join(ride(sg*a, b, sg*d, e, sg*h, k, w, c) for sg in (-1, 1) for a, b, d, e, h, k, w, c in L)


@lru_cache(None)
def corps_face():
    """Le corps, sans les pattes de devant : 620 de haut, origine au sol."""
    d = lisse(CORPS_F); s = p(d, JA)+clip(d, p('M70 -900C130 -600 50 -400 90 200H900V-900Z', JO)+paires(((222, -456, 184, -360, 118, -300, 14, NO), (236, -360, 206, -290, 146, -248, 10, JF), (160, -540, 196, -496, 208, -440, 9, JF), (150, -250, 120, -200, 60, -176, 10, NO))))
    return s+clip(d, p('M-150 -590C-90 -530 90 -530 150 -590L140 -520C70 -470 -70 -470 -140 -520Z', JO)+paires(((150, -588, 80, -532, 0, -530, 9, JF), (142, -520, 70, -474, 0, -472, 9, NO))))


def patte_face(sg, lv=0, ox=0):
    """Une patte de devant ; lv : elle se lève. Ongles clairs, plis au genou."""
    x = lambda v: sg*v+ox; c, o = (JO, JF) if sg > 0 else (JA, JO); h = lambda y: y-lv*min(1, max(0, (y+330)/210)); d = lisse([(x(60), -330), (x(218), -330), (x(204), h(-150)), (x(200), h(-100)), (x(210), h(-40)), (x(218), h(0), 1), (x(84), h(0), 1), (x(92), h(-40)), (x(98), h(-100)), (x(88), h(-160))])
    s = p(d, c)+clip(d, g(f'translate({ox:.1f} {-lv:.1f})', p('M230 -340C176 -260 158 -180 160 20H260V-340Z', o) if sg > 0 else p('M-50 -170C-96 -150 -112 -100 -112 20H-50Z', o)))
    s += ''.join(p(f'M{x(v)-17:.1f} {h(0):.1f}q0 -30 17 -32q17 2 17 32Z', OM, NO, 4) for v in (108, 150, 192))
    return s+''.join(ride(x(a), h(b), x(q), h(e), x(m), h(k), w, JF) for a, b, q, e, m, k, w in ((96, -126, 148, -98, 202, -128, 8), (98, -96, 148, -72, 200, -98, 7), (92, -172, 130, -146, 170, -150, 6)))


def tete_face(clin=1, oreille=0):
    """La tête, 380 de haut, origine au milieu du museau : oreilles hautes, arcades, large mufle, une seule corne."""
    E = lambda c: g(f'rotate({oreille:.1f} 84 -200)', p('M60 -196C36 -240 48 -292 84 -312C124 -302 132 -250 104 -198Z', c)+p('M70 -204C56 -240 64 -278 86 -290C110 -276 112 -244 96 -206Z', NO)+tr('M80 -208Q80 -238 88 -258M90 -206Q96 -230 100 -242', JF, 4))
    d = lisse(TETE_F); s = g('scale(-1 1)', E(JA))+E(JO)+p(d, JA)+clip(d, p('M30 -900C90 -600 10 -400 50 200H900V-900Z', JO))
    s += paires(((26, -206, 66, -196, 92, -150, 10, JF), (60, -150, 92, -160, 108, -128, 9, NO), (64, -86, 86, -74, 96, -86, 7, NO), (58, -66, 78, -52, 88, -60, 5, JF), (76, -20, 66, 14, 84, 46, 9, JF), (20, 122, 56, 136, 92, 112, 9, NO), (0, 128, 14, 130, 28, 124, 9, NO), (40, 142, 60, 144, 76, 134, 5, JF)))
    s += ''.join(g(f'translate({sg*82} -112) scale({sg*.85} .85)', p(f'M-26 6Q0 -26 26 3Q6 {6+18*clin:.1f} -26 6Z', NO)+(el(2, 0, 4.6, 4.6*clin, CR) if clin > .3 else '')) for sg in (-1, 1))
    s += ''.join(p(lisse([(sg*56, 74), (sg*78, 58), (sg*92, 78), (sg*82, 96), (sg*66, 92)]), NO)+ride(sg*50, 64, sg*72, 44, sg*98, 62, 6, JF) for sg in (-1, 1))
    s += p('M-70 82Q0 122 70 82Q72 104 55 110Q0 134 -55 110Q-72 104 -70 82Z', JF)+p(CORNE_F, CR)+clip(CORNE_F, p('M-20 -216C0 -100 12 20 4 130H80V-216Z', OM)+''.join(ride(-61, 84-i*25, 0, 117-i*24, 61, 84-i*25, 6.8-i*.8, JF) for i in range(5))+tr('M-37 10C-37 -40 -34 -90 -30 -122', '#fffaf0', 6))
    return s
