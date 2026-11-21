import FiveOverN

/-! Referee scratch file for `classes-mod-5`: the exact statements, the axioms, and non-vacuity. -/

open FiveOverN

-- The four theorems have exactly the required form (defeq check by `example ... := thm`).
example : ∀ (n : Nat), 2 ≤ n → n % 5 = 0 → Solvable n := mod_5_0
example : ∀ (n : Nat), 2 ≤ n → n % 5 = 2 → Solvable n := mod_5_2
example : ∀ (n : Nat), 2 ≤ n → n % 5 = 3 → Solvable n := mod_5_3
example : ∀ (n : Nat), 2 ≤ n → n % 5 = 4 → Solvable n := mod_5_4

-- The definition, unfolded, is the one given with the problem.
example (n : Nat) :
    Solvable n ↔ ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) :=
  Iff.rfl

-- The four together give the first sentence of the statement in words.
example (n : Nat) (hn : 2 ≤ n) (h : n % 5 ≠ 1) : Solvable n := by
  have h5 : n % 5 < 5 := Nat.mod_lt n (by decide)
  have : n % 5 = 0 ∨ n % 5 = 2 ∨ n % 5 = 3 ∨ n % 5 = 4 := by omega
  rcases this with h0 | h2 | h3 | h4
  · exact mod_5_0 n hn h0
  · exact mod_5_2 n hn h2
  · exact mod_5_3 n hn h3
  · exact mod_5_4 n hn h4

-- Not vacuous: the hypotheses are satisfiable in each class (smallest members).
example : (2 ≤ 5 ∧ 5 % 5 = 0) ∧ (2 ≤ 2 ∧ 2 % 5 = 2) ∧ (2 ≤ 3 ∧ 3 % 5 = 3) ∧ (2 ≤ 4 ∧ 4 % 5 = 4) := by decide

-- Solvable is not trivially true: it fails at 0 (so the theorems are not proved by a degenerate definition).
example : ¬ Solvable 0 := by
  rintro ⟨x, y, z, hx, hy, hz, h⟩
  have h1 : 0 < 5 * x * y * z := Nat.mul_pos (Nat.mul_pos (Nat.mul_pos (by decide) hx) hy) hz
  omega

#print axioms FiveOverN.mod_5_0
#print axioms FiveOverN.mod_5_2
#print axioms FiveOverN.mod_5_3
#print axioms FiveOverN.mod_5_4
#print axioms FiveOverN.solvable_of_divisor_pair
