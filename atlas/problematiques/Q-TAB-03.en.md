<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-TAB-03 · Sizing the soundboard ribs

*[Version française](Q-TAB-03.md)*

| | |
|---|---|
| System | [Soundboard, ribs and bridges](../systemes/S-TAB.en.md) |
| Difficulty | ●●●●○ 4 (advanced) |
| Status | open |
| Skills | Strength of materials, Finite element analysis, Cabinetmaking and lutherie, Musical acoustics |

## The question

How many ribs, of what section, at what spacing and with what orientation, for the desired stiffness and mass distribution?

## Why it matters

The ribs set the stiffness in the weak direction of the wood and the mass distribution: they decide the response in the bass and the transition to the treble.

## What is already known

Spruce ribs glued perpendicular to the grain, often tapered at the ends. The choices are empirical and specific to each maker; finite element models make it possible to compare them.

## Ways to start

- Parametric study (number, section, spacing, tapering) on the Q-TAB-01 model
- Optimisation of stiffness at given mass
- Laminated or composite ribs

## Calculations to do

Stiffness of a glued rib: composite beam with the soundboard (parallel axis theorem); I = I_rib + A d^2 + contribution of the soundboard.

## Measurements to make

Bending stiffness of ribbed soundboards at various points, modes.

## Parts concerned

- P-TAB-BARRES: Ribs (Barres de table), see [Soundboard, ribs and bridges](../systemes/S-TAB.en.md)

## Sources

- Berthaut J., Ichchou M. N., Jézéquel L., Piano soundboard: structural behavior, numerical and experimental study in the modal range, Applied Acoustics 64, 2003
- Chaigne A., Cotté B., Viggiano R., Dynamical properties of piano soundboards, JASA 133, 2013
- Conklin H. A., Design and tone in the mechanoacoustic piano. Part II: Piano structure, JASA 100, 1996

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-TAB-03** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
