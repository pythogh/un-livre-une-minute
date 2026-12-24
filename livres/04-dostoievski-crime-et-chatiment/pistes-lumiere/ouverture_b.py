"""Ouverture, planches 1 à 3, autre composition (images fixes). python3 ouverture_b.py [1 2 3]
Trois points de vue, un seul rond de lumière à la même place : la lampe derrière le rideau (1), le soleil sur la Neva (2), le haut de la cage d'escalier (3)."""
import sys; NUM=sys.argv[1:] or ['1','2','3']
from ouverture import *
from scene import membre
from marche import squelette
DX,DY,DR=540,430,196                                      # le rond de lumière
def ellipse_(x,y,r,cs): return ''.join(el(x,y,round(DR*a,1),round(DR*a,1),t) for a,t in cs)
# ------------------------------------------------------------ 1 : de l'autre côté de la rue, une seule fenêtre allumée
def lui_frappe(t):
    """De profil, tourné vers la gauche, la hache levée à deux mains. Sol entre les pieds, 138 de haut."""
    s=g('scale(-1 1)',figure(.29,pose=1,face=0,c=t))
    s+=membre([(2,-104),(-16,-122),(-14,-147)],(7.2,5.6,4),t)+membre([(-2,-104),(-27,-116),(-21,-139)],(7.2,5.6,4),t)
    # le tranchant regarde du côté où elle va tomber
    return s+g('translate(-22 -138) rotate(40)',tr('M0 4V-60',t,4.6)+S([(5,-62,1),(5,-46,1),(-5,-46,1),(-13,-41),(-24,-35,1),(-28,-52),(-26,-72,1),(-14,-64),(-5,-62,1)],t))
def elle_penchee(t):
    """L'usurière, de profil, penchée sur le paquet qu'elle essaie d'ouvrir."""
    s=S([(-13,-66,1),(-20,-30),(-25,0,1),(27,0,1),(24,-32),(17,-70,1)],t)+S([(-15,-60,1),(-21,-84),(-20,-99),(-8,-108),(8,-104),(20,-88),(25,-58,1),(4,-50)],t)
    s+=S([(-14,-98),(-21,-103),(-27,-108,1),(-25,-112),(-26,-119),(-18,-127),(-7,-126),(-2,-117),(-4,-106)],t)+el(-2,-124,6,5.6,t)
    return s+membre([(-10,-92),(-20,-74),(-33,-75)],(6,4.6,3),t)+D([(-45,-80),(-28,-80),(-28,-69),(-45,-69)],t)+tr('M-36.5 -80V-69',t,2)
def p1():
    s=fond('#1d080c'); R=random.Random(3); x0,x1,y0,y1=236,844,150,1010
    for j in range(27):                                        # la façade : peu de briques, et seulement près de la lumière
        for i in range(10):
            x=-60+i*124+(j%2)*62; y=j*52; d=math.hypot(max(x0-x-60,0,x+60-x1),max(y0-y-26,0,y+26-y1)); 
            if R.random()<.85*math.exp(-d/150): s+=bloc(x+3,y+3,118,46,teinte('#1d080c','#7a1422',.75*math.exp(-d/120)),a=0)
    s+=halo(540,580,760,C4,6,.07,1.1)
    # le chambranle, le rideau, les deux ombres
    s+=bloc(x0-52,y0-44,x1-x0+104,y1-y0+44,C5,a=0)+bloc(x0-52,y0-44,16,y1-y0+44,C4,a=0)+D([(x0-84,y0-44),(x0-64,y0-86),(x1+64,y0-86),(x1+84,y0-44)],C5)+tr(f'M{x0-84} {y0-42}H{x1+84}',C3,5)+bloc(x0-18,y0-16,x1-x0+36,y1-y0+16,C8,a=0)
    v=fond('#ec8a62')+ellipse_(DX,DY,DR,((3.1,'#f0a079'),(2.4,'#f3b48f'),(1.8,'#f5c8a4'),(1.35,'#f6dabb'),(1.0,C1)))
    for q in range(13): x=x0+18+q*48; v+=S([(x,y0-20,1),(x+15,y0-20,1),(x+21+4*(-1)**q,600),(x+17,y1+10,1),(x-3,y1+10,1),(x+5+4*(-1)**q,560)],C3,.13)
    t='#3a0b14'; v+=au(424,1056,3.75,elle_penchee(t))+au(668,1062,4.22,lui_frappe(t))
    s+=clip(poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)]),v)
    s+=tr(f'M540 {y0}V{y1}M{x0} 322H{x1}',C8,17)+tr(f'M{x0} {y0}H{x1}V{y1}H{x0}Z',C8,18)
    # l'appui, un géranium, et les toits noirs d'en face, d'où l'on regarde
    s+=D([(x0-96,y1),(x1+96,y1),(x1+120,y1+44),(x0-120,y1+44)],C3)+D([(x0,y1),(x1,y1),(x1+16,y1+44),(x0-16,y1+44)],C2)+D([(x0-120,y1+44),(x1+120,y1+44),(x1+120,y1+68),(x0-120,y1+68)],C6)
    s+=D([(236,y1+68),(844,y1+68),(980,1400),(100,1400)],C4,.16)
    s+=S([(-20,1250,1),(230,1186),(470,1250,1),(470,1420,1),(-20,1420,1)],NR)+D([(-20,1264),(1100,1196),(1100,1400),(-20,1400)],NR)+tr('M400 1239L1100 1196',C4,5)
    for x,w,h in ((820,92,150),(948,64,104)): y=1262-x*.06; s+=bloc(x,y-h,w,h+40,NR,a=0)+bloc(x-9,y-h-16,w+18,20,NR,a=0)+tr(f'M{x-9} {y-h-14}H{x+w+9}',C3,5)+tr(f'M{x} {y-h+4}V{y-8}',C4,4)
    return s
# ------------------------------------------------------------ 2 : la digue, l'or qu'il laisse derrière lui
def voie(y):
    u=(y-760)/600; return 540-172*math.sin(u*math.pi*1.12)*u**.55, 9+252*max(0,u)**1.15
def p2():
    R=random.Random(5); s=fond(C5)+ellipse_(DX,DY,DR,((4.4,'#97192a'),(3.5,'#ab1a2b'),(2.75,C4),(2.1,'#d8382f'),(1.6,C3),(1.25,'#ec8a62'),(1.0,C1)))
    s+=brume(170,300,430,46,'#7a1020',.8)+brume(930,210,460,50,'#7a1020',.8)+brume(900,560,340,34,'#8a1424',.8)
    hz=760; v='#6a1220'
    for i in range(20):
        x=-10+i*58
        if 330<x<750: h=R.uniform(16,40)
        else: h=R.uniform(44,104)
        s+=D([(x-31,hz+4),(x-31,hz-h*.7),(x,hz-h),(x+31,hz-h*.7),(x+31,hz+4)],v)
    s+=dome(196,hz-40,58,v)+dome(120,hz-30,24,v)+dome(272,hz-30,24,v)+D([(866,hz),(880,hz-250),(894,hz)],v)
    s+=D([(-20,hz),(1100,hz),(1100,1400),(-20,1400)],'#3a0b14')
    for q in range(74):                                         # l'eau : des lames de lumière, serrées sous le soleil, rares au bord
        y=hz+6+600*R.random()**1.7; u=(y-hz)/600; x=540+R.gauss(0,1)*(120+330*u); l=R.uniform(26,70)*(.5+1.3*u); e=abs(x-540)/(120+330*u); h=2.4+6*u
        s+=S([(x-l,y),(x-l*.2,y-h),(x+l,y),(x+l*.2,y+h)],C2 if e<.5 else C3 if e<1 else C5)
    # la digue de pierre
    ys=[760+600*(q/60)**1.5 for q in range(70)]; L=[(voie(y)[0]-voie(y)[1],y) for y in ys]; Q=[(voie(y)[0]+voie(y)[1],y) for y in ys]
    s+=D([(x-3-8*(y-760)/100,y+26*(y-740)/600) for x,y in L]+[(x+3+8*(y-760)/100,y+26*(y-740)/600) for x,y in Q[::-1]],NR)+D(L+Q[::-1],C8)
    y=764.; j=0
    while y<1380:
        h=5+62*((y-760)/600)**1.05; n=4; (a,wa),(b,wb)=voie(y+1.2),voie(y+h-1.2-3*(y-760)/600)
        for i in range(n):
            f0,f1=-1+2*i/n,-1+2*(i+1)/n; o=(.18 if j%2 else -.18)/2
            f0=max(-1,f0+o) if i else -1; f1=min(1,f1+o) if i<n-1 else 1; m=abs((f0+f1)/2)+R.uniform(-.14,.14); e=.013
            s+=D([(a+(f0+e)*wa,y+1.2),(a+(f1-e)*wa,y+1.2),(b+(f1-e)*wb,y+h-1.2-3*(y-760)/600),(b+(f0+e)*wb,y+h-1.2-3*(y-760)/600)],R.choice([C1,C1,C2]) if m<.42 else R.choice([C2,'#ec8a62',C3]) if m<.72 else R.choice([C3,C4,C4]))
        y+=h; j+=1
    # son ombre suit la digue ; l'or est tombé derrière lui
    yp=905; xp,wp=voie(yp); s+=D([(voie(yy)[0]-(18+44*(yy-yp)/300),yy) for yy in range(yp-2,1410,10)]+[(voie(yy)[0]+(18+44*(yy-yp)/300),yy) for yy in range(1400,yp-3,-10)],C8,.88)
    s+=lui(xp,yp,1.72,C1)
    P=[]
    for q in range(34): yy=950+400*(q/33)**1.0; x,w=voie(yy); P.append((yy,x+R.uniform(.10,.80)*w*(1 if q%3 else -1)))
    for yy,x in sorted(P):
        r=6+22*(yy-900)/450; s+=el(x+2,yy+r*.30,r*1.02,r*.42,'#3a1a0c')+el(x,yy+r*.12,r,r*.42,OD)+el(x,yy,r,r*.42,OC)+el(x,yy,r*.66,r*.26,OD)+el(x,yy+1,r*.58,r*.22,OC)
    return s
# ------------------------------------------------------------ 3 : la cage d'escalier, vue d'en bas ; il monte seul
def p3():
    s=fond(NR); q_=.62; NT=4; M=40                                # q_ : ce que perd le rayon à chaque tour
    Rr=lambda a: 1010*q_**(a/(2*math.pi)); P=lambda a,k: (DX+Rr(a)*k*math.cos(a+PH),DY+Rr(a)*k*math.sin(a+PH)); PH=math.pi*.5
    T=['#1d080c','#2f0a11','#571019','#8a1424','#c8182c','#e4573f','#ec8a62','#f2b48c']
    def ton(v): v=max(0,min(len(T)-1.001,v)); i=int(v); return teinte(T[i],T[i+1],v-i)
    lim=lambda a: Rr(a)*1.03>DR*.9
    # au bout, la verrière : le rond de lumière
    s+=ellipse_(DX,DY,DR,((1.9,C3),(1.5,'#ec8a62'),(1.2,C2)))
    A=[-2*math.pi*.5+i*2*math.pi/M for i in range(M*(NT+1))]
    da=2*math.pi/M
    # le dessous des marches, marche par marche, puis le mur du fond
    for i,a in enumerate(A):
        if not lim(a): continue
        d=(a/(2*math.pi)+.5); l=1.0+d*1.75
        s+=D([P(a,1.03),P(a+da,1.03),P(a+da,.80),P(a,.80)],ton(l+(.42 if i%2 else 0)))
        s+=D([P(a,.80),P(a+da,.80),P(a+da,.60),P(a,.60)],ton(l-.9+1.5*math.exp(-((a-.1)/.42)**2)))
    # lui, sur la volée du bas, derrière la rampe
    a0=2*math.pi*.02; X,Y=P(a0,.86); H_=1.95
    lum=D([P(a0-.17,.80),P(a0+.15,.80),(DX+70,DY+DR),(DX-70,DY+DR)],C1,.14)
    s+=lum+lui(X,Y,H_,C1)
    for i,a in enumerate(A):                                    # la volée passe devant ses pieds
        if abs(a-a0)<.5: s+=D([P(a,1.03),P(a+da,1.03),P(a+da,.80),P(a,.80)],ton(1.0+(a/(2*math.pi)+.5)*1.75+(.42 if i%2 else 0)))
    # la rampe : barreaux et main courante, qui tournent d'un seul trait jusqu'en haut
    for i in range(M*(NT+1)*2):
        a=A[0]+i*da/2
        if not lim(a): continue
        k=Rr(a)/1010; s+=tr('M%.1f %.1fL%.1f %.1f'%(*P(a,.81),*P(a,.695)),NR,max(2,11*k))
    fin=[a for a in np.arange(A[0],A[-1],.03) if lim(a)]
    for k0,w,t in ((.805,20,NR),(.69,30,NR),(.678,8,C3)):
        for a,b in zip(fin,fin[1:]): s+=tr('M%.1f %.1fL%.1f %.1f'%(*P(a,k0),*P(b,k0)),t,max(2.4,w*Rr(a)/1010))
    s+=el(DX,DY,DR,DR,C1)+''.join(tr(f'M{DX} {DY}L{DX+DR*math.cos(b):.1f} {DY+DR*math.sin(b):.1f}',C5,5) for b in [k*math.pi/4+.39 for k in range(8)])+el(DX,DY,DR*.30,DR*.30,'none',C5,5)+el(DX,DY,DR,DR,'none',C6,11)
    for a,b,w,o in ((-250,60,130,.05),(40,640,130,.06),(120,1120,140,.05)): s+=D([(DX+a*.3-30,DY+60),(DX+a*.3+40,DY+60),(b+w,1400),(b-w,1400)],C1,o)
    return s
if __name__=='__main__':
    for n in NUM: rend(f'ouverture-{n}b',globals()['p'+n]())
