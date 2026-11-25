# Modèle des fiches — la base est une matrice

Votre intuition est juste : le maraîchage est une question **matricielle**. Une même machine touche une étape (la plantation), une activité (les légumes), plusieurs enjeux (main-d'œuvre, investissement, rentabilité) et des cultures précises (poireau, salade). Le dépôt range chaque fiche **une seule fois** et la relie à tout le reste par des étiquettes. Le site génère ensuite les vues croisées automatiquement.

## Les familles de fiches

| Famille | Section | Ce qu'elle décrit | Exemple |
|---|---|---|---|
| **Axes de la matrice** | `etapes/` | La chaîne de la graine à la vente | Plantation |
| | `activites/` | Les ateliers qu'un paysan peut mener | Production de plants |
| | `enjeux/` | Problèmes, contraintes, aléas | Eau, foncier, prix |
| | `cultures/` | Légumes et plantes | Ail |
| **Connaissance** | `materiel/` | Machines et outils (manuel ou mécanique) | Motteuse, grelinette |
| | `techniques/` | Savoir agronomique de terrain | Paillage, sécheresse |
| | `pratiques/` | « Comment je fais » : démarches concrètes | Acheter une machine d'occasion |
| **Matière première** | `terrain/` | Carnets d'entretien et de journées à la ferme | Journée du 14 novembre |
| | `sources/` | Études, statistiques, œuvres, dispositifs | Étude MMBio 2024 |
| **Récit** | `univers/` | Bible : monde, ton, règles | Ferme de référence |
| | `personnages/` | Personnages | Le maraîcher installé |
| | `lieux/` | Lieux dessinables | La serre à plants |
| | `projets/` | Déclinaisons éditoriales et leurs étapes | Planches métiers |

Les quatre axes sont des **taxonomies Hugo** : la page `etapes/plantation/` affiche la description de l'étape et la liste de toutes les fiches étiquetées `plantation`.

## Les champs (front matter)

Format YAML, **listes toujours sur une ligne** entre crochets : c'est ce que lit le script de bilan.

```yaml
---
title: "Motteuse"
description: "Une phrase qui dit ce que c'est."
statut: brouillon            # idee | brouillon | a-confronter | valide | a-revoir
etapes: [plants]             # slugs de content/etapes/
activites: [plants]          # slugs de content/activites/
enjeux: [main-oeuvre, investissement]
cultures: []
mode: mecanique              # matériel et techniques : manuel | mecanique | mixte
sources: [mmbio-itab-2024]   # slugs de content/sources/
liens: [lieux/serre-a-plants] # chemins vers d'autres fiches (section/slug)
valide_par: ""               # obligatoire si statut: valide
valide_le: ""                # AAAA-MM-JJ
---
```

`title`, `description` et `statut` sont obligatoires partout. Les autres champs dépendent de la famille (voir les gabarits dans [`archetypes/`](../archetypes/)).

## Créer une fiche

```bash
hugo new content materiel/planteuse.md      # utilise archetypes/materiel.md
hugo new content etapes/irrigation/_index.md
```

Ou copier une fiche existante du même type. Les noms de fichiers sont en minuscules, sans accents, avec des tirets : `semoir-de-precision.md`.

## Vérifier la base

```bash
python3 scripts/bilan.py           # écrit docs/BILAN.md
python3 scripts/bilan.py --check   # échoue si un lien ou un statut est invalide
```

Le bilan donne : les fiches par statut, la matrice étapes × activités (où sont les trous), les fiches sans source, les marqueurs `[à vérifier]`, les questions ouvertes au terrain et les fiches de connaissance déjà utilisées par un récit.

## Les relations en un schéma

```text
             etapes ──┐
          activites ──┼──► matériel · techniques · pratiques ◄── sources, terrain
            enjeux ───┤                    ▲
           cultures ──┘                    │ liens
                                           │
          univers · personnages · lieux ───┴──► projets (pitch, synopsis, planches)
```
