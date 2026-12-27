# 12 · Zola, Germinal

<!-- sauts -->
**Sauts restants**, trouvés à l’audit du 27 décembre 2026, à corriger si l’artiste est d’accord :
- 2,40 s (2) : le soleil, Étienne et la foule sautent vers le haut : les images en ligne à partir de 2,40 s viennent d’une autre version du calcul ; relancer le rendu de 2,3 à 4 s (un peu visible) ;
- 11,50 s (6 → 7) : la galerie dorée devient toute noire d’une image à l’autre, puis un rond s’ouvre sur la lampe (raccord déjà noté « à faire ») (très visible) ;
- 13,75 s (7 → 8) : la flamme de la lampe saute à celle de la bougie : autre forme, autre place (un peu visible) ;
- 16,03 s (8 → 9) : le noir du bol coupe d’un coup sur la foule du patron (un peu visible) ;
- 18,60 s (9 → 10) : la roue de la mine apparaît d’un coup dans la pièce devenue ronde (très visible) ;
- 19,05 s (10) : la neige apparaît d’un coup sur le haut de la roue (presque invisible) ;
- 19,20 s (10) : des fenêtres de la mine s’éteignent d’un coup, une par une (à garder si c’est voulu) (presque invisible) ;
- 19,57 s (10) : un oiseau en vol devient un corbeau posé en une image (encore à 19,75 et 19,9 s) (un peu visible) ;
- 20,30 s (10 → 11) : la mine se referme en rond en trois images, le mur du chef est déjà derrière (un peu visible).

Caméra immobile plus de 0,8 s, mesurée dans les images (à l’artiste de dire si c’est voulu) : 16,8 à 18,7 s (9), 19,0 à 20,2 s (10).
<!-- /sauts -->

## État au 25 décembre 2026

**Script validé, voix enregistrée. Étape 4, images fixes, direction jaune : les 41 plans sont dessinés et en ligne dans le lecteur, calés sur la voix. 6 à 11, 16 et 18 plaisent ; « Dans l'ensemble, c'est pas trop mal » (25 décembre) : elle est prête à lancer les premières animations. 29 accepté sans le chapeau ; 21 refait (ombres seules), à valider ; le 31 ne lui va pas, à reprendre plus tard.** Mise à jour du lecteur : `affiche/lecteur.py`. 

**À VALIDER : plans 7 à 11, images fixes dans le nouveau style** (`affiche/suite7.py`, `germinal-plans-7-a-11.jpg`). 7 redessiné (deux profils, la lanterne ronde) ; 8, 9, 11 : ses compositions du 25 décembre, recolorées ; 10 : la mine revient ici, la roue devant le soleil, la foule de dos. Raccords et animation après son accord.

**En ligne depuis le 26 décembre au soir : plans 1 à 6, `affiche/ouverture6.py` (« c'est un peu mieux », publiés à sa demande).** Choix faits par elle : jaune doré, soleil S2 (un tiers plus petit), lanterne ronde (L2), pioche P3, Catherine C1 (penchée, tête basse). 1 on marche avec Étienne ; 2 la caméra recule sur la foule ; 3 elle s'éteint et rentre en terre, quatorze pioches se dressent derrière Étienne à mesure qu'il avance ; 4 il continue seul ; 5 une lumière dans la terre noire, on s'en approche ; 6 la galerie, Catherine pousse. La mine devant le soleil (`voyage.py`, `fosse_leve`) est gardée pour un autre plan. Les plans 7 à 41 ont encore les anciennes couleurs et l'ancienne lanterne.

**Animation, étape 5 : par blocs.** Plans 1 à 11 animés et en ligne, à valider (26 décembre). `affiche/bloc1.py` : plans 1 à 5, la caméra recule dans la foule ; `affiche/bloc2.py` : plans 6 à 11, une même lumière passe d'un plan à l'autre. La mine et la route : `affiche/fosse.py`. La matière (pinceau sec, grain, presque pas de bosse) : `affiche/matiere.py`. `anim.py` garde le ciel, Étienne et la nuit, dont les deux blocs se servent. Rendu : `python3 livres/12-zola-germinal/affiche/bloc1.py out/germinal-anim 0 8.6`, `bloc2.py out/germinal-anim 8.6 21.72`, puis `affiche/lecteur.py`. Ensuite : 12 à 14, 15 à 25, 26 à 34 (montrer d'abord un essai du 32 ; reprendre le 31), 35 à 41.


- **Direction en essai** (`affiche/jaune.py`, `python3 livres/12-zola-germinal/affiche/jaune.py [6b 8b 13b]` → `out/germinal-jaune`) : bords noirs, une seule lumière qui traverse et tombe jusqu'à nous, formes irrégulières, personnages en entier. Jaune de gilet adouci #e5dd55, noir charbon #0c1012, gris de neige #b9c4c4. Le jaune est la lumière des mineurs ; il s'éteint aux quatorze morts et revient avec le printemps.
- **Deuxième série d'essais** : 6b, le wagonnet vient vers nous, Catherine derrière, une lampe se balance au plafond (rien à articuler) ; 8b (**accepté par l'artiste**), la table vue du plafond, dix personnes comme dans le roman (parents, grand-père, sept enfants, dont le bébé au berceau) ; 13b, vu depuis l'estrade, chaque mineur porte sa lampe. **Écart** : dans le roman, la réunion se tient sous la pleine lune, sans lampes (IV, 7).
- **Plans 1 à 5, 7, 9 à 11** : `affiche/debut.py [numéros]` → `out/germinal-jaune`. La route est en pavés et les champs en sillons, comme dans le roman (I, 1). Le bras d'Étienne tourne à l'épaule et au coude (`bras_` dans `jaune.py`) : deux angles à animer.
- **Vues de loin** (demande de l'artiste) : personnages petits dans un grand décor, arrière-plan habité. Au 11, le chef garde sa taille et les ouvriers sont minuscules.
- **Cohérence des tailles** (demande de l'artiste) : dans un même plan, tout le monde est à la même échelle ; seule une ombre peut être géante. 
- **Le jaune, c'est les mineurs** : les soldats, leurs fusils et leurs tirs sont gris et blancs (15 à 17, `affiche/fusillade.py`).
- **Choisir des images faciles à animer** (demande de l'artiste) : pas de bras ni de jambes à articuler en gros plan ; ce qui bouge, c'est un objet, une lumière, une ombre.
- **Écho aux gilets jaunes**, demandé par l'artiste : par la couleur seulement, sans gilet ni slogan. « Jaune » a aussi voulu dire briseur de grève. Si l'essai est validé, les plans 1 à 4 gardent leur dessin et passent au jaune.

- **Fabrication** : `affiche/monde.py` (décor, disque, mine, foule, charbon, palettes dans `TONS`), `commun.py` (Étienne), `acte1.py` (1 à 5), `acte2.py` (6 à 20), `acte3.py` (21 à 41). `python3 livres/12-zola-germinal/affiche/acte3.py [numéros]` → `out/germinal`. Dépendances : `resvg_py`, `scipy`, `opencv`.
- **Les flaques et le sol ne sont jamais rouges** : cela se lirait comme du sang.
- **Reste faible** : 10, le faisceau d'outils est chargé ; 17, les soldats disparaissent presque dans la fumée ; 1 à 3, 10, 11, 15 à 17, 22 et 35 montrent la même mine, au même endroit.

- **Voix** : `voix/12-zola-germinal.mp3`, 93,2 s. Le passage « un camarade… C'est un anarchiste. » (0:51 à 0:57), enregistré après coup, y est collé, et une seconde de silence est ajoutée avant la question finale. Minutage par plan dans `.timings.json` (sherpa-onnx, Parakeet v3) ; une trentaine de mots mal reconnus sont placés d'après les silences.

- **Couverture** : Folio classique, une foule de mineurs en marche, drapeaux rouges, plaine verte, usines. Auteur en rouge, titre en noir. Ne pas refaire ce tableau.
- **Fil du récit** : Étienne. Deux noms seulement sont dits, Étienne et Catherine.

## Univers du livre

1. **Couleurs** : gris bleu de neige, blanc, noir d'encre, un seul orange rouge. Nuit bleue pour la forêt. Le vert arrive d'un coup au plan 36, avec avril.
2. **Lumière** : elle vient toujours du grand disque, derrière. Les silhouettes sont noires, bordées d'un filet orange.
3. **Matière** : le charbon, en facettes ; la neige, en grandes lames.
4. **Lieux** : la plaine et sa mine, la galerie, la table vue de haut, la forêt, la pièce nue, le puits coupé en deux, la terre coupée en deux.
5. **Ce qui revient** : le disque. Il ne bouge pas, le monde change autour.

**Personnages**, jamais de face : Étienne, casquette ; Catherine, petite, bonnet clair, toujours couverte ; le saboteur, mince, chapeau mou, cigarette. **Ni pieds ni bas des jambes** en gros : la neige monte aux genoux.

**À ne pas refaire** : le tableau de la couverture (drapeau au premier plan, foule de face) ; le vert partout de Gary ; les rubans rouges de Süskind ; les ogives de Huxley.

## Script enregistré (275 mots, 93,2 s à la voix)

**Miniature** (`hook`) : « Ils voulaient juste du pain. » Choisie pour l'instant, peut encore changer. Refusé : « Il a promis. Ils ont payé. »

| Temps | Voix |
| --- | --- |
| 0:00 | Il cherchait juste du travail. Il va mener une grève. Et quatorze personnes vont en mourir. |
| 0:05 | Il s'appelle Étienne. Dans le Nord, une mine l'embauche. Au fond, une jeune ouvrière, Catherine, lui donne la moitié de sa tartine. Pourtant, chez elle aussi, on a faim. |
| 0:15 | Alors, quand la Compagnie baisse les salaires, les mineurs se mettent en grève. Étienne devient leur chef. Une nuit, dans la forêt, il lance à trois mille mineurs : « Notre tour est venu. » Et ils le croient. |
| 0:27 | Mais l'hiver est long, et la faim s'installe. Un matin, les grévistes affrontent les soldats qui gardent la mine. Les soldats tirent. Quatorze morts. Cet hiver-là, Catherine perd sa petite sœur, morte de faim, et son père, tombé sous les balles. |
| 0:41 | Ceux qui acclamaient Étienne lui jettent des pierres. Il jure de ne plus redescendre. Mais comment vivre sans salaire ? Catherine retourne à la mine. Pour ne pas la laisser seule, il la suit. |
| 0:51 | Sur la route, un camarade l'arrête : « Rentre chez toi ! » Sans dire pourquoi. C'est un anarchiste. Il veut détruire ce monde, pour qu'il en repousse un meilleur. Dans la nuit, il a scié la paroi qui protégeait la mine de l'eau. Étienne descend quand même. L'eau envahit tout. Catherine et lui restent enfermés des jours, dans le noir. Quand on les retrouve, seul Étienne est vivant. |
| 1:12 | La grève est perdue. Au printemps, Étienne s'en va. Mais sous ses pieds, il croit entendre les mineurs taper, noirs de charbon. C'est germinal, le mois où les graines germent. Et Zola écrit : « Des hommes poussaient, une armée noire, vengeresse, qui germait lentement dans les sillons. » |
| 1:30 | Quatorze morts. Et si ce n'était que le début ? |

**Ton** : 1, le hook en trois temps, de plus en plus grave ; 2, couper net après « Les soldats tirent », puis ralentir ; 3, dire « seul Étienne est vivant » simplement, éclaircir la voix sur « Au printemps », une bonne seconde avant la question.

**Retour de l'artiste** : version 1 trop longue, hook refusé (« il en ressort les cheveux tout blancs »). Elle a proposé un texte ; la version 2 en reprend les idées (le meneur, le pain partagé, « comment vivre sans salaire », la défaite qui n'en est pas une).

**Deuxième retour** : la fusillade et le sabotage n'étaient pas clairs ; la version 3 dit qui, sur qui et pourquoi.

**Question finale** choisie par l'artiste : « Quatorze morts. Et si ce n'était que le début ? »

**Troisième retour** : la voix dit seulement l'affrontement ; l'image montre les briques d'un côté, les fusils de l'autre, sans sang. Le saboteur est présenté comme un camarade d'Étienne.

**Quatrième retour** : pourquoi un ami ne prévient-il pas, et pourquoi détruire ? La version 6 dit les deux, comme dans le roman : il lui ordonne de rentrer, sans dire pourquoi, et il veut un monde neuf.

**Version 7, relecture demandée par l'artiste** : la petite fille devient la sœur de Catherine, on dit pourquoi les soldats sont là, pourquoi Étienne suit Catherine, et le sabotage vient après la raison.

## Fidélité au livre

Vérifié dans le texte français intégral (Projet Gutenberg n° 5711, d'après Gallica). Le chiffre romain est la partie, puis le chapitre.

| Fait | Où |
| --- | --- |
| Étienne arrive à pied, la nuit, sans un sou ni une croûte, en mars ; environ vingt et un ans | I, 1 |
| La famille de Catherine travaille pour la Compagnie depuis cent six ans | I, 1 |
| Fond de la mine à 554 mètres | I, 3 |
| Catherine rompt ses tartines en deux et lui en donne la moitié ; elle a quinze ans | I, 4 |
| Lydie, dix ans, et Jeanlin, dans sa onzième année, travaillent à la mine | I, 2 et 3 |
| « Baisse de salaire déguisée » | III, 4 ; IV, 2 ; VII, 6 |
| Étienne « chef incontesté » des mineurs | IV, 3 |
| Trois mille mineurs dans la forêt ; « Notre tour est venu » | IV, 7 |
| Le médecin dit d'Alzire, sœur de Catherine : « Elle est morte de faim » | VI, 3 |
| Ouvriers belges (les Borains) amenés pour remplacer les grévistes, soldats qui gardent la mine | VI, 1, 2, 4 et 5 |
| Briques, tir des soldats, mort de Maheu ; aucun ordre de tirer n'est donné | VI, 5 |
| Quatorze morts, vingt-cinq blessés ; briques et pierres jetées à Étienne | VII, 1 |
| Il jure de ne jamais redescendre ; sabotage ; il suit Catherine | VII, 2 |
| Sauvetage au quinzième jour de la catastrophe | VII, 4 |
| Mort de Catherine ; « les cheveux tout blancs » | VII, 5 |
| Départ en avril ; il croit entendre les camarades taper sous ses pieds ; dernière phrase | VII, 6 |

**Citations exactes** : « Rentre chez toi » (Souvarine à Étienne, VII, 2 ; la phrase continue : « je le veux, entends-tu ! ») ; « Notre tour est venu » (Étienne, IV, 7) ; « Des hommes poussaient, une armée noire, vengeresse, qui germait lentement dans les sillons » (dernière phrase du roman, VII, 6 ; elle continue ensuite).

**Hors du roman** : germinal, mois du calendrier républicain (fin mars à mi-avril). Le roman ne l'explique pas.

**Heure des planches 1 à 3** : dans le roman, Étienne arrive à la mine la nuit, vers trois ou quatre heures (I, 1). Ici, le jour se lève. Écart à l'image, à accepter ou refuser.

**Raccourcis du script, à accepter ou refuser**

- Un troisième mineur, Chaval, l'ancien compagnon de Catherine, est enfermé avec eux ; Étienne le tue. Passé sous silence.
- Non dit : les ouvriers belges qui remplacent les grévistes, et les briques lancées avant le tir (à montrer à l'image).
- La marche sur les fosses, le saccage et la mort de l'épicier ne sont pas dits.
- L'amour d'Étienne et de Catherine n'est pas dit ; il la suit « pour ne pas la laisser seule » (« il se dévouait pour elle », VII, 2).
- La grève est décidée après ce tarif ; la réunion en forêt vient environ un mois plus tard.
- Le saboteur n'est pas nommé : c'est Souvarine, anarchiste russe, machineur à la mine, qui veut « tout détruire » et dit que d'un monde rasé « peut-être en repoussera-t-il un meilleur » (III, 1), ancien voisin de chambre et camarade d'Étienne (III, 1), pas son meilleur ami : il refuse toute attache, « Ni ami, ni femme » (VII, 2). Il scie et dévisse le cuvelage dans la nuit, voit Étienne au matin, veut le retenir, puis le laisse passer (VII, 2).

## TikTok

- Catherine a quinze ans : « une jeune ouvrière », sans âge, sans amour ni corps, à la voix comme à l'image.
- Tir, morts, enfant : dits en peu de mots, jamais montrés. Aucun sang.
- Replis : « Les soldats tirent. Quatorze morts » devient « Les soldats ouvrent le feu. Quatorze mineurs ne rentreront pas » ; « morte de faim » devient « emportée par l'hiver ».
