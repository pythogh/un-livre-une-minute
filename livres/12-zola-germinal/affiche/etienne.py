"""Étienne et les mineurs, redessinés après « la démarche est bizarre, on dirait une caricature » (31 décembre 2026).
Le squelette de la série est gardé (outils/marche.py) ; ici on règle ce qui faisait la caricature : tête trop grosse, dos bossu, ventre, long manteau sur des jambes grêles, et les deux genoux pliés à chaque pas.
La jambe qui porte est tendue, le bassin monte un peu quand il passe au-dessus du pied, l'autre pied rase le sol."""
import math, sys
sys.path[:0] = ['outils']
import marche as W_
from affiche import g, lissage, p, poly, tr
CAD = 1.45                                                                     # pas par seconde

PASE = .86                                                                     # un pas un peu plus court que celui du modèle : il n'a plus à tomber sur son pied
def pied_(f):
    """Le pied se pose sans claquer : il arrive à plat ou presque, sans vitesse vers le bas, puis se déroule."""
    A = .58*W_.PAS*PASE; l = lambda u: u*u*(3-2*u)
    if f < .58: u = f/.58; return A-2*A*u, 0, -8*(1-l(min(1, u/.34)))+24*l(max(0, (u-.62)/.38))
    u = (f-.58)/.42; return -A+2*A*l(u), -5.6*math.sin(math.pi*u)**2*(1.25-.5*u), 24*(1-l(min(1, u/.7)))-8*l(max(0, (u-.45)/.55))
def os_(q, cyc=0.):
    """Le même squelette ; le bassin monte et descend à peine, en douceur (2 % de sa taille), sans secousse quand le pied touche."""
    m = q['m']; hy = -55.4-1.4*math.cos(4*math.pi*(cyc-W_.JOINT))*m
    for j, d in zip(q['jambes'], (0, .5)):
        fx, fy, fa = pied_((cyc+d) % 1); fx, fy, fa = fx*m, fy*m, fa*m; hx = j['hanche'][0]; sg = j['cote']; fx -= sg*3.2*(1-m)
        ax, ay = fx-2*math.sin(math.radians(fa)), fy-4-3.4*max(0, math.sin(math.radians(fa))); dx, dy = ax-hx, ay-hy; r = min(math.hypot(dx, dy), 53.95); c = math.sqrt(max(0, 27**2-(r/2)**2))
        j.update(hanche=(hx, hy), genou=(hx+dx/2+dy/r*c, hy+dy/2-dx/r*c), cheville=(ax, ay), angle=fa)
    q['hy'] = hy; return q
def jambes(q, c):
    s = ''
    for j in q['jambes']:
        (hx, hy), (kx, ky), (ax, ay), sg = j['hanche'], j['genou'], j['cheville'], j['cote']
        s += p(poly(lissage([(hx-7.4, hy-6, 1), (hx+7.2, hy-6, 1), (hx*.45+kx*.55+7, (hy+ky)/2), (kx+5.8, ky), (kx*.4+ax*.6+5, ky*.4+ay*.6), (ax+4.6, ay+1, 1), (ax-4.6, ay+1, 1), (kx*.5+ax*.5-6, (ky+ay)/2), (kx-5.4, ky), (hx*.5+kx*.5-7.2, (hy+ky)/2)], 6)), c)      # un pantalon de velours, pas un collant
        s += g(f"translate({ax:.2f} {ay:.2f}) rotate({j['angle']:.1f})", p(poly(lissage([(-4.6, 4, 1), (-4.8, -2.4), (0, -3.6), (5, -1), (10.6, 1.8), (11.2, 4, 1)], 6)), c))
    return s
def buste(coiffe, c):
    def f(q):
        a, d = q['pan']; y = q['hy']+56; o = 1.7*q['m']*math.cos(2*math.pi*q['cyc']-.35)
        s = p(poly(lissage([(-2.5, -115), (-7.5, -112), (-11, -104), (-11.6, -92), (-9.6, -76), (-9.8, -64), (-11.4+a*.45, -47+y, 1), (0, -45.4+y), (10.8+d*.45, -47+y, 1), (9.2, -64), (9.8, -80), (10, -96), (8, -107), (5, -113)], 8)), c)                      # veste courte, droite
        s += p(poly(lissage([(-4, -109), (-9.6, -103), (-13.6-o, -88), (-12.6-o, -79), (-2, -66), (5, -61), (7, -66), (-1, -76), (-4.4-o*.5, -86), (0, -100)], 8)), c)      # le coude, un peu en arrière : la main est dans la poche
        s += p(poly(lissage([(-7.6, -110), (-7.8, -117.4, 1), (-1, -119), (5.6, -116.6, 1), (7, -110.5), (0, -107)], 5)), c)      # le col relevé
        h = tr('M-.5 -110L1.4 -121', c, 7.4)+p(poly(lissage([(-6, -124.4), (-5.4, -130.6), (0, -133), (6, -131.4), (7.6, -127), (7.6, -125.2), (9.7, -122.7), (7.9, -121.8), (7.8, -119.8), (6.8, -117.2), (2.6, -116), (-3.4, -118)], 5)), c)
        if coiffe == 'casquette': h += p(poly(lissage([(-7.4, -126.4), (-8, -131.4), (-2, -135.4), (5, -134.8), (8.2, -130.2), (10.9, -127.4, 1), (10.4, -125.9, 1), (6.6, -127), (0, -126.6)], 5)), c)
        elif coiffe == 'fichu': h += p(poly(lissage([(-7.6, -120), (-8, -129), (-2, -135), (5, -134), (7.4, -129), (5, -124), (3.6, -115), (-1, -111.6), (-7, -110)], 5)), c)
        elif coiffe == 'cuir': h += p(poly(lissage([(-10, -126.4, 1), (-6.4, -128.6), (-5, -134.4), (1, -136.8), (6.4, -133.6), (8, -128.6), (12, -126, 1)], 5)), c)
        else: h += p(poly(lissage([(-7, -121), (-7.4, -129), (-2, -134.4), (4.4, -134), (7.8, -129.6), (3, -129), (-2, -125), (-4, -119)], 5)), c)
        return s+g(f"rotate({q['tete']*.55+1:.1f} 0 -112)", h)
    return f
def figure(cyc, coiffe='casquette', c='#0d0a06', pose=0.):
    q = os_(W_.squelette(cyc, pose=pose), cyc); q['cyc'] = cyc
    return jambes(q, c)+g(f"translate(0 {q['hy']+56:.2f}) rotate({2.4*q['m']:.2f} 0 -56)", buste(coiffe, c)(q))
def marcheur(x, y, h, cyc, coiffe='casquette', c='#0d0a06', bord='#fbeec2', pose=0., dx=1.5, dy=-1.6, sens=1):
    """La masse noire, découpée par un filet de lumière d'un seul côté."""
    e = h/138; f = lambda k: figure(cyc, coiffe, k, pose)
    return (g(f'translate({x+dx:.1f} {y+dy:.1f}) scale({e*sens:.4f} {e:.4f})', f(bord)) if bord else '')+g(f'translate({x:.1f} {y:.1f}) scale({e*sens:.4f} {e:.4f})', f(c))
if __name__ == '__main__':
    import cv2; from affiche import image, fond
    s = fond('#cb9a20')
    for i in range(8): s += marcheur(80+i*132, 420, 317, i/8)
    s += marcheur(200, 1300, 773, .1)+marcheur(540, 1300, 773, .29)+marcheur(860, 1300, 773, .42); cv2.imwrite(sys.argv[1], cv2.cvtColor(image(s), cv2.COLOR_RGB2BGR))
