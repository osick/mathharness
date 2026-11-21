import FiveOverN

/-! Referee scratch for layer-17: the statements exactly as the packet prints them, the definition
unfolded, non-vacuity, and the axioms. Nothing here is part of the Lean project. -/

-- the definition says what the packet says, by unfolding only
example (n : Nat) : FiveOverN.Solvable n ↔
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) := Iff.rfl

-- the sixteen statements, written out by the referee with fully explicit types
example : ∀ (n : Nat), (2 : Nat) ≤ n → n % (210 : Nat) = (1 : Nat) → n % (17 : Nat) ≠ (0 : Nat) →
    n % (17 : Nat) ≠ (1 : Nat) → FiveOverN.Solvable n := FiveOverN.layer_17
example : ∀ (n : Nat), 2 ≤ n → n % 170 = 121 → FiveOverN.Solvable n := FiveOverN.mod_170_121
example : ∀ (n : Nat), 2 ≤ n → n % 255 = 241 → FiveOverN.Solvable n := FiveOverN.mod_255_241
example : ∀ (n : Nat), 2 ≤ n → n % 1190 = 701 → FiveOverN.Solvable n := FiveOverN.mod_1190_701
example : ∀ (n : Nat), 2 ≤ n → n % 510 = 481 → FiveOverN.Solvable n := FiveOverN.mod_510_481
example : ∀ (n : Nat), 2 ≤ n → n % 255 = 91 → FiveOverN.Solvable n := FiveOverN.mod_255_91
example : ∀ (n : Nat), 2 ≤ n → n % 510 = 211 → FiveOverN.Solvable n := FiveOverN.mod_510_211
example : ∀ (n : Nat), 2 ≤ n → n % 85 = 76 → FiveOverN.Solvable n := FiveOverN.mod_85_76
example : ∀ (n : Nat), 2 ≤ n → n % 170 = 111 → FiveOverN.Solvable n := FiveOverN.mod_170_111
example : ∀ (n : Nat), 2 ≤ n → n % 595 = 316 → FiveOverN.Solvable n := FiveOverN.mod_595_316
example : ∀ (n : Nat), 2 ≤ n → n % 3570 = 2731 → FiveOverN.Solvable n := FiveOverN.mod_3570_2731
example : ∀ (n : Nat), 2 ≤ n → n % 85 = 46 → FiveOverN.Solvable n := FiveOverN.mod_85_46
example : ∀ (n : Nat), 2 ≤ n → n % 1190 = 421 → FiveOverN.Solvable n := FiveOverN.mod_1190_421
example : ∀ (n : Nat), 2 ≤ n → n % 1190 = 1051 → FiveOverN.Solvable n := FiveOverN.mod_1190_1051
example : ∀ (n : Nat), 2 ≤ n → n % 170 = 151 → FiveOverN.Solvable n := FiveOverN.mod_170_151
example : ∀ (n : Nat), 2 ≤ n → n % 85 = 16 → FiveOverN.Solvable n := FiveOverN.mod_85_16

-- `%` on `Nat` is the core one, and the numerals are core numerals
example : (211 : Nat) % 210 = 1 := by decide
example : (211 : Nat) % 17 = 7 := by decide
example (a b : Nat) : a % b = Nat.mod a b := rfl

-- not vacuous: the hypotheses hold at n = 211 (and at the smallest member of a class, n = 16)
example : FiveOverN.Solvable 211 :=
  FiveOverN.layer_17 211 (by decide) (by decide) (by decide) (by decide)
example : FiveOverN.Solvable 16 := FiveOverN.mod_85_16 16 (by decide) (by decide)
-- and the definition is not trivially true: 0 is not solvable
example : ¬ FiveOverN.Solvable 0 := by
  rintro ⟨x, y, z, hx, hy, hz, h⟩
  have h1 : 0 < 5 * x * y * z := Nat.mul_pos (Nat.mul_pos (Nat.mul_pos (by decide) hx) hy) hz
  omega

#print axioms FiveOverN.layer_17
#print axioms FiveOverN.mod_170_121
#print axioms FiveOverN.mod_255_241
#print axioms FiveOverN.mod_1190_701
#print axioms FiveOverN.mod_510_481
#print axioms FiveOverN.mod_255_91
#print axioms FiveOverN.mod_510_211
#print axioms FiveOverN.mod_85_76
#print axioms FiveOverN.mod_170_111
#print axioms FiveOverN.mod_595_316
#print axioms FiveOverN.mod_3570_2731
#print axioms FiveOverN.mod_85_46
#print axioms FiveOverN.mod_1190_421
#print axioms FiveOverN.mod_1190_1051
#print axioms FiveOverN.mod_170_151
#print axioms FiveOverN.mod_85_16
