"""Plan 2, nouvelles idées (images fixes, 26 décembre au soir). python3 plan2.py : plan2-tete.jpg, plan2-piece.jpg, et une feuille par idée avec les raccords (plan2-tete-raccords.jpg, plan2-piece-raccords.jpg).
A « Dans sa tête » : on avance droit sur lui ; sa tête vient se poser autour du soleil. Dehors, dans le noir, l'argent tombe ; dedans, l'idée : lui, en bicorne.
B « Le soleil est une pièce » : on avance vers la fenêtre ; le soleil est un rouble ; son reflet montre l'autre face, le profil au bicorne."""
import sys; sys.argv=['x']
from passages import *
import passages as PA
from scipy.interpolate import PchipInterpolator as _P
from scipy.ndimage import gaussian_filter1d
def points(z): n=[float(v) for v in re.findall(r'-?[\d.]+',re.search(r'd="([^"Z]*)Z',z)[1])]; return np.array(list(zip(n[::2],n[1::2])))
def rond(P,sig=5,n=900):
    """Le contour d'une silhouette, adouci pour être vu en très gros."""
    P=np.vstack([P,P[:1]]); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; u=np.linspace(0,d[-1],n,endpoint=False); Q=np.c_[np.interp(u,d,P[:,0]),np.interp(u,d,P[:,1])]; return gaussian_filter1d(Q,sig,axis=0,mode='wrap')
VISAGE=[(-11.3,-129.2),(-11.9,-127.6),(-12.3,-126.2),(-11.7,-125.),(-11.8,-124.2),(-13.6,-122.),(-15.3,-120.3),(-15.,-119.5),(-12.9,-119.),(-12.9,-118.5),(-13.5,-117.7),(-12.5,-117.1),(-13.1,-116.3),(-12.1,-115.4),(-12.1,-114.7),(-12.9,-113.5),(-12.3,-112.2),(-10.4,-111.4),(-7.6,-111.),(-7.1,-109.6)]
@functools.lru_cache(None)
def buste():
    """Le profil du modèle, vu de très près : ses cheveux, sa nuque, son col ; le front, le nez, la bouche et le menton sont redessinés."""
    Q=rond(points(homme(-90,5,torse=45)),5,2400); d=lambda a,b: int(np.argmin(np.hypot(Q[:,0]-a,Q[:,1]-b))); a,b=d(-11.4,-129.6),d(-7.8,-108.6); n=len(Q)
    def arc(i,j): return Q[i:j+1] if i<=j else np.vstack([Q[i:],Q[:j+1]])
    A=arc(b,a); A=A if A[:,0].max()>5 else arc(a,b)[::-1]                      # le grand tour : par la nuque
    V=_P(range(len(VISAGE)),np.array(VISAGE))(np.linspace(0,len(VISAGE)-1,320)); return rond(np.vstack([A,V]),2.2,2400)
def tete(x,y,k): return 'M'+'L'.join(f'{a*k+x:.1f} {b*k+y:.1f}' for a,b in buste())+'Z'
def en(s,cx,cy,z): return g(f'translate({cx} {cy}) scale({s}) translate({-cx} {-cy})',z)
def monde(mo,t=3.):
    L=ville4(t); s=L['ciel']+L['nuages']+T_(0,mo,clip(rect(-20,-260,1100,762),toits3())+tr('M-20 761H1100',J3,4)+mer(5.))+L['oiseaux']
    return s,O(SX,SY,216)+Z((600,761+mo),(824,761+mo),(960,1400),(470,1400))
def piece_(s=1,cx=0,cy=0,elle=1,lui=1):
    """La chambre du plan 1, agrandie autour d'un point : on avance."""
    m=mur1()+rideau1(.9,-1)+rideau1(.9,1)+HAUT1(); f=plancher()+tapis(); q=lambda z: en(s,cx,cy,z)
    h=au(770,1222,3.7,ombre(yaw=-90,vers=(.25,-1),long=.7,op=.7)+g('translate(10.5 -84) rotate(-9) scale(1.12)',hache())+homme(-90,5)); v=au(XV,YV,KV,ombre_f()+usuriere_(-70,24))
    return q(m+f+(v if elle else '')+(h if lui else '')),q(noir(m)+rect(0,0,0,0)+p(rect(-400,1072,1500,1700),NN)+O(566,1204,392,112)),q(blanc(m)+p(rect(-400,1072,1500,1700),BL))
def un():
    s,c=monde(190); a,b,d=piece_(); return s+a,c+b,Z((0,0),(1080,0),(1080,1360),(0,1360))
# ------------------------------------------------ A : dans sa tête
def homme_b(x=668,b=1): return au(x,945,2.15,homme(-28,4)+(bicorne(k=.082) if b else ''))
def pluie(n=64,x0=-40,x1=1120):
    """L'argent tombe : des roubles de face, de biais, sur la tranche ; gros devant, petits derrière."""
    R=random.Random(23); o=[]; s=''
    for i in range(4000):
        u=R.random()**1.5; r=13+44*u; x=R.uniform(x0,x1); y=R.uniform(-40,1400)
        if all(math.hypot(x-a,y-b)>(r+q)*1.25 for a,b,q,_ in o): o.append((x,y,r,R.uniform(.22,1)))
        if len(o)>=n: break
    for x,y,r,f in sorted(o,key=lambda q:q[2]): s+=g(f'rotate({(x*7+y*3)%80-40:.0f} {x:.0f} {y:.0f})',piece4(x,y,r,J1 if r>30 else J2,f))
    return s
def fond_a():
    """Autour de lui, la nuit : le papier rouge de la chambre, à peine éclairé."""
    s=bloc(-20,-20,1140,1420,RS,a=0)
    for j in range(16):
        for i in range(12): s+=tulipe(i*104+(52 if j%2 else 0)-20,j*92+40,1.7,RD)
    return s
def deux_a(k=22.5,x=716.,ytop=404.+122*27.,chapeau=1,nu=0):
    d=tete(x,404+122*k,k); w,c=monde(0); w+=S([(-20,960,1),(300,940),(560,944),(700,950),(860,944),(1100,956,1),(1100,1420,1),(-20,1420,1)],NR)+herbes(lambda a:950,[random.Random(i).uniform(0,1080) for i in range(90)],random.Random(3),20,56)+homme_b(b=chapeau)
    s=fond_a()+pluie()+p(d,J8,J8,26)+clip(d,w); C_=lambda z: clip(d,z)
    return s,C_(c.split('<path')[0]+Z((600,761),(824,761),(850,950),(560,950))),O(560,700,1500) and (Z((0,0),(1080,0),(1080,1360),(0,1360)))
def entre_a1():
    """On avance sur lui : tout sort du cadre, le soleil reste."""
    s,c=monde(120); z=2.5; cx,cy=800,560; a,b,d=piece_(z,cx,cy,lui=0); k=3.7*z; x=(770-cx)*z+cx; y=(1222-cy)*z+cy; d_=tete(x,y,k)
    return s+a+g('scale(1)',pluie(26),.0)+p(d_,NR),c+b+p(d_,NN),Z((0,0),(1080,0),(1080,1360),(0,1360))
def bois(t,x,anime=1):
    PA.XL=x; r=scene4(t); PA.XL=262.; return r
def entre_a2():
    """On entre dans sa tête : son profil sort du cadre, les arbres poussent autour de lui."""
    s,c,e=bois(4.42,668.); k=52; d=tete(690,404+122*k,k); f=p(rect(-20,-20,1120,1400)+d.replace('Z','Z'),NR).replace('<path ','<path fill-rule="evenodd" ')
    return s+f+clip(rect(-20,-20,1120,1400),''),c,e
# ------------------------------------------------ B : le soleil est une pièce
@functools.lru_cache(None)
def lettres(txt,h,ec=0):
    from fontTools.ttLib import TTFont; from fontTools.pens.svgPathPen import SVGPathPen; from fontTools.pens.transformPen import TransformPen
    F=TTFont('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'); G=F.getGlyphSet(); c=F.getBestCmap(); k=h/1493; x=0; o=[]
    for ch in txt: P=SVGPathPen(G); G[c[ord(ch)]].draw(TransformPen(P,(k,0,0,-k,0,0))); w=G[c[ord(ch)]].width*k; o.append((P.getCommands(),x,w)); x+=w+ec
    return o,x-ec
def ligne_(txt,x,y,h,t,ec=0): o,w=lettres(txt,h,ec); return ''.join(T_(x-w/2+a,y,p(d,t)) for d,a,_ in o)
def rouble(face=1):
    """Le soleil, frappé : le cordon, le grènetis, « 1 rouble, 1865 » ; ou l'autre face, son profil au bicorne."""
    s=el(SX+9,SY+12,SR,SR,J5)+el(SX,SY,SR,SR,J0)+''.join(tr(f'M{SX+math.cos(a)*(SR-9):.1f} {SY+math.sin(a)*(SR-9):.1f}L{SX+math.cos(a)*SR:.1f} {SY+math.sin(a)*SR:.1f}',J3,3) for a in [i*math.pi/60 for i in range(120)])
    s+=el(SX,SY,SR-13,SR-13,'none',J3,5)+''.join(el(SX+math.cos(a)*(SR-27),SY+math.sin(a)*(SR-27),4.2,4.2,J2) for a in [i*math.pi/36 for i in range(72)])
    if face:
        s+=ligne_('1',SX,SY+38,176,J3)+ligne_('РУБЛЬ',SX,SY+104,50,J3,7)+ligne_('1865',SX,SY+152,30,J3,6)
        for sg in (-1,1):
            for i in range(5): a=math.radians(90+sg*(100+i*13)); X,Y=SX+math.cos(a)*158,SY+math.sin(a)*158; s+=g(f'translate({X:.1f} {Y:.1f}) rotate({math.degrees(a)+(90 if sg>0 else -90)+sg*24:.1f})',S([(0,0,1),(-6,-15),(0,-32,1),(6,-15)],J2))
    else: s+=clip(f'M{SX-184} {SY}a184 184 0 1 0 368 0a184 184 0 1 0 -368 0Z',p(tete(SX+6,SY+121*9.6,9.6),J8)+profil_bicorne(SX+6,SY+121*9.6,9.6))
    return s
def profil_bicorne(x,y,k): return au(x-.8*k,y-1.5*k,k,g('translate(0 -129.5) scale(.9 1.12) translate(0 129.5)',bicorne(k=.074)))
def deux_b(face=1):
    """face 1 : sur « argent », le rouble. face 0 : sur « une idée », la pièce s'est retournée, c'est son profil au bicorne."""
    s,c=monde(0); L=ville4(3.); s+=el(SX,SY,SR+8,SR+8,J8)+rouble(face)+L['saule']; yb=lambda x: float(np.interp(x,[-20,200,420,1100],[1250,1262,1320,1420]))
    s+=S([(-20,1250,1),(200,1262),(420,1320),(620,1420,1),(-20,1420,1)],NR)+herbes(yb,[random.Random(i).uniform(-10,520) for i in range(70)],random.Random(6),30,110)
    return s,c,O(SX,SY,418)+Z((-20,761),(1100,761),(1100,1400),(-20,1400))
def entre_b1():
    s,c=monde(90); a,b,d=piece_(2.7,648,560); s+=el(SX,SY,SR+8,SR+8,J8)+rouble(1); return s+a,c+b,Z((0,0),(1080,0),(1080,1360),(0,1360))
def entre_b2():
    PA.lui4_=PA.lui4; PA.lui4=lambda t:('','',''); r=scene4(4.42); PA.lui4=PA.lui4_; return r
def im(q): return cv2.cvtColor(rend_nuit(None,*q),cv2.COLOR_RGB2BGR)
if __name__=='__main__':
    U=im(un())
    for n,F in (('tete',(entre_a1,deux_a,entre_a2,lambda: bois(6.2,668.))),('piece',(entre_b1,deux_b,lambda: deux_b(0),lambda: scene4(6.2)))):
        I=[U]+[im(f()) for f in F]; cv2.imwrite(f'{SORTIE}/plan2-{n}.jpg',I[2],[1,94]); h=lambda a,w: cv2.resize(a,(w,w*1360//1080),interpolation=cv2.INTER_AREA)
        W=[620,420,620,420,620]; o=np.full((781,sum(W)+40,3),255,'uint8'); x=0
        for a,w in zip(I,W): b=h(a,w); y=(781-b.shape[0])//2; b=b[:781]; o[max(0,y):max(0,y)+b.shape[0],x:x+w]=b; x+=w+10
        cv2.imwrite(f'{SORTIE}/plan2-{n}-raccords.jpg',o,[1,93])
