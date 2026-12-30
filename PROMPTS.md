# Prompts à copier-coller

Joins toujours `Kit_Replay_Poker.zip`. Ajoute l'export de tes mains pour les prompts 1, 2 et 4.

## 1. Analyser une session et créer le replay

```
Voici mon kit poker (Kit_Replay_Poker.zip) et l'export de mes dernières mains.

Dézippe le kit et lis INSTRUCTIONS_IA.md en entier avant de commencer. Suis cette méthode à la lettre.

Je veux :
1. Le bilan de la session : résultats, points forts, fuites, comparaison avec la section 0B du cerveau.
2. Un replay animé avec voix, au même niveau que exemple/replay.html, sur les 5 mains les plus instructives. Garde au moins une main bien jouée.
3. Un avis sur chacune de mes décisions, du préflop à la river : bien, correct ou à corriger, avec les chiffres.
4. Trois consignes pour ma prochaine session.

Calcule tout avec les outils du kit. N'invente aucun chiffre. Juge mes décisions, pas le résultat du coup. Crée la page directement, sans me demander de validation.
```

## 2. Analyser une seule main

```
Voici mon kit poker et un export de mains. Lis INSTRUCTIONS_IA.md.
Analyse seulement cette main : [date et heure, ou mes cartes et le board].
Fais le replay avec un avis sur chaque décision. Explique aussi ce qui changerait la réponse.
Ma question sur cette main : [facultatif]
```

## 2 bis. Lire la main adverse et choisir sa taille

```
Voici mon kit poker et une main terminée : [mes cartes, le board, les actions et les tailles].
Raconte ce que chacune de ses actions retire de sa range, puis ce qu'il lui reste.
Si je mise, dis-moi quelles mains me paient et quelle taille leur prend le plus.
Utilise outils/lecture.py et les sections 9I et 9J du cerveau. Dis ce qui est une estimation.
```

## 3. Prendre une leçon

```
Donne-moi une leçon sur [la cote / la SB quand le bouton limpe / la BB contre un limp / le tête-à-tête en SB / payer un tapis / lire ma main].
```

```
Voici mes mains. Fais-moi une leçon sur mes propres erreurs, puis dis-moi quel thème travailler ensuite.
```

## 4. Trouver mes fuites et suivre mes progrès

```
Voici mes mains. Trouve mes fuites, classe-les, et donne-moi trois consignes pour ma prochaine session.
```

```
Voici mes exports de [mois] et de [mois]. Est-ce que je progresse ? Dis clairement quand l'échantillon est trop petit.
Ajoute ensuite un point daté dans la section 0B du cerveau et renvoie-le-moi, sans rien supprimer.
```

## 4 bis. CEV, bankroll et limites

```
Voici mon kit poker. Mon CEV corrigé est de [60] sur [474] spins, à [1 €], sur [Winamax], avec [100 €] de bankroll.
Lis Coaching_Bankroll_CEV.md, puis utilise outils/bankroll.py.
Dis-moi si mon CEV est fiable, si je peux monter, et ce qui te ferait changer d'avis.
Donne toujours le risque de perte à côté du gain.
```

## 4 ter. Où sont les joueurs les plus faibles

```
Voici tous mes exports [Winamax et Betclic]. Analyse le niveau des adversaires : où et à quelle heure font-ils le plus d'erreurs ?
Donne-moi le meilleur créneau, dis si c'est prouvé, et compare avec mon propre jeu.
```

## 4 quater. Quiz et bloqueurs

```
Fais-moi un nouveau quiz avec des spots que je n'ai jamais vus, surtout après le flop.
```

```
Fais-moi une leçon sur les bloqueurs et les débloqueurs.
```

```
Avec [K8s] ou [K9s], laquelle je dois 3-bet face au bouton à [25] BB ? Compte les combos.
```

## 5. Ajouter une vidéo ou un cours au cerveau

```
Voici mon kit poker et une nouvelle source : [lien ou transcription].
Lis la section 0 du cerveau. Ajoute les règles qui n'y sont pas encore, avec le même format, un identifiant et un code source à la suite des autres. Signale les contradictions avec les règles existantes.
Renvoie le cerveau en un seul fichier et liste ce que tu as ajouté.
```

## 6. Améliorer la page

```
Voici mon kit poker. La page est fabriquée par outils/page.py à partir de outils/modele.html.
Je veux changer : [vitesse, couleurs, texte, nouvelle fonction].
Modifie modele.html, refabrique la page avec exemple/mains.json, vérifie-la sur un écran de téléphone, puis renvoie-moi le kit complet en zip.
```

## 7. Ranges, cote et solveur

```
Je fais quoi avec [main] en [position] à [profondeur] BB, si [ce qui s'est passé avant] ?
```

```
J'ai [mes cartes] sur [le board]. Il mise [x] BB dans [y] BB. Est-ce que je dois payer ?
```

```
Passe cette main au solveur et montre-moi la solution rue par rue : [la main].
```

## 8. Mes adversaires

```
Voici mes mains. Comment jouent les adversaires sur mes tables, et comment en profiter ?
```

## Simuler ma bankroll

```
Fais-moi le simulateur de bankroll avec mes chiffres : CEV [70], bankroll [50 €], limite [1 €].
```
