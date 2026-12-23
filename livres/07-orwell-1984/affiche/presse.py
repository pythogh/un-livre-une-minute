"""Livre 7 · plans 4 → 5 et 5 : le journal se déroule devant l'écran, puis on le regarde de biais, comme une affiche géante. L'échelle et lui sont devant, leur ombre est dessus.
Unités : les pixels de la page vue de face ; y vers le haut dans l'espace."""
import base64, io
import cv2
from volume import *
from affiche import _f, W as LW, H as LH
import resvg_py
from PIL import Image
F0 = 1150


def oeil(z, cx=540, cy=680, sy=680, lac=0., inc=0.): return Cam((cx, -cy, 0), F0/z, inc, lac, F0, 540, sy)
def tableau(cam, svg, motifs, k=1.35, x0=-160, y0=-240, w=1420, h=1860):
    """Peint la page à plat, puis la met en perspective."""
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} {y0} {w} {h}">{motifs}{svg}</svg>'; a = np.asarray(Image.open(io.BytesIO(resvg_py.svg_to_bytes(svg_string=s, width=int(w*k), height=int(h*k)))).convert('RGB'))
    A = np.float32([(0, 0), (w*k, 0), (w*k, h*k), (0, h*k)]); B = np.float32([cam.pt((x0+u, -(y0+v), 0)) for u, v in ((0, 0), (w, 0), (w, h), (0, h))]); q = 1.0
    b = cv2.warpPerspective(a, cv2.getPerspectiveTransform(A, B), (LW, LH), flags=cv2.INTER_AREA, borderValue=(16, 71, 77)); o = io.BytesIO(); Image.fromarray(b).save(o, 'PNG', compress_level=1)
    return f'<image x="0" y="0" width="{LW}" height="{LH}" href="data:image/png;base64,{base64.b64encode(o.getvalue()).decode()}"/>'
DEFS = '<defs><linearGradient id="pliH" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14171f" stop-opacity="0"/><stop offset=".49" stop-color="#14171f" stop-opacity=".15"/><stop offset=".51" stop-color="#fff" stop-opacity=".10"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><linearGradient id="pliV" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#14171f" stop-opacity="0"/><stop offset=".49" stop-color="#14171f" stop-opacity=".13"/><stop offset=".51" stop-color="#fff" stop-opacity=".08"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><linearGradient id="jour" x1="0" y1="0" x2="1" y2=".9"><stop offset="0" stop-color="#fff" stop-opacity=".18"/><stop offset=".55" stop-color="#14171f" stop-opacity="0"/><stop offset="1" stop-color="#14171f" stop-opacity=".30"/></linearGradient></defs>'
def plis():
    """La page a été pliée : trois plis marqués, et la lumière vient d'en haut à gauche."""
    r = lambda x, y, w, h, c, o=1.: p(f'M{x} {y}h{w}v{h}h{-w}Z', f'url(#{c})', op=o)
    return r(-400, 390, 2000, 180, 'pliH')+r(-400, 1010, 2000, 180, 'pliH', .8)+r(430, -400, 200, 2300, 'pliV')+r(-400, -400, 2000, 2300, 'jour')


def ombre_echelle(x, y, rx, ry, penche=0.):
    """L'ombre de l'échelle et de lui, sur la page."""
    dx, dy = 92, 58; s = tr(f'M{x-46+dx} -420V1900M{x+46+dx} -420V1900', NO, 17)+''.join(tr(f'M{x-46+dx} {k+dy}H{x+46+dx}', NO, 12) for k in range(-340, 1800, 74))
    return g('', s+g(f'translate({x+dx} {y+dy}) scale(.80)', winston(c=NO, cheveux=NO))+tr(f'M{x+dx} {y-140+dy}L{rx+14} {ry+14}', NO, 11), .20)
def echelle3d(cam, x, y, t, rx, ry, larg, haut, pas=0.):
    """L'échelle roulante : montants ronds, barreaux ; lui dessus, de dos ; son rouleau touche la page."""
    Z = -150; b = -1500; T = ('#05070a', '#1d2430', '#3d4656', '#8b95a5'); P = lambda u, v, z=Z: (u, -v, z); s = ''
    for k in range(-340, 1700, 74): s += cylindre(cam, P(x-46, k), P(x+46, k), 6.5, T[:3], -1)
    for sg in (-1, 1): s += ''.join(cylindre(cam, P(x+sg*48, u), P(x+sg*48, u+201), 9, T) for u in range(-460, 1900, 200))
    # le rouleau, gorgé d'encre
    v = haut > larg; A, B = (P(rx, ry-haut/2, -16), P(rx, ry+haut/2, -16)) if v else (P(rx-larg/2, ry, -16), P(rx+larg/2, ry, -16)); R = (larg if v else haut)/2
    r_ = cylindre(cam, P(x+16, y-178, Z-20), P(rx, ry, -30), 6, T[:3])+cylindre(cam, A, B, R, ('#030406', '#14171f', '#2a3140', '#5b6475'))
    X, Yp = cam.pt(P(x, y, Z-24)); K = cam.ech(P(x, y, Z-24)); q = 5*math.sin(9*t)*pas
    return r_+s+g(f'translate({X:.1f} {Yp+q*K:.1f}) rotate({1.5*math.sin(1.8*t):.2f} 0 {-120*K:.0f}) scale({.70*K:.4f})', g('translate(0 -206) scale(1.13 1.05) translate(0 206)', winston(c=PA, cheveux=PA))+winston())


def deroule(t, a, b, chambre, page):
    """Le papier descend devant l'écran, encore en rouleau ; le rouleau maigrit, touche le bas et s'en va."""
    k = _f(a, b, t); e = k*k*(3-2*k)*.55+k*.45; R = mix(150, 62, e); yr = mix(-190, 1360+260, e); inc = 2.6*(1-e)*math.sin(2.2*k+.6)
    f = lambda y0, y1, c, **q: p(f'M-200 {y0:.1f}H1300V{y1:.1f}H-200Z', c, **q); s = chambre+f(yr, yr+R*3.2, 'url(#ombreR)', op=min(1, k*6))
    q = clip(f'M-200 -500H1300V{yr:.1f}H-200Z', page+f(yr-420, yr, 'url(#creuxR)', op=1-_f(.72, 1, k)))
    T = (('#5d6562', 1), ('#8b938f', .90), ('#b9bfb8', .76), ('#d3d6cc', .56), (PA, .34), ('#ffffff', .12)); o = -.18
    q += f(yr-R, yr+R, T[0][0])+''.join(f(yr+R*(o*(1-w)*1.6-w), yr+R*(o*(1-w)*1.6+w), c) for c, w in T[1:])
    q += ''.join(f(yr+R*math.sin(h+t*9)-1.2, yr+R*math.sin(h+t*9)+1.6, '#8b938f', op=.55*max(0, math.cos(h+t*9))) for h in np.linspace(0, math.tau, 9)[:-1])      # les lignes imprimées défilent sur le rouleau
    return s+g(f'rotate({inc:.2f} 540 {yr:.0f})', q)
DEFS += '<defs><linearGradient id="ombreR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05080b" stop-opacity=".78"/><stop offset="1" stop-color="#05080b" stop-opacity="0"/></linearGradient><linearGradient id="creuxR" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#14171f" stop-opacity="0"/><stop offset=".7" stop-color="#fff" stop-opacity=".5"/><stop offset="1" stop-color="#14171f" stop-opacity=".45"/></linearGradient></defs>'
