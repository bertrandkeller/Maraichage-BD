# Consignes — univers BD maraîchage

Suivre la méthode commune `../lowtech-dev-method/AGENTS.md`. Intention : [`PROJECT.md`](PROJECT.md). Ce projet est indépendant de Lowdit : il partage la méthode et les thèmes Hugo, pas le produit.

## Invariants

- **Aucun fait métier inventé.** Un chiffre, un prix, une technique ou un fonctionnement de machine non sourcé porte `[à vérifier]`. Les chiffres sont datés.
- **Seul un praticien valide.** Une IA ou un rédacteur ne pose jamais `statut: valide` ; seul l'expert le fait, avec `valide_par` et `valide_le`.
- **Fait, témoignage, opinion** restent distingués dans le texte (voir `docs/CYCLE-CONNAISSANCE.md`).
- **La base sert le récit, et rien d'autre pour l'instant.** Les fiches ne sont pas une encyclopédie. Le cycle actif est `docs/CYCLE-AMELIORATION.md` : un défaut, une question, une scène réécrite. Pas de fiche nouvelle tant qu'une scène ne la réclame pas.
- **Le site public est un atelier visuel**, pas un catalogue. Navigation principale : déroulé, dossier, jalons, matière, boîtes. Les fiches métier restent des pages intérieures. La charte est `docs/CHARTE.md`. Le langage des boîtes (jeton, groupe, scène) se réemploie via `layouts/_partials/atelier/viz-groupes.html`.
- **Les décisions éditoriales** (public, ton, titre, ferme de référence, partage des droits) appartiennent aux deux porteurs. Une proposition va dans `QUESTIONS.md` ; une décision dans `DECISIONS.md` seulement après accord explicite.
- **Personnes réelles** : pas de nom, lieu ou détail identifiant d'un tiers sans consentement noté.

## Format

- Front matter YAML, listes sur une ligne : `etapes: [plants, plantation]`. Le script `scripts/bilan.py` ne lit pas les listes multilignes.
- Slugs en minuscules, sans accents, avec des tirets.
- Ne pas utiliser les clés réservées par Hugo (`url`, `type`, `layout`, `slug`) pour autre chose que leur rôle Hugo : le lien d'une source s'écrit `adresse`.
- Texte en français, phrases complètes, ton clair et accessible.

## Avant de dire « fini »

- `python3 scripts/bilan.py --check` passe.
- `python3 -m unittest discover tests` passe.
- `hugo --gc --minify` construit sans erreur si le contenu ou la config ont changé.
- `PROJECT_STATE.md` est à jour avec ce qui a réellement été vérifié.
