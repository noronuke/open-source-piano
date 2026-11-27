<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-ENV-02 · Temperature and tuning

*[Version française](Q-ENV-02.md)*

| | |
|---|---|
| System | [Environment](../systemes/S-ENV.en.md) |
| Difficulty | ●●○○○ 2 (approachable) |
| Status | open |
| Skills | Musical acoustics, Strength of materials, Tuning |

## The question

Quantify the effect of temperature on tuning (expansion of strings, plate, soundboard) and derive design rules.

## Why it matters

A piano in a hall that warms up goes out of tune; understanding the effect of temperature helps design a plate and strings that compensate each other.

## What is already known

The steel of the strings and the cast iron of the plate have similar expansion: 11 to 13 x 10^-6 per kelvin for steel (Wikipedia, Thermal expansion), 10.8 x 10^-6 for grey cast iron (Engineering ToolBox); strings warm up faster than the plate (lights, audience), hence fast drifts.

## Ways to start

- Calculation of the drift as a function of string and plate temperatures
- Measurements in a hall with stage lights
- Effect of plate materials with different expansion (Q-CAD-02)

## Calculations to do

If the string warms by dT without the plate: dT_tension / T = - E alpha dT / sigma. Worked example with E = 207 GPa (ASTM A228), alpha = 12 x 10^-6 /K and sigma = 1,000 MPa: -0.25% of tension per kelvin, i.e. -0.12% in frequency, about -2.1 cents per kelvin. If string and plate warm together, the effect almost cancels, the two coefficients being close.

## Measurements to make

String and plate temperatures (thermocouples), tuning over time.

## Parts concerned

- P-MES-HYGRO: Hygrometer and logger (Hygromètre et enregistreur), see [Measurement, regulation and tooling](../systemes/S-MES.en.md)

## Sources

- Giordano N., Physics of the Piano, Oxford University Press, 2010
- [Wikipedia, Piano wire](https://en.wikipedia.org/wiki/Piano_wire)
- [Wikipedia, Thermal expansion](https://en.wikipedia.org/wiki/Thermal_expansion)
- [Engineering ToolBox, Linear thermal expansion coefficients of materials](https://www.engineeringtoolbox.com/linear-expansion-coefficients-d_95.html)

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-ENV-02** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
