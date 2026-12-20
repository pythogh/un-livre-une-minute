# Utiliser le montage

## Pistes audio du montage

En mode « Montage », la timeline montre quatre pistes : Sons, Planches, Voix et Musique.
Chaque bruitage est un bloc à sa vraie durée : on le glisse pour le déplacer, on tire
ses bords pour le rogner et ses petits carrés pour régler les fondus. L'aimant colle
les blocs aux coupes et aux autres sons ; Alt le désactive. Un clic sélectionne le bloc ;
⌫ (ou Suppr) le retire, M le coupe, les flèches le déplacent.
La musique est un bloc du même type : ses fondus se règlent aussi sur la timeline, son volume dans le volet Sons.
Le rognage ne modifie aucun MP3 : `coupes/<id>.json` garde, pour chaque son, `in` (début
rogné), `len` (durée gardée), `fi` et `fo` (fondus), et pour la musique un objet `music`
(`start`, `in`, `len`, `fi`). L'aperçu et l'export vidéo appliquent les mêmes réglages.

## Caméra par planche

Sur chaque carte du volet gauche, le bouton loupe règle la caméra de la planche :
aucun mouvement, zoom avant ou zoom arrière, une intensité en % et, au choix, une
courbe douce. Le mouvement dure tout le plan : à intensité égale, il est plus rapide
sur un plan court. Le bouton affiche le réglage (« +4 % », « −6 % ~ » pour une courbe douce).
L'intensité va de 1 à 50 % ; une planche activée part de 5 %.
`coupes/<id>.json` garde un objet `cam` : `{"<plan>": {"d": "in" | "out", "a": 4, "e": true}}`.
Les anciens réglages `zoomPlans` et `zoomIntensity` sont repris automatiquement en zoom avant.

## Publier les réglages depuis le storyboard

Les changements effectués dans le storyboard sont conservés dans le navigateur.
Le bouton **Publier sur GitHub** les enregistre dans `coupes/<id>.json` pour
que les autres appareils les retrouvent après le déploiement GitHub Pages.

Au premier enregistrement, crée un
[jeton GitHub à permissions fines](https://github.com/settings/personal-access-tokens/new)
limité au dépôt `pythogh/un-livre-une-minute`, avec la permission
**Contents → Read and write**. Saisis-le dans le storyboard. Il reste en
mémoire dans l’onglet jusqu’à son rechargement.
