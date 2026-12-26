"""Catherine, trois silhouettes au choix (images fixes). Noire, découpée par la lumière, comme Étienne : ni boutons, ni visage dessiné ; c'est la pose qui la raconte.
   Une quinzaine d'années : toujours couverte, veste trop grande.   python3 .../catherine3.py out/germinal-catherine"""
import essai_soleil as ES
from essai_soleil import *
from foule3000 import _caisse
N1, N2 = '#17110a', '#33260c'
YB = 612
def bord(x0, x1):
    """Le bord arrière de la caisse, et ses deux mains posées dessus : de simples formes, sans doigts."""
    s = trait([(366, YB+3), (714, YB+3)], 15, 15, NO)+trait([(372, YB-4), (708, YB-4)], 3.4, 3.4, OR)
    for x, a in ((x0, -8), (x1, 8)): H_ = rotate(forme([(x-13, YB+5), (x-14, YB-6), (x-6, YB-13), (x+7, YB-13), (x+14, YB-5), (x+12, YB+5)]), a, origin=(x, YB)); s += G_(H_, N1)+lisere(H_, 0, -3, JA_)
    return s
def meche(P, a=3.4, b=.6, c=N1): return trait(courbe(P, 8), a, b, c)
def c1():
    """Penchée en avant, la tête basse : elle pousse de tout son poids. On voit son dos rond derrière la tête."""
    dos = forme([(500, 650), (497, 600), (490, 560), (500, 530), (522, 513), (546, 508), (572, 514), (592, 532), (601, 562), (592, 602), (590, 650)])
    g_ = fondu(unary_union([membre([(504, 542, 16), (458, 566, 12), (464, 607, 8.5)]), membre([(588, 541, 16), (634, 563, 12), (624, 607, 8.5)])]), 2); C_ = fondu(unary_union([dos, g_]), 3)
    T = forme([(517, 540), (514, 518), (522, 497), (541, 487), (561, 491), (574, 508), (575, 531), (567, 553), (553, 569), (541, 571), (527, 560)]); B = forme([(511, 536), (507, 512), (518, 489), (541, 479), (566, 484), (580, 504), (581, 526), (574, 518), (556, 509), (535, 511), (519, 523)])
    s = G_(C_, N1)+lisere(C_, 0, -4.6, CRE)+trait(courbe([(512, 566), (520, 600), (518, 640)], 6), 2.4, 1, N2)+trait(courbe([(582, 562), (574, 598), (576, 640)], 6), 2.4, 1, N2)
    q = lisere(T, 0, -3, CRE)+G_(T, '#0f0b06')+meche([(516, 528), (506, 546), (511, 566)])+meche([(521, 540), (514, 558), (521, 576)], 2.8)+meche([(575, 524), (584, 544), (578, 563)])+meche([(548, 508), (541, 522), (545, 536)], 2.6)
    q += G_(B, '#7a5c17')+lisere(B, -.6, -4, '#fffaf0')+trait(courbe([(531, 484), (528, 498), (533, 511)], 5), 2.4, 1.2, '#3a2b0e')+trait(courbe([(556, 483), (561, 496), (558, 509)], 5), 2.4, 1.2, '#3a2b0e')+trait(courbe([(512, 530), (520, 520), (536, 509), (556, 507), (574, 517), (580, 526)], 5), 4, 4, '#3a2b0e')+S([(577, 516), (590, 512), (597, 519), (588, 524)], '#7a5c17', n=4)+meche([(588, 520), (598, 532), (595, 546)], 4, 1.4, '#7a5c17')
    return s+trait([(543, 540), (543, 505)], 40, 34, N1)+g('translate(0 -23)', q)+bord(464, 624)
def c2():
    """De trois quarts, une épaule en avant ; le visage tourné, de profil, regarde la voie. Un chignon défait."""
    dos = forme([(486, 640), (484, 590), (494, 552), (518, 526), (552, 517), (588, 526), (612, 556), (620, 600), (620, 640)]); br = unary_union([membre([(504, 552, 17), (462, 578, 13.5), (438, 607, 9)]), membre([(590, 556, 16), (572, 588, 13), (548, 608, 9)])])
    C_ = fondu(unary_union([dos, br, membre([(544, 530, 15), (532, 505, 12)])]), 5)
    T = Polygon(lissage([(505, 470), (498, 480), (500, 487), (491, 498), (498, 502), (498, 508), (501, 513), (503, 522), (513, 526), (528, 520), (546, 512), (556, 492), (554, 466), (536, 448), (514, 452)], 5)).buffer(0)
    B = forme([(501, 471), (508, 450), (530, 438), (554, 446), (567, 467), (564, 492), (554, 505), (548, 486), (532, 470), (514, 468)]); ch = forme([(560, 486), (574, 480), (584, 490), (580, 505), (566, 509), (556, 500)])
    s = G_(C_, N1)+lisere(C_, -.8, -4.6, CRE)+trait(courbe([(520, 560), (508, 600), (512, 640)], 6), 2.4, 1, N2)+G_(ch, N1)+lisere(ch, .8, -2.6, JA_)
    s += lisere(T, -2.2, -1.6, CRE)+G_(T, '#0f0b06')+G_(B, '#5e4712')+lisere(B, -1, -3.6, CRE)+trait(courbe([(528, 440), (536, 455), (534, 470)], 5), 2, 1, '#35280d')
    return s+meche([(506, 470), (499, 482), (503, 494)], 2.6)+meche([(560, 505), (567, 524), (562, 540)])+meche([(572, 506), (581, 522), (578, 536)], 2.8)+bord(438, 548)
def c3():
    """Debout, menue, la tête un peu penchée, un foulard noué sur les cheveux ; la veste de quelqu'un de plus grand, épaules tombantes."""
    dos = forme([(478, 640), (474, 590), (482, 556), (508, 535), (532, 524), (556, 524), (582, 537), (604, 562), (608, 596), (602, 640)]); br = unary_union([membre([(492, 562, 16), (470, 588, 14), (478, 608, 10)]), membre([(592, 566, 16), (612, 590, 14), (602, 608, 10)])]); C_ = fondu(unary_union([dos, br, membre([(544, 532, 10), (546, 508, 9.5)])]), 4)
    T = rotate(forme([(522, 478), (525, 458), (546, 448), (567, 458), (570, 478), (565, 498), (554, 511), (546, 514), (537, 511), (527, 498)]), 7, origin=(546, 500)); B = rotate(forme([(516, 484), (514, 456), (528, 436), (548, 430), (568, 437), (579, 456), (577, 483), (569, 474), (558, 461), (546, 458), (533, 461), (522, 474)]), 7, origin=(546, 500))
    col = forme([(518, 536), (524, 520), (546, 530), (568, 521), (574, 537), (546, 552)])
    s = G_(C_, N1)+lisere(C_, 0, -4.6, CRE)+G_(col, N2)+lisere(col, 0, -2.4, OR)+trait(courbe([(546, 552), (541, 596), (544, 640)], 6), 2.6, 1.4, N2)
    s += lisere(T, 0, -2, CRE)+G_(T, '#0f0b06')+meche([(523, 482), (513, 500), (517, 522), (510, 538)], 5)+meche([(527, 492), (520, 512), (525, 530)], 3)+meche([(576, 484), (584, 503), (578, 524), (585, 541)], 5)+meche([(548, 459), (539, 470), (536, 482)], 2.8)
    return s+G_(B, '#6d5314')+lisere(B, -.6, -3.6, CRE)+trait(courbe([(538, 434), (531, 447), (532, 462)], 5), 2, 1, '#35280d')+trait(courbe([(560, 435), (567, 449), (567, 463)], 5), 2, 1, '#35280d')+S([(574, 472), (590, 474), (600, 484), (588, 487), (577, 482)], '#6d5314', n=4)+bord(478, 602)
def scene(f):
    k = 1/dist_(11.5); cs, w = _caisse(); om = p(poly([(372, 926), (708, 926), (900, 1500), (180, 1500)]), NO, op=.42)
    ES.equipage_ar = lambda t: (g(f'translate({FX*(1-k):.2f} {FY*(1-k):.2f}) scale({k:.4f})', om+w+f()+charbon_ar()+cs), k); return s6(False)
def pres_de(f): return g('translate(540 640) scale(2.3) translate(-540 -585)', scene(f))+bords()
if __name__ == '__main__':
    from PIL import ImageDraw, ImageFont
    o = sys.argv[1]; C3 = [c1, c2, c3]; rendre(lambda t: (jaune(), (pres_de(C3[round(t)]) if t < 2.5 else scene(C3[round(t)-3])+bords()))[1], o, 0, 6, instants=range(6)); F = lambda n, b='': ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{b}.ttf', n); I = lambda i, w, h: Image.open(f'{o}/{i*15:04}.jpg').resize((w, h), Image.LANCZOS)
    im = Image.new('RGB', (3*622+22, 756+440+92), '#f4efe4'); d = ImageDraw.Draw(im)
    for c, (n, t) in enumerate((('C1', 'penchée, tête basse'), ('C2', 'de trois quarts, chignon'), ('C3', 'debout, foulard'))): x = 22+c*622; im.paste(I(c, 600, 756), (x, 18)); im.paste(I(c+3, 600, 756).crop((0, 170, 600, 610)), (x, 786)); d.text((x, 1240), n, '#111', F(26, '-Bold')); d.text((x+52, 1244), t, '#333', F(20))
    im.save(f'{o}/germinal-catherine-choix.jpg', quality=93)
