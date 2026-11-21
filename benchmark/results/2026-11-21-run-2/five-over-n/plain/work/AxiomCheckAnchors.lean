import FiveOverN
open FiveOverN
#print axioms anchored_36225_20476
#print axioms one_mod_1575_six_mod_23
#print axioms anchored_420210_164431
#print axioms one_mod_18270_four_mod_23
#print axioms one_mod_278460_branch
#print axioms six_mod_23_branch
#print axioms branch_60375_50926
#print axioms branch_625_176
#print axioms branch_625_451
#print axioms branch_5625_5131
#print axioms branch_5625_4771
#print axioms branch_9375_3901
#print axioms branch_9375_9226
#print axioms solvable_or_open
#print axioms solvable_of_not_open

-- the statements, as used in result.md (Statement 13)
example : ∀ (n : Nat), 2 ≤ n →
    Solvable n ∨ n % 32022900 = 1 ∨ n % 32022900 = 5569201 ∨ n % 32022900 = 6404581 ∨
      n % 32022900 = 24226021 ∨ n % 32022900 = 25618321 ∨ n % 32022900 = 31187521 :=
  solvable_or_open
