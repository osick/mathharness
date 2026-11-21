import FiveOverN.Solvable

/-!
# Multiples of 2, 3, 7, 13 and 17

If `5/p = 1/x + 1/y + 1/z`, then `5/(p k) = 1/(k x) + 1/(k y) + 1/(k z)` for every `k ≥ 1`. So a
multiple of a solvable number is solvable, and it is enough to solve the five primes:

* `5/2  = 1/1 + 1/1  + 1/2`
* `5/3  = 1/1 + 1/2  + 1/6`
* `5/7  = 1/2 + 1/7  + 1/14`
* `5/13 = 1/3 + 1/39 + 1/39`
* `5/17 = 1/4 + 1/34 + 1/68`
-/

namespace FiveOverN

/-- `n = 2k`: `5/n = 1/k + 1/k + 1/(2k)`. -/
theorem mod_2_0 (n : Nat) (hn : 2 ≤ n) (h : n % 2 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 2 * k := ⟨n / 2, by omega⟩
  exact ⟨k, k, 2 * k, by omega, by omega, by omega, by grind⟩

/-- `n = 3k`: `5/n = 1/k + 1/(2k) + 1/(6k)`. -/
theorem mod_3_0 (n : Nat) (hn : 2 ≤ n) (h : n % 3 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 3 * k := ⟨n / 3, by omega⟩
  exact ⟨k, 2 * k, 6 * k, by omega, by omega, by omega, by grind⟩

/-- `n = 7k`: `5/n = 1/(2k) + 1/(7k) + 1/(14k)`. -/
theorem mod_7_0 (n : Nat) (hn : 2 ≤ n) (h : n % 7 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 7 * k := ⟨n / 7, by omega⟩
  exact ⟨2 * k, 7 * k, 14 * k, by omega, by omega, by omega, by grind⟩

/-- `n = 13k`: `5/n = 1/(3k) + 1/(39k) + 1/(39k)`. -/
theorem mod_13_0 (n : Nat) (hn : 2 ≤ n) (h : n % 13 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 13 * k := ⟨n / 13, by omega⟩
  exact ⟨3 * k, 39 * k, 39 * k, by omega, by omega, by omega, by grind⟩

/-- `n = 17k`: `5/n = 1/(4k) + 1/(34k) + 1/(68k)`. -/
theorem mod_17_0 (n : Nat) (hn : 2 ≤ n) (h : n % 17 = 0) : Solvable n := by
  obtain ⟨k, rfl⟩ : ∃ k, n = 17 * k := ⟨n / 17, by omega⟩
  exact ⟨4 * k, 34 * k, 68 * k, by omega, by omega, by omega, by grind⟩

end FiveOverN
