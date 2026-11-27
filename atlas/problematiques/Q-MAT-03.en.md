<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MAT-03 · 3D printing of action parts

*[Version française](Q-MAT-03.md)*

| | |
|---|---|
| System | [Materials and processes](../systemes/S-MAT.en.md) |
| Difficulty | ●●○○○ 2 (approachable) |
| Status | open |
| Skills | 3D printing, Materials science, Parametric CAD, Metrology and test protocols |

## The question

Which parts can be printed, in which material, with what accuracy and what creep under permanent load?

## Why it matters

3D printing lets anyone make action parts, but polymers creep under permanent load and expand with temperature.

## What is already known

Printed demonstration actions exist; action parts are small and lightly loaded, but some remain under permanent stress (springs, centre pin fits). Creep of polymers is well documented in general.

## Ways to start

- Print a complete note in PLA, PETG, filled nylon, resin; compare with wood
- Measure the creep of centre pin fits
- Design for printing (layer orientation, metal inserts)

## Calculations to do

Creep: strain versus time under constant stress; keep permanent stresses well below the creep limit of the material (to be measured or taken from material data sheets).

## Measurements to make

Dimensions after printing, dimensional drift and centre pin friction after weeks under load.

## Parts concerned

- P-MEC-BASCULE-D: Upright wippen (Chevalet (bascule) de droit), see [Action](../systemes/S-MEC.en.md)
- P-MEC-FOURCHE: Flange (Fourche), see [Action](../systemes/S-MEC.en.md)
- P-MES-CALIBRES: Regulating gauges (Règles et calibres de réglage), see [Measurement, regulation and tooling](../systemes/S-MES.en.md)
- P-MES-BANC-MEC: Action model (one-note jig) (Gabarit de mécanique (banc d'une note)), see [Measurement, regulation and tooling](../systemes/S-MES.en.md)

## Sources

- [Wikipedia, Creep (deformation)](https://en.wikipedia.org/wiki/Creep_(deformation))

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-MAT-03** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
