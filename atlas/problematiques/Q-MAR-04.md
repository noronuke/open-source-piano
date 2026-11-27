<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-MAR-04 · Masse du marteau et point de frappe par note

*[English version](Q-MAR-04.en.md)*

| | |
|---|---|
| Système | [Marteaux et feutres](../systemes/S-MAR.md) |
| Difficulté | ●●●○○ 3 (intermédiaire) |
| Statut | ouvert |
| Compétences | Acoustique musicale, Dynamique et vibrations, Calcul scientifique et programmation |

## La question

Comment répartir la masse des marteaux et choisir le point de frappe pour chaque note (timbre, puissance, poids de touche) ?

## Pourquoi ça compte

Le point de frappe (souvent vers 1/7 à 1/9 de la longueur parlante) et la masse du marteau fixent quels harmoniques sont excités et quel poids sent le doigt.

## Ce qu'on sait déjà

Le choix du point de frappe pour éteindre le 7e ou le 9e harmonique est une règle ancienne ; Hall et Conklin montrent que l'effet est plus subtil (durée de contact, masse relative marteau/corde). Conklin rappelle que les livres donnent 1/7 à 1/9 de la longueur parlante, mais que sur les queues modernes ce rapport vaut un peu moins de 1/8 dans les basses, décroît jusque vers le La 4 puis plus vite, et se situe entre 1/12 et 1/17 pour le dernier marteau, placé pour le son le plus fort.

## Pistes pour commencer

- Calculer pour chaque note le rapport masse du marteau / masse de corde
- Simulation corde-marteau (modèle de Chaigne et Askenfelt) pour plusieurs points de frappe
- Courbe libre des masses de marteau par note

## Calculs à faire

Amplitude du mode n excité à la position x0 : proportionnelle à sin(n pi x0 / L) ; nulle si x0 / L = 1/n. Masse de corde : m_c = rho x pi d^2 / 4 x L.

## Mesures à faire

Masse des marteaux, point de frappe réel, spectre de chaque note.

## Pièces concernées

- P-MEC-MANCHE : Manche de marteau (Hammer shank), voir [Mécanique](../systemes/S-MEC.md)
- P-MAR-TETE : Tête de marteau (bois) (Hammer moulding), voir [Marteaux et feutres](../systemes/S-MAR.md)

## Sources

- Conklin H. A., Design and tone in the mechanoacoustic piano. Part I: Piano hammers and tonal effects, JASA 99, 1996
- Chaigne A., Askenfelt A., Numerical simulations of piano strings, JASA 95, 1994
- [Askenfelt A. (dir.), Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/contents.html)
- [Conklin H. A., Piano design factors: their influence on tone and acoustical performance, dans Askenfelt A. (dir.), Five Lectures on the Acoustics of the Piano, KTH, 1990](https://www.speech.kth.se/music/5_lectures/conklin/conklin.html)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-MAR-04** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
