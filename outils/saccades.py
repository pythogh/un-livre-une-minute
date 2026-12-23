"""Repère les saccades : saut de caméra isolé, ou échelle qui change trop vite d'une image à l'autre (plus de 17 %).
Usage : python3 outils/saccades.py out/<dossier>. Regarder chaque instant signalé ; un éclair de lumière ou une foule qui passe tout près peut être voulu."""
import cv2,numpy as np,glob,sys
F=sorted(glob.glob(sys.argv[1]+'/[0-9]*.jpg')); G=[cv2.resize(cv2.imread(f,0),(270,340)) for f in F]; R=[]
for a,b in zip(G,G[1:]):
    p=cv2.goodFeaturesToTrack(a,220,.02,7); r=(1,0,0)
    if p is not None and len(p)>12:
        q,st,_=cv2.calcOpticalFlowPyrLK(a,b,p,None,winSize=(31,31),maxLevel=4); g=st[:,0]==1
        if g.sum()>12:
            M,_=cv2.estimateAffinePartial2D(p[g],q[g])
            if M is not None: s=(M[0,0]**2+M[1,0]**2)**.5; c=M@np.array([135,170,1])-np.array([135,170]); r=(s,c[0]*4,c[1]*4)
    R.append(r+(cv2.absdiff(a,b).mean(),))
R=np.array(R); d=R[:,3]
for i in range(1,len(R)-1):
    m=np.hypot(R[i,1],R[i,2]); v=max(np.hypot(*R[i-1,1:3]),np.hypot(*R[i+1,1:3])); pic=d[i]>max(1.8*max(d[i-1],d[i+1]),4)
    if (m>25 and m>3*v+10) or pic or abs(np.log(max(R[i,0],.01)))>.17: print(f'{(i+1)/15:.2f} ech {R[i,0]:.3f} dep {m:.0f} diff {d[i-1]:.0f}/{d[i]:.0f}/{d[i+1]:.0f}')
