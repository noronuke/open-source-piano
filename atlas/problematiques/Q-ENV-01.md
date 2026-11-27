<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-ENV-01 · Humidité et dimensions

*[English version](Q-ENV-01.en.md)*

| | |
|---|---|
| Système | [Environnement](../systemes/S-ENV.md) |
| Difficulté | ●●●○○ 3 (intermédiaire) |
| Statut | ouvert |
| Compétences | Science du bois, Métrologie et protocoles d'essai, Accord |

## La question

Comment l'humidité modifie les dimensions des pièces en bois, le bombé de la table, l'accord et le serrage des garnitures, et comment concevoir pour y résister ?

## Pourquoi ça compte

Le bois change de dimension avec l'humidité ; la table, le sommier, les garnitures et les touches bougent, l'accord suit. C'est la première cause de dérèglement.

## Ce qu'on sait déjà

Humidité d'équilibre du bois de 7,7 % à 40 % d'humidité relative et de 12 % à 65 %, à 21 °C (Wood Handbook, tableau 4-2) ; coefficients de retrait tabulés (Wood Handbook, tableau 4-3). La hauteur du piano monte avec l'humidité (table qui gonfle et pousse le chevalet).

## Pistes pour commencer

- Suivre accord, humidité et température d'un piano sur une année (enregistreur)
- Modèle simple : humidité, bombé, tension, hauteur
- Conception tolérante : garnitures moins sensibles, sommier stabilisé

## Calculs à faire

Variation dimensionnelle = coefficient x variation d'humidité du bois. Épicéa de Sitka : 0,25 % par point en tangentiel et 0,14 % en radial (retraits totaux de 7,5 % et 4,3 % répartis sur 30 points, Wood Handbook, tableau 4-3) ; en longitudinal, le retrait total n'est que de 0,1 à 0,2 % pour la plupart des essences : négligeable (Wood Handbook, chapitre 4).

## Mesures à faire

Humidité relative et température ambiantes, humidité du bois, accord, frottement des touches.

## Pièces concernées

- P-CLA-TOUCHE : Touche (Key), voir [Clavier](../systemes/S-CLA.md)
- P-CLA-CHASSIS : Châssis de clavier (Key frame), voir [Clavier](../systemes/S-CLA.md)
- P-CLA-BARRES-GA : Barre de guide et barre arrière (Front rail and back rail), voir [Clavier](../systemes/S-CLA.md)
- P-CLA-GARN-MORT : Garniture de mortaise (Key bushing), voir [Clavier](../systemes/S-CLA.md)
- P-MEC-FOURCHE : Fourche (Flange), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-GARN-AXE : Garniture d'axe (Centre pin bushing), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-BARRE-CENT : Barre de centres (Main action rail), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-BARRE-MART-Q : Barre de marteaux (queue) (Hammer flange rail), voir [Mécanique](../systemes/S-MEC.md)
- P-COR-SOMMIER : Sommier de chevilles (Pinblock (wrest plank)), voir [Cordes et accord](../systemes/S-COR.md)
- P-TAB-TABLE : Table d'harmonie (Soundboard), voir [Table d'harmonie, barres et chevalets](../systemes/S-TAB.md)
- P-CAD-BARRAGE : Barrage (piano droit) (Back frame (back posts)), voir [Cadre et structure](../systemes/S-CAD.md)
- P-MEU-SOLE : Sole (plateau de clavier) (Keybed), voir [Meuble et pédalier](../systemes/S-MEU.md)
- P-MES-HYGRO : Hygromètre et enregistreur (Hygrometer and logger), voir [Mesure, réglage et outillage](../systemes/S-MES.md)
- P-ENV-REGUL : Régulateur d'humidité intégré (In-piano humidity control), voir [Environnement](../systemes/S-ENV.md)

## Sources

- [Wood Handbook: Wood as an Engineering Material, USDA Forest Products Laboratory, FPL-GTR-282, 2021](https://research.fs.usda.gov/treesearch/62200)
- [Wikipédia (en), Equilibrium moisture content](https://en.wikipedia.org/wiki/Equilibrium_moisture_content)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-ENV-01** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
