# Moteur et atelier de production (ancienne maquette, archive)

**Ne plus utiliser pour dessiner.** Tous les livres sont passés en affiche : ils utilisent `affiche.py`, `corps.py`, `scene.py`, `decoupe.py` et `textures.py` (voir le [style](../.agents/skills/un-livre-une-minute/references/style.md)). Ce guide décrit l'ancien atelier, gardé pour mémoire. La planche de l'ancien style (`references.jpg`) a été retirée ; `python outils/atelier.py catalogue` la régénère au besoin.

[Recettes](compositions.tsv) · [Démo](modele.json)

L’atelier assemble les dessins existants et les calques du livre sur le moteur. Les commandes partent de la racine du dépôt, avec Python 3.12, Pillow récent avec WebP animé, NumPy, Shapely et resvg-py. Utiliser les polices de production pour les textes. Le dossier out/atelier reste local. Aucun changement dans le lecteur ou les anciens livres.

## Dessins réutilisables

La planche de l'ancien style (régénérée par `catalogue`) associait les compositions aux images publiées. Choisir deux repères adaptés au récit.

- Kafka et Camus, codes K et C. Les décors viennent des bibliothèques de dessins historiques. L’atelier y associe des objets, des figures ou des effets. Le résultat peut différer des images validées. Les 35 recettes ne sont pas 35 copies exactes.
- Le Horla, code H. En mode natif, les calques du dessin publié sont repris et recolorés. Un changement de décor, sujet, texte, repère, bords, arguments ou effets bascule vers la recette générique. Les deux portraits fievre et chevet sont génériques par défaut. Pour conserver le dessin natif, utiliser natif true et remplacer uniquement les calques nécessaires.
- Contrôler le fichier produit à côté de la référence. Un test de rendu réussi ne garantit ni le style, ni les proportions, ni le raccord artistique.

Installer les dépendances avec `python -m pip install -r outils/requirements.txt`.

## Démarrer

Dupliquer outils/modele.json dans le dossier du nouveau livre. Choisir un identifiant unique. La liste plans suit exactement l’ordre du storyboard et ses durées en secondes. Les numéros commencent à 1. Pour un sous-ensemble, utiliser par exemple {"numero":17,"titre":"Le retour","modele":"seuil"}. Fournir les vrais numéros croissants dans les plans, les pilotes, les raccords et la sélection. Le bilan ne porte que sur la fiche fournie. Pour un épisode réel, renseigner chaque durée, vérifier les coupes, la citation et le titre prononcé. La démo est un test technique de quatre plans sans voix.

```sh
python outils/atelier.py catalogue
python outils/atelier.py pilotes outils/modele.json
python outils/atelier.py fixe outils/modele.json
python outils/atelier.py essai outils/modele.json 1 2
python outils/atelier.py final outils/modele.json
```

Le catalogue produit references.jpg avec les sources publiées des 35 compositions. Les codes K, C et H renvoient à Kafka, Camus et Le Horla. Une référence montre la composition de départ. Le rendu adapte ses couleurs, son sujet et son mouvement. Les dessins historiques peuvent inclure du texte, des costumes et des accessoires propres au récit. Vérifier leur pertinence avant validation.

## Travail par livre

1. Choisir quatre pilotes complémentaires dans compositions.tsv. Viser environ 70 % de modèles, 20 % de variantes, 10 % de dessins originaux. Les classes servent au bilan. Garder la liberté de changer ce dosage selon le récit.
2. Après accord, lancer fixe sur tout le livre. Les pilotes figurent déjà dans le cache. Une planche suffit. Regrouper les retours, modifier la fiche et relancer fixe. Pour limiter un calcul, ajouter les numéros voulus. Le bilan signale les plans absents et la planche inclut les autres plans dont le cache est à jour.
3. Après deux refus, inscrire essais et repli, par exemple {"modele":"mer","essais":2,"repli":"navire","duree":2}. Le repli conserve durée, cadence et acteur. Choisir une solution compatible avec le récit et refaire valider.
4. Après validation des fixes, lancer final sur le livre. La planche, le bilan et la lecture animée muette sont dans out/atelier/ID/final. Le WebP est réduit pour validation. Le contrôle automatique porte sur les JPEG de diffusion. Les PNG de travail sont les sorties pleine taille de avant le grain final. Les dossiers actifs de chaque plan figurent dans bilan.json. Vérifier la durée et les alertes, puis relire avec la voix dans le storyboard. Une lecture partielle ne vaut pas validation du livre complet.
5. Pour une correction, changer la fiche ou le dessin puis relancer. Le cache sépare les modes et dépend du contenu du plan, de sa palette, de son acteur, des modules et du moteur. Une modification de code partagé invalide les plans concernés par cette version du moteur. Les anciens rendus restent locaux. Pour publier, suivre la méthode storyboard après accord explicite et synchroniser le nombre d’images et la lecture unique.

## Composer

Un nom de modèle suffit pour un brouillon de deux secondes. Chaque entrée peut être un objet avec ces champs.

- modele, duree, fps (8 par défaut), classe (modele, variante ou original).
- acteur désigne une entrée de acteurs. Les options du plan priment sur la fiche. Pour un portrait, cadre donne le centre du visage et son échelle [540,686,1.27]. Pour loin, il donne la position des pieds et la hauteur [540,1120,510]. Les gabarits contrôlent ces deux cas. Ils ne vérifient pas l’anatomie ni la perspective d’un dessin libre.
- visage accepte les paramètres de riso.visage. expression accepte calme, inquiet, joie, surprise ou colere. regard est un déplacement [x,y], clignements une liste d’instants de 0 à 1, voix une courbe d’ouverture. Les expressions accompagnent la respiration. Le profil de chaque personnage doit être adapté à son époque et conservé dans tout le livre.
- decor et arguments choisissent le dessin de fond et ses paramètres dans la bibliothèque du modèle. sujet accepte portrait, loin, dos, son, un objet de la source ou un module local. Le tiret retire le sujet. texte change l’onomatopée. effets accepte une liste parmi rai, reflet, lueur, pluie, ondes, oiseaux, vagues, etoiles, poussiere, eclat, vapeur, rayons. Une liste vide désactive les effets proposés. Adapter leur emplacement avec un module si nécessaire.
- Les modèles H hors portraits utilisent par défaut les calques animés publiés. Pour y remplacer ou retirer un calque, utiliser par exemple {"modele":"navire","calques":{"vol":"-"}}. Les paramètres de composition génériques tels que sujet ou effets basculent sur le dessin modulaire. natif false force ce mode.
- Pour un dessin original, fournir --modules chemin/vers/dessin.py à chaque commande. Ce fichier Python local de confiance expose MODULES, dictionnaire de fonctions (t, fiche) renvoyant du SVG. Les noms peuvent servir de sujet, décor fixe ou effet animé. Garder un fond indépendant des objets. Consulter mouvements.py pour les gestes et riso.reperage pour les aplats. Pour des calques complexes, composer renvoie directement un Plan modifiable.
- bords contient des intervalles du sujet en pixels à 1080 × 1360, par exemple [["bottom",450,630]]. Les contacts obligatoires des portraits et dos sont contrôlés par défaut. Déclarer les autres contacts nécessaires. repere donne un point du sujet. raccords en tête de fiche accepte [[1,2,"sujet",24]] pour signaler une distance supérieure à 24 pixels entre fin et début. Utiliser essai ou final sur les deux plans. Déclarer les pauses intentionnelles dans pauses, en temps normalisé.

## Tests

```sh
python -m unittest discover -s outils -p 'test_*.py'
```

Le bilan mesure les images générées ou réutilisées. Il ne mesure pas les tokens. Pour vérifier le gain, relever le quota avant et après un livre comparable, le nombre de retouches et les temps de rendu.

## Dessiner un épisode directement en Python

Dans le script du livre, choisir la palette, définir une fonction par plan et appeler `episode`. Exemple isolé pour le principe de la scène nocturne. Dessiner ensuite le vrai décor du livre.

```python
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]/'outils'))
import riso as R
import mouvements as M
from moteur import Plan, Calque
from episode import episode

R.use_palette('#7b3fe4','#7fd6c2',shadow='#000000')

def nuit(duree):
    R.use_finish('brouillon')
    fond = f'<rect width="1080" height="1360" fill="{R.INK}"/>'+R.toile(.3)
    return Plan(duree, {
        'fond': Calque(fond, False, finition='brouillon'),
        'ciel': Calque(lambda t:M.etoiles(t, [(248,246,1),(750,360,.6)]), False),
    })

if __name__ == '__main__':
    episode('horla',{1:nuit})
```

Les commandes suivantes s'appliquent aux scripts qui appellent `episode`. Les anciens livres restent autonomes.

- `python livre.py fixe 1 4` produit les poses médianes.
- `python livre.py essai 1 4` ajoute début et fin. Les deux modes utilisent la demi-taille.
- `python livre.py final 1 4 --comparer --preparer` traite les images complètes et prépare les fichiers locaux. Omettre les options inutiles.

Le moteur génère une série à environ 8 images/s avec t de 0 à 1. Le premier calque est au fond. Une chaîne SVG est rendue une fois, une fonction de t est recalculée. Pour un élément rigide, préférer une chaîne et `position=lambda t:(dx,dy)`. Les fragments ne doivent pas contenir un document SVG complet. Construire les fonctions sur une seule palette par exécution. Le cache reste limité au plan.

## Contrôles

- Déborder au dessin. Exemple pour un buste coupé : `Calque(corps, position=lambda t:(-28*t,0), marge=50, bords=(('right',960,1360),('bottom',190,1080)))`. Le moteur vérifie l'alpha avant composition à chaque image rendue. Déclarer seulement les segments devant rester couverts. Les mouvements intégrés au dessin exigent aussi des formes assez longues.
- Pour suivre un accessoire, donner à son calque un `repere=(x,y)` ou une fonction de t dans les coordonnées du dessin avant translation. Placer `[[16,17,"pomme",12]]` dans `out/episodes/<slug>/final/raccords.json` pour autoriser 12 px d'écart entre les deux plans. Le contrôle utilise les deux plans sélectionnés ensemble.
- Une pause voulue se déclare avec `pauses=((.85,1),)`. Le contrôle du mouvement compare des miniatures et repère les cycles strictement identiques. Une pause expressive, une boucle voulue ou un mouvement très fin demandent une relecture. Le contrôle ne reconnaît ni les personnages ni les erreurs anatomiques.
- `python outils/controle.py camus` relit les fichiers existants. Ajouter des numéros pour limiter le lot. Les planches de huit et le bilan sont dans `out/controle/<slug>`. Pour une retouche, ajouter `--source out/episodes/<slug>/final --comparatif`. Les boucles utilisent les durées du catalogue, hors corrections de montage locales.
- `--preparer` crée un dossier isolé contenant la sélection des JPEG, le nouvel index et un manifeste. Relire les alertes, synchroniser le dépôt et comparer l'empreinte de l'index avant intégration. Le dossier ne contient pas les sources du livre. Joindre celles-ci, vérifier les fichiers devenus inutiles et ne publier que sur demande. Aucun push automatique.

### Décalage des encres

Pour un aplat fermé, utiliser `R.reperage(d, couleur)`. Le contour noir de 7 px reste en place sur une réserve papier. À 1080 px, C1 se décale de (+12, −7) et C2 de (−9, +6). Garder ce vecteur constant sur la séquence, le réduire sur les détails et éviter de doubler un décalage existant. Référence visuelle du Horla, plan 05.
