if num==13:
 code=src2.split("if '13' in sys.argv:")[1].split(' framed(13')[0]
 code=code.replace("b+=path('M-25","leftshade=path('M-25").replace("b+=path('M1090","rightshade=path('M1090").replace("s+=path('M1120","left=s;s=path('M1120").replace("s+=e(536","right=s;ring=e(536").replace("s+=path('M639","shine=path('M639")
 exec('if True:'+code)
 def frame(k,t,a):
  reach=(1-cos(pi*min(1,t*1.52)))/2
  away=(1-cos(pi*max(0,t-.35)/.65))/2
  l=f'translate({-84+90*reach} {-54+60*reach})'
  r=f'translate({-9+105*away} {-3+65*away})'
  star=place(g(shine,'translate(-639 -594)'),639,594,.1+1.02*sin(a)**6,-36+72*t)
  return g(left,l)+g(right,r)+ring+star,g(leftshade,l)+g(rightshade,r)
if num==14:
 def txt(x,y,s,z):return f'<text x="{x}" y="{y}" font-family="Georgia" font-weight="bold" font-size="{z}" text-anchor="middle">{s}</text>'
 code=Path('ret2.py').read_text().split("if '14' in sys.argv:")[1].split(' framed(14')[0].replace('b+=path(m,K)+path(w,K)+disk(585,414,38,K)','bun=disk(585,414,38,K)')
 exec('if True:'+code)
 R.use_finish('propre')
 rail=layer(s)
 man,arm=m.split(' M156');woman,guard=w.split(' M507')
 def frame(k,t,a):
  load=(1-cos(pi*min(1,t/.40)))/2
  hit=(1-cos(pi*max(0,min(1,(t-.43)/.16))))/2
  recoil=(1-cos(pi*max(0,min(1,(t-.46)/.19))))/2
  ease=(1-cos(pi*max(0,(t-.65)/.35)))/2
  raised=rot(path('M156'+arm,K),-4-3*load+24*hit-16*ease,163,535)
  shield=rot(path('M507'+guard,K),-6+3*load+9*recoil-10*ease,505,588)
  lhs=rot(path(man,K)+raised,-1.7*load+5*hit-3*ease,202,1059)
  rhs=rot(path(woman,K)+bun+shield,1.8*load+5.4*recoil-2*ease,530,1020)
  return None,lhs+rhs
