# 01 · Kafka, La Métamorphose

Statut : refait en affiche et validé le 22 décembre 2026. 26 plans, 985 images, 66,1 s. Texte, voix, minutage et coupe publiée du plan 22 (52,24 s) inchangés. Il reste à l'artiste à régler la matière dans le lecteur et à la publier.

Planches : [les 26 affiches](../../outils/bibliotheque/affiches-kafka.jpg) et [dix raccords](../../outils/bibliotheque/raccords-kafka.jpg).

## Décisions

- **Palette.** Orange #ff6c2f, vert #00a35a, papier #f6e8cb, noir #241e21. Foncés : orange #b8431a, vert #0b5a3c, nuit #0d2c21. Le vert est à Gregor et à sa chambre, l'orange aux autres.
- **Gregor.** Son costume vide, son ombre, ses pattes, ce que les autres voient. Entier seulement aux plans 2, 14 et 15 ; là, il a la taille du lit.
- **La porte.** La même partout, environ 2,05 m, serrure à hauteur de main. Vue du salon, la serrure est à gauche ; vue de la chambre, à droite. Chaque silhouette se mesure à elle.
- **Les autres.** En entier et de profil : le chef (haut-de-forme, canne), le père (boutons orange, canne), la mère (chignon), Grete (ruban orange), la bonne (foulard).
- **Écarté, ne pas y revenir.** Ombres de pieds sous la porte (elles ressemblaient à des rails), mère vue d'en haut, montre pour le train, clé qui devient crochet, violon qui devient une silhouette, queue de pomme qui devient la fente de la porte (17 → 18), porte qui pivote comme un décor (21 → 22), famille figée découverte par un pivot.
- **La famille en ville.** Marche de `outils/marche.py`, un pas et demi par seconde. Plan large et caméra presque fixe : ce sont eux qui avancent, jamais le décor qui défile sous leurs pieds. Seuls dans le tram, comme dans le livre.
- **À ne plus toucher.** Le voile (25 → 26) et le dernier plan.

- **Rien ne surgit.** L'assiette est aux pieds de Grete quand la porte s'ouvre, centrée dans l'embrasure, avec un bord, un creux et un pied. Le père puise ses pommes dans un compotier. Les mouches arrivent du bord du cadre. Les cordes se tendent de Grete vers nous. Les pattes se déplient hors du tas.

## Plans et raccords

| Plan | Image | Raccord vers le suivant |
| --- | --- | --- |
| 1 | la couverture gonfle, une patte en sort | Forme : la couverture devient la carapace |
| 2 | le lit est l'insecte, vu d'en haut | Forme : le blanc du drap devient le blanc d'un œil |
| 3 | l'œil dans la serrure | Caméra : elle recule sur la même porte jusqu'au costume |
| 4 | le costume et son ombre d'insecte | Continuité : la porte devient celle d'un wagon ; l'ombre se replie patte par patte pendant que le train démarre |
| 5 | le costume resté sur le quai | Caméra : elle recule, le quai était peint sur le couvercle d'une valise ; il s'ouvre sur « famille » |
| 6 | la famille dîne dans la valise | Ombre : le haut-de-forme avale l'image |
| 7 | le chef devant la porte | Caméra : elle passe par le trou de la serrure ; la clé est déjà dedans |
| 8 | deux crocs tournent la clé | Caméra : la porte s'ouvre sur le salon |
| 9 | le chef s'enfuit, chapeau et canne perdus | Caméra : le long du même mur |
| 10 | la mère tombe à la renverse | Caméra : retour sur le père |
| 11 | trois coups de canne ; Gregor recule dans sa chambre, derrière le battant | Son : la porte claque. Seule coupe sèche de l'épisode, voulue |
| 12 | le noir, la poussière | Lieu : la même porte se rouvre |
| 13 | Grete et l'assiette qui moisit | Lumière : le noir devient la chambre |
| 14 | la chambre tourne autour de Gregor | Même pièce : le père entre la tête en bas |
| 15 | les pommes, la chambre se redresse | Élément fixe : la pomme reste entière à l'écran ; derrière elle, la lune de la fenêtre grandit et devient le ciel, la carapace monte |
| 16 | la pomme plantée comme un soleil | Même image : le jour passe |
| 17 | la pomme pourrit | Lumière puis caméra : la nuit balaie l'image comme les jours avant elle ; le ciel était le mur de la chambre. La caméra se relève au-dessus de la carapace, la porte s'ouvre |
| 18 | Grete joue, le parquet fait les cordes | Caméra : elle glisse le long du même mur, derrière un pilier, vers ceux qui écoutaient |
| 19 | trois paires de lunettes, lui dans chaque verre | Caméra : on avance sur celui du milieu |
| 20 | le cri | Forme : la bouche devient le noir de la porte |
| 21 | Grete ferme et tourne la clé | Caméra : on suit la clé jusqu'à la serrure, la nuit tombe sur la plaque, puis on recule côté chambre. Écho du 3 → 4, sans l'œil |
| 22 | le costume tombe, les pattes se replient | Lumière : la nuit devient le matin, même porte |
| 23 | la bonne balaie ; la poubelle dans la rue, au loin la famille s'éloigne | Caméra : elle sort de la chambre en reculant jusqu'au plan large |
| 24 | plan large : ils se promènent, le tram s'arrête à leur hauteur, on les retrouve par ses vitres | Même tram : il cache la ville, qui devient la campagne ; la caméra recule |
| 25 | le ruban s'envole et devient voile | Forme : le voile devient la route |
| 26 | trois ombres deviennent des insectes | boucle |

## Scripts

Dans `affiche/`, en temps absolu de la voix, 15 images par seconde.

| Script | Plans |
| --- | --- |
| `pilotes.py` | 1, 2, 4, 5, 22 ; porte, costume, serrure, wagons |
| `lot1.py` | 3, 6 à 8, 10, 11 ; chef, mère, père, salon |
| `lot2.py` | 12 à 19, 21 ; Grete, chambre qui tourne, violon |
| `lot3.py` | 9, 23 à 26 ; bonne, rue, tram, voile, ombres |
| `scandale.py` | 20 |
| `episode.py` | l'épisode entier ; c'est lui qu'on lance |

```sh
PYTHONPATH=outils python3 livres/01-kafka-la-metamorphose/affiche/episode.py            # environ 4 min
PYTHONPATH=outils python3 livres/01-kafka-la-metamorphose/affiche/episode.py 47 52.24    # un passage
python3 outils/decoupe.py kafka out/kafka-episode
```

`decoupe.py` ne change ni les descriptions ni les positions de sous-titres : tous les sous-titres sont en bas (remise à zéro du 22 décembre 2026) ; le plan 12, muet, n’en a pas.

`01-kafka-la-metamorphose.py` est le script de l'ancienne maquette. Il ne correspond plus aux images publiées : ne pas le lancer vers `img/`.

## Sons

5 horloge, 8 serrure, 11 trois coups de canne, 12 porte, 13 mouche, 21 serrure, 23 balai, 24 tramway. Calés sur les nouvelles images dans `sons/placements.json`.
