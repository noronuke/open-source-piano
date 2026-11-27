<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# S-CAD · Cadre et structure

*Plate and structure*

*[English version](S-CAD.en.md)*

Le cadre en fonte, le barrage arrière du piano droit, la ceinture et les poutres du piano à queue : la structure qui tient la tension des cordes, de l'ordre de 20 tonnes sur un grand piano.

[Retour à l'atlas](../README.md)

## Problématiques (5)

| Id | Titre | Difficulté | Compétences | Statut |
|---|---|---|---|---|
| [Q-CAD-05](../problematiques/Q-CAD-05.md) | Sécurité : énergie stockée et rupture | 2 | Sécurité et normes, Résistance des matériaux | ouvert |
| [Q-CAD-01](../problematiques/Q-CAD-01.md) | Charge des cordes sur le cadre | 3 | Résistance des matériaux, Calcul par éléments finis, Sécurité et normes | ouvert |
| [Q-CAD-03](../problematiques/Q-CAD-03.md) | Sommier : matériau et fabrication | 3 | Science du bois, Ébénisterie et lutherie, Fabrication et usinage | ouvert |
| [Q-CAD-04](../problematiques/Q-CAD-04.md) | Raideur de la structure en bois | 3 | Résistance des matériaux, Calcul par éléments finis, Science du bois | ouvert |
| [Q-CAD-02](../problematiques/Q-CAD-02.md) | Alternatives à la fonte | 5 | Résistance des matériaux, Calcul par éléments finis, Métallurgie et fonderie, Fabrication et usinage, Sécurité et normes | ouvert |

## Pièces (5)

| Id | Pièce | English | Fonction | Matériaux actuels | Ordres de grandeur | Problématiques |
|---|---|---|---|---|---|---|
| P-CAD-CADRE | Cadre en fonte | Cast-iron plate | Tient la tension cumulée des cordes et les positionne. | Fonte grise moulée au sable. | Charge totale des cordes d'environ 210 000 N (21 tonnes-force) sur un queue de concert de 274 cm, pour une tension moyenne de 830 N par corde ; cadre de 160 à 180 kg à cette taille (Conklin). | [Q-CAD-01](../problematiques/Q-CAD-01.md), [Q-CAD-02](../problematiques/Q-CAD-02.md), [Q-CAD-05](../problematiques/Q-CAD-05.md), [Q-MEU-04](../problematiques/Q-MEU-04.md), [Q-MES-05](../problematiques/Q-MES-05.md) |
| P-CAD-BARRAGE | Barrage (piano droit) | Back frame (back posts) | Charpente en bois au dos du piano droit, qui porte la table et le sommier avec le cadre. | Résineux ou bois dur, en poteaux. |  | [Q-CAD-04](../problematiques/Q-CAD-04.md), [Q-ENV-01](../problematiques/Q-ENV-01.md) |
| P-CAD-CEINTURE | Ceinture (piano à queue) | Rim | Contour cintré du piano à queue ; porte la table et le cadre. | Lamellé d'érable ou de hêtre cintré à la presse. |  | [Q-CAD-04](../problematiques/Q-CAD-04.md), [Q-TAB-05](../problematiques/Q-TAB-05.md) |
| P-CAD-POUTRES | Poutres (piano à queue) | Beams (braces) | Charpente sous la table du piano à queue, liée à la ceinture. | Bois massif. |  | [Q-CAD-04](../problematiques/Q-CAD-04.md) |
| P-CAD-BOULONS | Boulons de cadre et vis de nez | Plate bolts and nose bolts | Lient le cadre à la structure en bois et au sommier. | Acier. |  | [Q-CAD-01](../problematiques/Q-CAD-01.md), [Q-CAD-03](../problematiques/Q-CAD-03.md) |

## Sources des pièces

- P-CAD-CADRE (Cadre en fonte) : [Conklin H. A., Piano design factors: their influence on tone and acoustical performance, dans Askenfelt A. (dir.), Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/conklin/conklin.html)
