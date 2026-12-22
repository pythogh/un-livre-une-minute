# Dessiner un livre en affiche

Méthode pour tout livre, une fois le script validé et la voix calée. Pour corriger un livre déjà publié, le texte, la voix, le minutage, les sons et les coupes restent acquis.

1. **Lire** la fiche du livre, [style.md](style.md), [raccords.md](raccords.md), `affiches-kafka.jpg`, `raccords-kafka.jpg` et `affiches-dostoievski.jpg` dans `outils/bibliotheque/`, les phrases et leurs mots minutés (`voix/<slug>.timings.json`), et `montage.json`. Pour un livre déjà publié, ne pas ouvrir ses images à cette étape.
2. **Partir de la phrase.** Pour chaque phrase, chercher ce qu'on veut voir en l'entendant. Pour un livre déjà publié, n'ouvrir une ancienne planche que si l'on bloque sur ce plan ; en garder au mieux l'idée, jamais la composition.
3. **Proposer en texte** le découpage complet, sans rien dessiner : pour chaque plan, la phrase, l'idée unique, le cadrage, le mouvement ; pour chaque coupe, le raccord et le mot qui le déclenche, ou « coupe franche ». Lister les éléments récurrents et leur dessin unique. Repérer les plans qui reposaient sur un visage et leur trouver une ombre, un objet ou une trace. Attendre l'accord.
4. **Quatre plans pilotes**, dont un difficile et deux qui se suivent avec leur raccord animé. Attendre l'accord sur le style.
5. **Le reste par lots** d'environ dix plans, animés directement avec leurs raccords. Contrôler chaque raccord sur une planche contact (`planche()`), chercher les images figées, puis montrer une vidéo du lot avec la voix (`outils/scene.py` fait les deux).
6. **Passer dans le lecteur** : `python3 outils/decoupe.py <id> out/<dossier>`, réécrire les descriptions des plans et les positions `st` dans l'entrée, contrôler la lecture complète et la vignette de la page de garde (plan et image choisis dans `cover`), publier sur GitHub dès que c'est contrôlé, pour la relecture. Les images et l'entrée du livre changent ensemble : une planche publiée ailleurs que dans `img/<slug>/` ne se voit pas dans le lecteur.
7. **Mettre à jour la fiche** : décisions, raccords, commandes. Vérifier que chaque son correspond encore à l'image.

Garder le nombre de plans si possible. Sinon, modifier ensemble l'entrée, les voix et mots du minutage, les sons et les coupes, puis passer `--cle` à `decoupe.py`.

Écrire un seul script par lot dans `livres/<slug>/affiche/`, avec une fonction par plan et une fonction `dessin(t)` en temps absolu. Ne supprimer les anciens scripts du livre qu'après validation de l'épisode.

## Quand un plan est refusé

Ne pas retoucher : proposer deux idées différentes, l'une nouvelle, l'autre plus proche d'une image que l'artiste aime déjà. Corriger aussi les plans voisins si le raccord change.

## Économie

- Une conversation par livre. Grouper les remarques, puis corriger en une passe.
- Contrôler quelques instants (`instants=[…]`) avant un rendu complet. Ne recalculer que le passage modifié.
- Regarder une planche contact par lot plutôt que des images une à une.
