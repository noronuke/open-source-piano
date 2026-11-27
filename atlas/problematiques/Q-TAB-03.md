<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-TAB-03 · Dimensionnement du barrage de table

*[English version](Q-TAB-03.en.md)*

| | |
|---|---|
| Système | [Table d'harmonie, barres et chevalets](../systemes/S-TAB.md) |
| Difficulté | ●●●●○ 4 (avancé) |
| Statut | ouvert |
| Compétences | Résistance des matériaux, Calcul par éléments finis, Ébénisterie et lutherie, Acoustique musicale |

## La question

Combien de barres, de quelle section, à quel espacement et avec quelle orientation pour la raideur et la répartition de masse voulues ?

## Pourquoi ça compte

Le barrage de table règle la raideur dans le sens faible du bois et la répartition de masse : il décide de la réponse dans les graves et du passage aux aigus.

## Ce qu'on sait déjà

Barres en épicéa collées perpendiculairement au fil, souvent amincies aux extrémités. Les choix sont empiriques et propres à chaque facteur ; les modèles éléments finis permettent de les comparer.

## Pistes pour commencer

- Étude paramétrique (nombre, section, espacement, amincissement) sur le modèle de Q-TAB-01
- Optimisation de la raideur à masse donnée
- Barres en lamellé ou en composite

## Calculs à faire

Raideur d'une barre collée : poutre composite avec la table (théorème des axes parallèles) ; I = I_barre + A d^2 + contribution de la table.

## Mesures à faire

Raideur en flexion de tables barrées en divers points, modes.

## Pièces concernées

- P-TAB-BARRES : Barres de table (Ribs), voir [Table d'harmonie, barres et chevalets](../systemes/S-TAB.md)

## Sources

- Berthaut J., Ichchou M. N., Jézéquel L., Piano soundboard: structural behavior, numerical and experimental study in the modal range, Applied Acoustics 64, 2003
- Chaigne A., Cotté B., Viggiano R., Dynamical properties of piano soundboards, JASA 133, 2013
- Conklin H. A., Design and tone in the mechanoacoustic piano. Part II: Piano structure, JASA 100, 1996

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-TAB-03** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
