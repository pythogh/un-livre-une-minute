"""Livre 2 · quatre plans en ligne (2, 6, 15, 22), même composition, redessinés dans la manière du livre 1.
PYTHONPATH=outils python3 …/piste-kafka/plans.py → out/camus-kafka-plans/NN.jpg et la feuille avant / après."""
import re
from base import *
def ombre(s, c): return re.sub(r'(fill|stroke)="#[0-9a-fA-F]{6}"', rf'\1="{c}"', s)
def contour(d, f, w=8): return p(d, f, INK, w)


def fen(x, y, w, h, arc=0, volet=0):
    d = f'M{x} {y+h}V{y+(w/2 if arc else 0)}'+(f'A{w/2} {w/2} 0 0 1 {x+w} {y+w/2}' if arc else f'H{x+w}')+f'V{y+h}Z'; s = contour(d, BF, 6)+rect(x-8, y+h, w+16, 9, INK)
    return s+(''.join(contour(f'M{a} {y}h{w*.42:.0f}v{h}h{-w*.42:.0f}Z', BL, 5)+''.join(tr(f'M{a+5} {y+j}h{w*.42-10:.0f}', INK, 4) for j in range(14, int(h)-6, 14)) for a in (x-w*.42-3, x+w+3)) if volet else '')
def q2():
    """La place : la ville au fond, le cadran, son ombre pour aiguille."""
    s = rect(-10, -10, 1100, 700, BL)+p('M-20 -20H1100V60L-20 460Z', BN, op=.34)+el(790, 196, 138, 138, JA)+f'<circle cx="790" cy="196" r="160" fill="none" stroke="{JA}" stroke-width="7"/>'
    for x, y, w, c, o in ((-20, 250, 190, PAP, SAB), (150, 150, 200, CR, SAB), (330, 214, 150, PAP, SAB), (600, 236, 170, CR, SAB), (750, 300, 190, PAP, SAB), (920, 210, 200, CR, SAB)):
        s += contour(f'M{x} 480V{y}h{w}V480Z', c)+rect(x+w*.66, y+5, w*.34-5, 300, o)+contour(f'M{x-8} {y}h{w+16}v-20h{-w-16}Z', c, 7)
    s += contour('M474 480V96H606V480Z', CR)+rect(560, 100, 42, 380, SAB)+contour('M460 100H620V74H460Z', CR, 7)+contour('M500 74V-10H580V74Z', CR, 7)+''.join(p(f'M{x} 128l15 19l-15 19l-15 -19Z', BL) for x in (506, 540, 574))
    s += contour('M176 130A74 74 0 0 1 324 130Z', JA, 7)+tr('M250 56V30', INK, 7)
    s += fen(28, 320, 44, 62, 1)+fen(196, 214, 40, 76, 0, 1)+fen(196, 340, 40, 60, 1)+fen(362, 274, 40, 60, 1)+fen(518, 230, 44, 78, 1)+fen(640, 300, 42, 70, 0, 1)+fen(792, 350, 40, 56, 1)+fen(962, 280, 42, 72, 0, 1)
    s += contour('M-20 424H1100V640H-20Z', PAP)+rect(-20, 428, 1120, 22, CR)+tr('M-20 452H1100', INK, 5)+''.join(p(f'M{x} 600l12 14l-12 14l-12 -14Z', BL) for x in range(6, 1090, 36))+tr('M-20 592H1100', INK, 5)
    for x in (96, 852): s += contour(f'M{x-12} 640V484H{x+144}V640Z', CR, 7)+contour(f'M{x} 640V496H{x+132}V640Z', BL, 6)+tr(f'M{x+66} 496V640', INK, 6)+''.join(rect(a, b, 40, 48, BF) for a in (x+13, x+79) for b in (510, 576))+el(x+56, 572, 5, 5, JA)
    s += clip('M-20 480V250H150V130H330V210H474V-10H606V480Z', p('M-20 -20H1100V60L-20 460Z', BN, op=.34))
    s += rect(-20, 640, 1120, 780, JA)+rect(-20, 636, 1120, 9, INK)+p('M-20 645H1100V700L-20 1130Z', JF, op=.42)
    X, Y, RX, RY = 540, 940, 470, 262
    s += el(X, Y+10, RX, RY, 'none', JF, 26)+el(X, Y, RX, RY, 'none', INK, 15)+''.join(tr(f'M{X+RX*a*S(b):.0f} {Y-RY*a*C(b):.0f}L{X+RX*.93*S(b):.0f} {Y-RY*.93*C(b):.0f}', INK, 20 if i % 3 == 0 else 12) for i, b in enumerate(np.linspace(0, 2*math.pi, 13)[:-1]) for a in ((.74 if i % 3 == 0 else .82),))
    q = meursault([(4, -505), (70, -424), (142, -470)], 0)
    s += f'<g transform="translate({X} {Y}) matrix(.66 0 -.54 -.235 0 0)">{ombre(q+rect(104, -600, 120, 158, INK), INK)}</g>'
    t = g('translate(166 -520) rotate(-8)', rect(-60, -80, 120, 158, CR)+f'<path d="M-54 -74H54V72H-54Z" fill="none" stroke="{INK}" stroke-width="9"/>'+tr('M-32 -44H32', BL, 9)+tr('M-32 -14H18M-32 14H34', INK, 9))
    q = meursault([(4, -505), (70, -424), (142, -470)], 0, t)
    return s+g(f'translate({X} {Y}) scale(.72)', q)


def porteur(x, y, k, **a): return g(f'translate({x} {y}) scale({k})', monsieur(**a))
def q6():
    """Le muret : il fume et boit son café, l'enterrement est derrière lui."""
    s = rect(-10, -10, 1100, 640, BL)+el(836, 300, 128, 128, JA)+f'<circle cx="836" cy="300" r="150" fill="none" stroke="{JA}" stroke-width="7"/>'
    s += p('M-20 -20H1100V40L-20 330Z', BN, op=.42)
    s += contour('M-20 420C120 340 300 330 460 392C640 330 860 330 1100 410V640H-20Z', JO)+contour('M-20 470H1100V860H-20Z', JA)
    s += clip('M-20 474H1100V860H-20Z', ''.join(p(f'M{360+i*46} 474L{360+i*250} 860H{360+i*250+118}L{360+i*46+22} 474Z', JO) for i in range(-14, 18)))       # les sillons
    s += contour('M-20 772C170 764 372 730 452 636C500 580 520 520 528 474H574C574 540 566 620 520 700C460 800 340 838 220 846H-20Z', CR)
    s += g('translate(30 -92) scale(.98)', contour('M14 640H128L152 684H-14Z', INK, 4)+contour('M124 652Q164 590 222 652Z', JF, 6)+tr('M196 646L222 560', INK, 7)+contour('M209 566l24 -34l10 38l-20 12Z', BL, 5))
    for i in range(8, -1, -1): u = i/8; s += g(f'translate({mix(362, 546, u**.8):.0f} {mix(786, 508, u**.75):.0f}) scale({-mix(.25, .075, u**.8):.3f} {mix(.25, .075, u**.8):.3f})', monsieur(pas=(.5, .2)[i % 2], coiffe=('feutre', 'casquette', None)[i % 3]) if i % 4 != 2 else dame())
    porte = lambda x, y: g(f'translate({x} {y}) scale(-.27 .27)', monsieur(None, .5, coiffe=None))
    s += porte(122, 800)+porte(268, 800)+g('translate(196 664) scale(1.12)', contour('M-122 0L-104 -24H104L122 -8V8L104 24H-104Z', JF, 6)+tr('M-100 -2H104', BRUN, 5)+''.join(rect(a, 6, 18, 6, JA) for a in (-66, -9, 48)))+porte(94, 816)+porte(240, 816)
    # le muret
    s += contour('M-20 806H1100V1420H-20Z', PAP); r = random.Random(4); y = 862; j = 0
    while y < 1400:
        x = -60-70*(j % 2)
        while x < 1100: w = r.choice((130, 160, 190)); s += contour(f'M{x+8} {y+6}h{w-14}v82h{-w+14}Z', r.choice((PAP, CR, CR, SAB)), 6); x += w
        y += 94; j += 1
    s += contour('M-20 806H1100V862H-20Z', CR)+rect(-20, 842, 1120, 17, SAB)+p('M-20 866H1100V900L-20 1290Z', BRUN, op=.32)
    # lui : assis au bord, tasse et cigarette
    X, Y = 640, 1164; B1 = [(6, -500), (84, -420), (92, -546)]; B2 = [(-6, -496), (66, -388), (190, -404)]
    s += g(f'translate({X} {Y})', p('M-120 -352H250L160 -318H-90Z', JF, op=.55))
    FN = '#3d3337'                                              # la jambe de derrière, un ton plus clair, pour qu'on en voie deux
    jb = fil([(0, -380), (206, -386), (262, -150)], FN, 64)+p('M228 -166H296L300 -128L356 -122Q370 -108 356 -98H236Z', FN)+fil([(-8, -376), (150, -372), (138, -112)], INK, 74)+p('M100 -130H176V-96L234 -84Q248 -68 234 -60H100Z', INK)+tr('M24 -398L150 -396', COUT, 5)
    m = meursault(B1, 0); i = m.index(jambes(0)); corps = m[:i]+m[i+len(jambes(0)):]
    k = 1.0; s += g(f'translate({X} {Y}) scale({k})', bras(B2, 32, INK, BF, -.12)+jb+cigarette(200, -410, 84, -4)+corps+g('translate(112 -566)', p('M-26 -26H40C38 8 26 22 6 22C-14 22 -26 8 -26 -26Z', CR, INK, 6)+tr('M40 -16C64 -20 62 12 32 10', CR, 9)+tr('M-22 -12H36', BL, 7)))
    return s+fumee([(X+290, Y-420), (X+320, Y-500), (X+272, Y-590), (X+322, Y-690), (X+280, Y-800)], CR, 26)


def raymond(B):
    d = 'M-36 -562L22 -562C52 -546 64 -470 60 -400L66 -190H-66C-74 -330 -78 -530 -36 -562Z'
    return monsieur(None, .15, JA, 'feutre', CR)+clip(d, ''.join(tr(f'M{x} -570V-180', JA, 4) for x in range(-60, 70, 20)))+bras(B, 40, INK, None, 0, CR)
def q15():
    """Une poignée de main, et leurs ombres sur le mur."""
    s = rect(-10, -10, 1100, 900, PAP)+''.join(rect(x, -10, 60, 900, CR) for x in range(-10, 1100, 120))+''.join(motif(x+30, y+(75 if (x//120) % 2 else 0), SAB, .8) for x in range(-10, 1100, 120) for y in range(40, 800, 150))
    s += p('M-10 -10H1090V40L-10 420Z', '#a98f55', op=.42)
    B = [(4, -505), (92, -424), (182, -436)]
    m, r_ = meursault(B, .15), raymond(B)
    s += g('translate(566 852) scale(1.1)', ombre(m, BF))+g('translate(966 852) scale(-1.1 1.1)', ombre(r_, BF))
    s += rect(-10, 790, 1100, 62, CR)+tr('M-10 790H1090', INK, 7)+clip('M-10 794H1090V852H-10Z', g('translate(566 852) scale(1.1)', ombre(m, BF))+g('translate(966 852) scale(-1.1 1.1)', ombre(r_, BF)))
    s += rect(-10, 852, 1100, 560, JF)+tr('M-10 852H1090', INK, 9)+''.join(tr(f'M{540+(x-540)*.72:.0f} 852L{540+(x-540)*1.7:.0f} 1400', BRUN, 7) for x in range(-600, 1700, 130))+p('M-10 856H620L1090 1090V1400H-10Z', JA, op=.0)
    s += p('M60 856H470L820 1400H-10V1010Z', JA, op=.55)
    s += tr('M250 -10V96', INK, 9)+rect(226, 88, 48, 30, INK)+el(250, 206, 96, 96, INK)+el(250, 206, 88, 88, JA)+tr('M192 186Q204 146 240 134', CR, 12)
    k = .66
    for x in (150, 390): s += el(x+6, 966, 74, 11, BRUN)
    return s+g(f'translate(150 962) scale({k})', m)+g(f'translate(390 962) scale({-k} {k})', r_)


def juge(x, y, k):
    q = p('M-230 330C-236 190 -170 130 -60 104H60C170 130 236 190 230 330Z', INK)+tr('M-206 300C-196 190 -150 146 -70 122M206 300C196 190 150 146 70 122', BL, 9)+p('M-34 96H34L60 316Q0 336 -60 316Z', CR)+tr('M-16 130L-28 316M0 130V322M16 130L28 316', SAB, 6)
    q += p('M-88 -70C-90 40 -60 116 0 116C60 116 90 40 88 -70Z', INK)+el(-92, -20, 16, 30, INK)+el(92, -20, 16, 30, INK)+p('M-108 -70L-96 -190H96L108 -70Q0 -40 -108 -70Z', INK)+p('M-107 -84Q0 -54 107 -84L105 -112Q0 -82 -105 -112Z', CR)+p('M-101 -152Q0 -124 101 -152L99 -172Q0 -146 -99 -172Z', CR)
    return g(f'translate({x} {y}) scale({k})', q+p('M-66 -6H-12A27 27 0 0 1 -66 -6ZM12 -6H66A27 27 0 0 1 12 -6Z', JA)+tr('M-12 -4Q0 -12 12 -4M-66 -4L-88 -16M66 -4L88 -16', JA, 6))
def q22():
    """L'escalier immense, les trois juges devant le soleil, lui tout en bas."""
    s = mur(BF, BN)+p('M-10 -10H1090V90L-10 560Z', INK, op=.4)+el(540, 316, 356, 356, INK)+el(540, 316, 346, 346, JA)+f'<circle cx="540" cy="316" r="312" fill="none" stroke="{CR}" stroke-width="8"/>'
    for x in (-40, 960): s += contour(f'M{x} 90H{x+160}V1010H{x}Z', BL, 8)+''.join(rect(x+a, 130, 14, 860, BF) for a in (22, 54, 86, 118))+contour(f'M{x-18} 60H{x+178}V110H{x-18}Z', BL, 8)
    s += juge(330, 306, .62)+juge(750, 306, .62)+juge(540, 262, .78)+contour('M216 478H864V548H216Z', JF, 9)+''.join(rect(x, 494, 118, 38, BRUN) for x in (240, 368, 496, 624, 732))
    n = 11; Y = [548+(1010-548)*(i/n)**1.12 for i in range(n+1)]
    for i in range(n):                                            # des marches rayées, de plus en plus larges
        a, b = Y[i], Y[i+1]; x0 = 250-29*i-8; s += contour(f'M{x0} {a:.1f}H{1080-x0}V{b:.1f}H{x0}Z', BL if i % 2 else CR, 6)+rect(x0+4, a+4, 1072-2*x0, (b-a)*.24, CIEL if i % 2 else '#ffffff')
    s += p(f'M250 551L1080 551V1010H540Z', BN, op=.42) if 0 else clip('M242 551H838L1130 1010H-50Z', p('M-60 1010L838 551H1140V1010Z', BN, op=.45))
    s += rect(-10, 1008, 1100, 400, BN)+tr('M-10 1010H1090', INK, 8)+el(540, 1262, 236, 62, JA)+el(540, 1262, 214, 52, 'none', CR, 6)
    def public(x, y, k, c, e, a): return g(f'translate({x} {y}) scale({k})', p('M-120 260C-120 90 -90 60 -34 44H34C90 60 120 90 120 260Z', c)+rect(-20, 10, 40, 50, '#0c0909')+el(0, -30, 56, 66, '#0c0909')+(p('M-60 -44C-62 -120 62 -120 60 -44Z', '#0c0909')+p('M-104 -44Q0 -22 104 -44Q0 -8 -104 -44Z', '#0c0909')+p('M-60 -62Q0 -44 60 -62V-46Q0 -28 -60 -46Z', JA) if e else el(0, -104, 34, 28, '#0c0909'))+(g('translate(84 60) rotate(%d)' % a, p('M0 60L-70 -26A96 96 0 0 1 70 -26Z', JA, INK, 6)+''.join(tr(f'M0 60L{b} {-40+abs(b)*.18:.0f}', JF, 5) for b in (-42, -14, 14, 42))) if a else ''))
    for x, y, k, c, e, a in ((40, 1120, .74, BF, 0, 0), (210, 1130, .74, BL, 1, 12), (870, 1130, .74, BF, 1, 0), (1030, 1120, .74, BL, 0, -14), (110, 1250, 1, BL, 1, -10), (985, 1254, 1, BF, 0, 14)): s += public(x, y, k, c, e, a)
    q = meursault([(-4, -506), (-26, -410), (6, -316)], 0)
    s += f'<g transform="translate(540 1262) matrix(.44 0 -.36 -.075 0 0)">{ombre(q, INK)}</g>'
    return s+g('translate(540 1264) scale(.46)', q)


Q = {2: (q2, 3.0), 6: (q6, 14.4), 15: (q15, 34.5), 22: (q22, 49.4)}
def une(n):
    import cv2
    from scene import matiere_lecteur
    M = matiere_lecteur(); im = cv2.cvtColor(image(Q[n][0]()), cv2.COLOR_RGB2BGR); cv2.imwrite(f'out/camus-kafka-plans/{n:02}.jpg', M(im, 0), [1, 94])
    cv2.imwrite(f'out/camus-kafka-plans/{n:02}-avant.jpg', M(cv2.imread(f'out/camus-episode/{round(Q[n][1]*15):04}.jpg'), 0), [1, 94])
if __name__ == '__main__':
    import os, concurrent.futures as cf
    os.makedirs('out/camus-kafka-plans', exist_ok=True)
    with cf.ProcessPoolExecutor(2) as ex: list(ex.map(une, Q))
    from PIL import Image, ImageDraw, ImageFont
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 30); w, h, m = 560, 705, 24; im = Image.new('RGB', (4*w+5*m, 2*(h+56)+m), '#f4efe6'); d = ImageDraw.Draw(im)
    for i, (n, nom) in enumerate(((2, 'la place'), (6, 'le café au lait'), (15, 'la poignée de main'), (22, 'le procès'))):
        for j, suf in enumerate(('-avant', '')): x, y = m+i*(w+m), j*(h+56); im.paste(Image.open(f'out/camus-kafka-plans/{n:02}{suf}.jpg').resize((w, h), Image.LANCZOS), (x, y+52)); d.text((x, y+11), f'{n} · {nom}, en ligne' if not j else 'façon Kafka', font=f, fill='#241e21')
    im.save('out/envoi/nos-plans-facon-kafka-avant-apres.jpg', quality=90)
    im = Image.new('RGB', (2*1000+3*m, 2*(1259+m)+m), '#f4efe6')
    for i, n in enumerate(Q): im.paste(Image.open(f'out/camus-kafka-plans/{n:02}.jpg').resize((1000, 1259), Image.LANCZOS), (m+i % 2*(1000+m), m+i//2*(1259+m)))
    im.save('out/envoi/nos-plans-facon-kafka.jpg', quality=90)
