#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Open Source Piano contributors
# SPDX-License-Identifier: GPL-3.0-or-later
"""Génère les pages Markdown de l'atlas, en français et en anglais, à partir de catalogue.json (source unique).

Usage : python3 atlas/generer.py          (depuis la racine du dépôt ou depuis atlas/)
        python3 atlas/generer.py --verifier  (contrôle seulement, n'écrit rien)

Bibliothèque standard seulement. Ne modifiez jamais les .md générés à la main :
modifiez catalogue.json, puis relancez ce script.

Langues : chaque texte français a sa traduction anglaise dans la clé voisine suffixée _en
(titre / titre_en, fonction / fonction_en...). Une traduction manquante n'empêche rien : la page
anglaise reprend alors le texte français, et --verifier compte les traductions qui manquent.
Pages écrites : README.md et README.en.md, pieces.md et pieces.en.md, systemes/S-*.md et
S-*.en.md, problematiques/Q-*.md et Q-*.en.md.
"""
import json
import os
import sys
from collections import defaultdict

ICI = os.path.dirname(os.path.abspath(__file__))
CATALOGUE = os.path.join(ICI, "catalogue.json")
ENTETE = "<!-- Fichier généré par atlas/generer.py depuis atlas/catalogue.json : ne pas modifier à la main. -->\n\n"
STATUTS = ("ouvert", "en cours", "exploré")
DISCUSSIONS = "https://github.com/noronuke/open-source-piano/discussions"

# Textes fixes des pages, par langue
TX = {
    "fr": {
        "niveaux": {1: "accessible", 2: "abordable", 3: "intermédiaire", 4: "avancé", 5: "recherche"},
        "statuts": {"ouvert": "ouvert", "en cours": "en cours", "exploré": "exploré"},
        "autre": "English version", "retour": "Retour à l'atlas", "systeme": "Système", "difficulte": "Difficulté",
        "statut": "Statut", "competences": "Compétences", "question": "La question", "pourquoi": "Pourquoi ça compte",
        "etat": "Ce qu'on sait déjà", "pistes": "Pistes pour commencer", "calculs": "Calculs à faire",
        "mesures": "Mesures à faire", "pieces_conc": "Pièces concernées", "voir": "voir", "sources": "Sources",
        "problematiques": "Problématiques", "pieces": "Pièces", "id": "Id", "titre": "Titre", "piece": "Pièce",
        "fonction": "Fonction", "materiaux": "Matériaux actuels", "og": "Ordres de grandeur",
        "src_pieces": "Sources des pièces",
        "s_y_mettre": "Pour s'y mettre",
        "s_y_mettre_txt": ("Ouvrez une [discussion]({d}) en citant **{id}** dans le titre : dites ce que vous allez essayer, "
                           "puis partagez vos calculs et vos mesures. Une valeur marquée « à relever » ou « à mesurer » attend une mesure : "
                           "c'est une bonne première contribution."),
        "nomenclature": "Nomenclature des pièces ({n})", "nomenclature_sous": "Piano droit et piano à queue.",
    },
    "en": {
        "niveaux": {1: "entry", 2: "approachable", 3: "intermediate", 4: "advanced", 5: "research"},
        "statuts": {"ouvert": "open", "en cours": "in progress", "exploré": "explored"},
        "autre": "Version française", "retour": "Back to the atlas", "systeme": "System", "difficulte": "Difficulty",
        "statut": "Status", "competences": "Skills", "question": "The question", "pourquoi": "Why it matters",
        "etat": "What is already known", "pistes": "Ways to start", "calculs": "Calculations to do",
        "mesures": "Measurements to make", "pieces_conc": "Parts concerned", "voir": "see", "sources": "Sources",
        "problematiques": "Problems", "pieces": "Parts", "id": "Id", "titre": "Title", "piece": "Part",
        "fonction": "Function", "materiaux": "Current materials", "og": "Orders of magnitude",
        "src_pieces": "Sources for the parts",
        "s_y_mettre": "Getting started",
        "s_y_mettre_txt": ("Open a [Discussion]({d}) quoting **{id}** in the title: say what you are going to try, "
                           "then share your calculations and measurements. A value marked « à relever » or « à mesurer » "
                           "(to be measured) is waiting for a measurement: a good first contribution."),
        "nomenclature": "Bill of parts ({n})", "nomenclature_sous": "Upright and grand piano.",
    },
}
CHAMPS_EN = {
    "systemes": ("description",),
    "competences": ("nom", "description"),
    "pieces": ("fonction", "materiaux_actuels", "ordres_de_grandeur"),
    "problematiques": ("titre", "enonce", "pourquoi", "etat_de_l_art", "pistes", "calculs", "mesures"),
}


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
        if q["difficulte"] not in TX["fr"]["niveaux"]:
            err.append(f"{q['id']} : difficulté hors de 1 à 5")
        if q["statut"] not in STATUTS:
            err.append(f"{q['id']} : statut inconnu {q['statut']}")
        if "pistes_en" in q and len(q["pistes_en"]) != len(q["pistes"]):
            err.append(f"{q['id']} : pistes_en n'a pas autant d'éléments que pistes")
    return err


def traductions_manquantes(c):
    manque = []
    for k, champs in CHAMPS_EN.items():
        for o in c[k]:
            for ch in champs:
                if o.get(ch) and not o.get(ch + "_en"):
                    manque.append(f"{o['id']}.{ch}_en")
    return manque


def tr(o, champ, lang):
    """Texte d'un champ dans la langue voulue (repli sur le français si la traduction manque)."""
    if lang == "en" and o.get(champ + "_en"):
        return o[champ + "_en"]
    return o.get(champ, "")


def nom(o, lang):
    return o["nom_en"] if lang == "en" and o.get("nom_en") else o["nom"]


def cel(t):
    """Texte sûr pour une cellule de tableau Markdown."""
    return (t or "").replace("|", "/").replace("\n", " ")


def suffixe(lang):
    return ".en.md" if lang == "en" else ".md"


def niveau(d, lang):
    return f"{'●' * d}{'○' * (5 - d)} {d} ({TX[lang]['niveaux'][d]})"


def lien_q(q, depuis, lang):
    pre = {"racine": "problematiques/", "sys": "../problematiques/", "q": ""}[depuis]
    return f"[{q['id']}]({pre}{q['id']}{suffixe(lang)})"


def lien_s(s, depuis, lang):
    pre = {"racine": "systemes/", "sys": "", "q": "../systemes/"}[depuis]
    return f"[{nom(s, lang)}]({pre}{s['id']}{suffixe(lang)})"


def lien_src(src, lang="fr"):
    titre = src["titre_en"] if lang == "en" and src.get("titre_en") else src["titre"]
    return f"[{titre}]({src['url']})" if src.get("url") else titre


def bascule(fichier_fr, lang):
    """Ligne de bascule vers l'autre langue (fichier de la même page)."""
    base = os.path.basename(fichier_fr)
    autre = base[:-3] + ".en.md" if lang == "fr" else base
    return f"*[{TX[lang]['autre']}]({autre})*\n\n"


def generer(c):
    S = {s["id"]: s for s in c["systemes"]}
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

    for lang in ("fr", "en"):
        X = TX[lang]
        # Une page par système
        for s in c["systemes"]:
            ps = [p for p in c["pieces"] if p["systeme"] == s["id"]]
            qs = [q for q in c["problematiques"] if q["systeme"] == s["id"]]
            autre_nom = s["nom_en"] if lang == "fr" else s["nom"]
            t = [ENTETE, f"# {s['id']} · {nom(s, lang)}\n\n*{autre_nom}*\n\n", bascule(s["id"] + ".md", lang),
                 f"{tr(s, 'description', lang)}\n\n", f"[{X['retour']}](../README{suffixe(lang)})\n\n"]
            t.append(f"## {X['problematiques']} ({len(qs)})\n\n| {X['id']} | {X['titre']} | {X['difficulte']} | {X['competences']} | {X['statut']} |\n|---|---|---|---|---|\n")
            for q in sorted(qs, key=lambda q: (q["difficulte"], q["id"])):
                t.append(f"| {lien_q(q, 'sys', lang)} | {cel(tr(q, 'titre', lang))} | {q['difficulte']} | "
                         f"{', '.join(nom(C[x], lang) for x in q['competences'])} | {X['statuts'][q['statut']]} |\n")
            entete_autre = "English" if lang == "fr" else "Français"
            t.append(f"\n## {X['pieces']} ({len(ps)})\n\n| {X['id']} | {X['piece']} | {entete_autre} | {X['fonction']} | {X['materiaux']} | {X['og']} | {X['problematiques']} |\n|---|---|---|---|---|---|---|\n")
            for p in ps:
                lq = ", ".join(f"[{i}](../problematiques/{i}{suffixe(lang)})" for i in p["problematiques"])
                autre = p["nom_en"] if lang == "fr" else p["nom"]
                t.append(f"| {p['id']} | {cel(nom(p, lang))} | {cel(autre)} | {cel(tr(p, 'fonction', lang))} | "
                         f"{cel(tr(p, 'materiaux_actuels', lang))} | {cel(tr(p, 'ordres_de_grandeur', lang))} | {lq} |\n")
            avec_src = [p for p in ps if p.get("sources")]
            if avec_src:
                t.append(f"\n## {X['src_pieces']}\n\n")
                for p in avec_src:
                    sep, pv = (" : ", " ; ") if lang == "fr" else (": ", "; ")
                    t.append(f"- {p['id']} ({nom(p, lang)}){sep}" + pv.join(lien_src(src, lang) for src in p["sources"]) + "\n")
            ecrire(os.path.join(ICI, "systemes", s["id"] + suffixe(lang)), "".join(t), sorties)

        # Une page par problématique
        for q in c["problematiques"]:
            s = S[q["systeme"]]
            t = [ENTETE, f"# {q['id']} · {tr(q, 'titre', lang)}\n\n", bascule(q["id"] + ".md", lang)]
            t.append(f"| | |\n|---|---|\n| {X['systeme']} | {lien_s(s, 'q', lang)} |\n| {X['difficulte']} | {niveau(q['difficulte'], lang)} |\n"
                     f"| {X['statut']} | {X['statuts'][q['statut']]} |\n")
            t.append(f"| {X['competences']} | {', '.join(nom(C[x], lang) for x in q['competences'])} |\n\n")
            t.append(f"## {X['question']}\n\n{tr(q, 'enonce', lang)}\n\n")
            if q["pourquoi"]:
                t.append(f"## {X['pourquoi']}\n\n{tr(q, 'pourquoi', lang)}\n\n")
            if q["etat_de_l_art"]:
                t.append(f"## {X['etat']}\n\n{tr(q, 'etat_de_l_art', lang)}\n\n")
            pistes = tr(q, "pistes", lang)
            if pistes:
                t.append(f"## {X['pistes']}\n\n" + "".join(f"- {x}\n" for x in pistes) + "\n")
            if q["calculs"]:
                t.append(f"## {X['calculs']}\n\n{tr(q, 'calculs', lang)}\n\n")
            if q["mesures"]:
                t.append(f"## {X['mesures']}\n\n{tr(q, 'mesures', lang)}\n\n")
            ps = pieces_par_q.get(q["id"], [])
            if ps:
                t.append(f"## {X['pieces_conc']}\n\n" + "".join(
                    f"- {p['id']}{' : ' if lang == 'fr' else ': '}{nom(p, lang)} ({p['nom'] if lang == 'en' else p['nom_en']}), {X['voir']} {lien_s(S[p['systeme']], 'q', lang)}\n"
                    for p in ps) + "\n")
            if q["sources"]:
                t.append(f"## {X['sources']}\n\n")
                for src in q["sources"]:
                    t.append(f"- {lien_src(src, lang)}\n")
                t.append("\n")
            t.append(f"## {X['s_y_mettre']}\n\n" + X["s_y_mettre_txt"].format(d=DISCUSSIONS, id=q["id"]) +
                     f"\n\n[{X['retour']}](../README{suffixe(lang)})\n")
            ecrire(os.path.join(ICI, "problematiques", q["id"] + suffixe(lang)), "".join(t), sorties)

        # Nomenclature complète
        sous = "*Bill of parts.* " if lang == "fr" else "*Nomenclature des pièces.* "
        t = [ENTETE, f"# {X['nomenclature'].format(n=len(c['pieces']))}\n\n", bascule("pieces.md", lang),
             f"{sous}{X['nomenclature_sous']} [{X['retour']}](README{suffixe(lang)})\n\n"]
        entete_autre = "English" if lang == "fr" else "Français"
        for s in c["systemes"]:
            ps = [p for p in c["pieces"] if p["systeme"] == s["id"]]
            if not ps:
                continue
            t.append(f"## {lien_s(s, 'racine', lang)} ({len(ps)})\n\n| {X['id']} | {X['piece']} | {entete_autre} | {X['fonction']} |\n|---|---|---|---|\n")
            for p in ps:
                autre = p["nom_en"] if lang == "fr" else p["nom"]
                t.append(f"| {p['id']} | {cel(nom(p, lang))} | {cel(autre)} | {cel(tr(p, 'fonction', lang))} |\n")
            t.append("\n")
        ecrire(os.path.join(ICI, "pieces" + suffixe(lang)), "".join(t), sorties)

        # README de l'atlas
        ecrire(os.path.join(ICI, "README" + suffixe(lang)), readme(c, lang, S, C, q_par_c), sorties)
    return sorties


def readme(c, lang, S, C, q_par_c):
    X = TX[lang]
    nq, np_, nc = len(c["problematiques"]), len(c["pieces"]), len(c["competences"])
    if lang == "fr":
        t = [ENTETE, "# Atlas technique\n\n", "*[English version](README.en.md)*\n\n",
             f"Version du catalogue : {c['version']} · {len(c['systemes'])} systèmes, {np_} pièces, {nq} problématiques, {nc} compétences.\n\n",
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
             f"(voir [CONTRIBUER.md](../CONTRIBUER.md)). Sans git : ouvrez une [discussion]({DISCUSSIONS}) "
             "en citant l'identifiant (par exemple Q-MEC-01). Chaque texte a sa traduction anglaise dans la clé voisine suffixée `_en` ; "
             "une traduction manquante n'empêche rien (la page anglaise reprend le français). Statuts : *ouvert* (personne dessus), "
             "*en cours* (quelqu'un travaille, voir la discussion), *exploré* (résultats publiés, la page dit où).\n\n"]
        titres = ("Systèmes", "Système", "English", "Pièces", "Problématiques", "Problématiques par difficulté",
                  "Problématique", "Compétences", "Statut", "Problématiques par compétence",
                  "*Vous savez faire quelque chose ? Voici où ça sert.*", "Compétence", "Ce que c'est",
                  "*Entre parenthèses : la difficulté.*", "Fichiers", "Fichier", "Rôle")
        fichiers = [("catalogue.json", "Source unique (systèmes, pièces, problématiques, compétences, en français et en anglais)"),
                    ("generer.py", "Génère et vérifie les pages Markdown"),
                    ("pieces.md", "Nomenclature complète"), ("systemes/", "Une page par système (et sa version anglaise `.en.md`)"),
                    ("problematiques/", "Une page par problématique (et sa version anglaise `.en.md`)")]
    else:
        t = [ENTETE, "# Technical atlas\n\n", "*[Version française](README.md)*\n\n",
             f"Catalogue version: {c['version']} · {len(c['systemes'])} systems, {np_} parts, {nq} problems, {nc} skills.\n\n",
             "The atlas maps the piano as an engineering object: **every part**, what it does and what it is made of, "
             "and **the open questions** you can work on, each with the calculations, measurements and skills it needs. "
             "The idea: come in in the morning, pick a problem that suits you, and get going.\n\n",
             "**How to read it.** Start with a system below, or with the table of problems sorted by difficulty "
             "(1: no equipment needed; 5: research topic). Each problem has its page: the question, why it matters, "
             "what is already known (with sources), ways to start, the calculations and the measurements to make. The complete bill of parts is in [pieces.en.md](pieces.en.md).\n\n",
             "**Figures.** Every figure is taken from a cited source (book, paper, patent, standard) or computed in the calculation note "
             "from stated assumptions (\"worked example\"). A value that could not be sourced is not given: the page says « à relever » "
             "or « à mesurer » (to be measured), and measuring it is a good first contribution. No supplier catalogue dimension and no maker's drawing "
             "is reproduced here.\n\n",
             "**How to contribute.** The single source is [`catalogue.json`](catalogue.json) (keys in French, English text in the neighbouring "
             "`_en` keys). To add a part, a problem, a source or a measurement: edit this file, run `python3 atlas/generer.py` (Python 3, nothing "
             f"to install), and propose the change (see [CONTRIBUTING.md](../CONTRIBUTING.md)). Without git: open a [Discussion]({DISCUSSIONS}) "
             "quoting the identifier (for example Q-MEC-01). A missing translation breaks nothing (the English page falls back to the French text). "
             "Statuses: *open* (nobody on it), *in progress* (someone is working, see the discussion), *explored* (results published, the page says where).\n\n"]
        titres = ("Systems", "System", "Français", "Parts", "Problems", "Problems by difficulty",
                  "Problem", "Skills", "Status", "Problems by skill",
                  "*You know how to do something? Here is where it helps.*", "Skill", "What it is",
                  "*In brackets: the difficulty.*", "Files", "File", "Role")
        fichiers = [("catalogue.json", "Single source (systems, parts, problems, skills, in French and English)"),
                    ("generer.py", "Generates and checks the Markdown pages"),
                    ("pieces.en.md", "Complete bill of parts"), ("systemes/", "One page per system (`.en.md` in English)"),
                    ("problematiques/", "One page per problem (`.en.md` in English)")]
    (T_SYS, T_S, T_AUTRE, T_PC, T_PB, T_DIFF, T_P, T_COMP, T_ST, T_PARC, T_INV, T_C, T_CE, T_PAR, T_F, T_FI, T_R) = titres
    t.append(f"## {T_SYS}\n\n| Id | {T_S} | {T_AUTRE} | {T_PC} | {T_PB} |\n|---|---|---|---|---|\n")
    for s in c["systemes"]:
        n1 = sum(1 for p in c["pieces"] if p["systeme"] == s["id"])
        n2 = sum(1 for q in c["problematiques"] if q["systeme"] == s["id"])
        autre = s["nom_en"] if lang == "fr" else s["nom"]
        t.append(f"| {s['id']} | {lien_s(s, 'racine', lang)} | {autre} | {n1} | {n2} |\n")
    t.append(f"\n## {T_DIFF}\n\n")
    for d in range(1, 6):
        qs = [q for q in c["problematiques"] if q["difficulte"] == d]
        if not qs:
            continue
        t.append(f"### {'●' * d}{'○' * (5 - d)} {d} : {X['niveaux'][d]} ({len(qs)})\n\n| Id | {T_P} | {T_S} | {T_COMP} | {T_ST} |\n|---|---|---|---|---|\n")
        for q in qs:
            t.append(f"| {lien_q(q, 'racine', lang)} | {cel(tr(q, 'titre', lang))} | {nom(S[q['systeme']], lang)} | "
                     f"{', '.join(nom(C[x], lang) for x in q['competences'])} | {X['statuts'][q['statut']]} |\n")
        t.append("\n")
    t.append(f"## {T_PARC}\n\n{T_INV}\n\n| {T_C} | {T_CE} | {T_PB} |\n|---|---|---|\n")
    for x in c["competences"]:
        qs = sorted(q_par_c.get(x["id"], []), key=lambda q: (q["difficulte"], q["id"]))
        liens = ", ".join("%s (%d)" % (lien_q(q, "racine", lang), q["difficulte"]) for q in qs) or "-"
        t.append(f"| **{cel(nom(x, lang))}** ({x['id']}) | {cel(tr(x, 'description', lang))} | {liens} |\n")
    t.append(f"\n{T_PAR}\n\n## {T_F}\n\n| {T_FI} | {T_R} |\n|---|---|\n")
    for f, r in fichiers:
        t.append(f"| [`{f}`]({f}) | {r} |\n")
    return "".join(t)


def ecrire(chemin, texte, sorties):
    sorties[chemin] = texte


def main():
    c = charger()
    err = verifier(c)
    if err:
        print("Catalogue incohérent :")
        for e in err:
            print(" -", e)
        sys.exit(1)
    sorties = generer(c)
    manque = traductions_manquantes(c)
    if "--verifier" in sys.argv:
        print(f"Catalogue cohérent : {len(c['pieces'])} pièces, {len(c['problematiques'])} problématiques ; "
              f"traductions anglaises manquantes : {len(manque)}.")
        for m in manque[:20]:
            print(" -", m)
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
    print(f"{len(sorties)} pages écrites ; traductions anglaises manquantes : {len(manque)}.")


if __name__ == "__main__":
    main()
