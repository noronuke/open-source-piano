<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-TAB-02 · Crown and string load on the bridge

*[Version française](Q-TAB-02.md)*

| | |
|---|---|
| System | [Soundboard, ribs and bridges](../systemes/S-TAB.en.md) |
| Difficulty | ●●●●○ 4 (advanced) |
| Status | open |
| Skills | Strength of materials, Wood science, Finite element analysis |

## The question

What crown and what load should the soundboard be given so that it withstands the downbearing of the strings for decades without losing its response?

## Why it matters

The crown lets the soundboard carry the downbearing of the strings on the bridge and contributes to its stiffness. It decreases over the years, and the quality of the sound with it.

## What is already known

Mamou-Mani et al. simulated the effect of the load on the modes; Conklin discusses crown and load. The crown is obtained with curved ribs or by gluing on a curved form; the downbearing is set by the height of the bridge.

## Ways to start

- Nonlinear (large displacement) calculation of the crowned soundboard under load
- Measurement of crown and load on new and old pianos
- Laminated ribs to keep the crown

## Calculations to do

Downbearing of a string on the bridge: F = T (sin alpha1 + sin alpha2), alpha being the angles on either side. Worked example, with an assumed angle that must be measured: 1 degree on each side and T = 750 N give 26 N per string; 220 strings in this regime make about 5.8 kN, i.e. of the order of 600 kgf.

## Measurements to make

Soundboard deflection (straightedge and dial gauge), string angle at the bridge (gauge), change over time.

## Parts concerned

- P-TAB-TABLE: Soundboard (Table d'harmonie), see [Soundboard, ribs and bridges](../systemes/S-TAB.en.md)
- P-TAB-BARRES: Ribs (Barres de table), see [Soundboard, ribs and bridges](../systemes/S-TAB.en.md)
- P-TAB-CHEV-AIG: Long (treble) bridge (Chevalet principal (aigus et médium)), see [Soundboard, ribs and bridges](../systemes/S-TAB.en.md)

## Sources

- Mamou-Mani A., Frelat J., Besnainou C., Numerical simulation of a piano soundboard under downbearing, JASA 123, 2008
- Conklin H. A., Design and tone in the mechanoacoustic piano. Part II: Piano structure, JASA 100, 1996
- Chaigne A., Cotté B., Viggiano R., Dynamical properties of piano soundboards, JASA 133, 2013

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-TAB-02** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
