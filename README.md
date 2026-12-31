# Un livre, une minute

Chaque épisode raconte un livre en français en environ une minute. Le [storyboard](https://pythogh.github.io/un-livre-une-minute/) permet de prévisualiser les plans, régler le montage et exporter la vidéo.

## Créer ou reprendre un épisode

1. Ouvrir ce dépôt dans Codex ou Claude, sur la branche principale. Le [skill](.agents/skills/un-livre-une-minute/SKILL.md) et les [instructions de démarrage](AGENTS.md) sont fournis avec le projet.
2. Choisir le dossier dans [livres](livres/). Son README rassemble les décisions, les plans validés et la prochaine étape. Pour un nouvel épisode, créer cette fiche avec le titre, la palette, les personnages et les choix de mise en scène.
3. Lire la [direction artistique](.agents/skills/un-livre-une-minute/references/direction.md) et regarder les quatre planches modèles plus bas. Suivre la [production](.agents/skills/un-livre-une-minute/references/production.md) : script, univers du livre, découpage, images fixes dans le lecteur, animation, livraison.

## Les règles, et où les changer

| Document | Ce qu'il dit |
| --- | --- |
| **[regles.md](.agents/skills/un-livre-une-minute/references/regles.md)** | **les quinze règles non négociables, à lire à chaque fois. Elles l'emportent sur tout le reste** |
| [direction.md](.agents/skills/un-livre-une-minute/references/direction.md) | à quoi ressemble la série : ce que tous les livres partagent, ce que chacun invente |
| [refus.md](.agents/skills/un-livre-une-minute/references/refus.md) | les quinze erreurs qui reviennent d'un livre à l'autre ; les refus propres à un livre sont dans `livres/<slug>/refus.md` |
| [relecture.md](.agents/skills/un-livre-une-minute/references/relecture.md) | ce qu'il faut regarder avant de lui montrer quoi que ce soit |
| [production.md](.agents/skills/un-livre-une-minute/references/production.md) | les six étapes, et comment refaire un livre existant |
| [script.md](.agents/skills/un-livre-une-minute/references/script.md), [raccords.md](.agents/skills/un-livre-une-minute/references/raccords.md), [style.md](.agents/skills/un-livre-une-minute/references/style.md), [storyboard.md](.agents/skills/un-livre-une-minute/references/storyboard.md), [technique.md](.agents/skills/un-livre-une-minute/references/technique.md) | le détail, par métier |

## Où trouver les fichiers

| Dossier | Contenu |
| --- | --- |
| [livres](livres/) | Un dossier par épisode, avec la fiche et les sources de dessin |
| [img](img/) | Images du lecteur |
| [voix](voix/) | Narrations et minutages |
| [sons](sons/) | Bruitages et placements, posés par l'artiste dans le lecteur |
| `livres/<slug>/montage.json` | Réglages de montage publiés depuis le lecteur pour cet épisode |
| [outils](outils/) | Dessin, marche, contrôles et bibliothèque |

## Bibliothèque visuelle

- **Planches modèles** : [Kafka](outils/bibliotheque/affiches-kafka.jpg), [Huxley](outils/bibliotheque/affiches-huxley.jpg), [La Chute](outils/bibliotheque/affiches-la-chute.jpg), [Les Cerfs-volants](outils/bibliotheque/affiches-gary.jpg). Le niveau attendu, pas des compositions à refaire.
- **Corps** : [marche de profil](outils/bibliotheque/marche.jpg), [de dos](outils/bibliotheque/marche-de-dos.jpg), [demi-tour et s'asseoir](outils/bibliotheque/marche-demi-tour.jpg).
- **[Raccords du livre 01](outils/bibliotheque/raccords-kafka.jpg)** — les transitions image par image.

## Production

Depuis la racine du dépôt, utiliser Python 3.12. Exécuter `python outils/reprise.py` pour vérifier les fiches ou ajouter un numéro pour cibler un livre. Pour dessiner, installer les dépendances avec `python -m pip install -r outils/requirements.txt`.

Consulter les [réglages du montage](outils/montage.md) ou la [procédure de livraison](.agents/skills/un-livre-une-minute/references/storyboard.md) selon le besoin.
