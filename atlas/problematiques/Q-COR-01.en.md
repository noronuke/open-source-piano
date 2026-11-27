<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-COR-01 · String scale and inharmonicity

*[Version française](Q-COR-01.md)*

| | |
|---|---|
| System | [Strings and tuning](../systemes/S-COR.en.md) |
| Difficulty | ●●●○○ 3 (intermediate) |
| Status | open |
| Skills | Musical acoustics, Scientific computing and programming, Tuning, Strength of materials |

## The question

How should the lengths, diameters and tensions of all the strings be chosen to limit inharmonicity, even out tension and go without a break from plain to wound strings?

## Why it matters

The string scale is the backbone of the piano: it sets the load on the plate, the inharmonicity (hence tuning and tone) and the quality of the transition between wound and plain strings, the weak point of many pianos.

## What is already known

String stiffness makes the partials sharper than exact harmonics (Fletcher 1964). Conklin (part III) describes string scale design; technicians use scale calculation software, often not free.

## Ways to start

- Free string scale calculator: length, diameter, tension, stress, B per note, with curves
- Explicit criteria: even tension, stress as a fraction of the wire's breaking strength (range to be justified; the worked A 440 Hz example is at 32 to 35%), progressive B
- Study of the wound-plain transition: separate bridge, lengths, B on both sides

## Calculations to do

Frequency: f1 = (1 / 2L) sqrt(T / mu), mu = rho pi d^2 / 4. Inharmonicity: fn = n f1 sqrt(1 + B n^2), B = pi^3 E d^4 / (64 T L^2). Stress: sigma = 4T / (pi d^2). Worked example for an A 440 Hz, with indicative dimensions: L = 0.39 m, d = 1 mm and rho = 7850 kg/m3 (ASTM A228 standard) give mu = 6.2 g/m, T = 4 L^2 f^2 mu = 726 N and sigma = 924 MPa, i.e. 32 to 35% of the breaking stress of a wire of 2,620 to 2,930 MPa (Wikipedia, Piano wire); with E = 207 GPa, B = 9 x 10^-4.

## Measurements to make

Speaking lengths, diameters and frequencies of a reference piano; B measured by spectral analysis of each note.

## Parts concerned

- P-COR-LISSE: Plain string (Corde lisse), see [Strings and tuning](../systemes/S-COR.en.md)
- P-COR-FILEE: Wound string (Corde filée), see [Strings and tuning](../systemes/S-COR.en.md)
- P-TAB-CHEV-BAS: Bass bridge (Chevalet des basses), see [Soundboard, ribs and bridges](../systemes/S-TAB.en.md)

## Sources

- Fletcher H., Normal vibration frequencies of a stiff piano string, JASA 36, 1964
- Fletcher H., Blackham E. D., Stratton R., Quality of piano tones, JASA 34, 1962
- Conklin H. A., Design and tone in the mechanoacoustic piano. Part III: Piano strings and scale design, JASA 100, 1996
- [Wikipedia, Inharmonicity](https://en.wikipedia.org/wiki/Inharmonicity)
- [Wikipedia, Piano wire](https://en.wikipedia.org/wiki/Piano_wire)

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-COR-01** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
