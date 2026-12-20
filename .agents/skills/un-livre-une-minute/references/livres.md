# Les fiches des livres

Une ligne par livre déjà fait, pour garder des palettes et des règles distinctes d'un épisode à l'autre. Les couleurs
exactes du storyboard (`col`) de chaque livre sont dans son entrée de `index.html`.

| N° | Livre | Encre 1 (c1) | Encre 2 (c2) | Ombre stickers | État | Règle visuelle |
| --- | --- | --- | --- | --- | --- | --- |
| 01 | Kafka, La Métamorphose | orange #ff6c2f | vert #00a35a | #3b1606 | [v2, 26 plans](kafka.md) | Fils mi-homme mi-insecte ; pattes articulées partout |
| 02 | Camus, L'Étranger | jaune soleil #ffb612 | bleu Méditerranée #1f6fc4 | #14203a | v2, 29 plans animés | Meursault toujours en silhouette sans visage ; le soleil écrase tout |
| 03 | Maupassant, Le Horla | violet #7b3fe4 | vert d'eau #7fd6c2 | #000000 | régénération v2 en cours | le Horla n'est jamais dessiné, seulement ses traces |
| 04 | Dostoïevski, Crime et châtiment | rouge chemise #d0142c | ocre laiton #c9a227 | #2a0a0e | v1, à régénérer | le visage de Raskolnikov toujours coupé en deux, moitié papier éclairée à l'ocre, moitié taillée dans le noir |
| 05 | Ionesco, Rhinocéros | rouge brique #b8321e | jaune rhinocéros #e3db1c | #2b1809 | v1, à régénérer | le jaune, c'est la rhinocérite : qui cède prend du jaune ; Bérenger jamais ; rhinocéros en tissu cousu |
| 06 | Céline, Voyage au bout de la nuit | bleu #3a7cb8 | rouge #c8373a | #0b1220 | plans 1 à 6 | (à compléter) |

Couleurs du nom d'auteur (`au`) et du mot lu (`st`) : lisibles sur papier clair (si l'encre 1 est claire, prendre
l'encre 2) ; l'artiste peut préférer la couleur exacte du nom imprimé sur la couverture, et `st` prend alors la même.
Si le bandeau est foncé, `topfg` passe en papier #f6f0e4.

## Fiches détaillées (livres encore à régénérer)

Réduire la fiche à la ligne du tableau quand le script reproduit effectivement les plans validés.

**Camus, L'Étranger** — ambiance : lumière écrasante, chaleur, indifférence, tension sourde. Décor : Alger et sa
plage dans les années 1940, mur blanc à créneaux, asile de Marengo, cyprès, tribunal, cellule. Objets : télégramme,
cercueil vissé, café au lait et cigarette, revolver, couteau, soleil. Citations : la première phrase, « la tendre
indifférence du monde ».

**Maupassant, Le Horla** — ambiance : angoisse croissante, nuit, fièvre, folie. Décor : maison normande à colombages
au bord de la Seine près de Rouen, peupliers, chambre, jardin, bibliothèque, armoire à glace. Objets : journal intime et
plume d'oie, trois-mâts blanc, carafe d'eau, verre de lait, rose, livre. Nuit en masses d'encre superposées (plus de
gravure inversée). Narrateur, bourgeois des années 1880 : de dos ou de profil en silhouette ; de face,
`visage(forme="long", nez="long", moustache="morse", cheveux="raie", age=("rides",), ombre=C1)` + favoris, col cassé,
lavallière violette ; cinq expressions qui suivent la peur (serein, fiévreux, inquiet au pince-nez, terreur, hagard).
Citations : « Quelle journée admirable ! », dernière ligne du journal.

**Dostoïevski, Crime et châtiment** — ambiance : fièvre, chaleur étouffante de juillet, chat et souris. Décor :
Saint-Pétersbourg en 1865 (réduit sous le toit, place aux Foins, escalier noir, chez la vieille, maison de Sonia,
bureau de Porphyre, Sibérie). Objets : hache sous le manteau, sonnette, faux gage, montre du père, bourse sous une
pierre, Évangile. Citations (Derély, 1884, domaine public).

**Ionesco, Rhinocéros** — ambiance : absurde et comique au début, puis contagion, malaise, solitude. Décor : place
de province un dimanche à midi (terrasse, épicerie, clocher), bureau des éditions juridiques et escalier défoncé,
chambre de Jean, chambre barricadée de Bérenger. Objets : verre d'alcool, chapeau et gants de Jean, corne (d'abord
une bosse au front), journal des « chiens écrasés », miroir. Personnages : Bérenger (profil, chapeau sur les yeux,
cravate rouge de travers), Jean (haut-de-forme, redingote, gants, canne), le Logicien, le Vieux Monsieur, Botard,
Madame Bœuf, Daisy. Œuvre protégée : deux citations courtes, le syllogisme du Logicien et « Je ne capitule pas ! ».

## Dosage (recettes du panneau « Réglages de DA »)

Aucune recette validée : par défaut, aucun effet. Quand l'artiste colle une recette, l'écrire ici avec sa portée
(toute la série ou un livre).

## Régénération v2

Tous les plans d'un livre sont redessinés en v2, pour la cohérence de l'épisode. Pour les plans ci-dessous, garder
l'idée et la composition d'origine (cadrage, sujet, geste, lumière) et refaire seulement le rendu ; repenser les autres
selon les recettes de [style.md](style.md).

| Livre | Compositions à conserver | Atelier v2 de départ (`examples/`) |
| --- | --- | --- |
| 03 Maupassant | 4, 12, 20 | p24 : `methode_v2_horla_echelle.py` (piste 2, utilise `horla_v2.py`) |
| 04 Dostoïevski | 12, 29 | p24 : `methode_v2_crime_deux_profils.py` (compo C, deux profils découpés) |
| 05 Ionesco | 8 | p11 : `methode_v2_rhino_tete_comique.py` (tête comique, silhouette secondaire, chat animé) |
| 06 Céline | à juger avec l'artiste | — |

Après validation, retirer le livre de cette liste. Conserver les exemples dont dépendent d’autres ateliers.
