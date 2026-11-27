<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-COR-08 · Corrosion et vieillissement des cordes

*[English version](Q-COR-08.en.md)*

| | |
|---|---|
| Système | [Cordes et accord](../systemes/S-COR.md) |
| Difficulté | ●●●○○ 3 (intermédiaire) |
| Statut | ouvert |
| Compétences | Métallurgie et fonderie, Acoustique musicale, Accord |

## La question

Comment la corrosion et la fatigue changent le son et la tenue des cordes, et quels traitements ou matériaux allongent leur vie ?

## Pourquoi ça compte

Les cordes rouillées cassent à l'accord et sonnent plus mal ; les cordes filées perdent leur brillance avec les années. Le remplacement est coûteux.

## Ce qu'on sait déjà

Le fil à piano est un acier à haute teneur en carbone, nu ou étamé, parfois nickelé ; les filées vieillissent par oxydation et encrassement du filage. Peu de mesures publiées sur l'évolution du son.

## Pistes pour commencer

- Vieillissement accéléré (brouillard salin, humidité) d'échantillons
- Mesurer B et la décroissance avant et après
- Revêtements et leur effet sur l'accord (frottement aux points de renvoi)

## Calculs à faire

Perte de section par corrosion et augmentation de la contrainte : sigma = 4T / (pi d^2) ; une perte de 2 % du diamètre augmente la contrainte d'environ 4 %.

## Mesures à faire

Diamètre, rupture en traction, spectre et décroissance de cordes vieillies.

## Pièces concernées

- P-COR-LISSE : Corde lisse (Plain string), voir [Cordes et accord](../systemes/S-COR.md)
- P-COR-FILEE : Corde filée (Wound string), voir [Cordes et accord](../systemes/S-COR.md)

## Sources

- [Wikipédia (en), Piano wire](https://en.wikipedia.org/wiki/Piano_wire)
- Conklin H. A., Design and tone in the mechanoacoustic piano. Part III: Piano strings and scale design, JASA 100, 1996

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-COR-08** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
