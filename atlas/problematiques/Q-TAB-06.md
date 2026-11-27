<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-TAB-06 · Matériaux alternatifs pour la table

*[English version](Q-TAB-06.en.md)*

| | |
|---|---|
| Système | [Table d'harmonie, barres et chevalets](../systemes/S-TAB.md) |
| Difficulté | ●●●●○ 4 (avancé) |
| Statut | ouvert |
| Compétences | Science du bois, Science des matériaux, Acoustique musicale, Calcul par éléments finis |

## La question

Bois locaux, épicéa de moindre qualité trié par mesure, contreplaqué, sandwich, composites : que peut-on substituer à l'épicéa de lutherie ?

## Pourquoi ça compte

L'épicéa de lutherie est cher et rare. Un piano libre doit pouvoir utiliser du bois local ou des matériaux disponibles partout.

## Ce qu'on sait déjà

Indice de rayonnement du bois : racine(E / rho^3) (Wegst, Bucur), utilisé pour comparer les essences. Des tables en contreplaqué (pianos économiques) et en composites ont existé, avec un son jugé différent.

## Pistes pour commencer

- Trier les bois locaux par mesure (E, rho, amortissement) plutôt que par aspect
- Table sandwich (peaux fines, âme légère) calculée pour la même raideur et une masse moindre
- Comparer sur un banc d'une octave (jalon 3)

## Calculs à faire

Indice de rayonnement R = racine(E / rho^3), en m^4/(kg s). Exemple calculé pour l'épicéa de Sitka (Wood Handbook : E_L = 11,9 GPa, rho = 450 kg/m3) : R = 11,4. Raideur égale d'une plaque : E h^3 constant ; masse surfacique rho h.

## Mesures à faire

Module (vibration en flexion libre), densité et amortissement d'éprouvettes, puis modes d'une table.

## Pièces concernées

- P-TAB-TABLE : Table d'harmonie (Soundboard), voir [Table d'harmonie, barres et chevalets](../systemes/S-TAB.md)

## Sources

- Wegst U. G. K., Wood for sound, American Journal of Botany 93, 2006
- Bucur V., Acoustics of Wood, 2e éd., Springer, 2006
- [Wood Handbook: Wood as an Engineering Material, USDA Forest Products Laboratory, FPL-GTR-282, 2021](https://research.fs.usda.gov/treesearch/62200)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-TAB-06** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
