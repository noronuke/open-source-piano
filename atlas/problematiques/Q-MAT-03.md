<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MAT-03 · Impression 3D de pièces de mécanique

*[English version](Q-MAT-03.en.md)*

| | |
|---|---|
| Système | [Matériaux et procédés](../systemes/S-MAT.md) |
| Difficulté | ●●○○○ 2 (abordable) |
| Statut | ouvert |
| Compétences | Impression 3D, Science des matériaux, CAO paramétrique, Métrologie et protocoles d'essai |

## La question

Quelles pièces peut-on imprimer, en quel matériau, avec quelle précision et quel fluage sous charge permanente ?

## Pourquoi ça compte

L'impression 3D permet à n'importe qui de fabriquer des pièces de mécanique, mais les polymères fluent sous charge permanente et se dilatent avec la température.

## Ce qu'on sait déjà

Des mécaniques de démonstration imprimées existent ; les pièces de mécanique sont petites et peu chargées, mais certaines restent sous contrainte permanente (ressorts, serrages d'axes). Le fluage des polymères est bien documenté en général.

## Pistes pour commencer

- Imprimer une note complète en PLA, PETG, nylon chargé, résine ; comparer au bois
- Mesurer le fluage des serrages d'axes
- Concevoir pour l'impression (orientation des couches, inserts métalliques)

## Calculs à faire

Fluage : déformation en fonction du temps sous contrainte constante ; garder les contraintes permanentes bien sous la limite de fluage du matériau (à mesurer ou à prendre dans les fiches matériau).

## Mesures à faire

Dimensions après impression, dérive dimensionnelle et frottement des axes après semaines sous charge.

## Pièces concernées

- P-MEC-BASCULE-D : Chevalet (bascule) de droit (Upright wippen), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-FOURCHE : Fourche (Flange), voir [Mécanique](../systemes/S-MEC.md)
- P-MES-CALIBRES : Règles et calibres de réglage (Regulating gauges), voir [Mesure, réglage et outillage](../systemes/S-MES.md)
- P-MES-BANC-MEC : Gabarit de mécanique (banc d'une note) (Action model (one-note jig)), voir [Mesure, réglage et outillage](../systemes/S-MES.md)

## Sources

- [Wikipédia (en), Creep (deformation)](https://en.wikipedia.org/wiki/Creep_(deformation))

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-MAT-03** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
