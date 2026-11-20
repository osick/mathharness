import FiveOverN
open FiveOverN
#check @cover_278460
#print axioms cover_278460
#print axioms cover_278460_aux_1
#print axioms cover_420
#print axioms mod_19890_8011
#print axioms mod_13_0
#print axioms familyD

-- the Lean statement is not vacuous: its hypotheses are satisfiable, and it yields concrete
-- instances (one hypothesis 2 ≤ n and 39 hypotheses n % 278460 ≠ e)
example : Solvable 2 := cover_278460 2 (by decide) (by decide) (by decide) (by decide)
  (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
  (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
  (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
  (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
  (by decide) (by decide) (by decide) (by decide)

-- a residue that is 1 mod 420 and not in the list: 421 (prime)
example : Solvable 421 := cover_278460 421 (by decide) (by decide) (by decide) (by decide)
  (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
  (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
  (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
  (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
  (by decide) (by decide) (by decide) (by decide)
