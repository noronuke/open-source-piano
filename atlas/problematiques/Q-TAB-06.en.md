<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-TAB-06 · Alternative materials for the soundboard

*[Version française](Q-TAB-06.md)*

| | |
|---|---|
| System | [Soundboard, ribs and bridges](../systemes/S-TAB.en.md) |
| Difficulty | ●●●●○ 4 (advanced) |
| Status | open |
| Skills | Wood science, Materials science, Musical acoustics, Finite element analysis |

## The question

Local woods, lower-grade spruce sorted by measurement, plywood, sandwich, composites: what can replace instrument-grade spruce?

## Why it matters

Instrument-grade spruce is expensive and rare. An open piano must be able to use local wood or materials available everywhere.

## What is already known

Radiation ratio of wood: sqrt(E / rho^3) (Wegst, Bucur), used to compare species. Plywood soundboards (budget pianos) and composite ones have existed, with a sound judged different.

## Ways to start

- Sort local woods by measurement (E, rho, damping) rather than by appearance
- Sandwich soundboard (thin skins, light core) calculated for the same stiffness and a lower mass
- Compare on a one-octave bench (milestone 3)

## Calculations to do

Radiation ratio R = sqrt(E / rho^3), in m^4/(kg s). Worked example for Sitka spruce (Wood Handbook: E_L = 11.9 GPa, rho = 450 kg/m3): R = 11.4. Equal plate stiffness: E h^3 constant; mass per unit area rho h.

## Measurements to make

Modulus (free flexural vibration), density and damping of test pieces, then modes of a soundboard.

## Parts concerned

- P-TAB-TABLE: Soundboard (Table d'harmonie), see [Soundboard, ribs and bridges](../systemes/S-TAB.en.md)

## Sources

- Wegst U. G. K., Wood for sound, American Journal of Botany 93, 2006
- Bucur V., Acoustics of Wood, 2nd ed., Springer, 2006
- [Wood Handbook: Wood as an Engineering Material, USDA Forest Products Laboratory, FPL-GTR-282, 2021](https://research.fs.usda.gov/treesearch/62200)

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-TAB-06** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
