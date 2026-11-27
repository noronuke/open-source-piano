<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MEC-04 · Double repetition of the grand piano

*[Version française](Q-MEC-04.md)*

| | |
|---|---|
| System | [Action](../systemes/S-MEC.en.md) |
| Difficulty | ●●●●○ 4 (advanced) |
| Status | open |
| Skills | Dynamics and vibration, Mechanical design, Regulation and voicing, Piano playing |

## The question

How should the repetition lever and its spring be sized to repeat fast, without double strikes or loss of power, and with robust regulation?

## Why it matters

Double repetition allows a note to be replayed without letting the key rise fully: essential for fast playing and trills, but delicate to regulate (spring, drop, height).

## What is already known

The double escapement action was invented in the 19th century (Érard) and became general on the grand piano. Multibody models (Hirschkorn, McPhee, Birkett) describe the complete motion; maximum repetition rates are rarely published.

## Ways to start

- Free multibody model of the repetition with spring and contacts
- Automatic repetition bench (actuator) to measure the maximum rate for each regulation
- Low-rate repetition spring with adjustable preload

## Calculations to do

Balance of the repetition lever: moment of the spring > moment of the hammer weight referred to it; the margin is to be quantified. Maximum repetition rate estimated from the cycle time (descent + partial rise).

## Measurements to make

Maximum repetition rate, key rise needed, spring force, effect of each regulating screw.

## Parts concerned

- P-MEC-BASCULE-Q: Grand repetition wippen (Chevalet à répétition double), see [Action](../systemes/S-MEC.en.md)
- P-MEC-LEVIER-REP: Repetition lever (Levier de répétition), see [Action](../systemes/S-MEC.en.md)
- P-MEC-RESS-REP: Repetition spring (Ressort de répétition), see [Action](../systemes/S-MEC.en.md)
- P-MEC-ECH-Q: Grand jack (Échappement de queue), see [Action](../systemes/S-MEC.en.md)
- P-MEC-VIS-REP: Drop screw (Vis de chute (de répétition)), see [Action](../systemes/S-MEC.en.md)
- P-MEC-VIS-LEVREP: Repetition lever regulating screw (Vis de réglage du levier de répétition), see [Action](../systemes/S-MEC.en.md)
- P-MEC-VIS-ECHQ: Jack regulating screw (Vis de réglage de l'échappement de queue), see [Action](../systemes/S-MEC.en.md)

## Sources

- Hirschkorn M., McPhee J., Birkett S., Dynamic modeling and experimental testing of a piano action mechanism, ASME J. Computational and Nonlinear Dynamics 1, 2006
- Askenfelt A., Jansson E. V., From touch to string vibrations. I: Timing in the grand piano action, JASA 88, 1990
- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2nd ed., Vestal Press, 1993

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-MEC-04** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
