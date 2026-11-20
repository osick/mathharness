import FiveOverN

/-! Referee file for cover-608435100: the statement typed in from the packet's words (not copied
from the Lean source), proved by the project's theorem, and the axioms it rests on. -/

open FiveOverN

-- The statement in words: every n ≥ 2 whose residue mod 608435100 is not in the list is solvable,
-- with "solvable" unfolded to the definition of the problem.
example (n : Nat) (hn : 2 ≤ n)
    (hex : ¬ (n % 608435100 ∈ [1, 95233321, 121687021, 224160301, 256183201, 262587781,
      280409221, 377870221, 384274801, 421866901, 448320601, 486748081, 543553921, 570007621,
      581981401])) :
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) := by
  simp only [List.mem_cons, List.mem_nil_iff, or_false, not_or] at hex
  obtain ⟨h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, h11, h12, h13, h14, h15⟩ := hex
  exact cover_608435100 n hn h1 h2 h3 h4 h5 h6 h7 h8 h9 h10 h11 h12 h13 h14 h15

-- The hypotheses are not contradictory: n = 2 satisfies all of them.
example : Solvable 2 := cover_608435100 2 (by decide)
  (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
  (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)

#print axioms cover_608435100
#print axioms cover_32022900
#print axioms mod_19_0
#print axioms mod_380_241
#print axioms mod_91770_13231
#print axioms familyA
#print axioms familyB
#print axioms familyC
#print axioms familyD
#print axioms Solvable.mul_left
#check @cover_608435100
#check @cover_32022900
#check @familyA
#check @familyB
#check @familyC
#check @familyD
#check @Solvable.mul_left
#print Solvable
