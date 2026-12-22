"""Livre 4 · découpe la séquence animée selon les coupes du lecteur et met à jour le storyboard en ligne :
images du lecteur, entrée `crime` de index.html, mots alignés (26 et 27 dédoublés), planches fixes.
À lancer depuis la racine, après anim_1_3, anim_4_10, anim_11_20 et anim_21_31.
python3 livres/04-dostoievski-crime-et-chatiment/recomposition/storyboard.py"""
import concurrent.futures as cf, json, math, subprocess
from pathlib import Path
from PIL import Image

ICI = Path(__file__).resolve().parent
SLUG = '04-dostoievski-crime-et-chatiment'; FPS = 15; TAILLE = (720, 906)
IMG = Path('img')/SLUG; VOIX = Path('voix')/f'{SLUG}.mp3'; MOTS = Path('voix')/f'{SLUG}.timings.json'
SOURCES = [Path('out')/d for d in ('anim-21-31', 'anim-11-20', 'anim-4-10', 'anim-1-3')]
NOMS = [f'{i:02}' for i in range(1, 26)]+['26a', '26b', '27a', '27b', '28', '29', '30', '31']
# ancien plan → (voix, description, style des sous-titres) des deux moitiés
DEUX = {"Puis il s'effondre : « Non, c'est moi que j'ai tué ».":
            [("Puis il s'effondre :", "Le miroir cède", 'bas'), ("« Non, c'est moi que j'ai tué ».", "Son œil", 'bas')],
        "Sonia lui dit de demander pardon à tous. Alors, sur la place, il s'agenouille et embrasse la terre,":
            [("Sonia lui dit de demander pardon à tous.", "À tous", 'bas'), ("Alors, sur la place, il s'agenouille et embrasse la terre,", "Sur les pavés", 'haut')]}


def coupes(P, mots, fin):
    """Même calcul que automaticCuts dans index.html."""
    c = [0]; prec = 0
    for i in range(1, len(P)+1):
        r = [w for w in mots[i] if w] if i < len(P) else []
        if i < len(P) and not r: continue
        ancre = fin if i == len(P) else r[0][0]
        silence = max([c[prec]]+[w[1] for w in mots[prec] if w]); entre = P[prec+1:i]
        bord = debut = min(ancre-min(len(entre)*.1, (ancre-c[prec])/2), silence); poids = sum(p[0] for p in entre)
        for p in entre: c.append(bord); bord += (ancre-debut)*p[0]/poids
        c.append(ancre); prec = i
    return c


def source(i):
    for d in SOURCES:
        if (d/f'{i:04}.jpg').exists(): return d/f'{i:04}.jpg'
    raise FileNotFoundError(i)


def ecrire(x):
    i, f = x; Image.open(source(i)).resize(TAILLE, Image.LANCZOS).save(f, quality=80, optimize=True)


if __name__ == '__main__':
    lignes = Path('index.html').read_text().split('\n'); k = next(i for i, l in enumerate(lignes) if l.startswith('"crime": '))
    livre = json.loads(lignes[k][len('"crime": '):].rstrip(',')); m = json.loads(MOTS.read_text())
    P, V, M = [], [], []
    for p, v, w in zip(livre['P'], m['voices'], m['words']):
        if v in DEUX:
            n = 0
            for voix, titre, st in DEUX[v]:
                q = len(voix.split()); P.append([p[0]/2, voix, titre, '', 0, '', None, 'once', st]); V.append(voix); M.append(w[n:n+q]); n += q
            assert n == len(w)
        else: P.append(p); V.append(v); M.append(w)
    assert len(P) == len(NOMS)
    P[9][1] = V[9] = '(silence)'; P[9][2] = 'La réponse'; P[21][2] = 'La porte ouverte'   # l'ombre devient la hache : plus de mur ni de crochets
    fin = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', VOIX]))
    c = coupes(P, M, fin); IMG.mkdir(parents=True, exist_ok=True)
    for f in IMG.glob('*.jpg'): f.unlink()
    taches = []
    for i, p in enumerate(P):
        # images en temps absolu, une par quinzième de seconde : la lecture traverse les coupes sans s'arrêter (« continu » dans index.html)
        a, b = math.floor(c[i]*FPS+1e-3), math.floor(c[i+1]*FPS-1e-3); n = b-a+1; nom = f'{SLUG}-p{i+1:02}'
        p[0], p[3], p[4] = round(c[i+1]-c[i], 2), f'{SLUG}/{nom}', n
        for j in range(n): taches.append((min(a+j, round(fin*FPS)-1), IMG/f'{nom}_{j}.jpg'))
    with cf.ThreadPoolExecutor(2) as ex: list(ex.map(ecrire, taches))
    livre['P'] = P; livre['continu'] = 1
    livre['key'] = 'crime-n04-33-plans'                       # les images suivent ces coupes : les anciens réglages locaux ne valent plus
    livre['fx'] = {'sat': 100, 'con': 100, 'lum': 100, 'papier': 45, 'grain': 40, 'decal': 0, 'trame': 0, 'bave': 0, 'tremble': 0, 'vif': 0}   # départ du volet Image ; la version publiée depuis la page l'emporte
    livre['sub'] = f'N° 04 · {len(P)} plans · {len(P)} dessinés'
    livre['lead'] = f"{len(P)} plans en {round(fin)} secondes, calés sur la voix. L'œil dans la hache ouvre le récit. Le retour en arrière commence à Saint-Pétersbourg."
    lignes[k] = '"crime": '+json.dumps(livre, ensure_ascii=False)+','; Path('index.html').write_text('\n'.join(lignes))
    m['voices'], m['words'] = V, M
    if len(P) > len(m.get('review', [])) and 'plan 29 · bagne. (non retrouvé)' in m.get('review', []): m['review'][m['review'].index('plan 29 · bagne. (non retrouvé)')] = 'plan 31 · bagne. (non retrouvé)'
    MOTS.write_text(json.dumps(m, ensure_ascii=False, separators=(',', ':')))
    for nom, a, b in zip(NOMS, c, c[1:]): print(f'{nom:4}{a:7.2f} →{b:7.2f}')
    print(len(taches), 'images')
