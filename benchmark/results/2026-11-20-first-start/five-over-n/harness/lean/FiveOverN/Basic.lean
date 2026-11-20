import FiveOverN.Solvable

/-!
# The two shapes of a solution

Four positive integers `a, b, c, d` give a solution of `5/n = 1/x + 1/y + 1/z` in two ways:

* type I:  if `c + n (a + b) = 5 a b c d`, then `5/n = 1/(a b d n) + 1/(a c d) + 1/(b c d)`;
* type II: if `n c + a + b = 5 a b c d`, then `5/n = 1/(a b d) + 1/(a c d n) + 1/(b c d n)`.

Every result `mod_M_r` in `Classes.lean` is an instance of one of the two.
-/

namespace FiveOverN

/-- If a product `5 a b c d` is positive, so is every factor. -/
theorem pos_of_prod_pos (a b c d : Nat) (h : 0 < 5 * a * b * c * d) :
    0 < a ∧ 0 < b ∧ 0 < c ∧ 0 < d := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · rcases Nat.eq_zero_or_pos a with h0 | h0
    · subst h0; omega
    · exact h0
  · rcases Nat.eq_zero_or_pos b with h0 | h0
    · subst h0; omega
    · exact h0
  · rcases Nat.eq_zero_or_pos c with h0 | h0
    · subst h0; omega
    · exact h0
  · rcases Nat.eq_zero_or_pos d with h0 | h0
    · subst h0; omega
    · exact h0

/-- Type I: `5/n = 1/(a b d n) + 1/(a c d) + 1/(b c d)` when `c + n (a + b) = 5 a b c d`. -/
theorem typeI (n a b c d : Nat) (hn : 0 < n) (hb : 0 < b)
    (h : c + n * (a + b) = 5 * a * b * c * d) : Solvable n := by
  have hnb : 0 < n * b := Nat.mul_pos hn hb
  have hpos : 0 < 5 * a * b * c * d := by
    have e : n * (a + b) = n * a + n * b := Nat.mul_add n a b
    omega
  obtain ⟨ha, -, hc, hd⟩ := pos_of_prod_pos a b c d hpos
  refine ⟨a * b * d * n, a * c * d, b * c * d, ?_, ?_, ?_, ?_⟩
  · exact Nat.mul_pos (Nat.mul_pos (Nat.mul_pos ha hb) hd) hn
  · exact Nat.mul_pos (Nat.mul_pos ha hc) hd
  · exact Nat.mul_pos (Nat.mul_pos hb hc) hd
  · grind

/-- Type II: `5/n = 1/(a b d) + 1/(a c d n) + 1/(b c d n)` when `n c + a + b = 5 a b c d`. -/
theorem typeII (n a b c d : Nat) (hn : 0 < n) (hb : 0 < b)
    (h : n * c + a + b = 5 * a * b * c * d) : Solvable n := by
  have hpos : 0 < 5 * a * b * c * d := by omega
  obtain ⟨ha, -, hc, hd⟩ := pos_of_prod_pos a b c d hpos
  refine ⟨a * b * d, a * c * d * n, b * c * d * n, ?_, ?_, ?_, ?_⟩
  · exact Nat.mul_pos (Nat.mul_pos ha hb) hd
  · exact Nat.mul_pos (Nat.mul_pos (Nat.mul_pos ha hc) hd) hn
  · exact Nat.mul_pos (Nat.mul_pos (Nat.mul_pos hb hc) hd) hn
  · grind

end FiveOverN
