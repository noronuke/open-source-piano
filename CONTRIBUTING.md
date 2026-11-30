# Contributing

*[Version française](CONTRIBUER.md)*

Thank you for being here. There are two doors, and the first one needs no tools.

## Without git: just write

Post a measurement, a translation, a sketch, a photo, a file, a criticism, a build report. A lead
carries your contribution over to this repository and credits you. It is a full contribution.

- **A measurement, an error, a hazard:** the forms in
  [Issues](https://github.com/noronuke/open-source-piano/issues/new/choose). They tell you what to fill in.
- **A question, an idea, an introduction:**
  [Discussions](https://github.com/noronuke/open-source-piano/discussions).
- **The forum:** [open-source-piano.discourse.group](https://open-source-piano.discourse.group), open without a GitHub account,
  translated between French and English. Start with the [charter](https://open-source-piano.discourse.group/t/la-charte-du-forum-les-regles-en-une-page/15).

The first dimensions to measure are listed in [`mesures/campagne.md`](mesures/campagne.md).

## With git: a change proposal

1. Open a discussion first if the change is significant: a shared dimension, a material, a way of
   making something.
2. Work on a branch, propose the change, describe what changes and why.
3. Sign every commit: `git commit -s`. The "Signed-off-by" line is a certificate of origin
   (https://developercertificate.org): you certify that you have the right to give what you give,
   under the project's licences.
4. The sub-project lead reviews. A dimension in `mesures/interfaces.csv` needs the agreement of the
   leads concerned.

## The rules

### 1. Nothing that is not yours

Your own measurements, drawings and photos. No catalogue pages, no course material, no manufacturer's
drawings, no file found without a free licence. A link to the source is always allowed.

A dimension measured on an instrument is a fact: it is free. Just say where you took it. The owner's
name and the serial number are never given.

### 2. An editable source, plus a format everyone can open

| What | Source | Exchange |
|---|---|---|
| 3D parts and assemblies | FreeCAD `.FCStd` (1.1 or later) or CadQuery code `.py` | `.step` |
| Drawings, cutting outlines | `.dxf` or `.svg` | `.pdf` to scale |
| Dimensions, bills of materials | `.csv` (UTF-8, comma, decimal point) | same |
| Texts | Markdown `.md` | same |

If you draw with proprietary software, the `.step` file is mandatory: without it your contribution
cannot go in. Details in [`docs/formats.md`](docs/formats.md) (in French).

### 3. Every dimension says where it comes from

Value, unit, source, confidence level. The levels: *measured, published measurement, supplier,
drawing, standard regulation, estimated, calculated* (in the files: *mesurée, mesure publiée,
fournisseur, dessin, réglage standard, estimée, calculée*). How to measure and report it:
[`docs/mesurer.md`](docs/mesurer.md) (in French) and [`mesures/campagne.md`](mesures/campagne.md).

### 4. Units and notes

Millimetres, grams, newtons, hertz, cents, degrees. Notes by key number, from 1 to 88, followed by the
international name: key 49, A4.

### 5. "Research" is not "validated"

Each sub-project has two folders: `recherche/` (in progress, may be wrong) and `valide/` (reviewed,
tested). Nothing enters `valide/` without review. For anything that bears tension, read
[`DANGERS.md`](DANGERS.md).

### 6. Brands and patents

A brand is cited as the source of a measurement, never as the name of a part. Flag any mechanism you
know to be protected by a patent less than twenty years old.

### 7. File names

Lower case, no accents, no spaces, hyphens. No "v2" or "final": git keeps the versions.

## Proposing a major change

A proposal whose title starts with "Proposal:" (the "Proposal" form in Issues, or a forum topic). Fourteen days of discussion. Without a reasoned objection the proposal passes;
otherwise the lead, then the founder, decides. The decision and its reasons are recorded in
[`decisions/`](decisions/).

## Conduct

See [`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md): we criticise ideas, not people.
