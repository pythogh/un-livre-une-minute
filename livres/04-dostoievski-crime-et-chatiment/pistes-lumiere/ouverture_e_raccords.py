"""Les trois raccords de l'ouverture, en images intermédiaires (essai, pas encore une animation). python3 ouverture_e_raccords.py"""
import os
from ouverture_e import *
import cv2, numpy as np
def tas(u):
    """Les gages rentrent dans le sol, les pièces montent à leur place, du fond vers nous."""
    def q(x,y,r,f,R,g_,m):
        st=R.getstate(); a=gages(x,y,r,f,R,g_,m); R.setstate(st); b=pile(x,y,r,R.choice([5,7,8,10,12,14])+m*2,f,R,g_)
        k=max(0,min(1,u*1.9-(1-f)*.8)); sous=lambda s_,d: clip(rect(x-r*2.2,-40,x+r*2.2,y+r*.3),g(f'translate(0 {d:.1f})',s_))
        return (sous(a,k*2*r*5) if k<.5 else '')+(sous(b,(1-k)*2*r*6) if k>.5 else '')
    return q
def forme12(u):
    """La porte se resserre : le rond ne bouge pas, les montants se pincent en serrure."""
    a=mix(0,.916,u); X=lambda s_: CX2+s_*KR*math.cos(math.asin(a)) ; Y=CY2+KR*a; b=mix(1,.80,u)
    return f'M{X(-1):.1f} {Y:.1f}A{KR} {KR} 0 {1 if u>.01 else 0} 1 {X(1):.1f} {Y:.1f}L{CX2+KR*b:.1f} {YB:.0f}H{CX2-KR*b:.1f}Z'
def r12(u):
    F=forme12(rampe(.35,1,u)); s=fond_()+lisere(F)+eclat_(F)+loin_(F).replace('<g ','<g opacity="%.2f" '%rampe(.5,1,u),1)+reflet(F)+allee()+bords(tas(u))+rayons_(); dy=1250*u**1.5
    y=c(0,0,4.1)[1]; bas=dy+566
    x=540; s+=D([(x-26,y-4),(x+26,y-4),(x+124,1400),(x-124,1400)],NR,.88)
    s+=(au(x,y+2,1.5,vieille().replace(C2,IV)) if bas<y-30 else lui(x,y,1.62))
    return s+g(f'translate(0 {dy:.0f})',hache_geante())
def dome23(u):
    """La serrure s'ouvre en cage : un seul contour, qui s'élargit."""
    n=120; W=258; yt=112; yh=CY2+30
    A=[(CX2-KR*.80,YB)]+[(CX2+KR*math.cos(t),CY2+KR*math.sin(t)) for t in np.linspace(math.pi-1.157,2*math.pi+1.157,60)]+[(CX2+KR*.80,YB)]
    def bz(P,t): return tuple((1-t)**3*P[0][i]+3*t*(1-t)**2*P[1][i]+3*t*t*(1-t)*P[2][i]+t**3*P[3][i] for i in (0,1))
    B=[(CX2-W,YB)]+[bz([(CX2-W,yh),(CX2-W,yh-190),(CX2-120,yt),(CX2,yt)],t) for t in np.linspace(0,1,40)]+[bz([(CX2,yt),(CX2+120,yt),(CX2+W,yh-190),(CX2+W,yh)],t) for t in np.linspace(0,1,40)][1:]+[(CX2+W,YB)]
    a,b=(regulier(np.array(P),n) for P in (A,B)); return poly([tuple(q) for q in a*(1-u)+b*u])
def r23(u):
    F=dome23(rampe(0,.75,u)); k=rampe(0,.8,u); s=fond_()+lisere(F).replace('stroke-width="34"',f'stroke-width="{34*(1-k):.1f}"').replace('stroke-width="14"',f'stroke-width="{14*(1-k)+.1:.1f}"')
    T=[(2.6,'#a8381f'),(2.0,'#c9762a'),(1.5,OD),(1.22,OC),(1.0,IV)]
    s+=clip(F,fond(teinte('#efd48c','#7c1220',k))+ellipse2([(a,teinte('#efd48c' if a>1 else IV,t,k)) for a,t in T]))+allee()
    # les piles rentrent dans le sol, les colonnes descendent du plafond
    def q(x,y,r,f,R,g_,m): b=pile(x,y,r,R.choice([5,7,8,10,12,14])+m*2,f,R,g_); return clip(rect(x-r*2,-40,x+r*2,y+r*.3),g(f'translate(0 {rampe(0,.5,u)*r*6.5:.1f})',b)) if u<.5 else ''
    s+=bords(q)+g(f'translate(0 {-(1-rampe(.3,1,u))*1250:.0f})',bords(colonne,(3,2,1,0),.52,1.42))
    return s+g(f'translate(0 {-(1-rampe(.15,.95,u))*960:.0f})',cage())+rayons_()+quelquun()
def r34(u):
    k=rampe(0,.8,u); s=fond(teinte(NR,'#7c1220',k))+halo(CX2,CY2+150,640,RG,8,.10*(1-k),1.05)
    s+=ellipse2([(1+(a-1)*k,t) for a,t in ((4.9,'#9a1626'),(4.1,'#b31a2b'),(3.35,RG),(2.75,'#d8482f'),(2.25,'#e08a45'),(1.86,OC),(1.62,IV))])
    mont=rampe(.05,.8,u); ciel_=rect(-40,-40,1120,YB+2)
    s+=clip(ciel_,g(f'translate(0 {(1-mont)*420:.0f})',ville_(YB-26,[q for q in range(-10,1100,66) if abs(q-540)>250],random.Random(5),'#6d101d',(30,96),70)))+D([(-20,YB),(1100,YB),(1100,1400),(-20,1400)],RX)+allee(1.0)
    s+=clip(ciel_,g(f'translate(0 {(1-mont)*860:.0f})',cathedrale()))
    s+=g(f'translate(0 {-rampe(0,.6,u)*1250:.0f})',bords(colonne,(3,2,1,0),.52,1.42))
    def q(x,y,r,f,R,g_,m): b=facade(x,y,r,f,R,g_,m); return clip(rect(x-r*2,-40,x+r*2,y+2),g(f'translate(0 {(1-rampe(.4,1,u))*r*6.5:.1f})',b)) if u>.4 else ''
    s+=bords(q,(2,1,0),.62,1.46)+g(f'translate(0 {-rampe(.45,1,u)*1000:.0f})',cage())
    return s+rayons_()+quelquun()
if __name__=='__main__':
    from PIL import Image,ImageDraw,ImageFont; os.chdir(SORTIE)
    F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; b=ImageFont.truetype(F,28); os.makedirs('/tmp/rac',exist_ok=True)
    L=[('1 → 2 · La hache tombe devant elle et l’efface ; la porte se resserre en serrure ; les gages deviennent de l’or',1,r12,(.30,.58,.80),2),('2 → 3 · La serrure s’élargit, la cage descend sur sa forme ; l’or rentre dans le sol, les colonnes descendent',2,r23,(.28,.52,.76),3),('3 → 4 · La cathédrale monte dans la cage, qui s’envole ; le rond grandit et devient le soleil',3,r34,(.30,.55,.78),4)]
    w,h=560,705; B=Image.new('RGB',(5*w+6*18,3*(h+66)+10),'#f4efe0'); d=ImageDraw.Draw(B)
    for r,(t,a,f,us,z) in enumerate(L):
        y=r*(h+66); d.text((18,y+16),t,fill='#221d20',font=b); I=[Image.open(f'ouverture-{a}e.jpg')]
        for u in us: im=MT(cv2.cvtColor(image(f(u)),cv2.COLOR_RGB2BGR),0); I.append(Image.fromarray(cv2.cvtColor(im,cv2.COLOR_BGR2RGB)))
        I.append(Image.open(f'ouverture-{z}e.jpg'))
        for q,im in enumerate(I): B.paste(im.resize((w,h),Image.LANCZOS),(18+q*(w+18),y+58))
    B.save('ouverture-e-raccords.jpg',quality=90)
