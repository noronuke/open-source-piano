<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MES-01 · Banc de poids de touche statique et dynamique

*[English version](Q-MES-01.en.md)*

| | |
|---|---|
| Système | [Mesure, réglage et outillage](../systemes/S-MES.md) |
| Difficulté | ●●○○○ 2 (abordable) |
| Statut | ouvert |
| Compétences | Électronique et capteurs, Métrologie et protocoles d'essai, Calcul scientifique et programmation, Conception mécanique |

## La question

Construire un banc libre qui mesure poids d'enfoncement, de remontée, frottement et inertie des touches, reproductible d'un atelier à l'autre.

## Pourquoi ça compte

Sans banc de poids de touche partagé, on ne peut ni comparer des mécaniques ni valider une modification. C'est le premier outil du projet.

## Ce qu'on sait déjà

Méthode manuelle aux poids calibrés (Stanwood) ; quelques bancs motorisés existent dans l'industrie et la recherche.

## Pistes pour commencer

- Banc à cellule de force et vis motorisée, microcontrôleur et logiciel libre
- Mesure de la courbe force-course complète, pas seulement des poids statiques
- Protocole de comparaison entre ateliers

## Calculs à faire

Étalonnage de la cellule de force et incertitude : les techniciens visent des écarts entre notes voisines dans plus ou moins 2 g (Igrec), et un pianiste sent 0,5 g de différence de masse de marteau (Stanwood) ; le banc doit donc mesurer nettement mieux que le gramme, par exemple à 0,5 g près (objectif proposé par le projet).

## Mesures à faire

Courbes force-course de touches et de notes complètes.

## Pièces concernées

- P-MES-POIDS : Jeu de poids de touche (Key weights), voir [Mesure, réglage et outillage](../systemes/S-MES.md)
- P-MES-BANC-MEC : Gabarit de mécanique (banc d'une note) (Action model (one-note jig)), voir [Mesure, réglage et outillage](../systemes/S-MES.md)

## Sources

- [Stanwood D., Down Weight versus Equation Piano Key Balancing: Shifting the Paradigm, 2014 (renvoie à l'équation d'équilibre publiée dans le Piano Technicians Journal, février 2000)](http://www.stanwoodpiano.com/june2014.pdf)
- Askenfelt A., Jansson E. V., From touch to string vibrations. II: The motion of the key and hammer, JASA 90, 1991
- [Igrec M., Pianos Inside Out, 2013, chapitre 9 « Touch, Geometry, and Playability » (pages publiées par l'auteur)](https://www.pianosinsideout.com/action.pdf)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-MES-01** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
