"""Contrôles d'un livre avant publication : bruitages et raccords.

    python3 outils/audit.py sons <livre>       # bruitages : liste, fins nettes, chevauchements
    python3 outils/audit.py raccords <livre>   # raccords : tableau livres/<slug>/raccords.md comparé aux images, objectif 90 %
    python3 outils/audit.py tout               # les deux contrôles pour tous les livres

<livre> : l'identifiant du storyboard (kafka, camus…), le numéro (01) ou le slug.
Les règles des raccords sont dans .agents/skills/un-livre-une-minute/references/raccords.md. L'artiste pose les bruitages elle-même.
"""
import json, re, subprocess, sys
from functools import lru_cache
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
FONDU_MIN = .08          # en dessous, une sortie coupée s'entend
RAFALE = 1.5             # écart (s) en dessous duquel deux bruitages forment un même moment
OBJECTIF_RACCORDS = .90


def livres():
    """{id: (slug, entrée)} depuis index.html."""
    t = (ROOT / "index.html").read_text(encoding="utf8")
    out = {}
    for m in re.finditer(r'^"([a-z0-9-]+)": (\{".*\}),?$', t, re.M):
        d = json.loads(m.group(2).rstrip(","))
        img = next((p[3] for p in d.get("P", []) if len(p) > 3 and isinstance(p[3], str)), "")
        out[m.group(1)] = (img.split("/")[0], d)
    return out


def trouver(nom):
    L = livres()
    for i, (slug, d) in L.items():
        if nom in (i, slug) or slug.startswith(nom.zfill(2) + "-"):
            return i, slug, d
    sys.exit(f"Livre inconnu : {nom}. Livres : {', '.join(L)}")


def montage(slug):
    f = ROOT / "livres" / slug / "montage.json"
    return json.loads(f.read_text(encoding="utf8")) if f.exists() else {}


def debuts(d, m):
    """Début de chaque plan (s), coupes publiées comprises."""
    durs = [p[0] for p in d["P"]]
    st = [0.0]
    for x in durs[:-1]:
        st.append(st[-1] + x)
    for i, c in (m.get("cuts") or {}).items():
        i = int(i)
        if 0 < i < len(st) and isinstance(c, dict) and isinstance(c.get("time"), (int, float)):
            st[i] = c["time"]
    fin = st[-1] + durs[-1]
    return st, fin


@lru_cache(None)
def audio(nom):
    """(durée, niveau des 60 dernières ms / crête) d'un bruitage de la banque."""
    f = ROOT / "sons" / f"{nom}.mp3"
    if not f.exists():
        return None
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "1", "-ar", "22050", "-f", "s16le", "-"],
                         capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    if not len(x):
        return None
    queue = x[-int(.06 * 22050):]
    return len(x) / 22050, float(np.sqrt(np.mean(queue ** 2)) / (np.abs(x).max() + 1e-9))


def source_js(cues):
    """Même signature que la page (JSON.stringify) : une retouche ne vaut que pour les mêmes placements."""
    num = lambda v: None if v is None else (int(v) if float(v).is_integer() else v)
    return json.dumps([[c["son"], c.get("image"), num(c.get("debut_s"))] for c in cues],
                      separators=(",", ":"), ensure_ascii=False)


def sons(nom):
    i, slug, d = trouver(nom)
    m = montage(slug)
    st, total = debuts(d, m)
    place = json.loads((ROOT / "sons" / "placements.json").read_text(encoding="utf8"))["livres"].get(i, [])
    edits = m.get("sounds") or {}
    groupes = {}
    for c in place:
        groupes.setdefault(c["plan"], []).append(c)
    blocs = []
    for plan, cues in groupes.items():
        e = edits.get(str(plan), "absent")
        if e is None:
            continue                                  # retiré dans la page
        e = e if isinstance(e, dict) and e.get("source") == source_js(cues) else {}
        off = min(cues[0].get("debut_s", 0) or 0, d["P"][plan - 1][0] * .95)
        noms = [c["son"] for c in cues]
        blocs.append(dict(plan=plan, sons=noms, t=st[plan - 1] + (e.get("offset", off) if "offset" in e else off),
                          base=cues[0], edit=e))
    for k, e in edits.items():                         # bruitages ajoutés depuis la page
        if int(k) >= 1000000 and isinstance(e, dict):
            p = e.get("plan", 1)
            blocs.append(dict(plan=p, sons=[e.get("source", "?")], t=st[p - 1] + e.get("offset", 0), base={}, edit=e))
    blocs.sort(key=lambda b: b["t"])
    print(f"\n== Bruitages · {slug} ({total:.0f} s)")
    alertes = 0
    for b in blocs:
        infos = [audio(s) for s in b["sons"]]
        full = max((a[0] for a in infos if a), default=0)
        e, base = b["edit"], b["base"]
        long_ = e.get("len", base.get("duree_s", max(0.05, full - e.get("in", 0))))
        fo = e.get("fo", base.get("fondu_sortie_s", min(.35, max(.08, long_ * .25))))
        coupe = long_ < full - e.get("in", 0) - .05
        net = any(a and a[1] > .2 for a in infos) and not coupe
        notes = []
        if any(a is None for a in infos):
            notes.append("FICHIER ABSENT")
        if fo < FONDU_MIN:
            notes.append(f"coupe net (fondu {fo:.2f} s)")
        elif net:
            notes.append("le fichier finit fort : vérifier la fin")
        alertes += bool(notes)
        print(f"  {b['t']:6.2f} s  plan {b['plan']:>2}  {', '.join(b['sons'])[:38]:<38}  "
              f"{long_:4.1f} s  fondu {fo:.2f}" + ("  ⚠ " + " ; ".join(notes) if notes else ""))
    # Un moment sonore = des bruitages qui se suivent à moins de RAFALE secondes (une fusillade, une suite de pas) :
    # c'est le nombre de moments qui compte, pas le nombre de fichiers.
    moments, cur = [], []
    for b in blocs:
        if cur and b["t"] - (cur[-1]["t"] + .3) > RAFALE:
            moments.append(cur); cur = []
        cur.append(b)
    if cur:
        moments.append(cur)
    dens = len(moments) / (total / 60) if total else 0
    rafales = [m for m in moments if len(m) > 1]
    print(f"  → {len(blocs)} bruitages en {len(moments)} moments sonores, {dens:.1f} moments par minute (indicatif, pas de quota)")
    for m in rafales:
        print(f"    rafale {m[0]['t']:.1f}–{m[-1]['t']:.1f} s : {len(m)} bruitages ({', '.join(sorted({s for b in m for s in b['sons']}))[:50]})")
    return alertes


def raccords(nom):
    i, slug, d = trouver(nom)
    n = len(d["P"])
    f = ROOT / "livres" / slug / "raccords.md"
    print(f"\n== Raccords · {slug} ({n} plans, {n - 1} coupes)")
    if not f.exists():
        print(f"  ⚠ pas de tableau : créer livres/{slug}/raccords.md (modèle dans references/raccords.md)")
        return 1
    lignes, colonnes = {}, None
    for l in f.read_text(encoding="utf8").splitlines():
        c = [x.strip() for x in l.strip().strip("|").split("|")]
        if c[0].lower() == "coupe":
            colonnes = [x.lower() for x in c]
        m = re.match(r"(\d+)\s*(?:→|->)\s*(\d+)$", c[0])
        if m and len(c) >= 3:
            q = dict(zip(colonnes or ("coupe", "raccord", "type", "raison"), c))
            lignes[int(m.group(1))] = (q.get("type", "").lower(), " ".join(v for x, v in q.items() if x not in ("coupe", "type")))
    manque = [k for k in range(1, n) if k not in lignes]
    franches = [k for k, (ty, _) in lignes.items() if ty.startswith("coupe")]        # « coupe sur la forme » reste une coupe
    sans_accord = [k for k in franches if "accord" not in lignes[k][1].lower()]
    import preuve                                                                    # ce que disent les images, pas le tableau
    F, T = preuve.suite(slug, d)
    t = preuve.instants(d, montage(slug), F, T)
    vues = [(F[k][1], F[k - 1][1], t[k]) for k in preuve.nettes(preuve.ecarts(F))]
    cachees = [(a, b, x) for a, b, x in vues if not {a - 1, a, b} & set(franches)]
    taux = (n - 1 - len(manque) - len(franches)) / (n - 1)
    for k in manque:
        print(f"  ⚠ coupe {k} → {k + 1} absente du tableau")
    for k in sans_accord:
        print(f"  ⚠ coupe {k} → {k + 1} : coupe franche sans l'accord de l'artiste")
    for a, b, x in cachees:
        print(f"  ⚠ {x:.2f} s ({'plan ' + str(b) + ' → ' + str(a) if a != b else 'dans le plan ' + str(a)}) : l'image saute d'un coup, et le tableau ne le dit pas")
    print(f"  → {taux:.0%} des coupes raccordées ({len(franches)} coupe(s) franche(s) au tableau, {len(vues)} vue(s) dans les images)" +
          ("" if taux >= OBJECTIF_RACCORDS and not manque else f"  ⚠ objectif {OBJECTIF_RACCORDS:.0%}"))
    return int(bool(manque or sans_accord or cachees or taux < OBJECTIF_RACCORDS))


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] not in ("sons", "raccords", "tout"):
        sys.exit(__doc__)
    if sys.argv[1] == "tout":
        r = sum(sons(i) + raccords(i) for i in livres())
    else:
        if len(sys.argv) < 3:
            sys.exit(__doc__)
        r = (sons if sys.argv[1] == "sons" else raccords)(sys.argv[2])
    sys.exit(1 if r else 0)
