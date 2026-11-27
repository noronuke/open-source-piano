<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MEC-12 · Mécanique d'étude imprimable (jalon 1)

*[English version](Q-MEC-12.en.md)*

| | |
|---|---|
| Système | [Mécanique](../systemes/S-MEC.md) |
| Difficulté | ●●○○○ 2 (abordable) |
| Statut | en cours |
| Compétences | CAO paramétrique, Impression 3D, Réglage et harmonisation, Métrologie et protocoles d'essai |

## La question

Rendre la mécanique d'une note fabricable avec une imprimante 3D et quelques pièces du commerce, réglable comme une vraie, à partir de cotes mesurées et libres.

## Pourquoi ça compte

C'est le premier objet du projet : une note qu'on peut fabriquer, régler et étudier chez soi. Elle sert de banc pour presque toutes les autres problématiques.

## Ce qu'on sait déjà

Des mécaniques de démonstration imprimées existent en ligne, sans prétention de réglage réel. Le projet dispose d'un modèle paramétrique d'une note de droit, dont les cotes doivent encore être remplacées par des mesures libres (voir mecanique/).

## Pistes pour commencer

- Relever les cotes de la campagne de mesures (mesures/campagne.md)
- Choisir les pièces à imprimer et celles à acheter (axes, ressorts, feutres)
- Valider qu'elle se règle avec les gestes et réglages habituels

## Calculs à faire

Rapport de levier et équilibre (Q-MEC-02, Q-CLA-01) ; tolérances d'impression et jeux des axes (Q-MAT-03).

## Mesures à faire

Cotes réelles des pièces imprimées, poids de touche, distance d'échappement, répétition.

## Pièces concernées

- P-MEC-BASCULE-D : Chevalet (bascule) de droit (Upright wippen), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-NOIX-D : Noix de droit (Upright hammer butt), voir [Mécanique](../systemes/S-MEC.md)
- P-MES-BANC-MEC : Gabarit de mécanique (banc d'une note) (Action model (one-note jig)), voir [Mesure, réglage et outillage](../systemes/S-MES.md)

## Sources

- [mecanique/README.md, Open Source Piano](https://github.com/noronuke/open-source-piano/blob/main/mecanique/README.md)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-MEC-12** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
