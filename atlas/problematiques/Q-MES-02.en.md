<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MES-02 · Motion sensors for the action

*[Version française](Q-MES-02.md)*

| | |
|---|---|
| System | [Measurement, regulation and tooling](../systemes/S-MES.en.md) |
| Difficulty | ●●●○○ 3 (intermediate) |
| Status | open |
| Skills | Electronics and sensors, Scientific computing and programming, Metrology and test protocols |

## The question

Measure continuously the position of the key and of the hammer (velocity at impact, moment of let-off) with inexpensive equipment.

## Why it matters

Seeing what the action does during playing (hammer velocity, moment of let-off) makes it possible to regulate and compare objectively.

## What is already known

Askenfelt and Jansson instrumented an action; reproducing systems use optical sensors under the keys and hammers.

## Ways to start

- Inexpensive reflective optical sensors under key and hammer
- Fast acquisition and free software: to follow the hammer to within 0.1 mm at 5 m/s, one sample every 20 microseconds is needed, i.e. 50 kHz (see the calculation)
- High-speed video with a phone as a complement

## Calculations to do

Hammer velocity: derivative of position; time resolution needed for 5 m/s and 0.1 mm: 20 microseconds.

## Measurements to make

Key and hammer position over time.

## Parts concerned

- P-MES-BANC-MEC: Action model (one-note jig) (Gabarit de mécanique (banc d'une note)), see [Measurement, regulation and tooling](../systemes/S-MES.en.md)
- P-MES-CAPTEURS: Sensors (Capteurs), see [Measurement, regulation and tooling](../systemes/S-MES.en.md)

## Sources

- Askenfelt A., Jansson E. V., From touch to string vibrations. I: Timing in the grand piano action, JASA 88, 1990
- Askenfelt A., Jansson E. V., From touch to string vibrations. II: The motion of the key and hammer, JASA 90, 1991

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-MES-02** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
