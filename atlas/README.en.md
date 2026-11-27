<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Technical atlas

*[Version française](README.md)*

Catalogue version: 2026-11-27 · 10 systems, 116 parts, 65 problems, 23 skills.

The atlas maps the piano as an engineering object: **every part**, what it does and what it is made of, and **the open questions** you can work on, each with the calculations, measurements and skills it needs. The idea: come in in the morning, pick a problem that suits you, and get going.

**How to read it.** Start with a system below, or with the table of problems sorted by difficulty (1: no equipment needed; 5: research topic). Each problem has its page: the question, why it matters, what is already known (with sources), ways to start, the calculations and the measurements to make. The complete bill of parts is in [pieces.en.md](pieces.en.md).

**Figures.** Every figure is taken from a cited source (book, paper, patent, standard) or computed in the calculation note from stated assumptions ("worked example"). A value that could not be sourced is not given: the page says « à relever » or « à mesurer » (to be measured), and measuring it is a good first contribution. No supplier catalogue dimension and no maker's drawing is reproduced here.

**How to contribute.** The single source is [`catalogue.json`](catalogue.json) (keys in French, English text in the neighbouring `_en` keys). To add a part, a problem, a source or a measurement: edit this file, run `python3 atlas/generer.py` (Python 3, nothing to install), and propose the change (see [CONTRIBUTING.md](../CONTRIBUTING.md)). Without git: open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting the identifier (for example Q-MEC-01). A missing translation breaks nothing (the English page falls back to the French text). Statuses: *open* (nobody on it), *in progress* (someone is working, see the discussion), *explored* (results published, the page says where).

## Systems

| Id | System | Français | Parts | Problems |
|---|---|---|---|---|
| S-CLA | [Keyboard](systemes/S-CLA.en.md) | Clavier | 15 | 5 |
| S-MEC | [Action](systemes/S-MEC.en.md) | Mécanique | 45 | 12 |
| S-MAR | [Hammers and felts](systemes/S-MAR.en.md) | Marteaux et feutres | 5 | 4 |
| S-COR | [Strings and tuning](systemes/S-COR.en.md) | Cordes et accord | 10 | 9 |
| S-TAB | [Soundboard, ribs and bridges](systemes/S-TAB.en.md) | Table d'harmonie, barres et chevalets | 7 | 8 |
| S-CAD | [Plate and structure](systemes/S-CAD.en.md) | Cadre et structure | 5 | 5 |
| S-MEU | [Case and pedals](systemes/S-MEU.en.md) | Meuble et pédalier | 14 | 4 |
| S-MAT | [Materials and processes](systemes/S-MAT.en.md) | Matériaux et procédés | 5 | 7 |
| S-MES | [Measurement, regulation and tooling](systemes/S-MES.en.md) | Mesure, réglage et outillage | 9 | 7 |
| S-ENV | [Environment](systemes/S-ENV.en.md) | Environnement | 1 | 4 |

## Problems by difficulty

### ●○○○○ 1 : entry (4)

| Id | Problem | System | Skills | Status |
|---|---|---|---|---|
| [Q-COR-09](problematiques/Q-COR-09.en.md) | Survey the string scale of an existing piano | Strings and tuning | Metrology and test protocols, Tuning, Scientific computing and programming | open |
| [Q-MES-04](problematiques/Q-MES-04.en.md) | Standard regulation protocol and free tooling | Measurement, regulation and tooling | Regulation and voicing, Documentation and translation, Metrology and test protocols | in progress |
| [Q-MES-07](problematiques/Q-MES-07.en.md) | Survey the dimensions of an existing action | Measurement, regulation and tooling | Metrology and test protocols, Regulation and voicing, Documentation and translation | open |
| [Q-ENV-04](problematiques/Q-ENV-04.en.md) | Follow a piano for a year | Environment | Metrology and test protocols, Tuning, Electronics and sensors | open |

### ●●○○○ 2 : approachable (16)

| Id | Problem | System | Skills | Status |
|---|---|---|---|---|
| [Q-CLA-01](problematiques/Q-CLA-01.en.md) | Key weight scatter and balancing | Keyboard | Mechanical design, Regulation and voicing, Scientific computing and programming, Metrology and test protocols | open |
| [Q-CLA-02](problematiques/Q-CLA-02.en.md) | Key friction in the bushings | Keyboard | Tribology, Textiles and felts, Metrology and test protocols | open |
| [Q-CLA-04](problematiques/Q-CLA-04.en.md) | Key stiffness and material | Keyboard | Strength of materials, Wood science, Materials science | open |
| [Q-CLA-05](problematiques/Q-CLA-05.en.md) | Keyboards with narrower keys | Keyboard | Mechanical design, Parametric CAD, Piano playing | open |
| [Q-MEC-07](problematiques/Q-MEC-07.en.md) | Backchecks: catching the hammer without rebound | Action | Dynamics and vibration, Mechanical design, Regulation and voicing | open |
| [Q-MEC-08](problematiques/Q-MEC-08.en.md) | Parasitic noises of the action and pedals | Action | Musical acoustics, Tribology, Regulation and voicing | open |
| [Q-MEC-09](problematiques/Q-MEC-09.en.md) | Springs: sizing, scatter and fatigue | Action | Strength of materials, Mechanical design, Metallurgy and foundry | open |
| [Q-MEC-12](problematiques/Q-MEC-12.en.md) | Printable study action (milestone 1) | Action | Parametric CAD, 3D printing, Regulation and voicing, Metrology and test protocols | in progress |
| [Q-CAD-05](problematiques/Q-CAD-05.en.md) | Safety: stored energy and failure | Plate and structure | Safety and standards, Strength of materials | open |
| [Q-MEU-01](problematiques/Q-MEU-01.en.md) | Pedals and trapwork | Case and pedals | Mechanical design, Tribology, Regulation and voicing | open |
| [Q-MAT-01](problematiques/Q-MAT-01.en.md) | Reversible, compatible glues | Materials and processes | Materials science, Cabinetmaking and lutherie, Regulation and voicing | open |
| [Q-MAT-03](problematiques/Q-MAT-03.en.md) | 3D printing of action parts | Materials and processes | 3D printing, Materials science, Parametric CAD, Metrology and test protocols | open |
| [Q-MAT-07](problematiques/Q-MAT-07.en.md) | Cost and small-batch manufacture | Materials and processes | Industrialisation and costing, Manufacturing and machining, Documentation and translation | open |
| [Q-MES-01](problematiques/Q-MES-01.en.md) | Static and dynamic touchweight bench | Measurement, regulation and tooling | Electronics and sensors, Metrology and test protocols, Scientific computing and programming, Mechanical design | open |
| [Q-MES-06](problematiques/Q-MES-06.en.md) | Free software for tuning and inharmonicity analysis | Measurement, regulation and tooling | Scientific computing and programming, Musical acoustics, Tuning | open |
| [Q-ENV-02](problematiques/Q-ENV-02.en.md) | Temperature and tuning | Environment | Musical acoustics, Strength of materials, Tuning | open |

### ●●●○○ 3 : intermediate (28)

| Id | Problem | System | Skills | Status |
|---|---|---|---|---|
| [Q-CLA-03](problematiques/Q-CLA-03.en.md) | Key inertia: leads or springs | Keyboard | Dynamics and vibration, Mechanical design, Piano playing | open |
| [Q-MEC-01](problematiques/Q-MEC-01.en.md) | Centre pin friction: cloth, PTFE, bearings, flexures | Action | Tribology, Mechanical design, Metrology and test protocols, 3D printing | open |
| [Q-MEC-02](problematiques/Q-MEC-02.en.md) | Action geometry and leverage | Action | Mechanical design, Parametric CAD, Scientific computing and programming, Regulation and voicing | in progress |
| [Q-MEC-03](problematiques/Q-MEC-03.en.md) | Let-off: geometry, release and feel | Action | Mechanical design, Dynamics and vibration, Regulation and voicing | open |
| [Q-MEC-06](problematiques/Q-MEC-06.en.md) | Dampers: damping fast and silently | Action | Musical acoustics, Dynamics and vibration, Textiles and felts, Regulation and voicing | open |
| [Q-MEC-10](problematiques/Q-MEC-10.en.md) | Tolerances and scatter over 88 notes | Action | Manufacturing and machining, Metrology and test protocols, Parametric CAD, Industrialisation and costing | open |
| [Q-MAR-04](problematiques/Q-MAR-04.en.md) | Hammer mass and striking point note by note | Hammers and felts | Musical acoustics, Dynamics and vibration, Scientific computing and programming | open |
| [Q-COR-01](problematiques/Q-COR-01.en.md) | String scale and inharmonicity | Strings and tuning | Musical acoustics, Scientific computing and programming, Tuning, Strength of materials | open |
| [Q-COR-03](problematiques/Q-COR-03.en.md) | Tuning pin holding in the pinblock | Strings and tuning | Wood science, Tribology, Strength of materials, Tuning | open |
| [Q-COR-05](problematiques/Q-COR-05.en.md) | Terminations of the speaking length: agraffes or pressure bar | Strings and tuning | Musical acoustics, Mechanical design, Tuning | open |
| [Q-COR-07](problematiques/Q-COR-07.en.md) | Non-speaking lengths and duplex | Strings and tuning | Musical acoustics, Tuning | open |
| [Q-COR-08](problematiques/Q-COR-08.en.md) | Corrosion and ageing of strings | Strings and tuning | Metallurgy and foundry, Musical acoustics, Tuning | open |
| [Q-TAB-07](problematiques/Q-TAB-07.en.md) | Cracks and loss of crown | Soundboard, ribs and bridges | Wood science, Cabinetmaking and lutherie, Strength of materials | open |
| [Q-TAB-08](problematiques/Q-TAB-08.en.md) | Making a crowned soundboard in the workshop | Soundboard, ribs and bridges | Cabinetmaking and lutherie, Wood science, Manufacturing and machining | open |
| [Q-CAD-01](problematiques/Q-CAD-01.en.md) | String load on the plate | Plate and structure | Strength of materials, Finite element analysis, Safety and standards | open |
| [Q-CAD-03](problematiques/Q-CAD-03.en.md) | Pinblock: material and manufacture | Plate and structure | Wood science, Cabinetmaking and lutherie, Manufacturing and machining | open |
| [Q-CAD-04](problematiques/Q-CAD-04.en.md) | Stiffness of the wooden structure | Plate and structure | Strength of materials, Finite element analysis, Wood science | open |
| [Q-MEU-02](problematiques/Q-MEU-02.en.md) | Free sostenuto pedal | Case and pedals | Mechanical design, Regulation and voicing, Parametric CAD | open |
| [Q-MEU-03](problematiques/Q-MEU-03.en.md) | Case: weight, parasitic vibrations and radiation | Case and pedals | Musical acoustics, Cabinetmaking and lutherie, Finite element analysis | open |
| [Q-MAT-02](problematiques/Q-MAT-02.en.md) | Bushing cloths and felts: characterise and replace | Materials and processes | Textiles and felts, Tribology, Metrology and test protocols | open |
| [Q-MAT-04](problematiques/Q-MAT-04.en.md) | Local woods and substitution of species | Materials and processes | Wood science, Metrology and test protocols, Cabinetmaking and lutherie | open |
| [Q-MAT-05](problematiques/Q-MAT-05.en.md) | CNC machining and jigs for small batches | Materials and processes | Manufacturing and machining, Parametric CAD, Industrialisation and costing | open |
| [Q-MAT-06](problematiques/Q-MAT-06.en.md) | Leathers and skins: alternatives | Materials and processes | Materials science, Tribology, Textiles and felts | open |
| [Q-MES-02](problematiques/Q-MES-02.en.md) | Motion sensors for the action | Measurement, regulation and tooling | Electronics and sensors, Scientific computing and programming, Metrology and test protocols | open |
| [Q-MES-03](problematiques/Q-MES-03.en.md) | Measuring the soundboard: mobility at the bridge and modes | Measurement, regulation and tooling | Metrology and test protocols, Musical acoustics, Electronics and sensors, Scientific computing and programming | open |
| [Q-MES-05](problematiques/Q-MES-05.en.md) | One-octave sounding bench (milestone 3) | Measurement, regulation and tooling | Mechanical design, Musical acoustics, Cabinetmaking and lutherie, Strength of materials | open |
| [Q-ENV-01](problematiques/Q-ENV-01.en.md) | Humidity and dimensions | Environment | Wood science, Metrology and test protocols, Tuning | open |
| [Q-ENV-03](problematiques/Q-ENV-03.en.md) | Extreme climates and tropicalisation | Environment | Wood science, Materials science, Regulation and voicing | open |

### ●●●●○ 4 : advanced (15)

| Id | Problem | System | Skills | Status |
|---|---|---|---|---|
| [Q-MEC-04](problematiques/Q-MEC-04.en.md) | Double repetition of the grand piano | Action | Dynamics and vibration, Mechanical design, Regulation and voicing, Piano playing | open |
| [Q-MEC-05](problematiques/Q-MEC-05.en.md) | Repetition of the upright action | Action | Mechanical design, Dynamics and vibration, Piano playing | open |
| [Q-MEC-11](problematiques/Q-MEC-11.en.md) | Free multibody model of one note | Action | Dynamics and vibration, Scientific computing and programming, Mechanical design | open |
| [Q-MAR-01](problematiques/Q-MAR-01.en.md) | Compression, fatigue and wear of hammer felt | Hammers and felts | Textiles and felts, Dynamics and vibration, Metrology and test protocols, Scientific computing and programming | open |
| [Q-MAR-02](problematiques/Q-MAR-02.en.md) | Hardness and voicing | Hammers and felts | Textiles and felts, Musical acoustics, Regulation and voicing, Metrology and test protocols | open |
| [Q-MAR-03](problematiques/Q-MAR-03.en.md) | Alternative hammer felts | Hammers and felts | Textiles and felts, Materials science, Musical acoustics | open |
| [Q-COR-02](problematiques/Q-COR-02.en.md) | Design of wound strings | Strings and tuning | Musical acoustics, Metallurgy and foundry, Manufacturing and machining | open |
| [Q-COR-04](problematiques/Q-COR-04.en.md) | Tuning stability | Strings and tuning | Tuning, Tribology, Wood science, Metrology and test protocols | open |
| [Q-COR-06](problematiques/Q-COR-06.en.md) | Coupling of unisons and double decay | Strings and tuning | Musical acoustics, Dynamics and vibration, Tuning | open |
| [Q-TAB-01](problematiques/Q-TAB-01.en.md) | Soundboard modes: orthotropic model | Soundboard, ribs and bridges | Finite element analysis, Wood science, Dynamics and vibration, Scientific computing and programming | open |
| [Q-TAB-02](problematiques/Q-TAB-02.en.md) | Crown and string load on the bridge | Soundboard, ribs and bridges | Strength of materials, Wood science, Finite element analysis | open |
| [Q-TAB-03](problematiques/Q-TAB-03.en.md) | Sizing the soundboard ribs | Soundboard, ribs and bridges | Strength of materials, Finite element analysis, Cabinetmaking and lutherie, Musical acoustics | open |
| [Q-TAB-04](problematiques/Q-TAB-04.en.md) | Impedance at the bridge: power versus sustain | Soundboard, ribs and bridges | Musical acoustics, Dynamics and vibration, Metrology and test protocols | open |
| [Q-TAB-06](problematiques/Q-TAB-06.en.md) | Alternative materials for the soundboard | Soundboard, ribs and bridges | Wood science, Materials science, Musical acoustics, Finite element analysis | open |
| [Q-MEU-04](problematiques/Q-MEU-04.en.md) | Dismountable, transportable piano | Case and pedals | Mechanical design, Strength of materials, Safety and standards, Industrialisation and costing | open |

### ●●●●● 5 : research (2)

| Id | Problem | System | Skills | Status |
|---|---|---|---|---|
| [Q-TAB-05](problematiques/Q-TAB-05.en.md) | Acoustic radiation of the soundboard | Soundboard, ribs and bridges | Musical acoustics, Finite element analysis, Scientific computing and programming | open |
| [Q-CAD-02](problematiques/Q-CAD-02.en.md) | Alternatives to cast iron | Plate and structure | Strength of materials, Finite element analysis, Metallurgy and foundry, Manufacturing and machining, Safety and standards | open |

## Problems by skill

*You know how to do something? Here is where it helps.*

| Skill | What it is | Problems |
|---|---|---|
| **Mechanical design** (C-MECA) | Kinematics, levers, joints, springs, drawings: designing a part that does what it is supposed to do. | [Q-CLA-01](problematiques/Q-CLA-01.en.md) (2), [Q-CLA-05](problematiques/Q-CLA-05.en.md) (2), [Q-MEC-07](problematiques/Q-MEC-07.en.md) (2), [Q-MEC-09](problematiques/Q-MEC-09.en.md) (2), [Q-MES-01](problematiques/Q-MES-01.en.md) (2), [Q-MEU-01](problematiques/Q-MEU-01.en.md) (2), [Q-CLA-03](problematiques/Q-CLA-03.en.md) (3), [Q-COR-05](problematiques/Q-COR-05.en.md) (3), [Q-MEC-01](problematiques/Q-MEC-01.en.md) (3), [Q-MEC-02](problematiques/Q-MEC-02.en.md) (3), [Q-MEC-03](problematiques/Q-MEC-03.en.md) (3), [Q-MES-05](problematiques/Q-MES-05.en.md) (3), [Q-MEU-02](problematiques/Q-MEU-02.en.md) (3), [Q-MEC-04](problematiques/Q-MEC-04.en.md) (4), [Q-MEC-05](problematiques/Q-MEC-05.en.md) (4), [Q-MEC-11](problematiques/Q-MEC-11.en.md) (4), [Q-MEU-04](problematiques/Q-MEU-04.en.md) (4) |
| **Tribology** (C-TRIBO) | Friction, wear and lubrication of contacts: cloth, wood, metal, polymers. | [Q-CLA-02](problematiques/Q-CLA-02.en.md) (2), [Q-MEC-08](problematiques/Q-MEC-08.en.md) (2), [Q-MEU-01](problematiques/Q-MEU-01.en.md) (2), [Q-COR-03](problematiques/Q-COR-03.en.md) (3), [Q-MAT-02](problematiques/Q-MAT-02.en.md) (3), [Q-MAT-06](problematiques/Q-MAT-06.en.md) (3), [Q-MEC-01](problematiques/Q-MEC-01.en.md) (3), [Q-COR-04](problematiques/Q-COR-04.en.md) (4) |
| **Dynamics and vibration** (C-DYN) | Mass-spring models, multibody systems, modal analysis, damping. | [Q-MEC-07](problematiques/Q-MEC-07.en.md) (2), [Q-CLA-03](problematiques/Q-CLA-03.en.md) (3), [Q-MAR-04](problematiques/Q-MAR-04.en.md) (3), [Q-MEC-03](problematiques/Q-MEC-03.en.md) (3), [Q-MEC-06](problematiques/Q-MEC-06.en.md) (3), [Q-COR-06](problematiques/Q-COR-06.en.md) (4), [Q-MAR-01](problematiques/Q-MAR-01.en.md) (4), [Q-MEC-04](problematiques/Q-MEC-04.en.md) (4), [Q-MEC-05](problematiques/Q-MEC-05.en.md) (4), [Q-MEC-11](problematiques/Q-MEC-11.en.md) (4), [Q-TAB-01](problematiques/Q-TAB-01.en.md) (4), [Q-TAB-04](problematiques/Q-TAB-04.en.md) (4) |
| **Musical acoustics** (C-ACOU) | Strings, plates, radiation, perception of timbre and pitch. | [Q-ENV-02](problematiques/Q-ENV-02.en.md) (2), [Q-MEC-08](problematiques/Q-MEC-08.en.md) (2), [Q-MES-06](problematiques/Q-MES-06.en.md) (2), [Q-COR-01](problematiques/Q-COR-01.en.md) (3), [Q-COR-05](problematiques/Q-COR-05.en.md) (3), [Q-COR-07](problematiques/Q-COR-07.en.md) (3), [Q-COR-08](problematiques/Q-COR-08.en.md) (3), [Q-MAR-04](problematiques/Q-MAR-04.en.md) (3), [Q-MEC-06](problematiques/Q-MEC-06.en.md) (3), [Q-MES-03](problematiques/Q-MES-03.en.md) (3), [Q-MES-05](problematiques/Q-MES-05.en.md) (3), [Q-MEU-03](problematiques/Q-MEU-03.en.md) (3), [Q-COR-02](problematiques/Q-COR-02.en.md) (4), [Q-COR-06](problematiques/Q-COR-06.en.md) (4), [Q-MAR-02](problematiques/Q-MAR-02.en.md) (4), [Q-MAR-03](problematiques/Q-MAR-03.en.md) (4), [Q-TAB-03](problematiques/Q-TAB-03.en.md) (4), [Q-TAB-04](problematiques/Q-TAB-04.en.md) (4), [Q-TAB-06](problematiques/Q-TAB-06.en.md) (4), [Q-TAB-05](problematiques/Q-TAB-05.en.md) (5) |
| **Finite element analysis** (C-MEF) | Numerical modelling of structures and vibrations (FreeCAD FEM, CalculiX, Code_Aster, Elmer, etc.). | [Q-CAD-01](problematiques/Q-CAD-01.en.md) (3), [Q-CAD-04](problematiques/Q-CAD-04.en.md) (3), [Q-MEU-03](problematiques/Q-MEU-03.en.md) (3), [Q-TAB-01](problematiques/Q-TAB-01.en.md) (4), [Q-TAB-02](problematiques/Q-TAB-02.en.md) (4), [Q-TAB-03](problematiques/Q-TAB-03.en.md) (4), [Q-TAB-06](problematiques/Q-TAB-06.en.md) (4), [Q-CAD-02](problematiques/Q-CAD-02.en.md) (5), [Q-TAB-05](problematiques/Q-TAB-05.en.md) (5) |
| **Strength of materials** (C-RDM) | Stresses, buckling, fatigue, creep, safety factors. | [Q-CAD-05](problematiques/Q-CAD-05.en.md) (2), [Q-CLA-04](problematiques/Q-CLA-04.en.md) (2), [Q-ENV-02](problematiques/Q-ENV-02.en.md) (2), [Q-MEC-09](problematiques/Q-MEC-09.en.md) (2), [Q-CAD-01](problematiques/Q-CAD-01.en.md) (3), [Q-CAD-04](problematiques/Q-CAD-04.en.md) (3), [Q-COR-01](problematiques/Q-COR-01.en.md) (3), [Q-COR-03](problematiques/Q-COR-03.en.md) (3), [Q-MES-05](problematiques/Q-MES-05.en.md) (3), [Q-TAB-07](problematiques/Q-TAB-07.en.md) (3), [Q-MEU-04](problematiques/Q-MEU-04.en.md) (4), [Q-TAB-02](problematiques/Q-TAB-02.en.md) (4), [Q-TAB-03](problematiques/Q-TAB-03.en.md) (4), [Q-CAD-02](problematiques/Q-CAD-02.en.md) (5) |
| **Wood science** (C-BOIS) | Anatomy, orthotropy, equilibrium moisture content, shrinkage, creep, choice and drying of species. | [Q-CLA-04](problematiques/Q-CLA-04.en.md) (2), [Q-CAD-03](problematiques/Q-CAD-03.en.md) (3), [Q-CAD-04](problematiques/Q-CAD-04.en.md) (3), [Q-COR-03](problematiques/Q-COR-03.en.md) (3), [Q-ENV-01](problematiques/Q-ENV-01.en.md) (3), [Q-ENV-03](problematiques/Q-ENV-03.en.md) (3), [Q-MAT-04](problematiques/Q-MAT-04.en.md) (3), [Q-TAB-07](problematiques/Q-TAB-07.en.md) (3), [Q-TAB-08](problematiques/Q-TAB-08.en.md) (3), [Q-COR-04](problematiques/Q-COR-04.en.md) (4), [Q-TAB-01](problematiques/Q-TAB-01.en.md) (4), [Q-TAB-02](problematiques/Q-TAB-02.en.md) (4), [Q-TAB-06](problematiques/Q-TAB-06.en.md) (4) |
| **Materials science** (C-MATX) | Polymers, composites, metals and cast irons: properties, processing, ageing. | [Q-CLA-04](problematiques/Q-CLA-04.en.md) (2), [Q-MAT-01](problematiques/Q-MAT-01.en.md) (2), [Q-MAT-03](problematiques/Q-MAT-03.en.md) (2), [Q-ENV-03](problematiques/Q-ENV-03.en.md) (3), [Q-MAT-06](problematiques/Q-MAT-06.en.md) (3), [Q-MAR-03](problematiques/Q-MAR-03.en.md) (4), [Q-TAB-06](problematiques/Q-TAB-06.en.md) (4) |
| **Textiles and felts** (C-TEXT) | Wool, felting, density, compression, synthetic fibres, woven cloth. | [Q-CLA-02](problematiques/Q-CLA-02.en.md) (2), [Q-MAT-02](problematiques/Q-MAT-02.en.md) (3), [Q-MAT-06](problematiques/Q-MAT-06.en.md) (3), [Q-MEC-06](problematiques/Q-MEC-06.en.md) (3), [Q-MAR-01](problematiques/Q-MAR-01.en.md) (4), [Q-MAR-02](problematiques/Q-MAR-02.en.md) (4), [Q-MAR-03](problematiques/Q-MAR-03.en.md) (4) |
| **Manufacturing and machining** (C-FAB) | CNC, jigs, tolerances, small batches, quality control. | [Q-MAT-07](problematiques/Q-MAT-07.en.md) (2), [Q-CAD-03](problematiques/Q-CAD-03.en.md) (3), [Q-MAT-05](problematiques/Q-MAT-05.en.md) (3), [Q-MEC-10](problematiques/Q-MEC-10.en.md) (3), [Q-TAB-08](problematiques/Q-TAB-08.en.md) (3), [Q-COR-02](problematiques/Q-COR-02.en.md) (4), [Q-CAD-02](problematiques/Q-CAD-02.en.md) (5) |
| **3D printing** (C-3D) | FDM, resin, sintering: materials, accuracy, creep, post-processing. | [Q-MAT-03](problematiques/Q-MAT-03.en.md) (2), [Q-MEC-12](problematiques/Q-MEC-12.en.md) (2), [Q-MEC-01](problematiques/Q-MEC-01.en.md) (3) |
| **Parametric CAD** (C-CAO) | Free parametric models (FreeCAD, CadQuery, OpenSCAD), exchange formats (STEP). | [Q-CLA-05](problematiques/Q-CLA-05.en.md) (2), [Q-MAT-03](problematiques/Q-MAT-03.en.md) (2), [Q-MEC-12](problematiques/Q-MEC-12.en.md) (2), [Q-MAT-05](problematiques/Q-MAT-05.en.md) (3), [Q-MEC-02](problematiques/Q-MEC-02.en.md) (3), [Q-MEC-10](problematiques/Q-MEC-10.en.md) (3), [Q-MEU-02](problematiques/Q-MEU-02.en.md) (3) |
| **Electronics and sensors** (C-ELEC) | Optical sensors, accelerometers, load cells, microcontrollers, data acquisition. | [Q-ENV-04](problematiques/Q-ENV-04.en.md) (1), [Q-MES-01](problematiques/Q-MES-01.en.md) (2), [Q-MES-02](problematiques/Q-MES-02.en.md) (3), [Q-MES-03](problematiques/Q-MES-03.en.md) (3) |
| **Scientific computing and programming** (C-PROG) | Python, signal processing, model fitting, simulation. | [Q-COR-09](problematiques/Q-COR-09.en.md) (1), [Q-CLA-01](problematiques/Q-CLA-01.en.md) (2), [Q-MES-01](problematiques/Q-MES-01.en.md) (2), [Q-MES-06](problematiques/Q-MES-06.en.md) (2), [Q-COR-01](problematiques/Q-COR-01.en.md) (3), [Q-MAR-04](problematiques/Q-MAR-04.en.md) (3), [Q-MEC-02](problematiques/Q-MEC-02.en.md) (3), [Q-MES-02](problematiques/Q-MES-02.en.md) (3), [Q-MES-03](problematiques/Q-MES-03.en.md) (3), [Q-MAR-01](problematiques/Q-MAR-01.en.md) (4), [Q-MEC-11](problematiques/Q-MEC-11.en.md) (4), [Q-TAB-01](problematiques/Q-TAB-01.en.md) (4), [Q-TAB-05](problematiques/Q-TAB-05.en.md) (5) |
| **Metrology and test protocols** (C-METRO) | Design of experiments, uncertainty, repeatability, inter-laboratory comparison. | [Q-COR-09](problematiques/Q-COR-09.en.md) (1), [Q-ENV-04](problematiques/Q-ENV-04.en.md) (1), [Q-MES-04](problematiques/Q-MES-04.en.md) (1), [Q-MES-07](problematiques/Q-MES-07.en.md) (1), [Q-CLA-01](problematiques/Q-CLA-01.en.md) (2), [Q-CLA-02](problematiques/Q-CLA-02.en.md) (2), [Q-MAT-03](problematiques/Q-MAT-03.en.md) (2), [Q-MEC-12](problematiques/Q-MEC-12.en.md) (2), [Q-MES-01](problematiques/Q-MES-01.en.md) (2), [Q-ENV-01](problematiques/Q-ENV-01.en.md) (3), [Q-MAT-02](problematiques/Q-MAT-02.en.md) (3), [Q-MAT-04](problematiques/Q-MAT-04.en.md) (3), [Q-MEC-01](problematiques/Q-MEC-01.en.md) (3), [Q-MEC-10](problematiques/Q-MEC-10.en.md) (3), [Q-MES-02](problematiques/Q-MES-02.en.md) (3), [Q-MES-03](problematiques/Q-MES-03.en.md) (3), [Q-COR-04](problematiques/Q-COR-04.en.md) (4), [Q-MAR-01](problematiques/Q-MAR-01.en.md) (4), [Q-MAR-02](problematiques/Q-MAR-02.en.md) (4), [Q-TAB-04](problematiques/Q-TAB-04.en.md) (4) |
| **Tuning** (C-ACC) | Tuning, judging stability, inharmonicity and unisons by ear and with instruments. | [Q-COR-09](problematiques/Q-COR-09.en.md) (1), [Q-ENV-04](problematiques/Q-ENV-04.en.md) (1), [Q-ENV-02](problematiques/Q-ENV-02.en.md) (2), [Q-MES-06](problematiques/Q-MES-06.en.md) (2), [Q-COR-01](problematiques/Q-COR-01.en.md) (3), [Q-COR-03](problematiques/Q-COR-03.en.md) (3), [Q-COR-05](problematiques/Q-COR-05.en.md) (3), [Q-COR-07](problematiques/Q-COR-07.en.md) (3), [Q-COR-08](problematiques/Q-COR-08.en.md) (3), [Q-ENV-01](problematiques/Q-ENV-01.en.md) (3), [Q-COR-04](problematiques/Q-COR-04.en.md) (4), [Q-COR-06](problematiques/Q-COR-06.en.md) (4) |
| **Regulation and voicing** (C-REG) | The technician's trade: regulating an action, evening out touch weights, voicing hammers. | [Q-MES-04](problematiques/Q-MES-04.en.md) (1), [Q-MES-07](problematiques/Q-MES-07.en.md) (1), [Q-CLA-01](problematiques/Q-CLA-01.en.md) (2), [Q-MAT-01](problematiques/Q-MAT-01.en.md) (2), [Q-MEC-07](problematiques/Q-MEC-07.en.md) (2), [Q-MEC-08](problematiques/Q-MEC-08.en.md) (2), [Q-MEC-12](problematiques/Q-MEC-12.en.md) (2), [Q-MEU-01](problematiques/Q-MEU-01.en.md) (2), [Q-ENV-03](problematiques/Q-ENV-03.en.md) (3), [Q-MEC-02](problematiques/Q-MEC-02.en.md) (3), [Q-MEC-03](problematiques/Q-MEC-03.en.md) (3), [Q-MEC-06](problematiques/Q-MEC-06.en.md) (3), [Q-MEU-02](problematiques/Q-MEU-02.en.md) (3), [Q-MAR-02](problematiques/Q-MAR-02.en.md) (4), [Q-MEC-04](problematiques/Q-MEC-04.en.md) (4) |
| **Cabinetmaking and lutherie** (C-EBEN) | Working solid wood, gluing, veneering, finishing, soundboards. | [Q-MAT-01](problematiques/Q-MAT-01.en.md) (2), [Q-CAD-03](problematiques/Q-CAD-03.en.md) (3), [Q-MAT-04](problematiques/Q-MAT-04.en.md) (3), [Q-MES-05](problematiques/Q-MES-05.en.md) (3), [Q-MEU-03](problematiques/Q-MEU-03.en.md) (3), [Q-TAB-07](problematiques/Q-TAB-07.en.md) (3), [Q-TAB-08](problematiques/Q-TAB-08.en.md) (3), [Q-TAB-03](problematiques/Q-TAB-03.en.md) (4) |
| **Metallurgy and foundry** (C-METAL) | Cast irons, steels, welding, heat treatment, wire drawing. | [Q-MEC-09](problematiques/Q-MEC-09.en.md) (2), [Q-COR-08](problematiques/Q-COR-08.en.md) (3), [Q-COR-02](problematiques/Q-COR-02.en.md) (4), [Q-CAD-02](problematiques/Q-CAD-02.en.md) (5) |
| **Piano playing** (C-JEU) | Judging touch, repetition, dynamics and tone by playing. | [Q-CLA-05](problematiques/Q-CLA-05.en.md) (2), [Q-CLA-03](problematiques/Q-CLA-03.en.md) (3), [Q-MEC-04](problematiques/Q-MEC-04.en.md) (4), [Q-MEC-05](problematiques/Q-MEC-05.en.md) (4) |
| **Industrialisation and costing** (C-INDUS) | Bills of materials, cost prices, sourcing, small batches. | [Q-MAT-07](problematiques/Q-MAT-07.en.md) (2), [Q-MAT-05](problematiques/Q-MAT-05.en.md) (3), [Q-MEC-10](problematiques/Q-MEC-10.en.md) (3), [Q-MEU-04](problematiques/Q-MEU-04.en.md) (4) |
| **Safety and standards** (C-SECU) | Stored energy, destructive testing, user safety, applicable standards. | [Q-CAD-05](problematiques/Q-CAD-05.en.md) (2), [Q-CAD-01](problematiques/Q-CAD-01.en.md) (3), [Q-MEU-04](problematiques/Q-MEU-04.en.md) (4), [Q-CAD-02](problematiques/Q-CAD-02.en.md) (5) |
| **Documentation and translation** (C-DOC) | Writing, drawing, translating: making knowledge transmissible. | [Q-MES-04](problematiques/Q-MES-04.en.md) (1), [Q-MES-07](problematiques/Q-MES-07.en.md) (1), [Q-MAT-07](problematiques/Q-MAT-07.en.md) (2) |

*In brackets: the difficulty.*

## Files

| File | Role |
|---|---|
| [`catalogue.json`](catalogue.json) | Single source (systems, parts, problems, skills, in French and English) |
| [`generer.py`](generer.py) | Generates and checks the Markdown pages |
| [`pieces.en.md`](pieces.en.md) | Complete bill of parts |
| [`systemes/`](systemes/) | One page per system (`.en.md` in English) |
| [`problematiques/`](problematiques/) | One page per problem (`.en.md` in English) |
