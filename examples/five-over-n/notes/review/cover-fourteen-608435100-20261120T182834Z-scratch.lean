import FiveOverN

/-! Referee scratch file (cover-fourteen-608435100): restates the theorem and the class result
by hand, and prints the axioms. Not part of the Lean project (not imported by anything). -/

open FiveOverN

-- the statement as I read it, typed by hand from the words of the blueprint
example (n : Nat) (hn : 2 ≤ n)
    (h : ¬ (n % 608435100 = 1 ∨ n % 608435100 = 95233321 ∨ n % 608435100 = 121687021 ∨
      n % 608435100 = 224160301 ∨ n % 608435100 = 256183201 ∨ n % 608435100 = 262587781 ∨
      n % 608435100 = 280409221 ∨ n % 608435100 = 384274801 ∨ n % 608435100 = 421866901 ∨
      n % 608435100 = 448320601 ∨ n % 608435100 = 486748081 ∨ n % 608435100 = 543553921 ∨
      n % 608435100 = 570007621 ∨ n % 608435100 = 581981401)) :
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) :=
  cover_608435100_fourteen n hn (by omega) (by omega) (by omega) (by omega) (by omega) (by omega)
    (by omega) (by omega) (by omega) (by omega) (by omega) (by omega) (by omega) (by omega)

-- the second sentence of the statement follows from the first
example (n : Nat) (hn : 2 ≤ n) (h : n % 608435100 = 377870221) : Solvable n :=
  cover_608435100_fourteen n hn (by omega) (by omega) (by omega) (by omega) (by omega) (by omega)
    (by omega) (by omega) (by omega) (by omega) (by omega) (by omega) (by omega) (by omega)

-- not vacuous: the hypotheses hold for n = 2
example : Solvable 2 :=
  cover_608435100_fourteen 2 (by decide) (by decide) (by decide) (by decide) (by decide)
    (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)
    (by decide) (by decide) (by decide)

-- the hypothesis 2 ≤ n is needed: 0 is not solvable (its residue 0 is not among the fourteen)
example : ¬ Solvable 0 := by
  rintro ⟨x, y, z, hx, hy, hz, e⟩
  have h2 : 0 < 5 * x * y * z :=
    Nat.mul_pos (Nat.mul_pos (Nat.mul_pos (by decide) hx) hy) hz
  rw [Nat.zero_mul] at e
  omega

#print axioms FiveOverN.cover_608435100_fourteen
#print axioms FiveOverN.mod_608435100_377870221
#print axioms FiveOverN.cover_608435100
#print axioms FiveOverN.familyC
#check @FiveOverN.cover_608435100_fourteen
#check @FiveOverN.cover_608435100
#print FiveOverN.Solvable
