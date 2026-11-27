<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MEC-10 · Tolérances et dispersion sur 88 notes

*[English version](Q-MEC-10.en.md)*

| | |
|---|---|
| Système | [Mécanique](../systemes/S-MEC.md) |
| Difficulté | ●●●○○ 3 (intermédiaire) |
| Statut | ouvert |
| Compétences | Fabrication et usinage, Métrologie et protocoles d'essai, CAO paramétrique, Industrialisation et coûts |

## La question

Quelles tolérances de fabrication garantissent qu'une mécanique se règle en quelques heures, et comment les tenir en petite série ?

## Pourquoi ça compte

Une mécanique fabriquée avec de mauvaises tolérances demande des heures de réglage note par note ; avec de bonnes tolérances, le réglage devient une vérification.

## Ce qu'on sait déjà

Les fabricants industriels tiennent leurs tolérances par des gabarits et des pièces moulées ; ces tolérances ne sont pas publiées. Le projet doit établir les siennes, à partir des cotes partagées (mesures/interfaces.csv).

## Pistes pour commencer

- Chaîne de cotes de la touche au marteau : quelles cotes sont critiques, lesquelles sont rattrapées par un réglage
- Analyse de sensibilité sur le modèle paramétrique
- Gabarits de perçage et de montage libres

## Calculs à faire

Chaîne de cotes : tolérance résultante dans le pire cas = somme des tolérances ; statistique = racine de la somme des carrés.

## Mesures à faire

Dispersion réelle de cotes sur des mécaniques existantes (campagne de mesures), temps de réglage par note.

## Pièces concernées

- P-CLA-BARRE-BAL : Barre de balancier (Balance rail), voir [Clavier](../systemes/S-CLA.md)
- P-MEC-BASCULE-D : Chevalet (bascule) de droit (Upright wippen), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-MANCHE : Manche de marteau (Hammer shank), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-AXE : Axe (centre) (Centre pin), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-BARRE-CENT : Barre de centres (Main action rail), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-CONSOLES : Consoles de mécanique (Action brackets), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-FIL-ETF-D : Fil d'étouffoir de droit (Upright damper wire), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-BASCULE-Q : Chevalet à répétition double (Grand repetition wippen), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-BARRE-MART-Q : Barre de marteaux (queue) (Hammer flange rail), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-BARRE-CHEV-Q : Barre des chevalets (queue) (Wippen rail), voir [Mécanique](../systemes/S-MEC.md)

## Sources

- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2e éd., Vestal Press, 1993

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-MEC-10** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
