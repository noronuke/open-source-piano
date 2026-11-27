<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MES-06 · Logiciel libre d'analyse d'accord et d'inharmonicité

*[English version](Q-MES-06.en.md)*

| | |
|---|---|
| Système | [Mesure, réglage et outillage](../systemes/S-MES.md) |
| Difficulté | ●●○○○ 2 (abordable) |
| Statut | ouvert |
| Compétences | Calcul scientifique et programmation, Acoustique musicale, Accord |

## La question

Mesurer avec un logiciel libre les partiels, l'inharmonicité B, la décroissance et l'écart d'accord de chaque note, à partir d'un simple enregistrement.

## Pourquoi ça compte

Mesurer l'inharmonicité, la décroissance et l'accord de chaque note est la base de presque toutes les comparaisons. Un outil libre rend les mesures comparables entre ateliers.

## Ce qu'on sait déjà

Les accordeurs électroniques mesurent B et les partiels ; les méthodes de mesure de l'inharmonicité sont publiées (Fletcher, Galembo et Askenfelt). Peu d'outils libres sont dédiés au piano.

## Pistes pour commencer

- Script Python : transformée de Fourier, détection des partiels, ajustement de fn = n f1 racine(1 + B n^2)
- Mesure de la double décroissance (Q-COR-06)
- Format de résultats commun pour la campagne de mesures

## Calculs à faire

Ajustement par moindres carrés de (fn / n)^2 = f1^2 (1 + B n^2) : droite en fonction de n^2, de pente f1^2 B.

## Mesures à faire

Enregistrements de chaque note dans des conditions décrites (micro, distance, vitesse de frappe).

## Pièces concernées

- P-COR-LISSE : Corde lisse (Plain string), voir [Cordes et accord](../systemes/S-COR.md)
- P-COR-FILEE : Corde filée (Wound string), voir [Cordes et accord](../systemes/S-COR.md)
- P-MES-CAPTEURS : Capteurs (Sensors), voir [Mesure, réglage et outillage](../systemes/S-MES.md)

## Sources

- Fletcher H., Normal vibration frequencies of a stiff piano string, JASA 36, 1964
- [Wikipédia (en), Inharmonicity](https://en.wikipedia.org/wiki/Inharmonicity)
- Galembo A., Askenfelt A., Signal representation and estimation of spectral parameters by inharmonic comb filters with application to the piano, IEEE Trans. Speech and Audio Processing 7, 1999

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-MES-06** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
