<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MEC-11 · Modèle multicorps libre d'une note

*[English version](Q-MEC-11.en.md)*

| | |
|---|---|
| Système | [Mécanique](../systemes/S-MEC.md) |
| Difficulté | ●●●●○ 4 (avancé) |
| Statut | ouvert |
| Compétences | Dynamique et vibrations, Calcul scientifique et programmation, Conception mécanique |

## La question

Écrire un modèle dynamique libre et documenté d'une note complète (touche, mécanique, marteau, corde) qui reproduise les mesures et serve à tester une idée avant de la fabriquer.

## Pourquoi ça compte

Fabriquer un prototype prend des semaines ; un modèle validé permet d'en tester cent en une journée. Les modèles publiés sont décrits dans des articles, rarement fournis en code libre.

## Ce qu'on sait déjà

Hirschkorn, McPhee et Birkett ont publié un modèle multicorps complet d'une mécanique de queue validé par mesures ; Chabassier, Chaigne et Joly simulent corde, table et rayonnement. Nous n'avons pas trouvé de modèle libre complet de la mécanique, code compris (recherche du 27/11/2026) : signalez-en un dans les discussions.

## Pistes pour commencer

- Commencer par la touche et le marteau en vol libre (deux corps), puis ajouter l'échappement
- Python avec intégration numérique simple, contacts par pénalité
- Valider contre les mesures du banc de Q-MES-02

## Calculs à faire

Équations de Lagrange pour chaque corps rigide, contacts modélisés par des ressorts amortis non linéaires, frottement de Coulomb régularisé aux pivots.

## Mesures à faire

Trajectoires de la touche et du marteau, forces au doigt (Q-MES-01, Q-MES-02).

## Pièces concernées

- P-MEC-BASCULE-Q : Chevalet à répétition double (Grand repetition wippen), voir [Mécanique](../systemes/S-MEC.md)
- P-MAR-FEUTRE : Feutre de marteau (Hammer felt), voir [Marteaux et feutres](../systemes/S-MAR.md)
- P-MES-BANC-MEC : Gabarit de mécanique (banc d'une note) (Action model (one-note jig)), voir [Mesure, réglage et outillage](../systemes/S-MES.md)
- P-MES-CAPTEURS : Capteurs (Sensors), voir [Mesure, réglage et outillage](../systemes/S-MES.md)

## Sources

- Hirschkorn M., McPhee J., Birkett S., Dynamic modeling and experimental testing of a piano action mechanism, ASME J. Computational and Nonlinear Dynamics 1, 2006
- Askenfelt A., Jansson E. V., From touch to string vibrations. I: Timing in the grand piano action, JASA 88, 1990
- Askenfelt A., Jansson E. V., From touch to string vibrations. II: The motion of the key and hammer, JASA 90, 1991

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-MEC-11** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
