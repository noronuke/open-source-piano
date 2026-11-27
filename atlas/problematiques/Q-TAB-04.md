<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-TAB-04 · Impédance au chevalet : puissance contre tenue du son

| | |
|---|---|
| Système | [Table d'harmonie, barres et chevalets](../systemes/S-TAB.md) |
| Difficulté | ●●●●○ 4 (avancé) |
| Statut | ouvert |
| Compétences | Acoustique musicale, Dynamique et vibrations, Métrologie et protocoles d'essai |

## La question

Comment régler la mobilité de la table au chevalet pour équilibrer puissance (transfert rapide d'énergie) et durée du son (transfert lent) ?

## Pourquoi ça compte

Une table très mobile au chevalet prend vite l'énergie des cordes : son puissant mais court. Une table rigide rend le son long mais faible. Trouver le bon compromis note par note est le coeur de la conception.

## Ce qu'on sait déjà

Giordano a mesuré l'impédance d'une table ; Conklin et Chaigne et coll. relient impédance, décroissance et puissance. Les valeurs sont de l'ordre de 10^3 kg/s aux fréquences moyennes (à vérifier).

## Pistes pour commencer

- Mesurer la mobilité au chevalet le long du clavier (Q-MES-03)
- Relier mobilité et temps de décroissance mesurés note par note
- Modifier localement la raideur et la masse du chevalet

## Calculs à faire

Comparer l'impédance de la corde Z_c = racine(T mu) (de l'ordre de 1 à 5 kg/s) à celle de la table au chevalet Z_t (de l'ordre de 10^3 kg/s, à vérifier) : la part d'énergie transmise à chaque aller-retour est de l'ordre de 4 Z_c / Z_t (pour Z_t réelle) ; plus ce rapport est petit, plus le son dure et moins il est puissant.

## Mesures à faire

Mobilité au chevalet (marteau d'impact et accéléromètre), décroissance des notes.

## Pièces concernées

- P-COR-POINTE-CHE : Pointe de chevalet (Bridge pin), voir [Cordes et accord](../systemes/S-COR.md)
- P-TAB-CHEV-AIG : Chevalet principal (aigus et médium) (Long (treble) bridge), voir [Table d'harmonie, barres et chevalets](../systemes/S-TAB.md)
- P-TAB-CHEV-BAS : Chevalet des basses (Bass bridge), voir [Table d'harmonie, barres et chevalets](../systemes/S-TAB.md)
- P-TAB-CONSOLE : Console de chevalet des basses (Bass bridge cantilever (apron)), voir [Table d'harmonie, barres et chevalets](../systemes/S-TAB.md)
- P-TAB-COIFFE : Coiffe de chevalet (Bridge cap), voir [Table d'harmonie, barres et chevalets](../systemes/S-TAB.md)

## Sources

- Giordano N., Mechanical impedance of a piano soundboard, JASA 103, 1998
- Conklin H. A., Design and tone in the mechanoacoustic piano. Part II: Piano structure, JASA 100, 1996
- Chaigne A., Cotté B., Viggiano R., Dynamical properties of piano soundboards, JASA 133, 2013
- Giordano N., Physics of the Piano, Oxford University Press, 2010

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-TAB-04** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Un chiffre marqué « à vérifier » attend une source ou une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
