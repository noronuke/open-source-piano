<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-TAB-01 · Modes propres de la table : modèle orthotrope

| | |
|---|---|
| Système | [Table d'harmonie, barres et chevalets](../systemes/S-TAB.md) |
| Difficulté | ●●●●○ 4 (avancé) |
| Statut | ouvert |
| Compétences | Calcul par éléments finis, Science du bois, Dynamique et vibrations, Calcul scientifique et programmation |

## La question

Construire un modèle libre (éléments finis) de la table d'harmonie barrée et bombée qui prédit ses fréquences propres et ses formes modales.

## Pourquoi ça compte

Les modes propres de la table décident de la façon dont chaque note est rayonnée. Un modèle libre et validé permettrait de concevoir une table au lieu de la copier.

## Ce qu'on sait déjà

Modèles éléments finis de tables (Berthaut et coll., Mamou-Mani et coll., Chabassier et coll.) ; mesures modales jusqu'à quelques centaines de hertz (Suzuki, Ege et coll.). Le bois est orthotrope : environ dix à vingt fois plus raide dans le sens du fil.

## Pistes pour commencer

- Modèle libre en coques orthotropes (FreeCAD FEM, Code_Aster ou Elmer) d'une table barrée
- Validation contre des mesures modales d'une vraie table (Q-MES-03)
- Étude de sensibilité : épaisseur, barres, contour, bombé

## Calculs à faire

Plaque orthotrope : raideurs en flexion D1 = E_L h^3 / (12 (1 - nu_LR nu_RL)) dans le sens du fil et D2 = E_R h^3 / (12 (1 - nu_LR nu_RL)) en travers. Épicéa : E_L de 10 à 16 GPa, E_R de 0,6 à 1 GPa, rho de 380 à 470 kg/m3 (Wood Handbook, à vérifier). Premiers modes d'une table montée de l'ordre de 50 à 100 Hz, à vérifier.

## Mesures à faire

Fréquences et formes modales d'une table nue puis montée, propriétés du bois utilisé.

## Pièces concernées

- P-TAB-TABLE : Table d'harmonie (Soundboard), voir [Table d'harmonie, barres et chevalets](../systemes/S-TAB.md)
- P-TAB-BARRES : Barres de table (Ribs), voir [Table d'harmonie, barres et chevalets](../systemes/S-TAB.md)
- P-TAB-FILET : Filet (contour) de table (Soundboard liner (inner rim)), voir [Table d'harmonie, barres et chevalets](../systemes/S-TAB.md)

## Sources

- Berthaut J., Ichchou M. N., Jézéquel L., Piano soundboard: structural behavior, numerical and experimental study in the modal range, Applied Acoustics 64, 2003
- Mamou-Mani A., Frelat J., Besnainou C., Numerical simulation of a piano soundboard under downbearing, JASA 123, 2008
- Ege K., Boutillon X., Rébillat M., Vibroacoustics of the piano soundboard: (non)linearity and modal properties in the low- and mid-frequency ranges, JSV 332, 2013
- Suzuki H., Vibration and sound radiation of a piano soundboard, JASA 80, 1986
- [Wikipédia (en), Orthotropic material](https://en.wikipedia.org/wiki/Orthotropic_material)
- Wood Handbook: Wood as an Engineering Material, USDA Forest Products Laboratory, FPL-GTR-282, 2021

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-TAB-01** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Un chiffre marqué « à vérifier » attend une source ou une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
