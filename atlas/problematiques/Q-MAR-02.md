<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MAR-02 · Dureté et harmonisation

*[English version](Q-MAR-02.en.md)*

| | |
|---|---|
| Système | [Marteaux et feutres](../systemes/S-MAR.md) |
| Difficulté | ●●●●○ 4 (avancé) |
| Statut | ouvert |
| Compétences | Textiles et feutres, Acoustique musicale, Réglage et harmonisation, Métrologie et protocoles d'essai |

## La question

Que fait vraiment le piquage ou le durcisseur sur le feutre, et peut-on prévoir le timbre à partir de mesures de dureté ?

## Pourquoi ça compte

L'harmonisation (piquer, durcir, limer) est la dernière étape qui donne sa voix au piano. Elle reste un savoir-faire peu mesuré.

## Ce qu'on sait déjà

Conklin décrit l'effet du feutre sur le timbre ; les techniciens piquent pour assouplir et emploient des durcisseurs (solutions de résine). Peu de mesures publiées reliant dureté mesurée et spectre.

## Pistes pour commencer

- Duromètre adapté au feutre de marteau et protocole répétable
- Mesurer le spectre de la note avant et après piquage, à vitesse de marteau contrôlée
- Modèle : le piquage diminue p ou K (Q-MAR-01) ?

## Calculs à faire

Lien entre temps de contact et spectre : un contact de durée T filtre les fréquences au-dessus d'environ 1 / T ; T = pi racine(m / k) pour un contact linéaire équivalent.

## Mesures à faire

Dureté, spectre à vitesses fixes (frappeur), avant et après chaque geste d'harmonisation.

## Pièces concernées

- P-MAR-FEUTRE : Feutre de marteau (Hammer felt), voir [Marteaux et feutres](../systemes/S-MAR.md)
- P-MEU-UNACORDA : Déplacement du clavier (pédale douce de queue) (Keyboard shift (una corda)), voir [Meuble et pédalier](../systemes/S-MEU.md)
- P-MES-AIGUILLES : Aiguilles à harmoniser (Voicing needles), voir [Mesure, réglage et outillage](../systemes/S-MES.md)

## Sources

- Conklin H. A., Design and tone in the mechanoacoustic piano. Part I: Piano hammers and tonal effects, JASA 99, 1996
- Giordano N., Physics of the Piano, Oxford University Press, 2010
- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2e éd., Vestal Press, 1993

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-MAR-02** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
