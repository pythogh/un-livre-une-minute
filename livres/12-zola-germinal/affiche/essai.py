"""Essai de mouvement au fusain : Étienne marche contre le vent, puis Catherine pousse. 15 images par seconde.
Le corps avance de ce que le pied posé recule : il ne glisse pas. Le grain reste accroché au papier ; derrière le marcheur, la trace mal gommée de ses positions d'avant.

    python3 livres/12-zola-germinal/affiche/essai.py   → out/germinal-essai/"""
import subprocess, sys
from functools import lru_cache
from multiprocessing import Pool
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from fusain import *
N, NA, NB, CYA, CYB, HA = 15, 63, 63, 17, 20, 430
MA = lambda f: K.marche_(f, .75)
@lru_cache(None)
def avance(quoi): k = K.avancee(K.HOMME, K.MARCHE)*HA/CYA if quoi == 'A' else K.avancee(K.FILLE, K.POUSSE)*322/CYB; return [k*i for i in range(90)]
@lru_cache(None)
def plaine():
    n = bruit(H, W, 140, 3, 3); D = np.clip(.06+.34*lisse(760, 0, y_)*(1+.8*n), 0, 1); D = np.maximum(D, .62*flou(svg(P([(560, 800, 1), (720, 590), (800, 520), (890, 600), (1060, 800, 1)])), 4)*(1+.15*n)); D = dessin(D, g('translate(330 800) scale(.62)', chevalement(0, 0, 1)), .74, 1.2)
    D = np.maximum(D, .42*flou(svg(P([(222, 655), (200, 620), (300, 590), (520, 560), (700, 500), (520, 585), (320, 620)])), 14)); s_ = lisse(794, 804, y_+4*n); return D*(1-s_)+s_*(.03+.13*lisse(.1, .8, bruit(H, W, (240, 26), 9, 2)))
def corpsA(i): q, t = MA(i/CYA); return homme_(W, H, -10+avance('A')[i], 1130, HA, pose=q, tours=t, mains=False, clairs=(K.VESTE,), lum=(.7, .6, .25), clair_=.55)
def A(i):
    D = plaine().copy(); X = avance('A'); tr_ = np.zeros((H, W), 'float32'); pr = ''
    for j in range(max(0, i-9), i, 3): tr_ = np.maximum(tr_, flou(corpsA(j)[0], 5)*(.05+.035*(j-i+9)/3))
    demi = CYA/2; k = 0
    while k*demi < i-2: a = X[int(k*demi)]; pr += ell(-10+a+92*HA/430, 1128+(7 if k % 2 else -3), 20, 5); k += 1
    D = np.maximum(D, tr_*.9); D = np.maximum(D, .5*svg(pr)) if pr else D; x = -10+X[i]; D = np.maximum(D, .42*flou(svg(P([(x-50, 1126), (x-190, 1156), (x-330, 1190), (x-350, 1202), (x-180, 1180), (x+70, 1136)])), 7)); m, d = corpsA(i); D = D*(1-.62*np.clip(flou(cv2.dilate(m, np.ones((9, 9))), 5)*1.2, 0, 1)); D = D*(1-m)+d*m; return fusain(D, -48, seed=41)
def une(a): q, i = a; im = A(i) if q == 'A' else galerie(round(-250+avance('B')[i]), i/CYB); cv2.imwrite(f'out/germinal-essai/{q}{i:03}.png', im[..., ::-1])
if __name__ == '__main__':
    O = Path('out/germinal-essai'); O.mkdir(parents=True, exist_ok=True); L = [('A', i) for i in range(NA)]+[('B', i) for i in range(NB)]
    print('avance', avance('A')[CYA], avance('B')[CYB])
    with Pool(2) as b: b.map(une, L, chunksize=4)
    for n, (q, i) in enumerate(L): (O/f'f{n:04}.png').write_bytes((O/f'{q}{i:03}.png').read_bytes())
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(N), '-i', str(O/'f%04d.png'), '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '17', '-r', '30', str(O/'essai-fusain.mp4')], check=True)
