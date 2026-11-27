<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-COR-09 · Survey the string scale of an existing piano

*[Version française](Q-COR-09.md)*

| | |
|---|---|
| System | [Strings and tuning](../systemes/S-COR.en.md) |
| Difficulty | ●○○○○ 1 (entry) |
| Status | open |
| Skills | Metrology and test protocols, Tuning, Scientific computing and programming |

## The question

Measure the speaking lengths, diameters and string types of every note of a piano, and derive tensions and inharmonicity.

## Why it matters

Designing a string scale (Q-COR-01) and calculating the load on the plate (Q-CAD-01) need reference scales. Makers' scales are not free; surveys of real pianos can be.

## What is already known

Technicians survey string scales to order replacement strings; the surveys are rarely published. The tension and inharmonicity formulas are classical (Q-COR-01).

## Ways to start

- Measure each speaking length (from termination to bridge) and each diameter with a micrometer
- Note the string type (plain, single or double wound) and the outside diameter of wound strings
- Free spreadsheet: tension, stress, B per note, curves

## Calculations to do

T = 4 L^2 f^2 mu; B = pi^3 E d^4 / (64 T L^2); stress sigma = 4T / (pi d^2). Compare calculated B and measured B (Q-MES-06).

## Measurements to make

Speaking lengths, diameters, frequencies; do not publish the make or serial number, only the type and size of the instrument.

## Parts concerned

- P-COR-LISSE: Plain string (Corde lisse), see [Strings and tuning](../systemes/S-COR.en.md)
- P-COR-FILEE: Wound string (Corde filée), see [Strings and tuning](../systemes/S-COR.en.md)

## Sources

- Fletcher H., Normal vibration frequencies of a stiff piano string, JASA 36, 1964
- Conklin H. A., Design and tone in the mechanoacoustic piano. Part III: Piano strings and scale design, JASA 100, 1996
- [Wikipedia, Piano wire](https://en.wikipedia.org/wiki/Piano_wire)

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-COR-09** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
