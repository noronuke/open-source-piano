<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# S-CLA · Clavier

*Keyboard*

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

## Pièces (13)

| Id | Pièce | English | Fonction | Matériaux actuels | Ordres de grandeur | Problématiques |
|---|---|---|---|---|---|---|
| P-CLA-TOUCHE | Touche | Key | Levier du premier genre qui transmet l'enfoncement du doigt au pilote de la mécanique. | Épicéa, tilleul ou pin, parfois bois reconstitué ; touches de queue plus longues que celles de droit. | Enfoncement d'environ 10 mm ; longueur de l'ordre de 40 à 50 cm (droit) et 45 à 60 cm (queue), à vérifier. | [Q-CLA-01](../problematiques/Q-CLA-01.md), [Q-CLA-03](../problematiques/Q-CLA-03.md), [Q-CLA-04](../problematiques/Q-CLA-04.md), [Q-ENV-01](../problematiques/Q-ENV-01.md), [Q-CLA-05](../problematiques/Q-CLA-05.md), [Q-MAT-05](../problematiques/Q-MAT-05.md) |
| P-CLA-PLAQUAGE | Plaquage de touche | Keytop | Surface de contact du doigt sur les touches blanches. | Ivoire autrefois (interdit), aujourd'hui acrylique, résines imitant l'ivoire, os. | Épaisseur de l'ordre de 2 mm, à vérifier. | [Q-MAT-07](../problematiques/Q-MAT-07.md) |
| P-CLA-DIESE | Feinte (dièse) | Sharp (accidental) | Touche noire, surélevée, collée sur la touche. | Ébène autrefois, aujourd'hui bois teinté ou plastique. | Hauteur de l'ordre de 12 mm au-dessus de la touche blanche, à vérifier. | [Q-CLA-01](../problematiques/Q-CLA-01.md) |
| P-CLA-PLOMB | Plomb de touche | Key lead | Masse insérée dans la touche pour régler le poids d'enfoncement et l'inertie. | Plomb (toxique, en voie d'abandon), laiton, acier, tungstène. | Quelques plombs de 10 à 15 g par touche, plus nombreux dans les basses, à vérifier. | [Q-CLA-01](../problematiques/Q-CLA-01.md), [Q-CLA-03](../problematiques/Q-CLA-03.md), [Q-MAT-07](../problematiques/Q-MAT-07.md) |
| P-CLA-CHASSIS | Châssis de clavier | Key frame | Cadre qui porte les barres de balancier, de guide et arrière. | Hêtre, érable ou résineux, parfois aluminium. | Doit rester plan au dixième de millimètre sur toute la largeur du clavier, à vérifier. | [Q-CLA-02](../problematiques/Q-CLA-02.md), [Q-ENV-01](../problematiques/Q-ENV-01.md), [Q-MAT-05](../problematiques/Q-MAT-05.md), [Q-CLA-05](../problematiques/Q-CLA-05.md) |
| P-CLA-POINTE-BAL | Pointe de balancier | Balance pin | Axe de rotation de la touche, fixé dans la barre de balancier. | Acier nickelé. | Diamètre de l'ordre de 4 mm, à vérifier. | [Q-CLA-02](../problematiques/Q-CLA-02.md) |
| P-CLA-POINTE-GUI | Pointe de guide | Front rail pin | Guide latéral de l'avant de la touche. | Acier nickelé, section ovale pour régler le jeu. | Jeu latéral de quelques centièmes de millimètre, à vérifier. | [Q-CLA-02](../problematiques/Q-CLA-02.md) |
| P-CLA-GARN-MORT | Garniture de mortaise | Key bushing | Drap collé dans les mortaises de balancier et de guide : guide sans jeu, sans bruit, avec peu de frottement. | Drap de laine tissé et feutré. | Épaisseur de l'ordre de 1 mm ; frottement de la touche de l'ordre de 10 à 15 g ramené au doigt, à vérifier. | [Q-CLA-02](../problematiques/Q-CLA-02.md), [Q-MAT-02](../problematiques/Q-MAT-02.md), [Q-ENV-01](../problematiques/Q-ENV-01.md) |
| P-CLA-RONDELLES | Rondelles de balancier et de guide | Balance and front rail punchings | Cales de feutre et de papier qui règlent le niveau et l'enfoncement des touches. | Feutre de laine, papier, carton. | Épaisseurs de 0,1 à quelques millimètres. | [Q-MES-04](../problematiques/Q-MES-04.md), [Q-MAT-02](../problematiques/Q-MAT-02.md) |
| P-CLA-PILOTE | Pilote (vis de réglage) | Capstan | Vis à tête arrondie qui pousse le chevalet de la mécanique ; règle le jeu entre touche et mécanique. | Laiton, parfois sur tige de bois (pilote à fourche des anciens droits). | Contact glissant sous le drap du chevalet ; sa position fixe le rapport de levier de la touche. | [Q-MEC-02](../problematiques/Q-MEC-02.md), [Q-MEC-01](../problematiques/Q-MEC-01.md) |
| P-CLA-FEUTRE-AR | Drap de barre arrière | Back rail cloth | Amortit le retour de la touche et fixe sa position de repos. | Feutre ou drap de laine. | Épaisseur de quelques millimètres. | [Q-MEC-08](../problematiques/Q-MEC-08.md), [Q-MAT-02](../problematiques/Q-MAT-02.md) |
| P-CLA-FEUTRE-AV | Feutre de barre de guide | Front rail felt | Butée de fin de course de la touche ; fixe l'enfoncement. | Feutre de laine. | Fixe l'enfoncement d'environ 10 mm. | [Q-MES-04](../problematiques/Q-MES-04.md) |
| P-CLA-BAGUETTE | Baguette de clavier et joues | Key slip and cheek blocks | Habillage et maintien du clavier devant et sur les côtés. | Bois massif ou plaqué. |  | [Q-MEU-03](../problematiques/Q-MEU-03.md) |
