/-!
# Solvable integers

Blueprint statement `solvable`. Core Lean only, no Mathlib.

For positive integers `n, x, y, z` the equation `4/n = 1/x + 1/y + 1/z` is equivalent, after
multiplying by `n x y z > 0`, to the equation `4 x y z = n (y z + x z + x y)` between natural
numbers. The definition below uses this cleared-denominator form, so that everything stays in `Nat`.
-/

namespace ErdosStraus

/-- An integer `n ≥ 2` is *solvable* if `4/n = 1/x + 1/y + 1/z` for some positive integers
`x, y, z` (not necessarily distinct), written with denominators cleared. -/
def Solvable (n : Nat) : Prop :=
  2 ≤ n ∧ ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 4 * x * y * z = n * (y * z + x * z + x * y)

end ErdosStraus
