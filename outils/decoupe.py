"""Découpe une séquence animée (images numérotées en temps de voix) selon les coupes du lecteur et met à jour le livre en ligne.
python3 outils/decoupe.py <id> <dossier> [<dossier>…] [--cle nouvelle-cle]
<id> : entrée de index.html (kafka, crime…). Le premier dossier qui contient l'image l'emporte. Coupes : voix/<slug>.timings.json, puis livres/<slug>/montage.json.
--cle : à changer quand le livre est redessiné ou que le nombre de plans change ; les notes suivent, les zooms et coupes non publiés sont écartés. --fixe : première mise en ligne, avant l'animation : une seule image par plan, <dossier>/p01.jpg, p02.jpg… (brutes, sans la matière du lecteur). --reste <dossier> : animation en cours, les plans qui n'ont pas encore leurs images prennent p01.jpg… de ce dossier. Pour dédoubler un plan, modifier d'abord l'entrée et le minutage ensemble."""
import argparse, concurrent.futures as cf, hashlib, json, re, subprocess, unicodedata
from pathlib import Path
from PIL import Image

FPS, TAILLE = 15, (720, 906)
FX = {}  # vide : le livre part des réglages par défaut du lecteur (FXDEF dans index.html), choisis par l'artiste


def slug(b):
    n = lambda x: re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFD', x).encode('ascii', 'ignore').decode().lower()).strip('-')
    return f"{int(re.search(r'[0-9]+', b['ep'])[0]):02}-{n(b['au'].split()[-1])}-{n(b['ti'])}"


def coupes(P, mots, fin, montage):
    """Même calcul que automaticCuts et editedCuts dans index.html."""
    c = [0]; prec = 0
    for i in range(1, len(P)+1):
        r = [w for w in mots[i] if w] if i < len(P) else []
        if i < len(P) and not r: continue
        ancre = fin if i == len(P) else r[0][0]; silence = max([c[prec]]+[w[1] for w in mots[prec] if w]); entre = P[prec+1:i]
        bord = debut = min(ancre-min(len(entre)*.1, (ancre-c[prec])/2), silence); poids = sum(q[0] for q in entre)
        for q in entre: c.append(bord); bord += (ancre-debut)*q[0]/poids
        c.append(ancre); prec = i
    for i, e in montage.items():
        if e and P[int(i)][1] == e['voice']: c[int(i)] = e['time']
    assert all(a < b for a, b in zip(c, c[1:])), 'coupes en désordre : vérifier montage.json'
    return c


if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('id'); a.add_argument('dossiers', nargs='+'); a.add_argument('--cle'); a.add_argument('--fixe', action='store_true'); a.add_argument('--reste', help='animation en cours : dossier des images fixes (p01.jpg…) pour les plans pas encore animés'); a = a.parse_args()
    lignes = Path('index.html').read_text().split('\n'); k = next(i for i, l in enumerate(lignes) if l.startswith(f'"{a.id}": ')); tete = f'"{a.id}": '
    livre, _ = json.JSONDecoder().raw_decode(lignes[k][len(tete):]); suite = lignes[k][len(tete)+_:]; S = slug(livre); P = livre['P']; E = livre.setdefault('ext', 'webp')
    m = json.loads(Path(f'voix/{S}.timings.json').read_text()); assert m['voices'] == [q[1] for q in P], 'le minutage ne correspond plus au texte'
    fin = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'voix/{S}.mp3']))
    f = Path(f'livres/{S}/montage.json'); c = coupes(P, m['words'], fin, json.loads(f.read_text()).get('cuts', {}) if f.exists() else {})
    def source(i): return next(d/f'{i:04}.jpg' for d in map(Path, a.dossiers) if (d/f'{i:04}.jpg').exists())
    taches, garde = [], set(); fixe = lambda i: next(d/f'p{i+1:02}.jpg' for d in map(Path, a.dossiers) if (d/f'p{i+1:02}.jpg').exists())
    if a.reste: fixe = lambda i: Path(a.reste)/f'p{i+1:02}.jpg'
    for i, q in enumerate(P):
        seul = a.fixe or bool(a.reste) and not all(any((Path(d)/f'{round(x*FPS):04}.jpg').exists() for d in a.dossiers) for x in (c[i]+.07, c[i+1]-.14))   # ce plan n'a qu'une image
        q += ['', None, 'once'][max(0, len(q)-5):]                  # les anciens livres ont des plans plus courts
        d = c[i+1]-c[i]; joue = d-min(.1, d*.05); n = 1 if seul else max(2, round(joue*FPS)+1); nom = f'{S}-p{i+1:02}'; q[0], q[3], q[4], q[6], q[7] = round(d, 2), f'{S}/{nom}', n, None, 'once'
        if livre.get('continu') and not seul:                       # lecture continue : l'image du quinzième de seconde, en temps de voix ; rien ne se fige à la coupe (frameFor, index.html)
            k0 = int(c[i]*FPS+1e-3); n = q[4] = int(c[i+1]*FPS-1e-3)-k0+1
            for j in range(n): taches.append((source(min(k0+j, round(fin*FPS)-1)), f'{nom}_{j}.{E}')); garde.add(f'{nom}_{j}.{E}')
            continue
        if seul: taches.append((fixe(i), f'{nom}_0.{E}')); garde.add(f'{nom}_0.{E}'); continue
        for j in range(n): taches.append((source(min(round((c[i]+(j+.5)*joue/(n-1) if j < n-1 else (c[i]+joue+c[i+1])/2)*FPS-.5), round(fin*FPS)-1)), f'{nom}_{j}.{E}')); garde.add(f'{nom}_{j}.{E}')
    D = Path('img')/S; D.mkdir(parents=True, exist_ok=True)
    with cf.ThreadPoolExecutor(4) as ex: list(ex.map(lambda x: Image.open(x[0]).resize(TAILLE, Image.LANCZOS).save(D/x[1], **({'quality': 82, 'method': 6} if E == 'webp' else {'quality': 80, 'optimize': True})), taches))
    for x in [*D.glob('*.jpg'), *D.glob('*.webp')]:
        if x.name not in garde: x.unlink()
    livre.setdefault('fx', FX); livre['sub'] = f"{livre['ep']} · {len(P)} plans · {'images fixes' if a.fixe else 'animation en cours' if a.reste else 'tous dessinés'}"
    livre['v'] = hashlib.sha1(b''.join((D/x).read_bytes() for x in sorted(garde))).hexdigest()[:8]      # adresse des images : le navigateur recharge les nouvelles
    if a.cle: livre['avant'], livre['key'] = livre['key'], a.cle
    lignes[k] = tete+json.dumps(livre, ensure_ascii=False)+suite; Path('index.html').write_text('\n'.join(lignes))
    for i, q in enumerate(P): print(f'{i+1:02} {c[i]:6.2f} → {c[i+1]:6.2f}  {q[1]}')
    print(len(taches), 'images')
