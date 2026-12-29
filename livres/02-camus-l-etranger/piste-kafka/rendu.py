"""PYTHONPATH=outils python3 …/piste-kafka/rendu.py [numéros…] → out/camus-kafka/NN.jpg, avec la matière du lecteur."""
import os, sys, concurrent.futures as cf
sys.path.insert(0, 'outils')
import cv2, planches
from affiche import image
from scene import matiere_lecteur
def une(n):
    im = cv2.cvtColor(image(planches.PL[f'p{n}']()), cv2.COLOR_RGB2BGR); cv2.imwrite(f'out/camus-kafka/{n:02}.jpg', matiere_lecteur()(im, 0), [1, 94])
if __name__ == '__main__':
    os.makedirs('out/camus-kafka', exist_ok=True); N = [int(a) for a in sys.argv[1:]] or sorted(int(k[1:]) for k in planches.PL)
    with cf.ProcessPoolExecutor(2) as ex: list(ex.map(une, N))
