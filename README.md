# Un livre, une minute — storyboard et ateliers

Chaîne TikTok : un livre raconté en 60 secondes sur une illustration riso main levée animée.
Ce dépôt remplace l'artifact « Storyboard Un livre, une minute » (limité à 512 fichiers).

- **Le storyboard** : `index.html`, publié par GitHub Pages (un onglet par livre).
- **Les images des plans** : `img/<préfixe><plan>_<image>.jpg` (préfixes : `p` Kafka, `c` Camus, `h` Le Horla).
- **Les outils communs** : `outils/riso.py` (moteur de dessin), `outils/render.py` (SVG → images), `outils/book.py` (minutage, entrée du storyboard).
- **Les voix off** : `voix/<N°>-<auteur>-<titre>.mp3` (par exemple `voix/02-camus-l-etranger.mp3`).
- **Un dossier par livre** : `livres/<N°>-<auteur>-<titre>/`, avec le script qui dessine tous ses plans.

## Règles pour publier (toutes les conversations)

1. `git pull --rebase` juste avant de modifier quoi que ce soit.
2. Ne toucher qu'à **son** livre : son entrée dans `index.html` (une ligne par livre, via `python outils/book.py add index.html livre.json <id>`), ses images `img/<préfixe>*`, son dossier `livres/…`.
   Jamais les images, l'entrée ni le dossier d'un autre livre.
3. Une modification du code commun de la page ou des outils se fait dans un commit à part, avec un message clair.
4. `git push` ; en cas de refus, `git pull --rebase` puis on repousse. Ne jamais forcer (`--force`).
5. Rien n'est partagé d'un livre à l'autre (personnages, décors, objets) : seul le moteur est commun.

## Lancer un script de livre

Depuis la racine du dépôt :

```
python livres/02-camus-etranger/camus_etranger.py --brouillon c5 c6   # mise au point, planche out/brouillon.jpg
python livres/02-camus-etranger/camus_etranger.py c5 c6               # rendu définitif dans img/
```

Dépendances : Python 3, Pillow, Playwright + Chrome/Chromium.
