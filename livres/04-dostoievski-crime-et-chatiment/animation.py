import json,xml.etree.ElementTree as ET,math,io,re
from PIL import Image,ImageDraw,ImageFont
import numpy as np,resvg_py,riso
from pathlib import Path
riso.use_palette('#bc2332','#c49a36',shadow='#2a0a0e')
riso.use_finish('propre')
d=json.load(Path(__file__).with_name('dessins.json').open())
dur=[14, 21, 18, 18, 32, 18, 25, 23, 37, 8, 18, 11, 14, 9, 9, 7, 25, 9, 9, 25, 21, 18, 24, 37, 39, 30, 45, 11, 23, 32, 50]
def move(x,t):x.set('transform',t+' '+x.get('transform',''))
def frame(n,t):
 a,b=d[str(n)]
 z=ET.fromstring('<svg>'+a+(b or '')+'</svg>')
 u=math.sin(t*math.pi*2);v=math.sin(t*math.pi*2+.8);q=.5-.5*math.cos(2*math.pi*t)
 zoom=1+.022*q
 if n==1:
  eye=z[-1][9]
  for x in eye[5:8]:move(x,f'translate({-53*q} {q*5})')
  move(eye[3],f'translate({-5*q} {-9*q})')
  move(eye[0],f'translate({-36*q} 0)')
  move(z[137],f'translate(0 {16*u})')
 if n==2:
  move(z[3],f'translate(0 {55*u})')
  for j in range(4,20,2):
   move(z[j],f'translate({-19*u} {12*u})')
   if j==18:
    for x in z[j:j+2]:move(x,f'translate({46*q} {-20*q})')
    move(z[j+1],f'rotate({38*q} 156 690)')
 if n==3:
  for x in z[89:]:move(x,f'rotate({8*u} 541 0)')
  move(z[85],f'rotate({-4*u} 540 885)')
  z[90].set('opacity',str(.8+.19*v))
  zoom=1+.065*q
 if n==4:
  for j,x in enumerate(z[1]):
   if 211<=j<430 and x.tag=='path' and len(x.get('d',''))>140:
    move(x,f'translate({15*math.sin(6.283*t+j*.34)} {2*v})')
   if j>455 and x.tag=='g':move(x,f'rotate({2*u} 0 0)')
 if n==5:
  move(z[87],f'rotate({4*u} 442 917)')
  z[84].set('fill',f'rgb({int(237+9*v)},{int(215+17*v)},{int(171+30*v)})')
  z[86].set('d',f'M379 642L{443+25*v} 642L{410+23*v} 917H379Z')
  zoom=1+.056*q
 def shear(x,y,k):move(x,f'matrix(1 0 {k} 1 {-k*y} 0)')
 def tr(x,dx,dy):move(x,f'translate({dx} {dy})')
 def rot(x,a,c,h):move(x,f'rotate({a} {c} {h})')
 def fade(x,a):x.set('opacity',str(max(0,min(1,a))))
 def ramp(a,b):
  f=max(0,min(1,(t-a)/(b-a)));return f*f*(3-2*f)
 if n==6:
  fade(z[48],1)
  z[49].set('d','M421 845L760 899L401 1111L263 1106Z')
  for x in z[48:50]:shear(x,1117,-.078*u)
  shear(z[-1],1117,-.034*u)
 if n==8:
  z[86][0].set('d',z[86][0].get('d').replace('387 873','387 890').replace('651 875','651 890'))
  for x in z[86:88]:shear(x,875,-.06*u)
  for x in z[89:95]:rot(x,-3*v,644,816)
  fade(z[85],.76+.22*v)
  zoom=1+.052*q
 if n>=9:zoom=1+.04*t
 if n in [9,23]:
  head=z[-1 if n==9 else 19][0][5][0]
  gaze=(-16 if n==9 else 13)*(ramp(.15,.32)-.75*ramp(.69,.86))
  for i in [17,18,33]:tr(head[i],gaze,2*q)
  tr(head[19],0,-.24*gaze)
  rot(head,1.9*u,0,151)
  zoom=1+.075*t
  if n==23:
   shear(z[18],499,.12*u)
   shear(z[15],1220,-.042*t)
 if n==10:
  k=1-ramp(.06,.68)
  for x in z[9:11]:tr(x,8*k,-64*k)
  fade(z[9],.22+.22*k)
  zoom=1+.09*t
 if n==11:
  zoom=1.04+.04*t
  for x in z[35:]:tr(x,9*u,10*v)
 if n==12:
  zoom=1+.21*t
  fade(z[1][56],.55+.35*u)
 if n==13:
  rot(z[-1],14*math.sin(4*math.pi*t)*(1-.70*t),353,471)
  fade(z[-1][-1],abs(math.sin(4*math.pi*t))*(1-.5*t))
  tr(z[-1][0],18*u,0)
 if n==14:
  k=1-ramp(0,1)
  z[6].set("d","M768 -10h555v1390h-555Z")
  z[15].set("d","M836 857h555v39h-555Z")
  for i in [6,10,11,13,15,23,24,25]:tr(z[i],-182*k,0)
  for i,x in enumerate(z[26:]):tr(x,-182*k*i/15,52*k*math.sin(math.pi*i/15))
  zoom=1.02+.04*t
 if n==15:
  z[-1][1].set("d",z[-1][1].get("d").replace("M1100 1380","M1430 1660").replace("L1130 1145","L1480 1434"))
  rot(z[-1],19-28*ramp(0,.92),1040,1230)
  zoom=1+.09*t
 if n==16:
  k=ramp(0,.48)
  tr(z[-1],-110*(1-k),-330*(1-k)-16*max(u*-1,0))
  for x in z[5:12]:fade(x,ramp(.29,.48))
  for x in z[7:12]:fade(x,ramp(.31,.5)*(1-ramp(.6,1)))
  zoom=1+.065*k
 if n==17:
  rot(z[24],4*u,560,35)
  for x in [z[23],z[25]]:tr(x,45*t,-8*t)
  rot(z[25],31*t,733+45*t,877-8*t)
  fade(z[18],.85+.14*v)
 if n==18:
  for i,(dx,dy) in enumerate([(93,47),(138,98),(-103,134)]):
   k=1-(1-t)**2
   z[20+i][0].set("cy","39")
   for x in [z[20+i],z[24+i]]:tr(x,dx*k,dy*k)
   rot(z[24+i],(1 if i!=2 else -1)*78*k,[604,789,465][i]+dx*k,[827,997,1206][i]+dy*k)
  rot(z[23],-21*(1-t)**2,385,740)
 if n==19:
  zoom=1.12
  tr(z[-1],350-840*t,0)
 if n==20:
  zoom=1+.12*t
  for x in z[147:150]:tr(x,0,-68*(1-ramp(.02,.61)))
 if n==21:
  for i,x in enumerate(z[1][2:20]):
   fade(x,.54+.45*math.sin(i*.68-12*t))
  zoom=1.04+.036*math.sin(t*12)+.025*t
 if n==22:
  shear(z[4],0,.16*(t-.5))
  zoom=1.08-.08*t
 if n==24:
  a=z[-1]
  for x in a[6:9]:shear(x,989,-.056*ramp(.17,.95))
  fade(a[5],.78+.21*math.sin(t*17))
  zoom=1+.095*t
 if n==25:
  tr(z[7],0,81*u)
  tr(z[8],5*math.sin(24*t),3*v)
  zoom=1+.08*t
 if n==26:
  for x in z[19:]:shear(x,622,.15*u);fade(x,(.6 if x==z[19] else 1)*(1-.89*t))
  zoom=1+.085*t
 if n==27:
  a=z[-1]
  for x in a[1:7]:move(x,f'translate(0 927) scale(1 {1+.16*(1-ramp(.08,.72))}) translate(0 -927)')
  zoom=1+.118*t
 if n==28:
  pts=[]
  for a,h,b in [((368,871),(536,658),(430,850)),((430,850),(324,1042),(469,827)),((469,827),(454,909),(514,826)),((514,826),(485,908),(572,842)),((572,842),(592,844),(612,845))]:
   for w in np.linspace(0,1,18):
    pts.append([(1-w)**2*x+2*w*(1-w)*y+w*w*r for x,y,r in zip(a,h,b)])
  part=pts[:1+int(min(1,t*1.16)*89)]
  z[5][18].set('d','M'+'L'.join(f'{x} {y}' for x,y in part))
  x,y=part[-1];a=math.radians(-9)
  X=48+x*math.cos(a)-y*math.sin(a);Y=230+x*math.sin(a)+y*math.cos(a)
  rot(z[6],-4*u,789,968)
  for obj in z[6:8]:tr(obj,X-789,Y-968)
  fade(z[7],.45)
  shear(z[9],0,.056*u)
 if n==29:
  for x in z[-2:]:tr(x,-55*t,21*t)
  zoom=1.105-.105*t
 if n==30:
  for i,x in enumerate(z):
   if x.tag=='path' and re.match(r'M\d+ \d+h\d+$',x.get('d','')) and x.get('fill')=='none':
    tr(x,16*math.sin(i*.71+8*t),2*u)
  zoom=1+.07*t
 if n==31:
  shear(z[3],1190,.075*(t-.5))
  z[2][0].set('d',f'M-30 -30H1140V{240+530*t}L-30 {848+530*t}Z')
  zoom=1+.09*t
 s=''.join(ET.tostring(x,encoding='unicode') for x in z if x.tag!='filter' and not (x.tag=='rect' and x.get('filter')))
 s=re.sub(' filter="url\\(#papier[0-9]+\\)"','',s)
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1360">{defs}<g transform="translate(540 680) scale({zoom}) translate(-540 -680)">{s}</g></svg>'
 im=Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=svg,width=432,height=544))).convert('RGBA')
 assert im.getchannel('A').getextrema()[0]>240,(n,t)
 return Image.fromarray(np.clip(np.array(im.convert('RGB'))+noise,0,255).astype('uint8'))
out=Path('out/crime');out.mkdir(exist_ok=True,parents=True)
import concurrent.futures
dur=[14, 21, 18, 18, 32, 18, 25, 23, 37, 8, 18, 11, 14, 9, 9, 7, 25, 9, 9, 25, 21, 18, 24, 37, 39, 30, 45, 11, 23, 32, 50]
def render(n):
 global defs,noise
 count=dur[n-1]
 defs=riso.defs(n)
 noise=np.random.default_rng(n).normal(0,9,(544,432,1))
 path=out/f'{n:02}.webp'

 print(n,flush=True)
 frames=[frame(n,j/(count-1 if n>=9 else count)) for j in range(count)]
 frames[0].save(path,save_all=True,append_images=frames[1:],duration=100,loop=0,quality=85,method=2)

 from PIL import ImageSequence
 slug=Path(__file__).resolve().parent.name
 dest=Path('img')/slug
 dest.mkdir(parents=True,exist_ok=True)
 for k,x in enumerate(ImageSequence.Iterator(Image.open(path))):
  x.convert('RGB').save(dest/f'{slug}-p{n:02}_{k}.jpg',quality=93,subsampling=0)

if __name__=='__main__':
 with concurrent.futures.ProcessPoolExecutor(4) as pool:
  list(pool.map(render,list(range(1,32))))