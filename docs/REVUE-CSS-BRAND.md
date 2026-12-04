# Revue CSS — mise à niveau vers lowdit-brand (à reprendre après stabilisation de brand)

Revue du 2026-12-04. Ce document est un **état des lieux figé pour reprise**, pas un chantier en cours. Ne pas exécuter avant la clôture de `P-brand-ds-compositions-premium-proof-01` (file `lowtech-dev-method/prompts/NEXT.md`).

## 1. Constat : work-maraichage ne récupère pas lowdit-brand

Aucune référence à `lowdit-brand` dans le dépôt. Le framework est **copié** dans les thèmes embarqués :

- `themes/minigo/assets/css/` (socle minigo)
- `themes/repogo/assets/css/` (moteur print)

La déclinaison se fait par copier-coller, sans garde-fou. Les copies divergent déjà de lowdit-brand (comparé le 2026-12-04) :

| Fichier | État | Détail |
|---|---|---|
| `lowdit-base.css` | DIFFÉRENT | Politique de polices : la copie date d'avant la politique Premium « Atkinson partout » (webperf 2026-10-21) |
| `lowdit-shell.css` | DIFFÉRENT | 7 lignes de diff |
| `charte-premium.css` | DIFFÉRENT | 43 lignes de diff |
| `tokens/colors.css` | DIFFÉRENT | La copie n'a pas la palette sage/crème/ember P2★ (clôturée 2026-11-16) |
| `lowdit-system.css` | IDENTIQUE | — |
| `compositions.css` | IDENTIQUE | Pour l'instant |

Seul point d'extension propre côté site : `assets/css/site-overrides.css`, chargé par le baseof du thème minigo (documenté dans le baseof lui-même, lignes ~87-89). Le socle, lui, n'est pas partagé.

## 2. Bugs constatés (à corriger, indépendamment de la mise à niveau brand)

### 2.1 Tableaux sans style

- **Où** : 10 pages au moins utilisent des tableaux markdown (`cultures/ail`, `projets/une-annee-pour-tenir/sequencier`, `projets/planches-metiers/02-la-motteuse`, `univers/ferme-de-reference`, `modeles/histoire-du-maraicher/deroule`, index de sections…).
- **Pourquoi** : `themes/minigo/assets/css/base/typography.css` ne donne aux `table` qu'une marge (`margin-block: 0 1.1rem`). Ni bordure, ni padding de cellule, ni en-tête distingué. Rien non plus dans `assets/css/site-overrides.css`.
- **Correction proposée** : style de tableau dans `assets/css/site-overrides.css` (c'est son rôle), cohérent charte atelier : filets encre `--bd-ink`, en-tête gras, zébrage `--bd-paper-2`, padding de cellule. Ne pas toucher au thème.

### 2.2 Fond de page coloré en print repogo

- **Coupable** : `assets/css/print/atelier-bd.css` (côté site) pose `#cover, .pagedjs_page { background: var(--bd-paper); }` (beige `#f3ead8`). `gazette.css` force `print-color-adjust: exact` sur `.pagedjs_page` (ligne ~845), donc le beige passe à l'aperçu et à l'impression.
- **À noter** : le fond de gazette du thème (`--gazette-page-bg: #f9f8f6`) est quasi blanc ; c'est la peau du site qui teinte tout.
- **Correction proposée** : dans `atelier-bd.css`, blanc pur pour `.pagedjs_page` (garder le beige sur `#cover` si couverture teintée voulue), et bordures d'encre sur les tableaux dans la même passe.

## 3. Plan de reprise (quand brand sera stabilisé)

1. **Vérifier l'état de brand** : la preuve compositions Premium (`P-brand-ds-compositions-premium-proof-01`) clôturée + palette P2★ stable.
2. **Choisir le mécanisme de partage** (décision à trancher, voir §4) : Hugo module mounts vers `lowdit-brand`, ou copies synchronisées par script (un `sync-assets` existe déjà dans `lowdit-reports/src/brand/sync-assets.js`, à réutiliser comme modèle).
3. **Résynchroniser les copies** : `lowdit-base`, `lowdit-shell`, `charte-premium`, `tokens/colors.css` (palette sage/crème/ember). Vérifier l'impact de la politique de polices Premium sur le rendu atelier BD.
4. **Corriger les tableaux** (§2.1) dans `site-overrides.css`, une fois le socle à niveau (sinon on style deux fois).
5. **Corriger le fond print** (§2.2) dans `atelier-bd.css` — peut être fait avant la mise à niveau si besoin urgent.
6. **Vérifications** : `hugo --gc --minify` exit 0 ; rendu écran accueil + une page à tableau (ex. `sequencier`) ; print du dossier (aperçu navigateur, fond blanc, tableaux bordés) ; `python3 -m unittest discover tests`.

## 4. Décisions à trancher à la reprise

- **Mount vs copie** : Hugo module mounts vers lowdit-brand (source unique, dépendance forte) vs script de sync (autonomie du dépôt, dérive possible). Le choix conditionne tous les autres dépôts déclinés (lowdit-observer, sites clients).
- **Palette** : le site atelier BD surcharge déjà tout avec ses tokens `--bd-*`. La palette sage/crème/ember de brand est-elle utile ici, ou le site reste-t-il une déclinaison expressive qui ne consomme que le socle structurel ?
- **Polices** : la politique Premium « Atkinson partout » remplace la politique « une seule famille » de la copie. Vérifier le rendu du wordmark et des titres avant de basculer.

## 5. Références

- File d'attente brand : `../lowtech-dev-method/prompts/NEXT.md`
- Gate CSS/DS clôturé : `../lowtech-dev-method/plans/done/cloture-P-brand-css-ds-stabilite-gate-2026-11-16.md`
- Charte atelier : `docs/CHARTE.md`
- Peau print : `assets/css/print/atelier-bd.css`
- Surcharges site : `assets/css/site-overrides.css`
