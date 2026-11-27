<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-CLA-03 · Key inertia: leads or springs

*[Version française](Q-CLA-03.md)*

| | |
|---|---|
| System | [Keyboard](../systemes/S-CLA.en.md) |
| Difficulty | ●●●○○ 3 (intermediate) |
| Status | open |
| Skills | Dynamics and vibration, Mechanical design, Piano playing |

## The question

Can keys be lightened (less lead) without losing control of fast playing and pianissimo, for example with assist springs or a different distribution of masses?

## Why it matters

Leads increase inertia: the key resists fast playing more than its static weight suggests. Assist springs exist, but their effect on the dynamic feel is debated.

## What is already known

Askenfelt and Jansson measured key and hammer motion: at high dynamics, inertia dominates the force at the finger. Stanwood recalls Ortmann's orders of magnitude: the minimum force at the finger goes from about 80 g in pianissimo to 280 g in mezzo forte and 900 g or more in fortissimo, and 70 to 80% of the effort goes into throwing the hammer. Leads balance the hammer statically, not dynamically (Conklin). Makers have proposed springs or magnets to reduce lead: a spring-assisted wippen allows one or two leads per key to be removed (Igrec); multibody models (Hirschkorn, McPhee, Birkett) make it possible to compare solutions.

## Ways to start

- One-degree-of-freedom dynamic model of key and hammer, then multibody
- Compare static and dynamic feel at equal mass: lead at the front, lead at the back, spring
- Blind tests with pianists on a one-note bench

## Calculations to do

Inertia referred to the finger: I_eq = sum(m_i x (r_i / r_finger)^2) (masses and arms referred to the balance rail, the hammer with the square of the leverage). The hammer counts for about 25 to 36 times its mass if the leverage is 5 to 6 (Stanwood finds an average ratio of 6.0 on one measured piano).

## Measurements to make

Force at the finger versus time for fast key strokes (force sensor), hammer velocity at impact.

## Parts concerned

- P-CLA-TOUCHE: Key (Touche), see [Keyboard](../systemes/S-CLA.en.md)
- P-CLA-PLOMB: Key lead (Plomb de touche), see [Keyboard](../systemes/S-CLA.en.md)
- P-MEC-RESS-AIDE: Wippen assist spring (Ressort d'aide du chevalet), see [Action](../systemes/S-MEC.en.md)

## Sources

- Askenfelt A., Jansson E. V., From touch to string vibrations. II: The motion of the key and hammer, JASA 90, 1991
- Hirschkorn M., McPhee J., Birkett S., Dynamic modeling and experimental testing of a piano action mechanism, ASME J. Computational and Nonlinear Dynamics 1, 2006
- [Stanwood D., Down Weight versus Equation Piano Key Balancing: Shifting the Paradigm, 2014 (refers to the Equation of Balance published in the Piano Technicians Journal, February 2000)](http://www.stanwoodpiano.com/june2014.pdf)
- [Conklin H. A., Piano design factors: their influence on tone and acoustical performance, in Askenfelt A. (ed.), Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/conklin/conklin.html)
- [Igrec M., Pianos Inside Out, 2013, chapter 9 "Touch, Geometry, and Playability" (sample pages published by the author)](https://www.pianosinsideout.com/action.pdf)

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-CLA-03** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
