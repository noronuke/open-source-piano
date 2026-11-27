<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MEC-11 · Free multibody model of one note

*[Version française](Q-MEC-11.md)*

| | |
|---|---|
| System | [Action](../systemes/S-MEC.en.md) |
| Difficulty | ●●●●○ 4 (advanced) |
| Status | open |
| Skills | Dynamics and vibration, Scientific computing and programming, Mechanical design |

## The question

Write a free, documented dynamic model of a complete note (key, action, hammer, string) that reproduces the measurements and can test an idea before it is built.

## Why it matters

Building a prototype takes weeks; a validated model can test a hundred in a day. Published models are described in papers, rarely provided as free code.

## What is already known

Hirschkorn, McPhee and Birkett published a complete multibody model of a grand action validated by measurements; Chabassier, Chaigne and Joly simulate string, soundboard and radiation. We have not found a complete free model of the action, code included (search of 27/11/2026): please point one out in the discussions.

## Ways to start

- Start with the key and the hammer in free flight (two bodies), then add the let-off
- Python with simple numerical integration, penalty contacts
- Validate against the measurements of the Q-MES-02 bench

## Calculations to do

Lagrange equations for each rigid body, contacts modelled as nonlinear damped springs, regularised Coulomb friction at the pivots.

## Measurements to make

Key and hammer trajectories, forces at the finger (Q-MES-01, Q-MES-02).

## Parts concerned

- P-MEC-BASCULE-Q: Grand repetition wippen (Chevalet à répétition double), see [Action](../systemes/S-MEC.en.md)
- P-MAR-FEUTRE: Hammer felt (Feutre de marteau), see [Hammers and felts](../systemes/S-MAR.en.md)
- P-MES-BANC-MEC: Action model (one-note jig) (Gabarit de mécanique (banc d'une note)), see [Measurement, regulation and tooling](../systemes/S-MES.en.md)
- P-MES-CAPTEURS: Sensors (Capteurs), see [Measurement, regulation and tooling](../systemes/S-MES.en.md)

## Sources

- Hirschkorn M., McPhee J., Birkett S., Dynamic modeling and experimental testing of a piano action mechanism, ASME J. Computational and Nonlinear Dynamics 1, 2006
- Askenfelt A., Jansson E. V., From touch to string vibrations. I: Timing in the grand piano action, JASA 88, 1990
- Askenfelt A., Jansson E. V., From touch to string vibrations. II: The motion of the key and hammer, JASA 90, 1991

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-MEC-11** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
