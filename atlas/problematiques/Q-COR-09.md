<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->

# Q-COR-09 · Relever le plan de cordes d'un piano existant

*[English version](Q-COR-09.en.md)*

| | |
|---|---|
| Système | [Cordes et accord](../systemes/S-COR.md) |
| Difficulté | ●○○○○ 1 (accessible) |
| Statut | ouvert |
| Compétences | Métrologie et protocoles d'essai, Accord, Calcul scientifique et programmation |

## La question

Mesurer longueurs parlantes, diamètres et types de cordes de toutes les notes d'un piano, et en déduire tensions et inharmonicité.

## Pourquoi ça compte

Concevoir un plan de cordes (Q-COR-01) et calculer la charge du cadre (Q-CAD-01) demande des plans de référence. Les plans des constructeurs ne sont pas libres ; des relevés sur des pianos réels, oui.

## Ce qu'on sait déjà

Les techniciens relèvent les plans de cordes pour commander des cordes de remplacement ; les relevés sont rarement publiés. Les formules de tension et d'inharmonicité sont classiques (Q-COR-01).

## Pistes pour commencer

- Mesurer chaque longueur parlante (de la terminaison au chevalet) et chaque diamètre au micromètre
- Noter le type de corde (lisse, filée simple, double) et le diamètre extérieur des filées
- Tableur libre : tension, contrainte, B par note, courbes

## Calculs à faire

T = 4 L^2 f^2 mu ; B = pi^3 E d^4 / (64 T L^2) ; contrainte sigma = 4T / (pi d^2). Comparer B calculé et B mesuré (Q-MES-06).

## Mesures à faire

Longueurs parlantes, diamètres, fréquences ; ne pas publier de marque ni de numéro de série, seulement le type d'instrument et sa taille.

## Pièces concernées

- P-COR-LISSE : Corde lisse (Plain string), voir [Cordes et accord](../systemes/S-COR.md)
- P-COR-FILEE : Corde filée (Wound string), voir [Cordes et accord](../systemes/S-COR.md)

## Sources

- Fletcher H., Normal vibration frequencies of a stiff piano string, JASA 36, 1964
- Conklin H. A., Design and tone in the mechanoacoustic piano. Part III: Piano strings and scale design, JASA 100, 1996
- [Wikipédia (en), Piano wire](https://en.wikipedia.org/wiki/Piano_wire)

## Pour s'y mettre

Ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) en citant **Q-COR-09** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.

[Retour à l'atlas](../README.md)
