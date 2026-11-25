# Cycle de connaissance — fiabiliser une fiche, quand une scène le demande

> Outil de la phase 2, pas son moteur. Le moteur est [`CYCLE-AMELIORATION.md`](CYCLE-AMELIORATION.md) : on rend une scène juste, et ce cycle ne décrit que le bout de chemin qui va de la réponse du terrain à la fiche. Il ne sert pas à constituer une encyclopédie.

## La boucle

```text
   ┌────────── 1. CAPTER ──────────┐
   │ journée à la ferme, entretien, │
   │ photo, lecture, question d'un  │
   │ script ou du dessinateur       │
   └───────────────┬────────────────┘
                   ▼
            2. FICHER  ──────── statut: brouillon ; « [à vérifier] » sur chaque affirmation non sourcée
                   ▼
            3. SOURCER ──────── lier une source ; distinguer fait, témoignage, opinion
                   ▼
            4. CONFRONTER ───── statut: a-confronter ; questions listées dans la fiche
                   ▼             (l'ami maraîcher, un autre praticien, une étude)
            5. VALIDER ──────── statut: valide ; valide_par + valide_le
                   ▼
            6. UTILISER ─────── une planche ou un synopsis cite la fiche dans « liens »
                   ▼
            7. REVOIR ───────── chiffre de plus de 3 ans, retour lecteur, désaccord → a-revoir
                   └──────────────────────────────► retour en 1
```

## Les statuts

| Statut | Sens | Qui le pose |
|---|---|---|
| `idee` | Le sujet existe, la fiche est presque vide | N'importe qui |
| `brouillon` | Du contenu, pas encore relu par le terrain | Rédacteur |
| `a-confronter` | Prête pour l'expert : les questions sont écrites | Rédacteur |
| `valide` | Relue et confirmée par un praticien nommé, à une date | **L'expert uniquement** |
| `a-revoir` | Était valide, mais un élément a vieilli ou été contesté | N'importe qui, en disant pourquoi |

Une fiche validée n'est pas une vérité universelle : c'est « vrai pour cette ferme, à cette date, selon cette personne ». Quand deux praticiens divergent, on garde les deux points de vue dans la fiche. **Le désaccord est une matière dramatique**, pas un défaut.

## Fait, témoignage, opinion

Dans le corps des fiches :

- un **fait** a une source (étude, statistique, document) : `([mmbio-itab-2024](...))` ;
- un **témoignage** dit qui parle : « Selon [prénom], sur sa ferme en 2026… » ;
- une **opinion** est signalée comme telle : « Position défendue par… ».

Tout ce qui n'est pas encore rattaché porte le marqueur `[à vérifier]`. Le bilan les compte.

## La règle anti-encyclopédie

> On n'enrichit une fiche que si **(a)** une planche ou un synopsis en a besoin, ou **(b)** le terrain vient d'apporter une information.

Pas de rédaction préventive de cinquante fiches. Une fiche courte et validée vaut mieux qu'une longue fiche incertaine.

## Les rituels

| Rythme | Durée | Quoi | Sortie |
|---|---|---|---|
| Chaque semaine | 30 min | Lancer `python3 scripts/bilan.py`, choisir **5 questions** pour l'ami maraîcher | Message ou note vocale à l'ami |
| Chaque mois | une demi-journée ou une journée | **Journée terrain** à la ferme : observer, photographier, poser les questions, carnet | Un fichier dans `content/terrain/` |
| Chaque mois | 1 h | Revue des fiches `a-confronter` avec l'expert | Statuts mis à jour |
| Chaque trimestre | 2 h | Lacunes de la matrice, veille sur les publications, chiffres à rafraîchir | Liste de priorités dans `PROJECT_STATE.md` |

## Ce que doit contenir une bonne fiche

Le gabarit de chaque type est dans [`archetypes/`](../archetypes/). Les sections suivantes font le pont entre la connaissance et le scénario :

- **Ce qu'on voit** : gestes, objets, lieux, bruits, saisons. Ce qui se dessine.
- **Ce que ça coûte** : argent, temps, fatigue du corps.
- **Ce qui peut rater** : aléas, erreurs, pannes, conflits. C'est le réservoir dramatique.
- **Ce que les gens croient** : idées reçues. C'est le réservoir pédagogique.
- **Questions au terrain** : cases à cocher `- [ ]`, que le bilan recense.

## La veille

Sources à suivre, à transformer en fiches `sources/` quand elles servent :

- études techniques et économiques (instituts techniques, recherche agronomique, chambres d'agriculture) ;
- statistiques agricoles publiques (recensement agricole, bilans de filière) ;
- presse agricole et réseaux de maraîchers (bio et conventionnels) ;
- BD et albums sur l'agriculture : benchmark, et ce qu'il ne faut pas refaire ;
- dispositifs d'aide à la création et appels à projets.

Chaque source reçoit un niveau de fiabilité (`etude`, `statistique`, `presse`, `temoignage`, `oeuvre`, `dispositif`) et une date de consultation.
