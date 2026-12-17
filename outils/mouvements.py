"""Mouvements v3. t = progression du plan de 0 à 1. Coordonnées en pixels SVG."""
from math import sin, cos, pi, exp, tau
import riso as R


def phase(t, debut=0, fin=1):
    if fin <= debut:
        raise ValueError("Fin antérieure ou égale au début")
    return min(1., max(0., (t-debut)/(fin-debut)))


def doux(t):
    u = phase(t)
    return u*u*(3-2*u)


def groupe(svg, x=0, y=0, angle=0, zoom=1, pivot=(540, 680), opacite=1):
    a, b = pivot
    return (f'<g opacity="{opacite}" transform="translate({x+a} {y+b}) '
            f'rotate({angle}) scale({zoom}) translate({-a} {-b})">{svg}</g>')


def trait(d, couleur, epaisseur=5):
    return f'<path d="{d}" fill="none" stroke="{couleur}" stroke-width="{epaisseur}" stroke-linecap="round"/>'


def respiration(t, amplitude=6, cycles=1):
    return -amplitude*(1-cos(tau*t*cycles))/2


def regard(t, depart=(0, 0), arrivee=(8, -3), clignements=(.44,), duree=2):
    """Coordonne regard, paupières et sourcils. Instants de clignement normalisés."""
    u = doux(phase(t, .12, .78))
    x, y = [a+(b-a)*u for a,b in zip(depart, arrivee)]
    ferme = any(abs(t-c)*duree <= .076 for c in clignements)
    return dict(regard=(max(-12,min(12,x)), max(-5,min(5,y))),
                yeux='fermes' if ferme else 'amande',
                hausse_sourcils=-2 if ferme else -.6*y+.15*abs(x))


def parole(t, ouvertures=(0,.35,.8,.2,0)):
    """Enveloppe d'ouverture dessinée, sans prétention de synchronisation phonétique."""
    u = phase(t)*(len(ouvertures)-1)
    j = int(u)
    v = ouvertures[j]+(ouvertures[min(j+1,len(ouvertures)-1)]-ouvertures[j])*(u-j)
    return dict(bouche='pleine', ouverture=16*phase(v))


def visage(t, x, y, taille=1, inclinaison=3, yeux=None, voix=None, **fiche):
    p = R.Pen(52)
    config = regard(t, **(yeux or {}))
    if voix is not None:
        config.update(parole(t, voix))
    config.update(fiche)
    R.visage(p, x, y, taille, incline=inclinaison*doux(t), **config)
    return p.svg()


def marche(t, cycles=2, course=False):
    return R.pose('course' if course else 'marche', (t*cycles)%1)


def epaules(t):
    pose = R.pose('face')
    haut = dict(pose)
    for cle in ('bras_p', 'bras_l'):
        a,b,c = pose[cle]
        sens = 1 if a[0] > 0 else -1
        haut[cle] = [(a[0], a[1]+.23), (sens*1.1, b[1]+.32), (sens*1.94, b[1]+.92)]
    return R.lerp_pose(pose, haut, min(phase(t,0,.42),1-phase(t,.53,1)))


def oiseaux(t, x, y, nombre=3, distance=104, battements=3, couleur=None):
    out = []
    for j in range(nombre):
        v = cos(tau*(battements+.14*j)*t+1.6*j)
        h, w = 12+19*v, 42-6*v
        aile = trait(f'M{-w} {-h} Q-13 {-h-3} 0 0 Q13 {-h-3} {w} {-h-3}', couleur or R.INK, 7)
        out.append(groupe(aile, x+distance*t+(-1)**j*((j+1)//2)*82,
                          y-35*t+48*j+4*v, 9*sin(j), .72+.28*cos(j), (0,0)))
    return ''.join(out)


def vagues(t, y, lignes=4, largeur=1080, couleur=None, amplitude=5):
    out = []
    for j in range(lignes):
        for x in range(-65+56*(j%2), largeur, 140):
            p = 4*pi*t+j-x*.009
            out.append(trait(f'M{x+13*sin(p)} {y+44*j+amplitude*cos(p)} q30 {-13+6*sin(p)} 60 0', couleur or R.WHITE, 4))
    return ''.join(out)


def fumee(t, x, y, hauteur=190, largeur=32, couleur=None):
    dx = largeur*sin(tau*t)
    return trait(f'M{x} {y} q{dx} {-hauteur*.25} 0 {-hauteur*.5} t{largeur*cos(tau*t)} {-hauteur*.5}', couleur or R.PAPER, 7)


def vapeur(t, x, y, couleur=None):
    return ''.join(fumee(t+.25*j,x+j*42,y-8*j,90+9*sin(tau*t+j),16,couleur) for j in range(2))


def etoiles(t, points, couleur=None):
    return ''.join(groupe(f'<path d="M0 -46L7 -7L34 0L7 7L0 44L-7 7L-33 0L-7 -7Z" fill="{couleur or R.C1}"/>',
                          x,y,6*sin(tau*t+j),z*(.8+.41*sin(3*pi*t+2.7*j)),(0,0))
                   for j,(x,y,z) in enumerate(points))


def poussiere(t, x, y, largeur, hauteur, nombre=16, couleur=None):
    import random
    rng = random.Random(37)
    out = []
    for j in range(nombre):
        px = x+rng.random()*largeur+14*sin(tau*t+j)
        py = y+rng.random()*hauteur-47*t
        out.append(f'<circle cx="{px}" cy="{py}" r="{2+j%3}" opacity=".72" fill="{couleur or R.PAPER}"/>')
    return ''.join(out)


def lumiere(t, intensite=.3):
    return phase(intensite*(1+.11*sin(4*pi*t)+.06*cos(11*pi*t)))


def ombre(svg, t, pied, angle=5, dx=0, dy=0):
    return groupe(svg, dx, dy, angle*sin(tau*t), pivot=pied)


def eclat(t, x, y, taille=1, couleur=None):
    forme = f'<path d="M0 -182L14 -19L116 0L13 14L0 174L-14 17L-115 0L-12 -14Z" fill="{couleur or R.WHITE}" stroke="{R.INK}" stroke-width="4"/>'
    return groupe(forme,x,y,18*t,taille*(.12+sin(pi*t)**2),(0,0))


def rayons(t, x, y, rayon=370, nombre=42, couleur=None):
    out = []
    for j in range(nombre):
        r = rayon+58*sin(j*2.7+tau*t)-64*sin(pi*t)
        w = 11+6*(j%3)
        out.append(groupe(f'<path d="M{x} {y-r}l{-w} -1450h{2*w}Z" fill="{couleur or R.INK}"/>',
                          angle=16*t+j*360/nombre,pivot=(x,y)))
    return ''.join(out)


def impact(t, instant=0, duree=.24):
    u = phase(t,instant,instant+duree)
    return 0 if t < instant else cos(u*3*pi)*(1-u)**2


def camera(svg,t,fin=(0,0),zoom=1.06,pivot=(540,680)):
    u = doux(t)
    return groupe(svg,fin[0]*u,fin[1]*u,zoom=1+(zoom-1)*u,pivot=pivot)


def pulsation(t, amplitude=.05, cycles=1):
    return 1+amplitude*sin(tau*cycles*t)


def apparition(svg,t,debut=0,fin=.3,depuis=(0,-80)):
    u = doux(phase(t,debut,fin))
    return groupe(svg,depuis[0]*(1-u),depuis[1]*(1-u),opacite=u)


def ecriture(svg,t,zone,identifiant):
    x,y,w,h = zone
    return (f'<defs><clipPath id="{identifiant}"><rect x="{x}" y="{y}" width="{w*phase(t)}" height="{h}"/>'
            f'</clipPath></defs><g clip-path="url(#{identifiant})">{svg}</g>')
