"""La planche modèle de Raskolnikov, à valider. python3 modele_raskolnikov.py → modele-raskolnikov.jpg"""
from melange import *
from raskolnikov import homme, ombre
import affiche, scene
from PIL import Image, ImageDraw, ImageFont
def panneau(w, h, s):
    affiche.W, affiche.H = scene.W, scene.H = w, h
    im = affiche.image(plat(affiche.trames()+DEFS+re.sub(r'#[0-9a-fA-F]{6}', encre, s)), ''); return cv2.cvtColor(scene.matiere_lecteur()(cv2.cvtColor(im, cv2.COLOR_RGB2BGR), 0), cv2.COLOR_BGR2RGB)
def papier_peint(x0, x1, y0, y1, t):
    return ''.join(tulipe(x0+30+i*62+(j%2)*31, y0+40+j*74, 1.25, t) for i in range(int((x1-x0)/62)+1) for j in range(int((y1-y0-30)/74)+1))
def parquet(w, y, h, fx, R, t=(J3, J4, J4, J5)):
    """Le plancher, en perspective vers (fx, y-…), nœuds et veines à l'encre."""
    s = bloc(-20, y, w+40, h+20, J5, a=0); P = lambda u, v: (fx+(u-fx)*(1+v*.9), y+v*h)
    for i in range(-14, int(w/70)+16):
        x = i*70; s += D([P(x, 0), P(x+70, 0), P(x+70, 1.05), P(x, 1.05)], R.choice(t))+tr('M%.0f %.0fL%.0f %.0f' % (*P(x, 0), *P(x, 1.05)), J8, 4)
        for _ in range(3): u, v = x+R.uniform(10, 60), R.uniform(0, .7); a, b = P(u, v), P(u, v+R.uniform(.12, .3)); s += trait(*a, *b, 3, J7, R)
    return s
def pose_(x, y, k, **a): return au(x, y, k, ombre(vers=(-1, -.45), long=.9, op=.62, **a)+homme(haut=8, lum=J0, vers=(1.3, -.7), **{q: v for q, v in a.items() if q != 'haut'}))
def tabouret(x, y, k, t=J5):
    s = ''.join(D([(a-2, -30), (a+2, -30), (a+c_+1.6, 0), (a+c_-1.6, 0)], t) for a, c_ in ((-11, -3), (11, 3)))+tr('M-12 -12H12', t, 2.6)
    return au(x, y, k, s+bloc(-16, -33, 32, 4.4, J4, a=0)+tr('M-16 -32.6H16', J2, 1.2))
# ------------------------------------------------ 1 : debout et en marche, tous à la même échelle
def debout():
    w, h = 2560, 860; R = random.Random(5); sol_, k = 740, 4.6; s = bloc(-20, -20, w+40, h, J3, a=0)+papier_peint(0, w, 0, 650, J4)
    s += D([(-20, -20), (560, -20), (-20, 330)], J8, .5)+D([(w+20, -20), (w+20, 660), (w-190, 660), (w-60, -20)], J1, .55)
    s += bloc(-20, 640, w+40, 60, J7, a=0)+tr(f'M-20 642H{w+20}', J1, 4)+parquet(w, 694, 180, w/2, R)
    for z in (137.6, 34): s += ''.join(tr(f'M{x} {sol_-z*k:.0f}h16', J8, 3) for x in range(20, w, 34))
    for i, a in enumerate((dict(yaw=0), dict(yaw=45), dict(yaw=90), dict(yaw=135), dict(yaw=180), dict(yaw=90, cycle=.05), dict(yaw=30, cycle=.05))): s += pose_(215+i*355, sol_, k, haut=8, **a)
    return panneau(w, h, s)
# ------------------------------------------------ 2 : la tête en grand
def tetes():
    w, h = 1090, 820; s = bloc(-20, -20, w+40, h+40, J3, a=0)+papier_peint(0, w, 0, h, J4)+D([(-20, -20), (w*.62, -20), (-20, 560)], J8, .5)
    for i, y in enumerate((0, 90, 135)): s += au((190, 575, 935)[i], 1370, 8.9, homme(y, 4, lum=J0, vers=(1.0, -.55)))
    return panneau(w, h, s)
# ------------------------------------------------ 3 : assis
def assis():
    w, h = 632, 820; R = random.Random(9); s = bloc(-20, -20, w+40, h, J8, a=0)+el(440, 330, 330, 330, J5)+el(440, 330, 330, 330, 'url(#ha)', op=.5)+el(440, 330, 205, 205, J2)+el(440, 330, 205, 205, 'url(#pi)')+soleil(440, 330, 140)
    s += parquet(w, 640, 200, 440, R, (J4, J5, J5))+tr(f'M-20 640H{w+20}', J2, 4)
    a = dict(yaw=90, pose='assis'); k = 5; s += au(330, 742, k, ombre(vers=(-1, -.5), long=1, haut=9, op=.75, **a))+tabouret(330-21*k, 740, k)+au(330, 742, k, homme(haut=5, lum=J0, vers=(1.2, -.7), **a))
    return panneau(w, h, s)
# ------------------------------------------------ 4 : vu d'en haut, et son ombre
def dessus():
    w, h = 380, 820; R = random.Random(4); s = fond(J6); 
    for i in range(7):
        x = -20+i*64; y = -R.uniform(0, 200)
        while y < h:
            q = R.uniform(200, 360); s += bloc(x+2, y, 60, q, R.choice([J2, J2, J3]) if 0 < i < 6 else J4, a=0)+trait(x+30, y+40, x+32, y+110, 3, J7, R)+tr(f'M{x} {y+q:.0f}H{x+64}', J8, 4); y += q
        s += tr(f'M{x} -20V{h+20}', J8, 4)
    s += D([(-20, -20), (70, -20), (20, h+20), (-20, h+20)], J8, .55)+D([(w+20, -20), (w-70, -20), (w-20, h+20), (w+20, h+20)], J8, .55)
    a = dict(yaw=0, haut=90, cycle=.05, m=.42); s += au(200, 260, 4.6, ombre(vers=(0, -1), long=.72, op=.66, **a)+homme(lum=J0, vers=(.6, -1.6), **a))
    return panneau(w, h, s)
# ------------------------------------------------ 5 : son ombre
def en_ombre():
    w, h = 380, 820; R = random.Random(2); s = bloc(-20, -20, w+40, h+40, J8, a=0)+bloc(140, 40, 120, 300, J0, a=0)+tr('M140 340V40H260V340', J3, 7)
    s += D([(-20, 340), (w+20, 340), (w+20, h+20), (-20, h+20)], J7)+D([(140, 340), (260, 340), (w+60, h+20), (-60, h+20)], J2)+D([(140, 340), (260, 340), (300, 480), (100, 480)], J1)
    y = 352
    while y < h: q = 14+(y-340)*.13; s += tr(f'M-20 {y:.0f}H{w+20}', J8, 3); s += ''.join(trait(200+(x-200)*(1+(y-340)/220), y+q*.5, 200+(x-200)*(1+(y-340)/220)+30, y+q*.5, 2.6, J6, R) for x in range(110, 300, 34) if R.random() < .5); y += q
    # la lumière est derrière lui, basse : l'ombre vient vers nous et s'élargit
    a = dict(yaw=0, haut=24); from raskolnikov import Corps, Vue, silhouette
    F = silhouette(Corps(), Vue(0, 24, (180, 4.4))); k = 1.75; E = lambda x, y: (200+x*k*(1+y*k/260), 372+y*k)
    s += ''.join(D([E(*q) for q in g_.exterior.segmentize(1).coords], J8, .86) for g_ in getattr(F, 'geoms', [F]))+au(200, 374, k, homme(lum=J0, vers=(1.9, -1), traits=0, **a))
    return panneau(w, h, s)
def feuille():
    G, M, T = 26, 40, 58; w = 2560; o = Image.new('RGB', (w+2*M, 2*T+860+820+M+30), '#f4eedf'); d = ImageDraw.Draw(o); F = lambda n, b=1: ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{"-Bold" if b else ""}.ttf', n)
    o.paste(Image.fromarray(debout()), (M, T))
    for i, n in enumerate(('De dos', 'Trois quarts dos', 'Profil', 'Trois quarts face', 'De face', 'Il marche', 'Il s’éloigne')): d.text((M+215+i*355, T/2), n, '#231d20', F(27), anchor='mm')
    x, y = M, T+860+T
    for f, n in ((tetes, 'La tête : de dos, de profil, de trois quarts'), (assis, 'Assis'), (dessus, 'Vu du plafond'), (en_ombre, 'Son ombre')):
        im = Image.fromarray(f()); o.paste(im, (x, y)); d.text((x, y-T/2), n, '#231d20', F(27), anchor='lm'); x += im.width+G
    o.save(f'{SORTIE}/modele-raskolnikov.jpg', quality=93); print(o.size, x)
if __name__ == '__main__': feuille()
