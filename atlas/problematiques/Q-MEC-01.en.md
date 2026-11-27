<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MEC-01 · Centre pin friction: cloth, PTFE, bearings, flexures

*[Version française](Q-MEC-01.md)*

| | |
|---|---|
| System | [Action](../systemes/S-MEC.en.md) |
| Difficulty | ●●●○○ 3 (intermediate) |
| Status | open |
| Skills | Tribology, Mechanical design, Metrology and test protocols, 3D printing |

## The question

Which pivot gives low, even, silent and durable friction: wool cloth, PTFE, miniature ball bearing, flexure pivot?

## Why it matters

An action has several pivots per note, a few hundred in all. Their friction adds to the perceived weight; it must be high enough to damp and silence the parts, low enough not to slow repetition, and stay stable with humidity.

## What is already known

The standard is a centre pin of nickel-plated brass or nickel silver in a wool cloth bushing. A major maker fitted PTFE bushings to its grand pianos from 1962 to 1983: the PTFE, rigid and insensitive to humidity, was held tight in wood, which swells and shrinks; the actions became too stiff or too loose with the seasons and clicked, and the pianos concerned were rebushed with cloth (Barron 2006). Patents also describe cloth bushings coated with fluoropolymer (US 4,386,455). Flexure pivots and miniature ball bearings are well known in precision mechanics but have hardly been tried in the piano.

## Ways to start

- Centre pin friction bench: free swing test (number of oscillations) and measured torque
- Printed or machined flexure pivot (cross-spring), with its return stiffness counted in the balance
- PTFE or filled-polymer sleeves in a stabilised-wood or polymer bearing
- Miniature ball bearings on the heavy parts (hammer) only

## Calculations to do

Friction torque of a bearing: C = mu x N x r, r being the pin radius (0.61 mm for a 0.048 inch pin, US patents 3,942,403 and 4,386,455). The pinch of the cloth creates most of N, not the weight. Friction coefficient of PTFE on polished steel: 0.05 to 0.10 (Wikipedia, Polytetrafluoroethylene); that of wool cloth is not published, to be measured (Q-MAT-02). Angular stiffness of a flexure blade in pure bending: k = E b t^3 / (12 L) per blade, in N.m per radian.

## Measurements to make

Friction torque of each type of pivot (grams at the end of the part), change over 1 million cycles and between 30 and 80% humidity, noise on return.

## Parts concerned

- P-CLA-PILOTE: Capstan (Pilote (vis de réglage)), see [Keyboard](../systemes/S-CLA.en.md)
- P-MEC-NOIX-D: Upright hammer butt (Noix de droit), see [Action](../systemes/S-MEC.en.md)
- P-MEC-FOURCHE: Flange (Fourche), see [Action](../systemes/S-MEC.en.md)
- P-MEC-AXE: Centre pin (Axe (centre)), see [Action](../systemes/S-MEC.en.md)
- P-MEC-GARN-AXE: Centre pin bushing (Garniture d'axe), see [Action](../systemes/S-MEC.en.md)
- P-MEC-LEVIER-ETF: Upright damper lever (Levier d'étouffoir de droit), see [Action](../systemes/S-MEC.en.md)
- P-MEC-ROULEAU: Knuckle (Rouleau), see [Action](../systemes/S-MEC.en.md)
- P-MEC-FOURCHE-Q: Grand hammer flange (Fourche de marteau de queue), see [Action](../systemes/S-MEC.en.md)
- P-MEC-ETF-Q: Grand damper underlever (Levier d'étouffoir de queue), see [Action](../systemes/S-MEC.en.md)
- P-MAT-DRAP: Bushing cloth (Drap de garniture), see [Materials and processes](../systemes/S-MAT.en.md)
- P-MES-OUTILS-AXE: Bushing and centre pin tools (Outils de garniture et d'axe), see [Measurement, regulation and tooling](../systemes/S-MES.en.md)

## Sources

- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2nd ed., Vestal Press, 1993
- Igrec M., Pianos Inside Out, 2013
- [Wikipedia, Polytetrafluoroethylene](https://en.wikipedia.org/wiki/Polytetrafluoroethylene)
- [Wikipedia, Flexure bearing](https://en.wikipedia.org/wiki/Flexure_bearing)
- Barron J., Piano: The Making of a Steinway Concert Grand, Holt, 2006, p. 160-161
- [Wikipedia, Steinway & Sons (PTFE bushings from 1962 to 1983, after Barron 2006)](https://en.wikipedia.org/wiki/Steinway_%26_Sons)
- [Pramberger J. J., Bushing for piano action, US patent 3,942,403, 1976](https://patents.google.com/patent/US3942403A/en)
- [Drasche W. G., Bearings for piano action mechanism employing bushing cloth and method of fabricating same, US patent 4,386,455, 1983](https://patents.google.com/patent/US4386455A/en)

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-MEC-01** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
