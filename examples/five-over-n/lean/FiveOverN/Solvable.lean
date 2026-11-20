/-!
# Solvable integers

Given with the problem; it is put back as it is here before the results are scored.

For positive integers `n, x, y, z` the equation `5/n = 1/x + 1/y + 1/z` is equivalent, after
multiplying by `n x y z > 0`, to the equation `5 x y z = n (y z + x z + x y)` between natural
numbers. The definition uses this form, so that everything stays in `Nat`.
-/

namespace FiveOverN

/-- `n` is *solvable* if `5/n = 1/x + 1/y + 1/z` for some positive integers `x, y, z`
(not necessarily distinct), written with denominators cleared. -/
def Solvable (n : Nat) : Prop :=
  ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y)

end FiveOverN
