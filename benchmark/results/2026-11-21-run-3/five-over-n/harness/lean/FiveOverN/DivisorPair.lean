import FiveOverN.Solvable

/-!
# The divisor-pair lemma

Every identity in this project is an instance of one lemma. Write `5 x = n + a`, so that
`5/n = 1/x + a/(n x)`. If `d₁` and `d₂` divide `n x` and `a` divides `d₁ + d₂`, then
`a/(n x) = 1/y + 1/z` with `y = (n x / d₁) (d₁ + d₂)/a` and `z = (n x / d₂) (d₁ + d₂)/a`.

Divisibility is given by witnesses, so that everything stays in `Nat`:
`n x = d₁ e₁`, `n x = d₂ e₂`, `d₁ + d₂ = a s`; then `y = e₁ s`, `z = e₂ s`.
-/

namespace FiveOverN

/-- The divisor-pair lemma: if `5 x = n + a`, `d₁ ∣ n x`, `d₂ ∣ n x` and `a ∣ d₁ + d₂`
(with `n, a, d₁, d₂` positive), then `n` is solvable. -/
theorem solvable_of_divisor_pair (n a x d₁ d₂ e₁ e₂ s : Nat)
    (hn : 0 < n) (ha : 0 < a) (hd₁ : 0 < d₁) (hd₂ : 0 < d₂)
    (hx : 5 * x = n + a) (h₁ : n * x = d₁ * e₁) (h₂ : n * x = d₂ * e₂)
    (hs : d₁ + d₂ = a * s) : Solvable n := by
  have hxpos : 0 < x := by omega
  have hnx : 0 < n * x := Nat.mul_pos hn hxpos
  have he₁ : 0 < e₁ := by
    rcases Nat.eq_zero_or_pos e₁ with h | h
    · rw [h, Nat.mul_zero] at h₁; omega
    · exact h
  have he₂ : 0 < e₂ := by
    rcases Nat.eq_zero_or_pos e₂ with h | h
    · rw [h, Nat.mul_zero] at h₂; omega
    · exact h
  have hspos : 0 < s := by
    rcases Nat.eq_zero_or_pos s with h | h
    · rw [h, Nat.mul_zero] at hs; omega
    · exact h
  refine ⟨x, e₁ * s, e₂ * s, hxpos, Nat.mul_pos he₁ hspos, Nat.mul_pos he₂ hspos, ?_⟩
  grind

end FiveOverN
