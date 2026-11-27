<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-TAB-01 · Soundboard modes: orthotropic model

*[Version française](Q-TAB-01.md)*

| | |
|---|---|
| System | [Soundboard, ribs and bridges](../systemes/S-TAB.en.md) |
| Difficulty | ●●●●○ 4 (advanced) |
| Status | open |
| Skills | Finite element analysis, Wood science, Dynamics and vibration, Scientific computing and programming |

## The question

Build a free (finite element) model of the ribbed, crowned soundboard that predicts its natural frequencies and mode shapes.

## Why it matters

The modes of the soundboard decide how each note is radiated. A free, validated model would make it possible to design a soundboard instead of copying one.

## What is already known

Finite element models of soundboards (Berthaut et al., Mamou-Mani et al., Chabassier et al.); modal measurements up to a few hundred hertz (Suzuki, Ege et al.). Wood is orthotropic: about ten to twenty times stiffer along the grain.

## Ways to start

- Free model with orthotropic shells (FreeCAD FEM, Code_Aster or Elmer) of a ribbed soundboard
- Validation against modal measurements of a real soundboard (Q-MES-03)
- Sensitivity study: thickness, ribs, outline, crown

## Calculations to do

Orthotropic plate: bending stiffnesses D1 = E_L h^3 / (12 (1 - nu_LR nu_RL)) along the grain and D2 = E_R h^3 / (12 (1 - nu_LR nu_RL)) across it. North American spruces at 12% moisture content (Wood Handbook, tables 5-1, 5-2 and 5-3a): bending modulus from 8.9 to 11.4 GPa (to be increased by 10% to obtain E_L), E_R / E_L from 0.078 (Sitka) to 0.128 (Engelmann), nu_LR = 0.37 and nu_RL = 0.04 (Sitka), density from 390 to 470 kg/m3 (specific gravity 0.35 to 0.42). Sitka example: E_L = 11.9 GPa and E_R = 0.93 GPa, about 13 times less across the grain (Wogram gives 20 to 1). Measured first modes: 49 Hz for a concert grand soundboard without plate or strings, about 60 Hz with the piano assembled and tuned (Conklin); on an upright, 115 Hz with the strings at pitch and 70 Hz without strings (Wogram).

## Measurements to make

Natural frequencies and mode shapes of a bare, then assembled, soundboard; properties of the wood used.

## Parts concerned

- P-TAB-TABLE: Soundboard (Table d'harmonie), see [Soundboard, ribs and bridges](../systemes/S-TAB.en.md)
- P-TAB-BARRES: Ribs (Barres de table), see [Soundboard, ribs and bridges](../systemes/S-TAB.en.md)
- P-TAB-FILET: Soundboard liner (inner rim) (Filet (contour) de table), see [Soundboard, ribs and bridges](../systemes/S-TAB.en.md)

## Sources

- Berthaut J., Ichchou M. N., Jézéquel L., Piano soundboard: structural behavior, numerical and experimental study in the modal range, Applied Acoustics 64, 2003
- Mamou-Mani A., Frelat J., Besnainou C., Numerical simulation of a piano soundboard under downbearing, JASA 123, 2008
- Ege K., Boutillon X., Rébillat M., Vibroacoustics of the piano soundboard: (non)linearity and modal properties in the low- and mid-frequency ranges, JSV 332, 2013
- Suzuki H., Vibration and sound radiation of a piano soundboard, JASA 80, 1986
- [Wikipedia, Orthotropic material](https://en.wikipedia.org/wiki/Orthotropic_material)
- [Wood Handbook: Wood as an Engineering Material, USDA Forest Products Laboratory, FPL-GTR-282, 2021](https://research.fs.usda.gov/treesearch/62200)
- [Conklin H. A., Piano design factors: their influence on tone and acoustical performance, in Askenfelt A. (ed.), Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/conklin/conklin.html)
- [Wogram K., The strings and the soundboard, in Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/wogram/index.html)

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-TAB-01** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
