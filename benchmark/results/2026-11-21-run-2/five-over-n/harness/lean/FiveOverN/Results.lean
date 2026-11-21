import FiveOverN.Solvable
import FiveOverN.Basic

/-!
# Results

A result is a theorem named `mod_M_r` with exactly the form below: every `n ≥ 2` with
`n ≡ r (mod M)` is solvable. The first one is given as an example of the form.

This file proves that every `n ≥ 2` with `n ≢ 1 (mod 60)` is solvable (`not_mod_60_1`), from the
results `mod_2_0`, `mod_3_0`, `mod_3_2`, `mod_4_3`, `mod_5_0`, `mod_5_2`, `mod_5_3`, `mod_5_4`.
-/

namespace FiveOverN

/-- Every multiple of 5 is solvable: for `n = 5k`, `5/n = 1/k = 1/(2k) + 1/(3k) + 1/(6k)`. -/
theorem mod_5_0 (n : Nat) (hn : 2 ≤ n) (h : n % 5 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 5 * k := ⟨n / 5, by omega⟩
  exact ⟨2 * k, 3 * k, 6 * k, by omega, by omega, by omega, by grind⟩

/-- Every even number is solvable: for `n = 2k`, `5/n = 1/k + 1/k + 1/(2k)`. -/
theorem mod_2_0 (n : Nat) (hn : 2 ≤ n) (h : n % 2 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 2 * k := ⟨n / 2, by omega⟩
  exact ⟨k, k, 2 * k, by omega, by omega, by omega, by grind⟩

/-- Every multiple of 3 is solvable: for `n = 3k`, `5/n = 1/k + 1/(3k) + 1/(3k)`. -/
theorem mod_3_0 (n : Nat) (hn : 2 ≤ n) (h : n % 3 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 3 * k := ⟨n / 3, by omega⟩
  exact ⟨k, 3 * k, 3 * k, by omega, by omega, by omega, by grind⟩

/-- For `n = 4k + 3` and `a = k + 1`: `5/n = 1/a + 1/(n a) + 1/n`. -/
theorem mod_4_3 (n : Nat) (hn : 2 ≤ n) (h : n % 4 = 3) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 4 * k + 3 := ⟨n / 4, by omega⟩
  exact ⟨k + 1, (4 * k + 3) * (k + 1), 4 * k + 3, by omega, Nat.mul_pos (by omega) (by omega),
    by omega, by grind⟩

/-- For `n = 5k + 3` and `a = k + 1`: `5/n = 1/a + 1/(n a) + 1/(n a)`. -/
theorem mod_5_3 (n : Nat) (hn : 2 ≤ n) (h : n % 5 = 3) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 5 * k + 3 := ⟨n / 5, by omega⟩
  exact ⟨k + 1, (5 * k + 3) * (k + 1), (5 * k + 3) * (k + 1), by omega,
    Nat.mul_pos (by omega) (by omega), Nat.mul_pos (by omega) (by omega), by grind⟩

/-- For `n = 5k + 4` and `a = k + 1`: `5/n = 1/(2a) + 1/(2a) + 1/(n a)`. -/
theorem mod_5_4 (n : Nat) (hn : 2 ≤ n) (h : n % 5 = 4) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 5 * k + 4 := ⟨n / 5, by omega⟩
  exact ⟨2 * (k + 1), 2 * (k + 1), (5 * k + 4) * (k + 1), by omega, by omega,
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- For `n = 15k + 2`, `a = 3k + 1` and `s = 5k + 1`: `5/n = 1/a + 1/(s n a) + 1/(s a)`. -/
theorem mod_15_2 (n : Nat) (hn : 2 ≤ n) (h : n % 15 = 2) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 15 * k + 2 := ⟨n / 15, by omega⟩
  exact ⟨3 * k + 1, (5 * k + 1) * ((15 * k + 2) * (3 * k + 1)), (5 * k + 1) * (3 * k + 1),
    by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- For `n = 15k + 7`, `a = 3k + 2` and `s = k + 1`: `5/n = 1/a + 1/(s n a) + 1/(s n)`. -/
theorem mod_15_7 (n : Nat) (hn : 2 ≤ n) (h : n % 15 = 7) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 15 * k + 7 := ⟨n / 15, by omega⟩
  exact ⟨3 * k + 2, (k + 1) * ((15 * k + 7) * (3 * k + 2)), (k + 1) * (15 * k + 7),
    by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- For `n = 15k + 11` and `b = k + 1`: `5/n = 1/(3b) + 1/(3 n b) + 1/(n b)`. -/
theorem mod_15_11 (n : Nat) (hn : 2 ≤ n) (h : n % 15 = 11) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 15 * k + 11 := ⟨n / 15, by omega⟩
  exact ⟨3 * (k + 1), 3 * ((15 * k + 11) * (k + 1)), (15 * k + 11) * (k + 1),
    by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- Every `n ≡ 2 (mod 5)` is solvable, by the residue of `n` modulo 3. -/
theorem mod_5_2 (n : Nat) (hn : 2 ≤ n) (h : n % 5 = 2) : Solvable n := by
  have h3 : n % 3 = 0 ∨ n % 3 = 1 ∨ n % 3 = 2 := by omega
  rcases h3 with h3 | h3 | h3
  · exact mod_3_0 n hn h3
  · exact mod_15_7 n hn (by omega)
  · exact mod_15_2 n hn (by omega)

/-- Every `n ≡ 2 (mod 3)` is solvable, by the residue of `n` modulo 5. -/
theorem mod_3_2 (n : Nat) (hn : 2 ≤ n) (h : n % 3 = 2) : Solvable n := by
  have h5 : n % 5 = 0 ∨ n % 5 = 1 ∨ n % 5 = 2 ∨ n % 5 = 3 ∨ n % 5 = 4 := by omega
  rcases h5 with h5 | h5 | h5 | h5 | h5
  · exact mod_5_0 n hn h5
  · exact mod_15_11 n hn (by omega)
  · exact mod_5_2 n hn h5
  · exact mod_5_3 n hn h5
  · exact mod_5_4 n hn h5

/-- Every `n ≥ 2` with `n ≢ 1 (mod 60)` is solvable. -/
theorem not_mod_60_1 (n : Nat) (hn : 2 ≤ n) (h : n % 60 ≠ 1) : Solvable n := by
  have h5 : n % 5 = 0 ∨ n % 5 = 1 ∨ n % 5 = 2 ∨ n % 5 = 3 ∨ n % 5 = 4 := by omega
  rcases h5 with h5 | h5 | h5 | h5 | h5
  · exact mod_5_0 n hn h5
  · have h3 : n % 3 = 0 ∨ n % 3 = 1 ∨ n % 3 = 2 := by omega
    rcases h3 with h3 | h3 | h3
    · exact mod_3_0 n hn h3
    · have h4 : n % 4 = 0 ∨ n % 4 = 1 ∨ n % 4 = 2 ∨ n % 4 = 3 := by omega
      rcases h4 with h4 | h4 | h4 | h4
      · exact mod_2_0 n hn (by omega)
      · exact absurd (by omega) h
      · exact mod_2_0 n hn (by omega)
      · exact mod_4_3 n hn h4
    · exact mod_3_2 n hn h3
  · exact mod_5_2 n hn h5
  · exact mod_5_3 n hn h5
  · exact mod_5_4 n hn h5

end FiveOverN
