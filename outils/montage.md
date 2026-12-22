# Utiliser le montage

## Pistes audio du montage

Sur la timeline, un clic lance la lecture à l'endroit exact du clic, pas au début du plan ; glisser parcourt les images. Au clavier et sur les cartes, on part du début du plan.

En mode « Montage », la timeline montre quatre pistes : Sons, Planches, Voix et Musique.
Chaque bruitage est un bloc à sa vraie durée : on le glisse pour le déplacer, on tire
ses bords pour le rogner et ses petits carrés pour régler les fondus. L'aimant colle
les blocs aux coupes et aux autres sons ; Alt le désactive. Un clic sélectionne le bloc ;
⌫ (ou Suppr) le retire, M le coupe, les flèches le déplacent.
La musique est un bloc du même type : ses fondus se règlent aussi sur la timeline, son volume dans le volet Sons.
Le rognage ne modifie aucun MP3 : `livres/<slug>/montage.json` garde, pour chaque son, `in` (début
rogné), `len` (durée gardée), `fi` et `fo` (fondus), et pour la musique un objet `music`
(`start`, `in`, `len`, `fi`). L'aperçu et l'export vidéo appliquent les mêmes réglages.

## Caméra par planche

Sur chaque carte du volet gauche, le bouton loupe règle la caméra de la planche :
aucun mouvement, zoom avant ou zoom arrière, une intensité en % et, au choix, une
courbe douce. Le mouvement dure tout le plan : à intensité égale, il est plus rapide
sur un plan court. Le bouton affiche le réglage (« +4 % », « −6 % ~ » pour une courbe douce).
L'intensité va de 1 à 50 % ; une planche activée part de 5 %.
`livres/<slug>/montage.json` garde un objet `cam` : `{"<plan>": {"d": "in" | "out", "a": 4, "e": true}}`.
Les anciens réglages `zoomPlans` et `zoomIntensity` sont repris automatiquement en zoom avant.

## Publier les réglages depuis le storyboard

Les changements effectués dans le storyboard sont conservés dans le navigateur.
Le bouton **Publier sur GitHub** les enregistre dans `livres/<slug>/montage.json` pour
que les autres appareils les retrouvent après le déploiement GitHub Pages.

Au premier enregistrement, crée un
[jeton GitHub à permissions fines](https://github.com/settings/personal-access-tokens/new)
limité au dépôt `pythogh/un-livre-une-minute`, avec la permission
**Contents → Read and write**. Saisis-le dans le storyboard. Il reste en
mémoire dans l’onglet jusqu’à son rechargement.

## Réglages par épisode

Le fichier `livres/<slug>/montage.json` contient les réglages publiés du livre. Les brouillons restent dans le navigateur jusqu’à publication. Le champ `da` contient les réglages du volet « Image » (couleur, matière, lumière, profondeur, secousse), propres au livre. Sans version publiée, le lecteur part de l'objet `fx` de l'entrée du livre. Sa présence active aussi la matière « affiche » : les textures de `img/matiere/`, créées par `outils/textures.py`, sont posées en direct dans l'aperçu et dans l'export. Les curseurs « Impression » réimpriment l'image elle-même (WebGL, `creerPresse`) : séparation en trois encres, les couleurs `or` et `gr` du livre et le noir, puis décalage, trame, bavure et contours propres à chaque plaque ; les images du livre sont alors livrées sans grain ni gaufrage. Les raccords sont dans les dessins : le lecteur ne fait que des coupes franches. Les coupes utilisent des indices à partir de zéro, en secondes depuis le début de la voix. Le lecteur vérifie le texte associé avant d’appliquer une coupe.

Pour un nouveau livre, créer ce fichier avec `{"version":1,"cuts":{}}` ou laisser le bouton de publication le créer. Les sons sources et leurs placements initiaux restent dans `sons/`. Renommer le dossier complet si le nom du livre change.
