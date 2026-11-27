<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MES-01 · Static and dynamic touchweight bench

*[Version française](Q-MES-01.md)*

| | |
|---|---|
| System | [Measurement, regulation and tooling](../systemes/S-MES.en.md) |
| Difficulty | ●●○○○ 2 (approachable) |
| Status | open |
| Skills | Electronics and sensors, Metrology and test protocols, Scientific computing and programming, Mechanical design |

## The question

Build a free bench that measures downweight, upweight, friction and inertia of the keys, reproducible from one workshop to another.

## Why it matters

Without a shared touchweight bench, actions cannot be compared and a modification cannot be validated. It is the project's first tool.

## What is already known

Manual method with calibrated weights (Stanwood); a few motorised benches exist in industry and research.

## Ways to start

- Bench with a load cell and a motorised screw, microcontroller and free software
- Measure the complete force-travel curve, not only the static weights
- Comparison protocol between workshops

## Calculations to do

Calibration of the load cell and uncertainty: technicians aim for note-to-note differences within plus or minus 2 g (Igrec), and a pianist can feel a 0.5 g difference in hammer mass (Stanwood); the bench must therefore measure much better than a gram, for example to within 0.5 g (target proposed by the project).

## Measurements to make

Force-travel curves of keys and of complete notes.

## Parts concerned

- P-MES-POIDS: Key weights (Jeu de poids de touche), see [Measurement, regulation and tooling](../systemes/S-MES.en.md)
- P-MES-BANC-MEC: Action model (one-note jig) (Gabarit de mécanique (banc d'une note)), see [Measurement, regulation and tooling](../systemes/S-MES.en.md)

## Sources

- [Stanwood D., Down Weight versus Equation Piano Key Balancing: Shifting the Paradigm, 2014 (refers to the Equation of Balance published in the Piano Technicians Journal, February 2000)](http://www.stanwoodpiano.com/june2014.pdf)
- Askenfelt A., Jansson E. V., From touch to string vibrations. II: The motion of the key and hammer, JASA 90, 1991
- [Igrec M., Pianos Inside Out, 2013, chapter 9 "Touch, Geometry, and Playability" (sample pages published by the author)](https://www.pianosinsideout.com/action.pdf)

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-MES-01** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
