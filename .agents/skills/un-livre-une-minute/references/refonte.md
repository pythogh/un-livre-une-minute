# Refaire un livre déjà publié en affiche

Le texte, la voix, le minutage, les sons et les coupes sont acquis. On refait toute l'image.

1. **Lire** la fiche du livre, [style.md](style.md), [raccords.md](raccords.md), `outils/bibliotheque/affiches.jpg`, les phrases et leurs mots minutés (`voix/<slug>.timings.json`), et `montage.json`. Regarder quelques images publiées pour connaître l'histoire racontée, pas pour les copier.
2. **Proposer en texte** le découpage complet, sans rien dessiner : pour chaque plan, la phrase, l'idée unique, le cadrage, le mouvement ; pour chaque coupe, le raccord et le mot qui le déclenche, ou « coupe franche ». Lister les éléments récurrents et leur dessin unique. Repérer les plans qui reposaient sur un visage et leur trouver une ombre, un objet ou une trace. Attendre l'accord.
3. **Quatre plans pilotes**, dont un difficile et deux qui se suivent avec leur raccord animé. Attendre l'accord sur le style.
4. **Le reste par lots** d'environ dix plans, animés directement avec leurs raccords. Contrôler chaque raccord sur une planche contact (`planche()`), puis montrer une vidéo du lot avec la voix.
5. **Passer dans le lecteur** : `python3 outils/decoupe.py <id> out/<dossier>`, contrôler la lecture complète dans un navigateur, publier sur demande. Les images et l'entrée du livre changent ensemble : une planche publiée ailleurs que dans `img/<slug>/` ne se voit pas dans le lecteur.
6. **Mettre à jour la fiche** : décisions, raccords, commandes. Vérifier que chaque son correspond encore à l'image.

Garder le nombre de plans si possible. Sinon, modifier ensemble l'entrée, les voix et mots du minutage, les sons et les coupes, puis passer `--cle` à `decoupe.py`.

Écrire un seul script par lot dans `livres/<slug>/affiche/`, avec une fonction par plan et une fonction `dessin(t)` en temps absolu. Ne supprimer les anciens scripts du livre qu'après validation de l'épisode.

## Économie

- Une conversation par livre. Grouper les remarques, puis corriger en une passe.
- Contrôler quelques instants (`instants=[…]`) avant un rendu complet. Ne recalculer que le passage modifié.
- Regarder une planche contact par lot plutôt que des images une à une.
