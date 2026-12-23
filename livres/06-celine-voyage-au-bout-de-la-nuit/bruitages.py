"""Bruitages du livre 6 fabriqués par synthèse (sans prise de son), et leurs placements calés sur les images.

    PYTHONPATH=outils python3 livres/06-celine-voyage-au-bout-de-la-nuit/bruitages.py          # sons + placements
Chaque geste est donné en temps de script (celui des plans dessinés) ; `voix()` le traduit en temps de voix.
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
RAC = Path(__file__).resolve().parents[2]; sys.path[:0] = [str(Path(__file__).parent/'affiche'), str(RAC/'outils')]
SR = 44100; G = np.random.default_rng(6); PI = np.pi
def T(d): return np.arange(int(d*SR))/SR
def bruit(d): return G.standard_normal(int(d*SR))
def bande(x, bas, haut, pente=.35):
    """Filtre passe-bande doux, par spectre."""
    F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1/SR)+1e-6; l = np.log2
    m = 1/(1+np.exp(-(l(f)-l(bas))/pente*2))*1/(1+np.exp((l(f)-l(haut))/pente*2)); return np.fft.irfft(F*m, len(x))
def salle(x, d=.5, k=.25, bas=200, haut=3500):
    """Un peu de réverbération."""
    r = bande(bruit(d), bas, haut)*np.exp(-T(d)*6/d); r /= np.sqrt((r**2).sum()); n = len(x)+len(r); y = np.fft.irfft(np.fft.rfft(x, n)*np.fft.rfft(r, n), n); y[:len(x)] += x/k; return y*k
def glisse(f): return np.sin(2*PI*np.cumsum(f)/SR)
def pose(d, *L):
    y = np.zeros(int(d*SR))
    for t, x in L: i = int(t*SR); n = min(len(x), len(y)-i); y[i:i+n] += x[:n]
    return y
def ecrit(nom, x, cible=-20.):
    """Niveau moyen des passages sonores ramené à `cible`, crête sous -2 dB, bords adoucis."""
    n = int(.004*SR); x = x-x.mean(); x[:n] *= np.linspace(0, 1, n); m = min(len(x)//4, int(.12*SR)); x[-m:] *= np.linspace(1, 0, m)**1.5
    x = x/np.sqrt((x**2).mean())*10**(cible/20); x = np.tanh(x*1.0/.79)*.79 if abs(x).max() > .79 else x
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-b:a', '96k', str(RAC/f'sons/{nom}.mp3')], input=x.astype('<f4').tobytes(), check=True)


def grosse_caisse():
    t = T(.9); y = glisse(52+46*np.exp(-t*28))*np.exp(-t*6.5)+.35*np.sin(2*PI*108*t)*np.exp(-t*13)+.5*bande(bruit(.9), 180, 1400)*np.exp(-t*60); return salle(y, .5, .3)
def tambour():
    """Caisses claires d'un régiment, au loin : quatre temps."""
    def ra(v, d=.13): t = T(d); return v*(bande(bruit(d), 900, 6000)*np.exp(-t*34)+.5*np.sin(2*PI*195*t)*np.exp(-t*40))
    b = .26; L = [(i*b*2, ra(1)) for i in range(5)]+[(i*b*2+b, ra(.45)) for i in range(5)]+[(i*b*2+b*1.5, ra(.4)) for i in (0, 1, 2, 3)]+[(b*7+k*.035, ra(.3+.05*k, .06)) for k in range(7)]
    return salle(pose(2.9, *L), .7, .4)
def obus():
    """Le sifflement qui descend."""
    d = 1.15; t = T(d); q = t/d; y = glisse(2300-1500*q**1.6)*.5+glisse(2330-1515*q**1.6)*.3+.5*bande(bruit(d), 900, 3000); return y*q**2.2
def explosion():
    d = 1.9; t = T(d); y = bande(bruit(d), 25, 260)*np.exp(-t*2.6)*2.4+glisse(34+62*np.exp(-t*9))*np.exp(-t*3.4)*1.3+bande(bruit(d), 300, 5200)*np.exp(-t*11)*1.0
    r = pose(d, *[(G.uniform(.35, 1.5), bande(bruit(.05), 700, 4000)*np.exp(-T(.05)*80)*G.uniform(.1, .35)) for _ in range(26)]); return salle(np.tanh(1.6*y)+r, .9, .45, 60, 1800)
def balle():
    d = .34; t = T(d); q = t/d; y = bande(bruit(d), 1800, 7000)*np.exp(-((q-.42)/.17)**2)+.35*glisse(3300-2100*q)*np.exp(-((q-.45)/.14)**2); return y
def coeur():
    def b(v, f): t = T(.24); return v*glisse(f+26*np.exp(-t*40))*np.exp(-t*19)
    x = pose(1.9, *[(i*.74+o, b(v, f)) for i in range(3) for o, v, f in ((0, 1, 50), (.2, .7, 62))]); return x+.5*np.tanh(3*x)
def metal(fs, d, k, br=.4):
    t = T(d); y = sum(a*np.sin(2*PI*f*t+i)*np.exp(-t*k*(1+.25*i)) for i, (f, a) in enumerate(fs)); return y+br*bande(bruit(d), 1500, 9000)*np.exp(-t*90)
def plomb(): return salle(metal(((1840, 1), (2960, .7), (4470, .5), (6120, .3)), .42, 13), .25, .3)
def tintement(): return metal(((2630, 1), (4180, .45), (7010, .3), (9300, .15)), .8, 7, .15)
def rideau():
    """Le rideau de fer : les lames défilent de plus en plus vite."""
    d = .62; L = []; t0 = 0; e = .045
    while t0 < d-.12: L.append((t0, metal(((640, .6), (1130, .6), (1910, .5), (3240, .3)), .09, 45, .9)*G.uniform(.5, 1))); t0 += e; e = max(.026, e*.965)
    return salle(pose(d, *L), .35, .35)
def rideau_choc(): t = T(.8); return salle(metal(((172, 1), (391, .8), (742, .6), (1240, .4), (2210, .25)), .8, 8, .8)+glisse(60+60*np.exp(-t*30))*np.exp(-t*12), .5, .35)
def corne():
    """La corne du paquebot."""
    d = 2.6; t = T(d); e = np.minimum(1, t/.18)*np.minimum(1, (d-t)/.7); y = sum(np.sin(2*PI*f*h*t+i+.4*np.sin(2*PI*3*t+i))/h**.9 for i, f in enumerate((87, 110.5, 131)) for h in range(1, 8)); return salle((y+1.2*bande(bruit(d), 80, 900))*e, 1.0, .4, 60, 1500)
def remorqueur():
    d = 1.1; t = T(d); e = np.minimum(1, t/.05)*np.minimum(1, (d-t)/.35); y = sum(np.sin(2*PI*f*h*t+i)/h for i, f in enumerate((233, 294)) for h in range(1, 6)); return salle((y+.9*bande(bruit(d), 300, 2500))*e, 1.0, .35, 150, 1800)
def grillons():
    d = 2.6; t = T(d); y = 0
    for f, r, ph, v in ((4300, 2.7, 0, 1), (4820, 3.3, .4, .6), (3900, 2.2, .7, .5)): c = (t*r+ph) % 1; y = y+v*np.sin(2*PI*f*t)*(c < .45)*np.sin(PI*np.clip(c/.45, 0, 1))*(.5+.5*np.sin(2*PI*46*t))
    return y+.12*bande(bruit(d), 2500, 8000)
def presse():
    t = T(.6); return salle(metal(((118, 1), (287, .8), (533, .7), (918, .5), (1660, .35), (2870, .2)), .6, 10, 1)+1.4*glisse(48+70*np.exp(-t*35))*np.exp(-t*13), .4, .35)
def machines():
    d = 2.4; t = T(d); y = bande(bruit(d), 50, 420)*(1+.6*np.sin(2*PI*7.7*t))+.35*bande(bruit(d), 700, 2600)*(np.sin(2*PI*7.7*t) > .3); return y*np.minimum(1, t/.2)
def pas(v=1.): t = T(.16); return v*(bande(bruit(.16), 140, 900)*np.exp(-t*48)+.35*bande(bruit(.16), 1500, 5000)*np.exp(-t*90)+.8*glisse(70+50*np.exp(-t*60))*np.exp(-t*45))


FABRIQUES = {'grosse-caisse': (grosse_caisse, -17), 'tambour': (tambour, -21), 'obus': (obus, -20), 'explosion': (explosion, -13), 'balle': (balle, -20), 'coeur': (coeur, -18), 'plomb': (plomb, -22), 'tintement': (tintement, -24), 'rideau-de-fer': (rideau, -19),
             'rideau-choc': (rideau_choc, -18), 'corne-paquebot': (corne, -18), 'remorqueur': (remorqueur, -19), 'grillons': (grillons, -24), 'presse': (presse, -17), 'machines': (machines, -22), 'pas-pave': (lambda: salle(pas(), .22, .4), -21)}


def placements():
    import episode as e, lot2
    def voix(s):                                                      # l'inverse de script() : temps de script -> temps de voix
        a, b = 0., e.FIN_VOIX
        for _ in range(40): m = (a+b)/2; a, b = (m, b) if e.script(m) < s else (a, m)
        return a
    V = e.VOIX; D = e.DEB; O = []
    def met(son, v, db):                                              # v en temps de voix ; le plan est celui de la page
        i = max(k for k in range(30) if V[k] <= v+1e-6); O.append({'plan': i+1, 'son': son, 'debut_s': round(v-V[i], 2), 'gain_db': db})
    def au(son, s, db): met(son, voix(s), db)
    met('tambour', 0, -13); met('assiette', V[1]+.25, -12); met('terrasse', V[1]+.3, 1)
    for k in (.55, 2.2): met('tintement', V[3]+k, -14)
    met('page', V[4]+.1, -10); met('terrasse', V[5]+.1, 2)
    for s, db in ((14.12, -10), (14.58, -10), (15.04, -10), (15.5, -13), (15.96, -15)): au('grosse-caisse', s, db)
    au('porte-claquee', 16.56, -15); met('vent', V[8]+.2, -19)
    from lot1 import TIRS
    for k, (s, *_) in enumerate(TIRS[::2]): au(f'coup-0{k % 5+1}', s, -15)
    for k in (.5, 1.15, 1.7): met('balle', V[10]+k, -13)
    met('obus', V[11]-1.12, -8); met('explosion', V[11], -3); met('coeur', voix(24.6)+1.35, -8)
    met('horloge', V[13]+.5, -2)
    tirs = sorted(D[17]+a for a, *_ in lot2.TIRS2)
    vus = []
    for s in tirs:
        if not vus or voix(s)-vus[-1] > .3: vus.append(voix(s)); met(f'coup-0{len(vus) % 5+1}', vus[-1], -17); met('plomb', vus[-1]+.05, -13)
    return O, V, voix, D, met, au


if __name__ == '__main__':
    for n, (f, db) in FABRIQUES.items(): ecrit(n, f(), db)
    O, V, voix, D, met, au = placements()
    for k, a in enumerate((.75, 1.45, 2.15, 2.8)): au('rideau-de-fer', D[19]+a, -13)                    # il tire quatre fois sur la corde
    au('rideau-choc', D[19]+3.27, -10)
    met('corne-paquebot', V[19]+.1, -9); met('grillons', V[20]+.05, -7); met('mouche', V[20]+.1, -20); met('tramway', V[21], -17)
    met('machines', V[22]+.05, -13)
    for n in range(4): au('presse', D[23]+(n+.3)*.52, -14 if n < 3 else -17)
    for k in range(8): met('pas-pave', V[23]+.12+k*.53, -13-(k % 2)*2)
    met('vent', V[24]+.05, -17); met('vent', V[25]+.1, -21); met('papier-froisse', V[25]+1.6, -11)
    met('coup-01', V[26], -1); met('explosion', V[26], -17)
    for k in range(4): met('pas-pave', V[27]+.15+k*.55, -14-(k % 2)*2)
    met('vagues', V[27]+.2, -20); met('vagues', V[28]+.1, -16); met('remorqueur', V[28]+1.5, -13)
    met('assiette', V[29]+.3, -14); met('tambour', V[29]+1.9, -19)
    f = RAC/'sons/placements.json'; d = json.loads(f.read_text()); d['livres']['voyage'] = sorted(O, key=lambda c: (c['plan'], c['debut_s']))
    f.write_text(json.dumps(d, ensure_ascii=False, indent=2)+'\n'); print(len(O), 'placements')
