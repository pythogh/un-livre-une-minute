exec(open('pilote.py').read().split("if '1'")[0].replace("save(f'{i}.jpg'","save(f'affiche/{i}.jpg'"))
from math import sin,cos,pi
import random
rng=random.Random(44)
T='url(#dots2)';A='url(#hatch1)';H='url(#hatch2)';J='url(#dots1)';D='url(#dots)'
def fill(c):return box(-20,-20,1120,1410,c,N)
def line(d,c=K,w=5):return path(d,N,c,w)
def place(s,x,y,z=1,a=0):return g(s,f'translate({x} {y}) rotate({a}) scale({z})')
def disk(x,y,r,c):return e(x,y,r,r,c,N)
def framed(n,b,s):
 R.use_finish('propre');pair(n,b,s)
def man():
 return path('M-51 -401Q-65 -469 -5 -473Q48 -477 51 -427L67 -404L52 -400L49 -371L19 -369L21 -349L65 -325L80 -181L65 -172L55 -104L65 -10L88 -1H17L-4 -141L-37 -14L-17 0H-82L-56 -173L-79 -177L-66 -324L-32 -349L-31 -373Z',K)
def birds(x,y):
 return ''.join(place(line('M-38 -9Q-14 -12 0 11Q12 -12 37 -18',K,7),x+a,y+b,z,ang) for a,b,z,ang in [(0,0,1,-9),(-96,65,.66,11),(77,97,.52,16)])
if '2' in sys.argv:pass
if '6' in sys.argv:
 b=fill(K)+fill(H)+disk(310,642,784,Y)+disk(310,642,784,A)
 for j in range(10):b+=rot(line(f'M-210 {j*171}H1350',K,4),-19,540,680)
 b+=rot(box(544,1,389,247,B,K,9)+box(568,24,339,194,P)+box(587,39,300,163,T,N)+line('M570 30L732 165L903 30',K,5),18,739,120)
 b+=disk(373,595,389,K)+disk(338,553,388,P)+disk(337,554,351,T)+disk(337,554,313,P)+e(337,554,342,342,N,B,12)
 b+=disk(730,1088,245,K)+disk(708,1059,244,B)+disk(708,1059,196,K)+disk(708,1059,176,D)
 for j in range(40):
  x=675+rng.randrange(-90,94);y=1097+rng.randrange(-81,75)
  b+=disk(x,y,rng.randrange(3,14),P)
 s=rot(box(505,441,193,111,P,K,9,38)+box(545,474,116,43,K,N,15),-24,314,496)
 s+=disk(322,502,246,K)+disk(308,490,240,W)+disk(308,490,212,B)+disk(308,490,199,K)+disk(308,490,185,K)
 s+=disk(308,490,185,J)+path('M132 471Q365 523 489 432Q493 650 316 665Q136 653 132 471Z',Y,N)+path('M132 471Q365 523 489 432Q493 650 316 665Q136 653 132 471Z',D,N)
 s+=line('M160 427Q197 346 272 339',W,13)+line('M413 588L441 553',W,8)
 for j in range(23):
  a=j*.26;s+=disk(308+164*cos(a),490+164*sin(a),4+j%6,W)
 s+=rot(box(498,1001,500,59,W,K,7)+box(879,1001,119,59,Y)+box(500,1000,51,60,K)+box(554,1000,12,60,Y,N),-24,730,1030)
 s+=path('M521 1124Q245 1070 327 886Q368 808 288 756Q470 826 381 928Q332 1025 521 1124Z',P,K,5)
 framed(6,b,s)
