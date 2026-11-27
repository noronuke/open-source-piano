<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-CAD-02 · Alternatives to cast iron

*[Version française](Q-CAD-02.md)*

| | |
|---|---|
| System | [Plate and structure](../systemes/S-CAD.en.md) |
| Difficulty | ●●●●● 5 (research) |
| Status | open |
| Skills | Strength of materials, Finite element analysis, Metallurgy and foundry, Manufacturing and machining, Safety and standards |

## The question

Welded steel, aluminium, laminated wood, composites: which plate without a foundry is stiff, safe and buildable in a workshop?

## Why it matters

A foundry needs moulds, an installation and volumes that few workshops have. A plate that can be made in a workshop would open the project to small-batch production.

## What is already known

A few makers and prototypes have used steel or aluminium plates or composite structures; cast iron dominates thanks to its damping and ease of casting. Open publications are rare.

## Ways to start

- Welded steel plate or laser-cut, bolted steel sheets
- Mixed structure of laminated wood and steel tie rods
- Compare stiffness, mass, cost and damping by finite elements

## Calculations to do

Specific stiffness E / rho: steel (200 GPa, 7,900 kg/m3) and 6061 aluminium alloy (68 GPa, 2,700 kg/m3) around 25 MN.m/kg (Wikipedia, Specific modulus); grey iron from 9 to 21 MN.m/kg (E from 69 to 145 GPa depending on the class, Wikipedia, Gray iron; density of cast irons from 6,800 to 7,800 kg/m3, Engineering ToolBox). Cast iron compensates with shape (thick cast sections) and its damping: the difference lies in shape, joints and damping.

## Measurements to make

Deflection under tension, tuning stability, damping by impact test.

## Parts concerned

- P-CAD-CADRE: Cast-iron plate (Cadre en fonte), see [Plate and structure](../systemes/S-CAD.en.md)

## Sources

- Conklin H. A., Design and tone in the mechanoacoustic piano. Part II: Piano structure, JASA 100, 1996
- [Wikipedia, Cast iron](https://en.wikipedia.org/wiki/Cast_iron)
- [Wikipedia, Specific modulus](https://en.wikipedia.org/wiki/Specific_modulus)
- [Wikipedia, Gray iron (ASTM A48 classes, after Schweitzer 2003)](https://en.wikipedia.org/wiki/Gray_iron)
- [Engineering ToolBox, Metals and alloys: densities](https://www.engineeringtoolbox.com/metal-alloys-densities-d_50.html)

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-CAD-02** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
