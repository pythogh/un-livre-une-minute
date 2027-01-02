# 12 · Zola, Germinal

<!-- sauts -->
**Sauts restants** (28 décembre 2026) : 19,98 s (10 → 11), le 11 est encore l'ancienne animation, dans l'ancien style ; 20,30 s, dans le 11, l'ancienne mine se referme en rond. À refaire avec le 11.
<!-- /sauts -->

## État au 25 décembre 2026

**Script validé, voix enregistrée. Étape 4, images fixes, direction jaune : les 41 plans sont dessinés et en ligne dans le lecteur, calés sur la voix. 6 à 11, 16 et 18 plaisent ; « Dans l'ensemble, c'est pas trop mal » (25 décembre) : elle est prête à lancer les premières animations. 29 accepté sans le chapeau ; 21 refait (ombres seules), à valider ; le 31 ne lui va pas, à reprendre plus tard.** Mise à jour du lecteur : `affiche/lecteur.py`. 

**1er janvier 2027 : le fusain.** Elle a rouvert le style (« même les planches sont pas satisfaisantes ») puis demandé que le livre ait sa propre DA, sans rien reprendre d'un autre. Après quatre tours (les refus sont dans `refus.md`), elle a choisi le fusain parmi quatre techniques.

- **L'idée** : un film sur le charbon, dessiné au charbon. Papier clair, noir, gomme. Une seule craie, jaune, pour les lampes et les feux ; verte une seule fois, au printemps.
- **Dessin** : `affiche/planches.py` (les neuf planches), bâties en volume et en mètres par `affiche/decor.py` (terrain, mine, maisons, gens, vraies ombres), puis dessinées au fusain fin : gris estompés, grain, trait, gomme. `atelier-fusain.jpg`. `affiche/fusain.py` ne sert plus qu'à l'essai de marche.
- **Les gens** : « il faut revoir la silhouette des persos, ils sont mal faits » (1er janvier). Refaits à partir de vrais corps en volume, qu'on fait poser et qu'on habille : `affiche/corps.py` (corps MakeHuman, libre de droits, CC0). Ne plus jamais dessiner un corps point par point. « Les silhouettes semblent meilleures ».
- **Les reconnaître** : Étienne a la veste claire (chez Zola, une mince veste de coton), Catherine le béguin blanc ; tous les autres sont noirs. À valider.
- **Les planches, sa règle** : « des paysages grandioses, lointains, des planches type affiche ». Le 2 janvier : l'idée est bien, mais il faut plus de détail, « que le fusain ne donne pas un aspect de brouillon », des planches très belles. 01, 02, 04, 05, 07, 08 : compositions gardées, redessinées en détail. 03 et 06 : nouvelles idées (le coron en gradins et la famille à la fenêtre ; quatorze tombes dans la neige). 09, les gens, refaite. À valider.
- **La marche** : « c'est mieux, surveille bien que le pied se pose à plat ». Corrigé et mesuré : semelle à plat pendant tout l'appui, les orteils plient au départ. Essai : `affiche/essai.py`.
- **Essai animé, 2 janvier, demandé par elle (« on essaie d'animer, 4-5 planches ? »), à valider** : `affiche/film.py` → `out/germinal-film/` (`essai-ouverture.jpg`). Plans 1 à 6 en **un seul plan continu de 11,6 s**, sans coupe : la caméra recule d'Étienne à la foule, aux quatorze croix, à Étienne seul, puis à la terre ouverte, et descend avec la cage jusqu'à Catherine. À part, le printemps (plan 36, 3,3 s). Rendu long (20 s par image) et gourmand en mémoire : par petits lots. Questions ouvertes : Étienne visible deux fois (devant la foule, puis seul au premier plan) ; la caméra monte, puis descend sous terre.
- **Pioches** : « les mains, ça a pas l'air naturel » (2 janvier). Portées sur l'épaule, doigts refermés sur le manche (`tient` dans `corps.py`, `corps_` dans `planches.py`) ; la 05 est refaite à hauteur d'homme. À valider.
- Le texte et la voix restent. Ne plus rien corriger dans l'ancienne version, en ligne en attendant.

**Ses réponses du 31 décembre, caduques pour le dessin depuis le choix du fusain** : garder les plans 1 à 6 de la vidéo, mêmes images et mêmes couleurs dorées, corriger seulement le soleil et la marche ; 7 à 10, « encore une autre idée » (ni celles en ligne, ni celles du 25 décembre, ni `nouvelles.py`, ni `da11.py`) ; garder les images 11 à 41 (la direction qu'elle aime), sauf 13, 27 et 28 à revoir.

- **1 à 6, corrigés et en ligne (1er janvier 2027)** : `affiche/ouverture7.py`, qui reprend `ouverture6.py` et ne change que trois choses : une lueur basse à la place du disque, la marche (`etienne.py`, Étienne et la foule), le bout de la galerie en ouverture carrée. Rendu : `ouverture7.py out/germinal-ouverture 0 11.6`, `ouverture7.py suite out/germinal-suite 10.8 20`, puis `lecteur.py`.
- **À CHOISIR, images fixes, `affiche/autres.py`** : 7 à 10, **E** la terre coupée en deux ou **F** les objets géants (`germinal-7-a-10-deux-idees.jpg`) ; 13, 27, 28 refaits (`germinal-13-27-28.jpg`). Le doré s'arrête au 7, sous terre ; dès le 8, les couleurs des images 11 à 41.
- Encore en ligne en attendant : 7 à 10 du 28 décembre, 11 dans son ancienne animation.

**En ligne depuis le 26 décembre au soir : plans 1 à 6, `affiche/ouverture6.py` (« c'est un peu mieux », publiés à sa demande).** Choix faits par elle : jaune doré, soleil S2 (un tiers plus petit), lanterne ronde (L2), pioche P3, Catherine C1 (penchée, tête basse). 1 on marche avec Étienne ; 2 la caméra recule sur la foule ; 3 elle s'éteint et rentre en terre, quatorze pioches se dressent derrière Étienne à mesure qu'il avance ; 4 il continue seul ; 5 une lumière dans la terre noire, on s'en approche ; 6 la galerie, Catherine pousse. La mine devant le soleil (`voyage.py`, `fosse_leve`) est gardée pour un autre plan. Les plans 11 à 41 ont encore les anciennes couleurs et l'ancienne lanterne.

**Animation, étape 5 : par blocs.** Rendu : `ouverture6.py out/germinal-ouverture 0 11.6`, `suite9.py out/germinal-suite 10.8 20`, puis `lecteur.py`. Ce qui suit décrit l'ancienne animation, dont seul le 11 reste en ligne. `affiche/bloc1.py` : plans 1 à 5, la caméra recule dans la foule ; `affiche/bloc2.py` : plans 6 à 11, une même lumière passe d'un plan à l'autre. La mine et la route : `affiche/fosse.py`. La matière (pinceau sec, grain, presque pas de bosse) : `affiche/matiere.py`. `anim.py` garde le ciel, Étienne et la nuit, dont les deux blocs se servent. Rendu : `python3 livres/12-zola-germinal/affiche/bloc1.py out/germinal-anim 0 8.6`, `bloc2.py out/germinal-anim 8.6 21.72`, puis `affiche/lecteur.py`. Ensuite : 12 à 14, 15 à 25, 26 à 34 (montrer d'abord un essai du 32 ; reprendre le 31), 35 à 41.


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
5. **Ce qui revient** : le disque, refusé le 31 décembre ; à remplacer selon son choix.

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
