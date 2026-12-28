# Le lecteur et la publication

Page technique : `index.html`, publié par GitHub Pages.

## Les fichiers d'un livre

`book.slug(entry)` donne le nom commun : numéro sur deux chiffres, nom de famille, titre entier, sans accents.

| Quoi | Où |
| --- | --- |
| Images | `img/<slug>/<slug>-pNN_<k>.webp`, produites par `outils/decoupe.py` (WebP qualité 82 ; plus de JPG dans `img/`) |
| Entrée du livre | une ligne dans `index.html` : `python3 outils/book.py list index.html`, puis `python3 outils/book.py add index.html livre.json <id>` |
| Voix et minutage | `voix/<slug>.mp3`, `voix/<slug>.timings.json` |
| Réglages de l'artiste | `livres/<slug>/montage.json` : coupes, sons, image (`da`). Ne jamais écraser |
| Bruitages | `sons/*.mp3` et `sons/placements.json`, posés par l'artiste |

Un plan : `[durée, voix, description, img, n, kind, seq, anim, st]`. `anim` : `loop` ou `once` (prioritaire sur `seq`) ; `st` : `bas`, `haut` ou `sans`. Réglages d'image de départ : `fx`. `col.au` et `col.st` reprennent la couleur du nom sur la couverture.

## Caler la voix

`python outils/align_voice.py <slug>` (FFmpeg et `stable-ts`) écrit le minutage. Le refaire si le texte ou le MP3 change. Une correction faite dans la page l'emporte sur le calage.

## Vérifier

- Après une suppression ou une fusion de plans : durée, voix, mots, images, coupes, sons et miniature changent ensemble. Les autres livres ne bougent pas.
- Lire l'épisode en entier ; cliquer sur une carte et sur la timeline, avancer, reculer, mettre en pause : image, voix et sous-titres restent ensemble.
- Auteur et titre du bandeau entiers, sur une ligne : le lecteur réduit la police. Ils sont à 10 % des bords.
- Les vidéos sortent sur TikTok et sur YouTube Shorts. Leurs écrans sont plus étroits que la vidéo et coupent 4 à 5 % de l'image à gauche et à droite. Les icônes couvrent les 13 % de droite sur la moitié basse ; le nom du compte et la légende couvrent les 10 % du bas. Rien d'important dans ces zones. Le téléphone du lecteur montre ce cadrage ; le réglage « Mockup » (Aucun, TikTok, YouTube) pose les icônes.
- Sous-titres horizontaux ; jamais une ponctuation seule à la ligne.
- Pop-up : une seule marge (`--marge`), avec `th-head`, `dialog-body`, `th-actions` ; confirmations par `confirmer()`. Cartes de gauche toutes à la même hauteur.

## Miniature et TikTok

- **Miniature** : `cover` (`plan` à partir de 0, `image`, `hook`, `size`). À revérifier si le nombre d'images change. L'accroche n'apparaît que là, jamais dans la vidéo.
- **Description** (`DESCS`) : commencer directement par une idée propre à ce livre (sans « À retenir : »), qui ne répond pas à la question finale ; puis titre, auteur, année et un petit fait vérifié.
- **Hashtags** (`TAGS`) : cinq, dans cet ordre : `#booktokfrance`, le genre, l'auteur, le titre, un thème ou un public. Jamais `#fyp` ni `#pourtoi`.
- **Vidéo finale** : 1080 × 1920, 30 images par seconde, calculée image par image ; l'onglet peut être caché, mais pas fermé. Sans encodeur H.264 ou AAC dans le navigateur, la page revient à l'enregistrement en temps réel, onglet affiché.

## Publication

À la fin de chaque étape contrôlée, sans attendre de demande : l'artiste relit en ligne.

1. `git pull --rebase`, puis relire le diff : seulement les fichiers du livre. Un changement commun va dans un commit à part.
2. Tester l'onglet, la lecture et la console avec Playwright.
3. `git push`, jamais forcé, puis comparer le commit distant à `HEAD`. En cas de conflit, garder le travail des autres et le signaler.
4. Vérifier que la page est déployée, pas seulement le dépôt.

## Retrouver une ancienne version

L'historique garde les images des 3 dernières versions de chaque livre (ménages du 24 et du 27 décembre 2026). Tout le reste est dans le dépôt privé [un-livre-une-minute-archive](https://github.com/pythogh/un-livre-une-minute-archive) : la branche `main` jusqu'au 24 décembre, la branche `sauvegarde-2026-12-27` jusqu'au 27, avec les images JPG d'avant le passage au WebP. Ne rien y publier d'autre qu'une sauvegarde demandée. Une copie du dépôt téléchargée avant le 27 décembre 2026 est périmée : la jeter et retélécharger, sinon elle remet les anciennes images en ligne.
