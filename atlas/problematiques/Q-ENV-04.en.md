<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-ENV-04 · Follow a piano for a year

*[Version française](Q-ENV-04.md)*

| | |
|---|---|
| System | [Environment](../systemes/S-ENV.en.md) |
| Difficulty | ●○○○○ 1 (entry) |
| Status | open |
| Skills | Metrology and test protocols, Tuning, Electronics and sensors |

## The question

Record the humidity, temperature and tuning of a real piano for a year to relate climate figures to tuning drift.

## Why it matters

Everyone knows humidity puts a piano out of tune; almost nobody publishes follow-up data. A year of measurements on a few pianos would give solid figures to all the climate problems.

## What is already known

Humidity and temperature loggers are cheap; an electronic tuner or software (Q-MES-06) measures the tuning deviation. The general humidity-wood relationships are in the Wood Handbook.

## Ways to start

- One logger inside the piano and another in the room
- Weekly measurement of the tuning of a few reference notes, without retuning
- Publication of the series in a common format

## Calculations to do

Correlation between tuning deviation (cents) and mean relative humidity over the previous days; search for the delay (inertia of the wood).

## Measurements to make

Relative humidity and temperature every hour, weekly tuning deviation of chosen notes.

## Parts concerned

- P-MES-HYGRO: Hygrometer and logger (Hygromètre et enregistreur), see [Measurement, regulation and tooling](../systemes/S-MES.en.md)
- P-ENV-REGUL: In-piano humidity control (Régulateur d'humidité intégré), see [Environment](../systemes/S-ENV.en.md)

## Sources

- [Wood Handbook: Wood as an Engineering Material, USDA Forest Products Laboratory, FPL-GTR-282, 2021](https://research.fs.usda.gov/treesearch/62200)
- [Wikipedia, Equilibrium moisture content](https://en.wikipedia.org/wiki/Equilibrium_moisture_content)

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-ENV-04** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
