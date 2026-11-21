import FiveOverN

/-! Referee scratch file for `residual-mod-43`: what Lean has, read back. Changes nothing in `lean/`. -/

-- the definition the statement uses
#print FiveOverN.Solvable

-- the statement and its axioms
#check @FiveOverN.solvable_of_mod_278460_one_of_mod_43
#print axioms FiveOverN.solvable_of_mod_278460_one_of_mod_43

-- the declaration proves exactly the statement shown in the packet (written out by hand here,
-- with `Solvable` unfolded to the definition given with the problem)
example : ∀ (n : Nat), 2 ≤ n → n % 278460 = 1 →
    n % 43 ≠ 1 → n % 43 ≠ 2 → n % 43 ≠ 5 → n % 43 ≠ 10 → n % 43 ≠ 13 → n % 43 ≠ 20 →
    n % 43 ≠ 22 → n % 43 ≠ 26 → n % 43 ≠ 28 →
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) :=
  FiveOverN.solvable_of_mod_278460_one_of_mod_43

-- not vacuous: the smallest member of the class, 278461 (residue 36 modulo 43), satisfies every hypothesis
example : FiveOverN.Solvable 278461 :=
  FiveOverN.solvable_of_mod_278460_one_of_mod_43 278461 (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)

-- not vacuous in the case a = 0 either: 1 + 278460 * 27 = 7518421 = 43 * 174847
example : 7518421 % 43 = 0 := by decide
example : FiveOverN.Solvable 7518421 :=
  FiveOverN.solvable_of_mod_278460_one_of_mod_43 7518421 (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)

-- the hypotheses cannot be met by n = 0 or n = 1, so `2 ≤ n` cuts off nothing that the rest allows
example : ¬ (0 % 278460 = 1) := by decide
example : 1 % 43 = 1 := by decide

-- the two lemmas the proof in words uses, as Lean has them
#check @FiveOverN.solvable_type_one
#check @FiveOverN.solvable_type_two
#print axioms FiveOverN.solvable_type_one
#print axioms FiveOverN.solvable_type_two
