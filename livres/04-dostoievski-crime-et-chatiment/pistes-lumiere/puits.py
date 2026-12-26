"""Piste B, « le puits » : nouvelles compositions des plans 1 à 3 (images fixes). python3 puits.py [1 2 3]
Tout est vu d'en haut, en vraie perspective : la cage d'escalier en colimaçon, puis la place. Les corps sont ceux du modèle, projetés par la même caméra."""
import sys; ARG=sys.argv[1:]; sys.argv=['x']
from cage import *
from raskolnikov import interp
from femmes import femme,VISAGE
from shapely.geometry import MultiPoint
from shapely.ops import unary_union
PLEIN='<rect x="-9000" y="-9000" width="20000" height="20000" fill="#ffffff"/>'
OR=('#1a1417','#2a1f1d','#47331f','#6b4c22','#94692c','#b98d2c','#cfa63f','#dcb75a','#e2c47c')
class Oeil:
    """x à droite, y vers le fond, z en haut ; p : l'œil baissé, en degrés."""
    def __init__(s,x,y,z,p,F,VX=540,VY=680): s.o=(x,y,z); s.c,s.s=math.cos(math.radians(p)),math.sin(math.radians(p)); s.F,s.VX,s.VY=F,VX,VY
    def d(s,P): return (P[1]-s.o[1])*s.c-(P[2]-s.o[2])*s.s
    def __call__(s,x,y,z):
        d=max(s.d((x,y,z)),8.); u=(y-s.o[1])*s.s+(z-s.o[2])*s.c; return s.VX+s.F*(x-s.o[0])/d,s.VY-s.F*u/d
def corps(P,cam,pos,cap,k=1.,noms=None,ombre=None):
    """Un corps du modèle, posé en pos, tourné vers cap (degrés, 90 : vers le fond) ; ombre(x,y,z) : où tombe chaque point."""
    a=math.radians(cap); ca,sa=math.cos(a),math.sin(a); o=[]
    for n,x in P.items():
        if noms and n not in noms: continue
        for T_ in x:
            q=[[(pos[0]+(f*ca+l*sa)*k,pos[1]+(f*sa-l*ca)*k,pos[2]+h*k) for f,l,h in tr_] for tr_ in T_]
            if ombre: q=[[ombre(*v) for v in t] for t in q]
            q=[[cam(*v) for v in t] for t in q]; o+=[MultiPoint(u+w).convex_hull for u,w in zip(q,q[1:])]
    return unary_union([x.buffer(.05) for x in o])
trace=lambda G,t,op=1: p(chemin(G,.8,30),t,op=op)
def bic(cam,pos,cap,k=1.,ombre=None):
    a=math.radians(cap); pts=[(-25,122),(-17,129),(-9,137),(0,140),(9,137),(17,129),(25,122),(14,125),(0,126),(-14,125)]; f=lambda l,h,d: (pos[0]+(d*math.cos(a)+l*math.sin(a))*k,pos[1]+(d*math.sin(a)-l*math.cos(a))*k,pos[2]+h*k)
    g_=ombre or (lambda *v: v); return unary_union([Polygon([cam(*g_(*f(l,h,d))) for l,h in pts]).buffer(.4) for d in (-5,0,5)]+[MultiPoint([cam(*g_(*f(l,h,d))) for d in (-5,5)]).convex_hull.buffer(1) for l,h in pts])
from shapely.geometry import Polygon
RE,RI,H,N=232.,88.,250.,24                                       # le mur, le jour, un étage, les marches d'un tour
TH0=62.                                                         # l'angle de sa porte (90 : au fond)
PAL=44.                                                         # le palier, en degrés, de part et d'autre
def pt(a,r,z): a=math.radians(a); return r*math.cos(a),r*math.sin(a),z
LAMP=pt(TH0,RE+60,105.)
def eclat(P,etat):
    """La lumière : celle de sa porte ouverte ; tout en bas, le hall."""
    x,y,z=P; d=math.dist(P,pt(TH0,RE-10,60.)); l=.98*math.exp(-(d/(410 if etat==2 else 310))**1.7); b=math.dist((x,y,z),(0,0,-H*3.1)); return .075+l+.75*math.exp(-(b/330)**2)
def escalier(cam,etat):
    F=[]; r=random.Random(3); add=lambda P,t: F.append((sum(cam.d(q) for q in P)/len(P),F_([cam(*q) for q in P],t)))
    zb=-H*3.1; st=(360.)/N
    def dessus(a0,a1,z,q):
        for r0,r1,R_ in ((RI,RI+30,PIERRE),(RI+30,RE-34,ROUGE),(RE-34,RE,PIERRE)):
            n=2 if a1-a0<20 else 1; A=[mix(a0,a1,i/3) for i in range(4)]; m=pt((a0+a1)/2,(r0+r1)/2,z); l=eclat(m,etat); add([pt(a,r0,z) for a in A]+[pt(a,r1,z) for a in A[::-1]],rampe_(R_,l*(1.1 if R_ is PIERRE else 1.05)+q))
        add([pt(a0,RI,z),pt(a0,RE,z),pt(a0+.9,RE,z),pt(a0+.9,RI,z)],rampe_(PIERRE,eclat(pt(a0,160,z),etat)*1.5+.06))
    def limon(a0,a1,z0,z1): add([pt(a0,RI,z0+3),pt(a1,RI,z1+3),pt(a1,RI,z1-26),pt(a0,RI,z0-26)],rampe_(PIERRE,.02+.3*eclat(pt(a0,RI,z0),etat)))
    def fer(a0,a1,z0,z1,n=2):
        for i in range(n): a=mix(a0,a1,(i+.5)/n); z=mix(z0,z1,(i+.5)/n); add([pt(a,RI,z),pt(a+.9,RI,z),pt(a+.9,RI,z+58),pt(a,RI,z+58)],N0)
        P=[pt(a0,RI-3,z0+58),pt(a1,RI-3,z1+58),pt(a1,RI+4,z1+58),pt(a0,RI+4,z0+58)]; add([(x,y,z+4) for x,y,z in P],rampe_(OR,.25+.75*eclat(P[0],etat)))
    def mur(a0,a1,z0,z1,dec=1):
        if z1-z0<4: return
        nb=max(1,round((z1-z0)/66)); h=(z1-z0)/nb
        for j in range(nb):
            q=(a1-a0)/2; o=(j%2)*q/2*dec
            for i in range(-1 if dec==2 and o else 0,2):
                b0,b1=max(a0,a0+i*q+o) if dec==2 else a0+i*q+o,a0+(i+1)*q+o; z=z0+j*h; m=pt((b0+b1)/2,RE,z+h/2)
                add([pt(b0+.35,RE,z+1.6),pt(b1-.35,RE,z+1.6),pt(b1-.35,RE,z+h-1.6),pt(b0+.35,RE,z+h-1.6)],rampe_(PIERRE,eclat(m,etat)*.84+r.uniform(-.015,.03)))
    # le palier, puis la descente : à gauche de sa porte, vers nous
    a=TH0-PAL
    for i in range(6): b=a+i*2*PAL/6; dessus(b,b+2*PAL/6,0,0); limon(b,b+2*PAL/6,0,0); fer(b,b+2*PAL/6,0,0)
    for i in range(int(N*3.0)):
        b=TH0+PAL+i*st; z=-(i+1)*H/N
        dessus(b,b+st,z,0); add([pt(b,RI,z),pt(b,RE,z),pt(b,RE,z+H/N),pt(b,RI,z+H/N)],rampe_(ROUGE,.4*eclat(pt(b,160,z),etat))); limon(b,b+st,z,z-H/N); fer(b,b+st,z,z-H/N)
        mur(b,b+st,z,min(0,z+H-30) if i<N-int(2*PAL/st) else z+H-30)
    for i in range(24): mur(TH0+PAL+i*15,TH0+PAL+i*15+15,0,420,1 if i else 2) if not(i*15>360-2*PAL-1) else None
    for i in range(6): mur(TH0-PAL+i*2*PAL/6,TH0-PAL+(i+1)*2*PAL/6,0,420,0) if i not in (2,3) else mur(TH0-PAL+i*2*PAL/6,TH0-PAL+(i+1)*2*PAL/6,200,420,0)
    F.sort(key=lambda q: -q[0]); fond_=TOUT_(rampe_(PIERRE,0))
    # le hall : un damier rond, éclairé
    for i in range(24):
        for j in range(5): fond_+=F_([cam(*pt(q,rr,zb)) for q,rr in ((i*15,j*50),(i*15+15,j*50),(i*15+15,j*50+50),(i*15,j*50+50))],(IV if (i+j)%2 else RO) if j<2 else (O1 if (i+j)%2 else RB))
    return fond_,F
def porte(cam):
    """L'embrasure et la pièce derrière elle, pleine de lumière ; le battant rouge, ouvert vers l'intérieur."""
    a0,a1=TH0-12.5,TH0+12.5; s=F_([cam(*q) for q in (pt(a0,RE,0),pt(a1,RE,0),pt(a1,RE,196),pt(a0,RE,196))],O1); A,B_=pt(a0,RE,0),pt(a1,RE,0)
    D_=[pt(a0-3,RE+230,0),pt(a1+3,RE+230,0)]; k=clip(poly([cam(*q) for q in (pt(a0,RE,0),pt(a1,RE,0),pt(a1,RE,196),pt(a0,RE,196))]),F_([cam(*q) for q in (A,B_,D_[1],D_[0])],BB)+lames(cam)+F_([cam(*q) for q in (D_[0],D_[1],(D_[1][0],D_[1][1],300),(D_[0][0],D_[0][1],300))],O2)+papier(cam))
    return s+k+''.join(L_([cam(*pt(a,RE,0)),cam(*pt(a,RE,196))],N0,9) for a in (a0,a1))+L_([cam(*pt(a0,RE,196)),cam(*pt(a1,RE,196))],N0,9)
def lames(cam): return ''.join(F_([cam(*q) for q in (pt(a,RE,0),pt(a+3.4,RE,0),pt(a+3.4,RE+230,0),pt(a,RE+230,0))],(O2,O3,BR)[k%3]) for k,a in enumerate(np.arange(TH0-16,TH0+16,4)))
def papier(cam):
    s=''
    for j in range(9):
        for i in range(12): x,y=cam(*pt(TH0-14+i*2.6+(j%2)*1.3,RE+229,12+j*20)); s+=fleur(x,y,1.1,BR)
    return s
def rai_(cam):
    """La lumière de la porte, couchée sur le palier."""
    s=''
    for r0,r1,t in ((RI,RI+30,O1),(RI+30,RE-34,'#dc2a3c'),(RE-34,RE,IV)):
        w=lambda r_: 12+12*(RE-r_)/(RE-RI); s+=F_([cam(*q) for q in (pt(TH0-w(r1),r1,.5),pt(TH0+w(r1),r1,.5),pt(TH0+w(r0),r0,.5),pt(TH0,r0,.5),pt(TH0-w(r0),r0,.5))],t)
    return s
CAMS={1:Oeil(0,-150,330,58,715,560,700),2:Oeil(0,-150,330,58,715,560,700),3:Oeil(-40,-520,760,52,980,540,640)}
def sur(i): return TH0+PAL+(i+.5)*360/N,-(i+1)*H/N
def homme3(cam,i,cyc,cap,hache_=0):
    a,z=sur(i); pos=pt(a,165,z); C_=Corps('debout',cyc,m=.7); s=trace(corps(C_.P,cam,pos,a+cap,.98),J8)
    return pos,s,a
def pl(etat,cam):
    f,F=escalier(cam,etat); s=f; i_=1 if etat==1 else 0
    pos,h,a=homme3(cam,i_,.10,-90 if etat==1 else 90); lim=cam.d((pos[0],pos[1],pos[2]+40)); fait=0; mil=cam.d(pt(TH0,170,30)); pf=0
    # son ombre, sur le mur
    def au_mur(x,y,z): r0=math.hypot(x,y); an=(math.degrees(math.atan2(y,x))-a+180)%360-180; return pt(a+an*1.35+(20 if etat==1 else 25),RE-1.5,pos[2]+(z-pos[2])*1.5-4)
    omb=corps(Corps('debout',.10,m=.6).P,cam,pos,a+(-90 if etat==1 else 90),.98,ombre=au_mur)
    if etat==2: omb=omb.union(bic(cam,pos,a,1.06,ombre=au_mur))
    fin=''
    if etat==2: F=sorted(F+or_(cam),key=lambda q:-q[0])
    for d,q in F:
        if not pf and d<mil:
            pf=1; s+=porte(cam)+rai_(cam)
            if etat==1:
                w=femme(1); P=pt(TH0,178,0); G=corps(w,cam,P,TH0+180,.98); s+=trace(corps(w,cam,P,TH0+180,.98,ombre=lambda x,y,z: (x-math.cos(math.radians(TH0))*z*.75,y-math.sin(math.radians(TH0))*z*.75,.6)),N0,.6)+trace(G,J8)+trace(corps(w,cam,P,TH0+180,.98,('foulard',)),RO)
                s+=trace(corps(w,cam,P,TH0+180,.98,('tete','cheveux')),J8)
        if not fait and d<lim:
            fait=1; fin=(trace(omb,N0,.8) if etat==2 else '')+h
            if etat==1: fin=hache3(cam,pos,a-90)+h
        s+=q
    s+=fin
    return s
def hache3(cam,pos,cap):
    """La hache dans son dos, vue par la même caméra."""
    A=math.radians(cap); q=lambda u,v: cam(pos[0]-math.cos(A)*(9+u*1.5),pos[1]-math.sin(A)*(9+u*1.5),pos[2]+52-v*-1.35)
    s=''.join(f'<path d="{d}" fill="{t}"/>' for d,t in ()); T_h=[(-5,-3.3),(2.4,-3.7),(7,-4.4),(11.6,-7),(14.9,-10.4),(16.9,-5),(17.3,0),(16.7,5.6),(14.6,12.2),(11.2,7.4),(6.6,4.2),(-5,3.3)]
    return F_([q(-1.6,-6),q(1.6,-6),q(2.4,42),q(-1.4,42)],J8)+F_([q(*v) for v in T_h],J8)+F_([q(*v) for v in ((14.9,-10.4),(16.9,-5),(17.3,0),(16.7,5.6),(14.6,12.2),(12.6,6),(13,0),(12.4,-5))],IV)
def or_(cam):
    """L'or coule le long des marches ; personne ne le ramasse."""
    r=random.Random(12); P=[]
    for _ in range(150): a=TH0+r.gauss(6,17); rr=r.uniform(RI+12,RE-12); P.append(pt(a,rr,2))
    for i in range(24):
        for _ in range(max(2,13-i)): a,z=sur(i); P.append(pt(a+r.uniform(-7,7),r.uniform(RI+12,RE-14),z+1.5))
    s=[]
    for x,y,z in P:
        R_=6.2; c=lambda k,dz=0: [cam(x+k*math.cos(t*.45),y+k*math.sin(t*.45),z+dz) for t in range(14)]; l=min(1,eclat((x,y,z),2)*.8+.3); s.append((cam.d((x,y,z))-9,F_(c(R_*1.12),N0,.7)+F_(c(R_,1),rampe_(OR,l))+F_(c(R_*.62,1.2),rampe_(OR,l*.72))))
    return s
# ------------------------------------------- 3 : la place, au petit matin ; la patrouille s'en va, il marche tout seul vers le poste
import coupe
BX,BY,BR_=250.,-40.,235.                                         # le bassin rond, où le soleil se reflète
def place():
    cam=CAMS[3]; r=random.Random(7); s=TOUT_(N0); PX,PY=-190.,560.          # la porte du poste
    def l_(x,y):
        a=abs(x-PX-(PY-y)*.0)/(46+(PY-y)*.34); return (.50+.14*math.exp(-math.hypot(x-BX,y-BY)/500)+(.40*math.exp(-(PY-y)/420) if a<1 else 0))
    R0=BR_+30
    while R0<1750:                                             # les pavés tournent autour du bassin
        n=int(2*math.pi*R0/58); h=33; o=r.random()
        for i in range(n):
            a,b=[2*math.pi*(i+o+q)/n for q in (.03,.97)]; m=(a+b)/2; x,y=BX+(R0+h/2)*math.cos(m),BY+(R0+h/2)*math.sin(m)
            if y>PY-4 or y<-620 or abs(x)>1100: continue
            c=lambda t,R_: cam(BX+R_*math.cos(t),BY+R_*math.sin(t),0); s+=S([c(a,R0+6),c(mix(a,b,.15),R0+1.5),c(mix(a,b,.85),R0+1.5),c(b,R0+6),c(b,R0+h-7),c(mix(a,b,.85),R0+h-2.5),c(mix(a,b,.15),R0+h-2.5),c(a,R0+h-7)],rampe_(PIERRE,l_(x,y)*(1+r.uniform(-.2,.16))),n=3)
        R0+=h+1.5
    # le bassin
    ro=lambda R_,z: [cam(BX+R_*math.cos(t*.0785),BY+R_*math.sin(t*.0785),z) for t in range(80)]
    s+=F_(ro(BR_+26,0),N0)+F_(ro(BR_+24,16),rampe_(PIERRE,.72))+F_(ro(BR_+2,16),N0)+F_(ro(BR_-3,4),RB)
    X,Y=cam(BX,BY+6,4); k=cam.F/cam.d((BX,BY,4)); q=''.join(trait(X-260+r.uniform(0,420),Y-190+i*13,X-120+r.uniform(0,420),Y-190+i*13+r.uniform(-3,3),4,(RO,N0,RO)[i%3],r) for i in range(30))+E_(X,Y,150*k,118*k,O3)+E_(X,Y,150*k,118*k,'url(#po)')+E_(X,Y,98*k,82*k,IV)+f'<ellipse cx="{X+7}" cy="{Y-5}" rx="{98*k}" ry="{82*k}" fill="none" stroke="{N0}" stroke-width="4"/>'+''.join(trait(X-98*k-20,Y+d,X-98*k+w,Y+d+2,6,RB,r)+trait(X+98*k+16,Y+d+9,X+98*k-w,Y+d+7,6,RB,r) for d,w in ((-34,52),(4,70),(40,50)))
    s+=clip(poly(ro(BR_-3,4)),q)
    # le poste : sa façade, en perspective
    x0,x1,Z1=-620,330,430; f=lambda x,z: cam(x,PY,z); B4=lambda x,z,w,h,t: F_([f(x,z),f(x+w,z),f(x+w,z+h),f(x,z+h)],t)
    s+=F_([cam(-1500,PY,0),cam(1500,PY,0),cam(1500,PY+900,0),cam(-1500,PY+900,0)],N0)+B4(x0,0,x1-x0,Z1,N0); z=0
    while z<Z1:
        x=x0-r.uniform(0,50)
        while x<x1: w=r.uniform(46,92); a,b=max(x,x0),min(x+w,x1); x+=w; d=math.hypot((a+b)/2-PX,z-70); s+=B4(a+1.2,z+1.2,b-a-2.4,26.6,rampe_(PIERRE,.10+.42*math.exp(-(d/190)**1.6)+r.uniform(-.02,.03))) if b-a>4 else ''
        z+=29
    s+=B4(x0-16,Z1,x1-x0+32,16,rampe_(PIERRE,.42))+F_([cam(x0-16,PY,Z1+16),cam(x1+16,PY,Z1+16),cam(x1-30,PY+260,Z1+90),cam(x0+30,PY+260,Z1+90)],RB)+''.join(L_([cam(x,PY,Z1+16),cam(x*.94,PY+260,Z1+90)],N0,3) for x in range(-600,340,26))
    for x in (-520,-385,65,200): s+=B4(x-6,196,76,112,N0)+B4(x,202,64,100,O3 if x==200 else rampe_(PIERRE,.14))+''.join(B4(x+q,202,6,100,N0) for q in (12,29,46))+B4(x-10,186,84,9,rampe_(PIERRE,.4))
    s+=B4(PX-86,226,172,46,N0)+B4(PX-82,230,164,38,RB); old=coupe.B_; coupe.B_=lambda x,y,w,h,t: B4(PX+x*.78,234-(y+h)*.78,w*.78,h*.78,t); s+=coupe.LETTRES(0,0,46); coupe.B_=old
    AR=lambda e: [f(PX-52-e,0),f(PX-52-e,122)]+[f(PX-(52+e)*math.cos(math.pi*i/14),122+(52+e)*math.sin(math.pi*i/14)) for i in range(1,14)]+[f(PX+52+e,122),f(PX+52+e,0)]
    s+=F_(AR(15),rampe_(PIERRE,.62))+F_(AR(4),N0)+F_(AR(0),IV)+clip(poly(AR(0)),F_([f(PX-60,0),f(PX-60,200),f(PX-20,200),f(PX-20,0)],O1))
    s+=F_([f(PX+54,0),f(PX+54,130),cam(PX+116,PY-54,124),cam(PX+116,PY-54,0)],N0)+''.join(F_([cam(PX+57+i*15,PY-3-i*13,3),cam(PX+69+i*15,PY-13-i*13,3),cam(PX+69+i*15,PY-13-i*13,122),cam(PX+57+i*15,PY-3-i*13,126)],rampe_(ROUGE,.7-.08*i)) for i in range(4))
    # les ombres viennent vers nous : le soleil est devant
    om=lambda q: (lambda x,y,z: (x+z*.42*q,y-z*1.75*q,.6))
    def quelqu_un(x,y,cap,cyc,kep=0):
        P=Corps('debout',cyc,m=.9).P; c=trace(corps(P,cam,(x,y,0),cap,ombre=om(1)),N0,.8); o=trace(corps(P,cam,(x,y,0),cap),J8)
        if kep: 
            a=math.radians(cap); e=lambda u,h,R_: [cam(x+(u+R_*math.cos(t*.35))*math.cos(a)-R_*math.sin(t*.35)*math.sin(a),y+(u+R_*math.cos(t*.35))*math.sin(a)+R_*math.sin(t*.35)*math.cos(a),h) for t in range(18)]
            o+=p(chemin(MultiPoint(e(1,132,11.5)+e(1,149,10)).convex_hull),J8)+F_(e(1,149,10.2),RO)+F_(e(1,149.5,7),RB); u=lambda f_,l,h: (x+f_*math.cos(a)+l*math.sin(a),y+f_*math.sin(a)-l*math.cos(a),h); G=[u(-6,-12,60),u(-22,-14,176)]; o+=L_([cam(*q) for q in G],J8,5); c+=L_([cam(*om(1)(*q)) for q in G],'rgb(34,26,28)',4)
        return c,o
    L=[(-95,150,100,.08,0)]+[(-215-i*92,-190-j*78,186,.08+.5*(i%2),1) for i in range(3) for j in range(2)]; L.sort(key=lambda q:-q[1]); Q=[quelqu_un(*q) for q in L]
    Q[0]=Q[0]; return s+''.join(c for c,_ in Q)+''.join(o for _,o in Q)
if __name__=='__main__':
    for n in map(int,ARG or (1,2,3)): rend_nuit(f'puits-{n}',pl(n,CAMS[n]) if n<3 else place(),PLEIN,PLEIN)
