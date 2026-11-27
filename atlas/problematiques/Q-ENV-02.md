<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-ENV-02 · Température et accord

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

Acier des cordes et fonte du cadre ont des dilatations voisines (de l'ordre de 11 à 12 x 10^-6 par kelvin) ; les cordes chauffent plus vite que le cadre (lumière, public), d'où des dérives rapides.

## Pistes pour commencer

- Calcul de la dérive selon les températures de corde et de cadre
- Mesures en salle avec projecteurs
- Effet de matériaux de cadre à dilatation différente (Q-CAD-02)

## Calculs à faire

Si la corde chauffe de dT sans le cadre : dT_tension / T = - E alpha dT / sigma. Avec E = 200 GPa, alpha = 12 x 10^-6 /K, sigma = 1000 MPa : -0,24 % par kelvin, soit environ -0,12 % de fréquence, de l'ordre de -2 cents par kelvin, à vérifier.

## Mesures à faire

Températures de corde et de cadre (thermocouples), accord dans le temps.

## Pièces concernées

- P-MES-HYGRO : Hygromètre et enregistreur (Hygrometer and logger), voir [Mesure, réglage et outillage](../systemes/S-MES.md)

## Sources

- Giordano N., Physics of the Piano, Oxford University Press, 2010
- [Wikipédia (en), Piano wire](https://en.wikipedia.org/wiki/Piano_wire)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-ENV-02** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Un chiffre marqué « à vérifier » attend une source ou une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
