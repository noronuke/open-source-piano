<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-CAD-04 · Stiffness of the wooden structure

*[Version française](Q-CAD-04.md)*

| | |
|---|---|
| System | [Plate and structure](../systemes/S-CAD.en.md) |
| Difficulty | ●●●○○ 3 (intermediate) |
| Status | open |
| Skills | Strength of materials, Finite element analysis, Wood science |

## The question

How stiff must the back frame, rim and beams be for the tuning and the soundboard not to move, and how can this be achieved with less wood?

## Why it matters

The wooden structure carries part of the load and stabilises the soundboard. Too flexible, the tuning moves with the climate; too heavy, the piano becomes impossible to transport.

## What is already known

Back frames with massive posts in uprights, laminated rim and beams in grands. Few published calculations.

## Ways to start

- Model of the complete plate-plus-wood structure
- Study the share of load carried by the wood
- Lightened structures (box sections, laminates)

## Calculations to do

Relative stiffness: compare E I of the posts and of the plate; at equal section, wood (E of about 10 GPa along the grain, Wood Handbook) contributes little compared with grey iron (E from 69 to 145 GPa depending on the class, Wikipedia, Gray iron).

## Measurements to make

Deformations with strain gauges during tuning and humidity changes.

## Parts concerned

- P-CAD-BARRAGE: Back frame (back posts) (Barrage (piano droit)), see [Plate and structure](../systemes/S-CAD.en.md)
- P-CAD-CEINTURE: Rim (Ceinture (piano à queue)), see [Plate and structure](../systemes/S-CAD.en.md)
- P-CAD-POUTRES: Beams (braces) (Poutres (piano à queue)), see [Plate and structure](../systemes/S-CAD.en.md)

## Sources

- Conklin H. A., Design and tone in the mechanoacoustic piano. Part II: Piano structure, JASA 100, 1996
- [Wood Handbook: Wood as an Engineering Material, USDA Forest Products Laboratory, FPL-GTR-282, 2021](https://research.fs.usda.gov/treesearch/62200)
- [Wikipedia, Gray iron (ASTM A48 classes, after Schweitzer 2003)](https://en.wikipedia.org/wiki/Gray_iron)

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-CAD-04** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
