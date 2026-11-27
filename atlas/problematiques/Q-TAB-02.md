<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-TAB-02 · Bombé et charge des cordes sur le chevalet

*[English version](Q-TAB-02.en.md)*

| | |
|---|---|
| Système | [Table d'harmonie, barres et chevalets](../systemes/S-TAB.md) |
| Difficulté | ●●●●○ 4 (avancé) |
| Statut | ouvert |
| Compétences | Résistance des matériaux, Science du bois, Calcul par éléments finis |

## La question

Quel bombé et quelle charge donner à la table pour qu'elle résiste à l'appui des cordes pendant des décennies sans perdre sa réponse ?

## Pourquoi ça compte

Le bombé permet à la table de supporter l'appui des cordes sur le chevalet et participe à sa raideur. Il diminue avec les années, et avec lui la qualité du son.

## Ce qu'on sait déjà

Mamou-Mani et coll. ont simulé l'effet de la charge sur les modes ; Conklin discute bombé et charge. Le bombé est obtenu par barres cintrées ou par collage sur forme ; l'appui des cordes est réglé par la hauteur du chevalet.

## Pistes pour commencer

- Calcul non linéaire (grands déplacements) de la table bombée sous charge
- Mesure du bombé et de la charge sur pianos neufs et anciens
- Barres en lamellé pour garder le bombé

## Calculs à faire

Appui d'une corde sur le chevalet : F = T (sin alpha1 + sin alpha2), alpha angles de part et d'autre. Exemple calculé, avec un angle supposé qu'il faut mesurer : 1 degré de chaque côté et T = 750 N donnent 26 N par corde ; 220 cordes à ce régime font environ 5,8 kN, soit de l'ordre de 600 kgf.

## Mesures à faire

Flèche de la table (règle et comparateur), angle des cordes au chevalet (jauge), évolution dans le temps.

## Pièces concernées

- P-TAB-TABLE : Table d'harmonie (Soundboard), voir [Table d'harmonie, barres et chevalets](../systemes/S-TAB.md)
- P-TAB-BARRES : Barres de table (Ribs), voir [Table d'harmonie, barres et chevalets](../systemes/S-TAB.md)
- P-TAB-CHEV-AIG : Chevalet principal (aigus et médium) (Long (treble) bridge), voir [Table d'harmonie, barres et chevalets](../systemes/S-TAB.md)

## Sources

- Mamou-Mani A., Frelat J., Besnainou C., Numerical simulation of a piano soundboard under downbearing, JASA 123, 2008
- Conklin H. A., Design and tone in the mechanoacoustic piano. Part II: Piano structure, JASA 100, 1996
- Chaigne A., Cotté B., Viggiano R., Dynamical properties of piano soundboards, JASA 133, 2013

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-TAB-02** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
