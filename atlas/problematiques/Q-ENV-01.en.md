<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-ENV-01 · Humidity and dimensions

*[Version française](Q-ENV-01.md)*

| | |
|---|---|
| System | [Environment](../systemes/S-ENV.en.md) |
| Difficulty | ●●●○○ 3 (intermediate) |
| Status | open |
| Skills | Wood science, Metrology and test protocols, Tuning |

## The question

How does humidity change the dimensions of wooden parts, the crown of the soundboard, the tuning and the tightness of bushings, and how can the design resist it?

## Why it matters

Wood changes dimension with humidity; soundboard, pinblock, bushings and keys move, and the tuning follows. It is the first cause of loss of regulation.

## What is already known

Equilibrium moisture content of wood from 7.7% at 40% relative humidity to 12% at 65%, at 21 °C (Wood Handbook, table 4-2); shrinkage coefficients tabulated (Wood Handbook, table 4-3). Pitch rises with humidity (soundboard swells and pushes the bridge up).

## Ways to start

- Follow the tuning, humidity and temperature of a piano over a year (logger)
- Simple model: humidity, crown, tension, pitch
- Tolerant design: less sensitive bushings, stabilised pinblock

## Calculations to do

Dimensional change = coefficient x change in wood moisture content. Sitka spruce: 0.25% per point tangentially and 0.14% radially (total shrinkages of 7.5% and 4.3% spread over 30 points, Wood Handbook, table 4-3); longitudinally, total shrinkage is only 0.1 to 0.2% for most species: negligible (Wood Handbook, chapter 4).

## Measurements to make

Ambient relative humidity and temperature, wood moisture content, tuning, key friction.

## Parts concerned

- P-CLA-TOUCHE: Key (Touche), see [Keyboard](../systemes/S-CLA.en.md)
- P-CLA-CHASSIS: Key frame (Châssis de clavier), see [Keyboard](../systemes/S-CLA.en.md)
- P-CLA-BARRES-GA: Front rail and back rail (Barre de guide et barre arrière), see [Keyboard](../systemes/S-CLA.en.md)
- P-CLA-GARN-MORT: Key bushing (Garniture de mortaise), see [Keyboard](../systemes/S-CLA.en.md)
- P-MEC-FOURCHE: Flange (Fourche), see [Action](../systemes/S-MEC.en.md)
- P-MEC-GARN-AXE: Centre pin bushing (Garniture d'axe), see [Action](../systemes/S-MEC.en.md)
- P-MEC-BARRE-CENT: Main action rail (Barre de centres), see [Action](../systemes/S-MEC.en.md)
- P-MEC-BARRE-MART-Q: Hammer flange rail (Barre de marteaux (queue)), see [Action](../systemes/S-MEC.en.md)
- P-COR-SOMMIER: Pinblock (wrest plank) (Sommier de chevilles), see [Strings and tuning](../systemes/S-COR.en.md)
- P-TAB-TABLE: Soundboard (Table d'harmonie), see [Soundboard, ribs and bridges](../systemes/S-TAB.en.md)
- P-CAD-BARRAGE: Back frame (back posts) (Barrage (piano droit)), see [Plate and structure](../systemes/S-CAD.en.md)
- P-MEU-SOLE: Keybed (Sole (plateau de clavier)), see [Case and pedals](../systemes/S-MEU.en.md)
- P-MES-HYGRO: Hygrometer and logger (Hygromètre et enregistreur), see [Measurement, regulation and tooling](../systemes/S-MES.en.md)
- P-ENV-REGUL: In-piano humidity control (Régulateur d'humidité intégré), see [Environment](../systemes/S-ENV.en.md)

## Sources

- [Wood Handbook: Wood as an Engineering Material, USDA Forest Products Laboratory, FPL-GTR-282, 2021](https://research.fs.usda.gov/treesearch/62200)
- [Wikipedia, Equilibrium moisture content](https://en.wikipedia.org/wiki/Equilibrium_moisture_content)

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-ENV-01** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
