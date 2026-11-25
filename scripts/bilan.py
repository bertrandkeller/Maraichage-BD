#!/usr/bin/env python3
"""Bilan de la base : statuts, matrice, lacunes, questions au terrain et intégrité des liens.

Usage :
    python3 scripts/bilan.py            écrit docs/BILAN.md
    python3 scripts/bilan.py --check    vérifie seulement ; code de sortie 1 en cas d'erreur
"""
import re
import sys
from collections import Counter
from dataclasses import dataclass
from datetime import date
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
CONTENU = RACINE / "content"
SORTIE = RACINE / "docs" / "BILAN.md"

STATUTS = ["idee", "brouillon", "a-confronter", "valide", "a-revoir"]
TAXONOMIES = ["etapes", "activites", "enjeux", "cultures"]
CONNAISSANCE = TAXONOMIES + ["materiel", "techniques", "pratiques"]
MARQUEUR = "[à vérifier]"
MULTILIGNE = "_listes_multilignes"

QUESTION_OUVERTE = re.compile(r"^\s*- \[ \]\s+(\S.*)$", re.MULTILINE)
CLE_VALEUR = re.compile(r"^([A-Za-z_][\w-]*):\s*(.*)$")


@dataclass
class Fiche:
    identifiant: str
    fm: dict
    corps: str

    @property
    def section(self):
        return self.identifiant.split("/")[0]

    def liste(self, cle):
        valeur = self.fm.get(cle, [])
        return valeur if isinstance(valeur, list) else []


def lire_valeur(brute):
    if brute[:1] not in "\"'":
        brute = re.sub(r"\s+#.*$", "", brute)
    brute = brute.strip()
    if brute.startswith("[") and brute.endswith("]"):
        return [x.strip().strip("\"'") for x in brute[1:-1].split(",") if x.strip()]
    return brute.strip("\"'")


def lire_front_matter(texte):
    lignes = texte.splitlines()
    if not lignes or lignes[0].strip() != "---":
        return {}, texte
    fm, multilignes = {}, []
    derniere_cle = None
    for i, ligne in enumerate(lignes[1:], start=1):
        if ligne.strip() == "---":
            if multilignes:
                fm[MULTILIGNE] = multilignes
            return fm, "\n".join(lignes[i + 1:])
        if re.match(r"^\s+-\s", ligne) and derniere_cle and derniere_cle not in multilignes:
            multilignes.append(derniere_cle)
            continue
        m = CLE_VALEUR.match(ligne)
        if m:
            derniere_cle = m.group(1)
            fm[derniere_cle] = lire_valeur(m.group(2))
    return {}, texte


def identifiant(chemin, contenu):
    relatif = chemin.relative_to(contenu).as_posix()
    if relatif == "_index.md":
        return ""
    if relatif.endswith("/_index.md"):
        return relatif[: -len("/_index.md")]
    if relatif.endswith("/index.md"):
        return relatif[: -len("/index.md")]
    return relatif[: -len(".md")]


def charger(contenu=CONTENU):
    """Toutes les pages du contenu, indexées par identifiant (section/slug)."""
    fiches = {}
    for chemin in sorted(contenu.rglob("*.md")):
        fm, corps = lire_front_matter(chemin.read_text(encoding="utf-8"))
        ident = identifiant(chemin, contenu)
        if ident:
            fiches[ident] = Fiche(ident, fm, corps)
    return fiches


def est_fiche(fiche):
    """Les index de section sans statut sont des pages de navigation, pas des fiches."""
    return "/" in fiche.identifiant or "statut" in fiche.fm


def verifier(fiches):
    erreurs = []
    for f in (f for f in fiches.values() if est_fiche(f)):
        ou = f"content/{f.identifiant}"
        for cle in ("title", "description", "statut"):
            if not f.fm.get(cle):
                erreurs.append(f"{ou} : champ « {cle} » manquant")
        statut = f.fm.get("statut")
        if statut and statut not in STATUTS:
            erreurs.append(f"{ou} : statut « {statut} » inconnu ({', '.join(STATUTS)})")
        if statut == "valide":
            for cle in ("valide_par", "valide_le"):
                if not f.fm.get(cle):
                    erreurs.append(f"{ou} : statut valide sans « {cle} »")
        for cle in f.fm.get(MULTILIGNE, []):
            erreurs.append(f"{ou} : liste « {cle} » sur plusieurs lignes, l'écrire entre crochets sur une ligne")
        cibles = [(cle, f"{cle}/{v}") for cle in TAXONOMIES for v in f.liste(cle)]
        cibles += [("sources", f"sources/{v}") for v in f.liste("sources")]
        cibles += [("liens", v) for v in f.liste("liens")]
        for cle, cible in cibles:
            if cible not in fiches:
                erreurs.append(f"{ou} : « {cle} » renvoie à « {cible} », qui n'existe pas")
    return erreurs


def titre(fiches, ident):
    fiche = fiches.get(ident)
    return fiche.fm.get("title", ident) if fiche else ident


def termes(fiches, taxonomie):
    trouves = [f for f in fiches.values() if f.identifiant.startswith(taxonomie + "/")]
    return sorted(trouves, key=lambda f: (int(f.fm.get("weight") or 0), f.fm.get("title", "")))


def tableau(entetes, lignes):
    sortie = ["| " + " | ".join(entetes) + " |", "|" + "---|" * len(entetes)]
    sortie += ["| " + " | ".join(str(c) for c in ligne) + " |" for ligne in lignes]
    return sortie


def rediger(fiches):
    liste = [f for f in fiches.values() if est_fiche(f)]
    statuts = Counter(f.fm.get("statut", "?") for f in liste)
    marqueurs = sum(f.corps.count(MARQUEUR) for f in liste)
    questions = {f.identifiant: QUESTION_OUVERTE.findall(f.corps) for f in liste}
    questions = {k: v for k, v in questions.items() if v}

    l = [
        "# Bilan de la base",
        "",
        f"> Généré le {date.today().isoformat()} par `scripts/bilan.py`. Ne pas modifier à la main.",
        "",
        "## En bref",
        "",
        f"- Fiches : {len(liste)}",
        f"- Validées par le terrain : {statuts.get('valide', 0)}",
        f"- Marqueurs « {MARQUEUR} » : {marqueurs}",
        f"- Questions ouvertes au terrain : {sum(len(v) for v in questions.values())}",
        "",
        "## Statuts par famille",
        "",
    ]
    sections = sorted({f.section for f in liste})
    l += tableau(["Famille"] + STATUTS, [
        [s] + [sum(1 for f in liste if f.section == s and f.fm.get("statut") == st) or "·" for st in STATUTS]
        for s in sections
    ])

    etapes, activites = termes(fiches, "etapes"), termes(fiches, "activites")
    l += ["", "## Matrice étapes × activités", "",
          "Nombre de fiches étiquetées à la fois par l'étape et l'activité. Les « · » sont les trous de la base.", ""]
    noms_act = [a.identifiant.split("/")[1] for a in activites]
    l += tableau(["Étape"] + [a.fm.get("title", "") for a in activites], [
        [e.fm.get("title", "")] + [
            sum(1 for f in liste if e.identifiant.split("/")[1] in f.liste("etapes") and a in f.liste("activites")) or "·"
            for a in noms_act
        ]
        for e in etapes
    ])

    l += ["", "## Couverture des enjeux", ""]
    l += tableau(["Enjeu", "Fiches liées"], [
        [e.fm.get("title", ""), sum(1 for f in liste if e.identifiant.split("/")[1] in f.liste("enjeux")) or "·"]
        for e in termes(fiches, "enjeux")
    ])

    sans_source = [f for f in liste if f.section in CONNAISSANCE and not f.liste("sources")]
    l += ["", "## Fiches de connaissance sans source", ""]
    l += [f"- `{f.identifiant}` ({f.fm.get('statut', '?')})" for f in sans_source] or ["Aucune."]

    cites = {lien for f in liste if f.section == "projets" for lien in f.liste("liens")}
    utilisees = [f for f in liste if f.section in CONNAISSANCE and f.identifiant in cites]
    l += ["", "## Fiches utilisées par un récit", "",
          "Fiches de connaissance citées dans les `liens` d'un projet : ce sont les priorités de validation.", ""]
    l += [f"- `{f.identifiant}` ({f.fm.get('statut', '?')})" for f in utilisees] or ["Aucune."]

    l += ["", "## Questions ouvertes au terrain", "",
          "À piocher chaque semaine : cinq questions pour le maraîcher.", ""]
    for ident in sorted(questions):
        l += [f"### {titre(fiches, ident)} — `{ident}`", ""]
        l += [f"- [ ] {q}" for q in questions[ident]]
        l.append("")
    return "\n".join(l).rstrip() + "\n"


def main(argv):
    fiches = charger()
    erreurs = verifier(fiches)
    for e in erreurs:
        print(e, file=sys.stderr)
    if "--check" in argv:
        print(f"{len(erreurs)} erreur(s)." if erreurs else "Base cohérente.")
        return 1 if erreurs else 0
    SORTIE.write_text(rediger(fiches), encoding="utf-8")
    print(f"{SORTIE.relative_to(RACINE)} écrit ({len(erreurs)} erreur(s) d'intégrité).")
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
