"""Livre 05, le bureau des plans 14 et 15 : les éditions juridiques. Une archive du sol au plafond, une fenêtre sur la place, un bureau encombré.
Le fond reste dans les rouges sombres : ce qui se joue devant (journal, ombres) garde le contraste."""
from commun import *
import lot1 as L1

DOS = ('#7d1f12', '#6a1a10', '#8c2616', '#571509', '#9a2c19', '#4a130b', '#74301c')


@lru_cache(None)
def dossiers(x0, x1, y, h, graine, k=1., clair=0.):
    """Une planche de dossiers : reliures inégales, étiquettes, quelques-uns penchés ou couchés. y : dessus de la planche."""
    r = random.Random(graine); s = p(carre(x0, y-h, x1-x0, h), '#2e0e08'); x = x0+4*k
    while x < x1-16*k:
        w = r.choice((17, 21, 26, 32, 38))*k; hh = h*r.uniform(.62, .90); c = teinte(r.choice(DOS), '#d2553a', clair)
        if x+w > x1-4: break
        u = r.random()
        if u < .07 and x+88*k < x1: 
            for j in range(r.choice((3, 4))): cc = teinte(r.choice(DOS), OM, r.choice((.0, .0, .45))); s += p(carre(x+r.uniform(0, 7)*k, y-(j+1)*15*k, 78*k, 14*k), cc)+p(carre(x, y-(j+1)*15*k+11*k, 80*k, 3*k), '#2e0e08')
            x += 92*k; continue
        if u < .12: x += r.uniform(12, 30)*k; continue
        a = r.choice((0, 0, 0, 0, 0, 0, 5, -4)); b = p(carre(0, -hh, w-2*k, hh), c)+p(carre(w*.66, -hh, w*.34-2*k, hh), teinte(c, NO, .28))
        b += p(carre(0, -hh+9*k, w-2*k, 3.5*k), teinte(c, NO, .4))+p(carre(0, -14*k, w-2*k, 3.5*k), teinte(c, NO, .4))
        if w > 20*k and r.random() < .72:
            e = teinte(c, OM, r.choice((.5, .72))); b += p(carre(w*.16, -hh*.72, w*.60, hh*.24), e)+''.join(p(carre(w*.24, -hh*.72+(5+j*7)*k, w*.44*(1 if j else .7), 2.6*k), teinte(c, NO, .3)) for j in range(2))
        if r.random() < .16: b += p(f'M{w*.3:.1f} -2v{16*k:.1f}l{4*k:.1f} {-5*k:.1f}l{4*k:.1f} {5*k:.1f}v{-16*k:.1f}Z', RO)
        s += g(f'translate({x:.1f} {y}) rotate({a})', b); x += w+(3*k if a else 0)
    return s+p(carre(x0-6, y, x1-x0+12, 13*k), '#8c2616')+p(carre(x0-6, y+9*k, x1-x0+12, 8*k), '#250b06')


def ville(x, y, w, h, t=0):
    """Ce qu'on voit par la fenêtre : le ciel clair, les toits et le clocher de la place."""
    v = carre(x, y, w, h); r = random.Random(12); s = p(v, CR)+el(x+w*.70, y+h*.30, w*.15, w*.15, '#e8875f'); X = x-10
    for i, (dx, dy, l) in enumerate(((.1, .2, .5), (.62, .52, .55))): s += p(f'M{x+w*dx:.0f} {y+h*dy:.0f}q{w*l*.3:.0f} {-h*.05:.0f} {w*l*.5:.0f} {-h*.015:.0f}q{w*l*.3:.0f} {-h*.04:.0f} {w*l*.5:.0f} {h*.015:.0f}Z', OM)
    for c, lo, hi in (('#dba184', .30, .44), ('#c06a4c', .14, .30)):
        X = x-10
        while X < x+w: l = r.uniform(.13, .22)*w; q = r.uniform(lo, hi)*h; s += p(f'M{X:.0f} {y+h}V{y+h-q:.0f}l{l/2:.0f} {-h*.05:.0f}l{l/2:.0f} {h*.05:.0f}V{y+h}Z', c); X += l-2
    X = x+w*.30; s += p(f'M{X-w*.07:.0f} {y+h}V{y+h*.46:.0f}L{X:.0f} {y+h*.24:.0f}L{X+w*.07:.0f} {y+h*.46:.0f}V{y+h}Z', '#a8452b')+el(X, y+h*.55, w*.036, w*.036, CR)
    return clip(v, s)


def fenetre_b(x, y, w, h, t=0):
    s = p(carre(x-20, y-20, w+40, h+40), '#2b0d07')+ville(x, y, w, h, t)+tr(f'M{x+w/2} {y}V{y+h}M{x} {y+h*.30}H{x+w}M{x} {y+h*.66}H{x+w}', NO, 11)+tr(carre(x, y, w, h), NO, 14)+tr(carre(x-13, y-13, w+26, h+26), '#8c2616', 9)
    return s+p(carre(x-34, y+h+14, w+68, 20), OM)+p(carre(x-34, y+h+30, w+68, 10), NO)


def pendule(t, x=150, y=176):
    a = t*1.5; s = el(x+6, y+10, 84, 84, '#1a0b07')+el(x, y, 82, 82, NO)+el(x, y, 72, 72, '#8f8412')+el(x, y, 64, 64, CR)+p(f'M{x} {y-64}A64 64 0 0 1 {x+45} {y+45}Z', OM, op=.7)
    s += ''.join(tr(f'M{x+54*S(i*PI/6):.1f} {y-54*C(i*PI/6):.1f}L{x+(46 if i % 3 else 40)*S(i*PI/6):.1f} {y-(46 if i % 3 else 40)*C(i*PI/6):.1f}', NO, 5 if i % 3 == 0 else 3) for i in range(12))
    return s+tr(f'M{x} {y}L{x+28*S(a/60+4.7):.1f} {y-28*C(a/60+4.7):.1f}M{x} {y}L{x+46*S(a/8):.1f} {y-46*C(a/8):.1f}', NO, 6)+el(x, y, 6, 6, RO)


def fond_b(t, clair=0.):
    """Le mur : l'archive à gauche, la fenêtre et sa lumière à droite, l'échelle, les affiches de la maison."""
    s = fond('#5a160c')+''.join(p(carre(x, -10, 5, 900), '#42100a') for x in range(16, 1100, 46))
    s += p(carre(-20, -20, 700, 900), '#2b0d07')
    for i, y in enumerate((112, 262, 412, 562, 712, 862)): s += ''.join(dossiers(x0, x1, y, 128, 31*i+j, 1., clair) for j, (x0, x1) in enumerate(((-30, 208), (226, 436), (454, 664))))
    for x in (208, 436, 664): s += p(carre(x, -20, 18, 900), '#7d2214')+p(carre(x+12, -20, 7, 900), '#250b06')
    s += p(carre(76, 88, 150, 176), '#3f130d')+tr(carre(76, 88, 150, 176), '#8c2616', 8)+pendule(t)                       # la niche de la pendule
    # l'échelle de l'archive, appuyée
    s += ''.join(tr(f'M{a} 880L{b} -20', '#1c0a06', 20)+tr(f'M{a-3} 880L{b-3} -20', '#a5603a', 9) for a, b in ((478, 540), (588, 618)))+''.join(tr(f'M{mix(478, 540, q):.0f} {mix(880, -20, q):.0f}L{mix(588, 618, q):.0f} {mix(880, -20, q):.0f}', '#1c0a06', 15)+tr(f'M{mix(478, 540, q):.0f} {mix(877, -23, q):.0f}L{mix(588, 618, q):.0f} {mix(877, -23, q):.0f}', '#a5603a', 6) for q in np.arange(.07, 1, .115))
    s += fenetre_b(752, 70, 276, 500, t)
    s += p(carre(690, 636, 400, 12), '#8c2616')+p(carre(690, 648, 400, 240), '#48120a')+''.join(tr(carre(x, 672, 150, 200), '#33100a', 7) for x in (710, 880))
    # la lumière de la fenêtre, en biais sur l'archive
    s += p('M960 700L-20 -10H1100V700Z', '#e8835a', op=.17)            # la lampe du bureau, vers le haut
    return s+p('M752 70L752 570L-20 1010V420Z', '#f0a184', op=.11)+p('M752 236L752 400L-20 820V600Z', '#f0a184', op=.10)


def machine(x, y, k=1):
    """Une machine à écrire, de face, avec sa feuille."""
    s = p('M-70 -112H70V-238H-70Z', CR)+p('M34 -112H70V-238H34Z', OM)+''.join(p(carre(-54, -222+i*17, 104 if i % 3 else 62, 6), '#8d8069') for i in range(6))
    s += p('M-116 -104H116V-128H-116Z', '#3a281f')+el(-122, -116, 15, 19, NO)+el(122, -116, 15, 19, NO)+p('M-100 -108H100L118 -44H-118Z', NO)+p('M40 -108H100L118 -44H52Z', '#120b08')+p('M-52 -98H52L58 -72H-58Z', RM)+p('M-34 -91H34V-82H-34Z', OM)
    s += p('M-118 -44H118L140 0H-140Z', '#2f211a')+''.join(el(-100+i*25+(j-1)*4, -36+j*13, 9, 4.6, OM if (i*3+j) % 7 else RO) for j in range(3) for i in range(9))+p('M-146 0H146V10H-146Z', NO)
    return g(f'translate({x} {y}) scale({k})', s)


def pile(x, y, n, graine, l=170, k=1):
    """Des dossiers empilés, ficelés, de travers."""
    r = random.Random(graine); s = ''; Y = y
    for i in range(n):
        h = r.choice((16, 22, 28, 34))*k; dx = r.uniform(-15, 15)*k; w = l*r.uniform(.86, 1.06)*k; c = r.choice((RM, RF, OM, CR, '#c9b792', RO, '#74301c', OM)); Y -= h; clair = c in (OM, CR, '#c9b792')
        s += p(carre(x+dx-w/2, Y, w, h), c)+p(carre(x+dx+w*.22, Y, w*.28, h), teinte(c, NO, .22))+p(carre(x+dx-w/2, Y+h-3.5*k, w, 4*k), NO, op=.45)
        if clair: s += ''.join(tr(f'M{x+dx-w/2+5:.0f} {Y+q:.0f}H{x+dx+w/2-5:.0f}', '#a08c68', 1.8*k) for q in np.arange(5*k, h-3, 5.5*k))
        elif h > 20*k: s += p(carre(x+dx-w*.12, Y+h*.24, w*.26, h*.46), OM)
        if i % 3 == 1: s += p(carre(x+dx-w*.33, Y, 5*k, h), RO if clair else OM)
    return s, Y


def lampe_b(x=960, y=872):
    s = el(x+4, y+2, 84, 9, '#0e0906')+p(f'M{x-62} {y}C{x-62} {y-42} {x+62} {y-42} {x+62} {y}Z', '#8f8412')+p(f'M{x+8} {y-31}C{x+44} {y-28} {x+62} {y-18} {x+62} {y}H{x+20}Z', '#5c560f')+tr(f'M{x} {y-30}V{y-218}', '#8f8412', 13)+tr(f'M{x+3} {y-30}V{y-218}', '#5c560f', 5)
    s += p(f'M{x-94} {y-196}C{x-88} {y-306} {x+88} {y-306} {x+94} {y-196}Z', CR)+p(f'M{x+14} {y-278}C{x+62} {y-268} {x+90} {y-240} {x+94} {y-196}H{x+26}Z', OM)+p(f'M{x-94} {y-200}H{x+94}V{y-190}H{x-94}Z', '#b8a277')
    return s+tr(f'M{x+40} {y-190}V{y-142}', JF, 4)+el(x+40, y-138, 6, 6, JA)


def devant_b(t, sec=0, sans=()):
    """Le grand bureau : le plateau veiné, ses tiroirs à poignée, et tout ce qui traîne dessus. sec : le plancher tremble."""
    s = p('M-10 872H1100V1500H-10Z', NO)+p('M-10 866H1100V902H-10Z', '#a5603a')+p('M-10 866H1100V873H-10Z', '#d99668')+p('M620 873H1100V902H760Z', '#8a4a2a')+p('M-10 902H1100V914H-10Z', '#0e0906')
    r = random.Random(5); s += ''.join(tr(f'M{x} {884+r.choice((0, 7))}h{r.randint(40, 130)}', '#7a3f22', 2.5) for x in range(0, 1080, 96))
    for x in (40, 390, 740):
        for y, h in ((948, 170), (1148, 260)):
            s += p(carre(x, y, 300, h), '#2c1f18')+p(carre(x+220, y, 80, h), '#241812')+tr(carre(x, y, 300, h), '#4f3d2e', 6)+tr(carre(x+18, y+18, 264, h-36), '#3a2a20', 4)+p(carre(x+94, y+34, 112, 44), CR if (x+y) % 3 else OM)+tr(carre(x+94, y+34, 112, 44), '#8f8412', 5)+''.join(p(carre(x+106, y+46+q*12, 88-q*30, 5), '#8d8069') for q in range(2))
            s += p(f'M{x+112} {y+96}Q{x+150} {y+128} {x+188} {y+96}L{x+182} {y+92}Q{x+150} {y+114} {x+118} {y+92}Z', '#c2b417')
    if 'pile' not in sans: s += g(f'translate(0 {-sec:.1f})', pile(88, 868, 7, 4, 176)[0])
    if 'encrier' not in sans: s += g(f'translate(0 {-sec*.6:.1f})', p('M770 868V836H824V868Z', NO)+p('M780 836V824H814V836Z', '#8f8412')+tr('M806 826L842 742', CR, 6)+p('M842 742C856 712 858 690 852 668C832 690 826 716 836 744Z', CR)+p('M852 668C848 696 844 720 838 744L842 742C856 712 858 690 852 668Z', OM))
    if 'lampe' not in sans: s += g(f'translate(960 868) rotate({sec*.25:.2f}) translate(-960 -872)', lampe_b())
    return s
