"""Le rouble d'argent de 1865 (Saint-Pétersbourg), redessiné dans le style de l'épisode, d'après les descriptions du vrai :
revers : la couronne impériale, РУБЛЬ, un ornement et son point, 1865, С.П.Б. ; une branche de laurier à gauche, une de chêne à droite, nouées d'un ruban ; un bord denté.
avers : la légende « ЧИСТАГО СЕРЕБРА 4 ЗОЛОТНИКА 21 ДОЛЯ » (orthographe d'époque), sa fleur, la tresse ; à la place de l'aigle, c'est lui, coiffé du chapeau de Napoléon.
Tout est dans un repère de rayon 100. Caractères : Old Standard (OFL), d'après les fontes russes du XIXe siècle. python3 rouble.py : rouble-faces.jpg."""
import sys; sys.argv=['x'] if __name__!='__main__' else sys.argv
from passages import *
from fontTools.ttLib import TTFont; from fontTools.pens.svgPathPen import SVGPathPen; from fontTools.pens.transformPen import TransformPen
PO=Path(__file__).resolve().parent/'polices'
@functools.lru_cache(None)
def fontes(): return [(f,f.getGlyphSet(),f.getBestCmap()) for f in (TTFont(PO/f'old-standard-tt-{n}-700-normal.woff2') for n in ('cyrillic','latin'))]
@functools.lru_cache(None)
def glyphe(ch,h):
    """(tracé, largeur) d'un caractère, pour une hauteur de capitale h ; l'origine est sur la ligne, à gauche."""
    for f,G,c in fontes():
        if ord(ch) in c:
            cap=getattr(f['OS/2'],'sCapHeight',0) or .7*f['head'].unitsPerEm; k=h/cap; P=SVGPathPen(G,ntos=lambda v:f'{v:.2f}'); G[c[ord(ch)]].draw(TransformPen(P,(k,0,0,-k,0,0))); return P.getCommands(),G[c[ord(ch)]].width*k
    return '',h*.36
def mot(txt,y,h,ec=0,q=None):
    L=[glyphe(c,h) for c in txt]; w=sum(a for _,a in L)+ec*(len(L)-1); x=-w/2; s=''
    for d,a in L: s+=T_(x,y,p(d,OR)) if d else ''; x+=a+ec
    return s
OR=J3
def releve(s,dx=.75,dy=.95):
    """Frappé en relief : le côté sombre, puis le métal."""
    return T_(dx,dy,re.sub(r'#[0-9a-fA-F]{6}',J5,s))+s
def pol(a,r): a=math.radians(a); return r*math.cos(a),r*math.sin(a)
def en_(x,y,a,z,k=1): return g(f'translate({x:.2f} {y:.2f}) rotate({a:.1f}) scale({k:.3f})',z)
# ------------------------------------------------ les branches
def laurier(l,w): return S([(0,0,1),(l*.28,-w*.85),(l*.62,-w*.72),(l,0,1),(l*.62,w*.72),(l*.28,w*.85)],OR)+tr(f'M{l*.1:.1f} 0H{l*.86:.1f}',J0,.55)
def chene(l,w):
    """Une feuille de chêne : quatre lobes ronds de chaque côté."""
    H=[(0,-.10),(.08,-.34),(.17,-.62),(.26,-.56),(.31,-.26),(.36,-.62),(.46,-1.),(.56,-.88),(.60,-.36),(.66,-.66),(.75,-.82),(.83,-.60),(.86,-.28),(.94,-.34)]
    return S([(a*l,b*w) for a,b in H]+[(l,0)]+[(a*l,-b*w) for a,b in H[::-1]],OR)+tr(f'M{l*.02:.1f} 0H{l*.88:.1f}',J0,.55)
def gland(l): return el(l*.62,0,l*.40,l*.25,OR)+S([(l*.12,-l*.24),(l*.40,-l*.30),(l*.44,0),(l*.40,l*.30),(l*.12,l*.24),(0,0)],OR)+tr(f'M{l*.46:.1f} {-l*.26:.1f}V{l*.26:.1f}',J0,.5)
def branche_(sg):
    """La tige suit le bord, du nœud (en bas) jusqu'à côté de la couronne ; les feuilles montent avec elle."""
    A=np.linspace(98,214,9) if sg<0 else np.linspace(82,-34,9); s='M'+'L'.join('%.2f %.2f'%pol(a,71) for a in np.linspace(A[0],A[-1],40)); s=p(s,'none',OR,1.7)
    for i,a in enumerate(A):
        x,y=pol(a,71); t=a+(90 if sg<0 else -90); u=i/8; l=17.5-3.5*u
        for d in ((-38,38) if i<8 else (-26,14)):
            s+=en_(x,y,t+d,laurier(l,3.5) if sg<0 else chene(l+.8,5.2))
        if i<8:
            b=(a+A[i+1])/2; X,Y=pol(b,71+(5.4 if i%2 else -5.4)); s+=el(X,Y,1.7,1.7,OR)+tr(f'M{X:.1f} {Y:.1f}L%.1f %.1f'%pol(b-(4 if sg<0 else -4),71),OR,.8) if sg<0 else (en_(*pol(b,71),t+(70 if i%2 else -70),gland(8.5)) if i in (1,4,6) else '')
    if sg<0: x,y=pol(A[-1],71); s+=en_(x,y,A[-1]+90,laurier(13,3))
    return s
def noeud():
    """Le ruban : deux boucles, deux pans fourchus."""
    s=''
    for sg in (-1,1):
        q=lambda P: [(sg*a,b,*r) for a,b,*r in P]
        s+=S(q([(1,71,1),(6,65.5),(13,64.5),(15.5,68.5),(12,73),(5,73.5),(1,72,1)]),OR)+S(q([(5,70.5),(8.5,67.6),(12,67.4),(12.6,69.3),(9.5,71.3)]),J0)
        s+=S(q([(1,71.5,1),(5,75),(9,81),(15,83.5,1),(12.3,85.2,1),(13.2,88,1),(6.5,84.6),(2,77.5),(0,73,1)]),OR)
    return s+el(0,71.4,3.1,3.4,OR)+tr('M-1.4 69.6V73.2M1.4 69.6V73.2',J0,.5)
# ------------------------------------------------ la couronne impériale
def couronne():
    """Deux mitres ajourées, l'arc de feuilles de chêne au milieu, le rubis et sa croix, le bandeau de pierres, les deux rubans."""
    s=''
    for sg in (-1,1):
        q=lambda P: [(sg*a,b,*r) for a,b,*r in P]
        s+=S(q([(2.6,-51,1),(3.4,-60),(6.8,-67.5),(12.2,-69.5),(17.3,-65.5),(18.4,-58.5),(15.4,-51,1)]),OR)
        s+=S(q([(5.4,-52.8),(5.8,-60),(8.4,-65.3),(12.1,-66.8),(15.2,-63.8),(15.8,-58.4),(13.8,-52.8)]),J0)
        for a,b,c,d in ((6.2,-59,15.2,-65),(6.0,-54,16,-60.5),(9.5,-52.5,16,-56.5),(6.6,-63.5,14.4,-53),(9,-66,15.7,-57)): s+=tr(f'M{sg*a} {b}L{sg*c} {d}',OR,.7)
        s+=''.join(el(sg*a,b,.95,.95,OR) for a,b in ((9,-60.2),(12.2,-62.4),(10.2,-56),(13.4,-57.6)))
        s+=S(q([(15,-49.5,1),(21,-52.5),(26.5,-50),(31,-51.5,1),(29.8,-48.8),(32.2,-46.6,1),(26,-46.2),(21,-48.8),(15.4,-45.6,1)]),OR)
    s+=S([(-2.6,-51,1),(-3.1,-62),(-2.2,-72),(0,-73.6),(2.2,-72),(3.1,-62),(2.6,-51,1)],OR)+''.join(el(0,y,1.25,1.1,J0) for y in (-54,-58,-62,-66,-70))
    s+=S([(-16.4,-51.4,1),(0,-53),(16.4,-51.4,1),(15.8,-45,1),(0,-46.8),(-15.8,-45,1)],OR)+''.join(D([(x-1.7,-49.3+abs(x)*.05),(x,-51.1+abs(x)*.05),(x+1.7,-49.3+abs(x)*.05),(x,-47.5+abs(x)*.05)],J0) if i%2 else el(x,-49.3+abs(x)*.05,1.15,1.15,J0) for i,x in enumerate(range(-12,13,4)))
    return s+el(0,-75.6,2.2,2.2,OR)+D([(-.75,-77),(-.75,-79.6),(-2.7,-79.6),(-2.7,-81.1),(-.75,-81.1),(-.75,-83.2),(.75,-83.2),(.75,-81.1),(2.7,-81.1),(2.7,-79.6),(.75,-79.6),(.75,-77)],OR)
def ornement(y):
    s=el(0,y,1.35,1.35,OR)
    for sg in (-1,1): s+=S([(sg*3.4,y,1),(sg*8,y-1.7),(sg*15,y-.9),(sg*23,y,1),(sg*15,y+.9),(sg*8,y+1.7)],OR)+tr(f'M{sg*4.5} {y}q{sg*2.5} {-4.2} {sg*6} {-2.6}M{sg*4.5} {y}q{sg*2.5} {4.2} {sg*6} {2.6}',OR,.8)
    return s
# ------------------------------------------------ le flan
def flan(n=100):
    """La tranche, le listel, les dents, la lumière qui tourne sur le bord."""
    s=el(2.6,3.6,100,100,J8)+el(1.8,2.5,100,100,J5)+el(0,0,100,100,J1)+el(0,0,97.6,97.6,J3)+el(0,0,96.6,96.6,J0)
    s+=''.join(D([pol(a-1.02,96.8),pol(a+1.02,96.8),pol(a+.8,91.6),pol(a-.8,91.6)],J3) for a in [i*360/n for i in range(n)])
    c='M%.2f %.2f'%pol(-28,89.6)+'A89.6 89.6 0 0 1 %.2f %.2f'%pol(128,89.6); return s+el(0,0,90.4,90.4,'none',J3,.55)+p(c,'none',J1,1.6)
def revers(): return flan()+releve(branche_(-1)+branche_(1)+noeud()+couronne()+mot('РУБЛЬ',-13,18,1.2)+ornement(-3.6)+mot('1865',21.5,17,1.6)+mot('С.П.Б.',38,8.6,1.1))
def legende(txt,r,h,a0,a1):
    """Le texte tourne avec le bord, la tête des lettres dehors ; il remplit exactement l'arc."""
    L=[glyphe(c,h) for c in txt]; w=[a for _,a in L]; tot=math.radians(a1-a0)*r; ec=(tot-sum(w))/(len(L)-1); x=0; s=''
    for d,a in L:
        q=a0+math.degrees((x+a/2)/r); X,Y=pol(q,r); s+=en_(X,Y,q+90,T_(-a/2,0,p(d,OR))) if d else ''; x+=a+ec
    return s
def tresse(r=69.5,n=64): return ''.join(en_(*pol(i*360/n,r),i*360/n+90+32,el(0,0,3.3,1.25,OR)) for i in range(n))+el(0,0,r+2.9,r+2.9,'none',OR,.6)+el(0,0,r-2.9,r-2.9,'none',OR,.6)
def fleur(x,y,r): return ''.join(en_(x,y,i*45,S([(0,0,1),(r*.5,-r*.24),(r,0),(r*.5,r*.24)],OR)) for i in range(8))+el(x,y,r*.24,r*.24,J0)
CHAP=[(-23.6,2.9),(-22.9,.6),(-19.6,-2.6),(-15.8,-7.2),(-12.2,-13.6),(-8.6,-18.8),(-4.6,-21.6),(0,-22.4)]     # 47 de large, 25 de haut : les mesures des vrais
AVANT=[(-22.6,2.0),(-18.6,-.2),(-14.2,-3.8),(-10.2,-9.2),(-6.,-12.8),(0,-14.2)]
def chapeau_n(x=0,y=0,k=1,a=0,fil=J3):
    """Le petit chapeau de Napoléon, porté en bataille : large, deux cornes basses, le bord arrière haut, le bord avant plus bas ; ni plume ni galon, une ganse et sa cocarde."""
    m=lambda P: P+[(-u,v) for u,v in P[-2::-1]]; s=S([(u,v,1) if i in (0,len(CHAP)*2-2) else (u,v) for i,(u,v) in enumerate(m(CHAP))]+[(21.6,4.2),(15,2.0),(7.6,.2),(0,-.3),(-7.6,.2),(-15,2.0),(-21.6,4.2)],J8)
    P=m(AVANT); s+=p('M'+'L'.join(f'{u:.2f} {v:.2f}' for u,v in lisse_pts(P)),'none',fil,.55)
    s+=tr('M4.3 -4.2L5.9 -11.6',fil,1.15)+el(5.9,-11.2,2.75,2.75,J0)+el(5.9,-11.2,2.05,2.05,RD)+el(5.9,-11.2,.95,.95,J8)
    return g(f'translate({x:.2f} {y:.2f}) rotate({a}) scale({k:.4f})',s)
def lisse_pts(P,n=60): 
    q=np.array(P); t=np.arange(len(q)); return list(zip(*[_P(t,q[:,j])(np.linspace(0,len(q)-1,n)) for j in (0,1)]))
from scipy.interpolate import PchipInterpolator as _P
def avers():
    """Lui, de profil, sous le chapeau de l'Empereur, à la place de l'aigle."""
    from plan2 import tete
    k=2.32; x0,y0=1.5,124.3*k-3; b=p(tete(x0,y0,k),J8)+chapeau_n(x0-.9*k,y0-126.6*k,k,-3)
    s=flan()+releve(fleur(*pol(-90,80.5),5)+legende('ЧИСТАГО СЕРЕБРА 4 ЗОЛОТНИКА 21 ДОЛЯ',76.2,9.2,-90+10,270-10)+tresse(),.6,.75)
    return s+clip('M-66 0a66 66 0 1 0 132 0a66 66 0 1 0 -132 0Z',b)
def nu(): return el(0,0,100,100,J0)+el(0,0,98.6,98.6,'none',J1,1.4)      # le soleil, avant la frappe
def piece(face,x,y,r,w=1.):
    """La pièce, posée en (x,y), de rayon r ; w : sa largeur quand elle tourne (1 de face, 0 sur la tranche)."""
    z=(avers,revers,nu)[face](); e=abs(w)
    if e>.995: return g(f'translate({x} {y}) scale({r/100:.4f})',z)
    ep=9.5*math.sqrt(1-e*e); s=''                               # la tranche : cannelée, elle s'épaissit quand la pièce tourne
    s+=el(ep/2,0,100*e+1.6,101.6,J8)+el(ep/2,0,100*e,100,J5)+bloc(-ep/2,-100,ep,200,J5,a=0)
    for i in range(44): q=-math.pi/2+math.pi*(i+.5)/44; X,Y=100*e*math.cos(q),100*math.sin(q); s+=tr(f'M{X-ep/2:.2f} {Y:.2f}h{ep:.2f}',J2,1.5)
    return g(f'translate({x} {y}) scale({r/100:.4f})',s+T_(-ep/2,0,g(f'scale({e:.4f} 1)',z.replace(el(2.6,3.6,100,100,J8)+el(1.8,2.5,100,100,J5),''))))
if __name__=='__main__':
    s=bloc(0,0,1080,1360,J8,a=0); V=Z((0,0),(1080,0),(1080,1360),(0,1360)); F=[cv2.cvtColor(rend_nuit(None,s+piece(f,540,560,470),V,''),cv2.COLOR_RGB2BGR)[20:1100] for f in (1,0)]
    cv2.imwrite(f'{SORTIE}/rouble-faces.jpg',np.hstack(F),[1,94])
