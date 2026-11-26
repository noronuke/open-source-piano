# Mesures

*English summary at the end.*

Ici vivent la méthode de relevé, la liste des cotes à mesurer en premier, et les **cotes partagées**
entre sous-projets.

- La façon de mesurer et de le dire : [`../docs/mesurer.md`](../docs/mesurer.md).
- Les cotes à relever en premier : [`campagne.md`](campagne.md).
- Les cotes partagées : [`interfaces.csv`](interfaces.csv).

## Les cotes partagées

Deux sous-projets se touchent toujours par quelques cotes : la place du pilote entre le clavier et la
mécanique, le point de frappe entre la mécanique et les cordes, la tension totale entre les cordes et
le barrage. Elles sont toutes dans `interfaces.csv`, et nulle part ailleurs.

**On ne les change pas seul.** Une modification de ce fichier demande l'accord des référents de tous
les sous-projets nommés dans la colonne `entre`. Tout le reste, chaque sous-projet le décide chez lui.

Les six lignes de départ montrent la forme. **Une ligne sans valeur est une cote à établir** : la
colonne `etat` dit si elle attend une mesure ou un calcul.

---

*In English: this folder holds the measuring method ([`../docs/mesurer.md`](../docs/mesurer.md), in
French), the first dimensions to measure ([`campagne.md`](campagne.md), in French and English) and
the dimensions shared between sub-projects ([`interfaces.csv`](interfaces.csv)). A shared dimension
only changes with the agreement of the leads of every sub-project named in the `entre` ("between")
column. A row without a value is a dimension still to be established.*
