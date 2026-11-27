<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-COR-04 · Stabilité de l'accord

*[English version](Q-COR-04.en.md)*

| | |
|---|---|
| Système | [Cordes et accord](../systemes/S-COR.md) |
| Difficulté | ●●●●○ 4 (avancé) |
| Statut | ouvert |
| Compétences | Accord, Tribologie, Science du bois, Métrologie et protocoles d'essai |

## La question

D'où viennent les dérives d'accord (frottements aux points de renvoi, fluage, cheville, table, climat) et comment les réduire dès la conception ?

## Pourquoi ça compte

La stabilité de l'accord est ce que l'accordeur et le propriétaire jugent en premier. Elle dépend de toute la chaîne : cheville, frottements aux points de renvoi, table, cadre, climat.

## Ce qu'on sait déjà

Les causes sont connues qualitativement (frottement à la barre de pression et aux agrafes, rotation et flexion de la cheville, fluage du bois, humidité), mais peu chiffrées publiquement. Les techniciens « fixent » la cheville et égalisent la tension entre segments.

## Pistes pour commencer

- Suivi de l'accord note par note sur plusieurs semaines avec un enregistreur et un hygromètre
- Mesurer le frottement de la corde aux points de renvoi (diminution par polissage, graphite)
- Modèle de la tension par segments séparés par des frottements

## Calculs à faire

Variation de fréquence pour une variation de tension : df / f = dT / (2T). Un cent = 0,058 % de fréquence, soit 0,12 % de tension, environ 0,9 N sur 750 N.

## Mesures à faire

Écart d'accord dans le temps (cents), humidité et température, tension par segment (méthode de vibration des longueurs mortes).

## Pièces concernées

- P-COR-LISSE : Corde lisse (Plain string), voir [Cordes et accord](../systemes/S-COR.md)
- P-COR-CHEVILLE : Cheville d'accord (Tuning pin), voir [Cordes et accord](../systemes/S-COR.md)
- P-COR-AGRAFE : Agrafe (Agraffe), voir [Cordes et accord](../systemes/S-COR.md)
- P-COR-BARRE-PRESS : Barre de pression (capodastre) (Pressure bar (capo d'astro)), voir [Cordes et accord](../systemes/S-COR.md)
- P-COR-POINTE-CHE : Pointe de chevalet (Bridge pin), voir [Cordes et accord](../systemes/S-COR.md)
- P-MES-CLE : Clé d'accord (Tuning lever (hammer)), voir [Mesure, réglage et outillage](../systemes/S-MES.md)

## Sources

- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2e éd., Vestal Press, 1993
- Giordano N., Physics of the Piano, Oxford University Press, 2010

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-COR-04** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
