# 12 · Zola, Germinal

## État au 25 décembre 2026

**Script validé, voix enregistrée. Étape 4, images fixes : planches 1 à 5 refaites dans une deuxième direction, en deux couleurs au choix (`planches-1-5-rouge.jpg`, `planches-1-5-neige.jpg`), en attente du choix de l'artiste.** La première direction, trop sombre, est refusée ([refus.md](refus.md)). Univers et découpage 6 à 41 à reprendre après ce choix. Aucune animation.

- **Fabrication** : `affiche/commun.py` (Étienne, foule), `affiche/acte1.py` (1 à 5, palettes dans `TONS`). `python3 livres/12-zola-germinal/affiche/acte1.py [rouge|neige] [numéros]` → `out/germinal`. Dépendances : `resvg_py`, `scipy`, `opencv`.
- **Repère fixe** : le soleil, centre (540, 452), rayon 212, sur les cinq planches.
- **Les flaques et le sol ne sont jamais rouges** : cela se lirait comme du sang.

- **Voix** : `voix/12-zola-germinal.mp3`, 93,2 s. Le passage « un camarade… C'est un anarchiste. » (0:51 à 0:57), enregistré après coup, y est collé, et une seconde de silence est ajoutée avant la question finale. Minutage par plan dans `.timings.json` (sherpa-onnx, Parakeet v3) ; une trentaine de mots mal reconnus sont placés d'après les silences.

- **Couverture** : Folio classique, une foule de mineurs en marche, drapeaux rouges, plaine verte, usines. Auteur en rouge, titre en noir. Ne pas refaire ce tableau.
- **Fil du récit** : Étienne. Deux noms seulement sont dits, Étienne et Catherine.

## Univers du livre (première version, à réécrire : trop sombre)

1. **Couleurs** : rouge lampe #d9482f et vert de printemps #7fae3c, pris dans la couverture (le drapeau, la plaine) ; noir charbon #15151a ; papier neige #eeece4. Le rouge est toujours petit : une lampe, une braise, jamais du sang. Le vert n'existe pas avant la fin : il arrive avec le mois d'avril.
2. **Lumière** : elle vient d'en bas et elle est minuscule. Une lampe dans un noir immense. Dehors, la lune et la neige. Le plein soleil, une seule fois, à la fin.
3. **Matière** : le charbon, en couches et en facettes, comme taillé au ciseau ; au-dessus, la neige, la brique et la boue gelée.
4. **Lieux** : la plaine nue la nuit, la mine tapie comme une bête, la taille étroite, la clairière sous la lune, l'entrée de la mine sous la neige, la galerie inondée, la plaine en avril.
5. **Ce qui revient** : la lampe. Elle reste en place, le monde change autour d'elle. À la fin, les lampes des mineurs sont rangées sous la terre comme des graines, et c'est là que le vert pousse.

**Personnages**, sans portrait de face : Étienne, mince, casquette ; Catherine, petite, béguin et vêtements de mineur, toujours couverte ; le saboteur, mince, une cigarette ; la foule, chapeaux de cuir, sabots, coiffes ; les soldats, une rangée de fusils.

**Dans le roman** : les trois feux dans la nuit et la mine comme une « bête goulue » (I, 1) ; « l'étoile rouge de la lampe » (VII, 3) ; les mineurs qui germent « dans les sillons » (VII, 6). **Écart** : le béguin de Catherine est bleu dans le livre, il serait clair ici.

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
