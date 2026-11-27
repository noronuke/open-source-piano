<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-CAD-01 · Charge des cordes sur le cadre

*[English version](Q-CAD-01.en.md)*

| | |
|---|---|
| Système | [Cadre et structure](../systemes/S-CAD.md) |
| Difficulté | ●●●○○ 3 (intermédiaire) |
| Statut | ouvert |
| Compétences | Résistance des matériaux, Calcul par éléments finis, Sécurité et normes |

## La question

Calculer la charge totale et sa répartition, les contraintes dans le cadre et ses déformations, avec un coefficient de sécurité justifié.

## Pourquoi ça compte

Le cadre tient la tension de toutes les cordes, de l'ordre de 20 tonnes-force sur un grand piano. Il doit être assez raide pour que l'accord ne bouge pas et assez résistant pour ne jamais rompre.

## Ce qu'on sait déjà

Cadres en fonte grise depuis le XIXe siècle. Les calculs des fabricants ne sont pas publiés ; Conklin (partie II) en décrit les principes.

## Pistes pour commencer

- Tableur libre de la tension totale à partir du plan de cordes (Q-COR-01)
- Modèle éléments finis d'un cadre simplifié, contraintes et flèches
- Mesure des déformations d'un cadre réel lors de la mise en tension (jauges)

## Calculs à faire

Charge totale = somme des tensions de toutes les cordes : environ 210 kN (21 tonnes-force) pour un queue de concert de 274 cm, soit une tension moyenne d'environ 830 N (Conklin) ; plus de 20 tonnes pour un grand queue moderne (Wikipédia, Piano, d'après Fletcher et Rossing). Fonte grise : résistance à la traction de 152 MPa (classe 20) à 431 MPa (classe 60) selon la norme ASTM A48, matériau fragile, module E de 69 à 145 GPa (Wikipédia, Gray iron, d'après Schweitzer) ; le coefficient de sécurité est à justifier par le calcul et l'essai.

## Mesures à faire

Tensions calculées, déformations mesurées du cadre et du sommier lors de la montée en tension.

## Pièces concernées

- P-COR-POINTE-ACC : Pointe d'accroche (Hitch pin), voir [Cordes et accord](../systemes/S-COR.md)
- P-CAD-CADRE : Cadre en fonte (Cast-iron plate), voir [Cadre et structure](../systemes/S-CAD.md)
- P-CAD-BOULONS : Boulons de cadre et vis de nez (Plate bolts and nose bolts), voir [Cadre et structure](../systemes/S-CAD.md)

## Sources

- Conklin H. A., Design and tone in the mechanoacoustic piano. Part II: Piano structure, JASA 100, 1996
- Giordano N., Physics of the Piano, Oxford University Press, 2010
- [Wikipédia (en), Cast iron](https://en.wikipedia.org/wiki/Cast_iron)
- [Conklin H. A., Piano design factors: their influence on tone and acoustical performance, dans Askenfelt A. (dir.), Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/conklin/conklin.html)
- [Wikipédia (en), Piano](https://en.wikipedia.org/wiki/Piano)
- [Wikipédia (en), Gray iron (classes ASTM A48, d'après Schweitzer 2003)](https://en.wikipedia.org/wiki/Gray_iron)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-CAD-01** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
