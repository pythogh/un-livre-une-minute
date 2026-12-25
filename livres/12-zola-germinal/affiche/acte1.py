"""Germinal, planches 1 à 5. python3 livres/12-zola-germinal/affiche/acte1.py [numéros]  →  out/germinal/pNN.jpg"""
from monde import *


def p1(): return ciel()+pays()+mine()+sol()+lui()+corbeaux([(860, 330, .7), (930, 290, .55), (820, 270, .5)])
def p2(): return ciel()+pays()+mine()+sol()+lui()+foule()


QUATORZE = [(u, z) for z, us in ((92, (-3.15, -1.45, 1.45, 3.15)), (176, (-1.62, -.60, .60, 1.62)), (292, (-1.42, -.70, .70, 1.42)), (452, (-.68, .68))) for u in us]
def pioche(n, casquette=False, pen=0):
    """Une pioche plantée par le manche, 138 de haut : de loin, une croix."""
    o = tr('M0 2V-128', n, 7)+p('M-44 -108Q-24 -127 -7 -128V-136H7V-128Q24 -127 44 -108Q22 -117 7 -116H-7Q-22 -117 -44 -108Z', n)
    if casquette: o += p(poly(lissage([(-15, -131, 1), (-16, -139), (-8, -147), (6, -148), (16, -142), (17, -134), (15, -131, 1)], 6)), n)
    return g(f'rotate({pen})', o)


def p3():
    """La foule a disparu. Il reste quatorze pioches plantées dans la neige."""
    s = ciel()+pays()+mine()+sol(); r = random.Random(9); n = T['noir']
    for i, (u, z) in enumerate(QUATORZE):
        y = HZ+z; x = u_(u, y); t = .56*z+44; pen = r.uniform(-7, 7); f = pioche(n, False, pen)
        s += ombre(x, y, t, pioche(T['ombre'], False, pen), 1.25)+g(f'translate({x+2.4:.1f} {y-1.6:.1f}) scale({t/138:.3f})', f.replace(n, T['filet']))+g(f'translate({x:.1f} {y:.1f}) scale({t/138:.3f})', f)+congere(x, y+2, t*.17, t*.07, i)
    return s+corbeaux([(860, 330, .7), (930, 290, .55)])


def p4():
    """Il grimpe le terril, de profil, contre le vent ; la crête lui cache les jambes."""
    pente = lambda x: 672-.30*(x-540)+10*math.sin(x/90)+5*math.sin(x/31); crete = [(x, pente(x)) for x in range(-40, 1140, 14)]; r = random.Random(2)
    s = ciel()+pays()+p(f'M-10 {HZ}H1100V1400H-10Z', T['sol'][1])
    f = profil('casquette', B=[((12, -86), (17, -68)), ((-13, -84), (-8, -64))], penche=9)+g('translate(27 -57)', p(poly(lissage([(-8, -7), (-9, 4), (0, 9), (10, 5), (10, -5), (1, -10)], 6)), T['noir'])+p('M-1 -8L-6 -15L1 -11L7 -16L5 -7Z', T['noir']))
    s += pose(f, SX-6, pente(SX)+52, 270, 1, T['anneaux'][1], -3.4)
    s += houille(poly([(-40, 1420)]+crete+[(1140, 1420)]), 9, lambda x, y, r: 3.4+(y-pente(x))/105+r.uniform(-1.5, 1.5)+abs(x-560)/600-(1.4 if r.random() < .14 else 0))
    s += p(poly([(x, y-1) for x, y in crete]+[(x, y+9+7*math.sin(x/37)+5*math.sin(x/13)) for x, y in crete[::-1]]), T['blanc'])
    for _ in range(40): x = r.uniform(0, 1080); y = pente(x)+5; l = r.uniform(14, 40); s += tr(f'M{x:.0f} {y:.0f}q{-l*.1:.0f} {-l*.6:.0f} {-l*.7:.0f} {-l*.8:.0f}', T['noir'], 3)
    return s


def anneau_puits(graine=14, clair=T['anneaux'][2]):
    """Les parois du puits vues d'en bas : des anneaux de facettes, clairs près du jour."""
    r = random.Random(graine); s = fond(PU[-1]); N = 30; R_ = [SR]
    while R_[-1] < 1300: R_.append(R_[-1]*1.13+8)
    G = [[(SX+(q*(1+r.uniform(-.045, .045) if i else 1))*math.cos((j+.5*(i % 2))*math.tau/N+(r.uniform(-.05, .05) if i else 0)), SY+(q*(1+r.uniform(-.04, .04) if i else 1))*math.sin((j+.5*(i % 2))*math.tau/N)) for j in range(N)] for i, q in enumerate(R_)]
    co = [r.choice((-.5, .2, .9)) for _ in R_]
    for i in range(len(R_)-1):
        for j in range(N):
            a, b, c, d = G[i][j], G[i][(j+1) % N], G[i+1][j], G[i+1][(j+1) % N]
            for t in (((a, b, c), (b, d, c)) if i % 2 == 0 else ((a, b, d), (a, d, c))):
                my = sum(q[1] for q in t)/3; k = i*.78+(co[i]+r.uniform(-.75, .75))*min(1, .25+i*.3)+(.8 if my < SY else -.3); c_ = PU[int(max(0, min(9, k)))]; s += p(poly(t), c_, c_, 1.2)
    return s


def plateforme(x, y, n, l=66, gens=((-46, 88, 'b'), (18, 90, 'b'), (48, 84, 'c')), etienne_=-14):
    """Quatre hommes debout sur un plateau à rambarde : on ne voit pas leurs jambes."""
    s = ''.join(g(f'translate({x+dx} {y+1})', dos(random.Random(i+3), h, n, n, 0, genre=q)) for i, (dx, h, q) in enumerate(gens))+(etienne(x+etienne_, y+1, 94, noir=n, filet=None) if etienne_ is not None else '')
    return s+p(f'M{x-l-14} {y}H{x+l+14}L{x+l+6} {y+15}H{x-l-6}Z', n)+p(f'M{x-l-8} {y-42}H{x+l+8}V{y+4}H{x-l-8}Z', n)+tr(f'M{x-l-8} {y-34}H{x+l+8}', T['anneaux'][2], 2.4, .8)


def p5():
    """Du fond du puits : le disque est devenu l'ouverture, tout en haut."""
    n = T['noir']; y = SY+80; s = anneau_puits()+el(SX, SY, SR+3, SR+3, T['soleil'])
    s += p(f'M{SX-SR-46} {SY-150}H{SX+SR+46}V{SY-128}H{SX-SR-46}Z', n)+tr(f'M{SX-60} {SY-130}L{SX} {SY-86}L{SX+60} {SY-130}', n, 7)+el(SX, SY-104, 24, 24, n)+el(SX, SY-104, 13, 13, 'none', T['soleil'], 3)
    return s+tr(f'M{SX} {SY-90}V{y-118}', n, 6)+tr(f'M{SX} {y-120}L{SX-72} {y-38}M{SX} {y-120}L{SX+72} {y-38}', n, 4)+plateforme(SX, y, n)


def main(ns, espace):
    out = Path('out/germinal'); out.mkdir(parents=True, exist_ok=True)
    jaune = 'jaune' in sys.argv                                      # python3 …/acte1.py jaune 1 2 3 4 → out/germinal-jaune
    if jaune: sys.argv.remove('jaune'); out = Path('out/germinal-jaune'); out.mkdir(parents=True, exist_ok=True); PU[:] = ['#efe9a4', '#e5dd55', '#a4a038', '#757538', '#5f7179', '#4a5b64', '#35434b', '#263238', '#1a2327', '#101518']
    for n in ([int(a) for a in sys.argv[1:]] or ns): ton('jaune' if jaune else 'neige'); Image.fromarray(image(espace[f'p{n}']())).save(out/f'p{n:02}.jpg', quality=95)
if __name__ == '__main__': main(range(1, 6), globals())
