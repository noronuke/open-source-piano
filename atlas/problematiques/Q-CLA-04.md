<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-CLA-04 · Raideur et matériau des touches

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

Flèche d'une poutre en appui (balancier) chargée au bout : f = F L^3 / (3 E I), I = b h^3 / 12. Exemple indicatif : F = 1 N, L = 0,25 m, E = 10 GPa, b = 22 mm, h = 25 mm donne une flèche de l'ordre de 0,02 mm, à vérifier.

## Mesures à faire

Flèche sous charge connue, masse et position du centre de gravité de chaque touche, module des bois utilisés.

## Pièces concernées

- P-CLA-TOUCHE : Touche (Key), voir [Clavier](../systemes/S-CLA.md)

## Sources

- Wood Handbook: Wood as an Engineering Material, USDA Forest Products Laboratory, FPL-GTR-282, 2021
- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2e éd., Vestal Press, 1993

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-CLA-04** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Un chiffre marqué « à vérifier » attend une source ou une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
