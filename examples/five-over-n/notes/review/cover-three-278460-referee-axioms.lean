import FiveOverN

-- Referee scratch file for cover-three-278460: the statement, restated by hand, must be closed by the
-- project's theorem; then the axioms.

open FiveOverN in
example : ∀ n : Nat, 2 ≤ n → n % 278460 ≠ 1 → n % 278460 ≠ 98281 → n % 278460 ≠ 114661 →
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) :=
  cover_278460_three

#check @FiveOverN.cover_278460_three
#print FiveOverN.Solvable
#print axioms FiveOverN.cover_278460_three
#print axioms FiveOverN.cover_278460
#print axioms FiveOverN.familyC
#print axioms FiveOverN.mod_130_41
#print axioms FiveOverN.mod_130_61
#print axioms FiveOverN.mod_130_81
#print axioms FiveOverN.mod_130_111
#print axioms FiveOverN.mod_170_111
#print axioms FiveOverN.mod_170_121
#print axioms FiveOverN.mod_255_91
#print axioms FiveOverN.mod_255_241
#print axioms FiveOverN.mod_510_211
#print axioms FiveOverN.mod_510_481
#check @FiveOverN.mod_130_41
#check @FiveOverN.mod_255_91
#check @FiveOverN.mod_510_481
