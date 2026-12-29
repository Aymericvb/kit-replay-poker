# Cerveau Poker : base de règles No-Limit Hold'em

Version 14, 29 décembre 2026. Priorité : tournois (MTT), hors ICM et KO, avec des repères cash game.
Base tirée de 59 vidéos et de 75 flops calculés au solveur, avec tes charts préflop exactes de PST2, ses solutions GTO à 25 et 12,5 BB, et l'analyse de 7 261 de tes mains d'Expresso Winamax et de 479 mains Betclic (liste en section 15), reformulée et complétée.

---

## 0. Mode d'emploi

### 0.1 Pour l'IA qui lit ce fichier

Tu es un coach. Le joueur te donne une main **déjà terminée** ou un exercice, et tu expliques quelle action est la plus judicieuse et pourquoi.

**Procédure, dans cet ordre :**

1. Reconstitue la situation avec la fiche 0.3. S'il manque la position, la profondeur effective ou l'action précédente, demande-les. Pour le reste, fais une hypothèse et annonce-la.
2. Calcule le tapis effectif (EFF-01), le pot, le SPR et la cote.
3. Estime la range de chaque joueur à partir du préflop, puis resserre-la à chaque action avec la méthode 9I.1. Dis ce que chaque action retire et ce qui reste. Raisonne sur des ranges, jamais sur une main unique.
4. Regarde si la main tombe dans une fuite connue du joueur (section 0B), puis trouve les règles applicables et cite leurs identifiants (exemple : `BB-07`).
5. Pour toute mise, dis quelles mains tu veux faire payer ou coucher, puis choisis la taille (9I.4). Compare au moins deux actions, dont celle jouée. Dis ce que chacune gagne, ce qu'elle risque et le pire scénario.
6. Donne d'abord l'action de base, puis l'ajustement selon le profil adverse.
7. Termine par le facteur qui ferait changer la réponse.

**Garde-fous :**

- Les règles sont des tendances, pas des lois. Si deux règles s'opposent, applique la section 12.
- Ne présente jamais une fréquence ou une range exacte qui n'est pas dans ce fichier comme un résultat de solver. Dis « estimation ».
- Juge la décision, pas le résultat du coup.
- Si la main est proche (plusieurs actions rentables), dis-le au lieu de trancher artificiellement.
- N'aide pas pendant une partie en cours. L'assistance en temps réel est interdite sur les sites de poker et peut faire bloquer le compte.

### 0.2 Niveaux de confiance

| Code | Signification |
|---|---|
| **A** | Dit clairement dans la source |
| **B** | Ordre de grandeur donné à l'oral, ou transcription imparfaite : à confirmer sur une range visuelle |
| **C** | Complément ajouté à la rédaction (calcul ou connaissance générale), absent des vidéos |

Sources : `V1` ranges préflop, `V2` c-bet bouton, `V3` big blind, `V4` positions et profils, `V5` cotes, `V6` sizing géométrique, `V7` 3-bet, `V8` bataille de blindes, `V9` turn, `V10` c-bet en pot 3-bet, `V11` bluff-catch, `V12` petit tapis, `V13` pots à plusieurs, `V14` joueurs passifs, `V15` à `V20` mains commentées, `V21` à `V34` compléments (6B à 6D, 9E à 9H), `V35` à `V46` lecture de la main adverse et choix de la taille (9I, 9J), `S1` calculs au solveur en tournoi (14C), `S2` et `S3` calculs en Expresso (14D, 14E), `R1` tes charts River et PST2 (5C.1 à 5C.5), `G1` solutions et EV GTO de PST2 (5C.6 à 5C.8), `N1` ranges 6-max et 8-max estimées à partir de `G1` (5D), `M1` tes parties (0B).

### 0.3 Fiche de main à remplir

```
Format : MTT / cash / KO        Phase : début / milieu / bulle / table finale
Table : 6-max / 8-max / 9-max   Blindes et ante :
Ma position :                   Ma main :
Mon tapis (BB) :                Tapis adverse (BB) :
Profil adverse :                Mon image :
Préflop : (qui ouvre, à combien, qui paie ou relance)
Flop :      Pot :      Action :
Turn :      Pot :      Action :
River :     Pot :      Action :
Ce que j'ai fait, et pourquoi :
```

### 0.4 Format de réponse attendu

1. **Verdict** : action conseillée, taille, et si la décision est nette ou proche
2. **Situation** : tapis effectif, pot, SPR, cote, position
3. **Ranges** : la mienne, celle de l'adversaire
4. **Pourquoi** : 2 à 4 raisons, avec les identifiants des règles
5. **Pourquoi pas les autres actions**
6. **Ce qui changerait la réponse**
7. **À retenir** : une phrase

### 0.5 Quelle section ouvrir

| Situation | Sections |
|---|---|
| **Toute main du joueur** | 0B, puis les sections ci-dessous |
| **Expresso, préflop** | 5C.3 par défaut. 5C.4 et 5C.5 seulement si l'adversaire est identifié comme bon joueur. 5C.6 et 5C.7 pour les situations absentes de 5C.3. 5C.8 pour savoir si une erreur est chère |
| **Expresso, après le flop** | 9H pour la logique, 14D à 16 BB et plus, 14E entre 10 et 15 BB, puis 9 à 12 |
| Personne n'a ouvert, 6-max ou 8-max | 5D en priorité entre 8 et 25 BB, puis 3, 5 et 5B |
| Face à une ouverture | 6B (selon la profondeur), puis 6, 7, et 5B sous 25 BB |
| Face à une ouverture de 2,5x et plus | 6C |
| Face à un limpeur | 6D. En Expresso, 5C.3 |
| Pot 3-bet hors de position | 9E |
| Turn après un flop checké | 9F |
| River : quelle taille miser, payer ou non | 9G, puis 9D |
| **Deviner sa main, ou choisir une taille selon ce qui paie** | 9I, exemples en 9J, outil `outils/lecture.py` |
| **Choisir un bluff, un 3-bet léger ou un call limite** | 9K, bloqueurs et débloqueurs, outil `outils/bloqueurs.py` |
| À quelle heure et sur quelle room jouer | outil `outils/niveau.py` |
| En big blind | 8, ou 8B contre la small blind |
| Trois joueurs ou plus | 8C en priorité |
| Flop, pot relancé une fois | 9 |
| Flop, pot 3-bet | 9B |
| Turn | 9C, 11, et 8.4 si le flop a été checké |
| River | 9D, 10, 11.4 |
| Adversaire faible ou très typé | 12, surtout 12.6 |
| Bankroll, CEV, ROI, limites, nombre de tables | autre fichier : `Coaching_Bankroll_CEV.md` |
| Chercher une main semblable déjà jouée | 14B |
| Fréquences précises par flop en tournoi | 14C : flop le plus proche, puis catégorie de main |

---

## 0B. Mes fuites : ce que montrent mes parties

Source `M1` : 7 261 mains et 410 Expressos, du 20 août au 22 décembre 2026, lus dans PST2. **À lire avant d'analyser une main du joueur** : si elle tombe dans une de ces fuites, le dire. « Récent » veut dire depuis le 1er novembre.

### 0B.1 Ce que l'échantillon permet de dire

- **Résultats :** 402 Expressos payants, 148 victoires (36,8 %), 209,25 € de buy-ins, 201,75 € de gains.
- **Niveau :** environ +39 jetons par Expresso une fois la chance à tapis retirée, avec une marge de ±39. Le joueur est donc probablement un peu gagnant en jetons, et à l'équilibre en argent.
- **Tendance :** +53 (±44) d'août à octobre sur 326 Expressos, -20 (±80) depuis novembre sur 76. L'écart n'est pas prouvé.
- **Position la plus faible :** la petite blinde en tête-à-tête, à -16 BB pour 100 mains sur 1 827 mains. C'est la seule position négative.
- **Écarts aux charts :** 6 079 décisions préflop comparées, 34 % d'écarts. Par mois : 46 % en août, 40 % en septembre, 29 % en octobre, 24 % en novembre, 30 % en décembre. **Le préflop a nettement progressé.**
- **Trou dans les données :** PST2 n'a presque rien entre le 29 août et le 23 septembre.
- Un écart à la chart n'est pas toujours une perte. Dans la plupart des situations, les résultats ne permettent pas de trancher. Une fuite est dite coûteuse seulement quand un chiffre le montre.

### 0B.2 Les fuites, par priorité

| ID | Fuite | Chiffres | Correction | Src |
|---|---|---|---|---|
| MOI-01 | **Je couche trop après le flop** | En duel : 59 % de folds au flop, 54 % à la turn, 51 % à la river. Les adversaires : 46 %, 40 %, 46 %. Pas de progrès récent : 65 % au flop depuis novembre | Calculer la cote avant de coucher. Contre un quart de pot, il faut 17 % d'équité ; un tiers, 20 % ; un demi, 25 % ; le pot, 33 % | M1 A |
| MOI-02 | **Je couche des paires et des tirages à bon prix** | 136 folds sur 720 (19 %) avaient assez d'équité même contre un adversaire qui ne bluffe jamais : 63 paires, 38 tirages, 16 mains top paire ou mieux. 65 fois face à une mise de 40 % du pot ou moins | Ne pas coucher une paire ou un bon tirage pour une petite mise. Voir SPR-06 et 0B.4 | M1 A |
| MOI-14 | **Je ne vois pas toujours mes quintes et couleurs** | 4 quintes ou couleurs couchées en duel alors qu'elles gagnaient environ 9 fois sur 10 (0B.4) | Face à une mise, vérifier dans l'ordre : couleur, quinte, paires. Surtout à la river, et quand la couleur ou la quinte s'est formée en checkant | M1 A |
| MOI-17 | **Il m'arrive de checker mes monstres en BB contre un limp** | Vers 25 BB à 3 joueurs : AA, KK, AKo et ATs checkés une fois chacun. AA rapporte 4,9 BB en relançant et 1,7 en checkant | Toujours relancer AA-TT et AK contre un limp (GTR-03) | M1, G1 B |
| MOI-03 | **En SB à 3 joueurs, je relance à 2x des mains à pousser** | Récent : 24 fois sur 105 décisions. AJo, 88, K9s, 97s, A8o, KQo, A2o | Suivre XPR-09 sous 15 BB. **À 25 BB, ce n'est pas une vraie erreur** : AJo rapporte 0,75 BB en tapis et 0,70 en relance | M1, G1 B |
| MOI-13 | **En SB face à un limp du bouton, je complète n'importe quoi** | Récent : 19 calls sur 70 décisions que la chart couche. Q2o, 86o, 95o, 72o, 82o, T3o | Coucher ces mains (XPR-17). Sur 35 cas, elles n'ont pas perdu plus que le fold, mais la marge est énorme | M1 C |
| MOI-04 | **En BB contre un limp, je relance avec des mains moyennes** | Récent : 17 fois sur 124 en tête-à-tête, 7 sur 68 à 3 joueurs. K7o-K9o, Q7o, A5s, A7o | Relancer seulement AA-JJ, KQ, KJ, QJ, JT et mains proches (XPR-04, 14, 18, 19). Le reste checke ou part à tapis | M1 B |
| MOI-15 | **En BB, je couche des mains qui devaient payer** | Face à une relance : 62 erreurs, 0,25 BB en moyenne. Face à un tapis : 51 erreurs, 0,45 BB en moyenne (Q9o, Q8o, A3s, J9o) | Payer 65s, 98o, 97o, K7o, J8s face à 2x. Face à un tapis court, vérifier XPR-06 et 16 : les folds de trop y sont les plus chers | M1, G1 B |
| MOI-05 | **Au bouton, je choisis parfois les mauvaises mains** | 81 mains ouvertes à tort (K7o, A2o, K3o, K8o, J8o), 44 couchées à tort (Q3s, 54s, 97s, 95s, T7s). Récent : 15 % d'écarts contre 23 % avant | Fuite très peu chère : à 25 BB, ouvrir K7o coûte 0,01 BB et A2o 0,10. À corriger en dernier | M1, G1 B |
| MOI-08 | **Je paie un tapis après avoir ouvert avec des mains trop justes** | QTo à 25 BB, KJo à 13 BB, AJo à 14 BB | Suivre XPR. Contre un joueur qui pousse très large, AJo et KJo deviennent possibles | M1 C |
| MOI-09 | **Je bluffe la river avec la mauvaise taille** | Sans paire : 64 % de folds avec 41 à 80 % du pot (39 fois), 25 % de folds avec une petite mise (16 fois) | Bluffer autour de 60 % du pot ou ne pas bluffer. Jamais contre un joueur qui paie tout. Voir PAS-09 | M1 B |

### 0B.3 Ce qui marche, à garder

| ID | Point fort | Chiffres | Src |
|---|---|---|---|
| MOI-06 | **En tête-à-tête en SB, la stratégie est presque corrigée** | 51 % d'écarts avant novembre, 22 % depuis. Il reste des tapis avec des mains à limper (Q6s, K9s, QJo, JTo) et des relances avec des mains à pousser (AKo, AQo) | M1 A |
| MOI-07 | **Je ne couche presque plus les mains à limper en SB** | Avant novembre, 275 folds de trop, soit 47 BB perdus en théorie. Depuis, 5 folds et 0,5 BB. Coût moyen : 0,17 BB par main (T9o, Q8o, 97o, J7o) | M1, G1 A |
| MOI-10 | Bonnes réponses aux tapis | Écarts : 6 % en BB contre le bouton, 11 % en SB contre le bouton, 13 % en BB en tête-à-tête | M1 A |
| MOI-11 | Pousser sur les limps rapporte | En BB en tête-à-tête, 107 tapis prévus par la chart : +0,65 BB en moyenne (±0,27) | M1 A |
| MOI-12 | Pousser court rapporte aussi | En SB en tête-à-tête, 304 tapis prévus par la chart : +0,48 BB en moyenne (±0,12) | M1 A |
| MOI-16 | Miser au flop sans rien fonctionne | Sans paire ni tirage : 42 % de folds contre une petite mise, 50 % contre une mise moyenne. Il en faut 24 % et 35 % | M1 B |

### 0B.4 Mains à revoir

**Mains fortes couchées** (priorité, voir MOI-14)

| Main | Situation | Jouée | Meilleur choix | Pourquoi |
|---|---|---|---|---|
| T♥3♥ | BB en tête-à-tête, river K♣ 6♥ K♥ 8♣ 7♥, mise 2 dans 2 | Fold | Relance ou call | Couleur. Environ 90 % d'équité, 33 % suffisent |
| Q♥5♥ | BB en tête-à-tête, turn 6♥ 9♥ 2♠ 2♥, mise 1 dans 4 | Fold | Relance | Couleur. Environ 85 %, 17 % suffisent |
| Q♠9♦ | BB en tête-à-tête, river T♥ T♦ K♣ J♣ 2♦, mise 2,6 dans 4 | Fold | Relance | Quinte au Roi. Environ 91 %, 28 % suffisent |
| T♣6♥ | BB, river 8♠ 6♣ 9♣ K♦ 7♠, mise 4 dans 4 | Fold | Relance ou call | Quinte au dix. Environ 91 %, 33 % suffisent |
| K♥7♦ | SB en tête-à-tête, flop 7♣ 4♣ 7♠, la BB fait tapis | Fold | Call | Brelan. Environ 85 %, 40 % suffisent |
| A♠7♣ | SB en tête-à-tête, turn 6♦ 5♥ A♦ T♦, tapis de la BB d'un peu plus du pot | Fold | Call | Top paire. Environ 66 %, 35 % suffisent |

**Autres mains**

| Main | Situation | Jouée | Meilleur choix | Pourquoi |
|---|---|---|---|---|
| K♦9♦ | SB, 22 BB, payé une ouverture à 3,5 BB. Flop K♣ 3♠ A♥, le bouton mise 8 dans 8 | Fold | Call | Deuxième paire : 53 % d'équité contre toute paire ou tirage, 33 % suffisent. |
| K♦7♥ | BB, pot limpé, 20 BB. Q♣ K♣ 2♣ 4♣, la SB mise 1 dans 4 | Fold | Call | 17 % suffisent. Environ 34 % d'équité contre toute paire ou tirage |
| K♦2♥ | BB, pot limpé, 13 BB. 9♥ J♠ 2♣ T♣, la SB mise 1,6 dans 4,6 | Fold | Call | Paire et tirage quinte par le ventre : environ 39 %, pour 21 % nécessaires |
| K♦5♦ | SB, 17 BB, c-bet sur 9♥ J♦ T♠, relance de la BB à 4,6 | Fold | Proche, call possible | Cote de 24 %, carte haute, quinte par le ventre, tirage couleur par deux cartes |
| 5♦2♦ | BB, pot limpé, mise 4 BB sur 7♦ 9♦ A♣, tapis de la SB à 10,6 | Fold | Call, ou miser moins au départ | 28 % nécessaires, environ 36 % avec le tirage couleur. Miser deux fois le pot met dans cette situation |
| A♠A♣ | SB, 14 BB, call contre le bouton qui ouvre à 3,5 BB | Call | Tapis | La chart dit tapis. Le call a laissé entrer la BB |
| Q♣4♠ | SB en tête-à-tête, 24 BB | Tapis | Limp | Gagné contre A5o, mais avec 36 % d'équité : bon résultat, mauvaise décision |
| Q♠8♠ | BB, 10 BB, relance le limp, mise 3 puis 7,8 sur 3♣ 5♥ 3♦ A♠ | Bluff | Check préflop, abandon à la turn | L'adversaire n'avait plus que 4 BB dans un pot de 12 : il ne couche presque jamais |
| K♠6♣ | BB, 19 BB, paie un tapis de 16 BB à la river sur A♠ A♦ Q♣ 5♥ 5♣ | Call | Fold | La main ne bat qu'un bluff pur, et ces joueurs bluffent rarement aussi cher |

Équités : simulation contre toutes les mains ayant au moins une paire ou un bon tirage au moment du choix. C'est volontairement sévère, puisque les bluffs sont exclus.

### 0B.5 Les adversaires à ces limites

Tendances du groupe sur toute la période, jamais d'un joueur précis.

| ID | Tendance | Chiffres | Ajustement | Src |
|---|---|---|---|---|
| ADV-01 | Ils limpent beaucoup | Bouton 30 %, SB à 3 joueurs 50 %, SB en tête-à-tête 43 % de toutes leurs mains | Pousser les bons spots de 5C, checker le reste | M1 A |
| ADV-02 | Ils paient souvent les relances à 2x | BB contre ma SB : 59 % de calls et 31 % de folds à 3 joueurs, 46 % et 39 % en tête-à-tête | Ne pas ouvrir en comptant sur le fold. Ouvrir des mains qui touchent le flop | M1 A |
| ADV-03 | En BB, ils relancent peu une ouverture de SB | 10 % à 3 joueurs, 15 % en tête-à-tête, tapis compris | Le risque de XPF-07 est faible à ces limites : pas besoin de payer plus large par principe | M1 A |
| ADV-04 | Contre mon ouverture au bouton, ils relancent davantage | SB 12 %, BB 18 % : environ une ouverture sur quatre est relancée | Ouvrir au bouton des mains solides, garder un plan face au tapis | M1 B |
| ADV-05 | Leurs tapis sont larges | Vus à l'abattage : J7o, Q8o, K4o au bouton à 12 BB et plus, 53s et Q6o en SB en tête-à-tête | Aucun changement automatique : seules les mains payées sont visibles | M1 C |
| ADV-06 | Ils couchent souvent face à une mise moyenne | 41 à 80 % du pot : 51 % de folds au flop, 47 % à la turn, 56 % à la river. Une mise de 60 % du pot est rentable dès 37,5 % de folds | Bluffer avec cette taille quand la main n'a pas de valeur à l'abattage | M1 A |
| ADV-07 | Ils paient les petites mises à la turn et à la river | 40 % du pot ou moins : 35 % de folds au flop, 25 % à la turn, 29 % à la river | Petite mise pour la valeur avec une paire moyenne, pas pour bluffer après le flop | M1 A |
| ADV-08 | Un limpeur ne couche presque jamais contre une relance normale, souvent contre un tapis | SB en tête-à-tête : 24 % de folds contre une relance, 60 % contre un tapis | Relancer pour la valeur, pousser pour gagner le pot tout de suite | M1 A |
| ADV-09 | En BB, ils laissent limper | 78 % de checks en tête-à-tête, 77 % à 3 joueurs | Limper beaucoup en SB en tête-à-tête, comme le veut XPR-01 | M1 A |
| ADV-10 | Entre 8 et 15 BB, ils couchent trop face à un tapis | BB en tête-à-tête : 66 % de folds (94 cas), contre 48 % sous 8 BB | Pousser toute la range prévue par la chart sans hésiter à cette profondeur | M1 B |

### 0B.6 Mes trois objectifs du moment

1. Après le flop, avant chaque fold : chercher couleur et quinte, puis dire la cote à voix haute.
2. En SB à 3 joueurs : pousser quand la chart le dit au lieu de relancer à 2x, et coucher les mains dépareillées faibles face à un limp du bouton.
3. En BB : payer plus souvent une relance à 2x, et checker les Rois et Dames moyens face à un limp.

À recalculer après 1 000 nouvelles mains.

### 0B.7 Ce que mes erreurs préflop coûtent vraiment

Mesuré avec les EV GTO de PST2 : combien la main couchée aurait rapporté face à un adversaire parfait.

| Situation | Folds de trop | Perte totale | Perte par erreur |
|---|---|---|---|
| SB en tête-à-tête, premier à parler | 280 | 47,9 BB | 0,17 |
| BB en tête-à-tête contre un tapis | 31 | 13,4 BB | 0,43 |
| SB contre un tapis du bouton | 9 | 9,6 BB | 1,06 (AQo, ATo) |
| BB contre une relance de la SB, 3 joueurs | 24 | 8,6 BB | 0,36 |
| BB contre un tapis de la SB, 3 joueurs | 14 | 7,3 BB | 0,52 |
| BB en tête-à-tête contre une relance | 20 | 4,3 BB | 0,22 |
| SB à 3 joueurs, le bouton se couche | 27 | 4,1 BB | 0,15 |
| Bouton, premier à parler | 21 | 2,9 BB | 0,14 |

- **Depuis novembre, ces folds de trop ne coûtent presque plus rien** : environ 6 BB au total sur toutes les situations mesurées. Les progrès à faire sont après le flop.
- Vers 25 BB, toutes erreurs comprises, mes décisions coûtent 0,012 BB en moyenne au bouton (434 mains) et 0,027 en SB (168 mains).
- Conséquence pour l'IA : ne pas insister sur un écart qui coûte moins de 0,05 BB. Le signaler en une ligne.

### 0B.8 Point du 18 au 25 décembre 2026 (Betclic)

412 mains, 27 Expressos, et un tournoi KO de 67 mains. Petit échantillon : il montre une direction, pas un niveau.

| Mesure | Avant (Winamax) | Betclic | Lecture |
|---|---|---|---|
| Expressos gagnés | 148 sur 402 | 16 sur 27 | En partie de la chance. Corrigé des tapis, le niveau joué correspond à environ 49 % de victoires, avec une marge de 11 points |
| Folds au flop en duel | 59 % | 53 % (28 sur 53) | Mieux |
| Folds à la turn en duel | 54 % | 26 % (6 sur 23) | Nettement mieux, à confirmer |
| Folds à la river en duel | 51 % | 50 % (9 sur 18) | Stable |
| Écarts préflop avec les charts | 30 % en décembre | 25 % (95 sur 376) | 38 des 95 sont une relance au lieu d'un tapis, ou l'inverse |

| Code | Fuite | Constat | Correction | Source |
|---|---|---|---|---|
| MOI-18 | **Je complète encore la SB avec des mains injouables quand le bouton limpe** | 12 calls à coucher sur 36 décisions : 32o, 43o, J2o, J4o, 74o, 96o, Q6o. Confirme MOI-13 | Coucher (XPR-17). Pousser petites paires et As assortis | M2 A |
| MOI-19 | **Je mise la river avec une main moyenne, puis je paie le tapis** | A4s sur J-5-6-4-2 : mise 4,5 BB, relancé à tapis, 9,3 BB payés avec une paire de 4. Il fallait 27 %. Même contre un joueur qui pousse n'importe quelle paire, j'avais 19 % | Une paire moyenne checke la river. Si je mise et qu'on me relance, je couche | M2 B |
| MOI-20 | **En tournoi, je mets tout mon tapis derrière deux tapis avec une main dominée** | QJs, 42 BB, derrière un tapis de 20 BB et un de 30 BB. Il fallait environ 28 à 32 %. J'avais 22 % contre AKo, 77 et KJs | Derrière deux tapis, garder QQ+ et AK. QJs se couche | M2 B |

**Folds à revoir** : 8 folds en duel sur 43 semblaient avoir la cote contre une paire ou un tirage. Deux restent clairs même contre top paire ou mieux :

- QTo sur 7-9-J (tirage quinte par les deux bouts) : il fallait 25 %, j'avais 37 %.
- J4 avec quatre piques sur A-Q-3 : il fallait 12 %, j'avais 26 %.

**À ne pas prendre pour des erreurs** : AKs contre J9s et J8o, et 77 contre AA, perdus à tapis avant le flop.

---

## 1. Les questions à se poser à chaque décision

### 1.1 Préflop

1. Combien de joueurs restent à parler derrière moi ?
2. Quelle est la profondeur effective ?
3. Aurai-je la position après le flop ?
4. Quelle est la range de celui qui a relancé, vu sa position et son profil ?
5. Ma main veut-elle un gros pot, un petit pot, ou faire coucher ?
6. Si je relance et qu'on me fait tapis, qu'est-ce que je fais ? Suis-je en train de gâcher une bonne main ?
7. Pour un 3-bet léger : mes cartes bloquent-elles ce qui continue, et laissent-elles ce qui se couche ? (9K)

### 1.2 Post-flop

1. Combien de joueurs dans le coup ? Qui a l'avantage de range ? De nuts ?
2. Le board est-il sec, dynamique ou bas et connecté ?
3. Si je mise : quelles mains moins bonnes paient ? Quelle équité je fais coucher ?
4. Quel est le SPR, et est-ce que je veux jouer tout le tapis ?
5. Quelles cartes de la turn m'aident, et lesquelles me gênent ?
6. Mon adversaire fait-il l'erreur qui justifie de m'écarter de la base ?
7. À la river : mes cartes bloquent-elles ses calls, ses folds ou ses bluffs ? (9K)

---

## 2. Principes fondamentaux

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| FON-01 | Construire de gros pots avec les bonnes mains, de petits pots avec les moyennes | C'est la source principale de gains | V7 A |
| FON-02 | La force d'une main est relative : position, profondeur et range adverse la font changer | 88 peut être énorme et KK un simple call selon le contexte | V7 A |
| FON-03 | Une erreur préflop se paie sur toutes les rues suivantes | Une range trop large donne trop de mains à coucher à la turn | V1 A |
| FON-04 | Quand aucune option ne semble bonne à la turn, chercher l'erreur plus tôt dans le coup | Le problème vient souvent du préflop | V1 A |
| FON-05 | Ne pas corriger une erreur par une autre (payer à la turn pour justifier un mauvais call préflop) | Le trou s'agrandit | V1 A |
| FON-06 | La position vaut plus que l'initiative ; avoir les deux est idéal | Parler en dernier donne de l'information et une carte gratuite | V4 A |
| FON-07 | L'initiative appartient au dernier relanceur préflop ; un 3-bet la reprend | Le relanceur a la range la plus forte et peut miser plus souvent | V4 V7 A |
| FON-08 | Apprendre la range de base, puis ses mains limites (à retirer ou à ajouter) | On s'adapte par les bords, sans tout réinventer | V1 A |
| FON-09 | Connaître la base théorique pour bien exploiter | Une erreur adverse se mesure par rapport à une référence | V2 V6 A |
| FON-10 | Ne pas équilibrer contre des joueurs qui ne s'adaptent pas | Contre eux, la value seule rapporte plus | V7 A |
| FON-11 | Ne jamais miser « pour information » | L'information obtenue est incomplète et coûte des jetons | V2 A |
| FON-12 | Juger la décision et non le résultat | Un bluff correct peut échouer | V4 V7 A |

---

## 3. Positions

### 3.1 Noms selon la taille de la table

| Joueurs restant à parler après l'ouvreur | 9-max | 8-max | 6-max |
|---|---|---|---|
| 8 | UTG | | |
| 7 | UTG+1 | UTG | |
| 6 | UTG+2 | UTG+1 | |
| 5 | Lojack (LJ) | Lojack (LJ) | UTG = Lojack |
| 4 | Hijack (HJ) | Hijack (HJ) | Hijack (HJ) |
| 3 | Cutoff (CO) | Cutoff (CO) | Cutoff (CO) |
| 2 | Bouton (BTN) | Bouton (BTN) | Bouton (BTN) |
| 1 | Small blind (SB) | Small blind (SB) | Small blind (SB) |
| 0 | Big blind (BB) | Big blind (BB) | Big blind (BB) |

Les colonnes 9-max et 6-max viennent en partie de V4. Le tableau harmonisé et le 8-max sont des compléments (C).

### 3.2 Règles

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| POS-01 | Compter les joueurs derrière soi plutôt que retenir le nom du siège | Le premier de parole à 4 joueurs est en fait un cutoff | V4 A |
| POS-02 | Passer de 9 à 8 puis 6 joueurs retire les premiers sièges. LJ, HJ, CO et BTN gardent à peu près la même range | Le nombre de joueurs derrière est identique | C |
| POS-03 | Plus on est près du bouton, plus on ouvre | Moins de joueurs derrière, position plus probable | V4 A |
| POS-04 | Début de parole : range serrée | Beaucoup de joueurs peuvent payer en position ou 3-bet | V4 A |
| POS-05 | Cutoff : range nettement plus large | Il suffit que le bouton se couche pour avoir la position | V4 A |
| POS-06 | Bouton : range la plus large ; trop serrer est une erreur | Position garantie et vols de blindes | V4 A |
| POS-07 | Small blind : la position la plus difficile | Toujours hors de position après le flop | V4 A |
| POS-08 | Big blind : hors de position, sauf contre la small blind | Compensé par la blinde déjà payée, donc une meilleure cote | V4 A |
| POS-09 | 3-bettor le cutoff depuis le bouton donne position et initiative | Payer donne seulement la position | V4 A |

### 3.3 Repères d'ouverture (en % des mains)

| Position | V4, joueur « ABC » en 6-max | Autres repères |
|---|---|---|
| UTG (6-max) | environ 12,5 % | V4 cite aussi 10-15 %, et jusqu'à 20 % chez certains |
| Hijack | environ 14 % | V4 A |
| Cutoff | environ 31 % | V4 : version large, à réduire si inconfortable |
| Bouton | environ 45 %, minimum 40 % | V1 cite 47 % en exemple, V2 environ 55 % |
| Small blind (tout le monde passe) | proche du cutoff | Dépassé par V8 : on joue environ 85 % des mains en mêlant limp et relance (section 8B) |

V4 date de 2017. Les stratégies récentes ouvrent en général plus large au hijack et au bouton (C). Garder V4 comme plancher de départ. Entre 17 et 25 BB, préférer 5D.4.

---

## 4. Tapis effectif et profondeur

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| EFF-01 | Raisonner avec le plus petit des deux tapis | C'est le maximum qui peut être joué | V1 V7 A |
| EFF-02 | 40 à 70 BB est le cœur du jeu en tournoi. Au-delà et en deçà, on s'adapte | Situation la plus fréquente | V1 A |
| EFF-03 | Quand la profondeur baisse, connecteurs assortis et petites paires perdent de la valeur | Leurs gros jeux ne rapportent plus assez (cotes implicites faibles) | V1 A |
| EFF-04 | Quand la profondeur baisse, les mains à bloqueur (Ax, Kx) gardent leur valeur | Elles réduisent les mains fortes adverses | V1 A |
| EFF-05 | Quand la profondeur baisse, les mains qui font top paire gagnent en valeur (Q9, KTo) | À 25 BB, top paire suffit souvent pour jouer le tapis | V1 A |
| EFF-06 | Moins il y a de tapis, moins il faut une main forte pour tout mettre | Le risque baisse par rapport au pot | V7 A |
| EFF-07 | Très profond, top paire n'est pas une main pour 100 BB | Seules les meilleures mains paient trois grosses mises | V1 V3 A |
| EFF-08 | Plus on est profond, plus on ouvre cher et un peu plus serré | On construit le pot et on limite les cotes implicites adverses | V1 A |

**Même main, trois profondeurs : 99 en small blind contre une ouverture du bouton (V7 A)**

| Tapis effectif | Action | Raison |
|---|---|---|
| 65 BB | Call | Trop forte pour coucher, pas assez pour jouer 65 BB |
| 33-40 BB | 3-bet, prêt à jouer le tapis | La main suffit pour ce montant |
| 20 BB ou moins | Tapis | Pas la place pour une autre ligne ; 88 et 77 peuvent payer |

---

## 5. Ouvrir le pot

### 5.1 Élargir ou resserrer

| Élargir (ID OPN-01) | Resserrer (ID OPN-02) |
|---|---|
| BB faible après le flop | BB bon joueur ou agressif |
| BB ou SB trop serrées | Bouton agressif quand on ouvre du cutoff |
| Image serrée | Image large, ou gros bluff montré récemment |
| Gros tapis à la table | Couvert par plusieurs joueurs |
| KO : on couvre les adversaires | KO : on est couvert |
| | BB courte (hors KO), voir OPN-05 |

Source V1 A. Compter les « plus » et les « moins », puis pondérer : une BB très serrée pèse très lourd en faveur du vol ; un bouton agressif pèse très lourd contre une ouverture au cutoff.

### 5.2 Règles

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| OPN-03 | On élargit de quelques mains, jamais à n'importe quoi | Trop large, on reproduit l'erreur du joueur faible | V1 A |
| OPN-04 | Pour resserrer, retirer d'abord les mains faibles **sans** bloqueur (54s, 65s), garder les Ax et Kx | Elles souffrent le plus face aux tapis | V1 A |
| OPN-05 | BB courte (environ 15 BB ou moins) : ouvrir plus serré | Elle doit défendre très large et réalise bien son équité, donc le vol marche moins | V1 A |
| OPN-06 | Exception à OPN-05 : en KO, si on couvre une BB courte, on peut élargir | La prime compense | V1 A |
| OPN-07 | Contre un joueur faible et profond, jouer un peu plus de mains en position | Il perdra ses jetons contre quelqu'un | V1 A |
| OPN-08 | Contre une BB trop serrée, voler avec les mains juste sous la limite | Elle couche des mains rentables à défendre | V1 A |
| OPN-09 | Table live où tout le monde paie : ouvrir plus serré, éviter A8o et A9o | Ces mains sont injouables à 4 ou 5 joueurs | V7 A |
| OPN-10 | Début de tournoi à petit buy-in : jouer très orienté value et viser les joueurs faibles | Les erreurs y sont énormes | V1 A |

### 5.3 Repères de mains citées

| Spot | Repère | Src |
|---|---|---|
| CO, 50 BB | A7o est une ouverture de justesse, A5o neutre, A6o légèrement perdante sauf contre une BB trop serrée | V1 B |
| CO, 50 BB | T9o ouvre, mais c'est une des premières à retirer si BTN ou BB est agressif | V1 A |
| CO, 50 BB | Bas de range assorti : autour de K3s-K2s et Q4s ; Q3s seulement en élargissant | V1 B |
| CO, 16 BB | 54s, 65s, 76s et 87s sont des folds ; K9o est autour du bas de range | V1 B |
| LJ, 13 BB | JTo se couche ; QJo est proche de zéro | V1 A |
| BTN, 50 BB | K6s est une ouverture évidente ; K6o est dans la partie à retirer si besoin | V1 B |

### 5.4 Tailles d'ouverture

| ID | Situation | Taille | Src |
|---|---|---|---|
| OPN-11 | Tournoi avec ante | 2 à 2,5 BB | V1 V3 V7 A |
| OPN-12 | Cash game 100 BB | souvent 3 à 4 BB | V3 A |

---

## 5B. Jouer un petit tapis (25 BB et moins)

Repères sans ICM fort ni KO. Source principale : V12. En dessous de 25 BB, on joue surtout l'équité brute de sa main ; en profondeur, on joue sa capacité à gagner après le flop.

### 5B.1 La règle des trois tiers (ID SHT-01)

Avant d'ouvrir ou de 3-bet à tapis court, classer sa main :

| Partie de la range | Si on me fait tapis | Action |
|---|---|---|
| Haut | Je paie avec plaisir | Relance normale, pour attirer le tapis |
| Milieu | Je ne sais pas quoi faire | Tapis direct |
| Bas | Je couche sans regret | Relance normale, puis fold |

Si une relance place face à un call indécis, l'erreur était de relancer. (V12 A)

### 5B.2 Quand personne n'a ouvert

| ID | Tapis | Règle | Src |
|---|---|---|---|
| SHT-02 | 8 BB et moins | Tapis ou fold. Au bouton, préférer les cartes hautes (K5o, Q8o) aux petites assorties (65s, 75s), qui sont des folds | V12 A |
| SHT-03 | 9 à 15 BB | Règle des trois tiers | V12 A |
| SHT-04 | 16 à 25 BB | Surtout des relances normales. Les tapis directs disparaissent selon la position (tableau suivant) | V12 A |

| Position | Tapis direct possible jusqu'à |
|---|---|
| Début et milieu de parole, hijack compris | environ 15 BB |
| Cutoff | environ 17 BB |
| Bouton | environ 19-20 BB |
| Small blind | environ 25 BB (30 en théorie, déconseillé si on est meilleur que la table) |

ID SHT-05, V12 A. Plus la range est serrée, moins elle a besoin d'être découpée.

**Exemple au cutoff, 13-14 BB (SHT-06, V12 A) :**

| Relance pour payer | Tapis | Relance pour coucher |
|---|---|---|
| Les meilleures mains | AQo, A9o, A7o, KJo, QJs, 55 et petites paires | K7s, Q8s, K9o, A4o |

AQo fait tapis malgré sa force : elle se joue mal après le flop à cette profondeur.

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| SHT-07 | Ne pas faire tapis avec AA à 12 BB | Sans grosses mains, la range de relance normale devient facile à attaquer | V12 A |
| SHT-08 | Ne pas relancer uniquement ses très bonnes mains | On devient lisible | V12 A |
| SHT-09 | HJ à 17 BB : environ 24 % d'ouvertures, aucun tapis. Garder les broadways dépareillés, retirer 98s, T8s, K5s | L'équité directe compte plus que la jouabilité | V12 A |
| SHT-10 | Au bouton à 20 BB, JTs peut faire tapis en théorie ; contre une table faible, préférer ouvrir | On gagnera plus après le flop | V12 A |
| SHT-11 | Contre une BB trop passive : ouvrir plus de mains faibles, et ne pas ouvrir ses mains moyennes « pour attirer » un tapis | Elle ne fera pas tapis assez souvent | V12 A |

### 5B.3 Face à une ouverture

| ID | Tapis | Règle | Src |
|---|---|---|---|
| SHT-12 | 8 BB et moins, au bouton ou en SB | Une petite partie peut **payer** : JTs, QTs, KJs et autres broadways assortis. Les mains fortes font tapis | V12 A |
| SHT-13 | 8 BB et moins, au cutoff ou avant | Tapis ou fold : trop de joueurs derrière | V12 A |
| SHT-14 | 9 à 15 BB, hors BB | Tapis ou fold | V12 A |
| SHT-15 | 16 à 25 BB, hors blindes | Presque jamais de call : 3-bet, tapis ou fold | V12 A |
| SHT-16 | Taille du 3-bet | Pas plus d'environ 30 % du tapis : 4,5 à 5 BB à 18-20 BB | V12 A |

Pourquoi payer à 8 BB et pas à 14 : à 8 BB, l'ouvreur ne couchera presque jamais, donc un tapis avec JTs perd de l'argent, alors qu'un call garde la main en vie. À 14 BB, il peut coucher, et le tapis redevient meilleur. Avec 22, environ 39 % d'équité quand on est payé suffisent si l'adversaire couche assez souvent.

**BB contre BTN, 18-20 BB (SHT-17, V12 A) :**

| Partie | Mains |
|---|---|
| 3-bet pour payer un tapis | JJ+, AJs+, AKo |
| Tapis | 22 à TT, la plupart des As dépareillés, K7s, K6s, T9s, JTs, QTs |
| 3-bet puis fold | K2o à K5o, Q3o, Q4o |
| Call | KJs, le reste de la défense normale ; on couche environ 20 % |

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| SHT-18 | Un bon tapis fait coucher des mains qui nous dominent : K7s fait coucher K8o et K9o, T9s fait coucher KTo et J9s | C'est là que se fait le gain | V12 A |
| SHT-19 | KJs paie au lieu de faire tapis | Le tapis fait coucher tout ce qu'elle domine | V12 A |
| SHT-20 | HJ contre LJ, 20 BB : JJ+ et AJs+ en 3-bet pour payer, KQs en tapis, KQo, AJo et A9s en 3-bet puis fold | Deux ranges serrées : AJo n'y est plus une main de value | V12 A |
| SHT-21 | Avec un As faible défendu en BB à 19 BB, ne pas coucher sur un flop hauteur As | Le plan est de laisser l'adversaire bluffer | V12 A |
| SHT-22 | Tapis de la SB à 25 BB par un joueur moyen : payer un peu plus serré que la théorie | Il oublie souvent les mains faibles qui devraient y être | V12 A |

Exception : avec une grosse prime KO sur sa tête, on peut payer à 15-20 BB hors de position, car on n'a plus de quoi faire coucher. (V12 A)

---

## 5C. Expresso : tes ranges préflop (River et PST2)

Relevées le 24 décembre 2026 dans ton appli River, à partir de tes charts « Exploit » PST2 du 24 octobre. Source `R1`. **En Expresso (3 joueurs ou tête-à-tête, 20 BB et moins), cette section passe avant les sections 5, 5B, 7, 8 et 8B**, écrites pour les tournois.

### 5C.1 Comment lire

- Les pourcentages donnent la part de toutes les mains de départ.
- « Mixte » : la chart partage la main entre plusieurs actions.
- Quand on répond à un tapis après avoir limpé ou relancé, seules les mains à payer sont listées. Les autres se couchent, ou ne sont pas arrivées là parce qu'elles avaient déjà fait tapis.
- Quand une relance est mixte avec un tapis, les deux sont acceptables.
- Les tailles de relance sont celles de la chart. 5C.3 est une stratégie d'exploitation, 5C.4 et 5C.5 l'équilibre.
- Ces charts supposent une ouverture adverse à 2x. À 2,5 BB en bataille de blindes, voir GTR-06. Au-dessus, payer et relancer plus serré : rien ne couvre ce cas, pourtant fréquent.

### 5C.2 Repères à retenir

| ID | Règle | Chiffres | Src |
|---|---|---|---|
| XPF-01 | En tête-à-tête, la petite blinde joue presque toutes les mains, surtout en limpant | À 18 BB et plus : 66 % de limps, 26 % de relances, 5 % de tapis, 3 % de folds | R1 |
| XPF-02 | Au bouton à 3 joueurs, on ne limpe jamais | À 18-20 BB, 40 % des mains, toutes à 2x. À 8-10 BB, 32 %, presque toutes à tapis | R1 |
| XPF-03 | À 3 joueurs, la petite blinde attaque beaucoup quand le bouton se couche | À 18-20 BB : 50 % de relances et 13 % de tapis. À 8-10 BB : 55 % de tapis | R1 |
| XPF-04 | En tête-à-tête, la grosse blinde punit les limps avec ses As et ses paires | Tapis : 10 % des mains à 18 BB, 34 % à 9-10 BB | R1 |
| XPF-05 | La grosse blinde défend environ deux mains sur trois contre une relance à 2x | 30 à 34 % de folds dans la plupart des cas | R1 |
| XPF-08 | En SB face à un limp du bouton, coucher les mains dépareillées faibles | 36 % de folds à 12 BB et plus, 40 % à 10-12 BB, 56 % à 8-10 BB. Se couchent toujours : Q6o et moins, J6o, T6o, 96o, 86o, 76o et moins | R1 |
| XPF-09 | En SB face à un limp du bouton, pousser tous les As et presque toutes les paires | À 20 BB et plus : AKs-A2s, AKo-A2o, 77-22 à tapis. AA-QQ et KQs-KTs relancent | R1 |
| XPF-10 | En BB face à un ou deux limps, checker 60 à 80 % du temps, sinon surtout tapis | Contre le bouton seul à 12-20 BB : 18 à 19 % de tapis, 3 à 5 % de relances | R1 |
| XPF-06 | Contre un tapis, payer serré à 18 BB, bien plus large à 10 BB | BB en tête-à-tête : 11 % à 18 BB, 30 % à 9-10 BB | R1 |

**Point de vigilance (XPF-07, C).** Tes charts se couchent souvent après une ouverture à 2x. À 18-20 BB : environ 91 % de folds en petite blinde à 3 joueurs, 73 % au bouton, 73 % en tête-à-tête. En petite blinde à 3 joueurs, un adversaire qui fait tapis avec n'importe quoi gagne de l'argent dès que tu couches plus de 85 % du temps. C'est excellent contre des joueurs passifs. Contre une grosse blinde qui fait souvent tapis, il faut payer plus large ou ouvrir moins. **Dans tes parties, cela n'arrive presque pas** (ADV-03) : garde tes charts tant que personne ne te pousse souvent.

### 5C.3 Les ranges contre un joueur récréatif

Les 22 situations, à toutes les profondeurs, reprises des charts « Exploit » exactes de PST2. C'est la version à utiliser par défaut à tes limites.

#### XPR-01. Tête-à-tête, petite blinde, tu parles en premier

**18 BB et plus**

- Tapis (5 %) : AKo-A8o
- Relance 2x (12 %) : AA-88, AKs-A8s, KQs-KTs, QJs, QTs, JTs, KQo-KTo, QJo, QTo, JTo
- Limp (50 %) : toutes les autres mains
- Mixte, relance 2x 50 % ou limp 50 % : 77-22, A7s-A2s, K9s-K2s, Q9s-Q4s, J9s-J7s, T9s-T7s, 98s, 97s, 87s, 76s, A7o-A2o, K9o-K6o, Q9o, Q8o, J9o, J8o, T9o, T8o, 98o
- Mixte, limp 50 % ou fold 50 % : 82o, 72o, 62o, 52o, 42o, 32o

**16 à 18 BB**

- Tapis (5 %) : AKo-A8o
- Relance 2x (12 %) : AA-88, AKs-A8s, KQs-KTs, QJs, QTs, JTs, KQo-KTo, QJo, QTo, JTo
- Limp (56 %) : toutes les autres mains
- Mixte, tapis 50 % ou limp 50 % : A7s-A2s
- Mixte, relance 2x 50 % ou limp 50 % : K9s, K8s, Q9s, Q8s, J9s, J8s, T9s, T8s, 98s, A5o-A2o, K9o, K8o, Q9o, Q8o, J9o, J8o, T9o, T8o, 98o
- Mixte, tapis 34 % ou relance 2x 33 % ou limp 33 % : 77-22, A7o, A6o
- Mixte, limp 50 % ou fold 50 % : 82o, 72o, 62o, 52o, 42o, 32o

**14 à 16 BB**

- Tapis (6 %) : AKo-A7o
- Relance 2x (12 %) : AA-88, AKs-A8s, KQs-KTs, QJs, QTs, JTs, KQo-KTo, QJo, QTo, JTo
- Limp (56 %) : toutes les autres mains
- Mixte, tapis 50 % ou limp 50 % : A7s-A2s, A6o-A2o
- Mixte, relance 2x 50 % ou limp 50 % : K9s, K8s, Q9s, Q8s, J9s, J8s, T9s, T8s, 98s, K9o, K8o, Q9o, Q8o, J9o, J8o, T9o, T8o, 98o
- Mixte, tapis 34 % ou relance 2x 33 % ou limp 33 % : 77-22
- Mixte, limp 50 % ou fold 50 % : 82o, 72o, 62o, 52o, 42o, 32o

**12 à 14 BB**

- Tapis (9 %) : 77-22, AKo-A7o
- Relance 2x (12 %) : AA-88, AKs-A8s, KQs-KTs, QJs, QTs, JTs, KQo-KTo, QJo, QTo, JTo
- Limp (56 %) : toutes les autres mains
- Mixte, tapis 50 % ou limp 50 % : A7s-A2s, A6o-A2o
- Mixte, relance 2x 50 % ou limp 50 % : K9s, K8s, Q9s, Q8s, J9s, J8s, T9s, T8s, 98s, K9o, K8o, Q9o, Q8o, J9o, J8o, T9o, T8o, 98o
- Mixte, limp 50 % ou fold 50 % : 82o, 72o, 62o, 52o, 42o, 32o

**11 à 12 BB**

- Tapis (14 %) : 77-22, AKo-A2o
- Relance 2x (10 %) : AA-88, KQs-KTs, QJs, QTs, JTs, KQo-KTo, QJo, QTo, JTo
- Limp (56 %) : toutes les autres mains
- Mixte, tapis 50 % ou relance 2x 50 % : AKs-A9s
- Mixte, tapis 34 % ou relance 2x 33 % ou limp 33 % : A8s
- Mixte, tapis 50 % ou limp 50 % : A7s-A2s
- Mixte, relance 2x 50 % ou limp 50 % : K9s, K8s, Q9s, Q8s, J9s, J8s, T9s, T8s, 98s, K9o, K8o, Q9o, Q8o, J9o, J8o, T9o, T8o, 98o
- Mixte, limp 50 % ou fold 50 % : 82o, 72o, 62o, 52o, 42o, 32o

**10 à 11 BB**

- Tapis (21 %) : 88-22, AKs-A2s, KQs-KTs, AKo-A2o, KQo-KTo
- Relance 2x (3 %) : AA-99
- Limp (59 %) : toutes les autres mains
- Mixte, relance 2x 50 % ou limp 50 % : QJs, JTs, T9s, 98s, K9o, K8o, QJo-Q8o, JTo-J8o, T9o, T8o, 98o
- Mixte, limp 50 % ou fold 50 % : 82o, 72o, 62o, 52o, 42o, 32o

**9 à 10 BB**

- Tapis (26 %) : 99-22, AKs-A2s, KQs-KTs, AKo-A2o, KQo-K5o
- Limp (68 %) : toutes les autres mains
- Mixte, limp 50 % ou fold 50 % : 82o, 72o, 62o, 52o, 42o, 32o

**8 à 9 BB**

- Tapis (32 %) : 99-22, AKs-A2s, KQs-K8s, QJs-Q9s, JTs, AKo-A2o, KQo-K4o, QJo, QTo, JTo
- Limp (63 %) : toutes les autres mains
- Mixte, limp 50 % ou fold 50 % : 82o, 72o, 62o, 52o, 42o, 32o

**7 à 8 BB**

- Tapis (36 %) : 99-22, AKs-A2s, KQs-K2s, QJs-Q6s, JTs-J8s, AKo-A2o, KQo-K4o, QJo-Q9o, JTo
- Limp (59 %) : toutes les autres mains
- Mixte, limp 50 % ou fold 50 % : 82o, 72o, 62o, 52o, 42o, 32o

**6 à 7 BB**

- Tapis (44 %) : 99-22, AKs-A2s, KQs-K2s, QJs-Q4s, JTs-J7s, T9s, T8s, AKo-A2o, KQo-K3o, QJo-Q6o, JTo-J8o, T9o
- Limp (52 %) : toutes les autres mains
- Fold (5 %) : 72o, 62o, 52o, 42o, 32o

**5 à 6 BB**

- Tapis (63 %) : 99-22, AKs-A2s, KQs-K2s, QJs-Q2s, JTs-J2s, T9s-T4s, 98s-95s, 87s-85s, 76s-74s, 65s, 64s, 54s, 53s, AKo-A2o, KQo-K2o, QJo-Q2o, JTo-J6o, T9o-T7o, 98o, 97o, 87o, 76o
- Limp (32 %) : AA-TT, T3s, T2s, 94s-92s, 84s-82s, 73s, 72s, 63s, 62s, 52s, 43s, 42s, 32s, J5o-J2o, T6o-T2o, 96o-92o, 86o-82o, 75o-73o, 65o-63o, 54o, 53o, 43o
- Fold (5 %) : 72o, 62o, 52o, 42o, 32o

**4 à 5 BB**

- Tapis (73 %) : AA-22, AKs-A2s, KQs-K2s, QJs-Q2s, JTs-J2s, T9s-T2s, 98s-94s, 87s-84s, 76s-74s, 65s, 64s, 54s, 53s, AKo-A2o, KQo-K2o, QJo-Q2o, JTo-J2o, T9o-T6o, 98o-96o, 87o, 86o, 76o
- Fold (27 %) : 93s, 92s, 83s, 82s, 73s, 72s, 63s, 62s, 52s, 43s, 42s, 32s, T5o-T2o, 95o-92o, 85o-82o, 75o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o

**3 à 4 BB**

- Tapis (74 %) : AA-22, AKs-A2s, KQs-K2s, QJs-Q2s, JTs-J2s, T9s-T2s, 98s-93s, 87s-84s, 76s-74s, 65s, 64s, 54s, 53s, AKo-A2o, KQo-K2o, QJo-Q2o, JTo-J2o, T9o-T5o, 98o-96o, 87o, 86o, 76o
- Fold (26 %) : 92s, 83s, 82s, 73s, 72s, 63s, 62s, 52s, 43s, 42s, 32s, T4o-T2o, 95o-92o, 85o-82o, 75o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o

**2 à 3 BB**

- Tapis (80 %) : AA-22, AKs-A2s, KQs-K2s, QJs-Q2s, JTs-J2s, T9s-T2s, 98s-92s, 87s-84s, 76s-74s, 65s, 64s, 54s, 53s, AKo-A2o, KQo-K2o, QJo-Q2o, JTo-J2o, T9o-T2o, 98o-95o, 87o-85o, 76o, 75o
- Fold (20 %) : 83s, 82s, 73s, 72s, 63s, 62s, 52s, 43s, 42s, 32s, 94o-92o, 84o-82o, 74o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o

**1,8 à 2 BB**

- Tapis (92 %) : AA-22, AKs-A2s, KQs-K2s, QJs-Q2s, JTs-J2s, T9s-T2s, 98s-92s, 87s-82s, 76s-72s, 65s-62s, 54s-52s, 43s, AKo-A2o, KQo-K2o, QJo-Q2o, JTo-J2o, T9o-T2o, 98o-92o, 87o-82o, 76o-73o, 65o, 64o, 54o
- Fold (8 %) : 42s, 32s, 72o, 63o, 62o, 53o, 52o, 43o, 42o, 32o

**1,5 à 1,8 BB**

- Tapis (93 %) : AA-22, AKs-A2s, KQs-K2s, QJs-Q2s, JTs-J2s, T9s-T2s, 98s-92s, 87s-82s, 76s-72s, 65s-62s, 54s-52s, 43s, 42s, 32s, AKo-A2o, KQo-K2o, QJo-Q2o, JTo-J2o, T9o-T2o, 98o-92o, 87o-82o, 76o-73o, 65o, 64o, 54o
- Fold (7 %) : 72o, 63o, 62o, 53o, 52o, 43o, 42o, 32o

**1,4 à 1,5 BB**

- Tapis (98 %) : AA-22, AKs-A2s, KQs-K2s, QJs-Q2s, JTs-J2s, T9s-T2s, 98s-92s, 87s-82s, 76s-72s, 65s-62s, 54s-52s, 43s, 42s, 32s, AKo-A2o, KQo-K2o, QJo-Q2o, JTo-J2o, T9o-T2o, 98o-92o, 87o-82o, 76o-72o, 65o-62o, 54o-52o, 43o
- Fold (2 %) : 42o, 32o

**moins de 1,4 BB**

- Tapis (100 %) : AA-22, AKs-A2s, KQs-K2s, QJs-Q2s, JTs-J2s, T9s-T2s, 98s-92s, 87s-82s, 76s-72s, 65s-62s, 54s-52s, 43s, 42s, 32s, AKo-A2o, KQo-K2o, QJo-Q2o, JTo-J2o, T9o-T2o, 98o-92o, 87o-82o, 76o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o

#### XPR-02. Tête-à-tête, petite blinde : tu as limpé, la BB fait tapis

**18 BB et plus**

- Paie (13 %) : AA-44, AKs-A7s, AKo-A8o
- Fold (87 %) : toutes les autres mains

**16 à 18 BB**

- Paie (15 %) : AA-44, AKs-A6s, KQs, AKo-A7o, KQo
- Fold (85 %) : toutes les autres mains

**14 à 16 BB**

- Paie (18 %) : AA-44, AKs-A6s, KQs-K9s, QJs, AKo-A7o, KQo-KTo
- Fold (82 %) : toutes les autres mains

**12 à 14 BB**

- Paie (17 %) : AA-88, AKs-A2s, KQs-K8s, QJs-Q9s, JTs, J9s, T9s, A6o-A2o, KQo-KTo

**11 à 12 BB**

- Paie (15 %) : AA-88, AKs-A2s, KQs-K8s, QJs-Q9s, JTs, J9s, T9s, KQo-K9o, QJo

**10 à 11 BB**

- Paie (9 %) : AA-99, K9s, K8s, QJs-Q9s, JTs, J9s, T9s, K9o, QJo, QTo, JTo

**9 à 10 BB**

- Paie (7 %) : AA-TT, K9s, K8s, QJs-Q9s, JTs, J9s, T9s, QJo, QTo, JTo

**5 à 9 BB**

- Paie (2 %) : AA-TT

#### XPR-03. Tête-à-tête, petite blinde : tu as relancé à 2x, la BB fait tapis

**20 BB et plus**

- Paie (8 %) : AA-33, AKs-A8s, KQs

**18 à 20 BB**

- Paie (8 %) : AA-22, AKs-A8s, KQs, KJs

**16 à 18 BB**

- Paie (9 %) : AA-22, AKs-A7s, KQs, KJs

**14 à 16 BB**

- Paie (10 %) : AA-22, AKs-A6s, KQs-KTs, KQo

**12 à 14 BB**

- Paie (12 %) : AA-22, AKs-A6s, KQs-KTs, QJs, QTs, JTs, KQo, KJo

**10 à 12 BB**

- Paie (11 %) : AA-88, AKs-A2s, KQs-K8s, QJs-Q9s, JTs, KQo, KJo

#### XPR-04. Tête-à-tête, grosse blinde : la SB limpe

**16 BB et plus**

- Tapis (10 %) : TT-44, AKs-A8s, AKo-A8o
- Relance 3x (9 %) : AA-JJ, KQs-KTs, QJs, QTs, JTs, KQo-KTo, QJo, QTo, JTo
- Check (81 %) : toutes les autres mains

**14 à 16 BB**

- Tapis (19 %) : TT-22, AKs-A2s, AKo-A2o
- Relance 3x (9 %) : AA-JJ, KQs-KTs, QJs, QTs, JTs, KQo-KTo, QJo, QTo, JTo
- Check (72 %) : toutes les autres mains

**12 à 14 BB**

- Tapis (21 %) : TT-22, AKs-A2s, AKo-A2o, KQo-KTo
- Relance 3x (6 %) : AA-JJ, KQs-KTs, QJs, QTs, JTs, QJo, QTo, JTo
- Check (72 %) : toutes les autres mains

**10 à 12 BB**

- Tapis (21 %) : TT-22, AKs-A2s, AKo-A2o, KQo-KTo
- Relance 2,5x (4 %) : AA-JJ, KQs-KTs, QJs, QTs, JTs
- Check (66 %) : toutes les autres mains
- Mixte, tapis 50 % ou check 50 % : K9s-K2s, K9o-K6o
- Mixte, tapis 33 % ou relance 2,5x 33 % ou check 34 % : QJo, QTo, JTo

**8 à 10 BB**

- Tapis (30 %) : TT-22, AKs-A2s, K9s-K2s, AKo-A2o, KQo-K6o, QJo, QTo, JTo
- Relance 2,5x (4 %) : AA-JJ, KQs-KTs, QJs, QTs, JTs
- Check (59 %) : toutes les autres mains
- Mixte, tapis 50 % ou check 50 % : Q9s-Q2s, K5o-K2o, Q9o, Q8o

**6 à 8 BB**

- Tapis (44 %) : TT-22, AKs-A2s, KQs-K2s, QJs-Q2s, AKo-A2o, KQo-K2o, QJo-Q2o
- Relance 2,5x (2 %) : AA-JJ
- Check (34 %) : 94s-92s, 85s-82s, 75s-72s, 65s-62s, 54s-52s, 43s, 42s, 32s, J3o, J2o, T5o-T2o, 96o-92o, 86o-82o, 76o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o
- Mixte, tapis 50 % ou check 50 % : JTs-J2s, T9s-T2s, 98s-95s, 87s, 86s, 76s, JTo-J4o, T9o-T6o, 98o, 97o, 87o

**5 à 6 BB**

- Tapis (46 %) : AA-22, AKs-A2s, KQs-K2s, QJs-Q2s, AKo-A2o, KQo-K2o, QJo-Q2o
- Check (34 %) : 94s-92s, 85s-82s, 75s-72s, 65s-62s, 54s-52s, 43s, 42s, 32s, J3o, J2o, T5o-T2o, 96o-92o, 86o-82o, 76o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o
- Mixte, tapis 50 % ou check 50 % : JTs-J2s, T9s-T2s, 98s-95s, 87s, 86s, 76s, JTo-J4o, T9o-T6o, 98o, 97o, 87o

**4 à 5 BB**

- Tapis (66 %) : AA-22, AKs-A2s, KQs-K2s, QJs-Q2s, JTs-J2s, T9s-T2s, 98s-95s, 87s, 86s, 76s, AKo-A2o, KQo-K2o, QJo-Q2o, JTo-J4o, T9o-T6o, 98o, 97o, 87o
- Check (15 %) : 93o, 92o, 84o-82o, 74o-72o, 64o-62o, 54o-52o, 43o, 42o, 32o
- Mixte, tapis 50 % ou check 50 % : 94s-92s, 85s-82s, 75s-72s, 65s-62s, 54s-52s, 43s, 42s, 32s, J3o, J2o, T5o-T2o, 96o-94o, 86o, 85o, 76o, 75o, 65o

**3 à 4 BB**

- Tapis (79 %) : AA-22, AKs-A2s, KQs-K2s, QJs-Q2s, JTs-J2s, T9s-T2s, 98s-92s, 87s-85s, 76s, 75s, 65s, AKo-A2o, KQo-K2o, QJo-Q2o, JTo-J2o, T9o-T2o, 98o-94o, 87o-85o, 76o, 75o
- Mixte, tapis 50 % ou check 50 % : 84s-82s, 74s-72s, 64s-62s, 54s-52s, 43s, 42s, 32s, 93o, 92o, 84o-82o, 74o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o

#### XPR-05. Tête-à-tête, grosse blinde : la SB relance à 2x

**18 BB et plus**

- Tapis (12 %) : JJ-55, AKs-A7s, KQs, AKo-A8o, KQo
- Paie (53 %) : toutes les autres mains
- Fold (33 %) : Q4o-Q2o, J6o-J2o, T6o-T2o, 96o-92o, 86o-82o, 75o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o
- Mixte, tapis 50 % ou relance 2,5x 50 % : AA-QQ

**16 à 18 BB**

- Tapis (12 %) : QQ-55, AKs-A7s, KQs, AKo-A8o, KQo
- Paie (53 %) : toutes les autres mains
- Fold (33 %) : Q4o-Q2o, J6o-J2o, T6o-T2o, 96o-92o, 86o-82o, 75o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o
- Mixte, tapis 50 % ou relance 2,5x 50 % : AA, KK

**14 à 16 BB**

- Tapis (13 %) : AA-55, AKs-A7s, KQs, AKo-A8o, KQo
- Paie (53 %) : toutes les autres mains
- Fold (33 %) : Q4o-Q2o, J6o-J2o, T6o-T2o, 96o-92o, 86o-82o, 75o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o

**12 à 14 BB**

- Tapis (18 %) : AA-44, AKs-A5s, KQs-K9s, AKo-A7o, KQo-KTo
- Paie (49 %) : toutes les autres mains
- Fold (33 %) : Q4o-Q2o, J6o-J2o, T6o-T2o, 96o-92o, 86o-82o, 75o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o

**10 à 12 BB**

- Tapis (27 %) : AA-22, AKs-A2s, KQs-K8s, QJs, AKo-A2o, KQo-K9o, QJo
- Paie (40 %) : K7s-K2s, QTs-Q2s, JTs-J2s, T9s-T2s, 98s-92s, 87s-82s, 76s-72s, 65s-62s, 54s-52s, 43s, 42s, 32s, K8o-K2o, QTo-Q5o, JTo-J7o, T9o-T7o, 98o, 97o, 87o, 76o
- Fold (33 %) : Q4o-Q2o, J6o-J2o, T6o-T2o, 96o-92o, 86o-82o, 75o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o

**8 à 10 BB**

- Tapis (28 %) : AA-22, AKs-A2s, KQs-K8s, QJs, QTs, AKo-A2o, KQo-K9o, QJo, QTo
- Paie (39 %) : K7s-K2s, Q9s-Q2s, JTs-J2s, T9s-T2s, 98s-92s, 87s-82s, 76s-72s, 65s-62s, 54s-52s, 43s, 42s, 32s, K8o-K2o, Q9o-Q5o, JTo-J7o, T9o-T7o, 98o, 97o, 87o, 76o
- Fold (33 %) : Q4o-Q2o, J6o-J2o, T6o-T2o, 96o-92o, 86o-82o, 75o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o

**6 à 8 BB**

- Tapis (31 %) : AA-22, AKs-A2s, KQs-K5s, QJs-Q8s, AKo-A2o, KQo-K7o, QJo, QTo
- Paie (32 %) : K4s-K2s, Q7s-Q2s, JTs-J2s, T9s-T2s, 98s-94s, 87s-84s, 76s-74s, 65s, 64s, 54s-52s, 43s, 42s, 32s, K6o-K2o, Q9o-Q5o, JTo-J7o, T9o-T7o, 98o, 97o, 87o
- Fold (37 %) : 93s, 92s, 83s, 82s, 73s, 72s, 63s, 62s, Q4o-Q2o, J6o-J2o, T6o-T2o, 96o-92o, 86o-82o, 76o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o

**4 à 6 BB**

- Tapis (62 %) : AA-22, AKs-A2s, KQs-K2s, QJs-Q2s, JTs-J2s, T9s-T4s, 98s-96s, 87s, 86s, 76s, AKo-A2o, KQo-K2o, QJo-Q2o, JTo-J5o, T9o-T7o, 98o, 97o
- Fold (38 %) : T3s, T2s, 95s-92s, 85s-82s, 75s-72s, 65s-62s, 54s-52s, 43s, 42s, 32s, J4o-J2o, T6o-T2o, 96o-92o, 87o-82o, 76o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o

#### XPR-06. Tête-à-tête, grosse blinde : la SB fait tapis

**18 BB et plus**

- Paie (11 %) : AA-44, AKs-A9s, AKo-A9o
- Fold (89 %) : toutes les autres mains

**16 à 18 BB**

- Paie (13 %) : AA-44, AKs-A8s, KQs, AKo-A8o
- Fold (87 %) : toutes les autres mains

**14 à 16 BB**

- Paie (13 %) : AA-44, AKs-A5s, KQs, AKo-A8o
- Fold (87 %) : toutes les autres mains

**12 à 14 BB**

- Paie (22 %) : AA-33, AKs-A2s, KQs-KTs, QJs, QTs, JTs, AKo-A5o, KQo-KTo
- Fold (78 %) : toutes les autres mains

**11 à 12 BB**

- Paie (25 %) : AA-22, AKs-A2s, KQs-K9s, QJs, QTs, JTs, AKo-A2o, KQo-KTo
- Fold (75 %) : toutes les autres mains

**10 à 11 BB**

- Paie (26 %) : AA-22, AKs-A2s, KQs-K7s, QJs, QTs, JTs, AKo-A2o, KQo-KTo
- Fold (74 %) : toutes les autres mains

**9 à 10 BB**

- Paie (30 %) : AA-22, AKs-A2s, KQs-K6s, QJs-Q9s, JTs, J9s, T9s, AKo-A2o, KQo-K9o, QJo, QTo
- Fold (70 %) : toutes les autres mains

**8 à 9 BB**

- Paie (32 %) : AA-22, AKs-A2s, KQs-K4s, QJs-Q8s, JTs, J9s, T9s, AKo-A2o, KQo-K8o, QJo, QTo, JTo
- Fold (68 %) : toutes les autres mains

**7 à 8 BB**

- Paie (37 %) : AA-22, AKs-A2s, KQs-K2s, QJs-Q6s, JTs-J8s, T9s, T8s, 98s, AKo-A2o, KQo-K6o, QJo-Q9o, JTo
- Fold (63 %) : toutes les autres mains

**6 à 7 BB**

- Paie (44 %) : AA-22, AKs-A2s, KQs-K2s, QJs-Q5s, JTs-J7s, T9s-T7s, 98s, 97s, 87s, AKo-A2o, KQo-K3o, QJo-Q8o, JTo, J9o, T9o
- Fold (56 %) : toutes les autres mains

**5 à 6 BB**

- Paie (51 %) : toutes les autres mains
- Fold (49 %) : J5s-J2s, T5s-T2s, 96s-92s, 86s-82s, 76s-72s, 65s-62s, 54s-52s, 43s, 42s, 32s, Q4o-Q2o, J7o-J2o, T7o-T2o, 98o-92o, 87o-82o, 76o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o

**4 à 5 BB**

- Paie (67 %) : toutes les autres mains
- Fold (33 %) : T2s, 94s-92s, 84s-82s, 74s-72s, 64s-62s, 53s, 52s, 43s, 42s, 32s, J3o, J2o, T5o-T2o, 96o-92o, 86o-82o, 76o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o

**3 à 4 BB**

- Paie (80 %) : toutes les autres mains
- Fold (20 %) : 83s, 82s, 73s, 72s, 62s, 52s, 42s, 32s, T2o, 94o-92o, 84o-82o, 74o-72o, 64o-62o, 54o-52o, 43o, 42o, 32o

**2,7 à 3 BB**

- Paie (92 %) : toutes les autres mains
- Fold (8 %) : 83o, 82o, 73o, 72o, 63o, 62o, 52o, 42o, 32o

**moins de 2,7 BB**

- Paie (100 %) : toutes les autres mains

#### XPR-07. 3 joueurs, bouton, tu parles en premier

**20 BB et plus**

- Relance 2x (41 %) : AA-22, AKs-A2s, KQs-K2s, QJs-Q3s, JTs-J4s, T9s-T6s, 98s-95s, 87s-85s, 76s, 75s, 65s, 64s, 54s, AKo-A4o, KQo-K9o, QJo-Q9o, JTo, J9o, T9o
- Fold (59 %) : toutes les autres mains

**18 à 20 BB**

- Relance 2x (40 %) : AA-22, AKs-A2s, KQs-K2s, QJs-Q3s, JTs-J5s, T9s-T6s, 98s-95s, 87s-85s, 76s, 75s, 65s, 64s, 54s, AKo-A4o, KQo-K9o, QJo-Q9o, JTo, J9o, T9o
- Fold (60 %) : toutes les autres mains

**16 à 18 BB**

- Tapis (10 %) : 99-33, AKo-A7o
- Relance 2x (24 %) : AA-TT, AKs-A2s, KQs-K4s, QJs-Q6s, JTs-J7s, T9s-T7s, 98s, 97s, 87s, 76s, 65s, A6o-A4o, KQo-K9o, QJo-Q9o, JTo
- Fold (67 %) : toutes les autres mains

**12 à 16 BB**

- Tapis (10 %) : 99-22, AKo-A7o
- Relance 2x (24 %) : AA-TT, AKs-A2s, KQs-K4s, QJs-Q6s, JTs-J7s, T9s-T7s, 98s, 97s, 87s, 76s, 65s, A6o-A4o, KQo-K9o, QJo-Q9o, JTo
- Fold (66 %) : toutes les autres mains

**10 à 12 BB**

- Tapis (20 %) : 99-22, AJs-A2s, AKo-A2o, KQo-KTo
- Relance 2x (12 %) : AA-TT, AKs, AQs, KQs-K5s, QJs-Q8s, JTs-J8s, T9s, T8s, 98s, 87s, K9o, QJo, QTo, JTo
- Fold (68 %) : toutes les autres mains

**8 à 10 BB**

- Tapis (30 %) : 99-22, AKs-A2s, KQs-K5s, QJs-Q8s, JTs-J8s, T9s, T8s, 98s, 87s, AKo-A2o, KQo-K9o, QJo, QTo, JTo
- Relance 2x (2 %) : AA-TT
- Fold (68 %) : toutes les autres mains

**6 à 8 BB**

- Tapis (37 %) : AA-22, AKs-A2s, KQs-K2s, QJs-Q6s, JTs-J7s, T9s-T7s, 98s, 97s, 87s, 86s, 76s, 65s, AKo-A2o, KQo-K8o, QJo, QTo, JTo
- Fold (63 %) : toutes les autres mains

**4 à 6 BB**

- Tapis (37 %) : AA-22, AKs-A2s, KQs-K2s, QJs-Q6s, JTs-J7s, T9s-T7s, 98s, 97s, AKo-A2o, KQo-K7o, QJo-Q9o, JTo
- Fold (59 %) : toutes les autres mains
- Mixte, tapis 50 % ou fold 50 % : Q5s, 87s, 86s, 76s, 65s, K6o, K5o, J9o

#### XPR-08. 3 joueurs, bouton : tu as ouvert à 2x, la BB fait tapis

**20 BB et plus**

- Paie (10 %) : AA-44, AKs-A8s, KQs, AKo-AJo

**18 à 20 BB**

- Paie (11 %) : AA-44, AKs-A8s, KQs, KJs, AKo-ATo

**16 à 18 BB**

- Paie (5 %) : AA-TT, AKs-A8s, KQs, KJs

**14 à 16 BB**

- Paie (7 %) : AA-TT, AKs-A6s, KQs-KTs, QJs, KQo

**12 à 14 BB**

- Paie (8 %) : AA-TT, AKs-A5s, KQs-KTs, QJs, QTs, JTs, KQo

**10 à 12 BB**

- Paie (6 %) : AA-TT, AKs, AQs, KQs-K9s, QJs-Q9s, JTs, J9s, QJo

**8 à 10 BB**

- Paie (2 %) : AA-TT

#### XPR-09. 3 joueurs, petite blinde : le BTN se couche

**18 BB et plus**

- Tapis (13 %) : JJ-22, AKs-A7s, AKo-A7o
- Relance 2x (41 %) : AA-QQ, A6s-A2s, KQs-K2s, QJs-Q3s, JTs-J4s, T9s-T5s, 98s-95s, 87s-85s, 76s-74s, 65s, 64s, 54s, 53s, 43s, A6o-A2o, KQo-K6o, QJo-Q7o, JTo-J7o, T9o-T7o, 98o, 97o, 87o
- Fold (22 %) : Q3o, Q2o, J4o-J2o, T4o-T2o, 94o-92o, 84o-82o, 74o-72o, 63o, 62o, 53o, 52o, 43o, 42o, 32o
- Mixte, relance 2x 50 % ou limp 50 % : Q2s, J3s, J2s, T4s-T2s, 94s-92s, 84s-82s, 73s, 72s, 63s, 62s, 52s, 42s, 32s, K5o-K2o, Q6o, Q5o, J6o, T6o, 96o, 86o, 76o, 65o, 54o
- Mixte, limp 50 % ou fold 50 % : Q4o, J5o, T5o, 95o, 85o, 75o, 64o

**14 à 18 BB**

- Tapis (21 %) : JJ-22, AKs-A2s, AKo-A2o, KQo, KJo
- Relance 2x (34 %) : AA-QQ, KQs-K2s, QJs-Q3s, JTs-J4s, T9s-T5s, 98s-95s, 87s-85s, 76s-74s, 65s, 64s, 54s, 53s, 43s, KTo-K6o, QJo-Q7o, JTo-J7o, T9o-T7o, 98o, 97o, 87o
- Fold (20 %) : J4o-J2o, T4o-T2o, 94o-92o, 84o-82o, 74o-72o, 63o, 62o, 53o, 52o, 43o, 42o, 32o
- Mixte, relance 2x 50 % ou limp 50 % : Q2s, J3s, J2s, T4s-T2s, 94s-92s, 84s-82s, 73s, 72s, 63s, 62s, 52s, 42s, 32s, K5o-K2o, Q6o, Q5o, J6o, T6o, 96o, 86o, 76o, 65o, 54o
- Mixte, limp 50 % ou fold 50 % : Q4o-Q2o, J5o, T5o, 95o, 85o, 75o, 64o

**12 à 14 BB**

- Tapis (38 %) : 99-22, AKs-A2s, K9s-K2s, Q9s-Q3s, J9s-J4s, T9s-T6s, 98s-96s, 87s-85s, 76s, 75s, 65s, 64s, 54s, AKo-A2o, KQo-K6o, QJo, QTo, JTo
- Relance 2x (14 %) : AA-QQ, KQs-KTs, QJs, QTs, JTs, Q9o-Q7o, J9o-J7o, T9o-T7o, 98o, 97o, 87o
- Fold (20 %) : J4o-J2o, T4o-T2o, 94o-92o, 84o-82o, 74o-72o, 63o, 62o, 53o, 52o, 43o, 42o, 32o
- Mixte, relance 2x 50 % ou limp 50 % : Q2s, J3s, J2s, T5s-T2s, 95s-92s, 84s-82s, 74s-72s, 63s, 62s, 53s, 52s, 43s, 42s, 32s, K5o-K2o, Q6o, Q5o, J6o, T6o, 96o, 86o, 76o, 65o, 54o
- Mixte, tapis 50 % ou relance 2x 50 % : JJ, TT
- Mixte, limp 50 % ou fold 50 % : Q4o-Q2o, J5o, T5o, 95o, 85o, 75o, 64o

**10 à 12 BB**

- Tapis (46 %) : 99-22, AKs-A2s, KQs-K2s, QJs-Q2s, JTs-J4s, T9s-T5s, 98s-95s, 87s-85s, 76s, 75s, 65s, AKo-A2o, KQo-K6o, QJo-Q8o, JTo-J8o, T9o, T8o, 98o
- Relance 2x (1 %) : AA-QQ
- Fold (40 %) : T2s, 93s, 92s, 83s, 82s, 73s, 72s, 63s, 62s, 52s, 42s, 32s, Q6o-Q2o, J6o-J2o, T6o-T2o, 96o-92o, 86o-82o, 76o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o
- Mixte, tapis 50 % ou relance 2x 50 % : JJ, TT
- Mixte, tapis 50 % ou limp 50 % : J3s, J2s, T4s, T3s, 94s, 84s, 74s, 64s, 54s, 53s, 43s, K5o-K2o, Q7o, J7o, T7o, 97o, 87o

**8 à 10 BB**

- Tapis (48 %) : 99-22, AKs-A2s, KQs-K2s, QJs-Q2s, JTs-J4s, T9s-T5s, 98s-95s, 87s-85s, 76s, 75s, 65s, AKo-A2o, KQo-K4o, QJo-Q8o, JTo-J8o, T9o, T8o, 98o
- Relance 2x (1 %) : AA-QQ
- Fold (37 %) : T2s, 93s, 92s, 83s, 82s, 73s, 72s, 63s, 62s, 52s, 42s, 32s, Q3o, Q2o, J6o-J2o, T6o-T2o, 96o-92o, 86o-82o, 76o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o
- Mixte, tapis 50 % ou relance 2x 50 % : JJ, TT
- Mixte, tapis 50 % ou limp 50 % : J3s, J2s, T4s, T3s, 94s, 84s, 74s, 64s, 54s, 53s, 43s, K3o, K2o, Q7o-Q4o, J7o, T7o, 97o, 87o

**6 à 8 BB**

- Tapis (69 %) : 99-22, AKs-A2s, KQs-K2s, QJs-Q2s, JTs-J2s, T9s-T3s, 98s-94s, 87s-84s, 76s-74s, 65s, 64s, 54s, 53s, 43s, AKo-A2o, KQo-K2o, QJo-Q2o, JTo-J5o, T9o-T6o, 98o-96o, 87o, 86o, 76o, 65o
- Fold (29 %) : T2s, 93s, 92s, 83s, 82s, 73s, 72s, 63s, 62s, 52s, 42s, 32s, J4o-J2o, T5o-T2o, 95o-92o, 85o-82o, 75o-72o, 64o-62o, 54o-52o, 43o, 42o, 32o
- Mixte, tapis 50 % ou relance 2x 50 % : AA-TT

**4 à 6 BB**

- Tapis (69 %) : 99-22, AKs-A2s, KQs-K2s, QJs-Q2s, JTs-J2s, T9s-T3s, 98s-94s, 87s-84s, 76s-74s, 65s, 64s, 54s, 53s, 43s, AKo-A2o, KQo-K2o, QJo-Q2o, JTo-J5o, T9o-T6o, 98o-96o, 87o, 86o, 76o, 65o
- Fold (18 %) : 82s, 72s, 62s, 52s, 42s, 32s, T4o-T2o, 94o-92o, 84o-82o, 73o, 72o, 63o, 62o, 53o, 52o, 43o, 42o, 32o
- Mixte, tapis 50 % ou relance 2x 50 % : AA-TT
- Mixte, tapis 50 % ou fold 50 % : T2s, 93s, 92s, 83s, 73s, 63s, J4o-J2o, T5o, 95o, 85o, 75o, 74o, 64o, 54o

#### XPR-10. 3 joueurs, petite blinde : le BTN ouvre à 2x

**20 BB et plus**

- Tapis (10 %) : AA-55, AKs-A9s, AKo-ATo
- Paie (11 %) : 44-22, A6s-A2s, KQs-K7s, QJs-Q8s, JTs-J8s, T9s, T8s, 98s, 87s, 76s, 65s, KQo, KJo, QJo
- Fold (78 %) : toutes les autres mains
- Mixte, tapis 50 % ou paie 50 % : A8s, A7s

**18 à 20 BB**

- Tapis (10 %) : AA-55, AKs-A8s, AKo-ATo
- Paie (11 %) : 44-22, A6s-A2s, KQs-K7s, QJs-Q8s, JTs-J8s, T9s, T8s, 98s, 87s, 76s, 65s, KQo, KJo, QJo
- Fold (78 %) : toutes les autres mains
- Mixte, tapis 50 % ou paie 50 % : A7s

**16 à 18 BB**

- Tapis (10 %) : AA-44, AKs-A8s, AKo-ATo
- Paie (9 %) : 33, 22, A6s-A2s, KQs-K7s, QJs-Q9s, JTs, J9s, T9s, 98s, 87s, 76s, 65s, KQo, KJo
- Fold (79 %) : toutes les autres mains
- Mixte, tapis 50 % ou paie 50 % : A7s
- Mixte, paie 50 % ou fold 50 % : QJo

**14 à 16 BB**

- Tapis (13 %) : AA-44, AKs-A8s, KQs, AKo-A9o, KQo
- Paie (5 %) : A6s-A2s, KJs-K9s, QJs-Q9s, JTs, J9s, T9s, 98s
- Fold (82 %) : toutes les autres mains
- Mixte, tapis 50 % ou paie 50 % : A7s
- Mixte, paie 50 % ou fold 50 % : KJo

**12 à 14 BB**

- Tapis (14 %) : AA-44, AKs-A2s, KQs, AKo-A9o, KQo
- Paie (2 %) : KJs-K9s, QJs, QTs, JTs
- Fold (84 %) : toutes les autres mains

**10 à 12 BB**

- Tapis (16 %) : AA-22, AKs-A2s, KQs, KJs, AKo-A8o, KQo
- Paie (2 %) : KTs, K9s, QJs, QTs, JTs
- Fold (82 %) : toutes les autres mains

**8 à 10 BB**

- Tapis (19 %) : AA-22, AKs-A2s, KQs-KTs, QJs, AKo-A7o, KQo, KJo
- Fold (81 %) : toutes les autres mains

**6 à 8 BB**

- Tapis (22 %) : AA-22, AKs-A2s, KQs-K9s, QJs, QTs, JTs, AKo-A5o, KQo-KTo
- Fold (78 %) : toutes les autres mains

**4 à 6 BB**

- Tapis (30 %) : AA-22, AKs-A2s, KQs-K8s, QJs-Q9s, JTs, J9s, T9s, AKo-A2o, KQo-K8o, QJo, QTo
- Fold (70 %) : toutes les autres mains

#### XPR-11. 3 joueurs, petite blinde : le BTN fait tapis

**20 BB et plus**

- Paie (10 %) : AA-44, AKs-A9s, AKo-ATo
- Fold (90 %) : toutes les autres mains

**18 à 20 BB**

- Paie (10 %) : AA-44, AKs-A9s, KQs, AKo-ATo
- Fold (90 %) : toutes les autres mains

**16 à 18 BB**

- Paie (12 %) : AA-44, AKs-A8s, KQs, AKo-A9o
- Fold (88 %) : toutes les autres mains

**14 à 16 BB**

- Paie (13 %) : AA-44, AKs-A8s, KQs, AKo-A8o
- Fold (87 %) : toutes les autres mains

**12 à 14 BB**

- Paie (15 %) : AA-44, AKs-A5s, KQs-KTs, AKo-A8o, KQo
- Fold (85 %) : toutes les autres mains

**10 à 12 BB**

- Paie (16 %) : AA-33, AKs-A5s, KQs-KTs, QJs, QTs, AKo-A8o, KQo
- Fold (84 %) : toutes les autres mains

**8 à 10 BB**

- Paie (24 %) : AA-22, AKs-A2s, KQs-K9s, QJs, QTs, AKo-A2o, KQo, KJo
- Fold (76 %) : toutes les autres mains

**6 à 8 BB**

- Paie (26 %) : AA-22, AKs-A2s, KQs-K9s, QJs, QTs, JTs, AKo-A2o, KQo-KTo, QJo
- Fold (74 %) : toutes les autres mains

**4 à 6 BB**

- Paie (29 %) : AA-22, AKs-A2s, KQs-K7s, QJs-Q9s, JTs, J9s, T9s, AKo-A2o, KQo-K9o, QJo
- Fold (71 %) : toutes les autres mains

#### XPR-12. 3 joueurs, petite blinde : BTN couché, tu as ouvert à 2x, la BB fait tapis

**18 BB et plus**

- Paie (4 %) : AA-QQ, KQs-KTs, QJs, KQo, KJo

**16 à 18 BB**

- Paie (3 %) : AA-QQ, KQs-KTs, QJs

**14 à 16 BB**

- Paie (3 %) : AA-QQ, KQs-KTs, QJs, QTs

**12 à 14 BB**

- Paie (4 %) : AA-TT, KQs-KTs, QJs, QTs, JTs

**10 à 12 BB**

- Paie (2 %) : AA-TT

#### XPR-13. 3 joueurs, grosse blinde : le BTN ouvre à 2x, la SB se couche

**20 BB et plus**

- Tapis (8 %) : JJ-66, AKs-ATs, AKo-ATo
- Relance 3x (1 %) : AA-QQ
- Paie (59 %) : toutes les autres mains
- Fold (30 %) : K3o, K2o, Q4o-Q2o, J6o-J2o, T6o-T2o, 95o-92o, 85o-82o, 74o-72o, 63o, 62o, 53o, 52o, 43o, 42o, 32o
- Mixte, tapis 50 % ou paie 50 % : 55, 44, A9s, A8s, KQs, A9o

**18 à 20 BB**

- Tapis (11 %) : AA-44, AKs-ATs, AKo-A9o
- Paie (58 %) : toutes les autres mains
- Fold (30 %) : K3o, K2o, Q4o-Q2o, J6o-J2o, T6o-T2o, 95o-92o, 85o-82o, 74o-72o, 63o, 62o, 53o, 52o, 43o, 42o, 32o
- Mixte, tapis 50 % ou paie 50 % : A9s, A8s, KQs, A8o

**12 à 18 BB**

- Tapis (14 %) : AA-22, AKs-A8s, KQs, AKo-A8o, KQo
- Paie (56 %) : toutes les autres mains
- Fold (30 %) : K3o, K2o, Q4o-Q2o, J6o-J2o, T6o-T2o, 95o-92o, 85o-82o, 74o-72o, 63o, 62o, 53o, 52o, 43o, 42o, 32o
- Mixte, tapis 50 % ou paie 50 % : A7s

**10 à 12 BB**

- Tapis (17 %) : AA-22, AKs-A2s, KQs, KJs, AKo-A7o, KQo
- Paie (53 %) : toutes les autres mains
- Fold (30 %) : K3o, K2o, Q4o-Q2o, J6o-J2o, T6o-T2o, 95o-92o, 85o-82o, 74o-72o, 63o, 62o, 53o, 52o, 43o, 42o, 32o

**8 à 10 BB**

- Tapis (23 %) : AA-22, AKs-A2s, KQs, KJs, AKo-A2o, KQo, KJo
- Paie (47 %) : toutes les autres mains
- Fold (30 %) : K3o, K2o, Q4o-Q2o, J6o-J2o, T6o-T2o, 95o-92o, 85o-82o, 74o-72o, 63o, 62o, 53o, 52o, 43o, 42o, 32o

**6 à 8 BB**

- Tapis (17 %) : AA-22, AKs-A6s, KQs, KJs, AKo-A7o, KQo, KJo
- Paie (45 %) : K9s-K2s, QTs-Q2s, JTs-J2s, T9s-T2s, 98s-92s, 87s-82s, 76s-72s, 65s-62s, 54s-52s, 43s, 42s, 32s, K9o-K4o, QTo-Q5o, JTo-J7o, T9o-T7o, 98o-96o, 87o, 86o, 76o, 75o, 65o, 64o, 54o
- Fold (30 %) : K3o, K2o, Q4o-Q2o, J6o-J2o, T6o-T2o, 95o-92o, 85o-82o, 74o-72o, 63o, 62o, 53o, 52o, 43o, 42o, 32o
- Mixte, tapis 50 % ou paie 50 % : A5s-A2s, KTs, QJs, A6o-A2o, KTo, QJo

**4 à 6 BB**

- Tapis (19 %) : AA-22, AKs-A2s, KQs-KTs, AKo-A7o, KQo-KTo
- Paie (24 %) : K8s-K2s, Q9s-Q2s, JTs-J2s, T9s-T5s, 98s-95s, 87s-84s, 76s-74s, 65s-63s, 54s, 53s, 43s, 42s, 32s, K8o-K4o, QTo, Q9o, JTo, J9o, T9o, 98o
- Fold (49 %) : toutes les autres mains
- Mixte, tapis 50 % ou paie 50 % : K9s, QJs, QTs, A6o-A2o, K9o, QJo

#### XPR-14. 3 joueurs, grosse blinde : BTN couché, la SB limpe

**20 BB et plus**

- Relance 3x (20 %) : AA-77, AKs-A9s, KQs-K9s, QJs-Q9s, JTs, J9s, T9s, AKo-AJo, KQo-K9o, QJo-Q9o, JTo, J9o, T9o
- Check (75 %) : toutes les autres mains
- Mixte, tapis 50 % ou relance 3x 50 % : 66-22, ATo, A9o
- Mixte, tapis 50 % ou check 50 % : A8o

**18 à 20 BB**

- Relance 3x (20 %) : AA-77, AKs-A9s, KQs-K9s, QJs-Q9s, JTs, J9s, T9s, AKo-AJo, KQo-K9o, QJo-Q9o, JTo, J9o, T9o
- Check (73 %) : toutes les autres mains
- Mixte, tapis 50 % ou relance 3x 50 % : 66-22, ATo, A9o
- Mixte, tapis 50 % ou check 50 % : A8o-A6o

**16 à 18 BB**

- Relance 3x (19 %) : AA-77, AKs-A9s, KQs-K9s, QJs-Q9s, JTs, J9s, T9s, AKo, AQo, KQo-K9o, QJo-Q9o, JTo, J9o, T9o
- Check (72 %) : toutes les autres mains
- Mixte, tapis 50 % ou relance 3x 50 % : 66-22, AJo-A9o
- Mixte, tapis 50 % ou check 50 % : A8o-A5o

**14 à 16 BB**

- Relance 3x (17 %) : AA-77, AKs-ATs, KQs-K9s, QJs-Q9s, JTs, J9s, T9s, KQo-K9o, QJo-Q9o, JTo, J9o, T9o
- Check (68 %) : toutes les autres mains
- Mixte, tapis 50 % ou relance 3x 50 % : 66-22, A9s, AKo-A9o
- Mixte, tapis 50 % ou check 50 % : A8s-A2s, A8o-A2o

**12 à 14 BB**

- Tapis (14 %) : 88-22, AKo-A2o
- Relance 3x (16 %) : AA-99, AKs-ATs, KQs-K9s, QJs-Q9s, JTs, J9s, T9s, KQo-K9o, QJo-Q9o, JTo, J9o, T9o
- Check (68 %) : toutes les autres mains
- Mixte, tapis 50 % ou relance 3x 50 % : A9s
- Mixte, tapis 50 % ou check 50 % : A8s-A2s

**10 à 12 BB**

- Tapis (14 %) : 88-22, AKo-A2o
- Relance 2,5x (5 %) : AA-99, AKs-AJs, KQs, KJs, QJs
- Check (66 %) : toutes les autres mains
- Mixte, tapis 50 % ou relance 2,5x 50 % : ATs, A9s, KTs, K9s, QTs, Q9s, JTs, J9s, T9s, KQo-KTo, QJo
- Mixte, tapis 50 % ou check 50 % : A8s-A2s, K8s, K7s, Q8s, J8s, T8s, 98s
- Mixte, relance 2,5x 50 % ou check 50 % : K9o, QTo, Q9o, JTo, J9o, T9o

**8 à 10 BB**

- Tapis (14 %) : 88-22, AKo-A2o
- Relance 2,5x (3 %) : AA-99
- Check (63 %) : toutes les autres mains
- Mixte, tapis 50 % ou relance 2,5x 50 % : AKs-A9s, KQs-K9s, QJs-Q9s, JTs, J9s, T9s, KQo-K9o, QJo-Q9o, JTo
- Mixte, tapis 50 % ou check 50 % : A8s-A2s, K8s-K2s, Q8s, Q7s, J8s, T8s, 98s, K8o
- Mixte, relance 2,5x 50 % ou check 50 % : J9o, T9o

**6 à 8 BB**

- Tapis (26 %) : 88-22, AKs-A2s, K8s-K2s, AKo-A2o, KQo-K6o
- Relance 2,5x (1 %) : AA-QQ
- Check (56 %) : toutes les autres mains
- Mixte, tapis 50 % ou relance 2,5x 50 % : JJ-99, KQs-K9s, QJs-Q9s, JTs, J9s, T9s
- Mixte, tapis 50 % ou check 50 % : Q8s-Q5s, J8s, T8s, 98s, 97s, 87s, K5o-K2o, QJo-Q8o, JTo, J9o, T9o

**4 à 6 BB**

- Tapis (32 %) : TT-22, AKs-A2s, KQs-K2s, AKo-A2o, KQo-K2o
- Relance 2,5x (1 %) : AA-QQ
- Check (50 %) : toutes les autres mains
- Mixte, tapis 50 % ou check 50 % : QJs-Q5s, JTs-J7s, T9s-T7s, 98s, 97s, 87s, QJo-Q5o, JTo-J7o, T9o
- Mixte, tapis 50 % ou relance 2,5x 50 % : JJ

#### XPR-15. 3 joueurs, grosse blinde : BTN couché, la SB relance

**18 BB et plus**

- Tapis (8 %) : QQ-77, AKs-ATs, AKo-ATo
- Relance (1 %) : AA, KK
- Paie (59 %) : toutes les autres mains
- Fold (29 %) : Q5o-Q2o, J6o-J2o, T6o-T2o, 95o-92o, 85o-82o, 74o-72o, 63o, 62o, 53o, 52o, 43o, 42o, 32o
- Mixte, tapis 50 % ou paie 50 % : 66-44, A9s, A8s, KQs, A9o

**16 à 18 BB**

- Tapis (10 %) : AA-66, AKs-A9s, AKo-A9o
- Paie (55 %) : toutes les autres mains
- Fold (33 %) : Q7o-Q2o, J7o-J2o, T6o-T2o, 96o-92o, 85o-82o, 74o-72o, 64o-62o, 53o, 52o, 43o, 42o, 32o
- Mixte, tapis 50 % ou paie 50 % : 55, 44, A8s, KQs

**14 à 16 BB**

- Tapis (10 %) : AA-66, AKs-A9s, AKo-A9o
- Paie (54 %) : toutes les autres mains
- Fold (33 %) : Q7o-Q2o, J7o-J2o, T6o-T2o, 96o-92o, 85o-82o, 74o-72o, 64o-62o, 53o, 52o, 43o, 42o, 32o
- Mixte, tapis 50 % ou paie 50 % : 55, 44, A8s, KQs, A8o

**12 à 14 BB**

- Tapis (10 %) : AA-66, AKs-A9s, AKo-A9o
- Paie (65 %) : toutes les autres mains
- Fold (22 %) : J6o-J2o, T6o-T2o, 95o-92o, 84o-82o, 73o, 72o, 63o, 62o, 52o, 42o, 32o
- Mixte, tapis 50 % ou paie 50 % : 55, 44, A8s, A7s, KQs, A8o

**10 à 12 BB**

- Tapis (10 %) : AA-66, AKs-A9s, AKo-A9o
- Paie (65 %) : toutes les autres mains
- Fold (22 %) : J6o-J2o, T6o-T2o, 95o-92o, 84o-82o, 73o, 72o, 63o, 62o, 52o, 42o, 32o
- Mixte, tapis 50 % ou paie 50 % : 55, 44, A8s, A7s, KQs, A8o, KQo

**8 à 10 BB**

- Tapis (12 %) : AA-55, AKs-A9s, KQs, AKo-A9o, KQo
- Paie (64 %) : toutes les autres mains
- Fold (22 %) : J6o-J2o, T6o-T2o, 95o-92o, 84o-82o, 73o, 72o, 63o, 62o, 52o, 42o, 32o
- Mixte, tapis 50 % ou paie 50 % : 44, A8s, A7s, KJs, A8o

**6 à 8 BB**

- Tapis (17 %) : AA-22, AKs-A8s, KQs-KTs, AKo-A8o, KQo-KTo
- Paie (60 %) : toutes les autres mains
- Fold (22 %) : J6o-J2o, T6o-T2o, 95o-92o, 84o-82o, 73o, 72o, 63o, 62o, 52o, 42o, 32o
- Mixte, tapis 50 % ou paie 50 % : A7s, A6s, A7o

**4 à 6 BB**

- Tapis (24 %) : AA-22, AKs-A2s, KQs-KTs, AKo-A2o, KQo-KTo
- Paie (54 %) : toutes les autres mains
- Fold (22 %) : J6o-J2o, T6o-T2o, 95o-92o, 84o-82o, 73o, 72o, 63o, 62o, 52o, 42o, 32o

#### XPR-16. 3 joueurs, grosse blinde : BTN couché, la SB fait tapis

**18 BB et plus**

- Paie (12 %) : AA-44, AKs-A7s, AKo-A9o
- Fold (88 %) : toutes les autres mains

**16 à 18 BB**

- Paie (12 %) : AA-44, AKs-A7s, KQs, AKo-A9o
- Fold (88 %) : toutes les autres mains

**14 à 16 BB**

- Paie (13 %) : AA-44, AKs-A5s, KQs, AKo-A8o
- Fold (87 %) : toutes les autres mains

**12 à 14 BB**

- Paie (21 %) : AA-33, AKs-A4s, KQs-K9s, QJs, AKo-A5o, KQo-KTo
- Fold (79 %) : toutes les autres mains

**10 à 12 BB**

- Paie (27 %) : AA-22, AKs-A2s, KQs-K7s, QJs-Q9s, JTs, AKo-A2o, KQo-KTo, QJo
- Fold (73 %) : toutes les autres mains

**8 à 10 BB**

- Paie (33 %) : AA-22, AKs-A2s, KQs-K4s, QJs-Q8s, JTs, J9s, T9s, AKo-A2o, KQo-K7o, QJo, QTo, JTo
- Fold (67 %) : toutes les autres mains

**6 à 8 BB**

- Paie (40 %) : AA-22, AKs-A2s, KQs-K2s, QJs-Q6s, JTs-J8s, T9s, T8s, 98s, AKo-A2o, KQo-K4o, QJo-Q9o, JTo, J9o
- Fold (60 %) : toutes les autres mains

**4 à 6 BB**

- Paie (52 %) : toutes les autres mains
- Fold (34 %) : T2s, 94s-92s, 84s-82s, 74s-72s, 64s-62s, 54s-52s, 43s, 42s, 32s, J3o, J2o, T5o-T2o, 96o-92o, 86o-82o, 76o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o
- Mixte, paie 50 % ou fold 50 % : J4s-J2s, T6s-T3s, 96s, 95s, 86s, 85s, 76s, 75s, 65s, Q4o-Q2o, J6o-J4o, T7o, T6o, 98o, 97o, 87o

#### XPR-17. 3 joueurs, petite blinde : le BTN limpe

**18 BB et plus**

- Tapis (17 %) : 77-22, AKs-A2s, AKo-A2o
- Relance 4x (3 %) : AA-QQ, KQs-KTs, KQo
- Complète (42 %) : K9s-K2s, QJs-Q2s, JTs-J2s, T9s-T2s, 98s-92s, 87s-82s, 76s-72s, 65s-62s, 54s-52s, 43s, 42s, 32s, KJo-K2o, QJo-Q7o, JTo-J7o, T9o-T7o, 98o, 97o, 87o
- Fold (36 %) : Q6o-Q2o, J6o-J2o, T6o-T2o, 96o-92o, 86o-82o, 76o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o
- Mixte, tapis 50 % ou relance 4x 50 % : JJ-88

**16 à 18 BB**

- Tapis (22 %) : TT-22, AKs-A2s, KQs-KTs, AKo-A2o, KQo-KTo
- Complète (40 %) : K9s-K2s, QJs-Q2s, JTs-J2s, T9s-T2s, 98s-92s, 87s-82s, 76s-72s, 65s-62s, 54s-52s, 43s, 42s, 32s, K9o-K2o, QJo-Q7o, JTo-J7o, T9o-T7o, 98o, 97o, 87o
- Fold (36 %) : Q6o-Q2o, J6o-J2o, T6o-T2o, 96o-92o, 86o-82o, 76o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o
- Mixte, tapis 50 % ou relance 4x 50 % : AA-JJ

**12 à 16 BB**

- Tapis (23 %) : TT-22, AKs-A2s, KQs-K9s, QJs, AKo-A2o, KQo-KTo
- Complète (39 %) : K8s-K2s, QTs-Q2s, JTs-J2s, T9s-T2s, 98s-92s, 87s-82s, 76s-72s, 65s-62s, 54s-52s, 43s, 42s, 32s, K9o-K2o, QJo-Q7o, JTo-J7o, T9o-T7o, 98o, 97o, 87o
- Fold (36 %) : Q6o-Q2o, J6o-J2o, T6o-T2o, 96o-92o, 86o-82o, 76o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o
- Mixte, tapis 50 % ou relance 3x 50 % : AA-JJ

**10 à 12 BB**

- Tapis (32 %) : AA-22, AKs-A2s, KQs-K4s, QJs-Q8s, JTs, AKo-A2o, KQo-K8o, QJo-Q9o
- Complète (28 %) : K3s, K2s, Q7s-Q2s, J9s-J2s, T9s-T2s, 98s-95s, 87s-85s, 76s-74s, 65s, 64s, 54s, 53s, 43s, K7o-K2o, Q8o, Q7o, JTo-J7o, T9o-T7o, 98o, 97o, 87o
- Fold (40 %) : 94s-92s, 84s-82s, 73s, 72s, 63s, 62s, 52s, 42s, 32s, Q6o-Q2o, J6o-J2o, T6o-T2o, 96o-92o, 86o-82o, 76o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o

**8 à 10 BB**

- Tapis (32 %) : AA-22, AKs-A2s, KQs-K2s, QJs-Q8s, JTs, AKo-A2o, KQo-K8o, QJo-Q9o
- Complète (11 %) : Q7s-Q2s, J9s-J7s, T9s-T7s, 98s, 97s, 87s, 76s, K7o-K5o, Q8o, JTo, J9o, T9o
- Fold (56 %) : toutes les autres mains

**6 à 8 BB**

- Tapis (42 %) : AA-22, AKs-A2s, KQs-K2s, QJs-Q5s, JTs-J7s, T9s-T7s, 98s, 97s, 87s, AKo-A2o, KQo-K2o, QJo-Q9o, JTo
- Fold (58 %) : toutes les autres mains

**4 à 6 BB**

- Tapis (48 %) : AA-22, AKs-A2s, KQs-K2s, QJs-Q2s, JTs-J6s, T9s-T7s, 98s, 97s, 87s, AKo-A2o, KQo-K2o, QJo-Q7o, JTo-J8o, T9o
- Fold (52 %) : toutes les autres mains

#### XPR-18. 3 joueurs, grosse blinde : le BTN limpe, la SB se couche

**20 BB et plus**

- Tapis (9 %) : 88-22, AKo-A8o
- Relance 4x (9 %) : AA-99, AKs-A5s, KQs-KTs, QJs, KQo-KTo
- Check (82 %) : toutes les autres mains

**18 à 20 BB**

- Tapis (18 %) : 99-22, AKs-A2s, AKo-A2o
- Relance 4x (5 %) : AA-TT, KQs-KTs, QJs, KQo, KJo
- Check (77 %) : toutes les autres mains

**16 à 18 BB**

- Tapis (19 %) : QQ-22, AKs-A2s, AKo-A2o
- Relance 4x (3 %) : AA, KK, KQs, KJs, KQo, KJo
- Check (77 %) : toutes les autres mains

**12 à 16 BB**

- Tapis (19 %) : QQ-22, AKs-A2s, AKo-A2o
- Relance 3x (3 %) : AA, KK, KQs, KJs, KQo, KJo
- Check (77 %) : toutes les autres mains

**10 à 12 BB**

- Tapis (23 %) : QQ-22, AKs-A2s, KQs-KTs, AKo-A2o, KQo-KTo
- Relance 3x (1 %) : AA, KK
- Check (73 %) : toutes les autres mains
- Mixte, tapis 50 % ou check 50 % : K9s, K8s, QJs-Q9s, JTs, J9s, T9s, QJo

**8 à 10 BB**

- Tapis (25 %) : QQ-22, AKs-A2s, KQs-K8s, AKo-A2o, KQo-K8o
- Relance 3x (1 %) : AA, KK
- Check (67 %) : toutes les autres mains
- Mixte, tapis 50 % ou check 50 % : K7s, K6s, QJs-Q8s, JTs, J9s, T9s, QJo-Q9o, JTo

**6 à 8 BB**

- Tapis (35 %) : QQ-22, AKs-A2s, KQs-K2s, QJs, QTs, AKo-A2o, KQo-K2o, QJo, QTo
- Check (54 %) : toutes les autres mains
- Mixte, tapis 50 % ou relance 3x 50 % : AA, KK
- Mixte, tapis 50 % ou check 50 % : Q9s-Q6s, JTs-J7s, T9s, T8s, 98s, Q9o-Q7o, JTo-J8o, T9o

**4 à 6 BB**

- Tapis (38 %) : AA-22, AKs-A2s, KQs-K2s, QJs-Q9s, JTs, AKo-A2o, KQo-K2o, QJo-Q9o
- Check (54 %) : toutes les autres mains
- Mixte, tapis 50 % ou check 50 % : Q8s-Q6s, J9s-J7s, T9s, T8s, 98s, Q8o, Q7o, JTo-J8o, T9o

#### XPR-19. 3 joueurs, grosse blinde : le BTN limpe, la SB complète

**16 BB et plus**

- Tapis (19 %) : JJ-22, AKs-A2s, AKo-A2o
- Relance 4x (3 %) : AA-QQ, KQs, KJs, KQo
- Check (78 %) : toutes les autres mains

**14 à 16 BB**

- Tapis (22 %) : QQ-22, AKs-A2s, KQs-KTs, QJs, AKo-A2o, KQo, KJo
- Relance 3x (1 %) : AA, KK
- Check (73 %) : toutes les autres mains
- Mixte, tapis 50 % ou check 50 % : K9s, QTs, Q9s, JTs, J9s, T9s, KTo, QJo

**12 à 14 BB**

- Tapis (25 %) : QQ-22, AKs-A2s, KQs-K9s, QJs, QTs, JTs, AKo-A2o, KQo-K9o
- Relance 3x (1 %) : AA, KK
- Check (70 %) : toutes les autres mains
- Mixte, tapis 50 % ou check 50 % : K8s, K7s, Q9s, J9s, T9s, K8o, QJo, QTo

**10 à 12 BB**

- Tapis (27 %) : QQ-22, AKs-A2s, KQs-K8s, QJs-Q9s, JTs, AKo-A2o, KQo-K8o
- Check (65 %) : toutes les autres mains
- Mixte, tapis 50 % ou relance 3x 50 % : AA, KK
- Mixte, tapis 50 % ou check 50 % : K7s-K5s, Q8s, J9s, T9s, K7o-K5o, QJo-Q9o

**8 à 10 BB**

- Tapis (33 %) : AA-22, AKs-A2s, KQs-K7s, QJs-Q8s, JTs, J9s, T9s, AKo-A2o, KQo-K7o, QJo-Q9o, JTo
- Check (61 %) : toutes les autres mains
- Mixte, tapis 50 % ou check 50 % : K6s-K2s, K6o-K2o

**6 à 8 BB**

- Tapis (39 %) : AA-22, AKs-A2s, KQs-K2s, QJs-Q8s, JTs, J9s, T9s, AKo-A2o, KQo-K2o, QJo-Q9o, JTo
- Check (60 %) : toutes les autres mains
- Mixte, tapis 50 % ou check 50 % : Q8o

**4 à 6 BB**

- Tapis (41 %) : AA-22, AKs-A2s, KQs-K2s, QJs-Q7s, JTs-J8s, T9s, T8s, 98s, AKo-A2o, KQo-K2o, QJo-Q8o, JTo
- Check (57 %) : toutes les autres mains
- Mixte, tapis 50 % ou check 50 % : J7s, T7s, J9o

#### XPR-20. 3 joueurs, grosse blinde : le BTN ouvre à 2x, la SB paie

**20 BB et plus**

- Tapis (11 %) : QQ-55, AKs-A8s, AKo-A8o
- Paie (57 %) : toutes les autres mains
- Fold (12 %) : J2o, T4o-T2o, 94o-92o, 84o-82o, 73o, 72o, 62o
- Mixte, tapis 50 % ou relance 4x 50 % : AA, KK
- Mixte, tapis 50 % ou paie 50 % : 44-22, A7s-A2s, A7o-A2o
- Mixte, paie 50 % ou fold 50 % : Q3o, Q2o, J5o-J3o, T5o, 95o, 85o, 74o, 63o, 52o, 42o

**16 à 20 BB**

- Tapis (22 %) : AA-22, AKs-A2s, KQs-KTs, AKo-A2o, KQo
- Paie (56 %) : toutes les autres mains
- Fold (12 %) : J2o, T4o-T2o, 94o-92o, 84o-82o, 73o, 72o, 62o
- Mixte, paie 50 % ou fold 50 % : Q2o, J5o-J3o, T5o, 95o, 85o, 74o, 63o, 52o, 42o

**14 à 16 BB**

- Tapis (22 %) : AA-22, AKs-A2s, KQs-KTs, AKo-A2o, KQo
- Paie (54 %) : toutes les autres mains
- Fold (16 %) : Q2o, J3o, J2o, T4o-T2o, 94o-92o, 84o-82o, 73o, 72o, 62o, 52o, 42o, 32o
- Mixte, paie 50 % ou fold 50 % : Q3o, J4o, T5o, 95o, 85o, 74o, 63o, 53o

**12 à 14 BB**

- Tapis (22 %) : AA-22, AKs-A2s, KQs-KTs, AKo-A2o, KQo
- Paie (51 %) : toutes les autres mains
- Fold (20 %) : Q3o, Q2o, J4o-J2o, T5o-T2o, 95o-92o, 84o-82o, 73o, 72o, 62o, 52o, 42o, 32o
- Mixte, paie 50 % ou fold 50 % : Q4o, J6o, J5o, T6o, 96o, 85o, 74o, 63o

**10 à 12 BB**

- Tapis (22 %) : AA-22, AKs-A2s, KQs-KTs, AKo-A2o, KQo
- Paie (43 %) : K9s-K2s, QJs-Q2s, JTs-J2s, T9s-T2s, 98s-92s, 87s-82s, 76s-72s, 65s-62s, 54s-52s, 43s, 42s, 32s, KJo-K3o, QJo-Q8o, JTo-J8o, T9o, T8o, 98o, 97o, 87o, 86o, 76o, 75o, 65o, 64o, 54o
- Fold (28 %) : Q5o-Q2o, J6o-J2o, T6o-T2o, 96o-92o, 85o-82o, 74o-72o, 63o, 62o, 52o, 42o, 32o
- Mixte, paie 50 % ou fold 50 % : K2o, Q7o, Q6o, J7o, T7o, 53o, 43o

**8 à 10 BB**

- Tapis (24 %) : AA-22, AKs-A2s, KQs-KTs, QJs, AKo-A2o, KQo-KTo
- Paie (36 %) : K9s-K2s, QTs-Q2s, JTs-J2s, T9s-T2s, 98s-92s, 87s-82s, 76s-72s, 65s-62s, 54s-52s, 43s, 42s, 32s, K9o-K6o, QJo-Q8o, JTo-J8o, T9o, T8o, 98o, 97o, 87o, 76o, 65o, 54o
- Fold (32 %) : K3o, K2o, Q5o-Q2o, J6o-J2o, T6o-T2o, 96o-92o, 85o-82o, 74o-72o, 63o, 62o, 53o, 52o, 43o, 42o, 32o
- Mixte, paie 50 % ou fold 50 % : K5o, K4o, Q7o, Q6o, J7o, T7o, 86o, 75o, 64o

#### XPR-21. 3 joueurs, bouton : tu as ouvert à 2x, la SB fait tapis

**20 BB et plus**

- Paie (10 %) : AA-44, AKs-A8s, KQs, AKo-AJo

**18 à 20 BB**

- Paie (11 %) : AA-44, AKs-A8s, KQs, KJs, AKo-ATo

**16 à 18 BB**

- Paie (5 %) : AA-TT, AKs-A8s, KQs, KJs

**14 à 16 BB**

- Paie (7 %) : AA-TT, AKs-A6s, KQs-KTs, QJs, KQo

**12 à 14 BB**

- Paie (8 %) : AA-TT, AKs-A5s, KQs-KTs, QJs, QTs, JTs, KQo

**10 à 12 BB**

- Paie (6 %) : AA-TT, AKs, AQs, KQs-K9s, QJs-Q9s, JTs, J9s, QJo

**8 à 10 BB**

- Paie (2 %) : AA-TT

#### XPR-22. 3 joueurs, grosse blinde : le BTN fait tapis, la SB se couche

**20 BB et plus**

- Paie (10 %) : AA-55, AKs-A9s, AKo-ATo
- Fold (90 %) : toutes les autres mains

**18 à 20 BB**

- Paie (10 %) : AA-44, AKs-A8s, AKo-ATo
- Fold (90 %) : toutes les autres mains

**16 à 18 BB**

- Paie (12 %) : AA-44, AKs-A7s, KQs, AKo-A9o
- Fold (88 %) : toutes les autres mains

**14 à 16 BB**

- Paie (13 %) : AA-44, AKs-A7s, KQs, AKo-A8o
- Fold (87 %) : toutes les autres mains

**12 à 14 BB**

- Paie (15 %) : AA-44, AKs-A5s, KQs-KTs, AKo-A8o, KQo
- Fold (85 %) : toutes les autres mains

**10 à 12 BB**

- Paie (18 %) : AA-33, AKs-A4s, KQs-KTs, QJs, QTs, AKo-A6o, KQo
- Fold (82 %) : toutes les autres mains

**8 à 10 BB**

- Paie (24 %) : AA-22, AKs-A2s, KQs-K9s, QJs, QTs, AKo-A2o, KQo, KJo
- Fold (76 %) : toutes les autres mains

**6 à 8 BB**

- Paie (28 %) : AA-22, AKs-A2s, KQs-K6s, QJs-Q8s, JTs, J9s, T9s, AKo-A2o, KQo-KTo, QJo
- Fold (72 %) : toutes les autres mains

**4 à 6 BB**

- Paie (41 %) : AA-22, AKs-A2s, KQs-K2s, QJs-Q7s, JTs-J8s, T9s, T8s, 98s, AKo-A2o, KQo-K2o, QJo-Q9o, JTo
- Fold (59 %) : toutes les autres mains

### 5C.4 Ce qui change contre un bon joueur

Comparaison avec tes charts « GTO ». **À n'utiliser que si l'adversaire est clairement un bon joueur.** Contre un inconnu à petite limite, rester sur 5C.3.

| ID | Règle | Chiffres | Src |
|---|---|---|---|
| XPF-11 | En SB en tête-à-tête à 20 BB et plus, relancer davantage et ne plus pousser | Relances 39 % au lieu de 26 %. AKo relance, AQo-A8o limpent | R1 |
| XPF-12 | En SB en tête-à-tête court, coucher les pires mains | À 8-9 BB, 18 % de folds au lieu de 3 %. À 5-6 BB, 28 % au lieu de 5 % | R1 |
| XPF-13 | En SB à 3 joueurs à 20 BB et plus, moins attaquer | 3 % de tapis au lieu de 13 %, 36 % de folds au lieu de 25 %, 24 % de limps au lieu de 12 % | R1 |
| XPF-14 | Payer un tapis plus large après avoir ouvert en SB | En tête-à-tête à 20 BB : 19 % des mains au lieu de 8 %. À 3 joueurs : 10 % au lieu de 4 % | R1 |
| XPF-15 | En BB contre un limp, relancer les fortes mains au lieu de pousser | Contre la SB à 3 joueurs à 20 BB : 40 % de relances au lieu de 22 % | R1 |
| XPF-16 | En BB contre un tapis en tête-à-tête, payer un peu plus | À 12-14 BB : 28 % au lieu de 22 %. À 8-9 BB : 38 % au lieu de 32 % | R1 |

| Règle | Situation | Profondeur | Contre un joueur récréatif | Contre un bon joueur |
|---|---|---|---|---|
| GTX-01 | Tête-à-tête, petite blinde, tu parles en premier | 20 BB et plus | limp 66 %, relance 26 %, tapis 5 %, fold 3 % | limp 57 %, relance 39 %, fold 5 % |
| GTX-01 | Tête-à-tête, petite blinde, tu parles en premier | 12 à 14 BB | limp 67 %, relance 18 %, tapis 12 %, fold 3 % | limp 75 %, relance 14 %, tapis 7 %, fold 5 % |
| GTX-01 | Tête-à-tête, petite blinde, tu parles en premier | 8 à 9 BB | limp 66 %, tapis 32 %, fold 3 % | limp 48 %, tapis 34 %, fold 18 % |
| GTX-01 | Tête-à-tête, petite blinde, tu parles en premier | 5 à 6 BB | tapis 63 %, limp 32 %, fold 5 % | tapis 62 %, fold 28 %, limp 10 % |
| GTX-02 | Tête-à-tête, petite blinde : tu as limpé, la BB fait tapis | 20 BB et plus | paie 13 % | paie 13 % |
| GTX-02 | Tête-à-tête, petite blinde : tu as limpé, la BB fait tapis | 12 à 14 BB | paie 17 % | paie 20 % |
| GTX-02 | Tête-à-tête, petite blinde : tu as limpé, la BB fait tapis | 8 à 9 BB | paie 2 % | paie 14 % |
| GTX-02 | Tête-à-tête, petite blinde : tu as limpé, la BB fait tapis | 5 à 6 BB | paie 2 % | paie 3 % |
| GTX-03 | Tête-à-tête, petite blinde : tu as relancé à 2x, la BB fait tapis | 20 BB et plus | paie 8 % | paie 19 % |
| GTX-03 | Tête-à-tête, petite blinde : tu as relancé à 2x, la BB fait tapis | 12 à 14 BB | paie 12 % | paie 20 % |
| GTX-04 | Tête-à-tête, grosse blinde : la SB limpe | 20 BB et plus | check 81 %, tapis 10 %, relance 9 % | check 71 %, relance 18 %, tapis 12 % |
| GTX-04 | Tête-à-tête, grosse blinde : la SB limpe | 12 à 14 BB | check 72 %, tapis 21 %, relance 6 % | check 65 %, tapis 19 %, relance 16 % |
| GTX-04 | Tête-à-tête, grosse blinde : la SB limpe | 8 à 9 BB | check 62 %, tapis 34 %, relance 4 % | check 57 %, tapis 29 %, relance 15 % |
| GTX-04 | Tête-à-tête, grosse blinde : la SB limpe | 5 à 6 BB | tapis 56 %, check 44 % | check 54 %, tapis 34 %, relance 12 % |
| GTX-05 | Tête-à-tête, grosse blinde : la SB relance à 2x | 20 BB et plus | paie 53 %, fold 33 %, tapis 13 % | paie 57 %, fold 20 %, tapis 12 %, relance 11 % |
| GTX-05 | Tête-à-tête, grosse blinde : la SB relance à 2x | 12 à 14 BB | paie 49 %, fold 33 %, tapis 18 % | paie 44 %, fold 26 %, tapis 24 %, relance 6 % |
| GTX-06 | Tête-à-tête, grosse blinde : la SB fait tapis | 12 à 14 BB | fold 78 %, paie 22 % | fold 72 %, paie 28 % |
| GTX-06 | Tête-à-tête, grosse blinde : la SB fait tapis | 8 à 9 BB | fold 68 %, paie 32 % | fold 62 %, paie 38 % |
| GTX-06 | Tête-à-tête, grosse blinde : la SB fait tapis | 5 à 6 BB | paie 51 %, fold 49 % | paie 55 %, fold 45 % |
| GTX-07 | 3 joueurs, bouton, tu parles en premier | 20 BB et plus | fold 59 %, relance 41 % | fold 63 %, relance 37 % |
| GTX-07 | 3 joueurs, bouton, tu parles en premier | 12 à 14 BB | fold 66 %, relance 24 %, tapis 10 % | fold 68 %, tapis 16 %, relance 16 % |
| GTX-07 | 3 joueurs, bouton, tu parles en premier | 8 à 10 BB | fold 68 %, tapis 30 %, relance 2 % | fold 66 %, tapis 31 %, relance 3 % |
| GTX-08 | 3 joueurs, bouton : tu as ouvert à 2x, la BB fait tapis | 20 BB et plus | paie 10 % | paie 12 % |
| GTX-08 | 3 joueurs, bouton : tu as ouvert à 2x, la BB fait tapis | 12 à 14 BB | paie 8 % | paie 8 % |
| GTX-09 | 3 joueurs, petite blinde : le BTN se couche | 20 BB et plus | relance 50 %, fold 25 %, tapis 13 %, limp 12 % | relance 38 %, fold 36 %, limp 24 %, tapis 3 % |
| GTX-09 | 3 joueurs, petite blinde : le BTN se couche | 12 à 14 BB | tapis 38 %, fold 24 %, relance 24 %, limp 14 % | fold 39 %, tapis 30 %, relance 20 %, limp 11 % |
| GTX-09 | 3 joueurs, petite blinde : le BTN se couche | 8 à 10 BB | tapis 55 %, fold 37 %, limp 6 %, relance 2 % | tapis 48 %, fold 40 %, relance 12 % |
| GTX-10 | 3 joueurs, petite blinde : le BTN ouvre à 2x | 20 BB et plus | fold 78 %, paie 12 %, tapis 10 % | fold 81 %, tapis 15 %, relance 4 % |
| GTX-10 | 3 joueurs, petite blinde : le BTN ouvre à 2x | 12 à 14 BB | fold 84 %, tapis 14 %, paie 2 % | fold 79 %, tapis 21 % |
| GTX-11 | 3 joueurs, petite blinde : le BTN fait tapis | 12 à 14 BB | fold 85 %, paie 15 % | fold 84 %, paie 16 % |
| GTX-11 | 3 joueurs, petite blinde : le BTN fait tapis | 8 à 10 BB | fold 76 %, paie 24 % | fold 80 %, paie 20 % |
| GTX-12 | 3 joueurs, petite blinde : BTN couché, tu as ouvert à 2x, la BB fait tapis | 20 BB et plus | paie 4 % | paie 10 % |
| GTX-12 | 3 joueurs, petite blinde : BTN couché, tu as ouvert à 2x, la BB fait tapis | 12 à 14 BB | paie 4 % | paie 9 % |
| GTX-13 | 3 joueurs, grosse blinde : le BTN ouvre à 2x, la SB se couche | 20 BB et plus | paie 60 %, fold 30 %, tapis 9 %, relance 1 % | paie 59 %, fold 26 %, tapis 9 %, relance 6 % |
| GTX-13 | 3 joueurs, grosse blinde : le BTN ouvre à 2x, la SB se couche | 12 à 14 BB | paie 56 %, fold 30 %, tapis 14 % | fold 41 %, paie 41 %, tapis 16 %, relance 2 % |
| GTX-14 | 3 joueurs, grosse blinde : BTN couché, la SB limpe | 20 BB et plus | check 76 %, relance 22 %, tapis 2 % | check 58 %, relance 40 %, tapis 2 % |
| GTX-14 | 3 joueurs, grosse blinde : BTN couché, la SB limpe | 12 à 14 BB | check 69 %, relance 16 %, tapis 15 % | check 60 %, relance 24 %, tapis 16 % |
| GTX-14 | 3 joueurs, grosse blinde : BTN couché, la SB limpe | 8 à 10 BB | check 67 %, tapis 23 %, relance 10 % | check 57 %, relance 22 %, tapis 20 % |
| GTX-15 | 3 joueurs, grosse blinde : BTN couché, la SB relance | 20 BB et plus | paie 61 %, fold 29 %, tapis 9 % | paie 58 %, fold 26 %, relance 9 %, tapis 6 % |
| GTX-15 | 3 joueurs, grosse blinde : BTN couché, la SB relance | 12 à 14 BB | paie 67 %, fold 22 %, tapis 11 % | paie 62 %, fold 22 %, tapis 16 % |
| GTX-15 | 3 joueurs, grosse blinde : BTN couché, la SB relance | 8 à 10 BB | paie 65 %, fold 22 %, tapis 13 % | paie 37 %, fold 35 %, tapis 28 % |
| GTX-16 | 3 joueurs, grosse blinde : BTN couché, la SB fait tapis | 20 BB et plus | fold 88 %, paie 12 % | fold 86 %, paie 14 % |
| GTX-16 | 3 joueurs, grosse blinde : BTN couché, la SB fait tapis | 12 à 14 BB | fold 79 %, paie 21 % | fold 71 %, paie 29 % |
| GTX-16 | 3 joueurs, grosse blinde : BTN couché, la SB fait tapis | 8 à 10 BB | fold 67 %, paie 33 % | fold 61 %, paie 39 % |
| GTX-17 | 3 joueurs, bouton : tu as ouvert à 2x, la SB fait tapis | 20 BB et plus | paie 10 % | paie 12 % |
| GTX-17 | 3 joueurs, bouton : tu as ouvert à 2x, la SB fait tapis | 12 à 14 BB | paie 8 % | paie 8 % |
| GTX-18 | 3 joueurs, grosse blinde : le BTN fait tapis, la SB se couche | 12 à 14 BB | fold 85 %, paie 15 % | fold 80 %, paie 20 % |
| GTX-18 | 3 joueurs, grosse blinde : le BTN fait tapis, la SB se couche | 8 à 10 BB | fold 76 %, paie 24 % | fold 73 %, paie 27 % |

### 5C.5 Les mains qui changent contre un bon joueur

« Limp devient fold » : la version récréatif limpe, la version bon joueur couche. Seule l'action principale est comparée. Après un tapis adverse sur ton limp ou ta relance, seules les mains à payer sont données.

#### GTX-01. Tête-à-tête, petite blinde, tu parles en premier (XPR-01)

**20 BB et plus**

- Tapis devient limp : AQo-A8o
- Limp devient fold : 82o, 72o, 62o, 42o, 32o
- Tapis devient relance : AKo

**12 à 14 BB**

- Relance devient limp : KK-88, ATs-A8s, KQs-KTs, QJs, QTs, JTs, KQo-KTo, QJo, QTo, JTo
- Tapis devient limp : 77-55, AKo-A8o
- Limp devient relance : T5s-T2s, 95s-92s
- Limp devient tapis : A6o-A2o
- Limp devient fold : 82o, 72o, 62o, 42o, 32o

**8 à 9 BB**

- Limp devient tapis : K5s-K2s, Q7s-Q4s, J7s-J5s, T7s, T6s, 97s, 96s, 87s-85s, 76s, 75s, 65s, 64s, 54s, K3o, K2o, Q9o, Q8o, J9o, T9o
- Tapis devient limp : 99-55, AKs-A4s, KQs-K8s, QJs-Q9s, JTs, AKo, KQo
- Limp devient fold : J2o, T3o, T2o, 94o-92o, 84o-82o, 74o-72o, 64o-62o, 53o, 52o, 43o, 42o, 32o

**5 à 6 BB**

- Limp devient fold : 83s, 82s, 73s, 72s, 63s, 62s, 42s, 32s, J3o, J2o, T5o-T2o, 95o-92o, 85o-82o, 75o-73o, 65o-63o, 54o, 53o, 43o
- Tapis devient limp : 99, 88

#### GTX-02. Tête-à-tête, petite blinde : tu as limpé, la BB fait tapis (XPR-02)

**20 BB et plus** : payer 88-33, ATs-A5s, KQs-K9s, QJs, QTs, JTs, T9s, AQo-A7o, KQo.

**12 à 14 BB** : payer KK-55, ATs-A2s, KQs-K6s, QJs-Q8s, JTs, J9s, T9s, T8s, 98s, 87s, AKo-A8o, KQo-KTo.

**8 à 9 BB** : payer AA-55, AKs-A4s, KQs-K6s, QJs-Q8s, JTs-J8s, T9s, T8s, 98s, AKo, KQo.

**5 à 6 BB** : payer AA-88.

#### GTX-03. Tête-à-tête, petite blinde : tu as relancé à 2x, la BB fait tapis (XPR-03)

**20 BB et plus** : payer AA-22, AKs-A5s, KQs-K9s, QJs, QTs, JTs, J9s, T9s, AKo-A7o, KQo.

**12 à 14 BB** : payer AA-55, AKs-A6s, KQs, KJs, QJs, JTs, T9s, 98s, AKo-A8o, KQo-KTo, QJo, QTo, JTo.

#### GTX-04. Tête-à-tête, grosse blinde : la SB limpe (XPR-04)

**20 BB et plus**

- Check devient tapis : 33, 22, 87s, 86s, 76s, 75s, 65s, 54s, A7o-A5o
- Tapis devient relance : TT-88, AKs-A8s, AKo
- Relance devient check : QJo, QTo, JTo
- Check devient relance : A7s, A6s

**12 à 14 BB**

- Tapis devient relance : TT-88, AKs-A6s
- Check devient tapis : 87s, 86s, 76s, 75s, 65s, 54s, K3o, K2o
- Tapis devient check : A5s-A2s, KTo
- Relance devient check : QJo, QTo, JTo
- Check devient relance : K9s, T9s

**8 à 9 BB**

- Tapis devient relance : TT-66, AKs-A7s, K9s
- Tapis devient check : K8s-K2s, QJo, QTo, JTo
- Check devient tapis : K5o-K2o, Q4o-Q2o, J3o, J2o
- Check devient relance : Q9s, J9s, T9s

**5 à 6 BB**

- Tapis devient check : 66-22, A6s-A2s, K8s-K2s, Q8s-Q2s, QJo, QTo
- Tapis devient relance : AA-77, AKs-A7s, KQs-K9s, QJs-Q9s
- Check devient tapis : J5o-J2o, T4o-T2o
- Check devient relance : JTs, J9s, T9s

#### GTX-05. Tête-à-tête, grosse blinde : la SB relance à 2x (XPR-05)

**20 BB et plus**

- Fold devient paie : Q4o-Q2o, J6o, J5o, T6o, 96o, 86o, 85o, 75o, 65o, 64o, 54o, 53o, 43o
- Tapis devient relance : AA-88, AKs-A9s, KQs, AKo
- Paie devient tapis : 44-22, 87s, 86s, 76s, 65s, A4o-A2o
- Tapis devient paie : A8s, A7s

**12 à 14 BB**

- Paie devient tapis : 33, 22, A4s-A2s, K6s-K2s, Q6s-Q4s, 87s, 76s, 65s, A6o-A2o
- Tapis devient relance : AA-TT, KQs, KJs
- Fold devient paie : Q4o, T6o, 96o, 86o, 75o, 65o, 54o
- Tapis devient paie : KTs, K9s

#### GTX-06. Tête-à-tête, grosse blinde : la SB fait tapis (XPR-06)

**12 à 14 BB**

- Fold devient paie : 22, K9s, K8s, Q9s, J9s, T9s, T8s, 98s, 97s, 87s, A4o, A3o, QJo

**8 à 9 BB**

- Fold devient paie : K3s, K2s, Q7s, Q6s, J8s, T8s, 98s, K7o-K5o, Q9o

**5 à 6 BB**

- Fold devient paie : J5s, J4s, 96s, 86s, Q4o, J7o, 98o

#### GTX-07. 3 joueurs, bouton, tu parles en premier (XPR-07)

**20 BB et plus**

- Relance devient fold : 22, K2s, Q3s, J5s, J4s, 95s, 64s, A4o

**12 à 14 BB**

- Relance devient tapis : A7s-A2s, K9s, QTs, Q9s, JTs, J9s, T9s, T8s, 98s, A6o, A5o, KQo, KJo, QJo
- Relance devient fold : K4s, Q6s, J7s, T7s, 76s, 65s, Q9o
- Tapis devient relance : 99-77, AKo
- Fold devient relance : A3o

**8 à 10 BB**

- Fold devient tapis : T7s, 97s, 86s, 76s
- Tapis devient relance : K5s, K9o
- Relance devient tapis : JJ, TT

#### GTX-08. 3 joueurs, bouton : tu as ouvert à 2x, la BB fait tapis (XPR-08)

**20 BB et plus** : payer AA-44, AKs-A8s, KQs, KJs, AKo-ATo, KQo.

**12 à 14 BB** : payer AA-77, AKs-A8s, KQs-KTs, QJs, AKo.

#### GTX-09. 3 joueurs, petite blinde : le BTN se couche (XPR-09)

**20 BB et plus**

- Limp devient fold : 83s, 82s, 73s, 72s, 62s, 42s, 32s, K2o, Q5o, Q4o, J6o, J5o, T6o, T5o, 96o, 95o, 85o, 75o, 64o, 54o
- Tapis devient relance : JJ-88, AKs-A7s, AKo, A7o
- Relance devient limp : K6s-K2s, Q4s, Q3s
- Tapis devient limp : 77-44, AQo-ATo

**12 à 14 BB**

- Limp devient fold : 93s, 92s, 83s, 82s, 73s, 72s, 62s, 52s, 42s, 32s, K2o, Q5o-Q2o, J6o, J5o, T6o, T5o, 96o, 95o, 86o, 85o, 76o, 75o, 65o, 64o, 54o
- Tapis devient relance : JJ-88, AKs, A6s, A5s, K9s-K7s, Q9s, J9s, T9s, K8o-K6o
- Tapis devient limp : 77, 66, AQs-ATs, K3s, K2s, Q5s-Q3s, J6s-J4s, T6s, 64s
- Relance devient tapis : T9o, 98o, 87o

**8 à 10 BB**

- Tapis devient relance : JJ-77, KQs, KJs, QJs-Q9s, JTs, J9s, T9s, J8o
- Limp devient relance : J3s, J2s, T4s, T3s, Q7o-Q5o
- Limp devient fold : 94s, 84s, 43s, Q4o, J7o, T7o, 97o
- Limp devient tapis : 74s, 64s, 54s, 53s, K3o, K2o, 87o

#### GTX-10. 3 joueurs, petite blinde : le BTN ouvre à 2x (XPR-10)

**20 BB et plus**

- Paie devient tapis : 44-22, A8s-A3s, KQs-K9s, QJs-Q9s, JTs, J9s, T9s, KQo
- Paie devient fold : K8s, K7s, Q8s, J8s, T8s, 98s, 87s, 76s, 65s, QJo
- Tapis devient relance : AA-JJ, AKs
- Paie devient relance : A2s, KJo
- Fold devient relance : A9o

**12 à 14 BB**

- Fold devient tapis : 33, 22, Q9s, J9s, T9s, A8o, KJo, QJo
- Paie devient tapis : KJs-K9s, QJs, QTs, JTs

#### GTX-11. 3 joueurs, petite blinde : le BTN fait tapis (XPR-11)

**12 à 14 BB**

- Fold devient paie : 33, QJs

**8 à 10 BB**

- Paie devient fold : A6o-A2o
- Fold devient paie : KTo

#### GTX-12. 3 joueurs, petite blinde : BTN couché, tu as ouvert à 2x, la BB fait tapis (XPR-12)

**20 BB et plus** : payer AA-66, AKs-A6s, KQs-K9s, QJs, QTs, JTs, AKo.

**12 à 14 BB** : payer AA-66, AKs-AJs, KQs-K7s, QJs-Q9s, JTs, J9s, T9s.

#### GTX-13. 3 joueurs, grosse blinde : le BTN ouvre à 2x, la SB se couche (XPR-13)

**20 BB et plus**

- Paie devient tapis : 55-22, K8s-K6s, 98s
- Fold devient paie : K3o, K2o, Q4o, 53o, 43o
- Tapis devient relance : JJ, AKs-AJs
- Tapis devient paie : ATs
- Paie devient fold : 96o

**12 à 14 BB**

- Paie devient fold : K6o-K4o, Q7o-Q5o, J7o, T7o, 97o, 96o, 86o, 75o, 64o
- Paie devient tapis : JTs, T9s, 98s, A2o
- Tapis devient relance : KK, QQ, AKs
- Tapis devient paie : AA, KQs

#### GTX-14. 3 joueurs, grosse blinde : BTN couché, la SB limpe (XPR-14)

**20 BB et plus**

- Relance devient check : K9s, QTs, Q9s, J9s
- Tapis devient relance : 66-44, ATo
- Check devient relance : A8s, 98s
- Check devient tapis : 76s
- Tapis devient check : 22

**12 à 14 BB**

- Relance devient check : J9s, T9s, QJo-Q9o, JTo, J9o, T9o
- Tapis devient relance : 88-66, A9s, AKo, AQo
- Check devient tapis : A3s, A2s, K3o, K2o, Q2o
- Check devient relance : A8s, A7s
- Relance devient tapis : K9o

**8 à 10 BB**

- Tapis devient relance : 88-55, AKs-A9s, KQs-K9s, QJs-Q9s, JTs, J9s, T9s, AKo-AJo, KQo, KJo
- Check devient tapis : K8o-K2o, Q5o-Q2o
- Tapis devient check : KTo, QJo-Q9o, JTo
- Check devient relance : A8s

#### GTX-15. 3 joueurs, grosse blinde : BTN couché, la SB relance (XPR-15)

**20 BB et plus**

- Tapis devient relance : QQ-99, AKs, AQs, AKo
- Fold devient paie : Q5o, Q4o, 53o
- Tapis devient paie : AJs, ATs
- Paie devient tapis : A3o, A2o
- Paie devient fold : 75o

**12 à 14 BB**

- Paie devient tapis : 33, 22, A8s, A8o-A2o, K4o-K2o
- Tapis devient paie : AA-66
- Fold devient paie : J6o, J5o, T6o
- Paie devient fold : 85o, 74o, 64o

**8 à 10 BB**

- Paie devient tapis : 33, 22, A8s-A2s, KTs-K8s, K2s, A8o-A2o, KJo-K2o, Q9o, JTo
- Paie devient fold : 83s, 82s, 73s, 72s, 62s, 97o, 96o, 87o-85o, 76o-74o, 65o, 64o, 54o, 53o, 43o
- Tapis devient paie : AA-55, KQs

#### GTX-16. 3 joueurs, grosse blinde : BTN couché, la SB fait tapis (XPR-16)

**20 BB et plus**

- Fold devient paie : 33, KQs-KTs, QJs, JTs

**12 à 14 BB**

- Fold devient paie : 22, A3s, A2s, K8s, K7s, QTs, Q9s, JTs, J9s, T9s, A4o-A2o, K9o, QJo

**8 à 10 BB**

- Fold devient paie : K3s, K2s, Q7s, Q6s, J8s, T8s, K6o, K5o, Q9o, J9o

#### GTX-17. 3 joueurs, bouton : tu as ouvert à 2x, la SB fait tapis (XPR-21)

**20 BB et plus** : payer AA-44, AKs-A8s, KQs, KJs, AKo-ATo, KQo.

**12 à 14 BB** : payer AA-77, AKs-A8s, KQs-KTs, QJs, AKo.

#### GTX-18. 3 joueurs, grosse blinde : le BTN fait tapis, la SB se couche (XPR-22)

**12 à 14 BB**

- Fold devient paie : 33, 22, A4s, A3s, QJs, QTs, JTs, A7o, A6o, KJo

**8 à 10 BB**

- Fold devient paie : K8s, Q9s, JTs, KTo, QJo

#### GTX-19. Tête-à-tête, petite blinde : tu as limpé, la BB relance sans faire tapis

Situation sans version « récréatif » dans PST2. Les mains absentes ne limpent pas en théorie.

**20 BB et plus**

- Tapis : AQo-A7o
- Paie : 88-22, ATs-A2s, KQs-K2s, QJs-Q2s, JTs-J2s, T9s-T2s, 98s-92s, 87s-82s, 76s-72s, 65s-62s, 54s-52s, 43s, 42s, 32s, A6o-A2o, KQo-K4o, QJo-Q7o, JTo-J8o, T9o, T8o, 98o, 97o, 87o
- Fold : K3o, K2o, Q6o-Q2o, J7o-J2o, T7o-T2o, 96o-92o, 86o-83o, 76o-73o, 65o-63o, 54o-52o, 43o

**14 à 16 BB**

- Tapis : AKo-A7o
- Paie : QQ-44, A7s-A2s, KQs-K2s, QJs-Q2s, JTs-J2s, T9s-T6s, 98s-96s, 87s, 86s, 76s, 65s-63s, 54s-52s, 43s, 42s, A3o, A2o, KQo-K4o, QJo-Q7o, JTo-J8o, T9o, T8o, 98o
- Fold : 62s, 32s, K3o, K2o, Q6o-Q2o, J7o-J2o, T7o-T2o, 97o-92o, 87o-83o, 76o-73o, 65o-63o, 54o-52o, 43o

**10 à 12 BB**

- Tapis : 55, AKs-A2s, AKo-AJo, KQo-KTo
- Paie : AA-66, KQs-K6s, K3s, K2s, QJs-Q7s, Q4s-Q2s, JTs-J2s, T9s-T2s, 98s, 95s, 87s, 85s, 74s, 64s, 63s, 53s, 52s, 43s, 42s, K5o-K2o, QJo-Q5o, JTo-J8o, T9o, T8o, 98o, 87o, 76o
- Fold : 94s-92s, 84s-82s, 73s, 72s, 62s, 32s, Q4o-Q2o, J7o-J2o, T7o-T2o, 97o-93o, 86o-84o, 75o, 74o, 65o-63o, 54o, 53o

**8 à 10 BB**

- Tapis : 88-55, AKs-A4s, KQs-K8s, AKo, KQo
- Paie : AA-99, K7s, K6s, QJs-Q8s, Q3s, Q2s, JTs-J8s, J4s-J2s, T9s, T8s, T5s-T2s, 98s, 95s, 74s, 63s, 53s, 52s, 43s, Q7o-Q5o, J8o, T8o, 98o, 87o, 76o
- Fold : 94s-92s, 84s-82s, 73s, 72s, 62s, 42s, 32s, Q4o-Q2o, J7o-J3o, T7o-T4o, 97o-95o, 86o, 85o, 75o, 65o, 54o

### 5C.6 Solutions GTO complètes (source G1)

Tirées des solutions de PST2. Elles couvrent des situations absentes de 5C.3 : une relance **sans tapis** après ton limp ou ton ouverture, et une ouverture à 2,5 BB en bataille de blindes.

**Comment s'en servir**

- Stratégie d'équilibre, pour des tapis égaux. Valable environ de 21 à 25 BB à 3 joueurs, et de 11 à 14 BB en tête-à-tête.
- Contre un joueur récréatif, 5C.3 reste prioritaire quand la situation y existe. Contre un joueur qui relance rarement, payer plus serré que ces ranges.
- Une main listée seule prend cette action au moins 80 % du temps. « Parfois » : les deux actions se valent presque toujours.
- Les mains absentes n'arrivent pas dans la situation.
- **Limite :** dans cette solution, le bouton ne limpe jamais. Les réponses à un limp du bouton n'y sont donc pas fiables et ne sont pas reprises. Garder XPR-17 à 19.

| ID | Règle | Chiffres | Src |
|---|---|---|---|
| XPF-17 | À 25 BB, la SB à 3 joueurs mélange limp et relance à 2,5 BB, presque sans tapis | 35 % de limps, 32 % de relances, 30 % de folds, 3 % de tapis | G1 |
| XPF-18 | Limper en SB n'est pas abandonner : on continue six fois sur dix face à une relance | Face à 3 BB : 47 % de calls, 14 % de tapis, 40 % de folds | G1 |
| XPF-19 | Au bouton, face à une sur-relance de la BB à 6 BB, payer la moitié du temps | 49 % de calls, 11 % de tapis, 39 % de folds. Contre la SB : 31 %, 20 % et 49 % | G1 |
| XPF-20 | En BB à 25 BB, défendre très large contre une petite ouverture | Contre 2 BB du bouton : 20 % de folds. Contre 2,5 BB de la SB : 21 % | G1 |
| XPF-21 | En SB contre une ouverture du bouton à 25 BB, presque jamais de simple call | 80 % de folds, 13 % de tapis, 5 % de relances à 6 BB, 2 % de calls | G1 |
| XPF-22 | Contre une ouverture et une relance déjà faites, ne garder que le haut | BB : 91 % de folds, contre 6 BB comme contre un tapis | G1 |

##### À 3 joueurs, 25 BB chacun

#### GTR-01. BTN, tu parles en premier

Fréquences : fold 61 %, relance à 2 BB 39 %.

- Relance à 2 BB : AA-22, AKs-A2s, KQs-K3s, QJs-Q4s, JTs-J6s, T9s-T6s, 98s-96s, 87s-85s, 76s, 75s, 65s, 54s, AKo-A5o, KQo-K9o, QJo-Q9o, JTo, T9o
- Fold : Q3s, Q2s, J4s-J2s, T5s-T2s, 95s-92s, 84s-82s, 74s-72s, 63s, 62s, 53s, 52s, 43s, 42s, 32s, A3o, A2o, K7o-K2o, Q8o-Q2o, J8o-J2o, T8o-T2o, 98o-92o, 87o-82o, 76o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o
- Fold, parfois relance à 2 BB : K2s, A4o, K8o
- Relance à 2 BB, parfois fold : J5s, 64s, J9o

#### GTR-02. SB, le BTN se couche

Fréquences : limp 35 %, relance à 2,5 BB 32 %, fold 30 %, tapis 3 %.

- Relance à 2,5 BB : AA-99, AKs-A6s, A3s, KQs-K9s, QJs-Q9s, JTs, J9s, T9s, 98s, KQo
- Limp : K3s, K2s, Q3s, Q2s, 94s-92s, 83s, 73s, K5o-K2o, Q6o, Q5o, J7o, 86o
- Fold : 82s, 72s, 62s, 32s, Q3o, Q2o, J5o-J2o, T5o-T2o, 95o-92o, 85o-82o, 74o-72o, 64o-62o, 53o, 52o, 43o, 42o, 32o
- Relance à 2,5 BB, parfois limp : 88, 77, A5s, A4s, A2s, K8s, Q8s, J8s, J7s, T8s, T6s-T3s, 95s, 87s, 86s, 76s, 65s, 63s, 54s, 52s, AKo, A8o-A5o, KJo-K7o, QJo-Q8o, JTo, J8o, T8o, 98o
- Limp, parfois relance à 2,5 BB : 66-44, K7s-K4s, Q7s-Q4s, J6s-J2s, T7s, T2s, 97s, 96s, 85s, 84s, 75s, 74s, 64s, 53s, 43s, 42s, A4o-A2o, Q7o, J9o, T9o, T7o, 97o, 76o, 65o
- Fold, parfois limp : Q4o, J6o, T6o, 75o, 54o
- Limp, parfois tapis : 22, AQo-ATo
- Tapis, parfois limp : 33, A9o, 87o
- Relance à 2,5 BB, parfois tapis : K6o
- Limp, parfois fold : 96o

#### GTR-03. BB, la SB limpe

Fréquences : check 64 %, relance à 3 BB 36 %, tapis 1 %.

- Relance à 3 BB : AA-44, AKs-A8s, KQs-KTs, JTs, 62s, AKo-ATo
- Check : A6s-A2s, K9s-K2s, QTs-Q5s, Q2s, J9s-J2s, T8s-T2s, 98s-96s, 92s, 86s, 43s, 32s, A6o, A4o-A2o, K7o-K5o, Q7o, Q6o, T9o, 98o, 83o, 75o, 72o, 65o, 64o, 62o, 54o-52o, 42o
- Check, parfois relance à 3 BB : A7s, Q4s, Q3s, 95s-93s, 87s, 85s-82s, 54s, 53s, 42s, A7o, A5o, KJo, KTo, K8o, K4o-K2o, QTo-Q8o, Q5o-Q2o, JTo-J6o, J4o-J2o, T8o, T6o-T2o, 97o-92o, 87o-84o, 82o, 76o, 74o, 73o, 63o, 43o, 32o
- Relance à 3 BB, parfois check : QJs, T9s, 76s-72s, 65s-63s, 52s, A9o, A8o, KQo, K9o, QJo, J5o, T7o
- Check, parfois tapis : 33, 22

#### GTR-04. SB, tu as limpé, la BB relance à 3 BB

Fréquences : paie 47 %, fold 40 %, tapis 14 %.

- Tapis : 99-22, AKo-A9o
- Paie : A6s-A2s, KJs, K9s, K8s, K6s-K2s, QJs-Q2s, JTs-J2s, T9s-T3s, 98s-95s, 87s-85s, 76s-74s, 65s-63s, 54s-52s, 43s, A4o-A2o, KQo, K9o-K6o, QJo-Q8o, JTo-J8o, T9o, T8o, 98o, 87o
- Fold : T2s, 94s-92s, 83s, 82s, 73s, 42s, K5o-K2o, Q7o-Q4o, J7o-J5o, T7o, T6o, 97o, 96o, 86o, 75o, 65o, 54o
- Tapis, parfois paie : K7s, A8o, A7o, KJo
- Paie, parfois tapis : A6o, A5o, KTo
- Fold, parfois paie : 84s, 76o

#### GTR-05. SB, tu as limpé, la BB fait tapis

Fréquences : fold 85 %, paie 15 %.

- Paie : 99-33, A6s-A4s, KJs, QJs, QTs, JTs, T9s, T8s, AKo-A9o, KQo, JTo
- Fold : 22, A3s, A2s, K9s, K7s-K2s, Q9s-Q2s, J7s-J2s, T6s-T2s, 97s-92s, 87s-82s, 76s-73s, 65s-63s, 54s-52s, 43s, 42s, A7o-A2o, KTo-K2o, Q9o-Q4o, J9o-J5o, T9o-T6o, 98o-96o, 87o, 86o, 76o, 75o, 65o, 54o
- Fold, parfois paie : K8s, J9s, J8s, T7s, A8o, QTo
- Paie, parfois fold : 98s, KJo, QJo

#### GTR-06. BB, la SB ouvre à 2,5 BB

Fréquences : paie 66 %, fold 21 %, relance à 6,25 BB 9 %, tapis 4 %.

- Relance à 6,25 BB : AA-TT, AKs, AQs, AKo
- Paie : 22, ATs-A2s, KQs-K2s, QJs-Q2s, JTs-J2s, T9s-T2s, 98s-92s, 87s-82s, 76s-72s, 65s-62s, 54s-52s, 43s, 42s, 32s, A9o-A5o, KQo-K6o, K4o-K2o, QJo-Q7o, Q5o, Q4o, JTo-J7o, T9o-T7o, 98o, 97o, 87o, 86o, 76o, 75o, 65o, 64o, 54o, 53o, 43o
- Fold : J3o, T5o-T2o, 95o-92o, 85o-82o, 74o-72o, 63o, 62o, 52o, 42o, 32o
- Paie, parfois tapis : 77, 66, 44, 33, ATo, A4o, A3o, Q6o
- Paie, parfois relance à 6,25 BB : 99, 88, K5o, T6o, 96o
- Paie, parfois fold : Q3o, Q2o, J6o, J5o
- Tapis, parfois paie : 55, AJo, A2o
- Fold, parfois paie : J4o, J2o
- Tapis, parfois relance à 6,25 BB : AQo
- Relance à 6,25 BB, parfois paie : AJs

#### GTR-07. SB, tu as ouvert à 2,5 BB, la BB relance à 6,25 BB

Fréquences : paie 49 %, fold 36 %, tapis 15 %.

- Tapis : QQ-TT, 44, AKs, AQs, AKo, AQo
- Paie : AA, 66, ATs-A6s, KQs, KJs, K9s-K2s, Q9s-Q6s, JTs-J7s, T9s-T7s, 98s-96s, 87s, 86s, 76s, 75s, 65s, 64s, 54s, 53s, 43s, A9o, A8o, A4o, KQo-KTo, QJo, QTo, JTo
- Fold : Q4s-Q2s, J6s-J2s, T6s-T2s, 95s-93s, 85s, 84s, 74s, 73s, 63s, 52s, 42s, A6o, A2o, K8o-K5o, Q9o-Q6o, J9o-J7o, T9o-T7o, 98o, 97o, 87o, 86o, 76o, 65o
- Paie, parfois tapis : KK, 99-77, 55, A5s, KTs, QJs, QTs, A5o
- Fold, parfois paie : A3o, K9o
- Tapis, parfois paie : AJs, A4s-A2s
- Paie, parfois fold : Q5s, A7o

#### GTR-08. SB, tu as ouvert à 2,5 BB, la BB fait tapis

Fréquences : fold 74 %, paie 26 %.

- Paie : AA-44, AKs-A7s, KQs-KTs, 98s, AKo, AQo, A9o
- Fold : A5s-A2s, K9s-K2s, QJs-Q2s, JTs-J2s, T8s-T2s, 97s-93s, 87s-84s, 76s-73s, 65s-63s, 54s-52s, 43s, 42s, A8o-A2o, KQo-K5o, QJo-Q6o, JTo-J7o, T9o-T7o, 98o, 97o, 87o, 86o, 76o, 65o
- Fold, parfois paie : A6s, T9s

#### GTR-09. BB, tu as sur-relancé à 6,25 BB, la SB fait tapis

Fréquences : paie 52 %, fold 48 %.

- Paie : AA-55, AKs-ATs, AKo-AJo
- Fold : T4s-T2s, 94s-92s, A9o, A7o-A2o, K7o-K2o, Q9o-Q2o, J9o-J7o, J5o-J2o, T9o-T6o, 98o-96o, 87o-85o, 75o, 64o, 54o, 53o, 43o

#### GTR-10. SB, le BTN ouvre à 2 BB

Fréquences : fold 80 %, tapis 13 %, relance à 6 BB 5 %, paie 2 %.

- Tapis : TT-44, AQs, AJs, A9s, A5s, KJs, QJs-Q9s, JTs, J9s, T9s, AKo-ATo, KQo
- Relance à 6 BB : KK, QQ, ATs
- Fold : K8s-K2s, Q7s-Q2s, J8s-J2s, T8s-T2s, 97s-92s, 87s-82s, 76s-72s, 65s-62s, 54s-52s, 43s, 42s, 32s, A8o-A2o, KTo-K2o, QTo-Q2o, JTo-J2o, T9o-T2o, 98o-92o, 87o-82o, 76o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o
- Tapis, parfois relance à 6 BB : 33, AKs, A8s, A7s, A4s, KQs, 98s
- Paie, parfois relance à 6 BB : A9o, KJo
- Relance à 6 BB, parfois paie : AA, A6s, A3s, A2s
- Fold, parfois paie : QJo
- Relance à 6 BB, parfois tapis : JJ, KTs
- Tapis, parfois fold : 22
- Paie, parfois tapis : K9s
- Fold, parfois relance à 6 BB : Q8s

#### GTR-11. BB, le BTN ouvre à 2 BB, la SB se couche

Fréquences : paie 64 %, fold 20 %, tapis 10 %, relance à 6 BB 5 %.

- Tapis : TT-66, 33, K8s-K6s, Q8s, 98s, AKo-AJo
- Relance à 6 BB : AA-QQ, AKs
- Paie : A9s-A2s, KQs-K9s, K5s-K2s, QJs-Q9s, Q7s, Q4s-Q2s, J9s, J6s-J2s, T8s-T2s, 97s-92s, 86s-82s, 75s-72s, 65s-62s, 54s-52s, 43s, 42s, 32s, A9o, A8o, A6o, A4o-A2o, KQo-K8o, K6o-K2o, QJo-Q5o, JTo-J7o, T9o-T7o, 98o-96o, 87o-85o, 76o-74o, 65o, 64o, 54o, 53o, 43o
- Fold : Q2o, J5o-J2o, T5o-T2o, 95o-92o, 84o-82o, 73o, 72o, 62o
- Paie, parfois fold : Q4o, J6o, T6o, 63o, 52o, 42o
- Paie, parfois tapis : J8s, ATo, A7o, K7o
- Tapis, parfois relance à 6 BB : JJ, 55, 44, AQs, T9s
- Paie, parfois relance à 6 BB : Q6s, Q5s, JTs, J7s, 87s, 76s
- Fold, parfois paie : Q3o, 32o
- Tapis, parfois paie : 22, A5o
- Relance à 6 BB, parfois tapis : AJs
- Relance à 6 BB, parfois paie : ATs

#### GTR-12. BTN, tu as ouvert à 2 BB, la BB relance à 6 BB

Fréquences : paie 49 %, fold 39 %, tapis 11 %.

- Tapis : AKo, AQo
- Paie : AA, KK, TT-88, 55, 44, AQs-A7s, A2s, KQs-K5s, QJs-Q8s, JTs, J9s, T9s, T8s, 98s, 97s, 87s, 76s, 65s, 54s, A9o, KQo, KJo
- Fold : 22, K3s, K2s, Q7s-Q4s, J8s-J5s, T7s, T6s, 96s, 85s, A7o-A4o, K9o, K8o, QTo, Q9o, JTo, J9o, T9o, 98o, 87o
- Fold, parfois paie : 33, K4s, 86s, 75s, 64s, A8o, KTo, QJo
- Paie, parfois tapis : 77, 66, A6s, A4s, A3s, ATo
- Tapis, parfois paie : QQ, JJ, AKs, A5s, AJo

#### GTR-13. BTN, tu as ouvert à 2 BB, la BB fait tapis

Fréquences : fold 71 %, paie 29 %.

- Paie : AA-55, AKs-A9s, KQs-KTs, QJs, AKo-ATo
- Fold : 33, 22, A7s-A2s, K9s-K2s, QTs-Q4s, J9s-J5s, T9s-T6s, 98s-96s, 87s-85s, 76s, 75s, 65s, 64s, 54s, A9o-A4o, KQo-K8o, QJo-Q9o, JTo, J9o, T9o, 98o, 87o
- Fold, parfois paie : 44, A8s, JTs

#### GTR-14. BB, tu as sur-relancé à 6 BB, le BTN fait tapis

Fréquences : paie 58 %, fold 42 %.

- Paie : AA-99, 66-33, AKs-ATs, KQs, QTs, JTs, T9s, T8s, 98s, 97s, 87s, 76s
- Fold : Q7s-Q4s, J7s-J5s, T7s, T6s, A9o-A2o, KQo-K4o, QJo-Q8o, JTo-J8o, T7o

#### GTR-15. BTN, tu as ouvert à 2 BB, la SB relance à 6 BB

Fréquences : fold 49 %, paie 31 %, tapis 20 %.

- Tapis : KK, QQ, 77, 55, AKs, A5s, KQs, AKo, AQo
- Paie : AA, 44, 33, AJs, A9s, A3s, A2s, KJs-K9s, QJs, QTs, JTs, 98s, 87s, 76s, 65s, 54s, KJo
- Fold : 22, K4s-K2s, Q8s-Q4s, J9s-J5s, T8s-T6s, 97s, 96s, 86s, 85s, 64s, A8o-A4o, KTo-K8o, QJo-Q9o, JTo, J9o, T9o, 98o, 87o
- Tapis, parfois paie : TT, 88, 66, ATs, A8s, A4s, AJo, ATo
- Paie, parfois tapis : JJ, 99, AQs, A7s, A6s, KQo
- Paie, parfois fold : K8s, K7s, Q9s, A9o
- Fold, parfois paie : K6s, K5s, T9s, 75s

#### GTR-16. BTN, tu as ouvert à 2 BB, la SB fait tapis

Fréquences : fold 70 %, paie 30 %.

- Paie : AA-44, AKs-A9s, KQs, KJs, AKo-ATo, KQo
- Fold : 33, 22, A7s-A2s, KTs-K2s, QJs-Q4s, JTs-J5s, T9s-T6s, 98s-96s, 87s-85s, 76s, 75s, 65s, 64s, 54s, A9o-A4o, KJo-K8o, QJo-Q9o, JTo, J9o, T9o, 98o, 87o
- Paie, parfois fold : A8s

#### GTR-17. SB, tu as sur-relancé à 6 BB, le BTN fait tapis

Fréquences : paie 62 %, fold 38 %.

- Paie : AA-66, 44-22, AKs, AJs-A7s, KQs, KTs, T9s, 98s
- Fold : A6s, A4s-A2s, K7s, Q8s, 87s, A9o, A8o, KJo, QJo, QTo
- Fold, parfois paie : T8s

#### GTR-18. BB, le BTN ouvre à 2 BB, la SB paie

Fréquences : paie 51 %, fold 31 %, tapis 14 %, relance à 6 BB 5 %.

- Tapis : TT-55, 22, AQs, A5s, A4s, KQs-KTs, QJs, QTs, JTs, J9s, T9s, AKo-ATo, KQo
- Relance à 6 BB : AA-QQ, AKs, ATs
- Paie : A3s, A2s, K8s-K2s, Q8s-Q2s, J8s-J2s, T7s-T2s, 97s-93s, 86s-82s, 76s-72s, 65s-62s, 54s-52s, 43s, 42s, 32s, A8o-A2o, KJo-K4o, QTo-Q7o, JTo, J8o, T9o-T7o, 98o, 97o, 87o-85o, 76o-74o, 65o, 64o, 54o, 53o, 43o
- Fold : K3o, K2o, Q5o-Q2o, J9o, J7o-J2o, T6o-T2o, 96o-92o, 84o-82o, 73o, 72o, 63o, 62o, 52o, 42o, 32o
- Tapis, parfois relance à 6 BB : JJ, 44, 33, A9s-A7s, T8s, 98s, A9o
- Paie, parfois relance à 6 BB : 87s, QJo
- Fold, parfois paie : 92s, Q6o
- Relance à 6 BB, parfois tapis : AJs, K9s, Q9s
- Relance à 6 BB, parfois paie : A6s

#### GTR-19. BB, le BTN ouvre à 2 BB, la SB relance à 6 BB

Fréquences : fold 91 %, tapis 8 %, paie 1 %.

- Tapis : KK-66, AKs-ATs, KQs, KJs, AKo-AJo
- Paie : AA
- Fold : 44-22, A8s-A6s, A4s-A2s, KTs-K2s, QJs-Q2s, JTs-J2s, T9s-T2s, 98s-92s, 87s-82s, 76s-72s, 65s-62s, 54s-52s, 43s, 42s, 32s, ATo-A2o, KQo-K2o, QJo-Q2o, JTo-J2o, T9o-T2o, 98o-92o, 87o-82o, 76o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o
- Fold, parfois tapis : 55
- Fold, parfois paie : A9s
- Tapis, parfois paie : A5s

#### GTR-20. BB, le BTN ouvre à 2 BB, la SB fait tapis

Fréquences : fold 91 %, paie 9 %.

- Paie : AA-66, AKs-ATs, KQs, AKo-AJo
- Fold : 44-22, A9s-A2s, KJs-K2s, QJs-Q2s, JTs-J2s, T9s-T2s, 98s-92s, 87s-82s, 76s-72s, 65s-62s, 54s-52s, 43s, 42s, 32s, ATo-A2o, KQo-K2o, QJo-Q2o, JTo-J2o, T9o-T2o, 98o-92o, 87o-82o, 76o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o
- Paie, parfois fold : 55

##### En tête-à-tête, 12,5 BB

#### GTR-21. SB, tu parles en premier

Fréquences : limp 80 %, tapis 12 %, fold 5 %, relance à 2 BB 3 %.

- Tapis : 33, 22, K5s, 87s, 86s, 76s, 65s, A9o, A6o-A2o
- Limp : KK-55, ATs-A2s, KQs-K7s, K3s, K2s, QJs-Q2s, JTs, J9s, J7s-J2s, T8s-T2s, 98s, 96s-92s, 85s-82s, 75s-72s, 64s-62s, 54s-52s, 43s, 42s, 32s, AKo-ATo, KQo, KTo, K8o-K2o, Q9o-Q2o, JTo-J2o, T9o-T2o, 98o-92o, 87o-84o, 76o-73o, 65o-63o, 54o-52o, 43o
- Fold : 72o, 62o, 42o, 32o
- Tapis, parfois limp : 44, 97s, A8o, A7o, K9o, QJo
- Limp, parfois tapis : K6s, K4s, J8s, KJo, QTo
- Limp, parfois relance à 2 BB : AA, AKs-AJs, T9s
- Limp, parfois fold : 83o
- Fold, parfois limp : 82o

#### GTR-22. BB, la SB limpe

Fréquences : check 59 %, tapis 24 %, relance à 2,5 BB 17 %.

- Tapis : 66-22, AJs-A8s, A2s, 75s, 65s, 64s, 54s, AKo-A2o, K2o
- Relance à 2,5 BB : AA-88, AKs, AQs, A5s, KQs-K9s
- Check : A3s, K7s-K2s, QTs-Q2s, J9s-J3s, T8s-T3s, 97s-92s, 87s, 84s-82s, 73s, 72s, 62s, Q3o, JTo, J6o, J4o-J2o, T9o, T5o-T2o, 98o, 96o-92o, 85o-82o, 75o-72o, 64o-62o, 54o-52o, 43o, 42o, 32o
- Check, parfois relance à 2,5 BB : K8s, QJs, JTs, T2s, 74s, 63s, 52s, 43s, 42s, K7o, QTo, Q8o, Q7o, J9o-J7o, T8o-T6o, 97o, 86o
- Check, parfois tapis : J2s, 85s, 53s, K5o-K3o, Q6o-Q4o, J5o, 87o, 65o
- Relance à 2,5 BB, parfois check : A4s, T9s, 98s, 32s, KTo-K8o, QJo, Q9o
- Tapis, parfois check : 86s, 76s, K6o, Q2o, 76o
- Tapis, parfois relance à 2,5 BB : A7s, KQo, KJo
- Relance à 2,5 BB, parfois tapis : 77, A6s

#### GTR-23. SB, tu as limpé, la BB relance à 2,5 BB

Fréquences : paie 53 %, fold 38 %, tapis 10 %.

- Tapis : 44, AKs-A9s, AKo-ATo, A8o, A7o
- Paie : AA-TT, 77, 66, A7s-A2s, KQs-K6s, K4s-K2s, QJs-Q2s, JTs-J2s, T9s-T2s, 98s-92s, 85s, 84s, 75s-73s, 64s-62s, 54s-52s, 43s, 42s, 32s, A5o, KJo-K8o, K5o, K4o, QJo-Q6o, JTo-J8o, T9o, T8o, 98o, 87o, 65o, 54o
- Fold : 83s, 82s, 72s, Q4o-Q2o, J6o-J2o, T7o-T2o, 96o-92o, 86o-82o, 75o-73o, 64o, 63o, 53o, 52o, 43o
- Paie, parfois tapis : 99, 88, 55, K7o, K6o, K3o, K2o
- Paie, parfois fold : J7o, 76o
- Fold, parfois paie : Q5o, 97o
- Tapis, parfois paie : A8s, KQo

#### GTR-24. SB, tu as limpé, la BB fait tapis

Fréquences : fold 76 %, paie 24 %.

- Paie : AA-44, AKs-A2s, KQs-K6s, QJs-Q8s, JTs, J9s, T9s, T8s, 98s, 97s, AKo-ATo, A8o, A7o, A5o, KQo-KTo, QTo
- Fold : K4s-K2s, Q7s-Q2s, J7s-J2s, T7s-T2s, 96s-92s, 85s-82s, 75s-72s, 64s-62s, 54s-52s, 43s, 42s, 32s, K9o-K2o, Q9o-Q2o, JTo-J2o, T9o-T2o, 98o-92o, 87o-82o, 76o-73o, 65o-63o, 54o-52o, 43o
- Fold, parfois paie : QJo
- Paie, parfois fold : J8s

#### GTR-25. BB, tu as relancé le limp à 2,5 BB, la SB fait tapis

Fréquences : fold 55 %, paie 45 %.

- Paie : AA-66, AKs-AJs, A7s-A3s, KQs-K8s, QJs, JTs, T9s, 98s, 87s, KQo-KTo
- Fold : J4s-J2s, T5s-T2s, 93s, 92s, 84s, 82s, 74s, 73s, 63s, 62s, 52s, 43s, 42s, 32s, K9o-K7o, QJo-Q2o, JTo-J2o, T9o-T2o, 97o-95o, 87o-84o, 76o-74o, 65o-63o, 54o-52o, 43o, 42o, 32o

#### GTR-26. BB, la SB relance à 2 BB

Fréquences : paie 48 %, tapis 23 %, fold 23 %, relance à 4 BB 5 %.

- Tapis : 88-22, AQs-A8s, A4s-A2s, K4s-K2s, Q6s, Q5s, AKo-A2o, KQo, KJo
- Relance à 4 BB : AA-QQ, TT, KQs
- Paie : KJs-K6s, QJs-Q7s, JTs-J2s, T9s-T2s, 98s-92s, 86s-82s, 75s-72s, 64s-62s, 53s, 52s, 43s, 42s, 32s, K9o-K7o, QJo-Q7o, Q5o-Q3o, JTo-J7o, T9o-T7o, 98o-96o, 87o, 86o, 76o, 65o, 54o
- Fold : J3o, J2o, T5o-T2o, 95o-92o, 85o-82o, 74o-72o, 63o, 62o, 52o, 42o, 32o
- Paie, parfois tapis : K5s, Q3s, Q2s, K6o-K2o, Q6o
- Paie, parfois fold : J6o, T6o, 75o, 64o, 53o
- Fold, parfois paie : J5o, J4o, 43o
- Paie, parfois relance à 4 BB : 87s, KTo, Q2o
- Tapis, parfois paie : A7s-A5s, Q4s
- Relance à 4 BB, parfois paie : 76s, 65s, 54s
- Tapis, parfois relance à 4 BB : JJ, AKs
- Relance à 4 BB, parfois tapis : 99

#### GTR-27. BB, la SB fait tapis

Fréquences : fold 71 %, paie 29 %.

- Paie : AA-22, AKs-A2s, KQs-K7s, QJs-Q9s, JTs, J9s, T9s, T8s, 98s, AKo-A3o, KQo-KTo, QJo, JTo
- Fold : K5s-K2s, Q8s-Q2s, J8s-J2s, T7s-T2s, 97s-92s, 87s-82s, 76s-72s, 65s-62s, 54s-52s, 43s, 42s, 32s, A2o, K9o-K2o, QTo-Q2o, J9o-J2o, T9o-T2o, 98o-92o, 87o-82o, 76o-72o, 65o-62o, 54o-52o, 43o, 42o, 32o
- Fold, parfois paie : K6s

### 5C.7 Autres situations absentes des charts

Mains dont l'EV est positive dans PST2, donc à jouer.

| ID | Situation | Profondeur | Mains à jouer | Src |
|---|---|---|---|---|
| XPF-23 | BB : le bouton ouvre à 2 BB, la SB fait tapis | 10 à 16 BB | AA-55, AKs-A9s, KQs, AKo-ATo | G1 |
| XPF-24 | Même situation | 20 à 25 BB | AA-55, AKs-ATs, KQs, AKo-AJo | G1 |
| XPF-25 | BB : le bouton fait tapis, la SB paie | 8 BB | AA-33, AKs-A7s, KQs-K9s, QJs-Q9s, JTs, J9s, T9s, 98s, AKo-A9o, KQo, KJo, QJo | G1 |
| XPF-26 | Même situation | 13 BB | AA-44, AKs-ATs, KQs-KTs, QJs, QTs, JTs, T9s, AKo-ATo, KQo | G1 |
| XPF-27 | Même situation | 16 BB | AA-55, AKs-ATs, KQs-KTs, QJs, QTs, JTs, AKo-AJo, KQo | G1 |

**Tapis inégaux au bouton** (charts PST2 « asymétriques », tapis lus dans l'ordre BTN / SB / BB)

| ID | Tapis | Relance à 2 BB | Tapis | Moitié relance, moitié tapis |
|---|---|---|---|---|
| XPF-28 | 25 / 25 / 8 | AA-55, AKs-A2s, KQs-K5s, QJs-Q6s, JTs-J7s, T9s-T7s, 98s, 97s, 87s, 76s, AKo-AQo, A9o-A5o, KQo-K9o, QJo-Q9o, JTo, J9o | aucune | 44, 33, AJo, ATo |
| XPF-29 | 15 / 6 / 15 | AA-99, AKs-A9s, KQs-KTs, QJs, Q8s, Q7s, J8s, 97s, K9o | 55-22, A6s-A2s, QTs, Q9s, JTs, J9s, T9s, AQo-A7o, KQo, KJo, QJo | 88-66, A8s, A7s, K9s-K5s, T8s, 98s, 87s, AKo, A6o-A2o, KTo, QTo, JTo |

Toutes les autres mains se couchent.

### 5C.8 Combien vaut chaque choix à 25 BB

EV en BB, contre un adversaire parfait. Le fold vaut 0 au bouton, -0,5 en SB et -1 en BB.

**Bouton, premier à parler**

| Main | Relance 2 BB | Tapis |
|---|---|---|
| AA | +6,98 | +3,97 |
| AKo | +2,15 | +1,69 |
| AJo | +0,92 | +0,62 |
| A8o | +0,09 | -0,38 |
| A2o | -0,10 | -0,64 |
| K7o | -0,01 | -0,54 |
| K9s | +0,23 | -0,01 |
| 88 | +2,05 | +1,09 |
| 44 | +0,21 | -0,05 |
| T8o | -0,01 | -0,50 |
| 97s | +0,10 | -0,26 |
| 65s | +0,07 | -0,44 |
| Q2o | -0,29 | -0,95 |

**SB, le bouton se couche**

| Main | Limp | Relance 2,5 BB | Tapis |
|---|---|---|---|
| AA | +3,68 | +4,78 | +2,91 |
| AKo | +1,38 | +1,38 | +1,34 |
| AJo | +0,75 | +0,70 | +0,75 |
| A8o | -0,03 | -0,03 | -0,05 |
| A2o | -0,33 | -0,33 | -0,33 |
| K7o | -0,37 | -0,36 | -0,38 |
| K9s | +0,23 | +0,23 | -0,02 |
| 88 | +1,35 | +1,35 | +1,06 |
| 44 | +0,30 | +0,30 | +0,30 |
| T8o | -0,34 | -0,34 | -0,35 |
| 97s | -0,14 | -0,14 | -0,19 |
| 65s | -0,22 | -0,22 | -0,27 |
| Q2o | -0,59 | -0,75 | -0,72 |

**BB, la SB limpe**

| Main | Check | Relance 3 BB | Tapis |
|---|---|---|---|
| AA | +1,73 | +4,90 | +3,07 |
| AKo | +0,33 | +1,97 | +1,71 |
| AJo | +0,51 | +1,20 | +1,16 |
| A8o | +0,41 | +0,41 | +0,39 |
| A2o | +0,12 | +0,12 | 0,00 |
| K7o | +0,12 | +0,12 | +0,12 |
| K9s | +0,58 | +0,58 | +0,48 |
| 88 | +0,88 | +2,35 | +1,74 |
| 44 | +0,45 | +0,60 | +0,59 |
| T8o | +0,06 | +0,06 | -0,03 |
| 97s | +0,18 | +0,18 | +0,13 |
| 65s | +0,07 | +0,07 | 0,00 |
| Q2o | -0,24 | -0,24 | -0,36 |

**BB, le bouton ouvre à 2 BB**

| Main | Call | Relance 6 BB | Tapis |
|---|---|---|---|
| AA | +4,61 | +7,56 | +6,27 |
| AKo | +0,06 | +2,50 | +2,65 |
| AJo | +0,42 | +0,86 | +1,07 |
| A8o | -0,39 | -0,39 | -0,42 |
| A2o | -0,71 | -0,71 | -0,72 |
| K7o | -0,82 | -0,82 | -0,82 |
| K9s | -0,07 | -0,25 | -0,10 |
| 88 | -0,13 | +1,63 | +1,63 |
| 44 | +0,12 | +0,12 | +0,12 |
| T8o | -0,73 | -0,73 | -0,84 |
| 97s | -0,44 | -0,44 | -0,46 |
| 65s | -0,43 | -0,43 | -0,63 |
| Q2o | -1,00 | -1,13 | -1,38 |


**À retenir :** avec les bonnes mains, se tromper d'action coûte cher (AA checké contre un limp : 3,2 BB). Avec les mains limites, presque rien. Il faut donc travailler d'abord les grosses mains et les calls de tapis.

---

## 5D. Du 3 joueurs au 6-max et au 8-max

Source `N1` : estimation calculée en partant de tes solutions d'Expresso, puis en ajoutant des joueurs derrière l'ouvreur un par un. **Ce ne sont pas des ranges de solver complet.** Les donner comme « estimation calculée ».

### 5D.1 Les règles

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| NMX-01 | Compter les joueurs derrière, pas les joueurs à table | Quand tout le monde s'est couché, le bouton d'une table de 8 affronte les deux mêmes adversaires qu'en Expresso | N1 A |
| NMX-02 | Chaque joueur de plus derrière oblige à serrer | Il peut avoir une main forte, sur-relancer, ou payer en position. À 25 BB avec ante : 47 % au bouton, 36 % au cutoff, 29 % au hijack, 25 % au lojack, 18 % en premier de parole à 8 | N1 B |
| NMX-03 | Le premier pas est le plus gros | Du bouton au cutoff, on perd 11 points. D'UTG+1 à UTG en 8-max, 3 | N1 B |
| NMX-04 | Couper d'abord les mains dépareillées | Elles forment 52 % de la range au bouton, 35 % en UTG à 8. K7o disparaît dès le cutoff, où Q9o et J9o deviennent limites | N1 B |
| NMX-05 | Garder longtemps les As assortis, les Rois assortis et les paires | Ils gardent de l'équité contre un tapis, et l'As bloque les meilleures mains adverses. A5s reste une ouverture partout | N1 B |
| NMX-06 | Serrer aussi les calls de tapis | Avec ante, après ouverture et tapis adverse : A7o paie au bouton, A9o au cutoff, AJo au hijack, AQo en UTG à 8 | N1 B |

### 5D.2 Les exceptions : quand il ne faut pas serrer

| ID | Exception | Effet | Src |
|---|---|---|---|
| NMX-07 | **Il y a une ante** | On ouvre plus large qu'en Expresso malgré une table plus grande : au bouton, 47 % au lieu de 38 % | N1 B |
| NMX-08 | **SB, tout le monde s'est couché** | Une seule personne à battre, quelle que soit la table : reprendre GTR-02 et la section 8B, un peu plus large avec ante | N1 A |
| NMX-09 | **BB** | Sa défense dépend de la position de l'ouvreur. Reprendre les charts d'Expresso contre le bouton et la SB, serrer contre une ouverture de début de parole | C |
| NMX-10 | **Les joueurs derrière se couchent trop** | Ajouter les mains limites. Une table passive compte comme une table plus courte | C |
| NMX-11 | **Tapis très court avec ante** | On pousse large même tôt : à 8 BB, 21 % en UTG à 8. Attendre coûte des blindes | N1 B |
| NMX-12 | **Sièges vides ou joueurs absents** | Les retirer du compte des joueurs derrière | C |

### 5D.3 Ce que tu peux reprendre tel quel de l'Expresso

Seulement si tous les joueurs avant toi se sont couchés, à tapis égal et **sans ante**.

| Situation en 6-max ou 8-max | Section à reprendre |
|---|---|
| Bouton, premier à parler | XPR-07, GTR-01 |
| Bouton, sur-relancé par une blinde | XPR-08, XPR-21, GTR-12, GTR-13, GTR-15, GTR-16 |
| SB, le bouton ouvre ou fait tapis | XPR-10, XPR-11, GTR-10 |
| SB, tout le monde s'est couché | XPR-09, GTR-02, GTR-04, GTR-05, GTR-07, GTR-08 |
| BB contre le bouton | XPR-13, XPR-22, GTR-11 |
| BB contre la SB | XPR-14, XPR-15, XPR-16, GTR-03, GTR-06 |

**Ne pas reprendre** les situations de tête-à-tête (XPR-01 à 06, GTR-21 à 27) : en tête-à-tête, la SB est aussi le bouton et parle en dernier après le flop. À une table pleine, elle parle en premier.

Avec une ante, élargir ces ranges : le pot de départ passe de 1,5 à 2,5 BB.

### 5D.4 Combien ouvrir

Part des mains ouvertes à 2 BB quand personne n'a parlé. L'ante est comptée à 1 BB au total.

| Position | Joueurs derrière | 25 BB, sans ante | 25 BB, avec ante | 17 BB, avec ante |
|---|---|---|---|---|
| UTG en 8-max | 7 | 16 % | 18 % | 16 % |
| UTG+1 en 8-max | 6 | 17 % | 21 % | 18 % |
| LJ (UTG en 6-max) | 5 | 20 % | 25 % | 21 % |
| HJ | 4 | 23 % | 29 % | 25 % |
| CO | 3 | 29 % | 36 % | 32 % |
| BTN | 2 | 38 % | 47 % | 45 % |

### 5D.5 Les ranges d'ouverture à 25 BB

En 6-max, utiliser NMR-03 à NMR-06. En 8-max, les six.

#### NMR-01. UTG en 8-max, 7 joueurs derrière

**25 BB, avec ante (18 %)**

- Ouvrir à 2 BB : AA-77, 55, 44, AKs-A7s, A5s, A4s, KQs-K9s, QJs-Q9s, JTs, J9s, T9s, T8s, 98s, AKo-ATo, KQo, KJo, QJo
- Mains limites, ouvrir seulement si les blindes sont serrées : 66, 33, A6s, A3s, K8s, K7s, Q8s, J8s, 87s, A9o, KTo, QTo, JTo
- Payer un tapis après avoir ouvert : AA-88, AKs, AQs, AKo, AQo

**25 BB, sans ante (16 %)**

- Ouvrir à 2 BB : AA-77, 55, AKs-A7s, A5s, KQs-KTs, QJs, QTs, JTs, AKo-ATo, KQo, KJo
- Mains limites, ouvrir seulement si les blindes sont serrées : 66, 44, A6s, A4s, A3s, K9s, Q9s, J9s, T9s, QJo
- Payer un tapis après avoir ouvert : AA-TT, AKs, AQs, AKo

#### NMR-02. UTG+1 en 8-max, 6 joueurs derrière

**25 BB, avec ante (21 %)**

- Ouvrir à 2 BB : AA-44, AKs-A3s, KQs-K8s, QJs-Q9s, JTs, J9s, T9s, T8s, 98s, 87s, AKo-ATo, KQo, KJo, QJo
- Mains limites, ouvrir seulement si les blindes sont serrées : 33, A2s, K7s, Q8s, J8s, 97s, A9o, KTo, QTo, JTo
- Payer un tapis après avoir ouvert : AA-88, AKs-ATs, AKo, AQo

**25 BB, sans ante (17 %)**

- Ouvrir à 2 BB : AA-55, AKs-A7s, A5s, KQs-K9s, QJs-Q9s, JTs, J9s, T9s, AKo-ATo, KQo, KJo, QJo
- Mains limites, ouvrir seulement si les blindes sont serrées : 44, A6s, A4s, A3s, K8s, K7s, Q8s, J8s, T8s, 98s, 87s, A9o, KTo, QTo, JTo
- Payer un tapis après avoir ouvert : AA-99, AKs, AQs, AKo

#### NMR-03. LJ (UTG en 6-max), 5 joueurs derrière

**25 BB, avec ante (25 %)**

- Ouvrir à 2 BB : AA-22, AKs-A2s, KQs-K7s, QJs-Q8s, JTs-J8s, T9s, T8s, 98s, 97s, 87s, AKo-A9o, KQo-KTo, QJo
- Mains limites, ouvrir seulement si les blindes sont serrées : K6s, J7s, T7s, 86s, 76s, QTo, JTo
- Payer un tapis après avoir ouvert : AA-77, AKs-ATs, KQs, AKo-AJo

**25 BB, sans ante (20 %)**

- Ouvrir à 2 BB : AA-44, AKs-A7s, A5s, KQs-K9s, QJs-Q9s, JTs, J9s, T9s, AKo-ATo, KQo, KJo, QJo
- Mains limites, ouvrir seulement si les blindes sont serrées : 33, A6s, A4s, A3s, K8s, K7s, Q8s, J8s, T8s, 98s, 87s, 76s, A9o, KTo, QTo, JTo
- Payer un tapis après avoir ouvert : AA-99, AKs, AQs, AKo

#### NMR-04. HJ, 4 joueurs derrière

**25 BB, avec ante (29 %)**

- Ouvrir à 2 BB : AA-22, AKs-A2s, KQs-K5s, QJs-Q7s, JTs-J7s, T9s-T7s, 98s, 97s, 87s, 86s, 76s, AKo-A8o, KQo-KTo, QJo, QTo, JTo
- Mains limites, ouvrir seulement si les blindes sont serrées : K4s, Q6s, Q5s, 96s, 75s, 65s, A7o
- Payer un tapis après avoir ouvert : AA-66, AKs-A9s, KQs, KJs, AKo-AJo

**25 BB, sans ante (23 %)**

- Ouvrir à 2 BB : AA-33, AKs-A3s, KQs-K8s, QJs-Q9s, JTs, J9s, T9s, T8s, 98s, 87s, AKo-A9o, KQo, KJo, QJo
- Mains limites, ouvrir seulement si les blindes sont serrées : 22, A2s, K7s, K6s, Q8s, J8s, T7s, 97s, 86s, 76s, 65s, 54s, A8o, KTo, QTo, JTo
- Payer un tapis après avoir ouvert : AA-88, AKs-AJs, AKo, AQo

#### NMR-05. CO, 3 joueurs derrière

**25 BB, avec ante (36 %)**

- Ouvrir à 2 BB : AA-22, AKs-A2s, KQs-K2s, QJs-Q4s, JTs-J7s, T9s-T7s, 98s, 97s, 87s, 86s, 76s, 65s, AKo-A7o, A5o, KQo-KTo, QJo, QTo, JTo
- Mains limites, ouvrir seulement si les blindes sont serrées : Q3s, Q2s, J6s-J4s, T6s, 96s, 85s, 75s, 54s, A6o, A4o, K9o, Q9o, J9o, T9o
- Payer un tapis après avoir ouvert : AA-44, AKs-A7s, KQs-KTs, QJs, AKo-A9o

**25 BB, sans ante (29 %)**

- Ouvrir à 2 BB : AA-22, AKs-A2s, KQs-K7s, QJs-Q8s, JTs-J8s, T9s, T8s, 98s, 97s, 87s, 86s, 76s, 65s, AKo-A8o, KQo-KTo, QJo, JTo
- Mains limites, ouvrir seulement si les blindes sont serrées : K6s-K4s, Q7s, Q6s, J7s, T7s, 96s, 85s, 75s, 64s, 54s, A7o, QTo
- Payer un tapis après avoir ouvert : AA-77, AKs-ATs, KQs, AKo-AJo

#### NMR-06. BTN, 2 joueurs derrière

**25 BB, avec ante (47 %)**

- Ouvrir à 2 BB : AA-22, AKs-A2s, KQs-K2s, QJs-Q3s, JTs-J5s, T9s-T6s, 98s-96s, 87s, 86s, 76s, 75s, 65s, 54s, AKo-A3o, KQo-K7o, QJo-Q9o, JTo, J9o
- Mains limites, ouvrir seulement si les blindes sont serrées : Q2s, J4s, J3s, T5s, 85s, 74s, 64s, 53s, A2o, K6o, Q8o, J8o, T9o, T8o, 98o, 87o
- Payer un tapis après avoir ouvert : AA-22, AKs-A4s, KQs-KTs, QJs, QTs, AKo-A7o, KQo

**25 BB, sans ante**

Même situation qu'en Expresso : utiliser GTR-01, calculée exactement.

### 5D.6 Tapis ou fold à 10 BB

Fréquence de tapis, avec ante sauf mention contraire.

| Position | 8 BB | 10 BB | 12 BB | 10 BB, sans ante |
|---|---|---|---|---|
| UTG en 8-max | 21 % | 18 % | 16 % | 12 % |
| UTG+1 en 8-max | 24 % | 21 % | 19 % | 14 % |
| LJ (UTG en 6-max) | 29 % | 25 % | 22 % | 16 % |
| HJ | 32 % | 30 % | 27 % | 20 % |
| CO | 38 % | 34 % | 32 % | 26 % |
| BTN | 48 % | 44 % | 40 % | 33 % |

Ranges à 10 BB avec ante :

| ID | Tapis de | Mains à pousser | La BB paie avec |
|---|---|---|---|
| NMJ-01 | UTG en 8-max | AA-33, AKs-A8s, A5s, KQs-K9s, QJs-Q9s, JTs, J9s, T9s, AKo-ATo, KQo (range V27, plus serrée que le modèle : environ 15 %) | AA-33, AKs-A3s, KQs-KTs, QJs, AKo-A8o, KQo (16 %) |
| NMJ-02 | UTG+1 en 8-max | AA-22, AKs-A2s, KQs-K9s, QJs-Q9s, JTs-J8s, T9s, T8s, 98s, AKo-A8o, KQo, KJo, QJo | AA-22, AKs-A2s, KQs-K9s, QJs, QTs, AKo-A8o, KQo, KJo (19 %) |
| NMJ-03 | LJ (UTG en 6-max) | AA-22, AKs-A2s, KQs-K9s, QJs-Q9s, JTs-J8s, T9s, T8s, 98s, AKo-A7o, A5o, KQo-KTo, QJo, JTo | AA-22, AKs-A2s, KQs-K9s, QJs, QTs, JTs, AKo-A5o, KQo-KTo (22 %) |
| NMJ-04 | HJ | AA-22, AKs-A2s, KQs-K7s, QJs-Q9s, JTs-J8s, T9s, T8s, 98s, 87s, AKo-A3o, KQo-KTo, QJo, QTo, JTo | AA-22, AKs-A2s, KQs-K8s, QJs-Q9s, JTs, AKo-A3o, KQo-KTo, QJo (26 %) |
| NMJ-05 | CO | AA-22, AKs-A2s, KQs-K4s, QJs-Q8s, JTs-J8s, T9s-T7s, 98s, 97s, 87s, 86s, 76s, 65s, AKo-A2o, KQo-K9o, QJo, QTo, JTo | AA-22, AKs-A2s, KQs-K6s, QJs-Q9s, JTs, J9s, T9s, AKo-A2o, KQo-K9o, QJo, QTo (30 %) |
| NMJ-06 | BTN | AA-22, AKs-A2s, KQs-K2s, QJs-Q5s, JTs-J7s, T9s-T6s, 98s-96s, 87s, 86s, 76s, 75s, 65s, 54s, AKo-A2o, KQo-K5o, QJo-Q9o, JTo, J9o, T9o | AA-22, AKs-A2s, KQs-K2s, QJs-Q8s, JTs-J8s, T9s, AKo-A2o, KQo-K6o, QJo-Q9o, JTo (36 %) |

À cette profondeur, relancer à 2 BB avec AA et KK reste possible (SHT-07). En SB, ne pas se limiter à tapis ou fold : en mêlant limp et tapis, on joue 80 % des mains au lieu de 72 % (V27).

Le modèle est trop large en début de parole à cette profondeur. Pour UTG+1 et LJ, retirer les mains les plus faibles de la liste.

### 5D.7 Fiabilité

| Contrôle | Modèle | Référence |
|---|---|---|
| Ouverture au bouton à 25 BB sans ante | 38 % | 38,5 % (GTR-01) |
| Calls du bouton face à un tapis, part de sa range | 29 % | 30 % (GTR-13, GTR-16) |
| SB contre BB à 10 BB, tapis et call | 58 % et 37 % | Équilibre connu : environ 58 % et 37 % |
| Hijack à 17 BB avec ante | 25 % | Environ 24 % (SHT-09) |
| UTG à 25 BB en 8-max avec ante | 18 % | 18,6 % (V27) |
| Bouton à 25 BB avec ante | 47 % | 46 % (V26, V27) |

- Ces contrôles ne sont pas tous indépendants : le modèle est calé sur les solutions du bouton, et son réglage des joueurs qui paient derrière a été choisi en tenant compte du repère au hijack. Les deux dernières lignes, elles, sont indépendantes : ces vidéos ont été trouvées après le calcul.
- Corrections apportées par V27 à 25 BB avec ante : 22 et 33 se couchent au hijack, 22 se couche au bouton. En UTG, 66, A3s, A6s, K7s, K8s, Q8s, 87s et KTo s'ouvrent.
- Compter une erreur de quelques points par position (estimation, non mesurée), plus grande avec l'ante et beaucoup de joueurs. Les mains limites sont vraiment limites.
- Valable de 17 à 25 BB pour les ouvertures. À 40 BB et plus, garder les repères des sections 3.3 et 5.3.
- Simplifications : après l'ouverture, un seul adversaire continue le coup, et toute sur-relance compte comme un tapis.
- ICM et KO ne sont pas pris en compte. Près de la bulle, serrer davantage.
- Les repères V4 (section 3.3) sont plus serrés au hijack (14 %) : ils décrivent un joueur « ABC ».

---

## 6. Face à une ouverture (hors blindes)

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| FAC-01 | Contre une ouverture de début de parole : peu de 3-bets, peu de calls | La range adverse est forte | V7 A |
| FAC-02 | Contre une ouverture tardive : élargir value et bluffs | La range adverse est large | V7 A |
| FAC-03 | Mains du milieu (AJs, KQs, KJs, paires moyennes) : call en position | En 3-bet elles font coucher moins bien et payer mieux ; en call elles gardent les mains dominées | V7 A |
| FAC-04 | Alarme : si se faire faire tapis obligerait à jeter une très bonne main, préférer le call | On gâche son équité | V7 A |
| FAC-05 | Ne pas payer avec des petites cartes assorties (64s) parce que la table est faible | Les joueurs faibles paient aussi avec de meilleures couleurs ; les gros pots se perdent | V1 A |
| FAC-06 | Pour élargir ses calls, ajouter plutôt K8s-K7s ou un Ax assorti que des petites cartes | Elles dominent davantage et font de meilleures couleurs | V1 A |
| FAC-07 | Joueur faible en BB : payer un peu plus souvent pour le laisser entrer | On veut jouer des pots contre lui | V1 A |
| FAC-08 | Joueurs agressifs derrière : garder quelques mains fortes dans ses calls (77+, KQs) | Pour pouvoir répondre à un squeeze | V7 A |
| FAC-09 | Joueur très serré qui ouvre en début de parole : AJo se couche, QQ et JJ peuvent se contenter de payer | Il a surtout des mains très fortes et ne couche pas | V7 A |

**Repère, CO contre une ouverture du LJ à 50 BB (V1 B) :** J9s, T9s, 98s et 87s paient ; 76s est limite ; 65s, 54s et 64s se couchent. K9s et Q9s peuvent 3-bet. ATo et KJ sont autour du bas de range.

---

## 6B. Face à une ouverture, par position et profondeur (8-max, ante 1 BB)

Sources V26 et V27 (Jonathan Little, ranges GTO montrées à l'écran). Les ranges ci-dessous sont celles qu'il décrit à l'oral : le cœur est sûr, les bords sont approximatifs.

### 6B.1 Principes

| ID | Règle | Pourquoi ou chiffres | Src |
|---|---|---|---|
| FOP-01 | Plus il reste de joueurs derrière, moins on paie | Au bouton il n'en reste que deux, au hijack quatre. Chacun peut faire tapis | V26 V27 A |
| FOP-02 | Contre une ouverture d'UTG, ne pas 3-bet JJ-88, AQs, AJs et KQs à 50 BB | Ces mains préfèrent payer. JJ paie environ trois fois sur quatre | V26 A |
| FOP-03 | Les bluffs de 3-bet sont des mains avec un As ou un Roi, juste trop faibles pour payer | Elles rendent AA, KK et AK moins probables en face | V26 V27 A |
| FOP-04 | Plus la range de l'ouvreur est large, plus on fait tapis. On ne paie pas beaucoup plus | Bouton contre UTG : environ 2 % de tapis. Bouton contre HJ : 4,4 % | V27 A |
| FOP-05 | À 25 BB, garder trois actions : payer, 3-bet à 5-6 BB, tapis | 3-bet petit : les monstres et quelques bloqueurs qui se couchent. Tapis : les mains fortes mais vulnérables | V27 A |
| FOP-06 | À 15 BB, supprimer le petit 3-bet | Après 5 BB sur 15, on a la cote pour payer presque tout : autant faire tapis | V27 A |
| FOP-07 | Les connecteurs assortis perdent leur valeur quand le tapis baisse | SB contre bouton : 87s paie à 25 BB, se couche à 15 BB | V27 A |
| FOP-08 | Près d'un palier de gains, couper le bas de chaque range | Ces mains rapportent presque rien | V27 A |

### 6B.2 Ranges de réponse

| Situation | 3-bet pour la valeur | Bluffs ou tapis | Payer | Coucher (repères) |
|---|---|---|---|---|
| **50 BB**, LJ contre UTG | AA-QQ, AK | Bluffs : AQo, AJo, KQo, une partie de K9s | JJ-55, AQs, AJs, KQs | A3s, Q9s, 98s, 87s, 44-22, ATo, KJo, QJo |
| **50 BB**, BTN contre UTG | AA-QQ, AK | Bluffs : As et Rois assortis faibles, ATo, KJo | Autres As assortis, paires, connecteurs assortis, KQo, AJo | Le dépareillé moyen |
| **50 BB**, BTN contre CO | AA-TT, AK | Bluffs : A9o-AJo, KJo, QTo, T7s | A9s, J9s, 65s et le reste de l'assorti jouable | K9o, T9o, 98o, A7o |
| **25 BB**, LJ ou HJ contre UTG | AA-JJ, une partie d'AK, à 5-6 BB | Tapis : TT, 99, AKo, une partie d'AQ, KQs, QJs | Peu de mains : assortis hauts, paires moyennes | 55 et moins, A7s et moins |
| **25 BB**, BTN contre UTG | AA-JJ et quelques bloqueurs (5 % en tout) | Tapis : AKo, KJs, QJs, une partie de TT-99, A4s | Large : KJo, ATo, K8s, J9s, T8s | Peut se resserrer sur KJo et K7s sans grand coût |
| **25 BB**, BTN contre HJ | AA-JJ et bloqueurs | Tapis : AK, AQ, KJs, KTs, QJs, QTs, JTs, paires moyennes, As assortis bas | Presque comme contre UTG | |
| **25 BB**, BTN contre CO | AA-JJ, AKs, AQs, avec quelques pièges | Tapis : AKo, AQo, AJo, KQs-KTs, QJs, QTs, JTs, TT-77, 55, 44, A5s-A2s | A7s et le reste de l'assorti moyen | Q7s, 97s, J8o, A5o |
| **25 BB**, SB | Les monstres et quelques bloqueurs | Tapis de plus en plus large : environ 14 % contre le bouton | Mains assorties qui touchent bien | Environ 73 % de folds, quelle que soit la position de l'ouvreur |
| **25 BB**, BB contre BTN | Les monstres et des dépareillées faibles en bluff | Tapis : environ 11 %, paires, As, K7s-K5s | Très large | Le pire dépareillé |
| **15 BB**, HJ contre UTG | aucun | Tapis : seulement le haut | **Aucun call** | Tout le reste |
| **15 BB**, SB contre BTN | aucun | Tapis : toutes les paires, tous les As, assortis et dépareillés forts | Presque aucun | 87s et les connecteurs |
| **15 BB**, BB | aucun | Tapis : paires et As, davantage contre une ouverture tardive | Toutes les mains assorties et l'essentiel du reste | Le pire dépareillé |

### 6B.3 Quand on se fait relancer ou pousser à 25 BB

| ID | Règle | Pourquoi ou chiffres | Src |
|---|---|---|---|
| FOP-09 | Face à un 3-bet à 5 BB, payer ou faire tapis, jamais un petit 4-bet | Un 4-bet à 11 BB oblige ensuite à payer presque tout | V27 A |
| FOP-10 | Payer avec l'assorti correct, coucher le dépareillé | Il faut 25 % d'équité. KJo et QTo sont dominés et touchent mal | V27 A |
| FOP-11 | AA paie souvent au lieu de pousser | Il protège les autres calls | V27 A |
| FOP-12 | Tapis de 25 BB reçu : UTG paie 77+, AJs+, AK et souvent AQo | AQo est proche du fold, 77 aussi en pratique | V27 A |
| FOP-13 | HJ contre un tapis du bouton : 66+, ATs+, AJo+, KJs+ |  | V27 A |
| FOP-14 | Bouton contre un tapis de la SB : 44+, A5s+, A8o+, KJs+, KQo |  | V27 A |
| FOP-15 | Relance et 3-bet avant moi : ne jouer que AA-99, AK, AQ | Et plus serré encore contre des ranges fortes | V27 A |

### 6B.4 Ouvrir à 50 BB et plus

| ID | Règle | Pourquoi ou chiffres | Src |
|---|---|---|---|
| FOP-16 | À 50 BB, ouvrir à 2,2 BB depuis toutes les positions | Changer de taille rapporte très peu | V26 A |
| FOP-17 | UTG à 8 joueurs : 16 % à 50 BB, 18 % à 25 BB | Hors de position, la profondeur pénalise | V26 A |
| FOP-18 | Bouton : 52 % à 50 BB, 46 % à 25 BB | En position, la profondeur avantage. Bas de range à 50 BB : Q2s, J3s, T4s, 53s, K5o, 98o | V26 B |
| FOP-19 | Cutoff à 50 BB : 36 % |  | V26 A |
| FOP-20 | UTG à 50 BB : coucher les petites paires, KTo, QTo, QJo et A9o | Les ajouter seulement si la table relance peu | V26 A |
| FOP-21 | LJ à 50 BB : K7s, K6s et K5s s'ouvrent | J9o, K9o et 98o se couchent | V26 A |

---

## 6C. Face à une grosse ouverture (2,5x et plus)

C'était le plus gros trou du fichier : environ 250 cas dans tes parties.

| ID | Règle | Pourquoi ou chiffres | Src |
|---|---|---|---|
| OVR-01 | Regarder deux choses : la largeur de la range adverse et la taille. **La taille compte plus** | En cash, la BB couche plus de mains contre un bouton à 3x que contre un UTG à 2x | V30 A |
| OVR-02 | Chaque demi-blinde de plus coûte cher | Bouton ouvre, SB couchée, sans ante : il faut 22 % d'équité à 2x, 27 % à 2,5x, 31 % à 3x, 35 % à 4x. En tête-à-tête : 25, 30, 33 et 38 % | C calcul |
| OVR-03 | Trier ses mains en trois zones : je défends toujours, jamais, ou seulement si c'est petit | Bien plus facile à retenir que des fréquences | V30 A |
| OVR-04 | Contre une grosse ouverture, garder les paires, les bons As et l'assorti haut. Couper le dépareillé faible | Ces mains sont déjà à l'équilibre à 2x | V30 A |
| OVR-05 | Repère de 3-bet en BB : environ un tiers de ce que l'adversaire ouvre | S'il ouvre 39 %, 3-bet autour de 13 % | V30 A |
| OVR-06 | Contre un joueur passif, 3-bet linéaire : bonnes mains, peu de bluffs. Contre un joueur qui 4-bet, polarisé | KQs et QJs détestent un 4-bet mais aiment être payés | V30 V34 A |
| OVR-07 | Une table qui ouvre à 5x joue comme si les blindes étaient doublées | Diviser la profondeur par deux pour s'orienter. 50 BB se jouent comme 25 | V28 A |
| OVR-08 | Contre un 5x large (23 %), jouer peu : 7 % des mains avec six joueurs derrière, 10 % avec quatre, 13,5 % au bouton, 9 % en SB, 12 % en BB | Calcul à 200 BB, à prendre comme ordre de grandeur | V28 A |
| OVR-09 | Socle de mains contre un gros open : paires, connecteurs assortis, bons As assortis, broadways assortis, KQo, AQo | Élargir quand il reste peu de joueurs et qu'ils relancent peu | V28 A |

**BB à 25 BB face au bouton, SB couchée, sans ante** (source N1, estimation calculée, pas un solver)

| Ouvreur | Taille | Fold | Tapis | Payer |
|---|---|---|---|---|
| Bouton large (39 %) | 2,5x | 48 % | AA-22, AKs-A7s, K7s-K5s, Q8s, JTs-J8s, T9s, T8s, 98s, 87s, AKo-A4o, KTo | A6s-A2s, KQs-K8s, K4s-K2s, QJs-Q9s, Q7s-Q2s, J7s-J2s, T7s-T2s, 97s-93s, 86s-83s, 76s-73s, 65s-62s, 54s-52s, 43s, 42s, 32s, A3o, A2o, KQo, KJo, K9o, QJo-Q9o, JTo-J8o, T9o, T8o, 98o, 87o |
| Bouton large (39 %) | 3x | 59 % | AA-22, AKs-A2s, K7s-K5s, JTs, T9s, T8s, 98s, AKo-A3o, KTo | KQs-K8s, K4s-K2s, QJs-Q2s, J9s-J5s, T7s, T6s, 97s, 96s, 87s-85s, 76s, 75s, 65s, 64s, 54s, 53s, 43s, KQo, KJo, K9o, QJo, QTo, JTo, J9o, T9o |
| Bouton large (39 %) | 4x | 68 % | AA-22, AKs-A2s, KQs, JTs, J9s, T9s, 98s, AKo-A2o, KQo, KJo, QTo | KJs-K6s, QJs-Q8s, J8s, T8s, 87s, 76s, KTo, QJo, JTo |
| Bouton serré (21 %) | 2,5x | 64 % | AA-55, AKs, AQs, A2s, K9s, K8s, K5s, Q9s, J9s, T9s, AKo, AQo | 44-22, AJs-A3s, KQs-KTs, K7s, K6s, K4s-K2s, QJs, QTs, Q8s-Q2s, JTs, J8s, J7s, T8s, T7s, 98s-96s, 87s-85s, 76s-74s, 65s-63s, 54s-52s, 43s, 42s, 32s, AJo-A7o, A5o, KQo-KTo, QJo, QTo, JTo |
| Bouton serré (21 %) | 3x | 73 % | AA-55, AKs, AQs, A5s-A2s, K9s, K8s, Q9s, Q8s, J9s, T9s, AKo, AQo | 44-22, AJs-A6s, KQs-KTs, K7s, K6s, QJs, QTs, JTs, J8s, T8s, 98s, 97s, 87s, 86s, 76s, 75s, 65s, 64s, 54s, 53s, AJo-A9o, KQo-KTo, QJo, QTo, JTo |
| Bouton serré (21 %) | 4x | 80 % | AA-55, AKs-AJs, A7s-A2s, K9s, Q9s, J9s, T9s, AKo-AJo | 44-22, ATs-A8s, KQs-KTs, QJs, QTs, JTs, ATo, A9o, KQo, KJo, QJo |

- À 2x, le même modèle couche 25 % des mains, contre 20 % dans la solution exacte (GTR-11). Il est donc un peu trop serré : en cas de doute, défendre.
- Bouton serré : prendre cette ligne contre un joueur récréatif qui ouvre gros seulement avec ses bonnes mains.
- En tête-à-tête, défendre plus de mains que dans ce tableau. Le modèle n'y est pas assez fiable pour donner une range.

---

## 6D. Face à un limpeur (6-max et 8-max)

Source V29. En Expresso à 25 BB et moins, garder les charts XPR-04, 14, 17, 18 et 19.

| ID | Règle | Pourquoi ou chiffres | Src |
|---|---|---|---|
| LMP-01 | Limper le premier est une mauvaise habitude sans grosse ante | Il faut gagner 40 % du pot pour payer 1 BB, sans aucune chance de voler | V29 A |
| LMP-02 | Hors de position, relancer **gros** : 7,5 à 10 BB contre un limp à 100 BB | 3 à 4 fois ce qu'il y a au milieu. Un petit 4 ou 5 BB est l'erreur courante | V29 A |
| LMP-03 | En position, une relance du pot suffit |  | V29 A |
| LMP-04 | Contre un joueur récréatif, range linéaire : paires moyennes et plus, broadways assortis, quelques As assortis, connecteurs, AJo, AQo | Il paie trop et sur-relance peu | V29 A |
| LMP-05 | Éviter A2s-A5s et le dépareillé moyen en bluff | Il ne couche pas A3 ni A4 : aucune fold equity | V29 A |
| LMP-06 | En SB derrière un limp, compléter 76s plutôt que A7o | On cherche une main qui peut prendre tout son tapis | V29 A |

---

## 7. Le 3-bet

### 7.1 À quoi il sert (ID TBT-01)

1. Grossir le pot avec les meilleures mains
2. Isoler l'ouvreur
3. Prendre l'argent mort (blindes, antes, ouverture)
4. Prendre l'initiative
5. Équilibrer : des bluffs pour que les mains fortes soient payées

Avant de 3-bet, dire à voix basse « value » ou « bluff ». Si aucun des deux ne convient, c'est un call ou un fold. (V7 A)

### 7.2 Tailles

| ID | Situation | 3-bet | Src |
|---|---|---|---|
| TBT-02 | 100 BB, en position, ouverture à 2 BB | 7-8 BB | V7 A |
| TBT-03 | 100 BB, en position, ouverture à 3 BB | 9-10 BB | V7 A |
| TBT-04 | 100 BB, hors de position, ouverture à 2 BB | 10-12 BB, jusqu'à 14 en début de tournoi KO | V7 A |
| TBT-05 | 100 BB en cash, BB contre une ouverture à 3 BB | environ 14 BB | V3 A |
| TBT-06 | 40 BB, ouverture à 2 BB | environ 7,5 BB | V3 V7 A |
| TBT-07 | 25-30 BB, ouverture à 2 BB | 6-6,5 BB | V3 V7 A |
| TBT-08 | 15 BB ou moins | Tapis | V3 V7 A |

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| TBT-09 | La taille dépend de l'ouverture, de la profondeur et de la position, pas de la main | Sinon un bon joueur lit la taille | V7 A |
| TBT-10 | Contre un joueur qui ne s'adapte pas, 3-bet plus cher avec les grosses mains | Il paie quand même | V7 A |
| TBT-11 | Hors de position, relancer plus cher | On réduit les calls rentables en position | V3 V7 A |
| TBT-12 | Plus tard dans le tournoi, tailles plus petites | Les tapis sont moins profonds | V7 A |

Calcul d'une relance à hauteur du pot : 3 × la dernière mise + le reste de l'argent au pot. Exemple : ouverture à 3 BB, on est en BB, soit 9 + 1,5 = 10,5 BB. (V3 A)

### 7.3 Fréquences

| Spot | Fréquence | Src |
|---|---|---|
| Moyenne toutes positions | 7 à 10 % | V7 A |
| Contre UTG | 4 à 5 % | V7 A |
| SB contre BTN | 3 à 4 fois plus que contre UTG | V7 A |

### 7.4 Choisir ses bluffs

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| TBT-13 | Chercher un bloqueur : As, Roi, parfois Dame | L'adversaire a moins de mains pour continuer | V7 A |
| TBT-14 | Éviter les cartes des mains qu'on veut faire coucher (7, 8, 9 contre un bouton large) | On veut qu'il les ait : K5s vaut mieux que K8s | V7 A |
| TBT-15 | A5s est le bluff type face à une ouverture précoce : bloqueur, tirages, trop faible pour payer et trop forte pour coucher | A4s, A3s et K5s suivent la même logique | V7 A |
| TBT-16 | La même A5s devient un call au bouton contre le cutoff à 40 BB | Elle est assez forte pour payer | V7 A |
| TBT-17 | Très profond : bluffs assortis et jouables | On sera payé et on jouera le flop | V3 V7 A |
| TBT-18 | Vers 25-40 BB : bluffs dépareillés avec bloqueur (A3o, K7o), en couchant sur un tapis | On ne perd presque pas d'équité en couchant | V3 V7 A |
| TBT-19 | Vers 25-40 BB : ne pas 3-bet/fold 76s, T9s ou A5s | On jette une main qui avait beaucoup d'équité | V3 V7 A |

### 7.5 Polarisé ou mergé

| | Polarisé | Mergé |
|---|---|---|
| Composition | Mains très fortes + bluffs à bloqueur | Mains très fortes + mains jouables (KJs, QTs, 98s) |
| Quand | L'adversaire couche ou fait tapis | L'adversaire paie beaucoup |
| Profondeur | Autour de 40 BB, fin de tournoi | Profond, début de tournoi |
| Critère pour les bluffs | Le bloqueur | La jouabilité |

ID TBT-20, source V7 A. Exemple commun donné aux deux stratégies : TT+, AJs+, AQo+.

### 7.6 Faire tapis préflop

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| TBT-21 | Entre 15 et 20 BB, le 3-bet non all-in disparaît peu à peu | Après avoir mis 5,5 BB sur 15, on a la cote pour payer presque tout | V3 V7 A |
| TBT-22 | Bons candidats au tapis : paires petites et moyennes, Ax, quelques Kx assortis | Souvent devant mais vulnérables, ou difficiles à jouer ensuite | V3 A |
| TBT-23 | Un bon tapis assorti fait coucher les mains juste au-dessus de lui (K4s contre un bouton qui ouvre K5-K7) | Bloqueur, équité et mains dominantes couchées | V1 A |
| TBT-24 | À 20 BB, K4s en BB contre BTN : call de base, tapis si le bouton ouvre trop | Plus il ouvre, plus il couche | V1 A |
| TBT-25 | Ne pas attendre d'avoir 4 BB : tenter sa chance à 8-12 BB | Le tapis fait encore coucher et rapporte davantage | V1 A |

### 7.7 Face à un 3-bet ou un 4-bet

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| TBT-26 | Lire le 3-bet selon **sa propre** position d'ouverture | Contre un bouton il est souvent léger ; contre un UTG il l'est rarement | V4 A |
| TBT-27 | Un 4-bet d'un joueur serré, surtout après un 3-bet, annonce QQ+ et AK au mieux | JJ se couche, encore plus si un autre joueur fait tapis | V4 A |
| TBT-28 | À 40 BB, si on me fait tapis après mon 3-bet : payer avec les grosses paires et AQ+ | Le reste était là pour coucher | V3 B |

---

## 8. Défendre la big blind

Valable quand un seul joueur a relancé et que tout le monde a passé. Contre la small blind, utiliser la section 8B : la BB y a la position.

### 8.1 Ce qui fait varier la défense

| ID | Défendre plus large si | Défendre plus serré si | Src |
|---|---|---|---|
| BB-01 | Tapis court | Tapis profond | V1 V3 A |
| BB-02 | Petite ouverture | Grosse ouverture | V3 A |
| BB-03 | Ante en jeu | Pas d'ante | V3 A |
| BB-04 | Pas de rake | Rake prélevé | V3 A |
| BB-05 | Ouvreur tardif, large ou faible | Ouvreur précoce, serré ou très fort | V3 A |

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| BB-06 | En tournoi avec ante et petite ouverture, à 80 BB : toutes les mains assorties se défendent | Excellente cote | V3 A |
| BB-07 | Préférer l'assorti au dépareillé | Tirages couleur directs ou backdoor, donc plus de cartes pour continuer | V3 A |
| BB-08 | En dépareillé, le lien entre les cartes compte plus qu'une carte haute isolée : 53o se paie contre UTG à 80 BB, J4o non | 53o fait des quintes et des doubles paires | V3 A |
| BB-09 | En cash à 100 BB, coucher bien plus : J8o, T9o, A9o contre HJ ; presque tout le dépareillé contre UTG | Rake, ouverture plus chère, pas d'ante | V3 A |
| BB-10 | 72s se défend contre un cutoff à 50 BB | Valeur comparable à Q8o ou K7o | V1 A |
| BB-11 | À 10 BB contre CO ou BTN, coucher presque rien | On réalise toute son équité : une paire suffit pour jouer le tapis | V1 A |
| BB-12 | Ces règles ne valent pas s'il y a déjà un call ou un 3-bet | Pot à plusieurs, logique différente | V3 A |

### 8.2 Relancer depuis la BB selon la profondeur (tournoi)

| Tapis | Value | Bluffs | Remarque |
|---|---|---|---|
| 80 BB contre UTG | AA, KK, QQ, AK | Axs, Kxs, connecteurs assortis | |
| 80 BB contre HJ | TT+, AQ+ | Plus d'assorti moyen | |
| 80 BB contre BTN | 88+, grosses cartes | Assortis connectés, quelques dépareillés | On ne couche qu'environ 16 % |
| 40 BB | Plus large contre une ouverture tardive | Surtout Axo et Kxo | Contre BTN, 99 et moins, AQ et AJ font souvent tapis |
| 25 BB | QQ+, AKs contre UTG ; JJ+ et ATs+ contre BTN | Axo, Kxo, Qxo, Jxo, puis fold sur un tapis | Paires TT et moins en tapis contre BTN |
| 15 BB | Tapis ou call, plus de petit 3-bet | Aucun 3-bet/fold | Voir ci-dessous |

Source V3 A, ID **BB-13**.

**À 15 BB (BB-14, V3 A) :**

| Contre | Tapis | Contenu principal |
|---|---|---|
| UTG | environ 8 % | Paires (55 et moins paient parfois), AQ+, quelques Axs |
| HJ | environ 14 % | Paires, beaucoup d'Ax, quelques QT, JT |
| BTN | environ 18 % | Paires, beaucoup d'Ax, K5s-K3s, KQo, KJo, QJo |

On couche environ 23 % des mains dans les trois cas. AA (et KK contre BTN) se contente de payer pour protéger la range de call.

### 8.3 Au flop après avoir payé

Simulations V3 : LJ contre BB, 40 BB, tournoi. Les chiffres sont des repères pour ce spot.

| Flop | Mise adverse | BB couche | BB relance | Lecture |
|---|---|---|---|---|
| A-J-9 sans couleur | 25 %, toute la range | 48 % | 15 % | Très mauvais pour la BB |
| A-J-9 sans couleur | Pot | 67 % | 4 % | Même des 9 et certains J se couchent |
| K-T-3 avec tirage couleur | 25 %, toute la range | environ 50 % | Top paire et tirages | Mauvais |
| Q-J-T | 55 % | 60 % | Peu | Très mauvais |
| Q-6-4 avec tirage couleur | 25 % | Nettement moins | 21 % | Moyen, beaucoup de tirages |
| J-6-5 | 25 % | 30 % | 20 % | Moyen, toutes les paires continuent |
| 7-6-5 | Petite, 45 % du temps | 36 % | 7 % | Bon pour la BB, qui peut miser en premier |
| 6-3-3 | 25 %, toute la range | 27 % | Beaucoup | La BB a les 3 |
| Q-Q-2 | Petite | Beaucoup | Des Q et des backdoors | Les deux ont des Q |

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| BB-15 | Sur la grande majorité des flops, checker toute sa range | L'ouvreur garde les meilleures mains | V3 A |
| BB-16 | Miser en premier (donk) sur les flops bas connectés (765, 654), petit | La BB y a beaucoup de jeux très forts | V3 A |
| BB-17 | Ce donk diminue contre un ouvreur du bouton | Sa range contient aussi des petites cartes | V3 A |
| BB-18 | Accepter de beaucoup coucher sur A, K et Q-J-T | La range adverse y est bien meilleure | V3 A |
| BB-19 | Contre une petite mise, check-raise avec top paire bon kicker et mieux, plus des tirages | Petite mise = range large, donc attaquable | V3 A |
| BB-20 | Contre une grosse mise, relancer très peu et petit | La range adverse est polarisée et forte | V3 A |
| BB-21 | Taille du check-raise : 3 à 3,5 fois une petite mise ; un peu plus du minimum contre un pot à 40 BB | 1,5 BB devient 5 ; 6 BB deviennent 13 | V3 A |
| BB-22 | Ne pas check-raise une main qu'on détesterait coucher sur un tapis (AJ sur K-T-3, KQ ou KT sur A-J-9) | Trop d'équité ou de showdown value perdue | V3 A |
| BB-23 | Bons bluffs : tirages, overcards avec backdoor couleur, As ou Roi de la couleur, petite paire faible kicker | Beaucoup de turns permettent de continuer | V3 A |
| BB-24 | Flop monocolore : relancer peu, surtout couleurs faites, très bons tirages, quelques petites paires | Top paire perd beaucoup de valeur | V3 A |
| BB-25 | Flop pairé bas ou moyen (633) : check-raise souvent | Avantage de nuts : la BB a plus de brelans | V3 A |
| BB-26 | Sur flop pairé, avec 9-6 sans rien sur Q-Q-2, coucher | Aucune amélioration utile | V3 A |
| BB-27 | Attention au bas de quinte (3 sur 7-6-5) | Le 4 donne une quinte dominée par l'adversaire avec un 8 | V3 A |
| BB-28 | À 15 BB, ne pas coucher une paire touchée au flop | Le tapis est trop court | V3 A |

### 8.4 Quand le flop est checké deux fois

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| BB-29 | L'adversaire qui checke n'a plus la plupart de ses meilleures mains ; la BB, si | On peut attaquer à la turn | V3 A |
| BB-30 | Turn favorable à la BB : miser souvent et petit | Avantage de range | V3 A |
| BB-31 | Turn défavorable : miser rarement mais cher (pot ou plus) | Range polarisée : mains fortes et tirages | V3 A |
| BB-32 | Quatre cartes à la quinte favorables à la BB (7-6-5-4) : miser presque tout, petit | L'adversaire a peu de paires et de quintes | V3 A |

Exemples V3 : J-6-5 puis T, miser environ 23 % du temps, pot ou plus. J-6-5 puis 4, miser environ 60 %, petit. A-5-5 puis 2, surmise avec les 5 et des tirages ventraux.

---

## 8B. Bataille de blindes (SB contre BB)

Tout le monde a passé jusqu'à la small blind. Repères valables pour environ 40 à 70 BB, tournoi, sans ICM ni KO. Les ranges sont très larges des deux côtés : c'est un duel où le profil adverse pèse plus qu'ailleurs. Source : V8.

### 8B.1 Tailles

| ID | Situation | Taille | Src |
|---|---|---|---|
| BVB-01 | SB relance, 40 BB et plus | 3 à 3,5 BB, jusqu'à 4 si très profond (4,5 vers 300 BB) | V8 A |
| BVB-02 | SB relance, tapis très court (environ 15 BB) | 2,25 à 2,5 BB possible | V8 A |
| BVB-03 | BB relance un limp | Aussi au moins 3 BB, plus cher si profond | V8 A |
| BVB-04 | BB 3-bet une relance de la SB | Petit : 7,5 BB face à 3 BB à 35 BB de tapis ; environ 11 BB face à 3,5 BB à 100 BB | V8 A |

Pourquoi relancer cher en SB : on sera toujours hors de position, et une relance à 2 BB donne à la BB une cote qui permet de tout payer. Pourquoi 3-bet petit en BB : on a la position, et les relances faibles de la SB se couchent de toute façon.

### 8B.2 Construire sa range en SB

| ID | Catégorie | Exemples | Plan | Src |
|---|---|---|---|---|
| BVB-05 | Très fortes | AQo+, AJs+, 88+ | Mélanger relance et limp (pour relancer ensuite) | V8 B |
| BVB-06 | Fortes : celles qu'on ouvrirait au lojack | 55+, ATo (A9o en version large), 87s | Relancer | V8 A |
| BVB-07 | Correctes | J9o, T7s, A6o, Q8o | Limp, puis call si la BB relance | V8 A |
| BVB-08 | Limites : celles qu'on hésite à ouvrir au bouton | T7o, 97o, 87o, Q6o, K5o, 94s | Relancer en bluff, coucher sur un 3-bet | V8 A |
| BVB-09 | Faibles | 53o au mieux ; A2o, K3o, K4o | Limp-fold, ou limp-relance avec un bloqueur | V8 A |
| BVB-10 | Les 15 % les plus mauvaises | 72o, 82o | Fold | V8 A |

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| BVB-11 | Test simple : « si je limpe et que la BB relance, est-ce que je saurai quoi faire ? » Si non, relancer d'entrée | On évite les décisions pénibles hors de position | V8 A |
| BVB-12 | Ne jamais limp-call une main comme 53o | Même les bluffs de la BB la battent | V8 A |
| BVB-13 | Ne pas relancer ses pires mains « pour prendre le coup » | Un fold ne coûte que 0,5 BB ; il y a de meilleurs bluffs | V8 A |
| BVB-14 | Simplifier les mains mixtes (exemple : relancer A6o-A9o, limper en dessous) | Personne n'exécute les fréquences exactes | V8 A |

### 8B.3 SB, suite du coup préflop (environ 40 BB)

| ID | Face à | Coucher | Payer | Relancer | Src |
|---|---|---|---|---|---|
| BVB-15 | Une relance de la BB après mon limp | Ce que je n'aurais pas ouvert au bouton | Les mains correctes, paires 22-77 comprises, 33 étant proche du tapis | Relance non all-in : JJ+, AK. Tapis : 88-TT, AJo, AQo. Bluffs : A2o-A5o, K5o-K6o | V8 B |
| BVB-16 | Un 3-bet de la BB après ma relance | Les relances limites (BVB-08) | Les mains de value moyennes | 4-bet value : environ TT+ et les plus gros As. Bluffs : petits Axs en 4-bet non all-in, 66 et moins en tapis | V8 B |

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| BVB-17 | Pour un 4-bet bluff à tapis, préférer une petite paire à un petit As | Si on est payé, la paire garde environ 40 % d'équité contre 25-30 % pour A3 | V8 A |
| BVB-18 | Pour un 4-bet bluff non all-in, préférer le petit As assorti | Il bloque AA et AK et on peut encore coucher | V8 A |

### 8B.4 BB face à un limp

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| BVB-19 | Relancer en bluff ses **pires** mains dépareillées (82o, 73o, 84o, T3o) | On est déjà dans le coup, et on fait coucher les mains juste meilleures que la SB limpe pour jeter | V8 A |
| BVB-20 | Checker les Dames dépareillées faibles et moyennes (Q4o à Q7o) | La SB paie avec de meilleures Dames : on serait dominé | V8 A |
| BVB-21 | Relancer toutes ses mains fortes, sans piège : environ A8o+, KJo+, 66+ | Piéger un limpeur souvent passif rapporte peu | V8 A |
| BVB-22 | Connecteurs assortis (54s-87s) : relancer à 50 BB et plus, checker vers 30 BB | Il faut de la profondeur pour rentabiliser leurs gros jeux | V8 A |
| BVB-23 | 33 selon la profondeur : relance à 50 BB, check vers 35 BB, tapis vers 20 BB | On ne veut pas relancer puis coucher sur un tapis | V8 A |
| BVB-24 | Ajouter quelques déchets assortis à ses bluffs | Sinon on n'a jamais de couleur sur les flops monocolores | V8 A |

### 8B.5 BB face à une relance

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| BVB-25 | 3-bet polarisé. Value : JJ+ (TT parfois), AQ+. Bluffs : A3o-A6o, K6o et moins, Q6o et moins | La value est payée par moins bien, les bluffs font coucher mieux | V8 A |
| BVB-26 | Payer avec 99, AJo, KQ, JTs, Q9s | Si on 3-bet et qu'on prend un tapis, on a gâché une bonne main | V8 A |
| BVB-27 | Défendre toutes les mains assorties | Position, cote et tirages faciles à jouer | V8 A |
| BVB-28 | Coucher environ les 35 % les plus faibles | La SB a montré une vraie range | V8 A |

### 8B.6 Après le flop

| ID | Situation | Règle | Pourquoi | Src |
|---|---|---|---|---|
| BVB-29 | SB limp, BB check | Flops hauts : avantage SB. Flops bas et connectés (7-6-5, 9-8-7) : avantage BB | La BB aurait relancé ses grosses cartes ; elle checke ses 76o et 97o | V8 A |
| BVB-30 | Même pot, flop haut, SB | Ne pas tout miser : checker environ la moitié, surtout les mains moyennes | Elles ont du showdown mais ne supportent pas de relance | V8 B |
| BVB-31 | SB a relancé, BB a payé | C-bet fréquent ; sur A-A-T, toute la range au quart du pot | La SB a une range plus solide | V8 A |
| BVB-32 | BB face à ce quart de pot | Défendre très large : hauteur Dame et même J7o sur A-A-T | Il ne faut que 17 % d'équité, et une hauteur Valet bat déjà des bluffs | V8 A |
| BVB-33 | BB a payé avec une main faible, SB checke une turn sans danger | Attaquer | La SB abandonne souvent | V8 A |
| BVB-34 | SB limp, BB relance, SB paie, flop A-4-3 ou très déconnecté | BB : petite mise avec presque toute la range. SB : coucher QT sans tirage | La BB a les gros As et les petites cartes de ses bluffs | V8 A |
| BVB-35 | Même pot, flop T-8-7, surtout monocolore | La SB peut miser en premier | La BB relance peu ces cartes, la SB en a beaucoup | V8 A |

### 8B.7 S'adapter au duel

| ID | Adversaire | Ajustement | Src |
|---|---|---|---|
| BVB-36 | BB qui couche trop | Relancer beaucoup plus en SB, même des mains très faibles | V8 A |
| BVB-37 | BB passive | Limper plus de mains faibles : on voit le flop pour presque rien. Ne pas piéger ses grosses mains | V8 A |
| BVB-38 | BB très agressive | Limper aussi des mains fortes pour relancer ensuite | V8 A |
| BVB-39 | SB qui paie tout | En BB, checker ses déchets au lieu de les relancer | V8 A |
| BVB-40 | SB récréative qui relance large | 3-bet sans bluff, avec une value élargie : 88+, ATs+, KJs | V8 B |
| BVB-41 | KO, SB couverte à 50 BB et plus | SB : seulement limp ou fold. BB qui couvre : relancer plus de la moitié de ses mains, surtout assorties | V8 A |

---

## 8C. Pots à plusieurs joueurs

Source : V13.

### 8C.1 Préflop, quand il y a déjà une relance et un call

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| MUL-01 | Resserrer sa range, surtout le dépareillé : KJo, ATo, KTo perdent beaucoup | Risque de domination multiplié | V13 A |
| MUL-02 | Se méfier des assorties moyennes (97s, K8s) | Plus de couleurs supérieures en face | V13 A |
| MUL-03 | BTN, 40 BB, UTG ouvre et CO paie : 87s se couche | Cotes implicites insuffisantes | V13 A |
| MUL-04 | 3-bet plus linéaire : les meilleures mains, JJ comprise, et moins de bluffs | Il y a plus d'argent à prendre et le payeur a rarement une main énorme | V13 A |
| MUL-05 | À 20 BB au bouton : presque plus de calls, petites paires comprises | Payer 2 BB puis coucher sur un tapis coûte 10 % du tapis | V13 A |
| MUL-06 | En BB, continuer à défendre l'assorti, coucher les dépareillées faibles (J7o, Q5o, K2o) | Bonne cote, mais équité difficile à réaliser | V13 A |
| MUL-07 | En BB à 20 BB contre une relance et un call : tapis avec les As assortis, 55+, les meilleurs assortis connectés | Beaucoup d'argent mort | V13 A |

### 8C.2 Après le flop

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| MUL-08 | Ne presque jamais miser toute sa range | Les avantages de range et de nuts sont dilués | V13 A |
| MUL-09 | Miser moins souvent et moins cher : 60 % au lieu de 75 %, un quart au lieu d'un tiers | Quelqu'un a plus souvent touché | V13 A |
| MUL-10 | Bluffer seulement avec de l'équité, jamais avec rien | Il faut faire coucher plusieurs joueurs | V13 A |
| MUL-11 | La plus petite paire avec un tirage backdoor est un bon bluff sur flop sec (A2 sur K-7-2) | Cinq outs souvent propres | V13 A |
| MUL-12 | Miser les bonnes mains vulnérables (TT ou 99 sur J-8-6) même si on les checkerait en duel | Faire coucher des overcards vaut plus cher à plusieurs | V13 A |
| MUL-13 | Checker les mains fortes peu vulnérables (KK sur Q-3-2, AK sur A-K-5) pour check-raise | Peu de mauvaises turns | V13 A |
| MUL-14 | Défendre beaucoup plus serré : la défense théorique est partagée entre les joueurs | Contre une mise, chacun n'a qu'une part à défendre | V13 A |
| MUL-15 | Mise et call devant : coucher même une top paire moyenne (QJ sur J-9-3 après une mise et deux calls) | Les ranges qui continuent sont fortes | V13 A |
| MUL-16 | Être encore plus strict si des joueurs restent à parler | Une relance ferait perdre toute l'équité | V13 A |
| MUL-17 | Ne tirer que vers des mains proches des nuts quand il y a eu une mise et des calls | Les petites améliorations perdent quand même | V13 A |
| MUL-18 | Un gros tirage qu'on devrait coucher sur un tapis préfère checker, puis faire tapis (vers 40 BB) | On garde son équité et on ajoute de la fold equity | V13 A |
| MUL-19 | Flop moyen (7-8-9) : la SB peut miser en premier. Flop bas : plutôt la BB | Leurs ranges y ont le plus de jeux forts | V13 A |
| MUL-20 | Si tous les tirages ratent à la river, viser le maximum avec une overpaire | Les paires moyennes paient | V13 A |
| MUL-21 | Premier de parole contre deux payeurs : checker toute sa range est normal, même avec AA sur J-9-3 | AA n'y a qu'environ 67 % d'équité (calcul à 300-400 BB) | V31 A |
| MUL-22 | Une bonne top paire n'est plus une main de value face à une grosse mise et un call | KJ sur J-9-3 : environ 35 % d'équité | V31 A |
| MUL-23 | Face à une grosse mise au flop, relancer plutôt que payer avec ses mains moyennes jouables | On fait coucher le troisième joueur (calcul profond, à éviter à 25 BB) | V31 B |
| MUL-24 | Les joueurs jouent ces pots bien plus large que la théorie | Miser plus fin pour la value contre eux | V31 A |

---

## 9. Continuation bet (c-bet)

### 9.1 Les deux raisons de miser (ID CBT-01)

1. **Valeur** : des mains moins bonnes paient.
2. **Déni d'équité** : l'adversaire couche des mains qui avaient 20 à 30 % de chances.

| La mise accomplit | Action |
|---|---|
| Les deux | Miser |
| Une seule | Mélanger mise et check |
| Aucune | Checker |

Source V2 A. Garder l'initiative à la turn est une raison secondaire. Miser pour information n'en est pas une.

### 9.2 Avantage de range et avantage de nuts (ID CBT-02)

- **Avantage de range** : l'équité moyenne de ma range est meilleure. Il décide surtout de la **fréquence**.
- **Avantage de nuts** : j'ai plus de mains très fortes. Il décide surtout de la **taille**.

On peut avoir l'un sans l'autre. (V2 A ; répartition fréquence/taille : synthèse C)

### 9.3 Les trois familles de flops, BTN contre BB

| ID | Famille | Exemples | Stratégie | Pourquoi |
|---|---|---|---|---|
| CBT-03 | Haut et déconnecté | A-A-6, K-7-2, A-7-3, Q-T-5, J-4-3 | Miser presque toute la range, 25 à 33 % | La BB couche beaucoup et relance peu |
| CBT-04 | Haut et dynamique (beaucoup de tirages, pas de quinte faite) | Q-9-7 avec couleur, A-J-9, J-9-6 | Miser environ une fois sur deux, 75 % à 100 % du pot | La BB touche trop pour coucher à une petite mise ; on a l'avantage de nuts |
| CBT-05 | Bas et connecté (quinte possible) | 7-4-3, 6-5-4, 8-6-5 | Beaucoup de checks, taille moyenne | Équité proche de 50/50 et avantage de nuts à la BB |

Source V2 A.

**Chiffres cités (V2 A) :**

| Flop | Mise | BB couche | BB relance |
|---|---|---|---|
| A-A-6 | 26 % | 41 % | 12 % |
| Q-9-7 avec couleur | 25 % (mauvaise taille) | 34,5 % | 18 % |
| Q-9-7 avec couleur | 75 % | 53 % | rare |

Sur Q-9-7 le bouton a **plus** d'équité (58,5 %) que sur A-A-6 (57 %), et pourtant la petite mise y est moins bonne. La façon dont l'adversaire peut se défendre compte autant que l'équité.

### 9.4 Taille selon la profondeur

| ID | Profondeur | « Gros » sizing | « Moyen » sizing | Src |
|---|---|---|---|---|
| CBT-06 | 100 BB | 75 % à 125 % | 66 % | V2 A |
| CBT-07 | 40-50 BB | environ 75 % | environ 50 % | V2 A |
| CBT-08 | 30 BB | environ 66 % | environ 40 % | V2 A |

### 9.5 Choisir ses mains

| ID | Règle | Exemple | Src |
|---|---|---|---|
| CBT-09 | Miser les mains fortes **vulnérables** | KK sur Q-9-7 ; 88 sur 7-4-3 | V2 A |
| CBT-10 | Checker parfois les mains fortes qui bloquent les calls | QQ sur Q-9-7 : il reste peu de top paires à faire payer, et peu de danger | V2 A |
| CBT-11 | Garder des mains fortes dans ses checks | Sinon une surmise à la turn gagne à chaque fois | V2 A |
| CBT-12 | Checker les mains qui font coucher surtout ce qu'elles dominent | KQ et KJ sur 7-4-3 : QT se couche alors qu'on voulait le garder | V2 A |
| CBT-13 | Miser les tirages et overcards qui font coucher de meilleures hauteurs | K8 plutôt que K2 sur 7-4-3 | V2 A |
| CBT-14 | Bluffer avec des mains qui gardent des outs si on est payé | A2o sur Q-9-7 plutôt que 53 sans backdoor | V2 A |
| CBT-15 | Éviter les bluffs contenant les cartes des mains qui se couchent | Un 2 sur 7-4-3 bloque Q2, J2, T2 | V2 A |
| CBT-16 | Identifier sa plus mauvaise main de value avant de miser cher | Q-9-7 : Q8 mise, Q6 commence à checker, Q5 checke | V2 A |
| CBT-17 | Paire moyenne sans crainte des turns : checker | Q3s sur K-Q-x contre un joueur faible : il bluffera ensuite | V1 A |

### 9.6 Adapter

| ID | Situation | Ajustement | Src |
|---|---|---|---|
| CBT-18 | Ouverture en début de parole au lieu du bouton | Un flop comme T-4-2 n'est plus favorable : on a peu de T | V2 A |
| CBT-19 | Contre la SB au lieu de la BB | Tout change : sa range est plus forte et plus haute. 7-4-3 devient bon pour le bouton, J-J-2 mauvais | V2 A |
| CBT-20 | Pot à plusieurs | Ne pas appliquer ces stratégies telles quelles : voir 8C | V2 V13 A |
| CBT-21 | Adversaire qui couche trop | Miser plus souvent, y compris des mains moyennes (66 sur Q-9-7 s'il couche ses 7) | V2 A |
| CBT-22 | Adversaire qui ne couche sur aucune rue | Ne plus miser pour le faire coucher : value seulement. S'il paie le flop mais couche plus tard, voir 12.6 | V2 V14 A |
| CBT-23 | Petites limites, relance contre un gros c-bet | La croire : c'est rarement un bluff | V2 A |
| CBT-24 | Petites limites, petit c-bet sur flop sec | Encore plus rentable : les gens ne défendent pas assez | V2 A |
| CBT-25 | Pots 3-bet qu'on a relancés | Petite mise fréquente sur les flops A ou K secs seulement. Hauteur Dame et flops bas : voir 9B | V7 V10 A |
| CBT-26 | Joueur qui mise 25 % sur des flops où il faudrait miser cher | Il n'a sans doute pas travaillé ses c-bets | V2 A |

---

## 9B. C-bet dans les pots 3-bet (en position)

Repères V10 : bouton qui a 3-bet contre cutoff qui a payé, 60-70 BB, sans ICM. Le 3-bettor a les mains très fortes et les déchets ; le payeur a surtout des mains moyennes.

| ID | Flop | Stratégie du 3-bettor | Pourquoi | Src |
|---|---|---|---|---|
| P3B-01 | A ou K haut et sec (A-T-3, K-4-4) | Toute la range, 25 % du pot | 62 % d'équité sur A-T-3 ; le payeur couche environ 44 % | V10 A |
| P3B-02 | Hauteur Dame (Q-8-4, Q-7-2) | Miser un peu moins d'une fois sur deux, demi-pot | Équité proche de 50/50 : le payeur a beaucoup de Dames (AQ, KQ, QJs, QTs). Vrai surtout si on 3-bet large : voir SOL-13 | V10 S1 A |
| P3B-03 | Bas et connecté (6-4-2) | Checker environ trois fois sur quatre ; sinon deux tiers du pot | Le payeur a les brelans 66 et 44 ; le 3-bettor a les grosses overpaires. Vrai surtout si on 3-bet large : voir SOL-13 | V10 S1 A |
| P3B-04 | Monocolore peu connecté (T-6-2) | Presque toute la range, 15 % du pot | Une main assortie du payeur a une couleur ou rien | V10 A |
| P3B-05 | J-T-6 avec tirage couleur, 40 BB | Le tapis direct existe (KK, QQ, AJ, AQ, AK) | Il fait coucher KQ et AT, qui ont beaucoup d'équité | V10 A |

| ID | Règle | Src |
|---|---|---|
| P3B-06 | Q-8-4 : miser les meilleures Dames et overpaires, bluffer A2s et A3s, checker 77, JJ, A8 | V10 A |
| P3B-07 | Q-8-4 : miser petit y est une erreur, car le payeur ne couche alors qu'environ 13 % et peut relancer très souvent | V10 A |
| P3B-08 | 6-4-2 : value avec TT à QQ, garder quelques AA en check, checker surtout AK, AJ, KQ | V10 A |
| P3B-09 | Avant de bluffer : « si on me relance, est-ce facile ? » Si non, préférer une autre main | V10 A |
| P3B-10 | JJ ou QQ sur A-T-3, après mise et check-raise : coucher le plus souvent | V10 A |

**Quand on a payé le 3-bet :**

| ID | Flop | Règle | Src |
|---|---|---|---|
| P3B-11 | A-T-3 face à 25 % | Coucher 99 et moins : deux outs et beaucoup de turns difficiles. Garder les T, les As et les ventraux | V10 A |
| P3B-12 | Q-8-4 face à 25 % | Presque ne rien coucher et relancer souvent, QJ compris | V10 A |
| P3B-13 | 6-4-2 face à deux tiers du pot | Tapis avec 65s, 55 et les tirages couleur sans As (QTs, JTs). Payer avec les tirages à l'As | V10 A |
| P3B-14 | 6-4-2 | 77 et 88 sont proches entre fold et tapis ; tapis si l'adversaire mise trop souvent | V10 A |

| ID | Exploitation | Src |
|---|---|---|
| P3B-15 | Contre un joueur qui ne continue que s'il a touché : petite mise en bluff, grosse mise en value | V10 A |

---

## 9C. Miser la turn (second barrel, en position)

Repères V9 : on a misé le flop, l'adversaire a payé, on est en position, 25-40 BB.

### 9C.1 Le principe (ID TRN-01)

Au flop, on mise souvent grâce à l'avantage de range. Après un call, l'adversaire a couché ses mains nulles et les équités se rapprochent. À la turn, on mise donc surtout grâce à l'avantage de **nuts** : moins souvent, plus cher, avec une range polarisée. (V9 A)

### 9C.2 Fréquence et taille selon la carte

| ID | Turn | Fréquence | Taille | Exemple | Src |
|---|---|---|---|---|---|
| TRN-02 | Sans effet | Moyenne | Grosse, 67 à 100 % (85 % est un bon choix unique) | K-T-4 puis 2 | V9 A |
| TRN-03 | Qui termine des tirages | Moyenne ou basse | Un peu plus petite, environ 60-67 % ou moins | K-T-4 puis Q | V9 A |
| TRN-04 | Overcard sur flop bas | Très élevée | Grosse | 9-6-2 puis Q, J ou K ; T-7-4 puis A | V9 A |
| TRN-05 | As quand on a déjà un gros avantage | Très élevée | Un peu plus petite | K-T-4 puis A | V9 A |
| TRN-06 | Qui favorise l'adversaire (paire basse) | Réduite | Polarisée | T-7-4 puis 4 | V9 A |

### 9C.3 Choisir ses bluffs

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| TRN-07 | À 40 BB et moins, bluffer surtout avec peu d'équité | On ne perd rien si on prend un tapis | V9 A |
| TRN-08 | Checker derrière les tirages moyens et bons (QJ sur K-T-4-2) | On voit la river gratuitement ; miser puis coucher gâche 25 à 45 % d'équité. Nuance du calcul sur J-5-4-T : 76s et 86s checkent, mais KQ et les tirages couleur misent le plus souvent | V9 S1 A |
| TRN-09 | Ne pas tenir les cartes des mains qui se couchent (6, 7, 8, 9 sur J-5-4-T) | On veut que l'adversaire les ait | V9 A |
| TRN-10 | Bons bluffs : très petite carte + overcard (K2s, K3, Q3, A2), pires As dépareillés | Ils débloquent les folds et couchent facilement | V9 A |
| TRN-11 | Préférer les couleurs qui ne sont pas tirage au flop | Les mains à backdoor de l'adversaire se couchent davantage | V9 A |
| TRN-12 | Tenir la carte de la turn est utile : cela bloque les doubles paires | Moins de mains fortes en face | V9 A |
| TRN-13 | Range serrée (début de parole) : prendre ses petites paires comme bluffs | On n'a pas assez de déchets | V9 A |
| TRN-14 | Si on mise trop à la turn, on arrive à la river avec trop de bluffs | Les fréquences se contrôlent dès la turn | V9 A |

### 9C.4 Ajuster

| ID | Adversaire | Ajustement | Src |
|---|---|---|---|
| TRN-15 | Fait souvent tapis en check-raise | Plus polarisé, checker ses tirages | V9 A |
| TRN-16 | Ne fait jamais tapis en check-raise | Miser ses tirages coûte moins cher | V9 A |
| TRN-17 | N'attaque jamais en premier sur les turns qui lui sont favorables | Se méfier de ses checks : garder environ 50 à 65 % de sa fréquence habituelle | V9 B |

---

## 9D. Payer à la river (bluff-catch)

Source : V11, complétée par V5 et V14.

### 9D.1 Méthode (ID RIV-01)

1. **Ma main** : bat-elle des mains de value ? Si non, c'est un bluff-catcher.
2. **La cote** : quelle équité me faut-il ? (section 10)
3. **Son histoire** : quelles mains de value jouent ainsi depuis le préflop ? Quels tirages ratés ?
4. **Mes bloqueurs** : est-ce que je bloque sa value ? Est-ce que je bloque ses bluffs ?
5. **Le joueur** : bluffe-t-il vraiment ici ?

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| RIV-02 | Le meilleur bluff-catcher bloque la value et ne bloque pas les bluffs | Il change la proportion de bluffs en face | V11 A |
| RIV-03 | La force absolue compte peu entre bluff-catchers | Tous perdent contre la value et battent les bluffs | V11 A |
| RIV-04 | Vérifier que la main bat réellement les bluffs probables | Un bluff avec AK bat AQ | V11 A |
| RIV-05 | Toujours payer avec le haut de sa range | Sinon l'adversaire peut bluffer toutes ses mains | V11 A |
| RIV-06 | Contre un joueur passif qui mise gros, coucher ses bluff-catchers | Il n'a presque que de la value | V14 A |
| RIV-07 | Miser pour la value quand les tirages ratent et que des mains moins bonnes paient | C'est la river la plus rentable | V13 V14 A |
| RIV-08 | Ne pas bluffer une main qui gagne parfois à l'abattage | On perd la part de pot qu'on gagnait gratuitement | V14 A |

**Exemple V11 :** pot 3-bet, CO avec AQo contre SB, flop 8-6-2 checké, grosse mise à la turn, tapis à la river J. AQ paie car elle bloque AA, QQ et A8s. AK, pourtant plus forte, se couche : elle bloque surtout les bluffs en Kx. 65s est un excellent call : elle bloque 66 et aucun bluff.

---

## 9E. Pots 3-bet hors de position

Sources V25 (Winamax, _WINDA) et V34 (Jonathan Little). Situation type : SB contre bouton.

### 9E.1 Avant le flop

| ID | Règle | Pourquoi ou chiffres | Src |
|---|---|---|---|
| P3O-01 | Hors de position, 3-bet à 4 fois l'ouverture ; en position, 3 fois | Contre 3x, il aurait 2 contre 1 et la position : il paie tout | V34 A |
| P3O-02 | Plus on est profond, plus la taille monte ; à tapis court, elle baisse |  | V25 A |
| P3O-03 | À 40 BB, se polariser : éviter de 3-bet des mains qu'un tapis mettrait mal | A8o est un bon bluff : un As bloqueur, et un fold facile | V25 A |
| P3O-04 | Doser les bluffs dépareillés | 12 combinaisons par main : A8o seule pèse autant que AA et KK réunis | V25 A |
| P3O-05 | Vers 35 BB et moins, préférer les bloqueurs aux connecteurs | L'adversaire fait tapis ou couche, il ne paie presque plus | V34 A |
| P3O-06 | Contre un joueur très serré, ne pas bluffer. Contre une station, 3-bet ses meilleures mains sans bluff |  | V34 A |
| P3O-07 | À petite limite, un 3-bet contre une ouverture de début de parole est surtout de la valeur | Défendre serré, presque uniquement avec de l'assorti | V25 A |

### 9E.2 Au flop

| ID | Règle | Pourquoi ou chiffres | Src |
|---|---|---|---|
| P3O-08 | Se demander d'abord : flop sec ou connecté ? Qui a l'avantage de range ? | La réponse fixe la fréquence, puis la taille | V25 A |
| P3O-09 | Flop sec et favorable (K-7-7, K-9-3 dépareillés) : petite mise, un quart du pot, avec toute la range | On fait coucher des mains qui avaient de l'équité | V25 A |
| P3O-10 | Flop connecté (Q-9-4 avec tirage couleur) : grosse mise avec une partie, checker le reste | Bonnes dames, AA, KK et gros tirages misent. JJ, A9, dames faibles checkent | V25 A |
| P3O-11 | Miser gros avec des mains qui supportent une relance, ou qui se couchent sans regret | Éviter les mains qui détestent être relancées | V25 A |
| P3O-12 | Flop bas et connecté (7-5-3) : prudence, il a tous les brelans | Petite mise large seulement contre un joueur qui check-raise peu | V25 A |
| P3O-13 | Ne jamais miser 100 % par réflexe | Sur Q-J-3 ou J-T-3, checker presque tout est normal | V34 A |
| P3O-14 | Flop très dynamique (J-T-6 avec tirage couleur) : la mise de deux fois le pot, voire le tapis, existe | Cité comme jeu théorique, pas comme habitude à prendre | V25 B |

### 9E.3 Turn et river

| ID | Règle | Pourquoi ou chiffres | Src |
|---|---|---|---|
| P3O-15 | Turn blanche après petite mise : miser encore avec les bluffs qui bloquent ses bonnes mains | Il couche ses paires basses et ses flottes | V25 A |
| P3O-16 | Choisir la taille qui permet de finir à tapis avec la même proportion à la river | Avec 40 BB derrière, la moitié du pot est la bonne taille (GEO-01) | V25 A |
| P3O-17 | Un As à la turn favorise le 3-bettor : miser environ deux tiers avec presque tout | Sa range contient proportionnellement plus d'As | V25 A |
| P3O-18 | Ne pas bluffer les mains déjà devant ses flottes | AT sur K-7-7-x bat les mains qu'on ferait coucher | V25 A |
| P3O-19 | Turn qui complète la couleur : checker aussi des mains fortes, surtout AA | Sinon, checker veut dire abandonner, et il bluffe sans risque | V25 A |
| P3O-20 | Répartir les overpaires entre mise et check à la turn | Si seules AK et AQ checkent, on devient transparent | V34 A |
| P3O-21 | River : tapis ou abandon, selon le bloqueur | Bluffer la couleur ratée avec une carte qui bloque ses couleurs, sinon s'arrêter | V25 A |
| P3O-22 | Après un check turn, payer avec une paire qui ne bloque pas ses bluffs | A8 sur K-9-3-8 : bloque deux paires, laisse QJ et QT bluffer | V25 A |

---

## 9F. Turn après un flop checké

### 9F.1 Hors de position : miser le premier (probe)

Source V24, exemples à 40 BB.

| ID | Règle | Pourquoi ou chiffres | Src |
|---|---|---|---|
| PRB-01 | Juger d'abord le flop, puis la turn. Les deux notes donnent la fréquence | Mauvais et mauvais : 0 %. Bon et bon : presque 100 % | V24 A |
| PRB-02 | Taille : grosse quand on a plus de jeux très forts, petite quand on a surtout plus de paires | Les deux peuvent coexister sur la même turn | V24 A |
| PRB-03 | Un As dépareillé à la turn : checker toute la range sur les flops bas et moyens | Il a gardé ses As en checkant | V24 A |
| PRB-04 | Bluffer avec de l'équité, pas avec une main vide | Quintes, couleurs, puis overcard avec une carte de la couleur | V24 A |
| PRB-05 | Plus on doit miser souvent, plus on accepte des bluffs moyens |  | V24 A |
| PRB-06 | Quand on checke beaucoup, check-raiser davantage | Les fortes mains sont restées dans le check | V24 A |
| PRB-07 | À 25 BB, miser plus et plus gros. À 80 BB, miser moins et plus petit | Court, on peut finir à tapis à la river sans craindre la dernière carte | V24 A |

| Flop (BB contre ouvreur) | Équité de la BB | Mauvaise turn | Turn moyenne | Bonne turn |
|---|---|---|---|---|
| A-J-5, contre UTG | 33 % | T : 0 % | 6 : quelques grosses mises | 2 : 20 à 30 %, grosse taille |
| 9-6-4, contre LJ | environ 44 % | As : 0 % | Carte qui double : pot ou check | 2, 3, 8 : souvent, surtout gros |
| 7-4-3, contre HJ | 47 % | As : 0 % | 9 : souvent | 5 ou 6 : presque 100 % |

### 9F.2 En position : le c-bet différé

Source V23 (cash 100 BB, utile pour la logique).

| ID | Règle | Pourquoi ou chiffres | Src |
|---|---|---|---|
| DLY-01 | Une seule taille suffit : deux tiers du pot. Fréquence moyenne : environ 40 % |  | V23 A |
| DLY-02 | Flop bas : différer moins souvent. Flop haut : plus souvent | 9-5-2 puis 8, contre la SB : 24 %. A-Q-9 puis As : 45 % | V23 A |
| DLY-03 | Un Roi à la turn est meilleur qu'un As | Contre un Roi, il paie encore avec ses As. Sur un As, il n'a plus grand-chose pour payer | V23 A |
| DLY-04 | Miser les top paires fortes, checker les faibles | Checker aussi celles qui bloquent ses calls, comme A7 et A8 sur A-Q-9-6 | V23 A |
| DLY-05 | AA sur flop bas checke encore souvent la turn | Miser AA trop systématiquement est une erreur fréquente | V23 A |
| DLY-06 | Bluffer avec des mains sans valeur à l'abattage, même sans équité | Petits connecteurs assortis, broadways faibles. Mieux vaut le faire à la turn qu'à la river | V23 A |
| DLY-07 | Il mise trop souvent la turn : son check est faible, différer davantage |  | V23 A |
| DLY-08 | Il mise trop rarement la turn : il piège, différer beaucoup moins | 37 % descend à 17 % dans l'exemple | V23 A |
| DLY-09 | Il mise toujours ses bonnes mains : différer presque tout | La fréquence monte vers 85 %. **Cas courant chez un joueur récréatif** | V23 A |

---

## 9G. Tailles de mise à la river

Sources V21 et V22 (GTO Wizard). Complète 9D, qui traite des calls.

### 9G.1 La petite mise hors de position (block bet)

| ID | Règle | Pourquoi ou chiffres | Src |
|---|---|---|---|
| RVS-01 | Petite mise de 10 à 35 % du pot, **seulement hors de position** | En position, checker derrière donne l'abattage gratuit, sans risque de relance | V21 A |
| RVS-02 | La chercher quand peu d'argent est entré dans le pot | Une rue checkée, ou une seule petite mise : les ranges restent mélangées | V21 A |
| RVS-03 | Les bons signes : j'ai peu de mains nulles, il en a beaucoup, et un tirage vient de rentrer | Ses mains à 10-25 % d'équité ne savent pas quoi faire | V21 A |
| RVS-04 | 10 % du pot vise ses hauteurs As. 33 % vise ses petites paires | Choisir la taille selon la main qu'on veut faire payer | V21 A |
| RVS-05 | La miser surtout avec des mains assez bonnes, rarement en bluff | Il couche trop rarement contre cette taille | V21 A |
| RVS-06 | Contre un bon joueur, y mettre aussi quelques mains très fortes | Sinon il relance tout. Et si un adversaire ne le fait jamais, relancer ses petites mises en bluff | V21 V22 A |

### 9G.2 Choisir sa taille contre un joueur passif

| ID | Règle | Pourquoi ou chiffres | Src |
|---|---|---|---|
| RVS-07 | Il ne relance presque jamais : mettre toutes ses mains très fortes dans la **grosse** mise | On attendrait en vain une relance pour finir à tapis | V22 A |
| RVS-08 | Il ne relance presque jamais : faire la petite mise avec toutes les top paires, et plus fin encore | Aucun risque de se faire sortir du coup | V22 A |
| RVS-09 | Brelans et deux paires sur un tableau dangereux : grosse mise directe | Trop faibles pour payer une relance, trop forts pour une petite mise | V22 A |
| RVS-10 | Mise du pot : deux tiers de value, un tiers de bluffs | Au-delà, un bon joueur paie tout | V22 A |
| RVS-11 | Il couche trop : bluffer tout. Il paie trop : ne plus bluffer | Contre un joueur déséquilibré, une des deux actions est toujours meilleure | V22 A |
| RVS-12 | Abandonner d'abord AK et AQ, bluffer les mains qui perdent contre tout | Les premières gagnent parfois à l'abattage | V22 A |

### 9G.3 Face à une grosse mise

| ID | Règle | Pourquoi ou chiffres | Src |
|---|---|---|---|
| RVS-13 | Compter ses bluffs **naturels** : les tirages ratés | C'est la question la plus utile à la river | V22 A |
| RVS-14 | Aucun tirage raté possible : coucher presque tous les bluff-catchers | Il devrait transformer des petites paires en bluff, et presque personne ne le fait | V22 A |
| RVS-15 | Beaucoup de tirages ratés : payer plus large | Il oublie d'en abandonner assez | V22 A |
| RVS-16 | Petit écart à la théorie : une simple impression suffit. Gros écart : il faut une vraie preuve | Se tromper coûte alors 50 BB et non 1 | V22 A |

**À appliquer dans tes parties :** tes adversaires couchent 29 % du temps face à une petite mise à la river et 56 % face à une mise moyenne (ADV-06, ADV-07). Donc petite mise pour faire payer une paire, grosse mise avec les monstres, et bluff à 60 % du pot.

---

## 9H. Expresso après le flop : conseils des vidéos

Sources V32 et V33 (Kill Tilt, « Les bases en Expresso » 4 et 5, 2019). Elles donnent la logique, et 14D et 14E les fréquences.

### 9H.1 Méthode

| ID | Règle | Pourquoi ou chiffres | Src |
|---|---|---|---|
| XPO-01 | Se poser cinq questions au flop : sa range, ma range, ma main dans cette range, le nombre de mises que je veux me faire payer, les cartes qui gâchent tout |  | V32 A |
| XPO-02 | Prévoir la turn et la river avant de miser le flop | Une main à une seule mise de value checke plus souvent | V32 V33 A |
| XPO-03 | Contre un joueur récréatif, jouer **sa main contre une partie de sa range** | Chaque taille ou chaque check correspond souvent à un type de main précis | V32 A |
| XPO-04 | Noter ce qu'il montre à l'abattage, même quand on n'est pas dans le coup | Un petit call pour voir peut rapporter plus tard | V32 V33 A |

### 9H.2 À trois joueurs, 25 BB, bouton ouvreur

| ID | Règle | Pourquoi ou chiffres | Src |
|---|---|---|---|
| XPO-05 | Q-J-4 contre les deux blindes : peu de bluffs, range polarisée | Une SB qui paie a surtout des broadways et des paires : elle a presque toujours touché | V32 A |
| XPO-06 | SB qui paie avec n'importe quoi : c-bet bien plus souvent | Sa range rate plus de flops | V32 A |
| XPO-07 | Sur J-T-2, prendre la value tout de suite | 9, Dame et Roi à la turn coupent l'action | V32 A |
| XPO-08 | K-7-7 contre un joueur qui couche tout : miser toutes les mains faibles, checker les monstres |  | V32 A |
| XPO-09 | K-7-7 contre un joueur qui paie tout une fois : miser le flop **et** la turn sur les cartes basses | Il lâche ses hauteurs à la deuxième mise | V32 A |
| XPO-10 | Contre un maniaque, checker derrière des mains fortes comme un brelan | On gagne l'argent de ses mains faibles, qui auraient couché | V32 A |
| XPO-11 | QQ-JJ sur K-7-7 peuvent checker | Peu de cartes les font perdre, et il peut toucher une paire | V32 A |

### 9H.3 Exemple complet : pot limpé, 15 BB, en position, flop 9-7-2 sans tirage

Fréquence de mise : environ 50 % (V33).

| Main | Action | Raison |
|---|---|---|
| Deux paires et mieux, bons 9 | Miser | Deux à trois mises de value |
| 9 faibles (93 à 95) | Checker | Garde des top paires dans le check et évite de perdre trois mises |
| Meilleurs 7 (A7, K7, 7 assortis avec backdoor) | Miser | Value, et deux paires possibles à la turn |
| 7 faibles | Checker | |
| 33 à 66, 88 | Checker | Peu de value |
| A2, K2 | Miser | Protection, et bonnes turns |
| Tirages (T8, 86, J8) | Miser, surtout contre un joueur passif | Beaucoup d'équité |
| 83, 63, 53, 54, 64 | Miser en bluff | Aucune valeur à l'abattage, fold facile |
| Hauteur As ou Roi | Checker le plus souvent | Gagne parfois à l'abattage |

| ID | Règle | Pourquoi ou chiffres | Src |
|---|---|---|---|
| XPO-12 | Hors de position, face à un c-bet automatique : ne pas coucher trop de mains avec overcards et backdoors | C'est la première correction à faire (voir MOI-01) | V33 A |
| XPO-13 | Ne pas miser le premier au flop sans raison précise | « Un peu de value, un peu de protection » n'en est pas une | V33 A |
| XPO-14 | Contre un joueur passif qui couche souvent, le c-bet systématique reste bon | Le défaut de cette stratégie n'apparaît qu'à la turn, contre un joueur qui paie | V33 A |

---

## 9I. Lire sa main, puis choisir sa taille

Sources : V35 à V46, plus les abattages de mes propres adversaires (M1, M2). Deux questions, toujours dans cet ordre : **qu'est-ce qu'il peut avoir ?** puis **avec quoi il me paie ?**

### 9I.1 La méthode, rue par rue

1. **Préflop.** Quelles mains jouent comme ça ? Retire celles qu'il aurait jouées autrement (exemple : ses as, s'il pousse toujours ses as).
2. **Flop.** Combien de ces mains ont touché ? Range-les en cinq tas : très fort, top paire, petite paire, tirage, rien.
3. **Son action.** Pour chaque tas, demande : « avec ça, est-ce qu'il aurait fait ça ? » Retire ou réduis le tas si la réponse est non.
4. **Nouvelle carte.** Quel tas elle améliore, chez lui et chez moi ?
5. **River.** Compte ce qui reste : combien de mains me battent, combien paient en étant moins bonnes, combien ont raté.
6. **Ma décision.** Je choisis le tas que je vise, puis la taille qui le fait payer ou se coucher.

Phrase à dire dans sa tête : « Il a fait ça, puis ça. Avec **telle main** il aurait plutôt fait **autre chose**. Il lui reste donc **ceci ou cela**. »

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| LIR-01 | Commencer la lecture avant le flop, pas à la river | Chaque action réduit la range. À la river il reste peu de mains, donc la décision devient plus simple | V36 V38 A |
| LIR-02 | Raisonner par tas de mains, pas par liste de combos | Une longue liste ne donne pas de décision. « Beaucoup de petites paires, très peu de fort » en donne une | V39 A |
| LIR-03 | Ne faire la lecture complète que quand elle change la décision | Sur un spot standard au flop, une idée vague suffit | V39 A |
| LIR-04 | Pencher du côté qui m'arrange le moins, puis vérifier si la décision tient | Si le call reste bon avec une range pessimiste, il l'est vraiment | V38 A |
| LIR-05 | Une main vue à l'abattage est un indice, deux fois la même chose est une vraie information | Un seul exemple ne prouve pas une habitude | V38 A |
| LIR-06 | Une main bizarre à l'abattage en annonce d'autres | S'il a bluffé avec 9 haut, il peut aussi le faire avec 8 haut ou 6 haut | V37 A |

### 9I.2 Ce que chaque action dit de sa main

| ID | Ce qu'il fait | Ce que ça dit | Attention | Src |
|---|---|---|---|---|
| LIR-07 | Il pousse souvent ses as avant le flop, et cette fois il a checké | Presque pas d'as chez lui | Vrai seulement s'il pousse d'habitude ces mains | V35 V36 A |
| LIR-08 | Il paie sans relancer sur un flop plein de tirages | Rarement deux paires ou un brelan : il aurait relancé pour se protéger | Sur un flop sec, il cache plus souvent ses grosses mains | V42 A |
| LIR-09 | Il paie une petite mise au flop | Presque tout reste possible : petite paire, tirage, hauteur as | La petite mise ne trie pas | V41 V42 A |
| LIR-10 | Il paie une grosse mise à la turn | Les mains vides sont parties. Il reste des paires et des tirages | | V35 V36 A |
| LIR-11 | Il mise cher au flop, puis checke la turn | Peu de très grosses mains. Souvent une paire moyenne ou un bluff abandonné | | V37 A |
| LIR-12 | **Il pouvait miser le flop en dernier et il a checké** | La top paire devient plus rare, sans disparaître | Voir 9I.5 | V39 A ; chiffres M1 M2 |
| LIR-13 | **Il parle en premier et il checke** | Presque aucune information : beaucoup de joueurs checkent tout ici | Ne jamais conclure « il n'a pas top paire » sur ce seul check. S'il avait relancé avant le flop, son check cachait top paire ou mieux 5 fois sur 9 : trop peu de cas, mais méfiance | V36 A ; M1 M2 |
| LIR-14 | Il mise petit sur un flop dangereux | Souvent pas une main forte : il aurait misé cher pour se protéger | Tendance, pas certitude | V37 A |
| LIR-15 | Il relance au flop, puis remise la même somme ou moins à la turn | Moins souvent très fort | S'il augmente nettement, le croire | V44 A |
| LIR-16 | Il mise alors qu'un joueur derrière a l'air d'avoir un tirage | Une vraie main : un tirage aurait pris la carte gratuite | Pots à trois joueurs | V45 A |
| LIR-17 | Il checke deux fois, puis mise gros à la river | Contre un joueur faible, surtout de la valeur | L'inverse de l'idée courante « il représente quelque chose » | V39 A ; chiffres M1 M2 |

### 9I.3 Est-ce qu'il bluffe ?

Raconte son coup avec la main qu'il représente. **À chaque rue, est-ce que cette main aurait joué comme ça ?** Un seul « non » ne suffit pas. Deux « non » rendent le bluff probable, à condition qu'il ait des bluffs.

| ID | Question | Si oui | Src |
|---|---|---|---|
| LIR-18 | Est-ce que je bats au moins une main qu'il mise pour la valeur ? | Le call devient bien plus facile | V41 A |
| LIR-19 | Est-ce qu'il lui reste des bluffs naturels, comme un tirage raté ? | Le bluff est crédible. Si je dois chercher longtemps, je me couche | V37 V38 A |
| LIR-20 | Est-ce que je lui ai donné envie de bluffer, en checkant ou en misant petit ? | Il bluffe plus | V41 A |
| LIR-21 | Est-ce que sa range était large au départ ? | Plus de mains vides, donc plus de bluffs. Pot limpé, bataille de blindes, bouton | V40 V41 A |
| LIR-22 | Est-ce que la mise est énorme pour lui ? | Moins de bluffs. Les joueurs occasionnels bluffent rarement tout leur tapis | V41 A |
| LIR-23 | Est-ce qu'il a déjà passé deux rues à payer mes mises ? | Sa range est triée, il lui reste peu de bluffs | V40 A |

**Compter les cartes.** Quand une carte se répète sur le tableau, il en reste moins dans le paquet (calcul exact) :

| Tableau | 10 restants | Mains adverses avec un 10 |
|---|---|---|
| Un seul 10 | 3 | environ 13 % |
| Deux 10 | 2 | environ 9 % |
| Trois 10 | 1 | environ 4 % |

**Exemple complet.** Pot limpé, j'ai A♥6♣. Flop T♣6♦3♥, je checke, il checke derrière. Turn T♠, tout le monde checke. River T♥, il fait tapis.

- Avant toute action, il a le dernier 10 dans 4 % des cas.
- Il pouvait miser une paire de 10 au flop, et il ne l'a pas fait : ça tombe vers 2 %.
- Avec toutes les actions, l'outil l'estime autour de 3 %.
- Mais trois 10 sur le tableau donnent un full à **toute** paire. La vraie question n'est donc pas « a-t-il le 10 ? » mais « a-t-il une paire plus grosse que mes 6 ? ». Il y en a peu : le call est bon, avec environ 87 % contre la range estimée.

### 9I.4 Choisir ma taille : qui paie quoi ?

Avant de miser, je finis la phrase : « **Je mise tant parce que je veux que … paie** » ou « **… se couche** ». Si je ne trouve pas la fin, je checke.

| ID | Situation | Taille | Pourquoi | Src |
|---|---|---|---|---|
| TAI-01 | J'ai une grosse main et il a surtout des mains qui paient tout, comme un brelan | Très grosse, jusqu'au tapis | Il paie pareil à 7 BB qu'à 5 BB : la petite mise perd la différence | V35 A |
| TAI-02 | J'ai une bonne main et il a surtout des petites paires | Moyenne ou petite | Une grosse mise fait fuir exactement ce que je bats | V42 V43 A |
| TAI-03 | J'ai une main moyenne à la river | Petite mise ou check | Si seules de meilleures mains paient, la mise ne sert à rien | V43 A |
| TAI-04 | Il lui reste des tirages (flop, turn) | Grosse, tout de suite | Un tirage paie cher avant la river et plus rien après | V35 V43 A |
| TAI-05 | Les tirages ont raté à la river | Viser ses paires, pas ses tirages | Les tirages ratés se couchent à toutes les tailles | V35 A |
| TAI-06 | Je bluffe | La plus petite taille qui fait coucher le tas visé | Miser plus ne fait pas coucher davantage ce qui se couche déjà | V36 V42 A |
| TAI-07 | Je bluffe et il a surtout des mains très fortes | Pas de bluff | Aucune taille ne marche | V42 A |
| TAI-08 | Une carte arrive qui m'aide et le gêne (un roi quand je limpe tout et qu'il aurait poussé ses rois) | Bluff plus souvent | Elle abîme ses petites paires et j'ai plus de rois que lui | V36 A |
| TAI-09 | Contre un joueur occasionnel : la même carte | Rester simple, il regarde surtout ses propres cartes | Représenter une main ne marche que s'il y pense | V36 V37 A |
| TAI-10 | J'ai le jeu maximum et il ne peut pas avoir une grosse main | Je peux aussi checker une fois | Je lui laisse toucher une paire ou tenter un bluff, puis je mise la river | V37 A |
| TAI-11 | Je mise la turn en bluff | Prévoir la river avant de miser | S'il paie la turn avec des paires fragiles, il faut souvent une deuxième mise pour les faire coucher | V37 A |

### 9I.5 Vérifié sur mes adversaires

Mains vues à l'abattage, coups à deux joueurs après le flop, tirés de 7 944 mains d'Expresso Winamax et Betclic. **Biais :** on ne voit que les mains allées au bout. Une top paire misée qui m'a fait coucher n'apparaît pas.

| Ce qu'il fait | Cas | Top paire ou mieux | Paire plus petite | Tirage | Hauteur as ou rien |
|---|---|---|---|---|---|
| Pot limpé, je checke le flop, il checke derrière | 110 | **8 %** | 9 % | 2 % | 81 % |
| Il parle en premier au flop et checke | 213 | **16 %** | 21 % | 7 % | 56 % |
| Il relance au flop | 73 | **60 %** | 14 % | 10 % | 16 % |
| Il relance à la turn | 21 | **67 %** | 33 % | 0 % | 0 % |
| Il relance à la river | 26 | **81 %** | 12 % | 0 % | 8 % |
| Il mise la river et je paie | 82 | **56 %** | 33 % | 0 % | 11 % |
| Pareil, sans avoir misé ni relancé au flop et à la turn | 40 | **60 %** | 22 % | 0 % | 18 % |

Ce qu'il a quand il paie :

| Ma mise | Cas | Top paire ou mieux | Paire plus petite | Tirage | Hauteur as ou rien |
|---|---|---|---|---|---|
| Flop, 40 % du pot ou moins | 77 | 17 % | 25 % | 16 % | **43 %** |
| Flop, 41 à 80 % | 124 | 32 % | 35 % | 11 % | 22 % |
| Flop, plus de 80 % | 55 | 36 % | 27 % | 16 % | 20 % |
| River, 40 % ou moins | 38 | 24 % | **61 %** | 0 % | 16 % |
| River, 41 à 80 % | 52 | 29 % | 44 % | 0 % | 27 % |
| River, plus de 80 % | 20 | **70 %** | 25 % | 0 % | 5 % |

| ID | À retenir | Src |
|---|---|---|
| LIR-24 | « Il n'a pas misé le flop, donc il n'a pas top paire » est souvent vrai, jamais sûr. S'il a checké **derrière moi**, je peux presque l'écarter. S'il a checké **en premier**, non : une fois sur six il l'avait | M1 M2 A |
| LIR-25 | Un joueur passif qui se réveille à la river a une vraie main 6 fois sur 10. Dans la moitié de ces cas, il l'a touchée après le flop : regarder ce que la turn et la river ont changé | M1 M2 A |
| LIR-26 | Leurs relances sont honnêtes, et de plus en plus à chaque rue. À la river, je me couche avec une seule paire, sauf très bonne cote | M1 M2 A |
| LIR-27 | Une petite mise au flop se fait payer 4 fois sur 10 par une main vide. C'est bon pour ma valeur, mauvais pour mes bluffs | M1 M2 A |
| LIR-28 | À la river, une petite mise vise ses petites paires, une grosse mise vise ses top paires et mieux. Je choisis selon ce que je bats | M1 M2 A |

Les lignes à moins de 40 cas donnent une direction, pas un chiffre précis.

### 9I.6 L'outil

`outils/lecture.py` applique cette méthode : il part d'une range préflop, la resserre à chaque action, puis compare les tailles de mise selon ce qui paie.

```
python3 outils/lecture.py --moi "Tc Qh" --range "77-22,A9s-A2s,..." --board "Ac Ks Jd Td Ad" \
  --ligne "flop paie .5, turn paie .65" --pot 13.8 --tapis 17.6
```

Ses poids sont des estimations. Contrôle au flop, sur des mains au hasard : il prévoit 32 % de folds face à une mise d'un tiers et 49 % face à 60 % du pot. J'ai mesuré 35 % et 51 % (ADV-06, ADV-07). Il ignore les relances et les mises des rues suivantes : pour une stratégie équilibrée, utiliser le solveur.

---

## 9J. Raisonnements de pros à copier

Chaque ligne suit le même chemin : action, déduction, décision. Reformulé.

| ID | Situation | Ce qu'il en déduit | Sa décision | Src |
|---|---|---|---|---|
| RAI-01 | SB limpe avec 97, BB checke. Flop A-J-8, mise payée. Turn 10 : quinte | La BB pousse ses as avant le flop, donc presque pas d'as. Il lui reste des valets, des 8 et des tirages, qui paient presque tous | Mise chère à la turn | V35 A |
| RAI-02 | Même main, river J | Les valets sont maintenant des brelans et paient tout. Les 8 et les tirages ratés se couchent à toute taille | Tapis : seule la taille contre les valets compte | V35 A |
| RAI-03 | Tête-à-tête, 9 BB, bouton limpe J9. Flop A-8-4, petite mise payée, turn K | La BB n'a presque ni as ni roi : elle les aurait poussés. Il lui reste des 8, des 4 et des petits tirages | Deuxième mise en bluff, à une taille qui fait coucher les 4 | V36 A |
| RAI-04 | SB a Q8, check au flop. La BB mise 2,6 BB, checke la turn J, puis mise presque tout sur la river A | S'il avait un roi, il aurait misé la turn. Les deux paires auraient misé avant. Il reste très peu de quintes | Payé avec une petite paire. En face : hauteur 9 | V37 A |
| RAI-05 | Bouton Q9, petite relance de la BB, flop 9-7-4, elle checke | Elle a surtout de grosses cartes : elles ont raté ce flop. Sur un flop avec une dame, ce serait l'inverse | Mise un tiers du pot pour faire payer ces grosses cartes | V37 A |
| RAI-06 | Bouton A3 sur K-T-6, petite mise payée. Turn J | Il n'a ni deux paires ni très bon roi : il aurait relancé. Le valet aide plus le bouton | Deuxième mise en bluff, avec des cartes qui améliorent encore | V37 A |
| RAI-07 | Bouton J7 sur 8-9-T après une petite mise adverse : quinte à la turn | Une petite mise sur ce flop annonce rarement une main forte. Deux mises seront difficiles à faire payer | Check derrière, puis mise à la river | V37 A |
| RAI-08 | Petite paire. Il mise la turn, puis deux fois le pot à la river | Les tirages logiques sont bloqués par ma main. Il faudrait trouver des bluffs rares | Fold | V37 A |
| RAI-09 | 98 sur 9-6-3. Il mise les trois rues, la dernière aux trois quarts du pot | Il faut 30 %. Il a environ 109 combos de valeur, il en faut donc près de 47 en bluff. QJ, QT et JT ratés en font déjà 36, plus les autres tirages | Call, même en perdant plus d'une fois sur deux | V38 A |
| RAI-10 | KK sur T-7-4 avec tirages, payé deux fois, river 8 | Il lui reste beaucoup de 10 et de 7. Peu de mains me battent | Tapis pour la valeur | V43 A |
| RAI-11 | KK sur Q-8-6, turn qui complète une couleur | Si je mise, peu de mains moins bonnes paient | Check à la turn, puis mise moyenne à la river s'il checke encore | V43 A |
| RAI-12 | Même coup : il relance à tapis sur ma mise à la river | Le calcul théorique paie, car il suppose des bluffs que peu de joueurs font | Fold contre un joueur normal | V43 A |

**Quand la lecture se trompe.** Dans V45, le coach écarte presque un valet chez la SB, car elle n'a pas relancé avec sur un flop J-J-9. Elle montre J3. Dans une autre main (V46), il écarte KJ, que les deux adversaires avaient. Leçon : on **réduit** un tas, on ne le supprime jamais, surtout contre un joueur occasionnel.

---

## 9K. Bloqueurs et débloqueurs

Sources : V47 à V59, le solveur (S4) et les charts, comptés combo par combo avec `outils/bloqueurs.py`.

**Bloquer** : mes cartes enlèvent des mains à l'adversaire. **Débloquer** : mes cartes lui laissent toutes ses mains d'un certain type. Aucune carte n'est bonne ou mauvaise en soi : tout dépend de ce que je veux qu'il ait.

### 9K.1 La méthode en quatre questions

1. **Qu'est-ce que je veux ?** Qu'il se couche, qu'il paie, ou qu'il soit en bluff.
2. **Quelles mains a-t-il vraiment ici ?** Une main sortie de sa range ne se bloque pas.
3. **Lesquelles mes deux cartes enlèvent-elles ?** Compter les combos des deux côtés.
4. **Est-ce que ça suffit pour changer d'avis ?** Seulement si deux actions se valent presque.

| Je veux | Mes cartes doivent bloquer | Mes cartes doivent laisser |
|---|---|---|
| Bluffer | Les mains qui paient | Les mains qui se couchent |
| Payer un bluff possible | Ses mains de valeur | Ses bluffs, surtout les tirages ratés |
| Être payé avec une bonne main | Rien d'utile, si possible | Les mains moins bonnes qui paient |

**Compter vite [Calcul]**

| Sa main | Sans bloqueur | J'ai une de ces cartes | J'ai les deux |
|---|---|---|---|
| Une paire (AA) | 6 | 3 | 1 si j'ai la même paire |
| Non assortie (AKo) | 12 | 9 | 7 si mes deux cartes sont dépareillées |
| Assortie (AKs) | 4 | 3 | 2 si mes deux cartes sont dépareillées |
| Les deux ensemble (AK) | 16 | 12 | 9 |

### 9K.2 Règles générales

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| BLQ-01 | Un bloqueur ne compte que s'il touche des mains que l'adversaire peut avoir après toutes ses actions | S'il a seulement payé avant le flop, il a rarement AA : mon as n'y bloque presque rien | V50 V55 A |
| BLQ-02 | Regarder les deux côtés : ce que j'enlève à ses calls **et** à ses folds | Une même carte peut bloquer une top paire et trois tirages ratés | V55 A |
| BLQ-03 | Pour bluffer, bloquer les calls et débloquer les folds | Il se couche plus souvent | V47 V50 V56 A |
| BLQ-04 | Pour payer, débloquer ses bluffs passe avant bloquer sa valeur | Les bluffs sont moins nombreux : en enlever un pèse plus lourd | V47 V58 A |
| BLQ-05 | Plus sa range est étroite, plus un bloqueur compte : 4-bet, river, pot déjà gros | Enlever 3 combos sur 20 change tout, 3 sur 300 rien | V51 V55 V56 A |
| BLQ-06 | Au flop dans un pot relancé une fois, décider d'abord avec la force, l'équité et la position | Les ranges sont trop larges | V51 V56 A |
| BLQ-07 | Le bloqueur départage, il ne décide pas. L'utiliser en dernier | Il déplace le gain de peu, sauf range très étroite | V51 V57 A |
| BLQ-08 | La tendance du joueur passe avant. S'il ne bluffe pas, je me couche même avec le bloqueur parfait. S'il ne se couche pas, je ne bluffe pas | Dans une simulation, 1 à 2 points de bluffs en trop suffisent à rendre payants presque tous les calls limites | V56 V57 A |
| BLQ-09 | Avoir **deux** mauvais bloqueurs est bien pire que d'en avoir un | Un seul se pardonne parfois, faute de meilleurs bluffs | V56 A ; S4 |

### 9K.3 Avant le flop : pourquoi K8 plutôt que K9

**L'idée.** Le bouton ouvre. Je cherche une main pour 3-bet en bluff. Une bonne candidate a une grosse carte qui bloque ce qui continue (AK, KQ, KK) et une petite carte absente des mains qu'il va coucher (Q9, J9, T9, K9).

**Le compte exact, bouton à 25 BB, je fais tapis [Calcul]**

| Ma main | Il se couche, charts contre un récréatif | Il se couche, charts contre un bon joueur |
|---|---|---|
| Sans bloqueur | 75,8 % | 68,1 % |
| A8o | 77,5 % | 69,8 % |
| A5s | 77,2 % | 69,7 % |
| K8o | 76,1 % | 68,6 % |
| Q8o | 76,1 % | 68,4 % |
| K9o | 75,5 % | 67,9 % |
| Q9o | 75,6 % | 67,7 % |
| T9s | 74,9 % | 67,0 % |

**Ce que ça dit.** Le sens est bon : K8 fait plus coucher que K9, et Q8 plus que Q9. Mais l'écart est de 0,5 à 0,7 point. **L'as** est le seul gros bloqueur : environ 1,5 point.

**Le piège.** Pour un tapis avec K8s ou K9s en BB à 25 BB contre un bon joueur, le bloqueur rapporte environ 0,08 BB à K8s. Mais K9s gagne plus souvent quand il est payé, ce qui vaut environ 0,26 BB. Le tapis de K9s rapporte donc **plus** (+0,59 contre +0,40 BB). Si la chart pousse K8s et paie avec K9s, c'est surtout parce que **K9s est assez bon pour payer**. K8s l'est moins : il ne perd rien à devenir un bluff.

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| BLQ-10 | Prendre comme bluffs les mains **juste sous** celles qui paient bien, avec un As ou un Roi | Elles ne gâchent pas un bon call, et elles bloquent | V48 A ; charts |
| BLQ-11 | Entre deux mains voisines, préférer celle dont la petite carte n'est pas dans ses folds : K8 ou K7 plutôt que K9, Q8 plutôt que Q9 | 0,5 à 0,7 point de folds en plus. Sert à départager, rien de plus | Calcul ; V48 A |
| BLQ-12 | L'As est le meilleur bloqueur avant le flop : AA passe de 6 à 3 combos, AK de 16 à 12 | Presque tout ce qui continue contient un As | V48 V52 V53 V54 A |
| BLQ-13 | A5s et A4s sont les meilleurs bluffs de 4-bet : l'As bloque, le 5 ne gêne aucun fold, et la main fait quinte ou couleur | Trois qualités à la fois. Contre AA-QQ et AK, A5s bloque environ un cinquième des combos | V48 V56 V59 A |
| BLQ-14 | Éviter QJ, JT et T9 en 4-bet bluff | Elles n'enlèvent rien à AA, KK, AK, et prennent des mains qu'il aurait couchées | V56 V59 A |
| BLQ-15 | Un bloqueur ne transforme pas un fold en 3-bet. K8o en SB face au bouton à 25 BB reste un fold dans les deux charts | L'équité une fois payé et la position comptent plus | Charts R1 |
| BLQ-16 | En poussant à 8 BB en tête-à-tête, un As gagne 2 points de folds, une petite main comme 87 en perd 1 | A2o pousse, 87o et K2o limpent | Calcul ; R1 |
| BLQ-17 | L'ordre de grandeur change peu entre 13 et 25 BB : 1 à 2 points de folds pour un As, moins d'un point pour les autres cartes | Retenir l'As, oublier les détails | Calcul |

### 9K.4 La river : deux coups résolus

Expresso, 25 BB, le bouton ouvre à 2, la BB paie. Il mise un tiers du pot au flop, 60 % à la turn. River : tapis de 17 BB dans 16,5, ou check. Une main « vide » a moins de 22 % d'équité.

**La couleur rate : K♥ 8♥ 3♣ 5♠ 2♦ (S4)**

| Main vide du bouton | Part de tapis |
|---|---|
| Aucun cœur | 94 % |
| Un cœur | 53 % |
| Deux cœurs | 41 % |
| J♣T♣ | 98 % |
| J♥T♥ | 0 % |

Pourquoi : ses cœurs ratés sont justement les mains qui se couchent. Si je les ai, il lui reste plus de rois.

**La couleur arrive : K♠ 9♠ 4♦ 2♣ 7♠ (S4)**

| Main vide du bouton | Part de tapis |
|---|---|
| Un pique | 94 % |
| Aucun pique | 7 % |
| A♠5♦ | 100 % |
| A♥5♦ | 0 % |
| Q♠J♦ | 100 % |
| Q♥J♦ | 0 % |

Pourquoi : maintenant ce sont les couleurs qui paient. Un pique en enlève. Et du côté de la BB, avec une paire de 9 sans pique elle paie 2 % du temps, avec un pique 57 %.

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| BLQ-18 | Tirage couleur raté : bluffer avec les mains **sans** cette couleur | 94 % de tapis contre 41 % | S4 ; V47 V55 V56 V59 A |
| BLQ-19 | Couleur arrivée : bluffer avec **une** carte de cette couleur, l'as en premier | 94 % de tapis contre 7 % | S4 ; V54 V59 A |
| BLQ-20 | Exception : les toutes pires mains bluffent même avec deux cartes de la couleur ratée. 7♥6♥ fait tapis 100 % du temps | Elles ne gagnent jamais au check, et bloquent moins de folds que les grosses cartes | S4 |
| BLQ-21 | Exception : si le coup a été checké jusqu'à la river, le tirage raté redevient un bon bluff | Les tirages auraient misé avant : ils sont rares des deux côtés | V49 A |
| BLQ-22 | Exception : si je n'ai presque que des tirages ratés comme bluffs, je bluffe avec | Il faut bien quelques bluffs, sinon il me lit | V56 A |
| BLQ-23 | Pour payer un tapis quand la couleur a raté, choisir la paire **sans** carte de cette couleur | Je lui laisse ses bluffs. A4 vaut alors mieux que A9 si ses tirages contiennent des 9 | V47 V59 A |
| BLQ-24 | Une main nettement bonne paie toujours : le bloqueur ne la fait pas coucher | Sur le premier coup, une paire de rois paie à 100 %, avec ou sans cœur. Le cœur lui coûte quand même 1,3 BB | S4 |
| BLQ-25 | Entre deux bluffs, préférer celui qui partage une carte avec mes mains de valeur | L'adversaire ne peut pas s'adapter sans payer mes bonnes mains | V49 A |

### 9K.5 Pour la valeur

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| BLQ-26 | Avec une main énorme, vérifier que je ne tiens pas toutes les cartes qui paient | KK sur K-8-3 : sur 88 combos de Kx et de brelans qui paient, il en reste 33 | Calcul ; CBT-10 |
| BLQ-27 | Miser plus volontiers une bonne main qui laisse ses top paires intactes | Plus de mains à faire payer | Logique de BLQ-26 |

### 9K.6 Dans une review

Pour chaque bluff, chaque call à la river et chaque 3-bet ou 4-bet léger, écrire **une** phrase : la carte, ce qu'elle enlève, et si ça change la décision. Exemples :

- « Ton 8♥ bloque ses cœurs ratés : c'est une raison de plus de te coucher. »
- « Ton as de pique lui enlève la meilleure couleur. Bon bluff, contre un joueur capable de coucher. »
- « Ton roi bloque AK, mais ici ça ne change rien : la main est trop faible pour 3-bet. »

Ne pas parler de bloqueurs au flop, sur une value évidente, ou quand l'écart est minuscule. Contre les joueurs récréatifs, rappeler d'abord s'ils se couchent ou s'ils bluffent (0B.5, 9I.3, 12).

**Désaccord entre sources.** V49 trouve qu'un bon adversaire compense en partie, donc que débloquer les tirages ratés compte moins que choisir des bluffs rares. V47, V55, V56 et V59 le placent au premier rang. Dans les deux coups S4, l'effet est très fort. À petite limite, l'adversaire ne compense pas : suivre BLQ-18 et BLQ-19.

---

## 10. Cotes et équité

### 10.1 Table à mémoriser

| Mise adverse | Cote | Équité pour payer | Mon bluff de cette taille doit passer | Défense théorique (MDF) |
|---|---|---|---|---|
| 1/4 pot | 5 contre 1 | 16,7 % | 20 % | 80 % |
| 1/3 pot | 4 contre 1 | 20 % | 25 % | 75 % |
| 1/2 pot | 3 contre 1 | 25 % | 33 % | 67 % |
| 2/3 pot | 2,5 contre 1 | 28,6 % | 40 % | 60 % |
| 3/4 pot | 2,33 contre 1 | 30 % | 43 % | 57 % |
| Pot | 2 contre 1 | 33,3 % | 50 % | 50 % |
| 1,5 pot | 1,67 contre 1 | 37,5 % | 60 % | 40 % |
| 2 pots | 1,5 contre 1 | 40 % | 67 % | 33 % |

Principe et méthode V5 A. Colonnes complètes recalculées (C).

### 10.2 Règles

| ID | Règle | Src |
|---|---|---|
| EQT-01 | Cote = pot après la mise adverse ÷ montant à payer | V5 A |
| EQT-02 | Équité minimale = montant à payer ÷ pot final après mon call | V1 V5 A |
| EQT-03 | Payer si l'équité **contre la range** dépasse ce minimum, pas contre une main précise | V5 A |
| EQT-04 | À table, mémoriser cinq tailles (1/3, 1/2, 2/3, 3/4, pot) au lieu de calculer | V5 A |
| EQT-05 | Un bluff est rentable tout de suite si la fréquence de fold dépasse mise ÷ (pot + mise) | V2 A |
| EQT-06 | Outs × 2 pour une carte à venir, × 4 pour deux cartes si on est sûr de les voir (tapis au flop) | C |
| EQT-07 | Au-delà de 8 outs, le × 4 surestime : retirer (outs − 8) | C |
| EQT-08 | Si une mise est encore possible à la turn, compter × 2 et non × 4 | C |
| EQT-09 | Ne pas compter les outs qui donnent une main battue (petite couleur, bas de quinte) | V3 A |
| EQT-10 | Hors de position, on réalise moins que son équité ; à tapis court, presque tout | V1 V3 A |
| EQT-11 | Vérifier ses estimations hors des tables avec un logiciel d'équité | V5 A |

### 10.3 Outs courants (C, calcul exact)

| Tirage | Outs | 1 carte (depuis la turn) | 2 cartes |
|---|---|---|---|
| Paire vers brelan | 2 | 4 % | 8 % |
| Ventral | 4 | 9 % | 17 % |
| Deux overcards | 6 | 13 % | 24 % |
| Quinte par les deux bouts | 8 | 17 % | 32 % |
| Couleur | 9 | 20 % | 35 % |
| Couleur + ventral | 12 | 26 % | 45 % |
| Couleur + quinte par les deux bouts | 15 | 33 % | 54 % |

### 10.4 Exemple

Pot 15, l'adversaire mise 10 à la river. Je paie 10 pour un pot final de 35 : il me faut 28,6 %. Question utile : ma main est-elle la meilleure au moins 3 fois sur 10, en comptant ses tirages ratés ? (V5 A)

---

## 11. Sizing géométrique

### 11.1 Idée (ID GEO-01)

Miser la **même fraction du pot** à chaque rue pour arriver exactement à tapis à la river.

Formule : `fraction = ((1 + 2 × SPR)^(1/n) − 1) / 2`, avec SPR = tapis effectif ÷ pot et n = nombre de rues restantes. (Principe V6 A ; formule vérifiée C)

| SPR | 2 rues (turn + river) | 3 rues (flop + turn + river) |
|---|---|---|
| 1 | 37 % | 22 % |
| 2 | 62 % | 35 % |
| 3 | 82 % | 46 % |
| 4 | 100 % | 54 % |
| 5 | 116 % | 61 % |
| 6 | 130 % | 68 % |
| 8 | 156 % | 79 % |
| 10 | 179 % | 88 % |

**À table :** simuler une mise à la turn, puis regarder ce qu'il resterait. Pot 10, tapis 30 : miser 10 donne un pot de 30 et 20 derrière (67 %). C'est un peu trop, donc 8 à la turn. (V6 A)

### 11.2 Règles

| ID | Règle | Pourquoi | Src |
|---|---|---|---|
| GEO-02 | L'utiliser avec une range polarisée contre une range de bluff-catchers | L'adversaire met le plus d'argent possible face aux nuts | V6 A |
| GEO-03 | Le bon moment est surtout la turn | L'action du flop a déjà retiré les mains fortes et faibles adverses | V6 A |
| GEO-04 | Cas type 1 : petit c-bet payé au flop. L'adversaire a relancé ses mains fortes et couché les faibles | Il lui reste des mains moyennes | V6 A |
| GEO-05 | Cas type 2 : l'adversaire a checké derrière au flop | Il a souvent une main moyenne avec du showdown | V6 A |
| GEO-06 | Rarement en c-bet au flop | Les ranges y sont encore trop mélangées ; petite mise ou stratégie de la section 9 | V6 A |
| GEO-07 | Possible en check-raise au flop | On polarise soi-même sa range | V6 A |
| GEO-08 | Plus on mise cher, plus on peut inclure de bluffs | L'adversaire a une moins bonne cote | V6 A |
| GEO-09 | Sur plusieurs rues, bluffer beaucoup à la turn puis abandonner une partie à la river | À la river, la part de bluffs doit correspondre à la cote offerte | V6 A |
| GEO-10 | En pratique, miser un peu plus que le géométrique à la turn, un peu moins à la river | Les mains réelles ont besoin de protection et ont des outs | V6 B |
| GEO-11 | Hors de position ou très profond, bons bluffs de turn : ventral, tirages, overcards. En position à 40 BB et moins, voir TRN-07 | Ils peuvent devenir très forts ; en position, on préfère voir la river gratuitement | V6 V9 A |
| GEO-12 | Garder les petites paires pour une petite mise de value ou un check | Elles n'appartiennent pas à une range polarisée | V6 A |
| GEO-13 | Contre un joueur qui paie trop : garder la grosse taille, retirer les bluffs | On exploite l'erreur **et** la situation | V6 A |
| GEO-14 | Contre un joueur qui paie trop, réduire la taille « pour être payé » fait perdre de la valeur | Dans l'exemple V6, l'exploitation à petite taille gagne moins que la stratégie équilibrée à la bonne taille | V6 A |

### 11.3 Preuve par l'exemple (V6 A)

Pot 10, tapis 75, héros a un tiers de nuts et deux tiers de rien, l'adversaire n'a que des bluff-catchers.

| Stratégie | Gain moyen du héros sur un pot de 10 |
|---|---|
| Une rue, mise pot | 5 |
| Une rue, tapis | 6,27 |
| Deux rues, pot puis pot | 7,5 |
| Deux rues, 150 % puis 150 % (géométrique) | 8,53 |

Le héros n'a que 33 % d'équité, mais il sait toujours s'il est devant. C'est cet avantage d'information que la taille transforme en gain.

### 11.4 Part de bluffs à la river (C)

| Mise river | Bluffs dans la range de mise |
|---|---|
| 1/2 pot | 25 % |
| 2/3 pot | 29 % |
| Pot | 33 % |
| 1,5 pot | 37,5 % |

---

## 12. Profils et exploitation

### 12.1 Lire les statistiques (V4)

VPIP = % de mains jouées volontairement. PFR = % de mains relancées préflop. Le PFR ne dépasse jamais le VPIP.

| Profil | VPIP | PFR | Traduction |
|---|---|---|---|
| Très serré (nit) | 4-18 | proche du VPIP | Attend les bonnes mains |
| Régulier | 19-28 | 14-26 | Écart normal de 3 à 6 points |
| Récréatif passif | 28-60 | 0-12 | Paie tout, relance rarement |
| Récréatif agressif | 28-60 | 20-60 | Relance presque tout |

Plus l'écart VPIP-PFR est grand, plus le joueur est passif.

### 12.2 Ajustements

| ID | Profil | Faire | Éviter | Src |
|---|---|---|---|---|
| PRO-01 | Très serré | Voler ses blindes, croire ses relances | Payer « pour voir », bluffer son ouverture précoce | V1 V4 V7 A |
| PRO-02 | Récréatif passif | Value bet sur trois rues, grosses tailles, relancer pour isoler. Détail en 12.6 | Bluffer la river | V4 V7 V14 A |
| PRO-03 | Récréatif passif qui relance soudain | Coucher les mains moyennes | Penser qu'il bluffe | V4 A |
| PRO-04 | Récréatif agressif | Payer plus large, laisser miser | Coucher une overpaire sur une relance au flop | V4 A |
| PRO-05 | Large-agressif régulier | Resserrer ses ouvertures devant lui, laisser bluffer | Se battre par ego | V1 V4 A |
| PRO-06 | Trop de folds face aux c-bets | Miser plus souvent | Checker ses mains faibles | V2 A |
| PRO-07 | Joueur en tilt | Élargir ses calls, value plus | Les gros bluffs | V4 A ; bluffs C |
| PRO-08 | Table qui paie tous les 3-bets | 3-bet value seulement, plus cher, ajouter 99-88 | Les 3-bets bluffs | V7 A |
| PRO-09 | Joueur inconnu | Jouer la base, observer | Coller une étiquette sur une seule main | V1 V4 A |

### 12.3 Règles de lecture

| ID | Règle | Src |
|---|---|---|
| PRO-10 | Un profil est un curseur, pas une case. Il change selon la rue, la phase et la position | V4 A |
| PRO-11 | Serré ne veut pas dire passif ; large ne veut pas dire agressif | V1 A |
| PRO-12 | Un tapis de Q9s au bouton à 12 BB n'indique pas un mauvais joueur | V4 A |
| PRO-13 | L'adversaire voit ma fréquence, pas mes cartes : trois grosses mains de suite donnent une image large | V1 A |
| PRO-14 | Après plusieurs 3-bets rapprochés, réduire les bluffs si les adversaires s'agacent, surtout en live | V7 A |
| PRO-15 | En exploitant dans le mauvais sens, on perd beaucoup : être sûr de sa lecture | V6 A |

### 12.4 Quand deux règles s'opposent (ordre de priorité)

1. Profondeur effective et cote : les mathématiques d'abord
2. ICM ou prime KO, si le coup en dépend vraiment
3. Lecture **fiable** de l'adversaire (plusieurs observations)
4. Positions et ranges de base
5. Confort personnel : seulement entre deux options proches

### 12.5 Tensions entre les vidéos

| Sujet | Position 1 | Position 2 | Comment trancher |
|---|---|---|---|
| BB courte | Ouvrir plus serré (V1) | Ouvrir plus large en KO (V1) | Dépend uniquement de la prime et de qui couvre qui |
| Largeur au bouton | 45 % (V4, 2017) | environ 55 % (V2) | Viser le milieu ; élargir contre des blindes serrées |
| Flop A-J-9 | Dynamique : miser cher, une fois sur deux (V2, BTN contre BB) | Petite mise avec toute la range (V3, LJ contre BB, 40 BB, sans tirage couleur) | Range de LJ bien plus forte : petite mise. Au bouton ou avec tirage couleur : moins souvent et plus cher |
| A5s | Bluff en 3-bet (V7) | Call (V7) ; ne pas 3-bet/fold vers 25-40 BB (V3) | 3-bet si profond ou face à une ouverture précoce ; call contre une ouverture tardive |
| SB contre BB | Ouvrir comme au cutoff (V4) | Jouer environ 85 % des mains, dont beaucoup en limp (V8) | Suivre V8, plus récente et consacrée à ce spot |
| Bluffs de relance avec ses pires mains | Oui en BB face à un limp (V8) | Non en SB (V8) | La BB est déjà dans le coup ; la SB peut coucher pour 0,5 BB ou choisir de meilleures mains |
| 3-bet hors tailles habituelles | 10-12 BB hors de position (V7) | 7,5 à 11 BB en BB contre SB (V8) | Contre la SB, la BB a la position : petite taille |
| Bluffs de turn | Avec de l'équité (V3, V6) | Avec très peu d'équité (V9) | Hors de position : équité. En position à 40 BB et moins : peu d'équité, et checker les tirages |
| Joueur qui paie trop | Ne pas bluffer (V2, V7) | Miser plus au flop, même en bluff (V14) | Bluffer tôt s'il finit par coucher, jamais à la river. S'il ne couche jamais, value seulement |
| Pots 3-bet | Petite mise presque partout (V7) | Dépend du flop (V10) | Suivre V10, plus détaillée |
| Overpaire ou paire vulnérable | Checker en duel (V2) | Miser à plusieurs (V13) | Compter les adversaires |
| Payer à 8 BB | Tapis ou fold (idée courante) | Petit groupe de calls au bouton et en SB (V12) | Suivre V12, sauf avant le bouton |
| Tirages à la turn en position | Les checker à 40 BB et moins (V9) | Les gros tirages misent, les moyens checkent (S1) | Se demander si on peut payer un tapis. Oui : miser. Non et bonne équité : checker |
| Équilibre | Même taille pour toutes les mains (V7) | Plus cher en value (V7) | Équilibre contre ceux qui s'adaptent, exploitation contre les autres |
| Relancer AA, KK | Toujours grossir le pot (V7) | Payer à 15 BB en BB (V3) ou KK sous très forte pression ICM (V7) | La règle générale vaut hors de ces deux exceptions |
| KK et AA sur 7-4-3 | Le solver checke plus KK que AA (V2) | Le coach dit ne pas savoir l'expliquer | Ne pas en tirer de règle |
| Check au flop | Il exclut presque les grosses mains (V36, V39) | Deux exemples où la grosse main était là (V45, V46) | Le check **derrière** compte beaucoup, le check **en premier** presque pas (9I.5) |
| Représenter une carte | Miser la carte qui lui fait peur (V36, V37) | Un joueur occasionnel regarde surtout ses cartes (V37) | Bluffer seulement les tas qui se couchent déjà, comme les petites paires sur une carte haute |

### 12.6 Battre un joueur passif qui paie trop

Source : V14, 50 BB. Profil : il paie trop, relance seulement avec des mains très fortes, ne bluffe presque jamais.

| ID | Moment | Règle | Pourquoi | Src |
|---|---|---|---|---|
| PAS-01 | Flop, en position | Miser plus souvent, y compris en bluff | Il ne relance pas : on réalise son équité et il couchera plus tard | V14 A |
| PAS-02 | Flop | S'il paie pareil quelle que soit la taille, miser gros, même sur A-A-6 | Le pot est plus gros quand il doit coucher ou payer nos bonnes mains | V14 A |
| PAS-03 | Flop, hors de position | Peu de changement ; miser ses mains fortes au lieu de les checker | Il ne misera pas à notre place | V14 A |
| PAS-04 | Il relance | Coucher beaucoup : AA sans carreau sur un flop 9-7-4 tout à carreau, par exemple | Sa range est presque uniquement de la value | V14 A |
| PAS-05 | Il relance | Continuer seulement avec une main qui peut battre sa value ou s'améliorer (brelan, très bon tirage, si la cote suffit) | Un bluff-catch n'attrape rien | V14 A |
| PAS-06 | Turn sans effet | Miser environ deux tiers, value élargie à la deuxième paire (T9, QT sur J-T-5-2) | Il paie avec toutes ses paires et tous ses tirages | V14 A |
| PAS-07 | Turn qui termine des tirages | Continuer, mais plus petit | Il en a quelques-uns | V14 A |
| PAS-08 | Turn, s'il aurait relancé toute main forte au flop | Surmise avec presque toute la range | Sa range est plafonnée | V14 A |
| PAS-09 | River, il ne couche pas ses paires | Zéro bluff, value très large : même T7 sur J-T-5-2-2 | Les mains moins bonnes paient | V14 A |
| PAS-10 | River | Ne jamais checker une top paire par prudence | C'est la perte la plus fréquente contre lui | V14 A |
| PAS-11 | River | Checker AK, A3 ou hauteur Dame | Elles gagnent parfois sans miser | V14 A |

Condition importante : les bluffs du flop et de la turn supposent qu'il finit par coucher. S'il ne couche sur aucune rue, passer en value seulement dès le flop.

---

## 13. Hors priorité : ICM et KO en bref

À connaître car ces situations créent des exceptions.

| ID | Règle | Src |
|---|---|---|
| ICM-01 | Près de la bulle et en table finale, il faut une main plus forte pour payer un tapis | V1 V7 A |
| ICM-02 | Gros tapis : mettre la pression sur les tapis moyens. Tapis moyen : éviter les gros tapis | V1 V7 A |
| ICM-03 | Accepter la pression plutôt que répondre systématiquement par l'agression | V1 A |
| ICM-04 | SB contre BB, 25 BB à la bulle, A9o : limper. Le tapis direct est le pire choix, la relance expose à un tapis | V1 A |
| ICM-05 | Après la bulle, resserrer un peu ses ouvertures et payer un peu plus les tapis | V1 A |
| KO-01 | Ajouter la valeur de la prime au pot dans le calcul de cote | V1 A |
| KO-02 | Exemple : 9 BB à payer, pot final 21,5 BB : 42 %. Avec une prime de 10 BB : 28,6 % | V1 A |
| KO-03 | On élargit si on couvre, avec des mains assorties qui peuvent gagner un gros pot ; on resserre si on est couvert | V1 A |
| KO-04 | Sous 25 BB en KO, s'attendre à être attaqué | V1 A |
| KO-05 | Space KO : raisonner sur la valeur moyenne de la prime | V1 A |

---

## 14. Exemples travaillés

**EX-1. AJs contre une ouverture en début de parole, 70 BB, en position.**
Call. En 3-bet, QJo et les As plus faibles se couchent, les mains meilleures continuent, et un tapis oblige à jeter une très belle main. Au même endroit, A5s ou AJo font de meilleurs bluffs. `FAC-03, FAC-04, TBT-15`

**EX-2. JJ, deux contextes.**
HJ contre LJ à 85 BB : call, car on ne veut pas jouer 85 BB et quatre joueurs restent derrière. BTN contre HJ à 57 BB : 3-bet, car l'ouverture est plus large, il ne reste que deux joueurs et le tapis est plus court. `EFF-06, FAC-01, FAC-02`

**EX-3. 54s au cutoff, 16 BB.**
Fold. Même un flop correct (ventral et backdoors) se termine souvent par un tapis adverse qui fait perdre l'équité. K9o est plus simple à jouer : top paire ou rien. `EFF-03, EFF-05, OPN-04`

**EX-4. 64s au bouton ou au cutoff contre une ouverture du LJ, 50 BB, table faible.**
Fold. Les joueurs faibles entrent aussi avec de meilleures couleurs, et la paire de 4 sur T-4-3 se couche dès qu'un Roi tombe. `FAC-05, FON-03`

**EX-5. BTN contre BB, flop A-A-6, main 98o.**
Petite mise, environ 25 %. Faire coucher J7 est déjà une réussite, et la mise n'a besoin de passer que 20 % du temps alors que la BB couche environ 41 %. `CBT-03, EQT-05`

**EX-6. BTN contre BB, flop Q-9-7 avec tirage couleur, KK puis QQ.**
KK : grosse mise, car les Dames paient et beaucoup de turns sont dangereux. QQ : check possible, car il reste peu de Dames à faire payer et la main craint peu. `CBT-04, CBT-09, CBT-10`

**EX-7. BTN contre BB, flop 7-4-3, KQ.**
Check. Les mains qui se couchent sont dominées, celles qui restent sont devant. `CBT-05, CBT-12`

**EX-8. AA au bouton payé par la SB, flop 7-6-2 avec deux trèfles, check-raise.**
Contre un joueur serré et passif : surtout brelans, doubles paires et énormes tirages, donc un fold se défend. Contre un récréatif large et agressif : top paires, overpaires plus faibles et bluffs, donc on continue. Même main, même flop, décision opposée. `PRO-03, PRO-04, FON-02`

**EX-9. Turn, pot 10 BB, 30 BB derrière, main très forte, l'adversaire a payé un petit c-bet.**
SPR de 3 : miser environ 8 BB, puis environ 22 BB à la river. `GEO-01, GEO-04`

**EX-10. SB contre BB, 25 à 50 BB, 53o, BB régulière.**
Fold, de peu. Limp-fold est acceptable. Relancer ne devient bon que si la BB couche trop. Limp-call est la vraie erreur. `BVB-09, BVB-12, BVB-36`

**EX-11. Même spot, T7o.**
Relance, puis fold sur un 3-bet. En limpant, on ne saurait pas quoi faire face à une relance. `BVB-08, BVB-11`

**EX-12. BB, la SB limpe, 82o.**
Relance en bluff à au moins 3 BB, sauf contre une SB qui paie tout. Avec Q5o au même endroit, check. `BVB-19, BVB-20, BVB-39`

**EX-13. Cutoff, 14 BB, K7s.**
Relance normale, puis fold sur un tapis. C'est le bas de la range d'ouverture. A9o au même endroit fait tapis : trop forte pour coucher, gênante à relancer. `SHT-01, SHT-06`

**EX-14. SB, 14 BB, le cutoff ouvre, A9s.**
Tapis. Payer est la pire option réaliste, car le tapis fait encore coucher. `SHT-14`

**EX-15. BTN a 3-bet le CO, flop Q-8-4 avec tirage couleur, JJ.**
Check. Les Dames ne se couchent pas, les mains moins bonnes paient peu, et seuls A et K font peur. `P3B-02, P3B-06`

**EX-16. BTN contre BB, 30 BB, flop J-5-4 misé et payé, turn T. 87s ou K2s ?**
K2s mise, 87s checke. K2s ne bloque pas les mains qui se couchent et n'a rien à perdre ; 87s garde environ 30 % d'équité gratuitement. Le calcul à 40 BB (RNG-04) est plus partagé : K2s mise 37 % du temps, 87s 58 %. C'est donc un choix serré ; Q3s, 97s et A2o y sont de meilleurs bluffs. `TRN-08, TRN-09, TRN-10`

**EX-17. QJ sur J-9-3, une mise et deux calls devant.**
Fold. À quatre joueurs, cette top paire est rarement la meilleure. `MUL-15`

**EX-18. River J-T-5-2-2 contre un joueur passif qui a tout payé, avec JT puis A3.**
Avec un J ou un T, miser gros. Avec A3, checker : il ne couchera pas une paire, et A3 gagne parfois. `PAS-09, PAS-10, PAS-11`

---

## 14B. Cas réels : mains jouées et expliquées par des pros

40 mains tirées de V15 à V20, résumées avec mes mots. Chaque cas finit par une règle générale. Verdict : **bien joué**, **erreur**, ou **serré** (les deux choix se défendent). Les transcriptions ne montrent pas les cartes : quand le flop exact est incertain, seul son type est donné.

### 14B.1 Préflop

| ID | Situation | Décision | Raisonnement | Règle à retenir | Src |
|---|---|---|---|---|---|
| CAS-01 | HJ, 85 BB, AKo. CO 3-bet, SB 4-bet à 26 BB sans avoir investi | Tapis, bien joué | Environ 38 BB déjà au milieu. La taille très chère ressemble moins à AA ou KK, qui voudraient de l'action. Beaucoup de joueurs font ça avec AQ ou JJ, puis se couchent | Plus il y a d'argent mort et de mains capables de se coucher, plus le tapis avec AK rapporte | V15 A |
| CAS-02 | BB, 15 BB, table finale, T9s contre l'ouverture du chip leader | Tapis, bien joué | Il ouvre trop large et se couche trop. T9s fait coucher des mains qui la dominent (JT, QT, KT) | Contre un ouvreur trop large, descendre d'un cran dans ses tapis | V15 A |
| CAS-03 | UTG, table finale, 44 ouvre, BTN 3-bet | Fold, bien joué | Aucun bloqueur, peu d'équité si payé, pression ICM | Pour un tapis en bluff, préférer Axs à une petite paire | V15 A |
| CAS-04 | Fin de table finale, KJo, 22 BB. Le BTN couvre tout le monde et ouvre | Tapis, bien joué | Il peut ouvrir presque tout. Voler 4 BB remet le tapis à flot. La BB ne trouve une main que 5 à 10 % du temps | Face à une ouverture très large, tapis avec les bons Kx et Ax | V18 A |
| CAS-05 | Début de KO, CO, A9o ouvre. Un petit tapis pousse, puis un autre tapis de 29 BB | Call, bien joué | La prime vaut 5 000 jetons, soit 2 BB par joueur. Il y a 16 BB à gagner avant même de compter les tapis | En KO, convertir la prime en BB. Elle pèse lourd au début, presque rien à la fin | V18 A |
| CAS-06 | Dans l'argent, loin de la finale, 5 joueurs derrière, 55, 27 BB, tapis adverses de 5 à 18 BB | Tapis joué, erreur : fold | Pas de pression ICM à exercer, primes sous 1 BB, on ne gagne que 2 BB | Être chip leader ne suffit pas : sans pression réelle, une petite paire en début de parole se couche | V18 A |
| CAS-07 | 12 joueurs restants, BTN, AQs, environ 40 BB. La BB 3-bet à 8,5 BB | Call joué, erreur : relancer ou tapis | 10 à 11 BB à gagner tout de suite. En payant, on se retrouve souvent sur la défensive | « Je paie pour ne pas risquer » fait souvent sauter plus souvent que le tapis | V18 A |
| CAS-08 | UTG+2, 65 BB, JTs contre une ouverture UTG | 3-bet, bien joué | En payant, on laisse entrer QTs, KJs, AJs, qui dominent. En relançant, on fait coucher ATo ou AJo | Payer avec les mains qui dominent (KQs), 3-bet avec celles qui sont dominées | V19 A |
| CAS-09 | SB, un peu moins de 30 BB, A7s contre une ouverture du BTN | 3-bet normal, bien joué | Trop profond pour un tapis. Fait coucher de meilleurs As dépareillés | Vers 20-24 BB, tapis ; vers 30 BB, 3-bet normal ou call | V17 A |
| CAS-10 | SB, 35 BB, QQ, trois limpers | Relance à 6 BB, bien joué | À 4 BB, tout le monde paierait | Ajouter environ 1 BB par limper à sa taille habituelle | V19 A |
| CAS-11 | LJ, 40 BB, ouverture à 2 BB. La SB 3-bet à 5,5 BB seulement | Call facile avec 65s | La cote rend presque tout rentable | Hors de position, un 3-bet trop petit ne laisse aucune erreur possible à l'adversaire | V19 A |
| CAS-12 | On vient de perdre un gros pot en table finale et on n'a plus le plus gros tapis | Resserrer aussitôt | Les tapis derrière peuvent maintenant nous éliminer. K6o devient meilleur que 76s, grâce au bloqueur | Réévaluer sa range à chaque changement de tapis | V20 A |

### 14B.2 Flop

| ID | Situation | Décision | Raisonnement | Règle à retenir | Src |
|---|---|---|---|---|---|
| CAS-13 | Pot 3-bet, 38 BB pour un pot de 29 BB, JJ sur 7-7-5 avec tirage couleur | Tapis joué, erreur : miser 15 à 25 % | L'adversaire n'a presque jamais mieux. Le tapis fait coucher tout ce qu'on bat | Penser value avant protection. Exception : à petite limite, certains paient trop les tapis | V18 A |
| CAS-14 | BB près de la bulle, 98o contre BTN, flop 7-7-4, c-bet d'un cinquième | Check-raise à 2,5 BB, bien joué | La BB a plus de 7. La relance risque 2,5 BB pour en gagner 6,2 : elle est rentable si l'adversaire couche 29 % du temps | Sur flop pairé bas, petit check-raise fréquent contre un petit c-bet | V15 A |
| CAS-15 | BB, très profond, 75s contre UTG, flop Q-6-6 | Check-raise 4x, bien joué | UTG n'a presque aucun 6, la BB en a beaucoup. Backdoors couleur et quinte | Attaquer avec l'avantage de nuts, en choisissant des mains qui ont de bonnes turns | V19 A |
| CAS-16 | Hors de position, 150 BB et plus, J9s sur Q-4-3 | Check-raise avec backdoors, bien joué | L'adversaire doit avoir une Dame pour continuer. Peu de tirages évidents, donc on bluffe avec KJ, KT, JT, J9 | Quand il n'y a pas de vrais tirages, bluffer avec deux overcards et des backdoors | V16 A |
| CAS-17 | Trois joueurs, Q9 sur un flop Q-9-x avec tirages, hors de position | Check, puis tapis, bien joué | Beaucoup de mains paieraient une mise, mais miseraient aussi si on checke. Le pot grossit plus vite. KQ a tout mis | Avec une main très forte hors de position contre un joueur actif, check-raise | V15 A |
| CAS-18 | HJ contre BB, 25 BB, 66 sur un flop haut et favorable | C-bet 35 % avec toute la range, bien joué | 66 fait rarement coucher mieux, mais elle prend l'équité de deux overcards | Une petite paire mise bien quand toute la range peut miser | V17 A |
| CAS-19 | BB, 30 BB, KQo sur T-5-5, un joueur récréatif mise demi-pot | Call, puis fold turn, bien joué | Sa taille annonce plus de force, mais aussi des mains nulles qu'on domine | Une taille anormale chez un amateur : ralentir ses bluffs, piéger davantage | V17 A |
| CAS-20 | SB, pot 3-bet, A7s sur flop hauteur As avec tirage couleur. Petite mise, relance énorme et immédiate | Fold, serré | Joueur passif, As plus fort très probable, presque aucun bluff | Une petite mise n'oblige pas à payer la relance | V17 A |
| CAS-21 | Flop 7-5-3 tout à pique, AJ avec l'As de pique, c-bet d'un quart de pot | Call joué ; relancer est mieux | Fait coucher KQ sans pique. Bonne équité même contre KK | L'As de la couleur sur flop monocolore est un excellent semi-bluff | V18 A |
| CAS-22 | Préflopeur, flop avec un Roi ou une Dame et deux petites cartes sans lien | Miser 1 BB, bien joué | La BB devrait presque tout payer, mais couche trop. Il suffit d'environ 15 % de folds | Très petite mise sur flop haut et sec quand l'adversaire ne défend pas assez | V20 A |

### 14B.3 Turn

| ID | Situation | Décision | Raisonnement | Règle à retenir | Src |
|---|---|---|---|---|---|
| CAS-23 | HJ contre un amateur, top paire de Valets, la turn est un Roi avec un second tirage couleur | Check, puis call river, bien joué | Miser et subir un tapis obligerait à coucher. En checkant, on laisse bluffer les tirages ratés | Check-back avec une main moyenne qui déteste être relancée | V17 A |
| CAS-24 | Suite de CAS-18, turn basse | Deuxième mise à demi-pot, bien joué | La BB a couché ATo. En live, beaucoup se couchent dès que leur tapis est menacé | Contre une population qui a peur de la turn, bluffer un peu plus cette rue | V17 A |
| CAS-25 | LJ, AK sur flop bas avec un T et tirage couleur. Turn : un As | Demi-pot avec presque toute la range, bien joué | La carte est excellente pour l'ouvreur. Trop cher ferait coucher les T | Turn excellente : miser souvent, mais pas forcément cher | V17 A |
| CAS-26 | HJ contre BB, 25 BB, flop 9-3-2, turn As. La BB fait tapis en semi-bluff avec J8 couleur | Mieux : petite relance | Une petite relance garde un bluff pour la river et pèse sur plus de mains | Penser aussi au petit check-raise turn, pas seulement au tapis | V15 A |
| CAS-27 | BTN contre BB, 150 BB, Q9 sur Q-T-6 checké. Turn 2 | Surmise 1,5 fois le pot, bien joué | La BB n'a plus les grosses mains après deux checks. Dames, T et tirages paient ou souffrent | Après deux checks, une bonne top paire peut surmiser | V16 A |
| CAS-28 | BB, 50 BB, J9 sur T-7-7. Check-raise, puis mise presque pot sur une Dame | Taille trop grosse | Avec un 7, on miserait autour de demi-pot. La grosse taille ne raconte pas la bonne histoire | Miser en bluff la taille qu'on choisirait avec sa value, et prévoir la river | V18 A |
| CAS-29 | Pot 3-bet, 65s sur 9-4-2 avec tirage couleur. Turn 7 : quinte et couleur possibles | Mise joué ; check aurait été mieux | Une relance oblige à tout mettre derrière. Checker réalise l'équité gratuitement | Un très gros tirage en position peut préférer checker s'il risque un check-raise | V19 A |
| CAS-30 | Pot à plusieurs, couleur max sur un tableau pairé, turn | Pot joué ; check-raise est mieux | Le check laisse l'adversaire miser moins bien. Miser pot deux fois ne laisse aucun bluff crédible | Une ligne sans bluff possible ne se fait relancer que par mieux | V18 A |
| CAS-31 | QQ sur K-T-9 dans un pot relancé. Mise minuscule au flop, puis énorme et rapide à la turn | Fold, bien joué | Petit piège, puis protection soudaine quand le tableau devient dangereux : souvent un brelan | Petite mise puis très grosse mise rapide = forte main chez beaucoup de joueurs | V19 B |
| CAS-32 | Pot limpé, J8 sur J-8-7. Un joueur a flopé quinte et n'a jamais relancé | Erreur de l'adversaire | Le T à la turn et l'As à la river ont tué l'action | Ne pas ralentir une main forte si beaucoup de cartes gèlent l'action | V16 A |

### 14B.4 River

| ID | Situation | Décision | Raisonnement | Règle à retenir | Src |
|---|---|---|---|---|---|
| CAS-33 | BTN, tirages ratés avec 97. La BB mise 4,5 BB dans 32 | Tapis en bluff, bien joué | Une petite mise contient peu de mains très fortes. On représente la couleur arrivée. En théorie, une main avec bloqueur serait meilleure | Attaquer les petites mises de blocage quand on peut avoir les nuts | V15 A |
| CAS-34 | CO, JTs, pot 3-bet. L'adversaire checke derrière à la turn | Miser un quart de pot, bien joué | Son check plafonne sa range. Une troisième paire paie un quart, pas un tapis | Value fine : choisir la taille que la main visée peut payer | V15 A |
| CAS-35 | BB, JT sur T-8-6-4-3. Mise d'un quart, puis tapis adverse qui complète une couleur | Fold, bien joué | Aucun trèfle en main. Avec le Valet de trèfle, le call devenait défendable | Un seul bloqueur peut faire passer d'un fold à un call | V17 A |
| CAS-36 | HJ, JT sur flop Q-T-x. La Dame double et la couleur rentre à la river | Check, bien joué | Miser rouvre l'action avec une main qui ne supporte pas une relance. Un quart de pot reste possible contre un joueur très passif | Avant une value fine, se demander si l'adversaire sait relancer en bluff | V17 A |
| CAS-37 | UTG, couleur max bien cachée, adversaires persuadés qu'on bluffe | Surmise de 3 fois le pot, payée | L'image agressive et une main invisible autorisent une taille énorme | Adapter la taille à ce que l'adversaire croit | V16 A |
| CAS-38 | BB, KT sur K-J-7 tout à cœur. Trois mises d'UTG+1 | Fold, serré | Pas de cœur en main. K8 avec le 8 de cœur aurait été un meilleur call | Entre top paires, payer celle qui bloque la couleur | V19 A |
| CAS-39 | QQ sur K-J-T, value fine prévue à la turn. River As : quinte | Presque tapis, bien joué | Les paires seules ne paient plus rien. Doubles paires paient pareil 5 000 ou 11 000 | Refaire son plan quand la river change les mains qui paient | V19 A |
| CAS-40 | BTN, 54s sans rien, l'une des pires mains arrivées à la river | Tapis en bluff, bien joué | Rien à gagner à l'abattage. Mieux vaut ne pas tenir les cartes des tirages ratés adverses | Bluffer d'abord avec le bas de sa range, sans bloquer les folds | V20 A |

---

## 14C. Ranges postflop calculées

15 flops fréquents résolus avec un solveur libre (postflop-solver), source `S1`. Ce ne sont pas des ranges recopiées d'une vidéo.

### 14C.1 Hypothèses à connaître avant de s'en servir

- **Précision :** l'adversaire parfait ne pourrait gagner que 0,4 à 0,6 % du pot de plus contre ces stratégies. Les fréquences proches de 50 % sont donc à lire comme « les deux se valent ».
- **Ranges de départ : mon estimation.** Elles sont listées ci-dessous. Si les vraies ranges diffèrent, le résultat change (voir SOL-13).
- **Simplifications :** le joueur hors de position checke toujours à l'agresseur. Deux tailles au flop, une seule à la turn (75 %), tapis à la river, une seule taille de relance.
- **Sans ICM ni prime KO.** Contre un joueur qui se trompe beaucoup, la section 12 passe avant.

| Spot | Range de départ |
|---|---|
| BTN ouvre | 22+, A2s+, K2s+, Q3s+, J5s+, T6s+, 96s+, 85s+, 75s+, 64s+, 54s, A2o+, K7o+, Q8o+, J8o+, T8o+, 98o |
| BB paie contre BTN | Paires 77 et moins (une partie), la plupart des assorties, Axo et KTo-K5o, Q7o+, J7o+, T7o+, 97o+, 87o, 76o. Sans les mains qui 3-bet ou font tapis |
| UTG ouvre | 44+, A2s+, K8s+, Q9s+, J9s+, T9s, AJo+, KQo, une partie de 98s, 87s, ATo, KJo |
| BB paie contre UTG | TT-22, la plupart des assorties, AJo-A8o, KTo+, QTo+, JTo, une partie de JJ, AQ, T9o |
| BTN 3-bet | QQ+, AK, une partie de JJ, TT, AQ, AJ, ATo, KQ, KJo, QJo, plus des bluffs A2s-A9s, K4s-K8s, Q8s-Q9s |
| CO paie le 3-bet | TT-44, la plupart de JJ, AQ, AJs, ATs, KQ, KJs, KTs, QJs, QTs, JTs, T9s, une partie des connecteurs assortis |

### 14C.2 Comment lire et utiliser

1. Chercher le flop le plus proche : même hauteur, même degré de connexion, même nombre de couleurs, même type de pot.
2. Regarder la **catégorie** de la main avant la main exacte. Elle se transpose mieux.
3. « Surtout » veut dire 70 % du temps ou plus. « Mixte » veut dire que les deux actions rapportent presque pareil.
4. Le vocabulaire : « paire sous la carte haute » = paire servie entre la première et la deuxième carte ; « petite paire servie » = paire servie plus basse ; « air » = ni paire, ni tirage, ni As ou Roi.
5. Citer les hypothèses quand le spot s'en écarte (autre position, autre profondeur, 3-bet plus serré).

### 14C.3 Vue d'ensemble

| ID | Pot | Flop | Équité agresseur | Check | Petite mise | Grosse mise | Folds face à la mise principale |
|---|---|---|---|---|---|---|---|
| RNG-01 | BTN contre BB | A♦ 7♥ 2♣ | 57 % | 8 % | 75 % | 18 % | 46 % |
| RNG-02 | BTN contre BB | K♦ 8♥ 3♣ | 56 % | 31 % | 61 % | 9 % | 42 % |
| RNG-03 | BTN contre BB | Q♠ J♠ 7♦ | 54 % | 49 % | 19 % | 32 % | 48 % |
| RNG-04 | BTN contre BB | J♠ 5♠ 4♦ | 55 % | 37 % | 37 % | 26 % | 36 % |
| RNG-05 | BTN contre BB | T♦ 7♥ 4♣ | 52 % | 49 % | 9 % | 42 % | 41 % |
| RNG-06 | BTN contre BB | 8♠ 6♠ 5♦ | 50 % | 68 % | 4 % | 28 % | 39 % |
| RNG-07 | BTN contre BB | K♦ K♥ 5♣ | 57 % | 32 % | 67 % | 1 % | 48 % |
| RNG-08 | BTN contre BB | 9♦ 9♥ 2♣ | 58 % | 37 % | 63 % | 0 % | 52 % |
| RNG-09 | BTN contre BB | 9♥ 6♥ 2♥ | 54 % | 41 % | 40 % | 20 % | 34 % |
| RNG-10 | UTG contre BB | A♦ 8♥ 3♣ | 63 % | 27 % | 67 % | 7 % | 52 % |
| RNG-11 | UTG contre BB | K♦ Q♥ 7♣ | 58 % | 23 % | 14 % | 63 % | 53 % |
| RNG-12 | UTG contre BB | 7♠ 6♠ 4♦ | 54 % | 37 % | 34 % | 29 % | 35 % |
| RNG-13 | BTN a 3-bet, CO a payé | A♦ T♥ 3♣ | 60 % | 0 % | 100 % | 0 % | 48 % |
| RNG-14 | BTN a 3-bet, CO a payé | Q♠ 8♠ 4♦ | 47 % | 62 % | 20 % | 19 % | 13 % |
| RNG-15 | BTN a 3-bet, CO a payé | 6♠ 4♠ 2♦ | 48 % | 70 % | 28 % | 2 % | 19 % |

Petite mise = 33 % (25 % en pot 3-bet). Grosse mise = 75 % (67 % en pot 3-bet).

### 14C.4 Ce que les 15 solutions montrent

| ID | Règle | Chiffres | Src |
|---|---|---|---|
| SOL-01 | Flop As ou Roi sec : miser petit et très souvent | A-7-2 : BTN mise 92 % du temps. K-8-3 : 69 % | S1 |
| SOL-02 | Flop bas et connecté : checker souvent, miser gros quand on mise | 8-6-5 : 68 % de checks. T-7-4 : 49 % de checks, et 42 % de grosses mises | S1 |
| SOL-03 | Deux grosses cartes : grosse mise, si la range est forte | K-Q-7 en UTG : 63 % de mises à 75 % | S1 |
| SOL-04 | Flop pairé : petite mise seulement | K-K-5 et 9-9-2 : grosse mise dans moins de 1 % des cas | S1 |
| SOL-05 | Les mains moyennes checkent plus que les mains fortes **et** que les mains nulles | T-7-4 : top paire gros kicker mise 91 %, deuxième paire 33 %, air 69 % | S1 |
| SOL-06 | Exception : sur 8-6-5, l'air checke aussi | 93 % de checks : trop peu de folds en face | S1 |
| SOL-07 | En BB contre un tiers de pot, ne presque jamais coucher une paire | Aucune paire couchée sur A-7-2, K-8-3, J-5-4, K-K-5 | S1 |
| SOL-08 | En BB contre trois quarts de pot, coucher les paires servies sous la deuxième carte | 33 ou 22 se couchent 97 à 100 % du temps sur T-7-4, Q-J-7, K-Q-7 | S1 |
| SOL-09 | La BB relance beaucoup plus contre une petite mise que contre une grosse | 14 à 38 % contre un tiers, 6 à 14 % contre trois quarts | S1 |
| SOL-10 | Turn : ralentir quand la carte double la **deuxième** carte du flop | Deuxième mise : 14 % sur K-8-3-8, 3 % sur A-7-2-7, 5 % sur T-7-4-7 | S1 |
| SOL-11 | Turn : accélérer sur les overcards d'un flop bas, ralentir sur les cartes qui font quinte | T-7-4 : A 85 %, K 80 %, Q 78 %. Sur 8-6-5 : 9 ou 4 moins de 10 % | S1 |
| SOL-12 | River, face à un tapis : garder presque toutes les doubles paires et la plupart des top paires, coucher la plupart des paires plus faibles | Pot relancé une fois : la BB couche 54 à 63 % après une petite mise au flop, 39 à 44 % après une grosse (sauf As à la river sur K-Q-7 : 57 %) | S1 |
| SOL-13 | En pot 3-bet, la fréquence de c-bet dépend surtout de la largeur du 3-bet | Q-8-4 : 38 % de mises avec un 3-bet large, 94 % avec un 3-bet serré. 6-4-2 : 30 % contre 85 % | S1 |
| SOL-14 | River, en position : tapis avec les mains fortes et les mains sans valeur, check avec les paires moyennes | K-8-3-2-5 : 97s, T7s et J6s bluffent ; les 8 checkent toujours | S1 |

SOL-13 vaut en pratique : si on ne 3-bet que ses très bonnes mains, on peut miser presque tous les flops, mais un bon adversaire finira par tout coucher préflop.

### 14C.5 Les 15 fiches

#### RNG-01. BTN contre BB, 40 BB, flop A♦ 7♥ 2♣

Pot 6 BB, reste 37.5 BB. Équité de BTN : 57 %. **BTN** : check 8 %, mise 33 % 75 %, mise 75 % 18 %.

| Main de BTN | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 6 % | 91 % | 3 % |
| Double paire | 0 % | 100 % | 0 % |
| Top paire gros kicker | 0 % | 67 % | 33 % |
| Top paire petit kicker | 6 % | 71 % | 23 % |
| Paire sous la carte haute | 19 % | 69 % | 11 % |
| Deuxième paire | 3 % | 86 % | 11 % |
| Paire basse | 0 % | 92 % | 8 % |
| Petite paire servie | 13 % | 87 % | 0 % |
| Ventral | 0 % | 73 % | 27 % |
| Hauteur Roi | 17 % | 78 % | 5 % |
| Air | 4 % | 71 % | 25 % |

- **Mixte** : KK, QQ, KJs-K8s
- **Mise surtout** : AA, JJ-22, AKs-A2s, KQs, K7s-K2s, QJs-Q3s, JTs-J5s, T9s-T6s, 98s-96s, 87s-85s, 76s, 75s, 65s, 64s, 54s, AKo-A2o, KQo-K7o, QJo-Q8o, JTo-J8o, T9o, T8o, 98o

**BB face à la mise 33 %** : fold 46 %, call 37 %, relance 17 %.

- **Relance** : 77, 22, AJs-A9s, A7s, 85s, AJo, ATo, A7o
- **Paie** : 66-33, A6s-A2s, KQs-K8s, K2s, QJs, QTs, Q2s, 97s, 87s, A8o, A6o-A3o, KQo, KJo, K7o, Q7o, J7o, T7o, 97o, 87o
- **Mixte** : A8s, K7s-K3s, Q9s, Q7s, JTs, J9s, J7s, T9s-T7s, 98s, 96s, 95s, 86s, 84s, 76s-74s, 65s, 64s, 54s, 53s, 43s, A9o, A2o, KTo, 76o
- **Couche** : Q8s, Q6s-Q3s, J8s, J6s-J3s, T6s, T5s, 63s, K9o, K8o, K6o, K5o, QJo-Q8o, JTo-J8o, T9o, T8o, 98o, 65o

**Turn, fréquence de deuxième mise de BTN (après mise 33 % payée, 75 % du pot) selon la carte :**

| A | K | Q | J | T | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 48 | 48 | 49 | 53 | 54 | 53 | 52 | 3 | 43 | 47 | 46 | 50 | 37 |

- **Turn 5♠** (BTN mise 46 %). Mise : brelan ou mieux, double paire, top paire gros kicker, quinte ouverte, ventral. Mixte : top paire petit kicker (64 %), paire sous la carte haute (63 %), deuxième paire (44 %), air (42 %). Checke : paire basse, petite paire servie, hauteur roi.
  - BB couche 44 %. Continue : brelan ou mieux, quinte, double paire, top paire petit kicker, paire basse, quinte ouverte. Mixte : deuxième paire (66 %), petite paire servie (67 %). Couche : ventral, hauteur roi, air.
- **Puis river 9♥ après 5♠** (BTN fait tapis 54 %). Tapis : brelan ou mieux, quinte, double paire, top paire gros kicker, hauteur roi. Mixte : top paire petit kicker (30 %), air (64 %). Checke : paire sous la carte haute, deuxième paire, paire basse, petite paire servie.
  - BB couche 57 %. Paie : quinte, double paire, top paire petit kicker. Mixte : aucune. Couche : paire basse, petite paire servie.
- **Puis river K♥ après 5♠** (BTN fait tapis 50 %). Tapis : brelan ou mieux, double paire, top paire gros kicker. Mixte : air (40 %). Checke : top paire petit kicker, deuxième paire, paire basse, petite paire servie.
  - BB couche 56 %. Paie : quinte, double paire, top paire petit kicker. Mixte : aucune. Couche : paire basse, petite paire servie, air.
- **Turn T♠** (BTN mise 55 %). Mise : brelan ou mieux, double paire, top paire gros kicker, quinte ouverte, air. Mixte : top paire petit kicker (64 %), deuxième paire (68 %), ventral (47 %). Checke : paire sous la carte haute, paire basse, petite paire servie, hauteur roi.
  - BB couche 44 %. Continue : double paire, top paire petit kicker, deuxième paire, quinte ouverte. Mixte : paire basse (48 %), ventral (35 %). Couche : petite paire servie, hauteur roi, air.

#### RNG-02. BTN contre BB, 40 BB, flop K♦ 8♥ 3♣

Pot 6 BB, reste 37.5 BB. Équité de BTN : 56 %. **BTN** : check 31 %, mise 33 % 61 %, mise 75 % 9 %.

| Main de BTN | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 13 % | 87 % | 0 % |
| Double paire | 0 % | 100 % | 0 % |
| Overpaire | 0 % | 60 % | 40 % |
| Top paire gros kicker | 0 % | 80 % | 20 % |
| Top paire petit kicker | 36 % | 54 % | 10 % |
| Paire sous la carte haute | 50 % | 46 % | 3 % |
| Deuxième paire | 33 % | 61 % | 6 % |
| Paire basse | 12 % | 67 % | 21 % |
| Petite paire servie | 53 % | 47 % | 0 % |
| Hauteur As | 37 % | 56 % | 7 % |
| Air | 28 % | 62 % | 10 % |

- **Checke surtout** : QQ, 77, A9s, A7s, Q7s, A9o
- **Mixte** : KK, JJ, TT, 66-44, 22, AQs, ATs, A6s, A5s, K7s-K4s, K2s, QJs-Q9s, Q6s, Q4s, JTs, J9s, J7s, T7s, 98s-96s, 86s, 85s, 76s, AQo-ATo, A7o, K7o, QJo, Q8o, J8o, T8o, 98o
- **Mise surtout** : AA, 99, 88, 33, AKs, AJs, A8s, A4s-A2s, KQs-K8s, K3s, Q8s, Q5s, Q3s, J8s, J6s, J5s, T9s, T8s, T6s, 87s, 75s, 65s, 64s, 54s, AKo, A8o, A6o-A2o, KQo-K8o, QTo, Q9o, JTo, J9o, T9o

**BB face à la mise 33 %** : fold 42 %, call 37 %, relance 21 %.

- **Relance** : 33, KQs-KTs, K8s, JTs, T9s, 97s, 54s, KQo, KJo, K8o
- **Paie** : 77-44, 22, AJs-A9s, A7s-A5s, A3s, K5s-K2s, QJs, Q9s, Q8s, Q3s, J3s, 98s, 84s, 63s, 43s, AJo-A8o, A3o, K7o-K5o, Q8o, J8o, T8o, 98o
- **Mixte** : A8s, A4s, A2s, K9s, K7s, K6s, QTs, J9s-J7s, T8s, T7s, 96s, 87s-85s, 76s, 75s, 65s, 53s, KTo, K9o, QJo, JTo, T9o, 87o
- **Couche** : Q7s-Q4s, Q2s, J6s-J4s, T6s, T5s, 95s, 74s, 64s, A7o-A4o, A2o, QTo, Q9o, Q7o, J9o, J7o, T7o, 97o, 76o, 65o

**Turn, fréquence de deuxième mise de BTN (après mise 33 % payée, 75 % du pot) selon la carte :**

| A | K | Q | J | T | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 64 | 37 | 56 | 54 | 55 | 51 | 14 | 45 | 42 | 43 | 45 | 30 | 48 |

- **Turn 2♠** (BTN mise 47 %). Mise : brelan ou mieux, double paire, overpaire, top paire gros kicker, paire sous la carte haute, quinte ouverte. Mixte : top paire petit kicker (68 %), deuxième paire (37 %), ventral (67 %), air (36 %). Checke : paire basse, petite paire servie, hauteur as.
  - BB couche 43 %. Continue : brelan ou mieux, double paire, top paire petit kicker, deuxième paire. Mixte : paire basse (59 %), ventral (38 %). Couche : petite paire servie, hauteur as, air.
- **Puis river 5♥ après 2♠** (BTN fait tapis 70 %). Tapis : brelan ou mieux, quinte, double paire, overpaire, top paire gros kicker, top paire petit kicker, hauteur as, air. Mixte : aucune. Checke : paire sous la carte haute, deuxième paire, paire basse.
  - BB couche 57 %. Paie : brelan ou mieux, double paire, top paire petit kicker. Mixte : aucune. Couche : deuxième paire, paire basse.
- **Puis river A♥ après 2♠** (BTN fait tapis 82 %). Tapis : brelan ou mieux, quinte, double paire, top paire petit kicker, air. Mixte : deuxième paire (65 %). Checke : paire basse, petite paire servie.
  - BB couche 63 %. Paie : brelan ou mieux, quinte, double paire, top paire petit kicker. Mixte : deuxième paire (59 %). Couche : paire basse.
- **Turn Q♠** (BTN mise 58 %). Mise : brelan ou mieux, double paire, overpaire, top paire gros kicker, top paire petit kicker, quinte ouverte. Mixte : deuxième paire (63 %), ventral (55 %), hauteur as (48 %), air (66 %). Checke : paire basse, petite paire servie.
  - BB couche 43 %. Continue : double paire, top paire petit kicker, deuxième paire, quinte ouverte. Mixte : paire basse (54 %), ventral (44 %). Couche : petite paire servie, hauteur as, air.

#### RNG-03. BTN contre BB, 40 BB, flop Q♠ J♠ 7♦

Pot 6 BB, reste 37.5 BB. Équité de BTN : 54 %. **BTN** : check 49 %, mise 33 % 19 %, mise 75 % 32 %.

| Main de BTN | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 0 % | 68 % | 32 % |
| Double paire | 2 % | 14 % | 84 % |
| Overpaire | 0 % | 7 % | 93 % |
| Top paire gros kicker | 0 % | 21 % | 79 % |
| Top paire petit kicker | 34 % | 23 % | 43 % |
| Deuxième paire | 66 % | 16 % | 17 % |
| Paire basse + tirage couleur | 52 % | 24 % | 24 % |
| Paire basse | 83 % | 14 % | 3 % |
| Petite paire servie | 83 % | 9 % | 9 % |
| Tirage couleur | 44 % | 26 % | 30 % |
| Quinte ouverte | 40 % | 31 % | 29 % |
| Ventral | 47 % | 16 % | 37 % |
| Hauteur As | 51 % | 17 % | 32 % |
| Hauteur Roi | 55 % | 16 % | 28 % |
| Air | 43 % | 33 % | 24 % |

- **Checke surtout** : TT-88, 66-33, A9s-A5s, K8s, K7s, Q5s-Q3s, JTs-J8s, T7s, 97s, 87s, AKo, A9o-A7o, K7o, JTo-J8o
- **Mixte** : 22, AKs, AJs, ATs, A4s, A3s, KJs-K9s, K6s-K3s, Q8s, Q6s, J6s, J5s, T9s, T8s, T6s, 98s, 96s, 86s, 85s, 76s, 75s, 65s, 64s, 54s, AJo, ATo, A6o, A5o, KJo, KTo, K8o, Q8o, T9o, T8o
- **Mise surtout** : AA-JJ, 77, AQs, A2s, KQs, K2s, QJs-Q9s, Q7s, J7s, AQo, A4o-A2o, KQo, K9o, QJo-Q9o, 98o

**BB face à la mise 75 %** : fold 48 %, call 45 %, relance 7 %.

- **Relance** : 77, J7s, QJo, J7o
- **Paie** : AJs, ATs, A7s, KJs-K9s, QTs-Q2s, JTs-J8s, J6s-J3s, T9s, 75s, 74s, AJo, ATo, A7o, KJo, KTo, QTo-Q7o, JTo-J8o, T9o, 76o
- **Mixte** : KQs, K7s, QJs, T7s, 76s, KQo, K9o, K7o, T7o, 97o, 87o
- **Couche** : 66-22, A9s, A8s, A6s-A2s, K8s, K6s-K2s, T8s, T6s, T5s, 98s-95s, 87s-84s, 65s-63s, 54s, 53s, 43s, A9o, A8o, A6o-A2o, K8o, K6o, K5o, T8o, 98o, 65o

**Turn, fréquence de deuxième mise de BTN (après mise 75 % payée, 75 % du pot) selon la carte :**

| A | K | Q | J | T | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 64 | 31 | 44 | 24 | 68 | 46 | 30 | 15 | 56 | 59 | 60 | 61 | 64 |

- **Turn 2♣** (BTN mise 70 %). Mise : brelan ou mieux, double paire, overpaire, top paire gros kicker, top paire petit kicker, hauteur roi. Mixte : paire basse + tirage couleur (36 %), paire basse (61 %), tirage couleur (64 %), quinte ouverte (65 %), ventral (58 %), hauteur as (55 %), air (32 %). Checke : deuxième paire, petite paire servie.
  - BB couche 40 %. Continue : double paire, top paire gros kicker, top paire petit kicker, deuxième paire, paire basse + tirage couleur. Mixte : tirage couleur (37 %). Couche : paire basse, quinte ouverte, ventral.
- **Puis river 5♥ après 2♣** (BTN fait tapis 73 %). Tapis : brelan ou mieux, double paire, overpaire, top paire gros kicker, top paire petit kicker, hauteur roi, air. Mixte : aucune. Checke : deuxième paire, paire basse, hauteur as.
  - BB couche 44 %. Paie : double paire, top paire gros kicker, top paire petit kicker. Mixte : deuxième paire (32 %), paire basse (39 %). Couche : hauteur as, hauteur roi, air.
- **Puis river T♠ après 2♣** (BTN fait tapis 66 %). Tapis : couleur, brelan ou mieux, quinte, double paire, overpaire, air. Mixte : top paire gros kicker (37 %), paire basse (47 %), hauteur as (65 %), hauteur roi (32 %). Checke : top paire petit kicker, deuxième paire.
  - BB couche 39 %. Paie : couleur, double paire, top paire gros kicker, top paire petit kicker. Mixte : aucune. Couche : deuxième paire, paire basse.
- **Turn A♥** (BTN mise 84 %). Mise : brelan ou mieux, quinte, double paire, top paire petit kicker + tirage couleur, top paire petit kicker, paire sous la carte haute, petite paire servie, tirage couleur, quinte ouverte, ventral, air. Mixte : deuxième paire (53 %), paire basse + tirage couleur (67 %), paire basse (55 %). Checke : aucune.
  - BB couche 57 %. Continue : quinte, double paire, top paire petit kicker + tirage couleur, top paire petit kicker, paire basse + tirage couleur. Mixte : deuxième paire (35 %), tirage couleur (52 %). Couche : paire basse, quinte ouverte, ventral.

#### RNG-04. BTN contre BB, 40 BB, flop J♠ 5♠ 4♦

Pot 6 BB, reste 37.5 BB. Équité de BTN : 55 %. **BTN** : check 37 %, mise 33 % 37 %, mise 75 % 26 %.

| Main de BTN | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 5 % | 82 % | 13 % |
| Double paire | 0 % | 72 % | 28 % |
| Overpaire | 0 % | 39 % | 61 % |
| Top paire gros kicker | 1 % | 37 % | 61 % |
| Top paire petit kicker | 40 % | 38 % | 22 % |
| Paire sous la carte haute | 63 % | 25 % | 12 % |
| Deuxième paire | 28 % | 45 % | 27 % |
| Paire basse + tirage couleur | 38 % | 48 % | 15 % |
| Paire basse | 38 % | 46 % | 16 % |
| Petite paire servie | 63 % | 37 % | 0 % |
| Tirage couleur | 33 % | 41 % | 26 % |
| Quinte ouverte | 48 % | 52 % | 0 % |
| Ventral | 42 % | 39 % | 19 % |
| Deux overcards | 56 % | 42 % | 2 % |
| Hauteur As | 50 % | 30 % | 21 % |
| Hauteur Roi | 47 % | 29 % | 24 % |
| Air | 30 % | 37 % | 33 % |

- **Checke surtout** : TT, 99, 33, A9s, A7s, KTs, K9s, J7s, J6s, 87s, 86s, A9o, KTo
- **Mixte** : 88, 77, 22, AQs, ATs, A8s, A6s, A3s, A2s, KQs, K8s, K7s, K4s, QTs, Q9s, Q5s, Q4s, J9s, J8s, T9s, T8s, 98s, 97s, 85s, 76s, 75s, 65s, 64s, AQo, ATo, A8o, A7o, KQo, K9o, K8o, QTo, J9o, J8o, T9o
- **Mise surtout** : AA-JJ, 66-44, AKs, AJs, A5s, A4s, KJs, K6s, K5s, K3s, K2s, QJs, Q8s-Q6s, Q3s, JTs, J5s, T7s, T6s, 96s, 54s, AKo, AJo, A6o-A2o, KJo, K7o, QJo, Q9o, Q8o, JTo, T8o, 98o

**BB face à la mise 33 %** : fold 36 %, call 39 %, relance 24 %.

- **Relance** : 55, 44, AJs, A5s, KJs, QJs, JTs, J5s, J4s, 63s, 54s, AJo, KJo, QJo
- **Paie** : 33, 22, ATs, A9s, A4s-A2s, KQs, K5s, K4s, Q5s, Q4s, J9s, J7s, J3s, T5s, 95s, 87s-84s, 75s, 74s, 65s, 64s, 43s, ATo, A9o, A4o, A3o, KQo, J9o-J7o, 65o
- **Mixte** : 77, 66, A8s-A6s, KTs-K6s, K3s, QTs, Q9s, Q6s, J8s, J6s, T9s, 76s, 53s, A8o-A5o, A2o, KTo, K9o, K6o, K5o, QTo, Q9o, JTo, 87o, 76o
- **Couche** : K2s, Q8s, Q7s, Q3s, Q2s, T8s-T6s, 98s-96s, K8o, K7o, Q8o, Q7o, T9o-T7o, 98o, 97o

**Turn, fréquence de deuxième mise de BTN (après mise 33 % payée, 75 % du pot) selon la carte :**

| A | K | Q | J | T | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 65 | 63 | 71 | 44 | 60 | 58 | 46 | 43 | 36 | 29 | 43 | 41 | 51 |

- **Turn T♥** (BTN mise 61 %). Mise : brelan ou mieux, double paire, overpaire, top paire gros kicker, top paire petit kicker, deuxième paire + tirage couleur, tirage couleur, quinte ouverte, hauteur roi, air. Mixte : deuxième paire (36 %), ventral (45 %). Checke : paire basse + tirage couleur, paire basse, petite paire servie, hauteur as.
  - BB couche 42 %. Continue : double paire, top paire petit kicker, deuxième paire + tirage couleur, deuxième paire, paire basse + tirage couleur, tirage couleur. Mixte : paire basse (66 %), quinte ouverte (53 %). Couche : petite paire servie, ventral, hauteur as, hauteur roi.
- **Puis river 2♣ après T♥** (BTN fait tapis 60 %). Tapis : brelan ou mieux, quinte, double paire, overpaire, top paire gros kicker, top paire petit kicker, air. Mixte : hauteur roi (32 %). Checke : deuxième paire, paire basse, petite paire servie, deux overcards, hauteur as.
  - BB couche 60 %. Paie : quinte, double paire, top paire petit kicker. Mixte : deuxième paire (36 %). Couche : paire basse, petite paire servie, deux overcards, hauteur as, hauteur roi, air.
- **Puis river 3♠ après T♥** (BTN fait tapis 45 %). Tapis : couleur, brelan ou mieux, quinte, double paire. Mixte : overpaire (47 %), hauteur as (44 %), air (67 %). Checke : top paire gros kicker, top paire petit kicker, deuxième paire, paire basse, petite paire servie, deux overcards, hauteur roi.
  - BB couche 56 %. Paie : couleur, quinte, double paire. Mixte : top paire petit kicker (48 %), deuxième paire (43 %). Couche : paire basse, petite paire servie, deux overcards, air.
- **Turn 2♣** (BTN mise 52 %). Mise : brelan ou mieux, quinte, overpaire, top paire gros kicker, tirage couleur, quinte ouverte. Mixte : double paire (36 %), top paire petit kicker (60 %), paire sous la carte haute (52 %), deuxième paire (55 %), hauteur roi (49 %), air (48 %). Checke : paire basse + tirage couleur, paire basse, petite paire servie, ventral, deux overcards.
  - BB couche 43 %. Continue : brelan ou mieux, quinte, top paire petit kicker, paire sous la carte haute, deuxième paire, paire basse + tirage couleur, petite paire servie, tirage couleur. Mixte : paire basse (69 %). Couche : quinte ouverte, ventral, deux overcards, hauteur roi, air.
- **Turn A♥** (BTN mise 69 %). Mise : brelan ou mieux, double paire, top paire gros kicker + tirage couleur, top paire gros kicker, top paire petit kicker, paire basse + tirage couleur, tirage couleur. Mixte : top paire petit kicker + tirage couleur (64 %), paire sous la carte haute (43 %), deuxième paire (69 %), ventral (69 %), hauteur roi (49 %), air (66 %). Checke : paire basse, petite paire servie, quinte ouverte.
  - BB couche 45 %. Continue : double paire, top paire petit kicker + tirage couleur, top paire petit kicker, deuxième paire, paire basse + tirage couleur, tirage couleur. Mixte : petite paire servie (42 %), quinte ouverte (36 %). Couche : paire basse, ventral, hauteur roi, air.

#### RNG-05. BTN contre BB, 40 BB, flop T♦ 7♥ 4♣

Pot 6 BB, reste 37.5 BB. Équité de BTN : 52 %. **BTN** : check 49 %, mise 33 % 9 %, mise 75 % 42 %.

| Main de BTN | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 15 % | 45 % | 40 % |
| Double paire | 0 % | 28 % | 71 % |
| Overpaire | 0 % | 4 % | 96 % |
| Top paire gros kicker | 9 % | 7 % | 84 % |
| Top paire petit kicker | 41 % | 12 % | 47 % |
| Paire sous la carte haute | 86 % | 1 % | 13 % |
| Deuxième paire | 67 % | 11 % | 22 % |
| Paire basse | 68 % | 11 % | 21 % |
| Petite paire servie | 100 % | 0 % | 0 % |
| Quinte ouverte | 59 % | 10 % | 31 % |
| Ventral | 43 % | 14 % | 42 % |
| Deux overcards | 54 % | 9 % | 37 % |
| Hauteur As | 60 % | 9 % | 31 % |
| Hauteur Roi | 42 % | 7 % | 51 % |
| Air | 31 % | 9 % | 60 % |

- **Checke surtout** : 99, 88, 66, 55, 33, 22, A9s, A8s, A6s, A5s, A3s, A2s, K9s, K4s-K2s, Q7s, Q4s, J7s, T6s, 97s, 87s-85s, 76s, 75s, 65s, 64s, 54s, AQo, K7o
- **Mixte** : TT, AQs, AJs, A4s, KJs, K8s-K5s, QJs, Q9s, Q8s, Q6s, Q5s, Q3s, J8s, 96s, AKo, AJo, A9o-A3o, KQo, KJo, QJo, JTo-J8o, T9o, T8o, 98o
- **Mise surtout** : AA-JJ, 77, 44, AKs, ATs, A7s, KQs, KTs, QTs, JTs, J9s, J6s, J5s, T9s-T7s, 98s, ATo, A2o, KTo-K8o, QTo-Q8o

**BB face à la mise 75 %** : fold 41 %, call 50 %, relance 8 %.

- **Relance** : ATs, KTs, J9s, 74s, ATo, KTo
- **Paie** : 77, 44, AJs, A9s-A4s, KQs, KJs, K9s, K7s, K4s, QJs, QTs, Q7s, Q4s, JTs, J8s, J7s, J4s, T9s-T5s, 98s, 97s, 87s, 86s, 84s, 76s, 75s, 65s-63s, 54s, 43s, AJo, A7o, A4o, KQo, K7o, QTo, Q7o, J8o, J7o, T9o-T7o, 98o, 97o, 87o, 76o, 65o
- **Mixte** : A3s, 96s, 85s, 53s, KJo, JTo, J9o
- **Couche** : 66, 55, 33, 22, A2s, K8s, K6s, K5s, K3s, K2s, Q9s, Q8s, Q6s, Q5s, Q3s, Q2s, J6s, J5s, J3s, 95s, A9o, A8o, A6o, A5o, A3o, A2o, K9o, K8o, K6o, K5o, QJo, Q9o, Q8o

**Turn, fréquence de deuxième mise de BTN (après mise 75 % payée, 75 % du pot) selon la carte :**

| A | K | Q | J | T | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 85 | 80 | 78 | 41 | 46 | 34 | 28 | 5 | 21 | 54 | 45 | 56 | 64 |

- **Turn 2♠** (BTN mise 66 %). Mise : brelan ou mieux, double paire, overpaire, top paire gros kicker, top paire petit kicker, deuxième paire. Mixte : paire sous la carte haute (45 %), quinte ouverte (44 %), ventral (52 %), deux overcards (65 %), hauteur as (55 %), hauteur roi (54 %), air (38 %). Checke : paire basse.
  - BB couche 44 %. Continue : brelan ou mieux, double paire, top paire gros kicker, top paire petit kicker, deuxième paire, paire basse. Mixte : aucune. Couche : quinte ouverte, ventral, deux overcards, hauteur as, hauteur roi.
- **Puis river 3♥ après 2♠** (BTN fait tapis 70 %). Tapis : brelan ou mieux, quinte, double paire, overpaire, top paire gros kicker, top paire petit kicker, hauteur as. Mixte : paire basse (57 %), hauteur roi (49 %), air (37 %). Checke : paire sous la carte haute, deuxième paire, deux overcards.
  - BB couche 39 %. Paie : brelan ou mieux, quinte, double paire, top paire gros kicker, top paire petit kicker. Mixte : deuxième paire (39 %), paire basse (33 %). Couche : aucune.
- **Puis river K♠ après 2♠** (BTN fait tapis 77 %). Tapis : brelan ou mieux, double paire, overpaire, top paire gros kicker, top paire petit kicker, paire sous la carte haute, deuxième paire. Mixte : hauteur as (48 %), air (65 %). Checke : paire basse, petite paire servie.
  - BB couche 40 %. Paie : brelan ou mieux, double paire, deuxième paire. Mixte : paire basse (31 %). Couche : hauteur as, air.
- **Turn Q♠** (BTN mise 81 %). Mise : brelan ou mieux, double paire, overpaire, top paire gros kicker, top paire petit kicker, paire sous la carte haute, deuxième paire, ventral, hauteur as, hauteur roi, air. Mixte : quinte ouverte (63 %). Checke : paire basse, petite paire servie.
  - BB couche 50 %. Continue : brelan ou mieux, double paire, top paire gros kicker, deuxième paire. Mixte : paire basse (45 %). Couche : quinte ouverte, ventral, hauteur as.

#### RNG-06. BTN contre BB, 40 BB, flop 8♠ 6♠ 5♦

Pot 6 BB, reste 37.5 BB. Équité de BTN : 50 %. **BTN** : check 68 %, mise 33 % 4 %, mise 75 % 28 %.

| Main de BTN | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 26 % | 11 % | 62 % |
| Quinte | 2 % | 17 % | 81 % |
| Double paire | 36 % | 8 % | 55 % |
| Overpaire | 33 % | 3 % | 63 % |
| Top paire gros kicker | 55 % | 6 % | 38 % |
| Top paire petit kicker | 54 % | 3 % | 43 % |
| Paire sous la carte haute | 87 % | 6 % | 6 % |
| Deuxième paire | 87 % | 3 % | 10 % |
| Paire basse + tirage couleur | 58 % | 5 % | 36 % |
| Paire basse | 90 % | 1 % | 9 % |
| Petite paire servie | 99 % | 0 % | 1 % |
| Tirage couleur | 60 % | 7 % | 33 % |
| Quinte ouverte | 81 % | 6 % | 14 % |
| Ventral | 64 % | 4 % | 31 % |
| Deux overcards | 75 % | 2 % | 23 % |
| Hauteur As | 76 % | 3 % | 21 % |
| Hauteur Roi | 73 % | 14 % | 14 % |
| Air | 93 % | 0 % | 7 % |

- **Checke surtout** : 88, 77, 44-22, AKs-A9s, A7s, A5s, A3s, A2s, KQs-KTs, K6s, K5s, K3s, K2s, QJs, Q8s-Q5s, Q3s, JTs-J5s, T9s-T6s, 96s, 76s, 75s, 64s, 54s, AQo, AJo, A9o, A7o, A5o, A3o, KQo, KJo, K7o, Q8o, J8o, T9o, T8o
- **Mixte** : AA-QQ, A6s, A4s, K9s-K7s, K4s, QTs, Q9s, Q4s, 85s, 65s, AKo, ATo, A6o, A4o, A2o, KTo-K8o, QJo-Q9o, JTo, J9o
- **Mise surtout** : JJ-99, 66, 55, A8s, 98s, 97s, 87s, 86s, A8o, 98o

**BB face à la mise 75 %** : fold 39 %, call 47 %, relance 14 %.

- **Relance** : 66, 55, 87s, 74s, 97o, 87o
- **Paie** : 77, A9s-A6s, K8s, K7s, Q8s-Q5s, J8s, J6s, J5s, T8s-T5s, 98s, 96s, 95s, 86s, 85s, 76s, 75s, 65s-63s, 54s, 43s, A9o-A6o, K8o, Q8o, Q7o, J8o, J7o, T8o, 98o, 76o, 65o
- **Mixte** : AJs, K9s, K6s, Q9s, J9s, J7s, T9s, 97s, 84s, 53s, A5o, K9o, K7o-K5o, T9o, T7o
- **Couche** : 44-22, ATs, A5s-A2s, KQs-KTs, K5s-K2s, QJs, QTs, Q4s-Q2s, JTs, J4s, J3s, AJo, ATo, A4o-A2o, KQo-KTo, QJo-Q9o, JTo, J9o

**Turn, fréquence de deuxième mise de BTN (après mise 75 % payée, 75 % du pot) selon la carte :**

| A | K | Q | J | T | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 66 | 56 | 65 | 65 | 63 | 3 | 40 | 38 | 42 | 57 | 6 | 65 | 64 |

- **Turn T♣** (BTN mise 70 %). Mise : brelan ou mieux, quinte, double paire, overpaire, top paire gros kicker + tirage couleur, top paire gros kicker, top paire petit kicker, paire sous la carte haute, ventral, deux overcards, hauteur as, hauteur roi. Mixte : deuxième paire (43 %), paire basse + tirage couleur (51 %), paire basse (32 %), tirage couleur (45 %), quinte ouverte (33 %). Checke : aucune.
  - BB couche 49 %. Continue : quinte, double paire, top paire gros kicker + tirage couleur, top paire gros kicker, top paire petit kicker, paire basse + tirage couleur, petite paire servie, tirage couleur. Mixte : deuxième paire (54 %), paire basse (32 %). Couche : quinte ouverte, ventral, hauteur as.
- **Puis river 2♣ après T♣** (BTN fait tapis 72 %). Tapis : brelan ou mieux, quinte, double paire, overpaire, top paire gros kicker, top paire petit kicker, paire sous la carte haute, deux overcards, hauteur roi, air. Mixte : deuxième paire (36 %). Checke : paire basse, hauteur as.
  - BB couche 42 %. Paie : quinte, double paire, top paire gros kicker, deuxième paire. Mixte : paire basse (49 %), hauteur as (31 %). Couche : petite paire servie, deux overcards, hauteur roi, air.
- **Puis river K♠ après T♣** (BTN fait tapis 66 %). Tapis : couleur, brelan ou mieux, quinte, overpaire, top paire gros kicker, top paire petit kicker, deuxième paire, air. Mixte : double paire (31 %), paire sous la carte haute (51 %), petite paire servie (51 %), hauteur as (53 %). Checke : paire basse.
  - BB couche 41 %. Paie : couleur, quinte, double paire, deuxième paire. Mixte : paire basse (51 %), petite paire servie (60 %). Couche : hauteur as, air.
- **Turn 2♥** (BTN mise 64 %). Mise : brelan ou mieux, quinte, double paire, overpaire, top paire gros kicker, ventral. Mixte : top paire petit kicker (67 %), paire basse + tirage couleur (50 %), tirage couleur (44 %), hauteur as (64 %). Checke : deuxième paire, paire basse, quinte ouverte, deux overcards.
  - BB couche 44 %. Continue : quinte, double paire, top paire gros kicker, top paire petit kicker, paire sous la carte haute, paire basse + tirage couleur, tirage couleur. Mixte : deuxième paire (48 %), paire basse (30 %). Couche : quinte ouverte, ventral, hauteur as.

#### RNG-07. BTN contre BB, 40 BB, flop K♦ K♥ 5♣

Pot 6 BB, reste 37.5 BB. Équité de BTN : 57 %. **BTN** : check 32 %, mise 33 % 67 %, mise 75 % 1 %.

| Main de BTN | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 7 % | 92 % | 1 % |
| Overpaire | 100 % | 0 % | 0 % |
| Paire sous la carte haute | 44 % | 56 % | 1 % |
| Deuxième paire | 19 % | 80 % | 1 % |
| Petite paire servie | 34 % | 65 % | 0 % |
| Hauteur As | 46 % | 53 % | 0 % |
| Air | 27 % | 72 % | 1 % |

- **Checke surtout** : AA-JJ, A7s, A9o-A7o
- **Mixte** : TT, 44, 33, AQs-A8s, A6s, A4s, A3s, QJs-Q7s, Q5s, JTs-J7s, J5s, T9s, T8s, 87s, 86s, 76s, 64s, AQo-ATo, QJo, QTo, JTo
- **Mise surtout** : 99-55, 22, AKs, A5s, A2s, KQs-K2s, Q6s, Q4s, Q3s, J6s, T7s, T6s, 98s-96s, 85s, 75s, 65s, 54s, AKo, A6o-A2o, KQo-K7o, Q9o, Q8o, J9o, J8o, T9o, T8o, 98o

**BB face à la mise 33 %** : fold 48 %, call 22 %, relance 30 %.

- **Relance** : A5s, KQs-K6s, K4s, QJs, QTs, Q7s, JTs, J7s, T9s, 98s, 97s, 95s, 87s, 86s, 76s-74s, 64s, 54s, KQo-K6o, 65o
- **Paie** : ATs-A6s, K5s, Q5s, J5s, AJo-A8o, K5o
- **Mixte** : 77-22, AJs, A4s-A2s, K3s, K2s, Q9s, Q8s, Q6s, J9s, J8s, T7s, T5s, 96s, 85s, 65s, 53s, A7o, A5o, QJo, QTo, JTo, 76o
- **Couche** : Q4s-Q2s, J6s, J4s, J3s, T8s, T6s, 84s, 63s, 43s, A6o, A4o-A2o, Q9o-Q7o, J9o-J7o, T9o-T7o, 98o, 97o, 87o

**Turn, fréquence de deuxième mise de BTN (après mise 33 % payée, 75 % du pot) selon la carte :**

| A | K | Q | J | T | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 32 | 52 | 53 | 54 | 54 | 58 | 56 | 54 | 60 | 49 | 54 | 53 | 55 |

- **Turn 2♠** (BTN mise 56 %). Mise : brelan ou mieux, paire sous la carte haute, deuxième paire. Mixte : petite paire servie (37 %), ventral (31 %), air (59 %). Checke : paire basse, hauteur as.
  - BB couche 44 %. Continue : brelan ou mieux, paire sous la carte haute, deuxième paire, paire basse, petite paire servie, ventral. Mixte : hauteur as (40 %). Couche : air.
- **Puis river 8♥ après 2♠** (BTN fait tapis 45 %). Tapis : brelan ou mieux. Mixte : air (49 %). Checke : paire sous la carte haute, deuxième paire, paire basse, petite paire servie, hauteur as.
  - BB couche 58 %. Paie : brelan ou mieux, double paire, deuxième paire. Mixte : paire basse (40 %). Couche : petite paire servie, hauteur as.
- **Puis river A♥ après 2♠** (BTN fait tapis 42 %). Tapis : brelan ou mieux. Mixte : air (31 %). Checke : double paire, top paire petit kicker, paire basse, petite paire servie.
  - BB couche 58 %. Paie : brelan ou mieux, double paire. Mixte : aucune. Couche : top paire gros kicker, top paire petit kicker, paire basse, petite paire servie.
- **Turn Q♠** (BTN mise 56 %). Mise : brelan ou mieux, quinte ouverte, air. Mixte : deuxième paire (53 %), petite paire servie (34 %), ventral (60 %), hauteur as (33 %). Checke : paire basse.
  - BB couche 45 %. Continue : brelan ou mieux, double paire, deuxième paire, quinte ouverte, ventral. Mixte : paire basse (50 %), petite paire servie (52 %). Couche : hauteur as, air.

#### RNG-08. BTN contre BB, 40 BB, flop 9♦ 9♥ 2♣

Pot 6 BB, reste 37.5 BB. Équité de BTN : 58 %. **BTN** : check 37 %, mise 33 % 63 %, mise 75 % 0 %.

| Main de BTN | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 4 % | 95 % | 0 % |
| Overpaire | 77 % | 23 % | 0 % |
| Paire sous la carte haute | 22 % | 77 % | 1 % |
| Deuxième paire | 1 % | 99 % | 1 % |
| Deux overcards | 54 % | 46 % | 0 % |
| Hauteur As | 51 % | 49 % | 0 % |
| Hauteur Roi | 35 % | 65 % | 0 % |
| Air | 21 % | 79 % | 0 % |

- **Checke surtout** : AA, KK, 99, A7s, A6s, KTs, K8s, K7s, A7o, KQo, KJo
- **Mixte** : QQ-TT, 88, AQs, ATs, A8s, A5s-A3s, KQs, KJs, K6s, QJs, QTs, Q8s-Q6s, JTs, J8s, T8s, T7s, 87s, 86s, 76s, 54s, AKo-ATo, A8o, A6o-A4o, KTo, K8o, QJo, JTo
- **Mise surtout** : 77-22, AKs, AJs, A9s, A2s, K9s, K5s-K2s, Q9s, Q5s-Q3s, J9s, J7s-J5s, T9s, T6s, 98s-96s, 85s, 75s, 65s, 64s, A9o, A3o, A2o, K9o, K7o, QTo-Q8o, J9o, J8o, T9o, T8o, 98o

**BB face à la mise 33 %** : fold 52 %, call 10 %, relance 38 %.

- **Relance** : 77, 55-33, AJs, ATs, A2s, KQs-K9s, K7s, K2s, QJs-Q8s, Q2s, JTs-J7s, T9s-T7s, 98s-95s, 87s, 86s, 76s, 65s, 54s, AJo, A9o, A5o, A2o, K9o, Q9o, J9o, T9o, 98o, 97o
- **Paie** : 22
- **Mixte** : 66, A9s-A3s, K8s, K6s-K3s, Q7s, Q6s, T6s, 53s, 43s, ATo, A8o, A7o, A4o, KQo-KTo, QJo, JTo
- **Couche** : Q5s-Q3s, J6s-J3s, T5s, 85s, 84s, 75s, 74s, 64s, 63s, A6o, A3o, K8o-K5o, QTo, Q8o, Q7o, J8o, J7o, T8o, T7o, 87o, 76o, 65o

**Turn, fréquence de deuxième mise de BTN (après mise 33 % payée, 75 % du pot) selon la carte :**

| A | K | Q | J | T | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 30 | 48 | 58 | 56 | 57 | 62 | 48 | 60 | 66 | 64 | 68 | 71 | 66 |

- **Turn Q♠** (BTN mise 61 %). Mise : brelan ou mieux, quinte ouverte, ventral, hauteur roi. Mixte : top paire gros kicker (69 %), top paire petit kicker (50 %), petite paire servie (42 %), air (69 %). Checke : paire sous la carte haute, paire basse, hauteur as.
  - BB couche 44 %. Continue : brelan ou mieux, double paire, top paire gros kicker, top paire petit kicker, paire basse, petite paire servie, quinte ouverte, ventral. Mixte : aucune. Couche : hauteur as, hauteur roi, air.
- **Puis river 6♥ après Q♠** (BTN fait tapis 47 %). Tapis : brelan ou mieux. Mixte : top paire gros kicker (56 %), air (53 %). Checke : top paire petit kicker, paire basse, petite paire servie, hauteur as, hauteur roi.
  - BB couche 56 %. Paie : brelan ou mieux, double paire, top paire gros kicker, paire basse. Mixte : top paire petit kicker (60 %). Couche : petite paire servie, hauteur as, hauteur roi.
- **Puis river K♥ après Q♠** (BTN fait tapis 47 %). Tapis : brelan ou mieux, quinte. Mixte : double paire (49 %), air (68 %). Checke : top paire gros kicker, top paire petit kicker, deuxième paire, petite paire servie, hauteur as.
  - BB couche 56 %. Paie : brelan ou mieux, double paire, top paire petit kicker, paire basse. Mixte : top paire gros kicker (60 %). Couche : deuxième paire, petite paire servie, hauteur as.
- **Turn 5♠** (BTN mise 65 %). Mise : brelan ou mieux, overpaire, paire sous la carte haute, deuxième paire, paire basse, petite paire servie, air. Mixte : deux overcards (51 %), hauteur roi (50 %). Checke : ventral, hauteur as.
  - BB couche 45 %. Continue : brelan ou mieux, paire sous la carte haute, deuxième paire, paire basse, petite paire servie, ventral. Mixte : hauteur as (48 %). Couche : deux overcards, hauteur roi, air.

#### RNG-09. BTN contre BB, 40 BB, flop 9♥ 6♥ 2♥

Pot 6 BB, reste 37.5 BB. Équité de BTN : 54 %. **BTN** : check 41 %, mise 33 % 40 %, mise 75 % 20 %.

| Main de BTN | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Couleur | 26 % | 63 % | 11 % |
| Brelan ou mieux | 14 % | 64 % | 22 % |
| Double paire | 54 % | 17 % | 29 % |
| Overpaire | 21 % | 33 % | 46 % |
| Top paire gros kicker + tirage couleur | 20 % | 44 % | 35 % |
| Top paire petit kicker + tirage couleur | 36 % | 42 % | 21 % |
| Top paire gros kicker | 21 % | 36 % | 43 % |
| Top paire petit kicker | 57 % | 36 % | 7 % |
| Paire sous la carte haute | 70 % | 27 % | 3 % |
| Deuxième paire + tirage couleur | 17 % | 53 % | 30 % |
| Deuxième paire | 54 % | 36 % | 10 % |
| Paire basse + tirage couleur | 13 % | 40 % | 47 % |
| Paire basse | 18 % | 44 % | 37 % |
| Petite paire servie | 78 % | 17 % | 4 % |
| Tirage couleur | 42 % | 42 % | 16 % |
| Quinte ouverte | 57 % | 43 % | 0 % |
| Ventral | 43 % | 28 % | 29 % |
| Deux overcards | 40 % | 28 % | 32 % |
| Hauteur As | 58 % | 32 % | 10 % |
| Hauteur Roi | 32 % | 58 % | 11 % |
| Air | 33 % | 57 % | 10 % |

- **Checke surtout** : 88, 55, 44, AKs-AJs, T6s, 86s, 76s, AJo, ATo, A8o
- **Mixte** : AA, KK, 77, 33, ATs, A8s, A7s, KQs-KTs, K8s-K6s, K2s, QJs, Q9s-Q6s, J9s-J6s, T9s-T7s, 98s-96s, 87s, 85s, 75s, 65s, 64s, AKo, AQo, A7o, KQo-KTo, K8o, K7o, QJo, QTo, Q8o, J9o, J8o, T9o, T8o, 98o
- **Mise surtout** : QQ-99, 66, 22, A9s, A6s-A2s, K9s, K5s-K3s, QTs, Q5s-Q3s, JTs, J5s, 54s, A9o, A6o-A2o, K9o, Q9o, JTo

**BB face à la mise 33 %** : fold 34 %, call 50 %, relance 17 %.

- **Relance** : 66, 22, 96s
- **Paie** : 77, 55-33, AJs, ATs, A6s, A2s, K9s, K6s, K2s, Q9s, Q6s, Q2s, J9s, J6s, T9s, 98s, 97s, 95s, 87s, 86s, 76s, 64s, 63s, 54s, 53s, AJo, ATo, A6o, A2o, K9o, K6o, Q9o, J9o, T9o, 98o, 97o, 76o, 65o
- **Mixte** : A9s, T8s-T6s, 65s, 43s, A9o-A7o, A5o-A3o, KQo-KTo, K8o, K7o, K5o, QJo, QTo, Q8o, Q7o, JTo, J8o, J7o, T8o, T7o, 87o
- **Couche** : A8s, A7s, A5s-A3s, KQs-KTs, K8s, K7s, K5s-K3s, QJs, QTs, Q8s, Q7s, Q5s-Q3s, JTs, J8s, J7s, J5s-J3s, T5s, 85s, 84s, 75s, 74s

**Turn, fréquence de deuxième mise de BTN (après mise 33 % payée, 75 % du pot) selon la carte :**

| A | K | Q | J | T | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 56 | 45 | 53 | 51 | 44 | 35 | 45 | 45 | 30 | 43 | 49 | 51 | 48 |

- **Turn K♣** (BTN mise 51 %). Mise : couleur, brelan ou mieux, double paire, overpaire, top paire gros kicker + tirage couleur, top paire petit kicker + tirage couleur, ventral. Mixte : top paire petit kicker (43 %), paire basse + tirage couleur (38 %), tirage couleur (54 %), hauteur as (44 %), air (56 %). Checke : paire sous la carte haute, deuxième paire + tirage couleur, deuxième paire, paire basse, petite paire servie, quinte ouverte.
  - BB couche 47 %. Continue : couleur, double paire, top paire gros kicker + tirage couleur, top paire petit kicker + tirage couleur, deuxième paire + tirage couleur, deuxième paire, paire basse + tirage couleur. Mixte : petite paire servie (51 %), tirage couleur (32 %). Couche : paire basse, quinte ouverte, ventral, hauteur as.
- **Puis river 4♠ après K♣** (BTN fait tapis 53 %). Tapis : couleur, brelan ou mieux, double paire, overpaire, top paire gros kicker. Mixte : air (45 %). Checke : top paire petit kicker, paire sous la carte haute, deuxième paire, paire basse, petite paire servie, hauteur as.
  - BB couche 56 %. Paie : couleur, brelan ou mieux, double paire, top paire gros kicker, top paire petit kicker. Mixte : paire basse (56 %). Couche : deuxième paire, petite paire servie, hauteur as, air.
- **Puis river T♠ après K♣** (BTN fait tapis 48 %). Tapis : couleur, brelan ou mieux, quinte, double paire. Mixte : hauteur as (33 %), air (53 %). Checke : overpaire, top paire gros kicker, top paire petit kicker, paire sous la carte haute, deuxième paire, paire basse, petite paire servie.
  - BB couche 56 %. Paie : couleur, quinte, double paire, top paire gros kicker, top paire petit kicker. Mixte : aucune. Couche : deuxième paire, paire basse, petite paire servie, hauteur as.
- **Turn 3♥** (BTN mise 40 %). Mise : petite paire servie, deux overcards, air. Mixte : couleur (44 %), ventral (51 %), hauteur as (64 %), hauteur roi (65 %). Checke : brelan ou mieux, quinte, overpaire, top paire gros kicker, top paire petit kicker, deuxième paire, paire basse, quinte ouverte.
  - BB couche 46 %. Continue : couleur, brelan ou mieux, quinte, double paire. Mixte : aucune. Couche : top paire gros kicker, top paire petit kicker, deuxième paire, paire basse, petite paire servie, quinte ouverte, ventral, hauteur as.

#### RNG-10. UTG contre BB, 40 BB, flop A♦ 8♥ 3♣

Pot 6 BB, reste 37.5 BB. Équité de UTG : 63 %. **UTG** : check 27 %, mise 33 % 67 %, mise 75 % 7 %.

| Main de UTG | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 0 % | 99 % | 0 % |
| Double paire | 5 % | 81 % | 14 % |
| Top paire gros kicker | 14 % | 73 % | 12 % |
| Top paire petit kicker | 49 % | 49 % | 3 % |
| Paire sous la carte haute | 46 % | 52 % | 2 % |
| Deuxième paire | 5 % | 91 % | 4 % |
| Petite paire servie | 23 % | 70 % | 7 % |
| Hauteur Roi | 28 % | 67 % | 5 % |
| Air | 14 % | 73 % | 13 % |

- **Checke surtout** : KK
- **Mixte** : QQ-TT, 77, 66, A9s, A7s-A4s, A2s, KQs-KTs, AJo, ATo
- **Mise surtout** : AA, 99, 88, 55, 44, AKs-ATs, A8s, A3s, K9s, K8s, QJs-Q9s, JTs, J9s, T9s, 98s, 87s, AKo, AQo, KQo, KJo

**BB face à la mise 33 %** : fold 52 %, call 35 %, relance 14 %.

- **Relance** : 88, 33, A8s, A3s, 87s, 86s, 54s, 53s, A8o
- **Paie** : JJ-99, 77, 66, AQs-A9s, A7s-A4s, A2s, K8s, K3s, Q8s, J8s, 98s, AQo-A9o, A5o
- **Mixte** : 55, 44, 22, KQs, QJs, QTs, JTs, T9s, T8s, 85s
- **Couche** : KJs-K9s, K7s-K4s, K2s, Q9s, Q7s-Q5s, J9s, J7s, T7s, 97s, 96s, 76s, 75s, 65s, 64s, KQo-KTo, QJo, QTo, JTo, T9o

**Turn, fréquence de deuxième mise de UTG (après mise 33 % payée, 75 % du pot) selon la carte :**

| A | K | Q | J | T | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 33 | 41 | 45 | 42 | 38 | 34 | 24 | 44 | 42 | 42 | 45 | 41 | 40 |

- **Turn 5♠** (UTG mise 40 %). Mise : brelan ou mieux, double paire, top paire gros kicker. Mixte : petite paire servie (53 %), hauteur roi (35 %), air (34 %). Checke : top paire petit kicker, paire sous la carte haute, deuxième paire.
  - BB couche 49 %. Continue : brelan ou mieux, double paire, top paire gros kicker, top paire petit kicker. Mixte : deuxième paire (34 %). Couche : paire sous la carte haute, paire basse, petite paire servie, hauteur roi, air.
- **Puis river 9♥ après 5♠** (UTG fait tapis 34 %). Tapis : brelan ou mieux, double paire. Mixte : hauteur roi (33 %). Checke : top paire gros kicker, top paire petit kicker, deuxième paire, petite paire servie, air.
  - BB couche 54 %. Paie : double paire. Mixte : top paire petit kicker (35 %). Couche : top paire gros kicker, paire basse.
- **Puis river K♥ après 5♠** (UTG fait tapis 76 %). Tapis : brelan ou mieux, double paire, top paire gros kicker, air. Mixte : petite paire servie (58 %). Checke : top paire petit kicker, deuxième paire.
  - BB couche 54 %. Paie : brelan ou mieux, double paire. Mixte : top paire gros kicker (44 %), top paire petit kicker (35 %). Couche : paire basse.
- **Turn J♠** (UTG mise 42 %). Mise : double paire, top paire gros kicker, ventral. Mixte : brelan ou mieux (68 %), quinte ouverte (59 %), hauteur roi (34 %). Checke : top paire petit kicker, paire sous la carte haute, deuxième paire, paire basse, petite paire servie.
  - BB couche 48 %. Continue : brelan ou mieux, double paire, top paire gros kicker, top paire petit kicker. Mixte : deuxième paire (59 %), quinte ouverte (59 %). Couche : paire basse, petite paire servie, ventral.

#### RNG-11. UTG contre BB, 40 BB, flop K♦ Q♥ 7♣

Pot 6 BB, reste 37.5 BB. Équité de UTG : 58 %. **UTG** : check 23 %, mise 33 % 14 %, mise 75 % 63 %.

| Main de UTG | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 9 % | 28 % | 63 % |
| Double paire | 0 % | 1 % | 99 % |
| Overpaire | 0 % | 6 % | 94 % |
| Top paire gros kicker | 1 % | 13 % | 86 % |
| Top paire petit kicker | 29 % | 10 % | 61 % |
| Deuxième paire | 41 % | 18 % | 41 % |
| Paire basse | 27 % | 15 % | 58 % |
| Petite paire servie | 42 % | 13 % | 45 % |
| Quinte ouverte | 14 % | 16 % | 70 % |
| Ventral | 9 % | 10 % | 81 % |
| Hauteur As | 25 % | 18 % | 57 % |
| Air | 37 % | 36 % | 27 % |

- **Checke surtout** : 99
- **Mixte** : JJ, TT, 88, A9s-A7s, K9s, QJs-Q9s, 98s, AQo
- **Mise surtout** : AA-QQ, 77-44, AKs-ATs, A6s-A2s, KQs-KTs, K8s, JTs, J9s, T9s, 87s, AKo, AJo, ATo, KQo, KJo

**BB face à la mise 75 %** : fold 53 %, call 41 %, relance 6 %.

- **Relance** : KQs, KQo
- **Paie** : 77, AQs-ATs, A7s, KJs-K2s, QJs-Q8s, Q6s, Q5s, JTs, J7s, T7s, 97s, 87s, 76s, 75s, AQo, AJo, KJo, KTo, QJo, QTo, JTo
- **Mixte** : Q7s, T9s, ATo
- **Couche** : JJ-88, 66-22, A9s, A8s, A6s-A2s, J9s, J8s, T8s, 98s, 96s, 86s, 85s, 65s, 64s, 54s, 53s, A9o, A8o, A5o, T9o

**Turn, fréquence de deuxième mise de UTG (après mise 75 % payée, 75 % du pot) selon la carte :**

| A | K | Q | J | T | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 49 | 32 | 19 | 65 | 64 | 34 | 62 | 45 | 60 | 60 | 64 | 56 | 57 |

- **Turn 2♠** (UTG mise 55 %). Mise : brelan ou mieux, double paire, overpaire, top paire gros kicker, hauteur as, air. Mixte : top paire petit kicker (40 %), ventral (47 %). Checke : deuxième paire, paire basse, petite paire servie, quinte ouverte.
  - BB couche 43 %. Continue : brelan ou mieux, double paire, top paire gros kicker, top paire petit kicker. Mixte : deuxième paire (69 %). Couche : paire basse, quinte ouverte, ventral.
- **Puis river 5♥ après 2♠** (UTG fait tapis 71 %). Tapis : brelan ou mieux, double paire, overpaire, top paire gros kicker. Mixte : paire basse (55 %), petite paire servie (50 %), air (62 %). Checke : top paire petit kicker, hauteur as.
  - BB couche 39 %. Paie : brelan ou mieux, double paire, top paire gros kicker, top paire petit kicker. Mixte : aucune. Couche : deuxième paire, paire basse, air.
- **Puis river A♥ après 2♠** (UTG fait tapis 86 %). Tapis : brelan ou mieux, double paire, top paire gros kicker, top paire petit kicker, petite paire servie, air. Mixte : aucune. Checke : deuxième paire.
  - BB couche 57 %. Paie : brelan ou mieux, quinte, double paire. Mixte : deuxième paire (49 %). Couche : paire basse.
- **Turn J♠** (UTG mise 70 %). Mise : brelan ou mieux, quinte, double paire, overpaire. Mixte : top paire gros kicker (64 %), top paire petit kicker (46 %), deuxième paire (67 %), paire basse (61 %), petite paire servie (60 %), ventral (49 %). Checke : aucune.
  - BB couche 46 %. Continue : brelan ou mieux, quinte, double paire. Mixte : top paire petit kicker (46 %), deuxième paire (57 %). Couche : paire basse.

#### RNG-12. UTG contre BB, 40 BB, flop 7♠ 6♠ 4♦

Pot 6 BB, reste 37.5 BB. Équité de UTG : 54 %. **UTG** : check 37 %, mise 33 % 34 %, mise 75 % 29 %.

| Main de UTG | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 7 % | 51 % | 43 % |
| Overpaire | 27 % | 33 % | 40 % |
| Top paire gros kicker | 11 % | 53 % | 35 % |
| Top paire petit kicker | 39 % | 53 % | 7 % |
| Deuxième paire | 40 % | 40 % | 21 % |
| Paire basse + tirage couleur | 24 % | 44 % | 31 % |
| Paire basse | 45 % | 40 % | 16 % |
| Petite paire servie | 43 % | 48 % | 9 % |
| Tirage couleur | 26 % | 46 % | 28 % |
| Quinte ouverte | 48 % | 50 % | 2 % |
| Ventral | 58 % | 40 % | 3 % |
| Deux overcards | 30 % | 30 % | 40 % |
| Hauteur As | 54 % | 26 % | 20 % |

- **Checke surtout** : AJs, ATs, 98s
- **Mixte** : AA, KK, 99, 55, AKs, AQs, A9s, A8s, A6s, A4s, A3s, KQs, KJs, K8s, T9s, 87s, AKo-ATo, KQo
- **Mise surtout** : QQ-TT, 88-66, 44, A7s, A5s, A2s, KTs, K9s, QJs-Q9s, JTs, J9s, KJo

**BB face à la mise 33 %** : fold 35 %, call 38 %, relance 27 %.

- **Relance** : JJ, 88-66, 44, 33, K5s, Q5s, 85s, 75s, 65s, 53s
- **Paie** : 99, 55, 22, AQs, A7s, A6s, A4s, K7s, K6s, K4s, Q7s, Q6s, J7s, T7s, 98s, 96s, 86s, 64s, 54s, AQo
- **Mixte** : TT, AJs-A8s, A5s, A3s, KQs, K8s, K3s, Q8s, J8s, T9s, T8s, 97s, 87s, 76s, AJo, A8o, A5o, KQo, T9o
- **Couche** : A2s, KJs-K9s, K2s, QJs-Q9s, JTs, J9s, ATo, A9o, KJo, KTo, QJo, QTo, JTo

**Turn, fréquence de deuxième mise de UTG (après mise 33 % payée, 75 % du pot) selon la carte :**

| A | K | Q | J | T | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 57 | 71 | 65 | 72 | 64 | 61 | 34 | 46 | 46 | 25 | 62 | 46 | 61 |

- **Turn T♣** (UTG mise 65 %). Mise : brelan ou mieux, quinte, overpaire, top paire gros kicker + tirage couleur, top paire petit kicker + tirage couleur, top paire petit kicker, paire sous la carte haute, tirage couleur, ventral, deux overcards. Mixte : top paire gros kicker (61 %), quinte ouverte (70 %), hauteur as (32 %). Checke : deuxième paire, paire basse + tirage couleur, paire basse, petite paire servie.
  - BB couche 41 %. Continue : brelan ou mieux, quinte, double paire, overpaire, top paire gros kicker + tirage couleur, top paire petit kicker + tirage couleur, top paire gros kicker, top paire petit kicker, paire sous la carte haute, deuxième paire, paire basse + tirage couleur, tirage couleur. Mixte : paire basse (58 %), petite paire servie (49 %), quinte ouverte (38 %). Couche : ventral, deux overcards, hauteur as.
- **Puis river 2♣ après T♣** (UTG fait tapis 71 %). Tapis : brelan ou mieux, quinte, overpaire, top paire gros kicker, top paire petit kicker, deux overcards, hauteur roi, air. Mixte : paire sous la carte haute (57 %), deuxième paire (43 %). Checke : paire basse, hauteur as.
  - BB couche 57 %. Paie : quinte, double paire, overpaire, top paire gros kicker, top paire petit kicker. Mixte : paire sous la carte haute (42 %), deuxième paire (38 %), paire basse (53 %). Couche : petite paire servie, deux overcards, hauteur as, hauteur roi, air.
- **Puis river K♠ après T♣** (UTG fait tapis 51 %). Tapis : couleur, brelan ou mieux, quinte, air. Mixte : hauteur as (66 %). Checke : overpaire, top paire gros kicker, top paire petit kicker, paire sous la carte haute, deuxième paire, paire basse, petite paire servie.
  - BB couche 59 %. Paie : couleur, quinte, double paire. Mixte : deuxième paire (36 %). Couche : paire sous la carte haute, paire basse, petite paire servie, hauteur as.
- **Turn Q♥** (UTG mise 67 %). Mise : brelan ou mieux, overpaire, top paire gros kicker + tirage couleur, top paire petit kicker + tirage couleur, top paire gros kicker, top paire petit kicker, tirage couleur, quinte ouverte, ventral, hauteur roi. Mixte : paire sous la carte haute (51 %), deuxième paire (52 %), hauteur as (45 %), air (51 %). Checke : paire basse + tirage couleur, paire basse, petite paire servie.
  - BB couche 44 %. Continue : double paire, top paire gros kicker + tirage couleur, top paire petit kicker + tirage couleur, top paire gros kicker, top paire petit kicker, paire sous la carte haute, paire basse + tirage couleur, tirage couleur. Mixte : deuxième paire (68 %), paire basse (50 %), petite paire servie (49 %), quinte ouverte (42 %). Couche : ventral, hauteur as, hauteur roi.

#### RNG-13. BTN a 3-bet, CO a payé, 60 BB, flop A♦ T♥ 3♣

Pot 16.5 BB, reste 53 BB. Équité de BTN : 60 %. **BTN** : check 0 %, mise 25 % 100 %, mise 67 % 0 %.

| Main de BTN | Check | Mise 25 % | Mise 67 % |
|---|---|---|---|
| Brelan ou mieux | 0 % | 100 % | 0 % |
| Double paire | 0 % | 100 % | 0 % |
| Top paire gros kicker | 0 % | 100 % | 0 % |
| Top paire petit kicker | 0 % | 100 % | 0 % |
| Paire sous la carte haute | 0 % | 100 % | 0 % |
| Deuxième paire | 0 % | 100 % | 0 % |
| Ventral | 0 % | 100 % | 0 % |
| Hauteur Roi | 0 % | 100 % | 0 % |
| Air | 0 % | 100 % | 0 % |

- **Mise surtout** : toute la range

**CO face à la mise 25 %** : fold 48 %, call 27 %, relance 25 %.

- **Relance** : TT, AQs, ATs, JTs, AQo
- **Paie** : A5s, A4s, KJs, KTs, KQo
- **Mixte** : AJs, A9s, KQs, QJs, QTs, T9s, AJo
- **Couche** : JJ, 99-44, 98s, 87s, 76s, 65s

**Turn, fréquence de deuxième mise de BTN (après mise 25 % payée, 75 % du pot) selon la carte :**

| A | K | Q | J | T | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 63 | 56 | 37 | 1 | 25 | 49 | 52 | 52 | 53 | 51 | 51 | 51 | 56 |

- **Turn 5♠** (BTN mise 55 %). Mise : double paire, top paire gros kicker, hauteur roi, air. Mixte : brelan ou mieux (44 %), ventral (56 %). Checke : top paire petit kicker, paire sous la carte haute, deuxième paire, paire basse.
  - CO couche 53 %. Continue : brelan ou mieux, double paire, top paire gros kicker, top paire petit kicker, petite paire servie. Mixte : deuxième paire (44 %). Couche : paire sous la carte haute, ventral.
- **Puis river 7♥ après 5♠** (BTN fait tapis 57 %). Tapis : brelan ou mieux, double paire, top paire gros kicker. Mixte : air (60 %). Checke : top paire petit kicker, deuxième paire, paire basse, hauteur roi.
  - CO couche 38 %. Paie : double paire, top paire gros kicker, top paire petit kicker. Mixte : aucune. Couche : deuxième paire, petite paire servie, hauteur roi.
- **Puis river K♥ après 5♠** (BTN fait tapis 69 %). Tapis : brelan ou mieux, quinte, double paire, paire basse, air. Mixte : top paire gros kicker (51 %). Checke : top paire petit kicker, deuxième paire.
  - CO couche 50 %. Paie : double paire, top paire gros kicker. Mixte : aucune. Couche : top paire petit kicker, deuxième paire, paire basse, petite paire servie.
- **Turn Q♠** (BTN mise 40 %). Mise : brelan ou mieux, quinte, petite paire servie, ventral. Mixte : double paire (41 %), paire basse (38 %). Checke : top paire gros kicker, top paire petit kicker, paire sous la carte haute, deuxième paire, quinte ouverte.
  - CO couche 49 %. Continue : quinte, double paire, top paire gros kicker. Mixte : deuxième paire (41 %). Couche : top paire petit kicker, paire basse, petite paire servie.

#### RNG-14. BTN a 3-bet, CO a payé, 60 BB, flop Q♠ 8♠ 4♦

Pot 16.5 BB, reste 53 BB. Équité de BTN : 47 %. **BTN** : check 62 %, mise 25 % 20 %, mise 67 % 19 %.

| Main de BTN | Check | Mise 25 % | Mise 67 % |
|---|---|---|---|
| Brelan ou mieux | 94 % | 6 % | 0 % |
| Double paire | 39 % | 44 % | 17 % |
| Overpaire | 5 % | 34 % | 61 % |
| Top paire gros kicker | 58 % | 25 % | 17 % |
| Top paire petit kicker | 79 % | 18 % | 3 % |
| Paire sous la carte haute | 81 % | 19 % | 0 % |
| Deuxième paire | 65 % | 32 % | 3 % |
| Paire basse + tirage couleur | 56 % | 44 % | 0 % |
| Paire basse | 43 % | 21 % | 36 % |
| Tirage couleur | 50 % | 23 % | 27 % |
| Hauteur As | 72 % | 13 % | 14 % |
| Hauteur Roi | 66 % | 16 % | 18 % |

- **Checke surtout** : QQ-TT, AKs, AJs, A9s, A7s, Q9s, J8s, T8s, AJo, KQo, QTo
- **Mixte** : AQs, A8s, A6s-A2s, K8s-K4s, Q8s, AKo, AQo, ATo, A9o, KJo, KTo, QJo
- **Mise surtout** : AA, KK

**CO face à la mise 25 %** : fold 13 %, call 70 %, relance 17 %.

- **Relance** : 44
- **Paie** : JJ-99, 77-55, A4s, KQs, QJs, QTs, JTs, T9s, 98s, 87s, 76s, 65s, KQo
- **Mixte** : 88, AQs-ATs, A5s, KJs, KTs, AQo, AJo
- **Couche** : A9s

**Turn, fréquence de deuxième mise de BTN (après mise 25 % payée, 75 % du pot) selon la carte :**

| A | K | Q | J | T | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 46 | 65 | 41 | 52 | 55 | 39 | 71 | 49 | 56 | 52 | 73 | 65 | 65 |

- **Turn 2♣** (BTN mise 66 %). Mise : brelan ou mieux, double paire, overpaire, top paire gros kicker, paire basse + tirage couleur, tirage couleur, hauteur as, hauteur roi. Mixte : aucune. Checke : top paire petit kicker, paire sous la carte haute, deuxième paire, paire basse, ventral.
  - CO couche 50 %. Continue : brelan ou mieux, top paire gros kicker, top paire petit kicker, deuxième paire, paire basse + tirage couleur, paire basse, tirage couleur, quinte ouverte. Mixte : paire sous la carte haute (30 %). Couche : petite paire servie, ventral, hauteur as, hauteur roi.
- **Puis river 6♥ après 2♣** (BTN fait tapis 65 %). Tapis : brelan ou mieux, double paire, overpaire, top paire gros kicker. Mixte : hauteur roi (69 %). Checke : deuxième paire, paire basse, hauteur as.
  - CO couche 37 %. Paie : brelan ou mieux, top paire gros kicker, top paire petit kicker. Mixte : deuxième paire (55 %), paire basse (62 %). Couche : paire sous la carte haute, petite paire servie, hauteur as, hauteur roi, air.
- **Puis river A♥ après 2♣** (BTN fait tapis 72 %). Tapis : brelan ou mieux, double paire, top paire gros kicker, paire basse, hauteur roi. Mixte : top paire petit kicker (68 %). Checke : paire sous la carte haute, deuxième paire.
  - CO couche 45 %. Paie : brelan ou mieux, double paire, top paire gros kicker, top paire petit kicker. Mixte : deuxième paire (46 %), paire basse (60 %). Couche : petite paire servie, hauteur roi, air.
- **Turn K♠** (BTN mise 42 %). Mise : couleur, brelan ou mieux, hauteur as. Mixte : overpaire (42 %), top paire gros kicker + tirage couleur (45 %), top paire petit kicker + tirage couleur (52 %), paire basse (43 %), tirage couleur (56 %), ventral (65 %). Checke : double paire, top paire gros kicker, top paire petit kicker, deuxième paire + tirage couleur, deuxième paire, petite paire servie.
  - CO couche 62 %. Continue : couleur, brelan ou mieux, double paire, top paire gros kicker, deuxième paire + tirage couleur. Mixte : petite paire servie (32 %), tirage couleur (62 %). Couche : deuxième paire, paire basse, quinte ouverte, ventral, hauteur as.

#### RNG-15. BTN a 3-bet, CO a payé, 60 BB, flop 6♠ 4♠ 2♦

Pot 16.5 BB, reste 53 BB. Équité de BTN : 48 %. **BTN** : check 70 %, mise 25 % 28 %, mise 67 % 2 %.

| Main de BTN | Check | Mise 25 % | Mise 67 % |
|---|---|---|---|
| Overpaire | 47 % | 47 % | 6 % |
| Top paire gros kicker | 52 % | 44 % | 5 % |
| Deuxième paire | 83 % | 17 % | 0 % |
| Paire basse + tirage couleur | 99 % | 1 % | 0 % |
| Paire basse | 95 % | 5 % | 0 % |
| Tirage couleur | 64 % | 33 % | 2 % |
| Ventral | 92 % | 8 % | 0 % |
| Deux overcards | 74 % | 23 % | 3 % |
| Hauteur As | 73 % | 26 % | 1 % |

- **Checke surtout** : AQs, AJs, A9s, A5s-A2s, K7s-K4s, Q9s, Q8s, J8s, T8s, AQo-ATo, KQo-KTo
- **Mixte** : AA, KK, JJ, TT, AKs, A8s, A7s, K8s, AKo, A9o, QJo, QTo
- **Mise surtout** : QQ, A6s

**CO face à la mise 25 %** : fold 19 %, call 57 %, relance 25 %.

- **Relance** : 77, 44
- **Paie** : TT-88, 55, AQs, AJs, A4s, 87s, 76s, AQo, AJo
- **Mixte** : JJ, 66, ATs, A9s, A5s, KQs-KTs, T9s, 98s, 65s, KQo
- **Couche** : QJs, QTs, JTs

**Turn, fréquence de deuxième mise de BTN (après mise 25 % payée, 75 % du pot) selon la carte :**

| A | K | Q | J | T | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 34 | 86 | 46 | 65 | 58 | 54 | 48 | 45 | 60 | 32 | 58 | 37 | 51 |

- **Turn T♣** (BTN mise 58 %). Mise : overpaire, deuxième paire, deux overcards, hauteur roi. Mixte : top paire gros kicker (41 %), tirage couleur (67 %), air (53 %). Checke : brelan ou mieux, paire basse, ventral, hauteur as.
  - CO couche 47 %. Continue : brelan ou mieux, overpaire, top paire gros kicker + tirage couleur, top paire petit kicker + tirage couleur, top paire gros kicker, deuxième paire, paire basse, petite paire servie, tirage couleur. Mixte : paire sous la carte haute (42 %), quinte ouverte (35 %). Couche : ventral, deux overcards, hauteur as.
- **Puis river 9♥ après T♣** (BTN fait tapis 67 %). Tapis : overpaire, top paire gros kicker, hauteur roi, air. Mixte : deux overcards (49 %). Checke : deuxième paire, paire basse, hauteur as.
  - CO couche 35 %. Paie : brelan ou mieux, quinte, overpaire, top paire gros kicker, deuxième paire. Mixte : paire basse (49 %), petite paire servie (44 %), hauteur as (50 %). Couche : deux overcards.
- **Puis river K♠ après T♣** (BTN fait tapis 72 %). Tapis : couleur, brelan ou mieux, double paire, top paire gros kicker, deuxième paire, air. Mixte : overpaire (69 %), top paire petit kicker (46 %), paire sous la carte haute (52 %), hauteur as (45 %). Checke : paire basse.
  - CO couche 38 %. Paie : couleur, brelan ou mieux, double paire, paire sous la carte haute, deuxième paire. Mixte : paire basse (57 %), petite paire servie (59 %). Couche : hauteur as, air.
- **Turn A♣** (BTN mise 38 %). Mise : double paire, top paire gros kicker + tirage couleur, top paire gros kicker, deuxième paire, tirage couleur. Mixte : ventral (66 %), hauteur roi (48 %), air (57 %). Checke : brelan ou mieux, top paire petit kicker + tirage couleur, top paire petit kicker, paire sous la carte haute, paire basse.
  - CO couche 49 %. Continue : brelan ou mieux, double paire, top paire gros kicker + tirage couleur, top paire petit kicker + tirage couleur, top paire gros kicker, top paire petit kicker, deuxième paire, petite paire servie. Mixte : tirage couleur (48 %). Couche : paire sous la carte haute, ventral, hauteur roi.

---

## 14D. Postflop en Expresso, 18 BB

34 flops résolus au solveur (source `S2`) avec **tes** ranges préflop à 18-20 BB (section 5C). C'est la partie à utiliser en Expresso, avant 14C.

### 14D.1 Hypothèses

- Tapis de 18 BB, sans ante, sans ICM, sans prime.
- Tailles testées : 33 et 75 % au flop (50 % en pot limpé), 60 % à la turn, 60 % ou tapis à la river. Relances à 2,7 fois la mise.
- Précision : 0,4 à 0,8 % du pot, environ 1 % en pot limpé.
- Entre 10 et 15 BB, prendre plutôt 14E. En dessous, le pot engage déjà presque tout.
- En pot relancé avec l'agresseur en position, la grosse blinde checke toujours au flop.

### 14D.2 Vue d'ensemble

| ID | Pot | Flop | Équité agresseur | Check | Petite mise | Grosse mise | Folds face à la mise principale |
|---|---|---|---|---|---|---|---|
| SPN-01 | Tête-à-tête, SB relance 2x, BB paie | A♦ 7♥ 2♣ | 58 % | 16 % | 68 % | 16 % | 46 % |
| SPN-02 | Tête-à-tête, SB relance 2x, BB paie | K♦ 8♥ 3♣ | 60 % | 17 % | 78 % | 5 % | 48 % |
| SPN-03 | Tête-à-tête, SB relance 2x, BB paie | A♠ T♠ 4♦ | 62 % | 25 % | 60 % | 15 % | 52 % |
| SPN-04 | Tête-à-tête, SB relance 2x, BB paie | Q♠ J♠ 7♦ | 60 % | 27 % | 45 % | 28 % | 43 % |
| SPN-05 | Tête-à-tête, SB relance 2x, BB paie | J♠ 5♠ 4♦ | 58 % | 23 % | 49 % | 28 % | 38 % |
| SPN-06 | Tête-à-tête, SB relance 2x, BB paie | T♦ 7♥ 4♣ | 58 % | 23 % | 37 % | 40 % | 50 % |
| SPN-07 | Tête-à-tête, SB relance 2x, BB paie | 8♠ 6♠ 5♦ | 52 % | 44 % | 30 % | 26 % | 23 % |
| SPN-08 | Tête-à-tête, SB relance 2x, BB paie | 6♦ 4♥ 3♣ | 52 % | 48 % | 21 % | 31 % | 44 % |
| SPN-09 | Tête-à-tête, SB relance 2x, BB paie | K♦ K♥ 5♣ | 62 % | 21 % | 72 % | 7 % | 58 % |
| SPN-10 | Tête-à-tête, SB relance 2x, BB paie | 9♦ 9♥ 2♣ | 60 % | 18 % | 68 % | 14 % | 57 % |
| SPN-11 | Tête-à-tête, SB relance 2x, BB paie | 9♥ 6♥ 2♥ | 55 % | 23 % | 66 % | 12 % | 34 % |
| SPN-12 | 3 joueurs, BTN ouvre 2x, BB paie | A♦ 7♥ 2♣ | 61 % | 2 % | 74 % | 24 % | 54 % |
| SPN-13 | 3 joueurs, BTN ouvre 2x, BB paie | K♦ 8♥ 3♣ | 57 % | 54 % | 39 % | 6 % | 48 % |
| SPN-14 | 3 joueurs, BTN ouvre 2x, BB paie | A♠ T♠ 4♦ | 64 % | 7 % | 71 % | 22 % | 53 % |
| SPN-15 | 3 joueurs, BTN ouvre 2x, BB paie | Q♠ J♠ 7♦ | 59 % | 43 % | 45 % | 12 % | 41 % |
| SPN-16 | 3 joueurs, BTN ouvre 2x, BB paie | J♠ 5♠ 4♦ | 57 % | 30 % | 59 % | 10 % | 36 % |
| SPN-17 | 3 joueurs, BTN ouvre 2x, BB paie | T♦ 7♥ 4♣ | 55 % | 42 % | 34 % | 24 % | 33 % |
| SPN-18 | 3 joueurs, BTN ouvre 2x, BB paie | 8♠ 6♠ 5♦ | 50 % | 67 % | 23 % | 10 % | 24 % |
| SPN-19 | 3 joueurs, BTN ouvre 2x, BB paie | 6♦ 4♥ 3♣ | 52 % | 59 % | 28 % | 14 % | 27 % |
| SPN-20 | 3 joueurs, BTN ouvre 2x, BB paie | K♦ K♥ 5♣ | 61 % | 11 % | 82 % | 7 % | 59 % |
| SPN-21 | 3 joueurs, BTN ouvre 2x, BB paie | 9♦ 9♥ 2♣ | 61 % | 8 % | 86 % | 6 % | 62 % |
| SPN-22 | 3 joueurs, BTN ouvre 2x, BB paie | 9♥ 6♥ 2♥ | 56 % | 22 % | 68 % | 10 % | 34 % |
| SPN-23 | 3 joueurs, SB ouvre 2x, BB paie | A♦ 7♥ 2♣ | 50 % | 69 % | 25 % | 6 % | 20 % |
| SPN-24 | 3 joueurs, SB ouvre 2x, BB paie | K♦ 8♥ 3♣ | 52 % | 60 % | 31 % | 9 % | 22 % |
| SPN-25 | 3 joueurs, SB ouvre 2x, BB paie | Q♠ J♠ 7♦ | 54 % | 45 % | 32 % | 23 % | 25 % |
| SPN-26 | 3 joueurs, SB ouvre 2x, BB paie | T♦ 7♥ 4♣ | 51 % | 42 % | 18 % | 40 % | 34 % |
| SPN-27 | 3 joueurs, SB ouvre 2x, BB paie | 8♠ 6♠ 5♦ | 50 % | 56 % | 24 % | 19 % | 15 % |
| SPN-28 | 3 joueurs, SB ouvre 2x, BB paie | K♦ K♥ 5♣ | 51 % | 67 % | 23 % | 10 % | 21 % |
| SPN-29 | Tête-à-tête, pot limpé | A♦ 7♥ 2♣ | 49 % | 54 % | 46 % | non testé | 37 % |
| SPN-30 | Tête-à-tête, pot limpé | K♦ 8♥ 3♣ | 50 % | 57 % | 43 % | non testé | 37 % |
| SPN-31 | Tête-à-tête, pot limpé | Q♠ J♠ 7♦ | 50 % | 64 % | 36 % | non testé | 37 % |
| SPN-32 | Tête-à-tête, pot limpé | T♦ 7♥ 4♣ | 51 % | 53 % | 47 % | non testé | 36 % |
| SPN-33 | Tête-à-tête, pot limpé | 8♠ 6♠ 5♦ | 50 % | 50 % | 50 % | non testé | 36 % |
| SPN-34 | Tête-à-tête, pot limpé | K♦ K♥ 5♣ | 50 % | 53 % | 47 % | non testé | 37 % |

Petite mise = 33 % du pot, ou 50 % en pot limpé.

### 14D.3 Ce qu'il faut en retenir

| ID | Règle | Chiffres | Src |
|---|---|---|---|
| SPR-01 | En tête-à-tête, petite blinde qui a relancé : miser petit et souvent | Check seulement 16 à 27 % du temps, sauf flops bas et connectés | S2 |
| SPR-02 | Sur 8-6-5 ou 6-4-3, ralentir même en position | Tête-à-tête : 44 à 48 % de checks. Bouton à 3 joueurs : 59 à 67 % | S2 |
| SPR-03 | Hors de position (petite blinde contre grosse blinde à 3 joueurs), checker bien plus | 42 à 69 % de checks, même sur A-7-2 (69 %) | S2 |
| SPR-04 | Pot limpé : personne n'a l'avantage, miser environ une fois sur deux | La SB mise 36 à 50 % du temps quand la BB checke | S2 |
| SPR-05 | Pot limpé, en BB : attaquer rarement en premier, sauf flop As ou Roi sec | 33 % sur A-7-2, 26 % sur K-8-3, environ 10 % sur T-7-4 et 8-6-5 | S2 |
| SPR-06 | Contre un tiers de pot, ne pas coucher une paire de flop | Aucun fold avec deuxième paire ou paire basse. Seules les petites paires servies se couchent parfois | S2 |
| SPR-07 | Sur flop pairé, la BB relance beaucoup contre une petite mise | 37 à 42 % de relances sur K-K-5 et 9-9-2 (tête-à-tête et bouton) | S2 |
| SPR-08 | En position, turn qui double la deuxième carte d'un flop As ou Roi : presque toujours checker. Sur flop bas, c'est moins net | K-8-3-8 : 14 %. A-7-2-7 : 2 à 3 %. Contre-exemples : 8-6-5-6 à 38-50 %, J-5-4-5 à 40 % | S2 |
| SPR-09 | En position, turn As, Roi ou Dame sur flop moyen : remiser très souvent. Sur 6-4-3, la règle ne tient plus pour le Roi | T-7-4 : 79 à 99 %. 8-6-5 : 60 à 91 %. 6-4-3 : Roi 45 %, As 60 à 77 % | S2 |
| SPR-10 | Contre un tapis à la river, payer large si la mise du flop était grosse, plus serré en pot limpé | Après 75 % au flop : 24 à 28 % de folds. Après 33 % : 34 à 52 %. Pot limpé : 62 à 65 %. Une seule river testée par flop | S2 |

### 14D.4 Les 34 fiches

#### SPN-01. Tête-à-tête, SB relance 2x, BB paie, flop A♦ 7♥ 2♣

Pot 4 BB, reste 16 BB. Équité de SB : 58 %. **SB** : check 16 %, mise 33 % 68 %, mise 75 % 16 %.

| Main de SB | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 40 % | 60 % | 0 % |
| Double paire | 7 % | 92 % | 1 % |
| Top paire gros kicker | 0 % | 83 % | 17 % |
| Top paire petit kicker | 0 % | 73 % | 27 % |
| Paire sous la carte haute | 18 % | 60 % | 22 % |
| Deuxième paire | 13 % | 73 % | 14 % |
| Paire basse | 0 % | 89 % | 11 % |
| Petite paire servie | 30 % | 70 % | 1 % |
| Hauteur Roi | 28 % | 65 % | 7 % |
| Air | 10 % | 68 % | 21 % |

**BB face à la mise 33 %** : fold 46 %, call 23 %, relance 31 %. Continue : brelan ou mieux, double paire, top paire petit kicker, deuxième paire, paire basse, petite paire servie, ventral. Mixte : hauteur roi (38 %). Couche : air.

**Deuxième mise de SB (60 % du pot) selon la turn** : A 60, K 53, Q 76, J 67, T 74, 9 68, 8 69, 7 3, 6 58, 5 55, 4 55, 3 55, 2 12.

- **Turn 5♠** (SB mise 54 %). Mise : top paire gros kicker, top paire petit kicker, paire sous la carte haute, deuxième paire, ventral. Mixte : brelan ou mieux (51 %), double paire (60 %), air (52 %). Checke : paire basse, petite paire servie, hauteur roi.
  - BB couche 37 %. Continue : brelan ou mieux, quinte, double paire, top paire petit kicker, deuxième paire, paire basse, petite paire servie, quinte ouverte. Couche : ventral, hauteur roi, air.
- **River 9♥ après 5♠, BB face au tapis** : couche 45 %. Paie : brelan ou mieux, quinte, double paire, top paire petit kicker, petite paire servie. Mixte : paire basse (37 %).

#### SPN-02. Tête-à-tête, SB relance 2x, BB paie, flop K♦ 8♥ 3♣

Pot 4 BB, reste 16 BB. Équité de SB : 60 %. **SB** : check 17 %, mise 33 % 78 %, mise 75 % 5 %.

| Main de SB | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 15 % | 85 % | 0 % |
| Double paire | 10 % | 90 % | 0 % |
| Overpaire | 0 % | 80 % | 20 % |
| Top paire gros kicker | 0 % | 92 % | 8 % |
| Top paire petit kicker | 22 % | 71 % | 6 % |
| Paire sous la carte haute | 30 % | 70 % | 0 % |
| Deuxième paire | 17 % | 79 % | 4 % |
| Paire basse | 8 % | 89 % | 3 % |
| Petite paire servie | 39 % | 61 % | 0 % |
| Hauteur As | 18 % | 76 % | 6 % |
| Air | 15 % | 79 % | 6 % |

**BB face à la mise 33 %** : fold 48 %, call 30 %, relance 22 %. Continue : brelan ou mieux, double paire, top paire gros kicker, top paire petit kicker, deuxième paire, paire basse, petite paire servie. Mixte : hauteur as (58 %). Couche : air.

**Deuxième mise de SB (60 % du pot) selon la turn** : A 55, K 43, Q 48, J 52, T 52, 9 53, 8 14, 7 51, 6 53, 5 55, 4 48, 3 17, 2 50.

- **Turn 2♠** (SB mise 52 %). Mise : overpaire, top paire gros kicker, top paire petit kicker, paire sous la carte haute, ventral. Mixte : brelan ou mieux (46 %), double paire (47 %), paire basse (43 %), hauteur as (31 %), air (30 %). Checke : deuxième paire, petite paire servie.
  - BB couche 39 %. Continue : brelan ou mieux, double paire, top paire petit kicker, deuxième paire. Mixte : paire basse (32 %), ventral (43 %). Couche : petite paire servie, hauteur as, air.
- **River 5♥ après 2♠, BB face au tapis** : couche 47 %. Paie : brelan ou mieux, double paire, top paire petit kicker. Couche : deuxième paire, paire basse.

#### SPN-03. Tête-à-tête, SB relance 2x, BB paie, flop A♠ T♠ 4♦

Pot 4 BB, reste 16 BB. Équité de SB : 62 %. **SB** : check 25 %, mise 33 % 60 %, mise 75 % 15 %.

| Main de SB | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 4 % | 94 % | 3 % |
| Double paire | 0 % | 97 % | 3 % |
| Top paire gros kicker | 0 % | 55 % | 45 % |
| Top paire petit kicker | 11 % | 57 % | 32 % |
| Paire sous la carte haute | 35 % | 56 % | 8 % |
| Deuxième paire | 32 % | 58 % | 10 % |
| Paire basse + tirage couleur | 0 % | 100 % | 0 % |
| Paire basse | 6 % | 94 % | 0 % |
| Petite paire servie | 47 % | 44 % | 8 % |
| Tirage couleur | 45 % | 48 % | 7 % |
| Ventral | 38 % | 54 % | 8 % |
| Hauteur Roi | 19 % | 68 % | 13 % |
| Air | 14 % | 65 % | 21 % |

**BB face à la mise 33 %** : fold 52 %, call 25 %, relance 22 %. Continue : brelan ou mieux, double paire, top paire petit kicker, deuxième paire, paire basse + tirage couleur, paire basse, petite paire servie, tirage couleur, ventral. Couche : hauteur roi, air.

**Deuxième mise de SB (60 % du pot) selon la turn** : A 61, K 42, Q 39, J 66, T 3, 9 55, 8 55, 7 55, 6 60, 5 56, 4 33, 3 55, 2 55.

- **Turn 2♣** (SB mise 63 %). Mise : brelan ou mieux, double paire, top paire gros kicker, top paire petit kicker, paire sous la carte haute. Mixte : deuxième paire (68 %), paire basse + tirage couleur (62 %), paire basse (36 %), tirage couleur (69 %), ventral (46 %), hauteur roi (48 %), air (49 %). Checke : petite paire servie.
  - BB couche 33 %. Continue : brelan ou mieux, quinte, double paire, top paire petit kicker, deuxième paire, paire basse + tirage couleur, petite paire servie, tirage couleur. Couche : paire basse, ventral, hauteur roi.
- **River 7♥ après 2♣, BB face au tapis** : couche 48 %. Paie : quinte, double paire, top paire petit kicker. Mixte : deuxième paire (55 %). Couche : paire basse, petite paire servie, hauteur roi, air.

#### SPN-04. Tête-à-tête, SB relance 2x, BB paie, flop Q♠ J♠ 7♦

Pot 4 BB, reste 16 BB. Équité de SB : 60 %. **SB** : check 27 %, mise 33 % 45 %, mise 75 % 28 %.

| Main de SB | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 19 % | 74 % | 7 % |
| Double paire | 0 % | 74 % | 26 % |
| Overpaire | 0 % | 23 % | 77 % |
| Top paire gros kicker | 0 % | 38 % | 62 % |
| Top paire petit kicker | 11 % | 47 % | 42 % |
| Deuxième paire | 36 % | 47 % | 17 % |
| Paire basse + tirage couleur | 48 % | 52 % | 0 % |
| Paire basse | 66 % | 34 % | 0 % |
| Petite paire servie | 59 % | 29 % | 12 % |
| Tirage couleur | 36 % | 49 % | 14 % |
| Quinte ouverte | 27 % | 51 % | 22 % |
| Ventral | 23 % | 40 % | 37 % |
| Hauteur As | 20 % | 47 % | 32 % |
| Hauteur Roi | 14 % | 50 % | 36 % |

**BB face à la mise 33 %** : fold 43 %, call 40 %, relance 18 %. Continue : double paire, top paire petit kicker, deuxième paire, paire basse + tirage couleur, paire basse, tirage couleur, quinte ouverte, ventral. Couche : petite paire servie, hauteur as, hauteur roi, air.

**Deuxième mise de SB (60 % du pot) selon la turn** : A 71, K 52, Q 55, J 37, T 60, 9 60, 8 51, 7 10, 6 55, 5 59, 4 59, 3 59, 2 60.

- **Turn 2♣** (SB mise 63 %). Mise : brelan ou mieux, double paire, overpaire, top paire gros kicker, top paire petit kicker, hauteur roi. Mixte : deuxième paire (62 %), paire basse + tirage couleur (35 %), tirage couleur (39 %), quinte ouverte (56 %), ventral (48 %), hauteur as (64 %). Checke : paire basse, petite paire servie.
  - BB couche 33 %. Continue : double paire, top paire petit kicker, deuxième paire, paire basse + tirage couleur, tirage couleur. Mixte : paire basse (43 %), quinte ouverte (49 %). Couche : petite paire servie, ventral, hauteur as.
- **River 5♥ après 2♣, BB face au tapis** : couche 51 %. Paie : double paire, top paire petit kicker, deuxième paire. Couche : paire basse, hauteur roi, air.

#### SPN-05. Tête-à-tête, SB relance 2x, BB paie, flop J♠ 5♠ 4♦

Pot 4 BB, reste 16 BB. Équité de SB : 58 %. **SB** : check 23 %, mise 33 % 49 %, mise 75 % 28 %.

| Main de SB | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 17 % | 83 % | 0 % |
| Overpaire | 0 % | 54 % | 46 % |
| Top paire gros kicker | 0 % | 47 % | 53 % |
| Top paire petit kicker | 10 % | 50 % | 40 % |
| Paire sous la carte haute | 42 % | 49 % | 10 % |
| Deuxième paire | 13 % | 58 % | 29 % |
| Paire basse + tirage couleur | 18 % | 48 % | 34 % |
| Paire basse | 25 % | 65 % | 9 % |
| Petite paire servie | 38 % | 44 % | 18 % |
| Tirage couleur | 30 % | 49 % | 21 % |
| Quinte ouverte | 73 % | 27 % | 0 % |
| Ventral | 37 % | 57 % | 6 % |
| Deux overcards | 45 % | 49 % | 6 % |
| Hauteur As | 33 % | 47 % | 20 % |
| Hauteur Roi | 25 % | 42 % | 33 % |
| Air | 18 % | 48 % | 34 % |

**BB face à la mise 33 %** : fold 38 %, call 37 %, relance 25 %. Continue : brelan ou mieux, double paire, top paire gros kicker, top paire petit kicker, deuxième paire, paire basse + tirage couleur, paire basse, petite paire servie, tirage couleur, quinte ouverte, ventral, hauteur as. Couche : hauteur roi, air.

**Deuxième mise de SB (60 % du pot) selon la turn** : A 53, K 71, Q 81, J 68, T 71, 9 72, 8 59, 7 57, 6 48, 5 40, 4 43, 3 44, 2 54.

- **Turn T♥** (SB mise 74 %). Mise : brelan ou mieux, double paire, overpaire, top paire gros kicker, top paire petit kicker, deuxième paire + tirage couleur, deuxième paire, ventral, hauteur as, hauteur roi, air. Mixte : petite paire servie (48 %), tirage couleur (49 %), quinte ouverte (65 %). Checke : paire basse + tirage couleur, paire basse.
  - BB couche 45 %. Continue : double paire, top paire petit kicker, deuxième paire + tirage couleur, deuxième paire, paire basse + tirage couleur, tirage couleur. Mixte : paire basse (60 %), quinte ouverte (37 %). Couche : petite paire servie, ventral, hauteur as, hauteur roi.
- **River 2♣ après T♥, BB face au tapis** : couche 51 %. Paie : quinte, double paire, top paire petit kicker, deuxième paire. Mixte : paire basse (37 %). Couche : hauteur as, hauteur roi, air.

#### SPN-06. Tête-à-tête, SB relance 2x, BB paie, flop T♦ 7♥ 4♣

Pot 4 BB, reste 16 BB. Équité de SB : 58 %. **SB** : check 23 %, mise 33 % 37 %, mise 75 % 40 %.

| Main de SB | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 17 % | 83 % | 0 % |
| Double paire | 0 % | 100 % | 0 % |
| Overpaire | 0 % | 26 % | 74 % |
| Top paire gros kicker | 0 % | 29 % | 71 % |
| Top paire petit kicker | 0 % | 46 % | 54 % |
| Paire sous la carte haute | 43 % | 40 % | 17 % |
| Deuxième paire | 41 % | 37 % | 22 % |
| Paire basse | 61 % | 30 % | 9 % |
| Petite paire servie | 91 % | 7 % | 2 % |
| Quinte ouverte | 39 % | 57 % | 4 % |
| Ventral | 27 % | 51 % | 21 % |
| Deux overcards | 24 % | 34 % | 42 % |
| Hauteur As | 26 % | 42 % | 33 % |
| Hauteur Roi | 15 % | 38 % | 47 % |
| Air | 8 % | 29 % | 62 % |

**BB face à la mise 75 %** : fold 50 %, call 40 %, relance 10 %. Continue : brelan ou mieux, double paire, top paire gros kicker, top paire petit kicker, deuxième paire, paire basse, quinte ouverte, ventral. Mixte : deux overcards (45 %). Couche : petite paire servie, hauteur as, hauteur roi, air.

**Deuxième mise de SB (60 % du pot) selon la turn** : A 83, K 89, Q 92, J 56, T 57, 9 58, 8 61, 7 5, 6 52, 5 65, 4 44, 3 66, 2 68.

- **Turn 2♠** (SB mise 68 %). Mise : overpaire, top paire gros kicker, top paire petit kicker, paire sous la carte haute, hauteur as, hauteur roi, air. Checke : deuxième paire, paire basse, ventral, deux overcards.
  - BB couche 44 %. Continue : brelan ou mieux, double paire, top paire gros kicker, top paire petit kicker. Mixte : deuxième paire (64 %), paire basse (40 %), quinte ouverte (44 %). Couche : ventral, deux overcards, hauteur as.
- **River 3♥ après 2♠, BB face au tapis** : couche 26 %. Paie : brelan ou mieux, quinte, double paire, top paire gros kicker, top paire petit kicker. Mixte : deuxième paire (56 %), paire basse (52 %).

#### SPN-07. Tête-à-tête, SB relance 2x, BB paie, flop 8♠ 6♠ 5♦

Pot 4 BB, reste 16 BB. Équité de SB : 52 %. **SB** : check 44 %, mise 33 % 30 %, mise 75 % 26 %.

| Main de SB | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 31 % | 69 % | 0 % |
| Quinte | 0 % | 100 % | 0 % |
| Overpaire | 2 % | 32 % | 66 % |
| Top paire gros kicker | 11 % | 28 % | 61 % |
| Top paire petit kicker | 23 % | 46 % | 30 % |
| Paire sous la carte haute | 73 % | 27 % | 0 % |
| Deuxième paire | 78 % | 22 % | 0 % |
| Paire basse + tirage couleur | 73 % | 27 % | 0 % |
| Paire basse | 92 % | 8 % | 0 % |
| Petite paire servie | 100 % | 0 % | 0 % |
| Tirage couleur | 39 % | 36 % | 25 % |
| Quinte ouverte | 53 % | 31 % | 15 % |
| Ventral | 51 % | 33 % | 16 % |
| Deux overcards | 51 % | 26 % | 24 % |
| Hauteur As | 43 % | 35 % | 22 % |
| Hauteur Roi | 8 % | 28 % | 63 % |

**BB face à la mise 33 %** : fold 23 %, call 52 %, relance 25 %. Continue : quinte, double paire, top paire gros kicker, top paire petit kicker, deuxième paire, paire basse + tirage couleur, paire basse, petite paire servie, tirage couleur, quinte ouverte, ventral. Mixte : hauteur as (32 %). Couche : deux overcards, hauteur roi, air.

**Deuxième mise de SB (60 % du pot) selon la turn** : A 72, K 76, Q 73, J 80, T 83, 9 28, 8 63, 7 28, 6 50, 5 43, 4 27, 3 62, 2 62.

- **Turn T♣** (SB mise 87 %). Mise : brelan ou mieux, quinte, double paire, overpaire, top paire gros kicker + tirage couleur, top paire petit kicker + tirage couleur, top paire gros kicker, top paire petit kicker, deuxième paire, petite paire servie, tirage couleur, quinte ouverte, ventral, deux overcards, hauteur as, hauteur roi. Checke : paire basse + tirage couleur, paire basse.
  - BB couche 43 %. Continue : quinte, double paire, top paire gros kicker + tirage couleur, top paire petit kicker + tirage couleur, top paire gros kicker, top paire petit kicker, deuxième paire, paire basse + tirage couleur, tirage couleur. Mixte : paire basse (50 %), quinte ouverte (44 %). Couche : petite paire servie, ventral, deux overcards, hauteur as.
- **River 2♣ après T♣, BB face au tapis** : couche 50 %. Paie : quinte, double paire, deuxième paire. Mixte : paire basse (36 %), hauteur as (31 %). Couche : deux overcards, hauteur roi, air.

#### SPN-08. Tête-à-tête, SB relance 2x, BB paie, flop 6♦ 4♥ 3♣

Pot 4 BB, reste 16 BB. Équité de SB : 52 %. **SB** : check 48 %, mise 33 % 21 %, mise 75 % 31 %.

| Main de SB | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 28 % | 72 % | 0 % |
| Overpaire | 4 % | 28 % | 69 % |
| Top paire gros kicker | 0 % | 3 % | 97 % |
| Top paire petit kicker | 0 % | 97 % | 3 % |
| Paire sous la carte haute | 18 % | 76 % | 7 % |
| Deuxième paire | 43 % | 39 % | 18 % |
| Paire basse | 75 % | 24 % | 1 % |
| Petite paire servie | 28 % | 0 % | 72 % |
| Quinte ouverte | 97 % | 3 % | 0 % |
| Ventral | 65 % | 15 % | 20 % |
| Deux overcards | 56 % | 19 % | 25 % |
| Hauteur As | 58 % | 26 % | 17 % |

**BB face à la mise 75 %** : fold 44 %, call 42 %, relance 14 %. Continue : brelan ou mieux, quinte, double paire, top paire gros kicker, top paire petit kicker, deuxième paire, paire basse, quinte ouverte. Mixte : ventral (45 %). Couche : petite paire servie, deux overcards.

**Deuxième mise de SB (60 % du pot) selon la turn** : A 60, K 45, Q 90, J 92, T 93, 9 79, 8 86, 7 33, 6 62, 5 12, 4 63, 3 60, 2 57.

- **Turn K♠** (SB mise 52 %). Mise : top paire gros kicker, top paire petit kicker, petite paire servie. Mixte : double paire (44 %), paire sous la carte haute (64 %), deuxième paire (35 %), air (46 %). Checke : brelan ou mieux, overpaire, paire basse, ventral, hauteur as.
  - BB couche 43 %. Continue : brelan ou mieux, quinte, double paire, top paire gros kicker, top paire petit kicker, quinte ouverte. Mixte : deuxième paire (43 %), paire basse (35 %). Couche : ventral, air.
- **River 2♥ après K♠, BB face au tapis** : couche 24 %. Paie : brelan ou mieux, quinte, double paire, top paire petit kicker, hauteur as. Mixte : deuxième paire (56 %), paire basse (44 %).

#### SPN-09. Tête-à-tête, SB relance 2x, BB paie, flop K♦ K♥ 5♣

Pot 4 BB, reste 16 BB. Équité de SB : 62 %. **SB** : check 21 %, mise 33 % 72 %, mise 75 % 7 %.

| Main de SB | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 8 % | 89 % | 3 % |
| Overpaire | 67 % | 33 % | 0 % |
| Paire sous la carte haute | 26 % | 55 % | 19 % |
| Deuxième paire | 0 % | 100 % | 0 % |
| Petite paire servie | 33 % | 67 % | 0 % |
| Hauteur As | 29 % | 68 % | 3 % |
| Air | 17 % | 74 % | 9 % |

**BB face à la mise 33 %** : fold 58 %, call 0 %, relance 42 %. Continue : brelan ou mieux, deuxième paire, petite paire servie. Mixte : hauteur as (45 %). Couche : air.

**Deuxième mise de SB (60 % du pot) selon la turn** : A 35, K 49, Q 38, J 43, T 43, 9 59, 8 55, 7 46, 6 52, 5 28, 4 47, 3 48, 2 49.

- **Turn 2♠** (SB mise 50 %). Mise : brelan ou mieux, paire sous la carte haute. Mixte : overpaire (54 %), deuxième paire (64 %), air (55 %). Checke : paire basse, petite paire servie, ventral, hauteur as.
  - BB couche 40 %. Continue : brelan ou mieux, deuxième paire, paire basse, petite paire servie, ventral, hauteur as. Couche : air.
- **River 8♥ après 2♠, BB face au tapis** : couche 34 %. Paie : brelan ou mieux, paire basse, hauteur as. Mixte : petite paire servie (63 %). Couche : air.

#### SPN-10. Tête-à-tête, SB relance 2x, BB paie, flop 9♦ 9♥ 2♣

Pot 4 BB, reste 16 BB. Équité de SB : 60 %. **SB** : check 18 %, mise 33 % 68 %, mise 75 % 14 %.

| Main de SB | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 10 % | 86 % | 4 % |
| Overpaire | 19 % | 53 % | 28 % |
| Paire sous la carte haute | 0 % | 76 % | 24 % |
| Deuxième paire | 0 % | 56 % | 44 % |
| Deux overcards | 26 % | 58 % | 16 % |
| Hauteur As | 23 % | 70 % | 7 % |
| Hauteur Roi | 12 % | 82 % | 6 % |
| Air | 15 % | 73 % | 13 % |

**BB face à la mise 33 %** : fold 57 %, call 1 %, relance 42 %. Continue : brelan ou mieux, paire sous la carte haute, deuxième paire, hauteur as. Mixte : deux overcards (34 %). Couche : hauteur roi, air.

**Deuxième mise de SB (60 % du pot) selon la turn** : A 27, K 30, Q 66, J 47, T 59, 9 61, 8 58, 7 64, 6 65, 5 66, 4 65, 3 66, 2 56.

- **Turn Q♠** (SB mise 69 %). Mise : brelan ou mieux, overpaire, top paire gros kicker, top paire petit kicker, ventral, hauteur roi, air. Mixte : paire basse (44 %), quinte ouverte (56 %), hauteur as (39 %). Checke : paire sous la carte haute, petite paire servie.
  - BB couche 52 %. Continue : brelan ou mieux, double paire, top paire gros kicker, top paire petit kicker, paire basse, petite paire servie. Mixte : ventral (57 %), hauteur as (37 %). Couche : hauteur roi, air.
- **River 6♥ après Q♠, BB face au tapis** : couche 46 %. Paie : brelan ou mieux, double paire, paire basse. Mixte : petite paire servie (37 %), hauteur as (49 %). Couche : hauteur roi.

#### SPN-11. Tête-à-tête, SB relance 2x, BB paie, flop 9♥ 6♥ 2♥

Pot 4 BB, reste 16 BB. Équité de SB : 55 %. **SB** : check 23 %, mise 33 % 66 %, mise 75 % 12 %.

| Main de SB | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Couleur | 18 % | 82 % | 0 % |
| Brelan ou mieux | 20 % | 80 % | 0 % |
| Overpaire | 2 % | 60 % | 38 % |
| Top paire gros kicker + tirage couleur | 4 % | 94 % | 2 % |
| Top paire petit kicker + tirage couleur | 1 % | 84 % | 15 % |
| Top paire gros kicker | 13 % | 68 % | 19 % |
| Top paire petit kicker | 26 % | 64 % | 10 % |
| Paire sous la carte haute | 41 % | 56 % | 3 % |
| Deuxième paire + tirage couleur | 16 % | 80 % | 4 % |
| Deuxième paire | 31 % | 69 % | 0 % |
| Paire basse + tirage couleur | 31 % | 52 % | 16 % |
| Paire basse | 18 % | 82 % | 0 % |
| Petite paire servie | 62 % | 38 % | 0 % |
| Tirage couleur | 23 % | 67 % | 10 % |
| Quinte ouverte | 52 % | 48 % | 0 % |
| Ventral | 35 % | 50 % | 15 % |
| Deux overcards | 29 % | 59 % | 12 % |
| Hauteur As | 30 % | 59 % | 11 % |
| Hauteur Roi | 4 % | 86 % | 11 % |
| Air | 13 % | 78 % | 9 % |

**BB face à la mise 33 %** : fold 34 %, call 47 %, relance 19 %. Continue : couleur, brelan ou mieux, double paire, top paire gros kicker + tirage couleur, top paire petit kicker + tirage couleur, top paire gros kicker, top paire petit kicker, deuxième paire + tirage couleur, deuxième paire, paire basse + tirage couleur, paire basse, petite paire servie, tirage couleur, quinte ouverte. Mixte : ventral (62 %). Couche : deux overcards, hauteur as, hauteur roi, air.

**Deuxième mise de SB (60 % du pot) selon la turn** : A 51, K 57, Q 57, J 59, T 43, 9 40, 8 48, 7 47, 6 19, 5 46, 4 50, 3 51, 2 34.

- **Turn K♣** (SB mise 68 %). Mise : couleur, brelan ou mieux, double paire, overpaire, top paire gros kicker + tirage couleur, top paire petit kicker + tirage couleur, top paire gros kicker, deuxième paire + tirage couleur, ventral, hauteur as, air. Mixte : top paire petit kicker (57 %), paire sous la carte haute (66 %), tirage couleur (61 %). Checke : deuxième paire, paire basse + tirage couleur, paire basse, petite paire servie.
  - BB couche 45 %. Continue : couleur, double paire, top paire gros kicker + tirage couleur, top paire petit kicker + tirage couleur, deuxième paire + tirage couleur, deuxième paire, paire basse + tirage couleur, petite paire servie. Mixte : tirage couleur (38 %). Couche : paire basse, quinte ouverte, ventral.
- **River 4♠ après K♣, BB face au tapis** : couche 47 %. Paie : couleur, brelan ou mieux, double paire, top paire petit kicker. Mixte : paire basse (63 %). Couche : deuxième paire, petite paire servie, hauteur as, air.

#### SPN-12. 3 joueurs, BTN ouvre 2x, BB paie, flop A♦ 7♥ 2♣

Pot 4.5 BB, reste 16 BB. Équité de BTN : 61 %. **BTN** : check 2 %, mise 33 % 74 %, mise 75 % 24 %.

| Main de BTN | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 6 % | 94 % | 0 % |
| Double paire | 1 % | 98 % | 1 % |
| Top paire gros kicker | 0 % | 73 % | 27 % |
| Top paire petit kicker | 0 % | 70 % | 30 % |
| Paire sous la carte haute | 9 % | 66 % | 25 % |
| Deuxième paire | 1 % | 68 % | 31 % |
| Paire basse | 0 % | 91 % | 9 % |
| Petite paire servie | 2 % | 97 % | 1 % |
| Ventral | 6 % | 78 % | 16 % |
| Hauteur Roi | 5 % | 78 % | 17 % |
| Air | 1 % | 70 % | 29 % |

**BB face à la mise 33 %** : fold 54 %, call 20 %, relance 25 %. Continue : brelan ou mieux, double paire, top paire petit kicker, deuxième paire, paire basse, petite paire servie, ventral. Couche : hauteur roi, air.

**Deuxième mise de BTN (60 % du pot) selon la turn** : A 54, K 61, Q 61, J 69, T 72, 9 68, 8 63, 7 2, 6 57, 5 56, 4 56, 3 55, 2 17.

- **Turn 5♠** (BTN mise 55 %). Mise : double paire, top paire gros kicker, top paire petit kicker, paire sous la carte haute, quinte ouverte, ventral. Mixte : air (54 %). Checke : brelan ou mieux, deuxième paire, paire basse, petite paire servie, hauteur roi.
  - BB couche 38 %. Continue : brelan ou mieux, quinte, double paire, top paire petit kicker, deuxième paire, petite paire servie, quinte ouverte. Mixte : paire basse (59 %). Couche : hauteur roi, air.
- **River 9♥ après 5♠, BB face au tapis** : couche 41 %. Paie : brelan ou mieux, quinte, double paire, top paire petit kicker. Mixte : paire basse (36 %). Couche : petite paire servie.

#### SPN-13. 3 joueurs, BTN ouvre 2x, BB paie, flop K♦ 8♥ 3♣

Pot 4.5 BB, reste 16 BB. Équité de BTN : 57 %. **BTN** : check 54 %, mise 33 % 39 %, mise 75 % 6 %.

| Main de BTN | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 71 % | 29 % | 0 % |
| Double paire | 53 % | 47 % | 0 % |
| Overpaire | 28 % | 72 % | 0 % |
| Top paire gros kicker | 2 % | 81 % | 17 % |
| Top paire petit kicker | 43 % | 46 % | 11 % |
| Paire sous la carte haute | 83 % | 17 % | 0 % |
| Deuxième paire | 65 % | 28 % | 7 % |
| Paire basse | 38 % | 62 % | 0 % |
| Petite paire servie | 86 % | 14 % | 0 % |
| Hauteur As | 58 % | 38 % | 4 % |
| Air | 55 % | 38 % | 7 % |

**BB face à la mise 33 %** : fold 48 %, call 15 %, relance 38 %. Continue : brelan ou mieux, double paire, top paire gros kicker, top paire petit kicker, deuxième paire, paire basse, petite paire servie. Mixte : hauteur as (58 %). Couche : air.

**Deuxième mise de BTN (60 % du pot) selon la turn** : A 80, K 40, Q 57, J 58, T 60, 9 56, 8 14, 7 50, 6 45, 5 50, 4 51, 3 19, 2 50.

- **Turn 2♠** (BTN mise 50 %). Mise : overpaire, top paire gros kicker, top paire petit kicker, paire sous la carte haute, deuxième paire. Mixte : ventral (69 %), air (33 %). Checke : brelan ou mieux, double paire, paire basse, petite paire servie, hauteur as.
  - BB couche 36 %. Continue : brelan ou mieux, double paire, top paire petit kicker, deuxième paire. Mixte : paire basse (68 %), ventral (54 %). Couche : hauteur as, air.
- **River 5♥ après 2♠, BB face au tapis** : couche 42 %. Paie : brelan ou mieux, quinte, double paire, top paire petit kicker. Mixte : deuxième paire (33 %), paire basse (33 %).

#### SPN-14. 3 joueurs, BTN ouvre 2x, BB paie, flop A♠ T♠ 4♦

Pot 4.5 BB, reste 16 BB. Équité de BTN : 64 %. **BTN** : check 7 %, mise 33 % 71 %, mise 75 % 22 %.

| Main de BTN | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 1 % | 93 % | 6 % |
| Double paire | 0 % | 96 % | 3 % |
| Top paire gros kicker | 0 % | 48 % | 52 % |
| Top paire petit kicker | 3 % | 62 % | 34 % |
| Paire sous la carte haute | 13 % | 78 % | 9 % |
| Deuxième paire | 9 % | 78 % | 13 % |
| Paire basse + tirage couleur | 6 % | 89 % | 5 % |
| Paire basse | 8 % | 92 % | 0 % |
| Petite paire servie | 18 % | 62 % | 19 % |
| Tirage couleur | 10 % | 76 % | 14 % |
| Ventral | 10 % | 67 % | 23 % |
| Hauteur Roi | 5 % | 81 % | 14 % |
| Air | 3 % | 73 % | 24 % |

**BB face à la mise 33 %** : fold 53 %, call 32 %, relance 15 %. Continue : double paire, top paire petit kicker, deuxième paire, paire basse + tirage couleur, paire basse, tirage couleur, ventral. Mixte : petite paire servie (44 %). Couche : hauteur roi, air.

**Deuxième mise de BTN (60 % du pot) selon la turn** : A 57, K 45, Q 47, J 49, T 4, 9 57, 8 58, 7 57, 6 57, 5 54, 4 29, 3 58, 2 58.

- **Turn 2♣** (BTN mise 64 %). Mise : brelan ou mieux, double paire, top paire gros kicker, top paire petit kicker, paire sous la carte haute, hauteur roi. Mixte : deuxième paire (64 %), paire basse + tirage couleur (69 %), tirage couleur (63 %), ventral (39 %), air (61 %). Checke : paire basse, petite paire servie.
  - BB couche 34 %. Continue : quinte, double paire, top paire petit kicker, deuxième paire, paire basse + tirage couleur, tirage couleur. Mixte : paire basse (33 %). Couche : ventral.
- **River 7♥ après 2♣, BB face au tapis** : couche 43 %. Paie : quinte, double paire, top paire petit kicker. Mixte : deuxième paire (65 %). Couche : paire basse, hauteur roi, air.

#### SPN-15. 3 joueurs, BTN ouvre 2x, BB paie, flop Q♠ J♠ 7♦

Pot 4.5 BB, reste 16 BB. Équité de BTN : 59 %. **BTN** : check 43 %, mise 33 % 45 %, mise 75 % 12 %.

| Main de BTN | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 5 % | 95 % | 0 % |
| Double paire | 3 % | 97 % | 0 % |
| Overpaire | 0 % | 49 % | 51 % |
| Top paire gros kicker | 0 % | 58 % | 42 % |
| Top paire petit kicker | 29 % | 48 % | 22 % |
| Deuxième paire | 58 % | 37 % | 5 % |
| Paire basse + tirage couleur | 66 % | 34 % | 0 % |
| Paire basse | 77 % | 23 % | 0 % |
| Petite paire servie | 77 % | 21 % | 2 % |
| Tirage couleur | 55 % | 38 % | 7 % |
| Quinte ouverte | 51 % | 44 % | 5 % |
| Ventral | 41 % | 48 % | 11 % |
| Hauteur As | 43 % | 46 % | 11 % |
| Hauteur Roi | 31 % | 53 % | 15 % |
| Air | 6 % | 71 % | 23 % |

**BB face à la mise 33 %** : fold 41 %, call 42 %, relance 17 %. Continue : double paire, top paire gros kicker, top paire petit kicker, deuxième paire, paire basse + tirage couleur, paire basse, tirage couleur, quinte ouverte, ventral. Mixte : petite paire servie (54 %). Couche : hauteur as, hauteur roi, air.

**Deuxième mise de BTN (60 % du pot) selon la turn** : A 81, K 60, Q 53, J 46, T 64, 9 52, 8 49, 7 4, 6 54, 5 54, 4 58, 3 57, 2 57.

- **Turn 2♣** (BTN mise 58 %). Mise : brelan ou mieux, double paire, overpaire, top paire gros kicker, top paire petit kicker. Mixte : deuxième paire (48 %), tirage couleur (51 %), quinte ouverte (54 %), ventral (59 %), hauteur as (40 %), hauteur roi (59 %), air (33 %). Checke : paire basse + tirage couleur, paire basse, petite paire servie.
  - BB couche 29 %. Continue : brelan ou mieux, double paire, top paire petit kicker, deuxième paire, paire basse + tirage couleur, tirage couleur. Mixte : paire basse (64 %), quinte ouverte (42 %). Couche : petite paire servie, ventral, hauteur as.
- **River 5♥ après 2♣, BB face au tapis** : couche 47 %. Paie : brelan ou mieux, double paire, top paire petit kicker, deuxième paire. Couche : paire basse, hauteur as, hauteur roi, air.

#### SPN-16. 3 joueurs, BTN ouvre 2x, BB paie, flop J♠ 5♠ 4♦

Pot 4.5 BB, reste 16 BB. Équité de BTN : 57 %. **BTN** : check 30 %, mise 33 % 59 %, mise 75 % 10 %.

| Main de BTN | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 16 % | 84 % | 0 % |
| Double paire | 0 % | 100 % | 0 % |
| Overpaire | 0 % | 84 % | 16 % |
| Top paire gros kicker | 0 % | 79 % | 21 % |
| Top paire petit kicker | 13 % | 60 % | 27 % |
| Paire sous la carte haute | 44 % | 51 % | 4 % |
| Deuxième paire | 34 % | 57 % | 9 % |
| Paire basse + tirage couleur | 50 % | 50 % | 0 % |
| Paire basse | 40 % | 57 % | 3 % |
| Petite paire servie | 57 % | 41 % | 2 % |
| Tirage couleur | 36 % | 55 % | 9 % |
| Quinte ouverte | 82 % | 18 % | 0 % |
| Ventral | 74 % | 26 % | 0 % |
| Deux overcards | 49 % | 51 % | 0 % |
| Hauteur As | 34 % | 59 % | 6 % |
| Hauteur Roi | 34 % | 56 % | 10 % |
| Air | 25 % | 58 % | 16 % |

**BB face à la mise 33 %** : fold 36 %, call 38 %, relance 25 %. Continue : double paire, top paire gros kicker, top paire petit kicker, deuxième paire, paire basse + tirage couleur, paire basse, petite paire servie, tirage couleur, quinte ouverte, ventral, deux overcards. Mixte : hauteur as (44 %). Couche : hauteur roi, air.

**Deuxième mise de BTN (60 % du pot) selon la turn** : A 74, K 68, Q 75, J 60, T 79, 9 82, 8 59, 7 44, 6 40, 5 41, 4 40, 3 39, 2 51.

- **Turn T♥** (BTN mise 82 %). Mise : brelan ou mieux, double paire, overpaire, top paire gros kicker, top paire petit kicker, deuxième paire + tirage couleur, deuxième paire, tirage couleur, ventral, hauteur as, hauteur roi, air. Mixte : paire basse (44 %), petite paire servie (61 %), quinte ouverte (68 %). Checke : paire basse + tirage couleur.
  - BB couche 38 %. Continue : double paire, top paire gros kicker, top paire petit kicker, deuxième paire + tirage couleur, deuxième paire, paire basse + tirage couleur, paire basse, tirage couleur. Mixte : quinte ouverte (69 %). Couche : petite paire servie, ventral, hauteur as.
- **River 2♣ après T♥, BB face au tapis** : couche 52 %. Paie : quinte, double paire, deuxième paire. Mixte : paire basse (54 %). Couche : deux overcards, hauteur as, hauteur roi, air.

#### SPN-17. 3 joueurs, BTN ouvre 2x, BB paie, flop T♦ 7♥ 4♣

Pot 4.5 BB, reste 16 BB. Équité de BTN : 55 %. **BTN** : check 42 %, mise 33 % 34 %, mise 75 % 24 %.

| Main de BTN | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 41 % | 59 % | 0 % |
| Double paire | 0 % | 100 % | 0 % |
| Overpaire | 0 % | 61 % | 39 % |
| Top paire gros kicker | 0 % | 40 % | 60 % |
| Top paire petit kicker | 2 % | 35 % | 63 % |
| Paire sous la carte haute | 65 % | 29 % | 6 % |
| Deuxième paire | 64 % | 25 % | 11 % |
| Paire basse | 73 % | 25 % | 1 % |
| Petite paire servie | 88 % | 11 % | 1 % |
| Quinte ouverte | 100 % | 0 % | 0 % |
| Ventral | 52 % | 43 % | 5 % |
| Deux overcards | 46 % | 35 % | 19 % |
| Hauteur As | 52 % | 32 % | 16 % |
| Hauteur Roi | 33 % | 36 % | 30 % |
| Air | 20 % | 39 % | 41 % |

**BB face à la mise 33 %** : fold 33 %, call 42 %, relance 26 %. Continue : double paire, top paire gros kicker, top paire petit kicker, deuxième paire, paire basse, petite paire servie, quinte ouverte, ventral, deux overcards. Mixte : hauteur as (44 %). Couche : hauteur roi, air.

**Deuxième mise de BTN (60 % du pot) selon la turn** : A 99, K 79, Q 83, J 63, T 54, 9 65, 8 52, 7 36, 6 51, 5 47, 4 45, 3 50, 2 58.

- **Turn 2♠** (BTN mise 59 %). Mise : double paire, top paire gros kicker, top paire petit kicker, paire sous la carte haute, deuxième paire, hauteur roi, air. Mixte : overpaire (66 %), paire basse (68 %), ventral (50 %), deux overcards (39 %). Checke : brelan ou mieux, petite paire servie, hauteur as.
  - BB couche 34 %. Continue : double paire, top paire gros kicker, deuxième paire, paire basse. Mixte : quinte ouverte (62 %). Couche : petite paire servie, ventral, deux overcards, hauteur as, hauteur roi, air.
- **River 3♥ après 2♠, BB face au tapis** : couche 46 %. Paie : brelan ou mieux, quinte, double paire, top paire gros kicker. Mixte : deuxième paire (67 %), paire basse (36 %). Couche : deux overcards, air.

#### SPN-18. 3 joueurs, BTN ouvre 2x, BB paie, flop 8♠ 6♠ 5♦

Pot 4.5 BB, reste 16 BB. Équité de BTN : 50 %. **BTN** : check 67 %, mise 33 % 23 %, mise 75 % 10 %.

| Main de BTN | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 50 % | 50 % | 0 % |
| Quinte | 21 % | 79 % | 0 % |
| Double paire | 37 % | 61 % | 1 % |
| Overpaire | 22 % | 35 % | 43 % |
| Top paire gros kicker | 23 % | 45 % | 32 % |
| Top paire petit kicker | 20 % | 51 % | 28 % |
| Paire sous la carte haute | 64 % | 27 % | 9 % |
| Deuxième paire | 90 % | 7 % | 4 % |
| Paire basse + tirage couleur | 67 % | 30 % | 3 % |
| Paire basse | 98 % | 2 % | 0 % |
| Petite paire servie | 100 % | 0 % | 0 % |
| Tirage couleur | 66 % | 27 % | 7 % |
| Quinte ouverte | 82 % | 17 % | 0 % |
| Ventral | 68 % | 25 % | 7 % |
| Deux overcards | 76 % | 15 % | 8 % |
| Hauteur As | 77 % | 19 % | 4 % |
| Hauteur Roi | 30 % | 40 % | 29 % |
| Air | 24 % | 35 % | 41 % |

**BB face à la mise 33 %** : fold 24 %, call 53 %, relance 24 %. Continue : quinte, double paire, top paire gros kicker, top paire petit kicker, deuxième paire, paire basse + tirage couleur, paire basse, tirage couleur, quinte ouverte. Mixte : petite paire servie (69 %), ventral (56 %). Couche : deux overcards, hauteur as, hauteur roi, air.

**Deuxième mise de BTN (60 % du pot) selon la turn** : A 91, K 60, Q 66, J 77, T 78, 9 25, 8 56, 7 29, 6 38, 5 43, 4 22, 3 65, 2 65.

- **Turn T♣** (BTN mise 80 %). Mise : brelan ou mieux, quinte, double paire, overpaire, top paire gros kicker + tirage couleur, top paire gros kicker, top paire petit kicker, paire basse + tirage couleur, petite paire servie, tirage couleur, ventral, hauteur as, hauteur roi, air. Mixte : deuxième paire (66 %), quinte ouverte (60 %), deux overcards (55 %). Checke : paire basse.
  - BB couche 40 %. Continue : quinte, double paire, top paire gros kicker + tirage couleur, top paire petit kicker + tirage couleur, top paire gros kicker, top paire petit kicker, deuxième paire, paire basse + tirage couleur, tirage couleur. Mixte : paire basse (47 %), quinte ouverte (44 %). Couche : ventral, deux overcards, hauteur as.
- **River 2♣ après T♣, BB face au tapis** : couche 46 %. Paie : quinte, double paire, deuxième paire. Mixte : paire basse (42 %), hauteur as (38 %). Couche : deux overcards, hauteur roi, air.

#### SPN-19. 3 joueurs, BTN ouvre 2x, BB paie, flop 6♦ 4♥ 3♣

Pot 4.5 BB, reste 16 BB. Équité de BTN : 52 %. **BTN** : check 59 %, mise 33 % 28 %, mise 75 % 14 %.

| Main de BTN | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 36 % | 64 % | 0 % |
| Quinte | 48 % | 52 % | 0 % |
| Double paire | 0 % | 100 % | 0 % |
| Overpaire | 15 % | 45 % | 40 % |
| Top paire gros kicker | 0 % | 40 % | 60 % |
| Top paire petit kicker | 3 % | 66 % | 31 % |
| Paire sous la carte haute | 52 % | 48 % | 1 % |
| Deuxième paire | 85 % | 12 % | 3 % |
| Paire basse | 92 % | 8 % | 0 % |
| Petite paire servie | 80 % | 0 % | 20 % |
| Quinte ouverte | 82 % | 17 % | 1 % |
| Ventral | 68 % | 21 % | 10 % |
| Deux overcards | 69 % | 20 % | 10 % |
| Hauteur As | 64 % | 31 % | 6 % |

**BB face à la mise 33 %** : fold 27 %, call 49 %, relance 24 %. Continue : brelan ou mieux, quinte, double paire, top paire gros kicker, top paire petit kicker, deuxième paire, paire basse, petite paire servie, quinte ouverte, ventral, hauteur as. Couche : deux overcards.

**Deuxième mise de BTN (60 % du pot) selon la turn** : A 77, K 46, Q 64, J 70, T 77, 9 76, 8 58, 7 37, 6 62, 5 0, 4 55, 3 54, 2 39.

- **Turn K♠** (BTN mise 43 %). Mise : brelan ou mieux, double paire, overpaire, top paire gros kicker. Mixte : top paire petit kicker (49 %), deuxième paire (52 %), air (60 %). Checke : quinte, paire sous la carte haute, paire basse, petite paire servie, quinte ouverte, ventral, hauteur as.
  - BB couche 48 %. Continue : quinte, double paire, top paire gros kicker, top paire petit kicker, deuxième paire, quinte ouverte. Mixte : paire basse (48 %). Couche : ventral, hauteur as, air.
- **River 2♥ après K♠, BB face au tapis** : couche 39 %. Paie : quinte, double paire, top paire gros kicker, top paire petit kicker. Mixte : paire basse (46 %). Couche : deuxième paire, hauteur as.

#### SPN-20. 3 joueurs, BTN ouvre 2x, BB paie, flop K♦ K♥ 5♣

Pot 4.5 BB, reste 16 BB. Équité de BTN : 61 %. **BTN** : check 11 %, mise 33 % 82 %, mise 75 % 7 %.

| Main de BTN | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 6 % | 93 % | 1 % |
| Overpaire | 42 % | 58 % | 1 % |
| Paire sous la carte haute | 7 % | 77 % | 16 % |
| Deuxième paire | 1 % | 80 % | 19 % |
| Petite paire servie | 14 % | 85 % | 0 % |
| Hauteur As | 14 % | 81 % | 5 % |
| Air | 11 % | 83 % | 7 % |

**BB face à la mise 33 %** : fold 59 %, call 0 %, relance 41 %. Continue : brelan ou mieux, deuxième paire, petite paire servie. Mixte : hauteur as (50 %). Couche : air.

**Deuxième mise de BTN (60 % du pot) selon la turn** : A 32, K 56, Q 31, J 40, T 41, 9 39, 8 42, 7 46, 6 52, 5 36, 4 56, 3 54, 2 55.

- **Turn 2♠** (BTN mise 58 %). Mise : brelan ou mieux, paire sous la carte haute, deuxième paire. Mixte : overpaire (50 %), paire basse (51 %), petite paire servie (62 %), air (64 %). Checke : ventral, hauteur as.
  - BB couche 28 %. Continue : brelan ou mieux, double paire, deuxième paire, ventral, hauteur as. Mixte : air (39 %).
- **River 8♥ après 2♠, BB face au tapis** : couche 35 %. Paie : brelan ou mieux, double paire, deuxième paire, paire basse. Mixte : hauteur as (55 %). Couche : air.

#### SPN-21. 3 joueurs, BTN ouvre 2x, BB paie, flop 9♦ 9♥ 2♣

Pot 4.5 BB, reste 16 BB. Équité de BTN : 61 %. **BTN** : check 8 %, mise 33 % 86 %, mise 75 % 6 %.

| Main de BTN | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 4 % | 94 % | 2 % |
| Overpaire | 11 % | 80 % | 9 % |
| Paire sous la carte haute | 0 % | 84 % | 16 % |
| Deuxième paire | 0 % | 65 % | 35 % |
| Deux overcards | 13 % | 81 % | 6 % |
| Hauteur As | 7 % | 91 % | 2 % |
| Hauteur Roi | 10 % | 89 % | 1 % |
| Air | 6 % | 84 % | 11 % |

**BB face à la mise 33 %** : fold 62 %, call 1 %, relance 37 %. Continue : brelan ou mieux, paire sous la carte haute, deuxième paire, hauteur as. Mixte : deux overcards (32 %). Couche : hauteur roi, air.

**Deuxième mise de BTN (60 % du pot) selon la turn** : A 33, K 24, Q 33, J 43, T 48, 9 72, 8 45, 7 45, 6 48, 5 61, 4 64, 3 70, 2 60.

- **Turn Q♠** (BTN mise 35 %). Mise : overpaire. Mixte : brelan ou mieux (58 %), top paire gros kicker (55 %), top paire petit kicker (38 %), ventral (42 %), hauteur roi (67 %), air (62 %). Checke : paire sous la carte haute, paire basse, petite paire servie, quinte ouverte, hauteur as.
  - BB couche 42 %. Continue : brelan ou mieux, top paire gros kicker, top paire petit kicker, paire basse, quinte ouverte, ventral. Mixte : hauteur as (43 %). Couche : hauteur roi, air.
- **River 6♥ après Q♠, BB face au tapis** : couche 36 %. Paie : brelan ou mieux, top paire gros kicker, top paire petit kicker, paire basse. Mixte : hauteur as (45 %). Couche : hauteur roi.

#### SPN-22. 3 joueurs, BTN ouvre 2x, BB paie, flop 9♥ 6♥ 2♥

Pot 4.5 BB, reste 16 BB. Équité de BTN : 56 %. **BTN** : check 22 %, mise 33 % 68 %, mise 75 % 10 %.

| Main de BTN | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Couleur | 19 % | 81 % | 0 % |
| Brelan ou mieux | 21 % | 79 % | 0 % |
| Double paire | 0 % | 100 % | 0 % |
| Overpaire | 0 % | 59 % | 41 % |
| Top paire gros kicker + tirage couleur | 2 % | 86 % | 12 % |
| Top paire petit kicker + tirage couleur | 2 % | 95 % | 2 % |
| Top paire gros kicker | 10 % | 69 % | 21 % |
| Top paire petit kicker | 28 % | 68 % | 4 % |
| Paire sous la carte haute | 34 % | 60 % | 6 % |
| Deuxième paire + tirage couleur | 3 % | 97 % | 0 % |
| Deuxième paire | 29 % | 69 % | 2 % |
| Paire basse | 37 % | 63 % | 0 % |
| Petite paire servie | 48 % | 52 % | 0 % |
| Tirage couleur | 22 % | 68 % | 10 % |
| Quinte ouverte | 48 % | 52 % | 0 % |
| Ventral | 55 % | 44 % | 1 % |
| Deux overcards | 22 % | 69 % | 10 % |
| Hauteur As | 33 % | 61 % | 6 % |
| Hauteur Roi | 5 % | 82 % | 13 % |
| Air | 5 % | 77 % | 18 % |

**BB face à la mise 33 %** : fold 34 %, call 50 %, relance 16 %. Continue : couleur, brelan ou mieux, double paire, top paire gros kicker + tirage couleur, top paire petit kicker + tirage couleur, top paire gros kicker, top paire petit kicker, deuxième paire + tirage couleur, deuxième paire, paire basse, tirage couleur, quinte ouverte. Mixte : petite paire servie (62 %), ventral (52 %). Couche : deux overcards, hauteur as, hauteur roi, air.

**Deuxième mise de BTN (60 % du pot) selon la turn** : A 63, K 52, Q 45, J 54, T 38, 9 47, 8 37, 7 39, 6 4, 5 38, 4 47, 3 46, 2 38.

- **Turn K♣** (BTN mise 63 %). Mise : brelan ou mieux, double paire, overpaire, top paire gros kicker + tirage couleur, top paire petit kicker + tirage couleur, top paire gros kicker, top paire petit kicker, paire sous la carte haute, deuxième paire + tirage couleur, hauteur as, air. Mixte : couleur (66 %), deuxième paire (31 %), tirage couleur (60 %), ventral (55 %). Checke : paire basse + tirage couleur, paire basse, petite paire servie, quinte ouverte.
  - BB couche 43 %. Continue : couleur, double paire, top paire gros kicker + tirage couleur, top paire petit kicker + tirage couleur, deuxième paire, paire basse + tirage couleur, petite paire servie. Mixte : tirage couleur (35 %). Couche : paire basse, quinte ouverte, ventral.
- **River 4♠ après K♣, BB face au tapis** : couche 42 %. Paie : couleur, double paire, top paire gros kicker. Mixte : deuxième paire (60 %), paire basse (39 %). Couche : petite paire servie, hauteur as, air.

#### SPN-23. 3 joueurs, SB ouvre 2x, BB paie, flop A♦ 7♥ 2♣

Pot 4 BB, reste 16 BB. Équité de SB : 50 %. **SB** : check 69 %, mise 33 % 25 %, mise 75 % 6 %.

| Main de SB | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 69 % | 31 % | 0 % |
| Double paire | 67 % | 33 % | 0 % |
| Top paire petit kicker | 51 % | 32 % | 17 % |
| Paire sous la carte haute | 82 % | 17 % | 0 % |
| Deuxième paire | 59 % | 35 % | 6 % |
| Paire basse | 52 % | 47 % | 1 % |
| Ventral | 44 % | 49 % | 8 % |
| Hauteur Roi | 77 % | 22 % | 1 % |
| Air | 75 % | 18 % | 7 % |

**BB face à la mise 33 %** : fold 20 %, call 53 %, relance 27 %. Continue : double paire, top paire petit kicker, deuxième paire, paire basse, petite paire servie, ventral, hauteur roi. Mixte : air (67 %).

**Deuxième mise de SB (60 % du pot) selon la turn** : A 57, K 34, Q 35, J 45, T 40, 9 31, 8 30, 7 35, 6 43, 5 42, 4 45, 3 34, 2 45.

- **Turn 5♠** (SB mise 44 %). Mise : brelan ou mieux, quinte, top paire petit kicker, deuxième paire, quinte ouverte, ventral. Mixte : paire basse (30 %), air (36 %). Checke : double paire, paire sous la carte haute, hauteur roi.
  - BB couche 38 %. Continue : brelan ou mieux, quinte, double paire, top paire petit kicker, deuxième paire, paire basse, petite paire servie, quinte ouverte, ventral. Couche : hauteur roi, air.
- **River 9♥ après 5♠, BB face au tapis** : couche 45 %. Paie : brelan ou mieux, quinte, double paire, top paire petit kicker, deuxième paire. Mixte : paire basse (36 %). Couche : petite paire servie, hauteur roi, air.

#### SPN-24. 3 joueurs, SB ouvre 2x, BB paie, flop K♦ 8♥ 3♣

Pot 4 BB, reste 16 BB. Équité de SB : 52 %. **SB** : check 60 %, mise 33 % 31 %, mise 75 % 9 %.

| Main de SB | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 89 % | 11 % | 0 % |
| Double paire | 56 % | 41 % | 3 % |
| Overpaire | 42 % | 54 % | 4 % |
| Top paire gros kicker | 34 % | 33 % | 33 % |
| Top paire petit kicker | 41 % | 43 % | 15 % |
| Paire sous la carte haute | 88 % | 12 % | 0 % |
| Deuxième paire | 64 % | 35 % | 1 % |
| Paire basse | 51 % | 48 % | 0 % |
| Hauteur As | 66 % | 27 % | 7 % |
| Air | 66 % | 25 % | 9 % |

**BB face à la mise 33 %** : fold 22 %, call 61 %, relance 17 %. Continue : double paire, top paire gros kicker, top paire petit kicker, deuxième paire, paire basse, petite paire servie, hauteur as. Mixte : air (56 %).

**Deuxième mise de SB (60 % du pot) selon la turn** : A 23, K 39, Q 41, J 43, T 44, 9 44, 8 31, 7 43, 6 36, 5 37, 4 33, 3 36, 2 30.

- **Turn 2♠** (SB mise 29 %). Mise : top paire gros kicker, quinte ouverte. Mixte : top paire petit kicker (64 %), ventral (43 %). Checke : double paire, overpaire, paire sous la carte haute, deuxième paire, paire basse, hauteur as, air.
  - BB couche 40 %. Continue : brelan ou mieux, double paire, top paire gros kicker, top paire petit kicker, deuxième paire, paire basse, quinte ouverte, ventral. Mixte : petite paire servie (37 %). Couche : hauteur as, air.
- **River 5♥ après 2♠, BB face au tapis** : couche 46 %. Paie : brelan ou mieux, quinte, double paire, top paire gros kicker, top paire petit kicker. Mixte : deuxième paire (36 %). Couche : paire basse, petite paire servie, hauteur as.

#### SPN-25. 3 joueurs, SB ouvre 2x, BB paie, flop Q♠ J♠ 7♦

Pot 4 BB, reste 16 BB. Équité de SB : 54 %. **SB** : check 45 %, mise 33 % 32 %, mise 75 % 23 %.

| Main de SB | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 36 % | 64 % | 0 % |
| Double paire | 33 % | 57 % | 9 % |
| Overpaire | 13 % | 14 % | 73 % |
| Top paire gros kicker | 1 % | 19 % | 80 % |
| Top paire petit kicker | 11 % | 27 % | 62 % |
| Deuxième paire | 58 % | 40 % | 2 % |
| Paire basse + tirage couleur | 80 % | 20 % | 0 % |
| Paire basse | 67 % | 32 % | 0 % |
| Tirage couleur | 36 % | 40 % | 24 % |
| Quinte ouverte | 35 % | 49 % | 16 % |
| Ventral | 27 % | 24 % | 49 % |
| Hauteur As | 55 % | 28 % | 18 % |
| Hauteur Roi | 43 % | 24 % | 33 % |
| Air | 66 % | 29 % | 5 % |

**BB face à la mise 33 %** : fold 25 %, call 64 %, relance 11 %. Continue : double paire, top paire gros kicker, top paire petit kicker, deuxième paire, paire basse + tirage couleur, paire basse, petite paire servie, tirage couleur, quinte ouverte, ventral, hauteur as. Mixte : hauteur roi (50 %). Couche : air.

**Deuxième mise de SB (60 % du pot) selon la turn** : A 30, K 43, Q 49, J 51, T 35, 9 37, 8 43, 7 23, 6 41, 5 37, 4 42, 3 40, 2 40.

- **Turn 2♣** (SB mise 42 %). Mise : brelan ou mieux, top paire gros kicker, top paire petit kicker, tirage couleur, quinte ouverte, ventral. Mixte : double paire (42 %), overpaire (32 %), deuxième paire (51 %). Checke : paire basse + tirage couleur, paire basse, hauteur as, hauteur roi, air.
  - BB couche 36 %. Continue : brelan ou mieux, double paire, top paire gros kicker, top paire petit kicker, deuxième paire, paire basse + tirage couleur, paire basse, tirage couleur, quinte ouverte. Mixte : ventral (32 %). Couche : petite paire servie, hauteur as, hauteur roi, air.
- **River 5♥ après 2♣, BB face au tapis** : couche 47 %. Paie : brelan ou mieux, double paire, top paire gros kicker, top paire petit kicker, deuxième paire. Mixte : paire basse (35 %). Couche : hauteur as, hauteur roi, air.

#### SPN-26. 3 joueurs, SB ouvre 2x, BB paie, flop T♦ 7♥ 4♣

Pot 4 BB, reste 16 BB. Équité de SB : 51 %. **SB** : check 42 %, mise 33 % 18 %, mise 75 % 40 %.

| Main de SB | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Double paire | 42 % | 57 % | 1 % |
| Overpaire | 24 % | 23 % | 53 % |
| Top paire gros kicker | 24 % | 6 % | 71 % |
| Top paire petit kicker | 7 % | 0 % | 93 % |
| Deuxième paire | 36 % | 29 % | 35 % |
| Paire basse | 52 % | 37 % | 11 % |
| Quinte ouverte | 33 % | 35 % | 32 % |
| Ventral | 21 % | 16 % | 63 % |
| Deux overcards | 31 % | 21 % | 48 % |
| Hauteur As | 61 % | 13 % | 26 % |
| Hauteur Roi | 65 % | 9 % | 26 % |
| Air | 58 % | 8 % | 34 % |

**BB face à la mise 75 %** : fold 34 %, call 63 %, relance 3 %. Continue : double paire, top paire gros kicker, top paire petit kicker, deuxième paire, paire basse, quinte ouverte, ventral, deux overcards. Mixte : hauteur as (62 %). Couche : petite paire servie, hauteur roi, air.

**Deuxième mise de SB (60 % du pot) selon la turn** : A 56, K 71, Q 81, J 72, T 37, 9 62, 8 48, 7 47, 6 45, 5 44, 4 45, 3 45, 2 48.

- **Turn 2♠** (SB mise 47 %). Mise : top paire petit kicker, deuxième paire, quinte ouverte. Mixte : top paire gros kicker (68 %), deux overcards (37 %). Checke : double paire, overpaire, paire basse, ventral, hauteur as, hauteur roi, air.
  - BB couche 38 %. Continue : double paire, top paire gros kicker, top paire petit kicker, deuxième paire. Mixte : paire basse (67 %), quinte ouverte (44 %), ventral (38 %), deux overcards (40 %). Couche : hauteur as, hauteur roi, air.
- **River 3♥ après 2♠, BB face au tapis** : couche 28 %. Paie : brelan ou mieux, quinte, double paire, top paire gros kicker, top paire petit kicker, deuxième paire, paire basse. Couche : deux overcards, air.

#### SPN-27. 3 joueurs, SB ouvre 2x, BB paie, flop 8♠ 6♠ 5♦

Pot 4 BB, reste 16 BB. Équité de SB : 50 %. **SB** : check 56 %, mise 33 % 24 %, mise 75 % 19 %.

| Main de SB | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Quinte | 45 % | 55 % | 0 % |
| Double paire | 56 % | 44 % | 0 % |
| Overpaire | 14 % | 29 % | 57 % |
| Top paire gros kicker | 35 % | 9 % | 56 % |
| Top paire petit kicker | 16 % | 23 % | 61 % |
| Deuxième paire | 62 % | 31 % | 8 % |
| Paire basse + tirage couleur | 72 % | 20 % | 8 % |
| Paire basse | 72 % | 21 % | 7 % |
| Tirage couleur | 47 % | 35 % | 18 % |
| Quinte ouverte | 49 % | 36 % | 15 % |
| Ventral | 54 % | 26 % | 21 % |
| Deux overcards | 69 % | 18 % | 13 % |
| Hauteur As | 90 % | 6 % | 4 % |
| Hauteur Roi | 100 % | 0 % | 0 % |
| Air | 100 % | 0 % | 0 % |

**BB face à la mise 33 %** : fold 15 %, call 64 %, relance 20 %. Continue : brelan ou mieux, quinte, double paire, top paire gros kicker, top paire petit kicker, deuxième paire, paire basse + tirage couleur, paire basse, tirage couleur, quinte ouverte, ventral, deux overcards. Mixte : petite paire servie (50 %). Couche : hauteur as, hauteur roi, air.

**Deuxième mise de SB (60 % du pot) selon la turn** : A 52, K 57, Q 65, J 72, T 72, 9 32, 8 60, 7 30, 6 59, 5 44, 4 41, 3 52, 2 54.

- **Turn T♣** (SB mise 75 %). Mise : quinte, double paire, overpaire, top paire gros kicker + tirage couleur, top paire petit kicker + tirage couleur, top paire gros kicker, top paire petit kicker, deuxième paire, quinte ouverte, ventral. Mixte : paire basse + tirage couleur (37 %), paire basse (46 %), tirage couleur (66 %). Checke : deux overcards, hauteur as.
  - BB couche 33 %. Continue : quinte, double paire, top paire gros kicker + tirage couleur, top paire petit kicker + tirage couleur, top paire gros kicker, top paire petit kicker, deuxième paire, paire basse + tirage couleur, tirage couleur, quinte ouverte. Mixte : paire basse (62 %). Couche : petite paire servie, ventral, deux overcards, hauteur as.
- **River 2♣ après T♣, BB face au tapis** : couche 45 %. Paie : quinte, double paire, top paire gros kicker, top paire petit kicker, deuxième paire. Mixte : paire basse (57 %). Couche : deux overcards, hauteur as, hauteur roi, air.

#### SPN-28. 3 joueurs, SB ouvre 2x, BB paie, flop K♦ K♥ 5♣

Pot 4 BB, reste 16 BB. Équité de SB : 51 %. **SB** : check 67 %, mise 33 % 23 %, mise 75 % 10 %.

| Main de SB | Check | Mise 33 % | Mise 75 % |
|---|---|---|---|
| Brelan ou mieux | 49 % | 33 % | 18 % |
| Overpaire | 64 % | 36 % | 0 % |
| Paire sous la carte haute | 100 % | 0 % | 0 % |
| Deuxième paire | 57 % | 28 % | 15 % |
| Hauteur As | 72 % | 25 % | 3 % |
| Air | 70 % | 20 % | 10 % |

**BB face à la mise 33 %** : fold 21 %, call 60 %, relance 19 %. Continue : brelan ou mieux, paire sous la carte haute, deuxième paire, petite paire servie, hauteur as. Mixte : air (63 %).

**Deuxième mise de SB (60 % du pot) selon la turn** : A 32, K 40, Q 35, J 38, T 38, 9 47, 8 43, 7 42, 6 53, 5 38, 4 54, 3 50, 2 48.

- **Turn 2♠** (SB mise 48 %). Mise : brelan ou mieux, double paire, paire basse, quinte ouverte. Mixte : deuxième paire (61 %), air (41 %). Checke : overpaire, ventral, hauteur as.
  - BB couche 36 %. Continue : brelan ou mieux, double paire, deuxième paire, paire basse, petite paire servie, quinte ouverte, ventral, hauteur as. Mixte : air (32 %).
- **River 8♥ après 2♠, BB face au tapis** : couche 46 %. Paie : brelan ou mieux, double paire, deuxième paire, paire basse. Couche : petite paire servie, hauteur as, air.

#### SPN-29. Tête-à-tête, pot limpé, flop A♦ 7♥ 2♣

Pot 2 BB, reste 17 BB. Équité de SB : 49 %. **SB** : check 54 %, mise 50 % 46 %.

**BB, premier à parler** : check 67 %, mise 50 % 33 %. Mixte : double paire (53 %), top paire petit kicker (53 %), deuxième paire (38 %), paire basse (36 %), petite paire servie (45 %), ventral (48 %). Checke : hauteur roi, air.

**SB face à cette mise** : couche 28 %. Continue : brelan ou mieux, double paire, top paire petit kicker, deuxième paire, paire basse, petite paire servie, ventral, hauteur roi. Mixte : air (54 %).

| Main de SB | Check | Mise 50 % |
|---|---|---|
| Brelan ou mieux | 29 % | 71 % |
| Double paire | 0 % | 100 % |
| Top paire petit kicker | 0 % | 100 % |
| Deuxième paire | 44 % | 56 % |
| Paire basse | 57 % | 43 % |
| Petite paire servie | 70 % | 30 % |
| Ventral | 41 % | 59 % |
| Hauteur Roi | 90 % | 10 % |
| Air | 58 % | 42 % |

**BB face à la mise 50 %** : fold 37 %, call 45 %, relance 18 %. Continue : double paire, top paire petit kicker, deuxième paire, paire basse, petite paire servie, ventral, hauteur roi. Mixte : air (36 %).

**Deuxième mise de SB (60 % du pot) selon la turn** : A 64, K 49, Q 54, J 69, T 77, 9 62, 8 62, 7 53, 6 69, 5 69, 4 70, 3 73, 2 49.

- **Turn 5♠** (SB mise 72 %). Mise : brelan ou mieux, quinte, double paire, top paire petit kicker, deuxième paire, ventral, air. Mixte : paire basse (52 %), petite paire servie (64 %), quinte ouverte (43 %). Checke : hauteur roi.
  - BB couche 40 %. Continue : quinte, double paire, deuxième paire, paire basse, petite paire servie, ventral. Couche : hauteur roi, air.
- **River 9♥ après 5♠, BB face au tapis** : couche 62 %. Paie : quinte, double paire. Mixte : deuxième paire (64 %), paire basse (31 %). Couche : petite paire servie, hauteur roi, air.

#### SPN-30. Tête-à-tête, pot limpé, flop K♦ 8♥ 3♣

Pot 2 BB, reste 17 BB. Équité de SB : 50 %. **SB** : check 57 %, mise 50 % 43 %.

**BB, premier à parler** : check 74 %, mise 50 % 26 %. Mixte : double paire (56 %), top paire petit kicker (42 %). Checke : deuxième paire, paire basse, petite paire servie, hauteur as, air.

**SB face à cette mise** : couche 30 %. Continue : double paire, top paire petit kicker, deuxième paire, paire basse, petite paire servie, hauteur as. Mixte : air (52 %).

| Main de SB | Check | Mise 50 % |
|---|---|---|
| Double paire | 0 % | 100 % |
| Top paire petit kicker | 29 % | 71 % |
| Deuxième paire | 57 % | 43 % |
| Paire basse | 53 % | 47 % |
| Petite paire servie | 87 % | 13 % |
| Hauteur As | 88 % | 11 % |
| Air | 61 % | 39 % |

**BB face à la mise 50 %** : fold 37 %, call 51 %, relance 12 %. Continue : double paire, top paire petit kicker, deuxième paire, paire basse, petite paire servie, hauteur as. Mixte : air (39 %).

**Deuxième mise de SB (60 % du pot) selon la turn** : A 32, K 59, Q 43, J 59, T 66, 9 60, 8 45, 7 60, 6 61, 5 64, 4 62, 3 54, 2 56.

- **Turn 2♠** (SB mise 57 %). Mise : double paire, top paire petit kicker, deuxième paire, petite paire servie. Mixte : paire basse (38 %), quinte ouverte (56 %), ventral (61 %), air (46 %). Checke : hauteur as.
  - BB couche 39 %. Continue : brelan ou mieux, double paire, top paire petit kicker, deuxième paire, paire basse, ventral. Couche : hauteur as, air.
- **River 5♥ après 2♠, BB face au tapis** : couche 62 %. Paie : brelan ou mieux, quinte, double paire. Mixte : top paire petit kicker (64 %). Couche : deuxième paire, paire basse.

#### SPN-31. Tête-à-tête, pot limpé, flop Q♠ J♠ 7♦

Pot 2 BB, reste 17 BB. Équité de SB : 50 %. **SB** : check 64 %, mise 50 % 36 %.

**BB, premier à parler** : check 89 %, mise 50 % 11 %. Mixte : double paire (53 %). Checke : top paire petit kicker, deuxième paire, paire basse + tirage couleur, paire basse, petite paire servie, tirage couleur, quinte ouverte, ventral, hauteur as, hauteur roi, air.

**SB face à cette mise** : couche 34 %. Continue : double paire, top paire petit kicker, deuxième paire, paire basse + tirage couleur, paire basse, petite paire servie, tirage couleur, quinte ouverte, ventral, hauteur as, hauteur roi. Couche : air.

| Main de SB | Check | Mise 50 % |
|---|---|---|
| Double paire | 0 % | 100 % |
| Top paire petit kicker | 32 % | 68 % |
| Deuxième paire | 61 % | 38 % |
| Paire basse + tirage couleur | 70 % | 30 % |
| Paire basse | 75 % | 25 % |
| Petite paire servie | 89 % | 11 % |
| Tirage couleur | 41 % | 59 % |
| Quinte ouverte | 32 % | 68 % |
| Ventral | 52 % | 48 % |
| Hauteur As | 82 % | 18 % |
| Hauteur Roi | 89 % | 11 % |
| Air | 65 % | 35 % |

**BB face à la mise 50 %** : fold 37 %, call 56 %, relance 7 %. Continue : double paire, top paire petit kicker, deuxième paire, paire basse + tirage couleur, paire basse, petite paire servie, tirage couleur, quinte ouverte, ventral, hauteur as, hauteur roi. Couche : air.

**Deuxième mise de SB (60 % du pot) selon la turn** : A 42, K 48, Q 56, J 45, T 56, 9 54, 8 59, 7 31, 6 54, 5 53, 4 52, 3 50, 2 49.

- **Turn 2♣** (SB mise 45 %). Mise : double paire, top paire petit kicker, tirage couleur, quinte ouverte. Mixte : brelan ou mieux (54 %), deuxième paire (55 %), ventral (56 %), hauteur roi (45 %). Checke : paire basse + tirage couleur, paire basse, hauteur as, air.
  - BB couche 37 %. Continue : brelan ou mieux, double paire, top paire petit kicker, deuxième paire, paire basse + tirage couleur, paire basse, tirage couleur, quinte ouverte. Mixte : ventral (35 %). Couche : petite paire servie, hauteur as, hauteur roi, air.
- **River 5♥ après 2♣, BB face au tapis** : couche 64 %. Paie : brelan ou mieux, double paire. Mixte : top paire petit kicker (42 %). Couche : deuxième paire, paire basse, hauteur as, hauteur roi, air.

#### SPN-32. Tête-à-tête, pot limpé, flop T♦ 7♥ 4♣

Pot 2 BB, reste 17 BB. Équité de SB : 51 %. **SB** : check 53 %, mise 50 % 47 %.

**BB, premier à parler** : check 91 %, mise 50 % 9 %. Checke : double paire, top paire petit kicker, deuxième paire, paire basse, petite paire servie, quinte ouverte, ventral, hauteur as, hauteur roi, air.

**SB face à cette mise** : couche 30 %. Continue : brelan ou mieux, double paire, top paire petit kicker, deuxième paire, paire basse, petite paire servie, quinte ouverte, ventral, hauteur as. Mixte : hauteur roi (64 %). Couche : air.

| Main de SB | Check | Mise 50 % |
|---|---|---|
| Brelan ou mieux | 0 % | 100 % |
| Double paire | 0 % | 100 % |
| Top paire petit kicker | 16 % | 84 % |
| Deuxième paire | 55 % | 45 % |
| Paire basse | 64 % | 36 % |
| Petite paire servie | 100 % | 0 % |
| Quinte ouverte | 35 % | 65 % |
| Ventral | 41 % | 59 % |
| Hauteur As | 97 % | 3 % |
| Hauteur Roi | 73 % | 27 % |
| Air | 52 % | 48 % |

**BB face à la mise 50 %** : fold 36 %, call 51 %, relance 13 %. Continue : double paire, top paire petit kicker, deuxième paire, paire basse, quinte ouverte, ventral. Mixte : hauteur as (66 %), hauteur roi (48 %). Couche : petite paire servie, air.

**Deuxième mise de SB (60 % du pot) selon la turn** : A 51, K 55, Q 65, J 65, T 65, 9 69, 8 66, 7 35, 6 63, 5 67, 4 32, 3 69, 2 64.

- **Turn 2♠** (SB mise 64 %). Mise : brelan ou mieux, double paire, top paire petit kicker, deuxième paire. Mixte : paire basse (35 %), quinte ouverte (55 %), ventral (68 %), air (55 %). Checke : hauteur roi.
  - BB couche 30 %. Continue : double paire, top paire petit kicker, deuxième paire, paire basse, quinte ouverte. Mixte : ventral (51 %). Couche : hauteur as, hauteur roi, air.
- **River 3♥ après 2♠, BB face au tapis** : couche 64 %. Paie : quinte, double paire. Mixte : top paire petit kicker (62 %), deuxième paire (31 %). Couche : paire basse, air.

#### SPN-33. Tête-à-tête, pot limpé, flop 8♠ 6♠ 5♦

Pot 2 BB, reste 17 BB. Équité de SB : 50 %. **SB** : check 50 %, mise 50 % 50 %.

**BB, premier à parler** : check 89 %, mise 50 % 11 %. Checke : quinte, double paire, top paire gros kicker, top paire petit kicker, deuxième paire, paire basse + tirage couleur, paire basse, petite paire servie, tirage couleur, quinte ouverte, ventral, hauteur as, hauteur roi, air.

**SB face à cette mise** : couche 31 %. Continue : brelan ou mieux, quinte, double paire, top paire gros kicker, top paire petit kicker, paire sous la carte haute, deuxième paire, paire basse + tirage couleur, paire basse, tirage couleur, quinte ouverte. Mixte : ventral (54 %). Couche : petite paire servie, hauteur as, hauteur roi, air.

| Main de SB | Check | Mise 50 % |
|---|---|---|
| Brelan ou mieux | 30 % | 70 % |
| Quinte | 0 % | 100 % |
| Double paire | 18 % | 82 % |
| Top paire gros kicker | 2 % | 98 % |
| Top paire petit kicker | 42 % | 58 % |
| Paire sous la carte haute | 28 % | 72 % |
| Deuxième paire | 71 % | 29 % |
| Paire basse + tirage couleur | 45 % | 55 % |
| Paire basse | 71 % | 29 % |
| Petite paire servie | 100 % | 0 % |
| Tirage couleur | 32 % | 68 % |
| Quinte ouverte | 45 % | 55 % |
| Ventral | 45 % | 55 % |
| Hauteur As | 68 % | 32 % |
| Hauteur Roi | 70 % | 30 % |
| Air | 58 % | 42 % |

**BB face à la mise 50 %** : fold 36 %, call 47 %, relance 17 %. Continue : quinte, double paire, top paire gros kicker, top paire petit kicker, deuxième paire, paire basse + tirage couleur, paire basse, tirage couleur, quinte ouverte. Mixte : ventral (41 %). Couche : petite paire servie, hauteur as, hauteur roi, air.

**Deuxième mise de SB (60 % du pot) selon la turn** : A 65, K 67, Q 71, J 72, T 74, 9 58, 8 62, 7 43, 6 51, 5 52, 4 68, 3 67, 2 69.

- **Turn T♣** (SB mise 74 %). Mise : brelan ou mieux, quinte, double paire, top paire petit kicker + tirage couleur, top paire petit kicker, deuxième paire, paire basse + tirage couleur, petite paire servie. Mixte : paire basse (62 %), tirage couleur (56 %), quinte ouverte (67 %), ventral (63 %), hauteur as (61 %). Checke : hauteur roi, air.
  - BB couche 35 %. Continue : double paire, top paire petit kicker + tirage couleur, top paire petit kicker, deuxième paire, paire basse + tirage couleur, tirage couleur. Mixte : paire basse (57 %), quinte ouverte (51 %). Couche : ventral.
- **River 2♣ après T♣, BB face au tapis** : couche 65 %. Paie : double paire, top paire petit kicker. Mixte : deuxième paire (35 %). Couche : paire basse, hauteur as, hauteur roi, air.

#### SPN-34. Tête-à-tête, pot limpé, flop K♦ K♥ 5♣

Pot 2 BB, reste 17 BB. Équité de SB : 50 %. **SB** : check 53 %, mise 50 % 47 %.

**BB, premier à parler** : check 80 %, mise 50 % 20 %. Mixte : brelan ou mieux (36 %). Checke : deuxième paire, petite paire servie, hauteur as, air.

**SB face à cette mise** : couche 29 %. Continue : brelan ou mieux, paire sous la carte haute, deuxième paire, petite paire servie, hauteur as. Mixte : air (61 %).

| Main de SB | Check | Mise 50 % |
|---|---|---|
| Brelan ou mieux | 23 % | 77 % |
| Paire sous la carte haute | 0 % | 100 % |
| Deuxième paire | 44 % | 56 % |
| Petite paire servie | 66 % | 34 % |
| Hauteur As | 58 % | 42 % |
| Air | 55 % | 45 % |

**BB face à la mise 50 %** : fold 37 %, call 46 %, relance 17 %. Continue : brelan ou mieux, deuxième paire, petite paire servie, hauteur as. Mixte : air (53 %).

**Deuxième mise de SB (60 % du pot) selon la turn** : A 53, K 54, Q 50, J 53, T 65, 9 73, 8 70, 7 74, 6 75, 5 48, 4 73, 3 71, 2 69.

- **Turn 2♠** (SB mise 69 %). Mise : brelan ou mieux, double paire, paire sous la carte haute, deuxième paire, paire basse, hauteur as. Mixte : quinte ouverte (35 %), ventral (63 %), air (45 %).
  - BB couche 35 %. Continue : brelan ou mieux, double paire, deuxième paire, paire basse, petite paire servie, ventral, hauteur as. Mixte : air (36 %).
- **River 8♥ après 2♠, BB face au tapis** : couche 63 %. Paie : brelan ou mieux, double paire, deuxième paire. Mixte : paire basse (42 %). Couche : petite paire servie, hauteur as, air.

---

## 14E. Postflop en Expresso, 13 BB

24 flops résolus avec tes ranges à 12-14 BB (source `S3`). Mêmes tailles et mêmes limites qu'en 14D. Pour 10 à 15 BB, utiliser cette section ; au-dessus, 14D.

### 14E.1 Vue d'ensemble

| ID | Pot | Flop | Équité agresseur | Check | Petite mise | Grosse mise | Folds face à la mise principale | Remise, turn As | Turn Roi | Turn Dame |
|---|---|---|---|---|---|---|---|---|---|---|
| SPC-01 | Tête-à-tête, SB relance 2x, BB paie | A♦ 7♥ 2♣ | 54 % | 63 % | 36 % | 1 % | 38 % | 55 | 43 | 40 |
| SPC-02 | Tête-à-tête, SB relance 2x, BB paie | K♦ 8♥ 3♣ | 65 % | 4 % | 96 % | 0 % | 56 % | 49 | 70 | 39 |
| SPC-03 | Tête-à-tête, SB relance 2x, BB paie | Q♠ J♠ 7♦ | 66 % | 9 % | 90 % | 1 % | 56 % | 84 | 65 | 61 |
| SPC-04 | Tête-à-tête, SB relance 2x, BB paie | T♦ 7♥ 4♣ | 61 % | 11 % | 60 % | 29 % | 39 % | 59 | 89 | 98 |
| SPC-05 | Tête-à-tête, SB relance 2x, BB paie | 8♠ 6♠ 5♦ | 51 % | 49 % | 33 % | 18 % | 16 % | 47 | 79 | 65 |
| SPC-06 | Tête-à-tête, SB relance 2x, BB paie | K♦ K♥ 5♣ | 64 % | 7 % | 68 % | 24 % | 60 % | 22 | 52 | 18 |
| SPC-07 | 3 joueurs, BTN ouvre 2x, BB paie | A♦ 7♥ 2♣ | 62 % | 19 % | 81 % | 0 % | 51 % | 47 | 45 | 76 |
| SPC-08 | 3 joueurs, BTN ouvre 2x, BB paie | K♦ 8♥ 3♣ | 61 % | 29 % | 71 % | 0 % | 49 % | 43 | 43 | 61 |
| SPC-09 | 3 joueurs, BTN ouvre 2x, BB paie | Q♠ J♠ 7♦ | 63 % | 27 % | 61 % | 13 % | 43 % | 74 | 47 | 50 |
| SPC-10 | 3 joueurs, BTN ouvre 2x, BB paie | T♦ 7♥ 4♣ | 57 % | 46 % | 48 % | 6 % | 29 % | 95 | 95 | 95 |
| SPC-11 | 3 joueurs, BTN ouvre 2x, BB paie | 8♠ 6♠ 5♦ | 49 % | 78 % | 16 % | 6 % | 21 % | 66 | 62 | 64 |
| SPC-12 | 3 joueurs, BTN ouvre 2x, BB paie | K♦ K♥ 5♣ | 63 % | 31 % | 67 % | 2 % | 60 % | 18 | 41 | 22 |
| SPC-13 | 3 joueurs, SB ouvre 2x, BB paie | A♦ 7♥ 2♣ | 48 % | 61 % | 29 % | 10 % | 12 % | 49 | 7 | 33 |
| SPC-14 | 3 joueurs, SB ouvre 2x, BB paie | K♦ 8♥ 3♣ | 50 % | 45 % | 53 % | 2 % | 20 % | 0 | 55 | 24 |
| SPC-15 | 3 joueurs, SB ouvre 2x, BB paie | Q♠ J♠ 7♦ | 55 % | 19 % | 61 % | 20 % | 25 % | 5 | 33 | 50 |
| SPC-16 | 3 joueurs, SB ouvre 2x, BB paie | T♦ 7♥ 4♣ | 54 % | 7 % | 34 % | 59 % | 42 % | 56 | 69 | 82 |
| SPC-17 | 3 joueurs, SB ouvre 2x, BB paie | 8♠ 6♠ 5♦ | 53 % | 17 % | 51 % | 32 % | 16 % | 32 | 39 | 62 |
| SPC-18 | 3 joueurs, SB ouvre 2x, BB paie | K♦ K♥ 5♣ | 46 % | 100 % | 0 % | 0 % | 21 % | 26 | 20 | 52 |
| SPC-19 | Tête-à-tête, pot limpé | A♦ 7♥ 2♣ | 51 % | 38 % | 62 % | non testé | 38 % | 66 | 45 | 56 |
| SPC-20 | Tête-à-tête, pot limpé | K♦ 8♥ 3♣ | 51 % | 56 % | 44 % | non testé | 41 % | 65 | 49 | 35 |
| SPC-21 | Tête-à-tête, pot limpé | Q♠ J♠ 7♦ | 51 % | 66 % | 34 % | non testé | 41 % | 65 | 41 | 43 |
| SPC-22 | Tête-à-tête, pot limpé | T♦ 7♥ 4♣ | 52 % | 55 % | 45 % | non testé | 40 % | 72 | 52 | 62 |
| SPC-23 | Tête-à-tête, pot limpé | 8♠ 6♠ 5♦ | 52 % | 50 % | 50 % | non testé | 39 % | 76 | 63 | 66 |
| SPC-24 | Tête-à-tête, pot limpé | K♦ K♥ 5♣ | 52 % | 54 % | 46 % | non testé | 43 % | 66 | 50 | 39 |

Petite mise = 33 % du pot, ou 50 % en pot limpé. Les trois dernières colonnes donnent la fréquence de deuxième mise, en %.

### 14E.2 Ce qui change par rapport à 18 BB

| ID | Règle | Chiffres (18 BB → 13 BB) | Src |
|---|---|---|---|
| SPR-11 | En tête-à-tête, SB qui a relancé : miser petit encore plus souvent sur K-8-3, Q-J-7, T-7-4 et K-K-5 | Checks : 17 à 27 % → 4 à 11 % | S3 |
| SPR-12 | Exception, le flop As sec : en tête-à-tête, checker souvent, car tes As dépareillés ont déjà fait tapis préflop | A-7-2 : 16 % de checks → 63 % | S3 |
| SPR-13 | Sur 8-6-5, l'agresseur en position checke toujours beaucoup | Tête-à-tête : 44 % → 49 %. Bouton à 3 joueurs : 67 % → 78 % | S3 |
| SPR-14 | En SB contre BB à 3 joueurs, miser bien plus qu'à 18 BB, sauf sur A-7-2 et K-K-5 | Checks sur Q-J-7, T-7-4, 8-6-5 : 42 à 56 % → 7 à 19 %. Sur K-K-5 : 100 % | S3 |
| SPR-15 | En position, turn Roi ou Dame sur T-7-4 : remiser presque toujours | 89 à 98 % | S3 |
| SPR-16 | Face à un tapis à la river dans un pot relancé, payer large : il reste peu à payer pour un gros pot | Folds : 24 à 46 % | S3 |
| SPR-17 | En pot limpé, presque rien ne change. La BB couche un peu plus face à une demi-mise | 36-37 % de folds → 38 à 43 % | S3 |

Les fiches main par main de ces 24 flops sont dans la page « Ranges postflop », pas dans ce fichier, pour limiter sa longueur.


---

## 15. Limites et prochaines vidéos

**Ce que cette base ne contient pas :**

- Les tableaux de ranges préflop complets, affichés à l'écran et absents des transcriptions. Tes ranges d'Expresso sont en 5C ; celles de 6-max et 8-max jusqu'à 25 BB sont estimées en 5D ; au-dessus, 6B.4 donne des repères à 50 BB, pas les ranges complètes. Le postflop est couvert par 14C (15 flops) et 14D et 14E (58 flops).
- Expresso, avant le flop : les réponses exactes à une ouverture de 2,5x et plus en tête-à-tête et en SB (6C donne une estimation pour la BB contre le bouton), et la SB à 3 joueurs qui limpe puis se fait relancer sous 20 BB (GTR-04 couvre 25 BB).
- Expresso, après le flop : les fréquences exactes à 25 BB, à moins de 10 BB et à trois joueurs (9H et 8C donnent les principes). PST2 possède des solutions de flops à 25 BB et de 5,5 à 11 BB, mais seule leur liste est sur l'ordinateur, pas les stratégies.
- Les pots 4-bet.
- La bataille de blindes à moins de 30 BB et au-delà du flop.
- Une solution universelle : les chiffres des vidéos et des calculs valent pour le spot cité.

**Un chiffre de source à ne pas retenir :** V7 évoque environ 35 % d'équité pour AA contre cinq joueurs, à l'oral. Contre cinq mains au hasard, une simulation de 2 millions de coups donne environ 49 %. L'idée reste juste : AA perd beaucoup de valeur à plusieurs.

**À ajouter en priorité :** flops à 25 BB calculés au solveur, ranges complètes à 40-100 BB, pots 4-bet.

### Sources

| Code | Vidéo | Chaîne |
|---|---|---|
| V1 | [Maîtriser les ranges préflop](https://www.youtube.com/watch?v=n_3_Zzc8hJw) | Kill Tilt |
| V2 | [Construire sa stratégie de c-bet au bouton](https://www.youtube.com/watch?v=76nXJ-Glw_0) | Winamax |
| V3 | [Mastering The Fundamentals: Big Blind Strategy](https://www.youtube.com/watch?v=TxUonavDYGw) | Jonathan Little |
| V4 | [Les bases du poker #3 : position, profiling, équité](https://www.youtube.com/watch?v=Y68SCLgKntw) | Kill Tilt (2017) |
| V5 | [Le concept de cotes](https://www.youtube.com/watch?v=mtO3rw92Cuc) | Kill Tilt |
| V6 | [Le sizing géométrique](https://www.youtube.com/watch?v=sprpc0V3K_I) | Kill Tilt |
| V7 | [1h30 pour tout comprendre au 3-bet](https://www.youtube.com/watch?v=P--bSvQv2tY) | Winamax |
| V8 | [Construire une stratégie en bataille de blindes](https://www.youtube.com/watch?v=6u-2oZ_0_1w) | Winamax |
| V9 | [When To Barrel The Turn](https://www.youtube.com/watch?v=LA38kaSbn8M) | Jonathan Little |
| V10 | [C-bet en position dans les pots 3-bet](https://www.youtube.com/watch?v=KTu9G8TGGcE) | Winamax |
| V11 | [The Mechanics of Bluff Catching](https://www.youtube.com/watch?v=UyWWEQv8QfY) | GTO Wizard |
| V12 | [Maîtriser le jeu short stack](https://www.youtube.com/watch?v=be850uyo0ho) | Winamax |
| V13 | [Mastering The Fundamentals: Multiway Pots](https://www.youtube.com/watch?v=GxeaM640cPQ) | Jonathan Little |
| V14 | [How to Punish Passive Poker Players](https://www.youtube.com/watch?v=SXOIH8c7Vd0) | GTO Wizard |
| V15 | [Stratégie MTT avancée : un pro analyse sa perf (Sylvain Loosli)](https://www.youtube.com/watch?v=XtPihtlg_Oo) | Kill Tilt |
| V16 | [WSOP Main Event Hand History Review](https://www.youtube.com/watch?v=vaJm-Tn2hfs) | Jonathan Little |
| V17 | [I explain all the key decisions from this deep run (Sylvain)](https://www.youtube.com/watch?v=keEO8BtbXl8) | Kill Tilt |
| V18 | [Davidi Kitai Analyzes Your Tournament Mistakes](https://www.youtube.com/watch?v=kUJaCTWQEkk) | Kill Tilt |
| V19 | [Tells, reads et sizings (Flavien, KTPS)](https://www.youtube.com/watch?v=xzKF1HR9hHE) | Kill Tilt |
| V20 | [Deep dive into every poker hand played, part 1](https://www.youtube.com/watch?v=qiVEZ9ZtaQA) | Lex Veldhuis |
| V21 | [Mastering Block Betting in Poker](https://www.youtube.com/watch?v=iYSYNk7JMq0) | GTO Wizard |
| V22 | [Mastering River Decisions](https://www.youtube.com/watch?v=dAyT8irzNKI) | GTO Wizard |
| V23 | [Delayed C-betting Masterclass](https://www.youtube.com/watch?v=-M18uB-wWLI) | Felt Experience Poker |
| V24 | [CRUSH The Turn Like A PRO! (probe)](https://www.youtube.com/watch?v=m7KzTkhGR6I) | Jonathan Little |
| V25 | [Jouer les 3-bet hors de position, avec _WINDA](https://www.youtube.com/watch?v=uG_E6H5q-lY) | Winamax |
| V26 | [Mastering GTO: RFI & 3-Bet Preflop Strategy](https://www.youtube.com/watch?v=-bP4WGak8ng) | Jonathan Little |
| V27 | [Mastering The Fundamentals: Preflop Tournament Strategy](https://www.youtube.com/watch?v=ynXyLQArlOk) | Jonathan Little |
| V28 | [DOMINATE Live Poker with These Preflop Adjustments](https://www.youtube.com/watch?v=ApwEJSJhxKc) | Upswing Poker |
| V29 | [You're Attacking Limpers the Wrong Way](https://www.youtube.com/watch?v=MuHFY4x9rfg) | GTO Wizard |
| V30 | [A Big Blind Strategy You Can Actually Remember](https://www.youtube.com/watch?v=3Hf1uaJp6-w) | GTO Wizard |
| V31 | [Why Everyone Punts in Multiway Pots](https://www.youtube.com/watch?v=KAASuvslFkU) | GTO Wizard |
| V32 | [Les bases en Expresso #4 : les concepts du jeu postflop](https://www.youtube.com/watch?v=6txtJ_hoC5M) | Kill Tilt (2019) |
| V33 | [Les bases en Expresso #5 : focus sur le flop](https://www.youtube.com/watch?v=OzfbIZnBL9A) | Kill Tilt (2019) |
| V34 | [When and How Much to 3-Bet from Out of Position](https://www.youtube.com/watch?v=pK1Xvno9-dI) | Jonathan Little |
| V35 | [RANGE, SIZING : comment décrypter une main](https://www.youtube.com/watch?v=xJPiYLxYdhc) | Kill Tilt |
| V36 | [Lire les ranges et bluffer en Expresso](https://www.youtube.com/watch?v=2nfSDHmiWfc) | Kill Tilt |
| V37 | [Stratégie Expresso avancée : review à 25 €](https://www.youtube.com/watch?v=4cZIZDH4Vac) | Kill Tilt |
| V38 | [Coaching avec Shishi : analyser une main](https://www.youtube.com/watch?v=f1eVGDkOb3s) | Kill Tilt |
| V39 | [Hand reading](https://www.youtube.com/watch?v=ZubT8avEgiE) | Carrot Corner |
| V40 | [How to Tell When You're Being Bluffed](https://www.youtube.com/watch?v=ADaI99Ml7rU) | Carrot Corner |
| V41 | [Bluff Busting, 5 Step Guide](https://www.youtube.com/watch?v=bRdF4OUXy4Q) | hungry horse poker |
| V42 | [You're Sizing Bets Wrong](https://www.youtube.com/watch?v=S9ZuUUG-YBg) | hungry horse poker |
| V43 | [The Perfect Way To Value Bet](https://www.youtube.com/watch?v=wb2gETwXrF8) | Jonathan Little |
| V44 | [How Bet Size Tells Expose Opponents' Range](https://www.youtube.com/watch?v=fPmW_y02u7s) | CrushlivePoker |
| V45 | [Lecture de main à plusieurs joueurs](https://www.youtube.com/watch?v=bMvDV3cjdcw) | CrushlivePoker |
| V46 | [Apprendre à lire la main adverse](https://www.youtube.com/watch?v=CrhNBQf9dBE) | CrushlivePoker |
| V47 | [Comment jouer les blockers au poker ?](https://www.youtube.com/watch?v=UJDqlW7FJWM) | Kill Tilt (2021) |
| V48 | [Why is A5s the Solver's Favorite Hand?](https://www.youtube.com/watch?v=F8iaGHVq0fE) | GTO Wizard |
| V49 | [How to Find Good Bluffs in Poker?](https://www.youtube.com/watch?v=JbyOha1Q7m8) | GTO Wizard |
| V50 | [Poker Blockers and Unblockers](https://www.youtube.com/watch?v=sQcHKtnFLWU) | Poker Made Clear |
| V51 | [Intro to Blockers and Unblockers](https://www.youtube.com/watch?v=AWOyC9nD4u0) | GTOx (VTCheck) |
| V52 | [The Power of Preflop Blockers](https://www.youtube.com/watch?v=DIEoHOkBe6U) | SplitSuit, The Poker Bank |
| V53 | [Bluff 3-Betting With Blockers Preflop](https://www.youtube.com/watch?v=Mmt-e_9doaE) | SplitSuit, The Poker Bank |
| V54 | [Les blockers](https://www.youtube.com/watch?v=SV7Wq3p1RD4) | Tuto-Poker |
| V55 | [Evaluating Blockers](https://www.youtube.com/watch?v=F6Fp6hen0hk) | Guerrilla Poker |
| V56 | [Do Blockers Really Matter?](https://www.youtube.com/watch?v=J77mikR7Vrs) | Upswing Poker |
| V57 | [How Blockers REALLY Work In Poker](https://www.youtube.com/watch?v=4dxS8iTqLVI) | BluffTheSpot |
| V58 | [The Real Reason Blockers Matter](https://www.youtube.com/watch?v=4kyknpR9HZ8) | 2 Card Confidence |
| V59 | [Poker Blockers Explained in 10 Minutes](https://www.youtube.com/watch?v=3PSSChQjxh0) | High Stakes Hands |
| S1 | [postflop-solver](https://github.com/b-inary/postflop-solver), 15 flops, hypothèses en 14C.1 | Calcul |
| S2 | Même solveur, 34 flops en Expresso, hypothèses en 14D.1 | Calcul |
| S3 | Même solveur, 24 flops en Expresso à 13 BB (14E) | Calcul |
| S4 | Même solveur, 2 rivers d'Expresso à 25 BB résolues combo par combo (9K.4), précision 0,8 % du pot | Calcul |
| R1 | Appli River et charts PST2, versions Exploit et GTO. | Tes ranges |
| G1 | Solutions GTO de PST2 en cache (3 joueurs à 25 BB, tête-à-tête à 12,5 BB) et table d'EV de 1 à 35 BB. | Calcul PST2 |
| N1 | Modèle à plusieurs joueurs calé sur G1, contrôles en 5D.7 | Estimation calculée |
| M1 | Base PST2, 7 261 mains d'Expresso Winamax, 20 août au 22 décembre 2026 | Tes parties |
| M2 | Export Betclic, 479 mains, 18 au 25 décembre 2026. La section 9I.5 ajoute les Expressos du 26 décembre | Tes parties |

### Pour ajouter une vidéo

Donner le prochain code (V60), reprendre les préfixes existants (OPN, FAC, TBT, BB, BVB, CBT, EQT, GEO, PRO, SHT, MUL, P3B, TRN, RIV, PAS, FOP, OVR, LMP, P3O, PRB, DLY, RVS, XPO, CAS, SOL, RNG, XPF, XPR, GTX, GTR, NMX, NMR, NMJ, SPR, SPN, SPC, MOI, ADV, LIR, TAI, RAI, BLQ), numéroter à la suite, indiquer la confiance A, B ou C, fusionner les doublons, et noter tout désaccord en 12.5.
