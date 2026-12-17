exec(open('anime3.py').read().split('if num==7:')[0])
def layer(s,sticker=True):
 return svg(R.doc(s,5,sticker,(13,19,10,.36),wob=0))
if num==15:
 b=C.raymond_table_bg()
 C.LETTER[-1]='R. —   '
 letter=inspect.getsource(C.letter).replace('66 if k','55 if k')
 exec(letter.split('    # la plume')[0].replace('def letter','def page')+'    return p.svg()',vars(C))
 pen=letter[letter.index('    p.raw',letter.index('    nx, ny')):]
 exec('def write(nx,ny):\n    p=Pen(1502)\n'+pen,vars(C))
 R.use_finish('propre')
 paper=layer(rot(C.page(0),-5,500,700))
 def frame(k,t,a):
  u=k/8;row=min(3,int(u));f=min(1,(u-row)*1.23)
  x0=[250,250,250,470][row];width=[255,505,462,305][row]
  x=x0+width*f;y=400+156*row-6-12*f+5*sin(7*pi*f)
  if f==1 and row<3:
   r=(u-row-.813)/.187
   x+=( [250,250,470][row]-x)*r;y+=156*r-44*sin(pi*r)
  if k>=24:
   f=min(1,(k-24)/6);x=470+305*f+40*max(0,k-30);y=862+10*sin(7*f)-27*max(0,k-30)
  ink=C.page(row+1)[len(C.page(0)):].replace('Cardo, serif','Georgia')
  if row==3:ink+=line('M510 855q65 -100 44 8l33 -34q-3 72 92 -8',K,5)
  cut=x0+width*f if f<1 else 1000
  ink=f'<defs><clipPath id="reveal"><rect width="1000" height="{300+156*row}"/><rect y="{300+156*row}" width="{cut}" height="180"/></clipPath></defs><g clip-path="url(#reveal)">{ink}</g>'
  base.alpha_composite(paper)
  base.alpha_composite(layer(rot(ink,-5,500,700),False))
  return rot(C.write(x,y),-5,500,700),''
if num==16:
 code=inspect.getsource(C.white_beach_bg)
 exec(code[:code.index('    for k in range(4)')]+code[code.index('    p.line([(-20, 600)'):],vars(C))
 b=C.white_beach_bg()
 exec(inspect.getsource(C.trio).replace('int(t * 8)','int(t * 7)').replace('X = x + dx','X = x + dx + 4*math.sin(14*t*math.pi+k)'),vars(C))
 def frame(k,t,a):
  u=.06+.80*t
  decor=''
  for j,(dx,dy,z,angle) in enumerate([(0,0,1,-9),(-96,65,.66,11),(77,97,.52,16)]):
   flap=cos((6.6+.38*j)*a+1.6*j)
   h=12+19*flap;w=42-6*flap
   decor+=place(line(f'M{-w} {-h} Q-13 {-h-3} 0 0 Q13 {-h-3} {w} {-h-3}',K,7),832+109*t+dx,147-47*t+dy+5*flap,z,angle)
  for j in range(4):
   for x in range(-20+(j%2)*60,650 if j==3 else 750 if j==2 else 1080,140):
    phase=4*a+j-x*.009
    decor+=line(f'M{x+13*sin(phase)} {400+44*j+4*cos(phase)} q30 {-13+6*sin(phase)} 60 0',W,4)
  return C.trio(u)+hair(420+260*u+4*sin(14*u*pi+2),758,23),decor
if num in (13,14):exec(open('palier.py').read())
R.use_finish('propre')
exec(open('anime3.py').read().split('bg=svg')[1].split('n={7:')[0].join(['bg=svg','']))
n={13:17,14:27,15:33,16:22}[num]
for k in range(n):
 t=k/(n-1);a=pi*t
 base=Image.new('RGBA',(1080,1360),P);base.alpha_composite(bg)
 s,decor=frame(k,t,a)
 if decor:base.alpha_composite(layer(decor,False))
 base.alpha_composite(rail if num==14 else layer(s))
 base.alpha_composite(grain)
 arr=np.asarray(base.convert('RGB'),dtype='float32')+noise
 Image.fromarray(arr.clip(0,255).astype('uint8')).save(f'motion/{num}-{k:02}.jpg',quality=94,subsampling=0)
