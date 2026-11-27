<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-ENV-04 · Suivre un piano pendant une année

*[English version](Q-ENV-04.en.md)*

| | |
|---|---|
| Système | [Environnement](../systemes/S-ENV.md) |
| Difficulté | ●○○○○ 1 (accessible) |
| Statut | ouvert |
| Compétences | Métrologie et protocoles d'essai, Accord, Électronique et capteurs |

## La question

Enregistrer humidité, température et accord d'un piano réel pendant une année pour relier chiffres climatiques et dérive d'accord.

## Pourquoi ça compte

Tout le monde sait que l'humidité désaccorde le piano ; presque personne ne publie de données suivies. Une année de mesures sur quelques pianos donnerait des chiffres solides à toutes les problématiques climatiques.

## Ce qu'on sait déjà

Les enregistreurs d'humidité et de température sont bon marché ; un accordeur électronique ou un logiciel (Q-MES-06) mesure l'écart d'accord. Les relations générales humidité-bois sont dans le Wood Handbook.

## Pistes pour commencer

- Enregistreur placé dans le piano et un autre dans la pièce
- Mesure de l'accord de quelques notes de référence chaque semaine, sans réaccorder
- Publication des séries dans un format commun

## Calculs à faire

Corrélation entre écart d'accord (cents) et humidité relative moyenne sur les jours précédents ; recherche du retard (inertie du bois).

## Mesures à faire

Humidité relative et température toutes les heures, écart d'accord hebdomadaire de notes choisies.

## Pièces concernées

- P-MES-HYGRO : Hygromètre et enregistreur (Hygrometer and logger), voir [Mesure, réglage et outillage](../systemes/S-MES.md)
- P-ENV-REGUL : Régulateur d'humidité intégré (In-piano humidity control), voir [Environnement](../systemes/S-ENV.md)

## Sources

- [Wood Handbook: Wood as an Engineering Material, USDA Forest Products Laboratory, FPL-GTR-282, 2021](https://research.fs.usda.gov/treesearch/62200)
- [Wikipédia (en), Equilibrium moisture content](https://en.wikipedia.org/wiki/Equilibrium_moisture_content)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-ENV-04** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
