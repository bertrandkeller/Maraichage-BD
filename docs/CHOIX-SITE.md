# Choix spécifiques — site Maraîchage (atelier BD)

> Charte : [`CHARTE.md`](CHARTE.md) · état projet : [`../PROJECT_STATE.md`](../PROJECT_STATE.md)

## Déclarations Hugo (résumé)

| Clé | Valeur | Rôle |
| --- | --- | --- |
| `params.lowdit.siteProfile` | `atelier` | Univers autonome : outil de scénarisation BD, pas catalogue Lowdit |
| `params.lowdit.view` | `none` | Aucune feuille `views/<vue>.css` Minigo — peau locale documentée |

`view = "none"` signifie : le site consomme le **Core technique** Minigo (tokens, coque, partials) mais **pas** une posture éditoriale `publisher`, `thinktank`, etc. Le rendu est porté par :

- `layouts/_partials/atelier/*` et accueil custom ;
- `assets/css/site-overrides.css` ;
- partial local `layouts/_partials/lowdit/view-styles.html` (ne charge une vue que si le resolver en renvoie une).

Sans `view` explicite, un profil `hub` ou vide dériverait vers `thinktank` ou `catalog` : d’où le couple **`atelier` + `none`** figé dans [`../hugo.toml`](../hugo.toml).

## Compositions locales

| Composition | Usage | Gabarit |
| --- | --- | --- |
| **atelier** | Accueil chemin de fer, boîtes, jalons | `layouts/index.html`, partials `atelier/` |
| **reading** | Fiches matière (intérieur) | layouts section page |
| **document** | Dossier imprimable | sortie `print` si activée |

`params.org = "atelier-bd"` décrit l’organisation éditoriale ; ce n’est pas un substitut à `siteProfile`.

## Références

- Guide variations : `lowdit-brand/brand/GUIDE-VARIATIONS-STYLES-REDACTEUR.md`
- Revue config : `lowtech-dev-method/plans/done/REVUE-CONFIG-HUGO-VARIATIONS-2026-11-13.md`
