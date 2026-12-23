"""Livre 7 · plan 8 : le cahier, dessiné à plat et à l'encre, vu d'en haut. L'ombre de l'angle mort recouvre la chambre ; il reste lui, et le cahier rouge.
Repère : la page de droite, 420 × 529, centrée en (0, 0) ; agrandie, c'est exactement l'image du plan 9."""
from commun import *
from affiche import _f
import angle_mort as AM
W, H = 420, 529; ZF = 1080/W


def main(P, a=2.2, g_=1, n=5):
    """Un contour droit redessiné à la main : il tremble un peu, toujours pareil."""
    r = random.Random(g_); R = []
    for (x0, y0), (x1, y1) in zip(P, P[1:]+P[:1]):
        for i in range(n): u = i/n; k = a*.55 if i else a*.3; R.append((x0+(x1-x0)*u+r.uniform(-k, k), y0+(y1-y0)*u+r.uniform(-k, k)))
    return poly(R)
def rect(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def feuille(c, k, graine, rouge=False, y=0.):
    """Un feuillet (ou la couverture) qui tourne autour de la reliure, à gauche de la page. c : de 1 (à droite) à -1 (à gauche) ; k : soulèvement."""
    x0 = -W/2-6; e = 15 if rouge else 0; L = (W+6+e)*c; t, b = -H/2-e, H/2+e; P = [(x0, t), (x0+L*.5, t-k*.75), (x0+L, t-k), (x0+L, b+k*.55), (x0+L*.5, b+k*.35), (x0, b)]
    if not rouge: s = p(main(P, 1.6, graine), PA if c < 0 else PO); return s+p(main([(x0, t), (x0+L*.16, t-k*.3), (x0+L*.16, b+k*.15), (x0, b)], 1, graine+1), '#c3c7bd' if c > 0 else PO)
    s = p(main(P, 2.4, graine), VE if c > 0 else VF); q = lambda u, v: (x0+L*u, t+(b-t)*v-k*u*(1-v)*.9+k*u*v*.5)
    if c > 0:
        s += p(main([q(0, 0), q(.11, 0), q(.11, 1), q(0, 1)], 1.5, 5), VF)+p(main([q(.62, 0), q(1, 0), q(1, 1), q(.30, 1)], 1.5, 6), 'url(#hr)')
        s += p(main([q(.30, .17), q(.82, .165), q(.825, .33), q(.295, .335)], 1.6, 7, 2), PA)+tr('M%.1f %.1fL%.1f %.1fM%.1f %.1fL%.1f %.1f' % (*q(.36, .225), *q(.75, .222), *q(.36, .275), *q(.62, .273)), '#9aa19a', 4)
        s += p(poly([q(.93, 0), q(1.01, -.01), q(1.01, .05)]), '#7a1e10')+p(poly([q(.94, 1), q(1.01, 1.01), q(1.01, .95)]), '#7a1e10')+tr('M%.1f %.1fQ%.1f %.1f %.1f %.1f' % (*q(.5, .62), *q(.6, .58), *q(.72, .66)), '#b52c19', 5)
    else: s += p(main([q(.05, .025), q(.965, .03), q(.965, .97), q(.05, .975)], 1.6, 8), PO)
    return s


def lignes_gauche():
    s = ''
    for i, y in enumerate((190, 370, 550, 730, 910)): Y = -H/2+y/ZF; s += tr(f'M{-W/2-W-2} {Y+2:.1f}C{-W/2-W*.7:.0f} {Y-2:.1f} {-W/2-W*.3:.0f} {Y+3:.1f} {-W/2-8} {Y:.1f}', '#8fb5b3', 2.4)
    return s
def livre(o, page, creux=1.):
    """o : 0 fermé, 1 ouvert."""
    s = p(main(rect(-W/2-20-(W+16)*max(0, min(1, (o-.45)/.4)), -H/2+12, W/2+34, H/2+40), 4, 3), '#05070a')          # son ombre
    s += p(main(rect(-W/2-10, -H/2-15, W/2+15, H/2+15), 2.4, 11), VF)
    for i in (3, 2, 1): s += p(main(rect(-W/2-4, -H/2-1+i*1.2, W/2+i*3.2, H/2+i*3.4), 1.6, 20+i), ('#aab0a7', PO, '#bfc4ba')[i-1])
    s += p(main(rect(-W/2-6, -H/2-2, W/2+2, H/2+2), 1.4, 30), PA)
    if o > .02: s += clip(poly(rect(-W/2, -H/2, W/2, H/2)), page)
    s += p(main([(-W/2-6, -H/2), (-W/2+15, -H/2+4), (-W/2+9, 0), (-W/2+16, H/2-4), (-W/2-6, H/2)], 1.4, 31), PO, op=round(.9*creux, 3))
    F = []
    for i, (a, b) in enumerate(((0, .74), (.20, .88), (.32, 1.0))): u = _f(a, b, o); u = u*u*(3-2*u); F.append((math.cos(math.pi*u), 46*math.sin(math.pi*u), i))
    for c, k, i in [f for f in F if f[0] <= 0]+[f for f in F if f[0] > 0][::-1]: s += feuille(c, k, 40+7*i, i == 0)
    if o > .9: s += g('', lignes_gauche(), round(rampe(.9, 1, o), 3))
    if o > .74: s += '' if creux <= 0 else tr(f'M{-W/2-6} {-H/2-6}C{-W/2-2} {-H/6} {-W/2-9} {H/6} {-W/2-5} {H/2+6}', '#8b938f', 3, op=round(creux*rampe(.74, .9, o), 3))
    return s


def lui(t, dx, dy):
    """Lui, vu d'en haut : les épaules, les manches qui vont vers le cahier, les cheveux blancs."""
    b = 1+.012*math.sin(2*t); s = p(poly(lissage([(-40, -70), (60, -150), (150, -230), (205, -300), (262, -262), (232, -150), (212, 10), (120, 70), (-120, 70), (-212, 10), (-232, -150), (-262, -262), (-205, -300), (-150, -230), (-60, -150)], 8)), '#05070a')
    s = g('translate(16 26)', s)
    corps = [(-250, 60), (-262, -20), (-214, -84), (-110, -112), (0, -108), (110, -112), (214, -84), (262, -20), (250, 60), (150, 112), (0, 126), (-150, 112)]
    for sg in (-1, 1): s += p(poly(lissage([(sg*a, b_) for a, b_ in ((150, -80), (246, -60), (268, -130), (236, -226), (176, -318), (120, -290), (150, -210), (176, -140))], 7)), '#1b212c')+tr(f'M{sg*122} -286L{sg*178} -314', TF, 6)
    s += p(poly(lissage(corps, 8)), '#232a36')+p(poly(lissage([(-250, 60), (-150, 112), (0, 126), (150, 112), (250, 60), (180, 60), (0, 78), (-180, 60)], 8)), '#161b25')+tr('M-120 -98C-60 -60 60 -60 120 -98M0 -70V112', '#39404d', 5)
    s += p(poly(lissage([(-84, -44), (-90, -76), (-86, -104), (-74, -146), (-58, -160), (-30, -176), (4, -186), (18, -190), (30, -180), (62, -162), (84, -138), (92, -126), (92, -100), (90, -58), (90, -38), (72, -22), (40, 0), (26, 8, 1), (10, 2), (-24, 2), (-40, 5), (-52, -8)], 7)), PA)+p(poly(lissage([(92, -100), (90, -58), (90, -38), (72, -22), (40, 0), (26, 8, 1), (10, 2), (-24, 2), (6, -22), (46, -48), (70, -92), (84, -138)], 7)), PO)
    c = lambda a, r0, r1: (lambda q: tr('M%.1f %.1fQ%.1f %.1f %.1f %.1f' % (*q(a, r0), *q(a+.34, (r0+r1)/2), *q(a+.85, r1)), '#b7beb4', 4))(lambda w, r_: (6+r_*math.cos(w), -100+r_*.98*math.sin(w)))
    s += ''.join(c(i*math.tau/9+.2*(i % 2), 20+10*(i % 3), 58+9*(i % 2)) for i in range(9) if i % 3); return g(f'translate({dx:.1f} {dy:.1f}) scale({b:.4f})', s)


E0 = .02                                                       # la caméra de la vue d'en haut
def scene(t, page, lum):
    """Du plan 7 au plan 9, un seul mouvement, sans coupe : la chambre et la table grandissent ensemble ; la lumière baisse, il reste lui et le cahier ; la page vient à nous."""
    e = _f(18.35, 21.35, t); e = e*e*e*(e*(6*e-15)+10); f = _f(21.98, 23.60, t); f = f*f*f*(f*(6*f-15)+10); c = AM.camera(E0, 0); y = AM.YT+AM.TP
    A, B, D = (np.array(c.pt(q)) for q in ((AM.BX, y, AM.BZ1), (AM.BX+AM.LP_, y, AM.BZ1), (AM.BX, y, AM.BZ0))); m = (B+D)/2; s0 = np.linalg.norm(B-A)/W; r0 = math.degrees(math.atan2(*(B-A)[::-1]))
    s1 = zoom(s0, 1.04, e); S_ = zoom(s1, ZF, f); X, Y = mix(mix(m[0], 640, e), 540, f), mix(mix(m[1], 560, e), 680, f); R = mix(mix(r0, -5, e), 0, f); o = _f(21.10, 22.05, t); n = rampe(19.35, 20.45, t); s = fond('#0b0d12')
    if n < 1: s += g(f'translate({X:.2f} {Y:.2f}) rotate({R-r0:.3f}) scale({S_/s0:.5f}) translate({-m[0]:.2f} {-m[1]:.2f})', AM.scene(0, lum, 0, E0, True))+(p('M-10 -10H1100V1400H-10Z', '#0b0d12', op=round(n, 3)) if n > 0 else '')
    q = ''; b = rampe(20.0, 20.9, t)
    if b > 0:
        for i in range(-9, 13): q += tr(f'M-1500 {i*92}C-900 {i*92+14*math.sin(i*2.1):.0f} -300 {i*92-12*math.sin(i):.0f} 300 {i*92+9*math.cos(i*1.7):.0f}S1200 {i*92+8} 1600 {i*92}', '#1b212c', 4)+tr(f'M{(i*337)%900-700} {i*92+38}q90 -13 190 4', '#161b25', 4)
        q = g('', q, round(b, 3)) if b < 1 else q
    v = rampe(.35, .9, o)
    if v > 0: q += p(main(rect(-W*1.5-130, -H/2-120, W/2+150, H/2+150), 16, 60, 5), '#1d2430', op=v)+p(main(rect(-W*1.5-60, -H/2-60, W/2+76, H/2+82), 10, 61, 5), '#2a3140', op=v)
    q += lui(t, mix(-250, -225, e), mix(470, 660, e))
    # l'encrier, le porte-plume
    q += g(f'translate({W/2+150} -170)', p(main(rect(-52, -50, 56, 58), 4, 70, 2), '#05070a')+p(main(rect(-56, -58, 48, 46), 3, 71, 2), '#2a3140')+el(-4, -6, 34, 34, '#0b0d12')+el(-4, -6, 24, 24, '#4a140c')+p('M-22 -14a20 20 0 0 1 20 -12l-2 7a13 13 0 0 0 -12 8Z', PA))
    q += g(f'translate({W/2+128} 90) rotate(13)', p('M-2 -118L16 -118L12 130L2 130Z', '#05070a')+p('M-9 -124H7L4 112H-6Z', VE)+p('M-1 -124H7L4 112H-1Z', VF)+p('M-6 112H4L-1 164Z', PA)+tr('M-1 128V158', NO, 2))
    q += livre(o, g(f'translate({-W/2} {-H/2}) scale({W/1080:.6f})', page), 1-rampe(.55, 1, f)); q = fin(q, S_, .12)
    return s+g(f'translate({X:.2f} {Y:.2f}) rotate({R:.3f}) scale({S_:.5f})', q)
