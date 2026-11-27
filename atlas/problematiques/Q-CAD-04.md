<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-CAD-04 · Raideur de la structure en bois

*[English version](Q-CAD-04.en.md)*

| | |
|---|---|
| Système | [Cadre et structure](../systemes/S-CAD.md) |
| Difficulté | ●●●○○ 3 (intermédiaire) |
| Statut | ouvert |
| Compétences | Résistance des matériaux, Calcul par éléments finis, Science du bois |

## La question

Quelle raideur doivent avoir barrage, ceinture et poutres pour que l'accord et la table ne bougent pas, et comment l'obtenir avec moins de bois ?

## Pourquoi ça compte

La structure en bois porte une partie de la charge et stabilise la table. Trop souple, l'accord bouge avec le climat ; trop lourde, le piano devient intransportable.

## Ce qu'on sait déjà

Barrages à poteaux massifs dans les droits, ceinture lamellée et poutres dans les queues. Peu de calculs publiés.

## Pistes pour commencer

- Modèle de la structure complète cadre plus bois
- Étudier la part de charge reprise par le bois
- Structures allégées (caissons, lamellé)

## Calculs à faire

Raideur relative : comparer E I des poteaux et du cadre ; à section égale, le bois (E de l'ordre de 10 GPa dans le sens du fil, Wood Handbook) contribue peu face à la fonte grise (E de 69 à 145 GPa selon la classe, Wikipédia, Gray iron).

## Mesures à faire

Déformations avec jauges lors de l'accord et des variations d'humidité.

## Pièces concernées

- P-CAD-BARRAGE : Barrage (piano droit) (Back frame (back posts)), voir [Cadre et structure](../systemes/S-CAD.md)
- P-CAD-CEINTURE : Ceinture (piano à queue) (Rim), voir [Cadre et structure](../systemes/S-CAD.md)
- P-CAD-POUTRES : Poutres (piano à queue) (Beams (braces)), voir [Cadre et structure](../systemes/S-CAD.md)

## Sources

- Conklin H. A., Design and tone in the mechanoacoustic piano. Part II: Piano structure, JASA 100, 1996
- [Wood Handbook: Wood as an Engineering Material, USDA Forest Products Laboratory, FPL-GTR-282, 2021](https://research.fs.usda.gov/treesearch/62200)
- [Wikipédia (en), Gray iron (classes ASTM A48, d'après Schweitzer 2003)](https://en.wikipedia.org/wiki/Gray_iron)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-CAD-04** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
