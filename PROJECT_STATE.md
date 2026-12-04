# État du projet

> Faits vérifiés uniquement. Mis à jour le 2026-11-02.

## Étape

**Jalon « vitrine atelier » close le 2 novembre 2026.** Le site n'est plus un catalogue : accueil visuel, chemin de fer, dossier imprimable, langage des boîtes. Les fiches restent en pages intérieures (`/matiere/`).

**Suite (chat suivant) :** valider à deux le déroulé v0 *Histoire du maraîcher*, une partie, un tampon. Pas de fiche nouvelle tant qu'une scène ne la réclame pas.

## Ce qui existe

- Analyse éditoriale, cycles, dossiers de présentation, modèle des fiches (`docs/`).
- Charte atelier (`docs/CHARTE.md`) : papier, encre, cases, tampons, **langage des boîtes** (jeton → groupe → choix → scène).
- Accueil sur mesure. Nav : Déroulé, Dossier, Jalons, Matière, Boîtes.
- Dossier de production imprimable (`/dossier/`, `/dossier/print.html`) avec cases à remplir.
- Jalons (Gantt SeeCode + déroulé vertical).
- Kit visuel CSS (`/boites/`, `layouts/_partials/atelier/viz-groupes.html`, `assets/css/viz-boites.css`) : le livre en trois temps (Dire / Voir / Tenir) sur l'accueil.
- Déroulé v0 *Histoire du maraîcher*, 7 parties, ancres `#partie-1` … `#partie-7`.
- Fiches de départ, gabarits, bilan, thèmes Minigo + Repogo. Veille BD web.

## Contrôles exécutés le 2026-10-30 (vitrine) et 2026-11-02 (boîtes)

- `python3 -m unittest discover tests` : 10 tests, OK (30 oct.).
- `python3 scripts/bilan.py --check` : base cohérente (30 oct.).
- `hugo --gc --minify` : construction sans erreur (30 oct.).
- Navigateur : accueil (7 cases, 3 temps, Gantt) ; déroulé ; dossier + print ; jalons ; matière ; `/etapes/` ; `/boites/` (jetons colorés, groupe sélectionné, fil, scène).

## Non vérifié

- Aucune fiche relue par le maraîcher : **zéro fiche validée**.
- Marqueurs `[à vérifier]` sans source.
- Revue CSS du 2026-12-04 documentée dans [`docs/REVUE-CSS-BRAND.md`](docs/REVUE-CSS-BRAND.md) : tableaux sans style, fond print teinté, copies du framework divergentes de lowdit-brand. **À reprendre après stabilisation de brand** (clôture `P-brand-ds-compositions-premium-proof-01`).
- Site immersif (plan dessiné cliquable) : plus tard, quand les planches existent.
- Pagination Paged.js du dossier en `document: report` : abandonnée ; le print actuel est un compte rendu fluide.

## Prochain chat — par où reprendre

1. Valider le déroulé v0 à la ferme : une partie, un statut (faux / flou / creux / tenu).
2. Remplir le dossier **après** le déroulé (synopsis, fin).
3. Trancher la dernière phrase (tient / tient mal / ouvert).
4. Réemployer les boîtes CSS seulement si une scène ou un jalon en a besoin.

## Dépôt Git

Dépôt Git local, **sans commit** ni distant. À faire au prochain chat si on fige ce jalon.

## Relance

Projet : `/Users/bk/sites/hugo/work-maraichage/`. Intention : `PROJECT.md`. Consignes : `AGENTS.md`. Site local : `hugo server` (port 1325 si 1313 est pris).
