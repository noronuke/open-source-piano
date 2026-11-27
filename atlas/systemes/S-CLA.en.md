<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# S-CLA · Keyboard

*Clavier*

*[Version française](S-CLA.md)*

The keys, first-class levers that receive the finger: their wood, their leads, their bushings, and the frame that carries them. This is where touch is born: weight, inertia, friction.

[Back to the atlas](../README.en.md)

## Problems (5)

| Id | Title | Difficulty | Skills | Status |
|---|---|---|---|---|
| [Q-CLA-01](../problematiques/Q-CLA-01.en.md) | Key weight scatter and balancing | 2 | Mechanical design, Regulation and voicing, Scientific computing and programming, Metrology and test protocols | open |
| [Q-CLA-02](../problematiques/Q-CLA-02.en.md) | Key friction in the bushings | 2 | Tribology, Textiles and felts, Metrology and test protocols | open |
| [Q-CLA-04](../problematiques/Q-CLA-04.en.md) | Key stiffness and material | 2 | Strength of materials, Wood science, Materials science | open |
| [Q-CLA-05](../problematiques/Q-CLA-05.en.md) | Keyboards with narrower keys | 2 | Mechanical design, Parametric CAD, Piano playing | open |
| [Q-CLA-03](../problematiques/Q-CLA-03.en.md) | Key inertia: leads or springs | 3 | Dynamics and vibration, Mechanical design, Piano playing | open |

## Parts (15)

| Id | Part | Français | Function | Current materials | Orders of magnitude | Problems |
|---|---|---|---|---|---|---|
| P-CLA-TOUCHE | Key | Touche | First-class lever that transmits the finger's stroke to the capstan of the action. | Spruce, basswood or pine, sometimes engineered wood; grand piano keys are longer than upright keys. | Key dip of the white keys from 9.5 to 11 mm on a modern piano (Igrec). Front segment, from the balance point to the measurement point 13 mm from the front edge: 200 to 250 mm in Igrec's examples; the total length is still to be measured (Q-MES-07). | [Q-CLA-01](../problematiques/Q-CLA-01.en.md), [Q-CLA-03](../problematiques/Q-CLA-03.en.md), [Q-CLA-04](../problematiques/Q-CLA-04.en.md), [Q-ENV-01](../problematiques/Q-ENV-01.en.md), [Q-CLA-05](../problematiques/Q-CLA-05.en.md), [Q-MAT-05](../problematiques/Q-MAT-05.en.md) |
| P-CLA-PLAQUAGE | Keytop | Plaquage de touche | Surface touched by the finger on the white keys. | Formerly ivory (now banned), today acrylic, ivory-like resins, bone. | Thickness to be measured with calipers (with and without the key front): no sourced value yet. | [Q-MAT-07](../problematiques/Q-MAT-07.en.md) |
| P-CLA-DIESE | Sharp (accidental) | Feinte (dièse) | Black key, raised, glued onto the key. | Formerly ebony, today stained wood or plastic. | Stands 12.0 to 12.7 mm above the white key, so as to stay above it when it is depressed (Igrec). | [Q-CLA-01](../problematiques/Q-CLA-01.en.md) |
| P-CLA-PLOMB | Key lead | Plomb de touche | Mass inserted in the key to set the downweight and the inertia. | Lead (toxic, being phased out), brass, steel, tungsten. | A half-inch (12.7 mm) lead weighs about 14 g. On a well-proportioned grand action: no more than five leads in the bass, three in the middle, one or none in the treble; a concert grand with heavy hammers may have five or six in the lowest bass (Igrec). There are more in the bass because the hammers are heavier there (Conklin). | [Q-CLA-01](../problematiques/Q-CLA-01.en.md), [Q-CLA-03](../problematiques/Q-CLA-03.en.md), [Q-MAT-07](../problematiques/Q-MAT-07.en.md) |
| P-CLA-CHASSIS | Key frame | Châssis de clavier | Frame carrying the balance, front and back rails. | Beech, maple or softwood, sometimes aluminium. | Must bear on the keybed over its whole width; the required flatness is not published: it follows from the tolerance chain (Q-MEC-10) and is checked with a straightedge and shims. | [Q-CLA-02](../problematiques/Q-CLA-02.en.md), [Q-ENV-01](../problematiques/Q-ENV-01.en.md), [Q-MAT-05](../problematiques/Q-MAT-05.en.md), [Q-CLA-05](../problematiques/Q-CLA-05.en.md) |
| P-CLA-BARRE-BAL | Balance rail | Barre de balancier | Rail of the key frame holding the balance pins; each key rocks on it as a lever. Its position relative to the capstan sets the leverage of the key. | Wood; felt and paper punchings under each key (see P-CLA-RONDELLES). | The balance hole of the key is slightly conical along the key, so that it can rock without side play (US patent 4,685,371). | [Q-CLA-01](../problematiques/Q-CLA-01.en.md), [Q-CLA-02](../problematiques/Q-CLA-02.en.md), [Q-MEC-10](../problematiques/Q-MEC-10.en.md) |
| P-CLA-BARRES-GA | Front rail and back rail | Barre de guide et barre arrière | The two other rails of the key frame that carry the keys: the front rail holds the front rail pins and the felt that stops the key at the end of its travel; the back rail holds the cloth on which the key rests. | Wood or metal depending on the rail; covered with felt or cloth (see P-CLA-FEUTRE-AV and P-CLA-FEUTRE-AR). |  | [Q-CLA-02](../problematiques/Q-CLA-02.en.md), [Q-MES-04](../problematiques/Q-MES-04.en.md), [Q-ENV-01](../problematiques/Q-ENV-01.en.md) |
| P-CLA-POINTE-BAL | Balance pin | Pointe de balancier | Pivot of the key, fixed in the balance rail. | Nickel-plated brass or soft steel (US patent 7,638,696). | Common diameter 3.5 mm in Europe and 3.71 mm in the United States, 4.12 mm on older pianos of one major maker; lengths of 54 and 67 mm (US patent 7,638,696). | [Q-CLA-02](../problematiques/Q-CLA-02.en.md) |
| P-CLA-POINTE-GUI | Front rail pin | Pointe de guide | Side guide for the front of the key. | Nickel-plated steel, oval section to adjust the fit. | The fit is adjusted by turning the oval pin in its bushing; no sourced clearance value yet (to be measured, Q-CLA-02). | [Q-CLA-02](../problematiques/Q-CLA-02.en.md) |
| P-CLA-GARN-MORT | Key bushing | Garniture de mortaise | Cloth glued in the balance and front rail mortises: guidance without play, without noise, with little friction. | Woven and felted wool cloth. | The total friction of a note (key and action) is half the difference between downweight and upweight: 12 g in Igrec's example (48 g and 24 g). The share of the key bushings is measured on the key alone (Q-CLA-02). Cloth thickness: to be measured. | [Q-CLA-02](../problematiques/Q-CLA-02.en.md), [Q-MAT-02](../problematiques/Q-MAT-02.en.md), [Q-ENV-01](../problematiques/Q-ENV-01.en.md) |
| P-CLA-RONDELLES | Balance and front rail punchings | Rondelles de balancier et de guide | Felt and paper shims that set the level and the dip of the keys. | Wool felt, paper, card. | Thicknesses from 0.1 mm to a few millimetres. | [Q-MES-04](../problematiques/Q-MES-04.en.md), [Q-MAT-02](../problematiques/Q-MAT-02.en.md) |
| P-CLA-PILOTE | Capstan | Pilote (vis de réglage) | Round-headed screw that pushes the wippen of the action; sets the lost motion between key and action. | Brass, sometimes on a wooden dowel (forked capstan of old uprights). | Sliding contact under the wippen cloth; its position sets the leverage of the key. | [Q-MEC-02](../problematiques/Q-MEC-02.en.md), [Q-MEC-01](../problematiques/Q-MEC-01.en.md) |
| P-CLA-FEUTRE-AR | Back rail cloth | Drap de barre arrière | Cushions the return of the key and sets its rest position. | Wool felt or cloth. | A few millimetres thick. | [Q-MEC-08](../problematiques/Q-MEC-08.en.md), [Q-MAT-02](../problematiques/Q-MAT-02.en.md) |
| P-CLA-FEUTRE-AV | Front rail felt | Feutre de barre de guide | End stop of the key travel; sets the key dip. | Wool felt. | Sets the key dip of about 10 mm. | [Q-MES-04](../problematiques/Q-MES-04.en.md) |
| P-CLA-BAGUETTE | Key slip and cheek blocks | Baguette de clavier et joues | Trim that holds and covers the keyboard at the front and on the sides. | Solid or veneered wood. |  | [Q-MEU-03](../problematiques/Q-MEU-03.en.md) |

## Sources for the parts

- P-CLA-TOUCHE (Key): [Igrec M., Pianos Inside Out, 2013, chapter 9 "Touch, Geometry, and Playability" (sample pages published by the author)](https://www.pianosinsideout.com/action.pdf)
- P-CLA-DIESE (Sharp (accidental)): [Igrec M., Pianos Inside Out, 2013, chapter 9 "Touch, Geometry, and Playability" (sample pages published by the author)](https://www.pianosinsideout.com/action.pdf)
- P-CLA-PLOMB (Key lead): [Igrec M., Pianos Inside Out, 2013, chapter 9 "Touch, Geometry, and Playability" (sample pages published by the author)](https://www.pianosinsideout.com/action.pdf); [Conklin H. A., Piano design factors: their influence on tone and acoustical performance, in Askenfelt A. (ed.), Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/conklin/conklin.html)
- P-CLA-BARRE-BAL (Balance rail): [Levinson G. M., Grand piano action, US patent 4,685,371, 1987 (full description of one grand piano note)](https://patents.google.com/patent/US4685371A/en)
- P-CLA-BARRES-GA (Front rail and back rail): [Levinson G. M., Grand piano action, US patent 4,685,371, 1987 (full description of one grand piano note)](https://patents.google.com/patent/US4685371A/en)
- P-CLA-POINTE-BAL (Balance pin): [Clark B., Reduced friction piano action pins, US patent 7,638,696, 2009](https://patents.google.com/patent/US7638696B2/en)
- P-CLA-GARN-MORT (Key bushing): [Igrec M., Pianos Inside Out, 2013, chapter 9 "Touch, Geometry, and Playability" (sample pages published by the author)](https://www.pianosinsideout.com/action.pdf)
- P-CLA-PILOTE (Capstan): [Levinson G. M., Grand piano action, US patent 4,685,371, 1987 (full description of one grand piano note)](https://patents.google.com/patent/US4685371A/en)
