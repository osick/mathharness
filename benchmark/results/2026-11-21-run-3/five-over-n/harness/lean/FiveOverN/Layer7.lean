import FiveOverN.Solvable

/-!
# The class 1 modulo 10, outside 0 and 1 modulo 7

An `n ≡ 1 (mod 10)` that is neither `≡ 0` nor `≡ 1 (mod 7)` lies in one of five classes, one for each
residue `2, 3, 4, 5, 6` of `n` modulo 7. Each is an instance of the divisor-pair lemma with
`5 x = n + a`, so that `5/n = 1/x + a/(n x)`:

* `n = 35t + 16`, `a = 14`, `x = 7t + 6`: `1 + x = 7(t+1)` and `n(t+1) = 2 s`, so
  `14/(n x) = 1/(x s) + 1/s`.
* `n = 35t + 31`, `a = 4`, `x = 7(t+1)`: `4/(n x) = 1/(2 n x) + 7/(2 n x) = 1/(14 n (t+1)) + 1/(2 n (t+1))`.
* `n = 70t + 11`, `a = 14`, `x = 14t + 5`: `1 + n x = 14 s` with `s = 70t² + 36t + 4`, so
  `14/(n x) = 1/(n x s) + 1/s`.
* `n = 35t + 26`, `a = 9`, `x = 7(t+1)`: `(t+1) + n = 9 s` with `s = 4t + 3`, so
  `9/(n x) = 1/(7 n s) + 1/(x s)`.
* `n = 35t + 6`, `a = 14`, `x = 7t + 4`: `1 + n = 7(5t+1)` and `x(5t+1) = 2 s`, so
  `14/(n x) = 1/(n s) + 1/s`.

In the first and the last class `s` is half of a product, which is even for every `t`; the proofs split
by the parity of `t`, so that in each theorem the triple `x, y, z` is written out as polynomials.
-/

namespace FiveOverN

/-- `n = 35t + 16`, `x = 7t + 6`, `s = n(t+1)/2`: `5/n = 1/x + 1/(x s) + 1/s`.
For `t = 2u`: `s = (35u + 8)(2u + 1)`; for `t = 2u + 1`: `s = (70u + 51)(u + 1)`. -/
theorem mod_35_16 (n : Nat) (hn : 2 ≤ n) (h : n % 35 = 16) : Solvable n := by
  have h70 : n % 70 = 16 ∨ n % 70 = 51 := by omega
  rcases h70 with h70 | h70
  · obtain ⟨u, rfl⟩ : ∃ u, n = 70 * u + 16 := ⟨n / 70, by omega⟩
    exact ⟨14 * u + 6, (14 * u + 6) * ((35 * u + 8) * (2 * u + 1)), (35 * u + 8) * (2 * u + 1),
      by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
      Nat.mul_pos (by omega) (by omega), by grind⟩
  · obtain ⟨u, rfl⟩ : ∃ u, n = 70 * u + 51 := ⟨n / 70, by omega⟩
    exact ⟨14 * u + 13, (14 * u + 13) * ((70 * u + 51) * (u + 1)), (70 * u + 51) * (u + 1),
      by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
      Nat.mul_pos (by omega) (by omega), by grind⟩

/-- `n = 35t + 31`: `5/n = 1/(7(t+1)) + 1/(14n(t+1)) + 1/(2n(t+1))`. -/
theorem mod_35_31 (n : Nat) (hn : 2 ≤ n) (h : n % 35 = 31) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 35 * t + 31 := ⟨n / 35, by omega⟩
  exact ⟨7 * (t + 1), 14 * ((35 * t + 31) * (t + 1)), 2 * ((35 * t + 31) * (t + 1)), by omega,
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-- `n = 70t + 11`, `x = 14t + 5`, `s = 70t² + 36t + 4`: `5/n = 1/x + 1/(n x s) + 1/s`. -/
theorem mod_70_11 (n : Nat) (hn : 2 ≤ n) (h : n % 70 = 11) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 70 * t + 11 := ⟨n / 70, by omega⟩
  exact ⟨14 * t + 5, (70 * t + 11) * (14 * t + 5) * (70 * t * t + 36 * t + 4),
    70 * t * t + 36 * t + 4, by omega,
    Nat.mul_pos (Nat.mul_pos (by omega) (by omega)) (by omega), by omega, by grind⟩

/-- `n = 35t + 26`, `x = 7(t+1)`, `s = 4t + 3`: `5/n = 1/x + 1/(7 n s) + 1/(x s)`. -/
theorem mod_35_26 (n : Nat) (hn : 2 ≤ n) (h : n % 35 = 26) : Solvable n := by
  obtain ⟨t, rfl⟩ : ∃ t, n = 35 * t + 26 := ⟨n / 35, by omega⟩
  exact ⟨7 * (t + 1), 7 * ((35 * t + 26) * (4 * t + 3)), 7 * ((t + 1) * (4 * t + 3)), by omega,
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
    Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)), by grind⟩

/-- `n = 35t + 6`, `x = 7t + 4`, `s = x(5t+1)/2`: `5/n = 1/x + 1/(n s) + 1/s`.
For `t = 2u`: `s = (7u + 2)(10u + 1)`; for `t = 2u + 1`: `s = (14u + 11)(5u + 3)`. -/
theorem mod_35_6 (n : Nat) (hn : 2 ≤ n) (h : n % 35 = 6) : Solvable n := by
  have h70 : n % 70 = 6 ∨ n % 70 = 41 := by omega
  rcases h70 with h70 | h70
  · obtain ⟨u, rfl⟩ : ∃ u, n = 70 * u + 6 := ⟨n / 70, by omega⟩
    exact ⟨14 * u + 4, (70 * u + 6) * ((7 * u + 2) * (10 * u + 1)), (7 * u + 2) * (10 * u + 1),
      by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
      Nat.mul_pos (by omega) (by omega), by grind⟩
  · obtain ⟨u, rfl⟩ : ∃ u, n = 70 * u + 41 := ⟨n / 70, by omega⟩
    exact ⟨14 * u + 11, (70 * u + 41) * ((14 * u + 11) * (5 * u + 3)), (14 * u + 11) * (5 * u + 3),
      by omega, Nat.mul_pos (by omega) (Nat.mul_pos (by omega) (by omega)),
      Nat.mul_pos (by omega) (by omega), by grind⟩

/-- The layer as one statement: every `n ≥ 2` with `n ≡ 1 (mod 10)` and `n ≢ 0, 1 (mod 7)` is
solvable. Such an `n` has one of the residues `2, 3, 4, 5, 6` modulo 7, and so lies in one of the five
classes above. -/
theorem layer_7 (n : Nat) (hn : 2 ≤ n) (h10 : n % 10 = 1) (h0 : n % 7 ≠ 0) (h1 : n % 7 ≠ 1) :
    Solvable n := by
  have h7 : n % 7 = 2 ∨ n % 7 = 3 ∨ n % 7 = 4 ∨ n % 7 = 5 ∨ n % 7 = 6 := by omega
  rcases h7 with h7 | h7 | h7 | h7 | h7
  · exact mod_35_16 n hn (by omega)
  · exact mod_35_31 n hn (by omega)
  · exact mod_70_11 n hn (by omega)
  · exact mod_35_26 n hn (by omega)
  · exact mod_35_6 n hn (by omega)

end FiveOverN
