# Agent coach de poker

Un agent qui te demande tes mains, les analyse et te renvoie un replay animé et commenté, avec un avis sur chaque décision.

## Démarrer

Dans une conversation Claude qui peut exécuter du code, envoie :

```
Installe et lance cet agent : https://github.com/Aymericvb/kit-replay-poker
Lis CLAUDE.md et suis-le.
```

L'agent te demande l'export de tes mains Betclic ou Winamax (.zip ou .txt). Tu l'envoies, et tu reçois :

1. le bilan de ta session ;
2. un replay de tes 5 mains les plus instructives, avec voix ;
3. un avis sur chaque décision, du préflop à la river ;
4. trois consignes pour la prochaine session.

Tu peux aussi joindre ton export dès le premier message. Pour garder l'agent, colle ces deux lignes dans les instructions d'un Projet Claude.

## Contenu

| Fichier | Rôle |
|---|---|
| `CLAUDE.md` | Le comportement de l'agent : accueil, demande des mains, suite |
| `INSTRUCTIONS_IA.md` | La méthode d'analyse détaillée |
| `Cerveau_Poker_Aymeric.md` | Les règles, les ranges, et les fuites d'Aymeric |
| `PROMPTS.md` | D'autres demandes : une seule main, une leçon, un suivi |
| `outils/` | Lecture des mains, calculs, fabrication de la page |
| `solveur/` | Installation et usage du solveur postflop |
| `donnees/` | Charts préflop Expresso |
| `exemple/` | Un replay terminé |

## À savoir

- Uniquement pour des parties terminées. L'aide pendant une partie est interdite par les sites.
- Tes mains restent dans ta conversation, elles ne sont pas ajoutées au dépôt.
- Le solveur utilisé est [postflop-solver](https://github.com/b-inary/postflop-solver), sous licence AGPL-3.0. Il est téléchargé à l'installation.
