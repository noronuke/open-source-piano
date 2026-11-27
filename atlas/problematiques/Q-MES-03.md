<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MES-03 · Mesurer la table : mobilité au chevalet et modes

*[English version](Q-MES-03.en.md)*

| | |
|---|---|
| Système | [Mesure, réglage et outillage](../systemes/S-MES.md) |
| Difficulté | ●●●○○ 3 (intermédiaire) |
| Statut | ouvert |
| Compétences | Métrologie et protocoles d'essai, Acoustique musicale, Électronique et capteurs, Calcul scientifique et programmation |

## La question

Mesurer la mobilité au chevalet et les modes propres d'une table avec des moyens accessibles (marteau d'impact, accéléromètre, microphone).

## Pourquoi ça compte

Mesurer la table permet de valider les calculs (Q-TAB-01, Q-TAB-04) et de comparer des tables réelles.

## Ce qu'on sait déjà

Analyse modale expérimentale classique (marteau d'impact et accéléromètre) ; Ege et coll. ont développé des méthodes à haute résolution adaptées aux tables.

## Pistes pour commencer

- Kit de mesure à bas coût : marteau d'impact instrumenté, accéléromètre MEMS, carte son
- Logiciel libre de calcul de mobilité et d'extraction modale
- Campagne de mesures sur plusieurs pianos

## Calculs à faire

Mobilité Y(f) = vitesse / force ; extraction des modes par ajustement de pics.

## Mesures à faire

Mobilité au chevalet en plusieurs points, modes de la table.

## Pièces concernées

- P-MES-CAPTEURS : Capteurs (Sensors), voir [Mesure, réglage et outillage](../systemes/S-MES.md)

## Sources

- Ege K., Boutillon X., Rébillat M., Vibroacoustics of the piano soundboard: (non)linearity and modal properties in the low- and mid-frequency ranges, JSV 332, 2013
- Giordano N., Mechanical impedance of a piano soundboard, JASA 103, 1998
- Berthaut J., Ichchou M. N., Jézéquel L., Piano soundboard: structural behavior, numerical and experimental study in the modal range, Applied Acoustics 64, 2003

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-MES-03** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
