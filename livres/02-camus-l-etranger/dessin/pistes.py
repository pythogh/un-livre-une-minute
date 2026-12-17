if 'F' in sys.argv:
 b=fill(B)+fill(T)
 for j in range(10):
  b+=line(f'M-20 {141*j}L1120 {141*j+250}',K,4)
  for i in range(4):
   x=301*i+(j%2)*149
   b+=line(f'M{x} {141*j+x*.219}l-24 139',K,3)
 b+=path('M-80 401L1100 -62V921L-40 1454Z',Y,N)+path('M-80 401L1100 -62V921L-40 1454Z',J,N)
 for i in range(4):
  x=279*i-92
  b+=path(f'M{x} {362-i*111}l39 -16 -165 1102 -46 21Z',K,N)
 b+=path('M-10 1156L645 1053L872 1129L570 1308L342 1210L-10 1202Z',B,N)
 b+=path('M0 1132L617 1051L821 1108L574 1237L354 1187L-10 1171Z',K,N)
 book=path('M-398 -33Q-196 -22 -21 85L268 -88L381 185L15 359Q-151 267 -431 249Z',K,K,9)
 book+=path('M-380 -105Q-203 -46 0 96L290 -168L345 132L6 316L-399 204Z',P,K,8)
 for i in range(5):
  book+=line(f'M{-377+i*2} {187-i*16}Q-144 {197-i*14} 5 {293-i*13}L333 {118-i*12}',K,3)
 book+=path('M-373 -139Q-114 -96 1 101Q54 -93 251 -219L321 56Q127 120 6 221Q-151 111 -398 111Z',W,K,7)
 book+=path('M-373 -139Q-114 -96 1 101L6 219Q-151 111 -398 111Z',T,N)
 book+=path('M0 93Q-50 -86 69 -302L157 -95Q65 7 5 205Z',P,K,5)
 for j in range(8):
  book+=line(f'M-326 {-73+20*j}Q-195 {-61+18*j} -80 {64+j*11}M136 {12+j*12}L247 {-80+j*17}',K,4)
 book+=path('M3 224Q-11 368 81 396L141 363Q35 358 38 206Z',B,K,5)
 s=place(book,513,752,.99,-13)
 cord='M146 0C135 519 411 -94 645 227Q784 442 923 349'
 s+=line(cord,K,6)
 for i in range(31):
  t=i/31;u=1-t
  x=u**3*146+3*u*u*t*135+3*u*t*t*411+t**3*645;y=3*u*u*t*519-3*u*t*t*94+t**3*227
  s+=disk(x,y,13,K)
 for i in range(13):
  t=i/12;u=1-t
  s+=disk(645*u*u+1568*u*t+923*t*t,227*u*u+884*u*t+349*t*t,13,K)
 s+=cross(905,436,.98,17,K)
 for i in range(3):s+=rot(path('M265 535L245 431H264Z',K,N),i*21-35,265,580)
 framed('F',b,s)
