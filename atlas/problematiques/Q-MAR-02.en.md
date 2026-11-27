<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MAR-02 · Hardness and voicing

*[Version française](Q-MAR-02.md)*

| | |
|---|---|
| System | [Hammers and felts](../systemes/S-MAR.en.md) |
| Difficulty | ●●●●○ 4 (advanced) |
| Status | open |
| Skills | Textiles and felts, Musical acoustics, Regulation and voicing, Metrology and test protocols |

## The question

What do needling and hardeners really do to the felt, and can tone be predicted from hardness measurements?

## Why it matters

Voicing (needling, hardening, filing) is the last step that gives the piano its voice. It remains a craft that is little measured.

## What is already known

Conklin describes the effect of the felt on tone; technicians needle to soften and use hardeners (resin solutions). Few published measurements link measured hardness and spectrum.

## Ways to start

- Durometer adapted to hammer felt and a repeatable protocol
- Measure the spectrum of the note before and after needling, at controlled hammer velocity
- Model: does needling lower p or K (Q-MAR-01)?

## Calculations to do

Link between contact time and spectrum: a contact of duration T filters out frequencies above about 1 / T; T = pi sqrt(m / k) for an equivalent linear contact.

## Measurements to make

Hardness, spectrum at fixed velocities (striker), before and after each voicing gesture.

## Parts concerned

- P-MAR-FEUTRE: Hammer felt (Feutre de marteau), see [Hammers and felts](../systemes/S-MAR.en.md)
- P-MEU-UNACORDA: Keyboard shift (una corda) (Déplacement du clavier (pédale douce de queue)), see [Case and pedals](../systemes/S-MEU.en.md)
- P-MES-AIGUILLES: Voicing needles (Aiguilles à harmoniser), see [Measurement, regulation and tooling](../systemes/S-MES.en.md)

## Sources

- Conklin H. A., Design and tone in the mechanoacoustic piano. Part I: Piano hammers and tonal effects, JASA 99, 1996
- Giordano N., Physics of the Piano, Oxford University Press, 2010
- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2nd ed., Vestal Press, 1993

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-MAR-02** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
