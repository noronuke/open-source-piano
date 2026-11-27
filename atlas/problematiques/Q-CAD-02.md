<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-CAD-02 · Alternatives à la fonte

*[English version](Q-CAD-02.en.md)*

| | |
|---|---|
| Système | [Cadre et structure](../systemes/S-CAD.md) |
| Difficulté | ●●●●● 5 (recherche) |
| Statut | ouvert |
| Compétences | Résistance des matériaux, Calcul par éléments finis, Métallurgie et fonderie, Fabrication et usinage, Sécurité et normes |

## La question

Acier soudé, aluminium, bois lamellé, composites : quel cadre sans fonderie, rigide, sûr, fabricable en atelier ?

## Pourquoi ça compte

La fonderie demande des moules, une installation et des volumes que peu d'ateliers ont. Un cadre fabricable en atelier ouvrirait le projet à la petite série.

## Ce qu'on sait déjà

Quelques fabricants et prototypes ont utilisé des cadres en acier, en aluminium ou des structures composites ; la fonte domine grâce à son amortissement et sa facilité de moulage. Les publications ouvertes sont rares.

## Pistes pour commencer

- Cadre en acier mécano-soudé ou en tôles découpées laser et boulonnées
- Structure mixte bois lamellé et tirants d'acier
- Comparer par éléments finis raideur, masse, coût, amortissement

## Calculs à faire

Raideur spécifique E / rho : acier (200 GPa, 7 900 kg/m3) et alliage d'aluminium 6061 (68 GPa, 2 700 kg/m3) autour de 25 MN.m/kg (Wikipédia, Specific modulus) ; fonte grise de 9 à 21 MN.m/kg (E de 69 à 145 GPa selon la classe, Wikipédia, Gray iron ; densité des fontes de 6 800 à 7 800 kg/m3, Engineering ToolBox). La fonte compense par la forme (sections épaisses moulées) et son amortissement : la différence se fait sur la forme, les assemblages et l'amortissement.

## Mesures à faire

Flèche sous tension, stabilité d'accord, amortissement par impact.

## Pièces concernées

- P-CAD-CADRE : Cadre en fonte (Cast-iron plate), voir [Cadre et structure](../systemes/S-CAD.md)

## Sources

- Conklin H. A., Design and tone in the mechanoacoustic piano. Part II: Piano structure, JASA 100, 1996
- [Wikipédia (en), Cast iron](https://en.wikipedia.org/wiki/Cast_iron)
- [Wikipédia (en), Specific modulus](https://en.wikipedia.org/wiki/Specific_modulus)
- [Wikipédia (en), Gray iron (classes ASTM A48, d'après Schweitzer 2003)](https://en.wikipedia.org/wiki/Gray_iron)
- [Engineering ToolBox, Metals and alloys: densities](https://www.engineeringtoolbox.com/metal-alloys-densities-d_50.html)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-CAD-02** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
