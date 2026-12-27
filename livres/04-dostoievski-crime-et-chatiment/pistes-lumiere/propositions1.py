"""Propositions fixes du 27 décembre : deux pour la pièce après le premier coup (A, B), deux pour la Sibérie (C, D). python3 propositions1.py"""
import sys; sys.argv=['x']
from acte3_anim import *
R0=lambda n: random.Random(n)
def somb(P,op=.5): return g('scale(1)',P,op)
# ---------------- A : à ras du plancher ; l'écharpe, les roubles qui roulent, un fil de lumière sous la porte, deux pieds derrière
def A():
    R=R0(5); hz=560; s=bloc(0,-60,1080,hz+60,J7,a=0)+''.join(tulipe(40+i*108+(j%2)*54,40+j*118,1.8,J6) for i in range(-1,11) for j in range(-1,5))+bloc(0,hz-78,1080,78,J8,a=0)+tr(f'M0 {hz-78}H1080',J5,4)
    f=lambda x,d: (540+(x-540)*(1+d*2.6),hz+800*d); s+=bloc(0,hz,1080,900,J6,a=0)
    for i in range(-14,28): a=540+(i-7)*88; q=[f(a,0),f(a+88,0),f(a+88,1.1),f(a,1.1)]; s+=D(q,(J6,J5,J7,J6)[i%4])+tr('M%.0f %.0fL%.0f %.0f'%(*q[0],*q[3]),J8,4)+''.join(trait(*f(a+R.uniform(10,78),u),*f(a+R.uniform(10,78),u+.08),2+3*u,J8,R) for u in (.1,.3,.55,.8))
    x0,x1,y0=330,750,-80; s+=bloc(x0-34,y0,x1-x0+68,hz-y0,J8,a=0)+bloc(x0,y0,x1-x0,hz-y0-16,'#6d1420',a=0)+''.join(bloc(a,b,c,d,J8,a=0)+bloc(a+6,b+6,c-12,d-12,'#4f0f19',a=0) for a,b,c,d in ((x0+44,-60,332,250),(x0+44,236,332,250)))+el(x1-30,214,13,14,J2)
    s+=bloc(x0,hz-17,x1-x0,17,J0,a=0); P1,P2=(455,520),(560,625)                         # la lumière sous la porte, les deux pieds qui la coupent
    li=lambda a,b,c,w0=.62: D([f(a,0),f(b,0),f(540+(b-540)*1.25,w0),f(540+(a-540)*1.25,w0)],c)
    s+=li(x0,x1,J1)+''.join(bloc(a,hz-17,b-a,17,J8,a=0)+li(a,b,J7,.62) for a,b in (P1,P2))
    pcs=((820,1010,60,58,34),(690,860,42,50,-20),(905,770,30,60,10),(250,820,34,64,60),(610,735,22,56,0)); 
    for x,y,r,ta,ro in pcs: s+=el(x+10,y+4,r*1.15,r*.24,J8,op=.7); q,_=rouble3(x,y+4,r,34,ta if x!=690 else 8,ro); s+=q
    s+=el(300,1236,300,34,J8,op=.55)+echarpe_(300,1130,3.9,-8)
    H='translate(1010 1500) rotate(-24) scale(-30 30)'; s+=g('translate(20 30)',g(H,S(SU.OH,J8,.5)))
    cl=TOUTC(NN)+Z((x0,hz-17),(x1,hz-17),(x1,hz),(x0,hz))+Z(f(x0,0),f(x1,0),f(540+(x1-540)*1.25,.62),f(540+(x0-540)*1.25,.62))+Z((0,900),(1080,900),(1080,1400),(0,1400))+''.join(el(x,y-r*.6,r*1.4,r*1.4,BL) for x,y,r,*_ in pcs); return [s,cl,TOUTC(NN)+Z((-900,hz-40),(2000,hz-40),(2000,3000),(-900,3000))+Z((x0,-60),(x1,-60),(x1,hz),(x0,hz))]
# ---------------- B : vue du plafond : le rond de lumière de la lampe, l'écharpe, l'or, et lui sur le seuil, son ombre et celle de la hache
def B():
    R=R0(9); s=bloc(-60,-60,1240,1500,RS,a=0); C=(470.,560.)
    for i in range(-2,15): x=i*92; s+=bloc(x,-60,92,1500,(RS,'#a01a2b','#7d1220')[i%3],a=0)+tr(f'M{x} -60V1440',J8,5)+''.join(tr(f'M{x} {y}h92',J8,4)+el(x+14,y+14,4,4,J8)+el(x+78,y+14,4,4,J8) for y in (R.uniform(0,600),R.uniform(700,1300)))+''.join(trait(x+R.uniform(12,80),y,x+R.uniform(12,80),y+R.uniform(60,150),3,J8,R) for y in range(-20,1400,150))
    s+=el(*C,392,392,J8,op=.35)+el(*C,372,372,J5)+el(*C,372,372,'none',J2,7)+el(*C,330,330,'none',J3,4)+''.join(g(f'translate({C[0]+296*math.cos(a):.0f} {C[1]+296*math.sin(a):.0f}) rotate({math.degrees(a)+90:.0f})',tulipe(0,0,1.7,J3)) for a in [k*math.pi/9 for k in range(18)])
    for x,y,r in ((250,370,24),(690,330,30),(760,500,20),(700,760,34),(300,800,26),(590,880,22),(820,690,16),(180,600,18),(860,900,26),(560,250,17),(430,980,20),(930,560,13)): s+=el(x+7,y+10,r,r,J8,op=.6)+piece(int(x)%2,x,y,r)
    s+=echarpe_(470,560,4.3,28)
    s+=S([(130,1040,1),(230,1010),(330,1052,1),(318,1090),(214,1120),(140,1096)],J8)+S([(140,1040,1),(230,1016),(322,1052,1),(230,1072)],J1)                    # le coffret renversé
    # le seuil, en bas à droite : la lumière du couloir entre, et son ombre avec : lui, la hache au poing
    s+=D([(640,1420),(760,900),(1140,1010),(1140,1420)],'#d21c32'); a_=-.36; M_=np.array([[math.cos(a_),math.sin(a_)],[-math.sin(a_),math.cos(a_)]]); G=PG(np.array(AA.C_LUI)).buffer(0).union(PG(AA.H_HA).buffer(0)); L_=''.join(chemin_((np.array(q.exterior.coords)*np.array([4.1,4.4]))@M_+np.array([1010,1440])) for q in getattr(G,'geoms',[G])); s+=g('scale(1)',p(L_,J8),.86)
    return [s,TOUTC(NN)+O(*C,520)+Z((640,1420),(760,900),(1140,1010),(1140,1420)),PLEIN]
# ---------------- C : la forêt-barreaux : des troncs noirs immenses, leurs ombres en éventail sur la neige, eux deux tout petits dans la lumière
def C():
    R=R0(21); hz=640; SX,SY,SR_=540,470,150; s=bloc(-60,-60,1240,760,RD,a=0)+''.join(el(SX,SY,r,r,c) for r,c in ((620,'#d21c32'),(470,'#d9343d'),(330,J3),(330,'url(#po)'),(236,J2),(190,J1),(SR_,J0)))+tr(chemin_(rond((SX+9,SY-6),SR_)),J8,4)
    s+=S([(-60,600,1),(120,584),(300,606),(480,590),(700,610),(900,584),(1140,602,1),(1140,700,1),(-60,700,1)],RS)+''.join(D([(x-h*.2,622),(x,622-h),(x+h*.2,622)],'#6d1420') for x,h in ((40,60),(80,90),(118,70),(170,50),(820,56),(866,88),(910,66),(960,96),(1010,60),(1056,80)))
    s+=bloc(-60,hz-20,1240,900,J0,a=0)+S([(-60,820,1),(300,790),(640,830),(1140,800,1),(1140,818,1),(640,850),(300,812),(-60,836,1)],J1,.9)+S([(-60,1080,1),(380,1040),(760,1100),(1140,1060,1),(1140,1088,1),(760,1130),(380,1072),(-60,1106,1)],J1,.9)
    tr_=[(-10,1330,150),(196,1120,92),(330,905,54),(424,790,30),(652,786,28),(742,900,52),(884,1130,98),(1086,1340,160),(268,760,22),(820,764,24),(130,830,34),(960,842,38)]; tr_.sort(key=lambda q:q[1])
    for x,y,w in tr_:                                            # les ombres partent du soleil et viennent vers nous
        d=np.array([x-SX,y-hz+60.]); d/=np.hypot(*d); e=np.array([x,y])+d*1500; n=np.array([-d[1],d[0]]); s+=D([(x-w/2,y),(x+w/2,y),tuple(e+n*w*-1.9),tuple(e+n*w*1.9)] if x<SX else [(x-w/2,y),(x+w/2,y),tuple(e-n*w*1.9),tuple(e+n*w*1.9)],J5,.92)
    for i in range(26): u=i/26; y=1420-560*u**.8; x=470+80*u**1.4+16*math.sin(3*u+.4); z=.35+1.9*(y-hz)/760; s+=el(x-13*z+(3*z if i%2 else -3*z),y,4.2*z,2.2*z,J5)+el(x+13*z+(3*z if i%2 else -3*z),y+6*z,3.8*z,2*z,J5)
    y=862; s+=D([(540,y),(566,y),(620,y+330),(560,y+330)],J5,.95)+D([(584,y),(606,y),(690,y+320),(636,y+320)],J5,.95)+au(552,y,.98,homme(0,5,cycle=.3,m=.6))+au(594,y+1,.90,sonia_pas(.72,0))
    for x,y,w in tr_:
        s+=D([(x-w*.62,y+6),(x-w*.5,y-60),(x-w*.40,-60),(x+w*.40,-60),(x+w*.5,y-60),(x+w*.62,y+6)],J8)+tr(f'M{x+(w*.44 if x<SX else -w*.44):.0f} {y-70}V-60',J3,max(2.5,w*.05)); r=R0(int(x)+99)
        for j in range(int(5+w/16)): h=r.uniform(40,y-160); sg=1 if x<SX else -1; l=w*r.uniform(.3,.75); s+=trait(x-sg*w*.1,h,x-sg*w*.1+sg*l*.6,h+r.uniform(-4,4),max(2,w*.035),J5,r)
        for j in range(3 if w>40 else 1): h=r.uniform(60,430); sg=r.choice((-1,1)); l=w*r.uniform(.5,1.0); s+=D([(x+sg*w*.3,h),(x+sg*(w*.4+l),h-l*.35),(x+sg*w*.3,h+w*.14)],J8)
        s+=S([(x-w*.95,y+10,1),(x-w*.4,y-10),(x+w*.4,y-8),(x+w*.95,y+10,1),(x,y+20)],J0)
    return [s,PLEIN,PLEIN]
# ---------------- D : le fleuve gelé : la nuit noire, un ruban de glace claire qui vient du soleil jusqu'à nous, le traîneau, eux deux
def riv(u): return 372+ (300*math.sin(5.0*u+.15)*u**.75+190*u), 452+930*u**1.25, 14+330*u**1.75
def D_():
    R=R0(33); SX,SY,SR_=372,300,150; s=bloc(-60,-60,1240,1500,J6,a=0)+''.join(el(SX,SY,r,r,c) for r,c in ((900,'#2f2425'),(690,J5),(500,J4),(500,'url(#po)'),(340,J3),(236,J2)))+el(SX,SY,430,430,'none',J1,5)+el(SX,SY,SR_,SR_,J0)+tr(chemin_(rond((SX+9,SY-6),SR_)),J8,4)
    s+=''.join(el(SX+sg*430,SY,24,38,J0)+el(SX+sg*430,SY,52,60,'none',J1,3) for sg in (1,))+el(SX,SY-430+0,0,0,J0)
    for i in range(46): x,y=R.uniform(0,1080),R.uniform(0,400); s+=el(x,y,2.4,2.4,J0) if math.hypot(x-SX,y-SY)>520 else ''
    for j,(y0,am,c,f) in enumerate(((452,24,'#6d1420',14),(506,30,J6,20),(566,34,J7,30))): 
        ry=lambda x,y0=y0,am=am,j=j: y0+am*math.sin(x/170+j*2.1)+am*.5*math.sin(x/71+j); X=range(-60,1160,30); s+=p(chemin_(np.array([(x,ry(x)) for x in X]+[(1160,1500),(-60,1500)])),c)
        for x in range(-40,1140,34 if j<2 else 40):
            h=R.uniform(.6,1.4)*(26+22*j); x+=R.uniform(-10,10)
            if j<2 and abs(x-riv(.04+.03*j)[0])>40+60*j: s+=''.join(D([(x-h*.24*(1-.25*k),ry(x)+4-h*.3*k),(x,ry(x)-h*(.55+.24*k)),(x+h*.24*(1-.25*k),ry(x)+4-h*.3*k)],c) for k in range(3))
    U=np.linspace(0,1.02,90); L=np.array([(riv(u)[0]-riv(u)[2],riv(u)[1]) for u in U]); Q=np.array([(riv(u)[0]+riv(u)[2],riv(u)[1]) for u in U]); E=np.r_[L,Q[::-1]]; s+=p(chemin_(E+np.array([0,14])),J3)+p(chemin_(E),J0); gl=''
    for u in np.linspace(.12,.99,20): x,y,w=riv(u); a=x+R.uniform(-.8,.3)*w; gl+=trait(a,y,a+w*R.uniform(.3,.9),y+R.uniform(-5,5),2+4*u,J2 if R.random()<.7 else J3,R)
    for u in (.45,.62,.8,.93): x,y,w=riv(u); gl+=tr(f'M{x-w*.8:.0f} {y-20:.0f}l{w*.35:.0f} {22*u:.0f}l{w*.2:.0f} {-16*u:.0f}l{w*.4:.0f} {30*u:.0f}l{w*.3:.0f} {-10*u:.0f}',J4,1.5+3*u)
    for sg in (-1,1): gl+=p(chemin_(np.r_[np.array([(riv(u)[0]+sg*(.10*riv(u)[2]+1),riv(u)[1]) for u in U]),np.array([(riv(u)[0]+sg*(.13*riv(u)[2]+2.5),riv(u)[1]) for u in U])[::-1]]),J3)
    s+=clip(chemin_(E),gl)
    T=[]
    for sg in (-1,1):
        for r_ in range(4):
            u=.13+.02*r_
            while u<1.12:
                x,y,w=riv(min(u,1.1)); h=(46+300*u**1.3)*R.uniform(.85,1.2); T.append((y+R.uniform(-6,10),x+sg*(w+h*(.30+.42*r_)+R.uniform(0,16)),h,sg)); u+=.030+.085*u
    for y,X,h,sg in sorted(T):                                   # des sapins nets, la neige sur le côté du soleil
        for k in range(4): a=h*.23*(1-.20*k); b0=y+14-h*.20*k; s+=D([(X-a,b0),(X,b0-h*.36),(X+a,b0)],J8)+D([(X,b0-h*.36),(X-a,b0),(X-a*.52,b0-h*.012),(X-a*.18,b0-h*.13)],J1 if h>90 else J3)
    x,y,w=riv(.60); s+=D([(x-34,y),(x-12,y),(x+34,y+190),(x-16,y+190)],J4,.9)+D([(x+14,y),(x+34,y),(x+92,y+180),(x+50,y+180)],J4,.9)+au(x-22,y,.80,homme(0,5,cycle=.3,m=.6))+au(x+24,y,.74,sonia_pas(.7,0))
    for i in range(80): r=R.uniform(1.6,5); s+=el(R.uniform(0,1080),R.uniform(0,1360),r,r,J0,op=.95)
    return [s,PLEIN,PLEIN]
if __name__=='__main__':
    for n,f in (('A',A),('B',B),('C',C),('D',D_)):
        im=cv2.cvtColor(rend_nuit(None,*f()),cv2.COLOR_RGB2BGR); cv2.imwrite(f'/tmp/p{n}.jpg',im,[1,94])
    I=[cv2.imread(f'/tmp/p{n}.jpg') for n in 'ABCD']; cv2.imwrite('/tmp/a.jpg',np.hstack([cv2.resize(i,(640,806),interpolation=cv2.INTER_AREA) for i in I]))
