"""Chez l'usurière : UN décor, dessiné d'un bloc et vu en vraie perspective. Le plan 1 et les plans 12 à 15 sont le même endroit : même escalier, même porte, même pièce.
Unités : x depuis le milieu de la porte, h au-dessus du palier, w la distance devant la porte (négative à l'intérieur).
La lumière est dans la couleur de chaque face (T : 2 éclairé, 1 pénombre, 0 nuit) : aucune ombre ne peut glisser sur la porte ou sur les murs."""
import functools
from melange import *
from raskolnikov import Corps, Vue, silhouette, chemin
from femmes import usuriere_
IV,O1,O2,O3,BR,BB,AU,N1,N0='#f6ead0','#e2c47c','#cfa63f','#b98d2c','#7d5c43','#55403c','#3a2b2d','#231d20','#1b1619'; RO,RB='#c8182c','#8f1526'
def T(c,l=2):
    if l<2: c=(PENOMBRE,NUIT)[1-l].get(c) or '#'+''.join('%02x'%int(b+(int(c[i:i+2],16)-b)*(.56,.26)[1-l]) for i,b in ((1,18),(3,14),(5,17)))
    return 'rgb(%d,%d,%d)'%tuple(int(c[i:i+2],16) for i in (1,3,5))
def F_(P,t,op=None): d='M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in P)+'Z'; return f'<path d="{d}" fill="{t}"'+(f' opacity="{op}"' if op else '')+'/>'
def L_(P,t,w): return '<path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in P)+f'" fill="none" stroke="{t}" stroke-width="{w:.2f}" stroke-linecap="round" stroke-linejoin="round"/>'
def E_(x,y,rx,ry,t): return f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{t}"/>'
class Cam:
    """L'œil : (x, hauteur, distance à la porte) ; (VX, VY) le point de fuite ; F la focale ; p : il baisse la tête (radians)."""
    def __init__(s,x,h,D,VX=540.,VY=470.,F=760.,p=0.): s.x,s.h,s.D,s.VX,s.VY,s.F,s.p,s.c,s.s=x,h,D,VX,VY,F,p,math.cos(p),math.sin(p)
    def z(s,h,w): return max((s.D-w)*s.c+(s.h-h)*s.s,.5)
    def k(s,w,h=None): return s.F/(max(s.D-w,.5) if h is None or not s.p else s.z(h,w))
    def __call__(s,x,h,w):
        k=s.F/s.z(h,w); return s.VX+(x-s.x)*k,s.VY-((h-s.h)*s.c+(s.D-w)*s.s)*k
    def pres(s): return s.D-12 if s.p<.05 else min(s.D+(s.h*s.s-10)/s.c,s.D+260)
LP,GI,HM=130.,28.,17.                                           # le palier, le giron, la hauteur d'une marche
XE,XT=112.,46.                                                  # demi-largeur de l'escalier, du tapis (la largeur de la porte)
PL_,PH,PS=46.,212.,168.                                                 # demi-largeur et hauteur de la porte
WF=-190.                                                        # le mur du fond de sa pièce
pente=lambda w: -HM/GI*max(0.,w-LP)
def faces(c):
    """Du haut vers nous : ('d', niveau, loin, près) un dessus ; ('c', haut, bas, w) une contremarche."""
    pres=c.D-12; F=[('d',0.,0.,min(LP,pres))]; i=0
    while LP+GI*i<pres: w=LP+GI*i; F+=[('c',-HM*i,-HM*(i+1),w),('d',-HM*(i+1),w,min(w+GI,pres))]; i+=1
    return F
def bande(c,f,a,b):
    """La partie d'une face entre les bords a(w) et b(w)."""
    w0,w1=(f[2],f[3]) if f[0]=='d' else (f[3],f[3]); h0,h1=(f[1],f[1]) if f[0]=='d' else (f[1],f[2]); return [c(a(w0),h0,w0),c(b(w0),h0,w0),c(b(w1),h1,w1),c(a(w1),h1,w1)]
LAMPE=(34.,150.,-120.)                                          # sa lampe, dans la pièce : toute la lumière vient d'elle
def rai(ang):
    """Le bord gauche et le bord droit de la lumière qui sort par la porte, à la distance w ; ang : l'ouverture en degrés."""
    a=math.radians(ang); xf,wf=-PL_+2*PL_*math.cos(a),-2*PL_*math.sin(a); xs,_,ws=LAMPE; g_=lambda x,w0: (lambda w: xs+(x-xs)*(w-ws)/(w0-ws)); return g_(min(xf,PL_-1.6),min(wf,0) if wf>ws+8 else ws+8),g_(PL_,0.)
def fleur_m(c,X,h,w,s,t):
    """Une fleur du papier peint sur un mur de côté, couchée dans sa perspective."""
    x,y=c(X,h,w); q=c.F/(c.D-w)**2; return f'<path transform="matrix({abs(X-c.x)*q*s:.4f} {(c.h-h)*q*s*(1 if X>c.x else -1):.4f} 0 {c.k(w)*s:.4f} {x:.1f} {y:.1f})" fill="{t}" d="{FL}"/>'
FL='M0 -10C4 -6 4 -2 0 2C-4 -2 -4 -6 0 -10ZM-9 -7C-3 -5 -1 0 -.8 5C-6 4 -9 0 -9 -7ZM9 -7C3 -5 1 0 .8 5C6 4 9 0 9 -7ZM-.7 4H.7V11H-.7Z'
def escalier(c,ang,ombres=(),noir=0,plafond=430.):
    """Un boyau : deux murs lambrissés, un plafond à poutres, les marches, le tapis ; le rai de lumière se casse sur chaque marche.
    ombres : [(x0,x1,w)] ce qui coupe la lumière. noir : 1 la nuit, on ne devine que l'arête des marches."""
    pres=c.D-12; s=TOUT_(T(N0,0)); W=[0.]+([LP] if LP<pres else [])+[pres]; a_,b_=rai(ang); ruban=lambda X,h0,h1,t: F_([c(X,pente(w)+h1,w) for w in W]+[c(X,pente(w)+h0,w) for w in W[::-1]],t)
    for w0 in range(0,int(pres),38):                          # les poutres
        w1=min(w0+13,pres); s+=F_([c(-XE,pente(w0)+plafond,w0),c(XE,pente(w0)+plafond,w0),c(XE,pente(w1)+plafond,w1),c(-XE,pente(w1)+plafond,w1)],T(N1,1))
    for sg in (-1,1):
        X=sg*XE; s+=ruban(X,60,plafond,T(N1,0 if sg>0 else 1))
        for i in range(int(pres/17)+1):
            w=9+i*17
            if w<pres-14:
                for j in range(12):
                    h=pente(w)+96+j*28+(i%2)*14
                    if h<pente(w)+plafond-8: s+=fleur_m(c,X,h,w,.52,T(BB if sg<0 else N1,1 if sg<0 else 1))
        s+=ruban(X,-60,72,T(AU if sg<0 else N1,1)); w=4.
        while w<pres-4:
            w1=min(w+26,pres-3); q=[c(X,pente(w)+60,w),c(X,pente(w1)+60,w1),c(X,pente(w1)+8,w1),c(X,pente(w)+8,w)]; s+=F_(q,T(N1,0))+L_(q+q[:1],T(BB,1),max(1.,.5*c.k(w))); w+=32
        s+=ruban(X,72,78,T(BR,1))+L_([c(X,pente(w)+78,w) for w in W],T(O3,1),max(1.5,.6*c.k(0)))
    for f in faces(c):
        dessus=f[0]=='d'; w=f[2] if dessus else f[3]; loin=noir and w>LP+GI
        if dessus and f[1]>c.h-1: continue
        fx=lambda v: (lambda w: v); s+=F_(bande(c,f,fx(-XE+3),fx(XE-3)),T((AU if loin else BB) if dessus else N1,0 if loin and not dessus else 1))+F_(bande(c,f,fx(-XT),fx(XT)),T((RB if noir else RO) if dessus else RB,1 if dessus or not noir else 0))
        g0,g1=lambda w: max(-XE+3,a_(w)),lambda w: min(XE-3,b_(w)); h0,h1=lambda w: max(-XT,a_(w)),lambda w: min(XT,b_(w))
        if g1(w)>g0(w)+.2: s+=F_(bande(c,f,g0,lambda w: max(g0(w),g1(w))),T(BR if dessus else BB))
        if h1(w)>h0(w)+.2: s+=F_(bande(c,f,h0,lambda w: max(h0(w),h1(w))),T(RO if dessus else RB))
        for x0,x1,w0 in ombres:                               # quelqu'un se tient dans la lumière : son ombre descend vers nous
            if w>=w0-.1: xs,_,ws=LAMPE; q=lambda x: (lambda w: xs+(x-xs)*(w-ws)/(w0-ws)); s+=F_(bande(c,f,q(x0),q(x1)),T(N0,0),.72)
        if not dessus:                                        # le nez de la marche
            k=c.k(w); p0,p1=c(-XE+3,f[1],w),c(XE-3,f[1],w); s+=F_([p0,p1,(p1[0],p1[1]+3.4*k),(p0[0],p0[1]+3.4*k)],T(N0,0),.7)+F_([p0,p1,(p1[0],p1[1]+.9*k),(p0[0],p0[1]+.9*k)],T(BR if noir else O3,1))
            l0,l1=g0(w),g1(w)
            if l1>l0+.2: q0,q1=c(l0,f[1],w),c(l1,f[1],w); s+=F_([q0,q1,(q1[0],q1[1]+1.*k),(q0[0],q0[1]+1.*k)],T(O1))
    return s
def TOUT_(t): return f'<path d="M-3000 -3000H5000V5000H-3000Z" fill="{t}"/>'
def R_(c,x0,x1,h0,h1,w,t): return F_([c(x0,h1,w),c(x1,h1,w),c(x1,h0,w),c(x0,h0,w)],t)
def fleur(x,y,k,t): return f'<path transform="translate({x:.1f} {y:.1f}) scale({k:.3f})" fill="{t}" d="{FL}"/>'
def arche(e=0.,n=14): return [(-PL_-e,0.),(-PL_-e,PS)]+[(-(PL_+e)*math.cos(math.pi*i/n),PS+(PH-PS+e)*math.sin(math.pi*i/n)) for i in range(1,n)]+[(PL_+e,PS),(PL_+e,0.)]
def palier(c):
    """Le mur du palier : papier peint dans l'ombre, lambris, chambranle. Le trou de la porte est dessiné après."""
    k=c.k(0); s=R_(c,-XE,XE,0,560,0,T(BB,1))
    for i in range(-8,9):
        for j in range(3,30):
            x=i*14+(j%2)*7
            if abs(x)<XE-4 and not (abs(x)<PL_+17 and j*15+19<PH+22): s+=fleur(*c(x,j*15+64-45,0),.46*k,T(BR,1))
    s+=R_(c,-XE,XE,0,62,0,T(AU,1))+L_([c(-XE,62,0),c(XE,62,0)],T(BR,1),1.4*k)
    for x in (-104,-82,64,86): s+=R_(c,x,x+18,9,53,0,T(N1,1))
    A=lambda e,t: F_([c(x,h,0) for x,h in arche(e)],t); s+=A(13,T(N0,0))+A(11,T(AU,1))+A(5,T(N0,0))+A(3.4,T(BB,1))      # le chambranle, cintré
    return s+F_([c(x,h,0) for x,h in ((-7,PH+1),(7,PH+1),(9,PH+17),(-9,PH+17))],T(BR,1))
def vantail(c,ang):
    """La porte de l'usurière : haute, cintrée, rouge sombre ; deux longs panneaux en ogive cernés d'un filet doré, une plaque et sa serrure. Gonds à gauche, elle s'ouvre vers l'intérieur."""
    a=math.radians(ang); ca,sa=math.cos(a),math.sin(a); B=2*PL_; q=lambda u,h: c(-PL_+u*ca,h,-u*sa); k=c.k(-B*sa*.5); haut=lambda u: PS+(PH-PS)*math.sqrt(max(0.,1-((u-PL_)/PL_)**2))
    s=F_([q(0,0),q(0,PS)]+[q(PL_-PL_*math.cos(math.pi*i/14),haut(PL_-PL_*math.cos(math.pi*i/14))) for i in range(1,14)]+[q(B,PS),q(B,0)],T(RB,1))
    def og(u0,u1,h0,m):                                       # un panneau : son sommet suit le cintre
        U=[mix(u0,u1,i/8) for i in range(9)]; return [q(u0,h0)]+[q(u,haut(u)-m) for u in U]+[q(u1,h0)]
    for u0,u1 in ((11,43.5),(48.5,B-11)):
        s+=F_(og(u0,u1,64,15),T(RB,0))+L_(og(u0+2.6,u1-2.6,66.6,18)+[q(u0+2.6,66.6)],T(O3,1),max(1.,.75*k))+F_(og(u0+6.5,u1-6.5,70.5,23),T(RB,1))
        z=[q(u0,18),q(u0,54),q(u1,54),q(u1,18)]; s+=F_(z,T(RB,0))+L_([q(u0+2.6,20.6),q(u0+2.6,51.4),q(u1-2.6,51.4),q(u1-2.6,20.6),q(u0+2.6,20.6)],T(O3,1),max(1.,.75*k))
    s+=F_([q(0,0),q(0,8),q(B,8),q(B,0)],T(N1,1))              # la plinthe de métal
    x0,x1=B-9.4,B-2.6; s+=F_([q(x0,86),q(x0,112),q((x0+x1)/2,116),q(x1,112),q(x1,86),q((x0+x1)/2,82)],T(O3,1)); x,y=q((x0+x1)/2,105); s+=E_(x,y+.5*k,2.9*k*max(.4,ca),2.9*k,T(N0,0))+E_(x,y,2.4*k*max(.4,ca),2.4*k,T(O2)); x,y=q((x0+x1)/2,93); s+=E_(x,y,1.1*k,1.1*k,T(N0,0))+F_([(x-.5*k,y),(x+.5*k,y),(x+.9*k,y+3.4*k),(x-.9*k,y+3.4*k)],T(N0,0))
    if ang>1: p0,p1=q(B,PS),q(B,0); e=3.*k*sa; s+=F_([p0,(p0[0]+e,p0[1]+e*.3),(p1[0]+e,p1[1]),p1],T(BR))      # la tranche
    return s
def bord(ang): a=math.radians(ang); return -PL_+2*PL_*math.cos(a),-2*PL_*math.sin(a)
def trou(c): return poly([c(x,h,0) for x,h in arche()]) if c.D>6 else rect(-400,-400,1500,1800)
def piece(c):
    """Sa pièce : le papier peint à tulipes, éclairé par la lampe qu'on ne voit pas, la plinthe, le plancher rouge."""
    k=c.k(WF); s=TOUT_(T(O2))+F_([c(-420,560,WF),c(-60,560,WF),c(-130,0,WF),c(-420,0,WF)],T(O3))+F_([c(30,560,WF),c(420,560,WF),c(420,0,WF),c(-20,0,WF)],T(O1))
    for i in range(-20,24):
        for j in range(3,34):
            x,y=c(i*15+(j%2)*7.5,j*14,WF)
            if -30<x<1110 and -30<y<1390: s+=fleur(x,y,.44*k,T(O3) if i*15+j*2>-40 else 'rgb(150,112,42)')
    s+=R_(c,-420,420,0,24,WF,T(BB))+L_([c(-420,24,WF),c(420,24,WF)],T(N0),.9*k); pr=min(c.D-12,0.)
    if pr>WF:
        s+=F_([c(-420,0,WF),c(420,0,WF),c(420,0,pr),c(-420,0,pr)],T(N0,0))
        for i in range(-16,16): s+=F_([c(i*26,0,WF),c(i*26+25,0,WF),c(i*26+25,0,pr),c(i*26,0,pr)],T(RO if i%3 else RB))
    return s
# ---------------------------------------------- la sonnette, dessinée pour cet épisode
XS,HS=80.,150.
def sonnette(c,bal=0.,tir=0.,ondes=()):
    """La sonnette de ce livre : une tulipe de laiton, renversée, la fleur du papier peint ; un ressort de fer, un cordon rouge et son gland."""
    k=c.k(0); x,y=c(XS,HS,0); u=tir*.5; pt=lambda P: 'M'+'L'.join(f'{a} {b}' for a,b in P)+'Z'
    s=f'<path d="M6 -52H13V-30H6Z" fill="{T(N0,0)}"/><path d="M7.4 -50.4H11.6V-31.6H7.4Z" fill="{T(BR,1)}"/><path d="M9.5 -41C2 {-50+u:.2f} -13 {-48+u:.2f} -12 {-38+u:.2f}C-11.4 {-33+u:.2f} -4.6 {-34+u:.2f} -5.4 {-38.6+u:.2f}C-6 {-41+u:.2f} -9 {-40+u:.2f} -8.4 {-35+u:.2f}" fill="none" stroke="{T(O3,1)}" stroke-width="1.5" stroke-linecap="round"/>'
    s+=L_([(9.5,-32),(9.5,8+tir)],T(RB),1.5)+f'<g transform="translate(9.5 {8+tir:.2f})"><path d="M-2.6 0H2.6L3.4 4H-3.4Z" fill="{T(O3)}"/><path d="M-3 4.6H3L4.4 17L2.2 15L0 18L-2.2 15L-4.4 17Z" fill="{T(RB)}"/></g>'
    s+=f'<g transform="translate(-8.4 {-35+u:.2f}) rotate({bal:.2f})"><g transform="rotate({-bal*.5:.2f})">'+L_([(0,16),(0,27)],T(N0,0),1.2)+E_(0,28.6,2.3,2.3,T(RO))+'</g>'
    s+=f'<path d="M0 0C-7 1 -11.4 7 -11 14.5L-13 24.6L-6 20.4L0 25Z" fill="{T(O2)}"/><path d="M0 0C7 1 11.4 7 11 14.5L13 24.6L6 20.4L0 25Z" fill="{T(O3,1)}"/><path d="M0 1.6C-4.4 6 -5.6 14 -6 20.4L0 25L6 20.4C5.6 14 4.4 6 0 1.6Z" fill="{T(O3)}"/><path d="M-2.6 -1.4H2.6V1.4H-2.6Z" fill="{T(BR)}"/></g>'
    for r,o in ondes: s+=''.join(f'<path d="M{-8.4+sg*r*.94:.2f} {-20-r*.34:.2f}A{r:.2f} {r:.2f} 0 0 {1 if sg>0 else 0} {-8.4+sg*r*.94:.2f} {-20+r*.34:.2f}" fill="none" stroke="{T(O2,1)}" stroke-width="{1.2*o:.2f}" stroke-linecap="round"/>' for sg in (-1,1))
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.4f})">{s}</g>'
def decor(c,ang,dedans='',ombres=(),cloche=(0.,0.,()),noir=0,plafond=430.,sol=''):
    """Tout le lieu, d'un seul tenant. dedans : ce qui est dans la pièce, derrière la porte."""
    s=''
    if c.D>6:
        s+=escalier(c,ang,ombres,noir,plafond)+palier(c)+sonnette(c,*cloche)+sol
    s+=clip(trou(c),piece(c)+dedans+(vantail(c,ang) if c.D>6 else '')) if ang>0 or c.D<=6 else vantail(c,0)
    if c.D>6 and 0<=ang<1.6: s+=R_(c,PL_-1.7,PL_,0,PS+3,0,T(IV))      # presque fermée : un fil de lumière ; dès qu'elle bouge, c'est l'ouverture qui éclaire
    return s
