import FiveOverN

open FiveOverN

-- the statement, typed out by the referee; `exact` must close it with the project's theorem
example : ∀ n : Nat, 2 ≤ n → n % 6404580 ≠ 1 → n % 6404580 ≠ 5012281 → n % 6404580 ≠ 5569201 →
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) :=
  FiveOverN.cover_6404580

#check @FiveOverN.cover_6404580
#print FiveOverN.Solvable
#print axioms FiveOverN.cover_6404580
#print axioms FiveOverN.mod_23_0
#print axioms FiveOverN.cover_278460_one

-- the three excluded residues are really not provable this way: sanity that the hypotheses are satisfiable
example : (2 : Nat) % 6404580 ≠ 1 ∧ (2 : Nat) % 6404580 ≠ 5012281 ∧ (2 : Nat) % 6404580 ≠ 5569201 := by decide
