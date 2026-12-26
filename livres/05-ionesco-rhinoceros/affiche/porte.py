"""Livre 05, plan 24 : la porte de Jean, vue du palier. Bérenger vient de la refermer ; il recule ; la corne la perce.
Une porte en bois : panneaux moulurés, fil du bois, gonds à droite, poignée à gauche, plaque au nom de Jean."""
from commun import *
from affiche import _f
import pilotes as L0

COUP, RECULE = 49.94, 50.30                                           # la corne perce ; puis la bête se retire et on voit la ville par le trou
BOIS, BOIS_O, BOIS_N = '#e0a274', '#a85f3a', '#6b2f1b'                # le bois nu, là où il est cassé
VERT, VERTO = '#7b7f1c', '#5c560f'                                    # la peau et la corne de Jean, comme au 23
CXP, CYP = 540, 560


def veine(x, y, l, vert, r, c):
    """Un fil du bois : long, à peine courbe, effilé."""
    w = r.uniform(1.6, 3.6); b = r.uniform(-7, 7)
    return p(f'M{x} {y}Q{x+b+w:.1f} {y+l/2:.0f} {x} {y+l:.0f}Q{x+b-w:.1f} {y+l/2:.0f} {x} {y}Z' if vert else f'M{x} {y}Q{x+l/2:.0f} {y+b+w:.1f} {x+l:.0f} {y}Q{x+l/2:.0f} {y+b-w:.1f} {x} {y}Z', c)


def panneau(x, y, w, h, r):
    """Un panneau mouluré : la gorge, le biseau éclairé du haut à gauche, le champ et ses veines."""
    s = p(carre(x-9, y-9, w+18, h+18), '#7a1f12')+p(carre(x, y, w, h), '#4f140b'); B = [(x, y), (x+w, y), (x+w, y+h), (x, y+h)]
    def biseau(e0, e1, cs):
        a = [(x+e0, y+e0), (x+w-e0, y+e0), (x+w-e0, y+h-e0), (x+e0, y+h-e0)]; b = [(x+e1, y+e1), (x+w-e1, y+e1), (x+w-e1, y+h-e1), (x+e1, y+h-e1)]; return ''.join(p(poly([a[i], a[(i+1) % 4], b[(i+1) % 4], b[i]]), cs[i]) for i in range(4))
    s += biseau(0, 14, ('#d9573a', '#7a1f12', '#5a160c', '#c5432a'))+biseau(20, 52, ('#8f2415', '#cf4a2c', '#e0694a', '#9c2a19'))+p(carre(x+52, y+52, w-104, h-104), '#b2301d')
    v = carre(x+52, y+52, w-104, h-104); t_ = ''.join(veine(x+58+r.random()*(w-116), y+40+r.random()*(h-60), r.uniform(120, 420), 1, r, r.choice(('#9c2a19', '#a52c1a', '#c23a23'))) for _ in range(int(w*h/5200)))
    nx, ny = x+w*r.uniform(.3, .7), y+h*r.uniform(.35, .65); t_ += ''.join(tr(f'M{nx-a*.8:.0f} {ny-a*4:.0f}C{nx-a*1.9:.0f} {ny-a:.0f} {nx-a*1.9:.0f} {ny+a:.0f} {nx-a*.8:.0f} {ny+a*4:.0f}M{nx+a*.8:.0f} {ny-a*4:.0f}C{nx+a*1.9:.0f} {ny-a:.0f} {nx+a*1.9:.0f} {ny+a:.0f} {nx+a*.8:.0f} {ny+a*4:.0f}', '#9c2a19', 2.6) for a in (9, 16, 25))+el(nx, ny, 7, 11, '#7a1f12')
    return s+clip(v, t_)


@lru_cache(None)
def face_porte():
    """La porte entière, sans sa plaque (elle bouge)."""
    r = random.Random(21); s = p(carre(-60, -160, 1200, 1700), RO)
    for x0, x1 in ((-60, 112), (482, 598), (968, 1140)): s += ''.join(veine(r.uniform(x0+8, x1-8), r.uniform(-160, 1200), r.uniform(160, 480), 1, r, r.choice(('#a52c1a', '#9c2a19', '#cb4128'))) for _ in range(int((x1-x0)*.22)))
    for y0, y1 in ((206, 296), (826, 926)): s += p(carre(-60, y0, 1200, y1-y0), '#bd3520')+''.join(veine(r.uniform(-60, 900), r.uniform(y0+6, y1-6), r.uniform(120, 360), 0, r, r.choice(('#a52c1a', '#9c2a19', '#cf4a2c'))) for _ in range(24))+p(carre(-60, y0-2, 1200, 4), '#8f2415')+p(carre(-60, y1-2, 1200, 4), '#8f2415')
    for x in (112, 598):
        for y, h in ((-190, 390), (302, 518), (932, 560)): s += panneau(x, y, 370, h, r)
    # la lumière du palier, en biais, et les gonds
    s += p('M-60 -160H470L-60 1010Z', '#ff9a72', op=.10)
    for y in (120, 1130): s += p(carre(1040, y, 60, 150), NO)+p(carre(1046, y+6, 26, 138), '#8f8412')+p(carre(1046, y+6, 9, 138), JO)+''.join(el(1059, y+25+i*50, 6, 6, '#3d3808') for i in range(3))
    # la poignée, à gauche, et la serrure : derrière, c'est jaune
    s += p('M24 478Q56 460 88 478V742Q56 760 24 742Z', '#3d3808')+p('M30 484Q56 468 82 484V736Q56 752 30 736Z', '#8f8412')+p('M30 484Q44 472 52 472V746Q40 744 30 736Z', JO)+el(56, 684, 11, 11, NO)+p('M51 684H61L66 718H46Z', NO)+el(56, 684, 6, 6, JA)
    s += p('M40 588H190', 'none')+p('M44 560H74V612H44Z', '#3d3808')+p('M52 566C96 560 142 564 196 572C210 576 210 598 196 600C140 604 96 606 52 604Z', '#3d3808')+p('M56 570C96 565 142 569 194 577C202 580 202 592 194 594C140 597 96 600 56 598Z', JO)+p('M60 573C100 569 142 573 190 580C140 581 100 580 60 584Z', '#f3ec7a')
    return s


def plaque(t):
    """La plaque de cuivre : JEAN. Au coup, une vis lâche : elle pend."""
    u = t-COUP; a = 0 if u < 0 else 62*(1-math.exp(-5*u)*C(13*u)); w = p('M-126 -34H126V34H-126Z', '#3d3808')+p('M-120 -28H120V28H-120Z', '#c2b417')+p('M-120 -28H120L70 28H-120Z', '#d8cf3a')
    w += f'<text x="0" y="17" text-anchor="middle" font-family="Liberation Serif, Georgia, serif" font-weight="bold" font-size="48" letter-spacing="12" fill="#3d3808">JEAN</text>'+''.join(el(x, 0, 6, 6, '#3d3808')+tr(f'M{x-4} 0h8', JO, 2) for x in (-108, 108))
    return g(f'translate(432 251) rotate({a:.2f})', g('translate(116 8)', p('M-126 -34H126V34H-126Z', NO, op=.35))+g('translate(108 0)', w))


# ------------------------------------------------------------ le trou : le bois casse dans son fil, en longues échardes
TROU = [(-196, 40), (-168, -34), (-186, -96), (-142, -92), (-146, -214), (-104, -128), (-84, -292), (-46, -164), (-22, -232), (6, -176), (34, -356), (62, -178), (92, -246), (112, -140), (150, -190), (148, -84), (206, -60), (176, 6), (212, 84), (160, 92), (168, 196), (116, 122), (92, 262), (54, 140), (22, 214), (-8, 150), (-48, 306), (-70, 142), (-112, 206), (-122, 108), (-190, 132), (-160, 70)]
def ouvre(t):
    """La taille du trou : la corne l'ouvre d'un coup, puis la bête l'arrache en se retirant."""
    return mix(.34, 1.0, sort(COUP, COUP+.10, t))+.34*rampe(RECULE, RECULE+.24, t)


def trou(t, z=1): k = ouvre(t)*z; return [(CXP+x*k, CYP+y*k) for x, y in TROU]
def zoom_porte(t): return 1+.07*max(0, t-49.5)


def corne_jean():
    """La corne, courbe et striée. Origine au milieu de la base, 520 de haut."""
    d = 'M-124 96C-136 -40 -120 -250 48 -430C22 -310 70 -130 126 96Q0 146 -124 96Z'
    return p('M-150 84C-146 40 -130 30 -118 40Q0 90 118 40C132 32 148 44 150 84C152 126 96 158 0 166C-96 158 -152 126 -150 84Z', '#33300a')+p('M-136 88C-134 58 -124 50 -114 56Q0 104 114 56C126 50 136 60 136 88C136 120 90 146 0 152C-90 146 -136 120 -136 88Z', VERTO)+p(d, JA)+clip(d, p('M48 -434C-8 -260 40 -60 34 170H160V-420Z', JO)+''.join(p(q_, '#8f8412') for q_ in ('M-66 60C-84 -40 -70 -170 -10 -290C-56 -160 -66 -40 -66 60Z', 'M66 124C52 0 34 -120 36 -240C48 -120 68 0 78 124Z', 'M104 110C90 20 72 -70 60 -150C82 -70 104 20 114 110Z'))
        +''.join(p(f'M-140 {y}Q-60 {y+34} -10 {y+30}Q-60 {y+44} -140 {y+14}ZM140 {y-4}Q80 {y+26} 20 {y+30}Q80 {y+38} 140 {y+12}Z', '#8f8412') for y in (66, 24))+p('M48 -434C-20 -350 -60 -270 -78 -190C-40 -270 0 -330 44 -390Z', '#f6f08a'))


def peau(t, k):
    """Ce qu'il y a derrière : le front vert de Jean, ses plis, et un œil jaune qui cherche."""
    cl = 1-.9*S(PI*_f(50.14, 50.24, t)); ox = 7*S(9*t)
    s = p('M-420 440V-120C-300 -640 300 -640 420 -120V440Z', VERT)+clip('M-420 440V-120C-300 -640 300 -640 420 -120V440Z', p('M60 -560C120 -200 150 60 120 440H420V-560Z', VERTO))+p('M-300 -200C-230 -120 -190 -20 -190 80C-240 0 -290 -90 -300 -200ZM-120 200C-60 260 60 260 130 196C70 300 -70 300 -120 200ZM96 -190C140 -170 200 -170 250 -210C210 -130 130 -130 96 -190Z', '#33300a')
    for sg in (-1, 1): s += g(f'translate({sg*158} -8) scale({sg} 1)', p(f'M-46 8C-20 {-34*cl:.0f} 26 {-34*cl:.0f} 50 2C22 {34*cl:.0f} -18 {32*cl:.0f} -46 8Z', NO)+(p(f'M-36 6C-14 {-24*cl:.0f} 20 {-24*cl:.0f} 40 2C18 {24*cl:.0f} -12 {24*cl:.0f} -36 6Z', JA)+el(ox*sg, 2, 9, 17*cl, NO) if cl > .25 else '')+p('M-56 -22C-20 -62 40 -58 66 -20C34 -42 -14 -44 -56 -22Z', '#33300a'))
    return s


def fissures(t):
    """Le bois se fend de haut en bas, dans son fil."""
    u = t-COUP; s = ''
    if u <= 0: return s
    r = random.Random(6); k = 1-math.exp(-16*u)
    for x, sg, L in ((-84, -1, 430), (34, -1, 520), (150, -1, 260), (-48, 1, 470), (92, 1, 400), (-186, -1, 210), (168, 1, 250)):
        n = 9; P_ = [(CXP+x*ouvre(t)+r.uniform(-9, 9)*(j > 0), CYP+sg*(150+L*k*j/n)) for j in range(n+1)]; w = lambda j: 8*(1-j/n)+.6
        d = [(a-w(j), b) for j, (a, b) in enumerate(P_)]+[(a+w(j), b) for j, (a, b) in list(enumerate(P_))[::-1]]; s += p(poly([(a+5, b) for a, b in d]), BOIS_O)+p(poly(d), '#2a0d08')
    return s


def temoin(t, z):
    """Bérenger, de dos, l'écharpe rouge : il recule de la porte qu'il vient de claquer, et sursaute au coup."""
    m = rampe(49.30, 49.66, t); u = t-COUP; saut_ = 34*S(PI*_f(COUP+.02, COUP+.26, t)); f = _f(50.16, 50.62, t)**1.6
    if m <= 0 or f >= 1: return ''
    tr_ = 2.5*S(38*t)*rampe(49.6, 49.75, t); X, Y = 262-26*rampe(COUP, COUP+.2, t)-260*f+tr_, 1500+330*(1-m)-saut_+700*f; k = 2.05*(1+.06*m+.05*rampe(COUP, COUP+.2, t)+.5*f)
    b = L0.dos(t, '', 1.2, NO)+L0.accessoire('epi', 0)+p('M-40 -104Q0 -86 40 -104L46 -78Q0 -54 -46 -78Z', EC)+p(f'M14 -84L40 -88L{56+4*S(5*t):.0f} 24L24 30Z', EO)+tr('M-42 -92Q0 -72 42 -92', EO, 4)
    return g(f'translate({X:.1f} {Y:.1f}) rotate({-3-5*rampe(COUP, COUP+.16, t):.1f}) scale({k:.3f})', b)


def ombre_portee(t):
    """Son ombre sur la porte : elle rapetisse quand il s'éloigne du bois."""
    m = rampe(49.40, 49.72, t); 
    return g(f'translate({420-30*rampe(COUP, COUP+.2, t):.1f} {1560+420*(1-m):.1f}) scale({3.5-.15*m:.3f})', (L0.dos(t, '', 1.2, '#7a1f12')+L0.accessoire('epi', 0).replace(NO, '#7a1f12'))) if m > 0 else ''


def scene(t, z=1, dehors=''):
    """Tout le plan. z : la caméra entre dans le trou ; dehors : ce qu'on voit au travers, déjà dans le repère de l'image."""
    from lot3 import eclat_bois
    u = t-COUP; h = amorti(u, 26, 8, 44)+(4*S(60*t)*rampe(49.62, 49.9, t) if u < 0 else 0); Z = zoom_porte(t)*z; G = lambda s: g(f'translate({h:.1f} {h*.6:.1f}) translate({CXP} {CYP}) scale({Z:.4f}) translate({-CXP} {-CYP})', s)
    s = face_porte()+ombre_portee(t)
    if u <= 0: return G(s+plaque(t))+temoin(t, 1)
    O = trou(t); r = random.Random(4); bord_ = [(CXP+(x-CXP)*1.0+r.uniform(-1, 1)*13+(16 if x > CXP else -16), CYP+(y-CYP)*(1.10+r.uniform(-.03, .05))) for x, y in O]
    s += fissures(t)+plaque(t)+p(poly([(x+9, y+12) for x, y in bord_]), '#5a160c')+p(poly(bord_), BOIS)+clip(poly(bord_), ''.join(tr(f'M{x+r.uniform(-8, 8):.0f} {y-60:.0f}V{y+60:.0f}', BOIS_O, 4) for x, y in O))+p(poly([(x+(5 if x < CXP else -5), y+(10 if y < CYP else -4)) for x, y in [(a*.0+a, b) for a, b in O]]), BOIS_N)+p(poly(O), '#1a0906')
    s = G(s); E = [(CXP+(x-CXP)*Z+h, CYP+(y-CYP)*Z+h*.6) for x, y in O]
    if dehors: s += clip(poly(E), dehors)
    rec = _f(RECULE, RECULE+.26, t)**1.5
    if rec < 1:                                                       # la bête : la peau dans le trou, la corne qui en sort
        k = mix(.5, 1, sort(COUP, COUP+.10, t)); T_ = f'translate({CXP+8*S(23*t)*(1-rec):.1f} {CYP+40+900*rec:.1f}) scale({1-.25*rec:.3f})'; dedans = clip(poly(O), g(T_, peau(t, k)))
        co = g(f'translate({CXP+4} {CYP+6+900*rec:.0f}) scale({(.30+.80*(k-.5)*2)*(1-.3*rec):.3f}) rotate({5*S(12*t):.1f})', corne_jean()); s += G(dedans+clip(poly(O)+(carre(-100, -300, 1300, 860) if rec < .36 else ''), co))
    for i in range(16):                                               # les éclats : le bois rouge et le bois nu
        a = i*2*PI/16+.3; q_ = 170+1650*u*(.7+.05*(i*7 % 13)); s += eclat_bois(CXP+q_*C(a), CYP+q_*S(a)+1100*u*u, (.45, .8, 1.15)[i % 3], i+7*u, 2*i+9*u, i*1.05+6*u, (RO, BOIS, RM)[i % 3], i) if u < .75 else ''
    return s+temoin(t, z)
