# Décisions

> Une ligne ici veut dire : **les deux porteurs sont d'accord**. Les propositions en attente vivent dans [`QUESTIONS.md`](QUESTIONS.md).

| Date | Décision | Pourquoi | Qui |
|---|---|---|---|
| 2026-10-27 | **L'ami maraîcher est co-auteur** : il signe le scénario. | Son expertise de terrain fait la valeur du projet ; un maraîcher co-scénariste est un modèle qui existe déjà (*Le Champ des possibles*). | Porteur (à confirmer par l'intéressé) |

Conséquence à traiter : écrire un accord entre co-auteurs (répartition des droits, signature, décision en cas de désaccord) avant le premier contrat.

## Décisions techniques prises au démarrage (réversibles)

Ces choix d'outillage ont été faits pour démarrer ; ils ne touchent pas au contenu éditorial et peuvent être changés sans perte.

- Base en fichiers Markdown versionnables, consultable comme site Hugo (thèmes Minigo et Repogo).
- Quatre axes de matrice en taxonomies : étapes, activités, enjeux, cultures.
- Cinq statuts de fiche : idée, brouillon, à confronter, validé, à revoir.
- Bilan automatique sans dépendance externe (`scripts/bilan.py`, Python standard).
