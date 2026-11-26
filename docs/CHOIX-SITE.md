# Choix spécifiques — site Maraîchage (atelier BD)

> Charte : [`CHARTE.md`](CHARTE.md) · état projet : [`../PROJECT_STATE.md`](../PROJECT_STATE.md)

## Déclarations Hugo (résumé)

| Clé | Valeur | Rôle |
| --- | --- | --- |
| `params.lowdit.model` | `catalog` | Modèle catalog de minigo (listes, rubriques) |
| `params.lowdit.models.catalog.sheet` | `none` | Aucune feuille de modèle — identité propre documentée |

`sheet = "none"` signifie : le site consomme le kit (rôles, coque, partials) mais **pas** une feuille de modèle `publisher`, `thinktank`, etc. Le rendu est porté par :

- `layouts/_partials/atelier/*` et accueil custom ;
- `assets/css/site-overrides.css` ;
- gelé (humain, 2026-11-26) : repris depuis Brand une fois Brand fini (son `assets/css/marque.css` en tons terre, au même chemin que celui du kit).

Réglage figé dans [`../hugo.toml`](../hugo.toml).

## Compositions locales

| Composition | Usage | Gabarit |
| --- | --- | --- |
| **atelier** | Accueil chemin de fer, boîtes, jalons | `layouts/index.html`, partials `atelier/` |
| **reading** | Fiches matière (intérieur) | layouts section page |
| **document** | Dossier imprimable | sortie `print` si activée |

`params.org = "atelier-bd"` décrit l’organisation éditoriale ; ce n’est pas un substitut à `model`.

## Références

- Guide variations : `lowdit-kit/docs/MODELES.md`
- Revue config : `lowtech-dev-method/plans/done/REVUE-CONFIG-HUGO-VARIATIONS-2026-11-13.md`
