# ================================================================ retouche du 27 décembre, 12 h 45 (lu en dernier par acte3_anim.py)
# ---- 32 → 33 : la palissade se ferme d'abord ; la tour de garde monte ensuite, derrière elle, sans jamais dépasser du cadre
_mir33=mirador33
def tour33(t):
    if t<83.86: return ''
    return T_(0,250*(1-TH.avance(83.86,85.4,t,.3,.6)),g('translate(176 230) scale(.76) translate(-176 -215)',_mir33()))
_refait('plan33','acte5.py',(('s0=T_(0,460*(1-hy4(83.15,84.0,t)),mirador33())','s0=tour33(t)'),   # avant : elle sortait du ciel, au-dessus du fleuve
    ('s1+=T_(0,900*(1-tv)','s1+=T_(0,1300*(1-tv)')),globals())                                      # la traverse part de sous le cadre
