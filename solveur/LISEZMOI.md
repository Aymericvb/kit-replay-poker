# Solveur

- `installer.sh` télécharge et compile postflop-solver.
- `solveur.py` résout une main rue par rue.
- `banque.rs` et `banque.py` fabriquent `donnees/lecons_cote.json`, les situations de la leçon « Face à une mise ». `banque.rs` résout un flop pour plusieurs lignes, `banque.py` choisit les mains et calcule les outs, la range et les variantes. À relancer seulement pour ajouter des flops : copier `banque.rs` dans `moteur/examples/`, compiler, puis lancer `banque.py` sur le dossier des solutions.
