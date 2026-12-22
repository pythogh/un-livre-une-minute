# Un livre, une minute

Chaque épisode raconte un livre en français en 60 à 70 secondes. Le [storyboard](https://pythogh.github.io/un-livre-une-minute/) permet de prévisualiser les plans, régler le montage et exporter la vidéo.

## Créer ou reprendre un épisode

1. Ouvrir ce dépôt dans Codex sur la branche principale. Le [skill](.agents/skills/un-livre-une-minute/SKILL.md) et les [instructions de démarrage](AGENTS.md) sont fournis avec le projet.
2. Choisir le dossier dans [livres](livres/). Son README rassemble les décisions, les plans validés et la prochaine étape. Pour un nouvel épisode, créer cette fiche avec le titre, la palette, les personnages et les choix de mise en scène.
3. Consulter la [planche d'affiches](outils/bibliotheque/affiches.jpg), direction en vigueur, et le [style](.agents/skills/un-livre-une-minute/references/style.md) avant de dessiner. Valider quatre pilotes avant le reste.

Pour passer un ancien livre dans cette direction, suivre la [refonte](.agents/skills/un-livre-une-minute/references/refonte.md).

## Où trouver les fichiers

| Dossier | Contenu |
| --- | --- |
| [livres](livres/) | Un dossier par épisode, avec la fiche et les sources de dessin |
| [img](img/) | Images du lecteur |
| [voix](voix/) | Narrations et minutages |
| [sons](sons/) | Bruitages et placements |
| `livres/<slug>/montage.json` | Réglages de montage publiés depuis le lecteur pour cet épisode |
| [outils](outils/) | Moteur graphique, bibliothèque et contrôles |

## Bibliothèque visuelle

- **[Affiches](outils/bibliotheque/affiches.jpg)** — direction en vigueur, livre 04.
- **[Anciennes références](outils/bibliotheque/references.jpg)** — exemples de la première maquette associés aux [compositions réutilisables](outils/compositions.tsv). À garder pour les livres pas encore refaits.

## Production

Depuis la racine du dépôt, utiliser Python 3.12. Exécuter `python outils/reprise.py` pour vérifier les fiches ou ajouter un numéro pour cibler un livre. Pour dessiner, installer les dépendances avec `python -m pip install -r outils/requirements.txt`.

Consulter le [guide de production](outils/moteur.md), les [réglages du montage](outils/montage.md) ou la [procédure de livraison](.agents/skills/un-livre-une-minute/references/storyboard.md) selon le besoin.
