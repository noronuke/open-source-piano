# Les formats de fichiers

La règle : **une source qu'on peut modifier avec un logiciel libre, plus un format que tout le monde
ouvre.**

| Quoi | Source (là où on modifie) | Échange (ce que tout le monde ouvre) |
|---|---|---|
| Pièces et ensembles 3D | FreeCAD `.FCStd` (1.1 ou plus) **ou** code CadQuery `.py` | `.step` |
| Plans 2D, tracés de découpe | `.dxf` ou `.svg` | `.pdf` à l'échelle, avec cartouche |
| Impression 3D | jamais une source | `.3mf` ou `.stl`, fabriqués à partir de la source |
| Cotes, nomenclatures, glossaire | `.csv` | le même |
| Textes et notices | Markdown `.md` | le même |
| Photos, schémas | `.jpg`, `.png`, `.svg` | les mêmes |
| Vue 3D dans un navigateur | fabriquée | `.glb` |

## Pourquoi deux façons de faire de la 3D

- **Le code (CadQuery)** : le modèle est un texte. Chaque cote changée se voit ligne par ligne, et une
  machine refabrique tous les fichiers à chaque modification. C'est la forme du modèle de départ.
- **FreeCAD** : pour ceux qui dessinent à la souris. Son fichier est une archive : git ne sait pas
  montrer ce qui a changé dedans. On y remédie en joignant toujours le `.step`, et en décrivant le
  changement en une phrase.

Un logiciel propriétaire n'est pas interdit chez vous. Mais sa source ne suffit pas : le `.step` est
obligatoire, sinon votre apport ne peut pas entrer. C'est la licence elle-même qui le demande.

## Ce qui se refabrique ne s'archive pas

Les `.step`, `.stl`, `.3mf`, `.glb` et `.pdf` sortent des sources. Ils sont joints à chaque version
publiée, pas enregistrés à chaque modification : le dépôt reste léger. Exception : un `.step` déposé
par quelqu'un qui n'a pas de source libre est, lui, une source.

## Le CSV

UTF-8, virgule comme séparateur, point comme signe décimal, une ligne d'en-tête, des guillemets autour
des textes qui contiennent une virgule. Avec un tableur français : ouvrir par « importer », pas par
double-clic.

## Les unités

Millimètres, grammes, newtons, hertz, cents, degrés. Pas de pouces, pas de livres : on convertit avant
de déposer, et on garde la valeur d'origine dans la remarque.

## Les notes

Par leur numéro de touche, de 1 à 88, suivi du nom international : touche 1, A0 ; touche 40, C4 ;
touche 49, A4 ; touche 88, C8. Le « la 3 » français et le « A4 » anglais sont la même note : sans le
numéro, on se trompe.

## Les noms de fichiers

Minuscules, sans accent ni espace, des tirets : `mecanique/droit/noix.step`. Pas de « v2 » ni de
« final » : git tient les versions.

## Les vocabulaires

Les noms de pièces suivent `glossaire/glossaire.csv`. Si une pièce n'y est pas, ajoutez-la.
