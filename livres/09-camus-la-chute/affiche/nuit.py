"""Livre 9 · l'eau (18, 19, 31), la fenêtre (22), Amsterdam (23), les éléments du bar, le placard et le tableau (25, 26)."""
from commun import *
from commun import _f
import cv2, numpy as np

# ------------------------------------------------------------ 13, 14 : les deux sourires deviennent l'arche et son reflet, puis le pont entier. Arche centrale en (540, 700)
# ------------------------------------------------------------ 15 à 17, 20, 21, 30 : sur le trottoir. Réverbère en 700, elle en 850
KC = .43
def xc(t):
    """Où il est. Il s'approche, hésite, passe, puis s'arrête net."""
    a = 90+205*(max(0, min(t, 34.55))-32.0); 
    if t > 34.0: u = min(t, 34.75)-34.0; a = 90+205*2.0+205*(u-u*u/1.5)
    b = a; 
    if t > 35.55: u = t-35.55; b = a+(226*u-226*.35*(1-math.exp(-u/.35)))
    if t > 39.25: u = min(t-39.25, .5); b = a+226*3.7-226*.35+226*(u-u*u)
    return b
def allure(t): x = xc(t); return (x-90)/(472*KC)*2*PI, (t < 34.7 or 35.55 < t < 39.7)
def lui(t, x=None, detail='#2c2523'):
    x = xc(t) if x is None else x; ph, va = allure(t); y = SOL+62
    return el(x, y+2, 80, 12, NN, op=.8)+mets(x, y, KC, profil(ph if va else None, lum=RO, detail=detail, pan=9*S(t*2.1), tete=1.2*S(t*1.5)))


# ------------------------------------------------------------ 18, 19 : l'eau vue d'en haut, un seul rond ; 31 : l'eau lisse
def bords_(M):
    """Une zone de pixels → un tracé, en aplat."""
    c, _ = cv2.findContours(M.astype('uint8'), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_TC89_L1); return ''.join(poly([(q[0][0]*1.0-20, q[0][1]+EAU0) for q in k]) for k in c if len(k) > 2 and cv2.contourArea(k) > 14)
EAU0, VAGUES = 488, [(random.Random(i).uniform(-1.1, 1.1), 2*PI/l, random.Random(i+40).uniform(0, 6.3)) for i, l in enumerate((2.6, 1.7, 1.15, .82, .60, .45, .34, .27))]
def calme(t): return 1-rampe(42.15, TS, t)                             # l'eau s'apaise, sans jamais devenir plate avant d'être le sol
TS = 43.45
def surface(t, u, cx, cz, F, hy, hc, vif=1, rr=1, al_=1):
    """Le fleuve en relief : la pente de l'eau (clapot et ondes de la chute) → (éclairage, pente). La lumière se casse sur les vagues au lieu de faire un rond net."""
    Y, X = np.mgrid[EAU0:1424:2, -20:1100:2].astype('float32'); z = F*hc/(Y-hy); x = (X-540)*z/F; g_ = np.zeros_like(z)
    for a, k, f in VAGUES: g_ += np.sin(k*(x*S(a)*.55+z*C(a))-math.sqrt(9.8*k)*.62*t+f+.8*np.sin(x*.9+f+t*.3))*np.exp(-(z*k/95)**2)
    g_ /= 2; dx, dz = x-cx, z-cz; R = np.hypot(dx, dz/al_)/rr+1e-3; an = np.arctan2(dz, dx); o = np.zeros_like(z)
    for i in range(5):                                               # chaque onde : une face éclairée vers la lampe, un creux derrière
        v = u-i*.30
        if v <= 0: continue
        r0 = 3.5*v**.72*(1+.022*np.sin(3*an+i+t*.8)+.014*np.sin(7*an-i*2)); w = .10+.055*v; q = (R-r0)/w; o -= q*np.exp(-q*q/2)*1.65*math.exp(-v*.34)*(1-.11*i)*(1+.35*np.sin(5*an+i*1.7+t))
    g_ = g_*vif; o = o*vif; cr = math.exp(-u*3.2)*min(1, u/.06); o -= 1.6*cr*np.exp(-(R/(.35+.8*u))**4)                                                   # le trou, à l'endroit de l'impact
    lum = np.exp(-(R/3.35)**2.4); val = lum*(.86+.40*g_+.52*o)+.10*np.exp(-(R/5.2)**2)*(g_+o); G = lambda M: cv2.resize(M, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    return G(val), G(g_*.55+o)
def _jets():
    """Des paquets d'eau lancés du même point : chacun part en filets, la tête plus vite que la queue."""
    r = random.Random(12); o = []
    for j in range(21):                                               # (direction, vers l'extérieur, vers le haut, retard)
        a = 2*PI*(j+r.uniform(-.35, .35))/21; l = r.uniform(.7, 1.75); v = r.uniform(2.5, 4.9)*(1.12 if S(a) > 0 else .86); d = r.uniform(0, .07)
        for i in range(34): q = (i/33)**.8; o.append((a+r.gauss(0, .10+.10*q), l*(.55+.55*q)+r.gauss(0, .06), v*(.18+.86*q)+r.gauss(0, .12), d+.10*(1-q)*r.random(), mix(6.2, 2.5, q)*r.uniform(.6, 1.2)))
    for i in range(70): a = r.uniform(0, 2*PI); o.append((a, r.uniform(.5, 2.5), r.uniform(2.2, 5.9), r.uniform(0, .08), r.uniform(1.6, 3.6)))   # l'embrun
    return o
JETS = _jets()
def gerbe(u, P, cx, cz, La, D):
    """L'eau qui saute : des filets liquides qui s'étirent, se déchirent en gouttes et retombent, puis le petit jet du milieu."""
    s = ''; X0, Y0 = P(cx, 0, cz); x0, y0, w, h = int(X0)-330, int(Y0)-250, 660, 330; u_ = u+.05
    if u < 1.15:
        for sg in (1, -1):                                             # le fond, puis le devant
            M = np.zeros((h, w), 'float32')
            for a, l, v, d, e in JETS:
                q = u_-d
                if S(a)*sg < 0 or q <= 0: continue
                y = v*q-4.9*q*q
                if y < -.02: continue
                R = .27+1.15*l*q; A = P(cx+R*C(a), y, cz+R*S(a)); q2 = max(0, q-.035); R2 = .27+1.15*l*q2; B = P(cx+R2*C(a), max(0, v*q2-4.9*q2*q2), cz+R2*S(a))
                cv2.line(M, (int((A[0]-x0)*8), int((A[1]-y0)*8)), (int((B[0]-x0)*8), int((B[1]-y0)*8)), 1.0, max(2, int(2*e*(1-.35*min(1, q/.8)))), cv2.LINE_8, 3)
            G = cv2.GaussianBlur(M, (0, 0), 2.3); ha = cv2.GaussianBlur(M, (0, 0), 5); lu = G-np.roll(ha, 6, 0)*1.05   # éclairé par-dessus : la lampe est en haut
            T_ = lambda K: ''.join(poly([(k[0][0]+x0, k[0][1]+y0) for k in c]) for c in cv2.findContours(K.astype('uint8'), cv2.RETR_CCOMP, cv2.CHAIN_APPROX_TC89_L1)[0] if len(c) > 2 and cv2.contourArea(c) > 5)
            if sg > 0: s += pair(T_(G > .40), La(RF, D))+pair(T_((G > .40) & (lu > .10)), La(RC, D))
            else: s += pair(T_(G > .40), La(RO, D))+pair(T_((G > .40) & (lu > -.12)), La(RC, D))+pair(T_((G > .40) & (lu > .16)), La(PA, D))
    j = S(PI*_f(.42, 1.12, u))
    if j > .02: x, y = P(cx, 0, cz); h = 82*j; s += lisere(forme([(x-26, y+3), (x-9, y-h*.35), (x-6, y-h*.8), (x, y-h), (x+6, y-h*.78), (x+9, y-h*.33), (x+26, y+3), (x, y+8)]), La(RC, D), La(PA, D), 6, 3)
    return s
T0 = 39.62
def scene_eau(t):
    """18 : coupe nette sur le bruit. En bas, au bord du fleuve : le pont au-dessus de nous, la lumière d'un réverbère, un rond dans l'eau. 19 : l'eau se calme, « puis plus rien » ; un dernier rond s'élargit, ce sera le parapluie (raccord : naissance, dans noir.py)."""
    import noir as X
    NU, BR = X.NU, X.BR; F, hy, hc = 900, 430, 3.2; P0 = X.persp(F, hy, hc); z_ = 1+.014*(t-T0); u = max(0, t-T0); al = 1; L = lambda c: c; La = lambda c, b=NU: teinte(b, c, al)
    P = lambda x, y, z: P0(x, y, z); s = fond(L('#15100f'))
    for y, w in ((60, 60), (210, 44), (330, 30)): s += p(f'M-20 {y}C300 {y-w} 700 {y+w*.6} 1100 {y-w*.5}V{y+w*.4}C700 {y+w*1.5} 300 {y} -20 {y+w}Z', L('#1d1513'))
    s += ville(hy+30, L('#0d0908'), L('#1a100d'), L('#0a0706'), (RO, RC, PA) if al > .5 else None)+rect(-10, hy+30, 1100, 1000, L('#120d0c')); r = random.Random(3)
    for i in range(16): x = r.uniform(-20, 1100); s += reflet(x, hy+40, hy+130, r.uniform(8, 22), t, La(r.choice((RF, RO, RN)), L('#120d0c')), i, 15, .3)
    # le fleuve : une surface qui bouge, la lumière brisée par les vagues, les ondes en relief
    cx, cz = .15, 9.6; D = L('#120d0c'); val, pen = surface(t, u, cx, cz, F, hy, hc, calme(t))
    for M, c in ((pen < -.62, L('#0c0808')), (pen > .50, L('#221713')), (pen > .95, L('#38241d')), (val > .20, La(RN, D)), (val > .47, La(RF, D)), (val > .78, La(RO, D)), (val > 1.13, La(RC, D)), (val > 1.42, La(PA, D))): s += pair(bords_(M), c)
    # le pont de pierre passe au-dessus de nous, de biais : trois arches, un parapet, ses réverbères
    B = lambda w, y, k=0: P(-8.4+w*.80+k*.6, y, 11.6+w*.60-k*.8); arche = lambda w0, w1, k: [B(mix(w0, w1, i/24), .2+4.6*math.sqrt(max(0, 1-(2*i/24-1)**2)), k) for i in range(25)]; pi_ = ((1.2, 11.8), (13.6, 24.2), (26, 36.6))
    corps = lambda k: poly([B(-3, 0, k), B(-3, 6.2, k), B(42, 6.2, k), B(42, 0, k)])+''.join(poly(arche(a, b, k)+[B(b, -1, k), B(a, -1, k)]) for a, b in pi_)
    s += pair(corps(-2.2), L('#0a0605'))+pair(corps(0), L('#241815'))
    lw = 12.7; fa = lambda R: poly([B(lw-R, 6.2), B(lw+R, 6.2), B(lw+R*.55, 1.2), B(lw-R*.55, 1.2)])
    s += clip(corps(0).split('Z')[0]+'Z', ''.join(pair_in(corps(0), fa(R), La(c, L('#241815'))) for R, c in ((3.6, RN), (2.2, RF))))
    for a, b in pi_: s += tr('M'+'L'.join('%.1f %.1f' % q for q in arche(a, b, 0)), L('#4a3029'), 7)
    for y in (6.2, 5.6): s += tr('M%.1f %.1fL%.1f %.1f' % (*B(-3, y), *B(42, y)), L('#0c0807'), 5)
    s += p(poly([B(-3, 6.2), B(-3, 7.2), B(42, 7.2), B(42, 6.2)]), L('#2e1f1a'))+p(poly([B(lw-3, 6.2), B(lw-2.4, 7.2), B(lw+2.4, 7.2), B(lw+3, 6.2)]), La(RO, L('#2e1f1a')))+p(poly([B(-3, 7.2), B(-3, 7.42), B(42, 7.42), B(42, 7.2)]), L('#4a3029'))
    for w, on in ((30.8, al), (lw, al), (-.6, 0)):
        x, y = B(w, 7.4); e = F/(11.6+w*.6)*4.0/700
        if w == lw:
            h = y-620*e; Y0 = P(0, 0, cz)[1]; fl = lambda a, b, c, k: p(poly([(x-c*e, h), (x+c*e, h)]+[(mix(b, a, i/30), Y0+26*S(PI*i/30)+7*S(i*1.9+t*3)*S(PI*i/30)) for i in range(31)]), L(k), op=.24*al)     # le faisceau se perd dans les vagues
            s += fl(250, 830, 14, RO)+fl(385, 695, 10, RC)
        s += mets(x, y, e, reverbere(0, 1 if on > .4 else 0, 0))
    s += gerbe(u, P, cx, cz, La, L('#120d0c'))
    s += bord_quai()
    return cam(540, 700, z_, s, oy=700)+dernier_rond(t)+pluie(t, L(EC), 80, .5, w=3)
def bord_quai():
    """Au premier plan, le bord du quai et son anneau."""
    return p('M-20 1130L330 1230L560 1400H-20Z', '#0f0b0a')+tr('M-20 1130L330 1230L560 1400', RN, 7)+p('M96 1172C90 1110 92 1084 78 1074C70 1050 182 1050 174 1074C160 1084 162 1120 166 1192Z', '#0f0b0a')+tr('M82 1066Q126 1050 170 1066', RF, 5)
TR = 42.9                                                             # ici l'eau est calme : le décor commence à se transformer
def dernier_rond(t, but=None, w=0):
    """Le dernier rond de la chute, un filet clair. C'est lui, et lui seul, qui devient le parapluie : le filet est le bord de la toile. La toile se referme du bord vers le centre en se bombant hors de l'eau,
    puis elle bascule vers nous (w, jusqu'à but : x, y, rayon). À la fin c'est exactement noir.ombrelle."""
    if t < 41.75: return ''
    z_ = 1+.014*(min(t, TR)-T0); e = 2.25*sort(41.75, 43.0, t); ep = mix(.03, .055, _f(41.75, 42.5, t)); f = douce(42.88, 43.42, t); k = douce(42.95, 43.45, t); H = .50*sort(42.9, 43.5, t); q = (1-ep)*(1-f)
    bx, by, br = but or (0, 0, 0); PL = lambda u, v: (mix(540+900*(.15+e*u)/(9.6-e*v)*z_, bx+br*u, w), mix(700+(430+900*3.2/(9.6-e*v)-700)*z_, by+br*v, w))
    (x0, _), (x1, _), (_, y0), (xc, y1) = PL(-1, 0), PL(1, 0), PL(0, -1), PL(0, 1); rx, ry = (x1-x0)/2, (y1-y0)/2; ht = rx*H*math.sqrt(max(0, 1-min(1, ry/rx)**2))
    def M(u, v): x, y = PL(u, v); return x, y-ht*max(0, 1-(u*u+v*v))
    n = 8; pt = [(C(2*PI*i/n+.2), S(2*PI*i/n+.2)) for i in range(n)]; s = ''
    if w > 0: s += el(round(mix(xc, bx+20, w), 1), round(y1-6*w, 1), rx, .17*br, '#0f0b0a', op=round(.85*w, 3))   # l'ombre reste sous le bord qui touche le sol
    def pan(i):
        a, b = pt[i], pt[(i+1) % n]; m = 2*PI*(i+.5)/n+.2; c = mix(1.083, .86, k); c = (c*C(m), c*S(m)); bord = [tuple((1-j/12)**2*a[h]+2*j/12*(1-j/12)*c[h]+(j/12)**2*b[h] for h in (0, 1)) for j in range(13)]
        ray = lambda p_, g_: [(p_[0]*mix(1, q, j/8), p_[1]*mix(1, q, j/8)) for j in (range(9) if g_ else range(8, -1, -1))]
        return [M(*z) for z in bord+ray(b, 1)[1:]+[(q*u, q*v) for u, v in bord[::-1]]+ray(a, 0)[:-1]]
    for i in sorted(range(n), key=lambda i: S(2*PI*(i+.5)/n+.2)):                # le fond d'abord, le devant par-dessus
        c = teinte(PA, '#cdb48c' if i == 1 else EC if i in (0, 2, 5) else PA, k); d = poly(pan(i)); s += p(d, c)+tr(d, c, 1.2)
        for j in (i, (i+1) % n):
            if k > .05: s += tr('M'+'L'.join('%.1f %.1f' % M(pt[j][0]*mix(1, q, h/8), pt[j][1]*mix(1, q, h/8)) for h in range(9)), teinte(PA, '#b99f78', k), 3.2*br/100 if br else 5)
    if q < .06: hx, hy_ = M(0, 0); g_ = 8*br/100*(1-q/.06); s += el(hx, hy_, g_, g_*mix(ry/rx, 1, w), RF)
    return s
def pont_pierre(P, F, sink):
    """Le même pont vu du quai ; sink : il s'enfonce dans l'eau."""
    B = lambda w, y, k=0: P(-8.4+w*.80+k*.6, y*(1-sink), 11.6+w*.60-k*.8); arche = lambda w0, w1, k: [B(mix(w0, w1, i/24), .2+4.6*math.sqrt(max(0, 1-(2*i/24-1)**2)), k) for i in range(25)]; pi_ = ((1.2, 11.8), (13.6, 24.2), (26, 36.6)); lw = 12.7
    corps = lambda k: poly([B(-3, 0, k), B(-3, 6.2, k), B(42, 6.2, k), B(42, 0, k)])+''.join(poly(arche(a, b, k)+[B(b, -1, k), B(a, -1, k)]) for a, b in pi_); fa = lambda R: poly([B(lw-R, 6.2), B(lw+R, 6.2), B(lw+R*.55, 1.2), B(lw-R*.55, 1.2)])
    s = pair(corps(-2.2), '#0a0605')+pair(corps(0), '#241815')+clip(corps(0).split('Z')[0]+'Z', ''.join(pair_in(corps(0), fa(R), c) for R, c in ((3.6, RN), (2.2, RF))))
    for a, b in pi_: s += tr('M'+'L'.join('%.1f %.1f' % q for q in arche(a, b, 0)), '#4a3029', 7*(1-sink*.7))
    for y in (6.2, 5.6): s += tr('M%.1f %.1fL%.1f %.1f' % (*B(-3, y), *B(42, y)), '#0c0807', 5)
    s += p(poly([B(-3, 6.2), B(-3, 7.2), B(42, 7.2), B(42, 6.2)]), '#2e1f1a')+p(poly([B(lw-3, 6.2), B(lw-2.4, 7.2), B(lw+2.4, 7.2), B(lw+3, 6.2)]), RO)+p(poly([B(-3, 7.2), B(-3, 7.42), B(42, 7.42), B(42, 7.2)]), '#4a3029')
    for w, on in ((30.8, 1), (-.6, 0)): x, y = B(w, 7.4); s += mets(x, y, F/(11.6+w*.6)*4.0/700*(1-sink), reverbere(0, on, 0))
    return s
def pair_in(d, d2, c):
    """L'aplat d2, seulement sur la pierre d (les arches restent vides)."""
    i = 'pi%d' % (hash((d[:60], d2[:60], c)) % 10**8); return f'<clipPath id="{i}"><path clip-rule="evenodd" d="{d}"/></clipPath><g clip-path="url(#{i})">{p(d2, c)}</g>'
# ------------------------------------------------------------ 22 : sa fenêtre, et la flaque
FX, FY = 640, 470
def facade(t):
    """(le mur, le pavé). Le toit ne se voit que de loin, quand on arrive par le pont."""
    al = rampe(48.12, 48.24, t)*(1-rampe(50.02, 50.10, t)); s = p('M-52 -196L-8 -372H1088L1132 -196Z', '#1c1615')+''.join(rect(x-34, -322, 68, 112, ED)+rect(x-22, -308, 44, 98, '#120e0d') for x in (130, 385, 640, 895))+''.join(rect(x, -450, 92, 90, '#1c1615')+rect(x+12, -474, 18, 26, NN)+rect(x+54, -474, 18, 26, NN) for x in (40, 700))+rect(-58, -214, 1196, 20, EF); lum = teinte('#211b1a', RC, al); mur = '#292220'
    s += rect(-40, -200, 1160, 1190, mur)+''.join(rect(-40, y, 1160, 12, ED)+rect(-40, y+12, 1160, 5, NN) for y in (108, 640))+''.join(tr(f'M-40 {y}H1120', '#241e1c', 4) for y in range(-160, 980, 44))
    for i, x in enumerate((130, 385, 640, 895)):
        for j, y in enumerate((-60, FY-90, 800)):
            on = (x, j) == (640, 1); h = 250 if j < 2 else 190
            s += rect(x-84, y-20, 168, h+30, EF if on and al > .5 else ED)+rect(x-66, y, 132, h, lum if on else '#1c1615')
            if on:
                s += clip(f'M{x-66} {y}h132v{h}h-132Z', (p(f'M{x-66} {y}h132v60l-132 90Z', PA, op=.55*al) if al else '')+mets(x+34-26*rampe(48.6, 49.6, t), y+h+230, .92, clamence(lum=None, detail=None, ruban=None, c=NN if al else '#191413', tete=2*S(t*2), souffle=3*S(t*2.4))))
                s += p(f'M{x-66} {y}h34Q{x-26} {y+130} {x-54} {y+h}h-12Z', RO if al > .5 else '#241d1c')+p(f'M{x+66} {y}h-34Q{x+26} {y+130} {x+54} {y+h}h12Z', RO if al > .5 else '#241d1c')
            s += tr(f'M{x} {y}V{y+h}M{x-66} {y+76}H{x+66}', EF if on and al > .5 else ED, 8)
            if j < 2: s += rect(x-92, y+h-62, 184, 6, NN)+''.join(rect(x-88+k*16, y+h-60, 5, 60, NN) for k in range(12))+rect(x-96, y+h-2, 192, 14, EF)
    haut = s; s = rect(-900, 985, 3000, 26, EF)+rect(-40, 1008, 1160, 8, NN)+rect(-900, 1010, 3000, 704, '#201a19')
    r = random.Random(2)
    for j in range(9):
        for i in range(16): x = i*78-40+38*(j % 2); y = 1026+j*40+j*j*1.4; s += p(f'M{x} {y}q36 -9 70 0v{26+j*2}q-36 7 -70 0Z', r.choice(('#241e1c', '#27201e', '#221c1b')))
    fl = forme([(60, 1190), (180, 1106), (420, 1078), (700, 1070), (930, 1108), (1010, 1180), (900, 1268), (640, 1306), (330, 1300), (130, 1262)]); e = '#191413'
    o = p(fl, e)+(dep(0, 0, reflet(FX, 1086, 1310, 118, t, RO, 21, 19, .8, al)+reflet(FX, 1092, 1300, 60, t+1, RC, 22, 27, .8, al)) if al else '')
    o += tr('M150 1150Q300 1100 420 1104M780 1290Q900 1262 960 1210', EF, 5)
    s += clip(fl, o)+tr(fl, EF, 4)
    return haut, s
def lent(t, s): return cam(540, 640, 1+.035*max(0, t-48.45), s)
def scene_fenetre(t): h, b = facade(t); return lent(t, fond('#1a1514')+b+h)


# ------------------------------------------------------------ 23 : Amsterdam, un quai, des maisons à pignon, un canal
QUAI, XB = 985, 3400                                                   # le pied des maisons ; le bord gauche du bar
def pignon(x, l, h, c, c2, forme_, r, bar=False):
    """Une maison étroite. forme_ : 0 à gradins, 1 en cou, 2 en cloche."""
    y = QUAI-h; m = x+l/2; q = l/2
    if forme_ == 0: d = f'M{x} {QUAI}V{y}'+''.join(f'h{q*.21:.0f}v-34' for _ in range(4))+f'H{m+q*.16:.0f}'+''.join(f'v34h{q*.21:.0f}' for _ in range(4))+f'H{x+l}V{QUAI}Z'
    elif forme_ == 1: d = f'M{x} {QUAI}V{y}C{x+q*.35:.0f} {y} {x+q*.45:.0f} {y-40} {x+q*.45:.0f} {y-104}H{x+l-q*.45:.0f}C{x+l-q*.45:.0f} {y-40} {x+l-q*.35:.0f} {y} {x+l} {y}V{QUAI}Z M{x+q*.36:.0f} {y-104}L{m:.0f} {y-150}L{x+l-q*.36:.0f} {y-104}Z'
    else: d = f'M{x} {QUAI}V{y}C{x+q*.5:.0f} {y-6} {x+q*.4:.0f} {y-70} {x+q*.6:.0f} {y-110}Q{m:.0f} {y-166} {x+l-q*.6:.0f} {y-110}C{x+l-q*.4:.0f} {y-70} {x+l-q*.5:.0f} {y-6} {x+l} {y}V{QUAI}Z'
    s = p(d, c)+clip(d, rect(x+l-14, y-200, 14, h+220, c2))+tr(f'M{m:.0f} {y-62}V{y-40}', NN, 5)+rect(m-3, y-66, 40, 6, NN)+el(m, y-20, 11, 14, r.choice((RC, '#0f0b0a')))+rect(x, y+6, l, 6, c2)
    n = 2 if l < 180 else 3; w = l/n; j = 0
    while y+40+j*118 < QUAI-(330 if bar else 210):
        for i in range(n):
            X, Y = x+w*(i+.5), y+40+j*118; on = r.random() < .34; s += rect(X-23, Y-4, 46, 82, c2)+rect(X-18, Y, 36, 72, r.choice((RC, PA, RO)) if on else '#0f0b0a')+tr(f'M{X} {Y}V{Y+72}M{X-18} {Y+26}H{X+18}', c2, 4)+rect(X-26, Y+76, 52, 6, EC if on else c2)
        j += 1
    if not bar: s += rect(x+16, QUAI-122, 48, 122, c2)+rect(x+22, QUAI-116, 36, 116, '#0f0b0a')+rect(x+22, QUAI-140, 36, 18, RC)+rect(x+84, QUAI-112, l-104, 66, c2)+rect(x+90, QUAI-106, l-116, 54, r.choice(('#0f0b0a', RF)))+rect(x+10, QUAI-12, 62, 12, EF)
    return s
def _quai():
    r = random.Random(14); x = 1290; s = ''; L = [(168, 560, RN, NN, 2), (190, 690, '#3a2c26', '#241a16', 0), (150, 600, RF, '#5d230b', 1), (206, 520, '#4a3029', '#2a1a15', 2), (178, 660, '#2c211d', '#1a1210', 1), (160, 580, '#7a2f0e', '#4a1c0a', 0), (198, 640, '#3a2c26', '#241a16', 1), (170, 700, RF, '#5d230b', 2), (188, 560, '#2f1a13', '#1a0f0b', 0), (176, 650, RN, NN, 1), (200, 590, '#4a3029', '#2a1a15', 2), (170, 680, '#7a2f0e', '#4a1c0a', 0), (190, 560, '#2c211d', '#1a1210', 1)]
    for l, h, c, c2, f in L: s += pignon(x, l, h, c, c2, f, r); x += l
    return s
MAISONS = _quai()
def quai(t):
    """Le quai d'Amsterdam, la nuit : les maisons, l'eau qui les renvoie, une péniche, des vélos."""
    s = rect(1280, QUAI, 2400, 34, EF)+rect(1280, QUAI, 2400, 6, EC, op=.5)+rect(1280, QUAI+34, 2400, 700, '#140e0d')
    s += clip(f'M1280 {QUAI+34}H3680V1420H1280Z', g(f'translate({5*S(t*1.9):.1f} {QUAI+34}) scale(1 -.52) translate(0 {-QUAI})', MAISONS, .42))+eau(QUAI+52, 1400, t, ('#140e0d', '#1f1512', '#0f0b0a', '#3a2016'), 9, 110, x0=1280, x1=3560, amp=12, w=(5, 10), l=(80, 230))
    s += MAISONS+rect(1280, QUAI-4, 2400, 8, NN)
    for x in (1520, 2160, 3120):                                      # les arbres du quai, sans feuilles, et leurs bornes
        s += tr(f'M{x} {QUAI+4}V{QUAI-250}M{x} {QUAI-150}L{x-66} {QUAI-290}M{x} {QUAI-190}L{x+58} {QUAI-330}M{x} {QUAI-240}L{x-24} {QUAI-380}M{x+30} {QUAI-262}L{x+84} {QUAI-296}M{x-36} {QUAI-226}L{x-84} {QUAI-240}', NN, 10)
    for x in range(1330, 3600, 150): s += rect(x-5, QUAI-34, 10, 38, NN)+el(x, QUAI-36, 8, 8, NN)
    for x in (1900, 2950): s += el(x-34, QUAI-26, 27, 27, 'none', NN, 5)+el(x+34, QUAI-26, 27, 27, 'none', NN, 5)+tr(f'M{x-34} {QUAI-26}L{x-12} {QUAI-66}H{x+24}L{x+34} {QUAI-26}M{x-12} {QUAI-66}L{x+2} {QUAI-26}L{x+24} {QUAI-66}L{x+20} {QUAI-82}H{x+36}M{x-20} {QUAI-72}H{x-4}', NN, 5)
    b = 4*S(t*1.6); s += dep(0, b, p(f'M1980 {QUAI+96}H2420Q2440 {QUAI+150} 2380 {QUAI+168}H2030Q1970 {QUAI+150} 1980 {QUAI+96}Z', NN)+tr(f'M1984 {QUAI+98}H2418', RO, 6)+rect(2060, QUAI+54, 220, 44, RN)+rect(2050, QUAI+46, 240, 10, EC)+''.join(rect(2076+i*50, QUAI+64, 32, 22, PA if i != 2 else RC) for i in range(4))+rect(2340, QUAI+20, 8, 78, NN))
    return s
def scene_depart(t, paris, bar):
    """22 → 23 → 24 : un seul travelling. La fenêtre s'éteint, Paris finit, Amsterdam commence ; un mur passe tout près, et on est dans le bar."""
    X = XB*rampe(50.15, 54.35, t); j = XB-X; s = fond('#120d0c')
    if X < 1240: s += dep(-X, 0, clip('M-60 -20H1180V1400H-60Z', paris(t))+p('M1180 -20H1290V1400H1180Z', '#0b0807')+rect(1100, 985, 200, 30, EF))
    if X > 180 and j > 0: s += dep(-X, 0, el(1840, 200, 54, 54, EC)+el(1862, 188, 46, 46, '#120d0c')+quai(t))
    if j < 1090: s += dep(j, 0, clip('M0 -20H1100V1400H0Z', bar(t)))
    m = 540+(j-540)*1.75                                              # un mur, plus près de nous, file plus vite et couvre la jointure ; la lumière du bar en prend le bord
    if m-405 < 1090 and m+400 > -10: s += rect(m-405, -20, 805, 1420, '#0b0706')+rect(m+342, -20, 58, 1420, RN)+rect(m+380, -20, 20, 1420, RF)+rect(m+394, -20, 6, 1420, RO)
    return s
# ------------------------------------------------------------ 24, 27 à 29 : le bar. Lampe (540, 250), table à y = 905, chaise vide au premier plan
CAD = (120, 238, 232, 290)                                             # au mur, le rectangle clair d'un tableau absent
def mur_bar(): 
    s = rect(-200, -300, 1500, 1200, EF)+''.join(rect(-200+i*75, -300, 71, 1200, '#443a36' if i % 3 else '#3c332f') for i in range(20))+''.join(tr(f'M{-200+i*75+(i*31)%60} {(i*137)%700-60}v{60+(i*53)%90}', ED, 3) for i in range(20))
    s += rect(-200, 640, 1500, 16, ED)+rect(-200, 656, 1500, 400, ED)+''.join(rect(-190+i*150, 676, 130, 330, '#2e2724') for i in range(10))
    for y in (286, 430, 574):                                        # étagères du genièvre
        s += rect(742, y, 420, 13, NO)+rect(742, y+13, 420, 6, '#2c2523'); r = random.Random(y)
        for i in range(9): x = 754+i*37; h = r.uniform(62, 98); c = r.choice((NO, RF, ED, EC, RO, '#534741')); s += p(f'M{x} {y}V{y-h*.6:.0f}Q{x} {y-h*.72:.0f} {x+9} {y-h*.76:.0f}V{y-h:.0f}H{x+17}V{y-h*.76:.0f}Q{x+26} {y-h*.72:.0f} {x+26} {y-h*.6:.0f}V{y}Z', c)+rect(x+4, y-h*.42, 18, h*.2, PA if c in (NO, RF, ED) else NO)
    return s
MUR = mur_bar()
def cadre_vide(int_=None):
    x, y, w, h = CAD; return rect(x, y, w, h, PALE)+rect(x, y, 0, 0, '#94806b')+(clip(f'M{x} {y}h{w}v{h}h{-w}Z', int_) if int_ else '')+tr(f'M{x} {y}h{w}v{h}h{-w}Z', '#352d2a', 5)+el(x+w/2, y-13, 5, 5, NO)
def patron(t):
    a = 5*S(t*2.2); s = p(forme([(-40, 0, 1), (-52, -190), (-150, -238), (-196, -330), (-214, -470), (-220, -900, 1), (220, -900, 1), (214, -470), (196, -330), (150, -238), (52, -190), (40, 0, 1)]), NN)
    s = p(forme([(-250, 620, 1), (-246, 330), (-216, 190), (-120, 132), (-70, 108), (-74, 40), (-70, -30), (0, -66), (70, -30), (74, 40), (70, 108), (120, 132), (216, 190), (246, 330), (250, 620, 1)]), NN)+el(-76, 26, 13, 24, NN)+el(76, 26, 13, 24, NN)
    s += tr('M-150 158L120 470M150 158L-120 470', '#2d2624', 15)+tr('M-52 84Q0 100 52 84M-48 62Q0 76 48 62', '#2d2624', 5)
    return g(f'translate({905+a:.1f} 452) scale(.92)', s)
def verre(x, y, k=1, ni=1, t=0):
    b = 2.5*S(t*3+x); return mets(x, y, k, el(0, 4, 40, 9, NN, op=.5)+p('M-34 -108Q-36 -56 -8 -44V-8H8V-44Q36 -56 34 -108Z', EC, op=.55)+p(f'M-33 {-92+b:.1f}Q-30 -54 -8 -46H8Q30 -54 33 {-92-b:.1f}Z', RC)+p('M-26 -4Q0 -14 26 -4Q0 6 -26 -4Z', PA)+tr('M-34 -108Q-36 -56 -8 -44V-8M8 -8V-44Q36 -56 34 -108', PA, 4)+el(0, -108, 34, 7, 'none', PA, 4))
def lampe(a, tir=1):
    """Suspension ; a : angle en degrés autour du plafond."""
    return tr('M0 -700V-54', NN, 8)+p('M-18 -58H18L30 -34C84 -26 118 4 128 44H-128C-118 4 -84 -26 -30 -34Z', RO)+p('M-30 -34C-84 -26 -118 4 -128 44H-86C-76 6 -50 -22 -14 -34Z', RC)+p('M-128 44H128L122 56H-122Z', RF)+el(0, 58, 34, 20, PA)
def chaise(t):
    """La nôtre, vue de dos au premier plan, dans l'ombre."""
    return ''.join(tr('M318 3000V1420C300 1240 330 1036 540 1030C750 1036 780 1240 762 1420V3000', c, w)+tr('M402 3000V1420C392 1270 420 1130 540 1126C660 1130 688 1270 678 1420V3000', c, w*.62) for c, w in ((RF, 40), (NN, 30)))+tr('M352 1180C372 1096 440 1052 530 1046', RO, 5)
def scene_bar(t):
    """24, puis 27 et 28 : la même table. Il s'accuse tête basse, il se redresse pour juger."""
    fin = t > 60; ang = (1.6+2.6*rampe(63.5, 65, t))*S(t*1.5); a = math.radians(ang); lx, ly = 540-700*S(a)*.35, 250; d = 700*S(a)*1.3; s = MUR+cadre_vide()+patron(t)
    s += p(f'M{lx-120:.0f} {ly+56}L{lx-430-d:.0f} 905H{lx+430-d:.0f}L{lx+120:.0f} {ly+56}Z', RO, op=.46)+p(f'M{lx-60:.0f} {ly+56}L{lx-250-d:.0f} 905H{lx+250-d:.0f}L{lx+60:.0f} {ly+56}Z', RC, op=.34)
    s += rect(-200, 905, 1500, 900, '#231c1a')+''.join(tr(f'M{540+(i-6)*110} 905L{540+(i-6)*210} 1500', NN, 5) for i in range(13))+p('M500 960H580L600 1330L700 1400H380L480 1330Z', NN)
    bas = douce(63.9, 64.9, t)*(1-douce(65.35, 66.3, t)); haut = douce(65.35, 66.5, t); k = 1.68*(1+.16*haut)
    s += clip('M-200 -300H1300V955H-200Z', mets(540+4*S(t*1.1), 1262+44*bas+40*haut, k, clamence(lum=RC, dx=4, detail=None, souffle=3*S(t*2.7)+2*S(t*4.3), tete=.9*S(t*1.6)+5*bas, face=True)))
    s += el(540, 960, 560, 74, NN)+el(540, 946, 560, 74, RF)+el(540-d*.5, 944, 330, 42, RO)+tr('M-10 966Q540 1048 1090 966', RC, 5)+verre(410, 950, 1, 1, t)+verre(655, 990, 1.22, 1, t+2)
    v = _f(66.42, 66.94, t); v = v*v*v                                # la suspension balance vers nous et passe devant
    s += chaise(t)+g(f'translate({mix(lx, 540, v):.1f} {mix(ly, 700, v):.1f}) rotate({ang*(1-v):.2f}) scale({zoom(1, 17, v):.3f})', lampe(0))
    if not fin:
        q = sort(52.93, 53.95, t)
        if q < 1: return vers(540, 309, 540, 640, 1, zoom(40, 1, q), 1-q, s, ty=330)
        z = 1+.022*(t-53.95); v = douce(56.35, 57.05, t); return vers(CAD[0]+CAD[2]/2, CAD[1]+CAD[3]/2, 540, 640, z, zoom(1, 4.9, v), v, s)
    v = 1-douce(62.42, 63.2, t); z = 1+.03*_f(63, 66.4, t); return vers(CAD[0]+CAD[2]/2, CAD[1]+CAD[3]/2, 540, 640, z, zoom(1, 4.9, v), v, s)


# ------------------------------------------------------------ 25, 26 : le placard, et les juges à cheval (dessin original)
def cheval(c, c2, br=RO, t=0, j=0):
    n = 3.5*S(t*1.7+j*1.3); s = p(forme([(-150, 640, 1), (-170, 420), (-120, 300), (-40, 240), (20, 150), (70, 60), (110, 30), (150, 120), (150, 250), (110, 420), (120, 640, 1)]), c)
    t_ = p(forme([(70, 70), (84, -6), (110, -40), (118, -74, 1), (132, -36), (176, -6), (226, 60), (262, 116), (268, 150), (244, 172), (212, 166), (180, 140), (142, 132), (120, 150), (86, 140)]), c)
    t_ += p(forme([(66, 60), (74, -14), (106, -52), (96, 0), (92, 60), (60, 150), (10, 230), (-30, 262), (10, 170)]), c2)+el(166, 40, 8, 6, NN if c != NN and c2 != c else c)+(tr('M206 150L226 92L150 62L106 84M226 92L244 160M150 62L140 128', br, 9)+tr('M212 158C170 250 60 300 -30 330', br, 8) if br else '')
    return s+g(f'rotate({n:.2f} 90 120)', t_)
def juge(c, c2, coiffe, col=PA, t=0, j=0):
    b = 3*S(t*1.7+j*1.3+.8); s = p(forme([(-150, 640, 1), (-160, 380), (-140, 170), (-96, 84), (-40, 56), (40, 56), (84, 96), (110, 200), (150, 330), (120, 420), (110, 640, 1)]), c)
    if c2 != c: s += p('M20 62C50 180 70 330 40 640H-6C30 380 20 200 -14 62Z', c2)+p('M-52 66Q0 100 58 70L48 44H-44Z', col)
    s += p(forme([(-40, 60), (-46, 0), (-44, -44), (0, -64), (38, -44), (44, -14), (62, 8, 1), (46, 16), (44, 38), (24, 56), (10, 66)]), NN if c2 != c else c)
    H_ = {0: p(forme([(-78, -22), (-70, -92), (-10, -124), (66, -100), (84, -40), (50, -26), (0, -34), (-40, -14)]), coiffe), 1: p('M-52 -30L-62 -150H56L46 -30Z', coiffe)+p('M-60 -44H54V-18H-58Z', c2 if c2 != c else coiffe), 2: p(forme([(-120, -14), (-40, -34), (-44, -96), (0, -116), (42, -96), (44, -34), (120, -24), (60, -8), (-50, -2)]), coiffe), 3: p(forme([(-60, -14), (-66, -76), (0, -108), (54, -76), (56, -26), (0, -30)]), coiffe)+p(forme([(-56, -40), (-110, 0), (-106, 120), (-76, 130), (-72, 40), (-44, 0)]), coiffe)}
    return g(f'translate(0 {b:.1f})', s+H_[j % 4])
CV = [(300, 430, 0.92, EC, ET, ED, EF, NO, 1), (620, 390, 0.92, NO, ED, RF, RN, RO, 3), (820, 520, 1.05, ED, NO, EC, ET, RF, 1), (110, 560, 1.1, '#534741', EF, RO, RF, NO, 0), (520, 600, 1.16, EC, ET, NO, ED, RC, 2), (170, 810, 1.26, PA, EC, RF, RO, NO, 2), (790, 860, 1.34, ET, EF, RO, RC, PA, 0)]
def cavaliers(t, plat=None, nuit=0):
    s = ''
    for j, (x, y, k, c, c2, m, m2, h, tp) in enumerate(CV):
        if nuit: c, c2, m, m2, h = (teint(a, nuit) for a in (c, c2, m, m2, h))
        if plat: c = c2 = m = m2 = h = plat
        s += mets(x, y, k, dep(-60, -150, juge(m, m2, h, teint(PA, nuit) if not plat else plat, t, tp+4*j))+cheval(c, c2, None if plat else teint(RO if m != teint(RO, nuit) else NO, nuit), t, j))
    return s
def riders(t, nuit=0):
    """Le panneau peint : rochers, ciel rouille, cavaliers en file."""
    s = fond(teinte(RC, '#5f514a', nuit)); s += p('M-10 -10H1100V260C900 200 760 300 560 230C360 170 200 280 -10 210Z', teinte(PA, '#756558', nuit))+p('M-10 480L90 190L190 260L300 80L430 300L560 160L700 320L860 120L960 260L1100 170V700H-10Z', teinte(RF, '#594c46', nuit))+p('M300 80L430 300L380 480L300 300ZM860 120L960 260L900 460L840 300ZM90 190L190 260L150 420Z', teinte(RN, '#534741', nuit))
    return s+cavaliers(t)
def teint(c, n): return teinte(c, '#282120', n)
PALE = '#cbb89a'
def lissage3(P, k):
    """Un point sur une courbe qui passe par P (Catmull-Rom), k de 0 à 1."""
    n = len(P)-1; i = min(n-1, int(k*n)); f = k*n-i; a, b, c, d = P[max(0, i-1)], P[i], P[i+1], P[min(n, i+2)]
    return tuple(.5*(2*b[q]+(c[q]-a[q])*f+(2*a[q]-5*b[q]+4*c[q]-d[q])*f*f+(3*b[q]-a[q]-3*c[q]+d[q])*f**3) for q in (0, 1))
def scene_placard(t):
    """25, 26 : dans le noir du placard, une lampe torche cherche : des chapeaux, des visages, les chevaux, puis tout le panneau. Une fente se referme."""
    o = 1-douce(61.75, 62.4, t); al = rampe(56.95, 57.15, t); u = _f(57.1, 60.6, t); ch = lissage3(((350, 420), (620, 370), (760, 560), (600, 800), (360, 900), (430, 640), (540, 690)), u*u*(3-2*u)); lx, ly = ch[0]+9*S(t*3.7), ch[1]+7*S(t*4.6); R = zoom(215, 1150, rampe(60.0, 61.3, t)); NU = '#0f0b0a'; z = 1+.07*rampe(57.7, 61.8, t); x0, x1 = mix(530, 60, o), mix(546, 1040, o); d = 150*o
    F_ = poly([(x0+d, -20), (x1+d*.5, -20), (x1-d*.2, 1400), (x0-d, 1400)])
    im = rect(-20, -20, 1120, 1420, '#4a1c0d')+''.join(rect(-20+i*128, -20, 7, 1420, '#32120a') for i in range(10))+rect(-20, 1210, 1120, 300, '#2a0f07')
    # le panneau, posé de biais contre la cloison, une couverture tombée au pied
    sx, sy = (540-lx)*.16, (716-ly)*.10; im += g('rotate(-2.2 540 716)', p(f'M{190+sx:.0f} {206+sy:.0f}h720v1040h-720Z', '#1a0a05')+rect(180, 196, 720, 1040, NU)+rect(190, 206, 700, 1020, RF)+rect(200, 216, 680, 1000, RO)+tr('M200 216H880V1216H200Z', RC, 6)+rect(222, 238, 636, 956, NU)+clip('M228 244H852V1188H228Z', mets(222, 236, .60, riders(t))))
    im += p('M90 1420C120 1250 190 1190 300 1204C380 1160 470 1226 560 1206C690 1180 790 1240 880 1214C960 1230 1000 1320 1010 1420Z', '#241410')+p('M300 1204C330 1270 300 1340 320 1420H400C380 1320 392 1262 300 1204ZM560 1206C600 1280 560 1350 590 1420H680C650 1330 660 1260 560 1206ZM880 1214C850 1290 880 1350 850 1420H930C950 1330 930 1270 880 1214Z', '#140c0a')
    # trois clartés franches : presque rien, le bord du faisceau, le faisceau
    s = fond(NU)+im+rect(-20, -20, 1120, 1420, '#130906', op=1-.12*al)
    s += clip(rond(lx, ly, R*1.30), im+rect(-20, -20, 1120, 1420, teinte(NU, RN, al), op=1-.45*al))+clip(rond(lx, ly, R), im+rect(-20, -20, 1120, 1420, NU, op=1-al))
    if o < 1: s = fond(NU)+clip(F_, s)
    # au premier plan, les manteaux pendus et le chapeau sur l'étagère : on est derrière
    b = 5*S(t*1.5)*(.4+o); man = lambda x, c, w: g(f'rotate({b*.25:.2f} {x} 90)', p(f'M{x-20} 60C{x-90*w:.0f} 90 {x-150*w:.0f} 130 {x-160*w:.0f} 220L{x-190*w:.0f} 980H{x+190*w:.0f}L{x+160*w:.0f} 220C{x+150*w:.0f} 130 {x+90*w:.0f} 90 {x+20} 60Z', c)+tr(f'M{x+150*w:.0f} 230L{x+176*w:.0f} 960', RF, 5, .7*o))
    s += rect(-20, -20, 1120, 66, '#060404')+rect(-20, 44, 1120, 7, RF, op=.7*o)+man(-10, '#060404', 1.1)+man(1090, '#060404', 1.1).replace(RF, '#060404')+tr('M930 240L904 960', RF, 5, .7*o)
    return cam(540, 640, z, s)
