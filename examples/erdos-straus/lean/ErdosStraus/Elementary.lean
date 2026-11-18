import ErdosStraus.Solvable

/-!
# The elementary residue classes

Blueprint statements `even`, `three-mod-four`, `two-mod-three`, `five-mod-eight`, `multiples`.
Each proof gives the explicit denominators of the proof in words; `grind` checks the polynomial
identity.
-/

namespace ErdosStraus

/-- Proves `0 < e` for a product `e` of factors that `omega` shows positive. -/
macro "pos" : tactic => `(tactic| repeat (first | omega | apply Nat.mul_pos))

/-- Every even integer `n ≥ 2` is solvable. -/
theorem even (n : Nat) (hn : 2 ≤ n) (he : n % 2 = 0) : Solvable n := by
  obtain ⟨m, rfl⟩ : ∃ m, n = 2 * m := ⟨n / 2, by omega⟩
  -- 4/(2m) = 1/m + 1/(2m) + 1/(2m)
  exact ⟨hn, m, 2 * m, 2 * m, by omega, by omega, by omega, by grind⟩

/-- Every integer `n ≥ 3` with `n ≡ 3 (mod 4)` is solvable. -/
theorem three_mod_four (n : Nat) (hn : 3 ≤ n) (h : n % 4 = 3) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 4 * k + 3 := ⟨n / 4, by omega⟩
  -- 4/n = 1/(2(k+1)) + 1/(2(k+1)) + 1/(n(k+1))
  exact ⟨by omega, 2 * (k + 1), 2 * (k + 1), (4 * k + 3) * (k + 1),
    by pos, by pos, by pos, by grind⟩

/-- Every integer `n ≥ 2` with `n ≡ 2 (mod 3)` is solvable. -/
theorem two_mod_three (n : Nat) (hn : 2 ≤ n) (h : n % 3 = 2) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 3 * k + 2 := ⟨n / 3, by omega⟩
  -- 4/n = 1/n + 1/(k+1) + 1/(n(k+1))
  exact ⟨hn, 3 * k + 2, k + 1, (3 * k + 2) * (k + 1), by pos, by pos, by pos, by grind⟩

/-- Every integer `n ≥ 5` with `n ≡ 5 (mod 8)` is solvable. -/
theorem five_mod_eight (n : Nat) (hn : 5 ≤ n) (h : n % 8 = 5) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 8 * k + 5 := ⟨n / 8, by omega⟩
  -- 4/n = 1/(2(k+1)) + 1/(n(k+1)) + 1/(2n(k+1))
  exact ⟨by omega, 2 * (k + 1), (8 * k + 5) * (k + 1), 2 * (8 * k + 5) * (k + 1),
    by pos, by pos, by pos, by grind⟩

/-- If `n ≥ 2` is solvable and `k ≥ 1`, then `k n` is solvable. -/
theorem multiples (n k : Nat) (hs : Solvable n) (hk : 1 ≤ k) : Solvable (k * n) := by
  obtain ⟨hn, x, y, z, hx, hy, hz, h⟩ := hs
  refine ⟨?_, k * x, k * y, k * z, by pos, by pos, by pos, by grind⟩
  have : 1 * n ≤ k * n := Nat.mul_le_mul_right n hk
  omega

end ErdosStraus
