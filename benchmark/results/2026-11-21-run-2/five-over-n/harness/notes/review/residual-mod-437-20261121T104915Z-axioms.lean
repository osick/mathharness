import FiveOverN

/-!
Referee scratch for `residual-mod-437`. Run from a clean copy of `lean/` (after `lake build`) with
`lake env lean <this file>`.
-/

-- what Lean has under the name
#check @FiveOverN.solvable_of_mod_278460_one_of_mod_437
#print axioms FiveOverN.solvable_of_mod_278460_one_of_mod_437

-- the definition, unfolded
example (n : Nat) :
    FiveOverN.Solvable n ↔
      ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) :=
  Iff.rfl

-- my own wording of the statement (the ten numbers as a list, the conclusion without the name `Solvable`)
-- follows from the theorem
theorem referee_reading (n : Nat) (hn : 2 ≤ n) (h : n % 278460 = 1)
    (hr : n % 437 ∉ [1, 29, 96, 116, 144, 162, 211, 254, 277, 305]) :
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) := by
  apply FiveOverN.solvable_of_mod_278460_one_of_mod_437 n hn h <;>
    (intro h'; apply hr; rw [h']; decide)

#print axioms referee_reading

-- the hypotheses are not contradictory: the smallest n they allow
example : 2 ≤ 278461 ∧ 278461 % 278460 = 1 ∧ 278461 % 437 = 92 := by decide

-- one n in each kind of case, hypotheses checked by `decide`:
-- (a) a = n % 23 not in {1,4,6}; (b) 19 ∣ n; (c) a row of Table 1; (d) a row of Table 2
example : 278461 % 23 = 0 := by decide

-- the dependency, as it is used
#check @FiveOverN.solvable_of_mod_278460_one_of_mod_23
#print axioms FiveOverN.solvable_of_mod_278460_one_of_mod_23
#print axioms FiveOverN.solvable_type_one
#print axioms FiveOverN.solvable_type_two
