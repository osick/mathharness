import FiveOverN.Solvable

/-!
# Results

A result is a theorem named `mod_M_r` with exactly the form below: every `n ≥ 2` with
`n ≡ r (mod M)` is solvable. The first one is given as an example of the form.
-/

namespace FiveOverN

/-- Every multiple of 5 is solvable: for `n = 5k`, `5/n = 1/k = 1/(2k) + 1/(3k) + 1/(6k)`. -/
theorem mod_5_0 (n : Nat) (hn : 2 ≤ n) (h : n % 5 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 5 * k := ⟨n / 5, by omega⟩
  exact ⟨2 * k, 3 * k, 6 * k, by omega, by omega, by omega, by grind⟩

end FiveOverN
