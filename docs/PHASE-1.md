# Clôture de la phase 1 — 27 octobre 2026

> La phase 1 a posé le rangement et le constat. Elle n'a pas produit un savoir, ni un scénario. Ce document dit ce qui tient, ce qui ne marche pas, et ce qui prend le relais.

## Ce qu'on emporte

- **Le constat tient.** La ferme des livres n'est pas la ferme maraîchère, et les chiffres le montrent (recensement agricole, albums jeunesse). L'angle « ce qui passe par la tête d'un maraîcher pour tenir » n'est pas occupé par les BD déjà parues.
- **Le rangement tient.** Étapes, activités, enjeux, cultures, et le script `bilan.py` qui vérifie les liens.
- **Le co-auteur est décidé.** L'ami maraîcher signe le scénario (`DECISIONS.md`).
- **Les questions sont une file de travail**, pas un savoir : 128 questions ouvertes, 0 fiche validée.

## Ce qui ne marche pas

Les fiches nourrissent un scénario. **Elles ne constituent pas une encyclopédie**, et les présenter comme telle serait trompeur.

| Défaut | Où ça se voit |
|---|---|
| **Du plausible à la place du vrai** | La motteuse, le calendrier de l'ail, les douze planches de l'année : rédigés pour avoir une forme, truffés de `[à vérifier]` (77 marqueurs). Un maraîcher les contredirait sur des détails, et un détail faux suffit à discréditer une BD documentaire. |
| **Une matrice qui a l'air pleine** | Les titres couvrent la chaîne de la graine à la vente. Le bilan montre le contraire : aromatiques, apiculture, stockage, transport, administratif sont des coquilles. |
| **Un script qui est une maquette** | `projets/planches-metiers/02-la-motteuse.md` montre *comment* écrire une planche. Les répliques et les quantités sont inventées. Ce n'est pas un script à dessiner. |
| **Des personnages non choisis** | Le duo « installé / reconverti » est une proposition. Il n'a pas été décidé. |
| **Un site qui survalorise** | Les pages se lisent comme un savoir consultable. Tant qu'une fiche n'est pas passée par le cycle d'amélioration, c'est un brouillon de travail. |
| **Le mauvais objectif de croissance** | Le cycle de connaissance poussait à valider des fiches. Valider une coquille, c'est fabriquer une encyclopédie creuse. |

## Ce qui reste mal défini

À trancher par les deux co-auteurs, pas par une fiche :

1. Qui lit le premier livre.
2. Le personnage, ce qu'il veut, et si l'année se termine bien.
3. La ferme de référence : la fiche est vide.
4. Le ton, le titre.
5. Quand chercher un dessinateur. Pas maintenant : il n'y a pas encore une scène juste à lui montrer.

## La règle qui remplace l'encyclopédie

> On n'ajoute pas de fiche. On rend juste une scène, et la fiche ne reçoit que ce que la scène a appris.

L'encyclopédie, le site public et le dossier éditeur attendent que des scènes tiennent. Voir [`CYCLE-AMELIORATION.md`](CYCLE-AMELIORATION.md) et [`PRINCIPE-SCENARIO.md`](PRINCIPE-SCENARIO.md).

## Preuve de clôture

| Contrôle | Résultat |
|---|---|
| `python3 scripts/bilan.py --check` | Base cohérente (liens, statuts) |
| `python3 -m unittest discover tests` | 10 tests, OK |
| `hugo --gc --minify` | 181 pages, sans erreur |
| Relecture métier | **Non faite.** C'est la dette, pas un oubli de dernière minute. |
