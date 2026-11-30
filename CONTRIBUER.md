# Contribuer

*[English version](CONTRIBUTING.md)*

Merci d'être là. Il y a deux portes, et la première ne demande aucun outil.

## Sans git : écrire

Postez une mesure, une traduction, un croquis, une photo, un fichier, une critique, un compte rendu
de fabrication. Un référent reporte votre apport dans ce dépôt et vous cite. C'est une contribution
à part entière.

- **Une mesure, une erreur, un danger :** les formulaires des
  [Issues](https://github.com/noronuke/open-source-piano/issues/new/choose). Ils disent quoi remplir.
- **Une question, une idée, une présentation :** les
  [Discussions](https://github.com/noronuke/open-source-piano/discussions).
- **Le forum :** [open-source-piano.discourse.group](https://open-source-piano.discourse.group), ouvert sans compte GitHub, traduit
  entre le français et l'anglais. Commencez par la [charte](https://open-source-piano.discourse.group/t/la-charte-du-forum-les-regles-en-une-page/15).

Les cotes à relever en premier sont dans [`mesures/campagne.md`](mesures/campagne.md).

## Avec git : une proposition de modification

1. Ouvrez d'abord une discussion si le changement est important : une cote partagée, un matériau,
   une façon de fabriquer.
2. Travaillez sur une branche, proposez la modification, décrivez ce qui change et pourquoi.
3. Signez chaque modification : `git commit -s`. La ligne « Signed-off-by » vaut certificat d'origine
   (https://developercertificate.org) : vous certifiez avoir le droit de donner ce que vous donnez,
   sous les licences du projet.
4. Le référent du sous-projet relit. Une cote de `mesures/interfaces.csv` demande l'accord des
   référents concernés.

## Les règles

### 1. Rien qui ne soit à vous

Vos propres mesures, vos propres dessins, vos propres photos. Pas de page de catalogue, pas de
support de cours, pas de plan de fabricant, pas de fichier trouvé sans licence libre. Un lien vers la
source est toujours permis.

Une cote relevée sur un instrument est un fait : elle est libre. Dites seulement où vous l'avez prise.
Le nom du propriétaire et le numéro de série ne se donnent pas.

### 2. Une source modifiable, plus un format que tout le monde ouvre

| Quoi | Source | Échange |
|---|---|---|
| Pièces et ensembles 3D | FreeCAD `.FCStd` (1.1 ou plus) ou code CadQuery `.py` | `.step` |
| Plans, tracés de découpe | `.dxf` ou `.svg` | `.pdf` à l'échelle |
| Cotes, nomenclatures | `.csv` (UTF-8, virgule, point décimal) | le même |
| Textes | Markdown `.md` | le même |

Si vous dessinez avec un logiciel propriétaire, le `.step` est obligatoire : sans lui, votre apport ne
peut pas entrer. Le détail est dans [`docs/formats.md`](docs/formats.md).

### 3. Chaque cote dit d'où elle vient

Valeur, unité, source, niveau de confiance. Les niveaux : *mesurée, mesure publiée, fournisseur,
dessin, réglage standard, estimée, calculée*. La façon de mesurer et de le dire est dans
[`docs/mesurer.md`](docs/mesurer.md).

### 4. Les unités et les notes

Millimètres, grammes, newtons, hertz, cents, degrés. Les notes par leur numéro de touche, de 1 à 88,
suivi du nom international : touche 49, A4.

### 5. « En recherche » n'est pas « validé »

Chaque sous-projet a deux dossiers : `recherche/` (en cours, peut être faux) et `valide/` (relu,
essayé). Rien n'entre dans `valide/` sans relecture. Pour ce qui tient de la tension, lisez
[`DANGERS.md`](DANGERS.md).

### 6. Les marques et les brevets

Une marque se cite comme source d'une mesure, jamais comme nom d'une pièce. Signalez tout mécanisme
que vous savez protégé par un brevet de moins de vingt ans.

### 7. Les noms de fichiers

En minuscules, sans accent ni espace, avec des tirets. Pas de « v2 » ni de « final » : git tient les
versions.

## Proposer un grand changement

Une proposition dont le titre commence par « Proposition : » (formulaire « Proposition » des Issues,
ou un sujet du forum). Quatorze jours de discussion. Sans objection argumentée,
la proposition passe ; sinon le référent, puis le fondateur, tranchent. La décision et ses raisons
sont notées dans [`decisions/`](decisions/).

## La conduite

Voir [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md) : on critique les idées, pas les personnes.
