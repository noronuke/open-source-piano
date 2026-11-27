<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-COR-03 · Tenue des chevilles dans le sommier

*[English version](Q-COR-03.en.md)*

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

Sommiers en érable ou hêtre lamellés croisés ; chevilles filetées de 7,1 mm (0,281 pouce) enfoncées dans un trou de 0,925 à 0,975 fois leur diamètre. Un brevet de 1956 juge idéal un couple de 50 à 100 livres-pouces (5,6 à 11,3 N.m) tenu toute la vie de l'instrument, dit lâche une cheville à 35 livres-pouces (4 N.m) ou moins, et rapporte un essai où, après trois cycles humide-sec, le couple des chevilles d'un sommier ordinaire était tombé de 240 à environ 20 livres-pouces (27 à 2,3 N.m) (brevet US 2 736 224). Il existe des sommiers en bois densifié.

## Pistes pour commencer

- Banc de couple de cheville (clé dynamométrique), mesures en fonction du diamètre de perçage et de l'essence
- Sommier lamellé collé en atelier (Q-CAD-03)
- Effet de l'humidité sur le couple (cycles)

## Calculs à faire

Couple de maintien nécessaire > T x r (T tension, r rayon de la cheville) : 750 N x 3,57 mm = 2,7 N.m. Le brevet US 2 736 224 fait le même calcul (250 livres x 0,14 pouce = 35 livres-pouces, soit 1 112 N x 3,56 mm = 4,0 N.m) et juge idéal un couple de 1,4 à 2,9 fois ce minimum (50 à 100 livres-pouces).

## Mesures à faire

Couple de rotation et de décollement de chevilles dans des éprouvettes de sommier, avant et après cycles d'humidité.

## Pièces concernées

- P-COR-CHEVILLE : Cheville d'accord (Tuning pin), voir [Cordes et accord](../systemes/S-COR.md)
- P-COR-SOMMIER : Sommier de chevilles (Pinblock (wrest plank)), voir [Cordes et accord](../systemes/S-COR.md)

## Sources

- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2e éd., Vestal Press, 1993
- Igrec M., Pianos Inside Out, 2013
- [Wood Handbook: Wood as an Engineering Material, USDA Forest Products Laboratory, FPL-GTR-282, 2021](https://research.fs.usda.gov/treesearch/62200)
- [Trinkle C., Pin block, brevet US 2 736 224, 1956](https://patents.google.com/patent/US2736224A/en)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-COR-03** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
