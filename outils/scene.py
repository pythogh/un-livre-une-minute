"""Pièces communes aux scènes d'affiche, tirées du livre 01 : corps qui marche, chute d'objet, décor qui pivote, contrôle et aperçu d'une séquence.
Chaque livre garde ses propres silhouettes, costumes et couleurs : ici, seulement la mécanique.

    from affiche import *
    from scene import membre, jambes, chute, pivot

Contrôle des images figées ou vides : python3 outils/scene.py out/<dossier> [début fin]
Aperçu avec matière et voix         : python3 outils/scene.py out/<dossier> début fin voix/<slug>.mp3 out/apercu.mp4"""
import math, subprocess, sys, tempfile
from pathlib import Path
import cv2, numpy as np
from affiche import FPS, H, NOIR, W, douce, el, g, image, lissage, p, poly, tr
from corps import pli


# ------------------------------------------------------------ corps
def membre(points, largeurs, c=NOIR):
    """Bras ou jambe d'un seul tenant : articulations et demi-largeurs."""
    s = ''
    for (a, b), (u, v) in zip(zip(points, points[1:]), zip(largeurs, largeurs[1:])):
        d = math.hypot(b[0]-a[0], b[1]-a[1]) or 1; x, y = -(b[1]-a[1])/d, (b[0]-a[0])/d
        s += p(poly([(a[0]+x*u, a[1]+y*u), (b[0]+x*v, b[1]+y*v), (b[0]-x*v, b[1]-y*v), (a[0]-x*u, a[1]-y*u)]), c)
    return s+''.join(el(x, y, r, r, c) for (x, y), r in zip(points, largeurs))


def soulier(x, y, sens=1, a=0, k=1, c=NOIR):
    """(x, y) : le talon au sol ; sens 1 = pointe à droite."""
    return g(f'translate({x:.1f} {y:.1f}) rotate({a:.1f}) scale({sens*k} {k})', p(poly(lissage([(-34, 0, 1), (-36, -34), (-28, -66, 1), (34, -66, 1), (48, -40), (96, -28), (112, -10), (110, 0, 1)], 6)), c))


def jambes(pas, sens=-1, hanche=-420, os=190, pied=1., amplitude=118, largeurs=(62, 46, 33), c=NOIR):
    """Ancienne marche, gardée pour les plans déjà validés ; pour tout nouveau plan, outils/marche.py. Deux jambes qui marchent. pas : phase en radians. Renvoie (jambe arrière, jambe avant, rebond à retirer à la hauteur du buste).
    Origine : le sol entre les pieds. Pour que l'appui ne glisse pas, avancer de 4*amplitude par tour complet (2π)."""
    r = []; reb = 9*abs(math.sin(pas))
    for f in (pas+math.pi, pas):
        lv = max(0, math.sin(f)); x, y = sens*amplitude*math.cos(f), -46*pied-58*pied*lv; h = (0, hanche-reb)
        r.append(membre([h, pli(h, (x, y), os, os, -sens), (x, y)], largeurs, c)+soulier(x-7*sens*pied, y+46*pied, sens, 26*sens*lv, pied, c))
    return r[0], r[1], reb


# ------------------------------------------------------------ objets et décor
def chute(u, depart, sol, v0=0, pesanteur=3600, rebond=.34):
    """Hauteur d'un objet lâché depuis u secondes : il tombe, rebondit, se pose."""
    if u <= 0: return depart
    T = (-v0+math.sqrt(v0*v0+2*pesanteur*(sol-depart)))/pesanteur
    if u < T: return depart+v0*u+pesanteur*u*u/2
    v = (v0+pesanteur*T)*rebond; u -= T
    for _ in range(3):
        d = 2*v/pesanteur
        if u < d: return sol-v*u+pesanteur*u*u/2
        u -= d; v *= rebond
    return sol


def pivot(t, debut, fin, avant, apres, noir=(0x24, 0x1e, 0x21), motifs=None):
    """Le mur entier tourne comme un décor de théâtre et montre sa seconde face. avant, apres : fonctions t → SVG. Renvoie une image."""
    a = math.pi*douce(debut, fin, t); face = a < math.pi/2; im = image((avant if face else apres)(t), motifs); c, n = math.cos(a), math.sin(a)
    if not face: c, n = -c, -n
    q = lambda x, y: (540+x*c*1500/(1500+x*n), 640+(y-640)*1500/(1500+x*n))
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [W, 0], [W, H], [0, H]]), np.float32([q(-540, 0), q(540, 0), q(540, H), q(-540, H)]))
    k = 1-(.62 if face else .75)*abs(n); im = cv2.addWeighted(im, k, np.full_like(im, noir), 1-k, 0)
    return cv2.warpPerspective(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=noir)


# ------------------------------------------------------------ contrôle
def controle(dossier, debut=0, fin=1e9, seuil=.12):
    """Signale les images presque identiques à la précédente et les images vides. Un noir de raccord voulu tient deux ou trois images, pas plus."""
    avant = None; r = []
    for f in sorted(Path(dossier).glob('[0-9]*.jpg')):
        i = int(f.stem)
        if not debut*FPS <= i <= fin*FPS: continue
        m = cv2.resize(cv2.imread(str(f), 0), (270, 340), interpolation=cv2.INTER_AREA).astype(int)
        if avant is not None and avant[0] == i-1 and abs(m-avant[1]).mean() < seuil: r.append((i/FPS, 'figée'))
        if m.std() < 8: r.append((i/FPS, 'vide'))
        avant = i, m
    return r


def reglages():
    """Réglages par défaut du volet « Image », lus dans index.html : la vidéo de contrôle montre la même matière que le lecteur."""
    import re
    h = Path('index.html').read_text(encoding='utf-8'); lu = lambda k: float(re.search(r'\["%s","[^"]*",[-\d.]+,[-\d.]+,[-\d.]+,([-\d.]+)' % k, h).group(1))
    return {k: lu(k) for k in ('papier', 'grain')}


def matiere_lecteur():
    """Gaufrage et grain du lecteur, pour une image BGR à l'instant t. La trame d'encre (5 %) n'est pas simulée ; le contraste n'est pas appliqué aux livres en affiche."""
    r = reglages(); relief = cv2.resize(cv2.imread('img/matiere/relief.webp', 0), (W, H)); grain = cv2.imread('img/matiere/grain.webp', 0)
    def lumiere_dure(tex, a):                                        # hard-light : linéaire en l'image, donc un gain et un décalage par pixel
        x = tex.astype('float32')/255; return np.where(x < .5, 1-a+2*a*x, 1-a+2*a*(1-x)), np.where(x < .5, 0, a*(2*x-1)*255)
    g0, b0 = lumiere_dure(relief, r['papier']/100); C = []
    for x, y in ((0, 0), (17, 31), (33, 9), (7, 22)):
        t_ = np.tile(np.roll(grain, (round(y*W/100), round(x*W/100)), (0, 1)), (H//grain.shape[0]+1, W//grain.shape[1]+1))[:H, :W]; g1, b1 = lumiere_dure(t_, r['grain']/100)
        C.append(tuple(cv2.merge([m.astype('float32')]*3) for m in (g0*g1, b0*g1+b1)))
    return lambda im, t: cv2.add(cv2.multiply(im.astype('float32'), C[int(max(0, t)*5) % 4][0]), C[int(max(0, t)*5) % 4][1]).clip(0, 255).astype('uint8')


def apercu(dossier, debut, fin, voix, sortie):
    """Vidéo d'un passage avec la voix et la matière du lecteur, pour validation. Les images du dossier restent sans matière."""
    m = matiere_lecteur()
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', '720x906', '-framerate', str(FPS), '-i', '-', '-ss', str(debut), '-i', voix, '-t', str(fin-debut),
                           '-c:v', 'libx264', '-crf', '24', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-movflags', '+faststart', str(sortie)], stdin=subprocess.PIPE)
    for i in range(round(debut*FPS), round(fin*FPS)): ff.stdin.write(cv2.resize(m(cv2.imread(f'{dossier}/{i:04}.jpg'), i/FPS), (720, 906), interpolation=cv2.INTER_AREA).tobytes())
    ff.stdin.close(); assert ff.wait() == 0


if __name__ == '__main__':
    A = sys.argv[1:]
    if len(A) == 5: apercu(A[0], float(A[1]), float(A[2]), A[3], A[4]); print(A[4])
    elif A:
        r = controle(A[0], *map(float, A[1:3])); print('\n'.join(f'{t:6.2f} s  {k}' for t, k in r) or 'aucune image figée ni vide')
    else: print(__doc__)
