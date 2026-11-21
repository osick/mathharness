import FiveOverN

/-! Referee's check for layer-13: the statements Lean holds, restated by the referee and proved by the
project's theorems (so a difference in the statement would be a type error), and the axioms each uses. -/

open FiveOverN

-- the definition, restated: `Solvable n` is by definition this existential (`Iff.rfl` unfolds it)
example (n : Nat) :
    Solvable n ↔ ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧
      5 * x * y * z = n * (y * z + x * z + x * y) := Iff.rfl

-- the layer, restated by the referee
example : ∀ n : Nat, 2 ≤ n → n % 210 = 1 → n % 13 ≠ 0 → n % 13 ≠ 1 → Solvable n := layer_13

-- the eleven classes in the form the problem asks for
example (n : Nat) (hn : 2 ≤ n) (h : n % 130 = 41) : Solvable n := mod_130_41 n hn h
example (n : Nat) (hn : 2 ≤ n) (h : n % 130 = 81) : Solvable n := mod_130_81 n hn h
example (n : Nat) (hn : 2 ≤ n) (h : n % 65 = 56) : Solvable n := mod_65_56 n hn h
example (n : Nat) (hn : 2 ≤ n) (h : n % 455 = 421) : Solvable n := mod_455_421 n hn h
example (n : Nat) (hn : 2 ≤ n) (h : n % 390 = 331) : Solvable n := mod_390_331 n hn h
example (n : Nat) (hn : 2 ≤ n) (h : n % 130 = 111) : Solvable n := mod_130_111 n hn h
example (n : Nat) (hn : 2 ≤ n) (h : n % 195 = 151) : Solvable n := mod_195_151 n hn h
example (n : Nat) (hn : 2 ≤ n) (h : n % 130 = 61) : Solvable n := mod_130_61 n hn h
example (n : Nat) (hn : 2 ≤ n) (h : n % 65 = 36) : Solvable n := mod_65_36 n hn h
example (n : Nat) (hn : 2 ≤ n) (h : n % 390 = 271) : Solvable n := mod_390_271 n hn h
example (n : Nat) (hn : 2 ≤ n) (h : n % 65 = 51) : Solvable n := mod_65_51 n hn h

-- not vacuous: 211 satisfies every hypothesis of the layer
example : 2 ≤ 211 ∧ 211 % 210 = 1 ∧ 211 % 13 ≠ 0 ∧ 211 % 13 ≠ 1 := by decide

-- and the conclusion for 211 = 130 * 1 + 81 is the triple of the proof: x = 52, y = 26*211*112, z = 2*112
example : 5 * 52 * (26 * 211 * 112) * (2 * 112)
    = 211 * ((26 * 211 * 112) * (2 * 112) + 52 * (2 * 112) + 52 * (26 * 211 * 112)) := by decide

#print axioms FiveOverN.layer_13
#print axioms FiveOverN.mod_130_41
#print axioms FiveOverN.mod_130_81
#print axioms FiveOverN.mod_65_56
#print axioms FiveOverN.mod_455_421
#print axioms FiveOverN.mod_390_331
#print axioms FiveOverN.mod_130_111
#print axioms FiveOverN.mod_195_151
#print axioms FiveOverN.mod_130_61
#print axioms FiveOverN.mod_65_36
#print axioms FiveOverN.mod_390_271
#print axioms FiveOverN.mod_65_51
