"""Sa chambre sous les toits (plans 5 et 6) : UN décor, dessiné d'un bloc, plus grand que l'image de tous les côtés. La fenêtre est ouverte (« un été étouffant ») : aucun montant ne passe devant nous.
La lumière est dans les couleurs (cage.T) : elle vient de la petite lampe posée sur la table."""
import functools
from cage import *
from cage import T,F_,L_,E_,TOUT_
from raskolnikov import homme
LX6,LY6=252.,816.                                               # la flamme
def ton(x,y):
    """Le papier peint : quatre valeurs, de la lampe vers la nuit. (fond, fleur)"""
    d=math.hypot(x-LX6,(y-LY6)*1.04); return 3 if d<350 else 2 if d<720 else 1 if d<980 else 0
FD=((T(BB,1),'rgb(29,23,26)'),(T(O3,1),'rgb(56,41,38)'),(T(O3),'rgb(134,99,44)'),(T(O2),'rgb(176,134,46)'))
@functools.lru_cache(None)
def mur():
    s=TOUT_(FD[0][0])+''.join(E_(LX6,LY6,r,r/1.04,FD[n][0]) for r,n in ((980,1),(720,2),(350,3)))
    for i in range(-26,44):
        for j in range(-22,34):
            x,y=30+i*58+(j%2)*29,40+j*68; s+=fleur(x,y,2.05,FD[ton(x,y)][1])
    # la pente du toit : elle traverse toute l'image, d'un bord à l'autre et au-delà
    C=560.; P=lambda e: [(-1900,C+1900+e),(2300,C-2300+e)]
    s+=F_([*P(0),(2300,-4000),(-1900,-4000)],T(N1,0))+''.join(L_(P(-e),T(N0,0),7) for e in range(110,2600,118))
    s+=F_([*P(118),*P(0)[::-1]],T(AU,1))+L_(P(118),T(O3),6)+L_(P(30),T(N0,0),4)+L_(P(76),T(N1,1),3)
    # deux feuilles épinglées
    for x,y,r in ((1330,520,6),(1370,700,-5)): s+=f'<g transform="translate({x} {y}) rotate({r})">'+F_([(-42,-54),(42,-54),(42,54),(-42,54)],T(O1 if y>600 else O2))+''.join(L_([(-28,-34+q*17),(26 if q%3 else 4,-34+q*17)],T(BR),2.6) for q in range(5))+E_(0,-46,4,4,T(RO))+'</g>'
    return s
def livre(x,y,w,h,c,l,R):
    """Un livre couché, le dos vers nous ; (x,y) : son coin bas gauche."""
    if c==IV: return F_([(x,y-h),(x+w,y-h),(x+w,y),(x,y)],T(BR,l))+F_([(x+5,y-h+5),(x+w,y-h+5),(x+w,y-5),(x+5,y-5)],T(IV,l))+''.join(L_([(x+12,y-h+5+q),(x+w-3,y-h+5+q)],T(O2,l),1.6) for q in range(6,int(h)-10,6))
    return F_([(x+4,y-h),(x+w-4,y-h),(x+w,y-h+5),(x+w,y-5),(x+w-4,y),(x+4,y),(x,y-5),(x,y-h+5)],T(c,l))+''.join(F_([(x+a,y-h),(x+a+7,y-h),(x+a+7,y),(x+a,y)],T(O2 if c in (RO,RB) else O3,l)) for a in (18,w-25))+F_([(x+w*.36,y-h*.68),(x+w*.64,y-h*.68),(x+w*.64,y-h*.32),(x+w*.36,y-h*.32)],T(O2 if c in (RO,RB) else O3,l))
YT=1010.
def table(t): return g('translate(-140 0)',table_(t))
def table_(t):
    """La table, d'un bord à l'autre ; les livres, la lampe, sa page, la plume qui écrit."""
    s=F_([(-2200,YT-22),(3200,YT-22),(3200,YT+26),(-2200,YT+26)],T(BR,1))+F_([(-60,YT-22),(980,YT-22),(1080,YT+26),(-150,YT+26)],T(O3))+F_([(180,YT-22),(660,YT-22),(720,YT+26),(130,YT+26)],T(O2))
    s+=F_([(-2200,YT+26),(3200,YT+26),(3200,YT+58),(-2200,YT+58)],T(BB,1))+L_([(-150,YT+27),(1080,YT+27)],T(O1),4)+F_([(-2200,YT+58),(3200,YT+58),(3200,4200),(-2200,4200)],T(N1,0))+F_([(-2200,YT+58),(3200,YT+58),(3200,YT+84),(-2200,YT+84)],T(N0,0))
    R=random.Random(5); y=YT-2
    for w,h,c,dx in ((214,40,RB,0),(196,34,IV,10),(206,44,AU,-4),(182,32,RO,14),(190,36,IV,2),(168,40,BR,16),(176,30,RB,6)): s+=livre(110+dx,y,w,h,c,2 if y>YT-190 else 2,R); y-=h
    y=YT-2
    for w,h,c,dx in ((210,40,RO,0),(188,34,IV,12),(196,36,AU,2)): s+=livre(1010+dx,y,w,h,c,2,R); y-=h
    # la lampe : un pied noir, un verre, une flamme
    x=LX6+140; s+=E_(x,YT-6,56,9,T(N0,0))+S([(x-46,YT-8,1),(x-34,YT-26),(x-12,YT-40),(x-10,YT-66),(x-40,YT-86),(x-44,YT-112),(x-22,YT-128,1),(x+22,YT-128,1),(x+44,YT-112),(x+40,YT-86),(x+10,YT-66),(x+12,YT-40),(x+34,YT-26),(x+46,YT-8,1)],T(N0,0))+F_([(x-22,YT-140),(x+22,YT-140),(x+22,YT-126),(x-22,YT-126)],T(O3,1))
    f=5*math.sin(5.3*t)+3*math.sin(9.1*t+1); s+=S([(x-18,YT-140,1),(x-34,YT-176),(x-30,YT-214),(x-15,YT-250),(x-14,YT-300,1),(x+14,YT-300,1),(x+15,YT-250),(x+30,YT-214),(x+34,YT-176),(x+18,YT-140,1)],T(O1))+S([(x-9,YT-144,1),(x-17,YT-172),(x-7,YT-204),(x+f*.5,YT-240-f,1),(x+9,YT-200),(x+17,YT-170),(x+9,YT-144,1)],T(IV))
    # la page et la plume
    s+=F_([(470,YT-14),(640,YT-12),(650,YT+16),(440,YT+14)],T(IV))+''.join(L_([(488-q*8,YT-7+q*6),(622+q*4,YT-6+q*6)],T(BR),2) for q in range(3))
    px=556-34*math.sin(1.3*t)+4*math.sin(17*t); py=YT-1+2*math.sin(17*t+1); ec=1-lisse_(17.2,17.7,t); px=556-ec*(34*math.sin(1.3*t)+4*math.sin(17*t)); py=YT-1+2*ec*math.sin(17*t+1); s+=f'<g transform="translate({px:.1f} {py:.1f}) rotate({12+3*ec*math.sin(17*t):.1f})">'+S([(0,0,1),(16,-40),(20,-96),(6,-170,1),(-14,-120),(-14,-60)],T(O1))+L_([(0,0),(6,-150)],T(BR),2.6)+'</g>'
    return s
lisse_=lambda a,b,t: (lambda u: u*u*(3-2*u))(min(1.,max(0.,(t-a)/(b-a))))
def lui(t):
    """Penché sur sa page, tourné vers sa lampe ; il ne relève pas la tête : seule son ombre se redresse."""
    n=.8*math.sin(1.6*t); return au(528,YT+76*6.2,6.2,homme(90,4,m=0.,tete=15+n,torse=38+.5*n),sx=-1)
TCH=18.98                                                       # le chapeau se pose, sur « Napoléon »
TX,TY=804.,520.                                                 # le milieu du crâne de l'ombre, une fois redressée ; le chapeau est centré dessus
CHX,CHY=TX,TY-82.                                               # la cocarde, une fois le chapeau posé : c'est là que plonge la caméra
def choc(t): return math.exp(-9*(t-TCH))*math.cos(24*(t-TCH)) if t>TCH else 0.
def son_ombre(t):
    """Son ombre, une vraie : le papier peint se voit au travers. D'abord la sienne, courbée, pâle ; puis elle se redresse toute seule, grandit, fonce."""
    u=lisse_(16.3,18.35,t); n=(1-u)*.8*math.sin(1.6*t); k=mix(7.6,8.8,u); x=mix(800,790,u); y=YT+mix(76*7.6,640,u)+10*choc(t); o=mix(.36,.60,u)
    s=g(f'translate({x:.1f} {y:.1f}) scale({-k:.3f} {k*(1-.018*choc(t)):.3f})',homme(90,4,m=0.,tete=mix(15+n,-5,u),torse=mix(38+.5*n,3,u),traits=0,encre='#000000')).replace('#000000','#260e12')+(epaules(x,y,k,lisse_(17.0,18.35,t)) if t>17 else '')
    return f'<g opacity="{o:.3f}">{s}</g>'
def epaules(x,y,k,u):
    """En se redressant, l'ombre prend des épaules : la carrure de l'Empereur."""
    q=lambda dx,h: (x+dx*u*k,y-h*k); return S([(*q(-6,106),1),q(-13,100),q(-24,95),q(-30,84),q(-33,60),(*q(-36,-20),1),(*q(38,-20),1),q(35,60),q(32,86),q(25,97),q(14,102),(*q(8,107),1)],'#260e12')
def chapeau(t):
    """Le bicorne, d'un seul dessin, symétrique autour de sa cocarde : deux cornes basses, le bord relevé devant, un galon d'or, la ganse. Il tombe droit et coiffe l'ombre."""
    a,b=18.42,TCH
    if t<a: return ''
    u=min(1,(t-a)/(b-a)); y=-1500*(1-u*u)+12*choc(t); r=5*(1-u)*math.sin(9*(1-u))+1.6*choc(t); M=lambda P: P+[(-q[0],*q[1:]) for q in P[::-1] if q[0]]
    fond=M([(-318,66,1),(-296,26),(-236,4),(-176,-40),(-116,-104),(-52,-138),(0,-145)]); bas=[(200,74),(120,56),(0,50),(-120,56),(-200,74)]
    s=S(fond+bas,T(N0,0))
    relief=M([(-300,58,1),(-270,28),(-214,12),(-150,-30),(-94,-86),(-40,-112),(0,-117)]); s+=S(relief+[(190,56),(110,34),(0,27),(-110,34),(-190,56)],'rgb(44,34,36)')
    g0=M([(-309,62,1),(-280,27),(-224,8),(-162,-35),(-104,-96),(-46,-126),(0,-132)]); g1=M([(-296,57,1),(-268,33),(-212,17),(-148,-24),(-92,-80),(-40,-105),(0,-110)]); s+=S(g0+[(q[0],*q[1:]) for q in g1[::-1]],T(O2))
    s+=F_([(-7,-22),(7,-22),(7,30),(-7,30)],T(O2))+E_(0,32,11,11,T(O1))+cocarde(0,0,47)
    return g(f'translate({CHX:.1f} {CHY+y:.1f}) rotate({r:.2f} 0 60) scale(.78 {.78*(1-.05*choc(t)):.3f})',s)
def cocarde(x,y,r,n=9):
    """Un ruban rouge plissé ; un pli passe exactement par la verticale, un peu à gauche du milieu : on y retrouve celui de l'abat-jour."""
    s=E_(x,y,r+4,r+4,T(N0,0))+E_(x,y,r,r,T(RO))
    for i in range(n): a=math.pi/2+2*math.pi*i/n; b=a+math.pi/n; s+=F_([(x,y),(x+r*math.cos(a),y-r*math.sin(a)),(x+r*1.02*math.cos((a+b)/2),y-r*1.02*math.sin((a+b)/2)),(x+r*math.cos(b),y-r*math.sin(b))],T(RB))
    return s
# ---------------------------------------------- la lucarne, vue du toit
OUV=(396.,772.,644.,1002.)                                      # l'ouverture, dans les points de la planche 5
def lucarne(t=0):
    """La façade de la lucarne, percée ; les deux battants sont ouverts vers l'extérieur."""
    x0,y0,x1,y1=OUV; xm=(x0+x1)/2; s=''
    s+=f'<path fill-rule="evenodd" fill="{T(AU,1)}" d="M{x0-44} {y1+46}V{y0-26}L{xm} {y0-160}L{x1+44} {y0-26}V{y1+46}ZM{x0} {y0}V{y1}H{x1}V{y0}Z"/>'
    s+=''.join(L_([(a,y0-14),(a,y1+40)],T(N1,1),3) for a in (x0-30,x1+30))+E_(xm,y0-84,21,21,T(N0,0))+''.join(L_([(xm-15,y0-84+q),(xm+15,y0-84+q)],T(AU,1),3) for q in (-8,0,8))
    s+=f'<path fill-rule="evenodd" fill="{T(N0,0)}" d="M{x0-11} {y1+4}V{y0-11}H{x1+11}V{y1+4}ZM{x0} {y0}V{y1}H{x1}V{y0}Z"/>'
    for a,sg in ((x0-4,-1),(x1+4,1)):                         # les battants, vus de biais
        q=lambda u,y: (a+sg*50*u,y+(8 if y<900 else 12)*u*(-1 if y<900 else 1)); s+=F_([q(0,y0-4),q(1,y0-4),q(1,y1),q(0,y1)],T(N0,0))
        for h0,h1 in ((y0+8,y0+68),(y0+80,y0+144),(y0+156,y1-12)): s+=F_([q(.16,h0),q(.86,h0),q(.86,h1),q(.16,h1)],T(BB if sg<0 else BR,1))+F_([q(.16,h1),q(.16,h1-30),q(.5,h0),q(.8,h0)],T(BR if sg<0 else O3,1))
    s+=F_([(x0-34,y1),(x1+34,y1),(x1+40,y1+15),(x0-40,y1+15)],T(O2))+F_([(x0-40,y1+15),(x1+40,y1+15),(x1+40,y1+21),(x0-40,y1+21)],T(N0,0))
    s+=F_([(xm,y0-190),(x1+82,y0-16),(x1+82,y0+14),(xm,y0-156),(x0-82,y0+14),(x0-82,y0-16)],T(N0,0))+L_([(xm,y0-189),(x1+82,y0-15),(x1+82,y0+12)],T(O2),5)
    return s
