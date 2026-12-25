"""Ouverture, planches 3 et 4, deux idées pour chacune (images fixes). python3 ouverture_d.py [3a 3b 4a 4b]
Même place pour la fenêtre et le rond de lumière que dans la 1 et la 2a."""
import sys; CH=sys.argv[1:] or ['3a','3b','4a','4b']
from ouverture_c import *
X0,X1,Y0,Y1=236,844,150,1010
def rect(x0,y0,x1,y1): return poly([(x0,y0),(x1,y0),(x1,y1),(x0,y1)])
def cle(x,y,k,r=0):
    def f(t): return el(0,0,26,26,'none',t,11)+tr('M0 26V118',t,12)+tr('M2 84H28M2 106H34',t,11)
    return g(f'translate({x} {y}) rotate({r}) scale({k})',g('translate(3 4)',f(C8))+f(OC)+tr('M-19 -14A24 24 0 0 1 4 -24M-3 34V108',IV,3.5))
def p3a():
    """La même fenêtre qu'au 1, mais c'est la sienne : il est derrière les barreaux, et c'est lui qui tient la clé."""
    s=fond('#1d080c'); R=random.Random(7)
    for j in range(16):
        x=-90+(j%2)*88; y=j*88
        while x<1100:
            w=R.uniform(150,196); d=math.hypot(max(X0-x-w,0,x-X1),max(Y0-y-88,0,y-Y1)); t=.62*math.exp(-d/120); s+=bloc(x+3,y+3,w-6,82,teinte('#1d080c','#7a1422',t*R.uniform(.7,1)),a=0); x+=w
    s+=halo(540,580,760,C4,6,.06,1.1)
    s+=bloc(X0-58,Y0-58,X1-X0+116,Y1-Y0+58,C5,a=0)+''.join(tr(f'M{X0-58} {y}H{X0-18}M{X1+18} {y}H{X1+58}',C7,5) for y in range(Y0+60,Y1,116))+bloc(X0-18,Y0-18,X1-X0+36,Y1-Y0+18,C8,a=0)
    v=fond('#d8382f')+ellipse_(DX,DY,DR,((2.9,C3),(2.2,'#ec8a62'),(1.65,C2),(1.28,'#f5cfae'),(1.0,C1)))
    K_=4.9; yb=1196; t=NR; corps_=lambda t: au(540,yb,K_,figure(.29,pose=1,face=1,c=t))
    v+=g('translate(-4 -3)',corps_(C1))+g('translate(4 -3)',corps_(C1))+corps_(t)
    s+=clip(rect(X0,Y0,X1,Y1),v)
    bar=[540+q*122 for q in (-1.5,-.5,.5,1.5)]
    s+=''.join(bloc(x-11,Y0,22,Y1-Y0,'#0c0807',a=0)+tr(f'M{x-8} {Y0+6}V{Y1-4}',C5,4) for x in bar)+''.join(bloc(X0,y,X1-X0,20,'#0c0807',a=0)+tr(f'M{X0} {y+2}H{X1}',C5,3) for y in (306,884))
    # une main serre un barreau, l'autre passe au travers, la clé au bout des doigts
    a,b=bar[0],bar[3]
    s+=membre([(476,712),(404,850),(a+2,742)],(31,25,15),t)+S([(a-21,752),(a-24,722),(a-10,706),(a+14,706),(a+25,722),(a+21,752)],t)+tr(f'M{a-14} 721H{a+16}M{a-15} 735H{a+16}',C6,3)
    s+=membre([(604,712),(676,850),(b+46,900)],(31,25,15),t)+S([(b+34,884),(b+62,892),(b+78,912),(b+68,926),(b+44,918)],t)
    s+=D([(X0-100,Y1),(X1+100,Y1),(X1+124,Y1+44),(X0-124,Y1+44)],C3)+D([(X0,Y1),(X1,Y1),(X1+16,Y1+44),(X0-16,Y1+44)],C2)+D([(X0-124,Y1+44),(X1+124,Y1+44),(X1+124,Y1+70),(X0-124,Y1+70)],C6)
    s+=cle(b+66,944,1.25,-7)
    s+=D([(236,Y1+70),(844,Y1+70),(980,1400),(100,1400)],C4,.14)
    s+=bloc(-20,1262,1120,160,NR,a=0)+tr('M-20 1262H1100',C4,5)+''.join(D([(x-9,1264),(x-9,1206),(x,1166),(x+9,1206),(x+9,1264)],NR)+tr(f'M{x-8} 1258V1207L{x} 1170',C4,3) for x in range(16,1090,58))
    return s
def policier(x,y,k,sens,lueur=1):
    """Agent de police, de profil : casquette, capote, sabre, lanterne tendue."""
    def f(t):
        q=figure(.29,pose=1,face=0,c=t)+S([(-9,-129,1),(-13,-135),(-8,-143),(4,-146),(14,-142),(15,-133,1),(21,-129,1),(14,-129,1)],t)
        return q+membre([(2,-101),(20,-88),(38,-94)],(6.6,5,3.2),t)+tr('M-6 -62L-27 -14',t,3)
    s=g('translate(1.2 -.8)',f(C3))+f(NR)+tr('M-9 -132H15',C4,2.6)+tr('M-4 -99L6 -101',OC,3)
    s+=tr('M39 -94V-84',NR,1.6)+D([(33,-84),(45,-84),(47,-66),(31,-66)],NR)+D([(35,-81),(43,-81),(44.5,-69),(33.5,-69)],C1)+D([(35,-84),(39,-89),(43,-84)],NR)
    return g(f'translate({x} {y}) scale({sens*k} {k})',s)
def p3b():
    """Les agents cherchent partout ; lui entre tout seul au commissariat."""
    R=random.Random(4); s=fond('#1d080c')+halo(540,470,800,C4,7,.08,1.05); y1=930
    for j in range(12):
        for i in range(11):
            x=-60+i*112+(j%2)*56; y=j*78; d=math.hypot(max(330-x-112,0,x-750),max(0,(y-y1)*.5)); t=.6*math.exp(-d/140)
            if t>.05 and R.random()<.85: s+=bloc(x+3,y+3,106,72,teinte('#1d080c','#7a1422',t),a=0)
    for x in (92,888): s+=bloc(x-8,300,116,200,C8,a=0)+bloc(x,308,100,184,'#4a0d17',a=0)+tr(f'M{x+50} 308V492M{x} 390H{x+100}',C8,8)+D([(x-20,500),(x+120,500),(x+120,516),(x-20,516)],C5)
    x0,x1,ya=344,736,150
    s+=bloc(x0-44,ya-50,x1-x0+88,y1-ya+50,C5,a=0)+D([(x0-70,ya-50),(x1+70,ya-50),(540,ya-138)],C5)+tr(f'M{x0-70} {ya-50}L540 {ya-138}L{x1+70} {ya-50}Z',C3,5)+bloc(x0-14,ya-14,x1-x0+28,y1-ya+14,C8,a=0)
    s+=clip(rect(x0,ya,x1,y1),fond(C3)+ellipse_(DX,DY,DR,((2.6,'#ec8a62'),(2.0,C2),(1.5,'#f5cfae'),(1.0,C1)))+D([(300,820),(800,820),(800,940),(300,940)],C2))
    # trois marches, puis la rue
    for q in range(3): y=y1+q*30; w=(x1-x0)/2+50+q*34; s+=D([(540-w,y),(540+w,y),(540+w+12,y+16),(540-w-12,y+16)],C1 if q<2 else C2)+D([(540-w-12,y+16),(540+w+12,y+16),(540+w+12,y+30),(540-w-12,y+30)],C4)
    yy=y1+90; s+=D([(-20,yy),(1100,yy),(1100,1400),(-20,1400)],'#22090e')+D([(320,yy),(760,yy),(1010,1400),(70,1400)],C3)+D([(400,yy),(680,yy),(820,1400),(260,1400)],C2)
    for y in (1052,1092,1144,1210,1292): s+=tr(f'M-20 {y}H1100',C8,3+(y-1050)/60,.7)
    s+=D([(508,1000),(572,1000),(668,1400),(412,1400)],C8,.9)+lui(540,1004,2.15,C1)
    # les deux agents s'éloignent chacun de son côté, la lanterne braquée ailleurs
    for sg in (-1,1):
        X,Y,k=540+sg*250,1330,4.3; lx,ly=X+sg*39*k,Y-75*k; s+=D([(lx,ly-14),(lx,ly+14),(lx+sg*420,ly+250),(lx+sg*420,ly-150)],C2,.30)+policier(X,Y,k,sg)
    return s
def coupole(x,y,k,t,c_):
    """Saint-Isaac : une grande coupole dorée sur son tambour à colonnes."""
    s=bloc(x-92*k,y-70*k,184*k,74*k,t,a=0)+''.join(bloc(x+(-82+q*23.4)*k,y-64*k,9*k,60*k,c_,a=0) for q in range(8))+bloc(x-104*k,y-84*k,208*k,16*k,t,a=0)
    s+=S([(x-86*k,y-82*k,1),(x-82*k,y-130*k),(x-52*k,y-174*k),(x,y-192*k),(x+52*k,y-174*k),(x+82*k,y-130*k),(x+86*k,y-82*k,1)],OD)+S([(x-86*k,y-82*k,1),(x-82*k,y-130*k),(x-52*k,y-174*k),(x-14*k,y-190*k),(x-36*k,y-140*k),(x-40*k,y-82*k,1)],OC)
    return s+bloc(x-15*k,y-226*k,30*k,40*k,t,a=0)+S([(x-15*k,y-224*k,1),(x,y-250*k),(x+15*k,y-224*k,1)],OC)+tr(f'M{x} {y-248*k}V{y-280*k}M{x-9*k} {y-268*k}H{x+9*k}',OC,max(3,4*k))
def ville_(hz,xs,R,t,h,w): return ''.join(D([(x-w/2,hz+400),(x-w/2,hz-q),(x-w*.3,hz-q-w*.26),(x+w*.3,hz-q-w*.26),(x+w/2,hz-q),(x+w/2,hz+400)],t)+(bloc(x+w*.12,hz-q-w*.52,w*.12,w*.34,t,a=0) if i%2 else '')+(''.join(bloc(x-w*.3+z*w*.22,hz-q+w*.18,w*.09,w*.17,teinte(t,NR,.45),a=0) for z in range(3)) if w>90 else '') for i,x in enumerate(xs) for q in [R.uniform(*h)])
def p4a():
    """L'été, vu de sa fenêtre : la ville sous un soleil énorme ; la carafe est presque vide, la fleur a séché."""
    R=random.Random(8); s=fond('#1d080c')+halo(540,560,800,C4,7,.07,1.05)
    s+=bloc(X0-46,Y0-46,X1-X0+92,Y1-Y0+46,C5,a=0)+bloc(X0-16,Y0-16,X1-X0+32,Y1-Y0+16,C8,a=0)
    v=fond(C4)+ellipse_(DX,DY,DR,((3.0,'#d8382f'),(2.4,C3),(1.85,'#ec8a62'),(1.4,C2),(1.0,C1)))
    for x,y,w in ((300,250,240),(806,330,250)): v+=brume(x,y,w,30,C5,.45)
    v+=ville_(770,range(250,860,52),R,'#a51c2c',(0,40),56)+D([(742,790),(755,790),(751,470),(748,420),(745,470)],OD)+bloc(728,700,40,90,'#a51c2c',a=0)
    v+=coupole(400,800,1.0,'#7a1422','#a51c2c')+ville_(850,range(262,880,84),R,'#6d1220',(0,46),92)+ville_(950,range(240,900,138),R,'#3a0b14',(0,36),150)
    s+=clip(rect(X0,Y0,X1,Y1),v)
    # les deux battants, ouverts vers nous
    for g_ in (-1,1):
        a=X0 if g_<0 else X1; b=a+g_*148; P=lambda u,w: (mix(a,b,u),mix(mix(Y0,Y0-78,u),mix(Y1,Y1+74,u),w)); s+=D([P(0,0),P(1,0),P(1,1),P(0,1)],'#0c0807')
        for w0,w1 in ((.045,.30),(.335,.63),(.665,.955)): s+=D([P(.14,w0),P(.86,w0),P(.86,w1),P(.14,w1)],C5)+D([P(.14,w0),P(.60,w0),P(.14,mix(w0,w1,.8))],C3,.55)
        s+=D([P(1,0),(P(1,0)[0]+g_*13,P(1,0)[1]+4),(P(1,1)[0]+g_*13,P(1,1)[1]-4),P(1,1)],C3)
    s+=D([(X0-16,Y1),(X1+16,Y1),(X1+40,Y1+30),(X0-40,Y1+30)],C2)+D([(X0-40,Y1+30),(X1+40,Y1+30),(X1+40,Y1+46),(X0-40,Y1+46)],C5)
    # la table devant la fenêtre
    s+=D([(150,1100),(930,1100),(1100,1290),(1100,1400),(-20,1400),(-20,1290)],'#7a1a1c')+D([(300,1100),(780,1100),(900,1400),(180,1400)],C3)+D([(390,1100),(690,1100),(760,1400),(320,1400)],C2)+tr('M150 1101H930',C2,5)+''.join(tr(f'M{x} 1102L{540+(x-540)*1.9:.0f} 1400',C5,3) for x in (250,395,540,685,830))
    # la carafe et le verre : un fond d'eau
    s+=D([(330,1236),(450,1236),(400,1400),(230,1400)],C8,.45)+D([(566,1250),(640,1250),(700,1400),(590,1400)],C8,.4)
    car=[(336,1240,1),(326,1160),(338,1096),(372,1050),(376,980,1),(358,946,1),(424,946,1),(406,980,1),(410,1050),(444,1096),(456,1160),(446,1240,1)]; d=poly(lissage(car,8)); s+=p(d,'#f5cfae',op=.42)+clip(d,bloc(300,1204,180,60,C1,a=0)+el(391,1204,66,9,'#ffffff'))+tr(d,C1,5)+tr('M346 1112Q338 1150 344 1190',C1,7)
    ve=[(566,1254),(556,1134),(652,1134),(642,1254)]; s+=D(ve,'#f5cfae',.42)+D([(564,1232),(644,1232),(642,1254),(566,1254)],C1)+tr(poly(ve),C1,5)+el(604,1134,48,9,'none',C1,4)
    # la fleur séchée
    s+=D([(758,1196),(884,1196),(868,1296),(774,1296)],NR)+bloc(748,1176,146,26,NR,a=0)+tr('M758 1200L774 1294',C3,4)
    for P_ in (((820,1178),(806,1070),(742,1040),(726,1112)),((822,1178),(836,1050),(906,1034),(916,1110)),((818,1178),(812,1100),(780,1096),(774,1140))):
        (a,b),(c_,d_),(e,f_),(h,i)=P_; s+=tr(f'M{a} {b}C{c_} {d_} {e} {f_} {h} {i}',NR,8)+S([(h-20,i-6),(h,i-22),(h+20,i-4),(h+10,i+30),(h-8,i+26)],'#6b4a18')+S([(h-12,i),(h+4,i-14),(h+12,i+2),(h+2,i+20)],'#a8741f')
    for x,y,r in ((716,1300,12),(904,1322,-20),(742,1332,30)): s+=g(f'translate({x} {y}) rotate({r})',S([(-18,0),(0,-7),(18,0),(0,8)],'#8a5a18'))
    return s
def dame(t,o,ombrelle):
    s=S([(-6,-104,1),(-11,-88),(-7,-70),(-24,-30),(-31,0,1),(31,0,1),(24,-30),(7,-70),(11,-88),(6,-104,1)],t)+el(0,-117,8.4,10,t)+tr('M0 -110V-100',t,5.4)+el(-1,-127,6,5,t)
    return s+(tr('M10 -88L18 -166',t,2.4)+S([(-24,-150,1),(-12,-172),(20,-184),(50,-170),(60,-148,1),(46,-154),(32,-147,1),(18,-154),(4,-147,1),(-10,-154)],o)+tr('M18 -184V-192',t,2.6) if ombrelle else '')
def p4b():
    """La ville en été : les promeneurs sur le pont, les ombrelles, et ce soleil."""
    R=random.Random(3); s=fond(C4)+ellipse_(DX,DY,DR,((4.6,'#d02a2e'),(3.6,'#d8382f'),(2.8,C3),(2.1,'#ec8a62'),(1.5,C2),(1.0,C1))); hz=760
    s+=brume(150,250,420,40,C5,.35)+brume(950,180,420,44,C5,.35)
    s+=ville_(hz-40,range(-20,1120,66),R,'#b3202e',(0,40),70)+D([(846,hz),(864,hz),(858,410),(855,350),(852,410)],OD)+bloc(826,hz-130,58,140,'#b3202e',a=0)+coupole(250,hz-20,1.35,'#8a1626','#b3202e')+ville_(hz,range(-30,1130,104),R,'#6d1220',(0,50),112)
    s+=D([(-20,hz+26),(1100,hz+26),(1100,1400),(-20,1400)],'#8a1626')
    for q in range(70): y=hz+34+230*R.random()**1.3; u=(y-hz)/260; x=540+R.gauss(0,1)*(110+150*u); l=R.uniform(24,64)*(.6+u); e=abs(x-540)/(110+150*u); s+=S([(x-l,y),(x-l*.2,y-2.5-3*u),(x+l,y),(x+l*.2,y+2.5+3*u)],C1 if e<.55 else C2 if e<1 else C3)
    # le pont et ses promeneurs, à contre-jour
    P=lambda x: 1118-46*(1-((x-540)/640)**2)
    for i,(x,ty,k,o) in enumerate(((52,'h',2.45,0),(168,'d',2.3,C1),(300,'e',2.5,0),(404,'d',2.25,C4),(690,'h',2.5,0),(792,'d',2.35,OC),(930,'e',2.45,0),(1034,'d',2.3,C2))):
        y=P(x)+44
        if ty=='d': f=lambda t: dame(t,o if t==NR else C1,1)
        else:
            hat=(lambda t: S([(-9,-132,1),(-9,-152,1),(9,-152,1),(9,-132,1)],t)+el(0,-132,15,2.8,t)) if ty=='h' else (lambda t: S([(-11,-131,1),(-9,-139),(0,-143),(9,-139),(13,-131,1)],t))
            f=lambda t: figure(.29,pose=1,face=1,c=t)+hat(t)
        s+=au(x,y,k,g('translate(1.2 -.8)',f(C1))+f(NR))
    xs=np.linspace(-40,1120,50); s+=D([(x,P(x)) for x in xs]+[(1120,1400),(-40,1400)],NR)+tr('M'+'L'.join(f'{x:.0f} {P(x):.1f}' for x in xs),C2,5)+tr('M'+'L'.join(f'{x:.0f} {P(x)+100:.1f}' for x in xs),C5,5)
    for q in range(17): x=-28+q*71; s+=tr(f'M{x} {P(x)+14:.0f}V{P(x)+92:.0f}',C6,8)+tr(f'M{x+8} {P(x+35)+54:.0f}L{x+35} {P(x+35)+24:.0f}L{x+63} {P(x+35)+54:.0f}L{x+35} {P(x+35)+84:.0f}Z',C5,5)
    return s
if __name__=='__main__':
    for n in CH: rend(f'ouverture-{n}d',globals()['p'+n]())
