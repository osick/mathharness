import FiveOverN.Solvable

/-!
# Two general identities

Both start from `5 x = n + s`, i.e. `5/n - 1/x = s/(n x)`, and split `s/(n x)` into two unit
fractions with the help of two divisors `d₁, d₂` of `n x` whose sum is a multiple `s q` of `s`:
`s/(n x) = 1/((n x / d₁) q) + 1/((n x / d₂) q)`.
-/

namespace FiveOverN

/-- Type A: `5 x = n + s`, `u ∣ x`, `v ∣ x`, `s ∣ u + v` (divisors `d₁ = u`, `d₂ = v`). -/
theorem keyA (n s x u x1 v x2 q : Nat) (hx : 5 * x = n + s) (hu : x = u * x1) (hv : x = v * x2)
    (hq : u + v = s * q) (pn : 0 < n) (px : 0 < x) (p1 : 0 < x1) (p2 : 0 < x2) (pq : 0 < q) :
    Solvable n := by
  refine ⟨x, n * x1 * q, n * x2 * q, px, Nat.mul_pos (Nat.mul_pos pn p1) pq,
    Nat.mul_pos (Nat.mul_pos pn p2) pq, ?_⟩
  grind

/-- Type B: `5 x = n + s`, `u ∣ x`, `v ∣ x`, `s ∣ u + n v` (divisors `d₁ = u`, `d₂ = n v`). -/
theorem keyB (n s x u x1 v x2 q : Nat) (hx : 5 * x = n + s) (hu : x = u * x1) (hv : x = v * x2)
    (hq : u + n * v = s * q) (pn : 0 < n) (px : 0 < x) (p1 : 0 < x1) (p2 : 0 < x2) (pq : 0 < q) :
    Solvable n := by
  refine ⟨x, n * x1 * q, x2 * q, px, Nat.mul_pos (Nat.mul_pos pn p1) pq,
    Nat.mul_pos p2 pq, ?_⟩
  grind

end FiveOverN
