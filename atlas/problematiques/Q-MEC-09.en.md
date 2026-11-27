<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MEC-09 · Springs: sizing, scatter and fatigue

*[Version française](Q-MEC-09.md)*

| | |
|---|---|
| System | [Action](../systemes/S-MEC.en.md) |
| Difficulty | ●●○○○ 2 (approachable) |
| Status | open |
| Skills | Strength of materials, Mechanical design, Metallurgy and foundry |

## The question

How should the action springs be specified and made so that they are even from one note to the next and do not fatigue?

## Why it matters

Each note has several springs (jack, butt, damper, repetition). Their scatter is felt in the touch and their fatigue puts the action out of regulation.

## What is already known

Springs made of spring steel wire, often bent by hand; the force is set by bending. The laws of torsion and bending springs are classical.

## Ways to start

- Specify each spring by its rate and preload rather than by its shape
- Reproducible bending jig
- Fatigue tests to one million cycles

## Calculations to do

Torsion spring: k = E d^4 / (64 D n) (N.m per radian, d wire diameter, D coil diameter, n number of turns). Stress: sigma = 32 M / (pi d^3), to be compared with the endurance limit of the wire.

## Measurements to make

Rate and preload of each spring, loss of force after cycling.

## Parts concerned

- P-MEC-RESS-ECH: Jack spring (Ressort d'échappement), see [Action](../systemes/S-MEC.en.md)
- P-MEC-RESS-NOIX: Butt spring (Ressort de rappel de marteau), see [Action](../systemes/S-MEC.en.md)
- P-MEC-RESS-ETF: Damper spring (Ressort d'étouffoir), see [Action](../systemes/S-MEC.en.md)
- P-MEC-RESS-REP: Repetition spring (Ressort de répétition), see [Action](../systemes/S-MEC.en.md)
- P-MEC-RESS-AIDE: Wippen assist spring (Ressort d'aide du chevalet), see [Action](../systemes/S-MEC.en.md)
- P-MEU-RESS-PED: Pedal springs (Ressorts de pédale), see [Case and pedals](../systemes/S-MEU.en.md)

## Sources

- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2nd ed., Vestal Press, 1993

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-MEC-09** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
