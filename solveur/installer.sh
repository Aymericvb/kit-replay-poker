#!/bin/sh
# Installe le solveur postflop-solver (b-inary, licence AGPL-3.0) à côté de ce fichier. Demande Rust et l'accès à GitHub et crates.io.
set -e
cd "$(dirname "$0")"
command -v cargo >/dev/null || { echo "Rust absent : installer cargo, ou se passer du solveur (voir INSTRUCTIONS_IA.md)"; exit 1; }
[ -d moteur ] || { git clone -q https://github.com/b-inary/postflop-solver.git moteur; git -C moteur checkout -q 9d1509fe5077d019825f833eed04b16d342dfda1; }
sed -i 's/node = &\*(\*node)\.children\[/node = \&*(\&(*node).children)[/' moteur/src/action_tree.rs
cp ligne.rs spots.rs moteur/examples/
cd moteur && cargo build --release --no-default-features --features rayon --example ligne --example spots && echo "Solveur prêt"
