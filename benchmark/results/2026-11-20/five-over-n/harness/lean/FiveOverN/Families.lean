import FiveOverN.Solvable

/-!
# The four linear families of solutions

Each lemma turns a small certificate, a few natural numbers with linear relations between
them, into a solution of `5/n = 1/x + 1/y + 1/z`.  All results on residue classes are
obtained by feeding these lemmas with certificates that are linear in `t`, where `n = M t + r`.

`A` and `B` give solutions in which `n` divides two of the denominators, `C` and `D` solutions
in which `n` divides one.  (That every solution for a prime `n ≠ 5` has one of these shapes is
the heuristic behind the choice of the four lemmas; it is not proved here and not used.)
-/

namespace FiveOverN

/-- Family A: if `a + b = c k` and `n + k = 5 a b d`, then
`5/n = 1/(a b d) + 1/(a c d n) + 1/(b c d n)`. -/
theorem familyA (n a b c d k : Nat) (hn : 0 < n) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c)
    (hd : 0 < d) (h1 : a + b = c * k) (h2 : n + k = 5 * a * b * d) : Solvable n := by
  refine ⟨a * b * d, a * c * d * n, b * c * d * n, ?_, ?_, ?_, ?_⟩
  · exact Nat.mul_pos (Nat.mul_pos ha hb) hd
  · exact Nat.mul_pos (Nat.mul_pos (Nat.mul_pos ha hc) hd) hn
  · exact Nat.mul_pos (Nat.mul_pos (Nat.mul_pos hb hc) hd) hn
  · grind

/-- Family C: if `a + b = c k` and `n k + 1 = 5 a b d`, then
`5/n = 1/(a b d n) + 1/(a c d) + 1/(b c d)`. -/
theorem familyC (n a b c d k : Nat) (hn : 0 < n) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c)
    (hd : 0 < d) (h1 : a + b = c * k) (h2 : n * k + 1 = 5 * a * b * d) : Solvable n := by
  refine ⟨a * b * d * n, a * c * d, b * c * d, ?_, ?_, ?_, ?_⟩
  · exact Nat.mul_pos (Nat.mul_pos (Nat.mul_pos ha hb) hd) hn
  · exact Nat.mul_pos (Nat.mul_pos ha hc) hd
  · exact Nat.mul_pos (Nat.mul_pos hb hc) hd
  · grind

/-- Family B: if `w = e₁ f₁ = e₂ f₂` and `e₁ + n e₂ + s = 5 w s`
(that is, `e₁ + n e₂ = (5 w - 1) s`), then `5/n = 1/(n w) + 1/(s n f₁) + 1/(s f₂)`. -/
theorem familyB (n w s e₁ f₁ e₂ f₂ : Nat) (hn : 0 < n) (hw : 0 < w) (hs : 0 < s)
    (h1 : w = e₁ * f₁) (h2 : w = e₂ * f₂) (h : e₁ + n * e₂ + s = 5 * w * s) : Solvable n := by
  have hf1 : 0 < f₁ := Nat.pos_of_ne_zero (by rintro rfl; omega)
  have hf2 : 0 < f₂ := Nat.pos_of_ne_zero (by rintro rfl; omega)
  refine ⟨n * w, s * n * f₁, s * f₂, ?_, ?_, ?_, ?_⟩
  · exact Nat.mul_pos hn hw
  · exact Nat.mul_pos (Nat.mul_pos hs hn) hf1
  · exact Nat.mul_pos hs hf2
  · grind

/-- Family D: if `5 x = n + m`, `x = e₁ f₁ = e₂ f₂` and `e₁ + n e₂ = m s`, then
`5/n = 1/x + 1/(s n f₁) + 1/(s f₂)`. -/
theorem familyD (n x m s e₁ f₁ e₂ f₂ : Nat) (hn : 0 < n) (hx : 0 < x) (hs : 0 < s)
    (hx5 : 5 * x = n + m) (h1 : x = e₁ * f₁) (h2 : x = e₂ * f₂) (h : e₁ + n * e₂ = m * s) :
    Solvable n := by
  have hf1 : 0 < f₁ := Nat.pos_of_ne_zero (by rintro rfl; omega)
  have hf2 : 0 < f₂ := Nat.pos_of_ne_zero (by rintro rfl; omega)
  refine ⟨x, s * n * f₁, s * f₂, hx, ?_, ?_, ?_⟩
  · exact Nat.mul_pos (Nat.mul_pos hs hn) hf1
  · exact Nat.mul_pos hs hf2
  · grind

/-- A positive multiple of a solvable number is solvable. -/
theorem Solvable.mul_left {n : Nat} (m : Nat) (hm : 0 < m) (h : Solvable n) : Solvable (m * n) := by
  obtain ⟨x, y, z, hx, hy, hz, e⟩ := h
  refine ⟨m * x, m * y, m * z, Nat.mul_pos hm hx, Nat.mul_pos hm hy, Nat.mul_pos hm hz, ?_⟩
  grind

end FiveOverN
