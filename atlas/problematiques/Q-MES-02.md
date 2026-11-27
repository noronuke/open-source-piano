<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MES-02 · Capteurs de mouvement de la mécanique

*[English version](Q-MES-02.en.md)*

| | |
|---|---|
| Système | [Mesure, réglage et outillage](../systemes/S-MES.md) |
| Difficulté | ●●●○○ 3 (intermédiaire) |
| Statut | ouvert |
| Compétences | Électronique et capteurs, Calcul scientifique et programmation, Métrologie et protocoles d'essai |

## La question

Mesurer en continu la position de la touche et du marteau (vitesse au choc, instant d'échappement) avec un matériel peu coûteux.

## Pourquoi ça compte

Voir ce que fait la mécanique pendant le jeu (vitesse du marteau, instant d'échappement) permet de régler et de comparer objectivement.

## Ce qu'on sait déjà

Askenfelt et Jansson ont instrumenté une mécanique ; les systèmes de reproduction utilisent des capteurs optiques sous les touches et les marteaux.

## Pistes pour commencer

- Capteurs optiques réfléchissants peu coûteux sous touche et marteau
- Acquisition rapide et logiciel libre : pour suivre le marteau à 0,1 mm près à 5 m/s, il faut un point toutes les 20 microsecondes, soit 50 kHz (voir le calcul)
- Vidéo rapide par téléphone en complément

## Calculs à faire

Vitesse du marteau : dérivée de la position ; résolution temporelle nécessaire pour 5 m/s et 0,1 mm : 20 microsecondes.

## Mesures à faire

Position de la touche et du marteau dans le temps.

## Pièces concernées

- P-MES-BANC-MEC : Gabarit de mécanique (banc d'une note) (Action model (one-note jig)), voir [Mesure, réglage et outillage](../systemes/S-MES.md)
- P-MES-CAPTEURS : Capteurs (Sensors), voir [Mesure, réglage et outillage](../systemes/S-MES.md)

## Sources

- Askenfelt A., Jansson E. V., From touch to string vibrations. I: Timing in the grand piano action, JASA 88, 1990
- Askenfelt A., Jansson E. V., From touch to string vibrations. II: The motion of the key and hammer, JASA 90, 1991

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-MES-02** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
