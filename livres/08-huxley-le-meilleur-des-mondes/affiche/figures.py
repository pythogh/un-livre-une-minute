"""Livre 8 · personnages et objets en volume. Chacun n'a qu'un modèle dans tout l'épisode."""
import functools
from relief import *
S, Co = math.sin, math.cos
def _sym(L): return L+[((-a[0], *a[1:]), (-b[0], *b[1:]), *r) for a, b, *r in L]
def deux_os(a, b, l1, l2, pli):
    """Articulation : coude ou genou entre a et b, plié vers la direction pli."""
    a, b, pli = (np.asarray(x, float) for x in (a, b, pli)); d = b-a; D = min(np.linalg.norm(d), (l1+l2)*.999); u = d/(np.linalg.norm(d)+1e-9); x = (l1*l1-l2*l2+D*D)/(2*D); h = math.sqrt(max(0, l1*l1-x*x)); n = pli-u*(pli@u); n /= np.linalg.norm(n)+1e-9; return a+u*x+n*h, a+u*D


# ------------------------------------------------------------ John : 1,76 m, mince, chemise claire trop large, cheveux en bataille. Regarde vers +z ; on le voit de dos
def _john(hanches, buste, tete, mains, pieds, pas=.013, genou=(0, 0, 1), coude=(0, -.3, -1), incl=(0, 0, 0)):
    """hanches, buste (base du cou), tete : centres ; mains, pieds : (gauche, droite)."""
    h, c, t = (np.array(x, float) for x in (hanches, buste, tete)); ax = c-h; L = []; lat = np.array([1., 0, 0]); ch = []; pant = []; peau = []
    for i, sg in enumerate((-1, 1)):
        ep = c+lat*.165*sg-ax/np.linalg.norm(ax)*.075; ha = h+lat*.085*sg
        cd, m = deux_os(ep, mains[i], .29, .27, np.array(coude)+lat*.5*sg); ch += [(c-ax*.10, ep, .070, .068), (ep, cd, .066, .056), (cd, cd+(m-cd)*.86, .056, .047)]; peau += [(cd+(m-cd)*.84, m, .029, .032), (m, m+(m-cd)*.22, .035, .022)]
        g_, p_ = deux_os(ha, np.array(pieds[i], float)+(0, .08, 0), .43, .42, np.array(genou)+lat*.10*sg); pant += [(ha, g_, .088, .064), (g_, p_, .064, .047)]; av = np.array(genou, float)*(1, 0, 1); av = av/(np.linalg.norm(av)+1e-9); peau += [(p_, p_+(0, -.045, 0), .037, .040), (p_+(0, -.05, 0)-av*.03, p_+(0, -.055, 0)+av*.13, .040, .028)]
    ch += [(h+ax*.02, h+ax*.45, .128, .118), (h+ax*.42, c-ax*.16, .120, .138), (h+ax*.80+lat*.07, h+ax*.80-lat*.07, .105, .105), (h-ax*.34+lat*.035, h+ax*.20+lat*.02, .150, .128), (h-ax*.34-lat*.035, h+ax*.20-lat*.02, .150, .128)]; pant += [(h-lat*.05, h+lat*.05, .112, .112)]
    d = t-c; peau += [(c-ax*.05, t-d*.25, .054, .048)]; tt = [(t+(0, .012, -.012), t+(0, -.035, .030), .092, .074)]; o = np.array(incl, float)
    ch_ = [(t+(0, .045, -.030), t+(0, .02, -.055), .094, .086)]
    for x, y, z, u, v, w_, r in ((.0, .09, -.02, .030, .178, .005, .058), (-.02, .09, -.02, -.055, .148, .02, .050), (.03, .08, -.03, .098, .125, -.02, .044), (-.05, .05, -.03, -.108, .070, -.02, .044), (-.05, .02, -.06, -.090, -.045, -.085, .046), (.04, .02, -.07, .085, -.050, -.095, .046), (.0, .0, -.08, .015, -.085, -.105, .050), (.02, .09, .03, .050, .140, .080, .044), (.05, .04, -.05, .116, .040, -.075, .038)): ch_.append((t+(x, y, z), t+(u, v, w_), r, r*.42))
    return [(modele(ch, pas, .024, coupe=(h-ax*.17, ax)), 'creme'), (modele(pant, pas, .022), 'noir'), (modele(peau, pas*.8, .012), 'peau'), (modele(tt, pas*.8, .015), 'peau'), (modele(ch_, pas*.72, .014), 'cheveu')]
@functools.lru_cache(8)
def john(p='debout'):
    if p == 'debout': return _john((0, .92, 0), (0, 1.45, -.01), (.0, 1.63, .02), ((-.27, .84, .04), (.27, .84, .04)), ((-.11, 0, 0), (.11, 0, .02)))
    if p == 'fier': return _john((0, .92, 0), (0, 1.46, -.02), (0, 1.655, -.01), ((-.33, .86, -.05), (.33, .86, -.05)), ((-.17, 0, -.03), (.17, 0, .05)))
    if p == 'genoux': return _john((0, .40, -.28), (0, .84, .05), (.02, .86, .27), ((-.20, .74, .40), (.22, .74, .40)), ((-.13, .02, -.52), (.13, .02, -.50)), genou=(0, -1, .55), coude=(0, -1, 0))
    if p == 'fenetre': return _john((0, .92, 0), (0, 1.38, .17), (0, 1.53, .30), ((-.15, 1.16, .62), (.15, 1.13, .64)), ((-.12, 0, 0), (.12, 0, 0)), coude=(0, -1, -.4))
@functools.lru_cache(4)
def enfant(p='assis'):
    """John enfant, assis contre sa mère, de dos."""
    ch = _sym([((.10, .40, 0), (.17, .24, .10), .046, .040), ((.17, .24, .10), (.08, .20, .22), .038, .030)])+[((0, .08, 0), (0, .30, .0), .115, .105), ((.06, .40, 0), (-.06, .40, 0), .066, .066)]; b = [((.09, .07, .02), (.20, .10, .26), .066, .050), ((.20, .10, .26), (.0, .05, .34), .046, .036), ((-.09, .07, .02), (-.20, .10, .26), .066, .050), ((-.20, .10, .26), (.0, .05, .30), .046, .036)]; t = (-.055, .585, .02)
    c = [((t[0], t[1]+.03, -.012), (t[0], t[1]+.0, -.035), .092, .082)]+[((t[0]+x, t[1]+y, z), (t[0]+u, t[1]+v, w_), .042, .018) for x, y, z, u, v, w_ in ((-.02, .08, -.01, .07, .135, .0), (.03, .07, -.03, .115, .09, -.02), (-.04, .06, -.02, -.08, .10, .01), (.03, .0, -.06, .075, -.05, -.08), (-.04, .0, -.06, -.08, -.045, -.08), (0, -.01, -.07, .01, -.075, -.095))]
    return [(modele(ch, .011, .02), 'creme'), (modele(b, .012, .02), 'noir'), (modele([((0, .43, 0), (t[0], t[1]-.05, .01), .040, .038), (t, (t[0], t[1]-.03, .02), .084, .066)], .010, .012), 'peau'), (modele(c, .010, .012), 'cheveu')]
@functools.lru_cache(4)
def mere():
    """Sa mère : fine, assise, un châle, une longue natte. Elle penche la tête vers lui, un bras autour de ses épaules (il est à droite)."""
    t = (.075, .84, .035); ch = [((0, .10, 0), (0, .32, -.01), .135, .108), ((0, .32, -.01), (.015, .55, 0), .100, .100), ((.13, .60, 0), (-.12, .60, 0), .060, .060), ((-.13, .59, 0), (-.215, .36, .08), .052, .043), ((-.215, .36, .08), (-.09, .28, .26), .042, .032), ((.14, .59, 0), (.31, .45, -.055), .052, .045), ((.31, .45, -.055), (.47, .40, -.07), .044, .034)]
    j = [((-.08, .08, .02), (-.34, .11, .22), .098, .072), ((-.34, .11, .22), (-.02, .06, .40), .068, .05), ((.08, .08, .02), (.32, .10, .24), .098, .072), ((.32, .10, .24), (.02, .06, .36), .068, .05), ((-.1, .07, -.02), (.1, .07, -.02), .12, .12)]
    na = [(t[0], t[1]+.02, -.07), (t[0]-.02, t[1]-.07, -.115), (.03, .66, -.135), (.015, .54, -.145), (.02, .43, -.15), (.03, .34, -.155)]
    c = [((t[0], t[1]+.035, -.008), (t[0], t[1]+.0, -.038), .094, .086)]+[(a, b, .040-.003*i, .036-.0035*i) for i, (a, b) in enumerate(zip(na, na[1:]))]
    return [(modele(ch, .012, .020), 'laine'), (modele(j, .013, .022), 'vertf'), (modele([((.01, .62, 0), (t[0], t[1]-.06, .015), .040, .037), (t, (t[0], t[1]-.035, .025), .084, .066), ((.47, .40, -.07), (.53, .385, -.065), .030, .022)], .010, .012), 'peau'), (modele(c, .010, .009), 'cheveu')]


# ------------------------------------------------------------ les habitants : lisses, tous pareils
@functools.lru_cache(2)
def habitant(n=0):
    """n=1 : version légère, pour les foules. Sans la tête : voir tete_h."""
    pa = .030 if n else .015; ch = [((0, .80, 0), (0, 1.12, 0), .155, .135), ((0, 1.12, 0), (0, 1.30, 0), .135, .150), ((.13, 1.36, 0), (-.13, 1.36, 0), .075, .075), ((0, .52, 0), (0, .85, 0), .165, .158)]+_sym([((.17, 1.36, 0), (.235, 1.08, .0), .066, .054), ((.235, 1.08, 0), (.225, .86, .05), .053, .043)])
    return [(modele(ch, pa, .022), 'tunique'), (modele(_sym([((.085, .55, 0), (.085, .10, 0), .078, .058), ((.085, .05, -.02), (.085, .045, .11), .052, .042)]), pa, .02), 'bas'), (tour([(.062, 1.395), (.088, 1.40), (.092, 1.43), (.078, 1.455), (.060, 1.46)], 14 if n else 24), 'col')]
@functools.lru_cache(2)
def tete_h(n=0):
    """Tête et casque de cheveux ; origine à la base du cou, tournée vers +z."""
    pa = .022 if n else .0105; m = [((0, .0, 0), (0, .10, .005), .050, .047), ((0, .205, .01), (0, .15, .028), .094, .072), ((0, .165, .105), (0, .145, .118), .016, .017)]; c = [((0, .235, -.012), (0, .175, -.035), .104, .100), ((.075, .20, -.01), (.082, .125, -.005), .045, .036), ((-.075, .20, -.01), (-.082, .125, -.005), .045, .036), ((.05, .115, -.055), (-.05, .115, -.055), .052, .052)]
    return [(modele(m, pa, .012), 'peau'), (modele(c, pa, .018), 'cheveu')]
TON = [dict(tunique='vert', bas='vertf', col='creme'), dict(tunique='ciel', bas='bleu', col='creme'), dict(tunique='bleu', bas='bleuf', col='creme')]
def pose_habitant(sc, x, z, ry=0, tourne=0, penche=0, k=1., ton=0, n=0, y=0., ombre=False):
    M = pose(x, y, z, ry, k=k); sc.met(habitant(n), TON[ton], M, ombre); sc.met(tete_h(n), {}, M@pose(0, 1.43, 0, tourne, rx=max(0, penche) if False else 0, rz=penche), ombre)


# ------------------------------------------------------------ les bébés : à quatre pattes, vers +z ; appuis qui ne glissent pas
CYCLE, FOULEE = .92, .26                                         # secondes, mètres par cycle
def bebe(t, recul=0., bouge=1.):
    """t : temps de marche. Rend le maillage dans le repère du corps, qui avance à FOULEE/CYCLE. recul : 0 à 1, il se rassied, effrayé."""
    ph = t/CYCLE; av = bouge
    def appui(d, x, z0, haut):
        u = (ph+d) % 1; z = z0+FOULEE*(.5-u/.62)*.62 if u < .62 else z0+FOULEE*.62*(-.5+(u-.62)/.38); y = 0 if u < .62 else haut*S(math.pi*(u-.62)/.38); return np.array([x, y, z])
    bal = .014*S(2*math.pi*ph); mg, md, gg, gd = appui(0, -.105, .245, .055), appui(.5, .105, .245, .055), appui(.5, -.085, -.09, .025), appui(0, .085, -.09, .025); r = recul
    ha = np.array([bal, .225-.075*r, -.10-.02*r]); ep = np.array([-bal*.6, .275+.10*r, .19-.10*r]); tt = np.array([-bal*.4, .385+.12*r, .315-.16*r]); L = [(ha, ha+(0, 0, .02), .118, .115), (ha+(0, .0, .05), ep, .108, .088), (ep+(-.05, 0, 0), ep+(.05, 0, 0), .068, .068)]; P_ = []
    for sg, m in ((-1, mg), (1, md)): m = m*(1-r)+np.array([.17*sg, .30, .26])*r; e = ep+(sg*.085, -.01, 0); c, p_ = deux_os(e, m+(0, .035, 0), .135, .135, (sg*.8, 0, -.6)); L += [(e, c, .050, .043), (c, p_+(c-p_)*.2, .042, .036)]; P_ += [(p_+(c-p_)*.2, p_, .031, .033), (p_, p_+(0, -.012, .035), .032, .022)]
    for sg, g_ in ((-1, gg), (1, gd)): g_ = g_*(1-r)+np.array([.12*sg, .0, .10])*r; h = ha+(sg*.06, -.02, 0); gn = g_+(0, .055, 0); L += [(h, gn, .078, .054)]; pi_ = gn+np.array([sg*.012, -.018, -.17]); L += [(gn, gn+(pi_-gn)*.75, .052, .040)]; P_ += [(gn+(pi_-gn)*.72, pi_, .033, .033), (pi_, pi_+(0, .012, -.052), .034, .026)]
    T_ = [(tt+(0, .012, -.01), tt+(0, -.03, .035), .105, .082), (ep+(0, .02, .03), tt+(0, -.04, -.03), .050, .050), (tt+(-.102, -.015, 0), tt+(-.112, -.01, -.005), .024, .020), (tt+(.102, -.015, 0), tt+(.112, -.01, -.005), .024, .020)]
    CH = [(tt+(0, .055, -.022), tt+(0, .03, -.045), .088, .082), (tt+(.0, .115, -.01), tt+(.014, .150, .0), .013, .009), (tt+(.014, .150, 0), tt+(-.010, .158, .014), .009, .006)]
    return [(modele(L, .0135, .018), 'bleu'), (modele(P_, .011, .010), 'peau'), (modele(T_, .0115, .012), 'peau'), (modele(CH, .0105, .010), 'cheveu')]


# ------------------------------------------------------------ rose, livre, comprimé, haut-parleur
def _petale(r, h, ouv, larg, a0, enroule, n=16, seed=0):
    """Un pétale : bande courbe autour de la tige, bord roulé vers l'extérieur."""
    u, v = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, n+4), indexing='ij'); q = np.random.default_rng(seed); w = larg*(np.sin(np.pi*np.clip(u*.86+.10, 0, 1))**.55); a = a0+v*w; o = .05*np.sin(3*v+seed)*u**3
    R = r*(.30+.75*np.sin(np.pi/2*np.clip(u*1.05, 0, 1)))+ouv*u**2.6*r+.055*r*(1-np.abs(v)**2)*0; Y = h*(u-.10*v**2*u)-enroule*h*np.clip(u-.72, 0, 1)**2*7+o*h; P = np.stack([R*np.cos(a), Y, R*np.sin(a)], -1); V, N, T = grille(P); return V, N, T
@functools.lru_cache(4)
def fleur(perdus=0):
    """La rose ouverte, 32 cm de large ; perdus : pétales extérieurs tombés."""
    L = []; k = 0
    for ring, (n, r, h, ou, la, en) in enumerate(((3, .030, .175, .0, 1.30, .0), (3, .050, .185, .03, 1.20, .02), (4, .076, .182, .10, 1.05, .06), (5, .104, .170, .22, .92, .16), (5, .128, .150, .42, .86, .30))):
        for i in range(n):
            k += 1
            if ring >= 4 and i < perdus: continue
            L.append((_petale(r, h, ou, la, 2*math.pi*(i+.5*(ring % 2)+.13*ring)/n, en, seed=k), 'creme'))
    L.append((tour([(.001, -.05), (.030, -.045), (.045, -.01), (.040, .02), (.02, .05)], 18), 'vertf'))
    for i in range(5): a = i*1.257; P = np.stack([np.stack([(.03+.10*u)*np.cos(a+v*.42*(1-u)), -.01-.055*u**1.5+0*v, (.03+.10*u)*np.sin(a+v*.42*(1-u))], -1) for u in np.linspace(0, 1, 7) for v in [np.linspace(-1, 1, 5)]]); L.append((grille(P), 'vert'))
    return L
def feuille_v(l=.22): u, v = np.meshgrid(np.linspace(0, 1, 14), np.linspace(-1, 1, 9), indexing='ij'); w = .30*np.sin(np.pi*u**.8)*l; return grille(np.stack([l*u, .10*l*np.sin(np.pi*u)+.35*np.abs(v)*w, v*w], -1))
def rose(sc, x, z, haut=.62, k=1., t=0., i=0, perdus=0, y=0., penche=0., ombre=True):
    b = .012*S(t*1.7+i*2); hx = b+penche; P = [(x+hx*k*(q**2), y+haut*k*q, z+.03*k*S(q*3+i)) for q in np.linspace(0, 1, 14)]; sc.met(tuyau(P, .010*k), 'vertf', None, ombre)
    for q, ry in ((.36, 30+70*i), (.58, 200+70*i)): j = P[int(q*13)]; sc.met(feuille_v(), 'vert', pose(*j, ry, rz=24, k=k), ombre)
    sc.met(fleur(perdus), {}, pose(P[-1][0], P[-1][1], P[-1][2], 40*i, rx=16, rz=-math.degrees(hx*1.6), k=k), ombre); return P[-1]
def petale3(): return _petale(.105, .13, .5, .8, math.pi/2, .2, seed=4)
def feuille_l(a, larg, haut, cour=.5, n=14):
    """Page tenue par la reliure (axe z), levée d'un angle a."""
    q = a+cour; P = [(0., 0.)]
    for i in range(n): P.append((P[-1][0]+larg/n*math.cos(q), P[-1][1]+larg/n*S(q))); q -= 2*cour/n
    P = np.array(P); return grille(np.stack([np.repeat(P[:, :1], 2, 1), np.repeat(P[:, 1:], 2, 1), np.tile([0, haut], (len(P), 1))], -1))
def livre(sc, M, t=0., k=1., ep=.055, l=.20, h=.29, vent=1., couv='bleu', images=True, ombre=True):
    """Livre ouvert à plat : couverture épaisse, deux blocs de pages bombés, des pages que l'air soulève. Reliure en x=0, pied en z=0."""
    D = lambda *a, **q: M@pose(*a, **q); sc.met(pave(round(2*l+.03, 4), .010, round(h+.02, 4), .004), couv, D(0, .005, h/2), ombre)
    for sg in (-1, 1):
        u = np.linspace(0, 1, 16); top = ep*(.50+.75*np.sin(np.pi*np.clip(u*.62+.06, 0, 1))*(1-.25*u)); n = 7; P = np.zeros((16, 2, 3)); P[:, :, 0] = sg*l*u[:, None]; P[:, :, 1] = .010+top[:, None]; P[:, :, 2] = [0, h]; sc.met(grille(P), 'creme', M, ombre)
        for zf in (0, h):
            F = np.zeros((16, n, 3)); F[:, :, 0] = sg*l*u[:, None]; F[:, :, 1] = .010+top[:, None]*np.linspace(0, 1, n); F[:, :, 2] = zf; sc.met(grille(F), 'sable', M, ombre)
        E = np.zeros((2, n, 3)); E[:, :, 0] = sg*l; E[:, :, 1] = .010+top[-1]*np.linspace(0, 1, n); E[:, :, 2] = np.array([[0], [h]]); sc.met(grille(E), 'sable', M, ombre)
        lig = lambda w, zz, x0=.14, r=.0022: np.array([(sg*l*q, .0112+float(np.interp(q, u, top)), zz) for q in np.linspace(x0, x0+w, 9)])
        for r in range(9 if not images else 3): zz = h*(.10+.075*r) if not images else h*(.10+.06*r); sc.met(tuyau(lig(.70 if r % 4 != 3 else .42, zz), .0016, 5), 'sable' if images else 'noir', M, False)
        if images: c = np.array([sg*l*.52, .0125+float(np.interp(.52, u, top)), h*.60]); sc.met(boule(.052, .004, .052), 'bleu' if sg < 0 else 'vert', M@pose(*c, rz=0), False); sc.met(boule(.020, .005, .020), 'creme', M@pose(c[0]+.012, c[1]+.002, c[2]+.012), False)
    for i in range(3): q = .5+.5*S(t*4.6*vent-i*.8); a = (.30, .62, 1.05)[i]*(.55+.45*vent)+q*(.42-.08*i)*vent; sc.met(feuille_l(a, l*.97, h*.98, .30+.35*q), 'creme', M@pose(0, .010+ep*.62, h*.01), ombre)
@functools.lru_cache(2)
def comprime(): return tour([(.001, -.40), (.70, -.40), (.90, -.36), (.985, -.26), (1., -.14), (1., .14), (.985, .26), (.90, .36), (.70, .40), (.64, .385), (.60, .385), (.001, .385)], 44)
def pilule(sc, M, mat='creme', ombre=True, rainure=True):
    sc.met(comprime(), mat, M, ombre)
    if rainure: sc.met(pave(1.12, .05, .085, .02), 'sable', M@pose(0, .375, 0), False)
@functools.lru_cache(2)
def pavillon(): return tour([(.03, 0), (.045, .03), (.05, .10), (.07, .20), (.11, .30), (.18, .39), (.28, .455), (.36, .485), (.375, .487), (.372, .474), (.27, .43), (.17, .36), (.10, .27), (.055, .16), (.001, .14)], 48)


# ------------------------------------------------------------ le flacon : verre, liquide, petit être ; 2,42 m de haut, pied en y = 0
_PF = [(.001, .15), (.20, .155), (.36, .20), (.45, .32), (.47, .48), (.47, 1.80), (.445, 1.98), (.36, 2.14), (.22, 2.23), (.10, 2.255)]
def _prof(y0, y1):
    P = np.array(_PF); y = np.unique(np.r_[y0, P[(P[:, 1] > y0) & (P[:, 1] < y1), 1], y1]); return [(float(np.interp(q, P[:, 1], P[:, 0])), float(q)) for q in y]
@functools.lru_cache(256)
def _coque(n0, n1, f): return tour(_prof(n0/100, n1/100), f)
@functools.lru_cache(4)
def _disque(f): return tour([(1, 0), (.001, .0)], f)
@functools.lru_cache(2)
def etre(n=0):
    L = [((.03, .36, 0), (.05, .31, 0), .178, .158), ((-.05, .15, 0), (-.085, -.05, 0), .118, .132), ((-.085, -.05, 0), (-.03, -.20, 0), .132, .112)]
    for z in (-.062, .062): L += [((-.02, -.21, z), (.165, -.12, z*1.1), .078, .058), ((.165, -.12, z*1.1), (.125, -.31, z), .052, .036), ((.125, -.31, z), (.19, -.325, z), .036, .026), ((-.01, .10, z*1.5), (.13, -.005, z*1.5), .046, .037), ((.13, -.005, z*1.5), (.20, .10, z), .036, .030)]
    return modele(L, .035 if n else .0145, .035 if n else .026)
_pied = tour([(.001, 0), (.56, 0), (.56, .05), (.50, .16), (.44, .20), (.001, .20)], 28); _bouchon = tour([(.30, 2.17), (.31, 2.24), (.22, 2.33), (.17, 2.35), (.17, 2.47), (.13, 2.50), (.001, 2.50)], 24)
def flacon(sc, M, cam, niveau=1.86, tour_=0., taille=1., t=0., i=0, n=0, socle=True, yb=None):
    """tour_ : rotation du petit être, en degrés ; n=1 : version légère, au loin."""
    f = 16 if n else 32; q = round(niveau*50)*2; sc.met(_coque(15, q, f), 'liquide', M, False, dedans=True); sc.met(_coque(q, 226, f), 'air', M, False, dedans=True); r = float(np.interp(q/100, [p_[1] for p_ in _PF], [p_[0] for p_ in _PF]))
    sc.met(_disque(f), 'ciel', M@pose(0, q/100+.004*S(t*2+i), 0, k=(r*.985, 1, r*.985)), False)
    if socle: sc.met(_pied, 'vertf', M, False); sc.met(_bouchon, 'vertf', M, False)
    c = np.linalg.inv(M)@np.r_[cam.o, 1]; az = math.atan2(c[2], c[0])                 # deux reflets sur le verre, du côté de la lumière
    for d, r_, y0, y1 in (((.92, .017, .42, 2.06), (-.98, .008, .50, 1.75)) if not n else ((.92, .016, .45, 2.0),)):
        P = [(rr*1.004*Co(az+d), y, rr*1.004*S(az+d)) for rr, y in _prof(y0, y1)]; sc.met(tuyau(P, r_, 5), 'reflet', M, False)
    yb = (min(1.0, q/100-.52*taille) if yb is None else yb)+.02*S(t*1.1+i); sc.met(etre(n), 'nacre', M@pose(0, yb, 0, tour_+4*S(t*.7+i), rz=3*S(t*.9+i*2), k=taille), False)
    if not n:
        for j in range(4): u = (t*.30+j*.27+i*.21) % 1; sc.met(boule(.020+.006*j, n=8), 'reflet', M@pose((-.26, .27, -.20, .22)[j]+.02*S(u*9+j), mix_(.35, q/100-.03, u), (.10, .08, -.1, -.05)[j]), False)
def mix_(a, b, k): return a+(b-a)*k
matiere('liquide', ('#0d1a35', '#143a72', '#1f5fa6', '#2f78bd', '#7fb4da')); matiere('air', ('#1c4a58', '#357a7a', '#6fb0a6', '#a5d0c3', '#dcefe3')); matiere('reflet', ('#d5ebe2',)*5, lueur=1); matiere('nacre', ('#3b5a86', '#8fa9bd', '#d9d0bd', '#f3ead6', '#fffdf6'), doux=.5)


# ------------------------------------------------------------ la vanne : jante ronde, six rayons ; rayon 1, face à -z
@functools.lru_cache(1)
def roue():
    a = np.linspace(0, 2*np.pi, 73); L = [(tuyau(np.c_[.90*np.cos(a), .90*np.sin(a), 0*a], .10, 14), 'rouge')]
    for i in range(6): b = math.pi/2+i*math.pi/3; L.append((tuyau([(.16*Co(b), .16*S(b), .03), (.84*Co(b), .84*S(b), 0)], [.085, .070], 12), 'rouge'))
    return L+[(boule(.24, .24, .13, 18), 'rouge'), (boule(.12, .12, .19, 16), 'rouge')]
