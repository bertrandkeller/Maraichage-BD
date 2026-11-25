# Veille BD sur le web

> Phase de recherche continue. Son but n'est pas de “faire de la veille pour la veille”, mais d'identifier les formats, les outils, les usages sociaux et les expériences immersives qui peuvent servir à notre univers BD.

## Pourquoi cette phase existe

Le projet doit pouvoir sortir un contenu principal, puis le décliner proprement en :

- synopsis et scénario ;
- planches métiers ;
- dossier éditeur ;
- dossier financeur ;
- formats web ;
- formats sociaux ;
- formats immersifs.

La veille sert à éviter deux erreurs :

1. inventer un support que le public ne lit pas ;
2. copier un format qui ne correspond pas à notre matière.

## Ce qu'on cherche

### 1. Formats narratifs qui marchent sur le web

- webtoon / lecture verticale ;
- carrousel Instagram ;
- thread texte + image ;
- stories ;
- vidéo courte qui montre le processus ;
- récit immersif en scroll ;
- expérience interactive ou branchée ;
- format hybride entre BD et documentation.

### 2. Bibliothèques et briques techniques

Ce que la veille doit repérer, sans s'y noyer :

- `GSAP` / `ScrollTrigger` pour les séquences scrollées et cinématiques ;
- `Motion` (ex-Framer Motion) pour les animations web légères ;
- `Scrollama` pour les récits par étapes ;
- `Lenis` ou équivalent pour l'expérience de scroll ;
- `React-Konva` / `Konva` pour les éditeurs et canevas ;
- `Cropybara`, `ScrollSplice`, `manga-renderer`, `PanelWave` comme briques ou outils à surveiller ;
- les CMS ou stack capables d'exporter proprement vers plusieurs supports.

### 3. Réseaux sociaux et formats de découverte

À surveiller :

- TikTok comme espace de découverte, de processus, de making-of et de preuve d'attention ;
- Instagram pour les carrousels, les pages finies, les révélations de personnages ;
- Threads pour les extraits, les questions, le lore et les débats ;
- X/Twitter uniquement comme canal de conversation courte, si utile ;
- YouTube Shorts / Reels comme dérivés de process ou de micro-récits.

## Ce que la veille doit produire

Chaque source observée doit finir sous forme de fiche courte :

| Champ | Contenu attendu |
|---|---|
| Format | Webtoon, carrousel, thread, scroll immersif, etc. |
| Plateforme | Site web, TikTok, Instagram, Threads, autre |
| Mécanique | Scroll, panneau, carrousel, vidéo, interaction |
| Bibliothèque / outil | S'il y en a un |
| Ce que ça raconte | Quel type d'histoire ou de preuve |
| Pourquoi ça marche | Lisibilité, émotion, rythme, preuve sociale |
| Ce qu'on peut réutiliser | Idée de support pour notre projet |
| Limite | Ce qui ne convient pas à notre projet |
| Priorité | À tester / à garder / à écarter |

## Ce qu'on ne cherche pas

- la mode pour la mode ;
- les gadgets visuels sans utilité éditoriale ;
- les formats impossibles à maintenir ;
- les réseaux sociaux comme fin en soi ;
- les supports qui remplacent le scénario au lieu de le servir.

## Règle de tri

Pour chaque format observé, se poser trois questions :

1. Est-ce que ça raconte vraiment quelque chose ?
2. Est-ce que ça aide à convaincre quelqu'un de nous suivre ou de nous financer ?
3. Est-ce que c'est reproductible par nous avec un niveau de complexité acceptable ?

Si la réponse est non à l'une des trois, le format reste une référence, pas une cible.

## Résultat attendu de la veille

La veille doit déboucher sur un **choix de supports** :

- ce qu'on adopte maintenant ;
- ce qu'on garde en réserve ;
- ce qu'on écarte ;
- ce qu'on doit développer en module dédié.

L'objectif n'est pas de faire “un peu de tout”. L'objectif est de choisir les bons supports pour que le projet puisse se décliner sans perdre sa clarté.

## Où stocker les notes

- `content/veille/` : fiches de veille, une observation par page.
- `archetypes/veille.md` : gabarit de fiche.

## Lien avec le reste du projet

- `docs/PRINCIPE-SCENARIO.md` : le livre vu par le scénario.
- `docs/CYCLE-AMELIORATION.md` : comment améliorer une scène.
- `bd-editorial-packaging` : skill qui transforme le projet en dossier convaincant.

