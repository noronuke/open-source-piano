<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MAR-04 · Hammer mass and striking point note by note

*[Version française](Q-MAR-04.md)*

| | |
|---|---|
| System | [Hammers and felts](../systemes/S-MAR.en.md) |
| Difficulty | ●●●○○ 3 (intermediate) |
| Status | open |
| Skills | Musical acoustics, Dynamics and vibration, Scientific computing and programming |

## The question

How should hammer masses be distributed and the striking point chosen for each note (tone, power, touchweight)?

## Why it matters

The striking point (often around 1/7 to 1/9 of the speaking length) and the hammer mass decide which harmonics are excited and what weight the finger feels.

## What is already known

Choosing the striking point to suppress the 7th or 9th harmonic is an old rule; Hall and Conklin show that the effect is subtler (contact duration, hammer-to-string mass ratio). Conklin notes that books give 1/7 to 1/9 of the speaking length, but that on modern grands this ratio is a little under 1/8 in the bass, decreases up to about A4 and then faster, and lies between 1/12 and 1/17 for the last hammer, placed for the loudest tone.

## Ways to start

- Compute for each note the ratio of hammer mass to string mass
- String-hammer simulation (model of Chaigne and Askenfelt) for several striking points
- Free curve of hammer masses note by note

## Calculations to do

Amplitude of mode n excited at position x0: proportional to sin(n pi x0 / L); zero if x0 / L = 1/n. String mass: m_c = rho x pi d^2 / 4 x L.

## Measurements to make

Hammer masses, actual striking point, spectrum of each note.

## Parts concerned

- P-MEC-MANCHE: Hammer shank (Manche de marteau), see [Action](../systemes/S-MEC.en.md)
- P-MAR-TETE: Hammer moulding (Tête de marteau (bois)), see [Hammers and felts](../systemes/S-MAR.en.md)

## Sources

- Conklin H. A., Design and tone in the mechanoacoustic piano. Part I: Piano hammers and tonal effects, JASA 99, 1996
- Chaigne A., Askenfelt A., Numerical simulations of piano strings, JASA 95, 1994
- [Askenfelt A. (ed.), Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/contents.html)
- [Conklin H. A., Piano design factors: their influence on tone and acoustical performance, in Askenfelt A. (ed.), Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/conklin/conklin.html)

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-MAR-04** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
