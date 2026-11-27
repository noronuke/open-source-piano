<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-TAB-05 · Acoustic radiation of the soundboard

*[Version française](Q-TAB-05.md)*

| | |
|---|---|
| System | [Soundboard, ribs and bridges](../systemes/S-TAB.en.md) |
| Difficulty | ●●●●● 5 (research) |
| Status | open |
| Skills | Musical acoustics, Finite element analysis, Scientific computing and programming |

## The question

How do the size, boundary conditions and structure of the soundboard determine the power and directivity of the sound, especially in the bass?

## Why it matters

The sound we hear comes from the radiation of the soundboard. Understanding how its size and structure radiate makes it possible to design smaller pianos that sound good in the bass.

## What is already known

Suzuki measured the radiation of a soundboard; Berthaut and Ege study the modal and diffuse regimes; Chabassier et al. simulate the whole piano up to the radiated sound. Below the coincidence frequency, the soundboard radiates inefficiently.

## Ways to start

- Radiation calculation (finite elements + boundary elements) from the Q-TAB-01 model
- Near-field and far-field measurements
- Role of the case and lid (Q-MEU-03)

## Calculations to do

Coincidence frequency of a plate: fc = (c^2 / 2 pi) sqrt(rho h / D), D = E h^3 / (12 (1 - nu^2)). Worked example for 8 mm Sitka spruce (Wood Handbook: E_L = 11.9 GPa, E_R = 0.93 GPa, rho = 450 kg/m3; c = 343 m/s): fc = 1.6 kHz along the grain and 5.6 kHz across it for the bare plate; the ribs, which stiffen the soundboard across the grain, lower this second value.

## Measurements to make

Acoustic power per note, directivity, in an anechoic room or by intensimetry.

## Parts concerned

- P-TAB-TABLE: Soundboard (Table d'harmonie), see [Soundboard, ribs and bridges](../systemes/S-TAB.en.md)
- P-TAB-FILET: Soundboard liner (inner rim) (Filet (contour) de table), see [Soundboard, ribs and bridges](../systemes/S-TAB.en.md)
- P-CAD-CEINTURE: Rim (Ceinture (piano à queue)), see [Plate and structure](../systemes/S-CAD.en.md)
- P-MAT-FINITIONS: Finishes (Vernis et finitions), see [Materials and processes](../systemes/S-MAT.en.md)

## Sources

- Suzuki H., Vibration and sound radiation of a piano soundboard, JASA 80, 1986
- Ege K., Boutillon X., Rébillat M., Vibroacoustics of the piano soundboard: (non)linearity and modal properties in the low- and mid-frequency ranges, JSV 332, 2013
- Chabassier J., Chaigne A., Joly P., Modeling and simulation of a grand piano, JASA 134, 2013
- Berthaut J., Ichchou M. N., Jézéquel L., Piano soundboard: structural behavior, numerical and experimental study in the modal range, Applied Acoustics 64, 2003
- [Wood Handbook: Wood as an Engineering Material, USDA Forest Products Laboratory, FPL-GTR-282, 2021](https://research.fs.usda.gov/treesearch/62200)

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-TAB-05** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
