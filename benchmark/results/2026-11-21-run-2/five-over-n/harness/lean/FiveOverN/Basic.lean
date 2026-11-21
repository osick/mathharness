import FiveOverN.Solvable

/-!
# The divisor identity and the two types of solutions

Every solution used in this project comes from one identity. If `d₁` and `d₂` divide `n * a`
(with cofactors `e₁`, `e₂`) and `(5 * a - n) * s = d₁ + d₂`, then

  `5 / n = 1 / a + 1 / (s * e₁) + 1 / (s * e₂)`.

The hypothesis `(5 * a - n) * s = d₁ + d₂` is written without subtraction as
`d₁ + d₂ + n * s = 5 * a * s`.

The two types are the two ways to choose the divisors when `a = c₁ * c₂ * q`:
type one takes `d₁ = c₁`, `d₂ = c₂ * n`, type two takes `d₁ = c₁`, `d₂ = c₂`.
-/

namespace FiveOverN

/-- The divisor identity: `n` is solvable as soon as `n * a` has two divisors `d₁`, `d₂`
with `(5 * a - n) * s = d₁ + d₂` for some positive `s`. -/
theorem solvable_of_divisors (n a s d₁ e₁ d₂ e₂ : Nat)
    (ha : 0 < a) (hs : 0 < s) (he₁ : 0 < e₁) (he₂ : 0 < e₂)
    (h₁ : d₁ * e₁ = n * a) (h₂ : d₂ * e₂ = n * a)
    (h₃ : d₁ + d₂ + n * s = 5 * a * s) : Solvable n :=
  ⟨a, s * e₁, s * e₂, ha, Nat.mul_pos hs he₁, Nat.mul_pos hs he₂, by grind⟩

/-- Solutions of type one: `x = c₁ c₂ q`, `y = s n c₂ q`, `z = s c₁ q`, where
`c₁ t = c₂ + s` and `n t + 1 = 5 c₂ q s`. -/
theorem solvable_type_one (n c₁ c₂ q t s : Nat)
    (hn : 0 < n) (hc₁ : 0 < c₁) (hc₂ : 0 < c₂) (hq : 0 < q) (hs : 0 < s)
    (h₁ : c₁ * t = c₂ + s) (h₂ : n * t + 1 = 5 * c₂ * q * s) : Solvable n :=
  solvable_of_divisors n (c₁ * c₂ * q) s c₁ (n * c₂ * q) (c₂ * n) (c₁ * q)
    (Nat.mul_pos (Nat.mul_pos hc₁ hc₂) hq) hs (Nat.mul_pos (Nat.mul_pos hn hc₂) hq)
    (Nat.mul_pos hc₁ hq) (by grind) (by grind) (by grind)

/-- Solutions of type two: `x = c₁ c₂ q`, `y = s n c₂ q`, `z = s n c₁ q`, where
`n s + c₁ + c₂ = 5 c₁ c₂ q s`. -/
theorem solvable_type_two (n c₁ c₂ q s : Nat)
    (hn : 0 < n) (hc₁ : 0 < c₁) (hc₂ : 0 < c₂) (hq : 0 < q) (hs : 0 < s)
    (h : n * s + c₁ + c₂ = 5 * c₁ * c₂ * q * s) : Solvable n :=
  solvable_of_divisors n (c₁ * c₂ * q) s c₁ (n * c₂ * q) c₂ (n * c₁ * q)
    (Nat.mul_pos (Nat.mul_pos hc₁ hc₂) hq) hs (Nat.mul_pos (Nat.mul_pos hn hc₂) hq)
    (Nat.mul_pos (Nat.mul_pos hn hc₁) hq) (by grind) (by grind) (by grind)

end FiveOverN
