<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MEC-02 · Action geometry and leverage

*[Version française](Q-MEC-02.md)*

| | |
|---|---|
| System | [Action](../systemes/S-MEC.en.md) |
| Difficulty | ●●●○○ 3 (intermediate) |
| Status | in progress |
| Skills | Mechanical design, Parametric CAD, Scientific computing and programming, Regulation and voicing |

## The question

How should lever lengths and contact points be chosen to obtain the right key-to-hammer ratio, an even force over the whole stroke and easy regulation?

## Why it matters

The leverage decides hammer velocity for a given key velocity, hence power, perceived weight and control. It varies during the stroke, and the position of the capstan or of the butt changes everything.

## What is already known

On a grand, the rest distance between hammer and string is set at about 45 to 47 mm (Askenfelt and Jansson); Igrec gives it as standardised between 45 and 48 mm, for a key dip of 9.5 to 11 mm. The hammer thus travels about five times the key travel in the same time, and moves about five times faster than the key (Askenfelt and Jansson). Pfeiffer analysed the key-wippen relationship; Stanwood links leverage, strike weight and key balance through his equation of balance. The Waterloo multibody models (Hirschkorn, McPhee, Birkett) reproduce the complete kinematics. A parametric model of one upright note exists in the project; it will be published when its dimensions rest on free measurements (see mecanique/).

## Ways to start

- Parametric geometric model of the key-wippen-butt-hammer chain (CadQuery or FreeCAD)
- Curve of the instantaneous ratio over the whole stroke, and sensitivity to each dimension
- Optimise the contact points for a constant ratio and minimum rolling friction at the capstan

## Calculations to do

Overall ratio R = (hammer travel) / (key dip): from 45 / 11 = 4.1 to 48 / 9.5 = 5.1 with the ranges above. Instantaneous ratio = product of the ratios of each lever (output arm / input arm); hammer velocity = R x key velocity. Igrec measures leverage as the hammer rise for 6 mm of key travel and rates it from 5:1 (low) to 7:1 (high).

## Measurements to make

Hammer position versus key travel (optical sensor or video), positions of the contacts on an existing action.

## Parts concerned

- P-CLA-PILOTE: Capstan (Pilote (vis de réglage)), see [Keyboard](../systemes/S-CLA.en.md)
- P-MEC-BASCULE-D: Upright wippen (Chevalet (bascule) de droit), see [Action](../systemes/S-MEC.en.md)
- P-MEC-TALON: Wippen heel (cushion) (Talon du chevalet), see [Action](../systemes/S-MEC.en.md)
- P-MEC-BASCULE-Q: Grand repetition wippen (Chevalet à répétition double), see [Action](../systemes/S-MEC.en.md)
- P-MEC-TIGE-PILOTE: Sticker (Tige de pilote (anciens droits)), see [Action](../systemes/S-MEC.en.md)

## Sources

- Pfeiffer W., The Piano Key and Whippen: an analysis of their relationships in direct-blow actions, 1965 (English translation)
- Hirschkorn M., McPhee J., Birkett S., Dynamic modeling and experimental testing of a piano action mechanism, ASME J. Computational and Nonlinear Dynamics 1, 2006
- [Stanwood D., Down Weight versus Equation Piano Key Balancing: Shifting the Paradigm, 2014 (refers to the Equation of Balance published in the Piano Technicians Journal, February 2000)](http://www.stanwoodpiano.com/june2014.pdf)
- [Askenfelt A., Jansson E. V., From touch to string vibrations, in Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/askenflt/askenflt.html)
- [Igrec M., Pianos Inside Out, 2013, chapter 9 "Touch, Geometry, and Playability" (sample pages published by the author)](https://www.pianosinsideout.com/action.pdf)

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-MEC-02** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
