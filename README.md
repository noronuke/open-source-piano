# Open Source Piano

**(PLD, piano libre de droits)**

An acoustic piano whose plans are public and editable. Anyone may study it, build it, repair it,
improve it and sell it, provided they share their improvements.

*Un piano acoustique dont tous les plans sont publics et modifiables. Chacun peut l'étudier, le
fabriquer, le réparer, l'améliorer et le vendre, à condition de partager ses améliorations.*

[English](#english) · [Français](#français)

---

## English

**Where are we?** At the very beginning. As far as we know, nobody has yet published an acoustic
piano under an open licence: there are open hybrid pianos, 3D-printed demonstration actions and
research software, but no acoustic piano. So we do not start with a whole piano. The first object is
a **study action**: a single note of an upright piano, from key to string, to be built with few
tools and regulated like a real one.

A parametric model of this action already exists (code, CadQuery). It is not in this repository yet:
part of its dimensions and shapes come from supplier catalogues, which cannot be published under an
open licence. They will be replaced by measurements first. See [`mecanique/`](mecanique/README.md).

*PLD stands for "piano libre de droits", French for a piano with no rights to pay: building, selling
or modifying it costs nothing in licence fees. The authors keep their copyright and use it for one
thing only: to make sure the piano stays open.*

### Where to start

| You want to | Go to |
|---|---|
| Pick an engineering problem to work on (116 parts, 65 open problems, rated by difficulty and skill, every figure sourced) | [`atlas/`](atlas/README.en.md), the technical atlas (in English) |
| Measure a dimension on a piano | [`mesures/campagne.md`](mesures/campagne.md), then the "Measurement" form in [Issues](https://github.com/noronuke/open-source-piano/issues/new/choose) |
| Translate ten words | [`glossaire/`](glossaire/README.md) |
| Ask a question, share an idea, introduce yourself | [Discussions](https://github.com/noronuke/open-source-piano/discussions) |
| Report an error or a hazard | [Issues](https://github.com/noronuke/open-source-piano/issues/new/choose) |
| Talk, ask, introduce yourself | [The forum](https://open-source-piano.discourse.group) |
| Propose a change | [`CONTRIBUTING.md`](CONTRIBUTING.md) |
| Build something | First read [`DANGERS.md`](DANGERS.md) |

You do not need to know git to take part: post a measurement, a translation or a photo, and a lead
will carry your contribution over into the files and credit you. The forum,
[open-source-piano.discourse.group](https://open-source-piano.discourse.group), is open without a GitHub account, with automatic
translation between French and English: it is the main place to talk.
[Discussions](https://github.com/noronuke/open-source-piano/discussions) stay open as well.

### Sub-projects

Folder names are in French.

| Folder | What it covers | State |
|---|---|---|
| [`mecanique/`](mecanique/README.md) (action) | Wippen, escapement, hammer butt or knuckle, hammers, dampers, pedals | Milestone 1: the model is being prepared for publication |
| [`clavier/`](clavier/README.md) (keyboard) | Keys, key frame, balance rail, bushings, keytops, key leads | A key exists in the model |
| [`cordes/`](cordes/README.md) (strings) | String scale, tensions, inharmonicity | Not started |
| [`table/`](table/README.md) (soundboard) | Soundboard, ribs, bridges | Not started |
| [`barrage/`](barrage/README.md) (back frame, plate, pinblock) | Everything that holds the string tension | Not started |
| [`meuble/`](meuble/README.md) (case) | The case | Not started |
| [`mesures/`](mesures/README.md) (measurements) | How to measure, what to measure first, shared dimensions | Open |
| [`glossaire/`](glossaire/README.md) (glossary) | Piano vocabulary in several languages | 89 terms, to be reviewed |

### Milestones

0. Foundations: this repository, the forum, the licences, the glossary.
1. The study action, one note.
2. The playable octave.
3. The sounding bench: one octave with its strings.
4. The small study piano, five to six octaves.
5. The piano, 88 notes.

Each milestone has a yes-or-no completion criterion, listed in [`GOUVERNANCE.md`](GOUVERNANCE.md).

### Licences

| Content | Licence |
|---|---|
| Drawings, 3D models, dimensions, bills of materials | [CERN-OHL-S-2.0](LICENSES/CERN-OHL-S-2.0.txt) |
| Texts, guides, photos, diagrams, glossary | [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt) |
| Software | [GPL-3.0-or-later](LICENSES/GPL-3.0-or-later.txt) |

In plain words: you may build and sell; if you modify and distribute, you publish your changes under
the same licence; every instrument says where its plans are. Details in [`LICENCES.md`](LICENCES.md).

### What the project does not do

- No digital piano and no sensors for now: the open [Stem Piano](https://github.com/gzweigle/open-hybrid-piano) project already does that well.
- No copy of a branded instrument. We measure, we understand, we redraw.
- No sales. The project publishes plans; those who build sell what they like.

Everything is provided with no warranty whatsoever. Read [`DANGERS.md`](DANGERS.md) before building.

---

## Français

**Où en est-on ?** Au tout début. À notre connaissance, personne n'a encore publié de piano
acoustique sous licence libre : il existe des pianos hybrides libres, des mécaniques imprimées pour
la démonstration, des logiciels de recherche, pas de piano acoustique. On ne commence donc pas par
un piano entier. Le premier objet est une **mécanique d'étude** : une seule note de piano droit, de
la touche à la corde, à fabriquer avec peu d'outils et à régler comme une vraie.

Un modèle paramétrique de cette mécanique existe déjà (du code, CadQuery). Il n'est pas encore dans
ce dépôt : une partie de ses cotes et de ses formes vient de catalogues de fournisseurs, qu'on ne
peut pas publier sous licence libre. Elles seront d'abord remplacées par des mesures. Voir
[`mecanique/`](mecanique/README.md).

*« Libre de droits » : personne n'a de droits à payer pour fabriquer, vendre ou modifier ce piano.
Les auteurs gardent leur droit d'auteur et ne s'en servent que pour une chose : que le piano reste
libre.*

### Par où entrer

| Vous voulez | Allez voir |
|---|---|
| Choisir une problématique d'ingénierie à attaquer (116 pièces, 65 questions ouvertes, classées par difficulté et compétence, chiffres sourcés) | [`atlas/`](atlas/README.md), l'atlas technique |
| Mesurer une cote sur un piano | [`mesures/campagne.md`](mesures/campagne.md), puis le formulaire « Mesure » des [Issues](https://github.com/noronuke/open-source-piano/issues/new/choose) |
| Traduire dix mots | [`glossaire/`](glossaire/README.md) |
| Poser une question, proposer une idée, vous présenter | [Discussions](https://github.com/noronuke/open-source-piano/discussions) |
| Signaler une erreur ou un danger | [Issues](https://github.com/noronuke/open-source-piano/issues/new/choose) |
| Discuter, demander, se présenter | [Le forum](https://open-source-piano.discourse.group) |
| Proposer une modification | [`CONTRIBUER.md`](CONTRIBUER.md) |
| Fabriquer quelque chose | D'abord [`DANGERS.md`](DANGERS.md) |

Pas besoin de connaître git pour participer : postez une mesure, une traduction ou une photo, un
référent la reporte dans les fichiers en vous citant. Le forum,
[open-source-piano.discourse.group](https://open-source-piano.discourse.group), est ouvert sans compte GitHub, avec la traduction
automatique entre le français et l'anglais : c'est là qu'on discute d'abord. Les
[Discussions](https://github.com/noronuke/open-source-piano/discussions) restent ouvertes.

### Les sous-projets

| Dossier | Ce qu'il couvre | État |
|---|---|---|
| [`mecanique/`](mecanique/README.md) | Chevalet, échappement, noix ou rouleau, marteaux, étouffoirs, pédales | Jalon 1 : le modèle se prépare à la publication |
| [`clavier/`](clavier/README.md) | Touches, châssis, balancier, garnitures | Une touche existe dans le modèle |
| [`cordes/`](cordes/README.md) | Plan de cordes, tensions, inharmonicité | À ouvrir |
| [`table/`](table/README.md) | Table d'harmonie, barres, chevalets | À ouvrir |
| [`barrage/`](barrage/README.md) | Barrage, cadre, sommier : ce qui tient la tension | À ouvrir |
| [`meuble/`](meuble/README.md) | Le meuble | À ouvrir |
| [`mesures/`](mesures/README.md) | Méthode de relevé, cotes à mesurer en premier, cotes partagées | Ouvert |
| [`glossaire/`](glossaire/README.md) | Le vocabulaire en plusieurs langues | 89 termes, à relire |

### Les jalons

0. Les fondations : ce dépôt, le forum, les licences, le glossaire.
1. La mécanique d'étude, une note.
2. L'octave jouable.
3. Le banc sonore : une octave avec ses cordes.
4. Le petit piano d'étude, cinq à six octaves.
5. Le piano, 88 notes.

Chaque jalon a un critère de fin qui se juge par oui ou non : ils sont dans [`GOUVERNANCE.md`](GOUVERNANCE.md).

### Les licences

| Contenu | Licence |
|---|---|
| Plans, modèles 3D, cotes, nomenclatures | [CERN-OHL-S-2.0](LICENSES/CERN-OHL-S-2.0.txt) |
| Textes, notices, photos, schémas, glossaire | [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt) |
| Programmes | [GPL-3.0-or-later](LICENSES/GPL-3.0-or-later.txt) |

En clair : vous pouvez fabriquer et vendre ; si vous modifiez et distribuez, vous publiez vos
modifications sous la même licence ; chaque instrument dit où sont ses plans. Le détail est dans
[`LICENCES.md`](LICENCES.md).

### Ce que le projet ne fait pas

- Pas de piano numérique ni de capteurs pour l'instant : le projet libre [Stem Piano](https://github.com/gzweigle/open-hybrid-piano) le fait déjà bien.
- Pas de copie d'un instrument de marque. On mesure, on comprend, on redessine.
- Pas de vente. Le projet publie des plans ; ceux qui fabriquent vendent ce qu'ils veulent.

Tout est fourni sans aucune garantie. Lisez [`DANGERS.md`](DANGERS.md) avant de fabriquer.
