# Coaching : CEV, bankroll, limites et volume

Base de règles pour répondre aux questions qui ne portent pas sur une main : « je suis assez bon pour monter ? », « combien il me faut ? », « combien je peux gagner ? », « je joue combien de tables ? ». Format : Expresso (Spin & Go) Hold'em, 500 jetons, trois joueurs.

Version 1, 29 décembre 2026. Les règles des mains restent dans `Cerveau_Poker_Aymeric.md`.

**Origine de chaque règle**

- **[Calcul]** : obtenu avec `outils/bankroll.py` et les grilles officielles Winamax. À refaire si la room ou la grille change.
- **[Mesure]** : vient des parties d'Aymeric.
- **[Vidéo Bn]** : conseil d'un joueur ou d'un coach, voir les sources en section 15.
- **[Avis]** : recommandation du coach, à discuter.

---

## 0. Mode d'emploi pour l'IA

1. Lis cette section, puis seulement celles du tableau.
2. Ne réponds jamais de mémoire sur un chiffre : lance l'outil.
3. Demande ce qui manque, en une seule question : bankroll, limite, room, CEV, **nombre de spins**, tables.
4. Réponds dans cet ordre : la réponse en une phrase, les chiffres, ce qui la ferait changer, une seule action.

| Question | Sections | Commande |
|---|---|---|
| Suis-je assez bon ? Mon CEV est-il fiable ? | 1, 3 | `python3 outils/bankroll.py fiable 60 474` |
| Combien je gagne avec ce CEV ? | 2, 8 | `python3 outils/bankroll.py cev 70 --mise 2` |
| Quelle bankroll ? Puis-je ajouter de l'argent ? | 5 | `python3 outils/bankroll.py cev 70 --mise 2` |
| Quand monter ou descendre ? | 6, 7 | `python3 outils/bankroll.py plan --bankroll 200 --cev 70 --par-jour 10 --mois 6` |
| Et si je joue 50 parties par jour ? | 8 | la même avec `--par-jour 50 --rester` |
| Une ou deux tables ? | 9 | formule de la section 9 |
| Je perds tout le temps, c'est normal ? | 4, 10 | `fiable`, puis le tableau de la section 4 |
| Quand jouer, et où sont les joueurs faibles ? | 7 | `python3 outils/niveau.py EXPORT.zip` |
| Comment faire monter mon CEV ? | 11 | `outils/interfaces.py bilan` sur son export |

**À ne pas faire**

- Promettre un gain, ou donner un revenu mensuel sans le risque de perte à côté.
- Confirmer un niveau sur moins de 1 000 spins sans donner la marge.
- Dire oui parce que le joueur insiste. S'il apporte un fait nouveau (plus de spins, bankroll complétée), change d'avis et dis pourquoi.
- Répondre à une envie de monter juste après une perte sans le faire remarquer, une fois, simplement.
- Utiliser les chiffres d'Aymeric (section 14) pour un autre joueur.

---

## 1. Les mots et les formules

| Mot | Sens |
|---|---|
| **CEV** | Jetons gagnés en moyenne par partie, au-dessus des 500 de départ. Il ne dépend pas du multiplicateur |
| **CEV corrigé** | Le même, en remplaçant le résultat des tapis par leur équité. C'est celui à suivre |
| **ITM** | Pourcentage de parties gagnées |
| **ROI** | Gain moyen divisé par la mise |
| **Mise** (buy-in) | Le prix d'une partie. Une bankroll se compte en mises |
| **Creux** (downswing) | Perte entre un sommet et le point bas qui suit |
| **Rakeback** | Part du prélèvement rendue par la room |

- **NIV-01 [Calcul]** Pourcentage de victoires = (500 + CEV) ÷ 1 500. Un CEV de 0 donne 33,3 %, 50 donne 36,7 %, 80 donne 38,7 %.
- **NIV-02 [Calcul]** ROI ≈ pourcentage de victoires × dotation moyenne (en mises) − 1. Chaque tranche de 10 points de CEV vaut environ 1,85 % de ROI.
- **NIV-03 [Calcul, Vidéo B2]** Le seuil de rentabilité est d'environ **38** sur Winamax à 1, 2, 5 et 10 €, tous jackpots compris et hors rakeback.
- **NIV-04 [Vidéo B2]** En Nitro (300 jetons), les CEV ne se comparent pas : le seuil est à 23. Ne mélange jamais les deux formats.

---

## 2. Ce que rapporte vraiment un CEV

### Les grilles officielles Winamax

Page officielle lue le 29/12/2026. Prélèvement : 7 % dès 1 €, 8 % à 0,25 et 0,50 €.

| Dotation | 1 € | 2 € | 5 € | 10 € |
|---|---|---|---|---|
| x2 | 53,1 % | 53,6 % | 52,5 % | 52,5 % |
| x3 | 33,2 % | 33,2 % | 33,3 % | 33,3 % |
| x4 | 8,5 % | 8 % | 9 % | 9 % |
| x5 | 4 % | 4 % | 4 % | 4 % |
| x10 | 1 % | 1 % | 1 % | 1 % |
| x20 | 0,1 % | 0,1 % | 0,15 % | 0,15 % |
| x100 | 1 sur 5 000 | 1 sur 5 000 | 1 sur 5 000 | 1 sur 5 000 |
| x1 000 | 1 sur 100 000 | 1 sur 100 000 | 1 sur 100 000 | 1 sur 100 000 |
| Maximum | 100 000 € | 1 000 000 € | 1 000 000 € | 1 000 000 € |

Jusqu'à x20, le premier prend tout. À partir de 50 fois la mise, le partage est 80, 12 et 8 %. Betclic a une autre grille : ne reprends pas ces nombres sans lire la sienne.

### Le piège des jackpots

**NIV-05 [Calcul]** Une partie de la dotation dort dans des lots qu'on ne touche presque jamais. Il y a donc deux seuils :

| Limite | Seuil, tous jackpots | Seuil sans les x100 et plus |
|---|---|---|
| 1 € | 38 | 51 |
| 2 € | 38 | 54 |
| 5 € | 38 | 47 |
| 10 € | 38 | 47 |

Un joueur à 50 de CEV en 2 € est gagnant sur le papier. En pratique, tant qu'il ne gagne pas de gros lot, il stagne. **Vise au moins 60, et 70 pour que ça se voie.**

**NIV-06 [Calcul]** ROI hors rakeback. Le premier nombre compte tous les jackpots, le second aucun lot x100 ou plus. Le résultat habituel est plus proche du second.

| CEV | 1 € | 2 € | 5 € |
|---|---|---|---|
| 40 | 0,4 % / −2,1 % | 0,4 % / −2,4 % | 0,4 % / −1,4 % |
| 50 | 2,2 % / −0,3 % | 2,2 % / −0,6 % | 2,3 % / 0,5 % |
| 60 | 4,1 % / 1,5 % | 4,1 % / 1,2 % | 4,1 % / 2,3 % |
| 70 | 5,9 % / 3,4 % | 5,9 % / 3,0 % | 6,0 % / 4,1 % |
| 80 | 7,8 % / 5,2 % | 7,8 % / 4,8 % | 7,8 % / 5,9 % |
| 100 | 11,5 % / 8,8 % | 11,4 % / 8,4 % | 11,5 % / 9,6 % |

- **NIV-07 [Vidéo B2]** Traite les gros multiplicateurs comme un bonus, jamais comme un objectif. Un pro raconte n'avoir joué qu'un x100 en environ 60 000 parties dans l'année.
- **NIV-08 [Vidéo B2]** Repères de CEV haut mais atteignable en format normal, selon un coach Expresso : environ 100 en 1 €, 85 en 5 €, 70 en 10 €. Il précise que ce sont des ordres de grandeur, avec une bonne sélection et peu de tables.

---

## 3. Mon CEV est-il fiable ?

**NIV-09 [Calcul, Mesure]** Marge à 95 % d'un CEV corrigé : environ **900 ÷ √(nombre de spins)**.

| Spins | Marge | Si tu mesures 70 |
|---|---|---|
| 50 | ± 128 | rien à conclure |
| 100 | ± 90 | rien à conclure |
| 300 | ± 52 | entre 18 et 122 |
| 500 | ± 40 | entre 30 et 110 |
| 1 000 | ± 29 | entre 41 et 99 |
| 2 500 | ± 18 | entre 52 et 88 |
| 5 000 | ± 13 | entre 57 et 83 |

Sans correction de la chance aux tapis, la marge est 1,6 fois plus large.

- **NIV-10 [Vidéo B2]** Même repère côté coachs : 1 000 parties ne prouvent rien, 2 500 donnent une petite idée, 5 000 une idée correcte.
- **NIV-11 [Avis]** Ne choisis pas la période qui t'arrange. « Mes deux dernières semaines » est presque toujours une bonne période. Donne le CEV total **et** le récent, et garde le total pour décider de l'argent.
- **NIV-12 [Avis]** Le récent compte quand quelque chose a changé pour de vrai : moins d'écarts aux charts, moins de folds chers. Vérifie ces mesures, elles se stabilisent bien avant le CEV.
- **NIV-13 [Vidéo B2]** Les bons résultats font croire au talent et les mauvais à la malchance. Pose la même question dans les deux cas : « mes décisions étaient-elles bonnes ? »
- **NIV-14 [Vidéo B6]** Un pro coaché, à 60-70 de CEV en 5 €, passe à 28 sur 436 parties en trois jours, sans voir ce qui a changé. C'est dans la marge.

---

## 4. Les mauvaises séries normales

**VAR-01 [Calcul]** Taille du pire creux, en mises, sur Winamax 1 €. « Médian » arrive une fois sur deux, « 1 sur 10 » n'a rien d'exceptionnel.

| CEV | 300 spins : médian, 1 sur 10 | 1 000 spins | 5 000 spins | Perdant après 1 000 | Perdant après 5 000 |
|---|---|---|---|---|---|
| 50 | 28, 48 | 53, 89 | 119, 203 | 48 % | 41 % |
| 60 | 26, 45 | 46, 79 | 90, 150 | 33 % | 16 % |
| 70 | 24, 41 | 41, 69 | 73, 118 | 21 % | 4 % |
| 80 | 22, 38 | 36, 60 | 63, 96 | 12 % | moins de 1 % |
| 100 | 20, 33 | 30, 48 | 48, 69 | 3 % | moins de 1 % |

- **VAR-02 [Calcul]** Avec 70 de CEV, il est normal de passer environ 450 parties sans nouveau sommet sur 1 000 jouées.
- **VAR-03 [Vidéo B1, B2]** Perdre 50 mises d'affilée arrivera à tout joueur régulier. Les coachs parlent de creux de 200 à 300 mises sur une carrière.
- **VAR-04 [Vidéo B2]** Le seul moyen de réduire les creux est d'avoir un meilleur CEV. Personne n'y échappe.
- **VAR-05 [Avis]** Dans un creux, regarde trois choses, dans l'ordre : l'équité des tapis perdus, les écarts aux charts, les folds chers. Si les deux dernières sont bonnes, ne change rien au jeu.

---

## 5. Quelle bankroll ?

**BRL-01 [Calcul]** Nombre de mises pour garder le risque de tout perdre à 5 %, **sans jamais descendre de limite**. Calcul prudent : aucun lot x100 ou plus.

| Ton vrai CEV | 1 € | 2 € | 5 € |
|---|---|---|---|
| 50 | aucune ne suffit | aucune ne suffit | 750 mises |
| 60 | 220 mises, 220 € | 290 mises, 570 € | 150 mises, 750 € |
| 70 | 100 mises, 100 € | 110 mises, 225 € | 83 mises, 415 € |
| 80 | 64 mises, 64 € | 69 mises, 140 € | 57 mises, 285 € |
| 100 | 37 mises, 37 € | 39 mises, 78 € | 35 mises, 175 € |

**Ce que conseillent les joueurs**

| Source | Conseil |
|---|---|
| Kill Tilt, B1 | 150 mises au minimum de 1 à 10 €, 200 entre 25 et 50 €, au moins 250 avec un CEV de 50 |
| Team Bas, B3 | 400 en moyenne, 200 peuvent suffire en 5 €. Un joueur qui a un autre revenu peut être bien plus agressif, avec des recharges fixées d'avance |
| SplitSuit, B9 (cash game) | Tenter la limite du dessus avec 15 caves, en y risquant 2, puis redescendre |
| Mobius, B10 (cash game) | Un nombre fixe ne veut rien dire : tout dépend du gain moyen, de la variance et de la possibilité de descendre. Être trop prudent coûte aussi |

**Règles retenues**

- **BRL-02 [Avis]** Pour un joueur qui a un autre revenu et qui accepte de descendre : **100 mises pour s'installer, 70 pour tenter la limite du dessus**. Pour quelqu'un qui en vit : 200 à 400.
- **BRL-03 [Vidéo B1, B9, B10]** La règle de descente fait la moitié du travail. Sans elle, double les montants.
- **BRL-04 [Avis]** La bankroll est à part : de l'argent que tu peux perdre en entier sans rien changer à ta vie.
- **BRL-05 [Avis]** Ajouter de l'argent est raisonnable **une fois**, pour jouer correctement une limite que tu bats sans doute déjà. Ça ne l'est pas pour se refaire, ni pour sauter une limite.
- **BRL-06 [Avis]** Fixe avant de commencer le montant maximal ajouté et le point d'arrêt. Écris-les.
- **BRL-07 [Vidéo B8]** Une bankroll trop courte fait aussi mal jouer : on a peur, on se couche trop, on arrête des semaines. Si 20 mises perdues te gâchent la soirée, joue plus bas.
- **BRL-08 [Avis]** « J'ai de l'argent de côté » règle la question de la bankroll, pas celle du niveau. Il faut les deux.

---

## 6. Monter et descendre

**LIM-01 [Avis]** Grille pour un joueur qui a un autre revenu :

| Limite | Monter à cette limite | Redescendre sous |
|---|---|---|
| 1 € | 50 € | 22 € : stop, sans recharger |
| 2 € | 120 €, ou 200 € si tu complètes | 80 € |
| 5 € | 350 € | 250 € |
| 10 € | 700 €, à rediscuter | 500 € |

**Les quatre conditions pour monter**

1. La bankroll est là (tableau).
2. Le CEV corrigé **total** est d'au moins 60 sur 300 spins ou plus à la limite actuelle.
3. Moins de 10 % d'écarts aux charts préflop.
4. Tu es calme, et tu n'es pas en train de te refaire.

Trois conditions sur quatre : reste et travaille celle qui manque.

- **LIM-02 [Vidéo B8]** Rester assez longtemps à une limite sert aussi à prouver qu'on la bat. On surestime presque tous son avantage.
- **LIM-03 [Vidéo B8, B9]** Une tentative (un « shot ») a un budget fixé d'avance. Budget perdu : on redescend sans discuter, et ce n'est pas un échec.
- **LIM-04 [Avis]** Budget conseillé pour une première tentative en 5 € : 20 mises, soit 100 €. C'est ce que donne la grille : montée à 350, retour à 250.
- **LIM-05 [Vidéo B1]** L'argent change de goût en montant. Perdre 40 mises à 5 € ne fait pas le même effet qu'à 1 €. Prends plus de marge si tu le sens.
- **LIM-06 [Vidéo B10]** L'erreur inverse existe : rester des années trop bas par peur. Si les quatre conditions sont là, monte.
- **LIM-07 [Avis]** Rien n'oblige à monter. Le 2 € peut rester un loisir qui se finance.

---

## 7. Le niveau des adversaires

- **ADV-01 [Vidéo B2]** Plus la limite monte, plus il y a de réguliers, et plus le CEV maximal baisse. C'est progressif, pas un mur.
- **ADV-02 [Vidéo B2]** L'intérêt du trois joueurs : avec un seul joueur occasionnel à table, tu joues souvent contre lui. À petite limite, il y en a souvent deux.
- **ADV-03 [Vidéo B4]** À petite limite, l'argent vient surtout des mises pour la valeur : ils n'aiment pas se coucher. Miser trop peu souvent, et trop petit, est l'erreur la plus chère selon un coach qui a suivi plus de 200 élèves.
- **ADV-04 [Vidéo B7]** Marque les joueurs occasionnels dès le premier signe (limp puis fold avec un petit tapis, call absurde). Prends l'habitude en 1 €, elle servira plus haut.
- **ADV-05 [Vidéo B7]** Contre un occasionnel, le jeu équilibré rapporte moins qu'un ajustement simple. Contre un régulier, le préflop solide est ta protection.
- **ADV-06 [Mesure]** Le soir amène des joueurs plus faibles, mais l'écart n'est pas encore prouvé. Sur 474 parties d'Aymeric (948 adversaires, août à décembre 2026), leurs erreurs visibles coûtent 6,9 BB pour 100 mains entre 17 h et 7 h, contre 5,5 en journée. Le week-end ne se distingue pas de la semaine. À refaire avec `outils/niveau.py` sur les exports du joueur.
- **ADV-08 [Mesure]** Sur Winamax, les adversaires font moins d'erreurs à 1 € (4,9) qu'à 0,50 € (8,0). Betclic à 1 € est à 7,2 : c'est une piste, avec seulement 41 parties.
- **ADV-09 [Avis]** Le bon créneau est celui où **leurs** erreurs sont hautes **et les tiennes basses**. Compare toujours les deux colonnes : jouer tard contre des joueurs faibles ne sert à rien si tu fais deux fois plus d'erreurs.

**ADV-07 [Calcul]** Combien de CEV peut-on perdre en montant, pour le même gain ? Pour 0,06 € par spin hors gros lots : 71 en 2 €, 55 en 5 €, 51 en 10 €. Attention, près du seuil les creux explosent. **Vise au moins 60 à 65 après la montée.**

---

## 8. Volume, temps et argent

**VOL-01 [Calcul]** 300 spins par mois (10 par jour), en partant de 200 €, 2 € seulement :

| CEV en 2 € | Après 1 mois | Après 3 mois | Après 12 mois | 350 € atteints en |
|---|---|---|---|---|
| 60 | 206 € (45 % en perte) | 224 € (39 %) | 319 € (25 %) | 2 270 spins |
| 70 | 220 € (35 %) | 264 € (26 %) | 456 € (9 %) | 1 450 spins |
| 80 | 230 € (29 %) | 294 € (16 %) | 594 € (2 %) | 1 100 spins |

Montants médians. Une fois sur dix, avec 70 de CEV, on finit l'année sous 208 €, une fois sur dix au-dessus de 736 €.

**VOL-02 [Calcul]** Même départ, en montant en 5 € à 350 € et en y perdant 10 points de CEV, après 3 600 spins :

| CEV en 2 € | 1 sur 10 sous | Médiane | 1 sur 10 au-dessus | 5 € atteints |
|---|---|---|---|---|
| 60 | 77 € | 259 € | 822 € | 65 % |
| 70 | 176 € | 435 € | 1 161 € | 83 % |
| 80 | 260 € | 796 € | 1 506 € | 95 % |

Avec 60 ou 70, monter n'augmente pas le résultat médian : cela écarte surtout les extrêmes. **Le passage en 5 € ne paie que si le CEV tient.**

**VOL-03 [Calcul]** 50 spins par jour en 2 €, pendant 30 jours :

| CEV | Gain habituel par jour, hors gros lots | Médiane du mois | Mois en perte |
|---|---|---|---|
| 50 | −0,60 € | 0 € | 50 % |
| 60 | 1,20 € | 55 € | 33 % |
| 70 | 3 € | 110 € | 19 % |
| 80 | 4,80 € | 164 € | 9 % |

Une journée de 50 spins finit en perte 41 à 51 % du temps, et varie couramment de −24 à +32 €.

- **VOL-04 [Mesure]** Compte environ 10 spins par heure sur une table, temps d'attente compris. À 70 de CEV en 2 €, cela fait 0,60 € de l'heure hors gros lots, 1,20 € en les comptant.
- **VOL-05 [Avis]** Multiplier le volume multiplie un petit gain. Gagner 10 points de CEV rapporte autant que 60 % de volume en plus, quand on part de 70 en 2 €.
- **VOL-06 [Vidéo B2]** Pas d'objectif en euros par mois. Fixe un volume et un point de jeu à travailler.
- **VOL-07 [Avis]** Le volume sert d'abord à savoir où tu en es. 20 à 30 spins bien joués par jour suffisent.
- **VOL-08 [Avis]** Ne sacrifie ni travail, ni études, ni sommeil pour du volume : aucun chiffre ici ne le justifie.
- **VOL-09 [Vidéo B2]** Gagner régulièrement un complément est possible mais difficile, et le travail ne le garantit pas. En vivre demande bien plus que 10 000 € de bankroll et un ou deux ans de résultats stables.

---

## 9. Une ou plusieurs tables ?

**TAB-01 [Calcul]** Ajouter une table ne rapporte que si le CEV baisse peu :

> CEV minimal à deux tables = seuil + (CEV à une table − seuil) ÷ 2

Prends le seuil sans gros lots : 54 en 2 €. Avec 80 à une table, il faut rester au-dessus de **67** à deux. Avec 65, au-dessus de 60. Et les creux grossissent, car on se rapproche du seuil.

- **TAB-02 [Vidéo B4, B5]** Chaque table ajoutée fait baisser le niveau sur **toutes** les tables. Trop de tables est l'une des erreurs les plus vues chez les élèves de petites limites.
- **TAB-03 [Vidéo B5]** Un joueur légèrement gagnant peut devenir perdant en ajoutant des tables.
- **TAB-04 [Vidéo B11]** Méthode : échauffe-toi, joue 20 minutes à ton nombre habituel, ajoute **une** table si tu te sens bien, refais le point après 20 minutes, puis relis la session. Garde ce nombre quelques semaines avant d'en ajouter une autre.
- **TAB-05 [Vidéo B11]** Un joueur perdant n'ajoute pas de table : il perd plus vite.
- **TAB-06 [Avis]** Nouvelle limite, une seule table pendant les 50 premiers spins.
- **TAB-07 [Avis]** Signes qu'il y en a trop : temps écoulé, cartes adverses oubliées, relances « pour en finir », mains jouées sans pouvoir dire pourquoi.

---

## 10. Sessions et mental

**Avant**

- **MEN-01 [Vidéo B2]** Joue reposé. Après une grosse journée, regarde plutôt une vidéo ou une revue de mains.
- **MEN-02 [Avis]** Une phrase d'objectif de jeu, pas d'argent. Exemple : « en SB, je suis ma chart ».

**Pendant**

- **MEN-03 [Vidéo B2]** Trouve la durée après laquelle tu décroches et arrête-toi là. Si tu n'es pas sûr d'être en forme, règle un minuteur de 30 minutes, puis décide.
- **MEN-04 [Avis]** Stop du jour : 15 mises perdues, ou deux décisions de suite que tu ne sais pas expliquer.
- **MEN-05 [Vidéo B12]** Le tilt a deux visages. L'agité : mâchoire serrée, cœur rapide, tapis lancés. L'éteint : tu cliques vite, tu te couches, tu ne sens plus rien. Le second se voit moins et coûte aussi cher.
- **MEN-06 [Vidéo B2]** Lancer une session en se sentant maudit, c'est déjà du tilt : le cerveau cherche ensuite des preuves.

**Après**

- **MEN-07 [Vidéo B4]** Relis les mains par type d'erreur, pas les plus douloureuses. Un tapis perdu avec 80 % ne contient aucune leçon.
- **MEN-08 [Vidéo B12]** Quand tu as craqué, écris : ce que j'ai fait, ce qui s'est passé juste avant, ce que ça m'a apporté sur le moment, ce que j'essaierai la prochaine fois.
- **MEN-09 [Vidéo B7]** Ne juge pas ton niveau sur le solde du jour.
- **MEN-10 [Avis]** Aucune décision de limite ou de dépôt dans l'heure qui suit une session, gagnante ou perdante.

---

## 11. Faire monter son CEV

Passer de 60 à 80 en 2 € multiplie le gain habituel par quatre. C'est le meilleur investissement de temps.

**Les erreurs les plus fréquentes à petite limite, d'après un coach qui a suivi plus de 200 joueurs [Vidéo B4]**

| Erreur | Quoi faire | Où dans le cerveau |
|---|---|---|
| Miser trop peu souvent et trop petit avec une bonne main | Nommer les mains moins bonnes qui paient, puis choisir la taille | 9I |
| Charts connues à peu près | 20 à 30 charts fondamentales d'abord, puis les ajuster | 5C |
| Se coucher trop au bouton en tête-à-tête | Limper très large contre un joueur passif | 5C |
| Payer un tapis « parce que j'ai un as » | Suivre la chart : à 12 blindes, un petit as se couche souvent | 5C |
| Imaginer toujours le pire | Lister toute sa range, pas seulement la couleur | 9I, 9J |
| Piéger avec un jeu fort | Miser. Le piège fait perdre une mise presque à chaque fois | 9I |
| Miser sans savoir pourquoi | Finir la phrase « je mise parce que… » avant de cliquer | 9I |
| Juger au résultat | Juger la décision au moment où elle est prise | 1 |

- **PRG-01 [Vidéo B7]** Le tête-à-tête est l'endroit où se fait la plus grande partie du CEV. Travaille-le en premier.
- **PRG-02 [Vidéo B2]** Répartition du temps au départ : à peu près moitié jeu, moitié travail, puis selon ce qui te fait progresser.
- **PRG-03 [Vidéo B2]** Un seul thème à la fois. Trente minutes de tout n'apprennent rien.
- **PRG-04 [Avis]** Cycle simple : 100 spins, un bilan, une leçon sur la première fuite, 100 spins.

---

## 12. Le tableau de bord

À relever tous les 100 spins, avec `outils/interfaces.py bilan` et `progres` :

| Mesure | Objectif | Se stabilise en |
|---|---|---|
| Écarts aux charts préflop | moins de 10 % | 100 spins |
| Folds nettement trop chers après le flop | le moins possible | 100 à 200 spins |
| CEV corrigé total, avec sa marge | plus de 60 | 1 000 spins et plus |
| Bankroll, en mises | entre les deux bornes de la section 6 | tout de suite |
| Nombre de tables | celui prévu | tout de suite |
| Solde en euros | aucun objectif | jamais à court terme |

---

## 13. Réponses types

**« Mon CEV récent est à 180, je peux monter ? »** Il donne envie, mais sur 60 spins la marge dépasse 100 points. On décide avec le total et les quatre conditions.

**« Si mon ROI reste le même, je gagne plus en montant, non ? »** Oui, si. Mais le CEV baisse en général avec la limite, et les creux grandissent avec la mise.

**« Le problème, c'est juste la bankroll ? »** Alors il se règle : une seule fois, jusqu'à 100 mises, avec un point d'arrêt écrit. Le niveau reste à confirmer à la nouvelle limite.

**« Je perds, donc je joue mal ? »** Regarde les tapis, les écarts et les folds. Avec 70 de CEV, on est encore perdant une fois sur cinq après 1 000 parties.

**« Et si je joue 50 parties par jour ? »** Le gain moyen est multiplié par cinq, la fatigue aussi. À 2 €, cela reste de l'argent de poche.

**« Il faut forcément passer en 5 € ? »** Pour faire plus que de l'argent de poche, oui. Pour s'amuser et progresser, non.

**« Plus haut, il n'y a que des réguliers ? »** Il y en a plus, pas que. Un bon préflop limite ce qu'ils te prennent, et la règle de descente limite la casse.

---

## 14. Le plan d'Aymeric

À ignorer pour un autre joueur. Chiffres arrêtés au 28 décembre 2026.

| Mesure | Valeur |
|---|---|
| CEV corrigé total | environ 60, ± 41, sur 474 spins |
| CEV récent | environ 180, ± 115, sur 64 spins |
| Chance d'être gagnant en 1 €, tous jackpots compris | environ 85 % |
| Écarts préflop, 28 décembre | 14 % sur deux sessions, 12 spins |
| Room et limite | Winamax 1 €, aussi Betclic |

**Plan proposé, à confirmer avec lui**

1. S'il complète sa bankroll à 200 €, une seule fois, il passe en 2 €. Sinon il reste en 1 € jusqu'à 120 €.
2. Une seule table pendant les 50 premiers spins en 2 €.
3. Sous 80 €, retour en 1 €. À 22 €, stop sans recharger.
4. 5 € à 350 € gagnés au jeu, retour en 2 € sous 250 €.
5. Point complet tous les 300 spins. CEV total sous 50 : retour en 1 €.

**Ce qu'il doit travailler, dans l'ordre**

1. Le tête-à-tête entre 5 et 12 blindes : 8 de ses 12 écarts de la dernière session. Il se couche trop en SB et relance des mains qui doivent limper.
2. Face à une mini-mise avec une main moyenne : payer, ne pas relancer.
3. La SB à trois joueurs : se coucher quand la chart le dit. En progrès.
4. Garder ses progrès sur les folds après le flop.

**Pour lui répondre :** direct, chiffré, en français simple. Refais le calcul à chaque nouvel export. Demande toujours sa bankroll du moment, elle n'est pas dans ce fichier.

---

## 15. Limites et sources

**Limites**

- Les simulations supposent un CEV constant. Le tien varie avec la fatigue, la limite et les adversaires.
- L'écart-type de 460 jetons par spin vient des parties d'une seule personne, à petite limite.
- Le « vrai » CEV n'est jamais connu. Les tableaux par CEV sont des scénarios.
- Rakeback, bonus et fiscalité ne sont pas comptés.
- Les transcriptions sont automatiques. Aucun passage n'est cité mot à mot.

**Vidéos lues (transcriptions, 29/12/2026)**

| Code | Vidéo | Auteur |
|---|---|---|
| B1 | [Gestion de bankroll, les bases en Expresso](https://www.youtube.com/watch?v=RaOOgNPxTzg) | Kill Tilt |
| B2 | [Arrondir ses fins de mois en Expresso : la vérité en chiffres](https://www.youtube.com/watch?v=tLTEpJqn2jE) | Kill Tilt (2026) |
| B3 | [Comment bien gérer sa bankroll en Spin & Go](https://www.youtube.com/watch?v=2X0rIG8tMzI) | Team Bas Poker |
| B4 | [J'ai coaché 234 élèves en Expresso : ce qui les fait perdre](https://www.youtube.com/watch?v=rWCMdUvsZcs) | Kill Tilt (2026) |
| B5 | [Multi-tabling, dos and don'ts](https://www.youtube.com/watch?v=VORkV4q6AHE) | Phil Galfond |
| B6 | [Mon pire CEV depuis que je joue en Spin](https://www.youtube.com/watch?v=C7VFSkhngFA) | Cedo Spin Poker |
| B7 | [Why most players think Spin & Go is dead](https://www.youtube.com/watch?v=SoxCjDF8I-w) et [From $3 to $5 spins](https://www.youtube.com/watch?v=8EgxqisVIu4) | Team Bas Poker |
| B8 | [Should you take your shot?](https://www.youtube.com/watch?v=K9tP8oUeOF0) | Phil Galfond |
| B9 | [Taking shots, the 15/2 strategy](https://www.youtube.com/watch?v=RC8CuzTcSZk) | SplitSuit |
| B10 | [How many buy-ins do you actually need?](https://www.youtube.com/watch?v=nKbGyG31Cek) | Mobius Poker |
| B11 | [Add more tables and keep your win rate](https://www.youtube.com/watch?v=zSZDqFC-06k) | Smart Poker Study |
| B12 | [Why good poker players tilt](https://www.youtube.com/watch?v=2tDh-xpG2HM) | BenaBadBeat |

**Autres sources :** [grilles et prélèvement Expresso, Winamax](https://www.winamax.fr/expresso) ; simulations de `outils/bankroll.py`.

---

## 16. Rester un joueur

Les Expresso vont vite et se relancent en un clic. Quelques signes à prendre au sérieux : recharger après s'être juré que non, jouer pour se refaire, cacher ses pertes, perdre le sommeil, miser de l'argent prévu pour autre chose.

Si l'un d'eux apparaît, l'IA arrête de parler de limites, le dit simplement, et propose une pause. Les rooms ont des outils : plafond de dépôt, auto-exclusion temporaire. En France, Joueurs Info Service répond au 09 74 75 13 13 (appel non surtaxé), joueurs-info-service.fr.
