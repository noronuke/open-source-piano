<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-COR-01 · Plan de cordes et inharmonicité

*[English version](Q-COR-01.en.md)*

| | |
|---|---|
| Système | [Cordes et accord](../systemes/S-COR.md) |
| Difficulté | ●●●○○ 3 (intermédiaire) |
| Statut | ouvert |
| Compétences | Acoustique musicale, Calcul scientifique et programmation, Accord, Résistance des matériaux |

## La question

Comment choisir longueurs, diamètres et tensions de toutes les cordes pour limiter l'inharmonicité, régulariser la tension et passer sans rupture des cordes lisses aux filées ?

## Pourquoi ça compte

Le plan de cordes est la colonne vertébrale du piano : il fixe la charge sur le cadre, l'inharmonicité (donc l'accord et le timbre) et la qualité de la transition entre cordes filées et lisses, point faible de beaucoup de pianos.

## Ce qu'on sait déjà

La raideur de la corde rend ses partiels plus aigus que les harmoniques exacts (Fletcher 1964). Conklin (partie III) décrit la conception du plan de cordes ; les techniciens utilisent des logiciels de calcul de plans de cordes, souvent non libres.

## Pistes pour commencer

- Outil libre de calcul de plan de cordes : longueur, diamètre, tension, contrainte, B par note, avec courbes
- Critères explicites : tension régulière, contrainte en fraction de la rupture du fil (fourchette à justifier ; l'exemple calculé du La 440 Hz est à 32 à 35 %), B progressif
- Étude de la transition filées-lisses : chevalet séparé, longueurs, B des deux côtés

## Calculs à faire

Fréquence : f1 = (1 / 2L) racine(T / mu), mu = rho pi d^2 / 4. Inharmonicité : fn = n f1 racine(1 + B n^2), B = pi^3 E d^4 / (64 T L^2). Contrainte : sigma = 4T / (pi d^2). Exemple calculé pour un La 440 Hz, avec des cotes indicatives : L = 0,39 m, d = 1 mm et rho = 7850 kg/m3 (norme ASTM A228) donnent mu = 6,2 g/m, T = 4 L^2 f^2 mu = 726 N et sigma = 924 MPa, soit 32 à 35 % de la rupture d'un fil de 2 620 à 2 930 MPa (Wikipédia, Piano wire) ; avec E = 207 GPa, B = 9 x 10^-4.

## Mesures à faire

Longueurs parlantes, diamètres et fréquences d'un piano de référence ; B mesuré par analyse spectrale de chaque note.

## Pièces concernées

- P-COR-LISSE : Corde lisse (Plain string), voir [Cordes et accord](../systemes/S-COR.md)
- P-COR-FILEE : Corde filée (Wound string), voir [Cordes et accord](../systemes/S-COR.md)
- P-TAB-CHEV-BAS : Chevalet des basses (Bass bridge), voir [Table d'harmonie, barres et chevalets](../systemes/S-TAB.md)

## Sources

- Fletcher H., Normal vibration frequencies of a stiff piano string, JASA 36, 1964
- Fletcher H., Blackham E. D., Stratton R., Quality of piano tones, JASA 34, 1962
- Conklin H. A., Design and tone in the mechanoacoustic piano. Part III: Piano strings and scale design, JASA 100, 1996
- [Wikipédia (en), Inharmonicity](https://en.wikipedia.org/wiki/Inharmonicity)
- [Wikipédia (en), Piano wire](https://en.wikipedia.org/wiki/Piano_wire)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-COR-01** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
