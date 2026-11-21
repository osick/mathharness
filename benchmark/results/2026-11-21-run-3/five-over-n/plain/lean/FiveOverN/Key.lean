import FiveOverN.Solvable

namespace FiveOverN

/-- General construction. If `5x = n + a`, `a s = d1 + d2`, and `d1`, `d2` divide `n x`
(`n x = d1 u = d2 v`), then `5/n = 1/x + 1/(s u) + 1/(s v)`. -/
theorem key (n x a s d1 d2 u v : Nat) (hn : 0 < n) (h1 : 5 * x = n + a)
    (h2 : a * s = d1 + d2) (h3 : n * x = d1 * u) (h4 : n * x = d2 * v) : Solvable n := by
  have hx : 0 < x := by omega
  have hnx : 0 < n * x := Nat.mul_pos hn hx
  have hu : 0 < u := Nat.pos_of_ne_zero (by rintro rfl; rw [Nat.mul_zero] at h3; omega)
  have hv : 0 < v := Nat.pos_of_ne_zero (by rintro rfl; rw [Nat.mul_zero] at h4; omega)
  have hd1 : 0 < d1 := Nat.pos_of_ne_zero (by rintro rfl; rw [Nat.zero_mul] at h3; omega)
  have hs : 0 < s := Nat.pos_of_ne_zero (by rintro rfl; rw [Nat.mul_zero] at h2; omega)
  refine ⟨x, s * u, s * v, hx, Nat.mul_pos hs hu, Nat.mul_pos hs hv, ?_⟩
  grind

/-- "Type II" solutions: if `5abd = n + e` and `ce = a + b` then
`5/n = 1/(abd) + 1/(acdn) + 1/(bcdn)`. -/
theorem keyII (n a b c d e : Nat) (hn : 0 < n) (h1 : 5 * a * b * d = n + e)
    (h2 : c * e = a + b) : Solvable n := by
  have ha : 0 < a := Nat.pos_of_ne_zero (by rintro rfl; simp at h1; omega)
  have hb : 0 < b := Nat.pos_of_ne_zero (by rintro rfl; simp at h1; omega)
  have hd : 0 < d := Nat.pos_of_ne_zero (by rintro rfl; simp at h1; omega)
  have hc : 0 < c := Nat.pos_of_ne_zero (by rintro rfl; simp at h2; omega)
  refine ⟨a * b * d, a * c * d * n, b * c * d * n, ?_, ?_, ?_, ?_⟩
  · exact Nat.mul_pos (Nat.mul_pos ha hb) hd
  · exact Nat.mul_pos (Nat.mul_pos (Nat.mul_pos ha hc) hd) hn
  · exact Nat.mul_pos (Nat.mul_pos (Nat.mul_pos hb hc) hd) hn
  · grind

/-- "Type I" solutions: if `5abd = ne + 1` and `ce = a + b` then
`5/n = 1/(abdn) + 1/(acd) + 1/(bcd)`. -/
theorem keyI (n a b c d e : Nat) (hn : 0 < n) (h1 : 5 * a * b * d = n * e + 1)
    (h2 : c * e = a + b) : Solvable n := by
  have ha : 0 < a := Nat.pos_of_ne_zero (by rintro rfl; simp at h1)
  have hb : 0 < b := Nat.pos_of_ne_zero (by rintro rfl; simp at h1)
  have hd : 0 < d := Nat.pos_of_ne_zero (by rintro rfl; simp at h1)
  have hc : 0 < c := Nat.pos_of_ne_zero (by rintro rfl; simp at h2; omega)
  refine ⟨a * b * d * n, a * c * d, b * c * d, ?_, ?_, ?_, ?_⟩
  · exact Nat.mul_pos (Nat.mul_pos (Nat.mul_pos ha hb) hd) hn
  · exact Nat.mul_pos (Nat.mul_pos ha hc) hd
  · exact Nat.mul_pos (Nat.mul_pos hb hc) hd
  · grind


end FiveOverN
