# ================================================================ retouches du 29 décembre, 1 h 28 (lu en dernier par acte3_anim.py)
# ---- 20 : le rouble est en métal : fond sombre, motifs brillants, listel en relief, tranche épaisse, reflet qui glisse ; il roule debout, droit, et ne se plie plus
_FM=None
def metal20():
    global _FM
    if _FM is None: _FM=el(0,0,91,91,J3)+g('scale(.93)',clip(chemin_(rond((0,0),90)),_rev().replace(J0,'#a').replace(J3,'#b').replace(J1,J2).replace('#a',J3).replace('#b',J0)))
    return _FM
def rouble4(x,sol,r,lacet,roule,ep=34.):
    """Un cylindre vu un peu de trois quarts, toujours d'aplomb. Le motif tourne avec la pièce ; la lumière, elle, ne tourne pas."""
    a=math.radians(lacet); e=math.cos(a); d_=ep*math.sin(a); y=sol-r; q=np.linspace(0,2*math.pi,181); F=np.c_[x+r*e*np.cos(q),y+r*np.sin(q)]; A=F+[d_,0]; hu=np.array(PG(F[:-1]).union(PG(A[:-1])).convex_hull.exterior.coords)
    s=p(chemin_(np.array(PG(hu).buffer(3).exterior.coords)),J8)+p(chemin_(hu),J4)
    for i in range(135,226):                                     # la tranche, à droite : une strie sur deux, claire en haut, sombre en bas
        j=(i-180)%180; m=np.sin((q[j]+q[j+1])/2); c=(J1,J3) if m<-.6 else (J2,J4) if m<.1 else (J3,J5) if m<.7 else (J4,J6); s+=D([tuple(F[j]),tuple(F[j+1]),tuple(A[j+1]),tuple(A[j])],c[i%2])
    M=lambda z,ro=0: g(f'translate({x:.2f} {y:.2f}) scale({e*r/100:.5f} {r/100:.5f}) rotate({ro:.2f})',z)
    arc=lambda R,a0,a1,c,l: tr('M'+'L'.join('%.2f %.2f'%(R*math.cos(math.radians(v)),R*math.sin(math.radians(v))) for v in np.linspace(a0,a1,40)),c,l)
    s+=M(el(0,0,100,100,J2))+M(metal20(),roule)+M(el(0,0,95,95,'none',J2,9)+arc(96.5,150,290,J0,5)+arc(96.5,-20,110,J4,5)+arc(90.5,-30,120,J0,2.2)+arc(90.5,140,300,J6,2.6))
    b=60*math.sin((x-570)/70)-18; s+=M(clip(chemin_(rond((0,0),89)),g('scale(1)',D([(b-30,-110),(b+12,-110),(b-48,110),(b-90,110)],J0)+D([(b+24,-110),(b+34,-110),(b-26,110),(b-36,110)],J0),.34)))
    return s,p(chemin_(np.array(PG(hu).buffer(6).exterior.coords)),BL)
def piece20(t):
    if t>AA.T_ROC+.02: return '',''
    u=min(1,max(0,(t-43.05)/1.05)); w=max(0,t-43.95); x=1260-690*(1-(1-u)**1.9)+13*math.sin(10*w)*math.exp(-4*w)*sm(0,.12,w); r=AA.RP2; s,l=rouble4(x,1252,r,33,-math.degrees((1260-x)/r)); return el(x+12,1252,r*.98,12,J8,op=.7)+s,l
AA.piece20=piece20
# ---- 33 : une seconde de plus ; le chapeau devenu oiseau monte, s'éloigne au-dessus de la palissade et se perd dans le ciel
def vol33(env):
    """(avancée de gauche à droite, éloignement : 1 tout près, 0 disparu)."""
    e=TH.avance(.30,2.42,env,.75,.05); return TH.avance(0,2.42,env,.35,.20),math.exp(-2.1*e)*(1-sm(1.90,2.42,env))
_refait('plan33','acte5.py',(('s0=T_(0,460*(1-hy4(83.15,84.0,t)),mirador33())','s0=tour33(t)'),('s1+=T_(0,900*(1-tv)','s1+=T_(0,1300*(1-tv)'),
    ('T_(0,1100*(1-a),q)','T_(0,1260*(1-a),q)'),              # les pieux partent d'entièrement sous le cadre
    ('w=TH.avance(83.0,88.2,t,.15,.05); pu=1+.045*w','w=TH.avance(83.0,89.3,t,.15,.05); pu=1+.054*w'),
    ('v_=TH.avance(0,1.65,env,.45,.35); ex,ey=xO+300*v_+30*math.sin(2.2*v_),mix(hyp,118,v_)-46*math.sin(math.pi*v_)-9*bt*f; kk=k*mix(1,.86,v_)',
     'v_,lo=vol33(env); ex,ey=xO+375*v_,hyp+(78-hyp)*(1-(1-v_)**2.1)-9*bt*f*lo; kk=k*lo')),globals())
