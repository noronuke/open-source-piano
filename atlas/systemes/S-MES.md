<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# S-MES · Mesure, réglage et outillage

*Measurement, regulation and tooling*

*[English version](S-MES.en.md)*

Les bancs, capteurs, gabarits et outils qui permettent de mesurer, régler et comparer : sans mesure partagée, pas de projet ouvert.

[Retour à l'atlas](../README.md)

## Problématiques (7)

| Id | Titre | Difficulté | Compétences | Statut |
|---|---|---|---|---|
| [Q-MES-04](../problematiques/Q-MES-04.md) | Protocole de réglage normalisé et outillage libre | 1 | Réglage et harmonisation, Documentation et traduction, Métrologie et protocoles d'essai | en cours |
| [Q-MES-07](../problematiques/Q-MES-07.md) | Relever les cotes d'une mécanique existante | 1 | Métrologie et protocoles d'essai, Réglage et harmonisation, Documentation et traduction | ouvert |
| [Q-MES-01](../problematiques/Q-MES-01.md) | Banc de poids de touche statique et dynamique | 2 | Électronique et capteurs, Métrologie et protocoles d'essai, Calcul scientifique et programmation, Conception mécanique | ouvert |
| [Q-MES-06](../problematiques/Q-MES-06.md) | Logiciel libre d'analyse d'accord et d'inharmonicité | 2 | Calcul scientifique et programmation, Acoustique musicale, Accord | ouvert |
| [Q-MES-02](../problematiques/Q-MES-02.md) | Capteurs de mouvement de la mécanique | 3 | Électronique et capteurs, Calcul scientifique et programmation, Métrologie et protocoles d'essai | ouvert |
| [Q-MES-03](../problematiques/Q-MES-03.md) | Mesurer la table : mobilité au chevalet et modes | 3 | Métrologie et protocoles d'essai, Acoustique musicale, Électronique et capteurs, Calcul scientifique et programmation | ouvert |
| [Q-MES-05](../problematiques/Q-MES-05.md) | Banc d'une octave sonnante (jalon 3) | 3 | Conception mécanique, Acoustique musicale, Ébénisterie et lutherie, Résistance des matériaux | ouvert |

## Pièces (9)

| Id | Pièce | English | Fonction | Matériaux actuels | Ordres de grandeur | Problématiques |
|---|---|---|---|---|---|---|
| P-MES-CLE | Clé d'accord | Tuning lever (hammer) | Tourne les chevilles. | Acier, manche bois ou composite. |  | [Q-COR-04](../problematiques/Q-COR-04.md) |
| P-MES-COINS | Coins et sourdines d'accord | Tuning mutes | Font taire les cordes voisines pendant l'accord. | Caoutchouc, feutre. |  | [Q-COR-06](../problematiques/Q-COR-06.md) |
| P-MES-POIDS | Jeu de poids de touche | Key weights | Mesurent le poids d'enfoncement et de remontée des touches. | Laiton, acier. | Enfoncement visé d'environ 50 g dans les basses à 46 à 47 g dans les aigus (48 g au médium) ; au-delà de 55 g la mécanique paraît lourde, à 45 g ou moins légère ; remontée d'au moins 20 g (23 à 24 g pour 48 g d'enfoncement) ; écarts d'une note à l'autre dans plus ou moins 2 g (Igrec). Valeur nominale habituellement autour de 50 g (Conklin, Stanwood). | [Q-MES-01](../problematiques/Q-MES-01.md), [Q-CLA-01](../problematiques/Q-CLA-01.md) |
| P-MES-CALIBRES | Règles et calibres de réglage | Regulating gauges | Contrôlent hauteur, enfoncement, course des marteaux. | Acier, aluminium. |  | [Q-MES-04](../problematiques/Q-MES-04.md), [Q-MES-07](../problematiques/Q-MES-07.md), [Q-MAT-03](../problematiques/Q-MAT-03.md) |
| P-MES-BANC-MEC | Gabarit de mécanique (banc d'une note) | Action model (one-note jig) | Une note complète montée sur un support, pour régler et mesurer hors du piano. | Bois, aluminium, pièces imprimées. |  | [Q-MES-02](../problematiques/Q-MES-02.md), [Q-MES-04](../problematiques/Q-MES-04.md), [Q-MES-01](../problematiques/Q-MES-01.md), [Q-MEC-11](../problematiques/Q-MEC-11.md), [Q-MEC-12](../problematiques/Q-MEC-12.md), [Q-MES-05](../problematiques/Q-MES-05.md), [Q-MES-07](../problematiques/Q-MES-07.md), [Q-MAT-03](../problematiques/Q-MAT-03.md) |
| P-MES-CAPTEURS | Capteurs | Sensors | Mesurent position de la touche, vitesse du marteau, vibration de la table. | Capteurs optiques, accéléromètres, microphones, cellules de force. |  | [Q-MES-02](../problematiques/Q-MES-02.md), [Q-MES-03](../problematiques/Q-MES-03.md), [Q-MES-06](../problematiques/Q-MES-06.md), [Q-MEC-11](../problematiques/Q-MEC-11.md) |
| P-MES-HYGRO | Hygromètre et enregistreur | Hygrometer and logger | Suit l'humidité et la température autour de l'instrument. | Électronique. |  | [Q-ENV-01](../problematiques/Q-ENV-01.md), [Q-ENV-02](../problematiques/Q-ENV-02.md), [Q-ENV-04](../problematiques/Q-ENV-04.md) |
| P-MES-AIGUILLES | Aiguilles à harmoniser | Voicing needles | Piquent le feutre pour l'assouplir. | Acier. |  | [Q-MAR-02](../problematiques/Q-MAR-02.md) |
| P-MES-OUTILS-AXE | Outils de garniture et d'axe | Bushing and centre pin tools | Posent les garnitures, chassent et calibrent les axes. | Acier, laiton. |  | [Q-MEC-01](../problematiques/Q-MEC-01.md), [Q-MES-04](../problematiques/Q-MES-04.md) |

## Sources des pièces

- P-MES-POIDS (Jeu de poids de touche) : [Igrec M., Pianos Inside Out, 2013, chapitre 9 « Touch, Geometry, and Playability » (pages publiées par l'auteur)](https://www.pianosinsideout.com/action.pdf) ; [Conklin H. A., Piano design factors: their influence on tone and acoustical performance, dans Askenfelt A. (dir.), Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/conklin/conklin.html) ; [Stanwood D., Down Weight versus Equation Piano Key Balancing: Shifting the Paradigm, 2014 (renvoie à l'équation d'équilibre publiée dans le Piano Technicians Journal, février 2000)](http://www.stanwoodpiano.com/june2014.pdf)
