"""Livre 10 · quatre propositions pour le parfum, à choisir par l'artiste. Même trajet, même décor, seule la matière change.
PYTHONPATH=outils python3 livres/10-suskind-le-parfum/affiche/essais_parfum.py   →  out/parfum-essais/"""
import sys
sys.path[:0] = [__file__.rsplit('/', 1)[0], 'outils']
from acte1 import *
from plat import *


def _base(P, w, t, gr, a=12, bouts=(0., 0.)):
    P = onde(np.asarray(P, float), t, a, 5, 1.1, gr); m = len(P); T = np.gradient(P, axis=0); T /= np.maximum(np.hypot(*T.T), 1e-6)[:, None]; N = np.c_[-T[:, 1], T[:, 0]]; u = np.linspace(0, 1, m)
    env = np.minimum(bouts[0]+(1-bouts[0])*np.sin(np.clip(u/.4, 0, 1)*PI/2), bouts[1]+(1-bouts[1])*np.sin(np.clip((1-u)/.45, 0, 1)*PI/2))
    cr = np.hypot(*np.gradient(T, axis=0).T)/np.maximum(np.hypot(*np.gradient(P, axis=0).T), 1e-6); K = np.convolve(np.pad(np.minimum(cr, .2), 6, mode='edge'), np.hanning(15)[1:-1]/np.hanning(15)[1:-1].sum(), 'valid'); W_ = w*env; return P, N, u, W_/np.sqrt(1+(1.2*W_*K)**2)
def _entre(a, b, c, op=1.): return p(poly(np.r_[a, b[::-1]]), c, op=op)


def soie(P, w, t, gr=1):
    """A · Un voile de soie : de larges plis transparents qui se recouvrent, le rouge se fait plus dense là où ils se croisent."""
    P, N, u, W_ = _base(P, w, t, gr); s = ''; O = [P+N*(W_*(.80*np.sin(PI*1.15*f+gr+2*PI*.85*u-.9*t)+.26*np.sin(2*PI*f+2*PI*1.7*u-1.4*t)))[:, None] for f in np.linspace(0, 1, 9)]
    for i, j, c, o in ((0, 8, CV, .30), (0, 4, CV, .42), (4, 8, CA, .50), (1, 3, CV, .66), (5, 7, CV, .62), (3, 5, CA, .60)): s += _entre(O[i], O[j], c, o)
    for i, e in ((0, 1.7), (8, 1.7), (4, 1.2)): h = np.sin(PI*u)*e+.2; s += p(poly(np.r_[O[i]+N*h[:, None], (O[i]-N*h[:, None])[::-1]]), CV)
    return s
def papier(P, w, t, gr=1):
    """B · Un ruban de papier découpé : deux rouges francs, l'endroit et l'envers, qui se retournent. Le plus affiche des quatre."""
    P, N, u, W_ = _base(P, w*.62, t, gr); s = ''
    for d, k, ph in ((.0, 1., 0.), (.55, .42, 1.9)):
        c_ = np.cos(gr+ph+2*PI*1.35*u-.8*t); m = P+N*(W_*d*np.sin(ph+2*PI*u-.7*t)*1.5)[:, None]; h = W_*k*(.10+.90*np.abs(c_)); z = np.r_[0, np.where(np.diff(np.sign(c_)))[0]+1, len(P)-1]
        for i, j in zip(z[:-1], z[1:]):
            if j-i > 1: j2 = min(j+1, len(P)); q = slice(i, j2); s += p(poly(np.r_[m[q]+N[q]*h[q][:, None], (m[q]-N[q]*h[q][:, None])[::-1]]), CV if c_[(i+j)//2] > 0 else CA)
    return s
def meches(P, w, t, gr=1):
    """C · Des mèches : une dizaine de rubans pleins et effilés, comme une chevelure dans l'eau. Le parfum ressemble à la fille rousse."""
    P, N, u, W_ = _base(P, w, t, gr, bouts=(.12, .0)); s = ''; L = []
    for k in range(10):
        f = k/9; o = W_*(.74*np.sin(PI*1.1*f-.55*PI+.55*np.sin(2*PI*.8*u-.8*t+gr))+.22*np.sin(5*u+2.3*k-1.1*t)); fin = .62+.38*(.5+.5*_al(gr, k)); h = w*(.085+.05*(.5+.5*_al(gr+1, k)))*np.sin(PI*np.clip(u/fin, 0, 1))**.75+.1; n = max(4, int(len(P)*fin)); L.append((k, (P+N*(o+h)[:, None])[:n], (P+N*(o-h)[:, None])[:n]))
    for k, a, b in sorted(L, key=lambda q: (q[0]*7) % 10): s += _entre(a, b, (CV, CA, '#e4404a', CV, CF)[k % 5])
    return s
def fumee(P, w, t, gr=1):
    """D · Une vraie fumée : trois couches emboîtées, bord rond et gonflé, plus dense au cœur, des volutes qui se détachent."""
    P, N, u, W_ = _base(P, w*.86, t, gr); s = ''
    for k, (e, c, o) in enumerate(((1., CV, .28), (.68, CV, .55), (.36, CA, .95))):
        b = lambda q: 1+.30*np.sin(2*PI*3.1*u-1.5*t+q+k*.7)+.17*np.sin(2*PI*5.7*u-2.3*t+2*q)
        m = W_*.22*np.sin(2*PI*1.5*u-t+k*.9); s += _entre(P+N*(m+W_*e*.72*b(gr))[:, None], P+N*(m-W_*e*.72*b(gr+2.4))[:, None], c, o)
    if w > 30:                                                                # deux volutes plus minces s'en détachent et s'effilent
        for k, (u0, sg) in enumerate(((.34, 1), (.52, -1))):
            i = int(u0*len(P)); q = P[i:]; v = np.linspace(0, 1, len(q)); q = (q+N[i:]*(sg*w*(1.75*v**.9*(1-.35*v)+.18*np.sin(7*v-1.3*t+k)))[:, None])[:int(len(q)*.72)]; s = fumee(regulier(q, 90), w*.24, t, gr+k+3)+s
    return s
V = (('A', 'Voile de soie', soie), ('B', 'Papier découpé', papier), ('C', 'Mèches', meches), ('D', 'Fumée dense', fumee))


def _S(x0, y0, y1, A, n=1.1, m=180): u = np.linspace(0, 1, m); k = np.clip(u/.55, 0, 1); return regulier(np.c_[x0+A*np.sin(2*PI*n*u)*(.45+.55*k*k*(3-2*k)), y0+(y1-y0)*u], m)
def carrosse_(f, t):
    s = ciel(BRI, '#c05a47', 3.9)+disque(DX, DY, DR)+ville_(); c, lui = carrosse(4.24); P = spline([(545, 640), (670, 580), (830, 490), (915, 340), (840, 200), (640, 140), (440, 170), (250, 200), (70, 130), (-80, 60)], 180)
    return s+c+f(P, 66, t)+lui
def ville_(): return ville(905, '#7a2326', BOR, '#96362f')+R(-700, 900, 2500, 900, '#4a1016')
def nuit_(f, t):
    s = R(0, 0, 1080, 1360, NUI)+disque(540, 560, 340, BOR)+R(0, 1120, 1080, 300, NN)+R(0, 1120, 1080, 6, BRI); P = _S(552, 705, -160, 195); return s+f(P, 88, t)+dos(540, 1120, 500, NN, BRI, t)
def jour_(f, t):
    s = R(0, 0, 1080, 1360, PEAU)+disque(540, 560, 380, IVO)+R(0, 1120, 1080, 300, BOR); P = _S(552, 705, -160, 195); return s+f(P, 88, t)+dos(540, 1120, 500, NN, None, t)


if __name__ == '__main__':
    import concurrent.futures as cf
    from PIL import ImageDraw, ImageFont
    O = 'out/parfum-essais'; Path(O).mkdir(parents=True, exist_ok=True); F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26)
    def une(a): d, k, t = a; return Image.fromarray(image(d(V[k][2], t), MOTIFS)).resize((540, 680), Image.LANCZOS)
    globals()['une'] = une
    im = Image.new('RGB', (4*556, 3*690+50), '#f4eee6'); g_ = ImageDraw.Draw(im)
    for k in range(4):
        g_.text((k*556+8, 10), f'{V[k][0]} · {V[k][1]}', fill='#1e0c0e', font=F)
        for j, d in enumerate((carrosse_, jour_, nuit_)): im.paste(une((d, k, 2.4)), (k*556+8, 50+j*690))
    im.save(O+'/planche.jpg', quality=90)
    if len(sys.argv) > 1:                                                     # les quatre en mouvement, puis chacune dans le carrosse
        D = O+'/v'; Path(D).mkdir(exist_ok=True); [q.unlink() for q in Path(D).glob('*.jpg')]; J = [(d, i) for d in (jour_, nuit_, carrosse_) for i in range(60)]
        with cf.ProcessPoolExecutor(2) as ex: I = list(ex.map(une, [(d, k, i/15) for d, i in J for k in range(4)], chunksize=8))
        for n in range(len(J)):
            im = Image.new('RGB', (1080, 1360)); g_ = ImageDraw.Draw(im)
            for k in range(4): x, y = k % 2*540, k//2*680; im.paste(I[n*4+k], (x, y)); g_.rectangle((x+14, y+14, x+58, y+58), fill='#f9ece2'); g_.text((x+26, y+21), V[k][0], fill='#1e0c0e', font=F)
            g_.line((540, 0, 540, 1360), fill='#f9ece2', width=4); g_.line((0, 680, 1080, 680), fill='#f9ece2', width=4); im.save(f'{D}/{n:04}.jpg', quality=93)
        import subprocess; subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '15', '-i', D+'/%04d.jpg', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p', O+'/Parfum-propositions.mp4'])
