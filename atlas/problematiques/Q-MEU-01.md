<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MEU-01 · Pédales et tringlerie

*[English version](Q-MEU-01.en.md)*

| | |
|---|---|
| Système | [Meuble et pédalier](../systemes/S-MEU.md) |
| Difficulté | ●●○○○ 2 (abordable) |
| Statut | ouvert |
| Compétences | Conception mécanique, Tribologie, Réglage et harmonisation |

## La question

Comment concevoir un pédalier précis, silencieux et réglable, avec une course et une force agréables ?

## Pourquoi ça compte

La pédale forte est utilisée presque en permanence ; une pédale qui grince, qui a du jeu ou dont le point d'action varie gêne le pianiste et se dérègle.

## Ce qu'on sait déjà

Tringlerie en bois et métal, garnitures de feutre et de cuir, ressorts de rappel. Savoir empirique des manuels de réparation.

## Pistes pour commencer

- Modèle de la chaîne pédale-étouffoirs : force à la pédale en fonction de la course
- Points de pivot sans jeu (Q-MEC-01 appliqué au pédalier)
- Réglage par vis accessibles sans démonter

## Calculs à faire

Force à la pédale = (somme des forces des étouffoirs soulevés x rapport de levier) + frottements - aide du ressort. Ordre de grandeur à mesurer.

## Mesures à faire

Force en fonction de la course, jeu mort, bruit.

## Pièces concernées

- P-MEC-BARRE-REPOS : Barre de repos des marteaux (Hammer rail), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-BARRE-ETF : Barre de soulèvement des étouffoirs (Damper lift rail), voir [Mécanique](../systemes/S-MEC.md)
- P-MEU-PEDALES : Pédales (Pedals), voir [Meuble et pédalier](../systemes/S-MEU.md)
- P-MEU-LYRE : Lyre (Pedal lyre), voir [Meuble et pédalier](../systemes/S-MEU.md)
- P-MEU-TRINGLES : Tringles et leviers de pédale (Trapwork), voir [Meuble et pédalier](../systemes/S-MEU.md)
- P-MEU-RESS-PED : Ressorts de pédale (Pedal springs), voir [Meuble et pédalier](../systemes/S-MEU.md)
- P-MEU-SOURDINE : Barre de sourdine (modérateur) (Practice (muffler) rail), voir [Meuble et pédalier](../systemes/S-MEU.md)
- P-MEU-UNACORDA : Déplacement du clavier (pédale douce de queue) (Keyboard shift (una corda)), voir [Meuble et pédalier](../systemes/S-MEU.md)

## Sources

- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2e éd., Vestal Press, 1993
- Igrec M., Pianos Inside Out, 2013

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-MEU-01** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
