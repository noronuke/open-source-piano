<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-ENV-02 · Température et accord

*[English version](Q-ENV-02.en.md)*

| | |
|---|---|
| Système | [Environnement](../systemes/S-ENV.md) |
| Difficulté | ●●○○○ 2 (abordable) |
| Statut | ouvert |
| Compétences | Acoustique musicale, Résistance des matériaux, Accord |

## La question

Chiffrer l'effet de la température sur l'accord (dilatations des cordes, du cadre, de la table) et en tirer des règles de conception.

## Pourquoi ça compte

Un piano dans une salle qui chauffe se désaccorde ; comprendre l'effet de la température aide à concevoir un cadre et des cordes qui se compensent.

## Ce qu'on sait déjà

Acier des cordes et fonte du cadre ont des dilatations voisines : 11 à 13 x 10^-6 par kelvin pour l'acier (Wikipédia, Thermal expansion), 10,8 x 10^-6 pour la fonte grise (Engineering ToolBox) ; les cordes chauffent plus vite que le cadre (lumière, public), d'où des dérives rapides.

## Pistes pour commencer

- Calcul de la dérive selon les températures de corde et de cadre
- Mesures en salle avec projecteurs
- Effet de matériaux de cadre à dilatation différente (Q-CAD-02)

## Calculs à faire

Si la corde chauffe de dT sans le cadre : dT_tension / T = - E alpha dT / sigma. Exemple calculé avec E = 207 GPa (ASTM A228), alpha = 12 x 10^-6 /K et sigma = 1 000 MPa : -0,25 % de tension par kelvin, soit -0,12 % de fréquence, environ -2,1 cents par kelvin. Si corde et cadre chauffent ensemble, l'effet se compense presque, les deux coefficients étant voisins.

## Mesures à faire

Températures de corde et de cadre (thermocouples), accord dans le temps.

## Pièces concernées

- P-MES-HYGRO : Hygromètre et enregistreur (Hygrometer and logger), voir [Mesure, réglage et outillage](../systemes/S-MES.md)

## Sources

- Giordano N., Physics of the Piano, Oxford University Press, 2010
- [Wikipédia (en), Piano wire](https://en.wikipedia.org/wiki/Piano_wire)
- [Wikipédia (en), Thermal expansion](https://en.wikipedia.org/wiki/Thermal_expansion)
- [Engineering ToolBox, Linear thermal expansion coefficients of materials](https://www.engineeringtoolbox.com/linear-expansion-coefficients-d_95.html)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-ENV-02** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
