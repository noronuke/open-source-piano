<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-COR-02 · Conception des cordes filées

*[English version](Q-COR-02.en.md)*

| | |
|---|---|
| Système | [Cordes et accord](../systemes/S-COR.md) |
| Difficulté | ●●●●○ 4 (avancé) |
| Statut | ouvert |
| Compétences | Acoustique musicale, Métallurgie et fonderie, Fabrication et usinage |

## La question

Âme, filage simple ou double, matériau du filage : comment dessiner une corde filée juste, peu inharmonique, sans bourdonnement et fabricable ?

## Pourquoi ça compte

Les cordes filées donnent la masse nécessaire aux basses sans la raideur d'une corde pleine. Mal conçues, elles sont inharmoniques, ternes ou bourdonnent.

## Ce qu'on sait déjà

Âme d'acier, un ou deux filages de cuivre ; les fabricants calculent le diamètre du filage pour la fréquence voulue. Le calcul de B pour une corde filée utilise la raideur de l'âme et la masse totale (Fletcher et Rossing, Conklin).

## Pistes pour commencer

- Calculateur libre de cordes filées (masse linéique, B, tension)
- Machine à filer de petite taille (tour) et protocole
- Mesures de B et de durée de son sur cordes faites maison et du commerce

## Calculs à faire

Masse linéique : mu = rho_acier pi d_ame^2 / 4 + somme des couches de filage (rho_cuivre x section x facteur de remplissage). B calculé avec E et d de l'âme seule (approximation).

## Mesures à faire

Masse linéique, B et décroissance de cordes filées de diverses conceptions.

## Pièces concernées

- P-COR-FILEE : Corde filée (Wound string), voir [Cordes et accord](../systemes/S-COR.md)

## Sources

- Conklin H. A., Design and tone in the mechanoacoustic piano. Part III: Piano strings and scale design, JASA 100, 1996
- Fletcher N. H., Rossing T. D., The Physics of Musical Instruments, 2e éd., Springer, 1998
- [Wikipédia (en), Piano wire](https://en.wikipedia.org/wiki/Piano_wire)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-COR-02** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
