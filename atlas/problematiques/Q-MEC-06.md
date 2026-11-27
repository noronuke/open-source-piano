<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MEC-06 · Étouffoirs : étouffer vite et sans bruit

*[English version](Q-MEC-06.en.md)*

| | |
|---|---|
| Système | [Mécanique](../systemes/S-MEC.md) |
| Difficulté | ●●●○○ 3 (intermédiaire) |
| Statut | ouvert |
| Compétences | Acoustique musicale, Dynamique et vibrations, Textiles et feutres, Réglage et harmonisation |

## La question

Quels feutre, géométrie et force d'appui étouffent une corde en moins de temps qu'il n'en faut à l'oreille pour l'entendre traîner, sans bruit de contact ni charge excessive sur la pédale ?

## Pourquoi ça compte

Un étouffoir lent ou incomplet laisse traîner les notes ; trop fort, il alourdit la pédale et fait du bruit.

## Ce qu'on sait déjà

Les feutres d'étouffoir sont en laine, en coin dans le médium et plats dans les aigus ; les notes les plus aiguës n'ont pas d'étouffoir. Lehtonen et collègues ont analysé l'effet de la pédale forte (résonance de sympathie).

## Pistes pour commencer

- Mesurer le temps de décroissance de 40 dB après relâchement selon le feutre et la force
- Modèle de l'étouffoir comme amortisseur visqueux appliqué à la corde
- Feutres synthétiques ou mixtes

## Calculs à faire

Décroissance exponentielle : amplitude A(t) = A0 x exp(-t / tau) ; temps pour 60 dB : T60 = ln(1000) x tau = 6,9 tau ; pour 40 dB, 4,6 tau. Repère mesuré : en staccato, l'étouffoir retombe environ 80 ms après le contact du marteau et arrête la corde après quelques rebonds (Askenfelt et Jansson) ; la durée d'étouffement à viser n'est pas publiée, elle est à fixer par la mesure et l'écoute.

## Mesures à faire

Signal de la corde (micro ou capteur) avant et après la retombée de l'étouffoir, force d'appui, bruit de contact.

## Pièces concernées

- P-MEC-CUILLER : Cuillère (Damper spoon), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-LEVIER-ETF : Levier d'étouffoir de droit (Upright damper lever), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-FIL-ETF-D : Fil d'étouffoir de droit (Upright damper wire), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-TETE-ETF : Tête d'étouffoir (Damper head (block)), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-FEUTRE-ETF : Feutre d'étouffoir (Damper felt), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-RESS-ETF : Ressort d'étouffoir (Damper spring), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-ETF-Q : Levier d'étouffoir de queue (Grand damper underlever), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-FIL-ETF : Fil et guide d'étouffoir de queue (Grand damper wire and guide rail), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-PLOMB-ETF : Plomb de levier d'étouffoir (queue) (Damper underlever lead), voir [Mécanique](../systemes/S-MEC.md)

## Sources

- Lehtonen H.-M., Penttinen H., Rauhala J., Välimäki V., Analysis and modeling of piano sustain-pedal effects, JASA 122, 2007
- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2e éd., Vestal Press, 1993
- [Askenfelt A., Jansson E. V., From touch to string vibrations, dans Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/askenflt/askenflt.html)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-MEC-06** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
