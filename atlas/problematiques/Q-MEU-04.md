<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MEU-04 · Piano démontable et transportable

*[English version](Q-MEU-04.en.md)*

| | |
|---|---|
| Système | [Meuble et pédalier](../systemes/S-MEU.md) |
| Difficulté | ●●●●○ 4 (avancé) |
| Statut | ouvert |
| Compétences | Conception mécanique, Résistance des matériaux, Sécurité et normes, Industrialisation et coûts |

## La question

Peut-on concevoir un piano dont les sous-ensembles se séparent pour le transport et le montage par deux personnes, sans perdre en tenue d'accord ?

## Pourquoi ça compte

Un petit droit pèse déjà de l'ordre de 136 kg et un queue de concert environ 480 kg (Wikipédia, Piano) ; le transport coûte cher et blesse. Un piano libre pourrait aller là où les pianos ne vont pas, s'il se démonte.

## Ce qu'on sait déjà

Exemple documenté de piano conçu pour le transport : un droit de 1942 destiné aux troupes, de 102 cm de haut et 206 kg, porté par quatre hommes grâce à des poignées sous la sole, sans pieds, transportable par bateau ou par avion (Wikipédia, Victory Vertical). Il n'était pas démontable. L'accord doit tenir malgré les liaisons démontables, ce qui pousse à garder la structure tendue d'un seul bloc.

## Pistes pour commencer

- Découper en sous-ensembles : bloc tendu (cadre, sommier, table), mécanique et clavier, meuble
- Liaisons démontables avec positionnement précis (pions, butées)
- Viser des sous-ensembles de moins de 50 kg, portables à deux : le Code du travail limite le port habituel à 55 kg par travailleur sauf aptitude médicale (jamais plus de 105 kg), et à 25 kg pour les travailleuses (article R4541-9)

## Calculs à faire

Masse par sous-ensemble ; raideur des liaisons démontables comparée à celle de la structure.

## Mesures à faire

Masse, temps de montage, dérive d'accord après démontage et remontage.

## Pièces concernées

- P-CAD-CADRE : Cadre en fonte (Cast-iron plate), voir [Cadre et structure](../systemes/S-CAD.md)
- P-MEU-CAISSE : Caisse (meuble) (Case), voir [Meuble et pédalier](../systemes/S-MEU.md)

## Sources

- [Wikipédia (en), Piano](https://en.wikipedia.org/wiki/Piano)
- [Wikipédia (en), Victory Vertical (piano droit militaire de 1942)](https://en.wikipedia.org/wiki/Victory_Vertical)
- [Code du travail, article R4541-9 (manutention manuelle de charges)](https://code.travail.gouv.fr/code-du-travail/r4541-9)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-MEU-04** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
