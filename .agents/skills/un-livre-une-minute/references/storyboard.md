# Storyboard et livraison

Le storyboard publié vient de `index.html` dans `pythogh/un-livre-une-minute`. Vérifier le README et le lecteur de la branche courante.

## Fichiers d'un livre

**Titre du bandeau** : toujours entier et sur une ligne. S'il est long, le lecteur réduit la police (`tiSize` dans `index.html`), à l'écran, sur la page d'accueil et dans la vidéo exportée. Ne jamais abréger un titre ni le laisser déborder.

`book.slug(entry)` donne le nom commun : numéro sur deux chiffres, nom de famille, titre entier, sans accents.

| Quoi | Où |
| --- | --- |
| Épisode en affiche | `livres/<slug>/affiche/` pour les scripts, une séquence à 15 images/s en temps de voix dans `out/`, puis `python3 outils/decoupe.py <id> out/<dossier>` (images, entrée du livre, coupes publiées respectées). Réglages d'image de départ dans `fx`, version publiée dans le champ `da` de `montage.json` |
| Ancienne maquette : script de dessin | `livres/<slug>/<slug>.py` — clés internes `r1`, `r2`… = numéro du plan |
| Images | `img/<slug>/<slug>-pNN_<k>.jpg`, produites par `make_plans(P, "out", "img", book=slug)` ; champ img du plan = `book.img_name(entry, n)` |
| Entrée du storyboard | une ligne par livre dans `index.html` : `python3 outils/book.py list index.html`, puis `python3 outils/book.py add index.html livre.json <id>` |
| Voix off et minutage | `voix/<slug>.mp3`, `voix/<slug>.timings.json` |
| Réglages publiés depuis la page | `livres/<slug>/montage.json` (coupes et corrections de montage) |
| Bruitages | `sons/*.mp3` (banque CC0, sources dans `sons/SOURCES.md`), placements dans `sons/placements.json` sous la clé du livre : `{"plan", "son", "image" ou "debut_s", "gain_db", "duree_s", "fondu_entree_s", "fondu_sortie_s"}` ; règles dans [sons.md](sons.md) |

Format d'un plan : `[durée, voix, description, img, n, kind, seq, anim, st]` — `seq` = seuils en secondes d'une
révélation, `anim` = `loop` ou `once`, `st` = `bas`, `haut` ou `sans`. Le champ `hook` du livre sert uniquement à la
miniature. `col.au` et `col.st` reprennent par défaut la couleur du nom sur la couverture ; sans `st`, le lecteur prend `or`.

## Calage de la voix

Calage automatique : `python outils/align_voice.py <slug>` (Python, FFmpeg et `stable-ts`) aligne le texte du storyboard
sur le MP3 et écrit `voix/<slug>.timings.json` ; publier ce fichier avec la voix, le régénérer après toute modification du
texte ou du MP3. La page en déduit les coupes des plans parlés et place les plans muets dans les silences. « Montage » permet
de corriger à la main ; une correction enregistrée l'emporte sur le calage automatique. Adapter ensuite les images au
rythme réel (un plan deux fois plus long peut demander plus d'images ou une variante).

## Vérifier le montage

- Lire les durées **après** calage et corrections. Dans le lecteur testé, `once` répartit les images sur le plan et prend priorité sur `seq`. Pour une révélation à seuils, vérifier la branche `frameFor` utilisée. Préserver les sous-titres et le champ `st`.
- Après suppression ou fusion, établir la correspondance ancien → nouveau. Répercuter la durée, les voix et mots alignés, les fichiers, les coupes, les sons et les références de miniature. Vérifier les indices dans chaque format. Contrôler aussi les sons liés à une image si le nombre d’images change.
- Vérifier les fichiers de 0 à `n-1`, la première et la dernière image, la durée totale et le passage au plan suivant. Comparer les autres entrées du catalogue avant et après.
- Sous-titres toujours horizontaux, dans la page comme dans l'export. Un guillemet ou un signe de ponctuation (» ? ! : ;) ne passe jamais seul à la ligne.
- Pop-up du lecteur : une seule marge (`--marge` dans `index.html`) pour le titre, la croix et le contenu, en haut, en bas et sur les côtés. Toute nouvelle pop-up reprend `th-head`, `dialog-body` et `th-actions`, sans marge à elle ; une confirmation passe par `confirmer()`, jamais par la fenêtre du navigateur.
- Cartes du volet de gauche : toutes à la même hauteur, dans tous les livres. La phrase occupe toujours la place de deux lignes, même courte ; un texte plus long se lit en entier au survol.
- Tester avec la voix chargée puis en cours de chargement. Cliquer sur une carte intermédiaire et sur la timeline, avancer, revenir, glisser, mettre en pause et reprendre. Carte, curseur, image, son et sous-titres doivent rester synchronisés. Si la lecture repart à zéro en local, vérifier la prise en charge des requêtes HTTP partielles ou le chargement du MP3 en Blob.

## Export

« Miniature » exporte un moment choisi sur la bande de la vidéo, avec l’accroche. Le choix est gardé dans `cover` : `plan` (à partir de 0), `image` (numéro de l’image dans le plan ; sans elle, la dernière), `hook` et `size`. Le revérifier si le nombre d’images du plan change. L’accroche est posée dans le bas de l’image (zone que TikTok ne recadre pas), avec un style au choix dans la fenêtre (« Style de l’accroche ») : page arrachée en EB Garamond, la même avec la chute surlignée en sable (`#e6d6a6`), fiche d’emprunt tapée à la machine (numéro de l’épisode en haut), ou pastille ronde de libraire. Le style est le même pour tous les livres et gardé dans le navigateur, pas dans le livre ; chaque phrase va à la ligne. Sous le style, « Description TikTok » propose le texte à copier dans la légende : pour chaque nouveau livre, ajouter sa ligne dans `DESCS` (index.html), en deux temps. D’abord « À retenir : » et une idée propre à ce livre, en une ou deux phrases, jamais une morale qui irait à cent autres, et qui ne répond pas à la question finale ; puis le titre, l’auteur, l’année et un petit fait vérifié. Cette idée reste dans la description, elle n’est pas dite dans la voix. Dessous, « Hashtags TikTok » propose les hashtags de la vidéo, à copier dans la légende : pour chaque nouveau livre, ajouter sa ligne dans `TAGS` (index.html), cinq hashtags dans cet ordre : `#booktokfrance`, le genre ou la niche (`#litteratureclassique`, `#dystopie`, `#theatre`), l’auteur, le titre, un thème ou un public précis (`#bacdefrancais` pour un livre étudié au lycée) ; `#unlivreuneminute` s’ajoute tout seul. Pas de hashtags génériques (`#fyp`, `#pourtoi`). « Vidéo finale » exporte en temps réel, onglet au premier
plan, en 1080 × 1920, avec voix, bruitages, matière et sous-titres selon le choix de l’artiste (MP4 ou WebM selon le
navigateur). Inscrire les réglages artistiques propres à un épisode dans la fiche de ce livre.

## Publication

À la fin de chaque étape terminée et contrôlée, sans attendre de demande : l'artiste relit sur GitHub (consigne du 22 décembre 2026). Vérifier les changements locaux, `git pull --rebase` juste avant l'intégration, contrôler
le diff et ne publier que les fichiers du livre (script, images, entrée, voix, minutage, coupes, placements de sons). Tester
l'onglet, la lecture, les sous-titres et la console avec Playwright. Si le distant a avancé, synchroniser puis retester ; en
cas de conflit, préserver les travaux et le signaler. Après `git push`, comparer le commit distant à `HEAD`. Distinguer dépôt mis à jour et page déployée. Jamais de push forcé. Un changement commun (page, outils) va dans
un commit distinct.

Au stade convenu, reporter la fiche, les citations et le script dans le
document de méthode et donner la ligne à jour du catalogue des épisodes. Si l’accès manque, fournir
les changements à intégrer.
