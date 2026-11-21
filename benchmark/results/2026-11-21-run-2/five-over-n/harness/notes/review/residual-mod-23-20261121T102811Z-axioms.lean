import FiveOverN

/-! Referee scratch for residual-mod-23. Run from `lean/` with
`lake env lean ../notes/review/residual-mod-23-20261121T102811Z-axioms.lean`. -/

-- the declaration proves exactly the statement the packet shows (typed here by hand)
example : ∀ (n : Nat),
    2 ≤ n → n % 278460 = 1 → n % 23 ≠ 1 → n % 23 ≠ 4 → n % 23 ≠ 6 → FiveOverN.Solvable n :=
  FiveOverN.solvable_of_mod_278460_one_of_mod_23

-- `Solvable` unfolds to the equation of the problem, by `rfl`
example (n : Nat) : FiveOverN.Solvable n =
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) := rfl

-- the literals are the ordinary natural numbers and `%` is `Nat.mod`
example : (278460 : Nat) = 2 * 2 * 3 * 3 * 5 * 7 * 13 * 17 := by decide
example : (278461 : Nat) % 278460 = 1 ∧ (278461 : Nat) % 23 = 0 := by decide

-- not vacuous: the hypotheses hold for n = 278461 = 23 * 12107, and for one n in each of the
-- twenty residues modulo 23 that the statement covers
example : ∃ n : Nat, 2 ≤ n ∧ n % 278460 = 1 ∧ n % 23 ≠ 1 ∧ n % 23 ≠ 4 ∧ n % 23 ≠ 6 :=
  ⟨278461, by decide⟩
example : (6126121 % 278460 = 1 ∧ 6126121 % 23 = 2) ∧ (5847661 % 278460 = 1 ∧ 5847661 % 23 = 3)
    ∧ (5290741 % 278460 = 1 ∧ 5290741 % 23 = 5) ∧ (4733821 % 278460 = 1 ∧ 4733821 % 23 = 7)
    ∧ (2227681 % 278460 = 1 ∧ 2227681 % 23 = 16) ∧ (556921 % 278460 = 1 ∧ 556921 % 23 = 22) := by
  decide

-- the conclusion is not trivially true of every natural number: 1 is not solvable
example : ¬ FiveOverN.Solvable 1 := by
  rintro ⟨x, y, z, hx, hy, hz, h⟩
  -- 5xyz = yz + xz + xy with x, y, z ≥ 1: each of yz, xz, xy is at most xyz
  have h1 : y * z ≤ x * y * z := by
    calc y * z = 1 * (y * z) := by omega
      _ ≤ x * (y * z) := Nat.mul_le_mul_right _ hx
      _ = x * y * z := by rw [Nat.mul_assoc]
  have h2 : x * z ≤ x * y * z := by
    calc x * z = x * 1 * z := by rw [Nat.mul_one]
      _ ≤ x * y * z := Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ hy)
  have h3 : x * y ≤ x * y * z := by
    calc x * y = x * y * 1 := by rw [Nat.mul_one]
      _ ≤ x * y * z := Nat.mul_le_mul_left _ hz
  have h4 : 0 < x * y * z := Nat.mul_pos (Nat.mul_pos hx hy) hz
  have h5 : 5 * x * y * z = 5 * (x * y * z) := by simp [Nat.mul_assoc]
  omega

#print axioms FiveOverN.solvable_of_mod_278460_one_of_mod_23
#print axioms FiveOverN.solvable_type_one
#print axioms FiveOverN.solvable_type_two
#print axioms FiveOverN.mod_23_0
#print axioms FiveOverN.mod_690_361
