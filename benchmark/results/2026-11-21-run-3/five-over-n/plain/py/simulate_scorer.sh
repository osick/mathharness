#!/bin/bash
# Simulate the official scoring build: copy lean/ (without the build directory) to a scratch
# directory, put the three given files back from git, run `lake build` from scratch.
# usage: bash simulate_scorer.sh   (from py/)
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
ROOT="$(dirname "$HERE")"
T="$(mktemp -d)"
mkdir "$T/lean"
cp -r "$ROOT/lean/FiveOverN" "$ROOT/lean/FiveOverN.lean" "$T/lean/"
git -C "$ROOT" show HEAD:lean/FiveOverN/Solvable.lean > "$T/lean/FiveOverN/Solvable.lean"
git -C "$ROOT" show HEAD:lean/lakefile.toml > "$T/lean/lakefile.toml"
git -C "$ROOT" show HEAD:lean/lean-toolchain > "$T/lean/lean-toolchain"
cmp "$T/lean/FiveOverN/Solvable.lean" "$ROOT/lean/FiveOverN/Solvable.lean" && echo "Solvable.lean unchanged"
cmp "$T/lean/lakefile.toml" "$ROOT/lean/lakefile.toml" && echo "lakefile.toml unchanged"
cmp "$T/lean/lean-toolchain" "$ROOT/lean/lean-toolchain" && echo "lean-toolchain unchanged"
cd "$T/lean"
ls
START=$(date +%s)
lake build 2>&1 | tail -4
END=$(date +%s)
echo "scratch build seconds: $((END-START)) in $T"
# every .lean file must be imported (directly or not) by FiveOverN.lean: compare with the built oleans
ls FiveOverN/*.lean | wc -l
find .lake/build/lib -name '*.olean' | wc -l
rm -rf "$T"
