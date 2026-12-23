"""Livre 10 · palette, ruban, personnages et foule. Chaque élément récurrent n'a qu'un dessin, ici.
Le carmin est l'odeur : toujours ruban, cheveux ou tissu, jamais goutte ni flaque. Grenouille n'en a pas ; tête nue parmi les chapeaux."""
import math, random
from affiche import *
S, C, PI = math.sin, math.cos, math.pi
CA, CF, CN, CV = '#a5141f', '#6b0d15', '#3a070c', '#c8303a'
RS, RD, RL, RM, RB, RN = '#e0a896', '#b9705f', '#f0cfc2', '#8a4a40', '#5a2a27', '#371619'
PA, NO, NN = '#f7ece4', '#1e0c0e', '#140709'


def _pts(i, c, pas, r, a=22): return f'<pattern id="{i}" width="{pas}" height="{pas}" patternUnits="userSpaceOnUse" patternTransform="rotate({a})"><circle cx="{pas/2}" cy="{pas/2}" r="{r}" fill="{c}"/></pattern>'
def _hac(i, c, pas, e, a): return f'<pattern id="{i}" width="{pas}" height="{pas}" patternUnits="userSpaceOnUse" patternTransform="rotate({a})"><rect width="{e}" height="{pas}" fill="{c}"/></pattern>'
MOTIFS = '<defs>'+_hac('hn', NO, 12, 4, -38)+_hac('hd', RD, 13, 4, -38)+_hac('hf', CF, 12, 4, -38)+_hac('hv', CN, 14, 5, 90)+''.join(_pts(f'd{k}', RD, 13, r) for k, r in enumerate((1.6, 2.7, 3.9)))+''.join(
    _pts(f'f{k}', CF, 13, r) for k, r in enumerate((1.6, 2.7, 3.9)))+''.join(_pts(f'n{k}', NO, 13, r) for k, r in enumerate((1.6, 2.7, 3.9)))+'</defs>'


def dep(x, y, s): return g(f'translate({x:.1f} {y:.1f})', s)
def mets(x, y, k, s, r=0, kx=None): return g(f'translate({x:.1f} {y:.1f}) rotate({r:.2f}) scale({kx if kx is not None else k:.4f} {k:.4f})', s)
def rect(x, y, w, h, c, **k): return p(f'M{x:.1f} {y:.1f}h{w:.1f}v{h:.1f}h{-w:.1f}Z', c, **k)
def forme(pts, n=8): return poly(lissage(pts, n))
def lisere(d, c, lum, dx=5, dy=3): return p(d, lum)+clip(d, g(f'translate({dx} {dy})', p(d, c)))


# ------------------------------------------------------------ le ruban : une mèche de cheveux au vent
def ruban(d, w, t=0, brins=7, tours=2.2, cols=(CF, CA, CA, CV, CA, CF, CA, RS), graine=1, debut=.0, fin=.0, n=90, prof=(1, 1)):
    """d : tracé (M, C, Q) de la ligne du milieu ; w : largeur pleine. Des brins pleins s'enroulent autour de la ligne et s'effilent aux bouts.
    debut, fin : largeur relative aux deux bouts ; prof : échelle au départ et à l'arrivée (perspective). t fait couler l'ondulation."""
    P = bez(d, n); T = np.gradient(P, axis=0); T /= np.maximum(np.hypot(*T.T), 1e-6)[:, None]; N = np.c_[-T[:, 1], T[:, 0]]
    u = np.linspace(0, 1, n); r = random.Random(graine); s = ''
    env = np.sin(PI*np.clip(u, 0, 1))**.55; env = np.maximum(env, np.where(u < .5, debut, fin)*np.ones(n)) if debut or fin else env
    w = w*np.linspace(*prof, n)
    for k in range(brins):
        a = r.uniform(0, 2*PI); f = tours*r.uniform(.8, 1.2); off = (w*.34)*env*np.sin(a+2*PI*f*u-1.6*t)+(w*.2)*env*(k/(brins-1)-.5)*2
        e = w*r.uniform(.10, .19)*env*(.72+.28*np.cos(a*1.7+2*PI*f*u-1.6*t)); q0, q1 = r.uniform(0, .05), r.uniform(.95, 1)
        m = (u >= q0) & (u <= q1); e = e*np.clip((u-q0)/.05, 0, 1 if not debut else 9)**.8 if not debut else e
        G, D = (P+N*(off+e)[:, None])[m], (P+N*(off-e)[:, None])[m]
        s += p(poly(np.r_[G, D[::-1]]), cols[k % len(cols)])
    return s


# ------------------------------------------------------------ Grenouille : petit, voûté, la tête rentrée, une épaule plus haute, tête nue. Pieds en (0, 0), environ 400 de haut
def grenouille(lum=RS, dx=5, pas=None, goutte=False, detail='#3a1c1e'):
    m = pas is not None; a, b = (max(0, S(pas)), max(0, -S(pas))) if m else (0, 0); s = ''
    for x, lv, inc in ((-27, a, -2), (25, b, 9)):                             # bas clairs et souliers à boucle ; la jambe droite traîne
        s += p(f'M{x-13} -110H{x+13}L{x+9+inc} {-14-18*lv:.0f}H{x-9+inc}Z', RM)+p(f'M{x-1} -110H{x+13}L{x+9+inc} {-14-18*lv:.0f}H{x+inc}Z', RB)+p(forme([(x-13+inc, -20-18*lv), (x+13+inc, -20-18*lv), (x+19+inc, -5-18*lv), (x+14+inc, 0-10*lv, 1), (x-14+inc, 0-10*lv, 1), (x-19+inc, -5-18*lv)]), NO)
    man = forme([(-18, -334), (-52, -340), (-84, -318), (-98, -270), (-104, -214), (-112, -160), (-108, -132), (-94, -124), (-86, -140), (-92, -96), (-102, -48, 1), (-66, -40), (-34, -46), (-6, -40, 1), (0, -110, 1), (7, -40, 1), (40, -45), (72, -38), (108, -50, 1), (92, -100), (84, -136), (92, -116), (106, -124), (110, -152), (100, -206), (92, -258), (74, -294), (44, -314), (18, -322)])
    s += lisere(man, NO, lum, dx, 3)+tr('M4 -300Q-4 -210 0 -116', detail, 4)+tr('M-58 -188Q-60 -110 -70 -50M-34 -186Q-32 -110 -36 -56M56 -184Q58 -110 72 -48M32 -184Q32 -110 38 -56', detail, 3.5)
    s += tr('M-86 -140Q-70 -210 -76 -280M82 -136Q70 -200 74 -258', detail, 4)+tr('M-110 -158Q-98 -150 -86 -154M108 -150Q96 -142 84 -146', detail, 4)+el(-26, -190, 4.5, 4.5, RM)+el(24, -188, 4.5, 4.5, RM)
    s += p('M-26 -334Q2 -318 32 -326L34 -314Q2 -304 -30 -320Z', PA)
    tt = forme([(-33, -322), (-44, -330), (-41, -362), (-36, -384), (-18, -400), (6, -405), (28, -393), (38, -368), (37, -342), (45, -326), (32, -320), (20, -312), (8, -317), (-4, -308), (-18, -318)])
    s += lisere(tt, NO, lum, dx, 3)+tr('M2 -396Q-26 -380 -26 -336M6 -396Q0 -366 2 -334M12 -394Q32 -374 28 -334', detail, 3)
    if goutte: s += dep(50, -304, p('M0 -15C6 -5 10 1 10 7A10 10 0 0 1 -10 7C-10 1 -6 -5 0 -15Z', RS)+el(-3.4, 7, 2.4, 3.8, PA))
    return s


# ------------------------------------------------------------ la foule, de dos : tricornes, bonnets, perruques. Épaules vers y = 0, tête vers -120
def tete(k, c=NO, lum=None, reg=0, dx=4):
    """k : 0, 1 tricorne ; 2 bonnet ; 3 perruque à catogan ; 4 chapeau de paysan. reg de -1 à 1 : tête tournée."""
    L = lambda d, cc=c: lisere(d, cc, lum, dx, 4) if lum else p(d, cc)
    s = L(forme([(-20, -58), (-62, -40), (-92, 0), (-106, 90), (-114, 250), (-124, 420, 1), (0, 436), (124, 420, 1), (114, 250), (106, 90), (92, 0), (62, -40), (20, -58)])); q = 10*reg
    s += p(forme([(-24+q, -44), (-36+q, -80), (-32+q, -116), (32+q, -116), (36+q, -80), (24+q, -44)]), c)
    if k in (0, 1):                                                          # tricorne de dos : aile relevée, deux pointes tombantes, calotte derrière
        s += L(forme([(-30+q, -128), (-24+q, -156), (0+q, -163), (24+q, -156), (30+q, -128)]))
        A = [(-86, -108, 1), (-54, -136), (-4, -147), (50, -137), (84, -110, 1), (40, -100), (0, -95), (-42, -99)] if k == 0 else [(-74, -104, 1), (-40, -142), (10, -150), (62, -132), (98, -116, 1), (48, -98), (4, -94), (-38, -96)]
        s += L(forme([(a[0]+q, *a[1:]) for a in A]))+tr(f'M{A[0][0]+14+q} -112Q{q-34} -138 {q} -138Q{q+38} -138 {A[4][0]-14+q} -115', RM, 3.5)
        if k == 0: s += p(f'M{-7+q} -80H{7+q}L{9+q} -34L{q} -24L{-9+q} -34Z', c)+p(f'M{-15+q} -60L{q} -54L{15+q} -60L{13+q} -46L{q} -52L{-13+q} -46Z', RM)
    elif k == 2:
        s += L(forme([(-44+q, -88), (-52+q, -122), (-30+q, -154), (4+q, -160), (36+q, -148), (52+q, -118), (44+q, -88), (0+q, -78)]), RL)+p(forme([(-48+q, -92), (-28+q, -84), (0+q, -80), (28+q, -84), (48+q, -92), (52+q, -76), (28+q, -68), (0+q, -64), (-28+q, -68), (-52+q, -76)]), PA)+tr(f'M{-46+q} -98Q{q} -80 {46+q} -98', RD, 6)+tr(f'M{-16+q} -146Q{-26+q} -120 {-20+q} -98M{12+q} -150Q{20+q} -120 {14+q} -96', RD, 3)
    elif k == 3:
        s += L(forme([(-40+q, -72), (-46+q, -106), (-34+q, -142), (0+q, -154), (34+q, -142), (46+q, -106), (40+q, -72), (0+q, -62)]), RL)+''.join(tr(f'M{x+q} {-140+abs(x)*.5}Q{x*1.35+q} -104 {x*1.1+q} -76', RD, 3) for x in (-26, -9, 9, 26))+p(f'M{-9+q} -66H{9+q}L{7+q} 6L{q} 20L{-7+q} 6Z', RL)+p(f'M{-22+q} -62L{q} -54L{22+q} -62V-40L{q} -48L{-22+q} -40Z', NO)
    else:
        s += L(forme([(-36+q, -104), (-34+q, -146), (-10+q, -158), (22+q, -154), (36+q, -138), (36+q, -104)]))+L(forme([(-96+q, -104), (-50+q, -116), (0+q, -110), (50+q, -116), (96+q, -106), (60+q, -90), (0+q, -84), (-60+q, -90)]))+tr(f'M{-36+q} -114Q{q} -102 {36+q} -114', RM, 5)
    return s


def maisons(seed, x0, x1, y, c, toit, fen=None, h=(150, 260), dens=.5, l=(90, 150), trait=None):
    """Façades provençales : toits bas, volets, génoises. Rend (dessin, centres des fenêtres)."""
    r = random.Random(seed); s = ''; F = []; R = []; x = x0
    while x < x1:
        w = r.uniform(*l); H_ = r.uniform(*h); a = r.uniform(14, 30); sg = r.choice((0, 1))
        R.append((x-8, y-H_-a, x+w+8, y+6)); s += p(f'M{x:.0f} {y+6}V{y-H_:.0f}H{x+w:.0f}V{y+6}Z', c)+p(f'M{x-8:.0f} {y-H_+4:.0f}L{x+(w*.5 if sg else w*.12):.0f} {y-H_-a:.0f}L{x+(w*.5 if sg else w):.0f} {y-H_-a:.0f}L{x+w+8:.0f} {y-H_+4:.0f}Z', toit)
        if r.random() < .5: u = x+w*r.uniform(.2, .7); s += rect(u, y-H_-a-24, 16, 40, c)
        if trait: s += tr(f'M{x:.0f} {y-H_+9:.0f}H{x+w:.0f}', trait, 3)
        nx = max(2, int(w//46)); q = w/nx
        for i in range(nx):
            for j in range(max(1, int(H_//74))):
                X, Y = x+(i+.5)*q, y-H_+44+j*72
                if r.random() < dens: F.append((X, Y)); s += rect(X-9, Y-15, 18, 30, fen) if fen else ''
        x += w
    return s, F, R
