<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-CLA-03 · Inertie de la touche : plombs ou ressorts

*[English version](Q-CLA-03.en.md)*

| | |
|---|---|
| Système | [Clavier](../systemes/S-CLA.md) |
| Difficulté | ●●●○○ 3 (intermédiaire) |
| Statut | ouvert |
| Compétences | Dynamique et vibrations, Conception mécanique, Pratique pianistique |

## La question

Peut-on alléger les touches (moins de plomb) sans perdre le contrôle du jeu rapide et du pianissimo, par exemple avec des ressorts d'aide ou une autre répartition des masses ?

## Pourquoi ça compte

Les plombs augmentent l'inertie : la touche résiste plus au jeu rapide qu'on ne le voit au poids statique. Les ressorts d'aide existent, mais leur effet sur la sensation dynamique est discuté.

## Ce qu'on sait déjà

Askenfelt et Jansson ont mesuré les mouvements de touche et de marteau : à forte dynamique, l'inertie domine l'effort au doigt. Stanwood rappelle les ordres de grandeur d'Ortmann : l'effort minimal au doigt passe d'environ 80 g en pianissimo à 280 g en mezzo forte et 900 g et plus en fortissimo, et 70 à 80 % de l'effort sert à lancer le marteau. Les plombs compensent le marteau en statique, pas en dynamique (Conklin). Des fabricants ont proposé des ressorts ou des aimants pour alléger le plomb : un chevalet à ressort d'aide permet de retirer un ou deux plombs par touche (Igrec) ; les modèles multicorps (Hirschkorn, McPhee, Birkett) permettent de comparer les solutions.

## Pistes pour commencer

- Modèle dynamique à un degré de liberté de la touche et du marteau, puis multicorps
- Comparer à masse égale ressenti statique et dynamique : plomb à l'avant, plomb à l'arrière, ressort
- Essais en aveugle avec des pianistes sur un banc d'une note

## Calculs à faire

Inertie ramenée au doigt : I_eq = somme(m_i x (r_i / r_doigt)^2) (masses et bras ramenés au balancier, le marteau avec le carré du rapport de levier). Le marteau compte environ 25 à 36 fois sa masse si le rapport est de 5 à 6 (Stanwood trouve un rapport moyen de 6,0 sur un piano mesuré).

## Mesures à faire

Force au doigt en fonction du temps pour des enfoncements rapides (capteur de force), vitesse du marteau à l'impact.

## Pièces concernées

- P-CLA-TOUCHE : Touche (Key), voir [Clavier](../systemes/S-CLA.md)
- P-CLA-PLOMB : Plomb de touche (Key lead), voir [Clavier](../systemes/S-CLA.md)
- P-MEC-RESS-AIDE : Ressort d'aide du chevalet (Wippen assist spring), voir [Mécanique](../systemes/S-MEC.md)

## Sources

- Askenfelt A., Jansson E. V., From touch to string vibrations. II: The motion of the key and hammer, JASA 90, 1991
- Hirschkorn M., McPhee J., Birkett S., Dynamic modeling and experimental testing of a piano action mechanism, ASME J. Computational and Nonlinear Dynamics 1, 2006
- [Stanwood D., Down Weight versus Equation Piano Key Balancing: Shifting the Paradigm, 2014 (renvoie à l'équation d'équilibre publiée dans le Piano Technicians Journal, février 2000)](http://www.stanwoodpiano.com/june2014.pdf)
- [Conklin H. A., Piano design factors: their influence on tone and acoustical performance, dans Askenfelt A. (dir.), Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/conklin/conklin.html)
- [Igrec M., Pianos Inside Out, 2013, chapitre 9 « Touch, Geometry, and Playability » (pages publiées par l'auteur)](https://www.pianosinsideout.com/action.pdf)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-CLA-03** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
