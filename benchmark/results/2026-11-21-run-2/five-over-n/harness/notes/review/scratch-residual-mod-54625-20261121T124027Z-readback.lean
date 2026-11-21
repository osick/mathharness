import FiveOverN

/-!
Referee scratch for `residual-mod-54625` (review 20261121T124027Z).  Not part of the Lean project: it is
compiled with `lake env lean` from `lean/` and writes nothing.

1. The statement in words, typed by the referee from the blueprint text (the 35 numbers copied from the
   displayed list, the equation written out instead of `Solvable`), follows from the Lean theorem.
2. The Lean theorem's own statement and its axioms are printed.
3. The hypotheses are not contradictory: `n = 278461` meets all of them.
-/

/-- The 35 excluded residues, as the statement in words lists them. -/
def refereeList : List Nat :=
  [1, 1151, 2396, 2876, 6651, 8951, 10926, 11021, 12076, 13801, 17576, 19876,
   21851, 23001, 24151, 24726, 27256, 28501, 28521, 30021, 31626, 32776, 33926, 35076,
   35651, 37146, 42551, 43701, 44851, 46001, 46576, 50256, 50351, 52651, 53476]

example : refereeList.length = 35 := by decide

theorem referee_restatement (n : Nat) (hn : 2 ≤ n) (h : n % 278460 = 1)
    (hex : ∀ R, R ∈ refereeList → n % 54625 ≠ R) :
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) :=
  FiveOverN.solvable_of_mod_278460_one_of_mod_54625 n hn h
    (hex 1 (by decide)) (hex 1151 (by decide)) (hex 2396 (by decide)) (hex 2876 (by decide))
    (hex 6651 (by decide)) (hex 8951 (by decide)) (hex 10926 (by decide)) (hex 11021 (by decide))
    (hex 12076 (by decide)) (hex 13801 (by decide)) (hex 17576 (by decide)) (hex 19876 (by decide))
    (hex 21851 (by decide)) (hex 23001 (by decide)) (hex 24151 (by decide)) (hex 24726 (by decide))
    (hex 27256 (by decide)) (hex 28501 (by decide)) (hex 28521 (by decide)) (hex 30021 (by decide))
    (hex 31626 (by decide)) (hex 32776 (by decide)) (hex 33926 (by decide)) (hex 35076 (by decide))
    (hex 35651 (by decide)) (hex 37146 (by decide)) (hex 42551 (by decide)) (hex 43701 (by decide))
    (hex 44851 (by decide)) (hex 46001 (by decide)) (hex 46576 (by decide)) (hex 50256 (by decide))
    (hex 50351 (by decide)) (hex 52651 (by decide)) (hex 53476 (by decide))

/-- Not vacuous: 278461 satisfies every hypothesis of the restatement. -/
example : 2 ≤ 278461 ∧ 278461 % 278460 = 1 ∧ ∀ R, R ∈ refereeList → 278461 % 54625 ≠ R := by
  decide

#check @FiveOverN.solvable_of_mod_278460_one_of_mod_54625
#print axioms FiveOverN.solvable_of_mod_278460_one_of_mod_54625
#print axioms referee_restatement
#print FiveOverN.Solvable
#print axioms FiveOverN.solvable_type_one
#print axioms FiveOverN.solvable_of_mod_278460_one_of_mod_437
#check @FiveOverN.solvable_of_mod_278460_one_of_mod_437
