<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MES-03 · Measuring the soundboard: mobility at the bridge and modes

*[Version française](Q-MES-03.md)*

| | |
|---|---|
| System | [Measurement, regulation and tooling](../systemes/S-MES.en.md) |
| Difficulty | ●●●○○ 3 (intermediate) |
| Status | open |
| Skills | Metrology and test protocols, Musical acoustics, Electronics and sensors, Scientific computing and programming |

## The question

Measure the mobility at the bridge and the natural modes of a soundboard with accessible means (impact hammer, accelerometer, microphone).

## Why it matters

Measuring the soundboard validates the calculations (Q-TAB-01, Q-TAB-04) and allows real soundboards to be compared.

## What is already known

Classical experimental modal analysis (impact hammer and accelerometer); Ege et al. developed high-resolution methods suited to soundboards.

## Ways to start

- Low-cost measurement kit: instrumented impact hammer, MEMS accelerometer, sound card
- Free software for mobility calculation and modal extraction
- Measurement campaign on several pianos

## Calculations to do

Mobility Y(f) = velocity / force; extraction of the modes by peak fitting.

## Measurements to make

Mobility at the bridge at several points, modes of the soundboard.

## Parts concerned

- P-MES-CAPTEURS: Sensors (Capteurs), see [Measurement, regulation and tooling](../systemes/S-MES.en.md)

## Sources

- Ege K., Boutillon X., Rébillat M., Vibroacoustics of the piano soundboard: (non)linearity and modal properties in the low- and mid-frequency ranges, JSV 332, 2013
- Giordano N., Mechanical impedance of a piano soundboard, JASA 103, 1998
- Berthaut J., Ichchou M. N., Jézéquel L., Piano soundboard: structural behavior, numerical and experimental study in the modal range, Applied Acoustics 64, 2003

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-MES-03** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
