<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-TAB-04 · Impedance at the bridge: power versus sustain

*[Version française](Q-TAB-04.md)*

| | |
|---|---|
| System | [Soundboard, ribs and bridges](../systemes/S-TAB.en.md) |
| Difficulty | ●●●●○ 4 (advanced) |
| Status | open |
| Skills | Musical acoustics, Dynamics and vibration, Metrology and test protocols |

## The question

How should the mobility of the soundboard at the bridge be set to balance power (fast energy transfer) and sustain (slow transfer)?

## Why it matters

A soundboard that is very mobile at the bridge takes the energy of the strings quickly: powerful but short sound. A stiff soundboard gives long but weak sound. Finding the right compromise note by note is the heart of the design.

## What is already known

Giordano measured the impedance of a soundboard; Conklin and Chaigne et al. relate impedance, decay and power. On an upright piano, Wogram measures at the bridge an input impedance of about 1,000 kg/s near 100 Hz, falling to about 10 kg/s near 10 kHz, by about 6 dB per octave above 1 kHz.

## Ways to start

- Measure the mobility at the bridge along the keyboard (Q-MES-03)
- Relate mobility and decay times measured note by note
- Locally modify the stiffness and mass of the bridge

## Calculations to do

Compare the impedance of the string Z_c = sqrt(T mu) with that of the soundboard at the bridge Z_t. Worked example: A 440 Hz string of 726 N and 6.2 g/m, Z_c = 2.1 kg/s; with Z_t = 1,000 kg/s (Wogram, near 100 Hz), the share of energy transmitted at each round trip, 4 Z_c Z_t / (Z_c + Z_t)^2, is about 4 Z_c / Z_t = 0.8% (for a real Z_t). The smaller this ratio, the longer the sound lasts and the less powerful it is.

## Measurements to make

Mobility at the bridge (impact hammer and accelerometer), decay of the notes.

## Parts concerned

- P-COR-POINTE-CHE: Bridge pin (Pointe de chevalet), see [Strings and tuning](../systemes/S-COR.en.md)
- P-TAB-CHEV-AIG: Long (treble) bridge (Chevalet principal (aigus et médium)), see [Soundboard, ribs and bridges](../systemes/S-TAB.en.md)
- P-TAB-CHEV-BAS: Bass bridge (Chevalet des basses), see [Soundboard, ribs and bridges](../systemes/S-TAB.en.md)
- P-TAB-CONSOLE: Bass bridge cantilever (apron) (Console de chevalet des basses), see [Soundboard, ribs and bridges](../systemes/S-TAB.en.md)
- P-TAB-COIFFE: Bridge cap (Coiffe de chevalet), see [Soundboard, ribs and bridges](../systemes/S-TAB.en.md)

## Sources

- Giordano N., Mechanical impedance of a piano soundboard, JASA 103, 1998
- Conklin H. A., Design and tone in the mechanoacoustic piano. Part II: Piano structure, JASA 100, 1996
- Chaigne A., Cotté B., Viggiano R., Dynamical properties of piano soundboards, JASA 133, 2013
- Giordano N., Physics of the Piano, Oxford University Press, 2010
- [Wogram K., The strings and the soundboard, in Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/wogram/index.html)

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-TAB-04** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
