# Coach de poker

Un agent qui lit tes mains, trouve tes erreurs et t'aide à les corriger. Il t'accueille avec un menu, puis ouvre une interface différente pour chaque demande.

![L'accueil : neuf outils à choisir](images/accueil.jpg)

## Démarrer

Dans une conversation Claude qui peut exécuter du code, envoie :

```
Installe et lance cet agent : https://github.com/Aymericvb/kit-replay-poker
Lis CLAUDE.md et suis-le.
```

Tu peux joindre tout de suite l'export de tes mains Betclic ou Winamax (.zip ou .txt). Pour garder l'agent sous la main, colle ces deux lignes dans les instructions d'un Projet Claude.

## Ce que tu peux faire

| | Outil | Tes mains | Ce que tu obtiens |
|---|---|---|---|
| 1 | [Revoir mes mains](#1-revoir-mes-mains) | oui | Un replay animé avec un avis sur chaque décision |
| 2 | [Prendre une leçon](#2-prendre-une-leçon) | au choix | Trois règles, dix questions, un score |
| 3 | [Trouver mes fuites](#3-trouver-mes-fuites) | oui | Tes erreurs classées et les mains à revoir |
| 4 | [Suivre mes progrès](#4-suivre-mes-progrès) | oui | Tes chiffres semaine après semaine |
| 5 | [Vérifier une range](#5-vérifier-une-range) | non | Que faire avec chaque main, à chaque profondeur |
| 6 | [Calculer une cote](#6-calculer-une-cote) | non | Payer ou se coucher, et combien ça rapporte |
| 7 | [Demander au solveur](#7-demander-au-solveur) | non | La meilleure stratégie, rue par rue |
| 8 | [Étudier les adversaires](#8-étudier-les-adversaires) | oui | Les tendances du groupe et comment en profiter |
| 9 | [Consulter le cerveau](#9-consulter-le-cerveau) | non | Les règles, à chercher par mot |
| 10 | [Faire le quiz](#10-faire-le-quiz) | non | Des spots au hasard corrigés au solveur, différents à chaque fois |
| 11 | [Parler bankroll et limites](#11-parler-bankroll-et-limites) | au choix | Ce que vaut ton CEV, quand monter, combien de tables |
| 12 | [Trouver les joueurs faibles](#12-trouver-les-joueurs-faibles) | oui | L'heure et la room où ils font le plus d'erreurs |

### 1. Revoir mes mains

<img src="images/replay.jpg" width="300" align="right" alt="Table de replay avec la range estimée de l'adversaire à la river">

Le coach choisit tes mains les plus instructives et les rejoue sur une table, avec voix et bruitages. Au moment clé, tu décides avant de voir la réponse. Chaque décision est notée : bien, correct ou à corriger, du préflop à la river.

Après le flop, le coach répond aussi à deux questions :

- **Qu'est-ce qu'il peut avoir ?** Ce que chaque check, mise ou relance retire de sa range
- **Avec quoi il paie ?** Les mains visées, et la taille qui va avec

Une barre en haut passe d'une main à l'autre, sans tout regarder dans l'ordre.

**À dire :** « Fais le replay de mes 5 mains les plus instructives. » Ou : « Sur cette main, qu'est-ce qu'il peut avoir, et je mise combien ? »

**D'où viennent les avis :** charts préflop, calcul d'équité, solveur à deux joueurs, règles du cerveau. La lecture de sa main est une estimation, réglée sur de vrais abattages à petites limites.

<br clear="right">

### 2. Prendre une leçon

<img src="images/lecon.jpg" width="300" align="right" alt="Question de leçon sur un tapis bordeaux, avec la cote expliquée">

Trois règles à lire, puis des questions. Chaque réponse est expliquée, et tu peux refaire tes erreurs à la fin.

Face à une mise, la leçon raconte tout le coup : positions, relance, lead, tailles, check-raise. Après ta réponse, elle le décortique en cinq étapes :

1. **Le prix** : l'équité qu'il te faut
2. **Tes cartes** : les cartes à venir, une par une. Celles qui te mettent devant, celles qui aident, les pièges et les ratés
3. **Sa range** : avec quoi il fait cette action, et ce que tu bats
4. **La décision** : ce que rapportent se coucher, payer et relancer, d'après le solveur
5. **Et si ?** : autre taille, autre turn, joueur qui ne bluffe jamais ou qui attaque tout

**Thèmes :** la cote, lire sa main, la SB quand le bouton limpe, la BB contre un limp, le tête-à-tête en SB, payer un tapis, **tes propres erreurs**, et un entraînement complet.

**À dire :** « Donne-moi une leçon sur mes propres erreurs. »

<br clear="right">

### 3. Trouver mes fuites

<img src="images/bilan.jpg" width="300" align="right" alt="Feuille de match avec les fuites classées">

Une feuille de match : résultats, situations où tu t'écartes le plus des charts, folds rue par rue, mains à revoir et trois consignes pour la prochaine session.

**À dire :** « Trouve mes fuites et classe-les. »

<br clear="right">

### 4. Suivre mes progrès

<img src="images/progres.jpg" width="300" align="right" alt="Courbes de progression sur fond violet">

Tes chiffres par semaine ou par mois. L'outil distingue une vraie évolution d'un simple hasard, et signale les périodes avec trop peu de mains.

**À dire :** « Compare mes mains de décembre et de novembre. »

<br clear="right">

### 5. Vérifier une range

<img src="images/ranges.jpg" width="300" align="right" alt="Grille de 169 mains en couleur">

Choisis la situation et la profondeur, puis touche une main. Couvre l'Expresso, à trois joueurs et en tête-à-tête. Pour le 6-max et le 8-max, le coach répond avec des ranges estimées.

**À dire :** « Je fais quoi avec K7o en SB à 12 BB ? »

<br clear="right">

### 6. Calculer une cote

<img src="images/cote.jpg" width="300" align="right" alt="Calculateur de cote sur tapis vert">

Pose tes cartes, le board, le pot et la mise. Tu vois l'équité nécessaire, la tienne, et le gain contre chaque type de main. Le calcul se fait dans la page.

**À dire :** « QTo sur 7-9-J, je dois payer 5 BB dans 15 : bon call ? »

<br clear="right">

### 7. Demander au solveur

<img src="images/solveur.jpg" width="300" align="right" alt="Solution du solveur avec la stratégie de la main A4s">

Suis la main étape par étape : ce que ferait ta main, ta range entière et celle de l'adversaire. À deux joueurs, après le flop. Les ranges de départ sont estimées par le coach, qui te les indique.

**À dire :** « Passe cette main au solveur. »

<br clear="right">

### 8. Étudier les adversaires

<img src="images/adversaires.jpg" width="300" align="right" alt="Tendances des adversaires selon la taille de mise">

Quand le groupe se couche selon la taille de mise, combien il limpe, comment il réagit aux tapis, avec la façon d'en profiter. Jamais un joueur en particulier.

**À dire :** « Comment jouent les adversaires sur mes tables ? »

<br clear="right">

### 9. Consulter le cerveau

<img src="images/cerveau.jpg" width="300" align="right" alt="Fiches de règles avec recherche">

Toutes les règles en fiches, avec une recherche par mot, un filtre par thème et le niveau de confiance de chacune.

**À dire :** « Que dit le cerveau sur les pots à trois joueurs ? »

<br clear="right">

### 10. Faire le quiz

<img src="images/quiz.jpg" width="300" align="right" alt="Question du quiz sur un tapis prune, avec les cartes adverses cachées">

Dix coups d'Expresso racontés rue par rue. Tu devines ce qu'il peut avoir, tu choisis l'action, puis la taille. Chaque choix est expliqué, avec sa range avant et après, qui paie, le prix et ce qui changerait la réponse. À la fin, un score par compétence et tes coups à reprendre.

**À dire :** « Fais-moi le quiz de lecture. »

<br clear="right">

La page contient aussi des spots inventés : flops, profondeurs et mains tirés au sort, puis résolus. « Nouveau quiz » en tire dix que tu n'as pas vus. `python3 solveur/spots.py -n 5` en fabrique d'autres.

### 11. Parler bankroll et limites

Une base à part, `Coaching_Bankroll_CEV.md`, et un calculateur, `outils/bankroll.py`, sur les grilles officielles Winamax. L'agent dit si ton CEV est fiable, ce qu'il rapporte, quelle bankroll il faut, quand monter ou descendre, et si une deuxième table vaut le coup. Il donne toujours le risque avec le gain.

Pour essayer toi-même : `python3 outils/interfaces.py simulateur -o simulateur.html`. Des curseurs pour le CEV, la bankroll, la limite, le nombre de parties, le rake, le rakeback, les règles de montée et de descente. La courbe se met à jour tout de suite.

**À dire :** « J'ai 60 de CEV sur 500 spins et 100 € : je peux passer en 2 € ? »

### 12. Trouver les joueurs faibles

`outils/niveau.py` additionne ce que coûtent les erreurs visibles de tes adversaires : tapis payés sans la cote, folds de trop, mains hors chart, bonnes mains oubliées. Il compare ensuite les horaires, les jours, les rooms et les limites, avec une marge d'erreur. Il dit clairement quand l'écart n'est pas prouvé. Aucun pseudo n'est gardé.

**À dire :** « Voici tous mes exports. Où et quand sont les joueurs les plus faibles ? »

## Sans agent

Les pages se fabriquent aussi à la main, avec Python :

```
pip install phevaluator
python3 outils/interfaces.py tout -o site --export mes_mains.zip
```

Ouvre ensuite `site/index.html`. Le replay commenté, lui, a besoin du coach pour écrire les avis.

## Ce qu'il y a dans le dépôt

| Dossier ou fichier | Rôle |
|---|---|
| `CLAUDE.md` | Le comportement de l'agent : accueil, menu, bonne interface pour chaque demande |
| `INSTRUCTIONS_IA.md` | La méthode détaillée du replay |
| `PROMPTS.md` | Des demandes prêtes à copier |
| `Cerveau_Poker_Aymeric.md` | Les règles, les ranges, et les fuites d'Aymeric |
| `interfaces/` | Un modèle de page par outil |
| `outils/` | Lecture des mains, calculs, fabrication des pages |
| `solveur/` | Installation et usage du solveur postflop |
| `donnees/` | Charts préflop Expresso et coups du quiz |
| `Coaching_Bankroll_CEV.md` | CEV, ROI, bankroll, limites, volume, multitabling, mental |
| `donnees/` | Charts préflop Expresso |
| `exemple/` | Un replay et une solution du solveur déjà faits |

## À savoir

- Uniquement pour des parties terminées. L'aide pendant une partie est interdite par les sites.
- Tes mains restent dans ta conversation, elles ne sont pas ajoutées au dépôt.
- Tu n'es pas Aymeric ? Dis-le à l'agent : il garde les règles et les charts, sans ses statistiques.
- Le solveur utilisé est [postflop-solver](https://github.com/b-inary/postflop-solver), sous licence AGPL-3.0. Il est téléchargé à l'installation.
