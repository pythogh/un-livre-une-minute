# Un livre, une minute — storyboard et ateliers

## Reprendre un épisode

Ouvrir ce dépôt dans Codex sur la branche principale. Pour le livre en cours, lire **[Livre 4 · décisions et prochaine étape](livres/04-dostoievski-crime-et-chatiment/README.md)**. Voici la [référence visuelle des trois premiers livres](outils/bibliotheque/direction.jpg).

Le [skill du projet](.agents/skills/un-livre-une-minute/SKILL.md) et les [instructions de démarrage](AGENTS.md) sont versionnés ici. Aucune installation de skill sur le Mac n’est nécessaire. Depuis la racine, vérifier la reprise avec `python outils/reprise.py`. Pour le rendu local ou distant, utiliser Python 3.12 et `python -m pip install -r outils/requirements-v4.txt`, puis le [guide v4](outils/V4.md).


Chaîne TikTok : un livre raconté en 60 secondes sur une illustration riso main levée animée.
Ce dépôt remplace l'artifact « Storyboard Un livre, une minute » (limité à 512 fichiers).

- **Le storyboard** : `index.html`, publié par GitHub Pages. Choisis un livre sur la page de garde ou utilise les flèches dans le storyboard.
- **Un nom commun par livre** : `<N°>-<nom de l'auteur>-<titre entier>`, sans accents, mots séparés par des tirets
  (ex. `02-camus-l-etranger`, calculé par `book.slug`). Il sert partout : voix, images, dossier.
- **Les images des plans** : `img/<N°>-<auteur>-<titre>/<N°>-<auteur>-<titre>-pNN_<image>.jpg`, NN = numéro du plan
  dans le découpage (ex. `img/02-camus-l-etranger/02-camus-l-etranger-p05_0.jpg`). Dans les données, le champ img du
  plan vaut `02-camus-l-etranger/02-camus-l-etranger-p05` (`book.img_name`). Le script de dessin passe
  `book=<slug>` à `make_plans`, qui range les images au bon endroit. Si un plan est inséré dans le découpage, les
  plans suivants changent de numéro : renommer leurs images et leurs champs img.
- **Les outils communs** : `outils/riso.py` (moteur de dessin), `outils/render.py` (SVG → images), `outils/book.py` (minutage, entrée du storyboard).
- **Les voix off** : `voix/<N°>-<auteur>-<titre>.mp3` (par exemple `voix/02-camus-l-etranger.mp3`).
- **Un dossier par livre** : `livres/<N°>-<auteur>-<titre>/`, avec le script qui dessine tous ses plans
  (`livres/<N°>-<auteur>-<titre>/<N°>-<auteur>-<titre>.py`).

## Règles pour publier (toutes les conversations)

1. `git pull --rebase` juste avant de modifier quoi que ce soit.
2. Ne toucher qu'à **son** livre : son entrée dans `index.html` (une ligne par livre, via `python outils/book.py add index.html livre.json <id>`), ses images `img/<N°>-<auteur>-<titre>/`, son dossier `livres/…`.
   Jamais les images, l'entrée ni le dossier d'un autre livre.
3. Une modification du code commun de la page ou des outils se fait dans un commit à part, avec un message clair.
4. `git push` ; en cas de refus, `git pull --rebase` puis on repousse. Ne jamais forcer (`--force`).
5. Rien n'est partagé d'un livre à l'autre (personnages, décors, objets) : seul le moteur est commun.

## Lancer un script de livre

Depuis la racine du dépôt :

```
python livres/02-camus-l-etranger/02-camus-l-etranger.py --brouillon c5 c6   # mise au point, planche out/brouillon.jpg
python livres/02-camus-l-etranger/02-camus-l-etranger.py c5 c6               # rendu définitif dans img/
```

Dépendances : Python 3, Pillow, Playwright + Chrome/Chromium ; shapely pour les fonctions v2 du moteur (`pip install shapely`).

## Calage automatique de la voix off

Avec Python, FFmpeg et `stable-ts` installés, lance depuis la racine du dépôt :

```sh
python -m pip install stable-ts
python outils/align_voice.py 02-camus-l-etranger
```

Le script aligne le texte du storyboard sur le MP3 et écrit
`voix/02-camus-l-etranger.timings.json`. Les mots que la transcription n'a pas reconnus sont réécoutés dans des
extraits courts, entre des mots déjà calés. Le script signale les repères encore
incertains. Publie le fichier de minutage avec la voix off. Régénère-le après une modification du texte ou du MP3.

Le storyboard lit ces timings dans l'aperçu et dans l'export vidéo. Il en déduit
les coupes des plans parlés et répartit les plans muets dans les silences
disponibles. « Montage » garde le calage manuel à disposition.
Toute correction manuelle déjà enregistrée a priorité sur les coupes automatiques.

## Pistes audio du montage

En mode « Montage », la timeline montre quatre pistes : Sons, Planches, Voix et Musique.
Chaque bruitage est un bloc à sa vraie durée : on le glisse pour le déplacer, on tire
ses bords pour le rogner et ses petits carrés pour régler les fondus. L'aimant colle
les blocs aux coupes et aux autres sons ; Alt le désactive. Un clic sélectionne le bloc ;
⌫ (ou Suppr) le retire, M le coupe, les flèches le déplacent.
La musique est un bloc du même type : ses fondus se règlent aussi sur la timeline, son volume dans le volet Sons.
Le rognage ne modifie aucun MP3 : `coupes/<livre>.json` garde, pour chaque son, `in` (début
rogné), `len` (durée gardée), `fi` et `fo` (fondus), et pour la musique un objet `music`
(`start`, `in`, `len`, `fi`). L'aperçu et l'export vidéo appliquent les mêmes réglages.

## Caméra par planche

Sur chaque carte du volet gauche, le bouton loupe règle la caméra de la planche :
aucun mouvement, zoom avant ou zoom arrière, une intensité en % et, au choix, une
courbe douce. Le mouvement dure tout le plan : à intensité égale, il est plus rapide
sur un plan court. Le bouton affiche le réglage (« +4 % », « −6 % ~ » pour une courbe douce).
L'intensité va de 1 à 50 % ; une planche activée part de 5 %.
`coupes/<livre>.json` garde un objet `cam` : `{"<plan>": {"d": "in" | "out", "a": 4, "e": true}}`.
Les anciens réglages `zoomPlans` et `zoomIntensity` sont repris automatiquement en zoom avant.

## Publier les réglages depuis le storyboard

Les changements effectués dans le storyboard sont conservés dans le navigateur.
Le bouton **Publier sur GitHub** les enregistre dans `coupes/<livre>.json` pour
que les autres appareils les retrouvent après le déploiement GitHub Pages.

Au premier enregistrement, crée un
[jeton GitHub à permissions fines](https://github.com/settings/personal-access-tokens/new)
limité au dépôt `pythogh/un-livre-une-minute`, avec la permission
**Contents → Read and write**. Saisis-le dans le storyboard. Il reste en
mémoire dans l’onglet jusqu’à son rechargement.
