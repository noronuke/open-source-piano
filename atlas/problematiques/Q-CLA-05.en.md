<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-CLA-05 · Keyboards with narrower keys

*[Version française](Q-CLA-05.md)*

| | |
|---|---|
| System | [Keyboard](../systemes/S-CLA.en.md) |
| Difficulty | ●●○○○ 2 (approachable) |
| Status | open |
| Skills | Mechanical design, Parametric CAD, Piano playing |

## The question

Can a keyboard with narrower keys for small hands be offered with the same action, and what has to change?

## Why it matters

Many pianists have hands too small for some works on a standard keyboard. Narrow-key keyboards exist but remain rare and expensive.

## What is already known

Reduced keyboards are made by a few craftsmen and championed by pianists' associations. The octave of a modern keyboard measures 164 to 165 mm; the so-called 7/8 size, developed in the 1970s, brings it down to 140 mm, the 15/16 size to 152 mm, and there is also a 130 mm size (Wikipedia, Musical keyboard).

## Ways to start

- Make the key width a parameter of the CAD model
- List what changes: keys, key frame, action (note pitch), dampers, or only the keys with a standard action
- Interchangeable keyboard on the same piano

## Calculations to do

White key pitch: octave width / 7, i.e. 165 / 7 = 23.6 mm on a standard keyboard and 140 / 7 = 20 mm in the 7/8 size; check the geometry of cranked keys if the action keeps its original pitch.

## Measurements to make

Octave width, hand spans of volunteer pianists, playing tests.

## Parts concerned

- P-CLA-TOUCHE: Key (Touche), see [Keyboard](../systemes/S-CLA.en.md)
- P-CLA-CHASSIS: Key frame (Châssis de clavier), see [Keyboard](../systemes/S-CLA.en.md)

## Sources

- [PASK, Pianists for Alternatively Sized Keyboards (pianists' association)](https://paskpiano.org/)
- [Wikipedia, Musical keyboard](https://en.wikipedia.org/wiki/Musical_keyboard)

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-CLA-05** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
