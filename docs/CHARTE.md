# Charte graphique — atelier BD

> Le site n'imite pas une maison d'édition institutionnelle. Il ressemble à une **planche de travail** : papier, encre, cases, tampons de statut. Les illustrations viendront. En attendant, la grille *est* le dessin.

## Couleurs

| Nom | Usage | Valeur |
|---|---|---|
| Papier | Fond | `#f3ead8` |
| Encre | Texte, filets | `#1a1612` |
| Terre | Accents, titres secondaires | `#6b3a24` |
| Serre | Liens, « tenu », vivant | `#3f6b45` |
| Rouille | Alerte, « faux », jalon critique | `#c45c26` |
| Ciel sous abri | Surfaces secondaires | `#dce8dc` |

## Formes

- **Cases** : filet d'encre 3 px, coins à peine cassés, gouttière comme en BD.
- **Tampon** : petit cachet (v0, à valider, tenu) en diagonale légère.
- **Chemin de fer** : bandeau de 7 cases numérotées, la case focale plus épaisse.
- **À compléter** : filet pointillé, fond papier plus clair. Un trou visible, pas un lorem.

## Typo

- Titres : empattement, un peu serré, comme un titre d'album.
- Corps : sans empattement lisible (celui du thème).
- Pas de dégradés, pas d'ombre portée, pas de cartes « produit ».

## Langage des boîtes

Référence : un écran de jetons colorés groupés par étape, l’étape active reliée à une scène. Chez nous, même grammaire, peau papier.

| Étage | Ce que c’est | CSS |
|---|---|---|
| Jeton | Une couleur + un nom | `.viz__jeton` (`--jeton`) |
| Groupe | 2–3 jetons, un filet | `.viz__act` |
| Choix | Un groupe encré, les autres pâles, un pointillé | `:has(:checked)`, SVG `.viz__fil` |
| Scène | La première boîte s’ouvre, les autres à côté | `.viz__scene`, `.viz__pane--base` |

Partial : `layouts/_partials/atelier/viz-groupes.html`. Kit : `/boites/`. Animation courte, `transform` / `stroke-dashoffset`, coupée si `prefers-reduced-motion`.

## Ce que ça n'est pas

Pas la charte Lowdit thinktank. Pas un blog. Pas une encyclopédie avec une jolie peau. Pas le glow sombre de la référence : l’encre, pas le néon.
