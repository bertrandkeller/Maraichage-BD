import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import bilan  # noqa: E402

RACINE = Path(__file__).resolve().parent.parent


def ecrire(dossier, chemin, texte):
    fichier = Path(dossier) / chemin
    fichier.parent.mkdir(parents=True, exist_ok=True)
    fichier.write_text(texte, encoding="utf-8")


class LectureFrontMatter(unittest.TestCase):
    def test_lit_les_listes_sur_une_ligne(self):
        fm, _ = bilan.lire_front_matter('---\ntitle: "Motteuse"\netapes: [plants, plantation]\n---\ncorps')
        self.assertEqual(fm["title"], "Motteuse")
        self.assertEqual(fm["etapes"], ["plants", "plantation"])

    def test_ignore_les_commentaires_de_fin_de_ligne(self):
        fm, _ = bilan.lire_front_matter("---\nnature: contrainte    # alea | contrainte\n---\n")
        self.assertEqual(fm["nature"], "contrainte")

    def test_signale_les_listes_multilignes(self):
        fm, _ = bilan.lire_front_matter("---\netapes:\n  - plants\n---\n")
        self.assertEqual(fm[bilan.MULTILIGNE], ["etapes"])


class Verification(unittest.TestCase):
    def base(self, fiches):
        dossier = tempfile.mkdtemp()
        ecrire(dossier, "etapes/plants/_index.md", "---\ntitle: P\ndescription: d\nstatut: idee\n---\n")
        for chemin, texte in fiches.items():
            ecrire(dossier, chemin, texte)
        return bilan.charger(Path(dossier))

    def test_un_lien_inconnu_est_une_erreur(self):
        fiches = self.base({"materiel/m.md": "---\ntitle: M\ndescription: d\nstatut: idee\nliens: [lieux/absent]\n---\n"})
        erreurs = bilan.verifier(fiches)
        self.assertTrue(any("lieux/absent" in e for e in erreurs), erreurs)

    def test_une_etape_inconnue_est_une_erreur(self):
        fiches = self.base({"materiel/m.md": "---\ntitle: M\ndescription: d\nstatut: idee\netapes: [recolte]\n---\n"})
        self.assertTrue(any("etapes/recolte" in e for e in bilan.verifier(fiches)))

    def test_valide_sans_validateur_est_une_erreur(self):
        fiches = self.base({"materiel/m.md": "---\ntitle: M\ndescription: d\nstatut: valide\n---\n"})
        self.assertTrue(any("valide_par" in e for e in bilan.verifier(fiches)))

    def test_statut_inconnu_est_une_erreur(self):
        fiches = self.base({"materiel/m.md": "---\ntitle: M\ndescription: d\nstatut: fini\n---\n"})
        self.assertTrue(any("statut" in e for e in bilan.verifier(fiches)))

    def test_fiche_correcte_sans_erreur(self):
        fiches = self.base({"materiel/m.md": "---\ntitle: M\ndescription: d\nstatut: idee\netapes: [plants]\nliens: [etapes/plants]\n---\n"})
        self.assertEqual(bilan.verifier(fiches), [])


class Bilan(unittest.TestCase):
    def test_compte_la_matrice_et_les_questions(self):
        dossier = tempfile.mkdtemp()
        ecrire(dossier, "etapes/plants/_index.md", "---\ntitle: Plants\ndescription: d\nstatut: idee\n---\n")
        ecrire(dossier, "activites/legumes/_index.md", "---\ntitle: Légumes\ndescription: d\nstatut: idee\n---\n")
        ecrire(dossier, "materiel/m.md",
               "---\ntitle: M\ndescription: d\nstatut: idee\netapes: [plants]\nactivites: [legumes]\n---\n"
               "## Questions au terrain\n\n- [ ] Combien ?\n- [x] Déjà vu\n\nUn chiffre [à vérifier].\n")
        texte = bilan.rediger(bilan.charger(Path(dossier)))
        self.assertIn("| Plants | 1 |", texte)
        self.assertIn("Combien ?", texte)
        self.assertNotIn("Déjà vu", texte)
        self.assertIn("Marqueurs « [à vérifier] » : 1", texte)


class BaseReelle(unittest.TestCase):
    def test_la_base_du_depot_est_coherente(self):
        self.assertEqual(bilan.verifier(bilan.charger(RACINE / "content")), [])


if __name__ == "__main__":
    unittest.main()
