<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MAR-01 · Compression, fatigue and wear of hammer felt

*[Version française](Q-MAR-01.md)*

| | |
|---|---|
| System | [Hammers and felts](../systemes/S-MAR.en.md) |
| Difficulty | ●●●●○ 4 (advanced) |
| Status | open |
| Skills | Textiles and felts, Dynamics and vibration, Metrology and test protocols, Scientific computing and programming |

## The question

How can the nonlinear, hysteretic stiffness of felt and its drift with playing (packing down, grooves) be modelled and measured?

## Why it matters

Felt is the spring that makes the tone: the harder you strike, the stiffer it gets and the richer the sound in high harmonics. It packs down and wears with playing, which changes the sound.

## What is already known

The force of the felt roughly follows a power law F = K x u^p with p of about 2 to 4 (Hall, Boutillon, Giordano and Winans); Stulov added hysteresis (the felt gives back less energy than it receives). The parameters vary from one hammer to another and along the keyboard.

## Ways to start

- Free dynamic compression bench (a hammer dropped on a force sensor)
- Fit K, p and the hysteresis parameters note by note
- Follow the packing down after 100,000 strikes on an automatic striker

## Calculations to do

F = K u^p (u compression). With Stulov: F(t) = Q0 [u^p - (eps/tau) integral of u^p(s) exp((s-t)/tau) ds]. Natural scales of the impact (Hall): time m c / (2T), displacement m c V / (2T), force 2 T V / c, with m the hammer mass, c the wave speed on the string, T the tension and V the hammer velocity; for a mezzo forte blow in the middle register, about 1 ms, 1 mm and 10 N. Worked example: string of 726 N and 6.2 g/m (c = 343 m/s), V = 2 m/s, hence 2 T V / c = 8.5 N: contact forces are counted in tens of newtons.

## Measurements to make

Force and compression during impact, on new and worn hammers; depth of the grooves.

## Parts concerned

- P-MAR-FEUTRE: Hammer felt (Feutre de marteau), see [Hammers and felts](../systemes/S-MAR.en.md)
- P-MAR-SOUS-FEUTRE: Underfelt (Sous-feutre), see [Hammers and felts](../systemes/S-MAR.en.md)

## Sources

- Stulov A., Hysteretic model of the grand piano hammer felt, JASA 97, 1995
- Boutillon X., Model for piano hammers: Experimental determination and digital simulation, JASA 83, 1988
- Giordano N., Winans J. P., Piano hammers and their force compression characteristics: does a power law make sense?, JASA 107, 2000
- Conklin H. A., Design and tone in the mechanoacoustic piano. Part I: Piano hammers and tonal effects, JASA 99, 1996
- [Hall D. E., The hammer and the string, in Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/hall/hall.html)

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-MAR-01** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
