# 06 · Céline, Voyage au bout de la nuit

## Refonte en affiche (en cours)

État au 22 décembre 2026 : les 31 plans sont dessinés et animés, retours de l'artiste attendus. Repartie de zéro, sans les anciennes planches.

- **Voix** : à enregistrer (`voix/06-celine-voyage-au-bout-de-la-nuit.mp3`), puis à caler. Durées provisoires, celles du script. Script corrigé le 22 décembre : plan 10, « sans qu'il sache pourquoi » ; plan 18, « lui a compris que sa peau vaut mieux que ça ».
- **Parti pris** : la nuit est le café noir d'une tasse ; l'histoire en sort (1) et y revient (31). Rouge : la guerre. Bleu : Bardamu. Aucun portrait de face.
- **Palette** : bleu #3a7cb8, rouge #c8373a, papier #f5ecd9, noir #1d1a1f ; bleus foncés #275d90, #1b426b, #10263f ; rouge foncé #8a2230.
- **Raccords forts** : 1 → 2, le lac devient la tasse ; 7 → 9, la grosse caisse devient la lune ; 11 → 13, le képi saute et retombe.
- **À revoir** : 31 (il a l'air debout au bord de la tasse), 27 (geste trop petit), 10 (image vide), 20 et 21 (très courts).
- **Scripts** : `affiche/pilotes.py` (1, 2, 15, 30), `affiche/lot1.py` (3 à 13) et `affiche/lot2.py` (14 à 31, chaque plan en temps local, durées dans `DUREES`). Lancer depuis la racine avec `PYTHONPATH=outils python3 …`.
