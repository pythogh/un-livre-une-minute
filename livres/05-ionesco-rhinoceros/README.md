# 05 · Ionesco, Rhinocéros

Aussi dans ce dossier : [découpage](decoupage.md) · [raccords](raccords.md) · [refus](refus.md) · [historique](historique.md) (anciennes versions, à ne pas lire pour reprendre).

## État

État au 25 décembre 2026 : version 10 en ligne, en relecture. Refaits : pigeons (3), raccords 5/6, 9/10 et 17/18, décor du 15, escalier du 16. La place n'apparaît plus au 6 : tout se passe à la terrasse.

**À décider** : le plan 15. Deux propositions en images fixes, `propositions/15.jpg` : A, l'encre ; B, la déchirure. Dessinées par `affiche/pistes_15.py` (`mate()` enlève le relief sur le papier). L'ancien 15 reste en ligne jusqu'au choix.

**À décider** : le plan 14. Deux propositions en images fixes, `propositions/14-a.jpg` (la grande salle) et `14-b.jpg` (derrière le journal), dessinées par `affiche/pistes_14.py`. L'ancien 14 reste en ligne, dans le nouveau décor, jusqu'au choix. Ensuite : l'animer avec ses raccords 13/14 et 14/15.

**À demander** : d'autres passages vont encore jusqu'à une image presque vide (7/8, 15/16, 19/20, 25/26, 26/27, 29/30).

- **Acquis** : texte, voix (72,2 s), minutage. Les plans 7 et 17 n'ont qu'environ 0,3 s.
- **Parti pris** : la ville est rouge et devient jaune ; le dernier rouge est Bérenger et son écharpe (`echarpe()`, son seul signe, du 1 au 32). Le troupeau va vers la droite, Bérenger vers la gauche. Le 32 revient à la fenêtre du 1.
- **Palette** : rouge #b8321e, jaune #e3db1c, papier #f5ecd9, noir #221813 ; rouges foncés #8f2415, #651a10, #3f130d ; jaunes foncés #c2b417, #8f8412. « Verdit » (22) : olive #5c560f.
- **Dessins uniques** : `commun.py` (buste qui devient rhinocéros, tête, rhinocéros entier en noir ou en couleur). Jamais rien de pointu dans les cheveux de Bérenger : cela se lit comme une corne.
- **Volume** : `prisme()` pour le bois qui casse, `feuille()` pour le journal, `nappe()` pour la table de la terrasse, `fondues()` pour deux ombres qui se rejoignent, `tete_tourne()` pour passer de face à profil.
- **Ni mains ni doigts**, dans aucun plan. Un personnage se montre en buste de profil, en ombre ou de dos ; pas de bras articulé visible. `souple()` donne une silhouette d'un seul tenant, `verre3d()` un verre en volume.
- **Déjà là** : la bouteille (4), l’affiche roulée (10), la porte entrouverte (21) et le miroir (27) sont dans l’image avant de servir ; le soleil du 23 naît de la lampe.
- **Raccords** : le tableau est dans [raccords](raccords.md). Ce qui est commun reste en place ; pas de zoom jusqu'à un aplat vide.
- **Lecture continue** (`continu` dans `index.html`) : l'image ne se fige plus aux coupes. La garder.
- **Pattes** : à l'appui, le pied recule de 47 unités par radian ; la phase d'une bête vaut donc distance / (47 × échelle), sinon elle glisse.
- **Sous-titres** : en bas partout ; ils couvrent l'image de 880 à 1040 environ. L'action se joue au-dessus.

| Script (`affiche/`) | Plans |
| --- | --- |
| `pilotes.py` | 1, 2, 31 ; pliage du journal |
| `lot1.py` | 3 à 9 ; pigeons, terrasse, rhinocéros, rue, chat |
| `lot2.py` | recul du 9 vers le 10, puis 10 à 15 ; affiches, logicien, Botard |
| `bureau.py` | le décor des 14 et 15 ; archive, fenêtre, bureau, machine, piles |
| `lot3.py` | 16 à 24 ; escalier, Madame Bœuf, rue, ombre de Jean (21 à 23, une seule scène), porte |
| `lot4.py` | 25 à 32 ; troupeau, Daisy, miroir, fenêtre finale |
| `episode.py` | l'épisode entier ; c'est lui qu'on lance |

```sh
PYTHONPATH=outils python3 livres/05-ionesco-rhinoceros/affiche/episode.py            # environ 4 min
PYTHONPATH=outils python3 livres/05-ionesco-rhinoceros/affiche/episode.py 34.8 41    # un passage
python3 outils/decoupe.py rhinoceros out/rhino-episode
```

**Œuvre protégée** : deux citations courtes, le syllogisme du Logicien et « Je ne capitule pas ! ».
