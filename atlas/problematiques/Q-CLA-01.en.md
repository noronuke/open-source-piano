<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-CLA-01 · Key weight scatter and balancing

*[Version française](Q-CLA-01.md)*

| | |
|---|---|
| System | [Keyboard](../systemes/S-CLA.en.md) |
| Difficulty | ●●○○○ 2 (approachable) |
| Status | open |
| Skills | Mechanical design, Regulation and voicing, Scientific computing and programming, Metrology and test protocols |

## The question

How can 88 keys be given an even downweight and upweight, with an inertia that progresses without jumps from bass to treble?

## Why it matters

Key weight and inertia are what the pianist feels first. A key heavier or lighter than its neighbours is noticed at once and spoils evenness of playing.

## What is already known

Technicians measure downweight and upweight with calibrated weights; half their difference estimates friction, their mean the balance weight. Stanwood's methods formalise the link between hammer mass, leverage and balance weight, and compute the leads note by note.

## Ways to start

- Free spreadsheet or script: hammer mass and measured leverage give the lead to add to each key
- Target curve of balance weight and of hammer mass progressing from bass to treble
- Replace lead with brass or steel: volumes, drilling, effect on inertia
- Removable screw-in leads to adjust without re-drilling

## Calculations to do

Static balance about the balance rail: weight at the finger = (sum of the moments of the key, wippen and hammer masses referred to the balance rail, minus those of the leads) / front lever arm. Friction F = (DW - UW) / 2; balance weight B = (DW + UW) / 2. Igrec's example: B = 36 g and F = 12 g give DW = 48 g and UW = 24 g. Sensitivity: with a leverage of 6, removing 1 g from the hammer removes 6 g from DW, UW and B at once (Igrec).

## Measurements to make

Downweight and upweight of each key, hammer masses, leverage (hammer travel / key travel) on a jig, position and mass of the existing leads.

## Parts concerned

- P-CLA-TOUCHE: Key (Touche), see [Keyboard](../systemes/S-CLA.en.md)
- P-CLA-DIESE: Sharp (accidental) (Feinte (dièse)), see [Keyboard](../systemes/S-CLA.en.md)
- P-CLA-PLOMB: Key lead (Plomb de touche), see [Keyboard](../systemes/S-CLA.en.md)
- P-CLA-BARRE-BAL: Balance rail (Barre de balancier), see [Keyboard](../systemes/S-CLA.en.md)
- P-MEC-RESS-AIDE: Wippen assist spring (Ressort d'aide du chevalet), see [Action](../systemes/S-MEC.en.md)
- P-MEC-PLOMB-ETF: Damper underlever lead (Plomb de levier d'étouffoir (queue)), see [Action](../systemes/S-MEC.en.md)
- P-MES-POIDS: Key weights (Jeu de poids de touche), see [Measurement, regulation and tooling](../systemes/S-MES.en.md)

## Sources

- [Stanwood D., Down Weight versus Equation Piano Key Balancing: Shifting the Paradigm, 2014 (refers to the Equation of Balance published in the Piano Technicians Journal, February 2000)](http://www.stanwoodpiano.com/june2014.pdf)
- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2nd ed., Vestal Press, 1993
- Igrec M., Pianos Inside Out, 2013
- [Igrec M., Pianos Inside Out, 2013, chapter 9 "Touch, Geometry, and Playability" (sample pages published by the author)](https://www.pianosinsideout.com/action.pdf)
- [Conklin H. A., Piano design factors: their influence on tone and acoustical performance, in Askenfelt A. (ed.), Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/conklin/conklin.html)

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-CLA-01** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
