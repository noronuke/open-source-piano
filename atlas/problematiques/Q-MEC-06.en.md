<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MEC-06 · Dampers: damping fast and silently

*[Version française](Q-MEC-06.md)*

| | |
|---|---|
| System | [Action](../systemes/S-MEC.en.md) |
| Difficulty | ●●●○○ 3 (intermediate) |
| Status | open |
| Skills | Musical acoustics, Dynamics and vibration, Textiles and felts, Regulation and voicing |

## The question

Which felt, geometry and pressing force damp a string faster than the ear can hear it linger, without contact noise or excessive load on the pedal?

## Why it matters

A slow or incomplete damper lets notes linger; too strong, it makes the pedal heavy and noisy.

## What is already known

Damper felts are made of wool, wedge-shaped in the middle and flat in the treble; the highest notes have no damper. Lehtonen and colleagues analysed the effect of the sustain pedal (sympathetic resonance).

## Ways to start

- Measure the 40 dB decay time after release depending on felt and force
- Model of the damper as a viscous damper applied to the string
- Synthetic or blended felts

## Calculations to do

Exponential decay: amplitude A(t) = A0 x exp(-t / tau); time for 60 dB: T60 = ln(1000) x tau = 6.9 tau; for 40 dB, 4.6 tau. Measured reference: in staccato, the damper falls back about 80 ms after hammer contact and stops the string after a few bounces (Askenfelt and Jansson); the damping time to aim for is not published and has to be set by measurement and listening.

## Measurements to make

String signal (microphone or sensor) before and after the damper falls, pressing force, contact noise.

## Parts concerned

- P-MEC-CUILLER: Damper spoon (Cuillère), see [Action](../systemes/S-MEC.en.md)
- P-MEC-LEVIER-ETF: Upright damper lever (Levier d'étouffoir de droit), see [Action](../systemes/S-MEC.en.md)
- P-MEC-FIL-ETF-D: Upright damper wire (Fil d'étouffoir de droit), see [Action](../systemes/S-MEC.en.md)
- P-MEC-TETE-ETF: Damper head (block) (Tête d'étouffoir), see [Action](../systemes/S-MEC.en.md)
- P-MEC-FEUTRE-ETF: Damper felt (Feutre d'étouffoir), see [Action](../systemes/S-MEC.en.md)
- P-MEC-RESS-ETF: Damper spring (Ressort d'étouffoir), see [Action](../systemes/S-MEC.en.md)
- P-MEC-ETF-Q: Grand damper underlever (Levier d'étouffoir de queue), see [Action](../systemes/S-MEC.en.md)
- P-MEC-FIL-ETF: Grand damper wire and guide rail (Fil et guide d'étouffoir de queue), see [Action](../systemes/S-MEC.en.md)
- P-MEC-PLOMB-ETF: Damper underlever lead (Plomb de levier d'étouffoir (queue)), see [Action](../systemes/S-MEC.en.md)

## Sources

- Lehtonen H.-M., Penttinen H., Rauhala J., Välimäki V., Analysis and modeling of piano sustain-pedal effects, JASA 122, 2007
- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2nd ed., Vestal Press, 1993
- [Askenfelt A., Jansson E. V., From touch to string vibrations, in Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/askenflt/askenflt.html)

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-MEC-06** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
