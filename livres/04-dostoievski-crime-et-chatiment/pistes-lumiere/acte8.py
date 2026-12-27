# ================================================================ retouches du 27 décembre, 1 h 22 (lu en dernier par acte3_anim.py)
# ---- 4 : le dessus de la rive ne passe plus devant ses pieds ; la même rive qu'avant le raccord
import passages as PA8, glissade as GL8
def fin8(): y=PA8.lisse4(1105); return D([(1090,y),(1500,y+10),(1900,y+30),(1900,1650),(1090,1650)],J8)+D([(-60,1410),(1900,1410),(1900,1650),(-60,1650)],J8)
def butte8(t): return PA8.sol4(t)[0]+fin8()                       # exactement la rive du plan 4 (passages.py), au pixel près
TH.butte=butte8
_refait('plan567','theorie.py',[("homme_fin(t)+butte()","butte(t)+homme_fin(t)"),("noir(butte())","noir(butte(t))")],TH.__dict__)
# ---- 9 → 10 : la caméra recule encore quand elle commence à plonger : elle ne s'arrête jamais
AA._KF=_P([20.0,20.75,21.0,21.4,21.8,22.15,22.6,23.2,23.8,24.5,25.2,25.9,26.6,27.25,27.75,30.],[1.974,1.974,1.863,1.23,.48,.16,-.02,-.19,-.42,-.74,-.965,-1.105,-1.21,-1.285,math.log(.27),math.log(.27)])
AA.lum_fixe=functools.lru_cache(None)(lambda n: AA.lum9(29.,n))
_sA8=sceneA
def sceneA(t):
    r=_sA8(t)
    if TH.T10<=t<27.75: r=[AA.RU(t,q) for q in r]
    return r
# ---- 12 : le faisceau est d'abord plus large que le tapis, puis ses deux bords glissent vers le milieu
LG8=lambda t: .17*(1-TH.avance(31.10,32.60,t,.35,.45))
AA.LG8=LG8
_refait('escalier','acte2_anim.py',[("cl=Z(*q((-.62,hh,cz),(.62,hh,cz),(.55,HF+.02,zh),(.50,HF+.02,ZP),(-.50,HF+.02,ZP),(-.55,HF+.02,zh)))","lg=LG8(t); cl=Z(*q((-.62-lg,hh,cz),(.62+lg,hh,cz),(.55+lg,HF+.02,zh),(.50+lg,HF+.02,ZP),(-.50-lg,HF+.02,ZP),(-.55-lg,HF+.02,zh)))"),
  ("de=Z(*q((-.95,hh-.6,cz),(.95,hh-.6,cz),(.80,HF,zh),(.80,HF,ZP),(-.80,HF,ZP),(-.80,HF,zh)))","de=Z(*q((-.95-lg,hh-.6,cz),(.95+lg,hh-.6,cz),(.80+lg,HF,zh),(.80+lg,HF,ZP),(-.80-lg,HF,ZP),(-.80-lg,HF,zh)))")],AA.__dict__)
escalier=AA.escalier
_refait('manteau6','acte6.py',[
    # 27 décembre, 14 h 32 : libéré du poids de la hache, le cordon remonte et sort par le haut (il disparaissait d'un coup)
    ("if ht<1700: an=","if t<30.62: an="),("s+=ax(tr(an,J8,15)+tr(an,J1,6)+T_(","s+=ax(T_(0,-620*TH.avance(30.02,30.60,t,.45,.1),tr(an,J8,15)+tr(an,J1,6))+T_("),
    ("cl+=ro(clip(ct,PLEIN)); de+=ro(clip(ct,PLEIN))","cl+=ro(clip(ct,PLEIN)) if u<1 else ''; de+=ro(clip(ct,PLEIN)) if u<1 else ''")],globals())
manteau4=manteau6
# ---- 26 : une vraie glace : elle craque et tombe d'un coup ; la caméra est surprise et la rattrape
TL7,TS0=63.95,63.98; TB8=TS0+.36; TS1=TS0+.62; DH8=11500.      # la chute dure 0,36 s, sans freiner ; la caméra arrive juste après
def pointes8(t,t0,X,Y,n,g0,seed):
    """Les petits éclats qui giclent : des pointes de verre, claires, avec leur arête noire."""
    x=t-t0
    if not 0<=x<.7: return ''
    R=random.Random(seed); s=''
    for i in range(n):
        a=2*math.pi*(i+R.uniform(-.4,.4))/n; v=R.uniform(700,1900)*g0; r0=R.uniform(150,300); px=X+math.cos(a)*(r0+v*x); py=Y+math.sin(a)*(r0+v*x*.8)-260*x+3200*x*x; l=R.uniform(26,78)*min(1,x/.04+.2); w=l*R.uniform(.22,.42); c=(J0,J1,J0,J2)[i%4]
        if -80<px<1160 and py<1450: s+=g(f'translate({px:.1f} {py:.1f}) rotate({math.degrees(a)+R.uniform(-600,600)*x:.1f})',D([(-l*.6,-w*.4),(l*.7,0),(-l*.3,w*.7)],c)+tr(f'M{-l*.6:.1f} {-w*.4:.1f}L{l*.7:.1f} 0L{-l*.3:.1f} {w*.7:.1f}Z',J8,2.4))
    return s
_refait('plan2627','acte4_fin.py',[("if sol: return Sl(sol27())+morc,PLEIN,PLEIN","if sol: return (Sl(sol27()),morc),cl[len(p(trou,BL)):],PLEIN"),("(Sl(D([(180,200),(420,200),(300,900),(120,900)],J2,.7)) if v>.98 else '')","''")],globals())      # et plus d'ombre à gauche dans l'éclat
_refait('plan26','acte7.py',[
  ("cam=HD*TH.avance(TS0,TS1,t,.86,.06)","chu=min(1,max(0,(t-TS0)/.36)**2); cam=HD*TH.avance(TS0+.09,TS1,t,.50,.42)"),
  ("a=t-(TL7+.13*(1-(c[1]-90)/830)+R.uniform(0,.05))","a=t-(TL7+.05*(1-(c[1]-90)/830)+R.uniform(0,.025))"),("+5200*a*a","+DH8*a*a"),("k=min(1,a/.08)","k=min(1,a/.06)"),
  ("G_(clip(d_,verre)+tr(d_,J8,3))","G_(clip(d_,TOUTC(J1)+bandes7(min(t,64.6),R.choice((-1,1))*2600*a))+tr(d_,J8,3))"),
  ("s+=tomb+table25_()","s+=tomb+pointes8(t,TL7,548,520,26,1.,5)+table25_()"),
  ("s+=T_(0,HD-cam,clip(rect(-300,yb-HD,1400,1700),f0))","jet=1-(1-min(1,max(0,(t-TB8)/.30)))**3; je=lambda q: (pose(540,620,.25+.75*jet,540,620,q) if jet<1 else q) if jet>0 else ''; m0=je(m0); s+=T_(0,HD-cam,clip(rect(-300,yb-HD,1400,1700),f0[0]+je(f0[1])))"),
  ("v=TH.avance(TS0,TS1,t,.86,.06)","v=chu"),("xb=t-TS1; reb=-46*abs(math.sin(13*xb))*math.exp(-8*xb) if xb>0 else 0;","xb=t-TB8; reb=(-64*abs(math.sin(14*xb))*math.exp(-8*xb) if xb>0 else 0)+HD*chu-cam;"),
  ("+pose(540,640,push,540,640,T_(-470*(1-sm(64.95,65.62,t)),0,D([(180,200),(420,200),(300,900),(120,900)],J2,.7)))",""),
  ("T_(*se,zo(bandes7(","T_(se[0],se[1]+reb,zo(bandes7("),
  ("s+=clip(dm,ce)+(tr(dm","s+=pointes8(t,TB8,540,640+HD-cam,20,.8,9)+clip(dm,ce)+(tr(dm")],globals())
_p26=plan26
def plan26(t):
    r=_p26(t); x=t-TB8
    if 0<x<.6: r=[T_(9*math.exp(-9*x)*math.sin(70*x),20*math.exp(-9*x)*math.cos(62*x),q) for q in r]; r[1]=TOUTC(NN)+r[1]
    return r
# ---- 4 : au moment où les vagues prennent vie, les reflets et l'horizon gardent exactement leur place
_refait('fleuve7','acte7.py',[("v=a/640; l=180*(1+.8*v); w=180*w*(1+vie*.34*math.sin(2.5*t+i*1.7)); h=(2.4+7.6*v)*(1+vie*.28*math.sin(3.1*t+i*2.9))","v=a/640; l=180*(1+.8*v); vi=1+.30*(1-vie)*math.sin(5.2*t+i*1.7); w=180*w*vi*(1+vie*.34*math.sin(2.5*t+i*1.7)); h=(2.4+7.6*v)*(.6+.4*vi)*(1+vie*.28*math.sin(3.1*t+i*2.9))")],globals())
TH.fleuve=fleuve7
TH.ville_large=lambda t: GL8.rive_loin()+GL8.FL560+GL8.ville4(t)['ville']+bloc(-90,746,70,15,J8,a=0)
