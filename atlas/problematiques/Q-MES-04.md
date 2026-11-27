<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MES-04 · Protocole de réglage normalisé et outillage libre

*[English version](Q-MES-04.en.md)*

| | |
|---|---|
| Système | [Mesure, réglage et outillage](../systemes/S-MES.md) |
| Difficulté | ●○○○○ 1 (accessible) |
| Statut | en cours |
| Compétences | Réglage et harmonisation, Documentation et traduction, Métrologie et protocoles d'essai |

## La question

Écrire un protocole de réglage chiffré, vérifiable, et l'outillage libre qui va avec, pour que chaque instrument du projet se règle de la même façon.

## Pourquoi ça compte

Un protocole de réglage chiffré permet à n'importe quel technicien de régler un instrument du projet de la même façon, et de dire si une modification améliore ou non.

## Ce qu'on sait déjà

Les manuels de réglage existent (Reblitz, documents des fabricants), avec des cotes propres à chaque marque. Le projet doit écrire les siennes, libres. Le dépôt a commencé : docs/mesurer.md (façon de mesurer) et mesures/campagne.md (cotes à relever en premier).

## Pistes pour commencer

- Liste ordonnée des réglages avec cote cible et tolérance
- Fiches de réglage remplissables
- Outils libres (calibres imprimables)

## Calculs à faire

Tolérances issues de l'analyse de chaîne de cotes (Q-MEC-10).

## Mesures à faire

Temps de réglage, cotes avant et après.

## Pièces concernées

- P-CLA-BARRES-GA : Barre de guide et barre arrière (Front rail and back rail), voir [Clavier](../systemes/S-CLA.md)
- P-CLA-RONDELLES : Rondelles de balancier et de guide (Balance and front rail punchings), voir [Clavier](../systemes/S-CLA.md)
- P-CLA-FEUTRE-AV : Feutre de barre de guide (Front rail felt), voir [Clavier](../systemes/S-CLA.md)
- P-MEC-POUPEE-D : Poupée d'échappement de droit (Upright let-off button), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-POUPEE-Q : Poupée d'échappement de queue (Grand let-off button), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-VIS-REP : Vis de chute (de répétition) (Drop screw), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-VIS-LEVREP : Vis de réglage du levier de répétition (Repetition lever regulating screw), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-VIS-ECHQ : Vis de réglage de l'échappement de queue (Jack regulating screw), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-BARRE-POUPEES : Barre de poupées (Let-off rail), voir [Mécanique](../systemes/S-MEC.md)
- P-MES-CALIBRES : Règles et calibres de réglage (Regulating gauges), voir [Mesure, réglage et outillage](../systemes/S-MES.md)
- P-MES-BANC-MEC : Gabarit de mécanique (banc d'une note) (Action model (one-note jig)), voir [Mesure, réglage et outillage](../systemes/S-MES.md)
- P-MES-OUTILS-AXE : Outils de garniture et d'axe (Bushing and centre pin tools), voir [Mesure, réglage et outillage](../systemes/S-MES.md)

## Sources

- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2e éd., Vestal Press, 1993
- [docs/mesurer.md, Open Source Piano](https://github.com/noronuke/open-source-piano/blob/main/docs/mesurer.md)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-MES-04** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
