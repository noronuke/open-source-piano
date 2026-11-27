<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MEC-03 · Échappement : géométrie, sortie et sensation

*[English version](Q-MEC-03.en.md)*

| | |
|---|---|
| Système | [Mécanique](../systemes/S-MEC.md) |
| Difficulté | ●●●○○ 3 (intermédiaire) |
| Statut | ouvert |
| Compétences | Conception mécanique, Dynamique et vibrations, Réglage et harmonisation |

## La question

Comment dessiner le bec d'échappement, la noix ou le rouleau et la poupée pour un échappement net, régulier et peu sensible à l'usure ?

## Pourquoi ça compte

L'échappement libère le marteau juste avant la corde : réglé trop tôt, on perd le contrôle du pianissimo ; trop tard, le marteau bloque sur la corde. Il donne aussi la petite résistance sentie au fond de la touche.

## Ce qu'on sait déjà

Askenfelt et Jansson ont mesuré la chronologie (échappement, vol libre, contact) ; la distance d'échappement est réglée à quelques millimètres de la corde. Les modèles de Hirschkorn et collègues reproduisent l'effort au doigt au passage de l'échappement.

## Pistes pour commencer

- Géométrie du bec et de la noix ou du rouleau en paramétrique, avec frottement au contact
- Garnitures de rouleau alternatives (Q-MAT-06) et effet sur la sensation
- Étude de la dispersion de l'échappement sur 88 notes avec capteurs (Q-MES-02)

## Calculs à faire

Condition d'échappement : la rotation de l'échappement par la poupée doit dégager le bec avant que le marteau ait parcouru la course restante. Vol libre du marteau : t = d / v, avec d de l'ordre de 2 mm et v de 1 à 5 m/s, soit 0,4 à 2 ms.

## Mesures à faire

Distance d'échappement, effort au doigt pendant la course, instant d'échappement par rapport au contact (capteurs optiques).

## Pièces concernées

- P-MEC-ECH-D : Échappement de droit (Upright jack), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-NOIX-D : Noix de droit (Upright hammer butt), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-POUPEE-D : Poupée d'échappement de droit (Upright let-off button), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-ECH-Q : Échappement de queue (Grand jack), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-ROULEAU : Rouleau (Knuckle), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-POUPEE-Q : Poupée d'échappement de queue (Grand let-off button), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-VIS-ECHQ : Vis de réglage de l'échappement de queue (Jack regulating screw), voir [Mécanique](../systemes/S-MEC.md)
- P-MEC-BARRE-POUPEES : Barre de poupées (Let-off rail), voir [Mécanique](../systemes/S-MEC.md)

## Sources

- Askenfelt A., Jansson E. V., From touch to string vibrations. I: Timing in the grand piano action, JASA 88, 1990
- Hirschkorn M., McPhee J., Birkett S., Dynamic modeling and experimental testing of a piano action mechanism, ASME J. Computational and Nonlinear Dynamics 1, 2006
- Reblitz A., Piano Servicing, Tuning, and Rebuilding, 2e éd., Vestal Press, 1993

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-MEC-03** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
