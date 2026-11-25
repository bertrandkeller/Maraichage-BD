# Cycle de création — de l'idée au livre

> Les étapes d'un ouvrage illustré, une par une, et ce que chacune produit dans ce dépôt. Les durées sont des ordres de grandeur d'atelier, à ajuster à votre rythme réel.

## Vue d'ensemble

```text
 MATIÈRE (continue)             RÉCIT                          PREUVE                 PUBLICATION
 terrain → fiches → validées    intention → bible → pitch      recherches graphiques  dossier → démarchage
            │                   → synopsis → séquencier        → préplanches          → contrat → réalisation
            └──────────────────→ script (case par case) ──────→ (3 à 5 planches)      → fabrication → sortie
                    chaque case renvoie aux fiches qui la justifient
```

La matière nourrit le récit à chaque étape. Le récit, en retour, pose des questions à la matière : c'est le [cycle de connaissance](CYCLE-CONNAISSANCE.md).

## Les étapes

| # | Étape | Ce qu'on produit | Qui | Porte de sortie (on passe à la suite quand…) | Où dans le dépôt |
|---|---|---|---|---|---|
| 0 | **Intention** | Note d'intention d'une page : pourquoi ce livre, pour qui, ce que le lecteur saura ou ressentira à la fin | Les deux porteurs | On peut dire le projet en une phrase sans « et aussi » | `content/projets/<projet>/_index.md` |
| 1 | **Matière** | Fiches, carnets de terrain, sources | Tous, l'expert valide | Les fiches utiles au projet sont au moins « à confronter » | `content/` (sections de connaissance) |
| 2 | **Bible d'univers** | Ferme de référence, personnages, lieux, règles du monde, ton, références visuelles | Scénariste + expert, puis dessinateur | Un inconnu peut écrire une scène cohérente avec la bible | `content/univers/`, `personnages/`, `lieux/` |
| 3 | **Pitch** | Une phrase (logline), puis un paragraphe | Scénariste | Un lecteur extérieur la répète correctement | `projets/<projet>/pitch.md` |
| 4 | **Synopsis** | Court (1 page) puis développé (3 à 5 pages) : début, milieu, fin, et la fin est écrite | Scénariste | L'expert ne trouve pas d'invraisemblance métier | `projets/<projet>/synopsis.md` |
| 5 | **Séquencier et chemin de fer** | Liste des séquences, puis répartition page par page | Scénariste | La pagination tient dans le format visé (ci-dessous) | `projets/<projet>/sequencier.md` |
| 6 | **Script (découpage)** | Page par page, case par case : image, dialogues, récitatifs, notes documentaires reliées aux fiches | Scénariste | Chaque fait montré renvoie à une fiche | `projets/<projet>/planche-NN.md` |
| 7 | **Recherches graphiques** | Fiches personnages (face, profil, expressions), décors de la ferme, machines, palette | Dessinateur, photos de l'expert | Le dessinateur dessine la motteuse sans la photo | `univers/` (liens vers images) |
| 8 | **Storyboard (rough)** | Mise en page crayonnée rapide de chaque planche | Dessinateur | Lisibilité vérifiée par un lecteur du public visé | Fichiers images hors Git ou dans `static/` |
| 9 | **Préplanches** | 3 à 5 planches finalisées (encrage, couleur) + une couverture esquissée | Dessinateur | **Relecture technique de l'expert au stade du crayonné**, pas après la couleur | idem |
| 10 | **Dossier de présentation** | Adapté à chaque destinataire | Les porteurs | Voir [`DOSSIER-PRESENTATION.md`](DOSSIER-PRESENTATION.md) | `projets/<projet>/dossier.md` (imprimable via Repogo) |
| 11 | **Démarchage** | Envois ciblés, rendez-vous, salons | Les porteurs | Une réponse positive ou des retours exploitables | `DECISIONS.md`, journal dans le projet |
| 12 | **Contrat** | Contrat d'édition, répartition des droits entre auteurs | Auteurs + éditeur | Signé, après relecture par un tiers compétent | hors dépôt (documents privés) |
| 13 | **Réalisation** | Toutes les planches, au rythme convenu | Dessinateur, coloriste | Validation technique de chaque séquence au crayonné | idem étape 8 |
| 14 | **Fabrication** | Maquette, couverture, textes de quatrième, bon à tirer, impression | Éditeur | Bon à tirer signé | — |
| 15 | **Sortie et vie du livre** | Promotion, salons (BD et agricoles), rencontres scolaires, expositions | Tous | — | `projets/<projet>/diffusion.md` |

## Formats et pagination de référence

À vérifier avec chaque éditeur visé : les catalogues ont leurs habitudes.

| Format | Pagination habituelle | Remarque |
|---|---|---|
| Planche unique (poster, magazine) | 1 page, parfois une double page | Idéal pour tester un dessinateur et un ton |
| Album franco-belge | 46, 54 ou 62 pages | Format historique, souvent en série |
| Roman graphique / documentaire | 100 à 200 pages | Format des BD documentaires citées dans l'analyse |
| Documentaire jeunesse illustré | 24 à 64 pages selon l'âge | Proche de l'encyclopédie, moins de narration |

Les pages d'un livre imprimé vont par cahiers (souvent de 8 ou 16 pages) : la pagination finale se cale sur ces multiples.

## Le même cycle selon la déclinaison

| Étape | Planches métiers | BD longue | Enjeux pour nourrir un pays | Encyclopédie | Site immersif |
|---|---|---|---|---|---|
| Intention | courte | essentielle | essentielle | courte | courte |
| Bible | partagée | partagée | partagée | non | partagée |
| Pitch / synopsis | une phrase par planche | complet | complet | plan d'ouvrage | arborescence |
| Séquencier | non | oui | oui | sommaire | parcours |
| Script | une planche | toutes | toutes | articles | pages |
| Préplanches | la planche elle-même | 3 à 5 | 3 à 5 | pages types | maquette |

## Règles d'atelier

1. **La fin d'abord.** Un synopsis sans fin écrite n'est pas un synopsis.
2. **Une case, une information.** Si une case doit expliquer deux choses, il faut deux cases ou un encadré.
3. **Montrer le geste, puis le coût.** Le lecteur comprend le métier par les mains, la difficulté par les chiffres et les aléas.
4. **L'expert relit au crayonné.** Corriger une machine sur un rough coûte cinq minutes ; sur une planche en couleur, une journée.
5. **Garder une trace.** Chaque version de script reste dans Git : on sait pourquoi une scène a changé.
