import FiveOverN
open FiveOverN
#check @cover_420
#print axioms cover_420
#print axioms cover_420_aux
#print axioms familyA
#print axioms familyB
#print axioms familyC
#print axioms Solvable.mul_left
#print axioms mod_5_0
-- the statement, typed out by the referee, is what the theorem proves
example : ∀ (n : Nat), 2 ≤ n → n % 420 ≠ 1 → Solvable n := cover_420
#print Solvable
-- the definition of Solvable is the one given with the problem
example (n : Nat) : Solvable n ↔
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) := Iff.rfl
-- non-vacuity: the hypotheses are satisfiable
example : Solvable 2 := cover_420 2 (by decide) (by decide)
example : Solvable 419 := cover_420 419 (by decide) (by decide)
example : Solvable 422 := cover_420 422 (by decide) (by decide)
-- the statement cannot be had for free: Solvable is not trivially true
example : ¬ Solvable 0 := by
  rintro ⟨x, y, z, hx, hy, hz, h⟩
  have : 0 < 5 * x * y * z := Nat.mul_pos (Nat.mul_pos (Nat.mul_pos (by decide) hx) hy) hz
  omega
