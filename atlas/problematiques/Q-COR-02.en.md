<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-COR-02 · Design of wound strings

*[Version française](Q-COR-02.md)*

| | |
|---|---|
| System | [Strings and tuning](../systemes/S-COR.en.md) |
| Difficulty | ●●●●○ 4 (advanced) |
| Status | open |
| Skills | Musical acoustics, Metallurgy and foundry, Manufacturing and machining |

## The question

Core, single or double winding, winding material: how should a wound string be designed that is in tune, has low inharmonicity, does not buzz and can be made?

## Why it matters

Wound strings give the bass the mass it needs without the stiffness of a solid string. Badly designed, they are inharmonic, dull or buzzing.

## What is already known

Steel core, one or two copper windings; makers calculate the winding diameter for the required frequency. B for a wound string is calculated with the stiffness of the core and the total mass (Fletcher and Rossing, Conklin).

## Ways to start

- Free wound string calculator (mass per unit length, B, tension)
- Small string winding machine (lathe) and protocol
- Measurements of B and sustain on home-made and commercial strings

## Calculations to do

Mass per unit length: mu = rho_steel pi d_core^2 / 4 + sum of the winding layers (rho_copper x cross-section x packing factor). B calculated with E and d of the core alone (approximation).

## Measurements to make

Mass per unit length, B and decay of wound strings of various designs.

## Parts concerned

- P-COR-FILEE: Wound string (Corde filée), see [Strings and tuning](../systemes/S-COR.en.md)

## Sources

- Conklin H. A., Design and tone in the mechanoacoustic piano. Part III: Piano strings and scale design, JASA 100, 1996
- Fletcher N. H., Rossing T. D., The Physics of Musical Instruments, 2nd ed., Springer, 1998
- [Wikipedia, Piano wire](https://en.wikipedia.org/wiki/Piano_wire)

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-COR-02** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
