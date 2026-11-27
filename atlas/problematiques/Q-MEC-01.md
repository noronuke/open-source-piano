<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MEC-01 · Frottement des axes : drap, PTFE, roulements, flexures

*[English version](Q-MEC-01.en.md)*

| | |
|---|---|
| Système | [Mécanique](../systemes/S-MEC.md) |
| Difficulté | ●●●○○ 3 (intermédiaire) |
| Statut | ouvert |
| Compétences | Tribologie, Conception mécanique, Métrologie et protocoles d'essai, Impression 3D |

## La question

Quel pivot donne un frottement faible, régulier, silencieux et durable : drap de laine, PTFE, roulement miniature, pivot flexible (flexure) ?

## Pourquoi ça compte

Une mécanique compte plusieurs pivots par note, soit quelques centaines au total. Leur frottement s'ajoute au poids ressenti, doit être assez fort pour amortir et faire taire les pièces, assez faible pour ne pas freiner la répétition, et rester stable avec l'humidité.

## Ce qu'on sait déjà

Le standard est l'axe en laiton nickelé ou en maillechort dans une garniture de drap de laine. Un grand fabricant a monté des garnitures en PTFE sur ses pianos à queue de 1962 à 1983 : le PTFE, rigide et insensible à l'humidité, était serré dans du bois qui, lui, gonfle et se rétracte ; les mécaniques devenaient trop dures ou trop libres selon la saison et cliquetaient, et les pianos concernés ont été regarnis de drap (Barron 2006). Des brevets décrivent aussi des garnitures en drap enduit de fluoropolymère (US 4 386 455). Les pivots flexibles (flexures) et roulements miniatures sont connus en mécanique de précision mais très peu essayés dans le piano.

## Pistes pour commencer

- Banc de frottement d'axe : test du balancement libre (nombre d'oscillations) et couple mesuré
- Pivot flexible imprimé ou usiné (lame croisée), avec sa raideur de rappel comptée dans l'équilibre
- Douilles PTFE ou polymère chargé dans un palier en bois stabilisé ou en polymère
- Roulements miniatures sur les pièces lourdes (marteau) seulement

## Calculs à faire

Couple de frottement d'un palier : C = mu x N x r, r rayon de l'axe (0,61 mm pour un axe de 0,048 pouce, brevets US 3 942 403 et US 4 386 455). Le serrage dans le drap crée l'essentiel de N, pas le poids. Coefficient de frottement du PTFE sur acier poli : 0,05 à 0,10 (Wikipédia, Polytetrafluoroethylene) ; celui du drap de laine n'est pas publié, à mesurer (Q-MAT-02). Raideur angulaire d'une lame flexible en flexion pure : k = E b t^3 / (12 L) par lame, en N.m par radian.

## Mesures à faire

Couple de frottement de chaque type de pivot (grammes au bout de la pièce), évolution avec 1 million de cycles et entre 30 et 80 % d'humidité, bruit au retour.

## Pièces concernées

- P-CLA-PILOTE : Pilote (vis de réglage) (Capstan), voir [Clavier](../systemes/S-CLA.md)
- P-MEC-NOIX-D : Noix de droit (Upright hammer butt), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-FOURCHE : Fourche (Flange), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-AXE : Axe (centre) (Centre pin), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-GARN-AXE : Garniture d'axe (Centre pin bushing), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-LEVIER-ETF : Levier d'étouffoir de droit (Upright damper lever), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-ROULEAU : Rouleau (Knuckle), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-FOURCHE-Q : Fourche de marteau de queue (Grand hammer flange), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-ETF-Q : Levier d'étouffoir de queue (Grand damper underlever), voir [Mécanique](../systemes/S-MEC.md)
- P-MAT-DRAP : Drap de garniture (Bushing cloth), voir [Matériaux et procédés](../systemes/S-MAT.md)
- P-MES-OUTILS-AXE : Outils de garniture et d'axe (Bushing and centre pin tools), voir [Mesure, réglage et outillage](../systemes/S-MES.md)

## Sources

- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2e éd., Vestal Press, 1993
- Igrec M., Pianos Inside Out, 2013
- [Wikipédia (en), Polytetrafluoroethylene](https://en.wikipedia.org/wiki/Polytetrafluoroethylene)
- [Wikipédia (en), Flexure bearing](https://en.wikipedia.org/wiki/Flexure_bearing)
- Barron J., Piano: The Making of a Steinway Concert Grand, Holt, 2006, p. 160-161
- [Wikipédia (en), Steinway & Sons (garnitures en PTFE de 1962 à 1983, d'après Barron 2006)](https://en.wikipedia.org/wiki/Steinway_%26_Sons)
- [Pramberger J. J., Bushing for piano action, brevet US 3 942 403, 1976](https://patents.google.com/patent/US3942403A/en)
- [Drasche W. G., Bearings for piano action mechanism employing bushing cloth and method of fabricating same, brevet US 4 386 455, 1983](https://patents.google.com/patent/US4386455A/en)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-MEC-01** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
