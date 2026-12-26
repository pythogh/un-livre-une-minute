"""L'Étranger, piste « mélange » : plans 4 à 9, images fixes. Du livre 11 : la profondeur, le cadre sombre, la matière. Du livre 8 : le calme, un seul grand disque, peu de couleurs.
La continuité est dans continuite.md, écrite avant. python3 planches.py <dossier> [numéros]"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent/'pistes-lumiere'))
from base import *
from personnages import calecon, lui, lui_nage, elle, gardien
NO, N1, N2, N3 = '#0e101a', '#151a29', '#1d2438', '#2a3552'
BF, BM, BC, BP = '#23406e', '#31609c', '#5d8dc2', '#a3c0db'
OF, OB, OM, OC, OP = '#2c2014', '#5a3f1a', '#9a6e22', '#cf9b35', '#e3bd6c'
PA, PS = '#f6ead0', '#d8c494'
SX, SY, SR = 540, 330, 150                                      # le grand disque : jamais ailleurs, du 4 au 9
def points(c, i, pas=11, r=2.3): return f'<pattern id="{i}" width="{pas}" height="{pas}" patternUnits="userSpaceOnUse" patternTransform="rotate(18)"><circle cx="{pas/2}" cy="{pas/2}" r="{r}" fill="{c}"/></pattern>'
def disque(c=PA, anneau=OP, trame=OC, r2=236):
    """Le disque, un seul anneau, tramé comme une affiche imprimée."""
    k = 'pt'+anneau[1:]; return '<defs>'+points(trame, k)+'</defs>'+el(SX, SY, r2, r2, anneau)+f'<circle cx="{SX}" cy="{SY}" r="{r2}" fill="url(#{k})"/>'+el(SX, SY, SR, SR, c)
def traits(n, z, c, graine=1, l=(30, 130), w=3.2, ond=0):
    R = random.Random(graine); a, b, d, e = z; s = ''
    for _ in range(n): x, y, q = R.uniform(a, d), R.uniform(b, e), R.uniform(*l); s += f'M{x:.0f} {y:.0f}q{q/2:.0f} {R.uniform(-ond, ond):.0f} {q:.0f} 0'
    return tr(s, c, w)
def nue(x, y, w, c): return S([(x-w/2, y, 1), (x-w*.2, y-w*.032), (x+w*.15, y-w*.038), (x+w/2, y, 1), (x+w*.1, y+w*.022), (x-w*.25, y+w*.018)], c)
def feuille(x, y, k, a, c): return au(x, y, k, S([(0, -1.5, 1), (.42, -.3), (.32, .6), (0, 1.3, 1), (-.32, .6), (-.42, -.3)], c, 1, 3), a)
def touffes(n, z, tons, graine=1, h=(10, 34), pente=0):
    R = random.Random(graine); a, b, d, e = z; s = ''
    for y in sorted(R.uniform(b, e) for _ in range(n)):
        x = R.uniform(a, d); k = mix(*h, (y-b)/(e-b))*R.uniform(.6, 1.2); s += tr(''.join(f'M{x+q*k*.2:.0f} {y:.0f}q{R.uniform(-2, 2):.0f} {-k*.6:.0f} {(q*.5+R.uniform(-.3, .5))*k*.5:.0f} {-k*R.uniform(.7, 1.1):.0f}' for q in (-1.4, -.5, .5, 1.4)), R.choice(tons), 1.4+.06*k)
    return s
def olivier(cote, graine, tons, y0=-20):
    """Une branche d'olivier au premier plan, qui ferme un coin."""
    R = random.Random(graine); X = lambda x: x if cote < 0 else 1080-x; s = ''
    for x0, y0_, x1, y1, n in ((-40, -30, 330, 96, 13), (-40, 70, 250, 214, 11), (-40, 190, 172, 330, 8), (120, -40, 420, 40, 9), (60, 60, 300, 130, 8), (-40, 130, 130, 262, 7)):
        s += tr(f'M{X(x0)} {y0_}Q{X((x0+x1)/2)} {(y0_+y1)/2-40} {X(x1)} {y1}', tons[0], 6)
        for i in range(n):
            u = (i+.6)/n; x = mix(x0, x1, u); y = mix(y0_, y1, u)-80*u*(1-u)
            for q in range(4): a = 100+R.uniform(-88, 88); s += feuille(X(x+R.uniform(-16, 16)), y+R.uniform(-14, 22), R.uniform(15, 27), a if cote < 0 else -a, tons[0] if R.random() < .74 else tons[1])
    return s
c0 = Cam(540, 470, 900, 1.97)                                   # l'œil, le même au 4, au 5 et au 6
LUI = (214, 1245, 5.0)                                          # sa place à l'image, la même au 4, au 5 et au 6

# ------------------------------------------------------------ 4
def corbillard(x, y, k):
    """Vu de derrière : la caisse vitrée, le cercueil dedans, le cocher devant."""
    n = NO; s = ''
    s += S([(-34, -326, 1), (-33, -356), (-24, -374), (-8, -382), (8, -382), (24, -374), (33, -356), (34, -326, 1)], n)+el(0, -392, 12, 14, n)+D([(-13, -399), (-12, -430), (12, -430), (13, -399)], n)+D([(-21, -398), (21, -398), (21, -403), (-21, -403)], n)
    for z in (-1, 1): s += el(z*108, -62, 12, 62, n)+el(z*108, -62, 5, 48, OB)+D([(z*92, -70), (z*108, -70), (z*108, -58), (z*92, -58)], n)+tr(f'M{z*84} -84Q{z*96} -60 {z*70} -52', n, 6)
    s += D([(-96, -70), (96, -70), (96, -56), (-96, -56)], n)+D([(-98, -96), (98, -96), (94, -80), (-94, -80)], n)
    s += D([(-86, -276), (86, -276), (86, -94), (-86, -94)], n)+D([(-73, -262), (73, -262), (73, -100), (-73, -100)], OP)+D([(-73, -262), (73, -262), (73, -196), (-73, -204)], PA)
    s += bout(0, -100, .82)
    s += S([(-73, -262, 1), (73, -262, 1), (73, -236, 1), (49, -222), (25, -238, 1), (0, -222), (-25, -238, 1), (-49, -222), (-73, -236, 1)], n)+''.join(S([(z*73, -262, 1), (z*50, -262, 1), (z*58, -210), (z*66, -168, 1), (z*73, -168, 1)], n) for z in (-1, 1))
    s += D([(-106, -292), (106, -292), (98, -274), (-98, -274)], n)+S([(-98, -292, 1), (-86, -312), (-40, -334), (40, -334), (86, -312), (98, -292, 1)], n)
    for z in (-1, 1): s += D([(z*98-5, -292), (z*98+5, -292), (z*98+3, -306), (z*98-3, -306)], n)+S([(z*98, -304), (z*98-13, -322), (z*98-8, -346), (z*98+2, -356), (z*98+12, -342), (z*98+13, -320)], n)+D([(z*90, -200), (z*106, -200), (z*104, -172), (z*92, -172)], n)+D([(z*94, -196), (z*102, -196), (z*101, -176), (z*95, -176)], OC)
    return au(x, y, k, s)
def bout(x, y, k, t=('#6d4516', '#8f5e20', '#c48f3a')):
    """Le bout du cercueil, vu de face. Repère : le milieu du dessous."""
    return au(x, y, k, D([(-40, 0), (40, 0), (52, -34), (44, -62), (-44, -62), (-52, -34)], t[0])+D([(-52, -34), (52, -34), (44, -62), (-44, -62)], t[1])+tr('M-52 -34L-44 -62H44L52 -34', t[2], 2.6)+tr('M-18 -20Q0 -8 18 -20', t[2], 4))
def p4():
    """L'après-midi. Le corbillard avance vers le soleil ; Meursault suit, seul."""
    hy = 470; s = fond(OM)+D([(-10, 250), (1100, 250), (1100, 480), (-10, 480)], '#b78529')+traits(40, (0, 20, 980, 430), OC, 4, (50, 190))+disque()+nue(206, 210, 290, OC)+nue(910, 142, 250, OC)+nue(760, 386, 260, OP)
    s += S([(-10, hy+6, 1), (-10, hy-54, 1), (140, hy-74), (300, hy-30), (430, hy-14), (560, hy-26), (720, hy-20), (880, hy-70), (1090, hy-48, 1), (1090, hy+6, 1)], OB)
    for x, h in ((118, 96), (152, 70), (836, 84), (872, 112), (906, 74)): s += S([(x-h*.13, hy-40), (x-h*.15, hy-40-h*.3), (x, hy-50-h, 1), (x+h*.15, hy-40-h*.3), (x+h*.13, hy-40)], OF)
    s += ''.join(D([(x, hy-18), (x, hy-18-h), (x+w, hy-18-h), (x+w, hy-18)], PS)+D([(x+w*.6, hy-18), (x+w*.6, hy-18-h), (x+w, hy-18-h), (x+w, hy-18)], OM) for x, w, h in ((226, 34, 30), (258, 24, 44), (284, 40, 24), (962, 40, 34), (930, 28, 24)))
    # les champs, en grandes bandes ; la route blanche, droit vers le soleil
    for y, c_ in ((hy, '#a87a27'), (hy+44, OM), (hy+130, '#7d5a1e'), (hy+290, OB), (hy+520, '#3f2d16')): s += S([(-10, y, 1), (270, y+8), (620, y-6), (1100, y+6, 1), (1100, 1400, 1), (-10, 1400, 1)], c_)
    s += touffes(240, (-10, hy+30, 1090, 1100), (OC, OM, OB, '#b78529'), 7, (8, 34))
    r = lambda w: [c0(-w, 0, 60), c0(w, 0, 60), c0(w, 0, 1.6), c0(-w, 0, 1.6)]; s += D(r(1.72), OB)+D(r(1.5), PS)+D(r(1.18), PA)
    R = random.Random(3)
    for i in range(80): z = 1.9*1.05**R.uniform(0, 48); x = R.uniform(-1.1, 1.0); a, b = c0(x, 0, z), c0(x+R.uniform(.1, .5), 0, z); s += tr(L(a, b), PS, max(1.4, 9/z))
    # les ombres viennent vers nous
    a = c0(0, 0, 6.1); s += D([(a[0]-124, a[1]-4), (a[0]+124, a[1]-4), (a[0]+190, a[1]+210), (a[0]-190, a[1]+210)], OF, .82)+corbillard(a[0], a[1], 1.12)
    x, y, k = LUI; s += D([(x-56, y-6), (x+60, y-6), (x+40, 1400), (x-130, 1400)], OF, .82)
    s += touffes(34, (-10, 1180, 100, 1400), (OF, NO, OF, OB), 9, (40, 90))+touffes(40, (980, 1130, 1090, 1400), (OF, NO, OB), 10, (40, 90))
    s += olivier(1, 5, (NO, OF))+olivier(-1, 8, (NO, OF))
    return s+au(x, y, k, lui(14, cycle=.42))+touffes(30, (840, 1330, 1090, 1410), (NO, OF), 12, (60, 100))

# ------------------------------------------------------------ 5 et 6 : la même salle, le jour puis la nuit
def salle56(nuit=0):
    mur, mur2, clair, sol, sol2, joint = (('#27406b', '#1f3357', '#38588c', '#22314f', '#1b2742', '#141d33'), ('#22304f', '#1b2742', '#31446e', '#1f2c49', '#19243d', '#111930'))[nuit]
    s = fond(mur); zf = 7.6; by = c0(0, 0, zf)[1]; R = random.Random(6)
    s += ''.join(D([(i*54-10, -10), (i*54+18, -10), (i*54+18, by), (i*54-10, by)], teinte(mur, mur2, .55)) for i in range(21))+traits(30, (0, 40, 1040, 560), clair, 8, (8, 24))
    # la fenêtre : le grand disque est derrière, à sa place
    x0, x1, y0, y1 = 296, 784, 62, 566; A = f'M{x0} {y1}V{y0+190}C{x0} {y0+60} {x0+110} {y0} 540 {y0}S{x1} {y0+60} {x1} {y0+190}V{y1}Z'
    if nuit: vue = fond(BF)+traits(26, (290, 70, 740, 540), BM, 5, (40, 130))+''.join(el(R.randrange(300, 780), R.randrange(70, 470), q, q, PA) for q in [R.choice((1.8, 2.4, 3.2)) for _ in range(26)])+disque(PA, BM, BC, 206)+nue(380, 430, 200, BM)+nue(700, 236, 170, BM)
    else: vue = fond('#b78529')+traits(24, (290, 70, 740, 540), OC, 5, (40, 130))+disque(PA, OP, OC, 206)+nue(380, 430, 200, OC)+nue(700, 236, 170, OP)
    vue += S([(280, 560, 1), (280, 512, 1), (420, 494), (560, 512), (700, 488), (800, 504, 1), (800, 560, 1)], '#132038' if nuit else OB)+''.join(S([(x-h*.13, 516), (x-h*.15, 500-h*.3), (x, 506-h, 1), (x+h*.15, 500-h*.3), (x+h*.13, 516)], NO if nuit else OF) for x, h in ((338, 74), (366, 54), (738, 80)))
    cadre = NO; s += p(A.replace(f'M{x0} {y1}', f'M{x0} {y1}'), cadre, cadre, 34)+tr(A, clair, 5)+clip(A, vue)+tr(A, cadre, 12)+tr(f'M{x0} 252H{x1}M{x0} 420H{x1}M{x0+122} {y0+30}V{y1}M{x1-122} {y0+30}V{y1}', cadre, 7)+D([(x0-38, y1), (x1+38, y1), (x1+46, y1+20), (x0-46, y1+20)], cadre)+D([(x0-38, y1), (x1+38, y1), (x1+39, y1+5), (x0-39, y1+5)], clair)
    s += D([(-10, by-52), (1100, by-52), (1100, by), (-10, by)], mur2)+D([(-10, by-56), (1100, by-56), (1100, by-51), (-10, by-51)], clair)
    # le sol : de grandes dalles, une seule nappe claire
    z = zf; j = 0
    while z > 1.2:
        a = z*.80
        for i in range(-9, 9):
            q = [c0(i*.8+(j % 2)*.4, 0, z), c0((i+1)*.8+(j % 2)*.4, 0, z), c0((i+1)*.8+(j % 2)*.4, 0, a), c0(i*.8+(j % 2)*.4, 0, a)]
            if q[1][0] < -200 and q[2][0] < 0 or q[0][0] > 1300 and q[3][0] > 1080: continue
            s += D(q, (sol, sol2, teinte(sol, sol2, .5))[(i*2+j) % 3])+tr(poly(q), joint, 3)
        z = a; j += 1
    nappe = [c0(-1.5, 0, 6.9), c0(1.5, 0, 6.9), c0(2.3, 0, 1.5), c0(-2.3, 0, 1.5)]; s += D(nappe, BM if nuit else OC, .42 if nuit else .62)
    for u in (-.5, .5): s += D([c0(u*1.0-.03, 0, 6.9), c0(u*1.0+.03, 0, 6.9), c0(u*1.53+.06, 0, 1.5), c0(u*1.53-.06, 0, 1.5)], joint, .8)
    # le cercueil, fermé, tourné vers la fenêtre : il ne bougera plus
    za, zb = 3.7, 5.65; t = ('#6d4516', '#8f5e20', '#c48f3a', '#a87431') if not nuit else ('#2b2016', '#3c2c1b', '#7f6a49', '#4b3823'); q = lambda x, h, z: c0(x, h, z)
    s += D([q(-.42, 0, zb), q(.42, 0, zb), q(.62, 0, 2.75), q(-.62, 0, 2.75)], NO, .8)
    for z in (5.2, 4.0): w = c0.k(z)*.05; s += tr(L(q(-.36, 0, z), q(.32, .62, z))+L(q(.36, 0, z), q(-.32, .62, z)), NO, w)
    s += D([q(-.36, .98, za), q(.36, .98, za), q(.30, .98, zb), q(-.30, .98, zb)], t[3])+D([q(-.30, 1.0, za), q(.30, 1.0, za), q(.25, 1.0, zb), q(-.25, 1.0, zb)], t[2] if not nuit else '#5d4a30')+tr(L(q(0, 1.0, za-.0), q(0, 1.0, zb-.1))+L(q(-.15, 1.0, 5.1), q(.15, 1.0, 5.1)), t[0], 5)
    b = q(0, .60, za); s += bout(b[0], b[1], c0.k(za)*.38/62, t[:3])
    # une chaise de paille, à droite
    a, b = c0(1.32, 0, 3.55); k = c0.k(3.55); P_ = PS if not nuit else '#5b5a55'
    s += D([(a-.2*k, b), (a+.24*k, b), (a+.5*k, b+.32*k), (a+.02*k, b+.32*k)], NO, .6)+''.join(tr(f'M{a+x*k:.0f} {b-h0*k:.0f}V{b-h*k:.0f}', NO, .036*k) for x, h0, h in ((-.18, .05, .92), (.18, .05, .92), (-.21, 0, .45), (.21, 0, .45)))+''.join(D([(a-.18*k, b-h*k), (a+.18*k, b-h*k), (a+.18*k, b-(h-.07)*k), (a-.18*k, b-(h-.07)*k)], NO) for h in (.90, .74))+D([(a-.18*k, b-.50*k), (a+.18*k, b-.50*k), (a+.22*k, b-.44*k), (a-.22*k, b-.44*k)], P_)+D([(a-.22*k, b-.44*k), (a+.22*k, b-.44*k), (a+.22*k, b-.40*k), (a-.22*k, b-.40*k)], OB if not nuit else N2)
    return s, (a, b-.47*k, k)
def p5():
    """On attend qu'il s'approche. Il regarde ailleurs."""
    s, _ = salle56(0); a, b = c0(.88, 0, 5.0); k = c0.k(5.0)*1.68/138; s += D([(a-30, b-4), (a+30, b-4), (a+70, b+150), (a-14, b+150)], NO, .5)+au(a, b, k, gardien(-90))
    x, y, k = LUI; return s+D([(x-50, y-6), (x+56, y-6), (x-10, 1400), (x-190, 1400)], NO, .7)+au(x, y, k, lui(-90))
def p6():
    """La nuit. Il fume, là, à côté d'elle ; le bol de café au lait refroidit sur la chaise."""
    s, (bx, by, bk) = salle56(1); x, y, k = LUI
    # le bol
    w = .115*bk; s += S([(bx-w, by-.15*bk, 1), (bx+w, by-.15*bk, 1), (bx+w*.8, by-.05*bk), (bx+w*.4, by, 1), (bx-w*.4, by, 1), (bx-w*.8, by-.05*bk)], PA)+S([(bx+w*.35, by-.15*bk, 1), (bx+w, by-.15*bk, 1), (bx+w*.8, by-.05*bk), (bx+w*.4, by, 1), (bx+w*.1, by, 1)], PS)+el(bx, by-.15*bk, w, w*.24, '#b98a4e')+''.join(tr(f'M{bx+d:.0f} {by-.20*bk:.0f}q{-12} -16 0 -32t0 -32', PS, 4, .7) for d in (-10, 10))
    s += D([(x-50, y-6), (x+56, y-6), (x-10, 1400), (x-190, 1400)], NO, .7)+au(x, y, k, lui(90))
    # la cigarette, et la fumée qui traverse la lune
    mx, my = x+9.3*k, y-119.4*k; s += tr(f'M{mx:.0f} {my:.0f}l34 -5', PA, 8)+el(mx+37, my-5.5, 5.5, 5.5, OC)
    A_, C_ = [], []
    P_ = spl([(mx+38, my-12), (mx+52, my-60), (mx+30, my-120), (mx+92, my-176), (mx+190, my-190), (mx+262, my-240), (mx+226, my-318), (mx+282, my-392), (mx+372, my-430), (mx+440, my-520)])
    for i, (u, v) in enumerate(P_): f = i/(len(P_)-1); (a, b), (d, e) = P_[max(0, i-1)], P_[min(len(P_)-1, i+1)]; l = math.hypot(d-a, e-b) or 1; w = (2+15*f**.8*abs(math.sin(f*9+.4))+5*f)*min(1, (1-f)*6); A_.append((u-(e-b)/l*w, v+(d-a)/l*w)); C_.append((u+(e-b)/l*w, v-(d-a)/l*w))
    return s+D(A_+C_[::-1], BP, .92)
def spl(P, n=12):
    o = []
    for i in range(len(P)-1):
        a, b, c, d = P[max(0, i-1)], P[i], P[i+1], P[min(len(P)-1, i+2)]
        for j in range(n): t = j/n; o.append(tuple(.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(3*b[k]-a[k]-3*c[k]+d[k])*t**3) for k in (0, 1)))
    return o+[P[-1]]

# ------------------------------------------------------------ 7
def p7():
    """Le matin. La terre est refermée. L'arbre pleure ; lui, non."""
    R = random.Random(17); hy = 690; s = fond(BF)+D([(-10, 380), (1100, 380), (1100, 700), (-10, 700)], '#2b4d80')+traits(40, (0, 30, 980, 620), BM, 4, (50, 190))+disque(PA, BM, BC)
    s += S([(-10, hy, 1), (-10, hy-60, 1), (180, hy-84), (420, hy-40), (700, hy-64), (930, hy-96), (1090, hy-70, 1), (1090, hy, 1)], '#20395f')
    for y, c_ in ((hy-10, '#2a4775'), (hy+84, '#243c65'), (hy+226, '#1b2d4e'), (hy+420, '#131c31')): s += S([(-10, y+16, 1), (280, y-4), (560, y-10), (840, y+2), (1100, y+20, 1), (1100, 1400, 1), (-10, 1400, 1)], c_)
    for x, y, k in ((104, 742, .9), (190, 716, .7), (958, 730, .85), (886, 712, .65), (1020, 790, 1.1), (54, 806, 1.15)): s += au(x, y, k, D([(-6, 0), (-6, -62), (6, -62), (6, 0)], BM)+D([(-22, -38), (-22, -49), (22, -49), (22, -38)], BM)+S([(-34, 6, 1), (-20, -8), (20, -8), (34, 6, 1)], BF))
    # le saule : le tronc, les branches, puis des centaines de feuilles qui tombent jusqu'au sol
    tr_ = S([(500, 900, 1), (534, 800), (538, 640), (520, 500), (470, 380), (400, 290), (414, 280), (500, 356), (548, 420), (556, 300), (548, 190), (562, 188), (584, 300), (590, 420), (650, 340), (740, 276), (748, 288), (672, 382), (618, 500), (606, 640), (612, 800), (652, 900, 1)], NO)
    brins = []
    for i in range(118):
        u = R.uniform(-1, 1); x0 = 566+u*400*R.uniform(.55, 1); y0_ = 96+210*abs((x0-566)/400)**2.2+R.uniform(-14, 60); lon = R.uniform(320, 560)*(1-.18*abs(u)); y1 = min(y0_+lon, 850+R.uniform(-30, 26)); z = R.random()
        if abs(x0-500) < 190: y1 = min(y1, R.uniform(300, 500) if z < .8 else 540)
        brins.append((z, x0, y0_, y1))
    def brin(z, x0, y0_, y1, tons):
        s = ''; dx = (x0-566)*.16; P_ = [(x0+dx*math.sin(v*1.5)+6*math.sin(v*5+x0), mix(y0_, y1, v)) for v in [q/14 for q in range(15)]]; s += tr(L(*P_), tons[0], 2.6); n = int((y1-y0_)/17)
        for q in range(n): v = (q+.5)/n; i = min(13, int(v*14)); a, b = P_[i], P_[i+1]; f = v*14-i; s += feuille(mix(a[0], b[0], f)+(6 if q % 2 else -6), mix(a[1], b[1], f)+6, R.uniform(10, 15), (-22 if q % 2 else 22)+R.uniform(-9, 9), R.choice(tons))
        return s
    brins.sort(); s += ''.join(brin(*b, ('#1f3a66', BF, '#27497c')) for b in brins[:46])+tr_
    s += ''.join(brin(*b, (BM, BC, BF, BM)) for b in brins[46:88])
    # la tombe refermée, une croix de bois ; lui, de dos
    s += S([(588, 884, 1), (614, 846), (690, 828), (772, 846), (806, 884, 1)], OB)+S([(604, 868), (640, 842), (700, 832), (740, 842), (690, 850), (640, 862)], OM)+''.join(el(R.uniform(610, 790), R.uniform(852, 880), 4, 3, OM) for _ in range(16))+D([(690, 838), (704, 838), (704, 706), (690, 706)], OM)+D([(656, 752), (738, 752), (738, 738), (656, 738)], OM)+D([(698, 838), (704, 838), (704, 706), (698, 706)], OB)
    s += touffes(130, (-10, 850, 1090, 1130), ('#2f4f82', BF, '#16233d'), 5, (12, 40))
    s += D([(388, 888), (434, 888), (430, 1090), (300, 1090)], NO, .6)+au(410, 894, 2.15, lui(0))
    s += ''.join(brin(*b, (BC, BP, BM, BP)) for b in brins[88:] if abs(b[1]-500) > 230)
    # ses larmes à lui, l'arbre
    for x, y, q in ((214, 884, 9), (306, 916, 7), (838, 900, 9), (922, 872, 8), (256, 700, 7), (742, 610, 7), (150, 930, 7), (984, 924, 8), (330, 760, 7), (812, 742, 7)): s += S([(x, y-q*2.5, 1), (x+q*.8, y-q*.4), (x+q*.7, y+q*.7), (x, y+q*1.1), (x-q*.7, y+q*.7), (x-q*.8, y-q*.4)], PA)
    return s+touffes(80, (-10, 1200, 1090, 1400), (NO, '#0a0c14', N1), 15, (40, 100))

# ------------------------------------------------------------ 8 et 9 : le port
def ciel_mer(hy, tons=(BM, BF, '#1b3258', '#15233f')):
    s = fond(OM)+D([(-10, 250), (1100, 250), (1100, hy), (-10, hy)], '#b78529')+traits(40, (0, 20, 980, hy-60), OC, 14, (50, 190))+disque()+nue(190, 180, 300, OC)+nue(900, 250, 280, OC)+nue(320, 410, 240, OP)
    h = (1400-hy)/len(tons)
    for i, c_ in enumerate(tons): y = hy+h*i*(.72+.09*i); s += S([(-10, y, 1)]+[(x, y+(0 if i == 0 else 9*math.sin(x/140+i*2))) for x in range(90, 1080, 90)]+[(1100, y, 1), (1100, 1400, 1), (-10, 1400, 1)], c_)
    return s
def reflet(hy, y1, graine=2, w0=120):
    R = random.Random(graine); s = ''; y = hy+12
    while y < y1: v = (y-hy)/(1360-hy); w = w0*(.8+.7*v)*R.uniform(.45, 1.05); x = SX+R.uniform(-26, 26); s += S([(x-w, y, 1), (x-w*.2, y-3-6*v), (x+w*.3, y-2-5*v), (x+w, y, 1), (x+w*.2, y+3+7*v), (x-w*.3, y+3+6*v)], R.choice((PA, PA, OP, OC))); y += 15+22*v
    return s
def p8():
    """Le lendemain. Tout en haut du plongeoir, devant le soleil."""
    hy = 700; s = ciel_mer(hy); R = random.Random(8)
    # Alger au loin, blanche, qui descend vers le port
    s += S([(-10, hy, 1), (-10, hy-170, 1), (90, hy-176), (210, hy-120), (330, hy-60), (440, hy, 1)], OB)
    for y in range(hy-140, hy, 21):
        x = -12
        while x < 60+(y-hy+140)*2.5+60: w = R.uniform(18, 34); h = R.uniform(18, 34); s += D([(x, y+24), (x, y-h+12), (x+w, y-h+12), (x+w, y+24)], R.choice((PS, OP, OC)))+D([(x+w*.62, y+24), (x+w*.62, y-h+12), (x+w, y-h+12), (x+w, y+24)], OM)+(D([(x+w*.2, y-h+20), (x+w*.38, y-h+20), (x+w*.38, y-h+28), (x+w*.2, y-h+28)], OB) if R.random() < .6 else ''); x += w-1
    s += D([(-10, hy-6), (470, hy-6), (486, hy+8), (-10, hy+8)], OF)+traits(60, (0, hy+20, 1000, 1340), BC, 15, (40, 190), 3.6, 5)+traits(26, (0, 980, 1000, 1340), NO, 16, (40, 170), 3.6, 5)+reflet(hy, 1350)
    # le plongeoir : deux grands montants, des croisillons, deux planches
    n = NO; X = lambda y, z: 818+z*(74+(y-420)*.11)
    for z in (-1, 1): s += D([(X(400, z)-9, 400), (X(400, z)+9, 400), (X(1010, z)+13, 1010), (X(1010, z)-13, 1010)], n)
    for a, b in ((492, 640), (640, 800), (800, 975)): s += tr(f'M{X(a, -1):.0f} {a}L{X(b, 1):.0f} {b}M{X(a, 1):.0f} {a}L{X(b, -1):.0f} {b}M{X(b, -1):.0f} {b}H{X(b, 1):.0f}', n, 8)
    s += D([(556, 482), (930, 478), (930, 500), (556, 494)], n)+D([(560, 482), (930, 478), (930, 482), (560, 485)], OC)+D([(640, 760), (946, 756), (946, 776), (640, 770)], n)+D([(644, 760), (946, 756), (946, 760), (644, 763)], OC)
    s += tr('M742 480V392H926V478M742 436H926', n, 6)+tr(f'M916 400V1000M944 400V1000'+''.join(f'M916 {y}H944' for y in range(420, 1000, 26)), n, 5)
    for i, w in enumerate((150, 120, 136, 90, 110, 60)): s += D([(818-w, 1016+i*17), (818+w, 1016+i*17), (818+w*.8, 1024+i*17), (818-w*.8, 1024+i*17)], n, .85)
    s += D([(690, 1000), (946, 1000), (958, 1022), (678, 1022)], n)
    s += au(596, 483, 1.86, lui(-90, 1)+calecon(-90))
    for x, y, k in ((262, 330, 1.), (330, 296, .7), (214, 392, .6)): s += tr(f'M{x-40*k} {y-14*k}Q{x-14*k} {y-20*k} {x} {y}Q{x+14*k} {y-20*k} {x+42*k} {y-12*k}', n, 6*k)
    # au bord : les rochers du môle
    for P_ in ([(-10, 1130, 1), (70, 1120), (130, 1180), (230, 1196), (290, 1270), (390, 1300), (430, 1400, 1), (-10, 1400, 1)], [(1100, 1190, 1), (1010, 1200), (960, 1262), (860, 1290), (800, 1400, 1), (1100, 1400, 1)]): s += S(P_, NO)
    return s+S([(20, 1150), (66, 1136), (110, 1188), (60, 1200)], N2)+S([(170, 1212), (224, 1210), (262, 1270), (190, 1262)], N2)+S([(1000, 1222), (1070, 1212), (1080, 1262), (1010, 1262)], N2)
def p9():
    """Le même après-midi, rhabillés : il a retrouvé Marie. Les cabines des bains, la mer, et le plongeoir au loin."""
    hy = 560; c = Cam(540, hy, 900, 2.2); R = random.Random(5); s = ciel_mer(hy)+S([(-10, hy, 1), (-10, hy-60, 1), (150, hy-64), (300, hy-22), (400, hy, 1)], OB)+traits(30, (0, hy+14, 1000, 720), BC, 25, (30, 120), 3.4, 3)+reflet(hy, 716, 4, 104)
    x, y, k = 664, hy+34, .165; s += ''.join(D([(x+z*13-2, y), (x+z*13+2, y), (x+z*10+2, y-74), (x+z*10-2, y-74)], NO) for z in (-1, 1))+tr(f'M{x-46} {y-66}H{x+14}M{x-28} {y-32}H{x+14}M{x-13} {y-6}L{x+11} {y-32}L{x-11} {y-66}M{x+13} {y-6}L{x-11} {y-32}L{x+11} {y-66}', NO, 3.4)
    # la plage, puis le chemin de planches, droit vers la mer
    b = c(0, 0, 13.0)[1]; s += S([(-10, b, 1), (260, b-6), (820, b-4), (1100, b+4, 1), (1100, 1400, 1), (-10, 1400, 1)], OC)+S([(-10, b, 1), (260, b-6), (820, b-4), (1100, b+4, 1), (1100, b+15, 1), (820, b+8), (260, b+7), (-10, b+13, 1)], PA)+traits(70, (0, b+30, 1040, 1340), OM, 6, (16, 70), 3.4, 3)
    s += D([c(-1.28, 0, 12.6), c(1.28, 0, 12.6), c(1.28, 0, 1.6), c(-1.28, 0, 1.6)], OB); z = 12.6; i = 0
    while z > 1.7: a = z-.34 if z > 5 else z-.30; s += D([c(-1.2, 0, z), c(1.2, 0, z), c(1.2, 0, a+.045), c(-1.2, 0, a+.045)], (PA, PS, '#ead9b0', PS)[(i*7+i//3) % 4]); z = a; i += 1
    # les cabines, rayées, de chaque côté
    zs = [11.6, 9.75, 7.9, 6.05, 4.2, 2.35]
    for n, z1 in enumerate(zs):
        z0 = z1-1.5; t = min(1, max(0, (n-1)/4.4))
        for sg in (-1, 1):
            X = sg*2.0; F_ = lambda u, h: c(X, h, mix(z1, z0, u)); om = lambda q: teinte(q, NO, t*.86); hh = lambda u: 2.15+.75*(1-abs(2*u-1))
            s += D([c(X, 0, z0), c(X+sg*3, 0, z0), c(X+sg*3, 2.15, z0), c(X, 2.15, z0)], teinte(OF, NO, .3+.7*t))
            for q in range(8): u, v = q/8, (q+1)/8; s += D([F_(u, 0), F_(v, 0), F_(v, hh(v)), F_(u, hh(u))], om((BM, PA) [q % 2] if (n+(sg > 0)) % 2 else (OC, PA)[q % 2]))
            s += D([F_(.30, 0), F_(.70, 0), F_(.70, 1.75), F_(.30, 1.75)], om(BF if (n+(sg > 0)) % 2 else OB))+tr(L(F_(.30, 0), F_(.30, 1.75), F_(.70, 1.75), F_(.70, 0)), om(PS), max(2, 13/z1))+el(*F_(.62, .9), max(1.6, 16/z0), max(1.6, 16/z0), om(PA))
            for a, b_ in ((-.10, .5), (.5, 1.10)): s += D([F_(a, hh(max(0, min(1, a)))-.12), F_(b_, hh(max(0, min(1, b_)))-(.12 if b_ > 1 else 0)), F_(b_, hh(max(0, min(1, b_)))+(.03 if b_ > 1 else .15)), F_(a, hh(max(0, min(1, a)))+(.03 if a < 0 else .15))], NO)
            s += D([c(X, 0, z1), c(X, 0, z0), c(X-sg*.55, 0, z0-.5), c(X-sg*.55, 0, z1-.5)], OF, .45)
    # eux deux
    y = c(0, 0, 6.0)[1]; k = c.k(6.0)*1.76/138
    for x, w in ((502, 26), (578, 22)): s += D([(x-w, y-3), (x+w, y-3), (x+w*2.1+(x-540)*.7, y+300), (x-w*2.1+(x-540)*.7, y+300)], OF, .8)
    return s+au(500, y, k, lui(24))+au(580, y, k*.955, elle(-52))
if __name__ == '__main__':
    import cv2
    d = Path(sys.argv[1]); d.mkdir(parents=True, exist_ok=True)
    for n in (sys.argv[2:] or range(4, 10)): cv2.imwrite(str(d/f'p{n}.png'), cv2.cvtColor(rendu(globals()[f'p{n}']()), cv2.COLOR_RGB2BGR))
