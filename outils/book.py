#!/usr/bin/env python3
"""Minutage du découpage et ajout d'un livre au storyboard.

Découpage : une ligne par plan = [voix, plan] (+ éventuellement img, n, kind, seq).
    from book import durations, script_blocks, add_book
    D = durations([voix for voix, _ in lignes], target=60)          # secondes par plan, au débit RATE
    blocs = script_blocks(P, [(0, 5), (5, 8), ...])                  # le script affiché, en blocs minutés

Entrée de livre (dict) pour le storyboard :
    {"tab": "N° 04 · Dostoïevski", "au": "Dostoïevski", "ti": "Crime et châtiment", "ep": "N° 04",
     "key": "crime-n04-validation", "hook": texte d'accroche de la miniature (8 mots max, absent de la vidéo),
     "col": {"or": encre1, "gr": encre2, "au": couleur du nom d'auteur, "tg": couleur de la signature, "topfg": texte du bandeau,
             "st": facultatif, couleur du mot lu dans les sous-titres (défaut : or ; souvent la même que au)},
     "sub": facultatif, n'est plus affiché, "lead": phrase sur le script, "tips": [conseils d'enregistrement],
     "S": blocs du script, "P": plans}
Un plan P = [durée, voix, plan, img, n, kind, seq, anim, st]
    img  : préfixe des images (ex. "d1" -> img/d1_0.jpg ...), None si pas encore dessiné
    n    : nombre d'images de frémissement
    kind : "" ; "flat" / "flatk" (aplat nu) ne s'utilisent plus : un plan muet a ses images (aplat texturé + onomatopée)
    seq  : seuils en secondes des images qui apparaissent une à une (écriture, révélation), ex. [0.3, 0.7, 1.1]
    anim : "loop" (défaut, frémissement en boucle à 8 images/s) | "once" (les n images jouées une seule fois sur la
           durée du plan : pour tout déplacement ; prévoir n ≈ 8 x durée)
    st   : position des sous-titres, "bas" (défaut) | "haut" | "sans" (le dessin porte déjà son texte)

En ligne de commande :
    python book.py add index.html livre.json <id>     # ajoute ou remplace le livre <id> dans la page
    python book.py list index.html
"""
import json, re, sys
import unicodedata

RATE = 3.4        # mots par seconde, sans les respirations : mesuré sur les onze voix enregistrées (environ 3 en tout)
OVERHEAD = 0.25   # respiration par plan


def words(s):
    return max(1, len(re.findall(r"[\wÀ-ÿ'’-]+", s)))


def durations(voices, target=None, fixed=None, min_d=0.6):
    """Durée de chaque plan d'après le nombre de mots ; target = durée totale visée (s) ; fixed = {index: durée}."""
    fixed = fixed or {}
    d = [fixed.get(i, max(min_d, len(v.split()) / RATE + OVERHEAD)) for i, v in enumerate(voices)]
    if target:
        free = sum(x for i, x in enumerate(d) if i not in fixed)
        k = (target - sum(fixed.values())) / free
        d = [x if i in fixed else max(min_d, x * k) for i, x in enumerate(d)]
    return [round(x, 1) for x in d]


def _ts(t):
    return f"{int(t // 60)}:{int(round(t % 60)):02d}"


def script_blocks(P, groups):
    """P = plans [durée, voix, ...] ; groups = [(début, fin), ...] en index de plans. Renvoie [[début, fin, texte], ...]."""
    acc = [0.0]
    for p in P:
        acc.append(acc[-1] + p[0])
    return [[_ts(acc[a]), _ts(acc[b]), " ".join(P[k][1] for k in range(a, b) if not P[k][1].startswith("("))] for a, b in groups]


def apply_timings(entry, durations, groups=None):
    """Remplace les durées des plans par celles calées sur la voix off (liste copiée depuis le storyboard,
    bouton « Copier » de la pastille « Calé sur ta voix »). Recalcule les blocs du script si groups est donné."""
    if len(durations) != len(entry["P"]):
        raise ValueError(f"{len(durations)} durées pour {len(entry['P'])} plans")
    for p, d in zip(entry["P"], durations):
        p[0] = round(float(d), 2)
    if groups:
        entry["S"] = script_blocks(entry["P"], groups)
    return entry


def stats(P):
    t = sum(p[0] for p in P)
    w = sum(len(p[1].split()) for p in P if not p[1].startswith("("))
    return {"plans": len(P), "secondes": round(t, 1), "mots": w, "mots_par_s": round(w / t, 2)}


# ------------------------------------------------------------------ noms de fichiers
def _sl(x):
    x = unicodedata.normalize("NFD", str(x))
    x = "".join(c for c in x if unicodedata.category(c) != "Mn").lower()
    return re.sub(r"[^a-z0-9]+", "-", x).strip("-")


def slug(entry):
    """Nom commun de tous les fichiers d'un livre : <N°>-<nom de l'auteur>-<titre entier>, sans accents.
    Ex. {"ep": "N° 02", "au": "Albert Camus", "ti": "L'Étranger"} -> "02-camus-l-etranger".
    Même règle que la voix off (voix/<slug>.mp3) et le dossier du livre (livres/<slug>/)."""
    n = (re.findall(r"\d+", str(entry["ep"])) or ["0"])[0].zfill(2)
    return f"{n}-{_sl(str(entry['au']).split()[-1])}-{_sl(entry['ti'])}"


def img_name(entry, plan):
    """Champ img du plan n° plan (1 = premier plan) : "<slug>/<slug>-p05" ; images img/<slug>/<slug>-p05_<k>.jpg."""
    s = slug(entry)
    return f"{s}/{s}-p{int(plan):02d}"


# ------------------------------------------------------------------ la page storyboard
MARK_A, MARK_B = "/*BOOKS*/", "/*END-BOOKS*/"


def load_books(html):
    a, b = html.index(MARK_A) + len(MARK_A), html.index(MARK_B)
    return json.loads(html[a:b])


def save_books(html, books):
    """Un livre par ligne : deux conversations qui modifient deux livres différents ne se gênent pas dans git."""
    a, b = html.index(MARK_A) + len(MARK_A), html.index(MARK_B)
    body = "{\n" + ",\n".join(f"{json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}" for k, v in books.items()) + "\n}"
    return html[:a] + body + html[b:]


def add_book(html, book_id, entry):
    """Ajoute (ou remplace) un livre ; l'ordre des onglets suit l'ordre d'ajout."""
    books = load_books(html)
    books[book_id] = entry
    return save_books(html, books)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "add":
        path, js, bid = sys.argv[2], sys.argv[3], sys.argv[4]
        html = open(path, encoding="utf-8").read()
        html = add_book(html, bid, json.load(open(js, encoding="utf-8")))
        open(path, "w", encoding="utf-8").write(html)
        print("ok :", bid)
    elif cmd == "list":
        for k, v in load_books(open(sys.argv[2], encoding="utf-8").read()).items():
            drawn = sum(1 for p in v["P"] if len(p) > 3 and p[3])
            print(k, "·", v["ti"], "·", stats(v["P"]), "· dessinés :", drawn)
    else:
        print(__doc__)
