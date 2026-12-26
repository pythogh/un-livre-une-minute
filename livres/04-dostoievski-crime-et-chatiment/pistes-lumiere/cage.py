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
# ---------------------------------------------- la pierre : chaque bloc est dessiné, sa couleur vient de sa distance à la lumière
PIERRE=('#110d10','#191316','#241a1c','#332524','#46332c','#5e4535','#7a5a3f','#97714a','#b48a55','#cda467')
ROUGE=('#160b0e','#260c12','#3d0f17','#5a121d','#7a1522','#9c1727','#bb182a','#c8182c')
def rampe_(P,l):
    """Une couleur continue dans une rampe, l de 0 (nuit) à 1 (en pleine lumière)."""
    l=max(0.,min(.9999,l))*(len(P)-1); i=int(l); f=l-i; a,b=P[i],P[min(i+1,len(P)-1)]; return 'rgb(%d,%d,%d)'%tuple(round(int(a[k:k+2],16)*(1-f)+int(b[k:k+2],16)*f) for k in (1,3,5))
LANT=(-86.,150.,16.)                                            # la lanterne, à gauche de la porte : la seule lumière du palier
class Jour:
    """La lumière : f, la force de la lanterne (0 à 1) ; ang, l'ouverture de la porte, d'où sort la lumière de la pièce."""
    def __init__(s,f=1.,ang=0.,t=0.): s.f,s.ang,s.t=f,ang,t; s.o=min(1.,ang/45)
    def __call__(s,x,h,w):
        d=math.dist((x,h,w),LANT); l=.74*s.f*math.exp(-(d/(122*(.35+.65*s.f)))**1.12)
        if s.o>0: d=math.dist((x,h,w),(24.,90.,2.)); l+=.55*s.o*math.exp(-(d/125)**1.3)
        return l+.06*min(1,.4+s.f*3)
@functools.lru_cache(None)
def blocs(u0,u1,y0,y1,gr,lu=25.,hy=13.):
    """Un mur par assises irrégulières : (contour, arête claire, arête sombre, éclats, milieu, humeur)."""
    r=random.Random(gr); o=[]; y=y0; w=lambda k: r.uniform(-k,k)
    while y<y1:
        H=hy*r.uniform(.86,1.14); u=u0-r.uniform(0,lu)
        while u<u1:
            L=lu*r.uniform(.62,1.35); a,b=max(u0,u)+.55,min(u1,u+L)-.55; u+=L
            if b-a<3: continue
            c0,c1=y+.5,y+H-.5; e=1.5
            P=[(a+w(.6),c0+e),(a+e,c0+w(.4)),((a+b)/2,c0+w(.6)),(b-e,c0+w(.4)),(b+w(.6),c0+e),(b+w(.5),c1-e),(b-e,c1+w(.4)),((a+b)/2+w(2),c1+w(.6)),(a+e,c1+w(.4)),(a+w(.6),c1-e)]
            hi=[P[9],P[8],P[7],P[6],P[5],(P[6][0],P[6][1]-1.1),(P[7][0],P[7][1]-1.0),(P[8][0],P[8][1]-1.1)]; lo=[P[0],P[1],P[2],P[3],P[4],(P[3][0],P[3][1]+1.2),(P[2][0],P[2][1]+1.1),(P[1][0],P[1][1]+1.2)]
            ec=[]
            for _ in range(r.randint(1,4)): x_,y_,t_=r.uniform(a+2,b-2),r.uniform(c0+2,c1-2),r.uniform(.35,1.1); ec.append(([(x_-t_*1.6,y_),(x_-t_*.3,y_+t_),(x_+t_*1.5,y_+t_*.3),(x_+t_*.6,y_-t_*.8)],r.random()<.6))
            fi=None
            if r.random()<.16: x_=r.uniform(a+3,b-3); fi=[(x_,c1),(x_+w(2),mix(c0,c1,.6)),(x_+w(3),mix(c0,c1,.25)),(x_+w(2)+.6,mix(c0,c1,.6))]
            o.append((P,hi,lo,ec,fi,((a+b)/2,(c0+c1)/2),r.uniform(-.16,.12)))
        y+=H
    return o
def maconne(c,F,B,jour,garde=lambda u,y: True,force=1.):
    """Dessine des blocs posés dans le plan F(u,y) → (x,h,w)."""
    s=''; Q=lambda P: [c(*F(*q)) for q in P]; pr=c.D-9
    for P,hi,lo,ec,fi,(mu,my),hum in B:
        if not garde(mu,my): continue
        W=[F(*q) for q in P]
        if max(q[2] for q in W)>pr: continue
        x,h,w=F(mu,my); l=jour(x,h,w)*force*(1+hum); k=c.k(w)
        A=[c(*q) for q in W]
        if max(a for a,_ in A)<-60 or min(a for a,_ in A)>1140 or max(b for _,b in A)<-60 or min(b for _,b in A)>1420: continue
        s+=F_(A,rampe_(PIERRE,l))
        if k>1.25 and l>.05: s+=F_(Q(hi),rampe_(PIERRE,l*1.3+.02))+F_(Q(lo),rampe_(PIERRE,l*.66))
        if k>2.1 and l>.06:
            s+=''.join(F_(Q(e),rampe_(PIERRE,l*(.6 if b else 1.35))) for e,b in ec)
            if fi: s+=F_(Q(fi),rampe_(PIERRE,l*.4))
    return s
def arcade(c,w,jour,ep=15.):
    """Une arche de pierre jetée d'un mur à l'autre de l'escalier ; elle passe au-dessus de nous."""
    if c.D-w-ep<12: return ''
    g0=pente(w); r=XE-6; hs=g0+90; f=.6; pt=lambda a,k,w_: (-r*k*math.cos(a),hs+r*f*k*math.sin(a),w_); n=17; s=''; pr=max(.12,min(1.,(c.D-w-40)/130))      # tout près de nous, elle retombe dans le noir
    s+=F_([c(-XE-3,hs,w+ep)]+[c(*pt(math.pi*i/24,1.,w+ep)) for i in range(25)]+[c(XE+3,hs,w+ep),c(XE+3,hs+400,w+ep),c(-XE-3,hs+400,w+ep)],rampe_(PIERRE,.02))      # le mur qu'elle porte
    for i in range(n):                                        # le dessous, éclairé par la lanterne ; puis les claveaux, à contre-jour
        a,b=math.pi*(i+.04)/n,math.pi*(i+.96)/n; m=(a+b)/2; l=jour(*pt(m,1.,w)); s+=F_([c(*pt(a,1.,w)),c(*pt(b,1.,w)),c(*pt(b,1.,w+ep)),c(*pt(a,1.,w+ep))],rampe_(PIERRE,pr*(.05+l*1.7*(1+.14*math.sin(i*7)))))
        l2=.055+.05*math.sin(i*5.1)**2; s+=F_([c(*pt(a,1.01,w+ep)),c(*pt(m,1.005,w+ep)),c(*pt(b,1.01,w+ep)),c(*pt(b,1.2,w+ep)),c(*pt(m,1.225,w+ep)),c(*pt(a,1.2,w+ep))],rampe_(PIERRE,pr*(.10+l2+.4*l)))
        s+=L_([c(*pt(a,1.012,w+ep)),c(*pt(b,1.012,w+ep))],rampe_(PIERRE,pr*l*1.9),max(1.,.8*c.k(w)))
    return s
@functools.lru_cache(None)
def usure(i):
    """Le nez d'une marche : creusé au milieu par les pas, ébréché."""
    r=random.Random(300+i); return [(x,-2.2*math.exp(-(x/46)**2)-r.uniform(0,.9)-(1.6 if r.random()<.12 else 0)) for x in range(-int(XE),int(XE)+1,8)]
def escalier(c,jour,ang,ombres=(),arches=()):
    """Une vieille cage de pierre : deux murs, des arches, des marches usées, un tapis rouge ; tout se perd dans le noir loin de la lanterne."""
    pres=c.D-10; s=TOUT_(rampe_(PIERRE,0)); a_,b_=rai(ang)
    for sg in (-1,1):
        X=sg*XE; s+=maconne(c,lambda u,y: (X,pente(u)+y,u),blocs(0.,620.,-60.,330.,71+sg),jour,force=1. if sg<0 else .92)
    F=faces(c)
    for n_,f in enumerate(F):
        dessus=f[0]=='d'; w=f[2] if dessus else f[3]; i=int(round((w-LP)/GI)); U=usure(i) if w>=LP else None
        if dessus and f[1]>c.h-1: continue
        wm=(f[2]+f[3])/2 if dessus else w; hm=f[1] if dessus else (f[1]+f[2])/2; fx=lambda v: (lambda w: v); r=random.Random(40+n_)
        if dessus:                                            # des dalles, chacune sa valeur ; le bord près de nous est usé
            X=[-XE]; 
            while X[-1]<XE: X.append(min(XE,X[-1]+r.uniform(34,62)))
            prof=[(f[2],f[3])] if w>=LP else [(a,min(a+32.5,f[3])) for a in np.arange(0,f[3],32.5)]
            for p0,p1 in prof:
                for a,b in zip(X,X[1:]): l=jour((a+b)/2,hm,(p0+p1)/2)*(1+r.uniform(-.14,.14))*1.12; s+=F_([c(a+.5,hm,p0+.4),c(b-.5,hm,p0+.4),c(b-.5,hm,p1),c(a+.5,hm,p1)],rampe_(PIERRE,l))
            for a in range(-46,46,23): s+=F_(bande(c,f,fx(a),fx(a+23.2)),rampe_(ROUGE,jour(a+11,hm,wm)*1.25+.03))
        else:
            for a in range(-112,112,28): s+=F_(bande(c,f,fx(a),fx(a+28.2)),rampe_(PIERRE,jour(a+14,hm,wm)*.5))
            s+=F_(bande(c,f,fx(-XT),fx(XT)),rampe_(ROUGE,jour(0,hm,wm)*.62+.01))
        if ang>13:                                           # la lumière de la pièce se casse sur les marches
            l=(.62 if dessus else .38)*min(1,(ang-13)/14); g0,g1=lambda w: max(-XE,a_(w)),lambda w: min(XE,b_(w)); h0,h1=lambda w: max(-XT,a_(w)),lambda w: min(XT,b_(w)); q=math.exp(-wm/330)
            if g1(w)>g0(w)+.2: s+=F_(bande(c,f,g0,lambda w: max(g0(w),g1(w))),rampe_(PIERRE,(l+.05)*q*1.15))
            if h1(w)>h0(w)+.2: s+=F_(bande(c,f,h0,lambda w: max(h0(w),h1(w))),rampe_(ROUGE,(l+.42*min(1,(ang-13)/14))*q))
            for x0,x1,w0 in ombres:
                if w>=w0-.1: xs,_,ws=LAMPE; q_=lambda x: (lambda w: xs+(x-xs)*(w-ws)/(w0-ws)); s+=F_(bande(c,f,q_(x0),q_(x1)),rampe_(PIERRE,0),.7)
        for x in (-XT,XT-4): s+=F_(bande(c,f,fx(x),fx(x+4)),rampe_(PIERRE,jour(x,hm,wm)*(1.35 if dessus else .8)+.02))
        if not dessus:
            H=[c(x,f[1]+y,w) for x,y in U]; B=[c(x,f[1]+y-3.2,w) for x,y in U]; k=c.k(w); G=[c(x,f[1]+y-5.6,w) for x,y in U]
            s+=F_(H+G[::-1],rampe_(PIERRE,0),.55)
            for a,b,d,e,(x,y) in zip(H,H[1:],B[1:],B,U): m=abs(x+4)<XT; s+=F_([a,b,d,e],rampe_(ROUGE if m else PIERRE,jour(x+4,f[1],w)*(1.45 if m else 1.7)+.05))
    return s
def TOUT_(t): return f'<path d="M-3000 -3000H5000V5000H-3000Z" fill="{t}"/>'
def R_(c,x0,x1,h0,h1,w,t): return F_([c(x0,h1,w),c(x1,h1,w),c(x1,h0,w),c(x0,h0,w)],t)
FL='M0 -10C4 -6 4 -2 0 2C-4 -2 -4 -6 0 -10ZM-9 -7C-3 -5 -1 0 -.8 5C-6 4 -9 0 -9 -7ZM9 -7C3 -5 1 0 .8 5C6 4 9 0 9 -7ZM-.7 4H.7V11H-.7Z'
def fleur(x,y,k,t): return f'<path transform="translate({x:.1f} {y:.1f}) scale({k:.3f})" fill="{t}" d="{FL}"/>'
def arche(e=0.,n=14): return [(-PL_-e,0.),(-PL_-e,PS)]+[(-(PL_+e)*math.cos(math.pi*i/n),PS+(PH-PS+e)*math.sin(math.pi*i/n)) for i in range(1,n)]+[(PL_+e,PS),(PL_+e,0.)]
@functools.lru_cache(None)
def clous():
    r=random.Random(9); return [(r.uniform(-1,1),r.uniform(0,1)) for _ in range(40)]
def palier(c,jour):
    """Le mur du palier, de la même pierre ; la porte est au fond d'une arche à claveaux."""
    s=R_(c,-XE,XE,0,420,0,rampe_(PIERRE,0)); dans=lambda u,y: not (abs(u)<PL_+7 and y<PS) and not (math.hypot(u/(PL_+6),(y-PS)/(PH-PS+6))<1 and y>=PS)
    s+=maconne(c,lambda u,y: (u,y,0.),blocs(-XE,XE,0.,400.,90),jour,dans)
    n=13; ry=PH-PS; pt=lambda a,e: (-(PL_+e)*math.cos(a),PS+(ry+e)*math.sin(a),0.)
    def cl(P,x,h,i): l=jour(x,h,0.)*(1.15+.16*math.sin(i*5.3)); return F_([c(*q) for q in P],rampe_(PIERRE,l+.02))
    s+=F_([c(x,h,0) for x,h in arche(15.5)],rampe_(PIERRE,.01))
    for i in range(n): a,b=math.pi*(i+.05)/n,math.pi*(i+.95)/n; m=(a+b)/2; e=17 if i==n//2 else 14.5; s+=cl([pt(a,3),pt(m,2.8),pt(b,3),pt(b,14),pt(m,e+.6),pt(a,14)],*pt(m,8)[:2],i)
    for sg in (-1,1):
        h=0.
        for i in range(9): e=13.6+(1.6 if i%2 else 0); s+=cl([(sg*(PL_+3),h+.5,0.),(sg*(PL_+e),h+.6,0.),(sg*(PL_+e),h+18.2,0.),(sg*(PL_+3),h+18.1,0.)],sg*(PL_+8),h+9,i+sg); h+=PS/9
    return s+F_([c(x,h,0) for x,h in arche(3)],rampe_(PIERRE,.015))+R_(c,-XE,-PL_-16,0,7,0.,rampe_(PIERRE,.05))+R_(c,PL_+16,XE,0,7,0.,rampe_(PIERRE,.03))
def lanterne(c,f,t):
    """Une lanterne de fer accrochée au mur ; sa flamme est la seule lumière de l'escalier."""
    x,y=c(LANT[0],LANT[1],6.); k=c.k(6.); n=rampe_(PIERRE,.0); b=rampe_(PIERRE,.42*f+.03); v=.5*math.sin(11*t)+.35*math.sin(17.3*t+1)
    s=f'<path d="M-15 33H-11V15H-15Z" fill="{b}"/><path d="M-13 29C-9 36 0 36 0 27" fill="none" stroke="{n}" stroke-width="3.4" stroke-linecap="round"/><path d="M-13 29C-9 36 0 36 0 27" fill="none" stroke="{b}" stroke-width="1.1" stroke-linecap="round"/>'
    s+=f'<path d="M-9.4 13L9.4 13L7 -14L-7 -14Z" fill="{rampe_(("#1b1416","#7a4d1c","#c98a2b","#e9b64c","#f3cf78"),f)}"/><path d="M-5 13L5 13L3.8 -14L-3.8 -14Z" fill="{rampe_(("#1b1416","#8d5a1f","#e2a63c","#f3cf78","#f9e3a4"),f)}"/>'
    s+=f'<g transform="translate(0 -8) scale({.2+.8*f:.3f})"><path d="M0 {17+1.6*v:.2f}C{4.4+v:.2f} 10 5 4 0 0C-5 4 {-4.4+v:.2f} 10 0 {17+1.6*v:.2f}Z" transform="scale(1 1)" fill="{IV}"/></g>'.replace('scale(1 1)','rotate(0)')
    s=s.replace(f'translate(0 -8)','translate(0 9) scale(1 -1)')
    s+=f'<path d="M-9.4 13L-7 -14M9.4 13L7 -14M0 13V-14" stroke="{n}" stroke-width="1.7"/><path d="M-12 12.4H12L6 19.6H-6Z" fill="{n}"/><path d="M-4 19.6H4L2.4 25H-2.4Z" fill="{n}"/><path d="M-9.4 -13.4H9.4L7 -18.4H-7Z" fill="{n}"/><path d="M-11.4 13.2H11.4" stroke="{b}" stroke-width="1"/>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.4f} {-k:.4f})">{s}</g>'
def halo(c,f):
    """L'air qui s'allume autour de la flamme."""
    if f<=0: return ''
    x,y=c(*LANT); k=c.k(6.); return ''.join(f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r*k:.1f}" ry="{r*k:.1f}" fill="#e2a63c" fill-opacity="{o*f:.3f}"/>' for r,o in ((30,.10),(52,.07),(84,.05)))
def vantail(c,ang):
    """La porte de l'usurière : haute, cintrée, en planches épaisses rouge sombre, deux pentures de fer, une serrure. Gonds à gauche, elle s'ouvre vers l'intérieur."""
    a=math.radians(ang); ca,sa=math.cos(a),math.sin(a); B=2*PL_; q=lambda u,h: c(-PL_+u*ca,h,-u*sa); k=c.k(-B*sa*.5); haut=lambda u: PS+(PH-PS)*math.sqrt(max(0.,1-((u-PL_)/PL_)**2)); r=random.Random(77); n0=rampe_(PIERRE,.0)
    s=F_([q(0,0),q(0,PS)]+[q(PL_-PL_*math.cos(math.pi*i/18),haut(PL_-PL_*math.cos(math.pi*i/18))) for i in range(1,18)]+[q(B,PS),q(B,0)],n0); L=[0,14,31,45,61,77,B]
    for i,(u0,u1) in enumerate(zip(L,L[1:])):                 # les planches : chacune sa teinte, ses veines, ses nœuds
        l=.54-.045*i+.05*math.sin(i*4.7); U=[mix(u0+.5,u1-.5,j/6) for j in range(7)]; s+=F_([q(u0+.5,1)]+[q(u,haut(u)-.6) for u in U]+[q(u1-.5,1)],rampe_(ROUGE,l))+F_([q(u0+.5,1),q(u0+.5,haut(u0+.5)-.6),q(u0+1.8,haut(u0+1.8)-.6),q(u0+1.8,1)],rampe_(ROUGE,l+.16))
        for _ in range(5): u=r.uniform(u0+3,u1-2); h=r.uniform(8,150); e=r.uniform(16,46); w=r.uniform(-.8,.8); s+=F_([q(u,h),q(u+.7,h+e*.5),q(u+w,h+e),q(u-.35,h+e*.5)],rampe_(ROUGE,l-.24))
        if i%2: u,h=(u0+u1)/2,r.uniform(30,140); s+=F_([q(u-1.6,h),q(u,h+4),q(u+1.6,h),q(u,h-4)],rampe_(ROUGE,l-.3))
    for h in (40.,146.):                                      # les pentures
        s+=F_([q(0,h-5),q(0,h+5),q(56,h+3.4),q(66,h+7),q(76,h),q(66,h-7),q(56,h-3.4)],n0)+F_([q(0,h+3.2),q(0,h+5),q(56,h+3.4),q(66,h+7),q(65,h+5),q(56,h+2)],rampe_(PIERRE,.46))
        for u in (7,22,38,54): x,y=q(u,h); s+=E_(x,y,1.7*k*max(.3,ca),1.7*k,rampe_(PIERRE,.5))+E_(x+.5*k*ca,y+.6*k,1.1*k*max(.3,ca),1.1*k,rampe_(PIERRE,.2))
    x0,x1=B-13,B-3; s+=F_([q(x0,84),q(x0,112),q(x0+2,115),q(x1-2,115),q(x1,112),q(x1,84),q(x1-2,81),q(x0+2,81)],n0)+F_([q(x0+1.2,85),q(x0+1.2,111),q(x1-1.2,111),q(x1-1.2,85)],rampe_(PIERRE,.3))
    x,y=q((x0+x1)/2,104); cx=max(.35,ca); s+=f'<ellipse cx="{x:.1f}" cy="{y+4.4*k:.1f}" rx="{4.4*k*cx:.1f}" ry="{5.4*k:.1f}" fill="none" stroke="{n0}" stroke-width="{2.6*k:.1f}"/><ellipse cx="{x:.1f}" cy="{y+4.2*k:.1f}" rx="{4.4*k*cx:.1f}" ry="{5.4*k:.1f}" fill="none" stroke="{rampe_(PIERRE,.72)}" stroke-width="{1.3*k:.1f}"/>'+E_(x,y,2.2*k*cx,2.2*k,rampe_(PIERRE,.8)); x,y=q((x0+x1)/2,89); s+=E_(x,y,1.2*k*cx,1.2*k,n0)+F_([(x-.5*k*cx,y),(x+.5*k*cx,y),(x+.9*k*cx,y+3.6*k),(x-.9*k*cx,y+3.6*k)],n0)
    if ang>1: p0,p1=q(B,PS),q(B,0); e=3.4*k*sa; s+=F_([p0,(p0[0]+e,p0[1]+e*.3),(p1[0]+e,p1[1]),p1],rampe_(ROUGE,.42))      # la tranche
    return s
def bord(ang): a=math.radians(ang); return -PL_+2*PL_*math.cos(a),-2*PL_*math.sin(a)
def trou(c): return poly([c(x,h,0) for x,h in arche()]) if c.D>6 else rect(-400,-400,1500,1800)
def piece(c):
    """Sa pièce : le papier peint à tulipes, éclairé par la lampe qu'on ne voit pas, la plinthe, le plancher rouge."""
    k=c.k(WF); s=TOUT_('rgb(164,122,42)')+F_([c(-420,560,WF),c(-60,560,WF),c(-130,0,WF),c(-420,0,WF)],'rgb(122,88,38)')+F_([c(30,560,WF),c(420,560,WF),c(420,0,WF),c(-20,0,WF)],T(O2))
    for i in range(-20,24):
        for j in range(3,34):
            x,y=c(i*15+(j%2)*7.5,j*14,WF)
            if -30<x<1110 and -30<y<1390: s+=fleur(x,y,.44*k,'rgb(150,110,40)' if i*15+j*2>14 else 'rgb(138,100,38)' if i*15+j*2>-62 else 'rgb(98,69,34)')
    s+=R_(c,-420,420,0,24,WF,T(BB))+L_([c(-420,24,WF),c(420,24,WF)],T(N0),.9*k); pr=min(c.D-12,0.)
    if pr>WF:
        s+=F_([c(-420,0,WF),c(420,0,WF),c(420,0,pr),c(-420,0,pr)],T(N0,0))
        for i in range(-16,16): s+=F_([c(i*26,0,WF),c(i*26+25,0,WF),c(i*26+25,0,pr),c(i*26,0,pr)],T(RB) if i%3 else 'rgb(108,19,31)')
    return s
# ---------------------------------------------- la sonnette, dessinée pour cet épisode
XS,HS=84.,158.
def sonnette(c,bal=0.,tir=0.,ondes=(),l=.6):
    """Une seule pièce : une cloche de bronze pendue à un crochet scellé dans la pierre ; la corde est nouée à son battant. bal : le balancement, en degrés."""
    k=c.k(0); x,y=c(XS,HS,0); n0=rampe_(PIERRE,0.); br=lambda q: rampe_(('#1a1212','#3b2618','#6b451f','#9c6a26','#c98f35','#e6b95a','#f5dc98'),q); fe=rampe_(PIERRE,.34*l+.06)
    C='M0 0C4.6 0 7.4 2.2 8.2 6.2C9 11.6 9.4 16.6 11.4 20.6C12.6 23 14.6 24.6 16 26.4C16.6 27.6 16 28.6 14.8 28.6H-14.8C-16 28.6 -16.6 27.6 -16 26.4C-14.6 24.6 -12.6 23 -11.4 20.6C-9.4 16.6 -9 11.6 -8.2 6.2C-7.4 2.2 -4.6 0 0 0Z'
    s=f'<path d="M12 -30C12 -17 11 -13 2 -12.4C-3.4 -12 -3.6 -6.6 0 -5.6" fill="none" stroke="{n0}" stroke-width="4.6" stroke-linecap="round"/><path d="M11.2 -28C11.2 -17.6 10 -14 1.6 -13.4C-3 -13 -3.6 -8 -1 -6.4" fill="none" stroke="{fe}" stroke-width="1.5" stroke-linecap="round"/>'
    b2=bal*-.45; d=tir*.35
    s+=f'<g transform="translate(0 {-5.6+d:.2f})"><g transform="rotate({b2:.2f})"><path d="M0 8V31" stroke="{n0}" stroke-width="1.8"/><circle cx="0" cy="33" r="3.6" fill="{br(.35*l)}"/><circle cx="-1" cy="32" r="1.3" fill="{br(.75*l)}"/><path d="M0 36.4C{bal*.10:.2f} 52 {-bal*.12:.2f} 70 {bal*.05:.2f} {88+tir:.2f}" fill="none" stroke="{n0}" stroke-width="2.8" stroke-linecap="round"/><path d="M-.3 36.4C{bal*.10-.3:.2f} 52 {-bal*.12-.3:.2f} 70 {bal*.05-.3:.2f} {88+tir:.2f}" fill="none" stroke="{rampe_(ROUGE,.8*l+.2)}" stroke-width="1.7" stroke-linecap="round" stroke-dasharray="2.6 .7"/><g transform="translate({bal*.05:.2f} {88+tir:.2f})"><circle r="3.1" cy="1.6" fill="{rampe_(ROUGE,.7*l+.2)}"/><path d="M-2.2 3.6L-3.6 14L-1.6 12.8L0 15L1.6 12.8L3.6 14L2.2 3.6Z" fill="{rampe_(ROUGE,.55*l+.2)}"/></g></g>'
    s+=f'<g transform="rotate({bal:.2f})"><circle cx="0" cy="-1.6" r="3" fill="none" stroke="{n0}" stroke-width="2.6"/><circle cx="0" cy="-1.6" r="3" fill="none" stroke="{br(.45*l)}" stroke-width="1.2"/><ellipse cx="0" cy="28" rx="14.6" ry="2.6" fill="{n0}"/><path d="{C}" fill="{br(.62*l)}"/><path d="M2.6 .3C5.8 .8 7.6 2.8 8.2 6.2C9 11.6 9.4 16.6 11.4 20.6C12.6 23 14.6 24.6 16 26.4C16.6 27.6 16 28.6 14.8 28.6H6.4C5.4 19 5.6 7 2.6 .3Z" fill="{br(.34*l)}"/><path d="M-4.4 1.6C-6.4 5 -6 14 -9.6 22.4C-7 20.4 -5 12 -4.4 1.6Z" fill="{br(1.05*l)}"/><path d="M-10.4 18.4Q0 21.2 10.4 18.4L11 19.8Q0 22.8 -11 19.8Z" fill="{br(.28*l)}"/><path d="M-15.8 26.6Q0 30 15.8 26.6L15 28.7Q0 31.4 -15 28.7Z" fill="{br(.85*l)}"/></g></g>'
    return f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.4f})">{s}</g>'
def ombre_porte(c,ang,face):
    v=vantail(c,ang); return v if face>.995 else f'<g opacity="{face:.3f}">{v}</g>'
def decor(c,ang,dedans='',ombres=(),cloche=(0.,0.,()),f=1.,t=0.,arches=(),sol=''):
    """Tout le lieu, d'un seul tenant. dedans : ce qui est dans la pièce ; f : la force de la lanterne ; arches : où l'escalier en a."""
    s=''; j=Jour(f,ang,t); face=.38+.62*f
    if c.D>6: s+=escalier(c,j,ang,ombres)+palier(c,j)+halo(c,max(f,.35))+lanterne(c,max(f,.8),t)+sonnette(c,*cloche[:2],l=.25*f+.75*f*f)+sol
    s+=clip(trou(c),piece(c)+dedans+(ombre_porte(c,ang,face) if c.D>6 else '')) if ang>0 or c.D<=6 else ombre_porte(c,0,face)
    if c.D>6: s+=''.join(arcade(c,w,j) for w in sorted(arches))
    return s
