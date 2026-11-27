<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# S-MEU · Meuble et pédalier

*Case and pedals*

*[English version](S-MEU.en.md)*

La caisse, le couvercle, le cylindre, les pieds, la lyre, les pédales et leur tringlerie : ce qui porte, protège et commande.

[Retour à l'atlas](../README.md)

## Problématiques (4)

| Id | Titre | Difficulté | Compétences | Statut |
|---|---|---|---|---|
| [Q-MEU-01](../problematiques/Q-MEU-01.md) | Pédales et tringlerie | 2 | Conception mécanique, Tribologie, Réglage et harmonisation | ouvert |
| [Q-MEU-02](../problematiques/Q-MEU-02.md) | Pédale tonale libre | 3 | Conception mécanique, Réglage et harmonisation, CAO paramétrique | ouvert |
| [Q-MEU-03](../problematiques/Q-MEU-03.md) | Meuble : poids, vibrations parasites et rayonnement | 3 | Acoustique musicale, Ébénisterie et lutherie, Calcul par éléments finis | ouvert |
| [Q-MEU-04](../problematiques/Q-MEU-04.md) | Piano démontable et transportable | 4 | Conception mécanique, Résistance des matériaux, Sécurité et normes, Industrialisation et coûts | ouvert |

## Pièces (14)

| Id | Pièce | English | Fonction | Matériaux actuels | Ordres de grandeur | Problématiques |
|---|---|---|---|---|---|---|
| P-MEU-CAISSE | Caisse (meuble) | Case | Habille, protège et porte l'instrument. | Panneaux plaqués, massif, aggloméré sur les pianos économiques. | Un petit droit pèse déjà de l'ordre de 136 kg et un queue de concert environ 480 kg (Wikipédia, Piano). Sur un grand queue moderne, la caisse seule peut peser 150 à 200 kg et la ceinture des meilleurs instruments a 80 à 90 mm d'épaisseur (Conklin). | [Q-MEU-03](../problematiques/Q-MEU-03.md), [Q-MAT-07](../problematiques/Q-MAT-07.md), [Q-MEU-04](../problematiques/Q-MEU-04.md) |
| P-MEU-COUVERCLE | Couvercle et béquille | Lid and lid prop | Couvre l'instrument ; sur le queue, réflecteur réglable par la béquille. | Panneau plaqué, charnière piano. |  | [Q-MEU-03](../problematiques/Q-MEU-03.md), [Q-CAD-05](../problematiques/Q-CAD-05.md) |
| P-MEU-CYLINDRE | Cylindre | Fallboard | Couvercle du clavier. | Bois plaqué, parfois freiné (fermeture lente). |  | [Q-CAD-05](../problematiques/Q-CAD-05.md) |
| P-MEU-PUPITRE | Pupitre | Music desk | Porte la partition. | Bois. |  | [Q-MEC-08](../problematiques/Q-MEC-08.md) |
| P-MEU-SOLE | Sole (plateau de clavier) | Keybed | Plateau sur lequel repose le châssis de clavier ; sa planéité conditionne le réglage. | Bois massif ou contreplaqué. |  | [Q-CLA-02](../problematiques/Q-CLA-02.md), [Q-ENV-01](../problematiques/Q-ENV-01.md) |
| P-MEU-PIEDS | Pieds et roulettes | Legs and casters | Portent l'instrument ; roulettes pour le déplacer sur de courtes distances. | Bois, laiton, roulettes métal ou caoutchouc. |  | [Q-CAD-05](../problematiques/Q-CAD-05.md) |
| P-MEU-PEDALES | Pédales | Pedals | Commandent les étouffoirs (forte), la douce et la tonale ou la sourdine. | Laiton ou fonte, axe et garniture. |  | [Q-MEU-01](../problematiques/Q-MEU-01.md), [Q-MEU-02](../problematiques/Q-MEU-02.md) |
| P-MEU-LYRE | Lyre | Pedal lyre | Porte les pédales du piano à queue et transmet leur mouvement vers le haut. | Bois, tiges métalliques. |  | [Q-MEU-01](../problematiques/Q-MEU-01.md) |
| P-MEU-TRINGLES | Tringles et leviers de pédale | Trapwork | Renvoient le mouvement de la pédale à la mécanique. | Bois, fil d'acier, feutre, cuir. |  | [Q-MEU-01](../problematiques/Q-MEU-01.md), [Q-MEC-08](../problematiques/Q-MEC-08.md) |
| P-MEU-RESS-PED | Ressorts de pédale | Pedal springs | Ramènent la pédale et équilibrent la charge des étouffoirs. | Ressorts d'acier (lame ou spirale). |  | [Q-MEU-01](../problematiques/Q-MEU-01.md), [Q-MEC-09](../problematiques/Q-MEC-09.md) |
| P-MEU-SOURDINE | Barre de sourdine (modérateur) | Practice (muffler) rail | Interpose une bande de feutre entre marteaux et cordes (piano droit) pour jouer doucement. | Bois et feutre. |  | [Q-MEU-01](../problematiques/Q-MEU-01.md) |
| P-MEU-PANNEAUX | Panneaux avant | Upper and lower panels | Ferment le piano droit devant la mécanique et les pédales ; jouent sur le rayonnement. | Bois plaqué. |  | [Q-MEU-03](../problematiques/Q-MEU-03.md) |
| P-MEU-CHARNIERES | Charnières | Hinges | Articulent couvercle, cylindre et pupitre. | Laiton. |  | [Q-MEC-08](../problematiques/Q-MEC-08.md) |
| P-MEU-UNACORDA | Déplacement du clavier (pédale douce de queue) | Keyboard shift (una corda) | Décale clavier et mécanique pour que le marteau frappe une corde de moins ou une autre zone du feutre. | Levier, ressort de rappel, butée réglable sur la sole. | Le décalage suffit pour que le marteau ne frappe plus que deux des trois cordes, sur une partie du feutre moins tassée ; les cordes modernes sont trop serrées pour un vrai jeu sur une seule corde (Wikipédia, Soft pedal). Valeur en millimètres : à relever. | [Q-MEU-01](../problematiques/Q-MEU-01.md), [Q-MAR-02](../problematiques/Q-MAR-02.md) |

## Sources des pièces

- P-MEU-CAISSE (Caisse (meuble)) : [Wikipédia (en), Piano](https://en.wikipedia.org/wiki/Piano) ; [Conklin H. A., Piano design factors: their influence on tone and acoustical performance, dans Askenfelt A. (dir.), Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/conklin/conklin.html)
- P-MEU-UNACORDA (Déplacement du clavier (pédale douce de queue)) : [Wikipédia (en), Soft pedal](https://en.wikipedia.org/wiki/Soft_pedal)
