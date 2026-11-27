<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-COR-03 · Tenue des chevilles dans le sommier

| | |
|---|---|
| Système | [Cordes et accord](../systemes/S-COR.md) |
| Difficulté | ●●●○○ 3 (intermédiaire) |
| Statut | ouvert |
| Compétences | Science du bois, Tribologie, Résistance des matériaux, Accord |

## La question

Quel sommier (essence, lamellation, sens des fils) et quel ajustement de cheville donnent un couple régulier, durable et peu sensible à l'humidité ?

## Pourquoi ça compte

Si la cheville tourne trop facilement, l'accord ne tient pas ; trop dur, on ne peut pas accorder finement. Le sommier vieillit et se fend.

## Ce qu'on sait déjà

Sommiers en érable ou hêtre lamellés croisés ; chevilles filetées de l'ordre de 7 mm enfoncées dans un trou plus petit. Les couples visés sont de l'ordre de 10 à 20 N.m selon les sources de métier (à vérifier). Il existe des sommiers en bois densifié.

## Pistes pour commencer

- Banc de couple de cheville (clé dynamométrique), mesures en fonction du diamètre de perçage et de l'essence
- Sommier lamellé collé en atelier (Q-CAD-03)
- Effet de l'humidité sur le couple (cycles)

## Calculs à faire

Couple de maintien nécessaire > T x r_enroulement (T tension, r rayon de la cheville), soit environ 750 N x 3,5 mm = 2,6 N.m : le couple de frottement doit être plusieurs fois supérieur pour la stabilité, à vérifier.

## Mesures à faire

Couple de rotation et de décollement de chevilles dans des éprouvettes de sommier, avant et après cycles d'humidité.

## Pièces concernées

- P-COR-CHEVILLE : Cheville d'accord (Tuning pin), voir [Cordes et accord](../systemes/S-COR.md)
- P-COR-SOMMIER : Sommier de chevilles (Pinblock (wrest plank)), voir [Cordes et accord](../systemes/S-COR.md)

## Sources

- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2e éd., Vestal Press, 1993
- Igrec M., Pianos Inside Out, 2013
- Wood Handbook: Wood as an Engineering Material, USDA Forest Products Laboratory, FPL-GTR-282, 2021

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-COR-03** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Un chiffre marqué « à vérifier » attend une source ou une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
