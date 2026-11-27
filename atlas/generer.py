#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Open Source Piano contributors
# SPDX-License-Identifier: GPL-3.0-or-later
"""Génère les pages Markdown de l'atlas à partir de catalogue.json (source unique).

Usage : python3 atlas/generer.py          (depuis la racine du dépôt ou depuis atlas/)
        python3 atlas/generer.py --verifier  (contrôle seulement, n'écrit rien)

Bibliothèque standard seulement. Ne modifiez jamais les .md générés à la main :
modifiez catalogue.json, puis relancez ce script.
"""
import json
import os
import sys
from collections import defaultdict

ICI = os.path.dirname(os.path.abspath(__file__))
CATALOGUE = os.path.join(ICI, "catalogue.json")
ENTETE = "<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->\n\n"
NIVEAUX = {1: "accessible", 2: "abordable", 3: "intermédiaire", 4: "avancé", 5: "recherche"}
LEVELS = {1: "entry", 2: "approachable", 3: "intermediate", 4: "advanced", 5: "research"}
STATUTS = ("ouvert", "en cours", "exploré")


def charger():
    with open(CATALOGUE, encoding="utf-8") as f:
        return json.load(f)


def verifier(c):
    """Renvoie la liste des erreurs de cohérence du catalogue."""
    err = []
    for k in ("version", "systemes", "pieces", "problematiques", "competences"):
        if k not in c:
            err.append(f"clé manquante : {k}")
    if err:
        return err
    ss = {s["id"] for s in c["systemes"]}
    qs = {q["id"] for q in c["problematiques"]}
    cs = {x["id"] for x in c["competences"]}
    for k in ("systemes", "pieces", "problematiques", "competences"):
        ids = [o["id"] for o in c[k]]
        if len(ids) != len(set(ids)):
            err.append(f"identifiant en double dans {k}")
    for p in c["pieces"]:
        if p["systeme"] not in ss:
            err.append(f"{p['id']} : système inconnu {p['systeme']}")
        if not p["problematiques"]:
            err.append(f"{p['id']} : aucune problématique reliée")
        for q in p["problematiques"]:
            if q not in qs:
                err.append(f"{p['id']} : problématique inconnue {q}")
        for src in p.get("sources", []):
            if not isinstance(src, dict) or not src.get("titre"):
                err.append(f"{p['id']} : source mal formée")
    for q in c["problematiques"]:
        if q["systeme"] not in ss:
            err.append(f"{q['id']} : système inconnu {q['systeme']}")
        for x in q["competences"]:
            if x not in cs:
                err.append(f"{q['id']} : compétence inconnue {x}")
        if q["difficulte"] not in NIVEAUX:
            err.append(f"{q['id']} : difficulté hors de 1 à 5")
        if q["statut"] not in STATUTS:
            err.append(f"{q['id']} : statut inconnu {q['statut']}")
    return err


def cel(t):
    """Texte sûr pour une cellule de tableau Markdown."""
    return (t or "").replace("|", "/").replace("\n", " ")


def niveau(d):
    return f"{'●' * d}{'○' * (5 - d)} {d} ({NIVEAUX[d]})"


def lien_q(q, depuis):
    pre = {"racine": "problematiques/", "sys": "../problematiques/", "q": ""}[depuis]
    return f"[{q['id']}]({pre}{q['id']}.md)"


def lien_s(s, depuis):
    pre = {"racine": "systemes/", "sys": "", "q": "../systemes/"}[depuis]
    return f"[{s['nom']}]({pre}{s['id']}.md)"


def lien_src(src):
    return f"[{src['titre']}]({src['url']})" if src.get("url") else src["titre"]


def ecrire(chemin, texte, sorties):
    sorties[chemin] = texte


def generer(c):
    S = {s["id"]: s for s in c["systemes"]}
    Qd = {q["id"]: q for q in c["problematiques"]}
    C = {x["id"]: x for x in c["competences"]}
    pieces_par_q = defaultdict(list)
    for p in c["pieces"]:
        for q in p["problematiques"]:
            pieces_par_q[q].append(p)
    q_par_c = defaultdict(list)
    for q in c["problematiques"]:
        for x in q["competences"]:
            q_par_c[x].append(q)
    sorties = {}

    # Une page par système
    for s in c["systemes"]:
        ps = [p for p in c["pieces"] if p["systeme"] == s["id"]]
        qs = [q for q in c["problematiques"] if q["systeme"] == s["id"]]
        t = [ENTETE, f"# {s['id']} · {s['nom']}\n\n*{s['nom_en']}*\n\n{s['description']}\n\n",
             f"[Retour à l'atlas](../README.md)\n\n"]
        t.append(f"## Problématiques ({len(qs)})\n\n| Id | Titre | Difficulté | Compétences | Statut |\n|---|---|---|---|---|\n")
        for q in sorted(qs, key=lambda q: (q["difficulte"], q["id"])):
            t.append(f"| {lien_q(q, 'sys')} | {cel(q['titre'])} | {q['difficulte']} | {', '.join(C[x]['nom'] for x in q['competences'])} | {q['statut']} |\n")
        t.append(f"\n## Pièces ({len(ps)})\n\n| Id | Pièce | English | Fonction | Matériaux actuels | Ordres de grandeur | Problématiques |\n|---|---|---|---|---|---|---|\n")
        for p in ps:
            lq = ", ".join(f"[{i}](../problematiques/{i}.md)" for i in p["problematiques"])
            t.append(f"| {p['id']} | {cel(p['nom'])} | {cel(p['nom_en'])} | {cel(p['fonction'])} | {cel(p['materiaux_actuels'])} | {cel(p['ordres_de_grandeur'])} | {lq} |\n")
        avec_src = [p for p in ps if p.get("sources")]
        if avec_src:
            t.append("\n## Sources des pièces\n\n")
            for p in avec_src:
                t.append(f"- {p['id']} ({p['nom']}) : " + " ; ".join(lien_src(src) for src in p["sources"]) + "\n")
        ecrire(os.path.join(ICI, "systemes", s["id"] + ".md"), "".join(t), sorties)

    # Une page par problématique
    for q in c["problematiques"]:
        s = S[q["systeme"]]
        t = [ENTETE, f"# {q['id']} · {q['titre']}\n\n"]
        t.append(f"| | |\n|---|---|\n| Système | {lien_s(s, 'q')} |\n| Difficulté | {niveau(q['difficulte'])} |\n| Statut | {q['statut']} |\n")
        t.append(f"| Compétences | {', '.join(C[x]['nom'] for x in q['competences'])} |\n\n")
        t.append(f"## La question\n\n{q['enonce']}\n\n")
        if q["pourquoi"]:
            t.append(f"## Pourquoi ça compte\n\n{q['pourquoi']}\n\n")
        if q["etat_de_l_art"]:
            t.append(f"## Ce qu'on sait déjà\n\n{q['etat_de_l_art']}\n\n")
        if q["pistes"]:
            t.append("## Pistes pour commencer\n\n" + "".join(f"- {x}\n" for x in q["pistes"]) + "\n")
        if q["calculs"]:
            t.append(f"## Calculs à faire\n\n{q['calculs']}\n\n")
        if q["mesures"]:
            t.append(f"## Mesures à faire\n\n{q['mesures']}\n\n")
        ps = pieces_par_q.get(q["id"], [])
        if ps:
            t.append("## Pièces concernées\n\n" + "".join(
                f"- {p['id']} : {p['nom']} ({p['nom_en']}), voir {lien_s(S[p['systeme']], 'q')}\n" for p in ps) + "\n")
        if q["sources"]:
            t.append("## Sources\n\n")
            for src in q["sources"]:
                t.append(f"- {lien_src(src)}\n")
            t.append("\n")
        t.append("## Pour s'y mettre\n\nOuvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) "
                 f"en citant **{q['id']}** dans le titre : dites ce que vous allez essayer, puis partagez vos calculs et vos mesures. "
                 "Une valeur marquée « à relever » ou « à mesurer » attend une mesure : c'est une bonne première contribution.\n\n"
                 "[Retour à l'atlas](../README.md)\n")
        ecrire(os.path.join(ICI, "problematiques", q["id"] + ".md"), "".join(t), sorties)

    # Nomenclature complète
    t = [ENTETE, f"# Nomenclature des pièces ({len(c['pieces'])})\n\n*Bill of parts.* Piano droit et piano à queue. [Retour à l'atlas](README.md)\n\n"]
    for s in c["systemes"]:
        ps = [p for p in c["pieces"] if p["systeme"] == s["id"]]
        if not ps:
            continue
        t.append(f"## {lien_s(s, 'racine')} ({len(ps)})\n\n| Id | Pièce | English | Fonction |\n|---|---|---|---|\n")
        for p in ps:
            t.append(f"| {p['id']} | {cel(p['nom'])} | {cel(p['nom_en'])} | {cel(p['fonction'])} |\n")
        t.append("\n")
    ecrire(os.path.join(ICI, "pieces.md"), "".join(t), sorties)

    # README de l'atlas
    nq, np_, nc = len(c["problematiques"]), len(c["pieces"]), len(c["competences"])
    t = [ENTETE, "# Atlas technique · Technical atlas\n\n",
         f"Version du catalogue : {c['version']} · {len(c['systemes'])} systèmes, {np_} pièces, {nq} problématiques, {nc} compétences.\n\n",
         "## Français\n\n",
         "L'atlas est la carte du piano comme objet d'ingénierie : **chaque pièce**, ce qu'elle fait, en quoi elle est faite, "
         "et **les questions ouvertes** qu'on peut attaquer, avec les calculs, les mesures et les compétences qu'elles demandent. "
         "L'idée : arriver le matin, choisir une problématique à sa mesure, et s'y mettre.\n\n",
         "**Comment lire.** Commencez par un système ci-dessous, ou par le tableau des problématiques classées par difficulté "
         "(1 : accessible sans matériel ; 5 : sujet de recherche). Chaque problématique a sa page : la question, pourquoi elle compte, "
         "ce qu'on sait déjà (avec sources), des pistes, les calculs et les mesures à faire. La nomenclature complète est dans [pieces.md](pieces.md).\n\n",
         "**Chiffres.** Chaque chiffre est tiré d'une source citée (ouvrage, article, brevet, norme) ou calculé dans la note de calcul "
         "à partir d'hypothèses écrites (« exemple calculé »). Une valeur qu'on n'a pas pu sourcer n'est pas donnée : la fiche dit « à relever » "
         "ou « à mesurer », et la mesurer est une bonne première contribution. Aucune cote de catalogue de fournisseur ni de plan de constructeur "
         "n'est reprise ici.\n\n",
         "**Comment contribuer.** La source unique est [`catalogue.json`](catalogue.json). Pour ajouter une pièce, une problématique, une source "
         "ou une mesure : modifiez ce fichier, lancez `python3 atlas/generer.py` (Python 3, rien à installer), et proposez la modification "
         "(voir [CONTRIBUER.md](../CONTRIBUER.md)). Sans git : ouvrez une [discussion](https://github.com/noronuke/open-source-piano/discussions) "
         "en citant l'identifiant (par exemple Q-MEC-01). Statuts : *ouvert* (personne dessus), *en cours* (quelqu'un travaille, voir la discussion), "
         "*exploré* (résultats publiés, la page dit où).\n\n",
         "## English\n\n",
         "The atlas maps the piano as an engineering object: every part, what it does and what it is made of, and the open questions "
         "you can work on, each with the calculations, measurements and skills it needs, rated 1 (entry level) to 5 (research). "
         "Pages are in French; English names are given for every part and system. The single source is [`catalogue.json`](catalogue.json) "
         "(keys in French, `*_en` fields in English); the Markdown pages are generated by `python3 atlas/generer.py` (standard library only). "
         "Every figure is taken from a cited source or computed in the calculation note from stated assumptions; values not yet sourced "
         "are marked « à relever » (to be measured). To contribute, edit the JSON and regenerate, "
         "or open a [Discussion](https://github.com/noronuke/open-source-piano/discussions) quoting the identifier (e.g. Q-MEC-01).\n\n",
         "## Systèmes · Systems\n\n| Id | Système | System | Pièces | Problématiques |\n|---|---|---|---|---|\n"]
    for s in c["systemes"]:
        n1 = sum(1 for p in c["pieces"] if p["systeme"] == s["id"])
        n2 = sum(1 for q in c["problematiques"] if q["systeme"] == s["id"])
        t.append(f"| {s['id']} | {lien_s(s, 'racine')} | {s['nom_en']} | {n1} | {n2} |\n")
    t.append("\n## Problématiques par difficulté · Problems by difficulty\n\n")
    for d in range(1, 6):
        qs = [q for q in c["problematiques"] if q["difficulte"] == d]
        if not qs:
            continue
        t.append(f"### {'●' * d}{'○' * (5 - d)} {d} : {NIVEAUX[d]} · {LEVELS[d]} ({len(qs)})\n\n| Id | Problématique | Système | Compétences | Statut |\n|---|---|---|---|---|\n")
        for q in qs:
            t.append(f"| {lien_q(q, 'racine')} | {cel(q['titre'])} | {S[q['systeme']]['nom']} | {', '.join(C[x]['nom'] for x in q['competences'])} | {q['statut']} |\n")
        t.append("\n")
    t.append("## Problématiques par compétence · Problems by skill\n\n*Vous savez faire quelque chose ? Voici où ça sert.*\n\n| Compétence | Ce que c'est | Problématiques |\n|---|---|---|\n")
    for x in c["competences"]:
        qs = sorted(q_par_c.get(x["id"], []), key=lambda q: (q["difficulte"], q["id"]))
        liens = ", ".join("%s (%d)" % (lien_q(q, "racine"), q["difficulte"]) for q in qs) or "-"
        t.append(f"| **{cel(x['nom'])}** ({x['id']}) | {cel(x['description'])} | {liens} |\n")
    t.append("\n*Entre parenthèses : la difficulté.*\n\n## Fichiers\n\n"
             "| Fichier | Rôle |\n|---|---|\n"
             "| [`catalogue.json`](catalogue.json) | Source unique (systèmes, pièces, problématiques, compétences) |\n"
             "| [`generer.py`](generer.py) | Génère et vérifie les pages Markdown |\n"
             "| [`pieces.md`](pieces.md) | Nomenclature complète |\n"
             "| [`systemes/`](systemes/) | Une page par système |\n"
             "| [`problematiques/`](problematiques/) | Une page par problématique |\n")
    ecrire(os.path.join(ICI, "README.md"), "".join(t), sorties)
    return sorties


def main():
    c = charger()
    err = verifier(c)
    if err:
        print("Catalogue incohérent :")
        for e in err:
            print(" -", e)
        sys.exit(1)
    sorties = generer(c)
    if "--verifier" in sys.argv:
        print(f"Catalogue cohérent : {len(c['pieces'])} pièces, {len(c['problematiques'])} problématiques.")
        return
    for d in ("systemes", "problematiques"):
        os.makedirs(os.path.join(ICI, d), exist_ok=True)
    attendus = set(sorties)
    for d in ("systemes", "problematiques"):
        for f in os.listdir(os.path.join(ICI, d)):
            p = os.path.join(ICI, d, f)
            if f.endswith(".md") and p not in attendus:
                os.remove(p)  # page d'un identifiant retiré du catalogue
    for chemin, texte in sorties.items():
        with open(chemin, "w", encoding="utf-8") as f:
            f.write(texte)
    print(f"{len(sorties)} pages écrites.")


if __name__ == "__main__":
    main()
