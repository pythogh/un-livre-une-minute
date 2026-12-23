# Un livre, une minute

Chaque épisode raconte un livre en français en 60 à 70 secondes. Le [storyboard](https://pythogh.github.io/un-livre-une-minute/) permet de prévisualiser les plans, régler le montage et exporter la vidéo.

## Créer ou reprendre un épisode

1. Ouvrir ce dépôt dans Codex ou Claude, sur la branche principale. Le [skill](.agents/skills/un-livre-une-minute/SKILL.md) et les [instructions de démarrage](AGENTS.md) sont fournis avec le projet.
2. Choisir le dossier dans [livres](livres/). Son README rassemble les décisions, les plans validés et la prochaine étape. Pour un nouvel épisode, créer cette fiche avec le titre, la palette, les personnages et les choix de mise en scène.
3. Consulter les [affiches](outils/bibliotheque/affiches-kafka.jpg) et les [raccords](outils/bibliotheque/raccords-kafka.jpg) du livre 01, direction en vigueur pour tous les livres, et le [style](.agents/skills/un-livre-une-minute/references/style.md) avant de dessiner. Suivre la [production](.agents/skills/un-livre-une-minute/references/production.md) : découpage en texte avec contrôle de fidélité au livre, puis tout l'épisode d'un coup et une seule relecture.

## Où trouver les fichiers

| Dossier | Contenu |
| --- | --- |
| [livres](livres/) | Un dossier par épisode, avec la fiche et les sources de dessin |
| [img](img/) | Images du lecteur |
| [voix](voix/) | Narrations et minutages |
| [sons](sons/) | Bruitages et placements ; contrôle : `python3 outils/audit.py sons <livre>` |
| `livres/<slug>/montage.json` | Réglages de montage publiés depuis le lecteur pour cet épisode |
| [outils](outils/) | Moteur graphique, bibliothèque et contrôles |

## Bibliothèque visuelle

- **Affiches modèles** : [livre 01, Kafka](outils/bibliotheque/affiches-kafka.jpg), [livre 08, Huxley](outils/bibliotheque/affiches-huxley.jpg), [livre 09, La Chute](outils/bibliotheque/affiches-la-chute.jpg) — direction en vigueur.
- **[Raccords du livre 01](outils/bibliotheque/raccords-kafka.jpg)** — les transitions image par image.

## Production

Depuis la racine du dépôt, utiliser Python 3.12. Exécuter `python outils/reprise.py` pour vérifier les fiches ou ajouter un numéro pour cibler un livre. Pour dessiner, installer les dépendances avec `python -m pip install -r outils/requirements.txt`.

Consulter les [réglages du montage](outils/montage.md) ou la [procédure de livraison](.agents/skills/un-livre-une-minute/references/storyboard.md) selon le besoin.
