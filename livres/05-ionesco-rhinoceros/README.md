# 05 · Ionesco, Rhinocéros

## Refonte en affiche (en cours)

État au 22 décembre 2026 : les 32 plans sont animés, avec raccords et bruitages. Version 8 en ligne, en relecture.

- **Acquis** : texte, voix (72,2 s), minutage. Les plans 7 et 17 n'ont qu'environ 0,3 s.
- **Parti pris** : la ville est rouge et devient jaune ; le dernier rouge est Bérenger et son écharpe (`echarpe()`, son seul signe, du 1 au 32). Le troupeau va vers la droite, Bérenger vers la gauche. Le 32 revient à la fenêtre du 1.
- **Palette** : rouge #b8321e, jaune #e3db1c, papier #f5ecd9, noir #221813 ; rouges foncés #8f2415, #651a10, #3f130d ; jaunes foncés #c2b417, #8f8412. « Verdit » (22) : olive #5c560f.
- **Dessins uniques** : `commun.py` (buste qui devient rhinocéros, tête, rhinocéros entier en noir ou en couleur). Jamais rien de pointu dans les cheveux de Bérenger : cela se lit comme une corne.
- **Volume** : `prisme()` pour le bois qui casse, `feuille()` pour le journal, `nappe()` pour la table de la terrasse, `fondues()` pour deux ombres qui se rejoignent, `tete_tourne()` pour passer de face à profil.
- **Ni mains ni doigts**, dans aucun plan. Un personnage se montre en buste de profil, en ombre ou de dos ; pas de bras articulé visible. `souple()` donne une silhouette d'un seul tenant, `verre3d()` un verre en volume.
- **Déjà là** : la bouteille (4), l’affiche roulée (10), la porte entrouverte (21) et le miroir (27) sont dans l’image avant de servir ; le soleil du 23 naît de la lampe.
- **Raccords** : aucune coupe franche dans l'épisode ; chaque passage est un mouvement de caméra ou une masse qui remplit l'image (voir la note de reprise). On accélère avant le plein écran, on ralentit après.
- **Pattes** : à l'appui, le pied recule de 47 unités par radian ; la phase d'une bête vaut donc distance / (47 × échelle), sinon elle glisse.
- **Sous-titres** : en bas partout ; ils couvrent l'image de 880 à 1040 environ. L'action se joue au-dessus.

| Script (`affiche/`) | Plans |
| --- | --- |
| `pilotes.py` | 1, 2, 31 ; pliage du journal |
| `lot1.py` | 3 à 9 ; terrasse, Jean en ombre, place, chat |
| `lot2.py` | 10 à 15 ; affiches, logicien, Botard |
| `lot3.py` | 16 à 24 ; escalier, Madame Bœuf, rue, ombre de Jean (21 à 23, une seule scène), porte |
| `lot4.py` | 25 à 32 ; troupeau, Daisy, miroir, fenêtre finale |
| `episode.py` | l'épisode entier ; c'est lui qu'on lance |

```sh
PYTHONPATH=outils python3 livres/05-ionesco-rhinoceros/affiche/episode.py            # environ 4 min
PYTHONPATH=outils python3 livres/05-ionesco-rhinoceros/affiche/episode.py 34.8 41    # un passage
python3 outils/decoupe.py rhinoceros out/rhino-episode
```

La suite décrit la première version de l'épisode, gardée pour les décisions.

## Repères graphiques

Encres rouge brique #b8321e et jaune rhinocéros #e3db1c. Ombre des stickers `#2b1809`.

Le jaune, c'est la rhinocérite : qui cède prend du jaune ; bérenger jamais ; rhinocéros en tissu cousu.

**Ionesco, Rhinocéros** — ambiance : absurde et comique au début, puis contagion, malaise, solitude. Décor : place
de province un dimanche à midi (terrasse, épicerie, clocher), bureau des éditions juridiques et escalier défoncé,
chambre de Jean, chambre barricadée de Bérenger. Objets : verre d'alcool, chapeau et gants de Jean, corne (d'abord
une bosse au front), journal des « chiens écrasés », miroir. Personnages : Bérenger (profil, chapeau sur les yeux,
cravate rouge de travers), Jean (haut-de-forme, redingote, gants, canne), le Logicien, le Vieux Monsieur, Botard,
Madame Bœuf, Daisy. Œuvre protégée : deux citations courtes, le syllogisme du Logicien et « Je ne capitule pas ! ».

Conserver la composition du plan 08 lors des reprises.
