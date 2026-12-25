"""Livre 2 · plan 6 « Il fume, il boit un café au lait… » : quatre pistes en images fixes (25 décembre, tard), après le refus du ponton et du café.
C : la table. D : l'ombre. E : les regards. F : la porte dans la nuit. La veillée, près du cercueil, comme au livre.
PYTHONPATH=livres/02-camus-l-etranger/affiche:livres/02-camus-l-etranger/pistes:outils python3 livres/02-camus-l-etranger/pistes/plan6bis.py"""
from plan6 import *
N0, N1, N2 = '#070f1d', '#0c1f3a', '#12305a'


# ---------------------------------------------------------------- C : le cercueil lui sert de table (gros plan)
def pC():
    s = fond('#143a70')+''.join(carre(x, -10, 80, 900, '#17427f') for x in range(-40, 1100, 160))
    # la fenêtre, la lune ; lui, de dos, tout petit au fond
    F = arcade(560, 930, 70, 640); s += p(arcade(532, 958, 44, 668), N1)+clip(F, fond(BL)+etoiles(26, 640, 9)+halo(770, 290, 92, BL, '#5b97de', 4, 40)+el(770, 290, 92, 92, CR_)+p('M540 560Q700 500 960 548V700H540Z', N2))+tr('M745 70V640M560 372H930', N1, 13)+p('M520 660H970V684H520Z', N1)
    s += carre(-60, 740, 1220, 200, N1); d_ = dos(262, 846, .66, N0); s += d_[:d_.index('<g transform="translate(112 -330)')]+'</g>'
    # le couvercle, en travers de l'image
    A, B, C_, D_ = (-60, 872), (1140, 800), (1140, 1062), (-60, 1196)
    s += p(poly([A, B, C_, D_]), '#3b3439')+p(poly([A, B, (1140, 812), (-60, 886)]), '#5a5057'); W = lambda u, v: (mix(mix(A[0], B[0], u), mix(D_[0], C_[0], u), v), mix(mix(A[1], B[1], u), mix(D_[1], C_[1], u), v))
    s += p(poly([W(.56, .02), W(.80, .02), W(.93, .99), W(.62, .99)]), '#5f7fae', op=.55)+p(poly([W(.672, .02), W(.684, .02), W(.782, .99), W(.766, .99)]), '#3b3439')          # la lune entre et se pose dessus
    s += ''.join(p(poly([W(*q) for q in P]), JA) for P in ([(.03, .42), (.40, .42), (.40, .56), (.03, .56)], [(.265, .14), (.305, .14), (.305, .84), (.265, .84)]))+''.join(el(*W(u, v), 15, 9, JA) for u, v in ((.97, .16), (.97, .84)))
    s += p(poly([D_, C_, (1140, 1090), (-60, 1226)]), JA)+p(poly([(-60, 1226), (1140, 1090), (1140, 1420), (-60, 1420)]), '#1f1a1d')+''.join(g(f'translate({x} {y}) rotate(-6.5)', carre(-12, -40, 24, 46, JO)+carre(208, -40, 24, 46, JO)+carre(-40, 0, 300, 26, JA)+carre(-40, 20, 300, 7, JF)) for x, y in ((130, 1318), (640, 1260)))
    # sa tasse, le rond de café, sa cigarette qui se consume au bord
    s += el(504, 1000, 78, 27, 'none', '#6b4b2a', 7)+el(744, 1006, 172, 44, '#1a1618')+g('translate(728 1012) scale(2.5)', tasse())
    s += ''.join(tr(d, CR, 13, .85) for d in ('M700 846Q664 780 706 716T688 590', 'M752 842Q786 790 756 734T778 640'))
    s += g('translate(268 1172) rotate(-9)', p('M4 14H250V30H4Z', '#120e10', op=.6)+carre(0, -13, 70, 27, JO)+carre(70, -13, 146, 27, CR_)+carre(70, 7, 146, 7, SAB)+p('M216 -13H226L232 -4L225 5L232 14H216Z', '#ff8a00')+p('M226 -13H262L268 0L260 14H232L225 5L232 -4Z', '#8b8f96')); return s+fumee(528, 1118, 14, 900, CR, 3.6)


# ---------------------------------------------------------------- D : l'ombre sur le mur
def buveur(k, vide=None):
    J = [(L7.pli((0, 0), A, 158, 156, 1), A, -.25) for A in ((-150, 146), (-158, 152))]; q = homme(t=0, allure=(346, J, (-176, -470), (-84, -604), 3, 6), vide=vide); c = vide or CR_
    t_ = g('translate(-116 -628) rotate(26) scale(.92)', p(poly(lissage([(-46, -58, 1), (-44, -26), (-24, -2), (24, -2), (44, -26), (46, -58, 1)], 8)), c)+tr('M-44 -46Q-74 -46 -66 -26Q-58 -10 -36 -16', c, 9)) if 0 else g('translate(-96 -594) rotate(20)', p(poly(lissage([(-42, -52, 1), (-40, -24), (-22, 0), (22, 0), (40, -24), (42, -52, 1)], 8)), c)+tr('M-40 -42Q-68 -42 -60 -22Q-52 -8 -32 -14', c, 8))
    m = g('translate(-196 -474) rotate(8)', carre(-66, -7, 72, 14, c if vide else CR_)+('' if vide else carre(-66, -7, 12, 14, JA)))
    return g(f'scale({-k} {k}) translate(0 346)', q+t_+m)
def pD():
    s = fond(JA)+halo(560, 620, 420, '#d98f00', '#ffcf5e', 6, 74); r = random.Random(3)
    s = fond('#c98200')+halo(600, 640, 400, '#c98200', '#ffd25f', 7, 76)+''.join(tr(f'M{r.uniform(-20, 1080):.0f} {r.uniform(20, 1000):.0f}q14 -5 30 0', JF, 3, .5) for _ in range(46))+carre(-60, 1050, 1220, 400, '#5a3600')+carre(-60, 1040, 1220, 14, JF)
    O_ = '#3a2205'                                              # son ombre, immense ; la fumée monte jusqu'en haut
    s += clip('M-60 -60H1140V1041H-60Z', g('translate(470 1120)', buveur(1.62, O_)))+fumee(858, 878, 14, 860, O_, 5.2)
    # le cercueil devant, entre l'ombre et nous ; lui, petit, et la lampe posée par terre
    s += p('M60 1010H760L728 1160H92Z', INK)+p('M60 1010H760L754 1030H64Z', JA)+p('M84 1010L120 966H700L738 1010Z', '#3b3439')+''.join(carre(x, 1084, 110, 13, JA)+carre(x+12, 1068, 10, 18, JO)+carre(x+88, 1068, 10, 18, JO) for x in (170, 530))+tr('M170 1160L140 1290M210 1160L240 1290M610 1160L580 1290M650 1160L680 1290', INK, 17)
    s += p('M100 1292H720L560 1400H-60Z', '#2a1804')
    s += tr('M842 1216L836 1318M922 1216L930 1318M844 1216L832 1070', N0, 11)+p('M826 1206H936V1220H826Z', N0)+g('translate(880 1204)', buveur(.46))
    return s+el(1010, 1310, 96, 24, '#ffcf5e')+p('M976 1306H1044L1034 1232H986Z', '#fff3cf')+p('M970 1306H1050V1322H970ZM980 1218H1040V1234H980Z', N0)+tr('M984 1218Q1010 1160 1036 1218', N0, 6)


# ---------------------------------------------------------------- E : les regards ; les vieux de l'asile le fixent
def tete_vieux(i, x, y, k, c, l):
    """De dos, un buste et sa coiffe ; un filet de lumière du côté de la lampe."""
    b = poly(lissage([(-150, 420, 1), (-148, 150), (-112, 74), (-40, 42), (40, 42), (112, 74), (148, 150), (150, 420, 1)], 8)); t = [el(0, -10, 58, 70, '{c}')+p('M-60 -14Q-66 -86 0 -92Q66 -86 60 -14Q0 -30 -60 -14Z', '{c}'), el(0, -10, 58, 68, '{c}')+el(-58, -4, 11, 17, '{c}')+el(58, -4, 11, 17, '{c}'), el(0, -6, 60, 66, '{c}')+el(0, -78, 30, 26, '{c}'), el(0, -10, 56, 66, '{c}')+p('M-82 -40Q-70 -104 6 -102Q84 -96 78 -50Q10 -26 -82 -40Z', '{c}'), el(0, -8, 62, 70, '{c}')+p('M-66 40Q-86 -96 0 -100Q86 -96 66 40Q0 66 -66 40Z', '{c}')][i % 5]
    f = lambda col: p(b, col)+carre(-26, 30, 52, 40, col)+t.replace('{c}', col); return g(f'translate({x} {y}) scale({k})', g('translate(0 -8)', f(l))+f(c))
def pE():
    s = fond(N1)+''.join(carre(x, -10, 2.5, 760, N2) for x in range(0, 1100, 54))+carre(-60, 740, 1220, 700, N0)+carre(-60, 730, 1220, 12, N2)
    s += p('M500 118H580L900 800H180Z', '#173f78')+p('M512 118H568L790 800H290Z', '#2a5a9c')+el(540, 806, 360, 62, '#2a5a9c')+el(540, 806, 262, 44, '#ffcf5e')+el(540, 806, 200, 32, '#ffe08a')
    s += tr('M540 -10V70', N0, 8)+p('M470 122Q480 62 540 62T610 122Z', JO)+p('M470 122H610L604 132H476Z', '#ffe9b0')
    # lui, sous la lampe ; le cercueil à côté de lui
    s += tr('M508 706L500 806M584 706L592 806M510 706L496 556', N0, 12)+p('M492 694H598V708H492Z', N0)+g('translate(546 692)', buveur(.52))+fumee(666, 616, 14, 420, CR, 2.0)
    s += p('M120 640H452L434 736H138Z', INK)+p('M120 640H452L449 652H123Z', JA)+p('M134 640L156 612H416L438 640Z', '#3b3439')+''.join(carre(x, 688, 60, 8, JA)+carre(x+6, 679, 6, 11, JO)+carre(x+48, 679, 6, 11, JO) for x in (176, 338))+tr('M170 736L158 812M192 736L204 812M390 736L378 812M412 736L424 812', INK, 10)
    # deux rangs de dos
    r = random.Random(12)
    for j, (n, y, k, c) in enumerate(((7, 930, .62, '#0a1728'), (5, 1130, .92, N0))):
        for i in range(n): x = 540+(i-(n-1)/2)*(1240/n)+r.uniform(-14, 14); s += tete_vieux(i*2+j, x, y+r.uniform(-16, 16), k*r.uniform(.94, 1.06), c, teinte(c, JA, .55-.35*abs(x-540)/600))
    return s


# ---------------------------------------------------------------- F : la porte, dans la nuit ; il est assis dans l'ombre du cercueil
def pF():
    s = fond(N1)+etoiles(80, 420, 11)+el(838, 190, 74, 74, CR_)+halo(838, 190, 74, N1, '#2b5288', 3, 34)+el(838, 190, 74, 74, CR_)
    s += p(poly(lissage([(-60, 470, 1), (400, 440), (760, 476), (1140, 430), (1140, 560, 1), (-60, 560, 1)], 10)), '#0a1a31')+''.join(g(f'translate({x} {y}) scale({k})', p(poly(lissage([(0, -150, 1), (18, -84), (21, -30), (0, 4, 1), (-21, -30), (-18, -84)], 8)), N0)) for x, y, k in ((706, 486, 1.3), (762, 484, 1.0), (980, 466, 1.5), (1036, 470, 1.1)))
    s += carre(-60, 500, 1220, 900, '#102a50')
    s += p('M-20 90H520V520H-20Z', '#1f4a86')+p('M520 90L628 150V500L520 520Z', '#163a6d')+p('M-20 78H532L640 142V156L528 94H-20Z', N0)+''.join(p(f'M{x} 250A34 34 0 0 1 {x+68} 250V330H{x}Z', N1) for x in (36,))
    X0, X1 = 214, 420; s += p(f'M{X0-14} 526V216H{X1+14}V526Z', N0)+p(f'M{X0} 524V230H{X1}V524Z', JA)+p(f'M{X0} 230L{X0-62} 210V560L{X0} 524Z', BL)
    # la lumière sur le sol, longue ; dedans, l'ombre du cercueil et de ceux qui le veillent
    s += p(f'M{X0} 524H{X1}L1010 1420H330Z', JO)+p(f'M{X0+14} 524H{X1-14}L950 1420H390Z', JA); OM = '#5a3600'
    s += p('M268 524L262 466H372L366 524Z', INK)+p('M262 466H372V473H262Z', JO)+tr('M317 460V424M305 436H329', INK, 6)+''.join(g(f'translate({x} 524) scale({sg*.20} .20)', homme(vide=INK, t=x, penche=-12, tete=-14)) for x, sg in ((240, -1), (398, 1)))
    s += clip(f'M{X0+14} 524H{X1-14}L950 1420H390Z', p(poly([(288, 530), (356, 530), (552, 890), (570, 956), (540, 1016), (452, 1016), (420, 956), (432, 890)]), OM)+p(poly(lissage([(236, 530, 1), (256, 530, 1), (352, 820), (392, 900), (384, 958, 1), (350, 958, 1), (330, 900), (312, 820)], 8)), OM)+el(370, 982, 23, 36, OM)+p(poly(lissage([(384, 530, 1), (402, 530, 1), (592, 820), (662, 890), (672, 944, 1), (630, 950, 1), (592, 890), (544, 820)], 8)), OM)+el(658, 968, 24, 36, OM))
    # lui, assis sur une pierre, au bout de la lumière, tourné vers la nuit
    x, y = 640, 1196; s += g(f'translate({x+30} {y+96})', p('M-60 0H70L330 190H40Z', '#6b4300'))+p(poly(lissage([(x-86, y+100, 1), (x-78, y+30), (x-52, y), (x+44, y), (x+66, y+36), (x+74, y+100, 1)], 6)), N0)+g(f'translate({x} {y-8})', buveur(.60))
    return s+fumee(x+138, y-92, 14, 760, CR, 2.7)


if __name__ == '__main__':
    import os, sys; os.makedirs(SORTIE, exist_ok=True)
    for n, f in (('C', pC), ('D', pD), ('E', pE), ('F', pF)):
        if len(sys.argv) < 2 or n in sys.argv[1:]: cv2.imwrite(f'{SORTIE}/{n}.jpg', cv2.cvtColor(image(f()), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 92])
