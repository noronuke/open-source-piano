<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MEC-02 · Géométrie et rapport de levier de la mécanique

*[English version](Q-MEC-02.en.md)*

| | |
|---|---|
| Système | [Mécanique](../systemes/S-MEC.md) |
| Difficulté | ●●●○○ 3 (intermédiaire) |
| Statut | en cours |
| Compétences | Conception mécanique, CAO paramétrique, Calcul scientifique et programmation, Réglage et harmonisation |

## La question

Comment choisir les longueurs de levier et les points de contact pour obtenir le bon rapport touche-marteau, une force régulière sur toute la course et un réglage facile ?

## Pourquoi ça compte

Le rapport de levier décide de la vitesse du marteau pour une vitesse de touche donnée, donc de la puissance, du poids ressenti et du contrôle. Il varie au cours de la course, et la position du pilote ou de la noix change tout.

## Ce qu'on sait déjà

Sur un queue, la distance au repos entre marteau et corde se règle vers 45 à 47 mm (Askenfelt et Jansson) ; Igrec la donne normalisée entre 45 et 48 mm, pour un enfoncement de 9,5 à 11 mm. Le marteau parcourt donc environ cinq fois la course de la touche dans le même temps, et va environ cinq fois plus vite qu'elle (Askenfelt et Jansson). Pfeiffer a analysé la relation touche-chevalet ; Stanwood relie rapport de levier, poids de frappe et équilibre de la touche par son équation d'équilibre. Les modèles multicorps de Waterloo (Hirschkorn, McPhee, Birkett) reproduisent la cinématique complète. Un modèle paramétrique d'une note de piano droit existe dans le projet ; il sera publié quand ses cotes reposeront sur des mesures libres (voir mecanique/).

## Pistes pour commencer

- Modèle géométrique paramétrique de la chaîne touche-chevalet-noix-marteau (CadQuery ou FreeCAD)
- Courbe du rapport instantané sur toute la course, et sensibilité à chaque cote
- Optimiser les points de contact pour un rapport constant et une friction de roulement minimale au pilote

## Calculs à faire

Rapport global R = (course du marteau) / (enfoncement) : de 45 / 11 = 4,1 à 48 / 9,5 = 5,1 avec les plages ci-dessus. Rapport instantané = produit des rapports de chaque levier (bras de sortie / bras d'entrée) ; vitesse du marteau = R x vitesse de la touche. Igrec mesure le rapport de levier comme la montée du marteau pour 6 mm d'enfoncement et le classe de 5:1 (bas) à 7:1 (haut).

## Mesures à faire

Position du marteau en fonction de l'enfoncement (capteur optique ou vidéo), positions des contacts sur une mécanique existante.

## Pièces concernées

- P-CLA-PILOTE : Pilote (vis de réglage) (Capstan), voir [Clavier](../systemes/S-CLA.md)
- P-MEC-BASCULE-D : Chevalet (bascule) de droit (Upright wippen), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-TALON : Talon du chevalet (Wippen heel (cushion)), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-BASCULE-Q : Chevalet à répétition double (Grand repetition wippen), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-TIGE-PILOTE : Tige de pilote (anciens droits) (Sticker), voir [Mécanique](../systemes/S-MEC.md)

## Sources

- Pfeiffer W., The Piano Key and Whippen: an analysis of their relationships in direct-blow actions, 1965 (trad. anglaise)
- Hirschkorn M., McPhee J., Birkett S., Dynamic modeling and experimental testing of a piano action mechanism, ASME J. Computational and Nonlinear Dynamics 1, 2006
- [Stanwood D., Down Weight versus Equation Piano Key Balancing: Shifting the Paradigm, 2014 (renvoie à l'équation d'équilibre publiée dans le Piano Technicians Journal, février 2000)](http://www.stanwoodpiano.com/june2014.pdf)
- [Askenfelt A., Jansson E. V., From touch to string vibrations, dans Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/askenflt/askenflt.html)
- [Igrec M., Pianos Inside Out, 2013, chapitre 9 « Touch, Geometry, and Playability » (pages publiées par l'auteur)](https://www.pianosinsideout.com/action.pdf)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-MEC-02** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
