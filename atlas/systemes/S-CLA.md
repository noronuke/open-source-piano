<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# S-CLA · Clavier

*Keyboard*

*[English version](S-CLA.en.md)*

Les touches, leviers du premier genre qui reçoivent le doigt : leur bois, leurs plombs, leurs garnitures, le châssis qui les porte. C'est ici que naît le toucher : poids, inertie, frottement.

[Retour à l'atlas](../README.md)

## Problématiques (5)

| Id | Titre | Difficulté | Compétences | Statut |
|---|---|---|---|---|
| [Q-CLA-01](../problematiques/Q-CLA-01.md) | Dispersion du poids des touches et équilibrage | 2 | Conception mécanique, Réglage et harmonisation, Calcul scientifique et programmation, Métrologie et protocoles d'essai | ouvert |
| [Q-CLA-02](../problematiques/Q-CLA-02.md) | Frottement des touches dans leurs garnitures | 2 | Tribologie, Textiles et feutres, Métrologie et protocoles d'essai | ouvert |
| [Q-CLA-04](../problematiques/Q-CLA-04.md) | Raideur et matériau des touches | 2 | Résistance des matériaux, Science du bois, Science des matériaux | ouvert |
| [Q-CLA-05](../problematiques/Q-CLA-05.md) | Claviers à touches étroites | 2 | Conception mécanique, CAO paramétrique, Pratique pianistique | ouvert |
| [Q-CLA-03](../problematiques/Q-CLA-03.md) | Inertie de la touche : plombs ou ressorts | 3 | Dynamique et vibrations, Conception mécanique, Pratique pianistique | ouvert |

## Pièces (15)

| Id | Pièce | English | Fonction | Matériaux actuels | Ordres de grandeur | Problématiques |
|---|---|---|---|---|---|---|
| P-CLA-TOUCHE | Touche | Key | Levier du premier genre qui transmet l'enfoncement du doigt au pilote de la mécanique. | Épicéa, tilleul ou pin, parfois bois reconstitué ; touches de queue plus longues que celles de droit. | Enfoncement des touches blanches de 9,5 à 11 mm sur un piano moderne (Igrec). Partie avant, du balancier au point de mesure situé à 13 mm du bord : 200 à 250 mm dans les exemples d'Igrec ; la longueur totale est à relever (Q-MES-07). | [Q-CLA-01](../problematiques/Q-CLA-01.md), [Q-CLA-03](../problematiques/Q-CLA-03.md), [Q-CLA-04](../problematiques/Q-CLA-04.md), [Q-ENV-01](../problematiques/Q-ENV-01.md), [Q-CLA-05](../problematiques/Q-CLA-05.md), [Q-MAT-05](../problematiques/Q-MAT-05.md) |
| P-CLA-PLAQUAGE | Plaquage de touche | Keytop | Surface de contact du doigt sur les touches blanches. | Ivoire autrefois (interdit), aujourd'hui acrylique, résines imitant l'ivoire, os. | Épaisseur à relever au pied à coulisse (avec et sans le nez de touche) : aucune valeur sourcée pour l'instant. | [Q-MAT-07](../problematiques/Q-MAT-07.md) |
| P-CLA-DIESE | Feinte (dièse) | Sharp (accidental) | Touche noire, surélevée, collée sur la touche. | Ébène autrefois, aujourd'hui bois teinté ou plastique. | Dépasse la touche blanche de 12,0 à 12,7 mm, pour rester au-dessus d'elle quand elle est enfoncée (Igrec). | [Q-CLA-01](../problematiques/Q-CLA-01.md) |
| P-CLA-PLOMB | Plomb de touche | Key lead | Masse insérée dans la touche pour régler le poids d'enfoncement et l'inertie. | Plomb (toxique, en voie d'abandon), laiton, acier, tungstène. | Un plomb d'un demi-pouce (12,7 mm) pèse environ 14 g. Sur une mécanique de queue bien proportionnée : pas plus de cinq plombs dans les basses, trois au médium, un ou aucun dans l'aigu ; un queue de concert à marteaux lourds peut en avoir cinq ou six dans l'extrême grave (Igrec). Ils sont plus nombreux dans les basses parce que les marteaux y sont plus lourds (Conklin). | [Q-CLA-01](../problematiques/Q-CLA-01.md), [Q-CLA-03](../problematiques/Q-CLA-03.md), [Q-MAT-07](../problematiques/Q-MAT-07.md) |
| P-CLA-CHASSIS | Châssis de clavier | Key frame | Cadre qui porte les barres de balancier, de guide et arrière. | Hêtre, érable ou résineux, parfois aluminium. | Doit porter sur la sole sur toute sa largeur ; la planéité requise n'est pas publiée : elle se déduit de la chaîne de cotes (Q-MEC-10) et se contrôle à la règle et aux cales. | [Q-CLA-02](../problematiques/Q-CLA-02.md), [Q-ENV-01](../problematiques/Q-ENV-01.md), [Q-MAT-05](../problematiques/Q-MAT-05.md), [Q-CLA-05](../problematiques/Q-CLA-05.md) |
| P-CLA-BARRE-BAL | Barre de balancier | Balance rail | Barre du châssis où sont plantées les pointes de balancier ; chaque touche y bascule comme un levier. Sa position par rapport au pilote fixe le rapport de levier de la touche. | Bois ; rondelles de feutre et de papier sous chaque touche (voir P-CLA-RONDELLES). | Le trou de balancier de la touche est légèrement conique dans le sens de la touche, pour la laisser basculer sans jeu latéral (brevet US 4 685 371). | [Q-CLA-01](../problematiques/Q-CLA-01.md), [Q-CLA-02](../problematiques/Q-CLA-02.md), [Q-MEC-10](../problematiques/Q-MEC-10.md) |
| P-CLA-BARRES-GA | Barre de guide et barre arrière | Front rail and back rail | Les deux autres barres du châssis qui portent les touches : la barre de guide porte les pointes de guide et le feutre qui arrête la touche en fin de course ; la barre arrière porte le drap sur lequel la touche repose au repos. | Bois ou métal selon les barres ; garnies de feutre ou de drap (voir P-CLA-FEUTRE-AV et P-CLA-FEUTRE-AR). |  | [Q-CLA-02](../problematiques/Q-CLA-02.md), [Q-MES-04](../problematiques/Q-MES-04.md), [Q-ENV-01](../problematiques/Q-ENV-01.md) |
| P-CLA-POINTE-BAL | Pointe de balancier | Balance pin | Axe de rotation de la touche, fixé dans la barre de balancier. | Laiton ou acier doux nickelé (brevet US 7 638 696). | Diamètre courant de 3,5 mm en Europe et de 3,71 mm aux États-Unis, 4,12 mm sur d'anciens pianos d'un grand fabricant ; longueurs de 54 et 67 mm (brevet US 7 638 696). | [Q-CLA-02](../problematiques/Q-CLA-02.md) |
| P-CLA-POINTE-GUI | Pointe de guide | Front rail pin | Guide latéral de l'avant de la touche. | Acier nickelé, section ovale pour régler le jeu. | Le serrage se règle en tournant la pointe ovale dans sa garniture ; aucune valeur de jeu sourcée pour l'instant (à mesurer, Q-CLA-02). | [Q-CLA-02](../problematiques/Q-CLA-02.md) |
| P-CLA-GARN-MORT | Garniture de mortaise | Key bushing | Drap collé dans les mortaises de balancier et de guide : guide sans jeu, sans bruit, avec peu de frottement. | Drap de laine tissé et feutré. | Le frottement total d'une note (touche et mécanique) vaut la moitié de l'écart entre enfoncement et remontée : 12 g dans l'exemple d'Igrec (48 g et 24 g). La part des garnitures de touche se mesure touche seule (Q-CLA-02). Épaisseur du drap : à relever. | [Q-CLA-02](../problematiques/Q-CLA-02.md), [Q-MAT-02](../problematiques/Q-MAT-02.md), [Q-ENV-01](../problematiques/Q-ENV-01.md) |
| P-CLA-RONDELLES | Rondelles de balancier et de guide | Balance and front rail punchings | Cales de feutre et de papier qui règlent le niveau et l'enfoncement des touches. | Feutre de laine, papier, carton. | Épaisseurs de 0,1 à quelques millimètres. | [Q-MES-04](../problematiques/Q-MES-04.md), [Q-MAT-02](../problematiques/Q-MAT-02.md) |
| P-CLA-PILOTE | Pilote (vis de réglage) | Capstan | Vis à tête arrondie qui pousse le chevalet de la mécanique ; règle le jeu entre touche et mécanique. | Laiton, parfois sur tige de bois (pilote à fourche des anciens droits). | Contact glissant sous le drap du chevalet ; sa position fixe le rapport de levier de la touche. | [Q-MEC-02](../problematiques/Q-MEC-02.md), [Q-MEC-01](../problematiques/Q-MEC-01.md) |
| P-CLA-FEUTRE-AR | Drap de barre arrière | Back rail cloth | Amortit le retour de la touche et fixe sa position de repos. | Feutre ou drap de laine. | Épaisseur de quelques millimètres. | [Q-MEC-08](../problematiques/Q-MEC-08.md), [Q-MAT-02](../problematiques/Q-MAT-02.md) |
| P-CLA-FEUTRE-AV | Feutre de barre de guide | Front rail felt | Butée de fin de course de la touche ; fixe l'enfoncement. | Feutre de laine. | Fixe l'enfoncement d'environ 10 mm. | [Q-MES-04](../problematiques/Q-MES-04.md) |
| P-CLA-BAGUETTE | Baguette de clavier et joues | Key slip and cheek blocks | Habillage et maintien du clavier devant et sur les côtés. | Bois massif ou plaqué. |  | [Q-MEU-03](../problematiques/Q-MEU-03.md) |

## Sources des pièces

- P-CLA-TOUCHE (Touche) : [Igrec M., Pianos Inside Out, 2013, chapitre 9 « Touch, Geometry, and Playability » (pages publiées par l'auteur)](https://www.pianosinsideout.com/action.pdf)
- P-CLA-DIESE (Feinte (dièse)) : [Igrec M., Pianos Inside Out, 2013, chapitre 9 « Touch, Geometry, and Playability » (pages publiées par l'auteur)](https://www.pianosinsideout.com/action.pdf)
- P-CLA-PLOMB (Plomb de touche) : [Igrec M., Pianos Inside Out, 2013, chapitre 9 « Touch, Geometry, and Playability » (pages publiées par l'auteur)](https://www.pianosinsideout.com/action.pdf) ; [Conklin H. A., Piano design factors: their influence on tone and acoustical performance, dans Askenfelt A. (dir.), Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/conklin/conklin.html)
- P-CLA-BARRE-BAL (Barre de balancier) : [Levinson G. M., Grand piano action, brevet US 4 685 371, 1987 (description complète d'une note de queue)](https://patents.google.com/patent/US4685371A/en)
- P-CLA-BARRES-GA (Barre de guide et barre arrière) : [Levinson G. M., Grand piano action, brevet US 4 685 371, 1987 (description complète d'une note de queue)](https://patents.google.com/patent/US4685371A/en)
- P-CLA-POINTE-BAL (Pointe de balancier) : [Clark B., Reduced friction piano action pins, brevet US 7 638 696, 2009](https://patents.google.com/patent/US7638696B2/en)
- P-CLA-GARN-MORT (Garniture de mortaise) : [Igrec M., Pianos Inside Out, 2013, chapitre 9 « Touch, Geometry, and Playability » (pages publiées par l'auteur)](https://www.pianosinsideout.com/action.pdf)
- P-CLA-PILOTE (Pilote (vis de réglage)) : [Levinson G. M., Grand piano action, brevet US 4 685 371, 1987 (description complète d'une note de queue)](https://patents.google.com/patent/US4685371A/en)
