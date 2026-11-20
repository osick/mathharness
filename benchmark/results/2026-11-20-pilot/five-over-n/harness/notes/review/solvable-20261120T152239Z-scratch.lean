/-
Referee scratch for `solvable`.

NOT COMPILED. The referee's command to run Lean on this file was refused by the permission system, so nothing
in this file has been checked by Lean. It is kept only as the list of probes the referee wanted to run; it
is evidence of nothing. Nothing here is part of the project's Lean library.

The definition below is copied character for character from `lean/FiveOverN/Solvable.lean`.
-/

namespace FiveOverN

def Solvable (n : Nat) : Prop :=
  ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y)

end FiveOverN

open FiveOverN

-- What Lean has: the type, the unfolded body, how `5 * x * y * z` is bracketed.
#check @Solvable
#print FiveOverN.Solvable
set_option pp.parens true in
#print FiveOverN.Solvable
#print axioms FiveOverN.Solvable

-- Not vacuous: 5/2 = 1/1 + 1/1 + 1/2 and 5/7 = 1/2 + 1/5 + 1/70.
example : Solvable 2 := ⟨1, 1, 2, by decide, by decide, by decide, by decide⟩
example : Solvable 7 := ⟨2, 5, 70, by decide, by decide, by decide, by decide⟩

-- Not trivially true: 0 is not solvable (5xyz = 0 forces a zero factor).
example : ¬ Solvable 0 := by
  intro ⟨x, y, z, hx, hy, hz, h⟩
  have h0 : 5 * x * y * z = 0 := by simpa using h
  have hpos : 0 < 5 * x * y * z :=
    Nat.mul_pos (Nat.mul_pos (Nat.mul_pos (by decide) hx) hy) hz
  omega
