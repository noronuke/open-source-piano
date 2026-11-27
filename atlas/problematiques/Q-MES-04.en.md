<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MES-04 · Standard regulation protocol and free tooling

*[Version française](Q-MES-04.md)*

| | |
|---|---|
| System | [Measurement, regulation and tooling](../systemes/S-MES.en.md) |
| Difficulty | ●○○○○ 1 (entry) |
| Status | in progress |
| Skills | Regulation and voicing, Documentation and translation, Metrology and test protocols |

## The question

Write a quantified, verifiable regulation protocol, and the free tooling that goes with it, so that every instrument of the project is regulated in the same way.

## Why it matters

A quantified regulation protocol lets any technician regulate an instrument of the project in the same way, and say whether a modification improves it or not.

## What is already known

Regulation manuals exist (Reblitz, makers' documents), with specifications specific to each make. The project must write its own, free. The repository has started: docs/mesurer.md (how to measure) and mesures/campagne.md (dimensions to record first).

## Ways to start

- Ordered list of regulations with target dimension and tolerance
- Fillable regulation sheets
- Free tools (printable gauges)

## Calculations to do

Tolerances derived from the tolerance chain analysis (Q-MEC-10).

## Measurements to make

Regulation time, dimensions before and after.

## Parts concerned

- P-CLA-BARRES-GA: Front rail and back rail (Barre de guide et barre arrière), see [Keyboard](../systemes/S-CLA.en.md)
- P-CLA-RONDELLES: Balance and front rail punchings (Rondelles de balancier et de guide), see [Keyboard](../systemes/S-CLA.en.md)
- P-CLA-FEUTRE-AV: Front rail felt (Feutre de barre de guide), see [Keyboard](../systemes/S-CLA.en.md)
- P-MEC-POUPEE-D: Upright let-off button (Poupée d'échappement de droit), see [Action](../systemes/S-MEC.en.md)
- P-MEC-POUPEE-Q: Grand let-off button (Poupée d'échappement de queue), see [Action](../systemes/S-MEC.en.md)
- P-MEC-VIS-REP: Drop screw (Vis de chute (de répétition)), see [Action](../systemes/S-MEC.en.md)
- P-MEC-VIS-LEVREP: Repetition lever regulating screw (Vis de réglage du levier de répétition), see [Action](../systemes/S-MEC.en.md)
- P-MEC-VIS-ECHQ: Jack regulating screw (Vis de réglage de l'échappement de queue), see [Action](../systemes/S-MEC.en.md)
- P-MEC-BARRE-POUPEES: Let-off rail (Barre de poupées), see [Action](../systemes/S-MEC.en.md)
- P-MES-CALIBRES: Regulating gauges (Règles et calibres de réglage), see [Measurement, regulation and tooling](../systemes/S-MES.en.md)
- P-MES-BANC-MEC: Action model (one-note jig) (Gabarit de mécanique (banc d'une note)), see [Measurement, regulation and tooling](../systemes/S-MES.en.md)
- P-MES-OUTILS-AXE: Bushing and centre pin tools (Outils de garniture et d'axe), see [Measurement, regulation and tooling](../systemes/S-MES.en.md)

## Sources

- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2nd ed., Vestal Press, 1993
- [docs/mesurer.md, Open Source Piano](https://github.com/noronuke/open-source-piano/blob/main/docs/mesurer.md)

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-MES-04** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
