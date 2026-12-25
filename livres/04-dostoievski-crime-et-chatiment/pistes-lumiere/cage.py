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
    """L'œil : (x, hauteur, distance à la porte) ; (VX, VY) le point de fuite ; F la focale."""
    def __init__(s,x,h,D,VX=540.,VY=470.,F=760.): s.x,s.h,s.D,s.VX,s.VY,s.F=x,h,D,VX,VY,F
    def k(s,w): return s.F/max(s.D-w,.5)
    def __call__(s,x,h,w): k=s.k(w); return s.VX+(x-s.x)*k,s.VY+(s.h-h)*k
LP,GI,HM=130.,28.,17.                                           # le palier, le giron, la hauteur d'une marche
XE,XT=112.,46.                                                  # demi-largeur de l'escalier, du tapis (la largeur de la porte)
PL_,PH=46.,206.                                                 # demi-largeur et hauteur de la porte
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
def escalier(c,ang,ombres=()):
    """Les murs, les marches, le tapis, et le rai de lumière qui se casse sur chaque marche. ombres : [(x0,x1,w)] ce qui coupe la lumière."""
    pres=c.D-12; R=random.Random(41); s=TOUT_(T(N0,0)); W=[0.]+([LP] if LP<pres else [])+[pres]; a_,b_=rai(ang)
    for sg in (-1,1):
        X=sg*XE; s+=F_([c(X,560,0.),c(X,560,pres)]+[c(X,pente(w)-50,w) for w in W[::-1]],T(N1,0))+F_([c(X,pente(w)+22,w) for w in W]+[c(X,pente(w)-50,w) for w in W[::-1]],T(N1,1))
        V=X-sg*6; w=8.
        while w<pres-6: s+=L_([c(V,pente(w)+84,w),c(V,pente(w)-2,w)],T(AU,1),max(1.,1.7*c.k(w))); w+=14
        s+=L_([c(V,pente(w)+87,w) for w in W],T(BR,1),max(3.,1.6*c.k(0)))
    for f in faces(c):
        dessus=f[0]=='d'; w=f[2] if dessus else f[3]
        if dessus and f[1]>c.h-1: continue
        fx=lambda v: (lambda w: v); s+=F_(bande(c,f,fx(-XE+3),fx(XE-3)),T(BB if dessus else N1,1))+F_(bande(c,f,fx(-XT),fx(XT)),T(RO if dessus else RB,1))
        g0,g1=lambda w: max(-XE+3,a_(w)),lambda w: min(XE-3,b_(w)); h0,h1=lambda w: max(-XT,a_(w)),lambda w: min(XT,b_(w))
        if g1(w)>g0(w)+.2: s+=F_(bande(c,f,g0,lambda w: max(g0(w),g1(w))),T(BR if dessus else BB))
        if h1(w)>h0(w)+.2: s+=F_(bande(c,f,h0,lambda w: max(h0(w),h1(w))),T(RO if dessus else RB))
        for x0,x1,w0 in ombres:                               # quelqu'un se tient dans la lumière : son ombre descend vers nous
            if w>=w0-.1: xs,_,ws=LAMPE; q=lambda x: (lambda w: xs+(x-xs)*(w-ws)/(w0-ws)); s+=F_(bande(c,f,q(x0),q(x1)),T(N0,0),.72)
        for x in (-XT,XT-5): s+=F_(bande(c,f,fx(x),fx(x+5)),T(O2 if dessus else BR,1))
        if not dessus:                                        # le nez de la marche
            k=c.k(w); p0,p1=c(-XE+3,f[1],w),c(XE-3,f[1],w); s+=F_([p0,p1,(p1[0],p1[1]+3.4*k),(p0[0],p0[1]+3.4*k)],T(N0,0),.7)+F_([p0,p1,(p1[0],p1[1]+1.1*k),(p0[0],p0[1]+1.1*k)],T(O2,1))
            l0,l1=g0(w),g1(w)
            if l1>l0+.2: q0,q1=c(l0,f[1],w),c(l1,f[1],w); s+=F_([q0,q1,(q1[0],q1[1]+1.1*k),(q0[0],q0[1]+1.1*k)],T(IV))
    return s
def TOUT_(t): return f'<path d="M-3000 -3000H5000V5000H-3000Z" fill="{t}"/>'
def R_(c,x0,x1,h0,h1,w,t): return F_([c(x0,h1,w),c(x1,h1,w),c(x1,h0,w),c(x0,h0,w)],t)
def fleur(x,y,k,t): return f'<path transform="translate({x:.1f} {y:.1f}) scale({k:.3f})" fill="{t}" d="M0 -10C4 -6 4 -2 0 2C-4 -2 -4 -6 0 -10ZM-9 -7C-3 -5 -1 0 -.8 5C-6 4 -9 0 -9 -7ZM9 -7C3 -5 1 0 .8 5C6 4 9 0 9 -7ZM-.7 4H.7V11H-.7Z"/>'
def palier(c):
    """Le mur du palier : papier peint dans l'ombre, lambris, chambranle. Le trou de la porte est dessiné après."""
    k=c.k(0); s=R_(c,-XE,XE,0,560,0,T(BB,1))
    for i in range(-8,9):
        for j in range(3,30):
            x=i*14+(j%2)*7
            if abs(x)<XE-4 and not (abs(x)<PL_+14 and j*15<PH+14): s+=fleur(*c(x,j*15+64-45,0),.46*k,T(BR,1))
    s+=R_(c,-XE,XE,0,62,0,T(AU,1))+L_([c(-XE,62,0),c(XE,62,0)],T(BR,1),1.4*k)
    for x in (-104,-82,64,86): s+=R_(c,x,x+18,9,53,0,T(N1,1))
    e=9; s+=R_(c,-PL_-e,PL_+e,0,PH+e,0,T(N0,0))+R_(c,-PL_-e+2,PL_+e-2,0,PH+e-2,0,T(BB))+R_(c,-PL_-2.4,PL_+2.4,0,PH+2.4,0,T(O3,1)); return s
def vantail(c,ang):
    """La porte rouge : gonds à gauche, elle s'ouvre vers l'intérieur. Toujours la même, en entier : deux panneaux, une poignée."""
    a=math.radians(ang); ca,sa=math.cos(a),math.sin(a); B=2*PL_; q=lambda u,h: c(-PL_+u*ca,h,-u*sa); Q=lambda u0,u1,h0,h1,t: F_([q(u0,h1),q(u1,h1),q(u1,h0),q(u0,h0)],t); k=c.k(-B*sa*.5)
    s=Q(0,B,0,PH,T(RB))+Q(0,2,0,PH,T(RB,1))
    for h0,h1 in ((20,88),(108,190)):                         # traverses : 20 en bas, 20 au milieu, 16 en haut
        s+=Q(14,B-14,h0,h1,T(RB,0))+Q(16,B-14,h0,h1-2,T(RB,1))+Q(21,B-20,h0+6,h1-8,T(RO))+Q(21,B-20,h0+6,h0+7.4,T(RB,1))
    x,y=q(B-7,98); s+=E_(x+.6*k,y+.8*k,3.2*k,3.2*k,T(N0,0))+E_(x,y,2.9*k,2.9*k,T(O2))+E_(x-.8*k,y-.9*k,1.*k,1.*k,T(IV))
    if ang>1: p0,p1=q(B,PH),q(B,0); e=3.4*k*sa; s+=F_([p0,(p0[0]+e,p0[1]),(p1[0]+e,p1[1]),p1],T(O1))      # la tranche, qui prend la lumière
    return s
def bord(ang): a=math.radians(ang); return -PL_+2*PL_*math.cos(a),-2*PL_*math.sin(a)
def trou(c): return poly([c(-PL_,PH,0),c(PL_,PH,0),c(PL_,0,0),c(-PL_,0,0)]) if c.D>6 else rect(-30,-30,1110,1390)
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
XS,HS=78.,150.
def sonnette(c,bal=0.,tir=0.,ondes=()):
    """Une petite cloche de laiton au bout d'une lame de ressort, un cordon et son anneau. En aplats, sans contour."""
    k=c.k(0); x,y=c(XS,HS,0); s=''
    s+=L_([(8,-36),(8,-30+tir),(9,18+tir),(8.4,44+tir)],T(O3,1),.9)+f'<circle cx="8.4" cy="{48.4+tir:.2f}" r="3.6" fill="none" stroke="{T(RO)}" stroke-width="1.9"/>'      # le cordon
    s+=f'<path d="M10 {-37+tir*.3:.2f}C2 {-46+tir*.3:.2f} -10 {-44+tir*.6:.2f} -10 {-31+tir*.6:.2f}" fill="none" stroke="{T(BR)}" stroke-width="2.2" stroke-linecap="round"/>'+E_(10,-37,3.6,3.6,T(O3,1))+E_(10,-37,1.3,1.3,T(N0,0))
    s+=f'<g transform="translate(-10 {-31+tir*.6:.2f}) rotate({bal:.2f})">'+E_(bal*-.06,24.6,2.5,2.5,T(BR))+f'<path d="M0 0C5 0 7.4 3.4 7.8 9C8.1 14 9.6 17 12 19.6H-12C-9.6 17 -8.1 14 -7.8 9C-7.4 3.4 -5 0 0 0Z" fill="{T(O2)}"/><path d="M1.6 .2C5.4 .6 7.4 3.8 7.8 9C8.1 14 9.6 17 12 19.6H3.4C4.6 13 4.4 5 1.6 .2Z" fill="{T(O3,1)}"/><path d="M-3.6 2.4C-5.6 5 -5.6 11 -7.4 16.4C-4.6 13 -4 7 -3.6 2.4Z" fill="{T(IV)}"/><path d="M-12.6 19.2H12.6V21.6Q0 24 -12.6 21.6Z" fill="{T(O1)}"/>'+'</g>'
    for r,o in ondes: s+=''.join(f'<path d="M{-10+sg*r*.94:.2f} {-20-r*.34:.2f}A{r:.2f} {r:.2f} 0 0 {1 if sg>0 else 0} {-10+sg*r*.94:.2f} {-20+r*.34:.2f}" fill="none" stroke="{T(O1)}" stroke-width="{1.5*o:.2f}" stroke-linecap="round"/>' for sg in (-1,1))
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.4f})">{s}</g>'
def decor(c,ang,dedans='',ombres=(),cloche=(0.,0.,())):
    """Tout le lieu, d'un seul tenant. dedans : ce qui est dans la pièce, derrière la porte."""
    s=''
    if c.D>6:
        s+=escalier(c,ang,ombres)+palier(c)+sonnette(c,*cloche)
    s+=clip(trou(c),piece(c)+dedans+(vantail(c,ang) if c.D>6 else '')) if ang>0 or c.D<=6 else vantail(c,0)
    if c.D>6 and 0<=ang<1.5: s+=R_(c,PL_-1.8,PL_,0,PH,0,T(IV))      # presque fermée : un fil de lumière
    return s
