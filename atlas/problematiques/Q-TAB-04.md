<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-TAB-04 · Impédance au chevalet : puissance contre tenue du son

*[English version](Q-TAB-04.en.md)*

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

Giordano a mesuré l'impédance d'une table ; Conklin et Chaigne et coll. relient impédance, décroissance et puissance. Sur un piano droit, Wogram mesure au chevalet une impédance d'entrée d'environ 1 000 kg/s vers 100 Hz, qui décroît jusqu'à environ 10 kg/s vers 10 kHz, d'environ 6 dB par octave au-dessus de 1 kHz.

## Pistes pour commencer

- Mesurer la mobilité au chevalet le long du clavier (Q-MES-03)
- Relier mobilité et temps de décroissance mesurés note par note
- Modifier localement la raideur et la masse du chevalet

## Calculs à faire

Comparer l'impédance de la corde Z_c = racine(T mu) à celle de la table au chevalet Z_t. Exemple calculé : corde de La 440 Hz de 726 N et 6,2 g/m, Z_c = 2,1 kg/s ; avec Z_t = 1 000 kg/s (Wogram, vers 100 Hz), la part d'énergie transmise à chaque aller-retour, 4 Z_c Z_t / (Z_c + Z_t)^2, vaut environ 4 Z_c / Z_t = 0,8 % (pour Z_t réelle). Plus ce rapport est petit, plus le son dure et moins il est puissant.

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
- [Wogram K., The strings and the soundboard, dans Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/wogram/index.html)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-TAB-04** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
