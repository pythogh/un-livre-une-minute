"""Ouverture, planches 1 à 3 (images fixes) : un seul mur, un seul rond de lumière, une seule ombre. python3 ouverture.py [1 2 3 4]
Rien ne bouge d'une planche à l'autre sauf l'ombre : la hache levée, le bicorne, les barreaux. Au 4, le rond est le soleil et le comptoir le pont."""
import sys; NUM=sys.argv[1:] or ['1','2','3','4']
from planches import *
from scenes import lui
from scene import membre
import scenes as SC
CX,CY,RD=540,478,330                                      # le rond de lumière, à la même place et à la même taille dans les quatre plans
K=Cam(540,700,900,3.4); ZM=6.6; HP=8.; OM='#3d0a13'       # caméra haute ; mur du fond ; plafond ; l'ombre
BIC=[(-296,34,1),(-262,-4),(-206,-52),(-138,-116),(-66,-160),(0,-172),(66,-160),(138,-116),(206,-52),(262,-4),(296,34,1),(262,44),(196,26),(110,6),(0,0),(-110,6),(-196,26),(-262,44)]
def hors_rond(): return f'M-20 -20H1100V1400H-20ZM{CX-RD} {CY}a{RD} {RD} 0 1 0 {2*RD} 0a{RD} {RD} 0 1 0 {-2*RD} 0Z'
def papier(c1,c2,op=1.):
    """Le papier peint : losanges et petits fleurons, posés en quinconce."""
    s=''
    for j in range(24):
        for i in range(17):
            x=108+i*54+(j%2)*27; y=60+j*47; s+=D([(x,y-15),(x+9,y),(x,y+15),(x-9,y)],c1,op)+(D([(x,y-6),(x+3.6,y),(x,y+6),(x-3.6,y)],c2,op) if (i+j)%2 else '')
    return s
def mur(l):
    s=D([K(-3.1,0,ZM),K(3.1,0,ZM),K(3.1,HP,ZM),K(-3.1,HP,ZM)],'#27080f')
    for r,c in ((640,'#360b14'),(560,'#4a0f1a'),(485,'#651421'),(420,'#8a1c28'),(368,'#b5432f')): s+=S([(CX+r*(1+.018*math.sin(5*a+r))*math.cos(a*math.pi/12),CY+r*(1+.018*math.cos(3*a+r))*math.sin(a*math.pi/12)) for a in range(24)],c,l)
    return s+papier('#1f060c','#9a2632',.5)
def rond(coul=(IV,'#efd48c','#e2b64a')):
    s=el(CX,CY,RD,RD,coul[1])+el(CX,CY,RD-26,RD-26,coul[0]); return s+clip(rond_d(),papier('#e9cf8c','#dcb65c',.55))
def rond_d(): return f'M{CX-RD} {CY}a{RD} {RD} 0 1 0 {2*RD} 0a{RD} {RD} 0 1 0 {-2*RD} 0Z'
def boiserie():
    """Le bas du mur, lambris, et la cimaise."""
    s=D([K(-3.1,0,ZM),K(3.1,0,ZM),K(3.1,1.55,ZM),K(-3.1,1.55,ZM)],'#2a0a10')+D([K(-3.1,1.55,ZM),K(3.1,1.55,ZM),K(3.1,1.68,ZM),K(-3.1,1.68,ZM)],'#6b3a16')
    a,b=K(-3.1,1.68,ZM),K(3.1,1.68,ZM); s+=tr(f'M{a[0]:.0f} {a[1]:.0f}H{b[0]:.0f}',OD,3)
    for i in range(10):
        x=-3.0+i*.6; (x0,y0),(x1,y1)=K(x+.06,1.42,ZM),K(x+.54,.2,ZM); s+=D([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],'#3d1015')+tr(f'M{x0:.0f} {y1:.0f}V{y0:.0f}H{x1:.0f}','#7a2a1c',2.4)
    return s
def gravure(x,y,w,h,k):
    """Une image à deux sous dans son cadre jaune."""
    s=bloc(x-w/2-4,y-h/2+5,w+14,h+8,'#1a0609',a=0)+bloc(x-w/2,y-h/2,w,h,OD,a=0)+bloc(x-w/2+7,y-h/2+7,w-14,h-14,'#d9b978',a=0)
    q=y+h/2-7; return s+(S([(x-16,q,1),(x-13,q-24),(x,q-36),(x+13,q-24),(x+16,q,1)],'#6b1a20')+el(x,q-44,8,9,'#6b1a20')+tr(f'M{x+12} {q-22}l12 -12',"#6b1a20",4)+el(x+26,q-38,6,4,'#6b1a20') if k else D([(x-26,q),(x-8,q-34),(x+4,q-16),(x+14,q-28),(x+27,q)],'#6b1a20')+el(x+12,q-44,6,6,'#a8381f'))
def rayons(l):
    """Les rayonnages de l'usurière, du sol au plafond : des centaines de gages, dans le noir, qui n'accrochent que le bord de la lumière."""
    R=random.Random(8); s=D([K(-3.1,HP,ZM),K(3.1,HP,ZM),K(3.1,HP,3),K(-3.1,HP,3)],'#120508')
    for z in (6.5,5.9,5.35,4.9): a,b=K(-3.1,HP-.35,z),K(3.1,HP-.35,z); s+=D([K(-3.1,HP,z),K(3.1,HP,z),b,a],'#200a0c')+tr(f'M{a[0]:.0f} {a[1]:.0f}H{b[0]:.0f}','#5a2414',3)
    for g_ in (-1,1):
        s+=D([K(g_*3.1,0,ZM),K(g_*3.1,HP,ZM),K(g_*3.1,HP,3.6),K(g_*3.1,0,3.6)],'#120507')+D([K(g_*3.1,0,ZM),K(g_*3.1,HP,ZM),K(g_*2.72,HP,ZM),K(g_*2.72,0,ZM)],'#120507')
        for q in range(10):
            y=.35+q*.78
            s+=D([K(g_*3.1,y,ZM),K(g_*2.72,y,ZM),K(g_*2.72,y,3.6),K(g_*3.1,y,3.6)],'#0f0406'); z=ZM-.08
            while z>4.3:
                x,yy=K(g_*(2.90+R.uniform(-.04,.04)),y+.02,z); r=900/z*R.uniform(.26,.40); f=max(0,min(1,(z-4.2)/2.3))*(1-.55*min(1,abs(yy-CY)/650)); k=R.randrange(6)
                b=teinte('#1c090a',OD,(.10+.72*f)*l); s+=g(f'translate({x:.1f} {yy:.1f}) scale({.66 if k!=1 else .85} 1)',g(f'translate({-g_*r*.10:.1f} {-r*.03:.1f})',objet(k,r,teinte('#2a1410',IV,(.15+.8*f)*l),NR))+objet(k,r,b,teinte('#2a1410',OC,(.2+.6*f)*l))); z-=R.uniform(.24,.33)
            s+=D([K(g_*2.72,y,ZM),K(g_*2.72,y-.07,ZM),K(g_*2.72,y-.07,3.6),K(g_*2.72,y,3.6)],'#3a1713')+tr('M%.1f %.1fL%.1f %.1f'%(*K(g_*2.72,y,ZM),*K(g_*2.72,y,4.2)),'#8f5a22',2.6)
        for z in (6.55,5.45,4.65): s+=D([K(g_*2.72,0,z),K(g_*2.72,HP,z),K(g_*2.72,HP,z*.972),K(g_*2.72,0,z*.972)],'#1d090b')+tr('M%.1f %.1fL%.1f %.1f'%(*K(g_*2.72,0,z),*K(g_*2.72,HP,z)),'#8f5a22',2.6)
    # l'échelle, appuyée aux rayons de droite
    P=lambda u,e: (mix(912,1002,u)+e*mix(26,20,u),mix(1190,250,u)); s+=''.join(tr('M%.1f %.1fL%.1f %.1f'%(*P(0,e),*P(1,e)),NR,15)+tr('M%.1f %.1fL%.1f %.1f'%(P(0,e)[0]-5,P(0,e)[1],P(1,e)[0]-5,P(1,e)[1]),OD,3.4) for e in (-1,1))
    for q in range(15): u=.03+q*.066; a,b=P(u,-1),P(u,1); s+=tr('M%.1f %.1fL%.1f %.1f'%(*a,*b),NR,9)+tr('M%.1f %.1fL%.1f %.1f'%(a[0],a[1]-4,b[0],b[1]-4),OD,2.6)
    return s
def comptoir(or_=1.):
    """Le comptoir, entre eux et nous : l'argent est là, on n'y touchera pas. or_ : combien il brille."""
    R=random.Random(5); s=D([(-20,1150),(1100,1150),(1100,1236),(-20,1236)],'#5a2414')+D([(250,1150),(830,1150),(930,1236),(150,1236)],'#8f4a1e')+D([(360,1150),(720,1150),(780,1236),(300,1236)],'#b9792c')
    s+=tr('M-20 1151H1100',OC,3.4)+tr('M-20 1178H1100M-20 1206H1100','#47190f',2.4)
    s+=D([(-20,1236),(1100,1236),(1100,1400),(-20,1400)],'#1a080a')+D([(-20,1232),(1100,1232),(1100,1252),(-20,1252)],'#3d1510')+tr('M-20 1233H1100',OC,4)
    for i in range(7): x=-34+i*166; s+=bloc(x,1272,150,120,'#260c0e',a=0)+tr(f'M{x} 1392V1272H{x+150}','#6b3a16',3)
    # à gauche : le boulier et le coffret ouvert ; à droite : les piles
    s+=g('translate(60 0)',D([(-46,1222),(-46,1122),(150,1122),(150,1222)],NR)+tr('M-46 1222V1122H150V1222Z',teinte('#4a2415',OC,.45+.4*or_),7)+''.join(tr(f'M-42 {1139+18*i}H146','#6b3a16',2.4)+''.join(el(x,1139+18*i,6.2,8,(RG if (q+i)%5==0 else teinte('#6b3a16',OC,.35+.55*or_))) for q,x in enumerate([-34+13*k for k in range(3+(i*2)%4)]+[138-13*k for k in range(6-(i*2)%4)])) for i in range(5)))
    for x,y,r,n in ((1010,1176,40,15),(918,1174,38,8),(846,1178,34,4),(1062,1214,46,11),(966,1212,44,6),(880,1216,40,3),(255,1184,34,6),(318,1212,36,3)): s+=pile(x,y,r,n,or_,R,-1 if x>540 else 1)
    for x,y in ((800,1212),(756,1186),(396,1190),(700,1218)): s+=el(x,y+4,24,7,'#3a1713')+el(x,y,24,7,teinte('#6b4a18',OC,or_))+el(x,y,16,4,teinte('#4a2415',OD,or_))
    return s
def tete(b=0.):
    """De dos, comme lui : cheveux en bataille, pas d'oreilles, le col du manteau relevé."""
    return g(f'translate({CX} {CY+150}) rotate({b})',S([(-32,60,1),(-34,6),(-50,-14),(-60,-46),(-66,-82),(-60,-112),(-44,-134),(-18,-149),(12,-152),(40,-141),(56,-124),(76,-122,1),(67,-98),(65,-76),(62,-48),(51,-14),(34,6),(32,60,1)],OM)+S([(-84,92,1),(-66,40),(-56,2,1),(-36,-4),(0,0),(36,-4),(56,2,1),(66,40),(84,92,1)],OM))
def epaules(dy=0,w=1.): return S([(CX+x*w,CY+y+dy,*r) for x,y,*r in [(-30,176),(-110,206),(-172,250),(-196,330),(-204,420,1),(204,420,1),(196,330),(172,250),(110,206),(30,176)]],OM)
def ombre1():
    """Il lève la hache à deux mains."""
    s=tete(-3)+epaules()
    m=lambda u: (mix(352,748,u),mix(232,334,u)); a,b=m(.02),m(1)
    s+=membre([(700,744),(806,556),m(.88)],(46,33,21),OM)+membre([(384,744),(338,530),m(.52)],(46,33,21),OM)
    s+=tr('M%.0f %.0fL%.0f %.0f'%(*a,*b),OM,26)+el(*m(.88),27,26,OM)+el(*m(.52),27,26,OM)
    return s+g(f'translate({m(.07)[0]:.0f} {m(.07)[1]:.0f}) rotate(14.4)',S([(-32,-34,1),(32,-34,1),(34,34,1),(42,78),(76,128,1),(0,150),(-78,126,1),(-42,78),(-34,34,1)],OM))
def ombre2():
    """La même ombre, bras baissés ; à la place de la hache, le chapeau de l'Empereur."""
    return tete()+epaules()+g(f'translate({CX} {CY+66}) scale(.80)',S(BIC,OM))+g(f'translate({CX} {CY+66}) scale(.80)',tr('M-250 0C-200 -40 -146 -92 -74 -120C-26 -136 26 -136 74 -120C146 -92 200 -40 250 0','#8a2a26',5)+el(84,-28,25,25,RG)+el(84,-28,13,13,IV))
def ombre3():
    """Le chapeau est tombé, la tête aussi ; les barreaux sont là, et personne ne les a posés."""
    s=g('translate(0 34)',tete(0)+epaules(0,.93))
    for i in range(-2,2): x=CX+(i+.5)*156; s+=bloc(x-13,CY-RD-10,26,2*RD+20,NR,a=0)+tr(f'M{x-9} {CY-RD}V{CY+RD}','#6b3a16',3)
    for y in (CY-146,CY+214): s+=bloc(CX-RD-10,y,2*RD+20,24,NR,a=0)+tr(f'M{CX-RD} {y+2}H{CX+RD}','#6b3a16',3)
    return s
def vieille():
    """La même qu'à l'escalier ; les franges sont ocre : rouges, elles gouttaient."""
    return vieille_dos().replace(f'stroke="{RG}" stroke-width="1.7"',f'stroke="{OC}" stroke-width="1.7"')
def scene(ombre,qui,l=1.,or_=1.,coul=(IV,'#efd48c')):
    s=fond(NR)+mur(l)+boiserie()+gravure(226,872,74,92,0)+gravure(854,872,74,92,1)+rond(coul)+clip(rond_d(),ombre)
    s+=rayons(l)
    for a,b,o in ((-60,330,.05),(330,620,.05),(640,1060,.05)): s+=D([(CX+(a-540)*.35,CY+RD+14),(CX+(b-540)*.35,CY+RD+14),(b+120,1150),(a-120,1150)],IV,o)
    return s+qui+comptoir(or_)+poussiere(60,(190,160,890,1100),IV,3)
def p1(): return scene(ombre1(),au(540,1232,2.05,vieille()),1.,.45)
def p2(): return scene(ombre2(),lui(540,1224,1.95),1.,1.)
def p3(): return scene(ombre3(),lui(540,1224,1.95),.8,.8)
def p4():
    """La planche 4 déjà montrée, son soleil mis à la place et à la taille du rond : pour juger le raccord."""
    import inspect
    c=inspect.getsource(SC.p4).replace('def p4','def q4_')
    for a,b in (("ciel(cx,520,","ciel(cx,478,"),("[900,760,640,530,430,345]","[1000,860,740,620,510,420]"),("el(cx,520,250,250,IV)","el(cx,478,330,330,IV)"),("(cx-250,470),(cx+250,452),(cx+250,462),(cx-250,482)","(cx-326,430),(cx+326,412),(cx+326,424),(cx-326,444)"),("(cx-240,585),(cx+240,570),(cx+240,584),(cx-240,600)","(cx-318,566),(cx+318,550),(cx+318,566),(cx-318,582)")):
        assert a in c,a; c=c.replace(a,b)
    exec(c,SC.__dict__); return SC.q4_()
if __name__=='__main__':
    for n in NUM: rend(f'ouverture-{n}',globals()['p'+n]())
