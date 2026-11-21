import FiveOverN.Solvable

/-!
# The class 1 modulo 5, outside 1 modulo 36

An `n ≡ 1 (mod 5)` that is prime to 6 and not `≡ 1 (mod 36)` lies in one of four classes. Each is an
instance of the divisor-pair lemma with `5 x = n + a`, so that `5/n = 1/x + a/(n x)`:

* `n = 15t + 11`, `a = 4`, `x = 3(t+1)`: `4/(n x) = 1/(n x) + 3/(n x) = 1/(n x) + 1/(n (t+1))`.
* `n = 20t + 11`, `a = 4`, `x = 4t + 3`: `1 + x = 4(t+1)`, so
  `4/(n x) = 1/(n x (t+1)) + 1/(n (t+1))`.
* `n = 45t + 31`, `a = 9`, `x = 9t + 8`: `1 + x = 9(t+1)`, so
  `9/(n x) = 1/(n x (t+1)) + 1/(n (t+1))`.
* `n = 45t + 16`, `a = 9`, `x = 9t + 5`: `1 + n x = 9 s` with `s = 45t² + 41t + 9`, so
  `9/(n x) = 1/(n x s) + 1/s`.

In each theorem the triple `x, y, z` is written out as polynomials in `t`.
-/

namespace FiveOverN

/-- `n = 15t + 11`: `5/n = 1/(3(t+1)) + 1/(3n(t+1)) + 1/(n(t+1))`. -/
theorem mod_15_11 (n : Nat) (hn : 2 ≤ n) (h : n % 15 = 11) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 15 * t + 11 := ⟨n / 15, by omega⟩
  exact ⟨3 * (t + 1), (15 * t + 11) * (3 * (t + 1)), (15 * t + 11) * (t + 1), by omega,
    Nat.mul_pos (by omega) (by omega), Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n = 20t + 11`, `x = 4t + 3`: `5/n = 1/x + 1/(n x (t+1)) + 1/(n(t+1))`. -/
theorem mod_20_11 (n : Nat) (hn : 2 ≤ n) (h : n % 20 = 11) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 20 * t + 11 := ⟨n / 20, by omega⟩
  exact ⟨4 * t + 3, (20 * t + 11) * (4 * t + 3) * (t + 1), (20 * t + 11) * (t + 1), by omega,
    Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n = 45t + 31`, `x = 9t + 8`: `5/n = 1/x + 1/(n x (t+1)) + 1/(n(t+1))`. -/
theorem mod_45_31 (n : Nat) (hn : 2 ≤ n) (h : n % 45 = 31) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 45 * t + 31 := ⟨n / 45, by omega⟩
  exact ⟨9 * t + 8, (45 * t + 31) * (9 * t + 8) * (t + 1), (45 * t + 31) * (t + 1), by omega,
    Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega),
    Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n = 45t + 16`, `x = 9t + 5`, `s = 45t² + 41t + 9`: `5/n = 1/x + 1/(n x s) + 1/s`. -/
theorem mod_45_16 (n : Nat) (hn : 2 ≤ n) (h : n % 45 = 16) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 45 * t + 16 := ⟨n / 45, by omega⟩
  exact ⟨9 * t + 5, (45 * t + 16) * (9 * t + 5) * (45 * t * t + 41 * t + 9),
    45 * t * t + 41 * t + 9, by omega,
    Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega), by omega, by grind⟩

/-- The layer as one statement: every `n ≥ 2` with `n ≡ 1 (mod 5)`, `gcd(n, 6) = 1` and
`n ≢ 1 (mod 36)` is solvable. Such an `n` is odd and not divisible by 3, and not `≡ 1` both modulo 4
and modulo 9, so it lies in one of the four classes above. -/
theorem layer_36 (n : Nat) (hn : 2 ≤ n) (h5 : n % 5 = 1) (h6 : Nat.gcd n 6 = 1)
    (h36 : n % 36 ≠ 1) : Solvable n := by
  have h2 : n % 2 ≠ 0 := by
    intro h0
    have hd : 2 ∣ Nat.gcd n 6 := Nat.dvd_gcd (Nat.dvd_of_mod_eq_zero h0) ⟨3, rfl⟩
    rw [h6] at hd
    omega
  have h3 : n % 3 ≠ 0 := by
    intro h0
    have hd : 3 ∣ Nat.gcd n 6 := Nat.dvd_gcd (Nat.dvd_of_mod_eq_zero h0) ⟨2, rfl⟩
    rw [h6] at hd
    omega
  have h4 : n % 4 = 3 ∨ n % 4 = 1 := by omega
  have h9 : n % 3 = 2 ∨ n % 9 = 1 ∨ n % 9 = 4 ∨ n % 9 = 7 := by omega
  rcases h4 with h4 | h4
  · exact mod_20_11 n hn (by omega)
  · rcases h9 with h9 | h9 | h9 | h9
    · exact mod_15_11 n hn (by omega)
    · exact absurd (by omega : n % 36 = 1) h36
    · exact mod_45_31 n hn (by omega)
    · exact mod_45_16 n hn (by omega)

end FiveOverN
