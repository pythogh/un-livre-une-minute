"""Livre 4 · essai animé des plans 1 à 3, raccords compris, calé sur la voix.
PYTHONPATH=outils python3 livres/04-dostoievski-crime-et-chatiment/recomposition/anim_1_3.py"""
import copy, io, math, sys, concurrent.futures as cf
from pathlib import Path
ICI = Path(__file__).resolve().parent
import numpy as np, resvg_py
from PIL import Image
import planches as Q, affiches as A
from matiere import matiere
from piece3d import piece3d
from affiches import L, p, el, g, clip, INK, CREAM, ET, _c

FPS, T1, T2, FIN = 15, 1.54, 4.32, 7.68
W, H = 1080, 1360
OUT = Path(__import__("os").environ.get("SORTIE", "out/anim-1-3"))


def rampe(a, b, t):
    f = max(0., min(1., (t-a)/(b-a))); return f*f*(3-2*f)
def sort(a, b, t):
    f = max(0., min(1., (t-a)/(b-a))); return 1-(1-f)**3
S = lambda x: ET.tostring(x, encoding='unicode')
def mv(x, t): x.set('transform', t+' '+x.get('transform', ''))


SIL = (p('M724 238Q788 217 866 241L836 751L858 1480H672L712 866Z', INK, INK, 26*0+20)
       + p('M140 283Q410 408 675 327L936 307L950 615L713 634Q420 672 167 922Q60 631 140 283Z', INK, INK, 14))


def plan1(t):
    L(1, 0); z = copy.deepcopy(_c[1])
    noir = rampe(1.10, 1.40, t)
    fond = ''.join(S(x) for x in z[:144] if x.tag != 'filter' and not x.get('filter'))
    h = z[144]; o = next(x for x in h if x.tag == 'g')
    # le regard glisse vers nous, puis la paupière tombe
    gx = -46*(1-rampe(.28, .62, t))
    for i in (5, 6, 7): mv(o[i], f'translate({gx} {-.08*gx})')
    mv(o[3], f'translate(0 {16*rampe(.95, 1.16, t) - 8*rampe(.25, .6, t)*(1-rampe(.9, 1.1, t))})')
    k = 1 - .97*rampe(.98, 1.16, t)
    for i in range(4, 9): mv(o[i], f'translate(0 {590*(1-k)}) scale(1 {k})')
    bal = -3.2*(1-sort(0, .85, t))
    hache = f'<g transform="rotate({bal} 640 1500)">{S(h)}</g>'
    leve = lever(t) if t > 1.30 else ''
    return fond + p('M-10 -10H1100V1400H-10Z', INK, op=rampe(1.08, 1.36, t)) + leve + hache + g('rotate(13 778 536)', SIL, noir)


X, Y, R = 540, 664, 494            # la pièce tient entière dans le cadre
RAYON = lambda t: R*max(.001, sort(1.30, 2.05, t))
TOUR = lambda t: -70*(1-sort(1.30, 2.25, t))


def lever(t): return piece3d(X, Y, RAYON(t), 0, TOUR(t))


def plan2(t):
    s = p('M-10 -10H1100V1400H-10Z', INK) + g('', L(2, 1), .35*rampe(1.7, 2.2, t)*(1-rampe(3.62, 3.90, t)))
    coup = 3.62                                             # « idée » : la hache s'abat
    u = max(0, t-coup); bati = t >= coup
    arme = 9*rampe(2.75, 3.42, t)*(1-rampe(3.50, coup, t)) - 2.4*math.exp(-u*11)*math.cos(u*38)*bati
    choc = 13*math.exp(-u*9)*math.sin(u*48)*bati
    recul = 1 - .17*sort(1.50, 2.05, t)                     # la hache part à la taille du plan 1, puis recule avec la pièce
    axe = g(f'translate({X} {Y}) scale({recul:.4f}) translate({-X} {-Y}) rotate({arme} 600 1480) rotate(13 778 536)', SIL)
    bascule = 90*rampe(3.66, 3.98, t)
    if t < 3.90:
        r = RAYON(t)*(1+.02*math.sin(rampe(1.95, 2.35, t)*math.pi))
        q = rampe(2.15, 2.80, t); b = -900+1800*q; k = r/592
        eclat = g(f'scale({k:.4f})', clip('M0 -555A555 555 0 1 0 .1 -555Z', p(f'M{b-60} -640H{b+110}L{b-250} 640H{b-420}Z', CREAM) + p(f'M{b+140} -640H{b+176}L{b-184} 640H{b-220}Z', CREAM)), .85)
        # l'ombre de la hache est sur la face : elle se tourne avec elle
        return s + piece3d(X+choc, Y+choc*.5, r, bascule, TOUR(t), eclat) + axe
    # sur la tranche, la pièce part en roulant dans le couloir qui s'allume
    v = min(1, (t-3.90)/(T2-3.90)); f = v*v*(3-2*v)
    s = scene3(T2, piece=False, ouvre=rampe(3.92, 4.44, t)*.999)
    r = R + (R3-R)*f
    return s + ombre3(X+(X3-X)*f, Y+(Y3-Y)*f + r, r, f) + piece3d(X+(X3-X)*f, Y+(Y3-Y)*f, r, bascule-7*f, 420*v*v)


# plan 3 : la pièce remonte tout le couloir et disparaît dans la porte, sur « l'arrêter »
HZ = 735; X3, SOL3, R3 = 560, 1330, 150; Y3 = SOL3-R3
XP, SOLP = 566, 902                                         # seuil de la porte
def ombre3(x, sol, r, op): return p(f'M{x-r*.13:.1f} {sol-r*.05:.1f}H{x+r*.13:.1f}L{x+r*.34:.1f} {sol+r*.95:.1f}H{x-r*.22:.1f}Z', INK, op=.42*op)


VX, VY = 540, 735                                           # point de fuite : la porte, au fond
PRES = (902-VY)/(1180-VY)                                   # le policier est bien plus près de nous que la porte
def avance(t, u=0.):
    """Caméra du 03 au 04 : agrandissement au fond, et au plan du policier (il passe de part et d'autre de nous)."""
    E = (1+.10*rampe(T2+.3, 7.2, t))*math.exp(math.log(9.4/1.10)*u); d = 1-(1-1/E)/PRES
    return E, (1/d if d > .06 else 0)


def jambes(t):
    """Un policier de dos, immobile : bottes, bas de manteau, sabre. On ne voit rien d'autre."""
    J = 'M610 120L712 470C728 560 742 640 748 716L758 1068L752 1128L758 1186H806L822 1172C880 1184 950 1204 1018 1200C1050 1196 1046 1162 1010 1142C972 1120 950 1098 946 1062L974 720L1000 440L1030 120Z'
    botte = 'M742 700Q860 742 980 700L977 724Q860 768 744 724Z'
    un = (p(J, INK) + p('M902 760C916 860 908 960 896 1066L926 1066C940 960 948 860 950 752Z', '#463330') + p('M946 400L968 400L952 700H928Z', '#c8182c')
          + p(botte, '#463330') + p('M742 700Q860 742 980 700', 'none', '#c49a36', 4) + p('M758 1150H812', 'none', '#463330', 5))
    o = un + g('translate(1080 0) scale(-1 1)', un)
    # le sabre, pendu à gauche, bat à peine
    o += g(f'rotate({1.1*math.sin(1.7*t):.2f} 250 300)', p('M262 250C236 520 176 800 66 1040', 'none', '#c49a36', 40) + p('M262 250C236 520 176 800 66 1040', 'none', INK, 28)
           + p('M112 930C98 974 82 1008 66 1040', 'none', '#c49a36', 40) + p('M232 470L262 478M206 590L236 600', 'none', '#c49a36', 12))
    o += p('M-400 -400H1480V430C1240 470 900 440 554 356L542 40H538L526 356C180 440 -160 470 -400 430Z', INK) + p('M-400 418C-160 458 180 428 526 344L538 40H542L554 344C900 428 1240 458 1480 418', 'none', '#c49a36', 5)
    for y in (70, 190): o += el(462, y, 17, 17, '#c49a36') + el(618, y, 17, 17, '#c49a36')
    return o


def porte3(battant=True):
    z = _c[3]; return ''.join(S(x) for x in z[64:70 if battant else 68])


def scene3(t, u=0., pan=(0., 0.), piece=True, ouvre=1., dehors=''):
    """dehors : ce qu'on voit par la porte, dessiné entre elle et le policier (raccord 03 → 04)."""
    L(3, 0); E, K = avance(t, u); vx, vy = VX+pan[0], VY+pan[1]
    loin = lambda q: g(f'translate({vx:.2f} {vy:.2f}) scale({E:.4f}) translate({-VX} {-VY})', q)
    pres = lambda q: g(f'translate({vx:.2f} {vy:.2f}) scale({K:.4f}) translate({-VX} {-VY})', q)
    lames = ''.join(p(f'M{VX+k*52} 885L{VX+k*52*(4000-VY)/150:.0f} 4000', 'none', '#806045', 3, .55) for k in range(-16, 17))
    s = loin(p('M-3000 -3000H4000V890H-3000Z', '#c49a36') + p('M-3000 -3000H4000V-20L-3000 1500Z', INK, op=.20) + p('M-3000 868H4000V889H-3000Z', '#463330')
             + p('M-3000 885H4000V4000H-3000Z', '#dcbd72') + lames + p(f'M467 885H614L{VX+74*20.8:.0f} 4000H{VX-73*20.8:.0f}Z', '#f6e8cb') + porte3(not dehors)) + dehors
    if K: s += pres(p('M758 1184L1020 1200L2300 4000H1950Z', INK) + p('M322 1184L60 1200L-1220 4000H-870Z', INK))
    corps = pres(jambes(t)) if K else ''
    if piece:
        entre = 6.42                                        # la pièce franchit le seuil
        n = min(1, max(0, t-T2)/(entre-T2)); z0, z1 = 1/(SOL3-HZ), 1/(SOLP-HZ)   # vitesse constante au sol
        sol = HZ + 1/(z0+(z1-z0)*n**.92); r = R3*(sol-HZ)/(SOL3-HZ); x = X3+(XP-X3)*n + 5*math.sin(n*11)*(1-n); dans = rampe(entre-.10, entre+.34, t)
        r *= 1-.38*dans; pc = loin(g('', ombre3(x, sol-14*dans, r, 1) + piece3d(x, sol-14*dans-r, r, 83+5*math.sin(n*9), 420+1500*n), 1-dans))
        s += (pc + corps) if sol < 1180 else (corps + pc)
    else: s += corps
    if ouvre < 1: s += p(f'M-10 -10H{540-560*ouvre:.0f}V1400H-10Z', INK) + p(f'M1100 -10H{540+560*ouvre:.0f}V1400H1100Z', INK)   # les deux moitiés du noir s'écartent et deviennent ses jambes
    return s


def plan3(t): return scene3(t, ouvre=rampe(3.92, 4.44, t) if t < 4.44 else 1.)


def image(i):
    t = i/FPS
    s = plan1(t) if t < T1 else plan2(t) if t < T2 else plan3(t)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">{Q.riso.defs(3)}{A.TRAMES}{s}</svg>'
    im = Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=svg, width=W, height=H))).convert('RGB')
    Image.fromarray(matiere(np.asarray(im), i//3 % 3)).save(OUT/f'{i:04}.jpg', quality=96)


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    for f in OUT.glob('*.jpg'): f.unlink()
    with cf.ProcessPoolExecutor(2) as ex: list(ex.map(image, range(int(FIN*FPS)), chunksize=8))
