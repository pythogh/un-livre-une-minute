"""L'épisode entier en petit, pour le contrôle des apparitions : python3 outils/ruptures.py livres/04-dostoievski-crime-et-chatiment/pistes-lumiere tout 0 87.9"""
import os,sys; _d=os.getcwd(); os.chdir(os.path.dirname(os.path.abspath(__file__))); _a=sys.argv; sys.argv=['x']
import io,numpy as np,cv2,resvg_py
from PIL import Image
import acte3_anim as A3, passages as PA, affiche
os.chdir(_d); sys.argv=_a; T1=11.07                    # avant : passages.py ; après : acte3_anim.py
def _r(s): return np.asarray(Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1360">{s}</svg>',width=405,height=510))).convert('RGB'))
def vue(t):
    s,cl,de=PA.scene4(t) if t<T1 else A3.scene3(t); n='<rect width="1080" height="1360" fill="#000000"/>'
    a,b=(_r(n+q)[...,:1]/255. for q in (cl,de)); im=_r(affiche.trames()+A3.DEFS+s)*(a+(1-a)*(.56*b+.30*(1-b))); return im.clip(0,255).astype('uint8')
