import FiveOverN.Families

/-! Referee scratch for `multiples`: read the Lean statement back, ask for its axioms,
restate it with the definition unfolded, and test the edge cases. -/

#check @FiveOverN.Solvable.mul_left
#print axioms FiveOverN.Solvable.mul_left
#print FiveOverN.Solvable

-- The statement with `Solvable` unfolded by hand, deduced from the project's theorem.
-- If this elaborates, `Solvable.mul_left` says exactly this.
example (n m : Nat) (hm : 0 < m)
    (h : ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y)) :
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧
      5 * x * y * z = (m * n) * (y * z + x * z + x * y) :=
  FiveOverN.Solvable.mul_left m hm h

-- Edge case n = 0: `Solvable 0` is false, so the lemma is vacuous there (and only there).
theorem not_solvable_zero : ¬ FiveOverN.Solvable 0 := by
  rintro ⟨x, y, z, hx, hy, hz, e⟩
  have h : 0 < 5 * x * y * z :=
    Nat.mul_pos (Nat.mul_pos (Nat.mul_pos (by decide) hx) hy) hz
  omega

-- The hypothesis is not empty: there are solvable numbers (so the lemma is not vacuous).
theorem solvable_two : FiveOverN.Solvable 2 :=
  ⟨1, 1, 2, by decide, by decide, by decide, by decide⟩

example : FiveOverN.Solvable 4 := FiveOverN.Solvable.mul_left 2 (by decide) solvable_two

-- The hypothesis `0 < m` cannot be dropped: with m = 0 the conclusion is `Solvable 0`.
example : ¬ (∀ (n m : Nat), FiveOverN.Solvable n → FiveOverN.Solvable (m * n)) := by
  intro h
  exact not_solvable_zero (h 2 0 solvable_two)

-- The algebraic identity behind the proof, proved without `grind`, over Nat.
example (m n x y z : Nat) (e : 5 * x * y * z = n * (y * z + x * z + x * y)) :
    5 * (m * x) * (m * y) * (m * z)
      = (m * n) * ((m * y) * (m * z) + (m * x) * (m * z) + (m * x) * (m * y)) := by
  have l : 5 * (m * x) * (m * y) * (m * z) = m * m * m * (5 * x * y * z) := by
    simp only [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]
  have r : (m * n) * ((m * y) * (m * z) + (m * x) * (m * z) + (m * x) * (m * y))
      = m * m * m * (n * (y * z + x * z + x * y)) := by
    simp only [Nat.mul_add, Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]
  rw [l, r, e]
