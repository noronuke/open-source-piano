<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-CLA-02 · Key friction in the bushings

*[Version française](Q-CLA-02.md)*

| | |
|---|---|
| System | [Keyboard](../systemes/S-CLA.en.md) |
| Difficulty | ●●○○○ 2 (approachable) |
| Status | open |
| Skills | Tribology, Textiles and felts, Metrology and test protocols |

## The question

Which bushing and which fit give guidance without noise or wobble, with the least possible friction, and stable over time?

## Why it matters

Key friction adds to the perceived weight and varies with humidity; too much play and the key wobbles and knocks; too tight and it sticks.

## What is already known

Key bushings are made of wool cloth; they are adjusted by squeezing or swelling (steam) the cloth, and by turning the oval front rail pins. The pins are not bearings: they guide the key, which rocks on the balance rail, and the friction of the bushings on the pins adds directly to the pianist's effort (US patent 7,638,696). The total friction of an assembled note (key and action), half the difference between downweight and upweight, is 12 g in Igrec's example.

## Ways to start

- Compare wool cloth, synthetic felt, PTFE and printed sleeves on a friction bench
- Front rail pins with a controlled section and bushings of calibrated thickness
- CNC-machined mortises with tight tolerances to remove manual easing

## Calculations to do

Refer each friction to the finger through work: F_finger x travel at the finger = sum of (friction force x sliding distance) at each contact. At the front rail pin, the bushing slides over almost the whole key travel: its friction (2 mu N, N being the pinch on each side) passes almost entirely to the finger. At the balance pin, the bushing is almost on the rocking axis: for a bushing 15 mm above that axis and a key with a 250 mm front arm depressed by 10 mm, it slides about 15 x 10 / 250 = 0.6 mm, so its friction counts at the finger for only 0.6 / 10 = 6%. The coefficient mu of cloth on a nickel-plated pin is not published: to be measured (Q-MAT-02).

## Measurements to make

Friction of the key alone (without action) and assembled; side play at the front rail; repeat at 40% and 70% relative humidity.

## Parts concerned

- P-CLA-CHASSIS: Key frame (Châssis de clavier), see [Keyboard](../systemes/S-CLA.en.md)
- P-CLA-BARRE-BAL: Balance rail (Barre de balancier), see [Keyboard](../systemes/S-CLA.en.md)
- P-CLA-BARRES-GA: Front rail and back rail (Barre de guide et barre arrière), see [Keyboard](../systemes/S-CLA.en.md)
- P-CLA-POINTE-BAL: Balance pin (Pointe de balancier), see [Keyboard](../systemes/S-CLA.en.md)
- P-CLA-POINTE-GUI: Front rail pin (Pointe de guide), see [Keyboard](../systemes/S-CLA.en.md)
- P-CLA-GARN-MORT: Key bushing (Garniture de mortaise), see [Keyboard](../systemes/S-CLA.en.md)
- P-MEU-SOLE: Keybed (Sole (plateau de clavier)), see [Case and pedals](../systemes/S-MEU.en.md)

## Sources

- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2nd ed., Vestal Press, 1993
- Igrec M., Pianos Inside Out, 2013
- [Clark B., Reduced friction piano action pins, US patent 7,638,696, 2009](https://patents.google.com/patent/US7638696B2/en)
- [Igrec M., Pianos Inside Out, 2013, chapter 9 "Touch, Geometry, and Playability" (sample pages published by the author)](https://www.pianosinsideout.com/action.pdf)

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-CLA-02** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
