<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MEC-03 · Let-off: geometry, release and feel

*[Version française](Q-MEC-03.md)*

| | |
|---|---|
| System | [Action](../systemes/S-MEC.en.md) |
| Difficulty | ●●●○○ 3 (intermediate) |
| Status | open |
| Skills | Mechanical design, Dynamics and vibration, Regulation and voicing |

## The question

How should the jack tip, the butt or knuckle and the let-off button be designed for a clean, even let-off that is little affected by wear?

## Why it matters

Let-off frees the hammer just before the string: set too early, control of pianissimo is lost; too late, the hammer blocks against the string. It also gives the small resistance felt at the bottom of the key.

## What is already known

Askenfelt and Jansson measured the timing (let-off, free flight, contact); the let-off distance is set a few millimetres from the string. The models of Hirschkorn and colleagues reproduce the force at the finger as the jack lets off.

## Ways to start

- Parametric geometry of the jack tip and of the butt or knuckle, with friction at the contact
- Alternative knuckle coverings (Q-MAT-06) and their effect on feel
- Study of the let-off scatter over 88 notes with sensors (Q-MES-02)

## Calculations to do

Let-off condition: the rotation of the jack by the let-off button must clear the jack tip before the hammer has covered its remaining travel. Free flight of the hammer: t = d / v, with d of the order of 2 mm and v from 1 to 5 m/s, i.e. 0.4 to 2 ms.

## Measurements to make

Let-off distance, force at the finger during the stroke, moment of let-off relative to string contact (optical sensors).

## Parts concerned

- P-MEC-ECH-D: Upright jack (Échappement de droit), see [Action](../systemes/S-MEC.en.md)
- P-MEC-NOIX-D: Upright hammer butt (Noix de droit), see [Action](../systemes/S-MEC.en.md)
- P-MEC-POUPEE-D: Upright let-off button (Poupée d'échappement de droit), see [Action](../systemes/S-MEC.en.md)
- P-MEC-ECH-Q: Grand jack (Échappement de queue), see [Action](../systemes/S-MEC.en.md)
- P-MEC-ROULEAU: Knuckle (Rouleau), see [Action](../systemes/S-MEC.en.md)
- P-MEC-POUPEE-Q: Grand let-off button (Poupée d'échappement de queue), see [Action](../systemes/S-MEC.en.md)
- P-MEC-VIS-ECHQ: Jack regulating screw (Vis de réglage de l'échappement de queue), see [Action](../systemes/S-MEC.en.md)
- P-MEC-BARRE-POUPEES: Let-off rail (Barre de poupées), see [Action](../systemes/S-MEC.en.md)

## Sources

- Askenfelt A., Jansson E. V., From touch to string vibrations. I: Timing in the grand piano action, JASA 88, 1990
- Hirschkorn M., McPhee J., Birkett S., Dynamic modeling and experimental testing of a piano action mechanism, ASME J. Computational and Nonlinear Dynamics 1, 2006
- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2nd ed., Vestal Press, 1993

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-MEC-03** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
