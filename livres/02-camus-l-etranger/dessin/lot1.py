def question():
 p=R.Pen(52)
 R.visage(p,0,0,forme='ovale',yeux='amande',nez='trait',cheveux='long',bouche='fine',sourcils='arques',cils=True,regard=(6,-2))
 face=p.svg()+path('M-18 -209Q-135 -161 -109 -58M-25 -211Q60 -102 106 -130',N,K,9)+e(91,67,4,4,K,N)
 for side in (-1,1):face+=g(path('M-87 -164Q-156 -96 -148 39M-76 -184Q-181 -135 -163 74',N,B,4),f'scale({side} 1)')
 s=path('M389 610H555L571 852L480 951L363 837Z',P,K,8)
 s+=path('M389 710Q472 751 562 703L561 755Q478 810 380 746Z','url(#dots2)',N)
 dress='M90 1400L128 1006Q141 880 350 811L474 918L592 806Q794 858 818 991L868 1400Z'
 s+=path(dress,B,K,10)+path(dress,'url(#dots1)',N)
 s+=path('M315 831L366 787L474 916L579 786L641 826L554 982L474 924L397 984Z',P,K,8)
 s+=path('M475 936V1390M254 1075L226 1380M709 1075L734 1390',N,K,6)
 for y in range(989,1380,94):s+=e(503,y,13,13,Y,K,4)
 return s+g(face,'translate(465 515) rotate(4) scale(1.19)')
if '11' in sys.argv:pass
