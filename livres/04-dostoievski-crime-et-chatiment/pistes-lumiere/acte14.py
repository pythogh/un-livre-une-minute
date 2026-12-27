# ================================================================ retouche du 27 décembre, 14 h 32 (lu en dernier par acte3_anim.py)
# ---- 30 : le cachet descend depuis le haut du cadre, son ombre le précède sur la feuille ; la plume glisse sans à-coups le long de la signature
_refait('page30','acte4_fin.py',[
    ("m=int(len(sg)*sm(74.55,75.08,t)); f+=tr('M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in sg[:max(2,m)]),J8,6) if m>2 else ''; z=chute(74.84,75.16,t)",
     "sg=np.asarray(sg,float); lg_=np.r_[0,np.cumsum(np.hypot(*np.diff(sg,axis=0).T))]; ou=lg_[-1]*sm(74.55,75.08,t); pt=np.array([np.interp(ou,lg_,sg[:,0]),np.interp(ou,lg_,sg[:,1])]); f+=tr('M'+'L'.join(f'{a:.1f} {b:.1f}' for a,b in [*sg[lg_<ou],pt]),J8,6) if ou>1 else ''; z=TH.avance(74.52,75.16,t,.4,.02)"),
    ("(el(200,268,58,56,J8,op=.4) if z>=1 else '')","el(200+250*(1-z),268+190*(1-z),58*mix(1.5,1,z),56*mix(1.5,1,z),J8,op=.4*z*z)"),
    ("256-1150*(1-z)","256-960*(1-z)"),
    ("pt=sg[min(len(sg)-1,max(0,m-1))]; ","")],globals())
