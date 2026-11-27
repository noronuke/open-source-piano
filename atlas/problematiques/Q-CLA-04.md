<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-CLA-04 · Raideur et matériau des touches

*[English version](Q-CLA-04.en.md)*

| | |
|---|---|
| Système | [Clavier](../systemes/S-CLA.md) |
| Difficulté | ●●○○○ 2 (abordable) |
| Statut | ouvert |
| Compétences | Résistance des matériaux, Science du bois, Science des matériaux |

## La question

Quelle flexion de la touche est acceptable, et quels bois ou matériaux de substitution (bois locaux, lamellé, composites) gardent raideur et légèreté ?

## Pourquoi ça compte

Une touche qui fléchit absorbe une partie du geste et rend le contrôle moins précis, surtout sur les touches longues du piano à queue et des basses.

## Ce qu'on sait déjà

Les touches sont traditionnellement en épicéa, tilleul ou pin, essences légères et raides. Les bois disponibles en qualité lutherie se raréfient ; les composites existent sur certains claviers modernes.

## Pistes pour commencer

- Calcul de flexion par note, avec les vraies sections
- Comparer épicéa, tilleul, peuplier, pin local, lamellé et sandwich bois-fibre
- Section optimisée (hauteur variable) à masse égale

## Calculs à faire

Approximation de la touche en console encastrée au balancier, chargée au bout : f = F L^3 / (3 E I), avec I = b h^3 / 12. Exemple calculé : F = 1 N, L = 0,25 m, E = 10 GPa, b = 22 mm, h = 25 mm donnent I = 2,9 x 10^-8 m^4 et f = 0,018 mm. En jeu fort, l'effort au doigt peut atteindre l'équivalent de plusieurs kilogrammes (Conklin) : à 30 N, la flèche passe à environ 0,55 mm, soit plus de 5 % d'un enfoncement de 10 mm. La flèche varie comme L^3 / h^3 : une touche deux fois plus longue à section égale fléchit huit fois plus.

## Mesures à faire

Flèche sous charge connue, masse et position du centre de gravité de chaque touche, module des bois utilisés.

## Pièces concernées

- P-CLA-TOUCHE : Touche (Key), voir [Clavier](../systemes/S-CLA.md)

## Sources

- [Wood Handbook: Wood as an Engineering Material, USDA Forest Products Laboratory, FPL-GTR-282, 2021](https://research.fs.usda.gov/treesearch/62200)
- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2e éd., Vestal Press, 1993
- [Conklin H. A., Piano design factors: their influence on tone and acoustical performance, dans Askenfelt A. (dir.), Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/conklin/conklin.html)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-CLA-04** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
