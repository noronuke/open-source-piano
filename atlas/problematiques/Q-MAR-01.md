<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MAR-01 · Compression, fatigue et usure du feutre de marteau

*[English version](Q-MAR-01.en.md)*

| | |
|---|---|
| Système | [Marteaux et feutres](../systemes/S-MAR.md) |
| Difficulté | ●●●●○ 4 (avancé) |
| Statut | ouvert |
| Compétences | Textiles et feutres, Dynamique et vibrations, Métrologie et protocoles d'essai, Calcul scientifique et programmation |

## La question

Comment modéliser et mesurer la raideur non linéaire et hystérétique du feutre, et sa dérive avec le jeu (tassement, rainures) ?

## Pourquoi ça compte

Le feutre est le ressort qui fabrique le timbre : plus on frappe fort, plus il se raidit et plus le son s'enrichit en harmoniques aigus. Il se tasse et s'use avec le jeu, ce qui change le son.

## Ce qu'on sait déjà

La force du feutre suit à peu près une loi de puissance F = K x u^p avec p de 2 à 4 environ (Hall, Boutillon, Giordano et Winans) ; Stulov a ajouté l'hystérésis (le feutre rend moins d'énergie qu'il n'en reçoit). Les paramètres varient d'un marteau à l'autre et le long du clavier.

## Pistes pour commencer

- Banc de compression dynamique libre (chute d'un marteau sur un capteur de force)
- Ajuster K, p et les paramètres d'hystérésis note par note
- Suivi du tassement après 100 000 frappes sur un frappeur automatique

## Calculs à faire

F = K u^p (u écrasement). Avec Stulov : F(t) = Q0 [u^p - (eps/tau) intégrale de u^p(s) exp((s-t)/tau) ds]. Échelles naturelles du choc (Hall) : temps m c / (2T), déplacement m c V / (2T), force 2 T V / c, avec m la masse du marteau, c la vitesse des ondes sur la corde, T la tension et V la vitesse du marteau ; en mezzo forte au médium, environ 1 ms, 1 mm et 10 N. Exemple calculé : corde de 726 N et 6,2 g/m (c = 343 m/s), V = 2 m/s, d'où 2 T V / c = 8,5 N : les forces de contact se comptent en dizaines de newtons.

## Mesures à faire

Force et écrasement pendant l'impact, sur marteaux neufs et usés ; profondeur des rainures.

## Pièces concernées

- P-MAR-FEUTRE : Feutre de marteau (Hammer felt), voir [Marteaux et feutres](../systemes/S-MAR.md)
- P-MAR-SOUS-FEUTRE : Sous-feutre (Underfelt), voir [Marteaux et feutres](../systemes/S-MAR.md)

## Sources

- Stulov A., Hysteretic model of the grand piano hammer felt, JASA 97, 1995
- Boutillon X., Model for piano hammers: Experimental determination and digital simulation, JASA 83, 1988
- Giordano N., Winans J. P., Piano hammers and their force compression characteristics: does a power law make sense?, JASA 107, 2000
- Conklin H. A., Design and tone in the mechanoacoustic piano. Part I: Piano hammers and tonal effects, JASA 99, 1996
- [Hall D. E., The hammer and the string, dans Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/hall/hall.html)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-MAR-01** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
