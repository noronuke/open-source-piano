<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# S-MES · Measurement, regulation and tooling

*Mesure, réglage et outillage*

*[Version française](S-MES.md)*

The test benches, sensors, jigs and tools used to measure, regulate and compare: without shared measurements there is no open project.

[Back to the atlas](../README.en.md)

## Problems (7)

| Id | Title | Difficulty | Skills | Status |
|---|---|---|---|---|
| [Q-MES-04](../problematiques/Q-MES-04.en.md) | Standard regulation protocol and free tooling | 1 | Regulation and voicing, Documentation and translation, Metrology and test protocols | in progress |
| [Q-MES-07](../problematiques/Q-MES-07.en.md) | Survey the dimensions of an existing action | 1 | Metrology and test protocols, Regulation and voicing, Documentation and translation | open |
| [Q-MES-01](../problematiques/Q-MES-01.en.md) | Static and dynamic touchweight bench | 2 | Electronics and sensors, Metrology and test protocols, Scientific computing and programming, Mechanical design | open |
| [Q-MES-06](../problematiques/Q-MES-06.en.md) | Free software for tuning and inharmonicity analysis | 2 | Scientific computing and programming, Musical acoustics, Tuning | open |
| [Q-MES-02](../problematiques/Q-MES-02.en.md) | Motion sensors for the action | 3 | Electronics and sensors, Scientific computing and programming, Metrology and test protocols | open |
| [Q-MES-03](../problematiques/Q-MES-03.en.md) | Measuring the soundboard: mobility at the bridge and modes | 3 | Metrology and test protocols, Musical acoustics, Electronics and sensors, Scientific computing and programming | open |
| [Q-MES-05](../problematiques/Q-MES-05.en.md) | One-octave sounding bench (milestone 3) | 3 | Mechanical design, Musical acoustics, Cabinetmaking and lutherie, Strength of materials | open |

## Parts (9)

| Id | Part | Français | Function | Current materials | Orders of magnitude | Problems |
|---|---|---|---|---|---|---|
| P-MES-CLE | Tuning lever (hammer) | Clé d'accord | Turns the tuning pins. | Steel, wooden or composite handle. |  | [Q-COR-04](../problematiques/Q-COR-04.en.md) |
| P-MES-COINS | Tuning mutes | Coins et sourdines d'accord | Silence the neighbouring strings during tuning. | Rubber, felt. |  | [Q-COR-06](../problematiques/Q-COR-06.en.md) |
| P-MES-POIDS | Key weights | Jeu de poids de touche | Measure the downweight and upweight of the keys. | Brass, steel. | Target downweight of about 50 g in the bass to 46 to 47 g in the treble (48 g in the middle); above 55 g the action feels heavy, at 45 g or less light; upweight of at least 20 g (23 to 24 g for a 48 g downweight); note-to-note differences within plus or minus 2 g (Igrec). Nominal value usually around 50 g (Conklin, Stanwood). | [Q-MES-01](../problematiques/Q-MES-01.en.md), [Q-CLA-01](../problematiques/Q-CLA-01.en.md) |
| P-MES-CALIBRES | Regulating gauges | Règles et calibres de réglage | Check height, key dip, hammer blow. | Steel, aluminium. |  | [Q-MES-04](../problematiques/Q-MES-04.en.md), [Q-MES-07](../problematiques/Q-MES-07.en.md), [Q-MAT-03](../problematiques/Q-MAT-03.en.md) |
| P-MES-BANC-MEC | Action model (one-note jig) | Gabarit de mécanique (banc d'une note) | A complete note mounted on a stand, to regulate and measure outside the piano. | Wood, aluminium, printed parts. |  | [Q-MES-02](../problematiques/Q-MES-02.en.md), [Q-MES-04](../problematiques/Q-MES-04.en.md), [Q-MES-01](../problematiques/Q-MES-01.en.md), [Q-MEC-11](../problematiques/Q-MEC-11.en.md), [Q-MEC-12](../problematiques/Q-MEC-12.en.md), [Q-MES-05](../problematiques/Q-MES-05.en.md), [Q-MES-07](../problematiques/Q-MES-07.en.md), [Q-MAT-03](../problematiques/Q-MAT-03.en.md) |
| P-MES-CAPTEURS | Sensors | Capteurs | Measure key position, hammer velocity, soundboard vibration. | Optical sensors, accelerometers, microphones, load cells. |  | [Q-MES-02](../problematiques/Q-MES-02.en.md), [Q-MES-03](../problematiques/Q-MES-03.en.md), [Q-MES-06](../problematiques/Q-MES-06.en.md), [Q-MEC-11](../problematiques/Q-MEC-11.en.md) |
| P-MES-HYGRO | Hygrometer and logger | Hygromètre et enregistreur | Follows humidity and temperature around the instrument. | Electronics. |  | [Q-ENV-01](../problematiques/Q-ENV-01.en.md), [Q-ENV-02](../problematiques/Q-ENV-02.en.md), [Q-ENV-04](../problematiques/Q-ENV-04.en.md) |
| P-MES-AIGUILLES | Voicing needles | Aiguilles à harmoniser | Needle the felt to soften it. | Steel. |  | [Q-MAR-02](../problematiques/Q-MAR-02.en.md) |
| P-MES-OUTILS-AXE | Bushing and centre pin tools | Outils de garniture et d'axe | Fit bushings, drive and size centre pins. | Steel, brass. |  | [Q-MEC-01](../problematiques/Q-MEC-01.en.md), [Q-MES-04](../problematiques/Q-MES-04.en.md) |

## Sources for the parts

- P-MES-POIDS (Key weights): [Igrec M., Pianos Inside Out, 2013, chapter 9 "Touch, Geometry, and Playability" (sample pages published by the author)](https://www.pianosinsideout.com/action.pdf); [Conklin H. A., Piano design factors: their influence on tone and acoustical performance, in Askenfelt A. (ed.), Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/conklin/conklin.html); [Stanwood D., Down Weight versus Equation Piano Key Balancing: Shifting the Paradigm, 2014 (refers to the Equation of Balance published in the Piano Technicians Journal, February 2000)](http://www.stanwoodpiano.com/june2014.pdf)
