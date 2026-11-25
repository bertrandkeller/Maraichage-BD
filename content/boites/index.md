---
title: "Boîtes"
description: "Un jeton de couleur. Un groupe. Une étape. Un zoom. Le dessin avant les illustrations."
---

L’image de départ est simple : trois rangées de carrés, une seule encadrée, un fil, une grande case qui s’ouvre. Rien d’autre. C’est déjà un récit.

Quatre étages, toujours les mêmes, en CSS :

1. **Jeton** — une couleur, un nom. Pas une icône.
2. **Groupe** — deux ou trois jetons dans un filet. Une étape, un acte, un lieu.
3. **Choix** — un groupe s’encre, les autres pâlissent. Un pointillé descend.
4. **Scène** — le premier jeton grandit. Les autres restent dans la pièce à côté, vides s’il le faut.

Pas de JavaScript. Des boutons radio, `:has()`, une animation de trait. Si on a demandé moins de mouvement, les cases sont déjà là, sans sauter.

On ne copie pas l’écran sombre de la référence. Ici c’est du **papier** : filet d’encre, tampon, gouttière de planche. La structure est la même.

Réemploi : le partial `layouts/_partials/atelier/viz-groupes.html`. On lui passe des actes, des jetons, des liens. Le CSS vit dans `assets/css/viz-boites.css`.
