<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-CLA-02 · Frottement des touches dans leurs garnitures

*[English version](Q-CLA-02.en.md)*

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

Les garnitures de mortaise sont en drap de laine ; le réglage se fait au pinçage ou au gonflage (vapeur) des garnitures, et par pointes de guide ovales qu'on tourne. Les pointes ne sont pas des paliers : elles guident la touche, qui bascule sur le balancier, et le frottement des garnitures sur les pointes s'ajoute directement à l'effort du pianiste (brevet US 7 638 696). Le frottement total d'une note montée (touche et mécanique), moitié de l'écart entre enfoncement et remontée, vaut 12 g dans l'exemple d'Igrec.

## Pistes pour commencer

- Comparer drap de laine, feutre synthétique, PTFE et douilles imprimées sur un banc de frottement
- Pointes de guide à section contrôlée et garnitures à épaisseur calibrée
- Mortaises usinées à la CNC avec une tolérance serrée pour supprimer le rattrapage manuel

## Calculs à faire

Ramener chaque frottement au doigt par le travail : F_doigt x course au doigt = somme des (force de frottement x glissement) à chaque contact. À la pointe de guide, la garniture glisse sur presque toute la course de la touche : son frottement (2 mu N, N serrage de chaque côté) passe presque entier au doigt. À la pointe de balancier, la garniture est presque sur l'axe de basculement : pour une garniture à 15 mm au-dessus de cet axe et une touche de 250 mm de bras avant enfoncée de 10 mm, elle glisse d'environ 15 x 10 / 250 = 0,6 mm, et son frottement ne compte au doigt que pour 0,6 / 10 = 6 %. Le coefficient mu du drap sur une pointe nickelée n'est pas publié : à mesurer (Q-MAT-02).

## Mesures à faire

Frottement de la touche seule (sans mécanique) et montée ; jeu latéral au guide ; répéter à 40 % et 70 % d'humidité relative.

## Pièces concernées

- P-CLA-CHASSIS : Châssis de clavier (Key frame), voir [Clavier](../systemes/S-CLA.md)
- P-CLA-BARRE-BAL : Barre de balancier (Balance rail), voir [Clavier](../systemes/S-CLA.md)
- P-CLA-BARRES-GA : Barre de guide et barre arrière (Front rail and back rail), voir [Clavier](../systemes/S-CLA.md)
- P-CLA-POINTE-BAL : Pointe de balancier (Balance pin), voir [Clavier](../systemes/S-CLA.md)
- P-CLA-POINTE-GUI : Pointe de guide (Front rail pin), voir [Clavier](../systemes/S-CLA.md)
- P-CLA-GARN-MORT : Garniture de mortaise (Key bushing), voir [Clavier](../systemes/S-CLA.md)
- P-MEU-SOLE : Sole (plateau de clavier) (Keybed), voir [Meuble et pédalier](../systemes/S-MEU.md)

## Sources

- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2e éd., Vestal Press, 1993
- Igrec M., Pianos Inside Out, 2013
- [Clark B., Reduced friction piano action pins, brevet US 7 638 696, 2009](https://patents.google.com/patent/US7638696B2/en)
- [Igrec M., Pianos Inside Out, 2013, chapitre 9 « Touch, Geometry, and Playability » (pages publiées par l'auteur)](https://www.pianosinsideout.com/action.pdf)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-CLA-02** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
