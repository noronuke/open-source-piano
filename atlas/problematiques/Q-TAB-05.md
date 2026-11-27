<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-TAB-05 · Rayonnement acoustique de la table

*[English version](Q-TAB-05.en.md)*

| | |
|---|---|
| Système | [Table d'harmonie, barres et chevalets](../systemes/S-TAB.md) |
| Difficulté | ●●●●● 5 (recherche) |
| Statut | ouvert |
| Compétences | Acoustique musicale, Calcul par éléments finis, Calcul scientifique et programmation |

## La question

Comment la taille, les conditions aux limites et la structure de la table déterminent la puissance et la directivité du son, en particulier dans les graves ?

## Pourquoi ça compte

Le son entendu vient du rayonnement de la table. Comprendre comment sa taille et sa structure rayonnent permet de concevoir des pianos plus petits qui sonnent bien dans les graves.

## Ce qu'on sait déjà

Suzuki a mesuré le rayonnement d'une table ; Berthaut et Ege étudient les régimes modal et diffus ; Chabassier et coll. simulent le piano complet jusqu'au son rayonné. En dessous de la fréquence de coïncidence, la table rayonne peu efficacement.

## Pistes pour commencer

- Calcul du rayonnement (éléments finis + éléments de frontière) à partir du modèle de Q-TAB-01
- Mesures en champ proche et lointain
- Rôle du meuble et du couvercle (Q-MEU-03)

## Calculs à faire

Fréquence de coïncidence d'une plaque : fc = (c^2 / 2 pi) racine(rho h / D), D = E h^3 / (12 (1 - nu^2)). Exemple calculé pour de l'épicéa de Sitka de 8 mm (Wood Handbook : E_L = 11,9 GPa, E_R = 0,93 GPa, rho = 450 kg/m3 ; c = 343 m/s) : fc = 1,6 kHz dans le sens du fil et 5,6 kHz en travers pour la plaque nue ; les barres, qui raidissent la table en travers du fil, abaissent cette seconde valeur.

## Mesures à faire

Puissance acoustique par note, directivité, en salle sourde ou par intensimétrie.

## Pièces concernées

- P-TAB-TABLE : Table d'harmonie (Soundboard), voir [Table d'harmonie, barres et chevalets](../systemes/S-TAB.md)
- P-TAB-FILET : Filet (contour) de table (Soundboard liner (inner rim)), voir [Table d'harmonie, barres et chevalets](../systemes/S-TAB.md)
- P-CAD-CEINTURE : Ceinture (piano à queue) (Rim), voir [Cadre et structure](../systemes/S-CAD.md)
- P-MAT-FINITIONS : Vernis et finitions (Finishes), voir [Matériaux et procédés](../systemes/S-MAT.md)

## Sources

- Suzuki H., Vibration and sound radiation of a piano soundboard, JASA 80, 1986
- Ege K., Boutillon X., Rébillat M., Vibroacoustics of the piano soundboard: (non)linearity and modal properties in the low- and mid-frequency ranges, JSV 332, 2013
- Chabassier J., Chaigne A., Joly P., Modeling and simulation of a grand piano, JASA 134, 2013
- Berthaut J., Ichchou M. N., Jézéquel L., Piano soundboard: structural behavior, numerical and experimental study in the modal range, Applied Acoustics 64, 2003
- [Wood Handbook: Wood as an Engineering Material, USDA Forest Products Laboratory, FPL-GTR-282, 2021](https://research.fs.usda.gov/treesearch/62200)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-TAB-05** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
