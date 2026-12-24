"""Pistes « la lumière traverse » pour les planches 1 et 2 (images fixes). python3 planches.py"""
import sys,math,random,os; sys.argv=['x']
from pathlib import Path; B=str(Path(__file__).resolve().parents[3]); SORTIE=str(Path(__file__).resolve().parent); sys.path[:0]=[B+'/outils',B+'/livres/11-gary-les-cerfs-volants/affiche']; os.chdir(B)
from commun import *
from lumiere import Cam,halo,poussiere,hachures
import cv2,numpy as np
from marche import figure
from scene import matiere_lecteur
NR='#0c0807'; IV='#f4e6bf'; OC='#e2b64a'; OD='#b9862a'; OF='#6b4a18'; RG='#c8182c'; RF='#7c1220'; RN='#2c0c10'; RX='#1a090b'
MT=matiere_lecteur()
def rend(n,s): im=MT(cv2.cvtColor(image(s),cv2.COLOR_RGB2BGR),0); cv2.imwrite(f'{SORTIE}/{n}.jpg',im,[1,94]); return im
c=Cam(540,560,1100,1.5); Zf=5.
def q4(x0,y0,x1,y1,z=Zf): return [c(x0,y0,z),c(x1,y0,z),c(x1,y1,z),c(x0,y1,z)]
def sol(lum,R,zn=26,w=1.95):
    s=''; z=1.25
    for j in range(zn):
        z1=z*1.062
        if z>=Zf: break
        z1=min(z1,Zf)
        for i in range(13):
            x0=-w+i*.3; mx=x0+.15; s+=D([c(x0+.008,0,z*1.003),c(x0+.292,0,z*1.003),c(x0+.292,0,z1),c(x0+.008,0,z1)],lum(mx,(z+z1)/2,i,j,R))
        z=z1
    return s
def objet(k,r,col,o):
    """Un gage sur l'étagère : montre, chandelier, icône, samovar, coffret, tabatière."""
    if k==0: return el(0,-r*.55,r*.5,r*.55,col)+el(0,-r*.55,r*.34,r*.38,o)+tr(f'M0 {-r*.55}V{-r*.82}M0 {-r*.55}H{r*.18}',col,r*.07)+el(0,-r*1.16,r*.12,r*.12,col)
    if k==1: return D([(-r*.34,0),(-r*.1,-r*.18),(-r*.08,-r*.8),(-r*.24,-r*.9),(r*.24,-r*.9),(r*.08,-r*.8),(r*.1,-r*.18),(r*.34,0)],col)+D([(-r*.09,-r*.9),(r*.09,-r*.9),(r*.09,-r*1.4),(-r*.09,-r*1.4)],o)
    if k==2: return D([(-r*.42,0),(-r*.42,-r*1.0),(0,-r*1.3),(r*.42,-r*1.0),(r*.42,0)],col)+el(0,-r*.72,r*.2,r*.24,o)+D([(-r*.28,-r*.08),(-r*.16,-r*.46),(r*.16,-r*.46),(r*.28,-r*.08)],o)
    if k==3: return S([(-r*.3,0,1),(-r*.2,-r*.2),(-r*.42,-r*.7),(-r*.24,-r*1.05),(0,-r*1.25),(r*.24,-r*1.05),(r*.42,-r*.7),(r*.2,-r*.2),(r*.3,0,1)],col)+tr(f'M{r*.36} {-r*.6}q{r*.3} 0 {r*.24} {-r*.24}M{-r*.4} {-r*.9}q{-r*.3} {r*.1} {-r*.05} {r*.4}',col,r*.09)+tr(f'M{-r*.3} {-r*.98}H{r*.3}',o,r*.06)
    if k==4: return bloc(-r*.6,-r*.62,r*1.2,r*.62,col,a=1)+tr(f'M{-r*.56} {-r*.4}H{r*.56}',o,r*.07)+el(0,-r*.3,r*.09,r*.09,o)
    return el(0,-r*.3,r*.46,r*.3,col)+tr(f'M{-r*.4} {-r*.34}H{r*.4}',o,r*.06)
def murs(graine=3,lum=1.):
    R=random.Random(graine); s=''
    for g_ in (-1,1):
        s+=D([c(g_*1.95,0,Zf),c(g_*1.95,3.4,Zf),c(g_*1.95,3.4,.7),c(g_*1.95,0,.7)],RX)
        for y in (.55,1.15,1.75,2.35,2.95):
            s+=D([c(g_*1.95,y,Zf),c(g_*1.55,y,Zf),c(g_*1.55,y,.7),c(g_*1.95,y,.7)],'#120708')
            z=Zf-.12
            while z>1.15:                                 # du fond vers nous
                x,yy=c(g_*(1.70+R.uniform(-.05,.05)),y+.02,z); r=1100/z*R.uniform(.20,.29); f=max(0,min(1,(z-1.4)/3.4)); k=R.randrange(6)
                b=teinte('#160a0a',OF,.10+.5*f*lum); s+=g(f'translate({x:.1f} {yy:.1f}) scale({.62 if k!=1 else .8} 1)',g(f'translate({-g_*r*.09:.1f} {-r*.03:.1f})',objet(k,r,teinte('#2a1410',OC,.25+.75*f*lum),NR))+objet(k,r,b,teinte('#2a1410',OD,.2+.7*f*lum))); z-=R.uniform(.24,.36)*(z/4)**.5
            s+=D([c(g_*1.55,y,Zf),c(g_*1.55,y-.055,Zf),c(g_*1.55,y-.055,.7),c(g_*1.55,y,.7)],'#3a1713')+tr('M%.1f %.1fL%.1f %.1f'%(*c(g_*1.55,y,Zf),*c(g_*1.55,y,2.2)),OF,3)
        for z in (4.95,3.6,2.6,1.9): s+=D([c(g_*1.55,0,z),c(g_*1.55,3.4,z),c(g_*1.55,3.4,z*.965),c(g_*1.55,0,z*.965)],'#210d0c')+tr('M%.1f %.1fL%.1f %.1f'%(*c(g_*1.55,0,z),*c(g_*1.55,3.4,z)),OF,max(2,12/z))
    return s
def plafond():
    s=D([c(-1.95,3.4,Zf),c(1.95,3.4,Zf),c(1.95,3.4,.7),c(-1.95,3.4,.7)],'#100707'); z=Zf
    while z>1.5: s+=D([c(-1.95,3.4,z),c(1.95,3.4,z),c(1.95,3.2,z),c(-1.95,3.2,z)],'#23100e')+tr('M%.1f %.1fL%.1f %.1f'%(*c(-1.95,3.2,z),*c(1.95,3.2,z)),'#4a2415',max(2,10/z)); z*=.78
    return s
SER=(.32,1.18)                                            # la serrure, sur la porte du fond
def trou(x,y,k,col): return el(x,y,k,k,col)+D([(x-k*.42,y+k*.6),(x+k*.42,y+k*.6),(x+k*.85,y+k*2.7),(x-k*.85,y+k*2.7)],col)
def vieille_dos():
    """De dos : chignon, châle rouge à franges, jupe longue. Sol entre les pieds, 138 de haut."""
    s=S([(-15,-82),(-24,-44),(-29,0,1),(29,0,1),(24,-44),(15,-82)],NR)
    s+=tr('M-9 -60L-13 -2M4 -58L6 -2M14 -56L20 -2','#3a1713',1.6)
    ch=[(-7,-113),(-20,-104),(-25,-84),(-26,-62,1),(-12,-56),(0,-38,1),(12,-56),(26,-62,1),(25,-84),(20,-104),(7,-113)]
    s+=S([(x*1.06,y-1) for x,y,*_ in ch],IV)+S(ch,RG)+S([(-7,-113),(-20,-104),(-25,-84),(-26,-62,1),(-12,-56),(-6,-47),(-8,-80)],RF)
    P=[(-26,-62),(-18,-59),(-11,-55),(-5,-46),(0,-38),(5,-46),(11,-55),(18,-59),(26,-62)]
    s+=''.join(tr(f'M{x} {y}v7',RG,1.7) for x,y in P)+''.join(el(x*.72,-86+abs(x)*.2,2.1,2.1,OC) for x in (-24,-12,0,12,24))
    s+=el(0,-123,10.6,12,IV)+el(.4,-122.6,10.2,11.6,NR)+el(0,-128,6.6,6.2,OC)+el(.5,-127.4,6.2,5.8,NR)+tr('M-4 -128Q0 -132 5 -128',OD,1.2)+tr('M-6 -112V-116M6 -112V-116',NR,3)
    return s
def ombre_tueur(z=Zf):
    W=lambda P:[(*c(x,y,z),*r) for x,y,*r in P]; s=''
    s+=S(W([(.10,1.77),(-.06,1.70),(-.11,1.50),(-.02,1.0),(-.08,.4),(-.12,0,1),(.76,0,1),(.72,.4),(.66,1.0),(.75,1.50),(.70,1.70),(.54,1.77)]),NR)
    s+=S(W([(.22,1.72,1),(.235,1.84),(.17,1.90),(.165,2.03),(.18,2.13),(.235,2.205),(.31,2.23),(.40,2.215),(.465,2.14),(.475,2.02),(.47,1.90),(.41,1.84),(.43,1.72,1)]),NR)
    L=lambda P,w: tr('M'+'L'.join('%.1f %.1f'%c(x,y,z) for x,y in P),NR,w)
    s+=L([(.64,1.62),(.80,2.06),(.52,2.42)],44)+L([(.0,1.62),(-.12,2.04),(.24,2.50)],44)
    s+=D(W([(.72,2.30),(.75,2.37),(-.60,2.79),(-.62,2.70)]),NR)
    s+=S(W([(-.43,2.82,1),(-.70,2.90,1),(-.73,2.78,1),(-.82,2.55),(-1.02,2.36,1),(-.66,2.20),(-.36,2.17,1),(-.47,2.40),(-.46,2.62,1)]),NR)
    return s
def planche1():
    R=random.Random(4); s=fond(NR)+plafond()
    s+=D(q4(-1.95,0,1.95,3.4),'#3a1013')
    for i in range(14):
        for j in range(9): x,y=c(-1.85+i*.285+(j%2)*.14,.2+j*.38,Zf); s+=D([(x,y-12),(x+7,y),(x,y+12),(x-7,y)],'#54171b')
    s+=halo(540,600,520,OD,6,.055)
    # la porte du fond, en pleine lumière
    s+=D(q4(-1.24,0,1.24,2.98),OF)+D(q4(-1.15,0,1.15,2.9),OD)
    for a in (-1.07,.07):
        for n,(y0,y1) in enumerate(((.18,.86),(1.02,1.86),(2.0,2.74))):
            s+=D(q4(a,y0,a+1.0,y1),'#8f6420')+D(q4(a+.05,y0+.05,a+.97,y1-.03),[OD,OC,IV][n])+D(q4(a+.13,y0+.13,a+.90,y1-.11),['#8f6420',OD,OC][n])+D(q4(a+.16,y0+.15,a+.90,y1-.11),['#a87a26','#d0a13c','#f0d998'][n])
    s+=D(q4(-.012,0,.012,2.9),OF)
    s+=sol(lambda x,z,i,j,R:(R.choice([OC,'#d0a13c',OD,'#efd48c'] if z>3.1 else [OD,'#a87a26','#8f6420',OC] if z>1.9 else ['#8f6420','#74501a','#a87a26',OD]) if abs(x)<1.0 else ('#8f6420' if z>2.6 else OF) if abs(x)<1.16 else R.choice(['#2c0f10','#240c0d','#1b0909'])),R)
    s+=''.join(D([c(x,0,Zf),c(x+.012,0,Zf),c(x+.012,0,1.2),c(x,0,1.2)],OF,.0) for x in ())
    # l'ombre : couchée au sol jusqu'à nous, dressée sur la porte
    s+=D([c(-.12,0,Zf),c(.76,0,Zf),c(.70,0,1.2),c(.36,0,1.2),c(.33,0,2.7),c(.29,0,1.2),c(-.06,0,1.2)],NR)+ombre_tueur()
    x,y=c(*SER,Zf); s+=halo(x,y+8,58,RG,4,.16)+trou(x,y,13,RG)+trou(x,y+1,9,IV)
    s+=murs()
    s+=D([c(-1.15,2.9,Zf),c(1.15,2.9,Zf),(1220,-40),(-140,-40)],IV,.05)+D([c(-1.15,2.2,Zf),c(-.7,2.9,Zf),(200,-40),(-240,300)],IV,.05)
    x,y=c(-.60,0,4.25); s+=D([(x-34,y-3),(x+34,y-3),(x+60,y+16),(x-60,y+16)],NR,.5)+au(x,y,2.05,vieille_dos())
    return s+poussiere(70,(230,240,860,1180),IV,5)
def pile(x,y,r,n,f,R,cote):
    """Une pile de pièces dans le noir : seul le bord tourné vers la lumière brille."""
    e=r*.30; s=''; a=teinte('#120a07',OF,.12+.35*f); b=teinte('#3a2412',OC,.25+.75*f)
    for i in range(n):
        dx=R.uniform(-.05,.05)*r; yy=y-i*e; X=x+dx
        s+=p(f'M{X-r:.1f} {yy-e:.1f}V{yy:.1f}A{r:.1f} {r*.24:.1f} 0 0 0 {X+r:.1f} {yy:.1f}V{yy-e:.1f}Z',a)+p(f'M{X-cote*r:.1f} {yy-e:.1f}V{yy:.1f}Q{X-cote*r*.9:.1f} {yy+r*.12:.1f} {X-cote*r*.45:.1f} {yy+r*.2:.1f}V{yy+r*.2-e:.1f}Q{X-cote*r*.9:.1f} {yy+r*.12-e:.1f} {X-cote*r:.1f} {yy-e:.1f}Z',b)+tr(f'M{X-r:.1f} {yy:.1f}A{r:.1f} {r*.24:.1f} 0 0 0 {X+r:.1f} {yy:.1f}',NR,max(1.2,r*.05))
    yy=y-n*e; return s+el(x,yy,r,r*.24,teinte('#2a1a0c',OC,.2+.75*f))+el(x,yy,r*.74,r*.17,teinte('#160d08',OD,.2+.7*f))+el(x,yy,r*.60,r*.13,teinte('#2a1a0c',OC,.2+.6*f))
def planche2():
    R=random.Random(7); s=fond(NR); cx,cy,k=540,372,176; yb=c(0,0,Zf)[1]
    s+=halo(cx,cy+150,640,RG,8,.10,1.05)+halo(cx,cy+90,330,OC,5,.09,1.15)
    forme=f'M{cx-k*.40:.0f} {cy+k*.915:.0f}A{k} {k} 0 1 1 {cx+k*.40:.0f} {cy+k*.915:.0f}L{cx+k*.80:.0f} {yb:.0f}H{cx-k*.80:.0f}Z'
    s+=g('',p(forme,'none',OF,34)+p(forme,'none',OC,14)); vu=fond(IV)+D([(cx-300,cy+210),(cx+300,cy+130),(cx+300,1000),(cx-300,1000)],'#efd48c')
    vc='#b9862a'; vu+=el(cx-30,yb-150,44,48,vc)+bloc(cx-74,yb-150,88,160,vc,a=0)+D([(cx-42,yb-190),(cx-30,yb-238),(cx-18,yb-190)],vc)+tr(f'M{cx-30} {yb-262}v40M{cx-39} {yb-250}h18',vc,4)
    for x,w,h in ((-118,14,150),(66,16,196),(110,12,140)): vu+=D([(cx+x-w,yb),(cx+x-w,yb-h*.55),(cx+x,yb-h),(cx+x+w,yb-h*.55),(cx+x+w,yb)],vc)
    for q in range(9): vu+=D([(cx-150+q*36,yb),(cx-150+q*36,yb-46-(q*17)%30),(cx-132+q*36,yb-66-(q*17)%30),(cx-114+q*36,yb-46-(q*17)%30),(cx-114+q*36,yb)],'#d0a13c')
    s+=clip(forme,vu+D([(cx-k,cy-k),(cx+k*.2,cy-k),(cx-k*.3,yb),(cx-k*1.4,yb)],'#ffffff',.35))
    def lum(x,z,i,j,R):
        l=.62+.10*(Zf-z); e=abs(x)/l
        return R.choice([IV,IV,'#efd48c',OC] if z>3.2 else ['#efd48c',OC,OC,IV] if z>1.9 else [OC,'#d0a13c',OD]) if e<.72 else R.choice([OC,OD] if z>2.6 else [OD,'#8f6420']) if e<1.02 else R.choice([RG,RF]) if e<1.3 else R.choice([RN,RX,'#210a0d'])
    s+=sol(lum,R)
    for zz in (4.7,4.15,3.6,3.1,2.62,2.2,1.85,1.55):       # l'or, de chaque côté, comme les bancs d'une église : il n'y touche pas
        f=max(0,min(1,(zz-1.35)/3.2))
        for g_ in (-1,1):
            for m in (4,3,2,1,0):
                x,y=c(g_*(1.18+.05*(Zf-zz)+m*.40+R.uniform(-.05,.05)),0,zz+R.uniform(-.1,.1))
                if -160<x<1240: s+=pile(x,y,1100/zz*.17,R.choice([5,7,8,10,12,14])+m*2,f*(1-.13*m),R,g_)
    for a,w0,x1,w1,o in ((-60,30,120,120,.07),(-15,26,400,110,.08),(30,26,690,110,.08),(70,30,980,120,.07)): s+=D([(cx+a-w0,cy),(cx+a+w0,cy),(x1+w1,1400),(x1-w1,1400)],IV,o)
    x,y=c(0,0,4.1); s+=D([(x-24,y-4),(x+24,y-4),(x+120,1400),(x-120,1400)],NR,.88)
    lui=figure(.29,pose=1,face=1,c=NR); s+=au(x,y,1.62,g('translate(-1.6 -.8)',figure(.29,pose=1,face=1,c=OC))+g('translate(1.6 -.8)',figure(.29,pose=1,face=1,c=OC))+lui)
    return s+poussiere(110,(170,200,910,1200),IV,3)
if __name__ == '__main__': rend('planche-1-lumiere', planche1()); rend('planche-2-lumiere', planche2())
