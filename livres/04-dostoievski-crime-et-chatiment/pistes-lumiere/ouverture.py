"""Crime et Châtiment, l'ouverture animée (plans 1 à 4), d'après melange.py, calée sur la voix.
    python3 ouverture.py planche [pas] [debut fin]     une planche contact, en petit      python3 ouverture.py rendre [debut fin]     les images, 15 par seconde
Un seul mouvement : la caméra recule, d'un objet à l'autre, sans jamais s'arrêter net.
1 → 2 : la scène de l'escalier se reflétait dans la montre du coffre (dans le livre, il met en gage la montre de son père).
2 → 3 : la chambre était derrière une fenêtre à barreaux de la prison.   3 → 4 : la prison prend sa place dans la ville ; le ciel, le soleil et l'eau n'ont pas bougé."""
import sys; ARG=sys.argv[1:]; sys.argv=['x']
import functools
import raskolnikov; raskolnikov.MARCHE=raskolnikov.pas_naturel
import melange as M
from melange import *
from raskolnikov import Corps, Vue, chemin, silhouette, NOIR
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))      # un autre livre a aussi un suite.py
from suite import *
from femmes import usuriere_
from shapely.geometry import MultiPoint
from shapely.ops import unary_union
FIN_=11.1; SO=Path(B)/'out/crime-ouverture'; NN='#000000'
M.PERSO=0
AX,AY=600.,684.                                                # le point de fuite : tout s'éloigne vers lui, du début à la fin
F_=400.; YH=762.; LF=200.; ZR=.62; SF=.13                      # focale, horizon, distance chambre-fenêtre, échelle de la chambre au passage des barreaux, échelle finale de la prison
Z0=F_*ZR*LF/F_*29/868; Z1=LF+F_/SF                             # la caméra part de la montre et finit au-dessus du fleuve
def _trajet(depart=.3,fin=11.0,tau=4.6):
    """Un seul élan : départ doux, puis la vitesse ne fait que diminuer, jusqu'au bout. Aucun arrêt, aucune reprise."""
    u=np.linspace(0,12,2401); w=np.clip((u-depart)/.8,0,1); v=w*w*(3-2*w)*np.exp(-(u-depart)/tau); q=np.clip((fin-u)/4.,0,1); v*=q*q*(3-2*q); x=np.r_[0,np.cumsum((v[1:]+v[:-1])/2)]; return u,x/x[-1]*math.log(Z1/Z0)
_TU,_TX=_trajet()
def distance(t): return Z0*math.exp(float(np.interp(t,_TU,_TX)))
def axe(z,x,y): k=Z0/z; return AX+(x-AX)*k,AY+(y-AY)*k          # un point de l'axe : à l'image au départ en (x, y), il glisse tout droit vers le point de fuite
def pose(x,y,k,x0,y0,s): return g(f'translate({x:.3f} {y:.3f}) scale({k:.5f}) translate({-x0:.3f} {-y0:.3f})',s)
def rond_(x,y,r): return f'M{x-r} {y}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0Z'
TOUT=lambda c_: p('M-3000 -3000H5000V5000H-3000Z',c_)
# ---------------------------------------------- 1 : l'escalier. Il monte vers elle, doucement ; elle ouvre
import cage
C1=cage.Cam(0.,202.,430.,540.,206.,840.); X1=-21.                # la caméra du plan 1, dans le décor de l'usurière ; il monte sur la gauche du tapis
def marche_(n):
    """La marche n en partant du bas de l'image : (x, y du giron, échelle), lus sur le vrai escalier."""
    i=3-n; w=cage.LP+cage.GI*(i+.5) if i>=0 else cage.LP-cage.GI*(-i-.5); x,y=C1(X1,-cage.HM*(i+1) if i>=0 else 0.,w); return x,y,1.246*C1.k(w)
PAS=.66                                                        # secondes par marche
def monte(t):
    """Un pied reste posé sur sa marche, l'autre en passe deux ; le bassin monte quand la jambe d'appui se tend."""
    q=t/PAS+.35; n=math.floor(q); f=q-n; e=f*f*(3-2*f); b=n-1+mix(f,e,.55); a=math.floor(b); w=b-a
    P0,P1=marche_(a),marche_(a+1); X,Y,k=[mix(c_,d,w) for c_,d in zip(P0,P1)]; pieds={}; sg=1 if n%2 else -1
    v=max(0,min(1,(f-.08)/.80)); v=v*v*(3-2*v)
    for g_,niveau,leve in ((sg,n,0),(-sg,n-1+2*v,9*math.sin(math.pi*v))):
        a_=math.floor(niveau); z=niveau-a_; y=mix(marche_(a_)[1],marche_(a_+1)[1],z); h=4+(Y-y)/k+leve; fa=(niveau-b)*15; dx,dy=fa,h-55; r=min(math.hypot(dx,dy),53.8); c_=math.sqrt(27**2-(r/2)**2)
        pieds[g_]=((dx/2-dy/r*c_,4.6,55+dy/2+dx/r*c_),(fa,4.6,h),-14*math.sin(math.pi*v)*(leve>0))
    G=Corps('debout',None,torse=2.2*sg*math.sin(math.pi*f),pieds=pieds,tete=5)
    return au(X+1.5*sg*math.sin(math.pi*f)*k,Y,k,p(chemin(silhouette(G,Vue(0,6))),J8)+M.martingale())
def plan1(t,n):
    """Elle ouvre sa porte : les gonds à gauche, elle pousse vers l'intérieur et se tient devant l'ouverture. Il monte derrière elle."""
    if n: return TOUT(BL)
    o=sort(-.25,1.25,t); wl=cage.LP+cage.GI*(3.9-t/PAS); x,y=C1(17+3*o,0.,18.); k=1.18*C1.k(18.)
    return cage.decor(C1,mix(24,74,o),ombres=((5.,33.,18.),(X1-17,X1+17,wl)))+g(f'translate({x:.1f} {y:.1f}) scale({k:.4f})',usuriere_(0))+monte(t)
# ---------------------------------------------- 2 : la chambre ; la montre du coffre garde le reflet de l'escalier
WX,WY,WR=387.2,1030.3,29.; S0=868/29
def montre(t,n):
    """Dans le verre : le plan 1, qui remplissait l'image, à sa place exacte."""
    d=rond_(WX,WY,WR); dans=pose(WX,WY,1/S0,540,680,(TOUT(J8) if n==0 else TOUT(NN))+plan1(min(t,4.),n))
    if n: return p(rond_(WX,WY,WR),NN)+clip(d,dans)
    return el(WX+4,WY+6,37,37,J8,op=.5)+el(WX,WY,36.5,36.5,J4)+tr(rond_(WX,WY,34.6),J2,1.5)+tr(rond_(WX,WY,32.2),J5,1)+''.join(tr(f'M{WX+33.2*math.cos(a):.2f} {WY+33.2*math.sin(a):.2f}L{WX+35.8*math.cos(a):.2f} {WY+35.8*math.sin(a):.2f}',J5,.7) for a in [i*math.pi/30 for i in range(60)])+el(WX,WY,30,30,J8)+clip(d,dans)+tr(f'M{WX-24.5} {WY-9}A26 26 0 0 1 {WX-9} {WY-24.5}',J5,.8,.6)+tr(rond_(WX,WY,29.3),J8,1.1)
@functools.lru_cache(None)
def chambre():
    """La planche 2, avec un peu de plancher au-delà du cadre."""
    R=random.Random(5); s=TOUT(J8)
    for i in range(-9,28):                                     # le même plancher, plus loin que le cadre : les lames du cône de lumière, puis l'ombre
        x=-20+i*70; y=1290+R.uniform(0,90); k=0
        while y<2700:
            h=R.uniform(260,520); e=abs(x+35-560)/(y+h/2+190); t=R.choice((J4,J4,J5)) if e<.36 else R.choice((J6,J7,J7)); s+=bloc(x+2,y,66,h-4,t,a=0)+''.join(tr(f'M{x+R.uniform(12,56):.0f} {y+R.uniform(10,h-90):.0f}v{R.uniform(30,80):.0f}',J8,2.4) for _ in range(3)); y+=h
        s+=(bloc(x+2,-20,66,1420,J7,a=0) if not 0<=i<16 else '')+tr(f'M{x} -20V2700',J8,4)
    return s+M.p2()
def plan2(t,n):
    """Vue du plafond, sans déformation : le pied posé reste sur la même lame."""
    if n: return TOUT(NN)+LUM[2][n-1]+(Z((70,1390),(1050,1390),(1740,2700),(-620,2700)) if n==2 else '')+montre(t,n)
    y=560-(t-1.75)*.86*82*3.7; s=chambre()+montre(t,0)
    if y>-420:
        a=dict(yaw=0,haut=90,cycle=((t-1.75)*.86)%1,m=1.); q=au(552,y,3.7,ombre(vers=(0,-1),long=.82,op=.66,**a)+homme(lum=J0,vers=(.5,-1.6),**a)); s+=q
    return s
# ---------------------------------------------- 3 et 4 : la prison, en vraie perspective ; la ville derrière ne bouge pas
FX,FY=560.,310.; U=1.371                                        # la fenêtre de la chambre, juste au-dessus de la porte ; un homme en unités du mur
PENTE=(YH-AY)/F_
def camera(t):
    """(échelle du mur, x de la porte, hauteur de l'œil), sur la même droite que tout le reste."""
    z=distance(t)-LF; return F_/z,AX,930-FY-PENTE*z
DZ=0.; ZC=F_/SF+DZ; CX=(540-AX)/SF                             # la prison, ses voisines, la coupole et les toits : un seul ensemble, qui recule d'une pièce
OEIL1=930-FY-PENTE*F_/SF
def ville_(cam):
    """(échelle, x, y) de la ville du plan 4, vue de cette caméra ; à la fin : 1 et sa place exacte."""
    s,xd,H_=cam; z=F_/s+DZ; e=ZC/z; oeil=(540-xd)/s; return e,540+(CX-oeil)*F_/z,YH+H_*F_/z
def ville4_(cam,q): e,x,y=ville_(cam); return pose(x,y,e,540,YH+OEIL1*F_/ZC,q)
def sol_(cam,x,d,h=0):
    """Un point du sol : x en unités du mur, d devant lui, h au-dessus du sol."""
    s,xd,H_=cam; z=F_/s-d; return xd+(x-560)*F_/z,YH+(H_-h)*F_/z
def ferme(cam,P,c_): return D([sol_(cam,*q) for q in P],c_)
def pave_(cam,a,b,d0,d1,c_):
    """Un pavé rond, comme sur la planche 3 et dans la rue de l'usurière."""
    w,h=b-a,d1-d0; q=lambda u,v: sol_(cam,a+w*u,d0+h*v)
    return S([q(0,.25),q(.13,.02),q(.87,.02),q(1,.25),q(1,.76),q(.87,.98),q(.13,.98),q(0,.76)],c_)
@functools.lru_cache(None)
def dalles():
    R=random.Random(12); o=[]; d=2.; j=0
    while d<478:
        h=34; x=-250-(j%2)*36
        while x<1480:
            w=R.uniform(58,84); e=abs(x+w/2-560)/(98+d*.42); q=d/480
            t=R.choice([[J0,J0,J1],[J1,J1,J0],[J1,J2,J2],[J2,J2,J3]][min(3,int(q*4))]) if e<.85 else R.choice([J3,J4,J2] if q<.4 else [J4,J5,J4]) if e<1.2 else R.choice([J6,J6,J5]) if e<1.6 else R.choice([J7,'#1a1206',J7])
            o.append((max(x,-250)+2,min(x+w,1480)-2,d+1.6,d+h-1.6,t)); x+=w
        d+=h; j+=1
    return o
GA,DR=-4800,4700                                               # le quai va d'un bord à l'autre de l'image, à toutes les échelles
@functools.lru_cache(None)
def voisines():
    """Les maisons collées à la prison, à gauche et à droite : (dessin, silhouette, fenêtres allumées)."""
    R=random.Random(44); s=''; noir=''; lum=''
    def maison(x,w,h):
        nonlocal s,noir,lum
        y=934-h; k=R.randrange(4); t=R.choice((J8,J8,J7)); o=R.uniform(34,84)
        toit={0:[(x-6,y),(x+w*.5,y-o-26),(x+w+6,y)],1:[(x-6,y),(x+w*.13,y-o),(x+w*.87,y-o),(x+w+6,y)],2:[(x-8,y),(x-8,y-15),(x+w+8,y-15),(x+w+8,y)],3:[(x-6,y),(x+w*.32,y-o),(x+w+6,y-o*.7),(x+w+6,y)]}[k]
        P=[(x,934)]+toit+[(x+w,934)]; cx=x+w*R.uniform(.62,.8); che=[(cx,y-o*.2),(cx,y-o-34),(cx+20,y-o-34),(cx+20,y-o*.2)] if k!=2 else [(cx,y),(cx,y-52),(cx+20,y-52),(cx+20,y)]
        s+=D(che,J8)+D(P,t)+tr('M'+'L'.join('%.1f %.1f'%q for q in toit),J5,3.4)+tr(f'M{x:.0f} {y:.0f}V934',J6,3)+tr(f'M{x:.0f} {y+8:.0f}H{x+w:.0f}',J6,4); noir+=D(che,NN)+D(P,NN)
        n=max(1,int((w-24)/62)); p_=(w-24)/n; yy=y+36
        while yy<860:
            for i in range(n):
                a=x+12+p_*(i+.5)-15; feu=R.random()<.13
                s+=bloc(a,yy,30,46,J2 if feu else J6,a=0)+bloc(a+13.5,yy,3,46,J8,a=0)+bloc(a,yy+20,30,3,J8,a=0)+bloc(a-5,yy+48,40,4,J6 if not feu else J4,a=0)
                if feu: lum+=Z((a,yy),(a+30,yy),(a+30,yy+46),(a,yy+46))
            yy+=86
        if k!=2 and R.random()<.5: s+=bloc(x+w*.4,872,34,62,J6,a=0)
    x=286.
    while x>GA: w=R.uniform(150,270); f=max(0,min(1,(x+2100)/1500)); h=R.uniform(mix(165,335,f),mix(300,505,f)); x-=w; h+=max(0,min(1,(x+720)/520))*330; maison(x,w+1,h)
    x=1146.
    while x<DR: w=R.uniform(160,260); f=max(0,min(1,(3400-x)/1500)); maison(x,w+1,R.uniform(mix(165,340,f),mix(300,500,f))+max(0,min(1,(2050-x)/520))*330); x+=w
    return s,noir,lum
# la maison de l'étudiant : la planche 5 sans son ciel
@functools.lru_cache(None)
def maison5():
    """(dessin sans le ciel, silhouette) : la planche 5, avec ses étages du bas."""
    p5(); s=clip(rect(-30,-100,1110,1382),M.C['maison'])+bloc(-24,1060,10,322,J8,a=0)+bloc(1092,1060,10,322,J8,a=0)+bloc(500,1290,92,92,J8,a=0)+tr('M500 1290H592',J5,4)
    n=bloc(-20,642,1120,740,NN,a=0)+D([(337,820),(337,770),(520,614),(703,770),(703,820)],NN)+re.sub(r'#[0-9a-fA-F]{6}',NN,cheminee(62,682,72,150,random.Random(1))+cheminee(944,678,60,104,random.Random(1))+cheminee(1034,686,60,150,random.Random(1))+chat(790,644,.84))      # leur vraie silhouette, pas un carré
    return s,n
FEN5=rect(404.5,783,635.5,1000)
@functools.lru_cache(None)
def facade():
    M.p3(); f=M.C['facade']+M.C['grille']; R=random.Random(9); s=D([(262,934),(284,-50),(1150,-50),(1150,934)],J8)
    s+=''.join(bloc(1106,y,40,58,teinte(J8,J6,R.uniform(.1,.35)),a=0) for y in range(-14,900,64) if R.random()<.6)+f
    s=clip(poly([(255,1200),(255,934),(280,-60),(1150,-60),(1150,1200)]),s); s+=bloc(1140,-50,12,984,J7,a=0)+bloc(262,-92,906,50,J8,a=0)+bloc(262,-92,906,7,J4,a=0)+bloc(276,-48,884,6,J5,a=0)+''.join(bloc(x,-128,54,40,J8,a=0)+bloc(x,-128,54,5,J5,a=0) for x in range(268,1160,83))
    return s
def barreaux():
    """La fenêtre de la chambre : deux barreaux, une traverse, son cadre."""
    return ''.join(bloc(x-4,226,8,114,J8,a=0)+bloc(x-4,226,1.4,114,J4,a=0) for x in (548,572))+bloc(520,278.5,80,7,J8,a=0)+bloc(520,278.5,80,1.2,J4,a=0)
def reflet_quai(cam,t):
    """Le reflet noir du quai, posé sur l'eau : c'est lui qui rend la ligne d'eau irrégulière. Le même du plan 3 au plan 5."""
    s=cam[0]; o=[]; R=random.Random(31); y0=sol_(cam,0,min(478,F_/s-24),-70)[1]; k=F_/(F_/s-478)
    for j in range(26*7):
        i=j%26; x=R.uniform(GA,DR); w=R.uniform(140,420)*(1-i/34); yy=y0+(1+i*i*.42)*k; x+=(6+2.2*i)*math.sin(1.1*t+j*1.7)
        o.append(S([sol_(cam,x,478)[:1]+(yy,),(sol_(cam,x+w*.3,478)[0],yy-(9-i*.22)*k),(sol_(cam,x+w,478)[0],yy),(sol_(cam,x+w*.7,478)[0],yy+(9-i*.22)*k)],J8))
    return ''.join(o)
def prison(t,n,cam):
    s,xd,H_=cam; yb=YH+H_*s; mur=lambda q: g(f'translate({xd-560*s:.3f} {yb-930*s:.3f}) scale({s:.5f})',q)
    zr=ZR*LF/(F_/s+LF); fx,fy=axe(F_/s+LF,540,680)
    vue=lambda q: clip(poly([(xd+(a-560)*s,yb+(b-930)*s) for a,b in ((526,232),(594,232),(594,334),(526,334))]),pose(fx,fy,zr,WX,WY,q))
    if n: 
        o=''
        if s<30:
            f=lambda *P: p('M'+'L'.join('%.1f %.1f'%sol_(cam,*q) for q in P)+'Z',BL); av=min(478,F_/s-24)
            v_=voisines(); o+=bloc(-20,ville_(cam)[2]-8,1140,max(1,yb-ville_(cam)[2]+10),NN,a=0)+mur(v_[1]+D([(240,936),(262,-130),(1170,-130),(1170,936)],NN)+(v_[2] if n==2 else ''))
            if av>-55: o+=ferme(cam,[(GA,-60),(DR,-60),(DR,av),(GA,av)],NN)+ferme(cam,[(GA,av),(DR,av),(DR,av,-70),(GA,av,-70)],NN)
            if n==1: o+=mur(Z((462,932),(462,730),(490,660),(560,632),(630,660),(658,730),(658,932)))+(f((455,0),(665,0),(740,min(av,260)),(380,min(av,260))) if av>0 else '')
            else: o+=mur(O(560,800,230,270)+''.join(Z((x-34,y),(x+34,y),(x+34,y+102),(x-34,y+102)) for x,y in ((728,60),(392,232),(896,404),(560,232))))+(f((420,0),(700,0),(900,av),(220,av)) if av>0 else '')
        return o+vue(plan2(t,n))
    o=''
    if s<.8: o+=reflet_quai(cam,t)
    if s<30:
        av=min(478,F_/s-24)
        if av>-55:                                            # le quai : ses dalles, son bord, sa face au-dessus de l'eau
            o+=ferme(cam,[(GA,-60),(DR,-60),(DR,av),(GA,av)],J8)+ferme(cam,[(GA,av),(DR,av),(DR,av,-70),(GA,av,-70)],J8)
        o+=bloc(-20,ville_(cam)[2]-8,1140,max(1,yb-ville_(cam)[2]+10),J8,a=0)          # derrière les maisons, c'est la ville, jamais le fleuve
        o+=mur(voisines()[0]+facade())
        if av>0:
            for a,b,d0,d1,c_ in dalles():
                if d0<av-2 and (s>.2 or c_ not in (J7,'#1a1206')): o+=pave_(cam,a,b,d0,min(d1,av),c_)
            o+=tr('M%.1f %.1fL%.1f %.1f'%(*sol_(cam,GA,av),*sol_(cam,DR,av)),J4,max(1.2,5*F_/(F_/s-av)*.6))
        o+=marcheur3(t,cam)
    return o+vue(plan2(t,0) if s>1.2 else chambre()+montre(t,0))+mur(barreaux())
# lui, devant la prison : son squelette est projeté par la même caméra que les dalles ; le pied posé ne peut pas glisser
T0,CAD=6.75,1.1                                                 # T0 : l'instant où il passe la porte
def marcheur3(t,cam):
    c0=(t-T0)*CAD; u=c0*82*U; s,xd,H_=cam; d,lat,cap=-u,0.,0.
    if u>10:                                                   # dedans, il tourne vers la droite
        n=24; d=-10.; pas=(u-10)/n
        for i in range(n): cap=min(1.35,(i+.5)*pas/42); d-=pas*math.cos(cap); lat+=pas*math.sin(cap)
    if t<4.7 or F_/s-d<40 or lat>135: return ''
    cc,ss=math.cos(cap),math.sin(cap)
    G=Corps('debout',c0%1,m=1.); ombre_=[]; corps=[]
    def P3(f,l,h): return sol_(cam,560+lat+(l*cc+f*ss)*U,d-(f*cc-l*ss)*U,h*U)
    def P0(f,l,h): return sol_(cam,560+lat+l*U*(1+h/700),min(d-f*U+h*U*.62,F_/s-20))
    for pieces,Q in ((corps,P3),(ombre_,P0)):
        for x in G.P.values():
            for T_ in x:
                q=[[Q(*a) for a in tr_] for tr_ in T_]; pieces+=[MultiPoint(a+b).convex_hull for a,b in zip(q,q[1:])]
    k=F_/(F_/s-d)*U; f=lambda L,o: p(chemin(unary_union(L).buffer(.05),.35*k,6*k*k),J8,op=o); im=f(corps,1); 
    if d<4: im=clip(poly([(xd+(a-560)*s,YH+H_*s+(b-930)*s) for a,b in ((462,934),(462,730),(490,660),(560,632),(630,660),(658,730),(658,934))]),im)      # passé la porte, le jambage le cache
    return (f(ombre_,.8) if d>4 else '')+im
@functools.lru_cache(None)
def _lames():
    R=random.Random(17); G=math.log(640*6/7)
    return [(640*6*math.exp(-R.random()*G),R.choice((-1,1))*660*R.random()**1.5,R.uniform(50,170),R.randrange(9**6)) for _ in range(330)],[(640*6*math.exp(-(i+R.random())/84*G),R.gauss(0,.36),R.uniform(.26,.62),i) for i in range(84)]
def fleuve(t,e):
    """L'eau est sur le même sol que la ville : quand la ville s'éloigne (e : son échelle), chaque lame file vers l'horizon à la même vitesse. Le reflet reste sous le soleil."""
    s=bloc(-20,762,1140,700,RD,a=0)+D([(-20,762),(1100,762),(1100,826),(-20,845)],RS); A_,B_=_lames()
    for a,x,w,gr in A_:
        d=a*e
        if 6<d<650:
            v=d/640; w=w*(.35+.95*v); X=AX+x*e+(2+8*v)*math.sin(1.25*t+gr); y=YH+d
            if -200<X<1280: s+=trait(X-w/2,y,X+w/2,y+(gr%7-3)*.6*v,2+3.8*v,J8,random.Random(gr))
    for a,x,w,i in sorted(B_):
        d=a*e
        if 6<d<650:
            v=d/640; l=180*(1+.8*v); w=180*w; h=2.4+7.6*v; X=712+x*l+(5+13*v)*math.sin(1.5*t+i*2.1); y=YH+d; q=abs(x); s+=S([(X-w,y),(X-w*.3,y-h),(X+w,y),(X+w*.3,y+h)],J0 if q<.30 else J1 if q<.5 else J2)
    return s
@functools.lru_cache(4)
def ville4(t):
    M.p4(onde=max(.001,1.7*(t-4)),vent=1.7); L=dict(M.C); L['ciel']=ciel_(712,404,214); o=''
    for i,(x,y,k) in enumerate(((560,196,1.),(470,268,.8),(608,300,.7),(900,120,.8))):
        b=math.cos(2*math.pi*(1.5+.2*i)*t+i*1.7); X=x+(t-10)*44; Y=y-(t-10)*5+5*math.sin(1.3*t+i*2); o+=tr(f'M{X-21*k:.1f} {Y-(3+9*b)*k:.1f}Q{X-9*k:.1f} {Y-(9+4*b)*k:.1f} {X:.1f} {Y:.1f}Q{X+9*k:.1f} {Y-(9+4*b)*k:.1f} {X+21*k:.1f} {Y-(3+9*b)*k:.1f}',J8,3.4)
    v_=fleche(560,722,170,9,RD); assert v_ in L['ville']; L['ville']=L['ville'].replace(v_,'')      # elle semblait plantée sur le toit de la prison
    L['oiseaux']=o; L['rive']+=D([(-1200,1030),(-18,1030),(-18,1420),(-1200,1420)],NOIR)+D([(-1200,1400),(1300,1400),(1300,2600),(-1200,2600)],NOIR)+D([(1098,1352),(1400,1360),(1400,1420),(1098,1420)],NOIR); return L
RY=lambda x: float(np.interp(x,[-20,120,300,470],[1030,1040,1084,1176]))
RD_=lambda x: sum(RY(x+d) for d in range(-60,61,10))/13      # la courbe adoucie de la rive
def arrive(t):
    """Il entre par la gauche, marche jusqu'à sa place, s'arrête, se tourne vers le fleuve."""
    if t<7.9: return ''
    T=9.95; c=1.02*(T-t) if t<T-.35 else 1.02*max(0,T-t)**2/.7+0 if t<T else 0.
    if t<T-.35: c=1.02*(T-t-.175)
    x=262-c*82*1.95; m=1-sort(T-.42,T+.02,t); y_=90*(1-rampe(T-.02,T+.55,t)); a=(RD_(x+20)-RD_(x-20))/40; return g(f'matrix(1 {a:.4f} 0 1 {x:.2f} {RD_(x)+4:.2f}) scale(1.95)',homme(y_,6,cycle=(.29-c)%1,m=m))      # les deux pieds suivent la pente
def scene(t):
    z=distance(t)
    if z<LF+4: k=ZR*LF/z; x,y=axe(z,540,680); return [pose(x,y,k,WX,WY,(TOUT(J8) if n==0 else TOUT(NN))+plan2(t,n)) for n in (0,1,2)]      # de l'escalier à la chambre, par la montre
    cam=camera(t); s=cam[0]; m=(Z1-1500)/(z-1500) if z>1700 else 99.; pres=lambda q: pose(AX,AY,m,AX,AY,q); R_=[]
    for n in (0,1,2):
        q=''
        if s<2.4:
            if n==0: L=ville4(t); q+=L['ciel']+L['nuages']+fleuve(t,s/SF)+ville4_(cam,L['ville'])+L['oiseaux']
            else: q+=LUM[4][n-1]
        q+=prison(t,n,cam)
        if n==0 and t>7.6: q+=T_(-17*(t-10)+270*math.exp(-1.05*(t-7.6)),3.4*math.sin(1.9*t),L['barque'])      # elle entre par la droite, devant le quai
        if m<6:
            if n==0: q+=pres(arrive(t)+L['rive']+L['saule'])
            else: q+=''
        R_.append(q)
    return R_
def T_(x,y,s): return g(f'translate({x:.2f} {y:.2f})',s)
def image_(t):
    s,a,b=scene(t); return rend_nuit(None,s,a,b)
def une(i): cv2.imwrite(f'{SO}/{i:04}.jpg',cv2.cvtColor(image_(i/15),cv2.COLOR_RGB2BGR),[1,96])
def petite(t): return t,cv2.resize(image_(t),(270,340),interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    import concurrent.futures as cf
    with cf.ProcessPoolExecutor(2) as ex:
        if ARG[0]=='planche':
            pas=float(ARG[1]) if len(ARG)>1 else .3; a,b=(float(ARG[2]),float(ARG[3])) if len(ARG)>3 else (0,FIN_); I=list(ex.map(petite,[a+pas*i for i in range(int((b-a)/pas+.001)+1)])); c_=9
            o=np.full((-(-len(I)//c_)*362,c_*274,3),255,'uint8')
            for i,(t,im) in enumerate(I): x,y=i%c_*274,i//c_*362; o[y+20:y+360,x:x+270]=im; cv2.putText(o,f'{t:.2f}',(x+4,y+15),0,.5,(0,0,0),1,cv2.LINE_AA)
            cv2.imwrite('/tmp/s.png',cv2.cvtColor(o,cv2.COLOR_RGB2BGR))
        else:
            SO.mkdir(parents=True,exist_ok=True); a,b=(float(ARG[1]),float(ARG[2])) if len(ARG)>2 else (0,FIN_); list(ex.map(une,range(round(a*15),round(b*15)),chunksize=3))
