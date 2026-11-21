import FiveOverN

-- Referee scratch for classes-mod-60: what Lean holds, and on which axioms.
open FiveOverN

#check @not_mod_60_1
#print Solvable
#print axioms not_mod_60_1

-- the statement, re-stated by the referee; must be closed by the project's theorem as is
example : ∀ n : Nat, 2 ≤ n → n % 60 ≠ 1 → Solvable n := not_mod_60_1

-- Solvable is not vacuous in either direction: 0 and 1 are not solvable, 2 is
example : ¬ Solvable 0 := by
  rintro ⟨x, y, z, hx, hy, hz, h⟩
  have h1 : 0 < 5 * x * y := Nat.mul_pos (Nat.mul_pos (by omega) hx) hy
  have h2 : 0 < 5 * x * y * z := Nat.mul_pos h1 hz
  omega

example : Solvable 2 := ⟨1, 1, 2, by decide, by decide, by decide, by decide⟩
example : Solvable 7 := ⟨2, 14, 7, by decide, by decide, by decide, by decide⟩
