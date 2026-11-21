/-
Referee scratch file for `divisor-identity` (not part of the Lean project; imports nothing).

  *** NOT COMPILED. ***
  The command `lean <this file>` was refused by the permission system in the referee's session,
  so nothing below has been checked by Lean. It is evidence of nothing. It is kept only as a
  record of what the referee intended to check; the review rests on the hand computation and the
  Python search in the report, not on this file.

Intended content: the identity of the prose statement with the witnesses x = a, y = s e₁,
z = s e₂ written out in the statement (the project theorem only states `Solvable n`), following
the prose proof step by step.
-/

namespace Referee

/-- Step-by-step version of the prose proof. UNCHECKED. -/
theorem identity (n a s d₁ e₁ d₂ e₂ : Nat)
    (h₁ : d₁ * e₁ = n * a) (h₂ : d₂ * e₂ = n * a)
    (h₃ : d₁ + d₂ + n * s = 5 * a * s) :
    5 * a * (s * e₁) * (s * e₂)
      = n * ((s * e₁) * (s * e₂) + a * (s * e₂) + a * (s * e₁)) := by
  -- right-hand side = s * (n s e₁ e₂ + (n a) e₂ + (n a) e₁)
  have r1 : n * ((s * e₁) * (s * e₂) + a * (s * e₂) + a * (s * e₁))
      = s * (n * s * (e₁ * e₂) + (n * a) * e₂ + (n * a) * e₁) := by
    simp only [Nat.mul_add, Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]
  -- replace n a by d₁ e₁ in the first, by d₂ e₂ in the second
  have r2 : (n * a) * e₂ = d₁ * (e₁ * e₂) := by rw [← h₁, Nat.mul_assoc]
  have r3 : (n * a) * e₁ = d₂ * (e₁ * e₂) := by
    rw [← h₂, Nat.mul_assoc, Nat.mul_comm e₂ e₁]
  -- factor out e₁ e₂
  have r4 : n * s * (e₁ * e₂) + d₁ * (e₁ * e₂) + d₂ * (e₁ * e₂)
      = (d₁ + d₂ + n * s) * (e₁ * e₂) := by
    simp only [Nat.add_mul, Nat.add_comm, Nat.add_left_comm]
  rw [r1, r2, r3, r4, h₃]
  simp only [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]

end Referee
