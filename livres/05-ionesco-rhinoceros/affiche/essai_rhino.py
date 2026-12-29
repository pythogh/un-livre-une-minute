"""Livre 05, essai : quatre dessins du rhinocéros de face (18), à choisir."""
import sys; sys.path[:0] = ["outils", "livres/05-ionesco-rhinoceros/affiche"]
from commun import *; import affiche, lot1 as L1, lot3 as L3, rue as RU, mari as M
from affiche import *
from PIL import Image,ImageDraw,ImageFont
CL='#f1ec6e'; R=RU.ride
def deux(f): return f+g('scale(-1 1)',f)
def r2(L): return ''.join(R(sg*a,b,sg*d,e,sg*h,k,w,c) for sg in (-1,1) for a,b,d,e,h,k,w,c in L)
CORPS=[(-250,-330),(-190,-540),(0,-620),(190,-540),(250,-330),(190,-200),(0,-150),(-190,-200)]
def ombre_d(d,x=60,c=JO): return clip(d,p(f'M{x} -900C{x+60} -600 {x-20} -400 {x+20} 200H900V-900Z',c))
def jambe(sg,c,o,ongle=OM,plis=True):
    x=lambda v:sg*v; d=lisse([(x(60),-330),(x(218),-330),(x(204),-150),(x(200),-100),(x(210),-40),(x(218),0,1),(x(84),0,1),(x(92),-40),(x(98),-100),(x(88),-160)])
    s=p(d,c)+clip(d,p('M230 -340C176 -260 158 -180 160 20H260V-340Z',o) if sg>0 else p('M-50 -170C-96 -150 -112 -100 -112 20H-50Z',o))
    s+=''.join(p(f'M{x(v)-17:.0f} 0Q{x(v)-17:.0f} -30 {x(v):.0f} -32Q{x(v)+17:.0f} -30 {x(v)+17:.0f} 0Z',ongle)+tr(f'M{x(v)-17:.0f} 0Q{x(v)-17:.0f} -30 {x(v):.0f} -32Q{x(v)+17:.0f} -30 {x(v)+17:.0f} 0',NO,4) for v in (108,150,192))
    if plis: s+=''.join(R(x(a),b,x(q),e,x(h),k,w,JF) for a,b,q,e,h,k,w in ((96,-126,148,-98,202,-128,8),(98,-96,148,-72,200,-98,7),(92,-172,130,-146,170,-150,6)))
    return s
def oreille(c,o=NO,poils=True):
    s=p('M60 -112C52 -164 78 -206 112 -212C140 -198 146 -140 116 -92Z',c)+p('M78 -116C74 -160 94 -188 112 -190C126 -174 126 -138 106 -106Z',o)
    return s+(tr('M88 -118Q90 -146 100 -160M98 -114Q104 -138 110 -150',JF,4) if poils else '')
def corne_v(h=236,lar=58,strie=4,x=0):
    d=f'M{-lar} 92C{-lar+6} 40 {-lar+14} -40 {-lar+6} {-h*.5:.0f}Q{-lar+4} {-h+46} -22 {-h}C-4 {-h+66} {lar-8} -60 {lar} 92Q0 128 {-lar} 92Z'
    s=p(d,CR)+clip(d,p(f'M-22 {-h-4}C0 {-h+116} 14 0 4 140H90V-250Z',OM)+''.join(R(-lar-4,84-i*26,0,118-i*25,lar+4,84-i*26,7-i*.8,JF) for i in range(strie))+tr(f'M{-lar+22} 20C{-lar+26} -30 {-lar+28} -80 {-lar+24} -130',"#fffaf0",6)+''.join(R(a,b,a+4,b-26,a+2,b-52,4,'#b9a77e') for a,b in ((18,0),(30,20),(6,-60))))
    return s
def oeil(sg,x=84,y=-20,lourd=0,reg=(0,0),k=1):
    s=p(f'M-26 6Q0 -26 26 3Q6 24 -26 6Z',NO)+el(2+reg[0],0+reg[1],4.6,4.6,CR)
    if lourd: s+=p('M-32 4Q-2 -34 32 1Q4 -12 -32 4Z',JF)+R(-30,12,0,30,28,9,6,JF)
    return g(f'translate({sg*x} {y}) scale({sg*k} {k})',s)
# ---- A : celui des plans 8 et 9
def A():
    s,j=L1.rhino_face(36,0); i=s.index('<g transform="translate(0.0 -300.0)'); zone=lisse(CORPS)+carre(-215,-330,152,340)+carre(63,-330,152,340)
    return clip(zone,s[:i])+j+g('translate(0 -300) scale(.86) translate(0 300)',s[i:])
TETE=[(0,-128),(60,-126),(112,-92),(124,-30),(106,26),(116,78),(104,130),(60,158),(0,164),(-60,158),(-104,130),(-116,78),(-106,26),(-124,-30),(-112,-92),(-60,-126)]
# ---- B : la cuirasse
def B():
    d=lisse(CORPS); s=p(d,JA)+ombre_d(d)
    pl=lisse([(-236,-300),(-256,-400),(-206,-520),(-120,-560),(-92,-470),(-104,-350),(-150,-250),(-206,-230)]); gros=((-206,-430,9),(-180,-480,8),(-150,-430,7),(-196,-370,8),(-160,-360,6),(-184,-310,8),(-140,-510,7),(-130,-390,6),(-222,-340,6))
    for sg,c,o,e in ((-1,JA,JO,CL),(1,JO,JF,JA)):
        s+=g(f'scale({-sg} 1)',g('translate(7 8)',p(pl,NO))+p(pl,c)+clip(pl,p('M-92 -470L-104 -350L-150 -250L-206 -230L-120 -200L-40 -480Z',o))+''.join(el(x,y,r,r*.8,o) for x,y,r in gros)+tr('M-246 -390C-232 -470 -190 -520 -128 -548',e,6))
    s+=p('M-120 -566C-60 -520 60 -520 120 -566L108 -500C50 -466 -50 -466 -108 -500Z',JF)+p('M-108 -508C-50 -472 50 -472 108 -508L98 -462C44 -434 -44 -434 -98 -462Z',JO)+r2(((120,-566,60,-524,0,-522,9,NO),(108,-500,54,-466,0,-464,9,NO)))
    s+=jambe(1,JO,JF)+jambe(-1,JA,JO)
    t=deux('')+g('scale(-1 1)',oreille(JA))+oreille(JO); q=lisse(TETE); t+=p(q,JA)+ombre_d(q,38)
    jo=lisse([(-120,-40),(-112,30),(-122,90),(-104,130),(-70,120),(-66,60),(-78,0)])
    t+=''.join(g(f'scale({-sg} 1)',p(jo,c)+R(-80,2,-58,50,-74,96,6,JF)+''.join(el(x,y,r,r*.8,o) for x,y,r in ((-100,30,6),(-92,62,7),(-104,92,6),(-84,96,5)))) for sg,c,o in ((-1,JA,JO),(1,JO,JF)))
    t+=r2(((36,-112,84,-108,110,-52,12,NO),(44,-86,78,-82,96,-54,7,JF),(20,140,50,150,74,136,8,NO),(0,149,10,150,24,142,8,NO)))+oeil(-1)+oeil(1)+''.join(p(lisse([(sg*66,106),(sg*84,92),(sg*92,112),(sg*74,124)]),NO) for sg in (-1,1))+corne_v(236,60,5)
    return s+g('translate(0 -300) scale(1.02)',t)
# ---- C : plus vrai
def Cc():
    d=lisse([(-256,-300),(-236,-450),(-160,-566),(-40,-618),(60,-612),(170,-556),(240,-440),(256,-300),(196,-190),(0,-140),(-196,-190)]); s=p(d,JA)+ombre_d(d,70)
    s+=clip(d,r2(((222,-456,184,-360,118,-300,14,NO),(236,-360,206,-290,146,-248,10,JF),(160,-540,196,-496,208,-440,9,JF),(150,-250,120,-200,60,-176,10,NO))))+clip(d,p('M-150 -590C-90 -530 90 -530 150 -590L140 -520C70 -470 -70 -470 -140 -520Z',JO)+r2(((150,-588,80,-532,0,-530,9,JF),(142,-520,70,-474,0,-472,9,NO))))
    s+=jambe(1,JO,JF)+jambe(-1,JA,JO)
    e=p('M60 -196C36 -240 48 -292 84 -312C124 -302 132 -250 104 -198Z',JA); e2=p('M70 -204C56 -240 64 -278 86 -290C110 -276 112 -244 96 -206Z',NO)+tr('M80 -208Q80 -238 88 -258M90 -206Q96 -230 100 -242',JF,4)
    t=g('scale(-1 1)',e+e2)+e.replace(JA,JO)+e2
    q=lisse([(0,-226),(58,-220),(100,-180),(112,-120),(92,-60),(80,-10),(104,50),(110,104),(84,142),(40,154),(0,150),(-40,154),(-84,142),(-110,104),(-104,50),(-80,-10),(-92,-60),(-112,-120),(-100,-180),(-58,-220)]); t+=p(q,JA)+ombre_d(q,30)
    t+=r2(((26,-206,66,-196,92,-150,10,JF),(60,-150,92,-160,108,-128,9,NO),(64,-86,86,-74,96,-86,7,NO),(58,-66,78,-52,88,-60,5,JF),(76,-20,66,14,84,46,9,JF),(20,122,56,136,92,112,9,NO),(0,128,14,130,28,124,9,NO),(40,142,60,144,76,134,5,JF)))+oeil(-1,82,-112,k=.85)+oeil(1,82,-112,k=.85)
    t+=''.join(p(lisse([(sg*56,74),(sg*78,58),(sg*92,78),(sg*82,96),(sg*66,92)]),NO)+R(sg*50,64,sg*72,44,sg*98,62,6,JF) for sg in (-1,1))
    c2='M-42 -84C-40 -130 -24 -186 14 -232C30 -186 42 -130 42 -84Q0 -56 -42 -84Z'; t+=p('M-54 -92Q0 -40 54 -92Q54 -66 40 -58Q0 -36 -40 -58Q-54 -66 -54 -92Z',JF)+p(c2,CR)+clip(c2,p('M14 -236C14 -180 14 -120 10 -50H60V-236Z',OM)+R(-44,-104,0,-80,44,-104,6,JF)+R(-42,-130,2,-108,44,-130,5,JF))
    c1='M-56 92C-54 40 -50 0 -42 -36Q-34 -78 -14 -100C4 -70 46 20 56 92Q0 124 -56 92Z'; c1=p('M-68 84Q0 122 68 84Q70 104 54 110Q0 134 -54 110Q-70 104 -68 84Z',JF)+p(c1,CR)+clip(c1,p('M-14 -104C0 -40 10 40 4 130H80V-104Z',OM)+''.join(R(-60,84-i*24,0,116-i*24,60,84-i*24,6.5-i*.8,JF) for i in range(4))+tr('M-38 20C-38 -10 -34 -40 -26 -62','#fffaf0',6))
    return s+g('translate(0 -300) scale(1.1)',t+g('translate(0 -6) scale(.96)',c1))
# ---- D : Monsieur Boeuf
def D():
    d=lisse(CORPS); s=p(d,JA)+ombre_d(d)+clip(d,r2(((226,-420,170,-300,40,-190,18,NO),(232,-350,196,-290,146,-256,9,JF),(170,-524,200,-476,212,-420,9,JF))))
    s+=p('M-150 -562C-90 -520 90 -520 150 -562C110 -484 -110 -484 -150 -562Z',JF)+jambe(1,JO,JF)+jambe(-1,JA,JO)
    s+=p(lisse([(0,-150),(-70,-176),(-92,-140),(-70,-104),(0,-128),(70,-104),(92,-140),(70,-176)]),JF)+el(0,-140,17,20,JO)+r2(((22,-142,50,-150,72,-160,6,NO),(22,-136,50,-130,70,-120,6,NO)))       # le pli du cou, comme un noeud papillon
    t=g('scale(-1 1)',oreille(JA))+oreille(JO); q=lisse(TETE); t+=p(q,JA)+ombre_d(q,38)
    t+=r2(((30,-108,74,-116,108,-74,13,NO),(40,-88,74,-92,96,-66,6,JF),(62,24,86,40,106,22,8,NO),(70,42,88,54,104,40,5,JF)))+oeil(-1,lourd=1,reg=(8,-4))+oeil(1,lourd=1,reg=(-2,-4))
    t+=''.join(p(lisse([(sg*66,96),(sg*84,84),(sg*92,102),(sg*74,114)]),NO) for sg in (-1,1))
    mo=lisse([(0,124),(30,112),(66,120),(96,114),(118,92),(134,96),(128,124),(100,146),(60,154),(24,148),(0,138)]); t+=g('translate(0 7)',deux(p(mo,NO)))+deux(p(mo,JF)+R(26,130,62,142,104,126,5,NO)+R(20,122,60,130,96,122,4,JO))+corne_v(236,58,4)
    return s+g('translate(0 -300) scale(1.02)',t)
def scene(f):
    t=39.05; return M.hall(t)+M.planches_sol(t)+M.madame(t)+M.contact(t)+g('translate(470 1136) scale(1.12)',f())
if __name__=='__main__':
    B_=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf',n)
    L=((A,'A · le même qu\'aux plans 8 et 9'),(B,'B · la cuirasse'),(Cc,'C · plus vrai, deux cornes'),(D,'D · Monsieur Bœuf')); w,h=900,1133; P=Image.new('RGB',(2*(w+16)+16,2*(h+70)+16),'#f5ecd9'); d=ImageDraw.Draw(P)
    for i,(f,n) in enumerate(L): X,Y=16+i%2*(w+16),66+i//2*(h+70); P.paste(Image.fromarray(affiche.image(scene(f))).resize((w,h),Image.LANCZOS),(X,Y)); d.text((X,Y-50),n,fill='#221813',font=B_(38))
    P.save('out/Rhino de face, 4 dessins.jpg',quality=92)
