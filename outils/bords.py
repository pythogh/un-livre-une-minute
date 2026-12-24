"""Compare l'image juste avant et juste après chaque bord de raccord : elles doivent être les mêmes.
Le module anim du livre expose TR {plan: (avant, après, fonction)}, DEB et dessin(t). --brut : sans les soudures.
Usage : python3 outils/bords.py livres/<slug>/affiche sortie.jpg [--brut] [instants…]"""
import sys;sys.path[:0]=['outils',sys.argv.pop(1)]
import anim as M,resvg_py,io,numpy as np,cv2
from PIL import Image
if '--brut' in sys.argv: sys.argv.remove('--brut'); M.SOUDE={n: (1e-9, 1e-9) for n in range(99)}
def vue(t):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1360">{getattr(M,"MOT","")}{M.dessin(t)}</svg>'
    return np.asarray(Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=s,width=324,height=408))).convert('RGB'))
R=[]
T=[(f'{n}{x}',t) for n,(a,b,f) in M.TR.items() for x,t in (('<',M.DEB[n]-a),('>',M.DEB[n]+b))]+[(f't{x}',float(x)) for x in sys.argv[2:]]
for nom,t in T:
    a,b=vue(t-.0008),vue(t+.0008); d=cv2.absdiff(a,b).max(2); n=int((d>14).sum()); print(nom,round(t,3),n)
    if n>150: R.append(cv2.putText(np.hstack([a,b,cv2.cvtColor(np.minimum(d.astype(int)*3,255).astype('uint8'),cv2.COLOR_GRAY2RGB)]),f'{nom} {t:.2f}',(6,20),0,.6,(255,0,0),2))
while len(R)%2: R.append(np.zeros_like(R[0]))
cv2.imwrite(sys.argv[1],cv2.cvtColor(np.vstack([np.hstack(R[i:i+2]) for i in range(0,len(R),2)]),cv2.COLOR_RGB2BGR))
