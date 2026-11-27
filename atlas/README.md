<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Atlas technique

*[English version](README.en.md)*

Version du catalogue : 2026-11-27 · 10 systèmes, 116 pièces, 65 problématiques, 23 compétences.

L'atlas est la carte du piano comme objet d'ingénierie : **chaque pièce**, ce qu'elle fait, en quoi elle est faite, et **les questions ouvertes** qu'on peut attaquer, avec les calculs, les mesures et les compétences qu'elles demandent. L'idée : arriver le matin, choisir une problématique à sa mesure, et s'y mettre.

**Comment lire.** Commencez par un système ci-dessous, ou par le tableau des problématiques classées par difficulté (1 : accessible sans matériel ; 5 : sujet de recherche). Chaque problématique a sa page : la question, pourquoi elle compte, ce qu'on sait déjà (avec sources), des pistes, les calculs et les mesures à faire. La nomenclature complète est dans [pieces.md](pieces.md).

**Chiffres.** Chaque chiffre est tiré d'une source citée (ouvrage, article, brevet, norme) ou calculé dans la note de calcul à partir d'hypothèses écrites (« exemple calculé »). Une valeur qu'on n'a pas pu sourcer n'est pas donnée : la fiche dit « à relever » ou « à mesurer », et la mesurer est une bonne première contribution. Aucune cote de catalogue de fournisseur ni de plan de constructeur n'est reprise ici.

**Comment contribuer.** La source unique est [`catalogue.json`](catalogue.json). Pour ajouter une pièce, une problématique, une source ou une mesure : modifiez ce fichier, lancez `python3 atlas/generer.py` (Python 3, rien à installer), et proposez la modification (voir [CONTRIBUER.md](../CONTRIBUER.md)). Sans git : ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant l'identifiant (par exemple Q-MEC-01). Chaque texte a sa traduction anglaise dans la clé voisine suffixée `_en` ; une traduction manquante n'empêche rien (la page anglaise reprend le français). Statuts : *ouvert* (personne dessus), *en cours* (quelqu'un travaille, voir la discussion), *exploré* (résultats publiés, la page dit où).

## Systèmes

| Id | Système | English | Pièces | Problématiques |
|---|---|---|---|---|
| S-CLA | [Clavier](systemes/S-CLA.md) | Keyboard | 15 | 5 |
| S-MEC | [Mécanique](systemes/S-MEC.md) | Action | 45 | 12 |
| S-MAR | [Marteaux et feutres](systemes/S-MAR.md) | Hammers and felts | 5 | 4 |
| S-COR | [Cordes et accord](systemes/S-COR.md) | Strings and tuning | 10 | 9 |
| S-TAB | [Table d'harmonie, barres et chevalets](systemes/S-TAB.md) | Soundboard, ribs and bridges | 7 | 8 |
| S-CAD | [Cadre et structure](systemes/S-CAD.md) | Plate and structure | 5 | 5 |
| S-MEU | [Meuble et pédalier](systemes/S-MEU.md) | Case and pedals | 14 | 4 |
| S-MAT | [Matériaux et procédés](systemes/S-MAT.md) | Materials and processes | 5 | 7 |
| S-MES | [Mesure, réglage et outillage](systemes/S-MES.md) | Measurement, regulation and tooling | 9 | 7 |
| S-ENV | [Environnement](systemes/S-ENV.md) | Environment | 1 | 4 |

## Problématiques par difficulté

### ●○○○○ 1 : accessible (4)

| Id | Problématique | Système | Compétences | Statut |
|---|---|---|---|---|
| [Q-COR-09](problematiques/Q-COR-09.md) | Relever le plan de cordes d'un piano existant | Cordes et accord | Métrologie et protocoles d'essai, Accord, Calcul scientifique et programmation | ouvert |
| [Q-MES-04](problematiques/Q-MES-04.md) | Protocole de réglage normalisé et outillage libre | Mesure, réglage et outillage | Réglage et harmonisation, Documentation et traduction, Métrologie et protocoles d'essai | en cours |
| [Q-MES-07](problematiques/Q-MES-07.md) | Relever les cotes d'une mécanique existante | Mesure, réglage et outillage | Métrologie et protocoles d'essai, Réglage et harmonisation, Documentation et traduction | ouvert |
| [Q-ENV-04](problematiques/Q-ENV-04.md) | Suivre un piano pendant une année | Environnement | Métrologie et protocoles d'essai, Accord, Électronique et capteurs | ouvert |

### ●●○○○ 2 : abordable (16)

| Id | Problématique | Système | Compétences | Statut |
|---|---|---|---|---|
| [Q-CLA-01](problematiques/Q-CLA-01.md) | Dispersion du poids des touches et équilibrage | Clavier | Conception mécanique, Réglage et harmonisation, Calcul scientifique et programmation, Métrologie et protocoles d'essai | ouvert |
| [Q-CLA-02](problematiques/Q-CLA-02.md) | Frottement des touches dans leurs garnitures | Clavier | Tribologie, Textiles et feutres, Métrologie et protocoles d'essai | ouvert |
| [Q-CLA-04](problematiques/Q-CLA-04.md) | Raideur et matériau des touches | Clavier | Résistance des matériaux, Science du bois, Science des matériaux | ouvert |
| [Q-CLA-05](problematiques/Q-CLA-05.md) | Claviers à touches étroites | Clavier | Conception mécanique, CAO paramétrique, Pratique pianistique | ouvert |
| [Q-MEC-07](problematiques/Q-MEC-07.md) | Attrapes : saisir le marteau sans rebond | Mécanique | Dynamique et vibrations, Conception mécanique, Réglage et harmonisation | ouvert |
| [Q-MEC-08](problematiques/Q-MEC-08.md) | Bruits parasites de la mécanique et du pédalier | Mécanique | Acoustique musicale, Tribologie, Réglage et harmonisation | ouvert |
| [Q-MEC-09](problematiques/Q-MEC-09.md) | Ressorts : dimensionnement, dispersion et fatigue | Mécanique | Résistance des matériaux, Conception mécanique, Métallurgie et fonderie | ouvert |
| [Q-MEC-12](problematiques/Q-MEC-12.md) | Mécanique d'étude imprimable (jalon 1) | Mécanique | CAO paramétrique, Impression 3D, Réglage et harmonisation, Métrologie et protocoles d'essai | en cours |
| [Q-CAD-05](problematiques/Q-CAD-05.md) | Sécurité : énergie stockée et rupture | Cadre et structure | Sécurité et normes, Résistance des matériaux | ouvert |
| [Q-MEU-01](problematiques/Q-MEU-01.md) | Pédales et tringlerie | Meuble et pédalier | Conception mécanique, Tribologie, Réglage et harmonisation | ouvert |
| [Q-MAT-01](problematiques/Q-MAT-01.md) | Colles réversibles et compatibles | Matériaux et procédés | Science des matériaux, Ébénisterie et lutherie, Réglage et harmonisation | ouvert |
| [Q-MAT-03](problematiques/Q-MAT-03.md) | Impression 3D de pièces de mécanique | Matériaux et procédés | Impression 3D, Science des matériaux, CAO paramétrique, Métrologie et protocoles d'essai | ouvert |
| [Q-MAT-07](problematiques/Q-MAT-07.md) | Coût et fabrication en petite série | Matériaux et procédés | Industrialisation et coûts, Fabrication et usinage, Documentation et traduction | ouvert |
| [Q-MES-01](problematiques/Q-MES-01.md) | Banc de poids de touche statique et dynamique | Mesure, réglage et outillage | Électronique et capteurs, Métrologie et protocoles d'essai, Calcul scientifique et programmation, Conception mécanique | ouvert |
| [Q-MES-06](problematiques/Q-MES-06.md) | Logiciel libre d'analyse d'accord et d'inharmonicité | Mesure, réglage et outillage | Calcul scientifique et programmation, Acoustique musicale, Accord | ouvert |
| [Q-ENV-02](problematiques/Q-ENV-02.md) | Température et accord | Environnement | Acoustique musicale, Résistance des matériaux, Accord | ouvert |

### ●●●○○ 3 : intermédiaire (28)

| Id | Problématique | Système | Compétences | Statut |
|---|---|---|---|---|
| [Q-CLA-03](problematiques/Q-CLA-03.md) | Inertie de la touche : plombs ou ressorts | Clavier | Dynamique et vibrations, Conception mécanique, Pratique pianistique | ouvert |
| [Q-MEC-01](problematiques/Q-MEC-01.md) | Frottement des axes : drap, PTFE, roulements, flexures | Mécanique | Tribologie, Conception mécanique, Métrologie et protocoles d'essai, Impression 3D | ouvert |
| [Q-MEC-02](problematiques/Q-MEC-02.md) | Géométrie et rapport de levier de la mécanique | Mécanique | Conception mécanique, CAO paramétrique, Calcul scientifique et programmation, Réglage et harmonisation | en cours |
| [Q-MEC-03](problematiques/Q-MEC-03.md) | Échappement : géométrie, sortie et sensation | Mécanique | Conception mécanique, Dynamique et vibrations, Réglage et harmonisation | ouvert |
| [Q-MEC-06](problematiques/Q-MEC-06.md) | Étouffoirs : étouffer vite et sans bruit | Mécanique | Acoustique musicale, Dynamique et vibrations, Textiles et feutres, Réglage et harmonisation | ouvert |
| [Q-MEC-10](problematiques/Q-MEC-10.md) | Tolérances et dispersion sur 88 notes | Mécanique | Fabrication et usinage, Métrologie et protocoles d'essai, CAO paramétrique, Industrialisation et coûts | ouvert |
| [Q-MAR-04](problematiques/Q-MAR-04.md) | Masse du marteau et point de frappe par note | Marteaux et feutres | Acoustique musicale, Dynamique et vibrations, Calcul scientifique et programmation | ouvert |
| [Q-COR-01](problematiques/Q-COR-01.md) | Plan de cordes et inharmonicité | Cordes et accord | Acoustique musicale, Calcul scientifique et programmation, Accord, Résistance des matériaux | ouvert |
| [Q-COR-03](problematiques/Q-COR-03.md) | Tenue des chevilles dans le sommier | Cordes et accord | Science du bois, Tribologie, Résistance des matériaux, Accord | ouvert |
| [Q-COR-05](problematiques/Q-COR-05.md) | Terminaisons de la longueur parlante : agrafes ou barre de pression | Cordes et accord | Acoustique musicale, Conception mécanique, Accord | ouvert |
| [Q-COR-07](problematiques/Q-COR-07.md) | Longueurs non parlantes et duplex | Cordes et accord | Acoustique musicale, Accord | ouvert |
| [Q-COR-08](problematiques/Q-COR-08.md) | Corrosion et vieillissement des cordes | Cordes et accord | Métallurgie et fonderie, Acoustique musicale, Accord | ouvert |
| [Q-TAB-07](problematiques/Q-TAB-07.md) | Fentes et perte de bombé | Table d'harmonie, barres et chevalets | Science du bois, Ébénisterie et lutherie, Résistance des matériaux | ouvert |
| [Q-TAB-08](problematiques/Q-TAB-08.md) | Fabriquer une table bombée en atelier | Table d'harmonie, barres et chevalets | Ébénisterie et lutherie, Science du bois, Fabrication et usinage | ouvert |
| [Q-CAD-01](problematiques/Q-CAD-01.md) | Charge des cordes sur le cadre | Cadre et structure | Résistance des matériaux, Calcul par éléments finis, Sécurité et normes | ouvert |
| [Q-CAD-03](problematiques/Q-CAD-03.md) | Sommier : matériau et fabrication | Cadre et structure | Science du bois, Ébénisterie et lutherie, Fabrication et usinage | ouvert |
| [Q-CAD-04](problematiques/Q-CAD-04.md) | Raideur de la structure en bois | Cadre et structure | Résistance des matériaux, Calcul par éléments finis, Science du bois | ouvert |
| [Q-MEU-02](problematiques/Q-MEU-02.md) | Pédale tonale libre | Meuble et pédalier | Conception mécanique, Réglage et harmonisation, CAO paramétrique | ouvert |
| [Q-MEU-03](problematiques/Q-MEU-03.md) | Meuble : poids, vibrations parasites et rayonnement | Meuble et pédalier | Acoustique musicale, Ébénisterie et lutherie, Calcul par éléments finis | ouvert |
| [Q-MAT-02](problematiques/Q-MAT-02.md) | Draps et feutres de garniture : caractériser et remplacer | Matériaux et procédés | Textiles et feutres, Tribologie, Métrologie et protocoles d'essai | ouvert |
| [Q-MAT-04](problematiques/Q-MAT-04.md) | Bois locaux et substitution des essences | Matériaux et procédés | Science du bois, Métrologie et protocoles d'essai, Ébénisterie et lutherie | ouvert |
| [Q-MAT-05](problematiques/Q-MAT-05.md) | Usinage CNC et gabarits pour la petite série | Matériaux et procédés | Fabrication et usinage, CAO paramétrique, Industrialisation et coûts | ouvert |
| [Q-MAT-06](problematiques/Q-MAT-06.md) | Cuirs et peaux : alternatives | Matériaux et procédés | Science des matériaux, Tribologie, Textiles et feutres | ouvert |
| [Q-MES-02](problematiques/Q-MES-02.md) | Capteurs de mouvement de la mécanique | Mesure, réglage et outillage | Électronique et capteurs, Calcul scientifique et programmation, Métrologie et protocoles d'essai | ouvert |
| [Q-MES-03](problematiques/Q-MES-03.md) | Mesurer la table : mobilité au chevalet et modes | Mesure, réglage et outillage | Métrologie et protocoles d'essai, Acoustique musicale, Électronique et capteurs, Calcul scientifique et programmation | ouvert |
| [Q-MES-05](problematiques/Q-MES-05.md) | Banc d'une octave sonnante (jalon 3) | Mesure, réglage et outillage | Conception mécanique, Acoustique musicale, Ébénisterie et lutherie, Résistance des matériaux | ouvert |
| [Q-ENV-01](problematiques/Q-ENV-01.md) | Humidité et dimensions | Environnement | Science du bois, Métrologie et protocoles d'essai, Accord | ouvert |
| [Q-ENV-03](problematiques/Q-ENV-03.md) | Climats extrêmes et tropicalisation | Environnement | Science du bois, Science des matériaux, Réglage et harmonisation | ouvert |

### ●●●●○ 4 : avancé (15)

| Id | Problématique | Système | Compétences | Statut |
|---|---|---|---|---|
| [Q-MEC-04](problematiques/Q-MEC-04.md) | Répétition double du piano à queue | Mécanique | Dynamique et vibrations, Conception mécanique, Réglage et harmonisation, Pratique pianistique | ouvert |
| [Q-MEC-05](problematiques/Q-MEC-05.md) | Répétition de la mécanique de piano droit | Mécanique | Conception mécanique, Dynamique et vibrations, Pratique pianistique | ouvert |
| [Q-MEC-11](problematiques/Q-MEC-11.md) | Modèle multicorps libre d'une note | Mécanique | Dynamique et vibrations, Calcul scientifique et programmation, Conception mécanique | ouvert |
| [Q-MAR-01](problematiques/Q-MAR-01.md) | Compression, fatigue et usure du feutre de marteau | Marteaux et feutres | Textiles et feutres, Dynamique et vibrations, Métrologie et protocoles d'essai, Calcul scientifique et programmation | ouvert |
| [Q-MAR-02](problematiques/Q-MAR-02.md) | Dureté et harmonisation | Marteaux et feutres | Textiles et feutres, Acoustique musicale, Réglage et harmonisation, Métrologie et protocoles d'essai | ouvert |
| [Q-MAR-03](problematiques/Q-MAR-03.md) | Feutres de marteau alternatifs | Marteaux et feutres | Textiles et feutres, Science des matériaux, Acoustique musicale | ouvert |
| [Q-COR-02](problematiques/Q-COR-02.md) | Conception des cordes filées | Cordes et accord | Acoustique musicale, Métallurgie et fonderie, Fabrication et usinage | ouvert |
| [Q-COR-04](problematiques/Q-COR-04.md) | Stabilité de l'accord | Cordes et accord | Accord, Tribologie, Science du bois, Métrologie et protocoles d'essai | ouvert |
| [Q-COR-06](problematiques/Q-COR-06.md) | Couplage des unissons et double décroissance | Cordes et accord | Acoustique musicale, Dynamique et vibrations, Accord | ouvert |
| [Q-TAB-01](problematiques/Q-TAB-01.md) | Modes propres de la table : modèle orthotrope | Table d'harmonie, barres et chevalets | Calcul par éléments finis, Science du bois, Dynamique et vibrations, Calcul scientifique et programmation | ouvert |
| [Q-TAB-02](problematiques/Q-TAB-02.md) | Bombé et charge des cordes sur le chevalet | Table d'harmonie, barres et chevalets | Résistance des matériaux, Science du bois, Calcul par éléments finis | ouvert |
| [Q-TAB-03](problematiques/Q-TAB-03.md) | Dimensionnement du barrage de table | Table d'harmonie, barres et chevalets | Résistance des matériaux, Calcul par éléments finis, Ébénisterie et lutherie, Acoustique musicale | ouvert |
| [Q-TAB-04](problematiques/Q-TAB-04.md) | Impédance au chevalet : puissance contre tenue du son | Table d'harmonie, barres et chevalets | Acoustique musicale, Dynamique et vibrations, Métrologie et protocoles d'essai | ouvert |
| [Q-TAB-06](problematiques/Q-TAB-06.md) | Matériaux alternatifs pour la table | Table d'harmonie, barres et chevalets | Science du bois, Science des matériaux, Acoustique musicale, Calcul par éléments finis | ouvert |
| [Q-MEU-04](problematiques/Q-MEU-04.md) | Piano démontable et transportable | Meuble et pédalier | Conception mécanique, Résistance des matériaux, Sécurité et normes, Industrialisation et coûts | ouvert |

### ●●●●● 5 : recherche (2)

| Id | Problématique | Système | Compétences | Statut |
|---|---|---|---|---|
| [Q-TAB-05](problematiques/Q-TAB-05.md) | Rayonnement acoustique de la table | Table d'harmonie, barres et chevalets | Acoustique musicale, Calcul par éléments finis, Calcul scientifique et programmation | ouvert |
| [Q-CAD-02](problematiques/Q-CAD-02.md) | Alternatives à la fonte | Cadre et structure | Résistance des matériaux, Calcul par éléments finis, Métallurgie et fonderie, Fabrication et usinage, Sécurité et normes | ouvert |

## Problématiques par compétence

*Vous savez faire quelque chose ? Voici où ça sert.*

| Compétence | Ce que c'est | Problématiques |
|---|---|---|
| **Conception mécanique** (C-MECA) | Cinématique, leviers, liaisons, ressorts, mise en plan : concevoir une pièce qui fait ce qu'on attend d'elle. | [Q-CLA-01](problematiques/Q-CLA-01.md) (2), [Q-CLA-05](problematiques/Q-CLA-05.md) (2), [Q-MEC-07](problematiques/Q-MEC-07.md) (2), [Q-MEC-09](problematiques/Q-MEC-09.md) (2), [Q-MES-01](problematiques/Q-MES-01.md) (2), [Q-MEU-01](problematiques/Q-MEU-01.md) (2), [Q-CLA-03](problematiques/Q-CLA-03.md) (3), [Q-COR-05](problematiques/Q-COR-05.md) (3), [Q-MEC-01](problematiques/Q-MEC-01.md) (3), [Q-MEC-02](problematiques/Q-MEC-02.md) (3), [Q-MEC-03](problematiques/Q-MEC-03.md) (3), [Q-MES-05](problematiques/Q-MES-05.md) (3), [Q-MEU-02](problematiques/Q-MEU-02.md) (3), [Q-MEC-04](problematiques/Q-MEC-04.md) (4), [Q-MEC-05](problematiques/Q-MEC-05.md) (4), [Q-MEC-11](problematiques/Q-MEC-11.md) (4), [Q-MEU-04](problematiques/Q-MEU-04.md) (4) |
| **Tribologie** (C-TRIBO) | Frottement, usure et lubrification des contacts : drap, bois, métal, polymères. | [Q-CLA-02](problematiques/Q-CLA-02.md) (2), [Q-MEC-08](problematiques/Q-MEC-08.md) (2), [Q-MEU-01](problematiques/Q-MEU-01.md) (2), [Q-COR-03](problematiques/Q-COR-03.md) (3), [Q-MAT-02](problematiques/Q-MAT-02.md) (3), [Q-MAT-06](problematiques/Q-MAT-06.md) (3), [Q-MEC-01](problematiques/Q-MEC-01.md) (3), [Q-COR-04](problematiques/Q-COR-04.md) (4) |
| **Dynamique et vibrations** (C-DYN) | Modèles masses-ressorts, systèmes multicorps, analyse modale, amortissement. | [Q-MEC-07](problematiques/Q-MEC-07.md) (2), [Q-CLA-03](problematiques/Q-CLA-03.md) (3), [Q-MAR-04](problematiques/Q-MAR-04.md) (3), [Q-MEC-03](problematiques/Q-MEC-03.md) (3), [Q-MEC-06](problematiques/Q-MEC-06.md) (3), [Q-COR-06](problematiques/Q-COR-06.md) (4), [Q-MAR-01](problematiques/Q-MAR-01.md) (4), [Q-MEC-04](problematiques/Q-MEC-04.md) (4), [Q-MEC-05](problematiques/Q-MEC-05.md) (4), [Q-MEC-11](problematiques/Q-MEC-11.md) (4), [Q-TAB-01](problematiques/Q-TAB-01.md) (4), [Q-TAB-04](problematiques/Q-TAB-04.md) (4) |
| **Acoustique musicale** (C-ACOU) | Cordes, plaques, rayonnement, perception du timbre et de la hauteur. | [Q-ENV-02](problematiques/Q-ENV-02.md) (2), [Q-MEC-08](problematiques/Q-MEC-08.md) (2), [Q-MES-06](problematiques/Q-MES-06.md) (2), [Q-COR-01](problematiques/Q-COR-01.md) (3), [Q-COR-05](problematiques/Q-COR-05.md) (3), [Q-COR-07](problematiques/Q-COR-07.md) (3), [Q-COR-08](problematiques/Q-COR-08.md) (3), [Q-MAR-04](problematiques/Q-MAR-04.md) (3), [Q-MEC-06](problematiques/Q-MEC-06.md) (3), [Q-MES-03](problematiques/Q-MES-03.md) (3), [Q-MES-05](problematiques/Q-MES-05.md) (3), [Q-MEU-03](problematiques/Q-MEU-03.md) (3), [Q-COR-02](problematiques/Q-COR-02.md) (4), [Q-COR-06](problematiques/Q-COR-06.md) (4), [Q-MAR-02](problematiques/Q-MAR-02.md) (4), [Q-MAR-03](problematiques/Q-MAR-03.md) (4), [Q-TAB-03](problematiques/Q-TAB-03.md) (4), [Q-TAB-04](problematiques/Q-TAB-04.md) (4), [Q-TAB-06](problematiques/Q-TAB-06.md) (4), [Q-TAB-05](problematiques/Q-TAB-05.md) (5) |
| **Calcul par éléments finis** (C-MEF) | Modélisation numérique de structures et de vibrations (FreeCAD FEM, CalculiX, Code_Aster, Elmer, etc.). | [Q-CAD-01](problematiques/Q-CAD-01.md) (3), [Q-CAD-04](problematiques/Q-CAD-04.md) (3), [Q-MEU-03](problematiques/Q-MEU-03.md) (3), [Q-TAB-01](problematiques/Q-TAB-01.md) (4), [Q-TAB-02](problematiques/Q-TAB-02.md) (4), [Q-TAB-03](problematiques/Q-TAB-03.md) (4), [Q-TAB-06](problematiques/Q-TAB-06.md) (4), [Q-CAD-02](problematiques/Q-CAD-02.md) (5), [Q-TAB-05](problematiques/Q-TAB-05.md) (5) |
| **Résistance des matériaux** (C-RDM) | Contraintes, flambement, fatigue, fluage, coefficients de sécurité. | [Q-CAD-05](problematiques/Q-CAD-05.md) (2), [Q-CLA-04](problematiques/Q-CLA-04.md) (2), [Q-ENV-02](problematiques/Q-ENV-02.md) (2), [Q-MEC-09](problematiques/Q-MEC-09.md) (2), [Q-CAD-01](problematiques/Q-CAD-01.md) (3), [Q-CAD-04](problematiques/Q-CAD-04.md) (3), [Q-COR-01](problematiques/Q-COR-01.md) (3), [Q-COR-03](problematiques/Q-COR-03.md) (3), [Q-MES-05](problematiques/Q-MES-05.md) (3), [Q-TAB-07](problematiques/Q-TAB-07.md) (3), [Q-MEU-04](problematiques/Q-MEU-04.md) (4), [Q-TAB-02](problematiques/Q-TAB-02.md) (4), [Q-TAB-03](problematiques/Q-TAB-03.md) (4), [Q-CAD-02](problematiques/Q-CAD-02.md) (5) |
| **Science du bois** (C-BOIS) | Anatomie, orthotropie, humidité d'équilibre, retrait, fluage, choix et séchage des essences. | [Q-CLA-04](problematiques/Q-CLA-04.md) (2), [Q-CAD-03](problematiques/Q-CAD-03.md) (3), [Q-CAD-04](problematiques/Q-CAD-04.md) (3), [Q-COR-03](problematiques/Q-COR-03.md) (3), [Q-ENV-01](problematiques/Q-ENV-01.md) (3), [Q-ENV-03](problematiques/Q-ENV-03.md) (3), [Q-MAT-04](problematiques/Q-MAT-04.md) (3), [Q-TAB-07](problematiques/Q-TAB-07.md) (3), [Q-TAB-08](problematiques/Q-TAB-08.md) (3), [Q-COR-04](problematiques/Q-COR-04.md) (4), [Q-TAB-01](problematiques/Q-TAB-01.md) (4), [Q-TAB-02](problematiques/Q-TAB-02.md) (4), [Q-TAB-06](problematiques/Q-TAB-06.md) (4) |
| **Science des matériaux** (C-MATX) | Polymères, composites, métaux et fontes : propriétés, mise en oeuvre, vieillissement. | [Q-CLA-04](problematiques/Q-CLA-04.md) (2), [Q-MAT-01](problematiques/Q-MAT-01.md) (2), [Q-MAT-03](problematiques/Q-MAT-03.md) (2), [Q-ENV-03](problematiques/Q-ENV-03.md) (3), [Q-MAT-06](problematiques/Q-MAT-06.md) (3), [Q-MAR-03](problematiques/Q-MAR-03.md) (4), [Q-TAB-06](problematiques/Q-TAB-06.md) (4) |
| **Textiles et feutres** (C-TEXT) | Laine, feutrage, densité, compression, fibres synthétiques, draps tissés. | [Q-CLA-02](problematiques/Q-CLA-02.md) (2), [Q-MAT-02](problematiques/Q-MAT-02.md) (3), [Q-MAT-06](problematiques/Q-MAT-06.md) (3), [Q-MEC-06](problematiques/Q-MEC-06.md) (3), [Q-MAR-01](problematiques/Q-MAR-01.md) (4), [Q-MAR-02](problematiques/Q-MAR-02.md) (4), [Q-MAR-03](problematiques/Q-MAR-03.md) (4) |
| **Fabrication et usinage** (C-FAB) | CNC, gabarits, tolérances, petite série, contrôle qualité. | [Q-MAT-07](problematiques/Q-MAT-07.md) (2), [Q-CAD-03](problematiques/Q-CAD-03.md) (3), [Q-MAT-05](problematiques/Q-MAT-05.md) (3), [Q-MEC-10](problematiques/Q-MEC-10.md) (3), [Q-TAB-08](problematiques/Q-TAB-08.md) (3), [Q-COR-02](problematiques/Q-COR-02.md) (4), [Q-CAD-02](problematiques/Q-CAD-02.md) (5) |
| **Impression 3D** (C-3D) | FDM, résine, frittage : matériaux, précision, fluage, post-traitement. | [Q-MAT-03](problematiques/Q-MAT-03.md) (2), [Q-MEC-12](problematiques/Q-MEC-12.md) (2), [Q-MEC-01](problematiques/Q-MEC-01.md) (3) |
| **CAO paramétrique** (C-CAO) | Modèles paramétriques libres (FreeCAD, CadQuery, OpenSCAD), formats d'échange (STEP). | [Q-CLA-05](problematiques/Q-CLA-05.md) (2), [Q-MAT-03](problematiques/Q-MAT-03.md) (2), [Q-MEC-12](problematiques/Q-MEC-12.md) (2), [Q-MAT-05](problematiques/Q-MAT-05.md) (3), [Q-MEC-02](problematiques/Q-MEC-02.md) (3), [Q-MEC-10](problematiques/Q-MEC-10.md) (3), [Q-MEU-02](problematiques/Q-MEU-02.md) (3) |
| **Électronique et capteurs** (C-ELEC) | Capteurs optiques, accéléromètres, cellules de force, microcontrôleurs, acquisition. | [Q-ENV-04](problematiques/Q-ENV-04.md) (1), [Q-MES-01](problematiques/Q-MES-01.md) (2), [Q-MES-02](problematiques/Q-MES-02.md) (3), [Q-MES-03](problematiques/Q-MES-03.md) (3) |
| **Calcul scientifique et programmation** (C-PROG) | Python, traitement du signal, ajustement de modèles, simulation. | [Q-COR-09](problematiques/Q-COR-09.md) (1), [Q-CLA-01](problematiques/Q-CLA-01.md) (2), [Q-MES-01](problematiques/Q-MES-01.md) (2), [Q-MES-06](problematiques/Q-MES-06.md) (2), [Q-COR-01](problematiques/Q-COR-01.md) (3), [Q-MAR-04](problematiques/Q-MAR-04.md) (3), [Q-MEC-02](problematiques/Q-MEC-02.md) (3), [Q-MES-02](problematiques/Q-MES-02.md) (3), [Q-MES-03](problematiques/Q-MES-03.md) (3), [Q-MAR-01](problematiques/Q-MAR-01.md) (4), [Q-MEC-11](problematiques/Q-MEC-11.md) (4), [Q-TAB-01](problematiques/Q-TAB-01.md) (4), [Q-TAB-05](problematiques/Q-TAB-05.md) (5) |
| **Métrologie et protocoles d'essai** (C-METRO) | Plans d'expérience, incertitudes, répétabilité, comparaison entre laboratoires. | [Q-COR-09](problematiques/Q-COR-09.md) (1), [Q-ENV-04](problematiques/Q-ENV-04.md) (1), [Q-MES-04](problematiques/Q-MES-04.md) (1), [Q-MES-07](problematiques/Q-MES-07.md) (1), [Q-CLA-01](problematiques/Q-CLA-01.md) (2), [Q-CLA-02](problematiques/Q-CLA-02.md) (2), [Q-MAT-03](problematiques/Q-MAT-03.md) (2), [Q-MEC-12](problematiques/Q-MEC-12.md) (2), [Q-MES-01](problematiques/Q-MES-01.md) (2), [Q-ENV-01](problematiques/Q-ENV-01.md) (3), [Q-MAT-02](problematiques/Q-MAT-02.md) (3), [Q-MAT-04](problematiques/Q-MAT-04.md) (3), [Q-MEC-01](problematiques/Q-MEC-01.md) (3), [Q-MEC-10](problematiques/Q-MEC-10.md) (3), [Q-MES-02](problematiques/Q-MES-02.md) (3), [Q-MES-03](problematiques/Q-MES-03.md) (3), [Q-COR-04](problematiques/Q-COR-04.md) (4), [Q-MAR-01](problematiques/Q-MAR-01.md) (4), [Q-MAR-02](problematiques/Q-MAR-02.md) (4), [Q-TAB-04](problematiques/Q-TAB-04.md) (4) |
| **Accord** (C-ACC) | Accorder, juger la stabilité, l'inharmonicité et les unissons à l'oreille et à l'appareil. | [Q-COR-09](problematiques/Q-COR-09.md) (1), [Q-ENV-04](problematiques/Q-ENV-04.md) (1), [Q-ENV-02](problematiques/Q-ENV-02.md) (2), [Q-MES-06](problematiques/Q-MES-06.md) (2), [Q-COR-01](problematiques/Q-COR-01.md) (3), [Q-COR-03](problematiques/Q-COR-03.md) (3), [Q-COR-05](problematiques/Q-COR-05.md) (3), [Q-COR-07](problematiques/Q-COR-07.md) (3), [Q-COR-08](problematiques/Q-COR-08.md) (3), [Q-ENV-01](problematiques/Q-ENV-01.md) (3), [Q-COR-04](problematiques/Q-COR-04.md) (4), [Q-COR-06](problematiques/Q-COR-06.md) (4) |
| **Réglage et harmonisation** (C-REG) | Métier du technicien : régler une mécanique, égaliser les poids, harmoniser les marteaux. | [Q-MES-04](problematiques/Q-MES-04.md) (1), [Q-MES-07](problematiques/Q-MES-07.md) (1), [Q-CLA-01](problematiques/Q-CLA-01.md) (2), [Q-MAT-01](problematiques/Q-MAT-01.md) (2), [Q-MEC-07](problematiques/Q-MEC-07.md) (2), [Q-MEC-08](problematiques/Q-MEC-08.md) (2), [Q-MEC-12](problematiques/Q-MEC-12.md) (2), [Q-MEU-01](problematiques/Q-MEU-01.md) (2), [Q-ENV-03](problematiques/Q-ENV-03.md) (3), [Q-MEC-02](problematiques/Q-MEC-02.md) (3), [Q-MEC-03](problematiques/Q-MEC-03.md) (3), [Q-MEC-06](problematiques/Q-MEC-06.md) (3), [Q-MEU-02](problematiques/Q-MEU-02.md) (3), [Q-MAR-02](problematiques/Q-MAR-02.md) (4), [Q-MEC-04](problematiques/Q-MEC-04.md) (4) |
| **Ébénisterie et lutherie** (C-EBEN) | Travail du bois massif, collages, placage, finition, table d'harmonie. | [Q-MAT-01](problematiques/Q-MAT-01.md) (2), [Q-CAD-03](problematiques/Q-CAD-03.md) (3), [Q-MAT-04](problematiques/Q-MAT-04.md) (3), [Q-MES-05](problematiques/Q-MES-05.md) (3), [Q-MEU-03](problematiques/Q-MEU-03.md) (3), [Q-TAB-07](problematiques/Q-TAB-07.md) (3), [Q-TAB-08](problematiques/Q-TAB-08.md) (3), [Q-TAB-03](problematiques/Q-TAB-03.md) (4) |
| **Métallurgie et fonderie** (C-METAL) | Fontes, aciers, soudage, traitement thermique, tréfilage. | [Q-MEC-09](problematiques/Q-MEC-09.md) (2), [Q-COR-08](problematiques/Q-COR-08.md) (3), [Q-COR-02](problematiques/Q-COR-02.md) (4), [Q-CAD-02](problematiques/Q-CAD-02.md) (5) |
| **Pratique pianistique** (C-JEU) | Juger le toucher, la répétition, la dynamique et le timbre en jouant. | [Q-CLA-05](problematiques/Q-CLA-05.md) (2), [Q-CLA-03](problematiques/Q-CLA-03.md) (3), [Q-MEC-04](problematiques/Q-MEC-04.md) (4), [Q-MEC-05](problematiques/Q-MEC-05.md) (4) |
| **Industrialisation et coûts** (C-INDUS) | Nomenclatures, coûts de revient, approvisionnement, petite série. | [Q-MAT-07](problematiques/Q-MAT-07.md) (2), [Q-MAT-05](problematiques/Q-MAT-05.md) (3), [Q-MEC-10](problematiques/Q-MEC-10.md) (3), [Q-MEU-04](problematiques/Q-MEU-04.md) (4) |
| **Sécurité et normes** (C-SECU) | Énergie stockée, essais destructifs, sécurité des utilisateurs, normes applicables. | [Q-CAD-05](problematiques/Q-CAD-05.md) (2), [Q-CAD-01](problematiques/Q-CAD-01.md) (3), [Q-MEU-04](problematiques/Q-MEU-04.md) (4), [Q-CAD-02](problematiques/Q-CAD-02.md) (5) |
| **Documentation et traduction** (C-DOC) | Rédiger, dessiner, traduire, rendre une connaissance transmissible. | [Q-MES-04](problematiques/Q-MES-04.md) (1), [Q-MES-07](problematiques/Q-MES-07.md) (1), [Q-MAT-07](problematiques/Q-MAT-07.md) (2) |

*Entre parenthèses : la difficulté.*

## Fichiers

| Fichier | Rôle |
|---|---|
| [`catalogue.json`](catalogue.json) | Source unique (systèmes, pièces, problématiques, compétences, en français et en anglais) |
| [`generer.py`](generer.py) | Génère et vérifie les pages Markdown |
| [`pieces.md`](pieces.md) | Nomenclature complète |
| [`systemes/`](systemes/) | Une page par système (et sa version anglaise `.en.md`) |
| [`problematiques/`](problematiques/) | Une page par problématique (et sa version anglaise `.en.md`) |
