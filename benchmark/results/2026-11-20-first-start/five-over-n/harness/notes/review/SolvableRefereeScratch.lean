import FiveOverN.Solvable

/-! Referee scratch for `solvable`: how Lean reads the definition, and its edge cases. -/

open FiveOverN

set_option pp.parens true in
#print FiveOverN.Solvable

#print axioms FiveOverN.Solvable

-- not vacuously false: small witnesses
example : Solvable 2 := ⟨1, 1, 2, by decide⟩
example : Solvable 3 := ⟨1, 2, 6, by decide⟩
example : Solvable 5 := ⟨3, 3, 3, by decide⟩

-- not vacuously true: 0 is not solvable (5xyz > 0 = 0 * ...)
example : ¬ Solvable 0 := by
  intro ⟨x, y, z, hx, hy, hz, h⟩
  rw [Nat.zero_mul] at h
  have h1 : 0 < 5 * x * y * z :=
    Nat.mul_pos (Nat.mul_pos (Nat.mul_pos (by decide) hx) hy) hz
  omega

-- the statement really is the fully left-nested product against n times the sum
example (n : Nat) :
    Solvable n ↔ ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧
      (((5 * x) * y) * z) = n * (((y * z) + (x * z)) + (x * y)) := Iff.rfl
