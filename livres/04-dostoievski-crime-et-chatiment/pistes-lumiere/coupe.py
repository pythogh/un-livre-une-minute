"""Piste A, « la maison coupée » : nouvelles compositions des plans 1 à 3 (images fixes). python3 coupe.py [1 2 3 | bande]
UN décor, dessiné d'un bloc : l'immeuble de l'usurière en coupe, sa cage d'escalier, la rue, le poste de police. La caméra glisse vers la droite, avec lui."""
import sys; ARG=sys.argv[1:]; sys.argv=['x']
from cage import *
import cage
from melange import hache as HACHE
from raskolnikov import bicorne
from femmes import femme,juge_
_clip0=clip
def clip(d,s): return _clip0(re.search(r'd="([^"]+)"',d)[1] if d[0]=='<' else d,s)
PLEIN='<rect x="-9000" y="-9000" width="20000" height="20000" fill="#ffffff"/>'
def B_(x,y,w,h,t): return F_([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],t)
def lum(x,y,L,base=.05):
    """La lumière d'un point : la somme des lampes (x, y, portée, force)."""
    return min(1.,base+sum(f*math.exp(-(math.hypot(x-a,(y-b))/r)**1.5) for a,b,r,f in L))
OR=('#1a1417','#2a1f1d','#47331f','#6b4c22','#94692c','#b98d2c','#cfa63f','#dcb75a','#e2c47c')
S0_,S1_,S2_=900,1360,1820                                       # les sols : chez elle, l'étage du dessous, la rue
XG,XM,XD=-60,690,1560                                          # le mur de gauche, le mur de la porte, le mur de droite
def planches_(x0,x1,y,L,r,t=OR,ep=26):
    s=B_(x0,y,x1-x0,ep,rampe_(t,.1)); x=x0
    while x<x1: w=min(x1-x,r.uniform(50,120)); s+=B_(x+1,y,w-2,7,rampe_(t,lum(x+w/2,y-20,L)*1.15)); x+=w
    return s
def mur_coupe(x,y0,y1,w,r):
    """L'épaisseur du mur, tranchée : la brique."""
    s=B_(x,y0,w,y1-y0,'#120e11'); y=y0; j=0
    while y<y1:
        for i in range(-1,int(w/26)+1):
            a=max(x+2,x+i*26+(j%2)*13+1); b=min(x+w-2,x+i*26+(j%2)*13+25)
            if b-a>3: s+=B_(a,y+1,b-a,min(11,y1-y-1),rampe_(ROUGE,.12+r.uniform(0,.12)))
        y+=13; j+=1
    return s
def tapisserie(x0,x1,y0,y1,L,base=.05,pas=36):
    """Le papier à tulipes, par bandes ; la lampe est dans les couleurs."""
    s=B_(x0,y0,x1-x0,y1-y0,rampe_(OR,base*.96)); z=''
    for a,b,q,f in L:
        for l in (.12,.24,.36,.5,.64,.78): 
            if base+f>l+.03: u=q*(-math.log(max(1e-6,(l-base)/f)))**(1/1.5); z+=E_(a,b,u,u,rampe_(OR,l))
    if z: s+=clip(rect(x0,y0,x1,y1),z)
    for j in range(int((y1-y0)/pas)+1):
        for i in range(int((x1-x0)/pas)+1):
            x,y=x0+14+i*pas+(j%2)*pas/2,y0+16+j*pas
            if x<x1-8 and y<y1-8: s+=fleur(x,y,.86,rampe_(OR,max(0,lum(x,y,L,base)*.9-.16)))
    return s
def sou_(x,y,r,l=1.): return E_(x+1.5,y+2,r,r*.42,rampe_(OR,.12))+E_(x,y+2.4,r,r*.42,rampe_(OR,.45*l))+E_(x,y,r,r*.42,rampe_(OR,.9*l))+E_(x,y,r*.6,r*.24,rampe_(OR,.66*l))
def pile_(x,y,n,r=15,l=1.): return ''.join(sou_(x+(1.6 if q%3==1 else -1 if q%4==2 else 0),y-q*5.2,r,l) for q in range(n))
def horloge(x,y): return F_([(x-22,y),(x-22,y-50),(x,y-74),(x+22,y-50),(x+22,y)],N0)+E_(x,y-38,15,15,O1)+L_([(x,y-38),(x,y-49)],N0,2.4)+L_([(x,y-38),(x+7,y-34)],N0,2.4)
def chandelier(x,y): return F_([(x-13,y),(x-4,y-7),(x-3,y-46),(x-9,y-50),(x+9,y-50),(x+3,y-46),(x+4,y-7),(x+13,y)],N0)+B_(x-4,y-74,8,24,O1)
def samovar(x,y): return F_([(x-20,y),(x-12,y-10),(x-22,y-26),(x-22,y-58),(x-10,y-68),(x-5,y-82),(x+5,y-82),(x+10,y-68),(x+22,y-58),(x+22,y-26),(x+12,y-10),(x+20,y)],N0)+L_([(x-17,y-30),(x-17,y-54)],O2,2.6)+L_([(x+22,y-32),(x+32,y-32)],N0,5)
def icone(x,y,w,h): return B_(x,y,w,h,N0)+B_(x+4,y+4,w-8,h-8,O2)+p(f'M{x+w*.26} {y+h-5}C{x+w*.2} {y+h*.5} {x+w*.3} {y+h*.24} {x+w*.5} {y+h*.22}C{x+w*.7} {y+h*.24} {x+w*.8} {y+h*.5} {x+w*.74} {y+h-5}Z',RB)+E_(x+w*.5,y+h*.42,w*.12,h*.13,O1)
LA=(262,656)                                                    # sa lampe
def chez(plein=1,R=None):
    """Sa pièce, vue en coupe. plein=1 : elle compte ; 0 : après."""
    r=random.Random(4); L=[(LA[0],LA[1]+20,330,.92)]; y0,y1=500,S0_
    s=tapisserie(XG,XM,y0,y1-34,L)
    s+=B_(XG,y1-34,XM-XG,34,rampe_(PIERRE,.22))+B_(XG,y1-34,XM-XG,4,rampe_(PIERRE,.55))
    # les gages : deux étagères
    for y,xs in ((640,(405,650)),):
        s+=B_(xs[0],y,xs[1]-xs[0],10,N0)+L_([(xs[0],y+.6),(xs[1],y+.6)],O2,2)+''.join(F_([(x,y+10),(x+16,y+10),(x,y+30)],N0) for x in (xs[0]+18,xs[1]-34))
    s+=horloge(440,640)+chandelier(496,640)+samovar(552,640)+chandelier(616,640)+icone(330,545,42,54)
    # l'armoire, à gauche, dans l'ombre
    s+=B_(-60,560,120,340,N1)+B_(-60,552,132,12,N0)+B_(56,564,4,336,rampe_(OR,.5))+B_(-4,590,44,130,N0)+B_(-4,740,44,130,N0)
    return s
def table_(plein):
    y=776; s=B_(104,y,336,13,N0)+B_(104,y,336,3.4,O1)+B_(120,y+13,15,S0_-y-13,N0)+B_(410,y+13,15,S0_-y-13,N0)
    s+=F_([(96,y+3),(448,y+3),(452,y+48),(430,y+41),(404,y+50),(372,y+42),(338,y+51),(300,y+42),(262,y+51),(226,y+42),(186,y+51),(150,y+42),(118,y+50),(92,y+46)],RO)+F_([(96,y+3),(150,y+3),(150,y+42),(118,y+50),(92,y+46)],RB)+B_(96,y+2,352,4,O1)
    x,yl=LA; s+=F_([(x-26,y+2),(x-20,y-6),(x-6,y-10),(x-4,y-56),(x+4,y-56),(x+6,y-10),(x+20,y-6),(x+26,y+2)],N0)+E_(x,y-58,17,12,N0)+F_([(x-9,y-66),(x-9,y-92),(x-5,y-118),(x+5,y-118),(x+9,y-92),(x+9,y-66)],O1)+f'<path d="M{x} {y-104}C{x+8} {y-90} {x+7} {y-74} {x} {y-72}C{x-7} {y-74} {x-8} {y-90} {x} {y-104}Z" fill="{IV}"/>'
    return s+(''.join(pile_(a,y,n) for a,n in ((128,9),(162,14),(196,6),(330,4)))+B_(362,y-34,66,36,N0)+B_(362,y-34,66,4,O2)+''.join(E_(370+i*7.4,y-37-(i%3)*3,6,4,O1 if i%2 else O2) for i in range(8)) if plein else ''.join(pile_(a,y,n) for a,n in ((128,9),(162,14),(196,6),(330,7),(366,11),(400,5))))
def dalle(L,r):
    """Les planchers coupés, les murs, les étages endormis."""
    s=''
    for y in (S0_,S1_): s+=B_(XG,y,XM-XG+30,30,N0)+planches_(XG,XM,y,L if y==S0_ else [],r)+''.join(E_(XG+30+i*62,y+20,8,6,N1) for i in range(13))
    s+=B_(XG,470,XM-XG+30,30,N0)+''.join(E_(XG+30+i*62,488,8,6,N1) for i in range(13))
    return s
def endormis(r):
    """Au-dessus, une mansarde ; au-dessous, des voisins qui dorment. Tout noir, on devine."""
    d=lambda x,y,w,h,q: B_(x,y,w,h,rampe_(PIERRE,q)); s=tapisserie(XG,XM,30,470,[],.075)+tapisserie(XG,XM,930,S1_,[(560,1180,150,.12)],.07)
    s+=d(-60,436,750,34,.09)+d(-60,1326,750,34,.09)
    # la mansarde : malles, corde à linge
    s+=d(60,392,150,78,.13)+d(60,392,150,8,.2)+d(230,350,96,120,.10)+d(238,338,80,14,.15)+tr(f'M300 150Q500 190 {XM} 140',rampe_(PIERRE,.2),3)+''.join(F_([(x,y),(x+58,y+4),(x+54,y+96),(x+6,y+92)],rampe_(PIERRE,.17-.02*i)) for i,(x,y) in enumerate(((360,164),(446,172),(534,166))))
    # les voisins : le lit, le poêle qui rougeoie
    s+=d(40,1262,300,98,.10)+d(30,1200,14,160,.18)+d(336,1236,14,124,.18)+S([(46,1262),(80,1226),(150,1232),(250,1222),(330,1250),(336,1300),(46,1300)],rampe_(ROUGE,.26))+E_(84,1232,32,17,rampe_(PIERRE,.3))+E_(92,1222,17,15,N0)
    s+=d(510,1150,104,210,.06)+d(500,1140,124,14,.16)+d(550,930,24,210,.07)+B_(532,1214,60,40,rampe_(OR,.35))+''.join(B_(540+i*13,1214,5,40,N0) for i in range(4))+B_(532,1214,60,3,rampe_(OR,.7))
    return s
# ------------------------------------------- la cage d'escalier
MX,MY,NMAR=930,S0_,15                                            # la première marche ; quinze marches jusqu'au palier du dessous
GX,HY=(1400-MX)/NMAR,(S1_-S0_)/NMAR
def nez(i): return MX+i*GX,MY+i*HY
def cage_(L,r,demi=1,fen=1):
    x0,x1=XM+30,XD; s=''
    for j in range(int((S2_+30-30)/40)):                        # le mur du fond, en grosses pierres
        y=30+j*40; x=x0-r.uniform(0,70)
        while x<x1:
            w=r.uniform(56,118); a,b=max(x,x0),min(x+w,x1); x+=w
            if b-a>5: s+=B_(a+1.4,y+1.4,b-a-2.8,37.2,rampe_(PIERRE,round(lum((a+b)/2,y+20,L,.10+r.uniform(-.025,.03))*18)/18))
    # la fenêtre de l'escalier, la même à chaque étage ; celle du dessous reste dans la pénombre
    for y,q in ((622,1),(1112,0)):
        x,w,h=850,84,246; d=lambda e: f'M{x-w-e} {y+h}V{y}A{w+e} {w+e} 0 0 1 {x+w+e} {y}V{y+h}Z'; c=(lambda t: t) if q else (lambda t: T(t,1) if t[0]=='#' else t)
        s+=p(d(26),rampe_(PIERRE,.34 if q else .2))+p(d(13),N0)+clip(d(0),B_(x-w,y-w,2*w,h+w,c('#b98d2c' if q else BR))+(E_(x+30,y+4,92,92,O2) if q else '')+(E_(x+30,y+4,92,92,'url(#po)')+E_(x+30,y+4,44,44,IV) if q else '')+''.join(F_([(x-90+i*32,y+h),(x-90+i*32,y+176-(i*37%5)*13),(x-74+i*32,y+158-(i*37%5)*13),(x-57+i*32,y+176-(i*37%5)*13),(x-57+i*32,y+h)],(RB if i%2 else BB) if q else T(AU,1)) for i in range(7)))
        s+=B_(x-3,y-w,6,h+w,N0)+B_(x-w,y+4,2*w,6,N0)+B_(x-w,y+128,2*w,6,N0)+B_(x-w-34,y+h,2*w+68,13,rampe_(PIERRE,.5 if q else .24))
    return s
def marches(L,sup=1):
    s=''; 
    if sup:                                                     # la volée du dessus, qui monte derrière
        P=[]
        for i in range(16): x,y=1400-i*GX,S0_-460+i*0; 
        pts=[(1460,S0_-470)]
    s+=B_(XM+30,S0_,MX-XM-30,30,N0)+B_(XM+30,S0_,MX-XM-30,7,rampe_(PIERRE,lum(830,S0_-30,L)+.1))
    for i in range(NMAR):
        x,y=nez(i); y+=HY; s+=F_([(x,y),(x+GX+.6,y),(x+GX+.6,y+46),(x,y+46-HY)],N0)
        l=lum(x+GX/2,y-20,L); s+=B_(x-3,y,GX+4,5.5,rampe_(ROUGE,min(1,l*1.25+.16)))+B_(x-1.5,y-HY,3.6,HY,rampe_(ROUGE,l*.6+.08))
    x,y=nez(NMAR); s+=B_(x-4,y,XD-x+4,30,N0)+B_(x-4,y,XD-x+4,7,rampe_(PIERRE,lum(1480,y-20,L)+.1))
    for i in range(NMAR):                                       # la volée suivante repart vers la gauche, plus loin
        a,b=1400-i*GX,S1_+i*HY; s+=B_(a-GX,b+HY,GX+1,34,N0)+B_(a-GX,b+HY,GX,4,rampe_(ROUGE,.2))
    return s
def rampe_fer(L,c0=0):
    """Le garde-corps, devant lui : des fuseaux fins et une main courante."""
    P=[(MX-6,S0_-82)]+[(nez(i)[0]+GX*.5,nez(i)[1]+HY-82) for i in range(NMAR)]+[(1400,S1_-82)]; f=rampe_(PIERRE,.02); s=''
    for i in range(NMAR):
        x,y=nez(i); s+=B_(x+GX*.5-1.8,y+HY-82,3.6,82,f)+E_(x+GX*.5,y+HY-44,4,8,f)
    s+=''.join(B_(q-1.8,S0_-82,3.6,82,f)+E_(q,S0_-44,4,8,f) for q in range(MX-160,MX,30)) if c0 else ''
    return s+L_(P,f,10)+L_([(a,b-4) for a,b in P],rampe_(OR,.5),2)+B_(MX-10,S0_-100,11,100,f)+E_(MX-4.5,S0_-106,10,10,f)
def porte_coupe(o):
    """La porte rouge, vue par la tranche quand elle est fermée ; ouverte, elle s'est rabattue contre le mur de la pièce."""
    s=B_(XM,470,30,120,'#120e11'); s=mur_coupe(XM,30,592,30,random.Random(3))+mur_coupe(XM,930,S1_,30,random.Random(5))+B_(XM-6,586,42,10,N0)
    if not o: return s+B_(XM+8,596,15,S0_-596,RB)+B_(XM+8,596,4,S0_-596,RO)+''.join(B_(XM+3,y,25,9,N0) for y in (640,850))+E_(XM+27,752,5,5,O2)+E_(XM+3,752,5,5,O1)+B_(XM,S0_-3,30,5,O1)
    a,b=XM-120,XM; return s+g(f'translate({XM} 0) scale(.55 1) translate({-XM} 0)',F_([(a,600),(b,596),(b,S0_),(a,S0_-8)],N0)+''.join(F_([(a+4+i*19.4,602-i*.5),(a+21+i*19.4,601-i*.5),(a+21+i*19.4,S0_-7+i),(a+4+i*19.4,S0_-9+i)],rampe_(ROUGE,.52+.06*(i%3)+.03*i)) for i in range(6))+''.join(B_(a+6,y,112,9,N0) for y in (648,846))+E_(a+16,752,6,6,O2))
def facade_bord(r):
    s=mur_coupe(XD,-60,S2_,34,r); return s
# ------------------------------------------- la rue, le poste
XP=2440                                                          # l'axe de la porte du poste
def ciel__(x0,x1):
    r=random.Random(21); s=B_(x0,-400,x1-x0,S2_+800,N1); 
    X,Y=3110,1290; s+=E_(X,Y,620,620,'#2a2023')+E_(X,Y,480,480,AU)+E_(X,Y,330,330,'#b98d2c')+E_(X,Y,330,330,'url(#po)')+soleil(X,Y,206)+''.join(S([(x-w/2,y,1),(x-w*.1,y-12),(x+w*.25,y-5),(x+w/2,y,1),(x+w*.1,y+8),(x-w*.25,y+6)],t) for x,y,w,t in ((2120,830,420,BB),(2640,770,360,BB),(2900,1010,260,O2)))
    for x in range(1500,3400,86):                               # les toits, loin derrière
        h=r.uniform(300,470) if x<2700 else r.uniform(190,270); s+=F_([(x,S2_),(x,S2_-h),(x-6,S2_-h),(x+24,S2_-h-38),(x+66,S2_-h-38),(x+96,S2_-h),(x+90,S2_-h),(x+90,S2_)],N0)+B_(x+58,S2_-h-70,14,40,N0)+''.join(B_(x+14+k*22,S2_-h+24+j*52,11,20,O3 if r.random()<.16 else N1) for k in range(3) for j in range(4))
    return s
def poste():
    r=random.Random(8); x0,x1=2040,2750; y0=S2_-770; L=[(XP,S2_-120,330,.5),(XP-160,S2_-330,300,.62)]; s=B_(x0,y0,x1-x0,S2_-y0,N0)
    for j in range(20):
        y=y0+40+j*36.6; x=x0-r.uniform(0,60)
        while x<x1:
            w=r.uniform(58,112); a,b=max(x,x0),min(x+w,x1); x+=w
            if b-a>5: s+=B_(a+1.3,y+1.3,b-a-2.6,34,rampe_(PIERRE,round(lum((a+b)/2,y+18,L,.10+r.uniform(-.02,.03))*18)/18))
    s+=B_(x0-22,y0-10,x1-x0+44,34,N0)+B_(x0-22,y0-10,x1-x0+44,5,BR)+B_(x0-12,y0+24,x1-x0+24,10,rampe_(PIERRE,.22))+F_([(XP-170,y0-8),(XP,y0-88),(XP+170,y0-8)],N0)+L_([(XP-170,y0-10),(XP,y0-90),(XP+170,y0-10)],BR,4)+E_(XP,y0-38,17,17,rampe_(PIERRE,.3))
    for y in (y0+92,):                                          # les fenêtres à barreaux
        for i,x in enumerate((XP-222,XP-74,XP+74,XP+222)): s+=B_(x-42,y-8,84,134,N0)+B_(x-33,y,66,116,O3 if i==3 else rampe_(PIERRE,.16))+(B_(x-33,y,66,46,BR) if i==3 else '')+''.join(B_(x+q-3,y,6,116,N0) for q in (-20,0,20))+B_(x-33,y+54,66,6,N0)+B_(x-50,y+122,100,11,rampe_(PIERRE,.36))
    s+=B_(x0,y0+262,x1-x0,16,N0)+B_(x0,y0+262,x1-x0,4,rampe_(PIERRE,.5))
    # l'enseigne
    s+=B_(XP-128,y0+292,256,62,N0)+B_(XP-122,y0+298,244,50,RB)+LETTRES(XP,y0+338,46)
    # la porte : ouverte, la lumière dedans
    a,b,yt=XP-92,XP+92,S2_-250; arc=lambda e: f'M{a-e} {S2_}V{yt}A{92+e} {92+e} 0 0 1 {b+e} {yt}V{S2_}Z'
    n=11
    s+=p(arc(30),N0)
    for i in range(n): u,v=math.pi*(i+.05)/n,math.pi*(i+.95)/n; q=lambda t,R: (XP-R*math.cos(t),yt-R*math.sin(t)); s+=F_([q(u,95),q(v,95),q(v,122),q(u,122)],rampe_(PIERRE,.5+.1*math.sin(i*5)))
    for sg in (-1,1): s+=''.join(B_(XP+(95 if sg>0 else -122),yt+3+i*42,27,38,rampe_(PIERRE,.52+.07*math.sin(i*4+sg))) for i in range(6))
    s+=clip(p(arc(0),N0),B_(a,yt-100,190,360,IV)+F_([(a,yt-100),(a+60,yt-100),(a+60,S2_-44),(a,S2_)],O1)+B_(a+60,S2_-46,130,46,O2))
    # le battant, rabattu dehors contre le mur
    s+=F_([(b+4,yt-6),(b+96,yt+22),(b+96,S2_+12),(b+4,S2_)],N0)+''.join(F_([(b+9+i*22,yt+1+i*6.6),(b+26+i*22,yt+6+i*6.6),(b+26+i*22,S2_+3+i*2.6),(b+9+i*22,S2_+i*2.6)],rampe_(ROUGE,.62-.09*i)) for i in range(4))+''.join(F_([(b+4,y),(b+90,y+7),(b+90,y+17),(b+4,y+10)],N0) for y in (yt+42,S2_-60))
    # la lanterne
    x,y=XP-160,S2_-330; s+=''.join(f'<ellipse cx="{x}" cy="{y}" rx="{q}" ry="{q}" fill="#e2a63c" fill-opacity="{o}"/>' for q,o in ((54,.13),(94,.08)))+L_([(x,y-60),(x,y-38)],N0,5)+F_([(x-24,y-24),(x,y-44),(x+24,y-24)],N0)+F_([(x-19,y-24),(x+19,y-24),(x+13,y+26),(x-13,y+26)],O1)+F_([(x-8,y-14),(x+8,y-14),(x+6,y+26),(x-6,y+26)],IV)+L_([(x-19,y-24),(x-13,y+26)],N0,4)+L_([(x+19,y-24),(x+13,y+26)],N0,4)+B_(x-17,y+25,34,7,N0)
    return s
def LETTRES(x,y,h):
    """POLICE, découpé au canif."""
    s=''; X=x-95; w=26; e=8; t=IV; R=lambda a,b,c,d: B_(X+a,y-h+b,c,d,t); H=h-8
    for c in 'POLICE':
        if c=='P': s+=R(0,0,e,H)+R(0,0,w,e)+R(w-e,0,e,H*.56)+R(0,H*.56-e,w,e)
        if c=='O': s+=R(0,0,e,H)+R(w-e,0,e,H)+R(0,0,w,e)+R(0,H-e,w,e)
        if c=='L': s+=R(0,0,e,H)+R(0,H-e,w-3,e)
        if c=='I': s+=R(0,0,e,H)
        if c=='C': s+=R(0,0,e,H)+R(0,0,w-2,e)+R(0,H-e,w-2,e)
        if c=='E': s+=R(0,0,e,H)+R(0,0,w-2,e)+R(0,H/2-e/2,w-6,e)+R(0,H-e,w-2,e)
        X+=20+(0 if c!='I' else 0) if c in 'I' else 36
    return s
def pave_rue():
    r=random.Random(15); s=B_(1500,S2_,2000,600,N0); y=S2_+2; j=0
    while y<S2_+420:
        q=(y-S2_)/420; h=17+34*q; x=1500-r.uniform(0,60)
        while x<3000:
            w=r.uniform(50,84)*(.75+q); cx=x+w/2; a=abs(cx-XP+q*60)/(96+q*430); l=(.95-.5*q if a<.82 else .55-.25*q if a<1.12 else .24-.1*q)+r.uniform(-.05,.05); l=max(l*.98 if a<1.12 else 0,.10+.34*math.exp(-abs(cx-XP)/420)*(1-q)+r.uniform(-.03,.03))
            P=PIERRE; l=l*.92; s+=S([(x+3,y+h*.22),(x+w*.16,y+2),(x+w*.84,y+2),(x+w-3,y+h*.22),(x+w-3,y+h*.8),(x+w*.84,y+h-2),(x+w*.16,y+h-2),(x+3,y+h*.8)],rampe_(P,l),n=4); x+=w
        y+=h; j+=1
    return s
def quai():
    """Au bout de la rue, déjà le fleuve du plan 4."""
    r=random.Random(5); s=B_(2790,S2_-150,700,160,RB)+''.join(trait(2790+r.uniform(0,220),S2_-144+i*6,2880+r.uniform(0,240),S2_-144+i*6,3.4,(RO,N0,O2)[i%3],r) for i in range(24)); s+=B_(2790,S2_-104,400,11,N0)+L_([(2790,S2_-104),(3190,S2_-104)],BR,2.4)+''.join(B_(2796+i*24,S2_-98,6,100,N0)+E_(2799+i*24,S2_-54,6,12,N0) for i in range(16))+B_(2790,S2_-8,400,12,N0); return s
def dormeur(x,y,k):
    """Le planton : assis dans sa guérite, le képi sur les yeux, il dort."""
    kep=F_([(-11,-131),(-10.4,-141),(-3,-144),(10,-141.4),(10.6,-131)],J8)+F_([(8,-132.4),(18,-128.4),(17,-126.6),(8,-129.6)],J8)
    return ''
def guerite(x,y):
    s=F_([(x-74,y+6),(x+74,y+6),(x+190,y+40),(x+20,y+40)],N0,.75)+B_(x-66,y-300,132,306,N0)
    s+=clip(rect(x-62,y-296,x+62,y+4),''.join(F_([(x-62,y-296+q*50),(x+62,y-356+q*50),(x+62,y-331+q*50),(x-62,y-271+q*50)],RO if q%2 else O1) for q in range(0,9)))
    s+=F_([(x-80,y-294),(x,y-366),(x+80,y-294)],N0)+L_([(x-80,y-296),(x,y-368)],BR,4)
    return s+p(f'M{x-46} {y+4}V{y-206}A46 46 0 0 1 {x+46} {y-206}V{y+4}Z',N0)+clip(p(f'M{x-42} {y+4}V{y-206}A42 42 0 0 1 {x+42} {y-206}V{y+4}Z',N0),B_(x-50,y-260,100,270,BR)+B_(x-50,y-260,36,270,BB))
def planton(x,y,k):
    """Il dort debout, adossé dans sa guérite ; le menton sur la poitrine, la visière sur les yeux."""
    q=juge_(90,0); kep=g('translate(1.5 7) scale(1.08) translate(0 9)',F_([(-10.6,-131),(-10.6,-144),(-6,-146.5),(8,-144),(9.6,-131)],J8)+F_([(-10.8,-133.4),(9.8,-133.4),(9.8,-130.6),(-10.8,-130.6)],RO)+F_([(8,-131.6),(18.4,-127.6),(17,-125),(8,-128)],J8))
    jb=B_(-7,-34,8,30,J8)+B_(3,-34,8,30,J8)+F_([(-8,0),(-8,-6),(3,-6),(9,0)],J8)+F_([(2,0),(2,-6),(13,-6),(20,0)],J8); return au(x,y,k,jb+g('rotate(-4)',q+kep))
# ------------------------------------------- les trois états
def immeuble(etat):
    r=random.Random(2)
    Lp=[(LA[0],LA[1]+20,330,.92)]
    Lc=[(850,700,230,.26)] if etat==1 else [(760,760,300,.10)]
    s=endormis(r)+chez(etat==1)
    s+=cage_(Lc,random.Random(6),fen=etat==1)
    return s,Lp,Lc
def rai_mur():
    """La lampe éclaire l'escalier par la porte ouverte : les deux bords du pan de lumière partent d'elle."""
    a,b=(LA[0],LA[1]+20); f=lambda y,x: b+(y-b)*(x-a)/(XM-a); d=lambda e: poly([(XM+30,f(596+e,XM+30)),(XD,f(596+e,XD))]+([(XD,b+(S0_-b)*(XD-a)/(MX-a)),(MX,S0_),(XM+30,S0_)] if e else [(XD,S1_),(1400,S1_),(MX,S0_),(XM+30,S0_)]))
    return clip(d(0),cage_([(780,780,900,.36)],random.Random(6),fen=0))+clip(d(34),cage_([(780,790,760,.66)],random.Random(6),fen=0))
def plan_1():
    s,Lp,Lc=immeuble(1); r=random.Random(9); s+=au(520,S0_,1.86,g('',usuriere_(-90,-38)))if 0 else s*0+''
    s+=dalle(Lp,r)
    s+=au(326,S0_,1.86,usuriere_(-90,34))+table_(1)
    s+=marches(Lc)+porte_coupe(0)
    # la lumière qui passe sous la porte
    s+=F_([(XM+30,S0_-3),(XM+30,S0_+6),(XM+190,S0_+6)],O1)
    s+=au(826,S0_,1.9,g('translate(14 -52) rotate(10) scale(1.12 -1.12)',HACHE())+homme(-90,4))
    return s+rampe_fer(Lc)
def reflet_or(P,r,l=1.): return ''.join(sou_(x,y,r.uniform(9,13),l) for x,y in P)
def plan_2():
    s,Lp,Lc=immeuble(2); r=random.Random(9)
    s+=rai_mur()
    # son ombre sur le mur, coiffée du bicorne
    s+=clip(rect(XM+30,30,XD,S1_),g('',re.sub('#[0-9a-f]{6}','#1b1216',au(1335,1330,3.9,homme(118,2)+g('translate(1.2 -1)',re.sub('<path[^>]*stroke=[^>]*/>','',bicorne(k=.076))))),.84))
    s+=dalle(Lp,r)+table_(0)+marches(Lc)+porte_coupe(1)
    # l'or : le coffre renversé dans l'embrasure, les pièces jusque dans l'escalier
    s+=g(f'translate(640 {S0_}) rotate(0)',F_([(-70,0),(-70,-66),(44,-66),(44,0)],N0)+B_(-70,-66,114,5,O2)+B_(-46,-66,10,66,BR)+B_(12,-66,10,66,BR))
    P=[(x_,S0_-2-max(0,58-abs(x_-700)*.8)*r.random()) for x_ in [r.gauss(715,46) for _ in range(95)] if 650<x_<MX-6]; P.sort(key=lambda q: q[1]); s+=reflet_or(P,r)
    for i in range(NMAR):
        a,b=nez(i); n=max(0,5-i//2)
        for _ in range(n): s+=sou_(a+r.uniform(4,GX-4),b+HY-3-r.uniform(0,9),r.uniform(8,12),1-.03*i)
    # son foulard, sur le palier
    s+=F_([(842,S0_-4),(856,S0_-22),(884,S0_-14),(912,S0_-26),(922,S0_-8),(944,S0_+22),(926,S0_+26),(914,S0_+2),(870,S0_+1)],RO)+F_([(884,S0_-14),(912,S0_-26),(922,S0_-8),(900,S0_-2)],RB)
    a,b=nez(7); s+=au(a+12,b+HY+3,1.9,homme(90,4,cycle=.10,m=.55))
    return s+rampe_fer(Lc)+facade_bord(random.Random(7))
def plan_3():
    s=ciel__(1500,3300)+quai()+poste()+pave_rue()+guerite(2150,S2_+16)+planton(2144,S2_+14,1.55)
    x,y=2330,S2_+58; s+=F_([(x-10,y),(x+14,y+3),(x-250,y+62),(x-330,y+50)],N0,.6)+au(x,y,1.95,homme(90,4,cycle=.10,m=.8))
    return s
CADRE={1:(-4,170,1.08),2:(548,390,1.2),3:(1884,700,1.)}
def vue(n,s): x,y,k=CADRE[n]; return g(f'scale({k}) translate({-x} {-y})',s)
if __name__=='__main__':
    for n in map(int,ARG or (1,2,3)): rend_nuit(f'coupe-{n}',TOUT_(N0)+vue(n,globals()[f'plan_{n}']()),PLEIN,PLEIN)
