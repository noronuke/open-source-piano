<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MEC-10 · Tolerances and scatter over 88 notes

*[Version française](Q-MEC-10.md)*

| | |
|---|---|
| System | [Action](../systemes/S-MEC.en.md) |
| Difficulty | ●●●○○ 3 (intermediate) |
| Status | open |
| Skills | Manufacturing and machining, Metrology and test protocols, Parametric CAD, Industrialisation and costing |

## The question

Which manufacturing tolerances ensure that an action can be regulated in a few hours, and how can they be held in small batches?

## Why it matters

An action made with poor tolerances needs hours of note-by-note regulation; with good tolerances, regulation becomes a check.

## What is already known

Industrial makers hold their tolerances with jigs and moulded parts; these tolerances are not published. The project has to establish its own, from the shared dimensions (mesures/interfaces.csv).

## Ways to start

- Tolerance chain from key to hammer: which dimensions are critical, which are taken up by a regulation
- Sensitivity analysis on the parametric model
- Free drilling and assembly jigs

## Calculations to do

Tolerance chain: worst-case resulting tolerance = sum of the tolerances; statistical = root sum of squares.

## Measurements to make

Actual scatter of dimensions on existing actions (measurement campaign), regulation time per note.

## Parts concerned

- P-CLA-BARRE-BAL: Balance rail (Barre de balancier), see [Keyboard](../systemes/S-CLA.en.md)
- P-MEC-BASCULE-D: Upright wippen (Chevalet (bascule) de droit), see [Action](../systemes/S-MEC.en.md)
- P-MEC-MANCHE: Hammer shank (Manche de marteau), see [Action](../systemes/S-MEC.en.md)
- P-MEC-AXE: Centre pin (Axe (centre)), see [Action](../systemes/S-MEC.en.md)
- P-MEC-BARRE-CENT: Main action rail (Barre de centres), see [Action](../systemes/S-MEC.en.md)
- P-MEC-CONSOLES: Action brackets (Consoles de mécanique), see [Action](../systemes/S-MEC.en.md)
- P-MEC-FIL-ETF-D: Upright damper wire (Fil d'étouffoir de droit), see [Action](../systemes/S-MEC.en.md)
- P-MEC-BASCULE-Q: Grand repetition wippen (Chevalet à répétition double), see [Action](../systemes/S-MEC.en.md)
- P-MEC-BARRE-MART-Q: Hammer flange rail (Barre de marteaux (queue)), see [Action](../systemes/S-MEC.en.md)
- P-MEC-BARRE-CHEV-Q: Wippen rail (Barre des chevalets (queue)), see [Action](../systemes/S-MEC.en.md)

## Sources

- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2nd ed., Vestal Press, 1993

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-MEC-10** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
