<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# S-MEC · Mécanique

*Action*

La chaîne de leviers entre la touche et le marteau : chevalet (bascule), échappement, noix ou rouleau, attrapes, étouffoirs. Deux familles : la mécanique de piano droit et la mécanique à répétition double du piano à queue.

[Retour à l'atlas](../README.md)

## Problématiques (12)

| Id | Titre | Difficulté | Compétences | Statut |
|---|---|---|---|---|
| [Q-MEC-07](../problematiques/Q-MEC-07.md) | Attrapes : saisir le marteau sans rebond | 2 | Dynamique et vibrations, Conception mécanique, Réglage et harmonisation | ouvert |
| [Q-MEC-08](../problematiques/Q-MEC-08.md) | Bruits parasites de la mécanique et du pédalier | 2 | Acoustique musicale, Tribologie, Réglage et harmonisation | ouvert |
| [Q-MEC-09](../problematiques/Q-MEC-09.md) | Ressorts : dimensionnement, dispersion et fatigue | 2 | Résistance des matériaux, Conception mécanique, Métallurgie et fonderie | ouvert |
| [Q-MEC-12](../problematiques/Q-MEC-12.md) | Mécanique d'étude imprimable (jalon 1) | 2 | CAO paramétrique, Impression 3D, Réglage et harmonisation, Métrologie et protocoles d'essai | en cours |
| [Q-MEC-01](../problematiques/Q-MEC-01.md) | Frottement des axes : drap, PTFE, roulements, flexures | 3 | Tribologie, Conception mécanique, Métrologie et protocoles d'essai, Impression 3D | ouvert |
| [Q-MEC-02](../problematiques/Q-MEC-02.md) | Géométrie et rapport de levier de la mécanique | 3 | Conception mécanique, CAO paramétrique, Calcul scientifique et programmation, Réglage et harmonisation | en cours |
| [Q-MEC-03](../problematiques/Q-MEC-03.md) | Échappement : géométrie, sortie et sensation | 3 | Conception mécanique, Dynamique et vibrations, Réglage et harmonisation | ouvert |
| [Q-MEC-06](../problematiques/Q-MEC-06.md) | Étouffoirs : étouffer vite et sans bruit | 3 | Acoustique musicale, Dynamique et vibrations, Textiles et feutres, Réglage et harmonisation | ouvert |
| [Q-MEC-10](../problematiques/Q-MEC-10.md) | Tolérances et dispersion sur 88 notes | 3 | Fabrication et usinage, Métrologie et protocoles d'essai, CAO paramétrique, Industrialisation et coûts | ouvert |
| [Q-MEC-04](../problematiques/Q-MEC-04.md) | Répétition double du piano à queue | 4 | Dynamique et vibrations, Conception mécanique, Réglage et harmonisation, Pratique pianistique | ouvert |
| [Q-MEC-05](../problematiques/Q-MEC-05.md) | Répétition de la mécanique de piano droit | 4 | Conception mécanique, Dynamique et vibrations, Pratique pianistique | ouvert |
| [Q-MEC-11](../problematiques/Q-MEC-11.md) | Modèle multicorps libre d'une note | 4 | Dynamique et vibrations, Calcul scientifique et programmation, Conception mécanique | ouvert |

## Pièces (40)

| Id | Pièce | English | Fonction | Matériaux actuels | Ordres de grandeur | Problématiques |
|---|---|---|---|---|---|---|
| P-MEC-BASCULE-D | Chevalet (bascule) de droit | Upright wippen | Levier qui reçoit la poussée du pilote et porte l'échappement et la cuillère. | Charme, érable, parfois matériau composite ou plastique moulé. | Masse à relever à la balance (Q-MES-07) : aucune valeur sourcée pour l'instant. | [Q-MEC-02](../problematiques/Q-MEC-02.md), [Q-MEC-05](../problematiques/Q-MEC-05.md), [Q-MEC-10](../problematiques/Q-MEC-10.md), [Q-MEC-12](../problematiques/Q-MEC-12.md), [Q-MAT-03](../problematiques/Q-MAT-03.md) |
| P-MEC-ECH-D | Échappement de droit | Upright jack | Pousse la noix puis s'échappe sous elle juste avant que le marteau touche la corde. | Charme ou érable. | La distance d'échappement se règle typiquement entre 1 et 3 mm de la corde, selon le diamètre des cordes, l'intervalle entre deux réglages et le goût du pianiste (Askenfelt et Jansson, sur un queue). | [Q-MEC-03](../problematiques/Q-MEC-03.md), [Q-MEC-05](../problematiques/Q-MEC-05.md) |
| P-MEC-RESS-ECH | Ressort d'échappement | Jack spring | Ramène l'échappement sous la noix. | Fil d'acier à ressort ou de laiton. |  | [Q-MEC-09](../problematiques/Q-MEC-09.md) |
| P-MEC-NOIX-D | Noix de droit | Upright hammer butt | Pièce qui pivote dans sa fourche et porte le manche du marteau ; reçoit l'échappement. | Charme ou érable, garnie de cuir et de feutre. |  | [Q-MEC-01](../problematiques/Q-MEC-01.md), [Q-MEC-03](../problematiques/Q-MEC-03.md), [Q-MAT-06](../problematiques/Q-MAT-06.md), [Q-MEC-12](../problematiques/Q-MEC-12.md), [Q-MES-07](../problematiques/Q-MES-07.md) |
| P-MEC-MANCHE | Manche de marteau | Hammer shank | Relie la noix (ou le rouleau) à la tête de marteau ; sa raideur influence le contact marteau-corde. | Charme ou érable, parfois fibre de carbone. | Sur un queue, le manche chargé de sa tête a un premier mode de flexion vers 50 Hz et un second vers 250 Hz (Askenfelt et Jansson), et un mode majeur vers 260 Hz une fois installé (Conklin). Diamètre : à relever. | [Q-MAR-04](../problematiques/Q-MAR-04.md), [Q-MEC-10](../problematiques/Q-MEC-10.md) |
| P-MEC-FOURCHE | Fourche | Flange | Palier en bois qui porte l'axe d'une pièce pivotante et se visse sur la barre de centres. | Charme ou érable, parfois plastique moulé. |  | [Q-MEC-01](../problematiques/Q-MEC-01.md), [Q-ENV-01](../problematiques/Q-ENV-01.md), [Q-MAT-03](../problematiques/Q-MAT-03.md) |
| P-MEC-AXE | Axe (centre) | Centre pin | Pivot des pièces de la mécanique, serré dans un côté, libre dans la garniture de l'autre. | Laiton nickelé ou maillechort. | De l'ordre de 1,2 mm : 0,048 pouce (1,22 mm) pour l'axe de la fourche de marteau décrite dans deux brevets (US 3 942 403, 1976 ; US 4 386 455, 1983). | [Q-MEC-01](../problematiques/Q-MEC-01.md), [Q-MEC-10](../problematiques/Q-MEC-10.md) |
| P-MEC-GARN-AXE | Garniture d'axe | Centre pin bushing | Drap enroulé dans le trou du palier : guide sans jeu et sans bruit, frottement maîtrisé. | Drap de laine ; essais historiques en PTFE. | Exemple d'un brevet : axe de 1,22 mm dans un trou de 2,71 mm garni de drap des deux côtés (US 4 386 455). Le frottement se mesure en grammes à une distance donnée de l'axe ; aucune valeur cible sourcée pour l'instant (Q-MEC-01). | [Q-MEC-01](../problematiques/Q-MEC-01.md), [Q-MAT-02](../problematiques/Q-MAT-02.md), [Q-ENV-01](../problematiques/Q-ENV-01.md) |
| P-MEC-BRIDE | Bride et fil de bride | Bridle strap and wire | Relie la noix au chevalet : aide le marteau à revenir. | Ruban de coton ou cuir, fil de laiton. |  | [Q-MEC-05](../problematiques/Q-MEC-05.md) |
| P-MEC-ATTRAPE-D | Attrape de droit | Upright catcher | Partie de la noix qui vient se faire saisir par la contre-attrape au retour du marteau. | Bois garni de cuir. |  | [Q-MEC-07](../problematiques/Q-MEC-07.md), [Q-MAT-06](../problematiques/Q-MAT-06.md) |
| P-MEC-CONTRE-ATT | Contre-attrape | Backcheck (upright) | Saisit l'attrape au retour pour éviter le rebond du marteau. | Bois garni de feutre et de cuir, sur fil de laiton. |  | [Q-MEC-07](../problematiques/Q-MEC-07.md), [Q-MEC-05](../problematiques/Q-MEC-05.md) |
| P-MEC-RESS-NOIX | Ressort de rappel de marteau | Butt spring | Ramène le marteau vers sa barre de repos ; propre au piano droit, où la pesanteur n'aide pas. | Fil d'acier à ressort. |  | [Q-MEC-05](../problematiques/Q-MEC-05.md), [Q-MEC-09](../problematiques/Q-MEC-09.md) |
| P-MEC-POUPEE-D | Poupée d'échappement de droit | Upright let-off button | Bouton réglable qui fait basculer l'échappement et fixe la distance d'échappement. | Bois et feutre sur vis. |  | [Q-MEC-03](../problematiques/Q-MEC-03.md), [Q-MES-04](../problematiques/Q-MES-04.md) |
| P-MEC-BARRE-REPOS | Barre de repos des marteaux | Hammer rail | Butée de repos des manches ; en droit, mobile pour la pédale douce. | Bois garni de feutre. |  | [Q-MEU-01](../problematiques/Q-MEU-01.md), [Q-MEC-08](../problematiques/Q-MEC-08.md) |
| P-MEC-BARRE-CENT | Barre de centres | Main action rail | Poutre qui porte les fourches de toute la mécanique. | Bois dur, souvent aluminium extrudé sur les mécaniques modernes. | Sa rectitude conditionne l'alignement des 88 notes ; la tolérance n'est pas publiée : à établir par la chaîne de cotes (Q-MEC-10). | [Q-MEC-10](../problematiques/Q-MEC-10.md), [Q-ENV-01](../problematiques/Q-ENV-01.md) |
| P-MEC-CONSOLES | Consoles de mécanique | Action brackets | Pièces qui positionnent la mécanique dans le piano. | Fonte ou aluminium. |  | [Q-MEC-10](../problematiques/Q-MEC-10.md) |
| P-MEC-CUILLER | Cuillère | Damper spoon | Partie du chevalet qui soulève le levier d'étouffoir. | Fil de laiton ou d'acier recourbé. |  | [Q-MEC-06](../problematiques/Q-MEC-06.md) |
| P-MEC-LEVIER-ETF | Levier d'étouffoir de droit | Upright damper lever | Porte la tête d'étouffoir et l'écarte de la corde. | Bois, axe et garniture comme les autres pièces. |  | [Q-MEC-06](../problematiques/Q-MEC-06.md), [Q-MEC-01](../problematiques/Q-MEC-01.md) |
| P-MEC-TETE-ETF | Tête d'étouffoir | Damper head (block) | Porte le feutre d'étouffoir et le presse sur la corde. | Bois. |  | [Q-MEC-06](../problematiques/Q-MEC-06.md) |
| P-MEC-FEUTRE-ETF | Feutre d'étouffoir | Damper felt | Arrête la vibration de la corde quand la touche remonte. | Feutre de laine, en coin ou plat selon la tessiture. |  | [Q-MEC-06](../problematiques/Q-MEC-06.md), [Q-MAT-02](../problematiques/Q-MAT-02.md) |
| P-MEC-RESS-ETF | Ressort d'étouffoir | Damper spring | Presse l'étouffoir de droit sur la corde. | Fil d'acier à ressort. |  | [Q-MEC-06](../problematiques/Q-MEC-06.md), [Q-MEC-09](../problematiques/Q-MEC-09.md) |
| P-MEC-BARRE-ETF | Barre de soulèvement des étouffoirs | Damper lift rail | Écarte tous les étouffoirs ensemble quand on enfonce la pédale forte. | Bois ou métal garni de feutre. |  | [Q-MEU-01](../problematiques/Q-MEU-01.md), [Q-MEC-08](../problematiques/Q-MEC-08.md) |
| P-MEC-BASCULE-Q | Chevalet à répétition double | Grand repetition wippen | Levier qui porte l'échappement et le levier de répétition ; coeur de la répétition rapide du piano à queue. | Charme ou érable, parfois composite. |  | [Q-MEC-02](../problematiques/Q-MEC-02.md), [Q-MEC-04](../problematiques/Q-MEC-04.md), [Q-MEC-10](../problematiques/Q-MEC-10.md), [Q-MEC-11](../problematiques/Q-MEC-11.md), [Q-MAT-05](../problematiques/Q-MAT-05.md) |
| P-MEC-LEVIER-REP | Levier de répétition | Repetition lever | Retient le rouleau après l'échappement pour permettre de rejouer avant que la touche ne remonte. | Charme ou érable. |  | [Q-MEC-04](../problematiques/Q-MEC-04.md) |
| P-MEC-RESS-REP | Ressort de répétition | Repetition spring | Soulève le levier de répétition ; sa force se règle. | Fil d'acier à ressort. |  | [Q-MEC-04](../problematiques/Q-MEC-04.md), [Q-MEC-09](../problematiques/Q-MEC-09.md) |
| P-MEC-ECH-Q | Échappement de queue | Grand jack | Pousse le rouleau puis s'échappe en butant sur la poupée. | Charme ou érable. |  | [Q-MEC-03](../problematiques/Q-MEC-03.md), [Q-MEC-04](../problematiques/Q-MEC-04.md) |
| P-MEC-ROULEAU | Rouleau | Knuckle | Cylindre garni de cuir et de feutre sous le manche ; reçoit l'échappement. | Bois, sous-feutre, peau. |  | [Q-MEC-03](../problematiques/Q-MEC-03.md), [Q-MAT-06](../problematiques/Q-MAT-06.md), [Q-MEC-01](../problematiques/Q-MEC-01.md) |
| P-MEC-FOURCHE-Q | Fourche de marteau de queue | Grand hammer flange | Palier du manche de marteau sur la barre de marteaux. | Charme ou érable, axe et garniture. |  | [Q-MEC-01](../problematiques/Q-MEC-01.md) |
| P-MEC-POUPEE-Q | Poupée d'échappement de queue | Grand let-off button | Fait basculer l'échappement à la bonne distance de la corde. | Bois et feutre sur vis. |  | [Q-MEC-03](../problematiques/Q-MEC-03.md), [Q-MES-04](../problematiques/Q-MES-04.md) |
| P-MEC-VIS-REP | Vis de chute (de répétition) | Drop screw | Règle la hauteur où le levier de répétition est arrêté (la « chute » du marteau). | Vis et feutre. |  | [Q-MEC-04](../problematiques/Q-MEC-04.md), [Q-MES-04](../problematiques/Q-MES-04.md) |
| P-MEC-ATTRAPE-Q | Attrape de queue | Grand backcheck | Bloc sur la touche qui saisit la queue du marteau au retour. | Bois garni de feutre et de cuir, sur fil. |  | [Q-MEC-07](../problematiques/Q-MEC-07.md) |
| P-MEC-REPOSE-MART | Repose-marteaux | Hammer rest rail | Barre garnie de feutre où reposent les manches au repos. | Bois et feutre. |  | [Q-MEC-08](../problematiques/Q-MEC-08.md) |
| P-MEC-ETF-Q | Levier d'étouffoir de queue | Grand damper underlever | Levier soulevé par l'arrière de la touche ; porte le fil et la tête d'étouffoir. | Bois, axe et garniture, plomb d'équilibrage. |  | [Q-MEC-06](../problematiques/Q-MEC-06.md), [Q-MEC-01](../problematiques/Q-MEC-01.md) |
| P-MEC-FIL-ETF | Fil et guide d'étouffoir de queue | Grand damper wire and guide rail | Relie le levier à la tête, guidé dans une barre garnie. | Fil de laiton, barre de bois garnie de drap. |  | [Q-MEC-06](../problematiques/Q-MEC-06.md), [Q-MEC-08](../problematiques/Q-MEC-08.md) |
| P-MEC-SOSTENUTO | Barre et onglets de pédale tonale | Sostenuto rod and tabs | Retient levés les étouffoirs des notes tenues au moment où l'on enfonce la pédale tonale. | Métal, bois, feutre. |  | [Q-MEU-02](../problematiques/Q-MEU-02.md) |
| P-MEC-BARRE-MART-Q | Barre de marteaux (queue) | Hammer flange rail | Barre de la mécanique de queue qui porte les fourches de marteau. | Bois dur ou aluminium. |  | [Q-MEC-10](../problematiques/Q-MEC-10.md), [Q-ENV-01](../problematiques/Q-ENV-01.md) |
| P-MEC-BARRE-CHEV-Q | Barre des chevalets (queue) | Wippen rail | Barre qui porte les fourches des chevalets à répétition. | Bois dur ou aluminium. |  | [Q-MEC-10](../problematiques/Q-MEC-10.md) |
| P-MEC-BARRE-POUPEES | Barre de poupées | Let-off rail | Barre qui porte les poupées d'échappement de toute la mécanique. | Bois dur. |  | [Q-MEC-03](../problematiques/Q-MEC-03.md), [Q-MES-04](../problematiques/Q-MES-04.md) |
| P-MEC-TIGE-PILOTE | Tige de pilote (anciens droits) | Sticker | Tige articulée entre la touche et le chevalet sur les pianos droits à clavier bas ou anciens. | Bois, garnitures de drap. |  | [Q-MEC-02](../problematiques/Q-MEC-02.md), [Q-MEC-08](../problematiques/Q-MEC-08.md) |
| P-MEC-PLOMB-ETF | Plomb de levier d'étouffoir (queue) | Damper underlever lead | Équilibre le levier d'étouffoir de queue pour régler la force d'étouffement et la charge sur la touche. | Plomb, laiton. |  | [Q-MEC-06](../problematiques/Q-MEC-06.md), [Q-CLA-01](../problematiques/Q-CLA-01.md) |

## Sources des pièces

- P-MEC-ECH-D (Échappement de droit) : [Askenfelt A., Jansson E. V., From touch to string vibrations, dans Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/askenflt/askenflt.html)
- P-MEC-MANCHE (Manche de marteau) : [Askenfelt A., Jansson E. V., From touch to string vibrations, dans Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/askenflt/askenflt.html) ; [Conklin H. A., Piano design factors: their influence on tone and acoustical performance, dans Askenfelt A. (dir.), Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/conklin/conklin.html)
- P-MEC-AXE (Axe (centre)) : [Pramberger J. J., Bushing for piano action, brevet US 3 942 403, 1976](https://patents.google.com/patent/US3942403A/en) ; [Drasche W. G., Bearings for piano action mechanism employing bushing cloth and method of fabricating same, brevet US 4 386 455, 1983](https://patents.google.com/patent/US4386455A/en)
- P-MEC-GARN-AXE (Garniture d'axe) : [Drasche W. G., Bearings for piano action mechanism employing bushing cloth and method of fabricating same, brevet US 4 386 455, 1983](https://patents.google.com/patent/US4386455A/en)
