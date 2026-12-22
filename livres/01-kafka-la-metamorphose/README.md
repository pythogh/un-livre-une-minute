# 01 · Kafka, La Métamorphose

## Refonte en affiche (à faire)

Décidée le 22 décembre 2026, après le livre 04. Suivre la [refonte](../../.agents/skills/un-livre-une-minute/references/refonte.md). État : découpage à proposer.

- **Acquis** : 26 plans, texte, voix (66,1 s), minutage, et la coupe publiée du plan 22 (52,24 s) dans `montage.json`. Le plan 12 est muet, avec la porte qui claque.
- **Palette** : orange #ff6c2f, vert #00a35a, noir et papier. Les versions foncées restent à définir.
- **À éviter** : les portraits de face, très présents dans la version publiée. Montrer l'insecte le moins possible : son ombre, ses pattes, ce que les autres voient.
- **Sons à vérifier après refonte** : 5 horloge, 8 serrure, 11 canne, 12 porte, 13 mouche, 23 balai, 25 tramway.

Tout ce qui suit décrit la version publiée, dans l'ancienne maquette.

Repères de la révision `8f5b344` de `01-kafka-la-metamorphose` • 26 plans, 66,1 s. Vérifier le montage courant avant toute retouche. À cette révision, le script du dépôt décrit encore des plans anciens. Comparer un rendu isolé aux images validées avant tout remplacement.

Prague, 1912. Papier peint à motifs, rideau vert, toits sous la pluie. Le fils porte un gilet vert rayé et une cravate orange. Le chef se reconnaît au haut-de-forme et au monocle. Garder le nœud de la sœur.

## Bases de visage

Paramètres pour `R.visage(p, cx, cy, **spec)` avant les accessoires. La sœur garde la même coiffure.

```python
soeur=dict(forme="ovale",cheveux="bandeaux",nez="trait",cils=True)
fiches={
4:dict(forme="long",yeux="rond",nez="long",sourcils="tristes",moustache="fine",cheveux="court",bouche="fine",age=("creux",)),
10:dict(forme="rond",yeux="rond",nez="busque",sourcils="leves",bouche="ouverte",cheveux="bandeaux",age=("rides",),cils=True),
11:dict(forme="carre",yeux="amande",nez="rond",sourcils="fronces",moustache="morse",cheveux="chauve",bouche="moue",age=("rides",)),
18:dict(soeur,yeux="fermes",sourcils="droits",bouche="fine"),
21:dict(soeur,yeux="mi_clos",sourcils="fronces",bouche="fine")}
```

## Points de continuité

- 01 • Sourcil levé de 12 unités sur la plaque de 1080, soit 6 px dans l’aperçu de 540. Même progression que la paupière, sans rotation indépendante. La pupille poursuit le mouvement.
- 04 et 07 • Respiration du buste, puis ouverture de la porte au plan du chef.
- 13 • L’assiette se pose une fois. Les mouches prolongent le mouvement.
- 16 → 17 • Même image à la coupe. La pomme noircit ensuite.
- 18 et 19 • Inclinaison de la tête liée à l’archet, puis sursauts décalés des locataires.
- Ancien 22 supprimé. Les anciens 23 à 27 deviennent 22 à 26. Raccorder la carapace entre 22 et 23. Oiseaux animés au 25. Ne jamais appliquer ce décalage une deuxième fois.


## Repères graphiques

Encres orange #ff6c2f et vert #00a35a. Ombre des stickers `#3b1606`.
