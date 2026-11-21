import FiveOverN.Basic

/-! Referee scratch for `type-two`. Not part of the Lean project; run with
`lake env lean ../notes/review/type-two-scratch-20261121T093859Z.lean` from `lean/`. -/

open FiveOverN

-- 1. The declaration has exactly the type the packet shows.
example : ∀ (n c₁ c₂ q s : Nat),
    0 < n → 0 < c₁ → 0 < c₂ → 0 < q → 0 < s →
    n * s + c₁ + c₂ = 5 * c₁ * c₂ * q * s → Solvable n :=
  solvable_type_two

-- 2. `Solvable` unfolds to the definition given with the problem.
example (n : Nat) : Solvable n ↔
    ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y) :=
  Iff.rfl

-- 3. The right-hand side is the product 5 c₁ c₂ q s (left-associated), nothing else.
example (c₁ c₂ q s : Nat) : 5 * c₁ * c₂ * q * s = 5 * (c₁ * (c₂ * (q * s))) := by
  simp [Nat.mul_assoc]

-- 4. The hypotheses are satisfiable: the lemma is not vacuous.
example : Solvable 3 := solvable_type_two 3 1 1 1 1 (by decide) (by decide) (by decide)
  (by decide) (by decide) (by decide)
example : Solvable 9 := solvable_type_two 9 1 2 1 3 (by decide) (by decide) (by decide)
  (by decide) (by decide) (by decide)
example : Solvable 7 := solvable_type_two 7 1 2 1 1 (by decide) (by decide) (by decide)
  (by decide) (by decide) (by decide)

-- 5. The explicit witness named in the proof, checked without the divisor identity.
example (n c₁ c₂ q s : Nat) (h : n * s + c₁ + c₂ = 5 * c₁ * c₂ * q * s) :
    5 * (c₁ * c₂ * q) * (s * (n * c₂ * q)) * (s * (n * c₁ * q))
      = n * ((s * (n * c₂ * q)) * (s * (n * c₁ * q)) + (c₁ * c₂ * q) * (s * (n * c₁ * q))
          + (c₁ * c₂ * q) * (s * (n * c₂ * q))) := by
  grind

-- 6. Axioms.
#print axioms FiveOverN.solvable_type_two
#print axioms FiveOverN.solvable_of_divisors
#check @FiveOverN.solvable_type_two
#check @FiveOverN.solvable_of_divisors
