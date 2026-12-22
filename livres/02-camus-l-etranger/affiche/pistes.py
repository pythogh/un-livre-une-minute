"""Livre 2 · esquisses fixes sans corps entier : Meursault n'est qu'une ombre. python3 …/pistes.py"""
from pilotes import *
from affiche import image
BUSTE = [(2, -58), (-25, -52), (-41, -32), (-43, -9), (-50, 7), (-43, 13), (-42, 25), (-39, 38), (-26, 48), (-10, 48), (-8, 78), (-40, 100), (-92, 122), (-112, 170), (-120, 420, 1), (140, 420, 1), (132, 176), (108, 118), (52, 96), (36, 72), (35, 44), (48, 18), (50, -14), (35, -46)]
def buste(c): return L_(BUSTE, c, 14)


def e2():
    s = fond(JA)
    for i, b in enumerate(range(0, 360, 15)):
        u, v = S(math.radians(b)), C(math.radians(b)); q0 = .88 if i % 3 == 0 else .93
        s += tr(f'M{540+700*u*q0:.0f} {660-700*v*q0:.0f}L{540+700*u:.0f} {660-700*v:.0f}', JF, 20 if i % 3 == 0 else 10)
    pap = 'M190 150H890V1090H190Z'
    q = g('translate(20 26)', p(pap, JF))+p(pap, '#fffaf0')+p('M190 150H890V236H190Z', BL)+p('M220 176h150v14h-150ZM220 204h96v10h-96Z', PAP)
    q += tr('M190 620H890', SAB, 5)+tr('M540 236V1090', SAB, 5)
    om = 'translate(700 700) rotate(-13) skewX(-10) scale(4.3 4.6)'
    q0 = g('rotate(-5 540 640)', q); s += q0+g(om, buste(BF))
    tx = ''.join(f'<text x="250" y="{y}" font-family="Liberation Mono" font-weight="bold" font-size="54" fill="{c}">{a}</text>' for y, a, c in ((350, 'MÈRE DÉCÉDÉE.', INK), (450, 'ENTERREMENT', INK), (520, 'DEMAIN.', INK)))
    return s+g('rotate(-5 540 640)', tx)


def e17():
    s = fond(JA)+grains(-40, 1120, 20, 1400, 70, 3, JO)
    s += L_([(540, -60, 1), (490, 130), (570, 330), (500, 560), (520, 760), (640, 960), (840, 1090), (1140, 1150, 1), (1140, -60, 1)], INK)
    s += L_([(800, -60, 1), (770, 60), (860, 120), (1000, 90), (1140, 190, 1), (1140, -60, 1)], BN)
    s += g('translate(850 360) rotate(-7) scale(2.7)', buste(PAP))
    s += g('translate(215 850) rotate(7) scale(-2.7 2.7)', buste(BF))
    return s


def e21():
    s = fond(NUIT)
    s += g('translate(500 470) scale(.36)', el(0, 0, 1000, 1000, JA)+''.join(trou(i, 60) for i in range(5)))
    s += p('M-10 880H1100V1400H-10Z', '#1b5aa6')+vagues(3, 890, 1010, '#6f9fd8')
    # le corps couché devient la côte : tête à droite, poitrine, genou ; il sort du cadre à gauche
    c = [(-60, 990, 1), (60, 890), (150, 830), (215, 846), (290, 960), (380, 1034), (470, 1016), (580, 950), (690, 936), (770, 980), (812, 1040), (870, 1096), (930, 1130, 1), (930, 1300, 1), (-60, 1300, 1)]
    v = g('translate(916 1040) rotate(84) scale(1.55)', L_(TETE, PAP, 14)); s += L_(c, PAP, 12)+v
    s += p('M-10 1160Q300 1140 620 1146T1100 1112V1400H-10Z', JF)+tr('M-10 1160Q300 1140 620 1146T1100 1112', '#9c6400', 7)+grains(-40, 1120, 1210, 1400, 22, 3, '#9c6400')
    return s


if __name__ == '__main__':
    import sys; sys.path.insert(0, 'livres/04-dostoievski-crime-et-chatiment/recomposition')
    from matiere import imprimee
    out = Image.new('RGB', (3*720+40, 906), '#ffffff')
    for k, f in enumerate((e2, e17, e21)): out.paste(Image.fromarray(imprimee(image(f()), 0).astype('uint8')).resize((720, 906), Image.LANCZOS), (k*740, 0))
    out.save('out/camus-esquisses.jpg', quality=93)
