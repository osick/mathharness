import FiveOverN

-- Referee scratch (covered-classes, 20261121T095530Z): not part of the Lean project, not imported by it.

-- 1. The declaration has exactly the type the packet shows, with `Solvable` unfolded by hand.
example : ∀ (n : Nat), 2 ≤ n → n % 278460 ≠ 1 →
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) :=
  FiveOverN.not_mod_278460_1

-- 2. The definition is the one given with the problem (definitional unfolding).
example (n : Nat) : FiveOverN.Solvable n =
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) := rfl

-- 3. The modulus.
example : 278460 = 2 ^ 2 * 3 ^ 2 * 5 * 7 * 13 * 17 := by decide
example : Nat.lcm (Nat.lcm (Nat.lcm (Nat.lcm 60 7) 13) 17) 9 = 278460 := by decide

-- 4. Not vacuous: the hypotheses are satisfiable, e.g. n = 2 and n = 278462, and the excluded class is real.
example : (2 : Nat) ≤ 2 ∧ 2 % 278460 ≠ 1 := by decide
example : (2 : Nat) ≤ 278462 ∧ 278462 % 278460 ≠ 1 := by decide
example : (278461 : Nat) % 278460 = 1 := by decide

-- 5. Axioms.
#print axioms FiveOverN.not_mod_278460_1
#print axioms FiveOverN.not_mod_60_1
#print axioms FiveOverN.solvable_type_one
#print axioms FiveOverN.solvable_type_two
#print axioms FiveOverN.mod_1190_421
#print axioms FiveOverN.mod_1190_701
#check @FiveOverN.not_mod_278460_1
#print FiveOverN.Solvable
