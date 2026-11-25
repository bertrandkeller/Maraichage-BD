# Ça pousse pas tout seul — la base de l'univers

> Titre de travail, à confirmer. Un univers de bande dessinée sur la ferme maraîchère d'aujourd'hui : ses métiers, ses machines, ses calculs et ses aléas. **De l'idée au livre, en passant par un site web immersif sur un métier.**

Phase 1 close : le rangement est là, le savoir ne l'est pas. Les fiches nourrissent le scénario. Elles ne font pas une encyclopédie. La suite est le [cycle d'amélioration](docs/CYCLE-AMELIORATION.md).

## Par où commencer

Le site local (`hugo server`) est l'atelier : chemin de fer, jalons, dossier à imprimer. Les fiches métier restent en pages intérieures.

| Vous voulez… | Lisez |
|---|---|
| Travailler sur le site (déroulé, dossier, jalons) | Accueil local · [`docs/CHARTE.md`](docs/CHARTE.md) |
| Profil Hugo (`atelier`, `view = none`, peau locale) | [`docs/CHOIX-SITE.md`](docs/CHOIX-SITE.md) |
| Voir ce que la phase 1 a vraiment produit | [`docs/PHASE-1.md`](docs/PHASE-1.md) |
| Valider un type de BD page par page | [`content/modeles/`](content/modeles/) · [`docs/MODELES-SCENARISTIQUES.md`](docs/MODELES-SCENARISTIQUES.md) |
| Comprendre le livre par le scénario | [`docs/PRINCIPE-SCENARIO.md`](docs/PRINCIPE-SCENARIO.md) |
| Améliorer une scène | [`docs/CYCLE-AMELIORATION.md`](docs/CYCLE-AMELIORATION.md) |
| Veiller les formats BD web | [`docs/VEILLE-BD-WEB.md`](docs/VEILLE-BD-WEB.md) |
| Savoir si le projet tient debout | [`docs/ANALYSE-EDITORIALE.md`](docs/ANALYSE-EDITORIALE.md) |
| Répondre aux questions qui bloquent | [`QUESTIONS.md`](QUESTIONS.md) |
| Corriger une fiche, sans en ajouter | [`docs/MODELE-FICHES.md`](docs/MODELE-FICHES.md) |
| Préparer un dossier pour convaincre | [`docs/DOSSIER-PRESENTATION.md`](docs/DOSSIER-PRESENTATION.md) |
| Voir où en est la base | [`docs/BILAN.md`](docs/BILAN.md) (généré) |
| Voir où en est le projet | [`PROJECT_STATE.md`](PROJECT_STATE.md) |

## Ce qu'il y a dedans

```text
content/
  etapes/       la chaîne, de la graine à la vente         ┐
  activites/    les ateliers d'une ferme                   │ les axes
  enjeux/       rentabilité, eau, foncier, prix…           │ de la matrice
  cultures/     ail, tomate…                               ┘
  materiel/     machines et outils, manuels ou mécaniques
  techniques/   savoir agronomique de terrain
  pratiques/    « comment je fais »
  terrain/      carnets d'entretiens et de journées à la ferme
  sources/      études, chiffres, BD existantes, aides
  univers/      la bible : ferme de référence, ton, règles
  personnages/  lieux/
  projets/      planches métiers, BD longue, encyclopédie, site…
docs/           méthode et analyse
archetypes/     gabarits de fiches
scripts/        bilan de la base
```

## Commandes

```bash
python3 scripts/bilan.py            # met à jour docs/BILAN.md
python3 scripts/bilan.py --check    # vérifie liens et statuts
python3 -m unittest discover tests  # tests du bilan
hugo server                         # parcourir la base dans le navigateur
```

Le site utilise les thèmes Lowdit **Minigo** (catalogue) et **Repogo** (version imprimable des pages), branchés par lien symbolique dans `themes/`.

## Les deux règles d'or

1. **Rien n'est « validé » sans un praticien nommé.** L'expert maraîcher signe ce qui est vrai sur le terrain.
2. **Une scène, un défaut, une question.** La fiche ne reçoit que ce que la scène a appris. Pas de fiche nouvelle.
