<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MEC-09 · Ressorts : dimensionnement, dispersion et fatigue

*[English version](Q-MEC-09.en.md)*

| | |
|---|---|
| Système | [Mécanique](../systemes/S-MEC.md) |
| Difficulté | ●●○○○ 2 (abordable) |
| Statut | ouvert |
| Compétences | Résistance des matériaux, Conception mécanique, Métallurgie et fonderie |

## La question

Comment spécifier et fabriquer les ressorts de la mécanique pour qu'ils soient réguliers d'une note à l'autre et ne se fatiguent pas ?

## Pourquoi ça compte

Chaque note a plusieurs ressorts (échappement, rappel, étouffoir, répétition). Leur dispersion se ressent au toucher et leur fatigue dérègle la mécanique.

## Ce qu'on sait déjà

Ressorts en fil d'acier à ressort, souvent pliés à la main ; la force se règle au pliage. Les lois des ressorts de torsion et de flexion sont classiques.

## Pistes pour commencer

- Spécifier chaque ressort par sa raideur et sa précontrainte plutôt que par sa forme
- Gabarit de pliage reproductible
- Essais de fatigue à un million de cycles

## Calculs à faire

Ressort de torsion : k = E d^4 / (64 D n) (N.m par radian, d diamètre du fil, D diamètre d'enroulement, n spires). Contrainte : sigma = 32 M / (pi d^3), à comparer à la limite d'endurance du fil.

## Mesures à faire

Raideur et force de précontrainte de chaque ressort, perte de force après cycles.

## Pièces concernées

- P-MEC-RESS-ECH : Ressort d'échappement (Jack spring), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-RESS-NOIX : Ressort de rappel de marteau (Butt spring), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-RESS-ETF : Ressort d'étouffoir (Damper spring), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-RESS-REP : Ressort de répétition (Repetition spring), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-RESS-AIDE : Ressort d'aide du chevalet (Wippen assist spring), voir [Mécanique](../systemes/S-MEC.md)
- P-MEU-RESS-PED : Ressorts de pédale (Pedal springs), voir [Meuble et pédalier](../systemes/S-MEU.md)

## Sources

- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2e éd., Vestal Press, 1993

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-MEC-09** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
