<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MES-05 · Banc d'une octave sonnante (jalon 3)

*[English version](Q-MES-05.en.md)*

| | |
|---|---|
| Système | [Mesure, réglage et outillage](../systemes/S-MES.md) |
| Difficulté | ●●●○○ 3 (intermédiaire) |
| Statut | ouvert |
| Compétences | Conception mécanique, Acoustique musicale, Ébénisterie et lutherie, Résistance des matériaux |

## La question

Concevoir un banc d'essai d'une octave avec cordes, chevalet et petite table, pour comparer des choix de cordes, de marteaux et de table à moindre coût.

## Pourquoi ça compte

On ne peut pas comparer des cordes, des marteaux ou des tables sans les entendre. Un banc d'une octave coûte bien moins qu'un piano et peut tourner d'un atelier à l'autre.

## Ce qu'on sait déjà

Les laboratoires d'acoustique utilisent des monocordes et des bancs de cordes. Nous n'avons pas trouvé de banc aux plans libres reproduisant une octave de piano (recherche du 27/11/2026) : signalez-en un dans les discussions. C'est le jalon 3 du projet.

## Pistes pour commencer

- Structure en acier ou en bois tendu pour 25 à 40 cordes
- Petite table interchangeable
- Mécanique d'étude (Q-MEC-12) répliquée sur l'octave

## Calculs à faire

Charge de l'octave (somme des tensions, Q-CAD-01) ; dimensionnement de la structure et coefficient de sécurité (Q-CAD-05).

## Mesures à faire

Spectres, décroissances, stabilité d'accord sur le banc.

## Pièces concernées

- P-CAD-CADRE : Cadre en fonte (Cast-iron plate), voir [Cadre et structure](../systemes/S-CAD.md)
- P-MES-BANC-MEC : Gabarit de mécanique (banc d'une note) (Action model (one-note jig)), voir [Mesure, réglage et outillage](../systemes/S-MES.md)

## Sources

- [Askenfelt A. (dir.), Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/contents.html)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-MES-05** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
