<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-CLA-05 · Claviers à touches étroites

*[English version](Q-CLA-05.en.md)*

| | |
|---|---|
| Système | [Clavier](../systemes/S-CLA.md) |
| Difficulté | ●●○○○ 2 (abordable) |
| Statut | ouvert |
| Compétences | Conception mécanique, CAO paramétrique, Pratique pianistique |

## La question

Peut-on proposer, avec la même mécanique, un clavier aux touches plus étroites pour les petites mains, et que faut-il changer ?

## Pourquoi ça compte

Une grande partie des pianistes ont des mains trop petites pour certaines oeuvres sur un clavier standard. Des claviers à touches étroites existent, mais restent rares et chers.

## Ce qu'on sait déjà

Des claviers réduits sont fabriqués par quelques artisans et défendus par des associations de pianistes. L'octave d'un clavier moderne mesure 164 à 165 mm ; le format dit 7/8, mis au point dans les années 1970, la ramène à 140 mm, le format 15/16 à 152 mm, et il existe un format à 130 mm (Wikipédia, Musical keyboard).

## Pistes pour commencer

- Paramétrer la largeur des touches dans le modèle CAO
- Lister ce qui change : touches, châssis, mécanique (pas de note), étouffoirs, ou seulement les touches avec une mécanique standard
- Clavier interchangeable sur un même piano

## Calculs à faire

Pas d'une touche blanche : largeur d'octave / 7, soit 165 / 7 = 23,6 mm sur un clavier standard et 140 / 7 = 20 mm au format 7/8 ; vérifier la géométrie des touches coudées si la mécanique garde son pas d'origine.

## Mesures à faire

Largeur d'octave, empans de pianistes volontaires, essais de jeu.

## Pièces concernées

- P-CLA-TOUCHE : Touche (Key), voir [Clavier](../systemes/S-CLA.md)
- P-CLA-CHASSIS : Châssis de clavier (Key frame), voir [Clavier](../systemes/S-CLA.md)

## Sources

- [PASK, Pianists for Alternatively Sized Keyboards (association de pianistes)](https://paskpiano.org/)
- [Wikipédia (en), Musical keyboard](https://en.wikipedia.org/wiki/Musical_keyboard)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-CLA-05** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
