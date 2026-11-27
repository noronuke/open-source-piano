<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MEU-04 · Dismountable, transportable piano

*[Version française](Q-MEU-04.md)*

| | |
|---|---|
| System | [Case and pedals](../systemes/S-MEU.en.md) |
| Difficulty | ●●●●○ 4 (advanced) |
| Status | open |
| Skills | Mechanical design, Strength of materials, Safety and standards, Industrialisation and costing |

## The question

Can a piano be designed whose subassemblies separate for transport and assembly by two people, without losing tuning stability?

## Why it matters

Even a small upright weighs about 136 kg and a concert grand about 480 kg (Wikipedia, Piano); transport is expensive and causes injuries. An open piano could go where pianos do not go, if it can be taken apart.

## What is already known

A documented example of a piano designed for transport: a 1942 upright made for troops, 102 cm high and 206 kg, carried by four men with handles under the keybed, without legs, transportable by ship or aircraft (Wikipedia, Victory Vertical). It could not be taken apart. Tuning has to hold despite dismountable joints, which pushes towards keeping the tensioned structure in one block.

## Ways to start

- Split into subassemblies: tensioned block (plate, pinblock, soundboard), action and keyboard, case
- Dismountable joints with precise location (dowels, stops)
- Aim for subassemblies under 50 kg, carried by two: French labour law limits habitual carrying to 55 kg per worker unless medically cleared (never more than 105 kg), and to 25 kg for women workers (Code du travail, article R4541-9)

## Calculations to do

Mass per subassembly; stiffness of the dismountable joints compared with that of the structure.

## Measurements to make

Mass, assembly time, tuning drift after taking apart and reassembling.

## Parts concerned

- P-CAD-CADRE: Cast-iron plate (Cadre en fonte), see [Plate and structure](../systemes/S-CAD.en.md)
- P-MEU-CAISSE: Case (Caisse (meuble)), see [Case and pedals](../systemes/S-MEU.en.md)

## Sources

- [Wikipedia, Piano](https://en.wikipedia.org/wiki/Piano)
- [Wikipedia, Victory Vertical (1942 military upright piano)](https://en.wikipedia.org/wiki/Victory_Vertical)
- [French Labour Code (Code du travail), article R4541-9 (manual handling of loads)](https://code.travail.gouv.fr/code-du-travail/r4541-9)

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-MEU-04** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
