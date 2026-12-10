# Un livre, une minute — storyboard et ateliers

Chaîne TikTok : un livre raconté en 60 secondes sur une illustration riso main levée animée.
Ce dépôt remplace l'artifact « Storyboard Un livre, une minute » (limité à 512 fichiers).

- **Le storyboard** : `index.html`, publié par GitHub Pages (un onglet par livre).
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

Dépendances : Python 3, Pillow, Playwright + Chrome/Chromium.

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
Pour retirer une retouche, sélectionne sa coupe et clique sur « Reset ».


## Ajuster et publier une coupe

Dans le storyboard, ouvre « Montage ». Fais défiler la timeline des
planches horizontalement, puis glisse la barre située au début de la planche.
Les flèches du clavier déplacent une barre sélectionnée. « Reset » rétablit la
coupe sélectionnée. La lecture reste accessible sur l’aperçu.

Les retouches sont conservées comme brouillon dans le navigateur.
« Publier sur GitHub » enregistre les coupes, les positions de sous-titres, les déplacements des bruitages et leurs états muets dans le fichier `coupes/<livre>.json`
sur `main`. Pour autoriser l’écriture au premier clic, crée un
[jeton GitHub à permissions fines](https://github.com/settings/personal-access-tokens/new)
pour le seul dépôt `pythogh/un-livre-une-minute`, avec la permission du dépôt
**Contents → Read and write**. Saisis-le dans le champ du storyboard. Le jeton
reste en mémoire dans cet onglet jusqu’à son rechargement. Après le déploiement
GitHub Pages, les autres appareils chargent les coupes depuis le dépôt.
Le minutage des mots reste dans `voix/`.

## Réutiliser les bruitages

Les enregistrements se trouvent dans [`sons/`](sons/) et leurs licences dans [`sons/SOURCES.md`](sons/SOURCES.md). Le storyboard et le bouton **Vidéo finale** utilisent les mêmes placements. Clique sur un haut-parleur au-dessus de la timeline pour couper ou réactiver le bruitage. Un haut-parleur barré indique un son coupé. Le repère ×4 commande les quatre détonations de la planche 21 de Camus. Ces choix s’appliquent à l’aperçu et à **Vidéo finale**. Enregistre-les sur GitHub avec le bouton du mode **Montage**.

Pour un nouveau livre, ajoute son identifiant (celui de `BOOKS` dans `index.html`) dans [`sons/placements.json`](sons/placements.json), sous `livres`. Référence les fichiers déjà présents par leur nom sans `.mp3`. Par exemple, pour faire claquer une porte 0,25 seconde après le début de la planche 12 :

```json
{"plan": 12, "son": "porte-claquee", "debut_s": 0.25, "gain_db": -10}
```

- `plan` est le numéro affiché sur le storyboard, à partir de 1.
- `debut_s` est le délai depuis le début de la planche. Pour synchroniser avec une image d’animation, remplace-le par `image`, numérotée à partir de 0. Le repère suit la planche si tu modifies une coupe.
- `gain_db` règle le volume du bruitage. Plus la valeur est négative, plus il est discret. Sans valeur, le niveau est de −16 dB.

Pour ajouter un enregistrement à la banque, dépose le MP3 dans `sons/` et indique sa source et sa licence dans `sons/SOURCES.md`. Si tu insères ou retires une planche, vérifie les numéros dans `placements.json`.

Dans **Montage**, glisse un haut-parleur horizontalement pour déplacer le bruitage. Les flèches déplacent un repère sélectionné par pas de 0,04 s, ou de 0,2 s avec Maj. Le repère ×4 conserve l’espacement entre les coups. Les nouveaux placements s’appliquent à l’aperçu et à l’export. Le bouton **Publier sur GitHub** enregistre aussi les déplacements, les sons coupés et les positions de sous-titres choisies dans le volet **Découpage**. Les modifications restent en brouillon dans le navigateur jusqu’à leur publication.

## Choisir une miniature

Ouvre **Miniature** pour sélectionner la **Planche**, régler la taille de l’accroche et vérifier l’aperçu. Les planches proposées par défaut pour les quatre premiers livres sont 20, 27, 23 et 6. **Télécharger** exporte le PNG. **Enregistrer** publie directement la miniature avec le même jeton que les coupes. Elle devient la couverture par défaut sur la page de garde. Les autres réglages en brouillon se publient depuis **Montage**.

## Régler les volumes

Dans le volet de droite, sous **Volumes**, règle séparément la voix, la musique et les bruitages. **Fondu de fin de la musique** définit la durée de la baisse de volume, de 0 à 20 secondes. Les niveaux et le fondu sont mémorisés par livre et utilisés dans l’aperçu et dans **Vidéo finale**. Pour les partager entre appareils, ouvre **Montage** puis clique sur **Publier sur GitHub**. La musique démarre à 14 % par défaut. Mets-la à 0 % pour la couper.

Musique de fond : [*Pavane Op. 50* de Gabriel Fauré, interprétée par Abydos_Music](https://pixabay.com/music/solo-piano-pavane-op-50-gabriel-faure-350779/).
