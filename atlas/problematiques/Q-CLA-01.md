<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-CLA-01 · Dispersion du poids des touches et équilibrage

*[English version](Q-CLA-01.en.md)*

| | |
|---|---|
| Système | [Clavier](../systemes/S-CLA.md) |
| Difficulté | ●●○○○ 2 (abordable) |
| Statut | ouvert |
| Compétences | Conception mécanique, Réglage et harmonisation, Calcul scientifique et programmation, Métrologie et protocoles d'essai |

## La question

Comment obtenir 88 touches au poids d'enfoncement et de remontée réguliers, avec une inertie qui progresse sans saut des basses aux aigus ?

## Pourquoi ça compte

Le poids et l'inertie de la touche sont ce que le pianiste sent en premier. Une touche plus lourde ou plus légère que ses voisines se remarque tout de suite et gêne l'égalité du jeu.

## Ce qu'on sait déjà

Les techniciens mesurent poids d'enfoncement (downweight) et de remontée (upweight) avec des poids calibrés ; la moitié de leur différence estime le frottement, leur moyenne l'équilibre. Les méthodes de Stanwood formalisent le lien entre masse du marteau, rapport de levier et poids d'équilibre, et calculent les plombs par note.

## Pistes pour commencer

- Tableur ou script libre : masse du marteau + rapport de levier mesuré donnent le plomb à ajouter par touche
- Courbe cible de poids d'équilibre et de masse de marteau progressive des basses aux aigus
- Remplacer le plomb par du laiton ou de l'acier : volumes, perçages, effet sur l'inertie
- Plombs vissés amovibles pour régler sans repercer

## Calculs à faire

Équilibre statique autour du balancier : poids au doigt = (somme des moments des masses de la touche, du chevalet et du marteau ramenés au balancier, moins ceux des plombs) / bras de levier avant. Frottement F = (DW - UW) / 2 ; équilibre B = (DW + UW) / 2. Exemple d'Igrec : B = 36 g et F = 12 g donnent DW = 48 g et UW = 24 g. Sensibilité : avec un rapport de levier de 6, retirer 1 g au marteau retire 6 g à DW, à UW et à B à la fois (Igrec).

## Mesures à faire

Poids d'enfoncement et de remontée de chaque touche, masse des marteaux, rapport de levier (déplacement marteau / déplacement touche) au gabarit, position et masse des plombs existants.

## Pièces concernées

- P-CLA-TOUCHE : Touche (Key), voir [Clavier](../systemes/S-CLA.md)
- P-CLA-DIESE : Feinte (dièse) (Sharp (accidental)), voir [Clavier](../systemes/S-CLA.md)
- P-CLA-PLOMB : Plomb de touche (Key lead), voir [Clavier](../systemes/S-CLA.md)
- P-CLA-BARRE-BAL : Barre de balancier (Balance rail), voir [Clavier](../systemes/S-CLA.md)
- P-MEC-RESS-AIDE : Ressort d'aide du chevalet (Wippen assist spring), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-PLOMB-ETF : Plomb de levier d'étouffoir (queue) (Damper underlever lead), voir [Mécanique](../systemes/S-MEC.md)
- P-MES-POIDS : Jeu de poids de touche (Key weights), voir [Mesure, réglage et outillage](../systemes/S-MES.md)

## Sources

- [Stanwood D., Down Weight versus Equation Piano Key Balancing: Shifting the Paradigm, 2014 (renvoie à l'équation d'équilibre publiée dans le Piano Technicians Journal, février 2000)](http://www.stanwoodpiano.com/june2014.pdf)
- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2e éd., Vestal Press, 1993
- Igrec M., Pianos Inside Out, 2013
- [Igrec M., Pianos Inside Out, 2013, chapitre 9 « Touch, Geometry, and Playability » (pages publiées par l'auteur)](https://www.pianosinsideout.com/action.pdf)
- [Conklin H. A., Piano design factors: their influence on tone and acoustical performance, dans Askenfelt A. (dir.), Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/conklin/conklin.html)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-CLA-01** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
