import FiveOverN.Solvable

/-!
# General families

The generated results (`GenNNN.lean`) all come from the two identities `typeII` and `typeI`
at the end of this file (Statements 1 and 2 of `result.md`).

`fam00` and `fam10` are an earlier, equivalent formulation and are not used by the results:
write `5 x = n + c`, so that `5/n = 1/x + c/(n x)`; if `D₁ E₁ = n x = D₂ E₂` and `D₁ + D₂ = c e`,
then `c/(n x) = 1/(E₁ e) + 1/(E₂ e)`; the two lemmas are the cases `D₁ = a₁, D₂ = a₂` and
`D₁ = n a₁, D₂ = a₂`, where `x = a₁ b₁ = a₂ b₂`.
-/

namespace FiveOverN

theorem pos_left {a b : Nat} (h : 0 < a * b) : 0 < a :=
  Nat.pos_of_ne_zero (fun h0 => by rw [h0, Nat.zero_mul] at h; exact Nat.lt_irrefl 0 h)

theorem pos_right {a b : Nat} (h : 0 < a * b) : 0 < b :=
  Nat.pos_of_ne_zero (fun h0 => by rw [h0, Nat.mul_zero] at h; exact Nat.lt_irrefl 0 h)

/-- `D₁ = a₁`, `D₂ = a₂`: `5/n = 1/x + 1/(n b₁ e) + 1/(n b₂ e)`. -/
theorem fam00 (n x c e a1 b1 a2 b2 : Nat) (hn : 0 < n) (hx : 5 * x = n + c)
    (h1 : x = a1 * b1) (h2 : x = a2 * b2) (he : a1 + a2 = c * e) : Solvable n := by
  have hxpos : 0 < x := by omega
  have hb1 : 0 < b1 := pos_right (h1 ▸ hxpos)
  have hb2 : 0 < b2 := pos_right (h2 ▸ hxpos)
  have ha1 : 0 < a1 := pos_left (h1 ▸ hxpos)
  have he0 : 0 < e := pos_right (he ▸ (by omega : 0 < a1 + a2))
  refine ⟨x, n * b1 * e, n * b2 * e, hxpos, Nat.mul_pos (Nat.mul_pos hn hb1) he0,
    Nat.mul_pos (Nat.mul_pos hn hb2) he0, ?_⟩
  grind

/-- `D₁ = n a₁`, `D₂ = a₂`: `5/n = 1/x + 1/(b₁ e) + 1/(n b₂ e)`. -/
theorem fam10 (n x c e a1 b1 a2 b2 : Nat) (hn : 0 < n) (hx : 5 * x = n + c)
    (h1 : x = a1 * b1) (h2 : x = a2 * b2) (he : n * a1 + a2 = c * e) : Solvable n := by
  have hxpos : 0 < x := by omega
  have hb1 : 0 < b1 := pos_right (h1 ▸ hxpos)
  have hb2 : 0 < b2 := pos_right (h2 ▸ hxpos)
  have ha1 : 0 < a1 := pos_left (h1 ▸ hxpos)
  have hna : 0 < n * a1 := Nat.mul_pos hn ha1
  have he0 : 0 < e := pos_right (he ▸ (by omega : 0 < n * a1 + a2))
  refine ⟨x, b1 * e, n * b2 * e, hxpos, Nat.mul_pos hb1 he0,
    Nat.mul_pos (Nat.mul_pos hn hb2) he0, ?_⟩
  grind

/-- Two denominators divisible by `n`: if `Y + Z = h k` and `n + k = 5 w Y Z` then
`5/n = 1/(w Y Z) + 1/(n w h Y) + 1/(n w h Z)`. -/
theorem typeII (n w Y Z h k : Nat) (hn : 0 < n) (h1 : Y + Z = h * k)
    (h2 : n + k = 5 * w * Y * Z) : Solvable n := by
  have hp : 0 < 5 * w * Y * Z := h2 ▸ (by omega : 0 < n + k)
  have hZ : 0 < Z := pos_right hp
  have hY : 0 < Y := pos_right (pos_left hp)
  have hw : 0 < w := pos_right (pos_left (pos_left hp))
  have hh : 0 < h := pos_left (h1 ▸ (by omega : 0 < Y + Z))
  refine ⟨w * Y * Z, n * w * h * Y, n * w * h * Z, Nat.mul_pos (Nat.mul_pos hw hY) hZ,
    Nat.mul_pos (Nat.mul_pos (Nat.mul_pos hn hw) hh) hY,
    Nat.mul_pos (Nat.mul_pos (Nat.mul_pos hn hw) hh) hZ, ?_⟩
  grind

/-- One denominator divisible by `n`: if `X + Y = h k` and `n k + 1 = 5 w X Y` then
`5/n = 1/(w h X) + 1/(w h Y) + 1/(n w X Y)`. -/
theorem typeI (n w X Y h k : Nat) (hn : 0 < n) (h1 : X + Y = h * k)
    (h2 : n * k + 1 = 5 * w * X * Y) : Solvable n := by
  have hp : 0 < 5 * w * X * Y := h2 ▸ (by omega : 0 < n * k + 1)
  have hY : 0 < Y := pos_right hp
  have hX : 0 < X := pos_right (pos_left hp)
  have hw : 0 < w := pos_right (pos_left (pos_left hp))
  have hh : 0 < h := pos_left (h1 ▸ (by omega : 0 < X + Y))
  refine ⟨w * h * X, w * h * Y, n * w * X * Y, Nat.mul_pos (Nat.mul_pos hw hh) hX,
    Nat.mul_pos (Nat.mul_pos hw hh) hY,
    Nat.mul_pos (Nat.mul_pos (Nat.mul_pos hn hw) hX) hY, ?_⟩
  grind

end FiveOverN
