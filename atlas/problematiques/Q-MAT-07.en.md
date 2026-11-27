<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MAT-07 · Cost and small-batch manufacture

*[Version française](Q-MAT-07.md)*

| | |
|---|---|
| System | [Materials and processes](../systemes/S-MAT.en.md) |
| Difficulty | ●●○○○ 2 (approachable) |
| Status | open |
| Skills | Industrialisation and costing, Manufacturing and machining, Documentation and translation |

## The question

What does each subassembly cost, where are the expensive items, and which design decisions lower the cost without degrading the instrument?

## Why it matters

For the open piano to exist, it must be buildable at a reasonable cost in small batches. Knowing where the money goes guides every decision.

## What is already known

Industrial costs are not published; the prices of spare parts give a bound. A historical landmark: the 1942 military upright, designed to use only 10% of the metal of an ordinary piano, cost less than 500 dollars of the time to make (Wikipedia, Victory Vertical). The step-by-step making of a concert grand is told by Barron (2006). The project's bill of materials is still to be built.

## Ways to start

- Open bill of materials with estimated times and costs per part
- Identify the ten most expensive parts to make
- Manufacturing alternatives for each

## Calculations to do

Cost = materials + machine time + labour + tooling amortised over the batch.

## Measurements to make

Actual manufacturing times of the prototypes, material prices.

## Parts concerned

- P-CLA-PLAQUAGE: Keytop (Plaquage de touche), see [Keyboard](../systemes/S-CLA.en.md)
- P-CLA-PLOMB: Key lead (Plomb de touche), see [Keyboard](../systemes/S-CLA.en.md)
- P-MEU-CAISSE: Case (Caisse (meuble)), see [Case and pedals](../systemes/S-MEU.en.md)

## Sources

- [Wikipedia, Bill of materials](https://en.wikipedia.org/wiki/Bill_of_materials)
- [Wikipedia, Victory Vertical (1942 military upright piano)](https://en.wikipedia.org/wiki/Victory_Vertical)
- Barron J., Piano: The Making of a Steinway Concert Grand, Holt, 2006
- [Open Source Hardware Association, Open Source Hardware Definition 1.0](https://www.oshwa.org/definition/)

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-MAT-07** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
