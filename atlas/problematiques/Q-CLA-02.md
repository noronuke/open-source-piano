<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-CLA-02 · Frottement des touches dans leurs garnitures

| | |
|---|---|
| Système | [Clavier](../systemes/S-CLA.md) |
| Difficulté | ●●○○○ 2 (abordable) |
| Statut | ouvert |
| Compétences | Tribologie, Textiles et feutres, Métrologie et protocoles d'essai |

## La question

Quelle garniture et quel jeu donnent un guidage sans bruit ni flottement avec le moins de frottement possible, et stable dans le temps ?

## Pourquoi ça compte

Le frottement des touches s'ajoute au poids ressenti et varie avec l'humidité ; trop de jeu, la touche flotte et claque ; trop serré, elle colle.

## Ce qu'on sait déjà

Les garnitures de mortaise sont en drap de laine ; le réglage se fait au pinçage ou au gonflage (vapeur) des garnitures, et par pointes de guide ovales qu'on tourne. Le frottement total d'une touche montée se situe autour de 10 à 15 g au doigt selon les ateliers (à vérifier).

## Pistes pour commencer

- Comparer drap de laine, feutre synthétique, PTFE et douilles imprimées sur un banc de frottement
- Pointes de guide à section contrôlée et garnitures à épaisseur calibrée
- Mortaises usinées à la CNC avec une tolérance serrée pour supprimer le rattrapage manuel

## Calculs à faire

Couple de frottement à la pointe de balancier : C = mu x N x r (mu coefficient, N effort normal, r rayon de la pointe) ; ramené au doigt : F = C / bras avant. Avec mu de 0,2 à 0,4 pour drap sur acier (à vérifier), N de l'ordre de 1 à 2 N, r de 2 mm et un bras de 0,25 m, F reste sous 1 g : l'essentiel du frottement vient donc d'ailleurs (guide, pilote, mécanique), à mesurer.

## Mesures à faire

Frottement de la touche seule (sans mécanique) et montée ; jeu latéral au guide ; répéter à 40 % et 70 % d'humidité relative.

## Pièces concernées

- P-CLA-CHASSIS : Châssis de clavier (Key frame), voir [Clavier](../systemes/S-CLA.md)
- P-CLA-POINTE-BAL : Pointe de balancier (Balance pin), voir [Clavier](../systemes/S-CLA.md)
- P-CLA-POINTE-GUI : Pointe de guide (Front rail pin), voir [Clavier](../systemes/S-CLA.md)
- P-CLA-GARN-MORT : Garniture de mortaise (Key bushing), voir [Clavier](../systemes/S-CLA.md)
- P-MEU-SOLE : Sole (plateau de clavier) (Keybed), voir [Meuble et pédalier](../systemes/S-MEU.md)

## Sources

- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2e éd., Vestal Press, 1993
- Igrec M., Pianos Inside Out, 2013

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-CLA-02** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Un chiffre marqué « à vérifier » attend une source ou une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
