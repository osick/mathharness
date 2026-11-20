import FiveOverN

open FiveOverN

-- the statement as the packet shows it, restated by the referee and proved by the declaration
example : ∀ (n : Nat), 2 ≤ n → n % 278460 ≠ 1 → Solvable n := cover_278460_one

-- the definition, unfolded
example (n : Nat) : Solvable n ↔
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) := Iff.rfl

-- the two result theorems in the form the problem asks for
example : ∀ (n : Nat), 2 ≤ n → n % 1190 = 421 → Solvable n := mod_1190_421
example : ∀ (n : Nat), 2 ≤ n → n % 1190 = 701 → Solvable n := mod_1190_701

-- the dependency as it is used
#check @cover_278460_three
#check @familyC

#print axioms cover_278460_one
#print axioms mod_1190_421
#print axioms mod_1190_701
#print axioms cover_278460_three
#print axioms familyC
