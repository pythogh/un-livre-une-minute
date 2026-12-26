"""La preuve : regarde les images publiées d'un livre, trouve les coupes nettes et fabrique la planche des raccords.

    python3 outils/preuve.py <livre> [dossier de sortie]      (par défaut out/preuve/<livre>)
    python3 outils/preuve.py <livre> --sequence <debut> <fin> [pas]   une suite d'images, pour regarder un geste ou une porte

<livre> : identifiant (kafka, parfum…), numéro ou slug. Les images viennent de img/<slug>/, dans l'ordre de la lecture.
Une coupe nette : une image saute d'un coup par rapport à la précédente, bien plus que les images voisines ne changent entre elles.
Elle est cherchée partout, pas seulement au changement de plan : un raccord peut tomber au milieu d'un plan.
Le contrôle voit les sauts. Il ne juge ni la beauté d'un raccord, ni un fondu, ni un volet : pour cela, regarder les planches.
Sorties : raccords-1.jpg, raccords-2.jpg… (une ligne par passage : avant, pendant, après ; NETTE en rouge) et preuve.json."""
import json, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import cv2, numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import audit

ROOT = audit.ROOT
SAUT, RAPPORT = 9., 3.2          # écart moyen minimal (sur 255), et combien de fois plus que les images voisines
DECALAGES = (-12, -6, -3, -1, 0, 3, 6, 12)      # images montrées autour de chaque passage ; 0 = première image d'après
LIGNES = 9                       # passages par planche


def suite(slug, d):
    """[(fichier, plan)] dans l'ordre de la lecture, et l'indice de la première image de chaque plan."""
    F, T = [], []
    for n, p in enumerate(d['P'], 1):
        T.append(len(F)); F += [(ROOT/'img'/f"{p[3]}_{k}.{d.get('ext', 'jpg')}", n) for k in range(p[4])]
    manque = [f.name for f, _ in F if not f.exists()]
    if manque: sys.exit(f'{len(manque)} images manquent, par exemple {manque[0]}')
    return F, T


def instants(d, m, F, T):
    """Le temps de chaque image, réparti sur la durée de son plan."""
    st, fin = audit.debuts(d, m); st = st+[fin]; out = []
    for n, p in enumerate(d['P']): out += [st[n]+(st[n+1]-st[n])*k/p[4] for k in range(p[4])]
    return out


def ecarts(F):
    petit = lambda f: cv2.GaussianBlur(cv2.resize(cv2.imread(str(f)), (180, 226), interpolation=cv2.INTER_AREA), (0, 0), 1.2).astype(np.int16)
    with ThreadPoolExecutor(4) as ex: G = list(ex.map(lambda q: petit(q[0]), F))
    return np.array([0.]+[float(np.abs(a-b).mean()) for a, b in zip(G, G[1:])])


def nettes(e):
    """Indices des premières images après une coupe nette."""
    L = []
    for i in range(1, len(e)):
        v = np.r_[e[max(1, i-5):i], e[i+1:i+6]]
        if len(v) and e[i] >= SAUT and e[i] > RAPPORT*max(np.percentile(v, 80), .8): L.append(i)
    return L


def vignettes(F, I, titres, larg=196, rouge=()):
    h = round(larg*1360/1080); im = np.full((h+22, len(I)*(larg+4), 3), 24, np.uint8)
    for k, i in enumerate(I):
        if not 0 <= i < len(F): continue
        x = k*(larg+4); im[22:, x:x+larg] = cv2.resize(cv2.imread(str(F[i][0])), (larg, h), interpolation=cv2.INTER_AREA)
        cv2.putText(im, titres[k], (x+3, 15), cv2.FONT_HERSHEY_SIMPLEX, .42, (70, 70, 255) if k in rouge else (225, 225, 225), 1, cv2.LINE_AA)
    return im


def preuve(nom, sortie=None):
    i, slug, d = audit.trouver(nom); F, T = suite(slug, d); t = instants(d, audit.montage(slug), F, T); e = ecarts(F); N = nettes(e)
    out = Path(sortie or ROOT/'out'/'preuve'/i); out.mkdir(parents=True, exist_ok=True)
    for f in out.glob('raccords-*.jpg'): f.unlink()
    P = [(k, f'{F[k-1][1]} > {F[k][1]}') for k in T[1:]]+[(k, f'dans le {F[k][1]}') for k in N if k not in T]
    P.sort(); L = []
    for k, nom_ in P:
        proche = [c for c in N if c == k]
        L.append(vignettes(F, [k+q for q in DECALAGES], [f'{nom_}  {t[k]:.1f}s'+('  NETTE' if proche else '')]+[f'{q:+d}' for q in DECALAGES[1:]], rouge=(0,) if proche else ()))
    for q in range(0, len(L), LIGNES): cv2.imwrite(str(out/f'raccords-{q//LIGNES+1}.jpg'), np.vstack(L[q:q+LIGNES]), [cv2.IMWRITE_JPEG_QUALITY, 88])
    R = [dict(plan=F[k][1], depuis=F[k-1][1], temps=round(t[k], 2), saut=round(e[k], 1)) for k in N]
    (out/'preuve.json').write_text(json.dumps(dict(livre=i, passages=len(T)-1, nettes=R), ensure_ascii=False, indent=1))
    return i, slug, len(T)-1, R, out


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    if '--sequence' in a:
        i, slug, d = audit.trouver(a[0]); F, T = suite(slug, d); t = np.array(instants(d, audit.montage(slug), F, T)); q = list(map(float, a[2:])); pas = q[2] if len(q) > 2 else .13
        I = [int(np.abs(t-x).argmin()) for x in np.arange(q[0], q[1]+1e-6, pas)]; I = sorted(set(I)); out = ROOT/'out'/'preuve'/i; out.mkdir(parents=True, exist_ok=True)
        B = [vignettes(F, I[k:k+8]+[-1]*(8-len(I[k:k+8])), [f'{t[j]:.2f}s' for j in I[k:k+8]]+['']*8) for k in range(0, len(I), 8)]; f = out/f'sequence-{q[0]:g}-{q[1]:g}.jpg'; cv2.imwrite(str(f), np.vstack(B)); print(f)
    else:
        i, slug, n, R, out = preuve(a[0], a[1] if len(a) > 1 else None)
        print(f'{slug} : {n} passages, {len(R)} coupe(s) nette(s) vue(s) dans les images')
        for r in R: print(f"  {r['temps']:6.2f} s  "+(f"plan {r['depuis']} > {r['plan']}" if r['depuis'] != r['plan'] else f"dans le plan {r['plan']}")+f"  (saut {r['saut']})")
        print(f'Planches : {out}/raccords-*.jpg')
