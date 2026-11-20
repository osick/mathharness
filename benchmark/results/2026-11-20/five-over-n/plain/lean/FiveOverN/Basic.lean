import FiveOverN.Solvable

/-!
# Master identities

Two identities from which every result in `Results.lean` follows by choosing the letters.

* (A) if `5 e f w t = n t + e + f` then `5/n = 1/(e f w) + 1/(n f w t) + 1/(n e w t)`;
* (B) if `5 e f w t = n (t + f) + e` then `5/n = 1/(e f w) + 1/(n f w t) + 1/(e w t)`.
-/

namespace FiveOverN

/-- Identity (A): `5/n = 1/(e f w) + 1/(n f w t) + 1/(n e w t)` when `5 e f w t = n t + e + f`. -/
theorem solvable_A (n e f w t : Nat) (hn : 0 < n) (he : 0 < e) (hf : 0 < f) (hw : 0 < w)
    (ht : 0 < t) (h : 5 * e * f * w * t = n * t + e + f) : Solvable n := by
  refine ⟨e * f * w, n * f * w * t, n * e * w * t, ?_, ?_, ?_, ?_⟩
  · exact Nat.mul_pos (Nat.mul_pos he hf) hw
  · exact Nat.mul_pos (Nat.mul_pos (Nat.mul_pos hn hf) hw) ht
  · exact Nat.mul_pos (Nat.mul_pos (Nat.mul_pos hn he) hw) ht
  · grind

/-- Identity (B): `5/n = 1/(e f w) + 1/(n f w t) + 1/(e w t)` when `5 e f w t = n (t + f) + e`. -/
theorem solvable_B (n e f w t : Nat) (hn : 0 < n) (he : 0 < e) (hf : 0 < f) (hw : 0 < w)
    (ht : 0 < t) (h : 5 * e * f * w * t = n * (t + f) + e) : Solvable n := by
  refine ⟨e * f * w, n * f * w * t, e * w * t, ?_, ?_, ?_, ?_⟩
  · exact Nat.mul_pos (Nat.mul_pos he hf) hw
  · exact Nat.mul_pos (Nat.mul_pos (Nat.mul_pos hn hf) hw) ht
  · exact Nat.mul_pos (Nat.mul_pos he hw) ht
  · grind

/-- Identity (B) with the hypothesis split in two linear ones:
`5 e f w = n + a` and `e + n f = a t`. -/
theorem solvable_B1 (n a e f w t : Nat) (hn : 0 < n) (he : 0 < e) (hf : 0 < f) (hw : 0 < w)
    (ht : 0 < t) (h1 : 5 * e * f * w = n + a) (h2 : e + n * f = a * t) : Solvable n := by
  refine solvable_B n e f w t hn he hf hw ht ?_
  grind

/-- Identity (A) with the hypothesis split in two linear ones:
`5 e f w = n + a` and `e + f = a t`. -/
theorem solvable_A3 (n a e f w t : Nat) (hn : 0 < n) (he : 0 < e) (hf : 0 < f) (hw : 0 < w)
    (ht : 0 < t) (h1 : 5 * e * f * w = n + a) (h2 : e + f = a * t) : Solvable n := by
  refine solvable_A n e f w t hn he hf hw ht ?_
  grind

/-- A multiple of a solvable number is solvable. -/
theorem Solvable.mul {d : Nat} (h : Solvable d) (k : Nat) (hk : 0 < k) : Solvable (d * k) := by
  obtain ⟨x, y, z, hx, hy, hz, e⟩ := h
  refine ⟨x * k, y * k, z * k, Nat.mul_pos hx hk, Nat.mul_pos hy hk, Nat.mul_pos hz hk, ?_⟩
  grind

end FiveOverN
