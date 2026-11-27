<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-CAD-01 · String load on the plate

*[Version française](Q-CAD-01.md)*

| | |
|---|---|
| System | [Plate and structure](../systemes/S-CAD.en.md) |
| Difficulty | ●●●○○ 3 (intermediate) |
| Status | open |
| Skills | Strength of materials, Finite element analysis, Safety and standards |

## The question

Calculate the total load and its distribution, the stresses in the plate and its deformations, with a justified safety factor.

## Why it matters

The plate holds the tension of all the strings, around 20 tonnes-force on a large grand. It must be stiff enough for the tuning not to move and strong enough never to break.

## What is already known

Grey cast-iron plates since the 19th century. Makers' calculations are not published; Conklin (part II) describes the principles.

## Ways to start

- Free spreadsheet of the total tension from the string scale (Q-COR-01)
- Finite element model of a simplified plate, stresses and deflections
- Measurement of the deformations of a real plate while it is brought up to tension (strain gauges)

## Calculations to do

Total load = sum of the tensions of all the strings: about 210 kN (21 tonnes-force) for a 274 cm concert grand, i.e. an average tension of about 830 N (Conklin); more than 20 tons for a large modern grand (Wikipedia, Piano, after Fletcher and Rossing). Grey iron: tensile strength from 152 MPa (class 20) to 431 MPa (class 60) according to ASTM A48, brittle material, modulus E from 69 to 145 GPa (Wikipedia, Gray iron, after Schweitzer); the safety factor must be justified by calculation and testing.

## Measurements to make

Calculated tensions, measured deformations of the plate and pinblock while bringing up to tension.

## Parts concerned

- P-COR-POINTE-ACC: Hitch pin (Pointe d'accroche), see [Strings and tuning](../systemes/S-COR.en.md)
- P-CAD-CADRE: Cast-iron plate (Cadre en fonte), see [Plate and structure](../systemes/S-CAD.en.md)
- P-CAD-BOULONS: Plate bolts and nose bolts (Boulons de cadre et vis de nez), see [Plate and structure](../systemes/S-CAD.en.md)

## Sources

- Conklin H. A., Design and tone in the mechanoacoustic piano. Part II: Piano structure, JASA 100, 1996
- Giordano N., Physics of the Piano, Oxford University Press, 2010
- [Wikipedia, Cast iron](https://en.wikipedia.org/wiki/Cast_iron)
- [Conklin H. A., Piano design factors: their influence on tone and acoustical performance, in Askenfelt A. (ed.), Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/conklin/conklin.html)
- [Wikipedia, Piano](https://en.wikipedia.org/wiki/Piano)
- [Wikipedia, Gray iron (ASTM A48 classes, after Schweitzer 2003)](https://en.wikipedia.org/wiki/Gray_iron)

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-CAD-01** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
