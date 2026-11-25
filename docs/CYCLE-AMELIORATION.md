# Cycle d'amélioration

> Phase 2. On n'agrandit pas la base. On rend une scène vraie, nette et utile, puis on corrige la fiche qui la portait. Le cycle de connaissance (`CYCLE-CONNAISSANCE.md`) ne se lance que lorsqu'une scène l'exige.

![Cinq actions qui tournent autour d'une scène juste](../diagrams/cycle-amelioration.svg)

Version animée : [`diagrams/cycle-amelioration.html`](../diagrams/cycle-amelioration.html).

## Le tour

| | Action | Sortie | On s'arrête si… |
|---|---|---|---|
| 1 | **Lire la scène** à voix haute, comme un lecteur qui ne connaît pas la ferme | Ce qui sonne faux, flou ou creux | La scène n'existe pas encore : revenir au [principe](PRINCIPE-SCENARIO.md), passes 1 à 4 |
| 2 | **Nommer un seul défaut** | `faux` (inventé ou contredit), `flou` (on ne voit pas), `creux` (ça n'avance pas l'histoire) | On en trouve trois : on n'en traite qu'un |
| 3 | **Poser une seule question** | Au maraîcher, ou à une source déjà dans `content/sources/` | La question est large (« parle-moi du métier ») : la resserrer sur le défaut |
| 4 | **Réécrire la scène** avec la réponse, et rien d'autre | La case ou le paragraphe, daté | On en profite pour « compléter » le contexte |
| 5 | **Corriger la fiche** de ce que la scène a appris | Une phrase, un chiffre, une case cochée. Statut inchangé tant que le maraîcher n'a pas dit que c'est juste | La fiche grossit au-delà de la scène |

Puis on relit. Un tour = un défaut. Une séance = un à trois tours, sur **une** scène.

## Les trois défauts

- **Faux** — un chiffre, un geste ou une machine que personne n'a confirmés. Exemple, planche motteuse, case 2 : « quelques milliers » de poireaux. Ce nombre a été écrit pour que la réplique existe. Tant qu'il est là, la case est fausse, même avec `[à vérifier]`.
- **Flou** — on ne saurait pas le dessiner. « Il prépare la terre » ne se dessine pas. « Il enfonce la grelinette et bascule les manches » se dessine, le jour où c'est confirmé.
- **Creux** — c'est exact et visible, et ça ne change rien pour le personnage. Une vue éclatée sans enjeu (pourquoi cette machine, ce jour-là, pour qui) est un panneau d'exposition, pas une scène.

## Ce qu'on ne fait plus

- Créer une fiche parce qu'un sujet « manquera bien un jour ».
- Remplir un gabarit pour qu'il ait l'air fini.
- Passer une fiche en `valide` sans une scène qui s'en sert et sans le nom du maraîcher.
- Envoyer le script motteuse à un dessinateur avant qu'un tour au moins ait retiré le faux.

## Rituel

Chaque séance à deux, ou chaque retour de la ferme :

1. Choisir la scène (pour l'instant, la seule candidate est la planche motteuse — et elle attend d'abord un personnage et une fin d'année, voir le principe).
2. Faire un à trois tours.
3. Noter le tour en trois lignes dans le carnet `content/terrain/`, ou en bas de la scène : défaut, question, ce qui a changé.
4. `python3 scripts/bilan.py` seulement pour voir si un lien a cassé. Le nombre de fiches n'est pas un score. Le nombre de scènes relues l'est.

## Premier tour, quand vous le déciderez

Défaut déjà nommé, pour ne pas le reperdre :

- **Scène** : planche 02, case 2, « quelques milliers » de poireaux.
- **Défaut** : faux.
- **Question** : cette année, combien de plants de poireaux, et est-ce que c'est le bon exemple pour faire comprendre la motteuse ?
- **En attendant la réponse** : la case reste en l'état, le chiffre ne sera pas « estimé ».
