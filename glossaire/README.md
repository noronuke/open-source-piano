# Le glossaire du piano en plusieurs langues

[`glossaire.csv`](glossaire.csv) : 89 termes en français et en anglais, la plupart en allemand, une
partie en italien et en espagnol.

**Il a été amorcé par une seule personne. Aucune ligne n'a encore été relue par quelqu'un dont c'est
la langue de métier.** Prenez-le pour ce qu'il est : un point de départ à corriger.

## Les colonnes

| Colonne | Contenu |
|---|---|
| `id` | Un numéro qui ne change jamais, pour citer un terme |
| `domaine` | instrument, meuble, structure, table, cordes, clavier, mecanique, pedales, travail, materiaux |
| `fr`, `en`, `de`, `it`, `es` | Le terme dans chaque langue |
| `a_verifier` | Les langues où le terme proposé est le plus incertain |
| `note` | Une précision, un faux ami, une variante |

## Les règles

1. **Une case vide vaut mieux qu'un mot inventé.** Si vous ne savez pas, laissez vide.
2. **Un seul terme par case**, le plus courant en atelier. Les variantes vont dans `note`.
3. **Les faux amis s'écrivent.** « Chevalet » désigne en français une pièce de la mécanique et une
   pièce de la table ; « barrage » le dos du piano droit ou les barres de la table.
4. **Ajouter une langue,** c'est ajouter une colonne, avec le code de la langue (`ja`, `pt`, `nl`).
5. **Dites d'où vous tenez un terme :** votre atelier, votre école, un catalogue (sans en recopier les
   pages).

Sans git : le formulaire « Glossaire » des
[Issues](https://github.com/noronuke/open-source-piano/issues/new/choose), ou une
[discussion](https://github.com/noronuke/open-source-piano/discussions) ; ou le sujet « [Le
glossaire du piano en plusieurs langues](https://open-source-piano.discourse.group/t/21) » du forum.

---

*In English: [`glossaire.csv`](glossaire.csv) holds 89 piano terms in French and English, most of
them in German, some in Italian and Spanish. It was started by one person and **no line has yet been
reviewed by someone who uses that language at the bench**. Rules: an empty cell is better than an
invented word; one term per cell, the most common in the workshop, variants in `note`; false friends
are written down; adding a language means adding a column with its code (`ja`, `pt`, `nl`); say where
a term comes from. Without git: the "Glossary" form in
[Issues](https://github.com/noronuke/open-source-piano/issues/new/choose), or a
[discussion](https://github.com/noronuke/open-source-piano/discussions).*
