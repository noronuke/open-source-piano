<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-TAB-01 · Modes propres de la table : modèle orthotrope

*[English version](Q-TAB-01.en.md)*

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

Plaque orthotrope : raideurs en flexion D1 = E_L h^3 / (12 (1 - nu_LR nu_RL)) dans le sens du fil et D2 = E_R h^3 / (12 (1 - nu_LR nu_RL)) en travers. Épicéas d'Amérique du Nord à 12 % d'humidité (Wood Handbook, tableaux 5-1, 5-2 et 5-3a) : module en flexion de 8,9 à 11,4 GPa (à majorer de 10 % pour avoir E_L), E_R / E_L de 0,078 (Sitka) à 0,128 (Engelmann), nu_LR = 0,37 et nu_RL = 0,04 (Sitka), densité de 390 à 470 kg/m3 (densité relative de 0,35 à 0,42). Exemple Sitka : E_L = 11,9 GPa et E_R = 0,93 GPa, environ 13 fois moins en travers (Wogram donne 20 pour 1). Premiers modes mesurés : 49 Hz pour une table de queue de concert sans cadre ni cordes, vers 60 Hz piano monté et accordé (Conklin) ; sur un droit, 115 Hz cordes tendues et 70 Hz sans cordes (Wogram).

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
- [Wood Handbook: Wood as an Engineering Material, USDA Forest Products Laboratory, FPL-GTR-282, 2021](https://research.fs.usda.gov/treesearch/62200)
- [Conklin H. A., Piano design factors: their influence on tone and acoustical performance, dans Askenfelt A. (dir.), Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/conklin/conklin.html)
- [Wogram K., The strings and the soundboard, dans Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/wogram/index.html)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-TAB-01** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
