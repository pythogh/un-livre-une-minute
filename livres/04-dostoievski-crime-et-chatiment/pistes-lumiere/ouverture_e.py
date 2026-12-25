"""Ouverture, planches 1 à 4, d'après la serrure de planche-2-lumiere.jpg (images fixes). python3 ouverture_e.py [1 2 3 4]
Une forme de lumière géante, au même endroit, qui change : la porte sous la hache (1), la serrure (2), la cage (3), la coupole (4).
L'allée, le rond et la silhouette ne bougent pas ; ce qui borde l'allée change sur place : gages, pièces, colonnes, façades."""
import sys; CE=sys.argv[1:] or ['1','2','3','4']
from ouverture_d import *
import planches as PL
PL.Zf=5.; ZF=5.; CX2,CY2,KR=540,372,176; YB=c(0,0,ZF)[1]
PLACES=(4.7,4.15,3.6,3.1,2.62,2.2,1.85,1.55)
def fond_(): return fond(NR)+halo(CX2,CY2+150,640,RG,8,.10,1.05)+halo(CX2,CY2+90,330,OC,5,.09,1.15)
def allee(large=1.,R=None):
    R=R or random.Random(7)
    def lum(x,z,i,j,R):
        l=(.62+.10*(ZF-z))*large; e=abs(x)/l
        return R.choice([IV,IV,'#efd48c',OC] if z>3.2 else ['#efd48c',OC,OC,IV] if z>1.9 else [OC,'#d0a13c',OD]) if e<.72 else R.choice([OC,OD] if z>2.6 else [OD,'#8f6420']) if e<1.02 else R.choice([RG,RF]) if e<1.3 else R.choice([RN,RX,'#210a0d'])
    return sol(lum,R)
def bords(quoi,rangs=(4,3,2,1,0),pas=.40,x0=1.18):
    """Les deux masses sombres qui bordent l'allée, du fond vers nous."""
    R=random.Random(7); s=''
    for zz in PLACES:
        f=max(0,min(1,(zz-1.35)/3.2))
        for g_ in (-1,1):
            for m in rangs:
                x,y=c(g_*(x0+.05*(ZF-zz)+m*pas+R.uniform(-.05,.05)),0,zz+R.uniform(-.1,.1))
                if -200<x<1280: s+=quoi(x,y,1100/zz*.17,f*(1-.13*m),R,g_,m)
    return s
def rayons_(): return ''.join(D([(CX2+a-w0,CY2),(CX2+a+w0,CY2),(x1+w1,1400),(x1-w1,1400)],IV,o) for a,w0,x1,w1,o in ((-60,30,120,120,.07),(-15,26,400,110,.08),(30,26,690,110,.08),(70,30,980,120,.07)))
def quelquun(k=1.62,z=4.1): x,y=c(0,0,z); return D([(x-24,y-4),(x+24,y-4),(x+120,1400),(x-120,1400)],NR,.88)+lui(x,y,k)
def lisere(d): return p(d,'none',OF,34)+p(d,'none',OC,14)
PORTE=f'M{CX2-KR} {YB:.0f}V{CY2}A{KR} {KR} 0 0 1 {CX2+KR} {CY2}V{YB:.0f}Z'
SERRURE=f'M{CX2-KR*.40:.0f} {CY2+KR*.915:.0f}A{KR} {KR} 0 1 1 {CX2+KR*.40:.0f} {CY2+KR*.915:.0f}L{CX2+KR*.80:.0f} {YB:.0f}H{CX2-KR*.80:.0f}Z'
def eclat_(d): return clip(d,fond(IV)+D([(CX2-300,CY2+210),(CX2+300,CY2+130),(CX2+300,1000),(CX2-300,1000)],'#efd48c'))
def reflet(d): return clip(d,D([(CX2-KR,CY2-KR),(CX2+KR*.2,CY2-KR),(CX2-KR*.3,YB),(CX2-KR*1.4,YB)],'#ffffff',.35))
def gages(x,y,r,f,R,g_,m):
    """Des gages empilés : coffrets en bas, une montre, un samovar, une icône au sommet."""
    s=''; yy=y; a=teinte('#120a07',OF,.12+.35*f); b=teinte('#3a2412',OC,.25+.75*f); n=R.choice([2,3,3,4])
    for i in range(n):
        w=r*R.uniform(.86,1.06); h=r*R.uniform(.50,.72); dx=R.uniform(-.08,.08)*r; X=x+dx
        s+=bloc(X-w,yy-h,2*w,h,a,a=0)+bloc(X-w if g_>0 else X+w*.62,yy-h,w*.38,h,b,a=0)+tr(f'M{X-w} {yy-h*.68}H{X+w}',NR,max(2,r*.06))+tr(f'M{X-w} {yy}H{X+w}',NR,max(2,r*.05))+el(X,yy-h*.62,r*.09,r*.11,b); yy-=h
    k=R.choice([0,3,2,1,0]); return s+g(f'translate({x:.1f} {yy:.1f})',g(f'translate({-g_*r*.09:.1f} 0)',objet(k,r*1.05,b,NR))+objet(k,r*1.05,a if f<.3 else teinte(OF,OD,f),teinte('#3a2412',OC,f)))
def hache_geante():
    """Suspendue au-dessus d'elle, le tranchant vers le bas ; le manche sort du cadre."""
    lame='M446 250H640V350C646 430 676 486 716 516Q540 616 364 516C404 486 434 430 440 350Z'
    m=[(600,268,1),(840,262),(1120,276,1),(1120,342,1),(840,330),(600,334,1)]
    s=g('translate(0 -5)',S(m,OC)+p(lame,OC))+S(m,NR)+p(lame,'#140a08')+p('M716 516Q540 616 364 516L390 492Q540 574 690 492Z',OC)+p('M690 492Q540 574 390 492L404 476Q540 548 676 476Z',OF)+tr('M716 516Q540 616 364 516',NR,7)
    return s+tr('M446 292H640',OF,5)+tr('M660 286C800 278 960 282 1100 296M700 314C820 308 980 312 1100 324',OF,4)+el(543,302,13,13,OD)
def p1():
    s=fond_()+lisere(PORTE)+eclat_(PORTE)+reflet(PORTE)+allee()+bords(gages)+rayons_()
    x,y=c(0,0,4.1); s+=D([(x-34,y-4),(x+34,y-4),(x+130,1400),(x-130,1400)],NR,.88)+hache_geante()+au(x,y+2,1.5,vieille().replace(C2,IV))
    return s+poussiere(90,(170,200,910,1200),IV,3)
def loin_(d):
    v='#cfa049'; a='#b9862a'
    q=ville_(YB-30,range(360,740,44),random.Random(2),'#dcb65c',(10,54),46)+coupole(CX2-36,YB-34,.60,v,a).replace(OC,'#d9ae4e').replace(OD,v)+D([(606,YB),(612,YB-232),(618,YB)],a)
    return clip(d,q)
def p2():
    s=fond_()+lisere(SERRURE)+eclat_(SERRURE)+loin_(SERRURE)+reflet(SERRURE)+allee()
    s+=bords(lambda x,y,r,f,R,g_,m: pile(x,y,r,R.choice([5,7,8,10,12,14])+m*2,f,R,g_))+rayons_()+quelquun()
    return s+poussiere(110,(170,200,910,1200),IV,3)
def colonne(x,y,r,f,R,g_,m):
    """Une colonne de pierre : un côté prend la lumière."""
    a=teinte('#120a07','#4a1218',.15+.6*f); b=teinte('#2a1410',OC,.15+.75*f); w=r*.62
    s=bloc(x-w,-20,2*w,y+20-r*.4,a,a=0)+bloc(x-w if g_>0 else x+w*.66,-20,w*.34,y+20-r*.4,b,a=0)+''.join(tr(f'M{x+q*w:.1f} -20V{y-r*.45:.1f}',NR,max(1.6,r*.05)) for q in (-.25,.12,.45))
    return s+bloc(x-w*1.4,y-r*.42,w*2.8,r*.42,a,a=0)+tr(f'M{x-w*1.4:.1f} {y-r*.42:.1f}H{x+w*1.4:.1f}',b,max(2,r*.07))
def cage():
    s=''; W=258; yt=112; yh=CY2+30
    # les barreaux du fond, puis ceux de devant ; la porte est au milieu
    f=lambda d,w: tr(d,NR,w+7)+tr(d,OD,w)+g('translate(-2 0)',tr(d,IV,w*.28))
    def barre(u,yb_): x=CX2+u*W; e=abs(u); xt=CX2+u*26; return f'M{x:.1f} {yb_:.1f}V{yh}C{x:.1f} {mix(yh-150,yh-190,e):.0f} {mix(xt,CX2+u*120,.6):.1f} {yt+12+16*e:.0f} {xt:.1f} {yt+6:.0f}'
    s+=''.join(tr(barre(u,YB-14),'#6b3a16',5) for u in (-.88,-.66,-.44,-.2,0,.2,.44,.66,.88))
    s+=f(f'M{CX2-W} {yh}Q{CX2} {yh+44} {CX2+W} {yh}',9)
    for u in (-1,-.78,-.55,.55,.78,1): s+=f(barre(u,YB+4),11)
    for u in (-.27,0,.27): x=CX2+u*W; d=f'M{x:.1f} 560V{yh+(42 if u==0 else 38):.0f}V{yh}C{x:.1f} {yh-150} {CX2+u*60:.1f} {yt+20} {CX2+u*26:.1f} {yt+6}'; s+=f(d,11)
    a,b=CX2-.55*W,CX2+.55*W; s+=f(f'M{a} 560H{b}',12)
    # le portillon, ouvert vers nous sur ses gonds
    P=lambda u,v: (b+u*96,mix(560+u*-34,YB+4+u*58,v)); s+=''.join(f('M%.1f %.1fL%.1f %.1f'%(*P(u,0),*P(u,1)),10 if u in (0,1) else 7) for u in (0,.33,.66,1))+''.join(f('M%.1f %.1fL%.1f %.1f'%(*P(0,v),*P(1,v)),9) for v in (0,.5,1))
    for sg,w in ((-1,W-.55*W),(1,W-.55*W)): x0_,x1_=sorted((CX2+sg*W*1.04,CX2+sg*.55*W)); s+=bloc(x0_,YB-4,x1_-x0_,20,NR,a=0)+bloc(x0_,YB-4,x1_-x0_,9,OC,a=0)
    s+=f(f'M{CX2} {yt+4}V{yt-12}',12)+el(CX2,yt-42,30,30,'none',NR,20)+el(CX2,yt-42,30,30,'none',OC,11)+tr(f'M{CX2} {yt-72}V-20',NR,14)+tr(f'M{CX2} {yt-72}V-20',OD,7)
    return s
def cathedrale():
    s=''; x=CX2; v,w,o='#5a0d19','#7c1220','#3a0a12'
    # le corps, le portique, le tambour, la coupole dorée : son rond est celui de la serrure
    s+=bloc(x-292,712,584,YB-708,v,a=0)+bloc(x-308,698,616,20,OD,a=0)+''.join(bloc(x+q-20,752,40,96,o,a=0)+el(x+q,752,20,20,o) for q in (-250,250))
    s+=''.join(bloc(x+g_*212-46,628,92,74,v,a=0)+bloc(x+g_*212-52,622,104,10,OD,a=0)+S([(x+g_*212-46,624,1),(x+g_*212-40,586),(x+g_*212,560),(x+g_*212+40,586),(x+g_*212+46,624,1)],OD)+tr(f'M{x+g_*212} 562V530M{x+g_*212-10} 542H{x+g_*212+10}',OD,5) for g_ in (-1,1))
    s+=bloc(x-150,470,300,232,v,a=0)+''.join(bloc(x-141+q*36.6,494,17,176,OC if q in (0,1,2) else OD,a=0) for q in range(8))+bloc(x-168,670,336,30,w,a=0)+tr(f'M{x-168} 670H{x+168}',OC,5)+bloc(x-172,466,344,26,w,a=0)+tr(f'M{x-172} 466H{x+172}',OC,5)
    dm=[(x-158,464,1),(x-162,CY2),(x-118,CY2-118),(x-40,CY2-172),(x+40,CY2-172),(x+118,CY2-118),(x+162,CY2),(x+158,464,1)]; s+=S(dm,OD)+S([(x-158,464,1),(x-162,CY2),(x-118,CY2-118),(x-40,CY2-172),(x-14,CY2-176),(x-60,CY2-96),(x-78,CY2),(x-76,464,1)],OC)+''.join(tr(f'M{x+q*.2:.0f} {CY2-172}C{x+q*.8:.0f} {CY2-130} {x+q} {CY2-40} {x+q} 462','#8f6420',4) for q in (-120,-44,44,120))
    s+=bloc(x-30,150,60,52,v,a=0)+''.join(bloc(x-24+q*15,158,7,40,OC,a=0) for q in range(4))+S([(x-34,152,1),(x-26,120),(x,96),(x+26,120),(x+34,152,1)],OC)+tr(f'M{x} 98V48M{x-15} 66H{x+15}',OD,7)
    s+=D([(x-176,752),(x,690),(x+176,752)],w)+tr(f'M{x-176} 752L{x} 690L{x+176} 752Z',OC,5)+bloc(x-164,754,328,YB-752,o,a=0)+''.join(bloc(x-160+q*42.4,756,23,YB-756,IV if q in (3,4) else OC if q in (2,5) else OD,a=0) for q in range(8))
    return s
def p3():
    """Une cage grande ouverte ; il y entre tout seul."""
    s=fond_(); W=258; yt=112; yh=CY2+30
    dome_=f'M{CX2-W} {YB:.0f}V{yh}C{CX2-W} {yh-190} {CX2-120} {yt} {CX2} {yt}C{CX2+120} {yt} {CX2+W} {yh-190} {CX2+W} {yh}V{YB:.0f}Z'
    s+=clip(dome_,fond('#7c1220')+ellipse2(((2.6,'#a8381f'),(2.0,'#c9762a'),(1.5,OD),(1.22,OC),(1.0,IV))))
    s+=allee()
    # les ombres des barreaux, couchées jusqu'à nous
    for u in (-1,-.78,-.55,.55,.78,1): x=CX2+u*W; s+=D([(x-6,YB),(x+6,YB),(CX2+u*W*2.5+20,1400),(CX2+u*W*2.5-20,1400)],NR,.62)
    s+=bords(colonne,(3,2,1,0),.52,1.42)
    s+=cage()
    s+=rayons_()+quelquun(); return s+poussiere(90,(170,200,910,1200),IV,3)
def ellipse2(cs): return ''.join(el(CX2,CY2,round(KR*a,1),round(KR*a,1),t) for a,t in cs)
def facade(x,y,r,f,R,g_,m):
    a=teinte('#120608','#7a1422',.15+.8*f); b=teinte('#3a1410',OC,.2+.8*f); w=r*1.12; h=r*R.uniform(3.6,4.8)
    s=bloc(x-w,y-h,2*w,h,a,a=0)+bloc(x-w if g_>0 else x+w*.8,y-h,w*.2,h,b,a=0)+D([(x-w*1.08,y-h),(x-w*.8,y-h-r*.42),(x+w*.8,y-h-r*.42),(x+w*1.08,y-h)],teinte(a,NR,.45))+tr(f'M{x-w*1.08:.1f} {y-h:.1f}H{x+w*1.08:.1f}',b,max(2,r*.05))+bloc(x+w*.2,y-h-r*.8,w*.26,r*.5,teinte(a,NR,.45),a=0)
    for q in range(5):
        for z in (-.52,-.06,.40): s+=bloc(x+z*w-(0 if g_<0 else -.08*w),y-h+r*(.34+q*.92),w*.28,r*.52,OC if R.random()<.18 else teinte(a,NR,.6),a=0)
    return s
def p4():
    """Saint-Isaac au bout de l'allée, dans un soleil qui mange le ciel."""
    s=fond('#7c1220')+ellipse2(((4.9,'#9a1626'),(4.1,'#b31a2b'),(3.35,RG),(2.75,'#d8482f'),(2.25,'#e08a45'),(1.86,OC),(1.62,IV)))
    x,k=CX2,KR; v,w,o='#5a0d19','#7c1220','#3a0a12'
    s+=ville_(YB-26,[q for q in range(-10,1100,66) if abs(q-540)>250],random.Random(5),'#6d101d',(30,96),70)+D([(-20,YB-20),(1100,YB-20),(1100,YB+2),(-20,YB+2)],'#5a0d19')+D([(-20,YB),(1100,YB),(1100,1400),(-20,1400)],RX)+allee(1.0)
    s+=cathedrale()
    s+=bords(facade,(2,1,0),.62,1.46)+rayons_()+quelquun(); return s+poussiere(60,(170,200,910,1200),IV,3)
if __name__=='__main__':
    for n in CE: rend(f'ouverture-{n}e',globals()['p'+n]())
