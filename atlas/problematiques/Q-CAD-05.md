<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-CAD-05 · Sécurité : énergie stockée et rupture

*[English version](Q-CAD-05.en.md)*

| | |
|---|---|
| Système | [Cadre et structure](../systemes/S-CAD.md) |
| Difficulté | ●●○○○ 2 (abordable) |
| Statut | ouvert |
| Compétences | Sécurité et normes, Résistance des matériaux |

## La question

Quelles énergies sont stockées dans un piano (cordes, cadre, couvercle, masse), que se passe-t-il en cas de rupture, et quelles règles de sécurité pour les ateliers ?

## Pourquoi ça compte

Un piano stocke une grande énergie dans ses cordes ; un cadre fêlé, une corde qui casse, un couvercle qui tombe ou un piano qui bascule peuvent blesser. Un projet ouvert doit le dire et le mesurer.

## Ce qu'on sait déjà

Voir DANGERS.md du dépôt. Les ruptures de cadre sont rares mais graves ; la rupture d'une corde est courante et se produit surtout à l'accord.

## Pistes pour commencer

- Calcul de l'énergie élastique par corde et totale
- Règles d'atelier pour la mise en tension d'un prototype (écrans, lunettes, montée progressive)
- Essais destructifs sur éprouvettes de cadre alternatif

## Calculs à faire

Énergie élastique d'une corde : E = T^2 L / (2 E_acier A). Exemple calculé : T = 750 N, L = 1 m, A = 0,785 mm2 (fil de 1 mm), E_acier = 207 GPa (ASTM A228) donnent 1,7 J. Pour tout le plan de cordes, faire la somme corde par corde (Q-COR-09) : avec quelque 230 cordes stockant chacune de l'ordre du joule, le total se compte en centaines de joules.

## Mesures à faire

Allongement et tension en montée, contrôles visuels du cadre.

## Pièces concernées

- P-CAD-CADRE : Cadre en fonte (Cast-iron plate), voir [Cadre et structure](../systemes/S-CAD.md)
- P-MEU-COUVERCLE : Couvercle et béquille (Lid and lid prop), voir [Meuble et pédalier](../systemes/S-MEU.md)
- P-MEU-CYLINDRE : Cylindre (Fallboard), voir [Meuble et pédalier](../systemes/S-MEU.md)
- P-MEU-PIEDS : Pieds et roulettes (Legs and casters), voir [Meuble et pédalier](../systemes/S-MEU.md)

## Sources

- [DANGERS.md, Open Source Piano](https://github.com/noronuke/open-source-piano/blob/main/DANGERS.md)
- [Wikipédia (en), Piano wire](https://en.wikipedia.org/wiki/Piano_wire)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-CAD-05** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
