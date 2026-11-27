<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MES-06 · Free software for tuning and inharmonicity analysis

*[Version française](Q-MES-06.md)*

| | |
|---|---|
| System | [Measurement, regulation and tooling](../systemes/S-MES.en.md) |
| Difficulty | ●●○○○ 2 (approachable) |
| Status | open |
| Skills | Scientific computing and programming, Musical acoustics, Tuning |

## The question

Measure with free software the partials, the inharmonicity B, the decay and the tuning deviation of each note, from a simple recording.

## Why it matters

Measuring the inharmonicity, decay and tuning of each note is the basis of almost every comparison. A free tool makes measurements comparable between workshops.

## What is already known

Electronic tuners measure B and the partials; methods for measuring inharmonicity are published (Fletcher, Galembo and Askenfelt). Few free tools are dedicated to the piano.

## Ways to start

- Python script: Fourier transform, partial detection, fit of fn = n f1 sqrt(1 + B n^2)
- Measurement of the double decay (Q-COR-06)
- Common results format for the measurement campaign

## Calculations to do

Least-squares fit of (fn / n)^2 = f1^2 (1 + B n^2): a straight line versus n^2, of slope f1^2 B.

## Measurements to make

Recordings of each note under described conditions (microphone, distance, striking velocity).

## Parts concerned

- P-COR-LISSE: Plain string (Corde lisse), see [Strings and tuning](../systemes/S-COR.en.md)
- P-COR-FILEE: Wound string (Corde filée), see [Strings and tuning](../systemes/S-COR.en.md)
- P-MES-CAPTEURS: Sensors (Capteurs), see [Measurement, regulation and tooling](../systemes/S-MES.en.md)

## Sources

- Fletcher H., Normal vibration frequencies of a stiff piano string, JASA 36, 1964
- [Wikipedia, Inharmonicity](https://en.wikipedia.org/wiki/Inharmonicity)
- Galembo A., Askenfelt A., Signal representation and estimation of spectral parameters by inharmonic comb filters with application to the piano, IEEE Trans. Speech and Audio Processing 7, 1999

## Getting started

Open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting **Q-MES-06** in the title: say what you are going to try, then share your calculations and measurements. A value marked « à relever » or « à mesurer » (to be measured) is waiting for a measurement: a good first contribution.

[Back to the atlas](../README.en.md)
