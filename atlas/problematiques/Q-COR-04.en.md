<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-COR-04 · Tuning stability

*[Version française](Q-COR-04.md)*

| | |
|---|---|
| System | [Strings and tuning](../systemes/S-COR.en.md) |
| Difficulty | ●●●●○ 4 (advanced) |
| Status | open |
| Skills | Tuning, Tribology, Wood science, Metrology and test protocols |

## The question

Where do tuning drifts come from (friction at the bearing points, creep, pin, soundboard, climate) and how can they be reduced at the design stage?

## Why it matters

Tuning stability is what the tuner and the owner judge first. It depends on the whole chain: pin, friction at the bearing points, soundboard, plate, climate.

## What is already known

The causes are known qualitatively (friction at the pressure bar and agraffes, rotation and bending of the pin, creep of the wood, humidity), but are rarely quantified publicly. Technicians "set" the pin and equalise tension between segments.

## Ways to start

- Note-by-note follow-up of the tuning over several weeks with a logger and a hygrometer
- Measure the friction of the string at the bearing points (reduction by polishing, graphite)
- Model of tension in segments separated by friction

## Calculations to do

Frequency change for a tension change: df / f = dT / (2T). One cent = 0.058% in frequency, i.e. 0.12% in tension, about 0.9 N out of 750 N.

## Measurements to make

Tuning deviation over time (cents), humidity and temperature, tension per segment (vibration method on the non-speaking lengths).

## Parts concerned

- P-COR-LISSE: Plain string (Corde lisse), see [Strings and tuning](../systemes/S-COR.en.md)
- P-COR-CHEVILLE: Tuning pin (Cheville d'accord), see [Strings and tuning](../systemes/S-COR.en.md)
- P-COR-AGRAFE: Agraffe (Agrafe), see [Strings and tuning](../systemes/S-COR.en.md)
- P-COR-BARRE-PRESS: Pressure bar (capo d'astro) (Barre de pression (capodastre)), see [Strings and tuning](../systemes/S-COR.en.md)
- P-COR-POINTE-CHE: Bridge pin (Pointe de chevalet), see [Strings and tuning](../systemes/S-COR.en.md)
- P-MES-CLE: Tuning lever (hammer) (Clé d'accord), see [Measurement, regulation and tooling](../systemes/S-MES.en.md)

## Sources

- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2nd ed., Vestal Press, 1993
- Giordano N., Physics of the Piano, Oxford University Press, 2010

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-COR-04** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
