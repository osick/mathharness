import FiveOverN

/-!
Referee scratch for `small-prime-multiples` (20261121T140204Z). Not part of the Lean project:
it is run with `lake env lean` from `lean/` and nothing imports it.

1. The five theorems have exactly the form asked for by the problem (checked by ascription:
   the statements below are written out by me, not copied from the theorem's file).
2. Their axioms.
3. What `Solvable` says at the edge: `Solvable 0` and `Solvable 1` are false, so the
   hypothesis `2 ≤ n` is doing work only for `n = 0` (a multiple of every prime); the
   theorems are not vacuous (each has a witness `n`).
-/

open FiveOverN

-- 1. the exact form `theorem mod_M_r (n : Nat) (hn : 2 ≤ n) (h : n % M = r) : Solvable n`
example : ∀ (n : Nat), 2 ≤ n → n % 2 = 0 → Solvable n := mod_2_0
example : ∀ (n : Nat), 2 ≤ n → n % 3 = 0 → Solvable n := mod_3_0
example : ∀ (n : Nat), 2 ≤ n → n % 7 = 0 → Solvable n := mod_7_0
example : ∀ (n : Nat), 2 ≤ n → n % 13 = 0 → Solvable n := mod_13_0
example : ∀ (n : Nat), 2 ≤ n → n % 17 = 0 → Solvable n := mod_17_0

-- the definition, unfolded by `Iff.rfl`: it is literally the displayed formula
example (n : Nat) :
    Solvable n ↔
      ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) :=
  Iff.rfl

-- 2. axioms
#print axioms FiveOverN.mod_2_0
#print axioms FiveOverN.mod_3_0
#print axioms FiveOverN.mod_7_0
#print axioms FiveOverN.mod_13_0
#print axioms FiveOverN.mod_17_0

-- 3. edge cases of the definition
-- `Solvable 0` is false: the right side is 0, the left side is positive.
example : ¬ Solvable 0 := by
  rintro ⟨x, y, z, hx, hy, hz, h⟩
  have h1 : 0 < x * y := Nat.mul_pos hx hy
  have h2 : 0 < x * y * z := Nat.mul_pos h1 hz
  have h3 : 5 * x * y * z = 5 * (x * y * z) := by
    rw [Nat.mul_assoc, Nat.mul_assoc, ← Nat.mul_assoc x y z]
  omega

-- so the hypothesis `2 ≤ n` cannot be dropped: `0 % p = 0` for every `p`.
example : ¬ (∀ n : Nat, n % 2 = 0 → Solvable n) := by
  intro h
  have h0 : Solvable 0 := h 0 (by decide)
  obtain ⟨x, y, z, hx, hy, hz, e⟩ := h0
  have h1 : 0 < x * y := Nat.mul_pos hx hy
  have h2 : 0 < x * y * z := Nat.mul_pos h1 hz
  have h3 : 5 * x * y * z = 5 * (x * y * z) := by
    rw [Nat.mul_assoc, Nat.mul_assoc, ← Nat.mul_assoc x y z]
  omega

-- not vacuous: the hypotheses are satisfiable, and the conclusion is the concrete equation
example : Solvable 2 := mod_2_0 2 (by decide) (by decide)
example : Solvable 3 := mod_3_0 3 (by decide) (by decide)
example : Solvable 7 := mod_7_0 7 (by decide) (by decide)
example : Solvable 13 := mod_13_0 13 (by decide) (by decide)
example : Solvable 17 := mod_17_0 17 (by decide) (by decide)

-- the witnesses of the table, checked by the kernel on the definition directly
example : Solvable 2 := ⟨1, 1, 2, by decide, by decide, by decide, by decide⟩
example : Solvable 3 := ⟨1, 2, 6, by decide, by decide, by decide, by decide⟩
example : Solvable 7 := ⟨2, 7, 14, by decide, by decide, by decide, by decide⟩
example : Solvable 13 := ⟨3, 39, 39, by decide, by decide, by decide, by decide⟩
example : Solvable 17 := ⟨4, 34, 68, by decide, by decide, by decide, by decide⟩
