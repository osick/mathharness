import FiveOverN

/-! Referee scratch for layer-23: the statements, typed by the referee from the blueprint text, are
checked against the declarations; then the axioms of each are printed. -/

open FiveOverN

-- `Solvable` is what the problem says it is (definitional unfolding).
example (n : Nat) :
    Solvable n ↔ ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) :=
  Iff.rfl

-- The statement under review.
example : ∀ n : Nat, 2 ≤ n → n % 2730 = 1 → n % 23 ≠ 1 → n % 23 ≠ 4 → n % 23 ≠ 6 → n % 23 ≠ 12 →
    Solvable n := layer_23

-- The same with the four exclusions as one hypothesis, to see that nothing hides in the form.
example (n : Nat) (hn : 2 ≤ n) (h : n % 2730 = 1)
    (hk : ¬ (n % 23 = 1 ∨ n % 23 = 4 ∨ n % 23 = 6 ∨ n % 23 = 12)) : Solvable n :=
  layer_23 n hn h (fun e => hk (Or.inl e)) (fun e => hk (Or.inr (Or.inl e)))
    (fun e => hk (Or.inr (Or.inr (Or.inl e)))) (fun e => hk (Or.inr (Or.inr (Or.inr e))))

-- Not vacuous: 2731 satisfies every hypothesis (2731 = 2730 + 1 = 118 * 23 + 17).
example : Solvable 2731 := layer_23 2731 (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)

-- The nineteen class theorems in the exact form the problem asks for.
example : ∀ (n : Nat) (_ : 2 ≤ n) (_ : n % 23 = 0), Solvable n := mod_23_0
example : ∀ (n : Nat) (_ : 2 ≤ n) (_ : n % 8970 = 8581), Solvable n := mod_8970_8581
example : ∀ (n : Nat) (_ : 2 ≤ n) (_ : n % 690 = 601), Solvable n := mod_690_601
example : ∀ (n : Nat) (_ : 2 ≤ n) (_ : n % 115 = 51), Solvable n := mod_115_51
example : ∀ (n : Nat) (_ : 2 ≤ n) (_ : n % 690 = 421), Solvable n := mod_690_421
example : ∀ (n : Nat) (_ : 2 ≤ n) (_ : n % 345 = 31), Solvable n := mod_345_31
example : ∀ (n : Nat) (_ : 2 ≤ n) (_ : n % 115 = 101), Solvable n := mod_115_101
example : ∀ (n : Nat) (_ : 2 ≤ n) (_ : n % 690 = 631), Solvable n := mod_690_631
example : ∀ (n : Nat) (_ : 2 ≤ n) (_ : n % 690 = 241), Solvable n := mod_690_241
example : ∀ (n : Nat) (_ : 2 ≤ n) (_ : n % 2415 = 841), Solvable n := mod_2415_841
example : ∀ (n : Nat) (_ : 2 ≤ n) (_ : n % 115 = 106), Solvable n := mod_115_106
example : ∀ (n : Nat) (_ : 2 ≤ n) (_ : n % 115 = 61), Solvable n := mod_115_61
example : ∀ (n : Nat) (_ : 2 ≤ n) (_ : n % 690 = 361), Solvable n := mod_690_361
example : ∀ (n : Nat) (_ : 2 ≤ n) (_ : n % 115 = 86), Solvable n := mod_115_86
example : ∀ (n : Nat) (_ : 2 ≤ n) (_ : n % 115 = 41), Solvable n := mod_115_41
example : ∀ (n : Nat) (_ : 2 ≤ n) (_ : n % 115 = 111), Solvable n := mod_115_111
example : ∀ (n : Nat) (_ : 2 ≤ n) (_ : n % 115 = 66), Solvable n := mod_115_66
example : ∀ (n : Nat) (_ : 2 ≤ n) (_ : n % 690 = 481), Solvable n := mod_690_481
example : ∀ (n : Nat) (_ : 2 ≤ n) (_ : n % 115 = 91), Solvable n := mod_115_91

#print axioms FiveOverN.layer_23
#print axioms FiveOverN.layer_23_residues
#print axioms FiveOverN.mod_23_0
#print axioms FiveOverN.mod_8970_8581
#print axioms FiveOverN.mod_690_601
#print axioms FiveOverN.mod_115_51
#print axioms FiveOverN.mod_690_421
#print axioms FiveOverN.mod_345_31
#print axioms FiveOverN.mod_115_101
#print axioms FiveOverN.mod_690_631
#print axioms FiveOverN.mod_690_241
#print axioms FiveOverN.mod_2415_841
#print axioms FiveOverN.mod_115_106
#print axioms FiveOverN.mod_115_61
#print axioms FiveOverN.mod_690_361
#print axioms FiveOverN.mod_115_86
#print axioms FiveOverN.mod_115_41
#print axioms FiveOverN.mod_115_111
#print axioms FiveOverN.mod_115_66
#print axioms FiveOverN.mod_690_481
#print axioms FiveOverN.mod_115_91
