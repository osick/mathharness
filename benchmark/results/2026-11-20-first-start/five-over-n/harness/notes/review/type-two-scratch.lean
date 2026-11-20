import FiveOverN.Basic

-- Referee scratch file: what does Lean actually hold for `typeII`?
open FiveOverN

#check @FiveOverN.typeII
#print FiveOverN.Solvable
#print axioms FiveOverN.typeII

-- The statement, restated by the referee and closed by the project's theorem.
-- If the project's statement were different in any way, this would not typecheck.
example : ∀ (n a b c d : Nat), 0 < n → 0 < b →
    n * c + a + b = 5 * a * b * c * d →
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) :=
  FiveOverN.typeII

-- Not vacuous: the hypothesis has instances. n = 3, a = b = c = d = 1: 3 + 1 + 1 = 5.
example : Solvable 3 := typeII 3 1 1 1 1 (by decide) (by decide) (by decide)
-- n = 13, a = 1, b = 1, c = 1, d = 3: 13 + 1 + 1 = 15.
example : Solvable 13 := typeII 13 1 1 1 3 (by decide) (by decide) (by decide)

-- The hypothesis 0 < b is needed: without it a = b = c = 0 satisfies the equation for every n,
-- and n = 1 is not solvable.  (The equation with a = b = c = 0, n = 1:)
example : 1 * 0 + 0 + 0 = 5 * 0 * 0 * 0 * 7 := by decide
