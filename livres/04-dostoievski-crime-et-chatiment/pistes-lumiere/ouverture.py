"""Ouverture, planches 1 à 3, d'après la direction du livre 11 (images fixes). python3 ouverture.py [1 2 3]
Une lumière au fond, elle traverse et se couche au sol jusqu'à nous. La même arche, le même soleil : la fenêtre (1, 2) devient le porche de la prison (3)."""
import sys; NUM=sys.argv[1:] or ['1','2','3']
import planches as PL
from planches import *
from scenes import lui, dome, brume
C1,C2,C3,C4,C5='#f6ead0','#f2b48c','#e4573f','#c8182c','#8a1424'      # une seule couleur, de l'ivoire au presque noir
C6,C7,C8='#571019','#2f0a11','#17070a'
SOL_=(2.25,.62)                                                       # le soleil dans l'arche : hauteur, rayon
def arche(w,h,z,y0=0.,n=14):
    """Plein cintre : demi-largeur w, clef à h, posé à la hauteur y0, à la distance z."""
    a=[c(w*math.cos(q*math.pi/(2*n)),h-w+w*math.sin(q*math.pi/(2*n)),z) for q in range(2*n+1)]; return [c(w,y0,z)]+a+[c(-w,y0,z)]
def anneaux(x,y,k,cs): return ''.join(S([(x+k*r*(1+.014*math.sin(a*2.3+r*9))*math.cos(a*math.pi/12),y+k*r*(1+.014*math.cos(a*1.7+r*7))*math.sin(a*math.pi/12)) for a in range(24)],t) for r,t in cs)
def dehors(z,ville=1):
    """Le couchant sur Pétersbourg, vu par l'arche."""
    k=1100/z; x,y=c(0,SOL_[0],z); s=fond(C5)+anneaux(x,y,k,((2.0,'#a31627'),(1.62,C4),(1.30,'#d8382f'),(1.02,C3),(.80,'#ec8a62')))+el(x,y,k*SOL_[1],k*SOL_[1],C1)
    for a,b,w,h in ((-.98,2.36,.72,.11),(1.0,2.62,.66,.10),(.98,1.80,.6,.07)): s+=brume(x+a*k,c(0,b,z)[1],w*k,h*k,'#7a1020',.75)
    if ville:
        hz=c(0,1.02,z)[1]; R=random.Random(4)
        for i in range(17): xx=x+(-1.28+i*.16)*k; h=R.uniform(.10,.30)*k; s+=D([(xx-.085*k,hz+k),(xx-.085*k,hz-h*.7),(xx,hz-h),(xx+.085*k,hz-h*.7),(xx+.085*k,hz+k)],C5)
        s+=dome(x-.58*k,hz-.02*k,.13*k,C5)+dome(x-.80*k,hz,.07*k,C5)+D([(x+.55*k,hz),(x+.60*k,hz-.72*k),(x+.65*k,hz)],C5)
        s+=D([(x-2*k,hz+.02*k),(x+2*k,hz+.02*k),(x+2*k,hz+2*k),(x-2*k,hz+2*k)],C6)
        for q in range(26): yy=hz+R.uniform(.05,.95)*k; l=R.uniform(.05,.16)*k; xx=x+R.uniform(-.34,.34)*k; s+=S([(xx-l,yy),(xx,yy-.016*k),(xx+l,yy),(xx,yy+.016*k)],R.choice([C1,C2,C3]))
    return s
def eclat(x,z,Zf,R,etroit=1.):
    """Quelle lumière reçoit ce morceau de sol."""
    l=(.80+.13*(Zf-z))*etroit; e=abs(x)/l+R.uniform(-.07,.07)
    return R.choice([C1,C1,C2,'#f7d3b0']) if e<.62 else R.choice([C2,C3,C3,'#ec8a62']) if e<.98 else R.choice([C4,C3,C5]) if e<1.22 else R.choice([C5,C6]) if e<1.5 else R.choice([C7,C8,'#22090e'])
def parquet(Zf):
    """Point de Hongrie : les lames prennent la lumière une à une."""
    R=random.Random(6); s=D([c(-2,0,Zf),c(2,0,Zf),c(2,0,1.2),c(-2,0,1.2)],C8); n=0; z=Zf+.2; g_=.012
    while z>1.0:
        for i in range(12):
            x0=-1.8+i*.3; a,b=(0,.17) if i%2 else (.17,0); P=[(x0+g_,z+a),(x0+.3-g_,z+b),(x0+.3-g_,z+b-.125),(x0+g_,z+a-.125)]
            if min(q for _,q in P)<1.02: continue
            P=[(x,min(q,Zf)) for x,q in P]; s+=D([c(x,0,q) for x,q in P],eclat(x0+.15,z+.05,Zf,R))
        z-=.14
    return s
def paves(Zf):
    """Des pavés ronds, usés, en rangs décalés."""
    R=random.Random(9); s=D([c(-4,0,Zf),c(4,0,Zf),c(4,0,1.1),c(-4,0,1.1)],C8); z=Zf; j=0
    while z>1.25:
        dz=.135+.02*(j%3); z1=z-dz; x=-2.6+(j%2)*.12
        while x<2.6:
            w=R.uniform(.19,.27); P=[(x+.012,z-.012),(x+w-.012,z-.012),(x+w-.012,z1+.012),(x+.012,z1+.012)]
            Q=[]
            for i,(a,b) in enumerate(P): n_=P[(i+1)%4]; Q+=[(mix(a,n_[0],.2),mix(b,n_[1],.2)),(mix(a,n_[0],.8),mix(b,n_[1],.8))]
            s+=S([c(a,0,b) for a,b in Q],eclat(x+w/2,z,Zf,R),n=4); x+=w
        z=z1; j+=1
    return s
def rais(z,o=.075):
    x,y=c(0,SOL_[0],z); return ''.join(D([(x+a-22,y),(x+a+22,y),(b+w,1400),(b-w,1400)],C1,o) for a,b,w in ((-90,-40,120),(-30,380,90),(45,760,100),(100,1130,120)))
def ombre_(x,z,w,w2,op=.9): a,b=c(x-w,0,z),c(x+w,0,z); return D([(a[0],a[1]-3),(b[0],b[1]-3),(540+(x*1.5+w2)*400,1400),(540+(x*1.5-w2)*400,1400)],C8,op)
def fenetre(Zf):
    """La grande fenêtre cintrée de l'usurière, ses rideaux de mousseline, ses géraniums."""
    k=1100/Zf; w,h=1.06,3.12; yb=.34; R=random.Random(3)
    s=D(arche(w+.15,h+.15,Zf,0),C7)+D(arche(w+.07,h+.07,Zf,yb-.08),'#7a2a1c'); d=poly(arche(w,h,Zf,yb)); v=dehors(Zf)
    s+=clip(d,v)
    f=lambda P,l: tr('M'+'L'.join('%.1f %.1f'%c(x,y,Zf) for x,y in P),C8,max(3,l*k))
    s+=f([(0,yb),(0,h)],.036)+f([(-w,h-w),(w,h-w)],.044)+f([(-w,1.18),(w,1.18)],.03)+f([(-.53,yb),(-.53,h-w)],.022)+f([(.53,yb),(.53,h-w)],.022)
    for a in (45,135): s+=f([(0,h-w),(w*math.cos(math.radians(a)),h-w+w*math.sin(math.radians(a)))],.024)
    # la mousseline, retenue de chaque côté : la lumière passe au travers
    r=''
    for g_ in (-1,1):
        P=[(g_*1.12,3.25),(g_*.42,3.25),(g_*.50,2.5),(g_*.74,1.75),(g_*.96,1.25),(g_*.90,.7),(g_*.84,0),(g_*1.20,0)]
        r+=S([(*c(x,y,Zf-.03),*([1] if i in (0,1,6,7) else [])) for i,(x,y) in enumerate(P)],C2,.42)
        for q in range(5): u=q/5; r+=tr('M%.1f %.1fQ%.1f %.1f %.1f %.1f'%(*c(g_*mix(.50,1.08,u),3.2,Zf),*c(g_*mix(.62,1.1,u),1.9,Zf),*c(g_*mix(.95,1.08,u),1.25,Zf)),C1,max(1.4,.012*k),.6)+tr('M%.1f %.1fL%.1f %.1f'%(*c(g_*mix(.95,1.08,u),1.25,Zf),*c(g_*mix(.87,1.16,u),.02,Zf)),C1,max(1.4,.012*k),.45)
        x,y=c(g_*1.01,1.25,Zf); r+=el(x,y,.10*k,.035*k,C4)
    s+=r+D([c(-1.3,3.32,Zf-.1),c(1.3,3.32,Zf-.1),c(1.3,3.24,Zf-.1),c(-1.3,3.24,Zf-.1)],'#7a2a1c')+D([c(-w-.1,yb,Zf-.12),c(w+.1,yb,Zf-.12),c(w+.1,yb-.07,Zf-.12),c(-w-.1,yb-.07,Zf-.12)],'#7a2a1c')
    for px in (-.74,-.40,.42,.76):
        x,y=c(px,yb,Zf-.12); s+=D([(x-.08*k,y-.16*k),(x+.08*k,y-.16*k),(x+.055*k,y),(x-.055*k,y)],C7)
        for q in range(26): a,b=R.uniform(-.15,.15),R.uniform(.15,.44); s+=S([(x+(a-.035)*k,y-b*k),(x+a*k,y-(b+.03)*k),(x+(a+.035)*k,y-b*k),(x+a*k,y-(b-.03)*k)],R.choice([C8,C7,C7,C6]),n=4)
        for q in range(6): s+=el(x+R.uniform(-.12,.12)*k,y-R.uniform(.28,.46)*k,.032*k,.028*k,R.choice([C4,C3]))
    return s
def piece(Zf):
    PL.Zf=Zf; s=fond(C8)+plafond(); s+=D([c(-1.95,0,Zf),c(1.95,0,Zf),c(1.95,3.4,Zf),c(-1.95,3.4,Zf)],C6)
    k=1100/Zf
    for i in range(16):
        for j in range(10): x,y=c(-1.9+i*.25+(j%2)*.125,.2+j*.34,Zf); s+=D([(x,y-.055*k),(x+.03*k,y),(x,y+.055*k),(x-.03*k,y)],C5)
    x,y=c(0,2.0,Zf); s+=halo(x,y,2.5*k,C4,7,.10,1.05)
    return s+fenetre(Zf)+parquet(Zf)+murs()
def hache(): return g('translate(38 0)',hache_())
def hache_():
    """Au premier plan, dans notre main : on est à sa place."""
    M=lambda P: [(x,y,*r) for x,y,*r in P]
    m=S(M([(838,262,1),(880,254,1),(892,560),(934,900),(1004,1420,1),(900,1420,1),(868,900),(842,560)]),NR)
    t=[(912,272,1),(850,292),(792,306),(728,262),(664,226,1),(628,330),(622,436),(640,540),(676,640,1),(738,560),(800,512),(858,506),(914,520,1)]
    s=g('translate(-7 1)',S(t,C3)+S([(838,262,1),(880,254,1),(892,560),(934,900),(1004,1420,1),(900,1420,1),(868,900),(842,560)],C3))+m+S(t,NR)
    s+=S([(664,226,1),(628,330),(622,436),(640,540),(676,640,1),(690,612),(664,530),(654,436),(662,334),(690,248)],C1)+S([(690,248,1),(662,334),(654,436),(664,530),(690,612,1),(712,584),(692,520),(684,436),(690,346),(712,264)],C5)
    return s+tr('M850 560C858 760 880 980 916 1400',C6,5)+tr('M874 640C884 800 900 960 940 1240',C7,5)
def vieille(): return vieille_dos().replace(f'stroke="{RG}" stroke-width="1.7"',f'stroke="{C2}" stroke-width="1.7"')
def pieces(n,cx,cz,rx,rz,graine):
    R=random.Random(graine); L=sorted(((cx+R.gauss(0,rx),cz+R.gauss(0,rz)) for _ in range(n)),key=lambda q:-q[1]); s=''
    for x,z in L:
        if abs(x)<.50+.05*(5-z) or z<1.5 or z>4.7 or abs(x)>1.5: continue
        X,Y=c(x,0,z); r=1100/z*.052; s+=el(X,Y+r*.16,r,r*.38,'#5a3a10')+el(X,Y,r,r*.38,R.choice([OC,OC,IV,OD]))+el(X,Y,r*.62,r*.22,R.choice([OD,'#c99a34']))
    return s
def coffre(x,z,k,sens):
    """Le coffre rouge de l'usurière, ouvert ; l'or a débordé."""
    X,Y=c(x,0,z); R=random.Random(12); s=S([(-150,-96,1),(-158,-190),(-120,-236),(0,-250),(120,-236),(158,-190),(150,-96,1)],C7)+S([(-134,-100,1),(-140,-184),(-106,-220),(0,-232),(106,-220),(140,-184),(134,-100,1)],C8)
    s+=''.join(tr(f'M{q} -100V{-232+abs(q)*.12:.0f}',OD,7) for q in (-84,84))
    for i in range(70):
        a=R.uniform(-1,1); b=R.random()**1.4*(1-a*a); s+=el(a*132,-92-b*74,19,8.5,'#5a3a10')+el(a*132,-96-b*74,19,8.5,R.choice([OC,OC,IV,OD]))+el(a*132,-96-b*74,11,4.6,OD)
    s+=D([(-150,-96),(150,-96),(150,0),(-150,0)],'#6b0f1c')+D([(-150,-96),(150,-96),(150,-82),(-150,-82)],C4)+''.join(bloc(q-9,-96,18,96,OD,a=0) for q in (-104,0,104))+el(0,-52,17,20,OC)+trou(0,-56,5,C8)+tr('M-150 -3H150',C8,6)
    return S([(X-170*k,Y+6),(X,Y-14*k),(X+170*k,Y+6),(X,Y+24*k)],C8,.8)+au(X,Y,k,s)
def p1():
    s=piece(6.6); x,y=c(-.10,0,5.75)
    s+=rais(6.6,.05)+ombre_(-.10,5.75,.15,.34)+au(x,y,1.62,vieille())
    return s+poussiere(80,(200,260,800,1200),C1,5)+hache()
def p2():
    s=piece(5.); s+=pieces(150,-.86,2.75,.26,.55,3)+pieces(110,.98,2.5,.24,.55,8)+coffre(-1.02,3.5,.98,1)
    for x,z,n,q in ((1.24,4.2,9,1),(1.0,3.9,5,1),(1.30,3.4,13,1),(1.04,3.15,7,1),(.92,2.72,3,1),(1.22,2.6,10,1)): X,Y=c(x,0,z); s+=pile(X,Y,1100/z*.105,n,.95,random.Random(n),-1)
    x,y=c(0,0,3.75); s+=rais(5.)+ombre_(0,3.75,.105,.30)+lui(x,y,2.0,C1)
    return s+poussiere(90,(180,200,900,1200),C1,3)
def guerite(g_):
    """Une guérite rayée, vide."""
    x,y=c(g_*1.72,0,4.55); k=1100/4.55; w,h=.27*k,1.02*k; s=S([(x-w*1.5,y+8),(x,y-8),(x+w*1.5,y+8),(x,y+26)],C8,.8)
    corps_=f'M{x-w:.0f} {y:.0f}V{y-h:.0f}H{x+w:.0f}V{y:.0f}Z'; ray=D([(x-w,y),(x-w,y-h),(x+w,y-h),(x+w,y)],'#b98a74')
    for q in range(-3,12): yy=y-h*1.3+q*h*.2; ray+=D([(x-w,yy),(x+w,yy+g_*-w*1.1),(x+w,yy+g_*-w*1.1+h*.1),(x-w,yy+h*.1)],C5 if q%2 else C8)
    s+=clip(corps_,ray+D([(x-g_*w*.2,y),(x-g_*w*.2,y-h),(x+g_*w,y-h),(x+g_*w,y)],C8,.55))
    a=[(x-w*.62,y,1),(x-w*.62,y-h*.62),(x-w*.4,y-h*.80),(x,y-h*.86),(x+w*.4,y-h*.80),(x+w*.62,y-h*.62),(x+w*.62,y,1)]
    s+=S(a,NR)+S([(x-g_*w*.62,y,1),(x-g_*w*.62,y-h*.62,1),(x-g_*w*.40,y-h*.56,1),(x-g_*w*.40,y-4,1)],C5)
    return s+D([(x-w*1.25,y-h),(x,y-h*1.30),(x+w*1.25,y-h)],C8)+tr(f'M{x-g_*w*1.25:.0f} {y-h:.0f}L{x:.0f} {y-h*1.30:.0f}',C3,4)+el(x,y-h*1.33,7,7,OC)
def p3():
    Z=5.; k=1100/Z; R=random.Random(2); s=fond(C7)
    # la façade : de gros blocs, et des rangées de fenêtres à barreaux
    y=c(0,0,Z)[1]; j=0
    while y>-60:
        h=52; x=-60-(j%2)*58
        while x<1140:
            w=R.uniform(100,128); d=math.hypot(x+w/2-540,(y-h/2-400)*.8); b=max(0,min(1,(620-d)/360)); s+=bloc(x+2,y-h+2,w-4,h-4,teinte(R.choice(['#25080e','#200a0f','#2b0a11']),R.choice(['#6d1420','#5c111c']),b),a=0); x+=w
        y-=h; j+=1
    X,Y=c(0,SOL_[0],Z); s+=halo(X,Y,560,C4,6,.075,1.05)
    for yy in (3.0,2.12):
        for xx in ((-2.02,-1.5,1.5,2.02) if yy>2.5 else (-2.02,2.02)):
            x,y=c(xx,yy,Z); w,h=30,86; s+=bloc(x-w-9,y-h-9,2*w+18,h+18,C8,a=0)+bloc(x-w,y-h,2*w,h,OC,a=0)+D([(x-w,y),(x-w,y-h*.45),(x+w,y-h*.75),(x+w,y)],OD,.75)+''.join(tr(f'M{x+q} {y-h}V{y}',C8,7) for q in (-18,0,18))+tr(f'M{x-w} {y-h*.5}H{x+w}',C8,6)+D([(x-w-14,y+9),(x+w+14,y+9),(x+w+14,y+19),(x-w-14,y+19)],C5)
    # le porche : même arche, même soleil que la fenêtre
    w,h=1.06,3.12
    s+=D(arche(w+.30,h+.30,Z,0),C8)
    for q in range(15):
        a,b=(math.pi*(q+e)/15 for e in (.05,.95)); P=[c(r*math.cos(t),h-w+r*math.sin(t),Z) for r,t in ((w+.05,a),(w+.27,a),(w+.27,b),(w+.05,b))]; s+=D(P,teinte(C5,C4,.5) if q==7 else R.choice([C5,'#741322']))
    s+=clip(poly(arche(w,h,Z,0)),dehors(Z,0)+D([(200,c(0,1.0,Z)[1]),(900,c(0,1.0,Z)[1]),(900,1000),(200,1000)],C5)+''.join(D([c(g_*1.06,0,Z),c(g_*1.06,1.5,Z),c(g_*.50,1.12,Z),c(g_*.50,.62,Z)],C6) for g_ in (-1,1))+''.join(D([c(g_*x_,.78+(1.06-x_)*.1,Z),c(g_*x_,1.06+(x_-.5)*.32,Z),c(g_*(x_-.07),1.06+(x_-.57)*.32,Z),c(g_*(x_-.07),.78+(1.06-x_)*.1,Z)],OC) for g_ in (-1,1) for x_ in (.97,.80,.65))+D([c(-1.06,0,Z),c(-.50,.62,Z),c(.50,.62,Z),c(1.06,0,Z)],C3)+D([c(-.52,0,Z),c(-.22,.62,Z),c(.22,.62,Z),c(.52,0,Z)],C1))
    # la grille du cintre, puis les deux battants, grands ouverts vers nous
    f=lambda P,l,t=C8: tr('M'+'L'.join('%.1f %.1f'%q for q in P),t,l)
    s+=f([c(-w,h-w,Z),c(w,h-w,Z)],15)+''.join(f([c(q,h-w,Z),c(q,h-w+math.sqrt(max(0,w*w-q*q)),Z)],10) for q in (-.84,-.63,-.42,-.21,0,.21,.42,.63,.84))
    s+=paves(Z)
    for g_ in (-1,1):
        P=lambda u,y_: c(g_*(1.06+.30*u),y_,Z-.95*u)
        for u in [q/7 for q in range(8)]:
            l=1100/(Z-.95*u)*(.062 if u in (0,1) else .036); a,b=P(u,.05),P(u,2.0); s+=f([a,b],l)+f([(a[0]-g_*l*.36,a[1]),(b[0]-g_*l*.36,b[1])],2.6,C3)+D([(b[0]-l*.9,b[1]),(b[0],b[1]-l*3.2),(b[0]+l*.9,b[1])],C8)
        for y_ in (.16,1.0,1.86): s+=f([P(0,y_),P(1,y_)],13)
        for u in [q/7 for q in range(1,8)]: a=P(u,0); s+=D([(a[0]-4,a[1]),(a[0]+4,a[1]),(a[0]+g_*70+11,a[1]+120),(a[0]+g_*70-11,a[1]+120)],C8,.55)
        s+=guerite(g_)
    x,y=c(0,0,3.75); s+=rais(Z)+ombre_(0,3.75,.105,.30)+lui(x,y,2.0,C1)
    return s+poussiere(80,(180,200,900,1200),C1,3)
if __name__=='__main__':
    for n in NUM: rend(f'ouverture-{n}',globals()['p'+n]())
