# Historique · Les Cerfs-volants

Ce qui a été essayé avant, rangé le 24 décembre 2026. **À ne pas lire pour reprendre le livre** : la [fiche](README.md) dit ce qui est vrai aujourd'hui. Utile seulement pour retrouver pourquoi une idée a été abandonnée.

## Les dix passes

Fiche, miniature, hook et script (version 5) validés. Voix enregistrée et calée. Direction « la lumière traverse » validée. Troisième planche relue : « on se rapproche d'une DA qui me plaît et que je vais réutiliser pour les autres épisodes ». Refaits ensuite : 1, 2, 3, 4, 5, 21, 22, 27, 29, 31. Quatrième planche relue : 5, 10, 16, 21, 22, 26 refaits, cheveux blonds retirés partout. Images fixes validées le 24 décembre. Première animation refusée le même jour (faux raccords, mouvements trop simples) ; les 31 raccords refaits, mouvements plus vifs (papiers du 18, fils du 13, parachutes du 17). Deuxième animation relue le 24 décembre : 17 raccords refaits, 16 et 23 allégés, fraises visibles au 7, moins de papiers au 18, silhouettes rendues vivantes. Troisième animation relue : planches trop chargées, raccords trop complexes. Plans 6 à 13 recomposés en plus simple, à titre d'essai, sans se tenir aux planches validées. Quatrième passe : 2 à 4 en un seul travelling, 8 à 11 en un seul vol (`affiche/suite.py`), 12 à 15 et 21-22 refaits ; losange-souvenir refusé, l'oiseau de papier est gardé. **Étape en cours : l'artiste relit ces passages.** Restent à reprendre dans le même esprit : 22 à 32, et la marche de `outils/marche.py` à y mettre. Raccords : `raccords.md`. Reprendre un plan : modifier `affiche/planches.py`, puis `python3 livres/11-gary-les-cerfs-volants/affiche/anim.py out/gary-anim début fin` (secondes de la voix), puis `python3 outils/decoupe.py cerfs out/gary-anim`. L'épisode entier se calcule en dix minutes.

**Cinquième passe (24 décembre 2026, à relire)** : 5 à 7 de face et centrés, 10 recentré avec de vrais bouleaux, 11 plus vert ; 19 à 28 refaits : on entre dans la tête de Ludo et on voit par ses yeux, sa silhouette ne surgit plus ; Lila reste au centre et le monde change autour d'elle ; caméra à vitesse égale.

**Sixième passe (24 décembre 2026, à relire)** : herbe aux 5 à 7 ; forêt autour du manoir, verger autour de la chaumière ; feu retardé au 18 ; Lila du 19 au 24 est une seule silhouette dont l'âge varie (`lila_age`) ; Ludo ne se déplace plus à l'église.

**Septième passe (24 décembre 2026, à relire)** : Lila marche sans interruption du 19 au 26, dans un sous-bois qui défile (`foret`, `marche_m`), et ne s'arrête que pour s'asseoir au 22 ; ombre de l'officier entrée de côté, qui reste ; pied des maisons, plus de liserés ; grange sans changement de cadre ; collines 13 et 32 en herbe.

**Huitième passe (24 décembre 2026, à relire)** : cadre du miroir resculpté (`commun.cadre`), le même aux plans 1 à 4 et 28 à 30 ; Lila, du 19 au 26, marche sur le squelette validé projeté de dos (`marche.de_dos`).

**Neuvième passe (24 décembre 2026, à relire)** : cadre du miroir en noyer, fin et sobre (la version sculptée a été refusée : « trop moche, tu as trop fait ») ; vrai demi-tour au 22 et au 23 (`marche.demi_tour`) ; du 24 au 26, le bois, la rue et Lila partagent la même perspective, elle ne glisse plus.

**Dixième passe (24 décembre 2026, à relire)** : au 22, Lila s'assoit de trois quarts (`marche.s_asseoir` : bassin en arrière, buste penché, genoux pliés), le lit est plus bas ; elle repart par le même chemin.

## Idées de mise en scène

1. Une chaise vide au soleil, une tondeuse : même cadre au début et à la fin.
2. Un sous-bois, un panier de fraises, une chevelure qui passe.
3. L'atelier : au plafond, Rousseau, Montaigne, Hugo en papier, immenses au-dessus d'un homme minuscule.
4. L'Occupation : le ciel s'abaisse, les cerfs-volants volent de plus en plus bas, jusqu'à traîner au sol.
5. Le village minuscule, et sept étoiles jaunes dans un ciel noir. La bascule.
6. Le camp : une clôture, et des cerfs-volants aux couleurs gaies au-dessus. Rien d'autre.
7. La place, la fontaine, la chaise, des cheveux clairs au sol ; la foule en une seule masse d'ombre.
8. Le jour des noces : la même porte du coiffeur, ouverte cette fois par eux.

## Seconde direction : la lumière traverse (validée le 24 décembre 2026)

- Dans chaque plan, une seule lumière **traverse** quelque chose : une porte, un vitrail, du papier tendu, un feuillage, des volets. Elle dessine l'image et tombe jusqu'à nous.
- Cadre sombre, fuite vers le clair, personnage minuscule, masse noire au premier plan.
- Le cerf-volant est un vitrail : papier en facettes, armature noire.
- Le détail est dans ce que la lumière touche : carreaux, pavés, flacons, toits ; le reste s'enfonce dans le noir.
- À éviter ici : le grand ciel vert uni, le village vu de face, le personnage en pied au milieu.
