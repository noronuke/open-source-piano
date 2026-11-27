<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MEC-04 · Répétition double du piano à queue

*[English version](Q-MEC-04.en.md)*

| | |
|---|---|
| Système | [Mécanique](../systemes/S-MEC.md) |
| Difficulté | ●●●●○ 4 (avancé) |
| Statut | ouvert |
| Compétences | Dynamique et vibrations, Conception mécanique, Réglage et harmonisation, Pratique pianistique |

## La question

Comment dimensionner le levier de répétition et son ressort pour rejouer vite, sans double frappe ni perte de puissance, et avec un réglage robuste ?

## Pourquoi ça compte

La répétition double permet de rejouer une note sans laisser remonter la touche entièrement : indispensable au jeu rapide et aux trilles, mais délicate à régler (ressort, chute, hauteur).

## Ce qu'on sait déjà

Invention de la mécanique à double échappement au XIXe siècle (Érard), généralisée sur le piano à queue. Les modèles multicorps (Hirschkorn, McPhee, Birkett) décrivent le mouvement complet ; les fréquences de répétition maximales sont rarement publiées.

## Pistes pour commencer

- Modèle multicorps libre de la répétition avec ressort et contacts
- Banc de répétition automatique (actionneur) pour mesurer la fréquence maximale par réglage
- Ressort de répétition à raideur faible et précontrainte réglable

## Calculs à faire

Équilibre du levier de répétition : moment du ressort > moment du poids du marteau ramené ; marge à quantifier. Fréquence de répétition maximale estimée par la durée du cycle (descente + remontée partielle).

## Mesures à faire

Fréquence de répétition maximale, hauteur de remontée nécessaire, force du ressort, effet de chaque vis de réglage.

## Pièces concernées

- P-MEC-BASCULE-Q : Chevalet à répétition double (Grand repetition wippen), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-LEVIER-REP : Levier de répétition (Repetition lever), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-RESS-REP : Ressort de répétition (Repetition spring), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-ECH-Q : Échappement de queue (Grand jack), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-VIS-REP : Vis de chute (de répétition) (Drop screw), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-VIS-LEVREP : Vis de réglage du levier de répétition (Repetition lever regulating screw), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-VIS-ECHQ : Vis de réglage de l'échappement de queue (Jack regulating screw), voir [Mécanique](../systemes/S-MEC.md)

## Sources

- Hirschkorn M., McPhee J., Birkett S., Dynamic modeling and experimental testing of a piano action mechanism, ASME J. Computational and Nonlinear Dynamics 1, 2006
- Askenfelt A., Jansson E. V., From touch to string vibrations. I: Timing in the grand piano action, JASA 88, 1990
- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2e éd., Vestal Press, 1993

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-MEC-04** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
