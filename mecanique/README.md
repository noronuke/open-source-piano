# Mécanique

**Ce que couvre ce dossier :** Chevalet, échappement, noix ou rouleau, marteaux, étouffoirs, pédales.

**Premier livrable :** La mécanique d'étude : une note de piano droit, puis une note de piano à queue (jalon 1).

**Sécurité :** Sans danger : pas de corde tendue.

**Le modèle de départ :** un modèle paramétrique de la mécanique d'étude existe, écrit en code
(CadQuery, en Python). Chaque cote y est un paramètre nommé, avec sa source et son niveau de
confiance ; chaque pièce a son matériau et son poids ; le mouvement de la touche au marteau est
calculé, et le modèle sort un fichier STEP et une vue 3D. **Il n'est pas encore dans ce dépôt.** Une
partie de ses cotes et de ses formes vient de catalogues de fournisseurs, qu'on ne peut pas publier
sous licence libre : elles seront remplacées par des mesures, puis le modèle sera déposé ici dans
`recherche/`. La mécanique droite n'a encore aucune cote mesurée sur un instrument : c'est l'objet
de la [campagne de mesures](../mesures/campagne.md).

**La question ouverte :** Les cotes estimées du modèle : qui mesure quoi ? La discussion a lieu dans
les [Discussions](https://github.com/noronuke/open-source-piano/discussions) du dépôt, et sur le
[forum](https://open-source-piano.discourse.group/c/mecanique/5), dans la catégorie du même nom.

**Référent :** à nommer.

## Organisation

- `recherche/` : ce qui est en cours. Peut être faux, incomplet, contradictoire.
- `valide/` : ce qui a été relu et essayé. Rien n'y entre sans relecture par le référent.

Les cotes que ce sous-projet partage avec un autre sont dans [`../mesures/interfaces.csv`](../mesures/interfaces.csv).

---

*In English: the action (wippen, escapement, hammer butt or knuckle, hammers, dampers, pedals). First
deliverable: the one-note study action, upright then grand (milestone 1). A parametric model of it
exists as code (CadQuery): every dimension is a named parameter with its source and confidence level,
every part has its material and weight, the motion is computed, and it outputs STEP and a 3D view. It
is not in this repository yet: some of its dimensions and shapes come from supplier catalogues, which
cannot be published under an open licence, and will first be replaced by measurements. None of the
upright's dimensions has been measured on an instrument yet: see the
[measurement drive](../mesures/campagne.md).*
