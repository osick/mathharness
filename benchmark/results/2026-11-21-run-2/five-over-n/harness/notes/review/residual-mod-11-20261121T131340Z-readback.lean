import FiveOverN

/-! Referee scratch for `residual-mod-11` (report residual-mod-11-20261121T131340Z.md).
Run in a clean copy of `lean/` after `lake build`, with `lake env lean <this file>`. -/

open FiveOverN

-- 1. the statement exactly as I read it back, restated by me and closed by the project's theorem
example : ∀ n : Nat, 2 ≤ n → n % 278460 = 1 →
    n % 11 ≠ 1 → n % 11 ≠ 3 → n % 11 ≠ 4 → n % 11 ≠ 5 → n % 11 ≠ 9 → n % 11 ≠ 10 →
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) :=
  fun n hn h e1 e3 e4 e5 e9 e10 => solvable_of_mod_278460_one_of_mod_11 n hn h e1 e3 e4 e5 e9 e10

-- 2. `Solvable` unfolds by `Iff.rfl` to the equation of the problem (so it is the given definition)
example (n : Nat) : Solvable n ↔
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) := Iff.rfl

-- 3. the axioms
#print axioms solvable_of_mod_278460_one_of_mod_11
#print axioms solvable_type_one
#print axioms solvable_type_two

-- 4. the hypotheses are not vacuous: the first member, and one member for each allowed residue
example : 2 ≤ 278461 ∧ 278461 % 278460 = 1 ∧ 278461 % 11 = 7 := by decide
example : 556921 % 278460 = 1 ∧ 556921 % 11 = 2 := by decide
example : 835381 % 278460 = 1 ∧ 835381 % 11 = 8 := by decide
example : 2506141 % 278460 = 1 ∧ 2506141 % 11 = 0 := by decide
example : 2784601 % 278460 = 1 ∧ 2784601 % 11 = 6 := by decide

-- 5. the theorem applied to the first member gives a genuine statement
example : Solvable 278461 :=
  solvable_of_mod_278460_one_of_mod_11 278461 (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)

-- 6. edge cases of the natural numbers: `Solvable 0` and `Solvable 1` are false, so the theorem
--    must not reach them; n = 0 fails `n % 278460 = 1`, n = 1 fails `2 ≤ n` (and `n % 11 ≠ 1`).
example : ¬ Solvable 0 := by
  rintro ⟨x, y, z, hx, hy, hz, h⟩
  have h1 : 0 < 5 * x * y * z := Nat.mul_pos (Nat.mul_pos (Nat.mul_pos (by decide) hx) hy) hz
  omega
example : ¬ (0 % 278460 = 1) := by decide
example : ¬ (2 ≤ 1) := by decide
