<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-CAD-05 · Safety: stored energy and failure

*[Version française](Q-CAD-05.md)*

| | |
|---|---|
| System | [Plate and structure](../systemes/S-CAD.en.md) |
| Difficulty | ●●○○○ 2 (approachable) |
| Status | open |
| Skills | Safety and standards, Strength of materials |

## The question

What energies are stored in a piano (strings, plate, lid, mass), what happens in case of failure, and what safety rules for workshops?

## Why it matters

A piano stores a lot of energy in its strings; a cracked plate, a string that breaks, a lid that falls or a piano that tips over can injure. An open project must say so and measure it.

## What is already known

See DANGERS.md in the repository. Plate failures are rare but serious; string breakage is common and happens mostly during tuning.

## Ways to start

- Calculation of the elastic energy per string and in total
- Workshop rules for bringing a prototype up to tension (shields, goggles, gradual pull-up)
- Destructive tests on alternative plate test pieces

## Calculations to do

Elastic energy of a string: E = T^2 L / (2 E_steel A). Worked example: T = 750 N, L = 1 m, A = 0.785 mm2 (1 mm wire), E_steel = 207 GPa (ASTM A228) give 1.7 J. For the whole scale, add up string by string (Q-COR-09): with some 230 strings each storing of the order of a joule, the total is counted in hundreds of joules.

## Measurements to make

Elongation and tension during pull-up, visual checks of the plate.

## Parts concerned

- P-CAD-CADRE: Cast-iron plate (Cadre en fonte), see [Plate and structure](../systemes/S-CAD.en.md)
- P-MEU-COUVERCLE: Lid and lid prop (Couvercle et béquille), see [Case and pedals](../systemes/S-MEU.en.md)
- P-MEU-CYLINDRE: Fallboard (Cylindre), see [Case and pedals](../systemes/S-MEU.en.md)
- P-MEU-PIEDS: Legs and casters (Pieds et roulettes), see [Case and pedals](../systemes/S-MEU.en.md)

## Sources

- [DANGERS.md, Open Source Piano](https://github.com/noronuke/open-source-piano/blob/main/DANGERS.md)
- [Wikipedia, Piano wire](https://en.wikipedia.org/wiki/Piano_wire)

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-CAD-05** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
