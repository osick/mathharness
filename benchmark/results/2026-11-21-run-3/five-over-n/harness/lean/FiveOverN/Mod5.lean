import FiveOverN.Solvable

/-!
# The classes 2, 3, 4 modulo 5

For `n = 5k + r` with `r = 2, 3, 4` put `x = k + 1`, so that `5 x = n + a` with `a = 5 - r`, and
`5/n = 1/x + a/(n x)`.

* `r = 4`, `a = 1`: `1/(n x) = 1/(2 n x) + 1/(2 n x)`.
* `r = 3`, `a = 2`: `2/(n x) = 1/(n x) + 1/(n x)`.
* `r = 2`, `a = 3`: `n + x = 6k + 3 = 3 (2k + 1)`, so `3/(n x) = 1/(x (2k+1)) + 1/(n (2k+1))`.
-/

namespace FiveOverN

/-- `n = 5k + 2`: `5/n = 1/(k+1) + 1/((k+1)(2k+1)) + 1/(n(2k+1))`. -/
theorem mod_5_2 (n : Nat) (hn : 2 ≤ n) (h : n % 5 = 2) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 5 * k + 2 := ⟨n / 5, by omega⟩
  exact ⟨k + 1, (k + 1) * (2 * k + 1), (5 * k + 2) * (2 * k + 1), by omega,
    Nat.mul_pos (by omega) (by omega), Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n = 5k + 3`: `5/n = 1/(k+1) + 1/(n(k+1)) + 1/(n(k+1))`. -/
theorem mod_5_3 (n : Nat) (hn : 2 ≤ n) (h : n % 5 = 3) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 5 * k + 3 := ⟨n / 5, by omega⟩
  exact ⟨k + 1, (5 * k + 3) * (k + 1), (5 * k + 3) * (k + 1), by omega,
    Nat.mul_pos (by omega) (by omega), Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n = 5k + 4`: `5/n = 1/(k+1) + 1/(2n(k+1)) + 1/(2n(k+1))`. -/
theorem mod_5_4 (n : Nat) (hn : 2 ≤ n) (h : n % 5 = 4) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 5 * k + 4 := ⟨n / 5, by omega⟩
  exact ⟨k + 1, 2 * ((5 * k + 4) * (k + 1)), 2 * ((5 * k + 4) * (k + 1)), by omega,
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

end FiveOverN
