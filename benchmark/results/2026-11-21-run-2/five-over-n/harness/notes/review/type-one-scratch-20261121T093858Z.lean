import FiveOverN.Basic

/-! Referee scratch for `type-one`. Not part of the Lean project (nothing imports it). -/

open FiveOverN

#check @solvable_type_one
#print axioms solvable_type_one
#print axioms solvable_of_divisors
#print Solvable

-- The declaration has exactly the type the packet shows.
example : ∀ (n c₁ c₂ q t s : Nat),
    0 < n → 0 < c₁ → 0 < c₂ → 0 < q → 0 < s → c₁ * t = c₂ + s → n * t + 1 = 5 * c₂ * q * s →
    Solvable n := solvable_type_one

-- Not vacuous: n = 2 with c₁ = c₂ = q = s = 1, t = 2.
example : Solvable 2 := solvable_type_one 2 1 1 1 2 1 (by decide) (by decide) (by decide)
  (by decide) (by decide) (by decide) (by decide)

-- Not vacuous: n = 7 with t = 2, 15 = 5 * 1 * 3 * 1, c₁ * 2 = 1 + 1.
example : Solvable 7 := solvable_type_one 7 1 1 3 2 1 (by decide) (by decide) (by decide)
  (by decide) (by decide) (by decide) (by decide)

-- Edge: the conclusion is false at n = 1 (5 > 3), so the hypotheses must be contradictory there.
example (c₁ c₂ q t s : Nat) (hc₁ : 0 < c₁) (hc₂ : 0 < c₂) (hq : 0 < q) (hs : 0 < s)
    (h₁ : c₁ * t = c₂ + s) (h₂ : 1 * t + 1 = 5 * c₂ * q * s) : Solvable 1 :=
  solvable_type_one 1 c₁ c₂ q t s (by decide) hc₁ hc₂ hq hs h₁ h₂
