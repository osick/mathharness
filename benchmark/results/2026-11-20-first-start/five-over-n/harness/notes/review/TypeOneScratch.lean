import FiveOverN.Basic

-- Referee scratch for `type-one`: what does Lean hold, and on which axioms?
open FiveOverN

#check @typeI
#print axioms typeI
#print axioms pos_of_prod_pos
#print Solvable

-- The Lean statement, restated by the referee and closed by the project's theorem:
example : ∀ (n a b c d : Nat), 0 < n → 0 < b →
    c + n * (a + b) = 5 * a * b * c * d →
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) :=
  typeI

-- Not vacuous: n = 2 with a = b = c = d = 1 satisfies the hypothesis (1 + 2*2 = 5).
example : Solvable 2 := typeI 2 1 1 1 1 (by decide) (by decide) (by decide)
-- n = 3: c + 3(a+b) = 5abcd with a=1,b=1,c=6,d=... 6+6=12 no; a=1,b=1,c=1,d=... 7 no;
-- a = 1, b = 1, c = 3, d: 3 + 6 = 9 = 15 d no.  a=1,b=2,c=1: 1+9=10=10d, d=1.
example : Solvable 3 := typeI 3 1 2 1 1 (by decide) (by decide) (by decide)

-- Solvable 1 is false, so the hypothesis must be unsatisfiable at n = 1 (consistency check).
example : ¬ Solvable 1 := by
  rintro ⟨x, y, z, hx, hy, hz, h⟩
  have h1 : y * z ≤ x * y * z := by
    have := Nat.mul_le_mul_right (y * z) hx
    simpa [Nat.mul_assoc] using this
  have h2 : x * z ≤ x * y * z := by
    have := Nat.mul_le_mul_left x (Nat.mul_le_mul_right z hy)
    simpa [Nat.mul_assoc] using this
  have h3 : x * y ≤ x * y * z := by
    have := Nat.mul_le_mul_left (x * y) hz
    simpa using this
  have h4 : 0 < x * y * z := Nat.mul_pos (Nat.mul_pos hx hy) hz
  have h5 : 5 * x * y * z = 5 * (x * y * z) := by simp [Nat.mul_assoc]
  omega
