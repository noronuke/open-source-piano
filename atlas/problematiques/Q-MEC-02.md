<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MEC-02 · Géométrie et rapport de levier de la mécanique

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

Sur les mécaniques courantes, le marteau parcourt de l'ordre de 45 à 48 mm pour 10 mm d'enfoncement, soit un rapport global proche de 5 (à vérifier). Pfeiffer a analysé la relation touche-chevalet ; Stanwood et d'autres ont mesuré l'effet du déplacement du pilote. Les modèles multicorps de Waterloo (Hirschkorn, McPhee, Birkett) reproduisent la cinématique complète. Un modèle paramétrique d'une note de piano droit existe dans le projet ; il sera publié quand ses cotes reposeront sur des mesures libres (voir mecanique/).

## Pistes pour commencer

- Modèle géométrique paramétrique de la chaîne touche-chevalet-noix-marteau (CadQuery ou FreeCAD)
- Courbe du rapport instantané sur toute la course, et sensibilité à chaque cote
- Optimiser les points de contact pour un rapport constant et une friction de roulement minimale au pilote

## Calculs à faire

Rapport global R = (course du marteau) / (enfoncement), par exemple 48 mm / 10 mm = 4,8 en droit et queue courants, à vérifier. Rapport instantané = produit des rapports de chaque levier (bras de sortie / bras d'entrée) ; vitesse du marteau = R x vitesse de la touche.

## Mesures à faire

Position du marteau en fonction de l'enfoncement (capteur optique ou vidéo), positions des contacts sur une mécanique existante.

## Pièces concernées

- P-CLA-PILOTE : Pilote (vis de réglage) (Capstan), voir [Clavier](../systemes/S-CLA.md)
- P-MEC-BASCULE-D : Chevalet (bascule) de droit (Upright wippen), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-BASCULE-Q : Chevalet à répétition double (Grand repetition wippen), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-TIGE-PILOTE : Tige de pilote (anciens droits) (Sticker), voir [Mécanique](../systemes/S-MEC.md)

## Sources

- Pfeiffer W., The Piano Key and Whippen: an analysis of their relationships in direct-blow actions, 1965 (trad. anglaise)
- Hirschkorn M., McPhee J., Birkett S., Dynamic modeling and experimental testing of a piano action mechanism, ASME J. Computational and Nonlinear Dynamics 1, 2006
- Stanwood D., articles sur la métrologie du poids de touche, Piano Technicians Journal, années 1990

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-MEC-02** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Un chiffre marqué « à vérifier » attend une source ou une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
