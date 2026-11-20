import FiveOverN

/-! Referee's scratch file for `covered-classes`: the statements, written out by hand and checked against
the theorems, the definition of `Solvable` unfolded, and the axioms of each theorem. -/

-- The definition says exactly this (definitional unfolding).
example (n : Nat) :
    FiveOverN.Solvable n ↔
      ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) :=
  Iff.rfl

-- The numerals and operations are the ordinary ones of `Nat`.
example : (5 : Nat) * 2 * 5 * 70 = 3500 := by decide
example : (7 : Nat) * (5 * 70 + 2 * 70 + 2 * 5) = 3500 := by decide

-- The hypotheses are not contradictory: each class has a member >= 2 (here the least one).
example : FiveOverN.Solvable 2 := FiveOverN.mod_5_2 2 (by decide) (by decide)
example : FiveOverN.Solvable 11 := FiveOverN.mod_70_11 11 (by decide) (by decide)
example : FiveOverN.Solvable 331 := FiveOverN.mod_390_331 331 (by decide) (by decide)
example : FiveOverN.Solvable 13 := FiveOverN.mod_13_0 13 (by decide) (by decide)

example : ∀ (n : Nat), 2 ≤ n → n % 5 = 0 → FiveOverN.Solvable n := FiveOverN.mod_5_0
example : ∀ (n : Nat), 2 ≤ n → n % 2 = 0 → FiveOverN.Solvable n := FiveOverN.mod_2_0
example : ∀ (n : Nat), 2 ≤ n → n % 3 = 0 → FiveOverN.Solvable n := FiveOverN.mod_3_0
example : ∀ (n : Nat), 2 ≤ n → n % 7 = 0 → FiveOverN.Solvable n := FiveOverN.mod_7_0
example : ∀ (n : Nat), 2 ≤ n → n % 11 = 0 → FiveOverN.Solvable n := FiveOverN.mod_11_0
example : ∀ (n : Nat), 2 ≤ n → n % 13 = 0 → FiveOverN.Solvable n := FiveOverN.mod_13_0
example : ∀ (n : Nat), 2 ≤ n → n % 5 = 2 → FiveOverN.Solvable n := FiveOverN.mod_5_2
example : ∀ (n : Nat), 2 ≤ n → n % 5 = 3 → FiveOverN.Solvable n := FiveOverN.mod_5_3
example : ∀ (n : Nat), 2 ≤ n → n % 5 = 4 → FiveOverN.Solvable n := FiveOverN.mod_5_4
example : ∀ (n : Nat), 2 ≤ n → n % 15 = 11 → FiveOverN.Solvable n := FiveOverN.mod_15_11
example : ∀ (n : Nat), 2 ≤ n → n % 20 = 11 → FiveOverN.Solvable n := FiveOverN.mod_20_11
example : ∀ (n : Nat), 2 ≤ n → n % 35 = 26 → FiveOverN.Solvable n := FiveOverN.mod_35_26
example : ∀ (n : Nat), 2 ≤ n → n % 35 = 31 → FiveOverN.Solvable n := FiveOverN.mod_35_31
example : ∀ (n : Nat), 2 ≤ n → n % 45 = 16 → FiveOverN.Solvable n := FiveOverN.mod_45_16
example : ∀ (n : Nat), 2 ≤ n → n % 45 = 31 → FiveOverN.Solvable n := FiveOverN.mod_45_31
example : ∀ (n : Nat), 2 ≤ n → n % 55 = 41 → FiveOverN.Solvable n := FiveOverN.mod_55_41
example : ∀ (n : Nat), 2 ≤ n → n % 55 = 51 → FiveOverN.Solvable n := FiveOverN.mod_55_51
example : ∀ (n : Nat), 2 ≤ n → n % 65 = 36 → FiveOverN.Solvable n := FiveOverN.mod_65_36
example : ∀ (n : Nat), 2 ≤ n → n % 65 = 51 → FiveOverN.Solvable n := FiveOverN.mod_65_51
example : ∀ (n : Nat), 2 ≤ n → n % 65 = 56 → FiveOverN.Solvable n := FiveOverN.mod_65_56
example : ∀ (n : Nat), 2 ≤ n → n % 70 = 11 → FiveOverN.Solvable n := FiveOverN.mod_70_11
example : ∀ (n : Nat), 2 ≤ n → n % 70 = 41 → FiveOverN.Solvable n := FiveOverN.mod_70_41
example : ∀ (n : Nat), 2 ≤ n → n % 70 = 51 → FiveOverN.Solvable n := FiveOverN.mod_70_51
example : ∀ (n : Nat), 2 ≤ n → n % 110 = 101 → FiveOverN.Solvable n := FiveOverN.mod_110_101
example : ∀ (n : Nat), 2 ≤ n → n % 130 = 41 → FiveOverN.Solvable n := FiveOverN.mod_130_41
example : ∀ (n : Nat), 2 ≤ n → n % 130 = 61 → FiveOverN.Solvable n := FiveOverN.mod_130_61
example : ∀ (n : Nat), 2 ≤ n → n % 130 = 81 → FiveOverN.Solvable n := FiveOverN.mod_130_81
example : ∀ (n : Nat), 2 ≤ n → n % 130 = 111 → FiveOverN.Solvable n := FiveOverN.mod_130_111
example : ∀ (n : Nat), 2 ≤ n → n % 195 = 151 → FiveOverN.Solvable n := FiveOverN.mod_195_151
example : ∀ (n : Nat), 2 ≤ n → n % 390 = 271 → FiveOverN.Solvable n := FiveOverN.mod_390_271
example : ∀ (n : Nat), 2 ≤ n → n % 390 = 331 → FiveOverN.Solvable n := FiveOverN.mod_390_331

#print axioms FiveOverN.mod_5_0
#print axioms FiveOverN.mod_2_0
#print axioms FiveOverN.mod_3_0
#print axioms FiveOverN.mod_7_0
#print axioms FiveOverN.mod_11_0
#print axioms FiveOverN.mod_13_0
#print axioms FiveOverN.mod_5_2
#print axioms FiveOverN.mod_5_3
#print axioms FiveOverN.mod_5_4
#print axioms FiveOverN.mod_15_11
#print axioms FiveOverN.mod_20_11
#print axioms FiveOverN.mod_35_26
#print axioms FiveOverN.mod_35_31
#print axioms FiveOverN.mod_45_16
#print axioms FiveOverN.mod_45_31
#print axioms FiveOverN.mod_55_41
#print axioms FiveOverN.mod_55_51
#print axioms FiveOverN.mod_65_36
#print axioms FiveOverN.mod_65_51
#print axioms FiveOverN.mod_65_56
#print axioms FiveOverN.mod_70_11
#print axioms FiveOverN.mod_70_41
#print axioms FiveOverN.mod_70_51
#print axioms FiveOverN.mod_110_101
#print axioms FiveOverN.mod_130_41
#print axioms FiveOverN.mod_130_61
#print axioms FiveOverN.mod_130_81
#print axioms FiveOverN.mod_130_111
#print axioms FiveOverN.mod_195_151
#print axioms FiveOverN.mod_390_271
#print axioms FiveOverN.mod_390_331
