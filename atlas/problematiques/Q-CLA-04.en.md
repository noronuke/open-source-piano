<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-CLA-04 · Key stiffness and material

*[Version française](Q-CLA-04.md)*

| | |
|---|---|
| System | [Keyboard](../systemes/S-CLA.en.md) |
| Difficulty | ●●○○○ 2 (approachable) |
| Status | open |
| Skills | Strength of materials, Wood science, Materials science |

## The question

How much key deflection is acceptable, and which woods or substitute materials (local woods, laminates, composites) keep stiffness and lightness?

## Why it matters

A key that bends absorbs part of the gesture and makes control less precise, especially on the long keys of the grand piano and in the bass.

## What is already known

Keys are traditionally made of spruce, basswood or pine, light and stiff species. Woods of instrument grade are becoming scarce; composites exist on some modern keyboards.

## Ways to start

- Deflection calculation note by note, with the real cross-sections
- Compare spruce, basswood, poplar, local pine, laminates and wood-fibre sandwiches
- Optimised section (variable height) at equal mass

## Calculations to do

Approximation of the key as a cantilever clamped at the balance rail and loaded at its end: f = F L^3 / (3 E I), with I = b h^3 / 12. Worked example: F = 1 N, L = 0.25 m, E = 10 GPa, b = 22 mm, h = 25 mm give I = 2.9 x 10^-8 m^4 and f = 0.018 mm. In loud playing, the force at the finger can reach the equivalent of several kilograms (Conklin): at 30 N the deflection grows to about 0.55 mm, more than 5% of a 10 mm key dip. Deflection scales as L^3 / h^3: a key twice as long with the same section bends eight times more.

## Measurements to make

Deflection under a known load, mass and centre of gravity of each key, modulus of the woods used.

## Parts concerned

- P-CLA-TOUCHE: Key (Touche), see [Keyboard](../systemes/S-CLA.en.md)

## Sources

- [Wood Handbook: Wood as an Engineering Material, USDA Forest Products Laboratory, FPL-GTR-282, 2021](https://research.fs.usda.gov/treesearch/62200)
- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2nd ed., Vestal Press, 1993
- [Conklin H. A., Piano design factors: their influence on tone and acoustical performance, in Askenfelt A. (ed.), Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/conklin/conklin.html)

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-CLA-04** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
