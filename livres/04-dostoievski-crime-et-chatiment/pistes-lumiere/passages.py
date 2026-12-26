"""Crime et Châtiment, plans 1 à 4 animés (compositions de couchant.py), calés sur la voix. Caméra FIXE : le soleil et la ligne d'eau ne bougent jamais ; le décor se transforme autour.
    python3 passages.py planche [pas] [debut fin]      python3 passages.py rendre [debut fin]
1 : la composition validée de couchant.py ; la vieille ne bouge pas du tout.
1 → 2 : on avance par la fenêtre, entre eux deux ; la chambre sort du cadre ; le soleil ne change ni de place ni de taille, il tourne sur lui-même : c'est un rouble (rouble.py).
2 : sur « une idée », la pièce se retourne : lui, coiffé du chapeau de Napoléon. En bas, il arrive à pied sur la rive et s'arrête, de dos.
2 → 3 : la pièce fait un dernier tour et redevient le soleil ; la terre monte avec lui, les arbres poussent, deux branches les relient : c'est une grille.
3 → 4 : les traverses, puis les arbres rentrent, la terre prend la forme de la rive, la ville se lève. 4 → 5 : theorie.py."""
import sys; ARG4=sys.argv[1:]; sys.argv=['x']
from glissade import *
import glissade as GL
from couchant import ombre_f
FIN4=11.1; SO4=Path(B)/'out/crime-passages'
E_=lambda a,b,t: sort(a,b,t)
def doux(a,b,t): u=max(0.,min(1.,(t-a)/(b-a))); return 1-(1-u)**3                       # arrive en douceur
def part_(a,b,t): u=max(0.,min(1.,(t-a)/(b-a))); return u*u*(1.6-.6*u)                   # part doucement, puis file
def mel(P,Q,e): return [mix(a,b,e) for a,b in zip(P,Q)]
# ------------------------------------------------ l'horizon : des collines, puis des toits rouges, puis la ville
def monte(t):
    """L'eau est cachée derrière l'appui de la fenêtre (952) ; elle monte à sa place (762) pendant que le mur descend."""
    return 190*(1-E_(.98,1.72,t))
def G4(t):
    """Le plancher et eux deux reculent ensemble : (échelle, x, y) tels que (770,1222) devient (262,945)."""
    e=E_(1.36,2.02,t); k=mix(1,KL/3.7,e); return k,mix(770,XL,e)-770*k,mix(1222,YL,e)-1222*k
def gr(t,z): k,x,y=G4(t); return g(f'matrix({k:.5f} 0 0 {k:.5f} {x:.2f} {y:.2f})',z)
@functools.lru_cache(None)
def toits3(): R=random.Random(5); return toits(range(-30,1120,70),764,(34,66),64,RD,R)+fleche(560,764,250,11,RD)+toits(range(-20,1110,92),770,(6,26),84,RS,R,J2)
def horizon(t):
    b=E_(7.15,7.9,t); c=doux(7.45,8.75,t); s=T_(0,330*b,toits3()) if b<1 else ''
    if c>0: s+=T_(0,460*(1-c),FL560+ville4(t)['ville']+bloc(-20,755,1140,460,J8,a=0))
    return T_(0,monte(t),clip(rect(-20,-260,1100,762),s))
# ------------------------------------------------ les pièces : elles sortent de l'eau, du fond jusqu'au premier plan
RP=lambda u: 9+33*u                                              # le rayon d'une pièce, du fond au premier plan
@functools.lru_cache(None)
def tresor():
    R=random.Random(9); o=[]
    for i in range(9000):
        u=R.random()**.8; y=786+u*560; c_=mix(SX,650,u); w=66+205*u; e=max(-1.05,min(1.05,R.gauss(0,.52))); x=c_+e*w; r=RP(u)
        if all(math.hypot((x-a)/1.62,(y-b)/.72)>r+RP(v)*.55-r*.45 for b,a,v,*_ in o): o.append((y,x,u,abs(e),R.random(),i))
        if len(o)>=112: break
    return sorted(o)
def piece4(x,y,r,c,f,cache=0.):
    """Une pièce d'un rouble : f=1 debout, face à nous ; f=.42 à plat sur l'eau. La tranche, le filet, le grènetis, le chiffre 1."""
    ry=r*f; e=r*.24*(1-.5*f); s=el(x,y+e,r,ry,J5)+bloc(x-r,y,2*r,e,J5,a=0)+el(x,y,r,ry,c)+el(x,y,r*.76,ry*.76,'none',J3,max(1.2,r*.08))
    q=f'translate({x:.1f} {y:.1f}) scale({r:.3f} {ry:.3f})'
    if r>13: s+=g(q,D([(-.26,-.24),(.02,-.50),(.17,-.50),(.17,.34),(.32,.34),(.32,.50),(-.26,.50),(-.26,.34),(-.08,.34),(-.08,-.22),(-.26,-.08)],J6))
    else: s+=el(x,y,r*.26,ry*.30,J3)
    if r>19: s+=''.join(el(x+math.cos(a)*r*.88,y+math.sin(a)*ry*.88,r*.035,r*.03,J3) for a in [j*math.pi/12 for j in range(24)])
    return s

def pieces4(t):
    s=''
    for y,x,u,e,q,i in tresor():
        a=1.52+.72*u**.9+.18*(q-.3); d=t-a
        if d<0 or t>5.6: continue
        r=RP(u); c=J0 if e<.32 else J1 if e<.62 else J2; f_=.42; b=2.2*u*math.sin(2.1*t+i)
        if d<.62:                                                # elle perce l'eau, monte debout, puis se couche
            m=doux(0,.30,d); k=E_(.26,.60,d); f=mix(1.,f_,k)+.10*math.sin(math.pi*k); yc=mix(mix(y+r*1.1,y-r*.95,m),y,k)
            s+=el(x,y+2,r*(1.1+1.5*d/.62),r*.42*(1.1+1.5*d/.62),'none',J1,max(1.2,3.4*(1-d/.62)*(.4+u)))
            s+=clip(rect(x-80,y-200,x+80,y+r*.42*k+3),piece4(x,yc,r,c,f))
        else: s+=el(x+2,y+b+r*.30,r*1.04,r*.40,J8,op=.5)+piece4(x,y+b,r,c,f_)
    return s
# ------------------------------------------------ la terre : une langue noire, puis tout le sol du bois, puis la rive du 4
YB2=50.; BX=[-20,120,300,440,520]; BH=[826,800,806,838,876]
B4X=[-20,120,300,470,640,860,1100]; B4Y=[1030,1040,1084,1176,1282,1340,1352]
YS=830.
def lisse4(x): return sum(float(np.interp(x+d,B4X,B4Y)) for d in range(-60,61,15))/9
def sol2(x,t):
    """La rive basse du plan 2 entre par le bas ; puis la terre monte, d'un seul mouvement, et devient le sol du bois."""
    z=x/1080; return mix(float(np.interp(x,[-20,200,420,700,1100],[1236,1250,1306,1400,1440]))+230*(1-doux(1.62,2.3,t)),YS+22+3*math.sin(x*.03),E_(3.92+.12*z,4.62+.12*z,t))
def terre(t):
    """(le dessus, le dessous). Le plancher de la chambre (r), la langue de terre du 2, le sol du bois (e), la rive du 4 (q)."""
    if t<5.2: X=[-20+1125*i/56 for i in range(57)]; return [(x,sol2(x,t)) for x in X],[(x,1440) for x in X]
    r=1-E_(1.36,2.0,t); k_,_,ty=G4(t); e=max(E_(3.95,4.75,t),r); pte=mix(520,1330,e); H_=[];L_=[]; N=56; b2=1012
    for i in range(N+1):
        x=-20+1125*i/N
        if x>pte: break
        v=max(0,pte-x); s_=min(1,v/250)**.62; h2=float(np.interp(x,BX+[1100],BH+[850]))+YB2+34; bb=b2+6*math.sin(x*.012)
        h3=1072*k_+ty if t<2.4 else YS+22+3*math.sin(x*.03); mid=970; haut=mix(mid,mix(h2,h3,e),s_); bas=mix(mid,mix(bb,1430,max(E_(4.05,4.8,t),1-E_(1.36,1.98,t))),s_)
        haut=mix(haut,lisse4(x),qrive(x,t)); H_.append((x,haut)); L_.append((x,bas))
    if pte<1100: H_.append((pte,970))
    return H_,L_
def qrive(x,t): z=1-x/1100; return E_(7.22+.35*z,8.05+.45*z,t)
SOLY=872.
@functools.lru_cache(None)
def brins():
    R=random.Random(33); L=ville4(11.)['rive']; o=[(R.uniform(-15,1095),R.uniform(22,74),R.uniform(-24,28),R.random()<.76,R.random()) for _ in range(190)]
    f=[(float(m[1]),float(m[2]),m[0]) for m in re.finditer(r'<path d="M(-?[\d.]+) (-?[\d.]+)Q[^"]*Q[^"]*Z"[^>]*/>',L)]; return o,f
@functools.lru_cache(None)
def plancher():
    """Le parquet et le tapis rond du plan 1, tels que dans l'image validée (couchant.py)."""
    R=random.Random(5); s=bloc(-400,1072,1900,700,J6,a=0)
    for i in range(-16,25): xa,xb=540+(i-4)*92,540+(i-4)*150; s+=tr(f'M{xa} 1072L{xb} 1400',J8,3.5)+''.join(trait(mix(xa,xb,u)+R.uniform(10,70),1072+328*u,mix(xa,xb,u+.12)+R.uniform(14,74),1072+328*(u+.12),3,J7,R) for u in (R.uniform(0,.3),R.uniform(.4,.8)))
    return s
@functools.lru_cache(None)
def tapis(): return S([(180,1196),(300,1112),(560,1092),(830,1108),(960,1190),(880,1300),(560,1340),(250,1302)],J8,.5)+el(566,1204,392,112,RS)+el(566,1204,368,102,RD)+p('M226 1204a340 90 0 1 0 680 0a340 90 0 1 0 -680 0','none',J2,5)+el(566,1204,170,46,RS)+el(566,1204,150,39,J3)
def sur_tapis(t,z):
    """Le tapis ne glisse pas : il reste sur le plancher, et la terre le recouvre en venant de la pointe."""
    x=mix(1500,-90,E_(1.46,1.98,t)); return clip(f'M-1500 0H{x-180:.1f}Q{x+180:.1f} 960 {x-180:.1f} 1920H-1500Z',z)
def sol4(t):
    T4=terre(t)
    if not T4: return '','',None
    H_,L_=T4; d=poly(H_+L_[::-1]); X=[a for a,_ in H_]; Y=[b for _,b in H_]; ry=lambda x: float(np.interp(x,X,Y)); o,f=brins(); s=''
    e=E_(4.15,4.95,t)*(1-E_(7.0,7.65,t)); r=1-E_(1.5,2.02,t); fin=E_(8.1,8.9,t)
    s+=g('scale(1)',clip(rect(-30,-60,1110,1420),T_(0,-6,p(d,J3))),E_(1.3,1.7,t))+p(d,NR)
    if e>0: s+=clip(d,bloc(-20,700,1140,760,RS,op=e,a=0)+g('scale(1)',D(trap4(t),RD),e))
    pl=''
    for x,h,dd,n_,q in o:
        if x>X[-1]-14: continue
        k=min(1,(X[-1]-x)/120)*(1-fin)*E_(1.85+.4*q,2.25+.4*q,t)
        if k<.05: continue
        y=ry(x)+9; h=h*k; w=2.4*math.sin(1.7*t+x*.012); s+=p(f'M{x-3:.1f} {y:.1f}Q{x+dd*.2:.1f} {y-h*.6:.1f} {x+dd*k+w:.1f} {y-h:.1f}Q{x+dd*.2+5:.1f} {y-h*.55:.1f} {x+4:.1f} {y:.1f}Z',NR if n_ else J3)
    s0=s
    if fin>0:
        for x,y,z in f: s+=g(f'translate(0 {y*(1-fin):.2f}) scale(1 {fin:.4f})',z) if fin<1 else z
    return s,noir(clip(rect(-30,-60,1110,1420),T_(0,-6,p(d,J3)))+(s[s.rindex(p(d,NR))+len(p(d,NR)):].replace(pl,'') if pl else s[s.rindex(p(d,NR))+len(p(d,NR)):]) if e<=0 else p(d,NN))+p(d,NN),d
def trap4(t):
    """Le chemin de lumière, sous le soleil. Dans le bois, il s'élargit jusqu'à lui."""
    e=E_(4.1,5.0,t)-E_(7.0,7.9,t); m=monte(t); return [(mix(600,170,e),761+m),(mix(824,858,e),761+m),(mix(960,930,e),1400),(mix(470,-420,e),1400)]
# ------------------------------------------------ les arbres poussent de terre
BARS=[-75+135*i for i in range(10)]                               # des barreaux : même écart, même épaisseur ; il est juste entre deux
ARBRES=tuple((x,46,0,4.0+.30*max(0,x)/1080+.05*(i%2)) for i,x in enumerate(BARS))
TRAV=((168,20),(560,20))                                         # les deux traverses
def grille(t):
    """Une fois les troncs droits, deux branches poussent de l'un à l'autre, bien à plat : les traverses d'une grille."""
    s=''
    for j,(y,h) in enumerate(TRAV):
        for i,x in enumerate(BARS): k=E_(5.02+.03*i+.10*j,5.36+.03*i+.10*j,t)*(1-E_(6.52,6.82,t)); s+=S([(x,y-h*.62,1),(x+70*k,y-h*.5),(x+139*k,y-h*.42*min(1,2*k),1),(x+139*k,y+h*.42*min(1,2*k),1),(x+70*k,y+h*.5),(x,y+h*.62,1)],J8,n=2) if k>.01 else ''
    return s
def grille_sol(t):
    s=''
    for j,(y,h) in enumerate(((1096,20),(1262,34))): k=E_(5.1+.1*j,5.6+.1*j,t)*(1-E_(6.52,6.82,t)); s+=bloc(-20,y,1140*k,h,J8,a=0) if k>.01 else ''
    return s
def base(w): return 992.
def pousse4(x,w,t,t0):
    """(la hauteur, 0 à 1) : il monte vite, puis ralentit ; à la fin il rentre en terre."""
    i=abs(x-540)/540; return doux(t0,t0+.95,t)*(1-part_(6.80+.22*(1-x/1100),7.36+.22*(1-x/1100),t))
def arbre(x,w,br,h,t,n):
    if h<=.004: return ''
    b=base(w); R=random.Random(int(x)+5000); d=R.uniform(-5,5); top=b-(b+140)*h; P=[];Q=[]; mince=230+160*(1-h)
    for i in range(13):
        u=i/12; y=mix(b-26,top,u); l=w*.40*(1-.13*u)*min(1,(y-top)/mince+.02)**.7; m=x+d*u*h+(1-h)*14*math.sin(3*u+x)*u; P.append((m-l,y)); Q.append((m+l,y))
    f=min(1,h*4); s=S([(x-w*.40-w*.26*f,b+9,1),(x-w*.40-w*.17*f,b-18)]+P+[(x+d*h+(1-h)*14*math.sin(3+x),top-6)]+Q[::-1]+[(x+w*.40+w*.17*f,b-18),(x+w*.40+w*.26*f,b+9,1)],J8,n=3)
    if h<.985:
        xt=x+d*h+(1-h)*14*math.sin(3+x); z=min(1,h*3)*(1-E_(.8,.985,h))
        for j in range(7): sg=1 if j%2 else -1; yy=top+4+j*21*z; an=sg*(34+7*j); l=(46+5*j)*z; s+=g(f'translate({xt+sg*(2+j*1.6):.1f} {yy:.1f}) rotate({an+6*math.sin(5*t+j):.1f})',S([(0,0,1),(-l*.17,-l*.5),(0,-l,1),(l*.17,-l*.5)],J8))
    v=E_(.86,1.,h)
    if v>0:
        o=1.1*math.sin(1.1*t+x)
        if br: s+=g(f'translate({x+w*.25:.1f} 130) scale({v:.4f}) translate({-x-w*.25:.1f} -130)',S([(x-6+w*.2,158,1),(x+60,76),(x+150,22),(x+190,-30,1),(x+150,-30,1),(x+70,44),(x-2+w*.2,112,1)],J8))
        for j,(a,b_,c,e_) in enumerate(((-30,-70,-90,R.uniform(180,360)),(50,120,130,R.uniform(130,300)))):
            if j==0 or br: s+=g(f'translate(0 {-430*(1-v):.1f}) rotate({o:.3f} {x+a} -60)',branche((x+a,-60,x+b_,70,x+c,e_),random.Random(int(x)+7000+j),NR,J3))
    k=min(1,max(0,h-.05)*2.8)
    for j in range(8 if k>.02 else 0): a,hh=R.uniform(-w*.95,w*.95),R.uniform(20,54)*k; s+=p(f'M{x+a-3:.0f} {b+12:.0f}Q{x+a*1.1:.0f} {b-hh*.5:.0f} {x+a*1.3+hh*.1:.0f} {b-hh:.0f}Q{x+a*1.1+5:.0f} {b-hh*.5:.0f} {x+a+4:.0f} {b+12:.0f}Z',NR if j%4 else J3)
    return s
def ombre_arbre(x,w,h,t):
    b=base(w); L=(1430-b)*min(1,h*1.15); fu=lambda a: a+(a-SX)*L/430
    return D([(x-w*.42,b),(x+w*.42,b),(fu(x+w*.55),b+L),(fu(x-w*.55),b+L)],J8,.9) if h>.02 else ''
@functools.lru_cache(None)
def feuilles():
    R=random.Random(12); o=[]
    for y,x,u,e,q,i in tresor():
        if y>880 and R.random()<.30: o.append((x,R.uniform(-60,60)*u,y,u,R.uniform(-40,40),R.choice((J1,J2,J0)),q))
    return o
def leve(x,t): return max(0,sol2(x,t)+26-992) if t<5.2 else 0          # tant que la terre monte, l'arbre monte avec elle
def bois4(t,d):
    """(au sol, les troncs)"""
    if t<3.9 or t>8.1 or not d: return '',''
    L=[(x,w,br,pousse4(x,w,t,t0)) for x,w,br,t0 in ARBRES]; air=''; a=''.join(T_(0,leve(x,t),ombre_arbre(x,w,h,t)) for x,w,br,h in L)
    R=random.Random(8); v=E_(4.5,5.1,t)*(1-E_(6.9,7.5,t))
    if v>0:
        for i in range(110): y=YS+16+560*R.random(); x=R.uniform(-20,1080); u=(y-YS)/560; z=trait(x,y,x+R.uniform(20,90)*(.5+u)*v,y+R.uniform(-3,3),(2+3*u)*v,R.choice((J8,RD,RS)),random.Random(i)); a+=z
    for x,dx,y,u,an,c,q in feuilles():
        k=1-E_(7.0+.3*q,7.5+.3*q,t); r=RP(u); v_=doux(4.55+.7*q,5.45+.7*q,t)
        if v_<=0: continue
        if v_<1: l=11+13*u; X_=x+dx+70*(1-v_)*math.sin(5*t+q*9); air+=g(f'translate({X_:.1f} {-60+(y+60)*v_:.1f}) rotate({an+220*(1-v_)*(q-.5)*3:.1f})',S([(-l,0,1),(-l*.3,-(4+3.4*u)),(l,0,1),(l*.3,4+3.4*u)],c)); continue
        if k<=0: continue
        x+=dx; l=(11+13*u)*k; h_=(4+3.4*u)*k; an=an/max(k,.01)
        a+=g(f'translate({x:.1f} {y:.1f}) rotate({an*k:.1f})',S([(-l,0,1),(-l*.3,-h_),(l,0,1),(l*.3,h_)],c) )
    return clip(d,a+grille_sol(t)),air+grille(t)+''.join(T_(0,leve(x,t),arbre(x,w,br,h,t,i)) for i,(x,w,br,h) in enumerate(sorted(L,key=lambda q:base(q[1]))))
# ------------------------------------------------ lui : un seul homme, qu'on suit
XL,YL,KL=262.,945.,2.15                                          # LUI : une seule place, une seule taille, du plan 1 au plan 4
XV,YV,KV=372.,1204.,3.55                                         # la vieille du plan 1, à gauche, sur le tapis
def tourne(t):
    """Il marche de profil, puis se tourne vers le soleil."""
    return mix(90,0,E_(3.02,3.5,t))
def pose4(t):
    n=2.25; c=n*(1-(1-min(1,max(0,(t-1.86)/1.3)))**1.25); m=E_(1.7,1.9,t)*(1-E_(2.95,3.2,t)); x=XL-(n-c)*82*KL
    y=mix(1222,YL,1) if t>=7 else sol2(x,t)+mix(5,YL-(YS+22+3*math.sin(XL*.03)),E_(4.15,4.62,t)); return x,(mix(YL,RD_(XL)+4,qrive(XL,t)) if t>7 else y),(.29+c-n)%1,m
def lui4(t):
    x,y,cy,m=pose4(t); K=KL; yw=tourne(t); s_=math.sin(math.radians(yw)); b=1+.004*math.sin(2.0*t); tete=5+2.*math.sin(.9*t)
    H=(g(f'translate({-10.5*s_:.2f} -84) rotate({9*s_:.2f}) scale({-1.12*s_:.4f} 1.12)',hache()) if abs(s_)>.03 and t<4.4 else '')+g(f'scale(1 {b:.5f})',homme(yw,5,cycle=cy,m=m,tete=tete)); rf=''
    if 0:                                              # son reflet, coiffé : l'eau le découvre en remontant jusqu'à lui
        bi=re.sub(r'stroke="#cfa63f"','stroke="none"',homme(yw,4)+g(f'scale({mix(1,.62,min(1,abs(yw)/90)):.3f} 1)',bicorne(k=.082)))
        q=au(x,y+82*K/KL,1.,g(f'scale({K} {-K})',bi))
        for i in range(12): y0=1000+i*30; rf+=g(f'translate({(1.4+.8*i)*math.sin(1.9*t+i*.95):.2f} 0)',clip(rect(-80,y0,620,y0+30.6),q))
        R=random.Random(4)
        for i,(yy,w) in enumerate(((1078,60),(1130,86),(1180,54),(1226,74),(1262,44))): a_=XL+R.uniform(-40,40)+9*math.sin(1.6*t+i*2); rf+=trait(a_-w,yy,a_+w,yy+2,4.6,RD,R)
    z=(RD_(282)-RD_(242))/40*qrive(XL,t); o=E_(4.5,5.0,t)*(1-E_(7.0,7.5,t))
    om=au(x,y,K,ombre(yaw=yw,haut=22,vers=(-.62,-1),long=1.35,op=.85*o)) if o>0 else ''
    return rf,om+g(f'matrix(1 {z:.4f} 0 1 {x:.2f} {y:.2f}) scale({K:.4f})',H),''
def homme4(t): return lui4(t)[1]
def vieille(t):
    """Plan 1 : elle regarde le soir. Puis le plancher recule, elle s'en va par la gauche, à petits pas sous sa robe."""
    if t>2.05: return ''
    e=part_(1.2,1.95,t); w=.5*math.sin(1.6*t)+1.2*math.sin(13*t)*E_(1.26,1.5,t); return gr(t,au(XV-360*e,YV-5*abs(math.sin(13*t))*E_(1.26,1.5,t),KV,g(f'scale(1 {1-E_(1.25,1.55,t):.3f})',ombre_f())+g(f'rotate({w:.3f})',usuriere_(mix(-70,-90,E_(1.2,1.4,t)),mix(24,0,E_(1.2,1.4,t))))))
# ------------------------------------------------ la chambre : les rideaux s'ouvrent, tout le reste s'enfonce avec eux deux
MURB=1074.                                                     # le bas du mur : là où il touche le plancher
@functools.lru_cache(None)
def mur1():
    """Le mur du fond du plan validé, d'un seul tenant : la fenêtre, son appui, le mur, la plinthe, le géranium."""
    b=952; s=bloc(150,-60,20,b+60,J8,a=0)+bloc(910,-60,20,b+60,J8,a=0)+bloc(452,-60,13,b+60,J8,a=0)+bloc(150,690,310,11,J8,a=0)+bloc(-40,-60,192,b+60,J7,a=0)+bloc(928,-60,240,b+60,J7,a=0)
    return s+bloc(-40,b,1200,126,J7,a=0)+bloc(120,b-8,840,22,J5,a=0)+tr(f'M120 {b-8}H960',J1,4)+bloc(-40,1052,1200,24,J8,a=0)+geranium(566,b-8,.74,random.Random(5))
HAUT1=lambda: bloc(-40,-84,1200,40,J7,a=0)+bloc(-40,-90,1200,10,J8,a=0)+bloc(-40,-48,1200,10,J8,a=0)      # la tringle, devant le haut des rideaux
def rideau1(t,sg): a=.5*math.sin(1.5*t+sg); x=0 if sg<0 else 1080; return g(f'translate({x} -40) skewX({a:.3f}) translate({-x} 40)',rideau(sg))
@functools.lru_cache(None)
def echarpe():
    """Son écharpe, toujours dans la lumière : elle ne se confond jamais avec l'eau rouge."""
    V='rgb(1,2,3)'; return au(XV,YV,KV,''.join(m[0].replace(V,BL) for m in re.finditer(r'<path[^>]*/>',usuriere_(-70,24,rouge=V)) if V in m[0]))
def eux(t):
    """Le plan 1 : il fait un pas vers elle ; elle ne bouge pas."""
    c=.25+.25*E_(.05,.85,t); m=.8*E_(-.2,.12,t)*(1-E_(.55,.95,t)); x=770+(.5-c)*82*3.7
    return au(XV,YV,KV,ombre_f()+usuriere_(-70,24))+au(x,1222,3.7,ombre(yaw=-90,vers=(.25,-1),long=.7,op=.7)+g('translate(10.5 -84) rotate(-9) scale(1.12)',hache())+homme(-90,5,cycle=(.29-.5+c)%1,m=m,tete=5+2.*math.sin(.9*t)))
def chambre4(t):
    """D'un seul bloc : le mur, la fenêtre, le tapis, eux deux. On avance entre eux, tout grandit et sort du cadre."""
    if t>1.8: return '','',''
    z=avance(t); q=lambda u: g(f'translate({CXP} {CYP}) scale({z:.5f}) translate({-CXP} {-CYP})',u); m=mur1()+rideau1(t,-1)+rideau1(t,1)+HAUT1(); so=rect(-400,1072,1500,1700)
    return q(m+plancher()+tapis()+eux(t)),q(noir(m)+p(so,NN)+O(566,1204,392,112)+echarpe()),q(blanc(m)+p(so,BL))
def eclats4(t):
    """Les éclats du soleil sur l'eau : les mêmes du plan 1 au plan 4 ; plus discrets quand l'or est là."""
    k=1; s=''; _,B_=OU._lames()
    for a,x,w,i in sorted(B_):
        if 6<a<650: v=a/640; l=180*(1+.8*v); W=180*w*k; vi=1+.30*(1-E_(9.4,10.8,t))*math.sin(5.2*t+i*1.7); W*=vi; h=(2.4+7.6*v)*mix(.7,1,k)*(.6+.4*vi); X=712+x*l+(5+13*v)*math.sin(1.5*t+i*2.1); y=YH+a; q=abs(x); s+=S([(X-W,y),(X-W*.3,y-h),(X+W,y),(X+W*.3,y+h)],J0 if q<.30 else J1 if q<.5 else J2)
    return s
def avance(t):
    """L'échelle de la chambre : on avance, sans à-coup, jusqu'à ce que tout soit sorti."""
    return math.exp(1.66*part_(.95,1.78,t))
CXP,CYP=594.,560.
def tour(t):
    """(la face, sa largeur) : le soleil, le rouble, son profil, le soleil."""
    for a,b,f0,f1 in ((1.36,1.92,2,1),(2.68,3.22,1,0),(4.12,4.66,0,2)):
        if t<a: return f0,1.
        if t<b: u=(t-a)/(b-a); u=u*u*(3-2*u); return (f0 if u<.5 else f1),abs(math.cos(math.pi*u))
    return 2,1.
def soleil4(t):
    """Ce qui remplace le disque du soleil pendant qu'il tourne, et la forme de sa lumière."""
    f,w=tour(t); 
    if f==2 and w>.995: return '',O(SX,SY,216)
    from rouble import piece
    s=el(SX,SY,SR+16,SR+16,J1)+el(SX,SY,SR+16,SR+16,'url(#pi)')
    if w>.995: s+=el(SX+5,SY-3,SR+7,SR+7,J8)
    s+=piece(f,SX,SY,SR+1,w)
    for a,b in ((1.95,2.65),(3.24,4.08)):                       # un reflet traverse la pièce
        if a<t<b and w>.995: x=SX-330+660*(t-a)/(b-a); s+=clip(f'M{SX-SR} {SY}a{SR} {SR} 0 1 0 {2*SR} 0a{SR} {SR} 0 1 0 {-2*SR} 0Z'+(f'M{SX-143} {SY}a143 143 0 1 1 286 0a143 143 0 1 1 -286 0Z' if f==0 else ''),''.join(D([(x+u,SY-230),(x+u+l,SY-230),(x+u+l-130,SY+230),(x+u-130,SY+230)],J0,.5) for u,l in ((0,40),(54,12))))
    return s,O(SX,SY,max(8,216*w+12*(w<.995)),216)
def mer(t):
    s=bloc(-20,762,1140,700,RD,a=0)+D([(-20,762),(1100,762),(1100,826),(-20,845)],RS); A_,_=OU._lames()
    for a,x,w,gr in A_:
        if 6<a<650: v=a/640; w=w*(.35+.95*v); X=AX+x+(2+8*v)*math.sin(1.25*t+gr); X=(X+260)%1600-260; y=YH+a; s+=trait(X-w/2,y,X+w/2,y+(gr%7-3)*.6*v,2+3.8*v,J8,random.Random(gr))
    return s+eclats4(t)
def scene4(t):
    L=ville4(t); lig=tr('M-20 761H1100',J3,4); mo=monte(t); so_,lu=soleil4(t); s=L['ciel']+so_+L['nuages']+horizon(t)+T_(0,mo,lig+mer(t))+L['oiseaux']
    cl=lu+Z(*trap4(t)); de=O(SX,SY,418+900*(1-E_(1.25,2.2,t))+230*(E_(4.1,5.0,t)-E_(6.9,7.8,t)))+Z((-20,761+mo),(1100,761+mo),(1100,1400),(-20,1400))
    a,b,c=chambre4(t)
    s+=T_(-17*(t-10)+270*math.exp(-1.05*(t-7.6)),3.4*math.sin(1.9*t),L['barque']) if t>7.55 else ''
    fe=T_(0,-520*(1-doux(1.75,2.75,t)),L['saule']) if t>1.75 else ''
    if t<1.6: return s+a,cl+b,de+c
    la=lui4(t)[1]; so,no,d=sol4(t); au_,tr_=bois4(t,d); e=E_(4.15,4.95,t)*(1-E_(7.0,7.65,t)); return s+fe+so+au_+la+tr_+a,cl+g('scale(1)',no,1-e)+b,de+c
def image4(t): return rend_nuit(None,*scene4(t))
def une4(i): cv2.imwrite(f'{SO4}/{i:04}.jpg',cv2.cvtColor(image4(i/15),cv2.COLOR_RGB2BGR),[1,96])
def petite4(t): return t,cv2.resize(image4(t),(324,408),interpolation=cv2.INTER_AREA)
if __name__=='__main__':
    import concurrent.futures as cf
    with cf.ProcessPoolExecutor(2) as ex:
        if ARG4[0]=='planche':
            pas=float(ARG4[1]) if len(ARG4)>1 else .3; a,b=(float(ARG4[2]),float(ARG4[3])) if len(ARG4)>3 else (0,FIN4); I=list(ex.map(petite4,[a+pas*i for i in range(int((b-a)/pas+.001)+1)])); c_=8
            o=np.full((-(-len(I)//c_)*410,c_*326,3),255,'uint8')
            for i,(t,im) in enumerate(I): x,y=i%c_*326,i//c_*410; o[y:y+408,x:x+324]=im; cv2.putText(o,f'{t:.2f}',(x+6,y+24),0,.7,(255,255,255),2,cv2.LINE_AA)
            cv2.imwrite('/tmp/s.jpg',cv2.cvtColor(o,cv2.COLOR_RGB2BGR))
        else:
            SO4.mkdir(parents=True,exist_ok=True); a,b=(float(ARG4[1]),float(ARG4[2])) if len(ARG4)>2 else (0,FIN4); list(ex.map(une4,range(round(a*15),round(b*15)),chunksize=3))
