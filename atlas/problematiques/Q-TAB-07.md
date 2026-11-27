<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-TAB-07 · Fentes et perte de bombé

*[English version](Q-TAB-07.en.md)*

| | |
|---|---|
| Système | [Table d'harmonie, barres et chevalets](../systemes/S-TAB.md) |
| Difficulté | ●●●○○ 3 (intermédiaire) |
| Statut | ouvert |
| Compétences | Science du bois, Ébénisterie et lutherie, Résistance des matériaux |

## La question

Pourquoi les tables se fendent et perdent leur bombé (compression du bois sous l'effet de l'humidité), et comment le prévenir ?

## Pourquoi ça compte

Les fentes et la perte de bombé sont les maladies les plus courantes des tables anciennes. Elles coûtent cher à réparer.

## Ce qu'on sait déjà

Le bois comprimé en saison humide (table gonflée contre ses barres) se déforme de façon permanente ; en saison sèche, il se rétracte et fend. On parle de compression set ; l'humidité d'assemblage en usine est un paramètre clé.

## Pistes pour commencer

- Modèle mécano-sorptif simple de la table sous cycles d'humidité
- Choisir l'humidité d'assemblage selon le climat de destination
- Collages et barres qui limitent la compression

## Calculs à faire

Retrait de l'épicéa de Sitka du vert à l'anhydre : 4,3 % radial et 7,5 % tangentiel (Wood Handbook, tableau 4-3) ; supposé linéaire sous le point de saturation des fibres (environ 30 %, équation 4-9), cela fait 0,14 % radial et 0,25 % tangentiel par point d'humidité du bois. Sur 1 m de table débitée sur quartier, en travers du fil, 1 point d'humidité en plus donne environ 1,4 mm de gonflement, empêché par les barres, d'où la compression.

## Mesures à faire

Humidité du bois, largeur des fentes, flèche de la table au fil des saisons.

## Pièces concernées

- P-TAB-TABLE : Table d'harmonie (Soundboard), voir [Table d'harmonie, barres et chevalets](../systemes/S-TAB.md)

## Sources

- [Wood Handbook: Wood as an Engineering Material, USDA Forest Products Laboratory, FPL-GTR-282, 2021](https://research.fs.usda.gov/treesearch/62200)
- [Wikipédia (en), Equilibrium moisture content](https://en.wikipedia.org/wiki/Equilibrium_moisture_content)
- Conklin H. A., Design and tone in the mechanoacoustic piano. Part II: Piano structure, JASA 100, 1996

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-TAB-07** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
