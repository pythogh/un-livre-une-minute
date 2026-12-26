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
def soleil_piece(face=1,w=1.):
    from rouble import piece
    return (el(SX+5,SY-3,SR+7,SR+7,J8) if abs(w)>.995 else '')+piece(face,SX,SY,SR+1,w)
def deux_b(face=1,w=1.):
    """face 1 : sur « argent », le rouble. face 0 : sur « une idée », la pièce s'est retournée, c'est son profil au bicorne."""
    s,c=monde(0); L=ville4(3.); s+=soleil_piece(face,w)+L['saule']; yb=lambda x: float(np.interp(x,[-20,200,420,1100],[1250,1262,1320,1420]))
    s+=S([(-20,1250,1),(200,1262),(420,1320),(620,1420,1),(-20,1420,1)],NR)+herbes(yb,[random.Random(i).uniform(-10,520) for i in range(70)],random.Random(6),30,110)
    return s,c,O(SX,SY,418)+Z((-20,761),(1100,761),(1100,1400),(-20,1400))
def entre_b1():
    s,c=monde(90); a,b,d=piece_(2.7,648,560); s+=soleil_piece(); return s+a,c+b,Z((0,0),(1080,0),(1080,1360),(0,1360))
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
