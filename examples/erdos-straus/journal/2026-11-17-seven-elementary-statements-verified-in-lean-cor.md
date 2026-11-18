---
kind: note
title: "Seven elementary statements verified in Lean (core Lean, no Mathlib); mod-five-seven now says n >= 2"
at: "2026-11-17T21:11:58Z"
nodes:
  - solvable
  - even
  - three-mod-four
  - two-mod-three
  - five-mod-eight
  - multiples
  - reduction
  - mod-five-seven
  - one-mod-24
---

Lean project `lean/` (core Lean 4.33.1, no Mathlib; `lake build` takes a few seconds).

- `Solvable` is stated with cleared denominators over Nat: `2 ≤ n ∧ ∃ x y z > 0, 4xyz = n(yz + xz + xy)`,
  equivalent to `4/n = 1/x + 1/y + 1/z` for positive integers.
- even, three-mod-four, two-mod-three, five-mod-eight, multiples, reduction, mod-five-seven: proved with the
  explicit denominators of the proofs in words; `grind` checks each polynomial identity, `omega` the residues.
- Formalization found an imprecision in mod-five-seven: "Let n be an integer with n ≡ 1 (mod 24)" admitted
  negative n (n = −23 ≡ 2 mod 5 is not solvable by definition). The words now say n ≥ 2, which the proof
  already used. This voided the review of one-mod-24 (which uses it, only for primes p ≥ 73); re-reviewed, pass.
- Remark from a referee: the review packet does not show the Lean definition of `Solvable`; referees had to
  open `lean/ErdosStraus/Solvable.lean`.
